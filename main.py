"""Build the front page and write entry.png next to this file.

Deterministic: the drawing uses only the fixed story data in
build_image.py, no network, no randomness and no clock, so repeated
runs produce the same image.
"""

from pathlib import Path

from build_image import compose_page

HERE = Path(__file__).resolve().parent


def main():
    page = compose_page()
    target = HERE / "entry.png"
    page.save(target, format="PNG")
    print(f"wrote {target} {page.size[0]}x{page.size[1]}")


if __name__ == "__main__":
    main()
