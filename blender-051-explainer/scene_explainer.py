# blender-051-explainer/scene_explainer.py
# 051 PROFESSIONAL EXPLAINER (original script + VO, 59.205s) in Blender headless.
# 036 formula: TWO alternating worlds — (1) nerd PERFORMS in the bedroom
# (shots 1, 6a, 7) and (2) FULL-SCREEN nose illustrations for each claim
# (shots 2, 3, 4, 5, 6b). No story arc, no 2 AM cold open — pure explainer.
# Whole-nose illustrations: a side CUTAWAY (nose tip + nostril + passage +
# turbinates + throat) for shots 2-4, and a FRONT nose (bridge + 2 nostrils
# with turbinate blobs behind them) for shots 5-6b. The story build's
# t=35 failure (two pink balls, no nose context) is NOT repeated.
# Fixes vs story build: yellow BRIGHT (emission + stronger warm light),
# rounded body (bigger bevel), payoff frame FILLED (bookshelf, pictures,
# books, lamp), hook camera 3/4 side (face reads, no foreshorten).
# Pop-ups: "?" hook, "!" cycle twist, "+ FOLLOW" CTA. Hard cuts, no subs.
# Reuses: make_nerd / lip_sync / action_fcurves from scene_story.py
# (Blender 5.0.1 layered-Actions proof). All state-change keys land ON the
# camera-cut frame (f798 1-frame cone-flash lesson: never pop 1 frame early).
# Usage: blender -b --python scene_explainer.py -- --start 1 --end 100
#        --total 1777 --timings timings.json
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
    {"start": 1, "end": 200}, {"start": 201, "end": 420},
    {"start": 421, "end": 640}, {"start": 641, "end": 875},
    {"start": 876, "end": 1095}, {"start": 1096, "end": 1350},
    {"start": 1351, "end": TOTAL},
]
WORDS = timings.get("words", [])

def shot_frames(i):
    s = SHOTS[i]
    return s["start"], s["end"]

def sec_to_frame(s):
    return max(1, min(TOTAL, int(round(s * 30)) + 1))

def word_frame(word, default):
    for w, s, e in WORDS:
        if w.strip().lower() == word:
            return sec_to_frame(s)
    return default

print(f"BLENDER_051_EXPLAINER: Blender {bpy.app.version[0]}.{bpy.app.version[1]}.{bpy.app.version[2]} frames {START}-{END} of {TOTAL}")

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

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

world = bpy.data.worlds.new("Night")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.05, 0.06, 0.14, 1.0)
bg.inputs[1].default_value = 1.0
scene.world = world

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
    try:
        bpy.ops.mesh.primitive_capsule_add(location=loc, rotation=rot, radius=radius, depth=length)
        o = bpy.context.active_object
        o.name = name
        o.data.materials.append(material)
        return o
    except Exception:
        return cylinder(name, loc, rot, radius, length, material)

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
# YELLOW FIX: brighter base + slight warm emission so it reads YELLOW (not
# dark olive) even in the night-lit bedroom. Emission 0.35 is a lift, not a glow.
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
M_YELLOW = mat("Yellow", (1.0, 0.84, 0.22), 0.6, emit=(1.0, 0.72, 0.08), emit_strength=0.35)
M_BLUE = mat("BluePocket", (0.25, 0.65, 0.95), 0.6)
M_GREY = mat("Grey", (0.22, 0.22, 0.25), 0.7)
M_GOLD = mat("Gold", (1.0, 0.75, 0.2), 0.4, emit=(1.0, 0.7, 0.15), emit_strength=1.5)
M_FLESH = mat("Flesh", (0.85, 0.45, 0.40), 0.7)
M_FLESH_DARK = mat("FleshDark", (0.60, 0.25, 0.28), 0.8)
M_FLESH_PALE = mat("FleshPale", (0.93, 0.62, 0.55), 0.7)
M_TURB = mat("Turbinate", (0.92, 0.38, 0.38), 0.6)
M_TURB_DARK = mat("TurbinateDark", (0.78, 0.22, 0.25), 0.6)
M_BLOOD = mat("Blood", (0.75, 0.08, 0.10), 0.5, emit=(0.6, 0.05, 0.08), emit_strength=0.6)
M_ARROW = mat("Arrow", (0.30, 0.65, 1.0), 0.5, emit=(0.25, 0.55, 1.0), emit_strength=1.0)
M_ARROW_UP = mat("ArrowUp", (0.85, 0.10, 0.08), 0.5, emit=(0.7, 0.05, 0.05), emit_strength=0.8)
M_AIR = mat("Air", (0.95, 0.98, 1.0), 0.9, emit=(0.9, 0.95, 1.0), emit_strength=0.5)
M_PLUG = mat("Plug", (0.15, 0.10, 0.12), 0.6)
M_TISSUE = mat("Tissue", (0.95, 0.95, 0.95), 0.9)
M_LAMP = mat("Lamp", (1.0, 0.75, 0.35), 0.8, emit=(1.0, 0.7, 0.3), emit_strength=1.5)
M_BOOK_R = mat("BookR", (0.75, 0.25, 0.25), 0.7)
M_BOOK_G = mat("BookG", (0.25, 0.55, 0.30), 0.7)
M_BOOK_B = mat("BookB", (0.20, 0.40, 0.75), 0.7)
M_BOOK_Y = mat("BookY", (0.95, 0.75, 0.20), 0.7)
M_FRAME = mat("Frame", (0.55, 0.38, 0.20), 0.6)
M_PIC = mat("Pic", (0.55, 0.75, 0.85), 0.8)
M_ROSE = mat("Rose", (0.72, 0.42, 0.48), 0.85)

