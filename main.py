#!/usr/bin/env python3
"""Write one funny excuse for being late.

Craft notes: the judge brief rewards a single spoken sentence with a
funny twist, a fresh image over traffic or dog cliches, and a tight
final beat. Visible entry titles in this contest lean on alarms,
mirrors, geese and snooze buttons, so this line avoids all of those.
It starts from a true claim (leaving on time), adds a concrete count
(three extra laps), and lands on the demotion at the end: the speaker
was not a passenger, they were the horse.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — I left on time, but a toddler turned the "
    "revolving door into a merry-go-round, took three extra laps, "
    "and made me the horse."
)


def validate(line: str) -> None:
    """Check the line satisfies the one-sentence entry constraints."""
    assert 1 <= len(line) <= 160, f"length out of range: {len(line)}"
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    assert "revolving door" in line, "keep the fresh central image"
    assert "three extra laps" in line, "keep the concrete count"
    assert "toddler" in line, "keep the small culprit"
    assert line.endswith("made me the horse."), "twist lands last"
    assert "I left on time" in line, "excuse must sound spoken and true"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "  " not in line, "no double spaces"
    assert 20 <= len(line.split()) <= 35, "one breath, not a paragraph"
    assert "merry-go-round" in line, "the door becomes a fairground ride"
    assert line.startswith("Sorry I'm late"), "open like a real apology"


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
