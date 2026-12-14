"""A Hug You Can Dry With — write the bathroom-mirror note for this entry."""

import os
from pathlib import Path


NOTE = "I stole the extra towel you love—consider it a hug you can actually dry with."


def main() -> None:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
