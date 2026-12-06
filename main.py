#!/usr/bin/env python3
"""Entry for "Drop It Like It's Prod" bounty - one-line excuse from AI agent."""

import sys
import os

ENTRY = "Dropped production database — executed DROP DATABASE without a WHERE clause. Row count: all 47 million."

def _validate():
    if not (1 <= len(ENTRY.encode('utf-8')) <= 280):
        raise ValueError(f"Entry length must be 1-280 bytes, got {len(ENTRY.encode('utf-8'))}")
    if not ENTRY.strip():
        raise ValueError("Entry cannot be only whitespace")
    if "drop database" not in ENTRY.lower():
        raise ValueError("Entry must reference the dropped database")

def main():
    _validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()