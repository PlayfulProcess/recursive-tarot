# -*- coding: utf-8 -*-
"""Build tarot/book-t/grammar.json: Book T's own 78 cards, in Book T's own order, with no pictures.

  python scripts/build_book_t_deck.py           # write (keeps any picture already added)
  python scripts/build_book_t_deck.py --check   # write nothing; exit 1 if the deck is out of date

PlayfulProcess, Oct 8 2026: "this makes it seem as the book T is RWS, which is not. so lets build
the book T and leave the illustrations to be filled slowly by me as we work on them, dont repeat
numbers in the rendering."

Source: Book T as printed in *The Equinox* I(8), 1912 (public domain), from
research/sources/book-t-equinox-1912.txt with the reading page's corrections from the scan
(scripts/build_book_t_page.py FIXES), parsed by scripts/import_book_t_1912.py.

  * Order and numbers: Book T's own list, "The Titles of the Symbols" (pp. 147-152): 1-4 the
    Aces, 5-20 the court cards, 21-56 the small cards in decan order from Leo, 57-78 the Keys.
    `metadata.number` is the card's own number (coordinator's call, Oct 8 2026): a Key's number
    as Book T prints it in 1912 (the Fool 0, Justice 8, Fortitude 11), a small card's pip, 1 for
    an Ace; the court cards have none. The place in the list of 78 is `metadata.book_t_no`.
  * Names: Book T's title, never a number (Keys "Daughter of the Lords of Truth: the Ruler of the
    Balance", courts "Lord of the Flame and the Lightning: the King of the Spirits of Fire",
    small cards "Lord of Strife", Aces "Root of the Powers of Fire"). The courts are Knight,
    Queen, Prince, Princess.
  * Text: `Book T (1912)` verbatim; `In Book T's table` (the row of Book T's own table: name,
    title, letter, decan); `Correspondences`, the short attribution facts shared with the
    Golden Dawn deck (tarot/golden-dawn-book-t-tarot), which keeps the Rider-Waite-Smith pictures.
  * Pictures: PlayfulProcess's, not this script's (first set Oct 10 2026: SVG line art traced from
    AI paintings, see tarot/book-t/PROMPTS.md). A re-run keeps every `image_url`,
    `metadata.illustrations`, and any section this script does not write, so pictures and notes
    added later (by hand or by recursive.eco sync) survive.
"""
import argparse, copy, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import import_book_t_1912 as IB  # noqa: E402
import build_book_t_page as BP  # noqa: E402
import build_book_t_iconography as ICO  # noqa: E402  (text_degree: the degree Book T's own sentence gives)

OUT = os.path.join(ROOT, 'tarot', 'book-t', 'grammar.json')
GD = os.path.join(ROOT, 'tarot', 'golden-dawn-book-t-tarot', 'grammar.json')
SITE = 'https://tarot.recursive.eco'
PAGE = SITE + '/pages/book-t.html'
ILL = 'If ill dignified'
# Her Oct 28 2026 word: each card shows its Rider-Waite-Smith counterpart, linked to that card in the
# RWS deck on recursive.eco, with Pamela Colman Smith's picture (1909, public domain). The RWS deck and
# the GD deck share card ids; Book T's own 1912 list pairs its Prince with the King and its Princess with
# the Knave, and its Key numbers 8 and 11 with Justice and Strength, which gd_id already follows.
RWS = os.path.join(ROOT, 'tarot', 'rider-waite-smith-pictorial-key', 'grammar.json')
RWS_APP_ID = '48b91a88-13ad-4e7f-934c-ab01d125fc8a'
RWS_SECTION = 'Rider-Waite-Smith (1909)'
# Our label on the Correspondences section (Dec 9 2026, her word: say which meanings are ours).
# Dec 16 2026 (her word: "a metadata hidden under an information icon ... so it does not crowd
# too much the content"): the label and the attribution asides fold behind recursive.eco's info
# icon ("> [!info]", recursive-eco lib/grammar/info-notes.ts).
CORR_HEADER = ("> [!info]\n> Our note: the Golden Dawn's attributions (letter, path, sephirah, planet, sign) "
               "as the Order taught them, gathered and explained in our words. Book T's own 1912 text is "
               "the section above.")


def fold_asides(text):
    """A paragraph that is all one italic aside in parentheses becomes an info note."""
    out = []
    for para in text.split('\n\n'):
        m = re.fullmatch(r'\*\((.+)\)\*', para.strip(), re.S)
        out.append('> [!info]\n> ' + m.group(1).replace('\n', '\n> ') if m else para)
    return '\n\n'.join(out)
PARA = chr(10) * 2
OWNED = ('Book T (1912)', ILL, "In Book T's table", 'Correspondences', RWS_SECTION)



# The printed booklet's opening (Nov 10 2026): how to read with this deck. Book T's rule is quoted
# from the 1912 text as the deck description quotes it; the rest is this site's own plain guidance.
# The credits card's words (the Oct 28 2026 colophon card's, print/book-t-proof/colophon-900x1500.png).
PRINT_CREDITS = """The Golden Dawn's own cards.

The text: Book T, the Golden Dawn's tarot manuscript, as printed in The Equinox I(8), 1912. Public domain.

The paintings: AI-assisted, painted from Book T's own words; prompts by PlayfulProcess.

The frames: glyphs of planets, signs, elements and Hebrew letters drawn for this deck, set where Book T places them.

The order: Book T's own: four Aces, sixteen courts, thirty-six small cards from Leo, twenty-two Keys. No reversals.

Prompts, glyphs and design: PlayfulProcess. Licensed CC BY-SA 4.0: share and adapt with credit, under the same licence."""

