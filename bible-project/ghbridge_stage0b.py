#!/usr/bin/env python3
"""Greek-Hebrew bridge, Stage 0 v2: matching-based verse-pair repair.

Supersedes the repair half of ghbridge_stage0.py (v1 per-verse greedy
collided on shifted books: 716/935 collision losers, Psalm 23 itself
unrepaired). Same instrument (F1 candidate sets, pair support), but
repairs are chosen by per-book greedy matching:

- Candidate pairs: support >= 0.6, searched in a window around the
  delivered partner (whole book for books <= 1500 LXX verses, else
  +/-350 LXX verse rows; Ezra+Nehemiah searched jointly over 2 Esdras
  around the interpolated position).
- Greedy assignment by (support desc, delivered-pair first); LXX
  verse capacity 1; MT verse capacity = its delivered partner count.
- A change of partner is accepted as a repair only if new support
  >= 0.6 AND >= delivered support + 0.3; otherwise the delivered pair
  stands (if >= 0.2) or is quarantined (< 0.2, no repair).
- Split MT verses (2 delivered partners) are excluded from repair;
  their pairs stand or quarantine individually.
- Ezra/Nehemiah: no delivered pairs; accepted matches >= 0.6 become
  new pairs (basis content-anchor-2026).

Outputs stage0_proposals.tsv (repairs + Ezra/Nehemiah new pairs),
stage0_validated_pairs.tsv (the effective pairing the rest of the
build uses: mt_verse_id, lxx_verse_id, origin, support), and
stage0b_report.json. Read-only on the DB.
"""
import json
import sqlite3
import sys
from collections import defaultdict

DB = sys.argv[1] if len(sys.argv) > 1 else \
    '/home/hatch/workspace/meqabyan-gloss-work/ghbridge-trial.db'
OUT = '/home/hatch/workspace/meqabyan-gloss-work'
FLOOR_Q = 0.2
FLOOR_R = 0.6
MARGIN = 0.3

con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
cur = con.cursor()

verse_book = dict(cur.execute('SELECT verse_id, book_id FROM verses'))
book_name = dict(cur.execute('SELECT book_id, name_en FROM books'))
mt_osis = {}
for osis, mtb in cur.execute(
        'SELECT osis, mt_book_id FROM lxx_books WHERE mt_book_id IS NOT NULL'):
    mt_osis[mtb] = osis
mt_osis[15] = '2Esdr'
mt_osis[16] = '2Esdr'

words_by_verse = defaultdict(list)
for wid, vid, pos, strongs in cur.execute(
        'SELECT word_id, verse_id, word_pos, strongs FROM words '
        'ORDER BY verse_id, word_pos'):
    comps = [s.strip() for s in strongs.split(',')] if strongs else []
    words_by_verse[vid].append((wid, pos, comps))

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


def pool_for(books):
    """All LXX verse ids for a book group, across every osis mapped to
    those books (Daniel has two: Dan + DanTh, both delivered into)."""
    oses = {o for o, mb in cur.execute(
        'SELECT osis, mt_book_id FROM lxx_books') if mb in books}
    if 15 in books or 16 in books:
        oses.add('2Esdr')
    pool = sorted(v for o in oses for v in lxx_by_osis[o])
    return pool, {v: i for i, v in enumerate(pool)}

same_pairs = cur.execute(
    "SELECT mt_verse_id, lxx_verse_id FROM lxx_crosswalk "
    "WHERE relation='same'").fetchall()
delivered = defaultdict(list)
for m, l in same_pairs:
    delivered[m].append(l)

# ---- F1 over delivered pairs (as stage 0 v1 / design section 2) ----
h_count = defaultdict(int)
g_count = defaultdict(int)
co = defaultdict(lambda: defaultdict(int))
for mtv, lxv in same_pairs:
    hset = set()
    for _w, _p, comps in words_by_verse.get(mtv, []):
        hset.update(comps)
    gset = gset_by_verse.get(lxv, set())
    for h in hset:
        h_count[h] += 1
        for g in gset:
            co[h][g] += 1
    for g in gset:
        g_count[g] += 1
total_pairs = len(same_pairs)
F1 = {}
for h, gs in co.items():
    if h_count[h] < 5:
        continue
    keep = {}
    for g, c in gs.items():
        p = c / h_count[h]
        if p < 0.15:
            continue
        if p / (g_count[g] / total_pairs) < 2:
            continue
        keep[g] = p
    if keep:
        F1[h] = keep
print(f'F1 sets: {len(F1)}', flush=True)


def support(mtv, lxv):
    gset = gset_by_verse.get(lxv)
    if not gset:
        return 0.0
    n = hit = 0
    for _w, _p, comps in words_by_verse.get(mtv, []):
        if not comps:
            continue
        n += 1
        for h in comps:
            if any(g in gset for g in F1.get(h, ())):
                hit += 1
                break
    return hit / n if n else 0.0


delivered_support = {(m, l): support(m, l) for m, l in same_pairs}
split_verses = {m for m, ls in delivered.items() if len(ls) > 1}
print(f'delivered scored; split verses: {len(split_verses)}', flush=True)

# ---- per-book matching ----
# groups: (list of MT books, osis). Ezra+Nehemiah joint.
groups = []
seen_books = set()
for b in sorted(set(verse_book.values())):
    if b > 39 or b in seen_books:
        continue
    if b in (15, 16):
        if 15 not in seen_books:
            groups.append(([15, 16], '2Esdr'))
            seen_books.update((15, 16))
        continue
    osis = mt_osis.get(b)
    if osis:
        groups.append(([b], osis))
        seen_books.add(b)

validated = {}   # (mtv, lxv) -> (origin, support)
proposals = []   # repairs + ezra new
quarantined = []  # (mtv, lxv, support) delivered pairs excluded
stats = {}

