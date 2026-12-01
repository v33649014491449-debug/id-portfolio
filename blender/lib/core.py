"""
core.py - shared parametric modeling / material / studio / render toolkit
for the industrial-design portfolio pipeline (Blender 4.5 LTS, Cycles).

All product dimensions are written in millimetres and converted with MM.
Colors passed via hex_col("#RRGGBB") or srgb(r,g,b) are converted from
perceptual sRGB to scene-linear RGB for physically accurate CMF rendering.
"""
import bpy, bmesh, math, os, json
from mathutils import Vector

MM = 0.001
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_RENDERS = os.path.join(ROOT, "renders")
OUT_MODELS = os.path.join(ROOT, "models")
FONT_DIGITS = r"C:\Windows\Fonts\bahnschrift.ttf"


# ----------------------------------------------------------------------------
# colour helpers (sRGB -> scene linear)
# ----------------------------------------------------------------------------
def _c2lin(c):
    c = max(0.0, min(1.0, float(c)))
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def srgb(r, g, b):
    """Convert 0..1 perceptual sRGB tuple to scene-linear RGB."""
    return (_c2lin(r), _c2lin(g), _c2lin(b))


def hex_col(h):
    """Convert '#RRGGBB' perceptual hex string to scene-linear RGB tuple."""
    h = h.lstrip("#")
    return srgb(int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


# ----------------------------------------------------------------------------
# scene housekeeping
# ----------------------------------------------------------------------------
def clear_scene():
    scn = bpy.context.scene
    scn.use_nodes = False
    for coll in (bpy.data.objects, bpy.data.meshes, bpy.data.materials, bpy.data.lights,
                 bpy.data.cameras, bpy.data.curves, bpy.data.images, bpy.data.node_groups,
                 bpy.data.linestyles):
        for item in list(coll):
            try:
                coll.remove(item)
            except Exception:
                pass
    vl = bpy.context.view_layer
    vl.material_override = None
    scn.render.use_freestyle = False
    if scn.world is None:
        scn.world = bpy.data.worlds.new("World")


def link(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def mesh_from_bm(name, bm, smooth=True, sharp_angle=32.0):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-7)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
        if hasattr(me, "set_sharp_from_angle"):
            me.set_sharp_from_angle(angle=math.radians(sharp_angle))
    obj = bpy.data.objects.new(name, me)
    return link(obj)


# ----------------------------------------------------------------------------
# 2D profile helpers
# ----------------------------------------------------------------------------
def fillet_polyline(pts, radii, seg=10):
    """Round the interior corners of an open 2D polyline.
    pts: [(x,y)...]; radii: per-point fillet radius (endpoints ignored)."""
    pts = [Vector(p) for p in pts]
    out = [pts[0].copy()]
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]
        r = radii[i] if i < len(radii) else 0
        a, b = (p0 - p1), (p2 - p1)
        la, lb = a.length, b.length
        if r <= 0 or la < 1e-9 or lb < 1e-9:
            out.append(p1.copy())
            continue
        a.normalize()
        b.normalize()
        ang = a.angle(b)
        if ang < 1e-3 or abs(ang - math.pi) < 1e-3:
            out.append(p1.copy())
            continue
        t = r / math.tan(ang / 2)
        lim_a = la * (0.48 if i - 1 > 0 else 0.96)
        lim_b = lb * (0.48 if i + 1 < len(pts) - 1 else 0.96)
        t = min(t, lim_a, lim_b)
        r_eff = t * math.tan(ang / 2)
        s, e = p1 + a * t, p1 + b * t
        bis = (a + b).normalized()
        c = p1 + bis * (r_eff / math.sin(ang / 2))
        v1, v2 = s - c, e - c
        total = v1.angle(v2)
        sgn = 1 if (v1.x * v2.y - v1.y * v2.x) > 0 else -1
        for k in range(seg + 1):
            th = sgn * total * k / seg
            ca, sa = math.cos(th), math.sin(th)
            out.append(Vector((c.x + v1.x * ca - v1.y * sa, c.y + v1.x * sa + v1.y * ca)))
    out.append(pts[-1].copy())
    clean = [out[0]]
    for p in out[1:]:
        if (p - clean[-1]).length > 1e-6:
            clean.append(p)
    return [(p.x, p.y) for p in clean]


def arc_pts(cx, cy, r, a0_deg, a1_deg, seg=24):
    return [(cx + r * math.cos(math.radians(a0_deg + (a1_deg - a0_deg) * k / seg)),
             cy + r * math.sin(math.radians(a0_deg + (a1_deg - a0_deg) * k / seg)))
            for k in range(seg + 1)]


