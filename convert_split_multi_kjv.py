#!/usr/bin/env python3
"""SPLIT-MULTI-KJV-CONVERSION: convert the 135 split_multi_strongs composite
fills (NOTATION_LEDGER section 12) into KJV coverage.

The section 12 ruling filled Strong's for the 135 maqqef-chain words whose
paired OSHB components carry >1 distinct numbered Strong's: words.strongs
holds the composite value (chain order, comma-joined, e.g. 'H3605,H834'),
source oshb-split (strongs_sources source_id=2). The U-10 KJV conversion
(convert_strongs_fill_kjv.py) never ran for them, and its whole-string test
(`if s in ks`) can never fire on a composite value anyway.

This script is modeled on convert_strongs_fill_kjv.py with ONE deliberate
change: matching is COMPONENT-WISE. A kjv_words row in the same verse_id
matches when ANY ordered component of the word's composite Strong's
(normalized via norm_strongs/multi_strongs, copied verbatim from
convert_strongs_fill_kjv.py) appears in the normalized Strong's set of
that kjv_words row.

Existing kjv_renderings rows are NEVER modified or deleted; any
(word_id, kjv_word) pair already present (any method) is skipped and
counted. New rows carry method='split-multi'. If a needed composite
kjv_strongs string is missing from the `strongs` entity table, it is
inserted together with its ordered `strongs_components` rows (the
migrate_v2.py entity pattern, exactly as convert_strongs_fill_kjv.py
does) so PRAGMA foreign_key_check stays clean.

Usage: convert_split_multi_kjv.py --db PATH [--limit N] [--dry-run]
"""
import argparse, re, sqlite3

def norm_strongs(s):
    if not s: return None
    s = str(s).strip().upper().replace(' ', '')
    m = re.match(r'^H?0*(\d+)$', s)
    return f'H{int(m.group(1))}' if m else None

def multi_strongs(s):
    out = []
    for tok in re.split(r'[;,/|\s]+', str(s or '')):
        n = norm_strongs(tok)
        if n and n not in out: out.append(n)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    con = sqlite3.connect(a.db)
    cur = con.cursor()

    # The 135 split_multi_strongs words: composite Strong's, source oshb-split.
    targets = cur.execute(
        "SELECT word_id, verse_id, strongs FROM words "
        "WHERE strongs LIKE '%,%' AND strongs_source_id=2 ORDER BY word_id").fetchall()
    if a.limit:
        targets = targets[:a.limit]
        print(f'slice: first {len(targets)} split-multi words')

    existing = set((r[0], r[1]) for r in
                   cur.execute('SELECT word_id, kjv_word FROM kjv_renderings'))

    # KJV words by verse_id: (kjv_word, normalized-strongs set)
    kjv_by_verse = {}
    for vid, kw, ks in cur.execute('SELECT verse_id, kjv_word, strongs FROM kjv_words'):
        kjv_by_verse.setdefault(vid, []).append((kw, set(multi_strongs(ks))))

    new_rows, seen_new, new_entities = [], set(), []
    stats = {'words_considered': 0, 'words_repaired': 0,
             'words_no_match': 0, 'rows_added': 0, 'rows_skipped_existing': 0,
             'rows_skipped_intradup': 0}
    known_strongs = {r[0] for r in cur.execute('SELECT strongs FROM strongs')}
    for wid, vid, s in targets:
        stats['words_considered'] += 1
        components = multi_strongs(s)
        added = 0
        for kw, ks in kjv_by_verse.get(vid, []):
            # COMPONENT-WISE match (the one deliberate change vs U-10):
            # any ordered component of the composite appears in the
            # kjv_words row's normalized Strong's set.
            if any(c in ks for c in components):
                if (wid, kw) in existing:
                    stats['rows_skipped_existing'] += 1
                    continue
                if (wid, kw) in seen_new:
                    stats['rows_skipped_intradup'] += 1
                    continue
                kjv_strongs = ','.join(sorted(ks))
                if kjv_strongs not in known_strongs:
                    known_strongs.add(kjv_strongs)
                    new_entities.append(kjv_strongs)
                new_rows.append((wid, kw, kjv_strongs, 'split-multi'))
                seen_new.add((wid, kw))
                added += 1
        if added:
            stats['words_repaired'] += 1
            stats['rows_added'] += added
        else:
            stats['words_no_match'] += 1

    print('stats:', stats)
    print(f'new strongs entities needed: {len(new_entities)}')
    if a.dry_run:
        print('dry-run: wrote nothing; sample new rows:')
        for r in new_rows[:20]:
            print(' ', r)
        # full row list to stdout-adjacent file for spot-check tooling
        import json, os
        outp = os.path.join(os.path.dirname(os.path.abspath(a.db)),
                            'split_multi_kjv_dryrun_rows.json')
        with open(outp, 'w', encoding='utf-8') as f:
            json.dump([list(r) for r in new_rows], f)
        print('dry-run rows written to', outp)
    else:
        for comp in new_entities:
            cur.execute("INSERT INTO strongs(strongs, language) VALUES (?, 'H')", (comp,))
            parts = comp.split(',')
            if len(parts) > 1:
                cur.executemany('INSERT INTO strongs_components(strongs, seq, component) '
                                'VALUES (?,?,?)',
                                [(comp, i, p) for i, p in enumerate(parts)])
        cur.executemany('INSERT INTO kjv_renderings(word_id, kjv_word, kjv_strongs, method) '
                        'VALUES (?,?,?,?)', new_rows)
        con.commit()
        print(f'inserted {len(new_rows)} split-multi rows')
    con.close()

if __name__ == '__main__':
    main()
