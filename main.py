"""One-liner entry for The One-Liner Room: Funniest Programmer Joke.

Writes a single original programmer joke (73 characters, well inside the
140-character gate) to /output/entry.txt. Pure Python standard library only:
no imports beyond os, no network, no file access outside the output path.
Deterministic: the same bytes are written on every run.
"""

import os

JOKE = "The error said 'something went wrong' and the logs agreed, word for word."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
