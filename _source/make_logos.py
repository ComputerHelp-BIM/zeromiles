"""Prepare partner logos as one consistent, one-colour set.

Each source logo (SVG or PNG) is rasterised, turned into a single dark ink
colour (white knock-outs stay transparent), trimmed, and sized so wide
wordmarks and square marks carry similar visual weight. On black sections
the CSS inverts them to white.

Usage:
    python3 make_logos.py --src DIR_WITH_RAW_LOGOS --out ASSETS_IMG_DIR/partners

Writes <out>/<slug>.webp and _source/partners-manifest.json
({slug: {file, w, h}}, where w/h are the CSS display size in px).
Needs rsvg-convert (librsvg) for SVG input, plus Pillow and numpy.
"""
import argparse
import json
import os
import subprocess
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
INK = (28, 28, 28)        # near-black; inverted to near-white on black sections
AREA = 5000               # target display area in px^2, so every logo weighs about the same
MIN_H, MAX_H, MAX_W = 24, 48, 176
SCALE = 3                 # files are stored at 3x display size for sharp screens
# Per-logo crop of the trimmed artwork (left, top, right, bottom as fractions):
# drops small print such as certification lines under a wordmark.
CROP = {"asttecs": (0, 0, 1, 0.63)}
# Unconfirmed or unusable sources, left out of the set.
SKIP = {"atdec", "qsc-qsys"}
# Icon-only marks: the page sets the product name beside them.
ICONS = {"teams", "google-meet"}


def rasterise(path):
    if path.lower().endswith(".svg"):
        with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
            out = tmp.name
        subprocess.run(["rsvg-convert", "-h", "600", "-o", out, path], check=True)
        im = Image.open(out).convert("RGBA")
        os.remove(out)
        return im
    return Image.open(path).convert("RGBA")


def to_ink(im):
    a = np.asarray(im).astype(np.float32) / 255
    rgb, alpha = a[..., :3], a[..., 3]
    lum = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    # Opaque near-white areas are knock-outs (white text inside a coloured box): drop them.
    ink = np.clip((0.95 - lum) / 0.08, 0, 1)
    if alpha.min() > 0.98:
        # No transparency at all (logo on a white box): use darkness as coverage.
        out_a = ink
    else:
        out_a = alpha * ink
    h, w = out_a.shape
    res = np.zeros((h, w, 4), np.uint8)
    res[..., 0], res[..., 1], res[..., 2] = INK
    res[..., 3] = (out_a * 255 + 0.5).astype(np.uint8)
    img = Image.fromarray(res, "RGBA")
    bbox = img.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    return img.crop(bbox) if bbox else img


def display_size(w, h):
    aspect = w / h
    dh = max(MIN_H, min(MAX_H, (AREA / aspect) ** 0.5))
    dw = dh * aspect
    if dw > MAX_W:
        dw, dh = MAX_W, MAX_W / aspect
    return round(dw), round(dh)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    sources = json.load(open(os.path.join(a.src, "sources.json")))
    manifest = {}
    for entry in sources:
        slug, f = entry["slug"], entry.get("file")
        if not f or slug in SKIP:
            continue
        path = f if os.path.isabs(f) else os.path.join(a.src, os.path.basename(f))
        if not os.path.exists(path):
            print("missing", slug)
            continue
        im = to_ink(rasterise(path))
        if slug in CROP:
            l, t, r, b = CROP[slug]
            im = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
            im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
        dw, dh = display_size(*im.size)
        im = im.resize((dw * SCALE, dh * SCALE), Image.LANCZOS)
        name = f"{slug}.webp"
        im.save(os.path.join(a.out, name), "WEBP", lossless=True, quality=100, method=6)
        if slug in ICONS:
            dw, dh = round(32 * im.width / im.height), 32
        manifest[slug] = {"file": name, "w": dw, "h": dh, **({"icon": True} if slug in ICONS else {})}
        print(f"{slug:14} {dw:4} x {dh:3}")
    with open(os.path.join(HERE, "partners-manifest.json"), "w") as fh:
        json.dump(manifest, fh, indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
