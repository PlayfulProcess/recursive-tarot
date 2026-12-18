#!/usr/bin/env python3
"""Build Book T's painted-with-its-symbols set: the painting, framed by the card's symbolic system.

  python scripts/build_book_t_painted_symbols.py            # write tarot/book-t/painted-symbols/*.svg + the grammar's entries
  python scripts/build_book_t_painted_symbols.py --check    # write nothing; exit 1 if anything is out of date
  python scripts/build_book_t_painted_symbols.py --only wands-05,key-17-star --png DIR   # samples, rendered to PNG

Her words (Oct 20 2026): "Couldn't we mix up the images that Gemini did with the symbolic system and
render the best of our worlds in SVG?"

* The picture is the card's painting (the first `metadata.illustrations` entry whose edition names a
  painting or the composite: the AI paintings from Book T's words, as corrected where she corrected
  them). It sits whole in a window, never covered: the symbols live in the frame around it.
* The symbols are the iconography's (scripts/build_book_t_iconography.py: the same glyphs from
  `tarot/book-t/glyphs/`, Book T's decan order, its Tetragrammaton letter, its court degrees via
  `text_degree`), set in gold on a band whose colour is sampled from the painting's own top and bottom
  edges, with a soft shadow so they read on any painting:
    top band     the planet (decans; or the sign when Book T names the sign first), the element of the
                 element (courts), the element (aces), the attribution (Keys); the card's letter at
                 the left (Keys: the numeral), the suit's element at the right (Keys: the Path)
    bottom band  the sign (decans), the signs a court rules from and to with Book T's degrees, the
                 letter of the Name (aces), the Hebrew letter (Keys); then the title and the line
                 "card · decan · sephirah"
* Why the painting's pixels are inside the SVG (a JPEG data URI, 600 px wide) and not an <image>
  pointing at R2: browsers draw an SVG shown with <img> in "secure static mode", which never loads an
  external file, so a linked painting comes out as a broken image on every page and in Play (tested
  Oct 20 2026 in Edge: <img> broken, <object> fine). Each SVG records the painting's URL in
  `data-painting` and its <desc>; a re-run reuses the embedded JPEG while that URL is unchanged, so
  `--check` needs no network.
* Output: `tarot/book-t/painted-symbols/<card id>.svg`, served at
  https://tarot.recursive.eco/tarot/book-t/painted-symbols/<card id>.svg, and one entry per card in
  `metadata.illustrations` with `edition: "Book T deck, painted with its symbols"` (the 1912 page's
  Pictures switch: **Painted + symbols**). Since Oct 21 2026 this is Book T's OFFICIAL picture: the entry
  is first, `is_primary`, and the node's `image_url` (see with_illustration).
"""
import argparse, base64, colorsys, io, json, os, re, subprocess, sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_book_t_iconography as ico  # noqa: E402  (the glyphs, Book T's decan order, text_degree)

ROOT = ico.ROOT
DECK = ico.DECK
OUT = os.path.join(ROOT, 'tarot', 'book-t', 'painted-symbols')
URL = 'https://tarot.recursive.eco/tarot/book-t/painted-symbols/%s.svg'
# Dec 18 2026: the node's image_url is a WebP rendered from the SVG, not the SVG itself. A browser shrinks
# a picture inside an SVG with rough resampling, so the engraved lines on long sword blades broke into
# stair-steps at card size (her words: "Some swords seems picelades in a werid way like the 6 of swords").
# A plain picture is shrunk cleanly. The SVG stays the source and the "painted with its symbols" edition.
WEB = os.path.join(OUT, 'web')
WEB_URL = 'https://tarot.recursive.eco/tarot/book-t/painted-symbols/web/%s.webp'
WEB_W = 840  # 1.5x the SVG's width: sharp up to ~420 css px on a 2x screen, about 150 KB a card
WEB_STAMP = os.path.join(WEB, '_sources.json')  # card id -> sha1 of the SVG each WebP was rendered from
EDITION = 'Book T deck, painted with its symbols'
ARTIST = ("AI painting (%s) from Book T's words, prompt by PlayfulProcess, framed by "
          "the deck's glyphs (drawn for this site) in Book T's order, composed by script "
          "(scripts/build_book_t_painted_symbols.py)")
f = ico.f

