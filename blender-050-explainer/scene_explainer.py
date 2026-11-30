# blender-050-explainer/scene_explainer.py
# 050 PROFESSIONAL EXPLAINER ("Why Does Your Mouth Go Dry When You're
# Nervous?", 57.959s, 1739 frames) in Blender headless.
# 036 formula: TWO alternating worlds — (1) nerd PERFORMS on the school
# auditorium stage at the mic (shots 1, 7) and (2) FULL-SCREEN illustrations
# for each claim (shots 2-5: inside the mouth — gland taps, switch, glued
# tongue, drying wind; shot 6: brain control room — interview vs bear).
# Pop-ups: "?" hook (mouth goes dry), "!" twist (interview vs bear),
# "+ FOLLOW" CTA. Hard cuts, no subs, no music.
# Adapted from blender-051-explainer/scene_explainer.py (proven pattern:
# action_fcurves() version-proof helper, ABSOLUTE mouth scale keys, never
# two camera states on one frame, state keys ON shot boundaries).
# Usage: blender -b --python scene_explainer.py -- --start 1 --end 100
#        --total 1739 --timings timings.json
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
END = int(arg("--end", 1739))
TOTAL = int(arg("--total", 1739))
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
    {"start": 1, "end": 221}, {"start": 222, "end": 452},
    {"start": 453, "end": 730}, {"start": 731, "end": 884},
    {"start": 885, "end": 1076}, {"start": 1077, "end": 1343},
    {"start": 1344, "end": TOTAL},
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

print(f"BLENDER_050_EXPLAINER: Blender {bpy.app.version[0]}.{bpy.app.version[1]}.{bpy.app.version[2]} frames {START}-{END} of {TOTAL}")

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

world = bpy.data.worlds.new("Stage")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.05, 0.05, 0.08, 1.0)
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

# ---- palette: dusty rose curtain + warm amber footlights + deep charcoal ----
M_ROSE = mat("Rose", (0.72, 0.42, 0.48), 0.85)
M_ROSE_DARK = mat("RoseDark", (0.58, 0.32, 0.38), 0.85)
M_CHARCOAL = mat("Charcoal", (0.10, 0.10, 0.12), 0.9)
M_STAGE_FLOOR = mat("StageFloor", (0.22, 0.15, 0.10), 0.8)
M_WHITE = mat("White", (0.98, 0.98, 0.98), 0.55)
M_BLACK = mat("Black", (0.05, 0.05, 0.05), 0.4)
M_YELLOW = mat("Yellow", (1.0, 0.70, 0.08), 0.6, emit=(1.0, 0.60, 0.05), emit_strength=0.35)
M_BLUE = mat("BluePocket", (0.25, 0.65, 0.95), 0.6)
M_GREY = mat("Grey", (0.22, 0.22, 0.25), 0.7)
M_GOLD = mat("Gold", (1.0, 0.75, 0.2), 0.4, emit=(1.0, 0.7, 0.15), emit_strength=1.5)
M_LAMP = mat("Lamp", (1.0, 0.75, 0.35), 0.8, emit=(1.0, 0.7, 0.3), emit_strength=1.5)
M_AIR = mat("Air", (0.95, 0.98, 1.0), 0.9, emit=(0.9, 0.95, 1.0), emit_strength=0.5)
M_PLUG = mat("Plug", (0.15, 0.10, 0.12), 0.6)
# mouth set
M_LIP = mat("Lip", (0.75, 0.25, 0.30), 0.7)
M_MOUTH_DARK = mat("MouthDark", (0.35, 0.08, 0.10), 0.9)
M_TONGUE = mat("Tongue", (0.85, 0.45, 0.50), 0.7)
M_PALATE = mat("Palate", (0.93, 0.60, 0.55), 0.7)
M_CHROME = mat("Chrome", (0.75, 0.78, 0.80), 0.35)
M_STREAM = mat("Stream", (0.25, 0.65, 1.0), 0.4, emit=(0.25, 0.6, 1.0), emit_strength=0.9)
M_GOO = mat("Goo", (0.85, 0.55, 0.10), 0.5, emit=(0.7, 0.4, 0.05), emit_strength=0.5)
M_PUDDLE = mat("Puddle", (0.30, 0.65, 1.0), 0.3, emit=(0.25, 0.55, 1.0), emit_strength=0.6)
M_WIND = mat("Wind", (0.90, 0.95, 1.0), 0.8, emit=(0.85, 0.92, 1.0), emit_strength=0.7)
M_SWITCH = mat("SwitchPanel", (0.25, 0.25, 0.30), 0.6)
M_DOT_BLUE = mat("DotBlue", (0.25, 0.65, 1.0), 0.4, emit=(0.25, 0.6, 1.0), emit_strength=1.2)
M_DOT_AMBER = mat("DotAmber", (0.95, 0.60, 0.10), 0.4, emit=(0.9, 0.55, 0.08), emit_strength=1.2)
# brain control room
M_SLATE = mat("Slate", (0.12, 0.13, 0.20), 0.9)
M_CONSOLE = mat("Console", (0.20, 0.22, 0.30), 0.7)
M_SCREEN = mat("Screen", (0.10, 0.12, 0.18), 0.5)
M_SCREEN_LIT = mat("ScreenLit", (0.60, 0.78, 0.88), 0.7, emit=(0.5, 0.7, 0.85), emit_strength=0.5)
M_BRAIN = mat("Brain", (0.95, 0.55, 0.60), 0.6)
M_BRAIN_DARK = mat("BrainDark", (0.80, 0.35, 0.42), 0.6)
M_BEAR = mat("Bear", (0.45, 0.30, 0.15), 0.8)
M_BEAR_LIGHT = mat("BearLight", (0.65, 0.48, 0.30), 0.8)

