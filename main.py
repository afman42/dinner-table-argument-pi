"""Write the dinner-table argument entry."""

import os
from pathlib import Path


ENTRY = "Instant mashed potatoes beat homemade; lumps aren't a family heirloom."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
