"""Draws assets/og.png, the picture shown when a link to the site is shared, with Edge or Chrome.
Downloads nothing.

    python tools/make_art.py

It uses assets/phoenix.webp and the site's fonts, so run tools/phoenix_art.py first if you
changed the phoenix.
"""

import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BROWSERS = (r"Microsoft\Edge\Application\msedge.exe", r"Google\Chrome\Application\chrome.exe")

SHARE = """<!DOCTYPE html><meta charset="utf-8"><style>
@font-face{font-family:M;src:url(../fonts/montserrat.woff);font-weight:500 800}
*{margin:0;box-sizing:border-box} body{width:1200px;height:630px;overflow:hidden;font-family:M,sans-serif;color:#fff;position:relative;
background:radial-gradient(700px 520px at 18% 40%,rgba(123,53,245,.5),transparent 65%),radial-gradient(600px 460px at 100% 100%,rgba(212,59,234,.3),transparent 65%),#070919}
img{position:absolute;left:-40px;top:30px;width:690px}
div{position:absolute;left:600px;top:190px}
h1{font-size:92px;font-weight:800;letter-spacing:9px;line-height:1;background:linear-gradient(180deg,#fff 30%,#cfc7ef 75%,#a69bd6);-webkit-background-clip:text;color:transparent}
h1 span{background:linear-gradient(170deg,#e9b5ff 10%,#a246ff 60%,#7a2cf0);-webkit-background-clip:text}
h2{font-size:30px;font-weight:600;letter-spacing:17px;color:#c86bfa;margin-top:18px}
p{font-size:32px;font-weight:500;margin-top:40px;color:#e8e2ff}
</style><img src="phoenix.webp"><div><h1>PHOENI<span>X</span></h1><h2>SOFTWORKS</h2><p>Software That Works for You</p></div>"""


def browser():
    for folder in (os.environ.get("ProgramFiles(x86)", ""), os.environ.get("ProgramFiles", "")):
        for name in BROWSERS:
            path = os.path.join(folder, name)
            if folder and os.path.isfile(path):
                return path
    for name in ("msedge", "google-chrome", "chromium", "chrome"):
        if shutil.which(name):
            return shutil.which(name)
    sys.exit("Edge or Chrome is needed to draw the picture.")


def main():
    work = ASSETS / "_art.html"
    profile = tempfile.mkdtemp()
    try:
        work.write_text(SHARE, encoding="utf-8")
        out = ASSETS / "og.png"
        subprocess.run([browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        f"--user-data-dir={profile}", "--window-size=1200,630", f"--screenshot={out}", work.as_uri()],
                       check=True, capture_output=True, timeout=90)
        print("wrote", out.relative_to(ROOT))
    finally:
        work.unlink(missing_ok=True)
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == "__main__":
    main()
