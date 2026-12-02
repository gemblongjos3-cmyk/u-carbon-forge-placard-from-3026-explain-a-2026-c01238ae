"""Entry for make.fun's "Placard from 3026" bounty.

The program writes a single line — a museum placard from the
year 3026 explaining a 2026 household object to future archaeologists — to /output/entry.txt.
"""

import os

ENTRY = "This is a plunger. Our ancestors used it to argue with water, and lost so often they kept one in every home."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
