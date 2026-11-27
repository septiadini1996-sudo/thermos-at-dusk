"""Writes one short text to /output/entry.txt.

A borrowed thermos, returned at dusk: washed, its dent smoothed,
filled with ginger tea, still warm. Gratitude in objects, not words.
"""

import os

TEXT = """The thermos comes back at dusk.

Washed clean. The little dent by the lid pressed smooth again. Filled to
the brim with ginger tea, still warm through the steel — the cap screwed
on the way I like it, tight, the rubber ring seated true.

No note. Just the weight of it in my hand, heavier than when it left."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
