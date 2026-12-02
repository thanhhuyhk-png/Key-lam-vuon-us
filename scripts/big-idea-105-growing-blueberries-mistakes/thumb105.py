"""Ghép chữ thumbnail 105 lên nền sạch Muse (L29). Spec: thumbnail-prompts.md.

python -X utf8 scripts/big-idea-105-growing-blueberries-mistakes/thumb105.py <a-clean.png> <b-clean.png> <outdir>
"""
import math
import pathlib
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from garden_thumb_real import IMP, YEL, WHITE, RED, W, H, cover, punch, badge  # noqa: E402

BLK = (0, 0, 0)


def shade(im, x0, x1, alpha, flip=False, y1=H):
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for x in range(x0, x1):
        t = (x - x0) / max(1, x1 - x0)
        gd.line([(x, 0), (x, y1)], fill=int(alpha * ((t if flip else 1 - t) ** 1.2)))
    return Image.composite(Image.new("RGB", (W, H), BLK), im, g)


def txt(d, xy, s, size, fill, stroke):
    d.text(xy, s, font=IMP(size), fill=fill, stroke_width=stroke, stroke_fill=BLK)


def curved_arrow(d, p0, p1, p2, color, width=12):
    pts = [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / 30 for i in range(31)]]
    d.line(pts, fill=BLK, width=width + 8, joint="curve")
    d.line(pts, fill=color, width=width, joint="curve")
    (x1, y1), (x2, y2) = pts[-4], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    tip = [(x2, y2), (x2 - 42 * math.cos(a - 0.45), y2 - 42 * math.sin(a - 0.45)), (x2 - 42 * math.cos(a + 0.45), y2 - 42 * math.sin(a + 0.45))]
    d.polygon(tip, fill=color, outline=BLK)


def dashed_ring(d, cx, cy, rx, ry, color, width=9):
    for k in range(0, 360, 12):
        a0, a1 = math.radians(k), math.radians(k + 7)
        d.line([(cx + rx * math.cos(a0), cy + ry * math.sin(a0)), (cx + rx * math.cos(a1), cy + ry * math.sin(a1))], fill=color, width=width)


def num_badge(d, cx, cy, s):
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=YEL, outline=WHITE, width=7)
    f = IMP(62)
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, cy - 40), s, font=f, fill=BLK)


def thumb_a(src, out):
    im = shade(punch(cover(Image.open(src).convert("RGB"), W, H)), 0, int(W * 0.5), 120)
    d = ImageDraw.Draw(im)
    txt(d, (40, 18), "YELLOW", 132, YEL, 11)
    txt(d, (40, 150), "LEAVES?", 132, YEL, 11)
    txt(d, (44, 308), "#1 OF 4 CAUSES", 74, WHITE, 8)
    dashed_ring(d, 1010, 215, 250, 215, RED)
    curved_arrow(d, (470, 470), (600, 470), (700, 320), YEL)
    num_badge(d, 120, 600, "1/4")
    im.save(out, quality=92)


def thumb_b(src, out):
    im = punch(cover(Image.open(src).convert("RGB"), W, H))
    im = shade(im, 0, int(W * 0.5), 110, y1=300)
    d = ImageDraw.Draw(im)
    txt(d, (36, 14), "ONE BUSH?", 112, YEL, 10)
    txt(d, (40, 134), "OR TWO?", 112, WHITE, 10)
    badge(d, 110, H - 92, False)
    badge(d, W - 110, H - 92, True)
    im.save(out, quality=92)


if __name__ == "__main__":
    a, b, o = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3])
    o.mkdir(parents=True, exist_ok=True)
    thumb_a(a, o / "thumbnail-a.jpg")
    thumb_b(b, o / "thumbnail-b.jpg")
    for n in ("a", "b"):
        Image.open(o / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(o / f"thumbnail-{n}-200px.jpg")
    print("ok")
