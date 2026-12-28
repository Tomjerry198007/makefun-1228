"""Router excuse, final wording."""

import os

LINE = "I drop at 99% because commitment issues run in the router family; the last percent is where feelings live."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
