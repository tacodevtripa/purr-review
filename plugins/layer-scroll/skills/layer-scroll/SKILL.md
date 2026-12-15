---
name: layer-scroll
description: Build a scroll-animated product page from an image split into layers (background, text, product, props). Use when the user has layer PNGs from Nano Banana 3, Photoshop or any segmentation tool, or wants a "scroll animation", "exploded view" or "parallax product page" from one photo.
---

# layer-scroll

Turn one picture, split into full-canvas layers, into a page where the layers pull apart and come back together as you scroll. The output is one `index.html` plus the layer files: no build step, no dependencies.

## 1. Get the layers

Every layer must be the same size as the original, with transparent pixels around its object, at the object's exact original position.

- **Gemini app (free, tested with Nano Banana 3):** open a chat with the image and ask:
  > Split this image into separate layers: 1) the background, 2) the text, 3) the product, 4) the pedestal. Give me each layer as its own full-size PNG with a transparent background, every element at its exact original position and scale.

  Name the layers to match the picture. Download every image. For more than about four layers the Gemini app may return them over two replies; ask for the rest.
- **Gemini API:** the Nano Banana 3 docs describe splitting an image into 3 to 6 full-canvas PNG layers in one request. This plugin does not call it for you.
- **Any other tool** works if it gives full-canvas layers with transparency.

## 2. Check the layers

Run the checker with the original first, then the layers from bottom to top:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/skills/layer-scroll/scripts/check_layers.py original.jpg background.jpg text.png pedestal.png product.png
```

It needs Pillow and NumPy (`pip install pillow numpy`, or `uv run --with pillow --with numpy python ...`). It prints each layer's size, transparent share and bounding box, then stacks the layers and compares them with the original.

- `PASS`: the layers line up; go on.
- `FAIL: size`: a layer was cropped or resized; ask the tool again for full-size layers.
- `FAIL: no transparency`: an object layer came back flat; ask again for a transparent background.
- `FAIL: stack differs`: something moved, was redrawn at another size, or went missing. Look at each layer on its own, find the one that is off, and ask for that layer again: "Redo only the <part> layer: same size, same angle and exact same pixel position as in the original." Re-run the check.

Look at every layer yourself as well. The checker cannot see whether hidden parts (letters behind the product, for example) were filled in well.

## 3. Build the page

1. Copy `${CLAUDE_PLUGIN_ROOT}/skills/layer-scroll/template/index.html` into the user's project folder, and put the layers in `layers/` beside it.
2. Replace the placeholders: `{{TITLE}}`, `{{INK}}`, `{{ACCENT}}`, `{{PAPER}}` (colours picked from the image), `{{CAPTION_1}}`, `{{CAPTION_2}}`, `{{HEADLINE}}`, `{{BODY}}`, `{{CREDIT}}`.
3. Edit only the `CONFIG` block: one entry per layer, bottom to top, each with keyframes `{ at, x, y, scale, rotate, opacity }`. `at` is scroll progress from 0 to 1; `x` and `y` are percent of the stage.
   Pick one of two styles:
   - **Pull apart** (example `aura`): start (`at: 0`) and end (`at: 1`) with no offsets, so the page opens and closes on the original picture; hold the exploded pose between about 0.35 and 0.7. Move the background least, the hero product most.
   - **Assemble** (example `camera`): the page opens with the product in pieces and builds it as you scroll. Give each part `keys: fly(from, start, end, blur)`: it waits in the `from` pose and glides into place between `start` and `end` in one move. Fly the parts together: give them nearly the same start and end (a few hundredths apart, the biggest first) and a short `sceneHeight` (about 260vh), so the whole product snaps together in one flick of the wheel, under 2 seconds. Land them in the order the real thing goes together; bring the text in last. Set `perspective: 1400` to use depth (`z`) and tilt (`rx`, `ry`), and add `labels` that name each part as it lands (point them at the part itself, not at the centre of its box, which can fall outside a curved part).
   - Keep every part inside the frame: the stage clips anything outside it.
   - Parts spin and scale around their own centre automatically when the page is served over http; set `origin` on a layer to choose the point.
4. Serve the folder (`python3 -m http.server`) and open it. `window.layerScroll.at(0.5)` in the console jumps to the middle of the scroll.
5. Check the page at p = 0, 0.2, 0.5, 0.9 and the copy below, at a laptop size (1280x720) and a phone size. In assemble mode also check the moment each part lands, and scroll it with a mouse wheel: the motion must flow, with no part pausing mid-flight. Fix clipped parts, labels pointing at the wrong part, or captions over the product before handing it over.

## Adapting it

The template and keyframes are a base. When the user asks for something different (another motion, more layers, a vertical stage, a different reveal), change the template to fit: the `CONFIG` block, the `.scene` height, the stage aspect ratio, the captions. Keep the layer check and the visual check at the end.

## Examples

In the tacodevtripa/purr-review repo, `plugins/layer-scroll/examples/` holds two finished pages:

- `aura/`: pull apart. A headphone photo in four layers.
- `camera/`: assemble. A camera photo in seven layers (body, lens, hood, flash, strap, text, background) that builds itself as you scroll.
