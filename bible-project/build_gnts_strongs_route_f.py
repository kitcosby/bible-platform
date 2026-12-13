#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 10: Route F --
the one-edit variant rule (CR-009).

Kit adopted the rule 2026-12-13 (main chat: "Build
pass 9 and adopt the Group 3 rule"): a review lemma
with exactly one headword within one letter-edit
(edit distance 1, after the pass-6 Route E
normalization: NFD accent/breathing strip, case-fold,
final sigma unified) in TBESG union Dodson takes that
headword's Strong's number. The rule's application
set is Group 3 of the 2026-12-11 review grouping
(~/workspace/plat-verify/gnts-review-128.md): 69
lemmas, 135 tokens. One of the 69 (koum) was already
assigned by pass 9 (G2891 -- the same number the
Group 3 table names, via koumi), leaving 68 for this
pass.

The ASSIGNMENTS table below is NOT taken on trust:
at build time the builder re-runs the uniqueness
scan itself against the staged lexicon datasets
(TBESG SHA-256 and Dodson SHA-256 verified at load,
via the pass-6 loaders) and REFUSES unless, for
every lemma, the set of Strong's numbers carried by
ALL headwords at edit distance exactly 1 is exactly
the singleton {candidate}. (One disclosed case:
Boes has TWO distance-1 headwords -- bous in both
lexica and boos, Dodson's genitive form of the same
lexeme -- but both carry G1016 and nothing else, so
the candidate is unique even though the headword is
not; the builder asserts the Strong's-set condition,
which is the rule's substance, and this note records
the headword detail.)

Each assignment is inserted with route = 'F' and
status = 'route_f' (the next route letter after
pass 6's Route E, in the standing convention), with
the B/C/D vote projections of the lemma's shipped
(post-pass-9) review row.

Three of the 68 land on TBESG extended numbers with
no gloss in any house tier (aphthoria G6626, kemoo
G8007, koprion G8071). Following the pass-7
precedent, the builder also inserts those three
Strong's into strongs_gloss_fallback_tbesg from the
TBESG brief gloss (derived from the store's own
post-insert state at build time -- the set is
asserted to be exactly those three; gloss =
gloss_verbatim, corrected = 0; all three read in
full, no misspelling found: 'non-productivity',
'a muzzle', 'coriander'). Without the tier rows the
three lemmas would be assigned but blank. (Koprion's
display will read 'coriander': the one-edit rule
equates koprion with TBESG's korion G8071. That is
the adopted rule operating on a genuine
near-homograph; recorded here, not worked around.)

Gates (same discipline as passes 5-9; --gates runs
them inside a transaction that is ROLLED BACK):

  GATE A (no regression): every lemma displayable
    before the pass keeps a byte-identical displayed
    gloss after it -- ZERO changes, no exceptions
    (this pass has no ruled display change; the
    display replication includes the pass-9 dual and
    phrase steps).
  GATE B (the gain): exactly the 68 rule lemmas gain
    a gloss; no others.
  GATE C (accounting): displayable lemmas 5,344 ->
    5,412 of 5,461; displayable tokens 137,348 ->
    137,482 of 137,554.

Canonical hashes: the bridge hash of passes 1-9
(sha256 over 'lemma|strongs|route|status|votes_b|
votes_c|votes_d' lines sorted by lemma) and the
pass-7 tier hash (sha256 over 'strongs|gloss|
gloss_verbatim|corrected|source' lines in
Strong's-number order), identical across stores.

Usage:
  python3 build_gnts_strongs_route_f.py --gates [db] [tbesg] [dodson]
  python3 build_gnts_strongs_route_f.py --apply-sqlite [db] [tbesg] [dodson]
  python3 build_gnts_strongs_route_f.py --export <path> [db]
  python3 build_gnts_strongs_route_f.py --gates-pg [tbesg] [dodson]
  python3 build_gnts_strongs_route_f.py --apply-pg [tbesg] [dodson]
  python3 build_gnts_strongs_route_f.py --export-pg <path>

Default sqlite db: the bible_v2.db next to this
script. Default lexica: the sourcing pass's staged
copies (checksums verified before use); the Dodson
default is the repo copy shipped in PR #44, next to
this script. PG modes run on the Lampy host
(psycopg2, dbname 'bible', host '/tmp', user
'postgres'), as in the earlier builders.
"""
import csv
import hashlib
import os
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_gnts_strongs_bridge import (
    load_dodson_headwords, load_tbesg, norm_headword)
from build_strongs_gloss_fallback_tbesg import (
    canonical_hash as tier_hash, load_tbesg_glosses)
from build_gnts_strongs_ruling_phrase import display_map9

DEFAULT_TBESG = os.path.expanduser(
    '~/workspace/plat-verify/lexicon-gap/tbesg/TBESG.txt')
_HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DODSON = os.path.join(_HERE, 'dodson.csv')
REVIEW_CSV = os.path.join(_HERE, 'gnts_strongs_review.csv')
TBESG_SOURCE = 'TBESG (STEP Bible, Tyndale House, CC BY 4.0)'
ROUTE = 'F'
STATUS = 'route_f'
EXPECTED_PRE_LEMMAS = 5344
EXPECTED_POST_LEMMAS = 5412
EXPECTED_PRE_TOKENS = 137348
EXPECTED_POST_TOKENS = 137482
EXPECTED_TIER_ADD = {'G6626', 'G8007', 'G8071'}

# (lemma, candidate Strong's) -- Group 3 of the
# 2026-12-11 grouping, minus koum (assigned by
# pass 9). Every pair is re-verified by the
# builder's own scan before anything is written.
ASSIGNMENTS = [
    ('τεσσεράκοντα', 'G5062'), ('Σαμαρίτης', 'G4541'),
    ('ἐραυνάω', 'G2045'), ('Μαθθαῖος', 'G3156'),
    ('εἰδωλολατρία', 'G1495'), ('λεγιών', 'G3003'),
    ('προσωπολημψία', 'G4382'), ('τετραάρχης', 'G5076'),
    ('τετρααρχέω', 'G5075'), ('ἀνεπίλημπτος', 'G423'),
    ('Ἐλιακίμ', 'G1662'), ('Βηθσαϊδάν', 'G966'),
    ('Βόες', 'G1016'), ('Γεθσημανί', 'G1068'),
    ('Σαμαρῖτις', 'G4542'), ('λογεία', 'G3048'),
    ('τεσσερακονταετής', 'G5063'), ('χρεοφειλέτης', 'G5533'),
    ('Ἀχίμ', 'G885'), ('ἐπαρχεία', 'G1885'),
    ('ὀφθαλμοδουλία', 'G3787'), ('Βαριωνᾶ', 'G920'),
    ('Βοανηργές', 'G993'), ('Μεννά', 'G3131'),
    ('Ναθάμ', 'G3481'), ('Στοϊκός', 'G4770'),
    ('βατταλογέω', 'G945'), ('δανιστής', 'G1157'),
    ('εὐπάρεδρον', 'G2145'), ('κακοπαθία', 'G2552'),
    ('καυστηριάζω', 'G2743'), ('κεφαλιόω', 'G2775'),
    ('κημόω', 'G8007'), ('κόπριον', 'G8071'),
    ('μασάομαι', 'G3145'), ('μετάλημψις', 'G3336'),
    ('μητρολῴας', 'G3389'), ('πανοικεί', 'G3832'),
    ('περιρήγνυμι', 'G4048'), ('προσωπολήμπτης', 'G4381'),
    ('προσωπολημπτέω', 'G4380'), ('πρόσλημψις', 'G4356'),
    ('πτηνόν', 'G4421'), ('σάπφιρος', 'G4552'),
    ('σιρικός', 'G4596'), ('σφυδρόν', 'G4974'),
    ('τρίτον', 'G5154'), ('χρήσιμον', 'G5539'),
    ('ἀγαθουργέω', 'G14'), ('ἀνάλημψις', 'G354'),
    ('ἀνεξεραύνητος', 'G419'), ('ἀντίλημψις', 'G484'),
    ('ἀντιπέρα', 'G495'), ('ἀπροσωπολήμπτως', 'G678'),
    ('ἀφθορία', 'G6626'), ('Ἁκελδαμάχ', 'G184'),
    ('ἐθελοθρησκία', 'G1479'), ('ἐνδώμησις', 'G1739'),
    ('ἐνορκίζω', 'G1844'), ('ἐξεραυνάω', 'G1830'),
    ('ἐπικέλλω', 'G2027'), ('ἐπιράπτω', 'G1976'),
    ('Ἐλισαῖος', 'G1666'), ('Ἐλμαδάμ', 'G1678'),
    ('Ἑμμώρ', 'G1697'), ('Ἰάρετ', 'G2391'),
    ('Ἰανναί', 'G2388'), ('Ἰσσαχάρ', 'G2466'),
]


def _variants1(s, alphabet):
    out = set()
    for i in range(len(s)):
        out.add(s[:i] + s[i + 1:])
        for c in alphabet:
            if c != s[i]:
                out.add(s[:i] + c + s[i + 1:])
    for i in range(len(s) + 1):
        for c in alphabet:
            out.add(s[:i] + c + s[i:])
    return out


def verify_scan(tbesg_path, dodson_path):
    """Re-run the uniqueness scan: for each assignment
    lemma, the Strong's set over ALL distance-1
    headwords in TBESG union Dodson must be exactly
    {candidate}, and the lemma's own normalized form
    must not be an exact headword for a different
    number. Returns the union headword map."""
    e_t, _n1 = load_tbesg(tbesg_path)
    e_d, _n2 = load_dodson_headwords(dodson_path)
    union = {}
    for m in (e_t, e_d):
        for k, v in m.items():
            union.setdefault(k, set()).update(v)
    alphabet = set()
    for k in union:
        alphabet.update(k)
    for lem, cand in ASSIGNMENTS:
        norm = norm_headword(lem)
        exact = union.get(norm, set())
        assert exact <= {cand}, \
            f'{lem}: exact headword maps to {sorted(exact)}'
        found = set()
        for v in _variants1(norm, alphabet):
            if v in union:
                found.update(union[v])
        assert found == {cand}, \
            f'{lem}: distance-1 Strongs {sorted(found)} != {{{cand}}}'
    print(f'scan verified: {len(ASSIGNMENTS)} lemmas, each '
          f'uniquely -> its candidate')
    return union


def review_votes():
    votes = {}
    with open(REVIEW_CSV, encoding='utf-8') as f:
        for row in csv.DictReader(f):
            votes[row['lemma']] = (int(row['votes_b']),
                                   int(row['votes_c']),
                                   int(row['votes_d']))
    return votes


def assignment_rows():
    votes = review_votes()
    rows = []
    for lem, cand in ASSIGNMENTS:
        assert lem in votes, f'{lem} not in review CSV'
        vb, vc, vd = votes[lem]
        rows.append((lem, cand, ROUTE, STATUS, vb, vc, vd))
    return rows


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


def check_preconditions(fetch):
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    for lem, cand in ASSIGNMENTS:
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
    used = {r[0] for r in fetch(
        'SELECT DISTINCT strongs FROM gnts_lemma_strongs')}
    assert not (EXPECTED_TIER_ADD & used), \
        f'tier-add Strongs already in use: {EXPECTED_TIER_ADD & used}'
    tier_have = {r[0] for r in fetch(
        'SELECT strongs FROM strongs_gloss_fallback_tbesg')}
    assert not (EXPECTED_TIER_ADD & tier_have)
    return len(have)


def derive_tier_rows(fetch, tbesg_path):
    """After the bridge inserts (same transaction):
    the newly assigned lemmas still displaying blank
    whose Strong's the TBESG dataset glosses. Asserts
    the Strong's set is exactly EXPECTED_TIER_ADD and
    returns the tier rows."""
    tg = tbesg_of(fetch)
    disp, _b = display_map9(fetch, _dialect[0], tg)
    new_lems = [lem for lem, _c in ASSIGNMENTS]
    blank = sorted(lem for lem in new_lems if lem not in disp)
    bridge = {r[0]: r[1] for r in fetch(
        'SELECT lemma, strongs FROM gnts_lemma_strongs')}
    strongs = sorted({bridge[lem] for lem in blank})
    assert set(strongs) == EXPECTED_TIER_ADD, \
        f'blank-new Strongs {strongs} != {sorted(EXPECTED_TIER_ADD)}'
    glosses = load_tbesg_glosses(tbesg_path)
    rows = []
    for st in strongs:
        g = glosses.get(st)
        assert g and g.strip(), f'no TBESG gloss for {st}'
        rows.append((st, g, g, 0, TBESG_SOURCE))
    print(f'tier additions derived: '
          f'{[(r[0], r[1]) for r in rows]}')
    return rows


_dialect = ['sqlite']


def run_gates(fetch, dialect, insert_bridge, insert_tier,
              tbesg_path, dodson_path):
    _dialect[0] = dialect
    n_pre = check_preconditions(fetch)
    assert n_pre == EXPECTED_PRE_LEMMAS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_LEMMAS}'
    verify_scan(tbesg_path, dodson_path)
    tg = tbesg_of(fetch)
    pre, _b = display_map9(fetch, dialect, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    insert_bridge()
    tier_rows = derive_tier_rows(fetch, tbesg_path)
    insert_tier(tier_rows)
    tg2 = tbesg_of(fetch)
    post, _b2 = display_map9(fetch, dialect, tg2)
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
    want = sorted(lem for lem, _c in ASSIGNMENTS)
    print(f'GATE B (the gain): targets {len(want)}; '
          f'gained {len(gained)}; exact match: '
          f'{gained == want}')
    if gained != want:
        ok = False
        print(f'  missing: {sorted(set(want) - set(gained))}')
        print(f'  extra: {sorted(set(gained) - set(want))}')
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


def gates_sqlite(db_path, tbesg_path, dodson_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    rows = assignment_rows()
    def insert_bridge():
        db.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(?,?,?,?,?,?,?)', rows)
    def insert_tier(trows):
        db.executemany(
            'INSERT INTO strongs_gloss_fallback_tbesg '
            'VALUES (?,?,?,?,?)', trows)
    try:
        rc = run_gates(fetch, 'sqlite', insert_bridge,
                       insert_tier, tbesg_path, dodson_path)
    finally:
        db.rollback()
        db.close()
    return rc


def apply_sqlite(db_path, tbesg_path, dodson_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    _dialect[0] = 'sqlite'
    check_preconditions(fetch)
    verify_scan(tbesg_path, dodson_path)
    rows = assignment_rows()
    db.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES '
        '(?,?,?,?,?,?,?)', rows)
    trows = derive_tier_rows(fetch, tbesg_path)
    db.executemany(
        'INSERT INTO strongs_gloss_fallback_tbesg VALUES '
        '(?,?,?,?,?)', trows)
    db.commit()
    back = fetch('SELECT lemma, strongs, route, status, '
                 'votes_b, votes_c, votes_d FROM '
                 "gnts_lemma_strongs WHERE route = 'F'")
    print(f'sqlite apply: route_f rows {len(back)}')
    assert sorted(back) == sorted(rows), 'read-back mismatch'
    tback = tier_rows_of(fetch)
    print(f'tier rows now {len(tback)}; tier hash '
          f'{tier_hash(tback)}')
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


def gates_pg(tbesg_path, dodson_path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    rows = assignment_rows()
    def insert_bridge():
        cur.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(%s,%s,%s,%s,%s,%s,%s)', rows)
    def insert_tier(trows):
        cur.executemany(
            'INSERT INTO strongs_gloss_fallback_tbesg '
            'VALUES (%s,%s,%s,%s,%s)', trows)
    try:
        rc = run_gates(fetch, 'pg', insert_bridge,
                       insert_tier, tbesg_path, dodson_path)
    finally:
        con.rollback()
        con.close()
    return rc


def apply_pg(tbesg_path, dodson_path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    _dialect[0] = 'pg'
    check_preconditions(fetch)
    verify_scan(tbesg_path, dodson_path)
    rows = assignment_rows()
    cur.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES '
        '(%s,%s,%s,%s,%s,%s,%s)', rows)
    trows = derive_tier_rows(fetch, tbesg_path)
    cur.executemany(
        'INSERT INTO strongs_gloss_fallback_tbesg VALUES '
        '(%s,%s,%s,%s,%s)', trows)
    con.commit()
    cur.execute('SELECT lemma, strongs, route, status, '
                'votes_b, votes_c, votes_d FROM '
                "gnts_lemma_strongs WHERE route = 'F'")
    back = cur.fetchall()
    print(f'PG apply: route_f rows {len(back)}')
    assert sorted(back) == sorted(rows), 'read-back mismatch'
    tback = tier_rows_of(fetch)
    print(f'tier rows now {len(tback)}; tier hash '
          f'{tier_hash(tback)}')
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
    tb = args[2] if len(args) > 2 else DEFAULT_TBESG
    dd = args[3] if len(args) > 3 else DEFAULT_DODSON
    if mode == '--gates':
        return gates_sqlite(args[1] if len(args) > 1
                            else default_db, tb, dd)
    if mode == '--apply-sqlite':
        return apply_sqlite(args[1] if len(args) > 1
                            else default_db, tb, dd)
    if mode == '--export':
        return export_sqlite(args[2] if len(args) > 2
                             else default_db, args[1])
    if mode == '--gates-pg':
        return gates_pg(args[1] if len(args) > 1
                        else DEFAULT_TBESG,
                        args[2] if len(args) > 2
                        else DEFAULT_DODSON)
    if mode == '--apply-pg':
        return apply_pg(args[1] if len(args) > 1
                        else DEFAULT_TBESG,
                        args[2] if len(args) > 2
                        else DEFAULT_DODSON)
    if mode == '--export-pg':
        return export_pg(args[1])
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
