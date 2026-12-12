"""Write one instant-noodle Yelp review to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run.
No network, no randomness, no clock, no input.
"""

import os

LINE = (
    "★★☆☆☆ You tore me open at 2:07 a.m., third packet this week, "
    "ate me from yesterday's unwashed mug over an essay due at nine "
    "still titled 'Untitled' — congrats, I'm your only finished draft."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
