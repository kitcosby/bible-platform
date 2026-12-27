# Enoch/Jubilees residue research round — 2026-12-23

Kit's order (Bible chat, 2026-12-23 ~19:28 PT): a research round on the
unglossed Enoch/Jubilees residue, run in parallel with a YLT recall round.
**Candidates only. The live DB was opened read-only (`mode=ro`)
throughout; nothing applied, no repo changes.** The 447 Meqabyan residue
stays on its witness track, untouched.

## Headline — counted from source this round

| | forms | tokens |
|---|---:|---:|
| Distinct forms in books 91/92 | 11,517 | 37,536 |
| Absent from `meqabyan_gloss` (unglossed) | **5,334** | — |
| Held sets excluded from candidacy (present in population) | 40 | — |
| **Examined this round** | **5,294** | **8,829** |
| Candidates HIGH | **428** | 1,155 |
| Candidates MEDIUM | **1,438** | 2,318 |
| Pull-outs (named, with reasons) | **258** | — |
| No candidate — residue remaining | **3,170** | — |

Reconciliation: 1,866 candidates + 258 pull-outs + 3,170 no-candidate +
40 held = 5,334 absent forms. ✓ Layer verified unchanged before and
after: 13,233 rows, 447 unresolved. Integrity check: the forms that
carried drafts in the 2026-12-22 sweep but were never applied number
exactly 34 — precisely the held drafts (ኤዶም + the 33 forks) — so every
candidate below is new yield, not a re-proposal.

## Held sets — excluded, not re-derived, not re-proposed

ኤዶም (Eden/Edom fork); the 33 lower-tier ruling forks; the 10 Charles
pull-outs of 2026-12-22 + ሞተት; አመክሮ; the named holds (ዘችንገለ, ይጠሐሉ,
ለሌሎሙ, ለታልየ, ሉብኦ, በጎድ, ዋሲ). 40 of these occur in the population
and were excluded by name (full list in `residue_round_summary.json`).
Adjacency is noted where it occurs (5 candidates, flagged in the CSV):
a held form's relatives may be proposed; the held form itself never is.

## Method — the three briefed routes, in order

Machinery: `residue_round.py` + `charles_rerun.py` in
`~/workspace/proactivity/enoch-jubilees-residue-round-2026-12-23/`;
the cascade reuses the audited affix/fold/synonym/Latin tables extracted
verbatim (AST) from `remaining_mediums_research.py` /
`remaining_mediums_routes.py`, exactly as the 2026-12-22 sweep did.

1. **Cascade.** The sweep's lexicon + paradigm routes re-run against the
   enlarged layer. The independent pool (non-Charles, English-glossed)
   grew from ~9,300 to 12,786 glossed forms — the 3,438 tier-applied
   rows (verse-audited at apply) now serve as bridges and paradigm
   relatives. This is the round's engine: entries that had a Dillmann
   locus but no English bridge (819 forms) and entries with only a
   Latin core (560) resolve when the bridge form has since been glossed;
   paradigm pools that were empty or split fill in.
2. **Segmentation.** For forms the cascade leaves draftless: strip to a
   terminal base that is itself a glossed layer form, no distance cap,
   graded by strip complexity. The polar rule is a hard block here (an
   ኢ- parse whose base gloss carries no negation produces a pull-out,
   not a draft). A form that is itself a Dillmann headword is capped at
   MEDIUM — the segmentation is then a rival parse, not an analysis.
3. **Charles alignment, re-run.** `charles_rerun.py` recomputes the
   within-verse alignment against the enlarged layer (more anchors →
   new determinations). Re-run yield over the examined population:
   5 HIGH-grade forms (unique-remainder; 2 were held or contradicted
   and fell away, 3 stand below), 1,428 MEDIUM-grade forms before
   precedence and contradiction handling. Unique-remainder events are
   now rare (9) precisely because anchors are dense — most assignment
   flows through contested segments instead.

**Grading (binding, as operationalised).** HIGH only on: lexicon
attestation for the form itself (identity headword locus read through
the headword's own layer gloss); unambiguous stem + proven-affix
analysis (unique segmentation, ≤1 strip op, onto an independently
glossed non-segmentation-derived base); same-verse spelling doublet;
unique one-edit variant target; Charles unique-remainder. MEDIUM:
everything else evidenced — bridge-majority and variant-body loci,
paradigm-strong/single, deeper or fold-base segmentation, multi-target
one-edit, Charles contested-consistent. Guard-flagged drafts
(neighbour/name migration, deep strip, dropped ኢ- negation) and
lookup-vs-Charles contradictions are pull-outs, not candidates.

**One-edit, defined strictly — and a correction made mid-round.** The
first pass of this round measured edit distance on *folded* strings
and produced 541 "HIGH" one-edits. Fold twins are different words
(ሀቡ 'give!' vs አቡ 'father'), and the sample contained plain false
friends: ወኢያሱብ→ወኢያግብ, ሳድስት→ቅድስት 'holy (f.)', ሜልከ→ቃልከ. The pass
was corrected before any results were reported: one-edit is now
measured on the **surface form**, and the single edit must be a
spelling-variant edit — a homophone-class substitution (fold-equal),
a vowel-order substitution within one fidel family, a word-final
insertion/deletion, or an inserted/deleted mater (አ ወ ይ ዐ እ). A
different-consonant substitution yields no candidate at all. All four
false friends above verify as NONE in the final run. HIGH additionally
requires exactly one glossed target, independently glossed, not itself
segmentation- or Charles-derived.

## Yield by route

| grade | route | forms |
|---|---|---:|
| HIGH | segmentation (stem + proven affix) | 42 |
| HIGH | one-edit spelling variant | 383 |
| HIGH | Charles unique-remainder | 3 |
| MEDIUM | cascade lexicon (variant-body / bridge) | 8 |
| MEDIUM | cascade paradigm | 96 |
| MEDIUM | segmentation | 71 |
| MEDIUM | one-edit variant | 167 |
| MEDIUM | Charles contested-consistent | 1,096 |
| **candidates** | | **1,866** |

The Charles MEDIUMs split sharply by evidence weight: **7 forms with
≥3 contested events, 30 with 2 events, 1,059 with exactly 1 event.**
The single-event contested MEDIUM is the weakest instrument in the
project (the 2026-12-22 research round killed about a third of its
single-event predecessors as neighbour migrations); they are listed in
the CSV with their event counts and should be ruled last, if at all.

## Movement — where the candidates came from (old sweep class → now)

| 2026-12-22 class | HIGH | MEDIUM | PULL-OUT | still none |
|---|---:|---:|---:|---:|
| no-lookup-hit (3,678) | 290 | 978 | 139 | 2,270 |
| lexicon-entry-no-bridge (819) | 40 | 248 | 45 | 485 |
| lexicon-latin-only (560) | 49 | 141 | 27 | 341 |
| paradigm-split (234) | 49 | 71 | 38 | 74 |
| ambiguous-fold / -homograph (9) | 0 | 0 | 9 | 0 |

The cascade did what was predicted of it: 900 of the 3,678
lookup-unreachable forms now carry candidates, and 574 of the 819
no-bridge entries moved. The 9 neutralised ambiguous forms stay
neutralised — the enlarged layer bridged both rivals or neither, never
one side decisively.

## Spot-checks (read from the live DB this round)

- **ኀጢአተ 'sin of' [HIGH, one-edit → ኃጢአተ]** ×12 — 91 10:8 closes
  "…ጽሐፍ ኲሎ ኀጢአተ" (to Azazel ascribe all sin). The ḫ-series spelling
  variant is real and the sense is the verse's own. ✓
- **ወአምኖ 'believed' [HIGH, Charles unique-remainder]** — 92 14:6
  "ወአምኖ ለእግዚአብሔር ወተኆለቆ ጽድቀ" / "And he believed in the Lord and
  it was counted to him for righteousness." ✓ (Wording is the
  paradigm-cell surface word; person is the audit's to restore.)
- **ወአስተብቍዐቶ 'besought' [HIGH, Charles]** — 92 39:8; the Dillmann
  Latin core at its locus (ask, pray) independently agrees. ✓
- **ወዝ 'sons' [HIGH, Charles]** — unique-remainder at 92 44:11, 13, 15
  all pointing at 'sons'. Mechanically strong, lexically odd (ወዝ is
  not a known noun) — named here so the ruling looks at it first among
  the Charles HIGHs.
- **ለሐዊር [PULL-OUT, route contradiction]** — lookup 'going, course
  (of)' vs Charles 'wander'; its verse (Jubilees' Moses prayer) can be
  read both ways. Correctly not graded.
