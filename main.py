#!/usr/bin/env python3
"""
Revision: README badges and bounty link added.
Writes the entry line to /output/entry.txt."""
import os

LINE = 'You call it getting up; I call it abandoning a warm, loyal mattress for a cold floor and unread emails, so five more minutes, coward.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
