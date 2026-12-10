#!/usr/bin/env python3
"""Build the strongs_name_meaning table (CR-009 pass 6,
phase 2 -- the name display rule; Kit, 2026-12-10: "For
the names, after the transliteration include a
parenthetical of the literal translation").

For proper-name entries, the app appends the name's
literal meaning in parentheses after the displayed gloss
-- Dorcas (a gazelle) -- in the bridge-gloss consumers
(lemma card + verse-API SBL path). This builder populates
the lookup table the app consults:

    strongs_name_meaning(strongs TEXT PRIMARY KEY,
                         meaning TEXT, source TEXT)

NAME IDENTIFICATION. The corpus morphology carries no
proper-noun distinction (MorphGNT's CCAT-style codes in
gnts_words.morph tag David and God with the same noun
codes), so names are identified from the lexicon in play:
a Strong's is a NAME entry iff its TBESG row's morph code
marks it proper -- 'G:N-PRI' (proper indeclinable), or a
code ending in -P (person), -L (place), or -T (title /
epithet). Gentilics (-LG, e.g. "Ethiopian") and letter
names (G:N-LI, e.g. Alpha) are NOT proper names and are
excluded. 583 of TBESG's entries are name entries under
this rule; 491 of the bridge's 5,333 assigned lemmas carry
a name Strong's.

MEANING EXTRACTION (conservative; a meaning is used only
where a lexicon field states one in so many words -- never
inferred, never guessed):

  TBESG's Meaning field (Abbott-Smith text), patterns in
  order, first accepted wins:
    E  entries explicitly marked "(Proper name)" with a
       quoted translation: Akeldama, "field of blood".
    A  a bold or italic gloss inside the etymology
       parenthesis, following a source marker (Heb. /
       Aram. / Syr. / a source word): "son of Joshua",
       "house of bread", "a stone" (after "i.e.").
    C  a parenthesis of the form "(... i.e. <phrase>)":
       "best-ruling", "charming", "the adversary".
    D  "<Gloss>, i.e. <phrase>:" in the entry body
       (<= 3 words, with a lowercase word): Apollyon,
       "the Destroyer".
    B  a parenthesis "(<Greek word>, <English gloss>)":
       Dorcas, "a gazelle".
  Dodson's gloss_long, only where it says the word
  "meaning ..." in so many words (quoted or plain):
  Decapolis, "a group or district of ten cities".
  (Dodson's name entries are otherwise biographical
  descriptions -- "Aaron, son of Amram and Jochebed" --
  which state facts about the bearer, not the name's
  meaning, and are not mined.)

Every candidate passes a quality gate: 1-6 words (8 for
the Dodson "meaning" pattern), plain English letters, no
lexicographical sigla (VGT, App., Exp., ...), no all-caps
tokens, a single word only if lowercase, and no hedging
anywhere in its parenthesis (perh., uncertain, prefix
glosses, ...). The gate is what keeps the yield honest:
most name entries state only the Hebrew/Aramaic form and
get NO parenthetical. Of Kit's three examples, the
sources support one: Dorcas (a gazelle). David's entry
gives the Hebrew form with no gloss, and Bethesda's says
"deriv. uncertain" -- both display without a parenthetical
rather than with an invented one.

Yield: 33 of the 583 name Strong's (TBESG: 21 pattern A,
7 C, 2 B, 1 D, 1 E; Dodson: 1). One of the 33
(Euroclydon's component gloss "broad", G2148) belongs to
a lemma Route E left unassigned, so it never displays.
Per-name source is recorded in the table's source column
('TBESG' / 'Dodson').

Both lexicon files are SHA-256 verified before use
(checksums from the 2026-12-09 sourcing pass,
lexicon-gap/SHA256SUMS.txt). TBESG is CC BY 4.0 (STEP
Bible, Tyndale House) -- cited in WORKS_CITED.md; its
data file is not redistributed with this repo. Dodson is
public domain / CC0 and its CSV ships in this repo.

Usage:
    python3 build_strongs_name_meaning.py [db_path]
        [tbesg_path] [dodson_path]

Rebuilds strongs_name_meaning in the given SQLite DB
(default bible_v2.db next to this script) and reports the
bridge-level coverage against that DB's bridge table.
"""
import csv
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter

TBESG_SHA256 = ('734a5b64a1152f67604bf09d32f15c0ba537151961752fcf'
                '168087b41b4d93ea')
DODSON_SHA256 = ('46951bf82c40ed35caa8557db190a828b744e305e9619'
                 'd9451ea5690a90d7101')