- **ወሲሳዮሙ 'he fed them' [HIGH, segmentation] — SPOT-CHECK CATCH.**
  Its sole occurrence, 91 69:24, reads nominally: "…ወሲሳዮሙ በኲሉ
  አኰቴት" — "and their food is in every act of thanksgiving." The
  segmentation inherits the base form's verbal gloss where the verse
  wants the noun. **Treat as a pull-out at ruling**; it stands in the
  HIGH list below (the ledger is the machine's) with this catch named
  against it. It is the standing warning for the whole segmentation
  class: the audit is not optional.

## HIGH candidates (428) — grouped for ruling

### Segmentation — stem + proven affix (42)

- **ወደብረ** ×14 — 'mount of' (91 52:2; 91 52:6; 92 4:26 (+1 more))
- **ወይመጽእ** ×7 — 'he comes' (91 62:4; 92 8:23; 92 8:26 (+3 more))
- **ርኢከ** ×5 — 'see!' (91 83:7; 92 12:30; 92 31:10 (+1 more))
- **እምዕለተ** ×4 — 'time of' (92 1:29; 92 6:18; 92 12:25 (+1 more))
- **ለደብረ** ×3 — 'mount of' (91 6:6; 91 28:1)
- **ስመከ** ×3 — 'name of' (92 12:23; 92 31:16)
- **እምንዋም** ×3 — 'sleep' (91 91:10; 91 92:3; 92 14:17)
- **ወትሬኢ** ×3 — 'you (m.) see' (91 52:5; 91 84:3; 92 35:7)
- **በበስሞሙ** ×2 — 'in his name' (91 60:12; 91 72:1)
- **ወለክሙ** ×2 — 'to you (pl.)' (91 5:6; 91 97:5)
- **ወበቅድሜሁ** ×2 — 'in his presence' (91 39:11; 91 48:10)
- **ወይወርዱ** ×2 — 'they will go down' (91 77:2; 92 14:12)
- **ያመጽኡ** ×2 — 'he will bring (to me)' (91 53:1; 91 61:3)
- **ለወለተ** ×1 — 'daughter of' (92 30:2)
- **ስመነ** ×1 — 'name of' (92 20:6)
- **በበዘመኑ** ×1 — 'time' (91 2:1)
- **በትምህርተ** ×1 — 'doctrine of' (91 10:8)
- **በዋዕየ** ×1 — 'burning of' (91 100:9)
- **አርአይዋ** ×1 — 'image, likeness' (91 67:4)
- **አፍቀርኩከ** ×1 — 'to love' (92 37:23)
- **ወለተነ** ×1 — 'daughter of' (92 30:12)
- **ወልህቀት** ×1 — 'he grew up' (92 5:2)
- **ወልብሱ** ×1 — 'his garment' (91 71:10)
- **ወመርሆሙ** ×1 — 'their guide' (91 89:41)
- **ወረስያ** ×1 — 'he laid on him' (92 41:4)
- **ወሲሳዮሙ** ×1 — 'he fed them' (91 69:24)
- **ወበስመ** ×1 — 'in the name of' (92 11:3)
- **ወትምህርተ** ×1 — 'doctrine of' (92 4:17)
- **ወአርኢ** ×1 — 'I show' (91 81:5)
- **ወአውግርኒ** ×1 — 'and the valleys' (91 51:4)
- **ወኢያከ** ×1 — 'and he will not hasten' (92 44:28)
- **ወእነብብ** ×1 — 'I speak' (91 13:7)
- **ወይክል** ×1 — 'he is able, can' (91 93:12)
- **ወይኴንን** ×1 — 'he judges' (91 61:8)
- **ወገበርነ** ×1 — 'we did / we have done' (92 10:11)
- **ዘመጠዉ** ×1 — 'they handed over, they gave up' (91 89:70)
- **ዘትክል** ×1 — 'you can, you are able' (91 61:12)
- **ዘኮኑ** ×1 — 'they were, they became' (91 54:6)
- **ዘይትቤቀሎ** ×1 — 'he avenges himself' (91 20:4)
- **ዘይትዐቀብ** ×1 — 'is preserved' (92 3:16)
- **ዘይወርዱ** ×1 — 'they will go down' (91 18:11)
- **ያነሥኡ** ×1 — 'he raises up' (91 60:6)

### One-edit spelling variants (383)

- **ኲሎሙ** ×70 — 'all of them' (91 1:7; 91 1:8; 91 5:1 (+60 more))
- **ኲነኔ** ×48 — 'judgment' (91 10:6; 91 10:12; 91 13:1 (+43 more))
- **ወኲሎ** ×40 — 'and all' (91 8:1; 91 9:1; 91 10:17 (+32 more))
- **ወኲሎሙ** ×36 — 'and all of them' (91 5:8; 91 10:9; 91 10:21 (+30 more))
- **ለኲሎሙ** ×30 — 'to all of them' (91 10:14; 91 13:3; 91 17:8 (+26 more))
- **ምእት** ×17 — 'hundred of' (92 4:30; 92 5:8; 92 10:21 (+12 more))
- **ወትቤሎ** ×16 — 'and he said to them' (92 3:18; 92 14:22; 92 25:23 (+13 more))
- **ዘይነድድ** ×14 — 'that kindles' (91 14:12; 91 14:17; 91 14:19 (+11 more))
- **ሰቡዐ** ×12 — 'seven' (91 74:7; 91 74:8; 91 77:7 (+9 more))
- **ኀጢአተ** ×12 — 'sin of' (91 10:8; 91 45:5; 91 64:2 (+8 more))
- **ኀጢአት** ×11 — 'sin' (91 10:20; 91 12:5; 91 82:4 (+8 more))
- **አሐደ** ×11 — 'one' (92 2:14; 92 3:7; 92 3:28 (+6 more))
- **ዐሡሩ** ×11 — 'ten' (92 1:1; 92 5:23; 92 17:15 (+8 more))
- **ኀይሎሙ** ×9 — 'their strength' (91 60:9; 91 65:6; 91 69:24 (+5 more))
- **ኊልቊ** ×8 — 'number, count' (91 18:11; 91 39:6; 91 40:1 (+5 more))
- **ዐሠርቱ** ×8 — 'ten' (92 4:30; 92 23:9; 92 23:15 (+5 more))
- **ርእይዎ** ×7 — 'they saw them' (91 2:2; 91 45:3; 91 89:26 (+4 more))
- **ኅሩይ** ×7 — 'chosen, elect' (91 45:3; 91 49:2; 91 49:4 (+4 more))
- **ወሰከበ** ×7 — 'they lay down' (91 89:38; 91 89:48; 92 7:7 (+3 more))
- **ወኀጢአት** ×7 — 'and sin' (91 13:2; 91 91:7; 91 91:17 (+4 more))
- **ዕሙቅ** ×6 — 'depth' (91 22:2; 91 26:3; 91 53:1 (+3 more))
- **ሕልመ** ×5 — 'dream' (91 85:1; 91 85:2; 92 39:16 (+2 more))
- **ሰቡዕ** ×5 — 'man' (92 3:10; 92 16:22; 92 18:18 (+2 more))
- **ሰከበ** ×5 — 'they lay down' (91 89:37; 92 16:8; 92 33:8 (+2 more))
- **እነግር** ×5 — 'let me tell you' (91 14:2; 91 37:2; 91 82:1 (+2 more))
- **ኲነኔሆሙ** ×5 — 'judgment' (91 10:12; 91 22:4; 91 27:4 (+2 more))
- **ወለኲሎሙ** ×5 — 'and to all of it' (91 55:4; 91 69:22; 91 76:4 (+2 more))
- **ወኀደሩ** ×5 — 'dwells, abides' (92 3:32; 92 10:35; 92 20:12 (+2 more))
- **ወክልኤቱ** ×5 — 'two' (92 2:15; 92 4:20; 92 19:1 (+2 more))
- **ወያሌዕሉ** ×5 — 'and he raises' (91 39:12; 91 46:7; 91 61:9 (+2 more))
- **ጽንፈ** ×5 — 'its end' (91 18:5; 91 26:4; 91 39:3 (+2 more))
- **ለገቢር** ×4 — 'to the doer of' (92 24:27; 92 24:33; 92 31:26 (+1 more))
- **ቅረብ** ×4 — 'near' (91 14:24; 91 15:1; 92 26:16 (+1 more))
- **አርባዕተ** ×4 — 'four' (92 4:7; 92 14:13; 92 28:17 (+1 more))
- **አፍላገ** ×4 — 'streams' (91 14:19; 91 17:6; 91 17:8 (+1 more))
- **ኰኲሕ** ×4 — 'rock' (91 26:6; 91 89:29; 91 89:32 (+1 more))
- **ወለቱ** ×4 — 'daughter of' (92 4:8; 92 16:8; 92 28:1 (+1 more))
- **ወለቶ** ×4 — 'daughter of' (92 28:3; 92 30:7; 92 30:10 (+1 more))
- **ወወደቁ** ×4 — 'and they fell' (91 60:3; 91 65:4; 91 71:2 (+1 more))
- **የኀልፍ** ×4 — 'he passes, he passes away' (91 49:2; 91 69:28; 91 69:29 (+1 more))
- **ሶራ** ×3 — 'bull' (92 12:9; 92 15:15)
- **በእመት** ×3 — 'in, with in, with year' (91 7:2; 92 5:26; 92 10:21)
- **ባላ** ×3 — 'Balak' (92 28:19; 92 44:25; 92 44:27)
- **ኅብር** ×3 — 'together' (91 8:1; 91 18:7; 91 60:20)
- **ኑኃ** ×3 — 'Noah' (91 10:9; 91 93:14; 92 13:21)
- **ኢትፍርሂ** ×3 — 'do not fear' (92 25:10; 92 27:17; 92 35:17)
- **ኢይከልእ** ×3 — 'he does not withhold' (91 41:9; 91 100:2)
- **እምኲሎሙ** ×3 — 'from all of them' (91 77:5; 91 89:57; 91 100:4)
- **ወለኲሉ** ×3 — 'and to all' (91 60:13; 91 84:2; 91 99:7)
- **ወሖርኩ** ×3 — 'and you (m.) go' (91 17:6; 91 24:2; 91 29:1)
- **ዕሙቀ** ×3 — 'abyss' (91 18:11; 91 53:1; 91 54:1)
- **ይትሐወሱ** ×3 — 'moves, goes forth' (91 101:8; 92 6:33)
- **ይኅድሩ** ×3 — 'he dwells, he inhabits' (91 89:14; 92 44:9; 92 45:6)
- **ደቁ** ×3 — 'servants' (92 18:17; 92 30:12; 92 44:34)
- **ጥሪቱ** ×3 — 'possessions, goods' (92 22:2; 92 28:29; 92 29:15)
- **ሐሳብ** ×2 — 'reckoning of' (91 63:3; 91 82:7)
- **መዋእለ** ×2 — 'days' (91 5:9)
- **መጻእከ** ×2 — 'I came' (91 106:8; 92 31:28)
- **ሙፃኡ** ×2 — 'exit, way out' (91 72:2; 91 78:16)
- **ምዕራበ** ×2 — 'the west' (91 36:3; 91 72:8)
- **ሞቅ** ×2 — 'chain, fetter' (91 75:4; 91 76:7)
- **ሣልሰ** ×2 — 'third' (91 58:1; 92 28:14)
- **ሰብዐቱ** ×2 — 'seven' (92 40:12; 92 41:22)
- **ሲር** ×2 — 'bull' (92 29:18; 92 36:19)
- **ሳኡል** ×2 — 'Saul' (92 38:21; 92 38:22)
- **ስብኮ** ×2 — 'molten, cast (metal)' (92 11:4; 92 20:8)
- **በምዕራበ** ×2 — 'the west' (91 72:23; 91 72:31)
- **በኲነኔ** ×2 — 'in judgment' (91 91:9; 91 94:7)
- **በኲነኔሁ** ×2 — 'in his judgment' (91 50:4)
- **ተምህረ** ×2 — 'they teach' (92 3:35; 92 4:17)
- **ተረፈ** ×2 — 'he remained, was left over' (91 106:18; 92 24:30)
- **ታገብእ** ×2 — 'she will give back' (91 51:1)
- **ትበውእ** ×2 — 'you enter' (91 103:8; 92 35:7)
- **ኀምስተ** ×2 — 'five' (92 13:11; 92 48:1)
- **ነጊረ** ×2 — 'he told' (91 93:12; 92 8:4)
- **አውራኀ** ×2 — 'months' (92 5:27; 92 41:16)
- **አውስት** ×2 — 'vultures' (91 90:13; 91 96:2)
- **አጽናፍ** ×2 — 'ends of' (91 17:3; 91 75:5)
- **ኢየኀልቅ** ×2 — 'it will not fail' (91 39:7; 91 62:16)
- **ኢይትኃሠሥ** ×2 — 'it should not be sought' (92 6:7; 92 37:13)
- **ወለእንስት** ×2 — 'and to the women' (92 3:13)
- **ወሞቅ** ×2 — 'and hot' (91 76:5; 91 82:16)
- **ወርኂበ** ×2 — 'and he grew broad (waxed fat)' (91 89:50; 91 90:36)
- **ወሮጹ** ×2 — 'he ran' (91 89:25; 91 90:10)
- **ወሰብዓቱ** ×2 — 'seven' (92 11:9; 92 47:1)
- **ወኊልቊ** ×2 — 'and the number of' (91 63:3; 91 65:12)
- **ወአልዓልኩ** ×2 — 'and you lifted up' (91 39:9; 91 84:1)
- **ወአግማለ** ×2 — 'and camels' (91 86:4; 92 28:29)
- **ወከሠቶ** ×2 — 'he opened' (91 48:7; 91 62:7)
- **ወየኀድግ** ×2 — 'and they leave (behind), forsake' (92 27:3; 92 41:26)
- **ወያሰምዕ** ×2 — 'and he hears' (91 89:76; 91 100:11)
- **ወያዐርግ** ×2 — 'it ascends' (91 89:70; 91 90:14)
- **ወያዐርፍ** ×2 — 'they rest, shall have rest' (91 89:70; 92 23:31)
- **ወይኴንኑ** ×2 — 'that judges him / who judges him' (92 32:18; 92 32:19)
- **ወጒሕሉት** ×2 — 'and guile (deceit)' (91 93:4; 91 99:12)
- **ወፈጸሙ** ×2 — 'he completed' (91 90:1; 91 90:5)
- **ዋዕይ** ×2 — 'burning of' (91 10:6; 91 76:13)
- **ዐስቦ** ×2 — 'reward, recompense, wages' (92 28:27)
- **ዘያአምር** ×2 — 'who knows' (92 7:20; 92 39:13)
- **የኅድሩ** ×2 — 'he dwells' (91 37:5; 91 43:4)
- **ያንብሩ** ×2 — 'puts, places' (92 16:30; 92 49:20)
- **ያፍቅር** ×2 — 'loves' (92 25:23; 92 46:1)
- **ይሖሩ** ×2 — 'they go' (92 20:2; 92 49:19)
- **ይሖር** ×2 — 'that he go' (92 27:19; 92 37:12)
- **ይረውጽ** ×2 — 'they run' (91 72:37; 92 11:19)
- **ይሰደዱ** ×2 — 'they drive on / set on' (91 41:2; 91 63:11)
- **ይትቃተል** ×2 — 'that they fight one another' (92 37:15; 92 46:9)
- **ይትወሀባ** ×2 — 'it is given' (91 104:12; 91 104:13)
- **ይትወለድ** ×2 — 'they are born' (91 65:7; 92 15:17)
- **ይነፍሕ** ×2 — 'they spread out, expand' (91 34:2; 91 72:5)
- **ይናዝዝዎ** ×2 — 'they comfort them' (92 34:14; 92 36:22)
- **ይውዕዩ** ×2 — 'that they burn' (91 48:9; 91 90:27)
- **ይጼውዕ** ×2 — 'they call him' (91 69:21; 91 71:15)
- **ደቆ** ×2 — 'servants' (92 18:3; 92 42:4)
- **ዳእሙ** ×2 — 'but, however' (92 26:9; 92 30:10)
- **ጌጋይ** ×2 — 'his former error' (91 81:4; 92 11:5)
- **ጠዋያተ** ×2 — 'winding, twisting' (91 10:5; 91 54:5)
- **ጸጓር** ×2 — 'hair' (92 26:8; 92 26:18)
- **ጽሑፈ** ×2 — 'written' (91 103:2; 91 107:1)
- **ፍርሀት** ×2 — 'fear' (91 1:5; 91 100:8)
- **ሀከክ** ×1 — 'to provoke, incite' (92 36:10)
- **ለቡ** ×1 — 'his heart' (91 89:61)
- **ለአውራኀ** ×1 — 'months' (92 25:16)
- **ለያልይ** ×1 — 'myself' (92 25:2)
- **ላሐ** ×1 — 'mourning' (92 26:35)
- **ልደቱ** ×1 — 'birth of' (92 24:6)
- **ሐመረ** ×1 — 'he had mercy' (91 32:4)
- **ሐሪሰ** ×1 — 'woman who has given birth' (92 43:17)
- **ሐኒጸ** ×1 — 'he built' (92 10:24)
- **ሐዪወ** ×1 — 'he lived' (92 10:17)
- **ሐፍ** ×1 — '), but it seems to be used only contemptuously' (91 82:16)
- **ሕልሙ** ×1 — 'dream' (92 40:12)
- **ሕልሞ** ×1 — 'dream' (92 40:1)
- **መራዕዪሁ** ×1 — 'his flock' (92 34:8)
- **መኵንን** ×1 — 'judge, ruler' (92 33:18)
- **መዋእል** ×1 — 'days' (91 6:1)
- **ምርሖሙ** ×1 — 'their guide' (92 37:11)
- **ምስካብ** ×1 — 'his refuge' (92 33:4)
- **ምቅዋም** ×1 — 'station, place of' (91 82:12)
- **ምኩረ** ×1 — 'counsel' (92 21:13)
- **ምደር** ×1 — 'earth, land' (92 18:2)
- **ሞገስ** ×1 — 'he was gracious' (91 24:5)
- **ሠላስ** ×1 — 'three (days)' (92 7:17)
- **ሠጡ** ×1 — 'He placed' (91 89:49)
- **ሤጦ** ×1 — 'price' (92 19:6)
- **ሥሙረ** ×1 — 'pleasing, acceptable' (92 32:4)
- **ሥብኮ** ×1 — 'molten, cast (metal)' (91 65:6)
- **ረኪበ** ×1 — 'he found' (92 26:14)
- **ራፋኤል** ×1 — 'Raphael' (92 29:9)
- **ርኲስ** ×1 — 'impurity, abomination' (91 10:20)
- **ርግመት** ×1 — 'accursed' (91 5:7)
- **ሰብዓቱ** ×1 — 'seven' (92 44:13)
- **ሰከብ** ×1 — 'they lay down' (91 89:39)
- **ሳላ** ×1 — 'peace, prosperity' (92 8:6)
- **ስብሐቲክሙ** ×1 — 'glory, praise' (91 99:16)
- **ስብዐ** ×1 — 'seven' (92 22:26)
- **ስብዕ** ×1 — 'man' (92 16:31)
- **ስእንኩ** ×1 — 'your being unable' (91 39:14)
- **ቀዊመ** ×1 — 'upright, standing' (91 100:12)
- **ቊስል** ×1 — 'wound, boil' (91 40:9)
- **በኀጢአት** ×1 — 'in sin' (91 94:7)
- **በነገህ** ×1 — 'in the morning, at dawn' (92 18:3)
- **በፃዕር** ×1 — 'with wormwood, in bitterness' (91 10:13)
- **በፍርሀት** ×1 — 'in fear' (91 102:2)
- **ብሩሃነ** ×1 — 'light of' (91 17:3)
- **ብሩሐ** ×1 — 'bright, shining' (91 82:18)
- **ተረክብ** ×1 — 'was found' (91 108:10)
- **ተኀድር** ×1 — 'you will dwell' (91 42:1)
- **ተዐቀቡ** ×1 — 'beware, be on guard' (92 20:6)
- **ተዐድዉ** ×1 — 'they transgressed' (92 49:23)
- **ተጋብአ** ×1 — 'they gathered together' (91 89:26)
- **ታእምሩ** ×1 — 'you know' (91 91:18)
- **ታፈቅሩ** ×1 — 'you love' (92 36:4)
- **ትሁቡ** ×1 — 'it gives' (91 5:6)
- **ትሴአል** ×1 — 'intercede' (91 21:4)
- **ትስአሉ** ×1 — 'intercede' (91 15:2)
- **ትበክዪ** ×1 — 'you weep' (92 17:11)
- **ትትናገሪ** ×1 — 'you speak' (92 35:8)
- **ትትናገሮ** ×1 — 'you speak' (92 48:6)
- **ትትወሀቡ** ×1 — 'it is given' (91 98:12)
- **ትነጽሕ** ×1 — 'being cleansed' (92 7:33)
- **ትእግሥቱ** ×1 — 'his patience' (91 81:3)
- **ኀለፈት** ×1 — 'it (f.) passed away' (91 108:9)
- **ኀዲገ** ×1 — 'he left, forsook' (91 44:1)
- **ኀዳጠ** ×1 — 'few of' (92 27:3)
- **ኀፍረት** ×1 — 'shame' (91 46:6)
- **ኀፍረቶ** ×1 — 'shame' (92 3:22)
- **ኃደረ** ×1 — 'dwells, abides' (91 46:3)
- **ኅባእ** ×1 — 'hidden' (91 10:2)
- **ኅብኣት** ×1 — 'hidden things, secrets' (91 68:1)
- **ኊልቋ** ×1 — 'number, count' (91 47:4)
- **ነዊኃነ** ×1 — 'long, high' (91 61:2)
- **ነዊኃን** ×1 — 'long, high' (91 61:1)
- **ነገርኩ** ×1 — 'your word, your speech' (91 108:10)
- **ነጊሠ** ×1 — 'be king, reign' (92 35:23)
- **ነግሀ** ×1 — 'morning' (92 27:26)
- **ንበሪ** ×1 — 'remain, dwell' (92 41:6)
- **ንኡሳን** ×1 — 'small ones' (91 89:48)
- **ንኡስ** ×1 — 'little, small' (91 73:1)
- **አማስኑ** ×1 — 'corrupted' (92 6:18)
- **አስሐታ** ×1 — 'they err / are led astray' (91 69:6)
- **አስሐትዎ** ×1 — 'he led him astray' (91 69:27)
- **አስማቱ** ×1 — 'and their names' (91 78:1)
- **አስተርአዩኒ** ×1 — 'was shown' (91 59:2)
- **አትርፎ** ×1 — 'let remain' (92 24:32)
- **አኅለፉ** ×1 — 'he brought (Israel) through' (91 106:13)
- **አእመርክሙ** ×1 — 'he knew you (pl.)' (91 16:3)
- **አእዱገ** ×1 — 'the donkeys of' (92 43:22)
- **አዕርጎ** ×1 — 'bring up, present' (92 21:16)
- **አዘዙኒ** ×1 — 'he commanded' (92 12:6)
- **አይኃ** ×1 — 'the Flood' (91 10:22)
- **አግብርቱ** ×1 — 'servants of' (92 43:9)
- **አጥፍእ** ×1 — 'he destroyed' (91 84:6)
- **አጻብዐ** ×1 — 'fingers' (92 23:1)
- **ኢታአምሩ** ×1 — 'do not know' (91 98:7)
- **ኢትሖር** ×1 — 'you shall not walk/go' (92 21:22)
- **ኢያውርድ** ×1 — 'he does not bring down' (92 18:9)
- **ኢፈነዎ** ×1 — 'did not send' (92 42:17)
- **ኤቤር** ×1 — 'widows' (92 8:7)
- **እማእከል** ×1 — 'in the midst of' (92 14:11)
- **እምላህባ** ×1 — 'flame' (91 63:10)
- **እምኰኲሕ** ×1 — 'from the rock' (91 26:5)
- **እምዘመዳ** ×1 — 'kindred, family' (92 15:14)
- **እሡራን** ×1 — 'bound ones / prisoners' (91 90:23)
- **እረድ** ×1 — 'descends' (92 34:17)
- **እርአይ** ×1 — 'image, likeness' (91 90:28)
- **እስራኤለ** ×1 — 'Israel' (92 30:5)
- **እብላ** ×1 — 'that I may eat' (91 78:2)
- **እፈኑ** ×1 — 'how then?' (91 10:22)
- **ከሠቱ** ×1 — 'he uncovered, he revealed' (91 64:2)
- **ከራንሃ** ×1 — 'Haran' (92 27:3)
- **ኪሩቤ** ×1 — 'the cherubim' (91 61:10)
- **ካዕብ** ×1 — 'again, twice' (92 40:6)
- **ክልዔሆሙ** ×1 — 'both, the two' (92 36:1)
- **ኲልነ** ×1 — 'all of us' (91 6:4)
- **ኲሎን** ×1 — 'all of them (f.)' (91 86:4)
- **ወሀብኮ** ×1 — 'I gave' (91 9:7)
- **ወለኲነኔ** ×1 — 'judgment' (91 67:8)
- **ወለዘ** ×1 — 'and as for the one who' (92 32:7)
- **ወሐፅ** ×1 — 'and was short' (91 17:3)
- **ወመሀሩ** ×1 — 'he taught' (91 10:7)
- **ወመልአካ** ×1 — 'messenger, angel' (91 60:19)
- **ወመርቄ** ×1 — 'and crushing / grinding' (92 6:4)
- **ወምቅዋም** ×1 — 'station, place of' (91 49:2)
- **ወሣልሰ** ×1 — 'third' (91 40:6)
- **ወርኲስ** ×1 — 'and impurity, abomination' (91 91:7)
- **ወሰማዮሙ** ×1 — 'they called them' (91 14:11)
- **ወሰቡዑ** ×1 — 'seven' (92 5:32)
- **ወስቴቱ** ×1 — 'its interior, its midst' (92 49:21)
- **ወቀተልዎ** ×1 — 'and they killed them' (92 13:22)
- **ወበአእባነ** ×1 — 'and bars' (92 48:5)
- **ወበኲነኔ** ×1 — 'and judgement, condemnation' (91 91:9)
- **ወባዕዳንሂ** ×1 — 'and others also' (91 24:4)
- **ወተናግራ** ×1 — 'and conversing' (92 27:1)
- **ወትሰግድ** ×1 — 'and you (pl.) worship' (92 12:2)
- **ወኀምስተ** ×1 — 'five' (92 23:8)
- **ወኀጢአተ** ×1 — 'and the sin of' (92 49:9)
- **ወኃምሳ** ×1 — 'five' (92 5:27)
- **ወነቅህ** ×1 — 'awoke' (92 14:17)
- **ወአልቦሶሙ** ×1 — 'and he clothed them' (92 3:26)
- **ወአሐደ** ×1 — 'one' (92 31:23)
- **ወአማና** ×1 — 'truly' (92 9:4)
- **ወአምጽእዎ** ×1 — 'and they brought them' (92 43:16)
- **ወአርባዕ** ×1 — 'four' (92 22:1)
- **ወአርአዩኒ** ×1 — 'showed' (91 87:3)
- **ወአንብር** ×1 — 'seat, cause to dwell' (92 25:13)
- **ወአእባነ** ×1 — 'and bars' (91 54:5)
- **ወአእዱገ** ×1 — 'asses, donkeys' (92 28:29)
- **ወአእዱግ** ×1 — 'and the donkeys' (92 24:14)
- **ወአውጽእዎ** ×1 — 'and he brought them out' (91 90:28)
- **ወአዕርጎ** ×1 — 'bring up' (92 18:2)
- **ወአዳማሃ** ×1 — 'Adam' (92 13:23)
- **ወአፍቅርዎ** ×1 — 'and they loved him' (92 40:8)
- **ወኢትሖሩ** ×1 — 'do not walk' (92 20:7)
- **ወኢትሖር** ×1 — 'and you shall not walk/go' (92 21:5)
- **ወኢአሐደ** ×1 — 'not one' (92 30:4)
- **ወእምዘ** ×1 — 'and then, and afterwards' (92 47:9)
- **ወኩሎሙ** ×1 — 'and all of them' (91 72:3)
- **ወወለቱ** ×1 — 'daughter' (92 34:14)
- **ወውዕዩ** ×1 — 'he was burnt' (91 90:26)
- **ወየአውዳ** ×1 — 'it encompasses, it goes around' (92 8:28)
- **ወየዐርቡ** ×1 — 'sets' (91 78:5)
- **ወያስተጋብእ** ×1 — 'and he sent to assemble (them)' (92 3:16)
- **ወያአምርዎ** ×1 — 'and they know him' (91 62:3)
- **ወያክብሩ** ×1 — 'and he honours' (92 7:20)
- **ወያፍቅሩ** ×1 — 'and they love' (92 7:20)
- **ወያፍቅር** ×1 — 'he loved' (92 20:2)
- **ወይሌብዉ** ×1 — 'they understand' (91 100:6)
- **ወይመስል** ×1 — 'and it seems' (91 32:4)
- **ወይቴሐቶ** ×1 — 'are made low' (91 26:4)
- **ወይትረአዩ** ×1 — 'it is seen, it appears' (91 75:3)
- **ወይትቀተሉ** ×1 — 'that they fight one another' (91 60:24)
- **ወይትቃወሙ** ×1 — 'and he opposes' (92 48:9)
- **ወይትኃጐሉ** ×1 — 'they perish' (91 15:4)
- **ወይትወሀቡ** ×1 — 'it is given' (91 38:5)
- **ወይትወከፎሙ** ×1 — 'and he receives them' (92 50:11)
- **ወይከውነኒ** ×1 — 'and they will be, they become' (92 27:27)
- **ወይዕቀባ** ×1 — 'and they keep, guard' (92 3:9)
- **ወይደነግፁ** ×1 — 'he is terrified' (91 1:6)
- **ወይጽርሑ** ×1 — 'they cried out' (91 90:6)
- **ወይፈቅድ** ×1 — 'they wish, seek' (92 48:9)
- **ወፃእ** ×1 — 'he goes out' (92 26:2)
- **ወፈንዎሙ** ×1 — 'he sent' (91 10:9)
- **ወፈድፋደሰ** ×1 — 'and exceedingly' (91 25:2)
- **ወፍሬሆኒ** ×1 — 'and its fruit also' (91 24:5)
- **ወፍርሀት** ×1 — 'and fear' (91 60:3)
- **ዐሪገ** ×1 — 'he ascended, went up' (91 93:12)
- **ዓረበ** ×1 — 'Arabia / the Arabs' (91 13:7)
- **ዕለታተ** ×1 — 'days' (92 6:23)
- **ዕሩይ** ×1 — 'equal of' (92 43:14)
- **ዕፅብ** ×1 — 'hard, harsh' (91 106:9)
- **ዘሰከበ** ×1 — 'who lay down' (92 41:26)
- **ዘበኲሉ** ×1 — 'all' (91 79:2)
- **ዘታነብር** ×1 — 'you remain (forever)' (92 21:14)
- **ዘኀሠሡ** ×1 — 'devises' (91 65:10)
- **ዘኀረየ** ×1 — 'whom he chose' (92 33:11)
- **ዘያሌቡ** ×1 — 'that makes (one) know' (91 49:3)
- **ዘይትኀባእ** ×1 — 'who hides himself' (91 84:3)
- **ዘይትነገር** ×1 — 'he speaks' (91 17:4)
- **ዘይኴንኑ** ×1 — 'that judges him / who judges him' (92 45:6)
- **ዛምድር** ×1 — 'earth, land' (92 27:24)
- **ዛቈላ** ×1 — 'valley of' (91 27:2)
- **ዝሕግ** ×1 — 'law' (92 15:33)
- **ዝመንፈስ** ×1 — 'that spirit, breath' (91 22:6)
- **ዝምድር** ×1 — 'earth, land' (92 25:3)
- **ዝወርኅ** ×1 — 'moon' (92 32:16)
- **የሀብዎ** ×1 — 'and he gives them' (92 19:4)
- **የሐልቅ** ×1 — 'they perish' (92 11:22)
- **የብሰ** ×1 — 'dry land' (91 37:5)
- **የአውዱ** ×1 — 'it encompasses, it goes around' (91 75:3)
- **የዐርቡ** ×1 — 'sets' (91 75:7)
- **የዐውይዉ** ×1 — 'they cry out, they lament' (91 89:20)
- **ያሐልቁ** ×1 — 'they perish' (91 89:15)
- **ያበውኡ** ×1 — 'he enters' (91 25:6)
- **ያብኡ** ×1 — 'that he pay in' (92 49:22)
- **ያነብሩ** ×1 — 'they dwell' (91 89:73)
- **ያአምርዎ** ×1 — 'his he knows' (92 40:9)
- **ያወርድዎሙ** ×1 — 'he brings them down' (91 103:7)
- **ያውርድ** ×1 — 'that they bring down' (92 10:9)
- **ያውዕይዋ** ×1 — 'and they burn it' (92 41:18)
- **ያውፅእ** ×1 — 'they bring out' (92 50:8)
- **ይሔስዉ** ×1 — 'they lie / deceive' (92 15:33)
- **ይምርሖሙ** ×1 — 'leads, led' (92 37:12)
- **ይሠረው** ×1 — 'be rooted out' (92 30:10)
- **ይሠጠም** ×1 — 'they sink, are sunk' (91 81:8)
- **ይረስኡ** ×1 — 'they forget' (92 23:11)
- **ይሰምዩ** ×1 — 'they are called' (92 32:17)
- **ይስትዩ** ×1 — 'who drink' (91 7:5)
- **ይቅትሎሙ** ×1 — 'that he kill them' (91 89:35)
- **ይበቊሉ** ×1 — 'they bring forth, produce' (91 32:3)
- **ይቡሰ** ×1 — 'dry' (92 1:7)
- **ይብልዖ** ×1 — 'they eat, that they may eat' (92 49:17)
- **ይትረዐዩ** ×1 — 'they are seen / appear' (91 86:3)
- **ይትቀበል** ×1 — 'receives' (92 45:2)
- **ይትቀተሉ** ×1 — 'that they fight one another' (91 108:3)
- **ይትኃጐሉ** ×1 — 'they perish' (91 38:5)
- **ይትከዐዉ** ×1 — 'and it is poured out' (91 98:2)
- **ይትወሀቡ** ×1 — 'it is given' (91 61:4)
- **ይትወከፎ** ×1 — 'he receives' (92 30:16)
- **ይትወዶዩ** ×1 — 'they are repaid, they receive recompense' (91 108:6)
- **ይትጌበራ** ×1 — 'he works, he labors' (92 3:35)
- **ይነድድ** ×1 — 'it burns' (91 108:4)
- **ይኤብሱ** ×1 — 'he sins' (91 84:4)
- **ይከይዱ** ×1 — 'it tramples (treads down)' (91 71:1)
- **ይክሥት** ×1 — 'he reveals, uncovers' (92 25:15)
- **ይኰንንዎሙ** ×1 — 'he judges them' (92 1:19)
- **ይዝርኡ** ×1 — 'they sow' (91 15:5)
- **ይየብሱ** ×1 — 'it dries up, withers' (91 82:16)
- **ይገድፉ** ×1 — 'they cast' (92 47:3)
- **ይጸሊ** ×1 — 'he prays' (92 11:17)
- **ይጸብሑ** ×1 — 'he praises' (92 38:12)
- **ይጼብሕ** ×1 — 'he praises' (92 16:31)
- **ይጽርሑ** ×1 — 'they cried out' (91 89:15)
- **ይፈደፍዱ** ×1 — 'it increases exceedingly' (92 46:15)
- **ደቅ** ×1 — 'servants' (92 38:5)
- **ግባእ** ×1 — 'return!' (92 21:16)
- **ጠፈሩ** ×1 — 'he roofed' (91 14:10)
- **ጸለይኩ** ×1 — 'you vowed' (92 31:1)
- **ፅንስተ** ×1 — 'pregnant woman' (92 16:16)
- **ፈትሖ** ×1 — 'loosing, resolving' (91 90:17)
- **ፈንዎቶ** ×1 — 'sending them away (letting them go)' (92 42:12)
- **ፈጸምኩ** ×1 — 'you completed, you finished' (92 28:25)
- **ፋራ** ×1 — 'fruit (of)' (92 8:27)

### Charles unique-remainder (3)

- **ወዝ** ×10 — 'sons' (92 44:11; 92 44:12; 92 44:13 (+7 more))
- **ወአምኖ** ×1 — 'believed' (92 14:6)
- **ወአስተብቍዐቶ** ×1 — 'besought' (92 39:8)


## MEDIUM candidates (1,438) — by class

Full ledger in the CSV. Class counts: cascade lexicon 8 · cascade
paradigm 96 · segmentation 71 · one-edit 167 · Charles
contested-consistent 1,096 (≥3 events 7 · 2 events 30 · 1 event 1,059).
The 37 multi-event Charles MEDIUMs:

- **እሙ** ×22 — 'mother' [10 events] (92 17:10; 92 17:13; 92 19:26 (+16 more))
- **ራሔል** ×13 — 'rachel' [5 events] (92 28:1; 92 28:10; 92 28:16 (+10 more))
- **እምዐዘቅተ** ×5 — 'well' [5 events] (92 22:1; 92 27:19; 92 29:17 (+2 more))
- **መሐስዕ** ×5 — 'lambs' [4 events] (91 51:4; 91 90:8; 91 90:9 (+1 more))
- **ወበመንፈቀ** ×3 — 'middle' [3 events] (92 16:11; 92 16:12; 92 16:13)
- **ዛተ** ×13 — 'land' [3 events] (92 2:32; 92 13:3; 92 14:18 (+10 more))
- **ጊሜ** ×5 — 'mist' [3 events] (91 41:4; 91 60:19; 91 60:20 (+2 more))
- **ለላባ** ×5 — 'laban' [2 events] (92 25:6; 92 28:25; 92 28:28 (+1 more))
- **ሕለሚሁ** ×2 — 'dreams' [2 events] (92 40:2; 92 40:3)
- **ምስሌሆን** ×3 — 'themselves' [2 events] (91 7:1; 91 9:8; 91 10:11)
- **ርኋተ** ×7 — 'open' [2 events] (91 33:2; 91 35:1; 91 36:1 (+4 more))
- **ስምዖን** ×5 — 'simeon' [2 events] (92 28:13; 92 30:4; 92 34:21 (+2 more))
- **ስሱ** ×2 — 'six' [2 events] (91 72:3; 91 74:11)
- **በመንፈቀ** ×3 — 'middle' [2 events] (91 78:7; 92 14:10; 92 15:1)
- **በሳድስት** ×4 — 'sixth' [2 events] (91 72:13; 91 74:6; 91 79:3 (+1 more))
- **አርዑተ** ×2 — 'yoke' [2 events] (91 103:11; 92 38:12)
- **አንቅዕተ** ×5 — 'fountains' [2 events] (91 48:1; 91 60:7; 91 67:11 (+2 more))
- **አዕማደ** ×4 — 'pillars' [2 events] (91 18:3; 91 18:11; 91 21:6 (+1 more))
- **አይገ** ×5 — 'sea' [2 events] (91 89:23; 91 89:24; 91 89:25 (+1 more))
- **ክህድዎ** ×2 — 'denied' [2 events] (91 38:2; 91 67:8)
- **ወለእሙ** ×3 — 'mother' [2 events] (91 56:7; 92 29:20; 92 37:13)
- **ወርኢክዎሙ** ×6 — 'saw' [2 events] (91 89:16; 91 89:21; 91 89:51 (+3 more))
- **ወኑኃ** ×2 — 'length' [2 events] (91 72:33; 91 93:13)
- **ወአናኲዕ** ×2 — 'locusts' [2 events] (91 76:9; 91 76:11)
- **ወአዝእብት** ×4 — 'wolves' [2 events] (91 89:20; 91 89:21; 91 89:25 (+1 more))
- **ወየሀብከ** ×4 — 'give' [2 events] (92 19:27; 92 26:23; 92 27:11 (+1 more))
- **ወይጸንን** ×3 — 'recedes' [2 events] (91 73:8; 91 74:6; 91 74:7)
- **ወፀጒረ** ×2 — 'hair' [2 events] (91 106:2; 91 106:10)
- **ዐባር** ×16 — 'famine' [2 events] (91 80:5; 92 24:2; 92 24:8 (+11 more))
- **ዘማዊት** ×3 — 'harlot' [2 events] (92 41:10; 92 41:14)
- **ዘዐባር** ×2 — 'famine' [2 events] (92 42:14; 92 43:17)
- **የሐንጹ** ×2 — 'build' [2 events] (91 89:72; 91 94:7)
- **ያፈቅራ** ×2 — 'loved' [2 events] (92 36:23; 92 36:24)
- **ይምስጥዎሙ** ×2 — 'tear' [2 events] (91 89:55; 91 89:56)
- **ይጼዋዕ** ×2 — 'name' [2 events] (92 17:6; 92 19:16)
- **ገጻ** ×4 — 'face' [2 events] (92 2:4; 92 2:5; 92 2:6 (+1 more))
- **ጸሊም** ×2 — 'bull' [2 events] (91 85:4; 91 85:5)

## Pull-outs (258) — named, with the reason each can't be graded clean

By reason: route contradiction (lookup draft vs Charles candidate)
173 · guard flags on the draft 42 · polar-rule block 16 · deep
segmentation 12 · segmentation tie 6 · ambiguous fold 6 · ambiguous
homograph 3 · plus the spot-check catch ወሲሳዮሙ named above (counted
in the HIGH list, to be treated as a pull-out at ruling).

### Route contradiction — lookup draft vs Charles candidate (173)

- **ሳብዕ** ×27 — route contradiction: lookup draft 'man' vs Charles candidate 'week' (new grade MEDIUM) — audits showed both directions occur (91 60:1; 91 60:8; 91 78:4 (+23 more))
- **ላባ** ×18 — route contradiction: lookup draft 'her heart' vs Charles candidate 'laban' (new grade MEDIUM) — audits showed both directions occur (92 19:10; 92 27:3; 92 27:10 (+14 more))
- **ይቀርብ** ×12 — route contradiction: lookup draft 'draw near, be near' vs Charles candidate 'approacheth' (new grade MEDIUM) — audits showed both directions occur (91 72:34; 92 8:13; 92 8:14 (+8 more))
- **ወበኲሉ** ×8 — route contradiction: lookup draft 'and in all' vs Charles candidate 'definite' (new grade MEDIUM) — audits showed both directions occur (91 11:2; 91 14:15; 91 36:4 (+3 more))
- **እምሕል** ×7 — route contradiction: lookup draft 'dream' vs Charles candidate 'swear' (new grade MEDIUM) — audits showed both directions occur (91 98:1; 91 99:6; 91 103:1 (+3 more))
- **ትግበሩ** ×6 — route contradiction: lookup draft 'you do, you make' vs Charles candidate 'execute' (new grade MEDIUM) — audits showed both directions occur (91 95:2; 91 95:3; 91 97:3 (+3 more))
- **ወስመ** ×6 — route contradiction: lookup draft 'name of' vs Charles candidate 'name' (new grade MEDIUM) — audits showed both directions occur (92 19:24; 92 23:21; 92 31:18 (+3 more))
- **ወኀምስቱ** ×6 — route contradiction: lookup draft 'fifth' vs Charles candidate 'forty-fifth' (new grade MEDIUM) — audits showed both directions occur (92 21:2; 92 31:27; 92 41:1 (+3 more))
- **ተበልዑ** ×5 — route contradiction: lookup draft 'you (m.) eat' vs Charles candidate 'devoured' (new grade MEDIUM) — audits showed both directions occur (91 61:5; 91 89:57; 91 89:58 (+2 more))
- **እሙት** ×5 — route contradiction: lookup draft 'from death' vs Charles candidate 'die' (new grade MEDIUM) — audits showed both directions occur (92 26:2; 92 26:5; 92 31:4 (+2 more))
- **ዘእምእብነ** ×5 — route contradiction: lookup draft 'stone' vs Charles candidate 'jacinth' (new grade MEDIUM) — audits showed both directions occur (91 18:7; 91 18:8)
- **ኀምስቱ** ×4 — route contradiction: lookup draft 'fifth' vs Charles candidate 'six' (new grade MEDIUM) — audits showed both directions occur (92 43:17; 92 44:12; 92 44:16 (+1 more))
- **ኤላም** ×4 — route contradiction: lookup draft 'Elim' vs Charles candidate 'elam' (new grade MEDIUM) — audits showed both directions occur (92 7:18; 92 8:1; 92 10:35 (+1 more))
- **ወርኢክዎ** ×4 — route contradiction: lookup draft 'see!' vs Charles candidate 'saw' (new grade MEDIUM) — audits showed both directions occur (91 28:1; 91 43:2; 91 83:11 (+1 more))
- **ወአስምዐ** ×4 — route contradiction: lookup draft 'testify, make hear' vs Charles candidate 'testified' (new grade MEDIUM) — audits showed both directions occur (92 4:18; 92 4:22; 92 7:20 (+1 more))
- **ገዳመ** ×4 — route contradiction: lookup draft 'wilderness, plain' vs Charles candidate 'hunt' (new grade MEDIUM) — audits showed both directions occur (91 28:1; 91 89:75; 92 26:4 (+1 more))
- **ጌሤም** ×4 — route contradiction: lookup draft 'he rose early, set out early' vs Charles candidate 'land' (new grade MEDIUM) — audits showed both directions occur (92 44:9; 92 45:1; 92 45:2 (+1 more))
- **ልሳነ** ×3 — route contradiction: lookup draft 'tongue' vs Charles candidate 'tongues' (new grade MEDIUM) — audits showed both directions occur (91 14:10; 92 9:4; 92 43:15)
- **ኀለፉ** ×3 — route contradiction: lookup draft 'they passed away' vs Charles candidate 'commandment' (new grade MEDIUM) — audits showed both directions occur (91 18:15; 91 21:5; 91 89:28)
- **ኲነኔሁ** ×3 — route contradiction: lookup draft 'his judgment' vs Charles candidate 'judgement' (new grade MEDIUM) — audits showed both directions occur (91 63:8; 91 108:13)
- **ወኅሩይ** ×3 — route contradiction: lookup draft 'choice' vs Charles candidate 'nigh' (new grade MEDIUM) — audits showed both directions occur (91 51:2; 91 53:6; 91 61:10)
- **ዘማ** ×3 — route contradiction: lookup draft 'waters' vs Charles candidate 'fornication' (new grade MEDIUM) — audits showed both directions occur (91 10:9; 92 30:8)
- **ያዐርጉ** ×3 — route contradiction: lookup draft 'they ascend' vs Charles candidate 'inscribe' (new grade MEDIUM) — audits showed both directions occur (92 30:19; 92 30:20; 92 32:29)
- **ይዌልጥ** ×3 — route contradiction: lookup draft 'they know, they distinguish' vs Charles candidate 'alter' (new grade HIGH) — audits showed both directions occur (91 74:4; 91 80:4; 92 37:20)
- **ይድኀኑ** ×3 — route contradiction: lookup draft 'they be saved (delivered)' vs Charles candidate 'drawn' (new grade MEDIUM) — audits showed both directions occur (91 51:2; 92 23:24; 92 49:3)
- **ዳን** ×3 — route contradiction: lookup draft 'judgment' vs Charles candidate 'dan.7' (new grade MEDIUM) — audits showed both directions occur (91 13:7; 92 13:23; 92 44:28)
- **ጽንሐሕ** ×3 — route contradiction: lookup draft 'burnt-offering' vs Charles candidate 'offering' (new grade MEDIUM) — audits showed both directions occur (92 21:7; 92 21:9; 92 21:13)
- **ለስመ** ×2 — route contradiction: lookup draft 'name of' vs Charles candidate 'song' (new grade MEDIUM) — audits showed both directions occur (91 41:2; 91 48:5)
- **ላህመ** ×2 — route contradiction: lookup draft 'bull' vs Charles candidate 'white' (new grade MEDIUM) — audits showed both directions occur (91 85:8; 92 6:3)
- **ረሣእኩ** ×2 — route contradiction: lookup draft 'you forgot' vs Charles candidate 'old' (new grade MEDIUM) — audits showed both directions occur (92 26:1; 92 31:27)
- **ርኢነ** ×2 — route contradiction: lookup draft 'see!' vs Charles candidate 'trouble' (new grade MEDIUM) — audits showed both directions occur (91 103:9; 92 2:3)
- **ሰሎማን** ×2 — route contradiction: lookup draft 'Solomon' vs Charles candidate 'saul' (new grade MEDIUM) — audits showed both directions occur (92 38:20; 92 38:21)
- **ሰሙነ** ×2 — route contradiction: lookup draft 'his name' vs Charles candidate 'eight' (new grade MEDIUM) — audits showed both directions occur (91 74:6; 91 74:7)
- **ስእለተ** ×2 — route contradiction: lookup draft 'supplication' vs Charles candidate 'petition' (new grade MEDIUM) — audits showed both directions occur (92 35:9; 92 35:18)
- **በላዕሌክሙ** ×2 — route contradiction: lookup draft 'over you (pl.)' vs Charles candidate 'heavy' (new grade MEDIUM) — audits showed both directions occur (91 95:7; 91 102:6)
- **በቅድሜሃ** ×2 — route contradiction: lookup draft 'in his presence' vs Charles candidate 'away' (new grade MEDIUM) — audits showed both directions occur (91 4:1; 91 68:2)
- **በአዝማነ** ×2 — route contradiction: lookup draft 'and the seasons' vs Charles candidate 'times' (new grade MEDIUM) — audits showed both directions occur (91 80:6; 91 82:10)
- **በገዳመ** ×2 — route contradiction: lookup draft 'in the outskirts, at the side' vs Charles candidate 'wandered' (new grade MEDIUM) — audits showed both directions occur (92 17:9; 92 50:1)
- **ኀረየ** ×2 — route contradiction: lookup draft 'he chose' vs Charles candidate 'chosen' (new grade MEDIUM) — audits showed both directions occur (91 46:3; 92 15:30)
- **ኅጢአት** ×2 — route contradiction: lookup draft 'sin' vs Charles candidate 'great' (new grade MEDIUM) — audits showed both directions occur (91 6:3; 91 21:3)
- **ከፈለ** ×2 — route contradiction: lookup draft 'divided' vs Charles candidate 'land' (new grade MEDIUM) — audits showed both directions occur (92 9:2; 92 9:7)
- **ወሪደ** ×2 — route contradiction: lookup draft 'he descended' vs Charles candidate 'go' (new grade MEDIUM) — audits showed both directions occur (91 100:12; 92 44:2)
- **ወርእያ** ×2 — route contradiction: lookup draft 'he saw' vs Charles candidate 'mine' (new grade MEDIUM) — audits showed both directions occur (91 41:2; 92 5:3)
- **ወሰብዐቱ** ×2 — route contradiction: lookup draft 'seven' vs Charles candidate 'twenty-seven' (new grade MEDIUM) — audits showed both directions occur (92 19:7; 92 46:9)
- **ወስእኑ** ×2 — route contradiction: lookup draft 'he was unable' vs Charles candidate 'sorrowful' (new grade MEDIUM) — audits showed both directions occur (92 34:3; 92 48:11)
- **ወተለዎ** ×2 — route contradiction: lookup draft 'existence, being' vs Charles candidate 'pursued' (new grade MEDIUM) — audits showed both directions occur (91 85:4; 91 85:10)
- **ወአሐውር** ×2 — route contradiction: lookup draft 'fire, burning coals' vs Charles candidate 'go' (new grade MEDIUM) — audits showed both directions occur (92 27:6; 92 28:25)
- **ወአርባዕተ** ×2 — route contradiction: lookup draft 'four' vs Charles candidate 'twenty-eight' (new grade MEDIUM) — audits showed both directions occur (92 23:8; 92 32:4)
- **ወኢይክል** ×2 — route contradiction: lookup draft 'cannot' vs Charles candidate 'able' (new grade MEDIUM) — audits showed both directions occur (91 14:21; 92 31:27)
- **ዘነበ** ×2 — route contradiction: lookup draft 'who spoke' vs Charles candidate 'tail.4' (new grade MEDIUM) — audits showed both directions occur (91 103:11; 92 1:16)
- **ዘይመርሆሙ** ×2 — route contradiction: lookup draft 'their guide' vs Charles candidate 'led' (new grade MEDIUM) — audits showed both directions occur (91 89:38; 91 89:42)
- **ይርአዩ** ×2 — route contradiction: lookup draft 'they see' vs Charles candidate 'order' (new grade MEDIUM) — audits showed both directions occur (91 36:4; 92 1:5)
- **ይትከሠቱ** ×2 — route contradiction: lookup draft 'she is uncovered, it is revealed' vs Charles candidate 'paths' (new grade MEDIUM) — audits showed both directions occur (91 94:2; 92 3:31)
- **ይኩና** ×2 — route contradiction: lookup draft 'they (may) be / become' vs Charles candidate 'imparted' (new grade MEDIUM) — audits showed both directions occur (91 95:1; 92 26:24)
- **ግብጻዊት** ×2 — route contradiction: lookup draft 'the Egyptian' vs Charles candidate 'face' (new grade MEDIUM) — audits showed both directions occur (92 14:22; 92 17:2)
- **ለሐዊር** ×1 — route contradiction: lookup draft 'going, course (of)' vs Charles candidate 'wander' (new grade MEDIUM) — audits showed both directions occur (92 1:19)
- **ለቀይሕ** ×1 — route contradiction: lookup draft 'red' vs Charles candidate 'one' (new grade MEDIUM) — audits showed both directions occur (91 85:4)
- **ልደትየ** ×1 — route contradiction: lookup draft 'house-born servant of' vs Charles candidate 'birthright' (new grade MEDIUM) — audits showed both directions occur (92 37:3)
- **ሐረስተ** ×1 — route contradiction: lookup draft 'a noun: a kind of incantation or magic' vs Charles candidate 'husbandmen' (new grade MEDIUM) — audits showed both directions occur (91 97:9)
- **ሐዩው** ×1 — route contradiction: lookup draft 'he lived' vs Charles candidate 'granted' (new grade MEDIUM) — audits showed both directions occur (92 33:15)
- **ሐይዉ** ×1 — route contradiction: lookup draft 'he lived' vs Charles candidate 'such' (new grade MEDIUM) — audits showed both directions occur (91 25:6)
- **መጺአ** ×1 — route contradiction: lookup draft 'he came' vs Charles candidate 'able' (new grade MEDIUM) — audits showed both directions occur (92 31:27)
- **ማዕዶቱ** ×1 — route contradiction: lookup draft 'the far shore' vs Charles candidate 'end' (new grade MEDIUM) — audits showed both directions occur (91 18:10)
- **ምትኪ** ×1 — route contradiction: lookup draft 'death' vs Charles candidate 'return' (new grade MEDIUM) — audits showed both directions occur (92 3:24)
- **ምክያዳ** ×1 — route contradiction: lookup draft 'threshing-floor' vs Charles candidate 'threshold' (new grade MEDIUM) — audits showed both directions occur (92 49:20)
- **ረድ** ×1 — route contradiction: lookup draft 'help, helper' vs Charles candidate 'go' (new grade MEDIUM) — audits showed both directions occur (92 44:6)
- **ርብዕ** ×1 — route contradiction: lookup draft 'fourth' vs Charles candidate 'four' (new grade MEDIUM) — audits showed both directions occur (92 29:16)
- **ርኢዮ** ×1 — route contradiction: lookup draft 'see!' vs Charles candidate 'showed' (new grade MEDIUM) — audits showed both directions occur (91 107:3)
- **ርኲሰ** ×1 — route contradiction: lookup draft 'impurity' vs Charles candidate '£heir' (new grade MEDIUM) — audits showed both directions occur (91 10:11)
- **ሰቡዓተ** ×1 — route contradiction: lookup draft 'seven' vs Charles candidate 'weeks' (new grade MEDIUM) — audits showed both directions occur (92 3:11)
- **ሲኦ** ×1 — route contradiction: lookup draft 'Sheol' vs Charles candidate 'open' (new grade MEDIUM) — audits showed both directions occur (91 56:8)
- **ስእለተኪ** ×1 — route contradiction: lookup draft 'supplication' vs Charles candidate 'petition' (new grade MEDIUM) — audits showed both directions occur (92 35:19)
- **ስእነ** ×1 — route contradiction: lookup draft 'he was unable' vs Charles candidate 'tortured' (new grade MEDIUM) — audits showed both directions occur (91 103:10)
- **ሶረ** ×1 — route contradiction: lookup draft 'bull' vs Charles candidate 'grow' (new grade MEDIUM) — audits showed both directions occur (91 85:9)
- **ቀትር** ×1 — route contradiction: lookup draft 'noon' vs Charles candidate 'mount' (new grade MEDIUM) — audits showed both directions occur (92 4:25)
- **በልያ** ×1 — route contradiction: lookup draft 'it grew old' vs Charles candidate 'leah' (new grade MEDIUM) — audits showed both directions occur (92 28:16)
- **በማእከል** ×1 — route contradiction: lookup draft 'in the midst of' vs Charles candidate 'portals' (new grade MEDIUM) — audits showed both directions occur (91 74:5)
- **በምድሩ** ×1 — route contradiction: lookup draft 'earth, land' vs Charles candidate 'country' (new grade MEDIUM) — audits showed both directions occur (92 17:17)
- **በአተ** ×1 — route contradiction: lookup draft 'by injustice' vs Charles candidate 'himself' (new grade MEDIUM) — audits showed both directions occur (92 45:15)
- **በኵርከ** ×1 — route contradiction: lookup draft 'firstborn of' vs Charles candidate 'first' (new grade MEDIUM) — audits showed both directions occur (92 26:27)
- **በዓሉ** ×1 — route contradiction: lookup draft 'safe, unharmed' vs Charles candidate 'day' (new grade MEDIUM) — audits showed both directions occur (92 49:9)
- **ተመከረ** ×1 — route contradiction: lookup draft 'they took counsel together' vs Charles candidate 'wherewith' (new grade MEDIUM) — audits showed both directions occur (92 19:8)
- **ታነብር** ×1 — route contradiction: lookup draft 'you remain (forever)' vs Charles candidate 'thank-offerings' (new grade MEDIUM) — audits showed both directions occur (92 21:8)
- **ታኤብስ** ×1 — route contradiction: lookup draft 'she sins, she transgresses' vs Charles candidate 'transgresseth' (new grade MEDIUM) — audits showed both directions occur (92 23:14)
- **ትሖር** ×1 — route contradiction: lookup draft 'you (m.) walk, go' vs Charles candidate 'approachest' (new grade MEDIUM) — audits showed both directions occur (92 21:16)
- **ትንሥኡ** ×1 — route contradiction: lookup draft 'they rose' vs Charles candidate 'raise' (new grade MEDIUM) — audits showed both directions occur (91 99:3)
- **ትንግሮሙ** ×1 — route contradiction: lookup draft 'tell' vs Charles candidate 'declare' (new grade MEDIUM) — audits showed both directions occur (92 49:22)
- **ትፈድዩ** ×1 — route contradiction: lookup draft 'you repay him' vs Charles candidate 'requite' (new grade MEDIUM) — audits showed both directions occur (91 95:5)
- **ኀድገ** ×1 — route contradiction: lookup draft 'he left, forsook' vs Charles candidate 'day' (new grade MEDIUM) — audits showed both directions occur (92 17:1)
- **ነዊኀ** ×1 — route contradiction: lookup draft 'long, high' vs Charles candidate 'seen' (new grade MEDIUM) — audits showed both directions occur (91 25:3)
- **ንባባ** ×1 — route contradiction: lookup draft 'words' vs Charles candidate 'hearken' (new grade MEDIUM) — audits showed both directions occur (92 17:6)
- **አስናነ** ×1 — route contradiction: lookup draft 'ornaments' vs Charles candidate 'teeth' (new grade MEDIUM) — audits showed both directions occur (91 46:4)
- **አኀሥሥ** ×1 — route contradiction: lookup draft 'I will bring low' vs Charles candidate 'sought' (new grade MEDIUM) — audits showed both directions occur (92 21:2)
- **አንጻሮ** ×1 — route contradiction: lookup draft 'facing (toward)' vs Charles candidate 'distance' (new grade MEDIUM) — audits showed both directions occur (92 17:10)
- **አንጽሓ** ×1 — route contradiction: lookup draft 'purification' vs Charles candidate 'cleanse' (new grade MEDIUM) — audits showed both directions occur (91 10:20)
- **አዕረጎ** ×1 — route contradiction: lookup draft 'and they lifted them up' vs Charles candidate 'carried' (new grade MEDIUM) — audits showed both directions occur (91 89:76)
- **ኢትሖሩ** ×1 — route contradiction: lookup draft 'do not walk' vs Charles candidate 'go' (new grade MEDIUM) — audits showed both directions occur (92 37:7)
- **ኢይመልእ** ×1 — route contradiction: lookup draft 'is not filled' vs Charles candidate 'full' (new grade MEDIUM) — audits showed both directions occur (91 53:1)
- **እወርስ** ×1 — route contradiction: lookup draft 'inheritance of' vs Charles candidate 'inherit' (new grade MEDIUM) — audits showed both directions occur (92 14:8)
- **እጒለ** ×1 — route contradiction: lookup draft 'mankind' vs Charles candidate 'eagles' (new grade MEDIUM) — audits showed both directions occur (91 96:2)
- **ከለዳዊያን** ×1 — route contradiction: lookup draft 'the Chaldeans' vs Charles candidate 'chaldees' (new grade MEDIUM) — audits showed both directions occur (92 11:8)
- **ከያደ** ×1 — route contradiction: lookup draft 'he treads' vs Charles candidate 'let' (new grade MEDIUM) — audits showed both directions occur (92 40:4)
- **ኩሎ** ×1 — route contradiction: lookup draft 'all' vs Charles candidate 'secrets' (new grade MEDIUM) — audits showed both directions occur (91 61:5)
- **ክሳደ** ×1 — route contradiction: lookup draft 'neck' vs Charles candidate 'fell' (new grade MEDIUM) — audits showed both directions occur (92 45:2)
- **ወለአሞን** ×1 — route contradiction: lookup draft 'amnion' vs Charles candidate 'ammon' (new grade MEDIUM) — audits showed both directions occur (92 38:6)
- **ወሥብሐ** ×1 — route contradiction: lookup draft 'and praise' vs Charles candidate 'place' (new grade MEDIUM) — audits showed both directions occur (92 49:20)
- **ወርኢክዋ** ×1 — route contradiction: lookup draft 'and see!' vs Charles candidate 'saw' (new grade MEDIUM) — audits showed both directions occur (91 67:5)
- **ወሰሉም** ×1 — route contradiction: lookup draft 'and peace' vs Charles candidate 'shallum' (new grade MEDIUM) — audits showed both directions occur (92 44:30)
- **ወስርየተ** ×1 — route contradiction: lookup draft 'forgiveness' vs Charles candidate 'life' (new grade MEDIUM) — audits showed both directions occur (92 33:15)
- **ወበመዛግብተ** ×1 — route contradiction: lookup draft 'treasuries of' vs Charles candidate 'chambers' (new grade MEDIUM) — audits showed both directions occur (91 60:12)
- **ወበስሙ** ×1 — route contradiction: lookup draft 'name' vs Charles candidate 'name' (new grade MEDIUM) — audits showed both directions occur (91 50:3)
- **ወባቱኤል** ×1 — route contradiction: lookup draft 'Bethuel' vs Charles candidate 'daughter' (new grade MEDIUM) — audits showed both directions occur (92 19:10)
- **ወታከብሮ** ×1 — route contradiction: lookup draft 'and she honors (it)' vs Charles candidate 'honoured' (new grade MEDIUM) — audits showed both directions occur (92 36:23)
- **ወኀሠሣ** ×1 — route contradiction: lookup draft 'he sought' vs Charles candidate 'returned' (new grade MEDIUM) — audits showed both directions occur (92 33:7)
- **ወነቢራ** ×1 — route contradiction: lookup draft 'and sitting, and seated' vs Charles candidate 'sat' (new grade MEDIUM) — audits showed both directions occur (92 17:10)
- **ወነገሠ** ×1 — route contradiction: lookup draft 'he reigned' vs Charles candidate "ra'ab6th" (new grade MEDIUM) — audits showed both directions occur (92 38:21)
- **ወንምልኣ** ×1 — route contradiction: lookup draft 'fullness of (hand/house)' vs Charles candidate 'replenish' (new grade MEDIUM) — audits showed both directions occur (92 10:4)
- **ወአራን** ×1 — route contradiction: lookup draft 'and Aaron' vs Charles candidate 'haran' (new grade MEDIUM) — audits showed both directions occur (92 12:10)
- **ወአከዮ** ×1 — route contradiction: lookup draft 'to provoke, incite' vs Charles candidate 'grieved' (new grade HIGH) — audits showed both directions occur (92 13:18)
- **ወኢትብልዕዋ** ×1 — route contradiction: lookup draft 'you eat' vs Charles candidate 'suffer' (new grade MEDIUM) — audits showed both directions occur (92 7:32)
- **ወኢያብኡ** ×1 — route contradiction: lookup draft 'and he does not bring in (an offering)' vs Charles candidate 'take' (new grade MEDIUM) — audits showed both directions occur (92 2:30)
- **ወኢይነውሙ** ×1 — route contradiction: lookup draft 'and he does not sleep' vs Charles candidate 'understand' (new grade MEDIUM) — audits showed both directions occur (91 82:3)
- **ወእሙነ** ×1 — route contradiction: lookup draft 'faithful of' vs Charles candidate 'see' (new grade MEDIUM) — audits showed both directions occur (91 100:6)
- **ወእከያተ** ×1 — route contradiction: lookup draft 'evil' vs Charles candidate 'met' (new grade MEDIUM) — audits showed both directions occur (91 103:9)
- **ወዕፅው** ×1 — route contradiction: lookup draft 'trees' vs Charles candidate 'behind' (new grade MEDIUM) — audits showed both directions occur (92 48:15)
- **ወዘበጣ** ×1 — route contradiction: lookup draft 'and he struck' vs Charles candidate 'smote' (new grade MEDIUM) — audits showed both directions occur (91 90:18)
- **ወዘይክዑ** ×1 — route contradiction: lookup draft 'who sheds, pours out' vs Charles candidate 'sheddeth' (new grade MEDIUM) — audits showed both directions occur (92 7:29)
- **ወዜነውዎ** ×1 — route contradiction: lookup draft 'tell' vs Charles candidate 'announced' (new grade MEDIUM) — audits showed both directions occur (92 34:5)
- **ወየዐውይዉ** ×1 — route contradiction: lookup draft 'they cry out' vs Charles candidate 'lament' (new grade MEDIUM) — audits showed both directions occur (91 89:53)
- **ወያስምዑ** ×1 — route contradiction: lookup draft 'they hearken, they hear' vs Charles candidate 'testify' (new grade MEDIUM) — audits showed both directions occur (91 105:1)
- **ወይሠረዉ** ×1 — route contradiction: lookup draft 'be rooted out' vs Charles candidate 'festival' (new grade MEDIUM) — audits showed both directions occur (92 49:9)
- **ወይሬዒ** ×1 — route contradiction: lookup draft 'and he sees' vs Charles candidate 'pastured' (new grade MEDIUM) — audits showed both directions occur (92 29:14)
- **ወይሰምዕዎ** ×1 — route contradiction: lookup draft 'they call them' vs Charles candidate 'hearkened' (new grade MEDIUM) — audits showed both directions occur (91 43:1)
- **ወይቀይሕ** ×1 — route contradiction: lookup draft 'red' vs Charles candidate 'redder' (new grade MEDIUM) — audits showed both directions occur (91 106:10)
- **ወይንበሩ** ×1 — route contradiction: lookup draft 'they placed, they set' vs Charles candidate 'dwell' (new grade MEDIUM) — audits showed both directions occur (92 16:30)
- **ወይዜምሩ** ×1 — route contradiction: lookup draft 'to be fruitful' vs Charles candidate 'celebrate' (new grade MEDIUM) — audits showed both directions occur (91 48:5)
- **ወይጥብሑ** ×1 — route contradiction: lookup draft 'and they slaughter' vs Charles candidate 'slay' (new grade MEDIUM) — audits showed both directions occur (92 49:19)
- **ወይጼውዕ** ×1 — route contradiction: lookup draft 'call' vs Charles candidate 'summon' (new grade MEDIUM) — audits showed both directions occur (91 61:10)
- **ወገሠጾ** ×1 — route contradiction: lookup draft 'and they instructed (brought up)' vs Charles candidate 'admonished' (new grade MEDIUM) — audits showed both directions occur (92 27:9)
- **ዓሣተ** ×1 — route contradiction: lookup draft 'fish' vs Charles candidate 'things' (new grade MEDIUM) — audits showed both directions occur (92 6:6)
- **ዓሣት** ×1 — route contradiction: lookup draft 'to the fishes' vs Charles candidate 'everything' (new grade MEDIUM) — audits showed both directions occur (92 2:11)
- **ዕሉት** ×1 — route contradiction: lookup draft 'safe, unharmed' vs Charles candidate 'arise' (new grade MEDIUM) — audits showed both directions occur (91 93:9)
- **ዕፁበ** ×1 — route contradiction: lookup draft 'hard, harsh' vs Charles candidate 'severe' (new grade MEDIUM) — audits showed both directions occur (91 68:2)
- **ዘትቤለከ** ×1 — route contradiction: lookup draft 'you said to me' vs Charles candidate 'sarah' (new grade MEDIUM) — audits showed both directions occur (92 17:6)
- **ዘአርአዩኒ** ×1 — route contradiction: lookup draft 'showed' vs Charles candidate '■"which"1' (new grade MEDIUM) — audits showed both directions occur (91 1:2)
- **ዘይርዕዮሙ** ×1 — route contradiction: lookup draft 'he showed' vs Charles candidate 'pastured' (new grade MEDIUM) — audits showed both directions occur (91 90:3)
- **የኅድር** ×1 — route contradiction: lookup draft 'dwells, abides' vs Charles candidate 'beginning' (new grade MEDIUM) — audits showed both directions occur (91 41:4)
- **የዓውይዉ** ×1 — route contradiction: lookup draft 'they cry out' vs Charles candidate 'live' (new grade MEDIUM) — audits showed both directions occur (91 86:2)
- **የዓውዳ** ×1 — route contradiction: lookup draft 'it encompasses, it goes around' vs Charles candidate 'began' (new grade MEDIUM) — audits showed both directions occur (91 14:9)
- **ያርእዮሙ** ×1 — route contradiction: lookup draft 'pastures' vs Charles candidate 'show' (new grade MEDIUM) — audits showed both directions occur (91 69:14)
- **ያስምዑ** ×1 — route contradiction: lookup draft 'they hear' vs Charles candidate 'testify' (new grade MEDIUM) — audits showed both directions occur (91 89:53)
- **ያክብሮሙ** ×1 — route contradiction: lookup draft 'he honors them' vs Charles candidate 'honour' (new grade MEDIUM) — audits showed both directions occur (92 35:1)
- **ያወድቅ** ×1 — route contradiction: lookup draft 'he casts down' vs Charles candidate 'judgement' (new grade MEDIUM) — audits showed both directions occur (91 99:15)
- **ይሕየው** ×1 — route contradiction: lookup draft 'they live' vs Charles candidate 'o' (new grade MEDIUM) — audits showed both directions occur (92 15:18)
- **ይመርሆሙ** ×1 — route contradiction: lookup draft 'their guide' vs Charles candidate 'leader' (new grade MEDIUM) — audits showed both directions occur (91 89:22)
- **ይሠሮ** ×1 — route contradiction: lookup draft 'they root out' vs Charles candidate 'rooted' (new grade MEDIUM) — audits showed both directions occur (92 24:33)
- **ይሥራዕ** ×1 — route contradiction: lookup draft 'is ordained' vs Charles candidate 'let' (new grade MEDIUM) — audits showed both directions occur (92 40:4)
- **ይቀርባ** ×1 — route contradiction: lookup draft 'draw near, be near' vs Charles candidate 'reach' (new grade MEDIUM) — audits showed both directions occur (92 9:13)
- **ይትሜጠው** ×1 — route contradiction: lookup draft 'they accept' vs Charles candidate 'number' (new grade MEDIUM) — audits showed both directions occur (91 89:68)
- **ይትረኀው** ×1 — route contradiction: lookup draft 'opened' vs Charles candidate 'thereof' (new grade MEDIUM) — audits showed both directions occur (92 3:19)
- **ይትኃጐል** ×1 — route contradiction: lookup draft 'he perishes' vs Charles candidate 'till' (new grade MEDIUM) — audits showed both directions occur (91 22:7)
- **ይነውሙ** ×1 — route contradiction: lookup draft 'she sleeps' vs Charles candidate 'though' (new grade MEDIUM) — audits showed both directions occur (91 100:5)
- **ይነውኁ** ×1 — route contradiction: lookup draft 'lengthens, becomes long' vs Charles candidate 'seven' (new grade MEDIUM) — audits showed both directions occur (91 77:4)
- **ይንፍሑ** ×1 — route contradiction: lookup draft 'they spread out, expand' vs Charles candidate 'blow' (new grade MEDIUM) — audits showed both directions occur (91 41:3)
- **ይከሥቱ** ×1 — route contradiction: lookup draft 'he reveals, uncovers' vs Charles candidate 'all' (new grade MEDIUM) — audits showed both directions occur (91 61:5)
- **ይወልዳ** ×1 — route contradiction: lookup draft 'they beget' vs Charles candidate 'themselves' (new grade MEDIUM) — audits showed both directions occur (92 28:28)
- **ይዕርጉ** ×1 — route contradiction: lookup draft 'ascends' vs Charles candidate 'cover' (new grade MEDIUM) — audits showed both directions occur (91 86:4)
- **ይፌውስ** ×1 — route contradiction: lookup draft 'he heals' vs Charles candidate 'time' (new grade MEDIUM) — audits showed both directions occur (92 23:30)
- **ደሰያተ** ×1 — route contradiction: lookup draft 'islands' vs Charles candidate 'seven' (new grade MEDIUM) — audits showed both directions occur (91 77:8)
- **ድኅሬከ** ×1 — route contradiction: lookup draft 'after, behind' vs Charles candidate 'pursue' (new grade MEDIUM) — audits showed both directions occur (92 48:12)
- **ጽራሐ** ×1 — route contradiction: lookup draft 'tower of' vs Charles candidate 'crying' (new grade MEDIUM) — audits showed both directions occur (91 89:38)
- **ፈጸሙ** ×1 — route contradiction: lookup draft 'he completed' vs Charles candidate 'ceased' (new grade MEDIUM) — audits showed both directions occur (91 81:10)
- **ፍቱሐተ** ×1 — route contradiction: lookup draft 'judgments' vs Charles candidate 'open' (new grade MEDIUM) — audits showed both directions occur (91 34:2)

### Guard flags on the draft (42)

- **ኢዮቤልዉ** ×47 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 3:34; 92 4:1; 92 4:2 (+42 more))
- **በሠርቀ** ×9 — guard flags on the draft: neighbour ወርኅ glossed 'moon, month' carries draft stem (92 6:25; 92 7:2; 92 12:16 (+6 more))
- **ለኅሩይ** ×4 — guard flags on the draft: neighbour ይባርኮ glossed 'he blesses' carries Charles stem (91 40:5; 91 52:6; 91 61:8 (+1 more))
- **ኮንኩ** ×4 — guard flags on the draft: neighbour እባርኮ glossed 'I bless' carries Charles stem (91 12:3; 91 32:2; 91 83:3 (+1 more))
- **አእላፈ** ×3 — guard flags on the draft: neighbour አእላፋት glossed 'thousands' carries Charles stem (91 40:1; 91 60:1; 91 71:8)
- **ወስቡሕ** ×3 — guard flags on the draft: neighbour ለክቡር glossed 'the Glorious One' carries draft stem (91 9:4; 91 14:21)
- **ወበዕሥራ** ×3 — guard flags on the draft: deep strip (ወ+በ+) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 4:33; 92 7:20; 92 8:1)
- **ወየኀድሩ** ×3 — guard flags on the draft: neighbour ይነብሩ glossed 'they dwell' carries draft stem (91 46:7; 91 61:4; 91 66:1)
- **መብረቀ** ×2 — guard flags on the draft: neighbour መብረቅ glossed 'lightning' carries draft stem (91 43:2; 91 44:1)
- **ሠርቁ** ×2 — guard flags on the draft: neighbour ለወርኅ glossed 'moon, month' carries draft stem (92 6:1; 92 33:1)
- **ኢዮቤሌው** ×2 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 25:1; 92 45:11)
- **ወይርአዩ** ×2 — guard flags on the draft: neighbour ወርኢኩ glossed 'and I saw' carries Charles stem (91 89:28; 91 90:6)
- **ለሰብዓቱ** ×1 — guard flags on the draft: neighbour ዓመት glossed 'year' carries Charles stem (92 3:17)
- **ለአንስቲያየ** ×1 — guard flags on the draft: deep strip (ለ++የ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 25:8)
- **ለዕለታት** ×1 — guard flags on the draft: neighbour ወዕለቶ glossed 'day' carries draft stem (92 49:22)
- **ምልአ** ×1 — guard flags on the draft: neighbour እድ glossed 'hand' carries draft stem (92 44:4)
- **ምሥዋዓቲከ** ×1 — guard flags on the draft: deep strip (+ከ+ቲ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 21:11)
- **ምስዋዓቲከ** ×1 — guard flags on the draft: deep strip (+ከ+ቲ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 21:11)
- **አእላፍት** ×1 — guard flags on the draft: neighbour ወትእልፊተ glossed 'ten thousands / myriads' carries draft stem (91 40:1)
- **ኢረከብነ** ×1 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (91 103:10)
- **ኢትረዱ** ×1 — guard flags on the draft: neighbour ግብኡ glossed 'return, go back' carries draft stem | ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 11:19)
- **ኢኮንኩ** ×1 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 33:7)
- **ኢዮቤለው** ×1 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 24:21)
- **ኢዮቤል** ×1 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 2:30)
- **ወለሀቅ** ×1 — guard flags on the draft: deep strip (ወ+ለ+) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 25:20)
- **ወለይኩን** ×1 — guard flags on the draft: neighbour ለይኩን glossed 'let (it) be' carries draft stem (92 9:15)
- **ወነግሀ** ×1 — guard flags on the draft: neighbour በጽባሕ glossed 'morning' carries draft stem (92 43:2)
- **ወአንስቲያሁ** ×1 — guard flags on the draft: deep strip (ወ++ሁ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 29:18)
- **ወአንስቲያሆሙኒ** ×1 — guard flags on the draft: deep strip (ወ++ኒ+ሆሙ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (91 19:2)
- **ወአጸንዖ** ×1 — guard flags on the draft: deep strip (ወ+አ~) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (91 67:2)
- **ወኢይተርፍ** ×1 — guard flags on the draft: ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 7:29)
- **ወኢይጸሐፍ** ×1 — guard flags on the draft: deep strip (ወ+ኢ+ይ~) to reach the lexicon base — false-locus risk, verse audit must confirm the parse | ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (91 104:7)
- **ወኢደደክ** ×1 — guard flags on the draft: deep strip (ወ+ኢ+) to reach the lexicon base — false-locus risk, verse audit must confirm the parse | ኢ- negation in the parse — draft wording carries no negation; verse audit must check polarity (92 8:30)
- **ወየሐይዉ** ×1 — guard flags on the draft: neighbour ሕያዋን glossed 'living ones' carries draft stem (91 103:3)
- **ወይላሕዉ** ×1 — guard flags on the draft: deep strip (ወ+ይ~+ዉ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 34:13)
- **ወይላሕዋ** ×1 — guard flags on the draft: deep strip (ወ+ይ~+ዋ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 36:24)
- **ወፍናወ** ×1 — guard flags on the draft: neighbour ፍናዊከ glossed 'your ways' carries Charles stem (92 22:12)
- **ዐጢነ** ×1 — guard flags on the draft: neighbour ዕጣን glossed 'incense' carries draft stem (92 50:10)
- **ዘሰረቀት** ×1 — guard flags on the draft: deep strip (ዘ++ት) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 31:2)
- **ዘእምዕሥራ** ×1 — guard flags on the draft: deep strip (ዘ+እም+) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 49:17)
- **የዐውዶ** ×1 — guard flags on the draft: neighbour ወበዐውዱ glossed 'around' carries draft stem (91 48:1)
- **ይቅትለኒ** ×1 — guard flags on the draft: deep strip (ይ~+ኒ) to reach the lexicon base — false-locus risk, verse audit must confirm the parse (92 27:4)

