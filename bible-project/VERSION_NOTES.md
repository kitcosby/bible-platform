# Version notes — Bible platform

Newest first. Each entry is the version as tagged in the repository.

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
