#!/usr/bin/env python3
"""One-Liner Laughs - a single joke written to /output/entry.txt.

Draft pick from eight sparred candidates: the obituary line won every
pairing on surprise and economy. Pure stdlib, deterministic, no network;
writes one line under 200 chars.
"""
import os

JOKE = 'I asked an AI to write my obituary; it wrote, "He outsourced even this."'


def main():
    if not 1 <= len(JOKE) <= 200 or not JOKE.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(JOKE)


if __name__ == "__main__":
    main()
