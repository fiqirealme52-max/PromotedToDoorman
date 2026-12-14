"""Write a single late-arrival excuse to the output file.

The excuse text is fixed; running the script only persists it.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I held the door for one person "
    "and got promoted to doorman for the next fourteen."
)
TARGET = Path("/output/entry.txt")


def save_entry() -> Path:
    """Persist the excuse, falling back beside this script if needed."""
    try:
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        TARGET.write_text(EXCUSE, encoding="utf-8")
        return TARGET
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(EXCUSE, encoding="utf-8")
        return fallback


if __name__ == "__main__":
    destination = save_entry()
    print(f"entry written to {destination}")
