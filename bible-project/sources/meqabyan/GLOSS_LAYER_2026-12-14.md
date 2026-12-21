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

## Follow-up applied 2026-12-19 — Brace-span class (long spans) under Kit's Option A ruling

Kit's ruling 2026-12-19 09:07 PT, on the dossier `~/workspace/meqabyan-gloss-work/DIRT_BRACE_DOSSIER_2026-12-19.md`: **"Yes, proceed with option a"** — Option A: unwrap ALL long brace spans to their content, exactly per the class-6 pattern. For the record: the dossier's recommendation was a hybrid — Option A for types T1/T2/T3/T5 (71 forms / 312 tokens) plus a `[Note: …]` conversion for the 12 T4 editorial-voice forms (25 tokens), so a later editor's remarks would not be silently re-attributed to the lexicon's running text. **Kit named Option A explicitly, so the T4 spans (ስብሐቶሙ, ትትነሥኡ, the ኪያ family ×7, ወይቅባዕ, ወይትሜሰሉ, ይሰክር) were unwrapped plain like the rest; the hybrid was not applied.**

**Set (re-derived from the live DB by full-table brace scan; matches the dossier census exactly):** 83 forms / 337 tokens carrying one >30-char (inner length) `{...}` span each — 39 distinct span texts; book 93: 50 forms / 291 tokens — **plus** the one short-span stray አረትዕ (`{ ውእቱ፡}`, 5 inner chars, reintroduced by the HIGH-group full-entry restoration after class 6 had closed at zero), treated under the same ruled pattern. **84 rows written.** The scan also confirmed no nested or unmatched braces anywhere in the table, and no other brace spans of any length.

**Treatment (the class-6 unwrap):** each matched `{...}` is replaced by its inner content stripped of brace-padding whitespace, content byte-for-byte verbatim otherwise; nothing else in any gloss changes. ልብሶ's whole gloss was its span (now the plain line "indumentum : ልብሶሆን፡ Jes. 3,21 in Cod. Abb. LV."); ርጥበት's form note now joins the definition it annotates; ወዓጠኑ's head is unwrapped and its `||` supplement tail is byte-identical (that tail stays with the class-8 question); ይሰዱ's span content opens with the entry's own `;` separator — unwrapped exactly, no punctuation repair. **This resolves the 3 rows skipped from the MEDIUM group** (ልብሶ, ርጥበት, ወዓጠኑ), whose manifested fixes consisted entirely of this unwrap. Two MEDIUM-group rows whose interior spans that apply expressly left alone (ሚዛኖሙ, ወኢበመሳፍረ) are also settled here.

**Briefs:** `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on all 84 changed rows; 14 brief values changed. Before the plan was built, the chain was validated by reproducing the stored briefs of all 4,971 glossed rows outside the write set exactly (0 mismatches).

Pre-apply backup: `backups/bible_v2.db.bak-pre-brace-20261219170826`. Single transaction, with per-row pre-apply assertions (live gloss/gloss_brief == census; abort on any mismatch). Independent read-back (separate process, whole-table diff vs the backup over all columns): exactly the 84 planned rows changed, confined to `gloss`/`gloss_brief` and matching the plan's new values exactly; all other rows byte-identical; all other tables' row counts identical. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. **Post-apply detector re-run: zero `{...}` spans of any length remain in any gloss — no `{` or `}` characters at all — so the whole brace family (classes 6 + long spans + the stray) now stands at zero, with Option A as the standing rule to receive any future restoration that reintroduces one.** Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens. Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB).

Remaining in the dirt set after this class: the residue classes 8 (63 forms) and 5b (12) — each applied as its own group on Kit's word.

Scripts: `~/workspace/meqabyan-gloss-work/build_brace_plan.py`, `apply_brace.py`, `verify_brace.py`, `regen_gloss_csv.py`; plan: `brace_apply_plan.json`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Class 8 (glosses over 5,000 chars) under Kit's A+B ruling

Kit's ruling 2026-12-19 09:18 PT, on the dossier `~/workspace/meqabyan-gloss-work/DIRT_CLASS8_DOSSIER_2026-12-19.md`: **"Rule class 8 as recommended (A+B)."** Live census at apply time (post-brace state; the inventory's 83 forms / 967 tokens was pre-class-5, and the manifest partition count was 63 / 943): **70 forms / 952 tokens** carry a gloss over 5,000 chars (book 93: 50 forms / 923 tokens), reducing to **15 distinct gloss texts** — every form's gloss is one shared Dillmann article, byte-identical across its member forms, and each text diffs against exactly one Dillmann CSV entry (no concatenation anywhere).

**(A) — the 8 genuine texts close as NOT-DIRT, by this record only (no DB writes): 45 forms / 918 tokens (96% of the class's token weight).** T01 ከመ n6045 (13,124 chars; 10 forms / 751 tok), T03 እምነ n1400 (8,366; 8 / 26), T04 ኮነ n6290 (8,318; 5 / 26), T05 በ n3740 (8,144; 5 / 7), T07 ለ n144 (7,357; 3 / 3), T11 ገብረ n8420 (5,835; 7 / 44), T12 እመ n5436 (5,691; 5 / 33), T14 ሠናይ n1876 (5,281; 2 / 28 — already class-5 treated; its stored text is the genuine head only). These are Dillmann's own big articles — disproportionately the grammatical core vocabulary — verified against the in-house CSV; length is not a defect where the text is a genuine entry, and `gloss_brief` already supplies each form's short head. Option C (splitting sub-entries) was rejected in the dossier: there is no aggregation to split.

**(B) — the 7 residual TraCES supplement tails demoted to evidence under the class-5 precedent: 25 forms / 34 tokens.** These tails sat after each text's single `||` and were missed by the class-5 detector because their signature is transliterated restatements, modern French/German/English prose, `(ed.)`/`(tr.)` line references, `●` bullets, and the literal `(TraCES)` tag — not the `Ms.`/`fol.`/shelfmark set. Per text (dossier tail length counts the raw text after `||`, including the one separator space; the demoted content below is that minus the space, per the class-5 strip): T02 ዘ n7441 — 615 chars × 3 forms (በዘቦቱ, እምእንተ, ዘይቤሎሙ); T06 ሀለወ n15 — 23 × 9 (ሀለወ, ሀለወከ, ሀለወክሙ, ኢሀለዉ, ሀለዉክሙ, ሀለውውክሙ, አቃቤሁ, ኢሀሉ, ወኢአለ) — the 24-char cross-reference tail, demoted with the group per the ruling (the dossier's named exception is documented, not excepted); T08 ኀደገ n4667 — 540 × 2 (ኀደገ, ወለእንስሳሂ); T09 ገጽ n8728 — 216 × 2 (በገዓር, ገጽ); T10 ቃል n3542 — 2,412 × 2 (ታመጽኦሙ, ወኢያገብዕ; the tail was 41% of that text); T13 አፍ n5952 — 1,739 × 2 (አፍ, እምአፍ); T15 አጽንዐ n9393 — 1,669 × 5 (ሀገሮሙ, ሀገሮ, ወተዓየኑ, ወያጸንዖን, ያጸንሑከ; the tail also carried a mojibake artifact, which leaves with it). Distinct-text content demoted: 7,214 chars (dossier figure 7,221 incl. separator spaces); appended across the 25 evidence fields: 20,211 chars. Treatment identical to class 5: split at the single `||`, gloss keeps the head, tail appended to evidence (pure append) under the marker `[Class-8 cleanup 2026-12-19: TraCES supplement tail demoted from the gloss field to evidence (class-5 precedent): …]`. `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on all 25 rows — 0 brief values changed (every tail sits beyond the v3 brief cut); the chain was first validated by reproducing all 25 stored briefs exactly. Every member form's live gloss was asserted byte-identical to the dossier text (member set, entry_n, total length, `||` position, tail length) at plan build, and per-row gloss+evidence sha256 asserted again inside the apply transaction — no mismatches, no skips.

Pre-apply backup: `backups/bible_v2.db.bak-pre-class8-20261219172029` (md5-identical to live at backup time). Single transaction. Independent read-back (separate process, whole-table diff vs the backup over all columns): exactly the 25 planned rows changed, confined to `gloss`/`evidence`/`gloss_brief`, every evidence change a pure append of marker + tail, all other rows byte-identical (incl. the 45 genuine-text forms); all other tables' row counts identical. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. **Post-apply TraCES-tail detector re-run (calibrated pre-apply to flag exactly these 25 forms): zero >5,000-char glosses carry a TraCES tail.** New >5,000 census: **61 forms / 12 distinct texts / 942 tokens** — the 8 genuine texts (45 forms) plus 4 demoted heads that remain genuinely long (ዘ 8,141 ×3; ሀለወ 7,828 ×9; ገጽ 6,156 ×2; ኀደገ 5,994 ×2); the other 3 demoted heads (ቃል 3,487; አፍ 3,811; አጽንዐ 3,504) fall below 5,000. What remains over 5,000 is genuine article text — expected and correct. Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens. Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB).

Remaining in the dirt set after this class: only 5b (the 17 class-5 exclusions; 12 in the graded-set partition) — on Kit's word.

Scripts: `~/workspace/meqabyan-gloss-work/build_class8_plan.py`, `apply_class8.py`, `verify_class8.py`, `regen_gloss_csv.py`; plan: `class8_apply_plan.json`; dossier: `DIRT_CLASS8_DOSSIER_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Class 5b (the dump-only exclusions) under Kit's "Rule 5b as recommended" ruling

Kit's ruling 2026-12-19 09:23 PT, on the dossier `~/workspace/meqabyan-gloss-work/DIRT_5B_DOSSIER_2026-12-19.md`: **"Rule 5b as recommended."** The last dirt class: the 17 forms the class-5 cleanup excluded because their *entire* stored gloss was supplement/entry dump text with no pre-dump definition head to keep, so no class-5-style split was possible. **14 replaced, 3 held.**

**Replaced — HIGH (10):** ሀልዎ → "existence, being; essence, substance" (its own supplement entry n12896; the definition extracted from that entry itself, Dillmann n15); በኃይል → "with strength, in might" (cascade በ + ኃይል, settled target); አምልኮ → "worship, adoration; godliness, Godhead" (its own supplement entry n13217, definition verbatim); እምአምልኮ → "from worship (of idols)" (cascade እም + አምልኮ as settled in the same ruling); ወተሀከ → "and was tumultuous, raged" (its stem's own supplement entry n12907); ወየኀድጉ → "and they leave (behind), forsake" (ኀደገ n4667 paradigm); ወይትሊዓል → "and is exalted, rises" and ወይትሌዓል → "and is exalted, rises" (**precedent extension** of Kit's carve-out ruling: the stored n13426 dump is the same text demoted off ይትሌዓል/ይትሊዓል in the carve-outs; ወ-cascade on the Kit-settled targets — this closes the last open end of the carve-out settlement); ወይዕቀቡ → "and they keep, guard" (ዐቀበ n7105 paradigm); ይሰትርዎሙ → "they lacerate them, flog them" (the stem's main entry n1851 cites this very passage, 1M 3:13; the supplement dump's nets-sense is preserved in its evidence as the rejected reading).

**Replaced — MEDIUM, as recommended (2):** ተሀከይከ → "you (m.) were in tumult, raged" (same n12907 dump; the 2ms person rests on the 3M 4:9 context); ዘይምህኮሙ → "who has mercy on them, spares them" (n1055 'parcere' agreeing with the n13233 noun; the form attested by name in neither).

**Replaced — MEDIUM, fork B (2, ruled together):** አልባሲሁ → "his garment, his clothing"; አልባሲሆሙ → "their garment, their clothing". The fork: the supplement entry n12986 defines አልባሲ as an agent noun, "who clothes" — branch (A), rejected because it does not fit either occurrence (2M 2:11 "he cast off his ___ and put on sackcloth"; 1M 25:15); branch (B), the noun reading, is the ruled gloss, and the agent reading is recorded in both rows' evidence as the rejected branch.

**Held — NO ACTION (3):** አመክሮ — the standing carve-out hold, expressly confirmed by this ruling rather than re-decided (awaits Leslau CDG via the Spokane Public Library request submitted 2026-12-19, or a second witness of 3M 7:2); ወኃጥአ — held for Leslau CDG or the printed Dillmann s.v. ኃጥአ/ኀጠአ (no verb entry in-house; sense at 1M 4:8 indeterminable in-house); ዓረፍት — held for Leslau CDG or the printed Dillmann s.v. ዐረፈ (attested by name nowhere in-house; n7050 is a root note only). All three rows are byte-identical after the apply (asserted inside the transaction and again in the read-back).

**Treatment (the ይትሊዓል pattern):** gloss replaced by the dossier's candidate; the superseded dump preserved **verbatim** in the row's evidence as a dated pure append under the marker `[Class-5b cleanup 2026-12-19: dump-only gloss replaced under Kit's ruling of 2026-12-19 09:23 PT ("Rule 5b as recommended"); dossier DIRT_5B_DOSSIER_2026-12-19.md item N (GRADE): <basis note>. The superseded supplement/entry dump, preserved verbatim: …]`; `gloss_lang` la→en on all 14; `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on all 14 rows — 14 brief values changed. Evidence appends: 10,831 chars across the 14 fields, every one a pure append.

Pre-apply backup: `backups/bible_v2.db.bak-pre-5b-20261219172530` (md5-identical to live at backup time). Single transaction, with per-row pre-apply assertions (live gloss + evidence sha256 == plan; the 3 holds asserted unchanged inside the same transaction). Independent read-back (separate process, whole-table diff vs the backup over all columns): exactly the 14 planned rows changed, confined to `gloss`/`evidence`/`gloss_lang`/`gloss_brief` and matching the plan's new values exactly; every evidence change a pure append containing the superseded dump verbatim; holds and all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens (the 14 rows already carried non-NULL glosses). Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB).

One dossier discrepancy, disclosed: the dossier's character counts for ሀልዎ (1,066) and the n13426 pair (265 each) run 2–4 chars above the stored texts (1,062 / 263). The stored texts are byte-identical to the pre-brace backup (which predates the dossier) and match the dossier's content identification (entry, headword, senses) exactly — a counting artifact in the dossier, not drift; no row was skipped on it.

**Class 5b is exhausted: 14 of 17 closed, 3 held with named sources — the dirt inventory's last class-wide decision is taken.**

Scripts: `~/workspace/meqabyan-gloss-work/build_5b_plan.py`, `apply_5b.py`, `verify_5b.py`, `regen_gloss_csv.py`; plan: `class5b_apply_plan.json`; dossier: `DIRT_5B_DOSSIER_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — TraCES-tail class (whole layer) under Kit's "Rule the TraCES class as recommended" ruling

Kit's ruling 2026-12-19 09:58 PT, on the investigation `~/workspace/meqabyan-gloss-work/TRACES_TAIL_INVESTIGATION_2026-12-19.md`: **"Rule the TraCES class as recommended."** Kit chose the **base variant**. The separately offered extension for the 14 `(ed.)`-only watch rows was **not** chosen, so those rows were expressly left untouched.

**DEMOTE — 153 rows / 370 tokens applied.** Class (a): 122 rows / 242 tokens with a full Dillmann head and a TraCES supplement tail. Class (c1): 31 proper-name rows / 128 tokens whose short head completely identifies the name and whose tail is a TraCES spelling-variant list. Treatment follows the class-5/8 precedent exactly: split at the row's single `||`, keep the head as the gloss, and append the tail to evidence as a dated pure append under the marker `[TraCES-tail cleanup 2026-12-19: TraCES supplement tail demoted from the gloss field to evidence (class-5/8 precedent): …]`. **77,751 chars of tail text moved** (71,429 from (a), 6,322 from (c1)); 96,417 chars were appended across the 153 evidence fields including markers/framing; 78,363 chars were removed from gloss fields including the split separators. `gloss_brief` was recomputed per discipline on all changed rows — **0 brief values changed**, as chain-verified in the investigation (every tail sat beyond the brief cut).

**CLOSE as not-dirt — record only, no writes: 13 rows / 243 tokens.** These (b2) rows fire the line-reference signals only because Dillmann's own genuine articles cite editions by page and line (the ኵሉ text ×7, the ምርኣተ text ×4, ውሉድ, and ያነሐሲ). They are closed as false positives, not defects.

**HOLD — no writes: 45 rows / 59 tokens.** The 5 (c2) rows whose identification or definition lives in the tail, plus the 40 (b1) rows whose whole gloss is TraCES-voice text with no Dillmann head or split point, remain for the separate recovery-dossier ruling (`TRACES_HOLD_RECOVERY_DOSSIER_2026-12-19.md`). The apply transaction asserted all 45 byte-identical and the independent read-back confirmed no movement.

**Watch rows — no writes.** The 14 `(ed.)`-only name-variant rows (38 tokens) remain because Kit did not choose the optional extension. The 2 `(tr.)`-only rows (አስተርአይዎሙ, ዘያረትዕ) also remain; their tails are definition-bearing Leslau-voice text and were never demotion candidates.

Pre-apply backup: `backups/bible_v2.db.bak-pre-traces-20261219175850` (sha256-identical to live at backup time). Before applying, every planned row's live gloss, evidence, and brief were re-asserted against the pre-built plan — no mismatches and no skips; the 5b apply had committed after the census, and the sets were confirmed disjoint. Single transaction, with per-row gloss+evidence sha256 assertions and the 45 holds asserted unchanged inside it. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 153 planned rows changed, confined to `gloss`/`evidence`/`gloss_brief` and matching the plan exactly; every evidence change a pure append; holds, not-dirt rows, watch rows, and all other rows byte-identical; all other tables' row counts identical. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. **Post-apply detector re-run:** the (a)+(c1) population reads zero; the only firing rows remaining are the 5 (c2) holds. The 14 `(ed.)`-only and 2 `(tr.)`-only watch rows remain as expected. Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens. Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, content matched exactly to the live DB on the fixed 10-column set).

Scripts: `~/workspace/meqabyan-gloss-work/build_traces_plan.py`, `apply_traces.py`, `verify_traces.py`, `regen_gloss_csv.py`; plan: `traces_apply_plan.json`; investigation: `TRACES_TAIL_INVESTIGATION_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — TraCES-hold recovery under Kit's "Rule the TraCES holds as recommended" ruling

Kit's ruling 2026-12-19 13:05 PT, on the recovery dossier `~/workspace/meqabyan-gloss-work/TRACES_HOLD_RECOVERY_DOSSIER_2026-12-19.md`: **"Rule the TraCES holds as recommended."** This closes the last open piece of the TraCES-tail investigation: the 45 rows the base-variant ruling held — 5 (c2) rows whose identification or definition lived in the TraCES tail, and 40 (b1) rows whose whole gloss was TraCES-voice text with no Dillmann head or `||` split point. **44 replaced, 1 held.**

**Replaced — HIGH (40 rows / 53 tokens):** per-form recoveries on lexicon attestation for the form itself, unambiguous stem + proven-affix analysis, or widened attestation with unambiguous sense (the dossier's per-item bases govern; e.g. ሞዓባውያን → "Moabites", ተአምሪሁ → "his miracles", አማሌቃውያን → "Amalekites", በኃይሉ → "in his strength", ለም → "of the dead (split-word artifact: ለም + ውታን rejoins ለሙታን)", ዘቦ → "who has; that which is (in)", ፈልሐ → "it boiled, seethed").

**Replaced — MEDIUM, as recommended (2):** ነዌ → "Nun"; ይፈኑ → "he sends, may he send".

**Replaced — MEDIUM, forks on the recommended branches (2):** ቄፋዝ → "Qefaz (place name; lexically 'finest gold')" (fork branch B, the place-name reading); የአምራኒ → "he shall know me" (fork branch A).

**Held — NO ACTION (1):** ወረርሁ (dossier item 30) — meets no grade in-house; held for Leslau CDG or the printed Dillmann. Its row is byte-identical after the apply (asserted inside the transaction and again in the read-back).

**Excepted — NO ACTION (2):** the `(tr.)`-only watch rows አስተርአይዎሙ and ዘያረትዕ (dossier §D) were expressly excepted from this ruling's replacements and asserted byte-identical.

**Treatment (the class-5b / ይትሊዓል pattern):** gloss replaced by the dossier's candidate; the entire superseded gloss preserved **verbatim** in the row's evidence as a dated pure append under the marker `[TraCES-hold recovery 2026-12-19: gloss replaced under Kit's ruling on TRACES_HOLD_RECOVERY_DOSSIER_2026-12-19.md item N (GRADE): <basis note>. The superseded stored gloss, preserved verbatim: …]`; `gloss_lang` la→en on all 44; `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on all 44 rows — 44 brief values changed. Superseded gloss text demoted to evidence: 21,969 chars.

Pre-apply backup: `backups/bible_v2.db.bak-pre-tracesholds-20261219210803`. The apply was pre-built and dry-run verified (`traces_holds_dryrun.log`, VERIFY OK on a copy); before the live run, all 45 rows (44 planned + the hold) plus the 2 excepted rows were re-asserted byte-identical to the dossier state — 45/45, no drift, no skips. Single transaction, with per-row pre-apply assertions (live gloss + evidence sha256, gloss_lang, and gloss_brief == plan) and the hold + excepted rows asserted unchanged inside the same transaction; the script's ruling guard (`--i-confirm-kit-ruled`) was satisfied by Kit's 13:05 PT ruling. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 44 planned rows changed, confined to `gloss`/`evidence`/`gloss_lang`/`gloss_brief` and matching the plan's new values exactly; every evidence change a pure append containing the superseded gloss verbatim; no new gloss contains `||`; hold, excepted rows, and all other rows byte-identical; row counts identical across all other tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. **Post-apply TraCES-tail detector re-run: firing rows 5 → 0** — the layer now carries no detector-firing TraCES tails; the 14 `(ed.)`-only and 2 `(tr.)`-only watch sets are unchanged, as ruled. Totals unchanged: 9,276 rows; glossed 5,055 forms / 14,861 tokens (all 44 rows already carried non-NULL glosses). Gloss CSV regenerated (9,276 rows; 5,055 / 14,861, matching the live DB).

**The TraCES-tail investigation is now fully closed:** 153 demoted, 13 closed as not-dirt, 44 recovered, 1 held (ወረርሁ, named source), watch rows standing as ruled.

Scripts: `~/workspace/meqabyan-gloss-work/build_traces_holds_plan.py`, `apply_traces_holds.py`, `verify_traces_holds.py`, `regen_gloss_csv.py`; plan: `traces_holds_apply_plan.json`; dossier: `TRACES_HOLD_RECOVERY_DOSSIER_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Batch 83 HIGHs (coverage work, book 93 first)

Under Kit's "Proceed" (2026-12-19 13:52 PT) on the Batch 83 dossier (`~/workspace/meqabyan-gloss-work/BATCH83_DOSSIER_2026-12-19.md`), the dossier's 9 HIGH items were applied under the standing blankets — Part A's 3 recorded-target chains (HIGH blanket 2026-12-14 + recorded-target chain blanket 2026-12-15) and Part B's 6 HIGHs (HIGH blanket). The dossier's Part A census also settled the segmentation-conversion question Kit raised: of 1,207 segmentation rows only 5 had a recorded stem that is itself a settled gloss (3 HIGH, 1 MEDIUM, 1 blocked by the standing ይሰግዱ exclusion); the class does not convert wholesale — its stems are, in the main, the unresolved class under another name.

**Part A — recorded-target chains (3):** ሀሎኩ → "I am" (cascade_chain on settled ሀሎ "is", n15; 1sg subject suffix -ኩ; 2M 12:6) · በፈቃደ → "in will" (cascade_chain on ፈቃደ "will", n9956; በ → "in ") · ዘቦቱ → "that in him" (cascade_chain on ቦቱ "in him", n3740; cf. ዘሀሎ "that is").

**Part B — HIGHs (6):** ፈቃዶ → "his will" (cascade_chain on ፈቃደ, n9956; the exact -ኦ possessive formation Kit ruled for ትእዛዞ) · ቃለ → "voice of, word of" (cascade_construct on ቃል, n3542; a genitive follows in all 22 occurrences) · መላእክት → "messengers, angels" (dillmann_headword, n352 — the plural is presented in መልአክ's own entry) · ይቤሎ → "he said to him" (dillmann_headword, n3743) · ወይቤልዎ → "and they said to him" (dillmann_headword, n3743) · ለምንት → "why, for what" (dillmann_headword, n144 — the ለ entry treats ለምንት as a fixed collocation; ምንት n1366).

**Parse correction recorded:** ይቤሎ's row carried the recorded segmentation ይ + ቤሎ, whose stem ቤሎ is unattested. The dossier supersedes it with ይቤ + ሎ, per the paradigm in Dillmann n3743 (the perfect series ይቤ, ትቤ, …, ይቤሉ sheds ል, resumed before pronominal suffixes: ይቤለኒ "he said to me", እቤሎ "I said to him"). The correction is recorded verbatim in the row's evidence; the row's route/target/entry_n now carry the corrected basis (dillmann_headword, n3743).

**Treatment:** gloss set to the dossier candidate; `gloss_lang` 'en'; route/target/entry_n set per the derivation (above); the dated derivation note appended to each row's evidence (pure append — every row's prior evidence was its short recorded parse or "no route attests a gloss", preserved in full); `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) — all 9 briefs equal their glosses.

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch83high-20261219220853`. The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence/gloss_lang/gloss_brief == plan). Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 9 planned rows changed, confined to `gloss`/`gloss_lang`/`route`/`target`/`entry_n`/`evidence`/`gloss_brief`, matching the plan exactly; evidence changes pure appends; all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — with a disclosed dossier arithmetic error:** the dossier's combined projection line ("5,067 forms / 14,963 tokens") double-counts Part A (3 forms / 5 tokens) — Part A's own projection (§A.1: 5,058 / 14,866) plus Part B's 6 forms / 92 tokens gives the true figures, verified live: **5,064 glossed forms / 14,958 tokens** (54.6% of forms; 67.1% of tokens). Book 93 matches the dossier exactly: **8,234 / 12,113 tokens = 68.0%**. Gloss CSV regenerated (9,276 rows; 5,064 / 14,958, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch83high_plan.py`, `apply_batch83high.py`, `verify_batch83high.py`, `regen_gloss_csv.py`; plan: `batch83high_apply_plan.json`; dossier: `BATCH83_DOSSIER_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-19 — Batch 83 MEDIUMs (Kit's ruling, as recommended)

