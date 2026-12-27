# Enoch/Jubilees residue research round 2 — 2026-12-24

Kit's pick (Bible chat, 2026-12-24 ~00:11 PT): "Start round 2: cascades
+ variant mining on the 3,170". **Candidates only. The live DB was
opened read-only (`mode=ro`) throughout; nothing applied, no repo
changes.** The 447 Meqabyan residue stays on its witness track,
untouched.

## Headline — counted from source this round

| | forms | tokens |
|---|---:|---:|
| Layer at round start (verified) | 13,769 rows / 13,322 glossed | — |
| Round-1 applied glosses (route tag `residue-round-2026-12-23`) | 536 | — |
| Distinct forms in books 91/92 | 11,517 | 37,536 |
| Absent from the layer now | 4,798 | — |
| **Examined this round (round-1 NONE set)** | **3,170** | **4,855** |
| Candidates HIGH | **14** | 24 |
| Candidates MEDIUM | **97** | 211 |
| Pull-outs (17 machine + 31 sample-audit) | **48** | — |
| No candidate — residue remaining | **3,011** | — |

Reconciliation of the 4,798 absent forms: 3,170 round-1 NONE
(examined here) + 258 round-1 pull-outs + 1,330 round-1 unapplied
candidates + 40 held = 4,798 ✓. The pull-outs, unapplied candidates
(1,096 Charles MEDIUMs, audit pulls) and held sets are Kit's lists
already — **not re-derived, not re-proposed**. Layer verified
unchanged before and after: 13,769 rows, 447 unresolved.

## Method — the two briefed routes

Machinery: `residue_round2.py` in
`~/workspace/proactivity/enoch-jubilees-residue-round2-2026-12-24/`,
adapting round 1's `residue_round.py` with its route definitions and
grading intact (AST-extracted affix/fold/synonym/Latin tables, the
strict surface-form `variant_edit` definition, the polar rule).

**A. Cascades.** Round 1's cascade (Dillmann lexicon locus + paradigm
relatives) and segmentation re-run against the enlarged layer. A
candidate counts only if it **depends** on round 1's 536 applied
glosses. Dependence is proven, not asserted: the identical machinery
was also run against a counterfactual layer (current layer minus the
536), under which this population — round 1's NONE set — drafts
nothing. Every surviving candidate's draft differs under the
counterfactual, and the R1 forms carrying it are named in its evidence
string. **Anomalies: zero** — no form drafted identically under both
layers. R1 bases/targets are graded by their round-1 derivation (from
the round-1 CSV): the 2 charles-derived R1 glosses (ወአምኖ, ወአስተብቍዐቶ)
are not independent bases; a segmentation-derived R1 gloss does not
support a HIGH chain; all 536 R1 glosses are verse-audited at apply,
which is what makes them load-bearing here.

**B. Variant mining.** Same-verse spelling doublets and one-edit
variant targets, **surface forms only**, round 1's strict
spelling-variant edit definition (homophone-class substitution,
vowel-order substitution within one fidel family, word-final
insertion/deletion, mater insertion/deletion; a different-consonant
substitution yields no candidate). No doublets fired this round.

**Charles is not a round-2 route**: every population form was already
Charles-screened in round 1's re-run and had no non-split Charles
candidate — that is part of why it graded NONE.

