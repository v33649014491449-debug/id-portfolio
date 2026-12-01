"""
KIRI 霧 — direct-pour ultrasonic aroma diffuser & personal humidifier.
Insight: nobody removes the outer shell of a flower bowl before pouring water in.
Behaviour: pour water straight onto the concave 'rain basin' top — it drains
quietly through the 1.6 mm annular collar around the anodised mist chimney.
Twist the frosted translucent upper shell against the stoneware base to adjust mist.
"""
import bpy, math
from mathutils import Vector
import core as C

META = dict(
    id="kiri",
    name_zh="霧 KIRI",
    name_en="KIRI",
    category="aroma diffuser",
    size="Ø168 × 122 mm",
)

DEFAULT = dict(
    outer_r=84.0,       # max pebble radius
    waist_z=52.0,       # ceramic-to-PP parting shadow gap height
    top_z=118.0,        # rim height of upper shell
    basin_dip=13.0,     # depth of top concave rain-basin
    foot_r=62.0,        # recessed foot radius
    gap=1.8,            # shadow-gap height between base & lid
    chimney_r=11.2,     # central aluminium mist nozzle radius
)

VARIANTS = {
    "milky": dict(
        label_zh="白磁乳白",
        label_en="Hakuji Milky White",
        ceramic=C.hex_col("#DCD7CE"),
        lid=C.hex_col("#F2EFE9"),
        alu=C.hex_col("#9A958D"),
    ),
    "celadon": dict(
        label_zh="青磁薄雾",
        label_en="Seiji Celadon Mist",
        ceramic=C.hex_col("#B6C0B8"),
        lid=C.hex_col("#E4EAE5"),
        alu=C.hex_col("#757E77"),
    ),
    "sand": dict(
        label_zh="常滑暖砂",
        label_en="Tokoname Warm Sand",
        ceramic=C.hex_col("#B5A391"),
        lid=C.hex_col("#EAE2D8"),
        alu=C.hex_col("#7D6E60"),
    ),
}

FORM_STUDIES = [
    ("A · 高耸瓶体 Tall Carafe", dict(outer_r=68.0, waist_z=68.0, top_z=152.0, basin_dip=9.0)),
    ("B · 扁平水盘 Flat Stone", dict(outer_r=94.0, waist_z=34.0, top_z=86.0, basin_dip=10.0)),
    ("C · 深钵顶盖 Deep Funnel", dict(outer_r=82.0, waist_z=48.0, top_z=120.0, basin_dip=26.0)),
    ("D · 定稿比例 Final Pebble", dict()),
]

CMF = [
    ("素烧砂岩陶瓷 · 哑光釉 Unglazed biscuit stoneware", "ceramic"),
    ("医疗级半透聚丙烯 · 磨砂咬花 Frosted translucent PP", "pp_milky"),
    ("青磁哑光陶瓷釉 Seiji celadon stoneware", "celadon"),
    ("喷砂阳极氧化铝导雾管 Bead-blasted anodised Al", "alu"),
]


def materials(variant="milky", on=False):
    v = VARIANTS[variant]
    return dict(
        ceramic=C.mat_ceramic("kiri_cer_" + variant, v["ceramic"], rough=0.40),
        lid=C.mat_milky(
            "kiri_lid_" + variant,
            v["lid"],
            rough=0.30,
            gloss_coat=0.15,
            scale=0.014,
            trans=0.28,
            glow=C.hex_col("#FFB978") if on else None,
            glow_strength=0.85 if on else 0.0,
        ),
        alu=C.mat_aluminium("kiri_alu_" + variant, v["alu"], rough=0.28),
        tank=C.mat_plastic("kiri_tank_pp", C.hex_col("#E3E0D8"), rough=0.38),
        pcb=C.mat_pcb("kiri_pcb"),
        piezo=C.mat_copper("kiri_piezo"),
        rubber=C.mat_rubber("kiri_rubber", C.hex_col("#2C2B29")),
        ring_glow=C.mat_emit("kiri_waist_glow", C.hex_col("#FFB673"), 6.5 if on else 0.6),
    )


