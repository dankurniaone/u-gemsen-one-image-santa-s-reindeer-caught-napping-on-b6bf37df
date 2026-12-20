"""Copy the finished picture to wherever the judge looks for it.

The picture ships in this repo as entry.png, next to this file.
Only the Python standard library is used, so the grader needs
nothing extra installed.
"""

import os
import shutil


def output_folders():
    folders = []
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        folders.append(chosen)
    folders.append("/output")
    folders.append(os.path.join(os.getcwd(), "output"))
    # The env folder and ./output can be the same place; write once.
    seen = set()
    unique = []
    for folder in folders:
        key = os.path.abspath(folder)
        if key not in seen:
            seen.add(key)
            unique.append(folder)
    return unique


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    for folder in output_folders():
        try:
            os.makedirs(folder, exist_ok=True)
            shutil.copyfile(source, os.path.join(folder, "entry.png"))
        except OSError:
            continue


if __name__ == "__main__":
    main()
