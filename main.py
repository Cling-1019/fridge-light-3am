#!/usr/bin/env python3
"""Writes one line: the fridge light at 3 a.m., naming leftover, excuse, blame."""
import os

LINE = "3 a.m., again: that's your sister's tiramisu, 'just straightening the shelf' — she'll blame the light at breakfast, but we both know who licked the spoon."

assert 1 <= len(LINE) <= 160 and "\n" not in LINE

def fridge_light_testifies():
    # The light saw everything; this is its sworn statement.
    os.makedirs("/output", exist_ok=True)
    testimony_path = "/output/entry.txt"
    with open(testimony_path, "w", encoding="utf-8") as testimony:
        testimony.write(LINE)
    print(f"fridge light testimony recorded ({len(LINE)} chars)")

def main():
    fridge_light_testifies()

if __name__ == "__main__":
    main()
