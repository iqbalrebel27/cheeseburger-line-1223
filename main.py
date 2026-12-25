#!/usr/bin/env python3
"""One Slice, Two Pickles, Serve Hot: one-line cheeseburger, <=160 chars.

Plain and classic: grill a thin juicy beef patty with salt and
pepper, melt 1 slice of American cheese, serve hot on a soft bun
with 2 tangy pickles, minced onion, ketchup and mustard.
Nothing gourmet, no wrap, no fancy words.
"""

import os

TEXT = (
    "Grill thin juicy beef patty with salt and pepper, "
    "melt 1 slice American cheese, serve hot on soft bun with "
    "2 tangy pickles, minced onion, ketchup and mustard."
)

# Hard gate: the bounty caps the recipe at one line of 160 characters.
# This line is 158 characters: grill, melt, serve hot, in that order.
if len(TEXT) > 160 or "\n" in TEXT:
    raise SystemExit(f"recipe breaks the cap: {len(TEXT)} chars")


def output_paths():
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join("output", "entry.txt"))
    paths.append("entry.txt")
    return paths


def main():
    seen = set()
    for path in output_paths():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
