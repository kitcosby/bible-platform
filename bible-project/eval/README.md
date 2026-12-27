# YLT↔Hebrew alignment gold set (`ylt_gold.tsv`)

Hand-aligned evaluation set for U-1 (2026-09-24), expanded for YLT
alignment repair round 2 (2026-11-05), again for U-14 round 7
(2026-12-24), again for U-14 round 8 (2026-12-25), and again for
U-14 round 9 (2026-12-26), and again for U-14 round 10
(2026-12-27), and again for U-14 round 11
(2026-12-27). 110 verses,
1,319 Hebrew words, 2,841
expected `(word_id, ylt_word_pos)` pairs, validated against
`bible_v2.db` with 0 integrity errors (every row's verse, word_pos,
pointed form and Strong's match the DB; the 4 round-1 rows whose
Strong's was filled by the U-10 repair after the gold was written —
wids 116, 129, 206908, 206989 — had their `strongs` cells updated to
the current DB values; no `ylt_pos` changed):

- Genesis 1:1–12 — narrative
- Psalms 23:1–6 — poetry
- Isaiah 53:1–12 — prophecy
- Round-2 expansion (2026-11-05, 12 verses / 103 words / 221 pairs,
  8 further books): Exodus 20:2, 20:3, 3:14; Deuteronomy 6:4–5;
  Proverbs 3:5–6; Ecclesiastes 1:2; Song of Solomon 8:6; Amos 5:24;
  Habakkuk 2:4; Micah 6:8
- Round-7 expansion (2026-12-24, 11 verses / 94 words / 210 pairs,
  9 further books, chosen for non-content-class richness):
  Numbers 6:24–26; Leviticus 19:18; Jonah 1:9; Obadiah 1:21;
  Joel 2:13; Zephaniah 3:17; Nahum 1:7; Hosea 6:6; Jeremiah 29:13.
  Validated 0 errors (verse/word_pos/pointed/Strong's integrity,
  every verse complete); bracketed insertions ([am], [is]) unmapped
  per the policy below.

- Round-8 expansion (2026-12-25, 9 verses / 111 words / 241 pairs,
  8 further books, chosen for non-content-class richness):
  Joshua 1:9; Ruth 1:16; Job 19:25; Lamentations 3:22–23;
  Ezekiel 36:26; Haggai 2:8; Zechariah 4:6; Malachi 3:10.
  Validated 0 errors (verse/word_pos/pointed/Strong's integrity,
  every verse complete; no YLT token assigned to two Hebrew
  words in the new verses).
- Round-9 expansion (2026-12-26, 8 verses / 123 words / 253 pairs,
  8 further books, chosen for non-content-class richness):
  Judges 6:12; 1 Samuel 3:10; 1 Kings 8:27; Esther 6:1;
  Daniel 1:17; 2 Kings 5:11; 2 Samuel 7:8; Nehemiah 8:10.
  Validated 0 errors (verse/word_pos/pointed/Strong's integrity,
  every verse complete; no YLT token assigned to two Hebrew
  words in the new verses; the only unassigned YLT tokens are
  the bracketed insertions [is] and [kind of], unmapped per the
  policy below).
- Round-10 expansion (2026-12-27, 8 verses / 163 words / 334 pairs,
  2 further books, chosen for non-content-class richness):
  1 Chronicles 17:1, 11:2; Ezra 4:2, 4:3, 9:7, 9:4, 9:13, 9:15.
  Validated 0 errors (verse/word_pos/pointed/Strong's integrity,
  every verse complete; no YLT token assigned to two Hebrew
  words in the new verses; the only unassigned YLT tokens are
  the bracketed insertions [is], [are], [at], [art] and [it is],
  unmapped per the policy below).

