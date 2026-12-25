"""Writes the site's pages. Edit the words here, then:  python tools/build.py

The .html files are what GitHub Pages serves; do not edit them by hand. No packages needed.
"""

import hashlib
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# change these if the site moves or the page is renamed
ADDRESS = "https://siamrana2321.github.io/PhoenixSoftworks/"  # where GitHub Pages will serve it

# The seller's order page (a free Cloudflare Worker). Every link on this site that the seller may want to change
# goes through its /go/ addresses (installer, Quick Start, Facebook, Messenger, WhatsApp). The seller changes
# them in their Telegram app, and this site follows at once: nothing here needs editing or building again.
WORKER = "https://palmcursor-orders.siamrana-recovery2321.workers.dev"
ORDER = WORKER + "/order"


def go(name):
    return f"{WORKER}/go/{name}"


def version(path):
    """A short code from the file's contents, added to its address so a changed file is never served stale from a cache."""
    return hashlib.sha1((ROOT / path).read_bytes()).hexdigest()[:8]


PAGE = go("facebook")
MESSAGE = go("messenger")
TERMS_SOURCE = ROOT / "tools" / "palmcursor-terms.txt"  # a copy of PalmCursor's EULA.txt


def phone_app():
    """The newest PalmCursor app in downloads/ (made by PalmCursor's android/make_app.py): its address, version and size."""
    newest = max((ROOT / "downloads").glob("PalmCursor-*.apk"), key=lambda f: [int(n) for n in re.findall(r"\d+", f.stem)])
    return f"downloads/{newest.name}", newest.stem.split("-")[1], f"{round(newest.stat().st_size / 1024)} KB"

# The site is in English only. The Bangla words are kept beside the English ones in t(...);
# set this to True and build again to bring back the English/Bangla switch.
BANGLA = False


def t(en, bn):
    """The same words in both languages; the visitor sees one."""
    if not BANGLA:
        return en
    return f'<span class="en">{en}</span><span class="bn" lang="bn">{bn}</span>'


ICONS = {
    "code": "M8 8l-4 4 4 4M16 8l4 4-4 4M13 5l-2 14",
    "box": "M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9",
    "tool": "M14.5 6.5a4 4 0 0 0-5.2 5.2L4 17l3 3 5.3-5.3a4 4 0 0 0 5.2-5.2l-2.6 2.6-3-3z",
    "gift": "M4 10h16v10H4zM3 7h18v3H3zM12 7v13M12 7S10 3 8 4s0 3 4 3zM12 7s2-4 4-3 0 3-4 3z",
    "chat": "M4 5h16v11H10l-5 4v-4H4zM8 10h8",
    "shield": "M12 3l7.5 2.8v5.4c0 4.8-3.2 8.2-7.5 9.8-4.3-1.6-7.5-5-7.5-9.8V5.8zM8.8 12l2.3 2.3 4.2-4.3",
    "tag": "M4 4h7l9 9-7 7-9-9zM8.5 8.5h.1",
    "pointer": "M5 3l14 8-6 1.5L9.5 19z",
    "keys": "M3 6h18v12H3zM7 10h.1M11 10h.1M15 10h.1M7.5 14h9",
    "screen": "M3 4h18v12H3zM8 20h8M12 16v4",
    "lock": "M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3M12 14.5v2",
    "play": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM10 8.5l5.5 3.5-5.5 3.5z",
    "clip": "M6 5h12v16H6zM9 5V3h6v2M9 11h6M9 15h4",
    "power": "M12 3v8M7 6.5a8 8 0 1 0 10 0",
    "phone": "M7 2.5h10v19H7zM11 18.5h2",
    "spark": "M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z",
    "pad": "M7 7h10a5 5 0 0 1 5 5v1a4 4 0 0 1-7 2.6H9A4 4 0 0 1 2 13v-1a5 5 0 0 1 5-5zM7 10v4M5 12h4M16 11h.1M18 13h.1",
    "mouse": "M12 3a5 5 0 0 1 5 5v8a5 5 0 0 1-10 0V8a5 5 0 0 1 5-5zM12 7v4",
    "facebook": "M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v7h4v-7h3l1-4h-4V8z",
    "arrow": "M5 12h14M13 6l6 6-6 6",
    "wifi": "M2 9a15 15 0 0 1 20 0M5 12.500a10.500 10.500 0 0 1 14 0M8.500 16a5.500 5.500 0 0 1 7 0M12 19.500h.1",
    "up": "M12 19V5M5 12l7-7 7 7",
    "wallet": "M4 7h16v12H4zM4 7l2-3h12l2 3M15 13h2",
    "key": "M21 2l-2 2m-7.600 7.600a5.500 5.500 0 1 1-7.780 7.780 5.500 5.500 0 0 1 7.780-7.780zm0 0L15.500 7.500m0 0l3 3L22 7l-3-3m-3.500 3.500L19 4",
    "book": "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11",
    "check": "M5 12.5l4.5 4.5L19 7",
    "panes": "M3.500 3.500h7.500v7.500H3.500zM13 3.500h7.500v7.500H13zM3.500 13H11v7.500H3.500zM13 13h7.500v7.500H13z",
    "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c2.600 2.500 3.800 5.500 3.800 9s-1.200 6.500-3.800 9c-2.600-2.500-3.800-5.500-3.800-9S9.400 5.500 12 3z",
    "gear": "M12 8.500a3.500 3.500 0 1 0 0 7 3.500 3.500 0 0 0 0-7zM12 2.500l1.500 2.600 2.900-.7.8 2.900 2.900.8-.7 2.900L21.500 12l-2.600 1.500.7 2.900-2.900.8-.8 2.900-2.900-.7L12 21.500l-1.500-2.600-2.900.7-.8-2.900-2.900-.8.7-2.900L2.500 12l2.600-1.500-.7-2.900 2.900-.8.8-2.900 2.900.7z",
    "download": "M12 4v11M7.5 10.5L12 15l4.500-4.500M5 19h14",
}


def icon(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONS[name]}"/></svg>'


def page(name, title, description, body, current="", root="", head_extra="", noindex=False):
    def link(href, en, bn, key):
        mark = ' aria-current="page"' if key == current else ""
        return f'<a href="{root}{href}"{mark}>{t(en, bn)}</a>'

    if name == "index.html":      # on the home page the menu scrolls to the parts of the page (and marks the one you are on)
        def link(href, en, bn, key):
            return f'<a href="{href}" data-spy="{key}">{t(en, bn)}</a>'
        nav = "".join((link("#top", "Home", "হোম", "top"), link("#products", "Products", "প্রোডাক্ট", "products"),
                       link("#services", "Services", "সার্ভিস", "services"),
                       link("#company", "Company", "কোম্পানি", "company"),
                       f'<a href="how-to-buy.html">{t("How to buy", "কীভাবে কিনবেন")}</a>'))
    else:
        nav = "".join((link("index.html", "Home", "হোম", "home"), link("products/index.html", "Products", "প্রোডাক্ট", "products"),
                       link("services.html", "Services", "সার্ভিস", "services"),
                       link("index.html#company", "Company", "কোম্পানি", "company"),
                       link("how-to-buy.html", "How to buy", "কীভাবে কিনবেন", "how")))
    contact_mark = ' aria-current="page"' if current == "contact" else ""
    contact_href = "#contact" if name == "index.html" else root + "contact.html"
    contact_button = f'<a class="btn btn-main btn-small" href="{contact_href}"{contact_mark}>{t("Contact us", "যোগাযোগ")}</a>'
    switch = '<button class="lang" type="button">বাংলা</button>' if BANGLA else ""
    address = ADDRESS + {"index.html": "", "products/index.html": "products/"}.get(name, name)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    if name in [f"products/{href}" for href, _, _ in PC_TABS]:
        body = pc_top(body, name)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">
{robots}<meta name="theme-color" content="#070919">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="orders-api" content="{WORKER}">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{address}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Phoenix Softworks">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{address}">
<meta property="og:image" content="{ADDRESS}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{ADDRESS}assets/og.png">
<link rel="icon" type="image/svg+xml" href="{root}assets/emblem.svg">
<link rel="icon" type="image/png" sizes="96x96" href="{root}assets/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preload" href="{root}fonts/montserrat.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="{root}fonts/dmsans.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{root}css/style.css?v={version("css/style.css")}">
<script>document.documentElement.classList.add('js')</script>
{head_extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{root}index.html" aria-label="Phoenix Softworks, home">
      <img src="{root}assets/emblem.svg" alt="" width="40" height="40">
      <span translate="no"><b>PHOENI<i>X</i></b><small>SOFTWORKS</small></span>
    </a>
    <button class="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span></button>
    <nav class="main" id="nav" aria-label="Main">
      {nav}
      {switch}
      {contact_button}
    </nav>
  </div>
</header>
<main id="main"{' class="landing"' if name == "index.html" else ""}>
{body}
</main>
<footer>
  <div class="wrap foot">
    <a class="foot-brand" href="{root}index.html" aria-label="Phoenix Softworks, home">
      <img src="{root}assets/emblem.svg" alt="" width="36" height="36" loading="lazy">
      <span translate="no"><b>PHOENI<i>X</i> SOFTWORKS</b><small>Software That Works for You</small></span>
    </a>
    <nav class="foot-links" aria-label="{t("Company", "কোম্পানি")}">
      <a href="{root}products/index.html">{t("Products", "প্রোডাক্ট")}</a>
      <a href="{root}services.html">{t("Services", "সার্ভিস")}</a>
      <a href="{root}index.html#company">{t("Company", "কোম্পানি")}</a>
      <a href="{root}how-to-buy.html">{t("How to buy", "কীভাবে কিনবেন")}</a>
      <a href="{root}contact.html">{t("Contact", "যোগাযোগ")}</a>
      <a href="{PAGE}" rel="noopener">Facebook</a>
    </nav>
    <div class="foot-base">
      <p class="copy">© 2026 Phoenix Softworks. {t("Made in Bangladesh.", "বাংলাদেশে তৈরি।")}</p>
      <nav class="foot-legal" aria-label="{t("Legal", "আইনি")}">
        <a href="{root}terms.html">{t("Terms of Use and Sale", "ব্যবহার ও বিক্রয়ের শর্তাবলি")}</a>
        <a href="{root}products/palmcursor-terms.html" translate="no">PalmCursor {t("licence terms", "লাইসেন্স শর্ত")}</a>
        <a href="{root}privacy.html">{t("Privacy", "গোপনীয়তা")}</a>
      </nav>
    </div>
  </div>
</footer>
<button class="to-top" type="button" aria-label="Back to top">{icon("up")}</button>
<script type="speculationrules">{{"prerender":[{{"where":{{"selector_matches":"a[href$='.html'], a[href$='/'], a[href='index.html']"}},"eagerness":"moderate"}}]}}</script>
<script src="{root}assets/js/products.js?v={version("assets/js/products.js")}"></script>
<script src="{root}assets/js/portfolio.js?v={version("assets/js/portfolio.js")}"></script>
<script src="{root}js/site.js?v={version("js/site.js")}"></script>
</body>
</html>
"""
    return relocate(doc, name)


def relocate(doc, name):
    """Product pages live in products/. Links are written once, from the top folder of the site; this turns them into
    the right address for the folder the page is in, and sends the old product addresses to their new place."""
    depth = name.count("/")

    def move(v):
        if not v or v.startswith(("#", "http:", "https:", "mailto:", "tel:", "data:", "/")):
            return v
        v = re.sub(r"^(palmcursor(?:-[a-z]+)*\.html)", r"products/\1", v)
        v = re.sub(r"^products\.html", "products/index.html", v)
        if depth:
            v = v[len("products/"):] if v.startswith("products/") else "../" * depth + v
        return v
    return re.sub(r'\b(href|src|poster)="([^"]*)"', lambda m: f'{m.group(1)}="{move(m.group(2))}"', doc)


def json_ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>\n"


def crumbs(*items):
    """Where you are: Home, Products, PalmCursor... The last item is the page itself."""
    parts = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<li aria-current="page">{label}</li>')
        else:
            parts.append(f'<li><a href="{href}">{label}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


PC_TABS = (("palmcursor.html", "Overview", "ওভারভিউ"), ("palmcursor-download.html", "Download", "ডাউনলোড"),
           ("palmcursor-app.html", "Phone app", "ফোনের অ্যাপ"), ("palmcursor-quick-start.html", "Quick Start", "কুইক স্টার্ট"), ("palmcursor-terms.html", "Licence terms", "লাইসেন্স শর্ত"))


def pc_top(body, name):
    """The same top for all the PalmCursor pages: the breadcrumbs, then one bar with the product on the left and its pages on the right.
    The breadcrumbs and the product badge are taken out of the page's own heading, so nothing is said twice."""
    here = name.split("/")[-1]
    m = re.search(r'<nav class="crumbs".*?</nav>', body, re.S)
    trail = m.group(0) if m else ""
    body = body.replace(trail, "", 1) if trail else body
    body = re.sub(r'\s*<p class="product-badge">.*?</p>', "", body, count=1, flags=re.S)
    items = "".join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == here else ""}>{t(en, bn)}</a></li>' for h, en, bn in PC_TABS)
    bar = (f'<div class="pc-top"><div class="wrap">{trail}<div class="pc-bar">'
           f'<a class="pc-id" href="palmcursor.html"><img src="assets/palmcursor/mark.svg" alt="" width="40" height="40">'
           f'<span><b>PalmCursor</b>{t("Windows 10 and 11, Android phone", "Windows 10 ও 11, Android ফোন")}</span></a>'
           f'<nav class="pc-tabs" aria-label="PalmCursor pages"><ul>{items}</ul></nav></div></div></div>\n')
    return bar + body


def with_crumbs(body, trail):
    return body.replace("<h1>", crumbs(*trail) + "<h1>", 1)


def page_head(kicker_en, kicker_bn, title, lead="", trail=None):
    lead = f'<p class="lead">{lead}</p>' if lead else ""
    trail = crumbs(*trail) if trail else ""
    return f"""<section class="page-head"><span class="glow g1"></span><div class="wrap">
  {trail}<p class="kicker">{t(kicker_en, kicker_bn)}</p><h1>{title}</h1>{lead}
</div></section>"""


def head(kicker_en, kicker_bn, title, lead="", align=""):
    lead = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="head {align} reveal"><p class="kicker">{t(kicker_en, kicker_bn)}</p><h2>{title}</h2>{lead}</div>'


def whatsapp_button(cls="btn btn-line"):
    return f'<a class="{cls}" href="{go("whatsapp")}" data-need="whatsapp" rel="noopener">{icon("phone")}WhatsApp</a>'


def product_lockup():
    """PalmCursor and Phoenix Softworks logos side by side: shows PalmCursor is a Phoenix Softworks product."""
    return f"""<div class="lockup">
  <span class="lk-product"><img src="assets/palmcursor/mark.svg" alt="" width="68" height="68" loading="lazy"><b translate="no">PalmCursor</b></span>
  <span class="lk-rule" aria-hidden="true"></span>
  <span class="lk-maker"><small>{t("A product of", "একটি প্রোডাক্ট")}</small>
    <span class="brand lk-brand" translate="no"><img src="assets/emblem.svg" alt="" width="44" height="44" loading="lazy"><span><b>PHOENI<i>X</i></b><small>SOFTWORKS</small></span></span></span>
</div>"""


def cta(title, text, order=None, lockup=False):
    top = product_lockup() if lockup else '<span class="emblem" aria-hidden="true"><i class="halo"></i><img src="assets/phoenix-small.webp" alt="" width="120" height="121" loading="lazy"></span>'
    return f"""<section class="cta-band" id="contact"><div class="wrap"><div class="cta reveal reveal-scale">
<span class="cta-glow" aria-hidden="true"></span>
{top}
<h2>{title}</h2><p>{text}</p>
<div class="actions">
  <a class="btn btn-main" href="{ORDER}" rel="noopener">{icon("tag")}{order or t("Order PalmCursor", "PalmCursor অর্ডার করুন")}</a>
  <a class="btn btn-line" href="{MESSAGE}" rel="noopener">{icon("chat")}Messenger</a>
  {whatsapp_button()}
</div></div></div></section>"""


# ---------------------------------------------------------------- device frames

def window_shot(name, alt, lazy=True):
    """A Windows program shown on a laptop."""
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f"""<div class="laptop"><div class="laptop-screen"><img src="assets/palmcursor/{name}.png" alt="{alt}" width="842" height="692"{load}></div><div class="laptop-base"></div></div>"""


def phone_shot(name, alt, lazy=True):
    load = ' loading="lazy"' if lazy else ""
    return f"""<div class="phone"><img src="assets/palmcursor/{name}.png" alt="{alt}" width="780" height="1560"{load}></div>"""


def steps(items):
    """A real sequence: numbered, joined by a line of light."""
    return '<ol class="steps">' + "".join(
        f'<li class="reveal"><span class="step-n">{n}</span><h3>{title}</h3><p>{text}</p></li>'
        for n, (title, text) in enumerate(items, 1)) + "</ol>"


