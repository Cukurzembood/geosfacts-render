# blender-gorengan-clip/scene_clip.py
# ~10 s proof clip: Kemal-style opening shot, rendered headless with Eevee,
# NO Claude. Our nerd stickman stands in a low-poly pastel street looking up
# at the sky while round brown bakwan fall around him; one bakwan bounces off
# his head (~f110) and he flinches. 300 frames @30fps, 540x960, 9:16.
# Usage: blender -b --python scene_clip.py -- --start 1 --end 50
# Fixes vs blender-headless-test (verified defects): camera pulled WAY back
# (wide shot: nerd + buildings + sky all in frame), glasses rings oriented to
# the head-surface normal and parented to the head (test rings were half-buried
# and read as black "C" eyebrows; head tilt sign was wrong and features were
# not parented so the look-up did nothing), bakwan kept in the central area.
import bpy
import math
import os
import sys
import time
from mathutils import Vector, Matrix

# ---- args: --start N --end M (after --) ----
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default):
    return int(argv[argv.index(name) + 1]) if name in argv else default
START = arg("--start", 1)
END = arg("--end", 300)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

# ---- clean scene ----
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
ver = bpy.app.version
print(f"BLENDER_CLIP: Blender {ver[0]}.{ver[1]}.{ver[2]} frames {START}-{END}")

# ---- render settings ----
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except Exception:
    scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 540
scene.render.resolution_y = 960
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.frame_start = 1
scene.frame_end = 300
try:
    scene.eevee.use_soft_shadows = True
except Exception:
    pass

# ---- world: purple-grey sky (Kemal palette) ----
world = bpy.data.worlds.new("Sky")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.42, 0.38, 0.55, 1.0)
bg.inputs[1].default_value = 1.0
scene.world = world

