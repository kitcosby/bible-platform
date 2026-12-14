# Dillmann Pass 4 — Deep Morphological Segmentation of the Meqabyan Residue

Date: 2026-12-14 · Executed on Lampy (`/home/mcpgw/projects/meqabyan-study/`) · Classification only — no glosses were entered into any database and no corpus data was changed.

## Headline result

Of the 2,277 forms / 2,499 tokens that survived passes 1–3 unattested, deep segmentation resolves **493 forms / 543 tokens** to attested stems (379 SEG-EXACT, 114 SEG-FOLD), leaves **2 forms / 2 tokens ambiguous** between two equally good stems, and leaves a residue of **1,782 forms / 1,954 tokens**. The Meqabyan unknown residue is now **1,954 of 22,294 Ge'ez tokens = 8.76%** (from 11.21% after pass 3; bucket C was 15.82% before any Dillmann pass). Across all four passes, 1,307 of bucket C's 3,091 forms and 1,571 of its 3,527 tokens are now attested in some mode; the residue is 55.40% of bucket-C tokens.

## Method — inventories and algorithm (exactly as run)

**Prefix inventory** (stripped from the left, recursively): proclitics ወ, ዘ, የ, በ, ለ, ከ, እም, እስከ; negation ኢ; verb person prefixes ይ, ት, አ, ን — a person prefix may be stripped only when the remainder stays ≥ 3 fidel characters, and every chain using one is flagged WEAK.

**Suffix inventory** (stripped from the right, recursively): pronominal -የ, -ከ, -ኪ, -ሁ, -ሃ, -ነ, -ክሙ, -ክን, -ሆሙ, -ዎሙ, -ሃሙ, -ሆን, -ሃን; nominal endings -አት, -አን (legal only when the eventual remainder is attested, as for every strip).

**Search.** Breadth/depth enumeration of all strip sequences up to **4 strips**, remainder ≥ 2 fidel characters at every step. A segmentation counts only if its final stem is **attested** in the reference sets — canon corpus forms (83,990 forms, coverage-study corpus definition), Dillmann headwords (12,788 forms), Dillmann entry-body tokens (64,229) — either exactly, or folded under the pass-3 folding rule (ሀ←{ሀ,ሐ,ኀ}, አ←{አ,ዐ}, ሰ←{ሰ,ሠ}, ጸ←{ጸ,ፀ}, all seven orders). Among a form's segmentations the **longest attested stem** wins (fewest strips breaks the tie by construction of the ranking); if two *different* stems tie on stem length and strip count, the form is marked **AMBIGUOUS** and both stems are recorded. Chains are written prefix(es) + STEM + suffix(es), suffixes in the order stripped (rightmost first).

## Full accounting stack (bucket C → residue)

| Stage | Forms | Tokens |
|---|---|---|
| Bucket C (unique to Meqabyan, coverage study) | 3,091 | 3,527 |
| Pass 1 — Dillmann headword exact | 46 | 80 |
| Pass 1 — Dillmann lemma (light strip) | 38 | 47 |
| Pass 2 — Dillmann body exact | 201 | 282 |
| Pass 2 — Dillmann body stem | 195 | 218 |
| Pass 3 — folded, canon | 284 | 337 |
| Pass 3 — folded, Dillmann | 50 | 64 |
| Pass 4 — SEG-EXACT (segmentation, stem attested exactly) | 379 | 424 |
| Pass 4 — SEG-FOLD (segmentation, stem attested folded) | 114 | 119 |
| Pass 4 — AMBIGUOUS (two tied stems, unresolved) | 2 | 2 |
| Attested total, all passes | 1,307 | 1,571 |
| **Final residue** | 1,782 | 1,954 |

Final residue as a share of all Ge'ez tokens: **8.76%**; as a share of bucket-C tokens: 55.4%.

Residue tokens per book (pass-4 input in parentheses): 1 Meqabyan: 1,115 (of 1,419), 2 Meqabyan: 537 (of 683), 3 Meqabyan: 302 (of 397).

## Per-rule resolution totals

Counted over the 493 unambiguously resolved forms, from each form's accepted chain (a form with two strips counts under both rules).

| Rule | Forms | Tokens |
|---|---|---|
| ወ- | 223 | 239 |
| ኢ- (negation) | 152 | 177 |
| ዘ- | 63 | 68 |
| በ- | 57 | 63 |
| አ- (person, weak) | 46 | 51 |
| -ክሙ | 43 | 44 |
| ት- (person, weak) | 43 | 46 |
| ይ- (person, weak) | 40 | 43 |
| ለ- | 36 | 36 |
| -ዎሙ | 31 | 36 |
| -ከ | 18 | 19 |
| እም- | 14 | 15 |
| የ- | 12 | 12 |
| -ኪ | 7 | 7 |
| -ሁ | 5 | 5 |
| ን- (person, weak) | 4 | 4 |
| -ነ | 3 | 3 |
| -የ | 2 | 2 |
| -ሆሙ | 2 | 2 |
| -ክን | 2 | 2 |
| ከ- | 2 | 2 |
| -አን (nominal) | 1 | 1 |
| -ሃን | 1 | 1 |

Rules in the inventory that never fired in an accepted chain: እስከ- (proclitic), -ሃሙ, -ሆን, -አት (nominal) — 0 forms each. The negation prefix ኢ-, absent from every earlier pass's strip set, is the second-largest resolver (152 forms / 177 tokens) after ወ- (223 / 239).

**Weak evidence:** 122 resolved forms (133 tokens) rely on at least one verb-person-prefix strip (ይ-, ት-, አ-, ን-), which is flagged weak in the JSON per form, because a single letter that begins real stems can be over-stripped.

**Chain-length distribution** (accepted chains, forms): 1 strip(s): 238, 2 strip(s): 201, 3 strip(s): 49, 4 strip(s): 5.

## Ambiguity

2 forms / 2 tokens are ambiguous — two different stems tie on length and strip count. They are **not** counted as resolved:

- **አፍርሁክሙ** (1 Meqabyan ×1):
  - stem **አፍር** via chain አፍር+ክሙ+ሁ (seg-exact; Dillmann body (in አፌር n 5946))
  - stem **ፍርሁ** via chain አ+ፍርሁ+ክሙ (seg-exact, weak; canon (×3))
- **ይጸብዑከ** (3 Meqabyan ×1):
  - stem **ይጸብዑ** via chain ይጸብዑ+ከ (seg-fold; canon (folded match: ይጸብኡ); Dillmann body (folded match: ይፀብኡ; in አህድአ n 107))
  - stem **ጸብዑከ** via chain ይ+ጸብዑከ (seg-fold, weak; Dillmann body (folded match: ፀብኡከ; in ስንእ n 2818))

## Controls

### 1. The ዓቀቡ family — all 11 forms containing ዓቀብ or ዓቀቡ (19 tokens)

8 forms / 16 tokens resolve; 3 forms / 3 tokens are measured non-resolutions, with the attempted remainders shown. No family member was passed over silently.

| Form | Tokens | Outcome | Chain → stem |
|---|---|---|---|
| ኢዓቀቡ | 6 | seg-exact | ኢ+ዓቀቡ → ዓቀቡ (canon (×3)) |
| ወኢዓቀቡ | 4 | seg-exact | ወ+ኢ+ዓቀቡ → ዓቀቡ (canon (×3)) |
| ለዘኢየዓቀቡ | 1 | seg-exact | ለ+ዘ+ኢ+የ+ዓቀቡ → ዓቀቡ (canon (×3)) |
| ኢዓቀብክሙ | 1 | seg-exact | ኢ+ዓቀብ+ክሙ → ዓቀብ (canon (×1); Dillmann body (in ደበና n 12771)) |
| ኢዓቀብክን | 1 | seg-exact | ኢ+ዓቀብ+ክን → ዓቀብ (canon (×1); Dillmann body (in ደበና n 12771)) |
| ኢየዓቀቡ | 1 | seg-exact | ኢ+የ+ዓቀቡ → ዓቀቡ (canon (×3)) |
| ኢየዓቀብኩሙ | 1 | NONE — remainders tried, none attested: ዓቀብኩሙ (via ኢ+የ+ዓቀብኩሙ); የዓቀብኩሙ (via ኢ+የዓቀብኩሙ) | — |
| ኢየዓቀብክን | 1 | seg-exact | ኢ+የ+ዓቀብ+ክን → ዓቀብ (canon (×1); Dillmann body (in ደበና n 12771)) |
| እዓቀብዎ | 1 | NONE — no legal strip exists under the inventory (initial እ- is not a strippable prefix and final -ዎ is not a strippable suffix), so no remainder was ever generated — although ዓቀብዎ itself is canon-attested (×1), it is unreachable from this form under the fixed inventory | — |
| ወኢዓቀብኪ | 1 | seg-exact | ወ+ኢ+ዓቀብ+ኪ → ዓቀብ (canon (×1); Dillmann body (in ደበና n 12771)) |
| ዘዓቀብክዎሙ | 1 | NONE — remainders tried, none attested: ዓቀብክ (via ዘ+ዓቀብክ+ዎሙ); ዓቀብክዎሙ (via ዘ+ዓቀብክዎሙ); ዘዓቀብክ (via ዘዓቀብክ+ዎሙ) | — |

Why the three non-resolutions fail, in one line each: ኢየዓቀብኩሙ is blocked by its ኩሙ spelling — the suffix inventory holds ክሙ, and -ሙ alone is not a suffix; እዓቀብዎ has no legal first strip at all (see table); ዘዓቀብክዎሙ is blocked by the -ክ layer between stem and -ዎሙ (-ክ is not in the suffix inventory; only -ከ is), and stripping -ዎሙ first leaves ዓቀብክ, which is unattested and itself unstrippable.

### 2. Spot checks — 5 resolved forms read back against their sources

1. **ለዘኢየዓቀቡ → ዓቀቡ** (canon): ዓቀቡ occurs in the running text of Judith (LIT1701Judith.xml), “…ሞጸፍ **ዓቀቡ** ፍሥሐታተ…” — confirmed.
2. **ለኢአሜን → አሜን** (Dillmann headword n 5477): entry n 5477 opens with አሜን as its headword token — confirmed.
3. **መገበክሙ → መገበ** (Dillmann headword n 1598): entry n 1598 opens with መገበ as its headword token — confirmed.
4. **ሀለዉክሙ → ሀለዉ** (Dillmann body, entry ሀለወ n 15): ሀለዉ occurs as a token inside entry n 15's cited material (e.g. in the Jes. 41,12 citation “…ዘኢሀለዉ…” and as a standalone token in the entry) — confirmed.
5. **ለዘኢይበቍዓከ → ይበቍዓከ** (Dillmann body, entry ክፍቱር n 12422): the entry text reads “…እፎ፡ እንከ፡ ለከ፡ **ይበቍዓከ**፡ ለሮማዊ፡ ቆላፍ፡ ወክፍቱር…” — confirmed.

### 3. Over-stripping guards

Minimum resolved stem length: **2 fidel characters** (the floor was 2 — no stem shorter than 2 fidel was accepted). Maximum chain: **4 strips** (the cap was 4). Chain-length distribution is given above; only 5 forms needed the full 4 strips.

## Limitations — read before using the residue list

- A segmentation attests a **plausible morphological parse to an attested stem**. That is stronger evidence than folding alone (pass 3), but weaker than a lexicon entry for the form itself: the parse shows the form *can* be built from an attested stem by regular Ge'ez cliticization, it does not by itself prove the writer intended that stem, and it assigns **no gloss**.
- **Person-prefix strips are weak** (122 forms): ይ-, ት-, አ-, ን- are single letters that also begin genuine stems, so a weak chain can manufacture a parse. Weak forms are flagged in the JSON (`"weak": true`) and should be the first to be re-examined in word-by-word work.
- SEG-FOLD stems (114 forms) are attested only under orthographic folding, which can in principle collide distinct words that differ only in the folded letter series; folded stem matches in the JSON name the actual reference forms so each can be judged.
- The inventory is fixed and incomplete by design: it has no -ሙ or -ክ suffix and no እ- prefix, which is exactly why 3 ዓቀቡ-family forms remain unresolved despite visible structure. Extending the inventory would resolve more forms at the price of more false parses; that trade-off is a decision, not a measurement, and was not taken here.
- The residue remains an **upper bound** on true unknowns: it still contains proper names, further orthographic variants the folding series does not cover, and forms whose stems exist in Dillmann only in spellings outside the folded series.

## Resolved forms (493) — chain, stem, attestation

