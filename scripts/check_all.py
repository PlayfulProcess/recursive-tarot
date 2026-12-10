# -*- coding: utf-8 -*-
"""Repo-wide integrity check. Run after every integration before committing.

  python3 scripts/check_all.py

Checks:
  1. every tarot/*/grammar.json is valid JSON with name + nodes[];
  2. parts references resolve within each grammar (no dangling);
  3. no mojibake — no UTF-8 text that was decoded as Latin-1/CP1252 anywhere;
  4. people dossiers (research/people/*.md) have the frontmatter the generator needs;
  5. rebuilds people + meta grammars and asserts the meta reports dangling=0,
     then rebuilds search-index.json (the header's quick-jump search) from them;
  6. semantic check on the built meta grammar's derived pivot axes (role /
     trump_number / rank / deck-attribution) — see check_derived_axes.py.
Exits non-zero on any failure.
"""
import json, os, re, glob, subprocess, sys
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TAROT = os.path.join(ROOT, "tarot")
PEOPLE = os.path.join(ROOT, "research", "people")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
VALID_ROLE_GROUPS = {"makers", "patrons", "occultists", "scholars", "institutions"}

errors, warnings = [], []

# The signatures of UTF-8 bytes decoded as Latin-1 / CP1252 and re-encoded:
# a lead byte (Â, Ã, â) followed by a continuation byte that surfaced as a
# punctuation or accented character. Plus U+FFFD, the replacement character a
# lossy decode leaves behind. Real French/Italian text in these decks never
# produces these pairs — "Moyen Âge", "Bohémiens", "Gébelin" are Â/é followed
# by an ASCII letter, which none of these patterns match.
MOJIBAKE_RE = re.compile(
    "[ÂÃâ]"                     # the lead byte 0xC2 / 0xC3 / 0xE2
    "["
    "-¿"                            # Latin-1 view of a continuation byte
    "€‚ƒ„…†‡ˆ‰Š‹Œ"
    "Ž‘’“”•–—˜™š›"
    "œžŸ"                       # CP1252 view of the same range
    "]"
    "|�"                                   # U+FFFD, left by a lossy decode
)

# 1 + 2 + 3 — grammars
for path in sorted(glob.glob(os.path.join(TAROT, "*", "grammar.json"))):
    slug = os.path.basename(os.path.dirname(path))
    raw = open(path, encoding="utf-8").read()
    for m in MOJIBAKE_RE.finditer(raw):
        errors.append(f"{slug}: mojibake {m.group(0)!r} "
                      f"(U+{ord(m.group(0)[0]):04X}...) near "
                      f"{raw[max(0, m.start() - 40):m.end() + 40]!r}")
    try:
        g = json.loads(raw)
    except Exception as e:
        errors.append(f"{slug}: invalid JSON — {e}")
        continue
    if not g.get("name"):
        errors.append(f"{slug}: missing name")
    items = g.get("nodes")
    if not isinstance(items, list) or not items:
        errors.append(f"{slug}: nodes[] missing/empty")
        continue
    ids = {it.get("id") for it in items}
    for it in items:
        for c in it.get("parts", []) or []:
            if c not in ids:
                errors.append(f"{slug}: dangling parts '{c}' in node '{it.get('id')}'")

# 2b — the genealogy tree (tree-of-tarot): every deck node sits in exactly one branch,
# that branch is the one its metadata.branch names, it has a numeric metadata.year,
# and its derives_from ids exist. The ring and the timeline drop anything that fails
# these (Oct 7 2026: three nodes outside every branch lost 8 lines of descent).
TREE = os.path.join(TAROT, "tree-of-tarot", "grammar.json")
if os.path.exists(TREE):
    t_items = json.load(open(TREE, encoding="utf-8")).get("nodes", [])
    t_ids = {it["id"] for it in t_items}
    t_by_id = {it["id"]: it for it in t_items}

    def node_depth(node, seen=()):
        """Depth from parts: a node with no parts is 1, otherwise 1 + its deepest part."""
        parts = node.get("parts") or []
        if not parts or node["id"] in seen:
            return 1
        return max([1] + [1 + node_depth(t_by_id[c], seen + (node["id"],)) for c in parts if c in t_by_id])

    holder = {}
    for it in t_items:
        if node_depth(it) == 2:        # a branch: its parts are the deck nodes
            for c in it.get("parts", []) or []:
                holder.setdefault(c, []).append(it["id"])
    for it in t_items:
        if not it["id"].startswith("deck-"):
            continue
        md = it.get("metadata") or {}
        hs = holder.get(it["id"], [])
        if len(hs) != 1:
            errors.append(f"tree-of-tarot: '{it['id']}' is in {len(hs)} branches (expected 1)")
        elif md.get("branch") and md["branch"] != hs[0]:
            errors.append(f"tree-of-tarot: '{it['id']}' says branch '{md['branch']}' but sits in '{hs[0]}'")
        if not isinstance(md.get("year"), int):
            errors.append(f"tree-of-tarot: '{it['id']}' has no numeric metadata.year")
        for d in md.get("derives_from", []) or []:
            if d not in t_ids:
                errors.append(f"tree-of-tarot: '{it['id']}' derives_from unknown '{d}'")

# 3 — people dossiers
for path in sorted(glob.glob(os.path.join(PEOPLE, "*.md"))):
    name = os.path.basename(path)
    m = FM_RE.match(open(path, encoding="utf-8").read())
    if not m:
        errors.append(f"people/{name}: no YAML frontmatter")
        continue
    fm = yaml.safe_load(m.group(1)) or {}
    for req in ("id", "type", "title", "role_group"):
        if not fm.get(req):
            errors.append(f"people/{name}: missing frontmatter '{req}'")
    if fm.get("role_group") and fm["role_group"] not in VALID_ROLE_GROUPS:
        errors.append(f"people/{name}: bad role_group '{fm['role_group']}'")