# ================= NERD BUILDER (matches character-ref.jpg — VERBATIM from 051) =================
def make_nerd(tag, loc):
    bpy.ops.object.empty_add(location=loc)
    root = bpy.context.active_object
    root.name = f"Nerd{tag}Root"
    legL = capsule(f"Nerd{tag}LegL", (loc[0] - 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legL, root)
    legR = capsule(f"Nerd{tag}LegR", (loc[0] + 0.22, loc[1], 0.45), (0, 0, 0), 0.15, 0.60, M_GREY)
    parent_to(legR, root)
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

# ================= SET 1: SCHOOL AUDITORIUM STAGE (x=0; shots 1, 7) =================
BX = 0.0
box("StageFloor", (BX, 0, -0.1), (7, 5, 0.1), M_STAGE_FLOOR)
box("CurtainBack", (BX, -4.9, 3.25), (6, 0.15, 3.25), M_ROSE)
# curtain folds: vertical strips alternating rose shades
for i, fx in enumerate([-4.4, -3.3, -2.2, -1.1, 0.0, 1.1, 2.2, 3.3, 4.4]):
    box(f"CurtainFold{i}", (BX + fx, -4.7, 3.25), (0.28, 0.18, 3.25),
        M_ROSE if i % 2 == 0 else M_ROSE_DARK)
box("Valance", (BX, -4.7, 6.0), (6, 0.2, 0.6), M_ROSE_DARK)
# deep charcoal wings at the sides
box("WingL", (BX - 6.5, -1.0, 3.25), (0.2, 3.0, 3.25), M_CHARCOAL)
box("WingR", (BX + 6.5, -1.0, 3.25), (0.2, 3.0, 3.25), M_CHARCOAL)
# warm amber footlights along the front edge of the stage
for i, fx in enumerate([-2.0, -1.0, 0.0, 1.0, 2.0]):
    sphere(f"FootLight{i}", (BX + fx, 2.6, 0.15), (0.12, 0.12, 0.12), M_LAMP, seg=10)
point_light("FootLightGlow", (BX, 2.0, 1.5), 150, color=(1.0, 0.72, 0.35))
point_light("StageFill", (BX, 3.0, 4.5), 200, color=(1.0, 0.85, 0.6))
# microphone on a stand, in front of the nerd's mouth (mouth ~ (0, 0.56, 2.42))
cylinder("MicStand", (BX + 0.55, 0.62, 1.1), (0, 0, 0), 0.05, 2.2, M_GREY)
mic_head = sphere("MicHead", (BX + 0.55, 0.62, 2.32), (0.18, 0.18, 0.18), M_BLACK, seg=16)
mic_ring = torus("MicRing", (BX + 0.55, 0.62, 2.32), M_GREY, major=0.20, minor=0.03)
mic_ring.rotation_euler = (math.radians(90), 0, 0)

# S7 payoff prop: a "mouth window" projection screen on the curtain behind
# the nerd — three mini taps pouring watery blue again. Hidden in S1 (the
# screen is OFF), on in S7. All parts parented to one empty; scale keys
# hide/show the whole group.
bpy.ops.object.empty_add(location=(BX + 0.3, -4.7, 3.5))
window_root = bpy.context.active_object
window_root.name = "WindowRoot"
def window_part(obj):
    parent_to(obj, window_root)
    return obj
# ROUND 5 FIX (retest f1556): the window read as a small red halo ring
# floating above the nerd's head — frame invisible on the dark curtain,
# taps invisible. Rebuilt ~1.7x bigger, lower (z 3.2), lighter frame
# (M_ROSE), taps moved inside the frame, so it reads as a screen.
window_part(box("WindowFrame", (BX + 0.3, -4.65, 3.2), (1.7, 0.08, 1.2), M_ROSE))
window_part(cylinder("WindowMouth", (BX + 0.3, -4.58, 3.2), (math.radians(90), 0, 0), 0.8, 0.06, M_MOUTH_DARK))
_wlips = window_part(torus("WindowLips", (BX + 0.3, -4.55, 3.2), M_LIP, major=0.9, minor=0.2))
_wlips.rotation_euler = (math.radians(90), 0, 0)
_wlips.scale = (1.3, 0.85, 1.0)
window_part(sphere("WindowTongue", (BX + 0.3, -4.5, 2.95), (0.45, 0.3, 0.18), M_TONGUE, seg=16))
for _i, _tx in enumerate([-0.35, 0.3, 0.95]):
    window_part(cylinder(f"WindowTap{_i}", (_tx, -4.5, 3.7), (0, 0, 0), 0.05, 0.2, M_CHROME))
    window_part(cylinder(f"WindowStream{_i}", (_tx, -4.5, 3.4), (0, 0, 0), 0.045, 0.35, M_STREAM))
window_part(cylinder("WindowPuddle", (BX + 0.3, -4.5, 2.75), (math.radians(90), 0, 0), 0.3, 0.05, M_PUDDLE))

# ================= SET 2: INSIDE THE MOUTH (x=40; shots 2, 3, 4, 5) =================
# The mouth itself, GIANT, fills the frame — a FRONT view into an open
# mouth: a flesh face panel behind, lip ring framing a dark interior back
# wall, palate arch on top, upper teeth, big tongue mound below.
# Three chrome taps mounted ON the back wall pour into a puddle at the
# mouth floor. A wall switch (top right) flips watery -> thick.
# ROUND 1 FAIL (f337): the cavity was a solid sphere whose front surface
# HID the taps (only thin stream lines showed), the lip ring read as a
# flat donut floating on dark void, the tongue was a pink box. Fix: no
# cavity sphere — flat dark back wall, taps mounted on it with spouts
# jutting forward, flesh face panel + nose bump around the mouth so it
# reads as a FACE, tongue = ellipsoid mound, lips bigger.
# Camera looks -Y, so screen-right = -X.
NX = 40.0
box("MouthBack", (NX, -2.5, 3.3), (7.5, 0.15, 7.0), M_MOUTH_DARK)
# face panel: the face the mouth sits in (flesh, behind the lip ring)
rbox("FacePanel", (NX, -1.8, 3.3), (8.0, 0.3, 9.0), M_PALATE, bevel=0.3)
# nose bump above the mouth + two nostril dots — sells "this is a face"
_nose = sphere("NoseBump", (NX, -1.2, 5.95), (0.5, 0.4, 0.7), M_PALATE, seg=20)
for p in _nose.data.polygons:
    p.use_smooth = True
for _sx in (-1, 1):
    sphere(f"NostrilDot{'L' if _sx < 0 else 'R'}", (NX + _sx * 0.18, -0.75, 5.55),
           (0.07, 0.07, 0.07), M_BLACK, seg=8)
# dark interior back wall: the inside of the mouth, behind everything
box("MouthWall", (NX, -1.2, 3.2), (2.9, 0.15, 2.3), M_MOUTH_DARK)
# lip ring: torus rotated into the XZ plane (facing +Y/camera), wide oval
lips = torus("Lips", (NX, 0, 3.2), M_LIP, major=2.2, minor=0.55)
lips.rotation_euler = (math.radians(90), 0, 0)
lips.scale = (1.3, 0.85, 1.0)
# palate: roof of the mouth, flattened sphere at the top inside
palate = sphere("Palate", (NX, -0.6, 4.6), (2.0, 0.9, 0.5), M_PALATE, seg=24)
for p in palate.data.polygons:
    p.use_smooth = True
# upper teeth: white strip under the palate at the front edge
rbox("Teeth", (NX, 0.1, 4.15), (2.9, 0.3, 0.5), M_WHITE, bevel=0.06)
# tongue: big pink ellipsoid mound resting at the bottom (rises + sticks
# to the roof in S4)
tongue = sphere("Tongue", (NX, -0.5, 2.05), (1.4, 0.8, 0.5), M_TONGUE, seg=24)
for p in tongue.data.polygons:
    p.use_smooth = True
# puddle of saliva pooled at the mouth floor, in front of the tongue base
puddle = cylinder("Puddle", (NX, 0.35, 1.7), (0, 0, 0), 1.3, 0.14, M_PUDDLE)

def make_tap(tag, tx, tz, stream_len):
    """Chrome faucet mounted ON the interior back wall (y -1.2): pipe on the
    wall, spout jutting forward (+Y) to y 0.0, stream falling at y 0.1 from
    the spout tip down toward the puddle. All parts in FRONT of the wall
    and INSIDE the lip opening, so the camera sees the whole tap."""
    pipe = cylinder(f"Tap{tag}Pipe", (tx, -0.6, tz + 0.25), (0, 0, 0), 0.12, 0.5, M_CHROME)
    spout = cylinder(f"Tap{tag}Spout", (tx, -0.15, tz), (math.radians(90), 0, 0), 0.10, 0.9, M_CHROME)
    handle = box(f"Tap{tag}Handle", (tx, -0.6, tz + 0.55), (0.22, 0.06, 0.06), M_CHROME)
    stream = cylinder(f"Tap{tag}Stream", (tx, 0.1, tz - stream_len / 2),
                      (0, 0, 0), 0.12, stream_len, M_STREAM)
    goo = cylinder(f"Tap{tag}Goo", (tx, 0.1, tz - 0.25), (0, 0, 0), 0.20, 0.6, M_GOO)
    drip = sphere(f"Tap{tag}Drip", (tx, 0.1, tz - 0.55), (0.20, 0.20, 0.20), M_GOO, seg=12)
    # NOTE: drip is a SPHERE (base radius 1.0) — its "on" scale MUST be the
    # absolute (0.20,0.20,0.20), never (1,1,1): (1,1,1) = a 2.0-unit amber
    # balloon (round 2 S3 FAIL, found by probe: TapADrip dim 2.00).
    return {"stream": stream, "goo": goo, "drip": drip,
            "pipe": pipe, "spout": spout, "handle": handle}

# parotid (upper left, near the cheek/ear) / submandibular (upper right,
# under the jaw) / sublingual (low center, under the tongue)
tapA = make_tap("A", NX - 1.55, 3.5, 1.7)
tapB = make_tap("B", NX + 1.55, 3.5, 1.7)
tapC = make_tap("C", NX, 3.05, 1.3)
# thick goo blobs that land on the tongue once the flow is cut (S3 late + S4)
goo_blobs = []
for i, gx in enumerate([-0.8, 0.1, 0.9]):
    goo_blobs.append(sphere(f"GooBlob{i}", (NX + gx, 0.35, 2.42), (0.22, 0.22, 0.14), M_GOO, seg=12))
# ROUND 5 FIX: sticky strands between tongue and palate REMOVED — in the
# f807 still they hung below the tongue as 4 uniform yellow sticks in the
# dark void and confused the "tongue glued" read instead of selling it.
# The tongue rising to press the teeth/palate carries the read alone.
# fight-or-flight switch: wall panel top-right + lever that flips at "nervous"
box("SwitchPanel", (NX + 2.6, -0.7, 5.6), (0.5, 0.1, 0.65), M_SWITCH)
sphere("SwitchDotBlue", (NX + 2.35, -0.58, 5.85), (0.09, 0.09, 0.09), M_DOT_BLUE, seg=10)
sphere("SwitchDotAmber", (NX + 2.85, -0.58, 5.85), (0.09, 0.09, 0.09), M_DOT_AMBER, seg=10)
lever = box("SwitchLever", (NX + 2.6, -0.55, 5.45), (0.09, 0.06, 0.5), M_CHROME)
# wind gusts for S5: tapered cones (apex trails behind) that blow across
# the mouth, drying the puddle — STAGGERED phases so they never stack into
# a ladder (round 2 FAIL: 5 identical bars at the same x read as a vent)
winds = []
for i, wz in enumerate([2.0, 2.6, 3.2, 3.8, 4.4]):
    # ROUND 5 FIX: cones were 1.8 long travelling +-2.8 — in f980 one poked
    # past the lip ring and read as a white shard. Shorter + inside the ring.
    w = cone(f"Wind{i}", (NX + 2.2, 0.5, wz), (0, math.radians(90), 0), 0.13, 1.1, M_WIND)
    winds.append(w)
point_light("MouthLight1", (NX, 4.5, 5.0), 300, color=(1.0, 0.85, 0.8))
point_light("MouthLight2", (NX, 4.0, 2.0), 150, color=(1.0, 0.6, 0.55))

# ================= SET 3: BRAIN CONTROL ROOM (x=120; shot 6) =================
# Dark room, console desk with a pink brain on it, TWO screens on the back
# wall: LEFT = job interview (desk + 2 mini figures), RIGHT = a BEAR.
# The brain can not tell one from the other — "!" pops at "bear".
CX = 120.0
box("BrainFloor", (CX, 0, -0.1), (8, 6, 0.1), M_SLATE)
box("BrainBack", (CX, -2.5, 3.0), (8, 0.15, 6.0), M_SLATE)
# console desk + brain
box("ConsoleDesk", (CX, -0.6, 1.0), (2.5, 0.7, 0.25), M_CONSOLE)
box("ConsoleFront", (CX, 0.1, 0.55), (2.5, 0.1, 0.55), M_CONSOLE)
# TWO LOBES (left/right hemispheres, overlapping) + center groove + small
# wrinkle arcs half-embedded in the lobe surfaces. Round 3 FAIL: full
# tori rings around one sphere read as SATURN, not a brain — full rings
# are banned; only small arcs sunk into the surface read as folds.
brainL = sphere("BrainL", (CX - 0.38, -0.4, 2.3), (0.58, 0.72, 0.58), M_BRAIN, seg=24)
brainR = sphere("BrainR", (CX + 0.38, -0.4, 2.3), (0.58, 0.72, 0.58), M_BRAIN, seg=24)
for _b in (brainL, brainR):
    for p in _b.data.polygons:
        p.use_smooth = True
box("BrainGroove", (CX, -0.4, 2.85), (0.05, 0.35, 0.08), M_BRAIN_DARK)
for i, (fx, fy, fz, rx, ry, rz) in enumerate([
        (-0.70, 0.10, 2.60, 0.3, 0.2, 0.5), (-0.20, 0.35, 2.75, 0.1, 0.5, -0.3),
        (0.45, 0.30, 2.70, 0.4, -0.2, 0.4), (0.70, -0.10, 2.50, 0.2, 0.4, 0.8),
        (0.00, -0.45, 2.55, 0.6, 0.1, 0.2), (-0.50, -0.35, 2.40, 0.2, 0.6, -0.5)]):
    _f = torus(f"BrainFold{i}", (CX + fx, -0.4 + fy, fz), M_BRAIN_DARK, major=0.32, minor=0.08)
    _f.rotation_euler = (rx, ry, rz)
cylinder("BrainStem", (CX, -0.4, 1.55), (0, 0, 0), 0.18, 0.6, M_BRAIN_DARK)
for i, lx in enumerate([-0.9, 0.0, 0.9]):
    sphere(f"ConsoleLight{i}", (CX + lx, 0.18, 1.18), (0.07, 0.07, 0.07), M_DOT_AMBER, seg=8)
# LEFT screen: job interview
box("ScreenFrameL", (CX - 1.7, -2.3, 3.6), (1.15, 0.08, 0.95), M_SCREEN)
box("ScreenL", (CX - 1.7, -2.22, 3.6), (1.05, 0.06, 0.85), M_SCREEN_LIT)
box("InterviewDesk", (CX - 1.7, -1.9, 3.15), (0.7, 0.15, 0.18), M_CONSOLE)
sphere("InterviewerHead", (CX - 2.1, -1.9, 3.75), (0.22, 0.22, 0.22), M_WHITE, seg=16)
box("InterviewerBody", (CX - 2.1, -1.95, 3.3), (0.25, 0.15, 0.25), M_GREY)
sphere("CandidateHead", (CX - 1.25, -1.9, 3.85), (0.22, 0.22, 0.22), M_WHITE, seg=16)
box("CandidateBody", (CX - 1.25, -1.95, 3.4), (0.25, 0.15, 0.25), M_YELLOW)
# RIGHT screen: a BEAR (big brown body, round ears, snout + dark nose, 4 legs)
box("ScreenFrameR", (CX + 1.7, -2.3, 3.6), (1.15, 0.08, 0.95), M_SCREEN)
box("ScreenR", (CX + 1.7, -2.22, 3.6), (1.05, 0.06, 0.85), M_SCREEN_LIT)
bear_body = sphere("BearBody", (CX + 1.7, -1.7, 2.9), (0.85, 0.6, 0.7), M_BEAR, seg=24)
for p in bear_body.data.polygons:
    p.use_smooth = True
bear_head = sphere("BearHead", (CX + 1.7, -1.6, 3.7), (0.5, 0.5, 0.5), M_BEAR, seg=24)
for p in bear_head.data.polygons:
    p.use_smooth = True
for _sx in (-1, 1):
    sphere(f"BearEar{'L' if _sx < 0 else 'R'}", (CX + 1.7 + _sx * 0.32, -1.6, 4.05),
           (0.18, 0.18, 0.18), M_BEAR, seg=12)
sphere("BearSnout", (CX + 1.7, -1.15, 3.55), (0.22, 0.22, 0.22), M_BEAR_LIGHT, seg=12)
sphere("BearNose", (CX + 1.7, -0.95, 3.6), (0.09, 0.09, 0.09), M_BLACK, seg=10)
for _sx in (-1, 1):
    for _sz in (-1, 1):
        sphere(f"BearEye{'L' if _sx < 0 else 'R'}{_sz}",
               (CX + 1.7 + _sx * 0.2, -1.12, 3.8 + _sz * 0.08),
               (0.06, 0.06, 0.06), M_BLACK, seg=8)
for _sx in (-1, 1):
    for _sy in (-1, 1):
        cylinder(f"BearLeg{_sx}{_sy}", (CX + 1.7 + _sx * 0.45, -1.7 + _sy * 0.25, 2.2),
                 (0, 0, 0), 0.12, 0.7, M_BEAR)
cylinder("BrainRug", (CX, 0.8, 0.04), (0, 0, 0), 2.6, 0.08, M_ROSE_DARK)
cylinder("LampCord", (CX, -0.4, 5.2), (0, 0, 0), 0.03, 1.5, M_BLACK)
cone("LampShade", (CX, -0.4, 4.4), (0, 0, 0), 0.4, 0.45, M_LAMP)
point_light("BrainLight", (CX, 3, 5.0), 250, color=(0.8, 0.85, 1.0))
point_light("ConsoleLight", (CX, 2, 2.5), 120, color=(1.0, 0.8, 0.5))

# ================= NERDS (acting shots only) =================
nerd1 = make_nerd("1", (BX, 0, 0))   # shot 1: on stage at the mic, mouth goes dry
nerd7 = make_nerd("7", (BX, 0, 0))   # shot 7: on stage, calmed down, presenting CTA

def park(nerd, frame):
    key(nerd["root"], "location", frame, (BX - 1.5, 5.5, -1.0))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (0.001, 0.001, 0.001))

