"""Tests for skills/layer-scroll/scripts/check_layers.py.

Run: uv run --with pillow --with numpy --with pytest pytest -q
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

SCRIPT = Path(__file__).resolve().parents[1] / "skills/layer-scroll/scripts/check_layers.py"
W, H = 320, 180


def make_scene(tmp: Path, shift_product: int = 0, opaque_text: bool = False) -> tuple[Path, list[Path]]:
    bg = Image.new("RGB", (W, H), (230, 140, 90))
    text = Image.new("RGBA", (W, H), (230, 140, 90, 255) if opaque_text else (0, 0, 0, 0))
    ImageDraw.Draw(text).rectangle((40, 60, 280, 110), fill=(255, 255, 255, 255))
    product = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(product).ellipse((130, 40, 190, 130), fill=(20, 20, 20, 255))

    original = bg.convert("RGBA")
    original.alpha_composite(text)
    original.alpha_composite(product)

    if shift_product:
        moved = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        moved.paste(product, (shift_product, 0))
        product = moved

    paths = []
    for name, im in (("background.jpg", bg), ("text.png", text), ("product.png", product)):
        p = tmp / name
        im.save(p)
        paths.append(p)
    orig = tmp / "original.png"
    original.convert("RGB").save(orig)
    return orig, paths


def run(orig: Path, layers: list[Path]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), str(orig), *map(str, layers)],
                          capture_output=True, text=True)


def test_aligned_layers_pass(tmp_path):
    orig, layers = make_scene(tmp_path)
    r = run(orig, layers)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PASS" in r.stdout
    assert "text.png" in r.stdout and "transparent" in r.stdout


def test_shifted_layer_fails(tmp_path):
    orig, layers = make_scene(tmp_path, shift_product=25)
    r = run(orig, layers)
    assert r.returncode == 1
    assert "FAIL" in r.stdout


def test_object_layer_without_transparency_fails(tmp_path):
    orig, layers = make_scene(tmp_path, opaque_text=True)
    r = run(orig, layers)
    assert r.returncode == 1
    assert "no transparency" in r.stdout


def test_size_mismatch_fails(tmp_path):
    orig, layers = make_scene(tmp_path)
    Image.open(layers[2]).resize((W // 2, H // 2)).save(layers[2])
    r = run(orig, layers)
    assert r.returncode == 1
    assert "size" in r.stdout
