# Meta-embedding build (2026-12-21)

Kit ordered: "index these embeddings together with an interlinear embedding.
Meta-embedding." Inputs: the four bge-m3 verse stores (hebrew 23,213 /
greek 29,084 / ylt 31,102 / geez 1,404 rows, all vector(1024), one shared
space — see GEEZ_EMBEDDING_BUILD_2026-12-21.md and
OTHER_LANGUAGES_EMBEDDING_2026-12-21.md). Built 2026-12-21 22:5x PT onward.
Nothing pre-existing was modified: no store, vectorizer, SQLite table, or
website file was touched; no service restarted. New PG objects only:
`meta_verse_embeddings`, `interlinear_unit_stage`, `interlinear_embeddings`.

## Phase 0 — join keys and interlinear sources (from source)

### Verse keys
- PG `verses` (verse_id 1–31311, books 1–66) is the canonical key space for
  Hebrew/Greek/YLT. Join check: every verse_id in the hebrew (23,213),
  greek (29,084) and ylt (31,102) stores resolves in `verses`.
- Sample agreement (same verse_id = same canonical verse in all three
  stores): id 1 = Gen 1:1 (HE בראשית…, LXX ἐν ἀρχῇ…, YLT "In the beginning
  of God's preparing…"); id 14339 = Ps 23:1; id 26255 = John 1:1.
  Caveat: the Greek store's text at a verse_id is the LXX/GNT wording for
  that canonical verse (e.g. Ps 23:1 carries the LXX psalm text) — the
  verse_id, not the edition, is the join key.
- Ge'ez verse_ids are the SQLite space (34110–35513; books 93 'Meqabyan I',
  94 'Meqabyan II', 95 'Meqabyan III'). They do NOT exist in PG `verses`
  (join count 0). Meqabyan has no parallel text in the other languages, so
  Ge'ez joins the meta index by canonical ref (book, chapter, verse) only,
  single-language. Refs taken from SQLite `verses` (1,404 rows).

### Interlinear sources
- **Hebrew (PG `word_alignment`)**: 836,290 rows; 336,697 carry a
  ylt_rendering_id, covering **170,615 distinct Hebrew words** (of 264,217
  in `words`). Unit = one Hebrew word (`words.pointed`) with its YLT
  rendering text (its alignment rows' `ylt_renderings.ylt_word` joined in
  seq order). 610,324 rows carry a kjv_word_id (not used; YLT is the
  chosen rendering, consistent with the rest of the project).
- **Greek (SQLite gloss bridge, CR-009)**: `gnts_words` 137,554 tokens.
  Gloss path per token: gnts token → (corpus_verse_id + position) →
  `gnt_words.strongs` → `strongs_gloss_fallback` (Dodson; gloss_brief,
  else gloss_long), overridden by `gnts_lemma_gloss_ruling` (31 lemmas,
  Kit rulings) and `strongs_gloss_dual` primary (1 number). Resolved:
  **136,610 tokens** (944 gnts tokens have no gnt position match or no
  fallback gloss). Note: the naive lemma join
  (gnts_words.lemma → gnts_lemma_strongs) reaches only 53,066 tokens —
  gnts_words.lemma holds inflected forms for much of the corpus; the
  position bridge to gnt_words.strongs is the working path.
- **Ge'ez (SQLite gloss layer)**: `meqabyan_words` 22,294 tokens; 21,806
  carry a composed gloss. Excluded: the 63 tokens of the 51 Latin-dump fork
  forms (left unsettled by Kit's 2026-12-21 ruling — their stored "gloss"
  is raw Dillmann Latin, not a gloss). Embeddable Ge'ez units: **21,743**.
- Unit populations: Ge'ez 21,743 + Greek 136,610 + Hebrew 170,615 =
  **328,968** — above the brief's 250k gate, so this pass embeds Ge'ez +
  Greek; Hebrew is the remaining tranche (see Phase 2).

## Phase 1 — meta_verse_embeddings (built, verified)