**Grading (binding, round 1's).** HIGH only on: lexicon attestation
for the form itself (identity headword); unambiguous stem +
proven-affix analysis (unique segmentation, ≤1 op, onto an
independently glossed non-segmentation-derived base); same-verse
doublet; unique one-edit variant target (independent, clean routes).
Everything else evidenced is MEDIUM. The polar rule is a hard block
in segmentation and a guard-flag pull-out elsewhere. Compounds as
compounds; paradigm-cell glosses stay lexical, suffix person
unglossed.

## Yield by route (post-audit)

| grade | route | forms |
|---|---|---:|
| HIGH | segmentation (chain onto R1 base) | 1 |
| HIGH | one-edit spelling variant | 13 |
| MEDIUM | cascade lexicon (headword / fold-twin / body bridges) | 26 |
| MEDIUM | cascade paradigm | 69 |
| MEDIUM | one-edit spelling variant | 2 |
| **candidates** | | **111** |

By family: route A (cascades) 96 forms, route B (variant mining) 15.
Movement: the yield came mostly from round 1's `no-lookup-hit` class
(15 HIGH + 68 MEDIUM pre-audit) — forms with no Dillmann locus at all,
reached only because a round-1 gloss now stands next to them — and
from `lexicon-entry-no-bridge` / `lexicon-latin-only` entries whose
bridges round 1 supplied (46 forms post-audit).

## Sample audit — 142 of 142 candidates eyeballed (100%)

Round 1's lesson was that this machinery's catches surface only at
the verse. The brief required ≥30 variant matches eyeballed; the
audit was extended in three passes to **every candidate** (88 clean
fits, 23 fits with notes, **31 catches**, each catch moved to the
pull-outs with its reason and, where the verse decides it, the
correct reading). Verdicts: `sample_audit_verdicts.csv` in the
workdir. The catches, by failure class:

- **Polarity (6)** — the gloss asserts the wrong polarity: negation
  dropped in transfer from a negated relative (ወኢትግበሮ, ወኢይሖር,
  ወኢይትሐወሱ, ወኢይትኃጐሉ — all carry ኢ- at their verses), negation
  imported from a negated relative into an affirmative form
  (ትትኃሠሥ), and the negative coordinator misread as a quantifier
  (ወኢኲሎ). *Machinery gap named*: round 1's negation guard flag
  checks the candidate form's own parse, not the relative whose gloss
  is transferred; paradigm transfers can leak polarity either way.
- **Numeral derivation traps (4)** — the "variant" is a derived
  numeral lexeme: ሠላሳ 'thirty' (not 'three', 3/3 verses),
  ኀምስቶ 'the fifth (part)', ሰቡዓት 'weeks', በሳብዕት 'in the week'.
- **Fold collisions / wrong lexeme (6)** — ዓመቱ is ዓመት 'year'
  (×17), not አመት 'handmaid'; ንሰርቅ is ሰረቀ 'we steal', not ሠርቀ
  'rises'; ብርት is 'bronze' at 2/2 verses (the paradigm majority,
  ብርሃን 'light' 8/12, migrated the wrong sense); ትወልዶ is the verb
  'she bore him', not the noun 'son of'; ወለትየ is 'my daughter',
  not 'daughter of'; ወሎቱ is ወ+ሎቱ 'and to him' at 3/3 verses, not
  'daughter of'.
- **Name / referent migration (6)** — ሱር and ወሱር are Shur, not
  Asshur; አራ is the name Ora; ዐራታ/ዐራት are 'bed', not Aram;
  ዘንበሪሃ is the name Zimram in a genealogy list.
- **Quantifier cell misidentification (2)** — ኲሉ (×94) and ኲሎ
  (×99), the two largest forms in the residue: the proposed glosses
  ('in all', 'all of them (f.)') are prefixed/suffixed relatives'
  cells. Both are pulled **with the correct reading named**
  ('all (of)' / 'all (of), everything') so they can be ruled in
  corrected form from the pull-out list.
- **Parse mismatches, ወሲሳዮሙ class (7)** — verbal gloss on a
  nominal/adjectival verse or the reverse, mood and demonstrative
  forks: ወርኂብ, ወላሐዉ, ወፈትሖን, ርእይዋ, ወለዝ, ትገብእ, ወይትረዐዩ
  (the sheep-allegory 'pasture' reading of ርዕይ).

The 23 fit-with-note candidates carry their notes in the CSV
evidence (person/gender cell restorations for the ruling audit —
መጻእነ 'we came', ኲልክሙ 'all of you (pl.)', and kin; mood notes on
ፈንዎ and አፍቅርዎ, imperative at their verses; the ጸፍጸፍ pair,
whose referent is the heavenly tablets). Adjacency flag for Kit,
outside this round's population: round 1's applied ሰቡዓተ 'seven'
stands at the same verse (92 3:11) where this round's audit read
ሰቡዓት as 'weeks' — worth a look when the pull-outs are ruled.

## HIGH candidates (14) — for ruling

- **ዐሡር** ×10 — 'ten' [one-edit → ዐሡሩ] (91 78:7; 92 44:8; 92 48:15 +3)
- **ይነድዱ** ×2 — 'it burns' [one-edit → ይነድድ] (91 21:2; 91 108:3)
- **ዘይበውእ** ×1 — 'he enters' [segmentation: ዘ+ + ይበውእ, R1 base] (92 46:7)
- **ተከሰቡ** ×1 — 'circumcised' [one-edit → ተከስቡ] (92 15:11)
- **ኅብእት** ×1 — 'hidden things, secrets' [one-edit → ኅብኣት] (92 37:13)
- **ኢይትኀሠሥ** ×1 — 'it should not be sought' [one-edit → ኢይትኃሠሥ] (92 35:24)
- **ወአበዝኅ** ×1 — 'multiply' [one-edit → ወአበዝኆ] (92 24:10)
- **ወኩሎ** ×1 — 'and all of them' [one-edit → ወኩሎሙ] (91 76:14)
- **ወያአኵት** ×1 — 'thank' [one-edit → ወያአኵቱ] (92 49:6)
- **ዘይነድዱ** ×1 — 'that burns, flaming' [one-edit → ዘይነድድ] (91 18:13)
- **ይሠርቁ** ×1 — 'rises' [one-edit → ይሠርቅ] (91 74:17)
- **ይደመሰስ** ×1 — 'destroy' [one-edit → ይደመስስ] (91 108:3; passive at the verse, noted)
- **ይጼብሑ** ×1 — 'he praises' [one-edit → ይጼብሕ] (92 38:13; Charles 'pay tribute', noted)
- **ፈንዎ** ×1 — 'he sent' [one-edit → ፈነዎ] (92 42:19; imperative at the verse, noted)

Largest MEDIUMs: ዔሳው 'Esau' ×31, ርብቃ 'Rebecca' ×22, ኵላ 'all'
×18 (wording note), ለኲሉ 'to/for all' ×12, ሳብዕት 'seventh' ×6,
ኀለፈ 'passed away' ×6 (gender-cell note). Full ledger in the CSV.

## Pull-outs (48)

17 machine pull-outs (round-1 discipline): deep-strip guard flags 9,
ኢ- negation guard flags 5, neighbour-stem guard flags 3 — each named
in `residue_round2_pullouts.csv`. 31 sample-audit catches, classed
above, each with its verse evidence and the correct reading where
the verse decides it. As in round 1, the pull-out list is a ruling
instrument, not a discard pile: ኲሉ/ኲሎ in particular are one
wording decision away from the two largest glosses in the residue.

## What remains — route exhaustion (3,011 forms)

By round-2 diagnostic class: no-lookup-hit 2,180 ·
lexicon-entry-no-bridge 444 · lexicon-latin-only 311 ·
paradigm-split 76.

The cascade resource is now saturated. Round 2 fired every route
that round 1's 536 glosses could unlock — the counterfactual control
proves the yield is exactly the R1-dependent set, no more — and the
3,011 drew nothing under either layer. Their blockers are structural,
not computational:

- **2,180 forms have no Dillmann locus at any stripped base** and no
  glossed relative within paradigm distance. No in-layer evidence
  exists to draft from; they wait on an external witness (the Leslau
  track that serves the Meqabyan residue) or on future corpus growth
  creating bridges.
- **755 forms have a Dillmann locus but no English bridge** (444
  no-bridge + 311 Latin-only). The Latin core never decides alone.
  These resolve only when a form at the same entry gets glossed by
  another route — each future apply round enlarges the bridge pool
  slightly, with diminishing returns (round 1 moved 574 of 819
  no-bridge entries; round 2 added 46 more from the two classes,
  post-audit).
- **76 paradigm-split forms** have relatives that still disagree;
  they resolve only if one side of the split gets independently
  settled.
- The variant route is likewise exhausted at current layer density:
  every remaining form's one-edit surface neighbours are either
  unglossed themselves or different-lexeme (the audit's catch rate
  on the fired set — 31 of 142 — is itself the evidence that this
  route's margin is thin).

A round 3 on the same machinery would yield close to nothing. The
residue's frontier is external evidence (Leslau/ILL/outreach) and
Kit's rulings on the held lists, not another cascade pass.

## Files

Workdir `~/workspace/proactivity/enoch-jubilees-residue-round2-2026-12-24/`:
`residue_round2.py` (machinery), `residue_round2_candidates.csv`
(111), `residue_round2_pullouts.csv` (48), `residue_round2_all.csv`
(all 3,170 outcomes), `sample_audit_verdicts.csv` (142 verdicts),
`residue_round2_summary.json` (machine run), 
`residue_round2_summary_final.json` (post-audit). This dossier:
`~/workspace/meqabyan-gloss-work/RESIDUE_ROUND2_2026-12-24.md`.

---

## APPLY RECORD — 2026-12-24 (Kit ruling ~00:25 PT)

Kit's ruling, verbatim: **"Rule the 111 in, verse-audited first — and
check the ሰቡዓተ flag."** Executed 2026-12-24. Workdir:
`~/workspace/proactivity/enoch-jubilees-residue-round2-apply-2026-12-24/`
(`build_audit_context.py`, `audit_context_111.txt`,
`audit_verdicts.csv`, `apply_round2.py`, `apply_result.json`).

### Verse audit — 84 PASS / 27 FIX / 0 PULL

Every one of the 111 was re-checked against **every** occurrence
verse (235 tokens; Ge'ez token stream + Charles English), including
the paradigm-transfer check against the *relative's* parse (person,
gender cell, polarity). No candidate carried a wrong lexeme or an
undecidable verse, so there were **no audit pulls** — consistent with
the round's own 100% sample audit having already pulled its 31
catches. All 27 failures were wording-level, each with the verse
deciding the corrected reading:

- **Person restorations (8)** — ለኲልክሙ 'all of us' → **'all of you
  (pl.)'** (91 99:16); ኲልክሙ 'all of us' → **'all of you (pl.)'**
  (91 101:1); መጻእነ 'you (m.) came' → **'we came'** (92 16:15);
  ሰከብክሙ 'they lay down' → **'you (pl.) lay'** (91 15:3); ንትናገሮ
  'you speak' → **'that we speak'** (92 18:14); ኢንከልእ 'he does not
  withhold' → **'we will not withhold'** (91 37:3); ወትትረአዩ 'it is
  seen, it appears' → **'ye shall be seen'** (91 104:2); ኢንትኃሠሥ
  'it should not be sought' → **'we shall not seek (evil)'**
  (92 37:4 — the transfer from 3rd-person ኢይትኃሠሥ preserved the
  negation but not the person; the person sibling of the polarity
  gap the round named).
- **Gender-cell restorations (3)** — ኀለፈ and ወኀለፈ 'it (f.) passed
  away' → **'it passed away'** (the '(f.)' belongs to ኀለፈት; all 8
  verses have m./unmarked subjects); ወኲለንታሁ 'her whole' → **'his
  whole'** (91 72:4, the sun).
- **Conjunction imports dropped (4)** — ለኲሉ 'and to all' → **'to/for
  all'**; ኵላ 'and all' → **'all, whole'**; ለጒሕሉት and ጒሕሉት 'and
  guile (deceit)' → **'guile (deceit)'** (the 'and' belongs to the
  ወ-prefixed relatives in each case).
