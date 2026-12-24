"""Grandpa Nap Surprise — ship the one image, byte for byte.

The entry is a single 1024x1024 picture: grandpa asleep in his
armchair while the family holds its surprise birthday in a hush
around him. This program only copies that shipped image to the
output directory, so every run is deterministic and identical.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("entry.png missing beside main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
