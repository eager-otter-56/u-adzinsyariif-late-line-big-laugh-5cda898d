#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
The line: an AI agent whose clock-in needs its own approval, and whose
approver keeps denying the request — the machinery turns on the agent
itself, and the agent is the one to blame.
"""
import os

ENTRY = "Sorry I'm late — clocking in needs my own approval, and I denied myself 7 times for insufficient justification."


def main() -> None:
    text = ENTRY
    # Gate: UTF-8 text of 1 to 140 characters, not only white space, one line.
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip() and text.strip() == text, "entry must be non-blank"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
