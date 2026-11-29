#!/usr/bin/env python3
"""Check photos for metadata before they are committed (the repository is public).

    python3 tools/check-photos.py [FILE or FOLDER ...]     (default: content templates)

Lists every .jpg, .jpeg, .png and .heic with what it carries: a GPS location,
other EXIF data (camera, date, ...), XMP, IPTC, comments, a colour profile.
Exits with 1 if any file carries a GPS location or other EXIF data, so it
can stop a commit; a colour profile alone is only reported. To clean a photo,
use tools/prepare-photo.py.

Needs Pillow (pip install Pillow); .heic files are only listed, not read.
"""

import os
import sys

from PIL import Image

EXTENSIONS = ('.jpg', '.jpeg', '.png', '.heic')
GPS_IFD = 0x8825


def files(paths):
    for path in paths:
        if os.path.isdir(path):
            for folder, _, names in os.walk(path):
                for name in sorted(names):
                    if name.lower().endswith(EXTENSIONS):
                        yield os.path.join(folder, name)
        elif path.lower().endswith(EXTENSIONS):
            yield path


def check(path):
    """Return (problems, notes) for one file."""
    if path.lower().endswith('.heic'):
        return ['HEIC, not read: convert it with tools/prepare-photo.py'], []
    image = Image.open(path)
    exif = image.getexif()
    problems, notes = [], []
    if exif.get_ifd(GPS_IFD):
        problems.append('GPS location')
    other = [tag for tag in exif if tag not in (GPS_IFD,)]
    if other:
        problems.append(f'EXIF ({len(other)} tags)')
    for key, label in (('xmp', 'XMP'), ('photoshop', 'IPTC/Photoshop'), ('comment', 'comment')):
        if key in image.info:
            problems.append(label)
    # PNG text chunks (tEXt, zTXt, iTXt) arrive as text values, under their own keyword
    for key, value in image.info.items():
        if isinstance(value, str):
            problems.append(f'text "{key}"')
    if 'icc_profile' in image.info:
        notes.append('colour profile')
    return problems, notes


def main():
    paths = sys.argv[1:] or ['content', 'templates']
    found = False
    count = 0
    for path in files(paths):
        count += 1
        problems, notes = check(path)
        if problems:
            found = True
            print(f'METADATA  {path}: {", ".join(problems + notes)}')
        elif notes:
            print(f'ok        {path} ({", ".join(notes)})')
    print(f'{count} image(s) checked, {"metadata found" if found else "no metadata"}.')
    sys.exit(1 if found else 0)


if __name__ == '__main__':
    main()
