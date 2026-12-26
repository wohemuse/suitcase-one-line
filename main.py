"""One Line From Your Suitcase After the Trip.

A program that writes one line spoken by a suitcase right after the
trip to /output/entry.txt (UTF-8, one line, 1-160 characters).
"""

import os

LINE = "I carried your 'just in case' for nine days, and you left me by the door for a week without even opening me."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