### Polar-rule block (ኢ- negation) (16)

- **ኢይሬእዩ** ×3 — segmentation ኢይሬእዩ = (ኢ+) + ይሬእዩ 'they see' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 62:13; 91 102:8; 91 103:14)
- **ወኢይሬእዩ** ×2 — segmentation ወኢይሬእዩ = (ወ+ኢ+) + ይሬእዩ 'they see' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 67:13; 91 89:74)
- **ወኢይከውነክሙ** ×2 — segmentation ወኢይከውነክሙ = (ወ+ኢ+) + ይከውነክሙ 'it will be for you (pl.)' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 5:5; 91 14:4)
- **ዘኢተከስበ** ×2 — segmentation ዘኢተከስበ = (ዘ+ኢ+) + ተከስበ 'circumcised' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 15:14; 92 15:26)
- **ኢትፍርህዎ** ×1 — segmentation ኢትፍርህዎ = (ኢ+ት~) + ፍርህዎ 'fear of (the Lord)' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 103:4)
- **ኢያብአ** ×1 — segmentation ኢያብአ = (ኢ+) + ያብዕ 'that he pay in' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 49:9)
- **ኢይምሕሮሙ** ×1 — segmentation ኢይምሕሮሙ = (ኢ+) + ይምሕሮሙ 'he had mercy on them' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 50:5)
- **ኢይንሥኡ** ×1 — segmentation ኢይንሥኡ = (ኢ+) + ይንሥኡ 'they take up' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 30:11)
- **ወኢትኅድጉ** ×1 — segmentation ወኢትኅድጉ = (ወ+ኢ+ት~) + ኅድጉ 'forsake!, leave!' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 104:4)
- **ወኢነጽሮቶ** ×1 — segmentation ወኢነጽሮቶ = (ወ+ኢ++ቶ) + ነጽሮ 'looking, seeing' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 89:31)
- **ወኢአደመቶ** ×1 — segmentation ወኢአደመቶ = (ወ+ኢ+አ~+ቶ) + ደመ 'blood of' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 10:35)
- **ወኢየኀልቁ** ×1 — segmentation ወኢየኀልቁ = (ወ+ኢ+) + የሐልቁ 'they perish' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 53:2)
- **ወኢያነሥኡ** ×1 — segmentation ወኢያነሥኡ = (ወ+ኢ++ኡ) + ያነሥ 'he raises up' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (91 13:5)
- **ወኢይብልዕዎ** ×1 — segmentation ወኢይብልዕዎ = (ወ+ኢ+) + ይብልዕዎ 'eat' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 49:13)
- **ወኢይትበሀል** ×1 — segmentation ወኢይትበሀል = (ወ+ኢ+) + ይትበሀል 'it is/will be said' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 21:10)
- **ወኢይኅድግዋ** ×1 — segmentation ወኢይኅድግዋ = (ወ+ኢ+ይ~+ዋ) + ኅድግ 'forsake!, leave!' blocked by the polar rule: parse carries ኢ- negation, base gloss carries none (92 2:29)

