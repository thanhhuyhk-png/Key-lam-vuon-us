"""QC chuyển động: bắt lỗi GIẬT (khung bị nhân đôi do đổi fps, lia máy lắc) trên bản dựng Garden US.

Usage:
    python -X utf8 tools/garden_qc_motion.py scripts/<video>/build/final.mp4 [--shotlist scripts/<video>/footage/shotlist.csv] [--n 16] [--clips <thư mục clip AI>]

Cách đo (không cần mắt người):
  1. Lấy ~N cửa sổ 1,5 s trên các shot hình thật/AI (bỏ thẻ đồ hoạ G) rải đều video.
  2. Mỗi cửa sổ: tỉ lệ KHUNG TRÙNG (hiệu hai khung liền kề < 0,15) và độ lệch chuẩn của dịch chuyển ngang mỗi khung (phaseCorrelate).
  3. Nếu có --clips: so fps clip gốc với fps bản dựng. Khác nhau mà không chia hết (24→30) = nguyên nhân giật số 1.
PASS khi: khung trùng ≤ 3 % và không cửa sổ nào có hình mẫu «3 bước + 1 đứng» (đổi fps kiểu 24→30).
Bài học 02/12/2026 (video 105): clip Muse 24 fps xuất ở 30 fps bằng fps=30 → 18 % khung trùng, dx lặp -2,9 -2,9 -2,9 0,0 (đứng mỗi khung thứ 4–5, giật 6 Hz).
Xuất ở 24 fps: 0 % trùng, độ lệch chuẩn dx 0,31 (mượt).
"""
import argparse
import csv
import pathlib
import subprocess
import sys

import cv2
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")


def probe(path, entry="r_frame_rate"):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", f"stream={entry}", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True)
    v = r.stdout.strip().split(",")[0]
    if "/" in v:
        a, b = v.split("/")
        return float(a) / float(b) if float(b) else 0.0
    return float(v or 0)


def window(path, start, dur, scale=0.25):
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.set(cv2.CAP_PROP_POS_MSEC, start * 1000)
    fr = []
    for _ in range(int(dur * fps) + 1):
        ok, f = cap.read()
        if not ok:
            break
        fr.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), None, fx=scale, fy=scale).astype(np.float32))
    cap.release()
    return fps, fr


def measure(fr):
    if len(fr) < 8:
        return None
    d = [float(np.mean(np.abs(fr[i + 1] - fr[i]))) for i in range(len(fr) - 1)]
    dx = np.array([cv2.phaseCorrelate(fr[i], fr[i + 1])[0][0] for i in range(len(fr) - 1)])
    dup = sum(1 for x in d if x < 0.15)
    # hình mẫu đổi fps: cứ 4–5 khung lại có 1 khung dx≈0 trong khi các khung kia dịch cùng chiều
    mov = np.abs(dx) > 0.8
    stall = int(sum(1 for i in range(len(dx)) if abs(dx[i]) < 0.15 and mov[max(0, i - 2):i + 3].sum() >= 3))
    return {"dup": dup / len(d), "std": float(dx.std()), "stall": stall, "n": len(d)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--shotlist")
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--clips")
    a = ap.parse_args()
    vid = pathlib.Path(a.video)
    out_fps = probe(vid)
    def sdur(kind):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", kind, "-show_entries", "stream=duration", "-of", "csv=p=0", str(vid)], capture_output=True, text=True)
        try:
            return float(r.stdout.strip().split(",")[0])
        except ValueError:
            return 0.0
    dv, da = sdur("v:0"), sdur("a:0")
    stream_bad = da > 0 and abs(dv - da) > 0.5
    print(f"luồng hình {dv:.1f}s · luồng tiếng {da:.1f}s" + (" 🔴 HÌNH NGẮN HƠN TIẾNG → hình đứng yên ở cuối" if stream_bad else " ✓"))
    print(f"bản dựng: {vid.name} · {out_fps:g} fps")
    wins = []
    if a.shotlist:
        rows = list(csv.DictReader(open(a.shotlist, encoding="utf-8-sig")))
        cand = [(float(r["start"]), float(r["end"])) for r in rows if r.get("type") != "G" and float(r["end"]) - float(r["start"]) >= 1.8]
        step = max(1, len(cand) // a.n)
        wins = [(s + 0.15, 1.5) for s, e in cand[::step][:a.n]]
    else:
        total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(vid)],
                                     capture_output=True, text=True).stdout.strip() or 0)
        wins = [(total * (i + 0.5) / a.n, 1.5) for i in range(a.n)]
    fps_warn = []
    if stream_bad:
        fps_warn.append(f"luồng hình ({dv:.1f}s) ngắn hơn luồng tiếng ({da:.1f}s) → cuối video đứng hình (part rỗng trong build/parts?)")
    if a.shotlist:
        # Cắt liền mạch: hai shot liền nhau cùng clip mà điểm vào nhảy tiến/lùi > 0,1 s = nhảy cóc chuyển động (giật tại điểm cắt).
        rows_s = list(csv.DictReader(open(a.shotlist, encoding="utf-8-sig")))
        jumps = []
        for x, y in zip(rows_s, rows_s[1:]):
            if x["type"] != "G" and y["type"] != "G" and x["file"] == y["file"] and x["file"]:
                gap = float(y["in"]) - (float(x["in"]) + float(x["end"]) - float(x["start"]))
                if abs(gap) > 0.1:
                    jumps.append((y["scene"], round(float(y["start"]), 1), round(gap, 2)))
        print(f"điểm cắt nhảy cóc trong cùng clip: {len(jumps)}" + (f" (vd {jumps[:3]})" if jumps else ""))
        if jumps:
            fps_warn.append(f"{len(jumps)} điểm cắt liền nhau cùng clip bị nhảy tiến/lùi > 0,1 s → giật tại điểm cắt (cần in = in trước + độ dài shot)")
    if a.clips:
        seen = {}
        for f in sorted(pathlib.Path(a.clips).glob("*.mp4"))[:40]:
            seen[f.name] = probe(f)
        rates = sorted(set(round(v, 2) for v in seen.values()))
        print(f"fps clip gốc: {rates}")
        for r in rates:
            if r and abs(out_fps - r) > 0.01 and (out_fps / r) % 1 > 0.01:
                fps_warn.append(f"clip {r:g} fps → xuất {out_fps:g} fps (không chia hết) = KHUNG NHÂN ĐÔI KHÔNG ĐỀU → giật")
    wins += [(max(0.0, dv - 12), 1.5), (max(0.0, dv - 40), 1.5)]  # luôn kiểm phần cuối video
    bad, tot_dup, rows_out = 0, [], []
    for s, d in wins:
        _, fr = window(vid, s, d)
        m = measure(fr)
        if not m:
            continue
        tot_dup.append(m["dup"])
        flag = m["dup"] > 0.03 or m["stall"] >= 2
        bad += flag
        rows_out.append(f"  {s:7.1f}s  trùng {100 * m['dup']:4.0f}%  σdx {m['std']:.2f}  đứng-giữa-chuyển-động {m['stall']}  {'❌' if flag else '✅'}")
    print("\n".join(rows_out))
    mean = 100 * float(np.mean(tot_dup)) if tot_dup else 0
    print(f"trung bình khung trùng: {mean:.1f}% · cửa sổ lỗi: {bad}/{len(tot_dup)}")
    for w in fps_warn:
        print("🔴", w)
    ok = bad == 0 and mean <= 3 and not fps_warn
    print("PASS" if ok else "FAIL — giật: dựng ở fps gốc của clip (24), tắt Ken Burns, đừng dùng fps=30 cho clip 24 fps")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
