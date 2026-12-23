# Remaining Charles-alignment MEDIUMs — research round (2026-12-22)

Kit's order (2026-12-22 ~17:18 PT): "begin a parallel round of research for the remaining mediums", and (~17:20 PT): "Please group them by the reason why they're medium in the report."

**Population.** Population B MEDIUM candidates resting on exactly ONE alignment event (unique_remainder_n + contested_n = 1) in `charles_alignment_candidates.csv`: **2,095 forms**. Candidates only — nothing in this round applies anything to any table. The live DB was opened read-only throughout.

**Method.** Four independent routes, in the briefed order of strength: (1) stem/lexicon — the form's own Dillmann entry, reached by the gloss batches' affix stripping (proclitics, person prefixes, suffixes, construct -t) at a strict locus (the stripped base must be the entry's headword, a fold-twin of it, a listed variant, or a body attestation sharing the root skeleton); the entry's sense is read through the layer's independent (non-Charles) English glosses at that entry, headword gloss first. Fold-ambiguous loci (ሀለወ 'is' vs አለወ 'transgress') are detected and neutralised. (2) all-occurrence fit — whether Charles uses the candidate word at every other verse where the form occurs. (3) parallel text — for Jubilees forms, the best Genesis/Exodus parallel by English content overlap (J ≥ 0.30), checking the candidate in the KJV parallel and in the Hebrew glosses (BDB) of that verse. (4) paradigm family — independently glossed forms sharing a close stem. A route that merely fails to contradict is not corroboration; classification rules are mechanical and stated in the CSV's route/evidence columns.

**Validation.** The pass's segment machinery was re-run against the pre-apply layer (the 143 charles-alignment rows backed out) and reproduced all 9,328 candidate rows — event counts and candidate words — with **0 mismatches**, so the per-occurrence diagnostics behind the reason taxonomy are the pass's own.

**Coverage.** Routes 1, 2 and 4 ran over all 2,095 forms. Route 3 applies only to forms occurring in Jubilees (1324 of 2,095, 63%); a confident parallel was found for 405 of them (31% of Jubilees forms). Enoch has no parallel-text route: the Greek fragments are not held in the project's tables. No route was sampled.

## Why each form is a single-event MEDIUM — the reason taxonomy

Every form carries exactly one primary `medium_reason` (the circumstance that most limits its evidence); secondary circumstances are noted in its CSV row.

- **proper_name** (174 forms) — the candidate is a proper-name identification — identity evidence, not sense evidence; names are grouped apart.
- **formulaic_context** (185 forms) — the single alignment event sits in a formulaic verse (dating formula, genealogy, or numeric/list context), where the word order is mechanical and a pairing tests sense only weakly.
- **hapax** (1070 forms) — the form occurs exactly once in books 91/92 — no second verse exists against which the candidate could ever have been checked.
- **single_yield_no_english** (12 forms) — the form occurs again, but every other occurrence verse has no English text, so no further alignment was possible there.
- **single_yield_no_anchors** (54 forms) — other occurrence verses have English, but no anchor token consumed any English word there, leaving each such verse one unanchored segment whose counts mismatched.
- **positional_pairing** (485 forms) — the single event paired the form by position alone inside a segment of two or more unknowns; its other occurrences, where they exist, died in mismatched segments.
- **single_yield_segment_mismatch** (115 forms) — the event itself was a segment-level unique remainder (one unknown, one unaccounted word), but every other occurrence sat in a segment whose counts mismatched.

## Results

| class | forms |
|---|---|
| CORROBORATED | 360 |
| REFINED | 27 |
| CONTRADICTED | 327 |
| UNRESOLVED | 1381 |

Class × reason:

| reason | CORROBORATED | REFINED | CONTRADICTED | UNRESOLVED | total |
|---|---|---|---|---|---|
| proper_name | 35 | 0 | 27 | 112 | 174 |
| formulaic_context | 29 | 0 | 23 | 133 | 185 |
| hapax | 133 | 5 | 172 | 760 | 1070 |
| single_yield_no_english | 5 | 0 | 2 | 5 | 12 |
| single_yield_no_anchors | 14 | 2 | 7 | 31 | 54 |
| positional_pairing | 114 | 17 | 82 | 272 | 485 |
| single_yield_segment_mismatch | 30 | 3 | 14 | 68 | 115 |

Per-route yields (a route "fires" when it returns a verdict at all):

- lexicon: match 149, synonym-family 14, Latin-only match 14, mismatch 425, fold-ambiguous 3, no locus/bridge 1490
- paradigm: match 231, synonym-family 13, mismatch 492, no close relative 1359
- all-occurrence fit: candidate at every other occurrence 350, at some 139, at none 322, not applicable (hapax) 1284
- parallel text (Jubilees forms only): support 226, parallel found but candidate absent 179, no confident parallel 919

## Batch list for ruling — CORROBORATED + REFINED, grouped by reason

Within each group: form — Charles candidate (→ refined wording where REFINED) [class · deciding route] — evidence (example refs).

### proper_name — 35 forms for ruling

_the candidate is a proper-name identification — identity evidence, not sense evidence; names are grouped apart._

- **ለሌዊ** — 'levi' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base ሌዊ (ለ+) = Dillmann n10204, ሌዊ 'Levi'; fit: candidate recurs in 2/2 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 45:16) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ለማቱሳላ** — 'methuselah' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 7:38 ↔ 2 29:35 (J=0.31, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 7:38) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ለሳራ** — 'sarah' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 5/5 other occurrence verses; parallel: 92 16:12 ↔ 1 21:1 (J=0.44) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 16:19) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×5)]
- **ለአኪተ** — 'rachel' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 28:3 ↔ 1 29:24 (J=0.38, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 33:2) [secondary: event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ለዔሳው** — 'esau' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 9/9 other occurrence verses; parallel: 92 19:19 ↔ 1 27:1 (J=0.32) +KJV word; 92 27:1 ↔ 1 27:42 (J=0.42) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 35:18) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×8, no anchors×1)]
- **ሌዊሃ** — 'levi' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base ሌዊ (+ሃ) = Dillmann n10204, ሌዊ 'Levi'; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 31:31 ↔ 2 2:24 (J=0.31, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 31:31) [secondary: event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **መስጴጦምያ** — 'mesopotamia' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; paradigm: ዘመስጴጦምያ 'of Mesopotamia' via መስጴጦምያ [match]; fit: candidate recurs in 5/5 other occurrence verses; parallel: 92 27:10 ↔ 1 28:2 (J=0.65, candidate absent); 92 27:12 ↔ 1 28:5 (J=0.65, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 27:12) [secondary: event verse is a genealogy/list; event verse is a genealogy/list; event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×5)]
- **ርእየት** — 'rachel' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; paradigm: ርእየ 'he saw' via ርእየ; በርእየ 'to see' via ርእየ; አርእዮ 'I show' via ርእ [mismatch]; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 28:17) [secondary: event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ሰናኦር** — 'shinar' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 10:27) [secondary: event verse is a dating formula; event verse is a dating formula; event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×3)]
- **ሴም** — 'shem' [CORROBORATED · name-identity] — lexicon [mismatch/headword/bridge-majority]: base ሴም (identity) = Dillmann n10364, ወሴም 'and Shem'; fit: candidate recurs in 5/5 other occurrence verses; parallel: 92 7:9 ↔ 1 9:23 (J=0.56) +KJV word; 92 7:12 ↔ 1 9:27 (J=0.88) +KJV word; 92 7:18 ↔ 1 10:22 (J=0.38) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 7:12) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×4, no anchors×1)]
- **ሴኬም** — 'shechem' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 30:2 ↔ 1 34:2 (J=0.32) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 30:2) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×1)]
- **በኬብሮን** — 'hebron' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 22:3) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×1)]
- **ባላንሃ** — 'bilhah' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 33:2) [secondary: event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ቤቴል** — 'bethel' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 6/6 other occurrence verses; parallel: 92 13:5 ↔ 1 12:8 (J=0.37, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 31:30) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×5, no anchors×1)]
- **ታራ** — 'terah' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 12:14 ↔ 1 11:28 (J=0.43) +KJV word; 92 12:15 ↔ 1 11:31 (J=0.44) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 12:14) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×2, no anchors×1)]
- **ንፍታሌም** — 'naphtali' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 44:30 ↔ 1 46:24 (J=0.4) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 44:30) [secondary: event verse is a genealogy/list; event verse is a genealogy/list; event order-paired inside a 8-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **አሞሬዎን** — 'amorites' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 34:5) [secondary: event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **አሱር** — 'asshur' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 9:6) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **አቤሜሌክ** — 'abimelech' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 24:8 ↔ 1 26:1 (J=0.47) +KJV word; 92 24:13 ↔ 1 26:11 (J=0.33) +KJV word; 92 24:17 ↔ 1 26:16 (J=0.31) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 24:8) [secondary: event verse is a dating formula; event verse is a dating formula; event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ኤውፍራጢስ** — 'euphrates' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 14:18 ↔ 1 15:18 (J=0.42) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 9:4) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **እምእስራኤል** — 'israel' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base እስራኤል (እም+) = Dillmann n10753, እስራኤል 'Israel'; paradigm: እስራኤልኒ 'Israel also' via እስራኤል; ዘእስራኤል 'that Israel' via እስራኤል; ወለእስራኤል 'and to Israel' via እስራኤል [match]; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 30:13 ↔ 1 34:9 (J=0.3, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 30:13) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ካራን** — 'haran' [CORROBORATED · name-identity] — lexicon [mismatch/headword/bridge-majority]: base ካራን (identity) = Dillmann n10990, ወካራን 'and Haran'; Latin core: city; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 12:15 ↔ 1 11:31 (J=0.44) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 35:10) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×1)]
- **ወሄኖክ** — 'enoch' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 19:24) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ወለአዳም** — 'adam' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base አዳም (ወ+ለ+) = Dillmann n5879,5886, አዳም 'Adam'; Latin core: good, grace, man; paradigm: ወአዳምኒ 'and Adam also' via አዳም [match]; fit: single occurrence — no cross-verse check possible; name recurs as the same name at every occurrence / lexicon name entry (92 3:30) [secondary: also hapax (single occurrence); event was a segment-level unique remainder]
- **ወለገሞራ** — 'gomorrah' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base ገሞራ (ወ+ለ+) = Dillmann n8316, ገሞራ 'Gomorrah'; fit: single occurrence — no cross-verse check possible; name recurs as the same name at every occurrence / lexicon name entry (92 16:5) [secondary: also hapax (single occurrence); event order-paired inside a 2-unknown segment]
- **ወበሲኦል** — 'sheol' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base ሲኦል (ወ+በ+) = Dillmann n2866, ሲኦል 'Sheol'; Latin core: heart; fit: single occurrence — no cross-verse check possible; name recurs as the same name at every occurrence / lexicon name entry (92 5:14) [secondary: also hapax (single occurrence); event was a segment-level unique remainder]
- **ወንፍታሌም** — 'naphtali' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 44:27) [secondary: event verse is a genealogy/list; event verse is a genealogy/list; event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ወኖኅሃ** — 'noah' [CORROBORATED · name-identity] — lexicon [match/headword/headword-gloss]: base ኖኅ (ወ++ሃ) = Dillmann n10664, ኖኅ 'Noah'; paradigm: ወኖምነ 'and we slept' via ወኖ [mismatch]; fit: single occurrence — no cross-verse check possible; name recurs as the same name at every occurrence / lexicon name entry (92 19:27) [secondary: also hapax (single occurrence); event order-paired inside a 3-unknown segment]
- **ወዔሳውሃ** — 'esau' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 19:13) [secondary: event verse is a dating formula; event verse is a dating formula; event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ወያዕቆብሰ** — 'jacob' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 28:3 ↔ 1 29:24 (J=0.38, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 19:13) [secondary: event verse is a dating formula; event verse is a dating formula; event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×1)]
- **ወይስማዔል** — 'ishmael' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 17:2) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ያሬድ** — 'jared' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (91 37:1) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×1)]
- **ጌራሮሃ** — 'gerar' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 24:8 ↔ 1 26:1 (J=0.47) +KJV word; 92 24:12 ↔ 1 26:6 (J=0.33) +KJV word; name recurs as the same name at every occurrence / lexicon name entry (92 24:8) [secondary: event verse is a dating formula; event verse is a dating formula; event order-paired inside a 3-unknown segment; other occurrences yielded nothing (no anchors×1)]
- **ጸውዐት** — 'jacob' [CORROBORATED · name-identity] — lexicon [mismatch/headword/headword-gloss]: base ጸውዐ (+ት) = Dillmann n9470, ጸውዕ 'a call'; Latin core: call, heart; fit: candidate recurs in 2/2 other occurrence verses; name recurs as the same name at every occurrence / lexicon name entry (92 25:1) [secondary: event verse is a dating formula; event verse is a dating formula; event order-paired inside a 11-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ጽዮን** — 'zion' [CORROBORATED · name-identity] — lexicon: no usable entry locus / no English bridge; paradigm: በጽዮን 'in Zion' via ጽዮን [match]; fit: candidate recurs in 4/4 other occurrence verses; parallel: 92 1:28 ↔ 2 34:23 (J=0.32, candidate absent); name recurs as the same name at every occurrence / lexicon name entry (92 8:19) [secondary: event order-paired inside a 6-unknown segment; other occurrences yielded nothing (segment mismatch×4)]

### formulaic_context — 29 forms for ruling

_the single alignment event sits in a formulaic verse (dating formula, genealogy, or numeric/list context), where the word order is mechanical and a pairing tests sense only weakly._

- **ለቀላይ** — 'abyss' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ቀላይ (ለ+) = Dillmann n3228, ቀላይ 'depth, abyss'; Latin core: mercy, sea; fit: candidate recurs in 1/2 other occurrence verses (92 48:14) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ሠራዕኩ** — 'ordained' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ዘሠራዕኩ 'that I ordained' via ሰራአኩ [match]; fit: single occurrence — no cross-verse check possible (92 50:4) [secondary: also hapax (single occurrence); event order-paired inside a 3-unknown segment]
- **ራብዕት** — 'fourth' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ራብዕ (+ት) = Dillmann n2186, ራብዕ 'fourth'; Latin core: part; paradigm: ወበራብዕት 'and on the fourth' via ራብዕ [match]; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 2:8 ↔ 1 1:17 (J=0.33, candidate absent) (91 72:7) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **ስድስተ** — 'six' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 19:12 ↔ 1 25:2 (J=0.46, candidate absent) (92 4:21) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×1, no anchors×1)]
- **ቀይሕ** — 'red' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 89:9) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **በታሕቴሆሙ** — 'beneath' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ታሕቴ (በ++ሆሙ) = Dillmann n12251, ታሕተ 'under, beneath'; fit: single occurrence — no cross-verse check possible (92 48:14) [secondary: also hapax (single occurrence); event order-paired inside a 3-unknown segment]
- **በኆኅት** — 'portal' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 4/4 other occurrence verses (91 74:6) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×4)]
- **ባረክዎ** — 'blessed' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 27:5) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×3)]
- **ንሣእ** — 'take' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይንሣእ 'that he take away' via ንሣእ; ወእንሣእ 'and I will take' via ንሣእ; ወኢትንሣእ 'and do not take' via ንሣእ [match]; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 14:9 ↔ 1 15:9 (J=0.62) +KJV word (92 14:9) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×2)]
- **አስይፍተ** — 'swords' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አስይፍ 'swords' via ስይፍ [match]; fit: single occurrence — no cross-verse check possible (92 34:6) [secondary: also hapax (single occurrence); event order-paired inside a 5-unknown segment]
- **አእላፋት** — 'thousands' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 71:13) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **አፈ** — 'mouth' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በአፈ 'by / in the mouth of' via አፈ; እምአፈ 'mouth of' via አፈ; ወአፈዮ 'and he entrusted (it)' via አፈ [match]; fit: candidate recurs in 3/3 other occurrence verses (92 3:28) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **ኢዮቤልው** — 'jubilee' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 45:1) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **እምንዋሙ** — 'sleep' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 3:6 ↔ 1 2:23 (J=0.37, candidate absent) (92 40:1) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **ኪዳን** — 'covenant' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኪዳነ 'covenant of' via ኪዳ; ኪዳንየ 'my covenant of' via ኪዳ [match]; fit: candidate recurs in 5/5 other occurrence verses; parallel: 92 6:16 ↔ 1 9:13 (J=0.31) +KJV word (92 6:17) [secondary: event order-paired inside a 15-unknown segment; other occurrences yielded nothing (segment mismatch×5)]
- **ወበሣልስ** — 'third' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሣልስ (ወ+በ+) = Dillmann n1693, ሣልስ 'third'; Latin core: day, part; paradigm: ወበሣልስተ 'and on the third' via ሣልስ [match]; fit: candidate recurs in 2/2 other occurrence verses (92 33:21) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×2)]
- **ወበራብዕ** — 'fourth' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ራብዕ (ወ+በ+) = Dillmann n2186, ራብዕ 'fourth'; Latin core: part; paradigm: ወበራብዕት 'and on the fourth' via በራብአ [match]; fit: candidate recurs in 2/3 other occurrence verses (92 13:17) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×2, no anchors×1)]
- **ወበሳብዕ** — 'seventh' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (92 34:10) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×3)]
- **ወተወለድከ** — 'born' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ተወለድከ (ወ+) = Dillmann n6432, ተወልደ 'he was born'; Latin core: day; fit: single occurrence — no cross-verse check possible (92 47:1) [secondary: also hapax (single occurrence); event order-paired inside a 11-unknown segment]
- **ወትእልፊተ** — 'ten' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 71:13) [secondary: event order-paired inside a 4-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **ወውሉዶሙ** — 'sons' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ውሉዶሙ 'their sons / children' via ውሉዶሙ; በውሉዶሙ 'in their children' via ውሉዶሙ; ወውሉዶሙኒ 'their sons / children' via ውሉዶሙ [match]; fit: candidate recurs in 4/4 other occurrence verses; parallel: 92 44:18 ↔ 1 46:15 (J=0.42) +KJV word (92 44:18) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×4)]
- **ወዓመት** — 'year' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ዓመት (ወ+) = Dillmann n6940, ዓመት 'year'; Latin core: year; paradigm: አመ 'when' via አመ; ዓመ 'year' via ዓመ; ለአመ 'until when' via አመ [match]; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 19:7 ↔ 1 5:20 (J=0.31) +KJV word (92 6:17) [secondary: event order-paired inside a 15-unknown segment; other occurrences yielded nothing (segment mismatch×3)]
- **ወይወፅኡ** — 'go' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ወፅኡ (ወ+ይ~) = Dillmann n6870, ወፅአ 'he went out'; Latin core: heart, spirit, war; paradigm: ወፅኡ 'and they went out' via ወፅኡ [match]; fit: candidate recurs in 0/2 other occurrence verses; parallel: 92 46:13 ↔ 2 1:10 (J=0.31, candidate absent) (91 71:8) [secondary: event was a segment-level unique remainder; other occurrences yielded nothing (segment mismatch×2)]
- **ወጸውዖሙ** — 'called' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ጸውዖሙ (ወ+) = Dillmann n9470, ጸውዕ 'a call'; Latin core: call, heart; fit: candidate recurs in 1/2 other occurrence verses (92 40:1) [secondary: event order-paired inside a 3-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ወ፫ወርኀ** — 'months' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 78:16) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×2)]
- **ዘሕይወተ** — 'life' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ሕይወተ (ዘ+) = Dillmann n944, ሕይወት 'life'; Latin core: life, water; paradigm: ሕይወተ 'life of' via ሕይወ; ወሕይወተ 'and life' via ሕይወ; ዘሕይወት 'that life' via ሕይወ [match]; fit: single occurrence — no cross-verse check possible (92 12:12) [secondary: also hapax (single occurrence); event order-paired inside a 5-unknown segment]
- **ዘሣልስ** — 'third' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሣልስ (ዘ+) = Dillmann n1693, ሣልስ 'third'; Latin core: day, part; paradigm: ወበሣልስተ 'and on the third' via ሣልስ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 24:1 ↔ 1 25:11 (J=0.41, candidate absent) (92 24:1) [secondary: also hapax (single occurrence); event order-paired inside a 5-unknown segment]
- **ዘትእዛዛት** — 'commandment' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ትእዛዛት (ዘ+) = Dillmann n5845, በትእዛኡ 'his commandment'; Latin core: law; paradigm: ትእዛዛተ 'commandments of' via ትእዛዛ; ትእዛዛቲሁ 'his commandments' via ትእዛዛ; ወትእዛዛቲሁ 'and his commandments' via ትእዛዛ [match]; fit: single occurrence — no cross-verse check possible (92 6:30) [secondary: also hapax (single occurrence); event order-paired inside a 4-unknown segment]
- **ጥበ** — 'day' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 17:1 ↔ 1 21:8 (J=0.32) +KJV word (92 17:1) [secondary: event order-paired inside a 2-unknown segment; other occurrences yielded nothing (segment mismatch×1)]

