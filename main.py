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


def check_picture(path):
    """Refuse to ship anything that is not a PNG inside the size limit."""
    if not os.path.isfile(path):
        return "entry.png is missing next to main.py"
    if os.path.getsize(path) > 1024 * 1024:
        return "entry.png is over the 1 MiB limit"
    with open(path, "rb") as handle:
        if handle.read(8) != b"\x89PNG\r\n\x1a\n":
            return "entry.png does not start with a PNG header"
    return None


def main():
    src = source_path()
    problem = check_picture(src)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    written = []
    for folder in output_dirs():
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.png")
            shutil.copyfile(src, target)
            written.append(target)
        except OSError:
            continue
    if not written:
        print("could not write entry.png to any output folder", file=sys.stderr)
        return 1
    for target in written:
        print("wrote", target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
