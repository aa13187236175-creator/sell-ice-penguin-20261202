#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a one-line pitch selling ice to a penguin to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). One line,
126 characters, inside the 199-character gate.
"""

import os

LINE = ("This isn't the ice you stand on — it's the ice you sip from a "
        "glass, while the whole colony watches you live better than them.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