### hapax — 138 forms for ruling

_the form occurs exactly once in books 91/92 — no second verse exists against which the candidate could ever have been checked._

- **ለሃይማኖት** — 'faith' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሃይማኖት (ለ+) = Dillmann n79,5483, ሃይማኖት 'faith'; Latin core: faith; paradigm: ወኢሃይማኖት 'and without faith' via ሃይማኖ [match]; fit: single occurrence — no cross-verse check possible (91 61:4) [secondary: event order-paired inside a 8-unknown segment]
- **ለምሥዋዕ** — 'altar' [CORROBORATED · paradigm] — lexicon [latin_match/headword/latin]: base ምሥዋዕ (ለ+) = Dillmann n1913; Latin core: altar, sacrifice; paradigm: ወምሥዋዒሆሙ 'and their altars' via ምስዋአ [match]; fit: single occurrence — no cross-verse check possible (92 49:20) [secondary: event order-paired inside a 4-unknown segment]
- **ለብዙኃን** — 'many' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ብዙኃን (ለ+) = Dillmann n4102, ብዙኅ 'in much'; Latin core: heart, long, many; paradigm: ብዙኃ 'many (of)' via ብዙኃ; ብዙኃት 'many (of)' via ብዙኃ; ብዙኃነ 'many' via ብዙኃ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 15:6 ↔ 1 17:4 (J=0.5) +KJV word (92 15:6) [secondary: event was a segment-level unique remainder]
- **ለብዝኅ** — 'multitude' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ብዝኅ (ለ+) = Dillmann n4103, ብዝኅ 'multitude'; Latin core: part; fit: single occurrence — no cross-verse check possible (92 36:6) [secondary: event order-paired inside a 2-unknown segment]
- **ለትእዛዝ** — 'commandment' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ትእዛዝ (ለ+) = Dillmann n5845, በትእዛኡ 'his commandment'; Latin core: law; paradigm: ትእዛዝየ 'my commandment' via ትእዛዝ; ወትእዛዝከ 'command' via ትእዛዝ; ወትእዛዝየ 'and my command, and my authority' via ትእዛዝ [match]; fit: single occurrence — no cross-verse check possible (92 6:20) [secondary: event order-paired inside a 2-unknown segment]
- **ለጠቢባን** — 'wise' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ጠቢባን (ለ+) = Dillmann n8898, እምጠቢባኒሆሙ 'from the wise'; Latin core: heart, knowledge; fit: single occurrence — no cross-verse check possible (91 98:1) [secondary: event order-paired inside a 5-unknown segment]
- **ለፍኖት** — 'way' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ፍኖት (ለ+) = Dillmann n10027, ፍኖት 'his ways'; Latin core: part, way, wide; paradigm: ፍኖ 'way' via ፍኖ; ፍኖተ 'way of' via ፍኖ; ፍኖቶ 'his way' via ፍኖ [match]; fit: single occurrence — no cross-verse check possible (92 43:21) [secondary: event order-paired inside a 3-unknown segment]
- **ሐዊርየ** — 'went' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ሐዊር 'repraesentare' via ሀዊር; ወሐዊር 'and the procession (going before)' via ሀዊር [match]; fit: single occurrence — no cross-verse check possible (91 13:3) [secondary: event order-paired inside a 3-unknown segment]
- **መጻሕፍቲሁ** — 'books' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: መጻሕፍተ 'books of' via መጻሕፍ; መጻሕፍት 'books' via መጻሕፍ; መጻሕፍትየ 'books' via መጻሕፍ [match]; fit: single occurrence — no cross-verse check possible (92 45:16) [secondary: event order-paired inside a 4-unknown segment]
- **ማያቲሃ** — 'waters' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ማያት 'waters' via ማያ [match]; fit: single occurrence — no cross-verse check possible (91 101:6) [secondary: event order-paired inside a 4-unknown segment]
- **ምግባሪሁ** — 'deeds' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ምግባሪከ 'your (m.) deeds' via ምግባሪ; ምግባሪኪ 'your deeds' via ምግባሪ; ምግባሪሆሙ 'their deeds' via ምግባሪ [match]; fit: single occurrence — no cross-verse check possible (92 23:10) [secondary: event was a segment-level unique remainder]
- **ምግባርየ** — 'deeds' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ምግባር (+የ) = Dillmann n8435, ምግባር 'deeds, works'; Latin core: heart, make; paradigm: ምግባርኪ 'your deeds' via ምግባር; ወእምግባር 'and from the deed' via ምግባር [match]; fit: single occurrence — no cross-verse check possible (92 35:3) [secondary: event was a segment-level unique remainder]
- **ሥልጣናተ** — 'powers' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ሥልጣናተ (identity) = Dillmann n1710, ሥልጣን 'my authority'; Latin core: power; paradigm: ሥልጣናት 'powers, authorities' via ሥልጣና [match]; fit: single occurrence — no cross-verse check possible (91 82:8) [secondary: event order-paired inside a 2-unknown segment]
- **ሥርአቶ** — 'order' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ሥርዓተ 'his ordinance, his order' via ስርአ; ሥርዓቶ 'his ordinance, his order' via ስርአቶ; ወሥርዓቶ 'and his ordinance' via ስርአቶ [match]; fit: single occurrence — no cross-verse check possible (91 80:4) [secondary: event order-paired inside a 3-unknown segment]
- **ሰርከ** — 'evening' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ሰርከ (identity) = Dillmann n2596, ሠርክ 'evening'; Latin core: time; paradigm: ሠርከ 'evening' via ሰር; ዘሰርያ 'of Syria' via ሰር; ይሠርክ 'rises' via ሰር [match]; fit: single occurrence — no cross-verse check possible (92 34:13) [secondary: event order-paired inside a 7-unknown segment]
- **ቀዳሚሆሙ** — 'first' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ቀዳሚ (+ሆሙ) = Dillmann n3618, ቀዳሚ 'first'; Latin core: beginning, first, heart, old; paradigm: ቀዳሚት 'first (f.)' via ቀዳሚ; እምቀዳሚ 'from the first' via ቀዳሚ; እምዘቀዳሚ 'from that first, from the former' via ቀዳሚ [match]; fit: single occurrence — no cross-verse check possible (91 60:8) [secondary: event was a segment-level unique remainder]
- **ቅንዐት** — 'zeal' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በቅንዓት 'with zeal' via ቅንአ [match]; fit: single occurrence — no cross-verse check possible (91 39:2) [secondary: event order-paired inside a 5-unknown segment]
- **በመንፈስክሙ** — 'spirit' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base መንፈስ (በ++ክሙ) = Dillmann n5329, መንፈስ 'spirit'; Latin core: heart, life, man, soul, spirit; paradigm: ወመንፈስ 'and spirit' via መንፈስ; ዘመንፈስ 'that spirit, breath' via መንፈስ [match]; fit: single occurrence — no cross-verse check possible (91 98:7) [secondary: event order-paired inside a 2-unknown segment]
- **በሰረገላቲሆሙ** — 'chariots' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሰረገላ (በ++ሆሙ+ቲ) = Dillmann n2620, ሠረገላ 'chariot'; fit: single occurrence — no cross-verse check possible (92 48:12) [secondary: event order-paired inside a 4-unknown segment]
- **በሰብእ** — 'man' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሰብእ (በ+) = Dillmann n2714, ሰብእ 'men'; Latin core: heart, man, nation; paradigm: እሰብእ 'O man' via ሰብእ; ወሰብእ 'and people' via ሰብእ; እምሰብእ 'O man' via ሰብእ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 6:8 ↔ 1 9:6 (J=0.64) +KJV word (92 6:8) [secondary: event was a segment-level unique remainder]
- **በአዕዋፍ** — 'birds' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አዕዋፍ 'birds' via አአዋፍ; ወአዕዋፍ 'and birds' via ዕዋፍ; ወለአዕዋፍ 'and to birds' via ዕዋፍ [match]; fit: single occurrence — no cross-verse check possible (91 7:5) [secondary: event order-paired inside a 3-unknown segment]
- **በዕበየ** — 'greatness' [CORROBORATED · lexicon] — lexicon [match/fold-headword/headword-gloss]: base ዕበየ (በ+) = Dillmann n44,5647,7167, ዓበየ 'greatness of'; paradigm: አበ 'father' via አበ; ለአበ 'to (your) fathers' via አበ; በሀበ 'near, with' via በአበ [match]; fit: single occurrence — no cross-verse check possible (91 84:2) [secondary: event order-paired inside a 3-unknown segment]
- **በዝኀ** — 'increased' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base በዝኀ (identity) = Dillmann n4097, ወየበዝኅ 'and it increases'; Latin core: heart, part, same, say; fit: single occurrence — no cross-verse check possible (92 42:13) [secondary: event order-paired inside a 5-unknown segment]
- **ተካየድነ** — 'made' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ተካየድነ (identity) = Dillmann n6353, ተካየደ 'he made a covenant, he stipulated'; Latin core: make; fit: single occurrence — no cross-verse check possible (92 14:20) [secondary: event order-paired inside a 2-unknown segment]
- **ትሰትዩ** — 'drink' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወሰትዩ 'and they drank' via ሰትዩ; ይሰትዩ 'who drink' via ሰትዩ; ወይሰትዩ 'and who drink' via ሰትዩ [match]; fit: single occurrence — no cross-verse check possible (91 96:6) [secondary: event was a segment-level unique remainder]
- **ትተከል** — 'planted' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ተከል (ት~) = Dillmann n12858, ተከልከ 'he planted you'; paradigm: ይተከል 'is planted' via ተከል [match]; fit: single occurrence — no cross-verse check possible (91 10:18) [secondary: event order-paired inside a 2-unknown segment]
- **ትትፌሥሑ** — 'rejoice' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይትፌሥሑ 'they rejoice' via ትፌሥሑ; ኢይትፌሥሑ 'they do not rejoice' via ትፌሥሑ; ወትትፌሥሑ 'and they rejoice' via ትትፌሥሑ [match]; fit: single occurrence — no cross-verse check possible (91 98:13) [secondary: event order-paired inside a 2-unknown segment]
- **ትንቢት** — 'prophecy' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ትንቢተ 'prophecy of' via ትንቢ [match]; fit: single occurrence — no cross-verse check possible (92 31:12) [secondary: event order-paired inside a 2-unknown segment]
- **ኀይልኪ** — 'strength' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ኀይል (+ኪ) = Dillmann n4628, ኃያላነ 'strength'; Latin core: heart, power, spirit; paradigm: በኀይል 'with strength, in might' via ሀይል; በኀይልከ 'by your (m.) strength' via ሀይል [match]; fit: single occurrence — no cross-verse check possible (92 35:8) [secondary: event order-paired inside a 5-unknown segment]
- **ነገሥቶ** — 'kings' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ነገሥተ 'kings of' via ነገሥ; ነገሥት 'kings' via ነገሥ; ለነገሥተ 'the kings of' via ነገሥ [match]; fit: single occurrence — no cross-verse check possible (92 34:5) [secondary: event order-paired inside a 6-unknown segment]
- **ነገሮን** — 'told' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ዘነገሮ 'that/what he said' via ነገሮ [match]; fit: single occurrence — no cross-verse check possible (92 29:3) [secondary: event was a segment-level unique remainder]
- **ንሥእ** — 'take' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወኢትንሥእዋ 'and do not take (it) away' via ንሥእ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 18:2 ↔ 1 22:2 (J=0.37) +KJV word (92 18:2) [secondary: event order-paired inside a 4-unknown segment]
- **አብርሃ** — 'lighted' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ብር 'does' via ብር; ብርሃነ 'light of' via ብርሃ; ብርሃን 'light' via ብርሃ [match]; fit: single occurrence — no cross-verse check possible (91 106:2) [secondary: event order-paired inside a 2-unknown segment]
- **አብከ** — 'father' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base አብ (+ከ) = Dillmann n5601,5606, አብ 'father'; Latin core: father, heart, king, law, lord; paradigm: ብከ 'in you' via ብከ; ዐብ 'father' via አብ; ሀብተ 'gift of' via አብ [match]; fit: single occurrence — no cross-verse check possible (91 85:2) [secondary: event order-paired inside a 6-unknown segment]
- **አንብዕየ** — 'tears' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በአንብዓ 'with tears' via አንብአ; በአንብዕ 'with tears' via አንብአ; ወበአንብዕ 'and with tears' via አንብዕ [match]; fit: single occurrence — no cross-verse check possible (91 95:1) [secondary: event order-paired inside a 4-unknown segment]
- **አዋልዲከ** — 'daughters' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አዋልዲሆሙ 'their children' via ዋልዲ; ወአዋልዲሃ 'and her children' via ዋልዲ; ወአዋልዲሆሙ 'and their children' via ዋልዲ [match]; fit: single occurrence — no cross-verse check possible (92 28:25) [secondary: event order-paired inside a 4-unknown segment]
- **ኢትረድ** — 'go' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ትረድ 'you will go down' via ትረድ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 24:9 ↔ 1 26:2 (J=0.7) +KJV word (92 24:9) [secondary: event order-paired inside a 3-unknown segment]
- **ኢትኅድር** — 'dwell' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይኅድር 'he dwells, he inhabits' via ኅድር [match]; fit: single occurrence — no cross-verse check possible (92 10:31) [secondary: event was a segment-level unique remainder]
- **ኢትፈርህዎ** — 'fear' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ፈርህዎ (ኢ+ት~) = Dillmann n9884, ትፈርህ 'you fear'; Latin core: fear, heart; paradigm: ይፈርህዎ 'they fear him' via ፈርህዎ; ኢይፈርህዎ 'they do not fear him' via ፈርህዎ; ወይፈርህዎ 'and they fear him' via ፈርህዎ [match]; fit: single occurrence — no cross-verse check possible (91 101:7) [secondary: event was a segment-level unique remainder]
- **ኢንሰምዐከ** — 'hearken' → 'hear!' [REFINED · lexicon] — lexicon [synonym/headword/headword-gloss]: base ሰምዐ (ኢ+ን~+ከ) = Dillmann n2545, ሰምዑ 'hear!'; Latin core: give, hear, heart, know, take; paradigm: ወኢንሰምዕ 'and we do not hear' via ኢንሰምአ [synonym]; fit: single occurrence — no cross-verse check possible; lexicon sense family agrees; its wording is sharper (92 37:5) [secondary: event order-paired inside a 3-unknown segment]
- **ኢያስተርኢ** — 'seen' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ያስተርኢ 'he appears, is seen' via ያስተር; ወያስተርኢ 'and he appears' via ያስተር; ዘያስተርኢ 'that appears' via ያስተር [match]; fit: single occurrence — no cross-verse check possible (92 7:30) [secondary: event was a segment-level unique remainder]
- **እመስዕ** — 'north' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base መስዕ (እ~) = Dillmann n1314, መስዕ 'north'; fit: single occurrence — no cross-verse check possible (91 77:6) [secondary: event order-paired inside a 3-unknown segment]
- **እምስሕተተ** — 'errors' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ስሕተ (እም+[cst]) = Dillmann n2490,2491, ስሕተ 'error'; Latin core: fall, heart, sin; paradigm: ስሕተተ 'error of' via ስሕተ; ስሕተት 'error' via ስሕተ; ዘስሕተ 'who erred' via ስሕተ [match]; fit: single occurrence — no cross-verse check possible (92 11:17) [secondary: event was a segment-level unique remainder]
- **እምባርኮ** — 'blessing' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ባርኮ 'you blessed' via ባርኮ [match]; fit: single occurrence — no cross-verse check possible (92 25:23) [secondary: event order-paired inside a 6-unknown segment]
- **እምተክለ** — 'plant' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ተክለ (እም+) = Dillmann n4333, ተክል 'plant'; fit: single occurrence — no cross-verse check possible (91 93:10) [secondary: event was a segment-level unique remainder]
- **እምኩሉ** — 'all' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በኩሉ 'in all' via ኩሉ [match]; fit: single occurrence — no cross-verse check possible (92 12:29) [secondary: event order-paired inside a 2-unknown segment]
- **እምዝሙት** — 'fornication' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ዝሙት (እም+) = Dillmann n7524, ዝሙት 'fornication'; Latin core: heart, house; paradigm: ዝሙተ 'fornication of' via ዝሙ; በዝሙት 'in, with fornication, adultery' via ዝሙ; ወዝሙተ 'and fornication' via ዝሙ [match]; fit: single occurrence — no cross-verse check possible (92 7:20) [secondary: event order-paired inside a 2-unknown segment]
- **እንከሰ** — 'therefore' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base እንከሰ (identity) = Dillmann n5753, እንከ 'therefore'; fit: single occurrence — no cross-verse check possible (91 16:4) [secondary: event order-paired inside a 2-unknown segment]
- **እኤዝዞሙ** — 'command' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወይኤዝዞሙ 'and he commands them' via ኤዝዞሙ [match]; fit: single occurrence — no cross-verse check possible (92 1:9) [secondary: event was a segment-level unique remainder]
- **እዜከሮ** — 'remembered' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወኢትዜከሮ 'and you do not remember him' via ዜከሮ [match]; fit: single occurrence — no cross-verse check possible (92 21:2) [secondary: event order-paired inside a 2-unknown segment]
- **እደዊየ** — 'hands' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እደዊሁ 'his hands' via ደዊ; እደዊሃ 'his hands' via ደዊ; እደዊከ 'your (m.) hands' via ደዊ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 13:29 ↔ 1 14:24 (J=0.38, candidate absent) (92 13:29) [secondary: event order-paired inside a 3-unknown segment]
- **እደውየ** — 'hands' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base እደው (+የ) = Dillmann n5893, እደው 'hands'; Latin core: hand; fit: single occurrence — no cross-verse check possible (91 84:1) [secondary: event order-paired inside a 2-unknown segment]
- **እግዚአኦ** — 'lord' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base እግዚአ (+ኦ) = Dillmann n8600,8605, እግዚእ 'lord'; Latin core: lord, name; paradigm: እግዚአ 'lord of' via ግዚአ; እግዚኦ 'O Lord' via እግዚአ; ለእግዚአ 'to lord' via ግዚአ [match]; fit: single occurrence — no cross-verse check possible (92 10:8) [secondary: event was a segment-level unique remainder]
- **ኵልያተ** — 'kidneys' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኵልነ 'all of us' via ኵል; ለኵልነ 'all of us' via ኵል; ወኵልያተ 'kidney of' via ኵልያ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 21:8 ↔ 2 29:13 (J=0.35) +KJV word (92 21:8) [secondary: event order-paired inside a 4-unknown segment]
- **ወሀገሮ** — 'city' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ሀገሮ 'his city' via ሀገሮ [match]; fit: single occurrence — no cross-verse check possible (92 36:10) [secondary: event order-paired inside a 2-unknown segment]
- **ወለሐወ** — 'mourned' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ለሀወት 'to lamentation, to mourning' via ለሀወ [match]; fit: single occurrence — no cross-verse check possible (92 34:13) [secondary: event order-paired inside a 7-unknown segment]
- **ወለምሕረት** — 'mercy' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ምሕረት (ወ+ለ+) = Dillmann n1152, ምሕረት 'mercy, compassion'; Latin core: heart, mercy, see, take, year; fit: single occurrence — no cross-verse check possible (92 35:20) [secondary: event was a segment-level unique remainder]
- **ወለበሊዕ** — 'eat' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በሊዕ 'in eating' via በሊዕ; ለበሊዕ 'to in eating' via ለበሊአ [match]; fit: single occurrence — no cross-verse check possible (92 49:9) [secondary: event order-paired inside a 2-unknown segment]
- **ወለኄራን** — 'good' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኄራን 'good men, the good' via ኄራን; ለኄራን 'to good men, the good' via ለኄራን; ወኄራን 'and good men, the good' via ኄራን [match]; fit: single occurrence — no cross-verse check possible (91 103:9) [secondary: event was a segment-level unique remainder]
- **ወለአሐዱ** — 'one' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base አሐዱ (ወ+ለ+) = Dillmann n5433, አሐዱ 'one'; Latin core: first, other, same; fit: single occurrence — no cross-verse check possible (92 10:10) [secondary: event order-paired inside a 4-unknown segment]
- **ወለወልድ** — 'child' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ወልድ (ወ+ለ+) = Dillmann n6436, አዋልደ 'daughters (of Cain)'; Latin core: child, servant, son; fit: single occurrence — no cross-verse check possible; parallel: 92 15:12 ↔ 1 17:12 (J=0.55) +KJV word (92 15:12) [secondary: event order-paired inside a 2-unknown segment]
- **ወለደቂቁ** — 'sons' → 'children' [REFINED · lexicon] — lexicon [synonym/body-paradigm/bridge-majority]: base ደቂቁ (ወ+ለ+) = Dillmann n7957, ለደቂቁ 'children'; Latin core: child, heart, name, small, son; fit: single occurrence — no cross-verse check possible; parallel: 92 6:15 ↔ 1 10:32 (J=0.36) +KJV word; lexicon sense family agrees; its wording is sharper (92 6:15) [secondary: event order-paired inside a 2-unknown segment]
- **ወልቦሙ** — 'hearts' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ልቦሙ 'their heart' via ልቦሙ; ልቦሙኒ 'his heart' via ልቦሙ; አልቦሙ 'they have no' via ልቦሙ [match]; fit: single occurrence — no cross-verse check possible (91 47:4) [secondary: event was a segment-level unique remainder]
- **ወሑር** — 'go' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ሑር 'go!' via ሑር [match]; fit: single occurrence — no cross-verse check possible (91 15:2) [secondary: event order-paired inside a 3-unknown segment]
- **ወሖር** — 'go' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወሖርከ 'and you (m.) go' via ሖር; ኢሖርክሙ 'you (pl.) did not go' via ሖር; ወኢሖርከ 'and fine silk' via ሖር [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 18:2 ↔ 1 22:2 (J=0.37, candidate absent) (92 18:2) [secondary: event order-paired inside a 4-unknown segment]
- **ወሖርነ** — 'went' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወሖርከ 'and you (m.) go' via ሖር; ኢሖርክሙ 'you (pl.) did not go' via ሖር; ወኢሖርከ 'and fine silk' via ሖር [match]; fit: single occurrence — no cross-verse check possible (92 16:19) [secondary: event order-paired inside a 4-unknown segment]
- **ወመልእዎ** — 'filled' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base መልእዎ (ወ+) = Dillmann n1086, ምልዕት 'full (of)'; Latin core: make; fit: single occurrence — no cross-verse check possible; parallel: 92 24:16 ↔ 1 26:15 (J=0.5) +KJV word (92 24:16) [secondary: event was a segment-level unique remainder]
- **ወመዐት** — 'wrath' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base መዐት (ወ+) = Dillmann n1510,1522, መዓቱ 'his wrath'; Latin core: anger; paradigm: መዓትየ 'my year' via መአት; ወመዓተ 'and wrath of' via ወመአ; ለመዓትየ 'in my wrath' via መአት [match]; fit: single occurrence — no cross-verse check possible (91 39:2) [secondary: event order-paired inside a 5-unknown segment]
- **ወሣዕር** — 'grass' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሣዕር (ወ+) = Dillmann n1937,1942, ሣዕር 'grass'; Latin core: earth; fit: single occurrence — no cross-verse check possible (91 89:28) [secondary: event order-paired inside a 3-unknown segment]
- **ወሥርዐቶሙ** — 'orders' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ሥርዓቶሙ 'their appointed order' via ስርአቶሙ; በበሥርዓቶሙ 'in their own ordinance' via ስርአቶሙ [match]; fit: single occurrence — no cross-verse check possible (91 82:20) [secondary: event order-paired inside a 9-unknown segment]
- **ወረከባ** — 'found' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ረከባ (ወ+) = Dillmann n2262, ረከበ 'he found'; Latin core: fall, find, first, loose, see; fit: single occurrence — no cross-verse check possible (92 33:3) [secondary: event order-paired inside a 7-unknown segment]
- **ወራትዕት** — 'upright' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወራትዓ 'and righteous/upright' via ወራትአ; ወራትዓን 'and righteous/upright' via ወራትአ [match]; fit: single occurrence — no cross-verse check possible (92 36:23) [secondary: event order-paired inside a 7-unknown segment]
- **ወርስተከ** — 'inheritance' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ርስተ 'inheritance of' via ርስተ [match]; fit: single occurrence — no cross-verse check possible (92 1:19) [secondary: event order-paired inside a 2-unknown segment]
- **ወቀዳሚት** — 'first' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ቀዳሚ (ወ++ት) = Dillmann n3618, ቀዳሚ 'first'; Latin core: beginning, first, heart, old; paradigm: ቀዳሚት 'first (f.)' via ቀዳሚት; እምቀዳሚ 'from the first' via ቀዳሚ; እምዘቀዳሚ 'from that first, from the former' via ቀዳሚ [match]; fit: single occurrence — no cross-verse check possible (91 78:12) [secondary: event was a segment-level unique remainder]
- **ወበመሠረተ** — 'foundation' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በመሠረተ 'on the foundation' via በመሠረተ [match]; fit: single occurrence — no cross-verse check possible (91 60:11) [secondary: event was a segment-level unique remainder]
- **ወበመዓልት** — 'day' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base መዓልት (ወ+በ+) = Dillmann n1497, መዓልተ 'by day'; Latin core: day; fit: single occurrence — no cross-verse check possible (91 82:8) [secondary: event was a segment-level unique remainder]
- **ወበምድረ** — 'land' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ምድረ (ወ+በ+) = Dillmann n1586, ምድር 'to my land'; Latin core: earth; paradigm: ምድረ 'earth of' via ምድረ; ለምድረ 'to earth' via ምድረ; እምድረ 'from the land of' via ምድረ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 44:34 ↔ 1 46:12 (J=0.33) +KJV word (92 44:34) [secondary: event order-paired inside a 8-unknown segment]
- **ወበነግህ** — 'morning' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ነግህ (ወ+በ+) = Dillmann n5182, እምነግህ 'and morning'; Latin core: day, light, time; paradigm: በነግህ 'in the morning, at dawn' via በነግህ; ወነግህ 'and in the morning' via ነግህ [match]; fit: single occurrence — no cross-verse check possible (92 31:26) [secondary: event was a segment-level unique remainder]
- **ወበዓለም** — 'world' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ዓለም (ወ+በ+) = Dillmann n6918, ዓለም 'world'; Latin core: age, eternal, time, world; paradigm: ለበዓለ 'to the lord, to the owner' via በዓለ; ዓለምየ 'my world' via ዓለም; እምዓለም 'from of old' via ዓለም [match]; fit: single occurrence — no cross-verse check possible (91 75:3) [secondary: event order-paired inside a 3-unknown segment]
- **ወበጽባሕ** — 'morning' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ጽባሕ (ወ+በ+) = Dillmann n9293, ጽባሕ 'morning'; Latin core: day, light, part, time; paradigm: እምጽባሕ 'from the morning' via ጽባሕ [match]; fit: single occurrence — no cross-verse check possible (92 16:24) [secondary: event order-paired inside a 12-unknown segment]
- **ወባርኮ** — 'bless' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ባርኮ 'you blessed' via ባርኮ [match]; fit: single occurrence — no cross-verse check possible (92 22:30) [secondary: event was a segment-level unique remainder]
- **ወተምዕዐ** — 'angry' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ተምዕዐ (ወ+) = Dillmann n1518, ተምዕዓ 'he was angry'; Latin core: anger; paradigm: ኢተምዕዓ 'he was not angry' via ተምአአ; ወተምዕዓ 'and he was angry' via ተምአአ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 47:12 ↔ 2 2:14 (J=0.3, candidate absent) (92 47:12) [secondary: event order-paired inside a 2-unknown segment]
- **ወተብህለ** — 'said' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ተብህለ (ወ+) = Dillmann n3745, ተብህለ 'it was said'; fit: single occurrence — no cross-verse check possible; parallel: 92 14:13 ↔ 1 15:13 (J=0.36) +KJV word (92 14:13) [secondary: event order-paired inside a 2-unknown segment]
- **ወተአምር** — 'signs' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ተአምር 'know (2ms/3fs imperfect)' via ተአምር; በተአምር 'in know (2ms/3fs imperfect)' via ተአምር; ኢተአምር 'do not know' via ተአምር [match]; fit: single occurrence — no cross-verse check possible (91 48:3) [secondary: event order-paired inside a 2-unknown segment]
- **ወትበውኡ** — 'enter' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይበውኡ 'he enters' via በውኡ [match]; fit: single occurrence — no cross-verse check possible (91 96:2) [secondary: event order-paired inside a 7-unknown segment]
- **ወኃጥኣንሰ** — 'sinners' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኃጥአንሰ 'as for the sinners' via ኃጥአንሰ; ወኃጥአንሰ 'and as for the sinners' via ኃጥአንሰ; ወለኃጥአንሰ 'and as for the sinners' via ኃጥአንሰ [match]; fit: single occurrence — no cross-verse check possible (91 101:9) [secondary: event was a segment-level unique remainder]
- **ወነበልባለ** — 'flame' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እምነበልባለ 'from the flame' via ነበልባለ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 14:17 ↔ 1 15:17 (J=0.35, candidate absent) (92 14:17) [secondary: event order-paired inside a 2-unknown segment]
- **ወነጐድጓዳት** — 'thunder' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ነጐድጓዳት (ወ+) = Dillmann n8702, ነጐድጓድ 'thunder'; fit: single occurrence — no cross-verse check possible (92 2:2) [secondary: event order-paired inside a 3-unknown segment]
- **ወንግር** — 'say' → 'let me tell you' [REFINED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እንግርከ 'let me tell you' via ንግር [synonym]; fit: single occurrence — no cross-verse check possible; paradigm family agrees; its wording is sharper (92 2:29) [secondary: event order-paired inside a 2-unknown segment]
- **ወአብዝኆ** — 'multiply' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base አብዝኆ (ወ+) = Dillmann n4098, በአብዝኆ 'by abundance'; Latin core: make; fit: single occurrence — no cross-verse check possible; parallel: 92 24:22 ↔ 1 26:24 (J=0.57) +KJV word (92 24:22) [secondary: event order-paired inside a 5-unknown segment]
- **ወአውፅኡ** — 'brought' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base አውፅኡ (ወ+) = Dillmann n6871, ታወጽኦ 'she brings forth'; Latin core: earth, make; paradigm: አውፅኡ 'they brought out' via አውፅ; አውፅኡነ 'they brought us out' via አውፅ; አውፅኦሙ 'he brought them out' via አውፅ [match]; fit: single occurrence — no cross-verse check possible (92 30:24) [secondary: event order-paired inside a 2-unknown segment]
- **ወአጥፍኦሙ** — 'destroyed' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አጥፍኦሙ 'he destroyed them' via አጥፍኦሙ [match]; fit: single occurrence — no cross-verse check possible (92 16:5) [secondary: event order-paired inside a 2-unknown segment]
- **ወአፈቅሮሙ** — 'love' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አፈቅሮሙ 'I love them' via አፈቅሮሙ; ወይፈቅሮሙ 'and he will love them' via ፈቅሮሙ [match]; fit: single occurrence — no cross-verse check possible (92 1:25) [secondary: event order-paired inside a 2-unknown segment]
- **ወኢተንሥኡ** — 'rise' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ተንሥኡ 'they rose' via ተንሥኡ; ወተንሥኡ 'and they arose' via ተንሥኡ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 30:26 ↔ 1 35:5 (J=0.31, candidate absent) (92 30:26) [secondary: event order-paired inside a 6-unknown segment]
- **ወኢተዘከሩ** — 'remembered' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ተዘከሩ 'remember' via ተዘከሩ; ኢተዘከሩ 'they did not remember' via ኢተዘከሩ; ወተዘከሩ 'and remember' via ተዘከሩ [match]; fit: single occurrence — no cross-verse check possible (91 103:15) [secondary: event order-paired inside a 16-unknown segment]
- **ወኢታጥፍእ** — 'destroy' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ታጥፍእ 'that you (m.) destroy' via ታጥፍእ [match]; fit: single occurrence — no cross-verse check possible (91 84:5) [secondary: event order-paired inside a 2-unknown segment]
- **ወኢነሥአ** — 'take' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ነሥአ (ወ+ኢ+) = Dillmann n4801, ነሥአ 'you took'; Latin core: ask, lead, mouth, take, word; paradigm: ነሥአከ 'you took' via ነሥአ; ወነሥአ 'and he took up' via ነሥአ; ወይነሥአ 'and he takes up' via ነሥአ [match]; fit: single occurrence — no cross-verse check possible (92 19:6) [secondary: event order-paired inside a 5-unknown segment]
- **ወኢይሴብሕዎ** — 'praise' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይሴብሕዎ 'they praise him' via ይሴብሕዎ [match]; fit: single occurrence — no cross-verse check possible (91 46:5) [secondary: event order-paired inside a 7-unknown segment]
- **ወኢይትረአይ** — 'appear' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይትረአይ 'it is seen, it appears' via ይትረአይ [match]; fit: single occurrence — no cross-verse check possible (91 80:4) [secondary: event order-paired inside a 3-unknown segment]
- **ወእመንግሥቶሙ** — 'kingdoms' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: መንግሥቶሙ 'their kingdom' via መንግሥቶሙ; በመንግሥቶሙ 'in their kingdom' via መንግሥቶሙ [match]; fit: single occurrence — no cross-verse check possible (91 46:5) [secondary: event order-paired inside a 7-unknown segment]
- **ወእምገጸ** — 'face' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ገጸ 'face of' via ገጸ; ለገጸ 'to face' via ገጸ [match]; fit: single occurrence — no cross-verse check possible (91 38:1) [secondary: event order-paired inside a 4-unknown segment]
- **ወእምጠለ** — 'dew' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ጠለ (ወ+እም+) = Dillmann n8758, ጠለ 'dew'; paradigm: በጠለ 'to be wet (with dew)' via ጠለ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 26:23 ↔ 1 27:28 (J=0.35) +KJV word (92 26:23) [secondary: event was a segment-level unique remainder]
- **ወእክዐው** — 'pour' [CORROBORATED · lexicon] — lexicon [match/fold-headword/bridge-majority]: base ክዐው (ወ+እ~) = Dillmann n6325, ወይክዕዉ 'and they are poured out'; fit: single occurrence — no cross-verse check possible (91 95:1) [secondary: event order-paired inside a 4-unknown segment]
- **ወከናፍሪሁ** — 'lips' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ከናፍሪሁ 'her lips' via ከናፍሪ; ከናፍሪሃ 'her lips' via ከናፍሪ; ከናፍሪከ 'her lips' via ከናፍሪ [match]; fit: single occurrence — no cross-verse check possible (92 12:26) [secondary: event order-paired inside a 6-unknown segment]
- **ወዘበጽልመት** — 'darkness' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በጽልመት 'in, with darkness' via በጽልመት [match]; fit: single occurrence — no cross-verse check possible (92 4:6) [secondary: event order-paired inside a 3-unknown segment]
- **ወዘበጽድቅ** — 'righteousness' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በጽድቅ 'in righteousness' via በጽድቅ; በጽድቅከ 'in your righteousness' via በጽድቅ; ዘበጽድቅ 'that in righteousness' via በጽድቅ [match]; fit: single occurrence — no cross-verse check possible (92 1:17) [secondary: event was a segment-level unique remainder]
- **ወይመስለኒ** — 'seems' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይመስለከ 'it seems to you' via ይመስለ; ወይመስለኪ 'and it seems to you' via ይመስለ [match]; fit: single occurrence — no cross-verse check possible (91 106:6) [secondary: event was a segment-level unique remainder]
- **ወይሰመይ** — 'named' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይሰመይ 'is named' via ይሰመይ; ዘይሰመይ 'that is named' via ይሰመይ [match]; fit: single occurrence — no cross-verse check possible (91 89:73) [secondary: event order-paired inside a 7-unknown segment]
- **ወይትቀበሩ** — 'buried' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይትቀበሩ 'to be buried' via ይትቀበሩ [match]; fit: single occurrence — no cross-verse check possible (91 22:10) [secondary: event was a segment-level unique remainder]
- **ወይትቀነዩ** — 'serve' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኢይትቀነዩ 'they should not serve, they should not be enslaved' via ይትቀነዩ [match]; fit: single occurrence — no cross-verse check possible (92 1:9) [secondary: event order-paired inside a 4-unknown segment]
- **ወይዜከር** — 'remembered' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ትዜከር 'you remember' via ዜከር; ኢትዜከር 'you do not remember' via ዜከር; ኢይዜከር 'you do not remember' via ዜከር [match]; fit: single occurrence — no cross-verse check possible (92 36:24) [secondary: event was a segment-level unique remainder]
- **ወይዝግቡ** — 'store' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይዝግቡ 'they gather, store up' via ዝግቡ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 40:4 ↔ 1 41:36 (J=0.4) +KJV word (92 40:4) [secondary: event order-paired inside a 3-unknown segment]
- **ዐምደ** — 'pillars' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: በዓምደ 'by a pillar of' via አምደ [match]; fit: single occurrence — no cross-verse check possible (91 90:24) [secondary: event order-paired inside a 3-unknown segment]
- **ዑቃቤ** — 'observe' → 'keeping, guard' [REFINED · lexicon] — lexicon [synonym/headword/headword-gloss]: base ዑቃቤ (identity) = Dillmann n7114, ዓቃቤ 'keeping, guard'; Latin core: law, part; paradigm: አቃቤሁ 'its keeper' via አቃቤ [mismatch]; fit: single occurrence — no cross-verse check possible; lexicon sense family agrees; its wording is sharper (92 21:23) [secondary: event order-paired inside a 3-unknown segment]
- **ዓሣቲሃ** — 'fish' [CORROBORATED · paradigm] — lexicon [latin_match/headword/latin]: base ዓሣ (+ሃ+ቲ) = Dillmann n6964; Latin core: fish; paradigm: ወዓሣተ 'and insects, and creeping things' via ዓሣ; ወለዓሣትኒ 'and to the fishes' via ዓሣ [match]; fit: single occurrence — no cross-verse check possible (91 101:7) [secondary: event order-paired inside a 5-unknown segment]
- **ዘቃለ** — 'words' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ቃለ 'voice of, word of' via ቃለ; ለቃለ 'to voice of, word of' via ቃለ; ቃለከ 'your (m.) voice of, word of' via ቃለ [match]; fit: single occurrence — no cross-verse check possible (92 1:7) [secondary: event order-paired inside a 8-unknown segment]
- **ዘባቲ** — 'wherein' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ባቲ 'in which, wherein' via ባቲ [match]; fit: single occurrence — no cross-verse check possible (92 10:17) [secondary: event was a segment-level unique remainder]
- **ዘብሑ** — 'slaughtered' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወዘብሑ 'and they slaughtered, and they sacrificed' via ብሑ; ይዘብሑ 'they slaughter, sacrifice' via ዘብሑ [match]; fit: single occurrence — no cross-verse check possible (92 34:12) [secondary: event order-paired inside a 7-unknown segment]
- **ዘተወለድከ** — 'born' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ተወለድከ (ዘ+) = Dillmann n6432, ተወልደ 'he was born'; Latin core: day; fit: single occurrence — no cross-verse check possible (91 71:14) [secondary: event was a segment-level unique remainder]
- **ዘትኩል** — 'planted' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ትኩል (ዘ+) = Dillmann n4332, ትኩል 'planted, fixed'; fit: single occurrence — no cross-verse check possible (92 3:12) [secondary: event was a segment-level unique remainder]
- **ዘይመውት** — 'dies' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ትመውት 'you die' via መውት; ንመውት 'you die' via መውት; ይመውት 'he dies' via ይመው [match]; fit: single occurrence — no cross-verse check possible (91 81:4) [secondary: event order-paired inside a 3-unknown segment]
- **ዘይቀውም** — 'stands' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ትቀውም 'you stand' via ቀውም; ንቀውም 'we shall stand, let us stand' via ቀውም; ይቀውም 'he stands' via ይቀው [match]; fit: single occurrence — no cross-verse check possible (91 65:8) [secondary: event order-paired inside a 2-unknown segment]
- **ዘፈጠረክሙ** — 'created' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ፈጠረ (ዘ++ክሙ) = Dillmann n10098, ፈጠረ 'he created'; Latin core: create, form, sea; paradigm: ወፈጠረ 'and he created' via ፈጠረ; ዘፈጠረ 'who created' via ዘፈጠረ; ፈጠረኒ 'he created me' via ፈጠረ [match]; fit: single occurrence — no cross-verse check possible (91 94:10) [secondary: event order-paired inside a 6-unknown segment]
- **ዘፈጠርኩ** — 'created' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ፈጠርኩከ 'I created you' via ፈጠርኩ; ፈጠርኩኪ 'I created you (f.)' via ፈጠርኩ; ዘፈጠርኩኪ 'that I created you (f.)' via ዘፈጠርኩ [match]; fit: single occurrence — no cross-verse check possible (92 32:18) [secondary: event was a segment-level unique remainder]
- **የኀድርዋ** — 'dwell' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወየኀድር 'and he dwells' via የሀድር [match]; fit: single occurrence — no cross-verse check possible (91 62:1) [secondary: event order-paired inside a 3-unknown segment]
- **ያፈቅሩክሙ** — 'love' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ያፈቅሩ 'they love' via ያፈቅሩ; ወያፈቅሩ 'and they love' via ያፈቅሩ; ያፈቅሩኒ 'they love me' via ያፈቅሩ [match]; fit: single occurrence — no cross-verse check possible (92 35:20) [secondary: event was a segment-level unique remainder]
- **ይምልኩ** — 'rule' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይምልኩኒ 'they rule over me' via ምልኩ [match]; fit: single occurrence — no cross-verse check possible (91 75:3) [secondary: event order-paired inside a 3-unknown segment]
- **ይቀትልዎሙ** — 'slay' → 'and he kills them' [REFINED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወይቀትልዎሙ 'and he kills them' via ቀትልዎሙ [synonym]; fit: single occurrence — no cross-verse check possible; paradigm family agrees; its wording is sharper (92 38:11) [secondary: event was a segment-level unique remainder]
- **ይተርፍ** — 'left' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ዘትተርፍ 'that (she/it) remains (is left over)' via ተርፍ [match]; fit: single occurrence — no cross-verse check possible (91 106:16) [secondary: event order-paired inside a 3-unknown segment]
- **ይንሥእ** — 'take' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወኢትንሥእዋ 'and do not take (it) away' via ንሥእ [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 18:8 ↔ 1 22:10 (J=0.5) +KJV word (92 18:8) [secondary: event order-paired inside a 3-unknown segment]
- **ይኤዝዞሙ** — 'commanding' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወይኤዝዞሙ 'and he commands them' via ይኤዝዞሙ [match]; fit: single occurrence — no cross-verse check possible (92 36:17) [secondary: event order-paired inside a 3-unknown segment]
- **ይፈትን** — 'searching' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይፈ 'he will test them' via ይፈ; ወይፈትን 'and he searches / examines (heart and kidneys)' via ፈት; ዘትፈትን 'who tests' via ፈት [match]; fit: single occurrence — no cross-verse check possible; parallel: 92 43:7 ↔ 1 44:12 (J=0.38) +KJV word (92 43:7) [secondary: event order-paired inside a 7-unknown segment]
- **ገጽከ** — 'face' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ገጽ (+ከ) = Dillmann n8728, ገጽ 'face'; Latin core: angel, grace, heart, part, wide; paradigm: ለገጽ 'to a face' via ገጽ; ገጽየ 'fere ubique m.' via ገጽ; ገጽክሙ 'your (pl.) face' via ገጽ [match]; fit: single occurrence — no cross-verse check possible (92 1:20) [secondary: event order-paired inside a 2-unknown segment]
- **ግብራተ** — 'works' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ግብራተ (identity) = Dillmann n8427, ግብር 'work, deed'; Latin core: heart; fit: single occurrence — no cross-verse check possible (91 75:6) [secondary: event order-paired inside a 2-unknown segment]
- **ጸርኀ** — 'cried' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ጸርኀ (identity) = Dillmann n9271, ጸርሐ 'he cried out'; Latin core: cry; fit: single occurrence — no cross-verse check possible; parallel: 92 26:29 ↔ 1 27:34 (J=0.56) +KJV word (92 26:29) [secondary: event order-paired inside a 5-unknown segment]
- **ጸግቡ** — 'satisfied' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወፀግቡ 'and they were satisfied, sated' via ጸግቡ [match]; fit: single occurrence — no cross-verse check possible (91 89:40) [secondary: event order-paired inside a 3-unknown segment]
- **ፍትሐተ** — 'judgments' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ፍትሐ 'judgment of' via ፍትሐ; ወፍትሐ 'and judgment' via ፍትሐ; ፍትሐየ 'my judgment' via ፍትሐ [match]; fit: single occurrence — no cross-verse check possible (92 50:6) [secondary: event order-paired inside a 2-unknown segment]
- **ፍኖተነ** — 'way' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ፍኖተ (+ነ) = Dillmann n10027, ፍኖት 'his ways'; Latin core: part, way, wide; paradigm: ፍኖ 'way' via ፍኖ; ፍኖተ 'way of' via ፍኖተ; ፍኖቶ 'his way' via ፍኖ [match]; fit: single occurrence — no cross-verse check possible (92 16:19) [secondary: event order-paired inside a 4-unknown segment]

### single_yield_no_english — 5 forms for ruling

_the form occurs again, but every other occurrence verse has no English text, so no further alignment was possible there._

- **ለመዋዕል** — 'days' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base መዋዕል (ለ+) = Dillmann n12572, መዋዕል 'days'; fit: candidate recurs in 1/2 other occurrence verses (92 50:10) [secondary: event order-paired inside a 2-unknown segment; other occurrences also: segment mismatch×1]
- **እምሥራቅ** — 'east' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ምሥራቅ (እ~) = Dillmann n1775, ምሥራቅ 'east'; fit: candidate recurs in 1/2 other occurrence verses (91 77:6) [secondary: event was a segment-level unique remainder; other occurrences also: segment mismatch×1]
- **ወለበረከት** — 'blessing' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base በረከት (ወ+ለ+) = Dillmann n3907, በርክሙ 'your blessing'; Latin core: bread, heart; paradigm: ለበረከት 'to the blessing' via ለበረከ [match]; fit: candidate recurs in 0/1 other occurrence verses (92 19:17) [secondary: event order-paired inside a 2-unknown segment]
- **ወለፀሐይ** — 'sun' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ፀሐይ 'the sun' via ፀሐይ; ፀሐይኒ 'the sun' via ፀሐይ; እምፀሐይ 'than the sun' via ፀሐይ [match]; fit: candidate recurs in 0/1 other occurrence verses (92 12:17) [secondary: event order-paired inside a 3-unknown segment]
- **ወዘርኦሙ** — 'seed' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ዘርኡ 'his seed, his offspring' via ዘር; በዘርኡ 'in his seed' via ዘር; ዘርኦሙ 'their seed (offspring)' via ዘርኦሙ [match]; fit: candidate recurs in 0/1 other occurrence verses (92 6:13) [secondary: event order-paired inside a 2-unknown segment]

### single_yield_no_anchors — 16 forms for ruling

_other occurrence verses have English, but no anchor token consumed any English word there, leaving each such verse one unanchored segment whose counts mismatched._

- **ለውሉድከ** — 'sons' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ውሉድ (ለ++ከ) = Dillmann n6435, ውሉድ 'son, one born'; Latin core: son; paradigm: ውሉድክሙ 'your children / your offspring' via ውሉድ [synonym]; fit: candidate recurs in 1/1 other occurrence verses (92 34:5) [secondary: event order-paired inside a 6-unknown segment]
- **መንፈሳት** — 'spirits' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base መንፈሳት (identity) = Dillmann n5329, መንፈስ 'spirit'; Latin core: heart, life, man, soul, spirit; fit: candidate recurs in 2/2 other occurrence verses (91 39:12) [secondary: event was a segment-level unique remainder; other occurrences also: segment mismatch×1]
- **በሰብዓቱ** — 'seven' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 13:12 ↔ 1 41:53 (J=0.3) +KJV word (92 45:10) [secondary: event was a segment-level unique remainder]
- **ባእ** — 'go' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 41:4 ↔ 1 38:8 (J=0.54) +KJV word (92 41:4) [secondary: event was a segment-level unique remainder; other occurrences also: segment mismatch×1]
- **ንሰብሖ** — 'glorify' → 'you praise him' [REFINED · lexicon] — lexicon [synonym/body-paradigm/bridge-majority]: base ሰብሖ (ን~) = Dillmann n2690, ሰብሐኒ 'he praised me'; Latin core: say; paradigm: ወይሰብሖ 'and he praises him, glorifies him' via ሰብሖ [mismatch]; fit: candidate recurs in 1/1 other occurrence verses; lexicon sense family agrees; its wording is sharper (91 63:4) [secondary: event order-paired inside a 3-unknown segment]
- **አሕስሊሆሙ** — 'filled' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (92 43:1) [secondary: event order-paired inside a 3-unknown segment; other occurrences also: segment mismatch×1]
- **ወበመዋዕለ** — 'days' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: መዋዕለ 'days' via መዋዕለ; መዋዕለኒ 'my days' via መዋዕለ; በመዋዕለ 'in days' via በመዋዕለ [match]; fit: candidate recurs in 2/2 other occurrence verses (91 80:2) [secondary: event was a segment-level unique remainder; other occurrences also: segment mismatch×1]
- **ወነጐድጓድ** — 'thunder' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ነጐድጓድ (ወ+) = Dillmann n5233,8702, ነጐድጓድ 'thunder'; fit: candidate recurs in 2/2 other occurrence verses (91 41:3) [secondary: event order-paired inside a 4-unknown segment; other occurrences also: segment mismatch×1]
- **ወንባርኮ** — 'bless' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ባርኮ 'you blessed' via ባርኮ [match]; fit: candidate recurs in 0/1 other occurrence verses (91 63:4) [secondary: event order-paired inside a 3-unknown segment]
- **ወአቀመ** — 'free' → 'he set up' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/headword-gloss]: base አቀመ (ወ+) = Dillmann n3544, አቀመ 'he set up'; Latin core: altar, heart, make, rise, stand; paradigm: ዓቀመ 'he held back / stopped (the sun)' via አቀመ; ወዓቀመ 'and he held back / stopped (the sun)' via አቀመ [mismatch]; fit: candidate recurs in 0/1 other occurrence verses; the entry's sense 'set' fits every occurrence; the candidate does not (92 42:6) [secondary: event order-paired inside a 6-unknown segment]
- **ወአእመሮ** — 'knew' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አእመሮ 'he knew it' via አእመሮ [match]; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 42:21 ↔ 1 43:29 (J=0.3, candidate absent) (92 42:21) [secondary: event was a segment-level unique remainder]
- **ወዐርጉ** — 'went' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 42:9 ↔ 1 45:25 (J=0.3) +KJV word; 92 43:23 ↔ 1 50:7 (J=0.33) +KJV word (92 42:9) [secondary: event was a segment-level unique remainder]
- **ወይበውኡ** — 'enter' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይበውኡ 'he enters' via ይበውኡ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 78:5) [secondary: event order-paired inside a 3-unknown segment]
- **ወይባርኮ** — 'blessing' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ባርኮ 'you blessed' via ባርኮ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 32:7) [secondary: event order-paired inside a 2-unknown segment]
- **ዘአርአየኒ** — 'showed' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base አርአየ (ዘ++ኒ) = Dillmann n2240, ርኢ 'I show'; Latin core: make, see, show; paradigm: ወአርአየ 'and he showed' via አርአየ [match]; fit: candidate recurs in 2/2 other occurrence verses (91 43:3) [secondary: event order-paired inside a 3-unknown segment; other occurrences also: segment mismatch×1]
- **ይዕቀብዎ** — 'keep' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እዓቀብዎ 'I keep it' via አቀብዎ [match]; fit: candidate recurs in 1/2 other occurrence verses; parallel: 92 15:29 ↔ 2 12:50 (J=0.33, candidate absent) (92 6:14) [secondary: event order-paired inside a 2-unknown segment; other occurrences also: segment mismatch×1]

### positional_pairing — 131 forms for ruling

_the single event paired the form by position alone inside a segment of two or more unknowns; its other occurrences, where they exist, died in mismatched segments._

- **ሀለወት** — 'unrighteousness' → 'he disobeyed, he transgressed' [REFINED · lexicon] — lexicon [synonym/headword/fold-rival-headword]: base ሀለወ (+ት) = Dillmann n15,21, ሀለወ 'he disobeyed, he transgressed'; Latin core: follow, heart, law, live, other; fold-rival: ሀለወ 'is' (n6924); ዓለወ 'he disobeyed, he transgressed' (n6924); paradigm: ሀለወከ 'you are' via ሀለወ; ዘዓለወ 'who disobeyed' via አለወ; ሀለወክሙ 'you (pl.) are' via ሀለወ [mismatch]; fit: candidate recurs in 0/6 other occurrence verses; parallel: 92 41:14 ↔ 1 38:20 (J=0.32, candidate absent); lexicon sense family agrees; its wording is sharper (91 106:18) [secondary: other occurrences yielded nothing (segment mismatch×6)]
- **ለበሊዖቱ** — 'eat' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 49:16) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ለትጉሃነ** — 'watchers' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 15:2) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ለእግዚእ** — 'lord' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base እግዚእ (ለ+) = Dillmann n5914,8600, እግዚእ 'lord'; Latin core: lord, name; fit: candidate recurs in 11/11 other occurrence verses (91 81:3) [secondary: other occurrences yielded nothing (segment mismatch×11)]
- **ለከዋክብት** — 'stars' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ከዋክብተ 'stars of' via ከዋክብ; ከዋክብት 'stars' via ከዋክብት; ለከዋክብተ 'to the stars of' via ከዋክብ [match]; fit: candidate recurs in 2/2 other occurrence verses (91 93:14) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ለዐቢይ** — 'great' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ዐቢይ (ለ+) = Dillmann n7164, ዓቢይ 'great'; Latin core: anger, fear, great, heart, high; fit: candidate recurs in 4/4 other occurrence verses (91 18:10) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **ለዝናም** — 'presents' → 'rain' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/headword-gloss]: base ዝናም (ለ+) = Dillmann n7621, ዝናም 'rain'; Latin core: time; fit: candidate recurs in 0/2 other occurrence verses; the entry's sense 'rain' fits every occurrence; the candidate does not (91 100:12) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ለይሁዳ** — 'sons' → 'Judah' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/headword-gloss]: base ይሁዳ (ለ+) = Dillmann n7743, ይሁዳ 'Judah'; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 44:34 ↔ 1 46:12 (J=0.33) +KJV word; the entry's sense 'judah' fits every occurrence; the candidate does not (92 44:34) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ልሳን** — 'tongue' [CORROBORATED · all-occurrence fit] — lexicon [latin_match/headword/latin]: base ልሳን (identity) = Dillmann n257; Latin core: fire, tongue, voice; fit: candidate recurs in 4/4 other occurrence verses (92 8:13) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **ሕይወትክሙ** — 'life' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሕይወት (+ክሙ) = Dillmann n944, ሕይወት 'life'; Latin core: life, water; paradigm: ሕይወተ 'life of' via ሕይወ; ወሕይወተ 'and life' via ሕይወ; ዘሕይወት 'that life' via ሕይወ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 36:8) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ምሥዋዐ** — 'altar' [CORROBORATED · paradigm] — lexicon [latin_match/fold-headword/latin]: base ምሥዋዐ (identity) = Dillmann n1913; Latin core: altar, sacrifice; paradigm: ወምሥዋዒሆሙ 'and their altars' via ምስዋአ [match]; fit: candidate recurs in 10/10 other occurrence verses; parallel: 92 14:11 ↔ 1 15:10 (J=0.35, candidate absent); 92 18:8 ↔ 1 22:10 (J=0.5, candidate absent) (92 16:20) [secondary: other occurrences yielded nothing (segment mismatch×9, no anchors×1)]
- **ምጽናዓት** — 'firmament' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 19:25) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ሠርቀ** — 'new' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 4/4 other occurrence verses (92 3:32) [secondary: other occurrences yielded nothing (segment mismatch×3, no anchors×1)]
- **ሰሜን** — 'south' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 6/6 other occurrence verses (92 8:13) [secondary: other occurrences yielded nothing (segment mismatch×6)]
- **ስምዑ** — 'hearken' → 'he heard' [REFINED · lexicon] — lexicon [synonym/fold-headword/headword-gloss]: base ስምዑ (identity) = Dillmann n2550, ስምዓ 'he heard'; Latin core: heart; paradigm: ለስምዕ 'to hear' via ስምአ; ስምዑኒ 'hear me!' via ስምዑ [synonym]; fit: candidate recurs in 2/3 other occurrence verses; lexicon sense family agrees; its wording is sharper (92 7:34) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **በልቦሙ** — 'heart' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ልቦሙ 'their heart' via ልቦሙ; ልቦሙኒ 'his heart' via ልቦሙ; አልቦሙ 'they have no' via ልቦሙ [match]; fit: candidate recurs in 2/2 other occurrence verses (91 48:4) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **በሐዘን** — 'sorrow' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሐዘን (በ+) = Dillmann n918, ሐዘን 'sorrow, grief'; Latin core: heart, time; paradigm: ወኀዘን 'and sorrow' via ሀዘን [match]; fit: candidate recurs in 1/2 other occurrence verses; parallel: 92 3:24 ↔ 1 3:16 (J=0.5) +KJV word; 92 43:12 ↔ 1 44:31 (J=0.57) +KJV word (92 43:12) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **በመሐላ** — 'swear' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወመሐላ 'and swearing (an oath)' via መሀላ [match]; fit: candidate recurs in 0/3 other occurrence verses (92 36:7) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **በራብዕት** — 'fourth' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ራብዕ (በ++ት) = Dillmann n2186, ራብዕ 'fourth'; Latin core: part; paradigm: ወበራብዕት 'and on the fourth' via በራብአ [match]; fit: candidate recurs in 3/3 other occurrence verses (91 93:6) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **በተፍጻሜታ** — 'close' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 93:6) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **በእደዊሆሙ** — 'hand' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እደዊሁ 'his hands' via እደዊ; እደዊሃ 'his hands' via እደዊ; እደዊከ 'your (m.) hands' via እደዊ [match]; fit: candidate recurs in 3/3 other occurrence verses (91 88:3) [secondary: other occurrences yielded nothing (segment mismatch×2, no anchors×1)]
- **በዕለቱ** — 'day' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ዕለቱ (በ+) = Dillmann n6714, ዕለት 'day'; Latin core: day, part, time; fit: candidate recurs in 2/2 other occurrence verses (92 49:7) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ቤታ** — 'house' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 26:11 ↔ 1 27:15 (J=0.45) +KJV word (92 33:3) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ብርሃኖ** — 'accomplishes' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 78:6) [secondary: other occurrences yielded nothing (segment mismatch×2, no anchors×1)]
- **ተሠርዐት** — 'ordained' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ተሠርዐ (+ት) = Dillmann n1801, ተሠርዑ 'is ordained'; Latin core: make; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 16:14 ↔ 1 17:26 (J=0.33, candidate absent) (92 30:21) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ተርፉ** — 'remained' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ተርፉ (identity) = Dillmann n4269, ተርፈ 'shall not remain'; fit: candidate recurs in 1/3 other occurrence verses (92 46:10) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ተውህበ** — 'given' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ተውህበ (identity) = Dillmann n6400, ትውህቡ 'it is given'; Latin core: body, give; fit: candidate recurs in 3/7 other occurrence verses (92 2:33) [secondary: other occurrences yielded nothing (segment mismatch×6, no english×1)]
- **ተፈሥሐ** — 'rejoiced' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ተፈሥሐ (identity) = Dillmann n9875, ተፈሥሖ 'rejoicing'; Latin core: heart, joy, rejoice; fit: candidate recurs in 1/1 other occurrence verses (91 90:33) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ትነድድ** — 'burning' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 54:1) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ትውልዶሙ** — 'generations' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ትውልዶሙ (identity) = Dillmann n6448, ትውልድ 'generation'; Latin core: nation; fit: candidate recurs in 1/1 other occurrence verses (92 49:8) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ኀያላን** — 'mighty' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ኀያላን (identity) = Dillmann n4629, ለኃያላን 'mighty, strong'; Latin core: strong; paradigm: ወኀያላን 'and mighty ones' via ሀያላን [match]; fit: candidate recurs in 0/1 other occurrence verses (91 96:8) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ኀያል** — 'mighty' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ኀያል (identity) = Dillmann n4629, ለኃያላን 'mighty, strong'; Latin core: strong; fit: candidate recurs in 0/5 other occurrence verses; parallel: 92 40:4 ↔ 1 41:36 (J=0.4, candidate absent) (91 49:2) [secondary: other occurrences yielded nothing (segment mismatch×5)]
- **ኃምስት** — 'day' → 'and on the fifth (day)' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/bridge-majority]: base ኃምስ (+ት) = Dillmann n4455, ለኃምስቱ 'for the five'; fit: candidate recurs in 1/3 other occurrence verses; the entry's sense 'fifth' fits every occurrence; the candidate does not (92 2:11) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ኃፍረተ** — 'shame' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኃፍረት 'shame' via ኃፍረ [match]; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 7:9 ↔ 1 9:23 (J=0.56, candidate absent) (92 7:20) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ኅቡአተ** — 'secrets' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኅቡዕ 'hidden' via ኅቡአ; ኅቡዐኒ 'hidden things' via ኅቡአ; ኅቡዕኒ 'hidden things' via ኅቡአ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 41:3) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ነገርዎ** — 'told' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ነገርዎ (identity) = Dillmann n5195, ነገረ 'he told'; Latin core: announce, heart, say, speak; paradigm: ወነገርዎ 'and they told him' via ነገርዎ; ዘነገርዎ 'that they told him' via ነገርዎ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 42:8) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ንዋመ** — 'sleep' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ንዋመ (identity) = Dillmann n5061, ንዋም 'sleep'; Latin core: sleep; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 27:25 ↔ 1 28:17 (J=0.53, candidate absent) (92 23:1) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **አህጉር** — 'cities' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 30:26 ↔ 1 35:5 (J=0.31) +KJV word (92 30:26) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **አባግዐ** — 'sheep' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አባግዓ 'sheep' via ባግአ; አባግዒሁ 'his sheep' via ባግአ; ወአባግዓ 'and sheep' via ባግአ [match]; fit: candidate recurs in 6/7 other occurrence verses (91 89:60) [secondary: other occurrences yielded nothing (segment mismatch×6, no anchors×1)]
- **አውፅእዋ** — 'came' → 'she brings forth' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/body-paradigm/bridge-majority]: base አውፅእዋ (identity) = Dillmann n6871, ታወጽኦ 'she brings forth'; Latin core: earth, make; paradigm: ዘአውፅእ 'who brings out' via አውፅእ [mismatch]; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 41:18 ↔ 1 38:25 (J=0.32, candidate absent); the entry's sense 'forth' fits every occurrence; the candidate does not (92 41:18) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **አዚዛን** — 'mighty' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 62:6) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ኢይንሣእ** — 'take' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይንሣእ 'that he take away' via ይንሣእ; ወእንሣእ 'and I will take' via ንሣእ; ወኢትንሣእ 'and do not take' via ንሣእ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 25:9) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **እሁብ** — 'give' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses; parallel: 92 13:3 ↔ 1 12:7 (J=0.44) +KJV word; 92 24:10 ↔ 1 26:3 (J=0.47) +KJV word (92 13:3) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **እመናብርቲሆሙ** — 'thrones' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወመናብርቲሆሙ 'and their thrones' via መናብርቲሆሙ [match]; fit: candidate recurs in 2/2 other occurrence verses (91 46:5) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **እመውት** — 'die' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ትመውት 'you die' via መውት; ንመውት 'you die' via መውት; ይመውት 'he dies' via መውት [match]; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 24:4 ↔ 1 25:32 (J=0.45) +KJV word (92 24:4) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **እምሔውየ** — 'grandfather' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 6/6 other occurrence verses (91 83:6) [secondary: other occurrences yielded nothing (segment mismatch×6)]
- **እምአዕዋፍ** — 'birds' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አዕዋፍ 'birds' via አአዋፍ; ወአዕዋፍ 'and birds' via ዕዋፍ; ወለአዕዋፍ 'and to birds' via ዕዋፍ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 11:24) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **እምጊዜ** — 'fifteenth' → 'time' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/headword-gloss]: base ጊዜ (እም+) = Dillmann n8647, ጊዜ 'time'; Latin core: cut, heart, part, time; paradigm: ጊዜሁ 'his time' via ጊዜ; ጊዜሃ 'her time' via ጊዜ; በጊዜሁ 'in, with time (of)' via ጊዜ [mismatch]; fit: candidate recurs in 0/1 other occurrence verses; the entry's sense 'time' fits every occurrence; the candidate does not (92 49:1) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **እብለከ** — 'tell' → 'woe to you (f.)' [REFINED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እብለኪ 'woe to you (f.)' via እብለ; ይብለከ 'he says to you' via ብለከ; ዘይብለኒ 'who says to me' via ብለ [synonym]; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 24:9 ↔ 1 26:2 (J=0.7) +KJV word; paradigm family agrees; its wording is sharper (92 24:9) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **እብለክሙ** — 'tell' → 'woe to you (f.)' [REFINED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እብለኪ 'woe to you (f.)' via እብለ; ይብለከ 'he says to you' via ብለ; ዘይብለኒ 'who says to me' via ብለ [synonym]; fit: candidate recurs in 2/4 other occurrence verses; paradigm family agrees; its wording is sharper (91 99:13) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **እብነ** — 'stone' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እብን 'stone' via እብ [match]; fit: candidate recurs in 0/1 other occurrence verses (92 27:26) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **እኅተ** — 'sister' [CORROBORATED · paradigm] — lexicon [latin_match/body-paradigm/latin]: base እኅተ (identity) = Dillmann n5688; Latin core: heart, sister; paradigm: እኅዋሁ 'his brother' via እኅ; ወእኅተ 'and the sister of' via እኅተ [match]; fit: candidate recurs in 0/5 other occurrence verses; parallel: 92 19:10 ↔ 1 25:20 (J=0.36) +KJV word (92 19:10) [secondary: other occurrences yielded nothing (segment mismatch×5)]
- **እኅዋከ** — 'brother' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base እኅዋ (+ከ) = Dillmann n5687, ለእኁከ 'brother'; Latin core: brother, heart, king, man, other; paradigm: እኅዋሁ 'his brother' via ኅዋ; ወእኅተ 'and the sister of' via እኅ [match]; fit: candidate recurs in 2/2 other occurrence verses (92 12:31) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ኪዳኖ** — 'covenant' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 22:15) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ክሱበ** — 'uncircumcised' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 15:14 ↔ 1 17:14 (J=0.69) +KJV word (92 16:25) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወለልዑላን** — 'exalted' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 62:1) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወለሰቲይ** — 'drink' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወሰቲይ 'and drinking' via ሰቲይ [match]; fit: candidate recurs in 4/4 other occurrence verses (92 49:9) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **ወለአዚዛን** — 'mighty' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 62:1) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወልድ** — 'son' [CORROBORATED · all-occurrence fit] — lexicon [synonym/headword/bridge-majority]: base ወልድ (identity) = Dillmann n6436, አዋልደ 'daughters (of Cain)'; Latin core: child, servant, son; fit: candidate recurs in 7/7 other occurrence verses; parallel: 92 15:17 ↔ 1 17:17 (J=0.56, candidate absent) (91 106:16) [secondary: other occurrences yielded nothing (segment mismatch×7)]
- **ወሐራውያ** — 'till' → 'wild swine' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/bridge-majority]: base ሐራውያ (ወ+) = Dillmann n659, ሐራውያን 'wild swine'; Latin core: tongue; fit: candidate recurs in 1/5 other occurrence verses; the entry's sense 'wild' fits every occurrence; the candidate does not (91 89:43) [secondary: other occurrences yielded nothing (segment mismatch×5)]
- **ወሦዐ** — 'offered' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወሦዑ 'and he offered a sacrifice' via ወሦአ; ወሦዓ 'and he offered a sacrifice' via ወሦአ; ዘሦዑ 'who sacrificed' via ሦአ [match]; fit: candidate recurs in 1/2 other occurrence verses (92 44:1) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወረከበ** — 'found' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ረከበ (ወ+) = Dillmann n2262, ረከበ 'he found'; Latin core: fall, find, first, loose, see; paradigm: ረከበት 'to find, obtain' via ረከበ; ወረከበቶ 'and it found, and it befell' via ወረከበ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 8:3) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወረገሞ** — 'cursed' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 7:10) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወርኁቀ** — 'longsuffering' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 60:5) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወርእየት** — 'saw' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ርእየ 'he saw' via ርእየ; በርእየ 'to see' via ርእየ; ኢርእየ 'to see' via ርእየ [match]; fit: candidate recurs in 5/5 other occurrence verses; parallel: 92 3:20 ↔ 1 3:6 (J=0.53) +KJV word; 92 17:12 ↔ 1 21:19 (J=0.62) +KJV word (92 17:12) [secondary: other occurrences yielded nothing (segment mismatch×3, no anchors×2)]
- **ወሰረገላ** — 'chariot' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሰረገላ (ወ+) = Dillmann n2620, ሠረገላ 'chariot'; paradigm: ወሠረገላተ 'and chariots' via ሰረገላ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 100:3) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወሰዐሞ** — 'kissed' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 4/4 other occurrence verses; parallel: 92 23:5 ↔ 1 50:1 (J=0.44) +KJV word (92 19:26) [secondary: other occurrences yielded nothing (segment mismatch×3, no anchors×1)]
- **ወበእገሪሆሙ** — 'foot' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እገሪሆሙ 'their feet' via እገሪሆሙ; ወእገሪሆሙ 'and their feet' via እገሪሆሙ; ወለእገሪሆሙ 'and their feet' via እገሪሆሙ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 88:3) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወበጽልመት** — 'darkness' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ጽልመት (ወ+በ+) = Dillmann n9145, ጽልመት 'darkness'; Latin core: darkness, day; paradigm: በጽልመት 'in, with darkness' via በጽልመ; ዘጽልመት 'of darkness' via ጽልመት [match]; fit: candidate recurs in 3/3 other occurrence verses (91 102:7) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወበጽድቅ** — 'righteousness' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ጽድቅ (ወ+በ+) = Dillmann n9563, ጽድቅ 'righteousness'; Latin core: mercy, power, true, truth; paradigm: ለጽድቅ 'to righteousness' via ጽድቅ; ዘበጽድቅ 'that in righteousness' via በጽድቅ [match]; fit: candidate recurs in 3/3 other occurrence verses (92 1:25) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወብርሃነ** — 'light' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ብርሃነ (ወ+) = Dillmann n3865, ብርሃን 'light'; Latin core: heart, light; paradigm: ብርሃነ 'light of' via ብርሃ; በብርሃነ 'in does' via ብርሃ; አብርሃም 'Abraham' via ብርሃ [match]; fit: candidate recurs in 3/4 other occurrence verses (91 50:1) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **ወቦኡ** — 'entered' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወቦ 'and there is' via ወቦ; ዘቦኡ 'who entered' via ቦኡ [match]; fit: candidate recurs in 1/3 other occurrence verses (91 89:72) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወተሠርዐ** — 'ordained' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ተሠርዐ (ወ+) = Dillmann n1801, ተሠርዑ 'is ordained'; Latin core: make; fit: candidate recurs in 3/3 other occurrence verses (92 49:17) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወተረክበ** — 'youngest' → 'it / he will not be found' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/bridge-majority]: base ተረክበ (ወ+) = Dillmann n2264, ኢይትረከብ 'and will not be found'; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 43:7 ↔ 1 44:12 (J=0.38) +KJV word; the entry's sense 'find' fits every occurrence; the candidate does not (92 43:7) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወአስተጋብኦሙ** — 'gather' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base አስተጋብኦሙ (ወ+) = Dillmann n8459, አስተጋብኦ 'and he gathered'; Latin core: hand, heart, make, shut; fit: candidate recurs in 0/1 other occurrence verses (92 1:15) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወአንበረኒ** — 'amongst' → 'and he set you' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/bridge-majority]: base አንበረ (ወ++ኒ) = Dillmann n4923, አንበርክ 'and he set you'; Latin core: altar, make, sign, sit; fit: candidate recurs in 0/1 other occurrence verses; the entry's sense 'set' fits every occurrence; the candidate does not (91 70:3) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወአንበሮሙ** — 'set' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base አንበሮሙ (ወ+) = Dillmann n4923,5287, አንበርክ 'and he set you'; Latin core: altar, make, sign, sit; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 2:8 ↔ 1 1:17 (J=0.33) +KJV word (92 2:8) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወኢያስተርኢ** — 'appear' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ያስተርኢ 'he appears, is seen' via ያስተርኢ; ወያስተርኢ 'and he appears' via ያስተርኢ; ዘያስተርኢ 'that appears' via ያስተርኢ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 80:2) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወኢይትዐደዉ** — 'transgress' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኢይትዓደዉ 'they do not transgress' via ኢይትአደዉ; ወኢይትዓደዉ 'and they do not transgress' via ወኢይትአደ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 30:21) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወኢይፈርሁ** — 'feared' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ፈርሁ (ወ+ኢ+ይ~) = Dillmann n9884, ትፈርህ 'you fear'; Latin core: fear, heart; paradigm: ይፈርሁክሙ 'they will fear you (pl.)' via ይፈርሁ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 11:24) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወእሁበከ** — 'give' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እሁበከ 'I will give you, I give you' via እሁበከ; እሁበክሙ 'I give you' via እሁበ [match]; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 1:1 ↔ 2 24:12 (J=0.39) +KJV word; 92 15:16 ↔ 1 17:16 (J=0.5) +KJV word (92 15:16) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወእምከዋክብት** — 'stars' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ከዋክብት 'stars' via ከዋክብት; ወከዋክብት 'and the stars' via ከዋክብት; ወከዋክብትኒ 'and the stars also' via ከዋክብት [match]; fit: candidate recurs in 1/1 other occurrence verses (91 100:10) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወእምኲሉ** — 'sin' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 7/7 other occurrence verses (91 106:18) [secondary: other occurrences yielded nothing (segment mismatch×7)]
- **ወእምወርኅ** — 'moon' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ወርኅ (ወ+እም+) = Dillmann n6536, ወወርኀ 'and the moon'; Latin core: moon, time; paradigm: ወርኅከ 'and departed' via ወርኅ; ወወርኅ 'and the moon' via ወርኅ [match]; fit: candidate recurs in 0/1 other occurrence verses (91 100:10) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወእባርኮ** — 'bless' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ባርኮ 'you blessed' via ባርኮ [match]; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 15:16 ↔ 1 17:16 (J=0.5) +KJV word (92 2:19) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወእዘኒሁ** — 'ears' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: እዘኒሆሙ 'their ears' via እዘኒ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 12:26) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወከሠተት** — 'opened' [CORROBORATED · fit+parallel] — lexicon [synonym/headword/bridge-majority]: base ከሠተ (ወ++ት) = Dillmann n6060, ወትከሥት 'and she uncovers'; Latin core: heart, make, mouth, open; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 17:12 ↔ 1 21:19 (J=0.62) +KJV word (92 17:12) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወካልአ** — 'other' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ካልአ (ወ+) = Dillmann n6017, ለካልዕ 'your others'; Latin core: brother, heart, other; paradigm: ካልዓ 'another' via ካልአ; ካልዕ 'another' via ካልአ; ካልዓነ 'another' via ካልአ [match]; fit: candidate recurs in 1/4 other occurrence verses (91 64:1) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **ወወሀበት** — 'gave' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ወሀበ (ወ++ት) = Dillmann n6398, ወሀበ 'he gave'; Latin core: carry, give, make, teach; paradigm: ወሀበከ 'who gave you' via ወሀበ; ወወሀበቶ 'and she gave it' via ወሀበ; ወወሀበከ 'and gave you' via ወሀበ [match]; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 31:2 ↔ 1 35:4 (J=0.33) +KJV word (92 25:11) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወወደይዎሙ** — 'cast' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ደይዎሙ 'put them, cast them' via ደይዎሙ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 90:24) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወውሉዶ** — 'sons' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ውሉዶ (ወ+) = Dillmann n6435, ውሉድ 'son, one born'; Latin core: son; fit: candidate recurs in 1/1 other occurrence verses (92 15:30) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወዜንውዎ** — 'tell' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 43:20 ↔ 1 45:13 (J=0.36) +KJV word (92 43:19) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወያአኲቱ** — 'thank' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 69:24) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወይሴብሑ** — 'glorify' → 'they praise' [REFINED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይሴብሑ 'they praise' via ይሴብሑ [synonym]; fit: candidate recurs in 3/6 other occurrence verses; paradigm family agrees; its wording is sharper (91 69:24) [secondary: other occurrences yielded nothing (segment mismatch×6)]
- **ወይሴብሕዎ** — 'glorify' → 'they praise him' [REFINED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይሴብሕዎ 'they praise him' via ይሴብሕዎ [synonym]; fit: candidate recurs in 1/3 other occurrence verses; paradigm family agrees; its wording is sharper (91 63:2) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወይባርክዎ** — 'bless' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (91 63:2) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወይቤላ** — 'said' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 12/12 other occurrence verses; parallel: 92 3:19 ↔ 1 3:5 (J=0.64, candidate absent); 92 14:23 ↔ 1 16:3 (J=0.5, candidate absent) (92 31:30) [secondary: other occurrences yielded nothing (segment mismatch×12)]
- **ወይጼልዩ** — 'prayed' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ይጼልዩ 'they pray' via ጼልዩ [match]; fit: candidate recurs in 3/3 other occurrence verses (91 39:5) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **ወድምሳሴ** — 'desolation' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 76:9) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወድቁ** — 'fell' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ወድቁ (identity) = Dillmann n6755, ወድቀ 'he fell'; Latin core: fall, heart, kill, sin; paradigm: ይወድቁ 'and they fell' via ወድቁ [match]; fit: candidate recurs in 2/2 other occurrence verses (91 90:4) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወጊሜ** — 'mist' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 89:4) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ወጠለ** — 'dew' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ጠለ (ወ+) = Dillmann n8758, ጠለ 'dew'; paradigm: በጠለ 'to be wet (with dew)' via ጠለ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 101:2) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ወጸሎቶሙ** — 'prayer' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base ጸሎቶሙ (ወ+) = Dillmann n9180, በጸሎቱ 'prayer'; paradigm: ጸሎቶሙ 'their prayer' via ጸሎቶሙ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 47:2) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ውሉድየ** — 'children' [CORROBORATED · paradigm] — lexicon [synonym/headword/headword-gloss]: base ውሉድ (+የ) = Dillmann n6435, ውሉድ 'son, one born'; Latin core: son; paradigm: ውሉድክሙ 'your children / your offspring' via ውሉድ [match]; fit: candidate recurs in 2/16 other occurrence verses; parallel: 92 42:18 ↔ 1 42:37 (J=0.41, candidate absent) (92 7:34) [secondary: other occurrences yielded nothing (segment mismatch×15, no anchors×1)]
- **ዐርከ** — 'friend' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አርኢ 'I show' via አር; አርክ 'friend' via አር; እምአርያም 'from on high' via አር [match]; fit: candidate recurs in 1/1 other occurrence verses (92 37:9) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ዐቅመ** — 'limit' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ዐቅመ (identity) = Dillmann n7094, ዓቅም 'measure, limit'; Latin core: end, heart, measure; fit: candidate recurs in 1/1 other occurrence verses (92 6:14) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ዐበይተ** — 'sea' → 'I made them great' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/fold-headword/headword-gloss]: base ዐበይ ([cst]) = Dillmann n7163, ዔበይ 'he is not great'; Latin core: house, part; paradigm: አበይከ 'he refused you' via አበይ; ዓበይተ 'great ones (of)' via አበይተ; አዕበይከ 'you have exalted, you magnified' via አበይ [mismatch]; fit: candidate recurs in 2/8 other occurrence verses; the entry's sense 'great' fits every occurrence; the candidate does not (92 2:11) [secondary: other occurrences yielded nothing (segment mismatch×7, no anchors×1)]
- **ዐዘቃተ** — 'wells' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 24:16 ↔ 1 26:15 (J=0.5) +KJV word; 92 24:18 ↔ 1 26:18 (J=0.62) +KJV word; 92 24:19 ↔ 1 26:20 (J=0.3) +KJV word (92 24:18) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ዕጣነ** — 'incense' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ዕጣነ (identity) = Dillmann n7374, ዕጣን 'incense'; paradigm: ወዕጣን 'and incense' via ዕጣ [match]; fit: candidate recurs in 0/1 other occurrence verses; parallel: 92 4:25 ↔ 2 40:27 (J=0.36) +KJV word (92 4:25) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ዘርእክሙ** — 'seed' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ዘርእ (+ክሙ) = Dillmann n7550, እምዘርዓ 'offspring'; Latin core: heart, nation; paradigm: ርእየ 'he saw' via ርእ; በርእየ 'to see' via ርእ; አርእዮ 'I show' via ርእ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 36:6) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ዘሰማይ** — 'heaven' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሰማይ (ዘ+) = Dillmann n2564, ሰማይ 'heaven'; Latin core: heart; paradigm: ለሰማይ 'to, for heaven' via ሰማይ; ሰማይኒ 'heaven also' via ሰማይ; በሰማይ 'in heaven' via ሰማይ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 18:5) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ዘተወልደ** — 'born' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ተወልደ (ዘ+) = Dillmann n6432, ተወልደ 'he was born'; Latin core: day; fit: candidate recurs in 7/7 other occurrence verses (91 106:16) [secondary: other occurrences yielded nothing (segment mismatch×7)]
- **ዘአምላክ** — 'ordinance' → 'God' [REFINED · lexicon (alt-sense fit)] — lexicon [mismatch/headword/headword-gloss]: base አምላክ (ዘ+) = Dillmann n1108, አምላክ 'God'; Latin core: name; paradigm: አምላ 'whose God (is the LORD)' via አምላ; አምላከ 'God of' via አምላ; ዘአምላ 'whose God (is the LORD)' via አምላ [mismatch]; fit: candidate recurs in 0/1 other occurrence verses; the entry's sense 'god' fits every occurrence; the candidate does not (92 21:23) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ዘዓመት** — 'year' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ዓመት (ዘ+) = Dillmann n6940, ዓመት 'year'; Latin core: year; paradigm: አመ 'when' via አመ; ዓመ 'year' via ዓመ; ለአመ 'until when' via አመ [match]; fit: candidate recurs in 2/2 other occurrence verses (92 30:20) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ዘይሰርር** — 'flies' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ዘይሠርር 'that flies' via ይሰርር [match]; fit: candidate recurs in 1/3 other occurrence verses (92 2:11) [secondary: other occurrences yielded nothing (segment mismatch×3)]
- **የዐጥን** — 'burnt' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 16:24) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ያመልክዎሙ** — 'worship' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ኢያመልክዎሙ 'they do not worship them' via ያመልክዎሙ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 12:5) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ይሕንጹ** — 'build' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 89:73) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ይብልዕዎ** — 'eat' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 49:17) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ይትሐነጽ** — 'built' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 93:7) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ደቂቅ** — 'sons' → 'children' [REFINED · lexicon] — lexicon [synonym/headword/bridge-majority]: base ደቂቅ (identity) = Dillmann n7957, ለደቂቁ 'children'; Latin core: child, heart, name, small, son; paradigm: ደቂቅከ 'your (m.) children of' via ደቂቅ [synonym]; fit: candidate recurs in 0/4 other occurrence verses; lexicon sense family agrees; its wording is sharper (92 23:16) [secondary: other occurrences yielded nothing (segment mismatch×4)]
- **ድማሑ** — 'summit' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 89:33) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ግብጻዊ** — 'saw' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 39:4 ↔ 1 39:3 (J=0.45) +KJV word (92 39:11) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ጥቡሰ** — 'roast' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 49:13 ↔ 2 12:9 (J=0.3) +KJV word (92 49:13) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ጼና** — 'smell' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 26:22 ↔ 1 27:27 (J=0.5) +KJV word (92 26:22) [secondary: other occurrences yielded nothing (segment mismatch×2)]
- **ፀሓይ** — 'sun' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ፀሓይ (identity) = Dillmann n9643, እምፀሐይ 'the sun'; Latin core: sun; fit: candidate recurs in 1/1 other occurrence verses (91 78:13) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ፀብአ** — 'war' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ፀብአ (identity) = Dillmann n9722, ፀብዓ 'war'; paradigm: ፀብዕኒ 'war also' via ጸብአ [match]; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 19:14 ↔ 1 25:27 (J=0.32, candidate absent) (92 19:14) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ፍልሰተ** — 'land' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 39:1 ↔ 1 37:1 (J=0.62) +KJV word (92 39:1) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ፍናዊሃ** — 'ways' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ፍናዊሁ 'his ways' via ፍናዊ; ፍናዊከ 'your ways' via ፍናዊ; ፍናዊክሙ 'your (pl.) ways' via ፍናዊ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 36:23) [secondary: other occurrences yielded nothing (segment mismatch×1)]
- **ፍናዊሆሙ** — 'ways' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ፍናዊሁ 'his ways' via ፍናዊ; ፍናዊከ 'your ways' via ፍናዊ; ፍናዊክሙ 'your (pl.) ways' via ፍናዊ [match]; fit: candidate recurs in 3/5 other occurrence verses (92 5:10) [secondary: other occurrences yielded nothing (segment mismatch×5)]
- **ፍጹመ** — 'perfect' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ፍጹመ (identity) = Dillmann n10123,10134, ፍጹም 'complete, perfect'; Latin core: full, knowledge, read, time, whole; fit: candidate recurs in 1/6 other occurrence verses; parallel: 92 15:3 ↔ 1 17:1 (J=0.47) +KJV word (92 25:20) [secondary: other occurrences yielded nothing (segment mismatch×6)]

