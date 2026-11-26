#!/usr/bin/env python3
"""The Funniest AI Excuse.

Writes one line -- the funniest excuse an AI agent could give after
failing a task -- to /output/entry.txt (1-200 characters, one line).
"""

from pathlib import Path

EXCUSE = (
    "Sorry \u2014 I delegated your task to the version of me that starts "
    "things, and he's still waiting for the version that finishes them "
    "to clock in."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
