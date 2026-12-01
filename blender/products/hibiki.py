"""
HIBIKI 響 — wall-peg & portable Bluetooth speaker.
Insight: coming home, your hand instinctively hangs keys or a tote on the hallway peg.
Behaviour: hang HIBIKI by its vegetable-tanned leather loop onto the magnetic solid-ash
wall peg — a Hall sensor wakes room-filling warm audio and starts Pogo trickle charging.
Lift it off the peg to pause or carry music onto the balcony. Rotate the outer aluminium
bezel ring to adjust volume — zero buttons on the face.
"""
import math
from mathutils import Vector
import core as C

META = dict(
    id="hibiki",
    name_zh="響 HIBIKI",
    name_en="HIBIKI",
    category="bluetooth speaker",
    size="146 × 146 × 48 mm",
)

DEFAULT = dict(
    body_w=146.0,       # squircle width & height
    body_d=48.0,        # total depth
    exp_n=3.5,          # superellipse exponent (Fukasawa ±0 squircle)
    ring_d=14.0,        # rotary aluminium bezel depth
    loop_h=46.0,        # leather loop height above body
    z_lift=18.0,        # hover height above floor in studio shots
)

VARIANTS = {
    "linen": dict(
        label_zh="未漂白亚麻",
        label_en="Unbleached Linen",
        fabric=(C.hex_col("#CBC4B8"), C.hex_col("#A9A194")),
        shell=C.hex_col("#DFDBD2"),
        alu=C.hex_col("#9E9A92"),
        leather=C.hex_col("#8C5B38"),
    ),
    "moss": dict(
        label_zh="苔庭灰绿",
        label_en="Koke Moss Weave",
        fabric=(C.hex_col("#7B877B"), C.hex_col("#5B665B")),
        shell=C.hex_col("#9AA399"),
        alu=C.hex_col("#7A8079"),
        leather=C.hex_col("#6B4930"),
    ),
    "sumi": dict(
        label_zh="墨染炭织",
        label_en="Sumi Charcoal Knit",
        fabric=(C.hex_col("#3B3A38"), C.hex_col("#242322")),
        shell=C.hex_col("#333230"),
        alu=C.hex_col("#62605C"),
        leather=C.hex_col("#3D2B1E"),
    ),
}

FORM_STUDIES = [
    ("A · 正圆鼓体 Pure Drum", dict(exp_n=2.0, body_w=150.0, body_d=52.0)),
    ("B · 硬朗方盒 Crisp Box", dict(exp_n=6.2, body_w=142.0, body_d=44.0)),
    ("C · 超薄挂板 Slim Panel", dict(exp_n=3.5, body_w=162.0, body_d=30.0)),
    ("D · 定稿曲率 ±0 Squircle", dict()),
]

CMF = [
    ("双色混纺透声针织网布 Knitted acoustic heather fabric", "fabric_linen"),
    ("苔庭灰绿透声织物 Koke moss acoustic weave", "fabric_moss"),
    ("植鞣鞍革挂环 Vegetable-tanned saddle leather", "leather"),
    ("喷砂阳极铝音量外环 Bead-blasted anodised Al bezel", "alu"),
]


def materials(variant="linen", on=False):
    v = VARIANTS[variant]
    return dict(
        fabric=C.mat_fabric("hib_fab_" + variant, v["fabric"][0], v["fabric"][1], rough=0.88, period_mm=0.85),
        shell=C.mat_plastic("hib_shell_" + variant, v["shell"], rough=0.46),
        alu=C.mat_aluminium("hib_alu_" + variant, v["alu"], rough=0.30),
        leather=C.mat_leather("hib_leather_" + variant, v["leather"], rough=0.55),
        wood=C.mat_wood("hib_ash", C.hex_col("#C9AE8A"), C.hex_col("#9E7B54"), scale=86.0),
        cone=C.mat_plastic("hib_cone", C.hex_col("#2B2A29"), rough=0.55),
        copper=C.mat_copper("hib_copper"),
        pcb=C.mat_pcb("hib_pcb"),
        glow=C.mat_emit("hib_led", C.hex_col("#FFB56B"), 8.0 if on else 0.8),
    )


def cmf_material(key):
    if key == "fabric_linen":
        return C.mat_fabric("s_flin", *VARIANTS["linen"]["fabric"], rough=0.88, period_mm=0.85)
    if key == "fabric_moss":
        return C.mat_fabric("s_fmos", *VARIANTS["moss"]["fabric"], rough=0.88, period_mm=0.85)
    if key == "leather":
        return C.mat_leather("s_lth", VARIANTS["linen"]["leather"], rough=0.55)
    return C.mat_aluminium("s_halu", VARIANTS["linen"]["alu"], rough=0.30)


