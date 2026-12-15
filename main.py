#!/usr/bin/env python3
"""Write one 3am fridge text to a file.

The output path defaults to /output/entry.txt; an optional first
argument overrides it for local testing. The line is fixed and well
under the 160-character gate, so every run produces byte-identical
output: one short text from a fridge that has been watching the
kitchen after midnight and has money riding on the outcome.
"""
import os
import sys

LINE = (
    "3am. Condiments are taking bets on the cake. "
    "I bet on you coming back. Don't embarrass me."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
