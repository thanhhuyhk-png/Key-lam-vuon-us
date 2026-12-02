"""Kế hoạch render clip AI cho 105: mỗi cảnh V đủ clip phủ thời lượng (clip 10 s, dùng ~8 s mới mỗi clip, no_repeat).

python -X utf8 scripts/big-idea-105-blueberry-plant-care/footage/render_plan105.py
"""
import json
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
m = json.load(open(ROOT / "video-map.json", encoding="utf-8"))
W = json.load(open(ROOT / "voice" / "voice.words.json", encoding="utf-8"))["words"]
norm = lambda s: re.findall(r"[a-z0-9']+", s.lower())
seq = [(x, w["s"]) for w in W for x in norm(w["w"])]
toks = [x for x, _ in seq]


def at(phrase):
    p = norm(phrase)
    for i in range(len(toks) - len(p) + 1):
        if toks[i:i + len(p)] == p:
            return seq[i][1]
    raise SystemExit("không thấy câu mở: " + phrase)


st = [0.0 if k == 0 else at(s["a"]) for k, s in enumerate(m["scenes"])]
end = W[-1]["e"]
# Biến thể KHÔNG lùi máy / không rộng hơn (bài học 103: kéo rộng = lộ mặt).
VAR_HANDS = ["", " Variation: an even closer 100mm macro view of the hands and the plant only.",
             " Variation: a low side angle across the counter, still framed tight on the hands.",
             " Variation: the same action seen from slightly to the left, still framed tight on the hands."]
VAR_STILL = ["", " Variation: a closer 100mm macro detail of the same subject.",
             " Variation: a low side angle, background window softly blurred.",
             " Variation: a slow lateral slider move past the same subject."]
jobs = []
for k, s in enumerate(m["scenes"]):
    if s["t"] != "V":
        continue
    d = (st[k + 1] if k + 1 < len(st) else end) - st[k]
    nclip = max(1, math.ceil(d / 8))
    hands = "ONLY the hands" in s["p"]
    var = VAR_HANDS if hands else VAR_STILL
    files = []
    for i in range(nclip):
        f = f"{s['id']}{'' if i == 0 else '-' + str(i + 1)}.mp4"
        files.append(f)
        jobs.append({"scene": s["id"], "file": f, "sec": round(d, 1), "prompt": s["p"] + var[i % len(var)]})
    s["files"] = files
json.dump(m, open(ROOT / "video-map.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
plan = {"engine": "muse_video", "giay": 10, "khung": "16:9", "khong_chu": True, "chong_tinh": True,
        "out_dir": "D:/0002-Team A Nam/_LIBRARY/_inbox/105/ai", "jobs": jobs}
json.dump(plan, open(ROOT / "footage" / "render-plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(jobs), "clip cho", sum(s["t"] == "V" for s in m["scenes"]), "cảnh AI ·",
      sum("ONLY the hands" in j["prompt"] for j in jobs), "clip chỉ có tay ·",
      sum("NO person" in j["prompt"] for j in jobs), "clip không người")
