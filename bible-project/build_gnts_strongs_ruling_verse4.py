#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 16: Kit's
fourth batch of five verse-by-verse rulings on
the Groups 4/5 residue (CR-009).

Kit ruled on the next five of the 34 remaining
review lemmas on 2026-12-13 (main chat), one at
a time by widget, reading each in its verse --
the first five in the post-pass-15 review file's
own order. Three of the five carry lemma-level
rendering rulings on top of the number
assignment. The five assignments (lemma ->
Strong's):

    mnesteuomai     -> G3423  (3 tokens: Mat.1:18;
        Luk.1:27; 2:5 -- Mary betrothed to Joseph,
        all three. Route D had already voted
        G3423 (2 votes); TBESG enters mnesteuo
        'to promise in marriage, betroth; pass.,
        of the woman, to be betrothed' and cites
        exactly these three verses. The machinery
        would serve the LXX majority gloss
        'engaged' (8 rows); Dodson reads 'I ask
        in marriage', the active voice -- the
        wrong dress for Mary. PLUS a rendering
        ruling: Kit's basis, verbatim: "This word
        specifically refers to the marriage
        contract the year of separation" -- the
        binding contract, not a loose engagement
        -- displays 'betrothed')
    myeomai         -> G3453  (1 token, Phi.4:12;
        'in all things I am instructed', memyemai.
        The review row's Route D vote G2532 is
        junk (kai, 'and') and is NOT the basis;
        the assignment rests on the lexica --
        myeomai is the passive of myeo, G3453.
        No LXX gloss rows for G3453, so the
        machinery would serve Dodson 'I initiate,
        instruct'. PLUS a rendering ruling: Kit
        chose the mystery-initiation register --
        TBESG: 'to initiate into the mysteries...
        hence, to instruct: pass., Php.4:12 (RV,
        I have learned the secret)' -- displays
        'learned the secret')
    nossos          -> G3502  (1 token, Luk.2:24;
        'a pair of turtledoves, or two young
        pigeons'. TBESG enters nossos itself
        under G3502 (the lexica's headword is
        neossos) and cites Luk.2:24. The rival
        G3554 is nosos 'disease' -- a different
        word, already in the bridge, NOT
        involved. The machinery would serve the
        LXX majority gloss 'chick' (21 rows), the
        generic young-bird word; Dodson 'a young
        bird, young one'. PLUS a rendering
        ruling: Kit chose the verse-specified
        bird -- displays 'young pigeons')
    parakathezomai  -> G3869  (1 token,
        Luk.10:39; Mary, who 'also sat at Jesus'
        feet, and heard his word' --
        parakathestheisa; Martha's sister, one
        verse after the thorybazo 'hysteric' of
        pass 15. TBESG notes SBL's -ezomai form
        at Luk.10:39 against the Received Text's
        parakathizo, whose number this is.
        Displays the LXX gloss 'sit beside' (1
        row; Dodson 'I sit down beside' behind
        it))
    porroteron      -> G4208  (1 token,
        Luk.24:28; the Emmaus road, 'he made as
        though he would have gone further'. SBL
        lemmatizes the neuter comparative form;
        the lexica headword the adverb
        porrotero, comparative of porro G4206.
        No LXX gloss rows for G4208. Displays
        Dodson 'farther, beyond' -- Kit: "Farther
        is perfectly acceptable")

(Greek lemmas above are transliterated in this
docstring only to keep it ASCII; the RULINGS and
RULING_GLOSSES tables below carry the exact
Unicode forms from gnts_words.lemma_source.)

All five numbers were re-verified at build time
as unused in the bridge, with no
strongs_name_meaning row (no parenthetical
append trap) and no shared-number twin.

Each assignment is inserted as a new
gnts_lemma_strongs row with route = 'ruling_verse'
and status = 'ruling_verse' (the assignment rests
on Kit's verse-by-verse ruling -- the same
self-mirroring convention as pass 8's
'ruling_dodson', pass 9's 'ruling_phrase' /
'ruling_homograph', pass 11's 'ruling_correction',
and passes 12/13/15's 'ruling_verse'), carrying
the B/C/D vote projections of its shipped
review-CSV row (mnesteuomai carries votes_d = 2,
Route D's winner being the very number Kit
ruled; myeomai carries votes_d = 1 as the row
stands, its Route D cell naming the junk G2532;
the other three are 0/0/0).

The three rendering rulings add one row each to
gnts_lemma_gloss_ruling (6 -> 9 rows; the six
standing rows -- koprion 'dung' as corrected at
pass 14, diorthoma 'amelioration', euporeomai
'have means', eurakylon 'an east-north-east
wind', thorybazo 'hysteric', kylismos
'wallowing' -- are untouched). The app needs no
change: it already applies the lemma-keyed
ruling step last in _gnts_bridge_gloss (deployed
SHA dcdae06b...); only the bible supervisor
program is restarted (its gloss maps are cached
at startup).

The shipped review CSV drops the five resolved
rows (34 -> 29), CRLF line endings preserved
exactly.

Gates (same discipline as passes 5-15; --gates
runs them inside a transaction that is ROLLED
BACK, so gates mode never persists anything).
The gates replicate the CURRENT display rule via
display_map11 from the pass-11 builder
(post-pass-9 display_map9 plus the pass-11
ruling step):

  GATE A (no regression): every lemma displayable
    before the pass (5,427) keeps a byte-identical
    displayed gloss after it -- with the six
    standing ruling displays (koprion 'dung',
    diorthoma 'amelioration', euporeomai 'have
    means', eurakylon 'an east-north-east wind',
    thorybazo 'hysteric', kylismos 'wallowing')
    and kopria ('dung hill') checked by name.
  GATE B (the gain): exactly the five ruling
    lemmas gain a gloss, and each displays EXACTLY
    the string verified for its number / ruling
    (EXPECTED_DISPLAY below). Any deviation FAILS
    the gate -- the build stops; nothing is
    adjusted silently.
  GATE C (accounting): displayable lemmas 5,427
    -> 5,432 of 5,461; displayable tokens 137,512
    -> 137,519 of 137,554 (mnesteuomai carries
    three tokens; each of the other four carries
    exactly one).

Canonical hashes: the bridge hash (sha256 over
the 'lemma|strongs|route|status|votes_b|votes_c|
votes_d' lines of the whole gnts_lemma_strongs
table, rows sorted by lemma in Python -- identical
rule in SQLite and PG) and the pass-11 ruling
hash (sha256 over 'lemma|gloss|source' lines
sorted by lemma), identical across stores.
--export writes exactly the bridge lines to a
file, so the file's sha256 IS the canonical
bridge hash; --export-ruling does the same for
the ruling table.

Usage:
  python3 build_gnts_strongs_ruling_verse4.py --gates [db]
  python3 build_gnts_strongs_ruling_verse4.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_verse4.py --export <path> [db]
  python3 build_gnts_strongs_ruling_verse4.py --export-ruling <path> [db]
  python3 build_gnts_strongs_ruling_verse4.py --gates-pg
  python3 build_gnts_strongs_ruling_verse4.py --apply-pg
  python3 build_gnts_strongs_ruling_verse4.py --export-pg <path>
  python3 build_gnts_strongs_ruling_verse4.py --export-ruling-pg <path>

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
# Kit's verse-by-verse rulings, fourth batch,
# 2026-12-13; votes carried from each lemma's
# shipped review-CSV row.
RULINGS = [
    ('μνηστεύομαι', 'G3423', 0, 0, 2),
    ('μυέομαι', 'G3453', 0, 0, 1),
    ('νοσσός', 'G3502', 0, 0, 0),
    ('παρακαθέζομαι', 'G3869', 0, 0, 0),
    ('πορρώτερον', 'G4208', 0, 0, 0),
]
# (lemma, gloss, source) -- Kit's rendering
# rulings, 2026-12-13, held lemma-keyed in
# gnts_lemma_gloss_ruling (the pass-11 mechanism).
RULING_GLOSSES = [
    ('μνηστεύομαι', 'betrothed',
     "Kit ruling 2026-12-13: mnesteuomai rendered "
     "'betrothed' -- Kit's basis, verbatim: "
     "\"This word specifically refers to the "
     "marriage contract the year of separation\"; "
     "the machinery's LXX gloss 'engaged' "
     "undersells the binding contract and "
     "Dodson's 'I ask in marriage' is the wrong "
     "voice; number G3423"),
    ('μυέομαι', 'learned the secret',
     "Kit ruling 2026-12-13: myeomai rendered "
     "'learned the secret' -- Kit chose the "
     "mystery-initiation register (TBESG on "
     "Php.4:12: 'pass., I have learned the "
     "secret') over Dodson's 'I initiate, "
     "instruct'; number G3453"),
    ('νοσσός', 'young pigeons',
     "Kit ruling 2026-12-13: nossos rendered "
     "'young pigeons' -- Kit chose the "
     "verse-specified bird (Luk.2:24, nossos "
     "peristeron) over the LXX generic 'chick'; "
     "number G3502"),
]
# The six standing ruling rows (passes 11/13/15
# as corrected at pass 14), which must stand
# untouched before and after this pass.
PRE_RULING_ROWS = [
    ('κόπριον', 'dung',
     "Kit ruling 2026-12-13, revised the same "
     "day: koprion rendered 'dung' -- Kit: "
     "\"'Shit' is ambiguous. The verse is "
     "clearly talking about fertilizer\" "
     "(Luk.13:8, the vinedresser's manure); "
     "supersedes the earlier same-day pass-11 "
     "rendering 'shit'; the pass-11 number "
     "G2874 (kopria) stands unchanged"),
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
    ('θορυβάζω', 'hysteric',
     "Kit ruling 2026-12-13: thorybazo rendered "
     "'hysteric' (Kit's one-word ruling, "
     "Luk.10:41 -- Martha's worked-up fussing, "
     "not crowd noise); number G2350 shared "
     "with thorybeo, whose LXX gloss 'make "
     "noise; in an uproar' stands -- the ruling "
     "rides the lemma key so the twin does not "
     "move"),
    ('κυλισμός', 'wallowing',
     "Kit ruling 2026-12-13: kylismos rendered "
     "'wallowing' -- Kit: \"Just wallowing\", "
     "trimming Dodson's 'rolling, wallowing' "
     "for the number; number G2946 (kylisma)"),
]
# The exact display string the standing machinery
# (plus the three ruling rows) computes for each
# ruled lemma (verified from the stores before
# the build; GATE B asserts these).
EXPECTED_DISPLAY = {
    'μνηστεύομαι': 'betrothed',
    'μυέομαι': 'learned the secret',
    'νοσσός': 'young pigeons',
    'παρακαθέζομαι': 'sit beside',
    'πορρώτερον': 'farther, beyond',
}
# Named GATE A guards: lemmas whose pre-pass
# display must survive byte-identical -- the six
# standing ruling displays and the pass-11 guard.
NAMED_CHECKS = {
    'κόπριον': 'dung',
    'διόρθωμα': 'amelioration',
    'εὐπορέομαι': 'have means',
    'εὐρακύλων': 'an east-north-east wind',
    'θορυβάζω': 'hysteric',
    'κυλισμός': 'wallowing',
    'κοπρία': 'dung hill',
}
ROUTE = 'ruling_verse'
STATUS = 'ruling_verse'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_ROWS = 5427
EXPECTED_PRE_LEMMAS = 5427
EXPECTED_POST_LEMMAS = 5432
EXPECTED_PRE_TOKENS = 137512
EXPECTED_POST_TOKENS = 137519


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, vb, vc, vd)
            for lem, st, vb, vc, vd in RULINGS]


def expected_ruling_table():
    return sorted(PRE_RULING_ROWS + RULING_GLOSSES)


def check_preconditions(fetch, dialect):
    """Each ruling lemma must currently be
    UNASSIGNED (absent from gnts_lemma_strongs),
    each Strong's well-formed, and the ruling
    table must hold exactly the six standing
    rows. Returns the current bridge row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    for lem, st, _vb, _vc, _vd in RULINGS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
    rr = ruling_rows_of(fetch, dialect)
    assert rr == sorted(PRE_RULING_ROWS), \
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


def ruling_lines(rows):
    return [f'{lem}|{gloss}|{src}\n'
            for lem, gloss, src in sorted(rows)]


def run_gates(fetch, dialect, apply_changes):
    """apply_changes() performs the five bridge
    INSERTs and the three ruling INSERTs inside
    the caller's transaction. Returns 0 on ALL PASS."""
    n_pre = check_preconditions(fetch, dialect)
    assert n_pre == EXPECTED_PRE_ROWS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_ROWS}'
    tg = tbesg_of(fetch)
    pre, _b = display_map11(fetch, dialect, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    pre_named = {}
    for lem, exp in NAMED_CHECKS.items():
        got = pre.get(lem)
        pre_named[lem] = got
        assert got == exp, \
            f'named pre-check {lem}: {got!r} != {exp!r}'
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
    for lem, exp in NAMED_CHECKS.items():
        got = post.get(lem)
        mark = 'OK' if got == exp else 'DEVIATES'
        print(f'  named check {lem}: {pre_named[lem]!r} '
              f'-> {got!r} (expected {exp!r}) {mark}')
        if got != exp:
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
    print(f'sqlite apply: pass-16 ruling rows '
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


def export_ruling_sqlite(db_path, path):
    db = sqlite3.connect(f'file:{db_path}?mode=ro',
                         uri=True)
    fetch = sqlite_fetch(db)
    rows = ruling_rows_of(fetch, 'sqlite')
    lines = ruling_lines(rows)
    h = hashlib.sha256()
    for line in lines:
        h.update(line.encode('utf-8'))
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} ruling lines to '
          f'{path}; sha256 {h.hexdigest()}')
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
    print(f'PG apply: pass-16 ruling rows {len(back)}: '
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


def export_ruling_pg(path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    rows = ruling_rows_of(fetch, 'pg')
    lines = ruling_lines(rows)
    h = hashlib.sha256()
    for line in lines:
        h.update(line.encode('utf-8'))
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} ruling lines to '
          f'{path}; sha256 {h.hexdigest()}')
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
        return export_ruling_sqlite(
            args[2] if len(args) > 2 else default_db,
            args[1])
    if mode == '--gates-pg':
        return gates_pg()
    if mode == '--apply-pg':
        return apply_pg()
    if mode == '--export-pg':
        return export_pg(args[1])
    if mode == '--export-ruling-pg':
        return export_ruling_pg(args[1])
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