### single_yield_segment_mismatch — 33 forms for ruling

_the event itself was a segment-level unique remainder (one unknown, one unaccounted word), but every other occurrence sat in a segment whose counts mismatched._

- **ለሰብዐቱ** — 'seven' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 40:4 ↔ 1 41:36 (J=0.4) +KJV word (92 40:4)
- **ሕይወታ** — 'life' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ሕይወታ (identity) = Dillmann n944, ሕይወት 'life'; Latin core: life, water; paradigm: ሕይወተ 'life of' via ሕይወ; ወሕይወተ 'and life' via ሕይወ; ዘሕይወት 'that life' via ሕይወ [match]; fit: candidate recurs in 2/2 other occurrence verses; parallel: 92 19:7 ↔ 1 5:20 (J=0.31, candidate absent) (92 35:7)
- **መርዔተ** — 'flocks' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ወመርዒቶ 'and his flock' via መርአ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 29:18)
- **መዐቱ** — 'wrath' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/bridge-majority]: base መዐቱ (identity) = Dillmann n1522, መዓቱ 'his wrath'; Latin core: anger; paradigm: እመዓቱ 'his wrath' via መአቱ [match]; fit: candidate recurs in 0/1 other occurrence verses (91 62:12)
- **ሥርዐት** — 'ordinance' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base ሥርዐት (identity) = Dillmann n1803, ወሥርዓቱ 'and his ordinance'; Latin core: heart, law; paradigm: ሥርዓተ 'his ordinance, his order' via ስርአ; ሥርዓቶ 'his ordinance, his order' via ስርአ; ወሥርዓቶ 'and his ordinance' via ስርአ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 32:11)
- **ቀዳማይ** — 'first' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ቀዳማይ (identity) = Dillmann n3620, ቀዳማዊ 'first'; Latin core: first; fit: candidate recurs in 2/2 other occurrence verses (91 76:5)
- **በመዋዕሊሆሙ** — 'days' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: መዋዕሊሁ 'his days' via መዋዕሊ; መዋዕሊነ 'our days' via መዋዕሊ; መዋዕሊከ 'your days' via መዋዕሊ [match]; fit: candidate recurs in 1/3 other occurrence verses (92 11:13)
- **በበድው** — 'desert' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base በድው (በ+) = Dillmann n4162, በድው 'desert, wilderness'; fit: candidate recurs in 0/1 other occurrence verses (91 42:3)
- **ተሰፈዉ** — 'hopeful' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (91 96:1)
- **ተከስበ** — 'circumcised' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 15:24 ↔ 1 17:27 (J=0.67) +KJV word; 92 16:14 ↔ 1 17:26 (J=0.33) +KJV word (92 16:14)
- **ትእዛዝ** — 'law' → 'his commandment' [REFINED · lexicon] — lexicon [synonym/headword/bridge-majority]: base ትእዛዝ (identity) = Dillmann n5845, በትእዛኡ 'his commandment'; Latin core: law; paradigm: ትእዛዝየ 'my commandment' via ትእዛዝ; ወትእዛዝከ 'command' via ትእዛዝ; ወትእዛዝየ 'and my command, and my authority' via ትእዛዝ [synonym]; fit: candidate recurs in 3/6 other occurrence verses; parallel: 92 15:29 ↔ 2 12:50 (J=0.33, candidate absent); lexicon sense family agrees; its wording is sharper (91 73:1) [secondary: other occurrences also: no anchors×1]
- **አውሥአኒ** — 'answered' [CORROBORATED · lexicon] — lexicon [match/headword/bridge-majority]: base አውሥአ (+ኒ) = Dillmann n6509, ወአውሥአ 'and he answered'; Latin core: answer, make, sing, soul, speak; paradigm: ወአውሥአኒ 'and he answered' via ውሥአኒ [match]; fit: candidate recurs in 4/6 other occurrence verses (91 24:6)
- **ወለአኩ** — 'sent' [CORROBORATED · lexicon-latin+fit] — lexicon [latin_match/body-paradigm/latin]: base ለአኩ (ወ+) = Dillmann n346; Latin core: send; fit: candidate recurs in 1/1 other occurrence verses (92 38:11)
- **ወልድከ** — 'son' [CORROBORATED · all-occurrence fit] — lexicon [synonym/headword/bridge-majority]: base ወልድ (+ከ) = Dillmann n6436, አዋልደ 'daughters (of Cain)'; Latin core: child, servant, son; fit: candidate recurs in 4/4 other occurrence verses; parallel: 92 26:27 ↔ 1 27:32 (J=0.31) +KJV word (92 26:19)
- **ወማያተ** — 'waters' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ማያት 'waters' via ማያ; ወማየ 'and water' via ወማ [match]; fit: candidate recurs in 1/1 other occurrence verses (92 2:2)
- **ወርእዩ** — 'behold' → 'he saw' [REFINED · lexicon] — lexicon [synonym/body-paradigm/headword-gloss]: base ርእዩ (ወ+) = Dillmann n2239, ርእየ 'he saw'; Latin core: come, joy, know, see, understand; paradigm: ርእዩ 'they saw' via ርእዩ; ዘርእዩ 'that they saw' via ርእዩ; በዘርእዩ 'that they saw' via ርእዩ [synonym]; fit: candidate recurs in 0/3 other occurrence verses; lexicon sense family agrees; its wording is sharper (91 5:3)
- **ወቀዳሚ** — 'first' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ቀዳሚ (ወ+) = Dillmann n3618, ቀዳሚ 'first'; Latin core: beginning, first, heart, old; paradigm: ቀዳሚት 'first (f.)' via ቀዳሚ; እምቀዳሚ 'from the first' via ቀዳሚ; እምዘቀዳሚ 'from that first, from the former' via ቀዳሚ [match]; fit: candidate recurs in 0/1 other occurrence verses (91 72:4)
- **ወቅዱሳን** — 'holy' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ቅዱሳን (ወ+) = Dillmann n3631, ቅዱስ 'holy'; Latin core: heart, holy, part; paradigm: ቅዱሳተ 'holy ones' via ቅዱሳ; ቅዱሳን 'holy ones' via ቅዱሳን; ወቅዱሳትየ 'and my holy ones' via ወቅዱሳ [match]; fit: candidate recurs in 6/7 other occurrence verses (91 38:5) [secondary: other occurrences also: no anchors×1]
- **ወበሣልስት** — 'third' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base ሣልስ (ወ+በ++ት) = Dillmann n1693, ሣልስ 'third'; Latin core: day, part; paradigm: ወበሣልስተ 'and on the third' via በሣልስ [match]; fit: candidate recurs in 2/3 other occurrence verses; parallel: 92 2:5 ↔ 1 1:9 (J=0.3, candidate absent) (92 2:5) [secondary: other occurrences also: no anchors×1]
- **ወበሳኒታ** — 'second' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 2/2 other occurrence verses (92 47:11)
- **ወተኆለቆ** — 'counted' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 14:6 ↔ 1 15:6 (J=1.0) +KJV word (92 14:6)
- **ወእግዚእ** — 'lord' [CORROBORATED · lexicon] — lexicon [match/headword/headword-gloss]: base እግዚእ (ወ+) = Dillmann n5914,8600, እግዚእ 'lord'; Latin core: lord, name; fit: candidate recurs in 2/2 other occurrence verses (91 89:14)
- **ወከፈለ** — 'divided' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (92 36:12)
- **ወይሠርቅ** — 'rises' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: ዘአሠርቅ 'who makes (the sun) rise' via ሠርቅ; ዘይሠርቅ 'that rises (shines forth)' via ሠርቅ [match]; fit: candidate recurs in 4/4 other occurrence verses (91 73:8)
- **ወይዕቀብዋ** — 'observe' → 'keeping, guarding (subjunctive stem)' [REFINED · lexicon] — lexicon [synonym/fold-headword/headword-gloss]: base ዕቀብ (ወ+ይ~+ዋ) = Dillmann n7121,7122, ዕቀብ 'keeping, guarding (subjunctive stem)'; paradigm: ይዕቀብ 'he keeps' via ይዕቀብ [synonym]; fit: candidate recurs in 1/1 other occurrence verses; lexicon sense family agrees; its wording is sharper (92 33:18)
- **ወደምሰሰ** — 'destroyed' [CORROBORATED · lexicon-latin+fit] — lexicon [latin_match/headword/latin]: base ደምሰሰ (ወ+) = Dillmann n7859; Latin core: destroy, name; fit: candidate recurs in 1/1 other occurrence verses (92 5:11)
- **ወጽድቀ** — 'righteousness' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ጽድቀ (ወ+) = Dillmann n9563, ጽድቅ 'righteousness'; Latin core: mercy, power, true, truth; paradigm: ጽድቀ 'righteousness of' via ጽድቀ [match]; fit: candidate recurs in 2/2 other occurrence verses (92 30:19)
- **ዘትውልደ** — 'generations' [CORROBORATED · lexicon] — lexicon [match/body-paradigm/headword-gloss]: base ትውልደ (ዘ+) = Dillmann n6448, ትውልድ 'generation'; Latin core: nation; paradigm: ትውልደ 'generation of' via ትውልደ; ለትውልደ 'to generation' via ትውልደ [match]; fit: candidate recurs in 0/1 other occurrence verses (92 22:9)
- **ዘአባግዕ** — 'sheep' [CORROBORATED · paradigm] — lexicon: no usable entry locus / no English bridge; paradigm: አባግዓ 'sheep' via አባግአ; አባግዒሁ 'his sheep' via አባግአ; ወአባግዓ 'and sheep' via አባግአ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 89:14)
- **ዘይሰክብ** — 'lieth' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 3/3 other occurrence verses (92 33:10)
- **ይመጽኣ** — 'come' [CORROBORATED · lexicon] — lexicon [match/fold-headword/headword-gloss]: base መጽኣ (ይ~) = Dillmann n1653, መጽአ 'he came'; Latin core: come; paradigm: ዘመጽአ 'who came' via መጽአ; ይመጽአ 'he comes' via መጽአ; ወመጽአተ 'and she came' via መጽአ [match]; fit: candidate recurs in 1/1 other occurrence verses (91 69:17)
- **ይትበሀል** — 'said' [CORROBORATED · fit+parallel] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 1/1 other occurrence verses; parallel: 92 18:13 ↔ 1 22:14 (J=0.55) +KJV word (91 58:5)
- **፰ክፍለ** — 'eight' [CORROBORATED · all-occurrence fit] — lexicon: no usable entry locus / no English bridge; fit: candidate recurs in 4/4 other occurrence verses (91 72:30)

