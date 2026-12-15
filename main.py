"""One bathroom-mirror sticky note, picked from 15 variants for wit, warmth and voice.

Revision: variants file dropped from the repo so the entry is just the
note itself, gate-checked for the 1-140 character limit.
"""

import os

MAX_CHARS = 140
ENTRY = "Day 1 of telling you you're lovely until you believe me. This is day 214."


def entry_text() -> str:
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.endswith("day 214."), "the running count is the joke"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
