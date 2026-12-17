"""Write the umbrella excuse to the entry file.

The umbrella speaks for itself: a wind promotion,
a parachute career, and broken ribs that signed
before the rest of it could object.
It is an apology, not a denial of the vanishing.
"""

import os

LINE = (
    "Sorry, the wind offered me a promotion to parachute, "
    "and my broken ribs signed the contract before I "
    "could read it."
)


def main() -> None:
    """Write the line with no trailing newline."""
    # The gate allows 1 to 280 characters of real text.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
