#!/usr/bin/env python3
"""Tight-crop a high-res SolidCraft model render and fit it to a 960x640 preview."""

from __future__ import annotations

import argparse
import statistics
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageOps


def detect_background_color(img: Image.Image) -> tuple[int, int, int]:
    """Estimate the solid background RGB color from the image corners."""
    w, h = img.size
    corners = [
        img.getpixel((0, 0)),
        img.getpixel((w - 1, 0)),
        img.getpixel((0, h - 1)),
        img.getpixel((w - 1, h - 1)),
    ]
    return (
        int(statistics.median(c[0] for c in corners)),
        int(statistics.median(c[1] for c in corners)),
        int(statistics.median(c[2] for c in corners)),
    )


def find_model_bbox(
    img: Image.Image,
    bg_color: tuple[int, int, int],
    threshold: int = 12,
) -> tuple[int, int, int, int] | None:
    """Return the bounding box of pixels that differ from the background."""
    bg = Image.new("RGB", img.size, bg_color)
    diff = ImageChops.difference(img, bg)
    # Max channel difference per pixel
    r, g, b = diff.split()
    max_diff = ImageChops.lighter(ImageChops.lighter(r, g), b)
    mask = max_diff.point(lambda v: 255 if v > threshold else 0)
    return mask.getbbox()


def crop_preview(
    input_path: Path,
    output_path: Path,
    size: tuple[int, int] = (960, 640),
    margin: float = 0.09,
    threshold: int = 12,
) -> tuple[tuple[int, int, int, int] | None, tuple[int, int]]:
    """Tight-crop the 3D model and center it on a uniform canvas with margin."""
    if not 0.0 <= margin < 0.45:
        raise ValueError(f"Margin must be in [0.0, 0.45), got {margin}.")

    with Image.open(input_path) as raw:
        rgb = raw.convert("RGB")
        bg_color = detect_background_color(rgb)
        bbox = find_model_bbox(rgb, bg_color, threshold=threshold)

        if bbox is None:
            fitted = ImageOps.contain(rgb, size, method=Image.Resampling.LANCZOS)
        else:
            tight = rgb.crop(bbox)
            inner_size = (
                max(1, int(round(size[0] * (1.0 - 2.0 * margin)))),
                max(1, int(round(size[1] * (1.0 - 2.0 * margin)))),
            )
            fitted = ImageOps.contain(tight, inner_size, method=Image.Resampling.LANCZOS)

        canvas = Image.new("RGB", size, bg_color)
        offset = ((size[0] - fitted.width) // 2, (size[1] - fitted.height) // 2)
        canvas.paste(fitted, offset)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        canvas.save(output_path, format="PNG", optimize=True)
        return bbox, fitted.size


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input high-res PNG screenshot.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output PNG path (default: overwrite input).",
    )
    parser.add_argument("--width", type=int, default=960, help="Output width (default: 960).")
    parser.add_argument("--height", type=int, default=640, help="Output height (default: 640).")
    parser.add_argument(
        "--margin",
        type=float,
        default=0.09,
        help="Margin fraction on each side (default: 0.09, i.e. 9%%).",
    )
    parser.add_argument(
        "--threshold",
        type=int,
        default=12,
        help="RGB difference threshold from background (default: 12).",
    )
    args = parser.parse_args(argv)

    output = args.output or args.input
    bbox, fitted_size = crop_preview(
        input_path=args.input,
        output_path=output,
        size=(args.width, args.height),
        margin=args.margin,
        threshold=args.threshold,
    )
    if bbox is None:
        print(f"Warning: no model pixels found above threshold {args.threshold}; fitted full image.")
    else:
        print(
            f"Cropped {args.input} (bbox={bbox}) -> {output} "
            f"({args.width}x{args.height}, model={fitted_size[0]}x{fitted_size[1]})"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
