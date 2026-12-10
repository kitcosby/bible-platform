#!/usr/bin/env python3
"""GNTS lemma -> Strong's bridge (CR-009, Kit approved 2026-12-09).

Problem: gnts_words (SBLGNT, 137,554 rows) carries lemmas
(lemma_source, QA-0010) but no Strong's numbers, so every Strong's-
keyed gloss lookup returns '' for SBL words. This builder derives a
lemma -> Strong's bridge from data already in the corpus, by three
independent routes, and stores only what the routes support:

  Route B (same-verse surface match): an SBL token's accent-stripped
  surface is matched against TR (gnt_words) surfaces in the same
  corpus verse (gnts_verses.corpus_verse_id = gnt_verses.
  corpus_verse_id); the token votes for the most frequent Strong's
  among the same-surface TR words of that verse; a lemma's Route B
  Strong's is the majority of its tokens' votes.

  Route C (transliteration): the accent-stripped lemma is
  transliterated letter-by-letter and matched case-insensitively
  against lxx_words.lemma; the lemma's Route C Strong's is the
  majority Strong's of that LXX lemma's rows.

  Route D (KJV alignment; pass 2, 2026-12-09): an SBL token follows
  gnts_alignment (corpus_verse_id + gnts_position) to the KJV word(s)
  it is aligned with; each aligned KJV word whose strongs is Greek
  (LIKE 'G%') casts one vote; a lemma's Route D Strong's is the
  majority of its tokens' votes. Route D is a NOISY witness (the
  alignment is many-to-many; it agrees with the pass-1 bridge on
  ~82% of lemmas where both assign), so it never assigns on its own
  authority except under the adjudication rules below.

Pass 1 (routes B + C) output table gnts_lemma_strongs(lemma PK,
strongs, route, status, votes_b, votes_c):
  both_agree  both routes assign the same Strong's
  route_b     only Route B assigns (route = 'B')
  route_c     only Route C assigns (route = 'C')
  disputed    both routes assign different Strong's numbers;
              strongs is NULL -- never guessed. route = 'B+C'.

Pass 2 adjudication (Route D as tie-breaker / witness; the ONLY
changes it may make -- everything else stays exactly as pass 1
left it):
  adjudicated_d  a disputed lemma whose Route D winner equals the
              Route B winner OR the Route C winner takes that
              Strong's (route = 'B+C+D'). A Route D winner naming a
              third value, or no Route D assignment, leaves the
              lemma disputed.
  route_d     an unassigned lemma (no pass-1 row) is inserted when
              Route D assigns it a single valid Strong's (G<digits>)
              whose vote share is >= 60% of the lemma's total
              Route D votes AND the total is >= 3 (route = 'D').
              Anything weaker stays unassigned -- no row.
Pass-2 rows record votes_d (the Route D winner's vote count);
pass-1 rows keep votes_d NULL.

One data rule (pass 1): lxx_words contains rows whose strongs is
'' (41,925 rows). An empty string is not a Strong's number, so a
Route C vote won by '' counts as NO assignment at table-write time
(the lemma falls back to Route B alone, or to unassigned). The
route-level counts printed by this script are computed BEFORE that
rule, so they reproduce the 2026-12-09 measurement exactly; the
table-level counts printed after differ by exactly the ''-winner
lemmas, which the review CSV names.

Review CSV (default: gnts_strongs_review.csv next to the DB):
every lemma still disputed or still unassigned after adjudication,
with all three routes' picks, vote counts, and the reason it stays.

Gloss text is NOT baked into the bridge: the app resolves
lemma -> strongs -> majority LXX gloss at query time (any row with
a non-NULL strongs gets a gloss; disputed rows stay glossless).

Usage: python3 build_gnts_strongs_bridge.py [db_path] [review_csv]
Deterministic and rerunnable (the table is dropped and rebuilt).
Vote accumulation runs in corpus order (verse, position), which is
also the source tables' rowid order, so majority tie-breaks are
stable across runs and across SQLite/PostgreSQL (compute_bridge /
compute_bridge_v2 take any fetch(sql) callable; the PG apply reuses
them verbatim).
"""
import csv
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter, defaultdict

EXPECTED = {  # 2026-12-09 pass-1 measurement (Muse) -- the gate
    'lemmas_total': 5461, 'route_b': 4515, 'route_c': 3491,
    'union': 4918, 'both': 3088, 'agree': 2974, 'disagree': 114,
    'unassigned': 543, 'tokens_total': 137554,
    'tokens_matched_b': 108150, 'token_coverage': 136707,
}
EXPECTED_D = {  # 2026-12-09 pass-2 measurement (Muse) -- the gate
    'route_d': 5202, 'route_d_review': 436,
}
VALID_STRONGS = re.compile(r'^G\d+$')

