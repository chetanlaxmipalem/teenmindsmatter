#!/usr/bin/env python3
"""Make print-ready QR codes for Teen Minds Matter (free, runs on your computer).

Setup once:   pip install segno
Usage:        python3 make_qr.py https://YOUR-SITE/go/
              python3 make_qr.py https://YOUR-SITE/go/volunteer/ volunteer

Writes qr/<name>.svg (best for printing, scales to any size) and qr/<name>.png.
Point codes at /go/ or a /go/<route>/ page, never straight at a Google Form,
so you can change where they lead later by editing links.js. No reprinting needed.
"""
import sys, pathlib
import segno

if len(sys.argv) < 2 or not sys.argv[1].startswith("https://"):
    sys.exit("Give the full https:// address, e.g. python3 make_qr.py https://example.org/go/")

url = sys.argv[1]
name = sys.argv[2] if len(sys.argv) > 2 else "tmm-go"
out = pathlib.Path(__file__).parent / "qr"
out.mkdir(exist_ok=True)

# Error correction "Q" (~25%) keeps it scannable if a flyer gets scuffed or folded.
qr = segno.make(url, error="q", micro=False)
qr.save(out / f"{name}.svg", scale=10, border=4, dark="#1e1a3c")
qr.save(out / f"{name}.png", scale=20, border=4, dark="#1e1a3c")
print(f"Saved qr/{name}.svg and qr/{name}.png -> {url}")
print("Print it with a short label and the web address underneath (bigger for posters read from a distance), then test the printed copy on an iPhone and an Android phone.")
