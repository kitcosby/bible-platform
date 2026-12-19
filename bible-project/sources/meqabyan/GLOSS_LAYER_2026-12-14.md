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
- `gloss_brief` follow-up (above) — DONE 2026-12-19, see the follow-up
  note at the end of this document.
- English rendering for books 93–95: still no PD text in hand; the
  Wikisource decision prep is a separate step, nothing ingested.

## Follow-up applied 2026-12-19 — `gloss_brief`

Kit approved the rule 2026-12-19: **the brief is the definition-head —
the gloss cut at its first `;` or `.` boundary (whichever comes
earlier), trailing whitespace trimmed.** The column is a mechanical
excerpt of `gloss`, labeled COMPUTED; it is derived data, never a
ruling, and no row's `gloss`, `route`, or `evidence` was altered.

- Column `gloss_brief` (TEXT) added to `meqabyan_gloss` and populated
  on exactly the glossed rows: 5,055 populated, 2,697 shortened,
  2,358 carried at full length (no delimiter, or the anomaly fallback
  below). NULL-gloss rows keep a NULL brief.
- Anomalies: 5 rows whose gloss begins with `;` (ታመሥጥ, ኢታመሥጥ,
  ወዘቀዳሜ, ዘቀዳሜ, ዘታመሥጥ) — the cut would yield an empty string, so
  those briefs carry the full gloss per the rule's fallback.
- Effect: mean length 706.6 → 20.2 chars; rows over 1,000 chars
  1,156 → 0. (The 1,472 figure in "Disclosed limits" above was the
  count at this layer's original build; 1,156 was the live count
  immediately before this apply, later batches having replaced some
  long Dillmann texts.)
- Discipline: trialled on a copy first (identical outcome), live
  backup `backups/bible_v2.db.bak-pre-glossbrief-20261219143810`,
  gates `foreign_key_check` 176,042 (baseline, zero delta) and
  `quick_check` ok; independent read-back recomputed every brief from
  its gloss per the rule (0 mismatches) and diffed the original ten
  columns against the backup (empty both directions).

## Follow-up applied 2026-12-19 — `gloss_brief` v2 cleanup

Kit approved the v2 cleanup rule 2026-12-19: **strip the gloss's
leading apparatus (part-of-speech/grammar abbreviations with their
periods, stem-class markers, balanced parenthetical form-notes,
leading `;`), then take the definition-head at the first `;` or the
first true sentence period — a period belonging to an abbreviation,
a book/source siglum, a single-letter initial, a gender/number
marker, a § reference, or a number/verse reference does not count.
A head ending inside an open parenthesis is extended to its closing
paren when it follows within 100 chars before any further boundary,
else the dangling fragment is dropped. If stripping leaves nothing,
the v1 brief is kept.** Still a mechanical COMPUTED excerpt; no
row's `gloss`, `route`, or `evidence` was altered — only
`gloss_brief` was recomputed.

- Applied live after a full trial on a copy (identical outcome).
  Backup `backups/bible_v2.db.bak-pre-briefcleanup-20261219145554`.
  Gates `foreign_key_check` 176,042 (baseline, zero delta) and
  `quick_check` ok; independent read-back recomputed every brief
  from its gloss per the v2 rule (0 mismatches) and diffed the
  original ten columns against the backup (empty both directions).
- Changed 2,559 of 5,055 briefs; 2,496 unchanged; 9 fallbacks kept
  their v1 brief (መኑ, ወመኑ — the gloss is the bare label `pron.`;
  ቀደመ, አብሎቶሙ, እመዝገቡ, ዘአሠነየ, ዘኢይቀብል, ዘዓሠነየ, ዘይግዕዞ — the
  stored gloss's own parentheses are unbalanced, so no clean head
  could be formed). Paren handling: 133 heads extended to the
  closing paren, 107 dangling fragments dropped.
- Effect (v1 → v2, same tail test throughout): apparatus-stem
  briefs (brief ending in a bare label — `subst`, `part`, `n`,
  `adv`, `pron`, …) 1,340 → 55; mid-parenthesis briefs 295 → 12;
  mean brief length 20.2 → 60.3 chars; briefs over 200 chars
  2 → 259; briefs over 1,000 chars 0 → 0. (The 1,342 figure quoted
  when the cleanup was proposed was the same test run a few hours
  earlier; the consistent recount of the v1 briefs at apply time
  is 1,340.) The mean grows because v1's briefs were mostly stubs:
  a v2 brief is the entry's complete first sense-segment.
- The 55 remaining apparatus-stem briefs are not truncations:
  8 are complete `q.v.` cross-references (counted only because
  they end in `v`), 30 are entries whose stored gloss contains
  nothing but a form note (`et fem.`, `plerumque m., raro fem.`,
  a cognate bracket + gender), and 17 are full first segments that
  happen to end with a citation's `rom.` edition marker or a
  gender tail. One residual: ነዌ's brief is cut at `fig.`
  (`figurative` was not in the exclusion set).
