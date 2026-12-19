"""Garden Studio Remotion Renderer (24fps, 1920x1080, 100% JSON data-driven).

Hỗ trợ 2 chế độ:
  1. Thẻ đồ họa toàn màn hình (H.264 MP4, CFR 24fps, yuv420p):
     - gauge            -> GardenGaugeCard
     - cross_section    -> GardenCrossSection
     - split_wipe       -> GardenSplitWipe
     - data_table       -> GardenDataTable
     - source_spotlight -> GardenSourceSpotlight
     - timeline_cycle   -> GardenTimelineCycle
  2. Lớp phủ nổi trong suốt (ProRes 4444 Alpha .mov, yuva444p10le, 24fps):
     - stat_overlay     -> GardenStatOverlay
     - chapter_badge    -> GardenChapterBadge

CLI usage:
    python -X utf8 tools/garden_remotion.py render --comp GardenGaugeCard --props props.json --out out.mp4
    python -X utf8 tools/garden_remotion.py batch specs.json --out-dir build/remotion [--force]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
from typing import Any

sys.stdout.reconfigure(encoding="utf-8")

ROOT = pathlib.Path(__file__).resolve().parent.parent
STUDIO_DIR = ROOT / "studio"
STAGED_DIR = STUDIO_DIR / "public" / "_staged"
FPS = 24

FULL_CARD_MAP = {
    "gauge": "GardenGaugeCard",
    "cross_section": "GardenCrossSection",
    "split_wipe": "GardenSplitWipe",
    "data_table": "GardenDataTable",
    "source_spotlight": "GardenSourceSpotlight",
    "timeline_cycle": "GardenTimelineCycle",
    # Direct PascalCase names also accepted
    "GardenGaugeCard": "GardenGaugeCard",
    "GardenCrossSection": "GardenCrossSection",
    "GardenSplitWipe": "GardenSplitWipe",
    "GardenDataTable": "GardenDataTable",
    "GardenSourceSpotlight": "GardenSourceSpotlight",
    "GardenTimelineCycle": "GardenTimelineCycle",
}

OVERLAY_MAP = {
    "stat_overlay": "GardenStatOverlay",
    "stat": "GardenStatOverlay",
    "glossary": "GardenStatOverlay",
    "chapter_badge": "GardenChapterBadge",
    "chapter": "GardenChapterBadge",
    "GardenStatOverlay": "GardenStatOverlay",
    "GardenChapterBadge": "GardenChapterBadge",
}

ALL_MAP = {**FULL_CARD_MAP, **OVERLAY_MAP}


def is_remotion_card(card: dict[str, Any] | None) -> bool:
    if not isinstance(card, dict):
        return False
    if card.get("engine") == "remotion":
        return True
    t = card.get("comp") or card.get("type") or card.get("kind") or ""
    return t in FULL_CARD_MAP


def is_alpha_comp(comp_or_type: str) -> bool:
    return comp_or_type in OVERLAY_MAP


def _stage_local_asset(val: str) -> str:
    """Copy a local image file outside studio/public into studio/public/_staged/ so Remotion staticFile() loads it cleanly."""
    if not val or val.startswith(("http://", "https://", "data:", "_staged/", "fonts/")):
        return val
    p = pathlib.Path(val)
    if not p.is_absolute():
        # Check relative to studio/public first, then workspace ROOT
        if (STUDIO_DIR / "public" / val).is_file():
            return val.replace("\\", "/")
        cand = ROOT / val
        if cand.is_file():
            p = cand
        else:
            return val
    if not p.is_file():
        return val
    STAGED_DIR.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha1(f"{p.resolve()}:{p.stat().st_mtime_ns}".encode("utf-8")).hexdigest()[:10]
    dst_name = f"{h}_{p.name}"
    dst = STAGED_DIR / dst_name
    if not dst.is_file():
        shutil.copy2(p, dst)
    return f"_staged/{dst_name}"


def _prepare_props(raw_props: dict[str, Any]) -> dict[str, Any]:
    """Deep-copy props and automatically stage any local file paths for image fields."""
    props = json.loads(json.dumps(raw_props))
    if isinstance(props.get("documentImage"), str):
        props["documentImage"] = _stage_local_asset(props["documentImage"])
    for side in ("left", "right"):
        if isinstance(props.get(side), dict) and isinstance(props[side].get("image"), str):
            props[side]["image"] = _stage_local_asset(props[side]["image"])
    return props


def _spec_hash(comp: str, props: dict[str, Any], alpha: bool) -> str:
    blob = json.dumps({"comp": comp, "props": props, "alpha": alpha, "fps": FPS}, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()[:16]


def _find_remotion_cli() -> list[str]:
    npx = shutil.which("npx.cmd") or shutil.which("npx") or "npx.cmd"
    return [npx, "remotion"]


def _check_chrome_env() -> dict[str, str]:
    env = os.environ.copy()
    local_chrome = STUDIO_DIR / "node_modules" / ".remotion" / "chrome-headless-shell"
    if local_chrome.exists():
        exes = list(local_chrome.rglob("chrome-headless-shell.exe"))
        if exes:
            env.setdefault("REMOTION_CHROME_EXECUTABLE", str(exes[0]))
    return env


def render_composition(
    comp_or_type: str,
    props: dict[str, Any],
    out_path: str | pathlib.Path,
    duration_sec: float | None = None,
    alpha: bool | None = None,
    cache_dir: str | pathlib.Path | None = None,
    force: bool = False,
    still_frame: int | None = None,
) -> pathlib.Path:
    """Render a Remotion composition to H.264 MP4 (full card), ProRes 4444 .mov (alpha), or PNG still."""
    comp = ALL_MAP.get(comp_or_type)
    if not comp:
        raise ValueError(f"Unknown Garden Remotion template: {comp_or_type}")

    use_alpha = is_alpha_comp(comp) if alpha is None else alpha
    clean_props = _prepare_props(props)
    if duration_sec is not None:
        clean_props["durationSec"] = round(float(duration_sec), 3)
    # Remove wrapper keys not expected by TSX
    for k in ("type", "kind", "comp", "engine", "at", "hold", "full", "offset", "duration_s"):
        clean_props.pop(k, None)

    out_p = pathlib.Path(out_path).resolve()
    out_p.parent.mkdir(parents=True, exist_ok=True)

    # Hash-based caching so re-renders are instantaneous when specs don't change
    digest = _spec_hash(comp, clean_props, use_alpha)
    cached_file = None
    if cache_dir and still_frame is None:
        cdir = pathlib.Path(cache_dir).resolve()
        cdir.mkdir(parents=True, exist_ok=True)
        ext = ".mov" if use_alpha else ".mp4"
        cached_file = cdir / f"{comp}_{digest}{ext}"
        if cached_file.is_file() and cached_file.stat().st_size > 4096 and not force:
            if cached_file != out_p:
                shutil.copy2(cached_file, out_p)
            return out_p

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        json.dump(clean_props, tf, ensure_ascii=False)
        props_file = pathlib.Path(tf.name)

    try:
        cli = _find_remotion_cli()
        if still_frame is not None:
            cmd = cli + [
                "still", "src/index.ts", comp, str(out_p),
                f"--frame={still_frame}",
                f"--props={props_file}",
                "--log=error",
            ]
        elif use_alpha:
            cmd = cli + [
                "render", "src/index.ts", comp, str(out_p),
                "--codec=prores", "--prores-profile=4444",
                "--pixel-format=yuva444p10le", "--image-format=png",
                f"--props={props_file}",
                "--log=error",
            ]
        else:
            cmd = cli + [
                "render", "src/index.ts", comp, str(out_p),
                "--codec=h264", "--pixel-format=yuv420p", "--crf=18",
                f"--props={props_file}",
                "--log=error",
            ]

        r = subprocess.run(cmd, cwd=str(STUDIO_DIR), env=_check_chrome_env(), capture_output=True, text=True, encoding="utf-8", errors="ignore")
        if r.returncode != 0:
            raise RuntimeError(f"Remotion render failed ({comp}):\n{r.stderr[-1200:]}\n{r.stdout[-600:]}")

        if cached_file and out_p.is_file() and cached_file != out_p:
            shutil.copy2(out_p, cached_file)
        return out_p
    finally:
        props_file.unlink(missing_ok=True)


def render_card(card: dict[str, Any], duration_sec: float, out_mp4: str | pathlib.Path, cache_dir: str | pathlib.Path | None = None) -> pathlib.Path:
    """Drop-in entry point called by tools/garden_cut.py for Remotion full-screen G cards."""
    comp_key = card.get("comp") or card.get("type") or card.get("kind")
    props = card.get("props") if isinstance(card.get("props"), dict) else card
    return render_composition(comp_key, props, out_mp4, duration_sec=duration_sec, alpha=False, cache_dir=cache_dir)


def render_overlay(spec: dict[str, Any], duration_sec: float, out_mov: str | pathlib.Path, cache_dir: str | pathlib.Path | None = None) -> pathlib.Path:
    """Drop-in entry point called by tools/garden_cut.py for transparent ProRes 4444 Alpha overlays."""
    comp_key = spec.get("comp") or spec.get("type") or spec.get("kind") or ("GardenChapterBadge" if "badge" in spec else "GardenStatOverlay")
    props = spec.get("props") if isinstance(spec.get("props"), dict) else spec
    return render_composition(comp_key, props, out_mov, duration_sec=duration_sec, alpha=True, cache_dir=cache_dir)


def extract_preview_jpg(video_path: pathlib.Path, out_jpg: pathlib.Path, at_pct: float = 0.62) -> pathlib.Path:
    """Extract a crisp mid-animation JPEG frame from a rendered MP4/MOV for visual QC."""
    dur_raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video_path)],
        text=True,
    ).strip()
    dur = float(dur_raw or 4.0)
    t = max(0.2, min(dur - 0.15, dur * at_pct))
    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video_path), "-frames:v", "1", "-q:v", "2", str(out_jpg)],
        check=True,
    )
    return out_jpg


def main() -> int:
    ap = argparse.ArgumentParser(description="Garden US Remotion 24fps Renderer")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_ren = sub.add_parser("render")
    p_ren.add_argument("--comp", required=True)
    p_ren.add_argument("--props", required=True, help="Path to JSON props file")
    p_ren.add_argument("--out", required=True)
    p_ren.add_argument("--duration", type=float)
    p_ren.add_argument("--alpha", action="store_true")
    p_ren.add_argument("--still", type=int, default=None)
    p_ren.add_argument("--force", action="store_true")

    p_bat = sub.add_parser("batch")
    p_bat.add_argument("spec", help="JSON file containing {'items': [{'id','comp','duration_s','alpha','props'}]}")
    p_bat.add_argument("--out-dir", required=True)
    p_bat.add_argument("--preview-jpg", action="store_true")
    p_bat.add_argument("--force", action="store_true")

    args = ap.parse_args()
    if args.cmd == "render":
        props = json.loads(pathlib.Path(args.props).read_text(encoding="utf-8"))
        out = render_composition(
            args.comp, props, args.out,
            duration_sec=args.duration,
            alpha=True if args.alpha else None,
            force=args.force,
            still_frame=args.still,
        )
        print("OK ->", out)
        return 0

    spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    items = spec.get("items", [])
    for idx, it in enumerate(items, 1):
        cid = it["id"]
        comp = it["comp"]
        alpha = bool(it.get("alpha", is_alpha_comp(comp)))
        ext = ".mov" if alpha else ".mp4"
        out_f = out_dir / f"{cid}{ext}"
        print(f"[{idx}/{len(items)}] Render {cid} ({comp}, {'alpha' if alpha else 'mp4'}, {it.get('duration_s', 5.5)}s)...", flush=True)
        render_composition(
            comp,
            it.get("props", {}),
            out_f,
            duration_sec=it.get("duration_s"),
            alpha=alpha,
            force=args.force,
        )
        if args.preview_jpg and not alpha:
            jpg = extract_preview_jpg(out_f, out_dir / f"{cid}_preview.jpg", at_pct=float(it.get("preview_pct", 0.62)))
            print(f"   preview -> {jpg.name}", flush=True)
    print(f"DONE rendered {len(items)} items -> {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
