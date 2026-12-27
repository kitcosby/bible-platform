#!/usr/bin/env python3
"""U-14 YLT alignment recall pass, round 10 ('gloss-bridge-r10').

Target and base evidence as rounds 5-7: uncovered words whose OSHB
morph class is OUTSIDE {A,D,N,V}, EXACT token match. Base families
(unchanged): (1) own gloss headwords, (2) own KJV tokens, (3)
root-family lexicon_ylt_rendering tokens.

ONE new evidence family #4 -- EMPIRICAL STRONG'S-LEVEL RENDERING:
the empirical YLT rendering distribution of the word's own Strong's
number, computed corpus-wide from the already-shipped ylt_renderings
joined on words.strongs. A token counts as family-4 evidence for a
Strong's number only if it is that number's MODAL YLT token (normalized)
with >50% share over >=10 aligned instances.

A claim requires >=2 of the now-4 families INCLUDING family 4 (so a
token must be the modal rendering AND be attested by >=1 of families
1-3). Retained verbatim: one-to-one insert-only, never a held token
position, H3068 guard absolute, blank-Strong's excluded, round-6
duplicate-token competition guard, round-7 KJV-order anchoring (the
matcher is build_ylt_recall_pass7.match_verse7, relabeled). Caps
stepwise 0.15/0.30/0.50 only (round 8: wider windows add only FPs).

Gate (--gate): staged anchored -> U-11 -> U-12 -> U-13 -> round 4 ->
round 6 (cap 0.15) -> round 7 (cap 0.50) -> round 10 over the EXPANDED
eval/ylt_gold.tsv. A cap passes ONLY if ALL: combined precision >=
staged-through-round-7 base on that same expanded gold, round-10
standalone >= 0.4000, H3068 drift == 0. If no cap passes, NOT applied
(round-5/8/9 precedent).
Usage: --gate [--caps 0.15,0.30,0.50] | [--cap X] [--limit N] [--dry-run]
Status: COMPUTED best-effort, NOT authoritative.
"""
import argparse, os, re, sqlite3, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B
import build_ylt_recall_pass as R1
import build_ylt_recall_pass2 as R2
import build_ylt_recall_pass4 as R4
import build_ylt_recall_pass5 as R5
import build_ylt_recall_pass6 as R6
import build_ylt_recall_pass7 as R7

LABEL = 'gloss-bridge-r10'
CAP = 0.15
WORD_RE = re.compile(r"[a-z][a-z']+")
load_context5 = R5.load_context5
match_verse7 = R7.match_verse7


def _toks(text):
    return {t for t in WORD_RE.findall((text or '').lower()) if len(t) >= 2}


def modal_by_strongs(con):
    """strongs -> modal normalized YLT token, if >50% share, n>=10."""
    counts = defaultdict(Counter); totals = Counter()
    cur = con.cursor()
    strongs_of = {}
    for wid, ss in cur.execute('SELECT word_id, strongs FROM words'):
        strongs_of[wid] = B.multi_strongs(ss)
    for wid, yw in cur.execute('SELECT word_id, ylt_word FROM ylt_renderings'):
        nt = B.norm_word(yw)
        if not nt:
            continue
        for s in strongs_of.get(wid, ()):
            counts[s][nt] += 1; totals[s] += 1
    modal = {}
    for s, c in counts.items():
        if totals[s] < 10:
            continue
        tok, n = c.most_common(1)[0]
        if n / totals[s] > 0.50:
            modal[s] = tok
    return modal


