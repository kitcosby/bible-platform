# Ethiopic parse queue — 2026-12-22

Kit's order (2026-12-22): "make a queue to parse the remaining books for
the Ethiopic."

State of the Ethiopic lane, verified live 2026-12-22: the corpus holds
77 books. Of the Tier 3 Ethiopic set (acquisition/tier3-ethiopic.md),
Meqabyan I–III are IN as books 93–95 (Ge'ez verse grid, 22,294 words,
gloss layer at 97.8% of tokens, interlinear reader live). The remaining
books are the two whose slots the plan has always held open:

| # | Book | Slot | English source | Ge'ez source |
|---|---|---|---|---|
| Q1 | 1 Enoch | 91 | IN HAND — Charles 1917 (SPCK), PD, `sources/enoch/` + PROVENANCE.md | IN HAND — Beta maṣāḥǝft TEI `LIT1340EnochE.xml`, two editions (see step 1) |
| Q2 | Jubilees | 92 | IN HAND — Charles 1902 + 1917 SPCK reprint, PD, `sources/jubilees/` + PROVENANCE.md | IN HAND — Beta maṣāḥǝft TEI `LIT1697Jubilees.xml`, two editions (see step 1) |

## Per-book parse pipeline (the Meqabyan precedent, in order)

1. **Ge'ez text — already in hand** (correction 2026-12-22 evening;
   the first draft of this queue said "not in hand", which was wrong).
   The Beta maṣāḥǝft works clone fetched for Meqabyan on 2026-12-14
   (`sources/meqabyan/work/betamasaheft-works/`, CC BY-SA 4.0, the
   same source family as the Meqabyan TEI) already contains both
   books in full, each in two editions — measured from the TEI:
   - Enoch `LIT1340EnochE.xml`: **ed1** = Dillmann's 1851 critical
     edition (digitized 1995 by Michal Jerabek), 108 chapters,
     ~17,785 tokens, chapter blocks only, **no verse lines**;
     **EOTCed** = EOTC printed Bible text, 108 chapters, ~18,490
     tokens, **1,058 verse lines**.
   - Jubilees `LIT1697Jubilees.xml`: **Ran** = Ran HaCohen
     transcription, 50 chapters, ~19,785 tokens, **1,139 verse
     lines**; **EOTCed** = EOTC printed Bible, 50 chapters (+incipit),
     ~19,627 tokens, **1,294 verse lines**.
   The editions genuinely differ (Enoch 1:1 ዘከመ Dillmann vs በከመ
   EOTC), so **which edition parses is Kit's ruling** — the verse-lined
   EOTC text grids far more easily; Dillmann ed1 is the critical
   edition Charles's versification rests on.
   Internet Archive holds the printed editions as scans (Enoch:
   Dillmann 1851, item `bub_gb_DigVAAAAQAAJ`; Jubilees: Charles 1895,
   item `EthiopicBookOfJubilees`), but they are page images, not a
   parse source: the Enoch item's OCR text layer was downloaded and
   measured 2026-12-22 — **zero Ethiopic characters** in 217,994.
   Starting gloss coverage, estimated by exact-form match against
   the current Meqabyan gloss layer (crude tokenization, headings
   included — order of magnitude only): ~49–54% of tokens already
   carry a gloss, ~23–24% of distinct forms.
2. **Build the verse grid** on the Ge'ez text, chapter/verse aligned to
   Charles's versification (he translated from the Ethiopic, so his
   numbering maps onto the Ge'ez; divergences logged, never silently
   renumbered).
3. **Ingest the English** (Charles) against the grid. Both translations
   are complete, so the book-93 hold (no English until a complete source
   exists) does not arise here.
4. **Tokenize** into the words table (the Meqabyan tokenization rules:
   surface forms as written, punctuation stripped at the token layer).
5. **Gloss layer** through the established Meqabyan machinery — Dillmann
   / Leslau routes, same grading discipline (HIGH only on attestation;
   context-only caps at MEDIUM; nothing guessed). Expect the starting
   coverage to be high: these books' vocabulary overlaps the glossed
   canon and the Meqabyan layer.
6. **Wire the readers**: interlinear route + word cards, then embeddings
   (verse store + interlinear units, bge-m3) by the established build
   pattern.
