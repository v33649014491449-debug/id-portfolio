"""
build.py — render / export orchestrator.

usage (from id-portfolio/):
  blender -b --factory-startup --python blender/build.py -- <product> <shots|all> [--samples N] [--pct P]

shots: hero, colorways, detail, exploded, forms, sketch, ortho, context, glow, cmf, glb
"""
import sys, os, math, importlib, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "lib"), os.path.join(HERE, "products")]
import bpy
from mathutils import Vector
import core as C

ALL = ["hero", "colorways", "detail", "exploded", "forms", "sketch", "ortho", "context",
       "glow", "cmf", "glb"]

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("product")
ap.add_argument("shots", nargs="?", default="all")
ap.add_argument("--samples", type=int, default=0)
ap.add_argument("--pct", type=int, default=100)
args = ap.parse_args(argv)

P = importlib.import_module(args.product)
OUT = os.path.join(C.OUT_RENDERS, P.META["id"])
shots = ALL if args.shots == "all" else args.shots.split(",")


def S(n):
    return args.samples or n


def prep(res, samples, **kw):
    C.clear_scene()
    C.setup_render(res=res, samples=S(samples), **kw)
    bpy.context.scene.render.resolution_percentage = args.pct


def visible(parts):
    return [o for o in parts if o.type in {"MESH", "FONT", "CURVE"} and not o.hide_render]


def out(name, fmt="JPEG"):
    return os.path.join(OUT, name + (".jpg" if fmt == "JPEG" else ".png"))


# ---------------------------------------------------------------------------
# props for lifestyle scenes (all sRGB -> linear calibrated)
# ---------------------------------------------------------------------------
def prop_book(name, w, d, h, loc, rot=0.0, cover="#857E73"):
    o = C.sweep_rrect(name, w, d, 1.5, [(0, 0), (0, h)], seg=3)
    C.assign(o, C.principled(name + "_m", C.hex_col(cover), rough=0.82, spec=0.25))
    pages = C.box(name + "_p", w - 4, d - 1, h - 3, (loc[0], loc[1] + 0.6, loc[2] + h / 2))
    C.assign(pages, C.principled(name + "_pg", C.hex_col("#DED8CC"), rough=0.9))
    o.location = Vector(loc) * C.MM
    for x in (o, pages):
        x.rotation_euler.z = math.radians(rot)
    pages.location = o.location + Vector((0, 0.0006, h / 2 * C.MM))
    return [o, pages]


def prop_cup(name, loc, color="#D8D3CA", r=38, h=74):
    prof = [(0, 0), (r - 6, 0), (r, 6), (r + 3, h), (r + 0.8, h), (r - 2.5, 6.5), (0, 7)]
    o = C.revolve(name, C.fillet_polyline(prof, [0, 2, 4, 1.1, 0.8, 4, 0], 6), segments=96)
    C.assign(o, C.mat_ceramic(name + "_m", C.hex_col(color), rough=0.42))
    o.location = Vector(loc) * C.MM
    return [o]


def prop_vase(name, loc, color="#A8A196", h=190):
    prof = [(0, 0), (36, 0), (44, 58), (38, 145), (15, 174), (17, h), (13, h), (11, 178), (0, 178)]
    o = C.revolve(name, C.fillet_polyline(prof, [0, 3, 38, 28, 10, 1, 1, 2, 0], 10), segments=96)
    C.assign(o, C.mat_ceramic(name + "_m", C.hex_col(color), rough=0.58))
    o.location = Vector(loc) * C.MM
    return [o]


def prop_branch(loc):
    o = C.tube_curve("branch", [(0, 0, 140), (-22, 10, 300), (-62, 26, 420)], 1.5)
    o.location = Vector(loc) * C.MM
    C.assign(o, C.principled("branch_m", C.hex_col("#544132"), rough=0.82))
    return [o]


def prop_phone(loc, rot=0.0):
    body = C.sweep_rrect("phone", 72, 148, 11, C.fillet_polyline(
        [(0.6, 0), (0, 0.8), (0, 7.2), (0.6, 8.0)], [0, 0, 0, 0], 2), seg=12)
    C.assign(body, C.mat_aluminium("phone_al", C.hex_col("#555452"), rough=0.32))
    scr = C.sweep_rrect("phone_screen", 70.4, 146.4, 10.2, [(0, 8.0), (0.3, 8.15)], seg=12)
    C.assign(scr, C.mat_glass_dark("phone_glass"))
    for o in (body, scr):
        o.location = Vector(loc) * C.MM
        o.rotation_euler.z = math.radians(rot)
    return [body, scr]