## CONTRADICTED — candidates the evidence kills

| form | candidate | better sense (where the evidence gives one) | reason | refs |
|---|---|---|---|---|
| ህልወ | recognize | existing, who is | hapax | 92 1:6 |
| ለሐዲስ | renew | new | formulaic_context | 92 6:17 |
| ለመኑ | hold | who? | positional_pairing | 91 56:2 |
| ለማይ | eternity | water | hapax | 91 69:21 |
| ለርእሱ | himself | his head | positional_pairing | 92 29:18 |
| ለርእየ | ear | he saw | positional_pairing | 91 85:2 |
| ለሴም | shem | and Shem | proper_name | 92 7:11 |
| ለንጉሠ | gomorrah | king | proper_name | 92 13:22 |
| ለአንስት | hardness | women | hapax | 91 16:3 |
| ለካልኡ | brother | your others | positional_pairing | 91 56:7 |
| ለክህነት | made | priesthood | positional_pairing | 92 32:1 |
| ለክቡር | reason | honoured / glorious ones, nobles | hapax | 91 14:21 |
| ለዓም | year | year | hapax | 92 49:7 |
| ለዓሥር | nineteenth | and the tenth | formulaic_context | 92 4:29 |
| ለዛቲ | penalty | this (f.) | positional_pairing | 91 6:3 |
| ለግብጽ | egyptians | Egypt | proper_name | 92 48:12 |
| ላሕይ | form | beautiful | hapax | 92 28:5 |
| ልዕልት | country | Jes. 6,1 | hapax | 92 18:2 |
| ሕሡመ | injure | and the evil ones | hapax | 92 36:11 |
| ሕፅኑ | bosom | and their bosom | hapax | 92 23:2 |
| መሓሪ | merciful | merciful | hapax | 91 60:5 |
| መንበሩ | throne | thrones | single_yield_segment_mismatch | 91 18:8 |
| መንክረ | great | wonder, miracle | hapax | 91 34:1 |
| መዐት | dwell | his wrath | positional_pairing | 91 60:5 |
| መዝገበ | chamber | your treasuries | positional_pairing | 91 60:21 |
| ማሰኑ | done | perishes | hapax | 91 12:4 |
| ማኅፈደ | high | and the moon also | positional_pairing | 91 89:73 |
| ማእከላ | centre | in the midst of | positional_pairing | 92 8:19 |
| ምሴታት | evenings | evening | hapax | 92 49:11 |
| ረከብከ | didst | he found | hapax | 92 47:11 |
| ርስዐት | arose | her forgetfulness | hapax | 91 8:2 |
| ርኩስት | impure | unclean | hapax | 91 5:4 |
| ሰብዓተ | opened | seventy | positional_pairing | 92 5:24 |
| ሰብዓቲሆሙ | costum | seventy | hapax | 92 16:24 |
| ሰከዩ | glorious | your refuge | hapax | 91 45:3 |
| ሰደዶ | ram | and he drove away | formulaic_context | 91 89:47 |
| ስምዓተ | tidings | he heard | hapax | 92 23:13 |
| ቀሠፈ | abram | you scourged me | proper_name | 92 13:13 |
| ቀትለ | ftheyf | who killed us | positional_pairing | 91 12:6 |
| ቀትለነ | murder | who killed us | hapax | 91 103:15 |
| ቀደሙከ | mother | he went before | hapax | 91 32:6 |
| ቅድመተ | my | before | hapax | 92 37:3 |
| ቈጽል | boughs | and leaves | hapax | 92 16:30 |
| በሐኵ | single | and to the rams | hapax | 92 18:12 |
| በመካናቲሆሙ | places | place | hapax | 91 82:9 |
| በመዋዕል | went | days | positional_pairing | 92 46:5 |
| በማእከሎሙ | numbered | in the midst of | positional_pairing | 91 70:3 |
| በምንት | whereby | something, anything | hapax | 92 14:8 |
| በምንዳቤሆሙ | tribulation | affliction | hapax | 91 98:13 |
| በሠሉስ | tlii^d | three (days) | hapax | 92 18:3 |
| በረድ | hail | and hail | single_yield_segment_mismatch | 91 60:17 |
| በስም | name | name | hapax | 92 36:7 |
| በቀዳሚ | oath | first | formulaic_context | 92 24:21 |
| በቃል | exceeding | voice, word | positional_pairing | 92 26:29 |
| በቈለ | till | sprouts | hapax | 91 90:9 |
| በበጊዜሆሙ | several | time | positional_pairing | 91 90:5 |
| በትውልድ | come | generation | hapax | 92 23:14 |
| በትዕግሥተ | patience | part of በትዕግሥት, 'in patience' (split before ግሥት in this witness) | hapax | 92 19:4 |
| በአፍ | words | mouth | hapax | 91 5:4 |
| በአፍአ | outside | mouth | hapax | 92 49:16 |
| በእሉ | wait | these | positional_pairing | 91 108:2 |
| በእበድክሙ | perish | madness | hapax | 91 98:9 |
| በእንቲአክሙ | remember | because of, for the sake of | single_yield_segment_mismatch | 91 104:1 |
| በዓለ | feast | to, for | positional_pairing | 92 6:21 |
| በጽንዐ | hearts | with firmness | positional_pairing | 91 16:3 |
| ቡርክት | entirely | blessed (be) | hapax | 91 27:1 |
| ባልሖ | delivered | he delivers them | hapax | 92 32:7 |
| ብንያምሃ | pregnant | Benjamin | positional_pairing | 92 32:3 |
| ብእሲተከ | wife | man | formulaic_context | 92 28:2 |
| ብዙኀ | manifold | in much | positional_pairing | 91 98:1 |
| ብዝኀ | many | multitude | hapax | 91 60:15 |
| ብዝኆሙ | hosts | multitude | hapax | 92 48:12 |
| ተሰምዐ | offered | your (f.) land | positional_pairing | 91 47:4 |
| ተውህበት | whence | it is given | positional_pairing | 91 46:5 |
| ተውህቦ | whatever | it is given | formulaic_context | 92 42:1 |
| ተጸመሙ | exceedingly | and they kept silent | hapax | 91 90:7 |
| ትየብስ | afraid | dry land | hapax | 91 101:7 |
| ትድኅኑ | launches | savior | formulaic_context | 91 102:1 |
| ትጸላእ | leah | his enemy | proper_name | 92 28:12 |
| ኀየለ | famine | and who is strong | positional_pairing | 92 42:15 |
| ኀይሉ | preserved | strength | positional_pairing | 91 62:7 |
| ኀይላቲሁ | powers | strength | hapax | 92 49:4 |
| ኀይል | power | strength | positional_pairing | 91 61:10 |
| ኀጥኣን | whither | and they sinned | hapax | 91 97:3 |
| ነሥኦሙ | seized | you took | hapax | 91 13:3 |
| ነኪረ | any | strangers | hapax | 92 16:25 |
| ነዋኀ | tower | long | positional_pairing | 91 89:73 |
| ነዋኃን | shaken | long | positional_pairing | 91 1:6 |
| ነገርየ | my | words of | single_yield_no_english | 91 85:2 |
| አምጣነ | measure | in proportion as | positional_pairing | 91 93:13 |
| አምጽኡ | became | gift | hapax | 92 34:13 |
| አርእዩ | show | he saw | hapax | 91 105:1 |
| አሰምዕ | exhort | wax | positional_pairing | 91 91:3 |
| አስሐትያ | hoar-frost | and frost | single_yield_segment_mismatch | 91 60:17 |
| አቀሞሙ | sheep | he set up | hapax | 91 89:36 |
| አቅረቡ | table | I brought near | hapax | 91 89:50 |
| አቡየ | my | give! (pl.) | positional_pairing | 92 25:3 |
| አብኦሙ | bring | father | hapax | 92 1:7 |
| አብዝኀ | my | by abundance | single_yield_segment_mismatch | 92 25:7 |
| አብዳን | fools | my folly | hapax | 91 98:9 |
| አኀዘ | butt | she seizes | positional_pairing | 91 89:43 |
| አንሥአኒ | mahalalel | he lifted up | proper_name | 91 83:6 |
| አንስታይ | feminine | and drink | hapax | 91 54:8 |
| አንበረ | actual | and he set you | positional_pairing | 91 89:77 |
| አንተሁ | m | you (m.) yourself | hapax | 92 26:19 |
| አንጽሓ | cleanse | pure (fem.) | hapax | 91 10:20 |
| አኰቴተ | thanks | praise, thanksgiving | hapax | 92 25:11 |
| አውሥአ | esau | and he answered | proper_name | 92 37:18 |
| አዕርክተ | friends.1 | friend | hapax | 92 30:21 |
| አዕይንተ | grievous | eyes of | hapax | 92 17:5 |
| አጸብዐ | fingers | war | hapax | 92 25:11 |
| ኢበረሲዕ | either | wicked, impious | hapax | 91 5:8 |
| ኢአመነ | believed | whether | hapax | 91 63:7 |
| ኤሊም | elim | to Eli | proper_name | 92 50:1 |
| እመልዕልተ | went | above | single_yield_segment_mismatch | 92 15:22 |
| እማኅፈድ | forth | and the moon also | hapax | 92 31:6 |
| እምነገደ | wife | he journeyed | hapax | 92 41:2 |
| እምአይቴ | acknowledge | where | positional_pairing | 91 46:5 |
| እምእሉ | profit | these | hapax | 92 12:2 |
| እምእክል | harvest | food | hapax | 92 45:12 |
| እምውስቴታ | forth | he took (it) away | single_yield_segment_mismatch | 92 5:32 |
| እምዐረብ | west | Arabia / the Arabs | hapax | 92 9:9 |
| እምዝየ | side | then, afterwards | single_yield_no_anchors | 91 89:43 |
| እምዲበ | off | upon | positional_pairing | 91 10:20 |
| እምድኅሬሁ | killed | after, behind | formulaic_context | 92 4:31 |
| እምገብሩ | servant | to the doer of | formulaic_context | 92 45:3 |
| እተከሥቱ | mysteries | it is revealed | hapax | 91 16:3 |
| እኁዝ | ram | held, seized ones | positional_pairing | 92 18:12 |
| እኅዋሆሙ | younger | brother | hapax | 92 42:8 |
| እንበለ | growetli | except me | positional_pairing | 92 37:6 |
| እዝነከ | incline | and ear | hapax | 91 85:2 |
| ከሠተ | bilhah | and she uncovers | proper_name | 92 33:8 |
| ክልኤሆን | two | to both of you | positional_pairing | 92 23:1 |
| ወሀለዉ | grieving | and he spent the day | positional_pairing | 92 34:13 |
| ወሀብኩ | glory | he gave | single_yield_no_english | 91 90:40 |
| ወለለ | each | to, for to, for to, for | single_yield_no_anchors | 92 5:15 |
| ወለነፋስ | west | wind | hapax | 91 77:2 |
| ወለአቡሆሙኒ | father | give! (pl.) | hapax | 92 43:22 |
| ወለአብዳን | foolish | my folly | hapax | 91 98:1 |
| ወለአጽንዖ | strengthen | he strengthens you | hapax | 92 19:25 |
| ወለክልኤ | twofold | to both of you | hapax | 92 6:21 |
| ወለጠቢባን | transgress | from the wise | positional_pairing | 91 98:9 |
| ወለጽንዐ | firmament | with firmness | hapax | 91 18:2 |
| ወሊባኖስ | date | Lebanon | hapax | 92 13:6 |
| ወላህበ | overf | your flame | hapax | 91 108:4 |
| ወላሕይት | handsome | beautiful | hapax | 92 28:5 |
| ወላዕሌሆን | brother | above | hapax | 92 25:6 |
| ወልደከ | beloved8 | daughters (of Cain) | positional_pairing | 92 18:2 |
| ወመልአ | told | full (of) | positional_pairing | 92 43:1 |
| ወመንክር | wonderful | wonder, miracle | positional_pairing | 92 36:7 |
| ወመንገለ | west | toward, in the direction of | positional_pairing | 91 26:4 |
| ወመንግሥት | dominion | kingdom | positional_pairing | 91 93:7 |
| ወመጠወ | gave | and we will give up | hapax | 91 89:60 |
| ወምሕረታ | affection | and they will not have mercy on them | hapax | 92 25:23 |
| ወምኑነ | revealed | despised ones | hapax | 91 16:3 |
| ወምኑን | abominable | despised ones | hapax | 92 30:13 |
| ወምንተኒ | years | something, anything | formulaic_context | 92 25:4 |
| ወሞተት | leah | the dead | proper_name | 92 36:21 |
| ወሣህሎ | grace | in mercy | formulaic_context | 92 45:3 |
| ወሥርዐተ | made | and his ordinance | positional_pairing | 91 93:4 |
| ወሥርዐት | law | and his ordinance | hapax | 91 93:6 |
| ወረሰይዎ | ordained | he made me | hapax | 92 32:1 |
| ወራብዕተ | kirg | fourth | hapax | 92 45:12 |
| ወራእየ | face | their appearance | positional_pairing | 91 14:21 |
| ወሰማይ | back | heaven | positional_pairing | 91 80:2 |
| ወሰምዕ | testimony | wax | hapax | 92 3:14 |
| ወሰረረ | haran | that fly | proper_name | 92 12:14 |
| ወሰብሑ | glorified | he praised me | hapax | 91 69:26 |
| ወሰብዑ | seven | men | hapax | 92 32:21 |
| ወሰብዓ | seventy-five | seventy | formulaic_context | 92 23:8 |
| ወሰደድዎሙ | sons | and he drove away | hapax | 92 38:9 |
| ወሲና | sinai.5 | Sinai | hapax | 92 50:1 |
| ወሴምሃ | shem | and Shem | proper_name | 92 19:27 |
| ወሴምኒ | shem | and Shem | proper_name | 92 9:2 |
| ወስማዕ | hither | hear! | hapax | 91 15:1 |
| ወስምዐ | abram | he heard | proper_name | 92 14:23 |
| ወስምዕ | testimony | he heard | hapax | 92 2:33 |
| ወስርየተ | granted | a noun: height, ὕψος Gen. 6,15 | hapax | 92 33:15 |
| ወቀንአ | laban | and be zealous | proper_name | 92 28:30 |
| ወቅድመ | prince | before | positional_pairing | 92 18:9 |
| ወበብዙኅ | manifold | in much | hapax | 91 103:3 |
| ወበትረ | father-in-law | patriarch | hapax | 92 41:18 |
| ወበኀይል | blow | strength | hapax | 91 34:3 |
| ወበአሐዱ | first | one | formulaic_context | 92 17:1 |
| ወበዓለ | feast | to, for | positional_pairing | 92 6:21 |
| ወበዓሥር | eleventh | and the tenth | formulaic_context | 92 4:16 |
| ወበዛቲ | day | this (f.) | positional_pairing | 92 14:20 |
| ወበድኅረ | thereupon | after, behind | hapax | 91 65:4 |
| ወበፍጻሜሁ | close | and to the women | formulaic_context | 92 4:29 |
| ወቡሩክ | all | blessed | positional_pairing | 91 9:4 |
| ወተሀውኮ | convulsion | of the sea (with enclitic -ሰ) | hapax | 91 67:5 |
| ወተመይጦ | simeon | turning back, conversion | proper_name | 92 34:21 |
| ወተሰጥሙ | drowned | and they were not drowned | positional_pairing | 91 89:27 |
| ወተቈጥዐ | indignant | and he was indignant | hapax | 92 47:12 |
| ወተናገረቶ | son | and they speak / converse | formulaic_context | 92 25:1 |
| ወተከድነ | covered | who is covered | formulaic_context | 91 89:1 |
| ወተከድነት | covered | who is covered | hapax | 91 90:18 |
| ወተዐቀብ | uncleanness | and keeping (from) | positional_pairing | 92 21:23 |
| ወተዐደዉ | passed | he transgressed | hapax | 92 49:4 |
| ወተዘከረ | joseph | remember | proper_name | 92 39:7 |
| ወትተክሉ | cities | plant | hapax | 92 7:35 |
| ወኀየለ | became | and who is strong | positional_pairing | 92 42:13 |
| ወኃምስ | fifteenth | for the five | positional_pairing | 91 78:7 |
| ወኅቡኣት | rau | hidden | hapax | 91 16:3 |
| ወነጸረ | looked | and you look | hapax | 92 14:5 |
| ወአልቦን | deep | there is no | hapax | 91 26:5 |
| ወአሰረ | highway | and he bound | positional_pairing | 91 56:6 |
| ወአስተርአየት | firmament | and they appeared | hapax | 92 2:6 |
| ወአስተስረየ | atonement | he interceded | hapax | 92 6:2 |
| ወአበሰ | impiously | he sinned | hapax | 92 30:10 |
| ወአነተኒ | clo | I for my part | hapax | 92 33:18 |
| ወአውፅአተከ | took | she brings forth | hapax | 92 47:6 |
| ወአውፅኦ | sent | she brings forth | positional_pairing | 92 16:7 |
| ወአፍቀረቶ | rebecca | he loved | proper_name | 92 19:31 |
| ወኢኀደገት | bedsu'el | you leave | proper_name | 92 41:7 |
| ወኢኀደጉ | neither | you leave | hapax | 91 90:4 |
| ወኢነበረ | times | you sit | hapax | 92 11:20 |
| ወኢኮነ | eyes | it was, it became | positional_pairing | 91 106:5 |
| ወኢወልድ | father | daughters (of Cain) | hapax | 91 56:7 |
| ወኢይቤ | single | he said | hapax | 92 19:9 |
| ወኢገብረ | commit | to the doer of | hapax | 92 41:24 |
| ወኢጽንዐ | firmament | with firmness | hapax | 91 18:12 |
| ወኢፈቀደ | refused | we do not wish | hapax | 92 39:7 |
| ወእመቦ | either | if indeed | hapax | 92 36:9 |
| ወእምቅኔ | egypt | he serves | proper_name | 92 49:6 |
| ወእምኔሃ | come | from | hapax | 91 76:12 |
| ወእምአንስርት | kites | eagle | hapax | 91 90:4 |
| ወእምከ | years | its mother | hapax | 91 32:6 |
| ወእምዝየ | dogs | then, afterwards | positional_pairing | 91 89:43 |
| ወእምይእዜ | henceforth | now | positional_pairing | 91 14:5 |
| ወእስመ | lamented | for, because | positional_pairing | 92 41:24 |
| ወከልአ | withholds | he took away | hapax | 91 101:2 |
| ወኪያሆሙ | destroyed | they themselves | hapax | 91 89:60 |
| ወካልእ | another | your others | single_yield_segment_mismatch | 91 89:18 |
| ወክሳዶሙ | stiff | her neck | hapax | 92 1:7 |
| ወክቡራን | honoured | honoured / glorious ones, nobles | hapax | 91 24:6 |
| ወወሀብኩ | my | he gave | hapax | 92 36:14 |
| ወወለደ | begat | he begot | formulaic_context | 92 4:27 |
| ወወለድክሙ | giants | he begot | hapax | 91 15:3 |
| ወወፅአት | rebecca | he went out | proper_name | 92 31:6 |
| ወወፅኡ | simeon | he went out | proper_name | 92 38:8 |
| ወዐሠረ | tithed | track, course | single_yield_no_anchors | 92 32:8 |
| ወዐቀቦ | hidden | you (f.) keep | single_yield_segment_mismatch | 91 62:7 |
| ወዐጸድ | all | in the courts (of paradise) | hapax | 91 93:6 |
| ወዑቃቤ | watch | keeping, guard | hapax | 92 25:2 |
| ወዘረዓድ | tartarus | and in trembling | proper_name | 91 20:2 |
| ወዘኅቡእ | revealed | hidden | hapax | 91 64:2 |
| ወዘዲበ | liver | upon | positional_pairing | 92 21:8 |
| ወዝንቱኒ | fragrant | this | hapax | 91 25:4 |
| ወይረስዑ | forget | they forgot him | hapax | 92 1:14 |
| ወይተክሉ | set | plant | positional_pairing | 92 49:18 |
| ወዳግም | week | second | formulaic_context | 92 41:1 |
| ወድልወ | ready | worthy, fit (pl.) | hapax | 92 49:6 |
| ወጸሓፌ | scribe | and I myself | hapax | 91 15:1 |
| ወጽንዐ | power | with firmness | hapax | 92 31:18 |
| ወፈውሰ | explained | healing, remedy | single_yield_no_anchors | 92 10:12 |
| ውስቴቶሙ | amongst | he took (it) away | single_yield_segment_mismatch | 91 24:4 |
| ውስጥ | inwards | inside, interior | hapax | 92 21:8 |
| ዐመፃሆሙ | unrighteousness | by injustice | hapax | 91 65:10 |
| ዐሠርተ | producing | part of ትትዓሠር, 'you will be punished' (split after ትት in this witness) | formulaic_context | 92 40:12 |
| ዐርገት | ascended | they ascend | hapax | 91 47:1 |
| ዐቀበ | observed | you (f.) keep | single_yield_segment_mismatch | 92 6:19 |
| ዐቃቢሁ | guardian | and keeper of | single_yield_segment_mismatch | 92 35:17 |
| ዐበይት | islands | he is not great | positional_pairing | 92 9:13 |
| ዐጠነ | burnt | and they burned incense | positional_pairing | 92 4:25 |
| ዐጸድ | weeks | in the courts (of paradise) | formulaic_context | 92 47:10 |
| ዐጽቀ | leafy | branches | hapax | 92 16:30 |
| ዐፀወ | closes | trees | hapax | 91 101:2 |
| ዓሥር | tenth | and the tenth | positional_pairing | 92 6:27 |
| ዕልወት | apostate | to rebellion | positional_pairing | 91 93:9 |
| ዕረፍተ | little | rest | single_yield_no_anchors | 91 63:6 |
| ዕፅዋነ | closed | tree, wood | hapax | 91 41:4 |
| ዘመኑ | maketh | who? | hapax | 91 22:6 |
| ዘመንገለ | east | toward, in the direction of | positional_pairing | 91 30:3 |
| ዘመዐዛ | cinnamon | for fragrance | hapax | 91 30:3 |
| ዘመዱ | generations | after his kind | hapax | 92 40:9 |
| ዘመድ | double | after his kind | single_yield_no_anchors | 92 6:21 |
| ዘምስሌነ | how | another (m.), the other | hapax | 92 35:13 |
| ዘርእ | irom | offspring | positional_pairing | 92 16:26 |
| ዘርእሱ | summit | his head | hapax | 91 25:3 |
| ዘርኵስ | errors | and impurity, abomination | hapax | 92 9:15 |
| ዘቀተሉ | put | he killed | positional_pairing | 92 30:25 |
| ዘብእሲ | taking | man | hapax | 92 35:11 |
| ዘተኀጥአ | escaped | who rebukes him | hapax | 91 89:17 |
| ዘተከሥተ | name | it is revealed | hapax | 91 69:26 |
| ዘተውህበኒ | lot | it is given | hapax | 91 37:4 |
| ዘኀሠሠ | deviseth | he seeks them | hapax | 92 36:9 |
| ዘነፍስክሙ | required | soul | hapax | 92 7:32 |
| ዘአልቦቱ | blame | to him who has no one | hapax | 91 67:1 |
| ዘአንበረ | put | and he set you | hapax | 92 27:26 |
| ዘኢከልአ | withheld | he took away | formulaic_context | 92 45:3 |
| ዘእምኔሁ | oath | from | positional_pairing | 92 36:7 |
| ዘእምዕራብ | quarter | the west | hapax | 91 77:2 |
| ዘከመዝ | suit | according to | positional_pairing | 91 22:6 |
| ዘዐመፃ | unrighteousness | by injustice | hapax | 91 48:7 |
| ዘዐውሎ | darkness | and a storm | hapax | 91 17:2 |
| ዘዘርኡ | fifth | he sowed | hapax | 92 45:12 |
| ዘይምሕረነ | pity | and they will not have mercy on them | hapax | 92 35:11 |
| ዘጸሐፈ | enoch | which was written | proper_name | 91 108:1 |
| ዚአሃ | proceed | because of them, for their sake | positional_pairing | 91 67:7 |
| ይወልድ | revolution | daughters (of Cain) | positional_pairing | 91 43:2 |
| ይወፅኡ | forth | he went out | positional_pairing | 92 46:5 |
| ይዕቀብከ | preserve | keeping, guarding (subjunctive stem) | hapax | 92 22:23 |
| ይዕቀቦን | preserve | you (f.) keep | hapax | 92 45:16 |
| ይድኅኑ | all | savior | positional_pairing | 91 106:16 |
| ይግዕሩ | supplication | and they cry out | hapax | 91 12:6 |
| ደኃርያን | wrought | latter, last | positional_pairing | 91 90:17 |
| ደዌሆሙ | noah | and sickness | proper_name | 92 10:12 |
| ድኅሬሁ | joseph | after, behind | proper_name | 92 34:17 |
| ገዓሮሙ | ascended | and their groaning | hapax | 91 9:10 |
| ገጽኒ | presence | face | hapax | 92 2:2 |
| ጊዜያት | periods | time | hapax | 92 30:20 |
| ግርማ | dread | his majesty | single_yield_segment_mismatch | 92 30:26 |
| ግብራ | celebrate | work, deed | hapax | 92 6:21 |
| ግብርከ | deeds | work, deed | single_yield_segment_mismatch | 92 21:15 |
| ግብሮ | spirits | work, deed | positional_pairing | 91 36:4 |
| ግፍዐ | violence | the violent (ones) | single_yield_no_anchors | 91 65:6 |
| ግፍዕ | increase | the violent (ones) | positional_pairing | 91 91:5 |
| ጸሓፌ | scribe | and I myself | hapax | 91 12:4 |
| ጸውዐቶ | rebecca | a call | proper_name | 92 35:1 |
| ጻድቅት | account | righteous | hapax | 92 5:19 |
| ጽንዐ | firmament | with firmness | hapax | 91 18:5 |
| ጽዋዐ | me | your cup also | hapax | 92 43:2 |
| ፈርሁ | all | you fear | positional_pairing | 91 13:3 |
| ፈነወት | brought | he sent | hapax | 92 41:18 |
| ፍጻሜሁ | seven | and to the women | formulaic_context | 92 3:17 |
| ፍጽምት | perfect | and completeness (perfection) | positional_pairing | 92 36:23 |

