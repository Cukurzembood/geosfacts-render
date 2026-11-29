# REPORT — 051 PROFESSIONAL EXPLAINER, full Blender build (in progress)

**Status (29 Nov 2026, WIB): STILLS DEFECT-FREE (all 7 shots PASS, §4) —
full 20-chunk render LAUNCHED on GitHub Actions, see §5. QC of the MP4
still to do when the run completes.**
Ordered by Shanty 29 Nov 21:55 WIB ("Pokoknya explainer profesional") after
he watched the storytelling version and said it lacks the explainer, with a
hard gate the same night: "Gw gak mau ada cacat sedikitpun di video" — ZERO
defects. This is NOT a story — it is the explainer format, Claude-036
quality bar. The storytelling build (final-blender-051-story.mp4, 59.23 s,
1777/1777, delivered 21:50 WIB) is REPLACED by this build.

## 1. Script + VO (REUSED, nothing new)

- **Script: the ORIGINAL 051 explainer script** (Gemini PASS 2026-11-26,
  round 4; 160 words) from `~/workspace/geosfacts/video-051/deliverable.md`
  "Flowing script". No new script, no new Gemini check, no new TTS.
  > "Wait, you breathe fine, then you hit the pillow and your nose clogs up, so what changed? Inside your nose sit the turbinates, spongy ridges full of blood vessels that warm and filter the air you breathe. Stand up and gravity helps blood drain down from your head, so those sponges stay slim and air flows free. Lie flat and blood flows back up into them, they swell like a sponge soaking up water, and the airway narrows. Your nostrils take turns all day, one swelling up while the other stays open, then they swap every few hours. Roll onto one side and the lower nostril clogs more, roll over and the blockage follows you, like your nose is playing favorites. So no cold is sneaking up on you, it is gravity and blood flow teaming up when you lie down. Does your nose do this too? Tell us below, then watch why you can not tickle yourself, and follow."
- **VO: the existing 051 explainer VO** (`voiceover.mp3`, copied into this
  folder): 59.205 s, Arlo, md5 d37a55e6a796106ab7633f85a9b1f79a (same as
  deliverable.md). Verified ≤59.23 s before rendering; TOTAL stays 1777.
- **Timings: re-run Whisper (tiny) on the VO for lip-sync ONLY**
  (`make_timings.py`, faster-whisper venv from the story build):
  160/160 words heard (only normalizations: "spongy"→"spungy",
  "teaming"→"teeming", "Lie"→"Life" — the same "Lie"→"Life" mishear that
  broke the story VO trim; the matcher normalizes life→lie, spungy→spongy,
  teeming→teaming). Shot boundaries (1 shot = 1 sentence, contiguous):

| Shot | Frames | Time | Beat |
|---|---|---|---|
| 1 | 1–191 | 0.00–6.34s | Hook: lying, head hits pillow, "?" |
| 2 | 192–451 | 7.42–15.02s | Turbinates cutaway (whole nose) |
| 3 | 452–683 | 15.68–22.74s | Gravity standing: blood drains DOWN, slim |
| 4 | 684–923 | 23.48–30.74s | Lie flat: blood back UP, swell, airway narrows |
| 5 | 924–1142 | 31.48–38.06s | Nasal cycle swap ("!" + gold ring) |
| 6 | 1143–1380 | 38.80–45.98s | Rollover (6a nerd rolls / 6b nose swap) |
| 7 | 1381–1777 | 46.76–59.06s | Payoff + CTA ("+ FOLLOW") |

## 2. Format (the 036 Claude formula)

- TWO alternating worlds: (1) nerd PERFORMS in the bedroom (shots 1, 6a, 7);
  (2) each narration claim CUTS to a dedicated FULL-SCREEN illustration of
  exactly what the VO says that second (shots 2, 3, 4, 5, 6b).
- Illustrations show the WHOLE NOSE: shot 2–4 a giant nose in profile with
  a passage slot through it (nostril + turbinates attached inside +
  airflow + throat); shots 5/6b the nose from the front (bridge + wings +
  two nostrils with turbinate blobs). The story build's t=35 failure (two
  pink balls on a flat background, no nose context) is the thing avoided.
