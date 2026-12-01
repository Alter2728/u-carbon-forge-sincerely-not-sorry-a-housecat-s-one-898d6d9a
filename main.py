"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the housecat's one-line apology to /output/entry.txt.
The cat is not sorry: the coffee was in the sunbeam, so gravity
did what gravity does.
"""

from pathlib import Path

APOLOGY = "Sorry, but you left a full coffee beside my sunbeam,"
BLAME = "so gravity simply returned it to the keyboard."
LINE = f"{APOLOGY} {BLAME}"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
