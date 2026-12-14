# Meqabyan gloss layer — build record (2026-12-14)

Builder: `build_meqabyan_gloss.py` (repo root). Applied to `bible_v2.db`
2026-12-14 after four gated trials on a copy; pre-apply backup
`bible_v2.db.bak-pre-meqabyan-gloss-20261214113907`. Independent read-back
after the live apply confirmed every number below.

## What was built

Two tables over books 93–95 (Meqabyan I–III, grid verse_ids 34,110–35,513):

- `meqabyan_words(verse_id, position, surface)` — every Ge'ez token of the
  Beta maṣāḥǝft TEI texts, re-tokenized with the coverage study's own
  tokenizer (`p3_classify.toks_of`). 22,294 rows (12,113 / 6,651 / 3,530 per
  book). The build's tokenizer gate re-derived the study's published counts
  exactly (total tokens, distinct forms 9,276, per-form bucket-C counts
  against the shipped classification CSV) before any table was written.
- `meqabyan_gloss(form PK, tokens, bucket, gloss, gloss_lang, route, target,
  entry_n, evidence, proper_name)` — one row per distinct form, 9,276 rows.
  `gloss` is verbatim from its source (Kit's rulings in English; Leslau in
  English; Dillmann entry text in Latin, `gloss_lang` recorded per row).
  Dillmann material derives from DillmannData, **CC BY-SA-NC 4.0** — the NC
  term travels with it (see LICENSE / tables README).

## Coverage (measured on the live DB)

- Glossed: **3,485 / 9,276 forms; 10,706 / 22,294 tokens (48.0%)**.
- Unglossed: 5,791 forms / 11,588 tokens — every one carries a route and an
  evidence string stating why no gloss was attested; nothing is guessed.
- Kit's 462 ruled forms are all present (gate: batch 1 = 20, volleys 1–5 =
  25, bulk layers 27 + 304 + 85 + 1); rulings override every other route.
  Spot-verified on read-back: ረዓይታዊ "the Giant", ተሐየዮሙ "he forsook them",
  ኊልቍ "number, count", ሢመ "He placed", ስዕንከ "your powerlessness",
  ወበሊዓ "and eating". Note the bare form በሊዓ (without the ወ- prefix) is a
  distinct surface form and is NOT covered by the ወበሊዓ ruling; it stands
  unresolved, disclosed here rather than silently inherited.

## Routes (forms)

kit_ruling 72 · kit_ruling_variant 304 · kit_ruling_segmentation 85 ·
kit_ruling_artifact 1 · dillmann_headword 652 · dillmann_body 1,111 ·
dillmann_body_ambiguous 128 · dillmann_headword_ambiguous 67 ·
fold_dillmann 84 · fold_canon 298 · fold_ambiguous 19 · canon_stem 437 ·
segmentation 2,506 · name 18 · artifact_split 20 · unresolved 3,474.

Precedence: Kit's rulings → the passes 1–6 records for bucket-C forms →
generic machinery for the rest (Dillmann headword → unique body attestation →
fold-to-headword → unique segmentation onto an attested stem → bucket-B canon
stem → non-identity fold to a canon form whose own resolution yields a gloss).

Two build rules worth recording:

- **Homograph rule.** A form cited under several Dillmann entries is
  resolved only by the lexicon's own structure: the entry whose headword IS
  the form wins, and a bare-pointer stub (a gloss that is only "<word>:
  vid. sub …" naming a different word first) is dropped when a full
  headword entry remains. Anything still tied stays unglossed
  (`dillmann_headword_ambiguous`) — e.g. ኀበ (preposition vs relative adverb,
  both full entries) and እለ (Dillmann files the relative pronoun under ዘ;
  the competing full entry is a different lexeme). This rule alone moved
  token coverage 39% → 48% (ከመ, እስመ, በእንተ families).
- **No trivial parses.** A segmentation parse must strip at least one
  affix; the zero-affix "parse" (stem = the whole form) attests nothing and
  was found poisoning uniqueness for every canon-attested form. Fixed
  during the trials and recorded here so it is not reintroduced.

## Disclosed limits

- **Gloss grain.** Dillmann "glosses" are the lexicon's full Latin entry
  texts (mean ≈1,100 chars; 1,472 rows over 1,000 chars) — verbatim record,
  not display briefs. A `gloss_brief` column (mechanical definition-head
  excerpt, labeled COMPUTED) is the first queued follow-up for this layer;
  it can ride the paced workflow's first batch-apply cycle.
- **Scope.** SQLite `bible_v2.db` only. The PostgreSQL `bible` database does
  not carry books 93–95 (grid promotions were SQLite-only), so no PG gloss
  tables exist; nothing was deployed.
- **Route (a) mapping.** The transfer's "canon renderings" route is
  implemented in substance as canon-attestation carry-over (canon_stem +
  fold/variant resolution onto canon-attested forms); no per-word
  canon-renderings store exists in the project to draw glosses from.
- **Builder defect found and fixed during trials** (live DB never touched):
  the first trial's rollback leaked the two empty tables into the trial
  copy — Python sqlite3 legacy mode implicitly commits DDL. Fixed with
  explicit transaction control (`isolation_level=None` + BEGIN/COMMIT/
  ROLLBACK) before any live run.

## Gates (live apply, all passed)

Ruled set = 462 exactly · words 22,294 · gloss rows 9,276 ·
`PRAGMA foreign_key_check` 176,042 → 176,042 (no new violations) ·
`PRAGMA quick_check` ok · independent read-back: books 75, verses 35,513
unchanged; ruled spot-checks verbatim.

## What remains

- The unglossed tail (5,791 forms) is the paced residue workflow's field:
  the cron's queue as confirmed covers the bulk-run residue (1,213 forms);
  the further 4,578 unglossed gloss-layer forms (canon-attested inflected
  forms, homographs, construct states) can be appended on Kit's word.
- `gloss_brief` follow-up (above).
- English rendering for books 93–95: still no PD text in hand; the
  Wikisource decision prep is a separate step, nothing ingested.
