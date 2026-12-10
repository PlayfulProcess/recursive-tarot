# -*- coding: utf-8 -*-
"""Build the multi-axis meta-grammar "The Tarot — All Decks, Many Lenses" from the
deck grammar.json files already in this repo (tarot/<slug>/grammar.json).

This is DATA PREP that lives in the public recursive-tarot repo, not a recursive.eco
app feature — recursive.eco stays the simple renderer; the meta is a generated
artifact produced here and rendered there. Re-run after editing decks/editorial.

Output: tarot/all-decks-many-lenses/grammar.json (a self-contained grammar whose
items are the cards + emergence nodes; parts carries the tree). Idempotent.

Structure (graceful — a card joins every axis it has data for):
  root-arcana  ->  Major Arcana (0-21 archetypes)  ->  cards (that major, all decks)
                   Minor Arcana (4 suits) -> rank (Ace..King) -> cards
  axis-deck    ->  one node per deck   -> cards
  axis-age     ->  one node per era    -> cards
  axis-number  ->  cross-suit rank (every Ace, every King...) -> cards

Run from repo root:  python scripts/build_meta_grammar.py
"""
import json, os, re, glob, datetime

HERE = os.path.dirname(__file__)
TAROT = os.path.abspath(os.path.join(HERE, "..", "tarot"))
OUT_SLUG = "all-decks-many-lenses"

# Cross-deck SYNTHESIS per trump (the evolution narrative), keyed by trump_key.
# Injected into the emergent num-major-N nodes as an "Across the decks" section.
# Same file is read by viewers/prototypes/lenses.html. Edit research/synthesis/trumps.json.
try:
    TRUMP_SYNTHESIS = json.load(open(os.path.join(HERE, "..", "research", "synthesis", "trumps.json"), encoding="utf-8"))
except Exception:
    TRUMP_SYNTHESIS = {}
NUM_TO_KEY = ["fool", "magician", "high-priestess", "empress", "emperor", "hierophant", "lovers",
              "chariot", "strength", "hermit", "wheel-of-fortune", "justice", "hanged-man", "death",
              "temperance", "devil", "tower", "star", "moon", "sun", "judgement", "world"]
R2 = "https://pub-71ebbc217e6247ecacb85126a6616699.r2.dev"  # public base (kept if a deck already uses it)

