"""Ghép chữ thumbnail 109 (big-idea-109-avocado-seed-after-sprouting) lên nền sạch (L29).
Spec: thumbnail-prompts.md.

python -X utf8 scripts/big-idea-109-avocado-seed-after-sprouting/thumb109.py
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
    im = top_shade(im, 275, 175)
    d = ImageDraw.Draw(im)
    # PA1 (R3 9.5/10 — render chính): BROWN LEAF TIPS? / FLUSH THE SALT
    txt_center(d, 8, "BROWN LEAF TIPS?", 112, YEL, 11)
    txt_center(d, 130, "FLUSH THE SALT", 88, WHITE, 9)
    # Red dashed circle highlighting crisp brown leaf tips + white salt crust on left
    dashed_ring(d, 355, 425, 118, 92, RED, width=8)
    curved_arrow(d, (475, 405), (595, 360), (725, 405), YEL, width=11)
    # Before -> After badges (bottom corners clear of pots)
    badge(d, 105, 620, False)
    badge(d, 1175, 620, True)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.14, con=1.08)
    im = top_shade(im, 275, 175)
    d = ImageDraw.Draw(im)
    # PA2 (R3 update — Test & Compare): DROOPY IN WET SOIL? / ROOTS NEED AIR
    txt_center(d, 8, "DROOPY IN WET SOIL?", 102, YEL, 10)
    txt_center(d, 128, "ROOTS NEED AIR", 88, WHITE, 9)
    # Red dashed circle highlighting soggy soil & standing saucer water on left
    dashed_ring(d, 330, 565, 155, 105, RED, width=8)
    curved_arrow(d, (485, 510), (600, 445), (735, 470), YEL, width=11)
    badge(d, 105, 620, False)
    badge(d, 1175, 620, True)
    im.save(out, quality=92)


if __name__ == "__main__":
    art = pathlib.Path(r"C:\Users\admin\.gemini\antigravity\brain\fcdc6296-2a99-44fb-bb55-2437a846a7bd")
    src_a = art / "avocado_sapling_split_plate_v2_1797308565338.jpg"
    src_b = art / "avocado_sapling_split_thumbnail_final_1797308559105.jpg"
    if src_a.exists():
        Image.open(src_a).convert("RGB").save(HERE / "thumbnail-a-clean.png")
    if src_b.exists():
        Image.open(src_b).convert("RGB").save(HERE / "thumbnail-b-clean.png")

    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg", quality=90)
    print("Thumbnails A & B (+ 200px) rendered cleanly!")
