#!/usr/bin/env python3
"""Strong's gloss fallback table (CR-009 pass 5, Kit approved
2026-12-09).

Problem: the gnts_lemma_strongs bridge (passes 1-4) assigns a
Strong's number to 5,017 of 5,461 SBLGNT lemmas, but the app
resolves glosses from lxx_words only, and 1,121 of the assigned
Strong's numbers have NO gloss text anywhere in lxx_words --
1,123 lemmas / 3,694 tokens display blank. That is an LXX
coverage limit, not a bridge error: every gap number is
ordinary NT vocabulary (G3-G5624).

Fix: a fallback table keyed by Strong's, populated from the
Dodson Greek-English Lexicon (John Jeffrey Dodson; public
domain -- the biblicalhumanities CSV edition is released under
CC0 1.0; see WORKS_CITED.md). Dodson covers all 1,121 gap
numbers (measured 2026-12-09, LEXICON-SOURCE-REPORT.md).

Table: strongs_gloss_fallback(strongs TEXT PRIMARY KEY,
gloss_brief TEXT, gloss_long TEXT, source TEXT). It carries
ALL 5,408 keyed Dodson entries (not only the gap numbers), so
the table is a complete Dodson index; the APP decides when to
consult it (only when the LXX-derived gloss for a lemma's
Strong's is empty -- the LXX gloss always wins; see
_gnts_bridge_gloss in website/app_v2.py). Both gloss fields
are carried because Dodson's proper names often hold their
substance in the longer field; the app displays gloss_brief
when non-empty, else gloss_long. Dodson's Greek column is
Beta Code and is NOT imported -- it must never be displayed.

Strong's numbers are normalized to the house 'G<digits>' form
(the CSV keys are zero-padded digit strings, '1053' -> 'G1053').

Usage:
  python3 build_strongs_gloss_fallback.py [db_path] [csv_path]
      Create + populate the table in a SQLite DB (default
      bible_v2.db; csv default: dodson.csv next to this script).
      Deterministic and rerunnable (table dropped + rebuilt).
  python3 build_strongs_gloss_fallback.py --gates db_path csv_path
      Trial mode, no writes: replicate the app's display logic
      and report GATE A (no regression on the lemmas displayable
      via the LXX gloss), GATE B (the gain over the assigned-
      but-glossless lemmas; the unassigned stay blank), GATE C
      (final displayable accounting). Exit 1 on any failure.
  python3 build_strongs_gloss_fallback.py --pg csv_path
      Create + populate the table in the Lampy PostgreSQL
      `bible` database (psycopg2; dbname/host/user default to
      the app's own: bible / /tmp / postgres), then verify the
      row count and canonical hash against the CSV.
"""
import csv
import hashlib
import os
import sqlite3
import sys
from collections import Counter

SOURCE = 'Dodson Greek-English Lexicon (public domain)'
EXPECTED_ROWS = 5408          # dodson.csv data rows (2026-12-09)
EXPECTED_GAP = 1121           # gap Strong's numbers, all covered


def load_dodson(csv_path):
    """dodson.csv -> [(strongs, gloss_brief, gloss_long, source)]
    sorted by Strong's number. Asserts the file's shape: plain
    numeric keys, no duplicates."""
    rows = []
    seen = set()
    with open(csv_path, newline='', encoding='utf-8') as f:
        rdr = csv.reader(f, delimiter='\t')
        header = next(rdr)
        assert header[0].strip('"') == "Strong's", header
        for r in rdr:
            assert len(r) == 5, r
            key = r[0].strip()
            assert key.isdigit(), r
            strongs = 'G' + str(int(key))
            assert strongs not in seen, f'duplicate key {strongs}'
            seen.add(strongs)
            rows.append((strongs, r[3].strip(), r[4].strip(),
                         SOURCE))
    rows.sort(key=lambda r: int(r[0][1:]))
    return rows


def canonical_hash(rows):
    """sha256 over 'strongs|brief|long|source' lines in
    Strong's-number order -- identical across SQLite and PG
    when computed from rows read back in that order."""
    h = hashlib.sha256()
    for s, b, l, src in rows:
        h.update(f'{s}|{b}|{l}|{src}\n'.encode('utf-8'))
    return h.hexdigest()


