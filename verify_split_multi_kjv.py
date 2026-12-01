#!/usr/bin/env python3
"""SPLIT-MULTI-KJV-CONVERSION verification (U-9/U-10 style).

Compares the repaired DB against its pre-repair backup and checks:
 1. Every pre-existing kjv_renderings (word_id, kjv_word, kjv_strongs)
    triple preserved as a multiset; new rows are exactly method='split-multi'.
 2. 0 collisions: no new (word_id, kjv_word) pair existed before.
 3. Every new row mechanically re-checked: the word is one of the 135
    split_multi_strongs words (composite strongs, source oshb-split), and
    at least one ordered component of its composite Strong's appears in
    the row's kjv_strongs set; AND the full split-multi row set equals an
    independent component-wise re-derivation from kjv_words (bad=0).
 4. All other tables EXCEPT-identical to the backup, except the allowed
    change tables: kjv_renderings, lexicon_kjv_rendering, strongs,
    strongs_components (strongs/strongs_components may only GAIN rows).
 5. lexicon_kjv_rendering: groups not affected by a repaired word are
    identical to backup; affected groups match a from-scratch
    recomputation with the build_lexicon.py cell computation.
 6. PRAGMA quick_check ok; foreign_key_check has no new rows vs backup.
 7. Coverage re-measured with exact numerators/denominators.

Usage: verify_split_multi_kjv.py --db PATH --backup PATH
Exit 0 iff all checks pass.
"""
import argparse, hashlib, re, sqlite3, sys
from collections import Counter, defaultdict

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

