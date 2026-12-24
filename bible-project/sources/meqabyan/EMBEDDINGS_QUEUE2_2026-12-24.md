# Queue-2 embeddings — throttled build (2026-12-24)

Kit's orders: (1) 2026-12-24 ~00:11 PT — build the missing embeddings
for the admitted Queue-2 books "at say 50% to keep the load on the
processor down"; (2) ~00:23 PT — "The embeddings are probably going to
run for hours so let's set a timer instead of monitoring it": the run
was converted to fire-and-forget and this record is the handoff to a
timer check. All counts below were counted from PG in this run.

## Scope — verified from source, not assumed

SQLite corpus (`bible_v2.db`) content per admitted book, measured
before anything was built:

| books | content in corpus | embeddable? |
|---|---|---|
| 67–74, 75–79, 85, 86, 97, 98 | English only (`kjv_words`: KJVA / Box 1917 / James 1924 / Charles-era text); zero Hebrew, Greek, or Ge'ez tokens | **No — by design** |
| 91, 92 | Ge'ez + Charles English | Already embedded 2026-12-22 |
| **101 (4 Baruch)** | **Ge'ez only: 198 verses, 2,730 tokens, no English** | **Yes — the whole gap** |

The English-only exclusion is the recorded pipeline decision, not a
new one: the English verse store is YLT-only, and non-YLT English
(Charles for 91/92 in the 2026-12-22 build) is deliberately not
embedded — there is no principled slot for a second/third translation
in that store. The Queue-2 books' English is the same case. Verified
in PG at exit: meta rows for books 67–79/85/86/97/98 = **0**;
Hebrew/Greek/YLT stores hold **0** rows at verse_id ≥ 31312.

Book 101's embeddable population, from SQLite: 198 verses (all carry
tokens; verse texts = surfaces joined in position order, 0 empty) and
**1,770 interlinear units** (tokens whose form's gloss is non-NULL,
route ≠ 'unresolved', gloss_lang ≠ 'la' — the 91/92 population rule;
Latin-dump count in 101 measured 0).

## What was built (PG `bible` on Lampy, bge-m3, established pipeline)

1. **Ge'ez verse embeddings — COMPLETE.** `geez_verses_101.csv`
   (198 rows; md5 8467940f… local == in-distro) loaded into
   `public.geez_verses` in one collision-checked transaction
   (3,768 → **3,966**). Vectorizer id 4 drained on its own cycle
   (pending 198 → 148 → 98 → 48 → **0**, batches of 50;
   failed queue 0). Store: **198/198 for book 101**, 3,966 total,
   at exit.
2. **Meta rows — COMPLETE.** `/root/meta/build_meta_101.py`
   (the build_meta_9192.py additive pattern; build_meta.py itself is
   not additive and was not run): **198 rows** for book 101,
   single-language (the verse's own normalized Ge'ez vector — the
   Meqabyan/91/92 treatment). `meta_verse_embeddings` = **35,272**.
3. **Interlinear units — COMPLETE.** 1,770 units staged into
   `interlinear_unit_stage` (gz total 44,845 → 46,615,
   collision-checked) and embedded by the detached throttled runner:
   log's final line `DONE 1770 units, 0 failed, 368.5s total`
   (finished 2026-12-24 ~00:27 PT). Verified from PG after
   completion: book 101 = **1,770 / 1,770**; gz embedded total
   46,615 = gz stage total 46,615; no `embed_failures.log` exists
   (zero failures).

Working files: `~/workspace/meqabyan-gloss-work/queue2-embed/`
(CSVs, load SQL, both scripts); in-distro under `/root/meta/`
(geez_verses_101.csv, units_101.csv, embed_units_101.py,
build_meta_101.py, embed_gz_101.log).

## The detached job (fire-and-forget identity)

- **Process:** `python3 /root/meta/embed_units_101.py`, **PID 32779**,
  session leader (launched via `setsid nohup … < /dev/null`), so it
  survived SSH session end and this agent's exit. **It has since
  finished cleanly** (DONE line, ~00:27 PT); no process remains.
- **Log:** `/root/meta/embed_gz_101.log` — one progress line per
  batch of 32 (`N/1770 units, Ts elapsed, R units/s`), ending with
  `DONE 1770 units, 0 failed, …` on success. Failures, if any, go to
  `/root/meta/embed_failures.log` (per-unit fallback, none invented).
