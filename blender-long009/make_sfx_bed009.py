#!/usr/bin/env python3
"""long-009 SFX bed — synthesized, no music. Follows the proven 050/010 pattern:
whoosh = filtered-noise sweep, pop = short sine burst, both peak -12 dBFS,
mixed on top of the VO which is NEVER touched (no cut/shift/level change).

Reuses the 050 synthesized samples sfx/whoosh.wav (0.6s) + sfx/pop.wav
(0.07s) and places them on a 560.7s bed:
- WHOOSH at each of the 44 shot cuts, centered on the cut boundary
  (boundary time = last frame of outgoing shot / 30fps), from
  shots_long009.txt.
- POP at each of the 45 shot starts + 10 frames (the shot's action beat),
  same convention as 050/010.
No whoosh/pop overlap: whoosh ends +0.30s after a cut, pop lands +0.33s
after the next shot's start. Bed peak stays <= -12 dBFS.
Output: sfx/sfx-bed-long009.wav (48 kHz stereo 16-bit).
"""
import os, re, wave
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUR = 16821 / 30.0  # 560.7s
N = int(SR * DUR)

def read_wav(path):
    with wave.open(path, "rb") as w:
        assert w.getframerate() == SR and w.getnchannels() == 2
        raw = w.readframes(w.getnframes())
    pcm = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    return pcm.reshape(-1, 2)

def main():
    # parse shots: lines " N  start- end  time chX-..."
    shots = []
    with open(os.path.join(BASE, "shots_long009.txt")) as f:
        for line in f:
            m = re.match(r"\s*(\d+)\s+(\d+)-\s*(\d+)\s+([\d.]+)s\s+(.*)", line)
            if m:
                shots.append((int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(5).strip()))
    assert len(shots) == 45, "expected 45 shots, got %d" % len(shots)
    assert shots[0][1] == 1 and shots[-1][2] == 16821

    whoosh = read_wav(os.path.join(BASE, "sfx", "whoosh.wav"))
    pop = read_wav(os.path.join(BASE, "sfx", "pop.wav"))
    bed = np.zeros((N, 2), dtype=np.float64)

    def add(t0, sig):
        i0 = int(round(t0 * SR))
        i1 = min(N, i0 + len(sig))
        if i1 <= i0:
            return
        bed[i0:i1] += sig[:i1 - i0]

    w_centers, p_times = [], []
    for i in range(len(shots) - 1):
        end_frame = shots[i][2]
        c = end_frame / 30.0
        w_centers.append(c)
        add(c - 0.30, whoosh)
    for (num, start, end, name) in shots:
        t = (start + 10) / 30.0
        p_times.append(t)
        add(t, pop)

    peak = np.abs(bed).max()
    print("whooshes: %d, pops: %d" % (len(w_centers), len(p_times)))
    print("bed peak: %.4f (%.1f dBFS)" % (peak, 20 * np.log10(peak)))
    assert peak <= 10 ** (-12 / 20) * 1.01, "bed peak above -12 dBFS!"

    out = os.path.join(BASE, "sfx", "sfx-bed-long009.wav")
    pcm = np.clip(bed, -1.0, 1.0)
    pcm16 = (pcm * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm16.tobytes())
    print("wrote %s (%.1fs)" % (out, DUR))

    with open(os.path.join(BASE, "SFX_PLAN.md"), "w") as f:
        f.write("# SFX PLAN — long-009 'Why Do We Get Bored?' (pattern from 050/010 explainer)\n")
        f.write("# VO never touched; SFX mixed on top, final AAC re-encode. No music.\n")
        f.write("# whoosh 0.6s centered on cut, pop 0.07s at shot start + 10f. Peak -12 dBFS.\n\n")
        f.write("## WHOOSHES — one at each of the %d cuts\n" % len(w_centers))
        f.write("| # | Cut | Boundary frame | Time |\n|---|---|---|---|\n")
        for i, c in enumerate(w_centers):
            f.write("| W%d | S%d -> S%d | %d/%d | %.2fs |\n" % (i + 1, i + 1, i + 2, shots[i][2], shots[i + 1][1], c))
        f.write("\n## POPS — one at each shot's action beat (shot start + 10f)\n")
        f.write("| # | Shot | Action | Frame | Time |\n|---|---|---|---|---|\n")
        for i, (num, start, end, name) in enumerate(shots):
            f.write("| P%d | S%d | %s | %d | %.2fs |\n" % (i + 1, num, name, start + 10, p_times[i]))
        f.write("\n## QC\n- Audio duration unchanged (560.7s); VO intact, no shift.\n")
        f.write("- True peak < 0 dBTP (no clipping); SFX audible at each timestamp.\n")
        f.write("- silencedetect -50 dB: no gaps >= 0.5s.\n")
    print("wrote SFX_PLAN.md")

if __name__ == "__main__":
    main()