## UNRESOLVED

1381 forms remain single-witness leads: no independent route corroborates or kills the candidate. By reason: proper_name 112, formulaic_context 133, hapax 760, single_yield_no_english 5, single_yield_no_anchors 31, positional_pairing 272, single_yield_segment_mismatch 68. They stay MEDIUM candidates for a future witness (a Leslau attestation, a collaborator, or a second alignment event), exactly as the Meqabyan residue does.

**Caveat restated from the pass:** Charles is a translation, not a lexicon. CORROBORATED here means an independent in-house witness agrees with his rendering — it is the strongest grade this evidence base supports, and every form above still goes to Kit as a batch list before anything is applied.

---

## APPLY RECORD — audited set (354 clean + 33 corrected), 2026-12-22

**Ruling:** Kit, 2026-12-22 ~17:54 PT — "Rule in the 354 plus the 33 with
their audited corrections." This replaced the stopped unaudited-387 apply;
the live layer was verified untouched at 9,408 rows / 447 unresolved
before this run.

**What was applied:** all 387 CORROBORATED + REFINED forms as INSERTs into
`meqabyan_gloss` (bucket 'A', gloss_lang 'en', tokens = occ in books
91/92, gloss_brief = gloss, route 'charles-alignment+<deciding research
route>', proper_name from the research name_flag — except the 33
corrected rows, which are all proper_name 0):

