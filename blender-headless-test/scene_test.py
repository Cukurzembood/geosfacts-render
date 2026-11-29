# blender-headless-test/scene_test.py
# Minimal low-poly 3D story scene, rendered headless with Eevee, NO Claude.
# Scene: our nerd stickman (round white head, glasses, mustard sweater, stick
# limbs) standing on a street looking up at the sky, low-poly pastel buildings
# behind him, brown "bakwan" spheres falling from the sky (Kemal-style shot).
# Renders 3 still frames (1, 30, 60) of a 60-frame fall animation, 1080x1920.
import bpy
import math
import os
import time

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

# ---- clean scene ----
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
ver = bpy.app.version
print(f"BLENDER_TEST: Blender {ver[0]}.{ver[1]}.{ver[2]}")

# ---- render settings ----
# Eevee engine name changed across versions: 4.2-4.x = BLENDER_EEVEE_NEXT,
# 3.x and 5.x = BLENDER_EEVEE. Try NEXT first, fall back.
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except Exception:
    scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.frame_start = 1
scene.frame_end = 60
try:
    scene.eevee.use_soft_shadows = True
except Exception:
    pass

# ---- world: purple-grey sky (Kemal palette) ----
world = bpy.data.worlds.new("Sky")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.42, 0.38, 0.55, 1.0)  # purple-grey
bg.inputs[1].default_value = 1.0
scene.world = world

# ---- helpers ----
def mat(name, rgb, rough=0.85):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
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

def torus(name, loc, rot, major, minor, material):
    bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rot,
                                     major_radius=major, minor_radius=minor)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o

M_GROUND = mat("Ground", (0.85, 0.45, 0.25))
M_BUILD1 = mat("Build1", (0.95, 0.75, 0.55))
M_BUILD2 = mat("Build2", (0.65, 0.80, 0.85))
M_BUILD3 = mat("Build3", (0.90, 0.60, 0.65))
M_WHITE = mat("White", (0.98, 0.98, 0.98), 0.6)
M_BLACK = mat("Black", (0.05, 0.05, 0.05), 0.4)
M_MUSTARD = mat("Mustard", (0.85, 0.65, 0.15))
M_SKIN = mat("Skin", (0.95, 0.75, 0.60))
M_BAKWAN = mat("Bakwan", (0.55, 0.32, 0.12), 0.95)
M_BOOK1 = mat("Book1", (0.15, 0.35, 0.75))
M_BOOK2 = mat("Book2", (0.20, 0.60, 0.30))
M_BOOK3 = mat("Book3", (0.85, 0.25, 0.15))

# ---- ground: big orange plane ----
box("Ground", (0, 0, -0.1), (14, 14, 0.1), M_GROUND)

# ---- low-poly buildings (flat pastel boxes, street behind) ----
box("BuildingL", (-5.5, -6, 3.0), (2.2, 2.0, 3.0), M_BUILD1)
box("BuildingR", (5.0, -5, 2.2), (2.0, 2.0, 2.2), M_BUILD2)
box("BuildingC", (0.5, -8, 4.5), (2.6, 2.0, 4.5), M_BUILD3)
# simple windows: small dark boxes on the front faces
for i, x in enumerate([-6.3, -5.5, -4.7]):
    box(f"WinL{i}", (x, -3.95, 2.0 + i * 1.2), (0.35, 0.05, 0.45), M_BLACK)
for i, x in enumerate([4.2, 5.0, 5.8]):
    box(f"WinR{i}", (x, -2.95, 1.6 + i * 1.0), (0.35, 0.05, 0.45), M_BLACK)