W, H = 560, 1030
CX = W / 2
# the painting's window (2:3, as the paintings are)
PX, PY, PW, PH = 34, 112, 492, 738
GOLD = '#d8b25c'
GOLD_LIGHT = '#f3d78a'
CREAM = '#f5ead0'
SERIF = "Georgia, 'Times New Roman', serif"
# Georgia has no polytonic Greek (the breathing in Key 0's Αἰθήρ), so a line with Greek in it is set in
# serifs that have it, before the generic fallback (which some renderers fill with a sans-serif).
GREEK_SERIF = "'Palatino Linotype', 'Book Antiqua', Palatino, 'Times New Roman', 'Noto Serif', 'DejaVu Serif', Georgia, serif"
EMBED_W = 848  # the embedded painting's width in pixels: the paintings' own width, so nothing is scaled down (Nov 28 2026; 600 before)


# ── the painting ────────────────────────────────────────────────────────────────────────────────

def painting_entry(node):
    for i in (node['metadata'].get('illustrations') or []):
        e = i.get('edition') or ''
        if e != EDITION and ('painting' in e or 'composite' in e):
            return i
    raise SystemExit('%s: no painting among its illustrations' % node['id'])


def painting_url(node):
    return painting_entry(node)['url']


def painter(node):
    """The model that painted the card, as its painting's credit names it (the Oct 27 2026 repaint used
    newer Gemini models than the first run's gemini-2.5-flash-image)."""
    m = re.search(r'AI painting \(([^)]+)\)', painting_entry(node).get('artist') or '')
    return m.group(1) if m else 'gemini-2.5-flash-image'


def fetch(url):
    # R2 refuses Python's default user agent; curl is everywhere the scripts run.
    r = subprocess.run(['curl', '-sfL', url], capture_output=True)
    if r.returncode or not r.stdout:
        raise SystemExit('could not fetch %s' % url)
    return r.stdout


def band_colour(im):
    """A deep colour for the frame, sampled from an edge strip of the painting: its mean hue, kept
    rich but dark enough that gold reads on it."""
    q = im.resize((64, 32)).quantize(4)  # the strip's dominant colour, not its muddy mean
    pal = q.getpalette()
    k = max(q.getcolors(), key=lambda c: c[0])[1]
    small = pal[3 * k:3 * k + 3]
    h, l, s = colorsys.rgb_to_hls(*[c / 255.0 for c in small[:3]])
    l = 0.17
    s = min(max(s, 0.25), 0.55)
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))


