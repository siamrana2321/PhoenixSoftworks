"""Makes the phoenix pictures from your phoenix artwork.

    python tools/phoenix_art.py

Reads  tools/brand/phoenix-original.png   (the phoenix, see-through background)
Writes assets/phoenix.webp         the big phoenix for the first screen (assets/phoenix.png is the same, 1100 px, for other uses)
       assets/phoenix-small.webp   a small copy for the cards (the "more software" box, the closing boxes)
       assets/emblem.svg           a simple one-piece phoenix, traced from the artwork, crisp at 32 px (header, footer, favicon)
       assets/favicon.png          the emblem on a dark rounded square, 96 px (older browsers)
       assets/apple-touch-icon.png the same, 180 px (phone home screen)

First the edge is cleaned: any pale fringe left from the old background is replaced by the colour of
the feather next to it, so there is no white halo on a dark page.
Needs Pillow, NumPy and OpenCV once:  pip install pillow numpy opencv-python
After changing the artwork, also run:  python tools/make_art.py   (the shared-link picture)
"""

import pathlib

import cv2
import numpy as np
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "brand" / "phoenix-original.png"
ASSETS = ROOT / "assets"


def defringe(img):
    """Replace pale or blended edge colour with the colour of the nearest solid pixel."""
    a = np.asarray(img.convert("RGBA")).copy()
    alpha = a[..., 3]
    core = (alpha >= 250).astype(np.uint8)
    _, labels = cv2.distanceTransformWithLabels(1 - core, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.nonzero(core)
    owner = np.zeros(labels.max() + 1, int)
    owner[labels[ys, xs]] = np.arange(len(ys))
    near = a[ys[owner[labels]], xs[owner[labels]], :3]
    semi = (alpha > 0) & (alpha < 250)
    pale = semi & (a[..., :3].min(2) > 170)
    t = np.where(semi, (1 - alpha / 255.0) * 0.8, 0)[..., None]
    t = np.where(pale[..., None], 1.0, t)
    a[..., :3] = (a[..., :3] * (1 - t) + near * t).astype(np.uint8)
    out = Image.fromarray(a)
    return out.crop(out.getbbox())


def fit(img, width):
    return img.resize((width, round(width * img.height / img.width)), Image.LANCZOS)


def path_of(mask, eps, min_area, scale):
    """Outlines of a black-and-white mask as smooth SVG curves."""
    contours, _ = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    parts = []
    for c in contours:
        if cv2.contourArea(c) < min_area:
            continue
        pts = cv2.approxPolyDP(c, eps, True)[:, 0, :].astype(float) * scale
        n = len(pts)
        if n < 3:
            continue
        d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
        for i in range(n):
            p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
            c1, c2 = p1 + (p2 - p0) / 6, p2 - (p3 - p1) / 6
            d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
        parts.append(d + "Z")
    return "".join(parts)


def emblem(img):
    """A one-piece phoenix: its outline in a violet-to-magenta gradient, with the gold rims on top."""
    size = 420
    small = np.asarray(fit(img, size).convert("RGBA"))
    h, w = small.shape[:2]
    hsv = cv2.cvtColor(small[..., :3], cv2.COLOR_RGB2HSV).astype(np.float32)
    hue, sat, val = hsv[..., 0] * 2, hsv[..., 1] / 255, hsv[..., 2] / 255
    solid = small[..., 3] > 127

    def clean(m):
        m = (m * 255).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))

    scale = 64 / max(w, h)
    body = path_of(clean(solid), 1.6, 60, scale)
    gold = path_of(clean(solid & (hue > 15) & (hue < 60) & (sat > .35) & (val > .75)), 1.3, 18, scale)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 {h * scale:.1f}">
<defs>
<linearGradient id="pv" gradientUnits="userSpaceOnUse" x1="8" y1="14" x2="58" y2="52"><stop offset="0" stop-color="#6a36f5"/><stop offset=".5" stop-color="#9d37ea"/><stop offset="1" stop-color="#e53fc6"/></linearGradient>
<linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd37d"/><stop offset="1" stop-color="#ff9b5e"/></linearGradient>
</defs>
<path fill="url(#pv)" fill-rule="evenodd" d="{body}"/>
<path fill="url(#pg)" fill-rule="evenodd" d="{gold}"/>
</svg>'''


def app_icon(img, px):
    """The phoenix on a dark rounded square, for the favicon and the home screen."""
    big = 4 * px
    tile = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(tile).rounded_rectangle((0, 0, big - 1, big - 1), radius=big // 4, fill=(10, 8, 34, 255))
    bird = img.copy()
    bird.thumbnail((round(big * .72), round(big * .72)), Image.LANCZOS)
    tile.alpha_composite(bird, ((big - bird.width) // 2, (big - bird.height) // 2))
    return tile.resize((px, px), Image.LANCZOS)


def main():
    art = defringe(Image.open(SRC))
    big = fit(art, 1100)
    big.save(ASSETS / "phoenix.png")
    fit(art, 960).save(ASSETS / "phoenix.webp", quality=88, method=6, alpha_quality=100)
    fit(art, 360).save(ASSETS / "phoenix-small.webp", quality=88, method=6, alpha_quality=100)
    (ASSETS / "emblem.svg").write_text(emblem(art), encoding="utf-8")
    app_icon(art, 96).save(ASSETS / "favicon.png")
    app_icon(art, 180).save(ASSETS / "apple-touch-icon.png")
    for p in ("phoenix.png", "phoenix.webp", "phoenix-small.webp", "emblem.svg", "favicon.png", "apple-touch-icon.png"):
        print("wrote assets/" + p)


if __name__ == "__main__":
    main()
