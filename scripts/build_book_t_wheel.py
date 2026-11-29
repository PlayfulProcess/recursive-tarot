"""Build Book T's wheel of the heavens: tarot/book-t/wheel.svg.

Every card that Book T places in the sky, on one wheel, from the deck's own metadata
(tarot/book-t/grammar.json) and the deck's own glyphs (tarot/book-t/glyphs/):

* the rim: the twelve Kings, Queens and Princes, each ruling from 20 degrees of one sign to 20 degrees of
  the next (`metadata.rules`, as Book T counts them);
* the decans: the thirty-six small cards, ten degrees each, with the planet of the decan
  (`metadata.decan`), starting where Book T starts, at Leo;
* the signs: the twelve signs with their Keys and Hebrew letters (`metadata.attribution`);
* the pole: the four Aces, and around them the four Princesses, who "rule the Four Parts of the
  Celestial Heavens which lie around the north Pole, and above the respective Cherubic Signs" (Book T):
  each quarter is centred on its Kerubic sign (Leo, Scorpio, Aquarius, Taurus).

0 degrees Leo is at the top and the zodiac runs anticlockwise, as on a chart of the sky. Each piece is a
link to the card's page on tarot.recursive.eco. The seven Keys of the planets and the three of the
elements have no place in the zodiac, so they are not on the wheel (a line under it says so).

  python scripts/build_book_t_wheel.py           # write tarot/book-t/wheel.svg
  python scripts/build_book_t_wheel.py --check   # write nothing; exit 1 if it is out of date
"""
import json
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DECK = os.path.join(ROOT, 'tarot', 'book-t')
OUT = os.path.join(DECK, 'wheel.svg')
SITE = 'https://tarot.recursive.eco/book-t/'

SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius',
         'Capricorn', 'Aquarius', 'Pisces']
ELEMENT_OF_SIGN = {s: e for s, e in zip(SIGNS, ['Fire', 'Earth', 'Air', 'Water'] * 3)}
SUIT_ELEMENT = {'Wands': 'Fire', 'Cups': 'Water', 'Swords': 'Air', 'Pentacles': 'Earth'}
KERUBIC = {'Wands': 'Leo', 'Cups': 'Scorpio', 'Swords': 'Aquarius', 'Pentacles': 'Taurus'}
# element colours: deep for the rim and pole, mid for the decans, light for the signs
COLOURS = {
    'Fire': ('#8f2318', '#b8402c', '#e9a28f'),
    'Water': ('#1f4d7a', '#3570a8', '#a9c6e4'),
    'Air': ('#8a6d12', '#b8952a', '#ecd796'),
    'Earth': ('#2f5b2c', '#4d7f42', '#b5d0a5'),
}
INK = '#2b2118'
GOLD = '#d8b25c'
FONT = "Georgia, 'Times New Roman', serif"
CX = CY = 500
R_RIM, R_COURT, R_DECAN, R_SIGN, R_PRINCESS, R_ACE = 492, 432, 352, 262, 262, 150
COURT_SHORT = {'Knight': 'Knight', 'Queen': 'Queen', 'Prince': 'Prince'}   # the deck's own rank names


def ascii_slug(s, words=7):
    """As scripts/build_card_pages.py names the card pages."""
    s = re.split(r"[:;,]", s)[0]
    w = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-").split("-")
    return "-".join(x for x in w[:words] if x)


def page(n):
    if n.get('category') == 'keys':
        return SITE + n['id'] + '.html'
    return SITE + '%s-%s.html' % (n['id'], ascii_slug(n['name']))


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;'))


def pt(r, lam):
    """Screen point for radius r and ecliptic longitude lam (0 = 0 Aries): 0 Leo at the top, anticlockwise."""
    th = math.radians(90 + (lam - 120))
    return CX + r * math.cos(th), CY - r * math.sin(th)


def sector(r0, r1, a0, a1):
    """Ring sector between radii r0 < r1 from longitude a0 to a1 (a1 > a0, anticlockwise on screen)."""
    x0, y0 = pt(r1, a0)
    x1, y1 = pt(r1, a1)
    x2, y2 = pt(r0, a1)
    x3, y3 = pt(r0, a0)
    big = 1 if a1 - a0 > 180 else 0
    if r0 <= 0:
        return 'M%.1f %.1f L%.1f %.1f A%d %d 0 %d 0 %.1f %.1f Z' % (CX, CY, x0, y0, r1, r1, big, x1, y1)
    return ('M%.1f %.1f A%d %d 0 %d 0 %.1f %.1f L%.1f %.1f A%d %d 0 %d 1 %.1f %.1f Z'
            % (x0, y0, r1, r1, big, x1, y1, x2, y2, r0, r0, big, x3, y3))