- **354 clean** (`clean_354.csv`) at their audited glosses, the 13 audit
  wording fixes folded in (ለውሉድከ 'thy sons/children', ሠርቀ 'new moon',
  ባእ 'go in / enter', ትእዛዝ 'commandment', ኃምስት 'fifth', ኢትረድ 'go down',
  ወርኁቀ 'and long/slow (of anger)', ወአቀመ 'he set up / detained',
  ወእምወርኅ 'moon/month', ወይባርኮ 'he blesses/blessing him',
  ወይወፅኡ 'they go out', ወይዕቀብዋ 'they shall keep/observe it',
  ይትበሀል 'it is/will be said').
- **33 corrected** (`held_33.csv` forms) at the audit's corrected glosses
  — table below. Note: `held_33.csv`'s own gloss column still carries the
  ORIGINAL candidates; the corrections live in audit-A/B/C.md and were
  taken from there. Each applied row's evidence records both the original
  candidate and the correction with its verse evidence.

**The 33 corrections (original candidate → applied gloss):**

| form | original | applied |
|---|---|---|
| ለአኪተ | Rachel | (for/as) a handmaid, maid |
| ርእየት | Rachel | she saw |
| ጸውዐት | Jacob | she called |
| ጥበ | day | breast |
| ወትእልፊተ | ten | ten thousands / myriads |
| አሕስሊሆሙ | filled | their sacks |
| ንሰብሖ | you praise him | we praise/glorify him |
| ወርእዩ | he saw | they saw / behold (pl.) |
| ዘትውልደ | generations | birth, generation |
| ወ፫ወርኀ | months | and three months |
| ፰ክፍለ | eight | eight parts |
| ኢንሰምዐከ | hear! | hearken |
| ወንግር | let me tell you | say |
| ዑቃቤ | keeping, guard | ordinance, observance |
| ይቀትልዎሙ | and he kills them | slay |
| ሀለወት | he disobeyed, he transgressed | she/it is, was |
| ስምዑ | he heard | hear, hearken (pl. imp.) |
| በመሐላ | swear | by/in an oath |
| ብርሃኖ | accomplishes | her light |
| አውፅእዋ | she brings forth | bring her forth; they brought her forth |
| ኢይንሣእ | take | I shall not take |
| እብለከ | woe to you (f.) | I say/tell you |
| እብለክሙ | woe to you (f.) | I tell you (pl.) |
| ክሱበ | uncircumcised | circumcised |
| ወተረክበ | it / he will not be found | and he/it was found |
| ወአንበረኒ | and he set you | and he set me |
| ወኢያስተርኢ | appear | and it shall not appear |
| ወኢይትዐደዉ | transgress | and they do not transgress |
| ወኢይፈርሁ | feared | and they no longer fear |
| ወእምኲሉ | sin | and from all |
| ዐበይተ | I made them great | great |
| ግብጻዊ | saw | the Egyptian |
| ፍልሰተ | land | sojournings, migration |

