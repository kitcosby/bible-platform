#!/usr/bin/env python3
"""Strong's gloss fallback, TBESG tier (CR-009 pass 7, Kit
approved 2026-12-11, with typo corrections).

Problem: after passes 1-6, 79 assigned lemmas still display
blank. 76 carry TBESG EXTENDED Strong's numbers (> G5624 --
TBESG's own numbering layer for variant spellings) that no
house gloss source covers; 3 are classic numbers the LXX
never glosses and Dodson omits (Saleim G4530, metige G3386,
hinati G2444). TBESG's own brief Gloss field covers all 79
(measured 2026-12-10, re-verified at build time below).

Fix: a third-tier fallback table keyed by Strong's,
populated from the TBESG brief gloss for exactly the
target Strong's set -- the Strong's of assigned lemmas
whose displayed gloss is empty under the standing rule
(LXX majority gloss, else the Dodson fallback of pass 5).
The app consults this tier only where both earlier tiers
are empty (see _gnts_bridge_gloss in website/app_v2.py):
the LXX gloss always wins, Dodson second, TBESG third.

    strongs_gloss_fallback_tbesg(strongs TEXT PRIMARY KEY,
        gloss TEXT, gloss_verbatim TEXT,
        corrected INTEGER, source TEXT)

gloss is the text the app displays; gloss_verbatim is the
TBESG field exactly as published; corrected is 1 where
they differ. The table carries ONLY the target rows (79
at build time): every row in it is a gloss the app can
actually reach, and every row was read by a human for the
correction pass below.

TYPO CORRECTIONS (Kit's ruling, 2026-12-11: "Build pass 7
-- with typo corrections"). Only unambiguous misspellings
are corrected; nothing is reworded, no meaning is changed,
and legitimate spelling variants or deliberate source
renderings are left verbatim. The corrections are an
explicit list, asserted against the source text at build
time -- if TBESG's text ever differs from the recorded
'before', the build refuses rather than silently passing:

    G20400  'to dispise' -> 'to despise'

Reviewed and deliberately LEFT VERBATIM (legitimate
formations or the source's own renderings, not
misspellings): G6029 'overexcessively' and G6087 'super
overexcessively' (STEP's renderings of ekperissos /
hyperekperissou), G6019 'two-myriad', G9994
'home-working', G6856 'useless disputation'
('disputation' is a standard English word), G6007
'amomum' (the spice plant), G6035 'accursed' (standard
variant). All 79 target glosses were read in full; the
one correction above is the only unambiguous misspelling
among them.

TBESG is CC BY 4.0 (STEP Bible, Tyndale House) -- cited
in WORKS_CITED.md since PR #46. The data file itself is
referenced at its staged path and is NOT redistributed
with this repo (STEP asks users not to post copies).
Its SHA-256 is verified before use against the
2026-12-09 sourcing pass checksums.

Usage:
  python3 build_strongs_gloss_fallback_tbesg.py [db_path]
      [tbesg_path]
      Create + populate the table in a SQLite DB
      (default bible_v2.db next to this script).
      Deterministic and rerunnable (table dropped +
      rebuilt). Refuses if the derived target set is not
      exactly the expected 79.
  python3 build_strongs_gloss_fallback_tbesg.py --gates
      db_path [tbesg_path]
      Trial mode, no writes: replicate the app's display
      logic and report GATE A (no regression on any
      currently displayable lemma, byte-identical incl.
      the pass-6 name parentheticals), GATE B (exactly
      the target lemmas gain a gloss), GATE C (final
      displayable accounting). Exit 1 on any failure.
  python3 build_strongs_gloss_fallback_tbesg.py --pg
      [tbesg_path]
      Create + populate the table in the Lampy
      PostgreSQL `bible` database (psycopg2; dbname/host/
      user default to the app's own: bible / /tmp /
      postgres), deriving the target set from PG's own
      data, then verify row count and canonical hash.
"""
import hashlib
import os
import sqlite3
import sys
from collections import Counter