def _orient_front(obj, center_z_mm):
    """Sweep is built along local Z; rotate +90° around X so local +Z points to -Y (toward camera)."""
    obj.rotation_euler.x = math.radians(90)
    obj.location = Vector((0, 0, center_z_mm * C.MM))
    return obj


def build(params=None, variant="linen", on=False):
    p = dict(DEFAULT)
    p.update(params or {})
    M = materials(variant, on=on)
    W = p["body_w"]
    D = p["body_d"]
    N = p["exp_n"]
    rd = p["ring_d"]
    cz = p["z_lift"] + W / 2.0

    # Local Z after +90° X rotation maps to -Y (front is positive local Z, back is negative local Z).
    # 1. Rear recycled-ABS acoustic enclosure (local z from -D/2 to -rd/2 - 0.8)
    z_back0 = -D / 2.0
    z_back1 = -rd / 2.0 - 0.7
    back_sec = C.fillet_polyline(
        [(14.0, z_back0), (4.5, z_back0), (0.0, z_back0 + 6.5), (0.0, z_back1), (2.2, z_back1)],
        [0, 5.0, 5.5, 0.8, 0],
        seg=8,
    )
    back = C.sweep_superellipse("hibiki_back", W, W, N, back_sec, seg=96, cap_start=True, cap_end=True)
    _orient_front(back, cz)
    C.assign(back, M["shell"])
    C.tag(back, "back", 0.0, "Recycled bio-ABS acoustic chamber · 再生树脂后音腔", explode_vec=(0, 88, 0))

    # 2. Perimeter rotary anodised aluminium volume ring (local z from -rd/2 to +rd/2)
    ring_sec = C.fillet_polyline(
        [(2.6, -rd / 2), (0.2, -rd / 2), (-0.4, 0.0), (0.2, rd / 2), (2.6, rd / 2), (2.6, -rd / 2)],
        [0.4, 0.7, 3.0, 0.7, 0.4, 0],
        seg=5,
    )
    ring = C.sweep_superellipse("hibiki_ring", W, W, N, ring_sec, seg=96, cap_start=False, cap_end=False)
    _orient_front(ring, cz)
    C.assign(ring, M["alu"])
    C.tag(ring, "ring", 0.0, "Rotary anodised Al volume bezel · 旋转式阳极铝音量外环", explode_vec=(0, 0, 0))

    # 3. Tactile volume index pin on top-left shoulder of rotary ring
    idx_ang = math.radians(52)
    idx_r = W * 0.48
    idx = C.cylinder("hibiki_index", 1.3, 1.2, (-idx_r * math.cos(idx_ang), -1.0, cz + idx_r * math.sin(idx_ang)),
                     segments=28, fillet=0.3)
    C.assign(idx, M["glow"])
    C.tag(idx, "index", 0.0, "Warm status & volume witness LED · 暖光音量指示微孔", explode_vec=(0, -6, 6))

    # 4. Gently domed knitted acoustic fabric front grille (local z from +rd/2 + 0.7 to +D/2)
    zf0 = rd / 2.0 + 0.7
    zf1 = D / 2.0
    front_sec = C.fillet_polyline(
        [(2.2, zf0), (0.0, zf0), (0.3, zf1 - 4.0), (8.0, zf1), (42.0, zf1 + 1.2)],
        [0, 0.9, 6.0, 12.0, 0],
        seg=8,
    )
    grille = C.sweep_superellipse("hibiki_grille", W - 1.2, W - 1.2, N, front_sec, seg=96, cap_start=True, cap_end=True)
    _orient_front(grille, cz)
    C.assign(grille, M["fabric"])
    C.tag(grille, "grille", 0.0, "3D-knitted heather acoustic grille · 双色立体透声网布", explode_vec=(0, -92, 0))

    # 5. Internal acoustic engineering components (revealed in exploded view & 3D viewer)
    # 5a. 52 mm full-range neodymium speaker driver + copper phase plug
    drv_prof = [(0, -4.0), (14.0, -4.0), (26.0, 6.0), (29.0, 7.5), (29.0, 5.5), (16.0, -7.0), (0, -7.0)]
    driver = C.revolve("hibiki_driver", C.fillet_polyline(drv_prof, [0, 2.0, 2.0, 0.5, 0.5, 2.0, 0], 5), segments=72)
    driver.rotation_euler.x = math.radians(-90)
    driver.location = Vector((0, -4.0 * C.MM, (cz + 14.0) * C.MM))
    C.assign(driver, M["cone"])
    C.tag(driver, "driver", 0.0, "52 mm full-range neodymium driver · 52mm 钕铁硼全频单元",
          internal=True, explode_vec=(0, -48, 12))

    cap = C.cylinder("hibiki_phase_cap", 8.5, 5.0, (0, -5.0, cz + 14.0), segments=48, fillet=2.0)
    cap.rotation_euler.x = math.radians(-90)
    C.assign(cap, M["copper"])
    C.tag(cap, "phase_cap", 0.0, "Machined copper phase plug · 纯铜相位锥",
          internal=True, explode_vec=(0, -64, 12))

    # 5b. Lower passive bass radiator
    rad_box = C.sweep_rrect("hibiki_radiator", 76.0, 28.0, 12.0, [(0, -2.5), (0, 2.5)], seg=10)
    rad_box.rotation_euler.x = math.radians(90)
    rad_box.location = Vector((0, -3.0 * C.MM, (cz - 32.0) * C.MM))
    C.assign(rad_box, M["cone"])
    C.tag(rad_box, "radiator", 0.0, "Racetrack passive bass radiator · 跑道型无源低音辐射器",
          internal=True, explode_vec=(0, -42, -24))

    # 5c. Main DSP + Bluetooth 5.4 + 2800 mAh Li-ion PCBA
    pcb = C.sweep_rrect("hibiki_pcb", 88.0, 84.0, 10.0, [(0, -1.2), (0, 1.2)], seg=6)
    pcb.rotation_euler.x = math.radians(90)
    pcb.location = Vector((0, 7.0 * C.MM, cz * C.MM))
    C.assign(pcb, M["pcb"])
    C.tag(pcb, "pcb", 0.0, "DSP amp, Hall switch & battery pack · 功放霍尔感应主板与电池",
          internal=True, explode_vec=(0, 44, 0))

    # 6. Vegetable-tanned saddle leather hanging loop + brushed Al ferrules
    top_crown = cz + W / 2.0 - 2.0
    lh = p["loop_h"]
    strap_pts = [
        (-16.0, 0.0, top_crown - 2.0),
        (-19.0, 0.0, top_crown + lh * 0.48),
        (0.0, 0.0, top_crown + lh),
        (19.0, 0.0, top_crown + lh * 0.48),
        (16.0, 0.0, top_crown - 2.0),
    ]
    strap = C.tube_curve("hibiki_strap", strap_pts, radius_mm=3.1, closed=False, res_u=28, bevel_res=8)
    C.assign(strap, M["leather"])
    C.tag(strap, "strap", 0.0, "Vegetable-tanned leather strap · 植鞣牛皮挂环", explode_vec=(0, 0, 52))

    # 7. Turned Hokkaido Ash magnetic wall peg (cradling the top of the leather strap)
    peg_z = top_crown + lh - 5.5
    peg_prof = [
        (0, -12.0),
        (11.0, -12.0),
        (11.0, 16.0),
        (8.6, 19.0),
        (8.6, 26.0),
        (12.2, 29.0),
        (12.2, 33.0),
        (0, 34.0),
    ]
    peg = C.revolve("hibiki_peg", C.fillet_polyline(peg_prof, [0, 1.0, 1.5, 1.2, 1.2, 1.5, 1.2, 0], 6), segments=96)
    peg.rotation_euler.x = math.radians(90)  # +Z points toward -Y (peg stem comes out of wall forward!)
    peg.location = Vector((0, 22.0 * C.MM, peg_z * C.MM))
    C.assign(peg, M["wood"])
    C.tag(peg, "peg", 0.0, "Solid ash magnetic wall peg · 白蜡木磁吸墙桩", explode_vec=(0, 48, 82))

    if on:
        L = C.point_light("hibiki_warm_wash", Vector((0, -0.06, cz * C.MM)),
                          power=2.2, radius=0.04, color=C.hex_col("#FFB46E"))
        L["part"] = "light"

    return [back, ring, idx, grille, driver, cap, rad_box, pcb, strap, peg]


SHOTS = dict(
    hero=dict(azimuth=-26, elevation=12, lens=95, margin=1.38),
    detail=dict(azimuth=-20, elevation=22, lens=125, focus="hibiki_peg", fstop=3.2, zoom=0.46),
    exploded_cam=dict(azimuth=-46, elevation=18, margin=1.22),
    explode_axis="NONE",
    context="entry_wall",
    context_kw=dict(on=False),
    context_cam=dict(azimuth=-18, elevation=8, lens=62, margin=1.95),
    glow=True,
)
