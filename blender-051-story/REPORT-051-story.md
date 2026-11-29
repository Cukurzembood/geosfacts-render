# REPORT — 051 STORYTELLING, full Blender build (in progress)

**Status (29 Nov 2026 ~17:25 WIB): VO FIXED, render-ready, render NOT launched yet.**
The parent's 17:20 WIB urgent fix is done: final VO is **59.02s** (≤59.23s),
timings.json covers frames 1–1777, scene_story.py is written and syntax-checked.
Next steps from the original build order: storyboard stills (verify with own
eyes) → workflow `.github/workflows/blender-051-story.yml` → 20-chunk render
→ stitch → QC.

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
