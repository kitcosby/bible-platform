#!/usr/bin/env python3
"""U-14 YLT alignment recall pass, round 5 ('gloss-bridge-r5').

Targets the one large class never attempted in U-11..U-14 rounds 1-4:
uncovered words whose OSHB morph class (morph_patterns pattern char 1)
is OUTSIDE the content set {A,D,N,V} -- prepositions, conjunctions,
particles, pronouns, etc. (38,575 words at the round-5 re-census, after
the standing precedence: H3068-guarded and blank-Strong's words are
classified separately and are NOT targeted here).

Evidence strictness (changed from rounds 2-4, per plan): three families,
all EXACT token match (normalized lowercase token, no stemming -- function
words are closed-class and stemming is ambiguous for them):
  1. the word's own Strong's/BDB gloss headword tokens (glosses table),
  2. the word's own KJV rendering tokens (kjv_renderings),
  3. root-family renderings from lexicon_ylt_rendering (exact group,
     same form, and same root unions, as in round 2).
A candidate YLT token must be attested by at least 2 of the 3 families.
There is NO closed-class FUNCTION ban in this round: the target words
ARE function words, so their legitimate YLT tokens are function tokens.

Rules (non-negotiable, as U-11..U-14):
  * INSERT-ONLY; one-to-one; never a held token position.
  * H3068 guard absolute: NO claims at all for H3068 words.
  * Blank-Strong's words excluded (documented U-10 remainder).
  * New rows labeled 'gloss-bridge-r5'.
  * Window caps tried stepwise 0.20/0.30/0.50 (gate mode).

Gate (--gate): staged anchored -> U-11 -> U-12(r2 cap .20) -> U-13(r4
matcher cap .50) -> round 4 (cap 1.00) -> round 5 (cap) over
eval/ylt_gold.tsv; require combined precision >= 0.8009 (round-4
operating point; absolute floor 0.7923) and H3068 drift == 0.
Usage: --gate [--caps 0.20,0.30,0.50] | [--cap X] [--limit N] [--dry-run]
Status: COMPUTED best-effort, NOT authoritative.
"""
import argparse, os, re, sqlite3, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B
import build_ylt_recall_pass as R1
import build_ylt_recall_pass2 as R2
import build_ylt_recall_pass4 as R4

LABEL = 'gloss-bridge-r5'
CAP = 0.20
CONTENT_POS = {'A', 'D', 'N', 'V'}
WORD_RE = re.compile(r"[a-z][a-z']+")


def _toks(text):
    return {t for t in WORD_RE.findall((text or '').lower()) if len(t) >= 2}


def load_context5(con):
    """Exact-token >=2-of-3 evidence for non-content words.

    Returns (ev5, target, meta): ev5 maps word_id -> set of exact
    normalized tokens attested by >=2 families; target is the set of
    word_ids whose morph class is outside {A,D,N,V}; meta as R2's
    (wid -> (root_id, root_form_seq, root_vowel_seq, strongs set)).
    """
    cur = con.cursor()
    meta = {}
    target = set()
    for wid, rid, fseq, vseq, strongs, pat in cur.execute(
            'SELECT w.word_id, w.root_id, w.root_form_seq, '
            'w.root_vowel_seq, w.strongs, m.pattern FROM main.words w '
            'LEFT JOIN morph_patterns m '
            'ON m.pattern_id = w.morph_pattern_id'):
        meta[wid] = (rid, fseq, vseq, set(B.multi_strongs(strongs)))
        if not (pat and len(pat) > 1 and pat[1] in CONTENT_POS):
            target.add(wid)

    # family 1: own gloss headword tokens (exact, no STOP/stem filtering
    # beyond token shape -- function-word glosses ARE stop-like words)
    gloss_toks = defaultdict(set)
    for s, gloss in cur.execute('SELECT strongs, gloss FROM glosses'):
        gloss_toks[s] |= _toks(gloss)
    # family 2: own KJV rendering tokens (exact)
    kjv_toks = defaultdict(set)
    for wid, kw in cur.execute(
            'SELECT word_id, kjv_word FROM kjv_renderings'):
        kjv_toks[wid] |= _toks(kw)
    # family 3: root-family lexicon_ylt_rendering tokens (exact)
    lex_group, lex_form, lex_root = defaultdict(set), defaultdict(set), \
        defaultdict(set)
    for rid, fseq, vseq, rendering in cur.execute(
            'SELECT root_id, root_form_seq, vowel_seq, rendering '
            'FROM lexicon_ylt_rendering'):
        toks = _toks(rendering)
        lex_group[(rid, fseq, vseq)] |= toks
        lex_form[(rid, fseq)] |= toks
        lex_root[rid] |= toks

    ev5 = {}
    for wid, (rid, fseq, vseq, ss) in meta.items():
        if wid not in target or not ss or 'H3068' in ss:
            continue
        fam_gloss = set()
        for s in ss:
            fam_gloss |= gloss_toks.get(s, set())
        fam_kjv = kjv_toks.get(wid, set())
        fam_lex = (lex_group.get((rid, fseq, vseq), set())
                   | lex_form.get((rid, fseq), set())
                   | lex_root.get(rid, set()))
        ev = {t for t in fam_gloss | fam_kjv | fam_lex
              if (t in fam_gloss) + (t in fam_kjv) + (t in fam_lex) >= 2}
        if ev:
            ev5[wid] = ev
    return ev5, target, meta