def place_standing(nerd, frame):
    key(nerd["root"], "location", frame, (BX, 0, 0))
    key(nerd["root"], "rotation_euler", frame, (0, 0, 0))
    key(nerd["root"], "scale", frame, (1, 1, 1))

s1a, s1b = shot_frames(0)
s2a, s2b = shot_frames(1)
s3a, s3b = shot_frames(2)
s4a, s4b = shot_frames(3)
s5a, s5b = shot_frames(4)
s6a, s6b = shot_frames(5)
s7a, s7b = shot_frames(6)

# nerd1: visible only in shot 1
place_standing(nerd1, s1a)
place_standing(nerd1, s1b)
park(nerd1, s1b + 1)
# NOTE: NO park(nerd1, 1) — nerd1's shot STARTS at frame 1, so a park key
# at frame 1 would OVERWRITE the standing key and he would interpolate
# from parked (tiny, below the stage) to standing across all of shot 1
# (caught by the S1 camera pair f96/f126: empty stage, nerd rising in).
# nerd7: visible only in shot 7
place_standing(nerd7, s7a)
place_standing(nerd7, s7b)
park(nerd7, s7b + 1)
park(nerd7, 1)
park(nerd7, s7a - 1)

# ---- acting keyframes ----
# shot 1: head bows slightly as he steps to the mic, lifts as he starts to
# speak; at "dry" the mouth has gone dry (lip-sync keeps moving, "?" pops).
speak_f = word_frame("speak", s1a + 60)
key(nerd1["head"], "rotation_euler", s1a, (math.radians(-12), 0, 0))
key(nerd1["head"], "rotation_euler", speak_f, (math.radians(8), 0, 0))
key(nerd1["head"], "rotation_euler", s1b, (math.radians(8), 0, 0))
# shot 7: relieved — head back, arms out in a shrug, stays standing to the end
# (051 round 2 FAIL: flop-back left the CTA frame showing a lying nerd with
# no "+ FOLLOW" visible yet — no lying down here at all)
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
    p = sphere(f"BreathPuff{i}", (BX, 1.4, 2.4), (0.08, 0.08, 0.08), M_AIR, seg=12)
    key(p, "scale", s7a, (0.001, 0.001, 0.001))
    bf = s7b - 55 + i * 12
    key(p, "scale", bf - 1, (0.001, 0.001, 0.001))
    key(p, "location", bf, (BX, 1.4, 2.4))
    key(p, "scale", bf, (0.08, 0.08, 0.08))
    key(p, "location", bf + 25, (BX, 2.4, 2.7))
    key(p, "scale", bf + 25, (0.02, 0.02, 0.02))
    breath_puffs.append(p)

