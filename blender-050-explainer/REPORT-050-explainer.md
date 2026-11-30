# REPORT — 050 explainer (Blender headless, professional explainer)

## What it is
Video 050 "Why Does Your Mouth Go Dry When You're Nervous?" as a professional
explainer in Blender headless — same method as the 051 explainer (uploaded
30 Nov 2026). 036 Claude formula: nerd performs on stage alternating with
full-screen mouth illustrations per claim; pop-ups "?" (hook) / "!" (twist) /
"+ FOLLOW" (CTA); hard cuts, no subtitles, no music. Original 050 script
(Gemini PASS, deliverable.md) + existing Arlo VO reused byte-identical
(57.959s, Whisper 153/154 words — one "it" missing, probably "Does it hit
you too?"; affects lip-sync of one short function word only).

## Inputs
- Script: ~/workspace/geosfacts/video-050/deliverable.md (flowing script,
  Gemini PASS). VO: video-050/voiceover.mp3 (57.959s, md5
  c297c2f0a3de84e8838f7dab3dbb4ea1), NO new TTS.
- Frames: 1739 @30fps (57.97s). Shots (timings.json): S1 1-221 stage hook |
  S2 222-452 taps flowing | S3 453-730 switch flips, goo | S4 731-884 tongue
  glued | S5 885-1076 wind dries puddle | S6 1077-1343 brain control room |
  S7 1344-1739 payoff + CTA.
- Character: reused from blender-051-story/explainer (matches Shanty's
  29 Nov reference image).

## Rules applied (Shanty, 30 Nov 2026)
- SFX (09:23 WIB, Version Six lesson): whoosh at every cut (6) + pop at
  every key action (8), mixed in post with ffmpeg. SFX synthesized
  (no copyrighted audio), peak -12 dBFS (validated: -18 was masked by VO).
  See SFX_PLAN.md, sfx_make.py, sfx_mix.sh.
- CAMERA (09:26 WIB): camera must move 90% of the video AND the move must
  be VISIBLE. Old ~1%/s push-in was invisible in 1s-apart pairs; new
  ~2.5-3x faster push-in + lateral drift per shot (end framing unchanged).
  All 7 camera pairs verified with own eyes — movement clearly visible.
- ZERO-DEFECT gate (29 Nov): frame-by-frame QC, stills defect-free before
  the full render launches.

## Stills QC (round 5, own eyes, 30 Nov ~11:15 WIB)
- S1 PASS — nerd on stage from f1 (rise-in bug from the park key FIXED and
  retest-verified f1/f96/f170/f1556), "?" in frame.
- S2 PASS — 3 taps pouring blue streams, puddle, switch panel read.
- S3 PASS — taps pour yellow goo, goo blobs on tongue, switch flipped.
- S4 PASS (was weak) — sticky strands REMOVED (they hung as 4 yellow sticks
  in the void); tongue pressed to the teeth bar reads as glued.
- S5 PASS (was weak) — wind cones shortened (1.8->1.1) + travel inside the
  lip ring (+-2.8->+-2.2); streaks move visibly, stay inside; puddle shrunk.
- S6 PASS — pink brain + bear screen + interview screen + "!" read.
- S7 PASS (was weak) — mouth window rebuilt 1.7x bigger, lower, lighter
  frame (M_ROSE); no longer a red halo ring, reads as a mouth screen with
  taps pouring watery blue again. "+ FOLLOW" in frame.
- Camera pairs (1s apart): S1 1.93%, S2 1.59%, S3 1.33%, S4 3.10%,
  S5 2.14%, S6 1.35%, S7 1.56% mean-abs-diff — movement visible in every
  pair (subject grows, background shifts). S1 geometry: 3.5%/s scale change.
- Minor observation (not a defect): breath puffs near the end of S7 appear
  as a small white ball by the nerd's face in a still (f1700) — intentional
  effect, reads in motion.

## Render (to be filled)
- Workflow: .github/workflows/blender-050-explainer.yml, 20 parallel chunks,
  1080x1920, Eevee headless. Run ID: TBD. Wall time: TBD.
- Stitch: GH stitch (ffmpeg + voiceover.mp3, NO -shortest), then local SFX
  mix (sfx_mix.sh) -> final/final-blender-050-explainer.mp4.

## Final QC (to be filled)
- 1739/1739 frames, 1080x1920, 30fps, audio present not silent, 0 black
  frames, loudnorm, lip-sync spot-check, motion + camera verified, no flash
  at cuts, SFX audible at all 14 timestamps.

## Honest gaps (to be filled after final QC)
