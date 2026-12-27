#!/usr/bin/env python3
"""Write a one-line excuse for replying late."""

from pathlib import Path

EXCUSE = (
    "Sorry — I opened this, nodded thoughtfully like we were in the "
    "same room, and forgot the nod wasn't a reply."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