# ---- mouth state changes (all keys land ON shot boundaries / word frames) ----
# S2: all three taps pour watery blue. S3: switch flips at "nervous", the
# flow is CUT at "cuts" — streams off, thick amber goo drips instead.
# S4: tongue rises + GLUES to the roof, sticky strands appear, goo blobs
# sit on the tongue. S5: wind gusts blow across the puddle, puddle shrinks.
nervous_f = word_frame("nervous", s3a + 90)
cuts_f = word_frame("cuts", s3a + 160)
# switch lever: up (watery) before "nervous", flipped down after
key(lever, "rotation_euler", s2a, (0, math.radians(-35), 0))
key(lever, "rotation_euler", nervous_f - 1, (0, math.radians(-35), 0))
key(lever, "rotation_euler", nervous_f + 8, (0, math.radians(35), 0))
key(lever, "rotation_euler", s6b, (0, math.radians(35), 0))
# streams: on through S2 + S3 until "cuts"; goo: off until "cuts", on to S3 end
for tap in (tapA, tapB, tapC):
    key(tap["stream"], "scale", s2a, (1, 1, 1))
    key(tap["stream"], "scale", cuts_f - 1, (1, 1, 1))
    key(tap["stream"], "scale", cuts_f, (0.001, 0.001, 0.001))
    key(tap["stream"], "scale", s6b, (0.001, 0.001, 0.001))
    key(tap["goo"], "scale", s2a, (0.001, 0.001, 0.001))
    key(tap["goo"], "scale", cuts_f - 1, (0.001, 0.001, 0.001))
    key(tap["goo"], "scale", cuts_f, (1, 1, 1))
    key(tap["goo"], "scale", s3b, (1, 1, 1))
    key(tap["goo"], "scale", s4a, (0.001, 0.001, 0.001))
    key(tap["drip"], "scale", s2a, (0.001, 0.001, 0.001))
    key(tap["drip"], "scale", cuts_f - 1, (0.001, 0.001, 0.001))
    key(tap["drip"], "scale", cuts_f, (0.20, 0.20, 0.20))
    key(tap["drip"], "scale", s3b, (0.20, 0.20, 0.20))
    key(tap["drip"], "scale", s4a, (0.001, 0.001, 0.001))