# --- Decks to include + per-deck editorial/era (provenance is a deck property) ---
#
# ALL TAROT-STRUCTURE DECKS JOIN THE WALL (2026-08-11 revamp — see
# _research/audits/2026-08-07-tarot-ui-truth.md and the builder's "All decks should be
# there" complaint). DELIBERATELY EXCLUDED, on purpose, two different ways:
#   - NON-TAROT SYSTEMS (no trump/suit/rank structure to aggregate): mantegna-tarocchi,
#     petit-lenormand, madiao-money-cards, mamluk-deck, ganjifa.
#   - NON-DECK GRAMMARS (not a deck at all): thirty-six-tattvas, bus-passengers,
#     ontoject-illustrated, christmas-the-rebirth, tree-of-tarot (a meta), plus every
#     course/book/person grammar (books-of-tarot, people-of-tarot, contribute, the course).
# All of the above stay loadable individually via Decks▾, same as before — only the
# Trump×Deck wall (this meta-grammar) excludes them.
#
# REJECTED after checking (per the "check each grammar actually has card items" rule):
#   - noblet-tarot / cary-sheet / rosenwald-sheet: each grammar is a single "overview"
#     stub (`tarot/<slug>/grammar.json` has exactly one item, category="overview", zero
#     real card items) — there is nothing to aggregate. They keep their existing role in
#     ANCESTORS below (real objects, real timeline placement) but cannot join a card wall
#     that has no cards. If someone later builds out real per-card items for them, move
#     them here instead.
#   - tolkien-three: not tarot-structured at all — a 3-item "position" sequence/lens
#     grammar (Recovery/Escape/Fantasy), not even registered in tarot/_collection.json.
DECKS = {
 "visconti-sforza-tarot":      dict(label="Visconti-Sforza", era="15th c · Renaissance Italy", era_sort=1,
        ed=dict(date="c. 1451", maker="Bonifacio Bembo workshop (attrib.)", patron="House of Visconti–Sforza, Milan",
                context="Hand-painted ducal luxury deck, among the oldest surviving tarot", print="Hand-painted, gold leaf & tempera",
                orientation="Game (trionfi); no surviving record of divinatory use this early")),
 "cary-yale-visconti-tarot":   dict(label="Cary-Yale Visconti", era="15th c · Renaissance Italy", era_sort=1,
        ed=dict(date="c. 1442", maker="Bonifacio Bembo workshop (attrib.)", patron="House of Visconti, Milan",
                context="The lavish outlier — six-rank courts + theological virtues", print="Hand-painted, gold-ground tempera",
                orientation="Game (trionfi)")),
 "charles-vi-tarot":           dict(label="'Charles VI' (Ferrara)", era="15th c · Renaissance Italy", era_sort=1,
        # Date as research/decks/charles-vi-tarot.md gives it ("Italian, c. 1450–80", after the BnF catalogue);
        # the same label is on the deck's grammar, tree-of-tarot and _collection.json.
        ed=dict(date="c. 1450–80", maker="Italian workshop: Florence (Apollonio di Giovanni & Marco del Buono) in the current BnF record, formerly called Ferrarese; the 'Charles VI'/Gringonneur name is a misattribution", patron="—",
                context="Hand-painted trump fragments long misdated to a 1392 Gringonneur payment", print="Hand-painted",
                orientation="Game")),
 "minchiate-florence-tarot":   dict(label="Minchiate (Florence)", era="16th–18th c · Florence", era_sort=2,
        ed=dict(date="16th–18th c", maker="Florentine cardmakers", patron="—",
                context="The 97-card Florentine expansion (40+ trumps: zodiac, elements, virtues)", print="Woodcut, stencil-coloured",
                orientation="Game")),
 "tarocchino-bologna":         dict(label="Tarocchino di Bologna", era="17th c · Bologna", era_sort=2,
        ed=dict(date="17th c", maker="Bolognese cardmakers", patron="—",
                context="The 62-card Bolognese trick-taking game (pips 2–5 stripped)", print="Woodcut",
                orientation="Game (Bolognese tradition)")),
 "tarocco-siciliano":          dict(label="Tarocco Siciliano", era="18th c.→ · Sicily", era_sort=3,
        ed=dict(date="18th c.→ (pattern settled early 19th c.)", maker="Sicilian cardmakers; Modiano prints it today", patron="—",
                context="The 63-card Sicilian game pack: Miseria, Constancy, the Ship, Atlas, Jupiter; no Devil", print="Woodcut, later chromolithograph",
                orientation="Game (still played)")),
 "tarocco-piemontese":         dict(label="Tarocco Piemontese (Solesio)", era="1865 · Turin", era_sort=3,
        ed=dict(date="1865 (pattern from c. 1735)", maker="F. F. Solesio, Turin", patron="—",
                context="The Marseille pattern made reversible; the tarot most played in northern Italy", print="Printed, double-ended",
                orientation="Game (still played)")),
 "tarot-de-marseille-conver":  dict(label="Tarot de Marseille (Conver)", era="1760 · Tarot de Marseille", era_sort=3,
        ed=dict(date="1760", maker="Nicolas Conver, master cardmaker, Marseille", patron="Commercial cardmaking trade",
                context="The canonical Marseille woodblock pattern; later the occult era's reference image", print="Woodcut with stencil colouring",
                orientation="Game (later adopted for divination)")),
 "tarot-de-besancon":          dict(label="Tarot de Besançon", era="18th–19th c · Besançon", era_sort=3,
        ed=dict(date="18th–19th c", maker="Eastern-French / Swiss cardmakers", patron="—",
                context="The Besançon variant — Juno & Jupiter replace the Papess & Pope", print="Woodcut",
                orientation="Game")),
 "court-de-gebelin-tarot":     dict(label="Court de Gébelin's Plates", era="1781 · The occult turn", era_sort=4,
        ed=dict(date="1781", maker="Antoine Court de Gébelin (Le Monde Primitif engravings)", patron="—",
                context="Where divination is invented — the 'ancient Egyptian Book of Thoth' myth", print="Engraving",
                orientation="Esoteric reframing (origin myth)")),
 "etteilla-i-livre-de-thot":   dict(label="Etteilla I — Livre de Thot", era="1788 · Etteilla cartomancy", era_sort=4,
        ed=dict(date="1788–1789", maker="Jean-Baptiste Alliette ('Etteilla')", patron="Parisian cartomancy public",
                context="Among the first decks purpose-built for fortune-telling", print="Engraving, hand-coloured",
                orientation="Divination (purpose-built)")),
 "etteilla-ii-egyptian":       dict(label="Etteilla II (Egyptian)", era="19th c · Etteilla cartomancy", era_sort=4,
        ed=dict(date="19th c", maker="Grand Etteilla II editors", patron="Commercial esoteric publishers",
                context="A later Grand Etteilla edition in the Egyptian style", print="Lithograph / engraving",
                orientation="Divination")),
 "etteilla-iii-oracle-des-dames": dict(label="Etteilla III — Oracle des Dames", era="19th c · Etteilla cartomancy", era_sort=4,
        ed=dict(date="19th c", maker="Grand Etteilla III 'Oracle des Dames'", patron="Commercial esoteric publishers",
                context="A later Grand Etteilla edition continuing Alliette's system", print="Lithograph",
                orientation="Divination")),
 "oswald-wirth-tarot":         dict(label="Oswald Wirth", era="1889 · Occult synthesis", era_sort=5,
        ed=dict(date="1889 / 1926", maker="Oswald Wirth (after Lévi & de Guaita)", patron="—",
                context="22 esoteric Major Arcana — the Lévi → Continental synthesis", print="Lithograph",
                orientation="Divination")),
 "golden-dawn-book-t-tarot":   dict(label="Golden Dawn (Book T)", era="1888 · English esoteric", era_sort=5,
        ed=dict(date="c. 1888", maker="Hermetic Order of the Golden Dawn (Mathers)", patron="—",
                context="The full correspondence system (astrology, Hebrew, decans); swaps Strength ↔ Justice", print="Manuscript / RWS-style imagery",
                orientation="Divination")),
 # --- Added 2026-08-11 (all-decks-join-the-wall revamp) ---
 "sola-busca-tarot":           dict(label="Sola Busca", era="15th c · Renaissance Italy", era_sort=1,
        ed=dict(date="1491", maker="Anonymous N. Italian engraver ('Master of the Sola Busca')", patron="—",
                context="Sui-generis trumps named for Roman/biblical/legendary figures (not the Fool-to-World sequence); earliest tarot with fully scenic minors — a documented model for Pamela Colman Smith's RWS",
                print="Copperplate engraving, hand-coloured (Brera exemplar)",
                orientation="Game (sui-generis; no divinatory apparatus native to it)")),
 "este-tarot":                 dict(label="d'Este Tarocchi", era="15th c · Renaissance Italy", era_sort=1,
        ed=dict(date="c. 1450 (debated; some date c. 1473)", maker="Ferrarese court workshop, House of Este", patron="House of Este, Ferrara",
                context="A 16-card fragment (8 trumps + 8 courts) — the principal witness of Ferrara's B-order tradition alongside the 'Charles VI' cards",
                print="Hand-painted", orientation="Game")),
 "vieville-tarot":             dict(label="Jacques Viéville", era="17th c · Paris (Belgian-line ancestor)", era_sort=2,
        ed=dict(date="c. 1650", maker="Jacques Viéville, maître-cartier, Paris", patron="—",
                context="Earliest surviving witness of the non-Marseille pattern Dummett traces Bologna → Piedmont/Savoy → the 18th-c. Belgian/Rouen-Brussels line; not a Tarot de Marseille",
                print="Woodcut", orientation="Game")),
 "paris-anonymous-tarot":      dict(label="Tarot de Paris", era="17th c · Paris (its own pattern)", era_sort=2,
        ed=dict(date="c. 1600–1650", maker="Anonymous Parisian cardmaker", patron="—",
                context="A complete 78-card Parisian pack with idiosyncratic imagery of its own — not a Marseille, not the Viéville/Belgian line either",
                print="Woodcut, stencil-coloured", orientation="Game")),
 "belgian-tarot":              dict(label="Belgian (Vandenborre)", era="c. 1780 · Belgian line", era_sort=3,
        ed=dict(date="c. 1780", maker="F. I. Vandenborre, Brussels", patron="Brussels card trade",
                context="The most polished late witness of the Rouen-Brussels/Belgian line descending from Viéville — a game deck, no native cartomantic tradition",
                print="Woodcut", orientation="Game")),
 "papus-tarot-des-bohemiens":  dict(label="Papus — Tarot des Bohémiens", era="1889 · Occult synthesis", era_sort=5,
        ed=dict(date="1889", maker="Papus (Gérard Encausse); plates by Oswald Wirth", patron="Parisian occult circle (Stanislas de Guaita)",
                context="Carries Éliphas Lévi's tarot–Kabbalah equation to a wide readership; majors only — Papus's minor-arcana material is a suit-wide theory, not per-card",
                print="Engraving (Wirth's 1889 plates)", orientation="Divination / esoteric synthesis")),
 "rider-waite-smith-pictorial-key": dict(label="Rider-Waite-Smith", era="1909 · The Waite-Smith deck", era_sort=6,
        ed=dict(date="1909 (deck); 1911 (Pictorial Key text)", maker="Pamela Colman Smith (art), programme by A. E. Waite, published by William Rider & Son", patron="—",
                context="The deck most people mean by 'tarot' — first to illustrate the minor arcana as full scenes rather than counted suit signs",
                print="Commercial colour print", orientation="Divination (purpose-built)")),
 # Contemporary/community decks by Yve Lepkowski (stolen-thyme.com), CC-BY-SA-4.0 — real
 # tarot-structured decks (majors + 4 suits, Marseille-descended), just not historical
 # objects, so they get their own era tier and NO order/function classification (the
 # Dummett A/B/C/occult taxonomy below is for documented historical trump-order lineages;
 # it doesn't meaningfully apply to a 2020s reinterpretation, so we don't force one).
 "tarocchino-arlecchino":      dict(label="Tarocchino Arlecchino", era="2020s · Contemporary reinterpretation", era_sort=7,
        ed=dict(date="MMXXII (2022)", maker="Yve Lepkowski (stolen-thyme.com)", patron="—",
                context="A 64-card Bolognese tarocchino (21 trumps + Fool, 40 pips) reframed through Commedia dell'Arte's Harlequin, after Etteilla's methods",
                print="Digital, print-on-demand", orientation="Contemporary (Bolognese-structured)")),
 "anecdotes-tarot":            dict(label="Anecdotes", era="2020s · Contemporary reinterpretation", era_sort=7,
        ed=dict(date="2020", maker="Yve Lepkowski (stolen-thyme.com)", patron="—",
                context="A 78-card tarot descending from the Tarot de Marseille, every card renamed after a Joanna Newsom song and lyric",
                print="Digital, print-on-demand", orientation="Contemporary (Marseille-structured)")),
 "arlecchinos-augmented-arcana": dict(label="Arlecchino's Augmented Arcana", era="2020s · Contemporary reinterpretation", era_sort=7,
        ed=dict(date="n.d. (expansion of Tarocchino Arlecchino, c. 2022)", maker="Yve Lepkowski (stolen-thyme.com)", patron="—",
                context="An 84-card expansion of Tarocchino Arlecchino with complete pips, two Significators (Arlecchino & Colombina), and four added virtue trumps including Prudence — beyond the standard 22",
                print="Digital, print-on-demand", orientation="Contemporary (Bolognese-structured, expanded)")),
 "clown-town-tarot":           dict(label="Clown Town", era="2020s · Contemporary reinterpretation", era_sort=7,
        ed=dict(date="n.d.", maker="Yve Lepkowski (stolen-thyme.com)", patron="—",
                context="A full Marseille-structured 78-card deck (Justice VIII, Strength XI) reimagined through vaudeville and the circus",
                print="Digital, print-on-demand", orientation="Contemporary (Marseille-structured)")),
}

