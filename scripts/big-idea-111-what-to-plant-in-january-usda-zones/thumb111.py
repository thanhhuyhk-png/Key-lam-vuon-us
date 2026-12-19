"""Ghép chữ thumbnail 111 (big-idea-111-what-to-plant-in-january-usda-zones) lên nền sạch (L29).
Spec: thumbnail-prompts.md & R3-v2 (9.4/10).

python -X utf8 scripts/big-idea-111-what-to-plant-in-january-usda-zones/thumb111.py
"""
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


def thumb_a(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.15, con=1.08)
    im = top_shade(im, 270, 200)
    d = ImageDraw.Draw(im)
    # Clean vertical divider (NO curved arrow per R3-v2)
    center_split_line(d, y_start=240)
    # PA1 (Primary, R3-v2 9.5/10): TOO EARLY? / GROW THESE (0% overlap with Title A & #110)
    txt_center(d, 4, "TOO EARLY?", 124, YEL, 12)
    txt_center(d, 132, "GROW THESE", 104, WHITE, 10)
    # Bold red dashed ring (8px) around spindly leaning tomato stems on left
    dashed_ring(d, 265, 430, 170, 125, RED, width=8)
    # Clean ❌ / ✅ badges (right badge raised well clear of YouTube duration pill)
    badge(d, 105, 615, False)
    badge(d, 1175, 565, True)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.16, con=1.08)
    im = top_shade(im, 270, 195)
    d = ImageDraw.Draw(im)
    # Clean vertical divider, ZERO corner labels per R3-v2
    center_split_line(d, y_start=240)
    # PA2 (Test & Compare, R3-v2 9.0/10): INDOORS VS OUT / COLD OR WARM?
    txt_center(d, 6, "INDOORS VS OUT", 114, YEL, 11)
    txt_center(d, 132, "COLD OR WARM?", 98, WHITE, 10)
    im.save(out, quality=92)


if __name__ == "__main__":
    art = pathlib.Path(r"C:\Users\admin\.gemini\antigravity\brain\77392b9c-f3a7-448d-8b91-7ab6045e8e6b")
    src_a = art / "ep111_pa1_seedling_split_base_1797432699335.jpg"
    src_b = art / "ep111_pa2_clean_plate_1797432705244.jpg"
    if src_a.exists():
        Image.open(src_a).convert("RGB").save(HERE / "thumbnail-a-clean.png")
    if src_b.exists():
        Image.open(src_b).convert("RGB").save(HERE / "thumbnail-b-clean.png")

    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg", quality=90)
    print("Thumbnails 111 A & B (+ 200px) rendered cleanly!")