def embed(url):
    """(data URI, top colour, bottom colour) of the painting, downscaled to EMBED_W."""
    from PIL import Image
    im = Image.open(io.BytesIO(fetch(url))).convert('RGB')
    w, h = im.size
    # a strip just inside each edge, past any border the painting drew round itself
    top = band_colour(im.crop((w // 12, h // 16, w - w // 12, h // 5)))
    bot = band_colour(im.crop((w // 12, h - h // 5, w - w // 12, h - h // 16)))
    if w > EMBED_W:
        im = im.resize((EMBED_W, round(h * EMBED_W / w)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=88, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode('ascii'), top, bot


def reuse(path, url):
    """The embedded painting and colours of an existing SVG, when it was made from the same URL."""
    if not os.path.exists(path):
        return None
    s = open(path, encoding='utf-8').read()
    m = re.search(r'data-painting="([^"]*)" data-top="(#[0-9a-f]{6})" data-bottom="(#[0-9a-f]{6})"', s)
    d = re.search(r'href="(data:image/jpeg;base64,[^"]+)"', s)
    e = re.search(r'data-embed="(\d+)"', s)
    if m and d and m.group(1) == escape(url) and e and int(e.group(1)) == EMBED_W:
        return d.group(1), m.group(2), m.group(3)
    return None


# ── the frame's pieces ──────────────────────────────────────────────────────────────────────────

def g_glyph(name, cx, cy, size, color=GOLD_LIGHT):
    return '<g filter="url(#sh)">%s</g>' % ico.glyph(name, cx, cy, size, color)


def medallion(cx, cy, r, fill):
    return ('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="2.5"/>'
            '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="1" opacity=".6"/>'
            % (f(cx), f(cy), f(r), fill, GOLD, f(cx), f(cy), f(r - 5), GOLD))


def cartouche(cx, cy, w, h, fill):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="2.5"/>'
            '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="none" stroke="%s" stroke-width="1" opacity=".6"/>'
            % (f(cx - w / 2), f(cy - h / 2), f(w), f(h), f(h / 2), fill, GOLD,
               f(cx - w / 2 + 5), f(cy - h / 2 + 5), f(w - 10), f(h - 10), f((h - 10) / 2), GOLD))


# The court cards' place on the Tree of Life (Golden Dawn): the Knight in Chokmah, the Queen in Binah,
# the Prince in Tiphareth, the Princess in Malkuth. Shown in the centre of the top band in place of the
# "X of Y" elements, which the corners already give (the rank's letter of the Name, the suit's element).
# Asked Dec 16 2026: "Could we cleanup court cards so symbol of element does not repeat?"
COURT_SEPHIRAH = {'Knight': 'Chokmah', 'Queen': 'Binah', 'Prince': 'Tiphareth', 'Princess': 'Malkuth'}
TREE = {'Kether': (0, 0), 'Chokmah': (1, 1), 'Binah': (-1, 1), 'Chesed': (1, 2.7), 'Geburah': (-1, 2.7),
        'Tiphareth': (0, 3.6), 'Netzach': (1, 4.9), 'Hod': (-1, 4.9), 'Yesod': (0, 5.8), 'Malkuth': (0, 7.2)}
TREE_PATHS = [('Kether', 'Chokmah'), ('Kether', 'Binah'), ('Kether', 'Tiphareth'), ('Chokmah', 'Binah'),
              ('Chokmah', 'Tiphareth'), ('Chokmah', 'Chesed'), ('Binah', 'Tiphareth'), ('Binah', 'Geburah'),
              ('Chesed', 'Geburah'), ('Chesed', 'Tiphareth'), ('Chesed', 'Netzach'), ('Geburah', 'Tiphareth'),
              ('Geburah', 'Hod'), ('Tiphareth', 'Netzach'), ('Tiphareth', 'Yesod'), ('Tiphareth', 'Hod'),
              ('Netzach', 'Hod'), ('Netzach', 'Yesod'), ('Netzach', 'Malkuth'), ('Hod', 'Yesod'),
              ('Hod', 'Malkuth'), ('Yesod', 'Malkuth')]


def mini_tree(cx, cy, height, lit):
    """A small Tree of Life centred on (cx, cy), with the sephirah `lit` filled in gold."""
    sy = height / 7.2
    sx = sy * 1.35
    pt = lambda n: (cx + TREE[n][0] * sx, cy - height / 2 + TREE[n][1] * sy)
    lines = ''.join('<line x1="%s" y1="%s" x2="%s" y2="%s"/>' % (f(pt(a)[0]), f(pt(a)[1]), f(pt(b)[0]), f(pt(b)[1]))
                    for a, b in TREE_PATHS)
    dots = ''.join('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
                   % (f(pt(n)[0]), f(pt(n)[1]), f(sy * (0.62 if n == lit else 0.4)),
                      GOLD_LIGHT if n == lit else 'none', GOLD_LIGHT, '1.2' if n != lit else '0')
                   for n in TREE)
    return ('<g filter="url(#sh)"><g stroke="%s" stroke-width="1" opacity=".55">%s</g>%s</g>'
            % (GOLD, lines, dots))


def rule(y, x0, x1):
    """A gold rule with a small diamond at each end."""
    d = lambda x: ('<path d="M%s %s l5 -5 l5 5 l-5 5 Z" fill="%s"/>' % (f(x - 5), f(y), GOLD))
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.5" opacity=".85"/>%s%s'
            % (f(x0), f(y), f(x1), f(y), GOLD, d(x0), d(x1)))


def has_greek(s):
    """Greek and Greek Extended (polytonic) letters."""
    return any(0x370 <= ord(ch) <= 0x3ff or 0x1f00 <= ord(ch) <= 0x1fff for ch in s)


def text(x, y, s, size, color=CREAM, italic=False, anchor='middle', spacing=0):
    return ('<text x="%s" y="%s" font-size="%s" text-anchor="%s" fill="%s" font-family="%s"%s%s filter="url(#sh)">%s</text>'
            % (f(x), f(y), f(size), anchor, color, GREEK_SERIF if has_greek(s) else SERIF, ' font-style="italic"' if italic else '',
               (' letter-spacing="%s"' % spacing) if spacing else '', escape(s)))


def fit(s, width_px, base):
    """A font size at which `s` fits in width_px (Georgia averages about 0.5 em a character)."""
    return min(base, max(15, width_px / (0.5 * max(1, len(s)))))


def title_lines(name):
    if len(name) <= 30:
        return [name], ''
    for sep in (': ', '; ', ', '):
        if sep in name:
            a, b = name.split(sep, 1)
            return [a], b[0].upper() + b[1:]
    return [name], ''


# ── the ring: the card's place in Book T's order and its part of the sky ───────────────────────

# Her design (Nov 27 2026): the back's ring as a small mark after the italic line; the number is the
# card's place in Book T's own order (1-78); the inner circle is the zodiac with 0° Leo at the top
# (Book T starts the small cards at Leo), clockwise, and only the card's part of the sky is lit: a
# decan for the small cards, a court lord's 30° (20° of one sign to 20° of the next), an Ace's or a
# Princess's quarter, a Key's sign, its planet's signs, or its element's signs.
SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
PLANET_SIGNS = {'Sun': ['Leo'], 'Moon': ['Cancer'], 'Mercury': ['Gemini', 'Virgo'], 'Venus': ['Taurus', 'Libra'],
                'Mars': ['Aries', 'Scorpio'], 'Jupiter': ['Sagittarius', 'Pisces'], 'Saturn': ['Capricorn', 'Aquarius']}
ELEMENT_SIGNS = {'Fire': ['Aries', 'Leo', 'Sagittarius'], 'Water': ['Cancer', 'Scorpio', 'Pisces'],
                 'Air': ['Gemini', 'Libra', 'Aquarius'], 'Earth': ['Taurus', 'Virgo', 'Capricorn']}
QUADRANT_FROM = {'Wands': 'Cancer', 'Cups': 'Libra', 'Swords': 'Capricorn', 'Pentacles': 'Aries'}
ORDER = {}  # card id -> its place in Book T's order (1-78), set in main()
RING_R = 12  # the ring's radius on the 560-wide card


def lon(sign, deg=0):
    return SIGNS.index(sign) * 30 + deg


def sky_arcs(node):
    """The card's part of the sky as (start, end) longitudes (0 = 0° Aries)."""
    m, cat = node['metadata'], node['category']
    if cat == 'aces' or (cat == 'courts' and m.get('rank') == 'Princess'):
        a = lon(QUADRANT_FROM[m['suit']])
        return [(a, a + 90)]
    if cat == 'courts':
        rm = re.match(r'\s*(\d+)\D+?([A-Z][a-z]+)\s*\W+\s*(\d+)\D+?([A-Z][a-z]+)', m.get('rules', ''))
        return [(lon(rm.group(2), int(rm.group(1))), lon(rm.group(4), int(rm.group(3))))]
    if cat == 'decans':
        a = 120 + 10 * (ORDER[node['id']] - 21)  # the small cards run from 0° Leo, ten degrees each
        return [(a, a + 10)]
    signs = []
    for part in re.split(r'\s+and\s+', m.get('attribution', '')):
        part = part.strip()
        signs += [part] if part in SIGNS else PLANET_SIGNS.get(part, ELEMENT_SIGNS.get(part, []))
    return [(lon(x), lon(x) + 30) for x in dict.fromkeys(signs)]


def arc_path(cx, cy, r, a0, a1):
    """An SVG arc from longitude a0 to a1, clockwise, 0° Leo at the top."""
    import math
    span = (a1 - a0) % 360 or 360
    def pt(L):
        t = math.radians(((L - 120) % 360) - 90)
        return cx + r * math.cos(t), cy + r * math.sin(t)
    (x0, y0), (x1, y1) = pt(a0), pt(a0 + min(span, 359.9))
    return 'M%s %s A%s %s 0 %d 1 %s %s' % (f(x0), f(y0), f(r), f(r), 1 if span > 180 else 0, f(x1), f(y1))


def ring_mark(node, cx, cy, r=RING_R, line=GOLD, num=GOLD_LIGHT, shadow=True, w=1.0):
    n = ORDER[node['id']]
    ri = r * 0.74
    arcs = ''.join('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'
                   % (arc_path(cx, cy, ri, a0, a1), line, f(1.7 * w)) for a0, a1 in sky_arcs(node))
    return ('<g class="ring"%s><circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>'
            '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s" opacity=".45"/>%s'
            '<text x="%s" y="%s" font-size="%s" text-anchor="middle" fill="%s" font-family="%s">%d</text></g>'
            % (' filter="url(#sh)"' if shadow else '', f(cx), f(cy), f(r), line, f(1.2 * w), f(cx), f(cy), f(ri), line, '.6' if w == 1 else f(0.6 * w), arcs,
               f(cx), f(cy + r * 0.3), f(r * (0.85 if n < 10 else 0.7)), num, SERIF, n))


# The ring on its own, for the printed booklet (Nov 27 2026, her ask: "a sort of thumbnail ... so that
# other booklets can have their own"): a booklet entry names it as its `icon` in metadata.print.booklet,
# and the print draws any icon beside the title; nothing about rings lives in the app.
RINGS = os.path.join(ROOT, 'tarot', 'book-t', 'rings')
RING_URL = 'https://tarot.recursive.eco/tarot/book-t/rings/%s.svg'
RING_INK = '#3d5588'


def wheel_svg():
    """The zodiac as the rings draw it, large, with the signs: 0° Leo at the top, clockwise."""
    import math
    c, r = 300, 270
    ri = r * 0.74
    parts = ['<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="6"/>' % (c, c, r, RING_INK),
             '<circle cx="%d" cy="%d" r="%s" fill="none" stroke="%s" stroke-width="2" opacity=".5"/>' % (c, c, f(ri), RING_INK)]
    for k, sign in enumerate(SIGNS):
        t = math.radians(((k * 30 - 120) % 360) - 90)
        parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" opacity=".6"/>'
                     % (f(c + ri * 0.86 * math.cos(t)), f(c + ri * 0.86 * math.sin(t)), f(c + r * math.cos(t)), f(c + r * math.sin(t)), RING_INK))
        m = math.radians(((k * 30 + 15 - 120) % 360) - 90)
        parts.append(ico.glyph(sign, c + (ri + r) / 2 * math.cos(m), c + (ri + r) / 2 * math.sin(m), 34, RING_INK))
    # the sun's way round: a small arrow inside, clockwise from the top
    parts.append('<path d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (arc_path(c, c, ri * 0.62, 120, 170), RING_INK))
    t = math.radians(50 - 90)
    ax, ay = c + ri * 0.62 * math.cos(t), c + ri * 0.62 * math.sin(t)
    parts.append('<circle cx="%s" cy="%s" r="5" fill="%s"/>' % (f(ax), f(ay), RING_INK))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600" role="img">'
            '<title>The zodiac as the rings draw it: Leo at the top, the signs clockwise</title>%s</svg>\n' % ''.join(parts))


def ring_icon_svg(node):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100" role="img">'
            '<title>%d · %s</title>%s</svg>\n'
            % (ORDER[node['id']], escape(node['name']), ring_mark(node, 50, 50, 44, RING_INK, RING_INK, False, 3.0)))


def text_width(s, size, italic=True, spacing=0.0):
    """About how wide a line is (DejaVu Serif's metrics, the print's font), for placing the ring after it."""
    try:
        from PIL import ImageFont
        here = os.path.dirname(os.path.abspath(__file__))
        for p in (os.path.join(here, 'fonts', 'DejaVuSerif-Italic.ttf'),):
            if os.path.exists(p):
                return ImageFont.truetype(p, 100).getlength(s) * size / 100 + spacing * len(s)
    except Exception:
        pass
    return 0.52 * size * len(s) + spacing * len(s)


# ── a card ──────────────────────────────────────────────────────────────────────────────────────

TOP_Y = 62       # the top band's centre line
SIGN_Y = 898     # the bottom medallion's centre
SIDE_L, SIDE_R = 84, W - 84


def symbols(node, top_fill, bot_fill):
    """The top band, the bottom medallion row, the subtitle and a plain description."""
    m = node['metadata']
    cat = node['category']
    out, desc = [], []
    if cat == 'keys':
        letter = ico.HEBREW[m['hebrew_letter']]
        attrs = [a.strip() for a in re.split(r'\band\b', m['attribution'])]
        if len(attrs) == 1:
            out.append(rule(TOP_Y, 130, W - 130))
            out.append(medallion(CX, TOP_Y, 40, top_fill) + g_glyph(attrs[0], CX, TOP_Y, 52))
        else:
            out.append(rule(TOP_Y, 130, W - 130))
            out.append(cartouche(CX, TOP_Y, 150, 80, top_fill))
            out.append(g_glyph(attrs[0], CX - 36, TOP_Y, 44) + g_glyph(attrs[1], CX + 36, TOP_Y, 44))
        out.append(text(SIDE_L, TOP_Y + 11, ico.ROMAN[m['key_number']], 30, GOLD_LIGHT))
        out.append(text(SIDE_R, TOP_Y - 4, 'Path', 14, GOLD_LIGHT, True))
        out.append(text(SIDE_R, TOP_Y + 20, str(m['tree_path']), 24, GOLD_LIGHT))
        out.append(medallion(CX, SIGN_Y, 34, bot_fill) + g_glyph(letter, CX, SIGN_Y, 44))
        out.append(text(CX - 52, SIGN_Y + 7, m['hebrew_translit'], 18, GOLD_LIGHT, True, 'end'))
        out.append(text(CX + 52, SIGN_Y + 7, m['attribution'], 18, GOLD_LIGHT, True, 'start'))
        sub = m['card_name_1912']
        desc.append('Above, %s, the Key\'s attribution; below, the letter %s (%s); Key %s, Path %d.'
                    % (m['attribution'], m['hebrew_translit'], m['hebrew_letter'], ico.ROMAN[m['key_number']], m['tree_path']))
        return out, sub, desc
    el = m['element']
    letter = ico.RANK_LETTER[m['rank']] if cat == 'courts' else ico.tetragrammaton(node)
    out.append(rule(TOP_Y, 130, W - 130))
    out.append(g_glyph(letter, SIDE_L, TOP_Y, 44))
    out.append(g_glyph(el, SIDE_R, TOP_Y, 40))
    if cat == 'decans':
        above, below, _, sentence = ico.decan_order(node)
        out.append(medallion(CX, TOP_Y, 40, top_fill) + g_glyph(above, CX, TOP_Y, 50))
        out.append(medallion(CX, SIGN_Y, 34, bot_fill) + g_glyph(below, CX, SIGN_Y, 42))
        sub = '%s · %s · %s' % (m['card_name_1912'], m['decan'], m['sephirah'])
        desc.append('%s above the painting and %s below, as Book T places them: "%s"' % (above, below, sentence))
    elif cat == 'aces':
        out.append(medallion(CX, TOP_Y, 40, top_fill) + g_glyph(el, CX, TOP_Y, 48))
        out.append(medallion(CX, SIGN_Y, 34, bot_fill) + g_glyph(ico.SUIT_LETTER[m['suit']], CX, SIGN_Y, 40))
        sub = '%s · the Root · %s' % (m['card_name_1912'], m['sephirah'])
        desc.append('The root of %s: its element above, its letter of the Name below.' % el)
    else:  # courts
        seph = COURT_SEPHIRAH[m['rank']]
        out.append(cartouche(CX, TOP_Y, 196, 80, top_fill))
        out.append(mini_tree(CX - 56, TOP_Y - 1, 50, seph))
        out.append(text(CX + 22, TOP_Y + 7, seph, 19, GOLD_LIGHT, True))
        desc.append('Above, the court\'s place on the Tree of Life, %s; the corners give its letter of the Name and its suit\'s element.' % seph)
        rm = re.match(r'\s*(\d+)\D+?([A-Z][a-z]+)\s*\W+\s*(\d+)\D+?([A-Z][a-z]+)', m.get('rules', ''))
        if rm:
            _, s1, _, s2 = rm.groups()
            d1, d2 = ico.text_degree(node, s1), ico.text_degree(node, s2)
            out.append(cartouche(CX, SIGN_Y, 236, 64, bot_fill))
            out.append(text(CX - 98, SIGN_Y + 6, '%s°' % d1, 17, GOLD_LIGHT, False, 'start'))
            out.append(g_glyph(s1, CX - 40, SIGN_Y, 36))
            out.append('<path d="M%s %s L%s %s M%s %s L%s %s L%s %s" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                       % (f(CX - 12), f(SIGN_Y), f(CX + 12), f(SIGN_Y), f(CX + 6), f(SIGN_Y - 6), f(CX + 12), f(SIGN_Y),
                          f(CX + 6), f(SIGN_Y + 6), GOLD))
            out.append(g_glyph(s2, CX + 40, SIGN_Y, 36))
            out.append(text(CX + 98, SIGN_Y + 6, '%s°' % d2, 17, GOLD_LIGHT, False, 'end'))
            desc.append('%s; rules from %s° %s to %s° %s, as Book T counts.' % (m['element_in_element'], d1, s1, d2, s2))
        else:
            # The Princesses rule a quadrant of the heavens around the North Pole.
            out.append(medallion(CX, SIGN_Y, 34, bot_fill))
            out.append('<g filter="url(#sh)" fill="none" stroke="%s" stroke-width="2.5"><path d="M%s %s L%s %s A36 36 0 0 1 %s %s Z" fill="%s" fill-opacity=".25"/>'
                       '<circle cx="%s" cy="%s" r="3" fill="%s"/></g>'
                       % (GOLD_LIGHT, f(CX - 16), f(SIGN_Y + 16), f(CX - 16), f(SIGN_Y - 20), f(CX + 20), f(SIGN_Y + 16),
                          GOLD_LIGHT, f(CX - 16), f(SIGN_Y + 16), GOLD_LIGHT))
            out.append(text(CX + 46, SIGN_Y + 6, 'the Pole', 15, GOLD_LIGHT, True, 'start'))
            desc.append('%s; rules %s.' % (m['element_in_element'], m['rules']))
        sub = '%s · %s · %s' % (m['card_name_1912'], m['element_in_element'], seph)
    return out, sub, desc


def card_svg(node, url, data, top, bot):
    parts, sub, desc = symbols(node, top, bot)
    lines, second = title_lines(node['name'])
    tw = W - 90
    if second:
        cap = (text(CX, 960, lines[0], fit(lines[0], tw, 26)) +
               text(CX, 983, second, fit(second, tw, 17), CREAM, True))
    else:
        cap = text(CX, 968, lines[0], fit(lines[0], tw, 29))
    # The italic line and the ring after it, centred as one (Nov 27 2026); the line is anchored at its
    # end, so a renderer with narrower letters only leaves a little more room on the left.
    sy = 1004 if second else 996
    ss = fit(sub, tw - 2 * RING_R - 10, 15)
    total = text_width(sub, ss, spacing=.3) + 8 + 2 * RING_R
    x_end = CX - total / 2 + text_width(sub, ss, spacing=.3)
    cap += text(x_end, sy, sub, ss, GOLD_LIGHT, True, 'end', spacing=.3)
    cap += ring_mark(node, x_end + 8 + RING_R, sy - ss * 0.33)
    desc.append('Its ring: number %d in Book T\'s order, with its part of the zodiac lit.' % ORDER[node['id']])
    title = '%s: %s (Book T deck, painted with its symbols)' % (node['name'], sub)
    head = (
        '<defs>'
        '<linearGradient id="band" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
        '<filter id="sh" x="-30%%" y="-30%%" width="160%%" height="160%%"><feDropShadow dx="0" dy="1.2" stdDeviation="1.3" flood-color="#000" flood-opacity=".7"/></filter>'
        '<clipPath id="win"><rect x="%s" y="%s" width="%s" height="%s" rx="6"/></clipPath>'
        '</defs>'
        '<rect width="%d" height="%d" rx="20" fill="url(#band)"/>'
        '<rect x="9" y="9" width="%d" height="%d" rx="14" fill="none" stroke="%s" stroke-width="2.5"/>'
        '<rect x="16" y="16" width="%d" height="%d" rx="10" fill="none" stroke="%s" stroke-width="1" opacity=".55"/>'
        '<image href="%s" x="%s" y="%s" width="%s" height="%s" preserveAspectRatio="xMidYMid slice" clip-path="url(#win)"/>'
        '<rect x="%s" y="%s" width="%s" height="%s" rx="6" fill="none" stroke="%s" stroke-width="3"/>'
        '<rect x="%s" y="%s" width="%s" height="%s" rx="9" fill="none" stroke="%s" stroke-width="1" opacity=".6"/>'
        % (top, bot, f(PX), f(PY), f(PW), f(PH), W, H, W - 18, H - 18, GOLD, W - 32, H - 32, GOLD,
           data, f(PX), f(PY), f(PW), f(PH), f(PX), f(PY), f(PW), f(PH), GOLD,
           f(PX - 5), f(PY - 5), f(PW + 10), f(PH + 10), GOLD))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d" '
            'data-painting="%s" data-top="%s" data-bottom="%s" data-embed="%d">\n'
            '<title id="t">%s</title>\n<desc id="d">%s The painting: %s (AI painting from Book T\'s words, prompt by PlayfulProcess, CC BY-SA 4.0). '
            'Glyphs drawn for recursive-tarot (CC BY-SA 4.0); composed by scripts/build_book_t_painted_symbols.py.</desc>\n'
            '%s\n%s\n%s\n</svg>\n'
            % (W, H, W, H, escape(url), top, bot, EMBED_W, escape(title), escape(' '.join(desc)), escape(url),
               head, '\n'.join(parts), cap))


# ── the grammar ─────────────────────────────────────────────────────────────────────────────────

def with_illustration(node):
    """The official picture (her words, Oct 21 2026: "let's make these cards the official ones"): this
    set's entry goes first in `metadata.illustrations`, carries `is_primary`, and is the node's
    `image_url`. The other sets stay in the list, in their order, one tap away."""
    m = node['metadata']
    entry = {'url': WEB_URL % node['id'], 'svg': URL % node['id'], 'artist': ARTIST % painter(node), 'edition': EDITION, 'license': 'CC-BY-SA-4.0',
             'is_primary': True}
    ills = [dict(i) for i in (m.get('illustrations') or []) if i.get('edition') != EDITION]
    for i in ills:
        i.pop('is_primary', None)
    m['illustrations'] = [entry] + ills
    node['image_url'] = WEB_URL % node['id']


def sync_web(ids, check):
    """Render each card's SVG to WEB/<id>.webp when the SVG changed since the last render; return the
    ids that were (or, with check, would be) rendered."""
    import hashlib
    stamps = json.load(open(WEB_STAMP, encoding='utf-8')) if os.path.exists(WEB_STAMP) else {}
    todo = []
    for i in ids:
        sha = hashlib.sha1(open(os.path.join(OUT, i + '.svg'), 'rb').read()).hexdigest()
        if stamps.get(i) != sha or not os.path.exists(os.path.join(WEB, i + '.webp')):
            todo.append((i, sha))
    if check or not todo:
        return [i for i, _ in todo]
    import resvg_py
    from PIL import Image
    os.makedirs(WEB, exist_ok=True)
    for i, sha in todo:
        png = bytes(resvg_py.svg_to_bytes(svg_path=os.path.join(OUT, i + '.svg'), width=WEB_W))
        Image.open(io.BytesIO(png)).save(os.path.join(WEB, i + '.webp'), 'WEBP', quality=86, method=6)
        stamps[i] = sha
    with open(WEB_STAMP, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps(dict(sorted(stamps.items())), indent=1) + '\n')
    return [i for i, _ in todo]


def render_pngs(ids, out_dir):
    import resvg_py
    from PIL import Image
    os.makedirs(out_dir, exist_ok=True)
    files = []
    for i in ids:
        p = os.path.join(out_dir, i + '.png')
        png = resvg_py.svg_to_bytes(svg_path=os.path.join(OUT, i + '.svg'), width=560)
        open(p, 'wb').write(bytes(png))
        files.append(p)
    if len(files) > 1:
        cols = 8 if len(files) > 8 else 3
        tw, th = (175, 312) if len(files) > 8 else (420, 750)
        half = (len(files) + 1) // 2 if len(files) > 8 else len(files)
        for k, chunk in enumerate([c for c in (files[:half], files[half:]) if c]):
            rows = (len(chunk) + cols - 1) // cols
            sheet = Image.new('RGB', (cols * tw, rows * th), 'white')
            for j, p in enumerate(chunk):
                im = Image.open(p).convert('RGB').resize((tw - 6, th - 6), Image.LANCZOS)
                sheet.paste(im, ((j % cols) * tw + 3, (j // cols) * th + 3))
            sheet.save(os.path.join(out_dir, '_sheet-%d.png' % (k + 1)))
    print('[build_book_t_painted_symbols] %d PNGs in %s' % (len(files), out_dir))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--only', default='')
    ap.add_argument('--png', default='')
    a = ap.parse_args()
    only = set(x for x in a.only.split(',') if x)
    cur_json = open(DECK, encoding='utf-8').read()
    g = json.loads(cur_json)
    cards = [n for n in g['nodes'] if n.get('category') in ('aces', 'courts', 'decans', 'keys')]
    if len(cards) != 78:
        raise SystemExit('expected 78 cards, found %d' % len(cards))
    ORDER.update({n['id']: i + 1 for i, n in enumerate(cards)})
    stale, done = [], []
    if not a.check:
        os.makedirs(OUT, exist_ok=True)
    for n in cards:
        if only and n['id'] not in only:
            continue
        url = painting_url(n)
        p = os.path.join(OUT, n['id'] + '.svg')
        got = reuse(p, url)
        if not got:
            if a.check:
                stale.append(n['id'])
                continue
            got = embed(url)
        svg = card_svg(n, url, *got)
        old = open(p, encoding='utf-8').read() if os.path.exists(p) else None
        if old != svg:
            stale.append(n['id'])
            if not a.check:
                with open(p, 'w', encoding='utf-8', newline='\n') as fh:
                    fh.write(svg)
        done.append(n['id'])
    if not only:
        for n in cards:
            with_illustration(n)
        # the booklet's ring icons, one per card, and the wheel that explains them
        if not a.check:
            os.makedirs(RINGS, exist_ok=True)
        wp = os.path.join(RINGS, 'wheel.svg')
        if (open(wp, encoding='utf-8').read() if os.path.exists(wp) else None) != wheel_svg():
            stale.append('rings/wheel')
            if not a.check:
                with open(wp, 'w', encoding='utf-8', newline='\n') as fh:
                    fh.write(wheel_svg())
        for n in cards:
            rp = os.path.join(RINGS, n['id'] + '.svg')
            want = ring_icon_svg(n)
            have = open(rp, encoding='utf-8').read() if os.path.exists(rp) else None
            if have != want:
                stale.append('rings/' + n['id'])
                if not a.check:
                    with open(rp, 'w', encoding='utf-8', newline='\n') as fh:
                        fh.write(want)
    stale += ['web/' + i for i in sync_web(done, a.check)]
    out_json = json.dumps(g, ensure_ascii=False, indent=2) + '\n'
    grammar_stale = not only and out_json != cur_json
    if a.check:
        ok = not stale and not grammar_stale
        print('[build_book_t_painted_symbols] --check: %s' % ('up to date (78 cards)' if ok else
              'out of date (%d pictures%s); run: python scripts/build_book_t_painted_symbols.py'
              % (len(stale), ', the grammar' if grammar_stale else '')))
        sys.exit(0 if ok else 1)
    if grammar_stale:
        with open(DECK, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(out_json)
    print('[build_book_t_painted_symbols] %d pictures written%s' % (len(stale), ', grammar updated' if grammar_stale else ''))
    if a.png:
        render_pngs(done, a.png)


if __name__ == '__main__':
    main()