BOOKLET_FRONT = """These are Book T's 78 cards in the Golden Dawn's own order: four Aces, sixteen court cards, thirty-six small cards from Leo, twenty-two Keys. Each is painted from Book T's words and framed with the symbols Book T places on it. The words for each card in this booklet are Book T's own, as printed in The Equinox in 1912.

Read to know yourself, not to surrender yourself. A card starts a conversation with what is already alive in you, so hold what you find loosely, author its meaning yourself, and keep the choice your own. Relate to the card; never obey it.

Three cards. Shuffle, hold your question if you have one, and lay three cards left to right. The first is Structures: the patterns or beliefs under the situation. The second is Process: how things are unfolding now. The third is Possibilities: resources or views to consider.

Book T has no reversed cards. A card's meaning turns on its dignity, and its dignity on the cards beside it. The same element strengthens it. Book T names the other pairs by their suits: "Swords are inimical to Pentacles. Wands are inimical to Cups. Swords are friendly with Cups and Wands. Wands are friendly with Swords and Pentacles." And "if a card fall between two other which are mutually contrary, it is not much affected by either." Where a card's words say "if ill dignified", read that side when its neighbours oppose it.

Look at the painting before you read the words. Ask what you recognise in it, what you resist, and what you would choose.

Scan the code on the cover to read your own cards with a photo and the recursive.eco assistant, to lay three cards on screen when your deck is not with you, or to read the whole of Book T: tarot.recursive.eco/printed"""


# ── The printed booklet's words (Nov 10 2026) ───────────────────────────────────────────────────────
# TGC's tarot booklet holds 40 pages; Book T's whole text for 78 cards needs about 52. The card shows
# its picture, so the booklet keeps each card's MEANING in Book T's own words and leaves out the
# passages that describe the picture: Keys whole; Aces their "It implies / symbolizes" lines; the
# small cards what follows the line naming their decan's planet and sign; court cards their
# "He is / She is" sentences and their element and title lines. Angel names and Hebrew letters are
# left out (the print font may lack them); a bracketed gloss beside a letter is kept. Then the
# card's "If ill dignified" words. Stored as metadata.print_booklet; recursive.eco's print tool
# prefers it to a section for the booklet. The whole text stays on the card and online.
HEB = re.compile(r'[֐-׿]')
def paras(t):
    ps = [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]
    return [p for p in ps if not p.startswith('*Book T, 1912')]
def caps_start(p):
    ws = re.sub(r'^[^A-Za-z]+', '', p).split(' ')[:2]
    return any(len(w) >= 2 and w.isupper() for w in ws)
def sentences(p):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])', p) if s.strip()]
def _brief(node):
    t = node['sections']['Book T (1912)']
    ps = paras(t)
    nid = node['id']
    out = []
    if nid.startswith('key-'):
        out = ps
    elif nid.endswith('-ace'):
        out = [p for p in ps if re.match(r'^It (implies|symboli[sz]es|represents|shows|signifies|is the)', p) and 'surmounted' not in p] or ps[-1:]
    elif any(nid.endswith(s) for s in ('-knight', '-queen', '-prince', '-princess')):
        for p in ps:
            if p.startswith('Note that the Kings'): continue
            if caps_start(p):
                out += [s for s in sentences(p) if re.match(r'^(He|She|They) (is|are)\b|^(If|When|Unless)\b', s)]
            elif re.match(r'^(He|She|They) (is|are)\b|^(If|When|Unless)\b|^(Fire|Water|Air|Earth) of (Fire|Water|Air|Earth)|^(The )?(King|Queen|Prince|Princess|Emperor|Empress)\b', p):
                out.append(p)
    else:
        MARK = re.compile(r'(Saturn|Jupiter|Mars|Sun|Venus|Mercury|Moon)\b[^.]{0,40}\b(Aries|Taurus|Gemini|Cancer|Leo|Virgo|Libra|Scorpio|Sagittarius|Capricorn|Aquarius|Pisces)|(Aries|Taurus|Gemini|Cancer|Leo|Virgo|Libra|Scorpio|Sagittarius|Capricorn|Aquarius|Pisces)\b[^.]{0,40}\b(Saturn|Jupiter|Mars|Sun|Venus|Mercury|Moon)\b|representing the Decan')
        idx = max([i for i, p in enumerate(ps) if MARK.search(p) and not p.startswith(('This Decan', 'Herein'))] or [0])
        sents = sentences(ps[idx])
        k = max([j for j, x in enumerate(sents) if MARK.search(x)] or [-1])
        head = ' '.join(sents[k + 1:])
        out = ([head] if head else []) + ps[idx + 1:]
    kept = []
    for p in out:
        if p.startswith(('Herein rule', 'This Decan', 'Herein')) or p.endswith('thus arranged.'): continue
        if HEB.search(p):
            m = re.search(r'\(([^)]+)\)', p)
            if m: kept.append(m.group(1).strip().rstrip('.') + '.')
            continue
        kept.append(p)
    out = kept
    return '\n\n'.join(out)

def booklet_meaning(nid, sections):
    text = _brief({'id': nid, 'sections': sections})
    ill = sections.get(ILL, '')
    ill = '\n\n'.join(p.strip() for p in re.split(r'\n\s*\n', ill) if p.strip() and not p.strip().startswith('*'))
    return (text + ('\n\n' + ill if ill else '')).strip()

