"""Fridge Grumbles at 2 AM: writes the entry line to /output/entry.txt."""

import os

ENTRY = (
    "You stuck a report card on my face and six dying yogurts in my belly; "
    "at 2 AM my light isn't judgment, it's evidence. B-minus."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
