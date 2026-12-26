#!/usr/bin/env python3
"""Makes the preview pictures of a batch small before it is packed and committed: 256 colours per picture, chosen for that picture, with dithering.

    python tools/small_previews.py Batch_0NN [--check]

The size in pixels and the file names stay the same, textures are not touched. Pictures that already have a palette are left alone. --check only prints the sizes. Needs Pillow and numpy."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

def small(im):
    """Palette from the average colours of a 32 x 32 x 32 grid, weighted with the root of their count, so small bright spots (a flame, a brass knob) keep their colour."""
    a = np.asarray(im).reshape(-1, 3); q = (a >> 3).astype(int); _, inv, n = np.unique(q[:, 0] << 10 | q[:, 1] << 5 | q[:, 2], return_inverse=True, return_counts=True)
    mean = np.stack([np.bincount(inv.ravel(), a[:, i]) / n for i in range(3)], 1); px = np.repeat(np.round(mean).astype(np.uint8), np.maximum(np.sqrt(n).astype(int), 1), 0)
    s = int(np.ceil(len(px) ** .5)); pal = Image.fromarray(np.resize(px, (s * s, 3)).reshape(s, s, 3)).quantize(256, method=Image.Quantize.MEDIANCUT, kmeans=4)
    return im.quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG)

def main():
    root = Path(__file__).resolve().parent.parent / sys.argv[1] / "previews"; check = "--check" in sys.argv; before = after = n = 0
    for f in sorted(root.glob("*.png")):
        before += f.stat().st_size; im = Image.open(f)
        if im.mode != "P" and not check: small(im.convert("RGB")).save(f, optimize=True); n += 1
        after += f.stat().st_size
    print(f"{root.parent.name}: {n} pictures changed, {before / 1e6:.1f} MB before, {after / 1e6:.1f} MB after")
if __name__ == "__main__": main()
