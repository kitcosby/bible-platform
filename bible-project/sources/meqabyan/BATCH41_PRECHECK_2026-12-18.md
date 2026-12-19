# Batch 41 pre-check dossiers — 2026-12-18

The next five front-list bulk-run MEDIUM forms after batch 40, in list
order. Research only — nothing here is a ruling and nothing has been
written to the gloss layer. Batch 41 is indices 175–179 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); batch 40 (indices 170–174) was ruled and its apply has
committed — verified in this pass from
`~/workspace/meqabyan-gloss-work/apply_batch40.log`
(`COMMITTED pre=(4784, 13695) post=(4790, 13701) fk=176042
quick_check=ok`) and by a light read-only DB check (`bible_v2.db`,
`mode=ro`; totals and the five batch-41 forms only — no full FK or
quick_check re-run). **No skip was needed**: indices 175–179 are all
currently null-gloss in the layer, so the batch is those five in
order — ብእሲተእ, ብእደ, ብኩ, ብዓ, ብዕራዮ — all one-token forms, all
route `unresolved` with recorded target NULL. Live glossed totals
verified in this pass, read 2026-12-18 ~12:13 PT: **4,790 forms /
13,701 tokens** (null-gloss residue 4,486 forms / 8,593 tokens of
9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass). This dossier is held
outside the bible-project tree until presented, per the batch-38
precedent.

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle
without Kit. All five, plus their candidate stems (ብእሲት, ብእሲተ,
እደ, በእደ, እድ, በእድ, ኩ, በኩ, ዓ, በዓ, ብዕራይ, ብዕራዊ, ብዕራዌ), were
searched against the recorded class lists (`recorded_classes.json`
R1/R2; `classes_parsed.json` constructs / chainsA / chainsB) as form,
stem and target. No construct, no chain form and no recorded chain
target matches any of the five or their stems, so **no cascade is
expected from this batch**. The ይሰግዱ chain was re-checked: it still
stands gloss-NULL (route `segmentation`, recorded target ሰግዱ, at
1M 19:7), its standing rejection on person-marking unchanged, and
nothing in this batch touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only
where a word genuinely carries dual meanings; otherwise a single
rendering. Every recommendation in this dossier is a single rendering.

Grading discipline (binding): HIGH only on lexicon attestation for the
form itself, an unambiguous stem + proven-affix analysis, a same-verse
spelling doublet, or a unique one-edit variant target. Context-only
inference caps at MEDIUM. No evidence = HOLD with the missing evidence
stated exactly. Attested / inferred / unknown are stated separately
throughout, and every limit (unexplained letters, formal step size,
draft non-corroboration) is stated plainly.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (all five batch forms
spot-checked in the TEI with the grid's spelling — ብእሲተእ and ብዓ in
LIT5840SecondEthioMaccabees.xml, ብእደ and ብዕራዮ in
LIT1819Maccab.xml, ብኩ in LIT5839ThirdEthioMaccabees.xml; note the
TEI's line numbering for 1M 28 runs two behind the grid's, its line
26 being the grid's 28:28, and for 1M 14 one behind, the grid's 14:10
standing at the end of its line 9); canon counts from
`canon_forms.json` (`forms` subdict, 82 canon files, 518,791 tokens).
The Wikisource community draft translations (CC BY-SA 4.0, via
Amharic) are cited only as sense corroboration where their verse
alignment matches the grid's, and every citation below was checked
for alignment before use: the 1M draft covers chapters 1–7 only, so
items 2 and 5 (1M 28:28, 1M 14:10) have **no draft corroboration**;
the 2M draft's chapter 4 aligns with the grid (its 4:18–19 are the
grid's 4:18–19) but its chapter 5 runs one behind (its 5:7 is the
grid's 5:8, its 5:8 the grid's 5:9); the 3M draft's 6:7 aligns with
the grid. Leslau was not needed.

The batch's shape: one construct with an unexplained final letter
(item 1), one preposition spelling behind a neighbouring-verse
parallel (item 2), one weeping imperative behind a formal gap
(item 3), one split-word tail in a furnishings list (item 4), and one
stem + proven suffix in the Decalogue list (item 5). The flag haul is
fifteen wrong live glosses, 54 tokens — headlined by ወይገብሩ "and they
do" (12 tokens) wearing the entry for ተመይኖ "to act craftily",
አብሔር (11 tokens, split half of "God") wearing the entry for ድንዙዝ
"dull", and ፀረ "enemy" (5 tokens) wearing the brief "hawk".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Fifteen flags, 54 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all fifteen carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 1, 3, 8, 11, 15), wrong-entry
attachments on segmentation/fold/canon-stem briefs (flags 2, 4, 5, 6,
7, 9, 10, 12, 13, 14), and a same-spelling neighbour sense (flag 10's
"seated").