# ---- helpers ----
def mat(name, rgb, rough=0.85, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if emit is not None:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 1.0
    return m

def box(name, loc, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return o

def sphere(name, loc, scale, material, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, segments=seg, ring_count=16)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return o

def cylinder(name, loc, rot, radius, depth, material):
    bpy.ops.mesh.primitive_cylinder_add(location=loc, rotation=rot, radius=radius, depth=depth)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o

def torus(name, loc, material, major=0.17, minor=0.032):
    bpy.ops.mesh.primitive_torus_add(location=loc, major_radius=major, minor_radius=minor)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o

M_GROUND = mat("Ground", (0.85, 0.45, 0.25))
M_ROAD = mat("Road", (0.55, 0.42, 0.55))
M_B1 = mat("B1", (0.95, 0.75, 0.55))
M_B2 = mat("B2", (0.65, 0.80, 0.85))
M_B3 = mat("B3", (0.75, 0.90, 0.70))
M_B4 = mat("B4", (0.95, 0.85, 0.55))
M_B5 = mat("B5", (0.80, 0.70, 0.90))
M_B6 = mat("B6", (0.95, 0.70, 0.55))
M_WHITE = mat("White", (0.98, 0.98, 0.98), 0.6)
M_CLOUD = mat("Cloud", (0.98, 0.92, 0.95), 1.0)
M_SUN = mat("Sun", (1.0, 0.75, 0.35), 1.0, emit=(1.0, 0.65, 0.25))
M_BLACK = mat("Black", (0.05, 0.05, 0.05), 0.4)
M_MUSTARD = mat("Mustard", (0.85, 0.65, 0.15))
M_BAKWAN = mat("Bakwan", (0.55, 0.32, 0.12), 0.95)
M_BOOK1 = mat("Book1", (0.15, 0.35, 0.75))
M_BOOK2 = mat("Book2", (0.20, 0.60, 0.30))
M_BOOK3 = mat("Book3", (0.85, 0.25, 0.15))

# ---- ground + road strip ----
box("Ground", (0, 0, -0.1), (18, 18, 0.1), M_GROUND)
box("Road", (0, 1.5, 0.02), (5.0, 12, 0.02), M_ROAD)

# ---- low-poly buildings (front faces toward camera, windows on them) ----
# (x, y, w, d, h, material) — box centered at (x, y, h/2)
buildings = [
    (-7.5, -8.0, 4.5, 4.0, 7.0, M_B1),
    (-2.5, -9.0, 4.0, 4.0, 9.5, M_B2),
    (2.5, -8.5, 4.5, 4.0, 6.0, M_B3),
    (7.5, -9.0, 4.0, 4.0, 8.0, M_B4),
    (-12.0, -10.0, 4.0, 4.0, 5.5, M_B5),
    (12.0, -10.0, 4.0, 4.0, 6.5, M_B6),
]
for i, (x, y, w, d, h, m) in enumerate(buildings):
    box(f"Building{i}", (x, y, h / 2), (w / 2, d / 2, h / 2), m)
    # windows: grid on the front face (facing +Y, i.e. toward the camera)
    fy = y + d / 2 + 0.03
    cols = max(2, int(w // 1.6))
    rows = max(2, int(h // 2.2))
    for c in range(cols):
        for r in range(rows):
            wx = x - w / 2 + 0.8 + c * (w - 1.6) / max(1, cols - 1)
            wz = 1.6 + r * 2.0
            if wz < h - 0.8:
                box(f"Win{i}_{c}_{r}", (wx, fy, wz), (0.32, 0.03, 0.45), M_BLACK)

# ---- sun disc + drifting low-poly clouds ----
sun_disc = sphere("SunDisc", (-5.5, -14, 10.5), (1.4, 1.4, 0.15), M_SUN, seg=24)
clouds = []
for ci, (cx, cy, cz, s) in enumerate([(-6, -12, 9.0, 1.0), (3, -13, 10.5, 1.3), (8, -11, 8.0, 0.8)]):
    parts = []
    for j, (dx, dy, dz, r) in enumerate([(0, 0, 0, 1.0), (0.9, 0.1, 0.1, 0.7), (-0.9, -0.1, 0.05, 0.65)]):
        p = sphere(f"Cloud{ci}_{j}", (cx + dx * s, cy + dy, cz + dz * s),
                   (r * s, r * s * 0.55, r * s * 0.45), M_CLOUD, seg=16)
        parts.append(p)
    clouds.append((parts, cx))
# drift clouds +x over the clip
for parts, cx in clouds:
    for p in parts:
        p.keyframe_insert(data_path="location", frame=1)
        p.location.x += 3.0
        p.keyframe_insert(data_path="location", frame=300)

# ---- nerd stickman, parented to NerdRoot (hop) ----
bpy.ops.object.empty_add(location=(0, 0, 0))
root = bpy.context.active_object
root.name = "NerdRoot"

def parent_to(obj, parent):
    bpy.context.view_layer.update()
    obj.parent = parent
    obj.matrix_parent_inverse = parent.matrix_world.inverted()

cylinder("LegL", (-0.18, 0, 0.45), (0, 0, 0), 0.05, 0.9, M_BLACK)
parent_to(bpy.context.active_object, root)
cylinder("LegR", (0.18, 0, 0.45), (0, 0, 0), 0.05, 0.9, M_BLACK)
parent_to(bpy.context.active_object, root)
box("Body", (0, 0, 1.35), (0.42, 0.30, 0.55), M_MUSTARD)
parent_to(bpy.context.active_object, root)
armL = cylinder("ArmL", (-0.55, 0, 1.55), (0, 0, 1.1), 0.045, 0.75, M_BLACK)
parent_to(armL, root)
armR = cylinder("ArmR", (0.55, 0, 1.55), (0, 0, -1.1), 0.045, 0.75, M_BLACK)
parent_to(armR, root)
box("BookA", (0.05, 0.32, 1.25), (0.16, 0.05, 0.22), M_BOOK1)
parent_to(bpy.context.active_object, root)
box("BookB", (0.05, 0.32, 1.25), (0.14, 0.05, 0.20), M_BOOK2)
parent_to(bpy.context.active_object, root)
box("BookC", (0.05, 0.32, 1.25), (0.12, 0.05, 0.18), M_BOOK3)
parent_to(bpy.context.active_object, root)

# head: big round white ball, looking UP (+18 deg about X tilts the face up)
HEAD_C = Vector((0, 0, 2.55))
HEAD_TILT = math.radians(18)
head = sphere("Head", HEAD_C, (0.62, 0.58, 0.62), M_WHITE, seg=32)
head.rotation_euler = (HEAD_TILT, 0, 0)
parent_to(head, root)
bpy.context.view_layer.update()

# face features: defined in head-LOCAL coords (face forward = +Y), then
# transformed to world through the head rotation. Parented to the head so the
# flinch animation moves them with it.
R = Matrix.Rotation(HEAD_TILT, 4, "X")
def head_local_to_world(lx, ly, lz):
    return HEAD_C + R @ Vector((lx, ly, lz))

# ellipsoid surface normal (local) at a point on the head, rotated to world
def head_normal_world(lx, ly, lz):
    a, b, c = 0.62, 0.58, 0.62
    n_local = Vector((lx / (a * a), ly / (b * b), lz / (c * c))).normalized()
    return (R @ n_local).normalized()

def parent_feature(obj):
    bpy.context.view_layer.update()
    obj.parent = head
    obj.matrix_parent_inverse = head.matrix_world.inverted()

# dot eyes
for sx in (-1, 1):
    e = sphere(f"Eye{'L' if sx < 0 else 'R'}",
               head_local_to_world(sx * 0.19, 0.56, 0.10),
               (0.055, 0.055, 0.055), M_BLACK, seg=12)
    parent_feature(e)
# glasses: rings oriented so their axis = surface normal (full circles sit ON
# the face instead of sinking halfway into it)
for sx in (-1, 1):
    loc = head_local_to_world(sx * 0.21, 0.55, 0.10)
    g = torus(f"Glass{'L' if sx < 0 else 'R'}", loc, M_BLACK, major=0.17, minor=0.032)
    g.rotation_mode = "QUATERNION"
    g.rotation_quaternion = head_normal_world(sx * 0.21, 0.55, 0.10).to_track_quat("Z", "Y")
    parent_feature(g)
# bridge
bridge = cylinder("GlassBridge", head_local_to_world(0, 0.55, 0.10),
                  (0, math.radians(90), 0), 0.025, 0.16, M_BLACK)
parent_feature(bridge)
# mouth (opens wide on the flinch)
mouth = sphere("Mouth", head_local_to_world(0, 0.56, -0.20),
               (0.09, 0.05, 0.06), M_BLACK, seg=12)
parent_feature(mouth)

# ---- nerd animation: flinch when the hero bakwan hits (~f110) ----
# head tilt: 18 -> 38 deg (flinch back) -> 18
head.rotation_euler = (HEAD_TILT, 0, 0)
head.keyframe_insert(data_path="rotation_euler", frame=1)
head.rotation_euler = (math.radians(38), 0, 0)
head.keyframe_insert(data_path="rotation_euler", frame=122)
head.rotation_euler = (HEAD_TILT, 0, 0)
head.keyframe_insert(data_path="rotation_euler", frame=165)
# arms raise on the flinch
for arm, base, up in ((armL, 1.1, 2.1), (armR, -1.1, -2.1)):
    arm.rotation_euler = (0, 0, base)
    arm.keyframe_insert(data_path="rotation_euler", frame=1)
    arm.rotation_euler = (0, 0, up)
    arm.keyframe_insert(data_path="rotation_euler", frame=122)
    arm.rotation_euler = (0, 0, base)
    arm.keyframe_insert(data_path="rotation_euler", frame=165)
# mouth opens wide on the flinch — keyframes must be ABSOLUTE (base scale is
# (0.09,0.05,0.06)); setting scale=(1,1,1) would blow the mouth up to a
# 2-unit black ball covering the whole head (bug found in v1 render)
MOUTH_BASE = (0.09, 0.05, 0.06)
mouth.scale = MOUTH_BASE
mouth.keyframe_insert(data_path="scale", frame=1)
mouth.scale = (MOUTH_BASE[0] * 1.7, MOUTH_BASE[1] * 1.7, MOUTH_BASE[2] * 1.7)
mouth.keyframe_insert(data_path="scale", frame=122)
mouth.scale = MOUTH_BASE
mouth.keyframe_insert(data_path="scale", frame=165)
# little hop
root.location = (0, 0, 0)
root.keyframe_insert(data_path="location", frame=1)
root.location = (0, 0, 0.14)
root.keyframe_insert(data_path="location", frame=125)
root.location = (0, 0, 0)
root.keyframe_insert(data_path="location", frame=150)

# ---- falling bakwan (central area) ----
def fall_keys(obj, keys):
    """keys: list of (frame, x, y, z, rotx_deg, roty_deg, rotz_deg)"""
    for f, x, y, z, rx, ry, rz in keys:
        obj.location = (x, y, z)
        obj.rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))
        obj.keyframe_insert(data_path="location", frame=f)
        obj.keyframe_insert(data_path="rotation_euler", frame=f)

# hero bakwan: falls onto the nerd's head at f110, bounces up-sideways, lands
hero = sphere("BakwanHero", (0.3, 0.3, 12.0), (0.34, 0.34, 0.29), M_BAKWAN, seg=20)
fall_keys(hero, [
    (1, 0.3, 0.3, 12.0, 0, 0, 0),
    (110, 0.3, 0.3, 3.55, 100, 0, 50),
    (150, 1.4, 0.6, 5.2, 160, 0, 90),
    (215, 2.2, 0.9, 0.38, 200, 0, 120),
])
# background bakwan: staggered falls, all in the central action area
bg_falls = [
    # (x0, y0, z0, r, x_land, y_land, land_frame)
    (-1.8, -1.0, 11.0, 0.30, -2.4, -0.6, 200),
    (1.6, -0.5, 13.0, 0.28, 2.6, -1.2, 240),
    (-0.6, -1.8, 10.0, 0.32, -1.2, -2.2, 180),
    (2.8, -1.2, 12.0, 0.26, 3.4, -1.8, 260),
    (-2.6, 0.6, 12.5, 0.30, -3.2, 1.0, 280),
    (0.9, 1.0, 11.5, 0.28, 1.5, 1.6, 220),
    (-1.2, 1.4, 13.5, 0.26, -1.8, 2.0, 300),  # still falling at f300
]
for i, (x0, y0, z0, r, xl, yl, lf) in enumerate(bg_falls):
    b = sphere(f"Bakwan{i}", (x0, y0, z0), (r, r, r * 0.85), M_BAKWAN, seg=20)
    fall_keys(b, [
        (1, x0, y0, z0, 0, 0, 0),
        (lf, xl, yl, r * 0.9, 140, 30, 80),
    ])

# ---- lights ----
bpy.ops.object.light_add(type="SUN", location=(4, -3, 8))
sun = bpy.context.active_object
sun.data.energy = 3.0
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
bpy.ops.object.light_add(type="AREA", location=(-3, 3, 5))
fill = bpy.context.active_object
fill.data.energy = 600
fill.data.shape = "DISK"
fill.data.size = 4.0
fill.rotation_euler = (math.radians(60), 0, math.radians(-30))

# ---- camera: WIDE shot — nerd small, buildings + sky in frame ----
# lens 28, camera pulled back to y=11.5 (test was y=5.2, nerd filled frame)
bpy.ops.object.camera_add(location=(0, 11.5, 2.6))
cam = bpy.context.active_object
aim = Vector((0, 0, 3.4)) - cam.location
cam.rotation_euler = aim.to_track_quat("-Z", "Y").to_euler()
scene.camera = cam
cam.data.lens = 28

# ---- render the requested frame range ----
for f in range(START, END + 1):
    t_f = time.time()
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    print(f"BLENDER_CLIP: frame {f} rendered in {time.time() - t_f:.1f}s")

print(f"BLENDER_CLIP: DONE frames {START}-{END} total {time.time() - t0:.1f}s")
