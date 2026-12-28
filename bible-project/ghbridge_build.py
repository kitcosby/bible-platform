#!/usr/bin/env python3
"""Greek-Hebrew bridge: Stage 1 concordance + Stage 2/3 matcher + gate.

Implements GREEK_HEBREW_BRIDGE_DESIGN_2026-12-28.md SS4 on the Stage-0
validated pairs (stage0c_validated_pairs.tsv). Modes:
  match  -- compute concordance (gold verses excluded from training),
            run the matcher over all validated pairs, score on gold,
            write proposals/nulls/gate JSON to the workdir. No DB writes.
  apply  -- (separate script ghbridge_apply.py)
All output is COMPUTED best-effort (design SS4, Grades).
"""
import sqlite3, csv, json, re, sys, collections

WORK = '/home/hatch/workspace/meqabyan-gloss-work'
DB = f'file:{WORK}/ghbridge-trial.db?mode=ro'

STOP = set('''the of and or to a an in on for with from by as at is be it its that this
one who which not no also than then when where into unto upon over under out about
he she they them his her their our your my me him us you i thou thee thy ye'''.split())

def toks(text):
    if not text:
        return set()
    return {t for t in re.findall(r"[a-z][a-z\-']+", text.lower())
            if len(t) >= 4 and t not in STOP}