def rrect_loop(w, d, r, seg=12):
    """Rounded rectangle loop (constant vertex count = 4*(seg+1))."""
    r = max(min(r, w / 2 - 1e-3, d / 2 - 1e-3), 1e-3)
    pts = []
    for cx, cy, a0 in ((w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90),
                       (-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270)):
        for k in range(seg + 1):
            a = math.radians(a0 + 90 * k / seg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def superellipse_loop(w, d, n=3.2, seg=96):
    """Fukasawa '±0 / Super Normal' squircle loop |2x/w|^n + |2y/d|^n = 1."""
    pts = []
    for k in range(seg):
        a = 2 * math.pi * k / seg
        ca, sa = math.cos(a), math.sin(a)
        x = (w / 2) * (1 if ca >= 0 else -1) * (abs(ca) ** (2.0 / n))
        y = (d / 2) * (1 if sa >= 0 else -1) * (abs(sa) ** (2.0 / n))
        pts.append((x, y))
    return pts


# ----------------------------------------------------------------------------
# 3D generators (inputs in mm)
# ----------------------------------------------------------------------------
def revolve(name, profile, segments=128, smooth=True, sharp_angle=32.0):
    """Lathe a (r, z) profile around Z. Points with r==0 become poles."""
    bm = bmesh.new()
    rings = []
    for r, z in profile:
        if r < 1e-6:
            rings.append([bm.verts.new((0, 0, z * MM))])
        else:
            rings.append([bm.verts.new((r * MM * math.cos(2 * math.pi * k / segments),
                                        r * MM * math.sin(2 * math.pi * k / segments), z * MM))
                          for k in range(segments)])
    n = segments
    for i in range(len(rings) - 1):
        A, B = rings[i], rings[i + 1]
        if len(A) == 1 and len(B) == 1:
            continue
        try:
            if len(A) == 1:
                for k in range(n):
                    bm.faces.new((A[0], B[(k + 1) % n], B[k]))
            elif len(B) == 1:
                for k in range(n):
                    bm.faces.new((A[k], A[(k + 1) % n], B[0]))
            else:
                for k in range(n):
                    bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
        except ValueError:
            pass
    return mesh_from_bm(name, bm, smooth, sharp_angle)


def sweep_rrect(name, w, d, r, section, seg=14, cap_start=True, cap_end=True,
                smooth=True, sharp_angle=32.0):
    """Sweep a section [(inset, z), ...] around a rounded rectangle w x d (corner r)."""
    bm = bmesh.new()
    loops = []
    for inset, z in section:
        pts = rrect_loop(max(w - 2 * inset, 0.2), max(d - 2 * inset, 0.2), max(r - inset, 0.05), seg)
        loops.append([bm.verts.new((x * MM, y * MM, z * MM)) for x, y in pts])
    n = len(loops[0])
    for i in range(len(loops) - 1):
        A, B = loops[i], loops[i + 1]
        for k in range(n):
            try:
                bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
            except ValueError:
                pass
    if cap_start:
        bm.faces.new(list(reversed(loops[0])))
    if cap_end:
        bm.faces.new(loops[-1])
    return mesh_from_bm(name, bm, smooth, sharp_angle)


def sweep_superellipse(name, w, d, exp_n, section, seg=96, cap_start=True, cap_end=True,
                       smooth=True, sharp_angle=32.0):
    """Sweep [(inset, z), ...] along a superellipse loop (soft pillow / ±0 body)."""
    bm = bmesh.new()
    loops = []
    for inset, z in section:
        pts = superellipse_loop(max(w - 2 * inset, 0.4), max(d - 2 * inset, 0.4), exp_n, seg)
        loops.append([bm.verts.new((x * MM, y * MM, z * MM)) for x, y in pts])
    n = len(loops[0])
    for i in range(len(loops) - 1):
        A, B = loops[i], loops[i + 1]
        for k in range(n):
            try:
                bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
            except ValueError:
                pass
    if cap_start:
        bm.faces.new(list(reversed(loops[0])))
    if cap_end:
        bm.faces.new(loops[-1])
    return mesh_from_bm(name, bm, smooth, sharp_angle)


def box(name, sx, sy, sz, loc=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * sx * MM, v.co.y * sy * MM, v.co.z * sz * MM))
    o = mesh_from_bm(name, bm, smooth=False)
    o.location = Vector(loc) * MM
    return o


def cylinder(name, r, h, loc=(0, 0, 0), segments=64, fillet=0.0):
    prof = [(0, 0), (r, 0), (r, h), (0, h)]
    if fillet > 0:
        prof = fillet_polyline(prof, [0, fillet, fillet, 0], seg=6)
    o = revolve(name, prof, segments)
    o.location = Vector(loc) * MM
    return o