def cmf_material(key):
    if key == "ceramic":
        return C.mat_ceramic("s_cer", VARIANTS["milky"]["ceramic"], rough=0.40)
    if key == "celadon":
        return C.mat_ceramic("s_cel", VARIANTS["celadon"]["ceramic"], rough=0.38)
    if key == "pp_milky":
        return C.mat_milky("s_pp", VARIANTS["milky"]["lid"], rough=0.30, gloss_coat=0.15, scale=0.014, trans=0.28)
    return C.mat_aluminium("s_alu_k", VARIANTS["milky"]["alu"], rough=0.28)


def _mist_volume(z_start_mm):
    """Soft procedural volumetric vapour plume for active glow/context shots."""
    o = C.cylinder("kiri_mist_vol", 32.0, 125.0, (0, 0, z_start_mm), segments=32)
    m = bpy.data.materials.new("kiri_mist_mat")
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*C.hex_col("#F5F4F0"), 1.0)
    vol.inputs["Anisotropy"].default_value = 0.35
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    # Radial falloff * vertical taper + wispy noise
    sub_x = nt.nodes.new("ShaderNodeMath"); sub_x.operation = "SUBTRACT"; sub_x.inputs[1].default_value = 0.5
    sub_y = nt.nodes.new("ShaderNodeMath"); sub_y.operation = "SUBTRACT"; sub_y.inputs[1].default_value = 0.5
    nt.links.new(sep.outputs["X"], sub_x.inputs[0])
    nt.links.new(sep.outputs["Y"], sub_y.inputs[0])
    sq_x = nt.nodes.new("ShaderNodeMath"); sq_x.operation = "POWER"; sq_x.inputs[1].default_value = 2.0
    sq_y = nt.nodes.new("ShaderNodeMath"); sq_y.operation = "POWER"; sq_y.inputs[1].default_value = 2.0
    nt.links.new(sub_x.outputs[0], sq_x.inputs[0])
    nt.links.new(sub_y.outputs[0], sq_y.inputs[0])
    rad2 = nt.nodes.new("ShaderNodeMath"); rad2.operation = "ADD"
    nt.links.new(sq_x.outputs[0], rad2.inputs[0]); nt.links.new(sq_y.outputs[0], rad2.inputs[1])
    rmp_r = nt.nodes.new("ShaderNodeValToRGB")
    rmp_r.color_ramp.elements[0].position = 0.0
    rmp_r.color_ramp.elements[0].color = (1, 1, 1, 1)
    rmp_r.color_ramp.elements[1].position = 0.20
    rmp_r.color_ramp.elements[1].color = (0, 0, 0, 1)
    nt.links.new(rad2.outputs[0], rmp_r.inputs["Fac"])

    rmp_z = nt.nodes.new("ShaderNodeValToRGB")
    rmp_z.color_ramp.elements[0].position = 0.0
    rmp_z.color_ramp.elements[0].color = (0.9, 0.9, 0.9, 1)
    rmp_z.color_ramp.elements[1].position = 0.92
    rmp_z.color_ramp.elements[1].color = (0, 0, 0, 1)
    nt.links.new(sep.outputs["Z"], rmp_z.inputs["Fac"])

    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 5.5
    nz.inputs["Detail"].default_value = 5.0
    nt.links.new(tc.outputs["Generated"], nz.inputs["Vector"])

    bw_r = nt.nodes.new("ShaderNodeRGBToBW")
    bw_z = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(rmp_r.outputs["Color"], bw_r.inputs["Color"])
    nt.links.new(rmp_z.outputs["Color"], bw_z.inputs["Color"])

    mul1 = nt.nodes.new("ShaderNodeMath"); mul1.operation = "MULTIPLY"
    nt.links.new(bw_r.outputs["Val"], mul1.inputs[0])
    nt.links.new(bw_z.outputs["Val"], mul1.inputs[1])
    mul2 = nt.nodes.new("ShaderNodeMath"); mul2.operation = "MULTIPLY"
    nt.links.new(mul1.outputs[0], mul2.inputs[0])
    nt.links.new(nz.outputs["Fac"], mul2.inputs[1])
    dens = nt.nodes.new("ShaderNodeMath"); dens.operation = "MULTIPLY"
    dens.inputs[1].default_value = 11.0
    nt.links.new(mul2.outputs[0], dens.inputs[0])
    nt.links.new(dens.outputs[0], vol.inputs["Density"])
    nt.links.new(vol.outputs["Volume"], out.inputs["Volume"])
    C.assign(o, m)
    return o