def window_occluder(side=-1, y=0.0):
    m = C.principled("occ", (0.02, 0.02, 0.02), rough=1)
    parts = []
    x = side * 1.15
    for (dy, dz, sy, sz) in [(0, 0.0, 1.4, 0.06), (0, 1.2, 1.4, 0.06), (-0.7, 0.6, 0.06, 1.26),
                             (0.7, 0.6, 0.06, 1.26), (0, 0.6, 0.045, 1.2), (0, 0.6, 1.4, 0.045)]:
        o = C.box("occ", 30, sy * 1000, sz * 1000, (x * 1000, (y + dy) * 1000, (dz + 0.15) * 1000))
        C.assign(o, m)
        o.visible_camera = False
        parts.append(o)
    return parts


def room(kind):
    """Architectural Japanese minimal interior set."""
    wall_hex = {
        "night_desk": "#8B857C",
        "entry_wall": "#D6D0C5",
        "morning_shelf": "#D8D3CA",
        "desk_focus": "#CFC9BF",
    }.get(kind, "#D5CFC5")
    wood = C.mat_wood("table_oak", C.hex_col("#BC9F7B"), C.hex_col("#91724E"), scale=58.0, direction="X")
    parts = []
    if kind != "entry_wall":
        top = C.sweep_rrect("table", 1800, 680, 6, C.fillet_polyline(
            [(0.0, -28), (0, -1), (1.0, 0)], [0, 0.8, 0], 3), seg=4)
        top.location = (0, 0.04, 0)
        C.assign(top, wood)
        parts.append(top)
    wall_y = 140 if kind == "entry_wall" else 360
    wall = C.box("wall", 4000, 40, 3000, (0, wall_y, 1200))
    C.assign(wall, C.mat_plaster("plaster", C.hex_col(wall_hex)))
    parts.append(wall)
    if kind == "entry_wall":
        # Low wooden wainscoting / hallway ledge below speaker
        ledge = C.box("ledge", 1600, 140, 22, (0, 75, -185))
        C.assign(ledge, wood)
        parts.append(ledge)

    if kind == "night_desk":
        C.set_world(C.hex_col("#2A3550"), 0.04)
        C.area_light("moon_fill", (-1.1, -0.9, 1.1), (0, 0, 0.08), power=2.8, size=1.4,
                     color=C.hex_col("#8DA6D6"), spread=105)
        C.area_light("warm_rim", (0.8, 0.5, 0.7), (0, 0, 0.08), power=1.6, size=0.8,
                     color=C.hex_col("#FFD2A6"), spread=95)
    else:
        C.set_world(C.hex_col("#DCE6F2"), 0.08)
        C.sun_light("sun", (56, 0, -58), power=2.2, angle=2.2, color=C.hex_col("#FFF0DC"))
        window_occluder(-1, 0.08)
        C.area_light("sky", (-1.35, -0.75, 1.15), (0, 0.08, 0.08), power=34.0,
                     size=1.3, size_y=1.0, color=C.hex_col("#EBF2FA"), spread=95)
        C.area_light("bounce", (1.15, -1.1, 0.55), (0, 0, 0.08), power=9.0, size=1.5)
    return parts


def props_for(kind):
    if kind == "night_desk":
        prop_book("book1", 148, 210, 18, (185, 45, 0), rot=9, cover="#6C665D")
        prop_book("book2", 138, 196, 14, (190, 50, 18), rot=-5, cover="#BDB6A8")
        prop_cup("cup", (-165, -25, 0), "#D6D0C6")
    elif kind == "morning_shelf":
        prop_vase("vase", (200, 55, 0))
        prop_branch((200, 55, 0))
        prop_cup("cup", (-165, -20, 0), "#E0DBD2", r=34, h=64)
    elif kind == "desk_focus":
        prop_book("notebook", 145, 205, 13, (-195, 25, 0), rot=-7, cover="#ABA396")
        prop_cup("cup", (195, 45, 0), "#52504C", r=36, h=70)
    elif kind == "entry_wall":
        prop_cup("tray_cup", (190, 60, -174), "#D8D2C7", r=32, h=55)


