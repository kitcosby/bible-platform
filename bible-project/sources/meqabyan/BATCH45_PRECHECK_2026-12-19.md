# Batch 45 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 44, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 45 is indices 225–239 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); batches 42–44 (indices 180–224) were presented and
ruled on 2026-12-19 and their combined apply is still pending, so
the live base has not moved. Verified in this pass by a light
read-only DB check (`bible_v2.db`, `mode=ro`; totals and the fifteen
batch-45 forms only — no full FK or quick_check re-run). **No skip
was needed**: indices 225–239 are all currently null-gloss in the
layer, so the batch is those fifteen in order — ትትኳነኑ, ትትኳነን,
ትትዒበይ, ትትዓሠይ, ትትጋነይ, ትኔስሕ, ትእም, ትኩሳን, ትክሀድ, ትክሃል, ትዌውዕ,
ትው, ትውርዱ, ትዕይርቱ, ትዝከር — all one-token forms, all route
`unresolved` with recorded target NULL. Live glossed totals verified
in this pass, read 2026-12-19: **4,889 forms / 13,801 tokens**
(null-gloss residue 4,387 forms / 8,493 tokens of 9,276 forms /
22,294 tokens in all; the FK baseline is the standing 176,042, not
re-run in this read-only pass). This dossier is held outside the
bible-project tree until presented, per the batch-38 precedent.

**Coordination — the two ends have met on this batch.** Every one of
the fifteen forms already carries a researched dossier in the tail
pace job's store (Lampy,
`/home/mcpgw/projects/meqabyan-study/residue_batches/batch_current.jsonl`,
tail batch 16, in progress at 55/120, last run 2026-12-19 01:09 PT).
Per the coordination rule for this batch, each tail dossier's
recommendation and grade is **adopted as the item's recommendation**
and cited as provenance (tail batch 16 throughout); nothing was
re-derived, and no tail dossier contradicts the lexicon evidence
visible in this pass — the entry texts were spot-verified against
`dillmann_entries.csv` for every adopted item (n6244, n6247, n7160,
n7081, n4821, n5457, n5967, n6556, n7294, n7645 all read as the tail
dossiers cite them). The tail's five unresolved forms are carried
here as HOLDs with the tail's stated missing evidence. Wikisource
draft corroboration was not sought in this pass: every adopted
recommendation rests on the tail's lexicon evidence, and that limit
is stated plainly.

Class-approval check (Kit, 2026-12-15): none of the fifteen falls in
a blanket-approved class as recorded, so none of them would settle
without Kit. All fifteen, plus their candidate stems, were searched
against the recorded class lists (`recorded_classes.json` R1/R2;
`classes_parsed.json` constructs / chainsA / chainsB) as form, stem
and target. One cascade candidate stands: **ወትትኳነኑ** (1 token) is
recorded at chainsB[449] / R2[340] with target ትትኳነኑ — item 1 of
this batch — so if item 1 settles, the recorded-target fixpoint
would compose ወ + the target's gloss for **+1 form / +1 token**. No
other batch-45 form is a recorded chain target, and no batch-45 form
is itself a recorded chain form. The ይሰግዱ chain was re-checked: it
still stands gloss-NULL (route `segmentation`, recorded target
ሰግዱ, at 1M 19:7), its standing rejection on person-marking
unchanged, and nothing in this batch touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Several tail recommendations carry slash wordings
that join synonyms or person-readings of a single sense ("you are
judged / condemned", "you can / are able", "remember / you
remember"); those are presented below as single renderings, with the
tail's wording quoted in each item so the adjustment is on the
record. No item in this batch genuinely carries dual meanings.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout. The tail grades were assigned under
the same discipline and are adopted unchanged.

Sources: the tail dossiers (above); Dillmann via
`tables/dillmann/dillmann_entries.csv` (entry numbers cited and
verified against the CSV headwords) and `dillmann_index.json`; the
corpus itself (`bible_v2.db`: `meqabyan_words` + `verses` +
`meqabyan_gloss`, read-only); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (spot-checked: ትዝከር in
LIT1819Maccab.xml, ትትኳነኑ in LIT5840SecondEthioMaccabees.xml, with
the grid's spelling); canon counts from `canon_forms.json` (`forms`
subdict, 82 canon files, 518,791 tokens) — all fifteen batch forms
are canon 0×, as the bulk run's hapax stretch would predict. Leslau
was not needed.

The batch's shape: eight HIGHs adopted from the tail (six of them
regular ተ-stem or subjunctive forms whose stems Dillmann himself
presents in the cited spellings), two MEDIUMs (a suffixed noun and a
metathesised subjunctive), and five HOLDs where the tail's passes
found no evidence that survives — including ትው, a bare two-letter
form in a naming clause. Item 7 (ትእም) is the batch's seam case: a
split-word head whose whole word stands intact earlier in its own
verse. The flag haul is the largest yet — twenty-seven forms, 46
tokens, of new wrong live glosses (headlined by ርእሰከ "your head",
10 tokens, wearing a denominative-verb entry, and ርእሱ "his head",
5 tokens, wearing ተስዕረ "to be dissolved"), plus seven forms, 10
tokens, already flagged in batch 44's dossier and re-listed here
because they stand in this batch's verses, plus two split fragments
wearing stray glosses whose proposed correction is clearing.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

### A. New flags — 27 forms, 46 tokens

Every row below was re-read from the live DB in this pass, and every
occurrence of each flagged form was checked in the corpus; all carry
non-null glosses, so any correction Kit orders **replaces** an
existing gloss and changes no totals. The sweep covered each item's
verse and its immediate neighbours (±1 verse); it did not range
further, and that bound is stated plainly. The mechanisms are the
standing ones: citation's-other-member matches (the wrong entry's
own citation contains the form in the right sense), wrong-entry
attachments on segmentation/fold/canon-stem briefs, and one
wrong-stem attachment (flag 18, the causative entry worn by a
reflexive form). The twenty-six numbered entries below cover
twenty-seven forms — entry 8 covers the two spellings of one form.

