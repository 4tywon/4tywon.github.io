"""Move base64 PNGs embedded in a post into files under assets/img/embedded.

    python3 _scripts/extract_embedded_images.py _posts/NAME.md          # check only
    python3 _scripts/extract_embedded_images.py _posts/NAME.md --write  # apply

Before writing, it puts every image back into the new text and requires the
result to equal the original byte for byte, so nothing else can have changed.
Run it yourself: Claude is not allowed to modify posts.
"""
import argparse
import base64
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# matplotlib wraps the data in a JS string using backslash-newline
PATTERN = re.compile(rb'data:image/png;base64,((?:[A-Za-z0-9+/=]|\\\r?\n)+)')

parser = argparse.ArgumentParser()
parser.add_argument("post", type=Path)
parser.add_argument("--write", action="store_true")
args = parser.parse_args()

original = args.post.read_bytes()
slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", args.post.stem)
folder = ROOT / "assets" / "img" / "embedded" / slug
files, order = {}, []


def replace(match):
    png = base64.b64decode(re.sub(rb"\\\r?\n", b"", match[1]), validate=True)
    if not png.startswith(b"\x89PNG\r\n\x1a\n") or b"IEND" not in png[-12:]:
        raise SystemExit("An embedded image is not a complete PNG; nothing written.")
    name = hashlib.sha256(png).hexdigest()[:16] + ".png"
    files[name] = png
    url = f"/assets/img/embedded/{slug}/{name}".encode()
    order.append((url, match[0]))
    return url


updated = PATTERN.sub(replace, original)
if not order:
    raise SystemExit("No embedded PNGs found.")

parts, pos = [], 0
for url, data in order:
    at = updated.index(url, pos)
    parts += [updated[pos:at], data]
    pos = at + len(url)
if b"".join(parts) + updated[pos:] != original:
    raise SystemExit("Check failed: more than the images would change. Nothing written.")

print(f"{len(order)} images ({len(files)} unique), post {len(original):,} -> {len(updated):,} bytes")
print("Check passed: only the embedded image data changes.")
if args.write:
    folder.mkdir(parents=True, exist_ok=True)
    for name, png in files.items():
        (folder / name).write_bytes(png)
    args.post.write_bytes(updated)
    print(f"Wrote {args.post} and {folder.relative_to(ROOT)}")
else:
    print("Nothing written. Add --write to apply.")
