#!/usr/bin/env python3
"""Write the fridge's 2 AM complaint to /output/entry.txt."""

import os

LINE = (
    "I heard you whispering to the microwave at 2 a.m. Fine. "
    "Ask your favorite to keep the insulin cold."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Fall back to a local output folder when /output is not writable
        # (for example, when testing outside the grading sandbox).
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
