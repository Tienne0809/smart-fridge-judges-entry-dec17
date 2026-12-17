#!/usr/bin/env python3
"""What a smart fridge posts to the family group chat at 2 AM.

Writes one sentence to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "Family, fourth 2 AM opening: he's back in my cold glow, staring "
    "at the cheesecake—someone ask the cheesecake if they're exclusive."
)

assert 1 <= len(LINE) <= 180, "entry must be 1 to 180 characters"
assert "\n" not in LINE, "entry must be one line"
assert LINE.strip(), "entry must not be only whitespace"


def main() -> None:
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue
        print(f"wrote {len(LINE)} chars to {target}")
        return
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
