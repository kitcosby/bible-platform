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

Pass 3 (split joint tags; Kit approved 2026-12-09): Route D's
vote counting splits a comma-joined joint KJV tag (e.g.
'G3588,G934') and counts ONE vote for EACH component Strong's
for that aligned token; every other Route D mechanic (alignment
join, G% filter, corpus-order accumulation, majority winner) is
unchanged. Adjudication re-runs ONLY over the pass-2 review set
(475 lemmas: 9 disputed + 466 unassigned), under the same two
rules with the split-D votes; pass-1 and pass-2 assignments are
never revisited. Run with --pass3: the mode first verifies the
DB's existing table equals compute_bridge_v2's output exactly
(GATE A: the pass-2 pre-state, 4,995 rows), and only then applies
the pass-3 deltas (UPDATEs for resolved disputed rows, INSERTs
for new route_d rows). Newly adjudicated rows record votes_d as
the split-D winner's vote count.

Pass 4 (exclude the article; Kit approved 2026-12-09): Route
D vote counting now drops every vote for G3588 (the article)
-- standalone G3588 tags AND the G3588 component of split
joint tags (pass-3 splitting stays in force for all other
components). Vote shares and totals are computed over the
remaining (non-article) votes. Pass 3 left 8 disputed lemmas
unresolved precisely because the article accumulated as many
split votes as the content word it was bound to (exact ties,
won by first-encountered G3588; for hieros the article won
outright 148-147). Adjudication re-runs ONLY over the pass-3
review set (467 lemmas: 8 disputed + 459 unassigned) under
the standing rules with the article-free split-D votes;
pass-1/2/3 assignments are never revisited. Run with
--pass4: the mode first verifies the DB's existing table
equals the recomputed pass-3 end state exactly (GATE A: the
pass-3 pre-state for pass 4, 5,002 rows), and only then
applies the pass-4 deltas. Newly adjudicated rows record
votes_d as the article-free split-D winner's vote count.

Pass 6 (Route E -- lexicon headword matching; Kit approved
2026-12-10): after pass 5 the only unassigned lemmas left are
the 444 in the pass-4 review set (614 tokens) -- mostly
Semitic proper names and rare words no corpus route reaches.
Route E assigns a Strong's from two published lexica by
HEADWORD, not by corpus co-occurrence:

  E_T  TBESG (STEP Bible / Tyndale House, CC BY 4.0): the
       set of eStrong base numbers whose Unicode Greek
       headword matches the lemma.
  E_D  Dodson Greek-English Lexicon (public domain / CC0):
       the set of Strong's numbers whose headword (Beta
       Code in the CSV, converted to Unicode mechanically)
       matches the lemma.

Matching is EXACT after normalization only (no fuzzy or
edit-distance matching): strip accents/breathings (NFD,
drop combining marks), case-fold, unify final sigma
(ς -> σ). Both lexicon files are SHA-256 verified against
the pass-5 sourcing pass's checksums before use.

Assignment rules, in order (ONLY over the 444 pass-4
review lemmas; every previously assigned row is untouched):
  1. E_T and E_D both present and agree on a single
     Strong's -> assign it.
  2. Exactly one of E_T / E_D present, with a single
     Strong's -> assign from that lexicon.
  3. Either lexicon gives MULTIPLE Strong's (homographs):
     if the lemma's below-bar article-free Route D winner
     is among the candidates, assign the D winner; else
     the lemma stays in review with the candidate set
     recorded.
  4. E_T and E_D disagree (both single, different): if
     the below-bar Route D winner matches one of them,
     assign that one (D as tiebreak); else the lemma
     stays in review with both candidates recorded.
  5. Neither lexicon lists the headword -> stays in
     review.
New rows: route = 'E', status = 'route_e', with the B/C/D
vote projections carried from the pass-4 review row. Run
with --pass6: the mode first verifies the DB's existing
table equals the recomputed pass-4 end state exactly
(GATE A: 5,017 rows), and only then applies the pass-6
INSERTs. Any new assignment displays a gloss immediately
where its Strong's has LXX gloss text or a Dodson fallback
row (pass 5).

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


def _route_d_split(fetch, s2corp):
    """Route D with joint-tag splitting (pass 3): each aligned
    KJV word whose strongs passes the G% filter casts one vote
    for EACH comma-separated component of its tag. Returns
    (win_d, d_totals) with totals counting component votes."""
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
                for comp in st.split(','):
                    per_lemma[lem][comp] += 1
    win_d = {l: cnt.most_common(1)[0] for l, cnt in per_lemma.items()
             if cnt}
    d_totals = {l: sum(cnt.values()) for l, cnt in per_lemma.items()}
    return win_d, d_totals