def torus(name, R, r, loc=(0, 0, 0), seg_major=72, seg_minor=28):
    bm = bmesh.new()
    rings = []
    for i in range(seg_major):
        a = 2 * math.pi * i / seg_major
        ring = []
        for j in range(seg_minor):
            b = 2 * math.pi * j / seg_minor
            x = (R + r * math.cos(b)) * math.cos(a)
            y = (R + r * math.cos(b)) * math.sin(a)
            z = r * math.sin(b)
            ring.append(bm.verts.new((x * MM, y * MM, z * MM)))
        rings.append(ring)
    for i in range(seg_major):
        A, B = rings[i], rings[(i + 1) % seg_major]
        for j in range(seg_minor):
            bm.faces.new((A[j], B[j], B[(j + 1) % seg_minor], A[(j + 1) % seg_minor]))
    o = mesh_from_bm(name, bm)
    o.location = Vector(loc) * MM
    return o


def tube_curve(name, pts_mm, radius_mm, closed=False, res_u=24, bevel_res=6):
    """Smooth 3D cord / leather strap / cable along control points (mm)."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.resolution_u = res_u
    cu.bevel_depth = radius_mm * MM
    cu.bevel_resolution = bevel_res
    cu.use_fill_caps = not closed
    sp = cu.splines.new("BEZIER")
    sp.use_cyclic_u = closed
    sp.bezier_points.add(len(pts_mm) - 1)
    for bp, p in zip(sp.bezier_points, pts_mm):
        bp.co = Vector(p) * MM
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    o = link(bpy.data.objects.new(name, cu))
    return o


def text_obj(name, body, size_mm, loc=(0, 0, 0), rot=(0, 0, 0), font_path=None, extrude=0.0):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.size = size_mm * MM
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.extrude = extrude * MM
    fp = font_path or FONT_DIGITS
    if os.path.exists(fp):
        cu.font = bpy.data.fonts.load(fp, check_existing=True)
    o = bpy.data.objects.new(name, cu)
    o.location = Vector(loc) * MM
    o.rotation_euler = rot
    return link(o)


def bevel(obj, width_mm, segments=4, angle=40):
    m = obj.modifiers.new("Bevel", "BEVEL")
    m.width = width_mm * MM
    m.segments = segments
    m.limit_method = "ANGLE"
    m.angle_limit = math.radians(angle)
    m.harden_normals = False
    return m


def tag(obj, part, explode=0.0, label="", internal=False, explode_vec=None):
    """Store part metadata (exploded-view offset in mm, label for diagrams & GLB)."""
    obj["part"] = part
    obj["explode"] = float(explode)
    if explode_vec is not None:
        obj["explode_x"] = float(explode_vec[0])
        obj["explode_y"] = float(explode_vec[1])
        obj["explode_z"] = float(explode_vec[2])
    obj["label"] = label or part
    if internal:
        obj.hide_render = True
        obj["explode_show"] = True
        obj["internal"] = True
    return obj


# ----------------------------------------------------------------------------
# materials (Principled BSDF v2, Blender 4.x input names)
# ----------------------------------------------------------------------------
def _set(b, key, val):
    if key in b.inputs:
        b.inputs[key].default_value = val


def principled(name, color=(0.5, 0.5, 0.5), rough=0.5, metal=0.0, coat=0.0, coat_rough=0.05,
               trans=0.0, sss=0.0, sss_radius=(1.0, 0.85, 0.7), sss_scale=0.005, ior=1.49,
               spec=0.5, sheen=0.0, emission=None, emission_strength=0.0, aniso=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    _set(b, "Base Color", (*color, 1.0))
    _set(b, "Roughness", rough)
    _set(b, "Metallic", metal)
    _set(b, "IOR", ior)
    _set(b, "Specular IOR Level", spec)
    _set(b, "Coat Weight", coat)
    _set(b, "Coat Roughness", coat_rough)
    _set(b, "Transmission Weight", trans)
    _set(b, "Subsurface Weight", sss)
    _set(b, "Subsurface Radius", sss_radius)
    _set(b, "Subsurface Scale", sss_scale)
    _set(b, "Sheen Weight", sheen)
    _set(b, "Anisotropic", aniso)
    if emission is not None:
        _set(b, "Emission Color", (*emission, 1.0))
        _set(b, "Emission Strength", emission_strength)
    m["web"] = json.dumps(dict(
        color=list(color), rough=rough, metal=metal, trans=trans,
        sss=sss, ior=ior, coat=coat,
        emission=list(emission) if emission else None,
        emission_strength=emission_strength,
    ))
    m.diffuse_color = (*color, 1.0)
    return m


def _bump(nt, b, height_socket, strength=0.2, distance=0.0005):
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = distance
    nt.links.new(height_socket, bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return bump


def _objcoord(nt):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    return tc.outputs["Object"]


def mat_plastic(name, color, rough=0.48, grain=0.05):
    """Matte PP/ABS with fine VDI-24 mould texture."""
    m = principled(name, color, rough=rough, spec=0.45, coat=0.0, ior=1.49)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 3600.0
    nz.inputs["Detail"].default_value = 3.0
    nt.links.new(_objcoord(nt), nz.inputs["Vector"])
    _bump(nt, b, nz.outputs["Fac"], strength=grain, distance=0.00018)
    return m


def mat_ceramic(name, color, rough=0.34):
    """Unglazed / satin biscuit stoneware."""
    m = principled(name, color, rough=rough, spec=0.48, coat=0.12, coat_rough=0.28, sss=0.08, sss_scale=0.003)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1100.0
    nz.inputs["Detail"].default_value = 4.0
    nt.links.new(_objcoord(nt), nz.inputs["Vector"])
    _bump(nt, b, nz.outputs["Fac"], strength=0.045, distance=0.00025)
    return m


def mat_aluminium(name, color=(0.56, 0.56, 0.55), rough=0.32, aniso=0.12):
    """Bead-blasted anodised aluminium."""
    m = principled(name, color, rough=rough, metal=1.0, aniso=aniso)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 6500.0
    nz.inputs["Detail"].default_value = 2.0
    nt.links.new(_objcoord(nt), nz.inputs["Vector"])
    _bump(nt, b, nz.outputs["Fac"], strength=0.04, distance=0.00008)
    return m


def mat_milky(name, color=(0.76, 0.74, 0.70), rough=0.32, glow=None, glow_strength=0.0,
              gloss_coat=0.25, scale=0.012, trans=0.18):
    """Acid-etched opal glass / frosted milky PP (Fukasawa signature translucent material)."""
    return principled(name, color, rough=rough, trans=trans, sss=0.85,
                      sss_radius=(1.0, 0.86, 0.72), sss_scale=scale,
                      coat=gloss_coat, coat_rough=0.08, ior=1.50,
                      emission=glow, emission_strength=glow_strength)


def mat_wood(name, light=(0.48, 0.34, 0.20), dark=(0.28, 0.18, 0.10), scale=95.0, rough=0.52,
             direction="X"):
    m = principled(name, light, rough=rough, spec=0.42, coat=0.10, coat_rough=0.32)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    oc = _objcoord(nt)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0, 6.5, 1.2) if direction == "X" else (6.5, 1.0, 1.2)
    nt.links.new(oc, mp.inputs["Vector"])
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = "BANDS"
    wv.bands_direction = "Y" if direction == "X" else "X"
    wv.inputs["Scale"].default_value = scale
    wv.inputs["Distortion"].default_value = 5.5
    wv.inputs["Detail"].default_value = 4.0
    wv.inputs["Detail Scale"].default_value = 1.6
    nt.links.new(mp.outputs["Vector"], wv.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 340.0
    nz.inputs["Detail"].default_value = 6.0
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    add = nt.nodes.new("ShaderNodeMix")
    add.data_type = "FLOAT"
    add.inputs["Factor"].default_value = 0.28
    nt.links.new(wv.outputs["Fac"], add.inputs["A"])
    nt.links.new(nz.outputs["Fac"], add.inputs["B"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.22
    ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].position = 0.84
    ramp.color_ramp.elements[1].color = (*light, 1)
    nt.links.new(add.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    _bump(nt, b, add.outputs["Result"], strength=0.07, distance=0.00025)
    return m


def mat_cork(name, light=(0.44, 0.29, 0.16), dark=(0.22, 0.13, 0.06), rough=0.82):
    """Natural compressed cork base."""
    m = principled(name, light, rough=rough, spec=0.25, sheen=0.15)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    oc = _objcoord(nt)
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 520.0
    nt.links.new(oc, vor.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 900.0
    nz.inputs["Detail"].default_value = 5.0
    nt.links.new(oc, nz.inputs["Vector"])
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "FLOAT"
    mx.inputs["Factor"].default_value = 0.45
    nt.links.new(vor.outputs["Distance"], mx.inputs["A"])
    nt.links.new(nz.outputs["Fac"], mx.inputs["B"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = (*dark, 1)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = (*light, 1)
    nt.links.new(mx.outputs["Result"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    _bump(nt, b, mx.outputs["Result"], strength=0.22, distance=0.00035)
    return m


def mat_fabric(name, color, color2=None, rough=0.88, period_mm=0.9):
    """Knitted acoustic fabric: crisp criss-cross weave bump + heather yarn + sheen."""
    color2 = color2 or tuple(c * 0.72 for c in color)
    m = principled(name, color, rough=rough, sheen=0.65, spec=0.28)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    oc = _objcoord(nt)
    sc = 2 * math.pi / (8 * period_mm * MM)
    w1 = nt.nodes.new("ShaderNodeTexWave")
    w1.bands_direction = "X"
    w1.inputs["Scale"].default_value = sc
    w2 = nt.nodes.new("ShaderNodeTexWave")
    w2.bands_direction = "Z"
    w2.inputs["Scale"].default_value = sc
    for w in (w1, w2):
        w.inputs["Distortion"].default_value = 0.35
        nt.links.new(oc, w.inputs["Vector"])
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(w1.outputs["Fac"], mul.inputs[0])
    nt.links.new(w2.outputs["Fac"], mul.inputs[1])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 850.0
    nt.links.new(oc, nz.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*color2, 1)
    ramp.color_ramp.elements[1].color = (*color, 1)
    ramp.color_ramp.elements[0].position = 0.32
    ramp.color_ramp.elements[1].position = 0.68
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    _bump(nt, b, mul.outputs[0], strength=0.45, distance=0.00035)
    return m


def mat_leather(name, color=(0.35, 0.22, 0.13), rough=0.58):
    """Vegetable-tanned leather strap."""
    m = principled(name, color, rough=rough, spec=0.42, sheen=0.12, coat=0.08, coat_rough=0.35)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 1800.0
    nt.links.new(_objcoord(nt), vor.inputs["Vector"])
    _bump(nt, b, vor.outputs["Distance"], strength=0.12, distance=0.0002)
    return m


def mat_rubber(name, color=(0.04, 0.04, 0.042)):
    return mat_plastic(name, color, rough=0.72, grain=0.06)


def mat_pcb(name):
    """Matte dark-olive/slate engineering PCBA."""
    return mat_plastic(name, hex_col("#273A32"), rough=0.42, grain=0.03)


def mat_copper(name):
    return mat_aluminium(name, hex_col("#C87D55"), rough=0.26, aniso=0.25)


def mat_glass_dark(name):
    return principled(name, (0.008, 0.008, 0.01), rough=0.04, spec=0.6, coat=1.0, coat_rough=0.02)


def mat_emit(name, color, strength):
    return principled(name, color, rough=0.35, emission=color, emission_strength=strength)


def mat_plaster(name, color=(0.56, 0.53, 0.49)):
    m = principled(name, color, rough=0.92, spec=0.22)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 55.0
    nz.inputs["Detail"].default_value = 10.0
    nt.links.new(_objcoord(nt), nz.inputs["Vector"])
    _bump(nt, b, nz.outputs["Fac"], strength=0.10, distance=0.0018)
    return m


def assign(obj, mat):
    if obj.data is None:
        return obj
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return obj


# ----------------------------------------------------------------------------
# studio, lights, camera (KeyShot / Industrial Facility calibrated lighting)
# ----------------------------------------------------------------------------
def set_world(color=(0.55, 0.55, 0.56), strength=0.06):
    w = bpy.context.scene.world
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*color, 1)
    bg.inputs["Strength"].default_value = strength


def cyclorama(color=None, width=8.0, depth=5.0, height=4.0, radius=1.1, back=1.8):
    """Seamless infinity cove (metres). Default = MUJI warm stone #DAD5CC."""
    if color is None:
        color = hex_col("#D8D3CA")
    prof = [(-depth, 0.0), (back - radius, 0.0)]
    prof += [(back - radius + radius * math.sin(math.radians(a)),
              radius - radius * math.cos(math.radians(a))) for a in range(5, 91, 5)]
    prof += [(back, height)]
    bm = bmesh.new()
    rows = []
    for y, z in prof:
        rows.append((bm.verts.new((-width / 2, y, z)), bm.verts.new((width / 2, y, z))))
    for i in range(len(rows) - 1):
        a, b = rows[i], rows[i + 1]
        bm.faces.new((a[0], a[1], b[1], b[0]))
    me = bpy.data.meshes.new("cyc")
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    o = link(bpy.data.objects.new("cyclorama", me))
    assign(o, principled("cyc_mat", color, rough=0.88, spec=0.20))
    return o


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def area_light(name, loc, target=(0, 0, 0), power=45.0, size=1.0, size_y=None,
               color=(1, 1, 1), spread=95.0):
    ld = bpy.data.lights.new(name, "AREA")
    ld.energy = power
    ld.color = color
    if size_y:
        ld.shape = "RECTANGLE"
        ld.size = size
        ld.size_y = size_y
    else:
        ld.shape = "DISK"
        ld.size = size
    ld.spread = math.radians(spread)
    o = link(bpy.data.objects.new(name, ld))
    o.location = loc
    look_at(o, target)
    return o


