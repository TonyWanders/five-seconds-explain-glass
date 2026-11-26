#!/usr/bin/env python3
"""Five Seconds to Explain the Glass, make.fun entry.

Prints the single sentence a house cat would say in its own defence
in the five seconds after sweeping a glass off the table. At most
200 characters, in the cat's own voice. No apology and no confession,
just the most convincing case a cat can make for itself.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = "I gave that glass three warnings about sitting in my sunbeam, and gravity has now ruled in my favour."


def resolve_output_path() -> str:
    """First argument wins, then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def write_entry(path: str, text: str) -> None:
    """Create the output directory and write the entry text to path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    write_entry(resolve_output_path(), ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
