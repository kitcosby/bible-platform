#!/usr/bin/env python3
"""U-14 verification (verify_u14r4.py pattern, round 10).

Checks vs the pre-pass backup:
 1. All pre-existing ylt_renderings rows preserved as a multiset; new
    rows are exactly the 'gloss-bridge-r10' delta.
 2. New rows equal an independent re-derivation (build_ylt_recall_pass10
    run against the BACKUP at cap 0.50) -- this also proves the family-4 modal-rendering condition and KJV-order anchoring were applied as gated, since the re-derivation includes them; (round-6 wording:) the
    duplicate-token competition guard was applied as gated, since the
    re-derivation includes it; no new row steals a held token position;
    no new row is on an H3068 word; every new row's word was uncovered
    in the backup; every new row mechanically re-checked: word in the
    non-content target class, YLT token at the claimed position matches
    the verse text, normalized token in the word's >=2-of-3-family
    exact-token evidence incl. the family-4 modal-rendering
    condition (token is the modal YLT token, >50% share over >=10
    aligned instances, for one of the word's Strong's numbers, and
    attested by >=1 of families 1-3), relative position window
    <= 0.50 (the gated cap).
 3. All other tables hash-identical to backup, except ylt_renderings
    and lexicon_ylt_rendering.
 4. lexicon_ylt_rendering: unaffected groups identical; affected groups
    match the rebuild_lexicon_ylt_v2.py recomputation.
 5. PRAGMA quick_check ok; foreign_key_check on touched tables 0 rows;
    full foreign_key_check count unchanged vs backup.
 6. Coverage re-measured: rows, distinct words hit, distinct bridged
    token positions, per-book hit-rate range; still-uncovered words
    classified by reason; 15 new pairs spot-printed against verse text.

Usage: verify_u14r6.py --db PATH --backup PATH. Exit 0 iff all pass.
"""
import argparse, hashlib, sqlite3, sys
from collections import Counter, defaultdict
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import build_ylt_align as B
import build_ylt_recall_pass2 as R2
import build_ylt_recall_pass5 as R5
import build_ylt_recall_pass10 as R10

