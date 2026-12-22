# Greek interlinear bridge repair — scope and measured ETA (2026-12-22)

Read-only scoping pass, ordered by Kit 2026-12-22 ~09:40 PT ("Scope the
Greek repair and bring back a real ETA"). Nothing was changed in any
database; nothing was embedded. All numbers below were computed from
source this morning: local SQLite `bible_v2.db`, the staged Greek unit
file (`/root/meta/units_greek.csv` on Lampy, fetched and checked), and a
read-only dump of PG `interlinear_unit_stage` (lang='gr').

**Method validation first:** the current gloss derivation (position
bridge → `gnt_words.strongs` → ruling by gnts lemma, else
`strongs_gloss_dual` primary, else Dodson fallback brief/long) was
replicated independently in Python and compared against all 136,610
staged units: **136,610 / 136,610 gloss match, 0 surface mismatches.**
The PG stage table was also dumped and compared against
`units_greek.csv`: **136,610 rows, 0 differences.** Every population
below is therefore an exact census of what is embedded, not a sample.

## 1. The mapping — coverage

The two KJV-position alignment tables exist exactly as the build
dossier described:

- `gnts_alignment` (corpus_verse_id, kjv_pos, gnts_position) — 191,378 rows
- `gnt_alignment` (corpus_verse_id, kjv_pos, gnt_position) — 202,901 rows

Composing them (gnts token → its KJV positions → the Robinson tokens at
those positions) gives each SBL token a candidate Robinson set; the
gloss follows from the candidate Strong's, disambiguated by (i) unique
candidate Strong's, else (ii) exact normalized-surface match, else
(iii) the token's own lemma via `gnts_lemma_strongs`.

Coverage, measured:

| side | total | with ≥1 alignment row | share |
|---|---|---|---|
| gnts tokens | 137,554 | 126,556 | 92.0% |
| gnt (Robinson) tokens | 141,009 | 134,367 | 95.3% |

- 18 gnts tokens sit in 2 verses whose `gnts_verses.corpus_verse_id` is
  NULL; they are outside every key space (and outside the embedded set).
- Multiplicity is real: of aligned gnts tokens, 78,050 carry 1 KJV
  position, 35,762 carry 2, 10,069 carry 3, up to 10 — the mapping is
  genuinely many-to-many, which is why the disambiguation ladder matters.
  After the ladder: 96,387 tokens determined by unique Strong's, 29,055
  by surface, 47 by lemma, **290 ambiguous**, 10,998 with no alignment
  path at all (of all 137,536 corpus-keyed tokens).
- Per-book alignment coverage is uniform (86–94%; Jude lowest at 86%).
  Full per-book table in the appendix.

## 2. The true drift count (census over the 136,610 embedded units)

| population | units | share |
|---|---|---|
| (a) gloss CHANGES under the corrected mapping | **24,764** | 18.1% |
| (b) gloss unchanged | 100,720 | 73.7% |
| (c) cannot be mapped — stays as-is | 11,126 | 8.1% |

**The honest drift rate: 18.1% of all embedded Greek units carry the
wrong gloss; among units the mapping can judge, 19.7% are wrong**
(24,764 of 125,484). 3,045 of 7,925 NT verses (38.4%) contain at least
one wrong gloss.

Inside (a), by evidence class:

- **a1 — surface-confirmed drift: 24,082 (97.2% of changes).** The
  corrected Robinson token's normalized surface *is* the SBL token's
  surface; the bridge had simply taken the gloss of whatever sat at
  the same position. Certain-grade repairs.
- **a2 — same word, different form: 109.** Corrected Strong's equals
  the token's own lemma Strong's; surface forms differ (inflection).
- **a3 — different word: 573 (review batch).** A mixed bag on
  inspection: many are same-word form variants the strict tests miss
  (movable nu — ἐστι/εστιν, ὅλῃ/ολην; case — αὐτοῦ/αυτον), plus a
  minority of true edition wording differences (καταβήσῃ →
  καταβιβασθηση). Small enough to eyeball before applying.

Inside (c): 10,831 no-alignment + 290 ambiguous + **5 edge units** whose
corrected Strong's (G4530, G5104, G4668, G2461, G5516) has **no entry in
`strongs_gloss_fallback`** — a small lexicon gap, listed in the
appendix; the repair keeps their current gloss and flags them.

**Suspect residue (the mapping's honest limit):** 5,399 no-alignment
units and 182 ambiguous units sit inside verses where drift is proven
elsewhere in the verse. Their bridge glosses are probably shifted too,
but this method cannot judge them. See Phase 2 below.

**Bonus population:** of the 944 gnts tokens the bridge never resolved
at all, the mapping resolves **705** — new units that can be staged and
embedded for the first time. 239 stay unresolved.

### 1 Thessalonians 3:2, position by position (corpus verse 29802)

Robinson reads διάκονον at position 8 where SBL reads ⸀συνεργὸν; from
position 11 the bridge glosses lag their surfaces by a growing shift.
The corrected mapping repairs every mappable position:

| pos | SBL surface | current (bridge) gloss | corrected gloss | corrected Robinson word |
|---|---|---|---|---|
| 1 | καὶ | and, even, also, namely | and, even, also, namely | και |
| 2 | ἐπέμψαμεν | I send | I send | επεμψαμεν |
| 3 | Τιμόθεον | Timothy | Timothy | τιμοθεον |
| 4 | τὸν | the | the | τον |
| 5 | ἀδελφὸν | a brother | a brother | αδελφον |
| 6 | ἡμῶν | I | I | ημων |
| 7 | καὶ | and, even, also, namely | and, even, also, namely | και |
| 8 | ⸀συνεργὸν | a waiter, servant, administrator | — unmappable (stays) | — (Robinson has διακονον) |
| 9 | τοῦ | the | the | του |
| 10 | ⸀θεοῦ | God, a god | God, a god | θεου |
| 11 | ἐν | and, even, also, namely ✗ | **in, on, among** | εν |
| 12 | τῷ | a fellow worker ✗ | **the** | τω |
| 13 | εὐαγγελίῳ | I ✗ | **the good news, the gospel** | ευαγγελιω |
| 14 | τοῦ | in, on, among ✗ | **the** | του |
| 15 | Χριστοῦ | the ✗ | **anointed, the Messiah, the Christ** | χριστου |
| 16 | εἰς | the good news, the gospel ✗ | **into, in, among, till, for** | εις |
| 17 | τὸ | the | — unmappable (stays; gloss happens to be right) | — |
| 18 | στηρίξαι | anointed, the Messiah, the Christ ✗ | **I fix firmly, strengthen** | στηριξαι |
| 19 | ὑμᾶς | into, in, among, till, for ✗ | **you** | υμας |
| 20 | καὶ | the ✗ | **and, even, also, namely** | και |
| 21 | παρακαλέσαι | I fix firmly, strengthen ✗ | **I summon, entreat, admonish, comfort** | παρακαλεσαι |
| 22 | ⸀ὑπὲρ | you ✗ | — unmappable (stays — still wrong) | — |
| 23 | τῆς | and, even, also, namely ✗ | **the** | της |
| 24 | πίστεως | I summon, entreat, admonish, comfort ✗ | **faith, belief, trust** | πιστεως |
| 25 | ὑμῶν | you | you | υμων |

Note position 22 honestly: **the dossier's own headline example,
⸀ὑπὲρ carrying 'you', is NOT fixed by this mapping** — ὑπὲρ has no
alignment row. It belongs to the Phase 2 residue.

### The 'you' symptom, corrected framing

2,833 units now carry the gloss 'you'. Under the mapping: **542 of them
provably should not** (they lose it), **585 units that should carry
'you' currently don't** (they gain it), 91 unmappable keep it
unverifiably, 2,200 keep it verifiably. Net count barely moves
(2,833 → 2,876). The symptom was never the volume — it is the
misplacement, in both directions.

### Surface identity, re-derived

The build dossier's 76.6% surface-identity figure re-derives as
**76.0%** (103,818 / 136,661, same denominator) under this pass's
normalization (NFD accent-strip, case-fold, punctuation/apparatus
strip). A normalization-detail difference, not a data difference; the
gloss-change census above supersedes either proxy.

## 3. Repair plan

**Phase 1 — the alignment repair (this scope).**

1. Generate the corrected unit file from SQLite with the composed
   mapping, exactly as scoped (ruling-first gloss order preserved —
   Kit's 31 lemma rulings key on the gnts token's own lemma and are
   untouched by the repair; the single dual-Strong's primary likewise).
   Auto-apply classes a1 + a2 = **24,191 units**; hold a3 (573) as a
   review batch; keep current glosses for the 5 no-fallback edge units.
2. Add the **705 newly resolvable units** as new stage rows.
3. Snapshot first (house discipline): dump `interlinear_unit_stage`
   (gr rows) and the affected `interlinear_embeddings` rows to a
   backup table/file before any write.
4. Apply: UPDATE the 24,191 stage rows' gloss + unit_text; INSERT the
   705; DELETE the 24,191 rows from `interlinear_embeddings`; run the
   existing resumable `embed_units.py gr --batch 128` — by its own
   LEFT-JOIN semantics it embeds exactly the deleted + new set
   (24,896 units) and nothing else.
5. Verification gates: (i) 1 Thess 3:2 table reproduced from the
   repaired stage — positions 11–16, 18–21, 23–24 corrected; (ii) a
   fresh random sample of 30 changed units eyeballed against their
   verses; (iii) counts reconciled — stage gr = embeddings gr =
   137,315, changed-set diff re-run shows 0 remaining a1/a2 changes;
   (iv) the interlinear NN demo re-run — ὑπὲρ-type artefacts gone from
   the mappable population; (v) a3 batch presented for ruling, applied
   the same way if approved (+573 units, ~1 min of embedding).

**Phase 2 — the residue (separate decision).** 5,399 no-alignment +
182 ambiguous units inside drifted verses, plus headline cases like
⸀ὑπὲρ. Method: within-verse monotone sequence alignment of the two
token streams (surface/lemma similarity), which has no independent key
— its verification is necessarily weaker (surface-match rate on the
Phase 1 population as a calibration set). Population ~5,581 suspect
units + 239 still-unresolved tokens. Not ETA'd in this pass beyond a
rough 2–4 worker-hours to prototype and calibrate; recommend deciding
after Phase 1's verification sample is in.

**Risks.**
- Source alignment tables can themselves err; the guard is empirical —
  97.2% of Phase 1 changes are surface-confirmed, and gate (ii) samples
  the rest of the applied classes.
- a3 auto-apply would be a mistake (true edition differences hide
  there); it is held out by construction.
- The repair inherits the gloss layer's other standing quirks (e.g.
  ἡμῶν glossed 'I' via G1473 at 1 Thess 3:2 pos 6 — Robinson's own
  Strong's assignment, identical before and after; not drift, not this
  repair's business).
- Ollama contention: the re-embed must not run against the Hebrew
  tranche; sequence it after that run finishes.

## 4. ETA (measured, not estimated from analogy)

Machine time, measured this morning:

- Mapping + gloss derivation, full corpus: **~1 s of compute** once
  tables are loaded; the entire scoping pipeline (load, replicate,
  validate against all 136,610 staged units, map, diff) ran end-to-end
  in **13.1 s**. Per-book prototypes: Matthew 18,329 tokens 0.10 s;
  Romans 7,055 tokens 0.06 s; 1 Thessalonians 1,473 tokens 0.01 s.
  The mapping is not the cost of this repair.
- Stage updates + deletes: seconds of SQL.
- **Re-embed: 24,896 units** (24,191 changed + 705 new) at the
  conservative sustained rate of 11 units/s = **~38 min**; at the
  Greek tranche's measured 11.4–11.9 units/s, 35–36 min. Call it
  **35–40 min of unattended machine time** (+~1 min if a3 is approved).

Worker time: repair-script adaptation from this scope's code,
snapshot, apply, the five verification gates, and the records —
**1 to 1.5 hours**, most of it verification.

**Total ETA for Phase 1, once started with Ollama free: ≈ 2 to 2.5
hours elapsed, of which ~40 minutes is unattended embedding.** Phase 2
is a separate decision (rough 2–4 worker-hours to prototype, ETA after
calibration).

## Appendix

Per-book census (gnts tokens / aligned % / embedded / changed /
unchanged / stays):

```
40 | 18329 93% | 18276 2672 14269 1335
41 | 11286 91% | 11164 2852  7258 1054
42 | 19446 92% | 19337 3659 14020 1658
43 | 15438 92% | 15366 3231 10918 1217
44 | 18412 92% | 18258 3456 13276 1526
45 |  7055 92% |  7026  647  5783  596
46 |  6812 92% |  6780 1040  5190  550
47 |  4473 91% |  4415  692  3326  397
48 |  2226 93% |  2217  264  1801  152
49 |  2416 93% |  2392  388  1847  157
50 |  1626 92% |  1610  165  1315  130
51 |  1580 93% |  1574  245  1217  112
52 |  1473 92% |  1448  313  1023  112
53 |   820 92% |   819  107   647   65
54 |  1591 93% |  1588  197  1284  107
55 |  1235 94% |  1234  104  1054   76
56 |   659 93% |   658   43   569   46
57 |   334 93% |   334   30   279   25
58 |  4935 92% |  4911  525  3978  408
59 |  1739 92% |  1728  345  1246  137
60 |  1678 90% |  1670  300  1205  165
61 |  1098 91% |  1093  157   842   94
62 |  2137 92% |  2121  298  1657  166
63 |   245 92% |   245   35   190   20
64 |   208 91% |   205   28   158   19
65 |   459 86% |   447   96   287   64
66 |  9826 93% |  9694 2875  6081  738
```

Changed share is highest in Mark (25.5% of embedded) and Revelation
(29.7%), lowest in Romans (9.2%) — the editions diverge unevenly.

The 5 no-fallback edge units (corrected Strong's missing from
`strongs_gloss_fallback`; current gloss kept under the repair):
John 3:23 pos 11 Σαλείμ → G4530 (current gloss "that, since, because" —
also wrong, also unfixable from the fallback table); Acts 14:17 pos 1
⸀καίτοι → G5104; Rev 2:8 pos 5 ἐν → G4668; Rev 9:16 pos 7 ⸀ἱππικοῦ →
G2461; Rev 13:18 pos 21 ⸂ἑξακόσιοι → G5516.

Scoping code (read-only): run locally 2026-12-22, full-corpus, timings
as reported above.
