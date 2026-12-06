"""Turn a photo into work/source-prepped.png for the ASCII portrait.

Usage: python scripts/prep_portrait.py path/to/photo.jpg
Needs: pip install pillow numpy rembg onnxruntime   (rembg is optional; without
it the whole photo is used, so a plain background works best).
"""
import os
import sys

import numpy as np
from PIL import Image, ImageOps

if len(sys.argv) < 2:
    sys.exit("usage: python scripts/prep_portrait.py path/to/photo.jpg")
SRC = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "work", "source-prepped.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

img = Image.open(SRC).convert("RGB")
gray = np.array(ImageOps.autocontrast(ImageOps.grayscale(img))).astype(np.float32) / 255.0
try:
    from rembg import new_session, remove
    cut = remove(img, session=new_session(os.environ.get("REMBG_MODEL", "u2net_human_seg")))
    alpha = np.array(cut).astype(np.float32)[..., 3] / 255.0
except ImportError:
    print("rembg not installed: keeping the full photo")
    alpha = np.ones_like(gray)
out = (gray * alpha * 255).astype(np.uint8)
ys, xs = np.where(alpha > 0.2)
pad = 30
y0, y1 = max(int(ys.min()) - pad, 0), min(int(ys.max()) + pad, out.shape[0])
x0, x1 = max(int(xs.min()) - pad, 0), min(int(xs.max()) + pad, out.shape[1])
Image.fromarray(out[y0:y1, x0:x1]).save(OUT)
print("wrote", OUT)
