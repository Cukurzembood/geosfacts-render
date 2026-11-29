# blender-051-story/scene_story.py
# FULL 60 s storytelling 051 in Blender headless, Eevee, 1080x1920, 30fps.
# One scene, 7 sets placed apart in X, one camera with CONSTANT-interp
# hard cuts at shot boundaries, slow push-in inside each shot, mouth
# lip-sync driven by Whisper word timings (--timings timings.json).
# Character rebuilt to the reference image (character-ref.jpg): round smooth
# white head, big round black glasses + dot eyes, small "o" mouth, yellow
# ROUNDED body, small blue chest pocket, thick dark-grey capsule arms/legs
# (NOT thin sticks, NOT the boxy gorengan body).
# Usage: blender -b --python scene_story.py -- --start 1 --end 100
#        --total 1777 --timings timings.json
# Lessons carried in: mouth scale keyframes must be ABSOLUTE (gorengan v1
# bug: bare (1,1,1) blew the mouth into a giant black ball); face features
# parented to the head with surface-normal-oriented glasses; Blender exits 0
# even when the script raises, so the workflow verifies frame counts.
import bpy
import json
import math
import os
import sys
import time
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default
START = int(arg("--start", 1))
END = int(arg("--end", 1777))
TOTAL = int(arg("--total", 1777))
TIMINGS = arg("--timings", "timings.json")
RES = arg("--res", "1080x1920")
RESW, RESH = (int(v) for v in RES.lower().split("x"))

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "out")
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

timings = {"shots": [], "words": []}
if os.path.exists(TIMINGS):
    timings = json.load(open(TIMINGS))
elif os.path.exists(os.path.join(BASE, TIMINGS)):
    timings = json.load(open(os.path.join(BASE, TIMINGS)))
SHOTS = timings.get("shots") or [
    {"start": 1, "end": 254}, {"start": 255, "end": 508},
    {"start": 509, "end": 762}, {"start": 763, "end": 1016},
    {"start": 1017, "end": 1270}, {"start": 1271, "end": 1524},
    {"start": 1525, "end": TOTAL},
]
WORDS = timings.get("words", [])  # [word, start_s, end_s]

def shot_frames(i):
    s = SHOTS[i]
    return s["start"], s["end"]

def sec_to_frame(s):
    return max(1, min(TOTAL, int(round(s * 30)) + 1))

print(f"BLENDER_051_STORY: Blender {bpy.app.version[0]}.{bpy.app.version[1]}.{bpy.app.version[2]} frames {START}-{END} of {TOTAL}")

# ---- clean scene ----
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---- render settings ----
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except Exception:
    scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = RESW
scene.render.resolution_y = RESH
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.film_transparent = False
scene.frame_start = 1
scene.frame_end = TOTAL
try:
    scene.eevee.use_soft_shadows = True
    scene.eevee.taa_render_samples = 32
except Exception:
    pass

# ---- world: deep indigo night ----
world = bpy.data.worlds.new("Night")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.05, 0.06, 0.14, 1.0)
bg.inputs[1].default_value = 1.0
scene.world = world

