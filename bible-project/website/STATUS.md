# Bible website — status

SDLC workflow: `bible-website` (saved workflow `~/.jarvis/workflows/bible-website.js`).
Spec (Kit, 2026-09-22): drop-down over each Hebrew word — KJV rendering, Young's rendering,
Other (user-defined, the academic pass). Browse book → chapter → verse → words.
Choosing word by word builds and saves his translation.

Corpus `bible.db` stays READ-ONLY. Website storage:
- `app.db`: `app_user`, `translation`, `other_option` (multi-value "Other" renderings).
- `user_data/translation_<id>.choices`: ONE BYTE PER WORD (264,217 bytes),
  byte at offset (word_id − 1). Byte = drop-down item number selected:
  0 = default (no choice); rest index into the word's drop-down list rebuilt
  identically as [KJV renderings | Young's-computed renderings | Other options].

## Log

- 2026-09-22 ~03:30 PT: project ordered ("let's build it"); SDLC invoked.
  Design phase: website ER diagram + system diagram drawn
  (`website/website_er.png`, `website/website_system.png`; builder `website_diagrams.py`).
- 2026-09-22 ~03:27 PT: YLT word alignment in progress (`build_ylt_align.py`):
  verse-by-verse, YLT tokens ↔ KJV tokens (monolingual Needleman-Wunsch),
  KJV → Hebrew via shared Strong's. Output `ylt_renderings(word_id, ylt_word, ylt_word_pos)`.
  COMPUTED best-effort, not a source alignment.
- Implementation / test / verify phases: not started.
- 2026-09-22 ~03:40 PT: YLT alignment COMPLETE (exit 0, 232s): 23,006 verses,
  598,514 YLT tokens, 215,533 mapped to Hebrew (36.0%); 262,062 Hebrew words,
  114,269 with >=1 YLT word (43.6%); 259,171 ylt_renderings rows.
  Coverage honest-measured (measure_ylt_coverage.py): per-book Hebrew-word hit
  26.8% (Joel) to 52.9% (Ezra); 56.8% of Hebrew words have no YLT rendering,
  59.2% of those unbridgeable (blank Strong's). 65.1% of hit words map to >1
  distinct YLT word. Spot-checks (Ex 20:2, Ps 23:1, Isa 53:5, Obad 1:1) show
  real errors (e.g. H3068 -> "from", H2637 -> "not"). COMPUTED, not authoritative.
- 2026-09-22 ~03:45 PT: lexicon.ylt_renderings_computed added
  (build_lexicon_ylt.py): 62,323/126,869 rows (49.1%), frequency-ordered,
  ' | '-separated, labeled computed.
- 2026-09-22 ~03:50 PT: website/schema.sql created (app_user, translation,
  translation_choice with chosen_source IN ('kjv','ylt','other'),
  UNIQUE(translation_id, word_id)).
- 2026-09-22 ~03:55 PT: Flask app built (website/app.py, port 5057): routes /,
  /book/<n>, /chapter/<n>/<c>, /verse/<n>/<c>/<v> (per-word KJV/Young's-computed/
  Other dropdown + save), POST /choice, /translations (create/select),
  /reading/<tid>/<n>/<c>/<v>, /export/<tid>, /word/<wid> (pointed/unpointed,
  letters, root code, Strong's, renderings, contexts, verses).
- 2026-09-22 ~04:00 PT: tested locally end-to-end: all routes 200; created
  translation, saved KJV + Other choices, verified persistence (2 checks),
  reading view composes, export downloads, word detail renders. Test data
  removed (app.db deleted; recreated on first run).
- 2026-09-22 ~03:45 PT (Kit's directive: "a byte per word"): choice storage
  redesigned from SQL rows to a flat index file — `user_data/translation_<id>.choices`,
  264,217 bytes, byte at offset (word_id − 1) = selected drop-down item number
  (0 = default; rest index into [KJV | Young's-computed | Other options]).
  `translation_choice` table replaced by `other_option` (multi-value Other
  renderings). ER + system diagrams redrawn (`website_diagrams.py`) showing the
  byte file. Retested end-to-end: byte file correct on disk, other_option row
  saved, verse/reading/export all resolve bytes correctly. Test data removed.

## 2026-09-22 ~04:10 PT — GitHub push recovered (59854d4)
- Push had been failing: the cleanup commit accidentally staged bible.db (175MB)
  and four bible.db.bak-* files (76-162MB) via `git add -A` after an earlier
  `.gitignore` overwrite dropped the `*.db` rule. GitHub rejects files >100MB.
- Fixed: removed all five from the commit, restored the merged `.gitignore`
  (`*.db`, `*.bak*`, `worker-out/`, `website/venv/`, `website/app.db`,
  `website/user_data/`, `__pycache__/`, `*.pyc`).
- Also folded in the Unlicense (public domain dedication) commit.
- Recommitted as ONE commit on top of public 3925d68 (no history rewrite):
  `59854d4 Byte-per-word choice index + venv removed from repo + Unlicense`.
- Remote master verified at 59854d4: no website/venv, no bible.db or .bak files,
  LICENSE + byte-design app/diagrams/docs all present.
- Note: website/venv blobs remain inside the earlier public 3925d68 snapshot
  (deleted at tip). Full history purge would need a force-push; parked unless
  Kit wants it.

## 2026-09-22 ~04:20 PT — Diagrams as text (Mermaid sources)
- Kit sent a link to the "text to UML tools" list (diagrams-as-code).
- Added `website/website_er.mmd` (erDiagram: app.db + choice files) and
  `website/website_system.mmd` (flowchart: browser -> Flask -> three stores),
  faithful to the matplotlib PNG/SVG versions.
- README.md now embeds both as ```mermaid fences (rendered live on GitHub)
  via a Diagrams section; the .mmd files are the text sources and a small
  injector keeps the README copies in sync.
- PNG/SVG outputs kept as-is.
- Render validation 2026-09-22 ~03:58 PT: both .mmd files render clean via
  mermaid-cli (first attempt needed a --no-sandbox puppeteer config since the
  sandbox runs as root). ER diagram visually inspected; system diagram SVG
  node/edge/label text inspected. GitHub will render the README embeds live.

## 2026-09-22 ~04:20 PT — Diagrams as text (Mermaid sources)
- Kit sent a link to the "text to UML tools" list (diagrams-as-code).
- Added `website/website_er.mmd` (erDiagram: app.db + choice files) and
  `website/website_system.mmd` (flowchart: browser -> Flask -> three stores),
  faithful to the matplotlib PNG/SVG versions.
- README.md now embeds both as ```mermaid fences (rendered live on GitHub)
  via a Diagrams section; the .mmd files are the text sources and a small
  injector keeps the README copies in sync.
- PNG/SVG outputs kept as-is.
- Render validation 2026-09-22 ~03:58 PT: both .mmd files render clean via
  mermaid-cli (first attempt needed a --no-sandbox puppeteer config since the
  sandbox runs as root). ER diagram visually inspected; system diagram SVG
  node/edge/label text inspected. GitHub will render the README embeds live.

## 2026-09-24 — U-1 alignment improvement (re-measured)
- Gold set `eval/ylt_gold.tsv`: 30 hand-aligned verses (Gen 1:1–12, Ps 23:1–6,
  Isa 53:1–12), 335 Hebrew words, 770 expected pairs; validated 0 errors.
- `build_ylt_align.py --eval`: baseline precision 0.6911 / recall 0.4766;
  anchored bridge precision 0.7941 / recall 0.4506; propagated variant tied
  (0.7941 / 0.4506) with zero propagated predictions on the gold set.
- Winner re-run over all 23,006 verses (exit 0): 337,601 `ylt_renderings` rows;
  propagation fired 0 times corpus-wide, so every row is labeled `bridged`
  (the shipped table is the anchored bridge).
- H3068 divine-name check on the gold set: 0 drift pairs under the anchored
  bridge (baseline: 1). Misses remain (recall gaps, not mis-maps).
- Honest re-measurement (`measure_ylt_coverage.py`): 325,284/575,877 YLT tokens
  mapped (56.4850%); 171,065/252,495 Hebrew words hit (67.7499%); per-book hit
  41.25% (Psalms) – 77.81% (Ezra); 81,430 misses, 5,718 = 7.0220% unbridgeable
  by Strong's; 60.6875% of hit words map to >1 distinct YLT word.
- `lexicon.ylt_renderings_computed` rebuilt via build_roots3.py →
  build_lexicon.py → build_lexicon_ylt.py: 95,967/126,869 rows (75.6426%).
- Website label "Young's (computed)" unchanged (drop-down + word detail page).
  Corpus stays READ-ONLY. Status: COMPUTED best-effort, NOT authoritative.

## 2026-09-25 — U-7 affix display normalization (closed)
- `normalize_affixes.py` (new, in project root): maps English affix glosses to
  Hebrew letters into NEW display columns `prefix1_disp`/`prefix2_disp`/
  `prefix3_disp`/`suffix1_disp`/`suffix2_disp` on `words` (ALTER TABLE + UPDATE;
  raw columns never overwritten). Backup `bible.db.bak-20260925-u7` (264,217 rows).
- 113,423 gloss occurrences normalized across 107,922/264,217 word rows:
  and,but→ו 51,210; to,for→ל 19,404; The,?→ה 16,454; in,with,by→ב 15,299;
  from→מ 6,346; as,like→כ 2,945; the,?→ה 1,633; that,which,who,whom→ש 132.
  'The, ?'/'the, ?'→ה resolved per-row (18,087/18,087 have ה at the expected
  position). Already-Hebrew values (maqqef-joined את-ה, כל-ה, …) pass through;
  suffix1/suffix2 held no English values.
- Verification (`verify_u7.py`, run log + mapping table kept in the workflow
  work dir): disp prefix chain is a literal prefix of word_unpointed
  113,671/113,673; disp suffix chain a literal suffix 44,274/44,276; zero
  Latin-looking values in disp columns; DISTINCT root_code 126,869 before and
  after; raw affix columns byte-identical to the backup. The 4 positional misses
  are pre-existing raw-parse quirks faithfully mirrored in disp (2× עד-למרחוק
  raw prefix1='from'; תיראומ raw suffix1='נ' vs ם ending; בתוכ-העמ raw
  suffix1='י' vs עמ ending) — display layer does not rewrite the parse.
- `bible.db` stays read-only for the website (contract unchanged).
- Follow-up (not done): word-detail template should read the `*_disp` columns
  — one-line template change.

## 2026-09-26 — U-8: KJV maqqef-component repair
- `kjv_renderings` gained a `method` column: `'direct'` for the 624,748
  original rows, `'maqqef-component'` for 2,281 new rows covering 810
  maqqef-split Hebrew words (KJV tokens matched via the OSHB-split
  sub-token Strong's). Words with ≥1 KJV rendering: 204,701 → 205,511
  (77.4746% → 77.7811%).
- Website impact: none needed — verse/word pages read `kjv_word` only;
  `lexicon.kjv_renderings` updated for the 712 affected root_vowel
  entries (687 went from empty to filled). `bible.db` stays read-only
  for the website (contract unchanged). Backup
  `bible.db.bak-20260926-u8-pre` kept.

## 2026-09-27 — U-9: KJV versification-offset repair
- 209 Hebrew references had zero same-reference `kjv_words` rows (MT-vs-KJV
  versification offsets, e.g. Gen 32:33 = KJV 32:32, Ex 7:26-29 = KJV 8:1-4,
  Joel 4 = KJV 3) — the U-8 diagnosis bucket (c). A verified 206-row
  verse-remap (`u9_verse_remap.tsv`, sequence-aware per-book alignment with
  Strong's-overlap gates and full-text adjudication of all 19 low-overlap
  picks) paired the 2,106 affected Strong's-carrying words against the remap
  target verse using the assembler's exact Strong's-sharing logic.
- 4,921 new `kjv_renderings` rows carry `method='verse-remap'` (existing rows
  never modified/deleted; all 569,740 pre-existing triples preserved). 1,801
  words repaired; 207,312/264,217 (78.4628%) now have a KJV rendering
  (was 205,511, 77.7811%). `lexicon.kjv_renderings` refreshed for 1,283
  affected cells. All 4,921 rows mechanically re-checked for Strong's
  sharing (bad=0). Limits: 305 words got no rendering (Strong's on no KJV
  word in target — same tagger-mismatch class as U-8's 45,582); three
  no-Strong's anomalous verses (Josh 4:32, Ruth 8:18, 2 Chr 36:32) left
  unrepaired by design.
- `bible.db` stays read-only for the website (contract unchanged); backup
  `bible.db.bak-20260927-u9-pre` kept.

## 2026-09-28 — U-7 follow-up: affix display row on word-detail page
- The website `/word/<wid>` page had no affix display; it now shows an
  "Affixes" row reading the normalized U-7 `*_disp` columns on `words`
  (`prefix1_disp`..`prefix3_disp`, `suffix1_disp`..`suffix2_disp`).
- Format: `prefix: <hebrew letters> / suffix: <hebrew letters>`, empty
  slots omitted, `(none)` when all five disp columns are empty. Raw
  affix columns (`prefix1` holding "and, but" etc.) are untouched and
  never displayed.
- Website impact: `website/app.py` `word_detail` only; no DB schema
  change, no writes — `bible.db` stays read-only for the website
  (contract unchanged).
- Verified live (port 5057): word 6 (raw prefix1='and, but') shows
  `prefix: ו` with no English gloss leak; word 2 (all disp empty) shows
  `(none)`; /word/6, /word/2, /verse/1/1/1, / all return 200.
  `bible.db` byte-identical afterward (md5
  9570752fc6f83b44dc5865923207fa73).

## 2026-09-28 — v2 normalization + laptop staging (proving ground)

- Kit: "the Bible project database is nowhere near normalized — it is glorified spreadsheet at this point." He authorized building a normalized replacement from the existing diagrams, with the laptop deploy as the proving ground. He had not yet reviewed/approved the specific schema at this point in the day — approved later 2026-09-28 ("the schema looks great"); see the live-cutover entry below.
- `schema_v2.sql` + `migrate_v2.py` → `bible_v2.db` (264,217 words, 66.9 s): lexicon blobs → 4 ordered child tables; morphology → `morph_patterns`/`morph_segments`; Strong's composites → `strongs` + `strongs_components` (reconstruction assertion 1,865/1,865); Strong's source → entity; `*_disp` → `root_form`; `verses(verse_id)` entity. `v_words` compat view 0 differing rows; 0 FK violations; lexicon round-trips 0 mismatches.
- `website/app_v2.py` (env: APP_DB, BIBLE_DB, USER_DIR, PORT, SCRIPT_NAME): 13/13 routes byte-identical to v1 locally; Python 3.10 f-string fixes for the laptop.
- Laptop staging (`/opt/bible`): `bible_v2.db` bit-identical (SHA-256 `4cacd562…e579e282`); supervisord `bible-v2` on 127.0.0.1:5058; Apache `/bible-v2` before `/bible`; separate app DB + choice dir. Verified: 13/13 internal 200s, 7/7 in-distro proxy 200s, live `/bible` regression 200s, full write path + cleanup. Distro rebooted ~1 h later; both programs self-recovered, health re-verified. Direct external access from this VM not reachable — no external claim. Live `app.py` + v1 `bible.db` untouched at that point (pre-cutover state).

## 2026-09-28 — live cutover (evening, ~17:15 PDT)

- Kit: "go live with it both on github and on the laptop." Cutover DONE.
- Laptop (`/opt/bible`): fresh pre-change backups in `backups/pre-cutover-2026-09-28/` (`bible.db` hash-verified, `app.db`, `app.py`, supervisor + Apache confs) + `ROLLBACK.txt`. Final `bible_v2.db` (384 MB) shipped gzipped (124 MB), unpacked and hash-verified bit-identical, moved in atomically; `app_v2.py` was already bit-identical.
- Supervisor `[program:bible]` now runs `app_v2.py` on port 5057 with `BIBLE_DB=/opt/bible/bible_v2.db`, `APP_DB=/opt/bible/website/app.db` (live user data; 0 translations at cutover), `SCRIPT_NAME=/bible`; Apache `/bible`→5057 unchanged.
- Verified: `/bible` + direct 5057 return 200; word/book/verse pages 200; live DB counts match local (words 264,217; alignment 836,290; word_variants 528,565; morph_variants 28; ATr words 171); corrected word page 150820 renders ATr. Both services RUNNING.

## 2026-09-29 — anomaly resolutions applied to words.unpointed/letters

- The 129 OSHB-verified anomaly resolutions (`anomaly_resolutions.json`) are now
  applied to the primary `words` columns in `bible_v2.db`: 128/128 high-confidence
  words carry their resolved `unpointed`/`letters` (e.g. word 51400 `לכ-` →
  `לכ-לכה-נא`; word 84702 `ככ` → `בני`); the 1 medium-confidence record (word
  104753) stays variants-only by design.
- Root numbering re-derived for the 127 affected words (62 new roots appended,
  e.g. `לכ-לכה-נא`; wrong-row-data words merged into existing roots like `בני`,
  `אלי`, `צבאות`); lexicon cells rebuilt for the 235 touched root_vowel groups.
  77 corrupt old roots (incl. `קק`) now sit at word_count 0, kept for numbering
  stability. All other tables byte-identical to the pre-change backup
  (`bible_v2.db.bak-20260929-anom`, kept).
- Website impact: none code-wise — `/word/<wid>` pages now display the corrected
  forms (verified 200 + corrected render on 6 sampled pages, incl. 51400 and
  84702); `bible_v2.db` still opened read-only (`mode=ro`, contract unchanged).
  YLT 'computed' honesty labels unchanged.
- New `bible_v2.db` SHA-256 `172fc313…6eb98bad` (was `0eaaf38f…b03ff`).

## 2026-09-30 — anomaly-fix DB shipped to laptop (deploy, ~06:00 PDT)

- Kit authorized shipping the anomaly-corrected `bible_v2.db` to the live laptop.
- Pre-change backup: `/opt/bible/backups/pre-anomaly-ship-2026-09-30/bible_v2.db.pre-anomaly-0eaaf38f` (hash-verified `0eaaf38f…b03ff`).
- Shipped gzipped (124,408,055 bytes, byte count verified), unpacked on the laptop, SHA-256 verified `172fc313…6eb98bad` (bit-identical to the repo copy), moved into `/opt/bible/bible_v2.db` atomically.
- Supervisor `bible` + `bible-v2` stopped before the move, restarted after (restart also clears the app's process-global lexicon cache, which is keyed by DB path).
- Verified live: both programs RUNNING; 127.0.0.1:5057 and :5058 return 200; 264,217 words; `/word/51400` renders corrected `לכ-לכה-נא`; 0 FK violations.
- Rollback: copy the pre-anomaly backup back to `/opt/bible/bible_v2.db` + restart both programs.

## 2026-10-15 — KQ-NO-WORD-91: Kethiv/Qere NO_WORD recovery

- `build_variants_kq.py` (only file changed) gained a verse-local
  skeleton-search fallback: for aligner-unmapped ketivs, the verse's
  unclaimed corpus words are searched for the ketiv's folded consonant
  skeleton as a whole unpointed value or one maqqef-split part; only a
  unique candidate passing the existing alignment guard is accepted —
  the guard was not loosened. Jer 28:1 (verse_id 19780, zero corpus
  words — versification issue) is skipped explicitly.
- Measured result (trial run on a copy, then live; backup
  `bible_v2.db.bak-20261015-kq-recovery`, SHA-256 `b5e517c4…d132d`):
  1,204 pairs inserted, 77 recovered by the fallback, 14 remaining
  NO_WORD, 23 ketiv_no_qere, 27 skipped_alignment_unverified (unchanged —
  zero new guard failures).
- Verified exactly: `word_variants` GROUP BY gives spelling 528,565
  (unchanged) and textual MT qere 1,204 (= 1,127 + 77), total 529,769;
  K/Q coverage 1,204/1,268 = 94.95% (was 88.88%); `PRAGMA
  foreign_key_check` = 0 rows; all 77/77 recovered pairs spot-checked
  against the OSHB XML pointed ketiv/qere text (0 old rows lost, 0
  failures); idempotence confirmed — second live run reproduced the
  same counts with a byte-identical `word_variants` content hash
  `34cb7d9d…fbab4` (all columns except `created_at`).
- Full record: `NOTATION_LEDGER.md` §10 and
  `worker-out/kq-audit/KQ_RECOVERY_2026-10-15.md`. Committed locally
  only — GitHub push held for the Sunday weekly push.

## 2026-10-16 — STRONGS-BLANK-6008: blank-Strong's fill (U-10)

- Diagnosis (`diagnose_strongs_blank.py`, read-only, crosswalk `align_verse`
  re-run on current text) partitioned all 6,008 blank-Strong's words:
  1,534 fillable from unique OSHB evidence (16 exact, 1,515 maqqef-split
  sole-numbered-component, 3 fallback/unique-skeleton); 4,474 documented
  remainder (4,280 OSHB letter-lemma preposition+suffix rows with no
  Strong's number in OSHB, 135 ambiguous multi-numbered splits, 59 no
  usable counterpart) — never guessed.
- Repair + conversion (slice-tested on a copy; backup
  `bible_v2.db.bak-20261016-strongs-pre`): Strong's coverage
  258,209/264,217 = 97.7261% → 259,743/264,217 = 98.3067%; KJV coverage
  207,312 = 78.4628% → 208,380 = 78.8670% (+3,330 rows,
  `method='strongs-fill'`; 466 filled words match no KJV token in-verse —
  tagger-mismatch class). Lexicon KJV groups rewritten for 944 groups
  (942 empty→filled).
- Verified (`verify_strongs_blank.py`, exit 0): all pre-existing
  (word_id, strongs) pairs byte-identical; all 631,950 pre-existing
  kjv_renderings rows preserved; 0 collisions; FK check 0 rows; 15/15
  spot-checks against OSHB XML pointed text.
- YLT bridge NOT re-run: `ylt_renderings` unchanged (171,065 distinct
  words); 'computed' honesty labels unchanged. Website still opens the DB
  read-only. Local only — no laptop ship, no push.

## 2026-10-17 — YLT-BRIDGE-RERUN-AFTER-U10: anchored YLT bridge re-run aborted at gate

- Item: re-run the anchored YLT bridge on `bible_v2.db` after the U-10
  Strong's fill (1,534 words no longer blank). Baseline measured on
  `bible_v2.db`: 337,601 `ylt_renderings` rows, 171,065 distinct Hebrew
  words hit; backup `bible_v2.db.bak-ylt-rerun-pre` written and verified
  md5-identical to the live DB after the abort
  (`7eed0ef3449a641a38864a94d1815b06` both).
- `build_ylt_align.py` ported to the v2 schema (TEMP-view `load_data`
  exposing the v1 column shape over `verse_id`/`verses` joins, `--db`
  flag, v2 write path preserving the `schema_v2` `ylt_renderings` table);
  the anchored Needleman-Wunsch algorithm/parameters are verbatim.
- Gate eval on `eval/ylt_gold.tsv` (30 verses, 335 words, 770 pairs)
  against `bible_v2.db`: anchored precision 0.7923 (tp 351 / pred 443),
  recall 0.4558 — below the required >= 0.7941 as first recorded
  (the abort entry's "v1: 351/442, one extra predicted pair" framing is
  superseded by the pair-by-pair re-eval: v1 was 347/437; v2 gained
  4 true pairs, lost none, +3 false pairs, −1 old false pair).
  H3068 drift for anchored = 0.
- At the gate, the trial run, real re-run, and lexicon rebuild were
  initially NOT performed. **Resolution (2026-10-17): Kit ruled to
  accept 0.7923 as the new v2 baseline.** The anchored re-run was then
  applied to `bible_v2.db` (`ylt_renderings` 337,601 -> 339,153 rows,
  distinct words hit 171,065 -> 171,911), `lexicon_ylt_rendering` was
  rebuilt from the new table, and both tables were synced to the
  website PostgreSQL DB. YLT data and 'computed' labels otherwise
  unchanged in kind — still COMPUTED best-effort, NOT authoritative.
  Committed locally only — GitHub push held for the Sunday weekly push.

## 2026-11-04 — SBL-BRIDGE: SBLGNT variant alignment bridge built (SQLite; PG load pending)

- Item: step 2 of Kit's commissioned variant-bridges sequence (after the
  Byzantine bridge, 2026-11-03). `build_gnts_bridge.py` mirrors the
  Byzantine bridge with the plan's SBL scorer — accent-stripped form
  equality 2.0, then lemma/gloss-token overlap 1.0 from `lxx_words`
  glosses; the Byzantine Strong's scorer was NOT reused (SBLGNT carries
  no Strong's). Phrase inheritance from the TR bridge plus a
  gloss-token residue pass; honest gaps left unphrased.
- Wrote `gnts_alignment` 191,378 rows and `gnts_ylt_renderings` 135,971
  rows (label `ylt-bridge-sbl`) in `bible_v2.db`; backup
  `bible_v2.db.bak-gnts-bridge-pre` taken, trial run on a DB copy first
  with live output identical. TR/Byz tables untouched (12 pre-existing
  tables hash-identical before/after; `quick_check` ok).
- Gates PASS: same-verse self-consistency 41,441/41,441 = 100% over all
  2,718 SBL 'same' verses (target >= 99%); silver agreement on variant
  verses 71,125/71,972 = 98.82% vs the 0.7923 floor (graded
  136,834/143,944). Hand gold read against the Greek: 1 John 5:7-8
  correct (Comma absent), Matt 17:21 / John 5:4 / Acts 8:37 absent in
  SBL -> zero rows, Mark 16:19-20 correct, Rev 22:19 'tree' (xylou)
  honestly unphrased rather than inheriting 'book'.
- Coverage: KJV phrases for 126,556/137,554 SBL words = 92.0%;
  computed-Young's for 101,981 = 74.1% (Byzantine reference 94.7% /
  75.9%). YLT remains COMPUTED best-effort; honesty labels unchanged.
- FK disclosure: `PRAGMA foreign_key_check` is 176,042 rows before AND
  after — all pre-existing `kjv_words` rows (NT G-Strong's absent from
  the H-only strongs table); the new tables declare no FKs (same as
  `gntb_*`) and add 0.
- Sync plumbing done: `export_sync_gnt.py` extended with both bridge
  pairs, `load_sync_gnt.py` gained DDL + replace jobs, companion loader
  `load_gnts_bridge.py` written, CSVs exported with counts == SQLite
  (191,378 / 135,971). The PostgreSQL load itself has NOT run — PG lives
  on the laptop and the standing rule bars a laptop ship without Kit's
  authorization; PG counts are the one remaining step.
- Committed locally only — GitHub push held for the Sunday weekly push.

## 2026-11-24 — LXX-REALIGN-R2: LXX crosswalk content realignment round 2 (SQLite; PG ship pending)

- Pass 1 (2026-11-22, recorded retroactively — it was in the DB but
  undocumented): +30 `content-v2` pairings (Ps 9, Jer 13, Prov 8).
- Pass 2 (2026-11-24): builder guard fixed (existing `content-v2`
  pairs treated as already-paired instead of aborting); 113 residual
  proposals regenerated and ALL hand-read against the Hebrew and
  Greek texts — 109 rejected and banned with reasons in
  `lxx_realign_exclusions.json`, 4 accepted (Jer 49:32→30:27,
  50:44→27:44, 51:38→28:38, 51:55→28:55), trial-applied on a copy
  first, then insert-only to `bible_v2.db`.
- Crosswalk now 24,858 rows (numbering-v1 24,273 + content-v1 551 +
  content-v2 34). Cumulative paired shares: Ps 415/787 MT, 415/792
  LXX; Jer 56/245 MT, 56/177 LXX; Prov 114/162 MT, 114/138 LXX.
  Final residual: Ps 372/377, Jer 189/121, Prov 48/24 (documented
  remainder; consumed-counterpart report refreshed, 452 rows).
- Verified: SQL EXCEPT identity both ways for all other tables vs
  the pre-pass backup; exactly the 4 new rows added; 0 banned pairs;
  `PRAGMA quick_check` ok. Local DB only — no laptop/PostgreSQL ship
  and no GitHub push (Kit's separate authorization). YLT 'computed'
  honesty labels unchanged; website still opens the DB read-only.

## 2026-11-05 — YLT-REPAIR-R2: gold expansion + span-boundary prototype (gate pass on a copy; NOT applied)

- Gold set `eval/ylt_gold.tsv` expanded 30 → 42 verses (335 → 438 words,
  770 → 991 pairs) with 12 hand-aligned verses from 8 further books
  (Ex 20:2, 20:3, 3:14; Deut 6:4–5; Prov 3:5–6; Eccl 1:2; Song 8:6;
  Amos 5:24; Hab 2:4; Mic 6:8), validated against `bible_v2.db` to
  0 integrity errors (4 round-1 `strongs` cells updated to post-U-10 DB
  values; no alignment positions changed).
- Re-census of the shipped `ylt_renderings` on the expanded gold:
  precision 0.7873 (tp 507/644), recall 0.5116 (507/991), H3068 drift 0;
  the round-1 subset reproduces 0.7984 / 0.5039 exactly. False-negative
  words 281: span-boundary 255 (largest class), displaced 23,
  unbridgeable (blank Strong's) 3.
- New prototype `ylt_span_repair_proto.py` (insert-only, never steals a
  held token, H3068 guard retained): SB1, SB2 and loose SB3 FAILED the
  precision gate and were dropped/recorded, as R3 was in round 1.
  Winning combo SB4 (verb auxiliary capture) + SB3s (strict
  evidence-gated gap claiming) GATE-PASS on both gate halves — expanded:
  P 0.7873 → 0.7917, R 0.5116 → 0.5368, drift 0; round-1 subset:
  P 0.7984 → 0.8023, R 0.5039 → 0.5325, drift 0.
- Trial run on a DB COPY only (backup taken first; copy scores read back
  from its own table reproduce the prototype exactly): +12,263 rows →
  370,654; distinct Hebrew words hit 176,470 → 177,498 / 262,062
  (67.34% → 67.73%); YLT token positions covered 345,979 → 358,242 /
  602,067 (57.47% → 59.50%). `lexicon_ylt_rendering` not rebuilt
  (98,090 groups / 234,091 rows, unchanged).
- Live DB NOT changed (md5 `9287ff0ab30161de93e5e13cbb12a49d` before and
  after), no laptop/PostgreSQL ship. Shipped table stands at 358,391
  rows / 176,470 hit / 345,979 positions. Corpus-wide application of
  SB4+SB3s awaits Kit's ruling. YLT remains COMPUTED best-effort, NOT
  authoritative; 'computed' labels unchanged; website still opens the
  DB read-only.

## 2026-12-01 — SPLIT-MULTI-KJV-CONVERSION: KJV follow-through for the 135 split_multi_strongs words

- Gap (verified live on `bible_v2.db`): the §12 split_multi_strongs ruling
  filled composite Strong's (e.g. `H3605,H834`, source `oshb-split`) for
  135 maqqef-chain words, but no KJV conversion ever ran for them — all
  135/135 had zero `kjv_renderings` rows and zero `ylt_renderings` rows.
- Conversion (`convert_split_multi_kjv.py`, modeled on
  `convert_strongs_fill_kjv.py` with one deliberate change: COMPONENT-WISE
  matching — any ordered component of the composite appearing in the
  normalized Strong's set of a `kjv_words` row in the same verse; the
  U-10 whole-string test can never fire on a composite). Dry-run
  reproduced the read-only probe exactly (59/135 repaired, +188 rows,
  76 no-match) before any write; slice-tested `--limit 20` on a DB copy;
  backup `bible_v2.db.bak-splitmulti-kjv-pre`.
- Applied: +188 `kjv_renderings` rows, `method='split-multi'`, 0
  collisions, 0 new `strongs` entities. Lexicon
  (`repair_split_multi_lexicon.py`, `build_lexicon.py` cell computation,
  procedure pre-proven on 300/300 unaffected groups): 58 affected groups
  rewritten, all empty→filled (186 `lexicon_kjv_rendering` rows); groups
  with ≥1 KJV rendering 113,529 → 113,587 of 126,966.
- Verified (`verify_split_multi_kjv.py`, exit 0, ALL PASS): all 635,280
  pre-existing `kjv_renderings` triples preserved (multiset; new total
  635,468); every new row re-checked for component Strong's-sharing
  (bad=0) and equal to an independent re-derivation (188 = 188); all
  other tables hash-identical to the backup; `quick_check` ok;
  `foreign_key_check` unchanged (176,042 pre-existing `kjv_words` rows,
  0 new); 15/15 spot-checks against the CrossWire KJV+Strong's source
  text as ingested in `kjv_words`.
- Coverage: KJV 208,380/264,217 = 78.8670% → **208,439/264,217 =
  78.8893%** (of Strong's-carrying words 208,439/259,896 = 80.2009%).
  Remaining 76 words documented unrepairable — their components appear
  on no KJV word in the verse (KJV-tagger-mismatch class, as U-8/U-10);
  never guessed.
- YLT bridge NOT re-run (separate gated step): `ylt_renderings`
  unchanged; 'computed' honesty labels unchanged. Website still opens
  the DB read-only. Local only — no laptop/PostgreSQL ship, no push.

## 2026-12-02 — SPLIT-MULTI-YLT-CONVERSION: ABORTED AT GATE (no DB change)

- Gap re-verified live on `bible_v2.db`: all 135/135 split-multi
  composite Strong's words still have zero `ylt_renderings` rows;
  totals unchanged at 357,574 rows / 176,470 distinct Hebrew words hit
  / 346,020 distinct bridged YLT token positions.
- Backup `bible_v2.db.bak-splitmulti-ylt-pre` written and md5-verified
  identical to the live DB (re-verified after the abort; DB unchanged).
- Gate (`build_ylt_align.py --eval` on `eval/ylt_gold.tsv`, now expanded
  to 42 verses / 438 words / 991 pairs): anchored precision **0.7810**
  (460/589), recall 0.4642, H3068 drift 0 — precision is below the
  required >= 0.7923 Kit-accepted v2 baseline, so the conversion was
  NOT run (no converter write, no lexicon rebuild, R2/R3 not re-applied).
- Status: RULED 2026-12-04 (Kit): the gate is lifted — anchored
  precision 0.7810 on the expanded gold set stands as the accepted
  measurement for this conversion, and the split-multi YLT conversion
  for the 135 words is to proceed and finish on the daily workflow's
  next run. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged; website still opens the DB read-only.
  Local only — no laptop/PostgreSQL ship, no push.

## 2026-12-04 — SPLIT-MULTI-YLT-CONVERSION: EXECUTED (gate lifted by Kit's ruling)

- Converter `convert_split_multi_ylt.py` written on the established
  pattern: anchored-bridge machinery of `build_ylt_align.py` restricted
  to the 135 composite words, component-wise matching, insert-only,
  never steal a held YLT token position, H3068 guard retained, new rows
  labeled 'bridged'. Fresh backup
  `bible_v2.db.bak-splitmulti-ylt-2026-12-04-pre` md5-verified identical
  to live. Dry-run + slice test (`--limit 20`) + full run on a DB copy
  first — copy verified ALL PASS before the live run; live stats
  identical. R2/R3 NOT re-applied; gold-set gate NOT re-run (0.7810 is
  the accepted measurement of record).
- Result: **40/135 words repaired, +84 `ylt_renderings` rows** (99
  candidates; 15 withheld because their YLT token position was already
  held). Remaining 95 words are the documented tagger-mismatch
  remainder — no component maps in-verse to an unheld YLT token
  position; never guessed.
- Lexicon: `lexicon_ylt_rendering` rebuilt for the 40 affected groups
  only (`rebuild_lexicon_ylt_v2.py` procedure, first proven to
  reproduce the stored table 98,090/98,090 groups exactly); groups with
  ≥1 YLT rendering 98,090 → 98,130.
- Verification (`verify_split_multi_ylt.py`, ALL PASS): all 357,574
  pre-existing rows preserved as a multiset; new rows equal an
  independent anchored-bridge re-derivation (84 = 84); all other tables
  hash-identical to the backup; `PRAGMA quick_check` ok;
  `foreign_key_check` on touched tables 0 rows.
- Coverage (honest re-measurement): `ylt_renderings` 357,574 →
  **357,658 rows**; distinct Hebrew words hit 176,470 → **176,510 /
  264,217 = 66.8049%**; distinct bridged YLT token positions 346,020 →
  **346,104**. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged; website still opens the DB read-only.
  Local only — no laptop/PostgreSQL ship, no push.

## 2026-12-05 — U-11: YLT alignment recall pass (EXECUTED AND CLOSED)

- Bridged previously uncovered Hebrew words by matching still-unclaimed
  in-verse YLT tokens against Strong's/BDB gloss headwords and KJV
  rendering stems (`build_ylt_recall_pass.py`): one-to-one only,
  relative-position window cap 0.20, H3068 guard retained, never steals
  a held token position; blank-Strong's words attempted only via KJV
  stem evidence; new rows labeled `gloss-bridge`.
- Fresh backup `bible_v2.db.bak-u11-pre` taken (md5-verified identical
  to the pre-pass live DB). Gold-set gate on a DB copy passed first:
  combined precision 0.7994 ≥ 0.7923 v2 baseline, H3068 drift 0;
  `--limit 50` dry-run slice test passed. Lexicon rebuild procedure
  first proven to reproduce the stored `lexicon_ylt_rendering` exactly
  (SHA-256 identical) before use.
- Measured result: +23,907 `gloss-bridge` rows for 23,907 words;
  `ylt_renderings` 357,658 → 381,565 rows; distinct Hebrew words hit
  176,510 → 200,417 of 264,217 = 75.8532% (was 66.8049%);
  `lexicon_ylt_rendering` 234,215 → 248,794 rows. 63,800 words remain
  uncovered — no matching unclaimed in-verse token; never guessed.
- Verification (`verify_u11.py`, ALL PASS on copy and live): all
  357,658 pre-existing rows preserved as a multiset; new rows equal an
  independent re-derivation (23,907 = 23,907); all other tables
  hash-identical; `PRAGMA quick_check` ok; FK check on touched tables
  0 rows. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged. Local only — no push today (weekly
  Sunday push).

## 2026-12-07 — TIER1-WISDOM-70: Wisdom of Solomon promoted as book 70 (grid layer)

- Wisdom of Solomon promoted to book 70 in `bible_v2.db` via
  `promote_tier1_book.py` (Tier 1 corpus expansion, NOTATION_LEDGER.md §15):
  435 grid verses in 19 chapters and 435 `lxx_crosswalk` links (relation
  `lxx_only`, basis `tier1-promotion-2026-12-06`). Corpus now 70 books /
  32,566 verses (was 69 / 32,131). Greek title Σοφία Σαλωμῶντος (Rahlfs LXX)
  stored in `books.name_he`.
- Trial on a copy passed the full gate first (3600s timeout; double-promotion
  refusal verified: `ABORT: book_id 70 already exists`); pre-apply backup
  `bible_v2.db.bak-tier1-wisdom-pre` md5 `a19d382030ab5e56451c9184a0ce927c`,
  identical to the pre-state live DB.
- Independent read-back on the live DB: pre-existing books ≤69 grid rows
  byte-unchanged (ordered-row md5 `a92eacce53212fdb78092064e3e809ef`);
  FK violations 176,042 → 176,042 (no new); `PRAGMA quick_check` ok.
- Remaining for Wisdom (later per-book steps, not yet done): English-rendering
  ingest (KJV Apocrypha Wisdom) and word alignment — likewise still owed for
  books 67–69. Next in the settled order: Sirach (71). Local DB only — no
  PostgreSQL ship; committed locally only, GitHub push held for the Sunday
  weekly push.

## 2026-12-09 — TIER1-ENGLISH-67: Tobit (BA) English rendering + word alignment

- First of the owed per-book rendering/alignment steps for books 67–71.
  Source: CrossWire SWORD KJVA module v3.1 (KJV 1769 with Apocrypha;
  public-domain text, CrossWire general public license), staged at
  `sources/kjva/` and cited in `WORKS_CITED.md`. The KJVA Apocrypha has
  no Strong's keying, so all ingested `kjv_words.strongs` are NULL.
- KJV Tobit versification diverges from the BA grid in chs. 5, 6, 7, 10;
  hand-adjudicated remap `tier1_remap_tobit_ba.tsv` (U-9 pattern):
  240 KJV verses assigned to exactly one grid verse each, 8 grid verses
  documented GAP (5:23, 6:6, 6:19, 7:8, 7:9, 10:8, 10:13, 10:14).
- `ingest_tier1_english.py` (slice-tested, full trial on a copy, then
  live; backup `bible_v2.db.bak-tier1-english67-pre`): +6,899
  `kjv_words` rows for book 67 and a new `lxx_alignment` table
  (modelled on `gnt_alignment`) with 2,742 gloss-bridge rows
  (`method='gloss-bridge'`, COMPUTED best-effort, not a source
  alignment).
- Coverage (re-measured on the live DB): English rendering 240/248
  grid verses = 96.7742%; Greek words with ≥1 aligned KJV token
  2,742/5,503 = 49.8274%.
- Verified: `books`/`verses`/other-book `kjv_words` EXCEPT-identical
  to the backup; full `foreign_key_check` 176,042 → 176,042 (no new);
  `quick_check` ok. Remaining: same step for books 68–71. Local DB
  only — no PostgreSQL ship, no GitHub push.

## 2026-12-08 — TIER1-SIRACH-71: Sirach promoted as book 71 (grid layer)

- Sirach promoted to book 71 in `bible_v2.db` via `promote_tier1_book.py`
  (Tier 1 corpus expansion, NOTATION_LEDGER.md §15): 1,402 grid verses in
  52 chapter values (chs. 0–51; ch. 0 is the Prologue, 36 vv) and 1,402
  `lxx_crosswalk` links (relation `lxx_only`, basis
  `tier1-promotion-2026-12-06`). Corpus now 71 books / 33,968 verses
  (was 70 / 32,566). Greek title Σοφία Σειράχ (Rahlfs LXX short title)
  stored in `books.name_he`.
- Trial on a copy passed the full gate first (double-promotion refusal
  verified: `ABORT: book_id 71 already exists`, exit 1); pre-apply backup
  `bible_v2.db.bak-tier1-sirach-pre` md5
  `72fef149f957ef31650c038e6d59857d`, identical to the pre-state live DB.
- Independent read-back on the live DB: pre-existing books ≤70 grid rows
  byte-unchanged (ordered-row md5 `729d36583629d2a4e9e008bbbe00334d`);
  book-71 grid sequence identical to the LXX `Sir` source sequence
  (1,402 verses / 52 chapter values); FK violations 176,042 → 176,042
  (no new, independently re-counted); `PRAGMA quick_check` ok
  (independently re-verified). Disclosed: the improvement plan stated
  "32 chapters" — the measured count is 52 chapter values (0–51).
- Remaining for Sirach (later per-book steps, not yet done):
  English-rendering ingest (KJV Apocrypha Sirach) and word alignment —
  likewise still owed for books 67–70. Next in the settled order:
  Baruch (72). Local DB only — no PostgreSQL ship, no GitHub push
  (separate Kit-gated steps).

## 2026-12-10 — TIER1-ENGLISH-68: Tobit (Sinaiticus) English rendering + word alignment

- Second of the owed per-book rendering/alignment steps for books
  67–71. Source: CrossWire SWORD KJVA module v3.1 (KJV 1769 with
  Apocrypha; public-domain text), staged at `sources/kjva/`. The KJVA
  Apocrypha has no Strong's keying, so all 6,394 ingested
  `kjv_words.strongs` are NULL (verified 0 non-NULL).
- The Sinaiticus recension is a genuinely shorter, reworded edition, so
  the hand-adjudicated remap `tier1_remap_tobit_s.tsv` (U-9 pattern,
  every grid verse read against the Greek gloss sequence) diverges from
  the BA remap well beyond versification: 220 KJV verses assigned to
  exactly one grid verse each, 12 grid verses documented GAP (4:7, 5:9,
  6:6, 6:19, 7:8, 7:9, 10:8, 10:13, 10:14, 13:1, 13:7, 13:12), 24 KJV
  verses unassigned/folded (incl. the 4:7–4:18 almsgiving expansion
  absent in S), one transposed pair (11:18/11:19).
- `ingest_tier1_english.py` (slice test `--limit 20` and full trial on
  copies with numbers identical to the live run; double-ingest and
  unaccounted-verse refusals both verified firing, exit 1; backup
  `bible_v2.db.bak-tier1-english68-pre` md5-identical to the pre-state,
  `1b92b595d4c911af6c32c9a4d1b86148`): +6,394 `kjv_words` rows for
  book 68 and +2,606 `lxx_alignment` rows, all
  `method='gloss-bridge'` (COMPUTED best-effort, not a source
  alignment).
- Measured coverage: English rendering 220/232 grid verses = 94.8276%;
  Greek words aligned 2,606/7,233 = 36.0293% — lower than book 67's
  49.8274%, as expected: the KJV Tobit follows the BA/Vulgate recension
  family, not Sinaiticus. Disclosed: three short verses with English
  (5:23, 10:3, 14:1) have zero gloss-bridge alignments. Spot-check
  Tob 1:1–2 shows correct pairs (βίβλος→book, σπέρματος→seed,
  φυλῆς→tribe, βασιλέως→king) with minor gloss-bridge noise.
- Verified by independent read-back: `books`/`verses`/other-book
  `kjv_words` EXCEPT-identical to the backup both ways (0 diffs);
  `words`/`lxx_words`/`lxx_crosswalk`/`ylt_renderings` counts
  unchanged; full `foreign_key_check` 176,042 → 176,042 (no new);
  `quick_check` ok; the verses with no English are exactly the 12
  documented GAPs. Remaining: same step for books 69 (Judith),
  70 (Wisdom), 71 (Sirach). Local DB only — no PostgreSQL ship;
  committed locally only, GitHub push held for the Sunday weekly push.

## 2026-12-11 — TIER1-ENGLISH-69: Judith English rendering + word alignment

- Third of the owed per-book rendering/alignment steps for books
  67–71. Source: CrossWire SWORD KJVA module v3.1 (KJV 1769 with
  Apocrypha; public-domain text), staged at `sources/kjva/`. The KJVA
  Apocrypha has no Strong's keying, so all 11,062 ingested
  `kjv_words.strongs` are NULL (verified 0 non-NULL).
- Versification is near-identity: the hand-adjudicated remap
  `tier1_remap_judith.tsv` (U-9 pattern, every grid verse read against
  the Greek gloss sequence) assigns all 339 KJV verses to exactly one
  grid verse each, with a single documented GAP (16:8). The only
  divergence is the hymn boundary: LXX 15:14 = KJV 16:1, LXX 16:1–16:6
  = KJV 16:2–16:7, and KJV 16:8 spans LXX 16:7–16:8 (assigned to 16:7,
  primary content start; 16:8 is the GAP); 16:9–16:25 identity again.
- `ingest_tier1_english.py` (slice test `--limit 20` and full trial on
  copies with numbers identical to the live run; double-ingest and
  unaccounted-verse refusals both verified firing, exit 1; backup
  `bible_v2.db.bak-tier1-english69-pre` md5-identical to the pre-state,
  `9a3ed5b9313c0d64497138fc6b2fd1c8`): +11,062 `kjv_words` rows for
  book 69 and +5,197 `lxx_alignment` rows, all
  `method='gloss-bridge'` (COMPUTED best-effort, not a source
  alignment).
- Measured coverage: English rendering 339/340 grid verses = 99.7059%;
  Greek words aligned 5,197/9,174 = 56.6492% — the highest of the
  three books done so far (67: 49.8274%; 68: 36.0293%), as expected:
  the KJV Judith translates the same LXX text family as the grid.
  Spot-check Jdt 1:1–2 shows correct pairs (ἔτος→year,
  δωδέκατος→twelfth, πόλις→city, ὕψος→height, τεῖχος→wall,
  ἑβδομήκοντα→seventy, πλάτος→breadth) with minor gloss-bridge noise
  (prepositions ἐπί→"in", ἐκ→"of").
- Verified by independent read-back: `books`/`verses`/other-book
  `kjv_words` EXCEPT-identical to the backup both ways (0 diffs);
  `words`/`lxx_words`/`lxx_crosswalk`/`ylt_renderings` counts
  unchanged; full `foreign_key_check` 176,042 → 176,042 (no new);
  `quick_check` ok; the only verse with no English is exactly the
  documented GAP (16:8), and no verse with English has zero
  alignments. Remaining: same step for books 70 (Wisdom) and
  71 (Sirach). Local DB only — no PostgreSQL ship, no GitHub push.
## 2026-12-12 — TIER1-ENGLISH-70: Wisdom English rendering + word alignment

- Fourth of the owed per-book rendering/alignment steps for books
  67–71. Source: CrossWire SWORD KJVA module v3.1 (KJV 1769 with
  Apocrypha; public-domain text), staged at `sources/kjva/`. The KJVA
  Apocrypha has no Strong's keying, so all 10,586 ingested
  `kjv_words.strongs` are NULL (verified 0 non-NULL).
- Versification is near-identity with one split: the hand-adjudicated
  remap `tier1_remap_wisdom.tsv` (U-9 pattern) assigns 435 of the 436
  KJV verses to exactly one grid verse each and marks no grid verse
  GAP. The only divergence is ch. 17: grid 17:9 is split in the KJV
  into 17:9 + 17:10 (KJV 17:9 assigned to grid 17:9; 17:10
  unassigned/folded), so grid 17:10–17:20 are KJV 17:11–17:21.
- `ingest_tier1_english.py` (slice test `--limit 20` and full trial on
  copies with numbers identical to the live run; double-ingest and
  unaccounted-verse refusals both verified firing, exit 1; backup
  `bible_v2.db.bak-tier1-english70-pre` md5-identical to the
  pre-state, `c3ea20e64207dba9c7b688a90fa0eab0`): +10,586 `kjv_words`
  rows for book 70 and +3,981 `lxx_alignment` rows, all
  `method='gloss-bridge'` (COMPUTED best-effort, not a source
  alignment). Disclosed: the first live attempt was SIGTERM-killed
  before commit; the DB was verified byte-identical to the backup and
  the detached re-run committed cleanly.
- Measured coverage: English rendering 435/435 grid verses = 100.0000%;
  Greek words aligned 3,981/6,943 = 57.3383% — the highest of the four
  books done so far (67: 49.8274%; 68: 36.0293%; 69: 56.6492%), as
  expected: the KJV Wisdom translates the same LXX text family as the
  grid. Disclosed: one verse with English (6:13) has zero gloss-bridge
  alignments. Spot-check Wis 1:1–2 shows correct pairs
  (ἀγαπάω→Love, δικαιοσύνη→righteousness, γῆ→earth, καρδία→heart,
  ζητέω→seek, πειράζω→tempt) with minor gloss-bridge noise
  (κρίνω→"good" in 1:1).
- Verified by independent read-back: `books`/`verses`/other-book
  `kjv_words` EXCEPT-identical to the backup both ways (0 diffs);
  `words`/`lxx_words`/`lxx_crosswalk`/`ylt_renderings` counts
  unchanged; full `foreign_key_check` 176,042 → 176,042 (no new);
  `quick_check` ok; no verse lacks English (no GAPs). Remaining: same
  step for book 71 (Sirach) only. Local DB only — no PostgreSQL ship,
  no GitHub push.

## 2026-12-13 — TIER1-ENGLISH-71: Sirach English rendering + word alignment

- Fifth and last of the owed per-book rendering/alignment steps for
  books 67–71. Source: CrossWire SWORD KJVA module v3.1 (KJV 1769
  with Apocrypha; public-domain text), staged at `sources/kjva/`; the
  Sirach abbreviation `Sir` was confirmed from the decoded module's
  own book sequence. The KJVA Apocrypha has no Strong's keying, so
  all 27,470 ingested `kjv_words.strongs` are NULL (verified 0
  non-NULL).
- Versification is the most divergent of the five books: the
  hand-adjudicated remap `tier1_remap_sirach.tsv` (U-9 pattern;
  per-chapter counts compared, a computational gloss-overlap
  comparison over all 1,402 grid verses, every divergent chapter
  read in full against the Greek gloss sequence) assigns 1,352 KJV
  verses to exactly one grid verse each and marks 50 grid verses
  GAP. The grid follows Rahlfs LXX numbering, which skips the
  Vulgate-only verse numbers, so 40 numbered KJV verses are
  unassigned (the Vulgate additions, incl. 1:5, 1:7, 1:21,
  26:19–27, and the 22:9–10 children passage). The 50 GAPs are the
  36 Prologue verses (the KJVA module carries the Prologue as a
  single unnumbered preface block, unassignable in the remap) plus
  14 verses folded into neighbouring KJV verses (29:18; 33:17,
  33:33; 35:12, 35:18, 35:20, 35:21, 35:23; 36:17, 36:27; 41:20,
  41:23, 41:25; 44:23). Structural divergences beyond the additions:
  grid 5:15 split into KJV 5:15 + 6:1 (6:1 unassigned/folded);
  KJV 22:7 = grid 22:9, KJV 22:8 = grid 22:10; grid 29:16 split into
  KJV 29:16 + 29:17 (29:17 unassigned/folded); ch. 33 offset by one
  from 33:18; ch. 35 re-versified throughout; grid 36:1 split into
  KJV 36:1 + 36:2 (36:2 unassigned/folded) with grid 36:2–36:15 =
  KJV 36:3–36:16; the ch. 41 shamefaced list re-versified from
  v. 18; KJV 44:22 spans grid 44:22–44:23.
- `ingest_tier1_english.py` (slice test `--limit 20`: 348 words /
  150 alignment rows, rolled back; full trial on a copy with numbers
  identical to the live run; double-ingest refusal verified on an
  applied copy, exit 1, and unaccounted-verse refusal verified with
  a truncated remap, 1,302 grid verses unaccounted, exit 1; backup
  `bible_v2.db.bak-tier1-english71-pre` md5-identical to the
  pre-state, `e0464ecb2ea2410b082ba08a59640281`): +27,470
  `kjv_words` rows for book 71 and +10,420 `lxx_alignment` rows, all
  `method='gloss-bridge'` (COMPUTED best-effort, not a source
  alignment).
- Measured coverage: English rendering 1,352/1,402 grid verses =
  96.4337%; Greek words aligned 10,420/18,658 = 55.8474% — between
  Judith's 56.6492% and Tobit BA's 49.8274%, as expected: the KJV
  Sirach translates the same LXX text family as the grid. No verse
  with English has zero alignments. Spot-check Sir 1:1–2 shows
  correct pairs (πᾶσα→All, σοφία→wisdom, κύριος→Lord, ἄμμος→sand,
  θάλασσα→sea, ὑετός→rain) with minor gloss-bridge noise
  (αἰών→"of" in 1:2).
- Verified by independent read-back: `books`/`verses`/other-book
  `kjv_words` and other-book `lxx_alignment` EXCEPT-identical to
  the backup both ways (0 diffs); `words`/`lxx_words`/
  `lxx_crosswalk`/`ylt_renderings` counts unchanged; total
  `kjv_words` 825,833 → 853,303 and total `lxx_alignment` 14,526 →
  24,946, exactly the book-71 additions; full `foreign_key_check`
  176,042 → 176,042 (no new); `quick_check` ok; the verses with no
  English are exactly the 50 documented GAPs. The Tier 1 per-book
  steps for books 67–71 are now complete. Local DB only — no
  PostgreSQL ship, no GitHub push.

## 2026-12-15 — TIER1-EPJER-73: Epistle of Jeremiah promoted as Tier 1 book 73 (grid layer)

- Epistle of Jeremiah promoted as Tier 1 book 73, closed at grid layer. Greek title verified from Rahlfs (heading ΕΠΙΣΤΟΛΗ ΙΕΡΕΜΙΟΥ): Ἐπιστολὴ Ἰερεμίου.
- Pre-apply backup `bible_v2.db.bak-tier1-epjer-pre` md5-identical to live pre-state (344ab9b7c823e00d1d2de15a75241e05). Trial on a DB copy passed exactly (books 75→76, verses 35,513→35,586, grid 73, crosswalk 73, FK 176,042→176,042, quick_check ok) and double-promotion refusal verified on the trial copy (ABORT: book_id 73 already exists, exit 1); live apply produced identical numbers and committed.
- Independent read-back (not script output): book 73 grid (chapter,verse) sequence identical in order to lxx_verses EpJer sequence, grid verse_ids 35,514–35,586 consecutive, 73 lxx_crosswalk pairs (relation lxx_only, basis tier1-promotion-2026-12-06) matching that sequence, pre-existing books/verses rows byte-unchanged vs backup (ordered-row md5s 6e3ea222faa71b59d936145480b984aa / ad0e86a51ae5d48d2a3646c68f1e21a1), full PRAGMA foreign_key_check independently re-counted at 176,042 (all pre-existing in kjv_words, no new), PRAGMA quick_check ok.
- Corpus now 76 books / 35,586 verses. Recorded in NOTATION_LEDGER §10 (TIER1-EPJER-73) and §15 (Tier 1 promotion 7) and README Status. Follow-on (not part of this item): English-rendering ingest for book 73. Local commit only — GitHub push held for Sunday.

## 2026-12-16 — TIER1-ENGLISH-73: Epistle of Jeremiah English rendering + word alignment

- Completed and CLOSED. Hand-adjudicated remap `tier1_remap_epjer.tsv` (U-9 pattern): computational gloss-overlap over all 73 grid verses plus a monotonic sequence alignment, every divergent verse read in full against the `lxx_words` Greek gloss sequence. The KJVA module carries the Epistle only as Baruch ch. 6 (74 KJV vv, abbr `Bar` confirmed from the decoded module itself), so ingest ran unmodified as `ingest_tier1_english.py --book-id 73 --osis EpJer --kjva-abbr Bar`.
- Mapping: grid 1:0 (superscription) = KJV 6:2 (KJV 6:1 is the bare title, unassigned); 70 KJV verses assigned exactly once, 3 grid GAPs (1:16, 1:43, 1:56), 4 KJV verses unassigned/folded (6:1, 6:14, 6:52, 6:59) — every grid and KJV verse accounted for exactly once, nothing guessed.
- Gates: backup `bible_v2.db.bak-tier1-english73-pre` md5-identical to pre-state (`be183e218db7ff86fce789c2a7d2e388`); slice test `--limit 20` rolled back (485 words / 187 alignments); truncated-remap refusal verified (6 grid verses unaccounted, exit 1); full trial and apply on a DB copy produced numbers identical to the live run; double-ingest refusal verified on the applied copy (exit 1).
- Measured result: live apply committed +1,615 `kjv_words` (0 non-NULL Strong's) and +622 `lxx_alignment` rows. English rendering 70/73 grid verses = 95.8904%; Greek words aligned 622/1,285 = 48.4047%. Independent read-back verified all invariants; spot-checks EpJer 1:1-2 pairs correct (dia->Because, theou->God, Babylona->Babylon, basilieos->king, hepta->seven, exaxo->bring). Coverage recorded in NOTATION_LEDGER §10 and §15 and README Status. Local DB only — no laptop/PostgreSQL ship; committed locally only, GitHub push held for the Sunday weekly push.

## 2026-12-17 — TIER1-1MACC-74: 1 Maccabees promoted as Tier 1 book 74 (grid layer)

- 1 Maccabees promoted as Tier 1 book 74, DONE and CLOSED at grid layer. Greek title Μακκαβαίων Αʹ (Rahlfs LXX title; the dataset's `lxx_books` carries only the English name).
- Pre-apply backup `bible_v2.db.bak-tier1-1macc-pre` md5-identical to live pre-state (9d9ef3daaebc306abdacd51c004063fa). Trial on a DB copy via `promote_tier1_book.py --osis 1Mac --book-id 74` passed the full gate and double-promotion refusal was verified on the trial copy (ABORT: book_id 74 already exists, exit 1); live apply produced numbers identical to the trial.
- Measured result: books 76 → 77, verses 35,586 → 36,510 (+924); 924 `lxx_crosswalk` links (relation `lxx_only`, basis `tier1-promotion-2026-12-06`; crosswalk total 27,729 → 28,653). Independent read-back: book 74 grid (chapter, verse) sequence identical in order to the `lxx_verses` 1Mac sequence, grid verse_ids 35,587–36,510 consecutive, 924 crosswalk pairs matching that sequence, pre-existing books/verses rows byte-unchanged vs the backup, FK violations 176,042 → 176,042 (all in `kjv_words`), `quick_check` ok.
- Corpus now 77 books / 36,510 verses. Recorded in NOTATION_LEDGER §10 (TIER1-1MACC-74) and §15 (Tier 1 promotion 8) and README Status. Follow-on (not part of this item): English-rendering ingest + `lxx_alignment` for book 74. Local DB only — no PostgreSQL/laptop ship; committed locally only, GitHub push held for Sunday.

## 2026-12-18 — PG ships authorized by Kit: SBLGNT bridge verified in PG; LXX-REALIGN shipped

- Kit authorized both outstanding PostgreSQL ships in the Bible chat
  (2026-12-18 ~09:20 PT).
- **SBLGNT bridge — already fully in PG; verified, nothing to load.**
  Row-for-row content comparison (SQLite vs PostgreSQL, canonical
  dumps, set equality) found every table IDENTICAL: `gnts_alignment`
  191,378; `gnts_ylt_renderings` 135,971; `gnts_words` 137,554
  (incl. `lemma`/`lemma_source`); `gnts_lemma_strongs` 5,461;
  `strongs_gloss_fallback` 5,408; `strongs_gloss_fallback_tbesg` 82;
  `gnts_lemma_gloss_ruling` 31; `gnts_phrase_display` 10;
  `strongs_gloss_dual` 1. The CR-009 passes had evidently applied to
  PG as they ran (the bridge builder's PG-apply path); the pending
  note surviving in the PM status was stale (it traced to the
  2026-11-04 SBL-BRIDGE entry, whose load ran 2026-11-06). Ship
  closed as verified-complete under Kit's authorization.
- **LXX-REALIGN — shipped.** PG `lxx_crosswalk` held only the
  numbering-v1 rows (24,273). The 585 content rows (content-v1 551 +
  content-v2 34) were exported from SQLite and inserted insert-only
  in one transaction (duplicate guard on mt/lxx/basis; 585 staged,
  585 inserted, 0 skipped). Pre-ship backup on Lampy:
  `/root/pg-backups/lxx_crosswalk-pre-realign-20261218.sql`.
  Post-ship PG total 24,858 = numbering-v1 24,273 + content-v1 551
  + content-v2 34; the shipped rows re-read from PG are set-identical
  to the SQLite export (0 differences either way). Specimen: the
  four hand-adjudicated R2 Jeremiah pairs are live (49:32→30:27,
  50:44→27:44, 51:38→28:38, 51:55→28:55); Jeremiah content total 56.
  The 3,795 `tier1-promotion-2026-12-06` crosswalk rows are NOT part
  of this ship (Tier 1 corpus sync is a separate item).

## 2026-12-19 — U-12: YLT alignment recall pass, round 2 (EXECUTED AND CLOSED)

- Second YLT recall pass over the 63,800 Hebrew words left uncovered
  by U-11, via new `build_ylt_recall_pass2.py` (extends the U-11
  builder): widened in-corpus evidence only — root-family YLT
  renderings in `lexicon_ylt_rendering`, plus gloss headwords and KJV
  stems of root-family sibling words; a stem needs attestation by at
  least two of the three evidence families; content-word morph class
  only; closed-class English tokens never claimed; no claims at all
  for H3068 words; one-to-one, position-window cap 0.20, insert-only,
  new rows labeled `gloss-bridge-r2`.
- Backup `bible_v2.db.bak-u12-pre` md5-identical to the pre-pass live
  DB (89916e19a4f9e5f850db170adbaee84e). Gold-set gate on a trial copy
  first: PASS — combined anchored precision 0.8006 ≥ 0.7994 (the U-11
  operating point), round-2 stage 4/4 true on gold, H3068 drift 0.
  Lexicon rebuild procedure proven exact on the pre-change copy
  (SHA-256 identical, 248,794 rows) before use.
- Verification (`verify_u12.py`, exit 0, ALL PASS on trial and live):
  all 381,565 pre-existing rows preserved (lost=0); new rows equal
  independent re-derivation (2,082 = 2,082); no held position stolen;
  every new row re-checked against its in-verse evidence (bad=0);
  all other tables hash-identical; quick_check ok; foreign_key_check
  on touched tables 0 (full count unchanged at 176,042 pre-existing
  elsewhere).
- Coverage, honestly re-measured: `ylt_renderings` 381,565 →
  **383,647 rows**; distinct Hebrew words hit 200,417 → **202,499 of
  264,217 = 76.6412%**; distinct bridged YLT token positions 370,011
  → **372,093**; per-book range 53.07%–88.94%;
  `lexicon_ylt_rendering` 248,794 → **250,048 rows** (110,076 groups).
  Remainder 61,718 words, classified in NOTATION_LEDGER.md §10 U-12,
  never guessed. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged. Local DB only — no PG ship, no push.
- Documentation reconciliation: book 74 (1 Maccabees) is not
  grid-only — TIER1-ENGLISH-74 data is live in the DB (23,118
  `kjv_words` rows over all 924 verses; 9,799 `gloss-bridge`
  `lxx_alignment` rows; re-verified this round). The stale grid-only
  wording in README.md Status has been corrected.
- **U-13 YLT recall pass, round 3 (2026-12-20)** —
  `build_ylt_recall_pass3.py` is round 2 verbatim except the
  position-window cap (tried 0.30 / 0.40 / 0.50; gold gate PASS at
  all three, combined precision 0.8009 ≥ 0.8006, H3068 drift 0;
  widest passing cap 0.50 applied; backup
  `bible_v2.db.bak-u13-pre`, md5-verified). Verification
  (`verify_u13.py`, ALL PASS on trial and live): 383,647
  pre-existing rows preserved (lost=0); new rows = independent
  re-derivation (864 = 864); evidence re-check bad=0; quick_check
  ok; FK count unchanged at 176,042. Coverage, honestly
  re-measured: `ylt_renderings` 383,647 → **384,511 rows**;
  distinct Hebrew words hit 202,499 → **203,363 of 264,217 =
  76.9682%**; distinct bridged YLT token positions 372,093 →
  **372,957**; per-book range 54.30%–89.11% (verify_u13.py);
  `lexicon_ylt_rendering` 250,048 → **250,675 rows** (110,452
  groups). Remainder 60,854 words classified in NOTATION_LEDGER.md
  §10 U-13, never guessed. YLT remains COMPUTED best-effort, NOT
  authoritative; 'computed' labels unchanged. Local DB only — no
  PG ship, no push.

- **U-14 YLT recall pass, round 4 (2026-12-21)** —
  `build_ylt_recall_pass4.py` is round 3 verbatim except the
  position-window cap (tried 0.60 / 0.75 / 1.00; gold gate PASS at
  all three, combined precision 0.8009 ≥ 0.8009, H3068 drift 0;
  round-4 stage added 0 gold predictions — disclosed; widest
  passing cap 1.00 applied; backup `bible_v2.db.bak-u14r4-pre`,
  md5-verified). Verification (`verify_u14r4.py`, ALL PASS on
  trial and live): 384,511 pre-existing rows preserved (lost=0);
  new rows = independent re-derivation (259 = 259); evidence
  re-check bad=0; quick_check ok; FK count unchanged at 176,042.
  Coverage, honestly re-measured: `ylt_renderings` 384,511 →
  **384,770 rows**; distinct Hebrew words hit 203,363 →
  **203,622 of 264,217 = 77.0662%**; distinct bridged YLT token
  positions 372,957 → **373,216**; per-book range 54.69%–89.14%
  (verify_u14r4.py); `lexicon_ylt_rendering` 250,675 →
  **250,881 rows** (110,536 groups). Remainder 60,595 words
  classified in NOTATION_LEDGER.md §10 U-14 round 4, never
  guessed. Gain +259 is below U-13's +864 and falling with the
  window at its maximum — the U-14 closing trigger is met;
  U-14 not closed unilaterally (Kit's call). YLT remains
  COMPUTED best-effort, NOT authoritative; 'computed' labels
  unchanged. Local DB only — no PG ship, no push.

- **U-14 YLT recall pass, round 5 (2026-12-22) — GATE FAILED, NO
  LIVE CHANGE** — `build_ylt_recall_pass5.py` targeted the 38,575
  uncovered non-content morph-class words (outside {A,D,N,V}) with
  exact-token ≥2-of-3-family evidence, caps 0.20/0.30/0.50. Gold
  gate on a trial copy: combined precision 0.8006 / 0.7991 /
  0.7967, all below the required 0.8009 operating point (H3068
  drift 0), so nothing was applied; live DB md5-identical to
  backup `bible_v2.db.bak-u14r5-pre`. Coverage unchanged:
  `ylt_renderings` **384,770 rows**; distinct Hebrew words hit
  **203,622 of 264,217 = 77.0662%**; `lexicon_ylt_rendering`
  250,881 rows (110,536 groups). Non-content class recorded as
  exhausted at this evidence standard; remainder 60,595 words
  classified in NOTATION_LEDGER.md §10 U-14 round 5, never
  guessed. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged. Local DB only — no PG ship, no push.

- **U-14 YLT recall pass, round 8 (2026-12-25) — GATE FAILED, NO
  LIVE CHANGE** — gold set expanded first (9 hand-aligned verses,
  8 new books; 62 verses / 643 words / 1,442 pairs, validated 0
  errors). `build_ylt_recall_pass8.py` targeted the 26,058
  uncovered non-content morph-class words with rounds 5–7's
  exact-token ≥2-of-3-family evidence, duplicate-token guard and
  KJV-order anchoring, widening the window beyond round 7's cap
  0.50 (caps 0.60/0.75/1.00). Strengthened gold gate (BOTH
  combined ≥ 0.8109 AND round-8 standalone ≥ round 7's 0.4000,
  H3068 drift 0): staged base on the expanded gold 0.7828;
  round-8 stage added only false positives at every cap
  (standalone 0.0000; combined 0.7804/0.7796/0.7772), so nothing
  was applied; live DB md5-identical to backup
  `bible_v2.db.bak-u14r8-pre`. Coverage unchanged:
  `ylt_renderings` **397,287 rows**; distinct Hebrew words hit
  **216,139 of 264,217 = 81.8036%**; `lexicon_ylt_rendering`
  255,803 rows (112,735 groups). Remainder 48,078 words
  classified in NOTATION_LEDGER.md §10 U-14 round 8, never
  guessed. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged. Local DB only — no PG ship, no push.
- **U-14 YLT recall pass, round 10 (2026-12-27) — EXECUTED,
  GATE PASSED (thin gold exercise disclosed)** — gold set expanded
  first (8 hand-aligned verses from 1 Chronicles and Ezra, 2 new
  books; 78 verses / 929 words / 2,029 pairs, validated 0 errors).
  `build_ylt_recall_pass10.py` targeted the 26,058 uncovered
  non-content morph-class words with rounds 5–7's exact-token
  evidence plus the new family #4 rounds 8/9 prescribed: the
  empirical modal YLT rendering of the word's own Strong's number
  (>50% share over >=10 shipped aligned instances); a claim
  required >=2 of 4 families including family 4. Caps
  0.15/0.30/0.50 only; H3068 guard absolute. Gate (combined >=
  staged-through-round-7 base on the expanded gold, 0.7585, AND
  round-10 standalone >= 0.4000, H3068 drift 0): round-10 stage
  1 pred / 1 true at every cap (standalone 1.0000; combined
  0.7587) — PASS, widest cap 0.50 selected; disclosed: the gold
  set exercises round 10 with a single prediction, so the
  precision evidence is thin. Applied: **+166 `gloss-bridge-r10`
  rows**; `verify_u14r10.py` ALL PASS on trial copy and live DB
  (first live verify run interrupted by a runtime restart after
  7 PASS checks, re-run in full to ALL PASS). Coverage:
  `ylt_renderings` **397,453 rows**; distinct Hebrew words hit
  **216,305 of 264,217 = 81.8664%**; `lexicon_ylt_rendering`
  255,926 rows (112,856 groups). Remainder 47,912 words
  classified in NOTATION_LEDGER.md §10 U-14 round 10, never
  guessed. YLT remains COMPUTED best-effort, NOT authoritative;
  'computed' labels unchanged. Local DB only — no PG ship, no push.
- **U-14 YLT recall pass, round 9 (2026-12-26) — GATE FAILED, NO
  LIVE CHANGE** — gold set expanded first (8 hand-aligned verses,
  8 new books; 70 verses / 766 words / 1,695 pairs, validated 0
  errors). `build_ylt_recall_pass9.py` targeted the 26,058
  uncovered non-content morph-class words with rounds 5–7's
  exact-token ≥2-of-3-family evidence, duplicate-token guard and
  KJV-order anchoring, plus the new method element round 8
  prescribed: morphology-conditioned closed-class evidence (a
  token survives only if it is in the closed-class list for the
  word's own `morph_segments` class). Caps 0.15/0.30/0.50 only.
  Gate (BOTH combined ≥ staged base on the expanded gold,
  0.7719, AND round-9 standalone ≥ 0.4000, H3068 drift 0): the
  round-9 stage added 0 predictions in staged order, and a
  diagnostic run after round 6 measured standalone 0.1667 /
  0.1111 — FAIL at every cap, so nothing was applied; live DB
  md5-identical to backup `bible_v2.db.bak-u14r9-pre`. Coverage
  unchanged: `ylt_renderings` **397,287 rows**; distinct Hebrew
  words hit **216,139 of 264,217 = 81.8036%**;
  `lexicon_ylt_rendering` 255,803 rows (112,735 groups).
  Remainder 48,078 words classified in NOTATION_LEDGER.md §10
  U-14 round 9, never guessed. YLT remains COMPUTED
  best-effort, NOT authoritative; 'computed' labels unchanged.
  Local DB only — no PG ship, no push.