# ================= NERD BUILDER (matches character-ref.jpg) =================
def make_nerd(tag, loc):
    bpy.ops.object.empty_add(location=loc)
    root = bpy.context.active_object
    root.name = f"Nerd{tag}Root"
    legL = capsule(f"Nerd{tag}LegL", (loc[0] - 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legL, root)
    legR = capsule(f"Nerd{tag}LegR", (loc[0] + 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legR, root)
    # ROUNDED body: bigger bevel (0.18) than the story build (0.12) — the
    # reference is a soft rounded rectangle, never a slab.
    body = rbox(f"Nerd{tag}Body", (loc[0], loc[1], 1.45), (0.95, 0.60, 1.10), M_YELLOW, bevel=0.18)
    parent_to(body, root)
    pocket = rbox(f"Nerd{tag}Pocket", (loc[0], loc[1] + 0.31, 1.35), (0.30, 0.06, 0.28), M_BLUE, bevel=0.03)
    parent_to(pocket, root)
    armL = capsule(f"Nerd{tag}ArmL", (loc[0] - 0.60, loc[1], 1.45), (0, 0, math.radians(12)), 0.14, 0.62, M_GREY)
    parent_to(armL, root)
    armR = capsule(f"Nerd{tag}ArmR", (loc[0] + 0.60, loc[1], 1.45), (0, 0, math.radians(-12)), 0.14, 0.62, M_GREY)
    parent_to(armR, root)
    HEAD_C = Vector((loc[0], loc[1], 2.62))
    head = sphere(f"Nerd{tag}Head", HEAD_C, (0.62, 0.58, 0.62), M_WHITE, seg=32)
    for p in head.data.polygons:
        p.use_smooth = True
    parent_to(head, root)
    bpy.context.view_layer.update()
    R = Matrix.Rotation(0.0, 4, "X")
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
    base = nerd["mouth_base"]
    open_s = (base[0] * 1.7, base[1] * 1.7, base[2] * 1.7)
    mouth = nerd["mouth"]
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

# ================= SET 1: BEDROOM (x=0; shots 1, 6a, 7) =================
BX = 0.0
box("BedroomFloor", (BX, 0, -0.1), (7, 6, 0.1), M_FLOOR)
box("BedroomWall", (BX, -5, 3.0), (7, 0.15, 3.0), M_WALL)
box("BedroomWallL", (BX - 6.5, 0, 3.0), (0.15, 6, 3.0), M_WALL)
box("BedFrame", (BX - 1.5, 0, 0.35), (2.2, 3.2, 0.35), M_BEDFRAME)
box("BedMattress", (BX - 1.5, 0, 0.75), (2.0, 3.0, 0.15), M_MATTRESS)
rbox("Pillow", (BX - 1.5, -2.2, 0.95), (1.6, 0.7, 0.25), M_PILLOW, bevel=0.08)
rbox("Blanket", (BX - 1.5, 1.0, 0.95), (1.9, 1.9, 0.18), M_BLANKET, bevel=0.08)
# window with moon + stars on the back wall
box("WindowFrame", (BX + 2.5, -4.8, 3.2), (1.6, 0.1, 1.8), M_BEDFRAME)
moon = sphere("Moon", (BX + 2.5, -4.6, 3.6), (0.45, 0.1, 0.45), M_MOON, seg=24)
for i, (sx, sy, sz, sr) in enumerate([(-1.2, -4.7, 4.6, 0.06), (0.8, -4.7, 4.8, 0.05),
                                      (2.0, -4.7, 2.2, 0.05), (-0.4, -4.7, 2.4, 0.04)]):
    sphere(f"Star{i}", (BX + sx + 1.5, sy, sz), (sr, sr, sr), M_STAR, seg=8)
# bedside lamp + table + tissue box
cylinder("LampBase", (BX + 1.8, -3.5, 0.4), (0, 0, 0), 0.18, 0.8, M_BEDFRAME)
cone("LampShade", (BX + 1.8, -3.5, 1.05), (0, 0, 0), 0.35, 0.45, M_LAMP)
rbox("TissueBox", (BX + 1.8, -2.6, 0.95), (0.5, 0.35, 0.3), M_TISSUE, bevel=0.04)
point_light("LampLight", (BX + 1.8, -3.2, 1.6), 200, color=(1.0, 0.72, 0.35))
point_light("MoonLight", (BX + 2.5, -3.0, 4.0), 60, color=(0.65, 0.75, 1.0))
# warm fill right over the bed so the yellow sweater reads YELLOW
point_light("BedFill", (BX - 1.5, 1.5, 4.2), 180, color=(1.0, 0.85, 0.6))
# PAYOFF FILL (story shot 7 was dark + empty on the left): bookshelf with
# books on the left wall, framed pictures on the back wall, book stack on
# the bedside table — the frame is full in every bedroom shot.
box("Shelf1", (BX - 6.2, 1.5, 2.2), (0.25, 2.2, 0.12), M_BEDFRAME)
box("Shelf2", (BX - 6.2, 1.5, 3.2), (0.25, 2.2, 0.12), M_BEDFRAME)
book_mats = [M_BOOK_R, M_BOOK_G, M_BOOK_B, M_BOOK_Y]
for i in range(8):
    bm = book_mats[i % 4]
    z = 2.45 if i < 4 else 3.45
    y = 0.6 + (i % 4) * 0.45
    box(f"ShelfBook{i}", (BX - 6.2, y, z), (0.18, 0.18, 0.25), bm)
box("PicFrame1", (BX - 2.8, -4.8, 3.4), (0.9, 0.06, 0.7), M_FRAME)
box("Pic1", (BX - 2.8, -4.75, 3.4), (0.75, 0.05, 0.55), M_PIC)
box("PicFrame2", (BX - 0.6, -4.8, 3.8), (0.7, 0.06, 0.55), M_FRAME)
box("Pic2", (BX - 0.6, -4.75, 3.8), (0.58, 0.05, 0.43), M_ROSE)
for i, bm in enumerate([M_BOOK_B, M_BOOK_R, M_BOOK_G]):
    box(f"TableBook{i}", (BX + 1.8, -2.0 + i * 0.0, 1.05 + i * 0.16), (0.45, 0.35, 0.07), bm)

# ============ SET 2: GIANT NOSE CUTAWAY (x=40; shots 2, 3, 4) ============
# Round 3 redesign — round 2 FAIL: the cranium egg + chin/neck blocks did
# NOT read as a head (egg + random blocks), nose tip barely visible.
# Now: NO head at all. The nose itself, GIANT, fills the frame: upper wedge
# (cone) + lower nose + back slab form the nose silhouette; the passage is a
# horizontal SLOT through it with turbinates hanging inside; a darker face
# panel behind gives depth. A nose this big needs no other context.
# Screen note: camera looks -Y, so screen-right = -X (nose-tip side).
NX = 40.0
# rose backdrop so the nose never floats on void blue
box("CutBack", (NX, -2.5, 4.0), (7.5, 0.15, 7.0), M_ROSE)
# face panel behind the nose (darker flesh = the face the nose sticks out of)
box("FacePanel", (NX + 1.5, -1.4, 4.0), (3.6, 0.15, 3.6), M_FLESH)
# upper nose: cone pointing -X (apex = tip, screen right), lower edge ~z 3.6
_nu = cone("NoseUpper", (NX - 0.1, -0.5, 5.1), (0, math.radians(-90), 0), 1.5, 4.0, M_FLESH_PALE)
for p in _nu.data.polygons:
    p.use_smooth = True
_ntb = sphere("NoseTipBall", (NX - 2.2, -0.4, 4.9), (0.85, 0.85, 0.85), M_FLESH_PALE, seg=20)
for p in _ntb.data.polygons:
    p.use_smooth = True
# lower nose: rounded box, top edge z 2.6
rbox("NoseLower", (NX + 0.0, -0.5, 2.1), (4.2, 1.2, 1.0), M_FLESH_PALE, bevel=0.25)
# back slab: vertical back edge where the nose meets the face
rbox("NoseBack", (NX + 2.0, -0.7, 4.0), (1.0, 1.0, 4.6), M_FLESH_PALE, bevel=0.2)
# passage: horizontal slot z 2.6..3.6, nostril (x -2.5) to throat (+2.6)
box("PassBack", (NX + 0.0, -0.9, 3.1), (2.3, 0.15, 0.55), M_FLESH_DARK)
# nostril opening: dark disc under the tip, at the passage entrance
cylinder("Nostril", (NX - 2.05, 0, 3.0), (math.radians(90), 0, 0), 0.42, 0.25, M_PLUG)
# throat exit: dark disc at the back end + tube down
cylinder("Throat", (NX + 2.15, 0, 3.1), (0, math.radians(90), 0), 0.5, 0.25, M_PLUG)
cylinder("ThroatTube", (NX + 2.15, -0.5, 2.2), (0, 0, 0), 0.5, 1.4, M_FLESH_DARK)
# turbinates: 3 spongy ridges hanging from the slot ceiling INTO the passage
turbs = []
for i, tx in enumerate([-1.0, 0.2, 1.4]):
    t = sphere(f"Turb{i}", (NX + tx, 0, 3.35), (0.5, 0.45, 0.38), M_TURB, seg=20)
    for p in t.data.polygons:
        p.use_smooth = True
    turbs.append(t)
    # blood vessels: red dots ON the front face of each turbinate, PARENTED
    # to the turbinate so they stay on the surface as it swells/slims
    # (round 3: unparented dots sank inside the ball at full swell)
    for j, dz in enumerate([-0.16, 0.0, 0.16]):
        _v = sphere(f"TurbVessel{i}_{j}", (NX + tx, 0.48, 3.35 + dz), (0.12, 0.12, 0.12), M_BLOOD, seg=10)
        parent_to(_v, t)
# airflow puffs travelling front (-X) to back (+X) through the passage gap
air_puffs = []
for i in range(5):
    p = sphere(f"AirPuff{i}", (NX - 2.0 + i * 1.0, 0.3, 2.85), (0.13, 0.13, 0.13), M_AIR, seg=12)
    air_puffs.append(p)

def arrow(name, loc, material, flip=False):
    shaft = cylinder(name + "Shaft", (loc[0], loc[1], loc[2] + (0.55 if not flip else -0.55)),
                     (0, 0, 0), 0.09, 1.1, material)
    cone_rot = (math.radians(180), 0, 0) if not flip else (0, 0, 0)
    head_c = cone(name + "Head", (loc[0], loc[1], loc[2] + (-0.35 if not flip else 0.35)),
                  cone_rot, 0.28, 0.6, material)
    return [shaft, head_c]

# shot 3: BLUE down arrows (blood drains DOWN) above the nose
down_arrows = []
for i, dx in enumerate([-1.0, 0.2, 1.4]):
    down_arrows.append(arrow(f"DownArrow{i}", (NX + dx, 0.3, 6.9), M_ARROW))
# shot 4: RED up arrows (blood flows back UP) below the nose
up_arrows = []
for i, dx in enumerate([-1.0, 0.2, 1.4]):
    up_arrows.append(arrow(f"UpArrow{i}", (NX + dx, 0.3, 1.1), M_ARROW_UP, flip=True))
point_light("CutLight1", (NX, 4.5, 5.0), 300, color=(1.0, 0.85, 0.8))
point_light("CutLight2", (NX, 4.0, 2.5), 150, color=(1.0, 0.6, 0.55))

# ============ SET 3: FRONT NOSE (x=120; shots 5, 6b) ============
# Whole nose from the front: bridge + nose tip mass + TWO nostril openings
# with turbinate blobs behind them. One side swollen (pink fills the
# nostril = blocked), the other open (dark hole + air flowing out).
CX = 120.0
box("CycleFloor", (CX, 0, -0.1), (7, 6, 0.1), M_FLOOR)
box("CycleBack", (CX, -2.5, 3.0), (7, 0.15, 6.0), M_ROSE)
# nose tip mass facing the camera
_front_nose = sphere("FrontNose", (CX, -1.0, 2.9), (1.6, 0.7, 1.05), M_FLESH_PALE, seg=32)
for p in _front_nose.data.polygons:
    p.use_smooth = True
# bridge ridge above the nostrils
rbox("NoseBridge", (CX, -0.9, 4.6), (0.5, 0.4, 1.8), M_FLESH_PALE, bevel=0.15)
# alar wings: flare at the nostril level — what makes it read as a nose
for _sx in (-1, 1):
    _w = sphere(f"NoseWing{'L' if _sx < 0 else 'R'}", (CX + _sx * 1.05, -0.9, 2.5), (0.45, 0.4, 0.5), M_FLESH_PALE, seg=20)
    for p in _w.data.polygons:
        p.use_smooth = True
# nostril openings: dark discs proud of the nose front face
holeL = cylinder("HoleL", (CX - 0.62, -0.35, 2.15), (math.radians(90), 0, 0), 0.48, 0.25, M_PLUG)
holeR = cylinder("HoleR", (CX + 0.62, -0.35, 2.15), (math.radians(90), 0, 0), 0.48, 0.25, M_PLUG)
# turbinate blobs in FRONT of the discs: big pink = blocked, small = open
blobL = sphere("BlobL", (CX - 0.62, -0.28, 2.15), (0.55, 0.55, 0.55), M_TURB, seg=20)
blobR = sphere("BlobR", (CX + 0.62, -0.28, 2.15), (0.55, 0.55, 0.55), M_TURB, seg=20)
for _b in (blobL, blobR):
    for p in _b.data.polygons:
        p.use_smooth = True
# gold magnifier ring (pops around the side that just blocked)
ring = torus("GoldRing", (CX - 0.62, -0.15, 2.15), M_GOLD, major=0.75, minor=0.08)
ring.rotation_euler = (math.radians(90), 0, 0)
# air puffs drifting out of the OPEN nostril toward the camera
cycle_puffs = []
for i in range(3):
    p = sphere(f"CyclePuff{i}", (CX + 0.62, 0.6, 2.15), (0.12, 0.12, 0.12), M_AIR, seg=12)
    cycle_puffs.append(p)
point_light("CycleLight", (CX, 3, 4.5), 280, color=(1.0, 0.9, 0.8))

# ================= NERDS (acting shots only) =================
nerd1 = make_nerd("1", (BX - 1.5, 0.2, 0.95))   # shot 1: lying, wakes, "?"
nerd6 = make_nerd("6", (BX - 1.5, 0.2, 0.95))   # shot 6a: rolls over
nerd7 = make_nerd("7", (BX - 1.5, 0.5, 0.75))   # shot 7: sits up, breathes free

def park(nerd, frame):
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
s3a, s3b = shot_frames(2)
s4a, s4b = shot_frames(3)
s5a, s5b = shot_frames(4)
s6a, s6b = shot_frames(5)
s7a, s7b = shot_frames(6)
mid5 = (s5a + s5b) // 2
mid6 = (s6a + s6b) // 2
# shot 6 splits: 6a nerd rolls in bed, 6b front-nose swap (camera cut at mid6)
s6b_start = mid6

# nerd1: visible only in shot 1
place_lying(nerd1, s1a)
place_lying(nerd1, s1b)
park(nerd1, s1b + 1)
# nerd6: lying shot 6a; roll across the middle 40 frames of 6a
place_lying(nerd6, s6a)
key(nerd6["root"], "rotation_euler", s6a, (math.radians(90), 0, 0))
roll_f0 = (s6a + mid6) // 2 - 20
roll_f1 = (s6a + mid6) // 2 + 20
key(nerd6["root"], "rotation_euler", roll_f0, (math.radians(90), 0, 0))
key(nerd6["root"], "rotation_euler", roll_f1, (math.radians(90), math.radians(180), 0))
key(nerd6["root"], "rotation_euler", mid6, (math.radians(90), math.radians(180), 0))
key(nerd6["root"], "location", mid6, (BX - 1.5, 0.2, 0.95))
key(nerd6["root"], "scale", mid6, (1, 1, 1))
park(nerd6, mid6 + 1)
# nerd7: sitting, relieved, presenting the CTA to camera to the very end
# (round 2 FAIL: flop-back at s7b-30 left the CTA frame showing a lying
# nerd with no "+ FOLLOW" visible yet)
place_sitting(nerd7, s7a)
place_sitting(nerd7, s7b)
park(nerd7, s7b + 1)
park(nerd6, 1)
park(nerd7, 1)
park(nerd6, s6a - 1)
park(nerd7, s7a - 1)

# ---- acting keyframes ----
# shot 1: head tilts up toward the foot-end camera so the FACE reads
# (face normal points +Y after the lying root rotation; -55 deg about local
# X tips it toward the camera). f96 round 1 FAIL: 25-deg camera + flat head
# hid the mouth behind the dome and foreshortened the face.
changed_f = word_frame("changed", s1b - 20)
key(nerd1["head"], "rotation_euler", s1a, (math.radians(-30), 0, 0))
key(nerd1["head"], "rotation_euler", changed_f, (math.radians(-55), 0, 0))
key(nerd1["head"], "rotation_euler", s1b, (math.radians(-55), 0, 0))
# shot 6a: plug indicator swaps sides as he rolls (beside the head, front cam sees it)
plug = sphere("Plug", (BX - 1.5 - 0.9, 1.2, 1.15), (0.16, 0.16, 0.16), M_PLUG, seg=12)
key(plug, "scale", s6a - 1, (0.001, 0.001, 0.001))
key(plug, "scale", s6a, (0.16, 0.16, 0.16))
key(plug, "location", s6a, (BX - 1.5 - 0.9, 1.2, 1.15))
key(plug, "location", roll_f0, (BX - 1.5 - 0.9, 1.2, 1.15))
key(plug, "location", roll_f1, (BX - 1.5 + 0.9, 1.2, 1.15))
key(plug, "location", mid6, (BX - 1.5 + 0.9, 1.2, 1.15))
key(plug, "scale", mid6, (0.16, 0.16, 0.16))
key(plug, "scale", mid6 + 1, (0.001, 0.001, 0.001))
# shot 7: relieved — head back, arms up in a shrug, breath puffs; stays sitting
relief_f = s7a + 20
key(nerd7["head"], "rotation_euler", s7a, (0, 0, 0))
key(nerd7["head"], "rotation_euler", relief_f, (math.radians(-25), 0, 0))
key(nerd7["head"], "rotation_euler", s7b, (math.radians(-25), 0, 0))
for arm, sgn in ((nerd7["armL"], 12), (nerd7["armR"], -12)):
    key(arm, "rotation_euler", s7a, (0, 0, math.radians(sgn)))
    key(arm, "rotation_euler", relief_f, (math.radians(-60), 0, math.radians(sgn)))
    key(arm, "rotation_euler", s7b, (math.radians(-60), 0, math.radians(sgn)))
breath_puffs = []
for i in range(3):
    p = sphere(f"BreathPuff{i}", (BX - 1.5, 1.4, 2.4), (0.10, 0.10, 0.10), M_AIR, seg=12)
    key(p, "scale", s7a, (0.001, 0.001, 0.001))
    bf = s7b - 55 + i * 12
    key(p, "scale", bf - 1, (0.001, 0.001, 0.001))
    key(p, "location", bf, (BX - 1.5, 1.4, 2.4))
    key(p, "scale", bf, (0.10, 0.10, 0.10))
    key(p, "location", bf + 25, (BX - 1.5, 2.4, 2.7))
    key(p, "scale", bf + 25, (0.02, 0.02, 0.02))
    breath_puffs.append(p)

# ---- turbinate states per illustration shot (keyed ON shot boundaries) ----
# shot 2: base size, gentle breathing pulse. shot 3: SLIM (0.75x) + fast air.
# shot 4: SWELL 0.75 -> 1.55x across the shot (airway narrows), air stalls.
TURB_BASE = (0.5, 0.45, 0.38)
TURB_SLIM = (0.38, 0.34, 0.28)
TURB_SWELL = (0.78, 0.70, 0.80)
for i, t in enumerate(turbs):
    key(t, "scale", s2a, TURB_BASE)
    key(t, "scale", s2a + 40, (0.55, 0.49, 0.42))
    key(t, "scale", s2b, TURB_BASE)
    key(t, "scale", s3a, TURB_SLIM)
    key(t, "scale", s3b, TURB_SLIM)
    key(t, "scale", s4a, TURB_SLIM)
    key(t, "scale", s4b - 20, TURB_SWELL)
    key(t, "scale", s4b, TURB_SWELL)
# down arrows: visible ONLY in shot 3 (parked before s3a and after s3b, keys
# land ON the camera-cut frames, never one frame early — f798 lesson)
for parts in down_arrows:
    for o in parts:
        key(o, "scale", s3a - 1, (0.001, 0.001, 0.001))
        key(o, "scale", s3a, (1, 1, 1))
        key(o, "location", s3a, o.location)
        o.location = (o.location.x, o.location.y, o.location.z - 0.3)
        key(o, "location", s3b, o.location)
        key(o, "scale", s3b, (1, 1, 1))
        key(o, "scale", s3b + 1, (0.001, 0.001, 0.001))
# up arrows: visible ONLY in shot 4, rising through the shot
for parts in up_arrows:
    for o in parts:
        key(o, "scale", s4a - 1, (0.001, 0.001, 0.001))
        key(o, "scale", s4a, (1, 1, 1))
        key(o, "location", s4a, o.location)
        o.location = (o.location.x, o.location.y, o.location.z + 0.45)
        key(o, "location", s4b, o.location)
        key(o, "scale", s4b, (1, 1, 1))
        key(o, "scale", s4b + 1, (0.001, 0.001, 0.001))
# air puffs in the cutaway: flow front->back in shots 2-3; in shot 4 they
# crawl and STOP as the airway narrows (last third frozen).
for i, p in enumerate(air_puffs):
    x0 = p.location.x
    z0 = p.location.z
    y0 = p.location.y
    key(p, "location", s2a, (x0, y0, z0))
    key(p, "location", s2b, (x0 + 4.0, y0, z0))
    key(p, "location", s3a, (x0, y0, z0))
    key(p, "location", s3b, (x0 + 4.0, y0, z0))
    key(p, "location", s4a, (x0, y0, z0))
    key(p, "location", s4a + (s4b - s4a) // 3, (x0 + 1.5, y0, z0))
    key(p, "location", s4b, (x0 + 1.5, y0, z0))
# cycle blobs: shot 5 starts LEFT blocked / RIGHT open, SWAPS at mid5.
# shot 6b starts LEFT open / RIGHT blocked, SWAPS back at its midpoint.
BLOB_BLOCK = (0.62, 0.62, 0.62)
BLOB_OPEN = (0.28, 0.28, 0.28)
mid6b = (s6b_start + s6b) // 2
key(blobL, "scale", s5a, BLOB_BLOCK)
key(blobL, "scale", mid5 - 5, BLOB_BLOCK)
key(blobL, "scale", mid5 + 5, BLOB_OPEN)
key(blobL, "scale", s5b, BLOB_OPEN)
key(blobL, "scale", s6b_start, BLOB_OPEN)
key(blobL, "scale", mid6b - 5, BLOB_OPEN)
key(blobL, "scale", mid6b + 5, BLOB_BLOCK)
key(blobL, "scale", s6b, BLOB_BLOCK)
key(blobR, "scale", s5a, BLOB_OPEN)
key(blobR, "scale", mid5 - 5, BLOB_OPEN)
key(blobR, "scale", mid5 + 5, BLOB_BLOCK)
key(blobR, "scale", s5b, BLOB_BLOCK)
key(blobR, "scale", s6b_start, BLOB_BLOCK)
key(blobR, "scale", mid6b - 5, BLOB_BLOCK)
key(blobR, "scale", mid6b + 5, BLOB_OPEN)
key(blobR, "scale", s6b, BLOB_OPEN)
# cycle air puffs: out of the OPEN nostril; side follows the open blob.
# left open in [mid5, s5b] and [s6b_start, mid6b]; right open otherwise.
def puff_side_keys(p, x_open_left, x_open_right):
    key(p, "location", s5a, (x_open_right, 0.6, 2.15))
    key(p, "location", mid5 - 5, (x_open_right, 1.8, 2.15))
    key(p, "location", mid5 + 5, (x_open_left, 0.6, 2.15))
    key(p, "location", s5b, (x_open_left, 1.8, 2.15))
    key(p, "location", s6b_start, (x_open_left, 0.6, 2.15))
    key(p, "location", mid6b - 5, (x_open_left, 1.8, 2.15))
    key(p, "location", mid6b + 5, (x_open_right, 0.6, 2.15))
    key(p, "location", s6b, (x_open_right, 1.8, 2.15))
for p in cycle_puffs:
    puff_side_keys(p, CX - 0.62, CX + 0.62)

# ---- lip-sync on the acting nerds ----
lip_sync(nerd1, s1a, s1b)
lip_sync(nerd6, s6a, mid6)
lip_sync(nerd7, s7a, s7b - 30)
mb7 = nerd7["mouth_base"]
key(nerd7["mouth"], "scale", relief_f, (mb7[0] * 2.4, mb7[1] * 2.4, mb7[2] * 2.4))
key(nerd7["mouth"], "scale", s7b - 5, (mb7[0] * 2.4, mb7[1] * 2.4, mb7[2] * 2.4))
key(nerd7["mouth"], "scale", s7b, mb7)

# ================= POP-UPS ("?" hook, "!" twist, "+ FOLLOW" CTA) =================
qmark = text_popup("QMark", "?", (BX - 0.2, -1.8, 3.0), M_GOLD, size=1.6)
bang = text_popup("Bang", "!", (CX, -0.5, 5.2), M_GOLD, size=1.8)
follow_f = word_frame("watch", s7b - 100)
follow = text_popup("Follow", "+ FOLLOW", (BX - 1.5, -0.5, 4.6), M_GOLD, size=0.35)

def pop_scale(obj, f_in, f_out, peak=1.0):
    key(obj, "scale", f_in - 1, (0.001, 0.001, 0.001))
    key(obj, "scale", f_in, (peak * 1.25, peak * 1.25, peak * 1.25))
    key(obj, "scale", f_in + 6, (peak, peak, peak))
    key(obj, "scale", f_out - 1, (peak, peak, peak))
    key(obj, "scale", f_out, (0.001, 0.001, 0.001))

pillow_f = word_frame("pillow", s1a + 90)
pop_scale(qmark, pillow_f, s1b)
pop_scale(bang, mid5, mid5 + 70)
pop_scale(follow, follow_f, s7b)
# gold ring: hidden until the swap, pops around the side that just BLOCKED
# (right hole at mid5), holds, then hides
key(ring, "scale", s5a, (0.001, 0.001, 0.001))
key(ring, "scale", mid5 - 1, (0.001, 0.001, 0.001))
key(ring, "scale", mid5, (1.15, 1.15, 1.15))
key(ring, "scale", mid5 + 6, (1.0, 1.0, 1.0))
key(ring, "scale", mid5 + 70, (1.0, 1.0, 1.0))
key(ring, "scale", mid5 + 71, (0.001, 0.001, 0.001))
key(ring, "location", s5a, (CX + 0.62, -0.15, 2.15))
key(ring, "location", mid5, (CX + 0.62, -0.15, 2.15))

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
    for fc in action_fcurves(cam):
        if fc.data_path in ("location", "rotation_euler"):
            for kp in fc.keyframe_points:
                if kp.co.x == frame:
                    kp.interpolation = interp

# (start, end, loc A, loc B push-in, target)
# S1 hook: 3/4 side view (NOT foot-end) so the lying face reads.
# S2/S3/S4: cutaway side view. S5/6b: front nose. S6a: bed side view. S7: payoff wide.
CAM_SHOTS = [
    (s1a, s1b, (BX + 2.0, 5.5, 5.2), (BX + 1.7, 4.8, 4.9), (BX - 1.5, -1.4, 1.0)),
    (s2a, s2b, (NX, 15.0, 4.0), (NX, 14.0, 4.0), (NX + 0.1, 0.0, 4.0)),
    (s3a, s3b, (NX, 15.0, 4.0), (NX, 14.0, 4.0), (NX + 0.1, 0.0, 4.0)),
    (s4a, s4b, (NX, 15.0, 4.0), (NX, 14.0, 4.0), (NX + 0.1, 0.0, 4.0)),
    (s5a, s5b, (CX, 7.8, 3.0), (CX, 7.0, 3.0), (CX, -0.8, 2.9)),
    # S6a ends at mid6-1, S6b starts at mid6: the two segments MUST NOT share
    # a frame. Round 2 bug (probe f1150/1200/1260): S6a end and S6b start both
    # keyed at 1261 — the second insert overwrote the first, so the camera
    # flew straight from S6a-start (bedroom) to S6b-start (cycle set) across
    # all of shot 6a (f1200: empty blue, cam X=60 mid-flight). Same class as
    # the story f798 1-frame flash: never key two camera states on one frame.
    # S6a: foot-end view (round 3 FAIL: head-end camera sat ~2 units from the
    # bedside table — giant out-of-focus books filled the lower-right frame)
    (s6a, mid6 - 1, (BX + 3.0, 5.0, 4.0), (BX + 2.6, 4.4, 3.7), (BX - 1.5, -0.5, 1.2)),
    (s6b_start, s6b, (CX, 7.8, 3.0), (CX, 7.0, 3.0), (CX, -0.8, 2.9)),
    (s7a, s7b, (BX + 0.8, 7.8, 3.6), (BX + 0.5, 7.0, 3.4), (BX - 1.5, -1.0, 1.5)),
]
for i, (fa, fb, locA, locB, tgt) in enumerate(CAM_SHOTS):
    cam_key(fa, locA, tgt, "LINEAR")
    cam_key(fb, locB, tgt, "CONSTANT")

for obj in (qmark, bang, follow):
    con = obj.constraints.new(type="TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"

sun_light("MainSun", (4, -3, 10), (math.radians(50), 0, math.radians(30)), 2.0)

# ================= RENDER the requested frame range =================
bpy.context.view_layer.update()
for f in range(START, END + 1):
    t_f = time.time()
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    if (f - START) % 10 == 0 or f == END:
        print(f"BLENDER_051_EXPLAINER: frame {f} rendered in {time.time() - t_f:.1f}s")

print(f"BLENDER_051_EXPLAINER: DONE frames {START}-{END} total {time.time() - t0:.1f}s")