# Historian classification (from research/*.mdx frontmatter): Dummett trump-ORDER branch +
# game/divination FUNCTION. Drives the By-Lineage (genealogy) + By-Function emergence axes.
# These are STRUCTURAL emergences (real historical properties), unlike the analytical lenses
# (archetype/suit/rank) that re-group the same cards for study.
CLASS = {
 "visconti-sforza-tarot":         dict(order="C", function="game"),
 "cary-yale-visconti-tarot":      dict(order="C", function="game"),
 "charles-vi-tarot":              dict(order="B", function="game"),
 "minchiate-florence-tarot":      dict(order="A", function="game"),
 "tarocchino-bologna":            dict(order="A", function="game"),
 "tarocco-siciliano":             dict(order="A", function="game"),   # Oct 23 2026: A-order offshoot (tree-of-tarot)
 "tarocco-piemontese":            dict(order="C", function="game"),   # Oct 23 2026: Marseille-derived (tree-of-tarot, C branch)
 "tarot-de-marseille-conver":     dict(order="C", function="game"),
 "tarot-de-besancon":             dict(order="C", function="game"),
 "court-de-gebelin-tarot":        dict(order="occult", function="origin-myth"),
 "etteilla-i-livre-de-thot":      dict(order="occult", function="divination"),
 "etteilla-ii-egyptian":          dict(order="occult", function="divination"),
 "etteilla-iii-oracle-des-dames": dict(order="occult", function="divination"),
 "oswald-wirth-tarot":            dict(order="occult", function="esoteric"),
 "golden-dawn-book-t-tarot":      dict(order="occult", function="esoteric"),
 # Added 2026-08-11. este/vieville/paris-anonymous/belgian order+function are the
 # research/decks/*.md dossier frontmatter (Dummett-spine classification), not a new
 # guess. sola-busca's dossier order is "n/a" (its trumps are sui-generis named
 # figures, not a documented A/B/C trump-order lineage) — left unset here rather than
 # forced into a bucket. RWS/Papus have no dossier; classified by the same "occult"
 # bucket every post-1781 esoteric-turn deck already uses (Court de Gébelin/Etteilla/
 # Wirth/Golden Dawn), function chosen by what each was built to DO (RWS: purpose-built
 # for divination, like Etteilla; Papus: a correspondence synthesis, like Wirth — they
 # share Wirth's own 1889 plates). Contemporary community decks below deliberately get
 # no order/function — see the comment on DECKS.
 "sola-busca-tarot":              dict(order=None, function="game"),
 "este-tarot":                    dict(order="B", function="game"),
 "vieville-tarot":                dict(order="C", function="game"),
 "paris-anonymous-tarot":         dict(order="C", function="game"),
 "belgian-tarot":                 dict(order="C", function="game"),
 "papus-tarot-des-bohemiens":     dict(order="occult", function="esoteric"),
 "rider-waite-smith-pictorial-key": dict(order="occult", function="divination"),
}
# Upstream ancestors / cousins — their OWN grammars (not tarot; no trumps), surfaced on the
# genealogy timeline via _decks (they do NOT enter the arcana/suit/rank card tree).
# ancestry: direct-ancestor | ancestral | cousin. timeline_year positions the lineage role
# (e.g. Mamluk's 1370s transmission) even when the surviving object is later.
ANCESTORS = [
 dict(slug="mamluk-deck", label="Mamluk (Mulūk wa-nuwwāb)", node_id="anc-mamluk-deck",
      era="Mamluk Egypt & Syria", date="c. 1500 (Topkapı deck)", timeline_year=1375,
      ancestry="direct-ancestor", count=8),
 dict(slug="cary-sheet", label="Cary Sheet (Milanese woodcut)", node_id="anc-cary-sheet",
      era="Milan", date="c. 1500", timeline_year=1500, ancestry="ancestral", count=4),
 dict(slug="rosenwald-sheet", label="Rosenwald Sheet (Florentine)", node_id="anc-rosenwald-sheet",
      era="Florence", date="c. 1500", timeline_year=1500, ancestry="ancestral", count=4),
 dict(slug="noblet-tarot", label="Jean Noblet (oldest TdM)", node_id="anc-noblet-tarot",
      era="Paris", date="c. 1650", timeline_year=1650, ancestry="ancestral", count=4),
 dict(slug="ganjifa", label="Ganjifa (Persian/Mughal cousin)", node_id="anc-ganjifa",
      era="Persia / Mughal India", date="16th c.+", timeline_year=1550, ancestry="cousin", count=4),
]

