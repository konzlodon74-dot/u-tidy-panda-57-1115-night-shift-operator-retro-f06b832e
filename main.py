#!/usr/bin/env python3
"""Copy the Night Shift Operator mission-patch illustration to the output path.

The destination defaults to /output/entry.png and can be overridden with
the OUTPUT_PATH environment variable; parent directories are created.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
