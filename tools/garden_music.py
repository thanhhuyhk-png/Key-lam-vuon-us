"""Nhạc nền acoustic ấm cho Garden US — chống lặp bài liên tiếp qua các tập & chống lặp 4 ô nhịp.

Usage:
    python tools/garden_music.py make scripts/<video>/build/music.wav [--seed 109] [--dur 64] [--style auto]
    python tools/garden_music.py mix scripts/<video>/build/final.mp4 <music_file> [--vol 0.09] [--start 0] [--end 60] [--fade 4]

Tính năng mới (v2, 2026-12-15):
- 6 phong cách hòa âm khác nhau (porch_c, winter_d, sunroom_f, orchard_a, cottage_eb, meadow_g),
  mỗi bản có cấu trúc 16 ô nhịp A -> B -> Bridge -> Outro (không lặp vòng 4 hợp âm nhàm chán).
- Tự động ghi lịch sử vào _LIBRARY/music/used-history.json để KHÔNG BAO GIỜ lặp cùng bài/kiểu nhạc
  ở 2 tập liên tiếp.
- Hỗ trợ trộn trực tiếp track studio Suno từ _LIBRARY/music/ kèm fade-in 1.2s + fade-out mượt.
"""
import argparse
import datetime
import json
import pathlib
import subprocess
import sys

import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, lfilter

SR = 44100
HISTORY = pathlib.Path(r"D:\0002-Team A Nam\_LIBRARY\music\used-history.json")

# 6 bộ hòa âm 16 ô nhịp (A: 4 bar, B: 4 bar, Bridge: 4 bar, A'+Outro: 4 bar) — khác tone, khác BPM, khác tiết tấu
STYLES = {
    "porch_c": {
        "bpm": 74,
        "pattern": [0, 1, 2, 3, 1, 3, 2, 1],
        "prog": [
            (48, [60, 64, 67]), (45, [60, 64, 69]), (41, [57, 60, 65]), (43, [59, 62, 67]),
            (48, [60, 64, 71]), (40, [59, 64, 67]), (41, [57, 60, 65]), (43, [59, 62, 69]),
            (45, [60, 64, 69]), (41, [57, 60, 67]), (48, [60, 64, 67]), (43, [59, 62, 67]),
            (41, [57, 60, 65]), (43, [59, 62, 67]), (48, [60, 64, 67]), (48, [60, 64, 72]),
        ],
    },
    "winter_d": {
        "bpm": 68,
        "pattern": [0, 2, 1, 3, 2, 3, 1, 2],
        "prog": [
            (38, [57, 62, 66]), (47, [59, 62, 66]), (43, [59, 62, 67]), (45, [57, 61, 64]),
            (38, [57, 62, 69]), (42, [57, 61, 66]), (43, [59, 62, 67]), (45, [57, 62, 64]),
            (47, [59, 62, 66]), (43, [59, 62, 67]), (38, [57, 62, 66]), (45, [57, 61, 64]),
            (43, [59, 62, 67]), (45, [57, 61, 64]), (38, [57, 62, 66]), (38, [57, 62, 69]),
        ],
    },
    "sunroom_f": {
        "bpm": 76,
        "pattern": [0, 1, 3, 2, 1, 2, 3, 2],
        "prog": [
            (41, [57, 60, 65]), (48, [60, 64, 67]), (46, [58, 62, 65]), (41, [57, 60, 65]),
            (50, [62, 65, 69]), (45, [57, 60, 64]), (46, [58, 62, 65]), (48, [60, 64, 67]),
            (46, [58, 62, 65]), (48, [60, 64, 67]), (45, [57, 60, 64]), (50, [62, 65, 69]),
            (46, [58, 62, 65]), (48, [60, 65, 67]), (41, [57, 60, 65]), (41, [57, 60, 69]),
        ],
    },
    "orchard_a": {
        "bpm": 70,
        "pattern": [0, 1, 2, 1, 3, 2, 1, 3],
        "prog": [
            (45, [61, 64, 69]), (40, [59, 64, 68]), (42, [61, 66, 69]), (38, [57, 62, 66]),
            (45, [61, 64, 71]), (42, [61, 66, 69]), (38, [57, 62, 66]), (40, [59, 64, 68]),
            (38, [57, 62, 66]), (45, [61, 64, 69]), (42, [61, 66, 69]), (40, [59, 64, 68]),
            (38, [57, 62, 66]), (40, [59, 64, 68]), (45, [61, 64, 69]), (45, [61, 64, 73]),
        ],
    },
    "cottage_eb": {
        "bpm": 66,
        "pattern": [0, 2, 3, 1, 2, 1, 3, 2],
        "prog": [
            (39, [58, 63, 67]), (46, [58, 62, 65]), (48, [60, 63, 67]), (44, [56, 60, 63]),
            (39, [58, 63, 70]), (43, [58, 62, 67]), (44, [56, 60, 63]), (46, [58, 62, 65]),
            (48, [60, 63, 67]), (44, [56, 60, 63]), (39, [58, 63, 67]), (46, [58, 62, 65]),
            (44, [56, 60, 63]), (46, [58, 63, 65]), (39, [58, 63, 67]), (39, [58, 63, 70]),
        ],
    },
    "meadow_g": {
        "bpm": 72,
        "pattern": [0, 1, 2, 3, 2, 1, 3, 2],
        "prog": [
            (43, [59, 62, 67]), (38, [57, 62, 66]), (40, [59, 64, 67]), (36, [60, 64, 67]),
            (43, [59, 62, 71]), (47, [59, 62, 66]), (36, [60, 64, 67]), (38, [57, 62, 66]),
            (40, [59, 64, 67]), (36, [60, 64, 67]), (43, [59, 62, 67]), (38, [57, 62, 66]),
            (36, [60, 64, 67]), (38, [57, 62, 66]), (43, [59, 62, 67]), (43, [59, 62, 71]),
        ],
    },
}