SOURCE = 'TBESG (STEP Bible, Tyndale House, CC BY 4.0)'
TBESG_SHA256 = ('734a5b64a1152f67604bf09d32f15c0ba537151961752fcf'
                '168087b41b4d93ea')
DEFAULT_TBESG = os.path.expanduser(
    '~/workspace/plat-verify/lexicon-gap/tbesg/TBESG.txt')
EXPECTED_TARGETS = 79           # lemmas (== distinct Strong's)
EXPECTED_CLASSIC = {'G4530', 'G3386', 'G2444'}

# (strongs, before, after): 'before' must match the TBESG
# brief gloss EXACTLY or the build refuses.
CORRECTIONS = [
    ('G20400', 'to dispise', 'to despise'),
]
# Read in full and deliberately left verbatim (see docstring).
LEFT_VERBATIM = ['G6029', 'G6087', 'G6019', 'G9994', 'G6856',
                 'G6007', 'G6035']


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load_tbesg_glosses(tbesg_path):
    """TBESG.txt -> {strongs: brief gloss} (column 7).
    SHA-256 verified first. First row per Strong's wins
    (the pass-6 name builder's convention)."""
    got = _sha256_file(tbesg_path)
    if got != TBESG_SHA256:
        raise ValueError(f'TBESG checksum mismatch: {got}')
    gloss = {}
    with open(tbesg_path, encoding='utf-8-sig') as f:
        for line in f:
            if not line.startswith('G'):
                continue
            p = line.rstrip('\n').split('\t')
            if len(p) < 8 or not p[0][1:].isdigit():
                continue
            g = 'G' + str(int(p[0][1:]))
            if g not in gloss:
                gloss[g] = p[6]
    return gloss


def display_map(fetch, tbesg_of=None):
    """Replicate the app's _gnts_bridge_gloss exactly:
    LXX majority gloss, else Dodson fallback (brief else
    long), else -- only when tbesg_of is given -- the
    TBESG tier; then the pass-6 name-meaning append for
    lemmas in the map. Returns (display, bridge) where
    display is {lemma: displayed gloss} (blank lemmas are
    absent) and bridge is [(lemma, strongs)]."""
    gloss_of = {}
    for st, gl, n in fetch(
            "SELECT strongs, gloss, COUNT(*) FROM lxx_words "
            "WHERE strongs IS NOT NULL AND gloss IS NOT NULL "
            "AND gloss <> '' GROUP BY strongs, gloss "
            "ORDER BY strongs, gloss"):
        if st not in gloss_of or n > gloss_of[st][0]:
            gloss_of[st] = (n, gl)
    bridge = fetch('SELECT lemma, strongs FROM '
                   'gnts_lemma_strongs WHERE strongs IS NOT NULL')
    out = {}
    for lem, st in bridge:
        g = gloss_of.get(st)
        if g:
            out[lem] = g[1]
    try:
        fb_rows = fetch('SELECT strongs, gloss_brief, '
                        'gloss_long FROM strongs_gloss_fallback')
    except Exception:
        fb_rows = []
    fallback_of = {}
    for s, b, l in fb_rows:
        fb = b or l
        if fb:
            fallback_of[s] = fb
    for lem, st in bridge:
        if lem not in out:
            fb = fallback_of.get(st)
            if fb:
                out[lem] = fb
    if tbesg_of is not None:
        for lem, st in bridge:
            if lem not in out:
                tg = tbesg_of.get(st)
                if tg:
                    out[lem] = tg
    try:
        mn_rows = fetch('SELECT strongs, meaning FROM '
                        'strongs_name_meaning')
    except Exception:
        mn_rows = []
    meaning_of = {s: m for s, m in mn_rows if m}
    for lem, st in bridge:
        if lem in out:
            mn = meaning_of.get(st)
            if mn:
                out[lem] = out[lem] + ' (' + mn + ')'
    return out, bridge


