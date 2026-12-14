# Corpus Expansion Workstream — 66 → 100 books

Opened 2026-12-04 on Kit's ruling (main chat): **all four tiers, exactly
100 books**, per `CORPUS_EXPANSION_SCOPE_2026-11-30.md`. Ruling recorded in
`NOTATION_LEDGER.md` §15. The existing 66 books' data is untouched by this
workstream; every new book goes through the project's standing pipeline
discipline (backup → trial on a copy → gate/readback → apply → verify →
record in the ledger). Public-domain / openly licensed sources only.

## Step 0 — count reconciliation — SETTLED 2026-12-06 (ledger §15)

Enumerating the scope doc's Tier 1 list item by item yielded **20** named
books against its table's 22. Settled from the traditions and the dataset
on record, with two recorded conventions:

1. **Prayer of Azariah** and **Song of the Three Holy Children** are two
   books — distinct titled units inside Daniel 3 (DanTh/Dan ch. 3 = 97 vv
   vs MT 30).
2. **Tobit promotes in both complete editions** (BA and S — two full,
   independent editions, separate `lxx_books`). Rule: two complete
   editions of a whole book both promote; variant forms of a short piece
   (Susanna, Bel) promote in the received Theodotion form only, OG stays
   witness data.

And one identity correction: the dataset's `2Esdr` is **Esdras B**
(opens with Cyrus's decree, Ezra 1:1) — NOT promoted (would duplicate
Ezra/Nehemiah). Tier 1's 2 Esdras is the appendix book (4 Ezra complex),
public-domain acquisition.

**Settled Tier 1 (book_ids 67–88):** 67 Tobit (BA), 68 Tobit (S),
69 Judith, 70 Wisdom, 71 Sirach, 72 Baruch, 73 Epistle of Jeremiah,
74–77 Maccabees 1–4, 78 1 Esdras, 79 2 Esdras (appendix, acquisition),
80 Esther Additions (extraction), 81 Susanna (Th), 82 Bel and the
Dragon (Th), 83 Prayer of Azariah (extraction), 84 Song of the Three
(extraction), 85 Psalm 151 (extraction), 86 Prayer of Manasseh
(extraction), 87 Psalms of Solomon, 88 Odes.
Totals: 66 + 22 + 2 + 5 + 5 = **100** as ruled.

Promotion mechanics (grid layer): `promote_tier1_book.py` — `books` row
(Greek title in name_he, per NT pattern), `verses` grid rows appended in
LXX order, `lxx_crosswalk` links (relation `lxx_only`, basis
`tier1-promotion-2026-12-06`). Rendering ingest and alignment follow per
book. Status 2026-12-06: **Tobit (BA) = book 67 and Tobit (Sinaiticus)
= book 68 are LIVE** (grid layer; verified by independent read-back —
books 68, verses 31,791, original grid intact, FK baseline unchanged at
176,042, backup `bible_v2.db.bak-tier1-tobit-pre`). The FK gate is
"no new violations" against that measured baseline (all pre-existing
violations are `kjv_words.strongs`).

Status update 2026-12-08 (verified from the live `bible_v2.db` this run):
Judith = book 69, Wisdom of Solomon = book 70, and Sirach = book 71 are
also LIVE at the grid layer. Corpus now **71 books / 33,968 verses**
(counts read directly from the live DB this run; the ledger's Sirach
record puts FK violations still at 176,042, no new — a fresh full
`foreign_key_check` count was attempted this run but did not finish
within 120 s, so that figure rests on the ledger record, not a new
count). Full per-book records are in
`NOTATION_LEDGER.md` §15 and `website/STATUS.md` (2026-12-07 Wisdom,
2026-12-08 Sirach). Next in the settled order: Baruch (72), then the
rest of Tier 1; rendering ingest and word alignment per book follow
the grid layer. (Corrected 2026-12-14: the rendering/alignment steps
for books 67–71, described in this paragraph's original text as still
owed, were completed 2026-12-09→13 — TIER1-ENGLISH-67 through
TIER1-ENGLISH-71 in the ledger — so no per-book steps remain open for
books 67–71.)

