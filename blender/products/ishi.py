"""
ISHI 石 — 'paperweight' dual-zone Qi2 wireless charger & 25-minute focus stone.
Insight: when people want to concentrate without interruption, they instinctively turn
their phone face-down on the desk like a river stone or calligraphy paperweight (Bunchin).
Behaviour: rest your phone face-up on the left magnetic cradle for silent 15W Qi2 charging,
or place it face-down to trigger a screen-free 25-minute focus timer — a hair-thin warm
amber line on the front bevel recedes like burning incense. The right concave dish holds
earbuds or everyday pocket objects.
"""
import math
from mathutils import Vector
import core as C

META = dict(
    id="ishi",
    name_zh="石 ISHI",
    name_en="ISHI",
    category="wireless charger & timer",
    size="192 × 102 × 21 mm",
)

DEFAULT = dict(
    w=192.0,
    d=102.0,
    r=24.0,
    base_h=6.8,
    top_h=14.2,
    gap=0.8,
)

VARIANTS = {
    "silver_cork": dict(
        label_zh="原色阳极铝 · 软木",
        label_en="Raw Anodised Al & Cork",
        top_kind="alu",
        top_col=C.hex_col("#C8C5BE"),
        pad_col=C.hex_col("#B5B1A8"),
        ring_col=C.hex_col("#9E8360"),
        base_kind="cork",
    ),
    "fog_ash": dict(
        label_zh="白雾陶釉 · 白蜡木",
        label_en="Warm Fog Ceramic & Ash",
        top_kind="ceramic",
        top_col=C.hex_col("#E5E1D8"),
        pad_col=C.hex_col("#D3CEC4"),
        ring_col=C.hex_col("#9E988E"),
        base_kind="ash",
    ),
    "iron_walnut": dict(
        label_zh="南部铸铁黑 · 胡桃木",
        label_en="Nambu Cast-Black & Walnut",
        top_kind="alu",
        top_col=C.hex_col("#333230"),
        pad_col=C.hex_col("#252423"),
        ring_col=C.hex_col("#9E7E58"),
        base_kind="walnut",
    ),
}

FORM_STUDIES = [
    ("A · 方正厚砖 Thick Slab", dict(w=172.0, d=108.0, r=8.0, base_h=12.0, top_h=20.0)),
    ("B · 跑道胶囊 Capsule Strip", dict(w=206.0, d=92.0, r=45.0, base_h=5.5, top_h=11.0)),
    ("C · 单盘镇纸 Square Stone", dict(w=138.0, d=138.0, r=32.0, base_h=7.0, top_h=15.0)),
    ("D · 定稿比例 Final Bunchin", dict()),
]

CMF = [
    ("微珠喷砂原色阳极铝 Bead-blasted raw anodised Al", "alu_raw"),
    ("葡萄牙高密天然软木 Compressed natural cork", "cork"),
    ("亲肤微绒硅胶承托垫 Matte soft-touch silicone pad", "silicone"),
    ("南部铁器风深炭阳极层 Nambu cast-black anodised Al", "alu_dark"),
]


def materials(variant="silver_cork", on=False):
    v = VARIANTS[variant]
    if v["top_kind"] == "ceramic":
        top_m = C.mat_ceramic("ishi_top_" + variant, v["top_col"], rough=0.36)
    else:
        top_m = C.mat_aluminium("ishi_top_" + variant, v["top_col"], rough=0.31)

    if v["base_kind"] == "cork":
        base_m = C.mat_cork("ishi_cork", C.hex_col("#B68B5E"), C.hex_col("#7C5633"), rough=0.82)
    elif v["base_kind"] == "ash":
        base_m = C.mat_wood("ishi_ash", C.hex_col("#C9AE8A"), C.hex_col("#9E7B54"), scale=86.0)
    else:
        base_m = C.mat_wood("ishi_walnut", C.hex_col("#6B4830"), C.hex_col("#422A1A"), scale=86.0)

    return dict(
        top=top_m,
        base=base_m,
        pad=C.mat_plastic("ishi_pad_" + variant, v["pad_col"], rough=0.68, grain=0.07),
        ring=C.mat_aluminium("ishi_ring_" + variant, v["ring_col"], rough=0.25),
        cord=C.mat_fabric("ishi_cord", C.hex_col("#8A857C"), C.hex_col("#66625B"), rough=0.9, period_mm=0.5),
        weight=C.mat_aluminium("ishi_zinc", C.hex_col("#7A7B7D"), rough=0.42),
        pcb=C.mat_pcb("ishi_pcb"),
        copper=C.mat_copper("ishi_copper"),
        glow=C.mat_emit("ishi_incense_bar", C.hex_col("#FFB062"), 12.0 if on else 1.4),
    )