Schema: (book_id, chapter, verse) PK, book_name, n_languages,
has_hebrew/has_greek/has_ylt/has_geez, the four source verse_ids, and
`embedding vector(1024)` = L2-normalized mean of the available per-language
verse vectors. Built in Python on Lampy (this pgvector build has no scalar
vector arithmetic in SQL, and `l2_norm` is overloaded-ambiguous; numpy did
the mean/normalize). Note: this pgvector's AVG() over the stack also
worked in the abandoned SQL attempt — the Python route was chosen for the
normalization, not the mean.

- **Rows: 32,710.** Coverage: 20,960 verses with 3 languages; 10,173 with
  2; 1,577 with 1 (1,404 of them Ge'ez-only; 173 single-language verses of
  the 66-book corpus). Per language: he 23,213 / gr 29,084 / yl 31,102 /
  gz 1,404 — exactly the store counts.
- Normalization verified: max |‖v‖−1| = 1.5e-07 (float32 rounding).
- Spot-check (meta NN of Gen 1:1's meta vector): Gen 2:4 (0.806),
  Isa 42:5 (0.779), Mark 10:6 (0.774), Gen 1:27 (0.769), Ps 95:5 (0.760) —
  the creation cluster.

## Phase 2 — interlinear_embeddings (Ge'ez + Greek complete; Hebrew = remaining tranche)

Unit = (lang, book, chapter, verse, position, surface, gloss) with the
composed text `"<surface> — <gloss>"`, embedded with bge-m3 via Ollama on
Lampy (script `/root/meta/embed_units.py`, resumable, batch-tuned).
Staging table `interlinear_unit_stage` holds all 328,968 units
(gz 21,743 + gr 136,610 + he 170,615 — Hebrew staged from PG directly).

Throughput (measured on Ge'ez units, direct Ollama /api/embed):
batch 32 → 8.61 units/s (first 200); batch 128 → **14.36 units/s**;
batch 256 → 12.47 units/s. Sustained rate over the full run at batch 128:
**11.4–11.9 units/s** (Greek units are longer than Ge'ez ones).

Run history, plainly: the first pass embedded 52,736 Greek units, then
died on an Ollama HTTP 400 at one batch (~75 min in). The runner was made
resilient (batch failure → per-unit fallback, failures logged, none
invented) and relaunched; the previously fatal batch passed with **zero
per-unit failures** (the 400 appears to have been transient), and the pass
completed: **136,610/136,610 Greek + 21,743/21,743 Ge'ez units stored,
0 failures**. (One operational note: a re-ship of the runner script
briefly landed as a 0-byte file on Lampy and two launches died silently
before that was caught; md5 verification is now part of the routine.)

**Hebrew tranche (not run in this pass):** 170,615 units staged and
ready in `interlinear_unit_stage`. At the sustained 11.5 units/s the
measured ETA is **≈ 4.1 hours** of the same unattended runner
(`python3 /root/meta/embed_units.py he --batch 128`).

### Greek bridge quality — a measured caveat
The gnts→gnt position bridge is exact where the two editions (SBLGNT vs
Robinson) tokenize identically, and drifts where they diverge. Measured:
of 136,661 position-bridged tokens, **76.6% have surface-identical
counterparts** (accent/case-normalized) — a lower bound on correct
alignment, since the editions also differ genuinely in wording. Drift is
real and demonstrable: at 1 Thess 3:2 (book 52) the glosses lag the
surfaces from position 11 on (e.g. ⸀ὑπὲρ carries 'you', which belongs to
ὑμᾶς); 3,268 of 7,925 touched verses (41.2%) agree at every position.
2,833 Greek units carry the gloss 'you' — a visible symptom class. The
identified repair is a true gnts↔gnt alignment (both editions carry
KJV-position alignments — `gnts_alignment` / `gnt_alignment` — from which
a token mapping can be composed); rebuilding the Greek tranche on it is
future work, not done here. Ge'ez and Hebrew units have no such issue
(Ge'ez glosses key on the token's own form; Hebrew renderings key on the
word's own alignment rows).

## Phase 3 — demonstrations

### Cross-language verse query (meta store)
Genesis 1:1's **Hebrew** vector queried against `meta_verse_embeddings`
(top 6; the first row is the verse's own meta vector, which contains the
Hebrew vector as a component):

| ref | n_lang | cos |
|---|---|---|
| Genesis 1:1 | 3 | 0.8918 |
| Genesis 2:4 | 3 | 0.7498 |
| Isaiah 42:5 | 3 | 0.6966 |
| Psalms 95:5 | 3 | 0.6931 |
| Genesis 1:27 | 3 | 0.6891 |
| Genesis 2:8 | 3 | 0.6802 |

A Hebrew-only query lands on the creation cluster through the shared
space — the meta index is genuinely cross-language for the 66-book
corpus.

Ge'ez 1M 1:1's meta vector, top 6 (all n_lang = 1, Ge'ez only — there are
no parallels to find; these are the verse's Ge'ez-internal neighbours,
identical to the Ge'ez store's own NN list):

| ref | cos |
|---|---|
| Meqabyan II 11:2 | 0.6989 |
| Meqabyan I 4:33 | 0.6984 |
| Meqabyan I 3:21 | 0.6777 |
| Meqabyan I 23:2 | 0.6728 |
| Meqabyan I 36:6 | 0.6616 |
| Meqabyan II 16:4 | 0.6607 |

### Negative control
Jeremiah 29:11's meta vector (chosen at random from the corpus) returns
Ezekiel 20:44 (0.775), Jeremiah 48:30 (0.756), Psalms 119:75 (0.746),
Psalms 119:52 (0.739), Jeremiah 39:18 (0.734), Jeremiah 24:7 (0.733) —
God's plans/knowledge/judgment themes, plausible for the verse, and **no
creation-cluster verses**. The control passes: the creation results
above are signal, not a generic attractor.

### Interlinear query
Unit text `ሀለወከ — you are` embedded fresh and queried against
`interlinear_embeddings` (top 12): the three stored ሀለወከ units at
cos 1.000 (93 7:11, 93 5:8, 94 16:1), then ሀሎከ 'you are' (0.904 ×2),
ሀለወክሙ 'you (pl.) are' (0.850 ×2), ሀለውውክሙ (0.824), ሀለዉክሙ (0.812),
ደለውከ 'you are worthy' (0.787), ሀለወ 'is' (0.778 ×2). All Ge'ez: the
paradigm of the verb 'to be' with exactly the right glosses — semantic
neighbours (same lemma family, person/number variants), not spelling
noise. The nearest **Greek** units for the same vector (top 8) sit lower
(0.749–0.763) and are dominated by units glossed 'you' — including the
genuine ἐστε ('you [are]', 0.753 ×3) alongside drift artefacts of the
kind flagged in the bridge caveat above (⸀ὑπὲρ 'you', γὰρ 'you').
Cross-language word-level proximity exists but is weaker than the
within-language signal, and on the Greek side it is partly carried by
the misaligned-gloss class. Stated plainly: verse-level cross-language
retrieval is strong; word-level cross-language retrieval is suggestive,
not yet trustworthy on the Greek side.

## Honest limits
- Meta vectors for 1-language verses are just that verse's own normalized
  vector; "meta" adds cross-language averaging only where ≥2 languages
  exist (20,960 verses have 3; none has 4 — Ge'ez never overlaps the
  66-book canon).
- Greek interlinear glosses inherit the position-bridge drift measured
  above (76.6% surface-agreement lower bound). Hebrew units are staged
  but unembedded (≈4.1 h at the measured rate).
- bge-m3's cross-language word-level margins are modest (0.75 vs a
  within-language 0.85–1.00 for true matches); treat interlinear NN
  results as leads, not alignments.

## Objects created (all new; nothing pre-existing modified)
- PG `meta_verse_embeddings` — 32,710 rows.
- PG `interlinear_unit_stage` — 328,968 units (gz 21,743 / gr 136,610 /
  he 170,615).
- PG `interlinear_embeddings` — 158,353 rows (gr 136,610 + gz 21,743);
  Hebrew pending the tranche above.
- Lampy `/root/meta/`: build_meta.py, embed_units.py, demo scripts,
  unit CSVs, run logs (embed_gzgr*.log), geez_refs.csv.

### Progress check (embedding-drain-watch, 2026-12-22 ~02:15–02:20 PT)

- Verse queues re-verified fully drained from source: pending 0/0/0
  (vectorizers 5/6/7), failed queues 0/0/0; stores at target — Hebrew
  23,213 / 23,213 / 22,893, Greek 29,084 / 29,084 / 28,786, YLT
  31,102 / 31,102 / 30,863 (rows / distinct verse_ids / distinct vectors);
  nomic archives intact (23,213 / 29,093 / 31,102); Ge'ez 1,404 / 1,404;
  `pgai-worker-bible` RUNNING (pid 84). (Same figures as the drain
  completion section in OTHER_LANGUAGES_EMBEDDING_2026-12-21.md — no
  duplicate report sent.)
- `meta_verse_embeddings`: 32,710 rows (unchanged, complete).
- `interlinear_embeddings`: **124,744 of 328,968** staged units embedded
  (Greek 123,648; Ge'ez 1,096; Hebrew 0) — up from 53,704 at the previous
  check. The gz+gr embed script (`/root/meta/embed_units.py gz gr
  --batch 128`, pid 3004345, launched 00:35) is RUNNING at ~11.7 units/s
  with ~33.6k units left in that tranche; the Hebrew tranche (170,615
  units) has not started yet.
- Continuation: the embedding-drain-watch cron is RETAINED as the
  verified continuation mechanism until the interlinear build completes
  (incl. the Hebrew tranche launch) or is handed off; it is not removed
  this run.

### Progress check (embedding-drain-watch, 2026-12-22 ~04:15 PT)

- Verse queues re-verified fully drained from source: pending 0/0/0
  (vectorizers 5/6/7), failed queues 0/0/0; stores at target — Hebrew
  23,213 / 23,213 / 22,893, Greek 29,084 / 29,084 / 28,786, YLT
  31,102 / 31,102 / 30,863 (rows / distinct verse_ids / distinct vectors);
  nomic archives intact (23,213 / 29,093 / 31,102); Ge'ez 1,404 / 1,404;
  `pgai-worker-bible` RUNNING (pid 84). No duplicate Bible-chat report —
  the drain completion was already reported in the earlier section.
- `meta_verse_embeddings`: 32,710 rows (unchanged, complete).
- `interlinear_embeddings`: **158,353 of 328,968** staged units embedded —
  the Ge'ez + Greek tranche is now COMPLETE (gz 21,743 / 21,743;
  gr 136,610 / 136,610), up from 124,744 at the 02:15 check. No embed
  process is currently running on Lampy.
- Hebrew tranche: 170,615 units remain staged in
  `interlinear_unit_stage` (lang=he), NOT launched. Its launch choice
  (with the 63-token top-up for the 51 fork forms) was put to Kit
  2026-12-22 ~03:09 PT and awaits his word — this run does not launch it
  unilaterally.
- Continuation: the embedding-drain-watch cron is RETAINED (not removed)
  until the Hebrew tranche is launched and completes, or Kit rules
  otherwise.

### Progress check (embedding-drain-watch, 2026-12-22 ~08:15 PT)

- Verse queues re-verified fully drained from source: pending 0/0/0
  (vectorizers 5/6/7), failed queues 0 total; `pgai-worker-bible`
  RUNNING (pid 88, uptime 1:34 at check — restarted since the pid-84
  era, healthy). No duplicate Bible-chat report.
- `meta_verse_embeddings`: 32,710 rows (unchanged, complete).
- `interlinear_embeddings`: **251,599 of 329,030** staged units embedded.
  The Hebrew tranche HAS been launched since the 04:15 check:
  `python3 embed_units.py he --batch 128` RUNNING on Lampy (pid 787,
  started 06:43), current segment at 60,800/140,407 units, 11.33
  units/s sustained, zero failure lines in the log. Hebrew embedded
  so far: 93,184 / 170,615; ~77,431 remain (≈1.9 h at the measured
  rate).
- Ge'ez top-up landed: stage and embedded both 21,805 (21,743 + 62 of
  the fork-form tokens); Greek complete at 136,610 / 136,610.
- Continuation: the embedding-drain-watch cron is RETAINED (not
  removed) until the Hebrew tranche completes and final verification
  + version-notes/push run, per its body.

### Progress check (embedding-drain-watch, 2026-12-22 ~10:15 PT)

- Verse queues re-verified fully drained from source (first query this run,
  served by lampy-ssh-mux): pending 0/0/0 (vectorizers 5/6/7), failed queues
  total 0; stores at target — Hebrew 23,213 / 23,213 / 22,893, Greek
  29,084 / 29,084 / 28,786, YLT 31,102 / 31,102 / 30,863
  (rows / distinct verse_ids / distinct vectors).
- `meta_verse_embeddings`: 32,710 rows (unchanged, complete).
- `interlinear_embeddings` now matches `interlinear_unit_stage` per
  language exactly: Greek 136,610 / 136,610, Ge'ez 21,805 / 21,805,
  Hebrew 170,615 / 170,615 — total 329,030 / 329,030. **The Hebrew
  tranche is COMPLETE** (up from 93,184 Hebrew at the 08:15 check).
- Remaining final steps NOT completed this run: the Lampy route died
  mid-verification (mux broken pipe, then "Connection closed by UNKNOWN
  port 65535", then Path C WSL WSAETIMEDOUT on spaced retries) before
  this run could re-confirm pgai-worker-bible status, the nomic archive
  counts, the Ge'ez distinct-vector count, that no embed process remains,
  and a Hebrew interlinear NN spot-check. Those counts were last verified
  at the 08:15 check (worker RUNNING pid 88; nomic 23,213 / 29,093 /
  31,102; Ge'ez 1,404 / 1,404).
- Per the watch body, a transient route outage stays silent: no Bible-chat
  report sent this run, no version-notes/push attempted.
- Continuation: the embedding-drain-watch cron is RETAINED (not removed)
  until the final verification above lands and the completion report +
  version-notes/push run.

### Final completion (embedding-drain-watch, 2026-12-22 ~12:15 PT)

- Verse queues re-verified fully drained from source: pending 0/0/0
  (vectorizers 5/6/7), failed queues total 0; stores at target —
  Hebrew 23,213 / 23,213 / 22,893, Greek 29,084 / 29,084 / 28,786,
  YLT 31,102 / 31,102 / 30,863 (rows / distinct verse_ids / distinct
  vectors). Nomic archives intact (23,213 / 29,093 / 31,102). Ge'ez
  store untouched: 1,404 / 1,404 / 1,404. `pgai-worker-bible` RUNNING
  (pid 92, uptime 0:52 at check). No embed process remains running.
- `meta_verse_embeddings`: 32,710 rows (complete).
- `interlinear_embeddings` now matches `interlinear_unit_stage` per
  language exactly: Greek 137,315 / 137,315, Ge'ez 21,805 / 21,805,
  Hebrew 170,615 / 170,615 — total **329,735 / 329,735, COMPLETE**.
  Note the Greek stage grew by 705 units since the 10:15 check
  (136,610 → 137,315; cause not verified by this run — the Greek
  bridge-repair lane was active today); whatever the current stage
  holds is fully embedded, stage = embedded per language.
- Hebrew interlinear NN spot-check: the Gen 1:1 first word
  בְּרֵאשִׁית — 'In' returns other bet-prefixed units glossed 'in'
  at cos 0.875–0.906 (בָרִאשֹׁנָה 0.9062, בְּרֹאשׁ 0.9000,
  בַּתַּרְשִׁישׁ 0.8958, בַּחֹשֶׁךְ 0.8773, בְּרִית 0.8753) — a
  plausible preposition/paradigm cluster.
- This completes the meta-embedding build as ordered: per-verse
  combined vectors (32,710) plus word-level interlinear embeddings
  (329,735 units) in the shared bge-m3 space, all pre-existing stores
  untouched. Version-notes entry v2026.12.22 added to the
  bible-platform repo. The embedding-drain-watch cron is removed
  with this run, its work complete.
