#!/usr/bin/env python3
"""
Download every image/video/PDF the site loads from srdbricklaying.co.uk
into ./assets/ and rewrite the HTML to use the local copies, so the
GitHub copy keeps working even if the original site goes away.

Run from the repo root, on a computer with normal internet access:

    python3 localise-images.py
"""
import hashlib
import pathlib
import re
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

pattern = re.compile(r'https://srdbricklaying\.co\.uk/wp-content/uploads/[^"\'\s<>)]+')
cache = {}


def local_name(url):
    name = pathlib.Path(urllib.parse.urlparse(url).path).name
    if (ASSETS / name).exists() and cache.get(name, url) != url:
        name = hashlib.md5(url.encode()).hexdigest()[:8] + "-" + name
    cache[name] = url
    return name


def fetch(url, name):
    dest = ASSETS / name
    if dest.exists():
        return
    print("downloading", url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        f.write(r.read())


for page in ROOT.rglob("index.html"):
    if "assets" in page.parts:
        continue
    text = page.read_text(encoding="utf-8")
    depth = len(page.relative_to(ROOT).parts) - 1
    prefix = "../" * depth

    def swap(m):
        url = m.group(0)
        name = local_name(url)
        fetch(url, name)
        return f"{prefix}assets/{name}"

    new = pattern.sub(swap, text)
    if new != text:
        page.write_text(new, encoding="utf-8")
        print("updated", page.relative_to(ROOT))

print("Done. Commit the assets/ folder along with the updated pages.")
