# Jubilees parse (queue Q2, corpus slot 92) — 2026-12-22

Status: **STAGED, not admitted.** Everything below was built in a staging
copy of the corpus DB. The live corpus, live DB, and production are
untouched. Admission is the main chat's call after this gate report.

Kit's edition ruling (2026-12-22 ~15:58 PT): "Parse … the Ran transcription
for Jubilees." Authorization to process the Beta maṣāḥǝft TEI files given
in chat 2026-12-22 16:03 PT.

## Sources (verified from the files themselves)

- **Ge'ez:** Beta maṣāḥǝft works clone,
  `bible-project/sources/meqabyan/work/betamasaheft-works/1001-2000/LIT1697Jubilees.xml`
  (716,497 bytes; CC BY-SA 4.0). TEI title: መጽሐፈ፡ ኩፋሌ፡ (Maṣḥafa kufāle).
  Edition statement: "OCTATEUCHUS © Digitalizavit Ran HaCohen"; a note in
  the Ran div records it as the "transcription of Vanderkam's edition by
  Ran HaCohen". The file holds two editions: `xml:id="Ran"` (parsed) and
  `xml:id="EOTCed"` (witness only, not parsed).
- **English:** Charles 1917 SPCK reprint of the 1902 translation
  (`sources/jubilees/jubilees_charles_1917_spck_djvu.txt`), the clean
  reading text of the same translation. The 1902 edition's OCR was checked
  and rejected for segmentation (two-column commentary interleaved by the
  OCR); the 1917 is single-column.

## The Ran grid (measured)

- 50 chapters; **1,139 `<l>` verse lines**; **167 inline verse-start
  markers** (bare Arabic-numeral tokens inside a line, each starting the
  next sequential verse); **1,306 grid verses** — reconciliation is exact:
  1,139 + 167 = 1,306. Every `<l>` line and every inline marker is
  accounted for in `ran_extract_log.json`.
- Tokenized per the Meqabyan rules (`toks_of`, books 93–95 precedent):
  **19,751 Ge'ez tokens**, **6,698 distinct forms**.
- Per-chapter verse counts: 29, 33, 35, 33, 32, 38, 39, 30, 15, 36, 24,
  31, 29, 24, 34, 31, 18, 19, 31, 13, 26, 30, 32, 33, 23, 34, 27, 30, 20,
  26, 32, 34, 23, 21, 27, 24, 25, 24, 18, 13, 28, 25, 24, 34, 16, 16, 12,
  19, 23, 13 (chs 1–50; ch 26 has 34 verses present of 35 numbers — v.33
  absent, see divergences).
- **Extraction repair (disclosed):** an earlier extraction pass keyed the
  first line of chs 26–30 by its `n` attribute, which in those chapters is
  the *chapter* number — verse 1 of each of those chapters was displaced
  onto the chapter-number key (in chs 26 and 28 overwriting/merging with
  the genuine verse of that number). The extraction was redone with a
  strict sequential state machine (`extract_ran.py`); the verse-level
  diff against the earlier output is exactly the 11 expected repairs
  (5 verse-1 restorations, 2 genuine verses restored in chs 26/28,
  ch 14's stray marker dropped, 2 phantom end-keys removed) and nothing
  else — chs 1–25 and 31–50 are byte-identical between the two passes.
- The **prologue** (incipit) stands outside the chapter divs with no verse
  lines: 34 tokens, **ungridded**, held for the admission decision (full
  text in the divergence CSV).

## English alignment (measured)

- Charles parse: **50/50 chapters validated** (every verse anchor 2..N
  found in sequence, or the chapter would have been held whole — none
  were). **1,306 English verses** parsed; **1,305 aligned** to grid
  verses; **52,714 English tokens** inserted.
- Parse hygiene, all counted in `charles_parse_log.json`: 643 trailing
  footnote paragraphs removed; 53 section-heading paragraphs dropped;
  13 adjudicated heading/footnote tail strips; 2 footnote-splice repairs
  (41:3, 48:6 — note text spliced mid-verse by the OCR page layout,
  removed and the sentence rejoined, verified against the raw OCR);
  14 hand-adjudicated anchor patches (OCR-garbled verse numbers, each
  verified by content); 16 confusable-fuzzy and 3 bare anchors.
- The last Ge'ez verse (50:13) carries the book's colophon inside its
  final line (ተፈጸመ ፡ በዝየ ፡ ነገር ፡ ዘኩፋሌ ፡ መዋዕል — "here ends the book of
  the division of the days"), as printed in Ran.

## Divergences (full list: `jubilees_divergences.csv`, 27 rows)

1. **Charles 26:33 has no grid verse.** Ran lacks v.33 entirely (no line,
  no marker) — a lacuna in this witness. Charles's v.33 text is preserved
  in the CSV; it was **not** inserted (no verse_id exists for it).
2. **Ran 27:27 has no English.** Ran prints Jacob's prayer as v.27;
  Charles's ch. 27 ends at v.26. The grid verse carries Ge'ez only.
3. **Ran 26:34 is partial** (tail only: "By thy sword shalt thou
live…"); Charles 34 is whole and is aligned whole.
4. Chs 26–30 first lines labelled with the chapter number (see repair
  note above). Ch 14 line n=3 opens with a stray duplicate marker "2",
  dropped. Charles's transposition siglum "9(b)" stands inside 22:22's
  English, retained as a token.
5. **Versification, editions:** Ran 1,139 verse lines vs EOTCed **1,294
  verse lines in 51 chapter divs** (measured). The EOTC edition was not
  parsed and nothing was harmonized.

## Starting gloss coverage (measured, gloss layer NOT built)

Exact-form match of book 92's forms against `meqabyan_gloss`:

| | forms | tokens |
|---|---|---|
| Jubilees total | 6,698 | 19,751 |
| already glossed | 1,555 (23.2%) | 10,717 (54.3%) |
| in gloss table, unresolved | 22 | — |
| absent from gloss table | 5,121 | — |
| **uncovered** | **5,143** | **9,034** |

## Gates on the staging copy — all green

- `PRAGMA foreign_key_check`: **176,042 rows — identical to the live
  baseline** (the pre-existing kjv_words.strongs violations); book 92
  added **zero** new violations (all new strongs values are NULL, all
  verse references resolve).
- `PRAGMA quick_check`: **ok**.
- Book-92 verse count: **1,306**, reconciled against the Ran grid as
  above (1,139 lines + 167 inline markers, every one accounted for).
- 5-verse spot read (Ge'ez + English side by side, from the staging DB):
  1:1, 1:10, 14:3, 26:34, 50:13 — all read correctly, including 26:34's
  tail-only Ge'ez against the whole English verse.

## Staging artifacts

- Staging DB: `~/workspace/jubilees-parse-work/bible_v2_staging.db`
  (copy of live `bible_v2.db`; book 92 occupies verse_ids 36511–37816,
  kjv_word_ids 901767–954480; books row `(92, 'Jubilees', 'ኩፋሌ')` —
  the short Ge'ez title is taken from the TEI title መጽሐፈ፡ ኩፋሌ፡ and is
  this worker's choice, flagged for the admission decision).
- Workdir `~/workspace/jubilees-parse-work/`: `extract_ran.py`,
  `ran_verses_v2.json`, `ran_extract_log.json`, `parse_charles.py`,
  `charles_verses.json`, `charles_parse_log.json`, `build_staging.py`,
  `build_result.json`, `jubilees_divergences.csv`.
