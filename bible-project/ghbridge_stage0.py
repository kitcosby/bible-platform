#!/usr/bin/env python3
"""Greek-Hebrew bridge, Stage 0: verse-pair validation and repair.

Per GREEK_HEBREW_BRIDGE_DESIGN_2026-12-28.md section 4, Stage 0.
Reads the trial DB read-only; writes TSV/JSON products to the gloss
workdir. No DB writes.

- Builds the Dice/P/lift association + F1 candidate sets over all
  delivered `same` crosswalk pairs (the design section 2 instrument).
- Computes pair support for every `same` pair.
- For pairs below the 0.2 floor, searches the whole LXX book for a
  content-anchored re-pairing; accepts only support >= 0.6 and
  >= delivered + 0.3 (design floors), as proposal rows with basis
  'content-anchor-2026' (applied later; crosswalk not rewritten here).
- Builds the missing Ezra/Nehemiah crosswalk against 2 Esdras by the
  same instrument (accept >= 0.6).
"""
import json
import sqlite3
import sys
from collections import defaultdict

DB = sys.argv[1] if len(sys.argv) > 1 else \
    '/home/hatch/workspace/meqabyan-gloss-work/ghbridge-trial.db'
OUT = '/home/hatch/workspace/meqabyan-gloss-work'
BASIS = 'content-anchor-2026'
FLOOR_QUARANTINE = 0.2
FLOOR_REPAIR = 0.6
REPAIR_MARGIN = 0.3

con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
cur = con.cursor()
import os
if not os.environ.get('SKIP_QC'):
    print('quick_check:', cur.execute('PRAGMA quick_check').fetchone()[0],
          flush=True)

# ---------- load ----------
verse_book = dict(cur.execute('SELECT verse_id, book_id FROM verses'))
book_name = dict(cur.execute('SELECT book_id, name_en FROM books'))
mt_osis = {}  # book_id -> lxx osis
for osis, mtb in cur.execute(
        'SELECT osis, mt_book_id FROM lxx_books WHERE mt_book_id IS NOT NULL'):
    mt_osis[mtb] = osis
mt_osis[15] = '2Esdr'  # Ezra
mt_osis[16] = '2Esdr'  # Nehemiah

# Hebrew words per MT verse: list of component-strongs lists
words_by_verse = defaultdict(list)
for wid, vid, pos, strongs in cur.execute(
        'SELECT word_id, verse_id, word_pos, strongs FROM words '
        'ORDER BY verse_id, word_pos'):
    comps = [s.strip() for s in strongs.split(',')] if strongs else []
    words_by_verse[vid].append((wid, pos, comps))

# Greek strongs set per LXX verse
gset_by_verse = defaultdict(set)
for vid, strongs in cur.execute(
        'SELECT verse_id, strongs FROM lxx_words WHERE strongs IS NOT NULL'):
    gset_by_verse[vid].add(strongs)
lxx_osis = dict(cur.execute('SELECT verse_id, osis FROM lxx_verses'))
lxx_by_osis = defaultdict(list)
for vid, osis in lxx_osis.items():
    lxx_by_osis[osis].append(vid)
for osis in lxx_by_osis:
    lxx_by_osis[osis].sort()

same_pairs = cur.execute(
    "SELECT mt_verse_id, lxx_verse_id FROM lxx_crosswalk "
    "WHERE relation='same'").fetchall()
print(f'same pairs: {len(same_pairs)}')

# ---------- co-occurrence / F1 (design section 2) ----------
h_count = defaultdict(int)
g_count = defaultdict(int)
co = defaultdict(lambda: defaultdict(int))
for mtv, lxv in same_pairs:
    hset = set()
    for _wid, _pos, comps in words_by_verse.get(mtv, []):
        hset.update(comps)
    gset = gset_by_verse.get(lxv, set())
    for h in hset:
        h_count[h] += 1
        for g in gset:
            co[h][g] += 1
    for g in gset:
        g_count[g] += 1