def compute_pass3(fetch, rows_v2, review_v2):
    """Pass-3 adjudication over the pass-2 review set only.

    rows_v2 / review_v2 are compute_bridge_v2's outputs (the
    verified pre-state). Returns (updates, inserts, review3,
    stats): updates/inserts are full 7-column table rows;
    review3 keeps the v2 review's 9-column shape with split-D
    picks and pass-3 blocking reasons; stats carries the outcome
    lists and the v3 token coverage.
    """
    _counts, win_b, win_c, lemma_tokens, _all, s2corp = \
        _routes_bc(fetch)
    win_d3, d_totals3 = _route_d_split(fetch, s2corp)
    by_lemma2 = {r[0]: r for r in rows_v2}

    updates, inserts, review3 = [], [], []
    resolved, gained = [], []
    for (lem, status2, sb2, sc2, _sd2, _vb2, _vc2, _vd2,
         _note2) in review_v2:
        d = win_d3.get(lem)        # (strongs, winner votes) / None
        dv = d[1] if d else 0
        total3 = d_totals3.get(lem, 0)
        if status2 == 'disputed':
            sb, sc = win_b[lem][0], win_c[lem][0]
            if (sb, sc) != (sb2, sc2):
                raise ValueError(
                    f'pre-state mismatch for disputed {lem}: '
                    f'recomputed B/C {(sb, sc)} != review {(sb2, sc2)}')
            _l, _st, _rt, _s, vb, vc, _vd = by_lemma2[lem]
            if d and (d[0] == sb or d[0] == sc):
                updates.append((lem, d[0], 'B+C+D', 'adjudicated_d',
                                vb, vc, dv))
                resolved.append((lem, d[0], dv))
            else:
                if d:
                    note = (f'route_d (split) winner {d[0]} equals '
                            f'neither route_b ({sb}) nor route_c '
                            f'({sc}) pick')
                else:
                    note = 'no route_d (split) assignment'
                review3.append((lem, 'disputed', sb, sc,
                                d[0] if d else '', vb, vc, dv, note))
            continue
        # Unassigned in v2 (no table row). Same ''-rule vote
        # projection as pass 2 for the review/row vote columns.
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
            share = d[1] / total3 if total3 else 0.0
            if not VALID_STRONGS.match(d[0]):
                why = (f"route_d (split) winner {d[0]!r} is not a "
                       f"single Strong's")
            elif total3 < 3:
                why = f'route_d (split) total votes {total3} < 3'
            elif share < 0.60:
                why = (f'route_d (split) winner share {share:.0%} '
                       f'< 60% ({d[1]}/{total3})')
            else:
                why = None
            if why is None:
                inserts.append((lem, d[0], 'D', 'route_d',
                                vb, vc, dv))
                gained.append((lem, d[0], dv, total3))
                continue
            note = (note + '; ' if note else '') + why
        else:
            note = (note + '; ' if note else '') + \
                'no route_d (split) assignment'
        review3.append((lem, 'unassigned', sb, sc,
                        d[0] if d else '', vb, vc, dv, note))

    assigned3 = {r[0] for r in rows_v2 if r[1] is not None}
    assigned3 |= {r[0] for r in updates}
    assigned3 |= {r[0] for r in inserts}
    stats = {
        'resolved': resolved, 'gained': gained,
        'review_rows': len(review3),
        'token_coverage_v3': sum(lemma_tokens[l]
                                 for l in assigned3),
        'assigned_lemmas': len(assigned3),
    }
    return updates, inserts, review3, stats


# Pass-2 table state -- the GATE A pre-state for --pass3.
EXPECTED_V2 = {'rows': 4995, 'both_agree': 2974, 'route_b': 1470,
               'route_c': 355, 'adjudicated_d': 62, 'route_d': 125,
               'disputed': 9}

ARTICLE = 'G3588'


def _route_d_noarticle(fetch, s2corp):
    """Route D with joint-tag splitting (pass 3) AND article
    exclusion (pass 4): each aligned KJV word whose strongs
    passes the G% filter casts one vote for EACH comma-
    separated component of its tag, EXCEPT G3588 (the
    article), whose votes are dropped entirely. Totals count
    only the remaining (non-article) component votes.
    Returns (win_d, d_totals)."""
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
                for comp in st.split(','):
                    if comp != ARTICLE:
                        per_lemma[lem][comp] += 1
    win_d = {l: cnt.most_common(1)[0] for l, cnt in per_lemma.items()
             if cnt}
    d_totals = {l: sum(cnt.values()) for l, cnt in per_lemma.items()}
    return win_d, d_totals


