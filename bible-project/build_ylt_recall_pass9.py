#!/usr/bin/env python3
"""U-14 YLT alignment recall pass, round 9 ('gloss-bridge-r9').

Same target class and evidence standard as rounds 5-7: uncovered words
whose OSHB morph class is OUTSIDE the content set {A,D,N,V}, claimed
only on EXACT token match with the token attested by >=2 of the 3
evidence families (own gloss headwords, own KJV tokens, root-family
lexicon_ylt_rendering tokens). Round-6 duplicate-token competition
guard and round-7 KJV-order anchoring are retained verbatim (the
matcher is build_ylt_recall_pass7.match_verse7, relabeled), as are the
insert-only / one-to-one / never-a-held-position rules, the absolute
H3068 guard (NO claims at all for H3068 words) and the blank-Strong's
exclusion.

The ONE new method element (round 8's ledger entry prescribed a NEW
method element, not a wider window, after its widened-window gate
failed with standalone 0.0000 at every cap):

  MORPHOLOGY-CONDITIONED CLOSED-CLASS EVIDENCE: a candidate token
  survives only if it also belongs to the closed-class English token
  list specific to the word's own OSHB morph class, as given by its
  morph_segments (pos / type_name): preposition segments admit only
  preposition tokens, pronoun segments only pronoun tokens,
  conjunction segments only conjunction tokens, and particle segments
  only the tokens of their particle subtype (definite article -> the;
  negative -> not/no; relative -> which/that/who...; demonstrative ->
  lo/behold/this/that; affirmation, interjection, exhortation
  likewise). Pronominal-suffix segments admit pronoun tokens;
  adverb segments in mixed words admit adverb tokens. Content
  segments (noun/verb/adjective) admit NOTHING in this round: a
  mixed word such as article+noun may claim only 'the', a
  conjunction+verb word only its conjunction token, a
  preposition+verb word only its preposition token. The direct
  object marker (H853 particle) admits no token at all, matching
  the gold policy that it is untranslated in YLT.

Window: round 7's passing cap ladder only -- 0.15 / 0.30 / 0.50.
The wider windows round 8 proved add only false positives
(0.60/0.75/1.00) are NOT retried.

Gate (--gate): staged anchored -> U-11 -> U-12(r2 cap .20) ->
U-13(r4 matcher cap .50) -> round 4 (cap 1.00) -> round 6 (cap 0.15)
-> round 7 (cap 0.50) -> round 9 (cap) over the EXPANDED
eval/ylt_gold.tsv (70 verses / 766 words / 1,695 pairs after the
round-9 hand-aligned expansion). A cap passes ONLY if ALL:
  * combined precision >= the staged-through-round-7 base precision
    measured on that same expanded gold in the same run, AND
  * round-9 standalone precision >= 0.4000 (round 7's standalone
    precision at its selected cap), AND
  * H3068 drift == 0.
If no cap passes, the pass is NOT applied (round-5/8 precedent).
Usage: --gate [--caps 0.15,0.30,0.50] | [--cap X] [--limit N]
       [--dry-run]
Status: COMPUTED best-effort, NOT authoritative.
"""
import argparse, os, sqlite3, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B
import build_ylt_recall_pass as R1
import build_ylt_recall_pass2 as R2
import build_ylt_recall_pass4 as R4
import build_ylt_recall_pass5 as R5
import build_ylt_recall_pass6 as R6
import build_ylt_recall_pass7 as R7

LABEL = 'gloss-bridge-r9'
CAP = 0.15
load_context5 = R5.load_context5
match_verse7 = R7.match_verse7

CONJ = {'and', 'but', 'for', 'that', 'when', 'if', 'because', 'so',
        'then', 'also', 'even', 'yet', 'or', 'nor', 'as', 'since',
        'though', 'although', 'until', 'while', 'unless'}
PREP = {'to', 'unto', 'into', 'in', 'on', 'upon', 'at', 'by', 'with',
        'from', 'before', 'after', 'over', 'under', 'against', 'among',
        'between', 'betwixt', 'through', 'for', 'toward', 'towards',
        'behind', 'beyond', 'about', 'concerning', 'within', 'without',
        'near', 'beside', 'besides'}