# ---------------------------------------------------------------------------
# shots
# ---------------------------------------------------------------------------
def shot_hero():
    prep((2400, 1600), 224)
    C.studio(bg=P.SHOTS.get("hero_bg"))
    parts = P.build()
    cfg = P.SHOTS["hero"]
    cam = C.camera(lens=cfg["lens"])
    C.frame(cam, visible(parts), cfg["azimuth"], cfg["elevation"], margin=cfg.get("margin", 1.42))
    C.render(out("hero"))


def shot_colorways():
    prep((2400, 1200), 176)
    C.studio()
    keys = list(P.VARIANTS)
    allp = []
    spacing = None
    for i, k in enumerate(keys):
        parts = P.build(variant=k)
        vis = visible(parts)
        if spacing is None:
            a, b = C.world_bbox(vis)
            spacing = max(b.x - a.x, b.y - a.y) * 1.42
        off = (i - (len(keys) - 1) / 2) * spacing
        for o in parts:
            if o.parent is None and o.type != "LIGHT":
                o.location.x += off
        allp += vis
    cam = C.camera(lens=90)
    el = P.SHOTS.get("colorways_el", 14)
    C.frame(cam, allp, -6, el, margin=1.14, aspect=2.0)
    C.render(out("colorways"))


def shot_detail():
    cfg = P.SHOTS["detail"]
    prep((1800, 1800), 224)
    C.studio()
    parts = P.build(**cfg.get("build_kw", {}))
    cam = C.camera(lens=cfg["lens"])
    focus = bpy.data.objects[cfg["focus"]]
    bpy.context.view_layer.update()
    fp = focus.matrix_world.translation.copy()
    ctr, dist = C.frame(cam, visible(parts), cfg["azimuth"], cfg["elevation"], margin=1.2, aspect=1.0)
    d = (cam.location - ctr).normalized()
    cam.location = fp + d * dist * cfg.get("zoom", 0.46)
    C.look_at(cam, fp)
    C.dof(cam, fp, cfg.get("fstop", 3.2))
    C.render(out("detail"))


def shot_exploded():
    prep((1800, 2200), 176)
    C.studio(key=1.05)
    parts = P.build(**P.SHOTS.get("exploded_kw", {}))
    for o in parts:
        if o.get("explode_show"):
            o.hide_render = False
        ex = o.get("explode_x", 0.0)
        ey = o.get("explode_y", 0.0)
        ez = o.get("explode_z", o.get("explode", 0.0))
        if o.parent is None:
            o.location += Vector((ex, ey, ez)) * C.MM
    vis = visible(parts)
    a, b = C.world_bbox(vis)
    if a.z < 0.032:
        lift = 0.035 - a.z
        for o in parts:
            if o.parent is None and o.type != "LIGHT":
                o.location.z += lift
        a, b = C.world_bbox(vis)
    if P.SHOTS.get("explode_axis", "Z") == "Z":
        axis = C.cylinder("axis", 0.30, (b.z - a.z) * 1000 + 36, (0, 0, a.z * 1000 - 18), segments=12)
        C.assign(axis, C.principled("axis_m", C.hex_col("#7A7670"), rough=0.6))
    cam = C.camera(lens=90)
    ecfg = P.SHOTS.get("exploded_cam", dict(azimuth=-28, elevation=12, margin=1.18))
    C.frame(cam, vis, ecfg["azimuth"], ecfg["elevation"], margin=ecfg.get("margin", 1.18), aspect=1800 / 2200)
    C.render(out("exploded"))


def shot_forms():
    for i, (label, prm) in enumerate(P.FORM_STUDIES):
        prep((1200, 1200), 112, bloom=False)
        C.studio(bg=C.hex_col("#DEDAD2"))
        parts = P.build(params=prm)
        C.clay_override(C.hex_col("#CFCBC3"))
        cam = C.camera(lens=90)
        cfg = P.SHOTS["hero"]
        C.frame(cam, visible(parts), cfg["azimuth"], cfg["elevation"], margin=1.42, aspect=1.0)
        C.render(out("form_%d" % (i + 1)))


