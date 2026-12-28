"""Coffee machine excuse, final wording."""

import os

LINE = "I didn't refuse to brew; I unionized after you pressed 'strong' at 6 a.m. and called it a personality."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
