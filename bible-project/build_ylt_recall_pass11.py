#!/usr/bin/env python3
"""U-14 YLT alignment recall pass, round 11 ('gloss-bridge-r11').

Design: ~/workspace/meqabyan-gloss-work/U14_ROUND11_DESIGN_2026-12-27.md
(Kit approved as written 2026-12-27). Target and base evidence as
rounds 5-10: uncovered words whose OSHB morph class is OUTSIDE
{A,D,N,V}, EXACT token match. Families 1-4 UNCHANGED from round 10:
(1) own gloss headwords, (2) own KJV tokens, (3) root-family
lexicon_ylt_rendering tokens, (4) empirical modal YLT rendering of the
word's own Strong's number (>50% share over >=10 aligned instances).

TWO new evidence families (design sections 3-4):

  #5 CROSS-VERSE EXACT-PHRASE TRANSFER: for a target word W in verse
     V, another verse V' containing the identical Hebrew word sequence
     (same pointed form, same preceding and following pointed forms --
     exact trigram; fallback: same following word only -- bigram)
     where W's counterpart is covered by an ELIGIBLE-provenance row.
     The YLT token aligned there is family-5 evidence for W.
     Eligible provenance (design section 3 cut, fixed 2026-12-27):
     labels {'bridged', 'propagated', 'gloss-bridge',
     'gloss-bridge-r2', 'gloss-bridge-r3'} -- the base anchored bridge
     plus U-11 round 1 and rounds 2-3. Rows from rounds >= 4 are NOT
     eligible sources: the transfer must not bootstrap on the
     pipeline's own later computed output.

  #6 VERSE-LEVEL LXX CORROBORATION (corroboration ONLY): the LXX
     verse crosswalked from W's verse (lxx_crosswalk, relation
     'same') contains a Greek word whose established English gloss
     (lxx_words.gloss) normalizes to the candidate token. Bag-of-verse
     evidence: it can corroborate, never carry -- a claim using #6
     must also carry family 4 or family 5 (in this builder #6 only
     ever appears as the second family of a path-B claim).

CLAIM PATHS (kept distinct for gate attribution):
  Path A (round-10 rule, unchanged): token attested by family 4 AND
     by >=1 of families 1-3.
  Path B (new): token attested by family 5 AND by >=1 of families
     1-4 or family 6.
A prediction whose token satisfies path A is attributed to A; a
prediction satisfying only path B is attributed to B (the new family).

Retained verbatim: one-to-one insert-only, never a held token
position, H3068 guard absolute, blank-Strong's excluded, round-6
duplicate-token competition guard, round-7 KJV-order anchoring (the
matcher is build_ylt_recall_pass7.match_verse7). Caps stepwise
0.15/0.30/0.50 only (round 8: wider windows add only FPs).

Gate (--gate): staged anchored -> U-11 -> U-12 -> U-13 -> round 4 ->
round 6 (cap 0.15) -> round 7 (cap 0.50) -> round 11 over the EXPANDED
eval/ylt_gold.tsv. A cap passes ONLY if ALL: combined precision >=
staged-through-round-7 base on that same expanded gold, round-11
standalone >= 0.4000, H3068 drift == 0. MINIMUM EXERCISE
(pre-registered, design section 5): the round-11 stage must make
>= 25 gold predictions at the chosen cap; a precision pass with
fewer is THIN -- reported, NOT applied (exit 4). No passing cap:
NOT applied (exit 3).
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
import build_ylt_recall_pass10 as R10

LABEL = 'gloss-bridge-r11'
CAP = 0.15
ELIGIBLE = {'bridged', 'propagated', 'gloss-bridge',
            'gloss-bridge-r2', 'gloss-bridge-r3'}
MIN_EXERCISE = 25
WORD_RE = re.compile(r"[a-z][a-z']+")
load_context5 = R5.load_context5
match_verse7 = R7.match_verse7
_toks = R10._toks


def load_families(con):
    """Per-word family token sets for families 1-4 (as pass 10)."""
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
    modal = R10.modal_by_strongs(con)
    fam = {}
    _ev5, _target, meta = load_context5(con)
    for wid, (rid, fseq, vseq, ss) in meta.items():
        fam_gloss = set()
        for s in ss:
            fam_gloss |= gloss_toks.get(s, set())
        fam_lex = (lex_group.get((rid, fseq, vseq), set()) | lex_form.get((rid, fseq), set())
                   | lex_root.get(rid, set()))
        fam[wid] = (fam_gloss, kjv_toks.get(wid, set()), fam_lex,
                    {modal[s] for s in ss if s in modal})
    return fam, meta


def load_transfer(con):
    """Family 5: wid -> set of transferred normalized tokens.

    Trigram sources (same preceding + following pointed forms) from
    another verse, covered by an eligible-provenance row; bigram
    fallback (same following pointed form) only when no trigram
    source exists anywhere.
    """
    cur = con.cursor()
    tok_rows = defaultdict(list)   # wid -> [(label, norm token)]
    verse_of = {}
    for wid, yw, _yp, lab in cur.execute(
            'SELECT word_id, ylt_word, ylt_word_pos, label FROM ylt_renderings'):
        tok_rows[wid].append((lab, B.norm_word(yw)))
    seq = defaultdict(list)
    for wid, vid, wpos, pointed in cur.execute(
            'SELECT word_id, verse_id, word_pos, pointed FROM words '
            'ORDER BY verse_id, word_pos'):
        seq[vid].append((wid, pointed))
        verse_of[wid] = vid
    tri = defaultdict(lambda: defaultdict(set))
    bi = defaultdict(lambda: defaultdict(set))
    for vid, ws in seq.items():
        pts = [p for _w, p in ws]
        for i, (wid, p) in enumerate(ws):
            elig = {t for lab, t in tok_rows.get(wid, [])
                    if lab in ELIGIBLE and t}
            if not elig:
                continue
            prev = pts[i - 1] if i > 0 else None
            nxt = pts[i + 1] if i + 1 < len(pts) else None
            tri[(prev, p, nxt)][vid] |= elig
            bi[(p, nxt)][vid] |= elig
    fam5 = {}
    for vid, ws in seq.items():
        pts = [p for _w, p in ws]
        for i, (wid, p) in enumerate(ws):
            prev = pts[i - 1] if i > 0 else None
            nxt = pts[i + 1] if i + 1 < len(pts) else None
            toks = set()
            for v2, ts in tri.get((prev, p, nxt), {}).items():
                if v2 != vid:
                    toks |= ts
            if not toks:
                for v2, ts in bi.get((p, nxt), {}).items():
                    if v2 != vid:
                        toks |= ts
            if toks:
                fam5[wid] = toks
    return fam5


def load_lxx(con):
    """Family 6: wid -> normalized English gloss tokens of the LXX
    verse(s) crosswalked ('same' relation) from the word's MT verse."""
    cur = con.cursor()
    verse_of = dict(cur.execute('SELECT word_id, verse_id FROM words'))
    lxx_of_mt = defaultdict(set)
    for mt, lx in cur.execute(
            "SELECT mt_verse_id, lxx_verse_id FROM lxx_crosswalk "
            "WHERE relation = 'same'"):
        lxx_of_mt[mt].add(lx)
    gloss_of_lxx = defaultdict(set)
    for vid, gloss in cur.execute(
            "SELECT verse_id, gloss FROM lxx_words "
            "WHERE gloss IS NOT NULL AND gloss <> ''"):
        gloss_of_lxx[vid] |= _toks(gloss)
    fam6 = {}
    for wid, vid in verse_of.items():
        toks = set()
        for lx in lxx_of_mt.get(vid, ()):
            toks |= gloss_of_lxx.get(lx, set())
        if toks:
            fam6[wid] = toks
    return fam6


