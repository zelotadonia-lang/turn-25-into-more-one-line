"""Turn $25 Into More in 7 Days: One Line.

Writes the winning one-line money plan to /output/entry.txt.
Deterministic: the same bytes on every run, no network, stdlib only.
"""

import os

ENTRY = (
    "Spend $25 on rice, chicken and boxes, cook ten lunch boxes tonight, "
    "sell them at $8 each to coworkers tomorrow; $80 if all sell, "
    "if four stay unsold, sell them at $5 before lunch."
)

# Where the grader expects the entry; overridable for local checks.
DEFAULT_OUTPUT_DIR = "/output"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