def sun_light(name, rot_deg, power=2.5, angle=2.0, color=(1, 0.95, 0.88)):
    ld = bpy.data.lights.new(name, "SUN")
    ld.energy = power
    ld.angle = math.radians(angle)
    ld.color = color
    o = link(bpy.data.objects.new(name, ld))
    o.rotation_euler = [math.radians(a) for a in rot_deg]
    return o


def point_light(name, loc, power=2.5, radius=0.02, color=(1, 0.78, 0.52)):
    ld = bpy.data.lights.new(name, "POINT")
    ld.energy = power
    ld.shadow_soft_size = radius
    ld.color = color
    o = link(bpy.data.objects.new(name, ld))
    o.location = loc
    return o


def studio(bg=None, key=1.0, warm=True):
    """Calibrated three-point + top softbox + negative-fill card product studio."""
    cyclorama(bg)
    set_world((0.55, 0.56, 0.58), 0.03 * key)
    kc = (1.0, 0.96, 0.91) if warm else (1.0, 1.0, 1.0)
    # Soft directional key from front-left-top (calibrated so #D8D3CA cyc stays warm stone)
    area_light("key", (-1.15, -0.95, 1.25), (0, 0, 0.06), power=21 * key,
               size=1.05, size_y=0.85, color=kc, spread=80)
    # Gentle cool fill on shadow side (4.5:1 key-to-fill ratio)
    area_light("fill", (1.45, -0.85, 0.55), (0, 0, 0.06), power=4.8 * key,
               size=1.5, color=(0.94, 0.97, 1.0), spread=115)
    # Crisp edge / rim strip light behind right shoulder
    area_light("rim", (0.65, 1.05, 1.10), (0, 0, 0.07), power=15 * key,
               size=0.30, size_y=1.25, color=(1.0, 0.99, 0.97), spread=68)
    # Overhead specular softbox for clean top bevel highlights
    area_light("top", (-0.10, -0.10, 1.55), (0, 0, 0.04), power=7.5 * key,
               size=0.85, size_y=0.60, color=(1, 1, 1), spread=76)
    # Negative-fill black card out of camera on +X (visible_shadow=False so no floor artifact!)
    neg = box("neg_fill", 12, 650, 650, (460, -20, 320))
    assign(neg, principled("neg_mat", (0.01, 0.01, 0.01), rough=1.0, spec=0.0))
    neg.visible_camera = False
    neg.visible_shadow = False