1. **ወኢያእምርዎ (2 tokens: 1M 12:5; 2M 5:8, item 1's neighbouring
   verse) — "and they do not know him" wearing the entry for መግነዝ
   "funeral apparatus".** Its live gloss (route `canon_stem`, target
   ኢያእምርዎ, entry n8504) is the text of **መግነዝ** (n8504: "subst.
   apparatus qui ad curandum funus pertinet…") — and that entry's
   own citation contains our form: "ጠብለለ፡ ልደቶ፡ በመግነዘ፡ ኅቡኣቲሁ፡
   ከመ፡ ኢያእምርዎ፡ ፍጡራን፡ — he wrapped his birth in the swaddling
   clothes of his hiddenness, so that creatures **do not know him**".
   The form is ወ + ኢ + the imperfect of **አእመረ** (n5446: "II,1
   cognoscere, nosse, scire") with the 3ms suffix, and both
   occurrences read the same: "ወኢያእምርዎ ለእግዚአብሔር ከመ ውእቱ
   ፈጣሪሆሙ — **and they do not know** God, that he is their creator"
   (2M 5:8); "ወኢያእምርዎ ለእግዚአብሔር በምግባሮሙ — **and they do not
   know** God in their works" (1M 12:5). No funeral apparatus stands
   in either clause. Counter-gloss available: **"and they do not
   know him" (n5446)**. Removed gloss begins: "subst. apparatus qui
   ad curandum funus pertinet, ut lintea, fasciae, involucra,
   lectus…".
2. **ወይገብሩ (12 tokens: 1M 1:14; 1M 4:31; 1M 8:1 ×2; 1M 12:4;
   1M 13:4; 1M 28:13; 2M 4:11; 2M 4:24; 2M 5:9, item 1's verse;
   3M 1:6; 3M 8:9) — "and they do" wearing the entry for ተመይኖ "to
   act craftily".** Its live gloss (route `dillmann_body`, entry
   n1563) is the text of **ተመይኖ** (n1563: "III,2 comminisci,
   solertia vel prudentia uti… callide vel astute agere"). The form
   is ወ + the 3mpl imperfect of **ገብረ** (n8420: "I,1… agere…
   transit., facere, creare, condere"), and all twelve occurrences
   read "and they do/make": "ወይገብሩ ክውሎ እኩየ — **and they do** all
   evil" (2M 5:9); "ወይገብሩ ትእዛዞ — **and they do** his
   commandment" (2M 4:11); "ወይገብሩ ጽድቀ — **and they do**
   righteousness" (3M 8:9); the remaining nine are the same
   construction. No craftiness stands in the form. Counter-gloss
   available: **"and they do" (n8420) — MEDIUM, top of band** (the
   lexeme is a headword and every clause fixes person and sense; the
   exact string's canon standing was not separately verified in this
   pass). Removed gloss begins: "III,2 comminisci, solertia vel
   prudentia uti, in bonam partem: ተመይኖ፡ ግብር…".
3. **ወጽልመት (3 tokens: 1M 27:2; 2M 5:10, item 1's neighbouring
   verse; 2M 8:12) — "and darkness" wearing an entry for ብርህ
   "light".** Its live gloss (route `dillmann_body`, entry n3864) is
   the text of a light-entry (n3864: "subst. lux, lumen Ps. 96,12;
   በርህ፡ ወጽልመት፡ Dan. apocr. 3,47" — "light **and darkness**", our
   exact string inside the citation). The form is ወ + **ጽልመት**
   (n9145: "n. act. et subst.… obscuratio, defectus, eclipsis"),
   135× canon, and all three occurrences read "and darkness":
   "ወኵሉ ፍኖቶሙ ዳኅፅ ወጽልመት ወርኩስ ወዝሙት — and all their path is
   slipping **and darkness** and uncleanness and fornication"
   (2M 5:10); "ይኩን ምሴት ወጽልመት — let there be evening **and
   darkness**" (1M 27:2); the same path-list at 2M 8:12. No light
   stands in the form. Counter-gloss available: **"and darkness"
   (n9145)**. Removed gloss begins: "subst. lux, lumen Ps. 96,12;
   በርህ፡ ወጽልመት…".
4. **ለእግዚ (3 tokens: 1M 14:21; 1M 28:27, item 2's neighbouring
   verse; 2M 10:1) — split half of "to God" wearing the entry for
   ድንዙዝ "dull".** Its live gloss (route `dillmann_body`, target
   ድንዙዝ, entry n8069) is the text of **ድንዙዝ** (n8069: "part.…
   hebes, segnis, socors, tardus") — that entry's citation contains
   the split phrase "ወሀቦሙ፡ እግዚ አብሔር፡ መንፈሰ፡ ድንዙዘ፡ — God gave
   them a spirit of dullness" (Rom. 11:8). In all three corpus
   occurrences ለእግዚ stands immediately before አብሔር (flag 5) as
   the split spelling of **ለእግዚአብሔር** "to God" (**እግዚአብሔር**
   n8605), itself glossed in this layer at 162 tokens: "እምዕዕዎ
   ለእግዚ አብሔር — they angered **God**" (1M 28:27, with the ለ
   carried on the fragment); the same split at 1M 14:21 and 2M 10:1.
   No dullness stands in any of the three clauses. Counter-gloss
   available: **"to God" (n8605) — MEDIUM, top of band** (the form
   as it stands is a split fragment; the counter-gloss reads it with
   its other half). Removed gloss begins: "part. (a ደንዘዘ፡) hebes,
   segnis, socors, tardus, νωθρός Hebr. 5,11…".
5. **አብሔር (11 tokens: 1M 14:21; 1M 21:22; 1M 28:20; 1M 28:27,
   item 2's neighbouring verse; 1M 28:48; 2M 4:8; 2M 10:1;
   2M 13:12; 3M 2:8; 3M 2:14; 3M 3:10) — split half of "God"
   wearing the same ድንዙዝ entry.** Its live gloss (route
   `dillmann_body`, target ድንዙዝ, entry n8069) is the same text as
   flag 4's, from the same Rom. 11:8 citation. In all eleven
   occurrences አብሔር is the second half of the split spelling
   እግዚ አብሔር / ለእግዚ አብሔር (**እግዚአብሔር** n8605, 7,580× canon):
   "እምዕዕዎ ለእግዚ አብሔር ወፈነወ ላዕሌሆሙ — they angered **God**, and he
   sent upon them…" (1M 28:27); the remaining ten are the same split.
   No dullness stands in any of the eleven clauses. Counter-gloss
   available: **"God" (n8605) — MEDIUM, top of band** (split
   fragment, as flag 4). Removed gloss begins as flag 4's.
6. **ፀረ (5 tokens: 1M 28:28, item 2's verse; 1M 29:12; 2M 1:4;
   2M 6:1; 3M 8:1) — "enemy" wearing the brief "hawk".** Its live
   gloss (route `fold_dillmann`, no entry) is the brief "hawk". The
   form is **ፀር** (n9688: "subst.… inimicus, adversarius, hostis"),
   43× canon, in its -e form, and all five occurrences read "enemy":
   "ወይፈኑ ላዕሌሆሙ ፀረ እኩያነ — and he sends upon them **evil
   enemies**" (1M 28:28); "ወዓርኅቅ እምኔክሙ ፀረ ዓላውያን — and I will
   put far from you the **rebellious enemy**" (1M 29:12); "ፀረ
   እግዚአብሔር — **enemy** of God" (2M 1:4; 2M 6:1); "ዲያብሎስ ፀረ
   እጓለ እመሕያው — the devil, **enemy** of mankind" (3M 8:1). No hawk
   stands in any of the five clauses. Counter-gloss available:
   **"enemy" (n9688)**. Removed gloss: the whole "hawk" brief.
7. **ለነፍሳተ (4 tokens: 1M 8:12; 2M 20:12; 3M 6:6 ×2, item 3's
   neighbouring verse) — "for the souls of" wearing the entry for
   አጽነነ "to incline".** Its live gloss (route `dillmann_body`,
   entry n9386) is the text of **አጽነነ** (n9386: "II,1 trans.:
   inclinare deorsum, demittere") — and that entry's own citation
   contains our form: "ቦቱ፡ ዕፅ፡ ውስተ፡ ገነት፡ አለ፡ ያጸንና፡ ርእሶን፡
   ለነፍሳተ፡ ጻድቃን፡ — there is a tree in the garden which bows its
   head **for the souls of** the righteous". The form is ለ + the
   plural of **ነፍስ** (n5324: "subst.… Pl. ነፍሳት፡ anima, animus")
   in construct, and all four occurrences read "for the souls of":
   "ይናዝዝዎሙ ለነፍሳተ ጻድቃን — that they comfort **the souls of** the
   righteous" and "ይሳለቅዎን ለነፍሳተ ኃጥአን — they mock **the souls
   of** sinners" (3M 6:6); the same pair at 1M 8:12; "አሌ ሎሙ
   ለነፍሳተ ኃጥአን — woe to them, **to the souls of** sinners"
   (2M 20:12). No inclining stands in the form. Counter-gloss
   available: **"for the souls of" (n5324)**. Removed gloss begins:
   "II,1 trans.: inclinare deorsum, demittere: አጽነነ፡ ርእሶ፡ Joh.
   19,30…".
8. **በዘሀሎክሙ (1 token: 3M 6:8, item 3's neighbouring verse) —
   "while you are" wearing the entry for ተፈግዐ "to live in
   delights".** Its live gloss (route `segmentation`, target
   በዘሀሎ, entry n10089) is the text of **ተፈግዐ** (n10089: "III,1 et
   III,2 deliciis vel voluptatibus deditum esse… ንዑኬ፡ ንትፈጋዕ፡
   በዘሀሎ፡ ሠናያት፡ — come, let us enjoy the good things that are",
   Sap. 2,6 — the segment በዘሀሎ inside that citation). The form is
   በ + ዘ + **ሀሎ** (the contracted perfect of **ሀለወ** n15, presented
   in its entry: "etiam forma contracta ሀሎ፡ usitatissima est") +
   the 2mpl suffix: "ነስሑ በዘሀሎክሙ ከመ ትኩኑ ዘእንበለ ደዌ — repent
   **while you are**, that you may be without sickness". No delights
   stand in the clause. Counter-gloss available: **"while you are"
   (n15) — MEDIUM, top of band** (the lexeme is a headword and the
   clause fixes the sense; the exact string is attested nowhere
   else). Removed gloss begins: "III,1 et III,2 deliciis vel
   voluptatibus deditum esse, in deliciis vivere…".
9. **በፍሥሐ (2 tokens: 2M 14:21; 3M 6:8, item 3's neighbouring
   verse) — "in joy" wearing the brief "seated".** Its live gloss
   (route `segmentation`, target ፍሥሐ, no entry) is the brief
   "seated". The form is በ + ፍሥሐ "joy" (48× canon; the root
   **ፈሥሐ** n9874: "ܦܨܰܚ hilaris, laetus fuit"), and both
   occurrences read "in joy": "አመ ትበጽሑ ቅድመ እግዚአብሔር በፍሥሐ —
   when you arrive before God **in joy**" (3M 6:8); "ነፍሳተ ጻድቃንሰ
   ውስተ ገነት በፍሥሐ ይትዓፅዋ — the souls of the righteous are shut
   up in the garden **in joy**" (2M 14:21). No sitting stands in
   either clause. Counter-gloss available: **"in joy" (n9874) —
   MEDIUM, top of band** (no Dillmann headword ፍሥሐ stands in the
   CSV; the counter rests on the root entry, the canon count, and
   both clauses). Removed gloss: the whole "seated" brief.
10. **ወባሕርያተ (1 token: 2M 4:19, item 4's verse) — "and pearls"
    wearing the entry for ኪስ "purse".** Its live gloss (route
    `dillmann_body`, target ኪስ, entry n6331) is the text of **ኪስ**
    (n6331: "crumena, loculus numorum: ፈትሐ፡ ኪሰ፡ ወአውጽአ፡
    ባሕርያተ፡ — he opened the purse and brought out **pearls**",
    Jsp. p. 370 — our stem inside that citation). The form is ወ +
    the plural of **ባሕርይ** (n3820: "subst.… Pl. ባሕርያት፡ margarita,
    unio"), standing in item 4's furnishings list: "ወጠረጴዛት
    ወደባትራተ ወባሕርያተ ወሖፃዳት — and tables, and tabernacles, **and
    pearls**, and rings". No purse stands in the clause.
    Counter-gloss available: **"and pearls" (n3820)**. Removed gloss
    begins: "i.q. كِيسٌ (כִּיס ܟܺܝܣܳܐ) crumena, loculus numorum…".
11. **በሕጉ (4 tokens: 1M 11:3; 1M 14:8; 1M 34:8; 2M 4:20, item 4's
    neighbouring verse) — "in his law" wearing an entry for ገንየ
    "to bow down".** Its live gloss (route `dillmann_body`, entry
    n8506) is the text of the bow-down entry (n8506: "I,1… pronum se
    inclinare, procumbere: ግነዩ፡ ወስግዱ፡ Dan. 3,5"). The form is በ +
    **ሕግ** (n974: "subst.… statutum, lex… ዐቀቡ፡ ሕጎ፡ — keep **his
    law**", 4 Esr. 9,31 — the suffixed form presented in the entry),
    and all four occurrences read "in his law": "ነበሩ በሕጉ ወበሥርዓቱ
    — they remained **in his law** and in his ordinance" (2M 4:20);
    "ኢሖረት በሕጉ — she did not walk **in his law**" (1M 11:3); the
    same construction at 1M 14:8 and 1M 34:8. No bowing stands in
    the form. Counter-gloss available: **"in his law" (n974)**.
    Removed gloss begins: "I,1 [جَنَأَ pronum se inclinavit…] Subj.
    ይግነይ፡ pronum se inclinare, procumbere…".
12. **ወአትኩን (1 token: 1M 14:10, item 5's verse) — "and do not be"
    wearing the entry for ሊቅ "elder".** Its live gloss (route
    `segmentation`, target ትኩን, entry n159) is the text of **ሊቅ**
    (n159: "subst.… provectus, senior aetate"). The clause is the
    Decalogue's false-witness command: "ወአትኩን ስምዓ በሐሰት ወኢትፍቱ
    ንዋየ ካልዕከ — **and do not be** a witness in falsehood, and do
    not covet your neighbour's goods" — read as ወ + ኢትኩን (the 2ms
    subjunctive of **ኮነ** n6290 with the negation, ኢትኩን 17× canon
    and standing in this corpus at 1M 8:30; ወኢትኩን at 2M 3:6 and
    2M 10:16, both gloss-NULL), ours writing አ for ኢ. No elder
    stands in the clause. Counter-gloss available: **"and do not
    be" (n6290) — MEDIUM, top of band** (the lexeme is a headword
    and the Decalogue frame fixes the sense; the አ/ኢ step is stated
    and the exact string is attested nowhere). Removed gloss begins:
    "(forma e ልሂቅ፡ contracta…) subst. (fem. ሊቅት፡…) provectus,
    senior aetate…".
13. **ዘአጠረየ (1 token: 1M 14:10, item 5's verse) — "which he
    acquired" wearing the entry for ሐጸረ "to enclose".** Its live
    gloss (route `dillmann_body`, target ሐጸረ, entry n986) is the
    text of **ሐጸረ** (n986: "I,1… circumdare vel cingere re… ሐጸሩኒ፡
    በሐሰት፡ — they surrounded me with falsehood", Hos. 11,12). The
    form is ዘ + **አጥረየ** (n8825: "II,1 acquirere, sibi comparare,
    opes, bona… ንዋይ፡ ዘአጥረየ፡ Job 20,29" — our exact string
    presented in the entry): "ወኵሉ ዘአጠረየ እኁከ — and all **which
    your brother acquired**". No enclosing stands in the clause.
    Counter-gloss available: **"which he acquired" (n8825)**.
    Removed gloss begins: "I,1 [amh. አጸረ፡; i.q. חָצַר…] Subj.
    ይሕጽር፡ circumdare vel cingere re…".
14. **አድጎ (1 token: 1M 14:10, item 5's verse) — "his donkey"
    wearing the entry for አሌለየ "to pass the night".** Its live
    gloss (route `dillmann_body`, entry n387) is the text of
    **አሌለየ** (n387: "quadril. II noctem transigere… ወአጽአነ፡ አድጎ፡
    — and he brought us out early", Kuf. p. 68 — our exact string
    inside that citation, there the adverb "early"). The form here
    is **አድግ** (n5899: "subst. m.… asinus, asina, ὑποζύγιον") with
    the 3ms suffix, 5× canon, standing in item 5's Decalogue pair:
    "እመሂ አድጎ ወእመሂ ብዕራዮ — whether **his donkey** or his ox". No
    night-passing stands in the clause. Counter-gloss available:
    **"his donkey" (n5899)**. Removed gloss begins: "quadril. II
    noctem transigere et noctu facere aliquid: ያሌሊ፡ በጸሎት…".
15. **ወዓመፃ (3 tokens: 1M 13:4; 1M 14:11, item 5's neighbouring
    verse; 2M 9:21) — "and iniquity" wearing the entry for ፓድረ
    "Jesuit".** Its live gloss (route `dillmann_body`, entry n12843)
    is the text of **ፓድረ** (n12843: "pādra, Pl. ፓድሮች፡… Jesuit,
    member of the Society of Jesus… መዝገበ፡ ዕልወት፡ ወዓመፃ፡ — the
    receptacle of crime **and iniquity**" — our exact string inside
    that citation). The form is ወ + **ዐመፃ** (n6962: "subst.…
    injustitia, iniquitas, improbitas, ἀδικία"), 71× canon as
    ዓመፃ, ours writing ዓ for ዐ, and all three occurrences read "and
    iniquity": "ወጽልሁት ወዓመፃ ወትዕግልት — and perversity **and
    iniquity** and uncleanness" (1M 14:11); the same vice-list at
    1M 13:4 and 2M 9:21. No Jesuit stands in any of the three
    clauses. Counter-gloss available: **"and iniquity" (n6962)**.
    Removed gloss begins: "pādra, Pl. ፓድሮች፡ pādročč Jesuit, member
    of the Society of Jesus…".

Adjacency notes (verse-mates and near forms, not flags):
**ብእሲተ** (6 tokens, glossed "woman of" — item 1's construct without
the final እ, at 1M 12:28, 1M 14:9, 1M 14:11, 1M 17:5, 1M 17:7,
2M 9:24); **በእደ** (13 tokens, glossed "in hand" — item 2's standard
spelling, three times in the same chapter at 1M 28:25, 28:26 and
28:29); **ወክ** (1 token at 2M 4:19, gloss NULL, route
`artifact_split` — item 4's split head, read below as ወ + ቅ written
ክ); **ቅብዓ** (1 token at 1M 29:16, gloss NULL, route
`dillmann_body_ambiguous` — item 4's construct standing whole,
itself awaiting the walk); **ወሖፃዳት** (2M 4:19, glossed with its
own entry n4720 "circulus, annulus" — item 4's rings, correct);
**ረሥዕዎ** (1M 28:28, glossed with ረስዕዎ n2118 "oblivisci" — item 2's
"they forgot him", correct behind its ሥ/ስ fold).

**Open questions, not flags.** (a) **ወቦአመ** (1M 28:28, item 2's
verse): "ወቦአመ አድኅኖሙ ብእደ ዮፍታሔ — and … he saved them by the hand
of Jephthah". Its live gloss (route `dillmann_body`, target ተለተተ,
entry n330) is the text of **ተለተተ** "to stammer" — almost certainly
the wrong lexeme, since that entry's citation merely contains the
string ("ቦአመ፡ ይትሌተት፡… ወቦአመ፡ ይነብብ፡"). The plausible readings —
ወ + ቦ + አመ "and there was a time when…" (compare ቦ አመ at 1M 28:25
and ወዘአመ at 28:26, the same judges-cycle frame) or ወበአመ behind a
ቦ/በ step — could not be separated in this pass: the exact string is
canon 0×, no Dillmann headword or body hit stands for it as a
temporal form, and በአመ itself is canon 0×. Because no counter-gloss
can be verified, the form is named here as an open question rather
than a flag; it is NOT settled by any ruling in this batch, and a
future ruling on it would replace that live gloss. (b) **ዘአድኃ**
(1M 28:28, item 2's verse): the first half of the split verb
"ዘአድኃ ኖሙ — who saved them", wearing the brief "village". The
lexeme is plain in context, but the form as it stands is a fragment
of a split word, so no standalone counter-gloss is proposed here;
named for awareness, not as a flag. (c) **ዋሲ** (2M 4:18, item 4's
neighbouring verse): "ወይሁብ ለሌ ዋሲ ዘሢመ — and he gives to the Levite
ዋሲ whom he appointed". Its live gloss (route `dillmann_headword`,
no entry in the CSV) is the brief "border (of Ethiopia)" — Dillmann
index headword n11018, a row the CSV does not carry — which does not
fit the clause, but no counter-reading could be verified in this
pass (canon 0×; the draft's aligned 4:18 renders the clause "He gave
these to the priest whom he had appointed" without a separate word
for ዋሲ). Named as an open question, not a flag.

---

## 1. ብእሲተእ — 2M 5:9 (1 token)

**Recommendation: "wife of" — MEDIUM, top of band.** Target ብእሲተ,
entry 4019.

The verse: "እንዘ ያወስቡ ብእሲተእ አቡሆሙ ወእኅተ እሞሙ ወይገብሩ ክውሎ እኩየ
ወያወስቡ እኅቶሙ ወአዝማዲሆሙ — while they marry the **wife of** their
father and the sister of their mother, and do all evil, and marry
their sisters and their kin". **ብእሲት** (n4019: "subst., fem.…
femina, mulier, plerumque adulta, sive nupta, sive innupta… ኮንኪ፡
ብእሲተ፡ Hez. 16,7") stands in its construct ብእሲተ 325× canon and
glossed "woman of" in this layer at its six corpus tokens, twice in
the same marriage construction ("ወሐዊረ ብእሲተ ብእሲ — and going to a
man's **wife**", 1M 14:9 and 14:11). The draft (its 5:8, one behind
the grid) renders our clause "They married their aunts and their
father's wives (stepmothers)". Stated limit: the exact string
ብእሲተእ is canon 0× with no Dillmann headword or body hit — the final
እ is unexplained (no suffix or particle of that shape fits the
construct before አቡሆሙ), and that unexplained letter is why this
grades MEDIUM, top of band, and not higher. The bulk run's other
one-edit candidates (ብእሲተኒ, ብእሲተከ) offer no sense here.

## 2. ብእደ — 1M 28:28 (1 token)

**Recommendation: "by the hand of" — MEDIUM, top of band.** Target
በእደ, entry 5872.

The verse: "ወቦአመ አድኅኖሙ ብእደ ዮፍታሔ ወካዕበ ረሥዕዎ ለእግዚአብሔር —
and … he saved them **by the hand of** Jephthah, and again they
forgot God". The same construction stands three times in the same
chapter with the standard spelling: "አድኅኖሙ በእደ ነቢያት — he saved
them **by the hand of** the prophets" (1M 28:25), "አድኅኖሙ በእደ
መሳፍንት — he saved them **by the hand of** the judges" (28:26), and
in the very next verse "ወአድኀኖሙ በእደ ጌዴዎን — and he saved them
**by the hand of** Gideon" (28:29). **በእደ** is 112× canon, glossed
"in hand" in this layer at its thirteen corpus tokens (በ + **እድ**
n5872 "manus", construct እደ 275× canon); ours writes ብ for በ.
Stated limits: the exact string ብእደ is canon 0× with no Dillmann
headword or body hit, and the 1M draft ends at chapter 7, so there
is no draft corroboration for 28:28 — the chapter's own three
parallels are what carry it to the top of MEDIUM. The other one-edit
candidates offer no sense here (ብእሲ "man", ብእ "say", ማእደ "table").

## 3. ብኩ — 3M 6:7 (1 token)

**Recommendation: "weep" — MEDIUM.** Target ብክዩ, entry 4035.

The verse: "አሌ ለክሙ ኃጥአን ብኩ ላዕለ ርእስክሙ እምቅድመ ትብጻሕክሙ ዕለተ
ሞትክሙ — woe to you, sinners; **weep** over yourselves before the day
of your death reaches you". **በከየ** (n4035: "I,1… flere, plorare…
ብክዩ፡ Jes. 15,2… ብክዩ፡ (κόπτεσθε) Jer. 4,8") presents the 2mpl
imperative ብክዩ in its own entry, 5× canon. The draft (aligned at
3M 6:7) renders our clause "O sinners, woe to you! Weep for
yourselves before the day of your death arrives". Stated limits,
plainly: the exact string ብኩ is canon 0× with no Dillmann headword
or body hit, and the formal step from ብኩ to ብክዩ is not a single
letter — the ይ of the imperative ending is missing and the vowel
order differs (ኩ against ክዩ) — so the recommendation rests on the
presented imperative, the woe-frame, and the draft, which is
context-grade evidence. The bulk run's other one-edit candidates
(ብሉ, ብላ, እኩ, ኵኩ…) offer no sense in the clause. If Kit prefers the
batch-38 discipline for formally gapped forms, the form holds with
በጎድ, unglossed, until a witness reads it plainly.

## 4. ብዓ — 2M 4:19 (1 token)

**Recommendation: "oil" — MEDIUM.** Target ቅብዓ, entry 3432. The hold
is the named alternative.

The verse is the furnishings list: "ወገብረ መራናታ ወሚሎናት ወጠረጴዛት
ወደባትራተ ወባሕርያተ ወሖፃዳት ወክ ብዓ ውጉዐ ለማሕቶተ ቅድሳት ወመንጦላዕት —
and he made a lampstand, and bowls, and tables, and tabernacles, and
pearls, and rings, and beaten **oil** for the lamps of the sanctuary,
and a curtain". The form as it stands is the tail of a split word:
the preceding token ወክ (gloss NULL, route `artifact_split`) carries
the ወ and, read as ክ for ቅ, the head of **ቅብዓ**, the construct of
**ቅብእ** (n3432: "subst.… oleum ἔλαιον Gen. 28,18; Lev. 2,1 seq.…
ቅብአ፡ ማኅቶት፡ — oil of the lamp"), which stands whole in this corpus
at 1M 29:16 ("ወአፈዮ ቅብዓ መንግሥት በእዴሁ — and he poured the **oil**
of the kingdom with his hand", itself gloss-NULL). The verse-mate
ውጉዐ is glossed from ውጉእ (n6814: "part. ictus, perfossus… ቅብአ፡
ዘዘይት፡ ውጉአ፡ — beaten oil of olive"), Dillmann's own citation being
this verse's exact collocation. The draft (aligned at 2M 4:19)
renders our clause "He provided pure oil for the lamps of the Holy
of Holies". Stated limits, plainly: the exact string ብዓ is canon 0×
with no Dillmann headword or body hit (ቅብዓ itself is canon 0×,
though it stands once in this corpus); the ruling reads a split
fragment, with the ቅ supplied from the preceding token behind a
ክ/ቅ step; and the bulk run's one-edit list (በዓ, ሰብዓ "seventy",
ብዓል "feast"…) contains no viable standalone reading. If Kit prefers
not to gloss a split tail, the form holds with በጎድ, unglossed, and
ወክ with it.

## 5. ብዕራዮ — 1M 14:10 (1 token)

**Recommendation: "his ox" — HIGH.** Target ብዕራይ, entry 4082.

The verse is the Decalogue list: "ወኢትፍቱ ንዋየ ካልዕከ ወኵሉ ዘአጠረየ
እኁከ እመሂ አድጎ ወእመሂ ብዕራዮ — and do not covet your neighbour's
goods, and all which your brother acquired, whether **his donkey**
or **his ox**". **ብዕራዊ** (n4082: "(Ex. 20,17; Ex. 22,9) et
crebrius ብዕራይ፡, nec non ብዕራ፡, subst.… bos, in specie bos arator,
armentum, Ex. 20,17; Ex. 22,9") presents the stem ብዕራይ in its own
entry — citing this very commandment, Ex. 20:17 — and ours adds the
proven 3ms suffix -ኦ (ብዕራይ + ኦ → ብዕራዮ), exactly as the
verse-mate አድጎ (flag 14) adds it to አድግ "donkey". The analysis is
an unambiguous stem + proven-affix, which is HIGH-grade evidence
under the standing discipline. Stated limits: the exact string
ብዕራዮ is canon 0× with no Dillmann headword or body hit, the stem
ብዕራይ is likewise canon 0× in the local canon copy though presented
in the entry, and the 1M draft ends at chapter 7, so there is no
draft corroboration for 14:10. The other one-edit candidates
(ብዕራሁ, ብዕራዊ, ብዕራዌ) are the same lexeme in other suffix shapes
and offer no competing sense.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ብእሲተእ | 2M 5:9 | "wife of" | MEDIUM, top (ብእሲተ construct 325× canon, glossed "woman of" at 6 tokens incl. the same marriage construction at 1M 14:9/11; ብእሲት n4019; the draft at its 5:8 renders "their father's wives"; stated: the final እ is unexplained and the exact string is attested nowhere) |
| 2 | ብእደ | 1M 28:28 | "by the hand of" | MEDIUM, top (the same construction አድኅኖሙ በእደ three times in the chapter, 28:25/26/29; በእደ 112× canon, glossed at 13 tokens; እድ n5872; ours writes ብ for በ; stated: no draft corroboration — the 1M draft ends at ch. 7 — and the exact string is attested nowhere) |
| 3 | ብኩ | 3M 6:7 | "weep" | MEDIUM (በከየ n4035 presents the 2mpl imperative ብክዩ, Jes. 15:2 and Jer. 4:8, 5× canon; the draft aligned renders "Weep for yourselves"; stated: the formal step ብኩ → ብክዩ is more than one letter and the exact string is attested nowhere — the hold is the named alternative) |
| 4 | ብዓ | 2M 4:19 | "oil" | MEDIUM (split tail of ወቅብዓ behind the preceding ወክ; ቅብእ n3432 "oleum", its construct ቅብዓ standing whole at 1M 29:16; ውጉዐ's entry n6814 cites ቅብአ ዘዘይት ውጉአ "beaten oil"; the draft aligned renders "pure oil for the lamps"; stated: a fragment ruling with a ክ/ቅ step — the hold is the named alternative) |
| 5 | ብዕራዮ | 1M 14:10 | "his ox" | HIGH (ብዕራዊ n4082 presents the stem ብዕራይ "bos" citing Ex. 20:17 itself; the proven 3ms suffix -ኦ, as in the verse-mate አድጎ "his donkey"; stated: no draft corroboration — the 1M draft ends at ch. 7 — and the exact string and stem are canon 0× in the local copy) |

All five carry recommendations; none falls in a class-approved
category, so all five come to Kit case-by-case. The walk took no
skip — indices 175–179 were all unsettled — so the batch is those
five indices in order. Landing-base arithmetic (verified live
above): if all five settle as recommended, **five** rows change from
null for **+5 forms / +5 tokens**, and no recorded chain target is
glossed by this batch, so no cascade is expected. From the current
live base that is **4,790 → 4,795 forms, 13,701 → 13,706 tokens**.
The live-error flags at the head of this file — ወኢያእምርዎ (2 tokens),
ወይገብሩ (12), ወጽልመት (3), ለእግዚ (3), አብሔር (11), ፀረ (5), ለነፍሳተ
(4), በዘሀሎክሙ (1), በፍሥሐ (2), ወባሕርያተ (1), በሕጉ (4), ወአትኩን (1),
ዘአጠረየ (1), አድጎ (1), ወዓመፃ (3); **fifteen flags, 54 tokens in
all** — are replacement-only and change no totals. Nine of the flag
counter-glosses carry HIGH-grade evidence (ወኢያእምርዎ n5446, ወጽልመት
n9145, ፀረ n9688, ለነፍሳተ n5324, ወባሕርያተ n3820, በሕጉ n974, ዘአጠረየ
n8825, አድጎ n5899, ወዓመፃ n6962 — each form stands in the wrong
entry's own citation, is presented in the right entry, or is the
right entry's headword in a proven affix form); ወይገብሩ (n8420),
ለእግዚ and አብሔር (n8605), በዘሀሎክሙ (n15), በፍሥሐ (n9874) and
ወአትኩን (n6290) are graded MEDIUM, top of band, and are labeled as
such in their entries. The cascade check found no candidate, and the
ይሰግዱ chain stands rejected and untouched. Adjacency items ride
with the batch for Kit's awareness, none of them settled by any
ruling here: ብእሲተ, item 1's construct; በእደ, item 2's standard
spelling; ወክ and ቅብዓ, item 4's split head and whole construct;
ወሖፃዳት and ረሥዕዎ, correct verse-mates; and the three open
questions stated above the items, ወቦአመ, ዘአድኃ and ዋሲ.

## Addendum — 2026-12-18 evening re-verification (base moved)

Tail batch 14 closed and applied after this dossier was written
(2026-12-18 ~13:21 PT report), so the base figures above are
superseded. Re-verified read-only against the live layer on
2026-12-18 evening (`bible_v2.db`, `mode=ro`; totals, the five
batch forms, the fifteen flags, and ይሰግዱ only — no full FK or
quick_check re-run):

- Live glossed totals: **4,839 forms / 13,750 tokens**; null-gloss
  residue **4,437 forms / 8,544 tokens** of 9,276 / 22,294 in all.
- All five batch-41 forms (ብእሲተእ, ብእደ, ብኩ, ብዓ, ብዕራዮ) still
  gloss-NULL, route `unresolved`, recorded target NULL, one token
  each — tail batch 14 touched none of them.
- All fifteen live-error flags still carry non-null glosses at the
  same token counts, **54 tokens in all**, replacement-only.
- ይሰግዱ still gloss-NULL (route `segmentation`, target ሰግዱ);
  its rejection on person-marking unchanged.

Corrected landing arithmetic: if all five settle as recommended,
**4,839 → 4,844 forms, 13,750 → 13,755 tokens**, no cascade
expected. Everything else in this dossier stands as written.
