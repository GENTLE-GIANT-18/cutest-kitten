"""Write this entry's image to /output/entry.png.

The entry image lives in entry.jpg beside this program (a JPEG under the
1 MiB gate; the rules accept a whole PNG or JPEG at /output/entry.png).
This program only copies it to the output path the harness scores.
"""

import os
import shutil
import sys


def entry_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(entry_path(), "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print(f"wrote {size} bytes to /output/entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
