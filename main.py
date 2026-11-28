"""Put the finished front page into the output directory.

The picture is already drawn (assets/entry.png, 1024x1024, the Friday
27 November 2026 front page with 37 verified stories). This script
only copies that file, so every run yields byte-identical output.
Standard library only; it never touches the network.
"""

import os
import shutil

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _is_png(path):
    with open(path, "rb") as handle:
        return handle.read(len(PNG_MAGIC)) == PNG_MAGIC


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.png")
    if not _is_png(source):
        raise SystemExit("assets/entry.png is not a PNG file")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise SystemExit("copied entry.png has the wrong size")
    if not _is_png(target):
        raise SystemExit("copied entry.png is not a PNG file")


if __name__ == "__main__":
    main()
