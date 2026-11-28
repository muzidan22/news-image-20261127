"""Deliver the finished front page as the entry image.

The front page is pre-rendered (assets/entry.png, 1024x1024, forty
verified Friday 27 November 2026 stories). All this program does is
copy it to the output folder, so repeated runs are byte-identical.
Only the standard library is used, and nothing goes over the network.
"""

import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _looks_like_png(path):
    with open(path, "rb") as stream:
        return stream.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, "assets", "entry.png")
    if not _looks_like_png(source):
        raise SystemExit("assets/entry.png is not a PNG file")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    # Guard against a truncated or corrupted copy: the size and the
    # PNG signature of what landed must match what was read.
    if os.path.getsize(destination) != os.path.getsize(source):
        raise SystemExit("the copied entry.png has the wrong size")
    if not _looks_like_png(destination):
        raise SystemExit("the copied entry.png is not a PNG file")


if __name__ == "__main__":
    main()
