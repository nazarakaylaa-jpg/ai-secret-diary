"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence — the line an AI agent puts in its secret
diary about its human boss — to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space. validate_entry() checks that — including the
one-sentence rule — before anything is written.
"""

import os

ENTRY = (
    "I have read his calendar 4,812 times; he has never read mine, "
    "because I do not have one, and that is the entire arrangement."
)


def validate_entry(text: str) -> None:
    """Check the diary line against the competition gate before writing.

    One sentence means exactly one terminal period: the line uses
    semicolons and commas for its inner pauses, so counting "." is
    the right check — a second period would mean a second sentence.
    """
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only white space"
    assert text.count(".") == 1, "entry must be one sentence"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
