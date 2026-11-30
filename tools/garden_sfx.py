"""Tạo tiếng nền + foley cho _LIBRARY/sfx (không tải gì, tổng hợp tại chỗ + vài âm từ kho earshot đã render ở _src/).

python -X utf8 tools/garden_sfx.py
Tiếng nền: vòng lặp 40 s liền mạch (garden_cut lặp bằng -stream_loop, trộn ở volume 0.12).
Foley: phát ở volume 0.45, đầu cảnh. Mọi tệp chuẩn hoá đỉnh, xuất mp3 192k.
"""
import pathlib
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SFX = pathlib.Path(r"D:\0002-Team A Nam\_LIBRARY\sfx")
SRC = SFX / "_src"
SR = 48000
rng = np.random.default_rng(103)


def bp(x, lo, hi, order=4):
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos") if lo else butter(order, hi, btype="low", fs=SR, output="sos")
    return sosfilt(sos, x)


def norm(x, peak_db):
    return x / (np.abs(x).max() + 1e-9) * 10 ** (peak_db / 20)


def loopable(x, xf=2.0):
    """Đuôi hoà vào đầu → lặp không giật."""
    n = int(xf * SR)
    w = np.linspace(0, 1, n)
    head, tail = x[:n].copy(), x[-n:]
    x = x[n:].copy()
    x[-n:] = tail * (1 - w) + head * w
    return x


def room(dur):
    """Phòng bếp yên: nền nâu rất trầm + tủ lạnh Mỹ 60 Hz + chút không khí."""
    n = int(dur * SR)
    brown = np.cumsum(rng.standard_normal(n))
    brown = bp(brown - np.convolve(brown, np.ones(4800) / 4800, "same"), 30, 400)
    t = np.arange(n) / SR
    hum = 0.12 * np.sin(2 * np.pi * 60 * t) + 0.05 * np.sin(2 * np.pi * 120 * t) + 0.02 * np.sin(2 * np.pi * 180 * t)
    hum *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.05 * t)
    air = bp(rng.standard_normal(n), 2000, 8000) * 0.05
    return norm(brown, -20) + norm(hum, -30) + air * 0.2


def wind(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = 0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t + 1) * np.sin(2 * np.pi * 0.023 * t)
    return norm(bp(rng.standard_normal(n), 150, 900) * np.clip(env, 0.05, 1) ** 2, -22)


def rain(dur):
    n = int(dur * SR)
    bed = bp(rng.standard_normal(n), 800, 6000) * 0.3
    drops = np.zeros(n)
    for i in rng.integers(0, n - 2000, int(dur * 40)):
        drops[i:i + 400] += rng.uniform(0.2, 1) * np.exp(-np.arange(400) / 60) * rng.standard_normal(400)
    return norm(bed + bp(drops, 1500, 7000), -24)


def birds(dur):
    n = int(dur * SR)
    out = np.zeros(n)
    t0 = 1.5
    while t0 < dur - 2:
        f0 = rng.uniform(2600, 4200)
        for k in range(rng.integers(2, 5)):
            m = int(0.09 * SR)
            tt = np.arange(m) / SR
            f = f0 * (1 + 0.25 * np.sin(np.pi * tt / 0.09))
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / 0.09) ** 2
            i = int((t0 + k * 0.13) * SR)
            if i + m < n:
                out[i:i + m] += s * rng.uniform(0.4, 1)
        t0 += rng.uniform(3, 8)
    return norm(bp(out, 1500, 8000), -30)


def foley_pencil():
    d = 1.2
    n = int(d * SR)
    t = np.arange(n) / SR
    strokes = (np.sin(2 * np.pi * 5.5 * t) > -0.2).astype(float)
    grain = bp(rng.standard_normal(n), 1800, 6500) * (0.6 + 0.4 * rng.random(n))
    env = np.convolve(strokes, np.ones(400) / 400, "same") * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.1)
    return norm(grain * env, -8)


def foley_pour():
    d = 1.6
    n = int(d * SR)
    t = np.arange(n) / SR
    stream = bp(rng.standard_normal(n), 300, 3500) * np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.3)
    bub = np.zeros(n)
    for i in rng.integers(int(0.1 * SR), n - 3000, 70):
        m = int(rng.uniform(0.01, 0.03) * SR)
        f = rng.uniform(500, 1800)
        tt = np.arange(m) / SR
        bub[i:i + m] += np.sin(2 * np.pi * f * (1 + 4 * tt) * tt) * np.exp(-tt / 0.008)
    return norm(0.5 * stream + bub, -8)


def foley_soil():
    d = 1.1
    n = int(d * SR)
    out = np.zeros(n)
    for i in rng.integers(0, n - 800, 260):
        m = rng.integers(200, 700)
        out[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (m / 4)) * rng.uniform(0.2, 1)
    t = np.arange(n) / SR
    return norm(bp(out, 120, 2500) * np.sin(np.pi * t / d) ** 0.5, -8)


def load(name):
    sr, x = wavfile.read(SRC / name)
    x = x.astype(np.float64)
    return x if x.ndim == 1 else x.mean(axis=1)


def place(parts, dur):
    out = np.zeros(int(dur * SR))
    for x, at in parts:
        i = int(at * SR)
        out[i:i + len(x)] += x[: len(out) - i]
    return out


def save(name, x, peak_db=-3):
    x = norm(x, peak_db)
    wav = SRC / (name + ".wav")
    wavfile.write(wav, SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-c:a", "libmp3lame", "-b:a", "192k", str(SFX / (name + ".mp3"))], check=True)
    print(name, f"{len(x) / SR:.1f}s")


if __name__ == "__main__":
    D = 42
    base = room(D)
    save("amb_kitchen_winter", loopable(base + wind(D)), -14)
    save("amb_kitchen_fall", loopable(room(D) + rain(D)), -14)
    save("amb_kitchen_spring", loopable(room(D) + birds(D)), -14)
    save("foley_pencil", foley_pencil(), -6)
    save("foley_pour", foley_pour(), -6)
    save("foley_soil", foley_soil(), -6)
    g = load("foley_glass_a.wav")
    save("foley_glass", place([(g, 0.0), (g * 0.6, 0.11)], 0.4), -4)
    save("foley_paper", load("foley_paper.wav"), -6)
    save("foley_snap", load("foley_snap.wav"), -4)
    sn, dk = load("foley_scissors_snip.wav"), load("foley_scissors_desk.wav")
    save("foley_scissors_table", place([(sn, 0.0), (sn * 0.8, 0.18), (dk, 0.45)], 0.8), -4)
