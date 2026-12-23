# Enoch & Jubilees — reader wiring + embeddings (2026-12-22)

Kit's order 2026-12-22 ~19:11 PT: the single-form revisit (ዑቃቤ,
separately), the lower-tier audit (separately), and **reader wiring +
embeddings for books 91/92** — this dossier. Queue step 6 for
1 Enoch (91) and Jubilees (92), admitted to the corpus earlier the
same day (79 books / 38,874 verses).

Two workstreams: (A) the interlinear reader now serves 91/92 locally
on a branch — **not deployed, not merged**; (B) the embeddings are
built and verified in the Lampy PG bible DB. Nothing pre-existing was
modified in either: A touches one file on a new branch; B's writes are
additive inserts only, and no service was restarted.

---

## A. Reader wiring

### What the reader needed

Books 93–95 (Meqabyan) are served by a dedicated section of
`bible-project/website/app_v2.py`: routes `/meqabyan`,
`/meqabyan/<book>/<chapter>`, `/meqabyan/word/<form>`, reading the
SQLite corpus read-only through `meqdb()` (the gloss layer is
SQLite-only). Books 91/92 were admitted into exactly the same storage
— Ge'ez tokens in `meqabyan_words` (17,785 + 19,751 = 37,536), verses
in `verses`, glosses via `meqabyan_gloss` (23,040 of the 37,536 tokens
glossed; 14,496 not) — so the wiring needed was a parallel serving
section for the two books, not new storage. The one real difference
from Meqabyan: **91/92 carry an English text** — R. H. Charles's
translation, ingested into `kjv_words` on the Tier-1 pattern (89,557
tokens; Enoch has English on 1,039/1,058 verses, Jubilees on
1,305/1,306). A latent defect came with the admission: the shared
word card's occurrence links are built as `/meqabyan/<book>/…`, so
every 91/92 occurrence of a glossed form linked to a 404.

### What was wired

- Branch **`feat/enoch-jubilees-reader`** (from main `cdd0db9f`), in
  worktree `~/workspace/bible-platform-enoch-wt`; commit **2d9856f**
  "Enoch & Jubilees interlinear reader: /ethiopic chapter view +
  word-card links". One file changed: `bible-project/website/app_v2.py`
  (+143 / −2). `MEQABYAN_BOOKS` and `/meqabyan` behaviour unchanged;
  the main checkout's unrelated uncommitted gloss-CSV modification was
  not touched.
- New parallel section beside the Meqabyan one: `ETHIOPIC_BOOKS =
  (91, 92)`, reusing `meqdb()`, `_mq_book_name()`, `_mq_chapters()`,
  `_mq_word_href()`, `MQ_CSS`, plus a small `ETH_CSS` for the English
  line and an `_eth_text_prefix()` link helper.
- Routes: `/ethiopic` → 302 → `/ethiopic/91/1`;
  `/ethiopic/<book>/<chapter>` gated to 91/92 (anything else 404,
  unknown chapter 404). Same word-cell rendering (Ge'ez surface over
  gloss), same **— unresolved** display for unglossed forms, same
  honest coverage line; book switcher listing **1 Enoch + Jubilees**,
  chapter index, prev/next navigation across the book boundary
  (91/108 ↔ 92/1). Header subtitle: "Ge'ez with word-by-word gloss,
  with the Charles English" — nothing calls these books Meqabyan.
