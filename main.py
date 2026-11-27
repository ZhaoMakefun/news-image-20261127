"""Entry for make.fun news-image-20261127.

Copies the image this repository holds (entry.png, a 1024x1024 summary
of the world news of Friday 27 November 2026) to the output path
the grader reads, /output/entry.png. Standard library only, no network,
deterministic: the same bytes every run.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # Refuse to ship anything that is not the PNG we drew: a wrong
    # file here would make the entry unreadable to the grader, so
    # check the 8-byte PNG signature before copying anything.
    with open(src, "rb") as f:
        magic = f.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