- The 12 remaining mid-parenthesis briefs are likewise source
  artifacts: 5 fallbacks above, and 7 rows (ልሁኵት, the ምርኣተ
  family) whose stored gloss text itself ends mid-parenthesis —
  the gloss, not the brief, is truncated in the source data.
- Abbreviation sets: the approved named set plus logged additions
  attested in this corpus — stripping: `ag` (agens), `refl`,
  `separ`, `partic`, `praepos`, `propr`, `intransit`, `pronom`,
  `neg`, and grammatical labels (`subj`, `infin`, `imperf`, `perf`,
  `acc`, `dat`, `abl`, `fut`, `indic`, `imperat`, `nomin`, `plur`,
  `nom`, `verb`, `neutr`, `transit`, `intr`, `reflex`, `denom`,
  `abs`, `absol`, `st`, `pr`, `m`, `f`); period-exclusion only:
  `thes`, `vic`, `seq`, `cfr`, `cf`, `sc`, `ed`, `fol`, `var`,
  `dupl`, `opp`, `suff`, `col`, `tr`, `apocr`, `transl`, `amh`,
  `ho`, `al`, `rom`, `cod`, `mus`, `lex`, `hist`, `tit`, `auct`,
  `mss`, `annot`, `sec`, `caet`, `nov`, `vers`, `constr`, `id`,
  `lit`, `rad`, `quadril`, `quadrl`, `peregr`, `signif`, `proleg`,
  `comm`, `deriv`, `inus`, `spec`, `vgl`, `praed`, `lin`, `gr`,
  `hom`, `etc`, `aeth`, `arab`, `hebr`, `syr`, `graec`; plus the
  capitalized sigla (books, authors, sources) harvested from a
  census of the live glosses (capitalized token before `.`,
  frequency ≥ 10; `Ad` removed by hand). Real sentence-ending
  words (`est`, `videtur`, …) were deliberately kept out.
- Two disclosed implementation refinements: (1) if the post-strip
  text opens with a `[...]` cognate bracket, the delimiter scan
  starts after its matching `]` (the bracket stays in the brief) —
  without it, brackets produced stubs like `[amh. id.`; broader
  depth tracking was tried and rejected on dry-run evidence (it
  ballooned briefs: mean up to 80 chars, 20 over 1,000);
  (2) an orphaned leading `:`/`,` separator (left by a strip, or
  heading a stored continuation fragment) is consumed.
- Honest limits: a brief is the entry's first segment, whatever
  that segment holds. Where Dillmann's first segment is a
  discursive etymology (አምላክ and family, 443 chars — the
  definition `Deus` begins the next sentence; በኃይሉ, 657 chars of
  compound-title forms; the ትሠውእ family, a 545-char etymological
  bracket), the brief is that discussion, not the definition.
  Where the first segment is a paradigm or form listing (አቃቤሁ),
  the brief is the paradigm. These follow the approved rule
  exactly; they are disclosed here, not silently excepted.
- Scripts: `~/workspace/meqabyan-gloss-work/gloss_brief_v2.py`
  (rule + sets), `apply_brief_cleanup.py`,
  `verify_brief_cleanup.py`, `dryrun_brief_v2.py`.

## gloss_brief v3 — definition-hunt refinement (2026-12-19)