def world_bbox(objs):
    bpy.context.view_layer.update()
    mn = Vector((1e9, 1e9, 1e9))
    mx = Vector((-1e9, -1e9, -1e9))
    found = False
    for o in objs:
        if o.type not in {"MESH", "FONT", "CURVE"}:
            continue
        found = True
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            mn = Vector(map(min, mn, w))
            mx = Vector(map(max, mx, w))
    if not found:
        return Vector((-0.05, -0.05, 0)), Vector((0.05, 0.05, 0.1))
    return mn, mx


def camera(name="cam", lens=90.0):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.sensor_width = 36.0
    cd.clip_start = 0.005
    cd.clip_end = 100
    o = link(bpy.data.objects.new(name, cd))
    bpy.context.scene.camera = o
    return o


def frame(cam, objs, azimuth=-32.0, elevation=17.0, margin=1.35, target=None, aspect=1.5,
          shift_z=0.0):
    """Place the camera on a sphere around the objects so they fit the frame."""
    mn, mx = world_bbox(objs)
    ctr = (mn + mx) / 2 if target is None else Vector(target)
    rad = (mx - mn).length / 2
    lens = cam.data.lens
    if cam.data.type == "ORTHO":
        dist = rad * 6
    else:
        half = math.atan((36.0 / 2) / lens)
        half_v = math.atan(math.tan(half) / aspect) if aspect >= 1 else half
        dist = rad * margin / math.sin(half_v)
    az, el = math.radians(azimuth), math.radians(elevation)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam.location = ctr + d * dist
    look_at(cam, ctr + Vector((0, 0, shift_z)))
    return ctr, dist


