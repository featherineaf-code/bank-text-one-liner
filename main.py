"""2 A.M. Bank Text: One Liner.

Writes the bank account's 2 A.M. text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = (
    'It\'s 2:07 AM and you just spent $64.50 on a course called '
    '"Master Your Money." I have $9.87 left. Class is going great.'
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1-179 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 179
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
