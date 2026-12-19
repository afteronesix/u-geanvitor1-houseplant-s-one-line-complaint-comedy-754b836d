"""Write the houseplant's complaint text to entry.txt.

Voice choice: the neglected houseplant as a diarist making end-of-life
arrangements — updating its will by day 7 escalates a watering lapse
into melodrama, and the smug cactus inheriting everything gives the
complaint a rival and a final sting in one line.
"""

import os

LINE = (
    "Day 7 without water: I've updated my will, the cactus gets everything, "
    "and he's been smug about it since Tuesday."
)


def main():
    # Guard the one-line gate: non-empty, single line, within length.
    assert 0 < len(LINE) <= 200 and "\n" not in LINE, "entry must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