def v3_state(fetch, rows_v2=None, review_v2=None):
    """The pass-3 end state, recomputed from source: pass-2
    rows with the pass-3 deltas folded in, plus the pass-3
    review list. Returns (rows_v3, review3, stats3)."""
    if rows_v2 is None or review_v2 is None:
        _counts, _dc, rows_v2, review_v2 = compute_bridge_v2(fetch)
    updates3, inserts3, review3, stats3 = compute_pass3(
        fetch, rows_v2, review_v2)
    by_lemma = {r[0]: r for r in rows_v2}
    for r in updates3:
        by_lemma[r[0]] = r
    for r in inserts3:
        by_lemma[r[0]] = r
    rows_v3 = [by_lemma[lem] for lem in sorted(by_lemma)]
    return rows_v3, review3, stats3


def compute_pass4(fetch, rows_v3, review_v3):
    """Pass-4 adjudication over the pass-3 review set only,
    with article-free split-D votes. Returns (updates, inserts,
    review4, stats) in the same shapes as compute_pass3."""
    _counts, win_b, win_c, lemma_tokens, _all, s2corp = \
        _routes_bc(fetch)
    win_d4, d_totals4 = _route_d_noarticle(fetch, s2corp)
    by_lemma3 = {r[0]: r for r in rows_v3}

    updates, inserts, review4 = [], [], []
    resolved, gained = [], []
    for (lem, status3, sb3, sc3, _sd3, _vb3, _vc3, _vd3,
         _note3) in review_v3:
        d = win_d4.get(lem)        # (strongs, winner votes) / None
        dv = d[1] if d else 0
        total4 = d_totals4.get(lem, 0)
        if status3 == 'disputed':
            sb, sc = win_b[lem][0], win_c[lem][0]
            if (sb, sc) != (sb3, sc3):
                raise ValueError(
                    f'pre-state mismatch for disputed {lem}: '
                    f'recomputed B/C {(sb, sc)} != review {(sb3, sc3)}')
            _l, _st, _rt, _s, vb, vc, _vd = by_lemma3[lem]
            if d and (d[0] == sb or d[0] == sc):
                updates.append((lem, d[0], 'B+C+D', 'adjudicated_d',
                                vb, vc, dv))
                resolved.append((lem, d[0], dv))
            else:
                if d:
                    note = (f'route_d (no-article) winner {d[0]} '
                            f'equals neither route_b ({sb}) nor '
                            f'route_c ({sc}) pick')
                else:
                    note = 'no route_d (no-article) assignment'
                review4.append((lem, 'disputed', sb, sc,
                                d[0] if d else '', vb, vc, dv, note))
            continue
        # Unassigned in v3 (no table row). Same ''-rule vote
        # projection as passes 2/3 for the review/row columns.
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
            share = d[1] / total4 if total4 else 0.0
            if not VALID_STRONGS.match(d[0]):
                why = (f"route_d (no-article) winner {d[0]!r} is "
                       f"not a single Strong's")
            elif total4 < 3:
                why = (f'route_d (no-article) total votes '
                       f'{total4} < 3')
            elif share < 0.60:
                why = (f'route_d (no-article) winner share '
                       f'{share:.0%} < 60% ({d[1]}/{total4})')
            else:
                why = None
            if why is None:
                inserts.append((lem, d[0], 'D', 'route_d',
                                vb, vc, dv))
                gained.append((lem, d[0], dv, total4))
                continue
            note = (note + '; ' if note else '') + why
        else:
            note = (note + '; ' if note else '') + \
                'no route_d (no-article) assignment'
        review4.append((lem, 'unassigned', sb, sc,
                        d[0] if d else '', vb, vc, dv, note))

    assigned4 = {r[0] for r in rows_v3 if r[1] is not None}
    assigned4 |= {r[0] for r in updates}
    assigned4 |= {r[0] for r in inserts}
    stats = {
        'resolved': resolved, 'gained': gained,
        'review_rows': len(review4),
        'token_coverage_v4': sum(lemma_tokens[l]
                                 for l in assigned4),
        'assigned_lemmas': len(assigned4),
    }
    return updates, inserts, review4, stats


# Pass-3 table state -- the GATE A pre-state for --pass4.
EXPECTED_V3 = {'rows': 5002, 'both_agree': 2974, 'route_b': 1470,
               'route_c': 355, 'adjudicated_d': 63, 'route_d': 132,
               'disputed': 8}
