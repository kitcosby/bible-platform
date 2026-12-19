# Wikisource English ingest — 2 and 3 Meqabyan (books 94–95), 2026-12-19

**Status: APPLIED and verified by independent read-back.**

## Authority and label

- Kit's ruling of 2026-12-14, **Option 2**: ingest books 94–95 only;
  **book 93 is HELD whole** and was not touched (it still has 0
  `kjv_words` rows).
- Permanent label for this text: **"Wikisource community draft
  translation (CC BY-SA 4.0), via Amharic"**. Source: English
  Wikisource, Translation: namespace, retrieved 2026-12-14 via the
  MediaWiki API; archived at `sources/meqabyan/wikisource/`
  (`translation-2-meqabyan.txt`, `translation-3-meqabyan.txt`).
- Kit's name ruling of 2026-12-19: a transliteration of the Ge'ez
  name is sufficient where no translation is available; the draft's
  name substitutions do NOT carry over (the 9 patches below).

## Method

Script: `~/workspace/meqabyan-gloss-work/ingest_meqabyan_english.py`,
following the `ingest_tier1_english.py` pattern. Inputs: the
machine-readable remap TSVs embedded in
`WIKISOURCE_PARSE_2MEQABYAN_DRAFT.md` (433 grid rows) and
`WIKISOURCE_PARSE_3MEQABYAN_DRAFT.md` (209 grid rows), and the draft
unit extractions `wikisource_2m_units.json` (421 units) /
`wikisource_3m_units.json` (208 units).

English tokens were inserted into `kjv_words` (`kjv_word_id`
sequential from the pre-run max 881,401; `verse_id` via the remap;
`kjv_pos` per verse; `kjv_word` tokenized with the tier-1
STRIP_CHARS convention; `strongs` NULL throughout). A source unit
lands on exactly one grid verse; folded/GAP verses received NO rows
— never duplicated, never guessed. The ch. 13 transposition in 2M is
assigned by content through the remap (draft [2] = grid 13:4, draft
[3] = grid 13:3); ch. 16 is keyed on the remap, never on the printed
numbers (the draft's skipped printed [9] is a numbering slip);
14:11–15 are sequence-assigned per the parse dossier.

## Counts (verified by read-back)

| Book | Grid verses | Assigned | GAP | `kjv_words` rows | kjv_word_id range |
|---|---|---|---|---|---|
| 94 (2 Meqabyan) | 433 | 421 | 12 | 13,150 | 881402–894551 |
| 95 (3 Meqabyan) | 209 | 208 | 1 | 7,215 | 894552–901766 |
| **Total** | **642** | **629** | **13** | **20,365** | — |

## GAP verses (no rows)

- **Book 94 (12):** 5:4, 7:9, 8:24, 8:25, 9:9, 10:27, 11:11, 13:1,
  13:11, 16:15, 16:16, 21:9. Of these, 7:9 and 21:9 have no draft
  text anywhere; the rest are the folded members of the fusions
  below.
- **Book 95 (1):** 2:14, folded into WS 2:13.

## Fusions (one unit carrying several grid verses; the unit lands on
the named grid verse, the folded verses are GAP)

Book 94: 5:3 (unit on grid 5:3; 5:4 folded), 8:23 — three verses
(unit on 8:23; 8:24, 8:25 folded), 9:8 (9:9 folded), 10:26 (10:27
folded), 11:10 (11:11 folded), 13:1 (unit WS 13:1 on grid 13:2;
13:1 folded), 13:9 (unit WS 13:9 on grid 13:10; 13:11 folded),
16:15 — three verses (unit WS 16:15 on grid 16:14; 16:15, 16:16
folded). Book 95: the single 2:14 fusion above. No splits in either
book.

## Name patches (9, each verified to apply exactly once at build)

Per Kit's name ruling; the draft's substitutions were replaced by
transliterations of the Ge'ez, each verse keeping its own Ge'ez
spelling:

| Book / WS unit | Draft | Ingested |
|---|---|---|
| 94, 4:1 | "Joshua" | **Hosea** (ሆሤዕ) |
| 94, 1:7 | "Gilead" | **Gilboa** (ጌላቡሄ) |
| 94, 8:13 | "the Devil" | **Seblanyos** (ሰብላንዮስ) |
| 94, 9:2 | "the Devil" | **Seblyanos** (ሰብልያኖስ) |
| 94, 8:8 | "Samaria" (2nd occurrence, 'presents from Samaria') | **Syria** (ሶርያ) |
| 94, 8:9 | "the flowing sea" | **Takaze** (ባሕረ ተከዜ) |
| 94, 8:9 | "the regions of the nomads" | **Kedar** (ደወለ ቄዳር) |
| 94, 21:5 | "a cordia or a cypress tree" | **cedars of Lebanon** (ዓርዘ ሊባኖስ) |
| 95, 1:1 | "the Devil" | **Seblyanos** (ሰብልያኖስ) |

## Translator-supplied wording — flagged, ingested as-is

- **95, WS 1:1 "Christ"** — translator-supplied identification of
  the epithet ኄር ወየዋህ ("the good and meek one"); there is no
  ክርስቶስ token anywhere in book 95. Kept, and flagged here so no
  future word-alignment treats "Christ" as a name match.
- **95, WS 2:23, 3:1, 3:2, 3:5** — the draft carries
  translator-supplied wording over fragmentary Ge'ez verses (grid
  2:24 = 2 tokens, 3:1 = 1 token, 3:2 = 2 tokens, 3:5 = 3 tokens):
  the "many thoughts like the praise of harps" bridge (2:23), the
  anticipated "only one thought" clause (3:1), the "five evil and
  five good thoughts" numbers (3:2), and the snake/Eve wording
  (3:5). Ingested as-is under the draft label; assignments are
  positional, graded LOW/MEDIUM in the parse dossier.
- Book 94 draft drift items noted in the parse dossier (the inserted
  "do not walk on the path of Satan" refrain at 10:1, 10:2, 10:4,
  10:7; number drift at 3:9) are carried as-is; none moves a seam.

## Execution and gates

- Trial run first (full transaction, rolled back): all gates green.
- Backup: `backups/bible_v2.db.bak-pre-wikisource-ingest-20261219125351`.
- Apply: COMMITTED 2026-12-19. `busy_timeout=300000`.
- Gates: books 77 → 77, verses 36,510 → 36,510; other-book
  `kjv_words` unchanged (881,401 rows); scoped
  `foreign_key_check(kjv_words)` 176,042 before and after;
  `quick_check` ok.

## Independent read-back verification

Separate process, read-only connection, expected token lists
re-derived from the dossiers + units + patches by an independent
implementation (`verify_wikisource_ingest.py`): **ALL CHECKS
PASSED** —

- Per-verse token lists match the expected lists exactly for all
  629 assigned verses; all 13 GAP verses confirmed empty.
- Row counts per book exact (13,150 / 7,215); `strongs` NULL on all
  20,365 new rows.
- All 9 patch outcomes asserted on the stored tokens (incl. "Syria"
  present with "Samaria" exactly once at 94 8:8, and "Christ" kept
  at 95 1:1).
- Spot reconstructions verified, incl. the ch. 13 transposition
  (94 13:4 carries draft [2]'s content, 94 13:3 carries draft [3]'s).
- Full-database `PRAGMA foreign_key_check` = **176,042** (baseline,
  zero delta — the new rows carry `strongs` NULL); `quick_check` ok.