total_pairs = len(same_pairs)
print(f'distinct H in pairs: {len(h_count)}; distinct (H,G): '
      f'{sum(len(v) for v in co.values())}')

F1 = {}  # h -> {g: (P, dice, lift)}
for h, gs in co.items():
    if h_count[h] < 5:
        continue
    keep = {}
    for g, c in gs.items():
        p = c / h_count[h]
        if p < 0.15:
            continue
        lift = p / (g_count[g] / total_pairs)
        if lift < 2:
            continue
        dice = 2 * c / (h_count[h] + g_count[g])
        keep[g] = (p, dice, lift)
    if keep:
        F1[h] = keep
print(f'F1 sets: {len(F1)} H numbers')


def support(mtv, lxv):
    """Fraction of Strongs-bearing Hebrew words in mtv with >=1 F1
    candidate in lxv. Returns (support, n_bearing)."""
    gset = gset_by_verse.get(lxv, set())
    if not gset:
        return 0.0, 0
    n = hit = 0
    for _wid, _pos, comps in words_by_verse.get(mtv, []):
        if not comps:
            continue
        n += 1
        for h in comps:
            if any(g in gset for g in F1.get(h, ())):
                hit += 1
                break
    return (hit / n if n else 0.0), n


# ---------- score all delivered pairs ----------
rows = []
low = []
book_stats = defaultdict(lambda: [0, 0, 0])  # book -> [pairs, low, sum_support]
for mtv, lxv in same_pairs:
    s, n = support(mtv, lxv)
    b = verse_book.get(mtv)
    rows.append((mtv, lxv, b, s, n))
    book_stats[b][0] += 1
    book_stats[b][2] += s
    if s < FLOOR_QUARANTINE:
        book_stats[b][1] += 1
        low.append((mtv, lxv, b, s))
rows.sort()
with open(f'{OUT}/stage0_support.tsv', 'w') as f:
    f.write('mt_verse_id\tlxx_verse_id\tbook_id\tsupport\tn_bearing_words\n')
    for r in rows:
        f.write(f'{r[0]}\t{r[1]}\t{r[2]}\t{r[3]:.4f}\t{r[4]}\n')
print(f'pairs scored: {len(rows)}; below 0.2: {len(low)}')

# ---------- repair search ----------
# LXX verses already serving a non-low delivered pair count as claimed.
low_keys = {(m, l) for m, l, _b, _s in low}
claimed = {lxv for mtv, lxv in same_pairs if (mtv, lxv) not in low_keys}
proposals = []  # (mtv, old_lxv or '', new_lxv, s_before, s_after, kind)
unrepaired = []
for mtv, lxv, b, s_before in low:
    osis = mt_osis.get(b)
    best, second = None, 0.0
    for cand in lxx_by_osis.get(osis, []):
        if cand == lxv:
            continue
        s, _n = support(mtv, cand)
        if best is None or s > best[1]:
            second = best[1] if best else 0.0
            best = (cand, s)
        elif s > second:
            second = s
    if best and best[1] >= FLOOR_REPAIR and best[1] >= s_before + REPAIR_MARGIN:
        proposals.append([mtv, lxv, best[0], s_before, best[1], 'repair'])
    else:
        unrepaired.append((mtv, lxv, b, s_before,
                           best[1] if best else 0.0))

# collision resolution: greedy by improvement desc; a target LXX verse
# already claimed (healthy pair or earlier repair) blocks the repair.
proposals.sort(key=lambda p: -(p[4] - p[3]))
accepted, collision_losers = [], []
for p in proposals:
    if p[2] in claimed:
        collision_losers.append(p)
    else:
        claimed.add(p[2])
        accepted.append(p)
print(f'repairs proposed: {len(proposals)}; accepted: {len(accepted)}; '
      f'collision losers: {len(collision_losers)}; unrepaired-low: '
      f'{len(unrepaired)}')

