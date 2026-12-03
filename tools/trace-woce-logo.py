#!/usr/bin/env python3
"""Retrace the World of Concrete Europe logo as SVG, from the organisers' own picture.

    python3 tools/trace-woce-logo.py LOGO.png FONTS_FOLDER > templates/images/references/world-of-concrete-europe.svg

The organisers publish the logo only as pictures (on their website a JPEG of
576 x 288, in their brochure a picture of 775 x 392), which look soft on a
phone. This script draws it again, sharp, without changing it:

- The lettering is set in the font the logo uses, Open Sans: Bold for "WORLD
  OF", "CONCRETE" and "informa", Regular for "by" and "EUROPE" (the weights
  that matched best; Light, SemiBold and ExtraBold matched worse). Size,
  baseline and the place of every letter are fitted to the picture, so the
  letters sit exactly where the designer put them.
- The block symbol is five slabs, each a polygon of seven corners: its edges
  are found in the picture, enlarged eight times, and fitted as straight lines.
- The three dots after "informa" are circles, measured in the picture.
- The colours are those of the organisers' logo for a white background (the
  JPEG on their website): navy and a bluish grey.

Inputs:
  LOGO.png       the largest picture of the logo, white on black, from page 3
                 of the organisers' brochure:
                   https://www.intermatconstruction.com/-/media/Files/INTERMAT-PDF/woce/plaquette-woce-UK-2027.pdf
                   pdfimages -png -f 3 -l 3 plaquette-woce-UK-2027.pdf p3   ->  p3-000.png
  FONTS_FOLDER   the Open Sans files of @fontsource/open-sans:
                   npm pack @fontsource/open-sans && tar xzf fontsource-open-sans-*.tgz
                   ->  package/files (open-sans-latin-400-normal.woff, ...-700-...)

It prints, for every line, how far the drawing is from the picture (mean
difference, 0 = identical), then writes the SVG to standard output. It takes
a few minutes. Needs: pip install pillow numpy opencv-python-headless
fonttools uharfbuzz cairosvg
"""

import io
import sys

import cairosvg
import cv2
import numpy as np
import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image

NAVY = '#0e2446'   # sampled from the organisers' logo for a white background
GREY = '#99a7b4'

# Each line: its text, the font weight, the part of the picture it is in
# (left, top, right, bottom), and a first guess for its size and baseline.
LINES = [
    ('WORLD OF', 700, (262, 50, 775, 130), 93.0, 124.0),
    ('CONCRETE', 700, (262, 139, 775, 219), 93.5, 213.0),
    ('by', 400, (262, 225, 330, 282), 44.0, 264.3),
    ('informa', 700, (330, 225, 496, 282), 43.3, 264.1),
    ('EUROPE', 400, (262, 292, 600, 366), 85.5, 360.0),
]


def number(value):
    text = f'{value:.2f}'.rstrip('0').rstrip('.')
    return '0' if text in ('', '-0') else text


class Fonts:
    def __init__(self, folder):
        self.folder = folder
        self.cache = {}

    def get(self, weight):
        if weight not in self.cache:
            tt = TTFont(f'{self.folder}/open-sans-latin-{weight}-normal.woff')
            tt.flavor = None
            data = io.BytesIO()
            tt.save(data)
            tt = TTFont(io.BytesIO(data.getvalue()))
            self.cache[weight] = (tt, hb.Font(hb.Face(hb.Blob(data.getvalue()))))
        return self.cache[weight]


def letter_path(fonts, char, weight, size, x, baseline):
    """One letter as SVG path data, its origin at (x, baseline)."""
    tt, _ = fonts.get(weight)
    glyphs = tt.getGlyphSet()
    name = tt.getBestCmap()[ord(char)]
    k = size / tt['head'].unitsPerEm
    pen = SVGPathPen(glyphs, ntos=number)
    glyphs[name].draw(TransformPen(pen, (k, 0, 0, -k, x, baseline)))
    return pen.getCommands()


def letter_ink(fonts, char, weight, size):
    """Left and right end of a letter's ink, its origin at 0."""
    tt, _ = fonts.get(weight)
    glyphs = tt.getGlyphSet()
    pen = BoundsPen(glyphs)
    glyphs[tt.getBestCmap()[ord(char)]].draw(pen)
    k = size / tt['head'].unitsPerEm
    return pen.bounds[0] * k, pen.bounds[2] * k


