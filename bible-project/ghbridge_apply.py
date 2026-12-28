#!/usr/bin/env python3
"""Greek-Hebrew bridge apply: Stage-0 crosswalk rows + Stage-1 concordance
+ gold alignment rows into a target DB (trial first, then live).

Machine alignment rows are NOT applied: the pre-registered gate failed on
recall (0.557 < 0.75 combined; see gate.json). Per the design SS5 gate
discipline only the floor assets land: crosswalk repairs/new pairs,
the seed concordance, and the hand-aligned gold rows (method gh-gold).
One transaction; strict INSERTs; count assertions before commit.
Usage: ghbridge_apply.py <db-path>
"""
import sqlite3, csv, sys, os, collections

WORK = '/home/hatch/workspace/meqabyan-gloss-work'
path = sys.argv[1]
db = sqlite3.connect(path)
db.execute("PRAGMA foreign_keys=ON")
SKIP = os.environ.get('GH_SKIP_CHECKS')
fk_before = None
if not SKIP:
    fk_before = db.execute("SELECT COUNT(*) FROM pragma_foreign_key_check").fetchone()[0]
    print(f'FK violations before: {fk_before}', flush=True)

props = []
for line in open(f'{WORK}/stage0c_proposals.tsv'):
    p = line.rstrip('\n').split('\t')
    if len(p) >= 6 and p[0].isdigit():
        props.append((int(p[0]), int(p[1]) if p[1].isdigit() else None,
                      int(p[2]), p[5]))
assert len(props) == 2744, len(props)
osis_of = dict(db.execute("SELECT verse_id, osis FROM lxx_verses"))
conc = list(csv.DictReader(open(f'{WORK}/concordance.tsv'), delimiter='\t'))
gold_links, gold_nulls = [], []
wverse = dict(db.execute("SELECT word_id, verse_id FROM words"))
for r in csv.DictReader(open(f'{WORK}/gold_alignment.tsv'), delimiter='\t'):
    wid = int(r['mt_word_id'])
    if r['lxx_position']:
        gold_links.append((wid, wverse[wid], int(r['lxx_verse_id']),
                           int(r['lxx_position']), 'gh-gold',
                           r['note'] or 'hand-aligned gold 2026-12-28'))
    else:
        gold_nulls.append((wid, wverse[wid], r['note'] or 'no counterpart (gold)',
                           'gh-gold'))
assert len(gold_links) == 894 and len(gold_nulls) == 43

cur = db.cursor()
try:
    cur.execute("BEGIN")
    n_rep = n_new = 0
    for mtv, old, new, kind in props:
        if kind == 'repair':
            cur.execute("INSERT INTO lxx_crosswalk VALUES (?,?,?,?,?)",
                        (mtv, new, osis_of[new], 'same-repaired', 'content-anchor-2026'))
            n_rep += 1
        else:
            cur.execute("INSERT INTO lxx_crosswalk VALUES (?,?,?,?,?)",
                        (mtv, new, osis_of[new], 'same', 'content-anchor-2026'))
            n_new += 1
    assert (n_rep, n_new) == (2289, 455), (n_rep, n_new)
    cur.execute("""CREATE TABLE hebrew_lxx_concordance (
        h_strongs TEXT NOT NULL, g_strongs TEXT NOT NULL,
        cooccur_verses INTEGER NOT NULL, h_verses INTEGER NOT NULL,
        g_verses INTEGER NOT NULL, dice REAL NOT NULL,
        p_g_given_h REAL NOT NULL, lift REAL NOT NULL, f1 INTEGER NOT NULL,
        PRIMARY KEY (h_strongs, g_strongs))""")
    cur.executemany("INSERT INTO hebrew_lxx_concordance VALUES (?,?,?,?,?,?,?,?,?)",
                    [(r['h_strongs'], r['g_strongs'], int(r['cooccur_verses']),
                      int(r['h_verses']), int(r['g_verses']), float(r['dice']),
                      float(r['p_g_given_h']), float(r['lift']), int(r['f1']))
                     for r in conc])
    n_conc = cur.execute("SELECT COUNT(*) FROM hebrew_lxx_concordance").fetchone()[0]
    assert n_conc == len(conc), (n_conc, len(conc))
    cur.execute("""CREATE TABLE hebrew_lxx_alignment (
        mt_word_id INTEGER PRIMARY KEY, mt_verse_id INTEGER NOT NULL,
        lxx_verse_id INTEGER, lxx_position INTEGER,
        method TEXT NOT NULL, evidence TEXT)""")
    cur.executemany("INSERT INTO hebrew_lxx_alignment VALUES (?,?,?,?,?,?)", gold_links)
    n_al = cur.execute("SELECT COUNT(*) FROM hebrew_lxx_alignment").fetchone()[0]
    assert n_al == 894, n_al
    cur.execute("""CREATE TABLE hebrew_lxx_nulls (
        mt_word_id INTEGER PRIMARY KEY, mt_verse_id INTEGER NOT NULL,
        reason TEXT NOT NULL, method TEXT NOT NULL)""")
    cur.executemany("INSERT INTO hebrew_lxx_nulls VALUES (?,?,?,?)", gold_nulls)
    n_nu = cur.execute("SELECT COUNT(*) FROM hebrew_lxx_nulls").fetchone()[0]
    assert n_nu == 43, n_nu
    db.commit()
    print(f'COMMITTED: crosswalk repairs={n_rep} new={n_new} concordance={n_conc} '
          f'gold alignment rows={n_al} gold nulls={n_nu}')
except Exception as e:
    db.rollback()
    print('ROLLED BACK:', e)
    raise
if not SKIP:
    fk_after = db.execute("SELECT COUNT(*) FROM pragma_foreign_key_check").fetchone()[0]
    qc = db.execute("PRAGMA quick_check").fetchone()[0]
    print(f'FK violations after: {fk_after} (delta {fk_after - fk_before}); quick_check: {qc}')
db.close()