PRON_PERS = {'he', 'she', 'it', 'they', 'him', 'her', 'them', 'his',
             'hers', 'its', 'their', 'theirs', 'i', 'thou', 'thee',
             'thy', 'thine', 'ye', 'you', 'your', 'yours', 'we', 'us',
             'our', 'ours', 'me', 'my', 'mine', 'himself', 'herself',
             'itself', 'themselves', 'myself', 'thyself',
             'is', 'are', 'was', 'were', 'be', 'been'}
PRON_DEM = {'this', 'that', 'these', 'those'}
PRON_INT = {'who', 'what', 'whom', 'whose', 'which'}
PRON_REL = {'which', 'that', 'who', 'whom'}
PRON_IND = {'any', 'some'}
SUFF_PRON = {'him', 'her', 'them', 'me', 'us', 'thee', 'you', 'his',
             'hers', 'its', 'their', 'theirs', 'my', 'mine', 'thy',
             'thine', 'our', 'ours', 'your', 'yours', 'himself',
             'herself', 'itself'}
ADV = {'now', 'thus', 'so', 'then', 'indeed', 'truly', 'verily',
       'how', 'much', 'less', 'still', 'yet', 'again', 'therefore',
       'where', 'when', 'why', 'here', 'there', 'only', 'surely'}

# (pos, type_name) -> closed-class English tokens for that morph class.
# Content segments ('N', 'V', 'A') and the direct object marker admit
# no tokens in this round.
SEG_TOKENS = {
    ('C', None): CONJ,
    ('R', None): PREP,
    ('R', 'definite article'): {'the'},
    ('P', 'personal'): PRON_PERS,
    ('P', 'demonstrative'): PRON_DEM,
    ('P', 'interrogative'): PRON_INT,
    ('P', 'relative'): PRON_REL,
    ('P', 'indefinite'): PRON_IND,
    ('P', None): PRON_PERS | PRON_DEM,
    ('T', 'definite article'): {'the'},
    ('T', 'negative'): {'not', 'no', 'never'},
    ('T', 'relative'): {'which', 'that', 'who', 'whom', 'whose', 'as'},
    ('T', 'demonstrative'): {'lo', 'behold', 'this', 'that', 'o'},
    ('T', 'interrogative'): {'is', 'do', 'doth', 'hath', 'have'},
    ('T', 'affirmation'): {'yea', 'also', 'even', 'surely', 'indeed',
                           'how', 'much', 'less', 'only'},
    ('T', 'interjection'): {'o', 'oh', 'lo', 'behold', 'woe', 'ah'},
    ('T', 'exhortation'): {'please', 'pray', 'now', 'i', 'o'},
    ('T', 'direct object marker'): set(),
    ('T', None): {'lo', 'behold', 'the', 'not', 'is'},
    ('S', 'pronominal'): SUFF_PRON,
    ('S', 'directional he'): {'to', 'toward', 'towards', 'into'},
    ('S', 'paragogic he'): set(),
    ('S', 'paragogic nun'): set(),
    ('S', None): SUFF_PRON,
    ('D', None): ADV,
}


def load_context9(con):
    """Round-5 evidence further conditioned on the word's morph class.

    Returns (ev9, target, meta): ev9 maps word_id -> the subset of its
    >=2-of-3-family exact-token evidence (round 5) that belongs to the
    closed-class token list of at least one of the word's own
    morph_segments classes; target/meta as in round 5.
    """
    ev5, target, meta = load_context5(con)
    cur = con.cursor()
    allowed = defaultdict(set)
    for wid, pos, tname in cur.execute(
            'SELECT w.word_id, s.pos, s.type_name FROM main.words w '
            'JOIN morph_segments s ON s.pattern_id = w.morph_pattern_id'):
        toks = SEG_TOKENS.get((pos, tname))
        if toks is None:
            toks = SEG_TOKENS.get((pos, None), set())
        allowed[wid] |= toks
    ev9 = {}
    for wid, ev in ev5.items():
        keep = ev & allowed.get(wid, set())
        if keep:
            ev9[wid] = keep
    return ev9, target, meta


def match_verse9(hw, yt_tokens, held_pos, covered_wids, ev9, target,
                 kjv_tokens=None, cap=None):
    """Round-7 matcher verbatim over morph-conditioned evidence,
    rows relabeled 'gloss-bridge-r9'."""
    rows = match_verse7(hw, yt_tokens, held_pos, covered_wids, ev9,
                        target, kjv_tokens=kjv_tokens, cap=cap)
    return [(wid, tok, pos, LABEL) for wid, tok, pos, _l in rows]