### Deep segmentation — false-locus risk (12)

- **ወኦፍኒን** ×2 — deep segmentation ወኦፍኒን = (ወ++ን+ኒ) + አፍ 'mouth' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (91 61:10; 91 71:6)
- **ለግብጻዊያን** ×1 — deep segmentation ለግብጻዊያን = (ለ++ን+ያ) + ግብጻዊ 'the Egyptian' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 48:3)
- **አንጸራቲሆሙ** ×1 — deep segmentation አንጸራቲሆሙ = (አ+ን~+ሆሙ+ቲ) + ፀራ 'enemy' at 4 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 14:11)
- **እምአእዋም** ×1 — deep segmentation እምአእዋም = (እም++ም+ዋ) + አእ 'old women' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 11:13)
- **ወለብልዐት** ×1 — deep segmentation ወለብልዐት = (ወ+ለ++ት) + ብልዓ 'eaten' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 23:22)
- **ወለአሱርኒ** ×1 — deep segmentation ወለአሱርኒ = (ወ+ለ++ኒ) + አሱር 'Asshur' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 9:3)
- **ወበአእማት** ×1 — deep segmentation ወበአእማት = (ወ+በ+አ~+ት) + እማ 'its mother' at 4 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 13:14)
- **ወአእማቲክሙ** ×1 — deep segmentation ወአእማቲክሙ = (ወ+አ~+ክሙ+ቲ) + እማ 'its mother' at 4 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 50:7)
- **ወኡርያን** ×1 — deep segmentation ወኡርያን = (ወ++ን+ያ) + ኡር 'Ur' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (91 9:1)
- **ወዘበምሕረትየ** ×1 — deep segmentation ወዘበምሕረትየ = (ወ+ዘ++የ) + በምሕረት 'mercy, compassion' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 22:28)
- **ወይትክልክሙ** ×1 — deep segmentation ወይትክልክሙ = (ወ+ይ~+ክሙ) + ትክል 'you can, you are able' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 36:6)
- **ዘአባእነ** ×1 — deep segmentation ዘአባእነ = (ዘ+አ~+ነ) + ባእ 'go in / enter' at 3 strip ops — false-locus risk (cf. ለአብድንት audit catch) (92 5:23)

### Segmentation tie — rival bases (6)

