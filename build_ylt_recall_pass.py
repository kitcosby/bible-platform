#!/usr/bin/env python3
"""U-11 YLT alignment recall pass ('gloss-bridge').

Bridges Hebrew words with ZERO existing ylt_renderings rows by matching
still-unclaimed YLT tokens in the same verse against:
  * the word's Strong's/BDB gloss headwords (glosses table, public-domain
    BDB + Strong's Hebrew dictionary), and
  * the word's own KJV rendering stems (kjv_renderings).

Rules (non-negotiable):
  * INSERT-ONLY; existing rows never modified/deleted.
  * One-to-one only: each uncovered word gains at most one row; each YLT
    token position is claimed at most once, and never a position already
    held by an existing ylt_renderings row.
  * Position-window constrained: |relative verse position of the Hebrew
    word - relative position of the YLT token| <= 0.20 (the anchored
    bridge's cap).
  * H3068 guard retained: a word whose Strong's includes H3068 may only
    take YLT tokens in DIVINE_GUARD['H3068'].
  * Blank-Strong's words are attempted only via KJV-rendering stem
    evidence (their gloss evidence does not exist); words with no
    evidence are skipped -- never guessed.
  * New rows are labeled 'gloss-bridge'.

Gate (--gate): simulates the pass on the gold-set verses on top of the
anchored bridge's predictions and requires combined anchored precision
>= 0.7923 (v2 baseline) and H3068 drift == 0. No DB writes in gate mode.

Usage:
  build_ylt_recall_pass.py --db PATH --gate [--gold PATH]
  build_ylt_recall_pass.py --db PATH [--limit N] [--dry-run]
Status: COMPUTED best-effort, NOT authoritative (NOTATION_LEDGER U-11).
"""
import argparse, csv, os, re, sqlite3, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B

CAP = 0.20
STOP = {'a','an','the','of','to','and','or','in','is','it','its','as','by',
        'for','from','with','that','this','he','she','they','i','thou',
        'thee','thy','ye','be','being','used','etc','one','also'}
WORD_RE = re.compile(r"[a-z][a-z']+")

def gloss_stems(cur):
    """strongs -> set of stems from BDB + Strong's gloss headwords."""
    out = defaultdict(set)
    for s, gloss in cur.execute('SELECT strongs, gloss FROM glosses'):
        for tok in WORD_RE.findall(gloss.lower()):
            if tok in STOP or len(tok) < 3:
                continue
            out[s].add(B.stem(tok))
    return out

def kjv_stems(cur):
    out = defaultdict(set)
    for wid, kw in cur.execute('SELECT word_id, kjv_word FROM kjv_renderings'):
        for tok in WORD_RE.findall(kw.lower()):
            if len(tok) >= 2:
                out[wid].add(B.stem(tok))
    return out

def evidence_stems(wid, strongs_set, gstems, kstems):
    ev = set(kstems.get(wid, ()))
    for s in strongs_set:
        ev |= gstems.get(s, set())
    return ev

def match_verse(hw, yt_tokens, held_pos, covered_wids, gstems, kstems,
                strongs_of):
    """One-to-one gloss-bridge matching for one verse.

    hw: list of dicts {word_id, word_pos, strongs(set)} (build_ylt_align shape)
    held_pos: set of 1-based YLT positions already claimed
    covered_wids: word_ids that already have >=1 rendering (skip)
    Returns list of (word_id, ylt_word, ylt_word_pos, 'gloss-bridge').
    """
    n_heb, n_ylt = len(hw), len(yt_tokens)
    if not n_heb or not n_ylt:
        return []
    cands = []  # (dist, wid, pos)
    for w in hw:
        wid = w['word_id']
        if wid in covered_wids:
            continue
        ev = evidence_stems(wid, w['strongs'], gstems, kstems)
        if not ev:
            continue
        rel_h = (w['word_pos'] - 1) / max(1, n_heb)
        for pos in range(1, n_ylt + 1):
            if pos in held_pos:
                continue
            tok = yt_tokens[pos - 1]
            if 'H3068' in w['strongs'] and \
                    B.norm_word(tok) not in B.DIVINE_GUARD['H3068']:
                continue
            if B.stem(tok) not in ev:
                continue
            d = abs(rel_h - (pos - 1) / max(1, n_ylt))
            if d <= CAP:
                cands.append((d, wid, pos))
    cands.sort()
    used_w, used_p, rows = set(), set(), []
    tok_of = {i + 1: t for i, t in enumerate(yt_tokens)}
    for _d, wid, pos in cands:
        if wid in used_w or pos in used_p:
            continue
        used_w.add(wid); used_p.add(pos)
        rows.append((wid, tok_of[pos], pos, 'gloss-bridge'))
    return rows

def load_context(con):
    cur = con.cursor()
    gstems = gloss_stems(cur)
    kstems = kjv_stems(cur)
    return gstems, kstems