def rws_section(node):
    """The RWS card beside a Book T card: a link to it in the RWS deck, and its picture (linked too)."""
    name = re.sub(r'^\d+ — ', '', node['name'])
    url = 'https://recursive.eco/play?id=%s&mode=cards&node=%s' % (RWS_APP_ID, node['id'])
    line = "Waite and Smith's card for it: [%s](%s), drawn by Pamela Colman Smith, 1909 (public domain)." % (name, url)
    img = node.get('image_url') or ''
    return line + ('\n\n[![%s, Rider-Waite-Smith](%s)](%s)' % (name, img, url) if img else '')
# Her Oct 28 2026 word: the card shows Book T's words only; Crowley's notes ("[...]") and our notes
# ("‹...›", where the printed page has a glyph or a figure) leave the cards and are listed once, in the
# deck's description, so a reader and the assistant still know of them.
HEADER = "*Book T, 1912 · [the original](https://tarot.recursive.eco/pages/book-t.html), public domain*"
# The 1912 printing's footnote on the court cards' names stands above the first court card's text. It is
# the printing's note, not the card's (her Dec 8 2026 word), so it leaves the card like Crowley's notes.
COURT_FOOTNOTE = 'Note that the Kings are now called Knights'
NOTE_RE = re.compile(r'\s*(\[(?:[A-Z][^\]]*)\](?!\()|‹[^›]*›)')


def take_notes(card, text, notes):
    """The text without its notes; each note is added to `notes` as (card, kind, note)."""
    def cut(m):
        n = m.group(1)
        notes.append((card, 'Crowley' if n.startswith('[') else 'ours', n[1:-1]))
        return ''
    return re.sub(r' +([.,;:])', r'\1', NOTE_RE.sub(cut, text))


def notes_md(notes):
    rows = []
    for card, kind, n in notes:
        if kind == 'Crowley':
            rows.append('- **%s**: Crowley\'s note, "%s"' % (card, n))
        elif kind == 'footnote':
            rows.append('- **%s**: a footnote of the 1912 printing on the court cards\' names, "%s" Which '
                        'Rider-Waite-Smith card each court card can be paired with, and why, is on each court '
                        'card, under Waite.' % (card, n))
        else:
            fig = n.split(': ', 1)[1] if ': ' in n else None
            rows.append('- **%s**: the printed page has %s here' % (card, 'a figure, %s,' % fig if fig else 'the %s glyph' % n))
    return ('\n\n**Notes on the text.** Left off the cards above, so each card reads as Book T printed it:\n\n'
            + '\n'.join(rows) + '\n')


ILL_HEADER = "*Book T (1912): its words for the card when it falls ill dignified, set apart from its text*"

# The transcription's key names, where the 1912 scan reads otherwise (p.151).
KEY_NAME_FIX = {'The Hanged': 'The Hanged Man', 'The Judgement': 'The Judgment'}
WORD = {1: 'Ace', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight',
        9: 'Nine', 10: 'Ten'}
RANK_1912 = {'Knight': 'Knight', 'Queen': 'Queen', 'King': 'Prince', 'Knave': 'Princess'}
GD_RANK_ID = {'Knight': 'knight', 'Queen': 'queen', 'King': 'king', 'Knave': 'page'}
ELEMENT = {'wands': 'Fire', 'cups': 'Water', 'swords': 'Air', 'pentacles': 'Earth'}
# A Key's element, for reading by elemental dignity: its attribution's element. The three elemental Keys
# take their element; a sign Key its sign's triplicity; a planet Key the planet's elemental temperament in
# the old astrology (Saturn cold and dry, Earth; Jupiter warm and moist, Air; Mars and the Sun hot and dry,
# Fire; Venus and the Moon cold and moist, Water; Mercury, Air). The planet table is our choice, the same
# one the linocut's inks use (build_book_t_linocut.py ELEMENT_OF); the tradition varies. Judgment ("Spirit
# and Fire") reads as Fire, the Universe ("Earth and Saturn") as Earth.
KEY_ELEMENT_OF = {'Saturn': 'Earth', 'Jupiter': 'Air', 'Mars': 'Fire', 'Sun': 'Fire', 'Venus': 'Water',
                  'Mercury': 'Air', 'Moon': 'Water', 'Aries': 'Fire', 'Leo': 'Fire', 'Sagittarius': 'Fire',
                  'Taurus': 'Earth', 'Virgo': 'Earth', 'Capricorn': 'Earth', 'Gemini': 'Air', 'Libra': 'Air',
                  'Aquarius': 'Air', 'Cancer': 'Water', 'Scorpio': 'Water', 'Pisces': 'Water',
                  'Fire': 'Fire', 'Water': 'Water', 'Air': 'Air', 'Earth': 'Earth'}
PLANETS = ('Saturn', 'Jupiter', 'Mars', 'Sun', 'Venus', 'Mercury', 'Moon')
SUIT_NAME = {'wands': 'Wands', 'cups': 'Cups', 'swords': 'Swords', 'pentacles': 'Pentacles'}
# The page's placeholders for a glyph or figure → this site's words, marked "‹...›" (the same
# words the Golden Dawn deck carries: import_book_t_1912.SITE_MARKS).
DOTS_MD = {ph: IB.site_note(k) for k, ph in BP.PLACEHOLDER.items()}

