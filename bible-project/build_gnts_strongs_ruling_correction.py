#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 11: Kit's
koprion correction (CR-009).

Kit ruled 2026-12-13 (main chat): "koprion would be
far more effective rendered as shit". Pass 10's
Route F one-edit rule had assigned koprion to G8071
-- TBESG's korion, 'coriander' -- a genuine
near-homograph: koprion is the dung word (its single
GNTS token is Luk.13:8, the vinedresser's kopria).
The false-friend assignment must not stand, and the
displayed gloss must be Kit's ruled word.

THE NUMBER. No lexicon gives koprion a number of
its own; the sources key it under kopria, G2874:

- TBESG G2874 (Abbott-Smith text; the staged
  dataset's SHA-256 734a5b64... was verified in
  the pass-11 investigation): headword kopria,
  'manure'; the
  entry itself continues "koprion, -ou, to, [in LXX
  (pl.): Jer.25:33, Sir.22:2, 1Ma.2.62;] = kopros,
  dung: pl., Luk.13:8" -- koprion is entered INSIDE
  the G2874 entry, cited at exactly the GNTS verse.
- Abbott-Smith TEI: koprion is likewise a sub-form
  within the kopria entry.
- Dodson 2874: kopria, 'manure; a dung-hill'.
- Strong's dictionary: G2874 lemma kopria,
  'manure', KJV 'dung(-hill)'.
- LXX usage: G2874's majority gloss in lxx_words
  is 'dung hill' (16 rows) -- the gloss kopria
  already displays.

So the correction assigns koprion -> G2874, with
route = status = 'ruling_correction' (the pass-8/9
self-mirroring convention: the assignment rests on
Kit's ruling), carrying the B/C/D vote projections
of the row it replaces (0/0/1, from its shipped
review row via pass 10).

THE DISPLAY. G2874's machinery gloss is 'dung
hill' -- correct for kopria, but Kit ruled
koprion's rendering verbatim: 'shit'. A Strong's-
keyed gloss change would move kopria too, so the
ruled gloss rides a NEW lemma-keyed table,

    gnts_lemma_gloss_ruling(lemma TEXT PRIMARY KEY,
        gloss TEXT, source TEXT)

holding ONE row: koprion | 'shit' | Kit's ruling.
The app gains a final step in _gnts_bridge_gloss,
after the pass-9 phrase step: a ruling row replaces
that lemma's gloss (and only that lemma's). A
missing table degrades to the pass-10 behaviour.
Any future owner-ruled per-lemma rendering reuses
the mechanism by adding a row.