DEFAULT_TBESG = os.path.expanduser(
    '~/workspace/plat-verify/lexicon-gap/tbesg/TBESG.txt')
DEFAULT_DODSON = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'dodson.csv')

SIGLA = {'vgt', 'intr', 'exp', 'app', 'apps', 'notes', 'ant', 'gal',
         'icc', 'lae', 'words', 'al', 'gr', 'heb', 'aram', 'lat',
         'cf', 'ib', 'lxx', 'rec', 'wh', 'db', 'as', 'flj', 'nt',
         'ot', 'ed', 'eds', 'see', 'syr'}
DENY = ('deriv', 'uncert', 'form of', 'name of', 'surname')
HEDGE = ('perh', 'uncert', 'however', 'prefix')


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def is_name_morph(morph):
    """TBESG proper-name morph codes: G:N-PRI, or -P / -L /
    -T suffixed. -LG (gentilic) and G:N-LI (letter names)
    do not end in -L and are excluded."""
    return morph == 'G:N-PRI' or morph.endswith(('-P', '-L', '-T'))


def _strip_tags(s):
    s = re.sub(r"<ref='[^']*'>.*?</ref>", ' ', s)
    return re.sub(r'<[^>]+>', '', s)


def _quality(cand, max_words=6):
    words = cand.split()
    if not (1 <= len(words) <= max_words):
        return False
    if not re.fullmatch(r"[A-Za-z][A-Za-z' -]*", cand):
        return False
    for w in words:
        if w.strip(".,;'").lower() in SIGLA:
            return False
        if len(w) >= 2 and w.isupper():
            return False
    if len(words) == 1 and cand != cand.lower():
        return False
    if not any(len(re.sub(r'[^A-Za-z]', '', w)) >= 3 for w in words):
        return False
    if any(d in cand.lower() for d in DENY):
        return False
    return True


def extract_tbesg(meaning_html, gloss):
    """Literal meaning from a TBESG Meaning field, or
    (None, None). Patterns E, A, C, D, B -- see module
    docstring."""
    if '(Proper name)' in meaning_html:
        q = re.search(r'"([^"]{3,40})"',
                      _strip_tags(meaning_html))
        if q and _quality(q.group(1).strip()):
            return q.group(1).strip(), 'TBESG'
    for m in re.finditer(r'\(([^()]{0,300})\)', meaning_html):
        inner = m.group(1)
        plain = _strip_tags(inner).lower()
        if any(h in plain for h in HEDGE):
            continue
        tag = re.search(r'<b>([^<]{1,80})</b>', inner) or \
            re.search(r'<i>([^<]{1,80})</i>', inner)
        if tag:
            cand = tag.group(1).strip().strip('.,;').strip()
            pre = _strip_tags(inner[:tag.start()])
            marker = re.search(r'Heb|Aram|Syr|Gr\.|i\.e|from',
                               pre) or \
                any(ord(c) > 127 for c in pre)
            if marker and _quality(cand):
                return cand, 'TBESG'
        cie = re.search(r'i\.e\.\s*([^,;()]{2,50})', inner)
        if cie:
            cand = cie.group(1).strip().strip('.,;').strip()
            if _quality(cand) and \
                    not cand.lower().startswith('between'):
                return cand, 'TBESG'
    text = re.sub(r'\s+', ' ',
                  _strip_tags(meaning_html)).strip()
    if gloss:
        md = re.search(re.escape(gloss) +
                       r',\s*i\.e\.\s*([^:]{2,40}):', text)
        if md:
            cand = md.group(1).strip().strip('.,;').strip()
            if _quality(cand, max_words=3) and \
                    any(w == w.lower() for w in cand.split()):
                return cand, 'TBESG'
    for m in re.finditer(r'\(([^()]{2,80})\)', text):
        inner = m.group(1)
        if ',' not in inner or \
                any(h in inner.lower() for h in HEDGE):
            continue
        src, gl = inner.split(',', 1)
        src, gl = src.strip(), gl.strip(' .,;')
        if any('\u0370' <= c <= '\u1fff' for c in src) and \
                re.fullmatch(r"[a-z][a-z' -]*", gl) and \
                _quality(gl):
            return gl, 'TBESG'
    return None, None