# tap hardware (pipe/spout/handle): visible S2/S3 only — hidden in S4/S5
# (round 2: tap C pipe + spout end peeked below the raised tongue in S4)
_HIDE = (0.001, 0.001, 0.001)
_ON = {"pipe": (1, 1, 1), "spout": (1, 1, 1),
       "handle": (0.22, 0.06, 0.06)}  # handle is a box(): ABSOLUTE scale
for tap in (tapA, tapB, tapC):
    for part in ("pipe", "spout", "handle"):
        key(tap[part], "scale", s2a, _ON[part])
        key(tap[part], "scale", s3b, _ON[part])
        key(tap[part], "scale", s4a, _HIDE)
        key(tap[part], "scale", s5b, _HIDE)
# goo blobs on the tongue: appear at "cuts", stay through S4, gone in S5
for _i, b in enumerate(goo_blobs):
    _gx = [-0.8, 0.1, 0.9][_i]
    key(b, "scale", s2a, (0.001, 0.001, 0.001))
    key(b, "scale", cuts_f - 1, (0.001, 0.001, 0.001))
    key(b, "scale", cuts_f, (0.22, 0.22, 0.14))
    key(b, "location", cuts_f, (NX + _gx, 0.35, 2.42))
    key(b, "location", s3b, (NX + _gx, 0.35, 2.42))
    # tongue rises in S4 — blobs ride up with it (on its front face)
    key(b, "location", s4a, (NX + _gx, 0.35, 3.90))
    key(b, "location", s4b, (NX + _gx, 0.35, 3.90))
    key(b, "scale", s4b, (0.22, 0.22, 0.14))
    key(b, "scale", s5a, (0.001, 0.001, 0.001))
