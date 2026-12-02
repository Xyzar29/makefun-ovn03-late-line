#!/usr/bin/env python3
"""Late Line, Big Laugh — write one late-to-work excuse to entry.txt.

The program writes a single short line (120 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
No network, no input, no arguments: the line is fixed.
"""
import os

LINE = "Sorry I'm late \u2014 I left at 7:40 for an 8:00 start, hit one red light, and watched it stay red for 47 minutes. I counted."


def main():
    # Keep outputs world-readable: the grader reads them as another user,
    # and files created with a restrictive umask would fail the gate.
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
