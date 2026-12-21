# Version notes — Bible platform

Newest first. Each entry is the version as tagged in the repository.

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