- **Relative/finite cell corrections (5)** — ወኀረየ 'whom he chose' →
  **'and (each) chose'** (91 7:1); ወያአምር 'who knows' → **'and he
  will know'** (92 1:28); ወይትኀባእ 'who hides himself' → **'and was
  hidden'** (92 11:23); ይትኀባእ 'who hides himself' → **'hides
  himself'** (91 9:5, no ዘ- in the form); ዘይበውእ 'he enters' →
  **'who enters'** (92 46:7, the form carries the ዘ-).
- **Mood restorations (2)** — አፍቅርዎ 'and they loved him' → **'love
  ye (him)!'** (92 20:7); ፈንዎ 'he sent' → **'send him!'** (92 42:19).
- **Voice restorations (2)** — ትትቀተሉ 'that they fight one another'
  → **'you shall be slain'** (91 99:11); ይደመሰስ 'destroy' → **'shall
  be blotted out'** (91 108:3).
- **Prefix restored (1)** — በኲሎሙ 'all of them' → **'in all of
  them'** (91 75:3; the family's applied cells carry their prefixes:
  ለኲሎሙ 'to all of them', እምኲሎሙ 'from all of them').
- **Adverbial cell (1)** — ነዊኃ 'long, high' → **'afar'** (91 32:4).
- **Suffix migration (1)** — ወኩሎ 'and all of them' → **'and all
  (of)'** (91 76:14; the '-ሙ' belongs to target ወኩሎሙ — the same
  defect the round's audit pulled on ኲሉ/ኲሎ). One of the 4 HIGH
  fixes (with ዘይበውእ, ይደመሰስ, ፈንዎ).