def empty_field_counts(rows):
    nb = sum(1 for r in rows if not r[1])
    nl = sum(1 for r in rows if not r[2])
    nbb = sum(1 for r in rows if not r[1] and not r[2])
    return nb, nl, nbb


def display_maps(fetch, dodson_rows):
    """Replicate the app's bridge-gloss computation (the
    _gnts_bridge_gloss pattern) with and without the pass-5
    fallback. Returns (pre, post, lemma_tokens, all_lemmas,
    bridge) where pre/post are {lemma: displayed gloss}."""
    gloss_of = {}
    for st, gl, n in fetch(
            "SELECT strongs, gloss, COUNT(*) FROM lxx_words "
            "WHERE strongs IS NOT NULL AND gloss IS NOT NULL "
            "AND gloss <> '' GROUP BY strongs, gloss "
            "ORDER BY strongs, gloss"):
        if st not in gloss_of or n > gloss_of[st][0]:
            gloss_of[st] = (n, gl)
    fallback_of = {}
    for s, b, l, _src in dodson_rows:
        fb = b or l
        if fb:
            fallback_of[s] = fb
    bridge = fetch('SELECT lemma, strongs FROM '
                   'gnts_lemma_strongs WHERE strongs IS NOT NULL')
    pre, post = {}, {}
    for lem, st in bridge:
        g = gloss_of.get(st)
        if g:
            pre[lem] = g[1]
            post[lem] = g[1]
        else:
            fb = fallback_of.get(st)
            if fb:
                post[lem] = fb
    lemma_tokens = Counter()
    all_lemmas = set()
    for lem, in fetch('SELECT lemma_source FROM gnts_words '
                      'WHERE lemma_source IS NOT NULL'):
        lemma_tokens[lem] += 1
        all_lemmas.add(lem)
    return pre, post, lemma_tokens, all_lemmas, bridge


def run_gates(db_path, csv_path):
    rows = load_dodson(csv_path)
    print(f'Dodson rows loaded: {len(rows)} '
          f'(expected {EXPECTED_ROWS})')
    nb, nl, nbb = empty_field_counts(rows)
    print(f'Dodson empty fields: brief {nb}, long {nl}, '
          f'both {nbb}')
    db = sqlite3.connect(db_path)
    fetch = lambda sql: db.execute(sql).fetchall()
    pre, post, lemma_tokens, all_lemmas, bridge = display_maps(
        fetch, rows)
    ok = True
    # GATE A: every lemma displayable pre (LXX gloss) keeps a
    # byte-identical gloss post.
    bad_a = [l for l in pre if post.get(l) != pre[l]]
    print(f'GATE A (no regression): {len(pre)} lemmas displayable '
          f'pre; mismatches post: {len(bad_a)}')
    for l in bad_a[:10]:
        print(f'  MISMATCH {l}: {pre[l]!r} -> {post.get(l)!r}')
    if bad_a:
        ok = False
    # GATE B: the assigned-but-glossless lemmas gain; the
    # unassigned stay out of the map entirely.
    assigned = {l for l, _s in bridge}
    glossless = sorted(assigned - set(pre))
    gained = [l for l in glossless if l in post]
    missed = [l for l in glossless if l not in post]
    print(f'GATE B (the gain): {len(glossless)} assigned-but-'
          f'glossless lemmas; gained {len(gained)}; '
          f'missed {len(missed)}')
    by_strongs = dict(bridge)
    dodson_keys = {r[0] for r in rows}
    for l in missed:
        st = by_strongs[l]
        why = ('Strong\'s absent from Dodson'
               if st not in dodson_keys else
               'Dodson brief and long both empty')
        print(f'  MISSED {l} ({st}): {why}')
    unassigned = sorted(all_lemmas - assigned)
    leaked = [l for l in unassigned if l in post]
    print(f'  unassigned lemmas: {len(unassigned)}; of those, '
          f'appearing in the post map (must be 0): {len(leaked)}')
    if leaked:
        ok = False
    # GATE C: final accounting.
    tot_tokens = sum(lemma_tokens.values())
    pre_tok = sum(lemma_tokens[l] for l in pre)
    post_tok = sum(lemma_tokens[l] for l in post)
    print(f'GATE C (accounting): displayable lemmas '
          f'{len(pre)} -> {len(post)} of {len(all_lemmas)}; '
          f'displayable tokens {pre_tok} -> {post_tok} of '
          f'{tot_tokens} '
          f'({100.0 * post_tok / tot_tokens:.2f}%)')
    print('GATES:', 'ALL PASS' if ok else 'FAILURE')
    return 0 if ok else 1


