# The recursive.eco Tarot Collection

An open, scholarship-grounded set of **tarot grammars**: structured JSON datasets, one per
deck, plus a **genealogical meta-grammar** that maps how the decks descend from one another.
The historical decks come from **public-domain** sources (Wikimedia Commons, museum
open-access scans). A few contemporary decks sit beside them under their artists' open
licences, credited on every card.

It is the site [tarot.recursive.eco](https://tarot.recursive.eco) and the tarot library of
[recursive.eco](https://recursive.eco).

**Where things stand (Dec 17 2026)**

- **43 decks and reference grammars** in [`tarot/_collection.json`](tarot/_collection.json):
  the historical decks from the Visconti-Sforza (c. 1451) to the Rider-Waite-Smith (1909), the
  Golden Dawn's Book T, the card games before tarot (Ma Diao, Mamluk, Ganjifa), a few
  contemporary decks, and the reference grammars (the Tree of Tarot, people, books, image sources).
- **27 courses**, each a grammar (`tarot/*-course/`), read in recursive.eco Play.
- **Book T painted.** All 78 cards of the Golden Dawn's Book T, each painted with an AI image
  model from Book T's own words, framed with its symbols, one page per card at
  [tarot.recursive.eco/book-t](https://tarot.recursive.eco/book-t/).
- **Every deck side by side.** The same card across all the decks, in
  [one viewer](https://tarot.recursive.eco/viewers/prototypes/lenses.html) (grammar `all-decks-many-lenses`).
- **Games you can play in the browser:** Trionfi, Tarocchino, Ma Diao, and
  [The Jester's Run](https://tarot.recursive.eco/pages/games/jesters-run.html), a solo poker
  game with a tarot deck (the Knights are jokers, the trumps one-use power-ups).
- **Printed decks, sold at cost** on The Game Crafter, with no markup:
  [Book T: The Golden Dawn's 78 Cards](https://www.thegamecrafter.com/games/book-t:-the-golden-dawn-s-78-cards1)
  and [AI Arcana over Clown Town](https://www.thegamecrafter.com/games/ai-arcana-over-clown-town:-a-tarot-you-can-play)
  (AI trumps over Yve Lepkowski's Clown Town Tarot). See [pages/shop.html](pages/shop.html).
- **Synced with recursive.eco both ways.** A push here updates the app, merging field by field
  with edits made there. An edit made in the app to a deck from this repo comes back here as a
  draft pull request.
- **Ask an AI to do it.** Connect Claude or another assistant to recursive.eco's MCP server,
  `https://recursive.eco/api/mcp` ([how to connect](https://recursive.eco/api/mcp/docs)), to
  read, copy, edit or print any deck here.

**Licensing** (mirrors [Recursive-astrology](https://github.com/PlayfulProcess/Recursive-astrology)):

| What | License |
|------|---------|
| Code — `viewers/`, `scripts/`, `public/` scripts and styles, the site pages (`*.html`, `*.js`, `*.css`), and the format spec `GRAMMAR_FORMAT.md` | [Apache-2.0](LICENSE) — see [NOTICE](NOTICE) |
| Content — grammar data (`tarot/`), research dossiers (`research/`, `_research/`), `docs/`, `course/`, `print/`, `recording/`, image metadata, and the images PlayfulProcess made | [CC-BY-SA-4.0](LICENSE-CONTENT.txt) unless a file says otherwise |
| Third-party — `public/vendor/cytoscape.min.js`; `pages/courses/images/github-mark.svg` | Cytoscape.js: MIT, © The Cytoscape Consortium (licence in the file header). The GitHub mark belongs to GitHub and is used only as a link icon |
| The names "recursive.eco" and "Recursive", and the spiral logo (`public/recursive-logo.svg`, `public/recursive-mark.svg`, `public/spiral-*.svg`, `public/spiral/spiral-v2.svg`, `public/favicon.svg`) | Not licensed — see [TRADEMARKS.md](TRADEMARKS.md) |

The CC-BY-SA licence covers our own text and structure, never the card images. The old art is
public domain, but a scan can carry its holder's terms (the BnF's Gallica scans are free only
for non-commercial reuse), some photographs are CC BY-SA, and the contemporary decks belong to
their artists. Each deck credits its sources in its grammar.json, and
[docs/rights/](docs/rights/RIGHTS-AUDIT-2026-10-04.md) says what each image is and what is still unknown.
The code was MIT until September 2026; copies taken
before then keep that licence.

If you are a tarot historian or collector and found this from the Tarot History Forum:
**welcome, and please correct us.** See *Contributing* below.

> **This repo is the canonical home for the tarot grammars.** Each deck lives at
> `tarot/<slug>/grammar.json` and declares this repo as its source via `_github_url`.
> The platform ([recursive.eco](https://recursive.eco)) indexes these files; edits and
> pull requests here are the authoritative source. (See *Relationship to
> recursive.eco-schemas* at the bottom.)

## Work in progress

This is a work in progress. I published it mainly so the pages could be served, and it isn't
finished. Contributors are welcome: open an issue or send a pull request, however small.

The idea behind [recursive.eco](https://recursive.eco) is a hypothesis, not a claim: that we may
need to learn together how to create the conditions for recursive eco-improvement, rather than
race toward recursive self-improvement.

I have built this alone for a year and a half. If any of it is useful to you, the most
helpful thing is a second pair of hands: a correction, a deck, a course, a better rule for The
Jester's Run. Small pull requests are welcome.

If your work appears here and you'd like it featured differently, removed, or given a shelf of
your own, please write to pp@playfulprocess.com.

---

## What this is (and is not)

- **Is:** an open, machine-readable map of tarot's documentary history — each deck's
  cards with iconography, history, correspondences (where the tradition has them), and
  honest tradition notes. It renders at [recursive.eco](https://recursive.eco) as cards,
  readings, and a genealogy tree.
- **Is not:** a divination product dressed up as history. Where a deck was a **game**
  deck (Visconti, Marseille, Minchiate, Charles VI…), every card says so — divination is
  a later (post-1780s) overlay, not the deck's origin.

### Accuracy principles we try to hold
- **Historical decks: public domain, from scans we may reuse.** No copyrighted deck is
  reproduced (**Thoth, 1944** is referenced, never copied). A scan can carry its holder's
  terms even when the old art is public domain; [docs/rights/](docs/rights/RIGHTS-AUDIT-2026-10-04.md)
  says what each image is.
- **Contemporary decks only under their artists' open licence**, credited on the deck and the
  card: Clown Town Tarot by Yve Lepkowski (CC BY-SA 4.0), and the decks PlayfulProcess made.
- **AI-made pictures are labelled as AI-made.** Book T's paintings say so on the deck, the
  card pages and the printed box.
- **No forced equivalences.** Etteilla renumbered Death to 17; the Golden Dawn swapped
  Strength↔Justice; Minchiate's zodiac/element cards have *no* standard equivalent; Sola
  Busca's classical figures only *loosely* map. We mark these honestly rather than
  flattening them.
- **Game vs. divination is labelled**, per card.
- **The Tarot History Forum** (and Dummett's scholarship) is consulted for **facts**;
  no forum text is reproduced (it's author-copyrighted).
- We will be wrong about things. Corrections are the point.

---

## The decks

The full, current list is [`tarot/_collection.json`](tarot/_collection.json); the site shows
it as the [library](https://tarot.recursive.eco/viewers/cards.html). By branch:

| Branch | Decks (`tarot/<slug>`) |
|---|---|
| Before tarot | Ma Diao, Mamluk, Ganjifa |
| Roots (Milan, Ferrara) | Visconti-Sforza, Cary-Yale Visconti, d'Este, the Cary Sheet, the Rosenwald Sheet |
| A-order (Bologna, Florence) | Minchiate, Tarocchino di Bologna, Tarocco Siciliano |
| B-order (Ferrara) | "Charles VI" |
| C-order and Marseille | Tarocco Piemontese, Tarot de Marseille (Conver), Tarot de Besançon, Jacques Viéville, Tarot de Paris, Jean Noblet, Belgian (Vandenborre) |
| Sui generis | Mantegna Tarocchi (not a tarot, and the deck says why), Sola Busca |
| Occult | Court de Gébelin, Etteilla I–III, Oswald Wirth, Papus, the Golden Dawn's Book T (`book-t`, painted), Golden Dawn with Rider-Waite-Smith imagery, Rider-Waite-Smith (Waite's *Pictorial Key*) |
| Other traditions | Petit Lenormand |
| Contemporary and community | Clown Town (Yve Lepkowski), Arlecchino's Augmented Arcana, Tarocchino Arlecchino, The Ontoject, 36 Tattvas, Anecdotes, Christmas: The Rebirth, Bus Passengers |
| Reference | The Tree of Tarot (genealogy), People & Institutions, Books Behind the Tarot, Image Sources |

---|---|---|---|
| `tarot/visconti-sforza-tarot` | Visconti-Sforza | 85 | oldest near-complete (Milan, c.1451) |
| `tarot/cary-yale-visconti-tarot` | Cary-Yale (Visconti di Modrone) | 73 | six courts + theological virtues (c.1442) |
| `tarot/charles-vi-tarot` | "Charles VI" (Gringonneur) | 18 | Ferrarese / B-order (c.1450–80) |
| `tarot/minchiate-florence-tarot` | Minchiate | 106 | Florentine 97-card / A-order |
| `tarot/tarot-de-marseille-conver` | Tarot de Marseille (Conver 1760) | 83 | printed standard / C-order |
| `tarot/oswald-wirth-tarot` | Oswald Wirth | 23 | Continental esoteric (1889/1926) |
| `tarot/golden-dawn-book-t-tarot` | Golden Dawn (Book T) | 84 | full GD correspondences, RWS imagery |
| `tarot/etteilla-i-livre-de-thot` | Etteilla I — Livre de Thot | 78 | first divination deck (1788) |
| `tarot/etteilla-ii-egyptian` | Etteilla II | 78 | 1838 edition |
| `tarot/etteilla-iii-oracle-des-dames` | Etteilla III — Oracle des Dames | 78 | 1865 edition |
| `tarot/tree-of-tarot` | **The Tree of Tarot** (meta-grammar) | 32 | the genealogy itself |

Also migrated into `tarot/` this round: Tarocchino di Bologna, Mantegna "Tarocchi" (to
explain it is *not* a tarot), Court de Gébelin's plates, Besançon/Swiss 1JJ, and
Tarocco Siciliano. Also live on the platform (not yet migrated here): a public-domain
Marseille, Rider-Waite-Smith, Sola Busca, and the Bolognese-styled modern "Tarocchino
Arlecchino."

The full historical roadmap (fixes owed, future features, the Supabase build log) lives
in the source repo — see *Relationship to recursive.eco-schemas* below.

---

## The genealogy (how to read the tree)

`tarot/tree-of-tarot/grammar.json` is a meta-grammar whose **items are the decks**,
built on **Michael Dummett's A/B/C trump-order** classification:

```
Italian trionfi (c.1440s)
├─ A-order (Bologna/Florence) ── Tarocchino di Bologna · Minchiate · Tarocco Siciliano
├─ B-order (Ferrara) ─────────── "Charles VI" · d'Este
└─ C-order (Milan/West) ──── Visconti/Cary-Yale ──► Tarot de Marseille ──► occult decks
   (Sola Busca = a sui-generis offshoot)
```

It corrects a common belief: **the Marseille is *not* descended from the Bolognese
Tarocchino** — they are cousins (C- vs A-order), both children of the common root. The
meta-grammar uses the platform's *reference-item* structure (see `GRAMMAR_FORMAT.md` →
"Reference items & meta-grammars") so each leaf can open the full deck, and
`default_preview: "tree"` renders it in the tree-viewer.

---

## How it's built (for contributors)

- **Format:** `GRAMMAR_FORMAT.md` is the contract. Each deck is one
  `tarot/<slug>/grammar.json`; the collection index is `tarot/_collection.json`.
- **Layout:** decks live under `tarot/`, grouped into genealogical branches
  (roots · A/B/C-order · occult · sui-generis · `_meta`) by `_collection.json`.
- **Images:** the historical decks hot-link public-domain scans (mostly Wikimedia Commons via
  stable `Special:FilePath` URLs, filenames pulled from the Commons API, not guessed);
  `docs/rights/image-ledger.json` records each one. Book T's paintings and glyphs live in
  `tarot/book-t/`; their prompts are in [`tarot/book-t/PROMPTS.md`](tarot/book-t/PROMPTS.md).
- **Generated pages:** `card/`, `book-t/`, `deck/` and `sitemap.xml` are written by
  `scripts/build_card_pages.py`; never hand-edit them. Book T itself is built by
  `scripts/build_book_t_deck.py`. Run `python scripts/check_all.py` before a pull request.
- **Games:** `pages/games/`. The Jester's Run is `jesters-run.html` and `jesters-run-engine.js`.
- **Printing:** `print-products.json` lists each deck's print status and rights; the print
  itself goes through recursive.eco's Game Crafter integration (`docs/games/PRINT-BUTTON.md`
  in the recursive-eco repo).
- **Assembly:** the grammar JSONs are standalone data now — **to change a deck, edit
  `tarot/<slug>/grammar.json` directly.** The one-shot scripts that first built them
  (`build_tarot_collection.py`, `stamp_canonical_repo.py`, the per-deck `build_*.py`) have
  moved to `scripts/archive/` and must not be re-run; see `scripts/archive/README.md`.
  What's still live in `scripts/`: `check_all.py` (the gate), `build_meta_grammar.py` +
  `build_people_grammar.py` (regenerate the two `_generated` grammars),
  `refresh_collection.py`, and the print/proofing pipeline.
- **Courses:** each course is a grammar too, `tarot/<id>-course/grammar.json` (and
  `tarot/how-to-contribute`), read in recursive.eco Play's Continuous view; the site links there
  (the map is `courses-play.js`). Edit the grammar in the app or the file. The old course viewer and
  its `.mdx` sources retired on Oct 23 2026; `pages/course-viewer.html` only forwards old links.
  `course/` keeps only the booklets and `golden-dawn-dignities-not-reversals.mdx` (which
  `scripts/build_gd_dignity_figures.py` draws into).
- **Printed books** now live in book-repo ([PlayfulProcess/recursive-books](https://github.com/PlayfulProcess/recursive-books));
  this repo's book projects (`course/books/`, `scripts/generate_book.py`) were deleted on Oct 27 2026.
- **Provenance:** the original per-deck generators (`generate_<deck>.py`), build logs,
  and the master history/roadmap docs live in the source repo,
  **recursive.eco-schemas** — see below.

### Repo docs (map)

| Doc | What it covers |
|---|---|
| [`GRAMMAR_FORMAT.md`](GRAMMAR_FORMAT.md) | The grammar-JSON shape (the contract) — mirrored copy; canonical version is [`recursive.eco-schemas/GRAMMAR_FORMAT.md`](https://github.com/PlayfulProcess/recursive.eco-schemas/blob/main/GRAMMAR_FORMAT.md). |
| [`EMERGENCES.md`](EMERGENCES.md) | The cataloguing model — emergences as patterns over referenced leaves; the source-of-truth contract; how it carries to recursive.eco. |
| [`MULTI_LENS_PLAN.md`](MULTI_LENS_PLAN.md) | How an emergence picks its renderer (`render_as` / lens). |
| [`CLAUDE.md`](CLAUDE.md) | The working rules and the map of every script: the most up-to-date description of how the repo works. |
| [`FUTURE_PLAN.md`](FUTURE_PLAN.md), [`docs/plan/NEXT-SESSIONS.md`](docs/plan/NEXT-SESSIONS.md) | Older roadmaps (from June 2026), kept for history; the current state is at the top of this file. |
| [`research/`](research/) | Per-deck history essays (`00`–`14`), `AUDIT-historical-claims.md`, `ENRICHMENT_PLAN.md`. |

> Transparency: these grammars are **AI-assisted** (drafted with Claude, reviewed by the
> maintainer). That is exactly why outside scholarly review is wanted.

---

## Contributing & corrections

Corrections from historians are the most valuable thing this repo can receive.

- **Spotted an error** (a date, an attribution, a mis-mapped archetype, a bad image)?
  Open a GitHub **issue** or a **pull request** against the relevant
  `tarot/<slug>/grammar.json`. This repo is the canonical source, so a merged PR here
  is what the platform re-indexes.
- **New decks and games** are welcome too: a deck you made under an open licence, a spread, a
  course, or a change to The Jester's Run's rules.
- **Copyright:** public-domain sources, or work under an open licence with its credit;
  paraphrase + attribute, never copy copyrighted text
  (see `CLAUDE.md` → *Copyright Boundaries*). Forum posts and modern deck art are
  copyrighted — cite, don't reproduce.
- **Attribution:** contributors are credited in each grammar's `_grammar_commons.attribution`.

### Sharing this work (plan)
- **Post to the Tarot History Forum** as a human, with this repo link, an upfront note
  that it's AI-assisted, and an explicit invitation to correct — *not* by scraping the
  forum (it blocks bots and its posts belong to their authors).

---

## Relationship to recursive.eco-schemas

This repo (`recursive-tarot`) is one **topic collection** in a multi-repo model — the
**canonical, curated home for tarot**. The broader [`recursive.eco-schemas`](https://github.com/PlayfulProcess/recursive.eco-schemas)
repo is the **catch-all** for every other grammar family (I Ching, sequences, philosophy,
…) and the place where these decks were originally *built* (the `generate_<deck>.py`
generators, build logs, and the master history/roadmap docs live there).

| | `recursive-tarot` (here) | `recursive.eco-schemas` |
|---|---|---|
| Role | Canonical home for tarot | Default catch-all + build provenance |
| Layout | `tarot/<slug>/grammar.json` | `grammars/<slug>/grammar.json` |
| For tarot decks | **Authoritative** (edit/PR here) | Frozen archive (being retired) |
| Holds | Decks + collection index + viewers | Generators, build logs, roadmap, all non-tarot |

How they fit the platform: recursive.eco reads grammars from **Supabase** (a fast,
queryable read-index); a grammar's `_github_url` records which repo is its authoritative
source. For tarot that URL points here. This is the **GitHub-as-database** model — see
`recursive-eco/docs/GITHUB_AS_DATABASE.md` for the full architecture (the index sync,
the publish-destination choice, and the "add your own public repo" advanced option).

**This file is the entry point for the tarot collection.**
