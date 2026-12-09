"""Make web copies of the brand key art stills.
Source: Denham Labs Brand Kit / Neoclassical Art & Backgrounds / 4K Stills (path via argv[1]).
The stills have blocky banding in their dark halo. We low-pass only the dark areas (keeps the figure sharp),
add 1-level dither so 8-bit steps don't show, and write 1920 px WebP (~100 KB).
Usage: python3 tools/make_art.py "<kit>/Neoclassical Art & Backgrounds/4K Stills" theme/img
"""
import sys, glob, os
import numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)
for p in sorted(glob.glob(os.path.join(src, "*-tv-4k.png"))):
    name = os.path.basename(p).split("-")[0]
    im = Image.open(p).convert("RGB").resize((1920, 1080), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    blur = np.asarray(im.filter(ImageFilter.GaussianBlur(80))).astype(np.float32)
    lum = a.mean(axis=2, keepdims=True)
    w = np.clip(1 - lum / 60.0, 0, 1) ** 1.2          # 1 in the dark halo, 0 on the figure
    o = a * (1 - w) + blur * w
    o += rng.uniform(-1.2, 1.2, size=o.shape[:2])[..., None]  # dither
    Image.fromarray(np.clip(o, 0, 255).astype("uint8")).save(os.path.join(out, f"{name}.webp"), quality=84, method=6)
    print(name, os.path.getsize(os.path.join(out, f"{name}.webp")))
