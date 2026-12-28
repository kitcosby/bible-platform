# Bible Project

A Hebrew Bible database and build-your-own-translation website. Every
unpointed Hebrew word gets a dropdown of academically sourced renderings;
readers pick word by word and save their own translation.

**Public-domain sources only.** No NIV, no HALOT.

## What's here

| File | Purpose |
|---|---|
| `NOTATION_LEDGER.md` | Living record: Hebrew notation conventions, book numbering, source labels, open items |
| `er_diagram.png` / `.svg` | Entity-relationship diagram |
| `system_diagram.png` / `.svg` | System architecture diagram |
| `er.py`, `sys.py` | Diagram generators (matplotlib) |
| `ingest_canonical.py` | Ingests Kit's spreadsheets, picks the canonical word list |
| `assemble_bible.py` | Full assembly: crosswalk to OSHB, KJV/YLT/gloss loading, SQLite build |
| `fixup_notes.py`, `diff_corrected.py` | One-off cleaning passes |
| `oshb_crosswalk_report.json` | OSHB alignment statistics |
| `assembly_report.json` | Final build verification numbers |
| `spotcheck.txt` | Human-readable verse samples |

## The database (built 2026-09-20)

`bible.db` (SQLite, git-ignored — rebuild with `assemble_bible.py`):

| Table | Rows | Notes |
|---|---|---|
| `words` | 264,217 | One row per Hebrew/Aramaic token; morphology parsed; Strong's via OSHB crosswalk |
| `kjv_renderings` | 631,950 | KJV word renderings aligned to Hebrew words |
| `kjv_words` | 610,324 | Raw KJV+Strong's word list |
| `ylt_verses` | 23,145 | Young's Literal Translation, verse level |
| `ylt_renderings` | 337,601 | YLT word ↔ Hebrew alignment (COMPUTED best-effort, U-1) |
| `glosses` | 17,347 | BDB + Strong's dictionary glosses, full H1–H8674 |
| `books` | 39 | English + Hebrew names |
| `root_entry` | 30,087 | The project's own numbering: one row per distinct unpointed base word, Hebrew alphabetical order |
| `root_form` | 57,724 | Numbered prefix/suffix patterns beneath each root |
| `root_vowel` | 126,869 | Numbered pointed (vocalized) forms beneath each (root, form); `words.root_code` = `root.fix.vowel` |
| `lexicon` | 126,869 | One row per `root_vowel` entry: KJV renderings (word-level, most frequent first), YLT verse contexts (verse-level), and the verse list where the form is found |

**Numbering.** The project's primary word numbering is root-based (built
2026-09-21, replacing Kit's earlier numbering), in three tiers: every distinct
unpointed base word is a numbered root entry, each attested prefix/suffix
pattern beneath it is a numbered form, and each distinct pointed (vocalized)
form beneath that is a numbered vowel pattern. Every one of the 264,217 words
carries a `root_code` like `19247.42.1` (root מלכ, "the king" form, first
vocalization). Strong's numbers are kept as a foreign key into the
public-domain lexicons.