def load_context10(con):
    """Returns (ev10, target, meta, modal): ev10 maps word_id -> tokens
    attested by family 4 (modal for one of the word's Strong's numbers)
    AND by >=1 of families 1-3."""
    _ev5, target, meta = load_context5(con)
    cur = con.cursor()
    gloss_toks = defaultdict(set)
    for s, gloss in cur.execute('SELECT strongs, gloss FROM glosses'):
        gloss_toks[s] |= _toks(gloss)
    kjv_toks = defaultdict(set)
    for wid, kw in cur.execute('SELECT word_id, kjv_word FROM kjv_renderings'):
        kjv_toks[wid] |= _toks(kw)
    lex_group, lex_form, lex_root = defaultdict(set), defaultdict(set), defaultdict(set)
    for rid, fseq, vseq, rendering in cur.execute(
            'SELECT root_id, root_form_seq, vowel_seq, rendering FROM lexicon_ylt_rendering'):
        toks = _toks(rendering)
        lex_group[(rid, fseq, vseq)] |= toks; lex_form[(rid, fseq)] |= toks; lex_root[rid] |= toks
    modal = modal_by_strongs(con)
    ev10 = {}
    for wid, (rid, fseq, vseq, ss) in meta.items():
        if wid not in target or not ss or 'H3068' in ss:
            continue
        fam4 = {modal[s] for s in ss if s in modal}
        if not fam4:
            continue
        fam_gloss = set()
        for s in ss:
            fam_gloss |= gloss_toks.get(s, set())
        fam_lex = (lex_group.get((rid, fseq, vseq), set()) | lex_form.get((rid, fseq), set())
                   | lex_root.get(rid, set()))
        base = fam_gloss | kjv_toks.get(wid, set()) | fam_lex
        keep = fam4 & base
        if keep:
            ev10[wid] = keep
    return ev10, target, meta, modal


def match_verse10(hw, yt_tokens, held_pos, covered_wids, ev10, target,
                  kjv_tokens=None, cap=None):
    rows = match_verse7(hw, yt_tokens, held_pos, covered_wids, ev10,
                        target, kjv_tokens=kjv_tokens, cap=cap)
    return [(wid, tok, pos, LABEL) for wid, tok, pos, _l in rows]


