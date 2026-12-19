#!/usr/bin/env python3
"""U-12 YLT alignment recall pass, round 2 ('gloss-bridge-r2').

Extends build_ylt_recall_pass.py (U-11) verbatim where possible. U-11
bridged Hebrew words with zero ylt_renderings rows using only the word's
own Strong's/BDB gloss headwords and its own KJV rendering stems; 63,800
words remained uncovered. Round 2 widens the evidence to IN-CORPUS
evidence only:

  * the word's root-family YLT renderings in lexicon_ylt_rendering
    (exact (root_id, root_form_seq, vowel_seq) group, same
    (root_id, root_form_seq), and same root_id), and
  * the gloss headwords and KJV rendering stems of root-family sibling
    words (words sharing the word's root_id), and
  * the U-11 evidence (own gloss headwords + own KJV stems), retained.

Additional round-2 restriction from the plan: the Hebrew word must be a
content word by its OSHB morph_patterns class (pattern char 1 -- the
part-of-speech letter, char 0 being the language H/A -- in
{A, D, N, V}: adjective, adverb, noun, verb).

Rules (non-negotiable, as U-11):
  * INSERT-ONLY; existing rows never modified/deleted.
  * One-to-one only: each uncovered word gains at most one row; each YLT
    token position is claimed at most once, and never a position already
    held by an existing ylt_renderings row.
  * Position-window constrained: |relative verse position of the Hebrew
    word - relative position of the YLT token| <= 0.20.
  * H3068 guard retained, in the round-2 form stated in the plan: NO
    claims at all for words whose Strong's includes H3068.
  * Words with no widened evidence are skipped -- never guessed.
  * New rows are labeled 'gloss-bridge-r2'.

Gate (--gate): simulates anchored -> U-11 pass -> round-2 pass on the
gold-set verses and requires combined anchored precision >= 0.7994
(the U-11 combined operating point; absolute floor 0.7923) and H3068
drift == 0. No DB writes in gate mode.

Usage:
  build_ylt_recall_pass2.py --db PATH --gate [--gold PATH]
  build_ylt_recall_pass2.py --db PATH [--limit N] [--dry-run]
Status: COMPUTED best-effort, NOT authoritative (NOTATION_LEDGER U-12).
"""
import argparse, os, re, sqlite3, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B
import build_ylt_recall_pass as R1

CAP = 0.20
LABEL = 'gloss-bridge-r2'
CONTENT_POS = {'A', 'D', 'N', 'V'}
WORD_RE = re.compile(r"[a-z][a-z']+")
# English closed-class tokens that may never be claimed in round 2:
# auxiliaries, pronouns, prepositions, conjunctions, determiners and
# the existential dummy 'there/here'. (Round-2 precision discipline:
# the widened evidence channels attest these for many roots through
# sibling spans, so they are not discriminating evidence.)
FUNCTION = {
    'a', 'an', 'the', 'and', 'or', 'but', 'for', 'nor', 'yet',
    'of', 'to', 'in', 'on', 'at', 'by', 'with', 'from', 'unto', 'upon',
    'over', 'under', 'between', 'among', 'through', 'against', 'before',
    'after', 'behind', 'beside', 'besides', 'within', 'without', 'into',
    'out', 'up', 'down', 'off', 'about', 'as', 'than', 'that', 'which',
    'who', 'whom', 'whose', 'what', 'when', 'where', 'why', 'how',
    'i', 'thou', 'thee', 'thy', 'thine', 'ye', 'you', 'he', 'she', 'it',
    'we', 'they', 'him', 'her', 'us', 'them', 'his', 'hers', 'its',
    'our', 'their', 'my', 'mine', 'this', 'these', 'those',
    'is', 'are', 'was', 'were', 'be', 'been', 'being', 'am', 'art',
    'hath', 'has', 'had', 'have', 'having', 'do', 'doth', 'does', 'did',
    'shall', 'will', 'would', 'can', 'could', 'may', 'might', 'must',
    'let', 'there', 'here', 'not', 'no', 'if', 'then', 'also', 'even',
    'only', 'very', 'peradventure',
}