20 of the 27 fixes enact the sample audit's FIT-NOTE readings (its 3
remaining notes — the ጸፍጸፍ pair's heavenly-tablets referent and
ይጼብሑ's Dillmann-vs-Charles sense note — needed no wording change
and passed with the note carried in evidence). 7 fixes are the apply
audit's own catches beyond the sample audit: ለጒሕሉት, ጒሕሉት, በኲሎሙ,
ኢንትኃሠሥ, ወያአምር, ይትኀባእ, ወኩሎ.

The 48 round-2 pull-outs were **not** touched — including ኲሉ (×94)
and ኲሎ (×99), whose corrected readings stay held for Kit's list, as
briefed.

### ሰቡዓተ flag — verdict: no applied gloss is wrong; nothing corrected

The flag conflated two different forms. Examined against every
occurrence (context: `sebuate_flag_context.txt` in the apply workdir):

- **ሰቡዓተ** (with ዑ) has **no row in the layer at all** — it was
  never applied. Round 1 graded it **PULL-OUT** (route contradiction:
  lookup draft 'seven' vs Charles candidate 'weeks'), and it stands
  in the round-1 pull-out list, held. Its sole occurrence in the
  corpus is 92 3:11, where it reads unambiguously **'weeks (of)'**:
  ክልኤ ሰቡዓተ መዋዕለ 'two weeks of days', Charles "two weeks of
  days… according to the first two weeks" — the absolute ሰቡዓት
  later in the same verse also reads 'weeks'. The 'seven' draft
  never entered the layer.