Status update 2026-12-14 (verified from the live `bible_v2.db` this
run): Baruch = book 72 is also LIVE at the grid layer (141 verses,
5 chapters; 141 `lxx_crosswalk` links, relation `lxx_only`, basis
`tier1-promotion-2026-12-06`). Corpus now **72 books / 34,109
verses** (counts read directly from the live DB this run; FK
violations independently re-counted at 176,042, no new — full
`foreign_key_check`, all violations in `kjv_words`; pre-apply backup
`bible_v2.db.bak-tier1-baruch-pre`). Baruch's English-rendering
ingest and word alignment are the per-book steps now owed, for book
72. Next in the settled order: Epistle of Jeremiah (73), then the
rest of Tier 1.

Status update 2026-12-14 (Meqabyan — verified from the live
`bible_v2.db` this run): **Meqabyan I = book 93, Meqabyan II =
book 94, Meqabyan III = book 95 are LIVE at the grid layer** (762 /
433 / 209 verses; 36 / 21 / 10 chapters), promoted on Kit's
admission ruling of 2026-12-14, which lifted the 2026-12-06
exclusion (see the Tier 3 and Exclusion sections below, updated the
same day). The grid was built from the Beta maṣāḥǝft TEI files in
`sources/meqabyan/tei/` — the first non-LXX grid source; there are
no `lxx_crosswalk` rows for these books. Corpus now **75 books /
35,513 verses** (counts read directly from the live DB this run;
FK violations independently re-counted at 176,042, no new — full
`foreign_key_check`, all violations in `kjv_words`; pre-existing
grid rows byte-unchanged; pre-apply backup
`bible_v2.db.bak-tier3-meqabyan-pre`). English-rendering ingest and
word alignment for books 93–95 are the per-book steps now owed,
with no public-domain English text in hand (an open question —
see ledger §15). **The excluded set is now empty and the merge
ceiling is back to exactly 100.** Tier 3's remaining books are
Enoch (91) and Jubilees (92); Tier 1's settled order is unchanged
(Epistle of Jeremiah = book 73 next).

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

## Tier 2 — Thomas + Mary (88 → 90) — ACQUISITION SETTLED 2026-12-06

Both books ACQUIRABLE: Mark M. Mattison's translations (gospels.net)
carry the translator's explicit public-domain dedication; texts are in
hand at `sources/thomas/` and `sources/mary/` with `PROVENANCE.md`
(dedication line verified in both files). Thomas complete (114
sayings); Greek fragments (Grenfell & Hunt 1897/1904) also in hand.
Mary is a **fragment** (Berlin Codex pp. 7–19; pages 1–6 and 11–14
lost) and is carried honestly as one — the gaps are data, not defects
to fill. Copyrighted translations (Lambdin, Meyer, King, Tuckett, …)
and Grondin's all-rights-reserved interlinear were checked and
rejected. Full record: `acquisition/tier2-thomas-mary.md`. Ingest
(English-text books, no LXX grid source) follows the Tier 1 grid
pattern with the Mattison text as the book's text layer.

## Tier 3 — Ethiopic uniques (90 → 95) — ACQUISITION SETTLED 2026-12-06

Enoch (Charles 1917) and Jubilees (Charles 1902/1917): PD texts in hand
at `sources/enoch/`, `sources/jubilees/`. Meqabyan I–III: **excluded
set** — no PD English exists (first modern-language translations are
2000s, all in copyright). Record: `acquisition/tier3-ethiopic.md`.
**Update 2026-12-14:** the exclusion was lifted by Kit's admission
ruling of 2026-12-14 — the Ge'ez text itself (Beta maṣāḥǝft TEI,
CC BY-SA 4.0, admitted as the project's one licensed source, PR
#64) is in hand, and Meqabyan I–III are promoted at the grid layer
as books 93–95 (see the 2026-12-14 status update above and ledger
§15). No English text has been ingested; that step remains open.