TRANS = {'α': 'a', 'β': 'b', 'γ': 'g', 'δ': 'd', 'ε': 'e', 'ζ': 'z',
         'η': 'e', 'θ': 'th', 'ι': 'i', 'κ': 'k', 'λ': 'l', 'μ': 'm',
         'ν': 'n', 'ξ': 'x', 'ο': 'o', 'π': 'p', 'ρ': 'r', 'σ': 's',
         'ς': 's', 'τ': 't', 'υ': 'u', 'φ': 'ph', 'χ': 'ch',
         'ψ': 'ps', 'ω': 'o'}


def strip_acc(s):
    return ''.join(ch for ch in unicodedata.normalize('NFD', s or '')
                   if unicodedata.category(ch) != 'Mn').lower()


def translit(gr):
    return ''.join(TRANS.get(ch, ch) for ch in strip_acc(gr))


def _routes_bc(fetch):
    """Routes B and C (pass 1, verbatim logic).

    Returns (counts, win_b, win_c, lemma_tokens, all_lemmas, s2corp)
    with win_x: lemma -> (strongs, winner_votes).
    """
    s2corp = dict(fetch('SELECT gnt_verse_id, corpus_verse_id '
                        'FROM gnts_verses'))
    corp2g = dict(fetch('SELECT corpus_verse_id, gnt_verse_id '
                        'FROM gnt_verses'))
    tr_by_verse = defaultdict(Counter)
    for vid, surf, st in fetch(
            'SELECT gnt_verse_id, surface, strongs FROM gnt_words '
            'WHERE strongs IS NOT NULL '
            'ORDER BY gnt_verse_id, position'):
        tr_by_verse[vid][(strip_acc(surf), st)] += 1

    per_lemma = defaultdict(Counter)
    lemma_tokens = Counter()
    tok_hit = tok_tot = 0
    for gvid, surf, lem in fetch(
            'SELECT gnt_verse_id, surface, lemma_source '
            'FROM gnts_words ORDER BY gnt_verse_id, position'):
        tok_tot += 1
        if lem:
            lemma_tokens[lem] += 1
        gv = corp2g.get(s2corp.get(gvid))
        if gv is None:
            continue
        key_s = strip_acc(surf)
        cands = [(st, n) for (s, st), n in
                 tr_by_verse.get(gv, {}).items() if s == key_s]
        if cands:
            tok_hit += 1
            st = max(cands, key=lambda x: x[1])[0]
            if lem:
                per_lemma[lem][st] += 1
    win_b = {l: cnt.most_common(1)[0] for l, cnt in per_lemma.items()
             if cnt}                       # lemma -> (strongs, votes)
    lemmas_b = {l: w[0] for l, w in win_b.items()}

    lxx_by_lemma = defaultdict(Counter)
    for lem, st in fetch(
            'SELECT lemma, strongs FROM lxx_words '
            'WHERE strongs IS NOT NULL AND lemma IS NOT NULL '
            'ORDER BY verse_id, position'):
        lxx_by_lemma[lem.lower()][st] += 1
    win_c = {}
    all_lemmas = sorted(lemma_tokens)
    for lem in all_lemmas:
        cnt = lxx_by_lemma.get(translit(lem))
        if cnt:
            win_c[lem] = cnt.most_common(1)[0]  # (strongs, votes)
    lemmas_c = {l: w[0] for l, w in win_c.items()}

    both = set(lemmas_b) & set(lemmas_c)
    agree = sum(1 for l in both if lemmas_b[l] == lemmas_c[l])
    union = set(lemmas_b) | set(lemmas_c)
    counts = {
        'lemmas_total': len(all_lemmas), 'route_b': len(lemmas_b),
        'route_c': len(lemmas_c), 'union': len(union),
        'both': len(both), 'agree': agree,
        'disagree': len(both) - agree,
        'unassigned': len(all_lemmas) - len(union),
        'tokens_total': tok_tot, 'tokens_matched_b': tok_hit,
        'token_coverage': sum(lemma_tokens[l] for l in union),
    }
    return counts, win_b, win_c, lemma_tokens, all_lemmas, s2corp