- **ሰብዓተ** (with ብ) is the form actually glossed **'seven'**
  (route `lookup-sweep+audit`, applied 2026-12-22 as an audit
  correction of a 'seventy' draft). Verified at **all 10 tokens /
  7 verses** — 92 2:3 'seven great works'; 3:15 'seven years'; 3:17
  'the seven years'; 5:24 'seven mouths in number'; 6:18 'seven
  jubilees' (where 'week' in the same verse is carried by ሰቡዕ/
  ሱባዔ forms, not this one); 16:22 'seven sheep'; 16:23 'seven
  rams, seven kids, seven sheep, seven he-goats'. **'Seven' is right
  everywhere.**

Evidence unambiguous, so per the check order no layer change was
made. ሰቡዓተ remains unglossed (round-1 pull-out; its Charles
'weeks' candidate stays on Kit's held list).

### Apply mechanics and gates

- Backup first: `backups/bible_v2.db.bak-pre-round2-apply-20261224083251`.
- Dry-run on a workspace copy: 13,806 → 13,917, applied 111, clean.
- Live: one transaction (BEGIN IMMEDIATE), per-row absence
  assertions inside the transaction — **13,806 → 13,917 rows,
  +111 applied, 0 skipped**; unresolved unchanged at 447.
- Gates: **FK violations 176,042** (unchanged), **quick_check ok**;
  read-back **111/111 byte-exact** (gloss, route, proper_name,
  tokens, evidence).
- Route tag: `residue-round2-2026-12-24`. Applied by grade/route:
  HIGH 14 (segmentation/one-edit 13, segmentation 1); MEDIUM 97
  (cascade/paradigm 69, cascade lexicon headword 19, body-paradigm
  6, segmentation/one-edit 2, fold-twin 1).
- **Concurrency reconciliation:** the baseline 13,806 already
  included the Charles-mediums phase-1 apply (+37). The Charles
  phase-2 apply (+731, a disjoint set — Charles forms were round-1
  MEDIUMs, these were round-1 NONEs) committed during this apply's
  verify window; the absence assertions confirm no overlap. Live
  layer after both: **14,648 rows; 14,201 glossed forms / 33,498
  tokens; 447 unresolved** (counted from the DB after both applies).
- Tracked CSV regenerated (`regen_gloss_csv.py`): **14,648 rows;
  glossed 14,201 forms / 33,498 tokens — exact match** with the
  live DB.
