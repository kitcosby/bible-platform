#!/usr/bin/env python3
"""GNTS lemma -> Strong's bridge (CR-009, Kit approved 2026-12-09).

Problem: gnts_words (SBLGNT, 137,554 rows) carries lemmas
(lemma_source, QA-0010) but no Strong's numbers, so every Strong's-
keyed gloss lookup returns '' for SBL words. This builder derives a
lemma -> Strong's bridge from data already in the corpus, by two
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

Output table gnts_lemma_strongs(lemma PK, strongs, route, status,
votes_b, votes_c):
  both_agree  both routes assign the same Strong's
  route_b     only Route B assigns (route = 'B')
  route_c     only Route C assigns (route = 'C')
  disputed    both routes assign different Strong's numbers;
              strongs is NULL -- never guessed. route = 'B+C'.

One data rule: lxx_words contains rows whose strongs is '' (41,925
rows). An empty string is not a Strong's number, so a Route C vote
won by '' counts as NO assignment at table-write time (the lemma
falls back to Route B alone, or to unassigned). The route-level
counts printed by this script are computed BEFORE that rule, so
they reproduce the 2026-12-09 measurement exactly; the table-level
counts printed after differ by exactly the ''-winner lemmas, which
the review CSV names.

Review CSV (default: gnts_strongs_review.csv next to the DB):
every disputed and every unassigned lemma, with both routes' picks
and vote counts.

Gloss text is NOT baked into the bridge: the app resolves
lemma -> strongs -> majority LXX gloss at query time.

Usage: python3 build_gnts_strongs_bridge.py [db_path] [review_csv]
Deterministic and rerunnable (the table is dropped and rebuilt).
Vote accumulation runs in corpus order (verse, position), which is
also the source tables' rowid order, so majority tie-breaks are
stable across runs and across SQLite/PostgreSQL (compute_bridge
takes any fetch(sql) callable; the PG apply reuses it verbatim).
"""
import csv
import os
import sqlite3
import sys
import unicodedata
from collections import Counter, defaultdict

EXPECTED = {  # 2026-12-09 measurement (Muse) -- the gate
    'lemmas_total': 5461, 'route_b': 4515, 'route_c': 3491,
    'union': 4918, 'both': 3088, 'agree': 2974, 'disagree': 114,
    'unassigned': 543, 'tokens_total': 137554,
    'tokens_matched_b': 108150, 'token_coverage': 136707,
}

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


def compute_bridge(fetch):
    """fetch(sql) -> iterable of rows. Returns (counts, rows, review).

    rows:   [(lemma, strongs|None, route, status, votes_b, votes_c)]
    review: [(lemma, status, strongs_b, strongs_c, votes_b, votes_c,
              note)] for disputed + unassigned lemmas.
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
    return counts, rows, review


def main():
    db_path = sys.argv[1] if len(sys.argv) > 1 else 'bible_v2.db'
    review_path = (sys.argv[2] if len(sys.argv) > 2 else
                   os.path.join(os.path.dirname(os.path.abspath(db_path)),
                                'gnts_strongs_review.csv'))
    db = sqlite3.connect(db_path)
    counts, rows, review = compute_bridge(
        lambda sql: db.execute(sql).fetchall())
    print('route-level counts (gate):')
    ok = True
    for k, want in EXPECTED.items():
        mark = 'OK' if counts[k] == want else 'MISMATCH'
        if counts[k] != want:
            ok = False
        print(f'  {k}: {counts[k]} (expected {want}) {mark}')
    if not ok:
        print('GATE FAILED -- table not written')
        return 1
    db.execute('DROP TABLE IF EXISTS gnts_lemma_strongs')
    db.execute('CREATE TABLE gnts_lemma_strongs ('
               'lemma TEXT PRIMARY KEY, strongs TEXT, route TEXT, '
               'status TEXT, votes_b INTEGER, votes_c INTEGER)')
    db.executemany('INSERT INTO gnts_lemma_strongs VALUES (?,?,?,?,?,?)',
                   rows)
    db.commit()
    with open(review_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['lemma', 'status', 'strongs_b', 'strongs_c',
                    'votes_b', 'votes_c', 'note'])
        w.writerows(sorted(review))
    by_status = Counter(r[3] for r in rows)
    print('table-level counts:')
    for s in ('both_agree', 'route_b', 'route_c', 'disputed'):
        print(f'  {s}: {by_status.get(s, 0)}')
    print(f'  rows total: {len(rows)}')
    print(f'  review rows (disputed + unassigned): {len(review)}')
    print(f'review CSV: {review_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
