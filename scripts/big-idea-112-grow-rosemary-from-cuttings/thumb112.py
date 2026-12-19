"""Ghép chữ thumbnail 112 (big-idea-112-grow-rosemary-from-cuttings) lên nền sạch (L29).
Spec: thumbnail-prompts.md & R3-v2 (PA1 9/10, PA2 8/10).

python -X utf8 scripts/big-idea-112-grow-rosemary-from-cuttings/thumb112.py
"""
import math
import pathlib
import sys

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
sys.path.insert(0, str(HERE.parents[1] / "scripts" / "big-idea-105-growing-blueberries-mistakes"))
from thumb105 import dashed_ring  # noqa: E402
from garden_thumb_real import YEL, WHITE, RED, W, H, cover, punch, badge, IMP  # noqa: E402

BLK = (0, 0, 0)


def top_shade(im, y_max, alpha):
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for y in range(0, y_max):
        t = 1.0 - (y / max(1, y_max))
        gd.line([(0, y), (W, y)], fill=int(alpha * (t ** 1.15)))
    return Image.composite(Image.new("RGB", (W, H), BLK), im, g)


def txt_center(d, cy, s, size, fill, stroke):
    f = IMP(size)
    w = d.textlength(s, font=f)
    x = (W - w) / 2
    d.text((x + 5, cy + 5), s, font=f, fill=BLK, stroke_width=stroke, stroke_fill=BLK)
    d.text((x, cy), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLK)


def center_split_line(d, y_start=235):
    cx = W // 2
    d.rectangle([cx - 5, y_start, cx + 5, H], fill=BLK)
    d.rectangle([cx - 2, y_start, cx + 2, H], fill=WHITE)


def bold_arrow(d, x1, y1, x2, y2, fill=YEL, width=10, head=28):
    # black outline behind arrow for high TV/mobile contrast
    ang = math.atan2(y2 - y1, x2 - x1)
    bx = x2 - head * 0.85 * math.cos(ang)
    by = y2 - head * 0.85 * math.sin(ang)
    left = (x2 - head * math.cos(ang - 0.55), y2 - head * math.sin(ang - 0.55))
    right = (x2 - head * math.cos(ang + 0.55), y2 - head * math.sin(ang + 0.55))
    d.line([(x1, y1), (bx, by)], fill=BLK, width=width + 8)
    d.polygon([(x2 + 2 * math.cos(ang), y2 + 2 * math.sin(ang)), left, right], fill=BLK, outline=BLK, width=6)
    d.line([(x1, y1), (bx, by)], fill=fill, width=width)
    d.polygon([(x2, y2), left, right], fill=fill)


def thumb_a(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.15, con=1.08)
    im = top_shade(im, 270, 205)
    d = ImageDraw.Draw(im)
    center_split_line(d, y_start=235)
    # PA1 (Primary, R3-v2 9/10): MUSHY BASE? / CLEAN ROOTS (0% overlap with Title A/B/C)
    txt_center(d, 4, "MUSHY BASE?", 124, YEL, 12)
    txt_center(d, 132, "CLEAN ROOTS", 104, WHITE, 10)
    # Thick red dashed ring around darkened mushy submerged stem in left jar
    dashed_ring(d, 265, 505, 130, 95, RED, width=8)
    # Bold yellow arrow guiding eye from rot to crisp white roots on right perlite pot
    bold_arrow(d, 415, 500, 790, 445, fill=YEL, width=10, head=30)
    # Clean ❌ / ✅ badges (right badge raised well clear of YouTube duration pill)
    badge(d, 105, 615, False)
    badge(d, 1175, 555, True)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.16, con=1.08)
    im = top_shade(im, 270, 200)
    d = ImageDraw.Draw(im)
    # PA2 (Test & Compare, R3-v2 8/10): $3 STORE PACK / STRONG ROOTS
    txt_center(d, 6, "$3 STORE PACK", 118, YEL, 12)
    txt_center(d, 132, "STRONG ROOTS", 100, WHITE, 10)
    # Red dashed ring around fresh green sprig in plain clamshell pack
    dashed_ring(d, 415, 505, 195, 90, RED, width=8)
    # Bold yellow arrow from clamshell sprig to crisp white roots on clay perlite pot
    bold_arrow(d, 615, 480, 785, 495, fill=YEL, width=10, head=28)
    # Check badge cleanly clear of YouTube duration pill
    badge(d, 1175, 555, True)
    im.save(out, quality=92)


if __name__ == "__main__":
    art = pathlib.Path(r"C:\Users\admin\.gemini\antigravity\brain\ca6143af-e172-4a1d-bb98-435ead19b761")
    src_a = art / "thumbnail_a_clean_1797663545800.jpg"
    src_b = art / "thumbnail_b_clean_v2_1797663574800.jpg"
    if src_a.exists():
        Image.open(src_a).convert("RGB").save(HERE / "thumbnail-a-clean.png")
    if src_b.exists():
        Image.open(src_b).convert("RGB").save(HERE / "thumbnail-b-clean.png")

    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg", quality=90)
    print("Thumbnails 112 A & B (+ 200px) rendered cleanly!")
