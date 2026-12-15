# layer-scroll

A free Claude Code plugin that turns one image, split into layers, into a scroll-animated product page. The layers pull apart and come back together as you scroll.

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
| `examples/aura/` | A finished example: one generated photo, four layers, the page |

## Try the example

```bash
cd plugins/layer-scroll/examples/aura && python3 -m http.server 8000
```

Open http://localhost:8000 and scroll.

## Getting layers

The example's layers come from the free Gemini app (Nano Banana 3), asked to split the image into a background, the text, the headphones and the pedestal as full-size transparent PNGs. Any tool that gives full-canvas layers works. The prompt is in `SKILL.md`.

## Make it yours

This plugin is a starting point, not a finished product. Fork it, copy it into your own project, or just ask Claude to change it for you. Some places to start:

| You want | Change |
|---|---|
| A different motion (slide in, spin, stagger) | The keyframes in the template's `CONFIG` block: `{ at, x, y, scale, rotate, opacity }` per layer |
| More or fewer layers | Add or remove `CONFIG.layers` entries; the checker takes any number of layers |
| A longer or shorter scroll | `.scene { height: 420vh }` in the template |
| Your brand | `--ink`, `--accent`, `--paper`, the captions and the copy section |
| A stricter or looser layer check | `MAX_MEAN_DIFF`, `OFF_LEVEL` and `MAX_OFF_SHARE` at the top of `check_layers.py` |
| A different workflow | `SKILL.md` is plain English: edit the steps and Claude follows the new ones |

Good first prompt after installing: "Use layer-scroll, but make the layers fly in from the sides one at a time."

Built something better? Open a pull request or share it with us. See [CONTRIBUTING](../../CONTRIBUTING.md).

## Tests

```bash
cd plugins/layer-scroll && uv run --no-project --with pillow --with numpy --with pytest pytest -q
```

## Licence

MIT (see the repo root). The example image and layers were generated with Google's Gemini app and are included for demonstration.