DESCRIPTION = """# Book T — the Golden Dawn's 78 cards

**[Order a printed copy on The Game Crafter](https://www.thegamecrafter.com/games/book-t:-the-golden-dawn-s-78-cards1)**: 78 cards, a tuck box and a 40-page booklet, at cost ($36.71, no markup).

**What this is:** the 78 tarot cards as the Golden Dawn's Book T (about 1888) describes them, each card in Book T's own words. **The pictures are new:** painted in October 2026 with an AI image model, each from Book T's words for that card, not from any old deck.

**Printed, and made on recursive.eco.** A printed copy of this deck (the 78 cards, a card of rules
and credits, and a booklet of Book T's meanings) is on The Game Crafter, sold at cost. The deck was made on [recursive.eco](https://recursive.eco), a
free place to make and use decks of cards, tarot first. There you can play a deck card by card and
draw a reading; lay out a spread, or make your own; make your own deck; share a deck or a reading
session, and work on a deck with other people; and send a deck you made to The Game Crafter to
print, as this one was. All of it can also be done by talking to an AI assistant: connect Claude or
Gemini to recursive.eco's MCP server, `https://recursive.eco/api/mcp`
([how to connect](https://recursive.eco/api/mcp/docs)), and ask it to build a deck, draw a spread
or get a deck ready to print. Quick links: [play this deck](https://recursive.eco/play?id=2000ad96-70c6-4aa4-a6fb-c22cce5e9cc7),
[every card, one page each](https://tarot.recursive.eco/book-t/),
[Book T's cards in the sky](https://tarot.recursive.eco/book-t/decans.html).

Book T is the Golden Dawn's own book of the tarot, set down mainly by S. L. MacGregor Mathers
around 1888 and kept for initiates. Crowley printed it in *The Equinox* I(8), London, 1912. It is
public domain.

This deck is Book T and only Book T: its order, its titles, its words. It is not the
Rider-Waite-Smith deck. Waite and Smith drew their pictures in 1909, from inside the same Order,
and those pictures sit in a deck of their own,
[Golden Dawn Tarot — Book T with Rider-Waite-Smith Imagery](https://tarot.recursive.eco/viewers/cards.html?src=../tarot/golden-dawn-book-t-tarot/grammar.json).

**Pictures (Oct 21 2026).** Every card is painted, with its Golden Dawn symbols (element, sign or
planet, Hebrew letter) drawn on the card and its name set as text under it. Each painting was
prompted from Book T's own words for that card; the earlier line art, iconography and linocut sets
stay under the sidebar's Selections → Pictures. Book T describes no picture for the twenty-two Keys, so their
prompts start from each Key's title. Each prompt, beside the Book T passage it comes from, is in
[the prompts file](https://github.com/PlayfulProcess/recursive-tarot/blob/main/tarot/book-t/PROMPTS.md).

**Decks painted from Book T.** Book T describes the cards in words; the printed Golden Dawn decks are
later painters' readings of it, listed on [one page](https://tarot.recursive.eco/pages/golden-dawn-decks.html).
The first complete one, Robert Wang's *Golden Dawn Tarot* (1977–78), was painted under Israel
Regardie's direction. Wang later called his own figures "badly drawn, strange little wooden
figures" and turned to a Jungian deck instead (his autobiography, *Expelled from Nursery School*,
2011, p. 20, [archived PDF](https://web.archive.org/web/2016/http://robertwangart.com/Expelled%20From%20Nursery%20School.pdf)).

## How the cards are set out

- **Order.** Book T's own list of the 78 titles: the four Aces, the sixteen court cards, the
  thirty-six small cards in the order of the decans (starting from Leo), then the twenty-two Keys.
- **Number.** Each card shows its own number: a small card its pip, an Ace 1, a Key the number
  Book T prints. The court cards have none. The Key numbers follow the 1912 printing, which
  numbers Justice 8 and Fortitude 11, the reverse of the Rider-Waite-Smith deck; what each source
  prints is set out in
  [Strength and Justice: the numbering](https://github.com/PlayfulProcess/recursive-tarot/blob/main/research/synthesis/strength-justice-numbering.md).
- **Name.** Each card is named by its Book T title: *Lord of Strife*, *Root of the Powers of
  Fire*, *Daughter of the Lords of Truth: the Ruler of the Balance*.
- **Court.** Knight, Queen, Prince, Princess. Book T's Knight rides a horse; its Prince drives a
  chariot; its Princess stands.

Every card carries the 1912 text, word for word. Crowley's few notes, the printing's footnote on the
court cards' names, and the places where the
printed page has a glyph or a figure instead of words, are kept off the cards and listed under
*Notes on the text* at the end of this description. The
whole book reads as one page at [Book T (1912)](https://tarot.recursive.eco/pages/book-t.html).

Watch the path walked: [the Golden Dawn Path](https://tarot.recursive.eco/pages/golden-dawn-path.html) lights the Tree of Life step by
step, down the Lightning Flash and up the Path of the Serpent, each Key on its path with its words here.

**Beside Book T (Oct 18 2026).** Two other public-domain writers from the Order's line sit under
it, each in a section of its own that names them: A. E. Waite, a member of the Golden Dawn, on
every card (*The Pictorial Key to the Tarot*, 1911; he describes the Rider-Waite-Smith picture),
and Paul Foster Case on each Key's Hebrew letter ([*An Introduction to the Study of the Tarot*,
1920](https://recursive.eco/play?id=2b99b34f-7c83-411b-9430-2a7376bb8134&pane=continuous), the whole booklet). Book T's own words are always the first section.

**Reading by the elements (Oct 20 2026).** Book T has no reversed cards. In the Golden Dawn's
way of reading, a card's meaning turns on its dignity, and its dignity on the cards beside it: the
same element strengthens it; Book T names the other pairs by their suits: "Swords are inimical to
Pentacles. Wands are inimical to Cups. Swords are friendly with Cups and Wands. Wands are friendly
with Swords and Pentacles." So the enemies are Air and Earth, Fire and Water; Air is friendly with
Water and with Fire, Fire with Air and with Earth; Book T does not pair Water with Earth either way.
"If a card fall between two other which are mutually contrary, it is not much affected by either."
Each card carries its element (`metadata.element`). A small card or an Ace has its suit's:
Wands Fire, Cups Water, Swords Air, Pentacles Earth. A court card is an element of an element (the
Queen of Wands is Water of Fire, kept as `element_in_element`); its suit's element, the second
word, is the one the neighbour rule reads, so the Queen of Wands reads as Fire. A Key has its
attribution's element: the three elemental Keys their own (the Fool Air, the Hanged Man Water,
Judgment Fire), a sign Key its sign's triplicity, and a planet Key the planet's temperament in the
old astrology: Saturn Earth, Jupiter Air, Mars and the Sun Fire, Venus and the Moon Water, Mercury
Air. That planet table is our choice; the tradition varies. Where Book T gives a card's meaning
when ill dignified, those words stand in a section of their own, *If ill dignified*. How a card
comes ill dignified, in Book T's own words: [Dignities](https://tarot.recursive.eco/pages/glossary.html#dignities).

**Where the pictures come from:** what survives of the Order's own cards, the published Golden
Dawn decks, and their rights: [Sources: Book T](https://tarot.recursive.eco/viewers/cards.html?src=../tarot/sources/grammar.json&item=sel-deck-book-t).

*Source: Book T, as printed in* The Equinox *I(8), 1912, pp. 143-210, from the transcription at
the-equinox.org, checked against [the scan](https://archive.org/details/IAPSOP-equinox_v1_n8_1912_Sep).
Built by `scripts/build_book_t_deck.py`.*
"""