| Form | Tokens | Class | Chain | Stem | Stem attested in |
|---|---|---|---|---|---|
| ኢዓቀቡ | 6 | seg-exact | ኢ+ዓቀቡ | ዓቀቡ | canon (×3) |
| ወኢዓቀቡ | 4 | seg-exact | ወ+ኢ+ዓቀቡ | ዓቀቡ | canon (×3) |
| ዘኢይሠምሮ | 4 | seg-exact | ዘ+ኢ+ይሠምሮ | ይሠምሮ | Dillmann body (in ሐፀየ n 1025) |
| ያመነድብዎሙ | 4 | seg-exact | ያመነድብ+ዎሙ | ያመነድብ | canon (×1); Dillmann body (in አመንደበ n 5143) |
| ኢይት | 3 | seg-exact | ኢ+ይት | ይት | canon (×3) |
| ኢይትዓደዉ | 3 | seg-exact | ኢ+ይትዓደዉ | ይትዓደዉ | canon (×2) |
| ወበሥርዓቱ | 3 | seg-exact | ወ+በ+ሥርዓቱ | ሥርዓቱ | canon (×3) |
| ወበአምሳሌሁ | 3 | seg-exact (weak) | ወ+በ+አ+ምሳሌሁ | ምሳሌሁ | canon (×3) |
| በሐይድ | 2 | seg-fold | በ+ሐይድ | ሐይድ | canon (folded match: ሀይድ); Dillmann headword (folded match: ሀይድ); Dillmann body (folded match: ሀይድ; in ሄደ n 89, ሀይድ n 94) |
| ትወልዶሙ | 2 | seg-exact (weak) | ት+ወልዶሙ | ወልዶሙ | canon (×1); Dillmann body (in ርክበት n 2269, ተፈልጠ n 9845) |
| ትዕቀቢ | 2 | seg-exact (weak) | ት+ዕቀቢ | ዕቀቢ | canon (×4); Dillmann body (in ዐቀበ n 7105) |
| ትዕድዉ | 2 | seg-exact (weak) | ት+ዕድዉ | ዕድዉ | canon (×2); Dillmann body (in ዐደወ n 7326) |
| አምልኮተ | 2 | seg-exact (weak) | አ+ምልኮተ | ምልኮተ | Dillmann body (in ምልኮት n 1105, ዐሰበ n 7065) |
| አወርሶሙ | 2 | seg-exact (weak) | አ+ወ+ርሶሙ | ርሶሙ | canon (×1) |
| ኢተወከሉ | 2 | seg-exact | ኢ+ተወከሉ | ተወከሉ | canon (×13) |
| ኢተዓደዉ | 2 | seg-exact | ኢ+ተዓደዉ | ተዓደዉ | canon (×1) |
| ኢትፈርሆ | 2 | seg-exact | ኢ+ትፈርሆ | ትፈርሆ | canon (×4); Dillmann body (in ብጹዕ n 4206, ነፍስ n 5324) |
| ኢንትነሣእ | 2 | seg-exact | ኢ+ንትነሣእ | ንትነሣእ | canon (×2) |
| ኢያሤንዩ | 2 | seg-exact | ኢ+ያሤንዩ | ያሤንዩ | canon (×3); Dillmann body (in አሠነየ n 1872) |
| ኢያከብሩኒ | 2 | seg-exact | ኢ+ያከብሩኒ | ያከብሩኒ | canon (×3) |
| እምንዑሶሙ | 2 | seg-fold | እም+ንዑሶሙ | ንዑሶሙ | canon (folded match: ንኡሶሙ) |
| ወበበፍሬሁ | 2 | seg-exact | ወ+በ+በፍሬሁ | በፍሬሁ | canon (×1) |
| ወአልሐቆሙ | 2 | seg-fold | ወ+አልሐቆሙ | አልሐቆሙ | canon (folded match: አልሀቆሙ) |
| ወኢሐርከ | 2 | seg-exact | ወ+ኢ+ሐር+ከ | ሐር | Dillmann body (in ሐሪር n 639, ሜላት n 1076, ብዝት n 4096) |
| ወኢተዓደዉ | 2 | seg-exact | ወ+ኢ+ተዓደዉ | ተዓደዉ | canon (×1) |
| ወኢንሠውዕ | 2 | seg-exact | ወ+ኢ+ንሠውዕ | ንሠውዕ | canon (×2) |
| ወኢፈርሆ | 2 | seg-exact | ወ+ኢ+ፈርሆ | ፈርሆ | canon (×1) |
| ወይኅርር | 2 | seg-fold | ወ+ይኅርር | ይኅርር | canon (folded match: ይሕርር); Dillmann body (folded match: ይሕርር; in ሐረረ n 632, ሐረ n 633) |
| ወፀንዓ | 2 | seg-fold | ወ+ፀንዓ | ፀንዓ | canon (folded match: ጸንዓ); Dillmann body (folded match: ጸንዓ; in ሐቀላዊ n 717, ብነት n 4008, ጸንዐ n 9391) |
| ዘአሠርቅ | 2 | seg-exact (weak) | ዘ+አ+ሠርቅ | ሠርቅ | canon (×19); Dillmann headword n 1770; Dillmann body (in ሌሊት n 386, መፍርያን n 1672, ሠርቅ n 1770) |
| ዘይግዕዞ | 2 | seg-exact (weak) | ዘ+ይ+ግዕዞ | ግዕዞ | canon (×1); Dillmann body (in ተራኅርኀ n 2209, ግዕዝ n 8574) |
| ያድኅንዎሙ | 2 | seg-exact | ያድኅን+ዎሙ | ያድኅን | canon (×9); Dillmann body (in ድቀት n 6760, አድኀነ n 8025) |
| ይሰፍሑ | 2 | seg-exact (weak) | ይ+ሰፍሑ | ሰፍሑ | canon (×1); Dillmann body (in ሰፍሐ n 3110) |
| ይኳንንዎሙ | 2 | seg-exact | ይኳንን+ዎሙ | ይኳንን | canon (×1) |
| ይግብሩ | 2 | seg-exact (weak) | ይ+ግብሩ | ግብሩ | canon (×72); Dillmann body (in ተለምዐ n 236, ቆመ n 3543, ነኪር n 5026) |
| ፈጣሪክሙ | 2 | seg-exact | ፈጣሪ+ክሙ | ፈጣሪ | canon (×14); Dillmann headword n 10102; Dillmann body (in ልጹቅ n 474, አስተራየፀ n 2342, ዐጠነ n 7371) |
| ሀለዉክሙ | 1 | seg-exact | ሀለዉ+ክሙ | ሀለዉ | canon (×246); Dillmann body (in ሀለወ n 15, ሃይማኖት n 79, ሀገሪት n 128) |
| ለለጸብሐት | 1 | seg-exact | ለ+ለ+ጸብሐት | ጸብሐት | canon (×15); Dillmann body (in አሚር n 5452, እንተ n 5741, ክመ n 6046) |
| ለማሕቶተ | 1 | seg-fold | ለ+ማሕቶተ | ማሕቶተ | canon (folded match: ማኅቶተ); Dillmann body (folded match: ማኅቶተ; in ማኅቶት n 4592, አስተናጕዐ n 5213, አቅሌስያ n 5595) |
| ለረአይታዊ | 1 | seg-fold | ለ+ረአይታዊ | ረአይታዊ | Dillmann headword (folded match: ረዐይታዊ); Dillmann body (folded match: ረዐይታዊ; in ረዐይታዊ n 2325) |
| ለቈፅል | 1 | seg-fold | ለ+ቈፅል | ቈፅል | canon (folded match: ቈጽል); Dillmann headword (folded match: ቈጽል); Dillmann body (folded match: ቈጽል; in ሠረጸ n 1815, ቈጽል n 3683, ቀጸላ n 3687) |
| ለታህታይ | 1 | seg-fold | ለ+ታህታይ | ታህታይ | canon (folded match: ታሕታይ); Dillmann body (folded match: ታሕታይ; in ታሕታዊ n 4242, ከንፈር n 6263) |
| ለኢአሜን | 1 | seg-exact | ለ+ኢ+አሜን | አሜን | canon (×68); Dillmann headword n 5477; Dillmann body (in ሐዊ n 889, መጋቢ n 1604, መትልው n 4228) |
| ለእርቃነ | 1 | seg-fold | ለ+እርቃነ | እርቃነ | canon (folded match: ዕርቃነ); Dillmann body (folded match: ዕርቃነ; in ዕርቃን n 6995) |
| ለዘአፅንዓከ | 1 | seg-fold | ለ+ዘአፅንዓ+ከ | ዘአፅንዓ | canon (folded match: ዘአጽንዓ) |
| ለዘአፍቀርክዎ | 1 | seg-exact | ለ+ዘ+አፍቀርክዎ | አፍቀርክዎ | canon (×1); Dillmann body (in ዐቢይ n 7164) |
| ለዘኢተጋነየ | 1 | seg-exact | ለ+ዘ+ኢ+ተጋነየ | ተጋነየ | canon (×1); Dillmann headword n 8508; Dillmann body (in ተጋነየ n 8508) |
| ለዘኢየዓቀቡ | 1 | seg-exact | ለ+ዘ+ኢ+የ+ዓቀቡ | ዓቀቡ | canon (×3) |
| ለዘኢይበቍዓከ | 1 | seg-exact | ለ+ዘ+ኢ+ይበቍዓከ | ይበቍዓከ | Dillmann body (in ክፍቱር n 12422) |
| ለዘኢገብር | 1 | seg-exact | ለ+ዘ+ኢ+ገብር | ገብር | canon (×49); Dillmann headword n 8428; Dillmann body (in ሐማሚ n 549, ሐራዊ n 641, ሐቀላዊ n 717) |
| ለዘዘራዕከ | 1 | seg-fold | ለ+ዘዘራዕከ | ዘዘራዕከ | canon (folded match: ዘዘራእከ) |
| ለዘያስተጋብዑ | 1 | seg-exact | ለ+ዘ+ያስተጋብዑ | ያስተጋብዑ | canon (×1) |
| ለዘያጸድቆሙ | 1 | seg-exact | ለ+ዘ+ያጸድቆሙ | ያጸድቆሙ | canon (×2) |
| ለዘይፈቅር | 1 | seg-exact | ለ+ዘ+ይፈቅር | ይፈቅር | canon (×1) |
| ለይረሰየኒ | 1 | seg-exact (weak) | ለ+ይ+ረሰየኒ | ረሰየኒ | canon (×9); Dillmann body (in ሐጽ n 995, ረሰየ n 2129, ባቍዕ n 3970) |
| ላህይክሙ | 1 | seg-exact | ላህይ+ክሙ | ላህይ | canon (×1) |
| መገበክሙ | 1 | seg-exact | መገበ+ክሙ | መገበ | Dillmann headword n 1598; Dillmann body (in መገበ n 1598, ተመገበ n 1600, ምጉብ n 1601) |
| ሞፃሕትየ | 1 | seg-fold | ሞፃሕት+የ | ሞፃሕት | canon (folded match: ሞጻሕት); Dillmann headword (folded match: ሞጻሕት); Dillmann body (folded match: ሞጻሕት; in ሞጻሕት n 6857, ሞጻሕት n 6859) |
| ርስአን | 1 | seg-exact | ርስ+አን | ርስ | canon (×2) |
| በማሕቶተ | 1 | seg-fold | በ+ማሕቶተ | ማሕቶተ | canon (folded match: ማኅቶተ); Dillmann body (folded match: ማኅቶተ; in ማኅቶት n 4592, አስተናጕዐ n 5213, አቅሌስያ n 5595) |
| በሥረተ | 1 | seg-fold | በ+ሥረተ | ሥረተ | canon (folded match: ስረተ); Dillmann body (folded match: ስረተ; in ስረት n 2579) |
| በሥርቅ | 1 | seg-fold | በ+ሥርቅ | ሥርቅ | canon (folded match: ስርቅ); Dillmann headword (folded match: ስርቅ); Dillmann body (folded match: ስርቅ; in ስርቅ n 2588) |
| በረዓይ | 1 | seg-fold | በ+ረዓይ | ረዓይ | Dillmann body (folded match: ረኣይ; in ረኣዪ n 2247) |
| በራዕዮሙ | 1 | seg-fold | በ+ራዕዮሙ | ራዕዮሙ | canon (folded match: ራእዮሙ); Dillmann body (folded match: ራእዮሙ; in ሕመት n 556, ሕሡም n 604, ሠነየ n 1871) |
| በርክሙ | 1 | seg-exact | በር+ክሙ | በር | Dillmann body (in አሞሌ n 12485) |
| በታሐቱ | 1 | seg-fold | በ+ታሐቱ | ታሐቱ | canon (folded match: ታኀቱ); Dillmann body (folded match: ታኀቱ; in አኅተወ n 4590) |
| በአሊወ | 1 | seg-fold | በ+አሊወ | አሊወ | canon (folded match: ዐሊወ); Dillmann body (folded match: ዐሊወ; in አንሳሕስሐ n 2478, ወጠነ n 6846) |
| በውሁዳን | 1 | seg-fold | በ+ውሁዳን | ውሁዳን | canon (folded match: ውሑዳን, ውኁዳን); Dillmann body (folded match: ውኁዳን; in ኍልቍ n 4418, ውኁድ n 6656) |
| በዘሀሎክሙ | 1 | seg-exact | በዘሀሎ+ክሙ | በዘሀሎ | canon (×2); Dillmann body (in ተፈግዐ n 10089) |
| በዘመሐርክሙ | 1 | seg-fold | በ+ዘ+መሐር+ክሙ | መሐር | canon (folded match: መሀር); Dillmann body (folded match: መሀር; in መሀረ n 1041) |
| በዘሰምዓ | 1 | seg-exact | በ+ዘ+ሰምዓ | ሰምዓ | canon (×2); Dillmann body (in ነገር n 5200, እዝን n 5838) |
| በዘቀትሎሙ | 1 | seg-exact | በ+ዘ+ቀትሎሙ | ቀትሎሙ | canon (×7) |
| በዘትጌሥፅ | 1 | seg-exact | በ+ዘ+ትጌሥፅ | ትጌሥፅ | canon (×1) |
| በዘኢተሐዘብከ | 1 | seg-exact | በ+ዘ+ኢተሐዘብከ | ኢተሐዘብከ | Dillmann body (in ኀበ n 4534, እንተ n 5741) |
| በዘያጠፍዖሙ | 1 | seg-fold | በ+ዘ+ያጠፍዖሙ | ያጠፍዖሙ | canon (folded match: ያጠፍኦሙ) |
| በዘይትአኰቱ | 1 | seg-exact | በ+ዘ+ይትአኰቱ | ይትአኰቱ | canon (×2) |
| በዘይኴንኖሙ | 1 | seg-exact | በ+ዘ+ይኴንኖሙ | ይኴንኖሙ | canon (×10) |
| ቢትክሙ | 1 | seg-exact | ቢት+ክሙ | ቢት | canon (×1) |
| ብዕለክሙ | 1 | seg-exact | ብዕለ+ክሙ | ብዕለ | canon (×39); Dillmann headword n 4068; Dillmann body (in ለቀደ n 272, ሐመር n 559, ብዕለ n 4068) |
| ተዘከርዎሙ | 1 | seg-exact | ተዘከር+ዎሙ | ተዘከር | canon (×43); Dillmann body (in ሐውዝ n 884, አሕዘበ n 905, ተምዕዐ n 1518) |
| ትመሐሮ | 1 | seg-exact (weak) | ት+መሐሮ | መሐሮ | Dillmann body (in መሐረ n 1146) |
| ትረሰዮ | 1 | seg-exact (weak) | ት+ረሰዮ | ረሰዮ | canon (×5); Dillmann body (in መላጼ n 483, ተማሠጠ n 1189, አርአሰ n 2228) |
| ትሰማዕ | 1 | seg-exact (weak) | ት+ሰማዕ | ሰማዕ | canon (×3) |
| ትቅሥፍ | 1 | seg-exact (weak) | ት+ቅሥፍ | ቅሥፍ | Dillmann headword n 3293; Dillmann body (in ቅሡፍ n 3292, ቅሥፍ n 3293, ቀሥፍ n 3294) |
| ትበውሐ | 1 | seg-exact (weak) | ት+በውሐ | በውሐ | Dillmann body (in በውሕ n 4050) |
| ትብጻሕክሙ | 1 | seg-exact | ትብጻሕ+ክሙ | ትብጻሕ | canon (×6); Dillmann body (in ጸሎት n 9180) |
| ትትልዎሙ | 1 | seg-exact (weak) | ት+ትል+ዎሙ | ትል | Dillmann body (in ዕፄ n 7428) |
| ትትሐረስ | 1 | seg-exact (weak) | ት+ት+ሐረስ | ሐረስ | Dillmann headword n 651; Dillmann body (in ሐረሰ n 650, ሐረስ n 651) |
| ትትቀትል | 1 | seg-exact (weak) | ት+ትቀትል | ትቀትል | canon (×3); Dillmann body (in ዋሕድ n 6497) |
| ትትነሥኡ | 1 | seg-exact (weak) | ት+ትነሥኡ | ትነሥኡ | canon (×11); Dillmann body (in ቤዛ n 4133, ፍት n 9985) |
| ትትነሥእ | 1 | seg-exact (weak) | ት+ትነሥእ | ትነሥእ | canon (×13); Dillmann body (in ሐፍሥ n 1034, ነሥአ n 4801, አፍ n 5952) |
| ትትነብር | 1 | seg-exact (weak) | ት+ትነብር | ትነብር | canon (×65); Dillmann body (in ማሕረፅ n 676, መሐዝ n 1166, አርመመ n 2070) |
| ትትወደስ | 1 | seg-exact (weak) | ት+ት+ወ+ደስ | ደስ | canon (×1); Dillmann body (in አንፈሰ n 5321) |
| ትነቅሐ | 1 | seg-fold (weak) | ት+ነቅሐ | ነቅሐ | canon (folded match: ነቅሀ); Dillmann headword (folded match: ነቅሀ); Dillmann body (folded match: ነቅሀ, ነቅኀ; in ተግሀ n 4382, ነቅሀ n 4855, ነቀፀ n 4905) |
| ትነበብ | 1 | seg-exact (weak) | ት+ነበብ | ነበብ | canon (×1) |
| ትእኅዝ | 1 | seg-exact (weak) | ት+እኅዝ | እኅዝ | Dillmann body (in አኀዘ n 5693) |
| ትውኅዘ | 1 | seg-fold (weak) | ት+ውኅዘ | ውኅዘ | canon (folded match: ውሕዘ); Dillmann headword (folded match: ውሕዘ); Dillmann body (folded match: ውሕዘ; in ተከዚ n 4354, ኅንባዝ n 4579, ውሕዘ n 6479) |
| ትዘግቡ | 1 | seg-exact (weak) | ት+ዘግቡ | ዘግቡ | canon (×1) |
| ትግብር | 1 | seg-exact (weak) | ት+ግብር | ግብር | canon (×149); Dillmann headword n 8427; Dillmann body (in ሀለወ n 15, ላሕልሐ n 183, ሕማም n 550) |
| ትግብዑ | 1 | seg-fold (weak) | ት+ግብዑ | ግብዑ | canon (folded match: ግብኡ) |
| ትፈነዉ | 1 | seg-exact (weak) | ት+ፈነዉ | ፈነዉ | canon (×3); Dillmann body (in ሰላም n 2435, ፈነወ n 10022, መጻምር n 12647) |
| ንዕበዮሙነ | 1 | seg-exact (weak) | ን+ዕበዮሙ+ነ | ዕበዮሙ | canon (×2); Dillmann body (in ዕበይ n 7163) |
| አለውከ | 1 | seg-fold | አለው+ከ | አለው | canon (folded match: ዐለው) |
| አመንደብዎሙ | 1 | seg-exact (weak) | አ+መንደብ+ዎሙ | መንደብ | Dillmann body (in ነደበ n 5142) |
| አስሕት | 1 | seg-fold (weak) | አ+ስሕት | ስሕት | Dillmann body (folded match: ሥኅት; in ሥኁት n 1859) |
| አቀትል | 1 | seg-exact (weak) | አ+ቀትል | ቀትል | canon (×96); Dillmann headword n 3457; Dillmann body (in ሀከክ n 49, ለ n 144, ሕግ n 974) |
| አቃቤሁ | 1 | seg-fold | አቃቤ+ሁ | አቃቤ | canon (folded match: ዐቃቤ); Dillmann body (folded match: ዐቃቤ; in ሀለወ n 15, ሃይማኖት n 79, ልምሉም n 230) |
| አቅድሜከ | 1 | seg-exact (weak) | አ+ቅድሜከ | ቅድሜከ | canon (×95); Dillmann body (in ሖረ n 854, ሥምረት n 1732, ሠነየ n 1871) |
| አባሳሆሙ | 1 | seg-exact (weak) | አ+ባሳ+ሆሙ | ባሳ | canon (×2) |
| አትክልተ | 1 | seg-exact (weak) | አ+ትክልተ | ትክልተ | Dillmann body (in ትክት n 4342, ፍዕግ n 10061) |
| አኀደጋሁ | 1 | seg-exact (weak) | አ+ኀደጋሁ | ኀደጋሁ | canon (×2); Dillmann body (in እፎ n 5941) |
| አነጻሁ | 1 | seg-exact (weak) | አ+ነጻ+ሁ | ነጻ | Dillmann body (in ነጽሐ n 5271, ጻዕደወ n 9519) |
| አንትኪ | 1 | seg-exact (weak) | አ+ንትኪ | ንትኪ | canon (×1) |
| አአብድ | 1 | seg-exact (weak) | አ+አብድ | አብድ | canon (×48); Dillmann headword n 5655; Dillmann body (in አህጐለ n 117, ላእክ n 348, ላኳ n 376) |
| አእምኔከ | 1 | seg-exact (weak) | አ+እምኔከ | እምኔከ | canon (×85); Dillmann body (in ለበወ n 300, ልዑል n 414, መተረ n 1345) |
| አእግዚአብሔር | 1 | seg-exact (weak) | አ+እግዚአብሔር | እግዚአብሔር | canon (×7580); Dillmann headword n 8605; Dillmann body (in ሁ n 4, ሀለወ n 15, ህላዌ n 18) |
| አዕሚረክሙ | 1 | seg-fold (weak) | አ+ዕሚረ+ክሙ | ዕሚረ | canon (folded match: እሚረ) |
| አደይን | 1 | seg-exact (weak) | አ+ደይን | ደይን | canon (×53); Dillmann headword n 8148; Dillmann body (in ለ n 144, ተሣቀየ n 1832, ርሱን n 2110) |
| አድኀኑ | 1 | seg-exact (weak) | አ+ድኀኑ | ድኀኑ | canon (×2) |
| አገብሩ | 1 | seg-exact (weak) | አ+ገብሩ | ገብሩ | canon (×154); Dillmann body (in ላእክ n 348, ሐረመ n 620, አሕረመ n 621) |
| አግበር | 1 | seg-exact (weak) | አ+ግበር | ግበር | canon (×76); Dillmann body (in ሐግል n 964, መብልዕ n 3803, ኍልቍ n 4418) |
| አግዘፍከ | 1 | seg-exact (weak) | አ+ግዘፍ+ከ | ግዘፍ | Dillmann headword n 8626; Dillmann body (in ግዘፍ n 8626) |
| አግድፍ | 1 | seg-exact (weak) | አ+ግድፍ | ግድፍ | canon (×1); Dillmann body (in እምላዕለ n 419, ሥጋ n 2003, ክበድ n 6210) |
| አጥፍዕክሙ | 1 | seg-fold | አጥፍዕ+ክሙ | አጥፍዕ | canon (folded match: አጥፍእ) |
| አፈክሮ | 1 | seg-exact (weak) | አ+ፈክሮ | ፈክሮ | canon (×4); Dillmann body (in ቅጽበት n 3714, እንበለ n 5735, ፈከረ n 10039) |
| ኢሀሉ | 1 | seg-exact | ኢ+ሀሉ | ሀሉ | canon (×5); Dillmann body (in ሀለወ n 15, ንቅሀት n 4860, ተወከለ n 6675) |
| ኢለነፍስ | 1 | seg-exact | ኢ+ለነፍስ | ለነፍስ | canon (×17); Dillmann body (in ሐወዘ n 878, አማሳኒ n 1301, መያጢ n 1579) |
| ኢሐውሩ | 1 | seg-exact | ኢ+ሐውሩ | ሐውሩ | canon (×2) |
| ኢሐፀ | 1 | seg-exact | ኢ+ሐፀ | ሐፀ | canon (×2) |
| ኢሖረት | 1 | seg-exact | ኢ+ሖረት | ሖረት | canon (×9); Dillmann body (in ሖረ n 854, ትርኣስ n 2235, ሰአለ n 2858) |
| ኢሠረፀ | 1 | seg-exact | ኢ+ሠረፀ | ሠረፀ | canon (×1); Dillmann body (in ሐረግ n 665, ሠረጸ n 1815) |
| ኢረሥዓ | 1 | seg-fold | ኢ+ረሥዓ | ረሥዓ | canon (folded match: ረስዓ) |
| ኢረሰየ | 1 | seg-exact | ኢ+ረሰየ | ረሰየ | canon (×8); Dillmann headword n 2129; Dillmann body (in ሕራር n 637, ሤመ n 1951, ረሰወ n 2114) |
| ኢበልያ | 1 | seg-exact | ኢ+በልያ | በልያ | canon (×3); Dillmann body (in በልየ n 3805) |
| ኢበመትሕተ | 1 | seg-exact | ኢ+በመትሕተ | በመትሕተ | canon (×14); Dillmann body (in ቃህም n 3173, መትሕት n 4245) |
| ኢተምዕዓ | 1 | seg-exact | ኢ+ተምዕዓ | ተምዕዓ | Dillmann body (in አስተሐዘበ n 908) |
| ኢተከሉ | 1 | seg-exact | ኢ+ተከሉ | ተከሉ | canon (×2); Dillmann body (in ሜስ n 1558, ሰውሰው n 2946, ተከለ n 4329) |
| ኢታምጽኦ | 1 | seg-exact | ኢ+ታምጽኦ | ታምጽኦ | canon (×1) |
| ኢትምህርከ | 1 | seg-exact | ኢ+ትምህር+ከ | ትምህር | canon (×1) |
| ኢትበቍል | 1 | seg-exact | ኢ+ትበቍል | ትበቍል | canon (×2); Dillmann body (in በቈለ n 3958) |
| ኢትትመካሁ | 1 | seg-exact (weak) | ኢ+ት+ት+መካ+ሁ | መካ | canon (×1); Dillmann headword n 10304; Dillmann body (in መክሐ n 1429, መካ n 10304) |
| ኢትትዓደዉ | 1 | seg-exact | ኢ+ትትዓደዉ | ትትዓደዉ | canon (×1) |
| ኢትከብር | 1 | seg-exact | ኢ+ትከብር | ትከብር | canon (×2) |
| ኢትዜከር | 1 | seg-exact | ኢ+ትዜከር | ትዜከር | canon (×3) |
| ኢትይነሥኡ | 1 | seg-exact (weak) | ኢ+ት+ይነሥኡ | ይነሥኡ | canon (×28); Dillmann body (in ሕልያን n 527, ሕፍን n 1036, መቅርን n 3340) |
| ኢትፈዲ | 1 | seg-exact | ኢ+ትፈዲ | ትፈዲ | canon (×3); Dillmann body (in ኀለየ n 4422, ወላዲ n 6441, ፈደየ n 10071) |
| ኢኃደጉ | 1 | seg-exact | ኢ+ኃደጉ | ኃደጉ | canon (×3) |
| ኢነምር | 1 | seg-exact | ኢ+ነምር | ነምር | canon (×6); Dillmann headword n 4793; Dillmann body (in ለምጽ n 249, ሕብር n 757, ተግሀ n 4382) |
| ኢነቅዓ | 1 | seg-exact | ኢ+ነቅዓ | ነቅዓ | canon (×3) |
| ኢንሠውዕ | 1 | seg-exact | ኢ+ንሠውዕ | ንሠውዕ | canon (×2) |
| ኢንስግድ | 1 | seg-exact | ኢ+ንስግድ | ንስግድ | canon (×4) |
| ኢአሚኖትከ | 1 | seg-exact | ኢ+አሚኖት+ከ | አሚኖት | Dillmann body (in አምነ n 5469) |
| ኢአምንዎ | 1 | seg-exact | ኢ+አምንዎ | አምንዎ | canon (×3) |
| ኢአቀብኪ | 1 | seg-fold | ኢ+አቀብ+ኪ | አቀብ | canon (folded match: ዐቀብ); Dillmann headword (folded match: ዐቀብ); Dillmann body (folded match: ዐቀብ; in ምሉኅ n 1081, ቍልቁል n 3201, ሙራድ n 6564) |
| ኢወርድ | 1 | seg-exact | ኢ+ወርድ | ወርድ | Dillmann headword n 6565, 11754; Dillmann body (in ንቍበት n 4880, ወርድ n 6565, ወርድ n 11754) |
| ኢውእቱ | 1 | seg-exact | ኢ+ውእቱ | ውእቱ | canon (×3438); Dillmann headword n 6672; Dillmann body (in ሆሄ n 2, ሁ n 4, ሀለወ n 15) |
| ኢዓቀብክሙ | 1 | seg-exact | ኢ+ዓቀብ+ክሙ | ዓቀብ | canon (×1); Dillmann body (in ደበና n 12771) |
| ኢዓቀብክን | 1 | seg-exact | ኢ+ዓቀብ+ክን | ዓቀብ | canon (×1); Dillmann body (in ደበና n 12771) |
| ኢየሐልዉ | 1 | seg-fold | ኢ+የሐልዉ | የሐልዉ | canon (folded match: የሀልዉ); Dillmann body (folded match: የሀልዉ; in ምሳሕ n 1281) |
| ኢየኃድጉ | 1 | seg-exact | ኢ+የኃድጉ | የኃድጉ | canon (×1) |
| ኢየአምሩክሙ | 1 | seg-exact | ኢየአምሩ+ክሙ | ኢየአምሩ | canon (×15) |
| ኢየዓቀቡ | 1 | seg-exact | ኢ+የ+ዓቀቡ | ዓቀቡ | canon (×3) |
| ኢየዓቀብክን | 1 | seg-exact | ኢ+የ+ዓቀብ+ክን | ዓቀብ | canon (×1); Dillmann body (in ደበና n 12771) |
| ኢየዓቅቡ | 1 | seg-exact | ኢ+የዓቅቡ | የዓቅቡ | canon (×11) |
| ኢየዓቢ | 1 | seg-exact | ኢ+የዓቢ | የዓቢ | canon (×1) |
| ኢያመልክዎ | 1 | seg-exact | ኢ+ያመልክዎ | ያመልክዎ | canon (×1) |
| ኢያማስና | 1 | seg-exact | ኢ+ያማስና | ያማስና | canon (×2); Dillmann body (in አማሰነ n 1297) |
| ኢያበድር | 1 | seg-exact | ኢ+ያበድር | ያበድር | canon (×2) |
| ኢያውዒክሙ | 1 | seg-exact | ኢያውዒ+ክሙ | ኢያውዒ | canon (×3); Dillmann body (in ልሙድ n 240) |
| ኢያዕርፉ | 1 | seg-exact | ኢ+ያዕርፉ | ያዕርፉ | canon (×2); Dillmann body (in አዕረፈ n 7051) |
| ኢያጥፍዖሙ | 1 | seg-fold | ኢ+ያጥፍዖሙ | ያጥፍዖሙ | canon (folded match: ያጥፍኦሙ) |
| ኢያፈቅረከ | 1 | seg-exact | ኢ+ያፈቅረከ | ያፈቅረከ | canon (×2) |
| ኢያፈጥን | 1 | seg-exact | ኢ+ያፈጥን | ያፈጥን | canon (×1); Dillmann body (in ምሥጠት n 1191, ተአንተለ n 5745, ፈጠነ n 10107) |
| ኢይመስሉ | 1 | seg-exact | ኢ+ይመስሉ | ይመስሉ | canon (×10); Dillmann body (in መሰለ n 1259) |
| ኢይሠዓር | 1 | seg-fold | ኢ+ይሠዓር | ይሠዓር | canon (folded match: ይሰዓር) |
| ኢይሠጠሙ | 1 | seg-exact | ኢ+ይሠጠሙ | ይሠጠሙ | canon (×2) |
| ኢይሠጠውክሙ | 1 | seg-exact | ኢ+ይሠጠው+ክሙ | ይሠጠው | Dillmann body (in ተሰጥወ n 3097) |
| ኢይረግም | 1 | seg-exact | ኢ+ይረግም | ይረግም | canon (×5); Dillmann body (in ካልእ n 6017, ደኀረ n 8019) |
| ኢይርግም | 1 | seg-exact | ኢ+ይርግም | ይርግም | Dillmann body (in ረገመ n 2370) |
| ኢይሰዱ | 1 | seg-exact | ኢ+ይሰዱ | ይሰዱ | canon (×3); Dillmann body (in ቤት n 4114) |
| ኢይሴስይዋ | 1 | seg-exact | ኢ+ይሴስይዋ | ይሴስይዋ | canon (×1); Dillmann body (in ሴሰየ n 3015) |
| ኢይስሐብክሙ | 1 | seg-exact | ኢ+ይስሐብክሙ | ይስሐብክሙ | Dillmann body (in ሕንቃቄ n 800) |
| ኢይበቍልኑ | 1 | seg-exact | ኢ+ይበቍልኑ | ይበቍልኑ | Dillmann body (in ገውዝ n 8551) |
| ኢይበቍዓከ | 1 | seg-exact | ኢ+ይበቍዓከ | ይበቍዓከ | Dillmann body (in ክፍቱር n 12422) |
| ኢይትርፍ | 1 | seg-exact | ኢ+ይትርፍ | ይትርፍ | canon (×2); Dillmann body (in ሕፄ n 1028, ተርፈ n 4269, ተኳሴ n 12384) |
| ኢይትዓቀፍ | 1 | seg-exact | ኢ+ይትዓቀፍ | ይትዓቀፍ | canon (×1) |
| ኢይክልዖሙ | 1 | seg-fold | ኢ+ይክልዖሙ | ይክልዖሙ | canon (folded match: ይክልኦሙ) |
| ኢይወርዱ | 1 | seg-exact | ኢ+ይወርዱ | ይወርዱ | canon (×30); Dillmann body (in ሐመሠ n 562, ምንስው n 4851) |
| ኢገብርከ | 1 | seg-exact | ኢ+ገብርከ | ገብርከ | canon (×118); Dillmann body (in ተሐበየ n 776, ምንት n 1366, ምስኪነት n 2911) |
| ኢጾምከ | 1 | seg-exact | ኢ+ጾምከ | ጾምከ | canon (×1) |
| እምኀሰየከ | 1 | seg-fold | እም+ኀሰየ+ከ | ኀሰየ | canon (folded match: ሐሰየ); Dillmann headword (folded match: ሐሠየ, ሐሰየ); Dillmann body (folded match: ሐሠየ, ሐሰየ; in ሐሠየ n 612, ሐሠየ n 613, ሐሠየ n 614) |
| እምንዳቤክሙ | 1 | seg-exact | እምንዳቤ+ክሙ | እምንዳቤ | canon (×1) |
| እምካልዓኒከ | 1 | seg-fold | እም+ካልዓኒከ | ካልዓኒከ | canon (folded match: ካልኣኒከ) |
| እምዘመድክሙ | 1 | seg-exact | እም+ዘመድ+ክሙ | ዘመድ | canon (×22); Dillmann headword n 7531; Dillmann body (in ሥጋዊ n 2007, ቡሩክ n 3906, ባዕድ n 4091) |
| እምዘሰምዓ | 1 | seg-exact | እም+ዘ+ሰምዓ | ሰምዓ | canon (×2); Dillmann body (in ነገር n 5200, እዝን n 5838) |
| እምዘአፉከ | 1 | seg-exact | እም+ዘ+አፉከ | አፉከ | canon (×39); Dillmann body (in መጠነ n 1635, አርመመ n 2070, አርስሐ n 2102) |
| እምዘይትፌነዉ | 1 | seg-exact | እም+ዘ+ይትፌነዉ | ይትፌነዉ | canon (×2) |
| እምግብፃውያን | 1 | seg-fold | እም+ግብፃውያን | ግብፃውያን | Dillmann body (folded match: ግብጻውያን; in ሐሳብ n 689) |
| እይዎሙ | 1 | seg-exact | እይ+ዎሙ | እይ | canon (×1) |
| ከርሥክሙ | 1 | seg-fold | ከ+ርሥክሙ | ርሥክሙ | canon (folded match: ርስክሙ) |
| ወለመኰንንት | 1 | seg-exact | ወ+ለ+መኰንንት | መኰንንት | Dillmann body (in መኰንን n 6254) |
| ወለምለመክሙ | 1 | seg-exact | ወ+ለምለመ+ክሙ | ለምለመ | canon (×1); Dillmann headword n 228; Dillmann body (in ልሕመ n 186, ለምለመ n 228, ለምለም n 231) |
| ወለስሕተት | 1 | seg-exact | ወ+ለ+ስሕተት | ስሕተት | canon (×6); Dillmann headword n 2496; Dillmann body (in ልብ n 289, ስሕተት n 2496, አከለ n 5775) |
| ወለቈርነነዓት | 1 | seg-exact | ወ+ለ+ቈርነነዓት | ቈርነነዓት | Dillmann headword n 3344; Dillmann body (in ቈርነነዓት n 3344, ብኄ n 3998, ዐንጉግ n 7208) |
| ወለአበዊነሰ | 1 | seg-exact | ወ+ለ+አበዊነሰ | አበዊነሰ | canon (×3) |
| ወለአባሕኵ | 1 | seg-exact | ወ+ለ+አባሕኵ | አባሕኵ | Dillmann body (in በሐኵ n 3857) |
| ወለአክይስትኒ | 1 | seg-exact | ወ+ለ+አክይስትኒ | አክይስትኒ | canon (×2) |
| ወለእሙንቱሰ | 1 | seg-exact | ወ+ለ+እሙንቱሰ | እሙንቱሰ | canon (×23); Dillmann body (in ሰ n 2428, ክመ n 6046) |
| ወለእኩያንሰ | 1 | seg-exact | ወ+ለ+እኩያንሰ | እኩያንሰ | canon (×2) |
| ወለውክሙ | 1 | seg-exact | ወ+ለው+ክሙ | ለው | Dillmann body (in ለ n 143) |
| ወለዓሣትኒ | 1 | seg-exact | ወ+ለ+ዓሣትኒ | ዓሣትኒ | canon (×1) |
| ወለዘተመይጠ | 1 | seg-exact | ወ+ለ+ዘተመይጠ | ዘተመይጠ | canon (×1) |
| ወለዘአዕበየኒ | 1 | seg-exact | ወ+ለ+ዘ+አዕበየኒ | አዕበየኒ | canon (×1) |
| ወለዘኢትበልዕ | 1 | seg-exact | ወ+ለ+ዘኢትበልዕ | ዘኢትበልዕ | canon (×1) |
| ወለዘያጸድቁ | 1 | seg-exact | ወ+ለ+ዘ+ያጸድቁ | ያጸድቁ | canon (×2); Dillmann body (in አጽደቀ n 9560) |
| ወለገነውተ | 1 | seg-exact | ወ+ለ+ገነውተ | ገነውተ | canon (×6); Dillmann body (in ገናዊ n 8496) |
| ወለግልፍዋተ | 1 | seg-exact | ወ+ለ+ግልፍዋተ | ግልፍዋተ | Dillmann body (in ግልፎ n 8275) |
| ወለጐጻጕጽ | 1 | seg-exact | ወ+ለ+ጐጻጕጽ | ጐጻጕጽ | Dillmann body (in ጐፃጕፅ n 8735, ጸድፍ n 9576) |
| ወሖፃዳት | 1 | seg-fold | ወ+ሖፃዳት | ሖፃዳት | Dillmann body (folded match: ኆጻዳት; in ኍጻድ n 4720) |
| ወመሥ | 1 | seg-fold | ወ+መሥ | መሥ | Dillmann headword (folded match: መስ); Dillmann body (folded match: መስ; in መስበልት n 2683, መስ n 12727, ራዎት n 12728) |
| ወመርሐክሙ | 1 | seg-exact | ወመርሐ+ክሙ | ወመርሐ | canon (×1) |
| ወመዊዓ | 1 | seg-fold | ወ+መዊዓ | መዊዓ | canon (folded match: መዊኣ) |
| ወማኅረፀ | 1 | seg-fold | ወ+ማኅረፀ | ማኅረፀ | canon (folded match: ማሕረጸ, ማሕረፀ); Dillmann body (folded match: ማሕረፀ; in ማሕረፅ n 676, በ n 3740, ተእኅዘ n 5695) |
| ወምሒክ | 1 | seg-fold | ወ+ምሒክ | ምሒክ | canon (folded match: ምሂክ); Dillmann headword (folded match: ምሂክ); Dillmann body (folded match: ምሂክ; in መሀከ n 1055, ምህከት n 1057, ምሂክ n 13241) |
| ወሣዕሣዕ | 1 | seg-fold | ወ+ሣዕሣዕ | ሣዕሣዕ | Dillmann headword (folded match: ሣእሣእ); Dillmann body (folded match: ሣእሣእ, ሳዕሳዕ; in ሣእሣእ n 1883, ሣእሣእ n 6514) |
| ወሥርክ | 1 | seg-fold | ወ+ሥርክ | ሥርክ | canon (folded match: ስርክ) |
| ወረአዮሙ | 1 | seg-fold | ወ+ረአዮሙ | ረአዮሙ | canon (folded match: ረዐዮሙ) |
| ወረውዎሙ | 1 | seg-exact | ወረው+ዎሙ | ወረው | canon (×1); Dillmann body (in ወረዋት n 6544) |
| ወሲራያት | 1 | seg-fold | ወ+ሲራያት | ሲራያት | Dillmann body (folded match: ሢራያት; in ሢራይ n 1964, ቢሶስ n 3948, ዲባግ n 8003) |
| ወቈፅልዕ | 1 | seg-fold | ወ+ቈፅልዕ | ቈፅልዕ | Dillmann headword (folded match: ቈጽልዕ); Dillmann body (folded match: ቈጽልዕ; in ቈጽልዕ n 3688) |
| ወበሐም | 1 | seg-exact | ወ+በ+ሐም | ሐም | Dillmann headword n 572; Dillmann body (in ሐም n 572, መርዓዊ n 2315) |
| ወበመልአኩ | 1 | seg-exact | ወ+በ+መልአኩ | መልአኩ | canon (×6); Dillmann body (in አግዓዚ n 8579) |
| ወበመሢጠ | 1 | seg-exact | ወ+በ+መሢጠ | መሢጠ | canon (×1); Dillmann body (in ተመሀረ n 1042) |
| ወበመራዕይከ | 1 | seg-exact | ወ+በ+መራዕይከ | መራዕይከ | canon (×2); Dillmann body (in ሠብሐ n 1839, አእመረ n 5446, ፂዖት n 9770) |
| ወበመቅሠፍቱ | 1 | seg-exact | ወ+በ+መቅሠፍቱ | መቅሠፍቱ | canon (×17) |
| ወበመዛግብቲከ | 1 | seg-exact | ወ+በ+መዛግብቲከ | መዛግብቲከ | canon (×5); Dillmann body (in ሰፈፈ n 3170) |
| ወበምህርካ | 1 | seg-exact | ወ+በ+ምህርካ | ምህርካ | canon (×30); Dillmann headword n 30; Dillmann body (in ማህረከ n 28, ምህርካ n 30, ምህርክና n 31) |
| ወበምንዳቤያት | 1 | seg-exact | ወ+በ+ምንዳቤያት | ምንዳቤያት | Dillmann body (in ምንዳቤ n 5146, ድድቅ n 8167, ተጸፍቀ n 9617) |
| ወበርዓድ | 1 | seg-exact | ወ+በ+ርዓድ | ርዓድ | Dillmann body (in ረዓድ n 2329) |
| ወበሰማይሰ | 1 | seg-exact | ወ+በ+ሰማይሰ | ሰማይሰ | canon (×2) |
| ወበስቲ | 1 | seg-exact | ወ+በ+ስቲ | ስቲ | Dillmann body (in ሰትየ n 2762) |
| ወበቀሲጠ | 1 | seg-fold | ወ+በ+ቀሲጠ | ቀሲጠ | Dillmann body (folded match: ቀሢጠ; in ቀሠጠ n 3282) |
| ወበበተስናነ | 1 | seg-exact | ወ+በ+በ+ተስናነ | ተስናነ | canon (×5); Dillmann body (in በ n 3740) |
| ወበተሠርግዎ | 1 | seg-fold | ወ+በተሠርግዎ | በተሠርግዎ | canon (folded match: በተሰርግዎ); Dillmann body (folded match: በተሰርግዎ; in ሕሠም n 605, ተሰርገወ n 2625) |
| ወበትምይንተ | 1 | seg-exact | ወ+በ+ትምይንተ | ትምይንተ | canon (×3); Dillmann body (in ተመየነ n 1563, ተመያኒ n 1567) |
| ወበንብረቶሙ | 1 | seg-exact | ወ+በ+ንብረቶሙ | ንብረቶሙ | canon (×7); Dillmann body (in በ n 3740, ንብረት n 4926, ተዋደደ n 6780) |
| ወበንፍሐተ | 1 | seg-exact | ወ+በ+ንፍሐተ | ንፍሐተ | Dillmann body (in ተሰፍየ n 3154, ቅጽበት n 3714) |
| ወበአማሌቅ | 1 | seg-exact | ወ+በ+አማሌቅ | አማሌቅ | canon (×1); Dillmann body (in ዐማሌቅ n 11024) |
| ወበአምዕዖ | 1 | seg-exact | ወ+በ+አምዕዖ | አምዕዖ | canon (×2); Dillmann body (in አምዕዐ n 1517) |
| ወበአሰበ | 1 | seg-exact | ወ+በ+አሰበ | አሰበ | canon (×1); Dillmann body (in ሐሰበ n 685, ኀለየ n 4422) |
| ወበአይቲ | 1 | seg-exact | ወ+በ+አይቲ | አይቲ | canon (×1) |
| ወበአድባሪሆሙ | 1 | seg-exact | ወ+በ+አድባሪሆሙ | አድባሪሆሙ | canon (×5) |
| ወበዓቂበ | 1 | seg-exact | ወ+በ+ዓቂበ | ዓቂበ | canon (×2) |
| ወበዕቅፍት | 1 | seg-exact | ወ+በ+ዕቅፍት | ዕቅፍት | canon (×12); Dillmann headword n 7139; Dillmann body (in አዕቀፈ n 7135, ተዐቅፈ n 7136, ዕቅፍት n 7139) |
| ወበዕበዶሙ | 1 | seg-fold | ወ+በዕበዶሙ | በዕበዶሙ | canon (folded match: በእበዶሙ) |
| ወበዕትወት | 1 | seg-fold | ወ+በ+ዕትወት | ዕትወት | Dillmann headword (folded match: እትወት); Dillmann body (folded match: እትወት; in እትወት n 5676) |
| ወበዘሰምዑ | 1 | seg-exact | ወ+በ+ዘሰምዑ | ዘሰምዑ | canon (×5) |
| ወበዘትሜህር | 1 | seg-exact | ወ+በ+ዘትሜህር | ዘትሜህር | canon (×1) |
| ወበዘኢይበቍዕ | 1 | seg-exact | ወ+በ+ዘኢይበቍዕ | ዘኢይበቍዕ | canon (×1); Dillmann body (in በቍዐ n 3967, ተዐጽፈ n 7412, ፅሩዕ n 9700) |
| ወበዝናመ | 1 | seg-exact | ወ+በ+ዝናመ | ዝናመ | canon (×36); Dillmann body (in መፀው n 1668, ተሰፈወ n 3149, አቀመ n 3544) |
| ወበግዝፈት | 1 | seg-exact | ወ+በ+ግዝፈት | ግዝፈት | Dillmann headword n 8627; Dillmann body (in ግዝፈት n 8627) |
| ወበፍትሑ | 1 | seg-exact | ወ+በ+ፍትሑ | ፍትሑ | canon (×13); Dillmann body (in ለለ n 180, ወልድ n 6436, ፈትሐ n 9970) |
| ወተሠወሩ | 1 | seg-fold | ወ+ተሠወሩ | ተሠወሩ | canon (folded match: ተሰወሩ) |
| ወተአድዎ | 1 | seg-fold | ወ+ተአድዎ | ተአድዎ | canon (folded match: ተዐድዎ) |
| ወትሠልጥ | 1 | seg-fold | ወ+ትሠልጥ | ትሠልጥ | canon (folded match: ትሰልጥ); Dillmann body (folded match: ትሰልጥ; in ሰለጠ n 2462) |
| ወትሠክሩ | 1 | seg-fold (weak) | ወ+ት+ሠክሩ | ሠክሩ | canon (folded match: ሰክሩ); Dillmann body (folded match: ሰክሩ; in ሰክረ n 2885) |
| ወትረስዮ | 1 | seg-exact (weak) | ወ+ት+ረስዮ | ረስዮ | canon (×1); Dillmann body (in ረሰየ n 2129, ሰከመ n 2879, ዕጸብ n 7395) |
| ወትትወሀቦሙ | 1 | seg-exact (weak) | ወ+ት+ት+ወሀቦሙ | ወሀቦሙ | canon (×41); Dillmann body (in ለ n 144, ስዕመት n 2986, ቃል n 3542) |
| ወትትገብራ | 1 | seg-exact (weak) | ወ+ት+ትገብራ | ትገብራ | canon (×4) |
| ወትንስት | 1 | seg-fold | ወ+ትንስት | ትንስት | Dillmann body (folded match: ትንሥት; in ነቀለ n 4864) |
| ወትገብአ | 1 | seg-exact (weak) | ወ+ት+ገብአ | ገብአ | canon (×27); Dillmann headword n 8455; Dillmann body (in ነስሐ n 4821, ነፋጺ n 5367, ከልብ n 6003) |
| ወኅሡማን | 1 | seg-fold | ወ+ኅሡማን | ኅሡማን | canon (folded match: ሕሱማን); Dillmann body (folded match: ሕሡማን; in ሕሡም n 604) |
| ወኅብለ | 1 | seg-fold | ወ+ኅብለ | ኅብለ | canon (folded match: ሕብለ); Dillmann body (folded match: ሕብለ; in ሕብል n 746, ኀደፈ n 4680, ዘርአ n 7547) |
| ወንልዕክ | 1 | seg-fold | ወ+ንልዕክ | ንልዕክ | canon (folded match: ንልእክ) |
| ወንሰምዓ | 1 | seg-exact (weak) | ወ+ን+ሰምዓ | ሰምዓ | canon (×2); Dillmann body (in ነገር n 5200, እዝን n 5838) |
| ወንወሰደክሙ | 1 | seg-exact (weak) | ወ+ን+ወሰደክሙ | ወሰደክሙ | canon (×2) |
| ወአልሐቁክሙ | 1 | seg-fold | ወአልሐቁ+ክሙ | ወአልሐቁ | canon (folded match: ወአልሀቁ) |
| ወአልኀቅዎሙ | 1 | seg-fold (weak) | ወ+አ+ልኀቅ+ዎሙ | ልኀቅ | Dillmann body (folded match: ልሀቅ; in ልሂቅ n 158) |
| ወአርእይየ | 1 | seg-exact (weak) | ወ+አ+ርእይየ | ርእይየ | canon (×1); Dillmann body (in ጠንቈለ n 8930) |
| ወአስተጋባዕከ | 1 | seg-fold | ወ+አስተጋባዕከ | አስተጋባዕከ | canon (folded match: አስተጋባእከ) |
| ወአቀርበክሙ | 1 | seg-exact (weak) | ወ+አ+ቀርበ+ክሙ | ቀርበ | canon (×19); Dillmann headword n 3320; Dillmann body (in ቀርበ n 3320, አቅረበ n 3322, ቍርባን n 3333) |
| ወአበይዎሙ | 1 | seg-exact (weak) | ወ+አ+በ+ይዎሙ | ይዎሙ | canon (×2) |
| ወአትኩን | 1 | seg-exact (weak) | ወ+አ+ትኩን | ትኩን | canon (×39); Dillmann body (in ሊቅ n 159, ሕዋር n 859, መራሒ n 1201) |
| ወአትክልተ | 1 | seg-exact (weak) | ወ+አ+ትክልተ | ትክልተ | Dillmann body (in ትክት n 4342, ፍዕግ n 10061) |
| ወአኃጕል | 1 | seg-exact (weak) | ወ+አ+ኃጕል | ኃጕል | canon (×1) |
| ወአናብርተ | 1 | seg-fold | ወ+አናብርተ | አናብርተ | canon (folded match: ዐናብርተ) |
| ወአንገሥ | 1 | seg-exact (weak) | ወ+አ+ንገሥ | ንገሥ | Dillmann body (in ነግሠ n 5187) |
| ወአእንተ | 1 | seg-fold | ወ+አእንተ | አእንተ | canon (folded match: አዕንተ) |
| ወአእዩየ | 1 | seg-exact (weak) | ወ+አ+እዩየ | እዩየ | Dillmann body (in ዕዩይ n 7307) |
| ወአውረሰክሙ | 1 | seg-exact | ወ+አውረሰ+ክሙ | አውረሰ | Dillmann headword n 6519; Dillmann body (in አውረሰ n 6519) |
| ወአውፅዓክሙ | 1 | seg-fold | ወአውፅዓ+ክሙ | ወአውፅዓ | canon (folded match: ወአውጽኣ, ወአውፅኣ); Dillmann body (folded match: ወአውፅኣ; in አደወ n 5894) |
| ወአዓርግ | 1 | seg-exact (weak) | ወ+አ+ዓርግ | ዓርግ | canon (×1) |
| ወአያውኅድ | 1 | seg-exact (weak) | ወ+አ+ያውኅድ | ያውኅድ | Dillmann body (in አውኀደ n 6655) |
| ወአይትረከብ | 1 | seg-exact (weak) | ወ+አ+ይትረከብ | ይትረከብ | canon (×12); Dillmann body (in ተረክበ n 2264, ቀሲስ n 3390, ትእምርት n 5457) |
| ወአድኂን | 1 | seg-exact (weak) | ወ+አ+ድኂን | ድኂን | canon (×4); Dillmann body (in ድኅነ n 8024) |
| ወአድኅነኪ | 1 | seg-exact (weak) | ወ+አ+ድኅነ+ኪ | ድኅነ | canon (×16); Dillmann headword n 8024; Dillmann body (in ነኪር n 5026, እመ n 5436, ድኅነ n 8024) |
| ወአገብርዎሙ | 1 | seg-exact (weak) | ወ+አ+ገብርዎሙ | ገብርዎሙ | canon (×3) |
| ወአግበር | 1 | seg-exact (weak) | ወ+አ+ግበር | ግበር | canon (×76); Dillmann body (in ሐግል n 964, መብልዕ n 3803, ኍልቍ n 4418) |
| ወአግበርዎሙ | 1 | seg-exact (weak) | ወ+አ+ግበርዎሙ | ግበርዎሙ | canon (×1) |
| ወአጽድቅ | 1 | seg-exact (weak) | ወ+አ+ጽድቅ | ጽድቅ | canon (×349); Dillmann headword n 9563; Dillmann body (in ህላዌ n 18, ሀከየ n 53, ሀገር n 127) |
| ወአፍርህዎ | 1 | seg-exact (weak) | ወ+አ+ፍርህዎ | ፍርህዎ | canon (×9) |
| ወኢለሥጋ | 1 | seg-exact | ወ+ኢ+ለሥጋ | ለሥጋ | canon (×4); Dillmann body (in አንሳሕስሐ n 2478, ወድቀ n 6755, አዕረቀ n 6990) |
| ወኢለንስሐ | 1 | seg-exact | ወ+ኢ+ለንስሐ | ለንስሐ | canon (×1) |
| ወኢሙፃዕ | 1 | seg-fold | ወ+ኢ+ሙፃዕ | ሙፃዕ | canon (folded match: ሙፃእ); Dillmann headword (folded match: ሙፃእ); Dillmann body (folded match: ሙፃእ; in ሙፃእ n 6881) |
| ወኢምልሕ | 1 | seg-exact | ወ+ኢ+ምልሕ | ምልሕ | Dillmann headword n 13210; Dillmann body (in ምሉኅ n 1081, ምላሔ n 13207, ምልሕ n 13210) |
| ወኢረስዩኒ | 1 | seg-exact | ወ+ኢ+ረስዩኒ | ረስዩኒ | canon (×1); Dillmann body (in ረትዐ n 2197) |
| ወኢረስይዎ | 1 | seg-exact | ወ+ኢ+ረስይዎ | ረስይዎ | canon (×1) |
| ወኢሰብሖ | 1 | seg-exact | ወ+ኢ+ሰብሖ | ሰብሖ | canon (×4); Dillmann body (in ሰብሐ n 2690) |
| ወኢቀፈተ | 1 | seg-exact | ወ+ኢ+ቀፈተ | ቀፈተ | Dillmann body (in ቅፈት n 3738, አድነነ n 8063) |
| ወኢበመልዕልተ | 1 | seg-exact | ወ+ኢ+በመልዕልተ | በመልዕልተ | canon (×18); Dillmann body (in ቃህም n 3173, እኩት n 5797) |
| ወኢበሰላም | 1 | seg-exact | ወ+ኢ+በሰላም | በሰላም | canon (×118); Dillmann body (in ሁ n 4, ህዱእ n 108, ሑረት n 858) |
| ወኢበዓረፍት | 1 | seg-exact | ወ+ኢ+በ+ዓረፍት | ዓረፍት | canon (×3); Dillmann body (in ሰቋሪ n 13724) |
| ወኢተሰጥሙ | 1 | seg-exact | ወ+ኢ+ተሰጥሙ | ተሰጥሙ | canon (×3); Dillmann body (in ተሰጥመ n 3087, ተኀንቀ n 4594) |
| ወኢተወከፈ | 1 | seg-exact | ወ+ኢ+ተወከፈ | ተወከፈ | canon (×2); Dillmann body (in ተሐበየ n 776, ተመጠወ n 1642, ተወክፈ n 6699) |
| ወኢተዓበየ | 1 | seg-exact | ወ+ኢ+ተዓበየ | ተዓበየ | canon (×3) |
| ወኢተዓገሥኪ | 1 | seg-exact | ወ+ኢ+ተዓገሥ+ኪ | ተዓገሥ | canon (×1) |
| ወኢተዘከርከ | 1 | seg-exact | ወ+ኢ+ተዘከርከ | ተዘከርከ | canon (×1) |
| ወኢትንሥእዋ | 1 | seg-exact (weak) | ወ+ኢ+ት+ንሥእዋ | ንሥእዋ | canon (×1) |
| ወኢኀይል | 1 | seg-exact | ወ+ኢ+ኀይል | ኀይል | canon (×101); Dillmann headword n 4628; Dillmann body (in ህድአት n 112, ልሱሕ n 255, ምሕን n 1158) |
| ወኢኃደጎ | 1 | seg-exact | ወ+ኢ+ኃደጎ | ኃደጎ | canon (×1) |
| ወኢአለ | 1 | seg-exact | ወ+ኢ+አለ | አለ | canon (×6); Dillmann body (in ሀለወ n 15, ሀድአ n 106, አልሖሰሰ n 206) |
| ወኢአልባሆሙ | 1 | seg-exact | ወ+ኢ+አልባ+ሆሙ | አልባ | canon (×4); Dillmann body (in አል n 5378, ተከንሰ n 6233, ዕረፍት n 7053) |
| ወኢአምሥጦ | 1 | seg-exact | ወ+ኢ+አምሥጦ | አምሥጦ | canon (×2); Dillmann body (in አምሠጠ n 1187, ረዋጺ n 2304, ሕጽን n 13161) |
| ወኢእሊአሁ | 1 | seg-exact | ወ+ኢ+እሊአሁ | እሊአሁ | Dillmann headword n 5402; Dillmann body (in ሊቅ n 159, እሊአሁ n 5402, ዣን n 11325) |
| ወኢዓቀብኪ | 1 | seg-exact | ወ+ኢ+ዓቀብ+ኪ | ዓቀብ | canon (×1); Dillmann body (in ደበና n 12771) |
| ወኢየሐስሙ | 1 | seg-fold | ወ+ኢየሐስሙ | ኢየሐስሙ | canon (folded match: ኢየኀሥሙ) |
| ወኢየሐይወ | 1 | seg-exact | ወ+ኢ+የ+ሐይወ | ሐይወ | canon (×46); Dillmann headword n 940; Dillmann body (in ሀለወ n 15, ሐይወ n 940, ሕይወት n 944) |
| ወኢየኀደጎሙ | 1 | seg-exact | ወ+ኢ+የ+ኀደጎሙ | ኀደጎሙ | canon (×4); Dillmann body (in ተጻልአ n 9157) |
| ወኢየዓርፉ | 1 | seg-exact | ወ+ኢ+የዓርፉ | የዓርፉ | canon (×1) |
| ወኢያሐዩ | 1 | seg-exact | ወ+ኢ+ያሐዩ | ያሐዩ | canon (×4); Dillmann body (in አሕየወ n 941) |
| ወኢያሕፀፀ | 1 | seg-fold | ወ+ኢያሕፀፀ | ኢያሕፀፀ | canon (folded match: ኢያሕጸጸ); Dillmann body (folded match: ኢያኅፀፀ; in አትረፈ n 4270) |
| ወኢያመልኩ | 1 | seg-exact | ወ+ኢ+ያመልኩ | ያመልኩ | canon (×8); Dillmann body (in አምለከ n 1109) |
| ወኢያምዕዕዎ | 1 | seg-exact | ወ+ኢ+ያምዕዕዎ | ያምዕዕዎ | canon (×6) |
| ወኢያብዕል | 1 | seg-exact | ወ+ኢ+ያብዕል | ያብዕል | canon (×1); Dillmann body (in አብዐለ n 4069) |
| ወኢያነግፍዎሙ | 1 | seg-exact | ወ+ኢ+ያነግፍ+ዎሙ | ያነግፍ | canon (×1); Dillmann body (in ቈጽል n 3683, አንገፈ n 5235) |
| ወኢያአመርከ | 1 | seg-exact | ወ+ኢ+ያአመር+ከ | ያአመር | canon (×1) |
| ወኢያከብሩ | 1 | seg-exact | ወ+ኢ+ያከብሩ | ያከብሩ | canon (×2) |
| ወኢያውኅድ | 1 | seg-exact | ወ+ኢ+ያውኅድ | ያውኅድ | Dillmann body (in አውኀደ n 6655) |
| ወኢያደነግፅዎሙ | 1 | seg-exact | ወ+ኢ+ያደነግፅዎሙ | ያደነግፅዎሙ | canon (×2) |
| ወኢያድሕንዎሙ | 1 | seg-fold | ወ+ኢያድሕንዎሙ | ኢያድሕንዎሙ | canon (folded match: ኢያድኅንዎሙ) |
| ወኢያገብርዎሙ | 1 | seg-exact | ወ+ኢ+ያገብር+ዎሙ | ያገብር | canon (×1) |
| ወኢያገብዕ | 1 | seg-fold | ወ+ኢ+ያገብዕ | ያገብዕ | canon (folded match: ያገብእ); Dillmann body (folded match: ያገብእ; in ቃል n 3542, ንጽሕ n 5276, ዕሴት n 7085) |
| ወኢያጥፍዓ | 1 | seg-fold | ወ+ኢያጥፍዓ | ኢያጥፍዓ | canon (folded match: ኢያጥፍኣ) |
| ወኢያጸምዕ | 1 | seg-fold | ወ+ኢያጸምዕ | ኢያጸምዕ | canon (folded match: ኢያፀምእ) |
| ወኢያፈቅርክሙ | 1 | seg-exact | ወኢያፈቅር+ክሙ | ወኢያፈቅር | canon (×1) |
| ወኢያፍርህዎሙ | 1 | seg-exact | ወ+ኢያፍርህ+ዎሙ | ኢያፍርህ | canon (×1) |
| ወኢይሂድዎሙ | 1 | seg-exact | ወ+ኢ+ይሂድ+ዎሙ | ይሂድ | Dillmann body (in ሄደ n 89) |
| ወኢይሌሊ | 1 | seg-exact | ወ+ኢ+ይሌሊ | ይሌሊ | canon (×1); Dillmann body (in ሌለየ n 437) |
| ወኢይማህርኩ | 1 | seg-exact | ወ+ኢ+ይማህርኩ | ይማህርኩ | canon (×4) |
| ወኢይምሑ | 1 | seg-exact | ወ+ኢ+ይምሑ | ይምሑ | Dillmann body (in መሐወ n 1162) |
| ወኢይምሕኩክሙ | 1 | seg-exact | ወኢይምሕኩ+ክሙ | ወኢይምሕኩ | canon (×1) |
| ወኢይሬስዮ | 1 | seg-exact | ወ+ኢ+ይሬስዮ | ይሬስዮ | canon (×1); Dillmann body (in ርግመት n 2374, ምንስው n 4851, ጐፃጕፅ n 8735) |
| ወኢይቀትል | 1 | seg-exact | ወ+ኢ+ይቀትል | ይቀትል | canon (×12); Dillmann body (in ቀተለ n 3450, እልፍ n 5419, እኅው n 5687) |
| ወኢይቅሥፍክሙ | 1 | seg-exact | ወ+ኢ+ይቅሥፍ+ክሙ | ይቅሥፍ | Dillmann body (in ቀሠፈ n 3284) |
| ወኢይተክል | 1 | seg-exact | ወ+ኢ+ይተክል | ይተክል | canon (×3); Dillmann body (in መሐወ n 1162, ተከለ n 4329) |
| ወኢይትሔየይ | 1 | seg-fold | ወ+ኢ+ይትሔየይ | ይትሔየይ | canon (folded match: ይትኄየይ); Dillmann body (folded match: ይትሄየይ; in ተሀየየ n 86) |
| ወኢይትሔየይክሙ | 1 | seg-fold | ወ+ኢ+ይትሔየይ+ክሙ | ይትሔየይ | canon (folded match: ይትኄየይ); Dillmann body (folded match: ይትሄየይ; in ተሀየየ n 86) |
| ወኢይትሔየዮሙ | 1 | seg-fold | ወ+ኢ+ይትሔየዮሙ | ይትሔየዮሙ | canon (folded match: ይትሄየዮሙ); Dillmann body (folded match: ይትሄየዮሙ; in ተሀየየ n 86) |
| ወኢይትበቀልኪ | 1 | seg-exact | ወ+ኢ+ይትበቀል+ኪ | ይትበቀል | canon (×4); Dillmann body (in ነገር n 5200) |
| ወኢይትኃባዕ | 1 | seg-fold | ወ+ኢ+ይትኃባዕ | ይትኃባዕ | canon (folded match: ይትኃባእ) |
| ወኢይትዓደዉ | 1 | seg-exact | ወ+ኢ+ይትዓደዉ | ይትዓደዉ | canon (×2) |
| ወኢይገፍዖ | 1 | seg-exact | ወ+ኢ+ይገፍዖ | ይገፍዖ | canon (×1); Dillmann body (in ተበቃሊ n 3954) |
| ወኢይፄነሱ | 1 | seg-fold | ወ+ኢ+ይፄነሱ | ይፄነሱ | canon (folded match: ይጼነሱ); Dillmann body (folded match: ይጼነሱ; in ተጸነሰ n 9377) |
| ወኢደናግለ | 1 | seg-exact | ወ+ኢ+ደናግለ | ደናግለ | canon (×6); Dillmann body (in አርኩባት n 2273, ተጋአዘ n 8532) |
| ወኢገርሆሙ | 1 | seg-fold | ወ+ኢ+ገርሆሙ | ገርሆሙ | canon (folded match: ገርሖሙ); Dillmann body (folded match: ገርሖሙ; in ገርሕ n 8364) |
| ወኢጸለይከ | 1 | seg-exact | ወ+ኢ+ጸለይከ | ጸለይከ | canon (×5) |
| ወእምተወክሎ | 1 | seg-exact | ወ+እም+ተወክሎ | ተወክሎ | canon (×1) |
| ወእምአመሰ | 1 | seg-exact | ወ+እም+አመሰ | አመሰ | canon (×5); Dillmann body (in እንተ n 5741, ለጓሚ n 13018) |
| ወእምአምልኮትየ | 1 | seg-exact | ወ+እም+አምልኮት+የ | አምልኮት | Dillmann headword n 13221; Dillmann body (in አምለከ n 1109, እኁዝ n 5699, አምልኮ n 13217) |
| ወእምአይቲ | 1 | seg-exact | ወ+እም+አይቲ | አይቲ | canon (×1) |
| ወእምዕበዮሙ | 1 | seg-exact | ወ+እም+ዕበዮሙ | ዕበዮሙ | canon (×2); Dillmann body (in ዕበይ n 7163) |
| ወእሣሐል | 1 | seg-fold | ወ+እሣሐል | እሣሐል | canon (folded match: እሣሀል); Dillmann body (folded match: እሣሀል; in ተሣሀለ n 1677) |
| ወወቃስያን | 1 | seg-fold | ወ+ወቃስያን | ወቃስያን | Dillmann body (folded match: ወቃሥያን; in ወቃሢ n 6616) |
| ወዓቀበክሙ | 1 | seg-exact | ወ+ዓቀበ+ክሙ | ዓቀበ | canon (×1) |
| ወዓቅምዎሙ | 1 | seg-exact | ወ+ዓቅም+ዎሙ | ዓቅም | canon (×4) |
| ወዘሲበት | 1 | seg-fold | ወ+ዘሲበት | ዘሲበት | canon (folded match: ዘሢበት); Dillmann body (folded match: ዘሢበት; in ሢበት n 1968, ዘ n 7442) |
| ወዘበበአግዋሊሁ | 1 | seg-exact | ወ+ዘ+በ+በ+አግዋሊሁ | አግዋሊሁ | canon (×1) |
| ወዘበፀደይ | 1 | seg-fold | ወ+ዘ+በ+ፀደይ | ፀደይ | canon (folded match: ጸደይ); Dillmann body (folded match: ጸደይ; in ጸዳይ n 9570) |
| ወዘአረር | 1 | seg-exact | ወ+ዘ+አረር | አረር | canon (×1) |
| ወዘኢይሰግድ | 1 | seg-exact | ወ+ዘ+ኢይሰግድ | ኢይሰግድ | canon (×2) |
| ወዘኢይትቤቀሎ | 1 | seg-exact | ወ+ዘ+ኢ+ይትቤቀሎ | ይትቤቀሎ | canon (×2) |
| ወዘያብዕል | 1 | seg-exact | ወ+ዘ+ያብዕል | ያብዕል | canon (×1); Dillmann body (in አብዐለ n 4069) |
| ወዘይኄይል | 1 | seg-exact | ወ+ዘ+ይኄይል | ይኄይል | canon (×4); Dillmann body (in ኀየለ n 4624, አንወረ n 5065, ዐቃር n 7102) |
| ወዘፈቃድ | 1 | seg-exact | ወ+ዘ+ፈቃድ | ፈቃድ | canon (×3); Dillmann headword n 9956; Dillmann body (in አምላካዊ n 1116, ሞት n 1475, ሥምረት n 1732) |
| ወየሐሰብ | 1 | seg-exact | ወ+የ+ሐሰብ | ሐሰብ | Dillmann body (in ሐሳብ n 689) |
| ወየሐነቆ | 1 | seg-fold | ወ+የ+ሐነቆ | ሐነቆ | Dillmann body (folded match: ኀነቆ; in በኀበ n 4533, ኀነቀ n 4593) |
| ወየሐንፃ | 1 | seg-fold | ወ+የሐንፃ | የሐንፃ | canon (folded match: የሐንጻ) |
| ወየሐድሱ | 1 | seg-exact | ወ+የ+ሐድሱ | ሐድሱ | canon (×2); Dillmann body (in ሐደሰ n 951) |
| ወየመጽአ | 1 | seg-exact | ወ+የ+መጽአ | መጽአ | canon (×234); Dillmann headword n 1653; Dillmann body (in ሆባይ n 45, ላዕለ n 416, በላዕለ n 417) |
| ወየበዝኅ | 1 | seg-exact | ወ+የ+በዝኅ | በዝኅ | canon (×1) |
| ወየዐርጋ | 1 | seg-exact | ወ+የ+ዐርጋ | ዐርጋ | canon (×2) |
| ወየዓሥር | 1 | seg-exact | ወ+የ+ዓሥር | ዓሥር | canon (×15); Dillmann headword n 6976; Dillmann body (in መምልእ n 1095, ሳምን n 2531, በጽሐ n 4190) |
| ወያመነድብዎሙ | 1 | seg-exact | ወ+ያመነድብ+ዎሙ | ያመነድብ | canon (×1); Dillmann body (in አመንደበ n 5143) |
| ወያማኅፅንዎሙ | 1 | seg-exact | ወ+ያማኅፅን+ዎሙ | ያማኅፅን | Dillmann body (in አማሕፀነ n 1017) |
| ወያሠርፅ | 1 | seg-fold | ወ+ያሠርፅ | ያሠርፅ | Dillmann body (folded match: ያሠርጽ; in አሥረጸ n 1816, በልየ n 3805) |
| ወያነግፍዎሙ | 1 | seg-exact | ወ+ያነግፍ+ዎሙ | ያነግፍ | canon (×1); Dillmann body (in ቈጽል n 3683, አንገፈ n 5235) |
| ወያገብርዎሙ | 1 | seg-exact | ወ+ያገብር+ዎሙ | ያገብር | canon (×1) |
| ወያጠፍዕዎሙ | 1 | seg-fold | ወ+ያጠፍዕዎሙ | ያጠፍዕዎሙ | canon (folded match: ያጠፍእዎሙ) |
| ወይሔምይዎሙ | 1 | seg-fold | ወ+ይሔምይዎሙ | ይሔምይዎሙ | Dillmann body (folded match: ይኄምይዎሙ; in ኀመየ n 4468) |
| ወይመርህዎ | 1 | seg-fold | ወ+ይመርህዎ | ይመርህዎ | canon (folded match: ይመርሕዎ) |
| ወይመስለኪ | 1 | seg-exact (weak) | ወ+ይ+መስለ+ኪ | መስለ | Dillmann body (in መሰለ n 1259) |
| ወይተመየጡ | 1 | seg-exact (weak) | ወ+ይ+ተመየጡ | ተመየጡ | canon (×20); Dillmann body (in ተመይጠ n 1575, ነስሐ n 4821) |
| ወይትሐሰበከ | 1 | seg-exact (weak) | ወ+ይ+ት+ሐሰበ+ከ | ሐሰበ | canon (×1); Dillmann headword n 685, 13071; Dillmann body (in ሐሰበ n 685, ሐሳቢ n 690, ሐዘበ n 903) |
| ወይትቀሥፋ | 1 | seg-exact (weak) | ወ+ይ+ት+ቀሥፋ | ቀሥፋ | Dillmann body (in ቅሥፍ n 3293, ቀሠፋ n 3296, ቀሠፋይ n 3297) |
| ወይትኄይስ | 1 | seg-exact (weak) | ወ+ይ+ትኄይስ | ትኄይስ | canon (×26); Dillmann body (in ኀየሰ n 4643, ክቡታዊ n 6204, መክፈልት n 6383) |
| ወይትነሥኦ | 1 | seg-exact (weak) | ወ+ይ+ት+ነሥኦ | ነሥኦ | canon (×10); Dillmann body (in ውስተ n 6597) |
| ወይትገሃሡ | 1 | seg-fold | ወ+ይትገሃሡ | ይትገሃሡ | canon (folded match: ይትገኃሡ); Dillmann body (folded match: ይትገኃሡ; in ክርስቲያን n 6089) |
| ወይናዝዝዎሙ | 1 | seg-exact (weak) | ወ+ይ+ናዝዝዎሙ | ናዝዝዎሙ | canon (×1) |
| ወይከውንክሙ | 1 | seg-exact | ወይከውን+ክሙ | ወይከውን | canon (×213); Dillmann body (in ለ n 144, አሞቀ n 1465, ምዕር n 1500) |
| ወይክዕው | 1 | seg-exact (weak) | ወ+ይ+ክዕው | ክዕው | canon (×2); Dillmann headword n 6325; Dillmann body (in ክዕው n 6325, ዝርው n 7561) |
| ወይወሀብ | 1 | seg-exact (weak) | ወ+ይ+ወሀብ | ወሀብ | canon (×9); Dillmann body (in ሰፍሐ n 3110) |
| ወይወድየከ | 1 | seg-exact (weak) | ወ+ይ+ወድየ+ከ | ወድየ | canon (×1) |
| ወይጠብኡ | 1 | seg-fold (weak) | ወ+ይ+ጠብኡ | ጠብኡ | canon (folded match: ጠብዑ); Dillmann body (folded match: ጠብዑ; in ልቡይ n 313, ጠብዐ n 8912) |
| ወይጠብዑ | 1 | seg-exact (weak) | ወ+ይ+ጠብዑ | ጠብዑ | canon (×2); Dillmann body (in ልቡይ n 313, ጠብዐ n 8912) |
| ወይጸርፍ | 1 | seg-fold | ወ+ይጸርፍ | ይጸርፍ | canon (folded match: ይፀርፍ); Dillmann body (folded match: ይፀርፍ; in ዝንቱ n 7625) |
| ወገፍታዒ | 1 | seg-fold | ወ+ገፍታዒ | ገፍታዒ | Dillmann headword (folded match: ገፍታኢ); Dillmann body (folded match: ገፍታኢ; in ገፍታኢ n 8740) |
| ወፀቃውዓ | 1 | seg-fold | ወ+ፀቃውዓ | ፀቃውዓ | canon (folded match: ጸቃውዓ) |
| ዖማክሙ | 1 | seg-exact | ዖማ+ክሙ | ዖማ | canon (×1) |
| ዘረዓይ | 1 | seg-fold | ዘ+ረዓይ | ረዓይ | Dillmann body (folded match: ረኣይ; in ረኣዪ n 2247) |
| ዘሴሰየክሙ | 1 | seg-exact | ዘ+ሴሰየ+ክሙ | ሴሰየ | Dillmann headword n 3015; Dillmann body (in ሴሰየ n 3015) |
| ዘቀትልከነ | 1 | seg-exact | ዘ+ቀትል+ነ+ከ | ቀትል | canon (×96); Dillmann headword n 3457; Dillmann body (in ሀከክ n 49, ለ n 144, ሕግ n 974) |
| ዘበአምሳ | 1 | seg-exact | ዘ+በ+አምሳ | አምሳ | Dillmann body (in ኀመዘ n 4464) |
| ዘብሃን | 1 | seg-exact | ዘብ+ሃን | ዘብ | canon (×1) |
| ዘተምሕሩ | 1 | seg-fold | ዘ+ተምሕሩ | ተምሕሩ | canon (folded match: ተምህሩ); Dillmann body (folded match: ተምህሩ; in ሐዊ n 889, ተመሀረ n 1042, ተምሃር n 1049) |
| ዘአስተጋባዕከ | 1 | seg-fold | ዘ+አስተጋባዕከ | አስተጋባዕከ | canon (folded match: አስተጋባእከ) |
| ዘአንፀርከ | 1 | seg-exact (weak) | ዘ+አ+ን+ፀርከ | ፀርከ | canon (×24); Dillmann body (in አቍሰለ n 3372, ተገምረ n 8312) |
| ዘአዘዝክሙ | 1 | seg-exact (weak) | ዘ+አ+ዘዝ+ክሙ | ዘዝ | canon (×26); Dillmann body (in ኀይል n 4628, ክብር n 6176, መፍቅር n 9942) |
| ዘአገብርዎሙ | 1 | seg-exact | ዘአገብር+ዎሙ | ዘአገብር | canon (×1) |
| ዘአግዘፍከ | 1 | seg-exact (weak) | ዘ+አ+ግዘፍ+ከ | ግዘፍ | Dillmann headword n 8626; Dillmann body (in ግዘፍ n 8626) |
| ዘኢመሠጠ | 1 | seg-exact | ዘ+ኢ+መሠጠ | መሠጠ | canon (×1); Dillmann headword n 1186; Dillmann body (in መሠጠ n 1186, ተመሥጠ n 1188, ተማሠጠ n 1189) |
| ዘኢሰማዕኪ | 1 | seg-exact | ዘ+ኢ+ሰማዕ+ኪ | ሰማዕ | canon (×3) |
| ዘኢተአምኖ | 1 | seg-exact | ዘ+ኢ+ተአምኖ | ተአምኖ | canon (×8); Dillmann body (in ሃይማኖት n 79, ተሐባሊ n 748, ተአምነ n 5471) |
| ዘኢተዓደዉ | 1 | seg-exact | ዘ+ኢ+ተዓደዉ | ተዓደዉ | canon (×1) |
| ዘኢትሐለየ | 1 | seg-exact (weak) | ዘ+ኢ+ት+ሐለየ | ሐለየ | canon (×6); Dillmann headword n 516, 517, 518; Dillmann body (in ሄላ n 77, ሐለየ n 516, ሐለየ n 517) |
| ዘኢትዓደዉ | 1 | seg-exact (weak) | ዘ+ኢ+ት+ዓደዉ | ዓደዉ | canon (×1) |
| ዘኢከረዩ | 1 | seg-exact | ዘ+ኢ+ከረዩ | ከረዩ | canon (×7); Dillmann body (in ተመይጠ n 1575, ንፁፍ n 5313, ከረየ n 6125) |
| ዘኢየዓርብ | 1 | seg-exact | ዘ+ኢ+የዓርብ | የዓርብ | canon (×2) |
| ዘኢያርህብ | 1 | seg-fold | ዘ+ኢ+ያርህብ | ያርህብ | canon (folded match: ያርሕብ); Dillmann body (folded match: ያርሕብ, ያርኅብ; in አርሐበ n 2048, አርኀበ n 2214) |
| ዘኢይሠውእ | 1 | seg-fold | ዘ+ኢይሠውእ | ኢይሠውእ | canon (folded match: ኢይሠውዕ) |
| ዘኢይትረክብ | 1 | seg-exact | ዘ+ኢ+ይትረክብ | ይትረክብ | canon (×1) |
| ዘኢገብርክሙ | 1 | seg-exact | ዘ+ኢ+ገብርክሙ | ገብርክሙ | canon (×2); Dillmann body (in ኀንካሪ n 12628) |
| ዘእምተረፍኩ | 1 | seg-exact | ዘ+እም+ተረፍኩ | ተረፍኩ | canon (×3); Dillmann body (in ተርፈ n 4269) |
| ዘከትልከነ | 1 | seg-exact | ዘ+ከ+ትል+ነ+ከ | ትል | Dillmann body (in ዕፄ n 7428) |
| ዘየሐንቆ | 1 | seg-fold | ዘ+የሐንቆ | የሐንቆ | Dillmann body (folded match: የኀንቆ; in ኀነቀ n 4593) |
| ዘይምህኮሙ | 1 | seg-fold | ዘ+ይምህኮሙ | ይምህኮሙ | canon (folded match: ይምሕኮሙ) |
| ዘይሠርሩ | 1 | seg-fold | ዘ+ይሠርሩ | ይሠርሩ | canon (folded match: ይሰርሩ); Dillmann body (folded match: ይሰርሩ; in ሰረረ n 2576, ነክነከ n 5037, አየር n 5851) |
| ዘይሥዕረከ | 1 | seg-exact (weak) | ዘ+ይ+ሥዕረ+ከ | ሥዕረ | Dillmann headword n 1936; Dillmann body (in ሥዕረ n 1936, ስዕረ n 2993) |
| ዘይሰይመከ | 1 | seg-fold (weak) | ዘ+ይ+ሰይመ+ከ | ሰይመ | canon (folded match: ሠይመ) |
| ዘይበልዓ | 1 | seg-exact (weak) | ዘ+ይ+በልዓ | በልዓ | Dillmann body (in አዝማች n 12737, መሾሚያ n 12808) |
| ዘይትሜክሁ | 1 | seg-fold | ዘ+ይትሜክሁ | ይትሜክሁ | canon (folded match: ይትሜክሑ); Dillmann body (folded match: ይትሜክሑ; in ለ n 144, ገሃድ n 8228, ግናሕ n 8483) |
| ዘይትረዓይ | 1 | seg-fold (weak) | ዘ+ይ+ት+ረዓይ | ረዓይ | Dillmann body (folded match: ረኣይ; in ረኣዪ n 2247) |
| ዘፈጠሩክሙ | 1 | seg-exact | ዘፈጠሩ+ክሙ | ዘፈጠሩ | canon (×3); Dillmann body (in ሰገል n 3055) |
| ያምዕዕዎሙ | 1 | seg-exact | ያምዕዕ+ዎሙ | ያምዕዕ | Dillmann body (in አምዕዐ n 1517) |
| ያሰጥሙክሙ | 1 | seg-exact | ያሰጥሙ+ክሙ | ያሰጥሙ | Dillmann body (in ተከወረ n 6283, ማዕበል n 7144) |
| ያወርድክሙ | 1 | seg-exact | ያወርድ+ክሙ | ያወርድ | canon (×5); Dillmann body (in በረድ n 3918, አንብዕ n 4950, አውረደ n 6557) |
| ያውርድዎሙ | 1 | seg-exact | ያውርድ+ዎሙ | ያውርድ | canon (×4) |
| ያፈቅርዎሙ | 1 | seg-exact | ያፈቅር+ዎሙ | ያፈቅር | canon (×43); Dillmann body (in ርእየ n 2239, እንስሳ n 2949, ዕሩይ n 7033) |
| ይለትይ | 1 | seg-exact (weak) | ይ+ለ+ትይ | ትይ | canon (×1); Dillmann headword n 4374; Dillmann body (in ትይ n 4374) |
| ይመስልክሙ | 1 | seg-exact | ይመስል+ክሙ | ይመስል | canon (×32); Dillmann body (in ህየንተ n 75, ላሕልሐ n 183, ለዋው n 402) |
| ይሜጥዎሙ | 1 | seg-exact (weak) | ይ+ሜጥዎሙ | ሜጥዎሙ | canon (×1); Dillmann body (in ሜጠ n 1574) |
| ይሠርክ | 1 | seg-exact (weak) | ይ+ሠርክ | ሠርክ | canon (×11) |
| ይሣለቅዎሙ | 1 | seg-exact | ይሣለቅ+ዎሙ | ይሣለቅ | canon (×1) |
| ይሣቀይዎሙ | 1 | seg-exact | ይሣቀይ+ዎሙ | ይሣቀይ | Dillmann body (in ተሣቀየ n 1832) |
| ይሥዕነከሁ | 1 | seg-fold (weak) | ይ+ሥዕነ+ሁ+ከ | ሥዕነ | canon (folded match: ስእነ); Dillmann headword (folded match: ሥእነ, ስእነ); Dillmann body (folded match: ሥእነ, ስእነ; in ሥእነ n 1893, ስእነ n 2870, አበለ n 3744) |
| ይራእዩ | 1 | seg-exact (weak) | ይ+ራእዩ | ራእዩ | canon (×22); Dillmann body (in ተሀጕለ n 118, ሕሡም n 604, ትሕጻጼ n 1006) |
| ይሰቅልዎሙ | 1 | seg-exact (weak) | ይ+ሰቅል+ዎሙ | ሰቅል | canon (×14); Dillmann headword n 2650; Dillmann body (in ስቁል n 2643, ሰቅል n 2650, ካዕበ n 6311) |
| ይሰትርዎሙ | 1 | seg-fold | ይሰትር+ዎሙ | ይሰትር | Dillmann body (folded match: ይሠትር; in ሰተረ n 13510, ሰተረ n 13511) |
| ይሰይሞሙ | 1 | seg-fold (weak) | ይ+ሰይሞሙ | ሰይሞሙ | Dillmann body (folded match: ሠይሞሙ; in ጸሐፍ n 9218) |
| ይስብሕ | 1 | seg-exact (weak) | ይ+ስብሕ | ስብሕ | canon (×5) |
| ይስተጋብኡ | 1 | seg-exact (weak) | ይ+ስተጋብኡ | ስተጋብኡ | canon (×1) |
| ይትመይጥ | 1 | seg-exact (weak) | ይ+ትመይጥ | ትመይጥ | canon (×5) |
| ይትቃረኑክሙ | 1 | seg-exact | ይትቃረኑ+ክሙ | ይትቃረኑ | canon (×3) |
| ይትበቀለከ | 1 | seg-exact (weak) | ይ+ት+በቀለ+ከ | በቀለ | canon (×37); Dillmann headword n 3950; Dillmann body (in በቀለ n 3950, አብቀለ n 3951, ተበቀለ n 3952) |
| ይትንሥኡ | 1 | seg-exact (weak) | ይ+ትንሥኡ | ትንሥኡ | canon (×5) |
| ይትአመንዎሙ | 1 | seg-exact | ይትአመን+ዎሙ | ይትአመን | canon (×6); Dillmann body (in ምእመን n 5481, ተዐርቀ n 6991, ገነየ n 8506) |
| ይትኤዘዝዎሙ | 1 | seg-exact | ይትኤዘዝ+ዎሙ | ይትኤዘዝ | canon (×7); Dillmann body (in ተአንተልተለ n 5746) |
| ይትዓረክዎሙ | 1 | seg-exact | ይትዓረክ+ዎሙ | ይትዓረክ | Dillmann body (in መቅፁት n 3721, አይቴ n 5859, ተዓረከ n 7019) |
| ይትዓደዋ | 1 | seg-exact (weak) | ይ+ት+ዓደዋ | ዓደዋ | canon (×1) |
| ይትዔዘዙክሙ | 1 | seg-fold | ይትዔዘዙ+ክሙ | ይትዔዘዙ | canon (folded match: ይትኤዘዙ) |
| ይናዝዝዎሙ | 1 | seg-exact (weak) | ይ+ናዝዝዎሙ | ናዝዝዎሙ | canon (×1) |
| ይዕሢከ | 1 | seg-fold | ይዕሢ+ከ | ይዕሢ | Dillmann body (folded match: ይዕሲ; in ዐሰየ n 7081) |
| ይዕቀቦ | 1 | seg-exact (weak) | ይ+ዕቀቦ | ዕቀቦ | canon (×2); Dillmann body (in ጥዒና n 9023) |
| ይየውሆሙ | 1 | seg-exact (weak) | ይ+የውሆሙ | የውሆሙ | canon (×1) |
| ይገብረ | 1 | seg-exact (weak) | ይ+ገብረ | ገብረ | canon (×331); Dillmann headword n 8420, 12250; Dillmann body (in ህልው n 17, ሊቅ n 159, ልምሉም n 230) |
| ይግበረ | 1 | seg-exact (weak) | ይ+ግበረ | ግበረ | Dillmann body (in ጌና n 8481) |
| ይጼልልዎሙ | 1 | seg-exact | ይጼልል+ዎሙ | ይጼልል | canon (×2); Dillmann body (in ጸለለ n 9125, ጸለለ n 9127) |
| ይፄወውዎሙ | 1 | seg-exact (weak) | ይ+ፄወውዎሙ | ፄወውዎሙ | canon (×13) |
| ይፈርሁክሙ | 1 | seg-exact (weak) | ይ+ፈርሁክሙ | ፈርሁክሙ | canon (×1) |
| ይፈጥርክሙ | 1 | seg-exact | ይፈጥር+ክሙ | ይፈጥር | canon (×2); Dillmann body (in ፈጠረ n 10098) |
| ይፈጽምዎሙ | 1 | seg-exact | ይፈጽም+ዎሙ | ይፈጽም | canon (×10); Dillmann body (in ምግብ n 1602, አፍ n 5952, አጥብዐ n 8913) |
| ጥሪተክሙ | 1 | seg-exact | ጥሪተ+ክሙ | ጥሪተ | canon (×11); Dillmann body (in በ n 3741, በልዐ n 3794, እንበለ n 5735) |
| ጽላዒሁ | 1 | seg-fold | ጽላዒ+ሁ | ጽላዒ | canon (folded match: ጽላኢ) |
| ፈጠረክሙ | 1 | seg-exact | ፈጠረ+ክሙ | ፈጠረ | canon (×26); Dillmann headword n 10098; Dillmann body (in ህልው n 17, ለሐኰ n 194, ሠዐለ n 1928) |