# 4 — rebuild generated grammars
for script in ("build_people_grammar.py", "build_meta_grammar.py", "build_search_index.py"):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", script)],
                       capture_output=True, text=True, cwd=ROOT)
    out = (r.stdout + r.stderr).strip()
    print(f"[{script}] {out.splitlines()[0] if out else '(no output)'}")
    if r.returncode != 0:
        errors.append(f"{script} failed:\n{out}")
    if script == "build_meta_grammar.py" and "dangling=0" not in out:
        warnings.append(f"meta build did not report dangling=0: {out[:200]}")

# 5 — semantic check on the freshly-rebuilt meta grammar's derived axes (structural
# checks above can't catch role/trump_number/rank/deck semantics quietly rotting —
# see check_derived_axes.py's own docstring for the Aug 7 2026 incident this pins).
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "check_derived_axes.py")],
                   capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
print(f"[check_derived_axes.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"check_derived_axes.py failed:\n{out}")

# 6 — the glossary link layer is up to date (links are content, written by the script,
# never by hand) and every glossary entry has an Entry + Sources — see link_glossary.py.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "link_glossary.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
print(f"[link_glossary.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"link_glossary.py --check failed:\n{out}")

# 6b — tarot/book-t/wheel.svg (Book T's cards in the sky) is drawn from the deck's metadata; it must
# match what build_book_t_wheel.py draws now.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_wheel.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_wheel.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_book_t_wheel.py --check failed:\n{out}")

# 7 —pages/book-t.html is generated from the 1912 source, the deck and the glossary; it must
# match what build_book_t_page.py makes of them now (a glossary or deck edit can change it).
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_page.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_page.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_book_t_page.py --check failed:\n{out}")

# 8 — tarot/book-t/grammar.json (Book T's own deck) is generated from the same 1912 source.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_deck.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_deck.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_book_t_deck.py --check failed:\n{out}")

# 8b — the other Golden Dawn texts on Book T's cards (Waite 1911, Case 1920), from their sources here.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "import_gd_texts_to_book_t.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT, encoding="utf-8")
out = (r.stdout + r.stderr).strip()
print(f"[import_gd_texts_to_book_t.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"import_gd_texts_to_book_t.py --check failed:\n{out}")

# 8c — Book T's iconography (the third picture set): tarot/book-t/iconography/*.svg and each card's
# "Book T deck, iconography" illustration, composed from tarot/book-t/glyphs/ and the cards' metadata.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_iconography.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT, encoding="utf-8")
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_iconography.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_book_t_iconography.py --check failed:\n{out}")

# 8d — Book T's full imagery (the fourth picture set): tarot/book-t/full-imagery/*.svg and each card's
# "Book T deck, full imagery" illustration, composed from tarot/book-t/parts/ + glyphs/ by the specs in
# tarot/book-t/full-imagery/compositions.json.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_full_imagery.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT, encoding="utf-8")
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_full_imagery.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_book_t_full_imagery.py --check failed:\n{out}")

# 8e — Book T's linocut (the fifth picture set): tarot/book-t/linocut/*.svg, the full imagery's compositions
# printed from tarot/book-t/parts-linocut/ (and the full imagery's parts, pulled into the print's inks).
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_linocut.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT, encoding="utf-8")
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_linocut.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append("build_book_t_linocut.py --check failed:\n" + out)

# 8f — Book T's painting framed by its symbols (the sixth picture set): tarot/book-t/painted-symbols/*.svg,
# each painting (embedded) with the iconography's glyphs in a gold frame. Offline: reuses the embedded painting.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_book_t_painted_symbols.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT, encoding="utf-8")
out = (r.stdout + r.stderr).strip()
print(f"[build_book_t_painted_symbols.py] {out.splitlines()[0] if out else '(no output)'}")
if r.returncode != 0:
    errors.append("build_book_t_painted_symbols.py --check failed:\n" + out)

# 9 — card/*.html, tarot-card-meanings.html and sitemap.xml are generated from the Rider-Waite-Smith and
# Golden Dawn decks (the search-engine pages, Oct 14 2026); a deck edit needs a re-run of the build.
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "add_every_deck_links.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT)
print(f"[add_every_deck_links.py] {(r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else '(no output)'}")
if r.returncode != 0:
    errors.append("add_every_deck_links.py --check failed:\n" + (r.stdout + r.stderr).strip() + "\nFix: python scripts/add_every_deck_links.py")

r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_card_pages.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT)
out = (r.stdout + r.stderr).strip()
print(f"[build_card_pages.py] {out.splitlines()[-1] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_card_pages.py --check failed:\n{out}")

# 10 — tarot/sources/grammar.json, docs/rights/IMAGE-FLAGS.md and each deck's "Where the pictures come
# from" line are generated from research/sources/image-sources.json (Oct 20 2026).
r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_sources_grammar.py"), "--check"],
                   capture_output=True, text=True, cwd=ROOT, encoding="utf-8")
out = (r.stdout + r.stderr).strip()
print(f"[build_sources_grammar.py] {out.splitlines()[-1] if out else '(no output)'}")
if r.returncode != 0:
    errors.append(f"build_sources_grammar.py --check failed:\n{out}")

for w in warnings:
    print("WARN:", w)
if errors:
    print(f"\nFAIL: {len(errors)} ERROR(S):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"\nOK: all checks passed ({len(glob.glob(os.path.join(TAROT, '*', 'grammar.json')))} grammars)")