- **English line:** under each verse's word cells, the verse's Charles
  English rendered as one line from `kjv_words` (tokens in `kjv_pos`
  order, single-space join — the app's own convention), with a small
  "Charles" tag and an intro attribution to R. H. Charles. Verses
  with no English tokens (Enoch's 19, Jubilees' 27:27) render **no
  line and no placeholder**.
- **Word-card fix:** occurrence links and the "Back to the text" link
  in `meqabyan_word()` now route by book — 91/92 → `/ethiopic/…`,
  otherwise `/meqabyan/…`. Nothing else about the card changed.
- Absent-corpus behaviour inherits `meqdb()`'s 503, same as Meqabyan.

### Local verification (Flask test client vs the live `bible_v2.db`, read-only)

**36/36 checks passed, 0 failures** (`~/workspace/test-venv`,
Flask 3.1.3; `MEQABYAN_DB` pointed at the canonical corpus):

- `/ethiopic` → 302 → `/ethiopic/91/1`.
- Chapter cell counts rendered == SQL for 91/1 (141/89/52),
  92/1 (540/376/164), 91/54 (147/91/56), 92/50 (287/176/111),
  91/108 (277/167/110) — total/glossed/unresolved.
- **Full sweep of all 158 chapters: zero mismatches**, reproducing the
  whole-book totals exactly: **37,536 cells / 23,040 glossed /
  14,496 unresolved**.
- English line present on 91/1 and **exactly equal** to the SQL join
  for 1:1 ("The words of the blessing of Enoch…"); absent for
  Enoch 5:7 and Jubilees 27:27 (Ge'ez cells still render); per-chapter
  English-line counts == SQL verses-with-English for 91/1 (9),
  91/5 (8), 92/27 (26), 92/50 (13).
- 404s correct: `/ethiopic/93/1`, `/ethiopic/91/999`, `/ethiopic/92/51`.
- Word card: ከመ ("as, like") links its Jubilees occurrences to
  `/ethiopic/92/…` (followed → 200) and its back-link to
  `/ethiopic/91/1#v6`; a Meqabyan-only form links only to
  `/meqabyan/…`.
- Regression: `/meqabyan/93/1` still 381 / 372 / 9; `/meqabyan` → 302.

### Left open (Kit's calls)

- The branch is **local only — not pushed, not merged, not deployed**
  (no staging, no production). The deploy decision is Kit's.
- On any future deploy, the target instance's `MEQABYAN_DB` corpus
  must be the current `bible_v2.db` containing books 91/92 — the same
  corpus-refresh caveat as the Meqabyan promotion — or the new routes
  will error there while the rest of the site is fine.
- Knock-on, stated not done: the Rhythm/kindred features key their
  Ge'ez treatment off `MEQABYAN_BOOKS` (93–95) only. Books 91/92 now
  have meta vectors (workstream B), but they will not surface in the
  feed or kindred trails until that membership question is taken up —
  a separate decision, not part of this wiring.

---

## B. Embeddings (Lampy PG `bible`, bge-m3)

### Scoping decisions, with reasons

Inspected actuals matched the dossiers before anything was built:
`geez_verses` 1,404 rows (books 93–95); vectorizer id 4
`bible_geez_verses` (bge-m3, 1024) pending 0, store 1,404, failed
queue 0; `meta_verse_embeddings` 32,710 rows; interlinear stage
schema PK (lang, book_id, chapter, verse, position) with unit text
`<surface> — <gloss>`; gz stage = embedded = 21,805. (One drift
noted, not touched: Greek stage/embedded now 137,545 each — the
bridge-repair lane is still growing it; stage = embedded,
consistent.)

1. **Ge'ez verse embeddings — yes.** The 2,364 new verses join the
   existing source table `public.geez_verses` and the existing
   vectorizer id 4 fills the store. No new vectorizer, no config
   change.
2. **Interlinear units — yes**, for every 91/92 token whose form
   carries an actual gloss. Population measured precisely: 23,124
   tokens have a `meqabyan_gloss` row, but 84 of those rows are
   route='unresolved' with gloss NULL; tokens with a gloss =
   **23,040**. The gloss_lang='la' exclusion (the unsettled Latin
   remainder) measured **0 tokens** in books 91/92.
3. **Charles English — NOT embedded, deliberately.** The English
   verse store is YLT-only; Charles's Enoch/Jubilees is neither YLT
   nor KJV, and there is no principled slot for a third translation
   in a store whose identity is one translation. Forcing it in would
   contaminate every YLT-space comparison. Left unembedded; this is
   the expected outcome, not a gap.
4. **Meta rows — yes, additive.** `/root/meta/build_meta.py` is
   **not** additive (it drops and recreates the table), so it was
   *not* run; an additive per-ref script (`/root/meta/
   build_meta_9192.py`) replicated its math for the 2,364 new refs:
   the L2-normalized mean of available language vectors — for these
   single-language verses, the verse's own normalized Ge'ez vector,
   exactly the build's treatment of the Meqabyan rows.

### Build counts, verified from PG

- **Verse source:** CSV from SQLite (surfaces joined in position
  order, single space), md5-verified in-distro, loaded in one
  transaction with a collision abort (none): `geez_verses` =
  **3,768** (91→1,058, 92→1,306, 93→762, 94→433, 95→209), 0 empty
  texts; character-for-character spot-checks on 36511, 37569, 38874
  all match the SQLite reconstruction (Enoch 1:1 opens
  ቃለ በረከት ዘሄኖክ ዘከመ).
- **Verse store:** the new rows enqueued automatically (pending
  2,364 observed on load) and drained on the worker's own polling —
  pending 2,364 → 2,114 → 614 → **0**, no restart.
  `geez_verses_embedding_store` = **3,768 rows / 3,768 distinct
  verse_ids / 3,768 distinct vectors**, chunk_seq 0,
  `ai._vectorizer_q_failed_4` = 0. NN sanity for Enoch 1:1 (36511):
  graded neighbours — Meqabyan III 7:5 (0.6718), **1 Enoch 92:1
  (0.6690)** — the other Enoch opening — Enoch 62:13 (0.6638),
  Enoch 60:6 (0.6619), Jubilees 16:9 (0.6612), Meqabyan I 13:9
  (0.6608). Plausible.
- **Interlinear:** 23,040 units staged into `interlinear_unit_stage`
  (one transaction, collision-checked; gz stage 44,845 = 21,805
  pre-existing + 23,040). Runner `embed_units.py gz --batch 128`:
  **DONE 23,040 units, 0 failed, 1,851.7 s at 12.44 units/s**.
  `interlinear_embeddings` for books 91/92 = **23,040** = staged;
  gz total 44,845, pre-existing 21,805 untouched.
- **Meta:** 2,364 rows inserted; `meta_verse_embeddings` =
  **35,074** (91→1,058, 92→1,306); max |‖v‖−1| = 1.79e-07 (float32
  rounding, same magnitude as the original build's 1.5e-07); the
  meta NN list for Enoch 1:1 reproduces the Ge'ez store's list, as
  expected for single-language verses.
- **Untouched:** `pgai-worker-bible` RUNNING throughout (pid 92),
  never restarted; every write was an additive insert into
  `geez_verses`, `interlinear_unit_stage`, `meta_verse_embeddings`,
  plus the vectorizer's own derived store. No failures in any queue.

Working files: `~/workspace/meqabyan-gloss-work/enoch-jubilees-embed/`
(scripts, CSVs, spot-check extracts); in-distro artifacts under
`/root/meta/` (geez_verses_9192.csv, units_9192.csv, load SQL,
build_meta_9192.py, embed_gz_9192.log, verify SQL).

---

## State after this pass

- Reader: books 91/92 serve locally on `feat/enoch-jubilees-reader`
  @ 2d9856f; **deploy + merge await Kit**.
- Embeddings: complete and verified — Ge'ez verse store 3,768,
  interlinear gz 44,845 (23,040 of them 91/92), meta 35,074 with
  2,364 new single-language rows. Charles English unembedded by
  design.
- Open items for Kit: (1) deploy/merge decision for the reader
  branch, with the corpus-refresh caveat; (2) whether the
  Rhythm/kindred Ge'ez membership should extend to 91/92 now that
  their meta vectors exist.

## Deploy record — 2026-12-22 (Kit authorized ~20:56 PT, after the execution-risk re-authorization)

- **Merge + push:** merge commit 43c2be43 ("Merge feat/enoch-jubilees-reader:
  Ethiopic reader section for books 91/92", made in the Lampy clone from the
  uploaded bundle) pushed to origin: d40d6d54..43c2be43. Verified from this VM
  via `git ls-remote`: `43c2be43b28004304076025740d6a6549dea74f9 refs/heads/main`.
  The feature branch is kept in the Lampy clone.
- **Production corpus DB:** previous prod DB backed up on Lampy as
  `/opt/bible/bible_v2.db.bak-pre-enoch-jubilees-20261222205718`
  (627,142,656 bytes, the stale 77-book copy). The current local bible_v2.db
  (634,290,176 bytes) was transferred over the shared keeper master; md5 after
  transfer `b6d080f288fdf98dcece0d27da081896` — exact match with the local file —
  and placed at `/opt/bible/bible_v2.db`. In-place counts verified:
  79 books / 38,874 verses / 13,233 gloss rows.
- **App deploy:** `deploy_app.sh /root/bible-platform/bible-project/website/app_v2.py prod`
  → DEPLOY OK. Old sha cf89b174… (the mapped prod state), new sha 75b5e887…;
  app backup `/opt/bible/website/app_v2.py.bak-pre-deploy-20261222T214232`;
  the script's own health check GET / on :5057 returned 200; supervisor
  program `bible` RUNNING. No other service restarted.
- **Live checks (against :5057 on Lampy):**
  - GET / → 200.
  - /ethiopic → 302 to /bible/ethiopic/91/1 — the same prefix-redirect pattern
    as the pre-existing /meqabyan section (public proxy serves the app under
    /bible); the chapter page's book switcher lists 1 Enoch and Jubilees.
  - /ethiopic/91/1 → 200: 115 word cells with gloss spans (e.g. ቃለ "voice of,
    word of", በረከት "blessing"), unresolved cells honestly marked
    ("— unresolved", e.g. ዘሄኖክ), 9 verses each with its Charles English line.
  - /ethiopic/92/21 → 200, renders with Charles lines.
  - /meqabyan/93/1 → 200, "Meqabyan I 1 — Meqabyan interlinear" — unchanged.
  - /chapter/1/1 (Genesis 1) → 200, "Genesis 1 — verses".
  - Production DB in place reads 79 books / 13,233 gloss rows (above).
- No rollback was needed; both backups stand if one is ever wanted.
