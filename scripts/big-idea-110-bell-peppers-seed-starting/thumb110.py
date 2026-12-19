"""Ghép chữ thumbnail 110 (big-idea-110-bell-peppers-seed-starting) lên nền sạch (L29).
Spec: thumbnail-prompts.md & R3-v2 (9/10).

python -X utf8 scripts/big-idea-110-bell-peppers-seed-starting/thumb110.py
"""
import pathlib
import sys

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
sys.path.insert(0, str(HERE.parents[1] / "scripts" / "big-idea-105-growing-blueberries-mistakes"))
from thumb105 import curved_arrow, dashed_ring  # noqa: E402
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


def thumb_a(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.14, con=1.08)
    im = top_shade(im, 275, 185)
    d = ImageDraw.Draw(im)
    # PA1 (Primary, R3-v2 9/10): BARE SOIL IN JAN? / CHECK THIS FIRST
    txt_center(d, 8, "BARE SOIL IN JAN?", 112, YEL, 11)
    txt_center(d, 130, "CHECK THIS FIRST", 88, WHITE, 9)
    # Red dashed circle around digital soil probe thermometer in bare soil
    dashed_ring(d, 250, 415, 108, 138, RED, width=8)
    # Bold yellow arrow sweeping from thermometer/bare tray -> healthy green seedlings
    curved_arrow(d, (375, 410), (545, 345), (715, 405), YEL, width=11)
    # Before -> After badges (high enough on right to stay 100% clear of YouTube duration pill)
    badge(d, 105, 610, False)
    badge(d, 1175, 575, True)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.14, con=1.08)
    im = top_shade(im, 275, 185)
    d = ImageDraw.Draw(im)
    # PA2 (Test & Compare): STALLED IN JAN? / DO THIS DAY ZERO
    txt_center(d, 8, "STALLED IN JAN?", 112, YEL, 11)
    txt_center(d, 130, "DO THIS DAY ZERO", 88, WHITE, 9)
    # Red dashed circle highlighting the two weak leaning sprouts in bare cells
    dashed_ring(d, 245, 485, 115, 86, RED, width=8)
    curved_arrow(d, (375, 455), (545, 380), (715, 425), YEL, width=11)
    badge(d, 105, 610, False)
    badge(d, 1175, 575, True)
    im.save(out, quality=92)


if __name__ == "__main__":
    art = pathlib.Path(r"C:\Users\admin\.gemini\antigravity\brain\77392b9c-f3a7-448d-8b91-7ab6045e8e6b")
    src_a = art / "thumbnail_a_clean_1797422168905.jpg"
    src_b = art / "thumbnail_b_clean_1797422064530.jpg"
    if src_a.exists():
        Image.open(src_a).convert("RGB").save(HERE / "thumbnail-a-clean.png")
    if src_b.exists():
        Image.open(src_b).convert("RGB").save(HERE / "thumbnail-b-clean.png")

    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg", quality=90)
    print("Thumbnails 110 A & B (+ 200px) rendered cleanly!")
