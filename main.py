"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

import os

LINE = (
    "I didn't vanish, I defected to the taxi driver you left me with: "
    "he keeps me up front, remembers me before it rains, and has never "
    "flipped me inside out in front of a bus stop."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