def main():
    db = sqlite3.connect(DB, uri=True)
    # ---------- inputs ----------
    pairs = {}          # mt_verse_id -> (lxx_verse_id, source)
    pair_src = {}
    for line in open(f'{WORK}/stage0c_validated_pairs.tsv'):
        p = line.rstrip('\n').split('\t')
        if len(p) >= 4 and p[0].isdigit():
            pairs[int(p[0])] = int(p[1]); pair_src[int(p[0])] = p[2]
    gold_links = {}     # mt_word_id -> (lxx_verse_id, lxx_position)
    gold_null = set()
    gold_words = set()
    for r in csv.DictReader(open(f'{WORK}/gold_alignment.tsv'), delimiter='\t'):
        wid = int(r['mt_word_id']); gold_words.add(wid)
        if r['lxx_position']:
            gold_links[wid] = (int(r['lxx_verse_id']), int(r['lxx_position']))
        else:
            gold_null.add(wid)
    wverse = dict(db.execute("SELECT word_id, verse_id FROM words"))
    gold_mt_verses = {wverse[w] for w in gold_words}
    # stratum of each MT verse, from gold_verses.tsv via verses table
    stratum_of_verse = {}
    book_stratum = {}
    for line in open(f'{WORK}/gold_verses.tsv'):
        p = line.rstrip('\n').split('\t')
        if len(p) == 4 and p[0].isdigit():
            row = db.execute("SELECT verse_id FROM verses WHERE book_id=? AND chapter=? AND verse=?",
                             (int(p[0]), int(p[1]), int(p[2]))).fetchone()
            stratum_of_verse[row[0]] = p[3]
    # ---------- load words ----------
    hwords = collections.defaultdict(list)   # verse_id -> [(word_id, pos, strongs, pointed)]
    for wid, vid, pos, st, pt in db.execute(
            "SELECT word_id, verse_id, word_pos, strongs, pointed FROM words "
            "WHERE verse_id IN (SELECT verse_id FROM verses WHERE book_id<=39)"):
        hwords[vid].append((wid, pos, st, pt))
    gwords = collections.defaultdict(list)   # lxx verse_id -> [(position, strongs, gloss, bol_gloss, lemma)]
    for vid, pos, st, gl, bg, lem in db.execute(
            "SELECT verse_id, position, strongs, gloss, bol_gloss, lemma FROM lxx_words"):
        gwords[vid].append((pos, st, gl, bg, lem))
    for v in hwords.values(): v.sort()
    for v in gwords.values(): v.sort()
    # ---------- Stage 1: seed concordance (gold verses excluded) ----------
    cooc = collections.Counter(); hcount = collections.Counter(); gcount = collections.Counter()
    npairs = 0
    for mtv, lxv in pairs.items():
        if mtv in gold_mt_verses:
            continue
        hs = {w[2] for w in hwords.get(mtv, []) if w[2]}
        gs = {g[1] for g in gwords.get(lxv, []) if g[1]}
        if not hs or not gs:
            continue
        npairs += 1
        for h in hs: hcount[h] += 1
        for g in gs: gcount[g] += 1
        for h in hs:
            for g in gs:
                cooc[(h, g)] += 1
    f1 = {}             # h -> {g: (dice, p, lift, cooc)}
    conc_rows = []
    for (h, g), c in cooc.items():
        if hcount[h] < 5:
            continue
        p = c / hcount[h]
        lift = p / (gcount[g] / npairs)
        if p >= 0.15 and lift >= 2:
            dice = 2 * c / (hcount[h] + gcount[g])
            f1.setdefault(h, {})[g] = (dice, p, lift, c)
            conc_rows.append((h, g, c, hcount[h], gcount[g], dice, p, lift))
    with open(f'{WORK}/concordance.tsv', 'w') as f:
        f.write('h_strongs\tg_strongs\tcooccur_verses\th_verses\tg_verses\tdice\tp_g_given_h\tlift\tf1\n')
        for r in sorted(conc_rows):
            f.write('\t'.join(str(x) for x in r) + '\t1\n')
    print(f'Stage 1: training pairs={npairs} H with F1 set={len(f1)} concordance rows={len(conc_rows)}')
    # ---------- corroboration families ----------
    hgloss = {}
    for st, src, gl in db.execute("SELECT strongs, source, gloss FROM glosses"):
        if st not in hgloss or src == 'bdb':
            hgloss[st] = toks(gl)
    wa = collections.defaultdict(list)       # hebrew_word_id -> [kjv_word_id]
    for hw, kw in db.execute("SELECT hebrew_word_id, kjv_word_id FROM word_alignment WHERE hebrew_word_id IS NOT NULL AND kjv_word_id IS NOT NULL"):
        wa[hw].append(kw)
    kjvpos = dict(db.execute("SELECT kjv_word_id, kjv_pos FROM kjv_words"))
    la = collections.defaultdict(set)        # (grid_verse_id, kjv_pos) -> {lxx_position}
    for gv, kp, lp in db.execute("SELECT grid_verse_id, kjv_pos, lxx_position FROM lxx_alignment"):
        la[(gv, kp)].add(lp)
    # ---------- Stage 2/3: matcher ----------
    proposals = []      # (mt_word_id, mt_verse_id, lxx_verse_id, lxx_position, method, evidence)
    nulls = []          # (mt_word_id, mt_verse_id, reason)
    MESON = {'mesos', 'meson', 'ana'}
    for mtv, lxv in pairs.items():
        hw = hwords.get(mtv, []); gw = gwords.get(lxv, [])
        if not hw:
            continue
        nh, ng = len(hw), len(gw)
        gpos_by_strongs = collections.defaultdict(list)
        for (pos, st, gl, bg, lem) in gw:
            if st: gpos_by_strongs[st].append(pos)
        ginfo = {pos: (st, gl, bg, lem) for (pos, st, gl, bg, lem) in gw}
        # candidate sets (F1 n verse, +-0.15 window)
        cand = {}       # word_id -> {gpos: (dice, p, dist)}
        for (wid, hpos, st, pt) in hw:
            if not st or st not in f1:
                continue
            hrel = hpos / nh
            d = {}
            for g in f1[st]:
                for gpos in gpos_by_strongs.get(g, []):
                    dist = abs(hrel - gpos / ng)
                    if dist <= 0.15:
                        dice, p, lift, c = f1[st][g]
                        if gpos not in d or dice > d[gpos][0]:
                            d[gpos] = (dice, p, dist)
            if d: cand[wid] = d
        # how many H words claim each Greek position (for uncontested test)
        claim_count = collections.Counter()
        for wid, d in cand.items():
            for gpos in d: claim_count[gpos] += 1
        # pivot positions per word (delivered pairs only: lxx_alignment was
        # built against the delivered partner)
        pivot = {}
        if pair_src.get(mtv) == 'delivered':
            for (wid, hpos, st, pt) in hw:
                ps = set()
                for kw in wa.get(wid, []):
                    kp = kjvpos.get(kw)
                    if kp is not None:
                        ps |= la.get((mtv, kp), set())
                if ps: pivot[wid] = ps
        # claimable pairs
        claimable = []  # (word_id, gpos, dice, p, dist, evidence)
        for (wid, hpos, st, pt) in hw:
            d = cand.get(wid)
            if not d: continue
            htok = hgloss.get(st, set())
            for gpos, (dice, p, dist) in d.items():
                gst, ggl, gbg, glem = ginfo[gpos]
                ev = []
                if gpos in pivot.get(wid, set()): ev.append('kjv-pivot')
                if htok and (toks(ggl) | toks(gbg)) & htok: ev.append('gloss-token')
                uncontested = len(d) == 1 and claim_count[gpos] == 1
                if ev:
                    claimable.append((wid, gpos, dice, p, dist, '+'.join(ev)))
                elif uncontested:
                    claimable.append((wid, gpos, dice, p, dist, 'strongs-uncontested'))
        # competition: greedy by (strength desc, dist asc), monotone
        hpos_of = {wid: hpos for (wid, hpos, st, pt) in hw}
        pt_of = {wid: pt for (wid, hpos, st, pt) in hw}
        lem_of = {pos: lem for (pos, st, gl, bg, lem) in gw}
        claimable.sort(key=lambda x: (-x[2], x[4], x[0], x[1]))
        linked_w = {}; linked_g = {}
        lost = set()
        for (wid, gpos, dice, p, dist, ev) in claimable:
            if wid in linked_w or gpos in linked_g:
                if wid not in linked_w: lost.add(wid)
                continue
            cross = False; white = False
            for w2, g2 in linked_w.items():
                if (hpos_of[wid] - hpos_of[w2]) * (gpos - g2) < 0:
                    cross = True
                    if ('־' in (pt_of[wid] or '') or '־' in (pt_of[w2] or '')
                            or lem_of.get(gpos) in MESON or lem_of.get(g2) in MESON):
                        white = True
            if cross and not white:
                lost.add(wid); continue
            if cross and white: ev += '+crossing-whitelisted'
            linked_w[wid] = gpos; linked_g[gpos] = wid
            proposals.append((wid, mtv, lxv, gpos, 'gh-bridge',
                              f'strongs:{ev};dice={dice:.3f};p={p:.3f}'))
        # null accounting for this verse
        for (wid, hpos, st, pt) in hw:
            if wid in linked_w: continue
            if not st:
                reason = 'no-strongs'
            elif wid in lost:
                reason = 'competition-lost'
            elif st not in f1 or not any(g in gpos_by_strongs for g in f1.get(st, {})):
                reason = 'no-counterpart'
            else:
                reason = 'below-threshold'
            nulls.append((wid, mtv, reason))
    with open(f'{WORK}/proposals.tsv', 'w') as f:
        f.write('mt_word_id\tmt_verse_id\tlxx_verse_id\tlxx_position\tmethod\tevidence\n')
        for r in proposals: f.write('\t'.join(str(x) for x in r) + '\n')
    with open(f'{WORK}/nulls.tsv', 'w') as f:
        f.write('mt_word_id\tmt_verse_id\treason\n')
        for r in nulls: f.write('\t'.join(str(x) for x in r) + '\n')
    print(f'Stage 2/3: proposals={len(proposals)} nulls={len(nulls)} '
          f'null-reasons={dict(collections.Counter(r[2] for r in nulls))}')
    # ---------- gate on gold ----------
    prop_by_word = {p[0]: (p[2], p[3]) for p in proposals}
    gate = {}
    def score(wids_links, wids_all):
        prop = [(w, prop_by_word[w]) for w in wids_all if w in prop_by_word]
        correct = sum(1 for w, pr in prop if gold_links.get(w) == pr)
        prec = correct / len(prop) if prop else 0.0
        rec = correct / len(wids_links) if wids_links else 0.0
        return {'proposed': len(prop), 'correct': correct,
                'precision': round(prec, 4), 'gold_links': len(wids_links),
                'recall': round(rec, 4)}
    all_link_words = [w for w in gold_links]
    all_gold_words = list(gold_words)
    gate['combined'] = score(all_link_words, all_gold_words)
    for s in sorted(set(stratum_of_verse.values())):
        vs = {v for v, ss in stratum_of_verse.items() if ss == s}
        lw = [w for w in gold_links if wverse[w] in vs]
        aw = [w for w in gold_words if wverse[w] in vs]
        gate[s] = score(lw, aw)
    c = gate['combined']
    verdict = (c['precision'] >= 0.90 and c['recall'] >= 0.75 and c['gold_links'] >= 500)
    per = {}
    for s, g in gate.items():
        if s == 'combined': continue
        ok = g['precision'] >= 0.80 if g['gold_links'] >= 40 else None
        per[s] = ('UNJUDGED' if ok is None else ('PASS' if ok else 'FAIL'))
    gate['_verdict'] = {'combined_pass': verdict, 'per_stratum': per}
    with open(f'{WORK}/gate.json', 'w') as f:
        json.dump(gate, f, indent=1, ensure_ascii=False)
    print(json.dumps(gate, indent=1, ensure_ascii=False))

if __name__ == '__main__':
    main()
