"""Reference photo sweep: image search through a hidden Edge (Windows' own browser, reporting itself as headless),
full-size photos downloaded and laid out on one numbered contact sheet.

    py -I scripts/image_search.py GUN "query" ["query" ...] [--n 30]

Writes references/<gun>/search/<query slug>/: NN.<ext> (the photos), index.txt (number, size, source URL) and
sheet.png. Bing first; when it gives nothing or shows a captcha the script says so and searches Wikimedia Commons'
API instead. It never retries a blocked engine or tries to get past a captcha (decided 2026-12-04).
"""

import argparse
import html
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

_HUB = os.path.expanduser("~/ZomboidHub/tools/py")      # the Mac hub's Pillow (python -I ignores PYTHONPATH)
if os.path.isdir(_HUB):
    sys.path.append(_HUB)

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
EDGE = next((p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                         "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge") if os.path.exists(p)), None)
FONT = next((p for p in ("C:/Windows/Fonts/arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf")
             if os.path.exists(p)), None)
UA = "GunsOfTien-reference-sweep/1.0 (personal modding reference)"


def edge_dom(url):
    with tempfile.TemporaryDirectory() as prof:     # own profile: never touches the user's Edge
        r = subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--user-data-dir=" + prof, "--dump-dom", url],
                           capture_output=True, timeout=90)
    return r.stdout.decode("utf-8", "replace")


def bing(query):
    url = "https://www.bing.com/images/async?first=0&count=35&qft=+filterui:imagesize-large&q=" + urllib.parse.quote(query)
    try:                                            # Edge 159 prints nothing for --dump-dom (2026-12-22)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        dom = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    except OSError:
        dom = ""
    if "murl" not in dom and EDGE:
        dom = edge_dom("https://www.bing.com/images/search?q=" + urllib.parse.quote(query))
    if re.search(r"captcha|unusual traffic", dom, re.I):
        print("bing: captcha shown, not retrying")
        return []
    return [html.unescape(u) for u in re.findall(r'murl&quot;:&quot;(.*?)&quot;', dom)]


def commons(query, n):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                                "gsrsearch": query, "gsrlimit": n, "prop": "imageinfo", "iiprop": "url"})
    req = urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + q, headers={"User-Agent": UA})
    try:
        pages = json.load(urllib.request.urlopen(req, timeout=30)).get("query", {}).get("pages", {})
    except OSError as e:                            # 429 after a few searches
        print("commons: %s" % e)
        return []
    return [p["imageinfo"][0]["url"] for p in pages.values() if p.get("imageinfo")]


def fetch(url):
    if not url.startswith(("http://", "https://")):
        return None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        data = urllib.request.urlopen(req, timeout=20).read(15 << 20)
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception:
        return None
    if min(im.size) < 300:                          # too small to measure anything on
        return None
    return data, im


def sheet(items, out):
    cell, cols = 300, 6
    rows = (len(items) + cols - 1) // cols
    s = Image.new("RGB", (cols * cell, rows * (cell + 24)), (46, 46, 48))
    d = ImageDraw.Draw(s)
    f = ImageFont.truetype(FONT, 20)
    for i, (num, im) in enumerate(items):
        t = im.convert("RGB")
        t.thumbnail((cell - 8, cell - 8))
        x, y = (i % cols) * cell, (i // cols) * (cell + 24)
        s.paste(t, (x + 4, y + 28))
        d.text((x + 6, y + 2), "%02d  %dx%d" % (num, im.width, im.height), font=f, fill=(240, 240, 240))
    s.save(out)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("gun")
    ap.add_argument("queries", nargs="+")
    ap.add_argument("--n", type=int, default=30)
    a = ap.parse_args()
    for query in a.queries:
        urls = bing(query)
        src = "bing"
        if not urls:
            print("bing: no results for %r, using Commons" % query)
            urls, src = commons(query, a.n), "commons"
        slug = re.sub(r"\W+", "_", query.lower()).strip("_")     # \w keeps Cyrillic
        out = os.path.join(ROOT, "references", a.gun, "search", slug)
        os.makedirs(out, exist_ok=True)
        got, index = [], []
        urls = list(dict.fromkeys(urls))
        with ThreadPoolExecutor(8) as pool:
            found = list(pool.map(fetch, urls))
        for url, r in zip(urls, found):
            if len(got) >= a.n:
                break
            if not r:
                continue
            data, im = r
            num = len(got) + 1
            name = "%02d.%s" % (num, (im.format or "jpg").lower().replace("jpeg", "jpg"))
            open(os.path.join(out, name), "wb").write(data)
            got.append((num, im))
            index.append("%s\t%dx%d\t%s" % (name, im.width, im.height, url))
        open(os.path.join(out, "index.txt"), "w", encoding="utf-8").write("# %s: %s\n" % (src, query) +
                                                                           "\n".join(index) + "\n")
        if got:
            sheet(got, os.path.join(out, "sheet.png"))
        print("%s: %d photos -> %s" % (query, len(got), out))


main()