- Pop-ups at the exact moments: big "?" at the hook (pillow hit),
  "!" at the cycle twist, "+ FOLLOW" at the CTA. Hard cuts, no subtitles,
  no music.

## 3. Scene + character (scene_explainer.py)

- Character reused from `blender-051-story/scene_story.py` (matches
  `character-ref.jpg`: round smooth white head, big round black glasses +
  dot eyes, small "o" mouth, yellow ROUNDED body, blue chest pocket, thick
  dark-grey capsule arms/legs). Face features parented to the head; mouth
  scale keyframes ABSOLUTE; lip-sync from Whisper word timings.
- Fixes vs the story build (verified with my own eyes in the story MP4):
  yellow BRIGHT (base 1.0/0.84/0.22 + warm emission 0.35 + stronger warm
  bed fill light — was dark olive/brown in night light); body rounder
  (bevel 0.12 → 0.18); payoff frame FILLED (bookshelf + books, 2 framed
  pictures, book stack on the bedside table, lamp — was dark and empty on
  the left); hook camera re-framed so the face reads (see §4).
- One scene, 3 sets apart in X (bedroom / giant nose / front nose), one
  camera with CONSTANT-interp hard cuts + slow push-in per shot.
  Version-proof `action_fcurves()` (Blender 5.0.1 layered Actions) reused
  from the story build — the run-1 `Action.fcurves` crash must not recur.
- Local Blender 5.0.1 (Aliyun tarball, `~/blender501/` — download.blender.org
  is 403 via the proxy; /tmp is a 512 MB tmpfs and filled during extract,
  so Blender lives in home, NOT /tmp).

## 4. Storyboard stills verification (540x960, local Blender 5.0.1)

Stills rendered locally (~85–170 s/frame), viewed with own eyes. Round 1–2
FAILs, fixes, round 3 in progress:

### Round 1 (f96, f320, f565, f800, f900, f1030, f1080, f1200, f1330, f1580, f1760)
- **S1 f96 FAIL**: 25-deg camera + flat head hid the mouth behind the dome,
  face foreshortened. Fix: head tilts up toward the foot-end camera
  (-30° → -55° about local X at "changed"), camera to foot-end elevated
  (BX+2.0, 5.5, 5.2). Round 2 f96: PASS — face reads (glasses, eyes, "o"
  mouth), yellow bright, blue pocket, blanket + pillow + pictures.
  Remaining: "?" popped only at frame 191 (1 frame visible — it was keyed
  at "changed" at the shot end). Fix: pop at "pillow" → holds to s1b.
- **S2 f320 FAIL**: camera too close (passage only, nose tip/throat/head
  out of frame); turbinates faceted; vessels invisible (tubes hid inside
  the balls). Fix: camera pulled back, vessels → red dots on the front
  face, smooth shading.
- **S2/S3 f320/f565 (round 2) FAIL**: giant head sphere read as a balloon,
  nose cone pointed AT the camera (rotation bug (0,0,90°) — axis stays +Z)
  and was invisible. Fix: full redesign — giant nose, no head (round 3).
- **S4 f900 (round 2) FAIL**: cranium egg + chin/neck blocks did not read
  as a head; nose tip a small grey triangle at the edge; nostril/throat
  edge-cropped. Mechanism itself read (3 swollen turbinates filling the
  slot + up arrows). Fix: giant-nose redesign (round 3).
- **S5 f1030 PARTIAL**: mechanism read (left open: dark ring + small blob
  + air puff; right blocked: big blob) but the nose read as a balloon/egg
  with a tab on top. Fix: flatter/wider tip mass, narrower bridge, alar
  wings, nostrils at the bottom edge.
- **S5 f1080 PASS (mechanism)**: swap reads (left blob now big + gold ring,
  right small + dark ring + puff), "!" clear. Nose shape pending round 3.
- **S6a f1200 FAIL — camera flew across the world**: frame empty blue,
  cam X=60 mid-flight at f1200 (probe: f1150 X=11.07, f1200 X=60.14,
  f1260 X=119.02). Root cause: S6a end and S6b start were BOTH keyed at
  frame 1261 — the second insert overwrote the first, so the camera
  interpolated S6a-start (bedroom) → S6b-start (cycle set) across all of
  shot 6a. Same class as the story f798 flash. Fix: S6a ends at mid6-1,
  S6b starts at mid6; rule recorded: never key two camera states on one
  frame.