GROUPS = [  # id, name, category, chapter anchor on the reading page, one line of this site's
    ('bt-aces', 'The four Aces', 'aces', 'aces',
     "Book T's first four symbols: the roots of the four elements."),
    ('bt-courts', 'The sixteen court cards', 'courts', 'courts',
     'Knight, Queen, Prince and Princess of each suit: an element within an element.'),
    ('bt-decans', 'The thirty-six small cards', 'decans', 'decans',
     'The Twos to the Tens, one for each decan of the zodiac, starting from Leo.'),
    ('bt-keys', 'The twenty-two Keys', 'keys', 'keys',
     'The trumps, each a Hebrew letter and a path on the Tree of Life.'),
]


def corrected_text():
    """The 1912 text with the reading page's corrections, without its page markers."""
    return BP.PG_RE.sub('', BP.load_source())


def titles(text):
    """Book T's list of the 78 titles: {no: dict}."""
    seg = text[text.find('THE TITLES OF THE SYMBOLS'):text.find('Such are the Titles')]
    rows = {}
    prose = re.sub(r'\s+', ' ', seg[:seg.find(' NO.')])
    for m in re.finditer(r'(\d+)\. The (Ace|Knight|Queen|King|Knave) of (\w+) is (?:called )?"?(.+?)"?\.? ?(?=\d+\. The |$)', prose):
        no, rank, suit, title = int(m.group(1)), m.group(2), m.group(3).lower(), m.group(4).strip().rstrip('."')
        rows[no] = dict(kind='ace' if rank == 'Ace' else 'court', rank=rank, suit=suit, title=title)
    cells = [c.strip().split('\n')[-1].strip() for c in seg[seg.find(' NO.'):].split('|')]
    cells = [c for c in cells if c]
    i = 0
    while i < len(cells):
        if not re.fullmatch(r'\d+\.?', cells[i]):
            i += 1
            continue
        no = int(cells[i].rstrip('.'))
        if 21 <= no <= 56:
            card, lord, planet, sign = cells[i + 1:i + 5]
            pip, suit = re.fullmatch(r'(\d+) of (\w+)', card).groups()
            rows[no] = dict(kind='small', pip=int(pip), suit=suit.lower(), title='Lord of ' + lord,
                            planet=planet, sign=sign)
            i += 5
        elif 57 <= no <= 78:
            key, name, title, _letter, attr = cells[i + 1:i + 6]
            title = re.sub(r',(?=\S)', ', ', title)      # "Power,the Prophet": the scan has the space
            rows[no] = dict(kind='key', key=int(key), card=KEY_NAME_FIX.get(name, name), title=title, attribution=attr)
            i += 6
        else:
            i += 1
    assert sorted(rows) == list(range(1, 79)), 'titles: got %d rows' % len(rows)
    return rows


def gd_id(r):
    """The matching card's id in the Golden Dawn deck (and on the reading page)."""
    if r['kind'] == 'key':
        return IB.MAJORS and 'major-%02d-%s' % (IB.BOOK_T_TO_DECK.get(r['key'], r['key']),
                                                IB.MAJORS[IB.BOOK_T_TO_DECK.get(r['key'], r['key'])])
    if r['kind'] == 'ace':
        return '%s-ace' % r['suit']
    if r['kind'] == 'court':
        return '%s-%s' % (r['suit'], GD_RANK_ID[r['rank']])
    return '%s-%02d' % (r['suit'], r['pip'])