Coverage: 259,896 of 264,217 words carry a Strong's number (98.3646%),
every one of those has at least one gloss. 208,439 words (78.8893%) have a
KJV rendering — raised from 208,380 (78.8670%) by the
SPLIT-MULTI-KJV-CONVERSION (2026-12-01, NOTATION_LEDGER.md §12): the 135
maqqef-chain words whose Strong's was filled as a composite value under
the §12 split_multi_strongs ruling had never had a KJV conversion run;
matching component-wise against the KJV words in the same verse repaired
59 of them (+188 `kjv_renderings` rows labeled `method='split-multi'`),
and the remaining 76 are the documented remainder — their components
appear on no KJV word in the verse (the KJV-tagger-mismatch class), never
guessed. Before that, coverage had been raised from 207,312 (78.4628%) by
the STRONGS-BLANK-6008
repair (2026-10-16, NOTATION_LEDGER.md U-10): 1,534 of the 6,008
blank-Strong's words were filled from unique OSHB evidence (16 exact
crosswalk misses, 1,515 maqqef-split words with a sole numbered component,
3 fallback/unique-skeleton matches) and 1,068 of them gained renderings via
the assembler's Strong's-sharing logic (+3,330 `kjv_renderings` rows labeled
`method='strongs-fill'`); the remaining 4,474 blank words are the documented
unrepairable remainder — 4,280 pair to OSHB rows whose lemma is a bare
letter (ל/ב/מ/כ prepositions with pronominal suffixes, to which OSHB assigns
no Strong's number), 135 are maqqef-splits with multiple numbered
components, 59 have no usable OSHB counterpart. Before that, coverage had
been raised from 205,511 (77.7811%) by the U-9 verse-remap repair
(2026-09-27): 1,801 words in 206 verses with MT-vs-KJV versification offsets
(e.g. Gen 32:33 = KJV 32:32, Ex 7:26–29 = KJV 8:1–4, Joel 4 = KJV 3) gained
renderings by pairing against the verified remap target verse with the same
normalized Strong's-sharing logic as the original alignment; the 4,921 new
`kjv_renderings` rows are labeled `method='verse-remap'` (earlier rows are
`method='direct'` / `method='maqqef-component'`). The U-8 maqqef-component
repair (2026-09-26) had raised coverage from 204,701 (77.4746%).
4,405 Aramaic words flagged. Strong's coverage rose via the OSHB
crosswalk (2026-09-24); the remaining KJV gap is a source limitation, not a
crosswalk bug — the KJV+Strong's dataset tags many English words with a
different Strong's than the Hebrew word's, or leaves them untagged
(phrase-level tagging); 2,106 further words sit in verses missing from the
KJV dataset under versification offsets (e.g. Gen 32:33 = KJV 32:32) —
see `oshb_crosswalk_report.json` and NOTATION_LEDGER.md U-8.

## Sources (all public domain / freely licensed)

- Kit's spreadsheets: BibleFull (v 1).xlsx, Prophets.ods, Verses.ods
- OSHB / morphhb (Open Scriptures Hebrew Bible) — Hebrew text + Strong's + morphology
- KJV + Strong's (Crosswire)
- Young's Literal Translation (ebible.org eng-ylt, USFM)
- BDB + Strong's Hebrew dictionary (Open Scriptures HebrewLexicon)

## Status

**Deployed (2026-09-29).** The v2 normalized database is live on Toetop:
`/opt/bible/bible_v2.db` (byte-identical to this repo). Two supervisor
programs serve it — `bible` (port 5057, `/bible`) and `bible-v2` (port 5058,
`/bible-v2`) — both RUNNING, both HTTP 200, both on `BIBLE_DB=/opt/bible/bible_v2.db`.
(Verified 2026-09-29: deployed `app_v2.py` differs from repo HEAD only by the
unpushed export flag-for-research commit.)

**Work paused (2026-09-30)** pending Kit's word. Open items are tracked as `U-`
items in `NOTATION_LEDGER.md`; the deployment-verification gap is tracked in
[issue #4](https://github.com/cosbykit-afk/bible-project/issues/4).

**Corpus expansion, Tier 1 promotions (2026-12-06/07/08).** The grid layer of
`bible_v2.db` now holds 77 books / 36,510 verses: Tobit (BA) = 67, Tobit
(Sinaiticus) = 68, Judith = 69, Wisdom of Solomon = 70 (435 verses,
19 chapters), Sirach = 71 (1,402 verses, 52 chapter values 0–51),
Baruch = 72 (141 verses, 5 chapters), Epistle of Jeremiah = 73
(73 verses, 1 chapter, vv. 0–72 incl. the superscription verse 0;
grid layer promoted 2026-12-15, TIER1-EPJER-73), 1 Maccabees = 74
(924 verses, 16 chapters; grid layer promoted 2026-12-17,
TIER1-1MACC-74), and Meqabyan
I–III = 93–95 (Tier 3, 1,404 verses),
each promoted from the LXX tables by `promote_tier1_book.py`
with `lxx_crosswalk` links (relation `lxx_only`, basis
`tier1-promotion-2026-12-06`) and the no-new-FK-violations gate held at the
176,042 pre-existing baseline. English-rendering ingest and word alignment
proceed as later per-book steps: book 67 (Tobit BA) was completed
2026-12-09 (TIER1-ENGLISH-67 — 6,899 `kjv_words` rows from the CrossWire
KJVA module, English rendering on 240/248 grid verses = 96.7742%, and
2,742 `lxx_alignment` gloss-bridge rows, 49.8274% of book 67's Greek
words aligned), and book 68 (Tobit, Sinaiticus recension) on 2026-12-10
(TIER1-ENGLISH-68 — 6,394 `kjv_words` rows, English rendering on
220/232 grid verses = 94.8276%, and 2,606 `lxx_alignment` gloss-bridge
rows, 36.0293% of book 68's 7,233 Greek words aligned — lower than
book 67, as expected: the KJV Tobit follows the BA/Vulgate recension
family, not Sinaiticus), and book 69 (Judith) on 2026-12-11
(TIER1-ENGLISH-69 — 11,062 `kjv_words` rows, English rendering on
339/340 grid verses = 99.7059% — the single GAP is 16:8, folded into
KJV 16:8 at the 15:14/16:1 hymn boundary — and 5,197 `lxx_alignment`
gloss-bridge rows, 56.6492% of book 69's 9,174 Greek words aligned),
and book 70 (Wisdom of Solomon) on 2026-12-12
(TIER1-ENGLISH-70 — 10,586 `kjv_words` rows, English rendering on
435/435 grid verses = 100.0000% — there are no GAP verses; the only
divergence is ch. 17, where the KJV splits grid 17:9 into two verses —
and 3,981 `lxx_alignment` gloss-bridge rows, 57.3383% of book 70's
6,943 Greek words aligned), and book 71 (Sirach) on 2026-12-13
(TIER1-ENGLISH-71 — 27,470 `kjv_words` rows, English rendering on
1,352/1,402 grid verses = 96.4337% — the 50 GAP verses are the 36
Prologue verses (the KJVA module carries the Prologue as a single
unnumbered preface block) plus 14 verses folded into neighbouring
KJV verses in chs. 29, 33, 35, 36, 41, 44 — and 10,420
`lxx_alignment` gloss-bridge rows, 55.8474% of book 71's 18,658
Greek words aligned), and book 72 (Baruch) on 2026-12-14
(TIER1-ENGLISH-72 — 3,365 `kjv_words` rows, English rendering on
140/141 grid verses = 99.2908% — the single GAP is 3:35, folded into
KJV 3:34, and the KJVA module's Baruch ch. 6 is the Epistle of
Jeremy, a separate work, unassigned here — and 1,585
`lxx_alignment` gloss-bridge rows, 60.7745% of book 72's 2,608
Greek words aligned), and book 73 (Epistle of Jeremiah) on
2026-12-16 (TIER1-ENGLISH-73 — 1,615 `kjv_words` rows from the KJVA
module's Baruch ch. 6, the Epistle of Jeremy, English rendering on
70/73 grid verses = 95.8904% — the 3 GAP verses (1:16, 1:43, 1:56)
are folded into neighbouring KJV verses, and 4 KJV verses are
unassigned/folded (6:1 the bare title, 6:14, 6:52, 6:59) — and 622
`lxx_alignment` gloss-bridge rows, 48.4047% of book 73's 1,285
Greek words aligned). The Tier 1 per-book English-rendering and
word-alignment steps for books 67–73 are now complete. Book 74
(1 Maccabees) is no longer grid-only: its Tier 1 English-rendering
ingest and word alignment were applied 2026-12-18 (TIER1-ENGLISH-74;
23,118 `kjv_words` rows covering all 924 verses and 9,799
`gloss-bridge` `lxx_alignment` rows, re-verified 2026-12-19 during
U-12). Full record: `NOTATION_LEDGER.md` §15.

**Greek gloss bridge (CR-009) — CLOSED (2026-12-14).** Every Greek
lemma in `bible_v2.db` now carries a Strong's assignment and a
displayable English gloss: `gnts_lemma_strongs` holds 5,461 rows
covering all 5,461 lemmas and all 137,554 Greek tokens (100%).
Glosses resolve at query time through the chain: LXX gloss → Dodson
fallback (`strongs_gloss_fallback`, 5,408 entries, consulted only
where the LXX gloss is empty) → TBESG tier
(`strongs_gloss_fallback_tbesg`, 82 rows) → dual-gloss and
phrase-display tables → the lemma ruling table
(`gnts_lemma_gloss_ruling`, 31 rows — Kit's verse-by-verse
judgments, recorded verbatim). The final 49 lemmas, which no
automated route could settle, were ruled by Kit verse by verse in
ten batches and built across CR-009 passes 12–22 (PRs #49–#62);
`gnts_strongs_review.csv` is now empty (header only). One documented
exception: ῥυπαρεύω (Rev 22:11) has no Strong's number of its own in
any source on hand and displays "be filthy still" on G4510 —
borrowed, and recorded as a borrow. Registry record: CR-009 rev24,
evidence chain head 437.

**Kethiv/Qere coverage (2026-10-15, KQ-NO-WORD-91).** `word_variants` in
`bible_v2.db` now holds 529,769 rows: 528,565 spelling variants (unchanged)
plus 1,204 textual MT qere rows (up from 1,127). A verse-local
skeleton-search fallback in `build_variants_kq.py` recovered 77 of the 91
previously skipped NO_WORD Kethiv/Qere pairs — K/Q coverage is now
1,204/1,268 = 94.95% (was 88.88%). The remaining 14 NO_WORD pairs failed
the uniqueness rule or had no candidate (plus Jer 28:1, a zero-word
versification case, excluded by design); the 23 NO_QERE and 27
alignment-unverified pairs remain a documented residual. Verified exactly:
`PRAGMA foreign_key_check` = 0 rows, all 77 recovered pairs spot-checked
against the OSHB XML, and a second run is idempotent (byte-identical
`word_variants` content hash). See `NOTATION_LEDGER.md` §10.

**LXX crosswalk content realignment (2026-11-21, LXX-REALIGN).**
`lxx_crosswalk` in `bible_v2.db` gained 551 content-based pairings
(basis `content-v1`, relation `same`) for the structurally divergent
books, built by `build_lxx_realign.py` from gloss-token content
evidence only — the numbering-v1 rows (24,273 = 21,468 same / 1,554
mt_only / 1,251 lxx_only) are untouched, and the new rows sit beside
them. Psalms: 406 of 787 mt_only verses paired (residual 381 MT / 386
LXX); Jeremiah: 39 of 245 (residual 206 / 138); Proverbs: 106 of 162
(residual 56 / 32) — all 106 Proverbs pairings fall in the displaced
block MT 25–29 → LXX 32–36, Jeremiah's oracle block pairs MT 46–51 →
LXX 25–32, and Ps 151 correctly receives no pairing. Every Jeremiah
pairing and samples of the Psalms/Proverbs pairings were hand-read
against the Hebrew and Greek texts before application; nine false
proposals are banned by name in `lxx_realign_exclusions.json`. The
residual stays unpaired by design (counterparts consumed by
numbering rows, verses absent from the other tradition, or evidence
below threshold). No laptop/PostgreSQL ship in this round. See
`NOTATION_LEDGER.md` §10 (LXX-REALIGN).

**LXX crosswalk content realignment, round 2 (2026-11-22 / 2026-11-24,
LXX-REALIGN-R2).** A second content pass (`build_lxx_realign_r2.py`,
round-1 evidence function verbatim, lowered proposal gate, every
proposal hand-read against the Hebrew and Greek texts) added 34
pairings (basis `content-v2`: Ps 9, Jer 17, Prov 8) — 30 in pass 1
(2026-11-22) and 4 Jeremiah pairings in pass 2 (2026-11-24:
49:32→30:27, 50:44→27:44, 51:38→28:38, 51:55→28:55). Crosswalk now
24,858 rows. Cumulative paired share of the three books' orphans:
Psalms 415/787 MT and 415/792 LXX; Jeremiah 56/245 MT and 56/177 LXX;
Proverbs 114/162 MT and 114/138 LXX. Final residual: Ps 372/377,
Jer 189/121, Prov 48/24 — documented remainder (consumed counterparts
in `lxx_realign_r2_consumed.tsv`, 452 rows, report-only; verses absent
from the other tradition; below evidence), never forced. 244 rejected
round-2 proposals are banned by name in `lxx_realign_exclusions.json`.
Verified by SQL EXCEPT identity against the pre-pass backup (all other
tables unchanged; exactly the new rows added); `quick_check` ok.
Local DB only — no laptop/PostgreSQL ship. See `NOTATION_LEDGER.md`
§10 (LXX-REALIGN-R2).

### v2 normalization (2026-09-28, implementation draft under Kit's authorization)

`schema_v2.md` (design) + `schema_v2.sql` (DDL) + `migrate_v2.py` (migration, 66.9 s)
rebuild the corpus as a normalized database: every multi-value TEXT blob is
decomposed into ordered child tables, every lookup list is its own entity.

| Change | Before (v1) | After (v2) |
|---|---|---|
| Lexicon blobs | `lexicon` held 4 multi-value TEXT columns (`kjv_renderings`, `ylt_renderings`, `ylt_contexts`, `found_verses`) | `lexicon` header + `lexicon_kjv_rendering`, `lexicon_ylt_rendering`, `lexicon_ylt_context`, `lexicon_found_verse` (all `seq`-ordered; exact round-trip verified, 0 mismatches on 126,869 rows) |
| Morphology | one opaque `morphology` string per word (3,437 distinct patterns) | `morph_patterns` + `morph_segments` (7,552 parsed segment rows; OSHB morphhb code rules; `AT` on Aramaic די left `unparsed` — bare `T` has no documented type) |
| Strong's | comma-joined composites like `H01,H015` inside one column | `strongs` entity keeps the exact raw string; `strongs_components` stores the ordered verbatim components (3,783 rows from 1,865 composites) |
| Strong's source | free-text column (`oshb`, `oshb-split`, `kit`, blank) | `strongs_sources` entity, FK-checked (`CHECK (strongs IS NULL) = (strongs_source_id IS NULL)`) |
| Affix display | `*_disp` columns on `words` (transitively dependent on the form) | moved to `root_form` (FD-verified against the build) |
| Verse identity | `(book_num, chapter, verse)` repeated everywhere | `verses(verse_id)` entity; `words.verse_id` FK |
| `orig_word_id` | assumed unique | NOT unique in v1 (3 source ids each map to 2 rows: split/merged tokens 51399, 252785, 227963); kept as a plain import key with an index |

`word_id` is stable (required by the one-byte choice files). `unpointed`/`letters`
are preserved verbatim from v1; 129 candidate derivations are logged for review
only in `unpointed_letters_anomalies.json`, never applied. `migration_report.json`
holds the full verification record: 264,217 words, `v_words` 0 differing rows,
0 FK violations, 0 lexicon round-trip mismatches. `migrate_v2.py` also asserts
that re-joining each composite Strong's `strongs_components` rows in `seq`
order reproduces the raw `strongs` string exactly (1,865/1,865 pass).

Attribution: the WLC Hebrew text is public domain; the OSHB
lemma/morphology annotations (used for Strong's fill and morphology parsing,
pinned at `3d15126fb1ef74867fc1434be1942e837932691f`) are CC BY 4.0.

Diagrams: `er_diagram_v2.png/.svg` (from `er_v2.py`), `dfd_v2.png/.svg` (from
`dfd_v2.py`, level-0 DFD incl. deployment), `context_v2.png/.svg` (from
`context_v2.py`, level-0 context). The v1 diagrams are kept for the record.
Semantic review 2026-09-28 verified every relationship against `schema_v2.sql`
and corrected two ER errors (inverted WORDS→STRONGS_SOURCES markers;
LEXICON_YLT_CONTEXT wrongly targeting YLT_VERSES) — see NOTATION_LEDGER §11.

Staging: `website/app_v2.py` (env-configured: `APP_DB`, `BIBLE_DB`, `USER_DIR`,
`PORT`, `SCRIPT_NAME`) serves `bible_v2.db` byte-identically to v1 on 13
representative routes. On the laptop (`/opt/bible`): `bible_v2.db` is
bit-identical to the local build (SHA-256 `4cacd562…e579e282`); supervisord
program `bible-v2` serves it on 127.0.0.1:5058 behind Apache `/bible-v2`
(inserted before `/bible`), with a separate app DB and choice directory and
`SCRIPT_NAME=/bible-v2`, while live `/bible` → 127.0.0.1:5057 (`app.py` +
v1 `bible.db`) stayed untouched at that point (pre-cutover state — see the
live-cutover note below). Verified 2026-09-28: 13/13 routes 200 on the
internal port, 7/7 through the in-distro Apache proxy, live `/bible`
regression 200s, and the full write path (translation create, choice POST,
264,217-byte choice file, reading view, 69,647-line export — test data
removed afterward). The distro rebooted ~1 h after setup and both programs
self-recovered; post-reboot health re-verified. Direct external access from
this VM to the laptop was not reachable (curl 000/52), so no external claim
is made — the complete Apache proxy path was verified from inside the WSL
distro. **Live cutover DONE 2026-09-28 ~17:15 PDT** (Kit: "go live with it both
on github and on the laptop"): supervisord `bible` runs `app_v2.py` on
127.0.0.1:5057 with `BIBLE_DB=/opt/bible/bible_v2.db`; `/bible` + direct 5057
return 200; word/book/verse pages 200; the normalized corpus is now the
production corpus.

YLT word alignment (U-1, re-measured 2026-09-24): anchored-bridge method scores
precision 0.7941 / recall 0.4506 on a 30-verse hand-aligned gold set
(`eval/ylt_gold.tsv`, 770 pairs); corpus coverage 325,284/575,877 YLT tokens
mapped (56.4850%), 171,065/252,495 Hebrew words hit (67.7499%), per-book
41.25%–77.81%; `lexicon.ylt_renderings_computed` populated on 95,967/126,869
rows (75.6426%). Computed best-effort, NOT authoritative.

**YLT bridge re-run after U-10 (2026-10-17, YLT-BRIDGE-RERUN-AFTER-U10) —
gate abort, then RESOLVED by Kit's ruling the same day.** `build_ylt_align.py`
was ported to the v2 schema; the gold-set gate eval on `bible_v2.db` scored
anchored precision 0.7923 (351/443), recall 0.4558, H3068 drift 0 — initially
held against the v1 requirement of 0.7941. A pair-by-pair re-eval corrected
the comparison (v1: 347/437; v2 gained 4 true pairs, lost none), and Kit
accepted **0.7923 as the new v2 baseline**. The re-run was then applied:
`ylt_renderings` in `bible_v2.db` is now **339,153 rows / 171,911 distinct
Hebrew words hit** (+1,635 / −83 pairs vs the previous table), the lexicon
YLT renderings were rebuilt from it, and both tables were synced to the
website database. YLT remains computed best-effort, NOT authoritative — see
`NOTATION_LEDGER.md` §10 for the full record.

**Greek–Hebrew gloss bridge (2026-12-28, NOTATION_LEDGER.md §16).** The
full-canon Hebrew→LXX bridge was built per its design (Kit approved the
full build over the design's pilot recommendation). Stage 0 repaired the
verse crosswalk by content-anchored support (2,289 repairs, Psalms and
Jeremiah the bulk; the missing Ezra/Nehemiah crosswalk built new, 455
verses) and Stage 1 published the set-valued Dice-corrected seed
concordance (`hebrew_lxx_concordance`, 54,780 rows). The word-level
matcher was gated on 894 hand-aligned gold links: precision 0.9361
passed, recall 0.5570 failed the pre-registered 0.75 gate, so **no
machine alignment rows were applied** — `hebrew_lxx_alignment` contains
only the hand-aligned gold rows (method `gh-gold`). The failure is
decomposed in the build dossier (the KJV-pivot corroboration leg is
empty for books 1–39 in this DB; the F1 thresholds exclude a fifth of
true counterparts). Bridge outputs are COMPUTED best-effort, never
authoritative; the gold rows are CHECKED.

**Split-multi YLT conversion (2026-12-04, NOTATION_LEDGER.md §12).** The
135 maqqef-chain words whose Strong's was filled as a composite value
under the §12 split_multi_strongs ruling received their YLT follow-through
(`convert_split_multi_ylt.py`: the anchored bridge of `build_ylt_align.py`
restricted to those words, matching component-wise, insert-only, never
stealing a held YLT token position, H3068 guard retained; gold-set gate
lifted by Kit's 2026-12-04 ruling — anchored precision 0.7810 on the
expanded gold set is the accepted measurement). 40 of the 135 words were
repaired (+84 `ylt_renderings` rows labeled 'bridged'); the remaining 95
are the documented tagger-mismatch remainder (no component maps in-verse
to an unheld YLT token position), never guessed. Honest coverage,
re-measured: `ylt_renderings` 357,574 → **357,658 rows**; distinct Hebrew
words hit 176,470 → **176,510 of 264,217 (66.8049%)**; distinct bridged
YLT token positions 346,020 → **346,104**. YLT remains COMPUTED
best-effort, NOT authoritative; 'computed' labels unchanged.

**YLT alignment recall pass (2026-12-05, U-11, NOTATION_LEDGER.md §10).**
`build_ylt_recall_pass.py` bridged Hebrew words with zero YLT renderings
by matching still-unclaimed YLT tokens in the same verse against the
word's Strong's/BDB gloss headwords and its KJV rendering stems —
one-to-one only, position-window cap 0.20, H3068 guard retained, new
rows labeled `gloss-bridge`. Gold-set gate passed on a DB copy first
(combined anchored precision 0.7994 ≥ 0.7923 v2 baseline, H3068 drift
0); verification (`verify_u11.py`) ALL PASS on copy and live DB. Honest
coverage, re-measured: `ylt_renderings` 357,658 → **381,565 rows**;
distinct Hebrew words hit 176,510 → **200,417 of 264,217 (75.8532%)**;
distinct bridged YLT token positions 346,104 → **370,011**; per-book
hit-rate range 51.57%–88.22%. 63,800 words remain uncovered (no
in-verse evidence match), never guessed. YLT remains COMPUTED
best-effort, NOT authoritative; 'computed' labels unchanged. Local DB
only — no laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 2 (2026-12-19, U-12,
NOTATION_LEDGER.md §10).** `build_ylt_recall_pass2.py` extended the
U-11 pass to the 63,800 still-uncovered words with widened in-corpus
evidence only: root-family YLT renderings from
`lexicon_ylt_rendering`, and the gloss headwords / KJV stems of
root-family sibling words (a stem must be attested by at least two of
the three evidence families; content-word morph class only;
closed-class English tokens never claimed; no claims at all for H3068
words) — one-to-one only, position-window cap 0.20, new rows labeled
`gloss-bridge-r2`. Gold-set gate passed on a trial copy first
(combined anchored precision 0.8006 ≥ 0.7994, the U-11 operating
point; H3068 drift 0); verification (`verify_u12.py`) ALL PASS on
trial and live DB. Honest coverage, re-measured: `ylt_renderings`
381,565 → **383,647 rows**; distinct Hebrew words hit 200,417 →
**202,499 of 264,217 (76.6412%)**; distinct bridged YLT token
positions 370,011 → **372,093**; per-book hit-rate range
53.07%–88.94%. 61,718 words remain uncovered (classified in the
ledger: 38,575 non-content morph class, 13,822 evidence but no
unclaimed in-window token, 4,321 blank-Strong's, 2,967 H3068-guarded,
2,033 no widened evidence), never guessed. YLT remains COMPUTED
best-effort, NOT authoritative; 'computed' labels unchanged. Local
DB only — no laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 3 (2026-12-20, U-13,
NOTATION_LEDGER.md §10).** `build_ylt_recall_pass3.py` is round 2
verbatim except the relative-position window cap, widened stepwise
(0.30 / 0.40 / 0.50) under a gold-set gate: all three caps passed
(combined precision 0.8009 ≥ 0.8006, the U-12 operating point;
H3068 drift 0), so the widest, 0.50, was applied; new rows labeled
`gloss-bridge-r3`. Verification (`verify_u13.py`) ALL PASS on trial
and live DB. Honest coverage, re-measured: `ylt_renderings`
383,647 → **384,511 rows**; distinct Hebrew words hit 202,499 →
**203,363 of 264,217 (76.9682%)**; distinct bridged YLT token
positions 372,093 → **372,957**; per-book hit-rate range
54.30%–89.11% (as re-measured by verify_u13.py);
`lexicon_ylt_rendering` 250,048 → **250,675 rows** (110,452
groups). 60,854 words remain uncovered (38,575 non-content morph
class, 12,958 evidence but no unclaimed in-window token at cap
0.50, 4,321 blank-Strong's, 2,967 H3068-guarded, 2,033 no widened
evidence), never guessed. YLT remains COMPUTED best-effort, NOT
authoritative; 'computed' labels unchanged. Local DB only — no
laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 4 (2026-12-21, U-14 round 4,
NOTATION_LEDGER.md §10).** `build_ylt_recall_pass4.py` is round 3
verbatim except the relative-position window cap, widened stepwise
(0.60 / 0.75 / 1.00) under a gold-set gate: all three caps passed
(combined precision 0.8009 ≥ 0.8009, the U-13 operating point;
H3068 drift 0; round-4 stage added 0 gold predictions — disclosed,
gate evidence at the widened window is effectively nil), so the
widest, 1.00 (whole verse), was applied; new rows labeled
`gloss-bridge-r4`. Verification (`verify_u14r4.py`) ALL PASS on
trial and live DB. Honest coverage, re-measured: `ylt_renderings`
384,511 → **384,770 rows**; distinct Hebrew words hit 203,363 →
**203,622 of 264,217 (77.0662%)**; distinct bridged YLT token
positions 372,957 → **373,216**; per-book hit-rate range
54.69%–89.14% (as re-measured by verify_u14r4.py);
`lexicon_ylt_rendering` 250,675 → **250,881 rows** (110,536
groups). 60,595 words remain uncovered (38,575 non-content morph
class, 12,699 evidence but no unclaimed in-window token even at
cap 1.00, 4,321 blank-Strong's, 2,967 H3068-guarded, 2,033 no
widened evidence), never guessed. The +259 gain is below U-13's
+864 and falling, with the window at its maximum — the U-14
closing trigger is met on this evidence; U-14 itself is not
closed unilaterally (Kit's call). YLT remains COMPUTED
best-effort, NOT authoritative; 'computed' labels unchanged.
Local DB only — no laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 5 (2026-12-22, U-14 round 5,
NOTATION_LEDGER.md §10) — GATE FAILED, NO LIVE CHANGE.**
`build_ylt_recall_pass5.py` targeted the 38,575 uncovered
non-content morph-class words (outside {A,D,N,V}) with exact-token
evidence attested by ≥2 of 3 families (own gloss headwords, own KJV
tokens, root-family `lexicon_ylt_rendering` tokens), caps
0.20/0.30/0.50. Gold-set gate (trial copy, staged anchored → U-11 →
U-12 → U-13 → round 4 → round 5): combined precision 0.8006 /
0.7991 / 0.7967 at the three caps, all below the required 0.8009
operating point (H3068 drift 0), so the pass was NOT applied — the
live DB is md5-identical to its pre-pass backup
`bible_v2.db.bak-u14r5-pre`. Coverage unchanged: `ylt_renderings`
**384,770 rows**; distinct Hebrew words hit **203,622 of 264,217
(77.0662%)**. The non-content class is recorded as exhausted at
this evidence standard; the 60,595-word remainder stays classified
in NOTATION_LEDGER.md §10 U-14 round 5, never guessed. YLT remains
COMPUTED best-effort, NOT authoritative; 'computed' labels
unchanged. Local DB only — no laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 6 (2026-12-23, U-14 round 6,
NOTATION_LEDGER.md §10) — EXECUTED, GATE PASSED AT CAP 0.15.**
`build_ylt_recall_pass6.py` resumed round 5's non-content target
class with round 5's exact-token >=2-of-3-family evidence standard,
adding a duplicate-token competition guard (a token candidating for
>=2 uncovered words in a verse is claimed for none of them) and
extending the stepwise cap ladder downward. Round 5's gold false
positives were all duplicate-token collisions (H1931 'he' claims in
Isa 53). Gold-set gate (trial copy, staged anchored -> U-11 -> U-12
-> U-13 -> round 4 -> round 6): round-6 stage 6/6 true at caps 0.10
and 0.15, combined precision **0.8027 >= 0.8009** (H3068 drift 0);
caps 0.20/0.30/0.50 fail, as in round 5. Widest passing cap 0.15
applied: `ylt_renderings` **392,688 rows** (+7,918
`gloss-bridge-r6`); distinct Hebrew words hit **211,540 of 264,217
(80.0630%)**, up from 77.0662%. `verify_u14r6.py` ALL PASS
(re-derivation equal, no held positions stolen, no H3068 claims,
all other tables hash-identical, lexicon groups match
recomputation). The 52,677-word remainder stays classified in
NOTATION_LEDGER.md §10 U-14 round 6, never guessed; the
non-content class is not exhausted — the binding constraint is
now the gate arithmetic (base at the 0.8009 operating point, gold
exercising new stages with single-digit predictions). YLT remains
COMPUTED best-effort, NOT authoritative; 'computed' labels
unchanged. Local DB only — no laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 7 (2026-12-24, U-14 round 7,
NOTATION_LEDGER.md §10) — EXECUTED, GATE PASSED AT CAP 0.50.**
Gold set expanded first (the round-6 entry's prescribed fix):
11 hand-aligned verses from 9 new books added to
`eval/ylt_gold.tsv` (53 verses / 532 words / 1,201 pairs, validated
0 errors). `build_ylt_recall_pass7.py` kept round 6's target class,
exact-token >=2-of-3-family evidence and duplicate-token guard,
adding KJV-order anchoring (a unique KJV-position anchor may rescue
a guard-withheld token; otherwise it stays withheld). Gold-set
gate (trial copy, staged through round 6 over the expanded gold):
staged base **0.8161** (the new gold operating point); round-7
stage passed at every cap, widest passing cap 0.50 selected
(combined **0.8109 >= 0.8027**, H3068 drift 0) — disclosed: round-7
standalone gold precision at cap 0.50 is 4/10, so the pass stands
only at COMPUTED status. Applied: `ylt_renderings` **397,287
rows** (+4,599 `gloss-bridge-r7`); distinct Hebrew words hit
**216,139 of 264,217 (81.8036%)**, up from 80.0630%.
`verify_u14r7.py` ALL PASS on trial and live (re-derivation
equal, no held positions stolen, no H3068 claims, all other
tables hash-identical, lexicon affected groups match
recomputation, FK count unchanged at 176,042). The 48,078-word
remainder stays classified in NOTATION_LEDGER.md §10 U-14
round 7 (non-content 26,058, not exhausted), never guessed.
YLT remains COMPUTED best-effort, NOT authoritative; 'computed'
labels unchanged. Local DB only — no laptop/PostgreSQL ship,
no GitHub push.

**YLT alignment recall pass, round 8 (2026-12-25, U-14 round 8,
NOTATION_LEDGER.md §10) — GATE FAILED AT EVERY CAP; NO LIVE
CHANGE.** Gold set expanded first (the planned gate
strengthening): 9 hand-aligned verses from 8 new books added to
`eval/ylt_gold.tsv` (62 verses / 643 words / 1,442 pairs,
validated 0 errors). `build_ylt_recall_pass8.py` kept rounds
5–7's target class (uncovered non-content words), exact-token
≥2-of-3-family evidence, duplicate-token guard and KJV-order
anchoring, widening the window stepwise beyond round 7's cap
0.50 (caps 0.60 / 0.75 / 1.00). Gold-set gate (staged through
round 7 over the expanded gold; BOTH conditions required —
combined ≥ **0.8109** AND round-8 standalone ≥ round 7's
**0.4000**, H3068 drift 0): the expanded gold's staged base
measures 0.7828, and the round-8 stage added only false
positives at every cap (standalone 0.0000; combined
0.7804 / 0.7796 / 0.7772) — FAIL at every cap, so nothing was
applied (round-5 precedent); live DB md5-identical to backup
`bible_v2.db.bak-u14r8-pre`. Coverage unchanged:
`ylt_renderings` **397,287 rows**; distinct Hebrew words hit
**216,139 of 264,217 (81.8036%)**. The 48,078-word remainder
stays classified in NOTATION_LEDGER.md §10 U-14 round 8
(non-content 26,058, now gate-failed at the widened window —
a future round needs a new method element, not a wider
window), never guessed. YLT remains COMPUTED best-effort,
NOT authoritative; 'computed' labels unchanged. Local DB
only — no laptop/PostgreSQL ship, no GitHub push.

**YLT alignment recall pass, round 9 (2026-12-26, U-14 round 9,
NOTATION_LEDGER.md §10) — GATE FAILED AT EVERY CAP; NO LIVE
CHANGE.** Gold set expanded first: 8 hand-aligned verses from
8 new books added to `eval/ylt_gold.tsv` (70 verses / 766
words / 1,695 pairs, validated 0 errors).
`build_ylt_recall_pass9.py` kept rounds 5–7's target class,
exact-token ≥2-of-3-family evidence, duplicate-token guard and
KJV-order anchoring, and added the one new method element
round 8's entry prescribed: morphology-conditioned
closed-class evidence — a candidate token survives only if it
belongs to the closed-class English list for the word's own
OSHB morph class (`morph_segments`: preposition / pronoun /
conjunction / particle-subtype mappings; content segments admit
nothing; the direct object marker admits no token). Caps kept
at round 7's ladder 0.15 / 0.30 / 0.50 (round 8's wider windows
not retried). Live dry-run derivation yields 307 / 393 / 417
candidate rows, but the gold-set gate (staged through round 7
over the expanded gold; BOTH combined ≥ the staged base
measured on that gold, 0.7719, AND round-9 standalone ≥ round
7's **0.4000**, H3068 drift 0) failed at every cap: in staged
order the round-9 stage added 0 predictions, and in a
diagnostic run after the round-6 stage its standalone
precision was only 0.1667 (cap 0.30) / 0.1111 (cap 0.50) —
morphology conditioning at this granularity is not
precision-improving on gold. Nothing was applied (round-5/8
precedent); live DB md5-identical to backup
`bible_v2.db.bak-u14r9-pre`. Coverage unchanged:
`ylt_renderings` **397,287 rows**; distinct Hebrew words hit
**216,139 of 264,217 (81.8036%)**. The 48,078-word remainder
stays classified in NOTATION_LEDGER.md §10 U-14 round 9,
never guessed. YLT remains COMPUTED best-effort, NOT
authoritative; 'computed' labels unchanged. Local DB only —
no laptop/PostgreSQL ship, no GitHub push.

**U-14 CLOSED (2026-12-28, Kit's ruling: "Close U-14 on this
record").** Final coverage: `ylt_renderings` **397,453 rows**;
distinct Hebrew words hit **216,305 of 264,217 (81.8664%)**. The
47,912-word remainder stands classified in NOTATION_LEDGER.md
§10, never guessed. Rounds 8 and 9 failed at every cap; round
10 passed (thin gold exercise disclosed) and applied +166 rows;
round 11 failed at every cap with family #5 genuinely
exercised. U-14 reopens only on a genuinely new evidence source
whose standalone precision can approach the staged base — a
canon-wide Hebrew-to-LXX word alignment is the named candidate,
a project of its own, not a round. YLT remains COMPUTED
best-effort, NOT authoritative.

**YLT alignment recall pass, round 11 (2026-12-27, U-14 round 11,
NOTATION_LEDGER.md §10) — GATE FAILED AT EVERY CAP; NO LIVE
CHANGE.** Executed per the Kit-approved design
(`U14_ROUND11_DESIGN_2026-12-27.md`). Step-0 census first: of
the 25,892 remainder words, 657 have an exact-trigram source
occurrence covered by an eligible-provenance row (human-anchored
and early-round labels only — `bridged`, `propagated`,
`gloss-bridge`, `gloss-bridge-r2`, `gloss-bridge-r3`; rounds ≥ 4
excluded), 245 of them with the transferred token unclaimed
in-window at cap 0.50; the bigram fallback adds 162 in-window;
total reachable 407, above the design's 200-word floor. Gold set
expanded first: 32 hand-aligned verses across 17 books added to
`eval/ylt_gold.tsv` (110 verses / 1,319 words / 2,841 pairs,
validated 0 errors), chosen for phrase-transfer density; 12
further probed verses were dropped for Hebrew/YLT versification
offset or duplicated word records and never force-aligned.
`build_ylt_recall_pass11.py` kept families 1–4 exactly as round
10 and added family #5, cross-verse exact-phrase transfer
(trigram; bigram fallback = same following word only), and
family #6, verse-level LXX corroboration via `lxx_crosswalk` +
`lxx_words.gloss` (corroboration only — the design's premise
correction stands: no per-word LXX alignment exists for the
canon). Claim paths kept distinct: path A = the round-10 rule;
path B = family 5 + ≥1 of families 1–4 or 6. All standing
guards verbatim; caps 0.15/0.30/0.50 only. The gold-set gate
(staged through round 7 over the expanded gold; base 1,949
pred / 1,460 true = 0.7491) failed at every cap: cap 0.15 —
28 pred / 13 true, standalone 0.4643, combined 0.7451; cap
0.30 — 34/15, standalone 0.4412, combined 0.7438; cap 0.50 —
38/16, standalone 0.4211, combined 0.7428; H3068 drift 0 at
every cap. The pre-registered minimum exercise was met
(28/34/38 ≥ 25 — not a THIN outcome) and every prediction came
via path B, so family #5 was genuinely exercised: its
standalone precision clears the 0.4000 floor but sits far below
the staged base, so the combined-precision condition fails at
every cap. Nothing was applied (round-5/8/9 precedent); the
live DB md5 was re-verified unchanged. Coverage unchanged:
397,453 rows, 216,305/264,217 = 81.8664%. Remainder unchanged
at 47,912 (non-content class 25,892 now also recorded as
gate-failed under phrase transfer). U-14 remains open; closure
is Kit's call alone.

**YLT alignment recall pass, round 10 (2026-12-27, U-14 round 10,
NOTATION_LEDGER.md §10) — EXECUTED; GATE PASSED AT ALL CAPS
(THIN GOLD EXERCISE DISCLOSED); +166 ROWS.** Gold set expanded
first: 8 hand-aligned verses from 1 Chronicles and Ezra added
to `eval/ylt_gold.tsv` (78 verses / 929 words / 2,029 pairs,
validated 0 errors). `build_ylt_recall_pass10.py` kept rounds
5–7's target class and exact-token evidence and added evidence
family #4 — the empirical modal YLT rendering of the word's own
Strong's number (>50% share over ≥10 shipped aligned instances);
a claim requires ≥2 of 4 families including family 4. Caps
0.15 / 0.30 / 0.50 only; H3068 guard absolute. Gate passed at
every cap (round-10 stage 1 pred / 1 true, standalone 1.0000;
combined 0.7587 ≥ staged base 0.7585; H3068 drift 0) — disclosed:
the gold set exercises round 10 with a single prediction, so
precision evidence is thin. Applied +166 `gloss-bridge-r10`
rows; `verify_u14r10.py` ALL PASS on trial copy and live DB.
Coverage: `ylt_renderings` **397,453 rows**; distinct Hebrew
words hit **216,305 of 264,217 (81.8664%)**;
`lexicon_ylt_rendering` 255,926 rows / 112,856 groups. The
47,912-word remainder stays classified in NOTATION_LEDGER.md
§10 U-14 round 10, never guessed. U-14 is NOT closed — closure
remains Kit's call. YLT remains COMPUTED best-effort, NOT
authoritative; 'computed' labels unchanged.

## Website (built 2026-09-22, Flask + SQLite)

- Over each Hebrew word: a drop-down box for choosing that word's rendering.
- Drop-down options: the **KJV** rendering, the **Young's** rendering
  (COMPUTED via KJV-bridge word alignment — labeled "Young's (computed)" in the
  UI; see U-1 for honest coverage numbers), and **other** — user-defined, for
  the academic pass.
- Choosing word by word builds and saves the user's own translation (named
  translations; per-word choices persist as **one byte per word** in
  `website/user_data/translation_<id>.choices` — 264,217 bytes, byte at offset
  `word_id − 1` = the selected drop-down item number, 0 = default).
  Multi-value "Other" renderings live in `website/app.db` (`other_option` table).
- Browse: `/` books → `/book/<n>` chapters → `/chapter/<n>/<c>` verses →
  `/verse/<n>/<c>/<v>` words. Reading view `/reading/<tid>/<n>/<c>/<v>`;
  export `/export/<tid>`; word detail `/word/<wid>` (pointed/unpointed, letters,
  affixes (normalized U-7 `*_disp` display columns), root code, Strong's,
  renderings, contexts, verses).
- `bible.db` is opened read-only; all user data lives in `website/app.db`
  (`app_user`, `translation`, `other_option` tables — `website/schema.sql`) plus
  the per-translation byte files in `website/user_data/` (one byte per word;
  git-ignored, personal data stays local).
  Run: `cd website && ./venv/bin/python app.py`
  (port 5057).

## Diagrams

Text-first: `website/website_er.mmd` and `website/website_system.mmd` are the
diagram sources (Mermaid — renders live on GitHub below). The `.png`/`.svg`
copies are built from `website/website_diagrams.py` (matplotlib).

<!-- MERMAID-ER-START -->
```mermaid
%% Website database — entity-relationship diagram (app.db + choice files).
%% Text source of website/website_er.png/.svg. Rendered live on GitHub
%% from the ```mermaid fence in README.md.
%% The website's own storage. bible.db (corpus) stays read-only;
%% every word_id here points into bible.db words.
erDiagram
    APP_USER {
        int user_id PK
        string name
        string created_at
    }
    TRANSLATION {
        int translation_id PK
        int user_id FK
        string name
        string description
        string created_at
        string updated_at
    }
    OTHER_OPTION {
        int option_id PK
        int translation_id FK
        int idx "1-based creation order within the translation"
        string text
        string created_at
    }
    CHOICES_FILE {
        string path PK "translation_{id}.choices"
        int size_bytes "264217, one byte per Hebrew word"
        int byte_offset "word_id minus 1"
    }
    APP_USER ||--o{ TRANSLATION : "one user, many translations"
    TRANSLATION ||--o{ OTHER_OPTION : "multi-value Other options"
    TRANSLATION ||--|| CHOICES_FILE : "one choice file per translation"
```
<!-- MERMAID-ER-END -->

<!-- MERMAID-SYSTEM-START -->
```mermaid
%% Website — system diagram. Text source of website/website_system.png/.svg.
%% Rendered live on GitHub from the ```mermaid fence in README.md.
%% Three stores: bible.db is the read-only corpus;
%% app.db + choice files hold the user's work.
flowchart TB
    B["Browser (Kit)<br/>verse reader: Hebrew word by word<br/>drop-down per word: KJV · Young's · Other<br/>my translations · reading view · export"]
    F["Flask app — website/app.py<br/>GET /book /chapter /verse /word<br/>POST /choice — saves the drop-down item-number byte"]
    DB[("bible.db — read-only corpus<br/>books · words · kjv_words · ylt_verses<br/>kjv_renderings · ylt_renderings (computed)<br/>lexicon · root_entry / root_form / root_vowel")]
    ADB[("app.db — the user's work<br/>app_user · translation · other_option<br/>created on first run")]
    CF[["user_data/translation_{id}.choices<br/>264,217 bytes — one byte per Hebrew word<br/>byte offset = word_id − 1<br/>0 = default · byte N = drop-down item N"]]
    B -->|"HTTP"| F
    F -->|"reads"| DB
    F -->|"reads + writes"| ADB
    F -->|"reads + writes bytes"| CF
    DB --> DD["Drop-down data, per Hebrew word<br/>KJV renderings (word-aligned)<br/>Young's renderings (computed verse-by-verse alignment)<br/>Other: user-typed (academic pass)"]
    ADB --> OO["Other options (multi-value)<br/>one row per custom rendering, per translation<br/>each becomes a drop-down item"]
    CF --> BR["Byte → text resolution<br/>0 → Hebrew shown (no choice)<br/>KJV / Young's items → rendering<br/>Other items → option text"]
```
<!-- MERMAID-SYSTEM-END -->


## YLT Greek alignment study materials

The YLT lexicon validation work includes a companion field guide and case index for difficult Greek-to-YLT token and phrase alignments. These are research documents; shadow proposals are not production approvals.

- [YLT–Greek Alignment Field Guide](lexicon-validation/GREEK_ALIGNMENT_FIELD_GUIDE.md) — review method, recurring grammatical/phrase corner cases, and variant-aware safeguards.
- [YLT–Greek Alignment Case Index](lexicon-validation/GREEK_ALIGNMENT_CASE_INDEX.md) — 20 contextualized legacy-overlap cases, the historical 39-case subset, and the expanded current review queues.
- [Full 20-case positional-divergence report](lexicon-validation/LEGACY_POSITIONAL_DIVERGENCE_DECISIONS_20261106.md) — complete verse/Greek context, legacy position evidence, and classifications.
- [39-case contextual notes](lexicon-validation/GREEK_TOKEN_REVIEW_CONTEXT_NOTES_20261106.md) — full-verse grammatical assessments and proposal rationales.
- [Greek token disposition audit](lexicon-validation/GREEK_TOKEN_ALIGNMENT_DISPOSITION_AUDIT_20261107.md) and [dual-status queue](lexicon-validation/GREEK_TOKEN_ALIGNMENT_DISPOSITION_QUEUE_20261107.csv) — 20 additional confidence reviews, four orphaned proposed-status reconciliations, the Acts 21:8 phrase group, and the Acts 15:32 branch-dependent connective review; 38 alignment-level not_expressed dispositions (29 high, nine moderate) and one genuinely unresolved particle.
- [Revelation 7:2 dense phrase and variant case](lexicon-validation/REVELATION_7_2_DENSE_PHRASE_ALIGNMENT_CASE_20261107.md) — proposes YLT branch B ἀναβαίνοντα for “going up”, records seven phrase groups and the cross-verse λέγων→“saying” anchor, and preserves three legacy overlaps; Revelation 7:3 group 66:9 remains unresolved.
- [Revelation 7:2 endpoint validator](eval/validate_revelation_7_2_v15_endpoints.py) and [full v15 validator](eval/validate_ylt_profile_shadow_v15.py) — independently verify the Revelation 7:2 case and the 80-group/672-row profile.
- [Acts 21:8 branch-B and phrase-alignment case](lexicon-validation/ACTS_21_8_BRANCH_B_AND_PHRASE_ALIGNMENT_20261107.md) — proposes YLT branch B ἤλθομεν for “we came” (first-person plural), records seven phrase groups and four alignment-level not_expressed rows, and preserves legacy overlaps; Young's exact Received Text edition remains unconfirmed.
- [Acts 4:32 phrase case](lexicon-validation/ACTS_4_32_DENSE_PHRASE_ALIGNMENT_CASE_20261107.md), [endpoint validator](eval/validate_acts4_32_v16_endpoints.py), and [full v16 validator](eval/validate_ylt_profile_shadow_v16.py) — ten phrase-member proposals, one supplied “who” marked alignment-level not_expressed, and one preserved “he” legacy overlap; group 44:4 remains inherited provisional.
- [Revelation 9:20 dense phrase-alignment case](lexicon-validation/REVELATION_9_20_DENSE_PHRASE_ALIGNMENT_CASE_20261107.md) — 16 originally pending YLT tokens; 15 now have phrase-member proposals across 10 groups, while supplied “are” is alignment-level not_expressed.
- [Revelation 9:20 branch-dependency audit](lexicon-validation/REVELATION_9_20_VARIANT_DEPENDENCY_AUDIT_20261107.md) — verifies branch A/B sequence stability, corrects the direct dependency to the “neither” alignment at Greek position 13, and preserves the provisional reading.
- [Revelation 9:20 three-reading apparatus review](lexicon-validation/REVELATION_9_20_THREE_READING_APPARATUS_REVIEW_20261107.md) — adds the external οὐδέ reading, Young's Received-Text preface, and the unresolved exact TR edition question.
- [Revelation 9:20 YLT branch-A proposal](lexicon-validation/REVELATION_9_20_YLT_BRANCH_A_PROPOSAL_20261107.md) — proposes οὔτε from the Received-Text tradition for YLT “neither did reform”, while preserving the unresolved exact-edition caveat.
- [Acts 19:27 dense phrase, legacy conflict, and variant case](lexicon-validation/ACTS_19_27_DENSE_PHRASE_ALIGNMENT_CASE_20261107.md) — infinitive-chain phrase mapping, correction of εἰς→“to” to εἰς→“for”, retained legacy “be” conflict, and δέ/τε dependency.
- [1 Corinthians 5:11 dense phrase and variant case](lexicon-validation/FIRST_CORINTHIANS_5_11_DENSE_PHRASE_ALIGNMENT_CASE_20261107.md) — ten phrase-member proposals, two supplied English tokens, and proposed YLT branch B ᾖ for “may be” while KJV profile remains on A.
- [1 Corinthians 5:11 applied-proposal validation](lexicon-validation/VALIDATION_APPLIED_1CORINTHIANS_5_11_PROPOSALS_20261107.md) — verifies all 11 proposed endpoints, the two supplied-token dispositions, branch dependency, and preservation of legacy links.
- [Acts 26:20 dense phrase and variant case](lexicon-validation/ACTS_26_20_DENSE_PHRASE_ALIGNMENT_CASE_20261107.md) — nine phrase-member proposals, two supplied tokens in “to those in Jerusalem”, and proposed YLT branch B ἀπήγγελλον for “I was preaching” while KJV profile remains on A.
- [Acts 26:20 applied-proposal validation](lexicon-validation/VALIDATION_APPLIED_ACTS_26_20_PROPOSALS_20261107.md) — verifies nine unique phrase-member endpoints, the two supplied-token dispositions, and all three branch-dependent verbal phrase links.
- [YLT token-review queue triage and corner cases](lexicon-validation/YLT_TOKEN_REVIEW_QUEUE_TRIAGE_20261107.md) — v16 snapshot of 437 pending tokens; the current v17 queue has 431 rows and is re-exported separately.
- [YLT pending queue stratification](lexicon-validation/YLT_TOKEN_PENDING_QUEUE_STRATIFICATION_20261107.md) — surface frequencies, current status counts, and suggested review batches.
- [Acts 21:8 “Paul and his company” phrase review](lexicon-validation/ACTS_21_8_PAUL_COMPANY_PHRASE_REVIEW_20261107.md) — phrase-member candidates and preserved legacy overlap.
- [Acts 15:32 δέ/τε + καί variant review](lexicon-validation/ACTS_15_32_DE_KAI_VARIANT_ALIGNMENT_REVIEW_20261107.md) — stable καί → “and” proposal; branch-dependent particle remains unresolved.
Latest v17 full shadow validation: [final output](lexicon-validation/FINAL_VALIDATION_AFTER_ACTS21_8_V17.txt), with [reproducible validator](lexicon-validation/validate_ylt_lexicon_shadow_v17.py). v17 passes with 94 alignment groups and 695 alignment rows; production counts and all 31,102 stored embeddings remain unchanged.
- [Original 39-case queue snapshot](lexicon-validation/GREEK_TOKEN_REVIEW_QUEUE_20261106.csv), [historical 39-case post-proposal snapshot](lexicon-validation/GREEK_TOKEN_REVIEW_QUEUE_POST_EIGHT_PROPOSALS_20261106.csv), and [historical 31-row pending snapshot](lexicon-validation/GREEK_TOKEN_REVIEW_QUEUE_PENDING_20261106.csv) — distinct historical and current status snapshots.
- [Current Greek pending queue and dual-status disposition export](lexicon-validation/GREEK_TOKEN_ALIGNMENT_DISPOSITION_QUEUE_20261107.csv) — 32 Greek token-table pending rows, with alignment-level dispositions and confidence; only Acts 15:32 δέ remains unresolved at alignment level.
- [Five-verse YLT sequence and contextual review report](lexicon-validation/FIVE_VERSE_SEQUENCE_MATERIALIZATION_20261106.md) — John 8:6, Acts 3:3, Romans 16:27, Ephesians 6:24, and 1 John 2:23; shadow-only changes, phrase decisions, and validation results.
- [46-row contextual alignment ledger](lexicon-validation/FIVE_VERSE_CONTEXTUAL_ALIGNMENT_PROPOSALS_20261106.csv) — 42 proposals, three legacy overlaps, and one not-expressed article.
- [Fourteen phrase-group definitions](lexicon-validation/FIVE_VERSE_CONTEXTUAL_ALIGNMENT_GROUPS_20261106.csv) — preserves the multi-token and phrase-level relationships.
- [Final shadow validation output](lexicon-validation/FINAL_VALIDATION_AFTER_CONTEXT_REVIEW_20261106.txt) and [reproducible validator](eval/validate_ylt_profile_shadow_context_review_20261106.py).
- [Initial 45-token YLT pending snapshot](lexicon-validation/YLT_TOKEN_REVIEW_QUEUE_FIVE_NEW_VERSES_20261106.csv) — historical queue before contextual alignment review.
- [Current YLT pending queue](lexicon-validation/YLT_TOKEN_REVIEW_QUEUE_CURRENT_20261107.csv) — refreshed v17 row-level export of all 431 pending YLT tokens.
- [Historical YLT pending queue snapshot](lexicon-validation/YLT_TOKEN_REVIEW_QUEUE_CURRENT_20261106.csv) — 505 pending tokens at the earlier export.
- [Historical eight-token residual at the five-verse contextual milestone](lexicon-validation/YLT_TOKEN_REVIEW_QUEUE_FIVE_NEW_VERSES_PENDING_20261106.csv) — historical residual after that milestone's contextual proposals.
- [Post-eight-proposal queue](lexicon-validation/GREEK_TOKEN_REVIEW_QUEUE_POST_EIGHT_PROPOSALS_20261106.csv) and [reconciled queue](lexicon-validation/GREEK_TOKEN_REVIEW_QUEUE_RECONCILED_20261106.csv) — provenance and both review-status layers.
- [Function-word alignment milestone](lexicon-validation/FUNCTION_WORD_ALIGNMENT_MILESTONE_20261106.md) — 267 positions across 116 verse contexts; 228 candidate direct/phrase proposals and 39 retained cases.
- [Complete function-word review bundle index](lexicon-validation/FUNCTION_WORD_ALIGNMENT_COMPLETE_REVIEW_BUNDLE_20261106.md) — review dispositions and legacy-overlap cautions.
- [YLT variant-selection case index](lexicon-validation/YLT_VARIANT_SELECTION_CASE_INDEX_20261106.md) — 19 formerly unresolved groups: five verse-text selections now materialized, 13 paratext exclusions, and Revelation 7:3 still unresolved.

These materials preserve the distinction between the original 39-case review subset and the separate 267-position function-word review. The current shadow database has 32 Greek token rows with token-table status pending_review and 437 YLT token rows pending_review. Of those 32 Greek rows, 31 have alignment-level not_expressed dispositions and one remains unresolved; across all alignment rows there are 43 not_expressed dispositions (30 high confidence, thirteen moderate), eleven legacy-overlap rows, and one unresolved case (the branch-dependent particle in Acts 15:32). The shadow contains 88 alignment groups and 684 alignment rows. The YLT variant-selection ledger currently has 220 inherited provisional, nine proposed, 17 reviewed against translation, 14 not applicable to verse alignment, and one unresolved selection; see the [current 261-row ledger](lexicon-validation/YLT_PROFILE_VARIANT_SELECTIONS_CURRENT_20261107.csv). See the dual-status queue and [latest full validation](lexicon-validation/FINAL_VALIDATION_AFTER_ACTS_4_32_20261107.txt). The five-verse contextual ledger preserves 42 proposals, three legacy-overlap rows, and one not-expressed Greek article. No production database, legacy alignment, embeddings, vectorizer, API, or deployment changes were made.