def build(params=None, variant="milky", on=False):
    p = dict(DEFAULT)
    p.update(params or {})
    M = materials(variant, on=on)
    R = p["outer_r"]
    wz = p["waist_z"]
    tz = p["top_z"]
    dip = p["basin_dip"]
    fr = p["foot_r"]
    gap = p["gap"]
    cr = p["chimney_r"]

    # 1. Unglazed stoneware pebble lower body
    base_prof = [
        (0, 2.8),
        (fr - 5.0, 2.8),
        (fr - 5.0, 0.4),
        (fr, 0.4),
        (fr + 2.0, 3.0),
        (R - 5.0, 12.0),
        (R, wz * 0.62),
        (R - 1.4, wz),
        (R - 8.5, wz),
        (R - 8.5, wz - 3.5),
        (0, wz - 3.5),
    ]
    base_rad = [0, 0, 0.6, 0.6, 1.5, 16.0, 24.0, 1.6, 0.8, 0.8, 0]
    base = C.revolve("kiri_base", C.fillet_polyline(base_prof, base_rad, seg=10), segments=144)
    C.assign(base, M["ceramic"])
    C.tag(base, "base", 0.0, "Unglazed stoneware lower vessel · 素烧陶瓷底座")

    # 2. Silicone anti-slip ring
    foot = C.revolve(
        "kiri_foot",
        C.fillet_polyline([(fr - 10.5, 0.0), (fr - 4.5, 0.0), (fr - 4.5, 2.2), (fr - 10.5, 2.2)],
                          [0.4, 0.4, 0.4, 0.4], 4),
        segments=96,
    )
    C.assign(foot, M["rubber"])
    C.tag(foot, "foot", -36.0, "Silicone vibration-damping ring · 硅胶减震底圈")

    # 3. Internal control PCBA + 2.4 MHz piezo ultrasonic disc (revealed in exploded & 3D viewer)
    pcb = C.cylinder("kiri_pcb", 46.0, 2.2, (0, 0, 9.0), segments=64, fillet=0.5)
    C.assign(pcb, M["pcb"])
    C.tag(pcb, "pcb", 48.0, "Rotary Hall sensor & driver PCBA · 旋钮霍尔感应主板", internal=True)

    piezo = C.cylinder("kiri_piezo", 16.0, 4.5, (0, 0, 15.0), segments=64, fillet=0.8)
    C.assign(piezo, M["piezo"])
    C.tag(piezo, "piezo", 72.0, "2.4 MHz ceramic ultrasonic atomizer · 2.4MHz 压电陶瓷雾化片", internal=True)

    # 4. Moulded inner water reservoir cup
    tank_prof = [
        (0, 20.0),
        (R - 14.0, 20.0),
        (R - 12.0, wz + 18.0),
        (R - 14.5, wz + 18.0),
        (R - 16.0, 22.5),
        (0, 22.5),
    ]
    tank = C.revolve("kiri_tank", C.fillet_polyline(tank_prof, [0, 6.0, 0.8, 0.8, 5.0, 0], 6), segments=96)
    C.assign(tank, M["tank"])
    C.tag(tank, "tank", 104.0, "320 ml antimicrobial PP reservoir · 抗菌水箱内胆", internal=True)

    # 5. Subtle warm indicator ring tucked inside the 1.8 mm waist shadow-gap
    glow_ring = C.revolve(
        "kiri_waist_ring",
        [(R - 7.5, wz + 0.1), (R - 5.8, wz + 0.1), (R - 5.8, wz + gap - 0.1), (R - 7.5, wz + gap - 0.1)],
        segments=128,
    )
    C.assign(glow_ring, M["ring_glow"])
    C.tag(glow_ring, "waist_ring", 146.0, "Ambient water-level light guide · 环形水位导光圈")

    # 6. Frosted milky PP upper pebble dome with concave 'Rain Basin' top
    z0 = wz + gap
    inlet_r = cr + 1.8  # 1.8 mm annular water-drain slot around the aluminium chimney!
    basin_z = tz - dip
    lid_prof = [
        (R - 8.5, z0),
        (R - 1.5, z0),
        (R - 0.8, z0 + (tz - z0) * 0.34),
        (R * 0.78, tz - 1.5),
        (R * 0.48, tz),
        (inlet_r + 6.0, basin_z + 1.2),
        (inlet_r, basin_z),
        (inlet_r, basin_z - 5.5),
        (inlet_r + 2.6, basin_z - 5.5),
        (R * 0.72, tz - 5.2),
        (R - 8.5, z0 + 4.0),
    ]
    lid_rad = [0.6, 1.5, 26.0, 24.0, 18.0, 12.0, 1.0, 0.5, 0.8, 20.0, 2.0]
    lid = C.revolve("kiri_lid", C.fillet_polyline(lid_prof, lid_rad, seg=10), segments=144)
    C.assign(lid, M["lid"])
    C.tag(lid, "lid", 185.0, "Frosted translucent PP rain-basin shell · 直注水磨砂半透上盖")

    # 7. Tactile rotary witness notch (tiny vertical pill on upper rim of base)
    notch = C.cylinder("kiri_index_dot", 1.3, 0.8, (0, -(R - 1.2), wz - 5.0), segments=32, fillet=0.3)
    notch.rotation_euler.x = math.radians(90)
    C.assign(notch, M["alu"])
    C.tag(notch, "index_dot", 0.0, "Laser-etched mist witness dot · 出雾量对位圆点")

    # 8. Central bead-blasted anodised aluminium mist chimney
    chim_top = tz + 3.5
    chim_prof = [
        (5.4, basin_z - 22.0),
        (cr - 1.4, basin_z - 22.0),
        (cr - 1.4, basin_z - 2.0),
        (cr, basin_z + 1.0),
        (cr - 0.5, chim_top),
        (5.8, chim_top),
        (5.4, chim_top - 3.0),
    ]
    chimney = C.revolve("kiri_chimney", C.fillet_polyline(chim_prof, [0, 0.6, 2.0, 1.5, 1.1, 0.9, 2.0], 6), segments=112)
    C.assign(chimney, M["alu"])
    C.tag(chimney, "chimney", 252.0, "Anodised Al mist nozzle & drain collar · 阳极铝导雾管与注水环口")

    parts = [base, foot, pcb, piezo, tank, glow_ring, lid, notch, chimney]

    if on:
        L = C.point_light("kiri_inner_glow", Vector((0, 0, (wz + 22.0) * C.MM)),
                          power=2.6, radius=0.03, color=C.hex_col("#FFB067"))
        L["part"] = "light"
        mist = _mist_volume(chim_top - 1.0)
        mist["internal"] = True
        parts.append(mist)

    return parts


SHOTS = dict(
    hero=dict(azimuth=-28, elevation=23, lens=95, margin=1.38),
    detail=dict(azimuth=-15, elevation=46, lens=125, focus="kiri_chimney", fstop=3.2, zoom=0.45),
    context="morning_shelf",
    context_kw=dict(on=False),
    glow=True,
)
