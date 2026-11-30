"""Nhạc nền không lời cho Garden US bằng Suno qua key4u (model suno_music_open, ~$0.24/lần, mỗi lần ra 2 bản).

Usage:
    python -X utf8 tools/garden_bgm.py list
    python -X utf8 tools/garden_bgm.py make <preset> [--mv chirp-v4] [--env <.env>]      -> _LIBRARY/music/<preset>__<n>.mp3 (tốn tiền key4u)
    python -X utf8 tools/garden_bgm.py fetch <preset> <task_id> [--env <.env>]          -> tải lại task đã gửi, không tạo mới

- Khoá: biến môi trường KEY4U_API_KEY, hoặc dòng KEY4U_API_KEY= trong --env (mặc định .env workspace, rồi .env của kit Edo). Không in, không chép khoá.
- Ghi _LIBRARY/music/manifest.json (preset, task, clip, model, tags, ngày) làm sổ nguồn. Kiểm điều khoản thương mại của gói Suno/key4u trước khi đăng.
- Trộn vào video: tools/garden_music.py mix <final.mp4> <bản nhạc> (chỉ 0:00–1:00, ~0,09 như template).
"""
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://api.key4u.vn"
OUT = ROOT / "_LIBRARY" / "music"
ENVS = [ROOT / ".env", pathlib.Path("E:/002.goha-japan-xua-kit/.env")]

PRESETS = {
    "warm-acoustic": ("Garden Morning Acoustic",
                      "instrumental, warm acoustic fingerpicked guitar, soft upright bass, light brushed percussion, gentle Americana folk, "
                      "cozy country kitchen morning, calm documentary background, 74 bpm, no vocals, no lead melody hooks, unobtrusive"),
    "holiday-acoustic": ("Garden Winter Windowsill",
                         "instrumental, gentle acoustic guitar and soft felt piano, warm winter kitchen, quiet holiday season feeling without sleigh bells, "
                         "calm documentary background, 70 bpm, no vocals, unobtrusive, warm and hopeful"),
    "golden-field": ("Garden Golden Hour Field",
                     "instrumental, warm acoustic guitar, soft pedal steel, gentle Americana, golden hour farm field, calm documentary score, "
                     "72 bpm, no vocals, no drums, unobtrusive"),
    "chapter-sting": ("Garden Chapter Sting",
                      "instrumental, single soft acoustic guitar phrase with warm piano note, short gentle transition, documentary, no vocals, no drums"),
}


def key(env):
    k = os.environ.get("KEY4U_API_KEY")
    for p in ([pathlib.Path(env)] if env else []) + ENVS:
        if k:
            break
        if p.exists():
            for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.startswith("KEY4U_API_KEY="):
                    k = line.split("=", 1)[1].strip().strip('"')
    if not k:
        sys.exit("thiếu KEY4U_API_KEY")
    return k


def req(tok, method, path, body=None, timeout=45):
    h = {"Authorization": f"Bearer {tok}"}
    data = None
    if body is not None:
        h["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    r = urllib.request.Request(BASE + path, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=timeout) as x:
            raw = x.read().decode("utf-8", "replace")
            return x.status, json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, {"raw": raw[:300]}


def submit(tok, title, tags, mv):
    st, res = req(tok, "POST", "/suno/submit/music", {"prompt": "", "tags": tags, "title": title, "mv": mv, "make_instrumental": True})
    tid = res.get("data") if isinstance(res.get("data"), str) else (res.get("data") or {}).get("id") or res.get("id")
    if st not in (200, 201, 202) or not tid:
        sys.exit(f"Suno submit HTTP {st}: {str(res)[:300]}")
    return str(tid)


def poll(tok, tid, wait=420):
    t0 = time.time()
    while time.time() - t0 < wait:
        st, res = req(tok, "GET", f"/suno/fetch/{tid}", timeout=30)
        if st == 200:
            d = res.get("data") or {}
            s = str(d.get("status") or res.get("status") or "").upper()
            if s in ("SUCCESS", "SUCCEEDED", "COMPLETE", "COMPLETED"):
                clips = d.get("data") if isinstance(d.get("data"), list) else d.get("clips") or [d]
                return clips
            if s in ("FAILURE", "FAILED", "ERROR"):
                sys.exit(f"Suno task {tid} lỗi: {d.get('fail_reason') or str(res)[:200]}")
        time.sleep(6)
    sys.exit(f"hết giờ chờ task {tid} — chạy lại: garden_bgm.py fetch <preset> {tid}")


def save(preset, tid, clips, mv):
    OUT.mkdir(parents=True, exist_ok=True)
    mf = OUT / "manifest.json"
    man = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {"tracks": []}
    n = 0
    for c in clips:
        u = c.get("audio_url") or c.get("audioUrl") or c.get("cld2AudioUrl") or c.get("audio") or ""
        if not u:
            continue
        n += 1
        f = OUT / (f"{preset}__{tid[-8:]}_{n}" + (".m4a" if ".m4a" in u.lower() else ".mp3"))
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90) as r:
            f.write_bytes(r.read())
        man["tracks"].append({"file": f.name, "preset": preset, "task": tid, "clip": str(c.get("id") or c.get("clipId") or ""), "mv": mv,
                              "tags": PRESETS[preset][1], "duration": c.get("duration") or (c.get("metadata") or {}).get("duration"),
                              "source": "Suno via key4u (suno_music_open)", "date": str(date.today())})
        print("->", f)
    mf.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    if not n:
        sys.exit(f"task {tid} không trả audio_url: {str(clips)[:300]}")


def main():
    a = sys.argv[1:]
    env = a[a.index("--env") + 1] if "--env" in a else None
    mv = a[a.index("--mv") + 1] if "--mv" in a else "chirp-v4"
    if not a or a[0] not in ("list", "make", "fetch"):
        sys.exit(__doc__)
    if a[0] == "list":
        for k, (t, tags) in PRESETS.items():
            print(f"{k:18} {t} — {tags[:90]}…")
        return
    preset = a[1]
    if preset not in PRESETS:
        sys.exit(f"preset không có: {preset} (xem list)")
    tok = key(env)
    if a[0] == "make":
        tid = submit(tok, *PRESETS[preset], mv)
        print(f"đã gửi {preset} ({mv}) task {tid} — chờ Suno…")
    else:
        tid = a[2]
    save(preset, tid, poll(tok, tid), mv)


if __name__ == "__main__":
    main()
