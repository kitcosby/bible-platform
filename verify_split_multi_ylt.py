#!/usr/bin/env python3
"""SPLIT-MULTI-YLT-CONVERSION verification (section 12 pattern).

Compares the converted DB against its pre-run backup and checks:
 1. Every pre-existing ylt_renderings (word_id, ylt_word, ylt_word_pos,
    label) row preserved as a multiset; new rows are exactly the delta.
 2. Every new row: word is one of the 135 split-multi targets; label
    'bridged'; its (verse_id, ylt_word_pos) was NOT held in the backup
    (no stolen positions); and the row is mechanically re-derivable --
    an independent anchored-bridge run over the verse (build_ylt_align
    machinery) produces it, which entails component Strong's sharing
    with an aligned KJV word; H3068-component words carry only
    divine-name tokens.
 3. All other tables hash-identical to the backup, except
    ylt_renderings and lexicon_ylt_rendering.
 4. lexicon_ylt_rendering: unaffected groups identical to backup;
    affected groups (containing a repaired word) match the
    rebuild_lexicon_ylt_v2.py recomputation.
 5. PRAGMA quick_check ok; foreign_key_check on touched tables
    (ylt_renderings, lexicon_ylt_rendering) has 0 rows.
 6. Coverage re-measured with exact numerators/denominators.

Usage: verify_split_multi_ylt.py --db PATH --backup PATH
Exit 0 iff all checks pass.
"""
import argparse, hashlib, os, sqlite3, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B