7. **Gates at every stage**: FK baseline unchanged (176,042), corpus
   counts reconciled by independent read-back, provenance file per
   source, version-notes entry on ship.

## Edition ruling (Kit, 2026-12-22 ~15:58 PT)

- **Enoch parses Dillmann 1851** (ed1 of LIT1340EnochE.xml). It has no
  verse lines: the grid is derived by scaffolding on the EOTC edition's
  1,058 verse lines in the same TEI file, with divergences logged —
  the parsed text is Dillmann's, the EOTC only lends its boundaries.
- **Jubilees parses the Ran HaCohen transcription** (LIT1697Jubilees.xml),
  which carries its own 1,139 verse lines.

## Order and dependencies

Q1 (Enoch) before Q2 (Jubilees): Enoch is the larger and more central
Ethiopic witness, and its grid work de-risks Jubilees' (same edition
lineage, same versification questions). Each book is a separate parse
job with its own backup and read-back; the queue advances one book at
a time, and a book enters the corpus only when its gates pass.

## Named but NOT queued (Kit's call to add)

The wider Ethiopian canon beyond the tier plan — recorded here so the
queue is complete about its own boundary, not as proposed work:

- **4 Baruch** (Paralipomena of Jeremiah) — in the Ethiopian canon;
  Ge'ez witness exists; not in the current tier plan, no source in hand.
- **Broader-canon books** — Sinodos, Mäṣḥafä Kidan (Book of the
  Covenant), the Ethiopic Didascalia, Qälēmenṭos: church-order and
  canonical-legal works, a different genre from the corpus's books;
  no sources in hand, no PD English.
- Cross-reference only: the Ascension of Isaiah and the Apocalypse of
  Peter survive complete in Ethiopic, but they sit in Tier 4 of the
  expansion plan with PD English sources already in hand — they are
  not part of this Ethiopic queue.

## Outcome — Q1 and Q2 complete, admitted 2026-12-22

Both parses ran the same day the queue was written, and the combined
admission was applied 2026-12-22 (Kit's approval) after the two
staging copies were remapped onto one ID sequence:

- **1 Enoch (91)** — 108 chapters / **1,058 verses** on the EOTC grid,
  **17,785 tokens** of the Dillmann 1851 text (the edition ruling
  above, executed: Dillmann's tokens, EOTC boundaries only). Charles
  English on 1,039/1,058 verses. Dossier:
  `sources/meqabyan/ENOCH_PARSE_2026-12-22.md`.
- **Jubilees (92)** — 50 chapters / **1,306 verses**, **19,751
  tokens** of the Ran HaCohen transcription, Charles 1917 SPCK
  English on 1,305/1,306 verses. Dossier:
  `sources/meqabyan/JUBILEES_PARSE_2026-12-22.md`.
- **Corpus after admission: 79 books / 38,874 verses.** Gates at
  admission: foreign_key_check unchanged at the 176,042 baseline,
  quick_check ok, independent read-back verified (Enoch 1:1 opens
  with Dillmann's ዘከመ, not the EOTC reading).
- **Gloss pass (queue step 5), first tranches applied 2026-12-22:**
  the Charles-alignment route (within-verse alignment against
  Charles's English, anchored on already-glossed tokens) — **143
  applied**; a research round over the 2,095 single-event candidates
  — **387 applied**, 33 of them at verse-audit-corrected glosses; a
  lexicon/paradigm lookup sweep over all 8,772 then-unglossed forms,
  Tier 1 + Tier 1b verse-audited (666) — **665 applied**, ኤዶም held.
  Gloss layer: **9,276 → 10,460 forms**; Meqabyan residue unchanged
  at 447 forms. Records: `sources/meqabyan/` (CHARLES_ALIGNMENT_PASS,
  REMAINING_MEDIUMS_RESEARCH, LOOKUP_SWEEP, TIER1_AUDIT dossiers and
  CSVs; regenerated `tables/meqabyan/meqabyan_gloss.csv`).
- **Still open:** the Jubilees prologue (34 tokens, both languages)
  remains **held ungridded**, awaiting an admission decision; queue
  step 6 (reader wiring + embeddings for books 91/92) has not
  started — the interlinear reader does not yet serve these books.
