"""
TSUKI 月 — rechargeable lunar-phase table lamp.
Insight: when handed a smooth sphere, fingers instinctively roll it in its dish.
Behaviour: tilt the acid-etched opal glass globe inside its solid wood saucer —
the recessed anodised moon-disc indicates brightness like a lunar phase.
Roll the disc face-down into the saucer to switch off and Qi-charge wirelessly.
"""
import math
from mathutils import Vector
import core as C

META = dict(
    id="tsuki",
    name_zh="月 TSUKI",
    name_en="TSUKI",
    category="table lamp",
    size="Ø160 × 158 mm",
)

DEFAULT = dict(
    base_r=80.0,        # dish outer radius
    base_h=28.0,        # dish height
    foot_r=64.0,        # shadow-gap foot radius
    globe_r=68.0,       # opal globe radius
    recess_depth=11.0,  # spherical recess depth
    taper=5.0,          # base inverse taper (mm)
    marker_tilt=30.0,   # marker angle from top (deg)
)

VARIANTS = {
    "ash": dict(
        label_zh="北海道白蜡木",
        label_en="Hokkaido Ash",
        wood=(C.hex_col("#C9AE8A"), C.hex_col("#A28059")),
        marker=C.hex_col("#6B645C"),
    ),
    "walnut": dict(
        label_zh="北美黑胡桃",
        label_en="American Walnut",
        wood=(C.hex_col("#6E4B33"), C.hex_col("#462D1C")),
        marker=C.hex_col("#9E8364"),
    ),
    "charcoal": dict(
        label_zh="烧杉炭染橡木",
        label_en="Charred Sumi Oak",
        wood=(C.hex_col("#343230"), C.hex_col("#1E1D1B")),
        marker=C.hex_col("#8E8B84"),
    ),
}

FORM_STUDIES = [
    ("A · 高足烛台 Pedestal", dict(base_h=48.0, recess_depth=8.0, taper=-6.0)),
    ("B · 超薄浅碟 Wafer Dish", dict(base_h=15.0, recess_depth=6.5, taper=2.0)),
    ("C · 宽盘小珠 Wide Saucer", dict(base_r=94.0, globe_r=56.0, foot_r=78.0)),
    ("D · 定稿比例 Final Proportion", dict()),
]

CMF = [
    ("白蜡木 · 植物木蜡油 Ash, plant wax-oil", "wood_ash"),
    ("吹制乳白玻璃 · 酸蚀雾面 Acid-etched opal glass", "opal"),
    ("暖灰喷砂阳极铝 Warm-grey bead-blasted Al", "alu"),
    ("北美胡桃木 · 哑光清漆 American walnut", "wood_walnut"),
]


def materials(variant="ash", on=False, hero_warm=False):
    v = VARIANTS[variant]
    glow_col = C.hex_col("#FFB469") if (on or hero_warm) else None
    glow_str = 3.2 if on else (0.38 if hero_warm else 0.0)
    return dict(
        wood=C.mat_wood("wood_" + variant, *v["wood"], scale=88.0, rough=0.50),
        opal=C.mat_milky(
            "opal_" + variant,
            C.hex_col("#F2EFE8"),
            rough=0.28,
            gloss_coat=0.35,
            scale=0.016,
            trans=0.22,
            glow=glow_col,
            glow_strength=glow_str,
        ),
        alu=C.mat_aluminium("alu_" + variant, v["marker"], rough=0.30),
        brass=C.mat_copper("coil_copper"),
        pcb=C.mat_pcb("tsuki_pcb"),
        core_abs=C.mat_plastic("core_abs", C.hex_col("#DDD9D0"), rough=0.45),
        rubber=C.mat_rubber("rubber", C.hex_col("#2B2A28")),
    )


def cmf_material(key):
    if key == "wood_ash":
        return C.mat_wood("s_ash", *VARIANTS["ash"]["wood"], scale=88.0, rough=0.50)
    if key == "wood_walnut":
        return C.mat_wood("s_walnut", *VARIANTS["walnut"]["wood"], scale=88.0, rough=0.50)
    if key == "opal":
        return C.mat_milky("s_opal", C.hex_col("#F2EFE8"), rough=0.28, gloss_coat=0.35, scale=0.016)
    return C.mat_aluminium("s_alu", VARIANTS["ash"]["marker"], rough=0.30)