## Tier 4 — early-church books (95 → 100) — ACQUISITION SETTLED 2026-12-06

All five ACQUIRABLE, texts in hand with provenance: 2 Enoch (APOT II
1913), Ascension of Isaiah (Charles 1900 complete), Apocalypse of Peter
(James 1924 — Greek Akhmim fragment and complete Ethiopic form both in
the extract, not interchangeable), Hermas (ANF II 1885), Barnabas
(ANF I 1885). Plus Tier 1 book 79's source: 4 Ezra (Box, APOT II 1913).
Flagged wherever they surface: this tier is anchored in no living
canon; it is in the list only to reach Kit's stated ~100 target. All
files are raw scan OCR awaiting cleanup before ingestion. Record:
`acquisition/tier4-early-church.md`.

**Acquisition phase complete (2026-12-06).** Every non-excluded book
now has a provenance-recorded PD text in hand or a verified LXX source.
Excluded set: Meqabyan I–III only. This round's merge ceiling: **97
books**. (Superseded 2026-12-14: the excluded set is empty and the
ceiling is back to 100 — see the 2026-12-14 status update at the top
of this file.) Remaining work is ingestion: Tier 1 grid promotions continue
(Epistle of Jeremiah = book 73 next, as of the 2026-12-14 status
update above — promotions through Baruch (72) are done), then per-book
rendering/alignment, then the English-text
books (Tiers 2–4 + 4 Ezra) on the same grid pattern.

## Exclusion rule (Kit, 2026-12-06)

Any book with no public-domain text in hand is EXCLUDED from this merge
round and held by name in the excluded set below until a public-domain
text is found. No copyrighted translation is ever substituted. The
merged corpus therefore lands below 100 by exactly the excluded books.

**Excluded set (confirmed 2026-12-06):** Meqabyan I, Meqabyan II,
Meqabyan III. Tier 3 research established that no public-domain English
text exists — the books were first translated into a modern language in
the 2000s and every English edition is in copyright (Selassie 2008;
Curtin 2018/2023; Lumpkin 2026). Held by name per Kit's rule; entries
move off this list only with a provenance-recorded PD text in hand.
**Update 2026-12-14:** all three entries moved off the list on Kit's
admission ruling of 2026-12-14 — the provenance-recorded text in hand
is the Ge'ez original (Beta maṣāḥǝft TEI, CC BY-SA 4.0, admitted as a
licensed source by Kit's licensing ruling, PR #64), and the books are
promoted at the grid layer as books 93–95. **The excluded set is now
EMPTY and this round's ceiling is back to exactly 100 books.** (The
paragraph below is retained as the 2026-12-06 record.)
**This round's ceiling is therefore 97 books** (100 − 3 excluded);
Tier 3 otherwise settled: Enoch (Charles 1917) and Jubilees (Charles
1902/1917) texts are in hand at `sources/enoch/` and
`sources/jubilees/` with provenance. Full record:
`acquisition/tier3-ethiopic.md`.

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

**Licensing update (2026-12-14, Kit's ruling).** The Ge'ez text of
Meqabyan I–III is available from Beta maṣāḥǝft (Universität Hamburg)
as TEI editions of the EOTC printed text, licensed CC BY-SA 4.0.
Kit has admitted Beta maṣāḥǝft as the project's one licensed
(non-public-domain) source and directed that the project's license
documentation record it (bible-project/LICENSE, "Third-party
material"; WORKS_CITED.md). A coverage study measuring how much of
Meqabyan's vocabulary is attested elsewhere in the Ethiopian canon
versus unique to these books was commissioned the same day; corpus
admission of Meqabyan itself remains a separate decision, pending
that study.