ORDER_SORT = {"A": 1, "B": 2, "C": 3, "occult": 4}
ORDER_LABEL = {"A": "The Southern Way — Florence & Bologna (A-order)", "B": "The Eastern Way — Ferrara (B-order)",
               "C": "The Western Way — Milan → Marseille (C-order)", "occult": "The Occult Turn — off the Western way, 1781→"}
FUNC_SORT = {"game": 1, "origin-myth": 2, "divination": 3, "esoteric": 4}
FUNC_LABEL = {"game": "Game (trick-taking)", "origin-myth": "Origin-myth (proto-occult)",
              "divination": "Divination (purpose-built)", "esoteric": "Esoteric / initiatory"}

MAJ_NAMES = ["The Fool","The Magician","The High Priestess","The Empress","The Emperor","The Hierophant",
 "The Lovers","The Chariot","Strength","The Hermit","Wheel of Fortune","Justice","The Hanged Man","Death",
 "Temperance","The Devil","The Tower","The Star","The Moon","The Sun","Judgement","The World"]
RANK_NAMES = {1:"Ace",2:"Two",3:"Three",4:"Four",5:"Five",6:"Six",7:"Seven",8:"Eight",9:"Nine",10:"Ten",11:"Page",12:"Knight",13:"Queen",14:"King"}

# name variants (lowercased, word-boundary matched) -> canonical archetype number (RWS).
# Strength=8 / Justice=11 by NAME so the A/B/C swap groups by archetype, not position.
NAME_TO_MAJOR = {
 0:["fool","le mat","matto","mato","le fou"], 1:["magician","magus","bateleur","bagatto","bagatella","il bagatto"],
 2:["high priestess","priestess","papess","popess","papesse","la papessa","junon","juno"],
 3:["empress","imperatrice","l'imperatrice","l'impératrice"], 4:["emperor","empereur","l'empereur","l'imperatore","jupiter"],
 5:["hierophant","pope","pape","il papa"], 6:["lovers","amoureux","l'amoureux","gli amanti","l'amore"],
 7:["chariot","le chariot","il carro","carro"], 8:["strength","force","la force","fortitude","la forza"],
 9:["hermit","hermite","l'hermite","l'ermite","eremita","l'eremita","il tempo"], 10:["wheel of fortune","roue de fortune","la roue","ruota","fortune"],
 11:["justice","la justice","la giustizia"], 12:["hanged man","pendu","le pendu","l'appeso","l'impiccato"],
 13:["death","la mort","la morte","morte"], 14:["temperance","tempérance","la temperanza","la tempérance"],
 15:["devil","diable","le diable","il diavolo"], 16:["tower","tour","la maison dieu","maison de dieu","la maison de dieu","torre"],
 17:["star","etoile","l'etoile","l'étoile","la stella","stella"], 18:["moon","lune","la lune","la luna"],
 19:["sun","soleil","le soleil","il sole"], 20:["judgement","judgment","jugement","le jugement","il giudizio","angel"],
 21:["world","monde","le monde","il mondo","universe"],
}
_NAME_PATTERNS = []
for num, variants in NAME_TO_MAJOR.items():
    for v in sorted(variants, key=len, reverse=True):
        _NAME_PATTERNS.append((re.compile(r"\b" + re.escape(v) + r"\b", re.IGNORECASE | re.UNICODE), num))

def major_from_name(name):
    n = (name or "").lower()
    for pat, num in _NAME_PATTERNS:
        if pat.search(n):
            return num
    return None

def suit_norm(raw):
    s = (raw or "").lower()
    if re.search(r"wand|baton|bastoni", s): return "Wands"
    if re.search(r"cup|coupe|coppe", s):    return "Cups"
    if re.search(r"sword|epee|épée|spade", s): return "Swords"
    if re.search(r"coin|pentacl|denier|denari", s): return "Coins"
    return None

def rank_from_name(name):
    n = (name or "").lower()
    pips = [("ace",1),("two",2),("three",3),("four",4),("five",5),("six",6),("seven",7),("eight",8),("nine",9),("ten",10)]
    for w,r in pips:
        if re.search(r"\b"+w+r"\b", n): return r
    if re.search(r"page|knave|valet|fante|maid|servante", n): return 11
    if re.search(r"knight|chevalier|cavall", n): return 12
    if re.search(r"queen|reine|regina|dama", n): return 13
    if re.search(r"king|\broi\b|\bre\b", n): return 14
    m = re.match(r"^\s*(\d+)\s+of\s", n)
    if m: return int(m.group(1))
    return None

# ---------------------------------------------------------------------------
def _deck_md(slug):
    """Top-level metadata of a deck grammar (common_name/category/year live here —
    seeded by scripts/seed_deck_index.py; the grammar file is the source of truth)."""
    path = os.path.join(TAROT, slug, "grammar.json")
    if not os.path.exists(path):
        return {}
    try:
        return json.load(open(path, encoding="utf-8")).get("metadata") or {}
    except Exception:
        return {}

