#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 13: Kit's
second batch of five verse-by-verse rulings on the
Groups 4/5 residue (CR-009).

Kit ruled on the next five of the 44 remaining
review lemmas on 2026-12-13 (main chat), one at a
time by widget, reading each in its verse -- the
first five in the post-pass-12 review file's own
order. Three of the five carry lemma-level rendering
rulings on top of the number assignment. The five
assignments (lemma -> Strong's):

    Taberne     -> G4999  (1 token, Acts 28:15; the
        Tres Tabernae on the Appian Way. Strong's
        keeps the place under its plural name-form
        Tabernai, which is why the singular SBL
        lemma never matched a headword; Route D had
        already voted G4999 (1 vote). Dodson G4999
        'taverns' -- displays 'taverns')
    diorthoma   -> G1357  (1 token, Acts 24:2;
        Tertullus on Felix: diorthomata, 'reforms'.
        Strong's folds the noun into the same entry
        as its twin diorthosis: G1357, Dodson
        'improvement, reformation'. PLUS a rendering
        ruling: Kit -- "Let's render it
        amelioration". The ruled gloss rides the
        lemma-keyed gnts_lemma_gloss_ruling table
        (the pass-11 mechanism), because G1357 is
        shared with diorthosis, whose display must
        remain 'improvement, reformation'
        byte-identical -- displays 'amelioration')
    dysenterion -> G1420  (1 token, Acts 28:8; the
        father of Publius, 'a fever and of a bloody
        flux'. Strong's files it under the feminine
        form dysenteria: G1420, Dodson 'dysentery';
        unused elsewhere -- displays 'dysentery')
    euporeomai  -> G2141  (1 token, Acts 11:29;
        'every man according to his ability'. PLUS
        a rendering ruling: by the house order
        (LXX first) the number would display
        'prosper', the LXX majority gloss for
        G2141; Kit chose the rendering 'have
        means', held in gnts_lemma_gloss_ruling --
        displays 'have means')
    eurakylon   -> G2148  (1 token, Acts 27:14; the
        storm wind, 'called Euroclydon'. Dodson
        G2148 'an east-north-east wind'; unused
        elsewhere. Kit was offered the name-
        rendering 'Euroclydon' and chose the plain
        assignment. The first build's GATE B then
        stopped the pass: the standing machinery
        appends the pass-6 name meaning for G2148,
        computing 'an east-north-east wind (broad)'.
        Kit ruled the override (2026-12-13): a
        ruling gloss 'an east-north-east wind' in
        gnts_lemma_gloss_ruling pins this lemma to
        the bare description; the G2148
        name-meaning row itself stands untouched --
        displays 'an east-north-east wind')

(Greek lemmas above are transliterated in this
docstring only to keep it ASCII; the RULINGS and
RULING_GLOSSES tables below carry the exact
Unicode forms from gnts_words.lemma_source.)

Each assignment is inserted as a new
gnts_lemma_strongs row with route = 'ruling_verse'
and status = 'ruling_verse' (the assignment rests
on Kit's verse-by-verse ruling -- the same
self-mirroring convention as pass 8's
'ruling_dodson', pass 9's 'ruling_phrase' /
'ruling_homograph', pass 11's 'ruling_correction',
and pass 12's 'ruling_verse'), carrying the B/C/D
vote projections of its shipped review-CSV row
(Taberne's review row carries votes_d = 1, its
Route D winner being the very G4999 Kit ruled;
the other four are 0/0/0).

The three rendering rulings add one row each to
gnts_lemma_gloss_ruling (1 -> 4 rows; the pass-11
koprion row is untouched). The app needs no
change: it already applies the lemma-keyed ruling
step last in _gnts_bridge_gloss (deployed SHA
dcdae06b...); only the bible supervisor program
is restarted (its gloss maps are cached at
startup).

The shipped review CSV drops the five resolved
rows (44 -> 39), CRLF line endings preserved
exactly.

Gates (same discipline as passes 5-12; --gates
runs them inside a transaction that is ROLLED
BACK, so gates mode never persists anything). The
gates replicate the CURRENT display rule via
display_map11 from the pass-11 builder
(post-pass-9 display_map9 plus the pass-11 ruling
step):

  GATE A (no regression): every lemma displayable
    before the pass (5,417) keeps a byte-identical
    displayed gloss after it -- with diorthosis
    ('improvement, reformation', the G1357 twin)
    and kopria ('dung hill', the pass-11 guard)
    checked by name.
  GATE B (the gain): exactly the five ruling
    lemmas gain a gloss, and each displays EXACTLY
    the string verified for its number / ruling
    (EXPECTED_DISPLAY below). Any deviation FAILS
    the gate -- the build stops; nothing is
    adjusted silently.
  GATE C (accounting): displayable lemmas 5,417
    -> 5,422 of 5,461; displayable tokens 137,502
    -> 137,507 of 137,554 (each of the five
    carries exactly one token).

Canonical hashes: the bridge hash (sha256 over
the 'lemma|strongs|route|status|votes_b|votes_c|
votes_d' lines of the whole gnts_lemma_strongs
table, rows sorted by lemma in Python -- identical
rule in SQLite and PG) and the pass-11 ruling
hash (sha256 over 'lemma|gloss|source' lines
sorted by lemma), identical across stores.
--export writes exactly the bridge lines to a
file, so the file's sha256 IS the canonical
bridge hash.

Usage:
  python3 build_gnts_strongs_ruling_verse2.py --gates [db]
  python3 build_gnts_strongs_ruling_verse2.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_verse2.py --export <path> [db]
  python3 build_gnts_strongs_ruling_verse2.py --gates-pg
  python3 build_gnts_strongs_ruling_verse2.py --apply-pg
  python3 build_gnts_strongs_ruling_verse2.py --export-pg <path>

Default sqlite db: the bible_v2.db next to this
script. PG modes run on the Lampy host (psycopg2,
dbname 'bible', host '/tmp', user 'postgres'), as
in the earlier builders.
"""
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_gnts_strongs_ruling_correction import (
    display_map11, ruling_rows_of, ruling_hash)

# (lemma, Strong's, votes_b, votes_c, votes_d) --
# Kit's verse-by-verse rulings, second batch,
# 2026-12-13; votes carried from each lemma's
# shipped review-CSV row.
RULINGS = [
    ('Ταβέρνη', 'G4999', 0, 0, 1),
    ('διόρθωμα', 'G1357', 0, 0, 0),
    ('δυσεντέριον', 'G1420', 0, 0, 0),
    ('εὐπορέομαι', 'G2141', 0, 0, 0),
    ('εὐρακύλων', 'G2148', 0, 0, 0),
]
# (lemma, gloss, source) -- Kit's rendering
# rulings, 2026-12-13, held lemma-keyed in
# gnts_lemma_gloss_ruling (the pass-11 mechanism).
RULING_GLOSSES = [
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
]
# The pass-11 ruling row, which must stand
# untouched before and after this pass.
PRE_RULING_ROWS = [
    ('κόπριον', 'shit',
     "Kit ruling 2026-12-13: koprion rendered "
     "'shit'; pass-10 G8071 'coriander' a false "
     "friend; number G2874 (kopria), whose "
     "TBESG/Abbott-Smith entry enters koprion "
     "as the neuter dung word (Luk.13:8)"),
]
# The exact display string the standing machinery
# (plus the two ruling rows) computes for each
# ruled lemma (verified from the stores before
# the build; GATE B asserts these).
EXPECTED_DISPLAY = {
    'Ταβέρνη': 'taverns',
    'διόρθωμα': 'amelioration',
    'δυσεντέριον': 'dysentery',
    'εὐπορέομαι': 'have means',
    'εὐρακύλων': 'an east-north-east wind',
}
ROUTE = 'ruling_verse'
STATUS = 'ruling_verse'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_ROWS = 5417
EXPECTED_PRE_LEMMAS = 5417
EXPECTED_POST_LEMMAS = 5422
EXPECTED_PRE_TOKENS = 137502
EXPECTED_POST_TOKENS = 137507


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, vb, vc, vd)
            for lem, st, vb, vc, vd in RULINGS]


def expected_ruling_table():
    return sorted(PRE_RULING_ROWS + RULING_GLOSSES)


def check_preconditions(fetch, dialect):
    """Each ruling lemma must currently be
    UNASSIGNED (absent from gnts_lemma_strongs),
    each Strong's well-formed, and the ruling
    table must hold exactly the pass-11 row.
    Returns the current bridge row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    for lem, st, _vb, _vc, _vd in RULINGS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
    rr = ruling_rows_of(fetch, dialect)
    assert rr == PRE_RULING_ROWS, \
        f'ruling table pre-state differs: {rr}'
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


def run_gates(fetch, dialect, apply_changes):
    """apply_changes() performs the five bridge
    INSERTs and the three ruling INSERTs inside the
    caller's transaction. Returns 0 on ALL PASS."""
    n_pre = check_preconditions(fetch, dialect)
    assert n_pre == EXPECTED_PRE_ROWS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_ROWS}'
    tg = tbesg_of(fetch)
    pre, _b = display_map11(fetch, dialect, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    pre_diorthosis = pre.get('διόρθωσις')
    pre_kopria = pre.get('κοπρία')
    assert pre_diorthosis == 'improvement, reformation', \
        pre_diorthosis
    assert pre_kopria == 'dung hill', pre_kopria
    apply_changes()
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
    print(f"  named check diorthosis: "
          f"{pre_diorthosis!r} -> "
          f"{post.get('διόρθωσις')!r} (must be identical)")
    if post.get('διόρθωσις') != pre_diorthosis:
        ok = False
    print(f"  named check kopria: {pre_kopria!r} -> "
          f"{post.get('κοπρία')!r} (must be identical)")
    if post.get('κοπρία') != pre_kopria:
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
    rr = ruling_rows_of(fetch, dialect)
    want_rr = expected_ruling_table()
    print(f'ruling table post: {len(rr)} rows (want '
          f'{len(want_rr)}); ruling hash '
          f'{ruling_hash(rr)}')
    if rr != want_rr:
        ok = False
        print(f'  ruling rows differ: {rr}')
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


def _changes_sqlite(db):
    def apply_changes():
        db.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(?,?,?,?,?,?,?)', ruling_rows())
        db.executemany(
            'INSERT INTO gnts_lemma_gloss_ruling '
            'VALUES (?,?,?)', RULING_GLOSSES)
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
    back = fetch("SELECT lemma, strongs FROM "
                 "gnts_lemma_strongs WHERE route = "
                 f"'{ROUTE}' AND lemma IN "
                 f"({','.join(repr(l) for l, *_ in RULINGS)}) "
                 "ORDER BY lemma")
    print(f'sqlite apply: pass-13 ruling rows '
          f'{len(back)}: {back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    rr = ruling_rows_of(fetch, 'sqlite')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == expected_ruling_table(), rr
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
        cur.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(%s,%s,%s,%s,%s,%s,%s)', ruling_rows())
        cur.executemany(
            'INSERT INTO gnts_lemma_gloss_ruling '
            'VALUES (%s,%s,%s)', RULING_GLOSSES)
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
    cur.execute("SELECT lemma, strongs FROM "
                "gnts_lemma_strongs WHERE route = "
                f"'{ROUTE}' AND lemma IN "
                f"({','.join(repr(l) for l, *_ in RULINGS)}) "
                "ORDER BY lemma")
    back = cur.fetchall()
    print(f'PG apply: pass-13 ruling rows {len(back)}: '
          f'{back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    rr = ruling_rows_of(fetch, 'pg')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == expected_ruling_table(), rr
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
