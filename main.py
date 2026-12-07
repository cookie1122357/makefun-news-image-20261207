#!/usr/bin/env python3
"""news-image-20261207 entry: copy the bundled front-page image to /output/entry.png.

Standard library only; no network. Deterministic: a copy writes the same
bytes on every run.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)

# Gate limits, printed to stderr like the kit's starter main.ts does: a copy
# writes the bundled image as-is, so this only reports, never refuses.
size = os.path.getsize(SRC)
if size > 1048576:
    print(f"picture cap: entry.png is {size} bytes (max 1048576)", flush=True)
