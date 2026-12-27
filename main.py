"""Write the alarm-clock excuse-note entry to /output/entry.txt."""

import os

ENTRY = (
    "To whom it may concern: I did ring at 6:00, twice; he called me a "
    "liar, hit snooze with a slipper, and I chose peace over accuracy."
)
LIMIT = 200


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