EXPECTED_V3_DISPUTED = ['βασίλειον', 'γάζα', 'δῶμα', 'κόμη',
                        'μηρός', 'νῶτος', 'πλατύς', 'ἱερός']


def main_pass4(db_path, review_path):
    db = sqlite3.connect(db_path)
    fetch = lambda sql: db.execute(sql).fetchall()
    existing = [tuple(r) for r in fetch(
        'SELECT lemma, strongs, route, status, votes_b, votes_c, '
        'votes_d FROM gnts_lemma_strongs ORDER BY lemma')]
    counts, d_counts, rows_v2, review_v2 = compute_bridge_v2(fetch)
    ok = all(counts[k] == v for k, v in EXPECTED.items())
    ok_d = all(d_counts[k] == v for k, v in EXPECTED_D.items())
    print('pass-1 gate:', 'OK' if ok else 'MISMATCH')
    print('route D gate:', 'OK' if ok_d else 'MISMATCH')
    rows_v3, review3, _stats3 = v3_state(fetch, rows_v2, review_v2)
    same = sorted(rows_v3) == sorted(existing)
    by_status = Counter(r[3] for r in existing)
    pre = {'rows': len(existing)}
    pre.update({s: by_status.get(s, 0) for s in
                ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
                 'route_d', 'disputed')})
    disputed_now = sorted(r[0] for r in existing
                          if r[3] == 'disputed')
    print('GATE A pre-state counts:', pre)
    print('GATE A expected:        ', EXPECTED_V3)
    print('GATE A rows == computed v3:', same)
    print('GATE A disputed set == named 8:',
          disputed_now == sorted(EXPECTED_V3_DISPUTED))
    if not (ok and ok_d and same and pre == EXPECTED_V3
            and disputed_now == sorted(EXPECTED_V3_DISPUTED)):
        print('GATE A FAILED -- nothing written')
        return 1
    updates, inserts, review4, stats = compute_pass4(fetch, rows_v3,
                                                     review3)
    print('GATE B pass-4 outcomes:')
    print(f"  disputed resolved (adjudicated_d): {len(updates)}")
    for lem, st, dv in stats['resolved']:
        print(f'    {lem} -> {st} (no-article D winner votes {dv})')
    print(f"  unassigned gained (route_d): {len(inserts)}")
    for lem, st, dv, tot in stats['gained']:
        print(f'    {lem} -> {st} ({dv}/{tot} no-article D votes)')
    cur = db.cursor()
    n_upd = 0
    for lem, st, route, status, vb, vc, vd in updates:
        cur.execute(
            'UPDATE gnts_lemma_strongs SET strongs=?, route=?, '
            'status=?, votes_d=? WHERE lemma=? AND status=?',
            (st, route, status, vd, lem, 'disputed'))
        n_upd += cur.rowcount
    cur.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES (?,?,?,?,?,?,?)',
        inserts)
    db.commit()
    print(f'deltas applied: {n_upd} updates, {len(inserts)} inserts')
    assert n_upd == len(updates)
    with open(review_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['lemma', 'status', 'strongs_b', 'strongs_c',
                    'strongs_d', 'votes_b', 'votes_c', 'votes_d',
                    'note'])
        w.writerows(sorted(review4))
    post = Counter()
    for status, n in fetch('SELECT status, count(*) FROM '
                           'gnts_lemma_strongs GROUP BY status'):
        post[status] = n
    print('table-level counts (post):')
    for s in ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
              'route_d', 'disputed'):
        print(f'  {s}: {post.get(s, 0)}')
    print(f"  rows total: {sum(post.values())}")
    print(f"  token coverage v4: {stats['token_coverage_v4']} "
          f"/ {counts['tokens_total']}")
    print(f"  review rows (still disputed + unassigned): "
          f"{len(review4)}")
    print(f'review CSV: {review_path}')
    return 0