def match_verse5(hw, yt_tokens, held_pos, covered_wids, ev5, target,
                 cap=None):
    cap = CAP if cap is None else cap
    n_heb, n_ylt = len(hw), len(yt_tokens)
    if not n_heb or not n_ylt:
        return []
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
            if B.norm_word(tok) not in ev:
                continue  # exact token match only
            d = abs(rel_h - (pos - 1) / max(1, n_ylt))
            if d <= cap:
                cands.append((d, wid, pos))
    cands.sort()
    used_w, used_p, rows = set(), set(), []
    tok_of = {i + 1: t for i, t in enumerate(yt_tokens)}
    for _d, wid, pos in cands:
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
        vr = match_verse5(hw, B.tokenize(ylt[key]), held[key], covered,
                          ev5, target, cap=cap)
        if limit_words is not None:
            keep = []
            for r in vr:
                if targets_seen >= limit_words:
                    break
                keep.append(r); targets_seen += 1
            vr = keep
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
    base_pred, r1_pred, r2_pred, r3_pred, r4_pred = \
        set(), set(), set(), set(), set()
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
        per_verse[v] = (held4 | {yp for _w, _y, yp, _l in r4},
                        covered4 | {wid for wid, _y, _p, _l in r4})
    con.close()

    def prec(p):
        return len(p & G) / len(p) if p else 0.0
    base_combined = base_pred | r1_pred | r2_pred | r3_pred | r4_pred
    print(f'gate: anchored pred={len(base_pred)} tp={len(base_pred & G)} '
          f'precision={prec(base_pred):.4f}')
    for nm, pr in (('r1', r1_pred), ('r2', r2_pred), ('r3', r3_pred),
                   ('r4', r4_pred)):
        print(f'gate: {nm} pred={len(pr)} tp={len(pr & G)} '
              f'precision={prec(pr):.4f}')
    print(f'gate: anchored+r1+r2+r3+r4 combined pred={len(base_combined)} '
          f'tp={len(base_combined & G)} precision={prec(base_combined):.4f}')
    results = {}
    for cap in caps:
        r5 = set()
        for v in verses:
            held, covered = per_verse[v]
            for wid, _y, yp, _l in match_verse5(
                    heb[v], B.tokenize(ylt[v]), held, covered, ev5, target,
                    cap=cap):
                r5.add((wid, yp))
        combined = base_combined | r5
        drift = sum(1 for (wid, p) in
                    (r1_pred | r2_pred | r3_pred | r4_pred | r5)
                    if wid in h3068 and p not in gold.get(wid, set()))
        ok = prec(combined) >= 0.8009 and drift == 0
        results[cap] = (r5, prec(combined), drift, ok)
        print(f'gate cap={cap:.2f}: r5 pred={len(r5)} tp={len(r5 & G)} '
              f'standalone={prec(r5):.4f} combined pred={len(combined)} '
              f'tp={len(combined & G)} precision={prec(combined):.4f} '
              f'(require >=0.8009; floor 0.7923) H3068 drift={drift} '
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
    ap.add_argument('--caps', default='0.20,0.30,0.50')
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
    print(f"new gloss-bridge-r5 rows (cap={a.cap}): {len(rows)}; "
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