Kit ruled 2026-12-19 19:13 PT: **"Proceed with batch 83 mediums as recommended"** — the 9 Part B MEDIUMs of the Batch 83 dossier (`~/workspace/meqabyan-gloss-work/BATCH83_DOSSIER_2026-12-19.md` §B), pre-checked the same day (`BATCH83_MEDIUMS_PRECHECK_2026-12-19.md`; ruling-guarded apply, guard released by this ruling). All 9 were gloss-NULL; each fork was ruled as the dossier recommended:

- **ኃጥአን → "sinners"** (24 tok / 10 book-93; n4693) — sound plural in -አን of ኃጥእ "sinner"; contexts uniformly plural-referent. Fork ruled: the plural is not presented in Dillmann (n4693 presents only fem. ኃጥእት); composition rests on the regular -አን plural pattern (cf. ruled ነዳያን, ርኩሳን).
- **እመሕያው → "of Eve (in 'son of Eve' = man, mankind)"** (19 / 10; no entry of its own) — all 19 occurrences stand in እጓለ እመሕያው, "son(s) of man" = mankind; the form parses እመ + ሕያው, "mother of the living" = Eve (Gen 3:20). Fork ruled: literal parse vs phrase function; the candidate names the idiom.
- **እደዊሆሙ → "their hands"** (16 / 10; n5872) — እደዊ, plural of እድ "hand", + -ሆሙ. Fork ruled: n5872 presents plurals እደው and አእዳው, not እደዊ; the plural stem is a variant the lexicon does not present, settled on unambiguous contexts.
- **መዋዕለ → "days"** (13 / 10; n6714) — construct of መዋዕል, broken plural of ዕለት "day, time"; all 13 contexts read "days". Fork ruled: Dillmann files መዋዕል under በዓል (bare cross-reference), and the same plural shape serves በዓል "lord"; Meqabyan contexts are uniformly "days".
- **ወእመሂ → "and whether, or"** (27 / 9; n5436) — ወ + እመሂ, presented inside the እመ entry incl. the disjunctive pair እመሂ … ወእመሂ "whether … or". Fork ruled: the concessive use attested in n5436 ("even if, although") is not attested in the sampled Meqabyan contexts. The stem row እመሂ (21 tok) is a separate unglossed row, not settled by this ruling.
- **እምትእዛዙ → "from his commandment"** (16 / 9; n5845) — እም + ትእዛዙ on ትእዛዝ "commandment" (cf. Kit-ruled ትእዛዞ "his commandment"). Fork ruled: in ~5 contexts a following ለ-phrase lets -ኡ read plural/collective ("from the commandments") against the possessive reading; the possessive stands.
- **ወሖሩ → "and they went"** (14 / 9; n854) — ወ + ሖሩ, 3mpl perfect of ሖረ "to go, walk". Fork ruled: display chooses "went" over "walked" (1M 2:22 is metaphorical, "they walked in your law"). The stem row ሖሩ (5 tok) is a separate unglossed row.
- **ወበኵሉ → "and in all"** (12 / 9; n5982) — ወ + በ + ኵሉ. Fork ruled: absolute "and in all" over suffixed "and in all of it"; the wider ኵሉ cluster still awaits a display ruling.
- **ውእቱሰ → "as for him"** (11 / 9; n6672) — ውእቱ "he, that one" + the -ሰ topic/contrast enclitic (n2428); contexts uniformly topic-contrast. Fork ruled: the pronoun has no settled English display and -ሰ no settled display precedent; "as for him" is Kit's ruled display.

**Treatment:** gloss set to the ruled candidate; `gloss_lang` 'en'; route → `kit_ruling`, target → NULL, entry_n per the derivation (እመሕያው stays NULL — it has no Dillmann entry of its own); the dated derivation note (derivation + fork + superseded state: gloss NULL, old route/target/entry_n) appended to each row's evidence as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) — all 9 briefs equal their glosses.

**Not in this apply:** the 5 recorded-target dependents that become cascade-eligible now that these 9 are settled — ወውእቱሰ (12 tok), በመዋዕለ (2), ወእምትእዛዙ (2), መዋዕለኒ (1), ለውእቱሰ (1) — verified byte-identical before and after; each still needs its own composition check before firing under the chain blanket.

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch83med-20261220031339` (md5-identical to the live DB at backup time). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted) and pre-checked live the same evening (all 9 still gloss-NULL, byte-identical to dossier state). Single transaction with per-row assertions (gloss still NULL; live gloss_lang/route/target/entry_n/evidence/gloss_brief == plan). Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 9 planned rows changed, confined to `gloss`/`gloss_lang`/`route`/`target`/`entry_n`/`evidence`/`gloss_brief`, matching the plan exactly; evidence changes pure appends; cascade dependents and all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the precheck projection exactly, no deviation:** **5,073 glossed forms / 15,110 tokens** (54.7% of forms; 67.8% of tokens). Book 93: **8,319 / 12,113 tokens = 68.7%**. Gloss CSV regenerated (9,276 rows; 5,073 / 15,110, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch83mediums_plan.py`, `apply_batch83mediums.py`, `verify_batch83mediums.py`, `regen_gloss_csv.py`; plan: `batch83mediums_apply_plan.json`; precheck: `BATCH83_MEDIUMS_PRECHECK_2026-12-19.md`; logs: `live_batch83mediums_apply.log`, `live_batch83mediums_verify.log`. Not shipped to GitHub.

## Follow-up applied 2026-12-20 — Batch 84 HIGHs (standing blankets; the stem-first pass)

The Batch 84 dossier (`~/workspace/meqabyan-gloss-work/BATCH84_DOSSIER_2026-12-19.md`) graded the stem-first pass over the 475 segmentation forms whose recorded stem is another unglossed corpus row (349 stems; cutoff at dependent tokens ≥ 3: 117 stems). Its §6 HIGH set — **64 HIGH stems + 89 cleanly-composing dependents + §3's four HIGH dependents of the batch-83 settlements (ወውእቱሰ "and as for him", በመዋዕለ "in days", ወእምትእዛዙ "and from his commandment", መዋዕለኒ "my days") = 157 forms / 570 tokens / 278 book-93 tokens** — applied in ONE consolidated pass under Kit's standing blankets (HIGH, 2026-12-14; recorded-target chains/cascades, 2026-12-15). No new ruling was needed or taken.

**The 64 stems:** አንተሰ "as for you" · ኮኑ "they were, they became" · ኩን "be!" · ፀሮ "his enemy" · ቃሎ "his word" · ከዋክብተ "stars of" · እኪተ "evil (of)" · አሕዛበ "peoples of, nations of" · ዚአሆሙ "theirs; their own" · ትእዛዙ "his commandment" · አጋንንተ "demons (of)" · ይሁብ "he gives" · ዓቢየ "great (construct)" · ፍኖቶ "his way" · መቃብረ "graves of" · ርእሶ "his head" · አዘዞ "he commanded him" · አዕይንቲ "eyes of" · አድባረ "mountains of" · ውእተ "that (f.)" · ገጾ "face of" · ብሔሮ "his land" · ፈጠሮ "he created him" · ስሕቱ "they erred, they went astray" · ተዓደዉ "they transgressed" · መጽኡ "they came" · በልዑ "they ate" · ዓቀቡ "they kept, they guarded" · ቅድስተ "holy (f., construct)" · ዓቀበ "he kept, he guarded" · ነፍሳቲ "souls of" · ቅድሜሁ "before him" · ንሕነሰ "as for us" · ስብሐቲሁ "his praises" · ብዙኃ "many (of)" · ነፍሳተ "souls (of)" · አማልክቲሁ "his gods" · ነሥኡ "they took up, they lifted" · ሞዓብ "Moab" · አዕዋፈ "birds of" · ዕቀቡ "keep! (pl.)" · ሑሩ "go! (pl.)" · ቅድሜከ "before you (m.)" · አበዊ "fathers of" · አዋልዲሆሙ "their children" · ምውታን "the dead" · ምግባሪከ "your (m.) deeds" · ልቡ "his heart" · መላእክተ "messengers of, angels of" · ሀለዎ "existence, being" · ሕጉ "his law" · ኃጥአንሰ "as for the sinners" · አንስተ "women (of)" · ቃሉ "his voice, his word" · አምኑ "they believed" · ቀተሎ "he killed him" · ከርሦ "his belly" · ነፍሱ "his soul" · ንጉሦሙ "their king" · ኃይሎ "his strength" · ክብሮ "his glory, his honor" · ይቤሉ "they say" · ገብሮ "he made him" · ዘራዕከ "you sowed".

**Treatment:** gloss set to the dossier §6 candidate/composed gloss; `gloss_lang` 'en'; route per derivation — `cascade_chain` 126 (compositions on a settled or this-pass-settled base), `cascade_construct` 17 (construct stems, target = base form), `dillmann_headword` 11 (form or paradigm cell presented in the entry: ኩን, ይሁብ, ፍኖቶ, ስሕቱ, ዓቀበ, ዕቀቡ, ሑሩ, ምውታን, አምኑ, ይቤሉ, በልዑ), `kit_ruling_variant` 2 (ትእዛዙ, same-verse doublet of Kit-ruled ትእዛዞ; ሀለዎ, metathesized doublet of 5b-ruled ሀልዎ), `name` 1 (ሞዓብ "Moab", with `proper_name` set — the one row where a column beyond the standard seven changed); target/entry_n per derivation; the dated derivation note appended to each row's evidence as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`).

**Not in this apply (verified byte-identical before and after):** the 50 MEDIUM stems and their dependents; ለውእቱሰ (MEDIUM, §3); the 46 forked dependents (§5 register — suffix-stacking, paradigmatic person-marking, and other non-mechanical parses, each with its true parse recorded for direct settlement); the 3 BLOCKED stems (ሐተ, ይት, አስሕቶ) and their dependents; the ይሰግዱ chain, as always.

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch84high-20261220101917`. The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence/gloss_lang/gloss_brief/proper_name == plan). Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 157 planned rows changed, matching the plan exactly; evidence changes pure appends; all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the dossier §1 scenario (a) projection exactly, no deviation:** **5,230 glossed forms / 15,680 tokens** (56.4% of forms; 70.3% of tokens). Book 93: **8,597 / 12,113 tokens = 71.0%**. Gloss CSV regenerated (9,276 rows; 5,230 / 15,680, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch84high_plan.py`, `apply_batch84high.py`, `verify_batch84high.py`, `regen_gloss_csv.py`; plan: `batch84high_apply_plan.json`; logs: `dryrun_batch84_apply.log`, `dryrun_batch84_verify.log`, `live_batch84high_apply.log`, `live_batch84high_verify.log`; dossier: `BATCH84_DOSSIER_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-20 — Batch 84 MEDIUMs (Kit's ruling, as recommended)

Kit ruled 2026-12-20 03:00 PT: "Proceed with batch 84 mediums as recommended." The Batch 84 dossier's MEDIUM set — **the 50 MEDIUM stems + their 77 cleanly-composing dependents + §3's ለውእቱሰ "to him (as for him)" = 128 forms / 390 tokens / 202 book-93 tokens** — applied in ONE consolidated pass against the post-HIGH state. With the HIGH pass, the whole Batch 84 pass totals 285 forms / 960 tokens (dossier §1 scenario (b)).

**The 50 stems:** ኀቤ "to, toward" · እለሰ "as for those who" · ዓመፃ "violence, injustice" · አራዊተ "wild beasts of" · እኩያነ "evil ones" · ሠናያነ "good ones, the good" · ንዋዮ "his goods, his vessels" · ስነ "burning, flame (of)" · ኃጢአተ "sin of" · የሐውር "goes" · አንሰ "as for me" · ዓላውያነ "transgressors, rebels" · ውስቴታ "its interior, its midst" · የዓቅቡ "they keep, they guard" · ጸሎቶ "prayer of" · ያፈቅሮ "he loves (him)" · ሠራዊተ "hosts of" · ስሕተ "error" · ይሠውዑ "they sacrifice" · ትትፈደይ "you will be repaid" · ይትዓደዉ "they transgress" · መጠዉ "they handed over, they gave up" · ሥርዓቶ "his ordinance, his order" · ነስሐ "he repented" · ደቂቆ "children of" · ይትፌሥሑ "they rejoice" · ገባርያነ "workers, doers" · ትከውን "it becomes, she becomes" · ባረኮ "he blessed him" · አድኀኖ "he saved him" · ሰማዕ "hear!" · ብዝኃ "much, many" · አበዩ "they refused" · አድኃኖ "he saved him" · ይደሉ "they are fitting, it is fitting" · ዓፀደ "vineyard of" · ይበክዩ "they weep" · ገቢረ "doer of" · ዓላውያን "transgressors, rebels" · ፍርሃተ "fear of" · አውየዉ "they cried out" · ያስተርኢ "he appears, is seen" · የዓቅብ "he keeps, he guards" · ያነሥእ "he raises up, he lifts up" · ሐዊረ "going, course (of)" · ተወከሉ "they trusted" · ያፈቅሩ "they love" · ርኢ "see!" · ይትቤቀሎ "he avenges himself" · ጸዋጋነ "desert (of)".

**Treatment:** the stems were ruled as recommended → route `kit_ruling`, target NULL, entry_n per the §4 derivation (NULL where the basis names no entry); the 77 dependents + ለውእቱሰ → route `cascade_chain` on their stem (ለውእቱሰ on batch-83-settled ውእቱሰ, entry 6672 — the §3 fork's recommended composed gloss "to him (as for him)" keeps both branches of the ለ- fork visible); `gloss_lang` 'en'; the dated derivation + ruling note appended to each row's evidence as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`). One dependent carries the dossier's own parse correction (ስሕትክሙ "your (pl.) error": the recorded parse splits ክሙ as ክ+ሙ; the composition reads ክሙ as a unit — noted in its evidence).