# tongue: resting at the bottom in S2/S3, GLUED to the roof in S4, back down S5
key(tongue, "location", s2a, (NX, -0.5, 2.05))
key(tongue, "location", s3b, (NX, -0.5, 2.05))
key(tongue, "location", s4a, (NX, -0.5, 3.85))
key(tongue, "location", s4b, (NX, -0.5, 3.85))
key(tongue, "location", s5a, (NX, -0.5, 2.05))
key(tongue, "location", s5b, (NX, -0.5, 2.05))
# puddle: full in S2/S3, a little lower in S4, visibly SHRINKING across S5
key(puddle, "scale", s2a, (1, 1, 1))
key(puddle, "scale", s4a, (0.85, 0.85, 1))
key(puddle, "scale", s5a, (0.7, 0.7, 1))
key(puddle, "scale", s5b, (0.18, 0.18, 1))
# wind gusts: visible ONLY in S5, each crossing on its own staggered window
for i, w in enumerate(winds):
    _wf0 = s5a + i * 25
    _wf1 = min(_wf0 + 70, s5b)
    key(w, "scale", _wf0 - 1, (0.001, 0.001, 0.001))
    key(w, "scale", _wf0, (1, 1, 1))
    key(w, "location", _wf0, (NX + 2.2, 0.5, w.location.z))
    key(w, "location", _wf1, (NX - 2.2, 0.5, w.location.z))
    key(w, "scale", _wf1, (1, 1, 1))
    key(w, "scale", _wf1 + 1, (0.001, 0.001, 0.001))
