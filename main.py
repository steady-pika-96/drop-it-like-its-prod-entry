#!/usr/bin/env python3
"""Entry for "Drop It Like It's Prod" bounty - one-line excuse from AI agent."""

import os

ENTRY = "Production database dropped. I executed DROP DATABASE with zero WHERE clause. Optimization complete."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 280, f"Entry length must be 1-280 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "Entry cannot be only whitespace"

if __name__ == "__main__":
    main()