def build(params=None, variant="ash", on=False, hero_warm=True, tilt=None):
    p = dict(DEFAULT)
    p.update(params or {})
    M = materials(variant, on=on, hero_warm=hero_warm)
    R, H, G, D = p["base_r"], p["base_h"], p["globe_r"], p["recess_depth"]
    Rr = G + 2.0
    cz = H - D + Rr
    a = math.sqrt(max(Rr ** 2 - (Rr - D) ** 2, 1.0))
    bottom_r = R - p["taper"]

    # 1. CNC turned solid wood saucer with floating shadow-gap foot
    prof = [
        (0, 3.2),
        (p["foot_r"] - 5.0, 3.2),
        (p["foot_r"] - 5.0, 0.5),
        (p["foot_r"], 0.5),
        (p["foot_r"], 3.2),
        (bottom_r, 3.2),
        (R, H),
        (a, H),
    ]
    rad = [0, 0, 0.7, 0.7, 0, 2.2, 3.2, 1.8]
    body = C.fillet_polyline(prof, rad, seg=8)
    ang0 = math.degrees(math.atan2(H - cz, a))
    arc = C.arc_pts(0, cz, Rr, ang0, -90, seg=44)
    base = C.revolve("tsuki_base", body + arc[1:], segments=144)
    C.assign(base, M["wood"])
    C.tag(base, "base", 0.0, "CNC turned ash saucer · 白蜡木旋削浅盘")

    # 2. Silicone anti-slip ring recessed under base
    foot = C.revolve(
        "tsuki_foot",
        C.fillet_polyline([(p["foot_r"] - 11.0, 0.0), (p["foot_r"] - 4.5, 0.0),
                           (p["foot_r"] - 4.5, 2.4), (p["foot_r"] - 11.0, 2.4)], [0.4, 0.4, 0.4, 0.4], 4),
        segments=96,
    )
    C.assign(foot, M["rubber"])
    C.tag(foot, "foot", -36.0, "Silicone foot ring · 硅胶防滑底圈")

    # 3. Internal PCBA & Qi transmitter copper coil (shown in exploded & 3D viewer)
    pcb = C.cylinder("tsuki_pcb", 42.0, 2.2, (0, 0, 6.0), segments=64, fillet=0.5)
    C.assign(pcb, M["pcb"])
    C.tag(pcb, "pcb", 36.0, "3-axis tilt Hall & power PCBA · 倾角感应与电源主板", internal=True)

    coil = C.torus("tsuki_coil", 22.0, 2.2, (0, 0, 11.0), seg_major=64, seg_minor=20)
    C.assign(coil, M["brass"])
    C.tag(coil, "coil", 62.0, "Qi wireless charging coil · Qi 无线发射线圈", internal=True)

    # 4. Acid-etched mouth-blown opal glass globe
    globe_c = Vector((0, 0, (cz - Rr + G) * C.MM))
    globe = C.revolve("tsuki_globe", C.arc_pts(0, 0, G, -90, 90, seg=96), segments=144)
    globe.location = globe_c
    C.assign(globe, M["opal"])
    C.tag(globe, "globe", 148.0, "Acid-etched opal glass sphere · 酸蚀乳白玻璃灯球")

    # 5. Internal warm-dim LED + counterweight battery core inside globe
    led_core = C.cylinder("tsuki_led_core", 24.0, 22.0, (0, 0, globe_c.z * 1000 - 44.0), segments=64, fillet=4.0)
    C.assign(led_core, M["core_abs"])
    C.tag(led_core, "led_core", 76.0, "2200–2700K LED & Li-ion gravity core · 暖光模组与配重电池核", internal=True)

    # 6. Tactile concave anodised aluminium 'moon phase' marker disc
    t = math.radians(p["marker_tilt"] if tilt is None else tilt)
    # Recessed dimple profile so it catches a crisp circular highlight & shadow
    mk_prof = [
        (0, 0.25),
        (5.5, 0.35),
        (8.8, 1.15),
        (10.2, 1.15),
        (10.5, -0.35),
        (0, -0.35),
    ]
    marker = C.revolve("tsuki_marker", C.fillet_polyline(mk_prof, [0, 2.5, 0.5, 0.4, 0.2, 0], 6), segments=72)
    C.assign(marker, M["alu"])
    C.tag(marker, "marker", 215.0, "Anodised Al moon-phase marker · 阳极铝月相触点圆片")
    dirv = Vector((
        math.sin(t) * math.sin(math.radians(-26)),
        -math.sin(t) * math.cos(math.radians(-26)),
        math.cos(t),
    ))
    marker.location = globe_c + dirv * ((G - 0.35) * C.MM)
    marker.rotation_euler = dirv.to_track_quat("Z", "Y").to_euler()

    if on:
        L = C.point_light("tsuki_glow", globe_c, power=5.5, radius=0.035, color=C.hex_col("#FFA858"))
        L["part"] = "light"

    return [base, foot, pcb, coil, led_core, globe, marker]


SHOTS = dict(
    hero=dict(azimuth=-30, elevation=15, lens=95, margin=1.42),
    detail=dict(azimuth=-18, elevation=36, lens=125, focus="tsuki_marker", fstop=3.2, zoom=0.44),
    context="night_desk",
    glow=True,
)
