#!/usr/bin/env python3
"""Measure where the ink (actual pixels) of text and shapes sits in a rendered design.

Usage:
  python3 measure_ink.py design.png --band 80:140 --band 200:500 [--xmax 1080] [--light] [--thr 110]

Each --band is a y-range (top:bottom). For each band, prints the leftmost and rightmost
ink column. Use --light when the ink is lighter than the background (cream text on a dark
photo), otherwise dark ink on a light background is assumed.

Also: --rows x0:x1 prints the top and bottom ink rows inside a column range.
Goal: every element's ink starts on the same margin line (e.g. x=80 on a 1080px post).
"""
import argparse
import numpy as np
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("png")
p.add_argument("--band", action="append", default=[])
p.add_argument("--rows", action="append", default=[])
p.add_argument("--xmax", type=int, default=None)
p.add_argument("--thr", type=int, default=110)
p.add_argument("--light", action="store_true")
a = p.parse_args()

g = np.asarray(Image.open(a.png).convert("L")).astype(int)
h, w = g.shape
xmax = a.xmax or w
mask = g > a.thr if a.light else g < a.thr

for b in a.band:
    y0, y1 = map(int, b.split(":"))
    cols = np.where(mask[y0:y1, :xmax].any(0))[0]
    print(f"band {y0}-{y1}: " + (f"ink x {cols.min()} → {cols.max()}" if len(cols) else "no ink"))

for r in a.rows:
    x0, x1 = map(int, r.split(":"))
    rows = np.where(mask[:, x0:x1].any(1))[0]
    print(f"cols {x0}-{x1}: " + (f"ink y {rows.min()} → {rows.max()}" if len(rows) else "no ink"))
