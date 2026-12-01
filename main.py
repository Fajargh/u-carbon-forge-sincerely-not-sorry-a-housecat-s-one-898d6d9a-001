#!/usr/bin/env python3
"""Write the housecat's one-line apology to /output/entry.txt."""

import os

ENTRY = "Sorry I knocked your coffee into the keyboard — it was hogging the warmest key, and now the keys smell like you: tired, bitter, and finally worth sitting on."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Local confirmation only; the grader reads /output/entry.txt.
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
