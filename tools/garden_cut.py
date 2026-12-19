"""Chia shot theo SRT thật và ghép video Garden US từ video-map.json, không cần CapCut.

Usage:
    python tools/garden_cut.py plan   scripts/<video>/video-map.json --ai-dir <thư mục clip AI>
    python tools/garden_cut.py render scripts/<video>/video-map.json --from 0 --to 60      -> build/preview.mp4
    python tools/garden_cut.py render scripts/<video>/video-map.json                       -> build/final.mp4

plan: khớp câu mở với voice.srt, chia shot theo hợp đồng nhịp, gán clip của chính cảnh trước, ghi footage/shotlist.csv.
Hết clip của cảnh thì mượn theo nhóm chủ đề; cột fallback: 0 đúng cảnh · 1 cùng chủ đề · 2 chủ đề gần · 3 chưa có hình.
Hợp đồng: 0–1′ shot ≤3,0s (TB ≤2,2) · 1–3′ ≤4,0s (TB ≤3,0) · sau 3′ ≤4,0s (TB ≤3,5); một file ≤2 lần toàn video, không lặp trong 60s.
Chữ: Impact vàng (từ khóa), thẻ nguồn nền tối ở trên giữa, mỗi chữ có woosh. Giọng chuẩn -14 LUFS. Nhạc nền trộn sau bằng tools/garden_music.py.
Nâng cấp 30/11/2026 (references/garden-doc-visual-bible.md): có voice/voice.words.json (tools/eleven_voice.py) thì dùng mốc thật từng từ thay vì chia đều trong câu SRT;
áp look màu theo trường "look" của cảnh (mặc định "look" ở đầu map, bộ lọc trong tools/garden_look.py); trộn tiếng nền "amb" và foley "foley" từ _LIBRARY/sfx.
"""
import argparse
import concurrent.futures
import csv
import difflib
import json
import pathlib
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import garden_cards
import garden_remotion
from garden_look import LOOKS

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H, FPS = 1920, 1080, 24  # 24 = fps gốc của clip Muse/Veo. Đổi 24→30 bằng fps= nhân đôi mỗi khung thứ 5 → giật 6 Hz (sửa 02/12/2026, video 105).
KENBURNS = False  # Ken Burns (zoom 6% + lia xen kẽ trái/phải mỗi shot) mặc định TẮT: clip AI đã có chuyển động, lia ngược chiều mỗi lần cắt làm nhịp hình lắc lư.
FONT = "C:/Windows/Fonts/"
YEL, WHITE = (255, 194, 26), (247, 245, 239)
# Nhóm chủ đề: hết clip của cảnh thì mượn clip cùng nhóm để hình vẫn đúng nghĩa; nhóm "pots" và "pepper" là lớp cuối.
TOPICS = {"pepper": "01 02 13 15 25 27 43 55 57 92 94 96 98 20 22", "frost": "03 83 84 87 60 40 06", "door": "07 36 54 67 73 04",
          "pest": "08 71 75 74 82 79 78 76 80", "roots": "09 23 68 69 70 34 81 11", "pots": "21 35 42 05 10 66 95 24 25 29 85 30 12",
          "prune": "33 37 44 45 48 53 65 47 46", "rest": "26 39 41 49 31 38", "light": "28 56 59 72 16 58 61 17",
          "water": "50 51", "seedling": "18 19 86 52 90 91", "flower": "62 64 63 97"}
TOPIC_OF = {sid: k for k, v in TOPICS.items() for sid in v.split()}
FALLBACK_ORDER = {"rest": ["light", "pots"], "water": ["pots", "rest"], "flower": ["pepper", "light"], "door": ["pots", "rest"], "frost": ["light", "pepper"]}
GCARD_MAX = 7.0
WOOSH = ROOT / "_LIBRARY" / "sfx" / "woosh.mp3"
SFX = ROOT / "_LIBRARY" / "sfx"


def norm(s):
    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))


def ts(x):
    h, m, r = x.split(":")
    s, ms = r.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def parse_srt(path):
    cues = []
    for b in re.split(r"\n\s*\n", pathlib.Path(path).read_text(encoding="utf-8-sig").strip()):
        ls = b.splitlines()
        i = next((k for k, l in enumerate(ls) if "-->" in l), None)
        if i is None:
            continue
        a, e = [ts(x.strip()) for x in ls[i].split("-->")]
        cues.append((a, e, " ".join(ls[i + 1:])))
    return cues


