#!/usr/bin/env python3
"""Gold adjudication sheets for the Greek-Hebrew bridge.

For each verse in gold_verses.tsv: the MT words (id, pos, pointed,
Strongs, BDB gloss), the Stage-0 validated LXX partner's words
(position, surface, lemma, Strongs, gloss), and the scaffold's draft
proposal per Hebrew word (F1 candidate in verse nearest in relative
position - the design section 3 method). The draft is an aid; the
gold is the hand correction of it.
"""
import sqlite3
import sys
from collections import defaultdict

DB = '/home/hatch/workspace/meqabyan-gloss-work/ghbridge-trial.db'
OUT = '/home/hatch/workspace/meqabyan-gloss-work'
con = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
cur = con.cursor()

verse_id_of = {}
for vid, b, c, v in cur.execute(
        'SELECT verse_id, book_id, chapter, verse FROM verses'):
    verse_id_of[(b, c, v)] = vid
validated = {}
for line in open(f'{OUT}/stage0c_validated_pairs.tsv'):
    p = line.rstrip('\n').split('\t')
    if p[0].isdigit():
        validated[int(p[0])] = int(p[1])

words_by_verse = defaultdict(list)
for wid, vid, pos, pointed, strongs in cur.execute(
        'SELECT word_id, verse_id, word_pos, pointed, strongs FROM words '
        'ORDER BY verse_id, word_pos'):
    comps = [s.strip() for s in strongs.split(',')] if strongs else []
    words_by_verse[vid].append((wid, pos, pointed, comps))
gloss_of = {}
for s, g in cur.execute(
        "SELECT strongs, gloss FROM glosses WHERE source='bdb'"):
    gloss_of[s] = g
lxx_words = defaultdict(list)
for vid, pos, surf, lemma, strongs, gloss in cur.execute(
        'SELECT verse_id, position, surface, lemma, strongs, gloss '
        'FROM lxx_words ORDER BY verse_id, position'):
    lxx_words[vid].append((pos, surf, lemma, strongs, gloss))
lxx_ref = {vid: (o, c, v) for vid, o, c, v in cur.execute(
    'SELECT verse_id, osis, chapter, verse FROM lxx_verses')}

# F1 (delivered pairs) for draft proposals
same_pairs = cur.execute(
    "SELECT mt_verse_id, lxx_verse_id FROM lxx_crosswalk "
    "WHERE relation='same'").fetchall()
gset_by_verse = defaultdict(set)
for vid, strongs in cur.execute(
        'SELECT verse_id, strongs FROM lxx_words WHERE strongs IS NOT NULL'):
    gset_by_verse[vid].add(strongs)
h_count = defaultdict(int)
g_count = defaultdict(int)
co = defaultdict(lambda: defaultdict(int))
for mtv, lxv in same_pairs:
    hset = set()
    for _w, _p, _pt, comps in words_by_verse.get(mtv, []):
        hset.update(comps)
    gs = gset_by_verse.get(lxv, set())
    for h in hset:
        h_count[h] += 1
        for g in gs:
            co[h][g] += 1
    for g in gs:
        g_count[g] += 1
tp = len(same_pairs)
F1 = {}
for h, gs in co.items():
    if h_count[h] < 5:
        continue
    keep = {g for g, c in gs.items()
            if c / h_count[h] >= 0.15
            and (c / h_count[h]) / (g_count[g] / tp) >= 2}
    if keep:
        F1[h] = keep

gold = []
for i, line in enumerate(open(f'{OUT}/gold_verses.tsv')):
    if i == 0:
        continue
    b, c, v, stratum = line.rstrip('\n').split('\t')
    gold.append((int(b), int(c), int(v), stratum))

out = []
for b, c, v, stratum in gold:
    mtv = verse_id_of[(b, c, v)]
    lxv = validated.get(mtv)
    out.append(f'\n=== MT book {b} {c}:{v} [{stratum}] verse_id={mtv} '
               f'-> LXX verse_id={lxv} {lxx_ref.get(lxv)} ===')
    mws = words_by_verse[mtv]
    gws = lxx_words.get(lxv, [])
    gpos = {pos: (surf, lemma, st, gl) for pos, surf, lemma, st, gl in gws}
    for wid, pos, pointed, comps in mws:
        gl = '; '.join(gloss_of.get(h, '?') for h in comps) if comps else '-'
        # draft proposal
        cand = []
        if comps:
            f1 = set()
            for h in comps:
                f1.update(F1.get(h, ()))
            n_g = max(1, len(gws))
            rel_h = pos / max(1, len(mws))
            for gp, surf, lemma, st, ggl in gws:
                if st in f1:
                    cand.append((abs(gp / n_g - rel_h), gp, surf))
            cand.sort()
        draft = f' -> draft LXX pos {cand[0][1]} ({cand[0][2]})' if cand \
            else ' -> draft NULL'
        out.append(f'  H{pos} id={wid} {pointed} [{" ".join(comps)}] '
                   f'"{gl}"{draft}')
    for pos, surf, lemma, st, gl in gws:
        out.append(f'  G{pos} {surf} [{lemma}] [{st}] "{gl}"')
open(f'{OUT}/gold_sheets.txt', 'w').write('\n'.join(out) + '\n')
print(f'sheets for {len(gold)} verses written')
