# Idea: one balanced glass, every gram earning its place

## Ratio derivation

The recipe is built around 4g of ceremonial matcha for one glass:

- **Matcha : water = 4g : 40g (1:10).** Just enough water to whisk the
  sifted powder into a smooth, pourable concentrate. More water would thin
  the layer and dilute the drink once the ice melts; less leaves dry pockets
  that no amount of whisking fixes.
- **Matcha : milk = 4g : 150g (about 1:38).** Strong enough that the matcha
  still tastes like matcha through cold whole milk and melting ice, without
  turning grassy or astringent. 2g (a plain usucha dose) disappears in milk;
  6g+ bullies it.
- **Sweetener = 12g of 1:1 simple syrup**, i.e. about 6g of sugar in roughly
  200g of liquid — around 3%, lightly sweet. Syrup rather than granulated
  sugar because it dissolves instantly in cold milk; specifying "1:1" makes
  the sweetness reproducible instead of depending on the reader's syrup.
- **Ice = 100g**, listed because an iced drink needs it and its melt is part
  of the dilution budget, but kept to one plain line so it never competes
  with the four required ingredients. Total liquid is about 202g before melt,
  which with 100g of ice fills a 350–400ml glass.

## Why this temperature tip

The single tip is the water temperature: 80°C (176°F), never boiling.
Ceremonial matcha is shade-grown and amino-acid-rich; boiling water scorches
it into bitterness and dulls the green, which is the most common home mistake
and the hardest to undo. 80°C is hot enough to whisk smooth and release the
sweet, umami notes, and giving both °C and °F makes it followable anywhere.
A ratio tip (e.g. "keep matcha:milk near 1:38") was the alternative, but the
grams already encode the ratio — the temperature is the one thing the
ingredient list cannot show, so the tip spends its characters there. The
temperature also appears once in the ingredient line so the reader heats the
water correctly before reaching the tip.

## Structure and character budget

Gate: 1–500 characters including newlines. Target was 380–480; the final text
is 479 characters (verified by running `main.py`, which self-checks the
limit). The budget goes: title with serving size, five one-line ingredients
in the order they are used, three numbered steps (whisk → ice/milk/syrup →
layer), one tip. Numbering makes the whisking-then-layering order unambiguous,
and each step is a single action a home barista can do without guessing.
"Sift", "W motion", "20 seconds" and "slowly … over the ice" are the concrete
details that prevent lumps and a muddy, unlayered glass.

## Rejected drafts

- **Honey or agave as the sweetener**: flavourful, but it competes with
  ceremonial matcha and varies in sweetness; neutral 1:1 syrup is more
  accurate to reproduce.
- **Vanilla, salt, cream top, garnish**: extra ingredients the brief does not
  ask for; simplicity is judged, so they were cut.
- **60–70g of whisking water** (closer to usucha): easier to whisk, but the
  thinner concentrate sinks and mixes instead of layering, and the finished
  drink tastes washed out after ice melt.
- **Teaspoon equivalents** ("about 2 tsp"): the task is grams; spoon measures
  add characters and imprecision.
- **A second tip** (cold milk, big ice cubes, drink immediately): each is
  true, but the brief asks for one tip, and one sharp tip beats three vague
  ones.
- **"The Perfect" in the title**: cut during trimming (first draft was 509
  characters, over the gate); the serving size "(1 glass)" carries more
  usable information than the adjective.