def load_history():
    if HISTORY.exists():
        try:
            return json.loads(HISTORY.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []


def save_history(entry):
    hist = load_history()
    hist.append(entry)
    HISTORY.parent.mkdir(parents=True, exist_ok=True)
    HISTORY.write_text(json.dumps(hist[-50:], indent=2, ensure_ascii=False), encoding="utf-8")


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def pluck(rng, midi, dur, level):
    n = int(dur * SR)
    p = max(2, int(SR / hz(midi)))
    burst = lfilter([0.5], [1, -0.5], rng.uniform(-1, 1, p))
    y = np.zeros(n)
    y[:p] = burst
    decay = 0.9965 if midi < 50 else 0.9925
    for i in range(p, n):
        y[i] = decay * 0.5 * (y[i - p] + y[i - p - 1])
    return y * level


def felt_note(midi, dur, level=0.14):
    t = np.arange(int(dur * SR)) / SR
    f = hz(midi)
    y = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t) + 0.06 * np.sin(2 * np.pi * 3 * f * t))
    env = np.minimum(1.0, t / 0.04) * np.exp(-t / max(0.6, dur * 0.45))
    return y * env * level


def pad(midi_notes, dur):
    t = np.arange(int(dur * SR)) / SR
    y = sum(np.sin(2 * np.pi * hz(m) * t + i) + 0.25 * np.sin(2 * np.pi * hz(m) * 2.001 * t) for i, m in enumerate(midi_notes))
    env = np.minimum(1, np.minimum(t / 1.4, (dur - t) / 1.4))
    return y * env * 0.018


def add(buf, y, at, pan=0.0):
    i = int(at * SR)
    y = y[: max(0, len(buf) - i)]
    buf[i:i + len(y), 0] += y * (1 - pan) / 2 * 2 ** 0.5
    buf[i:i + len(y), 1] += y * (1 + pan) / 2 * 2 ** 0.5


def pick_style(seed, style):
    if style != "auto":
        return style
    names = list(STYLES.keys())
    hist = load_history()
    last_used = hist[-1].get("track") if hist else None
    cand = [n for n in names if n != last_used]
    return cand[seed % len(cand)]


def make(out, seed, dur, style="auto"):
    chosen = pick_style(seed, style)
    cfg = STYLES[chosen]
    rng = np.random.default_rng(seed)
    eighth = 60 / cfg["bpm"] / 2
    bar = eighth * 8
    buf = np.zeros((int((dur + 4) * SR), 2))
    t, k = 0.0, 0
    while t < dur:
        bass, top = cfg["prog"][k % len(cfg["prog"])]
        add(buf, pad([bass + 12, *top], bar + 1.2), t)
        # Thêm nốt felt piano nhẹ ở nhịp mạnh đoạn B & Bridge (ô 4..11) tạo cao trào ấm, không lặp đều
        bar_pos = k % 16
        if 4 <= bar_pos <= 11:
            add(buf, felt_note(top[-1] + 12, bar * 0.9, 0.11), t + 0.02, pan=0.22 if bar_pos % 2 else -0.22)
        for j, step in enumerate(cfg["pattern"]):
            at = t + j * eighth + rng.normal(0, 0.008)
            vel = rng.uniform(0.76, 1.0)
            if step == 0:
                add(buf, pluck(rng, bass, 3.0, 0.48 * vel), max(0, at))
            else:
                add(buf, pluck(rng, top[step - 1], 2.2, 0.30 * vel), max(0, at), pan=(step - 2) * 0.35)
        t += bar
        k += 1
    n = int(1.8 * SR)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / (0.35 * SR))
    wet = np.stack([fftconvolve(buf[:, c], ir, mode="full")[: len(buf)] for c in range(2)], axis=1)
    y = buf + wet / np.abs(wet).max() * np.abs(buf).max() * 0.25
    y = y[: int(dur * SR)]
    y = y / np.abs(y).max() * 0.85
    wavfile.write(out, SR, (y * 32767).astype(np.int16))
    print(f"{out} ({dur:.0f}s · style={chosen} · {cfg['bpm']} bpm)")


