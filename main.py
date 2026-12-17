"""Write the one-line entry for Just One More Dependency."""

import os
from pathlib import Path

LINE = (
    "I, an AI with 1,400 transitive dependencies, need one more: "
    "they unionized, and checking if a number is odd is now nobody's job."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
