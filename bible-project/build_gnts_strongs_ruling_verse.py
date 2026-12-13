#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 12: Kit's five
verse-by-verse rulings on the Groups 4/5 residue
(CR-009).

Kit ruled on the first five of the 49 remaining
review lemmas on 2026-12-13 (main chat), one at a
time by widget, reading each in its verse. The five
assignments (lemma -> Strong's):

    Kapharnaoum -> G2584  (16 tokens; the lexica file
        Capernaum under the pi-spelling Kapernaoum;
        Dodson G2584 'Capernaum, a town of Galilee';
        no other lemma uses G2584, no LXX gloss rows,
        no name-meaning entry -- displays 'Capernaum'
        via the Dodson fallback)
    Nea         -> G3496  (1 token, Acts 16:11; Nean
        Polin is Neapolis, entered by the lexica as
        one headword Neapolis; Dodson G3496
        'Neapolis, a city of Thrace'; unused
        elsewhere -- displays 'Neapolis' via Dodson)
    Nympha      -> G3564  (1 token, Col 4:15; Dodson
        'Nymphas, a proper name'. Kit was shown the
        autes/Nympha wrinkle -- the SBL text's pronoun
        is feminine -- and chose G3564 as-is --
        displays 'Nymphas' via Dodson)
    Sapphira    -> G4551  (1 token, Acts 5:1; Dodson
        G4551 'Sapphira, wife of Ananias, an early
        Christian'; unused elsewhere -- displays
        'Sapphira' via Dodson. NOT G4552, which is
        the stone sapphiros, already assigned in
        pass 10)
    Semein      -> G4584  (1 token, Luke 3:26; the
        LXX majority gloss 'Semei; Semi' (47 rows)
        wins over Dodson's 'Semein' under the
        standing display rule -- displays that LXX
        gloss. The rival candidate G21473 exists
        nowhere in the system and is NOT assigned)

(Greek lemmas above are transliterated in this
docstring only to keep it ASCII; the RULINGS table
below carries the exact Unicode forms from
gnts_words.lemma_source.)

Each assignment is inserted as a new
gnts_lemma_strongs row with route = 'ruling_verse'
and status = 'ruling_verse' (the route/status pair
records that the assignment rests on Kit's
verse-by-verse ruling -- the same self-mirroring
convention as pass 8's 'ruling_dodson', pass 9's
'ruling_phrase'/'ruling_homograph', and pass 11's
'ruling_correction'), carrying the B/C/D vote
projections of its shipped review-CSV row
(0/0/0 for four; Nympha's review row carries
votes_d = 1, its Route D winner being the very
G3564 Kit ruled).

The shipped review CSV drops the five resolved rows
(49 -> 44). No app change: the assignments flow
through the standing _gnts_bridge_gloss (LXX
majority gloss, else the pass-5 Dodson fallback,
else the pass-7 TBESG tier, with the pass-6
name-meaning append, the pass-9 dual/phrase steps,
and the pass-11 ruling step); only the bible
supervisor program is restarted (its gloss maps are
cached at startup).

Gates (same discipline as passes 5-11; --gates runs
them inside a transaction that is ROLLED BACK, so
gates mode never persists anything). The gates
replicate the CURRENT display rule via display_map11
from the pass-11 builder (post-pass-9 display_map9
plus the pass-11 ruling step):

  GATE A (no regression): every lemma displayable
    before the pass (5,412) keeps a byte-identical
    displayed gloss after it.
  GATE B (the gain): exactly the five ruling lemmas
    gain a gloss, and each displays EXACTLY the
    string the machinery was verified to compute
    for its number (EXPECTED_DISPLAY below). Any
    deviation FAILS the gate -- the build stops;
    nothing is adjusted silently.
  GATE C (accounting): displayable lemmas 5,412 ->
    5,417 of 5,461; displayable tokens 137,482 ->
    137,502 of 137,554 (Kapharnaoum carries 16
    tokens, the other four one each).

Canonical table hash: sha256 over the
'lemma|strongs|route|status|votes_b|votes_c|votes_d'
lines of the whole gnts_lemma_strongs table, rows
sorted by lemma in Python (identical rule in SQLite
and PG). --export writes exactly those lines to a
file, so the file's sha256 IS the canonical hash.

Usage:
  python3 build_gnts_strongs_ruling_verse.py --gates [db]
  python3 build_gnts_strongs_ruling_verse.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_verse.py --export <path> [db]
  python3 build_gnts_strongs_ruling_verse.py --gates-pg
  python3 build_gnts_strongs_ruling_verse.py --apply-pg
  python3 build_gnts_strongs_ruling_verse.py --export-pg <path>

Default sqlite db: the bible_v2.db next to this
script. PG modes run on the Lampy host (psycopg2,
dbname 'bible', host '/tmp', user 'postgres'), as in
the earlier builders.
"""
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_gnts_strongs_ruling_correction import display_map11

# (lemma, Strong's, votes_b, votes_c, votes_d) --
# Kit's verse-by-verse rulings, 2026-12-13; votes
# carried from each lemma's shipped review-CSV row.
RULINGS = [
    ('Καφαρναούμ', 'G2584', 0, 0, 0),
    ('Νέα', 'G3496', 0, 0, 0),
    ('Νύμφα', 'G3564', 0, 0, 1),
    ('Σάπφιρα', 'G4551', 0, 0, 0),
    ('Σεμεΐν', 'G4584', 0, 0, 0),
]
# The exact display string the standing machinery
# computes for each ruled number (verified from the
# stores before the build; GATE B asserts these).
EXPECTED_DISPLAY = {
    'Καφαρναούμ': 'Capernaum',
    'Νέα': 'Neapolis',
    'Νύμφα': 'Nymphas',
    'Σάπφιρα': 'Sapphira',
    'Σεμεΐν': 'Semeΐ; Semi',
}
ROUTE = 'ruling_verse'
STATUS = 'ruling_verse'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_ROWS = 5412
EXPECTED_PRE_LEMMAS = 5412
EXPECTED_POST_LEMMAS = 5417
EXPECTED_PRE_TOKENS = 137482
EXPECTED_POST_TOKENS = 137502


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, vb, vc, vd)
            for lem, st, vb, vc, vd in RULINGS]


def check_preconditions(fetch):
    """Each ruling lemma must currently be UNASSIGNED
    (absent from gnts_lemma_strongs) and each Strong's
    well-formed. Returns the current table row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    for lem, st, _vb, _vc, _vd in RULINGS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
    return len(have)


def tbesg_of(fetch):
    try:
        rows = fetch('SELECT strongs, gloss FROM '
                     'strongs_gloss_fallback_tbesg')
    except Exception:
        return None
    return {s: g for s, g in rows if g}


def canonical_lines(fetch):
    rows = fetch('SELECT lemma, strongs, route, status, '
                 'votes_b, votes_c, votes_d FROM '
                 'gnts_lemma_strongs')
    lines = []
    for lem, st, route, status, vb, vc, vd in sorted(
            rows, key=lambda r: r[0]):
        lines.append(f'{lem}|{st}|{route}|{status}|'
                     f'{vb}|{vc}|{vd}\n')
    return lines


def canonical_hash(fetch):
    h = hashlib.sha256()
    for line in canonical_lines(fetch):
        h.update(line.encode('utf-8'))
    return h.hexdigest()


def run_gates(fetch, dialect, insert):
    """insert() performs the five INSERTs inside the
    caller's transaction. Returns 0 on ALL PASS."""
    n_pre = check_preconditions(fetch)
    assert n_pre == EXPECTED_PRE_ROWS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_ROWS}'
    tg = tbesg_of(fetch)
    pre, _b = display_map11(fetch, dialect, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    insert()
    tg2 = tbesg_of(fetch)
    post, _b2 = display_map11(fetch, dialect, tg2)
    ok = True
    bad_a = [l for l in pre if post.get(l) != pre[l]]
    print(f'GATE A (no regression): {len(pre)} lemmas '
          f'displayable pre; mismatches post: {len(bad_a)}')
    for l in bad_a[:10]:
        print(f'  MISMATCH {l}: {pre[l]!r} -> '
              f'{post.get(l)!r}')
    if bad_a:
        ok = False
    gained = sorted(set(post) - set(pre))
    want = sorted(lem for lem, _s, *_v in RULINGS)
    print(f'GATE B (the gain): targets {len(want)}; '
          f'gained {len(gained)}; exact match: '
          f'{gained == want}')
    if gained != want:
        ok = False
        print(f'  missing: {sorted(set(want) - set(gained))}')
        print(f'  extra: {sorted(set(gained) - set(want))}')
    for lem in want:
        got = post.get(lem)
        exp = EXPECTED_DISPLAY[lem]
        mark = 'OK' if got == exp else 'DEVIATES'
        print(f'  {lem}: {got!r} (expected {exp!r}) {mark}')
        if got != exp:
            ok = False
    lemma_tokens = Counter()
    all_lemmas = set()
    for (lem,) in fetch('SELECT lemma_source FROM '
                        'gnts_words WHERE lemma_source '
                        'IS NOT NULL'):
        lemma_tokens[lem] += 1
        all_lemmas.add(lem)
    tot_tokens = sum(lemma_tokens.values())
    pre_tok = sum(lemma_tokens[l] for l in pre)
    post_tok = sum(lemma_tokens[l] for l in post)
    print(f'GATE C (accounting): displayable lemmas '
          f'{len(pre)} -> {len(post)} of {len(all_lemmas)}; '
          f'displayable tokens {pre_tok} -> {post_tok} of '
          f'{tot_tokens} '
          f'({100.0 * post_tok / tot_tokens:.2f}%)')
    if len(post) != EXPECTED_POST_LEMMAS:
        ok = False
    if pre_tok != EXPECTED_PRE_TOKENS or \
            post_tok != EXPECTED_POST_TOKENS:
        ok = False
        print(f'  token expectation mismatch: pre '
              f'{pre_tok} (want {EXPECTED_PRE_TOKENS}), '
              f'post {post_tok} (want '
              f'{EXPECTED_POST_TOKENS})')
    print('GATES:', 'ALL PASS' if ok else 'FAILURE')
    return 0 if ok else 1


# ---------------- SQLite ----------------

def sqlite_fetch(db):
    return lambda sql: db.execute(sql).fetchall()


def gates_sqlite(db_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    def insert():
        db.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(?,?,?,?,?,?,?)', ruling_rows())
    try:
        rc = run_gates(fetch, 'sqlite', insert)
    finally:
        db.rollback()
        db.close()
    return rc


def apply_sqlite(db_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    check_preconditions(fetch)
    db.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES '
        '(?,?,?,?,?,?,?)', ruling_rows())
    db.commit()
    back = fetch("SELECT lemma, strongs FROM "
                 "gnts_lemma_strongs WHERE route = "
                 f"'{ROUTE}' ORDER BY lemma")
    print(f'sqlite apply: ruling rows {len(back)}: {back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    print(f'canonical table hash {canonical_hash(fetch)}')
    db.close()
    return 0


def export_sqlite(db_path, path):
    db = sqlite3.connect(f'file:{db_path}?mode=ro',
                         uri=True)
    fetch = sqlite_fetch(db)
    lines = canonical_lines(fetch)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} lines to {path}; '
          f'sha256 {canonical_hash(fetch)}')
    db.close()
    return 0


# ---------------- PostgreSQL (Lampy host) ----------------

def pg_connect():
    import psycopg2
    return psycopg2.connect(dbname='bible', host='/tmp',
                            user='postgres')


def pg_fetch(cur):
    def fetch(sql):
        cur.execute(sql)
        return cur.fetchall()
    return fetch


def gates_pg():
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    def insert():
        cur.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(%s,%s,%s,%s,%s,%s,%s)', ruling_rows())
    try:
        rc = run_gates(fetch, 'pg', insert)
    finally:
        con.rollback()
        con.close()
    return rc


def apply_pg():
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    check_preconditions(fetch)
    cur.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES '
        '(%s,%s,%s,%s,%s,%s,%s)', ruling_rows())
    con.commit()
    cur.execute("SELECT lemma, strongs FROM "
                "gnts_lemma_strongs WHERE route = "
                f"'{ROUTE}' ORDER BY lemma")
    back = cur.fetchall()
    print(f'PG apply: ruling rows {len(back)}: {back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    print(f'canonical table hash {canonical_hash(fetch)}')
    con.close()
    return 0


def export_pg(path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    lines = canonical_lines(fetch)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} lines to {path}; '
          f'sha256 {canonical_hash(fetch)}')
    con.close()
    return 0


def main():
    args = sys.argv[1:]
    here = os.path.dirname(os.path.abspath(__file__))
    default_db = os.path.join(here, 'bible_v2.db')
    if not args:
        print(__doc__)
        return 2
    mode = args[0]
    if mode == '--gates':
        return gates_sqlite(args[1] if len(args) > 1
                            else default_db)
    if mode == '--apply-sqlite':
        return apply_sqlite(args[1] if len(args) > 1
                            else default_db)
    if mode == '--export':
        return export_sqlite(args[2] if len(args) > 2
                             else default_db, args[1])
    if mode == '--gates-pg':
        return gates_pg()
    if mode == '--apply-pg':
        return apply_pg()
    if mode == '--export-pg':
        return export_pg(args[1])
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
