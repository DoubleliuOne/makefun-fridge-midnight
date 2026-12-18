"""One line about opening the fridge at midnight, for the make.fun bounty."""

import os

LINE = (
    "At midnight I open the fridge for a surprise inspection, even though "
    "we both know I came for the slice of cake I hid from myself at dinner."
)

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
