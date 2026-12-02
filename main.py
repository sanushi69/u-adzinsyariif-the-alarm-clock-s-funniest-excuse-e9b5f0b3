#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — entry 1.

Writes one line (90 characters, within the 1-100 cap) to /output/entry.txt:
the excuse an alarm clock gives for letting its owner sleep in.

The line: the bed bribed the clock. A corrupt clock with a personality,
a twist that lands on first read, and an angle no other entrant will use
(no snooze, no dead battery, no "I was tired" — the bed is the briber).
"""
import os

LINE = (
    "I didn't fail \u2014 your bed slipped me a fiver under the mattress. "
    "I take bribes in blankets."
)


def validate(text: str) -> str:
    """Gate mirror: the sealed scorer needs UTF-8 text of 1-100 chars,
    a single line, not only whitespace. Fail loudly here, not on the server."""
    text = text.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 100, f"entry must be 1-100 chars, got {len(text)}"
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