def load_context2(con):
    """Widened per-word evidence stems, plus content-word eligibility.

    Returns (ev2, content) where ev2 maps word_id -> set of stems from
    all widened in-corpus evidence, and content is the set of word_ids
    whose OSHB morph pattern is a content-word class.
    """
    cur = con.cursor()
    gstems, kstems = R1.load_context(con)

    # word metadata from main.words (load_data installs a TEMP VIEW named
    # words in some call paths, so read main.words explicitly).
    meta = {}          # wid -> (root_id, root_form_seq, root_vowel_seq, strongs set)
    content = set()
    for wid, rid, fseq, vseq, strongs, pat in cur.execute(
            'SELECT w.word_id, w.root_id, w.root_form_seq, '
            'w.root_vowel_seq, w.strongs, m.pattern FROM main.words w '
            'LEFT JOIN morph_patterns m '
            'ON m.pattern_id = w.morph_pattern_id'):
        meta[wid] = (rid, fseq, vseq, set(B.multi_strongs(strongs)))
        # OSHB morph codes: char 0 = language (H/A), char 1 = part of
        # speech (A adjective, D adverb, N noun, V verb, ...).
        if pat and len(pat) > 1 and pat[1] in CONTENT_POS:
            content.add(wid)

    # lexicon YLT rendering stems by group / form / root
    lex_group, lex_form, lex_root = defaultdict(set), defaultdict(set), \
        defaultdict(set)
    for rid, fseq, vseq, rendering in cur.execute(
            'SELECT root_id, root_form_seq, vowel_seq, rendering '
            'FROM lexicon_ylt_rendering'):
        stems = {B.stem(t) for t in WORD_RE.findall(rendering.lower())}
        lex_group[(rid, fseq, vseq)] |= stems
        lex_form[(rid, fseq)] |= stems
        lex_root[rid] |= stems

    # root-family sibling evidence: gloss stems of sibling Strong's,
    # KJV stems of sibling words
    sib_gloss, sib_kjv = defaultdict(set), defaultdict(set)
    for wid, (rid, _f, _v, ss) in meta.items():
        for s in ss:
            sib_gloss[rid] |= gstems.get(s, set())
        sib_kjv[rid] |= kstems.get(wid, set())

    ev2 = {}
    for wid, (rid, fseq, vseq, ss) in meta.items():
        fam_lex = (lex_group.get((rid, fseq, vseq), set())
                   | lex_form.get((rid, fseq), set())
                   | lex_root.get(rid, set()))
        fam_gloss = sib_gloss.get(rid, set()) | set().union(
            *(gstems.get(s, set()) for s in ss)) if ss else \
            sib_gloss.get(rid, set())
        fam_kjv = sib_kjv.get(rid, set()) | kstems.get(wid, set())
        # Round-2 precision discipline: a stem must be attested by at
        # least TWO independent in-corpus evidence families (root-family
        # YLT lexicon, gloss headwords, KJV renderings).
        ev = {st for st in fam_lex | fam_gloss | fam_kjv
              if (st in fam_lex) + (st in fam_gloss) + (st in fam_kjv)
              >= 2}
        ev -= R1.STOP
        if ev:
            ev2[wid] = ev
    return ev2, content, meta


def match_verse2(hw, yt_tokens, held_pos, covered_wids, ev2, content):
    """One-to-one round-2 matching for one verse (U-11 shape)."""
    n_heb, n_ylt = len(hw), len(yt_tokens)
    if not n_heb or not n_ylt:
        return []
    cands = []
    for w in hw:
        wid = w['word_id']
        if wid in covered_wids or wid not in content:
            continue
        if 'H3068' in w['strongs']:
            continue  # round-2 H3068 guard: no claims at all
        ev = ev2.get(wid)
        if not ev:
            continue
        rel_h = (w['word_pos'] - 1) / max(1, n_heb)
        for pos in range(1, n_ylt + 1):
            if pos in held_pos:
                continue
            tok = yt_tokens[pos - 1]
            if B.norm_word(tok) in FUNCTION:
                continue
            if B.stem(tok) not in ev:
                continue
            d = abs(rel_h - (pos - 1) / max(1, n_ylt))
            if d <= CAP:
                cands.append((d, wid, pos))
    cands.sort()
    used_w, used_p, rows = set(), set(), []
    tok_of = {i + 1: t for i, t in enumerate(yt_tokens)}
    for _d, wid, pos in cands:
        if wid in used_w or pos in used_p:
            continue
        used_w.add(wid); used_p.add(pos)
        rows.append((wid, tok_of[pos], pos, LABEL))
    return rows


