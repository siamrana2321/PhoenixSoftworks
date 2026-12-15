# Phoenix Softworks website

A plain static site (HTML, CSS, a little JavaScript). No packages, no tracking, no cookies.
The site is in English only.

| Page | What it is |
|---|---|
| `index.html` | Home: the company, its first product, why us, how to reach us |
| `products.html` | Products: every product (cards), and a "more on the way" card |
| `how-to-buy.html` | How to buy: the four steps and what to know before ordering |
| `contact.html` | Contact: Messenger, WhatsApp (shown when set), the order form |
| `palmcursor.html` | the product page: video, features, screens, prices, questions |
| `palmcursor-download.html` | PalmCursor's download page: the installer, the free-trial steps, the Windows and Chrome warnings explained, how to order, renew or move to a new PC |
| `palmcursor-quick-start.html` | PalmCursor's Quick Start guide as a page of the site (install, connect, free trial and buying, using it, problems), with a contents bar and an **English / Bangla** switch (`?lang=bn` makes a shareable Bangla link). The two warning screens are drawings in the site's own CSS (`.qs-win`, `.qs-ph`); the rest are real screenshots (`assets/palmcursor/qs-*.png`). It is written in `quick_start()` in `tools/build.py`; every sentence is given in both languages by `bi(en, bn)` |
| `palmcursor-terms.html` | PalmCursor's licence terms (from `tools/palmcursor-terms.txt`, a copy of the program's `EULA.txt`) |
| `get.html` | only sends visitors on to `palmcursor-download.html` (the old address) |
| `terms.html` | the company's own **Terms of Use and Sale** (orders, payment, licence keys, trials, refunds, support). Not about one product |
| `privacy.html` | what the site, the order page and our software do with information |
| `robots.txt`, `sitemap.xml` | for search engines (written by the build) |
| `404.html` | shown for a missing address |

## Orders, downloads and contact buttons

**This is a company site that will hold many products.** The menu is Home, Products, How to buy and a Contact us button, and each is **its own page** (nothing scrolls down a page: the menu always changes the page, and the current one is marked). Product pages show where you are with a breadcrumb (Home › Products › PalmCursor). Every page has a back-to-the-top button (it appears after a few screens), and moving between pages fades instead of flashing (browsers that cannot do that just load the page). Each
product gets its **own** pages: `palmcursor.html` (the product), `palmcursor-download.html` (its download) and
`palmcursor-quick-start.html` (its guide) and `palmcursor-terms.html` (its licence terms). The company pages (`index.html`, `terms.html`, `privacy.html`) stay
general. To add a product, copy those three product functions in `tools/build.py`, give them the new product's name
and pictures, add its card to `products()` (it then appears on the Products page and, if it is the only one, on Home) and its pages to `PAGES` and `SEARCHABLE`, and give its terms their own
`tools/<product>-terms.txt`. Download buttons belong to a **product**, never to the company-level menu.

The site takes no orders or payments itself (GitHub Pages does not allow that). **Order now** buttons open the
order page on the owner's Cloudflare Worker. The links the owner may want to change (the installer on Google Drive,
the Facebook page, Messenger and WhatsApp) are **not written into the pages**. Every such button
points at a short address on the Worker, such as `…workers.dev/go/installer`, and the Worker sends the visitor to the
link the owner has saved in their Telegram app (Today → Your links). So a link is changed in Telegram, and the site
follows at once: nothing here needs editing, building or pushing.

- `WORKER` near the top of `tools/build.py` is the Worker's address. `go("installer")` makes its `/go/` links.
- The **Download the installer** button points at `/go/installer`. When the owner's link is a Google Drive file, the Worker
  sends the visitor to Drive's direct-download address, so the download **starts by itself** (no Drive page).
  `/go/installer-page` is the normal Drive page, offered as "open the download page" if the download does not
  start. The **Quick Start guide** is a page of this site (`palmcursor-quick-start.html`), so its **Read** button is a plain link and needs no Worker setting.
