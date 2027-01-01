# Changelog

Newest first. One bullet per shipped thing.

## Jan 1 2027 — Book T: thirteen paintings now show the number of objects Book T gives

- Wands 4 to 10, Swords 8, 9 and 10, Cups 6 and 7 and the Eight of Pentacles, corrected by script from the deck's own
  paintings (`scripts/fix_book_t_counts.py`, `scripts/fix_book_t_hands.py`), no image model. Book T's text is unchanged.
- The pictures are files in `tarot/book-t/paintings/`; each card keeps its earlier painting in its illustrations.
- The credits no longer say every count was checked: the Dec 18 2026 repaint had missed these thirteen.
- The film page can also play all 78 cards (`pages/golden-dawn-path.html?mode=deck`, no button: for the recorder): the
  suit cards down the ten spheres, each court on its Golden Dawn seat, then the Keys back up the 22 paths.
- `scripts/build_book_t_tgc.py` builds the print faces again (it stopped on the numbered ring added Nov 27 2026).

## Oct 20 2026 — Book T's linocut, second pass

Her "ok" to the proposed second pass.

- **Two inks on the Keys**: gold for crowns, stars, lights and instruments, and the Key's own element for everything
  else (a sign's triplicity, or a planet's elemental temperament: Saturn Earth, Jupiter Air, Mars and Sun Fire, Venus
  and Moon Water, Mercury Air; Judgment takes its Fire). **The elements keep their ink on every card**: water prints
  blue, fire red, land olive, wherever they appear.
- **Bigger Key figures in poses of their own**, set out in each Key's `linocut` layers in `compositions.json` (the
  full imagery ignores them; the elements stay the composition's): new carved poses `figure-walk` (a profile),
  `figure-kneel` and `figure-hang` (the Hanged Man, one leg crossed behind); the Fool, Hermit, Death, Lovers and the
  Universe walk, the Star kneels and pours, the risen in Judgment kneel.
- **Carved**: pillar, wheel, wreath, the great and small stars, sun, moon, dog, tomb, Tau, wall, path, scythe, vessel,
  table, cube altar, lantern, a pool; the eagle, bull, goat and ibis; the horse, stag, goat, bull, lion, ram and angel
  heads (crests and the Kerubim). 78 blocks in all.
- **A lighter ground**: paper cut with long olive strokes and grass ticks, instead of solid black.
- **Ten of Cups**: the uppermost cup now lies on its side with its mouth to the left, held at its foot by the hand,
  pouring into the left-hand upper cup, its lotus above the mouth (both the full imagery and the linocut).

## Oct 20 2026 — Book T's linocut: a fifth picture set, the full imagery printed as a relief print

Her words: "I think the images are overall a bit ugly and childlike so I would ... try to make a new version focusing on
making them pretty. Maybe linocut style."

- **The print** (`scripts/build_book_t_linocut.py`, `--check` in check_all): the same compositions as the full imagery
  (`tarot/book-t/full-imagery/compositions.json`), so the linocut shows the same hands, counts, glyphs and placements
  Book T gives, printed in black on warm paper with one ink per card (Fire vermilion, Water deep blue, Air ochre, Earth
  olive, the Keys gold); a carved arch with cut spandrels, a dog-tooth border, a black cartouche with the title left
  standing in paper; gouge patterns, the soft edge of a pulled print and the paper's grain as SVG filters.
- **The blocks** (`tarot/book-t/parts-linocut/`, CC BY-SA 4.0, README): the hand from clouds and the clasped hands,
  scroll clouds, wands, swords, cups, Book T's pentacle, roses, lotuses, flames, waters, land, the figures (a carved
  mask with closed eyes, not a blank), thrones, crowns, the tower, the lightning, horses, riders, wings, chariot, lion,
  leopard, mantles. Parts without a block print from the full imagery's part, pulled into the print's inks.
- `tarot/book-t/linocut/<id>.svg` (78) and `edition: "Book T deck, linocut"` on each card; the 1912 page's Pictures
  switch has a sixth button, **Linocut**; the static Book T pages list it.

## Oct 20 2026 — Book T's full imagery: a fourth picture set, everything Book T's text describes

Her words: "go through the whole deck and render a full imagery in this style as an alternative to current rendering."

- **The parts** (`tarot/book-t/parts/`, 118 SVGs): the white radiating angelic hand issuing from clouds (grasping, and
  open-palmed), the two hands clasped in the grip of the First Order, the suit symbols (wand, small flaming wand, sword,
  dagger, cup empty/full/running over, Book T's pentacle with its white centre, red Greek cross and twelve rays), roses,
  buds, petals, lotuses, flames, waters, lands, clouds, the court figures (rider, seated, standing; crowns, helmets,
  wings, mantles, thrones, chariot), their beasts and crests, and the Keys' figures and things. Drawn for this site as
  hand-written SVG (no font, icon or image copied), CC BY-SA 4.0; the README lists them.
- **A spec per card** (`tarot/book-t/full-imagery/compositions.json`): the Book T sentence it follows and its layers
  (parts, glyphs, stems and streams). Where the text is thin or ambiguous the spec carries a `note` saying what was
  chosen. The Keys: Book T gives them meanings only, so they are drawn from the Key's title and its traditional figure,
  as symbols, with no faces.
- **The composer** (`scripts/build_book_t_full_imagery.py`, `--check` in check_all): writes
  `tarot/book-t/full-imagery/<id>.svg` (78, in the iconography's frame and caption) and one `metadata.illustrations`
  entry per card, `edition: "Book T deck, full imagery"`. `--png DIR` renders PNGs and two contact sheets.
- **The 1912 page's Pictures switch** has a fifth button, **Full imagery** (`build_book_t_page.py`, the template).
- Both picture-set generators now replace their own illustration entry in place, so neither reorders the other's.
- **Iconography fix (a playtest found it)**: the courts printed "21° Taurus" where Book T says "20 Degree Taurus". The
  degrees under the ruled signs now come from Book T's own sentence (`text_degree` in
  `build_book_t_iconography.py`: "20 Degree X", "the Twentieth Degree", "the last Decan", "the second Decan" are all the
  20th degree); all twelve Knights, Queens and Princes print 20° and 20°. The deck's `metadata.rules` still says "21°"
  (from `build_book_t_deck.py`, read as "above 20"), and the static pages show that string.

## Oct 19 2026 — Book T's iconography: a third picture set, glyphs placed where Book T places them

Her words: "the lord of strife has iconography like this: Above the middle wand is the sign Saturn, and below
is that of Leo ... That are not rendered in the cards ... render an iconography as elements that goes into each
card, like astro signs and Hebrew letters in SVG and ... a composition in SVG as composed node."

- **The glyphs** (`tarot/book-t/glyphs/`, 46 SVGs): the seven planets, the twelve signs, the four elements and
  Spirit, the twenty-two Hebrew letters. Drawn for this site as plain SVG strokes (no font or icon set copied),
  CC BY-SA 4.0 like the deck; its README records this.
- **The composer** (`scripts/build_book_t_iconography.py`, `--check` in check_all): reads each card's own
  metadata and Book T's sentence for it, and writes `tarot/book-t/iconography/<card id>.svg` (78, about 6 KB
  each). The 36 small cards: the decan's planet above the central symbol and its sign below, in the order Book T
  names them (the Six of Pentacles names Taurus first, so Taurus is above), on small daggers or flaming wands
  where Book T says so; the suit's symbols counted as Book T counts them (the Ten of Swords: eight with the points
  falling away and two crossed in the centre); the corner letter is the one Book T gives the card ("Geburah of
  י"). The Keys: the Hebrew letter in the centre, its attribution above, the Path below. The Aces: the element
  above, the letter of the Name below. The courts: the element of the element above, the signs they rule below
  (the Princesses: the quadrant round the Pole).
- **The third picture set**: each card's `metadata.illustrations` gains one entry, `edition: "Book T deck,
  iconography"`, at `https://tarot.recursive.eco/tarot/book-t/iconography/<id>.svg`. recursive.eco's Play
  offers it in its Pictures choice with no app change (a set most pictured nodes carry). The 1912 page's
  Pictures switch has a fourth button, **Iconography** (`build_book_t_page.py`, the template).
- Not drawn: the hands and clouds Book T describes (left to the painted pictures), and the Keys' scenes (Book T
  gives none). The look waits for her eye.

## Oct 18 2026 — Book T (1912): Book T's own pictures beside the text, and a picture switch

