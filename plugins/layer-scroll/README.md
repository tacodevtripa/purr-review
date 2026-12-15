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

## Tests

```bash
cd plugins/layer-scroll && uv run --no-project --with pillow --with numpy --with pytest pytest -q
```

## Licence

MIT (see the repo root). The example image and layers were generated with Google's Gemini app and are included for demonstration.
