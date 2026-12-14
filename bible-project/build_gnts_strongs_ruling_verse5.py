#!/usr/bin/env python3
"""GNTS lemma->Strong's bridge, pass 17: Kit's
fifth batch of five verse-by-verse rulings on
the Groups 4/5 residue (CR-009).

Kit ruled on the next five of the 29 remaining
review lemmas on 2026-12-14 (main chat), one at
a time by widget, reading each in its verse --
the first five in the post-pass-16 review
file's own order. Four of the five carry
lemma-level rendering rulings on top of the
number assignment; the fifth lands on a TBESG
extended number with no gloss in any house
tier and is served by a new TBESG tier row
(the pass-7/pass-10 precedent). The five
assignments (lemma -> Strong's):

    proaireomai     -> G4255  (1 token, 2Co.9:7;
        proeretai, 'so let him give, as he
        purposes in his heart'. TBESG's head
        proaireo cites 2Co.9:7; Dodson 'I
        propose, purpose'. The machinery would
        serve the LXX majority gloss 'choose
        before/deliberately' (12 rows) --
        literal but stiff for the heart's prior
        decision. PLUS a rendering ruling:
        displays 'purpose beforehand')
    prosklinomai    -> G6076  (1 token,
        Act.5:36; Theudas rose up and about
        four hundred men proseklethe -- 'joined
        him', leaned toward him. TBESG's
        extended prosklino, 'to lean toward',
        cites Act.5:36 in the passive. G6076
        has NO gloss in any tier -- no LXX
        rows, no Dodson row, no TBESG tier row
        -- so a plain assignment would display
        BLANK. This pass adds the TBESG tier
        row G6076 'to lean toward' (the
        pass-7/pass-10 precedent), and the
        lemma displays from the tier. NOT
        G4346: prosklisis, 'partiality', is a
        noun, already in the bridge, and is
        not this word. No rendering ruling)
    stasiastes      -> G4955  (1 token,
        Mrk.15:7; Barabbas imprisoned with the
        stasiaston who had committed murder in
        the insurrection. TBESG's headword is
        systasiastes, but its entry body enters
        stasiastes itself and cites Mrk.15:7;
        TBESG gloss 'insurrectionist', body 'a
        rebel, revolutionist'. The machinery
        would serve Dodson 'a fellow insurgent'
        -- the 'fellow' belongs to the syn- of
        TBESG's headword form, which SBL's
        stasiastes lacks; Mark's men are the
        rebels themselves. PLUS a rendering
        ruling: displays 'a rebel')
    sykomorea       -> G4809  (1 token,
        Luk.19:4; Zacchaeus climbed the
        sykomorean to see Jesus. TBESG's head
        is sykomoraia; its body enters
        syko-morea and cites Luk.19:4. The
        machinery would serve Dodson 'a
        sycamore tree' -- the bare name. PLUS
        a rendering ruling: displays 'a
        sycamore-fig tree' -- the tree is the
        sycamore-fig (Ficus sycomorus), not
        the American sycamore)
    symmorphizomai  -> G4833  (1 token,
        Phi.3:10; symmorphizomenos to thanato
        autou, 'becoming like him in his
        death'. TBESG's head symmorphoomai:
        'to make like', passive 'to be
        conformed to'. The machinery would
        serve Dodson 'I bring to the same form
        with, conform' -- active dress on a
        passive participle; Paul is being
        conformed, not conforming. PLUS a
        rendering ruling: displays 'be made
        like')

(Greek lemmas above are transliterated in this
docstring only to keep it ASCII; the RULINGS,
RULING_GLOSSES and TIER_ADD tables below carry
the exact Unicode forms from
gnts_words.lemma_source.)

All five numbers were re-verified at build time
as unused in the bridge, with no
strongs_name_meaning row (no parenthetical
append trap) and no shared-number twin.

Each assignment is inserted as a new
gnts_lemma_strongs row with route =
'ruling_verse' and status = 'ruling_verse' (the
assignment rests on Kit's verse-by-verse ruling
-- the same self-mirroring convention as pass
8's 'ruling_dodson', pass 9's 'ruling_phrase' /
'ruling_homograph', pass 11's
'ruling_correction', and passes 12/13/15/16's
'ruling_verse'), carrying the B/C/D vote
projections of its shipped review-CSV row (all
five rows stand at 0/0/0).

The four rendering rulings add one row each to
gnts_lemma_gloss_ruling (9 -> 13 rows; the nine
standing rows -- koprion 'dung' as corrected at
pass 14, diorthoma 'amelioration', euporeomai
'have means', eurakylon 'an east-north-east
wind', thorybazo 'hysteric', kylismos
'wallowing', mnesteuomai 'betrothed', myeomai
'learned the secret', nossos 'young pigeons'
-- are untouched). The one tier addition adds
one row to strongs_gloss_fallback_tbesg (81 ->
82 rows; gloss = gloss_verbatim = 'to lean
toward', corrected = 0, source naming TBESG
and Kit's 2026-12-14 ruling -- the pass-10
tier-row shape). The app needs no change: it
already applies the TBESG tier and the
lemma-keyed ruling step in _gnts_bridge_gloss
(deployed SHA dcdae06b...); only the bible
supervisor program is restarted (its gloss maps
are cached at startup).

The shipped review CSV drops the five resolved
rows (29 -> 24), CRLF line endings preserved
exactly.

Gates (same discipline as passes 5-16; --gates
runs them inside a transaction that is ROLLED
BACK, so gates mode never persists anything).
The gates replicate the CURRENT display rule via
display_map11 from the pass-11 builder
(post-pass-9 display_map9 plus the pass-11
ruling step):

  GATE A (no regression): every lemma displayable
    before the pass (5,432) keeps a byte-identical
    displayed gloss after it -- with the nine
    standing ruling displays and kopria ('dung
    hill') checked by name.
  GATE B (the gain): exactly the five ruling
    lemmas gain a gloss, and each displays EXACTLY
    the string verified for its number / ruling /
    tier (EXPECTED_DISPLAY below) -- prosklinomai's
    'to lean toward' comes through the new tier
    row and is gated explicitly. Any deviation
    FAILS the gate -- the build stops; nothing is
    adjusted silently.
  GATE C (accounting): displayable lemmas 5,432
    -> 5,437 of 5,461; displayable tokens 137,519
    -> 137,524 of 137,554 (each of the five
    carries exactly one token).

Canonical hashes: the bridge hash (sha256 over
the 'lemma|strongs|route|status|votes_b|votes_c|
votes_d' lines of the whole gnts_lemma_strongs
table, rows sorted by lemma in Python --
identical rule in SQLite and PG), the pass-11
ruling hash (sha256 over 'lemma|gloss|source'
lines sorted by lemma), and the pass-7 tier
hash (sha256 over 'strongs|gloss|verbatim|
corrected|source' lines in Strong's-number
order), identical across stores. --export
writes exactly the bridge lines to a file, so
the file's sha256 IS the canonical bridge hash;
--export-ruling and --export-tier do the same
for the ruling and tier tables.

Usage:
  python3 build_gnts_strongs_ruling_verse5.py --gates [db]
  python3 build_gnts_strongs_ruling_verse5.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_verse5.py --export <path> [db]
  python3 build_gnts_strongs_ruling_verse5.py --export-ruling <path> [db]
  python3 build_gnts_strongs_ruling_verse5.py --export-tier <path> [db]
  python3 build_gnts_strongs_ruling_verse5.py --gates-pg
  python3 build_gnts_strongs_ruling_verse5.py --apply-pg
  python3 build_gnts_strongs_ruling_verse5.py --export-pg <path>
  python3 build_gnts_strongs_ruling_verse5.py --export-ruling-pg <path>
  python3 build_gnts_strongs_ruling_verse5.py --export-tier-pg <path>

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
from build_strongs_gloss_fallback_tbesg import (
    canonical_hash as tier_hash)

# (lemma, Strong's, votes_b, votes_c, votes_d) --
# Kit's verse-by-verse rulings, fifth batch,
# 2026-12-14; votes carried from each lemma's
# shipped review-CSV row (all five stand 0/0/0).
RULINGS = [
    ('προαιρέομαι', 'G4255', 0, 0, 0),
    ('προσκλίνομαι', 'G6076', 0, 0, 0),
    ('στασιαστής', 'G4955', 0, 0, 0),
    ('συκομορέα', 'G4809', 0, 0, 0),
    ('συμμορφίζομαι', 'G4833', 0, 0, 0),
]
# (lemma, gloss, source) -- Kit's rendering
# rulings, 2026-12-14, held lemma-keyed in
# gnts_lemma_gloss_ruling (the pass-11 mechanism).
RULING_GLOSSES = [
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
# The one TBESG tier addition (pass-7/pass-10
# shape: gloss = gloss_verbatim, corrected = 0,
# source naming TBESG and Kit's ruling). G6076
# has no gloss in any tier; without this row the
# prosklinomai assignment would display blank.
TIER_ADD = ('G6076', 'to lean toward', 'to lean toward', 0,
            'TBESG (STEP Bible, Tyndale House, CC BY 4.0); '
            'row added at pass 17 per Kit ruling 2026-12-14 '
            '(prosklinomai -> G6076, Act.5:36)')
# The nine standing ruling rows (passes 11/13/15/16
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
# The exact display string the standing machinery
# (plus the four ruling rows and the one tier row)
# computes for each ruled lemma (verified from the
# stores before the build; GATE B asserts these).
EXPECTED_DISPLAY = {
    'προαιρέομαι': 'purpose beforehand',
    'προσκλίνομαι': 'to lean toward',
    'στασιαστής': 'a rebel',
    'συκομορέα': 'a sycamore-fig tree',
    'συμμορφίζομαι': 'be made like',
}
# Named GATE A guards: lemmas whose pre-pass
# display must survive byte-identical -- the nine
# standing ruling displays and the pass-11 guard.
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
    'κοπρία': 'dung hill',
}
ROUTE = 'ruling_verse'
STATUS = 'ruling_verse'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_ROWS = 5432
EXPECTED_PRE_LEMMAS = 5432
EXPECTED_POST_LEMMAS = 5437
EXPECTED_PRE_TOKENS = 137519
EXPECTED_POST_TOKENS = 137524
EXPECTED_TIER_PRE = 81
EXPECTED_TIER_POST = 82


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, vb, vc, vd)
            for lem, st, vb, vc, vd in RULINGS]


def expected_ruling_table():
    return sorted(PRE_RULING_ROWS + RULING_GLOSSES)


def tier_rows_of(fetch):
    rows = fetch('SELECT strongs, gloss, gloss_verbatim, '
                 'corrected, source FROM '
                 'strongs_gloss_fallback_tbesg')
    return sorted((tuple(r) for r in rows),
                  key=lambda r: int(r[0][1:]))


def expected_tier_table(pre_rows):
    return sorted(list(pre_rows) + [TIER_ADD],
                  key=lambda r: int(r[0][1:]))


def check_preconditions(fetch, dialect):
    """Each ruling lemma must currently be
    UNASSIGNED (absent from gnts_lemma_strongs),
    each Strong's well-formed, UNUSED anywhere in
    the bridge, and free of a strongs_name_meaning
    row; the ruling table must hold exactly the
    nine standing rows; the tier must hold exactly
    81 rows with G6076 absent. Returns
    (bridge_row_count, pre_tier_rows)."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    used = {r[0] for r in fetch(
        'SELECT strongs FROM gnts_lemma_strongs')}
    named = {r[0] for r in fetch(
        'SELECT strongs FROM strongs_name_meaning')}
    for lem, st, _vb, _vc, _vd in RULINGS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
        assert st not in used, \
            f'{st} already used in gnts_lemma_strongs'
        assert st not in named, \
            f'{st} has a strongs_name_meaning row'
    rr = ruling_rows_of(fetch, dialect)
    assert rr == sorted(PRE_RULING_ROWS), \
        f'ruling table pre-state differs: {rr}'
    tier = tier_rows_of(fetch)
    assert len(tier) == EXPECTED_TIER_PRE, len(tier)
    assert TIER_ADD[0] not in {r[0] for r in tier}, \
        f'{TIER_ADD[0]} already in the tier'
    return len(have), tier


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