def derive_new_rows(con, limit_words=None, cap=None):
    cap = CAP if cap is None else cap
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    ev9, target, _meta = load_context9(con)
    ylt, kjv, heb = B.load_data(cur)
    held = defaultdict(set); covered = set(); key_of_wid = {}
    for r in cur.execute(
            'SELECT w.word_id, v.book_id, v.chapter, v.verse '
            'FROM main.words w JOIN verses v ON v.verse_id = w.verse_id'):
        key_of_wid[r[0]] = (r[1], r[2], r[3])
    for wid, pos in cur.execute(
            'SELECT word_id, ylt_word_pos FROM ylt_renderings'):
        covered.add(wid); held[key_of_wid[wid]].add(pos)
    rows = []; stats = {'verses': 0, 'words_repaired': 0}; targets_seen = 0
    for key in sorted(set(ylt) & set(heb)):
        hw = heb[key]
        if not any(w['word_id'] not in covered for w in hw):
            continue
        stats['verses'] += 1
        vr = match_verse9(hw, B.tokenize(ylt[key]), held[key], covered,
                          ev9, target, kjv_tokens=kjv.get(key, []),
                          cap=cap)
        if limit_words is not None:
            keep_rows = []
            for r in vr:
                if targets_seen >= limit_words:
                    break
                keep_rows.append(r); targets_seen += 1
            vr = keep_rows
        rows.extend(vr); stats['words_repaired'] += len({r[0] for r in vr})
        if limit_words is not None and targets_seen >= limit_words:
            break
    return rows, stats


