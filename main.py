"""Entrypoint for the 5 Dec 2026 news-image entry.

Reads the pre-rendered front page (image.png) from this directory and
writes the exact bytes to /output/entry.png. Deterministic: same input
bytes produce the same output bytes on every run. No network, no
randomness, standard library only.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "image.png")
OUT = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(SRC, "rb") as src:
        data = src.read()
    with open(OUT, "wb") as dst:
        dst.write(data)


if __name__ == "__main__":
    main()