# ---- helpers ----
def mat(name, rgb, rough=0.85, emit=None, emit_strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if emit is not None:
        bsdf.inputs["Emission Color"].default_value = (*emit, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    return m

def box(name, loc, scale, material):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return o

def rbox(name, loc, dims, material, bevel=0.09):
    """Rounded box: cube + bevel modifier (the reference body is ROUNDED)."""
    o = box(name, loc, (dims[0] / 2, dims[1] / 2, dims[2] / 2), material)
    mod = o.modifiers.new("round", "BEVEL")
    mod.width = bevel
    mod.segments = 3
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

def capsule(name, loc, rot, radius, length, material):
    """Thick capsule limb; falls back to cylinder+spheres on old Blender."""
    try:
        bpy.ops.mesh.primitive_capsule_add(location=loc, rotation=rot, radius=radius, depth=length)
        o = bpy.context.active_object
        o.name = name
        o.data.materials.append(material)
        return o
    except Exception:
        c = cylinder(name, loc, rot, radius, length, material)
        s1 = sphere(name + "_cap1", loc, (radius, radius, radius), material, seg=12)
        s2 = sphere(name + "_cap2", loc, (radius, radius, radius), material, seg=12)
        return c

def torus(name, loc, material, major=0.17, minor=0.032):
    bpy.ops.mesh.primitive_torus_add(location=loc, major_radius=major, minor_radius=minor)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o

def cone(name, loc, rot, radius, depth, material):
    bpy.ops.mesh.primitive_cone_add(location=loc, rotation=rot, radius1=radius, radius2=0.0, depth=depth)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o

def text_popup(name, body, loc, material, size=1.0):
    bpy.ops.object.text_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.data.body = body
    o.data.size = size
    o.data.align_x = "CENTER"
    o.data.align_y = "CENTER"
    o.data.materials.append(material)
    return o

def sun_light(name, loc, rot, energy):
    bpy.ops.object.light_add(type="SUN", location=loc)
    o = bpy.context.active_object
    o.name = name
    o.data.energy = energy
    o.rotation_euler = rot
    return o

def point_light(name, loc, energy, color=(1.0, 1.0, 1.0), radius=1.0):
    bpy.ops.object.light_add(type="POINT", location=loc)
    o = bpy.context.active_object
    o.name = name
    o.data.energy = energy
    o.data.color = color
    o.data.shadow_soft_size = radius
    return o

def parent_to(obj, parent):
    bpy.context.view_layer.update()
    obj.parent = parent
    obj.matrix_parent_inverse = parent.matrix_world.inverted()

def key(obj, path, frame, value):
    if path == "location":
        obj.location = value
    elif path == "rotation_euler":
        obj.rotation_euler = value
    elif path == "scale":
        obj.scale = value
    obj.keyframe_insert(data_path=path, frame=frame)

# ---- palette: deep indigo night + warm lamplight amber + dusty rose ----
M_WALL = mat("Wall", (0.16, 0.18, 0.35))
M_FLOOR = mat("Floor", (0.30, 0.22, 0.16))
M_BEDFRAME = mat("BedFrame", (0.35, 0.22, 0.12))
M_MATTRESS = mat("Mattress", (0.92, 0.90, 0.85))
M_PILLOW = mat("Pillow", (0.95, 0.95, 0.97))
M_BLANKET = mat("Blanket", (0.75, 0.45, 0.55))
M_MOON = mat("Moon", (0.98, 0.95, 0.75), 1.0, emit=(0.98, 0.95, 0.75), emit_strength=1.2)
M_STAR = mat("Star", (1.0, 1.0, 1.0), 1.0, emit=(1.0, 1.0, 1.0), emit_strength=2.0)
M_WHITE = mat("White", (0.98, 0.98, 0.98), 0.55)
M_BLACK = mat("Black", (0.05, 0.05, 0.05), 0.4)
M_YELLOW = mat("Yellow", (1.0, 0.80, 0.15), 0.6)
M_BLUE = mat("BluePocket", (0.25, 0.65, 0.95), 0.6)
M_GREY = mat("Grey", (0.22, 0.22, 0.25), 0.7)
M_GOLD = mat("Gold", (1.0, 0.75, 0.2), 0.4, emit=(1.0, 0.7, 0.15), emit_strength=1.5)
M_FLESH = mat("Flesh", (0.85, 0.45, 0.40), 0.7)
M_FLESH_DARK = mat("FleshDark", (0.60, 0.25, 0.28), 0.8)
M_TURB = mat("Turbinate", (0.90, 0.35, 0.35), 0.6)
M_BLOOD = mat("Blood", (0.75, 0.08, 0.10), 0.5, emit=(0.6, 0.05, 0.08), emit_strength=0.6)
M_ARROW = mat("Arrow", (0.30, 0.65, 1.0), 0.5, emit=(0.25, 0.55, 1.0), emit_strength=1.0)
M_ARROW_UP = mat("ArrowUp", (1.0, 0.35, 0.25), 0.5, emit=(1.0, 0.3, 0.2), emit_strength=1.0)
M_AIR = mat("Air", (0.95, 0.98, 1.0), 0.9, emit=(0.9, 0.95, 1.0), emit_strength=0.5)
M_PLUG = mat("Plug", (0.15, 0.10, 0.12), 0.6)
M_TISSUE = mat("Tissue", (0.95, 0.95, 0.95), 0.9)
M_LAMP = mat("Lamp", (1.0, 0.75, 0.35), 0.8, emit=(1.0, 0.7, 0.3), emit_strength=1.5)

# ================= NERD BUILDER (matches character-ref.jpg) =================
# Proportions from the reference: head diameter ~ body width; head sits right
# on the body; arms thick capsules hanging at the sides; legs thick capsules.
# Local origin at the feet (z=0 ground). Total height ~3.1.
def make_nerd(tag, loc):
    """Returns dict of parts. Root empty at loc; body parts parented to root;
    face features parented to head (so head moves carry them)."""
    bpy.ops.object.empty_add(location=loc)
    root = bpy.context.active_object
    root.name = f"Nerd{tag}Root"

    # legs: thick dark-grey capsules
    legL = capsule(f"Nerd{tag}LegL", (loc[0] - 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legL, root)
    legR = capsule(f"Nerd{tag}LegR", (loc[0] + 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legR, root)
    # body: yellow ROUNDED box (reference: soft rounded rectangle, not a cube)
    body = rbox(f"Nerd{tag}Body", (loc[0], loc[1], 1.45), (0.95, 0.60, 1.10), M_YELLOW, bevel=0.12)
    parent_to(body, root)
    # blue chest pocket (small rounded box, front +Y face)
    pocket = rbox(f"Nerd{tag}Pocket", (loc[0], loc[1] + 0.31, 1.35), (0.30, 0.06, 0.28), M_BLUE, bevel=0.03)
    parent_to(pocket, root)
    # arms: thick dark-grey capsules, angled slightly out/down
    armL = capsule(f"Nerd{tag}ArmL", (loc[0] - 0.60, loc[1], 1.45), (0, 0, math.radians(12)), 0.14, 0.62, M_GREY)
    parent_to(armL, root)
    armR = capsule(f"Nerd{tag}ArmR", (loc[0] + 0.60, loc[1], 1.45), (0, 0, math.radians(-12)), 0.14, 0.62, M_GREY)
    parent_to(armR, root)

    # head: big round smooth white ball
    HEAD_C = Vector((loc[0], loc[1], 2.62))
    head = sphere(f"Nerd{tag}Head", HEAD_C, (0.62, 0.58, 0.62), M_WHITE, seg=32)
    for p in head.data.polygons:
        p.use_smooth = True
    parent_to(head, root)
    bpy.context.view_layer.update()

    # face features in head-LOCAL coords (face forward = +Y), parented to head
    R = Matrix.Rotation(0.0, 4, "X")  # head upright; tilt applied via keyframes
    def hl2w(lx, ly, lz):
        return HEAD_C + R @ Vector((lx, ly, lz))
    def hnorm(lx, ly, lz):
        a, b, c = 0.62, 0.58, 0.62
        n_local = Vector((lx / (a * a), ly / (b * b), lz / (c * c))).normalized()
        return (R @ n_local).normalized()
    def parent_feature(obj):
        bpy.context.view_layer.update()
        obj.parent = head
        obj.matrix_parent_inverse = head.matrix_world.inverted()

    for sx in (-1, 1):
        e = sphere(f"Nerd{tag}Eye{'L' if sx < 0 else 'R'}",
                   hl2w(sx * 0.19, 0.56, 0.10), (0.055, 0.055, 0.055), M_BLACK, seg=12)
        parent_feature(e)
    for sx in (-1, 1):
        gloc = hl2w(sx * 0.21, 0.55, 0.10)
        g = torus(f"Nerd{tag}Glass{'L' if sx < 0 else 'R'}", gloc, M_BLACK, major=0.17, minor=0.032)
        g.rotation_mode = "QUATERNION"
        g.rotation_quaternion = hnorm(sx * 0.21, 0.55, 0.10).to_track_quat("Z", "Y")
        parent_feature(g)
    bridge = cylinder(f"Nerd{tag}GlassBridge", hl2w(0, 0.55, 0.10),
                      (0, math.radians(90), 0), 0.025, 0.16, M_BLACK)
    parent_feature(bridge)
    MOUTH_BASE = (0.06, 0.04, 0.05)
    mouth = sphere(f"Nerd{tag}Mouth", hl2w(0, 0.56, -0.20), MOUTH_BASE, M_BLACK, seg=12)
    parent_feature(mouth)
    return {"root": root, "head": head, "mouth": mouth, "armL": armL, "armR": armR,
            "body": body, "legL": legL, "legR": legR, "mouth_base": MOUTH_BASE,
            "head_c": HEAD_C}

def lip_sync(nerd, f_start, f_end):
    """Mouth scale from Whisper word timings (ABSOLUTE scales — gorengan v1
    lesson). Open 1.7x during each word overlapping [f_start, f_end], closed
    between words. Words have ~0.1-0.3s gaps, so the mouth visibly moves."""
    base = nerd["mouth_base"]
    open_s = (base[0] * 1.7, base[1] * 1.7, base[2] * 1.7)
    mouth = nerd["mouth"]
    # collect open intervals in frames
    intervals = []
    for w, s, e in WORDS:
        fs, fe = sec_to_frame(s), sec_to_frame(e)
        if fe < f_start or fs > f_end:
            continue
        intervals.append((max(fs, f_start), min(fe, f_end)))
    if not intervals:
        return
    mouth.scale = base
    mouth.keyframe_insert(data_path="scale", frame=f_start)
    for fs, fe in intervals:
        mouth.scale = open_s
        mouth.keyframe_insert(data_path="scale", frame=fs)
        mouth.scale = base
        mouth.keyframe_insert(data_path="scale", frame=fe)
    mouth.scale = base
    mouth.keyframe_insert(data_path="scale", frame=f_end)

def track_to_camera(obj):
    con = obj.constraints.new(type="TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"
    return con

# ================= SET 1: BEDROOM (x=0; shots 1, 2, 6, 7) =================
BX = 0.0
box("BedroomFloor", (BX, 0, -0.1), (7, 6, 0.1), M_FLOOR)
box("BedroomWall", (BX, -5, 3.0), (7, 0.15, 3.0), M_WALL)
box("BedroomWallL", (BX - 6.5, 0, 3.0), (0.15, 6, 3.0), M_WALL)
# bed: frame + mattress + pillow, head at -Y end
box("BedFrame", (BX - 1.5, 0, 0.35), (2.2, 3.2, 0.35), M_BEDFRAME)
box("BedMattress", (BX - 1.5, 0, 0.75), (2.0, 3.0, 0.15), M_MATTRESS)
rbox("Pillow", (BX - 1.5, -2.2, 0.95), (1.6, 0.7, 0.25), M_PILLOW, bevel=0.08)
# blanket: draped box over the lower bed
rbox("Blanket", (BX - 1.5, 1.0, 0.95), (1.9, 1.9, 0.18), M_BLANKET, bevel=0.08)
# window with moon + stars on the back wall
box("WindowFrame", (BX + 2.5, -4.8, 3.2), (1.6, 0.1, 1.8), M_BEDFRAME)
moon = sphere("Moon", (BX + 2.5, -4.6, 3.6), (0.45, 0.1, 0.45), M_MOON, seg=24)
for i, (sx, sy, sz, sr) in enumerate([(-1.2, -4.7, 4.6, 0.06), (0.8, -4.7, 4.8, 0.05),
                                      (2.0, -4.7, 2.2, 0.05), (-0.4, -4.7, 2.4, 0.04)]):
    sphere(f"Star{i}", (BX + sx + 1.5, sy, sz), (sr, sr, sr), M_STAR, seg=8)
# bedside lamp (warm) + tissue box (shot 2 prop)
cylinder("LampBase", (BX + 1.8, -3.5, 0.4), (0, 0, 0), 0.18, 0.8, M_BEDFRAME)
cone("LampShade", (BX + 1.8, -3.5, 1.05), (0, 0, 0), 0.35, 0.45, M_LAMP)
rbox("TissueBox", (BX + 1.8, -2.6, 0.95), (0.5, 0.35, 0.3), M_TISSUE, bevel=0.04)
point_light("LampLight", (BX + 1.8, -3.2, 1.6), 120, color=(1.0, 0.72, 0.35))
point_light("MoonLight", (BX + 2.5, -3.0, 4.0), 60, color=(0.65, 0.75, 1.0))

# ================= SET 2: INSIDE THE NOSE (x=40; shot 3) =================
NX = 40.0
# tunnel: big open cylinder lying along Y, camera looks down its length;
# flesh walls via a large cylinder shell (inside faces visible from within)
bpy.ops.mesh.primitive_cylinder_add(location=(NX, 0, 2.5), rotation=(math.radians(90), 0, 0), radius=3.2, depth=14)
tunnel = bpy.context.active_object
tunnel.name = "NoseTunnel"
tunnel.data.materials.append(M_FLESH_DARK)
# flip normals so the inside is lit: use backface via material is complex;
# instead add inner wall panels the camera can see
for i, (wx, wz) in enumerate([(-2.6, 1.0), (2.6, 1.0), (-2.6, 4.0), (2.6, 4.0)]):
    box(f"NoseWall{i}", (NX + wx, 0, wz), (0.3, 7, 2.2), M_FLESH)
box("NoseFloor", (NX, 0, 0.4), (5.5, 7, 0.4), M_FLESH_DARK)
box("NoseCeil", (NX, 0, 5.2), (5.5, 7, 0.4), M_FLESH)
# two turbinate ridges: spongy pink blobs on the side walls, pulled IN from
# the walls (x=+-1.3, not +-1.9) so the camera frames them, not the wall edge
turbL = sphere("TurbL", (NX - 1.3, -1.0, 2.2), (0.55, 1.4, 0.75), M_TURB, seg=24)
turbR = sphere("TurbR", (NX + 1.3, -1.0, 2.2), (0.55, 1.4, 0.75), M_TURB, seg=24)
# blood vessels: thin red tubes running along the turbinates
for i, sx in enumerate([-1, 1]):
    for j, dz in enumerate([-0.3, 0.15, 0.5]):
        cylinder(f"Vessel{i}_{j}", (NX + sx * 1.05, -1.0 + j * 0.4, 2.2 + dz),
                 (math.radians(90), 0, 0), 0.07, 2.2, M_BLOOD)
# drifting air puffs (white spheres travelling down the tunnel) — few, small
air_puffs = []
for i in range(4):
    p = sphere(f"AirPuff{i}", (NX - 0.75 + i * 0.5, -5.5, 2.5 + (i % 3) * 0.4),
               (0.13, 0.13, 0.13), M_AIR, seg=12)
    air_puffs.append(p)
point_light("NoseLight1", (NX, -2, 3.5), 150, color=(1.0, 0.55, 0.5))
point_light("NoseLight2", (NX, 3, 3.0), 80, color=(1.0, 0.6, 0.55))

# ================= SET 3: GRAVITY (x=80; shot 4, two sub-shots) =================
GX = 80.0
box("GravityFloor", (GX, 0, -0.1), (7, 7, 0.1), M_FLOOR)
box("GravityWall", (GX, -5, 3.0), (7, 0.15, 3.0), M_WALL)
# 4a: standing area (y=-2) — blue DOWN arrows, slim sponges
def arrow(name, loc, material, flip=False):
    shaft = cylinder(name + "Shaft", (loc[0], loc[1], loc[2] + (0.55 if not flip else -0.55)),
                     (0, 0, 0), 0.09, 1.1, material)
    cone_rot = (math.radians(180), 0, 0) if not flip else (0, 0, 0)
    head_c = cone(name + "Head", (loc[0], loc[1], loc[2] + (-0.35 if not flip else 0.35)),
                  cone_rot, 0.28, 0.6, material)
    return shaft, head_c

down_arrows = []
for i, dx in enumerate([-1.2, 0.0, 1.2]):
    down_arrows.append(arrow(f"DownArrow{i}", (GX + dx, -2, 3.6), M_ARROW))
sponge_slim_L = sphere("SpongeSlimL", (GX - 1.3, -2, 0.5), (0.28, 0.28, 0.28), M_TURB, seg=16)
sponge_slim_R = sphere("SpongeSlimR", (GX + 1.3, -2, 0.5), (0.28, 0.28, 0.28), M_TURB, seg=16)
# 4b: lying bed (y=+4.5) — red UP arrows, swelling sponges
box("GravBedFrame", (GX, 4.5, 0.35), (2.2, 3.2, 0.35), M_BEDFRAME)
box("GravBedMattress", (GX, 4.5, 0.75), (2.0, 3.0, 0.15), M_MATTRESS)
rbox("GravPillow", (GX, 2.6, 0.95), (1.6, 0.7, 0.25), M_PILLOW, bevel=0.08)
up_arrows = []
for i, dx in enumerate([-1.2, 0.0, 1.2]):
    up_arrows.append(arrow(f"UpArrow{i}", (GX + dx, 4.5, 2.6), M_ARROW_UP, flip=True))
sponge_swell_L = sphere("SpongeSwellL", (GX, 2.6, 1.3), (0.30, 0.30, 0.30), M_TURB, seg=16)
sponge_swell_R = sphere("SpongeSwellR", (GX, 6.4, 1.3), (0.30, 0.30, 0.30), M_TURB, seg=16)
point_light("GravityLight", (GX, 1, 5.0), 250, color=(1.0, 0.95, 0.85))
sun_light("GravitySun", (GX + 4, -3, 8), (math.radians(50), 0, math.radians(30)), 2.5)

# ================= SET 4: CYCLE WALL (x=120; shot 5) =================
CX = 120.0
box("CycleFloor", (CX, 0, -0.1), (7, 6, 0.1), M_FLOOR)
box("CycleWall", (CX, -2, 3.0), (7, 0.5, 6.0), M_FLESH)
# two nostril holes: dark flattened discs on the wall face. The wall box
# spans y -2.5..-1.5, so the holes MUST sit proud of its front face (y=-1.45,
# front at -1.35); at y=-1.7 they were buried inside the wall and invisible.
holeL = cylinder("HoleL", (CX - 1.6, -1.45, 3.0), (math.radians(90), 0, 0), 0.85, 0.2, M_PLUG)
holeR = cylinder("HoleR", (CX + 1.6, -1.45, 3.0), (math.radians(90), 0, 0), 0.85, 0.2, M_PLUG)
# turbinate blobs in FRONT of the wall face (y=-1.35), overlapping the holes:
# swollen blob covers the dark hole, shrunken blob leaves it open — that is
# the visible swell/shrink read.
blobL = sphere("BlobL", (CX - 1.6, -1.35, 3.0), (0.7, 0.7, 0.7), M_TURB, seg=20)
blobR = sphere("BlobR", (CX + 1.6, -1.35, 3.0), (0.7, 0.7, 0.7), M_TURB, seg=20)
# gold magnifier ring (pops around the swapping side) + "!" pop-up
ring = torus("GoldRing", (CX - 1.6, -1.3, 3.0), M_GOLD, major=0.85, minor=0.08)
ring.rotation_euler = (math.radians(90), 0, 0)  # face the camera (-Y)
point_light("CycleLight", (CX, 3, 4.5), 250, color=(1.0, 0.9, 0.8))

# ================= NERDS (one per acting shot) =================
nerd1 = make_nerd("1", (BX - 1.5, 0.2, 0.95))   # shot 1: asleep in bed
nerd2 = make_nerd("2", (BX - 1.5, 0.2, 0.95))   # shot 2: sits up, panics
nerd4a = make_nerd("4a", (GX, -2, 0.0))         # shot 4a: standing
nerd4b = make_nerd("4b", (GX, 4.5, 0.95))       # shot 4b: lying flat
nerd6 = make_nerd("6", (BX - 1.5, 0.2, 0.95))   # shot 6: rolls over
nerd7 = make_nerd("7", (BX - 1.5, 0.5, 0.75))   # shot 7: laughs, flops back
# hide nerds not in their shot via scale 0 outside range is fragile; instead
# sets are far apart in X and cameras only ever frame their own set, EXCEPT
# the bedroom (shots 1/2/6/7 share it). Park the idle bedroom nerds under
# the bed (y=+5.5, z=-1) so they never appear in another bedroom shot.
for n, park_y in ((nerd1, 5.5), (nerd2, 5.5), (nerd6, 5.5), (nerd7, 5.5)):
    pass  # parking done with keyframes below (location per shot)

# ---- per-shot nerd placement keyframes (bedroom nerds share one set) ----
def park(nerd, frame):
    # scale-park: shrinking the root hides the whole nerd (location parking
    # alone leaves the head above the floor). Scale 0.001, not 0 (avoids
    # degenerate-matrix warnings).
    key(nerd["root"], "location", frame, (BX - 1.5, 5.5, -1.0))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (0.001, 0.001, 0.001))

def place_lying(nerd, frame):
    key(nerd["root"], "location", frame, (BX - 1.5, 0.2, 0.95))
    key(nerd["root"], "rotation_euler", frame, (math.radians(90), 0, 0))
    key(nerd["root"], "scale", frame, (1, 1, 1))

def place_sitting(nerd, frame, y=0.5):
    key(nerd["root"], "location", frame, (BX - 1.5, y, 0.75))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (1, 1, 1))

s1a, s1b = shot_frames(0)
s2a, s2b = shot_frames(1)
s4a, s4b = shot_frames(3)
s5a, s5b = shot_frames(4)
s6a, s6b = shot_frames(5)
s7a, s7b = shot_frames(6)
mid4 = (s4a + s4b) // 2
mid5 = (s5a + s5b) // 2

# nerd1: visible only in shot 1 (lying); parked otherwise
place_lying(nerd1, s1a)
place_lying(nerd1, s1b)
park(nerd1, s1b + 1)
# nerd2: lying at shot 2 start, sits up over 25 frames, parked otherwise
place_lying(nerd2, s2a)
place_sitting(nerd2, s2a + 25)
place_sitting(nerd2, s2b)
park(nerd2, s2b + 1)
# nerd6: lying shot 6; roll: rotation Y 0 -> 180 across the middle 40 frames
place_lying(nerd6, s6a)
key(nerd6["root"], "rotation_euler", s6a, (math.radians(90), 0, 0))
roll_f0 = (s6a + s6b) // 2 - 20
roll_f1 = (s6a + s6b) // 2 + 20
key(nerd6["root"], "rotation_euler", roll_f0, (math.radians(90), 0, 0))
key(nerd6["root"], "rotation_euler", roll_f1, (math.radians(90), math.radians(180), 0))
key(nerd6["root"], "rotation_euler", s6b, (math.radians(90), math.radians(180), 0))
# HOLD the lying pose through the whole of shot 6: without a location/scale
# key at s6b the root would interpolate toward the park key at s6b+1 and the
# nerd would slide under the bed shrinking for the entire shot (f1320 bug).
# NOTE: location+scale only — place_lying would also key rotation (90,0,0)
# at s6b and clobber the roll-end rotation (90,180,0) keyed just above.
key(nerd6["root"], "location", s6b, (BX - 1.5, 0.2, 0.95))
key(nerd6["root"], "scale", s6b, (1, 1, 1))
park(nerd6, s6b + 1)
# nerd7: sitting laughing, then flops back to lying at the end
place_sitting(nerd7, s7a)
place_sitting(nerd7, s7b - 60)
place_lying(nerd7, s7b - 30)
place_lying(nerd7, s7b)
park(nerd7, s7b + 1)
# nerd4a/4b are in their own set; keep them static in place, and scale-park
# whichever one is not in the current sub-shot (else cam4b sees nerd4a
# standing behind the bed, and cam4a sees nerd4b lying in the background)
key(nerd4a["root"], "location", 1, (GX, -2, 0.0))
key(nerd4a["root"], "scale", s4a, (1, 1, 1))
key(nerd4a["root"], "scale", mid4, (1, 1, 1))
key(nerd4a["root"], "scale", mid4 + 1, (0.001, 0.001, 0.001))
key(nerd4a["root"], "scale", s4b, (0.001, 0.001, 0.001))
key(nerd4b["root"], "location", 1, (GX, 5.2, 0.95))
key(nerd4b["root"], "rotation_euler", 1, (math.radians(90), 0, 0))
key(nerd4b["root"], "scale", s4a, (0.001, 0.001, 0.001))
key(nerd4b["root"], "scale", mid4, (0.001, 0.001, 0.001))
key(nerd4b["root"], "scale", mid4 + 1, (1, 1, 1))
key(nerd4b["root"], "scale", s4b, (1, 1, 1))
# frame-1 parks: before their first placement key, bedroom nerds 2/6/7 would
# otherwise sit at their creation spot overlapping nerd1 in shot 1
park(nerd2, 1)
park(nerd6, 1)
park(nerd7, 1)
# park again 1 frame before each placement: without this, the root would
# LINEAR-interpolate from the park spot to the bed across all of shot 1,
# growing from scale 0.001 to 1 in the foreground. A 1-frame jump is invisible.
park(nerd2, s2a - 1)
park(nerd6, s6a - 1)
park(nerd7, s7a - 1)

# ---- acting keyframes ----
# shot 1: head lifts when he wakes (word "wakes"); blanket stays
wake_f = s1a
for w, s, e in WORDS:
    if w.strip().lower() == "wakes":
        wake_f = sec_to_frame(s)
        break
key(nerd1["head"], "rotation_euler", s1a, (0, 0, 0))
key(nerd1["head"], "rotation_euler", wake_f, (math.radians(-18), 0, 0))
key(nerd1["head"], "rotation_euler", s1b, (math.radians(-18), 0, 0))
# shot 2: right arm to nose (pinch) + head shake
key(nerd2["armR"], "rotation_euler", s2a + 25, (0, 0, math.radians(-12)))
key(nerd2["armR"], "rotation_euler", s2a + 45, (math.radians(-70), 0, math.radians(-12)))
key(nerd2["armR"], "rotation_euler", s2b - 10, (math.radians(-70), 0, math.radians(-12)))
key(nerd2["armR"], "rotation_euler", s2b, (0, 0, math.radians(-12)))
key(nerd2["head"], "rotation_euler", s2a + 45, (0, 0, 0))
key(nerd2["head"], "rotation_euler", s2a + 60, (0, 0, math.radians(10)))
key(nerd2["head"], "rotation_euler", s2a + 75, (0, 0, math.radians(-10)))
key(nerd2["head"], "rotation_euler", s2a + 90, (0, 0, 0))
# shot 3: turbinates breathe (slow swell) + air puffs drift down the tunnel
s3a, s3b = shot_frames(2)
for turb, ph in ((turbL, 0), (turbR, 30)):
    key(turb, "scale", s3a, (0.55, 1.4, 0.75))
    key(turb, "scale", s3a + 60 + ph, (0.60, 1.5, 0.82))
    key(turb, "scale", s3b, (0.55, 1.4, 0.75))
for i, p in enumerate(air_puffs):
    x0 = p.location.x
    z0 = p.location.z
    key(p, "location", s3a, (x0, -5.5, z0))
    key(p, "location", s3b, (x0, 5.0, z0))
# shot 4: down arrows bob (4a); up arrows rise + sponges swell (4b).
# Arrows are parked (scale 0.001) outside their sub-shot: the red up-arrows
# and pink swell-sponges otherwise sit visible at the 4a frame edges.
for parts in down_arrows:
    for o in parts:
        key(o, "scale", s4a, (1, 1, 1))
        key(o, "location", s4a, o.location)
        o.location = (o.location.x, o.location.y, o.location.z - 0.25)
        key(o, "location", mid4, o.location)
        key(o, "scale", mid4, (1, 1, 1))
        o.location = (o.location.x, o.location.y, o.location.z + 0.25)
        key(o, "location", mid4 + 1, o.location)
        key(o, "scale", mid4 + 1, (0.001, 0.001, 0.001))
for parts in up_arrows:
    for o in parts:
        key(o, "scale", s4a, (0.001, 0.001, 0.001))
        key(o, "scale", mid4, (0.001, 0.001, 0.001))
        key(o, "scale", mid4 + 1, (1, 1, 1))
        key(o, "location", mid4 + 1, o.location)
        o.location = (o.location.x, o.location.y, o.location.z + 0.4)
        key(o, "location", s4b, o.location)
key(sponge_swell_L, "scale", s4a, (0.001, 0.001, 0.001))
key(sponge_swell_L, "scale", mid4, (0.001, 0.001, 0.001))
key(sponge_swell_L, "scale", mid4 + 1, (0.30, 0.30, 0.30))
key(sponge_swell_L, "scale", s4b, (0.55, 0.55, 0.55))
key(sponge_swell_R, "scale", s4a, (0.001, 0.001, 0.001))
key(sponge_swell_R, "scale", mid4, (0.001, 0.001, 0.001))
key(sponge_swell_R, "scale", mid4 + 1, (0.30, 0.30, 0.30))
key(sponge_swell_R, "scale", s4b, (0.55, 0.55, 0.55))
# shot 5: left blob swells while right shrinks, then SWAP at mid5
key(blobL, "scale", s5a, (0.7, 0.7, 0.7))
key(blobL, "scale", mid5 - 5, (1.15, 1.15, 1.15))
key(blobL, "scale", mid5 + 5, (0.55, 0.55, 0.55))
key(blobL, "scale", s5b, (0.55, 0.55, 0.55))
key(blobR, "scale", s5a, (1.15, 1.15, 1.15))
key(blobR, "scale", mid5 - 5, (0.55, 0.55, 0.55))
key(blobR, "scale", mid5 + 5, (1.15, 1.15, 1.15))
key(blobR, "scale", s5b, (1.15, 1.15, 1.15))
key(holeL, "scale", s5a, (1.0, 1.0, 1.0))
key(holeL, "scale", mid5 - 5, (0.7, 0.7, 0.7))
key(holeL, "scale", mid5 + 5, (1.05, 1.05, 1.05))
key(holeL, "scale", s5b, (1.05, 1.05, 1.05))
key(holeR, "scale", s5a, (0.7, 0.7, 0.7))
key(holeR, "scale", mid5 - 5, (1.05, 1.05, 1.05))
key(holeR, "scale", mid5 + 5, (0.7, 0.7, 0.7))
key(holeR, "scale", s5b, (0.7, 0.7, 0.7))
# shot 6: plug indicator swaps sides as he rolls. It sits BESIDE the head
# (x = head +- 0.9, y = -1.5, z = 1.3) so the front camera sees it; parked
# (scale 0.001) outside shot 6 — an unparked plug showed up as a stray dark
# ball in shots 1/2/7.
plug = sphere("Plug", (BX - 1.5 - 0.9, -1.5, 1.3), (0.16, 0.16, 0.16), M_PLUG, seg=12)
key(plug, "scale", s6a - 1, (0.001, 0.001, 0.001))
key(plug, "scale", s6a, (0.16, 0.16, 0.16))
key(plug, "location", s6a, (BX - 1.5 - 0.9, -1.5, 1.3))
key(plug, "location", roll_f0, (BX - 1.5 - 0.9, -1.5, 1.3))
key(plug, "location", roll_f1, (BX - 1.5 + 0.9, -1.5, 1.3))
key(plug, "location", s6b, (BX - 1.5 + 0.9, -1.5, 1.3))
key(plug, "scale", s6b, (0.16, 0.16, 0.16))
key(plug, "scale", s6b + 1, (0.001, 0.001, 0.001))
# shot 7: laugh — head back, mouth wide, arms up; then flop back + breath puffs
laugh_f = s7a + 20
key(nerd7["head"], "rotation_euler", s7a, (0, 0, 0))
key(nerd7["head"], "rotation_euler", laugh_f, (math.radians(-25), 0, 0))
key(nerd7["head"], "rotation_euler", s7b - 60, (math.radians(-25), 0, 0))
key(nerd7["head"], "rotation_euler", s7b - 30, (0, 0, 0))
key(nerd7["armL"], "rotation_euler", s7a, (0, 0, math.radians(12)))
key(nerd7["armL"], "rotation_euler", laugh_f, (math.radians(-75), 0, math.radians(12)))
key(nerd7["armL"], "rotation_euler", s7b - 60, (math.radians(-75), 0, math.radians(12)))
key(nerd7["armL"], "rotation_euler", s7b - 30, (0, 0, math.radians(12)))
key(nerd7["armR"], "rotation_euler", s7a, (0, 0, math.radians(-12)))
key(nerd7["armR"], "rotation_euler", laugh_f, (math.radians(-75), 0, math.radians(-12)))
key(nerd7["armR"], "rotation_euler", s7b - 60, (math.radians(-75), 0, math.radians(-12)))
key(nerd7["armR"], "rotation_euler", s7b - 30, (0, 0, math.radians(-12)))
breath_puffs = []
for i in range(3):
    p = sphere(f"BreathPuff{i}", (BX - 1.5, -1.6, 1.3), (0.10, 0.10, 0.10), M_AIR, seg=12)
    # parked until their moment (else 3 white balls sit by the pillow all video)
    key(p, "scale", s7a, (0.001, 0.001, 0.001))
    bf = s7b - 55 + i * 12
    key(p, "scale", bf - 1, (0.001, 0.001, 0.001))
    key(p, "location", bf, (BX - 1.5, -1.6, 1.3))
    key(p, "scale", bf, (0.10, 0.10, 0.10))
    key(p, "location", bf + 25, (BX - 1.5, -0.6, 1.7))
    key(p, "scale", bf + 25, (0.02, 0.02, 0.02))
    breath_puffs.append(p)

# ---- lip-sync on the acting nerds ----
lip_sync(nerd1, s1a, s1b)
lip_sync(nerd2, s2a, s2b)
lip_sync(nerd4a, s4a, mid4)
lip_sync(nerd4b, mid4, s4b)
lip_sync(nerd6, s6a, s6b)
lip_sync(nerd7, s7a, s7b - 30)
# laugh mouth: wide open during the laugh (overrides lip-sync in that window)
mb7 = nerd7["mouth_base"]
key(nerd7["mouth"], "scale", laugh_f, (mb7[0] * 2.4, mb7[1] * 2.4, mb7[2] * 2.4))
key(nerd7["mouth"], "scale", s7b - 60, (mb7[0] * 2.4, mb7[1] * 2.4, mb7[2] * 2.4))
key(nerd7["mouth"], "scale", s7b - 30, mb7)

# ================= POP-UPS ("?" hook, "!" twist, gold ring at the swap) =================
# Camera is created below; pop-ups get a TRACK_TO constraint to it afterwards.
qmark = text_popup("QMark", "?", (BX - 0.3, -1.0, 3.2), M_GOLD, size=1.6)
bang = text_popup("Bang", "!", (CX, -1.0, 4.8), M_GOLD, size=1.8)

def pop_scale(obj, f_in, f_out, peak=1.0):
    """Scale 0 -> pop -> hold -> 0. Text objects scale via obj.scale."""
    key(obj, "scale", f_in - 1, (0.001, 0.001, 0.001))
    key(obj, "scale", f_in, (peak * 1.25, peak * 1.25, peak * 1.25))
    key(obj, "scale", f_in + 6, (peak, peak, peak))
    key(obj, "scale", f_out - 1, (peak, peak, peak))
    key(obj, "scale", f_out, (0.001, 0.001, 0.001))

pop_scale(qmark, wake_f, wake_f + 70)
pop_scale(bang, mid5, mid5 + 70)
# gold ring: hidden until the swap, pops around the LEFT hole (the side that
# just swelled), holds, then hides
key(ring, "scale", s5a, (0.001, 0.001, 0.001))
key(ring, "scale", mid5 - 1, (0.001, 0.001, 0.001))
key(ring, "scale", mid5, (1.15, 1.15, 1.15))
key(ring, "scale", mid5 + 6, (1.0, 1.0, 1.0))
key(ring, "scale", mid5 + 70, (1.0, 1.0, 1.0))
key(ring, "scale", mid5 + 71, (0.001, 0.001, 0.001))
# ring must track the LEFT hole as it sits at (CX-1.6, -1.3, 3.0) — static, ok

# ================= CAMERA (one camera, hard cuts, push-in per shot) =================
bpy.ops.object.camera_add(location=(0, 7.5, 3.2))
cam = bpy.context.active_object
cam.name = "Camera"
scene.camera = cam
cam.data.lens = 40

def aim_cam(loc, target):
    aim = Vector(target) - Vector(loc)
    return aim.to_track_quat("-Z", "Y").to_euler()

def action_fcurves(obj):
    """F-Curves of obj's action, Blender-version-proof. Up to 4.3 actions
    expose .fcurves directly; 4.4+ layered Actions keep them in
    layer -> strip -> channelbag(slot). (GH runners now install Blender 5.0.1,
    where action.fcurves does not exist and channelbag() needs the slot.)"""
    anim = obj.animation_data
    if anim is None or anim.action is None:
        return []
    action = anim.action
    if hasattr(action, "fcurves"):
        try:
            return list(action.fcurves)
        except Exception:
            pass
    fcs = []
    slot = getattr(anim, "action_slot", None)
    for layer in getattr(action, "layers", []):
        for strip in getattr(layer, "strips", []):
            cb = getattr(strip, "channelbag", None)
            if cb is None:
                continue
            try:
                bag = cb(slot) if callable(cb) else cb
            except Exception:
                continue
            if bag is not None:
                fcs.extend(bag.fcurves)
    return fcs

def cam_key(frame, loc, target, interp):
    cam.location = loc
    cam.rotation_euler = aim_cam(loc, target)
    cam.keyframe_insert(data_path="location", frame=frame)
    cam.keyframe_insert(data_path="rotation_euler", frame=frame)
    # interpolation of the segment STARTING at this key
    for fc in action_fcurves(cam):
        if fc.data_path in ("location", "rotation_euler"):
            for kp in fc.keyframe_points:
                if kp.co.x == frame:
                    kp.interpolation = interp

# (start frame, end frame, loc A, loc B push-in, target)
CAM_SHOTS = [
    (s1a, s1b, (BX + 0.5, 6.0, 3.4), (BX + 0.3, 5.2, 3.1), (BX - 1.5, -0.8, 1.1)),
    (s2a, s2b, (BX - 1.5, 5.5, 2.4), (BX - 1.2, 4.6, 2.2), (BX - 1.5, 0.5, 1.6)),
    (s3a, s3b, (NX, 6.5, 2.5), (NX, 5.6, 2.5), (NX, -1.0, 2.2)),
    (s4a, mid4, (GX + 0.5, 6.5, 3.4), (GX + 0.3, 5.8, 3.2), (GX, -2.0, 2.4)),
    (mid4 + 1, s4b, (GX + 5.5, 8.5, 3.0), (GX + 4.8, 7.8, 2.8), (GX, 4.5, 1.5)),
    (s5a, s5b, (CX, 9.0, 3.2), (CX, 8.0, 3.2), (CX, -1.8, 3.0)),
    (s6a, s6b, (BX + 0.5, 7.5, 3.2), (BX + 0.3, 6.6, 3.0), (BX - 1.5, -0.5, 1.2)),
    (s7a, s7b, (BX + 0.5, 7.5, 3.5), (BX + 0.3, 6.8, 3.3), (BX - 1.5, -1.0, 1.5)),
]
for i, (fa, fb, locA, locB, tgt) in enumerate(CAM_SHOTS):
    # key at shot START: LINEAR (push-in toward B within the shot)
    cam_key(fa, locA, tgt, "LINEAR")
    # key at shot END: CONSTANT (hold, then hard cut at the next shot start)
    cam_key(fb, locB, tgt, "CONSTANT")

# pop-ups face the camera
for obj in (qmark, bang):
    con = obj.constraints.new(type="TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"

# ---- scene lights that cover every set ----
sun_light("MainSun", (4, -3, 10), (math.radians(50), 0, math.radians(30)), 2.0)

# ================= RENDER the requested frame range =================
bpy.context.view_layer.update()
for f in range(START, END + 1):
    t_f = time.time()
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    if (f - START) % 10 == 0 or f == END:
        print(f"BLENDER_051_STORY: frame {f} rendered in {time.time() - t_f:.1f}s")

print(f"BLENDER_051_STORY: DONE frames {START}-{END} total {time.time() - t0:.1f}s")
