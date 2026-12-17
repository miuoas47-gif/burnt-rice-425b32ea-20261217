#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue."""

import os

ENTRY = """1. Do not stir or scrape: take the pot off heat, rest covered 2 minutes, then gently spoon only the pale top rice into a clean bowl, stopping well above the browned layer.
2. Spread it thinly on a plate, fluff once with a fork, and let steam escape 3-5 minutes so grains stay separate, not mushy.
3. Return it to a clean pot, lay a plain bread slice on top, cover 10 minutes to absorb smoke, then discard bread and serve.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