- Round-11 expansion (2026-12-27, 32 verses / 390 words / 812 pairs
  across 17 books, chosen for phrase-transfer density — verses
  containing round-10-remainder words inside repeated Hebrew
  sequences, per the round-11 design's gold fix):
  Genesis 4:6, 4:9; Exodus 3:3, 7:1, 11:1, 12:43; Leviticus 3:2,
  4:1, 14:1; Numbers 3:5; Joshua 5:9, 6:2; Judges 1:4, 3:11;
  Ruth 3:1, 3:18; 1 Samuel 1:26, 3:11; 2 Samuel 1:13;
  1 Kings 3:22, 8:31; 2 Kings 3:7; 2 Chronicles 1:12;
  Esther 1:13, 6:3; Job 2:2, 3:2; Ecclesiastes 3:22;
  Jeremiah 1:9, 3:11; Ezekiel 8:5, 8:8.
  Validated 0 errors (verse/word_pos/pointed/Strong's integrity,
  every verse complete; no YLT token assigned to two Hebrew
  words in the new verses; no bracketed insertions occur in the
  new verses, so every YLT token is assigned). Twelve further
  probed verses were dropped before alignment because the stored
  Hebrew and YLT texts stand in different versifications
  (Deuteronomy 13:6; Exodus 8:18; Leviticus 6:3; Numbers 17:4;
  2 Kings 12:20; 2 Chronicles 2:1; 1 Chronicles 6:3; Nehemiah
  4:16, 4:17; Ecclesiastes 5:16; Psalms 30:5) or the word list
  carries duplicated unpointed records (2 Samuel 5:2).

Columns: `book, chapter, verse, word_id, word_pos, hebrew, strongs, ylt_pos, note`.
`ylt_pos` is a comma-separated list of 1-based YLT token positions, or empty
when the Hebrew word has no YLT token (4 such words in the set).

## Alignment policy (applied by hand, 2026-09-24)

1. A Hebrew word maps to the YLT token(s) that translate it.
2. English function words rendering Hebrew prefixes attach to that Hebrew
   word (e.g. the "in" of בראשׁית → בראשׁית).
3. H853 (את accusative marker) maps to nothing when untranslated.
4. Bracketed YLT editorial insertions (e.g. "[is]") are unmapped.
5. Construct-state "of" attaches to the genitive (following) word.
6. Unbracketed copulas ("is/are") attach to the predicate Hebrew word.
7. Restructured clauses map by sense, not by surface order.
8. Words YLT drops get an empty expected map, so any predicted token
   counts as a precision error.

## Scoring

`python3 build_ylt_align.py --eval` scores predicted
`(word_id, ylt_word_pos)` pairs against this set: precision = TP/predicted,
recall = TP/770. Predictions on the 4 empty-map words are false positives.
The H3068 (divine-name) words in the set are additionally checked for
drift: any predicted YLT token outside the gold map is a drift error.

Status note: this gold set measures the COMPUTED alignment only. The
alignment remains best-effort and NOT authoritative (NOTATION_LEDGER U-1).

## Measured results (2026-09-24, `build_ylt_align.py --eval`)

| method | precision | recall | predicted pairs | true positives |
|---|---|---|---|---|
| baseline | 0.6911 | 0.4766 | 531 | 367 |
| **anchored** (winner) | **0.7941** | 0.4506 | 437 | 347 |
| propagated | 0.7941 | 0.4506 | 437 | 347 |

The propagated variant produced zero propagated predictions on this set
(and zero propagated rows on the full 23,006-verse corpus), so the shipped
table is the anchored bridge. H3068 divine-name check: 0 drift pairs under
the anchored bridge (baseline: 1 wrong YLT token attached to an H3068 word);
H3068 misses remain — recall gaps, not mis-maps.

## Measured results (2026-11-05, expanded gold, SHIPPED `ylt_renderings`)

The shipped table (anchored bridge + round-1 grammar repair) scored on
this expanded set: precision 0.7873 (tp 507 / pred 644), recall 0.5116
(507 / 991), H3068 drift 0 (12 H3068 words in the set). On the round-1
30-verse subset it reproduces the recorded operating point exactly:
precision 0.7984 / recall 0.5039. The recomputed bridge methods
(`build_ylt_align.py --eval` on the expanded set) score lower, as
expected — they do not include the grammar repair: baseline 0.6689 /
0.4955, anchored 0.7810 / 0.4642, propagated 0.7810 / 0.4642. Round-2
span-boundary prototype results are recorded in `NOTATION_LEDGER.md`
§10 (YLT-REPAIR-R2).
