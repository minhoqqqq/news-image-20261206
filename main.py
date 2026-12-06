"""Build the output image for the Dec 6 news-image entry.

The repository holds one finished picture, entry.png. Running this
script places a byte-for-byte copy of it where the bounty expects
an image, and nothing else happens: no downloads, no edits.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copy(PICTURE, folder / "entry.png")


if __name__ == "__main__":
    main()