def derive_targets(fetch):
    """Assigned lemmas whose displayed gloss is empty
    under the pre-pass-7 rule. Returns (targets, pre_map)
    with targets = [(lemma, strongs)] sorted by lemma."""
    pre, bridge = display_map(fetch)
    targets = sorted((lem, st) for lem, st in bridge
                     if lem not in pre)
    return targets, pre


def compute_rows(fetch, tbesg_path):
    """The pass-7 table rows for a store, derived from
    that store's own data: [(strongs, gloss,
    gloss_verbatim, corrected, source)] in Strong's-number
    order, plus the target lemma list. Asserts the target
    set is exactly the expected 79 and every target has a
    non-empty TBESG gloss."""
    tbesg = load_tbesg_glosses(tbesg_path)
    targets, _pre = derive_targets(fetch)
    assert len(targets) == EXPECTED_TARGETS, \
        f'target lemmas: {len(targets)} != {EXPECTED_TARGETS}'
    tstrongs = sorted({st for _lem, st in targets},
                      key=lambda s: int(s[1:]))
    assert len(tstrongs) == EXPECTED_TARGETS, \
        f'distinct target Strongs: {len(tstrongs)}'
    classic = {s for s in tstrongs if int(s[1:]) <= 5624}
    assert classic == EXPECTED_CLASSIC, classic
    corr = {}
    for st, before, after in CORRECTIONS:
        assert tbesg.get(st) == before, \
            f'correction source mismatch {st}: {tbesg.get(st)!r}'
        corr[st] = after
    rows = []
    for st in tstrongs:
        verbatim = tbesg.get(st)
        assert verbatim and verbatim.strip(), \
            f'no TBESG gloss for target {st}'
        gloss = corr.get(st, verbatim)
        rows.append((st, gloss, verbatim,
                     1 if st in corr else 0, SOURCE))
    return rows, targets


def canonical_hash(rows):
    """sha256 over 'strongs|gloss|verbatim|corrected|source'
    lines in Strong's-number order -- identical across
    SQLite and PG when computed from rows read back in
    that order."""
    h = hashlib.sha256()
    for s, g, v, c, src in rows:
        h.update(f'{s}|{g}|{v}|{c}|{src}\n'.encode('utf-8'))
    return h.hexdigest()


def print_corrections(rows):
    print('corrections applied:')
    for st, before, after in CORRECTIONS:
        print(f'  {st}: {before!r} -> {after!r}')
    print(f'left verbatim by judgment (not misspellings): '
          f'{", ".join(LEFT_VERBATIM)}')


def run_gates(db_path, tbesg_path):
    db = sqlite3.connect(db_path)
    fetch = lambda sql: db.execute(sql).fetchall()
    rows, targets = compute_rows(fetch, tbesg_path)
    tbesg_of = {r[0]: r[1] for r in rows}
    pre, bridge = display_map(fetch)
    post, _b = display_map(fetch, tbesg_of)
    ok = True
    # GATE A: every currently displayable lemma keeps a
    # byte-identical displayed gloss (name parentheticals
    # included, since display_map replicates the append).
    bad_a = [l for l in pre if post.get(l) != pre[l]]
    print(f'GATE A (no regression): {len(pre)} lemmas '
          f'displayable pre; mismatches post: {len(bad_a)}')
    for l in bad_a[:10]:
        print(f'  MISMATCH {l}: {pre[l]!r} -> {post.get(l)!r}')
    if bad_a:
        ok = False
    # GATE B: exactly the target lemmas gain a gloss.
    gained = sorted(set(post) - set(pre))
    want = sorted(lem for lem, _st in targets)
    print(f'GATE B (the gain): targets {len(want)}; '
          f'gained {len(gained)}; exact match: '
          f'{gained == want}')
    if gained != want:
        ok = False
        print(f'  missing: {sorted(set(want) - set(gained))}')
        print(f'  extra: {sorted(set(gained) - set(want))}')
    # GATE C: final accounting.
    lemma_tokens = Counter()
    all_lemmas = set()
    for (lem,) in fetch('SELECT lemma_source FROM gnts_words '
                        'WHERE lemma_source IS NOT NULL'):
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
    print_corrections(rows)
    print('GATES:', 'ALL PASS' if ok else 'FAILURE')
    return 0 if ok else 1