def apply_sqlite(db_path, csv_path):
    rows = load_dodson(csv_path)
    db = sqlite3.connect(db_path)
    db.execute('DROP TABLE IF EXISTS strongs_gloss_fallback')
    db.execute('CREATE TABLE strongs_gloss_fallback ('
               'strongs TEXT PRIMARY KEY, gloss_brief TEXT, '
               'gloss_long TEXT, source TEXT)')
    db.executemany(
        'INSERT INTO strongs_gloss_fallback VALUES (?,?,?,?)',
        rows)
    db.commit()
    back = [tuple(r) for r in db.execute(
        'SELECT strongs, gloss_brief, gloss_long, source FROM '
        'strongs_gloss_fallback ORDER BY CAST(SUBSTR(strongs,2) '
        'AS INTEGER)')]
    print(f'sqlite apply: {len(back)} rows; '
          f'canonical hash {canonical_hash(back)}')
    assert len(back) == len(rows)
    assert canonical_hash(back) == canonical_hash(rows)
    nb, nl, nbb = empty_field_counts(rows)
    print(f'Dodson empty fields: brief {nb}, long {nl}, both {nbb}')
    return 0


def apply_pg(csv_path):
    import psycopg2
    rows = load_dodson(csv_path)
    con = psycopg2.connect(dbname='bible', host='/tmp',
                           user='postgres')
    cur = con.cursor()
    cur.execute('DROP TABLE IF EXISTS strongs_gloss_fallback')
    cur.execute('CREATE TABLE strongs_gloss_fallback ('
                'strongs TEXT PRIMARY KEY, gloss_brief TEXT, '
                'gloss_long TEXT, source TEXT)')
    cur.executemany(
        'INSERT INTO strongs_gloss_fallback VALUES (%s,%s,%s,%s)',
        rows)
    con.commit()
    cur.execute('SELECT strongs, gloss_brief, gloss_long, source '
                'FROM strongs_gloss_fallback '
                'ORDER BY CAST(SUBSTRING(strongs FROM 2) AS INTEGER)')
    back = [tuple(r) for r in cur.fetchall()]
    print(f'PG apply: {len(back)} rows; '
          f'canonical hash {canonical_hash(back)}')
    assert len(back) == len(rows)
    assert canonical_hash(back) == canonical_hash(rows)
    nb, nl, nbb = empty_field_counts(rows)
    print(f'Dodson empty fields: brief {nb}, long {nl}, both {nbb}')
    con.close()
    return 0


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    default_csv = os.path.join(here, 'dodson.csv')
    if len(sys.argv) > 1 and sys.argv[1] == '--gates':
        db_path = sys.argv[2] if len(sys.argv) > 2 else 'bible_v2.db'
        csv_path = sys.argv[3] if len(sys.argv) > 3 else default_csv
        return run_gates(db_path, csv_path)
    if len(sys.argv) > 1 and sys.argv[1] == '--pg':
        csv_path = sys.argv[2] if len(sys.argv) > 2 else default_csv
        return apply_pg(csv_path)
    db_path = sys.argv[1] if len(sys.argv) > 1 else 'bible_v2.db'
    csv_path = sys.argv[2] if len(sys.argv) > 2 else default_csv
    return apply_sqlite(db_path, csv_path)


if __name__ == '__main__':
    sys.exit(main())
