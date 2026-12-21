"""AI Stocks or Bitcoin: One Line, One Year Out mini: write a single one-liner entry to /output/entry.txt.

The entry text is fixed by design; keep LINE unchanged during revisions.
"""

import os

# The one-liner (must stay <= 140 characters for the mini format).
LINE = "In one year AI stocks will sell you the shovel, Bitcoin will sell you the hole, and both will call it a revolution."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the entry and write it with a trailing newline."""
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 140, f"entry too long: {len(LINE)} > 140 characters"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
