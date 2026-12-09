"""Run Tesseract CLI (5.5.4, eng LSTM) on all synthetic images in 3 configs; save text + timings."""
import glob, json, os, subprocess, sys, time
from PIL import Image, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
TESS = "/opt/homebrew/bin/tesseract"
os.makedirs(os.path.join(HERE, "res", "pre"), exist_ok=True)

def preprocess(path):
    im = Image.open(path).convert("L")
    if sum(im.get_flattened_data()) / (im.width * im.height) < 110:  # dark mode -> invert to dark-on-light
        im = ImageOps.invert(im)
    if im.width < 1000:
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=1)
    out = os.path.join(HERE, "res", "pre", os.path.basename(path).rsplit(".", 1)[0] + ".png")
    im.save(out); return out

def preprocess2(path):
    """Mask saturated (coloured) pixels such as bars and icons, then grey, invert dark, 2x, binarize."""
    import numpy as np
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.int16)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    g = rgb.mean(axis=2)
    dark = g.mean() < 110
    g[sat > 60] = 0 if dark else 255           # paint coloured pixels as background
    if dark: g = 255 - g
    im = Image.fromarray(g.clip(0, 255).astype("uint8"))
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im = im.point(lambda v: 255 if v > 170 else 0)
    out = os.path.join(HERE, "res", "pre", os.path.basename(path).rsplit(".", 1)[0] + "_p2.png")
    im.save(out); return out

def tess(path, psm):
    t0 = time.time()
    r = subprocess.run([TESS, path, "stdout", "-l", "eng", "--oem", "1", "--psm", str(psm)],
                       capture_output=True, text=True)
    return r.stdout, (time.time() - t0) * 1000

res = {}
for p in sorted(glob.glob(os.path.join(HERE, "img", "*.png")) + glob.glob(os.path.join(HERE, "img", "*.jpg"))):
    n = os.path.basename(p)
    t3, ms3 = tess(p, 3)
    t11, ms11 = tess(p, 11)
    t0 = time.time(); pp = preprocess(p); pre_ms = (time.time() - t0) * 1000
    tp, msp = tess(pp, 11)
    t0 = time.time(); pp2 = preprocess2(p); pre2_ms = (time.time() - t0) * 1000
    tp2, msp2 = tess(pp2, 11)
    res[n] = {"raw_psm3": {"text": t3, "ms": ms3}, "raw_psm11": {"text": t11, "ms": ms11},
              "pre_psm11": {"text": tp, "ms": msp + pre_ms}, "pre2_psm11": {"text": tp2, "ms": msp2 + pre2_ms}}
json.dump(res, open(os.path.join(HERE, "res", "tesseract.json"), "w"), indent=1, ensure_ascii=False)
print("done", len(res))
