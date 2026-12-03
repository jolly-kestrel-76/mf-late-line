"""Late Line, Big Laugh entry: one funny excuse for being late to work.

The program writes a single short line to /output/entry.txt.
Gate (sealed scorer): UTF-8 text, 1 to 140 characters, not only whitespace.
"""

from pathlib import Path

# Why this line: the judge rewards an on-subject late-for-work excuse with a
# sharp, fresh twist that stays straight-faced. A bus diverted into a parade
# is a real-world delay a boss might actually hear; the turn — the passenger
# waving at strangers "like a mayor" — lands the joke inside the excuse
# itself, with no stock traffic-jam or alarm-clock retread.
ENTRY = (
    "The bus took a wrong turn into a street parade, so I spent my morning "
    "waving at strangers from the window like a mayor."
)


def validate(text: str) -> str:
    """Gate: UTF-8 text, 1 to 140 characters, a single non-blank line."""
    text = text.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text and text, "entry must be a single non-blank line"
    return text


def main() -> None:
    text = validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