def render(width, height, body, background='#000'):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}"><rect width="{width}" height="{height}" fill="{background}"/>{body}</svg>')
    png = cairosvg.svg2png(bytestring=svg.encode())
    return np.array(Image.open(io.BytesIO(png)).convert('L')).astype(float) / 255


def ink_runs(mask):
    """Runs of columns with ink: one per letter, as (left, right)."""
    columns = mask.any(axis=0)
    runs, start = [], None
    for x, on in enumerate(list(columns) + [False]):
        if on and start is None:
            start = x
        if not on and start is not None:
            runs.append((start, x))
            start = None
    return runs


def fit_line(picture, fonts, text, weight, box, size_guess, baseline_guess):
    """Size, baseline and the place of every letter, fitted to the picture."""
    height, width = picture.shape
    x0, y0, x1, y1 = box
    target = picture[y0:y1, x0:x1]
    letters = [c for c in text if c != ' ']
    runs = [(a + x0, b + x0) for a, b in ink_runs(target > 0.6)]
    assert len(runs) == len(letters), (text, runs)

    def error(size, baseline, xs):
        body = ''.join(f'<path fill="#fff" d="{letter_path(fonts, c, weight, size, x, baseline)}"/>'
                       for c, x in zip(letters, xs))
        return np.abs(render(width, height, body)[y0:y1, x0:x1] - target).mean()

    def centred(size):
        xs = []
        for c, (a, b) in zip(letters, runs):
            left, right = letter_ink(fonts, c, weight, size)
            xs.append((a + b) / 2 - (left + right) / 2)
        return xs

    best = None
    for size in np.arange(size_guess - 2, size_guess + 2.01, 0.5):
        for baseline in np.arange(baseline_guess - 1, baseline_guess + 1.01, 0.5):
            xs = centred(size)
            e = error(size, baseline, xs)
            if best is None or e < best[0]:
                best = (e, size, baseline, xs)
    e, size, baseline, xs = best
    for _ in range(2):
        for i in range(len(xs)):
            for step in (1, 0.25, 0.05):
                start = xs[i]
                for d in np.arange(-4, 4.01, 1) * step:
                    trial = xs.copy()
                    trial[i] = start + d
                    te = error(size, baseline, trial)
                    if te < e:
                        e, xs = te, trial
        for step in (0.25, 0.05):
            for d in (-2, -1, 1, 2):
                te = error(size + d * step, baseline, xs)
                if te < e:
                    e, size = te, size + d * step
            for d in (-2, -1, 1, 2):
                te = error(size, baseline + d * step, xs)
                if te < e:
                    e, baseline = te, baseline + d * step
    print(f'{text!r}: Open Sans {weight}, size {size:.2f}, baseline {baseline:.2f}, difference {e:.4f}',
          file=sys.stderr)
    return [(c, weight, size, x, baseline) for c, x in zip(letters, xs)]


