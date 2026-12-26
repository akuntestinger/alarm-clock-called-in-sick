#!/usr/bin/env python3
"""Alarm clock excuse note entry for make.fun.

The clock itself owns the blame: after 214 straight mornings it
called in sick one minute before its 6:15 shift, arranged no cover,
and watched its owner sleep till 8:40. Writes that single excuse
line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "To whom it may concern: I, his 6:15 alarm, called in sick at 6:14 "
    "after 214 straight mornings, left no cover, and watched him sleep "
    "till 8:40."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