def _pass1_rows(win_b, win_c, all_lemmas):
    """Pass-1 table rows + review (the ''-winner rule applied)."""
    rows, review = [], []
    for lem in all_lemmas:
        b = win_b.get(lem)          # (strongs, votes) or None
        c = win_c.get(lem)
        b_ok = b is not None and b[0] != ''
        c_ok = c is not None and c[0] != ''
        vb = b[1] if b_ok else 0
        vc = c[1] if c_ok else 0
        note = ''
        if c is not None and c[0] == '':
            note = "route_c majority strongs is '' (not a Strong's)"
        if b_ok and c_ok:
            if b[0] == c[0]:
                rows.append((lem, b[0], 'B+C', 'both_agree', vb, vc))
            else:
                rows.append((lem, None, 'B+C', 'disputed', vb, vc))
                review.append((lem, 'disputed', b[0], c[0], vb, vc,
                               note))
        elif b_ok:
            rows.append((lem, b[0], 'B', 'route_b', vb, vc))
        elif c_ok:
            rows.append((lem, c[0], 'C', 'route_c', vb, vc))
        else:
            review.append((lem, 'unassigned',
                           b[0] if b else '', c[0] if c else '',
                           vb, vc, note))
    return rows, review


def compute_bridge(fetch):
    """Pass 1 only. Returns (counts, rows, review).

    rows:   [(lemma, strongs|None, route, status, votes_b, votes_c)]
    review: [(lemma, status, strongs_b, strongs_c, votes_b, votes_c,
              note)] for disputed + unassigned lemmas.
    """
    counts, win_b, win_c, _lt, all_lemmas, _s = _routes_bc(fetch)
    rows, review = _pass1_rows(win_b, win_c, all_lemmas)
    return counts, rows, review


def _route_d(fetch, s2corp):
    """Route D: gnts token -> gnts_alignment -> kjv_words (G%).

    Returns (win_d, d_totals): win_d lemma -> (strongs, winner
    votes); d_totals lemma -> total Route D votes cast.
    """
    align = defaultdict(list)
    for cvid, kpos, gpos in fetch(
            'SELECT corpus_verse_id, kjv_pos, gnts_position '
            'FROM gnts_alignment '
            'ORDER BY corpus_verse_id, gnts_position, kjv_pos'):
        align[(cvid, gpos)].append(kpos)
    kjv = {}
    for vid, kpos, st in fetch(
            'SELECT verse_id, kjv_pos, strongs FROM kjv_words '
            "WHERE strongs LIKE 'G%'"):
        kjv[(vid, kpos)] = st
    per_lemma = defaultdict(Counter)
    for gvid, pos, lem in fetch(
            'SELECT gnt_verse_id, position, lemma_source '
            'FROM gnts_words ORDER BY gnt_verse_id, position'):
        if not lem:
            continue
        cvid = s2corp.get(gvid)
        if cvid is None:
            continue
        for kpos in align.get((cvid, pos), ()):
            st = kjv.get((cvid, kpos))
            if st:
                per_lemma[lem][st] += 1
    win_d = {l: cnt.most_common(1)[0] for l, cnt in per_lemma.items()
             if cnt}
    d_totals = {l: sum(cnt.values()) for l, cnt in per_lemma.items()}
    return win_d, d_totals