def table_hash(cur, table):
    h = hashlib.sha256()
    cols = [r[1] for r in cur.execute(f'PRAGMA table_info({table})')]
    n = 0
    for row in cur.execute(f"SELECT {','.join(cols)} FROM {table}"):
        h.update(repr(row).encode()); h.update(b'\n'); n += 1
    return n, h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--backup', required=True)
    a = ap.parse_args()
    fails = []

    def check(name, ok, detail=''):
        print(('PASS' if ok else 'FAIL'), name, detail)
        if not ok:
            fails.append(name)

    con = sqlite3.connect(f'file:{a.db}?mode=ro', uri=True)
    bak = sqlite3.connect(f'file:{a.backup}?mode=ro', uri=True)
    cur, bcur = con.cursor(), bak.cursor()

    # --- 1. multiset preservation
    old = Counter(bcur.execute('SELECT word_id, ylt_word, ylt_word_pos, label FROM ylt_renderings'))
    new_all = Counter(cur.execute('SELECT word_id, ylt_word, ylt_word_pos, label FROM ylt_renderings'))
    delta = new_all - old
    lost = old - new_all
    new_rows = list(delta.elements())
    check('pre-existing ylt_renderings preserved (multiset)', not lost,
          f'old={sum(old.values())} new_total={sum(new_all.values())} new_rows={len(new_rows)} lost={sum(lost.values())}')

    # --- 2. mechanical re-check of new rows
    targets = {r[0]: (r[1], r[2]) for r in cur.execute(
        "SELECT word_id, verse_id, strongs FROM words "
        "WHERE strongs LIKE '%,%' AND strongs_source_id=2")}
    check('135 split-multi target words', len(targets) == 135, f'n={len(targets)}')
    held_bak = set()
    for vid, pos in bcur.execute(
            'SELECT w.verse_id, y.ylt_word_pos FROM ylt_renderings y '
            'JOIN words w ON w.word_id = y.word_id'):
        held_bak.add((vid, pos))
    bad_target = bad_label = bad_held = bad_h3068 = 0
    for wid, yw, yp, lab in new_rows:
        if wid not in targets:
            bad_target += 1
            continue
        if lab != 'bridged':
            bad_label += 1
        if (targets[wid][0], yp) in held_bak:
            bad_held += 1
        comps = B.multi_strongs(targets[wid][1])
        if 'H3068' in comps and B.norm_word(yw) not in B.DIVINE_GUARD['H3068']:
            bad_h3068 += 1
    check('new rows all on target words', bad_target == 0, f'bad={bad_target}')
    check("new rows all labeled 'bridged'", bad_label == 0, f'bad={bad_label}')
    check('new rows steal no held token position', bad_held == 0, f'bad={bad_held}')
    check('H3068 guard on new rows', bad_h3068 == 0, f'bad={bad_h3068}')

    # Independent re-derivation: anchored bridge per target verse, keep
    # target rows, apply the same held-position + H3068 filters vs backup.
    rw = sqlite3.connect(f'file:{a.db}?mode=ro', uri=True)
    rw.row_factory = sqlite3.Row
    rcur = rw.cursor()
    ylt, kjv, heb = B.load_data(rcur)
    vmap = {r['verse_id']: (r['book_id'], r['chapter'], r['verse'])
            for r in rcur.execute('SELECT verse_id, book_id, chapter, verse FROM verses')}
    expected = Counter()
    for wid, (vid, s) in targets.items():
        key = vmap[vid]
        if key not in ylt or key not in kjv or key not in heb:
            continue
        comps = B.multi_strongs(s)
        for rwid, yw, yp, lab in B.align_verse(key, ylt[key], kjv[key], heb[key], 'anchored'):
            if rwid != wid:
                continue
            if 'H3068' in comps and B.norm_word(yw) not in B.DIVINE_GUARD['H3068']:
                continue
            if (vid, yp) in held_bak:
                continue
            expected[(wid, yw, yp, 'bridged')] += 1
    check('new rows equal independent anchored-bridge re-derivation',
          expected == delta,
          f'expected={sum(expected.values())} actual={len(new_rows)}')
    rw.close()

    repaired = len({r[0] for r in new_rows})
    print(f'repaired words: {repaired}/135; remainder (tagger-mismatch, '
          f'no component maps in-verse): {135 - repaired}')

    # --- 3. other tables identical
    allowed = {'ylt_renderings', 'lexicon_ylt_rendering'}
    tables = [r[0] for r in cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    diff_tables = []
    for t in tables:
        if t in allowed:
            continue
        if table_hash(bcur, t) != table_hash(cur, t):
            diff_tables.append(t)
    check('all other tables hash-identical to backup', not diff_tables,
          f'differing={diff_tables}')

    # --- 4. lexicon
    groups = defaultdict(set)
    for wid, rid, fseq, vseq in cur.execute(
            'SELECT word_id, root_id, root_form_seq, root_vowel_seq FROM words'):
        groups[(rid, fseq, vseq)].add(wid)
    rset = {r[0] for r in new_rows}
    affected = {g for g, wids in groups.items() if wids & rset}

    def lex_rows(c, g):
        return list(c.execute(
            'SELECT seq, rendering FROM lexicon_ylt_rendering '
            'WHERE root_id=? AND root_form_seq=? AND vowel_seq=? ORDER BY seq', g))
    unaff_diff = sum(1 for g in set(groups) - affected
                     if lex_rows(bcur, g) != lex_rows(cur, g))
    check('unaffected lexicon groups identical', unaff_diff == 0,
          f'affected={len(affected)} unaff_diff={unaff_diff}')
    agg = defaultdict(Counter)
    for rid, fseq, vseq, yw in cur.execute(
            'SELECT w.root_id, w.root_form_seq, w.root_vowel_seq, y.ylt_word '
            'FROM ylt_renderings y JOIN words w ON w.word_id = y.word_id '
            'ORDER BY y.rendering_id'):
        agg[(rid, fseq, vseq)][yw] += 1
    aff_bad = 0
    for g in affected:
        cell = [(i, w) for i, (w, _n) in enumerate(
            sorted(agg[g].items(), key=lambda kv: (-kv[1], kv[0].lower())))]
        if lex_rows(cur, g) != cell:
            aff_bad += 1
    check('affected lexicon groups match recomputation', aff_bad == 0,
          f'bad={aff_bad}')
    nonempty_new = cur.execute(
        'SELECT COUNT(*) FROM (SELECT DISTINCT root_id, root_form_seq, vowel_seq '
        'FROM lexicon_ylt_rendering)').fetchone()[0]
    nonempty_old = bcur.execute(
        'SELECT COUNT(*) FROM (SELECT DISTINCT root_id, root_form_seq, vowel_seq '
        'FROM lexicon_ylt_rendering)').fetchone()[0]
    print(f'lexicon groups with >=1 YLT rendering: {nonempty_old} -> {nonempty_new}')

    # --- 5. integrity
    qc = cur.execute('PRAGMA quick_check').fetchone()[0]
    check('quick_check ok', qc == 'ok', qc)
    fk_touched = [r for t in ('ylt_renderings', 'lexicon_ylt_rendering')
                  for r in cur.execute(f"PRAGMA foreign_key_check({t})")]
    check('foreign_key_check on touched tables = 0 rows', not fk_touched,
          f'rows={len(fk_touched)}')

    # --- 6. coverage
    rows_n = cur.execute('SELECT COUNT(*) FROM ylt_renderings').fetchone()[0]
    words_hit = cur.execute('SELECT COUNT(DISTINCT word_id) FROM ylt_renderings').fetchone()[0]
    pos_n = cur.execute(
        "SELECT COUNT(*) FROM (SELECT DISTINCT w.verse_id, y.ylt_word_pos "
        "FROM ylt_renderings y JOIN words w ON w.word_id = y.word_id "
        "WHERE y.label='bridged')").fetchone()[0]
    total_words = cur.execute('SELECT COUNT(*) FROM words').fetchone()[0]
    print(f'coverage: ylt_renderings rows={rows_n} (was {sum(old.values())}); '
          f'distinct Hebrew words hit={words_hit} (was '
          f'{bcur.execute("SELECT COUNT(DISTINCT word_id) FROM ylt_renderings").fetchone()[0]}); '
          f'distinct bridged token positions={pos_n}; '
          f'words hit / total words = {words_hit}/{total_words} '
          f'= {words_hit/total_words*100:.4f}%')

    print('RESULT:', 'ALL PASS' if not fails else f'FAILURES: {fails}')
    sys.exit(0 if not fails else 1)


if __name__ == '__main__':
    main()
