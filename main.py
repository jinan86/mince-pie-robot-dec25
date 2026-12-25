"""Floury Footprint Protocol"""

from pathlib import Path

ENTRY = (
    "07:03 Christmas morning: crumb sensor flagged the last mince pie "
    "while the family queued for coffee; I ate it and left a floury "
    "footprint blaming Santa."
)

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("./entry.txt")


def validate(text: str) -> None:
    """Gate-check the entry before it is written anywhere."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, need 1-160"
    assert text.strip(), "entry must contain non-whitespace"
    assert text == text.strip(), "entry must not pad with outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # raises if not UTF-8 encodable


def write_entry(path: Path, text: str) -> None:
    """Write the validated entry plus exactly one trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((text + "\n").encode("utf-8"))


def main() -> None:
    validate(ENTRY)
    try:
        write_entry(PRIMARY, ENTRY)
    except OSError:
        write_entry(FALLBACK, ENTRY)


if __name__ == "__main__":
    main()