## Final residue — complete list (1,782 forms / 1,954 tokens)

The working list for word-by-word treatment. Sorted by token count, then form.

| Form | Tokens | Books |
|---|---|---|
| አሥመርዎ | 8 | 1 Meqabyan ×6, 2 Meqabyan ×2 |
| ወበሊዓ | 5 | 1 Meqabyan ×3, 2 Meqabyan ×2 |
| ወየዓወይዉ | 5 | 1 Meqabyan ×2, 2 Meqabyan ×3 |
| ዎሙ | 5 | 1 Meqabyan ×2, 2 Meqabyan ×2, 3 Meqabyan ×1 |
| መዓጥኒሆሙ | 4 | 2 Meqabyan ×4 |
| ርኩሰት | 4 | 1 Meqabyan ×3, 2 Meqabyan ×1 |
| ተሐየዮሙ | 4 | 1 Meqabyan ×2, 2 Meqabyan ×2 |
| ኊልቍ | 4 | 1 Meqabyan ×2, 3 Meqabyan ×2 |
| እግዚአብ | 4 | 1 Meqabyan ×1, 2 Meqabyan ×2, 3 Meqabyan ×1 |
| ኵነኒ | 4 | 1 Meqabyan ×4 |
| ወብትከ | 4 | 1 Meqabyan ×1, 2 Meqabyan ×3 |
| ወዓሠርዎሙ | 4 | 1 Meqabyan ×4 |
| መብክዩስ | 3 | 1 Meqabyan ×3 |
| ረዓይታዊ | 3 | 1 Meqabyan ×3 |
| ርትዓ | 3 | 1 Meqabyan ×3 |
| ቍፅል | 3 | 1 Meqabyan ×3 |
| ቢተ | 3 | 1 Meqabyan ×3 |
| ትትሜካህ | 3 | 1 Meqabyan ×2, 3 Meqabyan ×1 |
| ንሰቲት | 3 | 1 Meqabyan ×3 |
| አበዊሃ | 3 | 1 Meqabyan ×3 |
| አከብሮ | 3 | 1 Meqabyan ×2, 3 Meqabyan ×1 |
| ክውሎ | 3 | 1 Meqabyan ×1, 2 Meqabyan ×2 |
| ወሲላ | 3 | 1 Meqabyan ×3 |
| ወአለሰ | 3 | 1 Meqabyan ×2, 3 Meqabyan ×1 |
| ዓሰበ | 3 | 1 Meqabyan ×3 |
| ዓፂወ | 3 | 1 Meqabyan ×1, 2 Meqabyan ×2 |
| ዘይሠዓኖ | 3 | 1 Meqabyan ×1, 2 Meqabyan ×2 |
| ዘፈጠርክሙ | 3 | 1 Meqabyan ×1, 2 Meqabyan ×2 |
| የኃሥራ | 3 | 1 Meqabyan ×3 |
| የዓወይዉ | 3 | 1 Meqabyan ×1, 2 Meqabyan ×2 |
| መዓዛተ | 2 | 3 Meqabyan ×2 |
| ሙፆዕ | 2 | 2 Meqabyan ×1, 3 Meqabyan ×1 |
| ምልዓ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ሠርዓ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ሠናያንእለ | 2 | 1 Meqabyan ×2 |
| ሠወሮሙ | 2 | 2 Meqabyan ×1, 3 Meqabyan ×1 |
| ሢመ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ሰሞሙ | 2 | 1 Meqabyan ×2 |
| ሰብኮ | 2 | 1 Meqabyan ×2 |
| ስዕንከ | 2 | 3 Meqabyan ×2 |
| ቍጸሊሁ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| በሊዓ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| በአርዓያሁ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| በዓቶሙ | 2 | 1 Meqabyan ×2 |
| ተሐከዩ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ተማልዑነ | 2 | 1 Meqabyan ×2 |
| ተሰደድኩ | 2 | 3 Meqabyan ×2 |
| ተኃልፉ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ተኃድር | 2 | 1 Meqabyan ×2 |
| ተዓሠዩ | 2 | 2 Meqabyan ×2 |
| ተዓበይከ | 2 | 3 Meqabyan ×2 |
| ተዓነዩ | 2 | 2 Meqabyan ×2 |
| ተዓደወ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ታሕቲተ | 2 | 1 Meqabyan ×2 |
| ኅምዛ | 2 | 1 Meqabyan ×2 |
| ኅቡዕኒ | 2 | 1 Meqabyan ×2 |
| ኊልቆቶሙ | 2 | 1 Meqabyan ×2 |
| አሊ | 2 | 1 Meqabyan ×1, 3 Meqabyan ×1 |
| አመሥጥ | 2 | 2 Meqabyan ×2 |
| አምዕዖቶ | 2 | 1 Meqabyan ×2 |
| አሰይፍቲሆሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| አስሐትካ | 2 | 3 Meqabyan ×2 |
| አብዛኅኮ | 2 | 3 Meqabyan ×2 |
| አክበርክዎሙ | 2 | 1 Meqabyan ×2 |
| አዓቅብ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| አድኃኖሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| አጋንንቲከ | 2 | 3 Meqabyan ×2 |
| አግኅሦሙ | 2 | 3 Meqabyan ×2 |
| ኦሙ | 2 | 2 Meqabyan ×2 |
| ኦሰብእ | 2 | 2 Meqabyan ×1, 3 Meqabyan ×1 |
| ኬሉ | 2 | 1 Meqabyan ×2 |
| ክውሉ | 2 | 1 Meqabyan ×2 |
| ወመርደክዮስኒ | 2 | 1 Meqabyan ×2 |
| ወመቃብዮስ | 2 | 1 Meqabyan ×2 |
| ወሰተይ | 2 | 1 Meqabyan ×2 |
| ወቦእምኒሆሙ | 2 | 1 Meqabyan ×2 |
| ወተሐከዩ | 2 | 1 Meqabyan ×2 |
| ወተኃፍረ | 2 | 3 Meqabyan ×2 |
| ወአጋንንቲሁ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ወኢተዓደወ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ወእሠሃል | 2 | 1 Meqabyan ×2 |
| ወከተለ | 2 | 2 Meqabyan ×2 |
| ወዓሠነየ | 2 | 2 Meqabyan ×2 |
| ወየኀዝኑ | 2 | 1 Meqabyan ×1, 3 Meqabyan ×1 |
| ወያመልኮሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ወያወርደከ | 2 | 2 Meqabyan ×2 |
| ወያጌብርዎሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ወይትመሐፀኖሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ወደንግፅ | 2 | 1 Meqabyan ×2 |
| ወጊሠመ | 2 | 1 Meqabyan ×2 |
| ወፂና | 2 | 3 Meqabyan ×2 |
| ወፅዓት | 2 | 3 Meqabyan ×2 |
| ወፈንቶስ | 2 | 1 Meqabyan ×2 |
| ወፈድፋድሰ | 2 | 1 Meqabyan ×2 |
| ዓሠረ | 2 | 3 Meqabyan ×2 |
| ዓሠኒ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ዓርዘ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ዓቢዮሙ | 2 | 1 Meqabyan ×2 |
| ዘኢይትኋለቍ | 2 | 3 Meqabyan ×2 |
| ዘኵሎይመልክ | 2 | 1 Meqabyan ×2 |
| ዘይበቍዖሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ዘይትዓደው | 2 | 2 Meqabyan ×1, 3 Meqabyan ×1 |
| ዘፈጠርዎ | 2 | 1 Meqabyan ×2 |
| ዚአብሔር | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ዝኪ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| የሃቦ | 2 | 1 Meqabyan ×2 |
| የዓብዱ | 2 | 2 Meqabyan ×2 |
| ያለብሱ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ያስተዓብዶሙ | 2 | 1 Meqabyan ×2 |
| ያኃልቆሙ | 2 | 1 Meqabyan ×1, 2 Meqabyan ×1 |
| ያኃሥር | 2 | 3 Meqabyan ×2 |
| ያጌብሮሙ | 2 | 1 Meqabyan ×2 |
| ይሥዕሮ | 2 | 1 Meqabyan ×2 |
| ይትለዓክ | 2 | 1 Meqabyan ×2 |
| ይትሔየዩ | 2 | 1 Meqabyan ×2 |
| ይትኄረም | 2 | 2 Meqabyan ×2 |
| ይትፈተኑ | 2 | 1 Meqabyan ×2 |
| ይወድይዋ | 2 | 2 Meqabyan ×2 |
| ይዜምው | 2 | 1 Meqabyan ×2 |
| ገሃነመ | 2 | 2 Meqabyan ×2 |
| ገብዓ | 2 | 2 Meqabyan ×1, 3 Meqabyan ×1 |
| ጠዋያን | 2 | 1 Meqabyan ×2 |
| ጥዑማት | 2 | 1 Meqabyan ×1, 3 Meqabyan ×1 |
| 1ለካልኡ | 1 | 1 Meqabyan ×1 |
| 1ላዕለ | 1 | 1 Meqabyan ×1 |
| 1እምውስቲቶን | 1 | 1 Meqabyan ×1 |
| 4ዓመተ | 1 | 1 Meqabyan ×1 |
| ሀለውውክሙ | 1 | 1 Meqabyan ×1 |
| ሀሎጣዕመ | 1 | 2 Meqabyan ×1 |
| ሂጵተ | 1 | 2 Meqabyan ×1 |
| ሃለሌ | 1 | 3 Meqabyan ×1 |
| ሃይትዌዳዕ | 1 | 1 Meqabyan ×1 |
| ህሩ | 1 | 2 Meqabyan ×1 |
| ህቡኒ | 1 | 1 Meqabyan ×1 |
| ህየንቲሁ | 1 | 1 Meqabyan ×1 |
| ህየንት | 1 | 2 Meqabyan ×1 |
| ለ3አኃው | 1 | 1 Meqabyan ×1 |
| ለ5አኃው | 1 | 1 Meqabyan ×1 |
| ለሌ | 1 | 2 Meqabyan ×1 |
| ለሌሎሙ | 1 | 2 Meqabyan ×1 |
| ለመቅሠ | 1 | 2 Meqabyan ×1 |
| ለምባርየ | 1 | 3 Meqabyan ×1 |
| ለረአታይ | 1 | 1 Meqabyan ×1 |
| ለረዓይታዊ | 1 | 1 Meqabyan ×1 |
| ለርአሰሙ | 1 | 1 Meqabyan ×1 |
| ለርእሰሙ | 1 | 1 Meqabyan ×1 |
| ለሳሶል | 1 | 1 Meqabyan ×1 |
| ለቍራረ | 1 | 1 Meqabyan ×1 |
| ለባሕተቱ | 1 | 3 Meqabyan ×1 |
| ለብስት | 1 | 1 Meqabyan ×1 |
| ለታልየ | 1 | 1 Meqabyan ×1 |
| ለኄራንሂ | 1 | 2 Meqabyan ×1 |
| ለነገሦት | 1 | 2 Meqabyan ×1 |
| ለአልክምዎሙ | 1 | 3 Meqabyan ×1 |
| ለአማላክት | 1 | 1 Meqabyan ×1 |
| ለአማልክቲሁ5ቤተ | 1 | 1 Meqabyan ×1 |
| ለአቢራት | 1 | 1 Meqabyan ×1 |
| ለአከይ | 1 | 1 Meqabyan ×1 |
| ለኢየሩሳልውም | 1 | 1 Meqabyan ×1 |
| ለኣጢአቱ | 1 | 2 Meqabyan ×1 |
| ለእኪይ | 1 | 1 Meqabyan ×1 |
| ለእግ | 1 | 2 Meqabyan ×1 |
| ለእግዚአብ | 1 | 2 Meqabyan ×1 |
| ለእግዝኢአብሔር | 1 | 1 Meqabyan ×1 |
| ለከይሱ | 1 | 1 Meqabyan ×1 |
| ለኵ | 1 | 2 Meqabyan ×1 |
| ለውለደ | 1 | 3 Meqabyan ×1 |
| ለውዘ | 1 | 1 Meqabyan ×1 |
| ለዓቅብት | 1 | 1 Meqabyan ×1 |
| ለዓጣሌ | 1 | 1 Meqabyan ×1 |
| ለዕሃያላን | 1 | 1 Meqabyan ×1 |
| ለዕጉሣን | 1 | 3 Meqabyan ×1 |
| ለዕጐለ | 1 | 1 Meqabyan ×1 |
| ለዘዓቀቦሙ | 1 | 3 Meqabyan ×1 |
| ለዘይኳንነከ | 1 | 2 Meqabyan ×1 |
| ለዘይዴይኑ | 1 | 2 Meqabyan ×1 |
| ለዛቲቃል | 1 | 3 Meqabyan ×1 |
| ለዞይቲሐት | 1 | 3 Meqabyan ×1 |
| ለገረግ | 1 | 2 Meqabyan ×1 |
| ለፍልፎ | 1 | 1 Meqabyan ×1 |
| ሉሙ | 1 | 1 Meqabyan ×1 |
| ሉብኦ | 1 | 2 Meqabyan ×1 |
| ሊለ | 1 | 3 Meqabyan ×1 |
| ላህያተ | 1 | 3 Meqabyan ×1 |
| ላሌሆሙ | 1 | 1 Meqabyan ×1 |
| ላቱ | 1 | 2 Meqabyan ×1 |
| ላዕለመንግሥት | 1 | 1 Meqabyan ×1 |
| ሌሁ | 1 | 3 Meqabyan ×1 |
| ሌዋውያኒሆሙ | 1 | 1 Meqabyan ×1 |
| ልሁኵት | 1 | 3 Meqabyan ×1 |
| ልሁያተ | 1 | 1 Meqabyan ×1 |
| ልብኩ | 1 | 1 Meqabyan ×1 |
| ልቦሙበእክል | 1 | 3 Meqabyan ×1 |
| ልኖሙ | 1 | 1 Meqabyan ×1 |
| ሐመልሚላተ | 1 | 3 Meqabyan ×1 |
| ሐመይዎሙ | 1 | 2 Meqabyan ×1 |
| ሐመደወ | 1 | 2 Meqabyan ×1 |
| ሐማደ | 1 | 1 Meqabyan ×1 |
| ሐተትዎሙ | 1 | 3 Meqabyan ×1 |
| ሐዐ | 1 | 1 Meqabyan ×1 |
| ሐፀን | 1 | 2 Meqabyan ×1 |
| ሒር | 1 | 3 Meqabyan ×1 |
| ሕጻውንተ | 1 | 1 Meqabyan ×1 |
| መሀርክዎሙ | 1 | 1 Meqabyan ×1 |
| መሐርክዎሙ | 1 | 3 Meqabyan ×1 |
| መሐዘኒሆሙ | 1 | 2 Meqabyan ×1 |
| መመሐዛኒሃ | 1 | 1 Meqabyan ×1 |
| መምላክያነ | 1 | 2 Meqabyan ×1 |
| መምዕለይ | 1 | 1 Meqabyan ×1 |
| መሥዋተ | 1 | 1 Meqabyan ×1 |
| መራራን | 1 | 2 Meqabyan ×1 |
| መራናታ | 1 | 2 Meqabyan ×1 |
| መርስቱ | 1 | 2 Meqabyan ×1 |
| መርዒቱ | 1 | 1 Meqabyan ×1 |
| መሳኬ | 1 | 2 Meqabyan ×1 |
| መስተዓግሠ | 1 | 3 Meqabyan ×1 |
| መስተዓግሣነ | 1 | 3 Meqabyan ×1 |
| መስፍርት | 1 | 3 Meqabyan ×1 |
| መቃስመ | 1 | 2 Meqabyan ×1 |
| መቃቢሰ | 1 | 2 Meqabyan ×1 |
| መቃብሰ | 1 | 2 Meqabyan ×1 |
| መቃብዮስ | 1 | 1 Meqabyan ×1 |
| መቃጽሐ | 1 | 2 Meqabyan ×1 |
| መቢይ | 1 | 1 Meqabyan ×1 |
| መተሕተ | 1 | 2 Meqabyan ×1 |
| መትሕተምዕማቀ | 1 | 1 Meqabyan ×1 |
| መነብርት | 1 | 2 Meqabyan ×1 |
| መናፍስቲከ | 1 | 2 Meqabyan ×1 |
| መንብረ | 1 | 3 Meqabyan ×1 |
| መንትዕተ | 1 | 3 Meqabyan ×1 |
| መንደፈ | 1 | 2 Meqabyan ×1 |
| መንግሥቱከመ | 1 | 1 Meqabyan ×1 |
| መካቢስ | 1 | 2 Meqabyan ×1 |
| መኰራኵር | 1 | 2 Meqabyan ×1 |
| መዋዕሌክሙ | 1 | 3 Meqabyan ×1 |
| መዋጽሕቲሆሙ | 1 | 2 Meqabyan ×1 |
| መደንግጾ | 1 | 2 Meqabyan ×1 |
| መድኃኒቱ | 1 | 3 Meqabyan ×1 |
| መጸብሐን | 1 | 1 Meqabyan ×1 |
| መጽሑፍ | 1 | 1 Meqabyan ×1 |
| መፃ | 1 | 2 Meqabyan ×1 |
| መፍሕተ | 1 | 2 Meqabyan ×1 |
| ሙታንሂ | 1 | 1 Meqabyan ×1 |
| ሙኮኑ | 1 | 1 Meqabyan ×1 |
| ሙጸሮሙ | 1 | 1 Meqabyan ×1 |
| ማሕተወ | 1 | 1 Meqabyan ×1 |
| ማርያኒሆሙ | 1 | 3 Meqabyan ×1 |
| ማኀደረክሙ | 1 | 3 Meqabyan ×1 |
| ማኀድር | 1 | 2 Meqabyan ×1 |
| ማኅደሮሙበብርሃን | 1 | 1 Meqabyan ×1 |
| ማዕሊተ | 1 | 1 Meqabyan ×1 |
| ማዕደተ | 1 | 1 Meqabyan ×1 |
| ሜዶና | 1 | 1 Meqabyan ×1 |
| ምሉሐን | 1 | 1 Meqabyan ×1 |
| ምልዓተ | 1 | 3 Meqabyan ×1 |
| ምሬተ | 1 | 3 Meqabyan ×1 |
| ምሬት | 1 | 2 Meqabyan ×1 |
| ምርኣተ | 1 | 1 Meqabyan ×1 |
| ምርዓተ | 1 | 1 Meqabyan ×1 |
| ምሮትከ | 1 | 1 Meqabyan ×1 |
| ምሰአል | 1 | 2 Meqabyan ×1 |
| ምስሐለ | 1 | 2 Meqabyan ×1 |
| ምስሕ | 1 | 1 Meqabyan ×1 |
| ምስኢሆሙ | 1 | 1 Meqabyan ×1 |
| ምኩናኑ | 1 | 1 Meqabyan ×1 |
| ምዉታነእስመ | 1 | 1 Meqabyan ×1 |
| ምውቀ | 1 | 1 Meqabyan ×1 |
| ምዎሙ | 1 | 2 Meqabyan ×1 |
| ምዕዎሙ | 1 | 2 Meqabyan ×1 |
| ምይእዜ | 1 | 2 Meqabyan ×1 |
| ምድሌሁ | 1 | 1 Meqabyan ×1 |
| ምግባ | 1 | 1 Meqabyan ×1 |
| ምግባሪኪ | 1 | 1 Meqabyan ×1 |
| ምግባሮሙአላ | 1 | 1 Meqabyan ×1 |
| ምግባሮን | 1 | 1 Meqabyan ×1 |
| ሞትክሙሰ | 1 | 3 Meqabyan ×1 |
| ሞዓ | 1 | 1 Meqabyan ×1 |
| ሞዓባውያን | 1 | 2 Meqabyan ×1 |
| ሠመርክዎ | 1 | 1 Meqabyan ×1 |
| ሠርጕሰ | 1 | 3 Meqabyan ×1 |
| ሠናይትሰ | 1 | 1 Meqabyan ×1 |
| ሠናይእለ | 1 | 2 Meqabyan ×1 |
| ሠዓርክዎ | 1 | 1 Meqabyan ×1 |
| ሠገላቲሆሙ | 1 | 2 Meqabyan ×1 |
| ሣቀይዎሙ | 1 | 2 Meqabyan ×1 |
| ሥራናይ | 1 | 2 Meqabyan ×1 |
| ሥርናይሰ | 1 | 2 Meqabyan ×1 |
| ሥጋነሰ | 1 | 2 Meqabyan ×1 |
| ሥጥጣ | 1 | 1 Meqabyan ×1 |
| ረሥዓተ | 1 | 1 Meqabyan ×1 |
| ረሰይኪ | 1 | 1 Meqabyan ×1 |
| ረስየ | 1 | 1 Meqabyan ×1 |
| ረስዮክመ | 1 | 1 Meqabyan ×1 |
| ረውየት | 1 | 2 Meqabyan ×1 |
| ሪሆሙ | 1 | 1 Meqabyan ×1 |
| ራሕፀክሙ | 1 | 1 Meqabyan ×1 |
| ራውያን | 1 | 2 Meqabyan ×1 |
| ሬያተ | 1 | 3 Meqabyan ×1 |
| ርሰይክዎሙ | 1 | 3 Meqabyan ×1 |
| ርሱሐተ | 1 | 3 Meqabyan ×1 |
| ርስሑ | 1 | 2 Meqabyan ×1 |
| ርስዓታ | 1 | 1 Meqabyan ×1 |
| ርትዓተ | 1 | 1 Meqabyan ×1 |
| ርእሱወበይእቲ | 1 | 1 Meqabyan ×1 |
| ርኵሳት | 1 | 2 Meqabyan ×1 |
| ርጁር | 1 | 1 Meqabyan ×1 |
| ርጥብት | 1 | 2 Meqabyan ×1 |
| ሮምሰ | 1 | 1 Meqabyan ×1 |
| ሮድክዋ | 1 | 2 Meqabyan ×1 |
| ሰልቦቱ | 1 | 1 Meqabyan ×1 |
| ሰሕተተ | 1 | 1 Meqabyan ×1 |
| ሰማዕካ | 1 | 3 Meqabyan ×1 |
| ሰማይላዕለ | 1 | 2 Meqabyan ×1 |
| ሰቁኢለ | 1 | 1 Meqabyan ×1 |
| ሰበዎተ | 1 | 3 Meqabyan ×1 |
| ሰብሰብ | 1 | 2 Meqabyan ×1 |
| ሰነን | 1 | 1 Meqabyan ×1 |
| ሰንዳሊ | 1 | 1 Meqabyan ×1 |
| ሰዱዳነ | 1 | 3 Meqabyan ×1 |
| ሰጊዶ | 1 | 3 Meqabyan ×1 |
| ሰግዱ | 1 | 1 Meqabyan ×1 |
| ሰፊደ | 1 | 2 Meqabyan ×1 |
| ሲሰይክዎሙ | 1 | 1 Meqabyan ×1 |
| ሲሰዮሙ | 1 | 1 Meqabyan ×1 |
| ሳህዮሙ | 1 | 1 Meqabyan ×1 |
| ስሕተቱ | 1 | 2 Meqabyan ×1 |
| ስስዕታ | 1 | 2 Meqabyan ×1 |
| ስተናቢሮ | 1 | 1 Meqabyan ×1 |
| ስእንከ | 1 | 3 Meqabyan ×1 |
| ስዕዎ | 1 | 1 Meqabyan ×1 |
| ስዮሙ | 1 | 1 Meqabyan ×1 |
| ስጋድያነ | 1 | 3 Meqabyan ×1 |
| ሶቤሂ | 1 | 1 Meqabyan ×1 |
| ቀሩብ | 1 | 2 Meqabyan ×1 |
| ቀርኔዎን | 1 | 1 Meqabyan ×1 |
| ቀብከ | 1 | 1 Meqabyan ×1 |
| ቀነዮሙ | 1 | 1 Meqabyan ×1 |
| ቀድከ | 1 | 1 Meqabyan ×1 |
| ቂቅሐ | 1 | 1 Meqabyan ×1 |
| ቂዕከ | 1 | 3 Meqabyan ×1 |
| ቃሊ | 1 | 1 Meqabyan ×1 |
| ቃያል | 1 | 1 Meqabyan ×1 |
| ቅኀዓታት | 1 | 3 Meqabyan ×1 |
| ቅዶመ | 1 | 2 Meqabyan ×1 |
| ቅጽሮሙ | 1 | 1 Meqabyan ×1 |
| ቅፍርናሆሙ | 1 | 1 Meqabyan ×1 |
| ቆጵሮሰ | 1 | 1 Meqabyan ×1 |
| ቈላአ | 1 | 1 Meqabyan ×1 |
| ቍላፋን | 1 | 1 Meqabyan ×1 |
| ቍልዒየ | 1 | 1 Meqabyan ×1 |
| ቍፅለ | 1 | 2 Meqabyan ×1 |
| በ1ገጽ | 1 | 1 Meqabyan ×1 |
| በህይብ | 1 | 3 Meqabyan ×1 |
| በለይስ | 1 | 2 Meqabyan ×1 |
| በሐሚተ | 1 | 3 Meqabyan ×1 |
| በሐኪትከ | 1 | 3 Meqabyan ×1 |
| በመርገው | 1 | 1 Meqabyan ×1 |
| በመሰጴጦምያ | 1 | 2 Meqabyan ×1 |
| በማዕይተ | 1 | 1 Meqabyan ×1 |
| በም | 1 | 1 Meqabyan ×1 |
| በምግባሮሙእስመ | 1 | 1 Meqabyan ×1 |
| በርቀ | 1 | 1 Meqabyan ×1 |
| በርኩ | 1 | 1 Meqabyan ×1 |
| በቅንዓተብእሲት | 1 | 1 Meqabyan ×1 |
| በቍላ | 1 | 2 Meqabyan ×1 |
| በቍምቍኒ | 1 | 1 Meqabyan ×1 |
| በበሊዓ | 1 | 3 Meqabyan ×1 |
| በበአቶሙ | 1 | 3 Meqabyan ×1 |
| በበእገዋሊሁ | 1 | 1 Meqabyan ×1 |
| በበዲር | 1 | 2 Meqabyan ×1 |
| በተኪንዎ | 1 | 1 Meqabyan ×1 |
| በተዓድዎ | 1 | 2 Meqabyan ×1 |
| በታባዕት | 1 | 2 Meqabyan ×1 |
| በትምይንተሰ | 1 | 1 Meqabyan ×1 |
| በትእዛኡ | 1 | 2 Meqabyan ×1 |
| በትዕ | 1 | 3 Meqabyan ×1 |
| በንዕሶን | 1 | 1 Meqabyan ×1 |
| በአምሳሌተ | 1 | 1 Meqabyan ×1 |
| በአዕዖዳተ | 1 | 2 Meqabyan ×1 |
| በአድክሞ | 1 | 3 Meqabyan ×1 |
| በኢያምሮ | 1 | 2 Meqabyan ×1 |
| በእሰት | 1 | 1 Meqabyan ×1 |
| በእከየምግባሮሙ | 1 | 2 Meqabyan ×1 |
| በእያእምሮ | 1 | 3 Meqabyan ×1 |
| በከቱ | 1 | 1 Meqabyan ×1 |
| በከቲለ | 1 | 1 Meqabyan ×1 |
| በካልከ | 1 | 2 Meqabyan ×1 |
| በካይያነ | 1 | 3 Meqabyan ×1 |
| በክድሜክሙ | 1 | 1 Meqabyan ×1 |
| በኮረብ | 1 | 1 Meqabyan ×1 |
| በኵሉን | 1 | 1 Meqabyan ×1 |
| በወርክ | 1 | 1 Meqabyan ×1 |
| በውቲትኪ | 1 | 2 Meqabyan ×1 |
| በዕበደሙ | 1 | 1 Meqabyan ×1 |
| በዕከተ | 1 | 1 Meqabyan ×1 |
| በዘታረብሁ | 1 | 3 Meqabyan ×1 |
| በዘይትዓሠዩ | 1 | 2 Meqabyan ×1 |
| በደወ | 1 | 1 Meqabyan ×1 |
| በዲብነ | 1 | 2 Meqabyan ×1 |
| በድኃሪ | 1 | 1 Meqabyan ×1 |
| በጎድ | 1 | 2 Meqabyan ×1 |
| በጥብጣቢ | 1 | 1 Meqabyan ×1 |
| በፀዓትከ | 1 | 2 Meqabyan ×1 |
| በፆሕብ | 1 | 1 Meqabyan ×1 |
| በፈካደ | 1 | 2 Meqabyan ×1 |
| በፈዓ | 1 | 2 Meqabyan ×1 |
| ቢሦሙ | 1 | 2 Meqabyan ×1 |
| ባላት | 1 | 2 Meqabyan ×1 |
| ባላዕሌየ | 1 | 2 Meqabyan ×1 |
| ባላዕነ | 1 | 2 Meqabyan ×1 |
| ባሕሩሰ | 1 | 3 Meqabyan ×1 |
| ባቁዕ | 1 | 1 Meqabyan ×1 |
| ባዕተ | 1 | 1 Meqabyan ×1 |
| ብልዓ | 1 | 1 Meqabyan ×1 |
| ብርሰን | 1 | 1 Meqabyan ×1 |
| ብሮሙ | 1 | 2 Meqabyan ×1 |
| ብቋዕኩ | 1 | 3 Meqabyan ×1 |
| ብበከ | 1 | 3 Meqabyan ×1 |
| ብነውስተ | 1 | 1 Meqabyan ×1 |
| ብእሲተእ | 1 | 2 Meqabyan ×1 |
| ብእደ | 1 | 1 Meqabyan ×1 |
| ብኩ | 1 | 3 Meqabyan ×1 |
| ብዓ | 1 | 2 Meqabyan ×1 |
| ብዕራዮ | 1 | 1 Meqabyan ×1 |
| ተሀከይከ | 1 | 3 Meqabyan ×1 |
| ተላቢ | 1 | 1 Meqabyan ×1 |
| ተሐወሩ | 1 | 1 Meqabyan ×1 |
| ተሐየይክዋ | 1 | 2 Meqabyan ×1 |
| ተሐይጠት | 1 | 1 Meqabyan ×1 |
| ተሕክዮ | 1 | 3 Meqabyan ×1 |
| ተመኀደቡ | 1 | 1 Meqabyan ×1 |
| ተመውዓ | 1 | 1 Meqabyan ×1 |
| ተመይጦታ | 1 | 1 Meqabyan ×1 |
| ተማሰሎ | 1 | 2 Meqabyan ×1 |
| ተማእከኒ | 1 | 3 Meqabyan ×1 |
| ተማዕኩ | 1 | 1 Meqabyan ×1 |
| ተሠውዑ | 1 | 1 Meqabyan ×1 |
| ተረሰዮ | 1 | 3 Meqabyan ×1 |
| ተራከብዎ | 1 | 1 Meqabyan ×1 |
| ተሰመዩ | 1 | 3 Meqabyan ×1 |
| ተሰበሩ | 1 | 1 Meqabyan ×1 |
| ተሰነኣዉ | 1 | 1 Meqabyan ×1 |
| ተሰደድከ | 1 | 3 Meqabyan ×1 |
| ተቃውም | 1 | 3 Meqabyan ×1 |
| ተበዓዱ | 1 | 1 Meqabyan ×1 |
| ተበዓድኪ | 1 | 1 Meqabyan ×1 |
| ተባኢሶ | 1 | 3 Meqabyan ×1 |
| ተብለነ | 1 | 2 Meqabyan ×1 |
| ተኃድጉ | 1 | 3 Meqabyan ×1 |
| ተኃጉሉ | 1 | 2 Meqabyan ×1 |
| ተኃጕሎቶሙ | 1 | 3 Meqabyan ×1 |
| ተኃፍር | 1 | 3 Meqabyan ×1 |
| ተነጽሕ | 1 | 2 Meqabyan ×1 |
| ተአምርታተ | 1 | 3 Meqabyan ×1 |
| ተአዘዞ | 1 | 1 Meqabyan ×1 |
| ተወከሎ | 1 | 3 Meqabyan ×1 |
| ተዓለ | 1 | 3 Meqabyan ×1 |
| ተዓምነ | 1 | 1 Meqabyan ×1 |
| ተዓሥራ | 1 | 1 Meqabyan ×1 |
| ተዓርርኑ | 1 | 1 Meqabyan ×1 |
| ተዓወርክዎ | 1 | 1 Meqabyan ×1 |
| ተዓውር | 1 | 1 Meqabyan ×1 |
| ተዓውርከ | 1 | 1 Meqabyan ×1 |
| ተዓውርኮ | 1 | 1 Meqabyan ×1 |
| ተዓየርኮሙ | 1 | 1 Meqabyan ×1 |
| ተዓይልሂ | 1 | 3 Meqabyan ×1 |
| ተዓደዉእምትእዛዙ | 1 | 1 Meqabyan ×1 |
| ተዓደዊ | 1 | 3 Meqabyan ×1 |
| ተዓደዋ | 1 | 2 Meqabyan ×1 |
| ተዓገሡኒ | 1 | 1 Meqabyan ×1 |
| ተዓገሡኬ | 1 | 3 Meqabyan ×1 |
| ተደሊዎሙ | 1 | 1 Meqabyan ×1 |
| ተጸወዋ | 1 | 2 Meqabyan ×1 |
| ተጼውዑኒ | 1 | 2 Meqabyan ×1 |
| ተፀልም | 1 | 1 Meqabyan ×1 |
| ተፈሥሖ | 1 | 2 Meqabyan ×1 |
| ታልዕል | 1 | 1 Meqabyan ×1 |
| ታመልኮሙ | 1 | 1 Meqabyan ×1 |
| ታመስል | 1 | 1 Meqabyan ×1 |
| ታመክንዩ | 1 | 1 Meqabyan ×1 |
| ታመጽኦሙ | 1 | 2 Meqabyan ×1 |
| ታሰተዓብይኑ | 1 | 2 Meqabyan ×1 |
| ታስተአምኖሙ | 1 | 3 Meqabyan ×1 |
| ታነሥአከ | 1 | 2 Meqabyan ×1 |
| ታነውህ | 1 | 1 Meqabyan ×1 |
| ታክብር | 1 | 1 Meqabyan ×1 |
| ታወርደ | 1 | 3 Meqabyan ×1 |
| ታወጽኦ | 1 | 2 Meqabyan ×1 |
| ታወፅኦ | 1 | 2 Meqabyan ×1 |
| ታዕካዘበሰማይ | 1 | 1 Meqabyan ×1 |
| ታድኅኑ | 1 | 2 Meqabyan ×1 |
| ታድክም | 1 | 3 Meqabyan ×1 |
| ታገብዓ | 1 | 1 Meqabyan ×1 |
| ታግርር | 1 | 3 Meqabyan ×1 |
| ትሔስዎ | 1 | 3 Meqabyan ×1 |
| ትምይንቱ | 1 | 1 Meqabyan ×1 |
| ትሠውእ | 1 | 1 Meqabyan ×1 |
| ትሣቀዩ | 1 | 3 Meqabyan ×1 |
| ትሤኒዩኃሪት | 1 | 2 Meqabyan ×1 |
| ትሬኢዮሙ | 1 | 2 Meqabyan ×1 |
| ትርዕድ | 1 | 1 Meqabyan ×1 |
| ትሰብሕ | 1 | 3 Meqabyan ×1 |
| ትሰት | 1 | 1 Meqabyan ×1 |
| ትስሕበከ | 1 | 2 Meqabyan ×1 |
| ትቀሥሮ | 1 | 1 Meqabyan ×1 |
| ትቅል | 1 | 1 Meqabyan ×1 |
| ትቅርፆሙ | 1 | 2 Meqabyan ×1 |
| ትብጽሐከ | 1 | 2 Meqabyan ×1 |
| ትተልወከ | 1 | 2 Meqabyan ×1 |
| ትትሊዓሉ | 1 | 1 Meqabyan ×1 |
| ትትመዓዖሙ | 1 | 1 Meqabyan ×1 |
| ትትማልዖ | 1 | 3 Meqabyan ×1 |
| ትትሜክሂ | 1 | 1 Meqabyan ×1 |
| ትትርዓዮሙ | 1 | 1 Meqabyan ×1 |
| ትትነሣ | 1 | 2 Meqabyan ×1 |
| ትትኩነን | 1 | 1 Meqabyan ×1 |
| ትትኳነኑ | 1 | 2 Meqabyan ×1 |
| ትትኳነን | 1 | 1 Meqabyan ×1 |
| ትትዒበይ | 1 | 2 Meqabyan ×1 |
| ትትዒየሮ | 1 | 1 Meqabyan ×1 |
| ትትዓሠሪ | 1 | 1 Meqabyan ×1 |
| ትትዓሠይ | 1 | 2 Meqabyan ×1 |
| ትትዓበይ | 1 | 1 Meqabyan ×1 |
| ትትዓየርዎ | 1 | 1 Meqabyan ×1 |
| ትትጋነይ | 1 | 1 Meqabyan ×1 |
| ትትፌጻሕ | 1 | 3 Meqabyan ×1 |
| ትኔስሕ | 1 | 2 Meqabyan ×1 |
| ትኖሙ | 1 | 1 Meqabyan ×1 |
| ትኢዝዙኒ | 1 | 1 Meqabyan ×1 |
| ትእም | 1 | 3 Meqabyan ×1 |
| ትኩሳን | 1 | 1 Meqabyan ×1 |
| ትክሀድ | 1 | 3 Meqabyan ×1 |
| ትክሃል | 1 | 3 Meqabyan ×1 |
| ትኰንንሕዝበ | 1 | 1 Meqabyan ×1 |
| ትዌውዕ | 1 | 1 Meqabyan ×1 |
| ትው | 1 | 2 Meqabyan ×1 |
| ትውህቡ | 1 | 3 Meqabyan ×1 |
| ትውርዱ | 1 | 1 Meqabyan ×1 |
| ትዒምፆ | 1 | 1 Meqabyan ×1 |
| ትዕይርቱ | 1 | 1 Meqabyan ×1 |
| ትዝከር | 1 | 1 Meqabyan ×1 |
| ትዝግብ | 1 | 3 Meqabyan ×1 |
| ትፀውጎ | 1 | 3 Meqabyan ×1 |
| ትፈ | 1 | 1 Meqabyan ×1 |
| ትፈድዮሙ | 1 | 1 Meqabyan ×1 |
| ቶሳሕካሁ | 1 | 3 Meqabyan ×1 |
| ኀሡረ | 1 | 1 Meqabyan ×1 |
| ኀበብ | 1 | 1 Meqabyan ×1 |
| ኂራን | 1 | 1 Meqabyan ×1 |
| ኃላፊተ | 1 | 2 Meqabyan ×1 |
| ኃላፍያን | 1 | 1 Meqabyan ×1 |
| ኃልቅ | 1 | 3 Meqabyan ×1 |
| ኃሠሡ | 1 | 1 Meqabyan ×1 |
| ኃሠሩ | 1 | 2 Meqabyan ×1 |
| ኃሠራ | 1 | 1 Meqabyan ×1 |
| ኃሡማነ | 1 | 2 Meqabyan ×1 |
| ኃረጎሙ | 1 | 1 Meqabyan ×1 |
| ኃብዑ | 1 | 2 Meqabyan ×1 |
| ኃው | 1 | 2 Meqabyan ×1 |
| ኃይሎሂ | 1 | 1 Meqabyan ×1 |
| ኃዲገክሙ | 1 | 1 Meqabyan ×1 |
| ኃጐል | 1 | 2 Meqabyan ×1 |
| ኃጕለ | 1 | 3 Meqabyan ×1 |
| ኃጣእክዎ | 1 | 2 Meqabyan ×1 |
| ኃጥኦ | 1 | 1 Meqabyan ×1 |
| ኅቡዐኒ | 1 | 1 Meqabyan ×1 |
| ኅጠቱ | 1 | 1 Meqabyan ×1 |
| ኊልቈሙ | 1 | 1 Meqabyan ×1 |
| ነራስ | 1 | 1 Meqabyan ×1 |
| ነርፍስየ | 1 | 2 Meqabyan ×1 |
| ነከር | 1 | 2 Meqabyan ×1 |
| ነክሙ | 1 | 1 Meqabyan ×1 |
| ነዋኀተወይበስል | 1 | 2 Meqabyan ×1 |
| ነድስ | 1 | 2 Meqabyan ×1 |
| ነድስክሙ | 1 | 1 Meqabyan ×1 |
| ነገሡ | 1 | 1 Meqabyan ×1 |
| ነፍሰቶሙ | 1 | 2 Meqabyan ×1 |
| ነፍዳት | 1 | 1 Meqabyan ×1 |
| ኑዕ | 1 | 1 Meqabyan ×1 |
| ኑፃዕ | 1 | 3 Meqabyan ×1 |
| ናቡከደነ | 1 | 1 Meqabyan ×1 |
| ናውዕያ | 1 | 1 Meqabyan ×1 |
| ናዝዞ | 1 | 3 Meqabyan ×1 |
| ንርብሐ | 1 | 1 Meqabyan ×1 |
| ንስአለከ | 1 | 1 Meqabyan ×1 |
| ንብረ | 1 | 3 Meqabyan ×1 |
| ንእኅዘክሙ | 1 | 1 Meqabyan ×1 |
| ንክሙ | 1 | 3 Meqabyan ×1 |
| ንወርሳ | 1 | 2 Meqabyan ×1 |
| ንውሩ | 1 | 1 Meqabyan ×1 |
| ንዮሙ | 1 | 1 Meqabyan ×1 |
| ንጉፋነ | 1 | 2 Meqabyan ×1 |
| ንጸርፎሙ | 1 | 1 Meqabyan ×1 |
| ንጽኡ | 1 | 1 Meqabyan ×1 |
| አሀብክዎ | 1 | 1 Meqabyan ×1 |
| አሊለክሙ | 1 | 1 Meqabyan ×1 |
| አሌለለ | 1 | 1 Meqabyan ×1 |
| አሌሳ | 1 | 1 Meqabyan ×1 |
| አልብክንፈርሃ | 1 | 1 Meqabyan ×1 |
| አሐሥም | 1 | 3 Meqabyan ×1 |
| አሐሰዩ | 1 | 2 Meqabyan ×1 |
| አሐዜ | 1 | 2 Meqabyan ×1 |
| አሐፅፅ | 1 | 1 Meqabyan ×1 |
| አሕመ | 1 | 2 Meqabyan ×1 |
| አሕፀዕኩ | 1 | 1 Meqabyan ×1 |
| አሚናቱ | 1 | 1 Meqabyan ×1 |
| አማላክት | 1 | 1 Meqabyan ×1 |
| አማሰንኮ | 1 | 3 Meqabyan ×1 |
| አማኅፀኖሙ | 1 | 1 Meqabyan ×1 |
| አሜኔሴር | 1 | 1 Meqabyan ×1 |
| አምላኩእመሬት | 1 | 3 Meqabyan ×1 |
| አምብዓ | 1 | 1 Meqabyan ×1 |
| አምተ | 1 | 1 Meqabyan ×1 |
| አምኮቶ | 1 | 1 Meqabyan ×1 |
| አምዑዕክኒ | 1 | 1 Meqabyan ×1 |
| አምዓዓኒ | 1 | 1 Meqabyan ×1 |
| አምዓዕክዎ | 1 | 2 Meqabyan ×1 |
| አምዕዑ | 1 | 1 Meqabyan ×1 |
| አምዕዖሙ | 1 | 1 Meqabyan ×1 |
| አምዕዖተ | 1 | 1 Meqabyan ×1 |
| አምፅዓኒ | 1 | 1 Meqabyan ×1 |
| አሠምርዎ | 1 | 1 Meqabyan ×1 |
| አሥጠሞ | 1 | 1 Meqabyan ×1 |
| አረሲስ | 1 | 1 Meqabyan ×1 |
| አረባማያን | 1 | 2 Meqabyan ×1 |
| አረትዕ | 1 | 1 Meqabyan ×1 |
| አርኃቃሁ | 1 | 3 Meqabyan ×1 |
| አርወያ | 1 | 2 Meqabyan ×1 |
| አርጤክሰስ | 1 | 1 Meqabyan ×1 |
| አሰሐትዎ | 1 | 1 Meqabyan ×1 |
| አሰሐትያ | 1 | 2 Meqabyan ×1 |
| አሰበእምሶርያ | 1 | 2 Meqabyan ×1 |
| አስሐተኮሙ | 1 | 3 Meqabyan ×1 |
| አስሐትከ | 1 | 1 Meqabyan ×1 |
| አስሐትኮሙ | 1 | 3 Meqabyan ×1 |
| አስተሐወዙ | 1 | 2 Meqabyan ×1 |
| አስተምህርኩ | 1 | 3 Meqabyan ×1 |
| አስተምሕርኩ | 1 | 3 Meqabyan ×1 |
| አስተሥርየ | 1 | 2 Meqabyan ×1 |
| አስተርአይናከ | 1 | 1 Meqabyan ×1 |
| አስተርአይዎሙ | 1 | 1 Meqabyan ×1 |
| አስተጋባዕኪዮሙ | 1 | 2 Meqabyan ×1 |
| አስተጋባዕይነ | 1 | 2 Meqabyan ×1 |
| አስተጋባዖኪ | 1 | 2 Meqabyan ×1 |
| አስተጋብዖት | 1 | 2 Meqabyan ×1 |
| አስተፍሥሁኒ | 1 | 1 Meqabyan ×1 |
| አስካሊሃ | 1 | 1 Meqabyan ×1 |
| አስይፍ | 1 | 1 Meqabyan ×1 |
| አቤሐሰ | 1 | 1 Meqabyan ×1 |
| አብለክሙ | 1 | 2 Meqabyan ×1 |
| አብሎቶሙ | 1 | 2 Meqabyan ×1 |
| አብሕ | 1 | 1 Meqabyan ×1 |
| አብክቋላቲሁ | 1 | 1 Meqabyan ×1 |
| አብጽሕዎሙ | 1 | 1 Meqabyan ×1 |
| አኀለቆሙ | 1 | 2 Meqabyan ×1 |
| አኀበ | 1 | 2 Meqabyan ×1 |
| አኀዜ | 1 | 1 Meqabyan ×1 |
| አኃሥር | 1 | 1 Meqabyan ×1 |
| አኃዝኩ | 1 | 3 Meqabyan ×1 |
| አኃዝክዋ | 1 | 1 Meqabyan ×1 |
| አኃዝክዎን | 1 | 1 Meqabyan ×1 |
| አኃዝያነ | 1 | 1 Meqabyan ×1 |
| አኅለፎ | 1 | 1 Meqabyan ×1 |
| አኅደሮ | 1 | 1 Meqabyan ×1 |
| አንሥኦቶሙ | 1 | 1 Meqabyan ×1 |
| አንበርክ | 1 | 1 Meqabyan ×1 |
| አንግሦተ | 1 | 1 Meqabyan ×1 |
| አንጺሮ | 1 | 2 Meqabyan ×1 |
| አኢያስተአዝብ | 1 | 2 Meqabyan ×1 |
| አእ | 1 | 1 Meqabyan ×1 |
| አእመርከሰ | 1 | 1 Meqabyan ×1 |
| አእምርኩ | 1 | 2 Meqabyan ×1 |
| አከዮሙ | 1 | 1 Meqabyan ×1 |
| አከዮን | 1 | 1 Meqabyan ×1 |
| አኬሜሌክ | 1 | 1 Meqabyan ×1 |
| አክራንድስ | 1 | 1 Meqabyan ×1 |
| አኳንነኪ | 1 | 1 Meqabyan ×1 |
| አወርድሂ | 1 | 1 Meqabyan ×1 |
| አወሴክ | 1 | 1 Meqabyan ×1 |
| አውርሰከ | 1 | 1 Meqabyan ×1 |
| አውበንቃወ | 1 | 3 Meqabyan ×1 |
| አውዓይከነ | 1 | 2 Meqabyan ×1 |
| አውዓይካሁ | 1 | 3 Meqabyan ×1 |
| አውዓዮን | 1 | 1 Meqabyan ×1 |
| አውየውክሙ | 1 | 1 Meqabyan ×1 |
| አውድቀኒ | 1 | 3 Meqabyan ×1 |
| አውፆዕካሁ | 1 | 3 Meqabyan ×1 |
| አዓሥዮሙ | 1 | 3 Meqabyan ×1 |
| አዓብዮ | 1 | 1 Meqabyan ×1 |
| አዓትት | 1 | 1 Meqabyan ×1 |
| አዕለውኮ | 1 | 3 Meqabyan ×1 |
| አዕበይክዎሙ | 1 | 1 Meqabyan ×1 |
| አዕበድክዎሙ | 1 | 3 Meqabyan ×1 |
| አዕብዮቶሙ | 1 | 1 Meqabyan ×1 |
| አዕዕምተ | 1 | 1 Meqabyan ×1 |
| አዕዕምቲሆሙ | 1 | 1 Meqabyan ×1 |
| አዕይን | 1 | 2 Meqabyan ×1 |
| አዘዙሙ | 1 | 1 Meqabyan ×1 |
| አዝኖሙኀበ | 1 | 1 Meqabyan ×1 |
| አድኀኖቶሙ | 1 | 1 Meqabyan ×1 |
| አድኃንክዎ | 1 | 1 Meqabyan ×1 |
| አድኃንዎሙ | 1 | 1 Meqabyan ×1 |
| አድከምኩ | 1 | 1 Meqabyan ×1 |
| አድዋሌሆሙ | 1 | 2 Meqabyan ×1 |
| አድዋሌክሙ | 1 | 1 Meqabyan ×1 |
| አጋንንቲሁ | 1 | 1 Meqabyan ×1 |
| አጠበቦሙ | 1 | 3 Meqabyan ×1 |
| አጥረዋይ | 1 | 1 Meqabyan ×1 |
| አጥፋዕክዋ | 1 | 2 Meqabyan ×1 |
| አፍርህዎሙ | 1 | 1 Meqabyan ×1 |
| ኡሀለዉ | 1 | 2 Meqabyan ×1 |
| ኢለምኒ | 1 | 1 Meqabyan ×1 |
| ኢረስየ | 1 | 1 Meqabyan ×1 |
| ኢበላህኮ | 1 | 3 Meqabyan ×1 |
| ኢተሐየዮሙ | 1 | 2 Meqabyan ×1 |
| ኢተኀፈርነ | 1 | 1 Meqabyan ×1 |
| ኢተወክፍዎሙ | 1 | 1 Meqabyan ×1 |
| ኢተዓደወ | 1 | 1 Meqabyan ×1 |
| ኢተዓደውከ | 1 | 2 Meqabyan ×1 |
| ኢተዓደውዎ | 1 | 3 Meqabyan ×1 |
| ኢተገሥከ | 1 | 1 Meqabyan ×1 |
| ኢትለፈውዋ | 1 | 3 Meqabyan ×1 |
| ኢትስግድኑ | 1 | 1 Meqabyan ×1 |
| ኢትቤቀልኪ | 1 | 1 Meqabyan ×1 |
| ኢትትኃፈር | 1 | 3 Meqabyan ×1 |
| ኢትኄየሎሙ | 1 | 3 Meqabyan ×1 |
| ኢትኄየዮ | 1 | 2 Meqabyan ×1 |
| ኢትዌለጥ | 1 | 2 Meqabyan ×1 |
| ኢትጋደልከ | 1 | 3 Meqabyan ×1 |
| ኢትፈሥሑ | 1 | 2 Meqabyan ×1 |
| ኢትፈክድ | 1 | 2 Meqabyan ×1 |
| ኢነአምሮሙ | 1 | 2 Meqabyan ×1 |
| ኢንትማላዕ | 1 | 2 Meqabyan ×1 |
| ኢንትነሣእእሙታን | 1 | 3 Meqabyan ×1 |
| ኢንፈድየኩ | 1 | 1 Meqabyan ×1 |
| ኢእዝዙ | 1 | 2 Meqabyan ×1 |
| ኢወረዶ | 1 | 1 Meqabyan ×1 |
| ኢዓ | 1 | 1 Meqabyan ×1 |
| ኢዓአቀብኪ | 1 | 1 Meqabyan ×1 |
| ኢየሐወሩ | 1 | 2 Meqabyan ×1 |
| ኢየኃሥሩ | 1 | 1 Meqabyan ×1 |
| ኢየኃዝነኒ | 1 | 3 Meqabyan ×1 |
| ኢየኃፍሮ | 1 | 1 Meqabyan ×1 |
| ኢየአምርሩ | 1 | 1 Meqabyan ×1 |
| ኢየከብሩኒ | 1 | 1 Meqabyan ×1 |
| ኢየዓቀብኩሙ | 1 | 2 Meqabyan ×1 |
| ኢየዓቡ | 1 | 2 Meqabyan ×1 |
| ኢየዓብዩኒ | 1 | 1 Meqabyan ×1 |
| ኢያለብውኮ | 1 | 3 Meqabyan ×1 |
| ኢያልበስከ | 1 | 3 Meqabyan ×1 |
| ኢያሠንየ | 1 | 1 Meqabyan ×1 |
| ኢያስ | 1 | 3 Meqabyan ×1 |
| ኢያስተባልሀክሙ | 1 | 2 Meqabyan ×1 |
| ኢያስተፂንሶሙ | 1 | 2 Meqabyan ×1 |
| ኢያስትቱ | 1 | 1 Meqabyan ×1 |
| ኢያብቍሉ | 1 | 1 Meqabyan ×1 |
| ኢያቦክ | 1 | 1 Meqabyan ×1 |
| ኢያነድዩ | 1 | 1 Meqabyan ×1 |
| ኢያነጹ | 1 | 2 Meqabyan ×1 |
| ኢያእመርካ | 1 | 3 Meqabyan ×1 |
| ኢያጠብዑ | 1 | 2 Meqabyan ×1 |
| ኢያፍአምከ | 1 | 3 Meqabyan ×1 |
| ኢይምህሩኒ | 1 | 1 Meqabyan ×1 |
| ኢይበቍዓነ | 1 | 3 Meqabyan ×1 |
| ኢይበቍዓክሙ | 1 | 2 Meqabyan ×1 |
| ኢይብልዕ | 1 | 3 Meqabyan ×1 |
| ኢይተሔየዮሙ | 1 | 1 Meqabyan ×1 |
| ኢይትሔየዩ | 1 | 1 Meqabyan ×1 |
| ኢይትመዕ | 1 | 3 Meqabyan ×1 |
| ኢይትቤከሉ | 1 | 2 Meqabyan ×1 |
| ኢይትኃሥሥ | 1 | 2 Meqabyan ×1 |
| ኢይትኋለቍ | 1 | 1 Meqabyan ×1 |
| ኢይትዌለጡ | 1 | 2 Meqabyan ×1 |
| ኢይትዓደወ | 1 | 1 Meqabyan ×1 |
| ኢይኃልፉ | 1 | 1 Meqabyan ×1 |
| ኢይነደዩ | 1 | 1 Meqabyan ×1 |
| ኢይክኃሉ | 1 | 3 Meqabyan ×1 |
| ኢይወፍዕ | 1 | 1 Meqabyan ×1 |
| ኢይደልዖሙ | 1 | 1 Meqabyan ×1 |
| ኢይድኃኑ | 1 | 3 Meqabyan ×1 |
| ኢይፄነሰ | 1 | 1 Meqabyan ×1 |
| ኢጸባሕክሙ | 1 | 1 Meqabyan ×1 |
| ኤሎፍላውያነ | 1 | 2 Meqabyan ×1 |
| ኤሎፍላውያን | 1 | 1 Meqabyan ×1 |
| እለብስ | 1 | 2 Meqabyan ×1 |
| እለይገብሩ | 1 | 1 Meqabyan ×1 |
| እሌለኪ | 1 | 1 Meqabyan ×1 |
| እመትሕት | 1 | 1 Meqabyan ×1 |
| እመትክል | 1 | 1 Meqabyan ×1 |
| እመንተከ | 1 | 3 Meqabyan ×1 |
| እመንፈሰ | 1 | 1 Meqabyan ×1 |
| እሙንት | 1 | 1 Meqabyan ×1 |
| እም2ዘመደ | 1 | 1 Meqabyan ×1 |
| እም4ነፋሳት | 1 | 1 Meqabyan ×1 |
| እም4ነፍሳት | 1 | 1 Meqabyan ×1 |
| እምሄጳተ | 1 | 2 Meqabyan ×1 |
| እምሰሲትከ | 1 | 1 Meqabyan ×1 |
| እምሰቲሆሙ | 1 | 1 Meqabyan ×1 |
| እምሰከቦሙ | 1 | 1 Meqabyan ×1 |
| እምሰኪን | 1 | 2 Meqabyan ×1 |
| እምስቡሐኒሃ | 1 | 1 Meqabyan ×1 |
| እምታዕሉ | 1 | 2 Meqabyan ×1 |
| እምትእ | 1 | 3 Meqabyan ×1 |
| እምኀበብ | 1 | 2 Meqabyan ×1 |
| እምነደይ | 1 | 2 Meqabyan ×1 |
| እምአዕኪዮ | 1 | 1 Meqabyan ×1 |
| እምአይንቲነ | 1 | 2 Meqabyan ×1 |
| እምአግዕዎ | 1 | 2 Meqabyan ×1 |
| እምኬሎሙ | 1 | 2 Meqabyan ×1 |
| እምውታምወትቀውም | 1 | 1 Meqabyan ×1 |
| እምዕዓተኒ | 1 | 2 Meqabyan ×1 |
| እምዕዕዎ | 1 | 1 Meqabyan ×1 |
| እምዕዖቶ | 1 | 1 Meqabyan ×1 |
| እምዘርኦም | 1 | 1 Meqabyan ×1 |
| እምደብረሲና | 1 | 1 Meqabyan ×1 |
| እምጠዕመ | 1 | 2 Meqabyan ×1 |
| እሞቅስሞ | 1 | 1 Meqabyan ×1 |
| እሠሩ | 1 | 2 Meqabyan ×1 |
| እሥጠሞሙ | 1 | 2 Meqabyan ×1 |
| እራሱ | 1 | 1 Meqabyan ×1 |
| እሬስይክሙ | 1 | 1 Meqabyan ×1 |
| እሰማዓ | 1 | 1 Meqabyan ×1 |
| እሰምዓከ | 1 | 1 Meqabyan ×1 |
| እሰብእ | 1 | 3 Meqabyan ×1 |
| እሰኩ | 1 | 2 Meqabyan ×1 |
| እሲዝዝ | 1 | 1 Meqabyan ×1 |
| እስሐትካ | 1 | 3 Meqabyan ×1 |
| እስሰኮ | 1 | 1 Meqabyan ×1 |
| እበዊሆሙ | 1 | 2 Meqabyan ×1 |
| እብአከ | 1 | 2 Meqabyan ×1 |
| እትሄየየኪ | 1 | 1 Meqabyan ×1 |
| እትመሐፀኖ | 1 | 3 Meqabyan ×1 |
| እትመከነይ | 1 | 3 Meqabyan ×1 |
| እትመዓዖሙ | 1 | 1 Meqabyan ×1 |
| እትማልዖሙ | 1 | 3 Meqabyan ×1 |
| እትቃረኖሙ | 1 | 3 Meqabyan ×1 |
| እትዒየረከ | 1 | 1 Meqabyan ×1 |
| እትዓደዋ | 1 | 2 Meqabyan ×1 |
| እኀጕልከ | 1 | 3 Meqabyan ×1 |
| እኅዙ | 1 | 2 Meqabyan ×1 |
| እንሳስሁ | 1 | 2 Meqabyan ×1 |
| እንስሰ | 1 | 1 Meqabyan ×1 |
| እንስሳተ | 1 | 3 Meqabyan ×1 |
| እንትእዛዘ | 1 | 2 Meqabyan ×1 |
| እንትጎ | 1 | 3 Meqabyan ×1 |
| እንአ | 1 | 3 Meqabyan ×1 |
| እንዘብከ | 1 | 3 Meqabyan ×1 |
| እንፈስክምዎ | 1 | 1 Meqabyan ×1 |
| እኢዝዝ | 1 | 1 Meqabyan ×1 |
| እእሚሮሙ | 1 | 2 Meqabyan ×1 |
| እከልዕ | 1 | 1 Meqabyan ×1 |
| እኩዮሙ | 1 | 1 Meqabyan ×1 |
| እኬ | 1 | 2 Meqabyan ×1 |
| እክዮሙ | 1 | 1 Meqabyan ×1 |
| እኰንክሙ | 1 | 1 Meqabyan ×1 |
| እኵያተ | 1 | 2 Meqabyan ×1 |
| እውስቴቶሙ | 1 | 1 Meqabyan ×1 |
| እዓቀብዎ | 1 | 1 Meqabyan ×1 |
| እያምጻእክምዎ | 1 | 1 Meqabyan ×1 |
| እያጥፍዕ | 1 | 2 Meqabyan ×1 |
| እይፀንዑ | 1 | 1 Meqabyan ×1 |
| እደዊሁን | 1 | 3 Meqabyan ×1 |
| እግ | 1 | 1 Meqabyan ×1 |
| እግዚአብሔርር | 1 | 1 Meqabyan ×1 |
| እግዚዚአብሔር | 1 | 1 Meqabyan ×1 |
| እጓክለ | 1 | 1 Meqabyan ×1 |
| እጠበቦሙ | 1 | 3 Meqabyan ×1 |
| እፈድየኪ | 1 | 1 Meqabyan ×1 |
| እፍዚአብሔር | 1 | 1 Meqabyan ×1 |
| ኦሁ | 1 | 2 Meqabyan ×1 |
| ኦምእዴየ | 1 | 1 Meqabyan ×1 |
| ኦነገሥት | 1 | 1 Meqabyan ×1 |
| ኦአይሁዳዊ | 1 | 2 Meqabyan ×1 |
| ኦዓብዳን | 1 | 2 Meqabyan ×1 |
| ኦዕውረ | 1 | 3 Meqabyan ×1 |
| ከለዳውያንሰ | 1 | 2 Meqabyan ×1 |
| ከመታፍቅሮ | 1 | 1 Meqabyan ×1 |
| ከሙነ | 1 | 1 Meqabyan ×1 |
| ከምቶ | 1 | 3 Meqabyan ×1 |
| ከርን | 1 | 2 Meqabyan ×1 |
| ከዕወተ | 1 | 2 Meqabyan ×1 |
| ኩነነ | 1 | 1 Meqabyan ×1 |
| ኪዲኖ | 1 | 1 Meqabyan ×1 |
| ካህናቲሆሙ | 1 | 1 Meqabyan ×1 |
| ካሉ | 1 | 1 Meqabyan ×1 |
| ካል | 1 | 3 Meqabyan ×1 |
| ካልዓመ | 1 | 1 Meqabyan ×1 |
| ካልየ | 1 | 1 Meqabyan ×1 |
| ክሉ | 1 | 2 Meqabyan ×1 |
| ክሠት | 1 | 1 Meqabyan ×1 |
| ክሣይ | 1 | 1 Meqabyan ×1 |
| ክሣፍ | 1 | 1 Meqabyan ×1 |
| ክኔ | 1 | 1 Meqabyan ×1 |
| ክክሙ | 1 | 3 Meqabyan ×1 |
| ክዎ | 1 | 1 Meqabyan ×1 |
| ኰነንክዎሙ | 1 | 1 Meqabyan ×1 |
| ኰንኖተነ | 1 | 1 Meqabyan ×1 |
| ኵሉሙ | 1 | 1 Meqabyan ×1 |
| ኵነነ | 1 | 2 Meqabyan ×1 |
| ኵነኒሁ | 1 | 1 Meqabyan ×1 |
| ኵይንዊሆሙ | 1 | 1 Meqabyan ×1 |
| ወ2በአምሳለ | 1 | 1 Meqabyan ×1 |
| ወ2ዓመታት | 1 | 1 Meqabyan ×1 |
| ወሀያድያነ | 1 | 1 Meqabyan ×1 |
| ወለሊሆኒ | 1 | 1 Meqabyan ×1 |
| ወለሐርገፃትኒ | 1 | 1 Meqabyan ×1 |
| ወለራጽዮን | 1 | 1 Meqabyan ×1 |
| ወለሰ | 1 | 3 Meqabyan ×1 |
| ወለቀየንኒ | 1 | 1 Meqabyan ×1 |
| ወለቅብዓ | 1 | 1 Meqabyan ×1 |
| ወለብሔሞትኒ | 1 | 1 Meqabyan ×1 |
| ወለብአሰ | 1 | 1 Meqabyan ×1 |
| ወለታሕይ | 1 | 1 Meqabyan ×1 |
| ወለአርጤማዲስ | 1 | 1 Meqabyan ×1 |
| ወለአበሪ | 1 | 1 Meqabyan ×1 |
| ወለአናብርትኒ | 1 | 1 Meqabyan ×1 |
| ወለአድምሰ | 1 | 3 Meqabyan ×1 |
| ወለእኀስሳ | 1 | 1 Meqabyan ×1 |
| ወለእንጐታትኒ | 1 | 1 Meqabyan ×1 |
| ወለውለደ | 1 | 3 Meqabyan ×1 |
| ወለዓከ | 1 | 1 Meqabyan ×1 |
| ወለዓዕዋፍ | 1 | 1 Meqabyan ×1 |
| ወለዕፃዳቲሆሙ | 1 | 1 Meqabyan ×1 |
| ወለዘአክ | 1 | 3 Meqabyan ×1 |
| ወለዘአክበረኒ | 1 | 1 Meqabyan ×1 |
| ወለዘውሰ | 1 | 1 Meqabyan ×1 |
| ወለዘጾላዕኩ | 1 | 1 Meqabyan ×1 |
| ወለድኮ | 1 | 2 Meqabyan ×1 |
| ወለገብርያነ | 1 | 2 Meqabyan ×1 |
| ወለጸላእቶሙሰ | 1 | 1 Meqabyan ×1 |
| ወሉተሰ | 1 | 1 Meqabyan ×1 |
| ወሊቱኒ | 1 | 2 Meqabyan ×1 |
| ወላህያን | 1 | 1 Meqabyan ×1 |
| ወላሕያን | 1 | 1 Meqabyan ×1 |
| ወላደየት | 1 | 1 Meqabyan ×1 |
| ወሌሊትሰ | 1 | 1 Meqabyan ×1 |
| ወሌዋውያኒሆሙ | 1 | 2 Meqabyan ×1 |
| ወልቦሙሰ | 1 | 1 Meqabyan ×1 |
| ወሐልደዋ | 1 | 3 Meqabyan ×1 |
| ወሐሰትያ | 1 | 2 Meqabyan ×1 |
| ወሐቅየስነን | 1 | 2 Meqabyan ×1 |
| ወሕመሚ | 1 | 3 Meqabyan ×1 |
| ወመልዓሌ | 1 | 2 Meqabyan ×1 |
| ወመርቂ | 1 | 2 Meqabyan ×1 |
| ወመርዒቶ | 1 | 1 Meqabyan ×1 |
| ወመርደክዮስሃ | 1 | 3 Meqabyan ×1 |
| ወመሰንቅ | 1 | 1 Meqabyan ×1 |
| ወመስተሥሕል | 1 | 2 Meqabyan ×1 |
| ወመኅጐሊ | 1 | 3 Meqabyan ×1 |
| ወመካንት | 1 | 1 Meqabyan ×1 |
| ወመኰንንሂ | 1 | 1 Meqabyan ×1 |
| ወመዋድደ | 1 | 2 Meqabyan ×1 |
| ወመድኃኒሆሙ | 1 | 2 Meqabyan ×1 |
| ወመጢዉ | 1 | 2 Meqabyan ×1 |
| ወመጥዓውያን | 1 | 2 Meqabyan ×1 |
| ወመጽአተ | 1 | 3 Meqabyan ×1 |
| ወመፀዉ | 1 | 1 Meqabyan ×1 |
| ወመፋልሐተ | 1 | 1 Meqabyan ×1 |
| ወሚሎናት | 1 | 2 Meqabyan ×1 |
| ወማኀርክዎሙ | 1 | 2 Meqabyan ×1 |
| ወማክርቲሁ | 1 | 3 Meqabyan ×1 |
| ወማዕደተ | 1 | 1 Meqabyan ×1 |
| ወምቅውሞሙኒ | 1 | 1 Meqabyan ×1 |
| ወምናሴሰ | 1 | 1 Meqabyan ×1 |
| ወምዕላይ | 1 | 2 Meqabyan ×1 |
| ወምጠዓውያን | 1 | 1 Meqabyan ×1 |
| ወሞዓባውያን | 1 | 1 Meqabyan ×1 |
| ወሠርዓ | 1 | 1 Meqabyan ×1 |
| ወሠነዩ | 1 | 1 Meqabyan ×1 |
| ወሢሠዮሙ | 1 | 3 Meqabyan ×1 |
| ወሥሙራነ | 1 | 1 Meqabyan ×1 |
| ወሥርያይኒ | 1 | 1 Meqabyan ×1 |
| ወሥጋነሰ | 1 | 2 Meqabyan ×1 |
| ወሦዓ | 1 | 2 Meqabyan ×1 |
| ወረርሁ | 1 | 1 Meqabyan ×1 |
| ወረሰይኪ | 1 | 2 Meqabyan ×1 |
| ወረስይዋ | 1 | 2 Meqabyan ×1 |
| ወረብቦ | 1 | 3 Meqabyan ×1 |
| ወረዶ | 1 | 2 Meqabyan ×1 |
| ወረገምኮ | 1 | 2 Meqabyan ×1 |
| ወራትዓ | 1 | 1 Meqabyan ×1 |
| ወራዊት | 1 | 1 Meqabyan ×1 |
| ወርሥዕናሆም | 1 | 1 Meqabyan ×1 |
| ወርኀበ | 1 | 3 Meqabyan ×1 |
| ወርዙታ | 1 | 1 Meqabyan ×1 |
| ወሰታይያን | 1 | 1 Meqabyan ×1 |
| ወሰእንከ | 1 | 1 Meqabyan ×1 |
| ወሰእኖሙ | 1 | 1 Meqabyan ×1 |
| ወሰዕንከ | 1 | 3 Meqabyan ×1 |
| ወሰደድ | 1 | 1 Meqabyan ×1 |
| ወሰዱቃዊ | 1 | 2 Meqabyan ×1 |
| ወሲሰይኩክሙ | 1 | 1 Meqabyan ×1 |
| ወሲሰዮሙ | 1 | 1 Meqabyan ×1 |
| ወሲውሲግያ | 1 | 1 Meqabyan ×1 |
| ወሳምራውያንሰ | 1 | 2 Meqabyan ×1 |
| ወስአንብዓ | 1 | 2 Meqabyan ×1 |
| ወቀደሕያነ | 1 | 1 Meqabyan ×1 |
| ወቃየንስ | 1 | 1 Meqabyan ×1 |
| ወቍሱላን | 1 | 1 Meqabyan ×1 |
| ወቍንቍኒ | 1 | 1 Meqabyan ×1 |
| ወበ1ቃል | 1 | 1 Meqabyan ×1 |
| ወበሐትል | 1 | 2 Meqabyan ×1 |
| ወበርበሮሙሰ | 1 | 1 Meqabyan ×1 |
| ወበበምርዉ | 1 | 2 Meqabyan ×1 |
| ወበበሲሲቱ | 1 | 1 Meqabyan ×1 |
| ወበበቍፅሉ | 1 | 2 Meqabyan ×1 |
| ወበበአድዋሌሆሙ | 1 | 1 Meqabyan ×1 |
| ወበተዓደዎ | 1 | 3 Meqabyan ×1 |
| ወበትምክህቱ | 1 | 1 Meqabyan ×1 |
| ወበትዕግልይ | 1 | 2 Meqabyan ×1 |
| ወበኂሩቶሙ | 1 | 1 Meqabyan ×1 |
| ወበአስሕቶቱ | 1 | 1 Meqabyan ×1 |
| ወበአውግሪሆሙ | 1 | 1 Meqabyan ×1 |
| ወበእተዝኪ | 1 | 1 Meqabyan ×1 |
| ወበኵነኔኑ | 1 | 1 Meqabyan ×1 |
| ወበውኅዳተ | 1 | 1 Meqabyan ×1 |
| ወበዓምፆ | 1 | 3 Meqabyan ×1 |
| ወበዓታት | 1 | 1 Meqabyan ×1 |
| ወበደብረሲና | 1 | 1 Meqabyan ×1 |
| ወበጉዕትያ | 1 | 1 Meqabyan ×1 |
| ወበጥብያት | 1 | 1 Meqabyan ×1 |
| ወበፀዓቶሙ | 1 | 3 Meqabyan ×1 |
| ወቢሶሳት | 1 | 3 Meqabyan ×1 |
| ወቢተተ | 1 | 1 Meqabyan ×1 |
| ወባዕደንሂ | 1 | 3 Meqabyan ×1 |
| ወብርህተ | 1 | 1 Meqabyan ×1 |
| ወብነከመ | 1 | 1 Meqabyan ×1 |
| ወብካሉ | 1 | 3 Meqabyan ×1 |
| ወቦሱ | 1 | 1 Meqabyan ×1 |
| ወቦዓ | 1 | 1 Meqabyan ×1 |
| ወቦዓተ | 1 | 1 Meqabyan ×1 |
| ወተሐቀፎሙ | 1 | 1 Meqabyan ×1 |
| ወተሐየይኪ | 1 | 1 Meqabyan ×1 |
| ወተሐየይኪዮ | 1 | 1 Meqabyan ×1 |
| ወተሕየየ | 1 | 1 Meqabyan ×1 |
| ወተመሰሎ | 1 | 2 Meqabyan ×1 |
| ወተመይጥ | 1 | 2 Meqabyan ×1 |
| ወተማላዕካሁ | 1 | 3 Meqabyan ×1 |
| ወተማልዕዎሙ | 1 | 1 Meqabyan ×1 |
| ወተሠውዕ | 1 | 1 Meqabyan ×1 |
| ወተረሥዮ | 1 | 2 Meqabyan ×1 |
| ወተረስዮ | 1 | 2 Meqabyan ×1 |
| ወተሰናነ | 1 | 2 Meqabyan ×1 |
| ወተሰካተየ | 1 | 2 Meqabyan ×1 |
| ወተቈጥዓ | 1 | 2 Meqabyan ×1 |
| ወተበሊዖ | 1 | 1 Meqabyan ×1 |
| ወተኃልቁ | 1 | 1 Meqabyan ×1 |
| ወተኃድግ | 1 | 1 Meqabyan ×1 |
| ወተአጐለ | 1 | 2 Meqabyan ×1 |
| ወተዐፀረ | 1 | 1 Meqabyan ×1 |
| ወተዓበይክሙ | 1 | 3 Meqabyan ×1 |
| ወተዓነዩ | 1 | 2 Meqabyan ×1 |
| ወተዓነይ | 1 | 1 Meqabyan ×1 |
| ወተዓወርዎ | 1 | 1 Meqabyan ×1 |
| ወተዓጋልያነ | 1 | 1 Meqabyan ×1 |
| ወተዓጥን | 1 | 1 Meqabyan ×1 |
| ወተዕልፈተ | 1 | 1 Meqabyan ×1 |
| ወተግኀሠ | 1 | 1 Meqabyan ×1 |
| ወተጓህላውያን | 1 | 1 Meqabyan ×1 |
| ወተፈየትኮ | 1 | 3 Meqabyan ×1 |
| ወተፌሲ | 1 | 2 Meqabyan ×1 |
| ወቲስሐ | 1 | 3 Meqabyan ×1 |
| ወታሕዩ | 1 | 1 Meqabyan ×1 |
| ወታት | 1 | 1 Meqabyan ×1 |
| ወታኅሥር | 1 | 1 Meqabyan ×1 |
| ወታነውኅ | 1 | 1 Meqabyan ×1 |
| ወታከብር | 1 | 1 Meqabyan ×1 |
| ወታገብዓከ | 1 | 2 Meqabyan ×1 |
| ወታገዝፈ | 1 | 1 Meqabyan ×1 |
| ወታገዝፍ | 1 | 1 Meqabyan ×1 |
| ወታፂኑ | 1 | 1 Meqabyan ×1 |
| ወትምሐል | 1 | 3 Meqabyan ×1 |
| ወትርዓይ | 1 | 1 Meqabyan ×1 |
| ወትስህብ | 1 | 2 Meqabyan ×1 |
| ወትስሐት | 1 | 2 Meqabyan ×1 |
| ወትትማላዕ | 1 | 3 Meqabyan ×1 |
| ወትትኳነኑ | 1 | 2 Meqabyan ×1 |
| ወትትኳነን | 1 | 2 Meqabyan ×1 |
| ወትትዓሠዩ | 1 | 2 Meqabyan ×1 |
| ወትትጌሣሕ | 1 | 1 Meqabyan ×1 |
| ወትኢቃወም | 1 | 1 Meqabyan ×1 |
| ወትኬልሎ | 1 | 1 Meqabyan ×1 |
| ወትገምፁ | 1 | 1 Meqabyan ×1 |
| ወትጢይቆ | 1 | 1 Meqabyan ×1 |
| ወትጸርፉ | 1 | 1 Meqabyan ×1 |
| ወኀርመተ | 1 | 2 Meqabyan ×1 |
| ወኂራን | 1 | 1 Meqabyan ×1 |
| ወኅዲ | 1 | 1 Meqabyan ×1 |
| ወኆፃደተ | 1 | 2 Meqabyan ×1 |
| ወኊልቍ | 1 | 1 Meqabyan ×1 |
| ወነሳሕክሙ | 1 | 2 Meqabyan ×1 |
| ወነግሂ | 1 | 2 Meqabyan ×1 |
| ወነጸፈተ | 1 | 1 Meqabyan ×1 |
| ወነፋስኒነበረት | 1 | 1 Meqabyan ×1 |
| ወናጠፍዓ | 1 | 1 Meqabyan ×1 |
| ወናጠፍዕ | 1 | 1 Meqabyan ×1 |
| ወንሰተይ | 1 | 2 Meqabyan ×1 |
| ወንዒዎሙኒ | 1 | 1 Meqabyan ×1 |
| ወአህደር | 1 | 1 Meqabyan ×1 |
| ወአልዓለት | 1 | 1 Meqabyan ×1 |
| ወአልዓልከ | 1 | 2 Meqabyan ×1 |
| ወአመተርኅዉ | 1 | 3 Meqabyan ×1 |
| ወአማሌቃውያነ | 1 | 2 Meqabyan ×1 |
| ወአምለኪባዕዳነ | 1 | 1 Meqabyan ×1 |
| ወአሥረፅካ | 1 | 3 Meqabyan ×1 |
| ወአርማሂሆሙ | 1 | 1 Meqabyan ×1 |
| ወአርኩሱ | 1 | 2 Meqabyan ×1 |
| ወአስመረሰ | 1 | 3 Meqabyan ×1 |
| ወአስተርአይዎ | 1 | 2 Meqabyan ×1 |
| ወአስተጥዕም | 1 | 3 Meqabyan ×1 |
| ወአቀድሞሙ | 1 | 3 Meqabyan ×1 |
| ወአቤልሰ | 1 | 1 Meqabyan ×1 |
| ወአብጽንቲሆሙ | 1 | 1 Meqabyan ×1 |
| ወአትናውያን | 1 | 1 Meqabyan ×1 |
| ወአትክልቲሆሙ | 1 | 2 Meqabyan ×1 |
| ወአነውኅ | 1 | 1 Meqabyan ×1 |
| ወአነደ | 1 | 1 Meqabyan ×1 |
| ወአነግሦሙ | 1 | 1 Meqabyan ×1 |
| ወአነፂ | 1 | 2 Meqabyan ×1 |
| ወአንበሰ | 1 | 1 Meqabyan ×1 |
| ወአንብሮሙ | 1 | 3 Meqabyan ×1 |
| ወአንኃት | 1 | 1 Meqabyan ×1 |
| ወአንገሦሙ | 1 | 1 Meqabyan ×1 |
| ወአንፅዓ | 1 | 3 Meqabyan ×1 |
| ወአአመ | 1 | 2 Meqabyan ×1 |
| ወአከብሮሙ | 1 | 1 Meqabyan ×1 |
| ወአክኮኪ | 1 | 2 Meqabyan ×1 |
| ወአክይያ | 1 | 1 Meqabyan ×1 |
| ወአወዓይከነ | 1 | 1 Meqabyan ×1 |
| ወአዋልዲኦሙ | 1 | 1 Meqabyan ×1 |
| ወአውርሶሙ | 1 | 1 Meqabyan ×1 |
| ወአውከዮ | 1 | 1 Meqabyan ×1 |
| ወአውዒ | 1 | 1 Meqabyan ×1 |
| ወአውየው | 1 | 1 Meqabyan ×1 |
| ወአዕበየት | 1 | 1 Meqabyan ×1 |
| ወአዘዞሙኢ | 1 | 2 Meqabyan ×1 |
| ወአድኀንዎሙ | 1 | 1 Meqabyan ×1 |
| ወአድኃንክዎሙ | 1 | 1 Meqabyan ×1 |
| ወአጌያተ | 1 | 3 Meqabyan ×1 |
| ወአግኅሦሙ | 1 | 3 Meqabyan ×1 |
| ወአጠሊ | 1 | 2 Meqabyan ×1 |
| ወአጠዊ | 1 | 3 Meqabyan ×1 |
| ወአጥፍዓ | 1 | 1 Meqabyan ×1 |
| ወአፈልስክሙ | 1 | 1 Meqabyan ×1 |
| ወአፈዮ | 1 | 1 Meqabyan ×1 |
| ወአፍላጢስ | 1 | 1 Meqabyan ×1 |
| ወኢለከፉ | 1 | 1 Meqabyan ×1 |
| ወኢመነንከ | 1 | 2 Meqabyan ×1 |
| ወኢምዕዎሙ | 1 | 3 Meqabyan ×1 |
| ወኢረገምኮ | 1 | 2 Meqabyan ×1 |
| ወኢቀብኪ | 1 | 1 Meqabyan ×1 |
| ወኢበልዑሰ | 1 | 2 Meqabyan ×1 |
| ወኢተሰምዑ | 1 | 3 Meqabyan ×1 |
| ወኢተቀብዓት | 1 | 1 Meqabyan ×1 |
| ወኢተዓደውክሙ | 1 | 2 Meqabyan ×1 |
| ወኢተዓገሡ | 1 | 1 Meqabyan ×1 |
| ወኢታምል | 1 | 1 Meqabyan ×1 |
| ወኢታንጥዩ | 1 | 3 Meqabyan ×1 |
| ወኢታወርዱኒ | 1 | 1 Meqabyan ×1 |
| ወኢታዕበዩ | 1 | 1 Meqabyan ×1 |
| ወኢታዘከርክዎ | 1 | 1 Meqabyan ×1 |
| ወኢታጸምዑ | 1 | 1 Meqabyan ×1 |
| ወኢትሔሱ | 1 | 2 Meqabyan ×1 |
| ወኢትሠውዑኑ | 1 | 1 Meqabyan ×1 |
| ወኢትርሣ | 1 | 1 Meqabyan ×1 |
| ወኢትትሐሰብኪ | 1 | 2 Meqabyan ×1 |
| ወኢትትሐይ | 1 | 2 Meqabyan ×1 |
| ወኢትትገኃሡ | 1 | 3 Meqabyan ×1 |
| ወኢትእዘዝዎ | 1 | 1 Meqabyan ×1 |
| ወኢትወከሉ | 1 | 2 Meqabyan ×1 |
| ወኢትዓደወ | 1 | 2 Meqabyan ×1 |
| ወኢነሰምዕ | 1 | 2 Meqabyan ×1 |
| ወኢነግሩ | 1 | 1 Meqabyan ×1 |
| ወኢናከብሮሙ | 1 | 1 Meqabyan ×1 |
| ወኢአፅምቲሆሙ | 1 | 2 Meqabyan ×1 |
| ወኢክህሎሙ | 1 | 2 Meqabyan ×1 |
| ወኢወውዎሙ | 1 | 1 Meqabyan ×1 |
| ወኢዓአቀቡ | 1 | 1 Meqabyan ×1 |
| ወኢየኃድጎሙ | 1 | 3 Meqabyan ×1 |
| ወኢየኃፍሩ | 1 | 1 Meqabyan ×1 |
| ወኢየዓምጽዎሙ | 1 | 1 Meqabyan ×1 |
| ወኢየዓርዝዋ | 1 | 1 Meqabyan ×1 |
| ወኢያሠነይከ | 1 | 2 Meqabyan ×1 |
| ወኢያሠነይኪ | 1 | 1 Meqabyan ×1 |
| ወኢያርኃቆሙ | 1 | 3 Meqabyan ×1 |
| ወኢያስተተ | 1 | 2 Meqabyan ×1 |
| ወኢያስተፌሥሐ | 1 | 1 Meqabyan ×1 |
| ወኢያስቲፂንሶሙ | 1 | 1 Meqabyan ×1 |
| ወኢያስትት | 1 | 2 Meqabyan ×1 |
| ወኢያስትኡ | 1 | 1 Meqabyan ×1 |
| ወኢያኀጥዖሙ | 1 | 1 Meqabyan ×1 |
| ወኢያኅዘነ | 1 | 3 Meqabyan ×1 |
| ወኢያኅጐለ | 1 | 2 Meqabyan ×1 |
| ወኢያእመርኮ | 1 | 2 Meqabyan ×1 |
| ወኢያግብ | 1 | 2 Meqabyan ×1 |
| ወኢያግዕሩ | 1 | 2 Meqabyan ×1 |
| ወኢያጸግቡ | 1 | 1 Meqabyan ×1 |
| ወኢይምህሮን | 1 | 1 Meqabyan ×1 |
| ወኢይሠሃል | 1 | 2 Meqabyan ×1 |
| ወኢይሠሃሎን | 1 | 1 Meqabyan ×1 |
| ወኢይትኋለቍ | 1 | 1 Meqabyan ×1 |
| ወኢይትዓተቱ | 1 | 1 Meqabyan ×1 |
| ወኢይኪን | 1 | 3 Meqabyan ×1 |
| ወኢይገምፁ | 1 | 1 Meqabyan ×1 |
| ወኢይፍልጦ | 1 | 2 Meqabyan ×1 |
| ወኢፈቅደ | 1 | 2 Meqabyan ×1 |
| ወኤምሕርከ | 1 | 2 Meqabyan ×1 |
| ወኤዊዎን | 1 | 2 Meqabyan ×1 |
| ወእመላክትየ | 1 | 3 Meqabyan ×1 |
| ወእመዚ | 1 | 2 Meqabyan ×1 |
| ወእሙቱሰ | 1 | 1 Meqabyan ×1 |
| ወእሙንቱይንግሩ | 1 | 1 Meqabyan ×1 |
| ወእማህረከ | 1 | 1 Meqabyan ×1 |
| ወእማኅርክ | 1 | 1 Meqabyan ×1 |
| ወእማእዚ | 1 | 1 Meqabyan ×1 |
| ወእምታሰሕት | 1 | 2 Meqabyan ×1 |
| ወእምድሬሁሰ | 1 | 1 Meqabyan ×1 |
| ወእምግባር | 1 | 2 Meqabyan ×1 |
| ወእምጥፍዓ | 1 | 2 Meqabyan ×1 |
| ወእሰማዕ | 1 | 1 Meqabyan ×1 |
| ወእሰምዓከ | 1 | 3 Meqabyan ×1 |
| ወእትመየጠክሙ | 1 | 1 Meqabyan ×1 |
| ወእትቤከለኪ | 1 | 1 Meqabyan ×1 |
| ወእትትገኃሥ | 1 | 1 Meqabyan ×1 |
| ወእቶስሕ | 1 | 3 Meqabyan ×1 |
| ወእንተኒኢተስሕት | 1 | 1 Meqabyan ×1 |
| ወእንታክትኒ | 1 | 1 Meqabyan ×1 |
| ወእክዩም | 1 | 1 Meqabyan ×1 |
| ወእዕለተ | 1 | 2 Meqabyan ×1 |
| ወእፄውዉ | 1 | 1 Meqabyan ×1 |
| ወኦሙ | 1 | 1 Meqabyan ×1 |
| ወከዓዉ | 1 | 2 Meqabyan ×1 |
| ወኪልቅያ | 1 | 1 Meqabyan ×1 |
| ወኪሩበ | 1 | 2 Meqabyan ×1 |
| ወካህናቲሆሙ | 1 | 1 Meqabyan ×1 |
| ወክ | 1 | 2 Meqabyan ×1 |
| ወክሎሙ | 1 | 1 Meqabyan ×1 |
| ወክብሪት | 1 | 1 Meqabyan ×1 |
| ወክውሉ | 1 | 1 Meqabyan ×1 |
| ወኵነኒየ | 1 | 1 Meqabyan ×1 |
| ወኵነኔለእመ | 1 | 1 Meqabyan ×1 |
| ወኵነኔንሁ | 1 | 2 Meqabyan ×1 |
| ወኵኔኒ | 1 | 1 Meqabyan ×1 |
| ወኵዓትዋ | 1 | 2 Meqabyan ×1 |
| ወወሀአ | 1 | 1 Meqabyan ×1 |
| ወወራውረ | 1 | 1 Meqabyan ×1 |
| ወወዶዮ | 1 | 1 Meqabyan ×1 |
| ወወጻይዎሙ | 1 | 1 Meqabyan ×1 |
| ወዊኖ | 1 | 2 Meqabyan ×1 |
| ወውሰት | 1 | 2 Meqabyan ×1 |
| ወውአተ | 1 | 1 Meqabyan ×1 |
| ወውእቶሙሰ | 1 | 1 Meqabyan ×1 |
| ወውዋዒሆሙ | 1 | 1 Meqabyan ×1 |
| ወዓምፆ | 1 | 1 Meqabyan ×1 |
| ወዓሠረከ | 1 | 3 Meqabyan ×1 |
| ወዓሣዕነ | 1 | 2 Meqabyan ×1 |
| ወዓረዝኩክሙ | 1 | 1 Meqabyan ×1 |
| ወዓርኅቅ | 1 | 1 Meqabyan ×1 |
| ወዓሳፍ | 1 | 2 Meqabyan ×1 |
| ወዓቀቦሙ | 1 | 1 Meqabyan ×1 |
| ወዓበዩ | 1 | 1 Meqabyan ×1 |
| ወዓነሂ | 1 | 1 Meqabyan ×1 |
| ወዓአርገዎሙ | 1 | 1 Meqabyan ×1 |
| ወዓደወ | 1 | 1 Meqabyan ×1 |
| ወዓፀዊ | 1 | 1 Meqabyan ×1 |
| ወዕበይሰ | 1 | 1 Meqabyan ×1 |
| ወዕጠ | 1 | 1 Meqabyan ×1 |
| ወዕፀብጦሙ | 1 | 3 Meqabyan ×1 |
| ወዕፂያተ | 1 | 1 Meqabyan ×1 |
| ወዕፄይያተ | 1 | 1 Meqabyan ×1 |
| ወዘለምዑ | 1 | 1 Meqabyan ×1 |
| ወዘበዕልዕ | 1 | 3 Meqabyan ×1 |
| ወዘትሔሰዎ | 1 | 3 Meqabyan ×1 |
| ወዘኢያጸግበክሙ | 1 | 3 Meqabyan ×1 |
| ወዘኢይረብሐብክሙ | 1 | 3 Meqabyan ×1 |
| ወዘዘቅተ | 1 | 1 Meqabyan ×1 |
| ወዘፈኖሙ | 1 | 1 Meqabyan ×1 |
| ወዝልጉሳነ | 1 | 1 Meqabyan ×1 |
| ወየሃውት | 1 | 2 Meqabyan ×1 |
| ወየሐዑ | 1 | 1 Meqabyan ×1 |
| ወየሐደሱ | 1 | 3 Meqabyan ×1 |
| ወየዋሃ | 1 | 1 Meqabyan ×1 |
| ወየዓሥዮሙ | 1 | 2 Meqabyan ×1 |
| ወየዓክሉ | 1 | 2 Meqabyan ×1 |
| ወያለብሶሙ | 1 | 2 Meqabyan ×1 |
| ወያሐትተከ | 1 | 3 Meqabyan ×1 |
| ወያረሥዑከ | 1 | 3 Meqabyan ×1 |
| ወያረኩሱ | 1 | 1 Meqabyan ×1 |
| ወያሰቅቅዉ | 1 | 1 Meqabyan ×1 |
| ወያስተሐቆሩ | 1 | 2 Meqabyan ×1 |
| ወያስተርአዮሙ | 1 | 1 Meqabyan ×1 |
| ወያስተጥዕሙ | 1 | 1 Meqabyan ×1 |
| ወያስተፌሥሐ | 1 | 1 Meqabyan ×1 |
| ወያበልዕ | 1 | 3 Meqabyan ×1 |
| ወያቲክዘኒ | 1 | 2 Meqabyan ×1 |
| ወያነግፎ | 1 | 3 Meqabyan ×1 |
| ወያወፅ | 1 | 2 Meqabyan ×1 |
| ወያጊብሩ | 1 | 1 Meqabyan ×1 |
| ወያጌብሮሙ | 1 | 2 Meqabyan ×1 |
| ወያግዕር | 1 | 2 Meqabyan ×1 |
| ወያጸግቦሙ | 1 | 2 Meqabyan ×1 |
| ወያፈክሮሙ | 1 | 1 Meqabyan ×1 |
| ወይሁድ | 1 | 1 Meqabyan ×1 |
| ወይሆቦሙ | 1 | 2 Meqabyan ×1 |
| ወይሰተዩ | 1 | 1 Meqabyan ×1 |
| ወይሰእሎሙ | 1 | 2 Meqabyan ×1 |
| ወይሰክዮሙ | 1 | 3 Meqabyan ×1 |
| ወይብልዖሙ | 1 | 1 Meqabyan ×1 |
| ወይተነሣእ | 1 | 2 Meqabyan ×1 |
| ወይቴፈሥሑ | 1 | 1 Meqabyan ×1 |
| ወይትለዓክዎ | 1 | 1 Meqabyan ×1 |
| ወይትሊዓሉ | 1 | 1 Meqabyan ×1 |
| ወይትሊዓል | 1 | 2 Meqabyan ×1 |
| ወይትረ | 1 | 2 Meqabyan ×1 |
| ወይትቤቀለከ | 1 | 2 Meqabyan ×1 |
| ወይትቤቀላ | 1 | 1 Meqabyan ×1 |
| ወይትናኣገሮሙ | 1 | 1 Meqabyan ×1 |
| ወይትአመኖሙ | 1 | 2 Meqabyan ×1 |
| ወይትክዙ | 1 | 3 Meqabyan ×1 |
| ወይትኰከኑ | 1 | 1 Meqabyan ×1 |
| ወይትኳነኑ | 1 | 1 Meqabyan ×1 |
| ወይትዌ | 1 | 2 Meqabyan ×1 |
| ወይትዓገሡ | 1 | 1 Meqabyan ×1 |
| ወይኅሡ | 1 | 3 Meqabyan ×1 |
| ወይኋልቆሙ | 1 | 1 Meqabyan ×1 |
| ወይናዝዙ | 1 | 2 Meqabyan ×1 |
| ወይኖም | 1 | 1 Meqabyan ×1 |
| ወይከም | 1 | 1 Meqabyan ×1 |
| ወይከውሙ | 1 | 1 Meqabyan ×1 |
| ወይከውኑ1መንፈስ | 1 | 1 Meqabyan ×1 |
| ወይኰልርዕ | 1 | 1 Meqabyan ×1 |
| ወይውሰደ | 1 | 3 Meqabyan ×1 |
| ወይዒምፁ | 1 | 1 Meqabyan ×1 |
| ወይዓሥዮሙ | 1 | 1 Meqabyan ×1 |
| ወይዝርውዎ | 1 | 1 Meqabyan ×1 |
| ወይደመም | 1 | 1 Meqabyan ×1 |
| ወይጤየሩ | 1 | 1 Meqabyan ×1 |
| ወይጸልል | 1 | 1 Meqabyan ×1 |
| ወይጸይዎሙ | 1 | 1 Meqabyan ×1 |
| ወይፀውርዎሙውስተ | 1 | 1 Meqabyan ×1 |
| ወይፈርን | 1 | 1 Meqabyan ×1 |
| ወይፈቅሮሙ | 1 | 2 Meqabyan ×1 |
| ወይፈክሮሙ | 1 | 1 Meqabyan ×1 |
| ወይፈድፍዱ | 1 | 3 Meqabyan ×1 |
| ወደሚኒ | 1 | 1 Meqabyan ×1 |
| ወደምሮ | 1 | 3 Meqabyan ×1 |
| ወደባትራተ | 1 | 2 Meqabyan ×1 |
| ወደኅፅ | 1 | 1 Meqabyan ×1 |
| ወደደቂቀ | 1 | 1 Meqabyan ×1 |
| ወደጎነሂ | 1 | 1 Meqabyan ×1 |
| ወዱግና | 1 | 1 Meqabyan ×1 |
| ወዲማሶ | 1 | 1 Meqabyan ×1 |
| ወዲያብሎስሂ | 1 | 1 Meqabyan ×1 |
| ወድምመ | 1 | 1 Meqabyan ×1 |
| ወድሰ | 1 | 3 Meqabyan ×1 |
| ወገሃነውተ | 1 | 2 Meqabyan ×1 |
| ወገሠጹ | 1 | 1 Meqabyan ×1 |
| ወገሠፁ | 1 | 1 Meqabyan ×1 |
| ወገረምዎሙ | 1 | 1 Meqabyan ×1 |
| ወገዓረተ | 1 | 1 Meqabyan ×1 |
| ወግዩረ | 1 | 1 Meqabyan ×1 |
| ወጐየዩ | 1 | 1 Meqabyan ×1 |
| ወጐጻጕጻን | 1 | 2 Meqabyan ×1 |
| ወጠልማ | 1 | 1 Meqabyan ×1 |
| ወጠዖተ | 1 | 2 Meqabyan ×1 |
| ወጣዖቶን | 1 | 1 Meqabyan ×1 |
| ወጰርቱስ | 1 | 1 Meqabyan ×1 |
| ወጸለዮ | 1 | 1 Meqabyan ×1 |
| ወጸሐፍቲሆሙ | 1 | 1 Meqabyan ×1 |
| ወጸወውኩ | 1 | 1 Meqabyan ×1 |
| ወጺሩጻይዳንሰ | 1 | 2 Meqabyan ×1 |
| ወጻላእቶሙ | 1 | 1 Meqabyan ×1 |
| ወጻመ | 1 | 1 Meqabyan ×1 |
| ወጽልሑታ | 1 | 2 Meqabyan ×1 |
| ወጽልሕዋነ | 1 | 1 Meqabyan ×1 |
| ወጽባዕ | 1 | 1 Meqabyan ×1 |
| ወጽንንዐ | 1 | 1 Meqabyan ×1 |
| ወጽጋባተ | 1 | 3 Meqabyan ×1 |
| ወጽጡህ | 1 | 2 Meqabyan ×1 |
| ወጾራኅክሙ | 1 | 1 Meqabyan ×1 |
| ወጾርሑ | 1 | 1 Meqabyan ×1 |
| ወፀሐይሰ | 1 | 2 Meqabyan ×1 |
| ወፀውነ | 1 | 1 Meqabyan ×1 |
| ወፀዓቱ | 1 | 1 Meqabyan ×1 |
| ወፄወውሙ | 1 | 2 Meqabyan ×1 |
| ወፅወውዎሙ | 1 | 2 Meqabyan ×1 |
| ወፈታሑ | 1 | 2 Meqabyan ×1 |
| ወፊንቶስ | 1 | 1 Meqabyan ×1 |
| ወፋሕለ | 1 | 2 Meqabyan ×1 |
| ወፍ | 1 | 3 Meqabyan ×1 |
| ወፍሡሐን | 1 | 1 Meqabyan ×1 |
| ወፍሮሙ | 1 | 2 Meqabyan ×1 |
| ዊሆሙ | 1 | 3 Meqabyan ×1 |
| ዊት | 1 | 1 Meqabyan ×1 |
| ዊትኒ | 1 | 2 Meqabyan ×1 |
| ዊክሙ | 1 | 1 Meqabyan ×1 |
| ዋዕተ | 1 | 2 Meqabyan ×1 |
| ዌከፍ | 1 | 1 Meqabyan ×1 |
| ውልድክሙ | 1 | 3 Meqabyan ×1 |
| ውመንግሥተ | 1 | 1 Meqabyan ×1 |
| ውርሑቃነ | 1 | 1 Meqabyan ×1 |
| ውርዙታ | 1 | 1 Meqabyan ×1 |
| ውኅጠቶሙ | 1 | 2 Meqabyan ×1 |
| ውንሚጡ | 1 | 1 Meqabyan ×1 |
| ውአሰሰለ | 1 | 2 Meqabyan ×1 |
| ውአንተኒ | 1 | 2 Meqabyan ×1 |
| ውኢያብደርከ | 1 | 1 Meqabyan ×1 |
| ውእመሂ | 1 | 2 Meqabyan ×1 |
| ውእስቱ | 1 | 1 Meqabyan ×1 |
| ውእቲኪ | 1 | 1 Meqabyan ×1 |
| ውኵሎሙ | 1 | 1 Meqabyan ×1 |
| ውያን | 1 | 1 Meqabyan ×1 |
| ውዮዲትሃ | 1 | 3 Meqabyan ×1 |
| ውገፍትዖን | 1 | 1 Meqabyan ×1 |
| ውጌርጌሴዎን | 1 | 1 Meqabyan ×1 |
| ዓመዳ | 1 | 3 Meqabyan ×1 |
| ዓመዶ | 1 | 1 Meqabyan ×1 |
| ዓመፅኩኩ | 1 | 1 Meqabyan ×1 |
| ዓሠር | 1 | 2 Meqabyan ×1 |
| ዓሠርክሙ | 1 | 1 Meqabyan ×1 |
| ዓሠርዎሙ | 1 | 1 Meqabyan ×1 |
| ዓሠሮሙ | 1 | 2 Meqabyan ×1 |
| ዓሠነይከ | 1 | 2 Meqabyan ×1 |
| ዓሠነይኩ | 1 | 1 Meqabyan ×1 |
| ዓሠንዩ | 1 | 1 Meqabyan ×1 |
| ዓሰቦ | 1 | 1 Meqabyan ×1 |
| ዓሰቦሙ | 1 | 1 Meqabyan ×1 |
| ዓቀመ | 1 | 2 Meqabyan ×1 |
| ዓቍረ | 1 | 1 Meqabyan ×1 |
| ዓበዩ | 1 | 1 Meqabyan ×1 |
| ዓበይክሙ | 1 | 1 Meqabyan ×1 |
| ዓባኡ | 1 | 1 Meqabyan ×1 |
| ዓብቍሎ | 1 | 2 Meqabyan ×1 |
| ዓውደሙ | 1 | 1 Meqabyan ×1 |
| ዓውጹ | 1 | 2 Meqabyan ×1 |
| ዓዓርግ | 1 | 1 Meqabyan ×1 |
| ዓይኖ | 1 | 1 Meqabyan ×1 |
| ዓድግ | 1 | 1 Meqabyan ×1 |
| ዓፀርዎ | 1 | 1 Meqabyan ×1 |
| ዔሦሙ | 1 | 1 Meqabyan ×1 |
| ዔበይ | 1 | 1 Meqabyan ×1 |
| ዔገሎ | 1 | 1 Meqabyan ×1 |
| ዕልዉ | 1 | 1 Meqabyan ×1 |
| ዕሩቀኒሆሙ | 1 | 3 Meqabyan ×1 |
| ዕቅቡ | 1 | 1 Meqabyan ×1 |
| ዕቢራተ | 1 | 1 Meqabyan ×1 |
| ዕት | 1 | 1 Meqabyan ×1 |
| ዕዕዎ | 1 | 1 Meqabyan ×1 |
| ዕዮተ | 1 | 1 Meqabyan ×1 |
| ዕጐለተ | 1 | 1 Meqabyan ×1 |
| ዕጣኖሙ | 1 | 1 Meqabyan ×1 |
| ዖሙ | 1 | 2 Meqabyan ×1 |
| ዖድዎ | 1 | 1 Meqabyan ×1 |
| ዘመሐርዋ | 1 | 1 Meqabyan ×1 |
| ዘመርውል | 1 | 2 Meqabyan ×1 |
| ዘመንገነ | 1 | 1 Meqabyan ×1 |
| ዘማህርኩ | 1 | 2 Meqabyan ×1 |
| ዘሞዓ | 1 | 2 Meqabyan ×1 |
| ዘሠምረት | 1 | 1 Meqabyan ×1 |
| ዘሢመ | 1 | 2 Meqabyan ×1 |
| ዘራዕኮ | 1 | 1 Meqabyan ×1 |
| ዘሰርያ | 1 | 1 Meqabyan ×1 |
| ዘሰትየተ | 1 | 1 Meqabyan ×1 |
| ዘሰፅዓ | 1 | 1 Meqabyan ×1 |
| ዘቀዳሚኑ | 1 | 1 Meqabyan ×1 |
| ዘበሰ | 1 | 2 Meqabyan ×1 |
| ዘበጥዎሙ | 1 | 1 Meqabyan ×1 |
| ዘተመነዩ | 1 | 1 Meqabyan ×1 |
| ዘተነፍሐት | 1 | 2 Meqabyan ×1 |
| ዘተከልካ | 1 | 1 Meqabyan ×1 |
| ዘተካየድኪ | 1 | 1 Meqabyan ×1 |
| ዘተዓየሩ | 1 | 2 Meqabyan ×1 |
| ዘተዓደወት | 1 | 3 Meqabyan ×1 |
| ዘተዓደዎ | 1 | 1 Meqabyan ×1 |
| ዘተዓጸዎ | 1 | 1 Meqabyan ×1 |
| ዘታመከኒ | 1 | 3 Meqabyan ×1 |
| ዘታመክንዩ | 1 | 1 Meqabyan ×1 |
| ዘታስት | 1 | 2 Meqabyan ×1 |
| ዘትዓዕዋቀ | 1 | 2 Meqabyan ×1 |
| ዘችንገለ | 1 | 1 Meqabyan ×1 |
| ዘኂረውክሙ | 1 | 1 Meqabyan ×1 |
| ዘኃረዩ | 1 | 1 Meqabyan ×1 |
| ዘነሣአካሁ | 1 | 1 Meqabyan ×1 |
| ዘነከዮሙ | 1 | 1 Meqabyan ×1 |
| ዘንሜህረከ | 1 | 1 Meqabyan ×1 |
| ዘንተኬ | 1 | 3 Meqabyan ×1 |
| ዘንችበለ | 1 | 1 Meqabyan ×1 |
| ዘአሁብ | 1 | 1 Meqabyan ×1 |
| ዘአለሐቶሙ | 1 | 2 Meqabyan ×1 |
| ዘአመኅፀንዎሙ | 1 | 1 Meqabyan ×1 |
| ዘአማኅፀኖሙ | 1 | 2 Meqabyan ×1 |
| ዘአምላ | 1 | 1 Meqabyan ×1 |
| ዘአምዓዕኩ | 1 | 2 Meqabyan ×1 |
| ዘአሥቀይ | 1 | 3 Meqabyan ×1 |
| ዘአስሐትከ | 1 | 2 Meqabyan ×1 |
| ዘአኅጣዕክዎሙ | 1 | 1 Meqabyan ×1 |
| ዘአውጽ | 1 | 2 Meqabyan ×1 |
| ዘአዘዝክሙኒ | 1 | 2 Meqabyan ×1 |
| ዘአድኀንዎ | 1 | 2 Meqabyan ×1 |
| ዘአድኃ | 1 | 1 Meqabyan ×1 |
| ዘአድኃነክሙ | 1 | 1 Meqabyan ×1 |
| ዘአድኃኖሙ | 1 | 1 Meqabyan ×1 |
| ዘኢትቤቀለከ | 1 | 2 Meqabyan ×1 |
| ዘኢትጽሕፈ | 1 | 2 Meqabyan ×1 |
| ዘኢትፈጥሩ | 1 | 2 Meqabyan ×1 |
| ዘኢውኅጠቶ | 1 | 1 Meqabyan ×1 |
| ዘኢያሠነይክሙ | 1 | 1 Meqabyan ×1 |
| ዘኢይትበከል | 1 | 1 Meqabyan ×1 |
| ዘኢይትቤከል | 1 | 1 Meqabyan ×1 |
| ዘኢይእኅዘኪ | 1 | 1 Meqabyan ×1 |
| ዘኢይዝዝ | 1 | 1 Meqabyan ×1 |
| ዘእሴሲ | 1 | 1 Meqabyan ×1 |
| ዘእቅሥፍ | 1 | 1 Meqabyan ×1 |
| ዘእንቢሌየ | 1 | 1 Meqabyan ×1 |
| ዘእኳንን | 1 | 1 Meqabyan ×1 |
| ዘእኳንንኵሎ | 1 | 1 Meqabyan ×1 |
| ዘእፈዱ | 1 | 2 Meqabyan ×1 |
| ዘክሉይመልክ | 1 | 2 Meqabyan ×1 |
| ዘክሎ | 1 | 2 Meqabyan ×1 |
| ዘወሀበክ | 1 | 3 Meqabyan ×1 |
| ዘውኀጥዎ | 1 | 1 Meqabyan ×1 |
| ዘውኅጦሙ | 1 | 1 Meqabyan ×1 |
| ዘዓሠርቅ | 1 | 1 Meqabyan ×1 |
| ዘዓሠነየ | 1 | 2 Meqabyan ×1 |
| ዘዓቀብክዎሙ | 1 | 1 Meqabyan ×1 |
| ዘዓቀቦ | 1 | 1 Meqabyan ×1 |
| ዘዚአሀ | 1 | 1 Meqabyan ×1 |
| ዘዚእክሙ | 1 | 1 Meqabyan ×1 |
| ዘየዓክብ | 1 | 1 Meqabyan ×1 |
| ዘያሊቡ | 1 | 1 Meqabyan ×1 |
| ዘያሠቅያ | 1 | 2 Meqabyan ×1 |
| ዘያስተርአ | 1 | 1 Meqabyan ×1 |
| ዘያንጸባርቁ | 1 | 3 Meqabyan ×1 |
| ዘያከብረከ | 1 | 2 Meqabyan ×1 |
| ዘያከብሮሙ | 1 | 1 Meqabyan ×1 |
| ዘያዐርሁ | 1 | 3 Meqabyan ×1 |
| ዘያፈክሮ | 1 | 1 Meqabyan ×1 |
| ዘይሤወረከ | 1 | 1 Meqabyan ×1 |
| ዘይሥዕሮ | 1 | 1 Meqabyan ×1 |
| ዘይበቍዓክሙ | 1 | 2 Meqabyan ×1 |
| ዘይትመ | 1 | 2 Meqabyan ×1 |
| ዘይትቤቀሎን | 1 | 1 Meqabyan ×1 |
| ዘይትአመና | 1 | 2 Meqabyan ×1 |
| ዘይትፈከድ | 1 | 1 Meqabyan ×1 |
| ዘይኂይለ | 1 | 1 Meqabyan ×1 |
| ዘይከልዓኒ | 1 | 3 Meqabyan ×1 |
| ዘይወቅሶሙ | 1 | 2 Meqabyan ×1 |
| ዘይዞንም | 1 | 2 Meqabyan ×1 |
| ዘይገ | 1 | 2 Meqabyan ×1 |
| ዘይገብሩን | 1 | 2 Meqabyan ×1 |
| ዘይገፍዖሙ | 1 | 1 Meqabyan ×1 |
| ዘይጻረራ | 1 | 3 Meqabyan ×1 |
| ዘይጼጉ | 1 | 3 Meqabyan ×1 |
| ዘደኀሪ | 1 | 2 Meqabyan ×1 |
| ዘፈቅሮ | 1 | 1 Meqabyan ×1 |
| ዘፈኖሙ | 1 | 1 Meqabyan ×1 |
| ዘፈጠርክምዎሙ | 1 | 1 Meqabyan ×1 |
| ዘፍቀድከ | 1 | 2 Meqabyan ×1 |
| ዚአየውእቱ | 1 | 1 Meqabyan ×1 |
| ዚእግዚአብ | 1 | 1 Meqabyan ×1 |
| ዛዙ | 1 | 3 Meqabyan ×1 |
| ዝሙንቱ | 1 | 2 Meqabyan ×1 |
| ዝብ | 1 | 1 Meqabyan ×1 |
| ዝኢይነውም | 1 | 1 Meqabyan ×1 |
| ዝይትቃወም | 1 | 2 Meqabyan ×1 |
| የሃቦሙ | 1 | 2 Meqabyan ×1 |
| የሐንቅ | 1 | 1 Meqabyan ×1 |
| የብአክዩ | 1 | 1 Meqabyan ×1 |
| የኃልፉ | 1 | 1 Meqabyan ×1 |
| የኃሥረከ | 1 | 2 Meqabyan ×1 |
| የኃዝነኒ | 1 | 2 Meqabyan ×1 |
| የኃድገከ | 1 | 2 Meqabyan ×1 |
| የኃፍሩ | 1 | 1 Meqabyan ×1 |
| የዓምፁ | 1 | 1 Meqabyan ×1 |
| የዓሥዮሙ | 1 | 2 Meqabyan ×1 |
| የዓርሩ | 1 | 1 Meqabyan ×1 |
| የዓርርኑ | 1 | 1 Meqabyan ×1 |
| የዓቅዑ | 1 | 2 Meqabyan ×1 |
| የዓብዮሙ | 1 | 1 Meqabyan ×1 |
| የዓክቡ | 1 | 2 Meqabyan ×1 |
| የዓወይው | 1 | 1 Meqabyan ×1 |
| የዓጥቁ | 1 | 1 Meqabyan ×1 |
| የዓፅርዋ | 1 | 2 Meqabyan ×1 |
| ያለብሶሙ | 1 | 2 Meqabyan ×1 |
| ያለብዎ | 1 | 1 Meqabyan ×1 |
| ያመጽ | 1 | 1 Meqabyan ×1 |
| ያመጽአ | 1 | 1 Meqabyan ×1 |
| ያምጽእዎም | 1 | 2 Meqabyan ×1 |
| ያምጽኦሙ | 1 | 2 Meqabyan ×1 |
| ያርብህኒህየ | 1 | 1 Meqabyan ×1 |
| ያስተኃፍረከ | 1 | 3 Meqabyan ×1 |
| ያስተዋድድ | 1 | 3 Meqabyan ×1 |
| ያስተዓብድዎ | 1 | 1 Meqabyan ×1 |
| ያቀብዖሙ | 1 | 3 Meqabyan ×1 |
| ያበቍ | 1 | 2 Meqabyan ×1 |
| ያተ | 1 | 1 Meqabyan ×1 |
| ያተርፉ | 1 | 3 Meqabyan ×1 |
| ያተጋብዑ | 1 | 1 Meqabyan ×1 |
| ያቲሕቶሙ | 1 | 1 Meqabyan ×1 |
| ያኅልቆሙ | 1 | 2 Meqabyan ×1 |
| ያነሥ | 1 | 2 Meqabyan ×1 |
| ያነሥአከ | 1 | 2 Meqabyan ×1 |
| ያነቅሖሙ | 1 | 2 Meqabyan ×1 |
| ያነውኀ | 1 | 1 Meqabyan ×1 |
| ያነግሦሙ | 1 | 1 Meqabyan ×1 |
| ያወጽኦን | 1 | 1 Meqabyan ×1 |
| ያውሥኡክሙ | 1 | 1 Meqabyan ×1 |
| ያውርዶሙ | 1 | 1 Meqabyan ×1 |
| ያውያን | 1 | 2 Meqabyan ×1 |
| ያዓብያ | 1 | 1 Meqabyan ×1 |
| ያዓድዎሙ | 1 | 1 Meqabyan ×1 |
| ያዓፅዎን | 1 | 1 Meqabyan ×1 |
| ያዕክዩ | 1 | 1 Meqabyan ×1 |
| ያገኤብር | 1 | 1 Meqabyan ×1 |
| ያገዝፍ | 1 | 1 Meqabyan ×1 |
| ያጕይየ | 1 | 1 Meqabyan ×1 |
| ያጠብዎን | 1 | 2 Meqabyan ×1 |
| ያጸንሑከ | 1 | 3 Meqabyan ×1 |
| ያፈ | 1 | 3 Meqabyan ×1 |
| ያፈክሮሙ | 1 | 2 Meqabyan ×1 |
| ይሁቡሙ | 1 | 3 Meqabyan ×1 |
| ይሃረኒ | 1 | 1 Meqabyan ×1 |
| ይህክዋ | 1 | 1 Meqabyan ×1 |
| ይሔሰዉ | 1 | 1 Meqabyan ×1 |
| ይመከንዩ | 1 | 2 Meqabyan ×1 |
| ይሞቅሶሙ | 1 | 1 Meqabyan ×1 |
| ይሥዑ | 1 | 1 Meqabyan ×1 |
| ይረ | 1 | 1 Meqabyan ×1 |
| ይረእይዎሙ | 1 | 1 Meqabyan ×1 |
| ይሩፁምስሌሃ | 1 | 1 Meqabyan ×1 |
| ይርኁቁ | 1 | 2 Meqabyan ×1 |
| ይሰምይዎሙ | 1 | 1 Meqabyan ×1 |
| ይሰድዱ | 1 | 1 Meqabyan ×1 |
| ይሲስይዎ | 1 | 1 Meqabyan ×1 |
| ይሳለቅዎን | 1 | 3 Meqabyan ×1 |
| ይስሐቱ | 1 | 3 Meqabyan ×1 |
| ይስትይዋ | 1 | 2 Meqabyan ×1 |
| ይስዕሮ | 1 | 1 Meqabyan ×1 |
| ይቀበልዎሙ | 1 | 1 Meqabyan ×1 |
| ይበቍልኬ | 1 | 1 Meqabyan ×1 |
| ይበክያ | 1 | 1 Meqabyan ×1 |
| ይባልህዎሙ | 1 | 1 Meqabyan ×1 |
| ይባቡ | 1 | 3 Meqabyan ×1 |
| ይተመሐፀኖሙ | 1 | 1 Meqabyan ×1 |
| ይቲሐታ | 1 | 1 Meqabyan ×1 |
| ይቲሐት | 1 | 1 Meqabyan ×1 |
| ይትሃከሎሙ | 1 | 2 Meqabyan ×1 |
| ይትለዓኩ | 1 | 1 Meqabyan ×1 |
| ይትሊዓል | 1 | 1 Meqabyan ×1 |
| ይትመሐፀኖሙ | 1 | 2 Meqabyan ×1 |
| ይትመዓዓኒ | 1 | 2 Meqabyan ×1 |
| ይትማዕለይዎ | 1 | 1 Meqabyan ×1 |
| ይትማዕአይዎ | 1 | 1 Meqabyan ×1 |
| ይትሜጠዉክሙኒ | 1 | 3 Meqabyan ×1 |
| ይትረእዩ | 1 | 1 Meqabyan ×1 |
| ይትባላዕ | 1 | 1 Meqabyan ×1 |
| ይትቤቀሎን | 1 | 1 Meqabyan ×1 |
| ይትኃለቁ | 1 | 1 Meqabyan ×1 |
| ይትኃሠሣ | 1 | 1 Meqabyan ×1 |
| ይትአኃዝ | 1 | 1 Meqabyan ×1 |
| ይትከሉ | 1 | 3 Meqabyan ×1 |
| ይትኳነን | 1 | 2 Meqabyan ×1 |
| ይትኴነኖ | 1 | 1 Meqabyan ×1 |
| ይትወቀሱ | 1 | 3 Meqabyan ×1 |
| ይትዋቅስ | 1 | 1 Meqabyan ×1 |
| ይትዓተት | 1 | 1 Meqabyan ×1 |
| ይትዓደው | 1 | 1 Meqabyan ×1 |
| ይትዓፅዋ | 1 | 2 Meqabyan ×1 |
| ይትዔየሩ | 1 | 2 Meqabyan ×1 |
| ይትገኣሡ | 1 | 2 Meqabyan ×1 |
| ይትፈሥሑበመንግሥቱ | 1 | 1 Meqabyan ×1 |
| ይትፈጽሑ | 1 | 2 Meqabyan ×1 |
| ይትፌሥሐ | 1 | 3 Meqabyan ×1 |
| ይኀድግዎሙ | 1 | 1 Meqabyan ×1 |
| ይነቁዕ | 1 | 1 Meqabyan ×1 |
| ይነደድ | 1 | 2 Meqabyan ×1 |
| ይነጽሮሙ | 1 | 2 Meqabyan ×1 |
| ይእምኑ | 1 | 2 Meqabyan ×1 |
| ይከ | 1 | 2 Meqabyan ×1 |
| ይኳንነከ | 1 | 1 Meqabyan ×1 |
| ይዌህክዎሙ | 1 | 2 Meqabyan ×1 |
| ይውክልቶ | 1 | 1 Meqabyan ×1 |
| ይዓድዉ | 1 | 1 Meqabyan ×1 |
| ይዕሥሩኒ | 1 | 3 Meqabyan ×1 |
| ይዕቅቡ | 1 | 1 Meqabyan ×1 |
| ይዝቲ | 1 | 1 Meqabyan ×1 |
| ይድኃኑ | 1 | 2 Meqabyan ×1 |
| ይድኃን | 1 | 1 Meqabyan ×1 |
| ይጠሐሉ | 1 | 3 Meqabyan ×1 |
| ይጣዕጣዕ | 1 | 3 Meqabyan ×1 |
| ይጼልለክሙ | 1 | 1 Meqabyan ×1 |
| ይጾልዑኒ | 1 | 1 Meqabyan ×1 |
| ይፃረሩኪ | 1 | 1 Meqabyan ×1 |
| ይፈ | 1 | 1 Meqabyan ×1 |
| ይፈድዮሙ | 1 | 1 Meqabyan ×1 |
| ዮምበዕክሙ | 1 | 1 Meqabyan ×1 |
| ዮፍታሔ | 1 | 1 Meqabyan ×1 |
| ደሕፅ | 1 | 2 Meqabyan ×1 |
| ደብተብራ | 1 | 2 Meqabyan ×1 |
| ደኅፅ | 1 | 2 Meqabyan ×1 |
| ደንፃውያነ | 1 | 1 Meqabyan ×1 |
| ዱኒ | 1 | 3 Meqabyan ×1 |
| ዲቤሆሙእንዘ | 1 | 1 Meqabyan ×1 |
| ዳዊይ | 1 | 1 Meqabyan ×1 |
| ዳይን | 1 | 1 Meqabyan ×1 |
| ድሞፀ | 1 | 1 Meqabyan ×1 |
| ድዮሙ | 1 | 1 Meqabyan ×1 |
| ድፈቂቀ | 1 | 2 Meqabyan ×1 |
| ገሃሡ | 1 | 1 Meqabyan ×1 |
| ገልቡ | 1 | 1 Meqabyan ×1 |
| ገልዓድኒ | 1 | 1 Meqabyan ×1 |
| ገራዊሆሙ | 1 | 1 Meqabyan ×1 |
| ገብረእኩየ | 1 | 2 Meqabyan ×1 |
| ገብሩእኪት | 1 | 2 Meqabyan ×1 |
| ገብዓት | 1 | 1 Meqabyan ×1 |
| ገነታቲሁ | 1 | 1 Meqabyan ×1 |
| ገደገደ | 1 | 1 Meqabyan ×1 |
| ገዱሰ | 1 | 1 Meqabyan ×1 |
| ጊላቡሂ | 1 | 1 Meqabyan ×1 |
| ጊሚ | 1 | 2 Meqabyan ×1 |
| ጊጋዮሙ | 1 | 1 Meqabyan ×1 |
| ጋኒነ | 1 | 1 Meqabyan ×1 |
| ጌሠማ | 1 | 2 Meqabyan ×1 |
| ጌዴዎንሰ | 1 | 1 Meqabyan ×1 |
| ግሥት | 1 | 3 Meqabyan ×1 |
| ግባሮሙ | 1 | 1 Meqabyan ×1 |
| ግብሩን | 1 | 3 Meqabyan ×1 |
| ጕንዳ | 1 | 2 Meqabyan ×1 |
| ጠሮ | 1 | 3 Meqabyan ×1 |
| ጠሮሙ | 1 | 2 Meqabyan ×1 |
| ጠሰይክዎሙበመዓትየ | 1 | 1 Meqabyan ×1 |
| ጠዋዕያን | 1 | 1 Meqabyan ×1 |
| ጠይቀክሙ | 1 | 2 Meqabyan ×1 |
| ጣዕማ | 1 | 2 Meqabyan ×1 |
| ጣዖታቲሆሙ | 1 | 2 Meqabyan ×1 |
| ጣዖቶም | 1 | 1 Meqabyan ×1 |
| ጥልምያኮስ | 1 | 2 Meqabyan ×1 |
| ጥረታተ | 1 | 3 Meqabyan ×1 |
| ጥቆማ | 1 | 2 Meqabyan ×1 |
| ጥብጣቢ | 1 | 1 Meqabyan ×1 |
| ጥፍዓቶሙ | 1 | 2 Meqabyan ×1 |
| ጥፍዕክሙ | 1 | 3 Meqabyan ×1 |
| ጸዋጋነ | 1 | 1 Meqabyan ×1 |
| ጹሙኦ | 1 | 1 Meqabyan ×1 |
| ጺርጻይዳን | 1 | 1 Meqabyan ×1 |
| ጻሕራተ | 1 | 2 Meqabyan ×1 |
| ጻዕሙ | 1 | 1 Meqabyan ×1 |
| ጽሉት | 1 | 1 Meqabyan ×1 |
| ጽላዕከኒ | 1 | 3 Meqabyan ×1 |
| ጽልት | 1 | 1 Meqabyan ×1 |
| ጽድክ | 1 | 3 Meqabyan ×1 |
| ፀላዕያአ | 1 | 1 Meqabyan ×1 |
| ፀሮሙሰብላንዮስ | 1 | 1 Meqabyan ×1 |
| ፀባዖተ | 1 | 1 Meqabyan ×1 |
| ፀብዓ | 1 | 2 Meqabyan ×1 |
| ፀወኖ | 1 | 1 Meqabyan ×1 |
| ፀዋጋውብ | 1 | 1 Meqabyan ×1 |
| ፀውኖ | 1 | 1 Meqabyan ×1 |
| ፂዋኒ | 1 | 2 Meqabyan ×1 |
| ፃዖተ | 1 | 1 Meqabyan ×1 |
| ፅንሰተ | 1 | 2 Meqabyan ×1 |
| ፈቅደ | 1 | 1 Meqabyan ×1 |
| ፈታዕብዩ | 1 | 3 Meqabyan ×1 |
| ፈኃርኩኪ | 1 | 1 Meqabyan ×1 |
| ፈካደ | 1 | 1 Meqabyan ×1 |
| ፈየአምሩ | 1 | 1 Meqabyan ×1 |
| ፈደዮን | 1 | 1 Meqabyan ×1 |
| ፈጠሪከ | 1 | 2 Meqabyan ×1 |
| ፈጢሮ | 1 | 1 Meqabyan ×1 |
| ፈጣሪሀ | 1 | 1 Meqabyan ×1 |
| ፈጣራ | 1 | 1 Meqabyan ×1 |
| ፈጥን | 1 | 1 Meqabyan ×1 |
| ፋደ | 1 | 1 Meqabyan ×1 |
| ፌሥሑ | 1 | 2 Meqabyan ×1 |
| ፍሞቱ | 1 | 2 Meqabyan ×1 |
| ፍራ | 1 | 1 Meqabyan ×1 |
| ፍቃደ | 1 | 3 Meqabyan ×1 |
| ፍቅሮሙ | 1 | 1 Meqabyan ×1 |
| ፍቶሙ | 1 | 2 Meqabyan ×1 |
| ፍኖ | 1 | 2 Meqabyan ×1 |
| ፍዳሰ | 1 | 1 Meqabyan ×1 |
| ግ | 1 | 1 Meqabyan ×1 |