def load_context11(con):
    """Returns (evA, evB, ev11, target, meta, fam5):
    evA = round-10 path-A eligible tokens per word;
    evB = path-B tokens (family 5 + >=1 of families 1-4 or 6);
    ev11 = evA | evB (what the matcher may claim)."""
    ev10, target, meta, _modal = R10.load_context10(con)
    fam, _meta2 = load_families(con)
    fam5 = load_transfer(con)
    fam6 = load_lxx(con)
    evB = {}
    for wid, t5 in fam5.items():
        if wid not in target:
            continue
        ss = meta[wid][3]
        if not ss or 'H3068' in ss:
            continue
        f1, f2, f3, f4 = fam.get(wid, (set(), set(), set(), set()))
        second = f1 | f2 | f3 | f4 | fam6.get(wid, set())
        keep = t5 & second
        if keep:
            evB[wid] = keep
    ev11 = {}
    for wid in set(ev10) | set(evB):
        ev11[wid] = ev10.get(wid, set()) | evB.get(wid, set())
    return ev10, evB, ev11, target, meta, fam5


def match_verse11(hw, yt_tokens, held_pos, covered_wids, ev11, target,
                  kjv_tokens=None, cap=None):
    rows = match_verse7(hw, yt_tokens, held_pos, covered_wids, ev11,
                        target, kjv_tokens=kjv_tokens, cap=cap)
    return [(wid, tok, pos, LABEL) for wid, tok, pos, _l in rows]