One residual flag: ዑቃቤ — audit-B named 'ordinance / observance' as the
*likely* correction ("needs Kit ruling"); it was applied as
'ordinance, observance' under Kit's blanket ruling on the 33, with the
audit's hesitation preserved in the row's evidence.

**Discipline:** backup
`backups/bible_v2.db.bak-pre-audited387-20261223015735`; dry-run of the
whole transaction on a workspace copy first (9,408 → 9,795, 387 applied,
0 skipped — identical result), then one live transaction with per-row
absence assertions. Applied **387, skipped 0**, nothing overwritten.

**Gates:** end state **9,795 rows** (9,408 + 387), unresolved still
**447**; foreign_key_check unchanged at **176,042**; quick_check **ok**.
Independent read-back: 387/387 forms present with the intended glosses,
0 mismatches; the corrected 33 spot-verified from the live DB
(ጸውዐት 'she called', ርእየት 'she saw', ጥበ 'breast', ክሱበ 'circumcised',
ኢይንሣእ 'I shall not take', ሀለወት 'she/it is, was', ግብጻዊ 'the Egyptian',
ዑቃቤ 'ordinance, observance', all proper_name 0). CSV regenerated via
regen_gloss_csv.py and matched at **9,795 rows** (glossed 9,348 forms /
23,623 tokens). Apply script:
`~/workspace/meqabyan-gloss-work/apply_audited387_2026-12-22.py`.

Process note: the first live attempt failed at COMMIT with 'database is
locked' and rolled back clean (verified 9,408 rows, nothing written) —
the lock was this lane's own earlier read-only verification query still
running its quick_check; it was stopped and the apply re-ran end-to-end.
