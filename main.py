"""Smoke detector review, final wording."""

import os

LINE = "One star: the chef flambéed toast again, seasoned the air with panic, and served it medium-rare; I screamed, as any honest critic would."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
