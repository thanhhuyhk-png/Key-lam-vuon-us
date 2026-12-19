"""Ghép chữ thumbnail 108 (remake-003-honeyberry-vs-raspberries) lên nền sạch (L29).
Spec: thumbnail-prompts.md.

python -X utf8 scripts/remake-003-honeyberry-vs-raspberries/thumb108.py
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
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.16, con=1.10)
    im = top_shade(im, 315, 165)
    d = ImageDraw.Draw(im)
    # PA1 (R3 v2 8/10 — render chính): SURVIVES -40°F / BEATS 19°F FROST
    txt_center(d, 10, "SURVIVES -40°F", 126, YEL, 11)
    txt_center(d, 144, "BEATS 19°F FROST", 86, WHITE, 9)
    # Red dashed circle around frostbitten dead raspberry tips on left + curved yellow arrow pointing toward lush honeyberries
    dashed_ring(d, 415, 360, 125, 120, RED, width=8)
    curved_arrow(d, (540, 390), (630, 445), (710, 410), YEL, width=11)
    # Before -> After badges (bottom corners, avoiding the halved crimson berry at bottom-right!)
    badge(d, 110, 625, False)
    badge(d, 1175, 475, True)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H), sat=1.16, con=1.10)
    im = top_shade(im, 315, 165)
    d = ImageDraw.Draw(im)
    # PA2 (R3 v2 Before->After): HARDY TO -40°F / NO SUCKERS
    txt_center(d, 10, "HARDY TO -40°F", 124, YEL, 11)
    txt_center(d, 144, "NO SUCKERS", 96, WHITE, 10)
    # Red dashed circle on spreading raspberry runners creeping into lawn left + curved yellow arrow pointing to tidy honeyberry clump
    dashed_ring(d, 385, 515, 145, 110, RED, width=8)
    curved_arrow(d, (525, 505), (610, 550), (695, 485), YEL, width=11)
    # Before -> After badges (bottom-left and right side clear of halved berry)
    badge(d, 110, 625, False)
    badge(d, 1175, 475, True)
    im.save(out, quality=92)


if __name__ == "__main__":
    # Convert artifact JPG clean plates into local PNG clean plates if needed
    art = pathlib.Path(r"C:\Users\admin\.gemini\antigravity\brain\7fab6f64-d88c-416f-9504-a7616926f011")
    src_a = art / "thumbnail_a_clean_v2_1797264093384.jpg"
    src_b = art / "thumbnail_b_clean_v2_1797264038003.jpg"
    if src_a.exists() and not (HERE / "thumbnail-a-clean.png").exists():
        Image.open(src_a).convert("RGB").save(HERE / "thumbnail-a-clean.png")
    if src_b.exists() and not (HERE / "thumbnail-b-clean.png").exists():
        Image.open(src_b).convert("RGB").save(HERE / "thumbnail-b-clean.png")

    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg", quality=90)
    print("Thumbnails A & B (+ 200px) rendered cleanly!")
