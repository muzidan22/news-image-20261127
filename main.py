"""Place the finished front page where the entry image is expected.

The page itself (assets/entry.png, 1024x1024) is rendered ahead of time:
thirty seven checked stories from Friday 27 November 2026, laid out as
a dated newspaper front page with three big hero stories, ten smaller
drawn stories, a dotted world map and a column of twenty-four short
briefs. The lead hero is Zelenskyy's BBC interview, where he says Putin
"can't be a friend"; the other heroes are the Chinese shares rally and
Herman Mashaba retaking the Johannesburg mayoralty, while the US strike
on a blockade runner in the Gulf of Oman sits among the smaller stories.
Running this program only copies that one file into the output folder,
so every run gives the same bytes. It needs nothing beyond the standard
library and it never touches the network.
"""

import hashlib
import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def _fingerprint(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _is_png(path):
    with open(path, "rb") as stream:
        return stream.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.png")
    if not _is_png(source):
        raise SystemExit("assets/entry.png is not a PNG file")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    # Make sure the copy is whole: matching size, a valid PNG header and
    # the same sha256 fingerprint as the file it came from.
    if os.path.getsize(target) != os.path.getsize(source):
        raise SystemExit("the copied entry.png has the wrong size")
    if not _is_png(target):
        raise SystemExit("the copied entry.png is not a PNG file")
    if _fingerprint(target) != _fingerprint(source):
        raise SystemExit("the copied entry.png does not match the source")


if __name__ == "__main__":
    main()
