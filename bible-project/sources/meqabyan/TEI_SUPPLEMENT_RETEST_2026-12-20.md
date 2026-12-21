# TEI↔CSV SUPPLEMENT MERGE AND RESIDUE RE-TEST — 2026-12-20

Round-4 follow-through, step 1 (Kit approved 2026-12-20 18:26 PT). Read-only
toward `bible_v2.db` — no DB writes this pass. Sources: the TraCES / Beta
maṣāḥǝft TEI 2.5 deposit (`gez-en-2.5.xar`, FDR DOI 10.25592/uhhfdm.130,
reused from `/tmp` where pass R4A left it; md5 re-verified here:
`055859d251573a9bf5a5a55810d7b000`, matching the deposit listing) against our
Dillmann CSV (`tables/dillmann/dillmann_entries.csv`, 13,731 rows).

**Headline verdict:** the supplement is built and the diff is real but small.
Of 609 residue forms, the TEI text genuinely touches four; it **decides 2
(2 tokens, both HIGH)**, confirms 1 settled gloss, and closes one lexicon
route with negative evidence. The honest yield matches R4A's own estimate
(10–30 forms) at its very bottom — and two of R4A's three named "truncation"
cases shrink on inspection (§3). The residue's door remains Leslau and the
manuscript witnesses, exactly as R4A concluded.

---

## 1. The supplement

`~/workspace/meqabyan-gloss-work/dillmann_supplement.db`, table `tei_entries`
(lemma_fidel, lemma_translit, entry_n, full_text, source):

- **12,556 rows** — one per TEI `<entry>` parsed from the 12,556 lemma files
  of the xar; **11,754 distinct lemmas** (homonyms share a lemma key; the one
  homonym the TEI keys separately, ቀልዐ I, is its own row).
