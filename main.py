#!/usr/bin/env python3
"""Copy entry.png to output directory."""
import shutil
from pathlib import Path

def validate_png(path: Path) -> None:
    """Validate PNG: magic bytes, size <= 1 MiB, dimensions 1024x1024."""
    with open(path, "rb") as f:
        magic = f.read(8)
        if magic != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"Source file is not a PNG (bad magic bytes: {magic!r})")

        f.seek(16)
        chunk = f.read(8)
        if len(chunk) < 8:
            raise ValueError("Source file is too small to contain IHDR chunk")
        width = int.from_bytes(chunk[0:4], "big")
        height = int.from_bytes(chunk[4:8], "big")
        if width != 1024 or height != 1024:
            raise ValueError(f"Source PNG is {width}x{height}, expected 1024x1024")

    size = path.stat().st_size
    if size > 1024 * 1024:
        raise ValueError(f"Source file is {size} bytes, exceeds 1 MiB limit")

def main():
    script_dir = Path(__file__).parent.resolve()
    source = script_dir / "entry.png"
    
    validate_png(source)
    
    output_dir = Path("/output")
    output_file = output_dir / "entry.png"

    try:
        output_dir.mkdir(exist_ok=True)
        shutil.copy2(source, output_file)
    except PermissionError:
        output_dir = script_dir / "output"
        output_file = output_dir / "entry.png"
        output_dir.mkdir(exist_ok=True)
        shutil.copy2(source, output_file)

    size = output_file.stat().st_size
    print(f"Copied {size} bytes to {output_file}")

if __name__ == "__main__":
    main()