- **Resumable / idempotent:** the runner only processes staged units
  with no row in `interlinear_embeddings` (PK-checked,
  ON CONFLICT DO NOTHING). A relaunch after any death picks up exactly
  where it stopped.
- **Scope lock:** the script is hard-scoped to lang='gz' AND
  book_id=101 regardless of arguments.

## Throttle — mechanism and observed load

- **Mechanism:** every Ollama embed request from this runner carries
  `"options": {"num_thread": 4}` on an 8-core box — the inference
  server for this job is capped at half the cores — plus batch 32
  (the gentler of the two measured batch sizes in the 2026-12-21
  build: 8.61 u/s vs 14.36 at batch 128, before the thread cap).
- **Observed:** this job's llama-server instance sampled at
  **84–178% CPU** (cap 400% = 4 cores) — the cap held with margin.
  Runner throughput under contention: 0.71 u/s at first batch,
  rising to **2.60 u/s** by unit 704.
- **Honest system picture:** total box load during the run was NOT
  ~50% — two pre-existing llama-server processes from other lanes
  (PIDs 31399, 31853; ~19 and ~15 CPU-minutes banked before this job
  launched) were already consuming ~2–2.5 cores each and ~1 GB each,
  and the box was swapping (load avg peaked 13.5). That load is not
  this task's; this task's own share stayed under its cap throughout.
  Nothing belonging to another lane was touched.

## Thermal observations

- Watcher state (`/mnt/c/Lampy/tempwatch/state.json`, Windows-side
  publisher; in-distro agent `lampy-tempwatch-agent.sh`, RUNNING):
  **level 0 at every sample**. Agent thresholds as coded: level 1
  (≥85 °C sustained) stops the pgai workers; level 2 (≥90 °C) also
  stops Ollama; release at ≤74 °C. (The 82°/86° figures in the tasking
  brief do not match the deployed agent's code; the code is what
  runs.)
- Temps: 53.1 °C baseline → **67.1 °C peak** during the (brief,
  worker-driven) verse drain → 59.1 °C at exit. No faucet trip, no
  watcher fight; had a level tripped, the watcher would have stopped
  the pgai workers / Ollama and this runner would simply have failed
  its batches into the failure log and could be relaunched — it was
  never necessary.

## Timer check — exact commands

On Lampy (via `~/workspace/lampy-ssh2.sh '<cmd>'`):

```bash
# progress (single number that matters)
psql -h /tmp -U postgres -d bible -At -c \
 "select count(*) from interlinear_embeddings where lang='gz' and book_id=101"
# process alive?
pgrep -af embed_units_101.py
# log tail
tail -3 /root/meta/embed_gz_101.log
cat /mnt/c/Lampy/tempwatch/state.json
```

**COMPLETE** when all hold: count = **1770**; log's last line reads
`DONE 1770 units, 0 failed`; and the already-finished legs still read
198 — `geez_verses_embedding_store` for verse_id 41171–41368 = 198,
`meta_verse_embeddings` book_id=101 = 198, vectorizer 4 pending = 0.

**STALLED** when: the count is unchanged across two checks AND
`pgrep` finds no runner AND the log has no DONE line. Remedy
(idempotent relaunch, same throttle, same log):

```bash
cd /root/meta && setsid nohup python3 embed_units_101.py >> embed_gz_101.log 2>&1 < /dev/null &
```

**Still running** (count rising, or runner alive): do nothing.

## State at completion (verified from PG, 2026-12-24 ~00:28 PT)

| store | book 101 | total |
|---|---|---|
| geez_verses source | 198 / 198 | 3,966 |
| geez verse embedding store | **198 / 198 ✓** | 3,966 |
| meta_verse_embeddings | **198 / 198 ✓** | 35,272 |
| interlinear stage (gz) | 1,770 staged | 46,615 |
| interlinear embeddings (gz) | **1,770 / 1,770 ✓** | 46,615 |

Vectorizer 4 pending 0, failed 0. pgai-worker-bible never restarted;
no service touched. The timer check above now reads COMPLETE on
every criterion. **No work remains for the Queue-2 set — book 101
was the entire embeddable gap, and it is fully embedded.**