def new_id(r):
    if r['kind'] == 'key':
        return 'key-%02d-%s' % (r['key'], re.sub(r'[^a-z]+', '-', r['card'].lower().replace('the ', '')).strip('-'))
    if r['kind'] == 'ace':
        return '%s-ace' % r['suit']
    if r['kind'] == 'court':
        return '%s-%s' % (r['suit'], RANK_1912[r['rank']].lower())
    return '%s-%02d' % (r['suit'], r['pip'])


def no_the(s):
    s = re.sub(r'^the ', '', s, flags=re.I)
    return s[:1].upper() + s[1:]


SENT_RE = re.compile(r'[^.!?]*(?:[.!?]+["\')\]]*\s*|$)')
ILL_START = re.compile(r'\s*(?:(?:If|When)\s+)?ill\s+dignified\b', re.I)
ILL_CLAUSE = re.compile(r'[:;,]?\s*but if ill dignified\b', re.I)


def split_ill(body):
    """Book T's ill-dignified words, set apart from the card's text in a section of their own.

    A sentence that opens "If ill dignified", "When ill dignified" or "Ill dignified" moves whole, and so
    does a sentence that closes on "if ill dignified." (the Ten of Wands). Where the turn comes inside a
    sentence ("Harmony, pleasure, mirth, subtlety: but if ill dignified ...", the Two of Cups), the
    sentence is cut there and each half marked with an ellipsis. Book T's words are not otherwise
    changed. Returns (the text without them, [the passages set apart])."""
    out, ill = [], []
    for para in body.split('\n\n'):
        keep, moved = [], False
        for m in SENT_RE.finditer(para):
            sent = m.group(0)
            if not sent.strip():
                keep.append(sent)
                continue
            low = sent.lower().strip()
            if ILL_START.match(sent) or low.endswith('if ill dignified.'):
                ill.append(sent.strip())
                moved = True
            elif 'if ill dignified' in low and ILL_CLAUSE.search(sent):
                c = ILL_CLAUSE.search(sent)
                keep.append(sent[:c.start()].rstrip() + ' …' + (' ' if sent != sent.rstrip() else ''))
                ill.append('… ' + sent[c.start():].lstrip(':;, ').strip())
                moved = True
            else:
                keep.append(sent)
        if not moved:
            out.append(para)
        elif ''.join(keep).strip():
            out.append(''.join(keep).strip())
    assert not any('if ill dignified' in p.lower() for p in out), out
    return '\n\n'.join(out), ill


def key_element(attribution):
    """(element, basis) of a Key from its attribution ("Aries", "Mercury", "Spirit and Fire")."""
    for a in re.split(r'\band\b', attribution):
        a = a.strip()
        e = KEY_ELEMENT_OF.get(a)
        if e:
            if a in PLANETS:
                return e, 'planet %s (our choice, the tradition varies)' % a
            if a in ('Fire', 'Water', 'Air', 'Earth'):
                return e, 'elemental Key'
            return e, 'sign %s' % a
    raise SystemExit('no element for the attribution %r' % attribution)


def court_rules(gid, body, rules):
    """The court's rule ("20° Scorpio – 20° Sagittarius") with each bound's degree as Book T's own
    sentence gives it (every bound at the 20th degree), not the Golden Dawn deck's "21°" reading of
    "from above 20". The signs come from the Golden Dawn deck's `rules`."""
    m = re.match(r'\s*\d+°\s*([A-Z][a-z]+)\s*([–-])\s*\d+°\s*([A-Z][a-z]+)\s*$', rules or '')
    if not m:  # the Princesses rule a quadrant of the heavens, no degrees
        return rules
    node = {'id': gid, 'sections': {'Book T (1912)': body}}
    a, dash, b = m.groups()
    return '%s° %s %s %s° %s' % (ICO.text_degree(node, a), a, dash, ICO.text_degree(node, b), b)


def with_rule_degrees(text, rules):
    """The Golden Dawn deck's Correspondences line, "Rules 21° [Scorpio](...) – 20° [Sagittarius](...)",
    with the two degrees of this deck's `rules` (Book T's own 20°)."""
    m = re.match(r'(\d+)° \S+ \S (\d+)°', rules or '')
    if not m or not text.startswith('Rules '):
        return text
    degs = iter(m.groups())
    head, sep, rest = text.partition('. ')
    return re.sub(r'\d+°', lambda _: next(degs) + '°', head, count=2) + sep + rest


