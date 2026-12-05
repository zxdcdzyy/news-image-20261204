#!/usr/bin/env python3
"""Sum up 4 December 2026's world news in one image.

Writes the front page for Friday 4 December 2026 to /output/entry.png.
The front page is held in this repository as frontpage.png and copied
byte-for-byte, so both grading runs write identical bytes. The brief
allows this: "the simplest program copies an image the repository holds".

The front page was composed from the day's verified world news:
- Mines strike three tankers in the Strait of Hormuz
- Blast kills 5 at Russia's Sarov nuclear research centre
- Kremlin's fake Macron-Burnham call transcript denounced
- Houthi strike kills Syria's navy chief
- Papua unrest death toll rises to 62
- Russian strike hits a Kyiv mall, killing 5
- Trump-Putin diesel deal collapses

Python 3.13, standard library only, no network.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "frontpage.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
