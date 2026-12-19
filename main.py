"""Write the houseplant's complaint text to entry.txt."""

import os

LINE = (
    "Day 7 without water: I've updated my will, the cactus gets everything, "
    "and he's been smug about it since Tuesday."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