def dof(cam, focus_point, fstop=3.2):
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (Vector(focus_point) - cam.location).length
    cam.data.dof.aperture_fstop = fstop


# ----------------------------------------------------------------------------
# render & compositor
# ----------------------------------------------------------------------------
def setup_compositor(bloom=True):
    scn = bpy.context.scene
    scn.use_nodes = True
    nt = scn.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new("CompositorNodeRLayers")
    cp = nt.nodes.new("CompositorNodeComposite")
    if bloom:
        gl = nt.nodes.new("CompositorNodeGlare")
        if hasattr(gl, "glare_type"):
            gl.glare_type = "FOG_GLOW"
        if hasattr(gl, "quality"):
            gl.quality = "HIGH"
        if hasattr(gl, "threshold"):
            gl.threshold = 1.15
        if hasattr(gl, "size"):
            gl.size = 7
        if hasattr(gl, "mix"):
            gl.mix = -0.65
        nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
        nt.links.new(gl.outputs["Image"], cp.inputs["Image"])
    else:
        nt.links.new(rl.outputs["Image"], cp.inputs["Image"])


def setup_render(res=(2400, 1600), samples=192, look="AgX - Medium High Contrast", exposure=0.0,
                 view="AgX", transparent=False, bloom=True):
    scn = bpy.context.scene
    scn.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    try:
        prefs.compute_device_type = "OPTIX"
        prefs.get_devices()
        for d in prefs.devices:
            d.use = d.type == "OPTIX"
        scn.cycles.device = "GPU"
    except Exception:
        scn.cycles.device = "CPU"
    scn.cycles.samples = samples
    scn.cycles.use_adaptive_sampling = True
    scn.cycles.adaptive_threshold = 0.008
    scn.cycles.use_denoising = True
    scn.cycles.denoiser = "OPENIMAGEDENOISE"
    if hasattr(scn.cycles, "denoising_use_gpu"):
        scn.cycles.denoising_use_gpu = True
    scn.cycles.max_bounces = 12
    scn.cycles.transmission_bounces = 12
    scn.cycles.sample_clamp_indirect = 8.0
    scn.cycles.caustics_reflective = False
    scn.cycles.caustics_refractive = False
    scn.cycles.blur_glossy = 1.0
    scn.render.resolution_x, scn.render.resolution_y = res
    scn.render.resolution_percentage = 100
    scn.render.film_transparent = transparent
    scn.view_settings.view_transform = view
    try:
        scn.view_settings.look = look if view == "AgX" else "None"
    except TypeError:
        scn.view_settings.look = "None"
    scn.view_settings.exposure = exposure
    scn.render.image_settings.file_format = "JPEG"
    scn.render.image_settings.quality = 94
    scn.render.image_settings.color_mode = "RGB"
    setup_compositor(bloom=bloom)


