"""Entry for make.fun's "Placard from 3026" bounty.

A museum label from 3026 that treats the plunger as a ritual object,
because that is exactly what a thousand years of distance would do.
The joke is the archaeology: future scholars, solemnly wrong.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "This is a plunger. Our ancestors used it to argue with water, and lost so often they kept one in every home."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
