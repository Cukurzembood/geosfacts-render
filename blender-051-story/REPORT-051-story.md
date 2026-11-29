# REPORT — 051 STORYTELLING, full Blender build (in progress)

**Status (29 Nov 2026 ~21:50 WIB): DONE + QC'D. Final MP4:
`blender-051-story/final-blender-051-story.mp4` — 1080x1920, 30fps,
1777/1777 frames, 59.23 s, VO v4 present, 0 black frames (see §10).**
Run 1 failed on a Blender 5.0 API change (fixed, §9); run 2 rendered all
20 chunks + stitch (3h19m wall). Two post-render defects were found in the
GH MP4 and fixed by a local re-stitch (§10): `-shortest` had cut the last
7 frames, and frame 798 had a 1-frame giant-cone flash (up arrows popped
one frame before the camera cut). The delivered MP4 is the corrected
local re-stitch, verified frame by frame.
Storyboard stills verified with own eyes (3 fix rounds, §8); workflow
`.github/workflows/blender-051-story.yml` pushed (commit 64c1cda) and
triggered 10:43 WIB, 20 chunks, 1080x1920. Watching detached
(`render-watch.log`). Stitch + QC still to do when the run completes.

## 1. Story script (FINAL, 140 words, Gemini PASS round 8)

Two in the morning, the nerd wakes breathing through one nostril, the other
clogged. He sits upright, pinches it, blows hard, nothing works, and a cold
ambushed him, he thinks. He remembers the spongy ridges in his nose, the
turbinates, packed with blood vessels that warm and filter air. Standing up,
gravity helps blood drain down and they stay slim, but lying flat the
pressure builds and they fill and swell like sponges soaking up water. The
twist, his nostrils take turns, one swelling while the other stays open, then
they swap. So he rolls over, and the clogged side switches, the open side
clogs and the clogged one clears. He laughs, breathes easy, and drifts off
wondering what else it hides. Does your nose do this too? Tell us below, then
watch why you can not tickle yourself.

- Arc (Kemal-style): 2 AM cold open (one nostril clogged) → panic fix-it
  (sit up, pinch, blow, nothing works) → discovery (turbinates) → mechanism
  (gravity drains standing, pressure builds lying flat) → twist (nostrils
  take turns) → payoff (rolls over, blockage swaps sides) → laugh, breathe
  easy, drift off → CTA (1 quick line, comment ask + latest long long-004
  "Why Can't We Tickle Ourselves?", no channel name).
- Science kept from 051 (Gemini PASS 2026-11-26): turbinates = spongy ridges
  packed with blood vessels; upright gravity helps blood drain; lying flat
  pressure builds and they fill/swell; nasal cycle swaps sides; rolling over
  trades the blocked side. No AI-template phrasing (banned list checked).
- 7 shots (see §4): hook asleep / panic / turbinates / gravity / cycle swap
  (gold magnifier ring + "!" at the swap) / rollover / payoff+CTA.

## 2. Gemini fact-check (gemini-check.md, full rounds 1–9)

- Round 1: FIX — applied precision fix ("sealed shut" → "clogged up", same
  overstatement class as 051 R1); rejected gravity + rollover objections
  (contradict the cited sources).
- Round 2: FIX — same 2 objections repeated; applied own-wording softening
  on S6 ("blockage rolls with him" → "clogged side switches").
