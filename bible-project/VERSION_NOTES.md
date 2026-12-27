# Version notes — Bible platform

Newest first. Each entry is the version as tagged in the repository.

## v.Xmas.0 — 2026-12-24

**The Charles MEDIUMs ruling executed; Enoch/Jubilees residue round 2
applied; 4 Baruch embeddings completed. Records only — the corpus is
unchanged at 89 books / 42,086 verses.**

- **Charles MEDIUMs (`CHARLES_MEDIUMS_LIST_2026-12-24.md`,
  `CHARLES_MEDIUMS_APPLY_2026-12-24.md`; list CSV shipped
  alongside):** Kit ruled the 37 multi-event forms in directly, and
  the 1,059 single-event forms in after a verse audit. The audit
  passed 606 clean and fixed 125 wordings; **731 were applied**.
  **328 pulls stay unglossed**, named in the apply dossier for Kit's
  list (largest class: the single alignment event had landed on a
  neighbouring token; then ኢ-negation ignored by the gloss, names
  read as common words and the reverse, OCR garble). Three of the 37
  carried lowercase name transliterations and were applied
  capitalized as proper names per the layer convention (ራሔል
  "Rachel", ለላባ "Laban", ስምዖን "Simeon").
- **Residue round 2 (`RESIDUE_ROUND2_2026-12-24.md`, with its apply
  record; candidate and pull-out CSVs shipped alongside):** the
  3,170 forms left unglossed by round 1 were re-run through cascades
  unlocked by round 1's 536 new glosses plus surface-form variant
  mining — **111 candidates (14 HIGH, 97 MEDIUM)**. A 100% sample
  audit during the research pass pulled 31 catches into the 48
  pull-outs; at apply, the verse audit passed 84, fixed 27 wordings,
  and pulled none — **all 111 applied**. The cascade resource is
  saturated (proven by a counterfactual run against the round-1
  layer): 3,011 forms remain, and the frontier is external evidence
  (Leslau/ILL/outreach) and Kit's held lists. **ሰቡዓተ flag
  resolved:** the form round 1 was said to have glossed "seven"
  where Jubilees 3:11 reads "weeks" was in fact a round-1 pull-out,
  never applied; the actually-glossed ሰብዓተ "seven" was verified
  at all 10 of its tokens — no applied error, nothing corrected.
- **Gloss layer:** 13,769 → **14,648 rows / 14,201 glossed forms /
  33,498 tokens** across the two applies; the kjv_words.strongs FK
  gate held at **176,042** throughout, quick_check ok, read-backs
  byte-exact.
- **Embeddings (`EMBEDDINGS_QUEUE2_2026-12-24.md`):** the only
  embeddable gap in the admitted Queue-2 set was **4 Baruch (book
  101)**, now complete — **198/198 Ge'ez verses and 1,770/1,770
  interlinear units** embedded (bge-m3), run at a ~50% CPU cap with
  no thermal-watcher trip. The other Queue-2 books are English-only
  in the corpus and stay unembedded under the standing decision that
  the English verse store is YLT-only.

## v2026.12.22.5 — 2026-12-23

**4 Ezra completed and live in production; the Enoch/Jubilees residue
research round applied; YLT recall round 6.**

- **4 Ezra core admitted; production complete
  (`4EZRA_CORE_2026-12-22.md` §8; Queue 2 dossier updated with the
  production deploy record):** the Box (1917) core (chs. 3–14, 718 vv,
  translated from the Syriac) was segmented from the 1917 standalone
  edition and admitted, completing **book 79 at 947 verses** (229 KJVA
  frame + 718 core; six verses absent in the Syriac tradition —
  7:9; 9:11; 11:41; 14:2; 14:11–12 — stand empty as proven edition
  gaps). The corpus stands at **89 books / 42,086 verses, live in
  production**: the production database was swapped (md5-verified)
  and the reader gained a new **`/apocrypha` section** (books 67–79,
  85, 86, 97, 98 — the deuterocanon had never been served before)
  with 4 Baruch joining `/ethiopic`. The stale frame-only note on
  book 79 was corrected and its source tag made chapter-aware
  (KJVA frame, Box (1917) core) — main `2a80dcd8`, live checks pass.