- **በዓመተ** ×2 — segmentation tie at 1 ops: አመተ 'handmaid' (በ+); ዓመተ 'year of' (በ+) — rival bases, no unique parse (91 18:16; 92 44:29)
- **ወሀለውከ** ×2 — segmentation tie at 1 ops: አለውከ 'it resounded, echoed' (ወ+); ዐለውከ 'you transgressed' (ወ+); ዓለውከ 'you transgressed' (ወ+) — rival bases, no unique parse (92 47:10; 92 48:6)
- **ሀበንዮ** ×1 — segmentation tie at 2 ops: ሀበ 'where' (+ዮ+ን); አበ 'father' (+ዮ+ን) — rival bases, no unique parse (92 42:18)
- **አርኢክሙ** ×1 — segmentation tie at 1 ops: ርኢክሙ 'you (pl.) saw, you have seen' (አ~); አርኢ 'I show' (+ክሙ) — rival bases, no unique parse (91 91:1)
- **ወሐዊርየ** ×1 — segmentation tie at 1 ops: ወሐዊር 'and the procession (going before)' (+የ); ሐዊርየ 'went' (ወ+) — rival bases, no unique parse (91 13:7)
- **ወዓመተ** ×1 — segmentation tie at 1 ops: አመተ 'handmaid' (ወ+); ወአመ 'and when' ([cst]); ወኦመ 'trees' ([cst]); ዓመተ 'year of' (ወ+) — rival bases, no unique parse (92 48:1)

### Ambiguous fold — neutralised (6)

- **ለለዓመት** ×1 — fold-ambiguous locus neutralised: base ዓመት (ለ+ለ+) = Dillmann n6940 ዓመት 'year'; መዓትየ 'my year' vs rival ለአመ 'until when' (n148) (91 5:2)
- **ለአብኦ** ×1 — fold-ambiguous locus neutralised: base አብ (ለ++ኦ) = Dillmann n5601,5606 አብ 'father'; አብ 'father' vs rival አብአ 'he brought in' (n4055); አብአ 'he brought in' (n5644) (92 49:9)
- **ወለአብኦ** ×1 — fold-ambiguous locus neutralised: base አብ (ወ+ለ++ኦ) = Dillmann n5601,5606 አብ 'father'; አብ 'father' vs rival አብአ 'he brought in' (n4055); አብአ 'he brought in' (n5644) (92 50:10)
- **ወለዓመት** ×1 — fold-ambiguous locus neutralised: base ዓመት (ወ+ለ+) = Dillmann n6940 ዓመት 'year'; መዓትየ 'my year' vs rival ለአመ 'until when' (n148) (91 82:11)
- **ወአበየ** ×1 — fold-ambiguous locus neutralised: base አበየ (ወ+) = Dillmann n5647 ዓበየ 'he refused, he was unwilling'; ዕበየ 'greatness of' vs rival ወሀበ 'he gave' (n6398) (92 42:1)
- **ወአግብኦ** ×1 — fold-ambiguous locus neutralised: base ግብ (ወ+አ~+ኦ) = Dillmann n8417,8450 ግብ 'pit'; ግብ 'pit' vs rival አግብአ 'he brought back' (n8456) (92 43:2)

### Ambiguous homograph — neutralised (3)

- **በመንበረ** ×3 — homograph entries n4931,5194 at base መንበረ (በ+) with disjoint headword senses: መንበር 'wonderful, marvellous'; መንግሥት 'kingdom'; መነብርት 'thrones'; መንበርከ 'your throne' (91 45:3; 91 47:3; 91 55:4)
- **ወመንበረ** ×2 — homograph entries n4931,5194 at base መንበረ (ወ+) with disjoint headword senses: መንበር 'wonderful, marvellous'; መንግሥት 'kingdom'; መነብርት 'thrones'; መንበርከ 'your throne' (91 9:4; 91 74:17)
- **ወይነፍሱ** ×1 — homograph entries n5320,5324 at base ነፍሱ (ወ+ይ~) with disjoint headword senses: ነፍሰ 'breath (of life)'; ነፍስ 'soul'; በነፍሰ 'with the breath of'; ለነፍሱ 'to his soul' (91 76:1)


## Residue remaining

3,170 examined forms still carry no candidate: 2,270 with no lookup
hit at all, 485 with a Dillmann entry but no bridge, 341 Latin-only,
74 paradigm-split — hapax-heavy, exactly the population the sweep
predicted would wait on cascade, segmentation research, or Leslau.
They are joined by the 258 pull-outs (which need verse-level audit or
a ruling, not more lookup) and stand outside the 40 held forms and
the 26 in-layer unresolved forms that occur in 91/92. Nothing in this
round was guessed; every candidate carries its route and evidence in
the CSV.

## Files

- `residue_round_candidates.csv` (this workdir) — every examined form:
  proposed gloss, grade, route, evidence, pull-out reason, Charles
  candidate/grade/events, agreement, fit, guard flags, example refs,
  and the form's 2026-12-22 sweep class.
- `residue_round_summary.json` — counts, movement, held list.
- `residue_round.py`, `charles_rerun.py`,
  `charles_rerun_candidates.csv` — the round's machinery and the
  re-run Charles ledger.
- Workdir: `~/workspace/proactivity/enoch-jubilees-residue-round-2026-12-23/`


---

## APPLY RECORD — 2026-12-23 (Kit ruling ~19:54 PT)

Kit ruled, verbatim: *"Rule in the 428 HIGHs + 342 blanket-class MEDIUMs, verse-audited first; hold the Charles MEDIUMs and pull-outs for my list"*. The 1,096 Charles MEDIUMs, the round's 258 pull-outs, and every held set (ኤዶም, the 33 forks, አመክሮ, the named holds) were left untouched, as ruled.

### Verse audit (precedes apply; audited-387 precedent)

The ruled set is 770 forms. **ወሲሳዮሙ** (segmentation HIGH) was excluded before the audit and treated as a pull-out, per this dossier's own spot-check catch (91 69:24 reads nominally, 'their food', not the inherited verbal gloss). The remaining **769 forms were audited verse-by-verse against every occurrence** in books 91/92 (Ge'ez sequence with glossed neighbours + Charles English), in 7 chunks; per-chunk records in `~/workspace/proactivity/enoch-jubilees-residue-apply-2026-12-23/` (`audit_context_*.md`, `audit_*.md`, `audit_verdicts_*.csv`).

| outcome | forms |
|---|---:|
| PASS as drafted | 487 |
| WORDING FIX (same sense, corrected wording) | 49 |
| PULL (stays unglossed) | 233 |
| **audited** | **769** |

Dominant pull patterns: wrong person/number asserted by the draft (largest class — plural forms glossed singular and vice versa, 1sg -ኩ glossed 2nd person, 3fs glossed masculine); neighbour/name migration (ወዝ 'sons' is the demonstrative; ባላ 'Balak' is Bilhah/Bela; ኑኃ 'Noah' is the common noun 'length'); dropped ኢ- negation; nominal↔verbal flips; the እኅት cluster glossed 'his brother' where every verse reads 'sister'.

### Applied — 536 forms

| grade | route | applied | pulled at audit |
|---|---|---:|---:|
| HIGH | one-edit spelling variant | 243 | 140 |
| HIGH | segmentation | 29 | 12 |
| HIGH | Charles unique-remainder | 2 | 1 |
| MEDIUM | cascade paradigm | 67 | 29 |
| MEDIUM | segmentation/one-edit | 127 | 40 |
| MEDIUM | segmentation | 61 | 10 |
| MEDIUM | cascade lexicon | 7 | 1 |
| **total** | | **536** | **233** |

Route tag `residue-round-2026-12-23`, bucket A, one transaction. Backup: `backups/bible_v2.db.bak-pre-residue-round-20261224040439`. Dry-run on a workspace copy passed first. Per-row absence assertions: 536 inserted, 0 skipped.

**Process disclosure:** the apply process was killed (SIGTERM) after its live commit but before its read-back output survived; the state was then established from the live DB itself and the full verification re-run post-hoc (`verify_and_record.py` in the apply dir): gates **foreign_key_check exactly 176,042**, **quick_check ok**, read-back **536/536 byte-exact** (gloss, route, proper_name, tokens, bucket, gloss_lang, gloss_brief), spot-reads across routes (ኲሎሙ 'all of them'; ወይመጽእ 'he comes'; ወአምኖ 'believed'; ወአስተብቍዐቶ 'besought'; ዘይነድድ 'that burns, flaming' — a wording fix). Tracked gloss CSV regenerated: 13,769 rows, matching the live table.

### Layer totals after apply (counted from source)

**13769 rows; 13322 glossed forms / 32124 tokens; unresolved 447** (Meqabyan residue unchanged). Before: 13,233 rows / 12,786 glossed forms / 30,779 tokens. Net: +536 forms, +1,345 tokens. ወሲሳዮሙ verified absent from the layer (0 rows).

### Wording fixes (49) — sense kept, wording corrected at audit

- **ርኢከ** [HIGH | segmentation] — 'see!' → 'you (m.) have seen' — Sense (see) is right but 'see!' is the imperative; every occurrence is the 2ms perfect: 91 83:7 'a terrible thing hast thou seen', 92 31:10 'thou hast truly seen', 92 32:24 'as thou hast seen and read'.
- **ወልህቀት** [HIGH | segmentation] — 'he grew up' → 'it grew, increased' — Sense (grow) is right but 'he' is the wrong subject form: at 92 5:2 the -ት form has ዐመፃ 'lawlessness' as subject — Charles 'lawlessness increased on the earth'.
- **ወአርኢ** [HIGH | segmentation] — 'I show' → 'show!' — Sense (show) is right but the person is wrong: at 91 81:5 the holy ones command Enoch — Charles 'show to all thy children' — an imperative, not 'I show'.
- **ሐኒጸ** [HIGH | segmentation/one-edit] — 'he built' → 'to build, building' — Sense (build) is right but the finite 'he built' is wrong: at 92 10:24 the plural subject ceases — Charles 'they ceased then to build the city and the tower' — the form is the infinitive after 'ceased'.
- **መጻእከ** [HIGH | segmentation/one-edit] — 'I came' → 'you (m.) came' — Sense (come) is right but the person is reversed: መጻእከ carries the 2ms suffix -ከ — 91 106:8 'wherefore hast thou come to me', 92 31:28 'thou hast come on my account' — not 'I came'.
- **ሞገስ** [HIGH | segmentation/one-edit] — 'he was gracious' → 'delightful, pleasing' — Sense family (grace/favour) is right but the finite 'he was gracious' is wrong: at 91 24:5 the form is attributive of the tree's blooms — Charles 'its blooms very delightful in appearance'.
- **ሠላስ** [HIGH | segmentation/one-edit] — 'three (days)' → 'three' — The numeral is right but '(days)' is imported from the base gloss: at 92 7:17 the counted noun is cities — Charles 'these three cities are near Mount Lubar'.
- **ርግመት** [HIGH | segmentation/one-edit] — 'accursed' → 'curse' — Sense is right but the category is wrong: at 91 5:7 ርግመት is the noun in 'there shall be a curse for you' (cf. the parallel verse structure at 91 5:6-7), not the adjective 'accursed'.
- **ስእንኩ** [HIGH | segmentation/one-edit] — 'your being unable' → 'my being unable' — Sense is right but the person is reversed: at 91 39:14 Enoch speaks of himself — Charles 'my face was changed, for I could no longer behold' — the suffix is 1st person, not 'your'.
- **ብሩሃነ** [HIGH | segmentation/one-edit] — 'light of' → 'lights, luminaries' — 91 17:3 — form is plural and Charles renders 'the places of the luminaries'; singular construct 'light of' understates the plural form in its only occurrence
- **ትነጽሕ** [HIGH | segmentation/one-edit] — 'being cleansed' → 'will be cleansed' — 92 7:33 — finite verb, not a participle: 'only through the blood of him that shed it will the earth be purified'; proposed 'being cleansed' is a participial wording for a finite future passive
- **ኀዲገ** [HIGH | segmentation/one-edit] — 'he left, forsook' → 'to leave, part from' — 91 44:1 — infinitive after 'cannot': stars 'cannot part with their new form' (ኢይክሉ ኀዲገ ምስሌሆሙ); finite past 'he left, forsook' misstates the form's mood in its only occurrence
- **ኀጢአተ** [HIGH | segmentation/one-edit] — 'sin of' → 'sin' — Construct 'of' is imported: the form stands absolute in 91 45:5 'the sinners and evil-doers' (ይገብሩ ኀጢአተ 'commit sin'), 91 64:2 'committing sin', 92 16:8 'committed sin upon the earth', 92 33:20 'there is no greater sin'; bare 'sin' covers construct and absolute uses alike
- **አስማቱ** [HIGH | segmentation/one-edit] — 'and their names' → 'names of' — 91 78:1 — construct before ለፀሐይ: 'the names of the sun are the following'; proposed 'and their names' imports a conjunction and a possessive the bare form does not carry
- **እምዘመዳ** [HIGH | segmentation/one-edit] — 'kindred, family' → 'from his kindred' — 92 15:14 — 'that soul will be cut off from his people'; the እም- 'from' prefix is part of the token and the possessor is the cut-off soul's, neither carried by bare 'kindred, family'
- **ወለኲነኔ** [HIGH | segmentation/one-edit] — 'judgment' → 'and for judgement' — 91 67:8 — sense (punishment/judgement) is right, Charles 'but for the punishment of the spirit', but the bare gloss drops the ወለ- the form carries: ለኲነኔ መንፈስ is 'for the judgement of the spirit', parallel to ለፈውሰ 'for the healing' earlier in the verse
- **ወስቴቱ** [HIGH | segmentation/one-edit] — 'its interior, its midst' → 'and within it' — 92 49:21 — the locative sense is right but the nominal wording 'its interior, its midst' does not fit the syntax: Charles 'before His house where His name hath dwelt', and the candidate is the adverbial 'in it / therein' resuming that house, followed by 'and they will not go astray'
- **ወአንብር** [HIGH | segmentation/one-edit] — 'seat, cause to dwell' → 'and place' — 92 25:13 — same sense (አንበረ, cause to sit/set) but 'seat, cause to dwell' is a stem-note that does not fit the verse, where the object is a blessing in the speaker's mouth: Charles 'Bless him, Lord, and place in my mouth the blessing of righteousness, that I may bless him'
- **ወያፍቅር** [HIGH | segmentation/one-edit] — 'he loved' → 'and he should love' — 92 20:2 — the love sense is right but the past-tense wording 'he loved' does not fit: the verse is a command series, Charles 'he commanded them that they should observe the way of the Lord, that they should work righteousness and love each his neighbour' — jussive/subjunctive, not a past act
- **ወይመስል** [HIGH | segmentation/one-edit] — 'and it seems' → 'and it is like, resembles' — 91 32:4 — the likeness sense is right but 'and it seems' is the wrong register/force: the verse is a comparison of the tree's fruit, Charles (32:3-4) 'its fruit is like the clusters of the vine, very beautiful' — the form states resemblance, not seeming
- **ወይጽርሑ** [HIGH | segmentation/one-edit] — 'they cried out' → 'they cry out' — 91 90:6 — the crying sense and plural subject are right, but the past-tense wording 'they cried out' does not fit the imperfect form or the verse: Charles 'lambs were borne by those white sheep, and they began to open their eyes and to see and to cry to the sheep' — present/imperfect 'they cry out'
- **ዘይነድድ** [HIGH | segmentation/one-edit] — 'that kindles' → 'that burns, flaming' — 91 14:12, 14:17, 14:22, 54:6 etc.: Charles consistently 'flaming/burning fire' — the fire itself burns, it does not kindle something else; transitive 'kindles' is the wrong voice, same root sense
- **ዝወርኅ** [HIGH | segmentation/one-edit] — 'moon' → 'month' — 92 32:16: Charles 'the twenty-second day of this month' — ወርኅ here is the month sense, not 'moon'
- **ያአምርዎ** [HIGH | segmentation/one-edit] — 'his he knows' → 'who know him' — 92 40:9: Charles 'before all those who knew him' — sense (know + him) is right but proposed wording 'his he knows' is garbled and asserts the wrong construction
- **ይበቊሉ** [HIGH | segmentation/one-edit] — 'they bring forth, produce' → 'they sprout, grow' — 91 32:3: Charles 'trees ... growing there' — intransitive sprouting/growing of the trees, not transitive 'bring forth, produce'
- **ጌጋይ** [HIGH | segmentation/one-edit] — 'his former error' → 'error, wrong' — 91 81:4 'no day of judgement shall be found [against him]' and 92 11:5 'all manner of wrong and sin' — sense is error/wrong, but proposed imports a possessive and 'former' that the bare form does not carry
- **ጠዋያተ** [HIGH | segmentation/one-edit] — 'winding, twisting' → 'rough, jagged' — 91 10:5 and 91 54:5: Charles 'rough and jagged rocks' / 'cover their jaws with rough stones' in both — the rocks are rough/jagged, not 'winding, twisting'
- **ጸጓር** [HIGH | segmentation/one-edit] — 'hair' → 'hairy' — 92 26:8 'Esau my brother is hairy' and 92 26:18 'his hands were hairy as his brother Esau's' — predicative adjective 'hairy' in both, not the noun 'hair'
- **ፈትሖ** [HIGH | segmentation/one-edit] — 'loosing, resolving' → 'opening (it)' — 91 90:17: Charles 'till he opened that book' — the noun is the opening of the book; 'resolving' is not in the verse
- **መርዔትከ** [MEDIUM | cascade/lexicon/fold-headword/fold-twin-gloss] — 'pasture' → 'flock' — 92 26:6: Charles 'Go to thy flock and fetch me two good kids' — the referent is the flock (animals to fetch from), not pasture land
- **መርዔትየ** [MEDIUM | cascade/lexicon/fold-headword/fold-twin-gloss] — 'pasture' → 'flock' — 92 28:26: Charles 'pasture my flock for me again' — መርዔትየ is the object flock being pastured, not 'pasture' (land)
- **በአዝማን** [MEDIUM | cascade/paradigm] — 'and the seasons' → 'seasons' — 91 75:4; 91 75:5; 91 92:2; 91 108:13 — the form carries the preposition be- ('at/for the seasons/times'), not the conjunction 'and'; sense 'seasons' is right, the imported 'and' is not in the form
- **ተከሥታ** [MEDIUM | cascade/paradigm] — 'and it is revealed' → 'it is revealed' — 91 90:35 — Charles: 'the eyes of them all were opened'; the bare form has no conjunction, so the imported 'and' should be dropped; the reveal/open sense fits
- **አዝማን** [MEDIUM | cascade/paradigm] — 'and the seasons' → 'seasons' — 91 80:3 — Charles: 'in those times the fruits of the earth shall be backward'; the bare form has no conjunction, so 'and' is imported; sense 'seasons/times' fits
- **ወነየ** [MEDIUM | cascade/paradigm] — 'behold us' → 'behold' — 92 27:24 — Charles: 'And behold I shall be with thee'; the form is the interjection 'behold' and carries no 'us' object (that is the distinct form neyene)
- **ወዘመን** [MEDIUM | cascade/paradigm] — 'in the time of' → 'season' — 91 77:4 — Charles: 'days, seasons and years pass away'; the form is the noun in that list ('and season'), with no be- preposition, so 'in the time of' misstates it
- **ዘመን** [MEDIUM | cascade/paradigm] — 'in the time of' → 'time, season' — 91 79:2 — 'for every season'; 91 90:1 and 91 90:5 — 'until that [time]... completed their periods'; the bare noun is 'time/season', not the construct phrase 'in the time of' (that is bezemene)
- **ይሕመሙ** [MEDIUM | cascade/paradigm] — 'afflicted' → 'they afflict themselves' — 92 34:18 — Charles: 'they should afflict themselves on the tenth of the seventh month'; the form is the imperfect verb, not the adjective 'afflicted'
- **ወመሰረታቲሃ** [MEDIUM | segmentation] — 'foundation' → 'foundations' — 91 18:1 — form is plural መሰረታት + suffix (Charles 'the firm foundations of the earth'); proposed singular 'foundation' drops the plural the form carries
- **ወተሰፈዉ** [MEDIUM | segmentation] — 'hopeful' → 'hope' — 91 102:4 and 92 20:9 — form is the verb ተሰፍአ 'to hope' in both verses (Charles 102:4 'be hopeful ye', 20:9 'hope for His countenance'); adjectival 'hopeful' does not cover the verbal use at 20:9
- **ወይብልዕዎ** [MEDIUM | segmentation] — 'eat' → 'devour' — 91 90:2 — verb is በልዐ 'devour, swallow up'; Charles renders it 'devour' twice in this verse ('began to devour those sheep... to devour their flesh'); bare 'eat' is the wrong register/force
- **ዘርኢከ** [MEDIUM | segmentation] — 'see!' → 'which you saw' — 91 23:4; 25:3; 46:4; 52:4; 52:6 — in all five verses Charles has the relative past 'which thou hast seen'; form is ዘ- + ርኢከ 'you saw', not the imperative 'see!'
- **ግብጻዊያን** [MEDIUM | segmentation] — 'the Egyptian' → 'the Egyptians' — 92 48:3 — form is the gentilic plural ግብጻዊያን and Charles has 'the Egyptians' (twice); proposed singular 'the Egyptian' drops the plural
- **መቅደሰ** [MEDIUM | segmentation/one-edit] — 'his sanctuary' → 'sanctuary' — 92 32:22 — Charles 'do not make it an eternal sanctuary'; no possessive in the verse (and 92 1:29 is 'the sanctuary of the Lord', possessor expressed by the following noun); proposed 'his sanctuary' imports a possessive suffix the form does not carry here
- **ሰይፎ** [MEDIUM | segmentation/one-edit] — 'and the sword' → 'his sword' — 92 5:9 — Charles 'He sent His sword into their midst'; final -ኦ is the 3ms possessive suffix ('his sword'), not the conjunction — same at 91 88:2 'drew a sword' (his own sword, then gave it)
- **ትዝምዱ** [MEDIUM | segmentation/one-edit] — 'generations' → 'generation' — 92 7:39 — Charles 'whilst still living, the seventh in his generation'; form is singular ትዝምድ + suffix, proposed plural 'generations' asserts a number the form does not carry
- **ኵልያት** [MEDIUM | segmentation/one-edit] — 'and kidneys' → 'kidneys' — 92 21:8 — Charles: 'the liver thou shalt remove together with the kidneys'; the sense is right but the bare form carries no conjunction — it stands after ምስለ 'with', so the imported 'and' should be dropped
- **ወመጥባሕቱ** [MEDIUM | segmentation/one-edit] — 'with a sword' → 'and his sword' — 91 62:12 — Charles: 'the wrath of the Lord of Spirits resteth upon them, and His sword is drunk with their blood'; the form is the subject noun 'and his sword', not the prepositional phrase 'with a sword'
- **ዘይፈቅድ** [MEDIUM | segmentation/one-edit] — 'that he wants her, that he wishes her' → 'that he wishes, that he wants' — 92 36:11 — Charles: 'the judgment which will come upon the man who wisheth to injure his brother'; the wishing sense is right, but the bare form carries no feminine object — the 'her' is imported from the -da variant (ዘይፈቅዳ) and should be dropped

### Audit pulls (234) — stay unglossed, with reasons