Applied 2026-12-19 (Kit: "continue to try to clean this dirty
data"). Backup: `backups/bible_v2.db.bak-pre-briefv3-20261219151423`.
Gates after apply: foreign_key_check = 176,042 (unchanged),
quick_check ok. Only `gloss_brief` changed (262 rows); the
non-brief columns diff against the backup is empty and every
gloss text is byte-identical. Verified by independent read-back
(`verify_brief_v3.py`: every live brief equals the v3 recompute;
changed rows confined to the two target classes).

- Class 1 — definition hunt (631 rows): a v2 brief over 200 chars,
  or opening with a cognate bracket, or with a bracket spanning
  ≥ 40% of it, or carrying paradigm labels (Subj./Imperf./Infin./
  Imp./Perf./Juss.) or etymology markers (deriv*/cogn*/etym*). For
  these rows only, the hunt takes the first segment (the segment
  itself, or up to 3 segments forward) whose head reads as a
  definition — a Latin/English definition word or phrase, not
  apparatus, not a Ge'ez form listing, not a citation, not a
  cognate bracket — cut by v2's rules. A landed candidate must be
  shorter than the v2 brief and carry no edition/translation
  citation markers. Outcomes: 164 extractions from segment 1, 261
  rows where segment 1 already was the definition (brief kept or
  completed by the class-2 recompute), 33 landings in segments
  2–4, 30 candidates rejected by the citation guard, 142 no-land
  (v2 brief stands).
- Class 2 — abbreviation-cut stragglers (65 rows): every token at
  which a v2 brief was cut was censused by hand against its gloss.
  Additions to the v2 sets, all logged in the script header —
  period-exclusion only: `fig, ann, ex, alt, scil, semit, sanscr,
  amhar, lat, radd, script, par, sp, cognom, regul`; stripping +
  exclusion: `numer, dem, trans, intrans, insepar, quinquel,
  collect, prop`; book sigla `Job, Judith`; plus a pattern rule —
  folio references (`47v`, `25ra`, `33vb`, …) are never sentence
  ends — and `{`/`}`/guillemets added to the token separators.
  Deliberately NOT added (genuine sentence ends in this corpus):
  `est, abiit, accepit, urbs, gens, insula, peccata, nominatur,
  supra, mons`, and proper nouns closing name glosses. Type case
  ነዌ: v2 stopped at `fig.` (38 chars); v3 gives the full first
  segment (176 chars, ending at the `(tr.)` citation boundary).
  Worst stub fixed: ኢለነፍስ, v2 `prop` (4 chars) → the full
  definition (174 chars).
- Named cases: አምላክ / አምላክከ / በአምላኮ (443) → `Deus , ὁ θεός`
  (13). ኀደገ (465) → `relinquere ( verlassen , zurücklassen ,
  hinterlassen ) discedere ab aliquo, c. Acc. pers. vel loci:
  መካነከ፡ ኢትኅድግ፡ Koh. 10,4` (122). No-land, v2 kept and
  disclosed: በኃይሉ (657 — the following segments are citations
  and further sub-entries, none a definition head); አቃቤሁ and
  the ሀለወ family (the paradigm brief, 79 chars, stands — the
  definition `Significat: esse, existere` sits 4+ segments
  forward, beyond the approved 3-segment budget); ትሠውእ family
  (545 — the definition `sacrificare , sacrificium facere` is
  inside segment 1, attached to the etymological bracket; the
  hunt cannot shorten the segment without discarding it whole).
- Excluded row: ሄጰ keeps its v2 brief. Its stored gloss is
  itself truncated mid-phrase in the source (it ends `] jaculando
  a`); extraction would strip the explanatory bracket and leave
  the fragment. The truncation is catalogued in the Part B dirt
  inventory.
- One tuning round was used (dry-run findings, all logged in the
  script): bare citation segments (`Job 15,34`) passed the head
  test — a citation-head pattern now rejects them; stub
  candidates under 4 chars are rejected (ስእንከ's `ma`); `nonnisi`
  and `indem` joined the discourse heads.
- Known residue, disclosed: of the 262 changed briefs, about 10
  landings are grammar/usage notes rather than definitions
  (ወስእንዎሙ `magis frequentant ኢይክል፡)`; ወበትእዛዝየ `rarius fem.`;
  ዖሩ, an orthography note; ያሌዕል, a form note; ወጠይቅ / ይወድዩ,
  a construction note ending mid-word; the ዲበ family,
  `antiquitus ዲቤ፡`). One class-2 row, ወይትሌዓል, extends past
  `fol. 47v` into the supplement dump that follows in its gloss
  (265 chars) because that gloss's segment never terminates
  cleanly — the gloss itself is Part B material.
- Stats: briefs > 200 chars 259 → 193; mean length 60.3 → 56.8;
  apparatus-stem briefs 55 → 55; unbalanced-parenthesis briefs
  12 → 12 (those 12 are source-gloss truncations, see Part B).
- Scripts: `~/workspace/meqabyan-gloss-work/gloss_brief_v3.py`
  (rule + sets + tuning log), `gloss_brief_v2_orig.py` (pristine
  v2, for the verifier), `apply_brief_v3.py`, `verify_brief_v3.py`,
  `dryrun_brief_v3.py`, `census_brief_v3_class2.py`.

## Follow-up applied 2026-12-19 — mechanical cleanup of dirt classes 6 + 10

Kit ruled 2026-12-19 07:26 PT: "Rule the two mechanical classes (markup + gloss_lang) for cleanup" — classes 6 and 10 of `~/workspace/meqabyan-gloss-work/GLOSS_DIRT_INVENTORY_2026-12-19.md`. This is the first pass since the layer's build that edits stored `gloss` text, and it does so only under this ruling; the mapping table below is the complete record of what the ruling was taken to cover. Pre-apply backup: `backups/bible_v2.db.bak-pre-mechcleanup-20261219153255`. Dry-run on a DB copy first (verified identical outcome), then the live apply; independent read-back: exactly the 470 manifested rows changed, confined to the manifested columns, every other row byte-identical; `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. Gloss CSV regenerated (9,276 rows; glossed 5,055 forms / 14,861 tokens, matching the live DB).

### Class 6 — `{...}` conversion markup (139 forms, 176 occurrences, 64 distinct tokens)

Treatment per token's evident function. The braces are DillmannData conversion artifacts, not Dillmann's text: `{sic}` becomes the standard editorial marker `[sic]`; every other token is unwrapped to its content (stripped of the braces and of brace-padding whitespace), the content itself preserved verbatim. No token required interpreting content, so there were **no class-6 exclusions**. Rows whose gloss changed had `gloss_brief` recomputed by replaying the exact v1→v2→v3 chain (the chain was first validated by reproducing all 5,055 stored briefs on unchanged glosses — note it must run the v2 stage from `gloss_brief_v2_orig.py`, since `gloss_brief_v3` mutates `gloss_brief_v2`'s sets on import); 22 of the 139 rows' briefs changed as a consequence.

| Token | Treatment | Replacement | Occ. | Forms |
|---|---|---|---|---|
| `{sic}` | marker | `[sic]` | 30 | 18 |
| `{er freute sich zu thun}` | unwrap | `er freute sich zu thun` | 10 | 10 |
| `{DiL παρορᾷν}` | unwrap | `DiL παρορᾷν` | 7 | 7 |
| `{DiL παρασιωπᾷν}` | unwrap | `DiL παρασιωπᾷν` | 7 | 7 |
| `{ihn selbst}` | unwrap | `ihn selbst` | 7 | 7 |
| `{ Vid. etiam II ገደለ፡}` | unwrap | `Vid. etiam II ገደለ፡` | 5 | 5 |
| `{— ja doch}` | unwrap | `— ja doch` | 5 | 5 |
| `{...}` | unwrap | `...` | 5 | 5 |
| `{ bis es vorüber ist }` | unwrap | `bis es vorüber ist` | 5 | 5 |
| `{ Clem. 238f.}` | unwrap | `Clem. 238f.` | 4 | 4 |
| `{ 1 Reg. 3,22}` | unwrap | `1 Reg. 3,22` | 4 | 4 |
| `{über sich}` | unwrap | `über sich` | 4 | 4 |
| `{darüber hin}` | unwrap | `darüber hin` | 4 | 4 |
| `{ seq. እስመ፡ Lud. 13,14 }` | unwrap | `seq. እስመ፡ Lud. 13,14` | 4 | 4 |
| `{vid.}` | unwrap | `vid.` | 3 | 2 |
| `{ 3 Reg. 2,32}` | unwrap | `3 Reg. 2,32` | 3 | 3 |
| `{ḥāǧǧ}` | unwrap | `ḥāǧǧ` | 2 | 2 |
| `{ 4 Esr. 8,47}` | unwrap | `4 Esr. 8,47` | 2 | 2 |
| `{DiL ἐρευνᾷν}` | unwrap | `DiL ἐρευνᾷν` | 2 | 2 |
| `{DiL ἐξερευνᾷν}` | unwrap | `DiL ἐξερευνᾷν` | 2 | 2 |
| `{DiL ἐρωτᾷν}` | unwrap | `DiL ἐρωτᾷν` | 2 | 2 |
| `{DiL ἐπερωτᾷν}` | unwrap | `DiL ἐπερωτᾷν` | 2 | 2 |
| `{ Rom. 3,22}` | unwrap | `Rom. 3,22` | 2 | 2 |
| `{ ሶቤ፡}` | unwrap | `ሶቤ፡` | 2 | 2 |
| `{ utinam }` | unwrap | `utinam` | 2 | 2 |
| `{400,000 Mann von Israel}` | unwrap | `400,000 Mann von Israel` | 2 | 2 |
| `{ እኁሁ፡}` | unwrap | `እኁሁ፡` | 2 | 2 |
| `{bis wohin?}` | unwrap | `bis wohin?` | 2 | 2 |
| `{sich belaufen auf}` | unwrap | `sich belaufen auf` | 2 | 2 |
| `{of vid. ሜጠ meṭa}` | unwrap | `of vid. ሜጠ meṭa` | 2 | 2 |
| `{should be ‘mir’}` | unwrap | `should be ‘mir’` | 2 | 2 |
| `{ I,2}` | unwrap | `I,2` | 2 | 1 |
| `{ ውእቱ፡}` | unwrap | `ውእቱ፡` | 2 | 2 |
| `{so bald als}` | unwrap | `so bald als` | 2 | 2 |
| `{LB}` | unwrap | `LB` | 2 | 2 |
| `{ ከብደ፡}` | unwrap | `ከብደ፡` | 2 | 2 |
| `{ ኢትኅሥሥ፡ አጽሕልተ፡ Sir. 34,14}` | unwrap | `ኢትኅሥሥ፡ አጽሕልተ፡ Sir. 34,14` | 2 | 2 |
| `{sie warteten geduldig}` | unwrap | `sie warteten geduldig` | 1 | 1 |
| `{ ሰካሪ፡ እምሐሩረ፡ ወይን፡ Phlx. 106 }` | unwrap | `ሰካሪ፡ እምሐሩረ፡ ወይን፡ Phlx. 106` | 1 | 1 |
| `{vid. ደቂቅ፡}` | unwrap | `vid. ደቂቅ፡` | 1 | 1 |
| `{ ሠቀት፡}` | unwrap | `ሠቀት፡` | 1 | 1 |
| `{ fem. }` | unwrap | `fem.` | 1 | 1 |
| `{; Marc. 9,26 diu Lev. 25,36 }` | unwrap | `; Marc. 9,26 diu Lev. 25,36` | 1 | 1 |
| `{vid. አውሎግያ}` | unwrap | `vid. አውሎግያ` | 1 | 1 |
| `{123}` | unwrap | `123` | 1 | 1 |
| `{ et I,2}` | unwrap | `et I,2` | 1 | 1 |
| `{ stirps I,2}` | unwrap | `stirps I,2` | 1 | 1 |
| `{DiL: Hen. 24. 3}` | unwrap | `DiL: Hen. 24. 3` | 1 | 1 |
| `{ Jsp. p. 333 vid. ጠቢብ፡}` | unwrap | `Jsp. p. 333 vid. ጠቢብ፡` | 1 | 1 |
| `{ N.F. rom.}` | unwrap | `N.F. rom.` | 1 | 1 |
| `{of vid. ሠጸረ śaṣṣara}` | unwrap | `of vid. ሠጸረ śaṣṣara` | 1 | 1 |
| `{vid. አበየነ}` | unwrap | `vid. አበየነ` | 1 | 1 |
| `{ ወበርበረ፡ ማኅፈደ፡ Job 20,19;}` | unwrap | `ወበርበረ፡ ማኅፈደ፡ Job 20,19;` | 1 | 1 |
| `{of vid. ሠረጸ śaraṣa}` | unwrap | `of vid. ሠረጸ śaraṣa` | 1 | 1 |
| `{of vid. ሤመ śema}` | unwrap | `of vid. ሤመ śema` | 1 | 1 |
| `{ Kuf. 16;}` | unwrap | `Kuf. 16;` | 1 | 1 |
| `{ ልብከ፡}` | unwrap | `ልብከ፡` | 1 | 1 |
| `{mǝg}` | unwrap | `mǝg` | 1 | 1 |
| `{ contemtione}` | unwrap | `contemtione` | 1 | 1 |
| `{of vid. ሠርዐ śarʿa}` | unwrap | `of vid. ሠርዐ śarʿa` | 1 | 1 |
| `{of vid. ሣቀየ śāqaya}` | unwrap | `of vid. ሣቀየ śāqaya` | 1 | 1 |
| `{should be ‘dans le...’}` | unwrap | `should be ‘dans le...’` | 1 | 1 |
| `{beta barakat}` | unwrap | `beta barakat` | 1 | 1 |
| `{ ደመ፡ በለስ፡ Jes. 38,21 var.}` | unwrap | `ደመ፡ በለስ፡ Jes. 38,21 var.` | 1 | 1 |

After the apply, the class-6 detector (`{` + 1–30 chars + `}`) finds **zero** remaining hits in glossed rows. Out of scope and untouched, noted for the record: 85 glosses also carry longer brace spans (>30 chars, e.g. `{1 Thess. 3,4: cfr. Weninger, Verbalsystem p. 271, n. 430}` on the ሀለወ family) — the same artifact family, but outside the inventory's class-6 detector and outside this ruling; they await their own census/ruling.

### Class 10 — `gloss_lang` metadata (331 NULL rows filled; 8 `translit` rows excluded)

All 331 glossed rows with `gloss_lang` NULL were filled **`en`**. Determination was per the build convention recorded at the head of this document (Kit's rulings in English; Leslau in English; Dillmann entry text in Latin) applied to each row's actual text: the 331 rows (routes kit_ruling 68, pace_high 258, cascade_chain 4, pace_cascade 1) are all short English glosses (max 158 chars; a marker scan for Latin/Dillmann apparatus — `subst.`, `vid.`, `gramm.`, `col.`, «» — trips on none of them). Post-apply distribution on glossed rows: `la` 2,614 · `en` 2,433 (2,102 + 331) · `translit` 8 · NULL 0.

**Excluded (8 rows):** the `gloss_lang = 'translit'` rows (አብለክሙ, እምደብረሲና, ወበአውግሪሆሙ, ወበደብረሲና, ወኢመነንከ, ዘሞዓ, ዮፍታሔ, ጕንዳ — all route `name`) were left unchanged. Their glosses are pure transliterated proper names; `translit` is the accurate value for them, the convention offers no `la`/`en` determination for a transliteration, and the dirt inventory itself records them as not a defect (consistent with Kit's 2026-12-19 name ruling). If they are ever to be recoded, that is a separate ruling, not a mechanical correction.

Scripts: `~/workspace/meqabyan-gloss-work/build_mechcleanup_manifest.py` (census, mapping, chain validation), `apply_mechcleanup.py`, `verify_mechcleanup.py`, `analyze_mechcleanup.py`; manifest: `mechcleanup_manifest.json`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Class-5 cleanup (supplement/entry dumps demoted to evidence)

Kit's direction 2026-12-19: class 5 of `~/workspace/meqabyan-gloss-work/GLOSS_DIRT_INVENTORY_2026-12-19.md` (supplement/entry dumps inside the gloss field, 528 forms / 1,138 tokens) was prepared in parallel with the classes 6+10 mechanical apply and applied serially right behind it, under the prep manifest's re-base protocol. Treatment (the ይትሊዓል precedent from the 2026-12-19 carve-outs): for the 511 sub-pattern-5a rows (every gloss carries exactly one `||` with a signal-carrying supplement tail), the dump after the `||` comes out of the gloss field and is appended to the row's evidence under the marker `[Class-5 cleanup 2026-12-19: supplement/entry dump demoted from the gloss field to evidence (ይትሊዓል precedent): …]`; the gloss keeps the verified Dillmann definition head before the `||`, and `gloss_brief` is recomputed on the kept head (v1→v2→v3 chain, v2 stage from `gloss_brief_v2_orig.py`). The 17 sub-pattern-5b exclusions (entire gloss is supplement text; no pre-dump definition to keep) received no action in any case.

**Re-base against the post-mechcleanup live DB** (`rebase_class5.py`; per-row sha256 of gloss and evidence vs the prep manifest): branch (a) both hashes matched — **467 rows**, applied as manifested. Branch (b) gloss hash moved by the classes 6+10 `{...}` unwrap — **44 rows**, each re-derived from the live gloss (split at the single `||`, definition test on the head, brief recomputed on the kept head, dump appended to the live evidence); all 44 still classified as class 5 and passed the definition test, so none were skipped. Branch (c) evidence-only move — **0 rows**. Skips: **0**.

Pre-apply backup: `backups/bible_v2.db.bak-pre-class5-20261219154808`. Trialled whole on a DB copy first (verified identical outcome; copy deleted), then the live apply in a single transaction with per-row hash asserts. Independent read-back (separate process): exactly the 511 planned rows changed, confined to `gloss`/`evidence`/`gloss_brief`, every evidence change a pure append of marker + dump, all other rows byte-identical to the backup; `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. Post-apply class-5 detector re-run: only the 17 exclusions remain.

**Stats** (before = live state after the mechcleanup, hence small deltas vs the prep dry-run figures): class-5 glosses over all 528 forms — mean length 1,648.5 → 1,141.3 chars, median 1,181.0 → 857.5, >5,000 chars 14 → 2, >1,000 chars 311 → 234, total 870,389 → 602,597 chars. Dump text moved from gloss to evidence: 265,748 chars. Briefs recomputed on the kept heads: 10 of 511 changed. Gloss CSV regenerated (9,276 rows; glossed 5,055 forms / 14,861 tokens, matching the live DB); the CSV diff vs its pre-apply state is confined to the 511 rows' `gloss`/`evidence`.

Scripts: `~/workspace/meqabyan-gloss-work/rebase_class5.py`, `apply_class5.py`, `verify_class5.py`, `regen_gloss_csv.py`; prep: `prep_class5.py`, `class5_lib.py`, `class5_manifest.json`; re-based plan: `class5_apply_plan.json`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Dirt Batch 1, HIGH items (dirt-set cleanup)

Kit's ruling 2026-12-19 08:01 PT: "blanket approval for all the highs" — every HIGH-recommendation fix in the dirt set is ruled as recommended. This apply covers the 12 HIGH items of Dirt Batch 1 (dossier `~/workspace/meqabyan-gloss-work/DIRT_BATCH01_2026-12-19.md`); the batch's 3 MEDIUMs (ወዘቀዳሜ, ዘቀዳሜ, ወይክዕው) were not touched and await Kit's individual rulings. Fix texts applied as written in the dossier. Superseded gloss text is preserved verbatim in each row's evidence under a dated `[Dirt Batch 1 cleanup 2026-12-19: …]` note — nothing was silently destroyed. `gloss_brief` recomputed for every changed row via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`; the chain was first validated by reproducing the stored briefs of all 15 batch rows exactly).

**Class 1 — citation fragments replaced with the stem definition (Dillmann n1187, አምሠጠ II,1):** ታመሥጥ → "escape, flee, slip away" · ኢታመሥጥ → "not escape, flee" · ዘታመሥጥ → "who/that escapes, flees". The Synaxarion fragment from n12094 is preserved in each row's evidence. `gloss_lang` la→en on all three.

**Class 9 — 300-char extraction-cap completions (verbatim from `tables/dillmann/dillmann_entries.csv`; stored gloss asserted byte-identical to the entry's first 300 chars before appending):** አመገበከ and ዘአመገበከ — entry n1599 restored to its full 721-char Dillmann portion (421-char completion); the entry's `||` supplement tail (211 chars of supplement text — the dossier's "214" counts the `|| ` separator) demoted to evidence under the class-5 precedent. አንጠየኒ — n5258, +209 chars → 509. ወረሰዋ — n6518, +853 chars → 1,153. ዳኅፅ — n8040, +211 chars → 511 (recovers the final sense "abortus"). Briefs and `gloss_lang` unchanged on these five (the definition head lies inside the first 300 chars).

**Class 3 — cross-reference-only glosses backfilled from the target entries (pointer text preserved verbatim in evidence; `gloss_lang` la→en):** ዘእንበለ (57 tok) → "except, without, unless" (Dillmann n5735) · ለእመ (32 tok) → "if" (n5436) · ዚአሁ (18 tok) → "his, its; his own" (n7443) · ዘከመ (10 tok) → "as, just as; how, according to what" (n6045).

Pre-apply backup: `backups/bible_v2.db.bak-pre-dirtbatch1-20261219160317`. Single transaction, with a pre-apply assertion that every live row still equalled the manifest's recorded old values. Independent read-back (separate process, whole-table diff vs the backup): exactly the 12 manifested rows changed, confined to `gloss`/`gloss_lang`/`evidence`/`gloss_brief`; the 3 MEDIUM rows and all other rows byte-identical. Gates: `quick_check` ok; `foreign_key_check` 176,042 (baseline, zero delta). Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens (items 12–15 were already counted as glossed — their pointer glosses were non-NULL). Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB; CSV content verified against the live DB on all 15 batch rows).

Scripts: `~/workspace/meqabyan-gloss-work/build_dirtbatch1_manifest.py`, `apply_dirtbatch1.py`, `verify_dirtbatch1.py`, `regen_gloss_csv.py`; manifest: `dirtbatch1_manifest.json`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Dirt cleanup HIGH group (full graded manifest, batches 2–27 set)

Kit's authority: blanket approval for all HIGH-recommendation dirt fixes (2026-12-19 08:01 PT) + the three-group ruling (08:05 PT: "apply these in three groups the high, the medium and the residue"). Source: the graded manifest `~/workspace/meqabyan-gloss-work/DIRT_FULL_MANIFEST_2026-12-19.json` (263 graded forms from the batches 2–27 partition of the dirt large set; census in `full_manifest_stageA.json`). The HIGH group is **103 forms / 266 tokens**, disjoint from Dirt Batch 1's 12 rows. Three kinds:

- **(a) Verbatim fixes applied as written — 44 rows / 54 tokens.** Class 3: 13 cross-reference-only glosses backfilled from their target entries, pointer text preserved verbatim in evidence. Class 4: 15 excerpt glosses restored to the full in-house Dillmann entry text (6 gloss-only, 9 with the manifested evidence append). Class 7: 16 truncated-tail glosses restored the same way (13 gloss-only, 3 with evidence append). Evidence appends total 7,383 chars; superseded text is preserved in evidence wherever the manifest's pattern requires. `gloss_brief` recomputed on every changed gloss via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`; the chain was first validated by reproducing the stored briefs of all 5,011 glossed rows outside the write set exactly) — 33 of the 44 briefs changed. `gloss_lang` unchanged (the manifest specifies no change).
- **(b) Verified no-change closures — 57 rows / 210 tokens.** Stored glosses byte-identical to their complete Dillmann entries (the class-7 truncated-tail proxy's false positives); no write — they close by this record only.
- **(c) 5b members graded HIGH no-change — 2 rows (ወየኀድጉ, ዘይምህኮሙ; 1 token each).** No write. Only their truncation question is closed; their 5b membership still awaits Kit's class-wide ruling and they are NOT marked closed.

**Skips: 0** — every HIGH row's live gloss and evidence still equalled the manifest's census text at apply time (asserted per row inside the transaction; any mismatch would have been skipped and reported, never blind-overwritten).

Pre-apply backup: `backups/bible_v2.db.bak-pre-dirthigh-20261219161344`. Single transaction. Independent read-back (separate process, whole-table diff vs the backup over all columns): exactly the 44 planned rows changed, confined to `gloss`/`evidence`/`gloss_brief` and matching the plan's new values exactly; every evidence change a pure append; the 59 no-change rows and all other rows byte-identical; all other tables' row counts identical. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens (the class-3 backfills replaced non-NULL pointer glosses, so no totals move). Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB).

Remaining in the dirt set after this group: the MEDIUM group (160 forms, incl. Dirt Batch 1's 3) and the residue — the three class-wide-ruling classes (class 8: 63, brace spans: 39, 5b: 12) — each applied as its own group on Kit's word.

Scripts: `~/workspace/meqabyan-gloss-work/build_dirthigh_plan.py`, `apply_dirthigh.py`, `verify_dirthigh.py`, `regen_gloss_csv.py`; plan: `dirthigh_apply_plan.json`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Dirt cleanup MEDIUM group (full graded manifest + Dirt Batch 1's parked MEDIUMs)

Kit's authority: the three-group ruling (2026-12-19 08:05 PT: "apply these in three groups the high, the medium and the residue") — the MEDIUM group applies as one group on the manifest/dossier recommendations. Source: the graded manifest `~/workspace/meqabyan-gloss-work/DIRT_FULL_MANIFEST_2026-12-19.json` (census in `full_manifest_stageA.json`) plus Dirt Batch 1's three parked MEDIUMs (dossier `DIRT_BATCH01_2026-12-19.md`, items 3, 4, 9). The set is **163 forms / 433 tokens** (160 manifest MEDIUMs, disjoint from the HIGH group, + Batch 1's 3). **160 rows written; 3 skipped to residue.**

- **Class 2 — continuation-fragment strip fixes, 66 rows (gloss replaced verbatim as manifested; evidence and `gloss_lang` unchanged).** The stored gloss opened with a dangling comma (or, for እምሰኪን, a dangling quotation mark) where the entry headword was split off in extraction; the fix strips the orphaned mark. Three rows (አዖረ, ወለዘጾላዕኩ, ወቅርንብ) also restore the verbatim in-house completion of a mid-entry truncation, as manifested. Two rows (ሚዛኖሙ, ወኢበመሳፍረ) contain an interior >30-char brace span their manifested fix expressly does not touch — the span question stays with the brace-span class ruling.
- **Class 3 — cross-reference-only glosses backfilled, 5 rows** (መንገለ → "toward, in the direction of"; ሌዊ → "Levi"; ናሁኪ → "behold you (f. sg.)"; ድሜሁ → "Demetrius (proper name)"; ፅፅ → "gold plate, flower (ornament)"). Pointer text preserved verbatim in evidence (manifest's append text applied as written); `gloss_lang` la→en.
- **Class 4 — source-inherent delimiter imbalances annotated, 86 rows (annotation only; gloss text untouched).** Each row's evidence gains a dated annotation recording the imbalance position(s) and context, extracted verbatim from the manifest fork's "(source-inherent: ...)" segments, noting the imbalance is identical in the Dillmann CSV entry text. Three of these rows are 5b members (ሀልዎ, ወይትሊዓል, ወይትሌዓል): annotated for their class-4 aspect only — **their 5b membership is NOT closed** and remains under the pending 5b class ruling. Two rows (ታመጽኦሙ, ወኢያገብዕ) are also class-8 members; their long texts were not trimmed — that question stays with the class-8 ruling.
- **Dirt Batch 1's parked MEDIUMs, 3 rows.** ወዘቀዳሜ → "and the former (things)" and ዘቀዳሜ → "the former (things)" (dossier items 3/4): fragment replaced, superseded Māwaśəʿt citation fragment preserved verbatim in an evidence append, `gloss_lang` la→en. ወይክዕው (item 9): trim only — the trailing `;` (present in the source entry itself) replaced with `.`; nothing else changed.
- **Briefs:** `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on all 74 gloss-changed rows; 8 brief values actually changed (the class-2 strips sit at the brief's head, most completions land beyond it). Before building the plan, the chain was validated by reproducing the stored briefs of all 4,981 glossed rows outside the brief-write set exactly (0 mismatches). Evidence appends: 93 rows, 27,069 chars appended; every evidence change a pure append.

**Skips (residue): 3 rows / 5 tokens** — ልብሶ (2 tok), ርጥበት (2 tok), ወዓጠኑ (1 tok). Each manifested fix consists entirely of unwrapping an opening >30-char brace span — the brace-span question Kit expressly left unruled in the class-6 ruling — so the rows are held for the brace-span class-wide ruling rather than improvised under the MEDIUM group authority.

Pre-apply backup: `backups/bible_v2.db.bak-pre-dirtmedium-20261219161931`. Single transaction, with per-row pre-apply assertions (live gloss/evidence == census; abort on any mismatch). Independent read-back (separate process, whole-table diff vs the backup over all columns): exactly the 160 planned rows changed, each confined to its planned columns and matching the plan's new values exactly; the 3 skipped rows and all other rows byte-identical; all other tables' row counts identical. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens. Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB).

Remaining in the dirt set after this group: the residue — the three class-wide-ruling classes (class 8: 63 forms, brace spans: 39, 5b: 12) plus the 3 brace-dependent rows skipped here — each applied as its own group on Kit's word.

Scripts: `~/workspace/meqabyan-gloss-work/build_dirtmedium_plan.py`, `apply_dirtmedium.py`, `verify_dirtmedium.py`, `regen_gloss_csv.py`; plan: `dirtmedium_apply_plan.json`. Not shipped to GitHub.