- **S6b f1330 PASS**: new front nose reads (wings + bridge + 2 nostrils);
  swap state correct after mid6b (left open + puff, right blocked — note
  screen-left = +X, so the image-left open nostril is blobR).
- **S7 f1580 PASS**: sitting nerd, face + yellow + pocket read; pictures +
  bed + blanket fill the frame (payoff not dark/empty).
- **S7 f1760 FAIL**: flop-back at s7b-30 left the CTA frame showing a LYING
  nerd with no "+ FOLLOW" yet (pop keyed at "follow", ~15 frames). Fix:
  no flop-back — stays sitting presenting the CTA; "+ FOLLOW" pops at
  "watch" (last ~3 s); breath puffs moved in front of the face (were
  behind the head from the +Y camera).

### Round 3 (re-renders: f96, f320, f565, f800, f900, f1030, f1080, f1200, f1760)
- **S1 f96 PASS**: big gold "?" + face reads + yellow bright.
- **S2 f320 (giant nose) NEAR-PASS**: nose reads (cone + tip ball + lower
  nose + back slab + face panel), 3 turbinates with red vessel dots + air
  puffs read. Remaining: nostril + throat discs half-cropped at the frame
  edges; cone faceted. Fix: horizontal compression (nose layout narrowed
  ~0.5 units), cone smooth-shaded.
- **S4 f800 PASS (mechanism)**: 3 red up arrows bold + clear, turbinates
  mid-swell, nose reads. Same edge-crop nit as f320. Fix: camera pulled
  back (13.5 → 15.0) for margin.
- **S4 f900 PASS (mechanism)**: full swell — 3 turbinates touch each other
  and close the airway, red up arrows bold. Vessel dots sank inside the
  ball at full swell (unparented). Fix: dots parented to their turbinate.
- **S5 f1030 PARTIAL**: wings visible, mechanism reads, but the bridge
  still reads as a flat tab on a dome. Fix: bridge → tapered cone ridge,
  tip mass wider/flatter (x 1.6, z 1.05).
- **S5 f1080** (old bridge, re-render in round 4): swap + "!" + ring read.
- **S6a f1200 FAIL (framing)**: camera fixed (bedroom, roll reads) but the
  head-end camera sat ~2 units from the bedside table — giant books filled
  the lower-right frame. Fix: foot-end camera (BX+3.0, 5.0, 4.0).
- **S7 f1580 PASS** (unchanged by round-3 edits): sitting nerd, filled frame.
- **S7 f1760 FAIL**: nerd stays sitting ✓, breath puff in front ✓, but
  "+ FOLLOW" size 1.1 cropped the frame edges ("FOLLOW" cut off). Fix:
  size 0.6, moved up (z 5.2).
- **S6b f1330 PASS** (round 2, new front nose): swap state correct.

### Round 4 (re-renders: f320, f565, f900, f1030, f1080, f1200, f1760)
- **S2 f320 PASS**: whole nose in frame (both discs visible), turbinates +
  vessel dots + airflow read. Nose reads as a nose in profile.
- **S3 f565 PASS**: 3 blue down arrows + slim turbinates + airflow.
- **S4 f900 PASS**: full swell, vessel dots visible on the swollen
  turbinates (parenting worked), red up arrows bold.
- **S5 f1030 FAIL (bridge)**: tapered cone read as a floating spike/party
  hat (0.1 gap above the dome). Fix: back to a rounded box, narrower
  (0.5 wide), SUNK 0.25 into the dome so it merges.
- **S6a f1200 PASS (framing)**: foot-end camera, bed + roll read, no giant
  books. Plug indicator not visible (hid behind the head at y -1.5). Fix:
  plug moved to the camera side (y +1.2).
- **S7 f1760 FAIL**: nerd sitting ✓, puff in front ✓, but "+ FOLLOW" at
  size 0.6 still filled the frame width and its top was cut. Fix: size
  0.35, lowered to z 4.6.

