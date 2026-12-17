# Iced Matcha Latte in Grams

[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/WaterRainCat/iced-matcha-latte-grams/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/WaterRainCat/iced-matcha-latte-grams/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

A short, simple iced matcha latte recipe written entirely in grams —
ceremonial matcha, water, milk and sweetener, with whisking and layering
steps and one temperature tip. Built for the make.fun bounty
"The Perfect Iced Matcha Latte in Grams". The reasoning behind the ratios
is in [IDEA.md](IDEA.md).

## The recipe

> Iced Matcha Latte (1 glass)
> 4g ceremonial matcha
> 40g water, 80°C (176°F)
> 150g cold whole milk
> 12g simple syrup (1:1)
> 100g ice
>
> 1. Sift matcha into a bowl. Add water; whisk briskly in a W motion for 20 seconds, until smooth and frothy, with no lumps.
> 2. Put the ice in a glass. Pour in the milk and syrup; stir once.
> 3. Slowly pour the matcha over the ice so it layers on top. Stir before drinking.
>
> Tip: 80°C, never boiling: hotter water makes ceremonial matcha bitter and dull.

## Run

```sh
python3 main.py
```

Writes the recipe (479 characters, UTF-8) to `/output/entry.txt`.
Set `OUTPUT_PATH` to write somewhere else:

```sh
OUTPUT_PATH=/tmp/matcha.txt python3 main.py
```

`main.py` self-checks before writing: the text must be non-empty, valid
UTF-8 and at most 500 characters, matching the bounty gate.