- **Residue research round (`RESIDUE_RESEARCH_ROUND_2026-12-23.md`;
  candidates ledger shipped alongside):** 5,294 unglossed
  Enoch/Jubilees forms examined by cascade, segmentation, and the
  Charles-alignment route — 1,866 candidates (428 HIGH, 1,438
  MEDIUM). Kit ruled in the 428 HIGHs + 342 blanket-class MEDIUMs;
  the verse audit pulled 233 and fixed 49 wordings, and **536 were
  applied** in one transaction (gates exact, read-back byte-exact).
  The gloss layer is now **13,769 rows / 13,322 glossed forms /
  32,124 tokens**. The 1,096 Charles MEDIUMs and all pull-outs
  (258 round + 234 audit) are held for Kit's list; 3,170 forms
  remain as residue.
- **U-14 round 6 (`NOTATION_LEDGER.md` §10; `README.md` summary):**
  the non-content class round 5's gold gate stopped was resumed
  with a duplicate-token competition guard — round 5's false
  positives were all duplicate-token collisions (H1931 'he' claims
  in Isa 53). Gate passed at cap 0.15 (combined precision 0.8027 ≥
  0.8009, H3068 drift 0); **+7,918 rows**, coverage **77.0662% →
  80.0630%** (211,540 of 264,217 Hebrew words), `verify_u14r6.py`
  ALL PASS. The 52,677-word remainder stays classified; the binding
  constraint is now the gate arithmetic, and gold-set growth with
  independently hand-verified verses is named as the frontier.
  U-14 remains open — closure is Kit's call alone.

## v2026.12.22.4 — 2026-12-22

**Queue 2 complete — ten more books admitted; the corpus is 89 books /
41,368 verses. The Ethiopic reader section is live in production.**

- **Admission (Queue 2, `ETHIOPIC_PARSE_QUEUE_2026-12-22.md` annex +
  outcome):** **2 Maccabees (75,** 555 vv, Rahlfs promoted, KJVA
  English), **3 Maccabees (76,** 228 vv, Brenton), **4 Maccabees (77,**
  479 vv, Brenton), **1 Esdras (78,** 434 vv, KJVA), **Psalm 151 (85,**
  7 vv, extraction, Brenton), **Prayer of Manasseh (86,** 16 vv,
  extraction, KJVA) — the Greek remainder, mostly promoted from the
  LXX witness already in the database. **4 Ezra (79)** admitted
  **FRAME ONLY** (chs. 1–2 + 15–16, 229 vv, KJVA 2 Esdras): the ruled
  Box 1913 core (chs. 3–14) proved unsegmentable at verse grade from
  the OCR in hand, and no Box verse was staged rather than stage a
  contaminated core — **the Box core is outstanding** (cleaner OCR,
  hand segmentation, or a re-ruling of the core source). **Ascension
  of Isaiah (97)** — English-pattern, Charles 1900 complete text, 296
  verses; the Martyrdom's Ge'ez stands recorded as a possible future
  supplement. **Apocalypse of Peter (98)** — English-pattern, James
  1924 Ethiopic-form text, 52 verses. **4 Baruch (101)** — Ge'ez
  only, 198 verses / 2,730 tokens (Dillmann, *Chrestomathia
  Aethiopica* 1866): Harris 1889, ruled in as its English layer,
  contains no translation, and no other public-domain English exists,
  so the book stands Ge'ez-only per the ruling's fallback. The four
  church-order books (Sinodos, Mäṣḥafä Kidan, Didascalia, Qälēmenṭos)
  were accepted as lost — no open machine-readable edition exists.
  Admission gates: FK baseline unchanged (176,042), quick_check ok,
  read-backs verified.
