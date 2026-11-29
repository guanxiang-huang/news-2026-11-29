#!/usr/bin/env python3
"""make.fun bounty: Sum up 29 November's world news in one image.

Writes the bundled image to /output/entry.png.

Standard library only. No network access. Deterministic: the program
simply copies the bundled entry.png, so two runs write identical bytes.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEST = Path("/output/entry.png")


def main() -> int:
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else DEST
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