def derive_new_rows(con, limit_words=None):
    """Independent-derivation entry point (also used by verify_u12.py)."""
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    ev2, content, _meta = load_context2(con)
    ylt, kjv, heb = B.load_data(cur)
    held = defaultdict(set)
    covered = set()
    key_of_wid = {}
    for r in cur.execute(
            'SELECT w.word_id, v.book_id, v.chapter, v.verse '
            'FROM main.words w JOIN verses v ON v.verse_id = w.verse_id'):
        key_of_wid[r[0]] = (r[1], r[2], r[3])
    for wid, pos in cur.execute(
            'SELECT word_id, ylt_word_pos FROM ylt_renderings'):
        covered.add(wid)
        held[key_of_wid[wid]].add(pos)
    rows = []
    stats = {'verses': 0, 'words_repaired': 0}
    targets_seen = 0
    for key in sorted(set(ylt) & set(heb)):
        hw = heb[key]
        if not any(w['word_id'] not in covered for w in hw):
            continue
        stats['verses'] += 1
        vr = match_verse2(hw, B.tokenize(ylt[key]), held[key], covered,
                          ev2, content)
        if limit_words is not None:
            keep = []
            for r in vr:
                if targets_seen >= limit_words:
                    break
                keep.append(r); targets_seen += 1
            vr = keep
        rows.extend(vr)
        stats['words_repaired'] += len({r[0] for r in vr})
        if limit_words is not None and targets_seen >= limit_words:
            break
    return rows, stats


# ------------------------------------------------------------------ gate --
def run_gate(db_path, gold_path):
    con = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    gstems, kstems = R1.load_context(con)
    ev2, content, _meta = load_context2(con)
    ylt, kjv, heb = B.load_data(cur)
    gold, verses, h3068 = B.load_gold(gold_path)
    G = {(w, p) for w, ps in gold.items() for p in ps}
    base_pred, r1_pred, r2_pred = set(), set(), set()
    for v in verses:
        anchored = B.align_verse(v, ylt[v], kjv[v], heb[v], 'anchored')
        held = {yp for _w, _y, yp, _l in anchored}
        covered = {wid for wid, _y, _p, _l in anchored}
        for wid, _y, yp, _l in anchored:
            base_pred.add((wid, yp))
        r1 = R1.match_verse(heb[v], B.tokenize(ylt[v]), held, covered,
                            gstems, kstems, None)
        for wid, _y, yp, _l in r1:
            r1_pred.add((wid, yp))
        held2 = held | {yp for _w, _y, yp, _l in r1}
        covered2 = covered | {wid for wid, _y, _p, _l in r1}
        for wid, _y, yp, _l in match_verse2(
                heb[v], B.tokenize(ylt[v]), held2, covered2, ev2, content):
            r2_pred.add((wid, yp))
    con.close()
    def prec(pred):
        return len(pred & G) / len(pred) if pred else 0.0
    combined = base_pred | r1_pred | r2_pred
    drift = sum(1 for (wid, p) in (r1_pred | r2_pred)
                if wid in h3068 and p not in gold.get(wid, set()))
    print(f'gate: anchored pred={len(base_pred)} tp={len(base_pred & G)} '
          f'precision={prec(base_pred):.4f}')
    print(f'gate: r1 gloss-bridge new pred={len(r1_pred)} '
          f'tp={len(r1_pred & G)} precision={prec(r1_pred):.4f}')
    print(f'gate: r2 gloss-bridge-r2 new pred={len(r2_pred)} '
          f'tp={len(r2_pred & G)} precision={prec(r2_pred):.4f}')
    print(f'gate: combined pred={len(combined)} tp={len(combined & G)} '
          f'precision={prec(combined):.4f} (require >= 0.7994; '
          f'absolute floor 0.7923)')
    print(f'gate: H3068 drift (new wrong pairs on H3068 words) = {drift} '
          f'(require 0)')
    ok = prec(combined) >= 0.7994 and drift == 0
    print('gate:', 'PASS' if ok else 'FAIL -- abort, no DB change')
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True)
    ap.add_argument('--gold', default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'eval', 'ylt_gold.tsv'))
    ap.add_argument('--gate', action='store_true')
    ap.add_argument('--limit', type=int, default=None,
                    help='restrict to first N repaired words (slice test)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.gate:
        sys.exit(0 if run_gate(a.db, a.gold) else 3)
    con = sqlite3.connect(a.db)
    rows, stats = derive_new_rows(con, limit_words=a.limit)
    print(f"verses with uncovered words processed: {stats['verses']}")
    print(f"new gloss-bridge-r2 rows: {len(rows)}; "
          f"words repaired: {len({r[0] for r in rows})}")
    if a.dry_run:
        print('dry-run: wrote nothing; sample:')
        for r in rows[:20]:
            print(' ', r)
    else:
        con.cursor().executemany(
            'INSERT INTO ylt_renderings (word_id, ylt_word, ylt_word_pos,'
            ' label) VALUES (?,?,?,?)', rows)
        con.commit()
        print(f'inserted {len(rows)} rows')
    con.close()


if __name__ == '__main__':
    main()
