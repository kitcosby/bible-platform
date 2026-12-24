#!/usr/bin/env python3
"""U-14 YLT alignment recall pass, round 7 ('gloss-bridge-r7').

Same target class and evidence standard as rounds 5-6: uncovered words
whose OSHB morph class is OUTSIDE the content set {A,D,N,V}, claimed
only on EXACT token match with the token attested by >=2 of the 3
evidence families (own gloss headwords, own KJV tokens, root-family
lexicon_ylt_rendering tokens). Round-6 duplicate-token competition
guard retained, with ONE new method element:

  KJV-ORDER ANCHORING: where a normalized token is a candidate for
  >=2 different uncovered target words in the same verse (the case
  round 6's guard withheld entirely), the word's KJV rendering
  position in the verse is used as a secondary positional anchor.
  For each competing candidate, the anchor distance is the distance
  between the candidate YLT position's relative position and the
  relative position of the nearest KJV token in the verse that
  (a) normalizes to the same token and (b) carries a Strong's number
  of the candidate word. A claim is made ONLY when exactly one
  competing candidate has an anchor distance <= cap and it is
  strictly the smallest anchor distance among the competitors.
  Otherwise the round-6 guard still applies: no claim for that
  token in that verse. Picking without a unique anchor is a guess,
  and this pipeline never guesses.

Rules (non-negotiable, as U-11..U-14):
  * INSERT-ONLY; one-to-one; never a held token position.
  * H3068 guard absolute: NO claims at all for H3068 words.
  * Blank-Strong's words excluded (documented U-10 remainder).
  * New rows labeled 'gloss-bridge-r7'.

Gate (--gate): staged anchored -> U-11 -> U-12(r2 cap .20) ->
U-13(r4 matcher cap .50) -> round 4 (cap 1.00) -> round 6 (cap 0.15,
its selected operating cap) -> round 7 (cap) over the EXPANDED
eval/ylt_gold.tsv; require combined precision >= 0.8027 (round 6's
operating point; absolute floor 0.7923) and H3068 drift == 0.
Usage: --gate [--caps 0.10,0.15,0.20,0.30,0.50] | [--cap X]
       [--limit N] [--dry-run]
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

LABEL = 'gloss-bridge-r7'
CAP = 0.10
load_context5 = R5.load_context5


def _kjv_anchor_dist(w, pos, ntok, kjv_tokens, n_ylt):
    """Distance between candidate YLT pos and nearest matching KJV pos.

    kjv_tokens: list of (kjv_word, strongs_set) in verse order.
    A KJV token anchors this candidate only if it normalizes to ntok
    and its Strong's set intersects the word's Strong's set.
    Returns None when no anchor exists.
    """
    if not kjv_tokens:
        return None
    rel_y = (pos - 1) / max(1, n_ylt)
    best = None
    for i, (kw, ks) in enumerate(kjv_tokens):
        if B.norm_word(kw) != ntok:
            continue
        if not (ks & w['strongs']):
            continue
        d = abs(i / max(1, len(kjv_tokens)) - rel_y)
        if best is None or d < best:
            best = d
    return best


def match_verse7(hw, yt_tokens, held_pos, covered_wids, ev5, target,
                 kjv_tokens=None, cap=None):
    cap = CAP if cap is None else cap
    n_heb, n_ylt = len(hw), len(yt_tokens)
    if not n_heb or not n_ylt:
        return []
    by_wid = {w['word_id']: w for w in hw}
    cands = []
    for w in hw:
        wid = w['word_id']
        if wid in covered_wids or wid not in target:
            continue
        if not w['strongs']:
            continue  # blank-Strong's excluded
        if 'H3068' in w['strongs']:
            continue  # H3068 guard absolute
        ev = ev5.get(wid)
        if not ev:
            continue
        rel_h = (w['word_pos'] - 1) / max(1, n_heb)
        for pos in range(1, n_ylt + 1):
            if pos in held_pos:
                continue
            tok = yt_tokens[pos - 1]
            ntok = B.norm_word(tok)
            if ntok not in ev:
                continue  # exact token match only
            d = abs(rel_h - (pos - 1) / max(1, n_ylt))
            if d <= cap:
                cands.append((d, wid, pos, ntok))
    # Duplicate-token competition: group candidates by token.
    wids_by_tok = defaultdict(set)
    for _d, wid, _pos, ntok in cands:
        wids_by_tok[ntok].add(wid)
    ambiguous = {t for t, ws in wids_by_tok.items() if len(ws) > 1}
    keep = [c for c in cands if c[3] not in ambiguous]
    # KJV-order anchoring rescue: for each ambiguous token, keep a
    # candidate only if it is the UNIQUE anchored winner.
    for ntok in ambiguous:
        group = [c for c in cands if c[3] == ntok]
        scored = []
        for d, wid, pos, t in group:
            ad = _kjv_anchor_dist(by_wid[wid], pos, ntok,
                                  kjv_tokens or [], n_ylt)
            scored.append((ad, d, wid, pos, t))
        anchored = [s for s in scored if s[0] is not None and s[0] <= cap]
        if not anchored:
            continue
        anchored.sort(key=lambda s: (s[0], s[1], s[2], s[3]))
        best_ad = anchored[0][0]
        winners = [s for s in anchored if s[0] == best_ad]
        # unique winner required: one candidate word at the best anchor
        if len({s[2] for s in winners}) != 1:
            continue
        # keep only the winner's best (smallest rel-pos distance) claim
        wgroup = sorted([s for s in winners], key=lambda s: (s[1], s[3]))
        _ad, d, wid, pos, t = wgroup[0]
        keep.append((d, wid, pos, t))
    keep.sort()
    used_w, used_p, rows = set(), set(), []
    tok_of = {i + 1: t for i, t in enumerate(yt_tokens)}
    for _d, wid, pos, _ntok in keep:
        if wid in used_w or pos in used_p:
            continue
        used_w.add(wid); used_p.add(pos)
        rows.append((wid, tok_of[pos], pos, LABEL))
    return rows


def derive_new_rows(con, limit_words=None, cap=None):
    cap = CAP if cap is None else cap
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    ev5, target, _meta = load_context5(con)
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
        vr = match_verse7(hw, B.tokenize(ylt[key]), held[key], covered,
                          ev5, target, kjv_tokens=kjv.get(key, []),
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
    ylt, kjv, heb = B.load_data(cur)
    gold, verses, h3068 = B.load_gold(gold_path)
    G = {(w, p) for w, ps in gold.items() for p in ps}
    base_pred, r1_pred, r2_pred, r3_pred, r4_pred, r6_pred = \
        set(), set(), set(), set(), set(), set()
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
        per_verse[v] = (held5 | {yp for _w, _y, yp, _l in r6},
                        covered5 | {wid for wid, _y, _p, _l in r6})
    con.close()

    def prec(p):
        return len(p & G) / len(p) if p else 0.0
    base_combined = base_pred | r1_pred | r2_pred | r3_pred | r4_pred \
        | r6_pred
    print(f'gate: anchored pred={len(base_pred)} tp={len(base_pred & G)} '
          f'precision={prec(base_pred):.4f}')
    for nm, pr in (('r1', r1_pred), ('r2', r2_pred), ('r3', r3_pred),
                   ('r4', r4_pred), ('r6', r6_pred)):
        print(f'gate: {nm} pred={len(pr)} tp={len(pr & G)} '
              f'precision={prec(pr):.4f}')
    print(f'gate: staged-through-r6 combined pred={len(base_combined)} '
          f'tp={len(base_combined & G)} precision={prec(base_combined):.4f}')
    results = {}
    for cap in caps:
        r7 = set()
        for v in verses:
            held, covered = per_verse[v]
            for wid, _y, yp, _l in match_verse7(
                    heb[v], B.tokenize(ylt[v]), held, covered, ev5, target,
                    kjv_tokens=kjv[v], cap=cap):
                r7.add((wid, yp))
        combined = base_combined | r7
        drift = sum(1 for (wid, p) in
                    (r1_pred | r2_pred | r3_pred | r4_pred | r6_pred | r7)
                    if wid in h3068 and p not in gold.get(wid, set()))
        ok = prec(combined) >= 0.8027 and drift == 0
        results[cap] = (r7, prec(combined), drift, ok)
        print(f'gate cap={cap:.2f}: r7 pred={len(r7)} tp={len(r7 & G)} '
              f'standalone={prec(r7):.4f} combined pred={len(combined)} '
              f'tp={len(combined & G)} precision={prec(combined):.4f} '
              f'(require >=0.8027; floor 0.7923) H3068 drift={drift} '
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
    ap.add_argument('--caps', default='0.10,0.15,0.20,0.30,0.50')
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
    print(f"new gloss-bridge-r7 rows (cap={a.cap}): {len(rows)}; "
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
