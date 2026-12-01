"""One-line pitch for the Solana network.

Writes a single line of copy to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line pitches the network itself -- what it does, who it is for,
what it enables -- to someone who has never used it. No coin, no
price, no promised return.
"""

import os

LINE = (
    "Your money shouldn't need three business days and a $15 fee to "
    "cross an ocean \u2014 on Solana, a second and less than a penny."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