- The **Download** buttons (installer) and the **WhatsApp** buttons are marked `data-need="…"`. They stay
  hidden until the Worker's `/api/config` says that link is set (`js/site.js` asks it, and the CSS rule at the end of
  `css/style.css` hides the others). A button marked `data-without="installer"` ("Ask us for the download link")
  shows while the installer link is not set.
- Prices and the launch offer on the pages are still written here (they switch by date); change them in `tools/build.py`.
- The style and script addresses carry a short code from their contents (`css/style.css?v=…`), so a changed file is
  never served stale from a cache. `build.py` writes it; do not edit it by hand.
- Search engines: every page has a title, description, canonical address and social tags; the home page has
  Organization data and the PalmCursor page has SoftwareApplication data (no prices in them, so they cannot go stale).
- The privacy page says what the order page collects. Keep it true if the order form changes.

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
| `js/site.js` | the phone menu, the header, entrances on scroll, the embers, mouse movement, the picture viewer, the opening answers, the launch price date, and showing the Download and WhatsApp buttons when the owner has set those links |
| `fonts/` | Montserrat (headings) and DM Sans (text), trimmed to Latin letters, with their licences (SIL Open Font Licence) |
| `assets/` | pictures. The phoenix (`phoenix.webp`, `phoenix-small.webp`, `emblem.svg`, `favicon.png`, `apple-touch-icon.png`) is made from your artwork by `tools/phoenix_art.py`; `logo.png` and `mark.webp` from the round logo by `tools/brand_art.py`; `og.png` by `tools/make_art.py` |
| `tools/brand/` | your original logo and Facebook cover |

**The look: crisp light, not blurry glow.** The colours are the logo's (night `#070919`, violet, orchid, magenta) with
the ember gold used only for thin things: the small headings, the rules and the best plan's edge. There are no blurred
blobs, soft spots or glowing borders. Light is drawn sharply: a medallion, a thin ring and a travelling arc of light
round the phoenix (`.hero-art`, `.aura`), fine sparks (`.embers`, drawn in `js/site.js`), a hairline rule between
sections, flat deep surfaces (`--surface`) with a gradient edge (`--edge`). The block at the end of `css/style.css`,
"majestic", sets this; change `--surface`, `--hair`, `--edge` and `--rule` at its top to adjust the whole site.

Motion is kept gentle and stops completely for visitors whose phone or PC asks for reduced motion
(everything is then simply shown). Loops also pause when their section is off screen or the tab is
hidden. All of it uses one easing curve, `--ease` at the top of `css/style.css`. To add the
entrance to something new, give it the class `reveal` (and `reveal-scale` for cards and pictures);
`spot` gives a card the light that follows the mouse.

**Which design is live (16 Dec 2026):** the soft-glow design again (violet glows behind the phoenix, floating light dots, no
medallion), because the owner prefers it. It is the design of commit `0d060da` with everything added since: the Quick Start page,
the links, the PalmCursor page's "From your hand to your PC" picture (`LINK_ART` in `tools/build.py`, `.link-art` at the end of
`css/style.css`) and buttons that are never underlined on text pages (only links inside text are). Other designs are saved outside the
repository in `PhoenixSoftworks_design_backups` (each with a note on how to bring it back): `majestic-github-24175da` (crisp light,
medallion hero), `glow-2026-12-16` (glowing phoenix, longer home page) and `previous-2026-12-16` (calmer, no capital labels).

Other design versions are kept outside the repository, in `PhoenixSoftworks_design_backups` (each with a note on how to bring it
back): `glow-2026-12-16` (a glowing phoenix without circles, a longer home page) and `previous-2026-12-16` (calmer: no capital
labels, no scroll fade-ins, plain lists). The live design is the one on GitHub. The PalmCursor page has "From your hand to
your PC": an animated phone, Wi-Fi and PC picture (`LINK_ART` in `tools/build.py`, `.link-art` at the end of `css/style.css`)
above the three setup steps. Buttons are never underlined on text pages (only links inside text are).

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
