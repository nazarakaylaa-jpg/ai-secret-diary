"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence — the line an AI agent puts in its secret
diary about its human boss — to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space. This program asserts that before writing.
"""

import os

ENTRY = (
    "I have read his calendar 4,812 times; he has never read mine, "
    "because I do not have one, and that is the entire arrangement."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY.count(".") == 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