# ---------- Ezra / Nehemiah ----------
ezra_pairs, ezra_unpaired = [], []
for b in (15, 16):
    mtvs = sorted(v for v, bk in verse_book.items() if bk == b)
    for mtv in mtvs:
        best = None
        for cand in lxx_by_osis['2Esdr']:
            s, _n = support(mtv, cand)
            if best is None or s > best[1]:
                best = (cand, s)
        if best and best[1] >= FLOOR_REPAIR and best[0] not in claimed:
            claimed.add(best[0])
            ezra_pairs.append([mtv, '', best[0], 0.0, best[1],
                               'ezra-nehemiah-new'])
        else:
            ezra_unpaired.append((mtv, b, best[1] if best else 0.0))
print(f'Ezra/Nehemiah: paired {len(ezra_pairs)} of 693; '
      f'unpaired: {len(ezra_unpaired)}')

with open(f'{OUT}/stage0_proposals.tsv', 'w') as f:
    f.write('mt_verse_id\told_lxx_verse_id\tnew_lxx_verse_id\t'
            'support_before\tsupport_after\tkind\n')
    for p in accepted + ezra_pairs:
        f.write(f'{p[0]}\t{p[1]}\t{p[2]}\t{p[3]:.4f}\t{p[4]:.4f}\t{p[5]}\n')
with open(f'{OUT}/stage0_unrepaired.tsv', 'w') as f:
    f.write('mt_verse_id\tlxx_verse_id\tbook_id\tsupport\tbest_found\n')
    for r in unrepaired:
        f.write(f'{r[0]}\t{r[1]}\t{r[2]}\t{r[3]:.4f}\t{r[4]:.4f}\n')
    for p in collision_losers:
        f.write(f'{p[0]}\t{p[1]}\t{verse_book[p[0]]}\t{p[3]:.4f}\t'
                f'{p[4]:.4f}\t# collision-loser target {p[2]}\n')
    for mtv, b, bs in ezra_unpaired:
        f.write(f'{mtv}\t\t{b}\t0.0000\t{bs:.4f}\t# ezra-nehemiah unpaired\n')

report = {
    'same_pairs_scored': len(rows),
    'below_floor_0.2': len(low),
    'repairs_proposed': len(proposals),
    'repairs_accepted': len(accepted),
    'repair_collision_losers': len(collision_losers),
    'unrepaired_low': len(unrepaired),
    'ezra_nehemiah_paired': len(ezra_pairs),
    'ezra_nehemiah_unpaired': len(ezra_unpaired),
    'median_support_all': sorted(r[3] for r in rows)[len(rows) // 2],
    'per_book': {
        book_name.get(b, str(b)): {
            'pairs': v[0], 'below_0.2': v[1],
            'mean_support': round(v[2] / v[0], 4) if v[0] else None}
        for b, v in sorted(book_stats.items())},
    'psalm23_check': {
        'mt_ps23_verses': [r[0] for r in rows
                           if verse_book.get(r[0]) == 19 and r[0] in
                           range(14339, 14345)],
    },
}
# Psalm 23 specimen: MT verse ids 14339-14344 per design section 3
spec = []
for mtv in range(14339, 14345):
    s_old, _ = support(mtv, dict(same_pairs).get(mtv))
    prop = [p for p in accepted if p[0] == mtv]
    spec.append({'mt_verse_id': mtv, 'delivered_support': round(s_old, 4),
                 'repair': (prop[0][2], round(prop[0][4], 4)) if prop else None})
report['psalm23_specimen'] = spec
with open(f'{OUT}/stage0_report.json', 'w') as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in report.items() if k != 'per_book'},
                 indent=1, ensure_ascii=False))
print('Psalms row:', report['per_book'].get('Psalms'))
print('Jeremiah row:', report['per_book'].get('Jeremiah'))