- `entry_n` is mapped **by headword** to our CSV's entry numbers where the
  headword exists there (the TEI's own `@n` numbering is offset from the
  CSV's — e.g. ሰገል TEI n=3054 vs CSV n=3055 — so it was not copied across);
  NULL for TEI-only lemmas.
- `source` on every row: `TEI 2.5 (CC BY-SA-NC 4.0)` — the non-commercial
  term travels with anything derived, as with our DillmannData.
- Build script: `tei_build/build_supplement.py`; diff data:
  `tei_build/diff.json`, `tei_texts.json`, `csv_texts.json`.

## 2. The diff, both directions (reconciled)

| Measure | Count |
|---|---|
| TEI entries / distinct lemmas | 12,556 / 11,754 |
| CSV rows / distinct headwords | 13,731 / 12,832 |
| Matched headwords | 11,736 |
| **TEI-only lemmas** (form-keyed) | **18** |
| CSV-only headwords | 1,096 |
| Matched, TEI text longer by ≥50 chars (max-vs-max) | 325 |
| Matched, CSV text longer by ≥50 chars (max-vs-max) | 1,920 |

The 18 TEI-only lemmas: II ራኩብ, ህሶጱ, ህንሰት, ሐዚራን, ምልክት, ራቅማሰራ, ሾታል,
ብሕት፡ ወደድ, ትጥባብ, አቤተኁን, ኤጲስ, እንስት, ዌዘሮ, ደግዓ, ጅኵ, ጌዩር, ግምዣ, ጨዋ —
minor and late words; **none of them hosts a residue form or stem** (checked
exact and under the project's orthographic folds).

**Reconciliation with R4A's "257 TEI headwords absent from our CSV":** that
figure was computed over the TEI index's *titles*, which include
homonym-suffixed titles (ሐመወI, ሐመወII, ሐረረI … — 201 of the 323
title-level absences end in a homonym numeral), garbled titles (`test`,
markdown escapes), and spacing variants of titles whose entries our CSV
carries under the plain headword. At entry-form level the true figure is 18,
plus the one separately-keyed homonym (ቀልዐ I, §3). Likewise R4A's "17
matched entries truncated by ≥50 chars": at headword level 325 matched
entries have TEI text ≥50 chars longer — but sampling them (ወይን, ድልው, ጸብአ…)
shows the two extractions are siblings, not strangers: same content,
reordered apparatus, different punctuation. Length is not materiality. A
Fidel-content diff was also measured and rejected as a metric (extraction
tokenisation differs inside citations; it "differs" on 6,515 of 11,736
headwords). The materiality test that survived is §4's.

**CSV-fuller cases (recorded, nothing overwritten):** 1,920 matched headwords
where our CSV is the longer text — the later DillmannData state, as R4A
found (ሆሄ: TEI is an 18-char stub, CSV n2 carries 1,184 chars; ስሕተ: CSV
2,202 vs TEI 1,804). The supplement is a supplement, never a replacement.

## 3. R4A's three named truncation cases, re-examined

- **ቅኔ — REAL.** Our CSV splits the entry: n3516 'cantus modulatus' (138
  chars) + n3522 'servitus…' (733, ending mid-entry). The TEI carries one
  1,283-char entry, and the whole second sense-block is absent from both CSV
  rows (verified: no `dominatio`, `dominium`, `possessio`, or ቅንየት string
  anywhere in the CSV's ቅኔ text). Recovered text, from the supplement:
  > "ቅንየት፡ et ቅኔት፡ et n. act., subst. Pl. ቅንየታት፡ et ቅኔታት፡, **dominatio,
  > dominium: possessio** ቅንየትከ፡ ወምልክናከ፡ ኵሎ፡ τὸ πάντων σε δεσπόξειν
  > Sap. 12,16; ቅንየት፡ ወምልክና፡ F.N. 40 … vel actus subjiciendi:
  > subjugandi እስከ፡ ትቀንይዋ፡ ለሀገር፡ እስመ፡ ቀርበ፡ ቅንየታ፡ Jsp. p. 304.,
  > servitus δουλεία Esth. 7,4; Ex. 6,6; ቤተ፡ ቅንየት፡ Ex. 13,3…"
- **ዕፍረት — REAL but layer-irrelevant.** CSV n7437: 725 chars, cut at the
  Hermas citation; TEI: 1,064 chars. The recovered tail is a note on ልሳነ
  ዕፍረት as Paul's traditional epithet ('lingua profumata come Paolo'). No
  residue form parses onto ዕፍረት and no settled row cites n7437 — the
  recovery touches nothing in the layer. Recorded for the data record only.
- **ቀልዐ I — NOT a CSV loss (corrects R4A §3).** R4A compared the TEI's
  ቀልዐ I text against CSV n3216 — but n3216 is ቀልዐ **II**, which is a
  40-char stub in print itself ('inus. scil. קָלַע, funda projicere'). Our
  CSV carries ቀልዐ I under its own headword at **n3212 with 1,014 chars —
  fuller than the TEI's 718**. The 'reveal/uncover' text was in our data
  all along; the truncation was a wrong-homonym lookup. No residue form
  parses onto ቀልዐ in any case (no residue form contains ልዐ/ቀል), and no
  settled row cites n3212 or n3216.

## 4. Re-test method

A residue form was re-tested only if the supplement could actually change
its evidence: (a) its form or a conservatively stripped stem is **attested
in the TEI corpus but absent from the CSV corpus** (corpus-wide string test,
letters-only tokenisation — an earlier run of this test with the wordspace
፡ U+1361 inside the letter class produced 18 false hits, all dissolved on
inspection; the corrected test yields exactly one hit, አዕሩግ, which then
also dissolved — §5); (b) it is one of R4A's named substantive cases; or
(c) its recorded stem/target is a TEI-only lemma. Every candidate was then
derived by hand against its occurrences in `meqabyan_words`.

The set that survives: **ሠገላቲሆሙ, ወአናብርተ** (decided), **አዕሩግ, ትክላዕ**
(not decided). Plus the settled-row correction check (§6).

## 5. Re-test verdicts

### ሠገላቲሆሙ — DECIDED, HIGH (1 token)
2M 3:20 (book 94, ch. 3, v. 20), from `meqabyan_words`:
"ወይሥዕር ምሕራማቲሆሙ ወኵሉ ሠገላቲሆሙ ወኵሉ ጣዖታቲሆሙ ወኵሉ መዋጽሕቲሆሙ
ወምሥዋዒሆሙ እምነ ስቡሐኒሆሙ…" — a removal-list of cult objects: their veils,
all their —, all their idols, all their —, and their altars.
Supplement text (entry ሰገል; identical in CSV n3055):
> "ሰገል subst., **Pl. ሰገላት** (Lud. e Syn.) **divinatio, hariolatio,
> ominatio, augurium, astrologia, magia**, μαντεία Mich. 3,6; Jes. 16,6;
> Hez. 13,7…"
Derivation: ሰገላት is the attested plural of ሰገል 'divination, magic'; the
form is that plural (with the corpus's recorded ሠ/ሰ fold — the row already
stands at route `kit_ruling_variant`) + ሆሙ 'their'. The rival plural
ሰረገላት 'chariots' (CSV n2620, ሰረገላ) is excluded twice over: the form has
no ረ, and chariots do not belong in a list of veils, idols, and altars,
while divination gear belongs exactly there. **Candidate: 'their divination
gear'.** Honest note: the attestation stood in our CSV (n3055) all along —
earlier passes graded the ሰገል parse "unwitnessed" in error; the supplement
confirms rather than supplies the witness. HIGH = lexicon attestation for
the form itself (the plural) + proven suffix, occurrence-verified.

### ወአናብርተ — DECIDED, HIGH (1 token)
1M 27:12: "…ወአዲ ኵሎ እንስሳ ወአራዊተ ወዓሣተ ወአናብርተ ዘውስተ ባሕር" — a
creature catalogue ending "…and the fish, and the አናብርተ that are in the
sea." Supplement text (entry ዐንበር; identical in CSV n7191):
> "ዐንበር … subst., fem. **Pl. ዐናብርት** [عنبر], **bellua marina, cetus,
> balaena**, κῆτος Job 3,8; Job 26,12; Jon. 2,1… ዐናብርት፡ Gen. 1,21;
> Kuf. 2; Job 9,13; Hen. 60,7… (**In libris Mss. passim አናምርት፡ pro
> ዐናብርት፡ occurrit**)"
Derivation: the form is ወ- 'and' + the attested plural ዐናብርት with two
spelling steps, both witnessed: initial አ for ዐ — the entry itself records
manuscripts writing አና- for ዐና- in this very word (አናምርት pro ዐናብርት) —
and plural ending -ተ for -ት, the spelling the same verse uses in ዓሣተ
'fish' two words earlier. The sense fills the catalogue's great-sea-creature
slot (cf. the plural's own Gen 1:21 citation). **Candidate: 'and the
whales'.** HIGH = the plural is attested for the word itself, both spelling
steps are attested behaviours (one of them inside this entry), and the
occurrence admits no rival.

### አዕሩግ — NOT decided (1 token)
2M 10:22: "ወበከዩ ሕፃናት ወተኃፍሩ አዕሩግ ወኢመሐሩ ገጸ አረጋዊ ወዘሲበት" — the
children wept, አዕሩግ were ashamed, they did not pity the face of the elder
or the grey-haired. The strict corpus test flagged stem ዕሩግ as TEI-only;
inspection dissolves the flag: ዕሩግ is a CSV headword (n7044) whose text
the supplement merely repeats — "ዕሩግ part., in specie ascendens, oblatus
Lit. 160,2" (CSV: 'part. ascendens, in specie oblatus'). That lexeme — a
participle of ዐረገ 'ascend', 'offered up' — does not fit a plural subject
standing between 'children' and 'the elder'. A 'youths' reading would be
context-only inference with no lexeme behind it; under the discipline it
cannot be graded. **Still blocked; the supplement adds nothing.** Witness
unchanged: Leslau s.v. ዕሩግ/ዐረገ or a second manuscript reading.

### ትክላዕ — NOT decided; lexicon route now closed by print (1 token)
2M 14:30, the fig-tree simile: "…ወኢይትከሃል ከመ ትክላዕ ፍሬሃ ለአመ ሠምረ
እግዚአብሔር" — '…it cannot ትክላዕ its fruit when God wills'. The full ከልዐ
entry (both datasets) gives only 'exuere, detrahere — strip off
clothes/shoes/bonds', and ቀልዐ I (n3212, in our CSV all along) gives
'uncover/strip a covering' — neither yields 'bear (fruit)'. R4A's negative
conclusion stands and is now anchored in the complete texts of both
homonyms: **no Dillmann route decides this form.** Witness: Leslau CDG
s.v. ክልዐ/ቀልዐ, or a textual explanation (scribal form) from a Meqabyan
edition/manuscript.

## 6. Settled-but-suspect items (correction candidates)

- **ቅኔ (settled, 2 tokens, 'bondage, servitude', route kit_ruling)** — the
  recovered full entry **confirms** the gloss; no correction. Both
  occurrences are the entry's own cited collocations: 1M 14:19 ቤተ ቅኔ
  'house of bondage' (entry cites ቤተ፡ ቅኔ፡ Jer. 41:13; Mich. 6:4) and
  1M 14:23 ግብረ ቅኔ መሪር 'work of bitter bondage' (entry cites ቅኔ፡
  መሪር፡ from Enc.). The recovered 'dominatio/dominium/possessio' block
  belongs to the derivative ቅንየት/ቅኔት, which neither occurrence carries.
  The STEM_RESIDUE dossier had graded the homograph selection MEDIUM on
  the truncated text; the full entry raises the basis, the gloss stands.
- **ይትቀነይ (1) / ወይትቀነይ (1)** (entry_n 3522, 'he serves' / 'and he
  serves') — verb forms of ቀነየ; the recovered noun sense-block does not
  touch them. No correction.
- **ቀልዐ I / ዕፍረት** — no settled row cites n3212, n3216, or n7437, and no
  residue form parses onto either lemma. No candidates exist.

**Correction candidates requiring change: zero.** One confirmation (ቅኔ).

## 7. Honest decidability total

- Residue re-tested against the supplement: **4 forms / 4 tokens**.
- **Decided: 2 forms / 2 tokens, both HIGH** (ሠገላቲሆሙ 'their divination
  gear'; ወአናብርተ 'and the whales') — ready for the next apply pass under
  the standing HIGH blanket, with the derivations above as their evidence.
- Not decided: 2 (አዕሩግ — supplement identical to CSV, occurrence fit
  fails; ትክላዕ — print closes the lexicon route).
- Settled rows examined as correction candidates: 3 (ቅኔ + the ይትቀነይ
  pair) → 0 corrections, 1 confirmation.
- The other 605 residue forms are untouched by the TEI text: their s.v.
  entries are identical in both extractions, absent from both, or
  CSV-fuller. The supplement's real value is archival — it repairs the
  ቅኔ entry in our reference data and settles the Dillmann question
  permanently — not a residue unlock. As R4A put it: the door the residue
  waits behind is still Leslau, now joined by the manuscript witnesses
  R4C identified.

*Files: supplement `dillmann_supplement.db`; build/diff scripts and data in
`tei_build/` (build_supplement.py, extract_touched.py, extract_touched2.py,
diff.json, tei_texts.json, csv_texts.json, touched_packs*.json). No writes
to bible_v2.db were made.*
