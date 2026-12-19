"""Giọng Garden US bằng ElevenLabs (with-timestamps): voice.mp3 + voice.srt + voice.words.json từ ## TTS SCRIPT.

Usage:
    python -X utf8 tools/eleven_voice.py scripts/<video>/script.md                 -> chỉ ước tính (không gọi API, 0 credit)
    python -X utf8 tools/eleven_voice.py scripts/<video>/script.md --go            -> thu giọng thật (tốn credit ElevenLabs)
    Tuỳ chọn: --voice-id <id> --model <model> --pause 0.7 --max-chars 2400 --stability 0.5 --similarity 0.75 --env <.env>

- voice_id / model mặc định đọc từ channel.config.json → "voice": {"elevenlabs_voice_id", "model_id"}.
- Khoá: biến môi trường ELEVENLABS_API_KEY hoặc dòng ELEVENLABS_API_KEY= trong .env của workspace. Không in, không chép khoá.
- Chia lời đọc theo đoạn (≤ --max-chars ký tự/lần), gửi kèm previous_text/next_text để giọng liền mạch, chèn khoảng lặng --pause giữa các lần.
- Mỗi đoạn lưu cache trong voice/chunks/ — chạy lại chỉ thu đoạn còn thiếu (không trả tiền hai lần).
- voice.words.json: {"words": [{"w", "s", "e"}], "wpm", "duration"} — mốc thật từng từ cho garden_cut.py (bible mục 14.1).
"""
import argparse
import base64
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.elevenlabs.io"


def load_key(env_path):
    k = os.environ.get("ELEVENLABS_API_KEY")
    if not k and env_path and pathlib.Path(env_path).exists():
        for line in pathlib.Path(env_path).read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("ELEVENLABS_API_KEY="):
                k = line.split("=", 1)[1].strip().strip('"')
    if not k:
        sys.exit("thiếu ELEVENLABS_API_KEY (biến môi trường hoặc --env)")
    return k


def tts_text(script):
    t = pathlib.Path(script).read_text(encoding="utf-8").split("## TTS SCRIPT", 1)[1]
    t = re.sub(r"(?m)^#+ .*$", "", t)
    return [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()]


def chunks(paras, limit):
    out, cur = [], []
    for p in paras:
        if cur and len(" ".join(cur + [p])) > limit:
            out.append("\n\n".join(cur))
            cur = []
        cur.append(p)
    if cur:
        out.append("\n\n".join(cur))
    return out


def call(key, voice, model, text, prev, nxt, stab, sim):
    body = {"text": text, "model_id": model, "voice_settings": {"stability": stab, "similarity_boost": sim}}
    if prev:
        body["previous_text"] = prev[-400:]
    if nxt:
        body["next_text"] = nxt[:400]
    req = urllib.request.Request(f"{API}/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128",
                                 data=json.dumps(body).encode("utf-8"), method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            res = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:300]}")
    return base64.b64decode(res["audio_base64"]), (res.get("alignment") or res.get("normalized_alignment") or {})


