"""Calendar excuse, final wording."""

import os

LINE = "Sorry I'm late; my calendar invited me to a meeting called 'leave now' and I snoozed it like an alarm with a title."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
