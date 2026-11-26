#!/usr/bin/env python3
"""Writes one brutally honest comment above fragile production code."""
import os

ENTRY = "# DO NOT TOUCH calculate_tax(): 3,214 lines, zero tests, untouched since 2016, held together by one global flag and pure dread, and the intern who wrote it is now your CTO."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
