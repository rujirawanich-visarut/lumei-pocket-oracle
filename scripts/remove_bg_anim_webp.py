#!/usr/bin/env python3
"""Remove the background frame-by-frame from an animated WebP using rembg.

Preserves per-frame durations and writes a clean transparent animated WebP
with disposal=2 to prevent ghosting between frames.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageSequence
from rembg import new_session, remove


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Remove background frame-by-frame from an animated .webp file."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("./assets/oracle_fan.webp"),
        help="Path to input animated .webp (default: ./assets/oracle_fan.webp)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("./assets/oracle_fan_transparent.webp"),
        help="Path to output transparent animated .webp (default: ./assets/oracle_fan_transparent.webp)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="isnet-anime",
        help="rembg model name, e.g. isnet-anime or u2net (default: isnet-anime)",
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=80,
        help="WebP output quality 0-100 (default: 80)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not args.input.is_file():
        raise SystemExit(f"Input file not found: {args.input}")

    print(f"Loading rembg session (model={args.model})...")
    session = new_session(args.model)

    frames: list[Image.Image] = []
    durations: list[int] = []

    with Image.open(args.input) as im:
        total_frames = getattr(im, "n_frames", 1)
        for idx, raw_frame in enumerate(ImageSequence.Iterator(im), start=1):
            print(f"Frame {idx}/{total_frames}...", flush=True)
            duration = int(raw_frame.info.get("duration") or im.info.get("duration") or 83)
            rgba_frame = raw_frame.convert("RGBA")
            cleaned = remove(rgba_frame, session=session).convert("RGBA")
            frames.append(cleaned)
            durations.append(duration)

    if not frames:
        raise SystemExit(f"No frames extracted from {args.input}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        args.output,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=durations,
        disposal=2,
        background=(0, 0, 0, 0),
        quality=args.quality,
        method=6,
    )

    in_kb = args.input.stat().st_size / 1024
    out_kb = args.output.stat().st_size / 1024
    print(f"Saved {len(frames)} transparent frames -> {args.output} ({out_kb:.1f} KB, input was {in_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
