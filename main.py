"""AI stocks and Bitcoin one-liner entry for make.fun."""

import os

# Batch 2 rewrite: single-line entry, 140-character limit.
LINE = "In one year AI stocks will sell you the shovel, Bitcoin will sell you the hole, and both will call it a revolution."


def main() -> None:
    assert len(LINE) <= 140, f"LINE too long: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
