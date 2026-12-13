#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 14: Kit's
koprion rendering correction, 'shit' -> 'dung'
(CR-009).

Kit ruled on 2026-12-13 (main chat, ~08:05 PT),
reversing his own pass-11 ruling of earlier the
same day: koprion renders 'dung', not 'shit'. His
stated reason, verbatim: "'Shit' is ambiguous. The
verse is clearly talking about fertilizer." (Luke
13:8 -- the vinedresser digs around the fig tree
and puts in manure.)

SCOPE -- exactly one change. In
gnts_lemma_gloss_ruling, the koprion row's gloss
'shit' becomes 'dung', and its source string is
rewritten to record the reversal (a source that
still read "rendered 'shit'" would contradict the
gloss it documents). NOTHING else moves:

- The bridge assignment koprion -> G2874 (route =
  status = 'ruling_correction', pass 11) is
  unchanged; the bridge table is not touched at
  all, so its canonical hash must remain
  82ed424577a40f648555d496f0ef6c3ae3a605e9269d8c062edac2401b7f84f5.
- The other three ruling rows (diorthoma
  'amelioration', euporeomai 'have means',
  eurakylon 'an east-north-east wind') are
  unchanged.
- kopria keeps its machinery gloss 'dung hill'.

The app needs no change: it already applies the
lemma-keyed ruling step last in
_gnts_bridge_gloss (deployed SHA dcdae06b...);
only the bible supervisor program is restarted
(its gloss maps are cached at startup).

