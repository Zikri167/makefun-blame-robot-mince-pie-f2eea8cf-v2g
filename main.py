#!/usr/bin/env python3
"""Write the robot's one-line Christmas-morning excuse to a text file.

The whole entry is a single fixed sentence, so this module is intentionally
tiny: it holds that sentence, checks that it still fits the allowed length,
and writes it out with a trailing newline. Nothing here depends on the time,
the network, or any input from the person running it, which means repeated
runs always produce exactly the same file.
"""

from pathlib import Path

LINE = (
    "Santa left 40ml sherry, an 11cm carrot, one mince pie at 03:02. "
    "Kids due 06:30, so I ate it and forged his thank-you note, soot on my gripper."
)


def main() -> None:
    # Guard the length before writing anything. The entry only counts if it
    # stays within the permitted range, so failing loudly here is better
    # than silently producing a file that would be rejected later. Checking
    # the lower bound as well catches the sentence being emptied by mistake.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    # Prefer the dedicated output directory when the runner provides one,
    # and fall back to the current folder otherwise. That fallback keeps the
    # script pleasant to test by hand, while the preferred path is where an
    # automated checker will look for the result.
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("entry.txt")
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
