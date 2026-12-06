"""Copy the Dec 6 news image to the make.fun output directory."""

import os
import shutil

SOURCE_NAME = "entry.png"


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(base, SOURCE_NAME)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, SOURCE_NAME)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    run()