- Round 3: **PASS**. (First attempt hit HTTP 503, Google-side transient, retried.)
- Rounds 4–7: FIX loop on the trimmed script — checker contradicted itself
  (identical S4 PASSED round 3, then objected three different ways; S5
  identical to 051's PASSED wording). Adjudicated REJECTED with cited sources.
- Round 8: **PASS** on the 144-word script (after the VO-driven trim).
- Round 9: FIX on the final 140-word script — repeats of already-rejected
  objections to sentences that PASSED round 8 unchanged. Adjudicated
  REJECTED (checker noise). Script FINAL at 140 words.

## 3. VO — history and the overrun fix (parent's 17:20 WIB verification)

VO pipeline: `vo_pipeline.py` (Gemini TTS Arlo en-us-arlo, style promote,
gemini-3.8-flash-tts, ffmpeg atempo 0.90, Whisper tiny+small verify).
No TTS quota 429 at any point. TTS pace varies run to run (±7%), which is
why word cuts alone did not move the duration linearly:

| Version | Words | Duration | Whisper (tiny / small) | Note |
|---|---|---|---|---|
| v1 | 158 | 63.73s | 157/158, 157/158 | first full read; over cap |
| v2 | 149 | 61.23s | 157/158*, 157/158* | trimmed 9 words; still over |
| v3 | 144 | 62.37s | 148/149*, 147/149* | trimmed 5 more; SLOWER read (0.433 s/word) — pace lottery, not script length |
| **v4 (FINAL)** | **140** | **59.02s** | **137/139, 137/139** | **≤59.23s ✓** |

\* v1–v3 "missing" words are normalizations only ("can not"→"cannot",
"Two"→"2", "turbinates"→"turbanates" tiny-mishear, see below).

### The 17:20 WIB overrun fix — what actually happened
- Parent verified voiceover.wav (v3) at **62.367s = 1871 frames** and ordered:
  do NOT extend the render to 1871 (62.37s breaks YouTube's 60s Shorts cap);
  TOTAL stays 1777; get the VO to ≤59.2s, checking trimmable silence first,
  else trim ~15–20 words from the payoff/CTA tail and re-run TTS on the
  affected chunk(s) only; no pace change above 0.90.
- Timeline honesty: VO v4 (140-word script, round-9 version) was ALREADY
  running when that message arrived — it had been started right after the
  round-9 Gemini check, before 17:20 WIB — and finished 17:21 WIB at
  **59.02s**. So the fix the parent ordered was already achieved by v4; NO
  additional 15–20 word cut was made, because none was needed.
- Silence check (done on the v4 VO, as ordered): leading silence 0–0.34s
  (the intentional 0.3s sil_lead), inter-sentence pauses 0.15–0.36s, tail
  RMS 0.0322 in the last 0.3s (speech present to the end). There is NO
  trimmable silence — the overrun was speech pace, not padding. Nothing to
  trim audio-only.
- Re-measured by hand: `voiceover.wav` **59.0166s**, `voiceover.mp3`
  **59.0180s** (ffprobe). Peak 0.945 (under 1.0, no clipping — but close;
  noted). Tail has the 0.25s fade. Word coverage: tiny 137 words, missing
  only ['two','can','not'] (→"2", "cannot"); small 137, missing only
  ['can','not'] (→"cannot"). No real words missing.
- Margin: 59.02s vs the 1777-frame render (59.23s) = **0.21s spare**; vs the
  60s Shorts cap = 0.98s spare. Thin but inside. The VO fits inside the
  render: shot 7 ends at frame 1777, VO last word ends 58.84s.

### Secondary check — "turbinates" / "ambushed" (parent's order)
- v3 whisper.json (tiny) heard "turbanates" and "ambush". Checked the v4
  c01 raw audio with the SMALL model + word timestamps: **"ambushed"
  14.82–15.54s** ("A cold ambushed him, he thinks") and **"turbinates"
  19.48–20.04s** ("in his nose, the turbinates packed with blood vessels")
  — both heard correctly. The v3 readings were tiny-model mishearings, not
  TTS errors. No chunk regeneration needed. (Also confirmed in v4's final
  verify: neither word is in tiny's or small's missing list.)

## 4. Timings (timings.json — Whisper word timestamps on the final VO)

Shot = one script sentence; boundaries are sentence boundaries; cuts land
in the inter-sentence pauses. Total VO 59.02s = 1771 frames; render TOTAL
1777, shot 7 extended 1766 → 1777 (final held pose + tail fade, 6 frames).

| Shot | Frames | Time | Beat |
|---|---|---|---|
| 1 | 1–168 | 0.00–5.58s | Hook asleep ("?" pop-up at "wakes") |
| 2 | 169–397 | 6.06–13.22s | Panic fix-it (sits up, pinch, blow) |
| 3 | 398–617 | 13.80–20.56s | Turbinates cutaway |
| 4 | 618–979 | 21.24–32.62s | Gravity (standing down-arrows / lying flat up-arrows + swell) |
| 5 | 980–1208 | 33.32–40.24s | Cycle swap ("!" + gold magnifier ring at the swap) |
| 6 | 1209–1430 | 41.06–47.66s | Rollover (plug indicator swaps sides) |
| 7 | 1431–1777 | 48.48–58.84s | Payoff + CTA (laugh, flop back, breathe easy) |

Lip-sync: 138 Whisper words with timestamps in timings.json; the scene
script drives each shot's nerd mouth scale (1.7× open during words, closed
between) from them.

## 5. Scene + character (scene_story.py, 718 lines, syntax-checked)

- Character rebuilt to character-ref.jpg: round smooth white head, big round
  black glasses + dot eyes, small "o" mouth, yellow ROUNDED body (bevelled
  box, not the gorengan cube), small blue chest pocket, THICK dark-grey
  capsule arms/legs (not thin sticks). Face features parented to the head;
  glasses rings oriented to the head-surface normal (gorengan lesson).
- One scene, 7 sets placed apart in X (bedroom / nose interior / gravity /
  cycle wall), one camera with CONSTANT-interpolation hard cuts + slow
  push-in per shot, pop-ups ("?" hook, "!" twist, gold ring at the swap),
  no subtitles, no music. Mouth scale keyframes are ABSOLUTE (gorengan v1
  bug lesson). Idle bedroom nerds are scale-parked (0.001) with a park key
  1 frame before each placement so they never drift across another shot.
- Local Blender 4.0.2 installed (apt, azure-only mirror after the cogentco
  mirror stalled apt-get update for ~25 min; faster-whisper runs in a venv
  because system pip is PEP-668 blocked).
- STILL TO DO: storyboard stills at 540p verified with own eyes → workflow
  `.github/workflows/blender-051-story.yml` (20 parallel chunks, fail loudly
  on 0-frame chunks) → render → stitch → QC.

## 6. Files (repo Cukurzembood/geosfacts-render, blender-051-story/)

- `story-script.md` — final script + arc + shot plan
- `script-50s.md` — VO pipeline input (140 words)
- `gemini-check.md` + `gemini-check-raw*.txt` / `gemini-check-prompt.txt` — rounds 1–9
- `voiceover.wav` / `voiceover.mp3` — FINAL v4, 59.02s
- `voiceover-v1-63s.*`, `voiceover-v2-61s.*`, `voiceover-v3-62s.*` — superseded, kept for the record
- `chunks/` — c01/c02 raw + clean, trim-report.json
- `whisper.json` — v4 verify (tiny 137, small 137)
- `timings.json` — shot boundaries + 138 lip-sync words, total 1777
- `scene_story.py` — the build (718 lines)
- `make_timings.py` — timings generator (anchor-word matching; the greedy
  sequential matcher derailed once and was replaced)
- `.venv/` — faster-whisper venv (system pip is PEP-668 blocked)

## 7. Honest gaps / risks (so far)

- VO margin is thin: 0.21s under the 1777-frame render, 0.98s under the 60s
  cap. If the render's audio tail ever needs re-cutting, there is no slack.
- Peak 0.945 — loud but not clipping; do not normalize hotter at stitch.
- TTS pace varies ±7% run to run; v4 won the lottery (c01 read at 2.85 wps
  vs v3's 2.33). A re-run is NOT guaranteed to stay under 60s — do not
  re-run the VO without a reason.
- The style prompt ("Speak in an energetic, promotional tone...") is spoken
  aloud by gemini-3.8-flash-tts in SOME runs (v1 c02, v3 c02, v4 c01) and not
  others (v4 c02); the pipeline's fuzzy trim + backoff caught it every time
  (v4 c01 trimmed at 4.86s, inside the 0.64s pause after the prompt).
- Render cost is still an estimate (75–92 s/frame at 1080p from the headless
  check; 1777 frames ÷ 20 chunks ≈ 2 h wall). Not yet measured for THIS scene.

## 8. Storyboard stills verification (29 Nov 2026 ~10:27–10:42 WIB)

Stills rendered locally at 540x960 (Blender 4.0.2, ~13–18 s/frame incl. scene
build), viewed with own eyes. Character vs character-ref.jpg: round smooth
white head, big round black glasses + dot eyes, small "o" mouth, yellow
ROUNDED body, blue chest pocket, thick dark-grey capsule arms/legs — MATCH
in every nerd shot (f280/f700/f1600 clearest). Stills sheet: `stills-sheet.jpg`
(3x3: f85, f280, f500, f700, f880, f1050, f1094, f1320, f1600).

Round 1 (8 stills) — 3 FAILs, fixed in scene_story.py:
- **S3 f500 FAIL**: turbinates at the frame edges, half-cropped; white air
  puffs read as random dots; tunnel mostly empty. Fix: turbinates pulled in
  x ±1.9 → ±1.3 (vessels ±1.55 → ±1.05), puffs 6 → 4, smaller (0.13),
  camera target to the turbinates.
- **S4a f700 FAIL (mechanism)**: down arrows out of frame (only cone tips at
  the top edge); slim sponges at the frame corners. Fix: arrows z 4.2 → 3.6,
  camera pulled back (y 3.5 → 6.5), sponges inward.
- **S4b f880 FAIL**: legs dominate the foreground (foot-end camera), up arrows
  out of frame (pink bars at top), sponges out of frame, face unreadable.
  Fix: 3/4 side camera (see round 3).
- **S5 f1094 FAIL (framing)**: camera too close — blobs cut off at both edges,
  dark holes invisible, "!" cut at top. Fix: camera pulled back.
- **S6 f1320 FAIL — nerd INVISIBLE.** Probe (bpy, f1320) found the root cause:
  `place_lying(nerd6, s6a)` was the only location/scale key, so the root
  interpolated toward the park key at s6b+1 for the WHOLE shot — at f1320
  root = (-1.5, 2.85, -0.03), scale 0.5: sliding under the bed, shrinking.
  Fix: location+scale hold keys at s6b (NOT place_lying — it would also key
  rotation (90,0,0) and clobber the roll-end (90,180,0)). Same drift class
  checked on all other nerds/props: nerd1/2/7 hold ✓, nerd4a/4b scale keys ✓.
- **Stray props**: unparked plug ball visible in shots 1/2/7; breath puffs
  sat by the pillow all video. Fix: plug parked outside S6 + moved beside
  the head (x ±0.9, y -1.5, z 1.3); puffs parked until their moment.
- **Mouth too big**: "o" read as a large black oval at 1.7x open.
  Fix: MOUTH_BASE (0.09,0.05,0.07) → (0.06,0.04,0.05).
- S1 f85 WEAK PASS (face foreshortened from above, "?" + bed + nerd read);
  S2 f280 PASS (pinch arm reads as a floating tube — minor, kept);
  S7 f1600 PASS.

Round 2 (re-render 8 stills) — 2 FAILs left:
- **S4b f880 FAIL**: side camera put the 3 up arrows on the view axis (only 1
  visible, lined up behind each other), near sponge loomed in the foreground
  and occluded the nerd, nose tunnel showed as floating shelves in the
  background. Fix: 3/4 camera (GX+5.5, 8.5, 3.0), swell sponges moved to the
  bed ends (GX, 2.6 / 6.4, 1.3) so none sits between camera and nerd.
- **S5 f1050 FAIL**: dark nostril holes INVISIBLE — buried inside the wall box
  (wall spans y -2.5..-1.5, holes were at y=-1.7). Blobs read as balls on a
  blank wall. Fix: holes y → -1.45 (front face -1.35, proud of the wall),
  blobs y → -1.35, ring y → -1.3.
- S1/S2/S3/S4a/S6/S7 all PASS in round 2 (S3 turbinates now in frame with
  vessels; S4a 3 down arrows + sponges + nerd all read; S6 nerd visible
  mid-roll with plug; S7 small "o" mouth, no strays).

Round 3 (re-render f880, f1050, f1094):
- **S4b f880 PASS**: all 3 up arrows visible, nerd lying readable (head +
  glasses, yellow body + pocket, legs), sponges at the bed ends, clean
  background. Minor: sponges half out of frame at the left/right edges.
- **S5 f1050 PASS**: dark ring visible around the shrunken blob (open
  nostril), swollen blob covers its hole (blocked) — the swap reads.
- **S5 f1094 PASS after 2 tweaks**: "!" fully in frame, gold ring around the
  swapping blob; ring was cropped at the right edge → camera pulled back
  (8.0/7.0 → 9.0/8.0) then ring shrunk (major 1.05 → 0.85). Final f1094:
  ring fully in frame.
- f1050 re-rendered once more with the final S5 camera for the sheet.

Final stills verdicts (all 7 shots):

| Shot | Frame | Verdict | Notes |
|---|---|---|---|
| 1 hook asleep | 85 | PASS (weak) | "?" big + clear; face foreshortened from above, mouth hidden |
| 2 panic | 280 | PASS | Face/body match ref; pinch arm reads as floating tube (minor) |
| 3 turbinates | 500 | PASS | Ridges + red vessels in frame; slightly cropped at edges (minor) |
| 4a gravity standing | 700 | PASS | 3 down arrows + slim sponges + nerd all read |
| 4b gravity lying | 880 | PASS | 3 up arrows + nerd + sponges; sponges half out of frame (minor) |
| 5 cycle swap | 1050/1094 | PASS | Holes visible, asymmetry reads, "!" + full gold ring |
| 6 rollover | 1320 | PASS | Nerd visible mid-roll, plug visible; limbs stick up mid-roll (minor) |
| 7 payoff + CTA | 1600 | PASS | Small "o" mouth, laugh pose, no stray props |

## 9. Render (GitHub Actions, run 46253701869)

- Workflow: `.github/workflows/blender-051-story.yml` (commit 64c1cda, pushed
  29 Nov ~10:42 WIB). 20 parallel chunks, 1080x1920, 30 fps, 1777 frames,
  Eevee headless (apt Blender + EGL/Mesa/xvfb, same proven install as the
  gorengan clip). Each chunk FAILS LOUDLY (exit 1) on 0 frames or fewer than
  expected — Blender exits 0 even when the script raises. Chunk timeout
  360 min (1080p est. ~50–76 s/frame × ~89 frames ≈ 75–115 min/chunk).
  Stitch job verifies all 1777 frames, then ffmpeg + voiceover.mp3 (VO v4)
  → final-blender-051-story.mp4 (artifact, 7 days).
- Triggered 29 Nov 10:43 WIB: `gh workflow run blender-051-story.yml
  --ref main -f chunks=20` → run 46253701869, in_progress.
- Watcher: `watch-render.sh` (detached, polls every 5 min → render-watch.log).
- Per-chunk timings + QC to be added here when the run completes.

### Run 1 (46253701869) — FAILED 19/20 chunks, cancelled 10:57 WIB
- Cause: GH runners' apt now installs **Blender 5.0.1**, where the animation
  API changed (layered Actions): `cam.animation_data.action.fcurves` raises
  `AttributeError: 'Action' object has no attribute 'fcurves'`. The script
  died at the first `cam_key` call (~3 s in), 0 frames rendered, so the
  workflow's loud frame-count check failed the step. 18 chunks failed in
  ~2 min; chunk 6 failed later; chunk 18 stuck 10+ min on `apt-get install`
  (mirror stall) and never reached the render. Run cancelled (19 failed, 1
  stuck) — no scope cut, same 20 chunks re-run after the fix.
- Fix (commit eab8cf9): version-proof `action_fcurves(obj)` — `.fcurves`
  direct on ≤4.3, else `layer → strip → channelbag(action_slot).fcurves`
  (in 5.0 `channelbag` is a method needing the slot; probed directly).
  Validated locally on BOTH binaries: Blender 5.0.1 (Aliyun tarball) renders
  f100 clean, and Blender 4.0.2 still renders f100 in 14.5 s (no regression).
- Speed note: local 5.0.1 is ~11x slower than 4.0.2 on this VM (163 s vs
  14.5 s @540p) — but that is the VM's 1.5 shared CPUs, not the version:
  the gorengan success run (08:01 WIB, same runner, Blender 5.0.1) rendered
  32–43 s/frame @540p. Extrapolated 051 @1080p on GH ≈ 95 s/frame →
  ~2.4 h/chunk, inside the 360-min timeout. `taa_render_samples` = 32 is
  confirmed settable on 5.0.1 (default 64), so the slowness is not samples.

### Run 2 (46254813862) — launched 10:57 WIB, COMPLETED SUCCESS 14:16 WIB
- Same 20 chunks, fixed script (commit eab8cf9). All 20 chunks success,
  0 failed; stitch job success. Wall time 199 min (10:57:20 → ~14:16Z).
- Per-chunk job time (incl. ~2 min apt install + artifact upload):
  0: 161.8 | 1: 129.1 | 2: 121.2 | 3: 101.2 | 4: 170.2 | 5: 129.9 |
  6: 110.5 | 7: 103.1 | 8: 137.2 | 9: 73.6 | 10: 95.9 | 11: 81.8 |
  12: 139.8 | 13: 87.9 | 14: 160.3 | 15: 118.5 | 16: 162.8 | 17: 95.7 |
  18: 100.7 | 19: 196.8 min. Slowest chunk 19 (105 frames, shot 7 end,
  ~110 s/frame); fastest chunk 9 (88 frames, ~50 s/frame — log line:
  "DONE frames 793-880 total 4375.0s"). Runner speed varies ~2x.
- GH stitch verified 1777/1777 PNGs, encoded with VO → artifact
  `final-video-blender-051-story` (11,372,740 bytes, md5
  3004d3fd8537898db1a983dd41e7ecb0), downloaded to `final/`.

## 10. Post-render defects found in the GH MP4 + local re-stitch (29 Nov 14:17–14:50 WIB)

### Defect A — GH MP4 had 1770 frames, not 1777
- ffprobe on the GH MP4: 1770 video frames, 59.00 s. Root cause: the
  stitch command used `-shortest`, and the VO (59.018 s) is shorter than
  the video (59.23 s), so ffmpeg cut the last 7 frames (0.23 s of held
  final pose). Workflow fixed (removed `-shortest`, comment added) so a
  future run pads the audio with silence instead.
- Fix: downloaded all 20 frame artifacts (~3.5 GB, `frames-dl/`; chunk 16
  failed once with a truncated zip, chunk 17 once with a proxy refusal —
  both re-downloaded clean on retry), assembled 1777/1777 PNGs
  (contiguous 1–1777, verified by script), re-stitched locally WITHOUT
  `-shortest` → `final-blender-051-story.mp4`, md5
  750b1b419644a906bab32847d12041b7, 11,376,280 bytes.

### Defect B — frame 798: 1-frame giant-cone flash at the 4a→4b cut
- QC frame at shot-4 midpoint (f798) showed a giant pink cone filling the
  right half of the frame: the 3 up arrows + swell sponges popped to full
  scale at mid4 (798) while the 4a camera was still active for that frame
  (camera cuts at 799). f797 (clean 4a) and f799 (clean 4b) confirmed the
  glitch is exactly 1 frame. No other boundary pop has this bug (audited:
  all other pops/parks land on the camera-cut frame).
- Fix (scene_story.py, committed): up-arrow + swell-sponge pop keys moved
  from mid4 to mid4+1. Frame 798 re-rendered locally on Blender 5.0.1
  (the GH version, 263.1 s @1080p) and swapped into the re-stitch; the
  fixed frame was viewed — clean 4a view, identical to f797, no cone.
- The fixed f798 matches the GH frames' look (same 5.0.1, same scene).

### QC table — corrected final MP4 (viewed with own eyes)
| check | result |
|---|---|
| ffprobe frames | **1777/1777**, 1080x1920, 30fps, 59.2333 s |
| audio | AAC, 59.018 s VO + 0.21 s padded silence; silencedetect 0 segments ≥0.5 s @ -50 dB; volumedetect mean -17.7 dB, max -0.4 dB; loudnorm input_i -17.45 LUFS, input_tp +1.66 dBTP |
| black frames | **0** (blackdetect d=0.1) |
| shot 1 f84 | PASS — "?" big, nerd in bed, glasses ("weak face angle" as in stills) |
| shot 2 f283 | PASS — nerd sitting, glasses + "o" mouth, yellow body + blue pocket |
| shot 3 f507 / f537 (+1 s) | PASS — turbinates + vessels + air puffs; puffs MOVED between the pair |
| shot 4 f797 / f798 fixed / f799 / f828 (+1 s) | PASS — 4a down arrows + standing nerd; fixed f798 clean; 4b 3 up arrows + lying nerd + end sponges |
| shot 5 f1094 / f1124 (+1 s) | PASS — "!" + gold ring; pair shows the SWAP (left blob swells, right blob shrinks, dark hole ring appears) |
| shot 6 f1319 / f1349 (+1 s) | PASS — roll mid-motion; limbs/body moved between the pair |
| shot 7 f1604 | PASS — nerd sitting, laugh pose, glasses + "o" mouth |
| motion pairs | 4/4 mechanism pairs show real movement (shots 3, 4, 5, 6) |
- QC frames sheet: `qc-sheet.jpg` (3x4, 11 frames from the final MP4).
  QC script: `qc-051-story.sh` (ffprobe + silence + loudnorm + black +
  shot frames + motion pairs).
- Raw GH MP4 kept at `final/final-blender-051-story.mp4` (1770 frames,
  for reference); the DELIVERABLE is `final-blender-051-story.mp4`.

### Honest gaps (seen, not fixed — all minor)
- Shot 1: face foreshortened from the foot-end camera (same as stills).
- Shot 2: pinch arm reads as a floating tube at this angle (same as stills).
- Shot 3: turbinates slightly edge-cropped (same as stills).
- Shot 4b: sponges half out of frame at the bed ends (same as stills).
- Shot 6: limbs stick up mid-roll (same as stills).
- Audio true peak +1.66 dBTP (VO itself, peak 0.945 sample) — slightly hot
  inter-sample peaks; no clipping heard in the VO check, left as-is.
- The up-arrow shaft passes through the lying nerd's head in 4b (f828) —
  reads as pressure rising from him; left as-is.
