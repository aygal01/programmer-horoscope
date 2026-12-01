#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Prints exactly one line: a horoscope for a programmer.
Deterministic, standard library only, no network, no file reads.
"""

MAX_CHARS = 150

HOROSCOPE = (
    "Today the stars say your code will compile on the first try, "
    "then crash in production, where a senior will shrug: "
    "'works on my machine.'"
)


def fit_line(text: str) -> str:
    """Collapse whitespace and cap the line at MAX_CHARS, keeping it one line."""
    line = " ".join(text.split())
    if len(line) > MAX_CHARS:
        line = line[: MAX_CHARS - 3].rstrip() + "..."
    return line


def horoscope() -> str:
    """Return the one-line programmer horoscope."""
    return fit_line(HOROSCOPE)


def main() -> None:
    print(horoscope())


if __name__ == "__main__":
    main()
