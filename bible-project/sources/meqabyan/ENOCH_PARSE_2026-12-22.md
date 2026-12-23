# Enoch parse (Q1, corpus slot 91) — Dillmann 1851 — 2026-12-22

**Status: PARSED AND STAGED. Not promoted.** All writes went to a
staging copy (`~/workspace/enoch-parse-work/bible_v2_enoch_staging.db`);
the live corpus was verified untouched after the build (77 books,
36,510 verses, no book 91). Admission is a separate step.

Authority: Kit's edition ruling 2026-12-22 ~15:58 PT ("Parse Dillmann
1851 for Enoch") and his plain-words approval 16:03 PT to process the
Beta maṣāḥǝft TEI files (the first parse attempt had been stopped at
step 0 by a runtime execution-risk check on the clone). Queue:
`bible-project/ETHIOPIC_PARSE_QUEUE_2026-12-22.md`.

## Sources (verified from the files themselves)

- **Ge'ez:** `sources/meqabyan/work/betamasaheft-works/1001-2000/LIT1340EnochE.xml`.
  The TEI header (editionStmt) states edition 1 "follows August
  Dillmann's 1851 critical edition, digitized in 1995 by Michal
  Jerabek, Prague, in the 'Library of Ethiopic Texts'", converted to
  Unicode by Ran HaCohen. The file is CC BY-SA 4.0; the header's
  licence block also carries Jerabek's 1995 note granting
  noncommercial use of the ed1 text. Edition 2 (EOTCed) is the EOTC
  printed-Bible text, used here as scaffold only.
- **English:** `sources/enoch/enoch_charles_1917_djvu.txt` — Charles
  1917 (SPCK), PD; provenance in `sources/enoch/PROVENANCE.md`
  (Internet Archive item `TheBookOfEnoch`; the scan is of a later
  impression of the 1917 publication, text unchanged).

## Measured counts

| | chapters | verses | tokens |
|---|---|---|---|
| Dillmann ed1 (parsed text) | 108 | — (no verse lines) | **17,785** |
| EOTC edition (scaffold) | 108 | **1,058** | 18,490 |
| Grid built (book 91) | 108 | **1,058** | 17,785 Dillmann tokens placed |
| Charles 1917 segments | 108 | 1,044 found | 36,843 ingested |

## Verse grid — scaffold method

Dillmann has chapter blocks only. Per chapter, the Dillmann token
stream was aligned to the EOTC token stream (sequence matching);
each Dillmann token inherits the verse of its aligned EOTC token,
with unaligned runs filled from the nearest aligned neighbour
(preceding preferred). Verse boundaries are therefore the EOTC
edition's, the token stream is Dillmann's — per the queue ruling,
divergences logged, never harmonized.

- Every one of the 1,058 grid verses received at least one Dillmann
  token (no empty verses).
- Exact-match alignment ratio per chapter: median ≈ 0.9; worst
  chapter 78 (0.639), then 74 (0.645), 35 (0.647), 88 (0.652),
  79 (0.662), 85 (0.667), 8 (0.672), 3 (0.682) — the low ratios are
  pervasive orthographic difference between the editions, not
  misalignment (both editions are the same work in the same order).
- Per-verse edition divergence is recorded in the CSV (below):
  988 of 1,058 verses differ from the EOTC at token level; 165 are
  flagged SUBSTANTIAL (Jaccard < 0.5 or token-count ratio outside
  0.67–1.5). Type specimen, 1:1 — Dillmann ዘከመ vs EOTC በከመ
  (plus the orthographic pair ኲሉ/ኵሉ): Jaccard 0.778.

## English — Charles 1917 alignment

Charles's versification is the grid's public numbering; segments are
assigned to grid verses by Charles's printed verse number
(`parse_charles.py`, paragraph-stream state machine + per-chapter
marker chaining). Results:

- **1,039 of 1,058 grid verses carry English** (36,843 tokens into
  `kjv_words`, strongs NULL — the Wikisource/Tier-1 pattern, so the
  FK baseline does not move).
- **19 grid verses have no English** (never guessed; all in the CSV):
  15 fold verses whose verse marker is missing in the OCR, their text
  folded into the preceding verse's segment (5:7, 10:8, 14:11,
  14:19, 14:20, 22:11, 59:2, 67:11, 82:11, 89:3, 90:14, 90:15,
  90:19, 94:5, 108:3), and 4 chapter-tail verses (9:11, 74:17,
  83:11, 94:11) whose markers are likewise absent.
- **5 Charles verses have no grid counterpart** (Charles counts more
  verses than the scaffold in those chapters) — not ingested, logged:
  20:8, 21:10, 28:3, 98:16, 100:13.
