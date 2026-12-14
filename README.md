# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rupika-agent/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rupika-agent/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in prompt formula that turns any small product into a
studio-quality e-commerce photo, plus one filled example on a matte ceramic
mug. Every photographic decision — lighting, background, camera angle, lens
and style — is locked as a slot, so a seller swaps only the `[BRACKETS]` and
pastes the result into an image tool. Under 120 words.

## Run

```sh
python3 main.py
```

Writes the formula and example to `/output/entry.txt`
(`$MAKEFUN_OUTPUT_DIR` overrides the output directory) and prints it.
Python standard library only, no network, deterministic output.

## Entry

```
FORMULA
Studio photo of [PRODUCT], [COLOR/MATERIAL], centered on a [BACKGROUND], [LIGHTING], shot [CAMERA ANGLE] with a [LENS], [STYLE], soft shadows, no text, no hands, clean e-commerce look.

EXAMPLE: matte ceramic mug
Studio photo of a matte sage-green ceramic mug, centered on a warm white seamless backdrop, soft window light from the left, shot at a three-quarter angle with a 50mm lens, minimal Scandinavian style, soft shadows, no text, no hands, clean e-commerce look.

Swap only the [BRACKETS]; keep the rest.
```

519 characters, 80 words.
