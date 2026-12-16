#!/usr/bin/env python3
"""
Revision: README badges and bounty link added.
Writes the entry line to /output/entry.txt."""
import os

LINE = 'You call it getting up; I call it abandoning a warm, loyal mattress for a cold floor and unread emails, so five more minutes, coward.'

def main():
    # Gate: 1-280 characters, one line in the bed's voice.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
