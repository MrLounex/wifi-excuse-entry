"""Sorry I dropped you: I blinked, and I chose peace."""

from os import environ, makedirs
from os.path import join

LINE = "Sorry I dropped you: 14 devices, your neighbour's microwave and your cousin's 4K stream hit me at once, so I blinked and chose peace."
MAX_CHARS = 200


def emit():
    if len(LINE) > MAX_CHARS or "\n" in LINE:
        raise ValueError("line exceeds the character cap, or contains a newline")
        output_dir = environ.get("OUTPUT_DIR", "/output")
        makedirs(output_dir, exist_ok=True)
        with open(join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    emit()
