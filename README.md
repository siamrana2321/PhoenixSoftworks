# Phoenix Softworks website

A plain static site (HTML, CSS, a little JavaScript). No packages, no tracking, no cookies.
The site is in English only.

| Page | What it is |
|---|---|
| `index.html` | Home, the **company**: who we are, the product portfolio, a company section, one product band and a contact call |
| `products/index.html` | Products: every product as a card, drawn from `assets/js/products.js` |
| `products/demo-one.html`, `products/demo-two.html` | sample products, written from the master template |
| `products/palmcursor.html` | PalmCursor's own page: two Facebook videos, setup, features, prices, questions |
| `products/palmcursor-download.html` | PalmCursor's download page: the installer, the phone app, the free-trial steps, the Windows warning explained, how to order, renew or move to a new PC |
| `products/palmcursor-app.html` | **The Android app** (the code on PalmCursor's Home page leads here, through the Worker's `/go/app`): the download button, the phone's install questions drawn (`APP_ART`), connecting with pictures, what to check if the PC is not found, and that iPhone does not work. English / Bangla switch; a phone set to Bangla starts in Bangla. Written in `palmcursor_app()` in `tools/build.py` |
| `products/palmcursor-quick-start.html` | PalmCursor's Quick Start guide (install, connect, free trial and buying, using it, problems), with a contents bar and an **English / Bangla** switch (`?lang=bn` makes a shareable Bangla link). The app comes first; the way through the phone's browser is under `#browser`. The two warning screens are drawings in the site's own CSS (`.qs-win`, `.qs-ph`); the rest are real screenshots (`assets/palmcursor/qs-*.png`, `app-*.png`, `pc-allow*.png`; the ones ending in `-bn` show in Bangla). It is written in `quick_start()` in `tools/build.py`; every sentence is given in both languages by `bi(en, bn)` |
| `products/palmcursor-terms.html` | PalmCursor's licence terms (from `tools/palmcursor-terms.txt`, a copy of the program's `EULA.txt`) |
| `services.html` | **On-demand software**: the page for custom work (hero with the owner's portrait, what we can build, how it works, what to tell us, a Messenger/WhatsApp call). There is no form on purpose: the privacy page says the site has none. Written by `services_page()` in `tools/build.py`; the same portrait is on the home page in a panel (`services_teaser()`). To change the name and the line under the portrait, edit `OWNER_NAME` and `OWNER_LINE` above `owner_photo()`. The picture is `assets/siam.webp` (and `siam-small.webp` for phones): the photo with its background removed. The list of things we build (`build`), the four steps (`how_steps`) and the checklist (`tell`) are in `services_page()` |
| `how-to-buy.html` | How to buy: the four steps and what to know before ordering (in the menu and the footer) |
| `contact.html` | Contact: Messenger, WhatsApp (shown when set), the order form |
| `terms.html` | the company's own **Terms of Use and Sale** (orders, payment, licence keys, trials, refunds, support). Not about one product |
| `privacy.html` | what the site, the order page and our software do with information |
| `palmcursor.html`, `palmcursor-download.html`, `palmcursor-quick-start.html`, `palmcursor-terms.html`, `products.html`, `get.html` | only send visitors on to the new address in `products/` (these were the old addresses, so old links and Facebook posts still work; they keep `?lang=bn`). Listed in `MOVED` in `tools/build.py` |
| `robots.txt`, `sitemap.xml` | for search engines (written by the build) |
| `404.html` | shown for a missing address |

## The products list and the master product template

**One file adds a product: `assets/js/products.js`.** It is the master list. Everything below is drawn or written from it:

| What | Where it comes from |
|---|---|
| the product **slider** on the home page (edge to edge, centred, it loops round with no end; swipe, drag, arrows and dots; the auto-advance is switched off, set `AUTOPLAY` to `true` at the top of `portfolio.js` to bring it back) | `assets/js/portfolio.js` reads the list in the browser |
| the **cards** on the Products page and the "Our other products" cards at the bottom of every product page | the same |
| each product's **own page**, `products/<id>.html`, and its entry in `sitemap.xml` | `python tools/build.py` writes it from the **master template** (`product_page()` in `tools/build.py`) |

Every product therefore follows the same pipeline: **list entry → card + slide → product page → sitemap.**
The sections of a product page are always in the same order: heading with a picture, features, screens, how it works, plans, questions,
a closing call to action, and more products. A product leaves out any section it does not have. The fields of an entry (the card
fields and the `page` block) are described in the comment at the top of `assets/js/products.js`.

### Add a product
1. Put its pictures in `assets/<id>/` (the card picture is 1200 x 750; `tools/make_demo_art.py` shows how the two samples were made).
2. Add one object to `assets/js/products.js` (copy `demo-one` and change the words). Keep the file valid JSON after the `=`.
3. Run `python tools/build.py`. The page, the card, the slide and the sitemap entry now exist.

Two **sample products**, *Demo One* and *Demo Two*, are in the list so you can see everything working. They are marked `"demo": true`
(their pages carry a notice and are kept out of search engines and the sitemap). On the home page and the Products page they show as
blurred cards under a frosted "Coming soon" pane, with none of their real words or pictures drawn. Remove `"demo": true` and they become normal cards. **Delete their two objects from the list, and the
`assets/demo-one` and `assets/demo-two` folders, when you no longer need them.**

A product that is not ready can be `"status": "coming-soon"` with `"url": ""`: it gets a card and a slide with no link.
### The videos on the PalmCursor page
The two videos are Facebook reels from our page. To change one, edit `REELS` in `tools/build.py` (the number in the reel's address
is its `id`, from `https://www.facebook.com/reel/<id>`) and run the build. Each shows one of our own covers
(`assets/palmcursor/reel-*.webp`, made by `tools/make_reel_posters.py`) and loads nothing from Facebook until a visitor presses play, so the
site still sets no cookies by itself. `privacy.html` says so. The old file `assets/palmcursor/promo.mp4` is no longer used.

A `"beta"` product says "Beta" and its button says "Try the beta".

**PalmCursor** has no `page` block. It keeps its own hand-written page (`palmcursor()` in `tools/build.py`: video, setup animation,
prices, download, Quick Start and terms), because it has more than the template holds. It still appears in the slider and the cards like every other product.

The slider and cards need JavaScript (plain scripts, so they also work when `index.html` is opened straight from the folder). Without
JavaScript a visitor gets a link to PalmCursor and to the Products page.

## Orders, downloads and contact buttons

**This is a company site that will hold many products.** The menu is Home, Products, Company, How to buy and a Contact us button; no single product is ever a menu item. On the home page the menu scrolls to the parts of the page and marks the one you are reading; on other pages it links back. How to buy is in the footer and on the product pages. Moving between pages fades instead of flashing. Product pages show where you are with a breadcrumb (Home › Products › PalmCursor). Every page has a back-to-the-top button (it appears after a few screens), and moving between pages fades instead of flashing (browsers that cannot do that just load the page). Each
product gets its **own** pages in `products/`: `palmcursor.html` (the product), `palmcursor-download.html` (its download),
`palmcursor-app.html` (its phone app), `palmcursor-quick-start.html` (its guide) and `palmcursor-terms.html` (its licence terms). The company pages (`index.html`, `terms.html`, `privacy.html`) stay
general. To add a product, add it to `assets/js/products.js` (see above), copy those product functions in `tools/build.py` for its pages, and give its terms their own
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
- **The phone app** is a file of this site: `downloads/PalmCursor-<version>.apk`, made by PalmCursor's `python android/make_app.py release`. To publish a new one,
  put it in `downloads/`, remove the old one and build: the page takes the newest file and shows its version and size. Only ever put a file here that is signed with the real
  app key (the script checks it), or phones cannot update. `assets/palmcursor/qr-app.svg` is the code for `/go/app`.
- **Messenger, Facebook and Instagram** open links in a browser of their own, where downloads fail without a word (Android; table in https://github.com/shalanah/inapp-debugger).
  `js/site.js` notices it, and the app page then shows **Open in the browser** (an `intent://` address) instead of the download button.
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
| `js/site.js` | the phone menu, the header, entrances on scroll, the embers, mouse movement, the menu that follows you down the home page, the picture viewer, the opening answers, the launch price date, and showing the Download and WhatsApp buttons when the owner has set those links |
| `fonts/` | Montserrat (headings) and DM Sans (text), trimmed to Latin letters, with their licences (SIL Open Font Licence) |
| `assets/js/` | `products.js` (the master list of products, the one file to edit to add one) and `portfolio.js` (draws the slider and the cards from it) |
| `assets/` | pictures. The phoenix (`phoenix.webp`, `phoenix-small.webp`, `emblem.svg`, `favicon.png`, `apple-touch-icon.png`) is made from your artwork by `tools/phoenix_art.py`; `logo.png` and `mark.webp` from the round logo by `tools/brand_art.py`; `og.png` by `tools/make_art.py` |
| `tools/brand/` | your original logo and Facebook cover |

**The look: soft violet glow on deep night.** The colours are the logo's (night `#070919`, violet, orchid, magenta) with
the ember gold used for thin things: the small headings, the rules and the best plan's edge. Soft glows sit behind the
phoenix and the cards, and the colours and spacing are set at the top of
`css/style.css`. The block at the very end of `css/style.css`, "design refinement", keeps the rhythm even on every page: the
footer (one short band: logo, links, legal links), the space between sections, the three prices level with each other, the closing card, the
404 page and the compact "why" cards on a phone. Change things there first.

**Motion (16 Dec 2026).** The phoenix and the light dots move gently, the page parts rise in as you scroll, cards lift when pointed at,
the hero follows the pointer a little, and page changes cross-fade (`@view-transition`, with a short fade where a browser cannot do that;
the browser also prepares the next page when you point at a link). Everything stops for visitors whose phone or PC asks for reduced
motion, and the slider then never moves by itself. All of it uses one easing curve, `--ease`, at the top of `css/style.css`.
To add the entrance to something new, give it the class `reveal` (and `reveal-scale` for cards and pictures); `spot` gives a card the light that follows the mouse.

**Which design is live (16 Dec 2026):** the soft-glow design again (violet glows behind the phoenix, floating light dots, no
medallion), because the owner prefers it. It is the design of commit `0d060da` with everything added since: the Quick Start page,
the links, the PalmCursor page's "From your hand to your PC" picture (`LINK_ART` in `tools/build.py`, `.link-art` at the end of
`css/style.css`) and buttons that are never underlined on text pages (only links inside text are). **Professional polish (16 Dec 2026, reviewed with the Vercel Web Interface Guidelines skill):** the home page now has eight sections (hero, Meet PalmCursor, In action, How it works, Why Phoenix Softworks, Prices, Questions, call to action; the four new ones are `home_screens()`, `home_how()`, `home_prices()`, `home_faq()` in `tools/build.py`); the footer has columns; headings are balanced (`text-wrap`), touch taps are quick, prices use aligned digits, brand names carry `translate="no"`, the home hero image is preloaded, the product search data lists prices, and printing hides the page chrome. The product questions are shared as `PC_FAQ`. Not pushed yet; the live design is saved in `PhoenixSoftworks_design_backups\live-ba16d3c`.

Other designs are saved outside the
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
- **Screens:** `assets/palmcursor/` holds copies of PalmCursor's guide pictures (`qs-install` is `pc-install`, `qs-home` is `pc-home`, `qs-browser` is `pc-home-browser`).
- **The second video** on the PalmCursor page shows version 1 (address and PIN), and its text says so. Replace it when a video of version 2 exists (`REELS` in `tools/build.py`).
- **The phoenix:** to change it, replace `tools/brand/phoenix-original.png` (a see-through picture) and
  run `python tools/phoenix_art.py` (needs `pip install pillow numpy opencv-python` once). It cleans the
  edge, makes the pictures, traces the small SVG emblem for the header, footer and browser tab, and then
  run `python tools/make_art.py` (the picture shown when a link is shared).
- **Logo:** `tools/brand/logo-original.png` and `cover-original.png` are your round logo and Facebook cover.
  `python tools/brand_art.py` makes `assets/logo.png` and `mark.webp` from the logo (needs `pip install pillow numpy`).

## A new product

See "The products list and the master product template" above. A product with a `page` block needs nothing in `tools/build.py`.
Only a product that needs something the template does not have (like PalmCursor's video) gets its own function there: write it like
`palmcursor()`, name the page `products/<id>.html`, and add it to `PAGES` and `SEARCHABLE`.

`window_shot("name", "description")` shows a Windows picture on a laptop and
`phone_shot("name", "description")` shows a phone picture in a phone; put the pictures in
`assets/<product>/` and change the folder in those two functions if needed.

**How the pages connect (17 Dec 2026).** Every page has the menu, the footer and a breadcrumb trail (Home > Products > PalmCursor ...).
The five PalmCursor pages (overview, download, phone app, Quick Start, licence terms: `PC_TABS`) share one top, built by `pc_top()` in `tools/build.py`: the breadcrumbs, then a
bar with the product on the left and its pages on the right. Do not put breadcrumbs or the product badge in those pages' own headings; `pc_top()`
takes them out and puts them in the bar. Every page uses the same width (`--wrap`) between the same two edges: the header, the PalmCursor bar, the headings and the text. Do not narrow a page.
Terms, Privacy and licence terms are plain documents built by `doc_page()`: the title, then one panel with the intro and the numbered text. All their
paragraphs are justified (`text-align: justify` with hyphenation, in `css/style.css`); the capital-letter headings of the licence terms are set as sentences.
The space between parts of a page is set once, at the end of `css/style.css`
("rhythm"): every second part sits on a soft band. When you add a page, give it a breadcrumb and put it in the menu or the footer, so that nothing is a dead end.