def apply_sqlite(db_path, tbesg_path):
    db = sqlite3.connect(db_path)
    fetch = lambda sql: db.execute(sql).fetchall()
    rows, targets = compute_rows(fetch, tbesg_path)
    db.execute('DROP TABLE IF EXISTS '
               'strongs_gloss_fallback_tbesg')
    db.execute('CREATE TABLE strongs_gloss_fallback_tbesg ('
               'strongs TEXT PRIMARY KEY, gloss TEXT, '
               'gloss_verbatim TEXT, corrected INTEGER, '
               'source TEXT)')
    db.executemany(
        'INSERT INTO strongs_gloss_fallback_tbesg VALUES '
        '(?,?,?,?,?)', rows)
    db.commit()
    back = [tuple(r) for r in db.execute(
        'SELECT strongs, gloss, gloss_verbatim, corrected, '
        'source FROM strongs_gloss_fallback_tbesg '
        'ORDER BY CAST(SUBSTR(strongs,2) AS INTEGER)')]
    print(f'sqlite apply: {len(back)} rows; '
          f'canonical hash {canonical_hash(back)}')
    assert len(back) == len(rows)
    assert canonical_hash(back) == canonical_hash(rows)
    print_corrections(rows)
    return 0


def apply_pg(tbesg_path):
    import psycopg2
    con = psycopg2.connect(dbname='bible', host='/tmp',
                           user='postgres')
    cur = con.cursor()
    fetch = lambda sql: (cur.execute(sql), cur.fetchall())[1]
    rows, targets = compute_rows(fetch, tbesg_path)
    cur.execute('DROP TABLE IF EXISTS '
                'strongs_gloss_fallback_tbesg')
    cur.execute('CREATE TABLE strongs_gloss_fallback_tbesg ('
                'strongs TEXT PRIMARY KEY, gloss TEXT, '
                'gloss_verbatim TEXT, corrected INTEGER, '
                'source TEXT)')
    cur.executemany(
        'INSERT INTO strongs_gloss_fallback_tbesg VALUES '
        '(%s,%s,%s,%s,%s)', rows)
    con.commit()
    cur.execute('SELECT strongs, gloss, gloss_verbatim, '
                'corrected, source FROM '
                'strongs_gloss_fallback_tbesg '
                'ORDER BY CAST(SUBSTRING(strongs FROM 2) '
                'AS INTEGER)')
    back = [tuple(r) for r in cur.fetchall()]
    print(f'PG apply: {len(back)} rows; '
          f'canonical hash {canonical_hash(back)}')
    assert len(back) == len(rows)
    assert canonical_hash(back) == canonical_hash(rows)
    print_corrections(rows)
    con.close()
    return 0


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    args = sys.argv[1:]
    if args and args[0] == '--gates':
        db_path = args[1] if len(args) > 1 else 'bible_v2.db'
        tbesg = args[2] if len(args) > 2 else DEFAULT_TBESG
        return run_gates(db_path, tbesg)
    if args and args[0] == '--pg':
        tbesg = args[1] if len(args) > 1 else DEFAULT_TBESG
        return apply_pg(tbesg)
    db_path = args[0] if args else os.path.join(here,
                                                'bible_v2.db')
    tbesg = args[1] if len(args) > 1 else DEFAULT_TBESG
    return apply_sqlite(db_path, tbesg)


if __name__ == '__main__':
    sys.exit(main())
