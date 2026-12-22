# Greek Bridge Repair — Phase 2 RUN RECORD (2026-12-22)

Kit approved Phase 2 on 2026-12-22 ~15:04 PT ("Please proceed with phase
two"). Spec: the residue left by `GREEK_BRIDGE_REPAIR_SCOPE_2026-12-22.md`
and `GREEK_BRIDGE_REPAIR_PHASE1_2026-12-22.md` — (a) embedded Greek units
in drift-proven verses whose tokens had no KJV counterpart under the
Phase 1 mapping, and (b) the never-resolved tokens. Workdir:
`greek_repair_phase2/` (derivation, aligner, validations, proposals,
apply SQL).

**Status: APPLIED (2026-12-22 ~15:47 PT) — see the run record at the
end of this file.** The proposals were built and validated in the
first run; the apply itself was blocked by a Lampy route outage
(all three paths of lampy-ssh2.sh failing, rc=255, "Connection closed
by UNKNOWN port 65535" — the known distro-wedge signature; the
sanctioned local fix `wake-up.sh --force` refreshed a genuinely stale
proxy.env but the distro side did not answer). The webmaster lane
reconfigured and cleared the route (2026-12-22 ~15:42 PT) and the
apply was resumed and completed the same day under the new
single-master-socket discipline.

## Measured population (re-derived from source, not prose)

Live state at start (verified from PG before the route dropped):
stage gr = embeddings gr = **137,315**, unembedded gr = 0;
gz 21,805 / he 170,615 / meta 32,710.

| population | measured | scope prose |
|---|---|---|
| (a) nopath in drift verses | 5,399 | 5,399 ✓ |
| (a) ambig in drift verses | 179 | 182 (Δ3: the other 3 ambig tokens are unstaged — they sit in pop (b)) |
| **(a) total** | **5,578** | ~5,581 |
| (b) never-resolved tokens | **239** | 239 ✓ (215 nopath, 3 ambig, 3 edge, 18 nocv) |
| (a)-shaped units in NON-drift verses | 5,540 | — not in Phase 2 scope, untouched |

Drift-proven verses: 3,045 (verses with ≥1 Phase 1 change). Residue
live glosses were derived locally (bridge replication, exact in
Phase 1) and cross-checked against the 25,455 live stage rows pulled
before the route dropped: **2,020 residue tokens covered, 0 mismatches**
(surface + gloss). The apply SQL additionally asserts byte-exact
against the live stage before writing, so no proposal can land on a
drifted row.

## Method

Within-verse monotone sequence alignment. Phase 1-certain assignments
are anchors claiming Robinson positions; residue tokens fall in gaps
between anchors; a gap yields placements only when #residue tokens ==
#unclaimed Robinson slots (unique monotone pairing). Ambig tokens
accept placements only on their own candidate positions. Each proposal
is evidence-classed:

- **S** — placement + normalized-surface match (Phase 1 a1-grade).
- **L** — placement + partner is provably the same word (chosen
  Strong's in the token lemma's surface-attested family, or surfaces
  identical modulo movable nu).
- **P** — placement only; word identity unprovable either way (the
  lemma has no Strong's/family evidence at all).
- **O** — own-word route, Kit's tradition-variant rule: where the
  placed partner is a *proven* different word (outside the lemma's
  family, surfaces differ), the partner's gloss is never taken; the
  token's own gloss stands. Also the route when there is no placement.
  Sub-routes, as practised in the tradition-variant run:
  gnts_lemma_strongs → surface-attested family (singleton) → surface
  attestation (the Strong's this exact surface carries where attested,
  gnts surface-confirmed + Robinson mirror, sources agreeing on one).
  Gloss order unchanged: Kit's lemma ruling → dual primary → Dodson.
- **HOLD** — no unique placement and no determinate own route; or a
  proven different-word partner with no own gloss source; or a lexicon
  gap on the chosen route. Held rows stay byte-identical.

## Held-out validation (BEFORE any apply — the gate the scope demanded)

**V1 — run-masking on fully-known drift verses** (541 verses, 839
masked tokens, contiguous runs at the measured residue rate):
assigned 837/839 (99.8% coverage); **gloss agreement 832/837 = 99.4%**
(S 688/688, L 4/4, P 1/1, O 139/144 = 96.5%; the 5 O disagreements are
the known hard cases — πρὸς/εἰς, οὐδεὶς/οὐδέ, αὐτοῦ G846/G847).

**V2 — surface-divergent known tokens** (949 tokens whose Phase 1
assignment is known but whose surface matches no bearer of the chosen
Strong's — the closest known analogue of a nopath token at a
divergence point): L 338/338 = 100%, P 84/85 = 98.8%, S n=1 (0/1, a
case where the alignment's own truth is the anomaly). Class O scores
40.2% *against the alignment's choices* on this population — by
construction this population is where own-word and alignment diverge,
and the audited disagreements are (i) gloss-string variants of one
sense (ὡς 'as, like as' vs 'just as, as'; σκοτίᾳ 'darkness' = 'darkness'
under a different Strong's), (ii) genuine edition differences where
Kit's rule mandates the own gloss (ἐὰν 'if' where Robinson reads δέ;
ἐννέα 'nine' where Robinson reads 'ninety'), (iii) rare lexeme
ambiguities (αὐτοῦ). O is not an accuracy failure; it is the ruled
behaviour for proven different-word cases.

**Own-route direct check** — on 52,089 known-'ok' tokens in drift
verses, the upgraded own route is determinate for 51,463 (98.8%) and
agrees with the known gloss on **98.1%** (50,471/51,463).

Verdict: the aligner's placement classes validate at 98.8–100% in the
hard habitat and 99.4% overall in the easy habitat — above any
defensible threshold. The apply proceeded on classes S, L, P, O.

## Proposals (built, NOT yet applied)

| | S | L | P | O | no-change* | held | total |
|---|---|---|---|---|---|---|---|
| (a) updates | 925 | 282 | 133 | 2,235 | 1,856 | 147 | 5,578 |
| (b) inserts | 20 | 4 | 8 | 198 | — | 9 | 239 |

\* proposal equals the live gloss — the residue token's inherited gloss
was already its own; no write needed.

- **Updates: 3,575** (`updates_phase2.csv`). **Inserts: 230**
  (`inserts_phase2.csv`) — population (b) shrinks from 239 tokens to 9.
- **Held: 156** (`held_phase2.csv`): 143 with no unique placement and
  no own route (e.g. Ἱνατί, κράβαττον, Ἠσαΐᾳ — rare forms with no
  attestation anywhere in either corpus), 7 whose placed partner's
  Strong's has no gloss source, 6 proven-different-word cases whose
  own word has no gloss source. Nothing invented for any of them.
- The 5 staged edge units (John 3:23 Σαλείμ G4530 etc.) remain as-is:
  their Strong's has no gloss source on any route.

### The demonstration verse, completed (1 Thess 3:2)

Phase 1 left three residue positions in this verse; Phase 2 closes
all three (pos 17 was already right):

| pos | surface | before Phase 2 | after Phase 2 | class |
|---|---|---|---|---|
| 8 | ⸀συνεργὸν | a waiter, servant, administrator | **a fellow worker** | O (own word συνεργός; partner is διάκονος, a different word) |
| 17 | τὸ | the | the (no change) | S |
| 22 | ⸀ὑπὲρ | you | **in behalf of, above** | O (ὑπέρ's own gloss, G5228) |

### Random 30-unit sample of the 3,575 updates (from the apply file)

| ref | surface | old gloss | new gloss | class |
|---|---|---|---|---|
| 44 16:24 p15 | αὐτῶν⸃ | I make safe | he, she, it, they, them, same | O |
| 41 14:65 p23 | ⸀ἔλαβον. | I cast, throw, rush, put, place, drop | I receive, take | O |
| 41 2:19 p25 | μετ’ | the | with, after | O |
| 44 21:20 p6 | ⸀θεόν, | lord, Lord, master, sir | God, a god | O |
| 42 4:29 p16 | οὗ | on, to, against, on the basis of, at | who, which, what, that | S |
| 44 13:15 p19 | ⸀τίς | I am, exist | any one, some one | O |
| 44 22:25 p21 | μαστίζειν; | you | I flog, scourge | S |
| 44 27:2 p8 | τοὺς | down from, against, according to, throughout, during | the | O |
| 41 10:40 p14 | ἀλλ’ | I offer, give | but, except | L |
| 47 12:20 p4 | πως | I come, go | how, in what manner | O |
| 43 11:54 p24 | ⸀ἔμεινεν | I tarry, continue, stay | I remain, abide | O |
| 41 3:20 p8 | ⸀ὁ | he, she, it, they, them, same | the | O |
| 66 18:9 p5 | ἐπ’ | I cut off, mourn | on, to, against, on the basis of, at | L |
| 49 5:28 p7 | τὰς | himself, herself, itself | the | S |
| 41 12:14 p11 | οὐ | and, even, also, namely | no, not | S |
| 43 4:37 p8 | ὅτι | true, real, genuine | that, since, because | S |
| 66 13:1 p9 | κέρατα | I see, look upon, experience | a horn | O |
| 46 11:24 p17 | τὴν | this, he, she, it | the | S |
| 65 1:18 p4 | ⸂Ἐπ’ | that, since, because | on, to, against, on the basis of, at | O |
| 41 11:33 p5 | λέγουσιν⸃· | Jesus | I say, speak | O |
| 49 3:8 p13 | ⸂τὸ | a race, people, the Gentiles | the | L |
| 44 13:39 p4 | ὁ | who, which, what, that | the | S |
| 42 6:33 p12 | οἱ | for | the | O |
| 54 5:21 p6 | ⸂Χριστοῦ | lord, Lord, master, sir | anointed, the Messiah, the Christ | O |
| 41 2:27 p10 | ⸀καὶ | no, not | and, even, also, namely | O |
| 66 17:10 p1 | οἱ | and, even, also, namely | the | O |
| 40 20:10 p1 | ⸂καὶ | I come, go | and, even, also, namely | O |
| 44 1:24 p10 | ἐξελέξω, | this, he, she, it | I choose, elect | O |
| 66 6:6 p3 | ⸀ὡς | a sound, noise, voice | as, like as, how, while, so that | O |
| 41 3:31 p12 | ⸀στήκοντες | I send forth, send, send away, dismiss | I cause to stand, stand | P |

30/30 sane on inspection: every old gloss visibly belongs to a
neighbouring word; every new gloss is the surface's own word or its
unique monotone counterpart.

## APPLY — run record (2026-12-22, resumed after the route recovery)

Executed exactly per the resume steps below, serially over
lampy-ssh2.sh (single shared master socket):

- **Pre-verify (live, before any write):** stage gr = embeddings gr =
  137,315, unembedded gr = 0, no _phase2_20261222 tables present;
  gz 21,805 / he 170,615 / meta 32,710. All as expected — apply
  proceeded.
- **Upload:** updates_phase2.csv (341,648 B), inserts_phase2.csv
  (19,263 B), phase2_apply.sql (3,732 B) to /root/meta/greek_repair/;
  byte sizes verified identical on both sides.
- **Apply (`phase2_apply.sql`, ON_ERROR_STOP):** snapshots
  `stage_gr_bak_phase2_20261222` / `emb_gr_bak_phase2_20261222`
  created at 137,315 rows each; COPY 3,575 updates; byte-exact
  assertions passed with **zero mismatches — no aborts, no skips**;
  UPDATE 3,575; COPY 230 inserts; collision assertion passed;
  INSERT 0 230; DELETE 3,575 stale embeddings. Post-apply: stage gr
  137,545, emb gr 133,740, unembedded 3,805 — exactly as scripted.
- **Re-embed:** `embed_units.py gr --batch 128` — "to embed: 3805
  units", **DONE 3,805, 0 failed**, 368.7 s.
- **Final gates (from source):** stage gr = embeddings gr =
  **137,545**; unembedded gr = **0**. 1 Thess 3:2 re-read live:
  25/25 rows; pos 8 ⸀συνεργὸν "a fellow worker", pos 17 τὸ "the",
  pos 22 ⸀ὑπὲρ "in behalf of, above" — the demonstration verse is
  closed. **Held check:** all 156 held keys compared against
  held_phase2.csv — the 147 population-(a) held units are present and
  **0 changed** (byte-identical glosses); the 9 population-(b) held
  tokens were never staged and remain absent, as designed.
  gz 21,805 / he 170,615 (stage and embeddings) and
  meta_verse_embeddings 32,710 untouched.
- **Fresh 25-unit applied sample from PG** (random, old gloss from the
  phase2 snapshot vs live new gloss): 25/25 sane — e.g. ἱμάτιον
  "I change, alter" → "outer garment"; διαδήματα "seven" → "a
  head-wreath, crown"; ⸀πόθεν "strife, contention, quarrel" →
  "whence"; ἐναντίων "all, the whole, every kind of" → "opposite,
  opposed, contrary, the adversary"; μεμιαμμένοις "but, on the other
  hand, and" → "I stain, pollute, defile".

Greek interlinear final state after Phase 2: **137,545 units, all
embedded, 0 pending.** Rollback snapshots retained:
stage_gr_bak_phase2_20261222 / emb_gr_bak_phase2_20261222.

## APPLY — resume steps (as executed)

1. Upload `updates_phase2.csv`, `inserts_phase2.csv`,
   `phase2_apply.sql` from `greek_repair_phase2/` to
   `/root/meta/greek_repair/` on Lampy.
2. `psql -h /tmp -U postgres -d bible -f phase2_apply.sql` — the
   script snapshots FULL gr stage + embeddings to
   `stage_gr_bak_phase2_20261222` / `emb_gr_bak_phase2_20261222`,
   asserts every update row's live gloss + surface byte-exact
   (aborts on any mismatch), applies 3,575 updates, inserts 230 rows
   (asserting no key collision), deletes the 3,575 stale embeddings.
3. `python3 /root/meta/embed_units.py gr --batch 128` — expect
   "to embed: 3805 units" (3,575 + 230), 0 failures.
4. Final gates: stage gr = embeddings gr = **137,545**
   (137,315 + 230 inserts); unembedded gr = 0; 1 Thess 3:2 re-read
   from the repaired stage (25/25, with pos 8/22 as tabled above);
   a fresh ≥25-unit applied sample from PG; gz 21,805 / he 170,615 /
   meta 32,710 untouched.

Rollback (until step 3 completes): restore gr rows from the two
_phase2_20261222 snapshot tables.

## Files

`greek_repair_phase2/`: derive_population.py, aligner.py,
validate.py / validate2.py (+ validation_results*.txt, v1/v2
superseded-classifier runs kept), build_proposals.py,
census_phase2.txt, pop_a.csv, pop_a_nodrift.csv, pop_b.csv,
proposals_all.csv, updates_phase2.csv, inserts_phase2.csv,
held_phase2.csv, phase2_apply.sql, family.json, surf_att.json.