def derive_new_rows(con, limit_words=None, cap=None):
    cap = CAP if cap is None else cap
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    ev10, target, _meta, _modal = load_context10(con)
    ylt, kjv, heb = B.load_data(cur)
    held = defaultdict(set); covered = set(); key_of_wid = {}
    for r in cur.execute('SELECT w.word_id, v.book_id, v.chapter, v.verse '
                         'FROM main.words w JOIN verses v ON v.verse_id = w.verse_id'):
        key_of_wid[r[0]] = (r[1], r[2], r[3])
    for wid, pos in cur.execute('SELECT word_id, ylt_word_pos FROM ylt_renderings'):
        covered.add(wid); held[key_of_wid[wid]].add(pos)
    rows = []; stats = {'verses': 0, 'words_repaired': 0}; targets_seen = 0
    for key in sorted(set(ylt) & set(heb)):
        hw = heb[key]
        if not any(w['word_id'] not in covered for w in hw):
            continue
        stats['verses'] += 1
        vr = match_verse10(hw, B.tokenize(ylt[key]), held[key], covered,
                           ev10, target, kjv_tokens=kjv.get(key, []), cap=cap)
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
    ev10, _t10, _m10, _modal = load_context10(con)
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
        for wid, _y, yp, _l in anchored: base_pred.add((wid, yp))
        r1 = R1.match_verse(heb[v], B.tokenize(ylt[v]), held, covered, gstems, kstems, None)
        for wid, _y, yp, _l in r1: r1_pred.add((wid, yp))
        held2 = held | {yp for _w, _y, yp, _l in r1}; covered2 = covered | {wid for wid, _y, _p, _l in r1}
        r2 = R2.match_verse2(heb[v], B.tokenize(ylt[v]), held2, covered2, ev2, content)
        for wid, _y, yp, _l in r2: r2_pred.add((wid, yp))
        held3 = held2 | {yp for _w, _y, yp, _l in r2}; covered3 = covered2 | {wid for wid, _y, _p, _l in r2}
        r3 = R4.match_verse4(heb[v], B.tokenize(ylt[v]), held3, covered3, ev2, content, cap=0.50)
        for wid, _y, yp, _l in r3: r3_pred.add((wid, yp))
        held4 = held3 | {yp for _w, _y, yp, _l in r3}; covered4 = covered3 | {wid for wid, _y, _p, _l in r3}
        r4 = R4.match_verse4(heb[v], B.tokenize(ylt[v]), held4, covered4, ev2, content, cap=1.00)
        for wid, _y, yp, _l in r4: r4_pred.add((wid, yp))
        held5 = held4 | {yp for _w, _y, yp, _l in r4}; covered5 = covered4 | {wid for wid, _y, _p, _l in r4}
        r6 = R6.match_verse6(heb[v], B.tokenize(ylt[v]), held5, covered5, ev5, target, cap=0.15)
        for wid, _y, yp, _l in r6: r6_pred.add((wid, yp))
        held6 = held5 | {yp for _w, _y, yp, _l in r6}; covered6 = covered5 | {wid for wid, _y, _p, _l in r6}
        r7 = match_verse7(heb[v], B.tokenize(ylt[v]), held6, covered6, ev5, target, kjv_tokens=kjv[v], cap=0.50)
        for wid, _y, yp, _l in r7: r7_pred.add((wid, yp))
        per_verse[v] = (held6 | {yp for _w, _y, yp, _l in r7},
                        covered6 | {wid for wid, _y, _p, _l in r7})
    con.close()
    def prec(p): return len(p & G) / len(p) if p else 0.0
    staged = base_pred | r1_pred | r2_pred | r3_pred | r4_pred | r6_pred | r7_pred
    base_prec = prec(staged)
    print(f'gate: anchored pred={len(base_pred)} tp={len(base_pred & G)} precision={prec(base_pred):.4f}')
    for nm, pr in (('r1', r1_pred), ('r2', r2_pred), ('r3', r3_pred), ('r4', r4_pred), ('r6', r6_pred), ('r7', r7_pred)):
        print(f'gate: {nm} pred={len(pr)} tp={len(pr & G)} precision={prec(pr):.4f}')
    print(f'gate: staged-through-r7 combined pred={len(staged)} tp={len(staged & G)} precision={base_prec:.4f} (round-10 combined must be >= this)')
    print(f'gate: r10 standalone must be >= 0.4000 (round 7 recorded)')
    results = {}
    for cap in caps:
        r10 = set()
        for v in verses:
            held, covered = per_verse[v]
            for wid, _y, yp, _l in match_verse10(heb[v], B.tokenize(ylt[v]), held, covered, ev10, target, kjv_tokens=kjv[v], cap=cap):
                r10.add((wid, yp))
        combined = staged | r10
        allstages = (r1_pred | r2_pred | r3_pred | r4_pred | r6_pred | r7_pred | r10)
        drift = sum(1 for (wid, p) in allstages if wid in h3068 and p not in gold.get(wid, set()))
        ok = (prec(combined) >= base_prec and prec(r10) >= 0.4000 and drift == 0)
        results[cap] = (r10, prec(combined), drift, ok)
        print(f'gate cap={cap:.2f}: r10 pred={len(r10)} tp={len(r10 & G)} standalone={prec(r10):.4f} (require >=0.4000) combined pred={len(combined)} tp={len(combined & G)} precision={prec(combined):.4f} (require >={base_prec:.4f}) H3068 drift={drift} -> {"PASS" if ok else "FAIL"}')
    passing = [c for c in caps if results[c][3]]
    chosen = max(passing) if passing else None
    print('gate chosen widest passing cap:', chosen)
    return chosen


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--db', required=True)
    ap.add_argument('--gold', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eval', 'ylt_gold.tsv'))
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
    print(f"new gloss-bridge-r10 rows (cap={a.cap}): {len(rows)}; words repaired: {len({r[0] for r in rows})}")
    if a.dry_run:
        print('dry-run: wrote nothing; sample:')
        for r in rows[:20]: print(' ', r)
    else:
        con.cursor().executemany('INSERT INTO ylt_renderings (word_id, ylt_word, ylt_word_pos, label) VALUES (?,?,?,?)', rows)
        con.commit(); print(f'inserted {len(rows)} rows')
    con.close()


if __name__ == '__main__':
    main()
