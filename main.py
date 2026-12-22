#!/usr/bin/env python3
"""Write one original mosquito one-liner to the make.fun output directory."""

import os


LINE = (
    "At 3:07 a.m. by the laundry chair, your left ankle escaped "
    "the blanket; I bit it, left a receipt."
)


def main() -> None:
    # Gate guard: the entry must stay a single line of 1-100 characters.
    assert 1 <= len(LINE) <= 100 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
