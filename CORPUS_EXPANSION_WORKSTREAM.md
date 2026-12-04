# Corpus Expansion Workstream — 66 → 100 books

Opened 2026-12-04 on Kit's ruling (main chat): **all four tiers, exactly
100 books**, per `CORPUS_EXPANSION_SCOPE_2026-11-30.md`. Ruling recorded in
`NOTATION_LEDGER.md` §15. The existing 66 books' data is untouched by this
workstream; every new book goes through the project's standing pipeline
discipline (backup → trial on a copy → gate/readback → apply → verify →
record in the ledger). Public-domain / openly licensed sources only.

## Step 0 — count reconciliation (before any ingestion)

Enumerating the scope doc's Tier 1 list item by item yields **20** named
books, not the 22 its table asserts:

Tobit, Judith, Wisdom, Sirach, Baruch, Epistle of Jeremiah (6);
1, 2, 3, 4 Maccabees (10); 1 Esdras, 2 Esdras (12); Esther additions (13);
Susanna (14); Bel and the Dragon (15); Prayer of Azariah / Song of the
Three (16); Psalm 151 (17); Prayer of Manasseh (18); Psalms of Solomon
(19); Odes (20).

Reconcile against the traditions and record the exact Tier 1 set (or the
corrected tier arithmetic) so the four tiers sum to exactly 100 as ruled.
Candidates the reconciliation should weigh, all present in the LXX tables:
Tobit exists in two recensions (BA/S) — one book, not two; the dataset's
2 Esdras (672 vv) must be identified from its text (LXX Esdras B ≈
Ezra–Nehemiah Greek, which would duplicate corpus books, vs the appendix
sense of 2 Esdras/4 Ezra, which is not in the LXX at all). No silent
adjustment: whatever the reconciliation concludes is recorded in the
ledger with its reasoning.

## Tier 1 — union of traditions (66 → 88)

Source text verified present in `lxx_books`/`lxx_verses` on 2026-12-04
(verse counts in ledger §15). Work per book: promote to a corpus book →
word segmentation/lexicon extension → rendering + alignment pipeline →
verification. Modeling decisions to record per book:

- **Recensions**: Tobit (BA 248 vv vs S 232 vv), Susanna (OG/Th),
  Bel and the Dragon (OG/Th), Daniel (OG/Th) — pick the corpus form;
  the other recension stays witness data.
- **Extractions**: Psalm 151 (7 vv inside LXX Psalms), Prayer of
  Manasseh (Ode 12 inside Odes, 288 vv), Esther additions (integrated
  in LXX Esther, 164 vv), Prayer of Azariah / Song of the Three
  (inside Greek Daniel ch. 3).
- **2 Esdras**: identity check per Step 0 before promotion.

## Tier 2 — Thomas + Mary (88 → 90)

Not in `sources/`. Acquisition research first: identify a genuinely
public-domain or openly licensed English translation for each, with
provenance recorded (most standard translations — Lambdin, Meyer,
MacDermot — are copyrighted and are NOT usable). Mary is fragmentary
(pages 1–6 and 11–14 of the Berlin Codex are lost) and is carried
honestly as a fragment — the gaps are data, not defects to fill.
Thomas survives complete in Coptic with Greek fragments.

## Tier 3 — Ethiopic uniques (90 → 95)

Enoch (complete only in Ge'ez; Charles 1917 English is public domain),
Jubilees (Charles 1917, public domain), Meqabyan I–III counted as three
books (Ge'ez tradition; English translation scarce — the known hard
acquisition case of this tier; record what is actually obtainable
before promising ingest dates).

## Tier 4 — early-church books (95 → 100)

2 Enoch (Slavonic; Charles 1913 PD), Ascension of Isaiah (Charles 1900
PD), Apocalypse of Peter (Greek Akhmim fragment + Ethiopic form differ;
translation provenance verified per fragment), Shepherd of Hermas and
Epistle of Barnabas (ANF / Lightfoot translations, PD). Flagged in the
scope doc and in the app wherever they surface: this tier is anchored
in no living canon; it is in the list only to reach Kit's stated ~100
target. Hermas and Barnabas stand in Codex Sinaiticus; the Apocalypse
of Peter was treated as scripture by Clement of Alexandria.

## Sequencing

1. Step 0 count reconciliation (ledger record).
2. Tier 1 promotions, one book (or one extraction) per daily-workflow
   round, on the established backup/gate/verify pattern.
3. Tier 2 acquisition research, then ingest.
4. Tier 3 acquisition (Enoch/Jubilees first), then ingest.
5. Tier 4 acquisition, then ingest.
6. At 100: corpus status closes again; the completion push rule
   (Kit 2026-09-28) applies when no actionable items remain.

BibleApp QA end condition 2 (CEG cleanup, battery) is a separate
downstream hold and is unaffected by this workstream.
