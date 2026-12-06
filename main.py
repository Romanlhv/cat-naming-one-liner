# session revision
# second revision
from pathlib import Path
import os

ENTRY = (
    "Lugnut — a mechanic pulled him out of my wheel well coated in "
    "brake dust, missing half an ear, purring louder than the impact wrench."
)


def write_entry(out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert text and not text.isspace(), "Entry must not be empty"
    assert "\n" not in text and "\r" not in text, "Entry must be a single line"
    assert 1 <= len(text) <= 280, f"Entry length {len(text)} out of bounds"
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    return target


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    write_entry(out_dir)


if __name__ == "__main__":
    main()
