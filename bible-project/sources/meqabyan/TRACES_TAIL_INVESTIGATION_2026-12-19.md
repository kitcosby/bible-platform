# TraCES-tail investigation — whole Meqabyan gloss layer (2026-12-19)

**STATUS — RULED + APPLIED 2026-12-19 (base variant).** Kit ruled
2026-12-19 09:58 PT: "Rule the TraCES class as recommended." The DEMOTE
disposition below was applied to all 153 (a)+(c1) rows / 370 tokens
(77,751 chars moved to evidence; 0 brief values changed); the 13 (b2)
rows were closed as not-dirt by record only; the 45 (c2)+(b1) HOLD rows
received no writes and await the separate recovery-dossier ruling —
**that ruling has since landed: Kit, 2026-12-19 13:05 PT, "Rule the
TraCES holds as recommended" — 44 of the 45 replaced per
`TRACES_HOLD_RECOVERY_DOSSIER_2026-12-19.md`, ወረርሁ held (Leslau CDG /
printed Dillmann), detector firing now 0; the investigation is fully
closed.** The
optional extension for the 14 `(ed.)`-only watch rows was separately
offered and **not chosen** — those rows were expressly left untouched.
Post-apply detector re-run: the (a)+(c1) population reads zero; only
the 5 (c2) holds still fire. Apply record: backup
`backups/bible_v2.db.bak-pre-traces-20261219175850`; see
`sources/meqabyan/GLOSS_LAYER_2026-12-14.md`, "TraCES-tail class
(whole layer)" follow-up of 2026-12-19.