THE TIER ROW. Pass 10 added a TBESG tier row for
G8071 ('coriander') solely so its koprion
assignment would display. With the assignment
gone, no bridge lemma uses G8071 (asserted at
build time), and this pass REMOVES that tier row
(82 -> 81 rows: the pre-pass-10 79 plus pass 10's
two standing additions). Decision recorded here:
the row existed only to serve the false friend;
leaving it would leave a dormant 'coriander'
gloss on G8071 that a future assignment could
silently inherit, and removal makes the
correction a clean footprint-reversal of
pass 10's koprion change. The other two pass-10
tier rows (G6626 'non-productivity', G8007 'a
muzzle') are untouched -- their lemmas'
assignments stand.

Gates (same discipline as passes 5-10; --gates
runs them inside a transaction that is ROLLED
BACK):

  GATE A (no collateral change): of the 5,412
    lemmas displayable before the pass, exactly
    ONE changes -- koprion 'coriander' -> 'shit'.
    Every other lemma, kopria ('dung hill')
    included, keeps a byte-identical gloss.
  GATE B (no gain, no loss): the displayable set
    is unchanged; koprion displays exactly 'shit'.
  GATE C (accounting): displayable lemmas 5,412
    -> 5,412 of 5,461; displayable tokens 137,482
    -> 137,482 of 137,554.

Canonical hashes: the bridge hash of passes 1-10
(sha256 over 'lemma|strongs|route|status|votes_b|
votes_c|votes_d' lines sorted by lemma), the
pass-7 tier hash, and a ruling-table hash (sha256
over 'lemma|gloss|source' lines sorted by lemma),
identical across stores.

Usage:
  python3 build_gnts_strongs_ruling_correction.py --gates [db]
  python3 build_gnts_strongs_ruling_correction.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_correction.py --export <path> [db]
  python3 build_gnts_strongs_ruling_correction.py --gates-pg
  python3 build_gnts_strongs_ruling_correction.py --apply-pg
  python3 build_gnts_strongs_ruling_correction.py --export-pg <path>

Default sqlite db: the bible_v2.db next to this
script. PG modes run on the Lampy host (psycopg2,
dbname 'bible', host '/tmp', user 'postgres'), as
in the earlier builders.
"""
import hashlib
import os
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_gnts_strongs_ruling_phrase import (
    display_map9, has_table)
from build_strongs_gloss_fallback_tbesg import (
    canonical_hash as tier_hash)

LEMMA = 'κόπριον'
OLD_ROW = ('κόπριον', 'G8071', 'F', 'route_f', 0, 0, 1)
NEW_ROW = ('κόπριον', 'G2874', 'ruling_correction',
           'ruling_correction', 0, 0, 1)
NEW_STRONGS = 'G2874'
TIER_DROP = 'G8071'
TIER_DROP_ROW = ('G8071', 'coriander', 'coriander', 0,
                 'TBESG (STEP Bible, Tyndale House, CC BY 4.0)')
RULING_GLOSS = 'shit'
RULING_SOURCE = ("Kit ruling 2026-12-13: koprion rendered "
                 "'shit'; pass-10 G8071 'coriander' a false "
                 "friend; number G2874 (kopria), whose "
                 "TBESG/Abbott-Smith entry enters koprion "
                 "as the neuter dung word (Luk.13:8)")
RULING_ROW = (LEMMA, RULING_GLOSS, RULING_SOURCE)
EXPECTED_ROWS = 5412
EXPECTED_LEMMAS = 5412
EXPECTED_TOKENS = 137482
EXPECTED_TIER_PRE = 82
EXPECTED_TIER_POST = 81


def ruling_rows_of(fetch, dialect):
    if not has_table(fetch, dialect,
                     'gnts_lemma_gloss_ruling'):
        return []
    return sorted(tuple(r) for r in fetch(
        'SELECT lemma, gloss, source FROM '
        'gnts_lemma_gloss_ruling'))


def ruling_hash(rows):
    h = hashlib.sha256()
    for lem, gloss, src in sorted(rows):
        h.update(f'{lem}|{gloss}|{src}\n'.encode('utf-8'))
    return h.hexdigest()


def display_map11(fetch, dialect, tbesg_of=None):
    """Replicate the post-pass-11 _gnts_bridge_gloss
    exactly: the post-pass-9 display_map9, then the
    ruling step (a gnts_lemma_gloss_ruling row
    replaces that lemma's gloss). A missing ruling
    table degrades to the pass-10 behaviour."""
    out, bridge = display_map9(fetch, dialect, tbesg_of)
    if has_table(fetch, dialect,
                 'gnts_lemma_gloss_ruling'):
        ruling_of = {}
        for lem, gloss in fetch(
                'SELECT lemma, gloss FROM '
                'gnts_lemma_gloss_ruling'):
            if gloss:
                ruling_of[lem] = gloss
        for lem, st in bridge:
            rg = ruling_of.get(lem)
            if rg:
                out[lem] = rg
    return out, bridge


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


def tier_rows_of(fetch):
    rows = fetch('SELECT strongs, gloss, gloss_verbatim, '
                 'corrected, source FROM '
                 'strongs_gloss_fallback_tbesg')
    return sorted((tuple(r) for r in rows),
                  key=lambda r: int(r[0][1:]))


def tbesg_of(fetch):
    try:
        rows = fetch('SELECT strongs, gloss FROM '
                     'strongs_gloss_fallback_tbesg')
    except Exception:
        return None
    return {s: g for s, g in rows if g}


def check_preconditions(fetch, dialect):
    rows = fetch('SELECT lemma, strongs, route, status, '
                 'votes_b, votes_c, votes_d FROM '
                 'gnts_lemma_strongs')
    assert len(rows) == EXPECTED_ROWS, \
        f'bridge rows {len(rows)} != {EXPECTED_ROWS}'
    mine = [tuple(r) for r in rows if r[0] == LEMMA]
    assert mine == [OLD_ROW], f'{LEMMA} row: {mine}'
    on_old = sorted(r[0] for r in rows
                    if r[1] == TIER_DROP)
    assert on_old == [LEMMA], \
        f'lemmas on {TIER_DROP}: {on_old}'
    on_new = sorted(r[0] for r in rows
                    if r[1] == NEW_STRONGS)
    assert on_new == ['κοπρία'], \
        f'lemmas on {NEW_STRONGS}: {on_new}'
    tier = tier_rows_of(fetch)
    assert len(tier) == EXPECTED_TIER_PRE, len(tier)
    assert TIER_DROP_ROW in tier, 'G8071 tier row differs'
    assert ruling_rows_of(fetch, dialect) == [], \
        'ruling table already exists'
    return len(rows)


def make_changes(delete_bridge, insert_bridge,
                 delete_tier, create_ruling):
    delete_bridge()
    insert_bridge()
    delete_tier()
    create_ruling()


def run_gates(fetch, dialect, apply_changes):
    check_preconditions(fetch, dialect)
    tg = tbesg_of(fetch)
    pre, _b = display_map11(fetch, dialect, tg)
    assert len(pre) == EXPECTED_LEMMAS, len(pre)
    assert pre.get(LEMMA) == 'coriander', pre.get(LEMMA)
    pre_kopria = pre.get('κοπρία')
    apply_changes()
    tg2 = tbesg_of(fetch)
    post, _b2 = display_map11(fetch, dialect, tg2)
    ok = True
    changed = sorted(l for l in pre
                     if post.get(l) != pre[l])
    print(f'GATE A (no collateral change): {len(pre)} '
          f'lemmas displayable pre; changed: '
          f'{len(changed)} (want exactly [{LEMMA}])')
    for l in changed:
        print(f'  CHANGED {l}: {pre[l]!r} -> '
              f'{post.get(l)!r}')
    if changed != [LEMMA] or post.get(LEMMA) != RULING_GLOSS:
        ok = False
    print(f"  kopria: {pre_kopria!r} -> "
          f"{post.get('κοπρία')!r} (must be identical)")
    if post.get('κοπρία') != pre_kopria:
        ok = False
    gained = sorted(set(post) - set(pre))
    lost = sorted(set(pre) - set(post))
    print(f'GATE B (no gain, no loss): gained '
          f'{len(gained)}, lost {len(lost)}; koprion '
          f'displays {post.get(LEMMA)!r}')
    if gained or lost or post.get(LEMMA) != RULING_GLOSS:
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
          f'{len(pre)} -> {len(post)} of '
          f'{len(all_lemmas)}; displayable tokens '
          f'{pre_tok} -> {post_tok} of {tot_tokens}')
    if len(post) != EXPECTED_LEMMAS or \
            pre_tok != EXPECTED_TOKENS or \
            post_tok != EXPECTED_TOKENS:
        ok = False
    tier = tier_rows_of(fetch)
    print(f'tier rows post: {len(tier)} (want '
          f'{EXPECTED_TIER_POST}); tier hash '
          f'{tier_hash(tier)}')
    if len(tier) != EXPECTED_TIER_POST or \
            any(r[0] == TIER_DROP for r in tier):
        ok = False
    rr = ruling_rows_of(fetch, dialect)
    print(f'ruling rows post: {rr}; ruling hash '
          f'{ruling_hash(rr)}')
    if rr != [RULING_ROW]:
        ok = False
    print('GATES:', 'ALL PASS' if ok else 'FAILURE')
    return 0 if ok else 1


# ---------------- SQLite ----------------

def sqlite_fetch(db):
    return lambda sql: db.execute(sql).fetchall()


def _changes_sqlite(db):
    def apply_changes():
        db.execute('DELETE FROM gnts_lemma_strongs '
                   'WHERE lemma = ?', (LEMMA,))
        db.execute('INSERT INTO gnts_lemma_strongs '
                   'VALUES (?,?,?,?,?,?,?)', NEW_ROW)
        db.execute('DELETE FROM '
                   'strongs_gloss_fallback_tbesg '
                   'WHERE strongs = ?', (TIER_DROP,))
        db.execute('CREATE TABLE '
                   'gnts_lemma_gloss_ruling ('
                   'lemma TEXT PRIMARY KEY, gloss TEXT, '
                   'source TEXT)')
        db.execute('INSERT INTO '
                   'gnts_lemma_gloss_ruling VALUES '
                   '(?,?,?)', RULING_ROW)
    return apply_changes


def gates_sqlite(db_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    try:
        rc = run_gates(fetch, 'sqlite',
                       _changes_sqlite(db))
    finally:
        db.rollback()
        db.close()
    return rc


def apply_sqlite(db_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    check_preconditions(fetch, 'sqlite')
    _changes_sqlite(db)()
    db.commit()
    back = db.execute(
        'SELECT lemma, strongs, route, status, '
        'votes_b, votes_c, votes_d FROM '
        'gnts_lemma_strongs WHERE lemma = ?',
        (LEMMA,)).fetchall()
    print(f'sqlite apply: koprion row {back}')
    assert [tuple(r) for r in back] == [NEW_ROW], back
    tier = tier_rows_of(fetch)
    print(f'tier rows now {len(tier)}; tier hash '
          f'{tier_hash(tier)}')
    rr = ruling_rows_of(fetch, 'sqlite')
    print(f'ruling rows {rr}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == [RULING_ROW], rr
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


def _changes_pg(cur):
    def apply_changes():
        cur.execute('DELETE FROM gnts_lemma_strongs '
                    'WHERE lemma = %s', (LEMMA,))
        cur.execute('INSERT INTO gnts_lemma_strongs '
                    'VALUES (%s,%s,%s,%s,%s,%s,%s)',
                    NEW_ROW)
        cur.execute('DELETE FROM '
                    'strongs_gloss_fallback_tbesg '
                    'WHERE strongs = %s', (TIER_DROP,))
        cur.execute('CREATE TABLE '
                    'gnts_lemma_gloss_ruling ('
                    'lemma TEXT PRIMARY KEY, gloss TEXT, '
                    'source TEXT)')
        cur.execute('INSERT INTO '
                    'gnts_lemma_gloss_ruling VALUES '
                    '(%s,%s,%s)', RULING_ROW)
    return apply_changes


def gates_pg():
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    try:
        rc = run_gates(fetch, 'pg', _changes_pg(cur))
    finally:
        con.rollback()
        con.close()
    return rc


def apply_pg():
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    check_preconditions(fetch, 'pg')
    _changes_pg(cur)()
    con.commit()
    cur.execute('SELECT lemma, strongs, route, status, '
                'votes_b, votes_c, votes_d FROM '
                'gnts_lemma_strongs WHERE lemma = %s',
                (LEMMA,))
    back = cur.fetchall()
    print(f'PG apply: koprion row {back}')
    assert [tuple(r) for r in back] == [NEW_ROW], back
    tier = tier_rows_of(fetch)
    print(f'tier rows now {len(tier)}; tier hash '
          f'{tier_hash(tier)}')
    rr = ruling_rows_of(fetch, 'pg')
    print(f'ruling rows {rr}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == [RULING_ROW], rr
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
