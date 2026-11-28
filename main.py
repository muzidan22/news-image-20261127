"""Copy the finished front page to the output folder as the entry image.

The front page (assets/entry.png, 1024x1024) is drawn beforehand: thirty
seven verified stories from Friday 27 November 2026, arranged as a dated
editorial page with three hero scenes, ten drawn mini stories, a dotted
world map and a twenty-four-item brief column. The heroes are the US
blockade-runner strike, the Chinese shares rally and Herman Mashaba
retaking the Johannesburg mayoralty; the New Zealand coalition count
moved to the briefs. This program only copies that file to the output
folder, so two runs produce the exact same bytes. It uses nothing but
the standard library and makes no network requests.
"""

import hashlib
import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _digest(path):
    with open(path, "rb") as stream:
        return hashlib.sha256(stream.read()).hexdigest()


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
    # Confirm the copy landed intact: same size, same PNG signature and
    # the same sha256 as the source file.
    if os.path.getsize(destination) != os.path.getsize(source):
        raise SystemExit("the copied entry.png has the wrong size")
    if not _looks_like_png(destination):
        raise SystemExit("the copied entry.png is not a PNG file")
    if _digest(destination) != _digest(source):
        raise SystemExit("the copied entry.png does not match the source")


if __name__ == "__main__":
    main()