def trace_slabs(rgb):
    """The block symbol: five slabs, each a polygon, with their colour."""
    up = 8
    big = cv2.resize(rgb[:, :258], None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    lum = big.mean(axis=2)
    bluish = (big[..., 2] - big[..., 0]) > 0.12 * lum   # the grey slabs are bluish, white is neutral
    slabs = []
    for colour, mask in ((NAVY, (lum > 128) & ~bluish), (GREY, (lum > 80) & bluish)):
        mask = cv2.morphologyEx(mask.astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        for contour in contours:
            if cv2.contourArea(contour) < 500 * up * up:
                continue
            corners = cv2.approxPolyDP(contour, 1.2 * up, True)[:, 0, :].astype(float)
            points = contour[:, 0, :].astype(float)
            # Every edge refitted as a straight line through the contour points along it.
            lines = []
            for i in range(len(corners)):
                a, b = corners[i], corners[(i + 1) % len(corners)]
                length = np.hypot(*(b - a))
                along = (b - a) / length
                across = np.array([-along[1], along[0]])
                t, dist = (points - a) @ along, np.abs((points - a) @ across)
                near = (t > 0.15 * length) & (t < 0.85 * length) & (dist < 2 * up)
                vx, vy, px, py = cv2.fitLine(points[near].astype(np.float32), cv2.DIST_L2, 0, 0.01, 0.01).ravel()
                lines.append((np.array([px, py]), np.array([vx, vy]), length))
            # A slab has seven edges: three upright ones (left end, the step in
            # the middle, right end) and four slanting ones. Any more are tiny
            # edges where a sharp corner was rounded in the picture: keep the
            # three longest upright and the four longest slanting edges.
            upright = [i for i, line in enumerate(lines) if abs(line[1][0]) < 0.1]
            slanting = [i for i in range(len(lines)) if i not in upright]
            keep = (sorted(upright, key=lambda i: -lines[i][2])[:3]
                    + sorted(slanting, key=lambda i: -lines[i][2])[:4])
            lines = [lines[i] for i in sorted(keep)]
            vertices = []
            for i in range(len(lines)):
                (p1, d1, _), (p2, d2, _) = lines[i - 1], lines[i]
                s = np.linalg.solve(np.array([d1, -d2]).T, p2 - p1)
                x, y = p1 + s[0] * d1
                vertices.append(((x + 0.5) / up, (y + 0.5) / up))
            slabs.append((min(y for _, y in vertices), colour, vertices))
    slabs.sort()
    assert len(slabs) == 5 and all(len(v) == 7 for _, _, v in slabs), [len(v) for _, _, v in slabs]
    return [(colour, vertices) for _, colour, vertices in slabs]


def measure_dots(gray):
    """The three dots after "informa": centre and radius, from their ink."""
    x0, y0 = 495, 225
    region = gray[y0:285, x0:560]
    dots = []
    for a, b in ink_runs(region > 0.08):
        part = region[:, a:b]
        total = part.sum()
        cx = (part.sum(axis=0) * np.arange(a, b)).sum() / total + x0
        cy = (part.sum(axis=1) * np.arange(part.shape[0])).sum() / total + y0
        dots.append((cx, cy, np.sqrt(total / part.max() / np.pi)))
    assert len(dots) == 3, dots
    return dots


def main():
    if len(sys.argv) != 3:
        print(__doc__.strip().splitlines()[2].strip(), file=sys.stderr)
        sys.exit(2)
    rgb = np.array(Image.open(sys.argv[1]).convert('RGB')).astype(float)
    gray = rgb.mean(axis=2) / 255
    fonts = Fonts(sys.argv[2])

    letters = []
    for text, weight, box, size, baseline in LINES:
        letters += fit_line(gray, fonts, text, weight, box, size, baseline)
    slabs = trace_slabs(rgb)
    dots = measure_dots(gray)

    lettering = ''.join(letter_path(fonts, *letter) for letter in letters)
    shapes = [(colour, 'M' + 'L'.join(f'{number(x)} {number(y)}' for x, y in vertices) + 'Z')
              for colour, vertices in slabs]
    circles = [(NAVY if i == 0 else GREY, x, y, r) for i, (x, y, r) in enumerate(dots)]

    # The whole drawing, white on black, compared with the picture.
    height, width = gray.shape
    body = (f'<path fill="#fff" d="{lettering}"/>'
            + ''.join(f'<path fill="{"#fff" if c == NAVY else "#99a4b1"}" d="{d}"/>' for c, d in shapes)
            + ''.join(f'<circle fill="{"#fff" if c == NAVY else "#4c4c4c"}" cx="{x}" cy="{y}" r="{r}"/>'
                      for c, x, y, r in circles))
    drawn = render(width, height, body)
    print(f'whole logo: difference {np.abs(drawn - gray).mean():.4f}', file=sys.stderr)

    # The SVG, cropped to its ink.
    ys, xs = np.nonzero(drawn > 0.02)
    left, top = np.floor(xs.min()), np.floor(ys.min())
    right, bottom = np.ceil(xs.max() + 1), np.ceil(ys.max() + 1)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{number(left)} {number(top)} '
           f'{number(right - left)} {number(bottom - top)}">',
           '  <!-- World of Concrete Europe logo, retraced from the organisers\' picture by tools/trace-woce-logo.py -->']
    for colour, d in shapes:
        out.append(f'  <path fill="{colour}" d="{d}"/>')
    out.append(f'  <path fill="{NAVY}" d="{lettering}"/>')
    for colour, x, y, r in circles:
        out.append(f'  <circle fill="{colour}" cx="{number(x)}" cy="{number(y)}" r="{number(r)}"/>')
    out.append('</svg>')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
