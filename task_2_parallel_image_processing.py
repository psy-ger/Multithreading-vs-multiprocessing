"""
Task 2: Parallel image processing using concurrent.futures and Pillow.

This script processes all images in an input folder and writes results to an output folder.
Supported operations: resize (width,height), grayscale, rotate, thumbnail.
You can choose mode: 'process' (multiprocessing) or 'thread' (multithreading).

Usage examples:
  python task_2_parallel_image_processing.py --input sample_images --output out --mode process --workers 4 --op resize --size 200 200
  python task_2_parallel_image_processing.py --input sample_images --output out --op grayscale

Requires Pillow: pip install Pillow
"""

from __future__ import annotations

import argparse
import os
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
from typing import Tuple, List

try:
    from PIL import Image, ImageFilter
except Exception:  # pragma: no cover - runtime dependency
    raise


SUPPORTED_EXT = (".jpg", ".jpeg", ".png", ".bmp", ".gif")


def process_image(path: str, out_dir: str, op: str, size: Tuple[int, int] | None = None) -> str:
    """Process a single image according to the requested operation.

    Parameters:
        path: Path to the source image file.
        out_dir: Directory where processed image will be written.
        op: Operation to perform (grayscale, resize, rotate, filter_blur, thumbnail, copy).
        size: Optional (width, height) used for resize/thumbnail.

    Returns:
        The path to the saved processed image.
    """

    with Image.open(path) as im:
        name = os.path.splitext(os.path.basename(path))[0]
        if op == "grayscale":
            out = im.convert("L")
            out_name = f"{name}_grayscale.png"
        elif op == "resize":
            assert size is not None
            out = im.resize(size)
            out_name = f"{name}_resized.png"
        elif op == "rotate":
            out = im.rotate(90, expand=True)
            out_name = f"{name}_rot90.png"
        elif op == "filter_blur":
            out = im.filter(ImageFilter.BLUR)
            out_name = f"{name}_blur.png"
        elif op == "thumbnail":
            assert size is not None
            im_copy = im.copy()
            im_copy.thumbnail(size)
            out = im_copy
            out_name = f"{name}_thumb.png"
        else:
            # default: just save a copy
            out = im.copy()
            out_name = f"{name}_copy.png"

        out_path = os.path.join(out_dir, out_name)
        out.save(out_path)
        return out_path


def gather_images(folder: str) -> List[str]:
    """Collect image file paths from a folder.

    Parameters:
        folder: Directory to scan for image files.

    Returns:
        Sorted list of image file paths that have supported extensions.
    """

    if not os.path.isdir(folder):
        return []
    files = []
    for entry in os.listdir(folder):
        if entry.lower().endswith(SUPPORTED_EXT):
            files.append(os.path.join(folder, entry))
    return sorted(files)


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Parallel image processing (task 2)")
    p.add_argument("--input", default="sample_images",
                   help="Input folder with images")
    p.add_argument("--output", default="out_images", help="Output folder")
    p.add_argument("--mode", choices=["process", "thread"],
                   default="process", help="Use multiprocessing or multithreading")
    p.add_argument("--workers", type=int, default=4, help="Number of workers")
    p.add_argument("--op", choices=["grayscale", "resize", "rotate",
                   "filter_blur", "thumbnail", "copy"], default="grayscale")
    p.add_argument("--size", type=int, nargs=2, metavar=("W",
                   "H"), help="Size for resize/thumbnail")
    args = p.parse_args(argv)

    imgs = gather_images(args.input)
    if not imgs:
        print("No images found in", args.input)
        return 1

    os.makedirs(args.output, exist_ok=True)

    Executor = ProcessPoolExecutor if args.mode == "process" else ThreadPoolExecutor

    futures = []
    with Executor(max_workers=args.workers) as ex:
        for path in imgs:
            futures.append(ex.submit(process_image, path, args.output,
                           args.op, tuple(args.size) if args.size else None))

        for fut in as_completed(futures):
            try:
                outpath = fut.result()
                print("Processed ->", outpath)
            except Exception as e:
                print("Error processing image:", e)

    print("Done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
