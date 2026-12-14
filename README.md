# 7 Slots, 1 Filled Example, 0 Guesswork: A 116-Word Studio Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/banggipalok-coder/product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/banggipalok-coder/product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

## Entry (116 words, limit 120)

```text
FORMULA: Studio photo of [PRODUCT + material/color/size], [LIGHTING: 60cm softbox left 45deg, reflector right, no flash], [BACKGROUND: seamless matte #F7F3EC sweep], [CAMERA ANGLE: 30deg high three-quarter, centered, 15% margin], [LENS: 85mm f/8, focus front label], [SHADOW/PROPS: soft contact shadow; none or 1 scale coin], [STYLE: e-commerce hero, true color, square crop]. Negative: blur, glare, warped logo, extra objects, text.
EXAMPLE: Studio photo of 350ml matte sage ceramic mug, speckled glaze, cream interior, C-handle left, 60cm softbox left 45deg, reflector right, no flash, seamless matte #F7F3EC sweep, 30deg high three-quarter, centered, 15% margin, 85mm f/8, focus front label, soft contact shadow, no props, e-commerce hero, true color, square crop. Negative: blur, glare, warped logo, extra objects, text.
```

## Why this formula works

- **Practical:** every bracket is a decision a seller makes once and reuses for the whole catalogue; swap only the PRODUCT slot and the shoot stays consistent.
- **Specific:** slots carry concrete values, not adjectives — a 60cm softbox at 45deg with a reflector, a hex-coded sweep (#F7F3EC), a 30deg three-quarter angle with 15% margin, and an 85mm lens at f/8 focused on the front label.
- **Reusable:** the filled mug example proves the mapping slot by slot (size, material, colour, glaze, handle), and the SHADOW/PROPS slot includes the one honest exception sellers need: a single coin for scale, or no props at all. The negative prompt blocks the five failures that ruin small-product listings: blur, glare, warped logos, stray objects, and baked-in text.

## Run

```bash
python3 main.py
# or choose the output folder explicitly:
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

`main.py` (Python standard library only) validates the entry — word count, all 7 slot labels, slot-by-slot fills in the example, filler-word rejection, ASCII — writes `entry.txt` to the output folder with mode 0644, reads it back, compares it with the committed `entry.txt`, prints a summary, and exits 0 on PASS, 1 on FAIL.