def text_arc(pid, r, a0, a1):
    """An arc for <textPath>, drawn so the text reads upright: left to right along the top half,
    and along the bottom half the other way round."""
    mid = (a0 + a1) / 2
    _, ym = pt(r, mid)
    if ym <= CY:   # upper half: run clockwise on screen (from a1 to a0)
        xa, ya = pt(r, a1)
        xb, yb = pt(r, a0)
        sweep = 1
    else:
        xa, ya = pt(r, a0)
        xb, yb = pt(r, a1)
        sweep = 0
    return '<path id="%s" d="M%.1f %.1f A%d %d 0 0 %d %.1f %.1f" fill="none"/>' % (pid, xa, ya, r, r, sweep, xb, yb)


def glyph_symbols(names):
    out = []
    for name in sorted(names):
        src = open(os.path.join(DECK, 'glyphs', name + '.svg'), encoding='utf-8').read()
        m = re.search(r'<g id="glyph"([^>]*)>(.*?)</g>', src, re.S)
        attrs = re.sub(r'\s+data-kind="[^"]*"', '', m.group(1))
        out.append('<symbol id="bt-%s" viewBox="0 0 100 100"><g%s>%s</g></symbol>'
                   % (name, attrs, ' '.join(m.group(2).split())))
    return out


def use(name, x, y, size, colour):
    return ('<use href="#bt-%s" x="%.1f" y="%.1f" width="%d" height="%d" style="color:%s"/>'
            % (name, x - size / 2, y - size / 2, size, size, colour))