def mix(video, music, vol, end, fade, start=0.0, allow_repeat=False, outro=0.0, outro_vol=0.07, outro_start=72.0):
    v = pathlib.Path(video)
    m = pathlib.Path(music)
    ep_name = v.parent.parent.name if v.parent.name == "build" else v.parent.name
    track_id = m.name
    hist = load_history()
    if hist and not allow_repeat:
        prev = hist[-1]
        if prev.get("episode") != ep_name and prev.get("track") == track_id:
            print(f"CẢNH BÁO: '{track_id}' vừa dùng ở tập trước ({prev.get('episode')}) — đổi bài khác hoặc thêm --allow-repeat!", file=sys.stderr)
            sys.exit(2)
    out = v.with_name(v.stem + "-music.mp4")
    dur = end
    if outro > 0:
        vdur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)], text=True
        ).strip())
        mdur = float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(m)], text=True
        ).strip())
        o_start = outro_start if mdur >= outro_start + outro else 0.0
        o_delay_ms = max(0, int((vdur - outro) * 1000))
        fc = (
            f"[1:a]asplit=2[m1][m2];"
            f"[m1]atrim=start={start}:duration={dur},asetpts=PTS-STARTPTS,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11,equalizer=f=1800:t=q:w=1.2:g=-3,lowpass=f=9000,aresample=48000,"
            f"afade=t=in:st=0:d=1.2,afade=t=out:st={max(0, dur - fade)}:d={fade},volume={vol}[intro];"
            f"[m2]atrim=start={o_start}:duration={outro},asetpts=PTS-STARTPTS,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11,equalizer=f=1800:t=q:w=1.2:g=-3,lowpass=f=9000,aresample=48000,"
            f"afade=t=in:st=0:d=3.0,afade=t=out:st={max(0, outro - 3.5)}:d=3.5,volume={outro_vol},"
            f"adelay={o_delay_ms}|{o_delay_ms}[outro];"
            f"[0:a][intro][outro]amix=inputs=3:duration=first:normalize=0,alimiter=limit=-1.2dB:level=false[a]"
        )
    else:
        fc = (
            f"[1:a]atrim=start={start}:duration={dur},asetpts=PTS-STARTPTS,"
            f"loudnorm=I=-14:TP=-1.5:LRA=11,equalizer=f=1800:t=q:w=1.2:g=-3,lowpass=f=9000,aresample=48000,"
            f"afade=t=in:st=0:d=1.2,afade=t=out:st={max(0, dur - fade)}:d={fade},"
            f"volume={vol}[m];"
            f"[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=-1.2dB:level=false[a]"
        )
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v), "-i", str(m), "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)],
                       capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if r.returncode:
        sys.exit("ffmpeg lỗi: " + r.stderr[-600:])
    save_history({
        "date": datetime.date.today().isoformat(),
        "episode": ep_name,
        "track": track_id,
        "path": str(m),
        "start": start,
        "end": end,
        "vol": vol,
        "outro": outro,
    })
    print(f"{out} (track={track_id}, intro=0-{end:.0f}s@{vol}" + (f", outro=last {outro:.0f}s@{outro_vol})" if outro > 0 else ")"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["make", "mix"])
    ap.add_argument("a")
    ap.add_argument("b", nargs="?")
    ap.add_argument("--seed", type=int, default=93)
    ap.add_argument("--dur", type=float, default=62.0)
    ap.add_argument("--style", default="auto", choices=["auto", *STYLES.keys()])
    ap.add_argument("--vol", type=float, default=0.09)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float, default=60.0)
    ap.add_argument("--fade", type=float, default=4.0)
    ap.add_argument("--outro", type=float, default=0.0)
    ap.add_argument("--outro-vol", type=float, default=0.07)
    ap.add_argument("--outro-start", type=float, default=72.0)
    ap.add_argument("--allow-repeat", action="store_true")
    x = ap.parse_args()
    if x.cmd == "make":
        make(x.a, x.seed, x.dur, x.style)
    else:
        mix(x.a, x.b, x.vol, x.end, x.fade, x.start, x.allow_repeat, x.outro, x.outro_vol, x.outro_start)
