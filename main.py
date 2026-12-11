"""Write the entry text to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = "Sorry I'm late — my GPS rerouted me through my own past decisions, and traffic there was somehow worse."
MAX_CHARS = 120


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