def build():
    g = json.load(open(os.path.join(DECK, 'grammar.json'), encoding='utf-8'))
    cards = [n for n in g['nodes'] if n.get('category') != 'chapter']
    need = set()
    body = []
    defs = []

    def link(n, tip, inner):
        return '<a href="%s" class="bt-w"><title>%s</title>%s</a>' % (esc(page(n)), esc(tip), inner)

    # the rim: the twelve Kings, Queens and Princes, 20 degrees to 20 degrees
    courts = [n for n in cards if n['metadata'].get('court') and n['metadata'].get('rank') != 'Princess']
    for n in courts:
        m = n['metadata']
        a, b = re.match(r'20° (\w+) – 20° (\w+)', m['rules']).groups()
        a0 = SIGNS.index(a) * 30 + 20
        a1 = a0 + 30
        el = SUIT_ELEMENT[m['suit']]
        pid = 'bt-arc-' + n['id']
        defs.append(text_arc(pid, (R_RIM + R_COURT) / 2 - 5, a0, a1))
        label = '%s of %s' % (COURT_SHORT[m['rank']], m['suit'])
        tip = '%s (%s): %s. Rules from %s' % (n['name'].split(':')[0], m['card_name_1912'], m['element_in_element'], m['rules'])
        inner = ('<path d="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (sector(R_COURT, R_RIM, a0, a1), COLOURS[el][0], GOLD)
                 + '<text font-size="17" fill="#fff8e8" text-anchor="middle"><textPath href="#%s" startOffset="50%%">%s</textPath></text>'
                 % (pid, esc(label)))
        body.append(link(n, tip, inner))

    # the decans: thirty-six small cards
    smalls = [n for n in cards if n['metadata'].get('decan')]
    for n in smalls:
        m = n['metadata']
        k = (m['number'] - 2) % 3                                  # 2-3-4, 5-6-7, 8-9-10: 0, 1, 2 within the sign
        a0 = SIGNS.index(m['sign']) * 30 + k * 10
        el = SUIT_ELEMENT[m['suit']]
        need.update(['planet-' + m['planet'].lower(), 'element-' + el.lower()])
        xp, yp = pt(R_DECAN + 56, a0 + 5)
        xn, yn = pt(R_DECAN + 20, a0 + 5)
        tip = '%s (%s): %s' % (n['name'], m['card_name_1912'], m['decan'])
        inner = ('<path d="%s" fill="%s" stroke="%s" stroke-width="1"/>' % (sector(R_DECAN, R_COURT, a0, a0 + 10), COLOURS[el][1], GOLD)
                 + use('planet-' + m['planet'].lower(), xp, yp, 26, '#fff8e8')
                 + '<text x="%.1f" y="%.1f" font-size="20" font-weight="bold" fill="#fff8e8" text-anchor="middle" dominant-baseline="central">%d</text>'
                 % (xn, yn, m['number']))
        body.append(link(n, tip, inner))

    # the signs and their Keys
    keys = {n['metadata']['attribution']: n for n in cards if n.get('category') == 'keys'
            and n['metadata'].get('attribution') in SIGNS}
    for s in SIGNS:
        n = keys[s]
        m = n['metadata']
        a0 = SIGNS.index(s) * 30
        el = ELEMENT_OF_SIGN[s]
        letter = 'hebrew-' + m['hebrew_translit'].lower().replace('tzaddi', 'tzaddi')
        need.update(['sign-' + s.lower(), letter])
        xs, ys = pt(R_SIGN + 64, a0 + 15)
        xh, yh = pt(R_SIGN + 26, a0 + 9)
        xk, yk = pt(R_SIGN + 26, a0 + 21)
        tip = '%s: %s, Key %d (%s), the letter %s' % (s, m['card_name_1912'], m['key_number'], n['name'], m['hebrew_translit'])
        inner = ('<path d="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (sector(R_SIGN, R_DECAN, a0, a0 + 30), COLOURS[el][2], GOLD)
                 + use('sign-' + s.lower(), xs, ys, 40, INK)
                 + use(letter, xh, yh, 24, INK)
                 + '<text x="%.1f" y="%.1f" font-size="19" font-weight="bold" fill="%s" text-anchor="middle" dominant-baseline="central">%d</text>'
                 % (xk, yk, INK, m['key_number']))
        body.append(link(n, tip, inner))

    # the pole: Princesses round the Aces, each quarter over its Kerubic sign
    for suit, sign in KERUBIC.items():
        centre = SIGNS.index(sign) * 30 + 15
        a0, a1 = centre - 45, centre + 45
        el = SUIT_ELEMENT[suit]
        need.add('element-' + el.lower())
        pr = next(n for n in cards if n['metadata'].get('rank') == 'Princess' and n['metadata']['suit'] == suit)
        ace = next(n for n in cards if n['metadata'].get('rank') == 'Ace' and n['metadata']['suit'] == suit)
        pid = 'bt-arc-' + pr['id']
        defs.append(text_arc(pid, (R_PRINCESS + R_ACE) / 2 - 6, a0, a1))
        tip = '%s (%s): %s, over %s, the Throne of the Ace of %s' % (pr['name'].split(':')[0], pr['metadata']['card_name_1912'],
                                                                    pr['metadata']['element_in_element'], sign, suit)
        inner = ('<path d="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (sector(R_ACE, R_PRINCESS, a0, a1), COLOURS[el][1], GOLD)
                 + '<text font-size="21" fill="#fff8e8" text-anchor="middle"><textPath href="#%s" startOffset="50%%">Princess of %s</textPath></text>'
                 % (pid, suit))
        body.append(link(pr, tip, inner))
        xa, ya = pt(R_ACE * 0.55, centre)
        tip = '%s (Ace of %s), at the North Pole' % (ace['name'], suit)
        inner = ('<path d="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (sector(0, R_ACE, a0, a1), COLOURS[el][0], GOLD)
                 + use("element-" + el.lower(), xa, ya, 46, '#fff8e8'))
        body.append(link(ace, tip, inner))

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000" class="bt-wheel"'
           ' role="img" aria-labelledby="bt-wheel-t bt-wheel-d" font-family="%s">' % FONT,
           '<title id="bt-wheel-t">Book T\'s wheel of the heavens</title>',
           '<desc id="bt-wheel-d">The cards of Book T (1912) in the sky: from the rim inward, the twelve Kings, Queens and '
           'Princes (each from 20 degrees of one sign to 20 degrees of the next), the thirty-six small cards on their decans '
           'with their planets, the twelve signs with their Keys and Hebrew letters, and at the North Pole the four '
           'Princesses round the four Aces. 0 degrees Leo at the top; the zodiac runs anticlockwise. Each piece links to its '
           'card. Drawn by script (scripts/build_book_t_wheel.py) from the deck\'s metadata; CC BY-SA 4.0, PlayfulProcess.</desc>',
           '<style>.bt-w path{transition:filter .15s}.bt-w:hover path,.bt-w:focus path{filter:brightness(1.18)}</style>',
           '<defs>' + ''.join(glyph_symbols(need)) + ''.join(defs) + '</defs>',
           '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (CX, CY, R_RIM + 6, INK)]
    svg += body
    svg.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="3"/>' % (CX, CY, R_RIM + 3, GOLD))
    svg.append('</svg>')
    return '\n'.join(svg) + '\n'


def main():
    out = build()
    if '--check' in sys.argv:
        cur = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
        if cur != out:
            print('[build_book_t_wheel] --check: out of date; run: python scripts/build_book_t_wheel.py')
            sys.exit(1)
        print('[build_book_t_wheel] --check: up to date')
        return
    open(OUT, 'w', encoding='utf-8', newline='\n').write(out)
    print('[build_book_t_wheel] wrote %s (%d KB)' % (os.path.relpath(OUT, ROOT), len(out.encode()) // 1024))


if __name__ == '__main__':
    main()
