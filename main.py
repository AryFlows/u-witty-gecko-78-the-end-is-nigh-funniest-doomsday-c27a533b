"""One-line doomsday prediction for a make.fun bounty entry.

Writes the prediction to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output) as UTF-8 text with a trailing newline.
"""

import os

ENTRY_LINE = (
    "The world ends at 2:30 a.m. on Sunday, March 14, 2027, in the hour "
    "daylight saving deletes, when Earth is marked a no-show and its "
    "slot goes to Mars."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
