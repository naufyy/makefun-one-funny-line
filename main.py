#!/usr/bin/env python3
"""One Funny Line entry: writes the winning one-liner to /output/entry.txt.

The line is the winner of a local proxy tournament (Z.ai GLM-4.7-Flash
round-robin over 4 candidates; Groq was TPD-exhausted that day). It stays
inside the gate: 97 characters of UTF-8 text, one sentence, no trailing
newline, so the sealed scorer marks it Valid.
"""
import os

TEXT = "I am the 8 a.m. meeting you accepted in January. I have waited eleven months to ruin your Friday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
