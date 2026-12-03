#!/usr/bin/env python3
"""A mockup of a new box on the home page, made on a copy of the build.

    npm run build
    python3 tools/mockup-event-box.py public /tmp/mockup [LOGO]
    node tools/screenshot-area.js public /tmp/shots before 'section.event, section.reference' 'section.reference:not(.event) .reference-text'
    node tools/screenshot-area.js /tmp/mockup /tmp/shots after 'section.event, section.reference' 'section.reference:not(.event) .reference-text'

CLAUDE.md asks for a mockup before every visual change. This is how the one
for the World of Concrete Europe box was made (3 December 2026), kept as a
model for the next: the build is copied, the draft box is inserted into the
German and the English home page in front of the use case, and the draft
styles are appended to style.css. The templates are not touched, so nothing
reaches the site; the mockup is only for screenshots. Change BOX, MARK and
CSS for another box.

LOGO, if given, is copied into the mockup as the box's logo (at first the
organisers' JPEG, before it was retraced as SVG with tools/trace-woce-logo.py).
"""

import os
import shutil
import sys

URL = 'https://www.intermatconstruction.com/en/woce/presentation'

# The draft texts, per language (the texts on the site are in templates/texts/).
BOX = {
    'de': dict(label='Messe · INTERMAT Paris', title='World of Concrete Europe 2027',
               days='21.–24.', month='April 2027', city='Paris', venue='Nord Villepinte',
               text='Unser Anwendungsbeispiel unten, die Energieoptimierung für Betonfertigteile, '
                    'wird ein weiteres Mal vorgestellt: auf dem europäischen Treffpunkt der '
                    'Betonindustrie, zusammen mit der INTERMAT.',
               button='Zur Messe'),
    'en': dict(label='Event · INTERMAT Paris', title='World of Concrete Europe 2027',
               days='21–24', month='April 2027', city='Paris', venue='Nord Villepinte',
               text='Our use case below, energy optimisation for precast concrete, will be '
                    'showcased once more: at the European meeting place of the concrete '
                    'industry, alongside INTERMAT.',
               button='About the event'),
}

# The box goes in front of this line of the built home page.
MARK = '        <!-- Reference: use case by Phoenix Contact'

CSS = '''
/* MOCKUP: the event box above the use case; the use case's top line closes it */
section.reference.event { border-bottom: none; }
section.reference.event + section.reference { margin-top: 0; }
.reference-logos img.event-logo { height: 4.6rem; }
'''


def box(b, root, logo):
    return f'''        <section class="reference event">
            <p class="reference-label">{b['label']}</p>
            <h2 class="reference-title">{b['title']}</h2>
            <div class="reference-figures">
                <div><span class="reference-number">{b['days']}</span><span class="reference-unit">{b['month']}</span></div>
                <div><span class="reference-number">{b['city']}</span><span class="reference-unit">{b['venue']}</span></div>
            </div>
            <p class="reference-text">{b['text']}</p>
            <div class="reference-logos">
                <img class="event-logo" src="{root}images/references/{logo}" alt="World of Concrete Europe">
            </div>
            <a class="reference-button" href="{URL}" hreflang="en">{b['button']}</a>
        </section>

'''


def main():
    if len(sys.argv) not in (3, 4):
        print(__doc__.strip().splitlines()[3].strip())
        sys.exit(2)
    build, mockup = sys.argv[1:3]
    shutil.rmtree(mockup, ignore_errors=True)
    shutil.copytree(build, mockup)
    logo = sys.argv[3] if len(sys.argv) == 4 else f'{build}/images/references/world-of-concrete-europe.svg'
    name = 'mockup-logo' + os.path.splitext(logo)[1]
    shutil.copy(logo, f'{mockup}/images/references/{name}')
    for lang, page, root in (('de', 'index.html', ''), ('en', 'english/index.html', '../')):
        path = f'{mockup}/{page}'
        html = open(path, encoding='utf-8').read()
        assert html.count(MARK) == 1, f'{page}: the marker is not there exactly once'
        open(path, 'w', encoding='utf-8').write(html.replace(MARK, box(BOX[lang], root, name) + MARK))
    with open(f'{mockup}/style.css', 'a', encoding='utf-8') as f:
        f.write(CSS)
    print('Mockup in', mockup)


if __name__ == '__main__':
    main()