def cmf_material(key):
    if key == "alu_raw":
        return C.mat_aluminium("s_ialu", VARIANTS["silver_cork"]["top_col"], rough=0.31)
    if key == "cork":
        return C.mat_cork("s_icork", C.hex_col("#B68B5E"), C.hex_col("#7C5633"), rough=0.82)
    if key == "silicone":
        return C.mat_plastic("s_isil", VARIANTS["silver_cork"]["pad_col"], rough=0.68, grain=0.07)
    return C.mat_aluminium("s_idark", VARIANTS["iron_walnut"]["top_col"], rough=0.33)


def build(params=None, variant="silver_cork", on=False):
    p = dict(DEFAULT)
    p.update(params or {})
    M = materials(variant, on=on)
    W, D, R = p["w"], p["d"], p["r"]
    bh = p["base_h"]
    th = p["top_h"]
    gap = p["gap"]
    zt0 = bh + gap
    zt1 = zt0 + th

    # 1. Warm natural cork / wood lower foot block with shadow-gap bevel
    base_sec = C.fillet_polyline(
        [(6.0, 0.0), (2.2, 0.0), (0.2, 1.8), (0.2, bh), (3.0, bh)],
        [0, 0.8, 1.0, 0.6, 0],
        seg=5,
    )
    base = C.sweep_rrect("ishi_base", W, D, R, base_sec, seg=16, cap_start=True, cap_end=True)
    C.assign(base, M["base"])
    C.tag(base, "base", 0.0, "Compressed natural cork base · 天然高密软木底座")

    # 2. Internal 420 g CNC zinc counterweight + PCBA + dual copper Qi2 coils
    weight = C.sweep_rrect("ishi_weight", W - 22.0, D - 22.0, max(R - 9.0, 4.0),
                           [(0, bh + 0.5), (0, bh + 3.2)], seg=10)
    C.assign(weight, M["weight"])
    C.tag(weight, "weight", 30.0, "420 g zinc-alloy paperweight core · 420g 锌合金镇纸配重块", internal=True)

    pcb = C.sweep_rrect("ishi_pcb", W - 28.0, D - 28.0, max(R - 11.0, 4.0),
                        [(0, bh + 4.2), (0, bh + 6.0)], seg=10)
    C.assign(pcb, M["pcb"])
    C.tag(pcb, "pcb", 58.0, "Qi2 dual-controller & optical focus PCBA · 双路快充与光学计时主板", internal=True)

    single_mode = W < 155.0
    cx_main = 0.0 if single_mode else -36.0
    coil1 = C.torus("ishi_coil_main", 21.0, 2.1, (cx_main, 0, bh + 8.5), seg_major=64, seg_minor=20)
    C.assign(coil1, M["copper"])
    C.tag(coil1, "coil_main", 88.0, "15W Qi2 MPP primary copper coil · 15W 磁吸主线圈", internal=True)

    internals = [weight, pcb, coil1]
    if not single_mode:
        coil2 = C.torus("ishi_coil_sub", 13.5, 1.6, (52.0, 0, bh + 8.5), seg_major=56, seg_minor=18)
        C.assign(coil2, M["copper"])
        C.tag(coil2, "coil_sub", 88.0, "5W earbuds auxiliary coil · 5W 耳机副线圈", internal=True)
        internals.append(coil2)

    # 3. CNC bead-blasted anodised aluminium monolith upper housing
    top_sec = C.fillet_polyline(
        [(2.6, zt0), (0.0, zt0 + 0.5), (0.0, zt1 - 1.8), (1.8, zt1), (12.0, zt1)],
        [0, 0.5, 1.4, 1.2, 0],
        seg=6,
    )
    top = C.sweep_rrect("ishi_top", W, D, R, top_sec, seg=18, cap_start=True, cap_end=True)
    C.assign(top, M["top"])
    C.tag(top, "top", 122.0, "CNC bead-blasted anodised Al body · CNC 喷砂阳极铝镇纸上盖")

    # 4. Left Qi2 soft-touch silicone traction pad + hairline brass/anodised magnetic ring
    pad_prof = [
        (0, zt1 - 0.3),
        (35.0, zt1 + 0.15),
        (36.8, zt1 + 0.55),
        (37.5, zt1 + 0.05),
        (0, zt1 - 0.4),
    ]
    pad_main = C.revolve("ishi_pad_main", C.fillet_polyline(pad_prof, [0, 14.0, 0.6, 0.4, 0], 6), segments=112)
    pad_main.location = Vector((cx_main * C.MM, 0, 0))
    C.assign(pad_main, M["pad"])
    C.tag(pad_main, "pad_main", 160.0, "Micro-textured silicone Qi2 cradle · 亲肤硅胶磁吸承托盘")

    mag_ring = C.revolve(
        "ishi_mag_ring",
        [(25.2, zt1 + 0.05), (26.6, zt1 + 0.05), (26.6, zt1 + 0.52), (25.2, zt1 + 0.52)],
        segments=112,
    )
    mag_ring.location = Vector((cx_main * C.MM, 0, 0))
    C.assign(mag_ring, M["ring"])
    C.tag(mag_ring, "mag_ring", 182.0, "Machined magnetic alignment inlay · 精车磁吸对位金属环")

    # 5. Right concave pebble dish for wireless earbuds / everyday objects
    extras = []
    if not single_mode:
        dish_prof = [
            (0, zt1 - 0.2),
            (18.0, zt1 + 0.1),
            (23.5, zt1 + 0.65),
            (24.6, zt1 + 0.05),
            (0, zt1 - 0.3),
        ]
        dish = C.revolve("ishi_dish_sub", C.fillet_polyline(dish_prof, [0, 12.0, 0.8, 0.4, 0], 6), segments=96)
        dish.location = Vector((52.0 * C.MM, 0, 0))
        C.assign(dish, M["pad"])
        C.tag(dish, "dish_sub", 160.0, "Concave earbuds & EDC dish · 耳机与随身物凹盘")
        extras.append(dish)

    # 6. Hair-thin 25-minute 'incense' focus light bar on front bevel
    bar = C.sweep_rrect("ishi_focus_bar", 52.0, 1.4, 0.6, [(0, zt0 + 4.2), (0, zt0 + 5.3)], seg=6)
    bar.location = Vector((cx_main * C.MM, -(D / 2.0 - 0.15) * C.MM, 0))
    C.assign(bar, M["glow"])
    C.tag(bar, "focus_bar", 122.0, "25-min ambient incense timer light · 25分钟呼吸计时微光带")

    # 7. Rear machined strain-relief collar + braided USB-C cable tail
    bush = C.cylinder("ishi_bushing", 3.8, 7.5, (0, D / 2.0, zt0 + 4.8), segments=48, fillet=0.8)
    bush.rotation_euler.x = math.radians(-90)
    C.assign(bush, M["ring"])
    C.tag(bush, "bushing", 122.0, "Machined brass USB-C collar · 精车金属护线套")

    cord_z = zt0 + 4.8
    cord = C.tube_curve(
        "ishi_cord",
        [(0, D / 2.0 + 5.0, cord_z), (4.0, D / 2.0 + 36.0, cord_z - 3.0), (22.0, D / 2.0 + 78.0, 2.2)],
        radius_mm=2.1,
    )
    C.assign(cord, M["cord"])
    C.tag(cord, "cord", 122.0, "Braided linen USB-C power cord · 亚麻编织电源线")

    if on:
        L = C.point_light("ishi_bar_glow", Vector((cx_main * C.MM, -(D / 2.0 + 8.0) * C.MM, (zt0 + 5.0) * C.MM)),
                          power=0.8, radius=0.015, color=C.hex_col("#FFA854"))
        L["part"] = "light"

    return [base, *internals, top, pad_main, mag_ring, *extras, bar, bush, cord]


SHOTS = dict(
    hero=dict(azimuth=-28, elevation=27, lens=95, margin=1.34),
    colorways_el=22,
    detail=dict(azimuth=-20, elevation=38, lens=125, focus="ishi_mag_ring", fstop=3.2, zoom=0.45),
    exploded_cam=dict(azimuth=-30, elevation=18, margin=1.18),
    context="desk_focus",
    context_kw=dict(on=True),
    context_cam=dict(azimuth=-20, elevation=22, lens=58, margin=2.0),
    glow=True,
)
