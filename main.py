"""
This is a tiny entry for the make.fun competition.

The illustration asset entry.jpg (1024×1024 JPEG) depicts a proud orange tabby cat in a chef hat and green apron secretly running a Christmas bakery at night.
The cat has a paw on the oven timer dials and is pointing at a checked‑off order board.
Inside the ovens, gingerbread men and mince pies glow. Three mouse customers pay crumbs at a tiny side hatch.
The shop is CLOSED, with a snowy blue window, string lights and a wreath.

The program copies entry.jpg (located in the same directory as this script) to
```
    os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
```
Creating the output directory if it does not exist. The copy is deterministic: the same bytes are written on every run. If the asset is missing, the program exits with a clear error message and a non‑zero status.
"""

import os
import sys
import shutil
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    src = script_dir / "entry.jpg"
    if not src.is_file():
        sys.stderr.write(f"Error: asset 'entry.jpg' not found in {script_dir}\n")
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    try:
        shutil.copyfile(src, dst)
        # Verify copy integrity
        if dst.stat().st_size != src.stat().st_size:
            sys.stderr.write("Error: destination size differs from source size\n")
            return 1
    except Exception as exc:
        sys.stderr.write(f"Error copying file: {exc}\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