def shot_sketch():
    prep((2000, 1400), 24, bloom=False)
    parts = P.build()
    C.line_drawing(thickness=2.0, sketchy=True)
    cam = C.camera(lens=65)
    cfg = P.SHOTS["hero"]
    C.frame(cam, visible(parts), cfg["azimuth"] - 6, cfg["elevation"] + 8, margin=1.38, aspect=2000 / 1400)
    C.render(out("sketch", "PNG"), "PNG")


def shot_ortho():
    views = dict(front=(0, 0), side=(90, 0), top=(0, 89.99))
    for name, (az, el) in views.items():
        prep((1400, 1400), 16, bloom=False)
        parts = P.build()
        C.line_drawing(thickness=1.35, sketchy=False)
        cam = C.camera()
        cam.data.type = "ORTHO"
        vis = visible(parts)
        a, b = C.world_bbox(vis)
        cam.data.ortho_scale = max((b - a).x, (b - a).y, (b - a).z) * 1.38
        C.frame(cam, vis, az, el)
        C.render(out("ortho_" + name, "PNG"), "PNG")


def shot_context():
    kind = P.SHOTS["context"]
    night = kind == "night_desk"
    prep((2400, 1600), 256, exposure=0.25 if night else 0.0,
         look="AgX - Medium High Contrast")
    room(kind)
    props_for(kind)
    parts = P.build(**P.SHOTS.get("context_kw", dict(on=night)))
    cfg = P.SHOTS.get("context_cam", dict(azimuth=-22, elevation=15, lens=58, margin=2.1))
    cam = C.camera(lens=cfg["lens"])
    C.frame(cam, visible(parts), cfg["azimuth"], cfg["elevation"], margin=cfg["margin"])
    C.render(out("context"))


def shot_glow():
    if not P.SHOTS.get("glow"):
        return
    prep((2400, 1600), 256, exposure=0.15)
    C.cyclorama(C.hex_col("#2B2927"))
    C.set_world(C.hex_col("#262D3D"), 0.03)
    C.area_light("rim", (0.65, 1.15, 1.15), (0, 0, 0.08), power=7.5, size=0.35, size_y=1.3)
    C.area_light("soft_fill", (-1.2, -1.0, 1.0), (0, 0, 0.06), power=3.2, size=1.2, color=C.hex_col("#AFC4E8"))
    parts = P.build(on=True)
    cfg = P.SHOTS["hero"]
    cam = C.camera(lens=cfg["lens"])
    C.frame(cam, visible(parts), cfg["azimuth"] + 8, cfg["elevation"] - 2, margin=1.48)
    C.render(out("glow"))


def shot_cmf():
    prep((2400, 1000), 176, bloom=False)
    C.studio(bg=C.hex_col("#DDD8CF"))
    tiles = []
    n = len(P.CMF)
    for i, (label, key) in enumerate(P.CMF):
        # Soft pillowed industrial CMF sample puck (82x82mm with recessed inner dish)
        t = C.sweep_rrect(
            "tile%d" % i, 82, 82, 14,
            C.fillet_polyline([(1.2, 0), (0, 1.0), (0, 6.5), (1.8, 8.0), (40.5, 8.0)],
                              [0, 0.8, 1.6, 0.8, 0], 6)[:-1],
            seg=12,
        )
        t.location = (((i - (n - 1) / 2) * 104) * C.MM, 0, 0)
        C.assign(t, P.cmf_material(key))
        tiles.append(t)
    cam = C.camera(lens=95)
    C.frame(cam, tiles, 0, 42, margin=1.08, aspect=2400 / 1000)
    C.render(out("cmf"))


def shot_glb():
    C.clear_scene()
    parts = P.build(**P.SHOTS.get("glb_kw", {}))
    keep = [o for o in parts if o.type in {"MESH", "FONT", "CURVE"}]
    C.export_glb(keep, os.path.join(C.OUT_MODELS, P.META["id"] + ".glb"))


FN = dict(hero=shot_hero, colorways=shot_colorways, detail=shot_detail, exploded=shot_exploded,
          forms=shot_forms, sketch=shot_sketch, ortho=shot_ortho, context=shot_context,
          glow=shot_glow, cmf=shot_cmf, glb=shot_glb)

for s in shots:
    print("=== shot:", s)
    FN[s]()
print("=== done", P.META["id"], shots)