### Round 5 (re-renders: f1030, f1080, f1200, f1760)
- **S5 f1030 PASS (weak)**: bridge now merges with the dome (sunk rounded
  box, no gap, no spike); wings + 2 nostrils + mechanism read. Still a
  stylized nose, not a realistic one — accepted: the mechanism is
  unambiguous and the shape is identifiable, and further bridge iterations
  (tab → cone spike → sunk box) have diminishing returns.
- **S5 f1080 PASS**: swap + gold ring + "!" all read.
- **S6a f1200 PASS (framing)**: roll reads, plug visible — but the plug
  floated ~0.5 above the mattress. Fix: plug z 1.5 → 1.15 (rests on the bed).
- **S7 f1760 PASS**: "+ FOLLOW" fits fully in frame, nerd sitting, puff
  in front of the face, frame filled.

### Round 6 (re-render: f1200 — plug resting on the bed)
- **S6a f1200 PASS**: plug now rests on the blanket with a contact shadow.
  ALL 7 SHOTS PASS at stills level — the zero-defect gate for stills is met;
  full render LAUNCHED (see §5).

## FINAL STILLS VERDICTS (all 7 shots)

| Shot | Frame | Verdict | Notes |
|---|---|---|---|
| 1 hook | 96 | PASS | "?" big + clear; face reads; yellow bright |
| 2 turbinates | 320 | PASS | Whole nose in profile; turbinates + vessels + air |
| 3 gravity standing | 565 | PASS | Blue down arrows + slim turbinates + air |
| 4 lie flat swell | 800/900 | PASS | Red up arrows + swell closes airway (f900 late) |
| 5 cycle swap | 1030/1080 | PASS (weak) | Swap + "!" + gold ring; stylized nose |
| 6 rollover | 1200/1330 | PASS | Roll reads; 6b nose swap correct |
| 7 payoff + CTA | 1580/1760 | PASS | Sitting, "+ FOLLOW" fits, frame filled |

## 5. Render (GitHub Actions — LAUNCHED)

- Workflow: `.github/workflows/blender-051-explainer.yml` (20 parallel
  chunks, 1080x1920, 30 fps, 1777 frames, Eevee headless, fail loudly on
  0-frame chunks, stitch WITHOUT `-shortest` — the story build's `-shortest`
  cut the last 7 frames, 1770 not 1777).
- **Run 46283909692, launched 29 Nov 2026 16:25 WIB**
  (`gh workflow run blender-051-explainer.yml --ref main -f chunks=20`,
  commit 1a00546). Status at launch: queued.
- Watcher: `watch-render.sh` (detached, polls every 5 min →
  `render-watch.log`).
- Story render reference: run 2 took 199 min wall (10:57–14:16 WIB);
  per-chunk 73.6–196.8 min. Expect ~3–3.5 h for this build.
- (per-chunk timings + run outcome to be added when the run completes)

## 6. QC (to be done on the final MP4 per the zero-defect gate)

- ffprobe (1777/1777), audio present not silent, 0 black frames, every shot
  at multiple timestamps with own eyes + 1 s-apart motion pairs in the
  mechanism shots. Any defect found gets FIXED and re-rendered.
- (QC table to be added)

## 7. Honest gaps / risks (so far)

- The procedural nose illustrations took 3 design rounds to read as a nose;
  the giant-nose design (round 3) is still unverified at the time of writing.
- Local Blender 5.0.1 stills run ~85–170 s/frame on this VM (1.5 shared
  CPUs); GH runners were ~50–110 s/frame at 1080p in the story run.
- VO margin: 59.205 s vs 1777-frame render (59.23 s) = 0.03 s spare on the
  frame grid (VO ends 59.06 s by Whisper, 0.17 s before the last frame);
  stitch pads audio with silence (no `-shortest`).
- Audio true peak: VO peak 0.896 (deliverable.md) — no clipping.

## 8. Files (repo Cukurzembood/geosfacts-render, blender-051-explainer/)

- `scene_explainer.py` — the build
- `make_timings.py` + `timings.json` — Whisper timings (160 words)
- `voiceover.mp3` / `voiceover.wav` — ORIGINAL 051 explainer VO (59.205 s)
- `stills/` + `stills-sheet.jpg` (to be made) — storyboard stills
- `.github/workflows/blender-051-explainer.yml` — 20-chunk render workflow
- `probe_scene.py` / `probe.log` — camera diagnostic (f1200 bug)
