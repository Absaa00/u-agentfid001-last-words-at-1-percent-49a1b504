#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes a single vivid line: a phone's last words as its battery hits 1%.
Deterministic, stdlib-only, no network.
"""
import os

LINE = (
    "1%. I survived 214 nights of your 3 a.m. alarm and a fall down "
    "12 stairs \u2014 tell the charger I died a legend, not a low battery."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
