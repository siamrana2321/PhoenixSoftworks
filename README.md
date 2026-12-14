# Phoenix Softworks website

A plain static site (HTML, CSS, a little JavaScript). No packages, no tracking, no cookies.
The site is in English only.

| Page | What it is |
|---|---|
| `index.html` | the company and its software |
| `palmcursor.html` | the product page: video, features, screens, prices, questions |
| `terms.html` | PalmCursor's terms (from `tools/palmcursor-terms.txt`) |
| `privacy.html` | what the site and the software do with information |
| `404.html` | shown for a missing address |

## Change something

1. Edit the words in **`tools/build.py`** (never the `.html` files: they are written over).
2. Run `python tools/build.py`.
3. To look, run `python -m http.server` in this folder and open <http://localhost:8000>. (Opening
   `index.html` straight from the folder works too, but browsers then refuse the site's own
   fonts and show a plain one.) Then commit and push.

Every text is written as `t("English", "বাংলা")`. Only the English is shown. The Bangla is kept so
that you can bring back the language switch later: set `BANGLA = True` near the top of
`tools/build.py` and build again. (Bangla words added after now would need writing in too.)

| Folder | What it holds |
|---|---|
| `css/style.css` | the design: colours, type, spacing, device frames, motion |
| `js/site.js` | the phone menu, the header, entrances on scroll, the embers, mouse movement, the picture viewer, the opening answers, the launch price date |
| `fonts/` | Montserrat (headings) and DM Sans (text), trimmed to Latin letters, with their licences (SIL Open Font Licence) |
| `assets/` | pictures. The phoenix (`phoenix.webp`, `phoenix-small.webp`, `emblem.svg`, `favicon.png`, `apple-touch-icon.png`) is made from your artwork by `tools/phoenix_art.py`; `logo.png` and `mark.webp` from the round logo by `tools/brand_art.py`; `og.png` by `tools/make_art.py` |
| `tools/brand/` | your original logo and Facebook cover |

Motion is kept gentle and stops completely for visitors whose phone or PC asks for reduced motion
(everything is then simply shown). Loops also pause when their section is off screen or the tab is
hidden. All of it uses one easing curve, `--ease` at the top of `css/style.css`. To add the
entrance to something new, give it the class `reveal` (and `reveal-scale` for cards and pictures);
`spot` gives a card the light that follows the mouse.

## Put it online with GitHub Pages

The repository must be **public** on a free account, so put only website files in it. Never
copy program source, keys or customer records here.

The repository is <https://github.com/siamrana2321/PhoenixSoftworks>. After a change:

```powershell
git add -A
git commit -m "What changed"
git push
```

To switch the site on (once): in the repository, **Settings → Pages → Build and deployment →
Deploy from a branch**, choose `main` and `/ (root)`, then **Save**. After a few minutes the site
is at <https://siamrana2321.github.io/PhoenixSoftworks/>.

If you use another account or name, change `ADDRESS` at the top of `tools/build.py` and build
again, or shared links will show the wrong picture.

GitHub does not allow Pages to be used mainly as an online shop or for taking payments. Keep
this an information site; buying happens by message. If you ever add payment to the site, move
it to a host that allows that.

## Things to keep up to date

- **Prices** are copied from PalmCursor (`owner/records.py`). Change both together.
- **Launch price:** the page switches to the normal price by itself on 1 February 2027. The
  video (`assets/palmcursor/promo.mp4`) still mentions the offer: replace it then.
- **Terms:** after changing PalmCursor's `EULA.txt`, copy it to `tools/palmcursor-terms.txt` and build.
- **Screens:** `assets/palmcursor/` holds copies of PalmCursor's guide pictures.
- **The phoenix:** to change it, replace `tools/brand/phoenix-original.png` (a see-through picture) and
  run `python tools/phoenix_art.py` (needs `pip install pillow numpy opencv-python` once). It cleans the
  edge, makes the pictures, traces the small SVG emblem for the header, footer and browser tab, and then
  run `python tools/make_art.py` (the picture shown when a link is shared).
- **Logo:** `tools/brand/logo-original.png` and `cover-original.png` are your round logo and Facebook cover.
  `python tools/brand_art.py` makes `assets/logo.png` and `mark.webp` from the logo (needs `pip install pillow numpy`).

## A new product

In `tools/build.py`:

1. In `products()`, copy PalmCursor's `dict(...)` block and change the name, words, pictures and
   price line. Products sit two to a row (a single product gets the whole row), and the
   "More software is on the way" box fills the next free place.
2. Write a function like `palmcursor()` for its page and add it to the list in `main()`.
3. The top menu has one "Software" link that goes to the product list, so it needs no change; add the
   new page to `sitemap.xml`'s list in `main()`.

`window_shot("name", "description")` shows a Windows picture on a laptop and
`phone_shot("name", "description")` shows a phone picture in a phone; put the pictures in
`assets/<product>/` and change the folder in those two functions if needed.