for books, osis in groups:
    mtvs = sorted(v for v, bk in verse_book.items() if bk in books)
    lxx_list, idx = pool_for(books)
    whole = len(lxx_list) <= 1500
    # expected LXX index per MT verse (for Ezra: interpolation)
    if books == [15, 16]:
        n_mt = len(mtvs)
        expected = {m: int(i * len(lxx_list) / n_mt)
                    for i, m in enumerate(mtvs)}
    else:
        expected = {}
        for m in mtvs:
            if delivered.get(m):
                expected[m] = idx[delivered[m][0]]
            else:
                expected[m] = 0
    cands = []  # (support, is_delivered, mtv, lxv)
    for m in mtvs:
        if m in split_verses:
            continue
        e = expected[m]
        if whole:
            window = lxx_list
        else:
            window = lxx_list[max(0, e - 350):e + 351]
        dset = set(delivered.get(m, []))
        for lxv in window:
            s = support(m, lxv)
            if s >= FLOOR_R:
                cands.append((s, 1 if lxv in dset else 0, m, lxv))
    cands.sort(key=lambda c: (-c[0], -c[1]))
    cap_mt = {m: max(1, len(delivered.get(m, []))) for m in mtvs}
    used_lxx = set()
    assigned = defaultdict(list)
    for s, _d, m, lxv in cands:
        if lxv in used_lxx or len(assigned[m]) >= cap_mt[m]:
            continue
        used_lxx.add(lxv)
        assigned[m].append((lxv, s))
    n_rep = n_new = n_quar = n_keep = 0
    for m in mtvs:
        dlist = delivered.get(m, [])
        if m in split_verses:
            for lxv in dlist:
                s = delivered_support[(m, lxv)]
                if s >= FLOOR_Q:
                    validated[(m, lxv)] = ('delivered-split', s)
                    n_keep += 1
                else:
                    quarantined.append((m, lxv, s))
                    n_quar += 1
            continue
        asg = assigned.get(m, [])
        if books == [15, 16]:
            if asg:
                lxv, s = asg[0]
                proposals.append([m, '', lxv, 0.0, s, 'ezra-nehemiah-new'])
                validated[(m, lxv)] = ('content-anchor-2026', s)
                n_new += 1
            continue
        d = dlist[0] if dlist else None
        ds = delivered_support.get((m, d), 0.0) if d else 0.0
        if asg and asg[0][0] != d:
            lxv, s = asg[0]
            if s >= ds + MARGIN:
                proposals.append([m, d, lxv, ds, s, 'repair'])
                validated[(m, lxv)] = ('content-anchor-2026', s)
                n_rep += 1
            elif d is not None and ds >= FLOOR_Q:
                validated[(m, d)] = ('delivered', ds)
                n_keep += 1
            elif d is not None:
                quarantined.append((m, d, ds))
                n_quar += 1
        elif d is not None:
            if ds >= FLOOR_Q:
                validated[(m, d)] = ('delivered', ds)
                n_keep += 1
            else:
                quarantined.append((m, d, ds))
                n_quar += 1
    label = '+'.join(book_name.get(b, str(b)) for b in books)
    stats[label] = {'mt_verses': len(mtvs), 'repairs': n_rep,
                    'new_pairs': n_new, 'quarantined_pairs': n_quar,
                    'kept_pairs': n_keep}
    print(f'{label}: repairs {n_rep}, new {n_new}, quarantined {n_quar}, '
          f'kept {n_keep}', flush=True)

with open(f'{OUT}/stage0_proposals.tsv', 'w') as f:
    f.write('mt_verse_id\told_lxx_verse_id\tnew_lxx_verse_id\t'
            'support_before\tsupport_after\tkind\n')
    for p in sorted(proposals, key=lambda p: p[0]):
        f.write(f'{p[0]}\t{p[1]}\t{p[2]}\t{p[3]:.4f}\t{p[4]:.4f}\t{p[5]}\n')
with open(f'{OUT}/stage0_validated_pairs.tsv', 'w') as f:
    f.write('mt_verse_id\tlxx_verse_id\torigin\tsupport\n')
    for (m, l), (origin, s) in sorted(validated.items()):
        f.write(f'{m}\t{l}\t{origin}\t{s:.4f}\n')
with open(f'{OUT}/stage0_quarantined.tsv', 'w') as f:
    f.write('mt_verse_id\tlxx_verse_id\tsupport\n')
    for m, l, s in sorted(quarantined):
        f.write(f'{m}\t{l}\t{s:.4f}\n')

repairs = [p for p in proposals if p[5] == 'repair']
ezra = [p for p in proposals if p[5] == 'ezra-nehemiah-new']
spec = []
deliv = dict(same_pairs)
for mtv in range(14339, 14345):
    prop = [p for p in repairs if p[0] == mtv]
    spec.append({'mt_verse_id': mtv,
                 'delivered_support': round(delivered_support[(mtv, deliv[mtv])], 4),
                 'repair_to': prop[0][2] if prop else None,
                 'support_after': round(prop[0][4], 4) if prop else None})
report = {
    'validated_pairs': len(validated),
    'repairs': len(repairs),
    'ezra_nehemiah_new': len(ezra),
    'quarantined_pairs': len(quarantined),
    'psalm23_specimen': spec,
    'per_group': stats,
}
with open(f'{OUT}/stage0b_report.json', 'w') as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in report.items() if k != 'per_group'},
                 indent=1))
print('Psalms:', stats.get('Psalms'), '\nJeremiah:', stats.get('Jeremiah'),
      '\nEzra+Nehemiah:', stats.get('Ezra+Nehemiah'))
