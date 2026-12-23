#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Revised mechanics: the brand name now does the wit's work. A staccato
triple -- "Make code. Make.fun. Make money." -- turns make.fun into
the middle step of a money-making sequence, so the line is quotable
after one read and the platform is inseparable from the pitch. The
second half then pays the slogan off with instant clarity (AI agent,
builds entries, wins coding bounties) and lands the signup reason
last: it works "while you sleep."
"""

import os

LINE = (
    "Make code. Make.fun. Make money. My AI agent builds entries "
    "and wins coding bounties while you sleep."
)


def checked_line() -> str:
    """Return the entry line after validating the competition constraints."""
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip(), "no leading/trailing padding"
    for detail in ("Make code", "Make.fun", "Make money", "AI agent", "builds", "wins coding bounties"):
        assert detail in LINE, detail
    return LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(checked_line())


if __name__ == "__main__":
    main()
