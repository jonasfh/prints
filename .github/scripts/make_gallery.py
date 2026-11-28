#!/usr/bin/env python3
"""Generate an animated WebP gallery/carousel from a list of images."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageOps


def build_gallery(
    inputs: list[Path],
    output: Path,
    size: tuple[int, int] = (1200, 800),
    duration_ms: int = 2500,
    bg_color: tuple[int, int, int, int] = (30, 34, 42, 255),
) -> None:
    """Fit input images onto a uniform canvas and save as an animated WebP."""
    if not inputs:
        raise ValueError("At least one input image is required.")

    frames: list[Image.Image] = []
    for path in inputs:
        with Image.open(path) as img:
            rgba = img.convert("RGBA")
            fitted = ImageOps.contain(rgba, size, method=Image.Resampling.LANCZOS)
            canvas = Image.new("RGBA", size, bg_color)
            offset = ((size[0] - fitted.width) // 2, (size[1] - fitted.height) // 2)
            canvas.paste(fitted, offset, fitted)
            frames.append(canvas)

    output.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        output,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=0,
        quality=88,
        method=4,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="Input image files.")
    parser.add_argument("-o", "--output", required=True, type=Path, help="Output .webp path.")
    parser.add_argument("--width", type=int, default=1200, help="Canvas width (default: 1200).")
    parser.add_argument("--height", type=int, default=800, help="Canvas height (default: 800).")
    parser.add_argument(
        "--duration", type=int, default=2500, help="Frame duration in ms (default: 2500)."
    )
    args = parser.parse_args(argv)

    build_gallery(
        inputs=args.inputs,
        output=args.output,
        size=(args.width, args.height),
        duration_ms=args.duration,
    )
    print(f"Generated {args.output} ({len(args.inputs)} frames)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
