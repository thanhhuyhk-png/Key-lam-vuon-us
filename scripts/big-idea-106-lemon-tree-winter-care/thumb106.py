"""Ghép chữ thumbnail 106 lên khung sạch (L29). Spec: thumbnail-prompts.md.
python -X utf8 scripts/big-idea-106-lemon-tree-winter-care/thumb106.py
Nền sạch = khung trích từ clip AI đã QC (106-06 n190 · 106-80-2 n232), không gửi thêm Muse."""
import pathlib, sys
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
sys.path.insert(0, str(HERE.parents[1] / "scripts" / "big-idea-105-growing-blueberries-mistakes"))
from thumb105 import shade, txt, curved_arrow, dashed_ring  # noqa
from garden_thumb_real import YEL, WHITE, RED, W, H, cover, punch  # noqa


def thumb_a(src, out):
    im = shade(punch(cover(Image.open(src).convert("RGB"), W, H)), 0, int(W * 0.55), 150)
    d = ImageDraw.Draw(im)
    txt(d, (36, 16), "STILL", 124, YEL, 11)
    txt(d, (36, 134), "SOGGY?", 124, YEL, 11)
    txt(d, (40, 292), "$0 DECEMBER FIX", 66, WHITE, 8)
    dashed_ring(d, 585, 125, 120, 135, RED)
    curved_arrow(d, (480, 520), (610, 540), (700, 330), YEL)
    im.save(out, quality=92)


def thumb_b(src, out):
    im = shade(punch(cover(Image.open(src).convert("RGB"), W, H)), 0, int(W * 0.5), 140)
    d = ImageDraw.Draw(im)
    txt(d, (36, 14), "BARE IN", 112, YEL, 10)
    txt(d, (36, 126), "DECEMBER?", 112, YEL, 10)
    txt(d, (40, 262), "10-SECOND ANSWER", 62, WHITE, 8)
    curved_arrow(d, (250, 640), (330, 560), (410, 500), YEL)
    im.save(out, quality=92)


if __name__ == "__main__":
    thumb_a(HERE / "thumbnail-a-clean.png", HERE / "thumbnail-a.jpg")
    thumb_b(HERE / "thumbnail-b-clean.png", HERE / "thumbnail-b.jpg")
    for n in "ab":
        Image.open(HERE / f"thumbnail-{n}.jpg").resize((320, 180), Image.LANCZOS).save(HERE / f"thumbnail-{n}-200px.jpg")
    print("ok")
