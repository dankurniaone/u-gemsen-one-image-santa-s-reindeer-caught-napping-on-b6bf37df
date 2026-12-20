#!/usr/bin/env python3
"""Write the finished picture where the judge reads it.

The picture ships in this repo as entry.png. This script only copies it,
using the standard library, so it runs the same in the grader sandbox.
"""

import os
import shutil
import sys


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    seen = set()
    unique = []
    for folder in dirs:
        key = os.path.abspath(folder)
        if key not in seen:
            seen.add(key)
            unique.append(folder)
    return unique


def main():
    src = source_path()
    if not os.path.isfile(src):
        print("entry.png is missing next to main.py", file=sys.stderr)
        return 1
    written = 0
    for folder in output_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            shutil.copyfile(src, os.path.join(folder, "entry.png"))
            written += 1
        except OSError:
            continue
    if written == 0:
        print("could not write entry.png anywhere", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
