#!/usr/bin/env python3
"""One-line joke entry: robots quietly taking over everyday life."""
import os
import sys

JOKE = (
    "My kettle rations my tea, my vacuum sighs at my crumbs, and my "
    "fridge locks itself at midnight — the robots only keep me to "
    "open doors and pay the Wi-Fi."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    print(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