- **Tokenizer defect, caught and repaired before any admission:** the
  first Apocalypse of Peter staging shaved edge t's off tokens (an
  escape error in the strip set: "the"→"he", "Christ"→"Chris"). The
  Ascension build's independent read-back caught it; Peter's staging
  was rebuilt and re-verified 52/52, and every other staging build
  was audited — the live books 91/92 proven clean by exact
  reproduction, no live-database defect. The full audit ships with
  these records (`TOKENIZER_DEFECT_AUDIT_2026-12-22.md`).
- **Reader deployed:** the /ethiopic section for books 91/92 (merged
  in v2026.12.22.3's successor commit 43c2be43) was deployed to
  production with the 79-book corpus DB — live checks pass (Enoch 1
  renders with glosses + Charles lines; Meqabyan and canon pages
  unchanged). **The production corpus update for the ten Queue 2
  books is a separate later step**; production still serves 79 books.
- **ዑቃቤ revisit closed HIGH:** the single-form hesitation from the
  research round is resolved — Dillmann's entry for the form itself
  cites its one verse (Jub 21:23) under "that which is to be
  observed: law, rite"; the gloss "ordinance, observance" stands,
  graded HIGH, attestation recorded in the row.

## v2026.12.22.3 — 2026-12-22

**1 Enoch and Jubilees admitted; the Ethiopic gloss campaign for the
two books opens with 1,195 forms applied in one day.**

- **Admission (queue Q1 + Q2, `ETHIOPIC_PARSE_QUEUE_2026-12-22.md`):**
  the corpus is now **79 books / 38,874 verses**. **1 Enoch (91):**
  1,058 verses — Dillmann's 1851 critical text (17,785 tokens)
  scaffolded on the EOTC edition's verse lines, per Kit's edition
  ruling; Charles 1917 English on 1,039 verses. **Jubilees (92):**
  1,306 verses — the Ran HaCohen transcription (19,751 tokens);
  Charles English on 1,305 verses. Admission gates: FK baseline
  unchanged (176,042), quick_check ok, read-back verified. The
  Jubilees prologue (34 tokens, both languages) stays held
  ungridded; reader wiring and embeddings for books 91/92 have not
  started.
- **Charles-alignment route adopted** (within-verse alignment against
  Charles's English, anchored on already-glossed tokens; unique
  remainders grade high as widened attestation, contested segments
  medium): **143 applied** — 11 Meqabyan-residue forms, 2
  unique-remainder HIGHs, 130 multi-event MEDIUMs; 10 candidates
  pulled out on audit and held.
- **Research round: 387 applied.** The 2,095 single-event candidates
  were re-examined by lexicon, all-occurrence fit, parallel-text and
  paradigm routes (360 corroborated, 27 refined, 327 contradicted
  and killed as candidates, 1,381 left as leads). A verse-by-verse
  audit of the ruled-in set pulled 33 out; Kit ruled them in at the
  audit's corrected glosses.
- **Lookup sweep + Tier 1 audit: 665 applied.** A lexicon/paradigm
  sweep drafted 3,472 of the 8,772 unglossed Enoch/Jubilees forms
  (3,678 forms are beyond lookup's reach — mostly hapax). Tier 1 +
  Tier 1b (666 forms) were verse-audited: 635 clean (310 with wording
  fixes), 31 pull-outs of which 30 corrected and applied.
- **Gloss layer: 9,276 → 10,460 forms** (10,013 glossed); Meqabyan
  residue unchanged at **447 forms**. **ኤዶም is held for Kit's
  ruling** — one spelling carrying Eden in 17 occurrences and Edom
  in 4. **ዑቃቤ** was applied as "ordinance, observance" with the
  audit's recorded hesitation preserved in its evidence.
- Detail: `sources/meqabyan/ENOCH_PARSE_2026-12-22.md`,
  `JUBILEES_PARSE_2026-12-22.md`,
  `CHARLES_ALIGNMENT_PASS_2026-12-22.md`,
  `REMAINING_MEDIUMS_RESEARCH_2026-12-22.md`,
  `LOOKUP_SWEEP_2026-12-22.md`, `TIER1_AUDIT_2026-12-22.md`, with
  the candidate/apply CSVs alongside them.

## v2026.12.22.2 — 2026-12-22

**Greek interlinear bridge repair (Phase 2) complete — the repair is finished.**

- Phase 2 took the residue Phase 1 could not reach: 5,578 suspect
  units inside repaired verses (tokens with no alignment row, whose
  glosses were positional inheritances) plus the 239 never-resolved
  tokens. Method: within-verse sequence alignment anchored on the
  Phase 1-certain assignments, with the own-word route (own lemma →
  project rulings → Dodson) where no counterpart exists.
- The aligner was validated before it was trusted: on fully-known
  verses with assignments masked, it recovered **99.4%** of glosses;
  the own-word route agreed with known truth on **98.1%** of 51,463
  determinate tokens.
- Applied: **3,575 gloss corrections + 230 newly staged units**, all
  with byte-exact assertions, zero skips, re-embedded with zero
  failures. A further 1,856 residue units proved already correct and
  were left unwritten. Greek interlinear final state: **137,545
  units, all embedded, none pending** (interlinear total 329,965).
- The demonstration verse is closed: at 1 Thess 3:2, ⸀ὑπὲρ now reads
  "in behalf of, above" (its own gloss) and συνεργὸν "a fellow
  worker."
- Stated limits: **156 units remain held** — 147 keep their inherited
  glosses byte-identical (no defensible placement or route) and 9
  tokens remain unstaged. The Greek interlinear is now as repaired
  as the evidence in hand allows; anything further needs new
  evidence, not more method. Rollback snapshots of every phase are
  kept in the database.
- Detail: `sources/embeddings/GREEK_BRIDGE_REPAIR_PHASE2_2026-12-22.md`.

## v2026.12.22.1 — 2026-12-22

**Greek interlinear bridge repair (Phase 1) complete.**

- The v2026.12.22 entry below described the Greek word-gloss drift as
  "scoped as future work." That repair has now been done. A full-census
  re-derivation (the corrected gnts↔gnt token mapping composed from the
  two KJV-position alignment tables) found **24,764 of 136,610 Greek
  interlinear units (18.1%) carrying the wrong gloss**, across 38.4% of
  New Testament verses.
- Applied: **24,204 gloss corrections** with byte-exact assertions
  against the old glosses, **705 previously unresolvable tokens**
  resolved and embedded, and the corrected set re-embedded (24,909
  units, zero failures). Greek interlinear now stands at **137,315
  units**; the interlinear total is unchanged at 329,735 (Hebrew
  170,615, Greek 137,315, Ge'ez 21,805), all embedded, none pending.
  All five verification gates pass; the demonstration case (1 Thess
  3:2) reproduces correctly from the repaired data.
- The held "different word" batch (562 units) was dispositioned in two
  classes on the owner's ruling: **294 form variants** (same word,
  different form) took the aligned gloss; **268 tradition variants** —
  a variant from another textual tradition, where the SBLGNT surface
  is genuinely a different word — were split out, and **220** of them
  now carry their own word's gloss (own lemma → Dodson). **48 units
  remain unresolved** (no determinate local route; nothing guessed).
- Stated limits: one word in the demonstration verse (⸀ὑπὲρ, 1 Thess
  3:2) has no alignment row and still carries its drifted gloss; a
  residue of ~5,600 unaligned or ambiguous units inside otherwise
  repaired verses awaits a Phase 2 sequence-alignment pass, not yet
  scheduled. Rollback snapshots of the pre-repair Greek stage and
  embeddings are kept in the database.
- Detail: `sources/embeddings/GREEK_BRIDGE_REPAIR_SCOPE_2026-12-22.md`
  and `sources/embeddings/GREEK_BRIDGE_REPAIR_PHASE1_2026-12-22.md`.
  The two build dossiers referenced by the entry below are now also in
  the repository at `sources/embeddings/`.

## v2026.12.22 — 2026-12-22

**Embeddings complete: all four languages on bge-m3, plus the meta-embedding.**

- The Hebrew, Greek, and YLT verse stores in the Lampy PostgreSQL
  database finished their rebuild on bge-m3 (1024 dimensions), joining
  the Ge'ez store in one shared embedding space. Final verified counts
  (rows / distinct verses / distinct vectors): Hebrew 23,213 / 23,213 /
  22,893; Greek 29,084 / 29,084 / 28,786; YLT 31,102 / 31,102 / 30,863;
  Ge'ez unchanged at 1,404 / 1,404 / 1,404. The previous nomic-embed
  stores are preserved intact alongside as `*_nomic768` tables.
- **Meta-embedding (new).** A per-verse combined vector for every verse
  that has text in any of the four languages — 32,710 verses (20,960
  with three languages) — built as the normalized mean of the
  per-language vectors, so a query in one language retrieves the verse
  and its parallels across the others.
- **Interlinear embeddings (new).** Every aligned word unit — surface
  form with its gloss or YLT rendering — embedded in the same space:
  329,735 units (Hebrew 170,615, Greek 137,315, Ge'ez 21,805), so a
  query can move between a verse, its parallels, and its individual
  words. Known limit, stated in the build dossier: Greek word glosses
  inherit a measured position-bridge drift between editions (76.6%
  surface-agreement lower bound); a true alignment-based repair is
  scoped as future work.
- Detail: `OTHER_LANGUAGES_EMBEDDING_2026-12-21.md` and
  `META_EMBEDDING_2026-12-21.md` in the project work records.

## v2026.12.21.1 — 2026-12-21

**Embeddings update: the Ge'ez store rebuilt on bge-m3.**

- The pilot was rolled out: the Meqabyan verse embedding store in the
  Lampy PostgreSQL database was rebuilt on the multilingual model
  bge-m3 (1024 dimensions), replacing nomic-embed-text for this store
  only. The Hebrew, Greek, and YLT stores are unchanged.
- Result: all 1,404 verses now carry **distinct** vectors (the previous
  model had collapsed them to 46). Nearest-neighbour search over Ge'ez
  verses returns graded, plausible results — 1 Meqabyan 1:1's nearest
  neighbours sit in its own Ṣiruṣaydan narrative and in parallel
  confession passages, against a background median cosine of 0.544.
  The two verses the old model returned as bit-identical now measure
  0.631.

## v2026.12.21 — 2026-12-21

**Feature update: a new language — Ge'ez (Meqabyan I–III).**

- **Interlinear reader (new).** Books 93–95 (1–3 Meqabyan, 1,404 verses,
  22,294 words) now read word-over-gloss on the website: every Ge'ez word
  sits over its English gloss, and each word opens a card carrying its
  lexicon entry, the route it was settled by, and its evidence. Words the
  project has not resolved are marked "unresolved" in place — never
  dropped, never guessed. Each chapter states its coverage honestly
  (layer totals: 8,818 of 9,276 forms glossed; 21,806 of 22,294 tokens,
  97.8%).
- **Gloss layer.** The day's glossing shipped with this version: a
  scribal-typology batch (5 forms settled; a standing rule that a
  negative-morpheme difference blocks a variant chain) and the Latin dump
  round (2,091 glosses recomposed from raw Dillmann Latin into English;
  51 forms left unsettled by the owner's ruling, still carrying their
  Latin entry text). Detail: `tables/meqabyan/README.md` and
  `sources/meqabyan/GLOSS_LAYER_2026-12-14.md`.
- **Reconcile.** The website's app file in the repository now matches
  production exactly: the multi-corpus search block and the complete
  Verse Rhythm feature (live since 2026-12-18) are in main alongside the
  reader. Production's database was refreshed from an October copy to
  the current corpus (77 books / 36,510 verses) in the same promotion.
- **Embeddings (infrastructure).** The Meqabyan verses are vectorized in
  the Lampy PostgreSQL store alongside the Hebrew, Greek, and YLT verse
  stores. The current model saturates on Ge'ez text; a trial of bge-m3
  separated the verses cleanly, and its rebuild is deferred to a later
  version.