def word_times(cues):
    out = []
    for a, e, t in cues:
        ws = norm(t)
        for k, w in enumerate(ws):
            out.append((w, a + (e - a) * k / max(len(ws), 1)))
    return out


def probe(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip()
    return float(o or 0)


def limits(t):
    return (2.2, 3.0) if t < 60 else (3.0, 4.0) if t < 180 else (3.5, 4.0)


def scene_times(m, tts, cues, words_json=None):
    if words_json and pathlib.Path(words_json).exists():
        W = json.loads(pathlib.Path(words_json).read_text(encoding="utf-8"))["words"]
        wt = [(x, w["s"]) for w in W for x in norm(w["w"])]
    else:
        wt = word_times(cues)
    src, dst = norm(tts), [w for w, _ in wt]
    mapping = {}
    for tag, a, b, c, d in difflib.SequenceMatcher(None, src, dst, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(b - a):
                mapping[a + k] = c + k
    low = tts
    for s in m["scenes"]:
        i = low.find(s["a"])
        idx = len(norm(low[:i]))
        while idx not in mapping and idx < len(src):
            idx += 1
        s["start"] = wt[mapping[idx]][1] if idx in mapping else None
    end = cues[-1][1]
    for a, b in zip(m["scenes"], m["scenes"][1:] + [None]):
        a["end"] = b["start"] if b else end
    m["scenes"][0]["start"] = 0.0


def cmd_plan(a):
    p = pathlib.Path(a.map)
    m = json.loads(p.read_text(encoding="utf-8"))
    tts = (p.parent / m["script"]).read_text(encoding="utf-8").split("## TTS SCRIPT", 1)[1].strip()
    cues = parse_srt(p.parent / "voice" / "voice.srt")
    scene_times(m, tts, cues, p.parent / "voice" / "voice.words.json")
    res = {}
    for r in csv.DictReader(open(p.parent / "footage" / "picks-resolved.csv", encoding="utf-8-sig")):
        res.setdefault(r["scene"], []).append(r["file"])
    ai = pathlib.Path(a.ai_dir)
    durs, uses, last, pos, lastend = {}, {}, {}, {}, {}
    pool = {}
    for s in m["scenes"]:
        # Nhiều clip AI mỗi cảnh: "files" (cảnh V) và "extra_ai" (bù cho cảnh S) — chỉ nhận file đã có trên đĩa.
        if s["t"] == "S":
            pool[s["id"]] = res.get(s["id"], []) + [str(ai / f) for f in s.get("extra_ai", []) if (ai / f).exists()]
        elif s["t"] == "V":
            fs = s.get("files") or [s.get("file") or s["id"] + ".mp4"]
            # Không còn clip nào trên đĩa (loại QC / hết hạn mức) → để trống cho topic_fallback lấp, không trỏ tệp ma.
            pool[s["id"]] = [str(ai / f) for f in fs if (ai / f).exists()]
    src_scene = {s["id"]: s for s in m["scenes"]}
    trim = {}
    for s in m["scenes"]:
        if s.get("trim"):
            trim[str(ai / (s.get("file") or s["id"] + ".mp4"))] = s["trim"]
    # clip_trim trong map: đoạn dùng được của clip stock, theo tên file (bỏ đoạn lộ mặt, lộ logo).
    for fl in {f for v in pool.values() for f in v}:
        if pathlib.Path(fl).name in m.get("clip_trim", {}):
            trim[fl] = m["clip_trim"][pathlib.Path(fl).name]
    # Nhóm chủ đề: map mới khai "topics": {nhóm: [id cảnh]} (bible 13.3); không có thì dùng bảng cứng của 093.
    if m.get("topics"):
        tps = {k: list(v) for k, v in m["topics"].items()}
        by_topic = {k: [f for sid in v for f in pool.get(sid, [])] for k, v in tps.items()}
        topic_of = {sid: k for k, v in tps.items() for sid in v}
        fb_order = m.get("topic_fallback", {})
    else:
        by_topic = {k: [f for sid in v.split() for f in pool.get("093-" + sid, [])] for k, v in TOPICS.items()}
        topic_of = {s_["id"]: TOPIC_OF.get(s_["id"][-2:], "pots") for s_ in m["scenes"]}
        fb_order = FALLBACK_ORDER
    last_resort = m.get("topic_last", ["pots", "pepper"])
    cuts = sorted({c[0] for c in cues})
    total_end = cues[-1][1]
    shots, missing, need = [], 0, {}

    def take(f, t, d):
        if f not in durs:
            durs[f] = probe(f)
        lo, hi = trim.get(f, (0.0, durs[f]))
        raw = pos.get(f)
        # Hai shot liền nhau trên timeline cùng clip → LIỀN MẠCH (gap 0). Từng nhảy tiến 0,3 s ở mỗi lần cắt = mất ~7 khung chuyển động = giật (video 105, 96 cặp).
        off = lo + 0.2 if raw is None else raw + (0.0 if abs(lastend.get(f, -9.0) - t) < 0.06 else 0.3)
        if off + d > hi:
            if m.get("rules", {}).get("no_repeat"):
                # Không bao giờ bắt đầu sau đuôi clip (clip bị cắt ngắn khi QC): lùi điểm vào cho đủ độ dài shot.
                off = max(lo, min(off, hi - d))
            else:
                off = lo + 0.1
        pos[f] = off + d
        lastend[f] = t + d
        uses[f] = uses.get(f, 0) + 1
        last[f] = t
        return round(off, 2)

    max_uses = min(2, int(m.get("rules", {}).get("max_uses_per_clip", 2)))

    def ok(f, t):
        if uses.get(f, 0) >= max_uses:
            return False
        if m.get("rules", {}).get("no_repeat"):
            if f not in durs:
                durs[f] = probe(f)
            lo_, hi_ = trim.get(f, (0.0, durs[f]))
            if hi_ - pos.get(f, lo_ + 0.2) < 1.2:  # clip đã dùng hết đoạn mới → không mượn nữa
                return False
        return t - last.get(f, -999) >= 60

    # Clip mượn không được dùng trước cảnh của chính nó dưới 60 giây; clip AI chỉ mượn sau cảnh của nó (tránh lộ hình trước lời đọc).
    home = {}
    for s_ in m["scenes"]:
        for f_ in pool.get(s_["id"], []):
            home.setdefault(f_, (s_["start"], s_["t"]))

    # no_borrow trong map: clip chỉ đúng nghĩa ở cảnh của nó (vd. hoa khác loài, phòng có thùng đồ), không cho mượn sang cảnh khác.
    no_borrow = m.get("no_borrow", [])

    def borrow_ok(f, t):
        st, kind = home[f]
        return ok(f, t) and (t >= st or (kind != "V" and st - t >= 60)) and not any(k in f for k in no_borrow)

    busy = 0.0  # thẻ có "hold" dài hơn cảnh của nó giữ màn hình sang cảnh sau; cảnh sau bắt đầu từ đây để không chồng shot (lệch tiếng).
    prev_file = ""  # chống lặp liên tiếp cùng 1 clip/góc máy (round-robin A-B-C)
    for s in m["scenes"]:
        t = max(s["start"], busy)
        if t >= s["end"] - 0.01:
            continue
        if s["t"] == "G":
            ge = t + s["hold"] if s.get("hold") else s["end"] if s.get("full") or s["end"] - t <= GCARD_MAX + 2 else t + GCARD_MAX
            ge = min(ge, total_end)
            shots.append({"scene": s["id"], "start": t, "end": ge, "type": "G", "file": "", "in": 0, "fallback": 0})
            t = busy = ge
            prev_file = ""
        inner = [c for c in cuts if s["start"] + 1.2 < c < s["end"] - 1.0]
        while t < s["end"] - 0.01:
            avg, mx = limits(t)
            cand = [c for c in inner if t + 1.2 <= c <= t + mx and abs(c - t - avg) <= 0.8]
            e = max(cand, key=lambda c: -abs(c - t - avg)) if cand else min(t + avg, s["end"])
            if s["end"] - e < 1.0:
                e = s["end"] if s["end"] - t <= mx else (t + s["end"]) / 2
            own = [f for f in pool.get(s["id"], []) if ok(f, t)]
            if m.get("rules", {}).get("no_repeat"):
                # Không lặp hình, không lặp liền kề & tuyệt đối không vượt quá max_uses (≤2 lần/toàn video).
                def left(f):
                    if f not in durs:
                        durs[f] = probe(f)
                    lo_, hi_ = trim.get(f, (0.0, durs[f]))
                    return hi_ - pos.get(f, lo_ + 0.2)
                own = [f for f in pool.get(s["id"], []) if f != prev_file and uses.get(f, 0) < max_uses and left(f) >= min(e - t, 1.2)]
            fb = 0
            if own:
                # Ưu tiên footage thật trên cảnh S + đảo góc máy A-B-C, ít dùng nhất trước.
                own.sort(key=lambda x: (x == prev_file, (s["t"] == "S" and x.startswith(str(ai))), uses.get(x, 0), last.get(x, -999)))
                f = own[0]
                if f in trim:
                    e = min(e, t + trim[f][1] - trim[f][0] - 0.2)
                if m.get("rules", {}).get("no_repeat"):
                    e = min(e, t + left(f))
            else:
                f, fb = "", 3
                tp = s.get("topic") or topic_of.get(s["id"], last_resort[0])
                for lvl, k in enumerate([tp] + fb_order.get(tp, []) + [x for x in last_resort if x in by_topic]):
                    # Clip đã trim chỉ nhận shot ngắn hơn đoạn dùng được, để không chạy lố sang đoạn đã bỏ.
                    nb = sorted(
                        [x for x in by_topic.get(k, []) if x != prev_file and borrow_ok(x, t) and (x not in trim or trim[x][1] - trim[x][0] - 0.2 >= e - t)],
                        key=lambda x: (x.startswith(str(ai)), uses.get(x, 0), last.get(x, -999)),
                    )
                    if nb:
                        f, fb = nb[0], 1 if lvl == 0 else 2
                        break
                need[tp] = need.get(tp, 0) + (0 if f else 1)
                missing += 0 if f else 1
            # Loại shot tính theo file thật đang dùng, không theo loại của cảnh, để tỉ lệ stock/AI đúng hợp đồng.
            kind = "V" if f.startswith(str(ai)) else "S"
            shots.append({"scene": s["id"], "start": round(t, 2), "end": round(e, 2), "type": kind, "file": f, "in": take(f, t, e - t) if f else 0, "fallback": fb})
            prev_file = f
            t = e
    # Shot < 0,12 s (thường do thẻ đồ hoạ dài hơn cảnh vài centigiây) ở 24 fps làm tròn về 0 khung → part rỗng → concat gãy, video ngắn hơn tiếng (video 105, 02/12/2026). Gộp vào shot trước.
    merged = []
    for sh in shots:
        if merged and sh["end"] - sh["start"] < 0.12:
            merged[-1]["end"] = sh["end"]
            continue
        merged.append(sh)
    if len(merged) != len(shots):
        print(f"gộp {len(shots) - len(merged)} shot vụn < 0,12 s vào shot trước")
    shots = merged
    with open(p.parent / "footage" / "shotlist.csv", "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["scene", "start", "end", "type", "file", "in", "fallback"])
        w.writeheader()
        w.writerows(shots)
    json.dump({s["id"]: {"start": s["start"], "end": s["end"], "text": s.get("text", ""), "t": s["t"], "show": s["show"], "card": s.get("card"),
                         "overlay": s.get("overlay"), "chapter": s.get("chapter"),
                         "look": s.get("look") or m.get("look"), "amb": s.get("amb"), "foley": s.get("foley") or []} for s in m["scenes"]},
              open(p.parent / "footage" / "scenes-timed.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    total = cues[-1][1]
    secs = {k: sum(x["end"] - x["start"] for x in shots if x["type"] == k) for k in "SVG"}
    print(f"{len(shots)} shot · {total:.0f}s · stock {secs['S'] / total:.0%} · AI {secs['V'] / total:.0%} · đồ họa {secs['G'] / total:.0%}")
    for lo, hi in ((0, 60), (60, 180), (180, total)):
        d = [x["end"] - x["start"] for x in shots if lo <= x["start"] < hi and x["type"] != "G"]
        print(f"  {lo}-{hi:.0f}s: {len(d)} shot, TB {sum(d) / max(len(d), 1):.2f}s, dài nhất {max(d, default=0):.2f}s")
    consec = sum(1 for a_, b_ in zip(shots, shots[1:]) if a_["type"] != "G" and b_["type"] != "G" and a_["file"] and a_["file"] == b_["file"])
    # Đếm lặp clip trong cùng 1 cảnh (chỉ số chống nhàm bối cảnh)
    by_sc = {}
    for x in shots:
        if x["type"] != "G" and x["file"]:
            by_sc.setdefault(x["scene"], []).append(x["file"])
    in_sc_reuse = sum(len(v) - len(set(v)) for v in by_sc.values())
    long_sc = [sid for sid, v in by_sc.items() if len(v) >= 4]
    over_max = [(pathlib.Path(f).name, n) for f, n in uses.items() if n > max_uses]
    print(f"  file dùng: {len(uses)}/{len({f for v in pool.values() for f in v})} · đúng cảnh {sum(x['fallback'] == 0 and x['type'] != 'G' for x in shots)} · cùng chủ đề {sum(x['fallback'] == 1 for x in shots)} · chủ đề gần {sum(x['fallback'] == 2 for x in shots)} · lặp liền kề {consec} · lặp trong cảnh {in_sc_reuse} · cảnh ≥4 shot {len(long_sc)} · vượt >{max_uses} lần {len(over_max)} · chưa có hình {missing} {need}")
    if over_max:
        print("  🔴 CẢNH BÁO VƯỢT QUÁ GIỚI HẠN LẦN DÙNG:", over_max[:10])
    print("  đồ họa dài nhất: " + ", ".join(f"{x['scene']} {x['end'] - x['start']:.0f}s" for x in sorted([x for x in shots if x['type'] == 'G'], key=lambda x: x['start'] - x['end'])[:4]))


def fit(draw, text, font_path, size, maxw):
    while size > 28:
        f = ImageFont.truetype(font_path, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return ImageFont.truetype(font_path, size)


def text_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if "·" in text and re.search(r"[a-z]", text):
        parts = [x.strip() for x in text.split("·")]
        lines = [parts[0], " · ".join(parts[1:])]
        fs = [ImageFont.truetype(FONT + "arialbd.ttf", 60), ImageFont.truetype(FONT + "arialbd.ttf", 44)]
        bw = max(d.textlength(l, font=f) for l, f in zip(lines, fs)) + 70
        d.rounded_rectangle([(W - bw) / 2, 50, (W + bw) / 2, 220], 14, fill=(14, 14, 12, 224))
        d.text((W / 2, 100), lines[0], font=fs[0], fill=YEL, anchor="mm")
        d.text((W / 2, 175), lines[1], font=fs[1], fill=WHITE, anchor="mm")
    else:
        f = fit(d, text, FONT + "impact.ttf", 112, W - 300)
        d.text((120, 950), text, font=f, fill=YEL, anchor="lb", stroke_width=7, stroke_fill=(0, 0, 0))
    im.save(path)


def card_clip(card, d, out, cache_dir=None, frames=None):
    """Dựng thẻ đồ họa thành clip: ưu tiên Remotion 24fps nếu card thuộc Garden Studio, chuẩn hóa time_base khớp 100% concat -c copy."""
    if garden_remotion.is_remotion_card(card):
        raw_out = out.with_name(out.stem + "_remotion_raw.mp4")
        garden_remotion.render_card(card, d, raw_out, cache_dir=cache_dir)
        n_frames = frames if frames is not None else max(1, round(d * FPS))
        run([
            "ffmpeg", "-y", "-v", "error", "-i", str(raw_out),
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},tpad=stop_mode=clone:stop_duration=1,fps={FPS},format=yuv420p",
            "-frames:v", str(n_frames),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-an", str(out),
        ])
        raw_out.unlink(missing_ok=True)
        return [0.0]
    pngs = garden_cards.render(card, str(out.with_suffix("")))
    at = card.get("at") or [i / len(pngs) for i in range(len(pngs))]
    marks = [x * d for x in at]
    durs = [b - a for a, b in zip(marks, marks[1:] + [d])]
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for png, t in zip(pngs, durs):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{t:.3f}", "-i", png]
    fc = "".join(f"[{i}:v]" for i in range(len(pngs))) + f"concat=n={len(pngs)}:v=1:a=0,fps={FPS},format=yuv420p[v]"
    run(cmd + ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", f"{d:.3f}", str(out)])
    return marks


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="ignore")
    if r.returncode:
        sys.exit("ffmpeg lỗi: " + r.stderr[-600:])


def cmd_render(a):
    p = pathlib.Path(a.map).resolve()
    fdir = p.parent / "footage"
    shots = list(csv.DictReader(open(fdir / "shotlist.csv", encoding="utf-8-sig")))
    scenes = json.load(open(fdir / "scenes-timed.json", encoding="utf-8"))
    total = max(float(s["end"]) for s in shots)
    t0, t1 = a.start, min(a.to if a.to else total, total)
    build = p.parent / "build"
    (build / "parts").mkdir(parents=True, exist_ok=True)
    sel = [s for s in shots if float(s["end"]) > t0 and float(s["start"]) < t1]
    missing = [s["scene"] for s in sel if s["type"] != "G" and not s["file"]]
    if missing:
        sys.exit(f"còn shot chưa có hình: {missing}")
    # crop trong map: [x, y, w, h] theo tỉ lệ khung, áp cho mọi lượt dùng clip đó (cắt chữ, logo lọt vào hình).
    crops = {s.get("file") or s["id"] + ".mp4": s["crop"] for s in json.loads(p.read_text(encoding="utf-8"))["scenes"] if s.get("crop")}
    jobs = []
    for i, s in enumerate(sel):
        st, en = max(float(s["start"]), t0), min(float(s["end"]), t1)
        # Làm tròn theo mốc tuyệt đối để sai số từng shot không cộng dồn thành lệch tiếng.
        frames = round((en - t0) * FPS) - round((st - t0) * FPS)
        if frames < 1:
            print(f"BỎ shot {s['scene']} {s['start']}–{s['end']}: < 1 khung ở {FPS} fps")
            continue
        d = frames / FPS
        out = build / "parts" / f"{i:04d}.mp4"
        span = (round((st - t0) * FPS) / FPS, round((en - t0) * FPS) / FPS)
        jobs.append((i, s, st, d, frames, out, span))

    def _render_job(job):
        i, s, st, d, frames, out, span = job
        resume = getattr(a, "resume", False)
        if resume and out.is_file() and out.stat().st_size > 4096:
            marks = [0.0] if s["type"] == "G" else []
            return (i, out, span, s["type"], [st - t0 + x for x in marks])
        tmp = out.with_suffix(".tmp.mp4")
        if s["type"] == "G":
            marks = card_clip(scenes[s["scene"]]["card"], d, tmp, cache_dir=build / "remotion", frames=frames)
            tmp.replace(out)
            return (i, out, span, "G", [st - t0 + x for x in marks])
        cr = crops.get(pathlib.Path(s["file"]).name)
        pre = f"crop=iw*{cr[2]}:ih*{cr[3]}:iw*{cr[0]}:ih*{cr[1]}," if cr else ""
        lk = LOOKS.get((scenes.get(s["scene"]) or {}).get("look") or "", "")
        if KENBURNS:
            dirx = "(iw-ow)*t/%.3f" % d if i % 2 else "(iw-ow)*(1-t/%.3f)" % d
            fit = (f"scale={int(W * 1.06)}:{int(H * 1.06)}:force_original_aspect_ratio=increase,crop={int(W * 1.06)}:{int(H * 1.06)},"
                   f"tpad=stop_mode=clone:stop_duration=5,crop={W}:{H}:'{dirx}':'(ih-oh)/2'")
        else:
            fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},tpad=stop_mode=clone:stop_duration=5"
        vf = f"{pre}{fit},{lk + ',' if lk else ''}fps={FPS},format=yuv420p"
        run(["ffmpeg", "-y", "-v", "error", "-ss", s["in"], "-i", s["file"], "-frames:v", str(frames), "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-an", str(tmp)])
        tmp.replace(out)
        return (i, out, span, s["type"], [])

    workers = max(1, int(getattr(a, "workers", 4) or 4))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(_render_job, jobs))
    parts = [r[1] for r in results]
    spans = [r[2] for r in results]
    part_types = [r[3] for r in results]
    woosh_at = [w for r in results for w in r[4]]
    texts = []
    alpha_overlays = []
    remotion_cache = build / "remotion"
    # Tìm mốc bắt đầu thẻ G kế tiếp để chỉ cắt ngắn Alpha trước thẻ G (cho phép Alpha trượt mượt qua các cú cắt micro-beat sống).
    g_starts = sorted(sc["start"] for sc in scenes.values() if sc["t"] == "G")
    for k, sc in scenes.items():
        if sc["t"] == "G" or not (t0 <= sc["start"] < t1):
            continue
        if sc.get("text"):
            png = build / "parts" / f"text_{k}.png"
            text_png(sc["text"], png)
            texts.append((sc["start"] - t0, min(sc["start"] - t0 + max(2.5, min(4.0, sc["end"] - sc["start"])), t1 - t0), png))
        for ov_field, default_comp, default_dur in (("chapter", "GardenChapterBadge", 4.0), ("overlay", "GardenStatOverlay", 4.2)):
            ov = sc.get(ov_field)
            if not isinstance(ov, dict):
                continue
            ov_offset = float(ov.get("offset", 0.0))
            ov_req = float(ov.get("duration_s", ov.get("durationSec", default_dur)))
            ov_abs_start = sc["start"] + ov_offset
            nxt_g = next((gs for gs in g_starts if gs > ov_abs_start + 0.1), total)
            avail = max(0.0, nxt_g - ov_abs_start - 0.12)
            ov_dur = min(ov_req, avail) if avail >= 1.5 else ov_req
            ov_start = ov_abs_start - t0
            ov_end = min(ov_start + ov_dur, t1 - t0)
            if ov_end <= ov_start + 0.5:
                continue
            mov = build / "parts" / f"{ov_field}_{k}.mov"
            ov_spec = dict(ov)
            ov_spec.setdefault("comp", default_comp)
            garden_remotion.render_overlay(ov_spec, ov_dur, mov, cache_dir=remotion_cache)
            alpha_overlays.append((ov_start, ov_end, mov))
    # Chữ PNG + lớp phủ Alpha ProRes 4444 (.mov) đốt thẳng vào từng shot nó đè lên (đồng bộ PTS mượt qua nhiều lần cắt shot).
    # KHÔNG BAO GIỜ chồng Alpha lên thẻ G toàn màn hình.
    def _burn_one(idx):
        st, en = spans[idx]
        if idx < len(part_types) and part_types[idx] == "G":
            return parts[idx]
        hit_png = [x for x in texts if x[0] < en and x[1] > st]
        hit_mov = [x for x in alpha_overlays if x[0] < en and x[1] > st]
        if not hit_png and not hit_mov:
            return parts[idx]
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(parts[idx])]
        fc, cur = [], "[0:v]"
        in_idx = 1
        for a_, b_, png in hit_png:
            cmd += ["-framerate", str(FPS), "-loop", "1", "-i", str(png)]
            fc.append(f"{cur}[{in_idx}:v]overlay=enable='between(t,{max(0.0, a_ - st):.3f},{min(en - st, b_ - st):.3f})':shortest=1[v{in_idx}]")
            cur = f"[v{in_idx}]"
            in_idx += 1
        for a_, b_, mov in hit_mov:
            trim_in = max(0.0, st - a_)
            delay = max(0.0, a_ - st)
            vis_end = min(en - st, b_ - st)
            if trim_in > 0.001:
                cmd += ["-ss", f"{trim_in:.4f}", "-i", str(mov)]
                fc.append(f"[{in_idx}:v]format=yuva444p10le,setpts=PTS-STARTPTS[ov{in_idx}]")
            else:
                cmd += ["-i", str(mov)]
                fc.append(f"[{in_idx}:v]format=yuva444p10le,setpts=PTS-STARTPTS+{delay:.4f}/TB[ov{in_idx}]")
            fc.append(f"{cur}[ov{in_idx}]overlay=enable='between(t,{delay:.3f},{vis_end:.3f})':eof_action=pass:shortest=0[v{in_idx}]")
            cur = f"[v{in_idx}]"
            in_idx += 1
        out_t = parts[idx].with_name(parts[idx].stem + "_t.mp4")
        tmp_t = out_t.with_suffix(".tmp.mp4")
        run(cmd + ["-filter_complex", ";".join(fc) + f";{cur}format=yuv420p[vout]", "-map", "[vout]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-an", str(tmp_t)])
        tmp_t.replace(out_t)
        return out_t

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        parts = list(ex.map(_burn_one, range(len(spans))))
    lst = build / "parts" / "list.txt"
    lst.write_text("\n".join(f"file '{x.as_posix()}'" for x in parts), encoding="utf-8")
    # Chỉ phát hiệu ứng chuyển cảnh thật êm cho thẻ G toàn màn hình + chữ PNG cũ (KHÔNG bắn woosh lên lớp phủ Alpha).
    woosh_at += [x[0] for x in texts]
    aud = build / "parts" / "audio.m4a"
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", str(p.parent / "voice" / "voice.mp3")]
    for _ in woosh_at:
        cmd += ["-i", str(WOOSH)]
    amix = ["[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[voice]"]
    labels = "[voice]"
    for k, a_ in enumerate(woosh_at):
        ms = int(a_ * 1000)
        amix.append(f"[{1 + k}:a]lowpass=f=1500,volume=0.10,adelay={ms}|{ms}[s{k}]")
        labels += f"[s{k}]"
    # Tiếng nền (gộp cảnh liền nhau cùng amb) + foley đầu cảnh — cắt sạch nếu bật --no-amb / --no-foley; lọc âm dịu chuẩn phát thanh.
    beds, hits, miss, cur = [], [], set(), None
    for k, sc in sorted(scenes.items(), key=lambda kv: kv[1]["start"]):
        if sc["end"] <= t0 or sc["start"] >= t1:
            continue
        am = None if getattr(a, "no_amb", False) else sc.get("amb")
        if cur and am == cur[0] and abs(sc["start"] - cur[2]) < 0.3:
            cur[2] = sc["end"]
        else:
            if cur:
                beds.append(cur)
            cur = [am, sc["start"], sc["end"]] if am else None
        if not getattr(a, "no_foley", False):
            for j, f in enumerate(sc.get("foley") or []):
                hits.append((f, sc["start"] + 0.15 + 0.6 * j))
    if cur:
        beds.append(cur)
    n_in = len(woosh_at) + 1
    for key, b0, b1 in beds:
        f = SFX / f"amb_{key}.mp3"
        if not f.exists():
            miss.add(f.name)
            continue
        a0, a1 = max(b0, t0) - t0, min(b1, t1) - t0
        cmd += ["-stream_loop", "-1", "-i", str(f)]
        ms = int(a0 * 1000)
        amix.append(f"[{n_in}:a]atrim=0:{a1 - a0:.3f},highpass=f=120,lowpass=f=1600,afade=t=in:d=0.8,afade=t=out:st={max(a1 - a0 - 0.8, 0):.3f}:d=0.8,volume=0.025,adelay={ms}|{ms}[b{n_in}]")
        labels += f"[b{n_in}]"
        n_in += 1
    for key, at in hits:
        f = SFX / f"foley_{key}.mp3"
        if not f.exists():
            miss.add(f.name)
            continue
        if not t0 <= at < t1:
            continue
        cmd += ["-i", str(f)]
        ms = int((at - t0) * 1000)
        amix.append(f"[{n_in}:a]lowpass=f=3500,volume=0.14,adelay={ms}|{ms}[f{n_in}]")
        labels += f"[f{n_in}]"
        n_in += 1
    if miss:
        print("THIẾU tệp tiếng nền/foley trong _LIBRARY/sfx (đã bỏ qua): " + ", ".join(sorted(miss)))
    if n_in > 1:
        amix.append(f"{labels}amix=inputs={n_in}:duration=first:normalize=0[a]")
    else:
        amix.append("[voice]acopy[a]")
    run(cmd + ["-filter_complex", ";".join(amix), "-map", "[a]", "-c:a", "aac", "-b:a", "192k", str(aud)])
    out = build / ("preview.mp4" if a.to or a.start else "final.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(aud), "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", str(out)])
    # Cổng chặn: thời lượng LUỒNG HÌNH phải bằng luồng tiếng (format.duration lấy max nên không bắt được hình ngắn hơn).
    def _dur(kind):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", kind, "-show_entries", "stream=duration", "-of", "csv=p=0", str(out)], capture_output=True, text=True)
        try:
            return float(r.stdout.strip().split(",")[0])
        except ValueError:
            return 0.0
    dv, da = _dur("v:0"), _dur("a:0")
    if abs(dv - da) > 0.5:
        sys.exit(f"LỖI: hình {dv:.1f}s ≠ tiếng {da:.1f}s ({out.name}) — có part rỗng/hỏng trong build/parts; hình sẽ đứng yên ở cuối. Kiểm part có dung lượng < 1 KB.")
    print(f"hình {dv:.1f}s · tiếng {da:.1f}s ✓")
    print(f"{len(parts)} shot · {len(texts)} chữ -> {out} ({probe(out):.1f}s)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "render"])
    ap.add_argument("map")
    ap.add_argument("--ai-dir")
    ap.add_argument("--from", dest="start", type=float, default=0.0)
    ap.add_argument("--to", type=float)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--no-amb", action="store_true")
    ap.add_argument("--no-foley", action="store_true")
    a = ap.parse_args()
    {"plan": cmd_plan, "render": cmd_render}[a.cmd](a)