CAP = 0.50
LABEL = 'gloss-bridge-r10'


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

    old = Counter(bcur.execute(
        'SELECT word_id, ylt_word, ylt_word_pos, label FROM ylt_renderings'))
    new_all = Counter(cur.execute(
        'SELECT word_id, ylt_word, ylt_word_pos, label FROM ylt_renderings'))
    delta = new_all - old
    lost = old - new_all
    new_rows = list(delta.elements())
    check('pre-existing ylt_renderings preserved (multiset)', not lost,
          f'old={sum(old.values())} new_total={sum(new_all.values())} '
          f'new_rows={len(new_rows)} lost={sum(lost.values())}')
    check("all new rows labeled 'gloss-bridge-r10'",
          all(r[3] == LABEL for r in new_rows),
          f'labels={Counter(r[3] for r in new_rows)}')

    covered_bak = {r[0] for r in bcur.execute(
        'SELECT DISTINCT word_id FROM ylt_renderings')}
    held_bak = set()
    for vid, pos in bcur.execute(
            'SELECT w.verse_id, y.ylt_word_pos FROM ylt_renderings y '
            'JOIN words w ON w.word_id = y.word_id'):
        held_bak.add((vid, pos))
    verse_of = dict(cur.execute('SELECT word_id, verse_id FROM words'))
    strongs_of = dict(cur.execute('SELECT word_id, strongs FROM words'))
    bad_cov = bad_held = bad_h3068 = 0
    for wid, yw, yp, _lab in new_rows:
        if wid in covered_bak:
            bad_cov += 1
        if (verse_of[wid], yp) in held_bak:
            bad_held += 1
        if 'H3068' in B.multi_strongs(strongs_of.get(wid)):
            bad_h3068 += 1
    check('new rows only on previously uncovered words', bad_cov == 0,
          f'bad={bad_cov}')
    check('new rows steal no held token position', bad_held == 0,
          f'bad={bad_held}')
    check('no new rows on H3068 words (guard absolute)', bad_h3068 == 0,
          f'bad={bad_h3068}')
    check('one-to-one: at most one new row per word',
          all(v == 1 for v in Counter(r[0] for r in new_rows).values()))

    # Independent re-derivation against the backup's pre-pass state.
    bcon = sqlite3.connect(f'file:{a.backup}?mode=ro', uri=True)
    exp_rows, _st = R10.derive_new_rows(bcon, cap=CAP)
    bcon.close()
    check('new rows equal independent re-derivation from backup',
          Counter(exp_rows) == delta,
          f'expected={len(exp_rows)} actual={len(new_rows)}')

    # Mechanical evidence re-check of every new row (evidence state
    # from the backup; verse text from the live DB -- verses unchanged).
    econ = sqlite3.connect(f'file:{a.backup}?mode=ro', uri=True)
    ev5, target, _meta5 = R5.load_context5(econ)
    ev10, _t10, _m10, modal = R10.load_context10(econ)
    ev2, content, _meta2 = R2.load_context2(econ)
    econ.close()
    ylt_text = {}
    for vid, txt in cur.execute('SELECT verse_id, text FROM ylt_verses'):
        ylt_text[vid] = txt
    words_by_verse = defaultdict(list)
    for wid, vid, wpos in cur.execute(
            'SELECT word_id, verse_id, word_pos FROM words'):
        words_by_verse[vid].append((wpos, wid))
    bad_ev = 0
    for wid, yw, yp, _lab in new_rows:
        vid = verse_of[wid]
        toks = B.tokenize(ylt_text[vid])
        sibs = sorted(words_by_verse[vid])
        n_heb = len(sibs)
        wpos = dict((w, p) for p, w in sibs)[wid]
        if yp < 1 or yp > len(toks) or toks[yp - 1] != yw:
            bad_ev += 1; continue
        if wid not in target or B.norm_word(yw) not in ev10.get(wid, set()):
            bad_ev += 1; continue
        d = abs((wpos - 1) / max(1, n_heb) - (yp - 1) / max(1, len(toks)))
        if d > CAP:
            bad_ev += 1
    check('every new row re-checked against in-verse exact-token '
          'evidence incl. family-4 modal condition at cap 0.50',
          bad_ev == 0, f'bad={bad_ev}')

    allowed = {'ylt_renderings', 'lexicon_ylt_rendering'}
    tables = [r[0] for r in cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    diff_tables = [t for t in tables if t not in allowed
                   and table_hash(bcur, t) != table_hash(cur, t)]
    check('all other tables hash-identical to backup', not diff_tables,
          f'differing={diff_tables}')

    groups = defaultdict(set)
    for wid, rid, fseq, vseq in cur.execute(
            'SELECT word_id, root_id, root_form_seq, root_vowel_seq '
            'FROM words'):
        groups[(rid, fseq, vseq)].add(wid)
    rset = {r[0] for r in new_rows}
    affected = {g for g, wids in groups.items() if wids & rset}

    def lex_rows(c, g):
        return list(c.execute(
            'SELECT seq, rendering FROM lexicon_ylt_rendering '
            'WHERE root_id=? AND root_form_seq=? AND vowel_seq=? '
            'ORDER BY seq', g))
    unaff_diff = sum(1 for g in set(groups) - affected
                     if lex_rows(bcur, g) != lex_rows(cur, g))
    check('unaffected lexicon groups identical', unaff_diff == 0,
          f'affected={len(affected)} unaff_diff={unaff_diff}')
    agg = defaultdict(Counter)
    for rid, fseq, vseq, yw in cur.execute(
            'SELECT w.root_id, w.root_form_seq, w.root_vowel_seq, '
            'y.ylt_word FROM ylt_renderings y JOIN words w '
            'ON w.word_id = y.word_id ORDER BY y.rendering_id'):
        agg[(rid, fseq, vseq)][yw] += 1
    aff_bad = 0
    for g in affected:
        cell = [(i, w) for i, (w, _n) in enumerate(
            sorted(agg[g].items(), key=lambda kv: (-kv[1], kv[0].lower())))]
        if lex_rows(cur, g) != cell:
            aff_bad += 1
    check('affected lexicon groups match recomputation', aff_bad == 0,
          f'bad={aff_bad}')

    qc = cur.execute('PRAGMA quick_check').fetchone()[0]
    check('quick_check ok', qc == 'ok', qc)
    fk_touched = [r for t in ('ylt_renderings', 'lexicon_ylt_rendering')
                  for r in cur.execute(f'PRAGMA foreign_key_check({t})')]
    check('foreign_key_check on touched tables = 0 rows', not fk_touched,
          f'rows={len(fk_touched)}')
    fk_all = cur.execute(
        'SELECT COUNT(*) FROM pragma_foreign_key_check').fetchone()[0]
    fk_all_b = bcur.execute(
        'SELECT COUNT(*) FROM pragma_foreign_key_check').fetchone()[0]
    check('full foreign_key_check count unchanged vs backup '
          '(pre-existing violations elsewhere, not U-14)',
          fk_all == fk_all_b, f'backup={fk_all_b} db={fk_all}')

    rows_n = cur.execute('SELECT COUNT(*) FROM ylt_renderings').fetchone()[0]
    hit = cur.execute(
        'SELECT COUNT(DISTINCT word_id) FROM ylt_renderings').fetchone()[0]
    hit_b = bcur.execute(
        'SELECT COUNT(DISTINCT word_id) FROM ylt_renderings').fetchone()[0]
    pos_n = cur.execute(
        'SELECT COUNT(*) FROM (SELECT DISTINCT w.verse_id, y.ylt_word_pos '
        'FROM ylt_renderings y JOIN words w ON w.word_id = y.word_id)'
    ).fetchone()[0]
    pos_b = bcur.execute(
        'SELECT COUNT(*) FROM (SELECT DISTINCT w.verse_id, y.ylt_word_pos '
        'FROM ylt_renderings y JOIN words w ON w.word_id = y.word_id)'
    ).fetchone()[0]
    total = cur.execute('SELECT COUNT(*) FROM words').fetchone()[0]
    rates = []
    book_ids = [r[0] for r in cur.execute(
        'SELECT book_id FROM books ORDER BY book_id')]
    for bid in book_ids:
        hw = cur.execute(
            'SELECT COUNT(*) FROM words w JOIN verses v '
            'ON v.verse_id = w.verse_id WHERE v.book_id = ?',
            (bid,)).fetchone()[0]
        hh = cur.execute(
            'SELECT COUNT(DISTINCT y.word_id) FROM ylt_renderings y '
            'JOIN words w ON w.word_id = y.word_id JOIN verses v '
            'ON v.verse_id = w.verse_id WHERE v.book_id = ?',
            (bid,)).fetchone()[0]
        if hw:
            rates.append(100.0 * hh / hw)
    print(f'coverage: rows {sum(old.values())} -> {rows_n}; distinct words '
          f'hit {hit_b} -> {hit} of {total} '
          f'({hit_b/total*100:.4f}% -> {hit/total*100:.4f}%); distinct '
          f'bridged token positions {pos_b} -> {pos_n}; per-book hit-rate '
          f'range {min(rates):.2f}% .. {max(rates):.2f}%')

    # Still-uncovered reason classes (live DB state; standing
    # precedence: H3068 first, blank-Strong's second).
    covered_now = {r[0] for r in cur.execute(
        'SELECT DISTINCT word_id FROM ylt_renderings')}
    cls = Counter()
    for wid, (rid, fseq, vseq, ss) in _meta5.items():
        if wid in covered_now:
            continue
        if 'H3068' in ss:
            cls['h3068-guarded'] += 1
        elif not ss:
            cls['blank-strongs'] += 1
        elif wid not in content:
            cls['non-content-morph-class'] += 1
        elif wid not in ev2:
            cls['content-no-widened-evidence'] += 1
        else:
            cls['content-evidence-but-no-unclaimed-in-window-token'] += 1
    print('still uncovered:', sum(cls.values()), dict(cls))

    print('spot-check (first 15 new rows vs verse text):')
    for wid, yw, yp, _lab in sorted(new_rows)[:15]:
        vid = verse_of[wid]
        heb = cur.execute('SELECT pointed, strongs FROM words '
                          'WHERE word_id=?', (wid,)).fetchone()
        print(f'  wid {wid} {heb[0]} [{heb[1]}] -> {yw!r} @{yp} :: '
              f'{ylt_text[vid][:110]}')
    print('RESULT:', 'ALL PASS' if not fails else f'FAILURES: {fails}')
    sys.exit(0 if not fails else 1)


if __name__ == '__main__':
    main()
