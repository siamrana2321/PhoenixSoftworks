"""Makes the site's pictures from your own logo and Facebook cover.

    python tools/brand_art.py

Reads  tools/brand/logo-original.png   (the round logo, square)
       tools/brand/cover-original.png  (the Facebook cover, phoenix on the left)
Writes assets/logo.png        the round logo, 512 x 512 (shared-link picture)
       assets/mark.webp       the round logo's phoenix alone, see-through (404 page; mark-small.webp is a smaller copy)
The big phoenix, the small SVG emblem and the favicon come from tools/phoenix_art.py instead.

The dark background is turned into transparency ("light on black"), so the pictures sit on any
dark part of the site. Needs Pillow and NumPy once:  pip install pillow numpy
After changing the logo, also run:  python tools/make_art.py   (the shared-link picture)
"""

import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRAND = ROOT / "tools" / "brand"
ASSETS = ROOT / "assets"


def light_on_black(rgb, floor=(12, 14, 46)):
    """Turn a picture of light on a dark background into colour + transparency.
    floor is the background colour; it becomes fully transparent."""
    a = np.asarray(rgb, dtype=np.float32)
    f = np.array(floor, np.float32)
    a = np.clip((a - f) / (255 - f), 0, 1)
    alpha = a.max(axis=2, keepdims=True)
    colour = np.where(alpha > 0, a / np.maximum(alpha, 1e-6), 0)
    out = np.concatenate([colour, alpha], axis=2)
    return Image.fromarray((out * 255 + .5).astype(np.uint8), "RGBA")


def fade(img, mask):
    """Multiply the picture's transparency by a greyscale mask of the same size."""
    r, g, b, a = img.split()
    a = Image.fromarray((np.asarray(a, np.float32) * np.asarray(mask, np.float32) / 255).astype(np.uint8))
    return Image.merge("RGBA", (r, g, b, a))


def main():
    logo = Image.open(BRAND / "logo-original.png").convert("RGB")
    s = logo.width / 1254  # the measurements below are for a 1254-pixel logo

    logo.resize((512, 512), Image.LANCZOS).save(ASSETS / "logo.png")

    # the phoenix and its arc, without the outer ring and the words
    box = tuple(round(v * s) for v in (318, 92, 938, 712))
    mark = light_on_black(logo.crop(box))
    m = Image.new("L", mark.size, 0)
    d = ImageDraw.Draw(m)
    cx, cy, r = 627 * s - box[0], 627 * s - box[1], 588 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(6 * s))
    mark = fade(mark, m)
    mark = mark.crop(mark.getbbox())
    mark.resize((480, round(480 * mark.height / mark.width)), Image.LANCZOS).save(ASSETS / "mark.webp", quality=88, method=6)
    mark.resize((192, round(192 * mark.height / mark.width)), Image.LANCZOS).save(ASSETS / "mark-small.webp", quality=90, method=6)

    for p in ("logo.png", "mark.webp", "mark-small.webp"):
        print("wrote assets/" + p)


if __name__ == "__main__":
    main()