# ---------------------------------------------------------------- the questions people ask about PalmCursor (product page and home page)
PC_FAQ = (
    ("Can I play games with it?", "এটা দিয়ে কি গেম খেলা যায়?",
     "Yes. Since version 1.2.0 the phone is also a game pad. It works with games that play on a keyboard and mouse. A game that only takes a real controller will not work, and some online games refuse input from software.", "হ্যাঁ। ১.২.০ থেকে ফোনটা গেমপ্যাডও। কীবোর্ড-মাউসে খেলা যায় এমন গেমে চলে। শুধু আসল কন্ট্রোলার নেয় এমন গেমে চলবে না, আর কিছু অনলাইন গেম সফটওয়্যারের ইনপুট নেয় না।"),
    ("Is there an app for the phone?", "ফোনের জন্য অ্যাপ আছে?",
     "Yes, since version 2. The Android app finds your PC on your Wi-Fi by itself, so there is no address and no PIN to type. <a href=\"palmcursor-app.html\">Get the phone app</a>.", "হ্যাঁ, ভার্সন ২ থেকে। Android অ্যাপটি আপনার Wi-Fi-তে নিজেই PC খুঁজে নেয়, তাই ঠিকানা বা PIN লিখতে হয় না। <a href=\"palmcursor-app.html\">ফোনের অ্যাপ নিন</a>।"),
    ("I already have PalmCursor. How do I get version 2?", "আগে থেকেই আছে, ভার্সন ২ পাব কীভাবে?",
     "Download the new setup file and run it on the PC: it installs over the old one. Your licence, settings and phones stay, and it costs nothing extra. Then put the app on your phone.", "নতুন ফাইলটি নামিয়ে PC-তে চালান: পুরনোটির উপরেই ইনস্টল হবে। লাইসেন্স, সেটিং ও ফোন থেকে যাবে, বাড়তি টাকা লাগে না। তারপর ফোনে অ্যাপটি নিন।"),
    ("Does it work over the internet?", "ইন্টারনেটের মাধ্যমে চলে?",
     "No. The PC and the phone must be on the same Wi-Fi. That is also why your data stays at home.", "না। PC আর ফোন একই Wi-Fi-তে থাকতে হবে। তাই আপনার ডাটা আপনার কাছেই থাকে।"),
    ("Which phones are supported?", "কোন ফোনে চলে?",
     "Android phones with Android 8 or newer. iPhone and iPad do not work: they refuse this kind of connection.", "Android 8 বা নতুন Android ফোন। iPhone ও iPad-এ চলে না: এগুলো এই ধরনের সংযোগ নিতে দেয় না।"),
    ("The phone asks if it may install the app. Is that normal?", "ফোন অ্যাপ ইনস্টলের অনুমতি চাইছে, স্বাভাবিক?",
     "Yes. Android asks this once for every app that does not come from Google Play, and PalmCursor is not there yet. The <a href=\"palmcursor-app.html#install\">phone app page</a> shows each question with a picture. The app asks for no access to your photos, contacts, location or messages.", "হ্যাঁ। Google Play-র বাইরের যেকোনো অ্যাপেই Android একবার এটা জিজ্ঞেস করে, আর PalmCursor এখনো সেখানে নেই। <a href=\"palmcursor-app.html#install\">ফোনের অ্যাপের পেজে</a> প্রতিটি প্রশ্ন ছবিসহ আছে। অ্যাপটি আপনার ছবি, কন্টাক্ট, লোকেশন বা মেসেজ দেখার অনুমতি চায় না।"),
    ("Windows says it protected my PC. What do I do?", "Windows “protected your PC” দেখাচ্ছে?",
     "The installer is not signed with a paid certificate yet, so Windows may warn. If you got the file from the PalmCursor download page or from us, choose More info, then Run anyway.", "ইনস্টলারটি এখনো পেইড সার্টিফিকেটে সাইন করা নয়, তাই Windows সতর্ক করতে পারে। ফাইলটি PalmCursor-এর ডাউনলোড পেজ বা আমাদের থেকে পেলে More info → Run anyway দিন।"),
    ("Can I use it without the app?", "অ্যাপ ছাড়া চালানো যায়?",
     "Yes, in the phone's browser. Scan the code that the PC shows under <b>Phone browser</b>. The browser warns once, because your own PC makes the certificate. The <a href=\"palmcursor-quick-start.html#browser\">Quick Start</a> shows it with pictures.", "হ্যাঁ, ফোনের ব্রাউজারে। PC-তে <b>Phone browser</b>-এর নিচের কোডটি স্ক্যান করুন। ব্রাউজার একবার সতর্ক করে, কারণ সার্টিফিকেটটি আপনার PC নিজেই বানায়। <a href=\"palmcursor-quick-start.html#browser\">দ্রুত গাইডে</a> ছবিসহ আছে।"),
    ("I changed my PC or reinstalled Windows.", "PC বদলেছি বা Windows নতুন করে দিয়েছি।",
     "On the order page choose New PC, then enter your licence number and the new Device ID. It is free and the end date stays the same.", "অর্ডার পেজে New PC বেছে নিন, লাইসেন্স নম্বর ও নতুন Device ID দিন। টাকা লাগে না, মেয়াদ একই থাকে।"),
    ("How do I renew?", "কীভাবে রিনিউ করব?",
     "On the order page choose Renewal and enter your licence number and Device ID. Renewing early loses no time.", "অর্ডার পেজে Renewal বেছে নিন, লাইসেন্স নম্বর ও Device ID দিন। শেষ হওয়ার আগে রিনিউ করলে সময় নষ্ট হয় না।"),
    ("Can I get a refund?", "টাকা ফেরত পাওয়া যায়?",
     "Please use the free trial first. After a key is delivered, payment is not refunded unless the key cannot be made to work on your PC or the law requires it.", "আগে ফ্রি ট্রায়াল করে নিন। কী দেওয়ার পর টাকা ফেরত হয় না, যদি না কী আপনার PC-তে চালানো অসম্ভব হয় বা আইনে প্রয়োজন হয়।"),
)


# ---------------------------------------------------------------- home

RIBBONS = """<svg class="ribbons" viewBox="0 0 1440 400" preserveAspectRatio="none" aria-hidden="true">
  <defs>
    <linearGradient id="rib1" x1="0" x2="1"><stop offset="0" stop-color="#8b3dff" stop-opacity="0"/><stop offset=".35" stop-color="#a855f7"/>
      <stop offset=".7" stop-color="#e9a0ff"/><stop offset="1" stop-color="#d43bea" stop-opacity="0"/></linearGradient>
    <linearGradient id="rib2" x1="0" x2="1"><stop offset="0" stop-color="#ffa46e" stop-opacity="0"/><stop offset=".5" stop-color="#ffa46e" stop-opacity=".7"/>
      <stop offset="1" stop-color="#c86bfa" stop-opacity="0"/></linearGradient>
    <filter id="soft" x="-5%" y="-50%" width="110%" height="200%"><feGaussianBlur stdDeviation="2.4"/></filter>
  </defs>
  <path class="r1" d="M-20 300C240 210 420 360 720 290S1180 160 1460 250"/>
  <path class="r3" d="M-20 340C300 260 520 380 820 320S1200 230 1460 300"/>
  <path class="r2 flow" d="M-20 300C240 210 420 360 720 290S1180 160 1460 250"/>
  <path class="r2 flow late" d="M-20 340C300 260 520 380 820 320S1200 230 1460 300"/>
</svg>"""


def hero():
    return f"""<section class="hero hero-home">
  <span class="glow g1"></span><span class="glow g2"></span><span class="glow g3"></span>{RIBBONS}
  <div class="wrap hero-grid">
    <div class="hero-art" aria-hidden="true">
      <span class="aura"></span><canvas class="embers"></canvas>
      <div class="bird-move" data-parallax="14"><img class="bird" src="assets/phoenix.webp" alt="" width="960" height="969" fetchpriority="high"></div>
    </div>
    <div class="copy">
      <h1 class="wordmark-block" aria-label="Phoenix Softworks" translate="no"><span class="wordmark">PHOENI<i>X</i></span><span class="subword">SOFTWORKS</span></h1>
      <p class="tagline">Software That Works for You</p>
      <p class="lead">{t("Transforming everyday challenges into practical software solutions. Developing applications that solve problems, simplify tasks, and reduce manual effort.",
                        "রোজকার সমস্যাকে কাজের সফটওয়্যার সমাধানে রূপ দিই। যে অ্যাপ্লিকেশন সমস্যা মেটায়, কাজ সহজ করে আর হাতে-কলমের পরিশ্রম কমায়, সেটাই আমরা বানাই।")}</p>
      <div class="actions">
        <a class="btn btn-main" href="products.html">{t("Explore Our Products", "আমাদের প্রোডাক্ট দেখুন")}</a>
        <a class="btn btn-line" href="contact.html">{t("Get in Touch", "যোগাযোগ করুন")}</a>
      </div>
    </div>
  </div>
</section>"""


# Each product on the home page, as a card. Cards sit two to a row, and the "More software" card fills
# the next free place. To add a product, copy the block, change the words and pictures, and give it
# its own page (see README).
def products():
    return [
        dict(
            name="PalmCursor", mark="assets/palmcursor/mark.svg", href="palmcursor.html", download_href="palmcursor-download.html",
            platform=t("For Windows 10 and 11", "Windows 10 ও 11-এর জন্য"),
            title=t("Your phone is your PC's mouse and keyboard", "আপনার ফোনই PC-র মাউস ও কীবোর্ড"),
            points=(t("Touchpad, typing in Bangla and English, media keys", "টাচপ্যাড, বাংলা-ইংরেজি টাইপিং, মিডিয়া বাটন"),
                    t("See the PC screen on your phone and pinch to zoom", "ফোনে PC-র স্ক্রিন দেখুন, দুই আঙুলে জুম করুন"),
                    t("New: use the phone as a game pad", "নতুন: ফোনটাই গেমপ্যাড"),
                    t("The phone app finds your PC by itself", "ফোনের অ্যাপ নিজেই আপনার PC খুঁজে নেয়")),
            price=f'<span class="launch-only">{t("Launch offer: <b>৳399</b> for the first year. Free 1-day trial.", "লঞ্চ অফার: প্রথম বছর <b>৳৩৯৯</b>। ১ দিন ফ্রি ট্রায়াল।")}</span>'
                  f'<span class="after-only">{t("<b>৳799</b> a year or <b>৳99</b> a month. Free 1-day trial.", "বছরে <b>৳৭৯৯</b> অথবা মাসে <b>৳৯৯</b>। ১ দিন ফ্রি ট্রায়াল।")}</span>',
            link=t("See PalmCursor", "PalmCursor দেখুন"),
            download=t("Download free trial", "ফ্রি ট্রায়াল ডাউনলোড"),
            stage=window_shot("pc-home", "PalmCursor running on a Windows PC") + phone_shot("phone-media", "PalmCursor on a phone, showing media buttons"),
        ),
    ]


LINK_ART = """<div class="link-art" aria-hidden="true">
  <div class="la-dev la-phone"><span class="la-pad"><b class="la-finger"></b><i class="la-tap"></i></span></div>
  <div class="la-link">
    <svg class="la-waves" viewBox="0 0 120 60"><path d="M10 40a50 50 0 0 1 100 0"/><path d="M28 42a32 32 0 0 1 64 0"/><path d="M46 44a14 14 0 0 1 28 0"/><circle cx="60" cy="50" r="2.6"/></svg>
    <svg class="la-wire" viewBox="0 0 400 24"><path id="la-path" d="M0 12H400"/>
      <circle class="pk" r="3.6"><animateMotion dur="2.4s" repeatCount="indefinite"><mpath href="#la-path"/></animateMotion></circle>
      <circle class="pk" r="3.6"><animateMotion dur="2.4s" begin="-0.8s" repeatCount="indefinite"><mpath href="#la-path"/></animateMotion></circle>
      <circle class="pk" r="3.6"><animateMotion dur="2.4s" begin="-1.6s" repeatCount="indefinite"><mpath href="#la-path"/></animateMotion></circle>
    </svg>
  </div>
  <div class="la-dev la-pc"><span class="la-screen"><i class="la-cursor"></i><i class="la-click"></i></span><span class="la-stand"></span></div>
</div>"""



PRODUCT_GRID = """<div class="pgrid" data-products aria-busy="true">
      <div class="pcard skeleton" aria-hidden="true"><div class="pcard-thumb"></div><div class="pcard-body"><i class="sk"></i><i class="sk"></i><i class="sk"></i></div></div>
      <div class="pcard skeleton" aria-hidden="true"><div class="pcard-thumb"></div><div class="pcard-body"><i class="sk"></i><i class="sk"></i><i class="sk"></i></div></div>
      <div class="pcard skeleton" aria-hidden="true"><div class="pcard-thumb"></div><div class="pcard-body"><i class="sk"></i><i class="sk"></i><i class="sk"></i></div></div>
    </div>
    <noscript><p class="pgrid-note">The product list needs JavaScript. Our first product is <a href="palmcursor.html">PalmCursor</a>, and every product is on the <a href="products.html">Products</a> page.</p></noscript>"""


def load_products():
    """The master list, assets/js/products.js (a script that is plain JSON after the "=")."""
    text = (ROOT / "assets/js/products.js").read_text(encoding="utf-8")
    start = text.index("[", text.index("window.PHOENIX_PRODUCTS"))
    return json.loads(text[start:text.rindex("]") + 1])


STATUS_WORD = {"live": "Live", "beta": "Beta", "coming-soon": "Coming soon"}

SLIDER = """<div class="pslider" data-slider>
      <div class="pgrid skeleton-row" aria-hidden="true"><div class="pcard skeleton"><div class="pcard-thumb"></div><div class="pcard-body"><i class="sk"></i><i class="sk"></i><i class="sk"></i></div></div></div>
    </div>
    <noscript><p class="pgrid-note">The product slider needs JavaScript. Our first product is <a href="products/palmcursor.html">PalmCursor</a>, and every product is on the <a href="products/index.html">Products</a> page.</p></noscript>"""


def product_page(p):
    """The master template: every product that has a "page" block in assets/js/products.js is written with this.
    The sections are always in this order: heading, features, screens, how it works, plans, questions, closing call, more products."""
    esc = html.escape
    pg = p.get("page", {})
    name = esc(p["name"])
    badge = STATUS_WORD.get(p.get("status", "live"), "Live")
    primary = pg.get("primary") or {"label": "Message us", "href": "contact.html"}
    secondary = pg.get("secondary")
    tags = "".join(f"<li>{esc(x)}</li>" for x in p.get("tags", []))
    demo = ('<div class="wrap"><p class="demo-note" role="note"><b>Demo product.</b> This page shows the master template. '
            'Nothing here describes a real program.</p></div>') if p.get("demo") else ""
    actions = f'<a class="btn btn-main" href="{esc(primary["href"])}">{esc(primary["label"])}</a>'
    if secondary:
        actions += f'<a class="btn btn-line" href="{esc(secondary["href"])}">{esc(secondary["label"])}</a>'
    sections = []
    if pg.get("features"):
        cards = "".join(f'<article class="reveal reveal-scale spot">{icon(f.get("icon", "spark"), "i big")}<h3>{esc(f["title"])}</h3><p>{esc(f["text"])}</p></article>'
                        for f in pg["features"])
        sections.append(f"""<section class="features" id="features"><div class="wrap">
    {head("Features", "ফিচার", f"What {name} does")}
    <div class="feature-lead">{cards}</div>
  </div></section>""")
    if pg.get("screens"):
        figs = "".join(f'<figure class="reveal reveal-scale"><a href="{esc(s["src"])}" aria-label="{esc(s.get("caption", "Picture"))}: open the full picture"><img src="{esc(s["src"])}" alt="{esc(s["alt"])}" width="1200" height="750" loading="lazy" decoding="async"></a><figcaption>{esc(s.get("caption", ""))}</figcaption></figure>'
                       for s in pg["screens"])
        sections.append(f"""<section class="screens" id="screens"><div class="wrap">
    {head("Screens", "স্ক্রিন", "What you will see", "Tap a picture to open it full size.")}
    <div class="shots">{figs}</div>
  </div></section>""")
    if pg.get("steps"):
        sections.append(f"""<section class="setup" id="how"><div class="wrap">
    {head("How it works", "কীভাবে চলে", "From start to finish")}
    {steps([(esc(s["title"]), esc(s["text"])) for s in pg["steps"]])}
  </div></section>""")
    if pg.get("plans"):
        plans = ""
        for pl in pg["plans"]:
            points = "".join(f"<li>{esc(x)}</li>" for x in pl.get("points", []))
            best = " best" if pl.get("best") else ""
            plans += (f'<article class="plan{best} reveal reveal-scale"><h3>{esc(pl["name"])}</h3><p class="amount">{esc(pl["price"])}</p>'
                      f'<p class="per-month">{esc(pl.get("note", ""))}</p><ul>{points}</ul></article>')
        sections.append(f"""<section class="pricing" id="pricing"><span class="glow g1"></span><div class="wrap">
    {head("Plans", "প্ল্যান", "Choose a plan")}
    <div class="plans n{len(pg["plans"])}">{plans}</div>
  </div></section>""")
    if pg.get("faq"):
        rows = "".join(f'<details class="reveal"><summary>{esc(q["q"])}</summary><p>{esc(q["a"])}</p></details>' for q in pg["faq"])
        sections.append(f"""<section class="questions" id="questions"><div class="wrap">
    {head("Questions", "প্রশ্নোত্তর", "Questions and answers")}
    <div class="faq two">{rows}</div>
  </div></section>""")
    cta_block = pg.get("cta") or {"title": f"Questions about {p['name']}?", "text": "Message us. We answer in Bangla or English."}
    sections.append(f"""<section class="cta-band" id="contact"><div class="wrap"><div class="cta reveal reveal-scale">
<span class="cta-glow" aria-hidden="true"></span>
<span class="emblem" aria-hidden="true"><i class="halo"></i><img src="assets/phoenix-small.webp" alt="" width="120" height="121" loading="lazy"></span>
<h2>{esc(cta_block["title"])}</h2><p>{esc(cta_block["text"])}</p>
<div class="actions"><a class="btn btn-main" href="{MESSAGE}" rel="noopener">{icon("chat")}Message us</a>
  <a class="btn btn-line" href="contact.html">More ways to reach us</a></div></div></div></section>""")
    more_head = head("More from us", "আরও", "Our other products").replace("<h2>", '<h2 id="more-title">')
    more = f"""<section class="portfolio more-products" id="more" aria-labelledby="more-title"><div class="wrap">
    {more_head}
    <div class="pgrid" data-products data-exclude="{esc(p['id'])}" aria-busy="true"></div>
    <p class="more"><a href="products/index.html">See all products{icon("arrow", "i arrow")}</a></p>
  </div></section>"""
    body = f"""
<section class="hero hero-product tpl-hero">
  <span class="glow g1"></span><span class="glow g2"></span>{RIBBONS}
  <div class="wrap split">
    <div class="copy">
      {crumbs(("Home", "index.html"), ("Products", "products/index.html"), (name, None))}
      <p class="product-badge"><img src="assets/emblem.svg" alt="" width="40" height="40"><span><b translate="no">{name}</b>{badge}</span></p>
      <h1>{esc(pg.get("title") or p["tagline"])}</h1>
      <p class="lead">{esc(pg.get("summary") or p["description"])}</p>
      {f'<ul class="pcard-tags">{tags}</ul>' if tags else ""}
      <div class="actions">{actions}</div>
    </div>
    <div class="tpl-art"><img src="{esc(p["thumbnail"])}" alt="{name}: a picture of the product" width="1200" height="750" fetchpriority="high"></div>
  </div>
</section>
{demo}
{"".join(sections)}
{more}
"""
    software = json_ld({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": p["name"],
                        "applicationCategory": "UtilitiesApplication", "description": p["description"],
                        "url": ADDRESS + f"products/{p['id']}.html",
                        "publisher": {"@type": "Organization", "name": "Phoenix Softworks", "url": ADDRESS}})
    return page(f"products/{p['id']}.html", f"{p['name']}: {p['tagline']}", p["description"], body, "products", head_extra=software,
                noindex=bool(p.get("demo")))