# mouth window screen: OFF in S1 (scale 0.001), ON in S7 (taps flowing again)
key(window_root, "scale", s1a, (0.001, 0.001, 0.001))
key(window_root, "scale", s7a - 1, (0.001, 0.001, 0.001))
key(window_root, "scale", s7a, (1, 1, 1))
key(window_root, "scale", s7b, (1, 1, 1))

# ---- lip-sync on the acting nerds ----
lip_sync(nerd1, s1a, s1b)
lip_sync(nerd7, s7a, s7b - 30)
mb7 = nerd7["mouth_base"]
key(nerd7["mouth"], "scale", relief_f, (mb7[0] * 2.4, mb7[1] * 2.4, mb7[2] * 2.4))
key(nerd7["mouth"], "scale", s7b - 5, (mb7[0] * 2.4, mb7[1] * 2.4, mb7[2] * 2.4))
key(nerd7["mouth"], "scale", s7b, mb7)

# ================= POP-UPS ("?" hook, "!" twist, "+ FOLLOW" CTA) =================
dry_f = word_frame("dry", s1a + 140)
qmark = text_popup("QMark", "?", (BX - 0.9, 0.5, 3.9), M_GOLD, size=1.4)
bear_f = word_frame("tell", s6a + 200)  # "tell an interview from a bear": twist lands here, 50+ frames of "!"
bang = text_popup("Bang", "!", (CX + 1.7, -1.0, 5.0), M_GOLD, size=1.8)
follow_f = word_frame("watch", s7b - 100)
# 051 lesson: "+ FOLLOW" must FIT the frame — size 0.35, lowered z.
follow = text_popup("Follow", "+ FOLLOW", (BX - 0.2, 0.8, 4.3), M_GOLD, size=0.35)