**Not in this apply (verified byte-identical before and after):** the 46 forked dependents (§5 register); the 3 BLOCKED stems (ሐተ, ይት, አስሕቶ) and their dependents (incl. ኢይት, ወይት, blocked with ይት); the 232-stem §7 low-yield residue; the ይሰግዱ chain, as always.

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch84med-20261220112810` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence/gloss_lang/gloss_brief/proper_name == plan) — no drift, no skips. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 128 planned rows changed, matching the plan exactly; evidence changes pure appends; all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the dossier §1 scenario (b) projection exactly, no deviation:** **5,358 glossed forms / 16,070 tokens** (57.8% of forms; 72.1% of tokens). Book 93: **8,799 / 12,113 tokens = 72.6%**. Gloss CSV regenerated (9,276 rows; 5,358 / 16,070, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch84med_plan.py`, `apply_batch84med.py`, `verify_batch84med.py`, `regen_gloss_csv.py`; plan: `batch84med_apply_plan.json`; logs: `dryrun_batch84med_apply.log`, `dryrun_batch84med_verify.log`, `live_batch84med_apply.log`, `live_batch84med_verify.log`; dossier: `BATCH84_DOSSIER_2026-12-19.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-20 — Batch 85 HIGHs (standing blankets; top-residue pass)

The Batch 85 dossier (`~/workspace/meqabyan-gloss-work/BATCH85_DOSSIER_2026-12-20.md`) graded the top-residue pass over the unglossed residue remaining after batch 84 (3,918 forms / 6,224 tokens at extraction), ranked by token weight with a cutoff at ≥6 tokens (90 items; batch 84's 46 forks, the 232 §7 stems and their dependents excluded before ranking). Its HIGH set — **50 forms / 474 tokens / 217 book-93 tokens** — applied in ONE consolidated pass under Kit's standing blankets (HIGH, 2026-12-14; recorded-target chains/cascades, 2026-12-15). No new ruling was needed or taken.

**The 50 forms:** ወእመኒ "and if" · ወለእለ "and to those who" · ለምድር "to the earth" · ወዘንተ "and this" · ዘአልቦ "that has no, which lacks" · ልብከ "your (m.) heart" · ወከመዝ "and thus" · ወዘእንበለ "and except, and without" · እዴሁ "his hand" · ለኃጥአን "to sinners, for sinners" · ወምድር "and the earth" · አልቦሙ "they have no" · ወዝሙት "and fornication" · ወእምዝ "and then, and afterwards" · በንጹሕ "with pure, in purity" · ወብሩር "and silver" · በምዕር "in a moment" · ለሞት "to death" · ለአዳም "to Adam" · በጽድቅ "in righteousness" · ለሰብእ "to man, for man" · ርስተ "inheritance of" · ወአዘዘ "and he commanded" · ወአንተኒ "and you (m.)" · ወይቤሎ "and he said to him" · ፈቃድየ "my will" · ዲቤሆሙ "upon them" · በእሳት "with fire, by fire" · ምግባሩ "his work, his deed" · ወበህየ "and there" · ወበእንተ "and because of, and concerning" · ዘፈጠሮሙ "who created them" · ወእስከ "and until" · ወይእዜኒ "and now" · እምድር "from the earth" · ዘኢኮነ "that was not" · እዴከ "your (m.) hand" · ለኵሎሙ "to all of them" · እምእዴየ "from my hand" · ወአንተ "and you (m.)" · በሰማይ "in heaven" · አንትሙ "you (pl.)" · ለአቡነ "to our father" · ወያድኅኖሙ "and that he save them" · ይቤሎሙ "he said to them" · ነፍስክሙ "your (pl.) souls" · በቃለ "by the word of" · እምእዴሁ "from his hand" · ቃልከ "your (m.) word" · ክሣድከ "your (m.) neck".

**Treatment:** gloss set to the dossier candidate; `gloss_lang` 'en'; route per derivation — `cascade_chain` 48 (proclitic chains and suffix compositions on settled bases; target = base form, entry_n per derivation), `cascade_construct` 1 (ርስተ, construct of ርስት n6524), `dillmann_headword` 1 (አንትሙ, the 2mpl pronoun presented expressly in the paradigm of አንተ n5739); the dated derivation note appended to each row's evidence as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`). Two derivations are recorded in their rows' notes as having no ordinary chain target: ፈቃድየ composes on ፈቃደ (the headword ፈቃድ's settled in-layer stem row — the batch-83 treatment of ፈቃዶ), and በምዕር composes directly on Dillmann headword ምዕር n1500, which is not a corpus row (target NULL; the entry itself presents ለእንተ ምዕር "in a moment").

**Not in this apply (verified byte-identical before and after):** batch 85's 40 MEDIUMs (paradigm cells, the -ኦሙ stacking class, named forks — bulk-queue mediums awaiting Kit's ruling); the 46 batch-84 forked dependents (widget ruling in progress); the 232-stem §7 residue and its dependents; the ይሰግዱ chain, as always.

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch85high-20261220125211` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence/gloss_lang/gloss_brief/proper_name == plan) — no drift, no skips. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 50 planned rows changed, matching the plan exactly; evidence changes pure appends; all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the dossier §2 scenario (a) projection exactly, no deviation:** **5,408 glossed forms / 16,544 tokens** (58.3% of forms; 74.2% of tokens). Book 93: **9,016 / 12,113 tokens = 74.4%**. Gloss CSV regenerated (9,276 rows; 5,408 / 16,544, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch85high_plan.py`, `apply_batch85high.py`, `verify_batch85high.py`, `regen_gloss_csv.py`; plan: `batch85high_apply_plan.json`; logs: `dryrun_batch85_apply.log`, `dryrun_batch85_verify.log`, `live_batch85high_apply.log`, `live_batch85high_verify.log`; dossier: `BATCH85_DOSSIER_2026-12-20.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-20 — §7 stem-residue HIGHs (standing blankets; segmentation-class stem pass)

The stem-residue dossier (`~/workspace/meqabyan-gloss-work/STEM_RESIDUE_DOSSIER_2026-12-20.md`) graded all 232 low-yield stems batch 84 set aside at §7 (each ≤2 dependent tokens at extraction), with their §A.6.1 segmentation dependents. Its HIGH set — **the 45 HIGH stems of §2 + their 43 cleanly-composing dependents + §1's 3 clean dependents of already-settled stems = 91 new forms / 212 tokens / 112 book-93 tokens** — applied in ONE consolidated pass under Kit's standing blankets (HIGH, 2026-12-14; recorded-target chains/cascades, 2026-12-15). No new ruling was needed or taken. The dossier's own projection was computed against the pre-batch-85 baseline; the end state below is re-derived from the live DB (base 5,408 / 16,544, book 93 at 9,016).

**The 45 stems:** ከማከ "like you (m.)" · ሕጎ "his law" · አብያተ "houses of" · ነበሩ "they sat, they dwelt" · ስሙ "his name" · ሑር "go!" · ትእዛዛቲሁ "his commandments" · ጻድቃንሰ "as for the righteous" · ሰዓተ "hour of" · ስሞ "his name" · ቤቶ "his house" · መጻሕፍተ "books of" · ዘርኡ "his seed, his offspring" · ፍሬያተ "fruits of" · እምንዳቤ "from affliction" · ካህናተ "priests of" · መቃብዮስ "Maqabyos (name)" · ቈላተ "valleys of" · ውእቶሙ "they (m.)" · ዓመታተ "years of" · ደመናተ "clouds of" · ደሞ "his blood" · ዚአከ "your (m.), yours" · ቤቱ "his house" · ሞቱ "his death" · ሕዝቡ "his people" · መዓዛ "fragrance, sweet smell" · ዓውሎ "storm, whirlwind" · ዓቅም "measure, limit" · ፈጣሬ "creator of" · ተግባሩ "his work" · ክሣደ "neck of" · ወባርቅ "Barak" · አንቲ "you (f.)" · እግዚኡ "his lord" · ፀዋጋን "desert, wilderness" · መርዶክዮስ "Mordecai" · ቅድሜሆሙ "before them" · ሐሩረ "heat of" · ሀሊበ "milk of" · ሊተሰ "as for me" · ኢይትዓደወ "he does not transgress" · ዲቦራ "Deborah" · ዓቃቤ "keeping, guard" · ደስያተ "islands of".

**The 46 dependents:** ለዘዘራዕከ "to what you sowed" · ብዙኃን "many" · ወጸዋጋን "and desert" · ዘከማከ "that is like you" · ወሕጎ "and his law" · አብያት "houses" · ወአብያተ "and the houses of" · ወነበሩ "and they sat" · ለስሙ "to his name" · በትእዛዛቲሁ "in his commandments" · ወትእዛዛቲሁ "and his commandments" · ወጻድቃንሰ "and as for the righteous" · ሰዓት "hour" · መጻሕፍት "books" · በዘርኡ "in his seed" · ወለዘርኡ "and to his seed" · በፍሬያተ "in the fruits of" · ወፍሬያተ "and the fruits of" · ካህናት "priests" · ወካህናተ "and the priests of" · ወመቃብዮስ "and Maqabyos" · ወቈላተ "and the valleys of" · ወውእቶሙ "and they" · ወዓመታተ "and years of" · ዓመታት "years" · ደመናት "clouds" · ዘዚአከ "that is yours" · እምቤቱ "from his house" · ለሕዝቡ "to his people" · ለመዓዛ "for fragrance" · ወበዓውሎ "and with storm" · ለፈጣሬ "to the creator of" · በተግባሩ "in his work" · ክሣደኪ "your (f.) neck" · ወአንቲ "and you (f.)" · ወእግዚኡ "and his lord" · ወፀዋጋን "and desert" · ለመርዶክዮስ "to Mordecai" · በቅድሜሆሙ "before them" · እምሐሩረ "from the heat of" · ወሀሊበ "and milk of" · ወሊተሰ "and as for me" · ወኢይትዓደው "and does not transgress" · ወዲቦራ "and Deborah" · ዓቃቤሁ "his keeper" · ደስያት "islands".

**Treatment:** gloss set to the dossier candidate; `gloss_lang` 'en'; route per derivation — `cascade_chain` 67 (suffix/enclitic compositions on settled bases and all 46 dependents on their stems), `cascade_construct` 13 (construct stems on their base forms), `dillmann_headword` 6 (ከማከ presented verbatim in ከመ n6045; ሑር, the imperative singular of the n854 family; መዓዛ / ዓውሎ / ዓቅም / ዓቃቤ, unique one-edit variants of Dillmann headwords n1530 / n7219 / n7094 / n7114), `name` 4 (መቃብዮስ, ወባርቅ, መርዶክዮስ, ዲቦራ — `proper_name` set, per Kit's name rule), `kit_ruling_variant` 1 (ኢይትዓደወ, recorded variant of a Kit-ruled form); the dated derivation note appended to each row's evidence as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`). Three derivation records are stated openly in their rows' notes: ተግባሩ composes directly on Dillmann headword ተግባር n8439, which is not a corpus row (target NULL — the batch-85 በምዕር treatment); ፍሬያተ's construct chains on the settled headword ፍሬ n9919 because the absolute row ፍሬያት is itself unsettled residue (the batch-85 ርስተ pattern); ጻድቃንሰ chains on ጻድቃን, whose own row is batch 85's MEDIUM item at the identical candidate "the righteous" — the HIGH grade rests on the Kit-ruled -ሰ topic-enclitic formation (ውእቱሰ precedent; batch 84's ኃጥአንሰ).

**Not in this apply (verified byte-identical before and after):** the §7 MEDIUM stems (167) and their clean dependents; the 17 BLOCKED stems of dossier §4 (ኃው, ፍርህዎ, ድረ, እሰ, ሐዩ, ስማዕ, ትት, ወአ, ሀበ, ንቱ, ሦከ, ኢያ, ኢይትከሃል, ዓለወ, ድልወ, የዋሃ, ወርዱ) and their dependents; the 75 forked §7 dependents (§5 of the dossier — suffix-stacking and paradigm-cell classes, direct-settle leads stated); batch 85's 40 MEDIUMs; the 46 batch-84 forked dependents (widget ruling in progress); the ይሰግዱ chain, as always. The 3 already-settled §1 stems (ዘዘራዕከ, ብዙኃነ, ጸዋጋን) were verified settled and were NOT targets — only their dependents fired.

Pre-apply backup: `backups/bible_v2.db.bak-pre-stem7high-20261220131044` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence/gloss_lang/gloss_brief/proper_name == plan) — no drift, no skips. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 91 planned rows changed, matching the plan exactly; evidence changes pure appends; all other rows byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — re-derived from the live DB, no deviation from the plan projection:** **5,499 glossed forms / 16,756 tokens** (59.3% of forms; 75.2% of tokens). Book 93: **9,128 / 12,113 tokens = 75.4%**. Gloss CSV regenerated (9,276 rows; 5,499 / 16,756, matching the live DB, zero mismatches on a full CSV↔DB comparison).

Scripts: `~/workspace/meqabyan-gloss-work/build_stem7high_plan.py`, `apply_stem7high.py`, `verify_stem7high.py`, `regen_gloss_csv.py`; plan: `stem7high_apply_plan.json`; logs: `dryrun_stem7_apply.log`, `dryrun_stem7_verify.log`, `live_stem7high_apply.log`, `live_stem7high_verify.log`; dossier: `STEM_RESIDUE_DOSSIER_2026-12-20.md`. Not shipped to GitHub.

## Follow-up applied 2026-12-20 — Batch 84 forks (Kit's widget rulings + suffix-stacking class ruling)

The 46 forked dependents of the Batch 84 dossier §5 register (151 tokens) were ruled by Kit one at a time via widgets on 2026-12-20, from the widget-ready fork records in `BATCH84_FORKS_2026-12-20.md`. **44 forms settled in ONE consolidated pass** (44 forms / 149 tokens / 71 book-93 tokens), all with route `kit_ruling`, target NULL, `entry_n` per the derivation entry named in the fork record's basis (አሐተ n5433, ፀሮሙ n9688, ነስሕ n4821, ሰማዕከ n2545, ለአስሕቶ n2491, አርኢ n2240; NULL elsewhere). **2 forms HELD** (see below).

**The 33 individual widget rulings:** አሐተ "one (f.)" · ፀሮሙ "their enemy" · ነስሕ "repent!" · ሰማዕከ "you heard" · አኮኑ "is/are not" · ፍኖቶሙ "their way" · ርእሶሙ "their head" · አዘዞሙ "he commanded them" · ንዋዮሙ "their goods" · ብሔሮሙ "their land" · ይመጽኡ "they come" · ይሑሩ "they go" · ለአስሕቶ "for deception" · ይበልዑ "they devour" · ይዕቀቡ "they keep, they guard" · የአምኑ "they believe" · ትበልዑ "you (m.) eat" · ወለኃጥአንሰ "and as for the sinners" · ይትቤቀሎሙ "he avenges himself on them" · የሐውርዋ "who go after her" · ኢየዓቅቡ "they do not keep" · ዘስሕተ "who erred" · ለዘኢየዓቀቡ "(those) who do not keep" · ኢየዓቀቡ "they do not keep" · ይነሥኡ "they take up" · ሞዓብኒ "Moab also" · ትሰማዕ "you (m.) hear" · ዘኢሰማዕኪ "that you (f.) did not hear" · አብዝኃ "greatly" · ርኢኩ "I saw" · ትርኢ "you (m.) see" · አርኢ "I show" · ወዘኢይትቤቀሎ "and who does not avenge himself".

**The 11 class-ruled forms** (suffix-stacking simplification — Kit, 2026-12-20: "all of this form same simplification"; branch A, the true parse, re-attaching the suffix to the base): ቃሎሙ "their word" · ያፈቅሮሙ "he loves them" · ባረኮሙ "he blessed them" · አድኀኖሙ "he saved them" · ምግባሪክሙ "your (pl.) deeds" · ከርሦሙ "their belly" · ኃይሎሙ "their strength" · ክብሮሙ "their glory" · አድኃኖሙ "he saved them" · ቃሎኒ "my word" · ቀተሎሙ "he killed them".

