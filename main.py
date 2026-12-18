"""The umbrella speaks: one funny line about vanishing in the rain."""

import os

FRAGMENTS = [
    "I didn't vanish, I defected ",
    "to the taxi driver you left me with: ",
    "he keeps me up front, ",
    "remembers me before it rains, ",
    "and has never flipped me inside out ",
    "in front of a bus stop.",
]


def excuse_text():
    return "".join(FRAGMENTS)


def choose_output_dir():
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        return preferred
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    target = os.path.join(choose_output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(excuse_text() + "\n")


if __name__ == "__main__":
    main()
