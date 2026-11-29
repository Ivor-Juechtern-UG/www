#!/usr/bin/env python3
"""Draw our own icons and print their SVG, as used in templates/index.html.

    python3 tools/icons.py

Both icons sit in a square of 16 units and follow the conventions of Poiret
One, the font of the logo: thin lines of even weight, sharp corners, cut
ends, and no line touching another. The numbers below are the design; change
them here and paste the printed SVG into templates/index.html.

The arrow (after the LinkedIn logo, a link to a person's LinkedIn page;
`svg.linkedin-icon` in style.css):
  - a diagonal from bottom left to top right, its ends cut horizontally;
  - the top and the right line meeting in a sharp top right corner, their
    free ends cut parallel to the diagonal;
  - every end a quarter of the side (GAP) from its corner;
  - lines 0.7 thick, the weight of Poiret One (about 4.3 % of a capital).
  It goes into one SVG with the LinkedIn logo (viewBox 0 0 36 16), 4 units
  right of it: translate(20 0).

The magnifying glass with a plus (bottom right on a photo that opens at full
size; `svg.zoom-icon` in style.css):
  - a round lens; inside it a plus whose four ends are cut parallel to the
    handle, its arms well clear of the lens;
  - a handle at 45 degrees to the bottom right, its ends cut horizontally,
    not touching the lens;
  - lines 1 thick, a little stronger than the arrow, since it sits on a photo.
"""

SIDE = 16


def n(value):
    """A number as short as SVG allows: 16, 0.7, 3.505."""
    text = f'{value:.3f}'.rstrip('0').rstrip('.')
    return '0' if text in ('', '-0') else text


def arrow(gap=SIDE / 4, weight=0.7):
    """The arrow's two shapes, the corner and the diagonal, as <path> elements."""
    s, w, g = SIDE, weight, gap
    # Top line from GAP to the corner, right line from the corner down to SIDE - GAP;
    # their free ends cut parallel to the diagonal ("/"), centred where the lines end.
    corner = (f'M{n(g + w / 2)} 0H{n(s)}V{n(s - g - w / 2)}'
              f'L{n(s - w)} {n(s - g + w / 2)}V{n(w)}H{n(g - w / 2)}Z')
    # Diagonal from (GAP, SIDE - GAP) to (SIDE - GAP, GAP), both ends cut horizontally:
    # half its horizontal width is weight / sqrt(2), so that it is WEIGHT thick across.
    h = w / 2 ** 0.5
    diagonal = f'M{n(g - h)} {n(s - g)}H{n(g + h)}L{n(s - g + h)} {n(g)}H{n(s - g - h)}Z'
    return f'<path d="{corner}"/><path d="{diagonal}"/>'


def magnifier(weight=1.0, centre=6.5, radius=5.2, arm=2.6, handle=(11.3, 15.3)):
    """The magnifying glass with a plus, as a whole <svg> element."""
    w, c, a, t = weight, centre, arm, weight / 2
    lens = f'<circle cx="{n(c)}" cy="{n(c)}" r="{n(radius)}" fill="none" stroke="currentColor" stroke-width="{n(w)}"/>'
    # Handle from (START, START) to (END, END), both ends cut horizontally.
    start, end = handle
    h = w / 2 ** 0.5
    grip = f'<path fill="currentColor" d="M{n(start - h)} {n(start)}H{n(start + h)}L{n(end + h)} {n(end)}H{n(end - h)}Z"/>'
    # The plus: two bars WEIGHT thick, each end cut parallel to the handle ("\").
    across = f'<path fill="currentColor" d="M{n(c - a - t)} {n(c - t)}H{n(c + a - t)}L{n(c + a + t)} {n(c + t)}H{n(c - a + t)}Z"/>'
    down = f'<path fill="currentColor" d="M{n(c - t)} {n(c - a - t)}L{n(c + t)} {n(c - a + t)}V{n(c + a + t)}L{n(c - t)} {n(c + a - t)}Z"/>'
    return f'<svg class="zoom-icon" viewBox="0 0 {SIDE} {SIDE}" aria-hidden="true">{lens}{grip}{across}{down}</svg>'


if __name__ == '__main__':
    print('Arrow, inside the LinkedIn SVG:')
    print(f'<g transform="translate(20 0)" fill="currentColor">{arrow()}</g>')
    print()
    print('Magnifying glass with a plus:')
    print(magnifier())
