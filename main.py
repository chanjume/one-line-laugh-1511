#!/usr/bin/env python3
"""One Line, One Laugh - writes a single funny line to entry.txt.

The joke: a named person, a precise time, one concrete object, and a
twist that cannot be undone - the copier prints the one document she
never asked for.
"""

import os

LINE = (
    "At 9:04 a.m., Mrs. Delgado asked the copier for one lunch menu "
    "- it printed her resignation letter instead."
)
assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