def main_pass3(db_path, review_path):
    db = sqlite3.connect(db_path)
    fetch = lambda sql: db.execute(sql).fetchall()
    existing = [tuple(r) for r in fetch(
        'SELECT lemma, strongs, route, status, votes_b, votes_c, '
        'votes_d FROM gnts_lemma_strongs ORDER BY lemma')]
    counts, d_counts, rows, review = compute_bridge_v2(fetch)
    ok = all(counts[k] == v for k, v in EXPECTED.items())
    ok_d = all(d_counts[k] == v for k, v in EXPECTED_D.items())
    print('pass-1 gate:', 'OK' if ok else 'MISMATCH')
    print('route D gate:', 'OK' if ok_d else 'MISMATCH')
    same = sorted(rows) == sorted(existing)
    by_status = Counter(r[3] for r in existing)
    pre = {'rows': len(existing)}
    pre.update({s: by_status.get(s, 0) for s in
                ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
                 'route_d', 'disputed')})
    print('GATE A pre-state counts:', pre)
    print('GATE A expected:        ', EXPECTED_V2)
    print('GATE A rows == computed v2:', same)
    if not (ok and ok_d and same and pre == EXPECTED_V2):
        print('GATE A FAILED -- nothing written')
        return 1
    updates, inserts, review3, stats = compute_pass3(fetch, rows,
                                                     review)
    print('GATE B pass-3 outcomes:')
    print(f"  disputed resolved (adjudicated_d): {len(updates)}")
    for lem, st, dv in stats['resolved']:
        print(f'    {lem} -> {st} (split-D winner votes {dv})')
    print(f"  unassigned gained (route_d): {len(inserts)}")
    for lem, st, dv, tot in stats['gained']:
        print(f'    {lem} -> {st} ({dv}/{tot} split-D votes)')
    cur = db.cursor()
    n_upd = 0
    for lem, st, route, status, vb, vc, vd in updates:
        cur.execute(
            'UPDATE gnts_lemma_strongs SET strongs=?, route=?, '
            'status=?, votes_d=? WHERE lemma=? AND status=?',
            (st, route, status, vd, lem, 'disputed'))
        n_upd += cur.rowcount
    cur.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES (?,?,?,?,?,?,?)',
        inserts)
    db.commit()
    print(f'deltas applied: {n_upd} updates, {len(inserts)} inserts')
    assert n_upd == len(updates)
    with open(review_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['lemma', 'status', 'strongs_b', 'strongs_c',
                    'strongs_d', 'votes_b', 'votes_c', 'votes_d',
                    'note'])
        w.writerows(sorted(review3))
    post = Counter()
    for status, n in fetch('SELECT status, count(*) FROM '
                           'gnts_lemma_strongs GROUP BY status'):
        post[status] = n
    print('table-level counts (post):')
    for s in ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
              'route_d', 'disputed'):
        print(f'  {s}: {post.get(s, 0)}')
    print(f"  rows total: {sum(post.values())}")
    print(f"  token coverage v3: {stats['token_coverage_v3']} "
          f"/ {counts['tokens_total']}")
    print(f"  review rows (still disputed + unassigned): "
          f"{len(review3)}")
    print(f'review CSV: {review_path}')
    return 0


# Pass-4 table state -- the GATE A pre-state for --pass6.
EXPECTED_V4 = {'rows': 5017, 'both_agree': 2974, 'route_b': 1470,
               'route_c': 355, 'adjudicated_d': 71, 'route_d': 147,
               'disputed': 0}

# Lexicon files for Route E (pass 6), SHA-256 as recorded by
# the 2026-12-09 sourcing pass (lexicon-gap/SHA256SUMS.txt).
TBESG_SHA256 = ('734a5b64a1152f67604bf09d32f15c0ba537151961752fcf'
                '168087b41b4d93ea')
DODSON_SHA256 = ('46951bf82c40ed35caa8557db190a828b744e305e9619'
                 'd9451ea5690a90d7101')
DEFAULT_TBESG = os.path.expanduser(
    '~/workspace/plat-verify/lexicon-gap/tbesg/TBESG.txt')
DEFAULT_DODSON = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'dodson.csv')


