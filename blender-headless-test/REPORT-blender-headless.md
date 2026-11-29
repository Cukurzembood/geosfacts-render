# REPORT — Blender headless on GitHub Actions (no Claude)

**Verdict: WORKS WITH CAVEATS.** Blender renders a real low-poly 3D scene
headless on a free GitHub runner, driven purely by a Python script (bpy),
zero Claude involvement. The 3 still frames prove the pipeline. A full 60 s
video is NOT proven yet — only stills — and the speed is the real problem.

## What was built
- Folder: `blender-headless-test/` — `scene_test.py` (bpy scene: nerd
  stickman — round white head, dot eyes, round glasses, mustard sweater,
  stick limbs, books — standing on an orange street, 3 pastel low-poly
  buildings behind, 5 brown "bakwan" spheres keyframed falling over 60
  frames), 9:16, 1080x1920, sun + area fill, Eevee.
- Workflow: `.github/workflows/blender-headless-test.yml` — ubuntu-latest,
  `apt install blender libegl1 libgl1 libgl1-mesa-dri xvfb`,
  `xvfb-run -a blender -b --python scene_test.py`, uploads frames + log.

## Run history (5 runs, repo Cukurzembood/geosfacts-render)
| Run | Result | Cause |
|---|---|---|
| 46235954872 | FAIL, no frames | `BLENDER_EEVEE_NEXT` doesn't exist in Blender 5.0 (renamed back to `BLENDER_EEVEE`) |
| 46236041954 | FAIL, no frames | `Action.fcurves` removed in Blender 5.0 API |
| 46236157816 | FAIL, exit 134 (SIGABRT) | `Couldn't open libEGL.so.1` — apt's blender lacks EGL; Eevee can't init headless |
| 46236243481 | SUCCESS but useless | Camera faced +Y (rotation_euler sign) — rendered empty sky + ground only |
| 46236624569 | **SUCCESS, real scene** | Camera aimed with `to_track_quat`; libEGL/Mesa/xvfb installed |

Apt installs **Blender 5.0.1**. Install is fast (whole 3-frame run: 4m36s
including checkout + install + render).

## Own-eyes verification (run 5 frames)
- Frame 1: nerd fully visible (head, glasses, sweater, stick limbs, books),
  buildings behind, orange ground, purple-grey sky, soft shadow under the
  nerd. 9:16, 1080x1920, real Eevee shading — visibly richer than the
  Three.js kit's flat look.
- Frame 60: bakwan have fallen (one at top-left edge, one big at right,
  one behind the nerd's shoulder) — the keyframed fall works.
- Defects (my test scene, NOT Blender limits): camera too close — nerd
  fills the frame, sky/buildings cropped to flat slabs; glasses torus reads
  as black "C" eyebrows, not round glasses; buildings have no visible
  windows (cropped out); bakwan mostly at frame edges. All fixable in the
  script (pull camera back, fix glasses geometry, frame the sky).

## Timings (run 5, 1080x1920, Eevee, software GL / llvmpipe, no GPU)
- Frame 1: 92.0 s (incl. shader compile) · Frame 30: 75.3 s · Frame 60: 76.0 s
- Script total 243.5 s for 3 frames; whole run 4m36s.
- **Extrapolation for a 60 s video (1777 frames): ~76 s × 1777 ≈ 37.5 h of
  compute.** Split into 10 parallel chunks (like the kit workflow): each
  chunk ~178 frames ≈ 3.75 h — under GitHub's 6 h per-job limit, so ~3.75 h
  wall time. At half resolution (540x960) roughly 4× faster (~19 s/frame,
  ~9.4 h compute, ~1 h wall in 10 chunks).
- Repo is PUBLIC, so GitHub Actions minutes are free/unlimited; the cost is
  wall time, not money. Compare: Three.js kit renders the same 1777 frames
  in ~10–18 min total. Blender is ~15–20× slower on this hardware.
- Cycles (CPU path tracing) was NOT tested — it needs no EGL, but is
  typically slower than Eevee-on-llvmpipe for animation.

## What this does / doesn't prove
- PROVEN: bpy-scripted scene → headless Eevee stills on free runners, no
  Claude, no MCP, no limit burn. Shadows, lights, materials, keyframed
  animation all work.
- NOT PROVEN: a full video (frame-to-frame consistency over 1777 frames,
  chunk stitching, audio mux). Next proof step would be a 10 s clip
  (300 frames, ~6 h compute at 1080p in one chunk — too long for one job;
  use 540p or split chunks).
- LIP-SYNC / CHARACTER ANIMATION: lip-sync is scriptable in principle —
  bpy keyframes can be driven by the same Whisper word timings the kit uses
  (mouth scale/shape per phoneme window). Fluid rigged animation (armature,
  walk cycles) is a SEPARATE, bigger job — not attempted here; the test
  character is primitives with object-level keyframes only.

## Bottom line for Shanty
Blender headless CAN replace Claude as the render engine for low-poly 3D
story visuals, free, without touching Claude's limit — but a full 60 s
Short at 1080p would take ~4 h wall time (vs ~15 min for the kit), and the
scene/character work has to be written as Blender Python by hand. It is a
real option for STILLS and short clips today; for full videos it needs a
clip-scale proof first.
