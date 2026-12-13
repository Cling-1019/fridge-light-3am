#!/usr/bin/env python3
"""Writes one line: the fridge light at 3 a.m., naming leftover, excuse, blame."""
import os

LINE = "3 a.m., again: that's your sister's tiramisu, 'just straightening the shelf' — she'll blame the light at breakfast, but we both know who licked the spoon."

assert 1 <= len(LINE) <= 160 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
