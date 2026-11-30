# SFX PLAN — 050 explainer (Shanty order 30 Nov 09:23 WIB, Version Six lesson)
# Mix in POST with ffmpeg AFTER the GH render + stitch download. VO track
# is NEVER touched: no cut/shift/level change to the narration; SFX is an
# extra track mixed on top, final re-encode AAC. No music.
# SFX synthesized with ffmpeg (no copyrighted audio): whoosh = filtered
# noise sweep; pop = short sine burst. Levels: SFX peak -12 dBFS (raised
# from -18: mix test 30 Nov showed -18 masked by the VO, +6 dB at -12
# lifts a quiet window +5.9 dB mean, clearly audible, still below VO
# peaks; full-file mean/max unchanged, no clipping). No music.

## WHOOSHES — one at each of the 6 cuts (centered on the cut boundary)
| # | Cut | Boundary frame | Time |
|---|---|---|---|
| W1 | S1 -> S2 | 221/222 | 7.37s |
| W2 | S2 -> S3 | 452/453 | 15.07s |
| W3 | S3 -> S4 | 730/731 | 24.33s |
| W4 | S4 -> S5 | 884/885 | 29.47s |
| W5 | S5 -> S6 | 1076/1077 | 35.87s |
| W6 | S6 -> S7 | 1343/1344 | 44.77s |

## POPS — one at each shot's key action beat
| # | Shot | Action | Frame | Time |
|---|---|---|---|---|
| P1 | S1 | "?" pops (word "dry") | 152 | 5.07s |
| P2 | S2 | taps start flowing (shot start + 10f) | 232 | 7.73s |
| P3 | S3 | fight-or-flight switch flips (word "nervous") | 551 | 18.37s |
| P4 | S4 | tongue sticks to roof (shot start) | 731 | 24.37s |
| P5 | S5 | first wind gust (shot start + 15f) | 900 | 30.00s |
| P6 | S6 | "!" pops (word "tell") | 1278 | 42.60s |
| P7 | S7 | taps flow watery again (shot start + 10f) | 1354 | 45.13s |
| P8 | S7 | "+ FOLLOW" pops (word "watch") | 1639 | 54.63s |

## QC (after mix, part of final QC)
- Audio duration unchanged (57.959s + stitch padding); VO intact (compare
  VO waveform/level before/after; no shift).
- True peak < 0 dBTP (no clipping); loudnorm sane.
- SFX audible at each listed timestamp (level check around each time).
- silencedetect -50 dB: no gaps >= 0.5s (video never silent).
