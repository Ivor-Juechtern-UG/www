#!/usr/bin/env python3
"""Compare two folders of screenshots pixel by pixel.

    python3 tools/compare-screenshots.py BEFORE_FOLDER AFTER_FOLDER

Made for the folders of tools/screenshots.js: one from the build of `main`,
one from the build of a branch. Lists every screenshot that differs, with its
size before and after and the rectangle that changed (left, top, right,
bottom, in pixels), and those missing on either side. Exits with 1 if any
differ, so a clean-up that must not alter the look can be checked
(CLAUDE.md: compare every page before and after, pixel by pixel).

Needs Pillow (pip install Pillow).
"""

import os
import sys

from PIL import Image, ImageChops


def main():
    if len(sys.argv) != 3:
        print(__doc__.strip().splitlines()[2].strip())
        sys.exit(2)
    before, after = sys.argv[1:]
    names = sorted(set(os.listdir(before)) | set(os.listdir(after)))
    same = different = 0
    for name in names:
        if not name.endswith('.png'):
            continue
        if not os.path.exists(os.path.join(after, name)):
            different += 1
            print(f'ONLY BEFORE  {name}')
            continue
        if not os.path.exists(os.path.join(before, name)):
            different += 1
            print(f'ONLY AFTER   {name}')
            continue
        a = Image.open(os.path.join(before, name)).convert('RGB')
        b = Image.open(os.path.join(after, name)).convert('RGB')
        if a.size != b.size:
            different += 1
            print(f'DIFFERENT    {name}: {a.size[0]} x {a.size[1]} -> {b.size[0]} x {b.size[1]}')
            continue
        box = ImageChops.difference(a, b).getbbox()
        if box is None:
            same += 1
        else:
            different += 1
            print(f'DIFFERENT    {name}: changed area {box}')
    print(f'{same} identical, {different} different.')
    sys.exit(1 if different else 0)


if __name__ == '__main__':
    main()
