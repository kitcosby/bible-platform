#!/usr/bin/env python3
"""SPLIT-MULTI-YLT-CONVERSION: convert the 135 split_multi_strongs composite
fills (NOTATION_LEDGER section 12) into YLT coverage.

Gate lifted by Kit's 2026-12-04 ruling: anchored precision 0.7810 on the
expanded gold set (42 verses / 438 words / 991 pairs, H3068 drift 0) is the
accepted measurement of record; the gold-set gate is NOT re-run here.

Method: the anchored-bridge machinery of build_ylt_align.py (method
'anchored': one-to-one exact-Strong's anchors, then loose gap-fill with
relative-position cap 0.20), run per verse over the FULL verse context
(all Hebrew words + all KJV words of the verse, exactly as the original
bridge saw them), but rows are kept only for the 135 target words
(words.strongs LIKE '%,%' AND strongs_source_id=2, oshb-split).

Matching is COMPONENT-WISE by construction: a composite word's Strong's
set is multi_strongs(words.strongs) = its ordered components; it can never
anchor (anchors require an exact singleton set) and reaches a KJV word
only through gap-fill, which fires when ANY component is shared
(ks & w['strongs']) -- the same component-wise rule as
convert_split_multi_kjv.py.

Guards / honesty rules:
  * INSERT-ONLY: existing ylt_renderings rows are never modified/deleted.
  * Never steal a held YLT token position: a candidate row whose
    (verse_id, ylt_word_pos) is already held by ANY existing
    ylt_renderings row is skipped and counted.
  * H3068 guard retained: if H3068 is among a target word's components,
    only YLT tokens in DIVINE_GUARD['H3068'] ({'jehovah','lord'},
    lowercased) may attach to it.
  * New rows are labeled 'bridged' (the ylt_renderings label vocabulary;
    the split-multi provenance is recorded by this script's name, the
    run log, and NOTATION_LEDGER section 12).
  * Words with no surviving candidate are the documented
    tagger-mismatch remainder -- never guessed.

Usage: convert_split_multi_ylt.py --db PATH [--limit N] [--dry-run]
  --limit N restricts to the first N target words (slice tests).
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sqlite3
from collections import defaultdict

import build_ylt_align as B


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    con = sqlite3.connect(a.db)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    targets = cur.execute(
        "SELECT word_id, verse_id, strongs FROM words "
        "WHERE strongs LIKE '%,%' AND strongs_source_id=2 ORDER BY word_id").fetchall()
    if a.limit:
        targets = targets[:a.limit]
        print(f'slice: first {len(targets)} split-multi words')
    target_ids = {r['word_id'] for r in targets}
    verse_of = {r['word_id']: r['verse_id'] for r in targets}
    comps_of = {r['word_id']: B.multi_strongs(r['strongs']) for r in targets}
    target_verses = sorted({r['verse_id'] for r in targets})
    print(f'targets: {len(targets)} words in {len(target_verses)} verses')

    # Held YLT token positions (per verse) + existing pairs for targets.
    held = defaultdict(set)          # verse_id -> set(ylt_word_pos)
    for vid, pos in cur.execute(
            'SELECT w.verse_id, y.ylt_word_pos FROM ylt_renderings y '
            'JOIN words w ON w.word_id = y.word_id'):
        held[vid].add(pos)
    existing_pairs = set(cur.execute(
        'SELECT word_id, ylt_word, ylt_word_pos FROM ylt_renderings '
        'WHERE word_id IN (%s)' % ','.join('?' * len(target_ids)),
        list(target_ids))) if target_ids else set()

    # Bridge data (build_ylt_align loader installs TEMP views on this con).
    ylt, kjv, heb = B.load_data(cur)
    key_of_verse = {}
    for (book, ch, vs) in ylt:
        pass
    # Map verse_id -> (book, chapter, verse) via the verses table.
    vmap = {r['verse_id']: (r['book_id'], r['chapter'], r['verse'])
            for r in cur.execute('SELECT verse_id, book_id, chapter, verse FROM verses')}

    new_rows, seen_new = [], set()
    stats = {'words_considered': 0, 'words_repaired': 0, 'words_no_match': 0,
             'rows_added': 0, 'rows_skipped_held_pos': 0,
             'rows_skipped_existing': 0, 'rows_skipped_intradup': 0,
             'rows_skipped_h3068_guard': 0, 'candidate_rows': 0}
    for wid in sorted(target_ids):
        stats['words_considered'] += 1
        vid = verse_of[wid]
        key = vmap[vid]
        if key not in ylt or key not in kjv or key not in heb:
            stats['words_no_match'] += 1
            continue
        vr = B.align_verse(key, ylt[key], kjv[key], heb[key], 'anchored')
        added = 0
        for rwid, yw, yp, lab in vr:
            if rwid != wid:
                continue
            stats['candidate_rows'] += 1
            # H3068 guard (retained): composite containing H3068 may only
            # take the divine-name YLT tokens.
            if 'H3068' in comps_of[wid] and \
                    B.norm_word(yw) not in B.DIVINE_GUARD['H3068']:
                stats['rows_skipped_h3068_guard'] += 1
                continue
            if (wid, yw, yp) in existing_pairs:
                stats['rows_skipped_existing'] += 1
                continue
            if yp in held[vid]:
                stats['rows_skipped_held_pos'] += 1
                continue
            if (wid, yw, yp) in seen_new:
                stats['rows_skipped_intradup'] += 1
                continue
            seen_new.add((wid, yw, yp))
            new_rows.append((wid, yw, yp, 'bridged'))
            added += 1
        if added:
            stats['words_repaired'] += 1
            stats['rows_added'] += added
        else:
            stats['words_no_match'] += 1

    print('stats:', stats)
    if a.dry_run:
        print('dry-run: wrote nothing; sample new rows:')
        for r in new_rows[:20]:
            print(' ', r)
        import json
        outp = os.path.join(os.path.dirname(os.path.abspath(a.db)),
                            'split_multi_ylt_dryrun_rows.json')
        with open(outp, 'w', encoding='utf-8') as f:
            json.dump([list(r) for r in new_rows], f)
        print('dry-run rows written to', outp)
    else:
        cur.executemany('INSERT INTO ylt_renderings'
                        ' (word_id, ylt_word, ylt_word_pos, label)'
                        ' VALUES (?,?,?,?)', new_rows)
        con.commit()
        print(f'inserted {len(new_rows)} bridged rows')
    con.close()


if __name__ == '__main__':
    main()