def run_gate(db_path, gold_path, caps):
    con = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True)
    con.row_factory = sqlite3.Row; cur = con.cursor()
    gstems, kstems = R1.load_context(con)
    ev2, content, _meta2 = R2.load_context2(con)
    ev5, target, _meta5 = load_context5(con)
    ev9, _t9, _m9 = load_context9(con)
    ylt, kjv, heb = B.load_data(cur)
    gold, verses, h3068 = B.load_gold(gold_path)
    G = {(w, p) for w, ps in gold.items() for p in ps}
    base_pred, r1_pred, r2_pred, r3_pred, r4_pred, r6_pred, r7_pred = \
        set(), set(), set(), set(), set(), set(), set()
    per_verse = {}
    for v in verses:
        anchored = B.align_verse(v, ylt[v], kjv[v], heb[v], 'anchored')
        held = {yp for _w, _y, yp, _l in anchored}
        covered = {wid for wid, _y, _p, _l in anchored}
        for wid, _y, yp, _l in anchored:
            base_pred.add((wid, yp))
        r1 = R1.match_verse(heb[v], B.tokenize(ylt[v]), held, covered,
                            gstems, kstems, None)
        for wid, _y, yp, _l in r1:
            r1_pred.add((wid, yp))
        held2 = held | {yp for _w, _y, yp, _l in r1}
        covered2 = covered | {wid for wid, _y, _p, _l in r1}
        r2 = R2.match_verse2(heb[v], B.tokenize(ylt[v]), held2, covered2,
                             ev2, content)
        for wid, _y, yp, _l in r2:
            r2_pred.add((wid, yp))
        held3 = held2 | {yp for _w, _y, yp, _l in r2}
        covered3 = covered2 | {wid for wid, _y, _p, _l in r2}
        r3 = R4.match_verse4(heb[v], B.tokenize(ylt[v]), held3, covered3,
                             ev2, content, cap=0.50)
        for wid, _y, yp, _l in r3:
            r3_pred.add((wid, yp))
        held4 = held3 | {yp for _w, _y, yp, _l in r3}
        covered4 = covered3 | {wid for wid, _y, _p, _l in r3}
        r4 = R4.match_verse4(heb[v], B.tokenize(ylt[v]), held4, covered4,
                             ev2, content, cap=1.00)
        for wid, _y, yp, _l in r4:
            r4_pred.add((wid, yp))
        held5 = held4 | {yp for _w, _y, yp, _l in r4}
        covered5 = covered4 | {wid for wid, _y, _p, _l in r4}
        r6 = R6.match_verse6(heb[v], B.tokenize(ylt[v]), held5, covered5,
                             ev5, target, cap=0.15)
        for wid, _y, yp, _l in r6:
            r6_pred.add((wid, yp))
        held6 = held5 | {yp for _w, _y, yp, _l in r6}
        covered6 = covered5 | {wid for wid, _y, _p, _l in r6}
        r7 = match_verse7(heb[v], B.tokenize(ylt[v]), held6, covered6,
                          ev5, target, kjv_tokens=kjv[v], cap=0.50)
        for wid, _y, yp, _l in r7:
            r7_pred.add((wid, yp))
        per_verse[v] = (held6 | {yp for _w, _y, yp, _l in r7},
                        covered6 | {wid for wid, _y, _p, _l in r7})
    con.close()

    def prec(p):
        return len(p & G) / len(p) if p else 0.0
    staged = base_pred | r1_pred | r2_pred | r3_pred | r4_pred \
        | r6_pred | r7_pred
    base_prec = prec(staged)
    print(f'gate: anchored pred={len(base_pred)} tp={len(base_pred & G)} '
          f'precision={prec(base_pred):.4f}')
    for nm, pr in (('r1', r1_pred), ('r2', r2_pred), ('r3', r3_pred),
                   ('r4', r4_pred), ('r6', r6_pred), ('r7', r7_pred)):
        print(f'gate: {nm} pred={len(pr)} tp={len(pr & G)} '
              f'precision={prec(pr):.4f}')
    print(f'gate: staged-through-r7 combined pred={len(staged)} '
          f'tp={len(staged & G)} precision={base_prec:.4f} '
          f'(round-9 combined must be >= this staged base)')
    r7_standalone = prec(r7_pred)
    print(f'gate: r7 standalone on expanded gold = {r7_standalone:.4f}; '
          f'r9 standalone must be >= 0.4000 (round 7 recorded)')
    results = {}
    for cap in caps:
        r9 = set()
        for v in verses:
            held, covered = per_verse[v]
            for wid, _y, yp, _l in match_verse9(
                    heb[v], B.tokenize(ylt[v]), held, covered, ev9, target,
                    kjv_tokens=kjv[v], cap=cap):
                r9.add((wid, yp))
        combined = staged | r9
        allstages = (r1_pred | r2_pred | r3_pred | r4_pred | r6_pred
                     | r7_pred | r9)
        drift = sum(1 for (wid, p) in allstages
                    if wid in h3068 and p not in gold.get(wid, set()))
        ok = (prec(combined) >= base_prec
              and prec(r9) >= 0.4000 and drift == 0)
        results[cap] = (r9, prec(combined), drift, ok)
        print(f'gate cap={cap:.2f}: r9 pred={len(r9)} tp={len(r9 & G)} '
              f'standalone={prec(r9):.4f} (require >=0.4000) '
              f'combined pred={len(combined)} tp={len(combined & G)} '
              f'precision={prec(combined):.4f} (require '
              f'>={base_prec:.4f}) H3068 drift={drift} '
              f'-> {"PASS" if ok else "FAIL"}')
    passing = [c for c in caps if results[c][3]]
    chosen = max(passing) if passing else None
    print('gate chosen widest passing cap:', chosen)
    return chosen


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--db', required=True)
    ap.add_argument('--gold', default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'eval', 'ylt_gold.tsv'))
    ap.add_argument('--gate', action='store_true')
    ap.add_argument('--caps', default='0.15,0.30,0.50')
    ap.add_argument('--cap', type=float, default=CAP)
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.gate:
        caps = [float(x) for x in a.caps.split(',')]
        chosen = run_gate(a.db, a.gold, caps)
        sys.exit(0 if chosen is not None else 3)
    con = sqlite3.connect(a.db)
    rows, stats = derive_new_rows(con, limit_words=a.limit, cap=a.cap)
    print(f"verses with uncovered words processed: {stats['verses']}")
    print(f"new gloss-bridge-r9 rows (cap={a.cap}): {len(rows)}; "
          f"words repaired: {len({r[0] for r in rows})}")
    if a.dry_run:
        print('dry-run: wrote nothing; sample:')
        for r in rows[:20]:
            print(' ', r)
    else:
        con.cursor().executemany(
            'INSERT INTO ylt_renderings (word_id, ylt_word, ylt_word_pos,'
            ' label) VALUES (?,?,?,?)', rows)
        con.commit(); print(f'inserted {len(rows)} rows')
    con.close()


if __name__ == '__main__':
    main()