def render(path, fmt="JPEG"):
    scn = bpy.context.scene
    os.makedirs(os.path.dirname(path), exist_ok=True)
    scn.render.image_settings.file_format = fmt
    if fmt == "PNG":
        scn.render.image_settings.color_mode = "RGBA" if scn.render.film_transparent else "RGB"
        scn.render.image_settings.compression = 50
    scn.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("[render] ->", path)


# ----------------------------------------------------------------------------
# line-drawing (Freestyle) for sketches & orthographic drawings
# ----------------------------------------------------------------------------
def line_drawing(thickness=1.8, sketchy=True, color=(0.11, 0.11, 0.12), paper=None,
                 crease_deg=142.0):
    scn = bpy.context.scene
    scn.use_nodes = False
    vl = bpy.context.view_layer
    if paper is None:
        paper = hex_col("#F6F2E9") if sketchy else (0.985, 0.982, 0.975)
    flat = bpy.data.materials.new("paper_flat")
    flat.use_nodes = True
    nt = flat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.0
    if sketchy:
        # Seamless cream sketch paper background + warm Copic marker directional shading (zero AO ray cost!)
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        dot = nt.nodes.new("ShaderNodeVectorMath")
        dot.operation = "DOT_PRODUCT"
        dot.inputs[1].default_value = (-0.58, -0.48, 0.66)
        nt.links.new(geo.outputs["Normal"], dot.inputs[0])
        rmp = nt.nodes.new("ShaderNodeValToRGB")
        rmp.color_ramp.elements[0].position = 0.0
        rmp.color_ramp.elements[0].color = (*hex_col("#DED7C8"), 1.0)
        rmp.color_ramp.elements[1].position = 0.55
        rmp.color_ramp.elements[1].color = (*paper, 1.0)
        add = nt.nodes.new("ShaderNodeMath")
        add.operation = "MULTIPLY_ADD"
        add.inputs[1].default_value = 0.5
        add.inputs[2].default_value = 0.5
        nt.links.new(dot.outputs["Value"], add.inputs[0])
        nt.links.new(add.outputs[0], rmp.inputs["Fac"])
        nt.links.new(rmp.outputs["Color"], em.inputs["Color"])
    else:
        em.inputs["Color"].default_value = (*paper, 1)
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    set_world(paper, 1.0)
    vl.material_override = flat
    scn.view_settings.view_transform = "Standard"
    scn.view_settings.look = "None"
    scn.view_settings.exposure = 0.0
    scn.render.use_freestyle = True
    scn.render.line_thickness_mode = "ABSOLUTE"
    scn.render.line_thickness = thickness
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    fs.crease_angle = math.radians(crease_deg)
    ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new("ink")
    ls.select_by_visibility = True
    ls.visibility = "VISIBLE"
    ls.select_by_edge_types = True
    ls.select_silhouette = True
    ls.select_border = True
    ls.select_crease = True
    ls.select_external_contour = True
    ls.select_edge_mark = True
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new("ink")
    st = ls.linestyle
    st.color = color
    st.thickness = thickness
    st.thickness_position = "CENTER"
    st.caps = "ROUND"
    if sketchy:
        g = st.geometry_modifiers
        bb = g.new("overshoot", "BACKBONE_STRETCHER")
        bb.backbone_length = 4.5
        pn = g.new("wobble", "PERLIN_NOISE_1D")
        pn.frequency = 10.0
        pn.amplitude = 0.9
        sp = g.new("jitter", "SPATIAL_NOISE")
        sp.amplitude = 0.45
        sp.scale = 22.0
        tn = st.thickness_modifiers.new("pressure", "NOISE")
        tn.amplitude = thickness * 0.65
        tn.period = 42.0
    else:
        ls2 = fs.linesets.new("hidden")
        ls2.select_by_visibility = True
        ls2.visibility = "HIDDEN"
        ls2.select_silhouette = True
        ls2.select_crease = True
        ls2.select_border = True
        st2 = bpy.data.linestyles.new("hidden_style")
        st2.color = (0.58, 0.58, 0.60)
        st2.thickness = thickness * 0.48
        st2.use_dashed_line = True
        st2.dash1 = 7
        st2.gap1 = 5
        ls2.linestyle = st2