def company_cta():
    return f"""<section class="cta-band" id="contact"><div class="wrap"><div class="cta reveal reveal-scale">
<span class="cta-glow" aria-hidden="true"></span>
<span class="emblem" aria-hidden="true"><i class="halo"></i><img src="assets/phoenix-small.webp" alt="" width="120" height="121" loading="lazy"></span>
<h2>{t("Questions about our software?", "আমাদের সফটওয়্যার নিয়ে প্রশ্ন?")}</h2>
<p>{t("Message us about a product, an order or anything else. We answer in Bangla or English.", "প্রোডাক্ট, অর্ডার বা অন্য কিছু নিয়ে মেসেজ করুন। আমরা বাংলা বা ইংরেজিতে উত্তর দিই।")}</p>
<div class="actions">
  <a class="btn btn-main" href="{MESSAGE}" rel="noopener">{icon("chat")}{t("Message us", "মেসেজ করুন")}</a>
  <a class="btn btn-line" href="contact.html">{t("More ways to reach us", "যোগাযোগের আরও উপায়")}</a>
</div></div></div></section>"""


# ---------------------------------------------------------------- on-demand software (services)
# The person in the picture. Change the name and the line under it here.
OWNER_NAME = "Mohammad Siam Ahmed Rana"
OWNER_LINE = "Software Engineer"


def owner_photo(caption=True, cls=""):
    load = 'loading="lazy"' if "bare" in cls else 'fetchpriority="high"'
    cap = f'<figcaption><b>{OWNER_NAME}</b><span>{OWNER_LINE}</span></figcaption>' if caption else ""
    return (f'<figure class="svc-photo {cls}"><span class="svc-halo" aria-hidden="true"></span>'
            f'<img src="assets/siam.webp" srcset="assets/siam-small.webp 520w, assets/siam.webp 880w" sizes="(max-width: 880px) 80vw, 440px" '
            f'width="880" height="880" alt="{t("Portrait of", "ছবি:")} {OWNER_NAME}, {OWNER_LINE} {t("at", "")} Phoenix Softworks" {load}>{cap}</figure>')


def services_cta():
    return f"""<section class="cta-band" id="contact"><div class="wrap"><div class="cta reveal reveal-scale">
<span class="cta-glow" aria-hidden="true"></span>
<span class="emblem" aria-hidden="true"><i class="halo"></i><img src="assets/phoenix-small.webp" alt="" width="120" height="121" loading="lazy"></span>
<h2>{t("Have an idea for a program?", "আপনার মাথায় কোনো সফটওয়্যারের আইডিয়া আছে?")}</h2>
<p>{t("Message us in a few lines. We will reply in Bangla or English and talk it through with you.", "কয়েক লাইনে মেসেজ করুন। আমরা বাংলা বা ইংরেজিতে উত্তর দেব আর আপনার সাথে আলোচনা করব।")}</p>
<div class="actions">
  <a class="btn btn-main" href="{MESSAGE}" rel="noopener">{icon("chat")}{t("Tell us your idea", "আইডিয়া জানান")}</a>
  {whatsapp_button()}
</div></div></div></section>"""


def services_teaser():
    """On the home page: one wide card. Words on the left, the three main kinds of work in the middle, the portrait in a ring on the right."""
    kinds = (("panes", "violet", t("Windows Programs", "Windows প্রোগ্রাম")), ("globe", "blue", t("Websites &amp; Web Apps", "ওয়েবসাইট ও ওয়েব অ্যাপ")),
             ("gear", "pink", t("Business Tools &amp; Automation", "ব্যবসার টুল ও অটোমেশন")))
    return f"""<section class="svc-teaser" id="services" aria-labelledby="svc-title">
  <div class="wrap"><div class="svc-panel reveal reveal-scale">
    <div class="svc-text">
      <p class="kicker">{t("On-demand software", "অন-ডিমান্ড সফটওয়্যার")}</p>
      <h2 id="svc-title">{t("Need software that does not exist yet?", "যে সফটওয়্যার এখনো নেই, সেটা দরকার?")}</h2>
      <p class="lead">{t("Tell us what you need and we will build it for you. You can reach us in Bangla or English.", "কী দরকার আমাদের বলুন, আমরা আপনার জন্য বানিয়ে দেব। বাংলা বা ইংরেজিতে কথা বলতে পারেন।")}</p>
      <div class="actions">
        <a class="btn btn-main" href="services.html">{t("See our services", "সার্ভিস দেখুন")}</a>
        <a class="btn btn-line" href="{MESSAGE}" rel="noopener">{icon("chat")}{t("Message us", "মেসেজ করুন")}</a>
      </div>
    </div>
    <ul class="svc-kinds">{"".join(f'<li><span class="kind-ico {c}">{icon(i)}</span><span>{x}</span></li>' for i, c, x in kinds)}</ul>
    {owner_photo(False, "bare")}
  </div></div>
</section>"""


def services_page():
    build = (("code", t("Programs for Windows", "Windows-এর প্রোগ্রাম"), t("Tools that run on your PC, from a small helper to a full program.", "আপনার PC-তে চলা টুল, ছোট সহায়ক থেকে পূর্ণাঙ্গ প্রোগ্রাম পর্যন্ত।")),
             ("screen", t("Websites and web apps", "ওয়েবসাইট ও ওয়েব অ্যাপ"), t("A site for your business, or a tool that people use in their browser.", "আপনার ব্যবসার সাইট, অথবা ব্রাউজারে চলা টুল।")),
             ("tool", t("Business tools", "ব্যবসার টুল"), t("Billing, stock, records and reports that fit the way you work.", "বিল, স্টক, রেকর্ড ও রিপোর্ট, আপনার কাজের ধরন অনুযায়ী।")),
             ("spark", t("Automation", "অটোমেশন"), t("Let the computer do the jobs you repeat, like sorting files or making reports.", "বারবার করা কাজ কম্পিউটারকে দিয়ে করান, যেমন ফাইল সাজানো বা রিপোর্ট বানানো।")),
             ("phone", t("Tools that use your phone", "ফোন-নির্ভর টুল"), t("Software that works together with a phone, like our own PalmCursor.", "ফোনের সাথে মিলে চলা সফটওয়্যার, যেমন আমাদের নিজেদের PalmCursor।")),
             ("box", t("Changes to existing software", "চলতি সফটওয়্যারে পরিবর্তন"), t("Add a feature, fix a problem or tidy up something you already have.", "নতুন ফিচার যোগ করা, সমস্যা ঠিক করা বা যা আছে তা গুছিয়ে দেওয়া।")))
    how_steps = ((t("Tell us what you need", "কী দরকার জানান"), t("Message us in your own words. A few lines is enough to start.", "নিজের ভাষায় মেসেজ করুন। শুরুর জন্য কয়েক লাইনই যথেষ্ট।")),
                 (t("We talk it through", "আমরা আলোচনা করি"), t("We ask questions and agree with you on what the software will do.", "আমরা প্রশ্ন করি আর সফটওয়্যারটি কী করবে তা আপনার সাথে ঠিক করি।")),
                 (t("We build it", "আমরা বানাই"), t("We make the software and show it to you, so you can tell us what to change.", "আমরা সফটওয়্যারটি বানাই আর আপনাকে দেখাই, যাতে কী বদলাতে হবে বলতে পারেন।")),
                 (t("You start using it", "আপনি ব্যবহার শুরু করেন"), t("We hand it over and help you get started.", "আমরা বুঝিয়ে দিই আর শুরুতে সাহায্য করি।")))
    tell = (t("What you want the software to do", "সফটওয়্যারটি কী কাজ করবে"),
            t("Who will use it, and on what: a Windows PC, a phone or the web", "কারা ব্যবহার করবে, কীসে: Windows PC, ফোন নাকি ওয়েব"),
            t("How you do the job today, if you do it at all", "কাজটা এখন কীভাবে করেন, যদি করেন"),
            t("Any date by which you need it", "কোনো তারিখের মধ্যে দরকার হলে সেটি"),
            t("Your budget, if you have one in mind", "বাজেট, যদি ভেবে থাকেন"))
    body = f"""
<section class="svc-hero"><span class="glow g1"></span><span class="glow g2"></span>
  <div class="wrap svc-grid">
    <div class="svc-copy">
      {crumbs((t("Home", "হোম"), "index.html"), (t("Services", "সার্ভিস"), "services.html"))}
      <p class="kicker">{t("On-demand software", "অন-ডিমান্ড সফটওয়্যার")}</p>
      <h1>{t("Software built around what you need", "আপনার দরকার অনুযায়ী সফটওয়্যার")}</h1>
      <p class="lead">{t("Cannot find a program that does what you need? Tell us. We design and build software to order, and we talk with you in Bangla or English.", "যে কাজের সফটওয়্যার খুঁজে পাচ্ছেন না? আমাদের জানান। আমরা অর্ডার অনুযায়ী সফটওয়্যার ডিজাইন ও তৈরি করি, আর বাংলা বা ইংরেজিতে আপনার সাথে কথা বলি।")}</p>
      <div class="actions">
        <a class="btn btn-main" href="{MESSAGE}" rel="noopener">{icon("chat")}{t("Tell us your idea", "আইডিয়া জানান")}</a>
        {whatsapp_button()}
      </div>
      <p class="svc-note">{t("There is no form to fill in. Just send us a message.", "কোনো ফর্ম পূরণ করতে হবে না। শুধু একটা মেসেজ পাঠান।")}</p>
    </div>
    {owner_photo()}
  </div>
</section>

<section class="svc-build" aria-labelledby="build-title">
  <div class="wrap">
    <div class="head reveal"><p class="kicker">{t("What we can build", "কী কী বানাতে পারি")}</p><h2 id="build-title">{t("Some of the things we make", "যা যা আমরা বানাই")}</h2>
      <p class="lead">{t("A few examples. If yours is not here, ask us anyway.", "কয়েকটি উদাহরণ। আপনারটা না থাকলেও আমাদের জিজ্ঞেস করুন।")}</p></div>
    <dl class="promise-list three">{"".join(f'<div class="reveal reveal-scale spot">{icon(i, "i big")}<dt>{a}</dt><dd>{b}</dd></div>' for i, a, b in build)}</dl>
    <p class="more"><a href="products.html">{t("Prefer ready-made software? See our products", "তৈরি সফটওয়্যার চান? আমাদের প্রোডাক্ট দেখুন")}{icon("arrow", "i arrow")}</a></p>
  </div>
</section>

<section class="how" id="how" aria-labelledby="how-title">
  <div class="wrap">
    <div class="head how-head"><p class="kicker">{t("How it works", "কীভাবে কাজ করে")}</p><h2 id="how-title">{t("From your idea to working software", "আইডিয়া থেকে কাজের সফটওয়্যার")}</h2>
      <p class="lead">{t("Four steps, and we stay in touch the whole way.", "চারটি ধাপ, আর পুরো সময় আমরা যোগাযোগে থাকি।")}</p></div>
    {steps(how_steps)}
  </div>
</section>

<section class="svc-tell" aria-labelledby="tell-title">
  <div class="wrap svc-tell-grid">
    <div class="head left reveal"><p class="kicker">{t("Before you message", "মেসেজ করার আগে")}</p><h2 id="tell-title">{t("What to tell us", "আমাদের কী জানাবেন")}</h2>
      <p class="lead">{t("You do not need to know the technical words. Tell us about the job, and we will work out the rest together.", "প্রযুক্তির কঠিন শব্দ জানতে হবে না। কাজটা কী বলুন, বাকিটা আমরা একসাথে ঠিক করব।")}</p></div>
    <ul class="checklist reveal">{"".join(f'<li><span class="tick">{icon("check")}</span><span>{x}</span></li>' for x in tell)}</ul>
  </div>
</section>
{services_cta()}
"""
    return page("services.html", "On-demand software · Phoenix Softworks",
                "Software built to order by Phoenix Softworks, Bangladesh. Tell us what you need and we will build it. Message us in Bangla or English.",
                body, "services")


def home():
    organization = json_ld({"@context": "https://schema.org", "@type": "Organization", "name": "Phoenix Softworks",
                            "url": ADDRESS, "logo": ADDRESS + "assets/logo.png", "slogan": "Software That Works for You",
                            "sameAs": ["https://www.facebook.com/PhoenixSoftworksOfficial"]})
    company = (("code", t("Made in Bangladesh", "বাংলাদেশে তৈরি"), t("We design, build and support our own software from Bangladesh.", "আমরা বাংলাদেশ থেকে নিজেদের সফটওয়্যার ডিজাইন, তৈরি ও সাপোর্ট করি।")),
               ("tag", t("Clear prices", "পরিষ্কার দাম"), t("The price and the licence period are written down before you buy.", "কেনার আগেই দাম ও মেয়াদ লেখা থাকে।")),
               ("chat", t("Help by message", "মেসেজে সহায়তা"), t("Ask us in Bangla or English on Facebook.", "Facebook-এ বাংলা বা ইংরেজিতে জিজ্ঞেস করুন।")),
               ("shield", t("Your data stays yours", "আপনার ডাটা আপনারই"), t("We keep only what we need to serve you.", "আমরা শুধু প্রয়োজনীয় তথ্যই রাখি।")))
    how_steps = ((t("Choose a product", "প্রোডাক্ট বেছে নিন"), t("Look through our software and open the page of the one you need.", "আমাদের সফটওয়্যার দেখুন, আর যেটি দরকার তার পেজ খুলুন।")),
                 (t("Try it free", "আগে ফ্রি চালান"), t("Where a free trial is offered, download it and use it before you pay.", "ফ্রি ট্রায়াল থাকলে ডাউনলোড করে কেনার আগেই চালিয়ে দেখুন।")),
                 (t("Get help when you need it", "দরকারে সহায়তা নিন"), t("Message us in Bangla or English on Facebook, at any step.", "যেকোনো ধাপে Facebook-এ বাংলা বা ইংরেজিতে মেসেজ করুন।")))
    body = f"""
{hero()}

<section class="portfolio" id="products" aria-labelledby="products-title">
  <div class="wrap">
    <div class="head"><p class="kicker">{t("Our products", "আমাদের প্রোডাক্ট")}</p><h2 id="products-title">{t("Software we make", "আমাদের তৈরি সফটওয়্যার")}</h2>
      <p class="lead">{t("Practical programs for everyday use. Pick one to see what it does.", "রোজকার কাজের সফটওয়্যার। কোনটি কী করে দেখতে বেছে নিন।")}</p></div>
  </div>
  {SLIDER}
  <div class="wrap">
    <p class="more"><a href="products.html">{t("See all products", "সব প্রোডাক্ট দেখুন")}{icon("arrow", "i arrow")}</a></p>
  </div>
</section>

<section class="how" id="how" aria-labelledby="how-title">
  <div class="wrap">
    <div class="head how-head"><p class="kicker">{t("How it works", "কীভাবে কাজ করে")}</p><h2 id="how-title">{t("Simple from the start", "শুরু থেকেই সহজ")}</h2>
      <p class="lead">{t("Three steps, and you are never on your own.", "তিনটি ধাপ, আর আপনি কখনোই একা নন।")}</p></div>
    {steps(how_steps)}
    <p class="more how-more"><a href="how-to-buy.html">{t("How to buy", "কীভাবে কিনবেন")}{icon("arrow", "i arrow")}</a></p>
  </div>
</section>

{services_teaser()}

<section class="company" id="company" aria-labelledby="company-title">
  <div class="wrap">
    <div class="head"><p class="kicker">{t("Company", "কোম্পানি")}</p><h2 id="company-title">{t("Who we are", "আমরা কারা")}</h2>
      <p class="lead">{t("Phoenix Softworks is a software company in Bangladesh. These are the promises behind every product.", "Phoenix Softworks বাংলাদেশের একটি সফটওয়্যার কোম্পানি। প্রতিটি প্রোডাক্টের পেছনে আমাদের এই প্রতিশ্রুতিগুলো থাকে।")}</p></div>
    <dl class="promise-list">{"".join(f'<div class="reveal reveal-scale spot">{icon(i, "i big")}<dt>{a}</dt><dd>{b}</dd></div>' for i, a, b in company)}</dl>
  </div>
</section>

{company_cta()}
"""
    return page("index.html", "Phoenix Softworks: Software That Works for You",
                "Phoenix Softworks is a software company in Bangladesh. Practical software with clear prices and help in Bangla or English. See our products, starting with PalmCursor.",
                body, "home", head_extra=organization + '<link rel="preload" href="assets/phoenix.webp" as="image" type="image/webp" fetchpriority="high">\n')


def products_page():
    body = f"""
{page_head("Products", "প্রোডাক্ট", t("Our products", "আমাদের প্রোডাক্ট"), t("Practical software for everyday use. Each product has its own page with pictures, prices and a free trial where offered.", "রোজকার কাজের সফটওয়্যার। প্রতিটি প্রোডাক্টের নিজস্ব পেজে ছবি, দাম ও (যেখানে আছে) ফ্রি ট্রায়াল পাবেন।"), ((t("Home", "হোম"), "index.html"), (t("Products", "প্রোডাক্ট"), "products.html")))}
<section class="portfolio" aria-labelledby="all-products">
  <div class="wrap">
    <h2 class="sr-only" id="all-products">{t("All products", "সব প্রোডাক্ট")}</h2>
    {PRODUCT_GRID}
  </div>
</section>
"""
    return page("products/index.html", "Products · Phoenix Softworks",
                "Software from Phoenix Softworks, Bangladesh. Our first product, PalmCursor, turns your phone into your PC's mouse and keyboard.",
                body, "products")