1. **ርእሰከ (10 tokens: 1M 4:21; 1M 13:14; 2M 2:6; 2M 6:23; 2M 16:1;
   3M 2:12; 3M 2:16; 3M 4:12; 3M 4:27; 3M 10:19, item 10's
   neighbouring verse) — "your head" wearing the denominative verb
   ርእሰ "to be chief".** Its live gloss (route `segmentation`,
   target ርእሰ, entry n2227) is the text of **ርእሰ** (n2227: "vel
   ረአሰ I,1 denom. caput vel principem esse, praeesse — to be or
   become head/chief"). The form is the noun **ርእስ** (n2230:
   "subst. caput") with the proven 2ms suffix, and all ten
   occurrences read the noun: "አልዓልከ ርእሰከ — you lifted up **your
   head**" (2M 2:6); "አዕበይከ ርእሰከ — you magnified **your head**"
   (1M 13:14; the same at 3M 2:12, 3M 4:12); "ወፀጕረ ርእሰከ — and the
   hair of **your head**" (2M 16:1); "ላዕለ ርእሰከ — upon **your
   head**" (3M 2:16); "ታግርር ርእሰከ ለጽድቅ — subdue **your head**
   to righteousness" (3M 10:19); the reflexive uses are the same
   lexeme ("በእንተ ርእሰከ — for **your own** sake", 1M 4:21; "ተፌሲ
   ርእሰከ — you magnified **yourself**", 2M 6:23; "ኢያትሐትከ ርእሰከ —
   you did not humble **yourself**", 3M 4:27). No being-chief stands
   in any of the ten clauses. Counter-gloss available: **"your
   head" (n2230)**. Removed gloss begins: "vel ረአሰ I,1 denom.
   [i.q. رَأَسَ] caput vel principem esse, praeesse…".
2. **ርእሱ (5 tokens: 1M 26:2; 1M 28:45; 2M 2:11; 2M 9:2, item 3's
   neighbouring verse; 2M 9:3) — "his head" wearing the entry for
   ተስዕረ "to be dissolved".** Its live gloss (route `fold_canon`,
   target ርዕሱ, entry n2989) is the text of **ተስዕረ** (n2989:
   "III,1 dissolvi, discindi: ይሰዐር ተዋስቦ (matrimonium)…"). The
   form is **ርእስ** (n2230) with the 3ms suffix, and all five
   occurrences read "his head": "ወደየ ሐመደ ዲበ ርእሱ — and he put
   ashes upon **his head**" (1M 28:45; the same at 2M 2:11);
   "ዘአግብኦ ዲበ ርእሱ ኃጢአተ ኵሉ ዓለም — who brought upon **his head**
   the sin of the whole world" (2M 9:2); "በአዕብዮ ርእሱ — by lifting
   up **his head**" (2M 9:3); "ርእሱ ለብእሲ ፍሬ ጽድቅ — a man's **head**
   is the fruit of righteousness" (1M 26:2). No dissolving stands
   in any of the five clauses. Counter-gloss available: **"his
   head" (n2230)**. Removed gloss begins: "III,1 dissolvi,
   discindi: ይሰዐር ተዋስቦ…".
3. **ወአልብክሙ (3 tokens: 2M 7:2; 3M 1:24; 3M 10:11, item 9's verse)
   — "and you (pl.) have no" wearing the entry for ጥራይ
   "possessor".** Its live gloss (route `dillmann_body`, entry
   n8829) is the text of **ጥራይ** (n8829: "adj. vel subst., Pl.
   ጥራያን possidens, possessor") — and that entry's own citation
   contains our form with Dillmann's own rendering: "ወአልብክሙ
   ጥራያኒሆሙ (v. ጥርያኒሆሙ) **nec habebitis** (eos) possidentes eos"
   (Hen. 14,6). The form is ወ + **አልቦ** (n5395: "non est, non
   habet") + the 2mpl suffix, and all three occurrences read "and
   you have no —": "ወአልብክሙ ሙፃዕ እምኔሃ እስከ ለዓለም — and you have
   **no exit** from it forever" (2M 7:2); "ወአልብክሙ ኑፃዕ እስከ
   ለዓለመ ዓለም — and you have **no escape** forever" (3M 1:24);
   "ወአልብክሙ ምክንያተ — and you have **no excuse**" (3M 10:11). No
   possessing stands in the form. Counter-gloss available: **"and
   you (pl.) have no" (n5395)**. Removed gloss begins: "adj. vel
   subst., Pl. ጥራያን possidens, possessor…".
4. **ዘተጽሕፈ (2 tokens: 1M 12:1; 3M 10:11, item 9's verse) — "which
   was written" wearing the noun entry መጽሐፍ "book".** Its live
   gloss (route `dillmann_body`, entry n9221) is the text of
   **መጽሐፍ** (n9221: "subst. scriptura… Pl. መጻሕፍት"). The form is
   ዘ + the III,1 passive of **ጸሐፈ** (n9214: "I,1 scribere"), and
   both occurrences read the verb: "ዝንቱኪ ኃሣርኪ… ዘተጽሕፈ በነቢይ —
   this is your disgrace… **which was written** by the prophet"
   (1M 12:1); "መጽሐፈ ዕዳከ ዘተጽሕፈ እምንዕስከ — the book of your debt
   **which was written** from your youth" (3M 10:11) — the noun
   itself stands beside our form in the second clause, glossed from
   its own entry. No book stands in the form. Counter-gloss
   available: **"which was written" (n9214)**. Removed gloss
   begins: "subst., m. et fem.; Pl. መጻሕፍት… scriptura…".
5. **ወሴት (2 tokens: 1M 10:1; 2M 21:24, item 12's verse) — "and
   Seth" wearing the entry for ፍሬ "fruit".** Its live gloss (route
   `dillmann_body`, entry n9919) is the text of **ፍሬ** (n9919:
   "subst. fructus…"). The form is ወ + **ሴት** (n11844: "set n. pr.
   (personal name) Seth"), and both occurrences stand in patriarch
   lists: "እምአዳም ወአቤል ወሴት ወኖኅ ወሴም ወአብርሃም — from Adam and
   Abel **and Seth** and Noah and Shem and Abraham" (1M 10:1);
   "እስመ እምአዳም ወሴት እሙንቱ — for from Adam **and Seth** are they"
   (2M 21:24). No fruit stands in either clause. Counter-gloss
   available: **"and Seth" (n11844)**. Removed gloss begins:
   "subst., plerumque m., (fem., ut Org. 4), Sing. et coll., Pl.
   ፍሬያት…".
6. **ማኅደርየ (2 tokens: 3M 1:12 ×2, item 7's neighbouring verse) —
   "my dwelling" wearing the entry for ሰይል "woe".** Its live gloss
   (route `dillmann_body`, entry n3003) is the text of **ሰይል**
   (n3003: "subst. et interj. malum magnum, malum lamentationis") —
   and that entry's own citation contains our form: "ስይልየ vel
   ሴልየ ዘርሕቀ **ማኅደርየ** οἴμοι ὅτι [μακρὰν ἡ κατοικία μου]"
   (Ps. 119,5 — "woe is me, that **my dwelling** is prolonged").
   The form is **ማኅደር** (n4665: "subst. habitatio vel sedes") with
   the 1s suffix, and the verse reads it twice the same way:
   "ወለእለ ርሰይክዎሙ ማኅደርየ አርእዮሙ ተአምርታተ — and to those who …
   **my dwelling**, he showed them signs…" and "እስመ ማኅደርየ
   እሙንቱ — for they are **my dwelling**" (3M 1:12). No woe stands
   in the form. Counter-gloss available: **"my dwelling" (n4665)**.
   Removed gloss begins: "subst. et interj. [vicina: ወይል, ወይሌ,
   አሌ] malum magnum, malum lamentationis…".
7. **ወአዋልዲሃ (2 tokens: 1M 12:10; 1M 12:21, item 11's verse) —
   "and her children" wearing the entry for ክልኤ "two".** Its live
   gloss (route `segmentation`, target አዋልዲሃ, entry n6015) is the
   text of **ክልኤ** (n6015: "subst. n. num. duo, duae — two"). The
   form is ወ + **አዋልድ**, the plural of ወልድ (n6436, under
   **ወለደ** n6430 "I,1 parĕre"), + the 3fs suffix, and both
   occurrences read the same: "ወትሠውዕ ደቂቃ ወአዋልዲሃ ለአጋንንት —
   and she sacrifices her little ones **and her children** to
   demons" (1M 12:10; the same clause at 1M 12:21). No twoness
   stands in the form. Counter-gloss available: **"and her
   children" (n6430) — MEDIUM, top of band** (the plural is
   body-attested under the ወልድ/ወለት entries, not itself a
   headword). Removed gloss begins: "subst. [c. terminatione
   Dualis formatum e ክልእ…] n. num. duo, duae…".
8. **ኢየዓቀብክን and ኢዓቀብክን (1 token each: both at 1M 12:40, items
   2/13's neighbouring verse) — "you (f.pl.) did not keep" wearing
   the entry for ደበና "royal tent".** Their live glosses (route
   `segmentation`, target ዓቀብ, entry n12771) are the text of
   **ደበና** (n12771: "dabanā, subst. royal tent") — that entry's
   citation contains the segment ዓቀብ in its other sense ("ወረደ
   እምነ ዓቀብ መንገለ መትሕት — the king descended from the slope").
   The forms are ኢ + the imperfect of **ዐቀበ** (n7105: "I,1
   custodire — to guard, keep") + the 2fpl suffix, written with and
   without the glide, and the verse reads them as a pair: "እለ
   ኢየዓቀብክን ቃልየ ወትዕዛዝየ… እስመ ኢዓቀብክን ቃልየ ወትእዛዝየ — who **did
   not keep** my word and my commandment… for **you did not keep**
   my word and my commandment" (1M 12:40). No tent and no slope
   stand in either clause. Counter-gloss available: **"you (f.pl.)
   did not keep" (n7105)** for both rows. Removed gloss begins:
   "dabanā, ድበና dǝbanā, ደበነ dabana subst. royal tent 774b…".
9. **እምቀትለ (1 token: 1M 14:18, item 14's verse) — "than killing"
   wearing the entry for ተንተነ "to totter".** Its live gloss (route
   `dillmann_body`, entry n4316) is the text of **ተንተነ** (n4316:
   "quadril. I vacillare, nutare, labare, titubare"). The form is
   እም + **ቀትለ**, the construct infinitive of **ቀተለ** (n3450:
   "I,1 occidere, interficere"), standing in item 14's comparison:
   "የዓቢ ትዕይርቱ ለእግዚአብሔር እምቀትለ ርእሶሙ — God's reproach against
   them is greater **than killing** themselves". No tottering
   stands in the clause. Counter-gloss available: **"than killing"
   (n3450) — MEDIUM, top of band** (compositional: the preposition
   + construct infinitive). Removed gloss begins: "quadril. I
   [cfr. تَلْتَلَ et تَرْتَرَ commovit, agitavit…] vacillare…".
10. **ወእምቀትለ (1 token: 1M 14:18, item 14's verse) — "and than
    killing" wearing the same ተንተነ entry.** Its live gloss (route
    `dillmann_body`, target ተንተነ, entry n4316) is the same text as
    flag 9's. The form is flag 9's with ወ prefixed, in the same
    comparison: "ወእምቀትለ አዝማዲሆሙ ወአበዊሆሙ — **and than killing**
    their kin and their fathers". Counter-gloss available: **"and
    than killing" (n3450) — MEDIUM, top of band**, as flag 9.
    Removed gloss begins as flag 9's.
11. **ልብክን (1 token: 1M 12:38, items 2/13's neighbouring verse) —
    "your (f.pl.) heart" wearing the entry for በሊኅ "sharp".** Its
    live gloss (route `dillmann_body`, target በሊኅ, entry n3786) is
    the text of **በሊኅ** (n3786: "adj. acutus — sharp") — and that
    entry's own citation contains our form: "በበሊኅ ዐይነ **ልብክን**
    ትነጽራ — with the sharp eye of **your heart** you look"
    (Cyr. ad Reg. 27). The form is **ልብ** (n289: "subst. cor —
    heart") + the 2fpl suffix: "ኦ ሰዶም ወገሞራ እለ አልብክንፈርሃ
    እግዚአብሔር ውስተ ልብክን — O Sodom and Gomorrah, you in whose …
    God is in **your heart**" (1M 12:38). No sharpness stands in
    the form. Counter-gloss available: **"your (f.pl.) heart"
    (n289)**. Removed gloss begins: "adj., Pl. c. በላኅት, m. በሊኃን,
    fem. በሊኃት acutus…".
12. **ወበንፍሐተ (1 token: 2M 14:34, item 6's neighbouring verse) —
    "and at the blowing of" wearing the entry for ተሰፍየ "to sew
    oneself".** Its live gloss (route `segmentation`, target
    ንፍሐተ, entry n3154) is the text of **ተሰፍየ** (n3154: "III,1
    sui, consui, contexi") — and that entry's own citation contains
    our stem in this very collocation: "በዳግም **ንፍሐተ ቀርን**
    ይሰፈያ አዕፅምት ምስለ ሥጋ — at the second **blowing of the
    trumpet**, bones are sewn together with flesh" (Lit. Jac.
    Sar.). The form is ወ + በ + **ንፍሐተ**, the verbal noun of
    ነፍሐ "to blow" (cf. ነፍኀ n5347), and the verse is the same
    resurrection scene: "ወበንፍሐተ ከርን ይትነሥኡ ሙታን — **and at the
    blowing of** the trumpet, the dead will rise" (2M 14:34). No
    sewing stands in the form. Counter-gloss available: **"and at
    the blowing of" (verbal noun as cited in n3154; root n5347) —
    MEDIUM**. Removed gloss: the whole ተሰፍየ text, which is its
    entry's citation line only.
13. **እምሠናያት (1 token: 2M 14:27, item 4's verse) — "from the good
    things" wearing the entry for ተዐርቀ "to strip oneself".** Its
    live gloss (route `dillmann_body`, entry n6991) is the text of
    **ተዐርቀ** (n6991: "III,1 se nudare, vestes exuere") — and that
    entry's own citation contains our form in our sense: "ተዐርቁ
    **እምሠናያት** ዘተውህቦሙ — they were stripped **of the good
    things** that had been given them" (Chrys. ho. 22). The form is
    እም + **ሠናያት**, the plural of **ሠናይ** (n1876, whose entry
    presents the plural: "ሠናያት śannāyāt good things, good
    works"), and item 4's verse reads: "የዓሥዮሙ እምሠናያት ዘአስተደለወ
    ለእለ ይፈቅርዎ — he will repay them **from the good things**
    which he prepared for those who love him". No stripping stands
    in the form. Counter-gloss available: **"from the good things"
    (n1876)**. Removed gloss begins: "et ተዐረቀ (Gen. 9,21 FH) III,1
    se nudare, vestes exuere…".
14. **ይግበረ (1 token: 1M 5:33, item 5's verse) — "be done" wearing
    the entry for ጌና "Christmas feast".** Its live gloss (route
    `segmentation`, target ግበረ, entry n8481) is the text of
    **ጌና** (n8481: "n. peregr. i.e. γέννα, nativitas Christi") —
    that entry's citation contains ግበረ as a noun ("ኢይግበሩ ግበረ
    በዕለተ ጌና — they do not make a feast on the day of Gena"). The
    form here is the subjunctive passive of **ገብረ** (n8420: "I,1
    facere"), in the petition frame: "ከመ ይግበረ ፈቃደከ — that your
    will **be done**" (1M 5:33). No feast stands in the clause.
    Counter-gloss available: **"be done" (n8420) — MEDIUM, top of
    band** (the lexeme is a headword and the frame fixes the sense;
    the exact string's canon standing was not separately verified).
    Removed gloss begins: "n. peregr. i.e. γέννα, nativitas
    Christi, deinde parasceue festi natalitii (Weihnacht)…".
15. **ተሐዩ (1 token: 1M 5:32, item 5's neighbouring verse) — "you
    live" wearing the entry for ሥርዐት "order".** Its live gloss
    (route `dillmann_body`, entry n1803) is the text of **ሥርዐት**
    (n1803: "n. act. et subst. dispositio, ordinatio, ordo,
    classis"). The form is ተ + the imperfect stem of **ሐይወ**
    (n940: "I,1 vivere; Imperf. የሐዩ"), in the parallel pair:
    "እመሂ እንዘ ትቅሥፍ ወእመሂ እንዘ ተሐዩ — whether while you … or
    while **you live**" (1M 5:32). The same stem with ወ prefixed
    was settled as "and you live" (n940) in batch 40. No ordering
    stands in the clause. Counter-gloss available: **"you live"
    (n940)**. Removed gloss begins: "n. act. et subst., m. et fem.,
    Pl. ሥርዐታት dispositio, ordinatio, ordo, classis…".
16. **ኃጣውአ (1 token: 3M 10:11, item 9's verse) — "sins" wearing
    the entry for አስተስረየ "to expiate".** Its live gloss (route
    `dillmann_body`, entry n2606) is the text of **አስተስረየ**
    (n2606: "IV,1 veniam dare peccati, expiare") — and that text
    itself uses our form as the object: "ካህን ዘያስተሰሪ **ኃጣውአ**
    ሕዝብ — the priest who expiates the people's **sins**"
    (M.M. f. 33). The form is the plural of ኃጢአት, standing as the
    thing repaid: "ትትፈደይ ኵሎ ዘገበርከ ኃጣውአ — you will be repaid
    for all that you did, **sins**" (3M 10:11). No expiating stands
    in the form. Counter-gloss available: **"sins" — MEDIUM, top of
    band** (the ኃጢአት headword row was not sighted in the CSV in
    this pass; the counter rests on the wrong entry's own citation
    usage and on batch 44's parallel correction ኃጢአቶሙ "their
    sins", graded the same). Removed gloss begins: "IV,1 veniam
    dare peccati, expiare, c. ለ ejus, cui condonatio petitur…".
17. **ወለዘርዖሙ (1 token: 1M 14:19, item 14's neighbouring verse) —
    "and to their seed" wearing the entry for አውከፈ "to receive in
    the hand".** Its live gloss (route `fold_canon`, target
    ወለዘርኦሙ, entry n6697) is the text of **አውከፈ** (n6697: "II,1
    excipere (manu) aliquid") — and that entry's own citation
    contains our form: "አውከፉ አይሁድ ላዕሌሆሙ **ወለዘርኦሙ** ከመ
    ኢይፍልሱ — the Jews undertook, for themselves **and for their
    seed**, not to transgress" (Esth. 9,27). The form is ወ + ለ +
    **ዘርዖሙ** (**ዘርእ** n7550: "subst. semen") + suffix, in Moses'
    promise: "ከመ የሀቦሙ ሎሙ ወለዘርዖሙ እምድኅሬሆሙ — that he would
    give them to them **and to their seed** after them". No
    receiving-in-the-hand stands in the form. Counter-gloss
    available: **"and to their seed" (n7550)**. Removed gloss
    begins: "II,1 excipere (manu) aliquid: አውከፈት አንብዐ ወለታ…".
18. **ወታቀውም (1 token: 3M 10:12, item 9's neighbouring verse) —
    "and you will stand" wearing the causative entry አቀመ "to make
    stand".** Its live gloss (route `segmentation`, target
    ታቀውም, entry n3544) is the text of **አቀመ** (n3544: "II,1
    stare facere, sistere, erigere, statuere"). The form carries
    the ተ- prefix of the III,1 stem — **ተቀውመ** (n3545: "III,1
    poni, constitui") — which the causative's imperfect (ያቀውም,
    no ተ-) cannot produce, and the clause is forensic: "ወታቀውም
    ከመ ጽድቅ በቅድሜከ ለሐሰት ቃልከ — **and you will stand** as
    righteous before him, for the false word you spoke"
    (3M 10:12). No making-stand stands in the form. Counter-gloss
    available: **"and you will stand" (n3545) — MEDIUM** (the stem
    assignment is demonstrable; n3545's presented senses are thin,
    and the forensic "stand" reading rests on them plus the
    clause). Removed gloss begins: "rarius አቆመ II,1, Imperf.
    ያቀውም, Subj. ያቅም stare facere, sistere…".
19. **እምንዕስከ (1 token: 3M 10:11, item 9's verse) — "from your
    youth" wearing the entry for ፈድፋድ "excess".** Its live gloss
    (route `fold_canon`, target እምንእስከ, entry n10083) is the text
    of **ፈድፋድ** (n10083: "subst. pars excedens vel redundans") —
    that entry's own text cites the phrase in our sense from the
    other side: "ፈድፋደ ጥበቢከ **እምንእስከ** — the excess of your
    wisdom **from your youth**" (Sir. 47,14). The form is እም +
    **ንእስ** (n5002: "subst. infantia, pueritia, adolescentia,
    juventus", whose entry presents እምንእሱ / እምንእሶሙ) + the 2ms
    suffix, ours writing ዕ for እ: "መጽሐፈ ዕዳከ ዘተጽሕፈ እምንዕስከ እስከ
    አሜሃ — the book of your debt, written **from your youth** until
    then". No excess stands in the form. Counter-gloss available:
    **"from your youth" (n5002) — MEDIUM, top of band** (the
    ዕ/እ spelling step is stated). Removed gloss begins: "subst.,
    m. et. fem., Pl. ፈድፋዳት pars excedens vel redundans…".
20. **ፈጠርነ (1 token: 2M 21:25, item 12's neighbouring verse) —
    "he created us" wearing the entry for ምልክና "dominion".** Its
    live gloss (route `dillmann_body`, target ምልክና, entry n1106)
    is the text of **ምልክና** (n1106: "subst. dominium,
    mancipium"). The form is **ፈጠረ** (n10098: "I,1 creare,
    formare") + the 1pl object suffix: "ወበአምሳሊሁ ፈጠርነ — and in
    his likeness **he created us**" (2M 21:25), between "we are the
    seed of Adam" and "that we may do good". No dominion stands in
    the clause. Counter-gloss available: **"he created us"
    (n10098)**. Removed gloss begins: "subst. dominium, mancipium:
    ይጸንዕ ምልክናሁ እምድኅረ ፴ ዓመት…".
21. **ዘኢያእመረ (1 token: 1M 5:18, item 8's neighbouring verse) —
    "who does not know" wearing the entry for ጸበረ "to knead".**
    Its live gloss (route `dillmann_body`, entry n9304) is the text
    of **ጸበረ** (n9304: "I,1 subigere lutum — to knead clay") — and
    that entry's own citation contains our exact string: "አልቦ
    ዘይጸብር ጽቡረ **ዘኢያእመረ** አባስ — there is no one who kneads a
    lump **who does not know** the abbot" (Reg. Pach.). The form is
    ዘ + ኢ + the imperfect of **አእመረ** (n5446: "II,1 cognoscere,
    nosse, scire"), and our clause reads: "ወአልቦ ዘይከውን ዘኢያእመረ
    እግዚአብሔር — and there is no one **who does not know** God"
    (1M 5:18). No kneading stands in the form. Counter-gloss
    available: **"who does not know" (n5446)**. Removed gloss
    begins: "etiam ፀበረ I,1 [صبر et צבר potestatem ligandi…]
    subigere lutum…".
22. **ኅብረ (1 token: 1M 12:39, items 2/13's verse) — "together"
    wearing an Arabic-glossed phrase entry.** Its live gloss (route
    `fold_dillmann`, target ሕብረ, entry n11478) is the brief "ut
    videtur حِبْرُ ٱلسِّيرَة F.N. 43,12". The form stands in the
    **ኀበረ** entry itself (n4543: "et **ኀብረ** I,1 conjunctus,
    consociatus fuit") as the stem's adverbial noun, and the clause
    is the Gehenna descent: "እስመ ኅብረ ትውርዱ ኀበ ዘተደለወ ገሃነም —
    for **together** you (pl.) go down to where Gehenna is
    prepared", exactly parallel to the next verse's ኅቡረ ትወርዱ
    (1M 12:40), ኅቡረ being glossed "joined together of" in this
    layer at 17 tokens. No book-of-conduct stands in the clause.
    Counter-gloss available: **"together" (n4543) — MEDIUM, top of
    band**. Removed gloss: the whole Arabic-phrase brief.
23. **ኢይበቍአከ (1 token: 2M 14:35, item 6's verse) — "it does not
    profit you" wearing the entry for ተፈወሰ "to be healed".** Its
    live gloss (route `fold_dillmann`, target ኢይበቍዐከ, entry
    n10051) is the text of **ተፈወሰ** (n10051: "III,2 sanari,
    curari"). The form is ኢ + the imperfect of **በቍዐ** (n3967:
    "I,1 perficere, proficere — to profit, be of use") + the 2ms
    suffix, ours writing አ for ዐ, in item 6's clause: "ወይእተ አሚረ
    ትኔስሕ በኀበ ኢይበቍአከ — and at that time you will repent, since
    **it did not profit you**". No healing stands in the clause.
    Counter-gloss available: **"it does not profit you" (n3967) —
    MEDIUM, top of band** (the አ/ዐ step is stated). Removed gloss:
    "III,2 sanari, curari: Jer. 28,8; 4 Esr. 6,80…".
24. **ፍቅሮሙ (1 token: 1M 12:21, item 11's verse) — "their love"
    wearing the causative entry አኅደገ "to make forsake".** Its live
    gloss (route `segmentation`, target ፍቅሮ, entry n4669) is the
    text of **አኅደገ** (n4669: "II,1 causative, facere ut aliquis
    relinquat, dimittat"). The form is **ፍቅር** (n9941: "subst.
    amor") + the 3mpl suffix: "እስመ ትዌውዕ ሎሙ በእንተ ፍቅሮሙ — because
    … to them, for **their love**" (1M 12:21). No making-forsake
    stands in the clause. Counter-gloss available: **"their love"
    (n9941)**. Removed gloss begins: "II,1 causative c. dupl. Acc.,
    facere ut aliquis relinquat, dimittat, remittat…".
25. **ከናፍሪሃ (1 token: 1M 12:21, item 11's verse) — "her lips"
    wearing the entry for አሖሰ "to shake".** Its live gloss (route
    `dillmann_body`, entry n866) is the text of **አሖሰ** (n866:
    "II,1 movere, quatere, concutere") — and that entry's own
    citations contain our form twice in our sense: "አሖሱ
    **ከናፍሪሆሙ** ላዕሌየ — they moved **their lips** against me"
    (Thren. 3,61); "ታሐውስ **ከናፍሪሃ** — she moved **her lips**"
    (1 Reg. 1,13, of Hannah). The form is **ከናፍሪ**, the plural of
    **ከንፈር** (n6263: "subst. labium, labrum; Pl. ከናፍር"), + the
    3fs suffix: "ወበፃማ ከናፍሪሃ — and with the thirst of **her
    lips**" (1M 12:21). No shaking stands in the form.
    Counter-gloss available: **"her lips" (n6263)**. Removed gloss
    begins: "II,1 movere, quatere, concutere, caput አሖሰ ርእሶ
    ዲቤኪ…".
26. **ደቂቃ (1 token: 1M 12:21, item 11's verse) — "her little ones"
    wearing the entry for ደቂቃ "astronomical minute".** Its live
    gloss (route `dillmann_headword`, entry n7960) is the text of
    **ደቂቃ** (n7960: "subst. i.e. دَقِيقَةٌ, Pl. ደቃይቅ pars
    sexagesima gradus astronomici (Minute)", Abush.) — an Arabic
    loanword homograph. The form here is the plural/collective of
    **ደቂቅ** (n7957: "adj. et subst. comminutus… minutus, parvus,
    pusillus — small, little") in its substantive use, in the
    child-sacrifice clause: "ወዓዲ ትሠውእ ደቂቃ ወአዋልዲሃ — and again
    she sacrifices **her little ones** and her children"
    (1M 12:21; the same clause at 1M 12:10), with ደቂቀ እስራኤል
    "the children of Israel" at 1M 28:45. No sixtieth of a degree
    stands in the clause. Counter-gloss available: **"her little
    ones" (n7957) — MEDIUM, top of band** (the substantive
    "children" use is corpus-attested; the entry's own presented
    senses are "small, little"). Removed gloss: the whole
    astronomical-minute text.

### B. Overlaps — already flagged in batch 44's dossier (7 forms, 10 tokens)

These stand in this batch's verses and are re-listed per the
overlap rule; batch 44's dossier carries the full evidence and the
counter-glosses. If batch 44's corrections are applied first, these
tokens are already replaced and must not be applied twice.

1. **አእምርኩ** (1 token: 2M 14:29, item 1's neighbouring verse) —
   wearing ልዑል n414 "exalted"; batch-44 counter **"I know"
   (n5446)**.
2. **ይዘብጣ** (1 token: 2M 14:29) — wearing አንኀ n5075; batch-44
   counter **"he beats down (rain)" (n7600), MEDIUM**.
3. **ወዕፄያት** (1 token: 2M 9:1, item 3's verse) — wearing ቃህም
   n3173 "ants"; batch-44 counter **"and worms" (n7428)**.
4. **መቃብሪከ** (1 token: 2M 9:1, item 3's verse) — wearing አተወ
   n5674; batch-44 counter **"your graves" (n3427)**.
5. **ኃይል** (1 token: 3M 10:18, item 10's verse) — wearing
   አስተላከፈ n13008; batch-44 counter **"strength"**.
6. **እሙታን** (2 tokens) — wearing ግሑሥ n8290; batch-44 counter
   **"from the dead"** (one of its tokens stands at 2M 14:36, item
   6's neighbouring verse).
7. **እምውታን** (3 tokens) — wearing ሕይወት n944 "life"; batch-44
   counter **"from the dead", MEDIUM top** (one of its tokens
   stands at 2M 14:35, item 6's verse).

### C. Split fragments wearing stray glosses — clearing proposed (2 forms, 2 tokens)

These are not counter-gloss flags: a split fragment has no
standalone sense, so the proposed correction is to **clear** the
gloss and let the fragment be read with its head. Clearing changes
totals (−1 form / −1 token each) and is stated as such.

1. **ርተ (1 token: 3M 1:13, item 7's verse) — the tail of item 7's
   split word, wearing the entry for እሙር "famous".** Its live
   gloss (route `dillmann_body`, target እሙር, entry n5451) is the
   text of **እሙር** (n5451: "part. clarus, illustris, pellucidus").
   The token is the second half of ትእምርተ "sign" split across two
   tokens (item 7, below): "ወእከውን ትእም ርተ በከመ ነገርዎሙ — and it
   was **a sign**, according to their words". No famousness stands
   in the fragment. Proposed correction: **clear the gloss**; the
   fragment is read with its head. This correction stands or falls
   with item 7's ruling.
2. **በር (1 token: 2M 21:25, item 12's neighbouring verse) — the
   tail of ንግበር, wearing the entry for አሞሌ "bar of rocksalt".**
   Its live gloss (route `dillmann_body`, target አሞሌ, entry
   n12485) is the text of **አሞሌ** (n12485: "ʾamole subst. bar of
   rocksalt"), whose citations repeat the string "በር አሞሌ" (a bar
   of amolē). The token is the tail of **ንግበር** "that we may do"
   (ገብረ n8420), split after its head ንግ (gloss NULL, route
   `dillmann_body_ambiguous`): "ከመ ንግ በር ሠናየ — that **we may
   do** good". No salt stands in the clause. Proposed correction:
   **clear the gloss**; the fragment is read with its head.

Adjacency notes (verse-mates and near forms, not flags):
**ወትትኳነኑ** (1 token, gloss NULL — item 1's cascade candidate,
above); **ለዘይኳንነከ** (2M 14:28, glossed "for him who judges you",
route `kit_ruling` — item 1's verse-mate, correct, and the corpus's
own ኳ-spelling witness the tail dossier cites); **የዓሥዮሙ** (2M
14:27, glossed "will repay them", route `kit_ruling` — item 4's
same-verse cognate, correct); **ትእምርተ** (4 tokens, glossed "sign
of", n5457 — item 7's whole word, standing intact at 3M 1:12, 1:13
and 1:14); **ወእከውን** (3M 1:13, gloss NULL — the split pair's
frame verb); **ትሬኢ** and **ትሬኢዮሙ** (2M 14:35, both gloss NULL —
item 6's verse-mates; ትሬኢዮሙ is batch 44's item 10, ruled "you see
them" HIGH, its apply pending); **እምውታምወትቀውም** (1M 7:16, gloss
NULL — item 15's verse writes እምውታን ወትቀውም fused as a single
token; a word-division artefact, not a gloss error); **ትፈ** and
**ድዮሙ** (1M 5:32, both gloss NULL, route `artifact_split` — a
split of ትፈድዮሙ in item 5's neighbouring verse, neither half
glossed); **ንግ** (2M 21:25, gloss NULL — flag C2's head).

**Open questions, not flags.** (a) **ታመሥጥ** (2 tokens: 2M 9:12;
2M 14:28, item 1's verse): "አልብከ ኀበ ታመሥጥ እምእዴሁ — you have
nowhere to … from his hand". Its live gloss (route
`dillmann_body`, entry n12094) is a broken fragment of the ቍርያቍ
entry whose citation contains our form ("ከመ እማዕገት ታመሥጥ
ምዳቍ"). The clause wants a verb of escaping or being delivered,
but no Dillmann headword for a መሥጠ verb could be located in the
CSV in this pass, so no counter-gloss can be verified; named as an
open question, and a future ruling on it would replace that live
gloss. (b) **በረዓይ** (1M 12:39, items 2/13's verse): "ትትኳነን
ምስሌኪ በረዓይ ገሃነም — you are judged with her in the … of
Gehenna". Its live gloss (route `segmentation`, target ረዓይ, entry
n2247) is the text of ረኣዪ "spectator, witness", which cannot stand
in the clause; the tail dossier renders the phrase contextually as
"in the torment of Gehenna", but no ረዓይ headword or body hit
stands in Dillmann, so no counter-gloss can be verified. (c)
**ትቅሥፍ** (1M 5:32, item 5's neighbouring verse): "እመሂ እንዘ
ትቅሥፍ ወእመሂ እንዘ ተሐዩ — whether while you …, or while you live".
Its live gloss (route `segmentation`, target ቅሥፍ, entry n3293) is
the noun ቅሥፍ "latrine" (batch 43's dossier notes the same noun at
n3294, "what is outside"); the clause needs a verb parallel to
ተሐዩ, but no verb ቀሥፈ is attested in Dillmann — the same shape as
batch 42's held ትቀሥሮ. No counter-gloss can be verified. (d)
**ኢይሜንን** (2M 21:24, item 12's verse): its live gloss (route
`dillmann_body`, entry n6390) is an entry text on dullness and
deformity ("n. act. hebetudo, deinde deformitas, e lingua Amh.");
the form's parse in the clause ("እለ ገብሩ ፈቃደ እግዚአብሔር
ኢይሜንን") could not be verified in this pass, and no counter-gloss
is proposed. (e) **ዘያሠምሮ** (2M 21:25, item 12's neighbouring
verse): "ወኵሎ ዘያሠምሮ ለእግዚአብሔር — and everything that … God".
Its live gloss (route `dillmann_body`, entry n4474) is the
root-family text of ኀሠሠ "to search"; the clause wants "that
pleases him", but the stem ሠመረ stands at n1736 as a radix
inusitata and no አሠመረ entry verifies the counter. (f) **እሬሲ**
(3M 1:12, item 7's neighbouring verse): "ወበዝንቱ ኵሉ እሬሲ ሎሙ
ትእምርተ ውስተ አልባቢሆሙ — and by all this I … for them a sign in
their hearts". Its live gloss (route `dillmann_body`, entry
n5742) is the text of the preposition በእንተ; the form stands in
that entry's body (the index's only hit for it), and a 1s verb
("I place / I make", nearest stem ረሰየ n2129) is unverified for
this exact form. (g) **ለከሰ** (2M 9:2, item 3's neighbouring
verse): "እስመ ለከሰ መምህርከ ሰብልያኖስ — for … your teacher
Sabellius". Its live gloss (route `dillmann_body`, entry n1468) is
a fragment of the ምውቅ "hot" entry; the form's parse (ለከ + ሰ?)
could not be verified, and no counter-gloss is proposed.
(h) **ወጌሠመ** (2M 9:1, item 3's verse): "ለምንት ትትዒበይ ዘዮምኪ ሰብእ
ወጌሠመ መሬት ወሐመድ". Its live gloss (route `dillmann_body`, entry
n7782) is the text of ዮም "day"; the form looks like ወ + ጌሠመ (a
"tomorrow/morrow" word, parallel to ዘዮምኪ "whose [is] today"
beside it), but no ጌሠም/ጌሠመ headword was sighted in the CSV in
this pass, so no counter-gloss can be verified.

Checked and cleared (suspected verse-mates whose glosses stand):
**አመገበከ** (1M 5:32, n1599 "praeficere" — "God set you over all
you desired", correct); **ኢያደሉ** (2M 14:27, n7804 — the form's own
entry body; the aptum/idoneum senses belong to አደለ); **ወትዕዛዝየ**
(1M 12:40, n5845 — the ትእዛዝ entry's own text on its suffixed
form, the right lexeme; batch 43's flag was the different form
እንትእዛዘ wearing መንዲል); **ለሐኰነ** (2M 21:25, n194 — the ሐለቀ
"create" entry on a form of that lexeme); **ሠናየ** ("goodness of",
 passim — the construct of ሠናይ, correct).

---

## 1. ትትኳነኑ — 2M 14:28 (1 token) — TAIL-ADOPTED

**Recommendation: "you (pl.) will be judged together" — HIGH.**
Target ተኳነነ, entry 6247. Provenance: tail batch 16 dossier
(`batch_current.jsonl`), adopted.

The verse: "አንተ ወእለ መሀርኮሙ ኅቡረ ትትኳነኑ — **you and those you
taught will be judged together**", in the resurrection-requital
passage. The tail dossier's evidence: **ተኳነነ** (n6247: "III,3 se
invicem judicare") cites the plural itself — "ተደመሩ ክልኤሆሙ
ወተኳነኑ ወገብሩ ሰላመ" (Jsp. p. 297; Kuf. p. 106) — and the root is
**ኰነነ** (n6244: "I,2 judicare, condemnare"); ትትኳነኑ is the
regular plural imperfect of that III stem in the corpus's ኳ
spelling (cf. ለዘይኳንነከ "for him who judges you" in this same
verse, glossed by Kit ruling). Canon: the exact string is canon 0×;
the analysis is an unambiguous stem + proven-affix, which is
HIGH-grade evidence under the standing discipline. Cascade: this
item is the recorded target of ወትትኳነኑ (chainsB[449]) — see the
header.

## 2. ትትኳነን — 1M 12:39 (1 token) — TAIL-ADOPTED

**Recommendation: "you are judged" — HIGH.** Target ተኳነነ, entry
6247. Provenance: tail batch 16 dossier, adopted. (The tail's
wording was "you are judged / condemned" — one sense-field in
n6244's own gloss, presented as a single rendering per the wording
rule.)

The verse: "አንተ ኅቡረ ትትኳነን ምስሌኪ በረዓይ ገሃነም — **you too are
judged together with her**, in the … of Gehenna", addressed to
Jerusalem in the Sodom frame. The tail dossier's evidence: the same
entries as item 1 (n6244, n6247); ትትኳነን is the III-stem form of
that root in the corpus's ኳ spelling, parallel to item 13
(ትውርዱ) later in the same verse. No competing root fits the
consonants ኳ-ነ-ን in this judgment context. Stated limit (the
tail's): none beyond the canon 0× standing of the exact string.

## 3. ትትዒበይ — 2M 9:1 (1 token) — TAIL-ADOPTED

**Recommendation: "you exalt yourself" — HIGH.** Target ተዐበየ,
entry 7160. Provenance: tail batch 16 dossier, adopted. (The tail's
wording was "you exalt yourself / are proud" — one sense in n7160's
own gloss, presented as a single rendering.)

The verse: "ለምንት ትትዒበይ ዘዮምኪ ሰብእ ወጌሠመ መሬት ወሐመድ — **why do
you exalt yourself**, O man, whose body is earth and ashes?" The
tail dossier's evidence: **ተዐበየ** (n7160: "III,2 se efferre, se
jactare, insolescere, superbire") cites the exact 2nd-person form
ኢትትዐበይ (Sir. 10:26; Prov. 25:6) and, for this very phrase,
Sir. 10:9 "ለምንት ይትዔበይ (v. ይትዐበይ) መሬት ወሐመድ — why does earth
and ashes pride itself?" — our verse is that collocation verbatim,
with the regular 2ms form ትትዒበይ (the ዒ vocalisation of Dillmann's
cited variant ይትዔበይ). Lexicon attestation for the form in the
same collocation is HIGH-grade evidence. (ወጌሠመ in this verse,
wearing the ዮም "day" entry n7782, could not be counter-verified in
this pass and is named as open question (h) above the items; it is
not counted as a flag.)

## 4. ትትዓሠይ — 2M 14:27 (1 token) — TAIL-ADOPTED

**Recommendation: "you will be repaid" — HIGH.** Target ዐሰየ (etiam
ዐሠየ), entry 7081. Provenance: tail batch 16 dossier, adopted.

The verse: "ወእንተሰ ትትዓሠይ በከመ ምግባሪከ ወበከመ ፍሬ ከናፍሪከ …
የዓሥዮሙ እምሠናያት — and you, **you will be repaid** according to
your deeds and according to the fruit of your lips… he will repay
them from the good things". The tail dossier's evidence:
**ዐሰየ** (n7081: "'etiam ዐሠየ', I,1 rependere, retribuere")
attests the ሠ spelling of the root itself; ትትዓሠይ is the III
(reflexive/passive) 2fs subjunctive, ት- + -ት- + ዓሠይ; and the same
verse carries the active cognate የዓሥዮሙ, glossed in the layer
"will repay them" by Kit ruling. Lexicon attestation for the stem
in this spelling plus a same-verse cognate is HIGH-grade evidence.

## 5. ትትጋነይ — 1M 5:33 (1 token) — TAIL-ADOPTED

**Recommendation: HOLD.** Provenance: tail batch 16 dossier
(unresolved), adopted.

The verse: "እንዘ ትትጋነይ ቅድሜሁ — while you … before him", in an
exhortation to do God's will. The tail dossier's finding, adopted:
no Dillmann headword ጋነየ / ገነየ was located in the repo entries;
the bulk run's one-edit targets are six and non-unique (ትትሜነይ,
ትትቀነይ, ትንጋነይ, አትጋነይ, እትጋነይ, ይትጋነይ), and none of the verbal
targets is glossed in the layer. Any rendering from the prayer
context alone would be a context-only guess. **Missing evidence,
stated exactly:** a lexicon attestation for a stem ጋነየ/ገነየ, or a
unique one-edit target. The form holds unglossed.

## 6. ትኔስሕ — 2M 14:35 (1 token) — TAIL-ADOPTED

**Recommendation: "you repent" — HIGH.** Target ነስሐ, entry 4821.
Provenance: tail batch 16 dossier, adopted.

The verse: "ወይእተ አሚረ ትኔስሕ በኀበ ኢይበቍአከ — and at that time
**you will repent**, since it did not profit you", in the
resurrection-judgment passage. The tail dossier's evidence:
**ነስሐ** (n4821: "I,2 poenitere — to repent") cites the subjunctive
with the ኔ vocalisation itself: "ይኔስሕ በእንተ እኪት Joel 2,13;
Am. 7,3"; ትኔስሕ is the regular 2ms subjunctive ት- + ኔስሕ in that
attested stem spelling. Lexicon attestation for the stem in this
spelling is HIGH-grade evidence. (Flag 23 corrects the verse's
ኢይበቍአከ; batch 44's ትሬኢዮሙ stands in this verse still unglossed.)

## 7. ትእም — 3M 1:13 (1 token) — TAIL-ADOPTED — THE SEAM ITEM

**Recommendation: "sign" — HIGH.** Target ትእምርት, entry 5457.
Provenance: tail batch 16 dossier, adopted.

**The seam, stated explicitly.** This form is the first half of a
split word. The verse (3M 1:13) writes the word **ትእምርተ** "sign"
twice: once whole, earlier in the verse ("ወይሁብዎሙ ትእምርተ ለቢጾሙ
— and they gave **a sign** to their companions", glossed in the
layer "sign of", n5457), and once split across two tokens —
"ወእከውን **ትእም ርተ** በከመ ነገርዎሙ — and it was **a sign**,
according to their words" — where our form is the head token and
ርተ the tail. The pair ትእም+ርተ is one of the artifact pairs Kit
has not ruled on; the tail dossier's HIGH rests on the same-verse
spelling doublet (the split pair recombines letter-for-letter to
the intact form standing in the same verse), which is HIGH-grade
evidence under the standing discipline. What a ruling on this item
settles, plainly: the gloss attaches to the head token ትእም alone;
the tail token ርተ currently wears the እሙር "famous" entry (flag
C1), and the proposed correction there — clear the tail's gloss —
stands or falls with this item. If Kit prefers not to gloss a split
head, the form holds unglossed with the pair, and flag C1 with it.

## 8. ትኩሳን — 1M 5:17 (1 token) — TAIL-ADOPTED

**Recommendation: HOLD.** Provenance: tail batch 16 dossier
(unresolved), adopted.

The verse: "ወከዋክብተ ሰማያትኒ ትኩሳን በቃሎ — and the stars of heaven
also … by his word", in the creation passage. The tail dossier's
finding, adopted: the bulk run's one-edit targets are four and
non-unique (ርኩሳን, ትኩላን, ትኩን, ትኩዛን); ርኩሳን is glossed
"unclean" in the layer (batch 40's correction), but "the stars are
unclean by his word" is not selected by this creation-context
verse, and no Dillmann headword ኩስ or ትኩስ was located.
**Missing evidence, stated exactly:** a lexicon attestation for a
stem ኩስ/ኩሳን, or a unique one-edit target the context selects.
The form holds unglossed.

## 9. ትክሀድ — 3M 10:11 (1 token) — TAIL-ADOPTED

**Recommendation: HOLD.** Provenance: tail batch 16 dossier
(unresolved), adopted.

The verse: "ዘታመከኒ በኃጢአትከ ከመ ትክሀድ በኃጢአት — (the book of your
debt…) which you excused yourself with by your sin, that you …
in sin", in the resurrection-requital passage. The tail dossier's
finding, adopted: no Dillmann headword ከሀደ or ትክሀድ was located
in the repo entries, and the bulk run's one-edit targets are two
and non-unique (ትክሀሉ, ትክሀል) — taking the form as a miswriting
of item 10's ትክሃል "you can" would be a guess the context does
not select. **Missing evidence, stated exactly:** a lexicon
attestation for a stem ከሀደ. The form holds unglossed. (Four of
this verse's other wrong glosses are flags 3, 4, 16 and 19 above.)

## 10. ትክሃል — 3M 10:18 (1 token) — TAIL-ADOPTED

**Recommendation: "you can" — HIGH.** Target ክህለ, entry 5967.
Provenance: tail batch 16 dossier, adopted. (The tail's wording
was "you can / are able" — synonyms of one sense, presented as a
single rendering.)

The verse: "ኢትጋደልከ እምእለ ይጸብዑከ ከመ ትክሃል መዊዓ — you did not
strive against those who fight you, so that **you could**
conquer". The tail dossier's evidence: **ክህለ** (n5967: "I,1
posse, valere") notes the rare variant spelling ከሀለ and gives
Subj. ይክሀል; ትክሃል is the regular 2ms subjunctive ት- + ክሃል in
that attested variant spelling, and the purpose clause after ከመ
takes the subjunctive. Lexicon attestation for the stem spelling
is HIGH-grade evidence. (The verse's ኃይል is batch-44 overlap
flag B5.)

## 11. ትዌውዕ — 1M 12:21 (1 token) — TAIL-ADOPTED

**Recommendation: HOLD.** Provenance: tail batch 16 dossier
(unresolved), adopted.

The verse: a mother admonishes her children — "ወትትጌሣሕ በግብረ
እደዊሃ ወበፃማ ከናፍሪሃ እስመ ትዌውዕ ሎሙ በእንተ ፍቅሮሙ — and you
rejoice in the work of her hands and in the thirst of her lips,
because … to them, for their love". The tail dossier's finding,
adopted: the nearest stem, ተወዐረ/ተውዕረ III,3 "obstupescere"
(n6721, citing ትዌዐር), differs in the final radical (ር against ዕ)
and its astonishment sense is not selected by the context; no
Dillmann headword ትዌውዕ or ዐወዐ was located, and the bulk run's
one-edit targets are two and non-unique (ትጸውዕ, ትጼውዕ). **Missing
evidence, stated exactly:** a lexicon attestation for the form's
stem with the final radical ዕ. The form holds unglossed. (Flags 24,
25, 26 correct three other wrong glosses in this verse.)

## 12. ትው — 2M 21:24 (1 token) — TAIL-ADOPTED

**Recommendation: HOLD.** Provenance: tail batch 16 dossier
(unresolved), adopted.

The verse: "ዝሙንቱ ይሰመዩ ትው ልደ ጻድቃን — these are called **ትው**,
children of the righteous". The tail dossier's finding, adopted:
the slot admits a title or name as readily as a common noun; no
Dillmann headword ትው was located, and the bulk run's one-edit
targets are thirty-five and non-unique, none of which the context
selects. Context alone cannot carry a gloss. **Missing evidence,
stated exactly:** any lexicon attestation for ትው as a title or
noun. The form holds unglossed. (Flag 5 corrects this verse's
ወሴት; open question (d) names its ኢይሜንን.)

## 13. ትውርዱ — 1M 12:39 (1 token) — TAIL-ADOPTED

**Recommendation: "you (pl.) go down" — MEDIUM.** Target ወረደ,
entry 6556. Provenance: tail batch 16 dossier, adopted. (The
tail's wording was "you (pl.) go down / descend" — synonyms,
presented as a single rendering.)

The verse is item 2's: "እስመ ኅብረ ትውርዱ ኀበ ዘተደለወ ገሃነም — for
together **you go down** to where Gehenna is prepared", parallel
to item 2 (ትትኳነን) earlier in the verse. The tail dossier's
evidence: **ወረደ** (n6556: "I,1 descendere"); the 2mpl
subjunctive with the w-radical retained (ትወርዱ, spelled ትውርዱ)
fits the slot and the descent-to-Gehenna sense exactly. Graded
MEDIUM by the tail, not HIGH: the bulk run's one-edit targets are
four and non-unique (ትውልዱ, ትውሕዱ, አውርዱ, ያውርዱ), so Route F
uniqueness fails and the exact spelling is not itself cited.
(Flag 22 corrects this verse's ኅብረ; the standard spelling ትወርዱ
stands glossed from n6556 at 1M 12:40.)

## 14. ትዕይርቱ — 1M 14:18 (1 token) — TAIL-ADOPTED

**Recommendation: "his reproach" — MEDIUM.** Target ትዕይርት, entry
7294. Provenance: tail batch 16 dossier, adopted. (The tail's
wording was "his reproach / disgrace" — synonyms of one sense in
n7294's own gloss, presented as a single rendering.)

The verse: "አእሚሮሙ ከመ የዓቢ ትዕይርቱ ለእግዚአብሔር እምቀትለ ርእሶሙ —
knowing that **his reproach** — God's — is greater than killing
themselves". The tail dossier's evidence: **ትዕይርት** is itself
the headword at n7294 ("subst. probrum, convicium, opprobrium,
exprobratio", 4 Esr. 10:43, Tob. 3:4, Ps. 68:12); ትዕይርቱ parses
as ትዕይርት + the 3ms possessive suffix -ኡ, the stem-final ት
carrying the suffix (ቱ) — the same -ቶሙ/-ቱ pattern as ነፍሰቶሙ in
the tail's batch. Graded MEDIUM by the tail, not HIGH: the
suffixed spelling itself is not cited for this noun. (Flags 9 and
10 correct this verse's እምቀትለ pair.)

## 15. ትዝከር — 1M 7:16 (1 token) — TAIL-ADOPTED

**Recommendation: "you remember" — HIGH.** Target ዘከረ, entry
7645. Provenance: tail batch 16 dossier, adopted. (The tail's
wording was "remember / you remember" — the imperative and 2ms
imperfect readings of one form and one sense, presented as the
single 2ms rendering the clause's syntax carries: ትዝከር ከመ
ትትነሣዕ — "**you remember** that you will rise…".)

The verse opens with the form: "ትዝከር ከመ ትትነሣዕ እምውታን
ወትቀውም ቅድመ ገጹ ወትትሐተት በኵሉ ዘገብርከ — **remember** that you
will rise from the dead and stand before his face and be
questioned about all you have done". The tail dossier's evidence:
**ዘከረ** (n7645: "I,1 meminisse, recordari") gives Subj. ይዝክር
but notes the variant ይዝከር read once at Jes. 64,9, and cites the
exact 2nd-person form ኢትዝክር at Sir. 23,9; ትዝከር is the regular
2ms imperfect of that stem in the attested -ከር variant. An
unambiguous stem + proven-affix analysis with the variant attested
by Dillmann himself is HIGH-grade evidence. (The verse's fused
token እምውታምወትቀውም is named in the adjacency notes.)

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ትትኳነኑ | 2M 14:28 | "you (pl.) will be judged together" | HIGH, tail-adopted (ተኳነነ n6247 cites the plural ወተኳነኑ itself, Jsp. p. 297; root ኰነነ n6244; the corpus's ኳ spelling, cf. ለዘይኳንነከ in the same verse; cascade candidate ወትትኳነኑ +1/+1) |
| 2 | ትትኳነን | 1M 12:39 | "you are judged" | HIGH, tail-adopted (same entries as item 1; III-stem form in the corpus's ኳ spelling, parallel to item 13 in the same verse) |
| 3 | ትትዒበይ | 2M 9:1 | "you exalt yourself" | HIGH, tail-adopted (ተዐበየ n7160 cites the exact 2nd-person form ኢትትዐበይ and this very Sir. 10:9 collocation) |
| 4 | ትትዓሠይ | 2M 14:27 | "you will be repaid" | HIGH, tail-adopted (ዐሰየ n7081 attests the ሠ spelling; III 2fs subjunctive; same-verse cognate የዓሥዮሙ glossed "will repay them" by Kit ruling) |
| 5 | ትትጋነይ | 1M 5:33 | HOLD | tail unresolved (no ጋነየ/ገነየ headword; six non-unique one-edit targets; context-only would be a guess) |
| 6 | ትኔስሕ | 2M 14:35 | "you repent" | HIGH, tail-adopted (ነስሐ n4821 cites Subj. ይኔስሕ itself, Joel 2:13; Am. 7:3) |
| 7 | ትእም | 3M 1:13 | "sign" | HIGH, tail-adopted (same-verse spelling doublet: the intact ትእምርተ n5457 stands earlier in the verse; the seam is stated in the item — the pair is unruled and flag C1 rides with it) |
| 8 | ትኩሳን | 1M 5:17 | HOLD | tail unresolved (four non-unique one-edit targets; ርኩሳን "unclean" not selected by the creation context; no ኩስ headword) |
| 9 | ትክሀድ | 3M 10:11 | HOLD | tail unresolved (no ከሀደ headword; two non-unique targets; the ትክሃል miswriting reading is a guess the context does not select) |
| 10 | ትክሃል | 3M 10:18 | "you can" | HIGH, tail-adopted (ክህለ n5967 presents the ከሀለ variant spelling and Subj. ይክሀል; purpose clause after ከመ) |
| 11 | ትዌውዕ | 1M 12:21 | HOLD | tail unresolved (nearest stem ተወዐረ n6721 differs in the final radical and its sense is not selected; two non-unique targets) |
| 12 | ትው | 2M 21:24 | HOLD | tail unresolved (no headword; thirty-five non-unique one-edit targets; the naming slot admits a title as readily as a noun) |
| 13 | ትውርዱ | 1M 12:39 | "you (pl.) go down" | MEDIUM, tail-adopted (ወረደ n6556; w-radical retained in the 2mpl subjunctive; Route F uniqueness fails — four targets — and the exact spelling is not cited) |
| 14 | ትዕይርቱ | 1M 14:18 | "his reproach" | MEDIUM, tail-adopted (ትዕይርት is headword n7294; the suffixed spelling itself is not cited for the noun) |
| 15 | ትዝከር | 1M 7:16 | "you remember" | HIGH, tail-adopted (ዘከረ n7645 notes the ይዝከር variant, Jes. 64:9, and cites the 2nd-person ኢትዝክር, Sir. 23:9) |

All fifteen items are accounted for: ten carry recommendations
(eight HIGH, two MEDIUM — every one tail-adopted from tail batch
16), and five are HOLDs where the tail's passes found no evidence
that survives. None falls in a class-approved category, so all ten
recommendations come to Kit case-by-case. The walk took no skip —
indices 225–239 were all unsettled, and all fifteen already carried
tail dossiers, so the batch is those fifteen indices in order.
Landing-base arithmetic (verified live above): if all ten
recommendations settle as recommended, **ten** rows change from
null for **+10 forms / +10 tokens**, and item 1 glosses a recorded
chain target, so the cascade candidate ወትትኳነኑ adds **+1 form /
+1 token**. From the current live base that is **4,889 → 4,900
forms, 13,801 → 13,812 tokens** (4,899 / 13,811 without the
cascade). The live-error flags at the head of this file — section A:
ርእሰከ (10 tokens), ርእሱ (5), ወአልብክሙ (3), ዘተጽሕፈ (2), ወሴት (2),
ማኅደርየ (2), ወአዋልዲሃ (2), ኢየዓቀብክን (1), ኢዓቀብክን (1), ልብክን (1),
ወበንፍሐተ (1), እምሠናያት (1), ይግበረ (1), ተሐዩ (1), ኃጣውአ (1),
እምቀትለ (1), ወእምቀትለ (1), ወለዘርዖሙ (1), ወታቀውም (1), እምንዕስከ (1),
ፈጠርነ (1), ዘኢያእመረ (1), ኅብረ (1), ኢይበቍአከ (1), ፍቅሮሙ (1),
ከናፍሪሃ (1), ደቂቃ (1); **twenty-seven forms, 46 tokens in all** —
are replacement-only and change no totals. Section B's seven
overlap forms (10 tokens) are batch 44's flags, re-listed because
they stand in this batch's verses; they are replacement-only in
whichever batch's correction reaches them first and must not be
applied twice. Section C's two split fragments (ርተ, በር, 1 token
each) are **clearing** proposals, not replacements: if both are
ruled, glossed totals fall by 2 forms / 2 tokens (net 4,898 /
13,810 with the items and cascade). Of section A's counter-glosses,
sixteen carry HIGH-grade evidence (ርእሰከ and ርእሱ n2230, ወአልብክሙ
n5395, ዘተጽሕፈ n9214, ወሴት n11844, ማኅደርየ n4665, እምሠናያት n1876,
ወለዘርዖሙ n7550, ኢየዓቀብክን and ኢዓቀብክን n7105, ልብክን n289,
ከናፍሪሃ n6263, ፍቅሮሙ n9941, ተሐዩ n940, ፈጠርነ n10098,
ዘኢያእመረ n5446 — each form stands in the wrong entry's own
citation, is presented in the right entry, or is the right entry's
headword in a proven affix form); እምቀትለ and ወእምቀትለ (n3450),
ይግበረ (n8420), ኃጣውአ, እምንዕስከ (n5002), ኅብረ (n4543), ኢይበቍአከ
(n3967), ወአዋልዲሃ (n6430) and ደቂቃ (n7957) are graded MEDIUM, top
of band, and ወበንፍሐተ and ወታቀውም (n3545) MEDIUM, and are labeled
as such in their entries. The cascade check found one candidate
(ወትትኳነኑ, riding on item 1), and the ይሰግዱ chain stands rejected
and untouched. Adjacency items ride with the batch for Kit's
awareness, none of them settled by any ruling here: ወትትኳነኑ,
item 1's cascade candidate; ለዘይኳንነከ and የዓሥዮሙ, correct
verse-mates; ትእምርተ, item 7's whole word; ትሬኢዮሙ, batch 44's
ruled item standing in item 6's verse; the fused token
እምውታምወትቀውም in item 15's verse; the split pair ትፈ/ድዮሙ in item
5's neighbouring verse; ንግ, flag C2's head; and the eight open
questions stated above the items — ታመሥጥ, በረዓይ, ትቅሥፍ, ኢይሜንን,
ዘያሠምሮ, እሬሲ, ለከሰ and ወጌሠመ — none of them settled by any ruling
in this batch.

---
RULED by Kit 2026-12-19 01:25 PT: "Proceed with batch 45 as recommended and correct the flagged errors" — all 10 recommendations + 27 section-A corrections approved, section-B overlaps noted (apply once), and section-C CLEARINGS approved (ርተ and በር return to unglossed). በር note: batch 47 proposes REPLACING በር's gloss with "do" (n8420); per the batch-47 presentation, if batch 47 is also ruled as recommended its replacement supersedes this clearing. Cascade ወትትኳነኑ fires if ትትኳነኑ settles. Apply is combined with batches 42-49 into one transaction (Kit's larger-batch ruling, 2026-12-19).