def probe(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout
    return float(o.strip() or 0)


def words_of(align, off):
    ch, st, en = align.get("characters", []), align.get("character_start_times_seconds", []), align.get("character_end_times_seconds", [])
    out, buf, s0, e0 = [], "", None, None
    for c, a, b in zip(ch, st, en):
        if c.isspace():
            if buf:
                out.append({"w": buf, "s": round(s0 + off, 3), "e": round(e0 + off, 3)})
            buf, s0 = "", None
            continue
        if s0 is None:
            s0 = a
        buf += c
        e0 = b
    if buf:
        out.append({"w": buf, "s": round(s0 + off, 3), "e": round(e0 + off, 3)})
    return out


def srt(words):
    def ts(x):
        h, r = divmod(x, 3600)
        m_, s_ = divmod(r, 60)
        return f"{int(h):02d}:{int(m_):02d}:{int(s_):02d},{int(round((s_ - int(s_)) * 1000)):03d}"
    cues, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.!?]['\"”’]?$", w["w"]) or len(cur) >= 10 or len(" ".join(x["w"] for x in cur)) > 42:
            cues.append(cur)
            cur = []
    if cur:
        cues.append(cur)
    return "\n".join(f"{i}\n{ts(c[0]['s'])} --> {ts(c[-1]['e'])}\n{' '.join(x['w'] for x in c)}\n" for i, c in enumerate(cues, 1))


def check_chunk_hum(mp3_path):
    """Phát hiện lỗi ù trầm dạng organ/nhạc nền giả (thường xuất hiện ở đoạn TTS dài) để cảnh báo thu lại ngay."""
    try:
        import numpy as np
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(mp3_path), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
        y = np.frombuffer(raw, dtype=np.float32)
        sr = 16000
        win = int(0.1 * sr)
        if len(y) < sr * 2:
            return
        frames = y[:len(y) // win * win].reshape(-1, win)
        rms_db = 20 * np.log10(np.sqrt(np.mean(frames ** 2, axis=1) + 1e-12))
        p20 = float(np.percentile(rms_db, 20))
        spikes = 0
        for s in range(len(y) // sr):
            seg = y[s * sr:(s + 1) * sr]
            fft = np.abs(np.fft.rfft(seg))
            freqs = np.fft.rfftfreq(len(seg), 1 / sr)
            band = (freqs >= 40) & (freqs <= 260)
            if float(np.max(fft[band]) / (np.median(fft[band]) + 1e-9)) > 22:
                spikes += 1
        if p20 > -52.0 or spikes >= 3:
            print(f"  ⚠️ CẢNH BÁO TIẾNG Ù/NỀN GIẢ ở {mp3_path.name}: floor p20={p20:.1f}dB · tonal_spikes={spikes} — NÊN XÓA CACHE ĐOẠN NÀY VÀ THU LẠI!")
    except Exception:
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--voice-id")
    ap.add_argument("--model")
    ap.add_argument("--pause", type=float, default=0.7)
    ap.add_argument("--max-chars", type=int, default=1350)
    ap.add_argument("--stability", type=float, default=0.5)
    ap.add_argument("--similarity", type=float, default=0.75)
    ap.add_argument("--env", default=str(ROOT / ".env"))
    a = ap.parse_args()
    cfg = json.loads((ROOT / "channel.config.json").read_text(encoding="utf-8")).get("voice", {})
    voice = a.voice_id or cfg.get("elevenlabs_voice_id")
    model = a.model or cfg.get("model_id") or "eleven_multilingual_v2"
    parts = chunks(tts_text(a.script), a.max_chars)
    n_chars = sum(len(p) for p in parts)
    n_words = sum(len(p.split()) for p in parts)
    print(f"{n_words} từ · {n_chars} ký tự · {len(parts)} lần gọi · model {model} · voice {'(chưa có)' if not voice else voice[:6] + '…'}")
    if not a.go:
        print("Chỉ ước tính. Thêm --go để thu thật (tốn ký tự ElevenLabs bằng số ký tự trên).")
        return
    if not voice:
        sys.exit("thiếu voice_id: thêm --voice-id hoặc channel.config.json → voice.elevenlabs_voice_id")
    key = load_key(a.env)
    vdir = pathlib.Path(a.script).resolve().parent / "voice"
    cdir = vdir / "chunks"
    cdir.mkdir(parents=True, exist_ok=True)
    gap = cdir / f"gap_{a.pause:.2f}.mp3"
    if not gap.exists():
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{a.pause}", "-c:a", "libmp3lame", "-b:a", "128k", str(gap)], check=True)
    words, files, off = [], [], 0.0
    for i, text in enumerate(parts):
        h = hashlib.sha1(f"{model}|{voice}|{a.stability}|{a.similarity}|{text}".encode()).hexdigest()[:10]
        mp3, aj = cdir / f"{i:02d}_{h}.mp3", cdir / f"{i:02d}_{h}.json"
        if not (mp3.exists() and aj.exists()):
            audio, align = call(key, voice, model, text, parts[i - 1] if i else "", parts[i + 1] if i + 1 < len(parts) else "", a.stability, a.similarity)
            mp3.write_bytes(audio)
            aj.write_text(json.dumps(align), encoding="utf-8")
            print(f"  đoạn {i + 1}/{len(parts)} thu xong ({len(text)} ký tự)")
        else:
            print(f"  đoạn {i + 1}/{len(parts)} dùng cache")
        check_chunk_hum(mp3)
        words += words_of(json.loads(aj.read_text(encoding="utf-8")), off)
        files.append(mp3)
        off += probe(mp3)
        if i + 1 < len(parts):
            files.append(gap)
            off += a.pause
    lst = cdir / "list.txt"
    lst.write_text("\n".join(f"file '{f.as_posix()}'" for f in files), encoding="utf-8")
    out = vdir / "voice.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c:a", "libmp3lame", "-b:a", "128k", str(out)], check=True)
    dur = probe(out)
    wpm = round(len(words) / (dur / 60), 1) if dur else 0
    (vdir / "voice.words.json").write_text(json.dumps({"words": words, "wpm": wpm, "duration": round(dur, 2), "model": model}, ensure_ascii=False), encoding="utf-8")
    (vdir / "voice.srt").write_text(srt(words), encoding="utf-8")
    drift = abs(len(words) - n_words)
    print(f"-> {out} · {dur:.1f}s · {len(words)} từ · {wpm} từ/phút" + (f" · ⚠️ lệch {drift} từ so với kịch bản" if drift > 3 else ""))
    print("Ghi wpm này vào video-map.json (bible mục 14.1).")


if __name__ == "__main__":
    main()
