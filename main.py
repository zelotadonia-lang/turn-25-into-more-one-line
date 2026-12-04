"""Write the rev2 one-line money plan to /output/entry.txt.

The entry text is fixed: it won the blind-judge tournament for this
bounty, so the program stores it verbatim and writes it out unchanged.
"""

from pathlib import Path

ENTRY = (
    "Spend $18 on a squeegee, bucket and soap, wash shop windows at $12 "
    "each tomorrow; three a day pays $180 a week, if a shop says no, wash "
    "its door glass free and come back Tuesday."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"
OUTPUT_FILE = OUTPUT_DIR / OUTPUT_FILENAME


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
