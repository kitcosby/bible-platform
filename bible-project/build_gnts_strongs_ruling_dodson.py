#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 8: Kit's ruling on the
five TBESG-vs-Dodson assignment disagreements (CR-009).

Kit ruled 2026-12-11 (main chat): "The call is ultimately
arbitrary. I'm going to say Dodson will be our authority"
-- in each of the five Group 1 disagreements left open by
pass 6 (Route E), the DODSON classic number wins. The
five assignments (lemma -> Dodson Strong's):

    aitíoma    -> G157   (TBESG had G6175)
    diaugés    -> G1307  (TBESG had G6897)
    ángos      -> G5327  (TBESG had G6001)
    Ioanán     -> G2490  (TBESG had G2489)
    homeíromai -> G2442  (TBESG had G20833)

(Greek lemmas above are transliterated in this docstring
only to keep it ASCII; the RULINGS table below carries
the exact Unicode forms from gnts_words.lemma_source.)

Each assignment is inserted as a new gnts_lemma_strongs
row with route = 'ruling_dodson' and status =
'ruling_dodson' (the route/status pair records that the
assignment rests on Kit's ruling, not on an algorithmic
route -- the same self-mirroring convention as pass 6's
route 'E' / status 'route_e'), votes_b = votes_c =
votes_d = 0 (the values the five carry in the shipped
review CSV: no B/C/D route ever produced a winner for
them; Route D's winner matched neither candidate).

Nothing else changes: the epistasis homograph and
the Group 3/4/5 review lemmas stay unassigned -- they
are unruled. No app change: the assignments flow through
the standing _gnts_bridge_gloss (LXX majority gloss,
else the pass-5 Dodson fallback, else the pass-7 TBESG
tier, with the pass-6 name-meaning append).

Gates (same discipline as passes 5-7; --gates runs them
inside a transaction that is ROLLED BACK, so gates mode
never persists anything):

  GATE A (no regression): every lemma displayable
    before the pass keeps a byte-identical displayed
    gloss after it, name parentheticals included.
  GATE B (the gain): exactly the five ruling lemmas
    gain a gloss; no others.
  GATE C (accounting): displayable lemmas 5,333 ->
    5,338 of 5,461; displayable tokens 137,335 ->
    137,340 of 137,554 (each ruling lemma carries
    exactly one token).

Canonical table hash: sha256 over the
'lemma|strongs|route|status|votes_b|votes_c|votes_d'
lines of the whole gnts_lemma_strongs table, rows
sorted by lemma in Python (identical rule in SQLite
and PG). --export writes exactly those lines to a
file, so the file's sha256 IS the canonical hash.

Usage:
  python3 build_gnts_strongs_ruling_dodson.py --gates [db]
  python3 build_gnts_strongs_ruling_dodson.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_dodson.py --export <path> [db]
  python3 build_gnts_strongs_ruling_dodson.py --gates-pg
  python3 build_gnts_strongs_ruling_dodson.py --apply-pg
  python3 build_gnts_strongs_ruling_dodson.py --export-pg <path>

Default sqlite db: the bible_v2.db next to this script.
PG modes run on the Lampy host (psycopg2, dbname
'bible', host '/tmp', user 'postgres'), as in the
pass-5/6/7 builders.
"""
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_strongs_gloss_fallback_tbesg import display_map

# (lemma, Dodson Strong's) -- Kit's ruling, 2026-12-11.
RULINGS = [
    ('αἰτίωμα', 'G157'),
    ('διαυγής', 'G1307'),
    ('ἄγγος', 'G5327'),
    ('Ἰωανάν', 'G2490'),
    ('ὁμείρομαι', 'G2442'),
]
ROUTE = 'ruling_dodson'
STATUS = 'ruling_dodson'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_LEMMAS = 5333
EXPECTED_POST_LEMMAS = 5338
EXPECTED_PRE_TOKENS = 137335
EXPECTED_POST_TOKENS = 137340


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, 0, 0, 0)
            for lem, st in RULINGS]


def check_preconditions(fetch):
    """Each ruling lemma must currently be UNASSIGNED
    (absent from gnts_lemma_strongs) and each Strong's
    well-formed. Returns the current table row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    for lem, st in RULINGS:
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


def run_gates(fetch, insert):
    """insert() performs the five INSERTs inside the
    caller's transaction. Returns 0 on ALL PASS."""
    n_pre = check_preconditions(fetch)
    assert n_pre == EXPECTED_PRE_LEMMAS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_LEMMAS}'
    tg = tbesg_of(fetch)
    pre, _b = display_map(fetch, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    insert()
    post, _b2 = display_map(fetch, tg)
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
    want = sorted(lem for lem, _st in RULINGS)
    print(f'GATE B (the gain): targets {len(want)}; '
          f'gained {len(gained)}; exact match: '
          f'{gained == want}')
    if gained != want:
        ok = False
        print(f'  missing: {sorted(set(want) - set(gained))}')
        print(f'  extra: {sorted(set(gained) - set(want))}')
    for lem in want:
        print(f'  {lem}: {post.get(lem)!r}')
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
        rc = run_gates(fetch, insert)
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
    assert sorted(back) == sorted(RULINGS), back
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
        rc = run_gates(fetch, insert)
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
    assert sorted(back) == sorted(RULINGS), back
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
