"""Build a reverse (light) lockup of the MEEPL logo for the navy header.

Source: meepl-logo.webp (984x352). That file is flattened onto a white plate and its
wordmark is indigo, so it cannot sit directly on the navy header. This script rebuilds
it as two inks on transparency:

  1. estimate ink coverage from each pixel's darkest channel (white plate -> 0),
  2. paint indigo pixels white and green pixels in the brand green,
  3. crop to the artwork.

Usage: python3 tools/logo-reverse.py
Writes site/assets/meepl-logo-reverse.{webp,png}.
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "meepl-logo.webp"
OUT = ROOT / "site" / "assets"

WHITE_INK = (255, 255, 255)
GREEN_INK = (77, 182, 72)  # the logo's own green
INK_FLOOR = 60  # darkest channel of the source inks


def rebuild(im):
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    src = im.load()
    dst = out.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = src[x, y]
            if a == 0:
                continue
            coverage = (255 - min(r, g, b)) / (255 - INK_FLOOR)
            coverage = 0.0 if coverage < 0 else (1.0 if coverage > 1 else coverage)
            # Sharpen the edge so the logo stays crisp at header size.
            coverage = (coverage - 0.30) / 0.45
            coverage = 0.0 if coverage < 0 else (1.0 if coverage > 1 else coverage)
            if coverage == 0:
                continue
            ink = GREEN_INK if g >= b else WHITE_INK
            dst[x, y] = (*ink, round(a * coverage))
    return out


def main():
    src = Image.open(SRC).convert("RGBA")
    im = rebuild(src)
    im = im.crop(im.getbbox())
    im = im.resize((760, round(760 * im.height / im.width)), Image.LANCZOS)

    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / "meepl-logo-reverse.webp", "WEBP", quality=92, method=6)
    im.save(OUT / "meepl-logo-reverse.png", "PNG", optimize=True)
    print(f"wrote meepl-logo-reverse.{{webp,png}} {im.width}x{im.height}")


if __name__ == "__main__":
    main()
