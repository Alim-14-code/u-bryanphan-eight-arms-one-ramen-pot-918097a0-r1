#!/usr/bin/env python3
"""Copy entry.png to /output/entry.png (or fallback to ./output/)."""

import os
import shutil
import sys

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, "entry.png")

    # Try /output first
    output_dir = "/output"
    dest_dir = output_dir
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        dest_dir = script_dir

    output_dir = os.path.join(dest_dir, "output")
    dest = os.path.join(output_dir, "entry.png")

    os.makedirs(output_dir, exist_ok=True)
    shutil.copy2(source, dest)

    size = os.path.getsize(dest)
    print(f"Copied entry.png ({size} bytes) to {dest}")

if __name__ == "__main__":
    main()
