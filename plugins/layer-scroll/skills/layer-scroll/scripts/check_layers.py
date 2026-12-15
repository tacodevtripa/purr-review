#!/usr/bin/env python3
"""Check that image layers stack back into the original image.

Usage:
    check_layers.py ORIGINAL LAYER [LAYER ...]

Give the layers bottom to top: the background first, then each object layer.
For each layer it prints the size, the share of transparent pixels and the
box that holds its visible pixels. Then it stacks the layers and compares the
result with the original.

Exit status: 0 when every check passes, 1 when one fails.
A check fails when:
- a layer's size differs from the original's;
- an object layer (any layer above the first) has no transparent pixels;
- the stacked layers differ from the original by more than MAX_MEAN_DIFF on
  average, or more than MAX_OFF_SHARE of the pixels are off by more than
  OFF_LEVEL (out of 255).

Needs Pillow and NumPy:  uv run --with pillow --with numpy check_layers.py ...
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

MAX_MEAN_DIFF = 6.0      # mean colour difference per pixel, out of 255
OFF_LEVEL = 40           # a pixel this far off counts as "off"
MAX_OFF_SHARE = 0.02     # at most 2% of pixels may be off


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    original = Image.open(argv[1]).convert("RGBA")
    size = original.size
    failures = []
    stack = Image.new("RGBA", size, (0, 0, 0, 0))

    print(f"original  {Path(argv[1]).name}  {size[0]}x{size[1]}")
    for i, path in enumerate(argv[2:]):
        layer = Image.open(path).convert("RGBA")
        name = Path(path).name
        if layer.size != size:
            print(f"layer {i}   {name}  size {layer.size[0]}x{layer.size[1]}  FAIL: size differs from the original")
            failures.append(f"{name}: size")
            continue
        alpha = np.asarray(layer)[..., 3]
        clear = float((alpha < 10).mean())
        ys, xs = np.nonzero(alpha > 128)
        box = f"box {xs.min()},{ys.min()}-{xs.max()},{ys.max()}" if len(xs) else "box empty"
        note = ""
        if i > 0 and clear == 0.0:
            note = "  FAIL: no transparency"
            failures.append(f"{name}: no transparency")
        print(f"layer {i}   {name}  {clear:.0%} transparent  {box}{note}")
        stack.alpha_composite(layer)

    if len(failures) == 0 or all("transparency" in f for f in failures):
        a = np.asarray(original.convert("RGB"), dtype=np.int16)
        b = np.asarray(stack.convert("RGB"), dtype=np.int16)
        diff = np.abs(a - b).mean(axis=2)
        mean, off = float(diff.mean()), float((diff > OFF_LEVEL).mean())
        verdict = "ok" if mean <= MAX_MEAN_DIFF and off <= MAX_OFF_SHARE else "FAIL"
        print(f"stacked vs original: mean diff {mean:.1f}/255, {off:.1%} of pixels off by more than {OFF_LEVEL}  {verdict}")
        if verdict == "FAIL":
            failures.append("stack does not match the original")

    print("PASS" if not failures else "FAIL: " + "; ".join(failures))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
