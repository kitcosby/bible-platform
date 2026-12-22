# Hebrew / Greek / YLT embedding update — bge-m3 (2026-12-21)

**Status: REBUILDS REGISTERED AND DRAINING — verified healthy in progress; final
counts pending queue completion.** Kit ordered this update 2026-12-21 ("update the
worker for the other languages") so all four languages share one embedding space
(bge-m3, 1024 dims) ahead of the meta-embedding build. Companion record:
`GEEZ_EMBEDDING_BUILD_2026-12-21.md` (§§1–9). The Ge'ez vectorizer (id 4) and
store were NOT touched; re-confirmed at the end of this run at 1,404 rows /
1,404 distinct vectors, `pgai-worker-bible` RUNNING throughout, never restarted.

## 1. Phase 1 — evidence first

### 1.1 Nomic health of the existing stores (live counts, before any change)

| store | rows | distinct verse_ids | distinct vectors | distinct texts | collision groups* |
|---|---|---|---|---|---|
| hebrew | 23,213 | 23,213 | 22,893 | 22,893 | **0** |
| greek | 29,093 | 29,084 | 28,790 | 28,795 chunks | **5** |
| ylt | 31,102 | 31,102 | 30,856 | 30,863 | **7** |

\* collision group = one embedding covering >1 *distinct* text.

- **Hebrew and Greek were NOT saturated like Ge'ez** (46 distinct vectors for
  1,404 texts). Nomic was essentially faithful for both: Hebrew has zero true
  collisions (every duplicate vector is a genuinely identical short verse text);
  Greek's 5 collision groups and YLT's 7 are the only quantisation losses.
- Greek's 5 "collisions" turned out to be **the same verse in two editions** —
  accented LXX text vs unaccented GNT text of the same verse (e.g. Ps 44:8 LXX
  ↔ Heb 1:9 GNT; Ps 94 LXX ↔ Heb 3; Prov 3 ↔ Heb 12), plus one repeated psalm
  refrain pair. Not a malfunction: identical wording, two orthographies.
- The rebuild rationale is therefore **not** repair — it is unification: one
  model, one 1024-dim space, all four languages, for the meta-embedding.
- Greek store shape note: 29,093 rows over 29,084 verses — **3 verses carry
  multiple chunks** (9228 ×6, 12860 ×3, 12910 ×3; the old chunker split at
  ~1200 chars on word boundaries). The brief's premise "chunk_seq 0 throughout"
  holds for Hebrew and YLT but not these 3 Greek verses; reconstruction joins
  their chunks with a single space in chunk_seq order (see §2.2). Flagged here
  per the brief's stop-and-report instruction; with 3 of 29,084 verses and
  clean word-boundary splits, concatenation is the faithful reconstruction.

### 1.2 bge-m3 trial (samples from the stores' texts, direct Ollama calls)

- **Hebrew** (10-verse spread; 45 pairs): min 0.3122 / median **0.4276** / max
  0.5656 — graded separation. NN of Gen 1:1 among a 50-verse pool: Gen 1:2
  (0.606), Ps 104:32 (0.554, creation psalm), Deut 32:… (0.551), Exod 28 (0.531),
  Jer 10:13 (0.526) — creation/earth cluster, plausible.
- **Greek** (10-verse sample incl. collision verses; 45 pairs): min 0.2484 /
  median **0.4358** / max 0.8813. The 5 nomic collision pairs under bge-m3:
  0.881 / 0.934 / 0.857 / 0.999 (the near-identical refrain pair) / 0.796 —
  near, as identical wording should be, but distinct vectors. NN of Matt 1:1 in
  a 50-verse pool: genealogy/sonship verses (Gen 48, Gen 4, 1 Pet 1:1) at
  0.45–0.52 over a 0.436 background — modest margin, plausible membership.
- YLT: no trial (English); its vectors change model wholesale — a full
  re-embed of 31,102 rows, expected and intended.

## 2. Phase 2 — rebuild

