#!/usr/bin/env python3
"""SPLIT-MULTI-YLT-CONVERSION step 2: rebuild lexicon_ylt_rendering for
affected groups only.

A group (root_id, root_form_seq, root_vowel_seq) is affected if it
contains a word that gained a ylt_renderings row in the split-multi YLT
conversion (i.e. one of the 135 composite words that now has rows while
the pre-run backup shows it had none -- identified here as: target words
with ylt_renderings rows in this DB whose (verse_id, ylt_word_pos) rows
are exactly the newly inserted set; simpler and exact: groups of the
135 target words that have >=1 ylt_renderings row).

Cell computation is the rebuild_lexicon_ylt_v2.py procedure verbatim:
per group, a Counter of ylt_word over the group's words' ylt_renderings
rows in rendering_id order; ordered by descending frequency, ties
alphabetical (lowercased), Python stable sort keeps first-seen
(rendering_id) order as final tiebreak. Only affected groups' rows are
deleted/reinserted; all other groups untouched.

Usage: repair_split_multi_ylt_lexicon.py --db PATH [--dry-run]
       [--prove-only]  recompute ALL groups from the CURRENT
                       ylt_renderings and report how many stored groups
                       the procedure reproduces exactly (no writes).
"""
import argparse, sqlite3
from collections import Counter, defaultdict


def compute_cells(cur):
    agg = defaultdict(Counter)
    for rid, fseq, vseq, yw in cur.execute(
            'SELECT w.root_id, w.root_form_seq, w.root_vowel_seq, y.ylt_word '
            'FROM ylt_renderings y JOIN words w ON w.word_id = y.word_id '
            'ORDER BY y.rendering_id'):
        agg[(rid, fseq, vseq)][yw] += 1
    cells = {}
    for g, counter in agg.items():
        ordered = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0].lower()))
        cells[g] = [w for w, _n in ordered]
    return cells


def stored_cells(cur):
    cells = defaultdict(list)
    for rid, fseq, vseq, seq, rend in cur.execute(
            'SELECT root_id, root_form_seq, vowel_seq, seq, rendering '
            'FROM lexicon_ylt_rendering ORDER BY root_id, root_form_seq, '
            'vowel_seq, seq'):
        cells[(rid, fseq, vseq)].append(rend)
    return cells


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--prove-only', action='store_true')
    a = ap.parse_args()
    con = sqlite3.connect(a.db)
    cur = con.cursor()

    computed = compute_cells(cur)
    stored = stored_cells(cur)

    if a.prove_only:
        all_groups = set(computed) | set(stored)
        exact = sum(1 for g in all_groups if computed.get(g, []) == stored.get(g, []))
        print(f'procedure proof: {exact}/{len(all_groups)} stored groups '
              f'reproduced exactly from current ylt_renderings')
        diffs = [g for g in all_groups if computed.get(g, []) != stored.get(g, [])]
        for g in diffs[:10]:
            print('  diff group', g, 'stored=', stored.get(g), 'computed=', computed.get(g))
        con.close()
        return

    target_wids = [r[0] for r in cur.execute(
        "SELECT w.word_id FROM words w WHERE w.strongs LIKE '%,%' "
        "AND w.strongs_source_id=2 AND EXISTS "
        "(SELECT 1 FROM ylt_renderings y WHERE y.word_id = w.word_id)")]
    groups_of = {}
    for wid, rid, fseq, vseq in cur.execute(
            'SELECT word_id, root_id, root_form_seq, root_vowel_seq FROM words'):
        groups_of[wid] = (rid, fseq, vseq)
    affected = sorted({groups_of[w] for w in target_wids
                       if computed.get(groups_of[w])})
    print('affected lexicon groups:', len(affected))

    changed, empty_to_filled, rows_written = 0, 0, 0
    for g in affected:
        cell = computed.get(g, [])
        old = stored.get(g, [])
        if old != cell:
            changed += 1
            if not old:
                empty_to_filled += 1
            if not a.dry_run:
                cur.execute('DELETE FROM lexicon_ylt_rendering '
                            'WHERE root_id=? AND root_form_seq=? AND vowel_seq=?', g)
                cur.executemany(
                    'INSERT INTO lexicon_ylt_rendering '
                    '(root_id, root_form_seq, vowel_seq, seq, rendering) '
                    'VALUES (?,?,?,?,?)',
                    [(g[0], g[1], g[2], i, w) for i, w in enumerate(cell)])
                rows_written += len(cell)
    print(f'groups needing update: {changed} (empty->filled: {empty_to_filled})')
    if a.dry_run:
        print('dry-run: wrote nothing')
    else:
        con.commit()
        print(f'rewrote {rows_written} lexicon_ylt_rendering rows across {changed} groups')
    con.close()


if __name__ == '__main__':
    main()
