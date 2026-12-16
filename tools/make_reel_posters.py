"""Makes the two upright (9:16) covers shown before a Facebook reel is played on the PalmCursor page.
Run:  python tools/make_reel_posters.py      (needs: pip install pillow)
  reel-overview.webp : the cover of the "PalmCursor in forty seconds" video, on a blurred copy of itself
  reel-install.webp  : the installer window from the Quick Start, on the site's night background"""
import pathlib
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "palmcursor"
W, H = 540, 960


def night():
    img = Image.new("RGB", (W, H), (9, 10, 30))
    glow = Image.new("RGB", (W, H), (9, 10, 30))
    d = ImageDraw.Draw(glow)
    d.ellipse((-W * .3, H * .05, W * 1.3, H * .75), fill=(120, 50, 230))
    return Image.blend(img, glow.filter(ImageFilter.GaussianBlur(120)), .6)


def rounded(im, radius):
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *im.size), radius, fill=255)
    out = im.convert("RGBA")
    out.putalpha(mask)
    return out


# 1. overview: the existing cover (4:5) centred on a blurred, stretched copy of itself
cover = Image.open(OUT / "promo-poster.png").convert("RGB")
bg = cover.resize((W, H)).filter(ImageFilter.GaussianBlur(40))
bg = Image.blend(bg, Image.new("RGB", (W, H), (9, 10, 30)), .45)
fg = cover.resize((W, round(W * cover.height / cover.width)))
bg.paste(fg, (0, (H - fg.height) // 2))
bg.save(OUT / "reel-overview.webp", quality=80)

# 2. install: the installer window, large, with a soft shadow
img = night()
win = Image.open(OUT / "qs-install.png").convert("RGB")
ww = W - 64
win = rounded(win.resize((ww, round(ww * win.height / win.width))), 22)
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle((32, (H - win.height) // 2 + 14, 32 + ww, (H + win.height) // 2 + 14), 22, fill=(0, 0, 0, 170))
img = Image.alpha_composite(img.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(24)))
img.alpha_composite(win, (32, (H - win.height) // 2))
img.convert("RGB").save(OUT / "reel-install.webp", quality=80)
print("wrote", OUT / "reel-overview.webp", OUT / "reel-install.webp")
