"""Build the home-page hero image.

Source: a 360 photo of a MEEPL clariflocculator, published on the company's Google Maps
listing (uploader "Shivani Dwivedi"). The original is 4160x3120; it is used unmodified
apart from resizing, re-encoding, and a portrait crop for narrow screens.

Usage:
    python3 tools/hero-image.py path/to/source.jpg

Writes site/assets/hero-clarifier-{1600,800}.{webp,jpg}; the 800px pair is a
portrait crop for narrow screens.
Requires Pillow.
"""

import sys
from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "assets"

WIDTHS = (1600, 800)

# Narrow screens need a portrait crop; the wide frame would show only a slice of the basin.
MOBILE_CROP = (0.28, 0.06, 0.72, 1.00)


def render(src, width):
    height = round(width * src.height / src.width)
    im = src.resize((width, height), Image.LANCZOS)
    # Downscaling softens detail; a light unsharp mask keeps the tank edges crisp.
    return im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=2))


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 tools/hero-image.py path/to/source.jpg")

    src = Image.open(sys.argv[1]).convert("RGB")
    OUT.mkdir(parents=True, exist_ok=True)

    for width in WIDTHS:
        if width == 800:
            w, h = src.size
            box = tuple(round(v * (w if i % 2 == 0 else h)) for i, v in enumerate(MOBILE_CROP))
            im = render(src.crop(box), 780)
        else:
            im = render(src, 1600)
        for fmt, ext, kwargs in (
            ("WEBP", "webp", {"quality": 76, "method": 6}),
            ("JPEG", "jpg", {"quality": 80, "optimize": True, "progressive": True}),
        ):
            path = OUT / f"hero-clarifier-{width}.{ext}"
            im.save(path, fmt, **kwargs)
            print(f"{path.relative_to(ROOT)}  {im.width}x{im.height}  {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