def derive_new_rows(con, limit_words=None):
    """Independent-derivation entry point (also used by verify_u11.py)."""
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    gstems, kstems = load_context(con)
    ylt, kjv, heb = B.load_data(cur)
    held = defaultdict(set)
    covered = set()
    for wid, pos in cur.execute(
            'SELECT y.word_id, y.ylt_word_pos FROM ylt_renderings y'):
        covered.add(wid)
    # held positions per verse keyed by (book, chapter, verse);
    # main.words because load_data installed a TEMP VIEW named words.
    key_of_wid = {}
    for r in cur.execute(
            'SELECT w.word_id, v.book_id, v.chapter, v.verse FROM main.words w '
            'JOIN verses v ON v.verse_id = w.verse_id'):
        key_of_wid[r[0]] = (r[1], r[2], r[3])
    for wid, pos in cur.execute(
            'SELECT word_id, ylt_word_pos FROM ylt_renderings'):
        held[key_of_wid[wid]].add(pos)
    rows = []
    stats = {'verses': 0, 'words_repaired': 0}
    targets_seen = 0
    for key in sorted(set(ylt) & set(heb)):
        hw = heb[key]
        if not any(w['word_id'] not in covered for w in hw):
            continue
        stats['verses'] += 1
        vr = match_verse(hw, B.tokenize(ylt[key]), held[key], covered,
                         gstems, kstems, None)
        if limit_words is not None:
            keep = []
            for r in vr:
                if targets_seen >= limit_words:
                    break
                keep.append(r); targets_seen += 1
            vr = keep
        rows.extend(vr)
        stats['words_repaired'] += len({r[0] for r in vr})
        if limit_words is not None and targets_seen >= limit_words:
            break
    return rows, stats

# ------------------------------------------------------------------ gate --
def run_gate(db_path, gold_path):
    con = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    gstems, kstems = load_context(con)
    ylt, kjv, heb = B.load_data(cur)
    gold, verses, h3068 = B.load_gold(gold_path)
    G = {(w, p) for w, ps in gold.items() for p in ps}
    base_pred, new_pred = set(), set()
    for v in verses:
        anchored = B.align_verse(v, ylt[v], kjv[v], heb[v], 'anchored')
        held = {yp for _w, _y, yp, _l in anchored}
        covered = {wid for wid, _y, _p, _l in anchored}
        for wid, _y, yp, _l in anchored:
            base_pred.add((wid, yp))
        for wid, _y, yp, _l in match_verse(
                heb[v], B.tokenize(ylt[v]), held, covered, gstems, kstems,
                None):
            new_pred.add((wid, yp))
    con.close()
    tp_b = len(base_pred & G)
    prec_b = tp_b / len(base_pred) if base_pred else 0.0
    combined = base_pred | new_pred
    tp_c = len(combined & G)
    prec_c = tp_c / len(combined) if combined else 0.0
    drift = sum(1 for (wid, p) in new_pred
                if wid in h3068 and p not in gold.get(wid, set()))
    new_tp = len(new_pred & G)
    print(f'gate: anchored pred={len(base_pred)} tp={tp_b} '
          f'precision={prec_b:.4f}')
    print(f'gate: gloss-bridge new pred={len(new_pred)} tp={new_tp} '
          f'(standalone precision '
          f'{new_tp/len(new_pred):.4f})' if new_pred else
          'gate: gloss-bridge new pred=0')
    print(f'gate: combined pred={len(combined)} tp={tp_c} '
          f'precision={prec_c:.4f} (require >= 0.7923)')
    print(f'gate: H3068 drift (new wrong pairs on H3068 words) = {drift} '
          f'(require 0)')
    ok = prec_c >= 0.7923 and drift == 0
    print('gate:', 'PASS' if ok else 'FAIL -- abort, no DB change')
    return ok

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--gold', default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'eval', 'ylt_gold.tsv'))
    ap.add_argument('--gate', action='store_true')
    ap.add_argument('--limit', type=int, default=None,
                    help='restrict to first N repaired words (slice test)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.gate:
        sys.exit(0 if run_gate(a.db, a.gold) else 3)
    con = sqlite3.connect(a.db)
    rows, stats = derive_new_rows(con, limit_words=a.limit)
    print(f"verses with uncovered words processed: {stats['verses']}")
    print(f"new gloss-bridge rows: {len(rows)}; "
          f"words repaired: {len({r[0] for r in rows})}")
    if a.dry_run:
        print('dry-run: wrote nothing; sample:')
        for r in rows[:20]:
            print(' ', r)
    else:
        con.cursor().executemany(
            'INSERT INTO ylt_renderings (word_id, ylt_word, ylt_word_pos,'
            ' label) VALUES (?,?,?,?)', rows)
        con.commit()
        print(f'inserted {len(rows)} rows')
    con.close()

if __name__ == '__main__':
    main()