Gates (same discipline as passes 5-13; --gates
runs them inside a transaction that is ROLLED
BACK, so gates mode never persists anything).
The gates replicate the CURRENT display rule via
display_map11 from the pass-11 builder
(post-pass-9 display_map9 plus the pass-11 ruling
step):

  GATE A (exactly one display change): of the
    5,422 lemmas displayable before the pass,
    exactly ONE changes -- koprion 'shit' ->
    'dung'. Every other lemma keeps a
    byte-identical gloss, with kopria ('dung
    hill') and the three other ruling lemmas
    (diorthoma 'amelioration', euporeomai 'have
    means', eurakylon 'an east-north-east wind')
    checked by name.
  GATE B (accounting): the displayable set is
    unchanged; displayable lemmas 5,422 -> 5,422
    of 5,461; displayable tokens 137,507 ->
    137,507 of 137,554.
  GATE C (bridge untouched): the canonical
    bridge hash is byte-identical before and
    after, and equals 82ed4245....

Canonical hashes: the bridge hash (sha256 over
the 'lemma|strongs|route|status|votes_b|votes_c|
votes_d' lines of the whole gnts_lemma_strongs
table, rows sorted by lemma in Python) and the
pass-11 ruling hash (sha256 over
'lemma|gloss|source' lines sorted by lemma),
identical across stores. --export writes exactly
the bridge lines to a file, so the file's sha256
IS the canonical bridge hash; --export-ruling
does the same for the ruling table.

Usage:
  python3 build_gnts_strongs_ruling_correction2.py --gates [db]
  python3 build_gnts_strongs_ruling_correction2.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_correction2.py --export <path> [db]
  python3 build_gnts_strongs_ruling_correction2.py --export-ruling <path> [db]
  python3 build_gnts_strongs_ruling_correction2.py --gates-pg
  python3 build_gnts_strongs_ruling_correction2.py --apply-pg
  python3 build_gnts_strongs_ruling_correction2.py --export-pg <path>
  python3 build_gnts_strongs_ruling_correction2.py --export-ruling-pg <path>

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
from build_gnts_strongs_ruling_correction import (
    display_map11, ruling_rows_of, ruling_hash,
    canonical_lines, canonical_hash)

LEMMA = 'κόπριον'
OLD_GLOSS = 'shit'
NEW_GLOSS = 'dung'
OLD_SOURCE = ("Kit ruling 2026-12-13: koprion rendered "
              "'shit'; pass-10 G8071 'coriander' a false "
              "friend; number G2874 (kopria), whose "
              "TBESG/Abbott-Smith entry enters koprion "
              "as the neuter dung word (Luk.13:8)")
NEW_SOURCE = ("Kit ruling 2026-12-13, revised the same "
              "day: koprion rendered 'dung' -- Kit: "
              "\"'Shit' is ambiguous. The verse is "
              "clearly talking about fertilizer\" "
              "(Luk.13:8, the vinedresser's manure); "
              "supersedes the earlier same-day pass-11 "
              "rendering 'shit'; the pass-11 number "
              "G2874 (kopria) stands unchanged")
OLD_ROW = (LEMMA, OLD_GLOSS, OLD_SOURCE)
NEW_ROW = (LEMMA, NEW_GLOSS, NEW_SOURCE)
BRIDGE_ROW = ('κόπριον', 'G2874', 'ruling_correction',
              'ruling_correction', 0, 0, 1)
BRIDGE_HASH = ('82ed424577a40f648555d496f0ef6c3ae3a605e'
               '9269d8c062edac2401b7f84f5')
# The full ruling table before the pass (verified
# from both stores; the pass-13 end state).
PRE_RULING_ROWS = sorted([
    ('διόρθωμα', 'amelioration',
     "Kit ruling 2026-12-13: diorthoma rendered "
     "'amelioration'; number G1357 shared with "
     "diorthosis, whose gloss 'improvement, "
     "reformation' stands -- the ruling rides "
     "the lemma key so the twin does not move"),
    ('εὐπορέομαι', 'have means',
     "Kit ruling 2026-12-13: euporeomai rendered "
     "'have means' (chosen over the LXX-first "
     "machinery gloss 'prosper'); number G2141"),
    ('εὐρακύλων', 'an east-north-east wind',
     "Kit ruling 2026-12-13: eurakylon rendered "
     "'an east-north-east wind'; the pass-13 "
     "GATE B stop found the machinery appending "
     "the pass-6 name meaning ('(broad)'); Kit "
     "ruled the override -- this lemma-keyed row "
     "pins the bare Dodson description; the "
     "G2148 name-meaning row stands untouched; "
     "number G2148"),
    OLD_ROW,
])
POST_RULING_ROWS = sorted(
    [r for r in PRE_RULING_ROWS if r[0] != LEMMA]
    + [NEW_ROW])
NAMED_UNCHANGED = {
    'κοπρία': 'dung hill',
    'διόρθωμα': 'amelioration',
    'εὐπορέομαι': 'have means',
    'εὐρακύλων': 'an east-north-east wind',
}
EXPECTED_LEMMAS = 5422
EXPECTED_TOKENS = 137507


def check_preconditions(fetch, dialect):
    rr = ruling_rows_of(fetch, dialect)
    assert rr == PRE_RULING_ROWS, \
        f'ruling table pre-state differs: {rr}'
    bh = canonical_hash(fetch)
    assert bh == BRIDGE_HASH, \
        f'bridge hash {bh} != {BRIDGE_HASH}'
    mine = [tuple(r) for r in fetch(
        'SELECT lemma, strongs, route, status, '
        'votes_b, votes_c, votes_d FROM '
        'gnts_lemma_strongs WHERE lemma = '
        f"'{LEMMA}'")]
    assert mine == [BRIDGE_ROW], \
        f'{LEMMA} bridge row: {mine}'
    print(f'preconditions OK: ruling rows '
          f'{len(rr)} (hash {ruling_hash(rr)}); '
          f'bridge hash {bh}')


def tbesg_of(fetch):
    try:
        rows = fetch('SELECT strongs, gloss FROM '
                     'strongs_gloss_fallback_tbesg')
    except Exception:
        return None
    return {s: g for s, g in rows if g}


def run_gates(fetch, dialect, apply_changes):
    check_preconditions(fetch, dialect)
    tg = tbesg_of(fetch)
    pre, _b = display_map11(fetch, dialect, tg)
    assert len(pre) == EXPECTED_LEMMAS, len(pre)
    assert pre.get(LEMMA) == OLD_GLOSS, pre.get(LEMMA)
    for lem, g in NAMED_UNCHANGED.items():
        assert pre.get(lem) == g, (lem, pre.get(lem))
    bh_pre = canonical_hash(fetch)
    rh_pre = ruling_hash(ruling_rows_of(fetch, dialect))
    apply_changes()
    tg2 = tbesg_of(fetch)
    post, _b2 = display_map11(fetch, dialect, tg2)
    ok = True
    changed = sorted(l for l in pre
                     if post.get(l) != pre[l])
    print(f'GATE A (exactly one display change): '
          f'{len(pre)} lemmas displayable pre; '
          f'changed: {len(changed)} (want exactly '
          f'[{LEMMA}])')
    for l in changed:
        print(f'  CHANGED {l}: {pre[l]!r} -> '
              f'{post.get(l)!r}')
    if changed != [LEMMA] or \
            post.get(LEMMA) != NEW_GLOSS:
        ok = False
    for lem, g in NAMED_UNCHANGED.items():
        got = post.get(lem)
        print(f'  named check {lem}: {got!r} '
              f'(must stay {g!r})')
        if got != g:
            ok = False
    gained = sorted(set(post) - set(pre))
    lost = sorted(set(pre) - set(post))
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
    print(f'GATE B (accounting): displayable lemmas '
          f'{len(pre)} -> {len(post)} of '
          f'{len(all_lemmas)} (gained {len(gained)}, '
          f'lost {len(lost)}); displayable tokens '
          f'{pre_tok} -> {post_tok} of {tot_tokens}')
    if gained or lost or len(post) != EXPECTED_LEMMAS \
            or pre_tok != EXPECTED_TOKENS \
            or post_tok != EXPECTED_TOKENS:
        ok = False
    bh_post = canonical_hash(fetch)
    print(f'GATE C (bridge untouched): bridge hash '
          f'{bh_pre} -> {bh_post} (must be identical '
          f'and equal {BRIDGE_HASH})')
    if bh_post != bh_pre or bh_post != BRIDGE_HASH:
        ok = False
    rr = ruling_rows_of(fetch, dialect)
    rh_post = ruling_hash(rr)
    print(f'ruling table: hash {rh_pre} -> {rh_post}; '
          f'rows post == expected: {rr == POST_RULING_ROWS}')
    if rr != POST_RULING_ROWS:
        ok = False
        print(f'  ruling rows differ: {rr}')
    print('GATES:', 'ALL PASS' if ok else 'FAILURE')
    return 0 if ok else 1


def ruling_lines(fetch, dialect):
    return [f'{lem}|{gloss}|{src}\n'
            for lem, gloss, src
            in ruling_rows_of(fetch, dialect)]


# ---------------- SQLite ----------------

def sqlite_fetch(db):
    return lambda sql: db.execute(sql).fetchall()


def _changes_sqlite(db):
    def apply_changes():
        db.execute('UPDATE gnts_lemma_gloss_ruling '
                   'SET gloss = ?, source = ? '
                   'WHERE lemma = ?',
                   (NEW_GLOSS, NEW_SOURCE, LEMMA))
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
    rr = ruling_rows_of(fetch, 'sqlite')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == POST_RULING_ROWS, rr
    print(f'canonical bridge hash '
          f'{canonical_hash(fetch)} (must be '
          f'{BRIDGE_HASH})')
    assert canonical_hash(fetch) == BRIDGE_HASH
    db.close()
    return 0


def export_sqlite(db_path, path, ruling=False):
    db = sqlite3.connect(f'file:{db_path}?mode=ro',
                         uri=True)
    fetch = sqlite_fetch(db)
    if ruling:
        lines = ruling_lines(fetch, 'sqlite')
        h = ruling_hash(ruling_rows_of(fetch, 'sqlite'))
    else:
        lines = canonical_lines(fetch)
        h = canonical_hash(fetch)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} lines to {path}; '
          f'sha256 {h}')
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
        cur.execute('UPDATE gnts_lemma_gloss_ruling '
                    'SET gloss = %s, source = %s '
                    'WHERE lemma = %s',
                    (NEW_GLOSS, NEW_SOURCE, LEMMA))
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
    rr = ruling_rows_of(fetch, 'pg')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == POST_RULING_ROWS, rr
    print(f'canonical bridge hash '
          f'{canonical_hash(fetch)} (must be '
          f'{BRIDGE_HASH})')
    assert canonical_hash(fetch) == BRIDGE_HASH
    con.close()
    return 0


def export_pg(path, ruling=False):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    if ruling:
        lines = ruling_lines(fetch, 'pg')
        h = ruling_hash(ruling_rows_of(fetch, 'pg'))
    else:
        lines = canonical_lines(fetch)
        h = canonical_hash(fetch)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} lines to {path}; '
          f'sha256 {h}')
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
    if mode == '--export-ruling':
        return export_sqlite(args[2] if len(args) > 2
                             else default_db, args[1],
                             ruling=True)
    if mode == '--gates-pg':
        return gates_pg()
    if mode == '--apply-pg':
        return apply_pg()
    if mode == '--export-pg':
        return export_pg(args[1])
    if mode == '--export-ruling-pg':
        return export_pg(args[1], ruling=True)
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
