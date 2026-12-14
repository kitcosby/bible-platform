#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 18: Kit's
sixth batch of five verse-by-verse rulings on
the Groups 4/5 residue (CR-009).

Kit ruled on the next five of the 24 remaining
review lemmas on 2026-12-14 (main chat), one at
a time by widget, reading each in its verse --
the first five in the post-pass-17 review
file's own order. Three of the five carry
lemma-level rendering rulings on top of the
number assignment; two of the five numbers are
SHARED with a standing bridge lemma (the
twin trap), which the lemma-keyed ruling
mechanism is built for: the ruling rides the
lemma key, so the twin's display does not
move, and both twins are named GATE A guards.
The five assignments (lemma -> Strong's):

    synepitithemai  -> G4934  (1 token,
        Act.24:9; synepephento -- the Jews also
        joined in the charge Tertullus had laid
        against Paul. TBESG enters
        syn-epi-tithemi as a sub-entry under
        syntithemi G4934 and cites exactly
        Act.24:9: 'Mid., to join in attacking
        (RV, joined in the charge)'. The number
        is SHARED: syntithemai already holds
        G4934, and the machinery would serve
        the LXX majority gloss 'conspire;
        conclude' (11 rows) -- the Jews are
        joining a charge already made, not
        conspiring. PLUS a rendering ruling:
        displays 'joined in the charge'; the
        twin syntithemai keeps its own display)
    symphoron       -> G4851  (2 tokens,
        1Co.7:35; 10:33; to symphoron, the
        neuter participle of symphero used as
        a substantive -- 'for your own profit';
        'not seeking my own, but the many's'.
        TBESG G4851: ptcp. 'profitable'; to s.
        as subst. The number is SHARED:
        symphero already holds G4851, and the
        machinery would serve the LXX gloss
        'advantageous; bring together' (11
        rows) -- the first half fits, the
        second is the verb's other sense and
        reads wrong on the substantive. PLUS a
        rendering ruling: displays 'gain' --
        Kit's basis: gain carries both senses
        at once, profitable and increase /
        gathering, where the LXX gloss splits
        them in two; the twin symphero keeps
        its own display)
    tekomai         -> G5080  (1 token,
        2Pe.3:12; teketai, the elements
        burning will melt. The headword is
        teko G5080; Route D already voted it
        (2 votes, carried); TBESG cites
        2Pe.3:12 in the passive, 'to melt,
        melt away'. Displays the LXX gloss
        'melt' (51 rows). No rendering ruling)
    phantazomai     -> G5324  (1 token,
        Heb.12:21; to phantazomenon, 'so
        terrible was the sight'. The headword
        is phantazo G5324; Route D voted it
        (2 votes, carried); TBESG gives the
        passive 'to become visible, appear'
        and cites Heb.12:21. No LXX gloss
        rows, so the machinery would serve
        Dodson 'I cause to appear' -- active
        dress on a passive participle naming
        the sight itself. PLUS a rendering
        ruling: displays 'the appearance')
    anagaion        -> G508  (2 tokens,
        Mrk.14:15; Luk.22:12; the large
        anagaion furnished and ready, the
        upper room of the Last Supper. TBESG
        G0508's headword is anogeon; its body
        enters anagaion itself and cites
        exactly Mrk.14:15 and Luk.22:12. No
        LXX gloss rows; displays Dodson 'an
        upper room'. No rendering ruling)

(Greek lemmas above are transliterated in this
docstring only to keep it ASCII; the RULINGS
and RULING_GLOSSES tables below carry the
exact Unicode forms from gnts_words.lemma_source.)

The three unused numbers (G5080, G5324, G508)
were re-verified at build time as unused in
the bridge; the two shared numbers (G4934,
G4851) are each held by exactly the one named
twin; none of the five numbers carries a
strongs_name_meaning row (no parenthetical
append trap).

Each assignment is inserted as a new
gnts_lemma_strongs row with route =
'ruling_verse' and status = 'ruling_verse' (the
assignment rests on Kit's verse-by-verse ruling
-- the same self-mirroring convention as pass
8's 'ruling_dodson', pass 9's 'ruling_phrase' /
'ruling_homograph', pass 11's
'ruling_correction', and passes
12/13/15/16/17's 'ruling_verse'), carrying the
B/C/D vote projections of its shipped
review-CSV row (synepitithemai 0/0/0,
symphoron 0/0/0, tekomai 0/0/2, phantazomai
0/0/2, anagaion 0/0/0).

The three rendering rulings add one row each
to gnts_lemma_gloss_ruling (13 -> 16 rows; the
thirteen standing rows -- koprion 'dung' as
corrected at pass 14, diorthoma
'amelioration', euporeomai 'have means',
eurakylon 'an east-north-east wind', thorybazo
'hysteric', kylismos 'wallowing', mnesteuomai
'betrothed', myeomai 'learned the secret',
nossos 'young pigeons', proaireomai 'purpose
beforehand', stasiastes 'a rebel', sykomorea
'a sycamore-fig tree', symmorphizomai 'be made
like' -- are untouched). No tier-table change
this pass. The app needs no change: it already
applies the lemma-keyed ruling step in
_gnts_bridge_gloss (deployed SHA dcdae06b...);
only the bible supervisor program is restarted
(its gloss maps are cached at startup).

The shipped review CSV drops the five resolved
rows (24 -> 19), CRLF line endings preserved
exactly.

Gates (same discipline as passes 5-17; --gates
runs them inside a transaction that is ROLLED
BACK, so gates mode never persists anything).
The gates replicate the CURRENT display rule
via display_map11 from the pass-11 builder
(post-pass-9 display_map9 plus the pass-11
ruling step):

  GATE A (no regression): every lemma
    displayable before the pass (5,437) keeps a
    byte-identical displayed gloss after it --
    with the thirteen standing ruling displays,
    kopria ('dung hill'), and the two
    shared-number TWINS -- syntithemai
    ('conspire; conclude') and symphero
    ('advantageous; bring together') -- checked
    by name.
  GATE B (the gain): exactly the five ruling
    lemmas gain a gloss, and each displays
    EXACTLY the string verified for its number
    / ruling (EXPECTED_DISPLAY below). Any
    deviation FAILS the gate -- the build
    stops; nothing is adjusted silently.
  GATE C (accounting): displayable lemmas
    5,437 -> 5,442 of 5,461; displayable tokens
    137,524 -> 137,531 of 137,554 (token split
    1+2+1+1+2 = 7).

Canonical hashes: the bridge hash (sha256 over
the 'lemma|strongs|route|status|votes_b|votes_c|
votes_d' lines of the whole gnts_lemma_strongs
table, rows sorted by lemma in Python --
identical rule in SQLite and PG) and the
pass-11 ruling hash (sha256 over
'lemma|gloss|source' lines sorted by lemma),
identical across stores. --export writes
exactly the bridge lines to a file, so the
file's sha256 IS the canonical bridge hash;
--export-ruling does the same for the ruling
table.

Usage:
  python3 build_gnts_strongs_ruling_verse6.py --gates [db]
  python3 build_gnts_strongs_ruling_verse6.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_verse6.py --export <path> [db]
  python3 build_gnts_strongs_ruling_verse6.py --export-ruling <path> [db]
  python3 build_gnts_strongs_ruling_verse6.py --gates-pg
  python3 build_gnts_strongs_ruling_verse6.py --apply-pg
  python3 build_gnts_strongs_ruling_verse6.py --export-pg <path>
  python3 build_gnts_strongs_ruling_verse6.py --export-ruling-pg <path>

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
# Kit's verse-by-verse rulings, sixth batch,
# 2026-12-14; votes carried from each lemma's
# shipped review-CSV row.
RULINGS = [
    ('συνεπιτίθεμαι', 'G4934', 0, 0, 0),
    ('σύμφορον', 'G4851', 0, 0, 0),
    ('τήκομαι', 'G5080', 0, 0, 2),
    ('φαντάζομαι', 'G5324', 0, 0, 2),
    ('ἀνάγαιον', 'G508', 0, 0, 0),
]
# (lemma, gloss, source) -- Kit's rendering
# rulings, 2026-12-14, held lemma-keyed in
# gnts_lemma_gloss_ruling (the pass-11 mechanism).
RULING_GLOSSES = [
    ('συνεπιτίθεμαι', 'joined in the charge',
     "Kit ruling 2026-12-14: synepitithemai "
     "rendered 'joined in the charge' -- Kit's "
     "verse-by-verse ruling (Act.24:9, "
     "synepephento, the Jews joining the charge "
     "Tertullus had laid against Paul); TBESG "
     "enters syn-epi-tithemi as a sub-entry "
     "under syntithemi G4934 and cites Act.24:9 "
     "('Mid., to join in attacking (RV, joined "
     "in the charge)'); the machinery's LXX "
     "majority gloss for the number, 'conspire; "
     "conclude' (11 rows), is the twin's sense "
     "-- the Jews are joining a charge already "
     "made, not conspiring; number G4934 shared "
     "with syntithemai, whose display stands -- "
     "the ruling rides the lemma key so the "
     "twin does not move"),
    ('σύμφορον', 'gain',
     "Kit ruling 2026-12-14: symphoron rendered "
     "'gain' -- Kit's verse-by-verse ruling "
     "(1Co.7:35; 10:33, the neuter participle "
     "of symphero used as a substantive); "
     "Kit's basis, in his words: \"Gain has "
     "the connotation of both profitable and "
     "increase that is to say gathering\" -- "
     "the one word carries both senses the "
     "machinery's LXX gloss 'advantageous; "
     "bring together' (11 rows) splits in two, "
     "and the 'bring together' half reads "
     "wrong on the substantive; number G4851 "
     "shared with symphero, whose display "
     "stands -- the ruling rides the lemma key "
     "so the twin does not move"),
    ('φαντάζομαι', 'the appearance',
     "Kit ruling 2026-12-14: phantazomai "
     "rendered 'the appearance' -- Kit's "
     "verse-by-verse ruling (Heb.12:21, to "
     "phantazomenon, the sight at Sinai); "
     "Dodson's 'I cause to appear' is active "
     "dress on a passive participle naming the "
     "sight itself; TBESG gives the passive "
     "'to become visible, appear' and cites "
     "Heb.12:21; number G5324"),
]
# The thirteen standing ruling rows (passes
# 11/13/15/16/17, koprion as corrected at pass
# 14), which must stand untouched before and
# after this pass.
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
    ('προαιρέομαι', 'purpose beforehand',
     "Kit ruling 2026-12-14: proaireomai rendered "
     "'purpose beforehand' -- Kit's verse-by-verse "
     "ruling (2Co.9:7, 'as he purposes in his "
     "heart'); the machinery's LXX majority gloss "
     "'choose before/deliberately' (12 rows) is "
     "literal but stiff for the heart's prior "
     "decision; number G4255"),
    ('στασιαστής', 'a rebel',
     "Kit ruling 2026-12-14: stasiastes rendered "
     "'a rebel' -- Kit's verse-by-verse ruling "
     "(Mrk.15:7, the men imprisoned with "
     "Barabbas); Dodson's 'a fellow insurgent' "
     "imports the syn- of TBESG's headword "
     "systasiastes, which SBL's stasiastes lacks; "
     "TBESG's own body gloss for stasiastes is "
     "'a rebel, revolutionist'; number G4955"),
    ('συκομορέα', 'a sycamore-fig tree',
     "Kit ruling 2026-12-14: sykomorea rendered "
     "'a sycamore-fig tree' -- Kit's verse-by-verse "
     "ruling (Luk.19:4, Zacchaeus's tree); "
     "Dodson's 'a sycamore tree' is the bare name "
     "-- the tree is the sycamore-fig (Ficus "
     "sycomorus), not the American sycamore; "
     "number G4809"),
    ('συμμορφίζομαι', 'be made like',
     "Kit ruling 2026-12-14: symmorphizomai "
     "rendered 'be made like' -- Kit's "
     "verse-by-verse ruling (Phi.3:10, "
     "symmorphizomenos to thanato, a passive "
     "participle); Dodson's 'I bring to the same "
     "form with, conform' is active dress on a "
     "passive; TBESG's passive for the number is "
     "'to be conformed to'; number G4833"),
]
# Shared numbers: Strong's -> the standing
# bridge lemma that legitimately holds it. A
# ruled number NOT in this map must be entirely
# unused; a ruled number in this map must be
# held by exactly that lemma and no other.
SHARED = {
    'G4934': 'συντίθεμαι',
    'G4851': 'συμφέρω',
}
# The exact display string the standing machinery
# (plus the three ruling rows) computes for each
# ruled lemma (verified from the stores before
# the build; GATE B asserts these).
EXPECTED_DISPLAY = {
    'συνεπιτίθεμαι': 'joined in the charge',
    'σύμφορον': 'gain',
    'τήκομαι': 'melt',
    'φαντάζομαι': 'the appearance',
    'ἀνάγαιον': 'an upper room',
}
# Named GATE A guards: lemmas whose pre-pass
# display must survive byte-identical -- the
# thirteen standing ruling displays, the pass-11
# guard, and the two shared-number TWINS.
NAMED_CHECKS = {
    'κόπριον': 'dung',
    'διόρθωμα': 'amelioration',
    'εὐπορέομαι': 'have means',
    'εὐρακύλων': 'an east-north-east wind',
    'θορυβάζω': 'hysteric',
    'κυλισμός': 'wallowing',
    'μνηστεύομαι': 'betrothed',
    'μυέομαι': 'learned the secret',
    'νοσσός': 'young pigeons',
    'προαιρέομαι': 'purpose beforehand',
    'στασιαστής': 'a rebel',
    'συκομορέα': 'a sycamore-fig tree',
    'συμμορφίζομαι': 'be made like',
    'κοπρία': 'dung hill',
    'συντίθεμαι': 'conspire; conclude',
    'συμφέρω': 'advantageous; bring together',
}
ROUTE = 'ruling_verse'
STATUS = 'ruling_verse'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_ROWS = 5437
EXPECTED_PRE_LEMMAS = 5437
EXPECTED_POST_LEMMAS = 5442
EXPECTED_PRE_TOKENS = 137524
EXPECTED_POST_TOKENS = 137531


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, vb, vc, vd)
            for lem, st, vb, vc, vd in RULINGS]


def expected_ruling_table():
    return sorted(PRE_RULING_ROWS + RULING_GLOSSES)


def check_preconditions(fetch, dialect):
    """Each ruling lemma must currently be
    UNASSIGNED (absent from gnts_lemma_strongs)
    and each Strong's well-formed and free of a
    strongs_name_meaning row; each ruled number
    must be either entirely UNUSED in the bridge
    or held by exactly its one named SHARED
    twin; the ruling table must hold exactly the
    thirteen standing rows. Returns the bridge
    row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    holders = {}
    for lem, st in fetch(
            'SELECT lemma, strongs FROM '
            'gnts_lemma_strongs'):
        holders.setdefault(st, []).append(lem)
    named = {r[0] for r in fetch(
        'SELECT strongs FROM strongs_name_meaning')}
    for lem, st, _vb, _vc, _vd in RULINGS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
        hs = sorted(holders.get(st, []))
        if st in SHARED:
            assert hs == [SHARED[st]], \
                f'{st} held by {hs}, want exactly ' \
                f'[{SHARED[st]}]'
        else:
            assert hs == [], \
                f'{st} already used by {hs}'
        assert st not in named, \
            f'{st} has a strongs_name_meaning row'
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
    the caller's transaction. Returns 0 on ALL
    PASS."""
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
    print(f'sqlite apply: pass-18 ruling rows '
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
    print(f'PG apply: pass-18 ruling rows {len(back)}: '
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