**Ruling history recorded in the rows' evidence:** አኮኑ was ruled branch **B** — "is/are not", the negative-particle reading (3/3 sampled contexts negative) — superseding the dossier's branch-A causative-perfect analysis of አኮነ. ይመጽኡ: Kit first ruled HOLD on its widget, then undid the hold and took the recommendation ("they come"). አብዝኃ: Kit took the lean ("greatly") over the fork prep's recommended hold. Each settled row's evidence carries a dated note naming the fork, the ruled branch, and the superseded branch/parse, appended as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`).

**HELD, untouched (verified byte-identical before and after, still gloss-NULL):** ንሕነሰኪ (fork #35 — the -ኪ on a topic-marked pronoun is genuinely unaccounted for) and ይበክዩነ (fork #41 — the -ነ object/enclitic question undetermined on a single token). Kit ruled hold unsettled for both.

Pre-apply backup: `backups/bible_v2.db.bak-pre-forks84-20261220133427` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence/gloss_lang/gloss_brief/proper_name == plan) — no drift, no skips. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 44 planned rows changed, matching the plan exactly; evidence changes pure appends; the 2 held forms byte-identical; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the plan projection exactly, no deviation:** **5,543 glossed forms / 16,905 tokens** (59.8% of forms; 75.8% of tokens). Book 93: **9,199 / 12,113 tokens = 75.9%**. Gloss CSV regenerated (9,276 rows; 5,543 / 16,905, matching the live DB, zero mismatches on a full CSV↔DB comparison).

Scripts: `~/workspace/meqabyan-gloss-work/build_forks84_plan.py`, `apply_forks84.py`, `verify_forks84.py`, `regen_gloss_csv.py`; plan: `forks84_apply_plan.json`; logs: `dryrun_forks84_apply.log`, `live_forks84_apply.log`, `live_forks84_verify.log`; fork records: `BATCH84_FORKS_2026-12-20.md`. Not shipped to GitHub.

### Combined MEDIUM pass (Batch 85 MEDIUMs + §7 stem-residue MEDIUMs) — 2026-12-20

Kit ruled batch 85's MEDIUMs as recommended (2026-12-20 05:35 PT) and directed the §7 stem-residue MEDIUM group into the same batch (2026-12-20 05:37 PT). One consolidated apply, **346 forms / 845 tokens**: SET 1 = batch 85's 40 MEDIUMs / 357 tokens / 164 book-93 (the MEDIUM set of `BATCH85_DOSSIER_2026-12-20.md`, verbatim); SET 2 = §3 of `STEM_RESIDUE_DOSSIER_2026-12-20.md` — 167 MEDIUM stems / 321 tokens + 139 cleanly-composing dependents / 167 tokens = 306 forms / 488 tokens / 255 book-93 (the dossier's scenario (b) minus scenario (a); set arithmetic asserted in the plan). The two sets are **disjoint** (asserted at plan build) — no form carries dual derivations.

**Set 1 (route `kit_ruling`, 40):** እመሂ "whether, or" · ይትነሥኡ "they will rise (again)" · ንዋየ "gear of, implements of" · ይብሉ "they say" · ነፍሶሙ "their souls" · ወመኳንንት "and rulers, and judges" · ዘለዓለም "of eternity, eternal" · ወእመሰ "and if, and when" · የሐውሩ "they walk, they go" · ይገብር "he does, he makes" · የአምር "he knows" · ጻድቃን "righteous ones" · ቦሙ "on them, against them" · ያፈቅርዎ "who love him, they love him" · ዘገበርከ "which you have done" · ወኮነት "and it was, and it became" · ወለእለሰ "and to those who (as for them)" · ወይገብር "and he does, and he makes" · አርእዮሙ "I show them" · በመዓትየ "in my wrath" · በእከዮሙ "in their evil" · በላዕሉ "above" · ፈቃዶሙ "their will" · ይከውኑ "they will be, they become" · ለጻድቃን "to the righteous" · ፍናዊሁ "his ways" · መዓልተ "by day" · ወይኖሙ "their vine, their vineyard" · ወአውሥኡ "and they answered" · ዘይቀትል "who kills" · ይረውፁ "they run" · ሕይወቶሙ "their life" · ቢጾሙ "their fellows" · ዘረከቦሙ "that he found them" · ባቲ "in which, wherein" · ትገብር "you (m.) do" · አልባቲ "in which there is no" · ዓይን "eye" · ይሣቅይዎሙ "they afflict them" · ዘእምኀበ "that is from, which comes from".

**Set 2 stems (route `kit_ruling`, 167):** the full list is in RULINGS_2026-12-14.md, "Batch 85 MEDIUMs + §7 stem-residue MEDIUMs — combined pass" (2026-12-20); each stem's evidence note carries its dossier Basis verbatim with the superseded state. **Set 2 dependents (route `cascade_chain` on their stems, 139):** ዘይከውን "that it will be" · በእደዊሁ "by his hands" · ለባሕቲቱ "for him alone" · ለደቂቁ "to the children" · በኆፃ "in the sand" · በመዋዕሊሁ "in his days" · ወመዋዕሊሁ "and his days" · በጽንዓ "with firmness" · ኢሐፀ "did not diminish" · ወሐፀ "and was short" · ኢሰምዓ "did not hear" · ወሰምዓ "and he heard" · ወተካየደ "and he made a covenant" · ወይሬእዩ "and they see" · ለዕቡያን "to the proud" · መድኃኒት "savior" · እምንዑሰ "from the small" · ወንዑሰ "and the small" · ወአዝማዲሆሙ "and their kinsmen" · ወዓበየ "and he refused" · ዓበየኒ "he refused me" · ወዓበይተ "and the great ones" · ወዕቤረ "and widows" · ወይትናዘዙ "and they are comforted" · ዘኃረየ "whom he chose" · ዘፈቀዱ "who wished" · ለመዛግብተ "to the treasuries of" · ወአልባሰ "and garments of" · ኢትነውም "she does not sleep" · ወትነውም "and she sleeps" · ኢንትነሣእ "we do not rise" · ኢየዓቢ "he is not great" · ዘየዓቢ "who is great" · ኢያከብሩኒ "they do not honor me" · እምአኃዊሁ "from his brothers" · ወአኃዊሁ "and his brothers" · እምይእዜሰ "from now" · ወይእዜሰ "and now" · ወተቀጥቀጡ "and they were crushed" · ወአመሂ "and whether" · ወአባግዓ "and sheep" · ወአዕባነ "and bars" · ወኢኃደገ "and he did not leave" · ወኢያትረፉ "and they did not remain" · ወእገሪሁ "and his feet" · ወእገብር "and I do" · ዘእገብር "which I do" · ወየኃድር "and he dwells" · ወያወጽሑ "and they pour out" · ዘያወጽሑ "which they pour out" · ወይቀውሙ "and they stand" · ዘኢያሠነዩ "who did not do good" · ዘጌሠመ "that tomorrow" · ወኅጠተ "and grain" · ዘየኃልፍ "that passes away" · ለአማልክቲሆሙ "to their gods" · ወይትመየጡ "and they return" · እምዘይትፌነዉ "from those who are sent" · ወበመቅሠፍቱ "and by his scourging" · ወያበርህ "and he shines" · ወይሜህሩ "and they teach" · ወይኤዝዝ "and he commands" · ለሲሳየ "for food" · ሕያዋን "living ones" · በክነፊሆሙ "with their wings" · በዘያጠፍዖሙ "by that which he will destroy them" · ኅሥርት "humiliation" · ንዑሳን "small ones" · ኢታእምር "does not know" · ኢትዜከር "you do not remember" · እምአጽናፈ "from the ends of" · ወራዙት "young men" · ወተመይጡ "and they returned" · ወተዓውሮ "and he transgressed" · ወትሁብ "and it gives" · ወትትፌሣሕ "and you will rejoice" · ወአርትዑ "and they established" · ወኢኑዛዜ "and no consolation" · ወእምተወክሎ "and than trust" · ወያሠኒ "and he makes good" · ወይትገበራ "and he works" · ወይትጋብኡ "and they gather" · ወይፀውሩ "and they carry" · ዘትመውት "who dies" · ዘኃረዮ "whom he chose" · ዘይኔስሑ "who repent" · ለአኃዊሆሙ "to their brothers" · ለዓቀብተ "for the guard" · መዳልው "scales" · ምግባራት "works" · በመታክፍቲሆሙ "on their shoulders" · በረዓደ "with trembling" · በነሢኦ "by taking" · በዘይኴንኖሙ "by that which he will judge them" · ኢትትረአይ "it is not seen" · ኢኀደጉ "they did not forsake" · ኢኃደጉ "they did not forsake" · ኢያመልክዎ "they do not worship him" · ኢያጥፍዖሙ "he will not destroy them" · ኢያፈቅረከ "he will not love you" · እምጽንፋ "from its end" · ወሀለዋ "and they (f.) were" · ወለአማልክቲሃ "and to her gods" · ወሐራጊተ "and she-goats" · ወመንግሥትከሰ "and your kingdom, for its part" · ወመዊዓ "and victory" · ወማህረኩ "and plunder" · ወረሰዩ "and they made" · ወሰይጣናት "and Satans" · ወሰዱቃውያን "and Sadducees" · ወቀተሉ "and they killed" · ወበላዕያነ "and eaters" · ወተሠወሩ "and they hid" · ወትትዔበይ "and you exalt yourself" · ወነስሑ "and they repented" · ወአልህምተ "and cattle" · ወአስሐተቶ "and she led her astray" · ወአተዉ "and they entered" · ወአዕረፉ "and they rested" · ወኢኃደጎ "and he did not leave him" · ወኤዶምያስ "and Edomias" · ወእገሪሆሙ "and their feet" · ወኮኖ "and he was" · ወዓማፅያነ "and violent ones" · ወዕፀወ "and trees" · ወዘተናገሩ "and what they spoke" · ወዝቡሐ "and the slaughtered" · ወያእምሩ "and they know" · ወይትመዓዖሙ "and they are angry" · ወይትቀነይ "and he serves" · ወይትናገር "and he speaks" · ወይትዌከፍ "and he is accepted" · ወይወርሱ "and they will inherit" · ወይጼሊ "and he prays" · ወድበ "and bear" · ዘሰከቡ "who lay down" · ዘእቀሥፍሂ "whom I scourge" · ዘይትኴነን "who is judged" · የኀብሩ "they join together".

Excluded, untouched: the 17 BLOCKED §7 stems (§4) and their dependents, the 75 forked §7 dependents (§5), the 2 fork holds (ንሕነሰኪ, ይበክዩነ — still gloss-NULL), and the ይሰግዱ chain. Each settled row's evidence carries a dated note (derivation Basis verbatim for the ruled forms; the composition and parent for dependents; superseded state) appended as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`). Routes: `kit_ruling` 207, `cascade_chain` 139.

Pre-apply backup: `backups/bible_v2.db.bak-pre-combinedmed-20261220135152` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (gloss still NULL; live route/target/entry_n/evidence sha256/gloss_lang/gloss_brief/proper_name == plan) — **no drift, no skips**. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 346 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the plan projection exactly, no deviation:** **5,889 glossed forms / 17,750 tokens** (63.5% of forms; 79.6% of tokens). Book 93: **9,618 / 12,113 tokens = 79.4%**. Gloss CSV regenerated (9,276 rows; 5,889 / 17,750, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_combinedmed_plan.py`, `apply_combinedmed.py`, `verify_combinedmed.py`, `regen_gloss_csv.py`; plan: `combinedmed_apply_plan.json`; logs: `dryrun_combinedmed_apply.log`, `dryrun_combinedmed_verify.log`, `live_combinedmed_apply.log`, `live_combinedmed_verify.log`. Not shipped to GitHub.

### Batch 86 — research-round consolidated pass — 2026-12-20

Kit ruled at 06:49 PT: "Build batch 86 from the research as proposed" — the 2026-12-20 research round (`RESEARCH_ROUND_1_2026-12-20.md`; `RESEARCH_ROUND_2_2026-12-20.md` + section files R2 §1A/1B/1C, §2, §3) applied as ONE consolidated pass. **215 rows changed = 213 NULL settles + 2 dump-era quality corrections** (HIGH 104 forms / 267 tok; MEDIUM 111 forms / 158 tok; net glossed-token gain 423). Routes: `kit_ruling` 211, `cascade_chain` 4 (ዘዓለወ "who disobeyed" on ዓለወ, n6924; ወሦከ "and a thorn" on ሦከ, n1904; ወኢይትከሃል "and it is not able" on ኢይትከሃል; ዘድልወ "that is prepared" on ድልወ — dependents on stems settled in the same transaction). Full dossier: `BATCH86_DOSSIER_2026-12-20.md` (work dir).

**R2 §1 canon-string dependents, HIGH (91 forms / 251 tok):** ርትዕት "righteousness; the right / orthodox (way, faith)" · በአፈ "by / in the mouth of; (with ሐፂን) by the edge of" · ከለዳውያን "the Chaldeans" · ክቡራን "honoured / glorious ones, nobles" · ወሌሊተ "and at night" · ይሴብሕዎ "they praise him" · ገበርከ "you (m.) did / made" · ቀደምት "the first / former ones" · ብዕሎሙ "their wealth" · ትትነሣእ "you (f.) will be taken up / raised" · ኄራን "good men, the good" · አፉሁ "his mouth" · ወአማልክቲከ "and your gods" · ወአንቲሰ "and you (f.), for your part" · ወይትፌሣሕ "and he rejoices" · ይመስሎ "he is like / it seems (to him)" · ይእተ "that" · ይኩኑ "they (may) be / become" · ይወርድ "he descends / goes down" · ይግበሩ "they do / that they do" · ምድሮሙ "their land" · ረሲዓን "the wicked / impious ones" · ረድኤቶሙ "their help / their helper" · በሊዕ "in eating" · በሥነ "in / by the beauty (excellence) of" · ነገሮሙ "their speech / their word" · አብድንቲሆሙ "their corpses" · አኃዝዎሙ "they seized them" · አእምር "I know / let me know" · አድኅኖሙ "he saved / delivered them" · ኢይትረከብ "it / he will not be found" · እምድኅሬሆሙ "after them" · እሞሙ "their mother" · ኪሩቤል "the cherubim" · ወሤመ "and he set / appointed" · ወወርኃ "and the moon" · ዓረብ "Arabia / the Arabs" · ዘእቀትል "that I kill / I who kill" · ዘዚአሃ "that which is hers, her own (place)" · ዘይትሐወስ "that which moves, every moving thing" · ዝክሮሙ "their remembrance" · ይብልዑ "they eat, that they may eat" · ለአግብርቲከ "to your servants" · ሐቅሎሙ "their field" · መሥዋዕቶሙ "their sacrifices" · ማያት "waters" · በላዕነ "we ate, we have eaten" · በሌሊተ "at night, in the night" · በመንፈሱ "by/in his spirit" · በአብዝኆ "in the abundance of, in much (talking/drinking)" · በአፍራሰ "in/with horses" · በእንቲአከ "concerning you, for your sake" · በውስቴቶሙ "in their midst, among them" · ትሑታን "the humble" · ትብሉ "you (pl.) say" · ትወርድ "you will descend, go down" · ነቢያት "prophets" · ነፋሳት "winds" · ንቀውም "we shall stand, let us stand" · አብትር "rods, staffs" · አዋልደ "daughters (of Cain)" · አፉሆሙ "their mouth" · እሁበከ "I will give you, I give you" · እንግርከ "let me tell you" · እዴየ "my hands" · ወሤሞ "and he set/appointed him" · ወሥርዓቱ "and his ordinance" · ወብሩረ "and silver" · ወተፋቅሮ "and (mutual) love" · ወአብደሩ "and they preferred / chose" · ወአእመረ "and he / I knew" · ወእከውን "and I will be" · ወወርኀ "and the moon" · ወወድቁ "and they fell" · ወዘበጦ "and he struck" · ወይሴሲ "and he feeds / nourishes" · ወይቤለኒ "and he said to me" · ወይትዋነዩ "and they play / make sport" · ወይትጋነይ "and he humbles himself / supplicates" · ወይግዕሩ "and they cry out" · ወጐዩ "and they fled" · ውሉዶሙ "their sons / children" · ዘረከቡ "that they found / obtained" · ዘይትመሰው "that melts" · ይረግሙከ "they curse you" · ይኄይስ "it is better / preferable" · ይፌኑ "he sends" · ገበርነ "we did / we have done" · ግበሪሃ "its / her equipment" · ጽኑዓን "firm / strong ones" · ፈነዎሙ "he sent them".

**R2 §1 named-fork MEDIUMs (30 forms / 64 tok):** ዓውዶሙ "(those) around them" · ወበሥርዓቱ "and in / by his ordinance (law)" · የአምሩ "they know" · ሰሞሙ "their name" · በአዕፃዳተ "in the courts (of paradise)" · ትነብር "you remain (forever)" · አማልክቲክሙ "your (pl.) gods" · አወርሶሙ "I will make them inherit, I will give them as inheritance" · አግኅሦሙ "he took them aside, he drew them away" · እማይ "from water" · እምንዑሶሙ "from their small ones (to their great ones)" · ወተለዓለ "and he was exalted / and it was lifted up" · ወኃጥኡ "and they sinned" · ወአልሐቆሙ "and he joined / attached them" · ወአውረዶሙ "and he brought them down" · ወኢታድሉ "and do not favour (a face)" · ወኢፈርሆ "and he did not fear (him)" · ወዓቂበ "and keeper of" · ወያረውያ "and it waters (the earth)" · ወይትመሐፀኑ "and they are entrusted with / receive in trust" · ዕሡራን "bound ones / prisoners" · ዘራእከ "that you sow / your sowing" · ዘርኦሙ "their seed (offspring)" · ዘይኴንኖ "that judges him / who judges him" · የሀቦ "that he give (it/him)" · የኃሥሥዎ "he seeks them" · ያኃልቆሙ "he will consume / destroy them" · ይኳንንዎሙ "he judges them" · ይፈቅርዎ "(those who) love him" · ገራውህ "fields".

**R2 §2 widened-queue HIGHs (6 forms / 6 tok):** ሐቋሆሙ "their loins" · በአክዋል "with apples (apple-like fruit)" · በእንቲአሃ "because of her" · ኢይሠየሙ "they are not appointed" · ይውዕል "he spends the day (at his work)" · ዘእንበሌከ "except you, besides you (other than you)".

**R2 §2 MEDIUMs (4 forms / 4 tok):** በውግረተ "by a throw/hurling (of a wooden missile)" · በየውሃት "in gentleness, with meekness" · ኢይበቍዖሙ "it does not profit/benefit them" · ወእንታክትኒ "and that (woman) also".

**R2 §3 HIGH (1 form / 1 tok):** ዓረፍት "wall".

**R2 §3 Leslau-queue MEDIUMs (9 forms / 9 tok):** ዱኒ "…pursued me" · ወኃጥአ "and he lacked, was without (one who…)" · ዘታስት "that you mislead, lead astray" · ፍራ "fruit (of)" · ገራዊሆሙ "their fields" · አዓትት "I will remove, take away" · እሲዝዝ "I command, I rule" · እኢዝዝ "I command, I rule" · ወይከም "and may he be".

**R1 MEDIUM direct-settle-ready forked dependents (63 forms / 75 tok):** ሀለዉከ "from where you are" · ሀበኒ "give me!" · ለአበ "to (your) fathers" · ለዕቤራተ "for the captive women" · ሐመይዎሙ "they wronged them" · መዋዕሊክሙ "your (pl.) days" · ሠናያት "good things" · ቅኔክሙ "your bondage" · በአልባሰ "in garments" · በዓውደ "around" · ተፈሣሕነ "we rejoiced" · ትበጽሑ "you (pl.) will reach" · ትዕቀብ "you keep" · ትፈድዮሙ "you repay them" · ኃዘን "grief" · ኅድግዎ "forsake them" · ንሑር "let us go" · ንስማዕ "let us hear" · አልህምቲክሙ "your (pl.) cattle" · አኃው "brothers" · አንብብ "that I speak" · አድኅኑ "save! (pl.)" · አጽንዓ "he hardened" · አፈቅሮሙ "I love them" · አፍርህዎሙ "they frightened them" · ኢየአምሩክሙ "they do not know you (pl.)" · እምንዳቤሆሙ "from their affliction" · እምንዳቤክሙ "from your (pl.) affliction" · እምድረ "from the land of" · እሰከ "until" · እደዊክሙ "your (pl.) hands" · ካልዓነ "another" · ወሞቱ "and they died" · ወሦከ "and a thorn" · ወቀዳሜ "and the former things" · ወባርቅሃ "her Barak" · ወትትክል "and you can" · ወኊልቆሙ "and count them!" · ወአሥራተኒ "and my tithe" · ወአፍርህዎ "and he frightened them" · ወኢይትከሃል "and it is not able" · ወዓቅምዎሙ "and they bound them" · ወያመልኮሙ "they worship them" · ወይሴስዮሙ "and he nourishes them" · ወይከውሙ "and it will be theirs" · ዓውደሙ "around them" · ዕቤር "widows" · ዘድልወ "that is prepared" · ዘገብረት "maidservant of" · የሀቡ "that they give" · የሐዩ "he lives" · የዋሃነ "the gentle ones" · ይሑር "that he go" · ይስሕብዎ "he draws him" · ይትቃወምዎ "he opposes him" · ይነግሡ "they will reign" · ይከውኖሙ "it will be theirs" · ይወርዱ "they will go down" · ይዕቀብ "he keeps" · ይፍልጡ "they know, they distinguish" · ይፍዲከ "he will repay you" · ገቢሮሙ "their doing" · ፍናዊክሙ "your (pl.) ways".

**R1 HIGH forked dependents (4 forms / 7 tok):** ስሞሙ "their name" · ቤቶሙ "their house" · ዘዓለወ "who disobeyed" · ደሞሙ "their blood".

**R1 blocked-stem HIGH yields (2 forms / 2 tok):** ዓለወ "he disobeyed, he transgressed" · ሀበ "where".

**R1 blocked-stem MEDIUM yields (5 forms / 6 tok):** ፍርህዎ "fear of (the Lord)" · ስማዕ "hear!" · ሦከ "thorn (of)" · ኢይትከሃል "it is not able, it cannot be" · ድልወ "prepared".

**The 2 corrections (supersessions, prior dump gloss preserved in evidence, `gloss_brief` recomputed):** ዓረፍት — dump-era ሰቋሪ material superseded by "wall" on the n7057 ዐ-spelling attestation (the batch-5b hold rested on n7053 ዕረፍት, a different letter); ወኃጥአ — dump-era አሠናዬ material superseded by "and he lacked, was without (one who…)" on the verb entry n4689 ኀጥአ. Both corrections were asserted against the recorded dump gloss text (sha256) — no drift.

Excluded, untouched (asserted disjoint at plan build): the split-tail artifacts / proven non-lexemes ሐዩ, ንቱ, ድረ, ትት, ወአ, ኢያ, ይት; the 2 still-forked dependents ውእቶሙኒ, ቀዳሜሁ; the 6 dead leads; the 11 still-blocked stems; the 25 still-held Leslau-queue forms; አመክሮ; the R2 §2 blocked 5; the R2 §1 unidentified ሬማት, ወም; the 2 fork holds (ንሕነሰኪ, ይበክዩነ); the ይሰግዱ chain. Each settled row's evidence carries a dated note (dossier derivation + Kit's 2026-12-20 06:49 PT ruling; superseded state) appended as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`).

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch86-20261220145836` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (NULL settles: gloss still NULL, live state == plan; corrections: current gloss == recorded dump text) — **no drift, no skips**. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 215 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok. (A runtime restart interrupted the first live verify run after the apply had committed; the verify was re-run read-only to completion — VERIFY OK.)

**Totals — match the plan projection exactly, no deviation:** **6,102 glossed forms / 18,173 tokens** (65.8% of forms; 81.5% of tokens). Book 93: **9,853 / 12,113 tokens = 81.3%**. Gloss CSV regenerated (9,276 rows; 6,102 / 18,173, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch86_plan.py`, `apply_batch86.py`, `verify_batch86.py`, `regen_gloss_csv.py`; plan: `batch86_apply_plan.json`; logs: `batch86_plan_build.log`, `dryrun_batch86_apply.log`, `dryrun_batch86_verify.log`, `live_batch86_apply.log`, `live_batch86_verify.log`; dossier: `BATCH86_DOSSIER_2026-12-20.md`. Not shipped to GitHub.

### Batch 87 — the singleton batch — 2026-12-20

One consolidated pass of **661 one-token forms** (HIGH 340 + MEDIUM 321), the sets verbatim from `BATCH87_DOSSIER_2026-12-20.md` (pipeline data in `b87/`). Levers: (a) unique one-edit variant 603 — (b) segmentation on a now-settled stem 17 — (c) canon-string stem identification 23 — (d) spelling doublet 12 — (e) direct Dillmann attestation 6. Routes per lever under standing practice: `kit_ruling_variant` (one-edit assignments, variant relations, doublets), `cascade_chain` (clean compositions on settled/recorded stems), `kit_ruling` (variant-grade identified stems), `dillmann_body` (body attestations).