def extract_dodson(long_text):
    """Literal meaning from a Dodson gloss_long, only where
    the entry says "meaning ..." in so many words."""
    m = re.search(r'meaning "([^"]{2,40})"', long_text or '')
    if m and _quality(m.group(1).strip()):
        return m.group(1).strip(), 'Dodson'
    m = re.search(r'meaning ([a-z][a-z ]{3,60}?)(?=[,.;(]|$)',
                  long_text or '')
    if m and _quality(m.group(1).strip(), max_words=8):
        return m.group(1).strip(), 'Dodson'
    return None, None


def compute_rows(tbesg_path, dodson_path):
    """Returns (rows, census): rows are (strongs, meaning,
    source) for name Strong's with a sourced meaning;
    census counts the name entries and the yield."""
    got = _sha256_file(tbesg_path)
    if got != TBESG_SHA256:
        raise ValueError(f'TBESG checksum mismatch: {got}')
    got = _sha256_file(dodson_path)
    if got != DODSON_SHA256:
        raise ValueError(f'Dodson checksum mismatch: {got}')
    name_rows = {}
    with open(tbesg_path, encoding='utf-8-sig') as f:
        for line in f:
            if not line.startswith('G'):
                continue
            p = line.rstrip('\n').split('\t')
            if len(p) < 8 or not p[0][1:].isdigit():
                continue
            g = 'G' + str(int(p[0][1:]))
            if g not in name_rows and is_name_morph(p[5]):
                name_rows[g] = p
    dod_long = {}
    with open(dodson_path, encoding='utf-8') as f:
        for row in csv.reader(f, delimiter='\t'):
            if len(row) >= 5 and row[0].isdigit():
                dod_long['G' + str(int(row[0]))] = row[4]
    rows = []
    for g, p in name_rows.items():
        meaning, source = extract_tbesg(p[7], p[6])
        if not meaning:
            meaning, source = extract_dodson(dod_long.get(g, ''))
        if meaning:
            rows.append((g, meaning, source))
    rows.sort(key=lambda r: int(r[0][1:]))
    census = {'name_strongs': len(name_rows),
              'with_meaning': len(rows),
              'by_source': dict(Counter(r[2] for r in rows))}
    return rows, census


def main(db_path, tbesg_path, dodson_path):
    rows, census = compute_rows(tbesg_path, dodson_path)
    print(f"TBESG name entries: {census['name_strongs']}; "
          f"with a sourced literal meaning: "
          f"{census['with_meaning']} {census['by_source']}")
    for g, meaning, source in rows:
        print(f'  {g} -> ({meaning}) [{source}]')
    db = sqlite3.connect(db_path)
    cur = db.cursor()
    cur.execute('DROP TABLE IF EXISTS strongs_name_meaning')
    cur.execute('CREATE TABLE strongs_name_meaning ('
                'strongs TEXT PRIMARY KEY, '
                'meaning TEXT NOT NULL, '
                'source TEXT NOT NULL)')
    cur.executemany('INSERT INTO strongs_name_meaning VALUES '
                    '(?,?,?)', rows)
    db.commit()
    n = cur.execute('SELECT count(*) FROM '
                    'strongs_name_meaning').fetchone()[0]
    print(f'strongs_name_meaning: {n} rows in {db_path}')
    # Bridge-level coverage against this DB's bridge table.
    try:
        bridge = {r[0]: r[1] for r in cur.execute(
            'SELECT lemma, strongs FROM gnts_lemma_strongs '
            'WHERE strongs IS NOT NULL')}
    except sqlite3.OperationalError:
        bridge = {}
    if bridge:
        meanings = {r[0] for r in rows}
        name_lemmas = 0
        with_paren = 0
        name_strongs = set()
        trows = {}
        with open(tbesg_path, encoding='utf-8-sig') as f:
            for line in f:
                if not line.startswith('G'):
                    continue
                p = line.rstrip('\n').split('\t')
                if len(p) >= 8 and p[0][1:].isdigit():
                    g = 'G' + str(int(p[0][1:]))
                    if is_name_morph(p[5]):
                        name_strongs.add(g)
        for lem, st in bridge.items():
            if st in name_strongs:
                name_lemmas += 1
                if st in meanings:
                    with_paren += 1
        print(f'bridge name lemmas: {name_lemmas}; with '
              f'parenthetical: {with_paren}; without (no '
              f'sourced meaning): {name_lemmas - with_paren}')
    return 0


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    db = sys.argv[1] if len(sys.argv) > 1 else \
        os.path.join(here, 'bible_v2.db')
    tbesg = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_TBESG
    dodson = sys.argv[3] if len(sys.argv) > 3 else DEFAULT_DODSON
    sys.exit(main(db, tbesg, dodson))
