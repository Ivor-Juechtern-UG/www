#!/usr/bin/env python3
"""Prepare a photo for the site: upright, sRGB, optionally smaller, no metadata.

    python3 tools/prepare-photo.py INPUT OUTPUT.jpg [--max 900x1200] [--quality 82]

- Turns the photo upright as the camera recorded it (EXIF orientation), since
  the orientation tag is dropped with the rest of the metadata.
- Converts an embedded colour profile (iPhones use Display P3) to sRGB, so the
  colours stay right once the profile is gone.
- With --max, shrinks the photo to fit into WIDTHxHEIGHT; it is never enlarged.
- Saves a progressive JPEG without any metadata: no EXIF, no GPS, no date, no
  camera, no colour profile. Then reads the file back and says so.

The SPS photo in the reference box was made with it:
    --max 900x1200 --quality 82   templates/images/references/sps-2026.jpg
    --quality 85                  templates/images/references/sps-2026-large.jpg

Needs Pillow (pip install Pillow).
"""

import argparse
import io
import sys

from PIL import Image, ImageCms, ImageOps


def prepare(source, target, max_size=None, quality=85):
    image = Image.open(source)
    profile = image.info.get('icc_profile')
    image = ImageOps.exif_transpose(image)
    if profile:
        image = ImageCms.profileToProfile(
            image,
            ImageCms.ImageCmsProfile(io.BytesIO(profile)),
            ImageCms.createProfile('sRGB'),
            outputMode='RGB',
        )
    else:
        image = image.convert('RGB')
    if max_size:
        image.thumbnail(max_size, Image.LANCZOS)
    image.save(target, 'JPEG', quality=quality, optimize=True, progressive=True)


def main():
    parser = argparse.ArgumentParser(description='Prepare a photo for the site.')
    parser.add_argument('input')
    parser.add_argument('output')
    parser.add_argument('--max', help='largest size, as WIDTHxHEIGHT, e.g. 900x1200')
    parser.add_argument('--quality', type=int, default=85, help='JPEG quality (default 85)')
    args = parser.parse_args()

    max_size = None
    if args.max:
        width, height = args.max.lower().split('x')
        max_size = (int(width), int(height))

    prepare(args.input, args.output, max_size, args.quality)

    result = Image.open(args.output)
    exif = result.getexif()
    leftovers = [key for key in result.info if key in ('exif', 'icc_profile', 'xmp', 'photoshop', 'comment')]
    print(f'{args.output}: {result.size[0]} x {result.size[1]}, EXIF tags: {len(exif)}, other metadata: {leftovers or "none"}')
    if len(exif) or leftovers:
        sys.exit(1)


if __name__ == '__main__':
    main()