def how_to_buy():
    buying = ((t("Choose a product", "প্রোডাক্ট বেছে নিন"), t("Open its page to see what it does, what it costs and what it needs.", "প্রোডাক্টের পেজে দেখুন কী করে, দাম কত, কী লাগে।")),
              (t("Try it free", "আগে ফ্রি চালান"), t("Where a trial is offered, download it from the product page and use it first.", "ট্রায়াল থাকলে প্রোডাক্টের পেজ থেকে ডাউনলোড করে আগে চালিয়ে দেখুন।")),
              (t("Order online", "অনলাইনে অর্ডার করুন"), t("Fill in the order form and pay by bKash or Nagad. You can also message us.", "অর্ডার ফর্ম পূরণ করে bKash বা Nagad-এ পেমেন্ট করুন। মেসেজও করতে পারেন।")),
              (t("Get your licence", "লাইসেন্স নিন"), t("We check your payment, then your key appears on your order page. Paste it into the program.", "পেমেন্ট যাচাই হলে আপনার কী অর্ডার পেজে দেখা যাবে। কী-টি সফটওয়্যারে বসান।")))
    facts = (("wallet", t("Pay by bKash or Nagad", "bKash বা Nagad-এ পেমেন্ট"), t("Send Money to the number on the order page, then enter the Transaction ID.", "অর্ডার পেজের নম্বরে Send Money করে Transaction ID লিখুন।")),
             ("key", t("Your key, on your order page", "অর্ডার পেজেই আপনার কী"), t("After we check your payment, the key appears there. Save your licence number.", "পেমেন্ট যাচাই হলে কী সেখানেই দেখা যাবে। লাইসেন্স নম্বর লিখে রাখুন।")),
             ("chat", t("Help in Bangla or English", "বাংলা বা ইংরেজিতে সহায়তা"), t("Message us on Facebook or WhatsApp whenever you are stuck.", "আটকে গেলে Facebook বা WhatsApp-এ মেসেজ করুন।")))
    body = f"""
{page_head("How to buy", "কীভাবে কিনবেন", t("Four easy steps", "চারটি সহজ ধাপ"), t("It is simple, and you can try before you pay.", "খুব সহজ, আর কেনার আগে ট্রায়াল করতে পারবেন।"), ((t("Home", "হোম"), "index.html"), (t("How to buy", "কীভাবে কিনবেন"), "how-to-buy.html")))}
<section class="buying">
  <div class="wrap">
    <h2 class="sr-only">{t("The four steps", "চারটি ধাপ")}</h2>
    {steps(buying)}
  </div>
</section>

<section class="promises">
  <div class="wrap">
    {head("Good to know", "জেনে রাখুন", t("Before you order", "অর্ডারের আগে"))}
    <dl class="promise-list three">{"".join(f'<div class="reveal reveal-scale spot">{icon(i, "i big")}<dt>{a}</dt><dd>{b}</dd></div>' for i, a, b in facts)}</dl>
    <p class="needs reveal">{t('Our <a href="terms.html">Terms of Use and Sale</a> explain orders, payment, refunds and support.', 'অর্ডার, পেমেন্ট, রিফান্ড ও সহায়তা আমাদের <a href="terms.html">ব্যবহার ও বিক্রয়ের শর্তাবলিতে</a> আছে।')}</p>
  </div>
</section>
{cta(t("Ready to order?", "অর্ডার করতে প্রস্তুত?"), t("Order PalmCursor now, or message us if you have a question.", "এখনই PalmCursor অর্ডার করুন, কোনো প্রশ্ন থাকলে মেসেজ করুন।"))}
"""
    return page("how-to-buy.html", "How to buy · Phoenix Softworks",
                "How to buy from Phoenix Softworks: choose a product, try it free, order online with bKash or Nagad, and get your licence key on your order page.",
                body, "how")


def contact():
    body = f"""
{page_head("Contact", "যোগাযোগ", t("Contact us", "আমাদের সাথে যোগাযোগ"), t("Message us in Bangla or English. We are happy to help.", "বাংলা বা ইংরেজিতে মেসেজ করুন। আমরা সাহায্য করব।"), ((t("Home", "হোম"), "index.html"), (t("Contact", "যোগাযোগ"), "contact.html")))}
<section class="contact">
  <div class="wrap">
    <h2 class="sr-only">{t("Ways to reach us", "যোগাযোগের উপায়")}</h2>
    <div class="channels">
      <article class="channel reveal reveal-scale spot">{icon("chat", "i big")}<h3>Messenger</h3><p>{t("The quickest way to reach us.", "আমাদের কাছে পৌঁছানোর সবচেয়ে দ্রুত উপায়।")}</p>
        <a class="btn btn-main" href="{MESSAGE}" rel="noopener">{t("Message us", "মেসেজ করুন")}</a></article>
      <article class="channel reveal reveal-scale spot" data-need="whatsapp">{icon("phone", "i big")}<h3>WhatsApp</h3><p>{t("Prefer WhatsApp? Write to us there.", "WhatsApp পছন্দ? সেখানেই লিখুন।")}</p>
        <a class="btn btn-main" href="{go("whatsapp")}" rel="noopener">{t("Open WhatsApp", "WhatsApp খুলুন")}</a></article>
      <article class="channel reveal reveal-scale spot">{icon("tag", "i big")}<h3>{t("Order PalmCursor", "PalmCursor অর্ডার")}</h3><p>{t("Ready to buy? Use the order form.", "কিনতে প্রস্তুত? অর্ডার ফর্ম ব্যবহার করুন।")}</p>
        <a class="btn btn-line" href="{ORDER}" rel="noopener">{t("Open the order form", "অর্ডার ফর্ম খুলুন")}</a></article>
    </div>
    <p class="needs reveal">{t(f'Looking for an answer first? See <a href="how-to-buy.html">How to buy</a> and the <a href="palmcursor.html#questions">PalmCursor questions</a>. News and updates are on our <a href="{PAGE}" rel="noopener">Facebook page</a>.', f'আগে উত্তর খুঁজছেন? <a href="how-to-buy.html">কীভাবে কিনবেন</a> ও <a href="palmcursor.html#questions">PalmCursor-এর প্রশ্নোত্তর</a> দেখুন। খবর ও আপডেট আমাদের <a href="{PAGE}" rel="noopener">Facebook পেজে</a>।')}</p>
  </div>
</section>
"""
    return page("contact.html", "Contact · Phoenix Softworks",
                "Contact Phoenix Softworks on Facebook Messenger or WhatsApp, in Bangla or English, or open the order form.",
                body, "contact")


# ---------------------------------------------------------------- PalmCursor

# The two Facebook reels on the PalmCursor page. "id" is the number in the reel's address
# (https://www.facebook.com/reel/<id>). To change a video, change its id here and run the build.
REELS = [
    {"id": "1641029227246766", "title": "PalmCursor in forty seconds", "text": "What it does and how it feels, in under a minute.",
     "poster": "assets/palmcursor/reel-overview.webp", "alt": "Cover of the video: PalmCursor in forty seconds"},
    {"id": "1157682527178541", "title": "How to install version 1", "text": "The older way, with the address and the PIN. Version 2 is shorter: the app finds your PC.",
     "poster": "assets/palmcursor/reel-install.webp", "alt": "Cover of the video: how to install PalmCursor, showing the installer window"},
]


def reels():
    """A player for upright Facebook reels. Nothing is loaded from Facebook until the visitor presses play
    (the cover is one of our own pictures), so the page itself still has no cookies and no trackers."""
    def url(r):
        return f"https://www.facebook.com/reel/{r['id']}/"
    first = REELS[0]
    picks = "".join(f'''<a class="reel-pick{" on" if i == 0 else ""}" href="{url(r)}" target="_blank" rel="noopener" data-reel="{r["id"]}" data-poster="{r["poster"]}" data-alt="{html.escape(r["alt"])}" data-title="{html.escape(r["title"])}">
        <img src="{r["poster"]}" alt="" width="540" height="960" loading="lazy">
        <span><b>{html.escape(r["title"])}</b><small>{html.escape(r["text"])}</small></span></a>''' for i, r in enumerate(REELS))
    return f'''<div class="reels-grid" data-reels>
      <div class="reel-player reveal reveal-scale">
        <div class="reel-frame" data-frame>
          <a class="reel-cover" href="{url(first)}" target="_blank" rel="noopener" aria-label="Play the video: {html.escape(first["title"])}">
            <img src="{first["poster"]}" alt="{html.escape(first["alt"])}" width="540" height="960" fetchpriority="low">
            <span class="reel-play" aria-hidden="true"><i class="ring"></i><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span>
          </a>
        </div>
      </div>
      <div class="reel-side">
        <div class="reel-list" role="group" aria-label="Choose a video">{picks}</div>
        <p class="reel-note">The videos play from our Facebook page. Nothing is loaded from Facebook until you press play.
          <a class="reel-open" href="{url(first)}" target="_blank" rel="noopener">Open this video on Facebook</a></p>
      </div>
    </div>'''


GAME_FEATURES = (
    ("pad", "Four layouts", "চারটি লেআউট", "Arrows, WASD with mouse look, Racing and Retro for old console games.", "অ্যারো, WASD (মাউস লুকসহ), রেসিং আর পুরনো গেমের রেট্রো।"),
    ("keys", "Your names and keys", "আপনার মতো নাম ও কী", "Rename any button and choose the key it presses, to match your game.", "যেকোনো বাটনের নাম বদলান, আর কোন কী চাপবে ঠিক করুন।"),
    ("phone", "Several fingers at once", "একসাথে কয়েক আঙুল", "Keys stay down while you hold them. Nothing gets stuck if the Wi-Fi drops.", "চেপে ধরলে কী চেপেই থাকে। Wi-Fi কেটে গেলেও কিছু আটকে থাকে না।"),
)


def palmcursor():
    lead_features = (("pointer", "Touchpad and clicks", "টাচপ্যাড ও ক্লিক", "Move, tap, right click and scroll with your fingers.", "আঙুল দিয়ে কার্সর, ক্লিক, রাইট ক্লিক ও স্ক্রল।"),
                     ("keys", "Bangla and English typing", "বাংলা-ইংরেজি টাইপিং", "Type on the PC with your phone's own keyboard.", "ফোনের নিজের কীবোর্ড দিয়ে PC-তে টাইপ করুন।"),
                     ("screen", "PC screen on your phone", "ফোনেই PC-র স্ক্রিন", "See what the PC shows and pinch to zoom.", "PC-র স্ক্রিন দেখুন, দুই আঙুলে জুম করুন।"))
    more_features = (("lock", "Works on the lock screen", "লক স্ক্রিনেও কাজ করে", "Sign in and answer Windows questions from the phone.", "ফোন থেকেই সাইন ইন ও Windows-এর অনুমতি দিন।"),
                     ("play", "Media and shortcuts", "মিডিয়া ও শর্টকাট", "Volume, play and pause, F-keys and common shortcuts.", "ভলিউম, প্লে-পজ, F-কী ও দরকারি শর্টকাট।"),
                     ("clip", "Shared clipboard", "ক্লিপবোর্ড শেয়ার", "Send copied text from phone to PC and back.", "কপি করা লেখা ফোন ও PC-র মধ্যে আদান-প্রদান।"),
                     ("power", "Power control", "পাওয়ার কন্ট্রোল", "Lock, sleep, restart or shut down the PC.", "PC লক, স্লিপ, রিস্টার্ট বা বন্ধ করুন।"),
                     ("shield", "Encrypted, on your network", "এনক্রিপ্টেড, আপনার নেটওয়ার্কে", "You allow each phone on the PC. Nothing goes to the internet.", "প্রতিটি ফোন আপনি PC-তে অনুমতি দেন। কিছুই ইন্টারনেটে যায় না।"),
                     ("phone", "The app finds your PC", "অ্যাপ নিজেই PC খুঁজে নেয়", "No address to type and no PIN.", "ঠিকানা বা PIN লিখতে হয় না।"))
    shots = (("phone-main", "Touchpad", "টাচপ্যাড"), ("phone-keys", "Keys", "কী"), ("phone-media", "Media", "মিডিয়া"),
             ("phone-screen", "Screen view", "স্ক্রিন ভিউ"), ("phone-clipboard", "Clipboard", "ক্লিপবোর্ড"), ("phone-power", "Power", "পাওয়ার"))
    faq = PC_FAQ
    setup = ((t("Install on the PC", "PC-তে ইনস্টল করুন"), t("Download the setup file from the PalmCursor download page, run it and press Accept and install.", "PalmCursor-এর ডাউনলোড পেজ থেকে ফাইলটি নিয়ে চালান এবং Accept and install চাপুন।")),
             (t("Put the app on your phone", "ফোনে অ্যাপটি নিন"), t("Scan the code that the PC shows with your phone's camera, and install the app.", "PC-তে দেখানো কোডটি ফোনের ক্যামেরা দিয়ে স্ক্যান করে অ্যাপটি ইনস্টল করুন।")),
             (t("Tap your PC", "আপনার PC-তে চাপ দিন"), t("The app finds your PC by itself. Tap it, press Allow on the PC, and the phone is your remote.", "অ্যাপ নিজেই আপনার PC খুঁজে নেয়। নামে চাপ দিন, PC-তে Allow চাপুন, ফোনই এখন রিমোট।")))

    def buy(cls, label, href=ORDER):
        return f'<a class="btn {cls}" href="{href}" rel="noopener">{label}</a>'

    body = f"""
<section class="hero hero-product">
  <span class="glow g1"></span><span class="glow g2"></span>{RIBBONS}
  <div class="wrap split">
    <div class="copy">
      {crumbs((t("Home", "হোম"), "index.html"), (t("Products", "প্রোডাক্ট"), "products.html"), ("PalmCursor", None))}
      <p class="product-badge"><img src="assets/palmcursor/mark.svg" alt="" width="40" height="40"><span><b>PalmCursor</b>{t("For Windows 10 and 11", "Windows 10 ও 11-এর জন্য")}</span></p>
      <h1>{t("Your phone is now your PC's mouse and keyboard", "আপনার ফোনই এখন PC-র মাউস ও কীবোর্ড")}</h1>
      <p class="new-line"><a href="palmcursor-app.html"><b>{t("New", "নতুন")}</b> {t("The phone app: it finds your PC by itself", "ফোনের অ্যাপ: নিজেই আপনার PC খুঁজে নেয়")}</a></p>
      <p class="lead">{t("Watching a film and tired of getting up? Control your PC from the sofa with the Android phone in your hand. The app finds your PC by itself: nothing to type.",
                        "মুভি দেখতে দেখতে বারবার উঠতে হচ্ছে? হাতের Android ফোন দিয়েই সোফা থেকে PC চালান। অ্যাপ নিজেই আপনার PC খুঁজে নেয়, কিছু লিখতে হয় না।")}</p>
      <div class="actions">
        {buy("btn-main", icon("download") + t("Download free trial", "ফ্রি ট্রায়াল ডাউনলোড"), "palmcursor-download.html")}
        <a class="btn btn-line" href="#pricing">{icon("tag")}{t("Order now", "এখনই অর্ডার করুন")}</a>
        <a class="btn btn-line" href="#video">{icon("play")}{t("Watch the video", "ভিডিও দেখুন")}</a>
      </div>
    </div>
    <div class="stage" data-parallax="10">
      {window_shot("pc-home", "PalmCursor running on a Windows PC", lazy=False)}
      {phone_shot("phone-screen", "The PC screen shown on a phone", lazy=False)}
    </div>
  </div>
</section>

<section class="gamepad" id="gamepad">
  <div class="wrap">
    {head("New", "নতুন", t("Your phone is a game pad", "আপনার ফোনই গেমপ্যাড"),
          t("Play games on your PC with the phone in your hand, held like a controller. No controller to buy.", "ফোনটা কন্ট্রোলারের মতো ধরে PC-তে গেম খেলুন। আলাদা কন্ট্রোলার কিনতে হয় না।"))}
    <div class="pad-shots">
      <figure class="reveal reveal-scale"><div class="pad-phone"><img src="assets/palmcursor/phone-game.png" alt="The game pad on a phone: a joystick, round buttons and a look area" width="1560" height="780" loading="lazy"></div><figcaption>{t("3D games: walk with the stick, drag to look around", "থ্রি-ডি গেম: জয়স্টিকে হাঁটুন, টেনে চারদিকে দেখুন")}</figcaption></figure>
      <figure class="reveal reveal-scale"><div class="pad-phone"><img src="assets/palmcursor/phone-game-racing.png" alt="The racing controls: steering buttons, gas and brake pedals" width="1560" height="780" loading="lazy"></div><figcaption>{t("Racing: steering, gas, brake and nitro", "রেসিং: স্টিয়ারিং, গ্যাস, ব্রেক ও নাইট্রো")}</figcaption></figure>
    </div>
    <div class="feature-lead">{"".join(f'<article class="reveal reveal-scale spot">{icon(i, "i big")}<h3>{t(en, bn)}</h3><p>{t(a, ab)}</p></article>' for i, en, bn, a, ab in GAME_FEATURES)}</div>
    <p class="needs reveal">{t("It works with games that can be played with a keyboard and mouse. It is good for casual, racing, old console and single-player games, not for competitive shooting. Some online games with anti-cheat do not accept input from software.", "কীবোর্ড-মাউসে খেলা যায় এমন গেমে চলে। ক্যাজুয়াল, রেসিং, পুরনো কনসোল ও একা খেলার গেমের জন্য ভালো; প্রতিযোগিতার শুটিং গেমের জন্য নয়। কিছু অ্যান্টি-চিট অনলাইন গেম সফটওয়্যারের ইনপুট নেয় না।")}</p>
  </div>
</section>

<section class="film reels" id="video">
  <div class="wrap">
    {head("See it", "দেখে নিন", t("Watch PalmCursor", "PalmCursor দেখুন"), t("Two short videos from our Facebook page.", "আমাদের ফেসবুক পেজের দুটি ছোট ভিডিও।"))}
    {reels()}
  </div>
</section>

<section class="setup">
  <div class="wrap">
    {head("Set up", "সেটআপ", t("From your hand to your PC", "আপনার হাত থেকে PC-তে"), t("Your phone and your PC talk over your own Wi-Fi. No cloud, no account.", "ফোন আর PC কথা বলে আপনার নিজের Wi-Fi-তে। ক্লাউড বা অ্যাকাউন্ট লাগে না।"))}
    {LINK_ART}
    {steps(setup)}
    <p class="needs reveal">{t("You need: a Windows 10 or 11 PC, a phone with Android 8 or newer, and both on the same Wi-Fi. <a href=\"palmcursor-quick-start.html\">Read the Quick Start guide</a> for every step, with pictures.", "লাগবে: Windows 10/11 PC, Android 8 বা নতুন ফোন, এবং দুটোই একই Wi-Fi-তে। ছবিসহ প্রতিটি ধাপ <a href=\"palmcursor-quick-start.html\">দ্রুত গাইডে</a> দেখুন।")}</p>
  </div>
</section>

<section class="features">
  <div class="wrap">
    {head("Features", "ফিচার", t("Everything from your hand", "সবকিছু হাতের মুঠোয়"))}
    <div class="feature-lead">{"".join(f'<article class="reveal reveal-scale spot">{icon(i, "i big")}<h3>{t(en, bn)}</h3><p>{t(a, ab)}</p></article>' for i, en, bn, a, ab in lead_features)}</div>
    <ul class="feature-more">{"".join(f'<li class="reveal spot">{icon(i)}<div><h3>{t(en, bn)}</h3><p>{t(a, ab)}</p></div></li>' for i, en, bn, a, ab in more_features)}</ul>
  </div>
</section>

<section class="pricing" id="pricing">
  <span class="glow g1"></span>
  <div class="wrap">
    {head("Pricing", "দাম", t("One key, one PC", "এক লাইসেন্স, এক PC"),
          t("Try it free first. Every plan has all features.", "আগে ফ্রি চালিয়ে দেখুন। প্রতিটি প্ল্যানে সব ফিচার আছে।"))}
    <div class="plans">
      <article class="plan reveal reveal-scale">
        <h3>{t("Free trial", "ফ্রি ট্রায়াল")}</h3><p class="amount">৳0</p>
        <ul><li>{t("One day, once per PC", "এক দিন, প্রতি PC-তে একবার")}</li><li>{t("Touchpad, keyboard and media", "টাচপ্যাড, কীবোর্ড ও মিডিয়া")}</li><li>{t("Screen view, clipboard and power are locked", "স্ক্রিন, ক্লিপবোর্ড ও পাওয়ার বন্ধ")}</li></ul>
        {buy("btn-line", t("Download free trial", "ফ্রি ট্রায়াল ডাউনলোড"), "palmcursor-download.html")}
      </article>
      <article class="plan best reveal reveal-scale">
        <p class="badge"><span class="launch-only">{t("Launch offer: 50% off", "লঞ্চ অফার: ৫০% ছাড়")}</span><span class="after-only">{t("Best value", "সবচেয়ে সাশ্রয়ী")}</span></p>
        <h3>{t("One year", "এক বছর")}</h3>
        <p class="amount"><span class="launch-only"><s>৳799</s> {t("৳399", "৳৩৯৯")}</span><span class="after-only">{t("৳799", "৳৭৯৯")}</span></p>
        <p class="per-month"><span class="launch-only">{t("About ৳33 a month", "মাসে প্রায় ৳৩৩")}</span><span class="after-only">{t("About ৳67 a month", "মাসে প্রায় ৳৬৭")}</span></p>
        <ul>
          <li class="launch-only">{t("First year, until 31 January 2027", "প্রথম বছর, ৩১ জানুয়ারি ২০২৭ পর্যন্ত")}</li>
          <li>{t("Renewal ৳699 a year", "রিনিউ ৳৬৯৯ / বছর")}</li><li>{t("All features", "সব ফিচার")}</li>
        </ul>
        {buy("btn-main", t("Order one year", "এক বছরেরটি অর্ডার করুন"))}
      </article>
      <article class="plan reveal reveal-scale">
        <h3>{t("Monthly", "মাসিক")}</h3><p class="amount">{t("৳99", "৳৯৯")}</p>
        <ul><li>{t("30 days", "৩০ দিন")}</li><li>{t("All features", "সব ফিচার")}</li><li>{t("A new key each month", "প্রতি মাসে নতুন কী")}</li></ul>
        {buy("btn-line", t("Order one month", "এক মাসেরটি অর্ডার করুন"))}
      </article>
    </div>
    <p class="needs reveal">{t('When you install PalmCursor you accept its <a href="palmcursor-terms.html">licence terms</a>. Our <a href="terms.html">general terms</a> explain how we sell.', 'PalmCursor ইনস্টল করলে এর <a href="palmcursor-terms.html">লাইসেন্স শর্তাবলি</a> মানতে হবে। আমরা কীভাবে বিক্রি করি তা আমাদের <a href="terms.html">সাধারণ শর্তাবলিতে</a> আছে।')}</p>
  </div>
</section>

<section class="questions" id="questions">
  <div class="wrap">
    {head("Questions", "প্রশ্নোত্তর", t("Before you buy", "কেনার আগে"))}
    <div class="faq two">{"".join(f'<details class="reveal"><summary>{t(q, qb)}</summary><p>{t(a, ab)}</p></details>' for q, qb, a, ab in faq)}</div>
  </div>
</section>
{cta(t("Try PalmCursor free for a day", "এক দিন ফ্রি চালিয়ে দেখুন"), t("Download it, try it for a day, and order a licence when you are happy.", "ডাউনলোড করে এক দিন চালান, পছন্দ হলে লাইসেন্স অর্ডার করুন।"), lockup=True)}
"""
    software = json_ld({"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PalmCursor",
                        "applicationCategory": "UtilitiesApplication", "operatingSystem": "Windows 10, Windows 11",
        "offers": {"@type": "AggregateOffer", "priceCurrency": "BDT", "lowPrice": "99", "highPrice": "799", "offerCount": "3"},
                        "description": "Use an Android phone on the same Wi-Fi as the mouse, keyboard and screen viewer of a Windows PC.",
                        "url": ADDRESS + "palmcursor.html", "image": ADDRESS + "assets/og.png",
                        "publisher": {"@type": "Organization", "name": "Phoenix Softworks", "url": ADDRESS}})
    return page("products/palmcursor.html", "PalmCursor: your phone is your PC's mouse and keyboard",
                "Control a Windows 10 or 11 PC from an Android phone on the same Wi-Fi: touchpad, Bangla and English typing, screen view and more. Free 1-day trial.",
                body, "products", head_extra=software)


