# layer-scroll

A free Claude Code plugin that turns one image, split into layers, into a scroll-animated product page. Two styles: the layers pull apart and come back together, or the product starts in pieces and assembles itself as you scroll.

Made for the Purr Review video on Nano Banana 3's layer split. Similar paid workflows exist; this one is free and written from scratch.

## Install

In Claude Code:

```
/plugin marketplace add tacodevtripa/purr-review
/plugin install layer-scroll@purr-review
```

Then ask Claude something like: "Use layer-scroll to make a scroll page from these layers."

## What's inside

| Path | What it does |
|---|---|
| `skills/layer-scroll/SKILL.md` | The workflow Claude follows: get layers, check them, build the page |
| `skills/layer-scroll/scripts/check_layers.py` | Checks that the layers are full size, transparent and stack back into the original |
| `skills/layer-scroll/template/index.html` | Zero-dependency scroll page; edit one `CONFIG` block |
| `examples/aura/` | Pull apart: one generated photo, four layers, the page |
| `examples/camera/` | Assemble: one generated photo, seven layers, a camera that builds itself |

## Try the example

```bash
cd plugins/layer-scroll/examples && python3 -m http.server 8000
```

Open http://localhost:8000/aura/ or http://localhost:8000/camera/ and scroll.

## Getting layers

Both examples' layers come from the free Gemini app (Nano Banana 3), asked to split the image into named parts as full-size transparent PNGs. For the camera, the first body layer came back redrawn larger and moved; the checker failed it, and asking for that one layer again fixed it. Any tool that gives full-canvas layers works. The prompt is in `SKILL.md`.

## Make it yours

This plugin is a starting point, not a finished product. Fork it, copy it into your own project, or just ask Claude to change it for you. Some places to start:

| You want | Change |
|---|---|
| A different motion (slide in, spin, stagger) | The keyframes in the template's `CONFIG` block: `{ at, x, y, z, scale, rotate, rx, ry, opacity, blur, ease, motionBlur }` per layer |
| Parts that fly in and lock together | `fly(from, start, end, blur)` per layer, like `examples/camera`; give the parts nearly the same start and end so they come together at once |
| A softer or snappier scroll | `smoothing` in `CONFIG`: seconds the scene takes to catch up with the scroll (0 = none) |
| Part names that pop up | `CONFIG.labels`: a point, an offset and when to show it |
| More or fewer layers | Add or remove `CONFIG.layers` entries; the checker takes any number of layers |
| A longer or shorter scroll | `.scene { height: 420vh }` in the template |
| Your brand | `--ink`, `--accent`, `--paper`, the captions and the copy section |
| A stricter or looser layer check | `MAX_MEAN_DIFF`, `OFF_LEVEL` and `MAX_OFF_SHARE` at the top of `check_layers.py` |
| A different workflow | `SKILL.md` is plain English: edit the steps and Claude follows the new ones |
| A page that fills a phone screen | Not built yet: the stage is 16:9 and shows as a band on a phone. A portrait stage is a good first pull request |

Good first prompt after installing: "Use layer-scroll, but make the layers fly in from the sides one at a time."

Built something better? Open a pull request or share it with us. See [CONTRIBUTING](../../CONTRIBUTING.md).

## Changelog

- 0.3.0: fluid motion: each `fly()` flight is one unbroken move (0.2 stopped every part halfway), motion blur follows the part's speed, a smoother default ease with an `ease` choice per key, and `smoothing` so wheel scrolling glides. The camera example now snaps together in one flick of the wheel, every part at once. Fixes: labels and captions that run to the end of the scene stay fully visible, and the stage no longer adds a horizontal scrollbar where scrollbars take up space (Windows).
- 0.2.0: assemble mode: depth, tilt and motion blur keys, `fly()`, part labels, parts spin around their own centre; camera example.
- 0.1.0: pull-apart template, layer checker, AURA example.

## Tests

```bash
cd plugins/layer-scroll && uv run --no-project --with pillow --with numpy --with pytest pytest -q
```

## Licence

MIT (see the repo root). The example images and layers were generated with Google's Gemini app and are included for demonstration.
