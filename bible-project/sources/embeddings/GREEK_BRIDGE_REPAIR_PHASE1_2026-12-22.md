# Greek Bridge Repair — Phase 1 RUN RECORD (2026-12-22)

Kit approved Phase 1 on 2026-12-22 ~10:23 PT ("Start Greek repair Phase 1
once Hebrew lands"). Spec: `GREEK_BRIDGE_REPAIR_SCOPE_2026-12-22.md`.
Workdir: `greek_repair_phase1/` (generator, correction files, README,
apply SQL, census + gate scripts). **Status: COMPLETE — all five
verification gates pass.**

## Timeline
- Phase A (local regeneration from SQLite) completed before the Lampy
  route recovered; Phase B waited on the route (wedge ~10:20 PT,
  recovered ~11:25 PT via the webmaster lane's WSL restart).
- Apply (Lampy PG): ~11:3x PT. Re-embed: launched 11:37 PT, DONE in
  2,265.5 s (37.8 min) at 11.00 units/s, **0 failed/logged units**.
- Gates verified ~12:19–12:26 PT.

## What was applied (PG `bible` DB, lang='gr' only)
- **24,204 stage UPDATEs** (gloss + unit_text) — the a1+a2 auto-apply set.
  Every update was asserted against the live stage row first: the apply
  aborted unless each row's live gloss AND surface equalled the file's
  recorded old values (0 mismatches; UPDATE count == file rows).
- **705 stage INSERTs** — newly resolvable units (of the 944 the bridge
  never resolved; 239 remain unresolved).
- **24,204 stale embedding rows DELETEd**, then the resumable
  `embed_units.py gr --batch 128` re-embedded exactly the corrected+new
  set: log line "to embed: 24909 units", DONE 24,909, 0 failures.

## Before / after counts
| store | before | after |
|---|---|---|
| stage gr | 136,610 | **137,315** |
| embeddings gr | 136,610 | **137,315** |
| unembedded gr stage rows | 0 | **0** |
| embeddings gz | 21,805 | 21,805 (untouched) |
| embeddings he | 170,615 | 170,615 (untouched) |
| meta_verse_embeddings | 32,710 | 32,710 (untouched) |

## Verification gates (the scope's five)
1. **Counts reconciled** ✓ — stage gr = embeddings gr = 137,315;
   0 unembedded gr stage rows.
2. **1 Thess 3:2 from the REPAIRED stage** ✓ — all 25 positions match
   the scope's corrected table (positions 11–16, 18–21, 23–24 fixed;
   εὐαγγελίῳ now "the good news, the gospel", ὑμᾶς "you" restored).
   Honest residue in the same verse: pos 8 συνεργὸν unmappable (stays
   "a waiter, servant, administrator"), pos 22 ⸀ὑπὲρ still carries
   "you" — Phase 2 territory, exactly as the scope predicted.
3. **Fresh 30-unit random sample of repaired units** ✓ — 30/30 sane:
   every sampled old gloss visibly belonged to a neighbouring word and
   every new gloss fits its own surface (e.g. Acts 7:32 Ἰακώβ "Isaac" →
   "Jacob"; Mark 11:17 σπήλαιον "a robber" → "a cave, den";
   Rom 15:31 εὐπρόσδεκτος "Jerusalem" → "well-received, acceptable").
4. **NN spot-check** ✓ — the repaired εὐαγγελίῳ unit (1 Thess 3:2,
   formerly embedded as "εὐαγγελίῳ — I") now neighbours exclusively
   εὐαγγελίῳ "the good news, the gospel" units across the NT
   (similarity 0.979–1.000). The 'you'-type artefacts are gone from
   the mappable population.
5. **Other languages untouched** ✓ — gz/he/meta counts identical
   before and after.

## Deviation from the scope census (documented, not hidden)
The regenerated **current** derivation matched the scope census exactly
(136,610/136,610, per-book exact), and the corrected side matched on
new units (705) and the edge-5 exactly, but the classifier boundary
differs slightly: this run applied **24,204** updates vs the scope's
24,191 (+13); held a3 = 562 vs 573 (−11); changed 24,766 vs 24,764 (+2);
stays 11,123 vs 11,126 (−3). The scope's ladder sub-counts do not sum
to their own population, so its exact classifier is not recoverable
from the dossier prose; six rule-variant families were tested without
reproducing the split. Mitigation: every applied a1 unit has clean
surface evidence (the Strong's set among surface-matching aligned
candidates is exactly the chosen Strong's), every a2 is
lemma-confirmed, and all 562 different-word units this run identifies
— including the scope's named a3 example types — were held out.
Full calibration record: `greek_repair_phase1/census_check.txt` and
`greek_repair_phase1/README.md`.

## Held / untouched (by design)
- **a3 review batch: 562 units** in `greek_repair_phase1/held_a3.csv`
  — NOT applied; awaits Kit's ruling (same apply path if approved:
  +562 updates, ~1 min of embedding).
- **Edge-5**: John 3:23 Σαλείμ (G4530), Acts 14:17 καίτοι (G5104),
  Rev 2:8 ἐν (G4668), Rev 9:16 ἱππικοῦ (G2461), Rev 13:18 ἑξακόσιοι
  (G5516) — corrected Strong's has no Dodson fallback entry; current
  glosses kept, nothing invented. Listed in `edge5.csv`.
- **Phase 2 residue**: 5,399 no-alignment + 182 ambiguous units in
  drifted verses + 239 still-unresolved tokens — untouched.

## Snapshots / rollback
- PG tables on Lampy (bible DB): `stage_gr_bak_20261222` and
  `emb_gr_bak_20261222` — full pre-repair gr rows (136,610 each).
  Rollback = restore gr rows from these two tables and re-run nothing
  (embeddings are in the snapshot).
- Files on Lampy: `/root/meta/greek_repair/` (updates_a1a2.csv,
  inserts_new.csv, phase_b_apply.sql); embed log
  `/root/meta/embed_gr_repair.log`.
- Local: `greek_repair_phase1/` (generator + all correction files).

## Addendum — held a3 batch: apply, then STOP-AND-SPLIT (2026-12-22)

Kit approved the held a3 batch on 2026-12-22 ~12:50 PT ("Apply the held
562-unit batch too"). At 12:51 PT, while that apply was running, Kit
refined the ruling: the different-word cases are "a sub category of a
variant, a variant from another tradition" — same-lemma form variants
apply; different-lemma (other-tradition) variants must NOT carry the
partner gloss. Sequencing, stated plainly: the full 562-unit apply
committed under the original approval (stage updates ~12:50 PT, re-embed
562/562 DONE 49.6 s, 0 failures) moments before the refinement arrived.
The different-lemma subset was then restored from the a3 snapshots to
its exact pre-apply state (stage gloss/unit_text AND the original
embedding vectors — no re-embedding involved), so the end state honours
the refined ruling exactly.

### Classification method (lemma identity, per Kit's test)
For each of the 562: the gnts token's own lemma vs the lemma behind the
corrected (partner) Strong's. SAME-lemma evidence, in order:
(1) own lemma's Strong's (gnts_lemma_strongs) == corrected Strong's;
(2) identical form modulo movable nu; (3) own lemma surface-attested
under the corrected Strong's — the lemma string occurs on non-a3 tokens
whose corrected derivation chose that Strong's with an exact surface
match (a family built ONLY from surface-confirmed tokens; an earlier
family built from all determinate choices was discarded after it
mis-admitted drift pairs like καὶ→δέ); (4) near-identical fallback
(edit distance ≤1, shared stem prefix ≥3). Audit of the fallback's 31
sole-reason units caught two false applies — προσελθόντες→προέρχομαι
G4281 (Acts 20:5; own word is προσέρχομαι G4334) and οὕτως→οὗτος G3778
(John 7:46; own word is the adverb οὕτως G3779) — both moved to held and
restored. The three χρυσίῳ units stay applied: the corrected Strong's
G5557 (χρυσίον) is the own word's own dictionary number.

### Resulting split
- **Form variants APPLIED: 294** — partner gloss stands. Verified from
  source: 294/294 stage rows carry the partner gloss; random 15-unit
  sample 15/15 sane (αὐτόν/αὐτήν/αὐτούς "he, she, it, they…", οὖσι
  "I am, exist", ποιήσωμεν "I do, make", Μωϋσέως "Moses", χρόνῳ
  "time, a particular time, season", κρέμαται "I hang up, suspend",
  λέγει "I say, speak", ἐξῆλθαν "I go out, come out", ἧς
  "who, which, what, that").
- **Tradition variants HELD: 268** — restored byte-exact from snapshots
  `stage_gr_bak_a3_20261222` / `emb_gr_bak_a3_20261222` (taken at the
  original apply). Verified: stage rows differ from snapshot on 0/268;
  embedding rows (vectors included) differ on 0/268. Verbatim restored
  examples: Matt 28:9 ὑπήντησεν back to "I report, bring a report,
  announce" (partner ἀπαντάω gloss NOT applied); Matt 11:23 καταβήσῃ
  back to "Hades"; Matt 20:4 καὶ and 1 Thess 1:10 ἐκ back to their
  pre-a3 glosses.
- Counts after everything: stage gr = embeddings gr = **137,315**,
  unembedded gr stage rows = **0**; gz 21,805 / he 170,615 /
  meta_verse_embeddings 32,710 untouched.

### Held-set own-gloss proposals (computed, NOT applied)
`greek_repair_phase1/held_a3_tradition_variants.csv` — 268 rows:
key, surface, own_lemma, current_gloss, partner_gloss_not_applied,
own_word_gloss_proposed. Proposals resolved for **218/268** (138 via
gnts_lemma_strongs, 70 via the surface-attested family, 10 via Robinson
mirror — each following the house gloss order: Kit's lemma ruling →
dual primary → Dodson fallback). Examples: ὑπήντησεν → "I meet,
encounter" is the PARTNER gloss (not applied); its own-word proposal
is via ὑπαντάω. προσελθόντες → "I come near, consent to" (G4334);
οὕτως → "thus, so, in this manner" (G3779); καὶ → "and, even, also,
namely" (G2532). **48 proposals left empty — never invented**: 40 rare
forms with no determinate lemma→Strong's route in the local tables,
and 8 genuinely ambiguous forms (τὶς G5100/G5101 ×3, οἱ/ἡ
article-vs-relative ×4, αὕτη ×1).

Known safe-side margin: roughly a dozen held rows are spelling variants
of the same lemma that the classifier could not prove (λήμψεσθε,
Μωϋσῇ, ἑόρακα/ἑόρακεν, ηὕρισκον, ὠφείλετε, γενώμεθα, πρόϊμον, οὐθέν,
ἀναπείρους, ἐπροφήτευσεν, πεποιήκατε) — held for Kit's ruling rather
than applied on suspicion. The held set, with proposals, awaits Kit.

## Addendum #2 — tradition variants: own-word glosses APPLIED (2026-12-22)

Kit approved on 2026-12-22 ~13:13 PT ("Apply the 218 own-word glosses
to the tradition variants"). Executed the same day on the Phase 1 /
a3 verified path. **Applied: 220 stage updates, 0 skipped** — see the
count note below. The 48 empty-proposal rows were NOT touched.

### Count note (stated plainly, not smoothed over)
The approval and the a3 addendum above speak of 218 resolved
proposals, but the addendum's own numbers do not sum to its
population (218 + 48 = 266 ≠ 268 rows), and the operative file
`held_a3_tradition_variants.csv` in fact carries **220 non-empty
own_word_gloss_proposed values + 48 empty = 268**. No identifiable
2-row subset distinguishes the prose count from the file (checked:
proposals equal to the current gloss ×4, proposals equal to the
partner gloss ×9 — neither reconciles 218). The safety-critical
boundary — the 48 empty rows stay untouched — matches exactly in both
accounts and was honoured exactly. The apply therefore covered the
file's full determinate proposal set: **220 rows**. This mirrors the
Phase 1 census experience (sub-counts in prose not summing to their
population); the file, not the prose count, is the artefact of record.

### Procedure (Lampy PG, lang='gr' only)
- Pre-verification (read-only, `trad_check.sql`): live state matched
  the expected end-of-a3 state (stage gr = embeddings gr = 137,315,
  unembedded gr = 0); all 220 target rows found, and every row's live
  gloss AND surface equalled the CSV's `current_gloss`/surface —
  0 mismatches, so the apply proceeded.
- Snapshots (affected rows only): `stage_gr_bak_trad_20261222` and
  `emb_gr_bak_trad_20261222` — 220 rows each. Rollback = restore the
  220 keys from these two tables.
- Apply (`trad_apply.sql`, one psql run, ON_ERROR_STOP, in-script
  assertions as backstop): **UPDATE 220** stage rows (gloss =
  own_word_gloss_proposed; unit_text recomposed as
  surface || ' — ' || gloss); **DELETE 220** stale embedding rows.
  Post-apply: stage gr 137,315; embeddings gr 137,095;
  unembedded gr 220.
- Re-embed: `python3 /root/meta/embed_units.py gr --batch 128`,
  log `/root/meta/embed_gr_trad.log` — "to embed: 220 units",
  **DONE 220, 0 failed/logged, 29.4 s at 7.48 units/s**.
- Working files: `greek_repair_phase1/trad_updates.csv` (220 rows),
  `trad_unresolved_keys.csv` (48 keys), `trad_check.sql`,
  `trad_apply.sql`, `trad_verify.sql`; Lampy copies under
  `/root/meta/greek_repair/`.

### Verification (from source, `trad_verify.sql`)
- stage gr = embeddings gr = **137,315**; unembedded gr stage rows
  = **0**; unit_text format violations across all gr rows = **0**.
- 220/220 applied rows carry the new gloss and recomposed unit_text.
- The 48 unresolved rows: all 48 keys present, **0** glosses changed
  — they still carry their pre-existing glosses, as required.
- gz 21,805 / he 170,615 / meta_verse_embeddings 32,710 untouched.
- Random 12-unit sample of the applied 220, verbatim, 12/12 sane —
  every new gloss is the surface's own word's Dodson brief where the
  old one visibly belonged to a drifted neighbour:
  Rev 22:18 ἐγὼ "I"; John 17:6 κἀμοὶ "I also, I too";
  Luke 13:14 ⸀αὐταῖς "he, she, it, they, them, same" (the house
  Dodson brief for αὐτός); John 19:35 ἐκεῖνος "that, that one there,
  yonder"; Luke 3:16 πᾶσιν "all, the whole, every kind of";
  Rev 6:10 ἐκ "from out, out from among, from"; Acts 9:3 τε
  "and, both"; John 11:54 οὐκέτι "no longer, no more";
  Rev 22:19 ⸀ἀφελεῖ "I take away, smite off"; Acts 10:26 ἐγὼ "I";
  Rev 20:13 τοὺς "the"; 1 Cor 2:3 κἀγὼ "I also, I too".

### Closing state of the a3 file (562 units — now fully dispositioned)
- **294 form variants** — partner gloss applied in the a3 run (same
  lemma; the partner gloss is the word's own).
- **220 tradition variants** — own-word glosses applied in this
  addendum (each surface now carries its own lemma's gloss, house
  order: Kit's ruling → dual primary → Dodson fallback).
- **48 tradition variants** — unresolved, glosses unchanged: 40 rare
  forms with no determinate lemma→Strong's route in the local tables
  and 8 genuinely ambiguous forms (τὶς ×3, οἱ/ἡ ×4, αὕτη ×1), listed
  in `held_a3_tradition_variants.csv` with empty proposals. Nothing
  invented for them; they await a future ruling or a better route.
- Phase 2 residue (5,399 no-alignment + 182 ambiguous in drifted
  verses, + 239 still-unresolved tokens, + the edge-5) remains
  untouched and out of scope, as before.