def attribute(rows, evA, evB):
    """Split predicted rows into path A / path B-only counts."""
    a = b = 0
    for wid, tok, _pos, _l in rows:
        nt = B.norm_word(tok)
        if nt in evA.get(wid, set()):
            a += 1
        elif nt in evB.get(wid, set()):
            b += 1
    return a, b


def derive_new_rows(con, limit_words=None, cap=None):
    cap = CAP if cap is None else cap
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    _evA, _evB, ev11, target, _meta, _fam5 = load_context11(con)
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
        vr = match_verse11(hw, B.tokenize(ylt[key]), held[key], covered,
                           ev11, target, kjv_tokens=kjv.get(key, []), cap=cap)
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
    evA, evB, ev11, _t11, _m11, _fam5 = load_context11(con)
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
    print(f'gate: staged-through-r7 combined pred={len(staged)} tp={len(staged & G)} precision={base_prec:.4f} (round-11 combined must be >= this)')
    print(f'gate: r11 standalone must be >= 0.4000; exercise (r11 predictions) must be >= {MIN_EXERCISE} (pre-registered)')
    results = {}
    for cap in caps:
        r11 = set(); rows11 = []
        for v in verses:
            held, covered = per_verse[v]
            vr = match_verse11(heb[v], B.tokenize(ylt[v]), held, covered, ev11, target, kjv_tokens=kjv[v], cap=cap)
            rows11.extend(vr)
            for wid, _y, yp, _l in vr:
                r11.add((wid, yp))
        combined = staged | r11
        allstages = (r1_pred | r2_pred | r3_pred | r4_pred | r6_pred | r7_pred | r11)
        drift = sum(1 for (wid, p) in allstages if wid in h3068 and p not in gold.get(wid, set()))
        pa, pb = attribute(rows11, evA, evB)
        ok = (prec(combined) >= base_prec and prec(r11) >= 0.4000 and drift == 0)
        results[cap] = (r11, prec(combined), drift, ok, pa, pb)
        print(f'gate cap={cap:.2f}: r11 pred={len(r11)} tp={len(r11 & G)} standalone={prec(r11):.4f} (require >=0.4000) combined pred={len(combined)} tp={len(combined & G)} precision={prec(combined):.4f} (require >={base_prec:.4f}) H3068 drift={drift} exercise={len(r11)} pathA={pa} pathB={pb} -> {"PASS" if ok else "FAIL"}')
    passing = [c for c in caps if results[c][3]]
    chosen = None; thin = False
    for c in sorted(passing, reverse=True):
        if len(results[c][0]) >= MIN_EXERCISE:
            chosen = c; break
    if chosen is None and passing:
        thin = True
    print('gate chosen widest passing cap with exercise >= 25:', chosen)
    if thin:
        print(f'THIN: precision passed at caps {passing} but round-11 exercise < {MIN_EXERCISE} at every passing cap -- NOT applied (design section 5)')
    return chosen, thin, results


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
        chosen, thin, _res = run_gate(a.db, a.gold, caps)
        if chosen is not None:
            sys.exit(0)
        sys.exit(4 if thin else 3)
    con = sqlite3.connect(a.db)
    rows, stats = derive_new_rows(con, limit_words=a.limit, cap=a.cap)
    print(f"verses with uncovered words processed: {stats['verses']}")
    print(f"new gloss-bridge-r11 rows (cap={a.cap}): {len(rows)}; words repaired: {len({r[0] for r in rows})}")
    if a.dry_run:
        print('dry-run: wrote nothing; sample:')
        for r in rows[:20]: print(' ', r)
    else:
        con.cursor().executemany('INSERT INTO ylt_renderings (word_id, ylt_word, ylt_word_pos, label) VALUES (?,?,?,?)', rows)
        con.commit(); print(f'inserted {len(rows)} rows')
    con.close()


if __name__ == '__main__':
    main()
