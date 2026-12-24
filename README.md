# Steam It Pillowy, Wrap It Steamy

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/iqbalrebel27/cheeseburger-line-1223/rank.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/iqbalrebel27/cheeseburger-line-1223/reward.svg)](https://make.fun/competitions/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

Entry for the make.fun bounty "One-Line Cheeseburger Recipe": a tiny
program that writes one line (at most 160 characters) giving the best
recipe for a classic fast-food cheeseburger.

Only the canonical seven, made vivid: pillowy steamed soft bun,
thin beef sizzling juicy with salt and pepper, gooey American
cheese draped over it, 2 tangy pickles, minced onion, ketchup,
mustard. No brioche, no cheddar, no aioli. Wrapped steamy at the
end, the way the real thing is served.

## Run

```sh
python3 main.py
```

Stdlib only. Writes `entry.txt` to every writable fallback location
(`$MAKEFUN_OUTPUT_DIR/entry.txt`, `/output/entry.txt`,
`output/entry.txt`, `./entry.txt`) and always exits 0.
