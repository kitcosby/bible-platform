# Lexicon tables

Ge'ez lexicon tables for the Bible project, published 2026-12-14.

**Copyright first:** everything in this directory derives from
**Beta maṣāḥǝft (Universität Hamburg)** material under Creative Commons
terms — the Meqabyan texts under **CC BY-SA 4.0**, the DillmannData
lexicon encoding under **CC BY-SA-NC 4.0 (NonCommercial)**. See
[COPYRIGHT.md](COPYRIGHT.md) before redistributing anything here.

## `dillmann/dillmann_entries.csv`

The full Dillmann lexicon as a table: **13,731 rows**, one per entry in
Beta maṣāḥǝft's DillmannData TEI (13,735 TEI files; 4 are repository
packaging files with no entry). Extracted faithfully from the TEI on
2026-12-14 — the Latin is Dillmann's, verbatim as encoded; no English
translations have been invented or added.

| column | content |
|---|---|
| `entry_n` | the entry number (`@n`) as encoded in DillmannData |
| `headword` | the entry's headword form, as encoded |
| `headword_lang` | the `xml:lang` of the headword as encoded: `gez` for 13,688 entries; the remaining 43 are supplementary dialect entries tagged `am`/`amh` (34), `ti` (5), `har` (2), `tig` (1), `ar` (1) |
| `variant_forms` | further forms given in the entry's `<form>`, `;`-separated |
| `transcription` | the entry's transcription where the TEI carries one (4,149 entries) |
| `pos` | part of speech where the TEI carries one (7,493 entries) |
| `latin_gloss` | the full text of the entry's `<sense>` as encoded (Latin definitions with their embedded citations, transcriptions, and Ge'ez examples), whitespace-normalized; multiple senses joined with `‖` |

Notes: entry numbers run 1–13,782 with gaps; two numbers are each carried
by two distinct entries in the source (n 11333 and n 13214), so the table
has 13,731 rows over 13,729 distinct numbers — the duplication is in the
source encoding and is preserved, not repaired. Spot check: entry 2325 is
headword ረዐይታዊ (the ዐ-spelling), glossed *adj. rel. giganteus, gigas* and
cited from the Maccabees book itself; entry 4418 is ኍልቍ, *enumeratio,
numerus*.

## `meqabyan/meqabyan_coverage.csv`

The 2026-12-14 coverage study: of **22,294 Ge'ez tokens** in Meqabyan
I–III, how many are attested elsewhere in the Ethiopian canon
(82 works, ~523k tokens). A = exact form attested; B = attested after
light stem-stripping; C = unique to these books. Overall A 79.42%,
B 4.76%, C 15.82%. Per-book and total rows; source:
`sources/meqabyan/coverage_results_2026-12-14.json` (report:
`sources/meqabyan/COVERAGE_STUDY_2026-12-14.md`).

## `meqabyan/meqabyan_residue_classification.csv`

All **3,091 bucket-C forms** (the "unique" forms of the coverage study;
3,527 tokens), one row each, with the final disposition the six
unknown-words passes (2026-12-14) reached and the evidence recorded for
it. Columns: `form`, `token_count`, `final_disposition`, `evidence`.

Dispositions and counts:

| disposition | meaning | forms |
|---|---|---|
| DILLMANN-HEADWORD | pass 1 — exact/lemma match on a Dillmann headword | 84 |
| DILLMANN-BODY | pass 2 — whole-token match inside Dillmann entry bodies | 396 |
| FOLD-CANON | pass 3 — attested in the canon after orthographic folding | 284 |
| FOLD-DILLMANN | pass 3 — attested in Dillmann after orthographic folding | 50 |
| SEG-EXACT | pass 4 — segmentation onto an attested stem | 379 |
| SEG-FOLD | pass 4 — segmentation onto a fold-attested stem | 114 |
| SEG-SUFFIX | pass 5 — segmentation with the corroborated -ሙ/-ክ suffix inventory | 74 |
| NAME-CONFIRMED | pass 6 — name confirmed in Beta maṣāḥǝft authority files | 13 |
| NAME-PROBABLE | pass 6 — probable name | 5 |
| ARTIFACT-SPLIT | split-suffix sweep — demonstrable split-word tail, not a lexeme | 21 |
| RESIDUE | unresolved | 1,671 |

Arithmetic, stated exactly: 84 + 396 + 284 + 50 + 379 + 114 + 74 + 13 +
5 + 21 = 1,420 resolved or artifact forms; 3,091 − 1,420 = **1,671
residue forms** (1,827 tokens; 8.20% of all 22,294 Ge'ez tokens).
The passes' own running figure for the final residue was 1,690 forms:
that figure already excluded the 2 forms pass 4 left with rival
segmentations (class `ambiguous`), which this table restores to RESIDUE
with their rival stems recorded in `evidence` — hence 1,690 − 21 sweep
artifacts + 2 ambiguous = 1,671. Per-pass detail:
`sources/meqabyan/DILLMANN_PASS1..6_2026-12-14.md` (+ JSONs).

Two cautions the passes themselves recorded: the 21 ARTIFACT-SPLIT forms
are a **floor**, not a census — the sweep was a bounded, context-verified
subset, and at least one further artifact (እግዚአብ, a split of እግዚአብሔር)
is identified in the batch-1 rulings while remaining RESIDUE here; and
the residue still holds ordinary vocabulary in variant spellings the
passes' rules did not cover.

## `meqabyan/meqabyan_rulings_batch1.csv`

Kit's batch-1 rulings on the top-20 residue forms (2026-12-14), from
`sources/meqabyan/RULINGS_2026-12-14.md` and
`sources/meqabyan/DOSSIERS_BATCH1_HELD_2026-12-14.md`. Columns: `item`
(the top-20 number), `form`, `tokens`, `ruling`, `basis`.

**Correction note:** item 3, ወበሊዓ, was first ruled "plunder" and was
reopened and re-ruled **"and eating"** by Kit the same day
(2026-12-14), on occurrence evidence (all five occurrences take food
objects; root በልዐ "eat," Leslau p.95); item 8, ተሐየዮሙ, was unheld and
ruled **"he forsook them"** (Leslau p.222). The full correction history
is kept in `sources/meqabyan/RULINGS_2026-12-14.md`.

## `meqabyan/meqabyan_gloss.csv`

Export of the `meqabyan_gloss` table built into `bible_v2.db` on
2026-12-14 by `build_meqabyan_gloss.py` (build record:
`sources/meqabyan/GLOSS_LAYER_2026-12-14.md`). One row per distinct
Ge'ez form in Meqabyan I–III (9,276 forms / 22,294 tokens): `form`,
`tokens`, `bucket` (coverage-study bucket A/B/C), `gloss` (verbatim
from source; NULL where no gloss is attested — never guessed),
`gloss_lang` (`en` for Kit's rulings and Leslau, `la` for Dillmann
entry text), `route` (the attestation route that produced the row),
`target` (variant/stem target where the route resolves through one),
`entry_n` (Dillmann entry number where applicable), `proper_name`,
`evidence`. Measured coverage: 3,485 forms / 10,706 tokens (48.0%)
glossed. Dillmann-derived rows carry DillmannData's **CC BY-SA-NC
4.0** terms (see `COPYRIGHT.md`); Kit's rulings and the route/evidence
apparatus are the project's own.
