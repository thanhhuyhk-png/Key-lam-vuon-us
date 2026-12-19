"""Ghép chữ thumbnail 107 lên nền sạch (L29). Spec: thumbnail-prompts.md.

python -X utf8 scripts/big-idea-107-low-light-plants-in-water/thumb107.py
"""
import math
import pathlib
import sys

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
sys.path.insert(0, str(HERE.parents[1] / "scripts" / "big-idea-105-growing-blueberries-mistakes"))
from thumb105 import shade, txt, curved_arrow, dashed_ring  # noqa: E402
from garden_thumb_real import YEL, WHITE, RED, GREEN, W, H, cover, punch, badge  # noqa: E402

BLK = (0, 0, 0)


def top_shade(im, y_max, alpha):
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for y in range(0, y_max):
        t = 1.0 - (y / max(1, y_max))
        gd.line([(0, y), (W, y)], fill=int(alpha * (t ** 1.15)))
    return Image.composite(Image.new("RGB", (W, H), BLK), im, g)


def txt_center(d, cy, s, size, fill, stroke):
    from garden_thumb_real import IMP
    f = IMP(size)
    w = d.textlength(s, font=f)
    x = (W - w) / 2
    # Soft drop shadow + crisp outline for 200px & Smart TV contrast
    d.text((x + 5, cy + 5), s, font=f, fill=BLK, stroke_width=stroke, stroke_fill=BLK)
    d.text((x, cy), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLK)


def txt_shadow(d, xy, s, size, fill, stroke):
    from garden_thumb_real import IMP
    f = IMP(size)
    d.text((xy[0] + 5, xy[1] + 5), s, font=f, fill=BLK, stroke_width=stroke, stroke_fill=BLK)
    d.text(xy, s, font=f, fill=fill, stroke_width=stroke, stroke_fill=BLK)


def thumb_a(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.18, con=1.10)
    im = top_shade(im, 310, 145)
    d = ImageDraw.Draw(im)
    # 2-tier ALL CAPS centered cleanly in dark upper band (PA1 — R3 9/10)
    txt_center(d, 10, "CLOUDY JAR?", 132, YEL, 11)
    txt_center(d, 146, "CLEAN WHITE ROOTS", 84, WHITE, 9)
    # Visual cues: red dashed circle on submerged decaying leaves in left jar, curved yellow arrow -> white roots in right jar
    dashed_ring(d, 462, 565, 92, 92, RED, width=8)
    curved_arrow(d, (555, 595), (650, 635), (735, 585), YEL, width=11)
    # Before -> After badges (bottom corners)
    badge(d, 275, 625, False)
    badge(d, 1025, 625, True)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.16, con=1.10)
    # Dark scrim upper-left for ultra-legible 2-tier text
    im = shade(im, 0, int(W * 0.56), 140, y1=390)
    d = ImageDraw.Draw(im)
    txt_shadow(d, (36, 22), "ROTTING", 124, YEL, 11)
    txt_shadow(d, (36, 146), "ROOTS?", 124, YEL, 11)
    txt_shadow(d, (40, 290), "CLEAN JAR FIX", 76, WHITE, 9)
    # Red ring + X on cloudy jar lower-left; green ring + checkmark on bare clean stem & white roots right
    dashed_ring(d, 232, 575, 92, 108, RED, width=8)
    badge(d, 128, 635, False)
    dashed_ring(d, 765, 365, 86, 115, GREEN, width=8)
    badge(d, 1020, 625, True)
    curved_arrow(d, (335, 575), (505, 565), (665, 430), YEL, width=11)
    im.save(out, quality=92)


if __name__ == "__main__":
    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg", quality=90)
    print("Thumbnails A & B (+ 200px) rendered cleanly!")
