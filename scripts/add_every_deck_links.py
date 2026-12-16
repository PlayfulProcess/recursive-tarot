#!/usr/bin/env python3
"""Gives every card that has a cross-deck key an "Every deck" section: one link to the page that
shows the same card in every deck, side by side, each in its own words.

    python scripts/add_every_deck_links.py          # write the sections
    python scripts/add_every_deck_links.py --check  # fail if any is missing or stale (writes nothing)

Why (Dec 9 2026, her word "Yes, add it"): a reader who draws the Empress in one deck in
recursive.eco Play had no way to see the Empress in the others; the side-by-side page
(viewers/prototypes/lenses.html?card=<key>) was reachable only from this site's search box.
The key is the card's own metadata.trump_key or metadata.minor_key, the same keys that page reads.
Community decks are left alone: their sections are their makers'. lenses.html drops this section
so it never shows as a lens.
"""
import glob, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SECTION = 'Every deck'
PAGE = 'https://tarot.recursive.eco/viewers/prototypes/lenses.html?card='
SKIP = {'anecdotes-tarot', 'clown-town-tarot', 'arlecchinos-augmented-arcana', 'tarocchino-arlecchino',
        'petit-lenormand'}


def text(key):
    # Dec 16 2026 (her word: "try to be more synthetic and hide things under same info icon"):
    # one link; the explanation folds behind recursive.eco's info icon ("> [!info]").
    return ('[This card in every deck →](%s%s)\n\n'
            '> [!info]\n'
            '> Each deck speaks in its own words there; where the words are ours, the card says so.'
            % (PAGE, key))


def main():
    check = '--check' in sys.argv
    stale = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'tarot', '*', 'grammar.json'))):
        slug = os.path.basename(os.path.dirname(path))
        if slug in SKIP or slug.endswith('-course') or slug == 'all-decks-many-lenses':
            continue
        raw = open(path, encoding='utf-8').read()
        g = json.loads(raw)
        changed = 0
        for n in g.get('nodes') or []:
            md = n.get('metadata') or {}
            key = md.get('trump_key') or md.get('minor_key')
            if not key:
                continue
            secs = n.setdefault('sections', {})
            if secs.get(SECTION) != text(key):
                secs[SECTION] = text(key)
                changed += 1
        if changed:
            stale.append((slug, changed))
            if not check:
                indent = 4 if raw.startswith('{\n    "') else 2
                out = json.dumps(g, ensure_ascii=False, indent=indent) + ('\n' if raw.endswith('\n') else '')
                open(path, 'w', encoding='utf-8', newline='\n').write(out)
    if check and stale:
        print('STALE: ' + ', '.join('%s (%d)' % s for s in stale))
        sys.exit(1)
    print(('wrote ' if stale else 'up to date: ') + (', '.join('%s %d' % s for s in stale) or 'every-deck links'))


if __name__ == '__main__':
    main()