READ-ONLY investigation; no DB writes. Authorized by Kit 2026-12-19 09:27 PT
("proceed with this investigation to try to clean up the gloss and our
lexicon"). Census snapshot read from the LIVE `bible_v2.db`
(`meqabyan_gloss`) at 2026-12-19T17:29–17:30Z, while the 5b apply was in
flight; the 5b form set is disjoint from every population below (overlap 0),
so the in-flight apply cannot move census membership — but any later apply
must still re-verify membership row-by-row under the standing hash-assert
pattern. Companion data: `traces_investigation_data.json` (full per-row
records), scripts `traces_investigate.py`, `traces_review.py`,
`traces_review2.py`, `traces_numbers.py`.

## 1. Detector — stated exactly

The detector is the one calibrated for the class-8 verify
(`verify_class8.py`, verbatim): split the gloss at the FIRST `||`; scan the
tail for six signals —

| Signal | Pattern |
|---|---|
| TraCES-tag | `\(TraCES\)` |
| bullet | `●` |
| ed-ref | `\(ed\.\)` |
| tr-ref | `\(tr\.\)` |
| line-ref | `\d+\s*l\.\s*\d+` |
| line-ref2 | `\bl\.\s*\d+` |

A row **fires** when its post-`||` tail carries the literal `(TraCES)` tag
or ≥ 2 distinct signals. This is the TraCES signature as distinct from
class 5's (`Ms.` / `fol.` / shelfmarks / `«»`): transliterated restatements,
modern French/German/Italian/English prose, edition/translation line
references, `●` bullets, the `(TraCES)` tag.

**Calibration reconciliation.** The class-8 dossier's side observation was
183 firing rows at all lengths before the class-8 apply. Live today:
**158 firing rows — exactly 183 − 25**, and **none of the 25 class-8-treated
rows re-fires** (their tails are in evidence now; the detector returns none
of them). The detector reproduces its calibration exactly on the whole
layer.

**Definition test** (for head classification, verbatim from the class-5
prep): a head passes when, stripped, it is ≥ 40 chars and carries ≥ 2
*definition words* — words remaining after removing Ethiopic-script runs,
digits, pointer words (`vid.`, `q.v.`, `sub`, `supra`, `col.`, `p.`, `et`,
`al.`, `for`…), transliteration-diacritic words, and apparatus labels
(`subst`, `part`, `verb`, `adj`, …), each ≥ 3 chars.

## 2. Census (live, excluding the 25 treated)

**158 rows fire the detector: 376 tokens; 93 forms touch book 93
(290 book-93 tokens).** Gloss-length distribution of the firing rows:

| Gloss length | Rows |
|---|---|
| 0–200 | 25 |
| 200–500 | 15 |
| 500–1,000 | 27 |
| 1,000–2,000 | 44 |
| 2,000–3,500 | 30 |
| 3,500–5,000 | 17 |
| > 5,000 | 0 |

Classification of the 158 (details in §3–§5):

| Class | Rows | Tokens | B93 forms / tokens |
|---|---|---|---|
| (a) clean demotion candidates | 122 | 242 | 64 / 166 |
| (c1) name entries, head identifies, test fails on length only | 31 | 128 | 27 / 121 |
| (c2) head lacks the identification — tail carries it | 5 | 6 | — / 3 |
| (b) multi-`\|\|` firing rows | 0 | 0 | — |

## 3. (a) Clean demotion candidates — 122 rows / 242 tokens

Every (a) row has exactly one `||`, a tail matching the TraCES signature,
and a head passing the definition test (heads run 44–4,260 chars, 5–276
definition words — full Dillmann articles: ነገር, ግብር, ካህን, ነፍስ, አቦ…). The
tails are TraCES supplement matter in the class-8 mould: transliterated
restatements with example sentences in French/Italian/German/English and
`(ed.)`/`(tr.)` line refs (e.g. ያከብር's 3,489-char tail; ዱግ's 3,350-char
tail; the ደብተራ text shared by 4 forms). 79 distinct texts underlie the
122 rows.

Sub-class **(a-xref)** — de-minimis cross-reference stubs, the T06 pattern
Kit already demoted with its group in class 8: 14 rows whose entire tail
is a TraCES cross-reference (≤ 79 chars): አይህ, አይኅ, ደዌ, ወደዌ (35–36 chars,
"ʾayḫ / dawe for … vid. … (TraCES)"), the ብእሲ family ለብእሲ, በብእሲ, ብእሲ,
ወብእሲ (39 chars), ወትዕዛዝየ, ደመና, ወክዒወ, and the መንግሥት compound
cross-refs ለሕዝቅያስ, መንግሥት, ወለሕዝቅያስ (79 chars, "(Leslau) … (TraCES)").
Same treatment; the cross-reference lands in evidence.

**Treatment (the class-5/8 precedent, exactly):** split at the single
`||`; gloss keeps the head; tail appended to the row's evidence as a dated
pure append under the class-5-style marker; `gloss_brief` recomputed via
the v1→v2→v3 chain. **Aggregate effect: 122 rows, 71,429 chars moved from
gloss fields to evidence, and 0 briefs change** (verified by running the
chain on every kept head — the chain first reproduced all 122 stored
briefs exactly; every tail sits beyond the v3 brief cut).

## 4. (c) False-positive risks — named, with reasoning

**(c1) Proper-name entries whose head identifies the name (31 rows /
128 tokens).** These fire the detector and fail the definition test only
on its ≥ 40-char prong: the head is a complete Dillmann name gloss —
"ኖኅ: Noah." (5 chars), "ወሴም: Sem.", "ደማስቆ: Damascus.", "ያዕቆብ: Jacobus
(Ptrr. Al. L).", "እስራኤል: (nonnumquam ፳ኤል፡ scriptum) Israël." (34 chars,
63 tokens — the heaviest single row in the class). The tail is a TraCES
spelling-variant list with `(ed.)` note/line refs — attestation apparatus,
not identification. Demotion is safe for exactly the (a) reason: the head
carries the whole definition the entry has; the tail is supplement matter
behind a single `||`. **Treatment: demote with (a).** Aggregate if ruled
with (a): 31 rows, 6,322 chars, 0 briefs change (chain-verified).

