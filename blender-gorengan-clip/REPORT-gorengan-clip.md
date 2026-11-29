# REPORT — Blender gorengan clip (10 s proof)

**Verdict: WORKS.** A real 10-second Blender-headless clip: our nerd in a
low-poly pastel street, looking up, bakwan raining from the sky, one bouncing
off his head and him flinching, the rest piling up on the ground. Silent by
design (visual proof only, no VO). The clip-scale proof the headless check
asked for is done — Blender headless CAN make a Kemal-style story shot
without Claude. The cost is wall time (see below), not money.

## Deliverables
- Clip: `blender-gorengan-clip/final-blender-gorengan-clip.mp4` (local only,
  not committed) — 540x960, 30fps, 300/300 frames, 10.00 s, video stream
  only (no audio), md5 `55a5f2fc17da52585562726bf0f323ba`, 277,001 bytes.
- Script: `blender-gorengan-clip/scene_clip.py` — bpy scene (nerd, 6 pastel
  buildings with windows, sun disc, 3 drifting clouds, 8 falling bakwan,
  hero-bounce + flinch keyframes), renders `--start/--end` ranges.
- Workflow: `.github/workflows/blender-gorengan-clip.yml` — prepare -> 6
  parallel render chunks -> stitch (ffmpeg, silent). Repo
  Cukurzembood/geosfacts-render, branch main.
- Stills: `blender-gorengan-clip/stills-sheet.jpg` (t=0.1/3.7/4.1/7.2/9.9),
  per-frame QC shots in `check-v2/`.

## Run history (repo Cukurzembood/geosfacts-render)
| Run | Result |
|---|---|
| 46237669203 (v1) | All 6 chunks OK (18m47s–30m10s), **stitch FAILED**: `MISSING 300 frames` — download-artifact `merge-multiple` preserves the artifact's internal `out/` dir, so frames landed at `frames/out/`, not `frames/`. Frames were fine; I stitched locally as a stopgap. |
| 46240611635 (v2) | **FULL SUCCESS** — all 6 chunks (21m9s–29m21s) + stitch 30 s. Total wall ~30 min. |

## v1 defect found by my own-eyes QC — and the fix (important)
v1's frames showed the nerd's head as a **giant black faceted ball** covering
the whole face (no eyes/glasses/mouth visible). Root cause, found by running
the script under a locally installed Blender 4.0.2 with an object dump: the
**mouth scale keyframes** set `mouth.scale = (1,1,1)` — absolute, not
relative — clobbering the mouth's base scale (0.09, 0.05, 0.06). The mouth
became a 2.0-unit black sphere (3.4 units at the 1.7x flinch peak), which is
also why the ball visibly grew f1 -> f122 and shrank again by f165. Fix:
keyframes now use the absolute base scale (`MOUTH_BASE` and `* 1.7`). The
same bug class applies to any future keyframed scale — always keyframe
absolute values, never bare 1.0/1.7. The fix was verified locally on frames
1 + 122 before the v2 re-run.

## Own-eyes verification (v2 MP4 frames)
- t=0.1: wide shot WORKS — nerd small in frame, white ball head, ROUND
  GLASSES (two clear black rings — the v1 "C eyebrow" defect is fixed), dot
  eyes, small mouth, mustard sweater, books, stick limbs; pastel buildings
  with windows, purple-grey sky, cloud, bakwan dots in the sky, soft shadow.
- t=3.7 (~f111, impact): hero bakwan touches the top of his head, mouth
  open — the hit reads.
- t=4.1 (~f123, flinch peak): head tilted back, mouth open wide, hero
  bakwan bouncing away right — the flinch reads.
- t=7.2 / t=9.9: bakwan landed and scattered on the ground with soft
  shadows; nerd back to normal, still looking up. Clean ending.
- Gag reads end to end: rain -> hit -> flinch -> pile-up.

## Honest gaps (v2, my own observations)
- Nerd is small (face ~60 px at 540p) — correct for the Kemal wide-shot
  composition, but face acting is subtle at this size; a 1080p render or a
  closer second shot would be needed for acting to land.
- Head reads light grey, not bright white, under this lighting.
- The hero bounce arc is subtle in stills (reads better in motion); the
  bounce landing spot (2.2, 0.9) is off to the side and easy to miss.
- Sun disc peeks as a pale half-disc at the right edge of the blue building
  — slightly odd placement.
- Street reads a bit empty/washed (big pale-lavender road, orange ground
  only at the far edges); no street props.
- No lip-sync (silent proof) and no rigged character animation — the nerd
  moves by object keyframes only (head tilt, arm raise, hop, mouth scale).
  Fluid armature animation is still a separate, bigger job.

## Timings (v2 run 46240611635, 540x960, Eevee, software GL / llvmpipe)
- Blender apt install: ~1 min per chunk job (same as the headless check).
- Per-frame render: ~24–33 s (chunk wall 21m9s–29m21s per 50 frames,
  incl. install + first-frame shader compile). v1 chunk logs: 21.4–35.2 s.
- Whole clip: ~30 min wall (6 parallel chunks) + 30 s stitch.
- Local check: Blender 4.0.2 on this VM rendered a frame in ~13 s
  (1.5 shared CPU) — faster than the GitHub runner, but the VM can't run
  6 in parallel, so GitHub is still the faster route for a full clip.

## Extrapolation — what a 60 s video costs (honest, from measured rates)
- At 540x960, ~28 s/frame avg x 1777 frames = ~13.8 h compute; 10
  parallel chunks = **~1.4 h wall**.
- At 1080x1920, the headless check measured 75–92 s/frame: 1777 frames =
  ~37–45 h compute; 10 chunks = **~4–4.5 h wall** (under GitHub's 6 h
  per-job limit, but only just per chunk: ~3.7–4.5 h each).
- Compare: the Three.js kit renders the same 1777 frames in ~10–18 min.
  Blender is ~15–20x slower. It is free (public repo) and burns zero
  Claude limit — the cost is wall time and hand-written bpy scene work.

## Bottom line for Shanty
The clip proves Blender headless can replace Claude as the render engine
for a low-poly 3D story shot: the Kemal opening (wide street, small
character, falling bakwan, a visual gag) renders for real, free, with no
Claude in the path. For a full 60 s Short, budget ~4 h wall at 1080p
(~1.5 h at 540p) plus the bpy scene-writing time per shot — workable for
one hero shot or a short clip, heavy for every video. Next step if he
wants it: a storytelling 051 built this way would need a new story script
+ VO + one bpy scene per shot, each shot rendered as its own clip.
