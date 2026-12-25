/*
  Every Phoenix Softworks product, in ONE place: the master list.

  What draws itself from this list:
    - the product slider on the home page, the cards on the Products page, the "More products" cards
      on every product page, and the product links in every footer (assets/js/portfolio.js)
    - each product's own page, written from the master template by `python tools/build.py`
      (products/<id>.html), and the sitemap

  To add a product: add one object below, put its pictures in assets/<id>/, and run `python tools/build.py`.
  Keep this file valid JSON after the "=" (double quotes, no trailing commas, no comments inside the list).
  It is a plain script, not a module, so it also works when a page is opened straight from the folder.

  Card fields
    id           short name, lower case, no spaces. The page is products/<id>.html
    name         what the product is called
    tagline      one short line
    description  one or two sentences
    status       "live" | "beta" | "coming-soon"
    thumbnail    a picture, 1200 x 750 pixels (see tools/make_demo_art.py for an example)
    url          the product's page. Leave "" while it is coming soon (the card then has no link)
    tags         a few short words, for example the platform
    demo         true marks a sample product. Its card and slide are shown sealed behind a blurred "Coming soon" pane (none of its words or pictures are drawn),
                 and its own page carries a demo notice. Remove it for a real product

  Page fields (the master template, tools/build.py -> product_page). Leave out what a product does not have.
    page.title      the big heading (the tagline is used if left out)
    page.summary    a short paragraph under the heading
    page.primary    { "label", "href" }  the main button        page.secondary  the second button
    page.features   [ { "icon", "title", "text" } ]   icons: code box tool gift chat shield tag pointer keys screen lock
                                                      play clip power phone spark mouse wifi wallet key book download
    page.steps      [ { "title", "text" } ]           numbered, "how it works"
    page.screens    [ { "src", "alt", "caption" } ]   pictures
    page.plans      [ { "name", "price", "note", "points": [..], "best": true } ]
    page.faq        [ { "q", "a" } ]
    page.cta        { "title", "text" }               the closing call to action
  PalmCursor has no "page" block: it keeps its own hand-written page (build.py -> palmcursor()).
*/
window.PHOENIX_PRODUCTS = [
 {
  "id": "palmcursor",
  "name": "PalmCursor",
  "tagline": "Your phone is your PC's mouse and keyboard",
  "description": "Control your Windows PC from your Android phone: touchpad, typing in Bangla and English, media keys, a game pad and the PC screen. The phone app finds your PC by itself.",
  "status": "live",
  "thumbnail": "assets/palmcursor/thumb.webp",
  "url": "products/palmcursor.html",
  "tags": [
   "Windows 10 and 11",
   "Android phone",
   "Free trial"
  ]
 },
 {
  "id": "demo-one",
  "name": "Demo One",
  "tagline": "A sample product that shows the page template",
  "description": "This is a demo. It exists so you can see how every product looks on the home page and on its own page.",
  "status": "live",
  "thumbnail": "assets/demo-one/thumb.webp",
  "url": "products/demo-one.html",
  "tags": [
   "Demo",
   "Windows"
  ],
  "demo": true,
  "page": {
   "summary": "Every product page is made from one master template, so every product looks and works the same way. This demo fills in each part of it.",
   "primary": {
    "label": "Message us about this",
    "href": "contact.html"
   },
   "secondary": {
    "label": "See all products",
    "href": "products/index.html"
   },
   "features": [
    {
     "icon": "spark",
     "title": "First feature",
     "text": "One short sentence about what this feature does for the person using it."
    },
    {
     "icon": "shield",
     "title": "Second feature",
     "text": "One short sentence. Keep each feature to a single idea."
    },
    {
     "icon": "tool",
     "title": "Third feature",
     "text": "Three or four features fit best. More can go in the list on the page."
    }
   ],
   "steps": [
    {
     "title": "Get it",
     "text": "Say where the program comes from and what it needs."
    },
    {
     "title": "Set it up",
     "text": "Describe the first thing a new person does."
    },
    {
     "title": "Use it",
     "text": "Describe what they can do next."
    }
   ],
   "screens": [
    {
     "src": "assets/demo-one/screen-1.webp",
     "alt": "A sample screen of Demo One",
     "caption": "A caption for the first picture"
    },
    {
     "src": "assets/demo-one/screen-2.webp",
     "alt": "A second sample screen of Demo One",
     "caption": "A caption for the second picture"
    }
   ],
   "plans": [
    {
     "name": "Free",
     "price": "৳0",
     "note": "What the free plan includes",
     "points": [
      "Sample point one",
      "Sample point two"
     ]
    },
    {
     "name": "Standard",
     "price": "৳000",
     "note": "Put the real price here",
     "points": [
      "Sample point one",
      "Sample point two",
      "Sample point three"
     ],
     "best": true
    }
   ],
   "faq": [
    {
     "q": "Is this a real product?",
     "a": "No. Demo One only shows how a product page is laid out."
    },
    {
     "q": "How do I add my own product?",
     "a": "Add an object to assets/js/products.js, add its pictures, and run the build. The README explains each step."
    }
   ],
   "cta": {
    "title": "Questions about Demo One?",
    "text": "This is where the closing call to action goes."
   }
  }
 },
 {
  "id": "demo-two",
  "name": "Demo Two",
  "tagline": "A second sample, still in testing",
  "description": "Another demo, shown as a beta, to see how a product that is not finished looks in the slider and on its page.",
  "status": "beta",
  "thumbnail": "assets/demo-two/thumb.webp",
  "url": "products/demo-two.html",
  "tags": [
   "Demo",
   "Beta"
  ],
  "demo": true,
  "page": {
   "summary": "A beta product uses the same template. Only its status label and button words change.",
   "primary": {
    "label": "Ask to join the beta",
    "href": "contact.html"
   },
   "secondary": {
    "label": "See all products",
    "href": "products/index.html"
   },
   "features": [
    {
     "icon": "box",
     "title": "First feature",
     "text": "One short sentence about what this feature does."
    },
    {
     "icon": "lock",
     "title": "Second feature",
     "text": "One short sentence. One idea at a time."
    },
    {
     "icon": "wifi",
     "title": "Third feature",
     "text": "Cards stay the same height, so the page stays tidy."
    }
   ],
   "steps": [
    {
     "title": "Ask",
     "text": "Message us to join the beta."
    },
    {
     "title": "Try",
     "text": "Use the program and tell us what you think."
    }
   ],
   "screens": [
    {
     "src": "assets/demo-two/screen-1.webp",
     "alt": "A sample screen of Demo Two",
     "caption": "A caption for the first picture"
    },
    {
     "src": "assets/demo-two/screen-2.webp",
     "alt": "A second sample screen of Demo Two",
     "caption": "A caption for the second picture"
    }
   ],
   "faq": [
    {
     "q": "What does beta mean?",
     "a": "The program works but is still being tested, so some things may change."
    }
   ],
   "cta": {
    "title": "Want to try Demo Two?",
    "text": "Message us and we will tell you how to join."
   }
  }
 }
];