- **ወሲሳዮሙ** [HIGH | segmentation] — proposed 'he fed them' — PULLED pre-audit per this dossier's spot-check: sole occurrence 91 69:24 reads nominally ('their food'), not the inherited verbal gloss.
- **ወዝ** [HIGH | charles] — proposed 'sons' — Fails every occurrence (92 44:11-17, 44:20, 44:28, 44:30): ወዝ is the demonstrative 'these' in ወዝ አስማቲሆሙ 'these are the names'; 'sons' belongs to the neighbouring ውሉደ, e.g. 92 44:11 Charles 'these are the names of the sons of Jacob'.
- **በበስሞሙ** [HIGH | segmentation] — proposed 'in his name' — Fails both occurrences: 91 60:12 'the divisions of the stars according to their names' and 91 72:1 'according to their names' — the suffix is plural -ሙ 'their', and the phrase is 'according to their names', not 'in his name'.
- **አርአይዋ** [HIGH | segmentation] — proposed 'image, likeness' — Fails 91 67:4: the form is verbal, 'who have shown' — Charles 'those angels who have shown unrighteousness in that burning valley'; the nominal 'image, likeness' does not fit the verse.
- **ወመርሆሙ** [HIGH | segmentation] — proposed 'their guide' — Fails 91 89:41: the form is verbal, in parallel with ወአግብኦሙ — Charles 'another sheep arose and led them and brought them all back'; the nominal 'their guide' leaves the clause without its verb.
- **ወረስያ** [HIGH | segmentation] — proposed 'he laid on him' — Fails 92 41:4: Judah tells Onan to go in to his brother's wife and perform the levirate duty toward her ('perform the duty of a husband's brother unto her'); 'he laid on him' has the wrong object and no counterpart in the verse.
- **ወትሬኢ** [HIGH | segmentation] — proposed 'you (m.) see' — Fails 92 35:7: there the subject is Jacob's mother — Charles 'she went in and out and saw' — a 3fs form, not 'you (m.)'; the gloss's 2ms person (right at 91 52:5 and 91 84:3) does not carry across every occurrence.
- **ወአውግርኒ** [HIGH | segmentation] — proposed 'and the valleys' — Fails 91 51:4: Charles 'the hills also shall skip like lambs' — አውግር is 'the hills' (so the glossed relative አውግር), not 'the valleys'.
- **ወኢያከ** [HIGH | segmentation] — proposed 'and he will not hasten' — Fails 92 44:28: it stands in the list of the sons of Dan — Charles 'Hushim and Samon and Asudi and Ijaka and Salomon' — a proper name, Ijaka, not the verb phrase 'and he will not hasten'.
- **ወእነብብ** [HIGH | segmentation] — proposed 'I speak' — Fails 91 13:7: Charles 'I read their petition till I fell asleep' — the verb here is 'read' (the petition), not 'I speak'.
- **ዘትክል** [HIGH | segmentation] — proposed 'you can, you are able' — Fails 91 61:12: the clause is relative, of the spirit of light — Charles 'every spirit of light who is able to bless and glorify' — 3rd person 'who is able', not 'you can'.
- **ዘይትቤቀሎ** [HIGH | segmentation] — proposed 'he avenges himself' — Fails 91 20:4: Raguel is the angel 'who takes vengeance on the world of the luminaries' — the -ሎ is the object ('on it/them'), not a reflexive; the form does not say 'he avenges himself'.
- **ያመጽኡ** [HIGH | segmentation] — proposed 'he will bring (to me)' — Fails both occurrences on number and goal: 91 53:1 'all who dwell on the earth and sea and islands shall bring to him gifts' and 91 61:3 'these shall bring the measures of the righteous' — plural subject 'they will bring', and the goal is 'to him' (ሎቱ), not '(to me)' and not singular 'he'.
- **ያነሥኡ** [HIGH | segmentation] — proposed 'he raises up' — Fails 91 60:6: plural subject — Charles 'for those who take His name in vain'; the form is 'they take up (his name)', not singular 'he raises up'.
- **ሀከክ** [HIGH | segmentation/one-edit] — proposed 'to provoke, incite' — Fails 92 36:10: the form is nominal in ዕለተ ሀከክ — Charles 'on the day of turbulence and execration and indignation' — 'tumult/turbulence', not the infinitive 'to provoke, incite'.
- **ለቡ** [HIGH | segmentation/one-edit] — proposed 'his heart' — Fails 91 89:61: the form is the imperative verb — Charles 'Observe and mark everything that the shepherds will do' — ለቡ ወርኢ 'observe! and see!', not the noun 'his heart'.
- **ለያልይ** [HIGH | segmentation/one-edit] — proposed 'myself' — Fails 92 25:2: the token closes the parallel 'every hour of the day and watch of the night' (ዕለት 'day' // ለያልይ 'night'); Charles has no first-person reflexive — 'myself' does not fit the verse.
- **ለገቢር** [HIGH | segmentation/one-edit] — proposed 'to the doer of' — Fails every occurrence: the form is the infinitive 'to make / for doing', not the agent noun 'doer' — 92 24:27 'he had sworn to them to make peace with them', 92 24:33 'to do unto him on the day of judgment', 92 31:26 'ready for the sacrifice to be made before the Lord', 92 37:5 'to make peace with him'.
- **ሐመረ** [HIGH | segmentation/one-edit] — proposed 'he had mercy' — Fails 91 32:4: the token is the tree in the simile — Charles 'that tree is in height like the fir' — a tree name, not the verb 'he had mercy'.
- **ሐሪሰ** [HIGH | segmentation/one-edit] — proposed 'woman who has given birth' — Fails 92 43:17: Charles 'there are still five years without harvest or fruit of trees or ploughing' — the form is 'ploughing' (ሐረሰ), not 'woman who has given birth'.
- **ሐዪወ** [HIGH | segmentation/one-edit] — proposed 'he lived' — Fails 92 10:17: the token is nominal, ሐይወ + suffix — Charles 'in his life on earth he excelled the children of men' — 'his life', not the verb 'he lived'.
- **ሐፍ** [HIGH | segmentation/one-edit] — proposed '), but it seems to be used only contemptuously' — Fails 91 82:16: the proposed text is a truncated Dillmann dictionary note, not a lexical gloss; in the verse the form is one of the signs of the days — Charles 'sweat and heat and calms' — i.e. 'sweat'.
- **ምርሖሙ** [HIGH | segmentation/one-edit] — proposed 'their guide' — Fails 92 37:11: the sons say to their father 'Go forth — lead them — else we shall slay thee' (Charles); the form is the imperative verb with object 'lead them', not the noun 'their guide'.
- **ምስካብ** [HIGH | segmentation/one-edit] — proposed 'his refuge' — Fails 92 33:4: Charles 'Reuben was lying with her in the bed' — ምስካብ is the bed (place of lying, ሰከበ), not 'his refuge', and it carries no 'his'.
- **ምኩረ** [HIGH | segmentation/one-edit] — proposed 'counsel' — Fails 92 21:13: of the altar woods — Charles 'such as have been tested as to their appearance' — the form belongs to መከረ 'test/try' ('tested'), not ምክረ 'counsel'.
- **ሞቅ** [HIGH | segmentation/one-edit] — proposed 'chain, fetter' — Fails both occurrences: 91 75:4 'from them is warmth diffused over the earth' and 91 76:7 'comes forth a hot wind' — the form is 'heat / hot', not 'chain, fetter'.
- **ሠጡ** [HIGH | segmentation/one-edit] — proposed 'He placed' — Fails 91 89:49: Charles's clause says the wild beasts 'had no longer any power among the sheep and robbed them no more of aught' — no 'he placed' sense appears in the verse for this token.
- **ራፋኤል** [HIGH | segmentation/one-edit] — proposed 'Raphael' — Fails 92 29:9: Charles 'they used to call the land of Gilead the land of the Rephaim, for it was the land of the Rephaim' — the form names the Rephaim people, not the angel Raphael; the name identity is not supported.
- **ሰቡዕ** [HIGH | segmentation/one-edit] — proposed 'man' — Fails every occurrence: ሰቡዕ + መዋዕል/ዕለት is 'week / seven (days)' — 92 3:10 'according to the first week of days', 92 18:18 'according to the seven days', 92 28:9 'the seven days of the feast of Leah had passed', 92 49:22 'during those seven days of joy' — never 'man' (that is ሰብእ, a neighbouring token).
- **ሰከበ** [HIGH | segmentation/one-edit] — proposed 'they lay down' — Fails every occurrence on number: the subject is singular throughout — 91 89:37 'this sheep fell asleep', 92 16:8 'the man lay with his daughters', 92 33:8 'he had lain with Bilhah', 92 33:15 'after he had lain with his father's concubine', 92 41:23 'he had lain with his daughter-in-law' — 'he lay', not 'they lay down'.
- **ሲር** [HIGH | segmentation/one-edit] — proposed 'bull' — Fails both occurrences: 92 29:18 'he went up and dwelt on Mount Seir' and 92 36:19 'Esau went to the land of Edom, to the mountains of Seir' — ሲር is the proper name Seir, not 'bull'.
- **ሳላ** [HIGH | segmentation/one-edit] — proposed 'peace, prosperity' — Fails 92 8:6: Charles 'Shelah grew up and took to himself a wife' — ሳላ is the proper name Shelah, not 'peace, prosperity'.
- **ስብዕ** [HIGH | segmentation/one-edit] — proposed 'man' — Fails 92 16:31: Charles 'every day going round the altar with the branches seven times a day' — ስብዕ ለዕለት is 'seven (times) a day', not 'man'.
- **ሶራ** [HIGH | segmentation/one-edit] — proposed 'bull' — Fails both occurrences: 92 12:9 'Abram took to himself a wife, and her name was Sarai' and 92 15:15 'As for Sarai thy wife... her name will no more be called Sarai' — ሶራ is the proper name Sarai, not 'bull'.
- **ቅረብ** [HIGH | segmentation/one-edit] — proposed 'near' — Fails every occurrence as an adjective: each verse has the imperative verb — 91 14:24 'Come hither, Enoch', 91 15:1 'approach hither and hear my voice', 92 26:16 'Come near that I may feel thee', 92 26:21 'Come near and kiss me' — 'come near!', not the stative 'near'.
- **በእመት** [HIGH | segmentation/one-edit] — proposed 'in, with in, with year' — Fails every occurrence: the form is በ + እመት 'cubit' (measure), not ዓመት 'year' — 91 7:2 giants 'whose height was three thousand ells', 92 5:26 'fifteen cubits did the waters rise', 92 10:21 the tower height 'amounted to 5433 cubits and palms'; the proposed gloss is also a garbled duplication ('in, with in, with year').
- **በፃዕር** [HIGH | segmentation/one-edit] — proposed 'with wormwood, in bitterness' — 91 10:13 — Charles: led off 'to the abyss of fire and to the torment and the prison in which they shall be confined for ever'; በፃዕር is the torment/affliction destination parallel to the prison, not wormwood/bitterness (no plant or taste context)
- **ባላ** [HIGH | segmentation/one-edit] — proposed 'Balak' — Never Balak in any verse: 92 28:19 and 44:27 Charles 'Bilhah' (Rachel's handmaid, mother of Dan/Naphtali); 92 44:25 Charles 'Bela' (son of Benjamin). Three occurrences, two other persons — neighbouring-name identity fails
- **ተምህረ** [HIGH | segmentation/one-edit] — proposed 'they teach' — 92 3:35 Charles 'as he had been instructed in the Garden of Eden' (passive, singular — Adam); 92 4:17 'he was the first... who learnt writing' (singular, Enoch). Form is 'he was taught / he learnt', not plural active 'they teach'
- **ተረፈ** [HIGH | segmentation/one-edit] — proposed 'he remained, was left over' — Form is the noun 'remnant', not a verb: 91 106:18 'he shall be left to you' — Ge'ez ይከውን ለክሙ ተረፈ 'he will be a remnant for you'; 92 24:30 አልቦ ተረፈ 'no remnant will be left to them' (Charles 'no remnant'). Nominal where the proposed gloss is verbal
- **ተኀድር** [HIGH | segmentation/one-edit] — proposed 'you will dwell' — 91 42:1 — subject is Wisdom (f.): 'Wisdom found no place where she might dwell'; form is 3fs 'she might dwell', not 2nd-person 'you will dwell'
- **ተዐድዉ** [HIGH | segmentation/one-edit] — proposed 'they transgressed' — 92 49:23 — context is crossing the sea into the wilderness of Shur: 'when ye went forth from Egypt till ye entered into the wilderness of Shur; on the shore of the sea ye completed it'; form is 2pl 'you crossed (the sea)', not 3pl 'they transgressed'
- **ትበውእ** [HIGH | segmentation/one-edit] — proposed 'you enter' — Wrong person in both verses: 91 103:8 subject is 'your spirits' ('shall your spirits enter'); 92 35:7 subject is Jacob's mother ('for she went in and out'). Form is 3fs/pl 'enters/goes in', not 2nd-person 'you enter'
- **ትትወሀቡ** [HIGH | segmentation/one-edit] — proposed 'it is given' — 91 98:12 — subject is 'ye' (pl.): 'ye shall be delivered into the hands of the righteous'; plural passive form, not impersonal singular 'it is given'
- **ኅባእ** [HIGH | segmentation/one-edit] — proposed 'hidden' — 91 10:2 — imperative verb: 'tell him in my name: Hide thyself' (ኅባእ ርእሰከ); proposed 'hidden' is adjectival where the verse is a verbal command to hide
- **ኅብር** [HIGH | segmentation/one-edit] — proposed 'together' — 91 18:7 — the form names a stone kind: 'one was of coloured stone' (እብነ ኅብር), not 'together'; likewise 91 8:1 it stands in the colouring-tinctures list. 'Together' fits at most the 91 60:20 'connected' clouds, not the stone occurrences
- **ነገርኩ** [HIGH | segmentation/one-edit] — proposed 'your word, your speech' — 91 108:10 — 1sg verb: 'all the blessings destined for them I have recounted in the books' (በረከቶሙ ነገርኩ በመጻሕፍት); not the noun 'your word, your speech' — wrong category and wrong person
- **ኑኃ** [HIGH | segmentation/one-edit] — proposed 'Noah' — Common noun 'length' in all three verses, never the name Noah: 91 10:9 'length of days shall they not have' (ኑኃ መዋዕል); 91 93:14 'discern the length of the heaven' (ኑኃ ለሰማይ); 92 13:21 'walk through the land in the length of it and the breadth of it' (ውስተ ኑኃ ወርሕባ)
- **አስሐታ** [HIGH | segmentation/one-edit] — proposed 'they err / are led astray' — 91 69:6 — singular causative with named object: Gadreel 'led astray Eve' (አስሐታ ለሔዋን); proposed 'they err / are led astray' is plural and passive/intransitive, wrong number and wrong voice for the verse
- **አስሐትዎ** [HIGH | segmentation/one-edit] — proposed 'he led him astray' — 91 69:27 — Charles 'those who have led the world astray': plural relative subject (እለ አስሐትዎ ለዓለም); proposed 'he led him astray' asserts a singular subject and a masculine singular object the verse does not carry (object is ዓለም, the world)
- **አትርፎ** [HIGH | segmentation/one-edit] — proposed 'let remain' — 92 24:32 — negative existential clause: 'neither name nor seed will be left to him on all the earth' (አልቦ አትርፎ ሎቱ ስመ ወዘርአ); the form is the thing left (a remnant/remainder), not an imperative 'let remain' addressed to anyone
- **አኅለፉ** [HIGH | segmentation/one-edit] — proposed 'he brought (Israel) through' — 91 106:13 — Charles: 'some of the angels of heaven transgressed the word of the Lord' in Jared's generation; the form is that plural 'transgressed' verb. Proposed 'he brought (Israel) through' imports Israel, a singular subject, and a sense absent from the verse
- **አእመርክሙ** [HIGH | segmentation/one-edit] — proposed 'he knew you (pl.)' — 91 16:3 — -ክሙ is the 2pl subject suffix: 'and you knew worthless ones' (the Watchers knew and disclosed the worthless mystery); proposed 'he knew you (pl.)' reverses subject and object, making the suffix an object and inventing a 3rd-person subject
- **አዘዙኒ** [HIGH | segmentation/one-edit] — proposed 'he commanded' — 92 12:6 — plural subject with 1sg object: 'a people who have made me to serve before them' (እለ አዘዙኒ እትለአክ ቅድሜሆሙ); proposed 'he commanded' asserts a singular subject and drops the -ኒ 'me' the form carries
- **ኤቤር** [HIGH | segmentation/one-edit] — proposed 'widows' — 92 8:7 — a personal name, not a common noun: 'she bare him a son... and he called his name Eber' (ጸውዐ ስሞ ኤቤር); proposed 'widows' has no support in the verse
- **እምላህባ** [HIGH | segmentation/one-edit] — proposed 'flame' — 91 63:10 — Charles: 'it does not prevent us from descending from the midst thereof into the burden of Sheol'; the token sits in the 'from the midst thereof' phrase and no flame appears in the verse — 'flame' belongs to a different segmentation of the string
- **እረድ** [HIGH | segmentation/one-edit] — proposed 'descends' — 92 34:17 — Jacob speaking of himself: 'Let me go down to the grave mourning for my son'; 1sg subjunctive, not 3rd-person 'descends'
- **እርአይ** [HIGH | segmentation/one-edit] — proposed 'image, likeness' — 91 90:28 — verb of seeing: 'And I stood up to see till they folded up that old house' (ቆምኩ እርአይ); proposed noun 'image, likeness' is the homograph, verbal where the gloss is nominal
- **እብላ** [HIGH | segmentation/one-edit] — proposed 'that I may eat' — 91 78:2 — a proper name in a name list: 'the moon has four names: the first Asonja, the second Ebla, the third Benase, the fourth Erae'; proposed 'that I may eat' is the homograph verb and fits no name-list occurrence
- **እፈኑ** [HIGH | segmentation/one-edit] — proposed 'how then?' — 91 10:22 — 1sg verb of sending: 'I will never again send (the flood) upon it from generation to generation' (ኢይደግም ከመ እፈኑ ዲቤሃ አይኃ); proposed interrogative 'how then?' is a different form (እፎኑ) and leaves the verse's main verb unglossed
- **ከሠቱ** [HIGH | segmentation/one-edit] — proposed 'he uncovered, he revealed' — 91 64:2 — plural subject: 'These are the angels who descended... and revealed what was hidden to the children of men'; form is plural 'they revealed', proposed 'he uncovered, he revealed' asserts a singular subject
- **ካዕብ** [HIGH | segmentation/one-edit] — proposed 'again, twice' — 92 40:6 — ordinal adjective: Pharaoh 'caused him to ride in the second chariot of Pharaoh' (ዲበ ሰረገላሁ ካዕብ ዘፈርዖን); proposed adverb 'again, twice' does not fit the verse's 'second (chariot)'
- **ወሀብኮ** [HIGH | segmentation/one-edit] — proposed 'I gave' — 91 9:7 — addressed to God: 'Semjaza, to whom Thou hast given authority to bear rule'; 2ms subject, proposed 'I gave' asserts the wrong person
- **ወለኲሎሙ** [HIGH | segmentation/one-edit] — proposed 'and to all of it' — 91 55:4; 91 69:22; 91 76:4; 91 80:1; 91 89:36 — proposed 'and to all of it' asserts singular 'it'; every antecedent is plural (Azazel's associates/hosts, the winds/spirits, those who dwell, those who turn the luminaries, all the sheep): Charles has 'all his associates', 'all zephyrs', 'all who dwell thereon', 'all those who turn them', 'all the sheep' — the form carries plural -ሙ, i.e. 'them', not 'it'
- **ወሐፅ** [HIGH | segmentation/one-edit] — proposed 'and was short' — 91 17:3 — proposed 'and was short' is a verb in a nominal inventory; the verse lists equipment: Charles 'a fiery bow and arrows and their quiver, and a fiery sword and all the lightnings' — the candidate sits between 'bow of fire' and 'and their quiver', i.e. the arrows, and nothing in the verse is 'short'
- **ወሖርኩ** [HIGH | segmentation/one-edit] — proposed 'and you (m.) go' — 91 17:6; 91 24:2; 91 29:1 — proposed 'and you (m.) go' asserts 2nd person; the form ends in 1sg perfect -ኩ and the speaker is Enoch throughout: Charles 'and went to the place where no flesh walks', 'And I went beyond it', 'And thence I went to another place' — 'and I went', not 'you go'
- **ወመሀሩ** [HIGH | segmentation/one-edit] — proposed 'he taught' — 91 10:7 — proposed 'he taught' is singular; the subject is the Watchers (plural) and Charles has 'all the secret things that the Watchers have disclosed and have taught their sons' — final -ኡ is the plural subject, 'they taught'
- **ወመርቄ** [HIGH | segmentation/one-edit] — proposed 'and crushing / grinding' — 92 6:4 — proposed 'and crushing / grinding' does not fit the covenant list, which Charles renders 'cold and heat and summer and winter and day and night should not change their order'; the candidate sits between ደደክ 'cold' and ሐጋይ 'summer', in the slot Charles fills with 'heat' — no crushing or grinding in the verse
- **ወምቅዋም** [HIGH | segmentation/one-edit] — proposed 'station, place of' — 91 49:2 — proposed 'station, place of' is a place noun, but the verse is about duration: Charles 'And unrighteousness shall disappear as a shadow, and have no continuance' — the candidate is the 'continuance' noun negated by following አልቦ 'there is no', not a station or place
- **ወሮጹ** [HIGH | segmentation/one-edit] — proposed 'he ran' — 91 89:25; 91 90:10 — proposed 'he ran' is singular; both subjects are plural and the form ends in plural -ጹ: Charles 'those wolves ran after them into that sea' and 'the rams saw it and all ran to it' — 'they ran'
- **ወሰማዮሙ** [HIGH | segmentation/one-edit] — proposed 'they called them' — 91 14:11 — the sole occurrence gives no support for 'they called them': the token sequence is the course of the stars and lightnings amid the cherubim of fire, with ማይ 'water' as the following token, and Charles prints no rendering for the verse at all; 'they called them water' parses in no way, so the gloss is unverified against its only verse
- **ወሰከበ** [HIGH | segmentation/one-edit] — proposed 'they lay down' — 91 89:38; 91 89:48; 92 7:7; 92 30:2; 92 33:4; 92 33:7 — proposed 'they lay down' is plural; every subject is singular: Charles 'that sheep ... withdrew and fell asleep', the second ram 'fell asleep', Noah 'he lay down and slept', Shechem 'he lay with her', Reuben 'he lay with her / hath lain with me' — the form is 3ms, 'he lay down'
- **ወቀተልዎ** [HIGH | segmentation/one-edit] — proposed 'and they killed them' — 92 13:22 — proposed 'and they killed them' asserts a plural object; the object suffix -ዎ is singular and the object is one king: Charles 'and slew the king of Gomorrah, and the king of Sodom fled' — 'and they killed him'
- **ወበአእባነ** [HIGH | segmentation/one-edit] — proposed 'and bars' — 92 48:5 — proposed 'and bars' belongs to a different lexeme; here the candidate is paired with በረድ 'hail' in the plague list and Charles renders it 'and by hail-stones thereby He destroyed everything' — አእባነ is 'stones', i.e. 'and with stones of hail', not bars
- **ወተናግራ** [HIGH | segmentation/one-edit] — proposed 'and conversing' — 92 27:1 — proposed 'and conversing' makes Rebecca an active converser, but Charles has 'the words of Esau her elder son were told to Rebecca in a dream, and Rebecca sent and called Jacob' — the candidate is the reporting of Esau's words to Rebecca (ነገሮ ለዔሳው follows as its subject matter), not a conversation by her
- **ወትሰግድ** [HIGH | segmentation/one-edit] — proposed 'and you (pl.) worship' — 92 12:2 — proposed 'and you (pl.) worship' asserts plural; the addressee is singular throughout the verse (ዘአንተ ታመልክ 'whom you (m.) ...'): Charles 'those idols which thou dost worship, and before which thou dost bow thyself' — 2ms, not plural
- **ወትቤሎ** [HIGH | segmentation/one-edit] — proposed 'and he said to them' — 92 3:18; 92 14:22; 92 26:9; 92 27:8; 92 35:6 and passim (16 occ.) — proposed 'and he said to them' is wrong in gender, subject and object in every occurrence: the speaker is always a woman speaking to one man — Charles 'And she said to it' (Eve), 'Sarai ... said unto him' (to Abram), 'Rebecca his mother said unto him', 'she said unto him, My son' — ትቤሎ is 3fs with singular object, 'and she said to him'
- **ወኀደሩ** [HIGH | segmentation/one-edit] — proposed 'dwells, abides' — 92 3:32; 92 10:35; 92 20:12; 92 33:21; 92 42:24 — proposed 'dwells, abides' is singular present; the form is plural perfect in all five verses: Charles 'Adam and his wife ... dwelt in the land of Elda', 'Japheth and his sons ... dwelt', 'Ishmael and his sons ... dwelt', 'Jacob and all his sons ... dwelt', 'they ate and drank and arose and remained' — 'and they dwelt'
- **ወኃምሳ** [HIGH | segmentation/one-edit] — proposed 'five' — 92 5:27 — proposed 'five' fails the candidate's own slot: the verse already has ኃምስተ 'five' for the months (Charles 'five months'), and the candidate stands in ምእተ ወኃምሳ ዕለተ, Charles 'one hundred and fifty days' — there the form is the fifty of 150, not 'five'
- **ወአልዓልኩ** [HIGH | segmentation/one-edit] — proposed 'and you lifted up' — 91 39:9; 91 84:1 — proposed 'and you lifted up' asserts 2nd person; the form ends in 1sg -ኩ and Enoch is speaking of himself: Charles 'In those days I praised and extolled the name of the Lord of Spirits' and 'And I lifted up my hands in righteousness' — 'and I lifted up / extolled'
- **ወአማና** [HIGH | segmentation/one-edit] — proposed 'truly' — 92 9:4 — proposed 'truly' is an adverb, but the candidate is the last item of a place-name list (ኵላ ምድረ ሊባኖስ ወሳኒር ወአማና እስከ ቅሩበ ኤውፍራጢስ): Charles 'all the land of Lebanon and Sanir and Amana to the border of the Euphrates' — Amana is a proper name here, not 'truly'
- **ወአምጽእዎ** [HIGH | segmentation/one-edit] — proposed 'and they brought them' — 92 43:16 — proposed 'and they brought them' asserts a plural object; the suffix -ዎ is singular and the object is Joseph's father: Charles 'hasten and bring my father to me' (Ge'ez ወአምጽእዎ ለአቡየ) — 'and bring him'
- **ወአእባነ** [HIGH | segmentation/one-edit] — proposed 'and bars' — 91 54:5 — proposed 'and bars' fails: the candidate is the instrument with which the hosts' jaws are covered, and Charles renders it 'they shall cover their jaws with rough stones, as the Lord of Spirits commanded' — አእባነ is 'stones' (with following ጠዋያተ 'rough'), not bars
- **ወአውጽእዎ** [HIGH | segmentation/one-edit] — proposed 'and he brought them out' — 91 90:28 — proposed 'and he brought them out' is wrong in both subject and object number: Charles 'they folded up that old house and carried off all the pillars ... and they carried it off and laid it in a place in the south of the land' — plural subject, singular object (the house), where the verse already has glossed ወአውጽእዎሙ for the pillars clause
- **ወአዳማሃ** [HIGH | segmentation/one-edit] — proposed 'Adam' — 92 13:23 — proposed 'Adam' asserts the wrong name identity: the candidate is one of three captured cities, ሰዶምሃ ወአዳማሃ ወሴቦኤም, Charles 'they took captive Sodom and Admah and Zeboim, and they took captive Lot also' — the place Admah, not the man Adam
- **ወከሠቶ** [HIGH | segmentation/one-edit] — proposed 'he opened' — 91 48:7; 91 62:7 — proposed 'he opened' fits neither occurrence: ከሠተ here is 'reveal, uncover' — Charles 'the wisdom of the Lord of Spirits hath revealed him to the holy and righteous' and 'the Most High preserved him ... and revealed him to the elect'; nothing is opened in either verse
- **ወወደቁ** [HIGH | segmentation/one-edit] — proposed 'and they fell' — 91 1:6-type occurrences 91 60:3; 91 62:15; 91 71:15; 91 71:17 (4 occ.) — proposed 'and they fell' is plural; every occurrence is Enoch's first-person narration with በገጽየ 'on my face': Charles in all four 'And I fell upon my face / on my face' — the subject is 'I', not 'they'
- **ወውዕዩ** [HIGH | segmentation/one-edit] — proposed 'he was burnt' — 91 90:27 — proposed 'he was burnt' is singular; the subject is the blinded sheep (plural), cast into the fiery abyss: Charles 'they brought those blinded sheep, and they were all judged and found guilty and cast into this fiery abyss, and they burned' — 'and they were burnt'
- **ወየኀድግ** [HIGH | segmentation/one-edit] — proposed 'and they leave (behind), forsake' — 92 27:3; 92 41:26 — proposed 'and they leave (behind), forsake' is plural; both subjects are singular: Charles 'until thy brother's anger turneth away and he remove his anger from thee' (Ge'ez ወየኀድግ መዐቶ, the brother leaves his anger) and 'He will turn away wrath and punishment from Israel' (God) — 'and he leave / turn away'
- **ወየዐርቡ** [HIGH | segmentation/one-edit] — proposed 'sets' — 91 78:5 — proposed 'sets' reads as 3rd singular, but the form is plural -ቡ and the subjects are the luminaries: Charles 'And they set and enter the portals of the west, and make their revolution by the north' — 'and they set'
- **ወያሌዕሉ** [HIGH | segmentation/one-edit] — proposed 'and he raises' — 91 39:12; 91 46:7; 91 61:11; 91 69:24 (and 91 61:9) — proposed 'and he raises' is singular; the form is plural -ሉ and the subjects are plural in every verse: Charles 'they stand before Thy glory and bless, praise and extol', 'they who judge the stars ... raise their hands against the Most High', 'they shall all say with one voice ... extol', 'they thank and glorify and extol the name' — 'and they raise / extol'
- **ወያሰምዕ** [HIGH | segmentation/one-edit] — proposed 'and he hears' — 91 89:76; 91 100:11 — proposed 'and he hears' (simple stem) fails both verses: the form is the causative stem. At 91 100:11 Charles has 'And He will summon to testify against you every cloud and mist and dew and rain'; at 91 89:76 the scribe presents the book before the Lord of the sheep and testifies against the shepherds in His presence — 'make hear / summon to testify', not 'he hears'
- **ወያስተጋብእ** [HIGH | segmentation/one-edit] — proposed 'and he sent to assemble (them)' — 92 3:16 — proposed 'and he sent to assemble (them)' imports a sending the form and verse do not carry: Adam in the garden 'protected the garden from the birds and beasts and cattle and gathered' — the candidate's object is ፍሬሁ 'its fruit', which he gathers and eats; no one is sent and nothing is assembled
- **ወያክብሩ** [HIGH | segmentation/one-edit] — proposed 'and he honours' — 92 7:20 — proposed 'and he honours' is singular; the form is plural -ሩ in Noah's charge to his sons' sons, in a series of plural injunctions: Charles 'to bless their Creator, and honour father and mother, and love their neighbour, and guard their souls' — 'and they honour'
- **ወያዐርግ** [HIGH | segmentation/one-edit] — proposed 'it ascends' — 91 89:70; 91 90:14 — proposed 'it ascends' fails 91 89:70, where the verb is transitive with the scribe as subject and the book as object: Charles 'that one who wrote ... carried it up and laid down and showed actually the whole book to the Lord of the sheep' — the book does not ascend; he carries it up
- **ወያዐርፍ** [HIGH | segmentation/one-edit] — proposed 'they rest, shall have rest' — 91 89:70; 92 23:31 — proposed 'they rest, shall have rest' fits only the second verse ('their bones will rest in the earth'); at 91 89:70 it is the scribe's transitive handling of the book in the same clause as ወያዐርግ: Charles 'carried it up and laid down and showed actually the whole book' — singular, 'and he laid down', not 'they rest'
- **ወይቴሐቶ** [HIGH | segmentation/one-edit] — proposed 'are made low' — 91 26:4 — proposed 'are made low' is plural passive; the subject is the singular other mountain: Charles 'there was another mountain lower than the former, and of small elevation' — one mountain that is lower, not plural things made low
- **ወይትቃወሙ** [HIGH | segmentation/one-edit] — proposed 'and he opposes' — 92 48:9 — proposed 'and he opposes' is singular; the form is plural -ሙ and its subjects are the Egyptian sorcerers: Charles 'he helped the Egyptian sorcerers, and they stood up and wrought before thee' — 'and they oppose / stand'
- **ወይትወሀቡ** [HIGH | segmentation/one-edit] — proposed 'it is given' — 91 38:5 — proposed 'it is given' is singular; the form is plural -ቡ and the subjects are the kings and the mighty: Charles 'Then shall the kings and the mighty perish, and be given into the hands of the righteous and holy' — 'they are given'
- **ወይከውነኒ** [HIGH | segmentation/one-edit] — proposed 'and they will be, they become' — 92 27:27 — proposed 'and they will be, they become' asserts a plural subject; the verse is Jacob's vow and the subject is singular እግዚአብሔር, with -ኒ 'to me': the vow concludes '...and I return to my father's house in peace, then the LORD will be my God' — 'and the LORD will be (my God)', not 'they will be'
- **ወይኴንኑ** [HIGH | segmentation/one-edit] — proposed 'that judges him / who judges him' — 92 32:18; 92 32:19 — proposed 'that judges him / who judges him' asserts a singular subject with a singular object; both verses are plural with no 'him' object: Charles 'kings will come forth from thee, and they will judge everywhere' and 'they will judge all the nations according to their desires' — 'and they will judge'
- **ወይዕቀባ** [HIGH | segmentation/one-edit] — proposed 'and they keep, guard' — 92 3:9 — proposed 'and they keep, guard' is plural; the subject is Adam alone, brought into the garden 'to till and keep it' (Charles), in a singular series (ይትቀነይ 'he serves', ወይዕቀባ 'and he keep it', the -a being the object 'it') — 'and he keeps it', not 'they keep'
- **ወይደነግፁ** [HIGH | segmentation/one-edit] — proposed 'he is terrified' — 91 1:6 — proposed 'he is terrified' is singular; the form is plural -ፁ and its subject is አድባር 'mountains': Charles 'the high mountains shall be shaken, and the high hills shall be made low, and shall melt like wax before the flame' — the mountains tremble/are shaken, no singular 'he' is terrified
- **ወይፈቅድ** [HIGH | segmentation/one-edit] — proposed 'they wish, seek' — 92 48:9 — proposed 'they wish, seek' is plural; the subject is the singular prince of Mastema: Charles 'the prince of the Mastema stood up against thee, and sought to cast thee into the hands of Pharaoh' (Ge'ez ወይፈቅድ ያውድቀ) — 'and he seeks', not 'they'
- **ወፃእ** [HIGH | segmentation/one-edit] — proposed 'he goes out' — 92 26:2 — proposed 'he goes out' is 3rd-person indicative; the verse is Isaac's direct command to Esau: Charles 'now take thy hunting weapons, thy quiver and thy bow, and go out to the field, and hunt' — 2ms imperative 'go out', not 'he goes out'
- **ወፈንዎሙ** [HIGH | segmentation/one-edit] — proposed 'he sent' — 91 10:9 — proposed 'he sent' is 3rd-person past with no object; the verse is the Lord's command to Gabriel, and Charles renders the candidate itself as the imperative with its object: 'cause them to go forth; send them one against the other, that they may destroy each other in battle' — 2ms imperative 'send them', not 'he sent'
- **ወፈጸሙ** [HIGH | segmentation/one-edit] — proposed 'he completed' — 91 90:1; 91 90:5 — proposed 'he completed' is singular; the form is plural -ሙ and the subjects are the shepherds in the plural: Charles 'thirty-five shepherds undertook the pasturing of the sheep, and they severally completed their periods' and 'twenty-three had undertaken the pasturing and completed in their several periods fifty-eight times' — 'and they completed'
- **ዓረበ** [HIGH | segmentation/one-edit] — proposed 'Arabia / the Arabs' — 91 13:7 — proposed 'Arabia / the Arabs' asserts a proper-name identity the verse does not support: the candidate is a direction in እምየማነ ዓረበ አርሞን, and Charles renders the phrase 'in the land of Dan, to the south of the west of Hermon' — ዓረበ here is 'the west', not Arabia or the Arabs
- **ዕሙቀ** [HIGH | segmentation/one-edit] — proposed 'abyss' — 91 18:11; 91 53:1; 91 54:1 — proposed 'abyss' is a noun, but in all three verses the form is the feminine adjective agreeing with a following/preceding valley noun: Charles 'a deep abyss' (18:11, of the chasm), 'a deep valley with open mouths' (53:1), 'a deep valley with burning fire' (54:1) — the candidate says 'deep', the 'valley/abyss' is its neighbour token
- **ዕሙቅ** [HIGH | segmentation/one-edit] — proposed 'depth' — 91 22:2; 91 26:3; 91 53:1; 91 63:3 (also 91 54:2; 91 90:24) — proposed 'depth' is a noun, but the form is adjectival in the cited verses: Charles 'hollow places deep and wide and very smooth' (22:2), 'a deep and narrow ravine' (26:3), 'Deep are all Thy secrets' (63:3) — it predicates 'deep' of its head noun and is not itself the noun 'depth'
- **ዘታነብር** [HIGH | segmentation/one-edit] — proposed 'you remain (forever)' — 92 21:14 — proposed 'you remain (forever)' does not fit the verse, which is about woods for the altar: Charles 'Besides these kinds of wood there is none other that thou shalt place on the altar' — Ge'ez አልቦ ዘታነብር ባዕደ, 'there is no other that you shall place/set', the placing verb of the altar context, not remaining
- **ዘኀሠሡ** [HIGH | segmentation/one-edit] — proposed 'devises' — 91 65:10 — proposed 'devises' is singular present and the wrong sense; the form is plural -ኡ with the Watchers as subject and sorceries as object: Charles 'because of the sorceries which they have searched out and learnt, the earth and those who dwell upon it shall be destroyed' — 'which they searched out', not 'devises'
- **ዘይትነገር** [HIGH | segmentation/one-edit] — proposed 'he speaks' — 91 17:4: Charles lists places taken to (living waters, fire of the west which receives the sun's setting); no speaking verb in the verse — gloss does not fit the occurrence
- **ዘይኴንኑ** [HIGH | segmentation/one-edit] — proposed 'that judges him / who judges him' — 92 45:6: Charles 'which he ruled over before Pharaoh' — the object is the land/districts Joseph ruled, not a 'him' whom he judges
- **የሀብዎ** [HIGH | segmentation/one-edit] — proposed 'and he gives them' — 92 19:4: Charles 'that they should give him a place' — subject is the children of Heth (they give), object is him; proposed reverses subject and object
- **የሐልቅ** [HIGH | segmentation/one-edit] — proposed 'they perish' — 92 11:22: Charles 'until the time of sowing ceased' — subject is the time/season (singular) coming to an end, not 'they perish'
- **የኅድሩ** [HIGH | segmentation/one-edit] — proposed 'he dwells' — 91 37:5 and 91 43:4: Charles 'those that dwell on the earth' in both — plural subject/form (የኅድሩ), proposed asserts singular 'he dwells'
- **የአውዱ** [HIGH | segmentation/one-edit] — proposed 'it encompasses, it goes around' — 91 75:3: Charles 'all the ministering creatures which make their revolution' — plural subject, proposed asserts singular 'it encompasses'
- **ያሐልቁ** [HIGH | segmentation/one-edit] — proposed 'they perish' — 91 89:15: Charles 'they oppressed them until they destroyed their little ones' — transitive destroy with object their children, not intransitive 'they perish'
- **ያበውኡ** [HIGH | segmentation/one-edit] — proposed 'he enters' — 91 25:6: Charles 'into the holy place shall they enter' — plural subject, proposed asserts singular 'he enters'
- **ያብኡ** [HIGH | segmentation/one-edit] — proposed 'that he pay in' — 92 49:22: Charles 'that they bring an oblation every day' — plural 'they bring' an offering, not singular 'he pay in'
- **ያነብሩ** [HIGH | segmentation/one-edit] — proposed 'they dwell' — 91 89:73: Charles 'they began again to place a table before the tower' — causative ያነብሩ = they set/place (the table), not 'they dwell'
- **ያውርድ** [HIGH | segmentation/one-edit] — proposed 'that they bring down' — 92 10:9: Charles 'let nine parts descend into the place of condemnation' — intransitive descend, no object brought down and no plural agent 'they'
- **ያውፅእ** [HIGH | segmentation/one-edit] — proposed 'they bring out' — 92 50:8: Charles 'whoever taketh up any burden to carry it out of his tent' — singular subject (whoever/the man), proposed asserts 'they bring out'
- **ይሠጠም** [HIGH | segmentation/one-edit] — proposed 'they sink, are sunk' — 91 81:8: Charles 'the apostate go down with the apostate' — singular subject/form, proposed asserts 'they sink'
- **ይረስኡ** [HIGH | segmentation/one-edit] — proposed 'they forget' — 92 23:11: Charles 'all the generations ... will grow old quickly' — the verb is grow old; forsaking/vanishing belongs to 'their knowledge' in the next clause (neighbour migration)
- **ይረውጽ** [HIGH | segmentation/one-edit] — proposed 'they run' — 91 72:37 (the sun 'runs day and night') and 92 11:19 (Charles 'Abram ran to meet them') — singular subject/form in both, proposed asserts 'they run'
- **ይሰደዱ** [HIGH | segmentation/one-edit] — proposed 'they drive on / set on' — 91 41:2 'all the sinners being driven from thence' and 91 63:11 'they shall be driven from his presence' — passive driven in both, proposed is active 'they drive on / set on'
- **ይብልዖ** [HIGH | segmentation/one-edit] — proposed 'they eat, that they may eat' — 92 49:17: Charles 'every man who hath come ... shall eat it' — singular subject/form with object 'it', proposed asserts 'they eat'
- **ይትረዐዩ** [HIGH | segmentation/one-edit] — proposed 'they are seen / appear' — 91 86:3: Charles 'they became bulls amongst those cattle and pastured with them' — the verb is pasturing (ርዐየ), not 'they are seen / appear' (ርእየ)
- **ይትቀተሉ** [HIGH | segmentation/one-edit] — proposed 'that they fight one another' — 91 108:3: context is names blotted out, seed perishing and spirits in the desert place — passive T-stem 'are killed/slain', not reciprocal 'fight one another' (that is the አ-form, cf. ይትቃተል)
- **ይትቃተል** [HIGH | segmentation/one-edit] — proposed 'that they fight one another' — 92 37:15 'thy brother hath come against thee to fight thee' and 92 46:9 'the king of Egypt went forth to war with the king of Canaan' — singular subject in both, proposed asserts 'they fight one another'
- **ይትከዐዉ** [HIGH | segmentation/one-edit] — proposed 'and it is poured out' — 91 98:2: Charles 'they shall be poured out as water' — plural form/subject (the men), proposed asserts singular 'it is poured out'
- **ይትወሀቡ** [HIGH | segmentation/one-edit] — proposed 'it is given' — 91 61:4: Charles 'those are the measures which shall be given' — plural form ይትወሀቡ/subject measures, proposed asserts singular 'it is given'
- **ይትወለድ** [HIGH | segmentation/one-edit] — proposed 'they are born' — 91 65:7 'how silver is produced' and 92 15:17 'shall a son be born' — singular subject/form in both, proposed asserts 'they are born'
- **ይትወዶዩ** [HIGH | segmentation/one-edit] — proposed 'they are repaid, they receive recompense' — 91 108:6: Charles 'here are cast the spirits of sinners and blasphemers' — the spirits are cast/thrown into the place, not 'repaid / recompensed'
- **ይኅድሩ** [HIGH | segmentation/one-edit] — proposed 'he dwells, he inhabits' — 91 89:14 (eleven sheep 'to live with it'), 92 44:9 ('they should come and dwell there'), 92 45:6 (father and brothers, right of dwelling) — plural subject/form in all three, proposed asserts singular 'he dwells'
- **ይነፍሕ** [HIGH | segmentation/one-edit] — proposed 'they spread out, expand' — 91 34:2 'north winds: when they blow there is cold, hail, frost' and 91 72:5 'the wind drives' — the verb is blow/drive (ነፍሐ), not 'spread out, expand'
- **ይናዝዝዎ** [HIGH | segmentation/one-edit] — proposed 'they comfort them' — 92 34:14 'rose up to comfort him' and 92 36:22 'came ... to comfort him regarding her' — object suffix is singular 'him' in both, proposed asserts 'them'
- **ይኤብሱ** [HIGH | segmentation/one-edit] — proposed 'he sins' — 91 84:4: Charles 'the angels of Thy heavens are guilty of trespass' — plural subject/form, proposed asserts singular 'he sins'
- **ይከይዱ** [HIGH | segmentation/one-edit] — proposed 'it tramples (treads down)' — 91 71:1: Charles 'the holy sons of God — they were stepping on flames of fire' — plural subject/form, proposed asserts singular 'it tramples'
- **ይኰንንዎሙ** [HIGH | segmentation/one-edit] — proposed 'he judges them' — 92 1:19: Charles 'lest they should rule over them' — plural subject (the Gentiles/enemies) and ruling, not singular 'he judges them'
- **ይየብሱ** [HIGH | segmentation/one-edit] — proposed 'it dries up, withers' — 91 82:16: Charles 'the trees of the winter season become withered' — plural form/subject (trees), proposed asserts singular 'it dries up'
- **ይጸብሑ** [HIGH | segmentation/one-edit] — proposed 'he praises' — 92 38:12: Charles 'so that they paid tribute to Jacob and to his sons always' — tribute-paying, not praising; proposed 'he praises' also asserts the wrong subject
- **ይጼውዕ** [HIGH | segmentation/one-edit] — proposed 'they call him' — 91 69:21 'He calls them by their names and they answer Him' and 91 71:15 'He proclaims unto thee peace' — proposed reverses subject and object in both
- **ይፈደፍዱ** [HIGH | segmentation/one-edit] — proposed 'it increases exceedingly' — 92 46:15: Charles 'the more they increased and multiplied' — plural form/subject, proposed asserts singular 'it increases'
- **ደቁ** [HIGH | segmentation/one-edit] — proposed 'servants' — 92 30:12 'how the sons of Jacob spake' and 92 44:34 'two sons of Judah died'; 92 18:17 Charles 'his young men' — the form is sons/young men in all three, never 'servants'
- **ደቆ** [HIGH | segmentation/one-edit] — proposed 'servants' — 92 18:3 'took his two young men with him' and 92 42:4 'he sent his ten sons' — sons/young men in both, not 'servants'
- **ግባእ** [HIGH | segmentation/one-edit] — proposed 'return!' — 92 21:16: Charles 'when thou art done sacrificing, wash again thy hands and thy feet' — ግባእ here is the adverb 'again', not the imperative 'return!'
- **ጠፈሩ** [HIGH | segmentation/one-edit] — proposed 'he roofed' — 91 14:10: Charles 'its ceiling was like the path of the stars' — ጠፈሩ is the noun 'its ceiling' (with suffix), not the verb 'he roofed'
- **ጸለይኩ** [HIGH | segmentation/one-edit] — proposed 'you vowed' — 92 31:1: Charles (Jacob speaking) 'where I vowed a vow to Him' — suffix -ኩ is first person 'I vowed', proposed asserts second person 'you vowed'
- **ፈንዎቶ** [HIGH | segmentation/one-edit] — proposed 'sending them away (letting them go)' — 92 42:12: Charles 'he feared to send him' — object suffix is singular 'him' (Benjamin), proposed asserts 'them'
- **ፈጸምኩ** [HIGH | segmentation/one-edit] — proposed 'you completed, you finished' — 92 28:25: Charles (Jacob speaking) 'I have completed the years in which I have served thee' — suffix -ኩ is first person, proposed asserts 'you completed'
- **ፋራ** [HIGH | segmentation/one-edit] — proposed 'fruit (of)' — 92 8:27: Charles 'it extendeth until it approacheth the west of Fara' — Fara is a place name here, not 'fruit (of)'
- **አምሳሉ** [MEDIUM | cascade/lexicon/body-paradigm/headword-gloss] — proposed 'parable' — 91 106:10: Charles 'a son the like of whom there is none' — አምሳሉ is 'his likeness / the like of him' (with suffix), not 'parable'
- **ሥራያቲሆሙ** [MEDIUM | cascade/paradigm] — proposed 'charms, sorceries' — 92 48:9 — Charles: 'he helped the Egyptian sorcerers and they stood up and wrought before thee'; the form denotes the persons (sorcerers) who stand and work, not abstract 'charms, sorceries'
- **ረከብነ** [MEDIUM | cascade/paradigm] — proposed 'he found' — 91 103:9 — Charles: 'we have toiled laboriously and experienced every trouble and met with much evil'; the whole series is 1st-person plural (we toiled, we saw), so the form is 'we found/met', not 3rd-person 'he found'
- **ቀንአት** [MEDIUM | cascade/paradigm] — proposed 'he envied' — 92 28:20 — Charles: 'she envied Rachel'; subject is Leah and the -t form is 3rd feminine 'she envied', not 'he envied'
- **በድነ** [MEDIUM | cascade/paradigm] — proposed 'folly' — 92 49:5 — Charles: 'there was no house in Egypt where there was not one dead'; the form in this slot is the dead one/corpse in the house, not 'folly'
- **ኅቡኣቲሁ** [MEDIUM | cascade/paradigm] — proposed 'hidden' — 91 69:16 — Charles: 'these are the secrets of this oath'; the form is the plural noun 'his/its secrets', not the adjective 'hidden'
- **ኅቡኣቲሆሙ** [MEDIUM | cascade/paradigm] — proposed 'hidden' — 91 38:3 — Charles: 'when the secrets of the righteous shall be revealed'; 91 59:3 — 'all the secrets of the lights and lightnings were shown to me'; in both the form is the plural noun 'their secrets', not the adjective 'hidden'
- **ንበሩ** [MEDIUM | cascade/paradigm] — proposed 'they placed, they set' — 92 18:4 — Charles: 'Abide ye here with the ass'; Abraham addresses the young men with the plural imperative of 'sit/abide', not the causative past 'they placed, they set'
- **ንግረኒ** [MEDIUM | cascade/paradigm] — proposed 'foot, feet' — 91 65:3 — Charles: 'Tell me what it is that is falling out on the earth'; the form is the imperative 'tell me' (nagara + -ni), not 'foot, feet' — the foot gloss has migrated from the unrelated egre root
- **አሰር** [MEDIUM | cascade/paradigm] — proposed 'evening' — 91 48:9 — Charles: 'no trace of them shall any more be found'; the form closing the verse is 'trace', not 'evening' (serk)
- **እምኀይላ** [MEDIUM | cascade/paradigm] — proposed 'powers' — 92 35:7 — Charles: 'she was sitting opposite to him in possession of her strength and she was not infirm in her strength'; the form is singular 'strength/power', not the plural 'powers' (that is the -ti form, cf. 92 1:29)
- **እምዐ** [MEDIUM | cascade/paradigm] — proposed 'year' — 92 4:18 — Charles at this slot: 'he was the first to write a testimony and he testified to the sons of men'; no 'year' sense attaches to the form here — the years in the verse are the separate ametat tokens
- **እትትሐጐሉ** [MEDIUM | cascade/paradigm] — proposed 'they perish' — 91 94:3 — Charles: 'draw not nigh to them lest ye be destroyed'; addressed to the righteous in the 2nd person plural (do not walk, draw not nigh), so the form is 'ye perish/be destroyed', not 'they perish'
- **እኅታ** [MEDIUM | cascade/paradigm] — proposed 'his brother' — 92 28:9 — Charles: 'Bilhah the sister of Zilpah'; 92 36:23 — 'after Rachel her sister died'; the form is feminine 'her sister' in both, not 'his brother'
- **እኅትየ** [MEDIUM | cascade/paradigm] — proposed 'his brother' — 92 27:14 — Charles: Isaac to Rebecca 'My sister, weep not'; 92 27:17 — 'Fear not on his account, my sister'; the form is 'my sister' (1st-person suffix, feminine), not 'his brother'
- **እኅቶ** [MEDIUM | cascade/paradigm] — proposed 'his brother' — 92 4:13 — 'Enos took Noam his sister'; 92 4:14 — 'Kenan took Mualeleth his sister'; 92 30:7 — 'give his daughter or his sister'; the form is 'his sister' in all three, not 'his brother'
- **እኅቶን** [MEDIUM | cascade/paradigm] — proposed 'his brother' — 92 25:8 — Charles: 'take to wife a sister of my two wives'; the form is 'their sister' (of the two wives), not 'his brother'
- **ወቀንአት** [MEDIUM | cascade/paradigm] — proposed 'he envied' — 92 17:4 — Charles: 'she became jealous of Ishmael'; subject is Sarah and the -t form is 3rd feminine 'she envied/was jealous', not 'he envied'
- **ወኀይላ** [MEDIUM | cascade/paradigm] — proposed 'powers' — 92 35:7 — Charles: 'in possession of her strength'; the form is singular 'strength/power', not the plural 'powers'
- **ወኅቡኣተ** [MEDIUM | cascade/paradigm] — proposed 'hidden' — 91 71:3 — Charles: 'he showed me all the secrets of righteousness'; the form is the plural noun 'secrets' (parallel to the preceding 'all the secrets'), not the adjective 'hidden'
- **ወኢትትሐጐሉ** [MEDIUM | cascade/paradigm] — proposed 'they perish' — 92 36:8 — Charles: 'so that ye may prosper in all your deeds and not be destroyed'; 92 43:18 — 'so that ye perish not through the famine'; the form is 2nd-person plural with the negative i-, both of which the gloss 'they perish' gets wrong/drops
- **ወኢትትሐጐል** [MEDIUM | cascade/paradigm] — proposed 'perish, be destroyed' — 92 40:4 — Charles: 'the land will not perish through the famine'; the form carries the negative i- (we-i-), which the gloss 'perish, be destroyed' drops
- **ወኢትኅድር** [MEDIUM | cascade/paradigm] — proposed 'she dwells' — 92 32:22 — Charles: 'do not dwell here'; the form is the 2nd-person negative imperative 'do not dwell', not 'she dwells' — wrong person and the negation is dropped
- **ወኢያወጽኡ** [MEDIUM | cascade/paradigm] — proposed 'to bring them out' — 91 103:15 — Charles: 'they did not remove from us the yoke of those that devoured us'; the form carries the negative i- and means 'did not bring/remove out', so 'to bring them out' drops the negation and misses the verse sense
- **ወኢይሠረዉ** [MEDIUM | cascade/paradigm] — proposed 'be rooted out' — 92 6:14 — Charles: 'that they may keep it and not be rooted out'; 92 33:19 — 'not be destroyed and rooted out of the land'; the form carries the negative i-, which the gloss 'be rooted out' drops
- **ወኢይትሐጐሉ** [MEDIUM | cascade/paradigm] — proposed 'they perish' — 92 33:19 — Charles: 'that they may hear and observe... and not be destroyed'; the form carries the negative i- (we-iy-), which the gloss 'they perish' drops
- **ወይመውኡ** [MEDIUM | cascade/paradigm] — proposed 'he will not die' — 91 50:2 — Charles: 'the righteous shall be victorious in the name of the Lord of Spirits'; the form is from mo'a 'conquer/prevail' (they shall be victorious), not from mota 'die' — 'he will not die' has the wrong root, wrong number, and a negation the form does not carry
- **ይንበሩ** [MEDIUM | cascade/paradigm] — proposed 'they placed, they set' — 91 69:11 — Charles: 'that they should continue pure and righteous'; 92 11:19 — 'before they settled on the ground'; in all occurrences the form is intransitive nabara 'remain/settle', not the causative 'they placed, they set'
- **ይእከዩ** [MEDIUM | cascade/paradigm] — proposed 'he did evil' — 92 23:23 — Charles: 'for they are more wicked and strong to do evil than all the children of men'; the subject is plural (the sinners of the Gentiles) and the -u form is 3rd plural, not 'he did evil'
- **ይወርስዋ** [MEDIUM | cascade/paradigm] — proposed 'inheritance of' — 91 5:7 — the elect 'shall inherit the earth' (Charles note to the verse); the form is the verb 'they shall inherit it' with object suffix referring to the earth, not the noun phrase 'inheritance of'
- **ርኢክዋ** [MEDIUM | segmentation] — proposed 'see!' — 91 83:4 — Charles: 'I saw how the earth was swallowed up in a great abyss'; the form is 1st-person 'I saw it' (re'iku + object -wa), not the imperative 'see!'
- **ሰሙን** [MEDIUM | segmentation] — proposed 'his name' — 92 15:26 — Charles: 'not circumcised on the eighth day'; 92 16:14 — 'Abraham circumcised his son on the eighth day'; in both the form before 'day' is the ordinal 'eighth' (samun), not 'his name'
- **ብዕክሙ** [MEDIUM | segmentation] — proposed 'oil' — 91 96:4 — Charles 'your riches make you appear like the righteous'; the form is the subject that makes sinners seem righteous, i.e. their wealth/riches, not 'oil'
- **ትርዐይ** [MEDIUM | segmentation] — proposed 'you (m.) see' — 92 28:8 — Charles 'that thou mayest pasture my sheep'; form is from ረዐየ 'to pasture/shepherd' (cf. glossed ወትርዓይ 'and you shepherd'), not ርእየ 'see'
- **ወሰሙን** [MEDIUM | segmentation] — proposed 'and they set (placed)' — 92 48:15 — the token sits in the day-list 'on the fourteenth... fifteenth... sixteenth... seventeenth... and eighteenth'; it completes the numeral 'eighteenth (day)', Charles 'on the eighteenth the prince of the Mastema was bound' — no setting/placing
- **ወየዐልዉ** [MEDIUM | segmentation] — proposed 'and they are exalted' — 91 104:10 — Charles 'sinners will alter and pervert the words of righteousness'; form is from ዐለወ 'to alter/pervert', not ዐልዐ 'to be exalted' — 'they are exalted' is the neighbouring homograph's sense
- **ወያነሥኡ** [MEDIUM | segmentation] — proposed 'he raises up' — 91 56:7 — form is plural (ያነሥኡ, 'they raise up'), Charles 'they shall begin to fight among themselves'; proposed singular 'he raises up' asserts a number the form does not carry
- **ዐሰይክሙኒ** [MEDIUM | segmentation] — proposed 'Jesse' — 92 43:2 — Charles 'For good ye have requited me with evil; you have stolen from me the silver cup'; form is the 2pl verb 'you have requited me' (ዐሰየ 'repay'), not the proper name 'Jesse', which the verse does not support
- **ይርዕዩ** [MEDIUM | segmentation] — proposed 'they see' — 91 89:72; 90:1; 90:5 — all three verses are shepherd-pasturing contexts (Charles 'the shepherds pastured', 'undertook the pasturing'); form is from ረዐየ 'to pasture', not ርእየ 'see'
- **ጸራኅከ** [MEDIUM | segmentation] — proposed 'enemy' — 91 65:5 — Charles 'Why hast thou cried unto me with a bitter cry'; form is the verb ጸራኅከ 'you cried out' (cf. following token ጽራኀ 'cry'), not the noun 'enemy'
- **ሖሪ** [MEDIUM | segmentation/one-edit] — proposed 'he went' — 92 31:30 — addressed to Rebecca, Charles 'Go with Jacob thy son'; form is the 2fs imperative 'go!', not 3ms past 'he went' — wrong person and mood
- **ሞትኩ** [MEDIUM | segmentation/one-edit] — proposed 'your death' — 92 35:20 — speaker speaks of her own death, Charles 'the day I die'; form is 1st person ሞትኩ 'my death / I die' (-ኩ), not 2nd person 'your death' (-ከ)
- **ርኢኬ** [MEDIUM | segmentation/one-edit] — proposed 'I saw' — 91 9:6 — Charles 'Thou seest what Azazel hath done', addressed to Enoch; form is 2ms ርኢከ 'you saw', not 1sg ርኢኩ 'I saw' — wrong person
- **ባላን** [MEDIUM | segmentation/one-edit] — proposed 'Bilhah' — 92 13:6 and 92 32:30 — at 13:6 the token is in a tree list (Charles 'oaks and ilexes and terebinths') and at 32:30 Charles 'they buried her beneath the city under the oak of the river'; there ባላን is 'oak', not 'Bilhah' (the name fits only 33:3, 33:8, 34:15)
- **ተሐውሩ** [MEDIUM | segmentation/one-edit] — proposed 'they go about' — 91 98:10 and 92 7:35 — both verses address the hearers in the 2nd person plural (Charles 98:10 'ye shall depart and die', 7:35 'ye will go'); proposed 'they go about' asserts a 3rd person the form does not carry in either verse
- **አንበሪ** [MEDIUM | segmentation/one-edit] — proposed 'he set, laid down' — 91 60:7 — Charles: 'on that day were two monsters parted, a female monster named Leviathan to dwell in the abysses of the ocean'; no setting/laying-down act attaches to the form, which stands between 'two monsters' and 'female' in the monster description
- **አእመሮሙ** [MEDIUM | segmentation/one-edit] — proposed 'they knew them' — 92 15:30 — Charles: 'because He knew them, but He chose Israel to be His people'; the subject is God singular ('he knew them'), not plural 'they knew them'
- **አውግረ** [MEDIUM | segmentation/one-edit] — proposed 'the hills' — 91 10:12 — Charles: 'bind them fast for seventy generations in the valleys of the earth'; the form in በመትሕተ … ምድር is the valleys/low parts of the earth, not 'the hills'
- **ኤር** [MEDIUM | segmentation/one-edit] — proposed 'Ur' — 92 44:34 — Charles: 'two sons of Judah died, Er and Onan'; the form is Judah's son Er, not the place Ur
- **እኅቱ** [MEDIUM | segmentation/one-edit] — proposed 'sister' — 92 4:33 — Charles: Noah's wife Emzara was 'the daughter of Rakeel, the daughter of his father's brother'; the form at this slot is not 'his sister' (the sister uses at 92 4:9 and 92 4:11 do not save it)
- **ወሑሩ** [MEDIUM | segmentation/one-edit] — proposed 'and they went' — 91 91:19 — Charles: 'walk in the paths of righteousness, and walk not in the paths of violence'; 91 94:4 — 'walk in the paths of peace'; in both the form is the plural imperative 'walk!', addressed to the sons, not past 'they went'
- **ወመሐሉ** [MEDIUM | segmentation/one-edit] — proposed 'and he swore' — 92 6:10 — Charles: 'Noah and his sons swore that they would not eat any blood'; the -u form is plural 'they swore', not 'he swore'
- **ወምድሩ** [MEDIUM | segmentation/one-edit] — proposed 'and earth' — 91 14:10 — Charles: of the crystal house, 'its groundwork was of crystal'; the form is the house's ground/floor (ምድሩ), not 'earth'
- **ወርዕዱ** [MEDIUM | segmentation/one-edit] — proposed 'and he trembled' — 91 89:34 — Charles: 'when they saw it they feared and trembled at its presence'; the -u form is plural 'they trembled', not 'he trembled'
- **ወበዓለ** [MEDIUM | segmentation/one-edit] — proposed 'world' — 92 1:14 — Charles: 'they will go astray as to new moons and sabbaths and festivals and jubilees'; 92 6:21 — 'it is the feast of weeks and the feast of firstfruits'; 92 23:19 — 'feasts and months and Sabbaths and jubilees'; 92 49:22 — 'the festival of unleavened bread'; in every occurrence the form is በዓለ 'feast/festival', not 'world' (ዓለም)
- **ወታአምሩ** [MEDIUM | segmentation/one-edit] — proposed 'and they appear' — 92 3:19 — Charles, the serpent to the woman: 'ye will be as gods, and ye will know good and evil'; the form is 2nd-plural 'and ye will know' (አምረ), not 'and they appear'
- **ወኀብስተ** [MEDIUM | segmentation/one-edit] — proposed 'and bread' — 92 29:15 — Charles lists what Jacob sent his father: 'clothing and food and meat and drink and milk and butter and cheese and some dates of the valley'; the form stands with following ሐሊብ 'milk' as the cheese item — there is no 'bread' in the verse
- **ወኅብሩ** [MEDIUM | segmentation/one-edit] — proposed 'and together' — 91 106:10 — Charles: 'the colour of his body is whiter than snow and redder than the bloom of a rose'; the form is 'and his colour' (ኅብር, hue/colour) governing ይጸዐዱ 'is white', not 'and together'
- **ወነገፉ** [MEDIUM | segmentation/one-edit] — proposed 'and he shook off' — 91 69:29 — Charles: 'the word of that Son of Man shall go forth and be strong before the Lord of Spirits'; the form is the noun 'and his word' (ነገር + suffix) between 'shall go forth' and 'shall be strong', not the verb 'and he shook off'
- **ወኢያአምር** [MEDIUM | segmentation/one-edit] — proposed 'he knows' — 92 3:16 — Charles: 'he was naked and knew it not'; 92 21:1 — Abraham: 'I am become old and know not the day of my death'; 92 26:1 — Isaac: 'I know not the day of my death'; in all three the form carries the negative ኢ- ('does/did not know'), which the gloss 'he knows' drops
- **ወኢይትረአዩ** [MEDIUM | segmentation/one-edit] — proposed 'appear' — 91 80:6 — Charles: the stars 'shall alter their orbits and tasks and not appear at the seasons prescribed to them'; the form carries the negative ኢ- ('and they do not / shall not appear'), which the gloss 'appear' drops
- **ወእባርካ** [MEDIUM | segmentation/one-edit] — proposed 'and he blesses' — 92 15:16 — Charles, God speaking: 'I shall bless her and give thee a son by her'; the form is 1st-person 'and I will bless (her)', not 3rd-person 'and he blesses'
- **ወየሐድስ** [MEDIUM | segmentation/one-edit] — proposed 'and they renew' — 92 22:15 — Charles: 'and may He renew His covenant with thee'; the form is 3rd-singular jussive with God as subject, not plural 'and they renew'
- **ወይዘፍን** [MEDIUM | segmentation/one-edit] — proposed 'and they dance' — 92 17:4 — Charles: 'Sarah saw Ishmael playing and dancing'; the subject is Ishmael singular and the form (no plural -u) is 'and he dances/plays', not plural 'and they dance'
- **ወደቁ** [MEDIUM | segmentation/one-edit] — proposed 'he fell' — 92 34:6 — Charles: 'he arose from his house, he and his three sons and all the servants of his father and his own servants, and he went against them'; the form at this slot is 'and his servants' (ደቀ አቡሁ ወ+ደቅ+ኡ), not 'he fell'
- **ወደይ** [MEDIUM | segmentation/one-edit] — proposed 'he put, cast' — 91 10:5 — Charles, in the series of commands to the angel: 'place upon him rough and jagged rocks and cover him with darkness'; the form is the imperative 'and place/cast!', not 3rd-person past 'he put, cast'
- **ወጎሕ** [MEDIUM | segmentation/one-edit] — proposed 'and it dawned' — 92 2:2 — Charles, in the first-day creation list: 'He created the abysses and the darkness, eventide and night, and the light, dawn and day'; the form is the noun 'dawn' in that list, not the verb 'and it dawned'
- **ወጠሌ** [MEDIUM | segmentation/one-edit] — proposed 'dew' — 92 14:9 — Charles: 'Take me a heifer of three years and a goat of three years and a sheep of three years and a turtle-dove and a pigeon'; the form, marked 'of three years' like the other animals, is the kid/goat (ጠሌ), not 'dew' (ጠል)
- **ዐርጉ** [MEDIUM | segmentation/one-edit] — proposed 'he ascended, went up' — 92 2:4 — Charles: 'the waters were divided on that day — half of them went up above and half of them went down below the firmament'; the -u form is plural 'they went up', not 'he ascended'
- **ዐዘቅተ** [MEDIUM | segmentation/one-edit] — proposed 'wells' — 92 16:11 and passim — Charles: 'he dwelt at the Well of the Oath'; 92 17:12 — 'she saw a well of water'; 92 24:20/25 — 'they digged another well'; in all 12 occurrences the form is the singular construct 'well of', not the plural 'wells'
- **ዔር** [MEDIUM | segmentation/one-edit] — proposed 'Ur' — 92 41:3 — Charles: 'this Er, the first-born of Judah, was wicked and the Lord slew him'; the form is the personal name Er, not the place Ur
- **ዕፃሁ** [MEDIUM | segmentation/one-edit] — proposed 'his worm' — 92 8:12 — Charles: 'there came forth on the writing, as Shem's lot, the middle of the earth which he should take as an inheritance'; the form at this slot is 'his lot' in the division of the earth, not 'his worm'
- **ዘበ** [MEDIUM | segmentation/one-edit] — proposed 'which (is) in heaven' — 92 22:14 — Charles: 'that thou mayest be forgiven all thy transgressions and thy sins of ignorance' (ዘበ ኢያእምሮ, 'which in ignorance'); 92 36:6 — Charles: 'I worshipped Him and served Him in righteousness and in joy' (ዘበ ጽድቅ, 'in righteousness'); neither occurrence contains 'heaven' — that sense belongs to the compound ዘበሰማይ, not to bare ዘበ
- **የሀባ** [MEDIUM | segmentation/one-edit] — proposed 'that they give' — 92 19:9 — Charles: 'God had said that He would give it to him and to his seed after him'; 92 25:17 — 'as He said He would give it to Abraham and to his seed after him'; in both the subject is God singular ('that He give'), not plural 'that they give'
- **የሀብ** [MEDIUM | segmentation/one-edit] — proposed 'that they give' — 92 30:7 — Charles: 'if there is any man who wisheth in Israel to give his daughter or his sister to any man of the seed of the Gentiles, he shall surely die'; the subject is the singular man, not plural 'they give'
- **የኀድሩ** [MEDIUM | segmentation/one-edit] — proposed 'dwells, abides' — 91 37:2 and passim — Charles throughout: 'those who dwell on the earth' (e.g. 91 38:2, 91 40:6-7, 91 54:9, 91 92:1 'my children who shall dwell on the earth'); the -u form is plural 'they dwell' in all 25 occurrences, not singular 'dwells, abides'
- **ይሚጥዎሙ** [MEDIUM | segmentation/one-edit] — proposed 'he turns them over' — 92 23:20 — Charles: 'they will stand with bows and swords and war to turn them back into the way'; the subject is plural ('they turn them back'), not singular 'he turns them over'
- **ይበርሁ** [MEDIUM | segmentation/one-edit] — proposed 'he shines, he gives light' — 91 108:15 — Charles: 'the sinners shall cry aloud and see them resplendent, and they indeed shall go where days and seasons are prescribed for them'; the form, parallel to following ወየሐውሩ 'and they go', is plural 'they shine', not 'he shines'
- **ይትረአዩ** [MEDIUM | segmentation/one-edit] — proposed 'it is seen, it appears' — 91 93:6 — Charles: 'visions of the holy and righteous shall be seen'; the subject is the plural 'visions' and the -u form is 'they are seen', not singular 'it is seen, it appears'
- **ይትገበሩ** [MEDIUM | segmentation/one-edit] — proposed 'he works, he labors' — 91 48:3 — Charles: 'before the stars of the heaven were made, His name was named'; the form is passive plural 'were made/created', not active singular 'he works, he labors'; 91 108:6 — 'the things that shall be' (perverted things spoken of the prophets), again plural passive, not 'he works'