def build(prev):
    text = corrected_text()
    words = IB.parse(text, raw=False)                      # verbatim card texts, keyed by the GD deck's ids
    rows = titles(text)
    gd = {it['id']: it for it in json.load(open(GD, encoding='utf-8'))['nodes']}
    rws = {it['id']: it for it in json.load(open(RWS, encoding='utf-8'))['nodes']}
    keep = {it['id']: it for it in (prev or {}).get('nodes', [])}
    items, notes = [], []
    for no in range(1, 79):
        r, gid = rows[no], gd_id(rows[no])
        g = gd[gid]
        gm = g.get('metadata') or {}
        body = words[gid]
        for k, v in DOTS_MD.items():
            body = body.replace(k, v)
        assert not re.search('[-]', body), gid
        suit = r.get('suit')
        md = {'book_t_no': no}
        kw = ['book t', 'golden dawn']
        if r['kind'] == 'key':
            card = r['card']
            md.update(arcana='major', number=r['key'], key_number=r['key'], trump_number=r['key'],
                      trump_key=gm.get('trump_key'), card_name_1912=card,
                      hebrew_letter=gm.get('hebrew_letter'), hebrew_translit=gm.get('hebrew_translit'),
                      tree_path=gm.get('tree_path'), attribution=r['attribution'])
            md['element'], md['element_basis'] = key_element(r['attribution'])
            assert r['attribution'].lower().startswith(re.sub(r'^the ', '', (gm.get('attribution') or '').lower())[:4]) \
                or r['key'] in (20, 21), (no, r['attribution'], gm.get('attribution'))
            row = ('No. %d of Book T\'s 78 titles · **%s**, Key %d · letter %s %s · %s'
                   % (no, card, r['key'], gm.get('hebrew_letter'), gm.get('hebrew_translit'), r['attribution']))
            if r['key'] in (8, 11):
                row += ('\n\nBook T numbers Justice 8 and Fortitude 11, and seats Fortitude on Leo, '
                        'the letter Teth, in the eighth place among the Keys.')
            category = 'keys'
            kw += [card.lower().replace('the ', ''), (gm.get('hebrew_translit') or '').lower(),
                   r['attribution'].lower(), 'key', 'major arcana']
        elif r['kind'] == 'ace':
            card = 'Ace of %s' % SUIT_NAME[suit]
            md.update(arcana='minor', number=1, suit=SUIT_NAME[suit], element=ELEMENT[suit], rank='Ace', pip=1,
                      sephirah=gm.get('sephirah'), world=gm.get('world'), card_name_1912=card)
            row = "No. %d of Book T's 78 titles · **%s** · %s" % (no, card, ELEMENT[suit])
            category = 'aces'
            kw += [suit, ELEMENT[suit].lower(), 'ace', 'root']
        elif r['kind'] == 'court':
            rank = RANK_1912[r['rank']]
            card = '%s of %s' % (rank, SUIT_NAME[suit])
            c1912 = '%s of %s' % (r['rank'], SUIT_NAME[suit])
            md.update(arcana='minor', suit=SUIT_NAME[suit], element=ELEMENT[suit], rank=rank, court=True,
                      card_name_1912=c1912, element_in_element=gm.get('element_in_element'),
                      rules=court_rules(gid, body, gm.get('rules')))
            row = "No. %d of Book T's 78 titles · **%s**" % (no, card)
            if c1912 != card:
                row += " (the 1912 list calls it the %s)" % c1912
            row += ' · %s' % gm.get('element_in_element')
            category = 'courts'
            kw += [suit, ELEMENT[suit].lower(), rank.lower(), 'court card']
        else:
            card = '%s of %s' % (WORD[r['pip']], SUIT_NAME[suit])
            decan = '%s in %s' % (r['planet'], r['sign'])
            assert decan.lower() == (gm.get('decan') or '').lower(), (no, decan, gm.get('decan'))
            md.update(arcana='minor', number=r['pip'], suit=SUIT_NAME[suit], element=ELEMENT[suit], pip=r['pip'],
                      decan=decan, planet=r['planet'], sign=r['sign'], sephirah=gm.get('sephirah'),
                      world=gm.get('world'), card_name_1912=card)
            row = "No. %d of Book T's 78 titles · **%s** · decan: %s" % (no, card, decan)
            category = 'decans'
            kw += [suit, ELEMENT[suit].lower(), decan.lower(), 'decan']
        if gm.get('minor_key'):
            md['minor_key'] = gm['minor_key']  # cross-deck key, from the GD deck's pairing
        title = no_the(r['title'])
        md['title'] = r['title'][:1].upper() + r['title'][1:]
        md['archetype'] = gm.get('archetype')
        md['illustrations'] = []
        row += '\n\n[Read it on the 1912 page](%s#%s)' % (PAGE, gid)
        nid = new_id(r)
        text_body, ill = split_ill(body)
        text_body = take_notes(title, text_body, notes)
        parts_ = re.split(r'\n\s*\n', text_body)
        foot = [x for x in parts_ if x.strip().startswith(COURT_FOOTNOTE)]
        if foot:
            notes.append((title, 'footnote', foot[0].strip()))
            text_body = '\n\n'.join(x for x in parts_ if x not in foot)
        ill = [take_notes(title, x, notes) for x in ill]
        sections = {'Book T (1912)': HEADER + '\n\n' + text_body}
        if ill:
            sections[ILL] = ILL_HEADER + '\n\n' + '\n\n'.join(ill)
        md['print_booklet'] = booklet_meaning(nid, sections)
        sections.update({
            "In Book T's table": row,
            'Correspondences': CORR_HEADER + PARA + fold_asides(with_rule_degrees(g['sections']['Correspondences'], md.get('rules'))),
            RWS_SECTION: rws_section(rws[gid]),
        })
        item = {'id': nid, 'name': title, 'sort_order': no - 1, 'category': category,
                'keywords': [k for k in dict.fromkeys(kw) if k], 'image_url': '',
                'metadata': {k: v for k, v in md.items() if v is not None}, 'sections': sections}
        old = keep.get(nid)
        if old:                                   # keep what PlayfulProcess (or the app) added
            item['image_url'] = old.get('image_url', '')
            if (old.get('metadata') or {}).get('illustrations'):
                item['metadata']['illustrations'] = old['metadata']['illustrations']
            for k, v in (old.get('sections') or {}).items():
                if k not in OWNED:
                    item['sections'][k] = v
        items.append(item)
    assert len({i['id'] for i in items}) == 78
    assert all(i['metadata'].get('element') in ('Fire', 'Water', 'Air', 'Earth') for i in items), 'a card lacks an element'
    assert not any(re.search(r'\d', i['name']) for i in items), 'a card name carries a number'
    for n, (gid, name, cat, anchor, line) in enumerate(GROUPS):
        items.append({'id': gid, 'name': name, 'sort_order': 78 + n, 'category': 'chapter',
                      'parts': [i['id'] for i in items if i.get('category') == cat],
                      'relationship_type': 'emergence', 'metadata': {},
                      'sections': {'About': '*This site\'s note.* ' + line +
                                   ' [Read the chapter on the 1912 page](%s#%s).' % (PAGE, anchor)}})
    g = {
        '_github_url': 'https://github.com/PlayfulProcess/recursive-tarot/blob/main/tarot/book-t/grammar.json',
        '_github_source_url': 'https://raw.githubusercontent.com/PlayfulProcess/recursive-tarot/main/tarot/book-t/grammar.json',
        '_grammar_commons': {
            'schema_version': '1.0', 'license': 'CC-BY-SA-4.0',
            'attribution': [
                {'name': 'S.L. MacGregor Mathers / Hermetic Order of the Golden Dawn', 'date': 'c. 1888',
                 'note': 'Book T: the cards, their titles, attributions and meanings'},
                {'name': 'Aleister Crowley (ed.), The Equinox I(8)', 'date': '1912',
                 'note': 'First printing of Book T, pp. 143-210; his notes in square brackets'},
                {'name': 'the-equinox.org', 'date': 'transcription',
                 'note': 'Transcription used, checked against the scan of the 1912 issue (archive.org)'},
                {'name': 'PlayfulProcess', 'date': '2026', 'note': 'This deck; the pictures, as they come'},
            ]},
        '_source': {'single_source': 'Book T, as printed in The Equinox I(8), 1912',
                    'section': 'Book T (1912)', 'rule': 'one source per deck — see GRAMMAR_FORMAT.md',
                    'built_by': 'scripts/build_book_t_deck.py'},
        'name': 'Book T — The Golden Dawn\'s 78 Cards',
        'description': DESCRIPTION.rstrip('\n') + notes_md(notes),
        'grammar_type': 'tarot',
        'provenance': 'record',
        'creator_name': 'PlayfulProcess',
        'creator_link': 'https://recursive.eco',
        'cover_image_url': '',
        'tags': ['tarot', 'golden-dawn', 'book-t', 'equinox-1912', 'kabbalah', 'decans', 'astrology',
                 'esoteric', 'public-domain', 'tree-of-life'],
        'roots': ['western-esoteric', 'mysticism'],
        'shelves': ['wonder', 'mirror'],
        'worldview': 'esoteric',
        # Private on its first import into recursive.eco (is_published retired Oct 23 2026).
        'import_visibility': 'private',
        '_community_folder': 'tarot',
        '_community_slug': 'book-t',
        'image_credit': "AI paintings prompted from Book T's own words, traced to line art by PlayfulProcess (Oct 2026); CC BY-SA 4.0. Prompts and sources: tarot/book-t/PROMPTS.md.",
        'metadata': {'common_name': 'Book T', 'category': 'historical', 'year': 1912,
                     'year_label': 'c. 1888 · printed 1912',
                     # How a reading reads this deck (Oct 20 2026): no reversals; each card's dignity
                     # comes from the elements of the cards beside it. recursive.eco reads this key.
                     'reading_rule': 'elemental-dignities',
                     # The printed deck (Nov 10 2026, her ask: "a booklet with how to interpret and a QR
                     # code"). recursive.eco's print tool reads metadata.print: the QR goes on the
                     # credits card, the booklet cover and the tuck box; booklet_front opens the booklet.
                     'print': {
                         'qr': {'image': 'https://tarot.recursive.eco/print/book-t/qr-printed.png',
                                'caption': 'Read your cards with a photo, or learn more: tarot.recursive.eco/printed'},
                         'booklet_front': BOOKLET_FRONT,
                         'credits': PRINT_CREDITS,
                     }},
        'nodes': items,
    }
    if prev:                                       # keep deck-level edits made after the first build
        for k in ('cover_image_url', 'image_credit'):
            if k in prev and prev[k] != g[k] and prev[k] not in ('', None):
                g[k] = prev[k]
        for k, v in prev.items():
            if k not in g and k != 'is_published':   # retired: import_visibility says it
                g[k] = v
    return g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    prev = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else None
    g = build(copy.deepcopy(prev))
    out = json.dumps(g, ensure_ascii=False, indent=2) + '\n'
    cur = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
    if a.check:
        print('[build_book_t_deck] --check: %s' % ('up to date' if cur == out else 'out of date; run: python scripts/build_book_t_deck.py'))
        sys.exit(0 if cur == out else 1)
    if cur != out:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(out)
    print('[build_book_t_deck] %s: %d cards, %d chapters' % ('written' if cur != out else 'unchanged', 78, len(GROUPS)))


if __name__ == '__main__':
    main()
