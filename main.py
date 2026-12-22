#!/usr/bin/env python3
"""Write the strangest gift tag entry line to entry.txt."""

import os
from pathlib import Path

LINE = "To: The new baby. From: The old baby. I've made peace with the crib, but not with you."


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def write_entry(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    return entry_path


def main() -> None:
    write_entry(resolve_output_dir())
    print(LINE)


if __name__ == "__main__":
    main()