- **Recoveries worth naming:** ch 60 (the dislocated Noah fragment,
  printed in the order 1, 4→2, 3, 4, 5, 6, 25, 7–24) segmented by
  printed number after a single-duplicate marker repair — the marker
  before "And the Head of Days sat…" is printed/OCR'd "4." and was
  read as 2. (position between markers 1 and 3; the text is 60:2's);
  ch 91:12–17, which Charles prints after ch 93 (section
  "XCIII, XCI. 12-17. The Apocalypse of Weeks"), was split out of
  ch 93's stream and restored to ch 91, which is complete at 19/19;
  chs 51 and 106 segmented by printed-number permutation.
- **Known OCR defects, logged in the CSV:** 32:1's English opening
  is garbled by a two-column interleave in the djvu text; 91:14 is
  printed with lettered sub-parts in scrambled OCR order (assembled
  in stream order); scattered letter-level OCR noise remains in the
  English tokens (e.g. "Enochf"), inherent to the djvu source.

## Gloss coverage (starting point — no gloss layer built this pass)

Measured against `meqabyan_gloss` by exact-form match:

| | forms | tokens |
|---|---|---|
| distinct Enoch forms | 6,352 | 17,785 |
| already glossed | 1,464 (23.1%) | **8,793 (49.4%)** |
| in layer, unresolved | 21 | 44 |
| not in layer | 4,867 | 8,948 (50.3%) |

Consistent with the queue doc's ~49–54% token estimate. The gloss
pass itself is queue step 5, a separate job.

## Gates (staging copy, all asserted in the build)

- foreign_key_check: **176,042 → 176,042** (no new violations)
- quick_check: **ok**
- books 77 → 78; verses 36,510 → 37,568 (+1,058); verse_ids
  36,511–37,568; `meqabyan_words` 22,294 → 40,079 (+17,785);
  `kjv_words` 901,766 → 938,609 (+36,843)
- Independent read-back: per-chapter grid counts equal the EOTC
  counts for all 108 chapters; token-position contiguity violations
  0 in both word tables; zero-token verses 0.
- Live DB verified untouched (77 books / 36,510 verses / no book 91).

## Spot read (staging read-back; Ge'ez = Dillmann tokens)

- **1:1** GZ: ቃለ በረከት ዘሄኖክ **ዘከመ** ባረከ ኅሩያነ ወጻድቃነ እለ ሀለዉ ይኩኑ
  በዕለተ ምንዳቤ ለአሰስሎ ኲሉ እኩያን ወረሲዓን — EN: "The words of the
  blessing of Enoch wherewith he blessed the elect and righteous…"
  (divergence vs EOTC at this verse: ዘከመ/በከመ, ኲሉ/ኵሉ — CSV row 1:1)
- **10:1** GZ: ወአሜሃ ልዑል ዐቢይ ወቅዱስ ተናገረ ወፈነዎ ለአርስየላልዩር ኀበ ወልደ
  ላሜክ — EN: "Then said the Most High the Holy and Great One spake
  and sent Uriel to the son of Lamech…"
- **38:1** GZ: ምሳሌ ቀዳሚ ሶበ ያስተርኢ ማኅበረ ጻድቃን ወይትኴነኑ ኃጥኣን በኀጢአቶሙ
  ወእምገጸ የብስ ይትሀወኩ — EN: "When the congregation of the righteous
  shall appear And sinners shall be judged for their sins…"
- **60:7** GZ: ወይትከፈሉ በይእቲ ዕለት ፪አናብርት አንበሪ አንስቲያዊት ዘስማ ሌዋታን ከመ
  ትኅድር በልጐተ ባሕር መልዕልተ አንቅዕተ ማያት — EN: "And on that day were two
  monsters parted a female monster named Leviathan to dwell in the
  abysses of the ocean…"
- **108:15** GZ: ወይጸርሑ ወይሬእይዎሙ ኃጥኣን እንዘ ይበርሁ ወየሐውሩ እሙንቱሂ በኀበ
  ተጽሕፈ ሎሙ መዋዕል ወአዝማን — EN: "And the sinners shall cry aloud and
  see them resplendent and they indeed shall go where days and
  seasons are prescribed for them."

## Files

- Staging DB: `~/workspace/enoch-parse-work/bible_v2_enoch_staging.db`
- Divergence log: `~/workspace/enoch-parse-work/enoch_divergences.csv`
  (1,015 rows: 988 `geez_edition`, 27 `english_alignment`)
- Build/parser: `~/workspace/enoch-parse-work/build_enoch.py`,
  `parse_charles.py`, `charles_verses.json`, `charles_report.json`,
  `build_summary.json`
