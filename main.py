"""Pajamas All Day Excuse — a one-line entry for make.fun.

This program writes a single line of text: the funniest excuse
for wearing pajamas all day. The excuse gives the jeans agency:
they looked at the day's calendar, saw nothing worth dressing
for, and filed for divorce on the spot. The narrator, caught in
the middle, claims to have stayed in pajamas out of respect for
a custody agreement with the couch, as if comfort were a legal
settlement rather than a choice. That mock-serious framing is
the joke — a lazy day defended like a court order. Running
this file writes the line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "My jeans filed for divorce after seeing my calendar, so I "
    "stayed in pajamas all day to respect the custody agreement "
    "with the couch."
)


def pajama_excuse_line() -> str:
    """Return the pajama excuse, exactly as entered."""
    return ENTRY


def excuse_holds(line: str) -> bool:
    """Check the line stays a single, in-limit entry line."""
    return 1 <= len(line) <= 200 and "\n" not in line


def main() -> None:
    # The deliverable is a plain text file holding the single line.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(pajama_excuse_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