def tier_lines(rows):
    return [f'{s}|{g}|{v}|{c}|{src}\n'
            for s, g, v, c, src in rows]


def run_gates(fetch, dialect, apply_changes):
    """apply_changes() performs the five bridge
    INSERTs, the four ruling INSERTs and the one
    tier INSERT inside the caller's transaction.
    Returns 0 on ALL PASS."""
    n_pre, tier_pre = check_preconditions(fetch, dialect)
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
    tier_post = tier_rows_of(fetch)
    want_tier = expected_tier_table(tier_pre)
    print(f'tier table post: {len(tier_post)} rows (want '
          f'{len(want_tier)}); tier hash '
          f'{tier_hash(tier_post)}')
    if tier_post != want_tier:
        ok = False
        print(f'  tier rows differ: {tier_post}')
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
        db.execute(
            'INSERT INTO strongs_gloss_fallback_tbesg '
            'VALUES (?,?,?,?,?)', TIER_ADD)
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
    _n, tier_pre = check_preconditions(fetch, 'sqlite')
    _changes_sqlite(db)()
    db.commit()
    back = fetch("SELECT lemma, strongs FROM "
                 "gnts_lemma_strongs WHERE route = "
                 f"'{ROUTE}' AND lemma IN "
                 f"({','.join(repr(l) for l, *_ in RULINGS)}) "
                 "ORDER BY lemma")
    print(f'sqlite apply: pass-17 ruling rows '
          f'{len(back)}: {back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    rr = ruling_rows_of(fetch, 'sqlite')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == expected_ruling_table(), rr
    tier_post = tier_rows_of(fetch)
    print(f'tier rows {len(tier_post)}; tier hash '
          f'{tier_hash(tier_post)}')
    assert tier_post == expected_tier_table(tier_pre), \
        tier_post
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


def export_tier_sqlite(db_path, path):
    db = sqlite3.connect(f'file:{db_path}?mode=ro',
                         uri=True)
    fetch = sqlite_fetch(db)
    rows = tier_rows_of(fetch)
    lines = tier_lines(rows)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} tier lines to '
          f'{path}; sha256 {tier_hash(rows)}')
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
        cur.execute(
            'INSERT INTO strongs_gloss_fallback_tbesg '
            'VALUES (%s,%s,%s,%s,%s)', TIER_ADD)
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
    _n, tier_pre = check_preconditions(fetch, 'pg')
    _changes_pg(cur)()
    con.commit()
    cur.execute("SELECT lemma, strongs FROM "
                "gnts_lemma_strongs WHERE route = "
                f"'{ROUTE}' AND lemma IN "
                f"({','.join(repr(l) for l, *_ in RULINGS)}) "
                "ORDER BY lemma")
    back = cur.fetchall()
    print(f'PG apply: pass-17 ruling rows {len(back)}: '
          f'{back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    rr = ruling_rows_of(fetch, 'pg')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == expected_ruling_table(), rr
    tier_post = tier_rows_of(fetch)
    print(f'tier rows {len(tier_post)}; tier hash '
          f'{tier_hash(tier_post)}')
    assert tier_post == expected_tier_table(tier_pre), \
        tier_post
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


def export_tier_pg(path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    rows = tier_rows_of(fetch)
    lines = tier_lines(rows)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} tier lines to '
          f'{path}; sha256 {tier_hash(rows)}')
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
    if mode == '--export-tier':
        return export_tier_sqlite(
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
    if mode == '--export-tier-pg':
        return export_tier_pg(args[1])
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
