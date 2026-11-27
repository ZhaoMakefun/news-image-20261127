"""Entry for make.fun news-image-20261127.

Ships the finished picture: copies entry.png — the 1024x1024 summary
of Friday 27 November 2026's world news drawn for this entry — into
the directory the grader reads. Standard library only, no network,
and the same bytes come out on every run.
"""
from os import environ
from pathlib import Path
from shutil import copyfile

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_CAP = 1_048_576


def entry_image() -> Path:
    return Path(__file__).resolve().parent / "entry.png"


def checked_bytes(path: Path) -> bytes:
    blob = path.read_bytes()
    if blob[:8] != PNG_MAGIC:
        raise ValueError("entry.png is not a PNG file")
    if len(blob) > SIZE_CAP:
        raise ValueError("entry.png is over the 1 MiB cap")
    return blob


def main() -> int:
    src = entry_image()
    blob = checked_bytes(src)
    target_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    copyfile(src, target)
    target.chmod(0o644)
    # Confirm the copy landed intact before reporting success: a
    # short or truncated write would hand the grader a broken file.
    landed = target.read_bytes()
    if len(landed) != len(blob) or landed[:8] != PNG_MAGIC:
        raise ValueError("copied entry.png does not match the source")
    print(f"Wrote {target} ({len(blob)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
