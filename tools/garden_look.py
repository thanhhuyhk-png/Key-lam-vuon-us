"""Ba look màu Garden Doc (references/garden-doc-visual-bible.md mục 3) dưới dạng bộ lọc ffmpeg + đo số liệu để QC.

Usage:
    python -X utf8 tools/garden_look.py list
    python -X utf8 tools/garden_look.py measure <clip_or_video> [--look GD-Day-Natural]   -> luma TB, p10/p90, bão hoà; so với đích bible 3.1
    python -X utf8 tools/garden_look.py preview <clip> <look> <out.jpg>                    -> 1 khung trước | sau, để duyệt bằng mắt
garden_cut.py import LOOKS để áp khi render (trường "look" của cảnh, mặc định "look" ở đầu map).
"""
import json
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

# Rào xanh lá: hạ bão hoà nhóm vàng/xanh lá (chống neon); nâng sàn đen (không bóp đen cho TV); hạ điểm sáng.
LOOKS = {
    "GD-Day-Natural": "eq=contrast=1.07:saturation=1.06,colorbalance=rm=0.02:bm=-0.02,"
                      "huesaturation=saturation=-0.12:colors=y+g,curves=all='0/0.05 0.5/0.5 1/0.94'",
    "GD-Golden-Hour": "colortemperature=temperature=4800:mix=0.6,eq=contrast=1.03:saturation=1.02,"
                      "huesaturation=saturation=-0.10:colors=g,curves=all='0/0.05 0.5/0.5 1/0.90'",
    "GD-Holiday-Interior": "colortemperature=temperature=4500:mix=0.4,eq=contrast=1.05:saturation=0.95:gamma=0.98,"
                           "huesaturation=saturation=-0.15:colors=g+c,curves=all='0/0.05 0.5/0.49 1/0.88'",
}
# Đích (thang 0–255 trên kênh Y): luma TB, p10 tối thiểu (thay p2), p90 tối đa (thay p98) — signalstats chỉ có YLOW/YHIGH = p10/p90.
TARGET = {"GD-Day-Natural": (105, 135, 20, 225), "GD-Golden-Hour": (90, 120, 18, 220), "GD-Holiday-Interior": (85, 115, 18, 215)}


def measure(path, look=None):
    vf = (LOOKS[look] + "," if look else "") + "fps=1,signalstats,metadata=print:file=-"
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-t", "30", "-vf", vf, "-f", "null", "-"], capture_output=True, text=True,
                         encoding="utf-8", errors="ignore").stdout
    vals = {"YAVG": [], "YLOW": [], "YHIGH": [], "SATAVG": []}
    for line in out.splitlines():
        for k in vals:
            if f"signalstats.{k}=" in line:
                vals[k].append(float(line.split("=")[1]))
    return {k: round(sum(v) / len(v), 1) if v else None for k, v in vals.items()}


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("list", "measure", "preview"):
        sys.exit(__doc__)
    if sys.argv[1] == "list":
        print(json.dumps(LOOKS, indent=1))
        return
    if sys.argv[1] == "measure":
        look = sys.argv[sys.argv.index("--look") + 1] if "--look" in sys.argv else None
        r = measure(sys.argv[2], look)
        print(f"luma TB {r['YAVG']} · p10 {r['YLOW']} · p90 {r['YHIGH']} · bão hoà TB {r['SATAVG']}" + (f" (sau {look})" if look else ""))
        if look:
            lo, hi, floor, top = TARGET[look]
            bad = []
            if r["YAVG"] is not None and not lo <= r["YAVG"] <= hi:
                bad.append(f"luma TB ngoài {lo}–{hi}")
            if r["YLOW"] is not None and r["YLOW"] < floor:
                bad.append(f"vùng tối dưới {floor} (bóp đen trên TV)")
            if r["YHIGH"] is not None and r["YHIGH"] > top:
                bad.append(f"vùng sáng trên {top}")
            print("ĐẠT" if not bad else "CẦN CHỈNH: " + "; ".join(bad))
        return
    clip, look, out = sys.argv[2], sys.argv[3], sys.argv[4]
    fc = f"[0:v]scale=960:-2,split[a][b];[b]{LOOKS[look]}[g];[a][g]hstack"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1", "-i", clip, "-frames:v", "1", "-filter_complex", fc, out], check=True)
    print("->", out)


if __name__ == "__main__":
    main()
