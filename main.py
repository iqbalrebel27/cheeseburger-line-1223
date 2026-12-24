#!/usr/bin/env python3
"""Steam It Pillowy, Wrap It Steamy: one-line cheeseburger, <=160 chars.

Pillowy steamed soft bun, thin beef sizzling juicy with salt and
pepper, gooey American cheese draped over it, 2 tangy pickles,
minced onion, ketchup, mustard, wrapped steamy. Nothing gourmet.
"""

import os

TEXT = (
    "Steam soft bun pillowy, smash thin beef sizzling juicy, "
    "salt, pepper, drape gooey American cheese, 2 tangy pickles, "
    "minced onion, ketchup, mustard; wrap steamy."
)

# Hard gate: the bounty caps the recipe at one line of 160 characters.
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