def table_hash(cur, table):
    h = hashlib.sha256()
    cols = [r[1] for r in cur.execute(f'PRAGMA table_info({table})')]
    q = f"SELECT {','.join(cols)} FROM {table}"
    n = 0
    for row in cur.execute(q):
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
        if not ok: fails.append(name)

    con = sqlite3.connect(f'file:{a.db}?mode=ro', uri=True)
    bak = sqlite3.connect(f'file:{a.backup}?mode=ro', uri=True)
    cur, bcur = con.cursor(), bak.cursor()

    # --- kjv_renderings multiset preservation + collisions
    old = Counter(bcur.execute('SELECT word_id, kjv_word, kjv_strongs FROM kjv_renderings'))
    new_all = Counter(cur.execute('SELECT word_id, kjv_word, kjv_strongs FROM kjv_renderings'))
    new_rows = list(cur.execute(
        "SELECT word_id, kjv_word, kjv_strongs FROM kjv_renderings WHERE method='split-multi'"))
    check('new rows use method=split-multi only',
          Counter(cur.execute('SELECT word_id, kjv_word, kjv_strongs FROM kjv_renderings')) -
          old == Counter(new_rows),
          f'new={len(new_rows)}')
    preserved = all(new_all[t] >= c for t, c in old.items()) and \
        sum((new_all - old).values()) == len(new_rows)
    check('pre-existing kjv_renderings triples preserved (multiset)', preserved,
          f'old={sum(old.values())} new_total={sum(new_all.values())}')
    old_pairs = set((r[0], r[1]) for r in bcur.execute('SELECT word_id, kjv_word FROM kjv_renderings'))
    collisions = [r for r in new_rows if (r[0], r[1]) in old_pairs]
    check('0 collisions for new rows', not collisions, f'collisions={len(collisions)}')

    # --- mechanical re-check + independent re-derivation
    targets = {r[0]: (r[1], r[2]) for r in cur.execute(
        "SELECT word_id, verse_id, strongs FROM words "
        "WHERE strongs LIKE '%,%' AND strongs_source_id=2")}
    check('135 split-multi target words', len(targets) == 135, f'n={len(targets)}')
    bad = 0
    for wid, kw, kjs in new_rows:
        if wid not in targets: bad += 1; continue
        comps = multi_strongs(targets[wid][1])
        if not any(c in set(multi_strongs(kjs)) for c in comps): bad += 1
    check('every new row shares a component Strongs (bad=0)', bad == 0, f'bad={bad}')

    kjv_by_verse = {}
    for vid, kw, ks in cur.execute('SELECT verse_id, kjv_word, strongs FROM kjv_words'):
        kjv_by_verse.setdefault(vid, []).append((kw, set(multi_strongs(ks))))
    existing_pairs = set((r[0], r[1]) for r in bcur.execute(
        'SELECT word_id, kjv_word FROM kjv_renderings'))
    expected, seen = [], set()
    for wid, (vid, s) in targets.items():
        comps = multi_strongs(s)
        for kw, ks in kjv_by_verse.get(vid, []):
            if any(c in ks for c in comps):
                if (wid, kw) in existing_pairs or (wid, kw) in seen: continue
                seen.add((wid, kw))
                expected.append((wid, kw, ','.join(sorted(ks))))
    check('split-multi rows equal independent re-derivation',
          Counter(expected) == Counter(new_rows),
          f'expected={len(expected)} actual={len(new_rows)}')
    repaired = len(set(r[0] for r in new_rows))
    check('repaired words = 59, remainder = 76',
          repaired == 59 and len(targets) - repaired == 76,
          f'repaired={repaired} remainder={len(targets)-repaired}')

    # --- other tables identical; strongs tables gain-only
    allowed = {'kjv_renderings', 'lexicon_kjv_rendering', 'strongs', 'strongs_components'}
    tables = [r[0] for r in cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    diff_tables = []
    for t in tables:
        if t in allowed: continue
        n1, h1 = table_hash(bcur, t)
        n2, h2 = table_hash(cur, t)
        if (n1, h1) != (n2, h2): diff_tables.append(t)
    check('all other tables identical to backup', not diff_tables,
          f'differing={diff_tables}')
    for t in ('strongs', 'strongs_components'):
        o = Counter(bcur.execute(f'SELECT * FROM {t}'))
        n = Counter(cur.execute(f'SELECT * FROM {t}'))
        check(f'{t}: gain-only vs backup', all(n[k] >= v for k, v in o.items()),
              f'gained={sum((n-o).values())} lost={sum((o-n).values())}')

    # --- lexicon: unaffected identical, affected recomputed
    groups = defaultdict(set)
    for wid, rid, fseq, vseq in cur.execute(
            'SELECT word_id, root_id, root_form_seq, root_vowel_seq FROM words'):
        groups[(rid, fseq, vseq)].add(wid)
    rset = set(r[0] for r in new_rows)
    affected = {g for g, wids in groups.items() if wids & rset}
    def lex_rows(c, g):
        return list(c.execute(
            'SELECT seq, rendering FROM lexicon_kjv_rendering '
            'WHERE root_id=? AND root_form_seq=? AND vowel_seq=? ORDER BY seq', g))
    unaff_diff = 0
    all_groups = set(groups)
    for g in all_groups - affected:
        if lex_rows(bcur, g) != lex_rows(cur, g): unaff_diff += 1
    check('unaffected lexicon groups identical', unaff_diff == 0,
          f'affected={len(affected)} unaff_diff={unaff_diff}')
    kjv = defaultdict(Counter)
    for wid, kw in cur.execute('SELECT word_id, kjv_word FROM kjv_renderings'):
        kjv[wid][kw] += 1
    aff_bad = 0
    for g in affected:
        c = Counter()
        for wid in groups[g]: c.update(kjv.get(wid, ()))
        cell = [(i, w) for i, (w, _) in enumerate(
            sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))]
        if lex_rows(cur, g) != cell: aff_bad += 1
    check('affected lexicon groups match recomputation', aff_bad == 0,
          f'bad={aff_bad}')
    nonempty = cur.execute(
        'SELECT COUNT(*) FROM (SELECT DISTINCT root_id, root_form_seq, vowel_seq '
        'FROM lexicon_kjv_rendering)').fetchone()[0]
    print(f'lexicon groups with >=1 KJV rendering: {nonempty} '
          f'(backup: {bak.execute("SELECT COUNT(*) FROM (SELECT DISTINCT root_id, root_form_seq, vowel_seq FROM lexicon_kjv_rendering)").fetchone()[0]})')

    # --- integrity
    qc = cur.execute('PRAGMA quick_check').fetchone()[0]
    check('quick_check ok', qc == 'ok', qc)
    fk_new = set(cur.execute('PRAGMA foreign_key_check'))
    fk_old = set(bcur.execute('PRAGMA foreign_key_check'))
    check('no new foreign_key_check rows', fk_new <= fk_old,
          f'fk={len(fk_new)} (backup {len(fk_old)})')

    # --- coverage
    total = cur.execute('SELECT COUNT(*) FROM words').fetchone()[0]
    withs = cur.execute('SELECT COUNT(*) FROM words WHERE strongs IS NOT NULL').fetchone()[0]
    cov = cur.execute('SELECT COUNT(DISTINCT word_id) FROM kjv_renderings').fetchone()[0]
    bcov = bcur.execute('SELECT COUNT(DISTINCT word_id) FROM kjv_renderings').fetchone()[0]
    print(f'coverage: words={total} strongs={withs} kjv_words {bcov} -> {cov} '
          f'({cov/total*100:.4f}%)')
    check('coverage numerator as expected', cov == bcov + 59,
          f'{bcov} -> {cov}')

    print('RESULT:', 'ALL PASS' if not fails else f'FAILURES: {fails}')
    sys.exit(0 if not fails else 1)

if __name__ == '__main__':
    main()