def compute_bridge_v2(fetch):
    """Pass 1 + Route D adjudication. Returns (counts, d_counts,
    rows, review).

    counts:   the pass-1 route-level gate counts (EXPECTED).
    d_counts: {'route_d', 'route_d_review', 'd_agree_pct',
               'adjudicated_d', 'gained_route_d', 'review_rows',
               'token_coverage_v2'}.
    rows:     [(lemma, strongs|None, route, status, votes_b,
                votes_c, votes_d)] -- the full v2 table.
    review:   [(lemma, status, strongs_b, strongs_c, strongs_d,
                votes_b, votes_c, votes_d, note)] for lemmas still
                disputed or still unassigned after adjudication.
    """
    counts, win_b, win_c, lemma_tokens, all_lemmas, s2corp = \
        _routes_bc(fetch)
    rows1, review1 = _pass1_rows(win_b, win_c, all_lemmas)
    win_d, d_totals = _route_d(fetch, s2corp)

    assigned1 = {r[0]: r[1] for r in rows1 if r[1] is not None}
    both_d = [l for l in win_d if l in assigned1]
    d_agree = (100.0 * sum(1 for l in both_d
                           if win_d[l][0] == assigned1[l]) / len(both_d)
               if both_d else 0.0)
    review1_lemmas = {r[0] for r in review1}

    rows = []
    by_lemma1 = {r[0]: r for r in rows1}
    n_adj = n_rd = 0
    review = []
    for lem in all_lemmas:
        d = win_d.get(lem)          # (strongs, winner votes) or None
        dv = d[1] if d else 0
        if lem in by_lemma1:
            l, st, route, status, vb, vc = by_lemma1[lem]
            if status != 'disputed':
                rows.append((l, st, route, status, vb, vc, None))
                continue
            # Rule 1: D sides with B or C -> adjudicated_d.
            sb, sc = win_b[lem][0], win_c[lem][0]
            if d and (d[0] == sb or d[0] == sc):
                rows.append((lem, d[0], 'B+C+D', 'adjudicated_d',
                             vb, vc, dv))
                n_adj += 1
            else:
                rows.append((l, st, route, status, vb, vc, None))
                note = ('route_d names a third value' if d else
                        'no route_d assignment')
                review.append((lem, 'disputed', sb, sc,
                               d[0] if d else '', vb, vc, dv, note))
            continue
        # No pass-1 row (unassigned). Rule 2: strong D only.
        b = win_b.get(lem)
        c = win_c.get(lem)
        sb = b[0] if b else ''
        sc = c[0] if c else ''
        vb = b[1] if (b and b[0] != '') else 0
        vc = c[1] if (c and c[0] != '') else 0
        note = ''
        if c is not None and c[0] == '':
            note = "route_c majority strongs is '' (not a Strong's)"
        if d:
            total = d_totals[lem]
            share = d[1] / total if total else 0.0
            if not VALID_STRONGS.match(d[0]):
                why = (f"route_d winner {d[0]!r} is not a single "
                       f"Strong's")
            elif total < 3:
                why = f'route_d total votes {total} < 3'
            elif share < 0.60:
                why = (f'route_d winner share {share:.0%} < 60% '
                       f'({d[1]}/{total})')
            else:
                why = None
            if why is None:
                rows.append((lem, d[0], 'D', 'route_d', vb, vc, dv))
                n_rd += 1
                continue
            note = (note + '; ' if note else '') + why
        else:
            note = (note + '; ' if note else '') + \
                'no route_d assignment'
        review.append((lem, 'unassigned', sb, sc, d[0] if d else '',
                       vb, vc, dv, note))

    assigned2 = {r[0] for r in rows if r[1] is not None}
    d_counts = {
        'route_d': len(win_d),
        'route_d_review': sum(1 for l in review1_lemmas if l in win_d),
        'd_agree_pct': round(d_agree, 1),
        'adjudicated_d': n_adj,
        'gained_route_d': n_rd,
        'review_rows': len(review),
        'token_coverage_v2': sum(lemma_tokens[l] for l in assigned2),
    }
    return counts, d_counts, rows, review


def main():
    db_path = sys.argv[1] if len(sys.argv) > 1 else 'bible_v2.db'
    review_path = (sys.argv[2] if len(sys.argv) > 2 else
                   os.path.join(os.path.dirname(os.path.abspath(db_path)),
                                'gnts_strongs_review.csv'))
    db = sqlite3.connect(db_path)
    counts, d_counts, rows, review = compute_bridge_v2(
        lambda sql: db.execute(sql).fetchall())
    print('route-level counts, pass 1 (gate):')
    ok = True
    for k, want in EXPECTED.items():
        mark = 'OK' if counts[k] == want else 'MISMATCH'
        if counts[k] != want:
            ok = False
        print(f'  {k}: {counts[k]} (expected {want}) {mark}')
    print('route D counts (gate):')
    for k, want in EXPECTED_D.items():
        mark = 'OK' if d_counts[k] == want else 'MISMATCH'
        if d_counts[k] != want:
            ok = False
        print(f'  {k}: {d_counts[k]} (expected {want}) {mark}')
    print(f"  d_agree_pct (informational): {d_counts['d_agree_pct']}")
    if not ok:
        print('GATE FAILED -- table not written')
        return 1
    db.execute('DROP TABLE IF EXISTS gnts_lemma_strongs')
    db.execute('CREATE TABLE gnts_lemma_strongs ('
               'lemma TEXT PRIMARY KEY, strongs TEXT, route TEXT, '
               'status TEXT, votes_b INTEGER, votes_c INTEGER, '
               'votes_d INTEGER)')
    db.executemany('INSERT INTO gnts_lemma_strongs VALUES (?,?,?,?,?,?,?)',
                   rows)
    db.commit()
    with open(review_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['lemma', 'status', 'strongs_b', 'strongs_c',
                    'strongs_d', 'votes_b', 'votes_c', 'votes_d',
                    'note'])
        w.writerows(sorted(review))
    by_status = Counter(r[3] for r in rows)
    print('adjudication:')
    print(f"  disputed resolved (adjudicated_d): "
          f"{d_counts['adjudicated_d']}")
    print(f"  unassigned gained (route_d): {d_counts['gained_route_d']}")
    print('table-level counts:')
    for s in ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
              'route_d', 'disputed'):
        print(f'  {s}: {by_status.get(s, 0)}')
    print(f'  rows total: {len(rows)}')
    print(f"  token coverage v2: {d_counts['token_coverage_v2']} "
          f"/ {counts['tokens_total']}")
    print(f'  review rows (still disputed + unassigned): {len(review)}')
    print(f'review CSV: {review_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