**Latin rendering (213 forms):** 213 graded candidates reproduced a settled source gloss still standing as Latin dump text — the dossier flagged 142 by its marker heuristic; plan-build inspection found 71 further Latin-dump candidates the heuristic missed. Every one was rendered into English at apply time from the source entry's head senses, recomposed with the form's own affixes per the dossier derivation (the rendering is recorded in each row's evidence note); no Latin was stored as a gloss.

**HIGH (340 forms / 340 tok):** ሄራን "good men, the good" · ለሐሰት "to a lie, to falsehood" · ለሕያዋን "to living ones" · ለሕግየ "to my law, my statutes" · ለመጽሐፍ "to a book, to a writing" · ለምሕረት "to mercy, to compassion" · ለምንትኪ "why, for what (to you, f.)" · ለምዉታን "to the dead" · ለርአሰሙ "to be chief over them" · ለሲሳይ "for food" · ለቅዱስ "to the holy one" · ለባሕተቱ "for him alone" · ለትሑታን "to the humble" · ለኃያላን "to the mighty / powerful ones" · ለአበዊነ "to fathers of" · ለአንስሳ "beast, cattle" · ለእቡያን "to the proud" · ለእኁከ "to your brother" · ለዕጐለ "to those who" · ለዘሀሎ "to that is" · ለዘፈጠሮ "to that he created him" · ለይኩኑ "to they (may) be / become" · ለገነት "to the garden, to paradise" · ለጸላእቱ "to his enemies" · ሐቅልከ "your field" · መላእክትየ "messengers, angels" · መልእክቶ "mission of" · መንበርየ "from my seat" · መንፈስየ "my spirit" · መጠነዝ "measure of" · መጻሕፍትየ "books" · ምውታንሰ "the dead" · ሞትከ "your death" · ሠራዊትከ "hosts, armies" · ሣረራ "he made firm, he established" · ሥናየ "goodness of" · ረሰይኩኪ "to put" · ረስያ "he laid on him" · ረዓይት "observers, witnesses" · ርትእት "righteousness; the right / orthodox (way, faith)" · ርኢክዎ "see!" · ሰብእሰ "as for man, as for men" · ሲሳይ "food, provision" · ሲሳዮሙ "he fed them" · ሳኦልሰ "ሳውል፡ Saul, Saulus." · ቀደምትከ "the first / former ones" · ቀዳሚት "first (f.)" · ቈፅለ "shoot, branch of" · በልብከ "in heart" · በመዝሙር "by the witness of" · በረከታ "blessing of" · በሰይፍ "by the sword" · በስሞሙ "in his name" · በብርሃነ "in does" · በብዝኀ "in much" · በተአምር "in know (2ms/3fs imperfect)" · በትሑታን "in the humble" · በኀቤሁ "in to, toward" · በኀቤሆሙ "in to, toward" · በኀቤከ "in to, toward" · በኀይል "with strength, in might" · በኃጢአ "in the sin of" · በንጽሕ "with pure, in purity" · በአማን "in truth" · በእስራኤል "in (nonnumquam ፳ኤል፡ scriptum) Israël." · በእንተአሆሙ "because of them, for their sake" · በእንቲ "because of, for the sake of" · በእንቲዓሁ "because of him, for his sake" · በኦሪት "in the Law" · በኵናት "by the spear" · በየዋሃት "in gentleness, with meekness" · በይእቲ "in her" · በፅንዓ "with firmness" · በፍትሕ "in judgment" · ቢጽከ "your companion, your fellow" · ባላዕነ "we ate, we have eaten" · ቤትየ "house" · ተለዎ "existence, being" · ተሰምዩ "they were called" · ተሰብሩ "they were broken" · ተአመኖ "III,2 confidere , fiduciam ponere : ኢይትኤመንዎሙ፡ (v. pro ኢይትአመንዎሙ፡) ለእለ፡ አስሐትዎሙ፡ Jes. 10,20." · ተወልዱ "they were born" · ተዓብዮ "I will magnify him" · ታውጽኦ "she brings forth" · ትሴሰዩ "they are nourished, they feed" · ትባእ "you shall enter" · ትባዑ "you shall enter" · ትትነሣ "you (f.) will be taken up / raised" · ትትነሣዕ "you (f.) will be taken up / raised" · ትክልት "you can, you are able" · ኅቤሁ "to him" · ኅድጉ "forsake!, leave!" · ነቢዩ "a prophet" · ነነዌ "Nun" · ነገርከ "your word, your speech" · ነፍሣቲሆሙ "their souls" · ነፍሳቲነ "souls of" · ንዋይክሙ "your (pl.) goods" · ንጉሥሰ "as for the king" · አላውያን "transgressors, rebels" · አልብየ "he grew, became great" · አልኅምተ "cattle" · አማላከ "God of" · አማላክት "gods" · አምውስተ "from within" · አሠምርዎ "he pleased him, made him glad" · አሠርዎሙ "he gathered them together" · አሠነዩ "and they became more beautiful" · አስሐተኮሙ "you led them astray" · አቍፅል "shoot, branch" · አበሳየ "my sin" · አበዊክሙ "fathers of" · አበውየ "my fathers" · አብሐኒ "he praised me, glorified me" · አትሕቶ "bowing down, humbling" · አንሥኦ "he lifted up, he raised" · አንስርት "women" · አዋልድ "daughters (of Cain)" · አዓሥዮሙ "will repay them" · አዝማነ "faithful, true of" · አጋእዝትየ "my lords" · አፍቀርከ "to love" · አፍቅሩ "they loved" · ኢትበል "it does not sprout" · ኢትባዕ "ኢ you shall enter" · ኢያስ "Josua (ejusdem nominis reges Aeth., cognom. አድያም፡ ሰገድ፡, saeculi XVII; Josua II filius Bacaffae)." · ኢያጠብዑ "they do not apply (their hearts)" · ኢያፈቅርከ "he will not love you" · ኢይሠጠሙ "they are not appointed" · ኢይቀሥፍ "ኢ he chastises" · ኢይኩን "ኢ he will be" · ኢይድኃኑ "ኢ they be saved (delivered)" · እምሥጋሆሙ "from their flesh" · እምነፋስ "from wind" · እምውስቴቶሙ "from among them" · እምዘርኦሙ "from their offspring" · እምዘቀዳሚ "from that first, from the former" · እምዘውእቱ "from that one, from him" · እምግባሪሆሙ "their deeds" · እምግባሪከ "your (m.) deeds" · እምጽንፍ "from its end" · እሰምዕ "wax" · እስራኤልሰ "(nonnumquam ፳ኤል፡ scriptum) Israël." · እቤራተ "captive women" · እከልዕ "he took away" · እከዮን "their wickedness" · እኪትሰ "evil" · ኦምእዴየ "from my hand" · ከለዳውያንሰ "the Chaldeans" · ወሀገረነ "city of" · ወለሊሆሙሰ "themselves" · ወለመኑ "and to whom" · ወለምድርኒ "and to the land also" · ወለአዕዋፍ "and to birds" · ወለዓለመ "and to world, age of" · ወለዓበይት "and to the great" · ወለዕጓለ "and to mankind" · ወለዘአልቦ "and to that which is of no use" · ወለዘይገብር "to him who does" · ወሉተሰ "and as for me" · ወመስተሣሕል "and merciful" · ወመጻሕፍት "and books" · ወምሕረት "and mercy, compassion" · ወሠናይ "and beautiful, fair" · ወሢሞ "and he set/appointed him" · ወሥጋሆሙኒ "and their flesh also" · ወራትዓን "and righteous/upright" · ወርእዮሙ "I show them" · ወሰቲይ "and drinking" · ወቀስት "and a bow" · ወበላዕያን "and eaters" · ወበሕሊናሁ "and in his thought, in his mind" · ወበሥጋሁ "and in his flesh" · ወበሥጋከ "and in your flesh" · ወበዕፁ "and with severity" · ወብዙኅ "and much, many" · ወብድብድ "and destruction, pestilence" · ወተኃፍሩ "and was put to shame" · ወተዓየነ "and they became hard" · ወተደመሩ "and they were mixed, mingled" · ወትሑር "and each one, single ones" · ወትትነሣእ "and you (f.) will be taken up / raised" · ወትእዛዝከ "command" · ወትኩን "and do not be" · ወትወርዱ "and you descend" · ወኀቤኪ "and to, toward" · ወኀደጎ "and he left" · ወነዋ "and behold!" · ወነፋሳተ "and the souls" · ወአልሕምተ "and cattle" · ወአልበ "and there is not" · ወአምዕዑኒ "and they provoked (to anger)" · ወአርአዮ "and he showed" · ወአስተዳለዉ "and they prepared" · ወአበዊሆሙ "and fathers of" · ወአኃጕል "and perdition / destruction" · ወአንሥኦ "and he lifted up" · ወአዋልደ "and daughters (of Cain)" · ወአፍቀርከ "to love" · ወአፍቀርኮሙ "and he loved you (pl.)" · ወአፍቅር "and he loved" · ወኢሖርከ "and fine silk" · ወኢሰምዑ "and they are not heard (listened to)" · ወኢሰገዱ "and fire" · ወኢኃደገት "and he did not leave" · ወኢንሰምዕ "and we do not hear" · ወኢዘንመ "it does not rain" · ወኢያስተቱ "and he did not neglect (disregard)" · ወኢያብዕሉ "and they do not enrich" · ወኢያተርፍ "and he does not leave over" · ወኢያእመርከ "and you did not know" · ወኢይነብር "and ኢ he dwells" · ወኢይከውን "and ኢ it will be" · ወእምህየ "and from there" · ወእምውስተ "and from within" · ወእምዝንቱ "and from this" · ወእምግብረ "and from work, deed of" · ወእገብረከ "and I work for you" · ወውሉድ "and a son, and one born" · ወዓበይት "and the great ones" · ወዕቡይ "and proud, arrogant" · ወዘበጥዎሙ "who struck them" · ወዘይመስሎ "and that he is like / it seems (to him)" · ወዘፈቀዱ "and that they wished, they desired" · ወየሐልዩ "and he makes alive" · ወየአወይዉ "and they cry out" · ወየዐቅብ "and he keeps" · ወያቆብ "Jacobus (Ptrr. Al. L)." · ወያነሥኦሙ "and he raises up" · ወያገብርዎሙ "and they make them do, compel them" · ወያገብሮሙ "and he prepares (for) them" · ወይስተዩ "and they drink (wine)" · ወይቀሥፍ "and he chastises" · ወይቅትል "and kill" · ወይትወነዩ "and they play / make sport" · ወይትፌሥሁ "and they rejoice" · ወይኤዝዝዋ "he commands" · ወይከውንዎሙ "it will be" · ወይኩኑ "and they (may) be / become" · ወይክዕዉ "and they are poured out" · ወይኰንንዋ "and place of judgment, the court" · ወይኰንኖሙ "and he will judge them" · ወይኳንኖሙ "and he will judge them" · ወይፀንዑ "shall not be strong" · ወይፌኑ "and he sends" · ወደቂቆሙሰ "and their children" · ወደኅፅ "and a stumbling-place, pit" · ወዲቦራሃ "Deborah" · ወፀግቡ "and they were satisfied, sated" · ወፅኑዕ "and hard, firm" · ወፈቀድከ "and he willed, he sought" · ወፈጠሩ "and they created" · ወፍርሃት "and fear" · ውሉድክሙ "your children / your offspring" · ዓረፍተ "wall" · ዕቢራተ "captive women" · ዘሐፂን "that iron" · ዘሕይወት "that life" · ዘመንፈስ "that spirit, breath" · ዘመድኃኒት "that savior" · ዘሠናይ "that beautiful, fair" · ዘበአእምሮ "that in knowledge" · ዘበዓውደ "that in around, environs of" · ዘበጽድቅ "that in righteousness" · ዘብሃን "of light" · ዘትብል "that you say" · ዘኃጢአት "that sin" · ዘአምጽእ "that he brought" · ዘአንበለ "except, without, unless" · ዘአድኃኖሙ "that he saved him" · ዘእምቤተ "that from house of" · ዘእስራኤል "that (nonnumquam ፳ኤል፡ scriptum) Israël." · ዘዓይን "that eye" · ዘዕፁብ "that hard, harsh" · ዘየአምሮ "who knows" · ዘያስተርአ "that appears" · ዘያገዝፍ "that makes (their hearts) coarse" · ዘይሥዕሮ "who removes" · ዘይረትዕ "that he appears, shows himself" · ዘይረክብ "that the mid-feast" · ዘይቀሥፍ "that he chastises" · ዘይነሥኦ "that a handful, that a bribe" · ዘይወርድ "that he descends / goes down" · ዘገብሮሙ "he made him" · ዘፈነወኒ "that he sent me" · ያምጽኦሙ "he brought them" · ያጸግብ "he satisfies, sates" · ይሄይስ "it is better / preferable" · ይመስሎሙ "he is like / it seems (to him)" · ይመጽአከ "he comes to you" · ይምሀሩ "they teach" · ይረግመከ "they curse you" · ይሰብሕዎ "they praise him" · ይሴባሕ "is glorified / is praised" · ይሴብሑ "they praise" · ይቁም "they stand" · ይበቍሉ "they say" · ይብሎሙ "he said to them" · ይቲሐታ "it is brought low (declines)" · ይትበላዕ "is consumed (devoured)" · ይትነሥኡኪ "they will rise (again)" · ይትንሥኡ "they will rise (again)" · ይትከሠታ "she is uncovered, it is revealed" · ይትጋብዑ "they gather together" · ይኰንኑ "place of judgment, the court" · ይወድቁ "and they fell" · ይዕቀቦሙ "he guards him" · ይዝግቡ "they gather, store up" · ዳዊትሰ "as for David" · ገሀነም "Gehenna, hell" · ገደፉ "they threw, cast" · ጌጋዮሙ "their sins" · ግፉዓ "the oppressed (pl.), the wronged" · ጥፍዕክሙ "to extinguish" · ጸፍጸፉ "pavement, stone floor" · ጻድቃኑ "righteous ones" · ጽላኢሁ "his enemy, his adversary" · ጽርፈተ "staggering of, giddiness of" · ፅኑዓን "firm / strong ones" · ፈቀድኩ "I willed, I desired" · ፍሬያት "fruits of" · ፍኖትየ "my way" · ለቃለ "to voice of, word of" · እምቅድስት "from holy (f.)" · እምኃዘን "from grief" · እምነፍሳቲሆሙ "from their souls" · እምንዑሳን "from small ones" · እምዘረከቦሙ "from that he found them" · እምዘፈጠሮሙ "from who created them" · ወወእንተ "and and which, who" · ወደመናት "and clouds" · ወፀሮሙ "and their enemy" · ለአሳብ "to a hireling" · በዘአበሰ "in that he sinned" · እምሥጋሃ "from her flesh" · ወለመቅሠፍት "and for a scourge" · ወለባዕል "and to the rich" · ወማርያን "and pagan priests" · ወበበአትከ "and in your entering" · ዘይሬኢ "who sees"

**MEDIUM (321 forms / 321 tok):** ሀብዎሙ "their being, their existence" · ለመዓትየ "in my wrath" · ለነገሥቶሙ "their kings" · ለአምላከ "God of" · ለአምላኩ "his God" · ለአግብርት "to grace, to favour" · ለእንስሳኒ "beast, cattle" · ለእንኪ "for which" · ለኵልነ "all of us" · ለወርቅ "to gold" · ለወይን "wine" · ለወይኖሙ "their vine, their vineyard" · ለየዋህ "gentle, meek" · ለያልየ "myself" · ለግፉዕ "to the oppressed, to the wronged" · ልቦሙኒ "his heart" · ሐሳውያን "wild swine, pigs" · ሐዳስ "a handful (of money), a fee" · ሕዝቅያስ "kingdom, realm" · ሖርኩ "part of ዘገበርከ, 'that you did' (split after ዘገ in this witness, final ኩ for ከ)" · መላእክትኒ "messengers, angels" · መንበር "wonderful, marvellous" · መንግሥታት "kingdoms" · መኳንንት "and rulers, and judges" · ምስካቡ "his refuge" · ምንትኑ "what?" · ምንትኒ "something, anything" · ሠራሪት "hosts, armies" · ሢጡ "He placed" · ረሰይክዎሙ "I have set him" · ራዕዮሙ "soot, blackness" · ርስአን "to complete, to finish" · ርኵሶሙ "their head" · ሰማያትኒ "heavens" · ሰማይኒ "heaven also" · ስቃየ "drinking of" · ስንቀ "mockery of" · ስእለቶሙ "to those of them" · ቃለክሙ "to you (pl.)" · ቅዱሳተ "holy ones" · ቍልዒሁ "my servant" · ቍስሎሙ "their likeness, their form" · በላዕሌሁ "over him" · በላዕሌሃ "over her" · በላዕሌሆሙ "over them" · በላዕሌከ "over you" · በመባሕተ "in lower part" · በመዓልት "by turns, alternately" · በመዓትከ "in my wrath" · በሞቶሙ "they entered" · በርእየ "to see" · በሰማይኒ "in heaven also" · በቅድሜክሙ "before them" · በበሊዓ "and eating" · በንፍሐተ "and at the blowing of" · በአልባቢሆሙ "their hearts" · በአይቲ "in one (f.)" · በአፉሆሙ "their mouth" · በእዴሁ "his hand" · በከቲለ "in killing" · በዑረተ "n. act. volatus Sap. 5,11; ስረተ፡ ደመናት፡ Macc. f. 22; sagittae Org. 1." · በዓቂበ "and keeper of" · በዘርእዩ "that they saw" · በዝኁ "feast" · ቢጽክሙ "your (pl.) house" · ብፁዓነ "they went out / were cast out" · ተቀንዮ "he submitted, he supplicated" · ተቃወምዎሙ "they resisted them, opposed them" · ተወከልዎ "I trusted" · ታመልክ "you rule, you possess" · ታስተርኢ "he appears, is seen" · ትርግሞሙ "he curses them" · ትትፌጻሕ "you will rejoice" · ትኩሳን "unclean" · ትግብዑ "you do" · ኀሡረ "together" · ኅጠታተ "grain (of)" · ነሢተ "taking him, carrying him" · ነድስክሙ "your (pl.) souls" · ኑፃዕ "exit, egress" · ናመልክ "we rule, we possess" · ንርአይ "to be peeled away, to fall off (scales)" · ንጽኡ "they came" · ኖሎቶሙ "their prayer" · አልብክሙ "and you (pl.) have no" · አሕዛብኒ "peoples, nations" · አማኅፀኖሙ "that their father entrusted to them" · አምብዓ "to be prompt, to offer oneself willingly" · አሳፍ "mouth" · አቡክሙ "their father" · አኀዜ "where" · አኃሥሥ "I will bring low" · አኃዊከ "his brothers" · አእምሮቱ "knowledge, understanding" · አውያተ "houses of" · አውፅሶ "to clothe, to provide clothing" · አዕሩገ "the donkeys of" · አዘዝዎሙ "they seized them" · አይሁድኒ "the Jews also" · አግብኦሙ "and he brought them back" · ኢሐውሩ "they walk, they go" · ኢርእየ "to see" · ኢቆማ "wall" · ኢተአምን "do not know" · ኢትትዓደዉ "they do not transgress" · ኢትዜከርኑ "you do not remember" · ኢአከ "your (m.), yours" · ኢያፈቅርዎ "who love him, they love him" · ኢይትመክሁ "he does not boast, he does not glory" · ኢይትነሣእ "we do not rise" · ኢይትፈለጥ "he is not changed" · ኢይክልዖሙ "it is not fitting for them" · ኢይዜከር "you do not remember" · እሁቦሙ "he gives them" · እመኑኒ "if indeed" · እመዓትየ "in my wrath" · እምአፍኣ "from the mouth of" · እምዓመት "from violence" · እምዘቀዲሙ "from before" · እሬኢ "I set / I place" · እሰኩ "until" · እስራኤልኒ "(nonnumquam ፳ኤል፡ scriptum) Israël." · እብለኪ "woe to you (f.)" · እገሪክሙ "their feet" · ከናፍሪሁ "her lips" · ከናፍሪከ "her lips" · ኩነኔሁ "his judgment" · ኪያከኒ "you yourself (also)" · ኪያክሙ "you (pl.) yourselves" · ካልዓኒክሙ "seducers, impostors" · ኮንኪ "it suffices you (f.), it is enough for you (f.)" · ኮንክሙ "split-word artifact — rejoins ወይከው as ወይከውንክሙ 'and it shall be to you (pl.)'" · ወሀከክ "to provoke, incite" · ወለማርያ "ሳምር፡ Samaria. || ሰማርያ samāryā n. pr. (place name) 68:23 (ed.) Chron. Am. 58" · ወለቃለ "and to those who" · ወለእገሪሆሙ "and their feet" · ወለኪኒ "he begot me" · ወሊተኒ "and as for me" · ወልቦሙኒ "and their heart, as for it" · ወሎሙሂ "and to them also" · ወመልአክ "messenger, angel" · ወማዕሌተ "and the far shore" · ወምሉዕ "full of" · ወምስኪናንኒ "and the poor also" · ወሠናያነ "good ones, the good" · ወሤመከ "and he set / appointed" · ወረሰየከ "he put, he placed" · ወሰተይኪ "and drinking" · ወቀርነ "horn of" · ወቅን "wine" · ወበመንፈሱ "by/in his spirit" · ወበአማልክቲሁ "in his gods" · ወበአዕባነ "and bars" · ወበአይቲ "and with one" · ወበእንተዝኪ "and therefore" · ወበእንተዝኬ "and therefore" · ወበክየ "and there" · ወበዓቂበ "and keeper of" · ወበፃማሂ "thirst" · ወብዕዛ "and the wealth of" · ወታሁ "and you humble" · ወታመልኩ "and they worship" · ወትበልዕ "and He feeds (them)" · ወትቤሎሙ "and he said to them" · ወትትፌሥሑ "and they rejoice" · ወኃጢአቶሙ "their sins" · ወነዳያነ "the poor ones" · ወነገሮሙ "their speech / their word" · ወአምዕዕዎ "he provoked to anger, he irritated" · ወአምጽእዎሙ "and he brought them out" · ወአሮን "and amen" · ወአባግዓኒ "sheep" · ወአብርሃምኒ "Abraham (Ptrr. Al. LXII, aliâs Ephrem)." · ወአዕላፈ "and the birds of" · ወአዕፃዳተ "in the courts (of paradise)" · ወአግኅሦሙ "he took them aside, he drew them away" · ወአፍራሰ "in/with horses" · ወኢሖረት "and she did not go" · ወኢሖሩ "and they went" · ወኢሬኢ "and he sees" · ወኢትክሉ "and they cannot" · ወኢትክል "and you can" · ወኢንሰግድ "and we do not prostrate ourselves" · ወኢዓቀብክሙ "you did not keep" · ወኢያሤኒ "and he does not act wickedly" · ወኢያስተፌሥሐ "and He rejoices (in)" · ወኢያድኅኑ "head, chief" · ወኢያፈጥን "sudden snatching away" · ወኢይሰምዑ "and they are not heard (listened to)" · ወኢይንሥኡ "decrease, diminution" · ወኢይፈርህ "and he feared" · ወኢይፈቅዱ "they do not wish" · ወኢገበርከ "and he did not do for you" · ወእሁቦሙ "and he gives them" · ወእምእዴሆሙ "from their hands" · ወእቡያን "and a people, a multitude" · ወከመዝኪ "and thus" · ወከረየ "and he dug" · ወኪያሃ "and she herself" · ወክሂል "and crowned" · ወኮንኪ "and you became" · ወወረውዎሙ "and their javelins, darts" · ወዓምፆ "and by/with injustice" · ወዓረዩ "and they refused" · ወዕልወት "overturning, catastrophe, reversal" · ወዖፈ "and he returned, went around" · ወዘይሰምዕ "and he hears" · ወየሐይጱ "and they snatch away, tear off" · ወያነክር "and he is astonished, amazed" · ወያገብዕ "voice, sound" · ወይመልዕ "and it is full" · ወይመርህዎ "and they train him, accustom him" · ወይረሲ "and he feeds / nourishes" · ወይሰብሖ "and he praises him, glorifies him" · ወይከሥት "and he uncovers, reveals" · ወይዜምር "to be fruitful" · ወይፈልጡ "and they depart, vanish" · ወይፈትን "and he searches / examines (heart and kidneys)" · ወደናግለ "riding she-camels" · ወግፍዕ "to gather" · ወጽልሁት "and darkness" · ዓሠነይከ "I did good / I treated well" · ዓዋዲ "still, yet" · ዓድግ "forsake!, leave!" · ዓፀዋ "vineyard of" · ዕሥረተ "n. act. volatus Sap. 5,11; ስረተ፡ ደመናት፡ Macc. f. 22; sagittae Org. 1." · ዕሥርተ "humiliation" · ዕዕዎ "he conquered, he prevailed" · ዘላዕሌሁ "over him" · ዘላዕሌከ "over you" · ዘሰአልከ "hard, harsh" · ዘባኖሙ "their dancing" · ዘቤትኒ "house" · ዘተከልከ "that he planted you, established you" · ዘነበብከ "that you sat" · ዘንሬኢ "which you see" · ዘንገብር "which I do" · ዘአስሐትከ "II,1 errare vel oberrare facere (a recta via abducere): አስሐቶሙ፡ ውስተ፡ በድው፡ Ps. 106,40; አስሐቶሙ" · ዘአዘዝክሙኒ "that power, strength" · ዘኢይትረከብ "it / he will not be found" · ዘኪያሁ "that he himself" · ዘወሀቦ "and he gave (to) him" · ዘወፅአ "that he came out" · ዘዓውዶሙ "(those) around them" · ዘያስሕቶሙ "leads them astray" · ዘያከብሮሙ "he honors them" · ዘይተሉ "that are fitting" · ዘይነሥእዎ "that a bribe, a handful (of money)" · ዘይፈድየከ "he repays you" · የኃዝነኒ "it will not grieve me" · የኃድግ "he dwells" · የአምርኪ "he knows" · የአኃዝዎሙ "they seized them" · የዓሉ "he is great" · የዓብዮሙ "will repay them" · የዓክቡ "they keep, they guard" · ያመጽኦሙ "voice, sound" · ያስተርእዩ "they do not appear" · ይመይጡ "they returned" · ይሠይሞ "a document, a deed" · ይረውጻ "they run" · ይሬስዮ "he makes fierce, makes wild" · ይሰምዕዎሙ "they call them" · ይሰይሞ "he appoints them" · ይበቍልኬ "does it sprout" · ይብስት "she wore" · ይቴሐቱ "they err / are led astray" · ይትረአይ "it is seen, it appears" · ይትዓቀቡ "they guard one another" · ይነፍሑ "they spread out, expand" · ይእኅዞ "he seizes, he takes" · ይዌልጡ "they know, they distinguish" · ይጠፍዕ "he claps (his hands)" · ይጸብሕ "he praises" · ይጼልዩ "upon, over" · ዲቤሁ "to him" · ዲቤከ "to you (m.)" · ጸለሉ "prayer" · ጸብሐት "praise, laudation" · ፀሐይኒ "the sun" · ፈጠርኩከ "I created you" · ትትዓበይ "he refused, he was unwilling" · እትመዓዖሙ "they are angry (with them)" · ካልዓመ "another" · ዓበይክሙ "ክ their he refused, he was unwilling" · ዕገብር "I do, I will do" · ይትፌሥሁ "they rejoice" · ይዕቅቡ "they keep, they guard" · ለከይሱ "to the serpent" · ለፍኖትነ "for our journey" · በ1ገጽ "in the face" · በፅልዕ "in hatred" · አኀዝኩኪ "I seize you (f.)" · እም2ዘመደ "from the assembly of" · ወለደኃሪኒ "and to the latter also" · ወመሰንቅ "and the lyre" · ወማርያነ "and pagan priests also (fork: and Mary)" · ወትሴሰይ "and you (f.) are nourished" · ወአንበረከ "and he set you" · ወኢቆሙ "and they did not stand" · ወወራውረ "and Parian marble" · ዕሤትነ "our reward" · ዘሰትየተ "which (she) drank" · ዘአበሰነ "who wronged us" · ልብሱ "his garment" · በሞት "in death" · አምሳሊሁ "his likeness" · አፍራስ "horses" · ጠላ "beer" · ሀብል "rope, cord" · ህቡረ "joined together of" · በእለተ "in time" · አለውከ "it resounded, echoed" · ወሢሠዮሙ "and he fed them" · ዘርዖሙ "their seed (offspring)" · ጸሮሙ "their enemy" · ሐመር "he had mercy" · ርቅ "loves (second half of ያፈቅር)" · በወ "and with" · ወተከሉ "they trusted" · ወየሃውት "gentleness, leniency, forbearance"

Excluded, untouched (asserted disjoint at plan build): the dossier's 52 named exclusions (the Leslau-queue holds, አመክሮ/ድሞፀ, the standing holds, the fork holds ንሕነሰኪ/ይበክዩነ, the singleton blocked stems, the still-forked ውእቶሙኒ/ቀዳሜሁ, the split artifacts), the 1 blocked form ዘችንገለ (host entry n1410 a bare cross-reference stub), the 1,858 ungraded remainder, and the ይሰግዱ chain. Each settled row's evidence carries a dated note (dossier derivation + Kit's 2026-12-20 10:09 PT ruling; superseded state) appended as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`).

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch87-20261220181514` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions (each target still gloss-NULL and byte-identical to the dossier census) — **no drift, no skips**. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 661 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the plan projection exactly, no deviation:** **6,763 glossed forms / 18,834 tokens** (72.9% of forms; 84.5% of tokens). Book 93: **10,234 / 12,113 tokens = 84.5%**. Gloss CSV regenerated (9,276 rows; 6,763 / 18,834, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch87_plan.py`, `apply_batch87.py`, `verify_batch87.py`, `regen_gloss_csv.py`; plan: `batch87_apply_plan.json`; logs: `dryrun_batch87_apply.log`, `dryrun_batch87_verify.log`, `live_batch87_apply.log`, `live_batch87_verify.log`; dossier: `BATCH87_DOSSIER_2026-12-20.md`. Not shipped to GitHub.

### Batch 88 — the ≥2-token residue + worked forks — 2026-12-20

One consolidated pass of **387 forms / 1,076 tokens**, ruled by Kit 2026-12-20 (dossier sets as recommended 10:24 PT; the forks folded in at his instruction 10:25 PT; the two genuine forks ruled by him directly 10:34 PT; the whole batch approved). Sets: the batch-88 dossier (HIGH 161 forms / 428 tok + MEDIUM 158 forms / 453 tok, from `BATCH88_DOSSIER_2026-12-20.md` / `b88/final.json`), the forks pass settle-ready sets (HIGH 20 / 58 + MEDIUM 46 / 130, from `BATCH88_FORKS_WORKED_2026-12-20.md`), and the two genuine forks (ወትገብር sense-split; በዝኃ branch A in Kit's words). Routes per dossier lever (clean (a) compositions `cascade_chain` on the stem; forked (a) compositions and (g) context-resolved `kit_ruling`; (b)/(d) one-edit assignments `kit_ruling_variant` on the twin; (e) attestations `dillmann_body`; the forks pass `kit_ruling` with `entry_n` per the fork record's derivation entry — እምነግህ n5182, ሥርናየ n1790). **Latin rendering:** 137 dossier candidates reproduced a settled source gloss's Latin dump text; all rendered into English at apply from the entry's head senses, recomposed with the form's own affixes — no Latin stored. **Render-level corrections (17 forms, each disclosed in its row's evidence):** the pipeline candidate reproduced a citation-host entry's text (a false friend) and the form's occurrences decide the true lexeme — በለዓም (see below), አግብኦ "he brought in", ወለብሰ "and he put on, and he clothed himself", ወኢያደሉ "and he does not show partiality", ወያስተፌሥሖሙ "and he gladdens them", ወይነሥኦ "and he takes it", ወይወፍር "and he goes forth", ይሰምዕ "he hears", መሰሎ "he supposed, it seemed to him", አስተጋብኦ "he gathered, he assembled", አስተጋብዑ "they gathered, they assembled", ወለአሮን "and to Aaron", ዕልዋን "the transgressors, the rebels", ዘሰአልዎ "that they asked him", ይመስለከኑ "does it seem to you?", ይትወደዩ "they are repaid, they receive recompense", ይክልኑ "they can, they are able". **በለዓም** settles as the proper name "Balaam" (route `name`, entry_n 11366, `proper_name` set): the dossier's parse-derived composition on ዓመ 'year' is a parse artifact — both occurrences are the prophet speaking in the Balaam pericope (2M 10), and the name-residue scan identified the form as Dillmann n11366 n. pr.; settled by transliteration under Kit's name ruling. **Sense-splits (the ኀበ mechanism; the layer is form-keyed, so the row carries the dominant sense and a census file carries the per-occurrence assignments for the display layer):** ፈቃዱ — row "he wished" (3 of 4), 3M 4:13 reads "his will" (`feqadu_sense_split_census.json`); ወትገብር — row "and you (m.) do" (3 of 4), 1M 12:18 reads "and you (f.) do" (`wetgebir_sense_split_census.json`). **በዝኃ** — "in much abundance", Kit's own wording verbatim (no comma), superseding the forks pass's recommended hold.

Excluded, untouched (asserted disjoint at plan build): the batch-88 remainder (278 forms), all named holds/exclusions of both dossiers, the fork holds (ንሕነሰኪ, ይበክዩነ), and the ይሰግዱ chain. Each settled row's evidence carries a dated note (derivation + Kit's ruling + superseded state) appended as a pure append; `gloss_brief` computed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`).

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch88-20261220185644` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (VERIFY OK; copy deleted). Single transaction with per-row assertions — **no drift, no skips**. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 387 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the plan projection exactly, no deviation:** **7,150 glossed forms / 19,910 tokens** (77.1% of forms; 89.3% of tokens). Book 93: **10,811 / 12,113 tokens = 89.3%**. Gloss CSV regenerated (9,276 rows; 7,150 / 19,910, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch88_plan.py`, `apply_batch88.py`, `verify_batch88.py`, `regen_gloss_csv.py`; plan: `batch88_apply_plan.json`; census files: `wetgebir_sense_split_census.json`, `feqadu_sense_split_census.json`; logs: `dryrun_batch88_apply.log`, `dryrun_batch88_verify.log`, `live_batch88_apply.log`, `live_batch88_verify.log`; dossiers: `BATCH88_DOSSIER_2026-12-20.md`, `BATCH88_FORKS_WORKED_2026-12-20.md`. Not shipped to GitHub.

### Names + corrections pass — 2026-12-20

One consolidated pass of **64 rows**, from `NEXT_PASS_PREP_2026-12-20.md`, ruled by Kit 2026-12-20 (the prepared pass approved as proposed; the two prep pull-outs ruled in by him directly 11:39 PT — see RULINGS). Three sets:

**Names settle (15 forms / 22 tok; HIGH 12, MEDIUM 3):** the name-residue scan's 13 remaining Bucket-A forms plus the 2 scan misses found in prep (ወኖኅሰ, ወአዳምሰ), all settled by transliteration under Kit's name ruling (2026-12-19), route `name`, `proper_name` set. **No parenthetical meanings anywhere:** every distinct name's Dillmann entry was read in full in prep — the entries state identifications only (e.g. "Jacobus", "n. pr. regis Israelitarum David"), no literal meaning, so Kit's first-occurrence parenthetical rule (2026-12-20) adds none; the ★ first-occurrence marks live in the prep file against the day a lexicon supplies a meaning. HIGH: ወለያዕቆብ "and to Jacob" · ባላቅ "Balak" · ብንያም "Benjamin" · ወለኤልያስ "and to Elias" · ወለከለዳውያን "and to the Chaldeans" · ወለዳዊት "and to David" · ወበለዓም "and Balaam" · ወኖኅ "and Noah" · ወአሮንሃ "and Aaron" · ወአዳምኒ "and Adam also" · ወኖኅሰ "and as for Noah" · ወአዳምሰ "and as for Adam". MEDIUM: ሬማት "Remath" (context-only, ruled in WITH A NOTE — the note is in the row's evidence: no Dillmann entry attests the form; the place-name slot is consistent at 2M 1:6, 2M 3:1, 2M 3:3) · ተርሴስ "Tarshish" (Kit's pick on the Tarshish/Tarsus fork, entry_n 4256) · ወዮፍታሔሃ "and Yoftāhe Nǝguśe" (suffix-bearing composition on the settled name).

**Corrections (42 forms / 43 tok; HIGH 39, MEDIUM 3)** — supersessions under the batch-86 precedent (route `kit_ruling`, target NULL, corrected `entry_n`, superseded gloss preserved verbatim in the row's evidence; ሕዝቅያስ and ወአሮን also `proper_name`-set as names): the 39 wrong batch-87 bystander-dump renders re-derived in prep §2.1 (the batch-87 worker's "~14" was never enumerated in any record and is unrecoverable; re-derivation from the 213 renders found 49 bystander-derived renders, of which 10 are correct senses anyway and stand untouched, and 39 wrong) plus the 3 settled citation-host artifacts of prep §2.3 (ወአሮን "and amen" → "and Aaron"; ያስተፌሥሖሙ, standing Latin dump of n283 ልብስ → "he gladdens them", entry 283→9876; መሰሎሙ, standing Latin dump of n127 ሀገር → "it seemed to them, they supposed", entry 127→1259). Full current→corrected list with grades in RULINGS ("Names + corrections pass" section). Not folded in (prep §2.2/§1.16, Kit's call, not assumed): the 24 twin-dump rows whose settled glosses still carry the same wrong entries' dumps, and the Jacob/David dump-gloss dresses.

**Flag/entry fixes (7 rows, glosses unchanged):** `proper_name` set on the batch-88 name settles ለበለዓም, እምአዳም, ወለአሮን, ወመርደክዮስኒ, ወአዳም, ወኢያቡሴዎን, ወፈንቶስ; `entry_n` corrected on ወለአሮን (5477 → 10733), ለበለዓም (NULL → 11366), ወኢያቡሴዎን (NULL → 11922). The flag remains under-applied layer-wide (prep §1.16) — this pass flags its own rows only, no layer-wide cleanup claimed.

Each changed row's evidence carries a dated note (derivation + Kit's ruling + superseded state) appended as a pure append; `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on every changed row.

Pre-apply backup: `backups/bible_v2.db.bak-pre-namescorr-20261220194210` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (APPLIED 64, VERIFY OK; copy deleted). Single transaction with per-row assertions (NULL settles: gloss still NULL and live state == plan; corrections: current gloss == the prep-recorded text exactly — the two Latin-dump artifacts asserted by their recorded host state, route `dillmann_body` / entry_n / `gloss_lang` 'la'; fixes: gloss unchanged) — **no drift, no skips**. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 64 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — match the prep projection exactly, no deviation:** **7,165 glossed forms / 19,932 tokens** (77.2% of forms; 89.4% of tokens). Book 93: **10,820 / 12,113 tokens = 89.3%**. Gloss CSV regenerated (9,276 rows; 7,165 / 19,932, matching the live DB).

Scripts: `~/workspace/meqabyan-gloss-work/build_namescorr_plan.py`, `apply_namescorr.py`, `verify_namescorr.py`, `regen_gloss_csv.py`; plan: `namescorr_apply_plan.json`; logs: `dryrun_namescorr_apply.log`, `dryrun_namescorr_verify.log`, `live_namescorr_apply.log`, `live_namescorr_verify.log`; prep: `NEXT_PASS_PREP_2026-12-20.md`. Not shipped to GitHub.

### Correction pass 2 — 2026-12-20

One consolidated pass of **81 rows** (78 gloss supersessions + 3 flag-only fixes), sets verbatim from `CORRECTION_QUEUE_2026-12-20.md` — the remainder of that dossier's confirmed queue after the names + corrections pass (pass 1) took its 42. Plus one Kit ruling: በረዓይ → "seer" (ruled 2026-12-20 11:46 PT in his words: "We already have another word which meant giant so let's use seer" — the dossier's §8 NEEDS-KIT item; the n2324 giants branch preserved as superseded in the row's evidence). All corrections are supersessions under the batch-86 precedent (route `kit_ruling`, target NULL, corrected `entry_n`, superseded gloss preserved verbatim in the row's evidence; name rows route `name` with `proper_name` set). Full form lists with grades in RULINGS ("Correction pass 2" section).

**Twin contamination (26 forms / 31 tok; HIGH 22, MEDIUM 4)** — dossier §4: the settled relatives the batch-87 renders derived from, still standing as the same wrong entries' dump text (ወአግብርት, ለሕዝቅያስ, ወለሕዝቅያስ, ርስአታ, ወመዓልት, ትርአይ, አውፅኡ, አውፅኡነ, ካልዓኒሆሙ, ወተዓየኑ, ትሑር, ኢያድኅኑ, ኢያፈጥን, ጽርፈት, ሰገዱ, ታስተፌሥሕ, ወሰአልከ, ይኰንን, ፍስሐ, ፍስሐሆሙ, ነዳያነ, ይሰግድ HIGH; ለዘአልቦ, ወበዕፁብ, ወኢትሑር, ኢይሰግድ MEDIUM). ይሰግድ and ኢይሰግድ are corrected on their own entry n3070 as distinct forms; the adjacency to the standing ይሰግዱ-chain exclusion (which names the 3pl chain) is flagged in both rows' evidence, per the dossier.

**Wrong-entry finds on English-gloss routes (5 forms / 5 tok; HIGH 2, MEDIUM 3)** — dossier §5: ኢትስግድኑ "they do not prostrate themselves" (the standing gloss defined the n3069 almond-tree homograph), ዘፍቀድከ "that you (m.) willed" HIGH; እምሰኪን "than a poor man", ዘተካየድኪ "that I entered into covenant with you (f.)", ያቲሕቶሙ "he leads them astray" MEDIUM. Entry numbers not stated in the dossier were fixed mechanically: unique exact-headword CSV matches (ነዳይ 5156 for ነዳያነ, ፈቀደ 9950, አስሐተ 2492); ዘተካየድኪ disambiguated between the two ተካየደ entries by CSV gloss text (n6353 "obtestari, stipulari" is the covenant entry; n6344 is "calcare"); እምሰኪን takes 9961, the entry carried by the settled family witness ወምስኪናንኒ the dossier cites; ለዘአልቦ takes 5378 per the dossier (አልቦ n5395 is a cross-reference to it), matching pass 1's ወለዘአልቦ.

**Name rows (41 forms / 101 tok; HIGH 40, MEDIUM 1)** — dossier §6: settled name rows whose gloss was still the Dillmann Latin identification dump, superseded by the clean transliteration with `proper_name` set (ዳዊት "David" 10 tok, ወያዕቆብ "and Jacob" 10 tok, ቃየን "Cain", ይስሐቅ "Isaac", ፋርስ "Persia", the Judah/Samaria/Israel/India/Ethiopia dress families, etc.). No entry read for these names states a literal meaning, so no parentheticals, per Kit's first-occurrence rule. ወለማርያ "and to Samaria" is MEDIUM — the ማርያም "Mary" fork is recorded in its evidence, not hidden.

**Citation-host artifacts found by the dossier (2 forms / 2 tok, HIGH)** — dossier §3 remainder: በጸሎቱ "in his prayer" (entry 12405→9180), ሀገሮ "his city" (entry 9393→127).

**Blast-radius graded dependents (3 forms / 6 tok, HIGH)** — dossier §7: በራዕዮሙ "in their appearance", ይኴንን "he judges", ሀገሮሙ "their city". The dossier's 4 checked-clean dependents (መሰሎ, ወለአሮን, ወያስተፌሥሖሙ, ዘሰአልዎ) were not touched.

**Flag-only fixes (3 rows, glosses unchanged):** `proper_name` set on ወዳዊት, ዊት, ዳዊትሰ. The dossier's other 7 listed flag fixes (ለበለዓም, እምአዳም, ወለአሮን, ወመርደክዮስኒ, ወአዳም, ወኢያቡሴዎን, ወፈንቶስ) were already applied in pass 1 — verified by live state at plan build and reported as already-done skips, not re-applied.

Each changed row's evidence carries a dated note (class + derivation + superseded state, with the superseded gloss preserved verbatim) appended as a pure append; `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on every changed row.

Pre-apply backup: `backups/bible_v2.db.bak-pre-corr2-20261220195430` (md5-identical to the pre-apply live DB). The apply was dry-run verified on a DB copy first (APPLIED 81, VERIFY OK; copy deleted). Single transaction with per-row assertions (every target row byte-identical to the plan census — gloss, gloss_lang, route, target, entry_n, evidence sha256, brief, proper_name) — **no drift**; the only skips are the 7 already-done flag fixes above, excluded at plan build. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 81 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — unchanged, as projected (all 81 rows were already glossed):** **7,165 glossed forms / 19,932 tokens** (77.2% of forms; 89.4% of tokens). Book 93: **10,820 / 12,113 tokens = 89.3%**. Gloss CSV regenerated (9,276 rows; 7,165 / 19,932, matching the live DB; independent CSV↔DB comparison zero mismatches).

Scripts: `~/workspace/meqabyan-gloss-work/build_corr2_plan.py`, `apply_corr2.py`, `verify_corr2.py`, `regen_gloss_csv.py`; plan: `corr2_apply_plan.json`; logs: `dryrun_corr2_apply.log`, `dryrun_corr2_verify.log`, `live_corr2_apply.log`, `live_corr2_verify.log`; dossier: `CORRECTION_QUEUE_2026-12-20.md`. Not shipped to GitHub.

### Batch 89 — research round 3 settles + the ፆር ruling — 2026-12-20

One consolidated pass of **1,503 rows** (1,502 NULL settles + 1 supersession), approved by Kit 2026-12-20 13:08 PT ("batch approved", on the proposal: HIGHs under the standing blanket, MEDIUMs as one group as recommended). Sets verbatim from `RESEARCH_R3A_2026-12-20.md` (machine-readable verdicts in `r3a/verdicts_all.json`) and `RESEARCH_R3C_2026-12-20.md`, plus Kit's ፆር ruling. Form-level record: `batch89_apply_plan.json` in the work folder.

**R3A settles (941 forms / 1,064 tok; HIGH 510 / 618 tok, MEDIUM 431 / 446 tok):** R1 ambiguous one-edit 437 (HIGH 408 / 511 tok, MEDIUM 29 / 31 tok; route `kit_ruling_variant`, target = winning neighbour) · R3 unidentified stem strings 404 (HIGH 59, MEDIUM 345 / 351 tok) · R5c headword parses 73 (HIGH 23 / 28 tok, MEDIUM 50 / 57 tok; route `dillmann_headword` where the derivation cites the entry) · R2 chain-blocked 27 (HIGH 20, MEDIUM 7; route `cascade_chain` on the now-settled stem).

**R3C settles (561 forms / 649 tok; HIGH 29 / 33 tok, MEDIUM 532 / 616 tok):** §1 split artifacts 13 / 19 tok — all 13 settle under Kit's compound rule (2026-12-19), tails carrying the compound gloss with the split disclosed in evidence; ይት settles by the sense-split convention for its 2M 20:11 occurrence ("they will be repaid", MEDIUM) while its 1M 36:23 occurrence remains HELD (whole ይትዔሦሙ unidentified; witness Leslau CDG s.v. ዔሠ); per-occurrence censuses for ትት, ወአ, ኢይት, ወይት, ይት in `batch89_sensesplit_census.json` · §2 no-signal pools 311 / 384 tok (all MEDIUM, context-only) · §3a R4 attestation 43 (HIGH 7 / 11 tok, MEDIUM 36 / 41 tok) · §3b R5 fresh composition 111 (HIGH 22, MEDIUM 89) · §3c R5b competing parses 83 (all MEDIUM).

**ፆር (1M 34:14) — Kit-ruled supersession:** the split tail of ናቡከደነፆር carries the proper name **"Nebuchadnezzar"** (route `name`, `proper_name` set, split disclosed in evidence; Kit's confirming word recorded). The row carried a dump-era gloss (the Dillmann ጾር "to bear, carry" entry dump) — superseded under the batch-86 precedent: current gloss asserted by sha256 before the write; the dump text stands verbatim in the pre-apply backup and its sha256 in the plan.

**Plan-build findings, disclosed (4 forms NOT applied, all still gloss-NULL):** (1) ብርህት and ወአሜሃሰ are counted in R3C §2c's headline 262 (the dump-minus-held set is exactly 262) but are given **no candidate gloss anywhere in the dossier text** — the §2c list as written carries 260 entries, and 260 were applied; no gloss was authored at plan build to fill the gap. (2) ወለአናኵዕ and ወትብልኑ carry R3A verdict outcome MEDIUM but their candidate fields hold blocker notes and their derivation fields the missing witnesses (Leslau CDG s.v. አናኵዕ; printed Dillmann / Leslau s.v. ትብልኑ) — mislabeled blocked items in the verdict file; not applied. **Latin renders (10 forms):** R1 candidates that reproduced the winner's Latin dump text were rendered into English at apply from the entry head senses, recomposed with the form's own affixes (ርኩሰ "stinking, foul, putrid", አምተ "when", አነኒ "scribes", ካህ "priest", አግዚአብሔር "the LORD, God", ወሀገር "and a city", ወለሙሴ "and to Moses" — also set `name`/`proper_name` as a dressed name —, ወበላዕለ "and upon, and over", ወንሕነኒ "and we", ወአኃዘ "and he seized, and he took hold"); each row's evidence discloses the render. No Latin was stored as a gloss. Routes overall: `kit_ruling` 814, `kit_ruling_variant` 436, `cascade_chain` 129, `dillmann_headword` 68, `dillmann_body` 42, `name` 14. Briefs via the v1→v2→v3 chain (v2 from `gloss_brief_v2_orig.py`) on every changed row.

Pre-apply backup: `backups/bible_v2.db.bak-pre-batch89-20261220211455` (md5-identical to the pre-apply live DB). Dry-run on a DB copy first (APPLIED 1,503, VERIFY OK; copy deleted). Single transaction with per-row assertions (every target byte-identical to the plan census against live state; settles gloss-NULL, ፆር's dump gloss sha-asserted) — **no drift, no skips**. Independent read-back (whole-table diff vs backup, all 11 columns): exactly the 1,503 planned rows changed, evidence pure appends, row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — exactly the plan projection:** **8,667 glossed forms / 21,645 tokens** (93.4% of forms; 97.1% of tokens). Book 93: **11,752 / 12,113 tokens = 97.0%**. Gloss CSV regenerated (9,276 rows; 8,667 / 21,645, matching the live DB; independent CSV↔DB comparison zero mismatches).

Scripts: `~/workspace/meqabyan-gloss-work/build_batch89_plan.py`, `apply_batch89.py`, `verify_batch89.py`, `regen_gloss_csv.py`; plan: `batch89_apply_plan.json`; census: `batch89_sensesplit_census.json`; logs: `dryrun_batch89_apply.log`, `dryrun_batch89_verify.log`, `live_batch89_apply.log`, `live_batch89_verify.log`; dossiers: `RESEARCH_R3A_2026-12-20.md`, `RESEARCH_R3C_2026-12-20.md`. Not shipped to GitHub.

### Correction pass 3 — research round 3 pass B confirmed defects + brief flags — 2026-12-20

One consolidated pass of **315 rows** (307 supersessions + 8 pointer-only fixes), all supersessions of already-glossed rows — coverage totals unchanged. Sets verbatim from `RESEARCH_R3B_2026-12-20.md` (verdicts in `r3b_verdicts.py`) plus the brief flags raised by research passes A and C. Form-level record: `corr3_apply_plan.json` in the work folder. Recovery note: the first pass-3 agent died in a daemon restart after building the plan and the first backup; the recovery run established the live state before touching anything (no corr3 record sections existed; a 10-row sample of confirmed defects all still carried the dossier's recorded current text — the single-transaction apply had not committed), then completed the pass from the surviving plan, which re-asserted byte-identical against live state with **zero drift** on all 315 rows.

**R3B confirmed defects (302 forms / 378 tok; HIGH 232 / 287 tok, MEDIUM 70 / 91 tok):** the wrong-entry / citation-host defect class from the correction-queue D3 detector, examined per row in research round 3 pass B — each row superseded to the dossier's proposed gloss, the superseded gloss preserved verbatim in evidence. Includes 5 name rows (HIGH) corrected to transliterations with `proper_name` set (አማሌቅ → "Amalek" among them; no entry states a literal meaning for any, so no parentheticals, per Kit's first-occurrence rule). The dossier's 17 UNDECIDED rows (incl. አመክሮ) and 163 REFUTED rows were not touched.

**Pointer-only fixes (8 forms / 35 tok, glosses unchanged):** the §9-hygiene subset — English gloss already correct, `entry_n` pointer wrong: ነገሥት 12666 → 5189 · ነገሥተ 12666 → 5189 · ወብዕለ 12493 → 4073 · ወፅአት 3618 → 6870 · ዘአምጽኦሙ 7770 → 1654 · ዘኢይትነሥኡ 180 → 4804 · ዘይዘብጣ 5075 → 7600 · ፍናዋት 4020 → 10028.

**Brief flags from passes A and C (5 forms / 11 tok, all HIGH):** ሞትክሙ "your (pl.) house" → **"your (pl.) death"** (brief and gloss) · ስእለቶሙ "to those of them" → **"their supplication"** (brief and gloss) · በበትር — gloss itself was the Latin 'patriarch' entry fragment → **"with the staff/rod"** (gloss and brief both corrected) · ፀርክሙ "your blessing" → **"your (pl.) enemy"** · ቢጽክሙ "your (pl.) house" → **"your (pl.) neighbour"** (the R3C ቢጽ flag; cf. ለቢጽክሙ "to your (pl.) neighbour", 3M 5:12).

Each changed row's evidence carries the plan's dated correction note (class + derivation + superseded state, superseded gloss verbatim) as a pure append; `gloss_brief` recomputed via the v1→v2→v3 chain (v2 stage from `gloss_brief_v2_orig.py`) on every changed row; route `kit_ruling` on supersessions.

Pre-apply backups: `backups/bible_v2.db.bak-pre-corr3-20261220222546` (first agent) and `backups/bible_v2.db.bak-pre-corr3-20261220222944` (recovery run, md5-identical to the pre-apply live DB; used as the read-back baseline). Dry-run on a DB copy first (APPLIED 315, all in-transaction gates green; copy deleted). Single transaction with per-row assertions (gloss, gloss_lang, route, target, entry_n, evidence sha256, brief, proper_name byte-identical to the plan census) — **no drift, no skips**. Independent read-back (separate process, whole-table diff vs the backup over all 11 columns): exactly the 315 planned rows changed, matching the plan exactly; evidence changes pure appends; row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — unchanged, as projected (all 315 rows were already glossed):** **8,667 glossed forms / 21,645 tokens** (93.4% of forms; 97.1% of tokens). Book 93: **11,752 / 12,113 tokens = 97.0%**. Gloss CSV regenerated (9,276 rows; 8,667 / 21,645, matching the live DB; independent CSV↔DB comparison zero mismatches).

Scripts: `~/workspace/meqabyan-gloss-work/build_corr3_plan.py`, `apply_corr3.py`, `verify_corr3.py`, `regen_gloss_csv.py`; plan: `corr3_apply_plan.json`; dossier: `RESEARCH_R3B_2026-12-20.md`. Not shipped to GitHub.

### Round-4 closeout — TEI supplement settles + Or. 506 collation — 2026-12-20

One consolidated final pass of **7 rows** (3 settles, all HIGH + 4 evidence-only appends), approved by Kit 2026-12-20 18:39 PT ("it's down to the last push and merge"; HIGHs under the standing blanket). Sources: `TEI_SUPPLEMENT_RETEST_2026-12-20.md` (the TraCES/Beta maṣāḥǝft TEI 2.5 supplement diffed against our Dillmann CSV) and `COLLATION_2026-12-20.md` (BL Or. 506 collated against the base text at 3M 7:2 and 2M 4:18). Form-level record: `final89_apply_plan.json` in the work folder.

**Settles (3 forms / 3 tok, all HIGH, all gloss-NULL at plan build):**
- **ሠገላቲሆሙ (2M 3:20) → "their divination gear"** (route `dillmann_body`, target ሰገላት, entry 3055). ሰገላት is the attested plural of ሰገል 'divination, magic' (Dillmann n3055; the TEI supplement carries the identical text) + ሆሙ. The earlier parse as a variant of ሠረገላቲሆሙ 'their chariots' (n2620) is excluded twice over: the form has no ረ, and the verse is a removal-list of cult objects (veils, idols, altars). Disclosure: the attestation stood in CSV n3055 all along — earlier passes graded the ሰገል parse "unwitnessed" in error; the supplement confirms rather than supplies the witness.
- **ወአናብርተ (1M 27:12) → "and the whales"** (route `dillmann_body`, target ዐናብርት, entry 7191). ወ- + the attested plural ዐናብርት of ዐንበር ('bellua marina, cetus, balaena'; the plural cited at Gen 1:21), with both spelling steps witnessed: the entry itself records manuscripts writing አና- for ዐና- in this word (አናምርት pro ዐናብርት), and the -ተ plural spelling is paralleled in the same verse (ዓሣተ 'fish'). The occurrence closes a creature catalogue and admits no rival.
- **ወጽዒጠ (2M 4:18) → "and the compounded unguent (mixture) of incense"** (route `dillmann_body`, target ጽዒጥ, entry 9527). Dillmann n9527 s.v. ጸዐጠ files the derivative noun ጽዒጥ 'mixtura vel conditura unguenti, unguentum conditum' inside the verb's entry — not as its own headword, which is why earlier headword searches missed it — and cites this book's exact collocation ጽዒጥ ወዕጣን ('Macc. f. 15'). Second attestation: BL Or. 506 f.57r reads ወጽዒጠ letter for letter. In the base reading the construct governs ዕጣን (Or. 506's variant ወዕጣነ coordinates: "and incense" — recorded in the row's evidence).

**Evidence-only appends (4 rows, glosses unchanged):**
- **አመክሮ (3M 7:2) — collation outcome; HOLD STANDS.** BL Or. 506 f.83v reads አመ ርድኢ ዐባይተ ("when my Helper, the Great One") at this place — a wholly different, coherent reading in an independent witness; the form does not occur there at all. The second-witness-same-form condition for the አመከረ parse FAILS, and the base reading is now textually suspect (consistent with corruption in the d'Abbadie-derived tradition; the path is consistency, not proof). Still undecided. Named routes remain: Leslau CDG s.v. አመከረ, and IES EAP286/1/1/426, the oldest witness, which arbitrates which reading is older (its IIIF manifest returned 403 from here and was not bypassed). The row's standing dump-era body gloss (route `dillmann_body`, n13135) was left exactly as it stood — this pass appended evidence only.
- **ዱኒ and ፀባዒት — occurrence flags.** Their 3M 7:2 occurrences (ዱኒ's sole token; one of ፀባዒት's 4) sit on the base reading Or. 506 replaces at that place. Glosses unchanged; layer-level standing unaffected.
- **ዋሲ (2M 4:18) — form check.** Or. 506 f.57r reads ዋሲ letter for letter: the form is genuinely transmitted in two independent witnesses, not a ghost of the base's exemplar. The sense "border (of Ethiopia)" still rests solely on Ludolf via Dillmann n11018 (n11178 ጋሲ is a bare cross-reference); the collation confirms the form, not the sense, and the row's confidence is not raised.

Settle rows carry route `dillmann_body` with the attesting entry number; briefs via the v1→v2→v3 chain (v2 from `gloss_brief_v2_orig.py`); every changed row's evidence note is a dated pure append.

Pre-apply backup: `backups/bible_v2.db.bak-pre-final89-20261221024820` (md5-identical to the pre-apply live DB). Dry-run on a DB copy first (APPLIED 7, VERIFY OK; copy deleted — the first dry-run verify was interrupted by a runtime restart after the apply had committed to the copy; the verify was re-run read-only to VERIFY OK before the live apply). Single transaction with per-row assertions (every target byte-identical to the plan census; settles gloss-NULL) — **no drift, no skips**. Independent read-back (whole-table diff vs backup, all 11 columns): exactly the 7 planned rows changed, evidence pure appends, evidence-only rows changed in the evidence column only, row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals — exactly the plan projection:** **8,670 glossed forms / 21,648 tokens** (93.5% of forms; 97.1% of tokens). Book 93: **11,753 / 12,113 tokens = 97.0%**. Gloss CSV regenerated (9,276 rows; 8,670 / 21,648, matching the live DB; independent CSV↔DB comparison zero mismatches).

Scripts: `~/workspace/meqabyan-gloss-work/build_final89_plan.py`, `apply_final89.py`, `verify_final89.py`, `regen_gloss_csv.py`; plan: `final89_apply_plan.json`; logs: `dryrun_final89_apply.log`, `dryrun_final89_verify.log`, `live_final89_apply.log`, `live_final89_verify.log`; dossiers: `TEI_SUPPLEMENT_RETEST_2026-12-20.md`, `COLLATION_2026-12-20.md`. Not shipped to GitHub (the ship follows separately).

### አመክሮ cleared to unresolved — Kit-ruled — 2026-12-20

Single-row clearing, ruled by Kit 2026-12-20 19:20 PT ("Clear አመክሮ to unresolved"). The round-4 closeout had appended the Or. 506 collation outcome to this row as evidence only, leaving its dump-era gloss in place; Kit ruled the gloss comes off, and it has.

**Before (live at plan build, asserted byte-exactly):** አመክሮ (3M 7:2, 1 tok, bucket A) — gloss = the 440-char TraCES body passage of Dillmann entry n13135 (BNFet110, fol. 25ra. 62–63; gloss_lang 'la'; route `dillmann_body`; target NULL; entry_n '13135'; gloss_brief identical to the gloss; proper_name 0). The text was never a gloss of this form — the form merely occurs inside that entry's citation.

**After:** gloss NULL, gloss_lang NULL, entry_n NULL, gloss_brief NULL, target NULL, proper_name 0; route retained as `dillmann_body` — the pattern of the layer's one prior Kit-ordered clearing (ትየ, 2026-12-19), which kept its route with the removed entry number vacated and recorded in evidence. Tokens/bucket unchanged. The removed gloss, route, target and entry_n are preserved verbatim in the row's evidence append, together with the ruling and the basis (the collation outcome already on the row, referenced, not duplicated). The form's status is unchanged in substance — HELD/undecided, the አመከረ parse unproven, the base reading textually suspect after Or. 506 — but the row now shows that honestly: it is a genuinely unresolved row. Named routes unchanged: Leslau CDG s.v. አመከረ; IES EAP286/1/1/426 as arbiter.

Pre-apply backup: `backups/bible_v2.db.bak-pre-amekro-20261221032127` (md5-identical to the pre-apply live DB). Dry-run on a DB copy first (APPLIED 1, VERIFY OK; copy deleted). Single-row transaction with byte-exact assertions against the plan census — no drift. Independent read-back (whole-table diff vs backup, all 11 columns): exactly this one row changed, evidence a pure append, removed gloss verified present verbatim in the new evidence, row counts identical across all 56 tables. Gates: `foreign_key_check` 176,042 (baseline, zero delta), `quick_check` ok.

**Totals:** **8,669 glossed forms / 21,647 tokens** (93.5% of forms; 97.1% of tokens) — down exactly the row's 1 token from 8,670 / 21,648. Book 93 unchanged: **11,753 / 12,113 tokens = 97.0%** (the form is a 3M word). Unresolved forms now 607. Gloss CSV regenerated (9,276 rows; 8,669 / 21,647, matching the live DB; independent CSV↔DB comparison zero mismatches).

Scripts: `~/workspace/meqabyan-gloss-work/build_amekro_plan.py`, `apply_amekro.py`, `verify_amekro.py`, `regen_gloss_csv.py`; plan: `amekro_apply_plan.json`; logs: `dryrun_amekro_apply.log`, `dryrun_amekro_verify.log`, `live_amekro_apply.log`, `live_amekro_verify.log`. Not shipped to GitHub (the ship follows separately).

### Browser night — EAP286 arbitration, lexicon pass, two settles — 2026-12-21

Two walled witnesses yielded to the browser in one night (Beta maṣāḥǝft and the BL Endangered Archives viewer refuse fetches but open in the browser; no access denial was bypassed programmatically). Kit's rulings: ወረርሁ settled in his words (2026-12-21 02:18 PT); the held-stem lexicon pass ordered 02:30 PT; ወለአናኵዕ authorized 02:37 PT ("settle it if it's clean" — context verified clean). Two applies, sequenced (never two writers on the gloss table), each backup-first with dry-run, per-row assertions, gates `foreign_key_check` 176,042 (baseline, zero delta) and `quick_check` ok, and independent read-back. Disclosure: the first ወረርሁ apply was cut off by a runtime restart mid-run; the live rows were checked before any retry and the settle had not committed — nothing half-applied. It re-ran clean, chained ahead of the ወለአናኵዕ apply and the CSV regeneration.

**Settles (2 forms):**

- **ወረርሁ (1M 2:16) → "and he invaded him"** (route `kit_ruling`; gloss_lang `la` → `en`). Basis: Beta maṣāḥǝft online lexicon (Dillmann/TraCES), headword ወረረ — a TraCES addition, col. 1424, lemma Lbb3fb7fecaf6487fbcd3406b8a5665a5: "warara v. I, 1 invade, pillage, in the example trans. as devastate," with cited example; and the printed text hosted there (LIT1819Maccab) attests the exact form at 1M 2:16. Segmentation ወረረ+ሁ per the existing analysis. The removed dump-era Latin gloss (route `kit_ruling_segmentation`) is preserved verbatim in the row's evidence. The form already carried that dump gloss, so the glossed count did not move on this row.
- **ወለአናኵዕ (1M 25:13) → "and for the locusts"** (route `dillmann_body`; HIGH: lexicon attestation for the plural + unambiguous context). Dillmann s.v. ነክዕ (col. 669; Beta maṣāḥǝft online lexicon, lemma L8d95b66b064a4dde9b03b2ed1771b520) lists አናኵዕ as the plural of ነክዕ — "hucusque nonnisi in Pl. አናኵዕ repertum" — senses: (1) ἐρυσίβη (rust/blight); (2) a locust species, bruchus/attelabus (κάμπη), cited Am. 4,9; Joel 2,25; 2 Par. 6,28; Macc. f. 10. The stem had been recorded as absent from Dillmann (research round 4C); it is attested under the singular headword. The occurrence sits in a creature list of what God feeds — ወለአናኵዕ መትሕተ ምድር between ለቃሕም and ወለአራዊት ወለእንስሳ — which decides sense 2, not the blight. Segmentation ወ+ለ+አናኵዕ.

**Evidence-only appends (3 rows, glosses unchanged) — EAP286 arbitration complete:** IES EAP286/1/1/426 f.185r (right col., top third; 3M begins f.175r), the oldest witness (late 15th–early 16th c.), read letter by letter via the site's own browser viewer, reads አመ ርድኢ ዐባይተ at 3M 7:2 — agreeing with BL Or. 506 f.83v against the printed base; from አንሰ onward the verse matches the base word for word. Two independent manuscripts now read otherwise at 3M 7:2; the base reading there is doubly suspect. አመክሮ: the arbitration the row awaited is complete, the አመከረ parse remains undecided, Leslau CDG s.v. አመከረ remains a named route (gloss stays NULL per Kit's 2026-12-20 clearing). ዱኒ: its sole occurrence sits on the doubly suspect base reading. ፀባዒት: occurrence flag confirmed; gloss and other occurrences unaffected. See the addendum in COLLATION_2026-12-20.md §7.

**Held-stem lexicon pass (8 stems, Beta maṣāḥǝft online Dillmann/TraCES, full-text "Normal, with homophones"; spelling variants tried where the exact form missed):** no headword under its exact spelling for any of the eight. አናኵዕ accounted for under ነክዕ (settled above). ዓጣሌ — a lead, not a settle: no headword; the form appears in Dillmann citations as አጣሌ, and its twin አጣሊ is the plural of ጠሊ "goat, kid" (col. 1216); the -ē ending keeps it short of clean. ዋሲ — attested only in the compound headword ዋሲ ጋሲ, "terminus Aethiopiae" (col. 1421), cited by Dillmann from Ludolf alone; the Ludolf-only grade stands, now with the compound entry behind it. Verified absent even online: ጠናፈ, ጸናፈ, ሜጠወ, ጽልሐ, and እብል (cited inside greetings formulas, never a headword). Their blocker narrows to Leslau and the manuscripts alone — proven rather than presumed. No TraCES-addition headword was found for any of the eight.

**Totals:** **8,670 glossed forms / 21,648 tokens** (93.5% of forms; 97.1% of tokens); unresolved **606 forms / 646 tokens**. Book 93: **11,754 / 12,113 tokens = 97.0%** (ወለአናኵዕ's 1M 25:13 token is the +1; ወረርሁ's count did not move). Gloss CSV regenerated (9,276 rows; 8,670 / 21,648, matching the live DB). Undefined-words list regenerated at 606 (`UNDEFINED_WORDS_2026-12-21.txt`/`.md` in the gloss work dir; the 607-form 2026-12-20 list already sent to Memhir Melaku differs by exactly the settled ወለአናኵዕ).

Scripts: `~/workspace/meqabyan-gloss-work/apply_wararhu_eap286.py`, `apply_anakwe.py`, `regen_gloss_csv.py`. Backups: `backups/bible_v2.db.bak-pre-wararhu-eap286-20261221024740`, `backups/bible_v2.db.bak-pre-anakwe-20261221025331`. Not shipped to GitHub (the ship follows separately, on Kit's word).

### Leslau Concise run + segmentation/variant-chain HIGHs — 2026-12-21

Kit authorized the full unattested pool against the borrowed archive.org copy of Leslau's *Concise Dictionary of Ge'ez* (1989 Harrassowitz printing, item `concisedictionar0000lesl`, 1-hour renewable loan; Kit signed in himself) on 2026-12-21 04:22 PT, and the segmentation + variant-chain pass earlier that morning. The run: **179 lookups** in 12 batches, **26 stems attested** (ገብረ, ከልሐ, ጠየቀ, አማናዊ inside አመነ, አተተ, ኮነ, በቀለ, አኀዘ, ወረደ, መንገለ, ወጽአ, መሐለ, ረድአ, ቀረበ, ነበበ, አኰተ, ፈቀረ, ፈረየ, መርሐ, ተቃረነ inside ቀረነ, ገረመ, ደምሰሰ, ጸሐፈ, ጸደቀ, ርእየ, አመከረ inside መከረ II) plus form-level ቋዓት and phrase-level ሰብአ. Methodological finding, recorded for every future lookup: **the BookReader OCR layer garbles some headwords**, so search-inside misses real entries — ጸሐፈ 'write' (p. 225), ጸደቀ 'be righteous' (p. 233) and ርእየ 'see' (p. 61) were all found only by reading the printed page at the alphabetical position, and ነበበ/ፈረየ matched only through derivative strings. Every NOT FOUND in the run therefore means "not in the OCR layer," not proof of absence from the *Concise*. Dossiers: `LESLAU_POOL_2026-12-21.md`, `LESLAU_RUN_2026-12-21.md`, `SEGCHAIN_PASS_2026-12-21.md`, `GRADED_SETTLES_2026-12-21.md` in the gloss work dir.

**Applied and verified** (one transaction, backup `backups/bible_v2.db.bak-pre-graded-settles-20261221132359`, gates `foreign_key_check` 176,042 baseline / `quick_check` ok, independent read-back; HIGHs under Kit's standing blanket approval, constructs/chains under the blanket-approved classes): **53 forms / 55 tokens settled** — 22 Leslau/Dillmann-graded, 26 segchain HIGHs (21 segmentation + 5 variant chains), 5 cascades/constructs (including the ግብሩ keystone chain and ወይትነሣእ → ወይተነሣእ). The segchain pass's headline finding stands in its dossier: of 67 recorded variant chains only 9 targets were glossed rows — 55 targets are canon-only forms with no row in the layer, so that class belongs to the lexicon sweep, not the chain pass. The remaining segchain MEDIUMs were deliberately not applied: each carries a recorded sense/person fork or an unattested cell, and the four class-B MEDIUM chains substitute or drop a root consonant (not a recognised spelling class).

**Settles (53):** ግብሩ → "his work" · ወትኬልሎ → "and they cry out" · ወትጢይቆ → "and you (m.) examine" · ወኢይትዓተቱ → "and they do not withdraw" · ወኢይኪን → "and he is not" · ወያወርደከ → "and he will bring you down" · ዘይረድኦሙ → "who helps them" · ወቀሪቦሙ → "and those near them" · ወሰብኦሙ → "and his people" · ቋዓት → "ravens" · ወያመክሮሙ → "and he tests them" · ወያነብብዋ → "and it will be read aloud" · ኢያእኰቶ → "he did not give thanks to him" · ወዘያጸድቆ → "and who justifies him" · ይመርሁነ → "they lead us" · ይትቃረኑክሙ → "who contend against you" · ደምሰሶሙ → "he destroyed them" · ወጸሐፍቲሆሙ → "and their scribes" · ጹሙኦ → "fasting" · ወይትለዓክዎ → "and they minister to him" · ዘእኳንን → "who judges" · ይኳንነከ → "he will judge you" · ታፈቅሮሙ → "you (m.) love them" · አድኀኑ → "save (pl.)!" · አፉከ → "your mouth" · አፉየ → "my mouth" · ወሎሙሰ → "and as for them" · ወመሐላ → "and swearing (an oath)" · ወኃሣረ → "and affliction of" · ወኃጣእኩ → "and I sinned" · ወአውግረ → "and the hills of" · ወኢየሐስሙ → "and they do not act wickedly" · ወኢየኃፍር → "and he is not ashamed" · ወኢያከብሩ → "and they do not honor" · ወኢያድሕንዎሙ → "and they do not save them" · ወእኅተ → "and the sister of" · ወይኴንነከ → "and he will judge you" · ወጸብሐ → "and it dawned" · ዘቦኡ → "who entered" · ዘአድያሚሆሙ → "their districts" · ይትነሣእ → "shall rise" · ደይኖሙ → "their judgment" · ጽላዒሁ → "his enemy" · በኢያምሮ → "unwittingly, in not knowing" · በእያእምሮ → "unwittingly, in not knowing" · አርጤክሰስ → "Artaxerxes" · አድዋሌሆሙ → "their districts" · ወይትናኣገሮሙ → "and he speaks to them" · ወይትነሣእ → "and shall rise" · ወይተነሣእ → "and he shall rise" · ግብሩን → "his handiwork" · ወአዕዱጊሁ → "and his donkeys" · ወጸላዕቶሙ → "and their enemies".

**Evidence-only (1 row):** አመክሮ now carries the Leslau attestation (Concise p. 40 s.v. መከረ II: አመከረ 'test, try, tempt, examine, prove, explore' — the stem is real with a firm sense). Gloss remains NULL: only the form's presence at 3M 7:2 remains suspect (EAP286 and Or. 506 both read otherwise), and the gloss decision is Kit's.

**Forks presented to Kit as a list (9 forms / 10 tokens, unruled at this writing):** ወአትናውያን, ወእትቤከለኪ, ወየኀዝኑ, ዘችንገለ, ያወጽኦን, ይጠሐሉ, ወኢያፈቅርክሙ, ወኢያፍርሆሙ, ወገረሞሙ — readings in `GRADED_SETTLES_2026-12-21.md` §FORKS.

**Totals (read back from the live DB):** **8,723 glossed forms / 21,703 tokens** (94.0% of forms; 97.4% of tokens); unresolved **553 forms / 591 tokens**. Book 93: **11,793 / 12,113 tokens = 97.4%**. Gloss CSV regenerated and matched (9,276 rows; 8,723 / 21,703). Undefined-words list regenerated at 553 (`UNDEFINED_WORDS_2026-12-21.txt`/`.md` in the gloss work dir). Scripts: `apply_graded_settles.py`, `regen_gloss_csv.py`. Not shipped to GitHub (the ship follows separately, on Kit's word; it now carries the browser-night and Leslau-run records together).


### Fork rulings, cascades, Kogan settle, residue rulings — 2026-12-21

Four consolidated applies after the Leslau/segchain pass, each backup-first, dry-run on a copy, one transaction, gates `foreign_key_check` 176,042 baseline (zero delta) / `quick_check` ok, independent read-back, gloss CSV regenerated and matched. Dossiers: `GRADED_SETTLES_2026-12-21.md`, `RESIDUE_PASS_2026-12-21.md`, `KOGAN_CROSSCHECK_2026-12-21.md` in the gloss work dir.

**Graded forks ruled by Kit (2026-12-21 07:03 PT; 7 settles, route `kit_ruling`; script `apply_fork_rulings.py`, backup `bible_v2.db.bak-pre-fork-rulings-20261221070420`):** ወአትናውያን "and the faithful ones" · ወእትቤከለኪ "and I will take vengeance on you" · ወየኀዝኑ "and they grieve" · ያወጽኦን "to bring them out" · ወኢያፈቅርክሙ "and I do not love you" · ወኢያፍርሆሙ "and death did not make them bear fruit" · ወገረሞሙ "and they were terrified at the much labour" (Kit chose reading (a) over Muse's (b) lean; the rejected transitive parse is recorded in the row's evidence). Held unresolved by Kit, still NULL on read-back: ዘችንገለ and ይጠሐሉ.

**Residue-pass cascades (9 forms / 10 tokens, route `cascade_chain`; script `apply_cascades.py`, backup `bible_v2.db.bak-pre-cascades-20261221075450`):** ለርሁባን "for the hungry" · ወሔራን "and good men, the good" · ወበሥርዓትየ "and in my ordinance" · ወበበሥርዓቶሙ "and in their own ordinance" · ወበአፍቅሮ "and in (his) loving" · ወይትነሣዕ "and shall rise" · ወፀብሐ "and it dawned" · ዘኢየኃልቅ "which will not fail" · ይኤምፁ "they falsify".

**Kogan cross-check + settle:** Kit supplied Leonid Kogan, "Additions and Corrections to Wolf Leslau's Comparative Dictionary of Ge'ez (1987–2017)," JAOS 139.4 (2019). Cross-check of ~180 headwords against the pool: 11 stems matched — ATTESTS 2, CORRECTS SENSE 0, UNDERMINES 0, MENTION ONLY 9, sense-risk to settled forms NONE. ወተዓገልዎሙ (2M 6:8) settled "and they oppressed them" (new route `kogan_2019`; Kogan p. 59 fn. 5 quoting LLA 1014 taʕaggala; script `apply_kogan_agala.py`, verified from the live DB after a runtime restart interrupted the completion report). ሐልደዋ went to Kit as a ruling item (below), not blanket-applied. The five absent stems (ጠናፈ, ጸናፈ, መጠወ, ጽልሐ, እብል) get nothing from Kogan. Trap recorded: pool ጹሙአ skeleton-matches Kogan's ṣamʔa 'to be thirsty', but the form ጹሙኦ is Esther's fast, already settled "fasting" from ጾመ — false friend, not imported.

**Residue §2 rulings (73 settles, all route `kit_ruling`, plus one repair; script `apply_residue_rulings.py`, backup `bible_v2.db.bak-pre-residue-rulings-20261221084844`; dry-run 73/73 clean):** classes A (32 unattested cells of attested stems), B (11 proclitic copies), C (5 named by Kit), D (6, including ኅዳጣን "a remnant" in Kit's own wording), E (5 person forks, including ወነሳሕክሙ possessive reading (b) "and your (pl.) repentance"), F (5 Latin/dump bases), G (3, including እምካልዓኒከ under the suffix-stacking class rule), H (5 consonant-substitution chains admitted by Kit's ruling; ሲሰይክዎሙ flagged tentative in evidence), and the Kogan item ወሐልደዋ "and your lifespan". Repair in the same pass: target በትዕቢት's defective double gloss corrected to "in pride". Full form list and glosses are in the apply script, the rows' evidence, and the regenerated CSV. Correction to the residue dossier: its §2 class-C header overcounts by 1 (11 bullets, not 12), so the partition was 545 named forms plus the deep-residue remainder.

**Not ruled — still open:** the 11 pull-outs (ወበኀበ, ወእም, ወጽድቅ, እምክሙ, ወኢያጸምዕ, ወኢይማህርኩ, ወዓደዉ, ዘይክለነ, ወየሐንፃ, ወኃሠር, ተአምየ) and እምንቱ, plus the two held forks above and አመክሮ's gloss decision. ወኃሠር's recorded target gloss is context-contradicted at 1M 8:29 (a vegetation list); a plant name is likelier.

**Totals (read back from the live DB):** **8,813 glossed forms / 21,801 tokens** (97.8% of tokens); unresolved **463 forms / 493 tokens** of 9,276 forms / 22,294 tokens. Remaining-stems list generated from the live DB (`REMAINING_STEMS_2026-12-21.txt`: 168 forms under 164 pool stems + 295 by route/blocker) and shipped as `bible-project/tables/meqabyan/README.md` with the regenerated CSV in commit `964fe63`, verified on GitHub main by `git ls-remote` from Lampy.

**Outreach launched (2026-12-21, Kit-approved drafts):** email Variant B sent to Professor Kogan at lkogan@hse.ru (address verified from his 2025 Vostok (Oriens) article, ORCID 0000-0002-1195-6636; not the MIT economist of the same name). Facebook post submitted to three Ge'ez groups Kit joined the same day — ኑ በግእዝ እናውራ (Amharic), LEARN GI'IZ ግእዝ ይማሩ (English + Amharic), ማኅበረ-ግዕዝ ወቅኔ (Amharic) — all three pending admin approval at this writing, none yet public. Answers, if any, enter the layer only through the normal grading discipline with the respondent cited as witness; a gloss enters on a verifiable cited source or independent qualified convergence fitting every occurrence, with Kit ruling.