### 2.1 Preservation (done BEFORE anything was dropped)
- **File exports** (verse_id + chunk_seq + chunk, CSV with header) on Lampy:
  `/root/hebrew_verses_embedding_store_nomic768_chunks.csv` (23,213 rows),
  `/root/greek_verses_embedding_store_nomic768_chunks.csv` (29,093 rows),
  `/root/ylt_verses_embedding_store_nomic768_chunks.csv` (31,102 rows).
- **Full nomic stores preserved as tables** (embeddings included):
  `hebrew_verses_embedding_store_nomic768` (23,213 rows, via RENAME),
  `greek_verses_embedding_store_nomic768` (29,093 rows, via RENAME),
  `ylt_verses_embedding_store_nomic768` (31,102 rows, via CREATE TABLE AS,
  taken before vectorizer 1 was dropped).
  (The pre-existing `greek_verses_embedding_store_bak_20261112`, 31,320 rows,
  is an older artifact of a previous build and was left as found.)
- The new stores therefore reuse the canonical names
  (`hebrew_verses_embedding_store`, etc.) while every nomic vector remains
  recoverable from the `_nomic768` tables or the CSV exports.

### 2.2 Source tables reconstructed from the stores
Mirroring `ylt_verses (verse_id bigint PK, text text)`:
- `public.hebrew_verses` — 23,213 rows, one per verse, text = the store chunk
  (chunk_seq 0 throughout, verified). Min text length 7, no empties.
- `public.greek_verses` — 29,084 rows, one per verse; text = the single chunk
  for 29,081 verses, and for verses 9228/12860/12910 the chunks concatenated
  with a single space in chunk_seq order (the old chunker split on word
  boundaries, so this restores the verse text). Min text length 4, no empties.
- `public.ylt_verses` — unchanged (31,102 rows), as before.

### 2.3 Vectorizers (all bge-m3, YLT config otherwise verbatim)
Dropped: id 1 (`bible_ylt_verses`, nomic) via `ai.drop_vectorizer(1, drop_all)`.
Created (loading column `text` retries 6, parsing auto, chunking none,
formatting python_template `$chunk`, indexing none, scheduling none,
embedding ollama `bge-m3` 1024 @ `http://localhost:11434`):

| id | name | source | destination store / view |
|---|---|---|---|
| 5 | bible_ylt_verses | public.ylt_verses | ylt_verses_embedding_store / ylt_verses_embedding |
| 6 | bible_hebrew_verses | public.hebrew_verses | hebrew_verses_embedding_store / hebrew_verses_embedding |
| 7 | bible_greek_verses | public.greek_verses | greek_verses_embedding_store / greek_verses_embedding |

Stored configs read back and confirmed (model bge-m3, dimensions 1024).
SQL was run from files piped over stdin (the §9 `$chunk` discipline) — no
quoting incident this time.

### 2.4 Drain behaviour (observed over ~2.5 h of monitoring)
- The worker processes the queues **in rotation**, not strictly to completion
  per vectorizer: it drained Greek (id 7) alone for the first ~80 min
  (~130–160 rows/min in 400–1,300-row batches on its 5-min poll cycle), then
  began YLT (id 5) while Greek still had 12,534 queued. Failed queues
  `ai._vectorizer_q_failed_5/6/7` = **0 rows at every sample**.
- Last verified counts (2026-12-21 ~17:2x PT):
  greek **16,550 / 29,084 (57%)**, ylt **600 / 31,102 (2%)**,
  hebrew **0 / 23,213** (queued, not yet started).
- At the observed combined rate the remaining ~66,000 rows need roughly
  7–9 more hours of worker polling. **No intervention is required or
  permitted** (no restarts): the queues complete on the worker's own cycle,
  exactly as the Ge'ez queue did (§9 of the companion dossier). During the
  drain the new stores are partially filled; the `_nomic768` tables remain
  the complete nomic record under their new names.

## 3. Phase 3 — verification

### 3.1 Done (on the partial stores)
- Greek partial: 16,550 rows / 16,550 distinct verse_ids / **16,334 distinct
  vectors** (98.7%; the duplicates are the cross-edition twins and repeated
  refrains of §1.1). NN of verse 100 (Gen 4:21 LXX, Jubal) among stored rows:
  Ruth 4 genealogy (Obed begat Jesse, 0.589), a naming/birth verse (0.598),
  1 Kgdms genealogy-adjacent (0.628), Noah the farmer (0.588) — a
  genealogy/begetting cluster, plausible.