# ---- nerd stickman (standing at origin, looking up) ----
# legs (stick)
cylinder("LegL", (-0.18, 0, 0.45), (0, 0, 0), 0.05, 0.9, M_BLACK)
cylinder("LegR", (0.18, 0, 0.45), (0, 0, 0), 0.05, 0.9, M_BLACK)
# body: mustard sweater (rounded box)
box("Body", (0, 0, 1.35), (0.42, 0.30, 0.55), M_MUSTARD)
# arms (stick, raised slightly as if reacting to the sky)
cylinder("ArmL", (-0.55, 0, 1.55), (0, 0, 1.1), 0.045, 0.75, M_BLACK)
cylinder("ArmR", (0.55, 0, 1.55), (0, 0, -1.1), 0.045, 0.75, M_BLACK)
# books held in front
box("BookA", (0.05, 0.32, 1.25), (0.16, 0.05, 0.22), M_BOOK1)
box("BookB", (0.05, 0.32, 1.25), (0.14, 0.05, 0.20), M_BOOK2)
box("BookC", (0.05, 0.32, 1.25), (0.12, 0.05, 0.18), M_BOOK3)
# head: big round white ball, tilted up
head = sphere("Head", (0, 0, 2.55), (0.62, 0.58, 0.62), M_WHITE, seg=32)
head.rotation_euler = (math.radians(-18), 0, 0)  # looking up
# dot eyes
sphere("EyeL", (-0.22, 0.55, 2.72), (0.06, 0.06, 0.06), M_BLACK, seg=12)
sphere("EyeR", (0.22, 0.55, 2.72), (0.06, 0.06, 0.06), M_BLACK, seg=12)
# glasses: two torus rings + bridge, parented to head tilt by hand placement
torus("GlassL", (-0.24, 0.52, 2.70), (math.radians(90), 0, 0), 0.20, 0.035, M_BLACK)
torus("GlassR", (0.24, 0.52, 2.70), (math.radians(90), 0, 0), 0.20, 0.035, M_BLACK)
cylinder("GlassBridge", (0, 0.52, 2.72), (0, math.radians(90), 0), 0.03, 0.14, M_BLACK)
# small open mouth (dark oval)
sphere("Mouth", (0, 0.56, 2.32), (0.09, 0.05, 0.06), M_BLACK, seg=12)

# ---- falling bakwan: 5 brown spheres, keyframed falling over 60 frames ----
bakwan_starts = [
    (-1.8, -1.0, 9.0, 0.34), (1.6, -0.5, 11.0, 0.30), (0.4, -2.0, 7.5, 0.38),
    (3.0, -1.5, 10.0, 0.28), (-3.2, -2.5, 8.5, 0.32),
]
for i, (x, y, z, r) in enumerate(bakwan_starts):
    b = sphere(f"Bakwan{i}", (x, y, z), (r, r, r * 0.85), M_BAKWAN, seg=20)
    # squash + tumble keys
    b.keyframe_insert(data_path="location", frame=1)
    b.location = (x + 0.3, y, max(z - 5.5, 0.4))
    b.rotation_euler = (math.radians(120), 0, math.radians(60))
    b.keyframe_insert(data_path="location", frame=60)
    b.keyframe_insert(data_path="rotation_euler", frame=60)
    # (interpolation left at default Bezier — Blender 5.0 removed
    # Action.fcurves, and the fall reads fine either way for stills)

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

# ---- camera: 9:16, low angle looking slightly up at nerd + sky ----
# Aim with to_track_quat (robust: rotation_euler signs are easy to get wrong —
# run 4's camera faced +Y, away from the whole scene, and rendered empty sky).
from mathutils import Vector
bpy.ops.object.camera_add(location=(0, 5.2, 1.6))
cam = bpy.context.active_object
aim = Vector((0, 0, 2.2)) - cam.location
cam.rotation_euler = aim.to_track_quat("-Z", "Y").to_euler()
scene.camera = cam
cam.data.lens = 32

# ---- render 3 frames ----
for f in (1, 30, 60):
    t_f = time.time()
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    print(f"BLENDER_TEST: frame {f} rendered in {time.time() - t_f:.1f}s -> {scene.render.filepath}")

print(f"BLENDER_TEST: DONE total {time.time() - t0:.1f}s")
