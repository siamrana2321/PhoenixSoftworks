"""Makes the pictures for the two sample products (assets/demo-one, assets/demo-two).
Run:  python tools/make_demo_art.py      (needs: pip install pillow)
They are plain drawings of a program window on the site's night background, so a product page can be seen
working before a real product has screenshots. For a real product, put real screenshots in assets/<id>/ instead
(a card picture is 1200 x 750 pixels)."""
import pathlib
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
NIGHT, PANEL, LINE = (11, 13, 39), (20, 22, 64), (60, 56, 110)


def background(size, accent):
    w, h = size
    img = Image.new("RGB", size, NIGHT)
    glow = Image.new("RGB", size, NIGHT)
    d = ImageDraw.Draw(glow)
    d.ellipse((w * .35, -h * .35, w * 1.15, h * .65), fill=accent)
    glow = glow.filter(ImageFilter.GaussianBlur(w // 7))
    return Image.blend(img, glow, .55)


def window(size, accent, rows):
    w, h = size
    img = background(size, accent)
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = int(w * .1), int(h * .14), int(w * .9), int(h * .86)
    d.rounded_rectangle((x0, y0, x1, y1), 26, fill=PANEL, outline=LINE, width=2)
    d.rounded_rectangle((x0, y0, x1, y0 + 54), 26, fill=(30, 30, 80))
    for i, c in enumerate(((255, 120, 120), (255, 200, 90), (120, 220, 140))):
        d.ellipse((x0 + 24 + i * 26, y0 + 18, x0 + 40 + i * 26, y0 + 34), fill=c)
    d.rounded_rectangle((x0 + 24, y0 + 78, x0 + 190, y1 - 24), 16, fill=(15, 17, 50))
    for i in range(rows):
        y = y0 + 98 + i * 46
        d.rounded_rectangle((x0 + 40, y, x0 + 170, y + 16), 8, fill=accent if i == 0 else (48, 46, 96))
    cx = x0 + 222
    d.rounded_rectangle((cx, y0 + 78, x1 - 24, y0 + 130), 14, fill=accent)
    d.rounded_rectangle((cx, y0 + 156, x1 - 24, y0 + 300), 14, fill=(30, 30, 80))
    d.rounded_rectangle((cx + 20, y0 + 180, cx + 260, y0 + 196), 8, fill=(98, 92, 160))
    d.rounded_rectangle((cx + 20, y0 + 216, cx + 360, y0 + 230), 7, fill=(60, 56, 110))
    d.rounded_rectangle((cx + 20, y0 + 250, cx + 300, y0 + 264), 7, fill=(60, 56, 110))
    d.rounded_rectangle((cx, y0 + 324, x1 - 24, y1 - 24), 14, fill=(30, 30, 80))
    return img


for folder, accent, rows in (("demo-one", (139, 61, 255), 5), ("demo-two", (230, 90, 170), 4)):
    out = ROOT / "assets" / folder
    out.mkdir(parents=True, exist_ok=True)
    window((1200, 750), accent, rows).save(out / "thumb.webp", quality=82)
    window((1200, 750), accent, rows + 1).save(out / "screen-1.webp", quality=82)
    window((1200, 750), tuple(max(0, c - 40) for c in accent), rows - 1).save(out / "screen-2.webp", quality=82)
    print("wrote", out)