# ---------------------------------------------------------------- terms, privacy, not found

def sentence_case(text):
    """The licence terms come in capitals; headings read better as sentences."""
    text = text.lower()
    text = text[:1].upper() + text[1:]
    for word in ("PC", "PalmCursor", "Bangladesh"):
        text = re.sub(rf"\b{word.lower()}\b", word, text, flags=re.I)
    return text


def doc_page(title, intro, inner):
    """A page that is read, not looked at: terms, privacy, licence terms. Title and lead, then a contents list on the left and the text on the right."""
    heads = []

    def heading(m):
        raw = m.group(1)
        num = re.match(r"(\d+)\.\s+(.*)", raw, re.S)
        label = num.group(2) if num else raw
        if label.isupper():
            label = sentence_case(label)
        slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<.*?>|&[#a-z0-9]+;", "", label).lower()).strip("-")
        sid = f"s{num.group(1)}-{slug}" if num else slug
        heads.append((sid, label))
        mark = f'<span class="num">{num.group(1)}</span>' if num else ""
        return f'<h2 id="{sid}">{mark}<span>{label}</span></h2>'

    inner = re.sub(r"<h2>(.*?)</h2>", heading, inner, flags=re.S)
    inner = re.sub(r'<p class="item">(\d+(?:\.\d+)+) (.*?)</p>', r'<p class="item"><span class="n">\1</span><span>\2</span></p>', inner, flags=re.S)
    return f"""<section class="read-hero"><span class="glow g1"></span><div class="wrap"><h1>{title}</h1></div></section>
<section class="read-body"><div class="wrap">
  <article class="read"><p class="intro">{intro}</p>{inner}</article>
</div></section>"""


def palmcursor_download():
    __P0__ = f"""{t("PalmCursor is for Windows 10 and 11. Open this page on your Windows PC and download the installer there. The phone gets its own small app in step 3.", "PalmCursor Windows 10 ও 11-এর জন্য। পেজটি আপনার Windows PC-তে খুলে সেখানেই ইনস্টলার ডাউনলোড করুন। ফোনের ছোট অ্যাপটি আলাদা, ধাপ ৩-এ।")}"""
    __P1__ = f"""{t("Run the file and press Accept and install. PalmCursor opens by itself. The free trial lasts one day on each PC. Screen view, clipboard and power are locked during the trial.", "ফাইলটি চালান আর Accept and install চাপুন। PalmCursor নিজেই খুলবে। প্রতিটি PC-তে ফ্রি ট্রায়াল এক দিনের। ট্রায়ালে স্ক্রিন, ক্লিপবোর্ড ও পাওয়ার বন্ধ থাকে।")}"""
    __P2__ = f"""{t("Windows may say “Windows protected your PC”. It says this about programs from small publishers, and we have not bought a paid certificate yet. Choose More info, then Run anyway. The <a href=\"palmcursor-quick-start.html#install\">Quick Start guide</a> shows it with a picture. Only use the installer from this page or from us.", "Windows “protected your PC” দেখাতে পারে। ছোট প্রকাশকের প্রোগ্রামে Windows এমন বলে, আর আমরা এখনো পেইড সার্টিফিকেট কিনিনি। More info → Run anyway চাপুন। <a href=\"palmcursor-quick-start.html#install\">Quick Start গাইডে</a> ছবিসহ দেখানো আছে। ইনস্টলার শুধু এই পেজ বা আমাদের থেকে নিন।")}"""
    __P3__ = f"""{t('By installing PalmCursor you accept its <a href="palmcursor-terms.html">licence terms</a>.', 'PalmCursor ইনস্টল করলে এর <a href="palmcursor-terms.html">লাইসেন্স শর্তাবলি</a> মানতে হবে।')}"""
    __PA__ = f"""{t("PalmCursor shows a code on the PC. Scan it with your phone’s camera and install the app. Open the app, tap your PC, and press Allow on the PC. The phone and the PC must be on the same Wi-Fi.", "PC-তে PalmCursor একটি কোড দেখায়। ফোনের ক্যামেরা দিয়ে স্ক্যান করে অ্যাপটি ইনস্টল করুন। অ্যাপ খুলে আপনার PC-তে চাপ দিন, তারপর PC-তে Allow চাপুন। ফোন আর PC একই Wi-Fi-তে থাকতে হবে।")}"""
    __P4__ = f"""{t("Copy the Device ID from PalmCursor’s Licence page, open the order page, fill in the form and pay by bKash or Nagad (Send Money). You get an order code. After we check your payment, your key appears on your order page.", "PalmCursor-এর Licence পেজ থেকে Device ID কপি করুন, অর্ডার পেজে ফর্ম পূরণ করে bKash বা Nagad-এ (Send Money) পেমেন্ট করুন। একটি অর্ডার কোড পাবেন। পেমেন্ট যাচাই হলে আপনার কী অর্ডার পেজে দেখা যাবে।")}"""
    __P5__ = f"""{t("Copy the whole key, paste it into PalmCursor’s Licence page and press Activate. Save your licence number: you need it to renew or to move to a new PC.", "পুরো কী কপি করে PalmCursor-এর Licence পেজে বসিয়ে Activate চাপুন। লাইসেন্স নম্বর লিখে রাখুন: রিনিউ বা নতুন PC-র সময় লাগবে।")}"""
    __P6__ = f"""{t("Use the same order page. Choose Renewal to add time, or New PC to move your licence (free, same end date). Enter your licence number and Device ID.", "একই অর্ডার পেজ ব্যবহার করুন। সময় বাড়াতে Renewal, PC বদলালে New PC (টাকা লাগে না, মেয়াদ একই)। লাইসেন্স নম্বর ও Device ID দিন।")}"""
    __P7__ = f"""{t("Message us in Bangla or English.", "বাংলা বা ইংরেজিতে মেসেজ করুন।")}"""
    body = f"""
<section class="hero hero-product dl-hero">
  <span class="glow g1"></span><span class="glow g2"></span>
  <div class="wrap split">
    <div class="copy">
      {crumbs((t("Home", "হোম"), "index.html"), (t("Products", "প্রোডাক্ট"), "products.html"), ("PalmCursor", "palmcursor.html"), (t("Download", "ডাউনলোড"), None))}
      <p class="product-badge"><img src="assets/palmcursor/mark.svg" alt="" width="40" height="40"><span><b>PalmCursor</b>{t("For Windows 10 and 11", "Windows 10 ও 11-এর জন্য")}</span></p>
      <h1>{t("Download PalmCursor", "PalmCursor ডাউনলোড")}</h1>
      <p class="lead">{t("Download it, try it free for a day, and order a licence when you are happy.", "ডাউনলোড করে এক দিন ফ্রি চালান, পছন্দ হলে লাইসেন্স অর্ডার করুন।")}</p>
      <ul class="dl-needs">
        <li>{icon("screen")}{t("Windows 10 and 11", "Windows 10 ও 11")}</li>
        <li>{icon("phone")}{t("Android 8 or newer", "Android 8 বা নতুন")}</li>
        <li>{icon("wifi")}{t("Same Wi-Fi", "একই Wi-Fi")}</li>
        <li>{icon("gift")}{t("Free for one day", "এক দিন ফ্রি")}</li>
      </ul>
    </div>
    <div class="stage" data-parallax="10">
      {window_shot("pc-home", "PalmCursor running on a Windows PC", lazy=False)}
      {phone_shot("phone-screen", "The PC screen shown on a phone", lazy=False)}
    </div>
  </div>
</section>

<section class="dl-get">
  <div class="wrap">
    <div class="dl-get-card reveal reveal-scale">
    <div class="actions">
      <a class="btn btn-main" href="{go("installer")}" data-need="installer" rel="noopener">{icon("download")}{t("Download the installer", "ইনস্টলার ডাউনলোড")}</a>
      <a class="btn btn-main" href="{MESSAGE}" data-without="installer" rel="noopener">{icon("chat")}{t("Ask us for the download link", "ডাউনলোড লিংক চান")}</a>
      <a class="btn btn-line" href="palmcursor-app.html">{icon("phone")}{t("Get the phone app", "ফোনের অ্যাপ নিন")}</a>
    </div>
    <p class="small" data-need="installer">{t("The download starts by itself. If it does not,", "ডাউনলোড নিজে থেকে শুরু হয়। না হলে")} <a href="{go("installer-page")}" rel="noopener">{t("open the download page", "ডাউনলোড পেজ খুলুন")}</a>.</p>
    </div>
  </div>
</section>

<section class="dl-body">
  <div class="wrap dl-grid">
    <ol class="dl-steps">
      <li class="dl-step reveal"><span class="dl-n">1</span><div class="dl-card">
        <h2>{t("Download", "ডাউনলোড")}</h2>
        <p>__DL__</p>
      </div></li>
      <li class="dl-step reveal"><span class="dl-n">2</span><div class="dl-card">
        <h2>{t("Install and try it for one day", "ইনস্টল করে এক দিন চালান")}</h2>
        <p>__INSTALL__</p>
        <div class="dl-note">{icon("shield")}<div><b>{t("If Windows shows a warning", "Windows সতর্কতা দেখালে")}</b><p>__WARN__</p></div></div>
        <p>__TERMS__</p>
      </div></li>
      <li class="dl-step reveal"><span class="dl-n">3</span><div class="dl-card">
        <h2>{t("Connect your phone", "ফোন যুক্ত করুন")}</h2>
        <p>__APP__</p>
        <div class="actions"><a class="btn btn-line" href="palmcursor-app.html">{icon("phone")}{t("Get the phone app", "ফোনের অ্যাপ নিন")}</a>
          <a class="btn btn-line" href="palmcursor-quick-start.html">{icon("book")}{t("Read the Quick Start guide", "দ্রুত গাইড পড়ুন")}</a></div>
      </div></li>
      <li class="dl-step reveal"><span class="dl-n">4</span><div class="dl-card">
        <h2>{t("Order a licence", "লাইসেন্স অর্ডার করুন")}</h2>
        <p>__ORDER__</p>
        <div class="actions"><a class="btn btn-main" href="{ORDER}" rel="noopener">{icon("tag")}{t("Order PalmCursor", "PalmCursor অর্ডার করুন")}</a></div>
      </div></li>
      <li class="dl-step reveal"><span class="dl-n">5</span><div class="dl-card">
        <h2>{t("Paste the key", "কী বসান")}</h2>
        <p>__KEY__</p>
      </div></li>
    </ol>
    <aside class="dl-side">
      <div class="dl-card reveal">{icon("key", "i dl-ico")}
        <h2>{t("Renew, or move to a new PC", "রিনিউ বা নতুন PC")}</h2>
        <p>__RENEW__</p>
      </div>
      <div class="dl-card reveal">{icon("chat", "i dl-ico")}
        <h2>{t("Need help?", "সাহায্য লাগবে?")}</h2>
        <p>__HELP__</p>
        <div class="actions">
          <a class="btn btn-line" href="{MESSAGE}" rel="noopener">{icon("chat")}{t("Message us on Facebook", "Facebook-এ মেসেজ করুন")}</a>
          {whatsapp_button()}
        </div>
      </div>
    </aside>
  </div>
</section>"""
    for key, text in (("__DL__", __P0__), ("__INSTALL__", __P1__), ("__WARN__", __P2__), ("__TERMS__", __P3__), ("__APP__", __PA__), ("__ORDER__", __P4__), ("__KEY__", __P5__), ("__RENEW__", __P6__), ("__HELP__", __P7__)):
        body = body.replace(key, text)
    return page("products/palmcursor-download.html", "Download PalmCursor free trial · Phoenix Softworks",
                "Download PalmCursor for Windows 10 and 11, try it free for a day, then order a licence online.", body, "products")


def old_address(target):
    """The page that used to be at another address: sends visitors on (keeping ?lang=bn and #places), and tells search engines not to keep it."""
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Moved · Phoenix Softworks</title><meta name="robots" content="noindex"><meta name="theme-color" content="#070919">
<link rel="canonical" href="{ADDRESS}{target}"><meta http-equiv="refresh" content="0; url={target}">
<script>location.replace({json.dumps(target)} + location.search + location.hash)</script>
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#070919;color:#f4f0ff;font:16px/1.6 system-ui,sans-serif;text-align:center}}a{{color:#c86bfa}}</style></head>
<body><p>This page has moved. <a href="{target}">Continue to the new page</a>.</p></body></html>
"""


# ---------------------------------------------------------------- PalmCursor's Quick Start, as a page of the site

def bi(en, bn):
    """English and Bangla side by side in the page; the visitor sees one (a switch on the page, or ?lang=bn)."""
    return f'<span class="qs-en">{en}</span><span class="qs-bn" lang="bn">{bn}</span>'


def qs_steps(items, start=1):
    return f'<ol class="qs-steps" style="--s:{start - 1}">' + "".join(f"<li>{bi(en, bn)}</li>" for en, bn in items) + "</ol>"


def callout(title, text, kind=""):
    return f'<aside class="callout {kind}"><h3>{bi(*title)}</h3><p>{bi(*text)}</p></aside>'


def figure(inner, caption):
    return f'<figure class="qs-fig">{inner}<figcaption>{bi(*caption)}</figcaption></figure>'


def qs_heading(n, title):
    return f'<h2><span class="qs-n" aria-hidden="true">{n}</span><span>{bi(*title)}</span></h2>'


WIN_ART = """<div class="qs-art" role="img" aria-label="The Windows warning &ldquo;Windows protected your PC&rdquo;. Press More info (1), then Run anyway (2).">
  <div class="qs-win" aria-hidden="true"><div class="bar">Windows protected your PC</div>
    <div class="bd"><p>Microsoft Defender SmartScreen prevented an unrecognized app from starting. Running this app might put your PC at risk.</p>
    <p><span class="lnk qs-hl">More info</span> <span class="qs-badge">1</span></p></div>
    <div class="btns"><span class="b">Don't run</span></div></div>
  <span class="qs-next" aria-hidden="true">__ARROW__</span>
  <div class="qs-win" aria-hidden="true"><div class="bar">Windows protected your PC</div>
    <div class="bd"><p>Microsoft Defender SmartScreen prevented an unrecognized app from starting. Running this app might put your PC at risk.</p>
    <p class="kv"><b>App:</b> PalmCursor-Setup.exe</p><p class="kv"><b>Publisher:</b> Unknown publisher</p></div>
    <div class="btns"><span class="b go qs-hl">Run anyway</span> <span class="qs-badge">2</span> <span class="b">Don't run</span></div></div>
</div>"""

TRIANGLE = '<svg width="26" height="23" viewBox="0 0 26 23" aria-hidden="true"><path d="M13 1.5 24.5 21.5H1.5Z" fill="#fff" stroke="#c5221f" stroke-width="2" stroke-linejoin="round"/><path d="M13 8v6.5" stroke="#c5221f" stroke-width="2.2" stroke-linecap="round"/><circle cx="13" cy="17.6" r="1.3" fill="#c5221f"/></svg>'
CHROME_ART = """<div class="qs-art" role="img" aria-label="Chrome on the phone says &ldquo;Your connection is not private&rdquo;. Tap Advanced (1), then Proceed to the address (2).">
  <div class="qs-ph" aria-hidden="true"><div class="addr">&#9888; 192.168.0.105:8765</div><div class="pg">__TRI__
    <div class="h">Your connection is not private</div><p>Attackers might be trying to steal your information from <b>192.168.0.105</b>&hellip;</p>
    <div class="err">NET::ERR_CERT_AUTHORITY_INVALID</div>
    <div><span class="b1">Back to safety</span> <span class="b2 qs-hl">Advanced</span> <span class="qs-badge">1</span></div></div></div>
  <span class="qs-next" aria-hidden="true">__ARROW__</span>
  <div class="qs-ph" aria-hidden="true"><div class="addr">&#9888; 192.168.0.105:8765</div><div class="pg">__TRI__
    <div class="h">Your connection is not private</div><p>This server could not prove that it is <b>192.168.0.105</b>; its security certificate is not trusted by your device&hellip;</p>
    <p><span class="prc qs-hl">Proceed to 192.168.0.105 (unsafe)</span> <span class="qs-badge">2</span></p></div></div>
</div>""".replace("__TRI__", TRIANGLE)


def app_shot(name, alt):
    """The app's own screen, in the language the visitor reads."""
    return (f'<div class="phone"><img class="qs-en" src="assets/palmcursor/{name}.png" alt="{alt}" width="780" height="1560" loading="lazy">'
            f'<img class="qs-bn" src="assets/palmcursor/{name}-bn.png" alt="{alt}" width="780" height="1560" loading="lazy"></div>')


def pc_box(name, alt):
    return (f'<div class="pc-box"><img class="qs-en" src="assets/palmcursor/{name}.png" alt="{alt}" width="405" height="304" loading="lazy">'
            f'<img class="qs-bn" src="assets/palmcursor/{name}-bn.png" alt="{alt}" width="405" height="304" loading="lazy"></div>')


CONNECT_SHOTS = f"""<div class="qs-three">
    {figure(app_shot("app-found", "The app shows the PC it found"), ("Phone: tap your PC", "ফোন: আপনার PC-তে চাপ দিন"))}
    {figure(app_shot("app-allow", "The app shows a number and says: press Allow on the PC"), ("Phone: a number appears", "ফোন: একটি নম্বর আসে"))}
    {figure(pc_box("pc-allow", "The PC asks: a phone wants to control this PC, with the same number and an Allow button"), ("PC: the same number? Press Allow", "PC: একই নম্বর? Allow চাপুন"))}
  </div>"""

APP_ART = """<div class="qs-art" role="img" aria-label="The phone's three questions. Press Settings (1), switch on Allow from this source (2), then press Install (3).">
  <div class="qs-ph dim" aria-hidden="true"><div class="pg"><div class="ask"><b>Chrome</b>
    <p>For your security, your phone currently isn&rsquo;t allowed to install unknown apps from this source. You can change this in Settings.</p>
    <div class="row"><span>Cancel</span> <span class="qs-hl">Settings</span> <span class="qs-badge">1</span></div></div></div></div>
  <span class="qs-next" aria-hidden="true">__ARROW__</span>
  <div class="qs-ph" aria-hidden="true"><div class="pg"><div class="h">Install unknown apps</div><p><b>Chrome</b></p>
    <div class="sw qs-hl"><span>Allow from this source</span><i></i></div><p class="nb"><span class="qs-badge">2</span></p>
    <p class="fine">Your phone and personal data are more vulnerable to attack by unknown apps&hellip;</p></div></div>
  <span class="qs-next" aria-hidden="true">__ARROW__</span>
  <div class="qs-ph dim" aria-hidden="true"><div class="pg"><div class="ask"><b><img src="assets/palmcursor/mark.svg" alt="" width="22" height="22">PalmCursor</b>
    <p>Do you want to install this app?</p>
    <div class="row"><span>Cancel</span> <span class="qs-hl">Install</span> <span class="qs-badge">3</span></div></div></div></div>
</div>"""


def quick_start():
    arrow = icon("arrow", "i")
    cap_art = ("A drawing: your screen may look a little different.", "ছবিটি একটি নমুনা: আপনার স্ক্রিন একটু আলাদা দেখাতে পারে।")
    needs = (("screen", bi("A Windows 10 or 11 PC", "Windows 10 বা 11 PC"), bi("Where you install PalmCursor.", "যেখানে PalmCursor ইনস্টল করবেন।")),
             ("phone", bi("An Android phone", "Android ফোন"), bi("Android 8 or newer. The app is very small.", "Android 8 বা নতুন। অ্যাপটি খুবই ছোট।")),
             ("wifi", bi("The same Wi-Fi", "একই Wi-Fi"), bi("Internet is needed only for the download.", "ইন্টারনেট শুধু ডাউনলোডের সময় লাগে।")))
    toc = (("install", "Install", "ইনস্টল"), ("connect", "Connect", "যুক্ত করা"), ("buy", "Trial and buying", "ট্রায়াল ও কেনা"),
           ("use", "Using it", "ব্যবহার"), ("help", "Problems", "সমস্যা"))
    faq = (
        (("The app does not find the PC", "অ্যাপ PC খুঁজে পায় না"),
         ("Is PalmCursor open on the PC, and does its Home page say <b>Running</b>? Are the phone and the PC on the same Wi-Fi, not mobile data or a guest network? Is a VPN on in the phone? There is <a href=\"palmcursor-app.html#help\">more help on the phone app page</a>.",
          "PC-তে PalmCursor খোলা আছে? Home পেজে <b>Running</b> লেখা আছে? ফোন আর PC একই Wi-Fi-তে, মোবাইল ডাটা বা গেস্ট Wi-Fi নয় তো? ফোনে VPN চালু নেই তো? <a href=\"palmcursor-app.html#help\">ফোনের অ্যাপের পেজে আরও সাহায্য</a> আছে।")),
        (("&ldquo;Update PalmCursor on the PC&rdquo;", "&ldquo;Update PalmCursor on the PC&rdquo; বলছে"),
         ("The app needs version 2 on the PC. Download the new installer and run it: it installs over the old one, and your licence and settings stay.",
          "অ্যাপের জন্য PC-তে ভার্সন ২ লাগে। নতুন ইনস্টলারটি নামিয়ে চালান: পুরনোটির উপরেই ইনস্টল হবে, লাইসেন্স ও সেটিং থেকে যাবে।")),
        (("The PC has no room for another phone", "PC-তে আর ফোনের জায়গা নেই"),
         ("PalmCursor allows two phones at first. On the PC, open <b>Phones</b> and remove an old one, or allow more in <b>Settings</b>.",
          "শুরুতে দুটি ফোন যুক্ত করা যায়। PC-তে <b>Phones</b> খুলে পুরনো একটি মুছে দিন, অথবা <b>Settings</b>-এ সংখ্যা বাড়ান।")),
        (("The phone's browser cannot open the page", "ফোনের ব্রাউজারে পেজ খোলে না"),
         ("The PC's address may have changed. Scan the code under <b>Phone browser</b> again. The app does not have this problem: it finds the PC at its new address.",
          "PC-র ঠিকানা বদলে যেতে পারে। <b>Phone browser</b>-এর নিচের কোডটি আবার স্ক্যান করুন। অ্যাপে এই ঝামেলা নেই: নতুন ঠিকানাতেও PC খুঁজে নেয়।")),
        (("&ldquo;Wrong PIN&rdquo; in the browser", "ব্রাউজারে PIN ভুল বলছে"),
         ("The PIN changes after each approval: read it again on the PC, or press <b>Allow</b> there and use no PIN. After five wrong tries, no new phone can use a PIN for 15 minutes.",
          "প্রতিবার অনুমোদনের পর PIN বদলায়: PC থেকে আবার দেখুন, অথবা PC-তে <b>Allow</b> চাপুন, PIN লাগবে না। ৫ বার ভুল হলে ১৫ মিনিট PIN দিয়ে নতুন ফোন যুক্ত হবে না।")),
        (("No screen, clipboard or power buttons", "স্ক্রিন, ক্লিপবোর্ড বা পাওয়ার বাটন নেই"),
         ("They are off during the trial. They start once a licence key is entered.", "ট্রায়ালে এগুলো বন্ধ থাকে। লাইসেন্স কী বসালে চালু হবে।")),
        (("The key is not accepted", "কী গ্রহণ হচ্ছে না"),
         ("Did you copy the whole key? A key works only on the PC whose Device ID you gave.", "পুরো কী কপি করেছেন তো? কী শুধু সেই PC-তে চলে যার Device ID দিয়ে অর্ডার করেছিলেন।")),
    )
    gestures = (
        (("Move one finger", "এক আঙুল সরান"), ("The pointer moves", "পয়েন্টার চলে")),
        (("Tap &middot; tap with two fingers", "ট্যাপ &middot; দুই আঙুলে ট্যাপ"), ("Left click &middot; right click", "বাম ক্লিক &middot; ডান ক্লিক")),
        (("Drag two fingers", "দুই আঙুলে টানুন"), ("Scroll up, down and sideways", "স্ক্রল (উপর-নিচ, পাশে)")),
        (("The &#9000; button", "&#9000; বাটন"), ("Type with your phone's keyboard, Bangla too. The text goes to the PC.", "ফোনের কীবোর্ডে লিখুন, বাংলাতেও। লেখা PC-তে যায়।")),
        (("The &#8984; button", "&#8984; বাটন"), ("Shortcuts, volume and media, F-keys, clipboard, lock, sleep, restart and shut down.", "শর্টকাট, ভলিউম ও মিডিয়া, F-কী, ক্লিপবোর্ড, লক, স্লিপ, রিস্টার্ট ও শাট ডাউন।")),
        (("The &#127918; button", "&#127918; বাটন"), ("The game pad. Turn the phone on its side, top to the left, and pick Arrows, WASD, Racing or Retro. <b>Edit</b> changes a button's name and key.", "গেমপ্যাড। ফোন কাত করে ধরুন (উপরের দিক বাঁয়ে), তারপর Arrows, WASD, Racing বা Retro বেছে নিন। <b>Edit</b> দিয়ে বাটনের নাম ও কী বদলান।")),
        (("The monitor button", "মনিটর বাটন"), ("See the PC's screen on the phone. Spread two fingers to zoom (needs a licence).", "PC-র স্ক্রিন ফোনে দেখুন। দুই আঙুল ফাঁক করে জুম করুন (লাইসেন্স লাগে)।")),
    )
    gesture_rows = "".join(f"<tr><th scope='row'>{bi(*a)}</th><td>{bi(*b)}</td></tr>" for a, b in gestures)
    faq_html = "".join(f'<details class="reveal"><summary>{bi(*q)}</summary><p>{bi(*a)}</p></details>' for q, a in faq)
    body = f"""
<section class="read-hero"><span class="glow g1"></span><div class="wrap">
  {crumbs((t("Home", "হোম"), "index.html"), (t("Products", "প্রোডাক্ট"), "products.html"), ("PalmCursor", "palmcursor.html"), ("Quick Start", None))}
  <h1>{bi("PalmCursor Quick Start", "PalmCursor দ্রুত শুরু")}</h1>
  <p class="lead">{bi("Install PalmCursor, connect your phone and start, in about three minutes.", "PalmCursor ইনস্টল করুন, ফোন যুক্ত করুন আর প্রায় তিন মিনিটেই শুরু করুন।")}</p>
</div></section>

<div class="qs-bar"><div class="wrap">
  <nav class="qs-toc" aria-label="On this page">{"".join(f'<a href="#{i}">{bi(a, b)}</a>' for i, a, b in toc)}</nav>
  <div class="seg" role="group" aria-label="Language"><button type="button" data-qs="en" aria-pressed="true">English</button><button type="button" data-qs="bn" aria-pressed="false" lang="bn">বাংলা</button></div>
</div></div>

<section class="qs-sec qs-first"><div class="wrap qs">
  <dl class="promise-list three">{"".join(f'<div class="reveal reveal-scale">{icon(i, "i big")}<dt>{a}</dt><dd>{b}</dd></div>' for i, a, b in needs)}</dl>
</div></section>

<section class="qs-sec" id="install"><div class="wrap qs">
  {qs_heading(1, ("Install on your PC", "PC-তে ইনস্টল করুন"))}
  <div class="qs-grid">
    <div>
      {qs_steps([("On the PC, open the <a href=\"palmcursor-download.html\">download page</a> and download PalmCursor. Double-click the <b>PalmCursor-Setup</b> file.", "PC-তে <a href=\"palmcursor-download.html\">ডাউনলোড পেজ</a> খুলে PalmCursor ডাউনলোড করুন। <b>PalmCursor-Setup</b> ফাইলটিতে ডাবল-ক্লিক করুন।"),
                 ("Windows may show a blue warning, &ldquo;Windows protected your PC&rdquo;. Do not worry. Press <b>More info</b>, then <b>Run anyway</b>. Press <b>Yes</b> if it asks for administrator permission.",
                  "Windows একটি নীল সতর্কতা দেখাতে পারে: <b>&ldquo;Windows protected your PC&rdquo;</b>। ঘাবড়াবেন না। প্রথমে <b>More info</b> চাপুন, তারপর <b>Run anyway</b>। অ্যাডমিন অনুমতি চাইলে <b>Yes</b> দিন।")])}
      {qs_steps([("Press <b>Accept and install</b>. (Installing means that you accept the Terms &amp; Conditions; <b>Read them</b> shows them.) PalmCursor opens by itself when it is ready.",
                  "<b>Accept and install</b> চাপুন। (ইনস্টল করা মানে আপনি Terms &amp; Conditions মেনে নিচ্ছেন; <b>Read them</b> চাপলে সেগুলো দেখা যায়।) শেষ হলে PalmCursor নিজেই খুলবে।")], 3)}
    </div>
    {figure(window_shot("qs-install", "The PalmCursor install window"), ("The install window", "ইনস্টল উইন্ডো"))}
  </div>
  {figure(WIN_ART.replace("__ARROW__", arrow), cap_art)}
  {callout(("Why does this warning appear?", "এই সতর্কতা কেন আসে?"),
           ("Windows shows this for any program from a new or small publisher. PalmCursor does not yet have a paid &ldquo;digital signature&rdquo; (it is expensive), so Windows does not know the publisher. Only get the program <b>from the link we sent you</b>, never from anywhere else. Your antivirus may warn too: message us if it does.",
            "Windows নতুন বা ছোট প্রকাশকের যেকোনো প্রোগ্রামেই এই সতর্কতা দেয়। PalmCursor-এ এখনো টাকা দিয়ে কেনা &ldquo;ডিজিটাল সিগনেচার&rdquo; নেই (এটি বেশ ব্যয়বহুল), তাই Windows প্রকাশকের নাম চেনে না। প্রোগ্রামটি <b>শুধু আমাদের পাঠানো লিংক থেকে</b> নিন, অন্য কোথাও থেকে নয়। আপনার অ্যান্টিভাইরাসও সতর্ক করতে পারে; সমস্যা হলে আমাদের মেসেজ করুন।"), "warn")}
</div></section>

<section class="qs-sec" id="connect"><div class="wrap qs">
  {qs_heading(2, ("Connect your phone", "ফোন যুক্ত করুন"))}
  <div class="qs-grid">
    <div>
      {qs_steps([("Put the phone and the PC on the <b>same Wi-Fi</b> (not mobile data, not a guest network). The PC may also use a cable to the same router.",
                  "ফোন ও PC <b>একই Wi-Fi</b>-তে রাখুন (মোবাইল ডাটা বা গেস্ট Wi-Fi নয়)। PC একই রাউটারে তার দিয়েও যুক্ত থাকতে পারে।"),
                 ("PalmCursor's <b>Home</b> page on the PC shows a square code. Scan it with your phone's camera, open the link and install the app. The <a href=\"palmcursor-app.html#install\">phone app page</a> shows the phone's questions with pictures.",
                  "PC-তে PalmCursor-এর <b>Home</b> পেজে একটি চৌকো কোড আছে। ফোনের ক্যামেরা দিয়ে স্ক্যান করুন, লিংকটি খুলে অ্যাপ ইনস্টল করুন। ফোন কী কী জিজ্ঞেস করে, তা <a href=\"palmcursor-app.html#install\">ফোনের অ্যাপের পেজে</a> ছবিসহ আছে।"),
                 ("Open the app. Your PC appears by itself: <b>tap its name</b>.", "অ্যাপটি খুলুন। আপনার PC নিজেই চলে আসবে: <b>নামটিতে চাপ দিন</b>।"),
                 ("The phone and the PC show the <b>same number</b>. Press <b>Allow</b> on the PC. The touchpad opens: move a finger and the PC pointer moves.",
                  "ফোনে আর PC-তে <b>একই নম্বর</b> দেখাবে। PC-তে <b>Allow</b> চাপুন। টাচপ্যাড খুলবে: আঙুল সরালেই PC-র পয়েন্টার চলবে।")])}
    </div>
    {figure(window_shot("qs-home", "PalmCursor's Home page with the code to scan"), ("The Home page on the PC, with the code", "PC-র Home পেজ, কোডসহ"))}
  </div>
  {CONNECT_SHOTS}
  {callout(("Only once", "একবারই"),
           ("The PC remembers this phone. Next time you open the app, the touchpad opens by itself, even when the PC has a new address. If the PC ever asks and you are not connecting a phone, press <b>Don't allow</b>. <b>Use PalmCursor only on a Wi-Fi you trust, never on public Wi-Fi.</b>",
            "PC এই ফোনটি মনে রাখে। এরপর অ্যাপ খুললেই টাচপ্যাড আসবে, PC-র ঠিকানা বদলালেও। আপনি ফোন যুক্ত করছেন না, অথচ PC জিজ্ঞেস করছে? <b>Don't allow</b> চাপুন। <b>শুধু নিজের বিশ্বস্ত Wi-Fi-তে ব্যবহার করুন, পাবলিক Wi-Fi-তে নয়।</b>"))}
  <h3 class="qs-sub" id="browser">{bi("Without the app: in the phone's browser", "অ্যাপ ছাড়া: ফোনের ব্রাউজারে")}</h3>
  <div class="qs-grid">
    <div>
      {qs_steps([("On the PC's <b>Home</b> page choose <b>Phone browser</b>. Scan the code, or type the address into Chrome's address bar, for example <code>https://192.168.0.105:8765</code>.",
                  "PC-র <b>Home</b> পেজে <b>Phone browser</b> বেছে নিন। কোডটি স্ক্যান করুন, অথবা Chrome-এর ঠিকানার ঘরে ঠিকানাটি লিখুন, যেমন <code>https://192.168.0.105:8765</code>।"),
                 ("The first time, Chrome warns &ldquo;Your connection is not private&rdquo;. Tap <b>Advanced</b>, then tap <b>Proceed to &hellip; (unsafe)</b> at the bottom. Go on only if the address is your own PC's.",
                  "প্রথমবার Chrome সতর্ক করবে: <b>&ldquo;Your connection is not private&rdquo;</b>। <b>Advanced</b> চাপুন, তারপর নিচে <b>Proceed to &hellip; (unsafe)</b> চাপুন। ঠিকানাটি আপনার নিজের PC-র হলে এগোন।"),
                 ("The page shows a number. Press <b>Allow</b> on the PC if it shows the same one. Or tap <b>Use the PIN instead</b> and type the PIN from the Home page (press the eye there to see it).",
                  "পেজে একটি নম্বর দেখাবে। PC-তে একই নম্বর দেখালে <b>Allow</b> চাপুন। অথবা <b>Use the PIN instead</b> চেপে Home পেজের PIN লিখুন (দেখতে চোখের চিহ্ন চাপুন)।"),
                 ("Optional: in Chrome choose <b>&#8942; &rarr; Add to Home screen</b> for an icon. Tap <b>&#9974;</b> at the top for full screen.",
                  "ইচ্ছা হলে Chrome-এ <b>&#8942; &rarr; Add to Home screen</b> দিন: হোম স্ক্রিনে PalmCursor আইকন হবে। উপরের <b>&#9974;</b> চাপলে ফুল স্ক্রিন।")])}
    </div>
    {figure(window_shot("qs-browser", "PalmCursor's Home page showing the address, the PIN and a code to scan"), ("Home, Phone browser: the code, the address and the PIN (made-up numbers)", "Home, Phone browser: কোড, ঠিকানা ও PIN (নমুনা সংখ্যা)"))}
  </div>
  {figure(CHROME_ART.replace("__ARROW__", arrow), ("A drawing: your phone may look a little different.", "ছবিটি একটি নমুনা: আপনার ফোনে একটু আলাদা দেখাতে পারে।"))}
  {callout(("Why does Chrome warn?", "Chrome কেন সতর্ক করে?"),
           ("Your own PC makes the &ldquo;lock&rdquo; (certificate) for the phone connection. Chrome has not seen it before, so it warns. The connection is still encrypted and stays inside your home Wi-Fi, not on the internet. If the warning comes again, do the same: <b>Advanced &rarr; Proceed</b>. The app checks your PC's certificate by itself and never shows this warning.",
            "আপনার PC নিজেই ফোনের সংযোগের &ldquo;তালা&rdquo; (সার্টিফিকেট) বানায়। Chrome সেটি আগে দেখেনি, তাই সতর্ক করে। সংযোগ তবুও এনক্রিপ্টেড এবং শুধু আপনার বাড়ির Wi-Fi-র ভেতরে থাকে, ইন্টারনেটে যায় না। সতর্কতা আবার এলে একইভাবে <b>Advanced &rarr; Proceed</b> চাপুন। অ্যাপটি আপনার PC-র সার্টিফিকেট নিজেই মিলিয়ে নেয়, তাই এই সতর্কতা দেখায় না।"), "warn")}
</div></section>

<section class="qs-sec" id="buy"><div class="wrap qs">
  {qs_heading(3, ("Free trial, then buying", "ফ্রি ট্রায়াল, তারপর কেনা"))}
  {callout(("Every PC gets a free 1-day trial", "প্রতিটি PC-তে ১ দিন ফ্রি ট্রায়াল"),
           ("The touchpad, keyboard and media keys work for 24 hours. Screen view, clipboard and power buttons need a licence.",
            "২৪ ঘণ্টা টাচপ্যাড, কীবোর্ড ও মিডিয়া কী চলে। PC-র স্ক্রিন দেখা, ক্লিপবোর্ড ও পাওয়ার বাটন লাইসেন্স ছাড়া বন্ধ থাকে।"))}
  <div class="qs-grid">
    <div>
      {qs_steps([("Open PalmCursor's <b>Licence</b> page on the PC and copy the <b>Device ID</b>. It is your PC's own code: the licence works only on this PC.",
                  "PC-তে PalmCursor-এর <b>Licence</b> পেজ খুলে <b>Device ID</b> কপি করুন। (এটি আপনার PC-র নিজস্ব কোড; লাইসেন্স শুধু এই PC-তেই চলবে।)"),
                 (f'Press <b>Order online</b> on the Licence page, or open the <a href="{ORDER}" rel="noopener">order page</a>. Choose <b>New licence</b>. Enter your name, mobile number (10 digits after +880), Gmail, Device ID and plan (1 year or 1 month).',
                  f'Licence পেজের <b>Order online</b> চাপুন, অথবা <a href="{ORDER}" rel="noopener">অর্ডার পেজ</a> খুলুন। <b>New licence</b> বেছে নিন। নাম, মোবাইল নম্বর (+880-র পর ১০ সংখ্যা), Gmail, Device ID আর প্ল্যান (১ বছর বা ১ মাস) দিন।'),
                 ("Pay by <b>Send Money</b> (not Payment or Cash Out) to the bKash or Nagad number shown on the page, then type the <b>Transaction ID</b>.",
                  "পেজে দেখানো bKash বা Nagad নম্বরে <b>Send Money</b> করুন (Payment বা Cash Out নয়)। তারপর পেজে <b>Transaction ID</b> লিখুন।"),
                 ("You get an <b>order code</b>: keep it. We check the money in our own bKash or Nagad account and then approve. Open the page again with your order code to see your key.",
                  "একটি <b>অর্ডার কোড</b> পাবেন: সেটি রেখে দিন। আমরা আমাদের bKash বা Nagad-এ টাকা দেখে যাচাই করে কী দেব। অর্ডার কোড দিয়ে পেজটি আবার খুলে কী দেখে নিন।"),
                 ("Copy the whole <b>key</b>, paste it into <b>Enter your licence key</b> on the Licence page and press <b>Activate</b>. Then open PalmCursor on the phone.",
                  "পুরো <b>কী</b> কপি করে PalmCursor-এর <b>Licence</b> পেজে <b>Enter your licence key</b> ঘরে বসান, <b>Activate</b> চাপুন। তারপর ফোনে PalmCursor খুলুন।")])}
    </div>
    {figure('<div class="phone"><img src="assets/palmcursor/qs-order.png" alt="The order form on a phone" width="360" height="740" loading="lazy"></div>', ("The order form on a phone", "ফোনে অর্ডার ফর্ম"))}
  </div>
  {callout(("Save your licence number", "লাইসেন্স নম্বর লিখে রাখুন"),
           ("The page that shows your key also shows a <b>licence number</b> like <code>PC-3F9A2B</code>. Write it down or take a screenshot: you need it to renew or to move to a new PC.",
            "কী-র পেজে একটি <b>লাইসেন্স নম্বর</b> থাকে (যেমন <code>PC-3F9A2B</code>)। লিখে রাখুন বা স্ক্রিনশট নিন। রিনিউ বা নতুন PC-র সময় এটি লাগবে।"), "warn")}
  {callout(("Renewing, or a new PC", "রিনিউ ও নতুন PC"),
           ("On the same order page choose <b>Renewal</b> or <b>New PC</b> and enter your licence number and Device ID. Renewing early loses no time. A new PC costs nothing and keeps the same end date.",
            "একই অর্ডার পেজে <b>Renewal</b> (সময় বাড়ানো) বা <b>New PC</b> (PC বদলালে) বেছে নিন; লাইসেন্স নম্বর ও Device ID দিন। শেষ হওয়ার আগে রিনিউ করলে কোনো সময় নষ্ট হয় না। PC বদলালে টাকা লাগে না, শেষের তারিখ একই থাকে।"))}
</div></section>

<section class="qs-sec" id="use"><div class="wrap qs">
  {qs_heading(4, ("Using it on your phone", "ফোনে ব্যবহার"))}
  <table class="qs-table"><tbody>{gesture_rows}</tbody></table>
  {callout(("Safety", "নিরাপত্তা"),
           ("A phone you allow can do everything you can at the PC, even on the lock screen. Allow only your own phone, keep it locked, and remove a lost phone on the PC's <b>Phones</b> page.",
            "অনুমোদিত ফোন PC-তে আপনার মতোই সব করতে পারে, লক স্ক্রিনেও। তাই শুধু নিজের ফোন অনুমোদন করুন, ফোন লক রাখুন, আর ফোন হারালে PC-র <b>Phones</b> পেজ থেকে সেটি মুছে দিন।"), "warn")}
</div></section>

<section class="qs-sec" id="help"><div class="wrap qs">
  {qs_heading(5, ("If something does not work", "সমস্যা হলে"))}
  <div class="faq two">{faq_html}</div>
  {callout(("Still stuck?", "এখনো আটকে আছেন?"),
           ("Message us on Facebook. If something goes wrong, copy the text on PalmCursor's <b>Activity</b> page and send it to us: we will understand faster.",
            "আমাদের Facebook পেজে মেসেজ করুন। PC-র PalmCursor-এর <b>Activity</b> পেজের লেখা কপি করে পাঠালে আমরা দ্রুত বুঝতে পারব।"))}
</div></section>
{cta(t("Ready to start?", "শুরু করতে প্রস্তুত?"), t("Download PalmCursor, try it free for a day, and order when you are happy.", "PalmCursor ডাউনলোড করে এক দিন ফ্রি চালান, পছন্দ হলে অর্ডার করুন।"))}
"""
    return page("products/palmcursor-quick-start.html", "PalmCursor Quick Start · Phoenix Softworks",
                "Step by step, with pictures: install PalmCursor, connect your Android phone with the app, try it free, order a licence and fix common problems. In English and Bangla.",
                body, "products")


def palmcursor_app():
    """The phone app: get it, install it, connect it. The code on the PC's Home page leads here (the Worker's /go/app)."""
    file, number, size = phone_app()
    arrow = icon("arrow", "i")
    toc = (("install", "Install", "ইনস্টল"), ("connect", "Connect", "যুক্ত করা"), ("help", "PC not found", "PC না পেলে"), ("other", "Without the app", "অ্যাপ ছাড়া"))

    def answers(items):
        return '<div class="faq two">' + "".join(f'<details class="reveal"><summary>{bi(*q)}</summary><p>{bi(*a)}</p></details>' for q, a in items) + "</div>"

    phones = answers((
        (("The phone does not offer Settings", "ফোনে Settings বাটন আসে না"),
         ("Open the phone's own Settings, search for <b>unknown apps</b> (on Realme: <b>installation sources</b>), choose Chrome and allow it. Then open the file from Chrome's <b>Downloads</b> list.",
          "ফোনের Settings খুলে <b>unknown apps</b> (Realme-এ <b>installation sources</b>) লিখে সার্চ করুন, Chrome বেছে অনুমতি দিন। তারপর Chrome-এর <b>Downloads</b> থেকে ফাইলটি খুলুন।")),
        (("A Samsung phone blocks the app", "Samsung ফোন অ্যাপটি আটকে দেয়"),
         ("Samsung's <b>Auto Blocker</b> stops apps from outside the app stores. Open <b>Settings &rarr; Security and privacy &rarr; Auto Blocker</b> and switch it off, install PalmCursor, then switch it on again.",
          "Samsung-এর <b>Auto Blocker</b> অ্যাপ স্টোরের বাইরের অ্যাপ আটকায়। <b>Settings &rarr; Security and privacy &rarr; Auto Blocker</b> খুলে বন্ধ করুন, PalmCursor ইনস্টল করুন, তারপর আবার চালু করে দিন।")),
        (("Play Protect or the phone wants to scan it", "Play Protect বা ফোন স্ক্যান করতে চায়"),
         ("Let it: tap <b>Scan app</b>. When it has finished, tap <b>Install</b>. Some phones add one more question of their own; choose to go on.",
          "স্ক্যান করতে দিন: <b>Scan app</b> চাপুন। শেষ হলে <b>Install</b> চাপুন। কিছু ফোন নিজের আরও একটি প্রশ্ন করে; এগিয়ে যাওয়ার বাটনটি চাপুন।")),
        (("How do I update the app?", "অ্যাপ আপডেট করব কীভাবে?"),
         ("Download it here again and install it over the old one. Your PC stays in its list.", "এখান থেকে আবার নামিয়ে পুরনোটির উপরেই ইনস্টল করুন। তালিকায় আপনার PC থেকে যাবে।")),
    ))
    missing = answers((
        (("Is PalmCursor open on the PC?", "PC-তে PalmCursor খোলা আছে?"),
         ("Its <b>Home</b> page must say <b>Running</b>. If it says Stopped, press <b>Start server</b>.", "এর <b>Home</b> পেজে <b>Running</b> লেখা থাকতে হবে। Stopped লেখা থাকলে <b>Start server</b> চাপুন।")),
        (("Are both on the same Wi-Fi?", "দুটোই একই Wi-Fi-তে?"),
         ("Not mobile data, and not a guest Wi-Fi. The PC may also use a cable to the same router. No router? Switch on the phone's hotspot and connect the PC to it.",
          "মোবাইল ডাটা নয়, গেস্ট Wi-Fi-ও নয়। PC একই রাউটারে তার দিয়েও যুক্ত থাকতে পারে। রাউটার নেই? ফোনের হটস্পট চালু করে PC-কে সেটিতে যুক্ত করুন।")),
        (("Is a VPN on in the phone?", "ফোনে VPN চালু আছে?"),
         ("It can hide the PC. Switch it off while you use PalmCursor.", "VPN থাকলে ফোন PC-কে নাও পেতে পারে। PalmCursor চালানোর সময় VPN বন্ধ রাখুন।")),
        (("Does the PC have version 2?", "PC-তে ভার্সন ২ আছে?"),
         ("The version is at the bottom left of its window. The app needs version 2. Run the <a href=\"palmcursor-download.html\">new installer</a>: it installs over the old one, and your licence stays.",
          "ভার্সন লেখা থাকে উইন্ডোর নিচে বাঁ দিকে। অ্যাপের জন্য ভার্সন ২ লাগে। <a href=\"palmcursor-download.html\">নতুন ইনস্টলার</a> চালান: পুরনোটির উপরেই ইনস্টল হবে, লাইসেন্স থেকে যাবে।")),
        (("Does an antivirus have its own firewall?", "অ্যান্টিভাইরাসের নিজের firewall আছে?"),
         ("PalmCursor opens the Windows firewall by itself, but not the one of another security program. Allow PalmCursor there.",
          "PalmCursor Windows-এর firewall নিজেই ঠিক করে নেয়, অন্য সিকিউরিটি প্রোগ্রামেরটা নয়। সেখানে PalmCursor-কে অনুমতি দিন।")),
        (("Does the router keep devices apart?", "রাউটার কি ডিভাইসগুলোকে আলাদা রাখে?"),
         ("Some routers do. The setting is called <b>AP isolation</b> or <b>client isolation</b>: switch it off, or ask your internet provider to.",
          "কিছু রাউটার রাখে। সেটিংটির নাম <b>AP isolation</b> বা <b>client isolation</b>: বন্ধ করুন, অথবা ইন্টারনেট সংযোগদাতাকে বলুন।")),
        (("Still nothing? Type the address", "তবুও না পেলে ঠিকানা লিখুন"),
         ("In the app tap <b>Type the address</b>. The PC shows it on <b>Home</b> under <b>Phone browser</b>, for example 192.168.0.105.",
          "অ্যাপে <b>ঠিকানা লিখুন</b> চাপুন। PC-র <b>Home</b> পেজে <b>Phone browser</b>-এর নিচে ঠিকানাটি আছে, যেমন 192.168.0.105।")),
    ))
    body = f"""
<section class="read-hero app-hero"><span class="glow g1"></span><div class="wrap">
  {crumbs((t("Home", "হোম"), "index.html"), (t("Products", "প্রোডাক্ট"), "products.html"), ("PalmCursor", "palmcursor.html"), (t("Phone app", "ফোনের অ্যাপ"), None))}
  <div class="app-get">
    <div>
      <h1>{bi("PalmCursor for your Android phone", "আপনার Android ফোনের জন্য PalmCursor")}</h1>
      <p class="lead">{bi("The app finds your PC by itself. No address to type, no PIN.", "অ্যাপটি নিজেই আপনার PC খুঁজে নেয়। ঠিকানা বা PIN লিখতে হয় না।")}</p>
      <div class="actions not-inside"><a class="btn btn-main" href="{file}" download>{icon("download")}{bi("Download the app", "অ্যাপ ডাউনলোড করুন")}</a></div>
      <div class="inside"><p>{bi("This page is open inside Messenger, Facebook or Instagram, and downloads do not work there. Open it in your phone's browser first.", "পেজটি Messenger, Facebook বা Instagram-এর ভেতরে খুলেছে, সেখানে ডাউনলোড কাজ করে না। আগে পেজটি ফোনের ব্রাউজারে খুলুন।")}</p>
        <div class="actions"><a class="btn btn-main" href="palmcursor-app.html" data-outside>{icon("arrow")}{bi("Open in the browser", "ব্রাউজারে খুলুন")}</a></div>
        <p class="small">{bi("Nothing happens? Tap the three dots at the top and choose to open it in Chrome or in your browser.", "কিছু হচ্ছে না? উপরের তিন ডট চেপে Chrome বা ব্রাউজারে খোলার অপশনটি নিন।")}</p></div>
      <p class="small">{bi(f"Version {number}, only {size}. For Android 8 and newer.", f"ভার্সন {number}, মাত্র {size}। Android 8 বা নতুন ফোনের জন্য।")}</p>
    </div>
    <figure class="app-qr"><img src="assets/palmcursor/qr-app.svg" alt="A code that opens this page on your phone" width="180" height="180">
      <figcaption>{bi("Reading this on a PC? Scan the code with your phone's camera.", "PC-তে পড়ছেন? ফোনের ক্যামেরা দিয়ে কোডটি স্ক্যান করুন।")}</figcaption></figure>
  </div>
</div></section>

<div class="qs-bar"><div class="wrap">
  <nav class="qs-toc" aria-label="On this page">{"".join(f'<a href="#{i}">{bi(a, b)}</a>' for i, a, b in toc)}</nav>
  <div class="seg" role="group" aria-label="Language"><button type="button" data-qs="en" aria-pressed="true">English</button><button type="button" data-qs="bn" aria-pressed="false" lang="bn">বাংলা</button></div>
</div></div>

<section class="qs-sec" id="install"><div class="wrap qs">
  {qs_heading(1, ("Install the app", "অ্যাপ ইনস্টল করুন"))}
  {qs_steps([("Tap <b>Download the app</b> above. Chrome may say that the file might be harmful: it can say this about any app file. Tap <b>Download anyway</b>, then <b>Open</b>.",
              "উপরের <b>অ্যাপ ডাউনলোড করুন</b> চাপুন। Chrome বলতে পারে ফাইলটি ক্ষতিকর হতে পারে (File might be harmful): যেকোনো অ্যাপ ফাইলেই এমন বলতে পারে। <b>Download anyway</b>, তারপর <b>Open</b> চাপুন।"),
             ("The phone says that it may not install apps from Chrome yet. Tap <b>Settings</b> and switch on <b>Allow from this source</b>. If nothing more appears, go back one step.",
              "ফোন বলবে, Chrome থেকে অ্যাপ ইনস্টলের অনুমতি এখনো নেই। <b>Settings</b> চাপুন, <b>Allow from this source</b> অন করুন। আর কিছু না এলে এক ধাপ পেছনে যান।"),
             ("Tap <b>Install</b>, then <b>Open</b>.", "<b>Install</b> চাপুন, তারপর <b>Open</b>।")])}
  {figure(APP_ART.replace("__ARROW__", arrow), ("A drawing: your phone may look a little different.", "ছবিটি একটি নমুনা: আপনার ফোনে একটু আলাদা দেখাতে পারে।"))}
  {callout(("Why does the phone ask this?", "ফোন কেন এটা জিজ্ঞেস করে?"),
           ("Android asks it once for every app that does not come from Google Play, and PalmCursor is not there yet. The app asks for no access to your photos, contacts, location or messages, and it sends nothing to us. Install it only from this page.",
            "Google Play-র বাইরের যেকোনো অ্যাপেই Android একবার এটা জিজ্ঞেস করে, আর PalmCursor এখনো সেখানে নেই। অ্যাপটি আপনার ছবি, কন্টাক্ট, লোকেশন বা মেসেজ দেখার অনুমতি চায় না, আর আমাদের কাছে কিছুই পাঠায় না। শুধু এই পেজ থেকেই ইনস্টল করুন।"))}
  {phones}
</div></section>

<section class="qs-sec" id="connect"><div class="wrap qs">
  {qs_heading(2, ("Connect it to your PC", "PC-র সাথে যুক্ত করুন"))}
  {qs_steps([("The PC needs PalmCursor for Windows. Not there yet? Open the <a href=\"palmcursor-download.html\">download page</a> on the PC. The phone and the PC must be on the <b>same Wi-Fi</b>.",
              "PC-তে Windows-এর PalmCursor থাকতে হবে। না থাকলে PC-তে <a href=\"palmcursor-download.html\">ডাউনলোড পেজ</a> খুলুন। ফোন আর PC <b>একই Wi-Fi</b>-তে থাকতে হবে।"),
             ("Open the app. Your PC appears by itself: <b>tap its name</b>.", "অ্যাপটি খুলুন। আপনার PC নিজেই চলে আসবে: <b>নামটিতে চাপ দিন</b>।"),
             ("The phone and the PC show the <b>same number</b>. Press <b>Allow</b> on the PC. That is all, and only once: next time the touchpad opens by itself.",
              "ফোনে আর PC-তে <b>একই নম্বর</b> দেখাবে। PC-তে <b>Allow</b> চাপুন। ব্যস, একবারই: এরপর অ্যাপ খুললেই টাচপ্যাড আসবে।")])}
  {CONNECT_SHOTS}
</div></section>

<section class="qs-sec" id="help"><div class="wrap qs">
  {qs_heading(3, ("If the app does not find the PC", "অ্যাপ PC খুঁজে না পেলে"))}
  {missing}
</div></section>

<section class="qs-sec" id="other"><div class="wrap qs">
  {qs_heading(4, ("Without the app", "অ্যাপ ছাড়া"))}
  {callout(("In the phone's browser", "ফোনের ব্রাউজারে"),
           ("PalmCursor also works in Chrome on the phone, with nothing to install. The <a href=\"palmcursor-quick-start.html#browser\">Quick Start guide</a> shows how.",
            "ফোনের Chrome-এও PalmCursor চলে, কিছু ইনস্টল করতে হয় না। <a href=\"palmcursor-quick-start.html#browser\">দ্রুত গাইডে</a> দেখানো আছে।"))}
  {callout(("iPhone and iPad", "iPhone ও iPad"),
           ("They do not work with PalmCursor: they refuse the kind of connection it uses.", "এগুলোতে PalmCursor চলে না: যে ধরনের সংযোগ লাগে, iPhone ও iPad তা নিতে দেয় না।"))}
</div></section>
"""
    return page("products/palmcursor-app.html", "PalmCursor app for Android · Phoenix Softworks",
                "Get the PalmCursor app for your Android phone. It finds your Windows PC on your Wi-Fi by itself: no address to type and no PIN. In English and Bangla.",
                body, "products")


def terms():
    updated = "16 December 2026"
    body = doc_page("Terms of Use and Sale", f"Last updated: {updated}. These terms cover this website and how Phoenix Softworks sells its software. Each product also has its own licence terms, which apply to using that product.", f"""
<h2>1. Who we are</h2>
<p>Phoenix Softworks (&ldquo;we&rdquo;, &ldquo;us&rdquo;) makes and sells software from Bangladesh. You can reach us by Facebook Messenger or WhatsApp; see the contact details at the end of this page.</p>
<h2>2. These terms and the product terms</h2>
<p>These terms apply to your use of this website and to your orders. Every product comes with its own licence terms, shown before you install it and on its page (for PalmCursor: <a href="palmcursor-terms.html">PalmCursor licence terms</a>). Those terms decide how you may use that product. If they differ from these terms about using that product, the product&rsquo;s licence terms apply.</p>
<h2>3. This website</h2>
<p>This website gives information about us and our products. We try to keep it correct and up to date, but prices, features and offers can change, and a page may be out of date for a short time. The price on the order page when you place your order is the price that applies to it.</p>
<h2>4. Orders and payment</h2>
<p>You order on our order page, or by message. You pay by bKash or Nagad (Send Money) to the number shown on the order page, and give us the Transaction ID. An order is accepted when we have checked the payment. We may decline or cancel an order, for example if we cannot find the payment, the amount does not match the price, the details are wrong, or the order would be unlawful. We tell you why, and if you had already paid, we return your payment.</p>
<h2>5. Licence keys and delivery</h2>
<p>After we have checked your payment, your licence key appears on your order page, and we can send it to you again if you ask. A key works for the PC whose Device ID you gave us, for the period you bought. Keep your order code and your licence number: you need them to see your key again, to renew, or to move your licence to a new PC.</p>
<h2>6. Free trials</h2>
<p>Where a product has a free trial, its page says how long it lasts and what is limited. Please use it to check that the product works for you before you pay.</p>
<h2>7. Refunds</h2>
<p>After a licence key has been delivered, payments are not refunded, unless the product&rsquo;s licence terms say otherwise (for example, if the key cannot be made to work on the PC it was made for and we cannot put this right within a reasonable time), or the law requires a refund.</p>
<h2>8. Support</h2>
<p>We give support by message, in Bangla or English, as far as reasonably possible. We do not promise a response time.</p>
<h2>9. Age</h2>
<p>You must be at least 15 years old, or have the permission of a parent or guardian, to order from us.</p>
<h2>10. Your information</h2>
<p>What we collect when you order, and what we do with it, is described on our <a href="privacy.html">Privacy</a> page.</p>
<h2>11. Responsibility</h2>
<p>Each product&rsquo;s licence terms set out any warranty and the limits of our responsibility for that product. This website is provided &ldquo;as is&rdquo;, to the fullest extent the law allows. Nothing in these terms limits rights that the law gives you and does not allow to be limited.</p>
<h2>12. Changes</h2>
<p>We may change these terms. The date at the top shows the latest version. A change does not reduce rights you already paid for during your current licence period.</p>
<h2>13. Law and disputes</h2>
<p>These terms are governed by the laws of the People&rsquo;s Republic of Bangladesh. Please contact us first, so that a problem can be settled in a friendly way.</p>
<h2>14. Contact</h2>
<p><a href="{MESSAGE}" rel="noopener">Send us a message</a> on Facebook, or find us on our <a href="{PAGE}" rel="noopener">Facebook page</a>.</p>""")
    body = with_crumbs(body, ((t("Home", "হোম"), "index.html"), (t("Terms of Use and Sale", "ব্যবহার ও বিক্রয়ের শর্ত"), "terms.html")))
    return page("terms.html", "Terms of Use and Sale · Phoenix Softworks", "How Phoenix Softworks sells its software: orders, payment, licence keys, trials, refunds and support.", body)


def palmcursor_terms():
    out = []
    for line in TERMS_SOURCE.read_text(encoding="utf-8").split("\n")[3:]:
        text = html.escape(line.strip())
        if not text:
            continue
        if re.match(r"\d+\. [A-Z]", text):
            out.append(f"<h2>{text}</h2>")
        elif re.match(r"\d+\.\d+ ", text):
            out.append(f'<p class="item">{text}</p>')
        elif not out or out[-1].startswith("<h2"):
            out.append(f"<p>{text}</p>")
        else:  # a line that carries on the paragraph above
            out[-1] = out[-1][:-4] + " " + text + "</p>"
    version = TERMS_SOURCE.read_text(encoding="utf-8").split("\n")[1]
    body = doc_page("PalmCursor: Licence Terms",
                    f"{html.escape(version)}. These are the terms you accept when you install PalmCursor. They decide how you may use PalmCursor. Our <a href=\"terms.html\">general terms</a> explain how we sell.",
                    f'<div class="terms">{"".join(out)}</div>')
    body = with_crumbs(body, ((t("Home", "হোম"), "index.html"), (t("Products", "প্রোডাক্ট"), "products.html"), ("PalmCursor", "palmcursor.html"), (t("Licence terms", "লাইসেন্স শর্তাবলি"), None)))
    return page("products/palmcursor-terms.html", "PalmCursor Licence Terms · Phoenix Softworks", "The terms and licence agreement you accept when you install PalmCursor.", body, "products")


def privacy():
    choice = " If you choose Bangla or English, your browser remembers that choice on your own device." if BANGLA else ""
    body = doc_page("Privacy", "Last updated: 25 December 2026.", f"""
<h2>This website</h2>
<p>This site has no accounts, forms, advertising, analytics or cookies of its own.{choice}</p>
<p>The site is hosted by GitHub Pages. GitHub records the IP address of visitors for security, under GitHub's own privacy statement.</p>
<p>The videos on the PalmCursor page are Facebook videos. We show one of our own pictures first, and nothing is loaded from Facebook until you press play. After that, Facebook shows the video and handles it under its own privacy policy, and may set its own cookies.</p>
<p>The Download and contact buttons look up our current links from our own order page, which is hosted by Cloudflare. Nothing about you is sent with that request, apart from what any web request carries, such as your IP address.</p>
<h2>Our software</h2>
<p>Each product&rsquo;s licence terms say what it keeps and what it sends. Our first product, PalmCursor, works on your own network. It does not send your screen, clipboard, typing or any other data to us, and it has no advertising or tracking. What it keeps is stored on your PC: your settings and PIN, the names of approved phones, an activity log, its certificate, your licence key and the date your trial started. The <a href="palmcursor-terms.html">PalmCursor licence terms</a> give the full list.</p>
<h2>The PalmCursor app for Android</h2>
<p>The app talks only to PCs on your own network. It has no account, no advertising and no tracking, and it sends nothing to us. It keeps on your phone the name, the address and the certificate code of each PC you connected, and a secret that lets the phone in again. Forgetting a PC in the app, or removing the app, deletes them. It asks for no access to your photos, contacts, location or messages. The file you download is on this website, so GitHub sees that request like any other.</p>
<h2>When you order</h2>
<p>Our order page asks for your name, mobile number, Gmail address, Device ID and, for a paid order, how you paid, the number you paid from, the Transaction ID and the amount. It is hosted by Cloudflare. We see new orders in a private Telegram chat that only we can open: it shows your name, the plan, the amount and the payment details, and we can look up your contact details there. We use this to check your payment, make your key, renew and support your licence, and keep business records.</p>
<h2>How long we keep it, and who sees it</h2>
<p>We keep your name, contact details, Device ID and payment reference to deliver, renew and support your licence and to keep business records. We do not sell this information, and disclose it only where the law requires. You may ask us to see, correct or delete it, subject to records the law requires us to keep.</p>
<h2>Messages</h2>
<p>When you message us on Facebook (Messenger) or WhatsApp, Meta handles the message under its own privacy policy.</p>
<h2>Contact</h2>
<p><a href="{MESSAGE}" rel="noopener">Send us a message</a> on our <a href="{PAGE}" rel="noopener">Facebook page</a>.</p>""")
    body = with_crumbs(body, ((t("Home", "হোম"), "index.html"), (t("Privacy", "গোপনীয়তা"), "privacy.html")))
    return page("privacy.html", "Privacy · Phoenix Softworks", "What this website, our order page and our software do with your information.", body)


def not_found():
    body = f"""<section class="lost"><span class="glow g1"></span><div class="wrap">
<span class="emblem" aria-hidden="true"><i class="halo"></i><img src="{ADDRESS}assets/phoenix-small.webp" alt="" width="180" height="182"></span>
<h1>404</h1><p class="lead">{t("This page is not here.", "এই পেজটি নেই।")}</p>
<div class="actions"><a class="btn btn-main" href="{ADDRESS}">{t("Go to the home page", "হোম পেজে যান")}</a></div></div></section>"""
    # served for any missing address, at any depth: its links must be absolute
    return page("404.html", "Page not found · Phoenix Softworks", "The page you were looking for is not here. Go back to the Phoenix Softworks home page.", body, root=ADDRESS)


TEMPLATED = [p for p in load_products() if p.get("page")]      # products written from the master template
PAGES = (("index.html", home), ("products/index.html", products_page), ("services.html", services_page), ("how-to-buy.html", how_to_buy), ("contact.html", contact),
         *[(f"products/{p['id']}.html", (lambda p=p: product_page(p))) for p in TEMPLATED],
         ("products/palmcursor.html", palmcursor), ("products/palmcursor-download.html", palmcursor_download), ("products/palmcursor-app.html", palmcursor_app),
         ("products/palmcursor-quick-start.html", quick_start), ("products/palmcursor-terms.html", palmcursor_terms),
         ("terms.html", terms), ("privacy.html", privacy), ("404.html", not_found))
SEARCHABLE = ("", "products/", "services.html", "how-to-buy.html", "contact.html",
              *[f"products/{p['id']}.html" for p in TEMPLATED if not p.get("demo")], "products/palmcursor.html", "products/palmcursor-download.html",
              "products/palmcursor-app.html", "products/palmcursor-quick-start.html", "products/palmcursor-terms.html", "terms.html", "privacy.html")
# addresses that were live before and now lead on (each keeps ?lang=bn and #places)
MOVED = {"get.html": "products/palmcursor-download.html", "products.html": "products/",
         "palmcursor.html": "products/palmcursor.html", "palmcursor-download.html": "products/palmcursor-download.html",
         "palmcursor-quick-start.html": "products/palmcursor-quick-start.html", "palmcursor-terms.html": "products/palmcursor-terms.html"}


def main():
    for name, make in PAGES:
        (ROOT / name).parent.mkdir(exist_ok=True)
        (ROOT / name).write_text(make(), encoding="utf-8", newline="\n")
        print("wrote", name)
    for old, new in MOVED.items():
        (ROOT / old).write_text(old_address(new), encoding="utf-8", newline="\n")
        print("wrote", old, "(moved to", new + ")")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{ADDRESS}{p}</loc></url>\n" for p in SEARCHABLE)
        + "</urlset>\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {ADDRESS}sitemap.xml\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