def clay_override(color=None):
    if color is None:
        color = hex_col("#D5D1C9")
    m = principled("clay", color, rough=0.58, spec=0.35)
    bpy.context.view_layer.material_override = m
    return m


# ----------------------------------------------------------------------------
# glTF export for the web viewer (with exploded-view extras!)
# ----------------------------------------------------------------------------
def web_material(src):
    """Plain Principled version of a procedural material (glTF friendly)."""
    data = json.loads(src.get("web", "{}")) if src.get("web") else {}
    m = bpy.data.materials.new(src.name + "_web")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    col = data.get("color", list(src.diffuse_color[:3]))
    _set(b, "Base Color", (*col, 1))
    _set(b, "Roughness", data.get("rough", 0.5))
    _set(b, "Metallic", data.get("metal", 0.0))
    _set(b, "IOR", data.get("ior", 1.5))
    _set(b, "Coat Weight", data.get("coat", 0.0))
    t = data.get("trans", 0.0)
    if data.get("sss", 0.0) > 0.5:
        t = max(t, 0.25)
    _set(b, "Transmission Weight", t)
    if data.get("emission"):
        _set(b, "Emission Color", (*data["emission"], 1))
        _set(b, "Emission Strength", data.get("emission_strength", 0.0))
    return m


def export_glb(objs, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    final = []
    for o in objs:
        if o.type in {"FONT", "CURVE"}:
            o.hide_render = False
            bpy.context.view_layer.objects.active = o
            o.select_set(True)
            bpy.ops.object.convert(target="MESH")
            o = bpy.context.view_layer.objects.active
            bpy.ops.object.select_all(action="DESELECT")
        if o.type == "MESH":
            o.hide_render = False
            mats = [web_material(m) for m in o.data.materials if m]
            o.data.materials.clear()
            for m in mats:
                o.data.materials.append(m)
            final.append(o)
    for o in final:
        o.select_set(True)
    bpy.context.view_layer.objects.active = final[0]
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        use_selection=True,
        export_apply=True,
        export_yup=True,
        export_extras=True,
        export_draco_mesh_compression_enable=False,
    )
    print("[glb] ->", path)