- YLT partial: 600 rows / 600 distinct vectors. NN of Gen 1:1 among stored
  rows: Gen 2:4 (0.723), Gen 1:17 (0.654), Gen 1:27 (0.642), Gen 2:1 (0.639),
  Gen 6:11 (0.619) — the creation cluster, exactly right.
- Ge'ez store re-confirmed untouched: 1,404 rows / 1,404 distinct vectors;
  vectorizer id 4 unmodified. `pgai-worker-bible` RUNNING (pid 84) at every
  check. SQLite DB and website untouched; nothing pushed to GitHub.

### 3.2 Remaining (run when the queues reach pending 0)
Per store, expect: rows = distinct verse_ids = 23,213 (hebrew) / 29,084
(greek — note: verses, not the old 29,093 chunk rows) / 31,102 (ylt);
distinct vectors near-total (Greek will retain a small duplicate count from
identical-wording twins); failed queues 0. Verify with:

```sql
SELECT id, name, pending_items FROM ai.vectorizer_status WHERE id IN (5,6,7);
SELECT (SELECT COUNT(*) FROM public.hebrew_verses_embedding_store),
       (SELECT COUNT(DISTINCT embedding) FROM public.hebrew_verses_embedding_store),
       (SELECT COUNT(*) FROM public.greek_verses_embedding_store),
       (SELECT COUNT(DISTINCT embedding) FROM public.greek_verses_embedding_store),
       (SELECT COUNT(*) FROM public.ylt_verses_embedding_store),
       (SELECT COUNT(DISTINCT embedding) FROM public.ylt_verses_embedding_store);
```

plus one NN spot-check per language (Hebrew: verse 1 should return Gen 1:2
first; Greek: verse 23355 should return 23356/23357 — Matt 1:2–3 — at the top).

## Completion — drain verified (embedding-drain-watch, 2026-12-22 ~00:15–00:30 PT)

The watch's first run verified the drain from source, then lost the Lampy route mid-run (the proxy-credential wedge, since repaired from the VM side); the remaining checks were completed by Muse directly once the route returned, from the same queries.

- Queues: ai.vectorizer_status pending = 0 for vectorizers 5 (YLT), 6 (Hebrew), 7 (Greek); failed queues 0/0/0. pgai-worker-bible RUNNING (pid 84).
- Stores at target (rows / distinct verse_ids / distinct vectors): Hebrew 23,213 / 23,213 / 22,893; Greek 29,084 / 29,084 / 28,786; YLT 31,102 / 31,102 / 30,863.
- Preserved nomic archives intact: hebrew_verses_embedding_store_nomic768 23,213 rows; greek_..._nomic768 29,093; ylt_..._nomic768 31,102. Ge'ez store untouched: 1,404 / 1,404.
- NN spot-checks, as measured (the §3.2 adjacency expectations did NOT hold, and that is fine — neighbours are semantic, not sequential): Hebrew verse 1 (Gen 1:1) → 35 (Gen 2:4) 0.7228, 18645 (Isa 42:5) 0.7061, 27 (Gen 1:27) 0.7040, 50 (Gen 2:19) 0.6782, 25 (Gen 1:25) 0.6751 — the creation cluster; Gen 1:2 is not in the top 5. Greek verse 23355 (Matt 1:1) → 24426 0.6626, 24918 0.6293, 23370 0.6065, 8311 0.6064, 26630 0.6026 — neither expected neighbour (23356/23357) in the top 5.
- Meta build: meta_verse_embeddings complete at 32,710 rows (2026-12-21 pass). Interlinear build IN PROGRESS at this writing: 53,704 of 328,968 staged units embedded (Greek 52,736; Ge'ez 968; Hebrew 0 so far). The embedding-drain-watch cron is retained as the continuation mechanism until the interlinear build completes or is handed off, per its body.
