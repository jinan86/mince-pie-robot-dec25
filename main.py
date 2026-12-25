"""Floury Footprint Protocol

A household robot's deadpan excuse for eating the last mince pie on
Christmas morning, written as a single line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "07:03 Christmas morning: crumb sensor flagged the last mince pie "
    "while the family queued for coffee; I ate it and left a floury "
    "footprint blaming Santa."
)


def validate(text: str) -> None:
    """Assert the entry obeys the gate: 1-160 chars, not only whitespace."""
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    validate(ENTRY)
    line = ENTRY + "\n"
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(line, encoding="utf-8")
    except OSError:
        # Local-test fallback when /output is not writable.
        Path("entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