- **Other Golden Dawn texts on the Book T deck** (her words: "Let's add other pd golden dawn texts to book t"):
  every card gets **Waite, Pictorial Key (1911)** (A. E. Waite, a member of the Order, *The Pictorial Key to the Tarot*; he
  describes the Rider-Waite-Smith picture, and the section says so) and each Key gets **Case, Introduction to the Tarot (1920)** (Paul
  Foster Case's entry for its Hebrew letter, *An Introduction to the Study of the Tarot*, Chapter III, with the
  booklet's caveat on Lamed and Nun). Book T's words stay first. Written by `scripts/import_gd_texts_to_book_t.py`
  (idempotent, `--check` in check_all). Mathers' *The Tarot* (1888) is not in yet: no scan found from a source
  we can cite.

- **The 1912 page shows Book T's own deck** (`pages/book-t.html`, built by `scripts/build_book_t_page.py`):
  each card's picture is now the Book T deck's line art (tarot/book-t), with a **Pictures** switch at the top:
  Book T · Painting · Rider-Waite-Smith (her words: "people should be able to select ... RWS image or ours").
  One choice for every picture on the page, remembered on the device. A picture opens the card in the Book T
  deck. The first note links the deck three ways: the tarot viewer, recursive.eco, and its grammar file.
- The pictures come from each Book T card's `metadata.illustrations` (line art first, then the painting),
  matched by the anchor in its "In Book T's table" section.

## Oct 15 2026 — Caster Studio: spreads saved as castings on recursive.eco (no more /api/spreads)

- **Save to recursive.eco ↗** (`viewers/caster-studio.html`, beside Update spread): the spread on the board
  becomes one of your castings on recursive.eco, a Private casting grammar written through its one grammar
  save. The page hands the spread over in recursive.eco's `?importSpread=` link, in a new tab; a casting with
  the same name is updated, not duplicated. (The paper-plane "Send to recursive.eco" was removed in Jul 2026
  because the profile list it wrote into lost spreads; recursive.eco no longer writes there.)
- **My spreads** in the dropdown are read from `GET /api/preferences` (your casting grammars), not
  `/api/spreads`, which recursive.eco retires once this lands (one casting store, its D19).
- **The light-model hint** reads `/api/preferences` only. A signed-out visitor gets the defaults there, so
  the separate "you are not signed in" line is gone; the hint still shows when your saved model is a light one.

## Oct 14 2026 — Cards: the Decks picker fixed, lean buttons, Draw & reflect in the assistant, a mic by the search

- **Decks picker (`viewers/deck-picker.js`):** the black search bar was a dark-theme fill left behind;
  every colour now comes from `theme.css`. The list scrolls (a flex child needed `min-height:0`), so
  All / None / Load stay on screen. The picker sits under its button and scrolls with the page; it opens
  above when there is no room below, re-places on resize, closes on Escape or a second click.
- **Icons:** Decks shows the grammar glyph, not the assistant's sparkle (cards and Explorer). Draw &
  reflect carries the sparkle. Both copied into `icons.js` from recursive.eco's `icons.tsx`
  (`GrammarIcon`, `SparkleIcon`).
- **Lean header buttons:** no purple, no boxes, recursive.eco's toolbar style. Draw & reflect keeps its
  words in gold; Edit, Print and Report are icons with a tooltip and a screen-reader label.
- **A mic beside the search** (`site-header.js`, every page), like YouTube's: speak, and the words wait in
  the assistant's chat box, not sent (`RecursiveAssistant.ask`). Your browser's language first (pt-BR or
  English). Without an assistant on the page the words become a search; a browser without speech
  recognition (Firefox) shows no mic. Chrome and Edge transcribe through their maker's speech service.
- **The card pop-up's buttons** (Cast, Edit, Copy) are gold too, no purple.
- **Draw & reflect opens the assistant beside the page**, on the Tarot tab (I Ching or Astro for those
  grammars) with this deck, via `RecursiveAssistant.open({tab, deckId})`. Ctrl/Cmd-click, embeds, and
  decks with no app id keep the old path: the reading on recursive.eco in a new tab.
## Oct 14 2026 — search: one page per card, a sitemap, robots.txt

- **`card/<card>.html`** (78) and **`tarot-card-meanings.html`**, written by `scripts/build_card_pages.py`: each Rider-Waite-Smith card
  with its text in the HTML (the viewers render it only in JavaScript, so search engines saw a page called "Cards"). Waite's 1911
  words and, for the minors, his upright and reversed meanings; then Book T (1912) in its own section; Pamela Colman Smith's card as
  a Commons thumbnail (330/500 px, not the 1.2 MB R2 original). Unique titles and descriptions, canonical, Open Graph, JSON-LD
  (WebPage + Chapter of the Pictorial Key, BreadcrumbList; CollectionPage + ItemList on the list), previous/next.
- **`sitemap.xml`** (96 URLs, `lastmod` from `data/sitemap-lastmod.json`) and **`robots.txt`**: new; both were 404.
- `index.html`: canonical, og:image, Twitter card, WebSite JSON-LD, and a line linking the card meanings. check_all runs the build's `--check`.

## Oct 13 2026 — the Ontoject study: the Trickster between every card, Reversed: hubris

- **Slower:** the three animated cards loop about 1.8x slower (16 s, 18 s); the sequence morphs in 2 s and holds 3 s.
- **The Trickster between every card:** in play it morphs into a wobbling, overdone copy of the card it follows,
  then slips into the next. Motion off: a still Trickster frame. Stopping mid-Trickster returns to the card.
- **Reversed: hubris:** her reversal rule, in her words, as a new section of the study, with her cards' own
  lines (Balance; the Cosmic Topology reversals). A toggle on the animated page draws every glyph overdone.

## Oct 13 2026 — study: The Ontoject, one life

- **A study, `course/ontoject-one-life.mdx`:** the Ontoject deck's trumps read as the development of one being,
  birth at XII–XIII, in the deck's own names and order; the poem the deck grew from, in full, and its film
  (youtube.com/watch?v=VErR7QPHKnA); the Trickster from *The Path of the Ontoject*; and the Fool, the
  Trickster and the Joker: the Fool as the unnumbered excuse card, the Joker from American euchre
  (Farley 2009, pp. 8, 82, 113; Wintle, WOPC), zero from Court de Gébelin. Unchecked claims carry a visible
  editorial note that links to Ways to Contribute. In the courses gallery.
- **The animated page, `pages/studies/ontoject-one-life.html`:** three animated cards and the 22 trumps as
  morphing glyphs, self-contained; light only, colours from `theme.css`, the card art keeping its own ochre.

## Oct 13 2026 — branch `research/farley-motives` (pushed, not merged): why they did it, from Farley (2009)

- **A "Why" section on ten people:** Court de Gébelin, the Comte de Mellet, Etteilla, Éliphas Lévi, Oswald
  Wirth, Wynn Westcott, MacGregor Mathers, the Golden Dawn, A. E. Waite and Pamela Colman Smith. What moved
  them, in the record's terms, with Farley's page on each point. `build_people_grammar.py` now pulls `## Why`
  into the people grammar (after Who) and lists `farley2009` in its bibliography.
- **Gébelin's motives, not a forgery charge:** a lost "primitive world", the Masonic Egyptomania, Hermetic
  prestige, a game unknown in Paris, the honour of decoding it (Farley pp. 101–104). Farley gives it as his
  belief without evidence, and the page says so.
- **Game to oracle, dated:** 1770 piquet cartomancy, 1781 Gébelin and Mellet, 1782 the censors refuse
  Etteilla's "Egyptian" tarot book, 1783–85 his tarot books, 1788 his deck (Farley pp. 106–111). On
  Etteilla's page and in the Divination Question essay (meta grammar and the history course), which now also
  dates the Bolognese sheet of c. 1750 (p. 95).
- Where sources differ on intent (Westcott: Farley on the Cipher Manuscript, Decker et al. on the Sprengel
  letters), the page says which says what. No quotation over 15 words.

## Oct 12 2026 — branch `history/check-against-farley-2009` (pushed, not merged): the history checked against Farley (2009)

- **Farley read at last:** the history dossiers were checked claim by claim against Helen Farley, *A Cultural
  History of Tarot* (I.B. Tauris, 2009), from a library copy. `farley2009` in the .bib now says read, with the
  first edition's ISBN. Page numbers are that edition's.
- **Qualified, with the page:** Court de Gébelin's Masonic initiation (Farley: 1776, *Les Amis Réunis*, p. 101,
  against the page's 1771); the Golden Dawn's founding date (Farley: 20 March 1888, p. 129, against 1 March);
  Lévi and the Tree of Life (Farley credits the trump-to-path alignment to the Golden Dawn, p. 132); Mellet as
  first to pair trumps and Hebrew letters (Farley gives Lévi, pp. 113, 132); the Thoth deck (paintings published
  as cards only in 1969, p. 142); tarot divination before 1781 (a Bolognese sheet of c. 1750, p. 95).
- **Confirmed, citation added:** Etteilla's dates, 1770 manual, 1788 society and the 1838 Grand Etteilla II;
  Mellet's identity and dates; Westcott's dates and coronership; Waite's birth and 1891 initiation; Smith's flat
  fee; the Sola Busca photographs; Mayer 1939; Marziano before 1425; Lévi's dates; the Cipher Manuscript's custody.
- No quotation over 15 words; the book's text stays in a private library.

## Oct 10 2026 — branch `book-t-images` (pushed, not merged): Book T deck, a first picture on all 78 cards

- **Book T deck (`tarot/book-t`), 78 pictures:** each card's `image_url` is an SVG (line art + flat fills,
  under 1 MB, the card's name and Book T title set as real text under the picture), traced from an AI
  painting (`gemini-2.5-flash-image`) prompted from Book T's own words for that card. `metadata.illustrations`
  holds both, the SVG (`is_primary`) and the painting, each with credit and licence (CC BY-SA 4.0, the deck's).
  Temporary by design: PlayfulProcess improves them over time.
- **`tarot/book-t/PROMPTS.md`:** per card, the Book T (1912) passage, the prompt written from it, what was left
  out (the decan glyphs, set as caption text instead; Hebrew letters), the painting and SVG links, and a
  "Redo first" list. For the Keys, Book T gives no picture: their prompts start from each Key's title.
- **Four cards from the Oct 8 pilot** (Queen of Cups, Knight of Swords, Prince of Pentacles, Princess of
  Wands) are its chosen paintings, re-traced with this deck's captions.
- **`build_book_t_deck.py`:** the description and `image_credit` now say the pictures exist (a re-run keeps
  every `image_url` and `metadata.illustrations`, as before). `search-index.json` rebuilt: the Book T cards now
  carry their picture.

## Oct 10 2026 — branch `format-v2-nodes` (not pushed; goes live in the switch window): grammar format v2

- **Every grammar file is format v2** (recursive.eco `docs/architecture/model-track/FORMAT-V2-NODES.md`):
  `items` → `nodes`, `composite_of` → `parts`, `ref_document_id` / `ref_item_id` → `ref_grammar_id` /
  `ref_node_id`, `item_type` → `node_type`, `category: "edition"` → `"selection"`, `metadata.source_item_id`
  → `metadata.source_node_id`, and `level` is gone (depth is computed from `parts`). `_collection.json`'s
  per-grammar count `items` is now `nodes`.
- **Generators write v2** (`build_meta_grammar.py`, `build_people_grammar.py`, `build_book_t_deck.py`,
  `course_to_grammar.py`, `build_contribute_grammar.py`, `refresh_collection.py` and the rest of `scripts/`,
  archived one-shots renamed mechanically); a rebuild gives back the converted files.
- **Checks:** `check_all.py` validates `parts`; the tree-of-tarot branch rule finds branches by depth from
  `parts`; `validate-grammar.mjs` requires `nodes`.
- **Viewers read v2 only** (cards, tree, explorer, genealogy, course, print, table, caster, sequence, games,
  `reference-resolve.js`, `course-embeds.js`, `dimension-engine.js`); levels shown in the viewers are computed
  from `parts`, so the meta grammar's badges now read its real depth (a rank group is L2, not L3).

## Oct 8 2026 — branch `sources/wirth-own-words` (PR, not merged; stacked on `due/oct8`): Wirth in his own words

- **Wirth deck, 22 cards:** each card now quotes Wirth's *Le Tarot des imagiers du Moyen Âge* (Paris, 1927)
  in French with page numbers, from the BnF copy on Gallica (public domain), with this site's English
  translation: the opening of his chapter on the card (`Wirth`) and his *Interprétations divinatoires*
  (`Divinatory meanings (Wirth, 1927)`, replacing the editorial `Upright` line). The old `Wirth` section,
  labelled "translated from" this book, was checked against the 1927 text and was not Wirth's words.
- **Correspondences:** Wirth's own constellations per card (his table, p. 76) added; the older
  "Astrological association" line labelled as editorial.
- **Symbol notes:** eleven sentences that gave Golden Dawn Hebrew letters (Wheel to Judgement) removed,
  Strength's numbering note corrected, every note labelled as editorial.
- Source: `research/sources/wirth-imagiers-1927.json`. Scripts: `scripts/import_wirth_1927.py` (`--check`),
  `scripts/archive/wirth_symbol_letters_2026_10_08.py` (one-shot, `--check`).

## Oct 8 2026 — branch `sources/etteilla-own-words` (PR, not merged; stacked on `due/oct8`): Etteilla's own words

- **All three Etteilla decks, all 78 cards:** `Upright` and `Reversed` are now Etteilla's own word for each
  leaf, as printed, with this site's English translation, page and scan link, from the *Dictionnaire
  synonimique du Livre de Thot* (Paris, 1791), pp. 19-57, whose preface says he printed these words on each
  leaf (e.g. 2 *Eclaircissemens* / *Feu*; Ten of Cups *Ville* / *Courroux*). Transcription, notes and the
  two printing irregularities: `research/sources/etteilla-dictionnaire-synonimique-1791.md`. Etteilla II and
  III say the words are those of his 1789 deck and that their own captions are not transcribed.
- The paraphrases they replace (22 trumps, 16 courts per deck) moved to
  `tarot/_archive/etteilla-paraphrases-2026-10-08.json`; the courts' "person well-disposed" label is gone;
  the number cards' "not transcribed yet" line is gone; three Knights whose word is an event say so; on II
  and III, card 78 no longer calls La Folie the female querent.
- Still unread: Etteilla's third cahier (1783-1785) on Gallica, which answered with a security check.
  App-side step in `docs/plan/APP-SCENE-CLEANUP-CHECKLIST-2026-10-05.md`.
- Script: `scripts/archive/etteilla_own_words_2026_10_08.py` (one-shot, idempotent, `--check`).

## Oct 8 2026 — branch `practice/ledger` (PR, not merged): a reading path and a revision ledger

- **`docs/practice/READING-PATH.md`:** 177 days, one course section and one card a day, from why to read
  at all, through PlayfulProcess's own practice and the voices, into the history, ending with making.
  Every card link was checked against the deck's grammar (item exists, has an image).
- **`docs/practice/REVISION-LEDGER.md`:** one line per course chapter (229) and per deck (36), plus the
  reference grammars, each with a status, a date and notes. All start as "not yet read in practice";
  how that was seeded from git is written at the top, with the note for future sessions to update a
  line whenever she practises with it.

## Oct 8 2026 — branch `course/review-decisions` (PR, not merged; stacked on `due/oct8`): the course review decided

- **Courses:** the 38 items of `docs/plan/COURSES-REVIEW-2026-10-08.md` decided against sources; 35
  applied as factual changes in the smallest wording (one in part; mirrored in the course grammars and the anthology),
  3 dropped with the reason recorded there. Site copy in `index.html` and `pages/play.html` too.
- **Strength and Justice:** `research/synthesis/strength-justice-numbering.md` lists what Mathers (1888),
  Book T in *The Equinox* (1912), the Rider-Waite-Smith cards (1909) and Waite (1911) actually print. The
  Golden Dawn moved the attributions (Leo to Strength, Libra to Justice); the 1912 printing still numbers
  Fortitude 11 and Justice 8; the 1909 deck is the first known to print VIII and XI. The dossiers, the
  Golden Dawn deck's notes and `same-card-every-deck` now say so.

## Oct 8 2026 — branch `due/oct8` (PR, not merged): due edits on the decks and the courses

- **Etteilla number cards:** the 40 "Upright" lines per deck (one template copied across the suits) moved to
  `tarot/_archive/unsourced-pip-uprights-2026-10-08.json`; each card says no source for his words is given
  here yet. Trump and court upright lines kept, labelled as paraphrase. App-side step added to
  `docs/plan/APP-SCENE-CLEANUP-CHECKLIST-2026-10-05.md`.
- **Wirth and Conver:** the "Upright" summaries kept, each labelled as editorial (no tradition wrote them).
- **Golden Dawn:** a short editorial note on each of the 16 courts where Book T's figure differs from the
  Rider-Waite-Smith picture (quoting Book T and Waite only); the 22 Keys item carries Book T's own table for
  a majority of one kind of card ("A Majority of Keys: Strong forces beyond the Querent's control",
  *The Equinox* I(8), 1912, p. 205). The Tarot Reader points to it.
- **Courses:** clear factual slips corrected in the smallest way (dates, names, a qualifier); the rest is a
  list for PlayfulProcess in `docs/plan/COURSES-REVIEW-2026-10-08.md`.
- Script: `scripts/archive/due_edits_2026_10_08.py` (one-shot, idempotent, `--check`).

## Oct 7 2026 — branch `reversals/sourced-only` (PR, not merged): reversed meanings only where a source gives them

- **Removed** (archived in `tarot/_archive/unsourced-reversals-2026-10-07.json`): the 78 `Reversed` on the
  Conver Marseille (no source gives the Marseille pattern reversals; its Tradition Note now says so), the 22
  on Oswald Wirth (his text gives none), and on each Etteilla deck the 40 pip and 16 court reversals (not
  Etteilla's: one template repeated across the suits, and invented "ill-disposed" persons).
- **Kept:** Etteilla's 22 trump reversals, now labelled as paraphrase (card 8, and card 13 on Etteilla I,
  replaced by the wording the research file cites); Waite's own reversals; Book T's own "if ill dignified"
  sentences; Yve Lepkowski's guidebook meanings. Golden Dawn's editorial `Reversed / Ill-Dignified` left
  the repo with PR #43 and is still in the app (see `docs/plan/APP-SCENE-CLEANUP-CHECKLIST-2026-10-05.md`).
- Script: `scripts/archive/remove_unsourced_reversals.py` (one-shot, `--check`).

## Oct 7 2026 — branch `sources/oct7` (PR, not merged): sources and coherence

- **Farley:** in print as the Bloomsbury Academic paperback (2019); the editorial view now says the book was
  not read here; her open-access "Out of Africa" (2011) read and cited; her death (9 July 2025) noted.
- **Open-access sources** added and cited where they support the repo: Depaulis 1984 (Gallica), IPCS
  pattern sheet 001, Pratesi 1989, Strube 2016, Pooley 2023.
- **Tree of Tarot data:** the Italian trionfi, the Ontoject and Anecdotes now sit in branches (new
  Contemporary branch); every node has a numeric year (Lévi no longer drops off the timeline; "20th–21st c."
  no longer lands at 2050); Charles VI and Anecdotes have one date everywhere; `check_all.py` checks the tree.
- **Coherence:** mechanical joins only (the ring is "Tree of Tarot" everywhere, practice words, dates and
  counts that disagreed between files, stale statuses). The seams in her prose are listed for her in
  `docs/plan/COHERENCE-2026-10-07.md`.

## Oct 6 2026 — merged: the Tarot Reader

- **The Tarot Reader** (`reader/`): instructions to paste into a claude.ai Project so Claude reads a
  spread in this site's style (notation, Book T and Waite quoted briefly, patterns, questions not
  instructions, links to each card's page on recursive.eco); a spread format with four starters
  that also load in the Spread Caster; and a self-contained grid page that lays the cards on the
  spread. Not yet tried in claude.ai itself.

## Oct 6 2026 — Book T: Strength and Justice had each other's 1912 text

- `scripts/import_book_t_1912.py` used Book T's key numbers (8 = Justice, 11 = Fortitude) as indexes into the deck's
  Rider-Waite-Smith order (8 = Strength, 11 = Justice). It now translates Book T's number to the deck's
  and asserts Book T's own table. Fixed on `major-08-strength` and `major-11-justice`; the other 20 keys were right.

## Oct 5 2026 — Yve Lepkowski's own words, and her pictures checked

- **Her text, word for word, from her guidebook pages**: Anecdotes (31 sections), Clown Town (11),
  Tarocchino (62 card descriptions, 4 meanings), Augmented (2 descriptions, 2 meanings). These were
  paraphrases from the June import; one Anecdotes interpretation was not hers at all. Verse
  epigraphs and song lyrics are left out. What is ours is marked editorial. Each deck's
  `modifications` note says what is hers and what is ours.
- **Her pictures, checked against the files in her Downloads ZIPs:** three decks match exactly.
  The Petit Lenormand Cross showed the Roads picture and now shows her Cross; the Tarocchino
  significators were cropped and now show her whole cards (files in `tarot/*/images/`).
- Report: `docs/rights/YVE-DECKS-AUDIT-2026-10-05.md`, with a correction (Il Vecchio's
  chronos/kairos meanings are hers). One-offs: `scripts/archive/yve_*.py`.

## Oct 5 2026 — merged: what is new, and what was not thoroughly verified

PlayfulProcess merged the cloud session's work (PR #44) and the rights work (PR #43). New, and not
thoroughly verified:

- **From the papers (Sosteric, Semetsky, Fawaid, Depaulis, Bauduin):** research notes written with
  AI from the papers, spot-checked only.
- **The Card Table:** its notation passes 11 tests, but the page was looked at once, locally.
- **The Case 1920 booklet:** transcribed text, not proofread against the 1920 printing.
- **Court de Gébelin's birth years:** the dispute is reported from the sources, not settled.
- **The draft paragraph** (`docs/plan/DRAFT-what-a-reading-can-do-semetsky-sosteric.md`) stays a
  draft.
- **Book T (1912) on the Golden Dawn cards:** checked against the OCR of the 1912 scan (median 86%
  of each card's 4-word runs found; the lowest, 65–70%, are pages with noisy OCR). Not proofread
  line by line.
- **The image ledger** (`docs/rights/`) reads what Wikimedia Commons says about each image, not
  the holders' own terms, and checks no pictures.
- **The audit of Yve Lepkowski's decks** matches sentences automatically, and leaves the images
  unchecked.
- **The archived Scenes** were moved as a block, not reviewed one by one.

## Oct 5 2026

- **The Golden Dawn cards carry Book T's own words.** Book T was printed in *The Equinox* I(8),
  1912, and is public domain. Each of the 78 cards now has a `Book T (1912)` section, verbatim: the
  full description and meaning of the aces, courts and 36 numbered cards, and Book T's brief
  meaning of each key. The text (`research/sources/book-t-equinox-1912.txt`) was checked against
  the scan of the 1912 issue (median 86% of 4-word runs found in its OCR; the rest is OCR noise).
  The paraphrases and the AI-written `Symbol` sections moved to
  `tarot/_archive/golden-dawn-editorial-2026-10-05.json`. `scripts/import_book_t_1912.py` writes it.
- **Yve Lepkowski's licence found** on her Downloads page: CC BY-SA 4.0 for all five decks.

## Oct 4 2026

- **AI-written Scenes archived.** At PlayfulProcess's word, the 1,500 "Scene" sections (machine
  descriptions of the card images) left 22 decks for `tarot/_archive/ai-scenes-2026-10-04/`, one file
  per deck, with a README saying what they were and why they went. Where a tradition wrote its
  cards down, the cards will carry its own text.
- **Rights audit** ([docs/rights/RIGHTS-AUDIT-2026-10-04.md](docs/rights/RIGHTS-AUDIT-2026-10-04.md)).
  The site says **open**, not public-domain (35 lines: home, about, historian, contribute,
  play, shop, print page, course credits, channel manifest, README); README and NOTICE say the
  CC BY-SA covers our text, never the card images. Song lyrics removed from Anecdotes Tarot
  (74 cards) and its scraped guidebook files; the song title, album and year stay. Conver's 24
  Tarot World Project photographs relabelled CC BY-SA 4.0; Mantegna credited to Cleveland;
  the Gallica credit added to six decks showing BnF scans; rights and sale gates on seven
  print-listed decks. New `scripts/audit_image_rights.py` checks all 1,998 card images on
  Commons and writes `docs/rights/IMAGE-LEDGER.md`.

## Aug 10 2026

- **Explorer speaks the deck's language.** Trumps render as Roman numerals (0 · Fool, I…XXXV),
  courts as Page/Knight/Queen/King — display-only, numeric sort untouched. The muddled raw
  `number` chip is retired wherever the derived axes exist. The "Lineage ▸ Deck" preset now
  works on the default view (branch backfilled from the collection). Cell thumbnails reserve
  their box before loading — several cards in one cell no longer collapse to "just the last
  one". Organize presets read as click-only; the drag affordance belongs to the field chips.
- **Two data truths restored:** Minchiate's early trumps carried RWS-equivalent numbers in
  `trump_number` (Papa Two said 5); they now carry the deck's own sequence. Bologna's Love and
  The Old Man had their numbers under a key the meta-build never read — now read. Unnumbered
  trumps are down to the three Cary-Yale virtues, which history genuinely left unnumbered.
- **Researcher journeys + course seed** in `_research/`: six real art-history questions tested
  against the live Explorer (two navigable, two exposed the bugs above, two are open decisions —
  the wall's missing decks, and normalization hiding printed numbers). Course seed: "Same Card,
  Every Deck".
- **Home:** Bus Passengers joins the community section ("Rumi's guest house, on a bus"); the
  36-Tattvas tile shows the Śuddhavidyā plate instead of a near-black square. The deck's
  description now carries the guest-house frame, in our own words.
- **The ribbon is sitewide** via the shared footer — ambient, once per page, dismissible.
  Spiral draw slowed 3x (7.2s) to match the calmer loader tempo, both repos.
- **Ākāśa's disc is ink-black** per the canonical symbol (her call), air's hexagram inherited
  down the element accumulation.

## Aug 8 2026

- **Explorer: the saved-layout key is versioned** (`explorer-spec-v2:`). A layout saved before the
  Aug 7 axis change pinned readers to the old `number` rows, so nobody saw the new Trump × Deck
  default. The old entry is left in place, just no longer read.
- **Card numbers backfilled** where they were sitting unread in an item's id or name
  (`scripts/backfill_numbers.py`, idempotent, additive-only). Cards that genuinely have no number
  in the historical record — Minchiate's zodiac trumps, Cary-Yale's extra virtues, Bologna's four
  Papi — are deliberately left unnumbered rather than invented.
- **Bus Passengers gains a fifth tier — "Knowing passengers: how you know what you know"**: The
  Intuition (whose `Thoughts` layer is three words long, because intuition announces rather than
  argues), The Interface, and The Predictor. Each names its school, never a living teacher, and
  each carries its own shadow — for The Intuition, that it can never show its work, so a true
  recognition and a conditioned prejudice feel identical from inside.
- **36 Tattvas: the accumulating qualities.** Each gross element carries the qualities of every
  element above it — space has sound, air adds touch, fire form, water taste, earth smell — so
  earth holds all five and is dense precisely because it is the most inclusive. Written into
  tattvas 32–36 plus a new concept card; the kañcuka cards gained `Mirror` fields pointing back to
  the śakti each one contracts.
- **`bus-passengers` deliberately unmapped in `_eco_ids.json`** — see the note in that file. For a
  GitHub-synced grammar, holding a tier out of the repo *deletes it from the app*; the two copies
  cannot carry different item sets while they share one identity.
- Oracle ribbon is now theme-aware (follows OS preference, `data-theme`, or a `.dark` class) and
  paints no surface at all, so it can sit on a dark app panel as well as this parchment.
- **Honest carry-forward, not silent drop.** Three items promised in the Aug 7 revamp plan's
  Phase 2 did NOT ship in this round and are logged in `BACKLOG.md` §F instead of quietly
  disappearing: deriving `genealogy-tree.html`/`timeline.html`'s duplicated `SLUG_MAP` from
  `metadata.source_deck` (turns out `tree-of-tarot/grammar.json` items carry no `source_deck` at
  all — verified, not assumed — so there's nothing to derive from yet); unifying `cards.html`'s
  two "Group by" states (`deckGroupField` persists to the URL hash, `pillAxisId` still doesn't);
  and quieting the two benign signed-out 401s from `auth-widget.js` in DevTools. Also deleted:
  `cards.html`'s dead `.sync-action` CSS rules (no matching element in the file — leftover from
  the Aug 7 sweep).

## Aug 7 2026

- **Revamp arc, phases 1–5 (see `_research/TAROT-REVAMP-PLAN-2026-08-07.md` + the truth audit in
  `_research/audits/`).** In one push:
  - **Explorer becomes a comparison instrument.** `build_meta_grammar.py` derives `role`
    (trump/pip/court/other), `trump_number` and `rank` per card — splitting the overloaded
    `number` field that mixed trump numbers with pip ranks. New default landing view:
    **Trump × Deck** (each trump as a row across all 13 decks). Presets rebuilt on the clean
    axes; empty buckets now name themselves ("— (no trump_number)"). Fixed the
    deck-misattribution bug (cross-link `metadata.deck` no longer beats the real deck — 47
    cards were rendering under the wrong deck).
  - **Truth-audit fixes.** Caster: "Contribute a spread on GitHub" now pre-fills the actual
    spread JSON; "Update spread" says honestly that changes live in this tab; `?src=` handoff
    from tree-viewer now pre-selects the deck. Tree-viewer: Copy-to-My-Grammars resolves the
    real app UUID from `_eco_ids.json` (hides when unresolvable); no-tree fallback no longer
    404s. Course-viewer: dead presentation-mode machinery removed, hero-pill relocation fixed,
    `?grammar_id=` listing path no longer throws.
  - **Dead-code sweep.** Retired `<view-switcher>` element gone everywhere (script kept only
    for the `?lens=` redirect, v13); cards.html loses its Supabase-era dead family (sync
    buttons, type toggle, orphaned menus, dead SigninModal gate → direct flow sign-in link).
  - **Bus Passengers** imported as `tarot/bus-passengers/grammar.json` (30 items, Tiers 1–3 +
    4a). The Four Mountains tier (Cree teaching, elder John Crier) is deliberately held out
    pending attribution review — linked to decolonialfutures.net in the description instead.
    Featured on Play page + Play menu; registered in `_collection.json` + `_eco_ids.json`.
  - **36 Tattvas de-Wallis'd.** All quotes/attributions to Christopher Wallis rewritten in our
    own words per the name-a-school rule, grounded in Kṣemarāja/Sanderson/Torella (sources
    hyperlinked in the description). Three new concept cards: anupāya, ṣaḍadhvan, and "Why
    Thirty-Six, Not Twenty-Five". Fixed the twelve-vowels slip.
  - **Oracle ribbon (preview).** `viewers/oracle-ribbon.js` — the rolling disclaimer as slow
    crossfading creed fragments under the casting board. Gated behind `?ribbon=1` until
    approved.
  - Header dropdown close-on-gap fix shipped earlier today (`site-header.js` v46 → now v47
    with the Play-menu addition).

## Jul 30 2026

- **Course editorial pass — the book applied to the courses.** Worked from
  `_research/TAROT-COURSES-EDITORIAL-NOTES-2026-07-27.md` (the book *Tarot as Myth* read against
  every course). Four groups of fixes, all in the source essays — never in the generated anthology:
  - **The colonial-oracle picture, named as such.** `intention-setting` keeps *game → crystal ball →
    gate* but as one reader's path through **one European lineage**, with a new paragraph saying the
    crystal ball is a datable European commercial figure and not what "oracle" means (Azande /
    Mambila / Ifá / Umbanda, the last in the first person only). `how-tarot-works`' "Gates and
    oracles" became "The crystal ball and the gate" for the same reason.
  - **False genealogy, applied to ourselves.** `divination-traditions`: "Modern tarot… inherits all
    of this" → *descends from none of this; keeps company with, and borrows from, on a dated
    modern choice*. `tarot-today`: astrology's "unbroken line" → the actual chain of transmissions,
    "foretelling" → "what the scribes read as omens", the pyramid-era astrologers cut.
    `tarot-and-the-crack`: "some say… Hermes Trismegistus" now carries its authors and dates
    (Court de Gébelin 1781, Etteilla, Haich 1953) and "this ancient wisdom" is retired.
    `history-of-tarot`: a sentence under the Waite epigraph on what he installed in place of Egypt.
  - **Outsider voices marked as outsider voices.** Moore (1957) attributed in-sentence in both
    `what-a-reading-can-do` and `how-tarot-works`, with Innu (Naskapi) on first mention and the
    bibliography line de-verdicted; Tacitus dated (98 CE) and the runes inference marked as the
    author's; Tibetan *Mo* no longer ranked by closeness to the house stance but named as a
    borrowing; the universal frame narrowed (title: **How Humans Have Cast Lots**) with a
    ch-20 caution against flattening, and the "whose fairness, whose adaptation" guard moved *above*
    the synthesis it has to govern.
  - **Golden Dawn: two courses became one.** `how-the-golden-dawn-read-the-tarot` merged into
    **`walking-the-golden-dawn-path`** — retitled *The Golden Dawn — the Map and the Walk*, eleven
    sections, the map (Book T, decans, courts, Aces, the RWS origin) beside the walk (four gates),
    with the duplicated founding / Tree / disclaimer / sources paragraphs stated once. The id is
    unchanged, so `voices.json`, `book.json`, the course grammar folder and the inbound links all
    still resolve; the old file is a stub on the `the-light-of-tarot.mdx` pattern. In the same pass
    the Smith credit is stated structurally (named in the *Pictorial Key*, dropped from the market
    name, flat fee and no royalties — how commissioned illustrators were and mostly still are paid)
    and the Order's Kabbalah is named as a Christian-occultist adaptation of a living Jewish
    tradition. `site-header.js`, `course/_courses.json` and `book.json` follow.
  - Regenerated: `build_reading_course.py`, then `course_to_grammar.py` for all twelve touched
    courses; `check_all.py` green with `dangling=0`.
- **One branch: `main`.** The old Pages branch (`claude/website-content-cards-plan-xwn8lj`) merged
  into `main` with a real merge commit, and GitHub Pages now serves `main` in deploy-from-branch mode
  (`build_type: legacy`). Site, app-sync and Pages are one branch; the Actions workflow stays
  deploy-free (re-adding `deploy-pages` would fail against a legacy-configured site) and root
  `.nojekyll` is what keeps the build from running Jekyll. Documented in CLAUDE.md; the old branch is
  retired, not deleted.
- **One source per deck.** Three occult decks each carried several *other* authors' complete card
  texts, so a reader could not tell whose claim they were reading and Papus's chapters sat in three
  places at once. Split by `scripts/one_source_per_deck.py` (idempotent; `--check` verifies without
  writing; it hard-fails if a single removed character is not preserved elsewhere):
  - `golden-dawn-book-t-tarot` → **Book T only** (100 sections removed: 78 Waite + 22 Papus). The
    editorial `Scene` / `Symbol` / `Research note` stay.
  - **NEW `rider-waite-smith-pictorial-key`** — 78 cards, the same RWS scans re-used (not
    re-uploaded), carrying Waite's own *Pictorial Key* (1911) text as the single source.
  - **NEW `papus-tarot-des-bohemiens`** — 22 majors, Oswald Wirth's plates (the ones Papus's book
    reproduces) with Papus's *Le Tarot des Bohémiens* (1889) as the single source. Marseille
    numbering: VIII Justice, XI Strength. Majors only — the book's minor material is suit-wide
    theory, not per-card, so none was invented.
  - `oswald-wirth-tarot` and `court-de-gebelin-tarot` → Papus removed (22 each).
  - The three Papus copies proved byte-identical per card (modulo Book T's VIII↔XI swap), so the
    corpus is now stored once. Rule + deck→source table written into `GRAMMAR_FORMAT.md`.
- **Maker credit sits at deck level, not on all 78 cards.** The `people-of-tarot` cross-link pill
  resolves a whole biography into a collapsed box on the item; stamped on every card of a deck that
  is one box repeated 78 times. Removed from the 15 decks where it repeated on *every* item (1,065
  items total) — `noblet-tarot`'s single dedicated `overview` item keeps its pill, which is the
  pattern to follow. Credit now reads factually at deck level, e.g. "Art by Pamela Colman Smith
  (Rider-Waite-Smith, 1909), credited by Waite in his text though not in the deck's market name."
  `people-of-tarot` is untouched — person → featured card still works.
- **Card detail: the pager stopped eating the last line.** In `viewers/cards.html` the sticky
  prev/next footer parked 2rem above the scroll container's bottom edge while its negative margin
  removed those same 2rem of scrollable height, so at full scroll the closing lines sat ~8px under
  the bar with no way to scroll clear. Fixed at the desktop breakpoint; verified at 1280px and 375px.

## Jul 27 2026

- **Spread Caster (`viewers/caster-studio.html`): the spread's NAME is now a real, visible field;
  position text never truncates; row/column headers; Create-editor icon parity.** Builder-reported
  round of fixes:
  - **The name you are editing is always on screen.** The working spread's name used to live only in
    the small grey `#spreadmeta` line, where it shared one slot with the *description* — so an
    imported spread's description overwrote its name, a saved reading blanked it, and Clear all wiped
    it. An assistant-built spread ("Nature's Negotiation") therefore showed up in the builder as an
    anonymous "✎ Custom". Name and description are now separate state (`spreadName` / `spreadDesc`)
    behind one setter, `setSpreadIdentity()`; the name renders in a large, always-editable **Spread
    name** field and in the Custom dropdown entry (`✎ Nature's Negotiation (editing)`). Every writer
    — contract, cast JSON, export filename, Contribute, Update spread — reads it from there.
  - **Whole position text, always.** Position meanings were cut at 60 characters ("…where the
    movement o") and labels were `white-space:nowrap` + ellipsis. Labels, meanings, card names and
    deck names now wrap in full in a text column 1.9× the card's width (centred over it via a
    symmetric negative margin), and an un-cast position's box grows to fit its meaning.
  - **Aggregate headers (`axes`).** A grid spread can declare a row/column meaning ONCE instead of
    repeating it in every cell name: optional `axes: { rows:[{label,meaning?}], cols:[…] }` on the
    spread contract (plain strings and the flat `row_labels`/`col_labels` form are accepted too).
    Column headers render across the top of the board and row headers down the left, positioned by
    clustering the positions' own x/y so they line up with the real grid. Editable in Custom mode via
    two comma-separated fields. Omitted entirely when unused — spreads without axes render exactly as
    before. Documented in `docs/plan/ORACLE-RECEIVE-CAST-SPEC.md` (appendix).
  - **Presentation-app editing.** **Shift-click** multi-selects positions, dragging any selected one
    moves the whole selection, **Ctrl/⌘/Alt-drag** leaves the originals in place and drops copies at
    the new geometry, **Esc** clears the selection and **Delete** removes it. Remaining ideas
    (marquee select, align/distribute, snap guides, undo) are in the new `WISHLIST.md`.
  - **Icon + order parity with the recursive.eco Create editor** (`EditorToolbar.tsx`): the spread
    toolbar moved next to the name and now reads **+ · fork · | · import · export · | · save**, with
    Create's own SVG shapes — its fork ("save as your own copy") for **Save as new** and its floppy
    ("save changes") for **Update spread**. Import/export were also *swapped* relative to Create
    (the arrow pointing down into the tray is import, up out of it is export); fixed.
  - **Paper plane removed.** The `#sendEco` "Send to recursive.eco" icon never reliably landed the
    spread in My Spreads; the button and its `sendToEco()` / `ecoImportUrl()` helpers are gone, and
    Create has retired the paper plane from its own icon language.
  - **Lightweight-model hint.** The Studio pins no model — the assistant sidebar is flow's `/assistant`
    embed and flow resolves the model from the account (`preferences.modelQuality`; signed-out guests
    are forced onto the light model). When a light model is active the Studio now shows one
    dismissible line pointing at the account setting. A hint, never a block.

## Jul 16 2026

- **Spread Caster (`viewers/caster-studio.html`): pull your own "My spreads" from recursive.eco +
  fix the Update-vs-Save-as-new logic (it was backwards).** Follow-up to the save/update work below:
  - **My spreads in the dropdown.** On load the page now pulls the signed-in user's saved spreads
    from recursive.eco (credentialed, CORS): primary `GET /api/spreads`, falling back on 404 (or an
    unreachable primary) to `GET /api/preferences` (which carries the same `spreads[]`, as
    `{ preferences: { spreads: [...] } }`). Each entry is a `{v:1, name, positions:[{label,
    meaning?, x?, y?}]}` contract; valid ones populate a new **"My spreads"** `<optgroup>` inserted
    between the built-in presets and Custom. Selecting one applies it like a preset (loads onto the
    board, ready to cast) via the tolerant `placePositions()` (missing x/y → deterministic layout).
    Fully defensive: signed-out / 401 / error / timeout adds NOTHING — the dropdown is byte-for-byte
    today's. New helpers: `fetchMySpreadsJson()`, `extractSpreadsList()`, `normalizeMySpread()`,
    `loadMySpreads()`, `resolveSpreadName()`.
  - **Update-vs-Save-as-new fixed (was exactly backwards).** The **Update spread** button showed
    only when a *built-in preset* was the working spread and hid for the user's own custom spreads —
    the opposite of useful. Now: custom-built, `?spread=`-loaded, imported, and **My spreads**
    working spreads ARE updatable (Update rewrites the working spread's positions in memory; for a
    My spread it also patches the in-memory copy and flashes "Updated — ✈ Send to sync" to remind
    the user to paper-plane it back); shared built-in presets are NOT updatable (Save as new only).
    Gated by a single `isBuiltinPreset()` helper.
  - **Note:** the tarot casting surface and the spread builder are the SAME page — `caster.html` is
    a redirect stub to `caster-studio.html` — so there was no dropdown-code duplication to extract.
  - **Verified** in headless Chromium (served over `python3 -m http.server`, endpoints mocked):
    signed-out load leaves the dropdown unchanged with no page errors; built-in preset → Update
    hidden, Save-as-new shown; Custom → both shown; a mocked `/api/preferences` envelope adds the
    "My spreads" group (2 spreads, incl. a no-x/y one that lays out across the board, not stacked),
    and selecting one loads it with Update visible. Screenshots read and confirmed. NOT verifiable in
    the sandbox: the real authed My-spreads fetch (needs a signed-in session on tarot.recursive.eco
    once the flow endpoint is deployed with CORS for the tarot origin).

- **Spread Caster (`viewers/caster-studio.html`): deterministic layout (no more center pile),
  save/update affordances, sidebar-targeting paper-plane, and an honest drag hint.** Follow-up to
  the send/receive work below:
  - **No more center pile.** Spreads that arrive without x/y (AI-built via the `eco-spread`
    postMessage, a `?spread=` contract, or a bare/legacy import) are now laid out deterministically
    instead of stacking at 0.5/0.5: 1–4 positions → equidistant horizontal row; 5 → cross (center,
    above, below, left, right); 10 → classic Celtic Cross; any other count → an evenly spaced grid.
    Same 0–1 canvas-fraction convention. Positions that already carry x/y keep them untouched. One
    shared `placePositions()` helper backs `loadSpreadContract()` and both file-import branches.
  - **Save / update after drag.** When a named preset is the working spread, a new **Update
    spread** button writes the dragged geometry back into it (so re-selecting keeps the layout);
    **Save as new** turns the current arrangement into a fresh named custom spread (prompts for a
    name). Export, the paper-plane Send, Save-reading, and Contribute already read the live
    positions, so they carry the updated x/y automatically. Both buttons are ghost-styled and show
    contextually.
  - **Paper-plane targets the sidebar.** The Send-to-recursive.eco URL now appends `&openSidebar=1`
    to `?importSpread=` so the flow app auto-opens the chat sidebar on arrival (new tab / origin
    logic unchanged). Extracted `ecoImportUrl()`.
  - **Honest geometry hint.** A subtle, dismissible one-liner near the board tells users the
    positions are auto-arranged and they can drag + Update/Save to keep a layout (remembered per
    browser via localStorage).
  - **Verified** in headless Chromium (served over `python3 -m http.server`): 3/5/10-position
    contracts without x/y render as row / cross / Celtic Cross (screenshots confirmed — not
    stacked); Update spread + Save as new click with no JS errors (Save as new → custom, name
    persisted, Update spread hides); the paper-plane's opened URL contains both `importSpread=` and
    `openSidebar=1`.

- **Spread Caster (`viewers/caster-studio.html`): split "Clear all", added spread send/receive
  with recursive.eco, and embedded the shared assistant.** Three builder-requested changes plus
  the assistant embed:
  - **Split "Clear all" into two buttons.** New **Clear casting** drops the drawn cards but KEEPS
    the spread (layout, positions, labels, meanings) so you can re-cast into the same shape;
    **Clear all** keeps its old behaviour (wipes everything, layout included). Same ghost-button
    styling.
  - **Send / receive spreads ↔ recursive.eco (the pinned spread contract).** New paper-plane
    **Send to recursive.eco** icon next to Export/Import encodes the current spread as the pinned
    wire format — `base64url(JSON)` of `{ v:1, name, positions:[{label, meaning?, x?, y?}] }`,
    x/y as 0–1 canvas fractions, capped at 15 positions — and opens
    `https://flow.recursive.eco/?importSpread=<enc>` in a new tab, where the app saves it into the
    user's My Spreads. The `?spread=<base64url contract>` receiver (how the app's "Fine-tune in the
    builder" links arrive) now decodes and loads onto the canvas + into the editors ready for
    fine-tuning; it's tolerant of missing `v`/`name`/`meaning`/`x`/`y` and preserves unknown extra
    fields.
  - **Existing file import/export kept — tolerant reader, strict writer.** The file Import still
    reads the legacy `{_type,_version,positions:[{n,…}]}` shape (and full readings with cards);
    the file Export now emits the contract shape (`{v:1,name,positions:[{label,meaning,x,y}]}`,
    plus a tolerated `description` for presets), so everything written from here going forward is
    contract-shaped.
  - **Embedded the ONE recursive.eco assistant on the page.** Added the shared sparkle-star
    launcher (`assistant.js` → the flow `/assistant` collapsible sidebar) to the Caster, and
    upgraded `assistant.js` so a page can declare its embed context via
    `<body data-assistant-context="…">` — the Caster passes `context=spread-builder` so the flow
    side knows where it's hosted (other pages that include `assistant.js` are unchanged). The page
    listens for `{ type:'eco-spread', spread:<contract obj> }` postMessages from the flow origin
    (origin-checked) and loads the AI-built spread onto the board live — no navigation, no reload.
    ONE `loadSpreadContract()` loader backs both the `?spread=` URL receiver and the postMessage
    channel. Site-wide rollout of the assistant to every open-site page (via a shared include) is
    the noted follow-up — deferred here to avoid double-mounting on the ~9 pages that already carry
    `assistant.js`.
  - **Verified** in headless Chromium (served over `python3 -m http.server`): 3-position spread →
    Cast fills all 3 → Clear casting keeps the 3 positions with cards gone → Clear all empties the
    board; reload with `?spread=<sample>` renders the positions/labels (incl. a position with no
    meaning + an unknown extra field, both tolerated); Send to recursive.eco opens the exact
    `flow.recursive.eco/?importSpread=` URL decoding back to the contract; an `eco-spread`
    postMessage from `https://flow.recursive.eco` loads 4 positions live while the same message
    from a wrong origin is ignored. The shared launcher's star FAB itself couldn't be exercised in
    the sandbox (no route to `recursive.eco/js/assistant-launcher.js`) — that half is wired by
    reading the existing pattern, not live-tested here.

## Jul 12 2026

- **Fixed: the AI assistant button was completely invisible on `viewers/cards.html` and
  `viewers/tree-viewer.html`.** Builder reported "ai icons in tarot are not uniform" from a
  screenshot; investigation found the real bug was worse than a style mismatch — both
  pages' `#assistant-toggle` button carried an inline `style="display:none;"` with no JS
  anywhere in either file that ever removed it, so the button never rendered at all (only
  `pages/course-viewer.html`'s matching button was visible). Removed the dead `display:none`
  from both. While in there: (1) their `.assistant-toggle` `box-shadow` was still the old
  amber/gold `rgba(154,115,34,0.4)` left over from *before* the Jul 7 2026 purple→plum
  recolor (commit `8bda0dc`) — `course-viewer.html` got the matching plum shadow
  (`rgba(95,42,76,0.45)`) in that commit but the other two were missed; brought them in
  line. (2) None of the three manual buttons/panels had the Jul 9 2026 z-index fix that
  `assistant.js`'s shared shell got (`.rec-assistant-shell` forced to `2147483000` because
  this site's sticky `site-header.js` is `z-index:50` and auto-reveals on scroll-up,
  painting over anything lower) — the three manual `.assistant-toggle` /
  `.assistant-frame-container` rules were still `z-index:40`, so the same header-covers-panel
  bug could hit them. Bumped all three to `2147483000` to match. Net effect: all three
  manual-iframe pages now render an identical, always-visible plum sparkle FAB (same glyph,
  size, color, position, stacking) — internally consistent with each other. Did **not**
  attempt to pixel-match the shared `assistant.js` pattern's actual FAB (the flow app's
  `AssistantRail`: a transparent purple-ring circle with a context-specific glyph overlay,
  confirmed by reading `apps/flow/src/components/shared/AssistantRail.tsx` +
  `icons.tsx` in the private app repo) — that pattern lives inside a cross-origin iframe on
  the shared-script pages (can't be restyled from here regardless), and recoloring these
  three back toward the app's purple would undo the Jul 7 2026 builder-approved plum
  recolor (chosen specifically to stop a gold+neon-violet clash). Flagging this as a
  deliberate scope call, not an oversight — the shape family (four-point sparkle) already
  matches; only the ring-vs-solid-fill treatment and the purple-vs-plum hue differ, and
  changing those needs a real design proposal + green light, not a quiet fix.
  Verified locally: served the repo over `python3 -m http.server`, screenshotted all three
  fixed pages plus two `assistant.js` pages (`index.html`, `deck.html`) via headless
  Chromium at desktop (1280×900) and mobile (390×844) widths. Confirmed the button now
  appears (previously blank) on `cards.html`/`tree-viewer.html`, matches `course-viewer.html`
  pixel-for-pixel, and sits clear of the header at both widths. Could **not** verify parity
  against the actual shared-script FAB — this sandbox has no route to `recursive.eco`, so
  `assistant-launcher.js` never loads and `index.html`/`deck.html` show no assistant icon at
  all in the screenshots (expected sandbox limitation, not a site bug).
- **New sitewide `assistant.js` — the ONE shared recursive.eco assistant sidebar, finally
  on this repo too.** This is the pattern source that `recursive-astrology/assistant.js`
  was modeled on (its header comment says so), but recursive-tarot itself never had the
  equivalent file — this repo instead had two older, page-specific patterns. `assistant.js`
  loads the shared shell (`https://recursive.eco/js/assistant-launcher.js`), which iframes
  the flow app's `/assistant` embed — the exact same star FAB and tabbed sidebar (Chat ·
  Tarot · I Ching · Astro · Story) every recursive.eco page mounts, with auth carrying
  because tarot.recursive.eco is a `.recursive.eco` subdomain. Included on `index.html`,
  `deck.html`, `genealogy.html`, `pages/course.html`, and `pages/print-viewer.html`
  (following astro's placement pattern: right after the `site-footer.js` include). Carries
  over astro's Jul 9 2026 z-index fix (`.rec-assistant-shell` forced above this site's own
  sticky `site-header.js`, which shares the identical z-index:50/auto-hide-reveal pattern).
- **Retired the hand-rolled `viewers/course-assistant.js` chat widget** (own shadow-DOM UI,
  own direct `fetch()` to `flow.recursive.eco/api/ai/chat`, in-memory-only conversation —
  no persistence, no personality picker, no tabs, gold/cream theme instead of the platform
  purple). `viewers/grammar-course.html` now includes the shared `assistant.js` instead
  (dropped the `<script src="course-assistant.js?v=2">` include, added `../assistant.js`
  next to its `site-footer.js` include). Confirmed zero remaining references to
  `course-assistant.js` anywhere in the repo and deleted the file.
- **Not touched (functional, lower priority):** `viewers/cards.html`, `viewers/tree-viewer.html`,
  and `pages/course-viewer.html` already reach the real assistant via their own inline
  `iframe.src = getFlowBaseUrl() + '/assistant?grammar_id=...&context=...'` construction —
  these pass real per-page context (`study`/`tree`/`cards`) the generic script doesn't
  replicate. Left as a follow-up candidate, not consolidated this round.

## Jul 11 2026

- **Meta-deck source-card resolution ported to the tarot site's own viewers** (new
  `viewers/reference-resolve.js`, edits to `viewers/cards.html`,
  `viewers/caster-studio.html`, `viewers/tree-viewer.html`). Mirrors the private app's
  `ref_document_id`/`ref_item_id` resolution (built for the "All Decks, Many Lenses"
  meta-grammar): a card that carries `metadata.source_deck` + `metadata.source_item_id`
  now renders its OWN content (e.g. the "Origin" provenance blurb) PLUS an additive
  "From &lt;source deck&gt;" panel with the source card's own keywords/sections, resolved
  by fetching that deck's `tarot/<slug>/grammar.json` directly from the repo — no backend,
  no Supabase call, fully static. Applied to the card-detail modal (`cards.html`, the
  default viewer for the meta deck), the Spread Caster's drawn-card detail
  (`caster-studio.html`), and the tree node detail (`tree-viewer.html`). Verified all 768
  meta-deck card items resolve cleanly (0 dangling `source_deck`/`source_item_id`
  references) and exercised the resolver's fetch/cache/error paths against the real served
  repo data.

- **Docs consolidation: `GRAMMAR_FORMAT.md` re-synced from the canonical
  `recursive.eco-schemas` copy, and standardized as a mirror.** The canonical
  `recursive.eco-schemas/GRAMMAR_FORMAT.md` gained three previously-undocumented,
  already-shipped fields: `ref_item_id` (a reference item pointing at one specific
  item inside another grammar, not the whole document — the "All Decks, Many
  Lenses" tarot meta-grammar pattern), `performance.words` (per-word karaoke
  timing for audio-narration grammars), and `_category_roles`/`_section_roles`
  (custom astrology category/section-name mapping). This repo's copy is now
  byte-synced to that extended version and carries a standardized header note:
  *"Mirrored copy — canonical version lives in recursive.eco-schemas; if they
  differ, that one wins."* Also updated the `GRAMMAR_FORMAT.md` row in the docs
  map above and the `HOW-TO-WRITE-A-COURSE.md` guidance (identical across
  tarot/astrology/starter) to tell future course-writers to link to
  `GRAMMAR_FORMAT.md` for field shapes instead of restating them inline.

## Jul 8 2026

- **`course/how-tarot-works.mdx` restructured: new opening thesis + Tolkien functions
  reordered Recovery → Escape → Fantasy → Consolation.** Builder's direction: the course
  should open with an inspiring, objective summary of the whole argument before diving in,
  and Tolkien's gifts should be walked through in the order they actually happen in a
  reading — Recovery (see the structure again, from a different angle), then Escape (a
  lens to sit with the present through, not a distraction from it), then Fantasy (the
  imagination's move — new possibilities), with Consolation landing naturally after all
  three, unchanged. Added a new "The whole argument, in miniature" section right after the
  existing opening paragraph (two paragraphs: the thesis in miniature, then how the course
  plays it out — Tolkien's functions as the map, then psychology, then the honest science,
  ending at the beholder's light). Reordered/reframed the Recovery/Escape/Fantasy paragraphs
  in "Tolkien: what fiction is for" with an honest note that Tolkien's own essay names them
  in a different order (Fantasy, Recovery, Escape) — all existing verified quotes/citations
  (Murray et al. on Recovery, the prisoner/deserter framing for Escape, the eucatastrophe for
  Consolation) kept intact; only connective prose changed. Added one closing paragraph
  introducing "my favorite three-card spread" (position 1 Recovery, 2 Escape, 3 Fantasy)
  linking to the new spread grammar below. Mythopoeia, the science sections, and the closing
  were **not** touched, per instruction.
- **New spread grammar `tarot/tolkien-three/grammar.json`** — "Tolkien's Three — Recovery,
  Escape, Fantasy," a 3-position tarot spread built on the course's reordered Tolkien
  framing. Shape modeled on `casting-big-three` from the sibling `recursive-astrology` repo
  (items carry `position` + a `casting` block), adapted for tarot: `grammar_type: "sequence"`
  (both repos share the same `GRAMMAR_FORMAT.md` enum), `casting.draw: "random"` (unlike the
  astrology castings this borrows the shape from, nothing here derives from birth data — any
  tarot deck grammar, shuffled, drawn into the three positions), `allow_reversed: true`. Each
  position item has `sections.Position` (a one-line description) and `sections.Prompt` (the
  exact reflective question from the course: Recovery — "this structure, seen from a
  different angle: what do you actually see, freed from the label?"; Escape — "a lens to sit
  with the present through — not a distraction, a way to stay"; Fantasy — "the imagination's
  move: what new possibility wants to exist?"). Credits *On Fairy-stories* in
  `_grammar_commons.attribution`. Not registered in `tarot/_collection.json` (that registry
  is scoped to the deck genealogy branches only — standalone grammars like
  `how-to-contribute` follow the same pattern of living outside it) or `tarot/_eco_ids.json`
  (populated only after a real Supabase publish, which didn't happen this session).
- **Regenerated the course mirrors after the mdx edit**: ran
  `python3 scripts/course_to_grammar.py how-tarot-works how-tarot-works-course "How the Cards
  Can Work"` (11 lessons, up from 10 — the new opening section is now its own lesson item) and
  `python3 scripts/build_reading_course.py` (rebuilds the collapsed
  `course/reading-the-cards.mdx` from all 12 Book II chapters). Ran `python3
  scripts/check_all.py` — all 56 grammars pass (JSON valid, no dangling `composite_of`,
  people + meta grammars rebuild clean, meta reports `dangling=0`). That run also refreshed
  the `_built_at` timestamp on the auto-generated `tarot/all-decks-many-lenses/grammar.json`
  (routine rebuild artifact, no content change).

## Jul 7 2026 (4)

- **Golden Dawn (Book T) deck becomes an astro voice via item keys** (proving the builder's
  item-key federation design, `docs/DESIGN-oracle-trinity.md` "Refinement" section in the astro
  repo). Added `metadata.planet` / `metadata.sign` / `metadata.element` to all 22
  `major-arcana` items in `tarot/golden-dawn-book-t-tarot/grammar.json`, matching the exact
  canonical Book T astrological attribution already recorded in each card's (pre-existing)
  `metadata.attribution` field: Fool=Air, Magician=Mercury, High Priestess=Moon, Empress=Venus,
  Emperor=Aries, Hierophant=Taurus, Lovers=Gemini, Chariot=Cancer, Strength=Leo, Hermit=Virgo,
  Wheel of Fortune=Jupiter, Justice=Libra, Hanged Man=Water, Death=Scorpio,
  Temperance=Sagittarius, Devil=Capricorn, Tower=Mars, Star=Aquarius, Moon=Pisces, Sun=Sun,
  Judgement=Fire/Spirit, World=Saturn — verified against multiple independent published sources
  (davidcunliffe.com's Golden Dawn correspondence table, already cited in this deck's own
  research notes; corroborated by Mary K. Greer, Angelorum, Biddy Tarot). Values use the exact
  casing recursive.eco's `PLANETS`/`ZODIAC_SIGNS` constants expect (`apps/flow/src/lib/offer/
  unified-grammar-types.ts`), and the three elemental trumps (Fool/Air, Hanged Man/Water,
  Judgement/Fire) get `metadata.element` instead of a planet/sign. Also added a one-line
  "Astrological attribution (Book T)" entry to each card's `sections`. `item.category` was left
  untouched (`major-arcana` — these stay tarot cards, not re-typed as astrology items). Purely
  additive: no other field in the file changed (verified programmatically against the prior
  commit). **Caveat for the app side**: recursive.eco's live astro-voice matcher
  (`astrology.types.ts` `convertUnifiedToInterpretations`, and the `astrology-grammars.ts`
  picker) currently gates on `item.category` being one of `planet/sign/house/graha/rashi/
  nakshatra/aspect/transit` — metadata alone, on a `major-arcana`-categorized item, is not yet
  read by that matcher. The keys added here are the data-side half of the federation design;
  making the astro oracle actually pick them up needs an app-side change (have the matcher also
  honor `metadata.planet/sign/element` regardless of category) — not made here, since this task
  was data-only and instructed not to force a category change.

## Jul 7 2026 (3)

- **Grounded "tarot does not predict" in citable scientific literature**, builder's request
  ("research to base the claim... scientific papers etc."):
  - **New dossier** `research/why-tarot-works/does-tarot-predict.md` — direct controlled tests of
    tarot itself (Blackmore 1983, *JSPR*: subjects couldn't rank their own reading above chance in
    2 of 3 experiments, honestly flagging Markwick's 1988 reanalysis that found the first
    experiment held up; Ivtzan & French 2004 conference proceedings: real vs. random-card control
    readings indistinguishable, including to tarot believers); the Barnum/Forer + cold-reading
    mechanism (Forer 1949; Dickson & Kelly 1985; Hyman 1977); the broader precognition claim tested
    at scale and its collapse (Bem 2011 *Feeling the Future* → failed replication by Ritchie,
    Wiseman & French 2012 *PLoS ONE* and Galak et al. 2012, effect size d=0.04 across 3,289
    subjects); the contested ganzfeld meta-analysis (Milton & Wiseman 1999, with Storm & Ertel's
    2001 dispute noted rather than hidden); the unclaimed Randi Million Dollar Paranormal
    Challenge (retired 2015, zero passes); and, as an adjacent design, Carlson's 1985 *Nature*
    double-blind astrology test (also contested — Ertel 2009 reanalysis flagged). On the "ways it
    can help" side: Hobson et al. 2018 (ritual/anxiety review), Norton & Gino 2014 (ritual/grief,
    cited with an explicit caveat about Gino's separate retracted papers), Moore 1957 (Naskapi
    scapulimancy as randomizer, with its game-conservation hypothesis's later critique noted),
    Levitt 2021 (coin-toss major-life-decisions study), Evans-Pritchard 1937 (Azande poison
    oracle as decision-procedure), Pennebaker & Beall 1986 (expressive writing).
  - **One source found and deliberately excluded**: Brooks et al. 2016 "Don't Stop Believing:
    Rituals Improve Performance by Decreasing Anxiety" — **retracted November 2024** after the
    author team's own data audit found irreconcilable anomalies and they could not produce raw
    data for two studies. Not cited anywhere in the dossier or the course; the ritual/anxiety claim
    is grounded in the independent Hobson et al. 2018 review instead.
  - **Added 18 new entries to `research/bibliography.bib`** (new section, keys `blackmore1983`
    through `nortongino2014`) — every entry independently confirmed to exist (title/authors/venue/
    year + stable link or DOI) before being added, per the file's own header rule. Not written into
    the dossier as `[@key]` — that's the people/decks/cards convention; `why-tarot-works/` uses
    plain inline links, which this dossier follows. The bibkeys exist so the sources land in the
    one master bibliography and are picked up by the generated book's bibliography section.
  - **Wove citations into `course/how-tarot-works.mdx`** — light touch, no restructuring: "The thing
    the cards cannot do" now opens with the Blackmore + Ivtzan/French direct tests before the
    Barnum-Forer bullet list, the Barnum bullet gains the Forer/Dickson-Kelly/Hyman citations and
    names cold reading explicitly, and a new bullet covers the Bem replication collapse + the Randi
    prize. "Some of the ways a reading can help" gains one supporting citation per mechanism:
    re-narration → Pennebaker & Beall; productive randomness → Moore + Levitt; ritual → Hobson et
    al. The "Sources & honesty" footer now points to the new dossier and its excluded-sources note.
  - **Regenerated mirrors**: `scripts/course_to_grammar.py` for `how-tarot-works` and
    `reading-the-cards`, `scripts/build_reading_course.py` (recompiles the anthology from the live
    chapter files), and `scripts/build_meta_grammar.py`. `scripts/check_all.py` passes (55
    grammars, dangling=0).

## Jul 7 2026 (2)

- **Editorial rewrite of "How the Cards Can Work"** (`course/how-tarot-works.mdx`), builder's direction:
  - **Deleted** the "honest engine room of the series" tagline (frontmatter description) and the
    body line "This page is the engine room... runs on the four small machines described here" —
    the course no longer claims to be the sole authoritative account of how tarot works.
  - **Rewrote the opening.** Dropped the "two questions people ask of tarot" frame entirely. New
    frame: life (and the sun) is already mysterious and magical enough; tarot is no more magical
    than life, or art, or human imagination — and that's magic enough — looping straight into "the
    light of the tarot is in the eyes of the beholder" and into Tolkien.
  - **De-enumerated "the four ways it can work."** Renamed "The four reasons a reading can still
    genuinely help" → "Some of the ways a reading can help"; dropped the 1/2/3/4 numbering and the
    "four machines" language throughout (including in "The catch that decides the stance" and
    "Where this leaves us").
  - **Moved Tolkien to the front and expanded to all four functions of fantasy** — Fantasy
    (sub-creation), Recovery, Escape, and Consolation/eucatastrophe (previously only Recovery was
    covered, and only in the closing section). New section order: Tolkien's functions of fiction →
    Mythopoeia/C.S. Lewis → the honest disclaimer (no evidence for prediction) → the psychological
    mechanisms (projection, re-narration, productive randomness, ritual) → the gate-stance catch →
    the palantír warning → anthropological close (divination-traditions pointer) → the closing loop.
  - **New "Mythopoeia" section**: quotes the poem's disenchantment/re-enchantment opening verbatim
    (the "trees are 'trees'" passage — including the word *divination* inside Tolkien's own poem),
    links *[On Fairy-stories](https://coolcalvary.com/wp-content/uploads/2018/10/on-fairy-stories1.pdf)*
    and *[Mythopoeia](https://www.tolkien.ro/text/JRR%20Tolkien%20-%20Mythopoeia.pdf)*, and
    contextualizes the 1931 Addison's Walk conversation with C.S. Lewis and his conversion
    (linking *[The Most Reluctant Convert](https://cslewismovie.com/)*) — framed honestly as
    showing the idea's pedigree, not as a religious claim.
  - **Kept the closing image** ("the light of the tarot is in the eyes of the beholder") as the
    course's close, now explicitly calling back to the new opening so the chapter reads as one loop.
  - Regenerated `tarot/how-tarot-works-course/grammar.json` via `scripts/course_to_grammar.py`.
  - **Fixed a stale path bug in `scripts/build_reading_course.py`** (it pointed at `books/...`
    instead of `course/books/...` after an earlier repo-tidy move the script was never updated
    for) and reran it — this also caught up `course/reading-the-cards.mdx` (the compiled
    practitioner course) with edits made to `intention-setting.mdx` and `kant-and-the-tarot.mdx` in
    earlier sessions that had never been mirrored in, plus this round's how-tarot-works edits.
    Regenerated `tarot/reading-the-cards-course/grammar.json` to match.

## Jul 7 2026

- **Mobile: genealogy graph blank + deck-detail paging.** Two builder-reported phone bugs:
  - **Root cause of the blank genealogy graph (`genealogy.html`)**: the docked `#panel` had a
    fixed `width:330px` with no responsive stacking, so on a 390px phone the `#cy` graph pane was
    squeezed to a ~60px sliver — effectively invisible ("blank white"), independent of whether
    Cytoscape itself loaded. Fixed with a `@media (max-width:720px)` rule that stacks the panel
    *below* the graph and gives `#cy` an explicit `60vh`/`min-height:340px`, plus `cy.resize()` +
    `cy.fit()` on load, `resize`, and `orientationchange` (the classic zero-height-container
    Cytoscape bug, guarded against even though it wasn't the actual trigger here).
  - **Vendored `cytoscape.min.js`** into `public/vendor/` (fetched via `npm pack cytoscape`, MIT,
    v3.34.0) so the graph loads even when the jsdelivr CDN is unreachable — `<script>` tries the
    local copy first, falls back to the CDN via a synchronous `document.write` if it 404s. Added a
    visible in-page error message (`#cy-error`) when neither source loads, so the pane never goes
    silently blank again; the panel/legend degrade to a plain clickable deck list in that case.
  - **Deck-to-deck paging** ("I want to be able to click through the deck") added to three places,
    copying the exact sticky bottom-footer pattern from `viewers/cards.html` (`.modal-nav-footer` /
    `.modal-nav-btn` / `.modal-counter`, ← / "N of M" / →, disabled at the ends): the genealogy
    graph's node-detail panel, the timeline viewer's deck-detail panel (`viewers/timeline.html`),
    and the tree-of-tarot node-detail popup (`viewers/genealogy-tree.html`). Arrow keys page too.
  - **Visible top-right X close**, dark chip + white glyph (matching `cards.html`'s `.modal-close`),
    added/upgraded on `viewers/timeline.html` and `viewers/genealogy-tree.html`'s detail popups —
    the old plain floated `×` was hard to see over light panels.
  - **Bonus mobile fix, same two files**: `.wrap{height:calc(100vh - 52px)}` assumed a 52px
    `<site-header>`, but the real custom element renders ~122px tall — the mismatch made `.wrap`
    (and the sticky footer inside it) overflow past the bottom of the viewport. Replaced the
    hardcoded guess with a `fitWrap()` that measures the real header height and reapplies it on
    resize/orientationchange.
- **Editorial pass on the voice courses + a mobile course-viewer rendering fix:**
  - **"The Light of Tarot" folded into "How the Cards Can Work"** (`course/how-tarot-works.mdx`) —
    added a closing section, "Sub-creation — why the pictures are enough" (Tolkien's sub-creation
    and Recovery, the Murray/Holmes/Griffin idealization study), ending on "the light of the tarot
    is in the eyes of the beholder." The standalone `course/the-light-of-tarot.mdx` is now a stub
    that points to the merged section (kept only so old links resolve); removed from the site nav
    (`site-header.js`), replaced there with "How the Cards Can Work."
  - **Retitled the two voice courses to open questions** — "Kant Reads the Tarot" → **"How Could
    Kant Read the Tarot?"** and "Marsha Linehan Reads the Tarot" → **"How Could Marsha Linehan
    Read the Tarot?"** (frontmatter, H1, and every cross-reference across `course/*.mdx` and
    `course/books/how-to-read-the-cards/book.json`). File ids/slugs unchanged, so URLs still work.
  - **Kant course** (`course/kant-and-the-tarot.mdx`): pulled the Kant/tarot-divination exact-
    contemporaneity argument (Etteilla 1785–91 vs. the *Groundwork* 1785) to the very front — the
    frontmatter `description` and the opening paragraph now state it plainly as the license for
    the whole imagined encounter, before the Königsberg vignette. Trimmed the repeated "make
    meaning yourself, hold it lightly, hand it on" refrain (appeared near-verbatim twice in the
    closing sections) to a single instance, and closed the course on the same "light of the tarot
    is in the eyes of the beholder" image as the merged how-tarot-works chapter.
  - Regenerated the `_generated` `tarot/*-course/grammar.json` mirrors (`scripts/course_to_grammar.py`)
    for every touched course so they stay in sync with their source `.mdx`.
  - **Fixed: mobile course-viewer Contents drawer let cropped page content show through.**
    `pages/course-viewer.html`'s mobile TOC drawer only dims the page 50% (`.mobile-toc-overlay`);
    the content column behind it doesn't resize when the drawer opens, so the sliver not covered
    by the 80%-wide drawer panel showed legible, mid-word fragments of the hero title and body
    text — read as broken/cropped rather than an intentional dimmed backdrop. Bumped the overlay
    to near-opaque (`rgba(17,24,39,0.98)`) and locked background scroll while the drawer is open.
    Verified pixel-level with Playwright at 390×844 (before/after RGB sampling through the overlay).
    Checked separately for the reported "text clipped at the right edge with the drawer closed" —
    already fixed by the existing `overflow-wrap: anywhere` rules; not reproducible.

## Jul 6 2026

- **Fixed header dropdowns cropping off the left edge on tablet widths** — `.dd-menu` was
  right-anchored (`right:0`) with only a `max-width:760px` media-query rescue, so a left-side
  trigger (Home, Views) rendered its panel partly off-screen at ~760–950px viewports (iPad
  portrait, split-screen laptops) — the fixed breakpoint simply didn't cover that range.
  Replaced the breakpoint hack with a `positionMenu()` JS calc in `site-header.js` that measures
  the real trigger + panel on every open (hover, focus, and touch-tap) and clamps left/top so
  the panel stays fully on-screen at any width, plus an internal-scroll cap for tall panels and
  a resize/orientation listener. Verified overflow-free from 320px to 1440px.

- **The book ("The Recursive Tarot") — accuracy & rendering pass (Opus session):**
  - **Courses render from the local `course/` directory** — `pages/course-viewer.html` loads the
    in-app `course/*.mdx` as the single source of truth, so the book and its prose live in this repo.
  - **Canonical `minor_key` for the Minor Arcana** — `scripts/add_minor_keys.py` writes a canonical
    key (e.g. `four-of-coins`, `knight-of-cups`) onto every minor item, parity with the majors'
    `trump_key`; maps all suit/court name variants, idempotent, fails loud on intra-deck collisions.
    Applied across 26 decks (548 items → 63 keys = the standard 56 + Cary-Yale's 7 extra female
    courts, kept distinct). The course pip/suit detail now groups by it (court duplication 77 → 56).
  - **"The Numbers"** — `scripts/analyze_numbers.py` reproducibly answers "does a number mean the
    same across suits?" from the grammars (Ace→Kether … Ten→Malkuth, one Sephirah per number, zero
    inconsistencies); `research/synthesis/numbers.json` synthesis + a `data-embed="numbers"` section.
  - **Trump/pip detail rebuilt** — per-deck Scene with image thumbnails + a synthesis overview;
    pips as blocks with a rank-number badge + representative image.
  - **Plates → the Death card across the centuries** (Visconti-Sforza 1451 → Marseille 1760 → RWS
    1909); corrected a wrong caption (Cary-Yale was a standing harvester, not a "mounted archer").
  - **Card strips → responsive grid** (all cards visible at once; 2-col in print) with Explorer-style
    hover-zoom; **left sidebar scrolls independently**; **de-duplicated the Four-Suits intro**.
  - **Home page** features the book (start-here card + history-section link), corrects "26 → 25
    decks", and wires the course links to explicit `?course=` params.
  - **Citations** — Jessica Dore's Tower-as-radical-acceptance reading linked to *Tarot for Change*;
    credential corrected "licensed therapist" → "licensed social worker".
  - Remaining agreed work captured in `plan/BOOK-VIEWER-NEXT.md` (tree/timeline light mode +
    hover-both + no-scroll, plates redesign, section re-ordering, per-deck people, playable game).

## Jun 13 2026

- **Accuracy & research drive (Opus session)** — a long pass to make every deck as historically
  precise as possible and reference every claim:
  - **Research catalogue** (`research/SCHEMA.md` + `bibliography.bib`, ~290 sources): a
    **deck dossier + card-by-card dossier for all ~25 decks** (`research/decks/`, `research/cards/`),
    every load-bearing claim cited `[@key]`, confidence-flagged. Dossiers are the source of truth.
  - **People & Institutions of Tarot** — new grammar `tarot/people-of-tarot/grammar.json`,
    **generated** from **23 people dossiers** (`research/people/`) by `scripts/build_people_grammar.py`
    (5 groups: makers/patrons/occultists/scholars/institutions). Pamela Colman Smith linked to RWS
    pip cards; Mantegna & Gringonneur as debunked attributions. Registered in `_collection.json`.
  - **471 cards enriched** with sourced "Research note" sections (`scripts/enrich_cards_from_research.py`,
    ADD-only/idempotent) — the per-card "what changed vs. its parent" deltas + citations.
  - **Corrections + 5 editorial calls applied** (`plan/CORRECTIONS-to-apply.md`): Etteilla card
    identities (13→Lovers, 21→Chariot, 78→Fool) and **removal of anachronistic RWS pip-symbol
    metadata** from the 3 Etteilla decks; Wirth Hebrew letters; Visconti Judgement→Bembo; Gébelin
    Mellet re-attribution; Viéville+Belgian re-tagged Rouen-Brussels/Belgian (not Marseille);
    Charles VI→Florentine attribution; Paris-Anonymous→Tarot de Paris; Minchiate Papi identities;
    Cary-Yale distinct court archetypes; Noblet→"near-complete".
  - **Mamluk image honesty** — flagged that we hold 7 of ~48 surviving Topkapı cards (shown as
    representatives); full set TODO needs image access.
  - **deck-picker** now **orders decks by year** with the year shown in parentheses
    (`scripts/refresh_collection.py` curates `year`/`year_label`; `viewers/deck-picker.js`).
  - `scripts/check_all.py` gates every change (JSON valid · no dangling refs · meta/people rebuild).
- **P5 step 5: dynamic lane/hub grouping** — Timeline "Lane:" dropdown + genealogy-tree "Hub color:" dropdown; both use `DimensionEngine.discoverFields()` over deck metadata so any discovered field (century, branch, tradition…) drives lane/color; `<view-switcher>` removed from grammar-level pages
- **P5 step 4: dimension chip tray in cards** — multi-deck mode shows draggable DimensionEngine chips above sidebar; drag or click to group cards by any field; `#groupby=field` hash serialized so view-switcher carries the active grouping into explorer (`#{rows:[field]}`)
- **P5 step 3: deck-picker.js + cards multiselect** — shared `DeckPicker.open()` popover; cards.html gets "✦ Decks ▾" button + `?decks=a,b` multi-deck mode; sidebar groups by deck, filter pills become deck pills; `view-switcher.js v=8` carries `decks` param
- **P5 step 2: dimension-engine.js extracted** — pure DOM-free module (`flatten/discoverFields/inferHierarchy/groupBy/passes/vals/smartCmp`); explorer binds thin wrappers, verified identical output
- **P5 step 1: explorer quick wins** — +N badge expands cell in place; multiselect hint; AI balloon logged-out message; Opus session Jun 12
- **Logo: recursive-logo.svg added** — purple Archimedean spiral (copied from flow app) with white circular backdrop in site-header for dark header contrast; `site-header.js?v=10`
- **AI balloon: logged-out prompt** — cards.html + tree-viewer show "Sign in ↗" message instead of blank iframe when user is not authenticated
- **TGC: sampler v6 shipped** — v6 deck E25631D6 (33 cards, Dodal 1701 back) proofed; stale draft decks v2/v3/v4 removed; diagnostic scripts added to `scripts/`

## Jun 12 2026

- **S3: 6 hidden ancestor decks surfaced** — mamluk-deck, ganjifa, sola-busca-tarot, noblet-tarot, cary-sheet, rosenwald-sheet added to `_collection.json`; new "ancestors" branch; collection 20 → 26 decks
- **S4: Explorer wired into homepage** — "⊞ Explorer" card added to the "More ways in" grid on index.html (header + view-switcher already had it)
- **S5: Shop expanded** — vieville-tarot and paris-anonymous-tarot (both 78/78 print-ready, 94%) added to print-products.json as coming-soon entries
- **S6: favicon + og tags** — gold spiral SVG favicon + og:title/description/url on index.html
- **Plan: Fruits of the Tree** — integration ladder doc (L0–L4 tree↔fruit identity/AI/data/commerce) pushed by Fable session
- **POD: print masters re-baked** — vieville 78/78, paris 78/78, este 16/16, mantegna 50/50 print-ready (Gallica/Yale high-res)
- **Explorer: branch colour fix** — Belgian pill colour restored (order→branch→violet fallback)
- **Explorer: emergence pills surface first** — pills label the cell; cards shown behind +N count

## Jun 11 2026

- **Explorer v2** — trace ⬆⬇ relationships, branch-coloured level-gradient pills, deck multiselect
- **Explorer v1** — drag-drop pivot over the full card collection (Emergence Explorer); design doc + delegation plan
- **Header: views vs tools** — nav reorganised into ◫ views group (Cards, Explorer, Tree of Life, Timeline, Tree, Genealogy) + tools group (Caster, Course, Shop, GitHub)
- **Genealogy re-architecture plan** — keyword-in / emergence-out engine; derives_from edge map; Supabase/webhook runtime design (HANDOFF-rearchitect-genealogy.md)
- **Sampler v5** — density content-crop (TIGHT_TRIM) for wide-margin cream-stock decks; always re-process from source
- **DRY: BLEND_FRAME** moved into tgc_card.py — deck-product bakes match the sampler automatically
- **Sampler: frame-blend mode** — corner-sampled bleed for 7 cream-stock decks; eliminates white/black contour seam

## Jun 10 2026

- **Shop: Full Sampler v5 pushed to TGC** (deck ED62C786) — ready to proof
- **R2: 7 card backs rehosted** — stable URLs, no more Commons 429 on backs
- **Sampler: 19 decks covered** + high-res re-pull for Gallica/Yale decks
- **Webhook: Supabase←GitHub live** — grammar changes reindex Supabase automatically
- **Docs: EMERGENCES.md** — cataloguing model (keywords in, emergences out)

## Earlier (Jun 2026)

- Anonymous Parisian Tarot de Marseille (BnF, 17th–18th c.) — 78 cards
- d'Este Tarocchi (Ferrara, c.1450) — 16 cards via Yale Beinecke
- Belgian/Vandenborre Tarot Flamand (Brussels, c.1780) — 22 majors
- Jacques Viéville Tarot (Paris, c.1650) — 78 cards from BnF/Gallica
- Ma Diao Chinese money-suited cards — 12 Skokloster survivors
- Shop page + TGC API upload flow proven
- Course-viewer ported from recursive.eco
- Print-viewer (Grid / Booklet / Memory / Storyboard / Story layouts)
- Caster: Import cast (load exported .json, re-render spread)
- Timeline: proportional time axis + branch lanes
