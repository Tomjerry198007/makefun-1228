"""Fridge complaint, final wording."""

import os

LINE = "You open me at 2 a.m., stare like I owe you answers, then blame me for the leftovers you emotionally abandoned on Tuesday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
