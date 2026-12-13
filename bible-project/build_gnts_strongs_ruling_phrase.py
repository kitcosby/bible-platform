#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 9: Kit's phrase-
completion ruling + the epistasis dual gloss (CR-009).

Kit approved this pass 2026-12-13 (main chat: "Build
pass 9 and adopt the Group 3 rule"), on the proposal in
~/workspace/plat-verify/pass9-proposal.md. Two rulings
combine here.

PART 1 -- phrase completion (5 assignments). Kit's
observation (2026-12-11): the Aramaic interjections
travel in fixed phrases and the bridge stranded phrase
mates -- when part of a fixed interjection phrase is
translated, the whole phrase gets completed. Each
number is determined by the phrase, not invented: it is
the lexicon headword for the phrase partner, or the
Route D vote.

    lema      -> G2982  (cry from the cross, Mt 27:46 /
                         Mk 15:34; variant spelling of
                         lama; eli, eloi, sabachthani
                         already assigned)
    koum      -> G2891  (Talitha cumi, Mk 5:41; koumi;
                         talitha already G5008)
    marana    -> G3134  (Maranatha, 1 Cor 16:22; the
                         lexica enter maran atha as ONE
                         headword; the text splits it)
    tha       -> G3134  (same headword, shared number)
    korbanas  -> G2878  (Corban, Mt 27:6; Route D votes
                         G2878, 2 votes; Korban already
                         G2878)

(Greek lemmas above are transliterated in this docstring
only to keep it ASCII; the ASSIGNMENTS table below
carries the exact Unicode forms from gnts_words.
lemma_source.)

The five carry route = status = 'ruling_phrase' (the
assignment rests on Kit's ruling, not on an algorithmic
route -- the pass-8 self-mirroring convention), with
the B/C/D vote projections of their shipped review
rows (0/0/0 except korbanas, whose Route D winner is
G2878 with 2 votes: 0/0/2).

PART 2 -- the epistasis homograph (1 assignment + a
dual-gloss pair). Kit (2026-12-11): if the word truly
conveys both meanings, hyphenate. Verified: it does,
one verse each -- Acts 24:12 the gathering sense
(G1999), 2 Cor 11:28 the pressure sense (G20447). The
bridge takes G1999 as primary (Dodson, per Kit's
Group 1 authority ruling), route = status =
'ruling_homograph', votes 0/0/0 (its review row). The
second sense is carried by a NEW table,

    strongs_gloss_dual(strongs TEXT PRIMARY KEY,
        gloss_primary TEXT, strongs_secondary TEXT,
        gloss_secondary TEXT, source TEXT)

holding ONE row: G1999 | 'a gathering, concourse,
tumult' | G20447 | 'superintendence, attention'. Both
sense texts are read from the lexica at build time and
ASSERTED: the primary is Dodson's gloss_brief for
G1999 in the store's own strongs_gloss_fallback; the
secondary is the pair of bold glosses in sense 2 of
the TBESG G20447 entry (Abbott-Smith text: "2.
superintendence, attention ... : 2Co.11.28"). If a
source ever differs, the build refuses. The app
displays, for a lemma whose Strong's carries a dual
row, gloss_primary + ' - ' + gloss_secondary INSTEAD
of the machinery gloss -- the machinery's LXX gloss
for G1999 ('awareness; insurrection') is the LXX's
usage of the word, not either NT sense Kit ruled on;
the dual row is the ruled display. Any future
homograph can reuse the mechanism by adding a row.

DISPLAY RULE -- the interjection phrases (Kit's
ruling, 2026-12-13). The contemporary-usage pilot
(~/workspace/plat-verify/gnts-interjections-
contemporary.md) established that modern versions
never print a flat gloss alone for these cries; Kit
ruled the display form: translation followed by a
parenthetical explanation carrying the original. A
NEW table,

    gnts_phrase_display(lemma TEXT PRIMARY KEY,
        display TEXT, source TEXT)

carries the ruled display string for every member
lemma of the four phrases (the five Part 1 lemmas
plus their already-assigned partners eli, eloi,
sabachthani, talitha, Korban). The app displays the
phrase string for a member lemma INSTEAD of its
per-lemma gloss -- the phrase is the display unit,
exactly as the Gospels themselves print it
(transliteration with the interpretation riding
beside). The four strings are Kit's ruled examples,
verbatim:

    cry:      'My God, my God, why have you forsaken
              me? (Eli, Eli, lema sabachthani)'
    talitha:  'Little girl, arise (talitha cumi)'
    maranatha:'Our Lord, come! (maranatha)'
    corban:   'a gift devoted to God (corban)'

Gates (same discipline as passes 5-8; --gates runs
them inside a transaction that is ROLLED BACK):

  GATE A (no unintended regression): every lemma
    displayable before the pass keeps a byte-identical
    displayed gloss after it, EXCEPT the five phrase
    partners whose display Kit's display ruling
    deliberately redefines -- each of those must change
    to exactly its ruled phrase string, and no other
    lemma may change.
  GATE B (the gain): exactly the six ruled lemmas gain
    a gloss; the five phrase lemmas display their ruled
    phrase strings and epistasis displays the dual
    string 'a gathering, concourse, tumult -
    superintendence, attention'.
  GATE C (accounting): displayable lemmas 5,338 ->
    5,344 of 5,461; displayable tokens 137,340 ->
    137,348 of 137,554.

Canonical table hash: sha256 over the
'lemma|strongs|route|status|votes_b|votes_c|votes_d'
lines of gnts_lemma_strongs, rows sorted by lemma in
Python (identical rule in SQLite and PG). --export
writes exactly those lines, so the file's sha256 IS
the canonical hash. The two new tables have their own
canonical hashes (see dual_hash / phrase_hash).

App: _gnts_bridge_gloss gains two steps after the
pass-6 name-meaning append, each degrading to the
pass-8 behaviour when its table is missing: the dual
step (a dual row replaces the lemma's gloss with the
joined pair), then the phrase step (a phrase row
replaces the lemma's gloss with the phrase string).
display_map9 below replicates the post-pass-9 app
exactly and is what the gates check.

Usage:
  python3 build_gnts_strongs_ruling_phrase.py --gates [db] [tbesg]
  python3 build_gnts_strongs_ruling_phrase.py --apply-sqlite [db] [tbesg]
  python3 build_gnts_strongs_ruling_phrase.py --export <path> [db]
  python3 build_gnts_strongs_ruling_phrase.py --gates-pg [tbesg]
  python3 build_gnts_strongs_ruling_phrase.py --apply-pg [tbesg]
  python3 build_gnts_strongs_ruling_phrase.py --export-pg <path>

Default sqlite db: the bible_v2.db next to this script.
Default TBESG: the sourcing pass's staged copy (its
SHA-256 is verified before use). PG modes run on the
Lampy host (psycopg2, dbname 'bible', host '/tmp',
user 'postgres'), as in the pass-5/6/7/8 builders.
"""
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_strongs_gloss_fallback_tbesg import display_map

TBESG_SHA256 = ('734a5b64a1152f67604bf09d32f15c0ba537151961752fcf'
                '168087b41b4d93ea')
DEFAULT_TBESG = os.path.expanduser(
    '~/workspace/plat-verify/lexicon-gap/tbesg/TBESG.txt')

# (lemma, Strong's, route, status, votes_b, votes_c, votes_d)
# -- Kit's rulings, 2026-12-11/13. Votes are the shipped
# review rows' B/C/D projections.
ASSIGNMENTS = [
    ('λεμά', 'G2982', 'ruling_phrase', 'ruling_phrase', 0, 0, 0),
    ('κουμ', 'G2891', 'ruling_phrase', 'ruling_phrase', 0, 0, 0),
    ('μαράνα', 'G3134', 'ruling_phrase', 'ruling_phrase', 0, 0, 0),
    ('θά', 'G3134', 'ruling_phrase', 'ruling_phrase', 0, 0, 0),
    ('κορβανᾶς', 'G2878', 'ruling_phrase', 'ruling_phrase', 0, 0, 2),
    ('ἐπίστασις', 'G1999', 'ruling_homograph', 'ruling_homograph', 0, 0, 0),
]
PHRASE_LEMMAS = ['λεμά', 'κουμ', 'μαράνα', 'θά', 'κορβανᾶς']
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_LEMMAS = 5338
EXPECTED_POST_LEMMAS = 5344
EXPECTED_PRE_TOKENS = 137340
EXPECTED_POST_TOKENS = 137348

DUAL_PRIMARY = 'G1999'
DUAL_SECONDARY = 'G20447'
DUAL_PRIMARY_GLOSS = 'a gathering, concourse, tumult'
DUAL_SECONDARY_GLOSS = 'superintendence, attention'
DUAL_SOURCE = ("Dodson G1999 brief (public domain); TBESG "
               "G20447 sense 2, Abbott-Smith text (STEP "
               "Bible, CC BY 4.0)")
DUAL_DISPLAY = DUAL_PRIMARY_GLOSS + ' - ' + DUAL_SECONDARY_GLOSS

PHRASE_SOURCE = ("Kit ruling 2026-12-13: interjection phrases "
                 "display as translation + parenthetical original")
CRY = ('My God, my God, why have you forsaken me? '
       '(Eli, Eli, lema sabachthani)')
TALITHA = 'Little girl, arise (talitha cumi)'
MARANATHA = 'Our Lord, come! (maranatha)'
CORBAN = 'a gift devoted to God (corban)'
# lemma -> ruled phrase display (Kit's examples, verbatim).
PHRASE_DISPLAY = {
    'ἠλί': CRY, 'ἐλωΐ': CRY, 'λεμά': CRY, 'σαβαχθάνι': CRY,
    'ταλιθα': TALITHA, 'κουμ': TALITHA,
    'μαράνα': MARANATHA, 'θά': MARANATHA,
    'Κορβᾶν': CORBAN, 'κορβανᾶς': CORBAN,
}
# The already-displayable partners whose display the
# ruling deliberately redefines (GATE A's ruled set).
PHRASE_PARTNERS = ['ἠλί', 'ἐλωΐ', 'σαβαχθάνι', 'ταλιθα', 'Κορβᾶν']


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def derive_dual_row(fetch, tbesg_path):
    """The strongs_gloss_dual row, derived from source
    and asserted: primary = Dodson gloss_brief for
    G1999 in the store's strongs_gloss_fallback;
    secondary = the bold glosses of sense 2 in the
    TBESG G20447 entry body."""
    fb = {s: b for s, b, _l in fetch(
        'SELECT strongs, gloss_brief, gloss_long FROM '
        'strongs_gloss_fallback')}
    primary = fb.get(DUAL_PRIMARY)
    assert primary == DUAL_PRIMARY_GLOSS, \
        f'Dodson brief for {DUAL_PRIMARY}: {primary!r}'
    got = _sha256_file(tbesg_path)
    assert got == TBESG_SHA256, f'TBESG checksum mismatch: {got}'
    entry = None
    with open(tbesg_path, encoding='utf-8-sig') as f:
        for line in f:
            if line.startswith(DUAL_SECONDARY + '\t'):
                parts = line.rstrip('\n').split('\t')
                if len(parts) >= 8:
                    entry = parts[7]
                break
    assert entry, f'no TBESG entry for {DUAL_SECONDARY}'
    seg = entry.split('__2.', 1)[1]
    seg = seg.split('(', 1)[0]
    bolds = re.findall(r'<b>(.*?)</b>', seg)
    secondary = ', '.join(b.strip() for b in bolds)
    assert secondary == DUAL_SECONDARY_GLOSS, \
        f'TBESG {DUAL_SECONDARY} sense 2: {secondary!r}'
    return (DUAL_PRIMARY, primary, DUAL_SECONDARY, secondary,
            DUAL_SOURCE)


def phrase_rows():
    return [(lem, PHRASE_DISPLAY[lem], PHRASE_SOURCE)
            for lem in sorted(PHRASE_DISPLAY)]


def has_table(fetch, dialect, name):
    if dialect == 'pg':
        rows = fetch("SELECT table_name FROM "
                     "information_schema.tables WHERE "
                     f"table_name = '{name}'")
    else:
        rows = fetch("SELECT name FROM sqlite_master WHERE "
                     f"type = 'table' AND name = '{name}'")
    return bool(rows)


def display_map9(fetch, dialect, tbesg_of=None):
    """Replicate the post-pass-9 _gnts_bridge_gloss
    exactly: the pass-7 display_map (LXX -> Dodson ->
    TBESG tier, name-meaning append), then the dual
    step, then the phrase step. Missing dual/phrase
    tables degrade to empty (the app's behaviour)."""
    out, bridge = display_map(fetch, tbesg_of)
    if has_table(fetch, dialect, 'strongs_gloss_dual'):
        dual_of = {}
        for s, gp, gs in fetch(
                'SELECT strongs, gloss_primary, '
                'gloss_secondary FROM strongs_gloss_dual'):
            if gp and gs:
                dual_of[s] = (gp, gs)
        for lem, st in bridge:
            d = dual_of.get(st)
            if d:
                out[lem] = d[0] + ' - ' + d[1]
    if has_table(fetch, dialect, 'gnts_phrase_display'):
        phrase_of = {}
        for lem, disp in fetch(
                'SELECT lemma, display FROM '
                'gnts_phrase_display'):
            if disp:
                phrase_of[lem] = disp
        for lem, st in bridge:
            pd = phrase_of.get(lem)
            if pd:
                out[lem] = pd
    return out, bridge


def dual_hash(rows):
    h = hashlib.sha256()
    for s, gp, ss, gs, src in sorted(rows):
        h.update(f'{s}|{gp}|{ss}|{gs}|{src}\n'.encode('utf-8'))
    return h.hexdigest()


def phrase_hash(rows):
    h = hashlib.sha256()
    for lem, disp, src in sorted(rows):
        h.update(f'{lem}|{disp}|{src}\n'.encode('utf-8'))
    return h.hexdigest()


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


def check_preconditions(fetch, dialect):
    """Each ruled lemma must currently be UNASSIGNED and
    the two new tables must not already exist. Returns
    the current bridge row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    for lem, st, _r, _s, _vb, _vc, _vd in ASSIGNMENTS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
    for lem in PHRASE_DISPLAY:
        if lem not in [a[0] for a in ASSIGNMENTS]:
            assert lem in have, f'phrase partner {lem} not assigned'
    assert not has_table(fetch, dialect, 'strongs_gloss_dual')
    assert not has_table(fetch, dialect, 'gnts_phrase_display')
    return len(have)


def tbesg_of(fetch):
    try:
        rows = fetch('SELECT strongs, gloss FROM '
                     'strongs_gloss_fallback_tbesg')
    except Exception:
        return None
    return {s: g for s, g in rows if g}


def run_gates(fetch, dialect, insert, tbesg_path):
    """insert() performs the bridge INSERTs and creates
    + populates the two new tables inside the caller's
    transaction. Returns 0 on ALL PASS."""
    n_pre = check_preconditions(fetch, dialect)
    assert n_pre == EXPECTED_PRE_LEMMAS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_LEMMAS}'
    dual_row = derive_dual_row(fetch, tbesg_path)
    tg = tbesg_of(fetch)
    pre, _b = display_map9(fetch, dialect, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    insert(dual_row)
    post, _b2 = display_map9(fetch, dialect, tg)
    ok = True
    # GATE A: the only permitted changes among
    # previously displayable lemmas are the five phrase
    # partners, each to exactly its ruled string.
    changed = sorted(l for l in pre if post.get(l) != pre[l])
    want_changed = sorted(PHRASE_PARTNERS)
    print(f'GATE A (no unintended regression): {len(pre)} '
          f'lemmas displayable pre; changed: {len(changed)} '
          f'(want exactly the {len(want_changed)} ruled '
          f'partners: {changed == want_changed})')
    for l in changed:
        print(f'  CHANGED {l}: {pre[l]!r} -> {post.get(l)!r}')
        if l not in PHRASE_PARTNERS or \
                post.get(l) != PHRASE_DISPLAY[l]:
            ok = False
    if changed != want_changed:
        ok = False
    # GATE B: exactly the six ruled lemmas gain a gloss,
    # with the ruled displays.
    gained = sorted(set(post) - set(pre))
    want = sorted(a[0] for a in ASSIGNMENTS)
    print(f'GATE B (the gain): targets {len(want)}; '
          f'gained {len(gained)}; exact match: '
          f'{gained == want}')
    if gained != want:
        ok = False
        print(f'  missing: {sorted(set(want) - set(gained))}')
        print(f'  extra: {sorted(set(gained) - set(want))}')
    for lem in want:
        want_disp = DUAL_DISPLAY if lem == 'ἐπίστασις' \
            else PHRASE_DISPLAY[lem]
        mark = 'OK' if post.get(lem) == want_disp else 'WRONG'
        print(f'  {lem}: {post.get(lem)!r} [{mark}]')
        if post.get(lem) != want_disp:
            ok = False
    # GATE C: accounting.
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


def _insert_sqlite(db, dual_row):
    def insert(dr):
        db.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(?,?,?,?,?,?,?)', ASSIGNMENTS)
        db.execute('CREATE TABLE strongs_gloss_dual ('
                   'strongs TEXT PRIMARY KEY, '
                   'gloss_primary TEXT, '
                   'strongs_secondary TEXT, '
                   'gloss_secondary TEXT, source TEXT)')
        db.execute('INSERT INTO strongs_gloss_dual VALUES '
                   '(?,?,?,?,?)', dr)
        db.execute('CREATE TABLE gnts_phrase_display ('
                   'lemma TEXT PRIMARY KEY, display TEXT, '
                   'source TEXT)')
        db.executemany('INSERT INTO gnts_phrase_display '
                       'VALUES (?,?,?)', phrase_rows())
    return insert


def gates_sqlite(db_path, tbesg_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    try:
        rc = run_gates(fetch, 'sqlite',
                       _insert_sqlite(db, None), tbesg_path)
    finally:
        db.rollback()
        db.close()
    return rc


def apply_sqlite(db_path, tbesg_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    check_preconditions(fetch, 'sqlite')
    dual_row = derive_dual_row(fetch, tbesg_path)
    _insert_sqlite(db, None)(dual_row)
    db.commit()
    back = fetch('SELECT lemma, strongs, route, status, '
                 'votes_b, votes_c, votes_d FROM '
                 'gnts_lemma_strongs WHERE route IN '
                 "('ruling_phrase', 'ruling_homograph')")
    print(f'sqlite apply: ruled rows {len(back)}')
    assert sorted(back) == sorted(ASSIGNMENTS), back
    drows = fetch('SELECT strongs, gloss_primary, '
                  'strongs_secondary, gloss_secondary, '
                  'source FROM strongs_gloss_dual')
    prows = fetch('SELECT lemma, display, source FROM '
                  'gnts_phrase_display')
    print(f'dual rows {len(drows)} hash {dual_hash(drows)}; '
          f'phrase rows {len(prows)} hash {phrase_hash(prows)}')
    assert drows == [dual_row], drows
    assert sorted(prows) == phrase_rows(), prows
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


def _insert_pg(cur):
    def insert(dr):
        cur.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(%s,%s,%s,%s,%s,%s,%s)', ASSIGNMENTS)
        cur.execute('CREATE TABLE strongs_gloss_dual ('
                    'strongs TEXT PRIMARY KEY, '
                    'gloss_primary TEXT, '
                    'strongs_secondary TEXT, '
                    'gloss_secondary TEXT, source TEXT)')
        cur.execute('INSERT INTO strongs_gloss_dual '
                    'VALUES (%s,%s,%s,%s,%s)', dr)
        cur.execute('CREATE TABLE gnts_phrase_display ('
                    'lemma TEXT PRIMARY KEY, display TEXT, '
                    'source TEXT)')
        cur.executemany('INSERT INTO gnts_phrase_display '
                        'VALUES (%s,%s,%s)', phrase_rows())
    return insert


def gates_pg(tbesg_path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    try:
        rc = run_gates(fetch, 'pg', _insert_pg(cur),
                       tbesg_path)
    finally:
        con.rollback()
        con.close()
    return rc


def apply_pg(tbesg_path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    check_preconditions(fetch, 'pg')
    dual_row = derive_dual_row(fetch, tbesg_path)
    _insert_pg(cur)(dual_row)
    con.commit()
    cur.execute('SELECT lemma, strongs, route, status, '
                'votes_b, votes_c, votes_d FROM '
                'gnts_lemma_strongs WHERE route IN '
                "('ruling_phrase', 'ruling_homograph')")
    back = cur.fetchall()
    print(f'PG apply: ruled rows {len(back)}')
    assert sorted(back) == sorted(ASSIGNMENTS), back
    drows = fetch('SELECT strongs, gloss_primary, '
                  'strongs_secondary, gloss_secondary, '
                  'source FROM strongs_gloss_dual')
    prows = fetch('SELECT lemma, display, source FROM '
                  'gnts_phrase_display')
    print(f'dual rows {len(drows)} hash {dual_hash(drows)}; '
          f'phrase rows {len(prows)} hash {phrase_hash(prows)}')
    assert drows == [dual_row], drows
    assert sorted(prows) == phrase_rows(), prows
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
        return gates_sqlite(
            args[1] if len(args) > 1 else default_db,
            args[2] if len(args) > 2 else DEFAULT_TBESG)
    if mode == '--apply-sqlite':
        return apply_sqlite(
            args[1] if len(args) > 1 else default_db,
            args[2] if len(args) > 2 else DEFAULT_TBESG)
    if mode == '--export':
        return export_sqlite(args[2] if len(args) > 2
                             else default_db, args[1])
    if mode == '--gates-pg':
        return gates_pg(args[1] if len(args) > 1
                        else DEFAULT_TBESG)
    if mode == '--apply-pg':
        return apply_pg(args[1] if len(args) > 1
                        else DEFAULT_TBESG)
    if mode == '--export-pg':
        return export_pg(args[1])
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