**(c2) The identification lives in the tail (5 rows / 6 tokens) — HOLD.**
Demoting these under the bare pattern would leave a gloss with no
definition at all — the 5b failure mode:
- **ቄፋዝ** (1 tok): head is only "κεφάζ Cant. 5,11" — a Greek form and a
  citation. The definition ("qefāz subst. feinstes Gold … finest gold see
  kefās, kefāz 425a") is in the tail.
- **አማሌቃውያን, ወአማሌቃውያን** (3 tok): head is only "adj. rel."; the tail
  identifies "ʿamāleqāwi n. pr. (ethnonym) Amalekite".
- **ሞዓባውያን** (1 tok): head "adj. rel."; tail identifies "Moabian".
- **ተአምሪሁ** (1 tok, borderline): head "n. peregr. sc. ἐκκλησία ecclesia
  Deg." is garbled but does contain the identification *ecclesia*; the
  tail restates it cleanly (ʾaqlesyā "church"). Named so the ruling is
  conscious: demotion leaves a garbled head standing alone.
Recommended disposition: hold all five for a 5b-style per-form recovery
(the identification is recoverable from the tail's own first line — a
small, exact fix, but a per-form ruling, not a mechanical split).

**(c3) (a)-tails carrying supplement-only senses — named, demotion still
safe.** A few (a) tails restate senses the Dillmann head does not carry:
ወየውሃት (tail opens "foolishness, silliness" against the head's *comitas,
lenitas*), እምሰኪን (tail defines *bābil*), ንስር (tail adds ንስር ቃና "horn,
trumpet"). Demotion does not delete these — they move to evidence intact,
the same trade Kit accepted in classes 5 and 8 — but the gloss field will
no longer display them. Named here so the ruling is taken with open eyes.

## 5. (b) TraCES matter that is NOT a post-`||` tail — 53 rows signal-bearing, 3 sub-patterns

No firing row has multiple `||` (count: 0), and no row carries signals in
its head before a `||` (count: 0). The non-tail population is the 53 rows
whose gloss contains TraCES signals but **no `||` at all**:

**(b1) Whole gloss is TraCES supplement text — 40 rows / 53 tokens.**
There is no Dillmann head and no split point; the gloss field is
supplement-voice throughout, in two flavours:
- *Name-variant entries* (~18 rows): ቡርከ, ወቶራት (both `(TraCES)`-tagged
  cross-ref stubs), ፈልሐ, አብያ, ወኬጤዎን, ጌላቡሄ, ጌላቡሔ, ማታትዩ, ምድያም, ወምድያም,
  ሴት, ለም, ናቡከደነፆር, ወፌሬዜዎን, ኖባ, ወኖባ, ነዌ, ዘምሉዕ — transliterated name +
  spelling variants + `(ed.)` refs, nothing else.
- *TraCES-format lexical entries* (~22 rows): በበአቶሙ (ʾato "mister"),
  ኢይበቍዓከ (kǝftur "uncircumcised"), የብአክዩ (mǝg "bandit(s)"), ወረርሁ
  (warara "invade, pillage"), በስመ, ወይትኃሠዩ (gǝbr "feast"), ተአቲቶ
  (makramiyā), the ታሕተ text ×4 (tāḥta "subject, subordinate", with
  TraCES's own "vid. ታሕት፡ B"), በኅብስተ, እምዘቦ, ዘቦ, ወኢዓቀብኪ (dabanā "royal
  tent"), ወብዕለ, ይፈኑ (ʾaškar "soldier"), ደምነ (blātennā), ስብሐቶሙ (ʾāzmač
  "commander, war-lord"), ወሰይጣንሰ (bitwaddad, 4,662 chars), and **በኃይሉ**
  (3,478 chars — already one of the 17 5b exclusions; its whole gloss is
  a TraCES entry on the žān/ḥaṣanā titles).
These rows carry real definitions — in TraCES's voice, not Dillmann's.
The split-demotion pattern has nothing to attach to. **Recommendation:
HOLD as a class for a 5b-style recovery dossier** (per-form: recover the
Dillmann entry for the stem where one exists in-house, else rule the
TraCES text as the gloss of record). Do not sweep into the demotion
ruling. Grade: the *diagnosis* is HIGH-confidence; the treatment is a
future per-form pass, not this ruling.

**(b2) False positives — genuine Dillmann citation style — 13 rows /
243 tokens. Close as not-dirt.** The only signal is line-ref2 (or
line-ref) firing on Dillmann's own page-and-line citations:
- the ኵሉ text ×7 forms (ለኵሉ, በኵሉ, እምኵሉ, ኵሉ, ኵሉሙ, ወኵሉ, ዘኵሉ — 235
  tokens): signal is "Kuf. p. 166, l. 12" inside a byte-genuine Dillmann
  article;
- the ምርኣተ text ×4 (ምርኣተ, ምርዓተ, ምርዓት, ወምርዓተ — 5 tokens): "Did.
  p. 49 l. 1" in Dillmann's prose discussion;
- ውሉድ (2 tok) and ያነሐሲ (1 tok): Dillmann entries whose citations use
  the same "p. … l. …" apparatus.
Dillmann cites editions by page and line as a matter of style; the
detector's line-ref signals cannot distinguish his "l." from TraCES's.
Named and excluded so no future threshold change sweeps them in.

**Watch list — sub-threshold tails (16 rows / 40 tokens), not in the
census.** Tails carrying exactly one signal type, below the firing
threshold. 14 are `(ed.)`-only proper-name variant tails — the same
species as (c1), one signal short (ዳዊት 10 tok, ለዳዊት 5, ፋርስ 6, ኢትዮጵያ
and ወኢትዮጵያ 2+2, ኤሎፍሊ 3, ወኤሎፍሊ 1, the ሰማርያ group ×4, ሆሤዕ, ባቢሎን,
ወመሣውረ). The other 2 — **አስተርአይዎሙ and ዘያረትዕ** — carry `(tr.)`-only
tails that are full definitions in Leslau's voice ("ʾastarʾaya manifest
(tr.), become visible, show oneself, reveal oneself…"): definition-
bearing, expressly NOT demotion candidates under any threshold change.

## 6. Overlap with today's earlier applies

Of the 158 firing rows, **39 were touched by another apply today** —
dirtmedium 23 (class-2 strips / class-3 backfills / class-4 annotations;
e.g. ዱግ, ካህን, እምሰኪን), brace 7 (e.g. ትትነሥኡ, ወአቦ), mechcleanup class-6
9 (e.g. እከለ, ደዌ, ዱግ), dirthigh 1 (ደብተብራ) — union 39 (sets overlap).
In every case the earlier fix edited the head or the annotation layer
and the TraCES tail survived untouched; the census above is live, so
membership already reflects those edits. **Zero overlap** with class 5's
511, class 8's 25, the 5b plan's 17, dirtbatch1's 12, and the class-10
lang-only set. None of the 25 treated rows re-enters the census (§1).

## 7. Recommended ruling shape for Kit

**One ruling, three dispositions** (plus one optional extension):

| Disposition | Rows | Tokens | Chars | Grade |
|---|---|---|---|---|
| **DEMOTE** — (a) + (c1), class-5/8 split pattern, tails to evidence, briefs recomputed (0 change) | 153 | 370 | 77,751 | HIGH |
| **HOLD** — (c2) + (b1), for a 5b-style per-form recovery dossier | 45 | 59 | — | diagnosis HIGH; treatment future |
| **CLOSE as not-dirt** — (b2) false positives, record only | 13 | 243 | — | HIGH |

Optional extension, separately tappable: demote the 14 `(ed.)`-only
name-variant watch rows (38 tokens) with the DEMOTE group — same species
as (c1), one signal below threshold — **with አስተርአይዎሙ and ዘያረትዕ
expressly excepted** (definition-bearing tails).

Nothing in this population is unclassifiable: every signal-bearing row
in the layer is in exactly one disposition above (158 firing + 53
no-pipe + 16 watch = 227 rows accounted for). The one honest limit: the
detector can only see tails with ≥ 2 signals or the `(TraCES)` tag —
a TraCES tail with a weaker signature would be invisible to it; the
watch list bounds that risk at the margin, and the (b2) finding cuts the
other way (the line-ref signals also fire on genuine Dillmann text, so
loosening the threshold buys false positives faster than coverage).

## Appendix — form lists

**DEMOTE (a), 122 rows / 79 distinct texts** (largest: the ነገር text ×6
forms — ነገር, ነገራተ, በዘሰምዓ, እምዘሰምዓ, ወንሰምዓ, ወኢይትበቀልኪ; the ደብተራ text
×4; ወእለት/ዕለት; ካህን; ነፍስ; ግብር; ዱግ; ያከብር) and **(c1), 31 rows / 18
distinct texts** — full machine lists with per-row head/tail records in
`traces_investigation_data.json` (`A` and `C` arrays). **HOLD (c2):** ቄፋዝ, አማሌቃውያን, ወአማሌቃውያን, ሞዓባውያን, ተአምሪሁ.
**HOLD (b1), 40:** ቡርከ, ፈልሐ, አብያ, የአምራኒ, ወኬጤዎን, ጌላቡሄ, ጌላቡሔ, ወቶራት,
ማታትዩ, ምድያም, ወምድያም, ሴት, ለም, በበአቶሙ, ናቡከደነፆር, ወፌሬዜዎን, ዘምሉዕ,
ኢይበቍዓከ, ኖባ, ወኖባ, የብአክዩ, ወረርሁ, በስመ, ወይትኃሠዩ, ተአቲቶ, ነዌ, በታሕተ,
ታሕተ, እምታሕተ, ዘታሕተ, በኅብስተ, እምዘቦ, ዘቦ, ወኢዓቀብኪ, ወብዕለ, ይፈኑ, ደምነ,
ስብሐቶሙ, በኃይሉ, ወሰይጣንሰ. **NOT-DIRT (b2), 13:** ለኵሉ, በኵሉ, እምኵሉ, ኵሉ,
ኵሉሙ, ወኵሉ, ዘኵሉ, ምርኣተ, ምርዓተ, ምርዓት, ወምርዓተ, ውሉድ, ያነሐሲ.
