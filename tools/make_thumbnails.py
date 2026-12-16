"""Makes the product pictures used on the product cards (assets/<product>/thumb.webp).
Run:  python tools/make_thumbnails.py      (needs: pip install pillow)
A card picture is 1200 x 750 pixels: the program window and the phone screen on the site's night background."""
import pathlib
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1200, 750


def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.width - 1, img.height - 1), radius, fill=255)
    out = img.convert("RGBA")
    out.putalpha(mask)
    return out


def framed(img, radius, border=(200, 107, 250, 150), pad=3):
    inner = rounded(img, radius)
    frame = Image.new("RGBA", (inner.width + pad * 2, inner.height + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(frame).rounded_rectangle((0, 0, frame.width - 1, frame.height - 1), radius + pad, fill=border)
    frame.alpha_composite(inner, (pad, pad))
    return frame


def shadow(layer, blur=40, opacity=150, offset=(0, 24)):
    box = Image.new("RGBA", (layer.width + 240, layer.height + 240), (0, 0, 0, 0))
    alpha = layer.split()[3].point(lambda v: opacity if v > 0 else 0)
    box.paste((7, 9, 25, 255), (120 + offset[0], 120 + offset[1]), alpha)
    return box.filter(ImageFilter.GaussianBlur(blur))


def product(folder, window, phone):
    bg = Image.new("RGBA", (W, H), (11, 13, 39, 255))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((-100, -250, 900, 560), fill=(123, 53, 245, 110))
    ImageDraw.Draw(glow).ellipse((620, 300, 1300, 900), fill=(212, 59, 234, 70))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    win = Image.open(ROOT / "assets" / folder / window).convert("RGB")
    win = win.resize((int(win.width * 560 / win.height), 560), Image.LANCZOS)
    win = framed(win, 18)
    ph = Image.open(ROOT / "assets" / folder / phone).convert("RGB")
    ph = ph.resize((int(ph.width * 600 / ph.height), 600), Image.LANCZOS)
    ph = framed(ph, 34, border=(60, 64, 96, 255), pad=5)
    wx, wy = 70, 110
    px, py = W - ph.width - 100, H - ph.height - 50
    for layer, pos in ((win, (wx, wy)), (ph, (px, py))):
        bg.alpha_composite(shadow(layer), (pos[0] - 120, pos[1] - 120))
        bg.alpha_composite(layer, pos)
    out = ROOT / "assets" / folder / "thumb.webp"
    bg.convert("RGB").save(out, "WEBP", quality=82, method=6)
    print("wrote", out.relative_to(ROOT), out.stat().st_size, "bytes")


if __name__ == "__main__":
    product("palmcursor", "pc-home.png", "phone-media.png")