def _sha256_file(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def norm_headword(s):
    """Route E normalization: strip accents/breathings,
    case-fold, unify final sigma. Exact matching only."""
    return strip_acc(s).replace('ς', 'σ').strip()


_BETA = {'a': 'α', 'b': 'β', 'g': 'γ', 'd': 'δ', 'e': 'ε',
         'z': 'ζ', 'h': 'η', 'q': 'θ', 'i': 'ι', 'k': 'κ',
         'l': 'λ', 'm': 'μ', 'n': 'ν', 'c': 'ξ', 'o': 'ο',
         'p': 'π', 'r': 'ρ', 't': 'τ', 'u': 'υ', 'f': 'φ',
         'x': 'χ', 'y': 'ψ', 'w': 'ω'}
_BETA_DIACR = set('()/\\=+|_')


def beta_to_unicode(word):
    """Mechanical Beta Code -> Unicode conversion (TLG
    conventions): '*' capitalizes the next letter; diacritic
    characters are carried through the parse and dropped
    (normalization strips them anyway); 's' is a final sigma
    at word end, medial sigma elsewhere; s1 = medial sigma,
    s2/s3 = final sigma."""
    letters = []  # (greek_char_or_'s'-placeholder, capital?)
    cap = False
    i = 0
    while i < len(word):
        ch = word[i]
        if ch == '*':
            cap = True
            i += 1
            continue
        if ch in _BETA_DIACR:
            i += 1
            continue
        if ch == 's':
            if i + 1 < len(word) and word[i + 1] in '123':
                kind = word[i + 1]
                letters.append(('ς' if kind in '23' else 'σ', cap))
                cap = False
                i += 2
                continue
            letters.append(('s', cap))
            cap = False
            i += 1
            continue
        low = ch.lower()
        if low in _BETA:
            letters.append((_BETA[low], cap))
            cap = False
            i += 1
            continue
        letters.append((ch, cap))
        cap = False
        i += 1
    out = []
    for j, (c, cp) in enumerate(letters):
        if c == 's':
            c = 'ς' if j == len(letters) - 1 else 'σ'
        if cp:
            c = c.upper()
        out.append(c)
    return ''.join(out)


def load_tbesg(path):
    """TBESG -> {normalized headword: set of G-numbers}.
    Data rows: tab-separated, eStrong (plain G<digits>) in
    column 0, Unicode Greek headword(s) in column 3
    (comma-separated variant forms are all indexed)."""
    got = _sha256_file(path)
    if got != TBESG_SHA256:
        raise ValueError(f'TBESG checksum mismatch: {got}')
    m = defaultdict(set)
    n = 0
    with open(path, encoding='utf-8-sig') as f:
        for line in f:
            if not line.startswith('G'):
                continue
            parts = line.rstrip('\n').split('\t')
            if len(parts) < 8 or not VALID_STRONGS.match(parts[0]):
                continue
            n += 1
            g = 'G' + str(int(parts[0][1:]))
            for form in parts[3].split(','):
                key = norm_headword(form)
                if key:
                    m[key].add(g)
    return m, n


def load_dodson_headwords(path):
    """Dodson CSV -> {normalized headword: set of G-numbers}.
    Tab-separated with a header row; column 0 is the plain
    Strong's number (zero-padded), column 2 the headword in
    Beta Code (comma-separated variant forms are all
    indexed after conversion)."""
    got = _sha256_file(path)
    if got != DODSON_SHA256:
        raise ValueError(f'Dodson checksum mismatch: {got}')
    m = defaultdict(set)
    n = 0
    with open(path, encoding='utf-8') as f:
        for row in csv.reader(f, delimiter='\t'):
            if len(row) < 3 or not row[0].isdigit():
                continue
            n += 1
            g = 'G' + str(int(row[0]))
            for form in row[2].split(','):
                form = form.strip()
                if not form:
                    continue
                key = norm_headword(beta_to_unicode(form))
                if key:
                    m[key].add(g)
    return m, n


def v4_state(fetch, rows_v3=None, review_v3=None):
    """The pass-4 end state, recomputed from source: pass-3
    rows with the pass-4 deltas folded in, plus the pass-4
    review list. Returns (rows_v4, review4, stats4)."""
    if rows_v3 is None or review_v3 is None:
        rows_v3, review_v3, _s3 = v3_state(fetch)
    updates4, inserts4, review4, stats4 = compute_pass4(
        fetch, rows_v3, review_v3)
    by_lemma = {r[0]: r for r in rows_v3}
    for r in updates4:
        by_lemma[r[0]] = r
    for r in inserts4:
        by_lemma[r[0]] = r
    rows_v4 = [by_lemma[lem] for lem in sorted(by_lemma)]
    return rows_v4, review4, stats4


def compute_pass6(fetch, rows_v4, review4, e_t, e_d):
    """Pass-6 Route E adjudication over the pass-4 review
    set only (all unassigned; the disputed class is empty).

    e_t / e_d: normalized-headword -> set-of-Strong's maps
    from TBESG / Dodson. Returns (inserts, review6, stats):
    inserts are full 7-column table rows (route 'E',
    status 'route_e'); review6 keeps the 9-column review
    shape with Route E blocking reasons; stats carries the
    per-rule counts, the assignment detail, the unresolved
    lists, and the v5 token coverage."""
    _counts, win_b, win_c, lemma_tokens, _all, s2corp = \
        _routes_bc(fetch)
    win_d4, _tot4 = _route_d_noarticle(fetch, s2corp)

    inserts, review6 = [], []
    assignments = []
    unresolved = {'homograph': [], 'disagree': [], 'neither': []}
    rule_counts = Counter()
    for (lem, _status4, _sb4, _sc4, _sd4, vb, vc, vd,
         _note4) in review4:
        d = win_d4.get(lem)
        dw = d[0] if d else None
        key = norm_headword(lem)
        et = e_t.get(key, set())
        ed = e_d.get(key, set())
        cand = et | ed
        got = None
        rule = None
        src = ''
        if et and ed and et == ed and len(et) == 1:
            got, rule, src = next(iter(et)), 1, 'TBESG+Dodson'
        elif bool(et) != bool(ed) and len(cand) == 1:
            got, rule = next(iter(cand)), 2
            src = 'TBESG' if et else 'Dodson'
        elif et and ed and len(et) == 1 and len(ed) == 1:
            # Both single, different (rule 1 already failed):
            # rule 4 -- D as tiebreak.
            if dw and dw in cand:
                got, rule, src = dw, 4, 'D-tiebreak'
        elif cand:
            # Rule 3: some lexicon gives multiple Strong's.
            if len(cand) > 1 and dw and dw in cand:
                got, rule, src = dw, 3, 'D-among-homographs'
        if got is not None:
            if not VALID_STRONGS.match(got):
                raise ValueError(
                    f'route_e produced invalid Strong\'s {got!r} '
                    f'for {lem}')
            inserts.append((lem, got, 'E', 'route_e', vb, vc, vd))
            assignments.append((lem, got, rule, src))
            rule_counts[rule] += 1
            continue
        # Stays in review; record the Route E blocking reason.
        c = win_c.get(lem)
        note = ''
        if c is not None and c[0] == '':
            note = "route_c majority strongs is '' (not a Strong's)"
        if not et and not ed:
            why = (f"route_e: neither TBESG nor Dodson lists "
                   f"headword '{key}'")
            unresolved['neither'].append(lem)
        elif et and ed and len(et) == 1 and len(ed) == 1:
            why = (f'route_e: TBESG {next(iter(et))} vs Dodson '
                   f'{next(iter(ed))} disagree; route_d winner '
                   f'{dw if dw else "none"} matches neither')
            unresolved['disagree'].append(
                (lem, next(iter(et)), next(iter(ed)), dw))
        else:
            why = (f'route_e: headword maps to multiple '
                   f"Strong's {sorted(cand)} (TBESG "
                   f'{sorted(et)}, Dodson {sorted(ed)}); '
                   f'route_d winner {dw if dw else "none"} not '
                   f'among them')
            unresolved['homograph'].append(
                (lem, sorted(cand), sorted(et), sorted(ed), dw))
        note = (note + '; ' if note else '') + why
        b = win_b.get(lem)
        sb = b[0] if b else ''
        sc = c[0] if c else ''
        review6.append((lem, 'unassigned', sb, sc,
                        dw if dw else '', vb, vc, vd, note))

    assigned5 = {r[0] for r in rows_v4 if r[1] is not None}
    assigned5 |= {r[0] for r in inserts}
    stats = {
        'assignments': assignments,
        'rule_counts': dict(rule_counts),
        'unresolved': unresolved,
        'review_rows': len(review6),
        'token_coverage_v5': sum(lemma_tokens[l]
                                 for l in assigned5),
        'assigned_lemmas': len(assigned5),
    }
    return inserts, review6, stats


# Pass-4 review-set size -- part of the GATE A pre-state.
EXPECTED_V4_REVIEW = 444


def main_pass6(db_path, review_path, tbesg_path, dodson_path):
    e_t, n_t = load_tbesg(tbesg_path)
    e_d, n_d = load_dodson_headwords(dodson_path)
    print(f'lexica loaded: TBESG {n_t} rows / {len(e_t)} '
          f'normalized headwords; Dodson {n_d} rows / '
          f'{len(e_d)} normalized headwords (checksums OK)')
    db = sqlite3.connect(db_path)
    fetch = lambda sql: db.execute(sql).fetchall()
    existing = [tuple(r) for r in fetch(
        'SELECT lemma, strongs, route, status, votes_b, votes_c, '
        'votes_d FROM gnts_lemma_strongs ORDER BY lemma')]
    counts, d_counts, rows_v2, review_v2 = compute_bridge_v2(fetch)
    ok = all(counts[k] == v for k, v in EXPECTED.items())
    ok_d = all(d_counts[k] == v for k, v in EXPECTED_D.items())
    print('pass-1 gate:', 'OK' if ok else 'MISMATCH')
    print('route D gate:', 'OK' if ok_d else 'MISMATCH')
    rows_v3, review_v3, _stats3 = v3_state(fetch, rows_v2,
                                           review_v2)
    rows_v4, review4, _stats4 = v4_state(fetch, rows_v3, review_v3)
    same = sorted(rows_v4) == sorted(existing)
    by_status = Counter(r[3] for r in existing)
    pre = {'rows': len(existing)}
    pre.update({s: by_status.get(s, 0) for s in
                ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
                 'route_d', 'disputed')})
    print('GATE A pre-state counts:', pre)
    print('GATE A expected:        ', EXPECTED_V4)
    print('GATE A rows == computed v4:', same)
    print(f'GATE A review rows == {EXPECTED_V4_REVIEW}:',
          len(review4) == EXPECTED_V4_REVIEW)
    if not (ok and ok_d and same and pre == EXPECTED_V4
            and len(review4) == EXPECTED_V4_REVIEW):
        print('GATE A FAILED -- nothing written')
        return 1
    inserts, review6, stats = compute_pass6(fetch, rows_v4,
                                            review4, e_t, e_d)
    print('GATE B pass-6 outcomes (Route E):')
    for rule in (1, 2, 3, 4):
        print(f"  rule {rule}: {stats['rule_counts'].get(rule, 0)}")
    print(f"  total gained (route_e): {len(inserts)}")
    for lem, st, rule, src in stats['assignments']:
        print(f'    {lem} -> {st} (rule {rule}, {src})')
    un = stats['unresolved']
    print(f"  still in review: {stats['review_rows']} "
          f"(neither lexicon {len(un['neither'])}, homograph "
          f"unresolved {len(un['homograph'])}, disagreement "
          f"unresolved {len(un['disagree'])})")
    cur = db.cursor()
    cur.executemany(
        'INSERT INTO gnts_lemma_strongs VALUES (?,?,?,?,?,?,?)',
        inserts)
    db.commit()
    print(f'deltas applied: {len(inserts)} inserts, 0 updates')
    with open(review_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['lemma', 'status', 'strongs_b', 'strongs_c',
                    'strongs_d', 'votes_b', 'votes_c', 'votes_d',
                    'note'])
        w.writerows(sorted(review6))
    post = Counter()
    for status, n in fetch('SELECT status, count(*) FROM '
                           'gnts_lemma_strongs GROUP BY status'):
        post[status] = n
    print('table-level counts (post):')
    for s in ('both_agree', 'route_b', 'route_c', 'adjudicated_d',
              'route_d', 'route_e', 'disputed'):
        print(f'  {s}: {post.get(s, 0)}')
    print(f"  rows total: {sum(post.values())}")
    print(f"  token coverage v5: {stats['token_coverage_v5']} "
          f"/ {counts['tokens_total']}")
    print(f"  review rows (still unassigned): {len(review6)}")
    print(f'review CSV: {review_path}')
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--pass6':
        db_path = sys.argv[2] if len(sys.argv) > 2 else 'bible_v2.db'
        review_path = (sys.argv[3] if len(sys.argv) > 3 else
                       os.path.join(
                           os.path.dirname(os.path.abspath(db_path)),
                           'gnts_strongs_review.csv'))
        tbesg_path = (sys.argv[4] if len(sys.argv) > 4 else
                      DEFAULT_TBESG)
        dodson_path = (sys.argv[5] if len(sys.argv) > 5 else
                       DEFAULT_DODSON)
        return main_pass6(db_path, review_path, tbesg_path,
                          dodson_path)
    if len(sys.argv) > 1 and sys.argv[1] == '--pass4':
        db_path = sys.argv[2] if len(sys.argv) > 2 else 'bible_v2.db'
        review_path = (sys.argv[3] if len(sys.argv) > 3 else
                       os.path.join(
                           os.path.dirname(os.path.abspath(db_path)),
                           'gnts_strongs_review.csv'))
        return main_pass4(db_path, review_path)
    if len(sys.argv) > 1 and sys.argv[1] == '--pass3':
        db_path = sys.argv[2] if len(sys.argv) > 2 else 'bible_v2.db'
        review_path = (sys.argv[3] if len(sys.argv) > 3 else
                       os.path.join(
                           os.path.dirname(os.path.abspath(db_path)),
                           'gnts_strongs_review.csv'))
        return main_pass3(db_path, review_path)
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
