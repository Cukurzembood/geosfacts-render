#!/usr/bin/env python3
"""Synthesize SFX for the 050 explainer (no copyrighted audio).
whoosh.wav: 0.6s filtered-noise sweep (cutoff 400 -> 4000 Hz), peak -12 dBFS.
pop.wav: 0.07s sine burst 1200 -> 600 Hz, exp decay, peak -12 dBFS.
48 kHz stereo 16-bit WAV. Run once: python3 sfx_make.py (writes sfx/whoosh.wav, sfx/pop.wav)
"""
import os
import numpy as np

SR = 48000
PEAK = 10 ** (-12 / 20)  # -12 dBFS (was -18: mix test showed -18 masked by VO)
os.makedirs("sfx", exist_ok=True)

def write_wav(path, sig):
    # sig: float stereo (N, 2) in [-1, 1]
    sig = np.clip(sig, -1.0, 1.0)
    pcm = (sig * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"wrote {path}: {len(sig)/SR:.3f}s peak {np.abs(sig).max():.3f}")

def stereo(mono):
    return np.stack([mono, mono], axis=1)

# --- whoosh: white noise through a time-varying one-pole lowpass ---
rng = np.random.default_rng(7)
n = int(0.6 * SR)
x = rng.standard_normal(n)
# cutoff sweep 400 -> 4000 Hz (exponential)
t = np.arange(n) / SR
fcut = 400 * (10 ** (t / 0.6))  # 400 -> 4000
a = 1.0 - np.exp(-2 * np.pi * fcut / SR)
y = np.zeros(n)
for i in range(1, n):
    y[i] = y[i-1] + a[i] * (x[i] - y[i-1])
# raised-cosine-ish envelope: fast attack, smooth decay
env = np.sin(np.pi * np.clip(t / 0.6, 0, 1)) ** 1.5
env[: int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))
whoosh = y * env
whoosh /= np.abs(whoosh).max() / PEAK
write_wav("sfx/whoosh.wav", stereo(whoosh))

# --- pop: sine burst, pitch 1200 -> 600 Hz, exp decay ---
n = int(0.07 * SR)
t = np.arange(n) / SR
f = 1200 - (600 * t / 0.07)
phase = 2 * np.pi * np.cumsum(f) / SR
pop = np.sin(phase) * np.exp(-t / 0.018)
pop /= np.abs(pop).max() / PEAK
write_wav("sfx/pop.wav", stereo(pop))
print("SFX OK")
