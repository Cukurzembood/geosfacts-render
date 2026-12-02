# scene_long010.py — long-010 "Why Do We Lie?" Blender explainer, 1920x1080.
# 036 formula, same as 050/051 explainer: nerd PERFORMS on stage alternating
# with FULL-SCREEN illustrations of exactly what the VO says that second.
# Pop-ups "?" hook / "!" twists / "+ FOLLOW" CTA. Hard cuts, no subtitles,
# no music. SFX mixed in post (not in Blender).
# Structure: this file sets up render + camera + ctx, then calls build(ctx)
# on the three chapter modules (sets_ch01_05 / sets_ch06_10 / sets_ch11_15).
# Each module builds ONLY its chapters' sets (x-band per chapter:
# chapter N at X0=(N-1)*100; stage at X0, illustration at X0+40 / X0+80),
# places its nerds, keys its camera moves + lip-sync + pop-ups, and exports
# SHOTS = [(start, end, label), ...]. Missing modules are skipped with a
# warning, so a chapter subagent can test its own range alone.
# All state-change keys land ON the camera-cut frame (051 lessons: never key
# two camera states on one frame; never pop 1 frame early).
# Usage: blender -b --python scene_long010.py -- --start 1 --end 100
#        --total 17604 --timings timings.json --res 1920x1080
import bpy
import importlib
import json
import math
import os
import sys
import time
from types import SimpleNamespace

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default


START = int(arg("--start", 1))
END = int(arg("--end", 17604))
TOTAL = int(arg("--total", 17604))
TIMINGS = arg("--timings", "timings.json")
RES = arg("--res", "1920x1080")
RESW, RESH = (int(v) for v in RES.lower().split("x"))

BASE = os.path.dirname(os.path.abspath(__file__))
if BASE not in sys.path:
    sys.path.insert(0, BASE)
OUT = os.path.join(BASE, "out")
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

timings = {"chapters": [], "words": []}
if os.path.exists(TIMINGS):
    timings = json.load(open(TIMINGS))
elif os.path.exists(os.path.join(BASE, TIMINGS)):
    timings = json.load(open(os.path.join(BASE, TIMINGS)))
WORDS = timings.get("words", [])
CHAPTERS = {c["n"]: c for c in timings.get("chapters", [])}
if CHAPTERS:
    TOTAL = timings.get("total_frames", TOTAL)

print(f"BLENDER_LONG010: Blender {bpy.app.version[0]}.{bpy.app.version[1]}.{bpy.app.version[2]} "
      f"frames {START}-{END} of {TOTAL} res {RESW}x{RESH}")

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

import common as C
C.setup_render(scene, RESW, RESH, TOTAL)
C.world_setup(scene)

bpy.ops.object.camera_add(location=(0, 7.5, 3.2))
cam = bpy.context.active_object
cam.name = "Camera"
scene.camera = cam
cam.data.lens = 40

ctx = SimpleNamespace(
    cam=cam, words=WORDS, total=TOTAL, chapters=CHAPTERS, scene=scene,
    sec_to_frame=lambda s: C.sec_to_frame(s, TOTAL),
    word_frame=lambda w, d: C.word_frame(w, d, WORDS, TOTAL),
    cam_key=lambda f, loc, tgt, interp="LINEAR": C.cam_key(cam, f, loc, tgt, interp),
    park=lambda nerd, f, x: C.park(nerd, f, x),
    lip=lambda nerd, a, b: C.lip_sync(nerd, a, b, WORDS, TOTAL),
    pop=lambda obj, a, b, peak=1.0: C.pop_scale(obj, a, b, peak),
    standing=lambda nerd, f, x, y, z=0.0: C.place_standing(nerd, f, x, y, z),
    lying=lambda nerd, f, x, y, z=0.95: C.place_lying(nerd, f, x, y, z),
    sitting=lambda nerd, f, x, y, z=0.75: C.place_sitting(nerd, f, x, y, z),
)

ALL_SHOTS = []
for modname in ("sets_ch01_05", "sets_ch06_10", "sets_ch11_15"):
    try:
        mod = importlib.import_module(modname)
        mod.build(ctx)
        n = len(getattr(mod, "SHOTS", []))
        ALL_SHOTS.extend(getattr(mod, "SHOTS", []))
        print(f"BLENDER_LONG010: built {modname} ({n} shots)")
    except ModuleNotFoundError:
        print(f"BLENDER_LONG010: module {modname} not present, skipping")

C.sun_light("MainSun", (4, -3, 10), (math.radians(50), 0, math.radians(30)), 2.0)

# ================= RENDER the requested frame range =================
bpy.context.view_layer.update()
for f in range(START, END + 1):
    t_f = time.time()
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    if (f - START) % 10 == 0 or f == END:
        print(f"BLENDER_LONG010: frame {f} rendered in {time.time() - t_f:.1f}s")

print(f"BLENDER_LONG010: DONE frames {START}-{END} total {time.time() - t0:.1f}s")
