"""Build the front page and write entry.png.

The image goes to $MAKEFUN_OUTPUT_DIR when it is set, or next to
this file when it is not. Deterministic: the drawing uses only the
fixed story data in build_image.py, no network, no randomness and
no clock, so repeated runs produce the same image.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from build_image import compose_page

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or HERE)


def main():
    page = compose_page()
    target = OUT_DIR / "entry.png"
    page.save(target, format="PNG")
    print(f"wrote {target} {page.size[0]}x{page.size[1]}")


if __name__ == "__main__":
    main()
