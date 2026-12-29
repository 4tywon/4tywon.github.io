# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow==11.3.0"]
# ///
"""Make small JPEG copies of the images named in post front matter.

    uv run _scripts/make_thumbnails.py

Reads _posts, writes assets/img/thumbs. Originals are left alone. The site uses
the original for any post without a thumbnail, so running this is optional.
"""
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
OUT = IMG / "thumbs"
MAX_WIDTH = 1200

OUT.mkdir(exist_ok=True)
for post in sorted((ROOT / "_posts").glob("*.md")):
    with post.open(encoding="utf-8") as f:
        front = f.read(4000).split("---")[1]
    match = re.search(r"^image:\s*[\"']?(.+?)[\"']?\s*$", front, re.M)
    if not match:
        continue
    src = IMG / match[1]
    dst = OUT / (src.stem + ".jpg")
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        continue
    im = Image.open(src).convert("RGBA")
    flat = Image.new("RGB", im.size, "white")
    flat.paste(im, mask=im.getchannel("A"))
    if flat.width > MAX_WIDTH:
        flat = flat.resize((MAX_WIDTH, round(flat.height * MAX_WIDTH / flat.width)), Image.LANCZOS)
    # A fresh image carries no EXIF or other metadata from the original.
    flat.save(dst, quality=85, optimize=True, progressive=True)
    if dst.stat().st_size >= src.stat().st_size:
        dst.unlink()
        print(f"{src.name}: already small, using the original")
        continue
    print(f"{src.name}: {src.stat().st_size // 1024} KB -> {dst.stat().st_size // 1024} KB")