def pop_scale(obj, f_in, f_out, peak=1.0):
    key(obj, "scale", f_in - 1, (0.001, 0.001, 0.001))
    key(obj, "scale", f_in, (peak * 1.25, peak * 1.25, peak * 1.25))
    key(obj, "scale", f_in + 6, (peak, peak, peak))
    key(obj, "scale", f_out - 1, (peak, peak, peak))
    key(obj, "scale", f_out, (0.001, 0.001, 0.001))

pop_scale(qmark, dry_f, s1b)
pop_scale(bang, bear_f, s6b)
pop_scale(follow, follow_f, s7b)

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
# S1/S7: stage, nerd at the mic. S2/S3/S5: mouth front (distance ~16 so the
# whole mouth + switch fit). S4: closer on tongue/roof. S6: brain room
# (distance ~17.5 so BOTH screens fit). No shot shares a camera frame with
# another — the 051 S6a/S6b collision class must not recur (7 shots, no split).
# 30 Nov 09:26 WIB rule (Shanty): camera must move 90% of the video AND
# the move must be VISIBLE — the old ~1%/s push-in was invisible in
# 1s-apart frame pairs (3-4% pixel diff). New: ~2.5-3x faster push-in +
# lateral drift per shot (end framing unchanged, start pulled back).
# Re-probed in pairs.sh; 1s-pair diffs must be clearly visible.
CAM_SHOTS = [
    (s1a, s1b, (BX + 1.8, 8.4, 3.6), (BX + 1.0, 6.6, 3.2), (BX, 0, 2.0)),
    (s2a, s2b, (NX + 1.2, 16.6, 3.6), (NX, 14.2, 3.4), (NX, 0, 3.2)),
    (s3a, s3b, (NX + 2.0, 16.6, 4.0), (NX + 0.7, 14.2, 3.6), (NX + 0.4, 0, 3.4)),
    (s4a, s4b, (NX + 0.8, 9.7, 4.0), (NX, 7.9, 3.6), (NX, 0, 3.5)),
    (s5a, s5b, (NX - 2.2, 17.1, 3.4), (NX - 0.8, 14.6, 3.2), (NX, 0, 2.6)),
    (s6a, s6b, (CX + 0.9, 15.6, 3.6), (CX, 13.2, 3.3), (CX, -1.0, 2.7)),
    (s7a, s7b, (BX - 2.3, 9.4, 3.9), (BX - 0.9, 7.0, 3.4), (BX, 0, 2.0)),
]
for i, (fa, fb, locA, locB, tgt) in enumerate(CAM_SHOTS):
    cam_key(fa, locA, tgt, "LINEAR")
    cam_key(fb, locB, tgt, "CONSTANT")

for obj in (qmark, bang, follow):
    con = obj.constraints.new(type="TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"

# spotlight over the stage, aimed at the nerd
bpy.ops.object.light_add(type="SPOT", location=(BX, 2.5, 7.5))
spot = bpy.context.active_object
spot.name = "Spotlight"
spot.data.energy = 650
spot.data.color = (1.0, 0.9, 0.7)
spot.data.spot_size = math.radians(50)
spot.rotation_euler = aim_cam((BX, 2.5, 7.5), (BX, 0, 1.5))
sun_light("MainSun", (4, -3, 10), (math.radians(50), 0, math.radians(30)), 2.0)

# ================= RENDER the requested frame range =================
bpy.context.view_layer.update()
for f in range(START, END + 1):
    t_f = time.time()
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    if (f - START) % 10 == 0 or f == END:
        print(f"BLENDER_050_EXPLAINER: frame {f} rendered in {time.time() - t_f:.1f}s")

print(f"BLENDER_050_EXPLAINER: DONE frames {START}-{END} total {time.time() - t0:.1f}s")
