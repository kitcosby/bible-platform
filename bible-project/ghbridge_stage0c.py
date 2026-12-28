#!/usr/bin/env python3
"""Greek-Hebrew bridge, Stage 0 v3: sequence-alignment verse pairing.

Supersedes stage0b's matching (see bridge-build-progress.md: greedy
matching lacks sequence coherence and mis-repaired the Psalm 23 type
specimen). Method per book group:

- Monotone DP alignment of the MT verse sequence against the LXX
  verse sequence of the book's pool. Match gain = support - 0.5;
  a pair is matchable iff support >= 0.55; banded around the
  delivered partner index (or interpolated index for Ezra/Nehemiah).
- Acceptance: a DP match to a NEW partner is a repair iff support
  >= 0.6 AND >= delivered support + 0.15 (design floor 0.6; margin
  0.15 chosen because the design's own Psalm 23 specimen repairs
  include +0.17 and +0.30 improvements). A DP match to the delivered
  partner validates it. Otherwise the delivered pair stands if its
  support >= 0.2, else it is quarantined.
- Split MT verses (2 delivered partners) are excluded from DP; their
  pairs stand (>= 0.2) or quarantine individually, and their LXX
  partners are blocked from DP.
- Daniel is NOT DP-aligned (two LXX traditions, Dan + DanTh, share
  the book; no single sequence). Daniel keeps the v2 greedy-matching
  result, recomputed here with the same acceptance rules.
- Ezra+Nehemiah: DP against the 2 Esdras sequence, interpolated
  expected positions; matches >= 0.6 become new pairs.

Outputs (suffix c): stage0c_proposals.tsv, stage0c_validated_pairs.tsv,
stage0c_quarantined.tsv, stage0c_report.json. Read-only on the DB.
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
MARGIN = 0.15
DP_MIN = 0.55
GAIN0 = 0.5

con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
cur = con.cursor()

verse_book = dict(cur.execute('SELECT verse_id, book_id FROM verses'))
verse_ref = {vid: (b, c, v) for vid, b, c, v in cur.execute(
    'SELECT verse_id, book_id, chapter, verse FROM verses')}
book_name = dict(cur.execute('SELECT book_id, name_en FROM books'))

words_by_verse = defaultdict(list)
for wid, vid, pos, strongs in cur.execute(
        'SELECT word_id, verse_id, word_pos, strongs FROM words '
        'ORDER BY verse_id, word_pos'):
    comps = [s.strip() for s in strongs.split(',')] if strongs else []
    words_by_verse[vid].append((wid, pos, comps))
# per-verse F1 candidate sets per word (for fast support)
word_cands = {}
for vid, ws in words_by_verse.items():
    word_cands[vid] = ws  # filled with F1 sets below, after F1 built

gset_by_verse = defaultdict(set)
for vid, strongs in cur.execute(
        'SELECT verse_id, strongs FROM lxx_words WHERE strongs IS NOT NULL'):
    gset_by_verse[vid].add(strongs)
lxx_osis = dict(cur.execute('SELECT verse_id, osis FROM lxx_verses'))
osis_of = lxx_osis

same_pairs = cur.execute(
    "SELECT mt_verse_id, lxx_verse_id FROM lxx_crosswalk "
    "WHERE relation='same'").fetchall()
delivered = defaultdict(list)
for m, l in same_pairs:
    delivered[m].append(l)
split_verses = {m for m, ls in delivered.items() if len(ls) > 1}

# ---- F1 over delivered pairs ----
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

# per-word candidate frozensets for fast support
cand_sets = {}
for vid, ws in words_by_verse.items():
    lst = []
    for _w, _p, comps in ws:
        if not comps:
            continue
        s = set()
        for h in comps:
            s.update(F1.get(h, ()))
        lst.append(frozenset(s))
    cand_sets[vid] = lst


def support(mtv, lxv):
    gset = gset_by_verse.get(lxv)
    if not gset:
        return 0.0
    lst = cand_sets.get(mtv, [])
    if not lst:
        return 0.0
    hit = sum(1 for s in lst if s & gset)
    return hit / len(lst)


delivered_support = {(m, l): support(m, l) for m, l in same_pairs}

# ---- book groups ----
book_oses = defaultdict(set)
for osis, mtb in cur.execute(
        'SELECT osis, mt_book_id FROM lxx_books WHERE mt_book_id IS NOT NULL'):
    book_oses[mtb].add(osis)
groups = []  # (books, pool_verse_ids sorted, mode)
for b in range(1, 40):
    if b in (15, 16):
        continue
    pool = sorted(v for o in book_oses.get(b, ()) for v in
                  [x for x, oo in lxx_osis.items() if oo == o])
    groups.append(([b], pool, 'daniel' if b == 27 else 'dp'))
pool_ez = sorted(v for v, o in lxx_osis.items() if o == '2Esdr')
groups.append(([15, 16], pool_ez, 'dp'))

validated = {}
proposals = []
quarantined = []
stats = {}

BAND = {19: 220, 24: 400}  # Psalms, Jeremiah wider bands
DEFAULT_BAND = 150


def run_dp(books, pool, label):
    mtvs = sorted((v for v, bk in verse_book.items() if bk in books),
                  key=lambda v: (verse_ref[v][0], verse_ref[v][1],
                                 verse_ref[v][2]))
    pool_index = {v: i for i, v in enumerate(pool)}
    blocked = set()
    for m in mtvs:
        if m in split_verses:
            blocked.update(delivered.get(m, []))
    B = [v for v in pool if v not in blocked]
    b_index = {v: i for i, v in enumerate(B)}
    # expected B-index per MT verse
    exp = {}
    if books == [15, 16]:
        for i, m in enumerate(mtvs):
            exp[m] = int(i * len(B) / max(1, len(mtvs)))
    else:
        last = 0
        for m in mtvs:
            if delivered.get(m) and delivered[m][0] in b_index:
                last = b_index[delivered[m][0]]
            exp[m] = last
    W = max(BAND.get(books[0], DEFAULT_BAND) if len(books) == 1
            else DEFAULT_BAND, 40)
    A = [m for m in mtvs if m not in split_verses]
    n, m_len = len(A), len(B)
    NEG = float('-inf')
    # DP over banded rows: prev/cur arrays over B indices
    prev = [0.0] * (m_len + 1)
    back = []  # per row: dict j->choice for backtrack within band
    sup_cache = {}
    for i in range(1, n + 1):
        mtv = A[i - 1]
        e = exp[mtv]
        lo = max(0, e - W)
        hi = min(m_len - 1, e + W)
        cur = [NEG] * (m_len + 1)
        cur[0] = 0.0
        row_back = {}
        lst = cand_sets.get(mtv, [])
        for j in range(1, m_len + 1):
            best = prev[j]  # skip A_i
            choice = 'up'
            if cur[j - 1] > best:
                best = cur[j - 1]  # skip B_j
                choice = 'left'
            if lo <= j - 1 <= hi:
                lxv = B[j - 1]
                key = (mtv, lxv)
                s = sup_cache.get(key)
                if s is None:
                    s = support(mtv, lxv)
                    sup_cache[key] = s
                if s >= DP_MIN:
                    v = prev[j - 1] + (s - GAIN0)
                    if v > best:
                        best = v
                        choice = 'diag'
            cur[j] = best
            if choice != 'up':
                row_back[j] = choice
        back.append(row_back)
        prev = cur
    # backtrack
    matches = {}
    i, j = n, m_len
    while i > 0:
        row_back = back[i - 1]
        ch = row_back.get(j)
        if ch == 'diag':
            matches[A[i - 1]] = B[j - 1]
            i -= 1
            j -= 1
        elif ch == 'left':
            j -= 1
        else:
            i -= 1
    return mtvs, matches, sup_cache


for books, pool, mode in groups:
    label = '+'.join(book_name.get(b, str(b)) for b in books)
    mtvs_all = sorted(v for v, bk in verse_book.items() if bk in books)
    n_rep = n_new = n_quar = n_keep = 0
    if mode == 'dp':
        mtvs, matches, cache = run_dp(books, pool, label)
        for m in mtvs_all:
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
            d = dlist[0] if dlist else None
            ds = delivered_support.get((m, d), 0.0) if d else 0.0
            dp = matches.get(m)
            if books == [15, 16]:
                if dp is not None:
                    s = cache.get((m, dp)) or support(m, dp)
                    if s >= FLOOR_R:
                        proposals.append([m, '', dp, 0.0, s,
                                          'ezra-nehemiah-new'])
                        validated[(m, dp)] = ('content-anchor-2026', s)
                        n_new += 1
                continue
            if dp is not None and dp != d:
                s = cache.get((m, dp))
                if s is None:
                    s = support(m, dp)
                if s >= FLOOR_R and s >= ds + MARGIN:
                    proposals.append([m, d, dp, ds, s, 'repair'])
                    validated[(m, dp)] = ('content-anchor-2026', s)
                    n_rep += 1
                    continue
            if d is not None:
                if ds >= FLOOR_Q:
                    validated[(m, d)] = ('delivered', ds)
                    n_keep += 1
                else:
                    quarantined.append((m, d, ds))
                    n_quar += 1
    else:
        # Daniel: v2-style greedy matching over the joint pool
        pool_index = {v: i for i, v in enumerate(pool)}
        cands = []
        for m in mtvs_all:
            if m in split_verses:
                continue
            dset = set(delivered.get(m, []))
            for lxv in pool:
                s = support(m, lxv)
                if s >= FLOOR_R:
                    cands.append((s, 1 if lxv in dset else 0, m, lxv))
        cands.sort(key=lambda c: (-c[0], -c[1]))
        used = set()
        assigned = {}
        for s, _dd, m, lxv in cands:
            if lxv in used or m in assigned:
                continue
            used.add(lxv)
            assigned[m] = (lxv, s)
        for m in mtvs_all:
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
            d = dlist[0] if dlist else None
            ds = delivered_support.get((m, d), 0.0) if d else 0.0
            asg = assigned.get(m)
            if asg and asg[0] != d and asg[1] >= ds + MARGIN:
                proposals.append([m, d, asg[0], ds, asg[1], 'repair'])
                validated[(m, asg[0])] = ('content-anchor-2026', asg[1])
                n_rep += 1
            elif d is not None:
                if ds >= FLOOR_Q:
                    validated[(m, d)] = ('delivered', ds)
                    n_keep += 1
                else:
                    quarantined.append((m, d, ds))
                    n_quar += 1
    stats[label] = {'mt_verses': len(mtvs_all), 'repairs': n_rep,
                    'new_pairs': n_new, 'quarantined_pairs': n_quar,
                    'kept_pairs': n_keep}
    print(f'{label}: repairs {n_rep}, new {n_new}, quarantined {n_quar}, '
          f'kept {n_keep}', flush=True)

with open(f'{OUT}/stage0c_proposals.tsv', 'w') as f:
    f.write('mt_verse_id\told_lxx_verse_id\tnew_lxx_verse_id\t'
            'support_before\tsupport_after\tkind\n')
    for p in sorted(proposals, key=lambda p: p[0]):
        f.write(f'{p[0]}\t{p[1]}\t{p[2]}\t{p[3]:.4f}\t{p[4]:.4f}\t{p[5]}\n')
with open(f'{OUT}/stage0c_validated_pairs.tsv', 'w') as f:
    f.write('mt_verse_id\tlxx_verse_id\torigin\tsupport\n')
    for (m, l), (origin, s) in sorted(validated.items()):
        f.write(f'{m}\t{l}\t{origin}\t{s:.4f}\n')
with open(f'{OUT}/stage0c_quarantined.tsv', 'w') as f:
    f.write('mt_verse_id\tlxx_verse_id\tsupport\n')
    for m, l, s in sorted(quarantined):
        f.write(f'{m}\t{l}\t{s:.4f}\n')

repairs = [p for p in proposals if p[5] == 'repair']
ezra = [p for p in proposals if p[5] == 'ezra-nehemiah-new']
deliv = {}
for m, l in same_pairs:
    deliv.setdefault(m, l)
spec = []
for mtv in range(14339, 14345):
    prop = [p for p in repairs if p[0] == mtv]
    spec.append({'mt_verse_id': mtv,
                 'delivered_support': round(delivered_support[(mtv, deliv[mtv])], 4),
                 'repair_to': prop[0][2] if prop else None,
                 'support_after': round(prop[0][4], 4) if prop else None})
report = {'validated_pairs': len(validated), 'repairs': len(repairs),
          'ezra_nehemiah_new': len(ezra),
          'quarantined_pairs': len(quarantined),
          'psalm23_specimen': spec, 'per_group': stats}
with open(f'{OUT}/stage0c_report.json', 'w') as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in report.items() if k != 'per_group'},
                 indent=1))