def build():
    cards = []   # normalized card dicts
    deck_meta = {}   # slug -> grammar top-level metadata (carries common_name/category)
    for slug, dk in DECKS.items():
        path = os.path.join(TAROT, slug, "grammar.json")
        if not os.path.exists(path):
            print("  ! missing", slug); continue
        g = json.load(open(path, encoding="utf-8"))
        deck_meta[slug] = g.get("metadata") or {}
        for ord_, it in enumerate(g.get("nodes", []), 1):
            # Only aggregate real L1 cards. Skip emergence/axis nodes (anything with
            # parts, e.g. suit/keyword pills) so they don't leak in as bogus cards.
            if it.get("parts") or it.get("category") in ("axis", "keyword-emergence", "overview"):
                continue  # "overview" = the deck's cover/intro item, not a real card — don't leak it into the card tree
            m = it.get("metadata", {}) or {}
            name = it.get("name") or ""
            suit = suit_norm(m.get("suit"))
            # Some decks store the trump's own sequence under trump_number rather than
            # number (Bologna: "Love" carries trump_number 6, "The Old Man" 9, with no
            # number key at all) — without this fallback those cards fell into the
            # "no trump_number" landfill even though the value sat right there.
            # Also fall back when `number` IS present but isn't a plain digit string —
            # Viéville/Paris-anonymous/Belgian store their trumps' `number` as roman
            # numerals ("I", "II", "IIII"...) while carrying a clean int in their own
            # trump_number field; the old `mnum is None` check never looked past the
            # (unusable) roman numeral to find it (added 2026-08-11, all-decks revamp).
            mnum = m.get("number")
            if mnum is None or not str(mnum).strip().isdigit():
                tn = m.get("trump_number")
                if tn is not None and str(tn).strip().isdigit():
                    mnum = tn
            mnum = int(mnum) if str(mnum).strip().isdigit() else None
            arcana = m.get("arcana")
            major = None; rank = None
            if suit:                                  # has a suit => minor
                arcana = "minor"; rank = rank_from_name(name)
            else:
                major = major_from_name(name)
                if major is None and arcana == "major" and mnum is not None and 0 <= mnum <= 21:
                    major = mnum
                if major is not None:
                    arcana = "major"
            cl = CLASS.get(slug, {})
            # --- Derived pivot axes (meta-build-time only; deck grammars stay untouched) ---
            # role_num: the minor's pip/court number — prefer the source item's own raw
            # metadata.number (covers courts like "Jack"/"Damsel"/"Horsewoman" that
            # rank_from_name doesn't recognize by name) and fall back to the name-derived
            # rank. Verified across all 13 decks: the two never disagree when both are set.
            role_num = mnum if mnum is not None else rank
            if arcana in ("major", "trump"):          # normalize the deck's own major/trump
                role = "trump"                          # vocabulary into one pivot axis; the
            elif arcana == "minor" and role_num is not None and 1 <= role_num <= 10:
                role = "pip"
            elif arcana == "minor" and role_num is not None and 11 <= role_num <= 14:
                role = "court"                          # courts backfilled as 11-14 = P/Kn/Q/K
            else:
                role = "other"                          # significators, sheets, missing arcana
            # trump_number: the trump's position in ITS OWN deck's sequence. Prefer the
            # name-derived canonical major, then fall back to the deck's raw metadata.number.
            # The fallback matters for decks that use "trump" vocabulary and their own longer
            # sequence — Minchiate runs to 40, Bologna keeps four Papi — whose numbers were
            # otherwise dropped, because the `major` branch above only fires for arcana=="major"
            # and capping at 21 would cut Minchiate's zodiac trumps. Deliberately does NOT
            # rewrite their arcana to "major": that distinction is editorial voice, not noise.
            # NOTE the consequence, which is the point: row 11 holds Marseille's Strength AND
            # Minchiate's Hunchback. Same number, different card — that IS the comparison.
            trump_number = (major if major is not None else mnum) if role == "trump" else None
            pivot_rank = role_num if role in ("pip", "court") else None
            # Trumps fold into the Suit × Rank pivot as a FIFTH SUIT (2026-08-11):
            # pivot_suit="Trumps" + pivot_rank=trump_number means ONE Suit × Rank pivot
            # covers the whole deck — no separate role/trump_number axes needed in the
            # explorer tray. rank stays None for unnumbered trumps (Visconti et al.):
            # they land in the "not catalogued" bucket, which is honest — the deck
            # itself carries no number. `role` and `trump_number` keep being emitted
            # unchanged below (other viewers + check_derived_axes.py rely on them);
            # this is additive. Internal tree-building still uses c["suit"]/c["rank"]
            # (the four minor suits), so the arcana→suit→rank spine is untouched.
            pivot_suit = "Trumps" if role == "trump" else suit
            if role == "trump":
                pivot_rank = trump_number
            cards.append(dict(
                cid="card-%s-%d" % (slug.replace("-",""), ord_),
                slug=slug, label=dk["label"], era=dk["era"], era_sort=dk["era_sort"], ed=dk["ed"],
                name=name, image_url=it.get("image_url"), src_item_id=it.get("id"),
                card_key=((it.get("metadata") or {}).get("trump_key") or (it.get("metadata") or {}).get("minor_key")),
                arcana=arcana, suit=suit, rank=rank, major=major,
                role=role, trump_number=trump_number, pivot_rank=pivot_rank, pivot_suit=pivot_suit,
                order=cl.get("order"), function=cl.get("function")))

    items = []
    def add(o): items.append(o)

    import re as _re
    def _year(s):   # MULTI_LENS_PLAN §2: numeric year for the timeline lens (queryable field)
        if not s: return None
        m = _re.search(r'\b(1[2-9]\d{2}|20\d{2})\b', str(s))
        if m: return int(m.group(1))
        m = _re.search(r'(\d{1,2})\s*(?:st|nd|rd|th)?\s*c', str(s), _re.I)
        if m: return (int(m.group(1)) - 1) * 100 + 50
        return None

    # L1 cards
    for c in cards:
        ed = c["ed"]
        add({"id": c["cid"], "name": "%s — %s" % (c["name"], c["label"]), "category": "card",
             "ref_preview": "study",
             "metadata": {k: v for k, v in {
                 # pivot_suit = the four minor suits + "Trumps" as a fifth (see the
                 # derivation above); for pips/courts it equals the normalized suit.
                 "deck": c["label"], "arcana": c["arcana"], "suit": c["pivot_suit"],
                 "number": (c["major"] if c["major"] is not None else c["rank"]),
                 # Derived clean pivot axes (added, never replacing number/arcana above —
                 # see _research/TAROT-REVAMP-PLAN-2026-08-07.md Phase 1):
                 "role": c["role"], "trump_number": c["trump_number"], "rank": c["pivot_rank"],
                 "order": c["order"], "function": c["function"],
                 "year": _year(ed["date"]) or _year(c["era"]),
                 "source_deck": c["slug"], "source_node_id": c["src_item_id"],
                 # the key of the side-by-side page (viewers/prototypes/lenses.html?card=<key>)
                 "card_key": c.get("card_key"),
                 "editorial": {"date": ed["date"], "maker": ed["maker"],
                               "patron": (None if ed["patron"] == "—" else ed["patron"]),
                               "context": ed["context"], "print": ed["print"], "orientation": ed["orientation"]},
             }.items() if v is not None},
             "sections": {
                 "Origin": "%s · %s · %s. %s. Print: %s. Made for: %s." % (
                     c["label"], ed["date"], ed["maker"], ed["context"], ed["print"], ed["orientation"]),
                 "Find the meaning": "From %s. Open the source deck for this card's full interpretation." % c["label"],
             },
             "image_url": c["image_url"], "sort_order": 0})

    SUIT_ORD = {"Wands": 1, "Cups": 2, "Swords": 3, "Coins": 4}
    def ids(pred): return sorted(c["cid"] for c in cards if pred(c))

    # By Deck
    for slug, dk in DECKS.items():
        members = [c["cid"] for c in cards if c["slug"] == slug]
        if members:
            add({"id": "deck-" + slug.replace("-",""), "name": dk["label"], "category": "deck",
                 "sections": {"What it is": "%s — %s. Every card in this deck." % (dk["label"], dk["ed"]["date"])},
                 "parts": members})
    # By Age — one node per DISTINCT era label (id keyed on the full label, not
    # era_sort, so decks that share a sort bucket but differ in wording don't
    # collide into duplicate ids / duplicate pills). Ordered oldest-first by sort.
    eras = sorted({(c["era_sort"], c["era"]) for c in cards})
    def era_id(es, ename):
        slug = re.sub(r"[^a-z0-9]+", "-", ename.lower()).strip("-")
        return "era-%d-%s" % (es, slug)
    for es, ename in eras:
        add({"id": era_id(es, ename), "name": ename, "category": "era",
             "sections": {"What it is": "All cards from decks of this era: %s." % ename},
             "parts": ids(lambda c, es=es, ename=ename: c["era_sort"] == es and c["era"] == ename)})
    # Within-suit ranks + suits + Minor
    suit_nodes = []
    for suit, so in sorted(SUIT_ORD.items(), key=lambda kv: kv[1]):
        rank_nodes = []
        for r in range(1, 15):
            members = ids(lambda c, suit=suit, r=r: c["suit"] == suit and c["rank"] == r)
            if members:
                rid = "wsr-%s-%d" % (suit.lower(), r)
                add({"id": rid, "name": "%s of %s (all decks)" % (RANK_NAMES[r], suit), "category": "rank",
                     "sections": {"What it is": "The %s of %s across every deck." % (RANK_NAMES[r], suit)},
                     "parts": members})
                rank_nodes.append(rid)
        if rank_nodes:
            sid = "suit-" + suit.lower()
            add({"id": sid, "name": suit, "category": "suit",
                 "sections": {"What it is": "The suit of %s (names normalized across traditions) — Ace through King across every deck." % suit},
                 "parts": rank_nodes})
            suit_nodes.append(sid)
    # Major archetypes + Major Arcana
    maj_nodes = []
    for n in range(22):
        members = ids(lambda c, n=n: c["major"] == n)
        if members:
            mid = "num-major-%d" % n
            secs = {"What it is": "%s — Arcanum %d — across the decks." % (MAJ_NAMES[n], n)}
            syn = TRUMP_SYNTHESIS.get(NUM_TO_KEY[n]) if n < len(NUM_TO_KEY) else None
            if syn:
                secs["Across the decks"] = syn
            add({"id": mid, "name": "%d — %s" % (n, MAJ_NAMES[n]), "category": "archetype",
                 "sections": secs, "parts": members})
            maj_nodes.append(mid)
    if maj_nodes:
        add({"id": "arc-major", "name": "Major Arcana", "category": "arcana",
             "sections": {"What it is": "The trumps, each composed of that archetype across every deck."},
             "parts": maj_nodes})
    if suit_nodes:
        add({"id": "arc-minor", "name": "Minor Arcana", "category": "arcana",
             "sections": {"What it is": "The four suits, each composed of its ranks Ace–King across every deck."},
             "parts": suit_nodes})
    # Cross-suit numerology
    xr_nodes = []
    for r in range(1, 15):
        members = ids(lambda c, r=r: c["rank"] == r and c["suit"])
        if members:
            xid = "num-rank-%d" % r
            _plural = RANK_NAMES[r] + ("es" if RANK_NAMES[r][-1] in "sxz" else "s")
            add({"id": xid, "name": _plural, "category": "rank-cross",
                 "sections": {"What it is": "Every %s across all four suits and every deck — cross-suit numerology." % RANK_NAMES[r]},
                 "parts": members})
            xr_nodes.append(xid)
    # Historiography essay — the divination question, stated and weighed honestly.
    add({"id": "essay-divination-question", "name": "The Divination Question — and why the Inquisition doesn't explain the silence",
         "category": "essay",
         "sections": {
            "The documented origin is a game": (
                "Tarot appears in 1440s northern Italy (Milan, Ferrara, Bologna) as a trick-taking GAME: 21 "
                "'triumph' cards plus the Fool added to an ordinary four-suit deck so trumps beat the suits. "
                "The earliest sources are account books, game treatises, tax/guild records and luxury commissions "
                "— and the game never died (tarock/tarocchi is still played in continental Europe). For roughly "
                "three centuries (c. 1440–1750) there is no surviving evidence that tarot was used for divination; "
                "the earliest is a Bolognese sheet of c. 1750 giving meanings for 35 cards [@farley2009, p. 95]."),
            "The concealment hypothesis (stated fairly)": (
                "A fair objection: the archive records what was safe to write down. Divination, sortilegio and "
                "judicial astrology were spiritually suspect, and the Inquisition prosecuted superstition — so a "
                "fortune-teller in 1490 would call it 'just a game,' and any divinatory use of tarot might simply "
                "have left no trace. On this view the silence reflects fear, not absence."),
            "Why it does not hold up": (
                "Four problems. (1) TIMING is backwards: tarot appears c. 1440, but the heavy anti-superstition "
                "machinery ramps up later (Roman Inquisition 1542, Counter-Reformation) — leaving a century before "
                "the crackdown still with no divination evidence. (2) The cards were NOT hidden: they were openly "
                "bought, taxed, gifted and played; an underground practice riding the most visible deck in Europe is "
                "implausible. (3) Other fortune-telling DID get recorded in the same period — court astrology, and "
                "printed lot-books like Lorenzo Spirito's *Libro delle Sorti* (1482); tarot simply isn't part of that "
                "documented sortes tradition until the 1700s. (4) The dog that didn't bark: the 15th-c. friar's sermon "
                "(*Sermones de ludo cum aliis*) lists the 21 trumps by name and condemns the deck — as gambling and "
                "the devil's work, NOT as divination, the graver sin moralists were eager to catalog. And the 18th-c. "
                "emergence reads as invention, not inheritance: Court de Gébelin presents the Egyptian 'Book of Thoth' "
                "as a fresh discovery (and gets Egypt flatly wrong), while Etteilla carries his card-reading system over to the tarot."),
            "From game to oracle, step by step": (
                "In France the change can be dated almost year by year. 1770: Etteilla's first book tells fortunes "
                "with an ordinary piquet pack, the first evidence of cartomancy in France [@farley2009, p. 106]. "
                "1781: Court de Gébelin's *Le Monde primitif*, vol. 8, declares the tarot an Egyptian book, and the "
                "Comte de Mellet's essay in the same volume proposes divining with it [@farley2009, pp. 102, 106]. "
                "1782: Etteilla asks the royal censors' leave to print an 'Egyptian' reading of the 78 cards; it is "
                "refused, no reason recorded [@farley2009, p. 107]. 1783–85: his four-part tarot book appears, still "
                "titled as a way to entertain oneself with the cards [@farley2009, p. 107]. 1788: his own deck "
                "[@farley2009, p. 109]. The later Grand Etteilla packs were renumbered for divination alone and could "
                "no longer serve the game [@farley2009, p. 111]. Within about eighteen years a card reader with a "
                "piquet pack had become the maker of a tarot built for fortunes."),
            "Conclusion": (
                "So the honest claim is not 'only ever a game,' and not 'secretly always divinatory.' It is: tarot was "
                "DESIGNED AND FIRST USED AS A GAME; divinatory meaning is a later (18th-century) overlay. Informal "
                "cartomancy with cards can't be wholly ruled out and the record is biased — but the Inquisition does "
                "not explain the silence, and the simpler reading fits the positive evidence better."),
            "Sources": (
                "Michael Dummett, *The Game of Tarot* (1980); Ronald Decker, Thierry Depaulis & Michael Dummett, "
                "*A Wicked Pack of Cards* (1996); Decker & Dummett, *A History of the Occult Tarot* (2002); Helen Farley, "
                "*A Cultural History of Tarot* (2009); Stuart "
                "Kaplan, *The Encyclopedia of Tarot*; Andrea Vitali, *Le Tarot* essays (letarot.it); Lothar Teikemeier, "
                "trionfi.com. Primary: the *Sermones de ludo cum aliis* ('Steele sermon'); Court de Gébelin, *Le Monde "
                "Primitif* vol. VIII (1781, on Gallica/BnF); Lorenzo Spirito, *Libro delle Sorti* (1482).")
         }})

    # Roots
    arc_children = [x for x in ("arc-major", "arc-minor") if any(i["id"] == x for i in items)]
    add({"id": "root-arcana", "name": "The Tarot — by Arcana · Suit · Number", "category": "root",
         "sections": {"What it is": "The canonical tarot tree: Major Arcana by number, Minor Arcana → four suits → ranks Ace–King — every leaf gathered across all decks. See also the essay 'The Divination Question' for how this collection frames game-vs-divination."},
         "parts": ["essay-divination-question"] + arc_children})
    add({"id": "axis-deck", "name": "By Deck", "category": "axis",
         "render_as": "pill-group", "lens": "genealogy",   # MULTI_LENS_PLAN §3: this axis renders as the descent DAG
         "sections": {"What it is": "Browse every card grouped by its source deck."},
         "parts": ["deck-" + s.replace("-","") for s in DECKS if any(c["slug"] == s for c in cards)]})
    add({"id": "axis-age", "name": "By Age", "category": "axis",
         "render_as": "pill-group", "lens": "timeline",    # this axis renders as a year timeline
         "sections": {"What it is": "Decks grouped by era, oldest first."},
         "parts": [era_id(es, ename) for es, ename in eras]})
    if xr_nodes:
        add({"id": "axis-number", "name": "By Rank", "category": "axis",
             "render_as": "pill-group", "lens": "pills",
             "sections": {"What it is": "Cross-suit numerology — every Ace, every Two … every King, gathered across all four suits and every deck. This is the *transpose* of 'The Tarot' tree: where that goes suit→rank (all the Coins together), this goes rank→suit (all the Aces together)."},
             "parts": xr_nodes})

    # By Lineage — Dummett trump-order genealogy (STRUCTURAL: the real derivation branches).
    lin_nodes = []
    for o, _ in sorted(ORDER_SORT.items(), key=lambda kv: kv[1]):
        members = ids(lambda c, o=o: c["order"] == o)
        if members:
            lid = "lineage-" + o
            add({"id": lid, "name": ORDER_LABEL[o], "category": "lineage",
                 "sections": {"What it is": "Decks of the %s, gathered across every card." % ORDER_LABEL[o]},
                 "parts": members})
            lin_nodes.append(lid)
    if lin_nodes:
        add({"id": "axis-lineage", "name": "By Order (A · B · C)", "category": "axis",
             "sections": {"What it is": "Michael Dummett's three trump-orders — A (Florence/Bologna), B (Ferrara), C (Milan→Marseille) — plus the post-1781 occult turn that left the C-order line. The orders are the closest thing to a 'family tree' the early decks have: which city's sequence a deck follows is its lineage."},
             "parts": lin_nodes})

    # By Function — game / divination / esoteric (STRUCTURAL: documented historical use).
    fn_nodes = []
    for fn, _ in sorted(FUNC_SORT.items(), key=lambda kv: kv[1]):
        members = ids(lambda c, fn=fn: c["function"] == fn)
        if members:
            fid = "function-" + fn
            add({"id": fid, "name": FUNC_LABEL[fn], "category": "function",
                 "sections": {"What it is": "Cards from decks whose documented use was: %s." % FUNC_LABEL[fn]},
                 "parts": members})
            fn_nodes.append(fid)
    if fn_nodes:
        add({"id": "axis-function", "name": "By Function", "category": "axis",
             "sections": {"What it is": "Game vs divination vs esoteric — documented use, which only turns divinatory after 1781."},
             "parts": fn_nodes})

    # render_as: the orthogonal axes become faceted filter pills in the viewer
    # (the tree keeps the arcana->suit->rank spine). Mirrors the Library HashtagFilter.
    PILL_AXES = ("axis-deck", "axis-age", "axis-number", "axis-lineage", "axis-function")
    # MULTI_LENS_PLAN §3: each axis also declares its full-view renderer (`lens`).
    AXIS_LENS = {"axis-deck": "genealogy", "axis-age": "timeline", "axis-number": "pills",
                 "axis-lineage": "genealogy", "axis-function": "pills"}
    for it in items:
        if it["id"] in PILL_AXES:
            it["render_as"] = "pill-group"
            it["lens"] = AXIS_LENS[it["id"]]

    # emergence_kind: distinguish REAL structural emergences (deck, era, lineage, function —
    # things that historically happened) from analytical LENSES (archetype/suit/rank — ways
    # we re-group the same leaves). Lets a viewer show "the genealogy" vs "the study lenses".
    STRUCTURAL_CATS = {"deck", "era", "lineage", "function", "root", "axis"}
    LENS_CATS = {"rank", "suit", "archetype", "arcana", "rank-cross"}
    for it in items:
        cat = it.get("category")
        if cat in STRUCTURAL_CATS:
            it["emergence_kind"] = "structural"
        elif cat in LENS_CATS:
            it["emergence_kind"] = "lens"

    # Denormalized per-deck index — lets a self-contained viewer (GitHub Pages /
    # Cytoscape) render the genealogy-on-a-timeline from this one file, no globbing.
    deck_summary = []
    for slug, dk in DECKS.items():
        dcards = [c for c in cards if c["slug"] == slug]
        if not dcards:
            continue
        cl = CLASS.get(slug, {})
        md = deck_meta.get(slug, {})
        # common_name (seeded into the grammar metadata) is the canonical short label;
        # fall back to the build-script label if a grammar wasn't seeded.
        common = md.get("common_name") or dk["label"]
        deck_summary.append({
            "slug": slug, "label": common, "common_name": common, "node_id": "deck-" + slug.replace("-", ""),
            "category": md.get("category", "historical"), "year": md.get("year"),
            "era": dk["era"], "era_sort": dk["era_sort"], "date": dk["ed"]["date"],
            "order": cl.get("order"), "function": cl.get("function"), "count": len(dcards),
            "ancestry": "tarot", "tier": cl.get("order"),  # tarot decks lane by trump-order
        })
    # Upstream ancestors / cousins (separate grammars) on the same timeline.
    for a in ANCESTORS:
        md = _deck_md(a["slug"])
        common = md.get("common_name") or a["label"]
        deck_summary.append({
            "slug": a["slug"], "label": common, "common_name": common, "node_id": a["node_id"],
            "category": md.get("category", "historical"), "year": md.get("year"),
            "era": a["era"], "era_sort": 0, "date": a["date"], "timeline_year": a["timeline_year"],
            "order": None, "function": "game", "count": a["count"],
            "ancestry": a["ancestry"], "tier": a["ancestry"],  # ancestors lane by ancestry status
        })

    grammar = {
        "_grammar_commons": {"schema_version": "1.0", "license": "CC-BY-SA-4.0",
            "attribution": [{"name": "PlayfulProcess", "note": "Generated meta-grammar; cards from the public-domain decks in this repo."}]},
        "name": "The Tarot — All Decks, Many Lenses (meta)",
        "description": (
            "A generated meta-grammar aggregating the public-domain tarot decks in recursive-tarot "
            "into one navigable tree: Major Arcana by number, Minor Arcana by suit & rank, plus By Deck, "
            "By Age, and cross-suit By Rank. Each card carries its source deck's editorial provenance "
            "(date, maker, patron, print, game-vs-divination). The whole collection is public domain.\n\n"
            "SOURCE OF TRUTH — read this first. Each card's authoritative detail lives in its own deck at "
            "`tarot/<slug>/grammar.json`. This meta is a *generated index* (a projection) over those decks, "
            "rebuilt idempotently by `scripts/build_meta_grammar.py` — it is NOT a second copy to maintain. "
            "To correct a card, edit its deck; the meta re-derives. The emergence axes below (By Deck, By Age, "
            "By Rank, By Order, By Function, The Tarot) are patterns *over* the decks' cards, not new data. "
            "Provenance is recorded once here, not tagged on each card. (See EMERGENCES.md.)\n\n"
            "ON ORIGINS — read before judging the framing. The documented origin of tarot (1440s northern "
            "Italy) is a trick-taking card GAME: the 'triumphs' (trionfi) were added to an ordinary four-suit "
            "deck so trumps could beat the suits. For roughly three centuries there is no surviving evidence of "
            "tarot used for divination; the cards were openly bought, taxed, gifted, and played across Europe "
            "(the game survives as tarock/tarocchi today). Divinatory tarot is first attested in the 1780s — "
            "Court de Gébelin's (evidence-free) 'ancient Egyptian Book of Thoth' claim, then Etteilla's "
            "purpose-built cartomancy — and was elaborated by 19th-century occultists into the system most "
            "people now assume was always there. So the honest claim is not 'only a game' but: DOCUMENTED AND "
            "FIRST USED AS A GAME; divinatory meaning is a later (18th-century) overlay, not the original "
            "purpose. One caveat is kept throughout: absence of evidence is shaped by what was safe to write "
            "down — informal cartomancy can't be wholly ruled out (see the node 'The Divination Question'). "
            "DEEPER ROOTS (a gaming, not divinatory, lineage): Tang-China money-suited cards → Mamluk Egypt's "
            "kanjifah / Mulūk wa-nuwwāb — the four-suit pack Europe copied when cards reached Iberia & Italy in "
            "the 1370s → Italian trionfi (1440s). Genuinely ancestral decks (Mamluk, the Cary Sheet, the "
            "Rosenwald Sheet, Noblet) are being added, with the cousin branches (Ganjifa) labelled as such, so "
            "the China → Islam → Europe story is visible. Full per-deck notes live in this repo's research/ "
            "library. Scholarship: Dummett, *The Game of Tarot* (1980); Decker, Depaulis & Dummett, *A Wicked "
            "Pack of Cards* (1996); Dummett & McLeod, *A History of Games Played with the Tarot Pack* (2004); "
            "Kaplan, *Encyclopedia of Tarot*; Andrea Vitali, *Le Tarot* (letarot.it); Teikemeier, trionfi.com."
        ),
        "grammar_type": "tarot", "creator_name": "PlayfulProcess", "default_view": "tree", "default_preview": "tree",
        "provenance": "reference",  # apparatus/meta grammar — see docs/DESIGN-two-wings-provenance.md
        "_generated": True, "_do_not_hand_edit": True, "_built_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "_built_by": "scripts/build_meta_grammar.py",
        "_decks": deck_summary,
        "nodes": items,
    }
    # Emergence thumbnails: every composite node (deck / era / lineage / rank / axis)
    # inherits a representative image from a descendant card, so nothing renders blank.
    by_id = {i["id"]: i for i in items}
    def first_img(nid, seen):
        if nid in seen: return None
        seen.add(nid)
        it = by_id.get(nid)
        if not it: return None
        img = it.get("image_url") or (it.get("metadata") or {}).get("image_url")
        if img: return img
        for cid in (it.get("parts") or []):
            r = first_img(cid, seen)
            if r: return r
        return None
    for it in items:
        if it.get("parts") and not (it.get("image_url") or (it.get("metadata") or {}).get("image_url")):
            img = first_img(it["id"], set())
            if img: it["image_url"] = img

    # Grammar-level cover_image_url (the Library/thumbnail card face) — reuse the
    # root node's own inherited image so the tree's entry point and the grammar's
    # cover always match, with zero hardcoded URL to drift out of sync with the
    # decks. Same convention every other deck's grammar.json uses (see
    # scripts/migrate_covers_to_r2.py) — set once at build time, not hand-edited.
    root = by_id.get("root-arcana")
    if root and root.get("image_url"):
        grammar["cover_image_url"] = root["image_url"]

    out_dir = os.path.join(TAROT, OUT_SLUG)
    os.makedirs(out_dir, exist_ok=True)
    json.dump(grammar, open(os.path.join(out_dir, "grammar.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    # summary
    ncards = sum(1 for i in items if i["category"] == "card")
    nmajor = sum(1 for c in cards if c["major"] is not None)
    nminor = sum(1 for c in cards if c["suit"])
    nuncl = sum(1 for c in cards if c["major"] is None and not c["suit"])
    idset = {i["id"] for i in items}
    dangling = [r for i in items for r in i.get("parts", []) if r not in idset]
    print("decks=%d cards=%d (major=%d minor=%d unclassified=%d) nodes=%d dangling=%d" % (
        len(DECKS), ncards, nmajor, nminor, nuncl, len(items), len(dangling)))
    print("wrote", os.path.join(out_dir, "grammar.json"))

if __name__ == "__main__":
    build()
