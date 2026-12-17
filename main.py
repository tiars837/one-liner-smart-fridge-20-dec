#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

import os
import shutil

LINE = (
    "Fridge update: that's the fourth opening at 2 AM, and the cheese "
    "is asking if it should just move to the front and save everyone time."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(path):
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip(), "line must not be whitespace only"
    out = output_dir()
    clear_contents(out)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE


if __name__ == "__main__":
    main()
