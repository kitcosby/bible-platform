# Batch 36 pre-check dossiers — 2026-12-16

The next five front-list bulk-run MEDIUM forms after batch 35, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 36 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 150 (batch 35, indices
144, 145, 147, 148, 149 — ቍላፋን, ቍልዒየ, በለይስ, በሐሚተ, በማዕይተ — was ruled and
applied 2026-12-16), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). **No skip was needed**: indices 150–154 are all
currently null-gloss in the layer, so the batch is those five in order — በም,
በርቀ, በርኩ, በቍላ, በትእዛኡ — all one-token forms, all route `unresolved` with
recorded target NULL and the residue evidence "pass residue: no attestation
survived the passes". (The batch-28 lesson is applied throughout: a row's
state is reported as gloss-null vs glossed exactly, never inferred from its
route.) The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are
not in this stretch of the list and were not passed; neither of the two
unruled split pairs (ይገ + ብር at 2M 8:18, ጠሮሙ at 2M 3:8) is in this stretch
either. Live glossed totals verified before the walk: **4,343 forms / 13,254
tokens** (null-gloss residue 4,933 forms / 9,040 tokens of 9,276 forms /
22,294 tokens in all; the FK baseline is the standing 176,042, not re-run in
this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle without
Kit. All five were searched against the recorded class lists
(`recorded_classes.json`; `classes_parsed.json` constructs / chainsA /
chainsB) and none appears in any of them; none carries a recorded target in
the layer, so no recorded-target chain can fire for any of them, and none is
a recorded construct of a glossed stem, so the uncited-construct class cannot
fire either. Items 1, 3 and 4 are recommended below as artifact rejoins, but
they are **not** members of the recorded artifact class as recorded — their
rows are plain `unresolved` with no recorded rejoin — so that class cannot
reach them and they come to Kit case-by-case like the rest. Item 5 is a
suffixed noun in shape but is recorded as nothing. There is no hold in this
batch. The cascade check is reported in its own section below the flags:
**no candidates**, for the eighth consecutive check, with the adjacency
items named there (the three artifact mates ድረ, ዘገ, ቲሆሙ; the doublet mate
በትእዛዙ; and the standing holds re-verified untouched).

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords); the corpus itself
(`bible_v2.db`: `meqabyan_words` + `verses` + `meqabyan_gloss`, read-only);
the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness
transcriptions, no apparatus; all five batch forms spot-checked in the TEI —
በም, በርቀ and በርኩ in LIT1819Maccab.xml, በቍላ and በትእዛኡ in
LIT5840SecondEthioMaccabees.xml — each present once, with the grid's
spelling, including the three divided writings); the local study copy of
`canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82 canon files,
518,791 tokens), so canon attestation counts are cited from that file. The
Wikisource community draft translations (CC BY-SA 4.0, via Amharic) are
cited only as sense corroboration where they render the verse at all — they
are a draft, not an authority. Book 94 (items 4, 5) is rendered by the draft
and cited; book 93 (items 1, 2, 3) is Ge'ez-only by Kit's ruling, so no
draft rendering is claimed for them.

A note on the batch's shape: three of the five are a single word this
witness writes in two pieces — በም, the head of በምድረ "in the land of" (item
1); በርኩ, the tail of the relative clause ዘገበርከ "that you did" (item 3);
በቍላ, the head of በቍላቲሆሙ "in their valleys" (item 4) — and in each case
the TEI itself, not the grid, carries the division, so the rejoin is a fact
about this witness's word-division, not a conjecture about its letters. Of
the other two, one is a verb whose very collocation Dillmann's entry quotes
from a Maccabees manuscript (በርቀ ሥጋሆሙ, item 2), and one is a suffixed noun
whose standard spelling its own speaker repeats in the next verse (item 5).
There is no HIGH in this batch: every form's exact string is attested
nowhere, and each analysis carries one stated step the ruling — not a
chain — must do. The flag haul is again large — **fourteen wrong live
glosses, 21 tokens** — because item 1's verse is an Esther retelling dense
with strangers' entries, and three of the fourteen are the same
citation's-other-member mechanism in a single chapter pair (28:39–40 and
2M 1).

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Fourteen flags, 21 tokens in all. Every row below was re-read from the live
DB in this pass, and every occurrence of each flagged form was checked in
the corpus; all fourteen carry non-null glosses, so any correction Kit
orders **replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 1, 8, 9 and 10 are citation's-other-member matches (the
flagged string occurs inside a citation quoted in the wrong entry for a
different word); flags 2, 3, 4, 5, 6, 11, 12, 13 and 14 are wrong-entry
attachments on body, fold or segmentation matches; flag 7 is a body match
onto a look-alike brief.

1. **ወበህየኒ (4 tokens: 1M 7:21; 14:20; 14:21; 28:39, item 1's
   neighbouring verse) — "and there" wearing a brief for መስፍጥ
   "deceiver".** Its live gloss (route `dillmann_body`, entry n12892) is
   the brief text of **መስፍጥ** (n12892: "masfǝṭ subst. deceiver…"). The
   mechanism is visible in the wrong entry itself: n12892's own citation
   runs "ወበህየኒ፡ እምተቃርኖቱ፡ ለመስፍጥ" — where ወበህየኒ is the citation's
   other member and the entry's word is the deceiver noun. The form is
   ወ + **በህየኒ**, the locative adverb **ህየ** (n74: "adv. loci… ibi,
   illic; istuc, illuc") with its suffix, in all four verses: "ወበህየኒ
   ይትኃሠሠከ ወይትሐሰበከ ወይኴንነከ — and **there** you will be sought and
   reckoned and judged" (7:21, the judgment saying); "ወበህየኒ ኢኀደጉ
   አምዕዖቶ ለእግዚአብሔር — and **there** they did not abandon provoking God"
   (14:20, = 28:39, in the captivity); "ወበህየኒ ገነተ ትፍሥሕት እንተ ጽሉት
   ለጻድቃን — and **there** [is] the garden of gladness prepared for the
   righteous" (14:21, the paradise description). No deceiver stands in
   any of the four. Counter-gloss available, with its limit stated:
   **"and there" — MEDIUM** (the stem is a headword, n74, and the exact
   suffixed string is 4× canon, matching the corpus's four; the -ኒ
   suffix's precise force is inferred, not presented). Removed gloss
   begins: "masfǝṭ subst. deceiver (see also the comment below) ወበህየኒ፡
   እምተቃርኖቱ፡ ለመስፍጥ…".
2. **በህየኒ (1 token: 1M 28:40, item 1's verse) — "thereat" wearing the
   entry for ቀለጰ "to seize with claws".** Its live gloss (route
   `dillmann_body`, entry n3232) is the text of **ቀለጰ** (n3232: "I,1 et
   ቀልጰጰ፡ quadril. I [amh. ቀለበ፡ كُلَّابٌ harpago et مِخْلَبٌ aduncus
   unguis, خَلَبَ unguibus arripuit…"). The form is flag 1's word without
   the conjunction: "ወተምዕዓ እግዚአብሔር በህየኒ በእከዮሙ — and God was angry
   **thereat**, for their evil". No clawing is in the verse.
   Counter-gloss available, with the same limit as flag 1: **"thereat,
   at that" — MEDIUM** (ህየ n74; the exact string በህየኒ is 2× canon, in
   this corpus only here). Removed gloss begins: "I,1 et ቀልጰጰ፡
   quadril. I [amh. ቀለበ፡ كُلَّابٌ harpago et مِخْلَبٌ aduncus unguis…".
3. **ያብዕ (1 token: 1M 28:40, item 1's verse) — "that he pay in" wearing
   the entry for ግብር "action".** Its live gloss (route `fold_canon`,
   recorded target ያብእ, entry n8427) is the text of **ግብር** (n8427:
   "subst., m. et fem., Pl. ግበር፡ et ግብራት፡ actio, efficacia, ἐνέργεια
   Sap. 7,26…"). The form is the subjunctive of **አብአ** (n4055: "II,1
   intrare vel inire facere i.e. introducere, inducere") — the paying-in
   verb of the Esther scene this chapter retells: "ከመ ያብዕ ዕልፈ ዲናረ
   ለመዛግብተ ንጉሥ — that he **pay in** a thousand dinars to the king's
   treasurers" (cf. Est. 3:9, the silver weighed into the king's
   treasuries). No "action" noun stands in the clause. Counter-gloss
   available: **"that he pay in" (n4055; the target spelling ያብእ is 10×
   canon, ours writes ዕ for እ)**. Removed gloss begins: "subst., m. et
   fem., Pl. ግበር፡ et ግብራት፡ actio, efficacia, ἐνέργεια Sap. 7,26…".
4. **ኢይትርፍ (1 token: 1M 28:40, item 1's verse) — "shall not remain"
   wearing a bridal-gift text.** Its live gloss (route `segmentation`,
   recorded target ይትርፍ, entry n1028) is the text filed under **ሕፄ**
   (n1028: "subst. m. et. fem. donum sponsalicium, quod sponsus futurae
   uxori in peculium dat; dos…"). The form is ኢ + ይትርፍ, the negative
   imperfect of **ተርፈ** (n4269: "I,1… Subj. ይትረፍ፡ et **ይትርፍ**፡
   reliquum esse vel fieri, superesse, residuum esse, restare, Gen.
   7,23; Gen. 45,7…") — the entry presents our very stem spelling as the
   subjunctive: "ከመ ኢይትርፍ ዘርዖሙ — that their seed **shall not
   remain**". No bridal gift is in the decree. Counter-gloss available:
   **"shall not remain" (n4269)**. Removed gloss begins: "subst. m. et.
   fem. donum sponsalicium, quod sponsus futurae uxori in peculium dat;
   dos. De eo in F.N. 24 prae…".
5. **ወአዕዋፍ (2 tokens: 1M 4:5; 4:6, item 2's neighbouring verses) —
   "and birds" wearing the entry for ኀልቀ "to wear out".** Its live
   gloss (route `dillmann_body`, entry n4406) is the text of **ኀልቀ**
   (n4406: "I,1 intransit. [amh. አለቀ፡; hanc radicem cum خَلُقَ usu deteri,
   consumi composuerunt…"). The form is ወ + **አዕዋፍ**, the presented
   plural of **ዖፍ** (n7262: "subst.… coll. et Sing., **Pl. አዕዋፍ**፡…
   alites, animalia volucria cujusvis generis, in specie aves"), in both
   verses: "ወኢለከፉ ወራዊት ወአዕዋፍ ሥጋሆሙ — and beasts and **birds** did not
   touch their flesh" (4:5); "አንስርት ወአዕዋፍ እምሐሩረ ፀሐይ — eagles and
   **birds** [shaded them] from the heat of the sun" (4:6). Nothing wears
   out in either verse. Counter-gloss available: **"and birds" (n7262)**.
   Removed gloss begins: "I,1 intransit. [amh. አለቀ፡; hanc radicem cum
   خَلُقَ usu deteri, consumi composuerunt Ludolf lex. c. 647…".
6. **ለሥጋሆሙ (1 token: 1M 4:7, item 2's verse) — "to their bodies"
   wearing the entry for አስቆረረ.** Its live gloss (route `dillmann_body`,
   entry n2659) is the text of **አስቆረረ** (n2659: "quadril. II, passim
   አስቈረረ፡ [quod praefixo አስ፡ causativo e ቈረረ፡ frigidum esse
   propagatum putaveris…"). The form is ለ + **ሥጋሆሙ**, the exact string
   attested 3× canon, built on **ሥጋ** (n2003: "subst., plerumque m., Pl.
   ሥጋት፡…") + the 3mpl suffix: "ዖድዎ መላእክት ለሥጋሆሙ — angels surrounded
   **their bodies**" (lit. encircled to/about their flesh). No cooling
   is in the verse. Counter-gloss available: **"to their bodies"
   (n2003 family)**. Removed gloss begins: "quadril. II, passim
   አስቈረረ፡ [quod praefixo አስ፡ causativo e ቈረረ፡ frigidum esse
   propagatum putaveris; sed rectius…".
7. **ወመከረ (1 token: 1M 4:8, item 2's neighbouring verse) — "and he
   plotted" wearing a brief for ዓቄት "artisan".** Its live gloss (route
   `dillmann_body`, entry n12770) is the brief text of **ዓቄት** (n12770:
   "ʿāqet, አቄት፡ subst. 'artisan (mason, carpenter, silver or goldsmith,
   ironworker…'"). The form is ወ + the 3ms perfect of **መከረ** (n1437:
   "I,1 [respondent… arab. in malam partem مَكَرَ dolum struxit…] Subj.
   ይምክር፡ exquirere, explorare, tentare…"): "ወመከረ ወኃጥአ ዘይገብር… ከረየ
   ምድረ ወደፈነ ሥጋሆሙ — and the sinner who did [this] **plotted**… he dug
   the earth and buried their bodies", the king's secret burial of the
   five martyrs. No artisan is in the verse. Counter-gloss available,
   with its limit stated: **"and he plotted" — MEDIUM** (the lexeme is a
   headword, n1437, and the form is 2× canon; the plot sense rests on
   the entry's own malam-partem cognate note and the context, its
   presented senses running to examine/test). Removed gloss: the whole
   ዓቄት brief.
8. **ለኃምስቱ (1 token: 1M 4:8, item 2's neighbouring verse) — "for the
   five" wearing a citation inside the entry for ጠብት.** Its live gloss
   (route `segmentation`, entry n12646) is a citation text filed under
   **ጠብት** (n12646) whose quoted sentence runs "እስመ፡ ነበሩ፡ ምስሌሁ፡
   መጠነ፡ **ኃምስቱ፡ ምእት**፡ መስተፅዕናነ፡ አፍራስ…" ("five hundred horsemen") —
   our string is the citation's other member. The form is ለ + **ኃምስቱ**,
   the numeral of **ኃምስ** (n4455: "adj. num. (ordinale), fem. ኃምስት፡,
   quintus… c. suff. ኃምሱ፡ quintus (eorum)"), the exact string 1× canon
   and 17× in its unsuffixed family: "ወደፈነ ሥጋሆሙ ለኃምስቱ ሰማዕት — and
   he buried the bodies **of the five** martyrs" — the five are the
   chapter's whole subject. No five hundred, and no ጠብት, is in the
   verse. Counter-gloss available: **"for the five" (n4455 family)**.
   Removed gloss begins: "ṭabt subst. እስመ፡ ነበሩ፡ ምስሌሁ፡ መጠነ፡ ኃምስቱ፡
   ምእት፡ መስተፅዕናነ፡ አፍራስ፡ ድሩዓን…".
9. **ዘሶርያ (1 token: 2M 1:1, item 4's verse) — "of Syria" wearing the
   entry for ጸብሐ "to pay tribute".** Its live gloss (route
   `dillmann_body`, entry n9295) is the text of **ጸብሐ** (n9295: "I,2 et
   I,1 tributum, vectigal, stipendium pendere vel pensitare…") — whose
   own citation runs "ኰነኑ፡ ቄሌ፡ **ዘሶርያ**" ("the prefects of Syria"),
   making our string that entry's other member too. The form is ዘ +
   **ሶርያ** (n10390: "Syria et Syri"), the exact string 10× canon and
   the name 94×: "መቃቢስ ለአይሁድ በመሰጴጦምያ ዘሶርያ — the Maccabee [found]
   the Jews in Mesopotamia **of Syria**". No tribute is paid in the
   verse. Counter-gloss available: **"of Syria" (n10390)**. Removed
   gloss begins: "I,2 et I,1 tributum, vectigal, stipendium pendere vel
   pensitare, stipendiarium esse alicui: ኰነኑ፡ ቄሌ፡ ዘሶርያ…".
10. **ወቀተሎሙ (4 tokens: 2M 1:1, item 4's verse; 1:3; 8:14; 8:25) —
    "and they killed them" wearing the entry for መሐጸ "to strike".** Its
    live gloss (route `dillmann_body`, entry n1169) is the text of
    **መሐጸ** (n1169: "I,1 [i.q. מָחַצ percussit, concussit,
    conquassavit…] ferire, percutere: **መሐጾሙ፡ ወቀተሎሙ**…") — again the
    citation's other member: the strike verb's citation quotes our form
    as its sequel. The form is ወ + **ቀተሎሙ**, the 3mpl perfect of
    **ቀተለ** (n3450: "I,1… occidere, interficere, necare, trucidare")
    + the 3mpl object suffix, the exact string 55× canon, in all four
    verses: "ወቀተሎሙ በቍላቲሆሙ — and **they killed them** in their
    valleys" (1:1); "ወቀተሎሙ ለኵሎሙ በመጥባሕት — and he killed them all
    with the sword" (1:3); "ወነገሥተ አሕዛብኒ አግብኦሙ ታሕተ እዴሁ ወቀተሎሙ —
    and the kings of the nations he brought under his hand and killed
    them" (8:14); "ወሎሙኒ ቀተሎሙ… ወቀተሎሙ በአፈ ሐፂን — and them too he
    killed… and he killed them by the sword's edge" (8:25). Counter-gloss
    available: **"and they killed them" (n3450)**. Removed gloss begins:
    "I,1 [i.q. מָחַצ percussit, concussit, conquassavit; ܡܚܳܐ مَحَزَ
    مَحَصَ al.] ferire, percutere: መሐጾሙ፡ ወቀተሎሙ…".
11. **ወእትዌከፍ (1 token: 2M 3:10, item 5's neighbouring verse) — "and I
    will receive" wearing the entry for ነሥአ "to take up".** Its live
    gloss (route `dillmann_body`, recorded target ነሥአ, entry n4801) is
    the text of **ነሥአ** (n4801: "I,1 [נָשָׂא…] Subj. ይንሥአ… suscipere,
    tollere, elevare…"). The form is ወ + the 1cs imperfect of
    **ተወክፈ**, which has its own headword (n6699: "III,1 et ተወከፈ፡ III,2
    Reflex. **suscipere, accipere**, al. homines excipere aliquem
    hospitem: Hebr. 11,31; Matth. 10,40…"): "ወእትዌከፍ ንስሐ ዘገበርኩ —
    and **I will receive** the repentance that I made", God's answer in
    the covenant speech. The two verbs are near in sense — the flag is
    stated with that limit — but the row wears another lexeme's whole
    entry, lift-and-carry citations included, where its own entry stands
    in the lexicon. Counter-gloss available: **"and I will receive"
    (n6699)**. Removed gloss begins: "I,1 [נָשָׂא, etiam نَاشَ نَأَشَ
    نَشَأَ; amh. ነሣ፡] Subj. ይንሥአ፡…".
12. **ለይረሰየኒ (1 token: 2M 3:11, item 5's verse) — "that he make me"
    wearing the entry for ሐጽ "arrow".** Its live gloss (route
    `segmentation`, recorded target ረሰየኒ, entry n995) is the text of
    **ሐጽ** (n995: "subst., plerumque m., Plur. አሕጻ፡ et አሕጻት፡ sagitta,
    telum…"). The form is ለ + the subjunctive of **ረሰየ** (n2129: "I,2…
    ponere τιθέναι, injicere, indere, admovere" — in this speech, to
    make/appoint) + the 1cs object suffix: "ለይረሰየኒ እግዚአብሔር ከመ
    ኢይትፈለጥ እምኔከ — [he swore:] may God **make me** [such] that I not be
    separated from you; rather, ረሰየኒ — make me — what you desire". The
    verse itself supplies the control: its second half's bare **ረሰየኒ**
    wears n2129's text, correctly. No arrow is in the verse.
    Counter-gloss available: **"that he make me" (n2129)**. Removed gloss
    begins: "subst., plerumque m., Plur. አሕጻ፡ et አሕጻት፡ sagitta, telum
    [quamquam enim hebr. חֵץ a rad. חָצַץ provenit…".
13. **ዘምስሌከ (1 token: 2M 3:10, item 5's neighbouring verse) — "that
    is with you" wearing the entry for ዝኩ "that one".** Its live gloss
    (route `dillmann_body`, entry n7643) is the text of **ዝኩ** (n7643:
    "et ዝክቱ፡ pron. demonstr. ille, iste (gramm. § 146,1,b)…"). The form
    is ዘ + **ምስሌከ**, the preposition **ምስለ** (n1270: "praep.… cum",
    standing glossed from its own headword in this layer) + the 2ms
    suffix in its presented -ሌከ shape (ምስሌከ itself 224× canon, our
    exact string 6×): "አዓቅብ ኪዳንየ ዘምስሌከ — I will keep my covenant
    **that is with you**". No demonstrative stands in the clause.
    Counter-gloss available: **"that is with you" (n1270 family)**.
    Removed gloss begins: "et ዝክቱ፡ pron. demonstr. ille, iste (gramm.
    § 146,1,b). Compositum est ex ዝ፡ et ኩ፡…".
14. **ክሣድየ (1 token: 2M 3:12, item 5's neighbouring verse) — "my neck"
    wearing the entry for ኅባኔ "hem of a garment".** Its live gloss
    (route `dillmann_body`, entry n4563) is the text of **ኅባኔ** (n4563:
    "et ኅበኔ፡, subst. (gramm. § 120, a, β) limbus, ora vestis (fimbria,
    Lud.): ኅባኔ፡ መልበሱ፡ ἡ ὤα τοῦ ἐνδύματος Ps.…"). The form is **ክሣድ**
    (n6068: "collum, vid. sub ክሳድ") + the 1cs suffix, the exact string
    1× canon, in the stiff-necked idiom: "ወበግዝፈተ ክሣድየ — and by the
    stiffness of **my neck**", the penitent's catalogue of his own pride
    (pride of heart, stiffness of neck). No garment hem is in the verse.
    Counter-gloss available: **"my neck" (n6068)**. Removed gloss begins:
    "et ኅበኔ፡, subst. (gramm. § 120, a, β) limbus, ora vestis (fimbria,
    Lud.): ኅባኔ፡ መልበሱ፡ ἡ ὤα τοῦ ἐνδύματος Ps.…".

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ድረ** (1M 28:40, gloss NULL — item 1's pair mate, the second piece of
በምድረ as this witness divides it; its row's ambiguous body matches, ምምጻእ /
አውፅአ / መጋቢ, assert nothing, and the string is 0× canon as a standalone
word); **በእከዮሙ** (1M 28:40, gloss NULL — "for their evil", 7 tokens);
**በምዕር** and **መዓተ** (1M 28:40, both gloss NULL — the wrath pair around
item 1's decree); **አርጤክስስ** (1M 28:40, gloss NULL — Artaxerxes, the
Esther king, awaiting the walk); **ርእይዎሙ** (1M 4:7, gloss NULL — "they
saw them", item 2's governing verb); **ወአውሥእዎ** and **ወይቤልዎ** (1M 4:16,
both gloss NULL — "and the blessed martyrs answered him and said to him",
item 3's frame); **ዘገ** (1M 4:16, gloss NULL — item 3's pair mate, the
first piece of the divided relative clause, standing in the same verse);
**ቲሆሙ** (2M 1:1, gloss NULL — item 4's pair mate, the second piece of
በቍላቲሆሙ; its only other corpus occurrence, 1M 4:27's አስይፍ ቲሆሙ, is the
same divided tail of a suffixed plural, አስይፍቲሆሙ "their swords");
**በትእዛዙ** and **ትእዛዙ** (2M 3:12, both gloss NULL — item 5's doublet
mate and its stem-form, in the next verse's repeated clause); **አበውየ**
(2M 3:11, gloss NULL — "my fathers", item 5's closing comparison); **ቃለ**
(2M 3:12, gloss NULL — "the word of", 22 tokens; a different form from the
adjacency form ቃልየ, which is not in this stretch). Verse-mates checked and
**not** flagged: ወተምዕዓ (1M 28:40 — batch 34's correction "and he was
angry", standing); ፋርስ (1M 28:40 — Persia, own entry n11269); እምሕንደኬ
(1M 28:40 — India, the ህንድ entry's own presented form, grain); ዲናረ
(1M 28:40 — brief "denarius of", grain); ሥጋሆሙ (1M 4:7 — the ሥጋ entry
n2003, grain); ደብተራ, ብርሃን (1M 4:7 — own headwords); ኢንፈድየኩ (1M 4:16 —
Kit's segmentation ruling, standing, not re-opened here); ዚእግዚአብ / ሔር
(1M 4:16 — the divided divine name, pace/Kit rows standing); ቡሩካን (1M
4:16 — brief "the blessed ones"); ህየንተ (1M 4:16 — headword "instead of",
standing); በመሰጴጦምያ (2M 1:1 — Kit's variant ruling, gloss NULL, nothing
wrong asserted); መቃቢስ (2M 1:1 — own headword n10281); ዘአጥፍአ (2M 1:2 —
its own entry's causative text, grain); ኤዶማውያን, ወአማሌቃውያን (2M 1:2 —
own name entries); ትእዛዘ (2M 3:12 — brief "command of", standing);
ወበትዕቢተ (2M 3:12 — brief "pride"); ረሰየኒ (2M 3:11 — n2129's text,
correctly worn; flag 12's control).

Cascade check against batch 35's newly glossed forms (ቍላፋን, ቍልዒየ, በለይስ,
በሐሚተ, በማዕይተ — all five verified in this pass as standing glossed with
the recommended strings, route `kit_ruling`) and the standing class
approval (Kit, 2026-12-15): checked three ways. (a) Recorded-target chains
in the live layer: **none** — no unglossed row records any batch-35 form or
stem (ቈላፍ, ቍልዔ, በለስ, ሐሜት, ማዕዶተ / ማዕዶት) as its target. (b) Substring
scan of the unglossed residue for relatives of those stems: **none** — no
unglossed form contains ቈላፍ, ቍልዔ, በለስ, ሐሜ or ማዕዶ. (c) The bulk lists
(medium, low, still_unresolved): no entry outside the five's own records
names any of them as a candidate target in a way the chain class reaches.
Standing holds re-verified untouched in this pass: ለሌሎሙ, ለታልየ, ሉብኦ,
ሙኮኑ, ቃልየ, አግብርቲሁ, ነፍስየ, ወተዓየነ, ቢጾሙ and በፅልዕ all still gloss-NULL;
ሰበዎተ and ፈንዎቶሙ carry only their standing earlier rows; none is in this
stretch and no ruling proposed here touches any of them. The unruled split
pairs (ይገ + ብር at 2M 8:18; ጠሮሙ at 2M 3:8) are not in this stretch and are
not touched. The three artifact mates of this batch (ድረ, ዘገ, ቲሆሙ) are
adjacency only: following the batch-34 precedent (ዘፈ's artifact text named
both of its splits while ጠሮሙ's own row was not settled), each mate is named
in its item's recommended artifact text, and no mate's row is settled by
anything proposed here.

---

## 1. በም — 1M 28:40 (1 token)

### Occurrence

**1M 28:40** — ወተምዕዓ እግዚአብሔር በህየኒ (flag 2) በእከዮሙ ከመ ያጥፍዖሙ በምዕር
ወወደየ መዓተ ላዕለ አርጤክስስ ንጉሠ ከለዳውያን ከመ ያብዕ (flag 3) ዕልፈ ዲናረ ለመዛግብተ
ንጉሥ ወይኰንኖሙ በዕለተ እንተ ባቲ ተአምረ ከመ ኢይትርፍ (flag 4) ዘርዖሙ **በም** ድረ
ፋርስ እምሕንደኬ እስሰኮ ኢትዮጵያ — "And God was angry thereat for their evil,
to destroy them in wrath; and he cast wrath upon Artaxerxes, king of the
Chaldeans, that he should pay in a thousand dinars to the king's
treasurers, and punish them at the time that is in it(?) — so that their
seed should not remain **በም** the land of Persia, from India unto
Ethiopia." The verse is 1 Meqabyan 28's Esther retelling: the captive
Israelites have gone on sinning in Chaldea (28:38–39), God's anger falls on
Artaxerxes as its instrument, and the decree's scope is Esther's own
geography — the king whose realm runs "from India unto Ethiopia" (Est.
1:1), its treasuries filled by the destroyer's payment (Est. 3:9). Our
form is the head of the decree's place phrase: where the seed is not to
remain. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is
claimed.

### Bulk-run record

Tokens 1; candidate: "in what? (interrogative)"; missing: "engine stem
match was a coincidental Dillmann entry-body mention; function word, no
licit stem analysis; demoted from Layer 3". Refs: 1M 28:40.

### Evidence

The TEI itself divides the phrase: LIT1819 ch. 28 writes "ዘርዖሙ፡ በም፡ ድረ፡
ፋርስ" with word-dividers after both pieces — the division is this witness's
own, not the grid's. The rejoined compound is the language's ordinary
phrase: **በምድረ** is 140× canon, and its stem **ምድር** (n1586: "subst., m.
et fem., Pl. አምዳር፡ et ምድራት፡… **terra** i.e. orbis terrarum Gen. 1,1…")
is 612× canon in the construct ምድረ; ምድረ's own row stands glossed in this
layer ("earth of"). The second piece, ድረ, is attested nowhere as a word:
0× canon, and its layer row is an ambiguous body match wearing no gloss.
The verse's own frame closes the identification: the phrase is completed
by ፋርስ "Persia" (own entry n11269) and bounded by the Esther formula
እምሕንደኬ እስሰኮ ኢትዮጵያ "from India unto Ethiopia" (Est. 1:1) — the land
named is the Persian realm the decree runs over. The bulk run's
interrogative candidate was checked and set aside on the verse: the clause
is a decree's scope ("so that their seed should not remain in the land of
Persia"), no question is asked anywhere in it, and an interrogative በም
"in what?" leaves ድረ ungoverned and the clause without its place. The
witness's divided writing of compounds is this batch's recurring habit
(items 3 and 4 below divide a relative clause and a suffixed plural the
same way).

### Analysis

*Attested:* the rejoined compound and its sense (በምድረ, 140× canon; ምድር
n1586, headword, its construct glossed in this layer); the Esther
geography that frames the phrase (Persia; from India to Ethiopia); the
witness's own divided spelling of the phrase in the TEI. *Inferred:* our
string is the compound's first piece in that divided writing, and ድረ its
second. *Unknown:* any lexeme ድረ, or any attestation of በም as a free
form (canon 0× in both cases).

**Recommendation: ARTIFACT rejoin — "part of በምድረ, 'in the land of'
(split before ድረ in this witness)" — MEDIUM, top of the band.** Every
component of the rejoin is attested and the only rival reading (the
interrogative) does not parse in the verse; kept below HIGH because the
row's own string is a fragment attested nowhere, and the step — taking the
witness's word-division as division, not lexis — is the ruling's to do.
The mate ድረ is named in the artifact text and is not settled by it (the
batch-34 precedent).

---

## 2. በርቀ — 1M 4:7 (1 token)

### Occurrence

**1M 4:7** — ወሶበ ርእይዎሙ **በርቀ** ሥጋሆሙ ከመ እግረ ፀሐይ ወከመ ደብተራ ብርሃን
ዖድዎ መላእክት ለሥጋሆሙ (flag 6) — "And when they saw [that] their flesh
**shone** like the feet of the sun and like a tent of light, angels
surrounded their bodies." The verse stands in 1 Meqabyan 4's martyr
narrative: the five martyrs' bodies lie unburied and incorrupt (4:5: beasts
and birds — ወአዕዋፍ, flag 5 — did not touch them; 4:6: eagles and birds
shaded them from the sun's heat for days), and our verse is the discovery —
the flesh itself has become luminous, the sign that sends the king to the
secret burial of 4:8. Our form is the verse's only verb of shining,
governing the two light similes. Book 93 is Ge'ez-only by Kit's ruling; no
draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሠርቀ, ስርቀ, በሠርቀ, በረቀ, በርሀ,
በርህ, በርሐ, በርቃ, በርተ, በርኔ, በርዴ, በርጉ, በቈቀ, በወርቀ, ወርቀ, ዐርቀ, ዕርቀ, ዘርቀ,
ፀርቀ"; missing: "no UNIQUE one-edit target (Route F requires uniqueness);
no segmentation or root resolution". Refs: 1M 4:7.

### Evidence

Dillmann n3884: headword **በረቀ**, "I,1 [בָּרַק ܒܪܰܩ بَرَقَ] Subj. ይብርቅ፡
**fulgere, (micare, effulgere, splendere, coruscare)**: በዕጠሱ፡ ይበርቅ፡
ብርሃን፡ ἐπιφαύσκεται Job 41,9; እሳት፡ ይበርቅ፡ እምኔሁ፡ πῦρ ἐξαστράπτον Hez.
1,4; ወላትው፡ ይበርቅ፡ Nah. 3,3; στίλβειν Hez. 21,10… **በረቀ፡ ሥጋሆሙ፡ Macc.
f…**" — the entry's last citation is this very collocation, "their flesh
shone", quoted from a Maccabees manuscript: the lexicon attests the phrase
from this book itself. Canon: በረቀ 4×; our exact string በርቀ is 0× — it
differs from the entry's spelling in one vowel letter only (the second
radical's ä unwritten, ር for ረ) on an identical skeleton (b-r-q). The
subject fits the perfect's shape: ሥጋ (n2003) is "plerumque m.", so the
3ms perfect is the form the clause wants, and ሥጋሆሙ's own row stands
glossed from n2003 in this layer. No noun of this root is on hand (ብርቅ,
በርቅ both 0× canon and no headword in the CSV), so a nominal reading
("brightness of their flesh") has no form to stand on; the bulk run's
sixteen other one-edit strings are letter-neighbours of other roots (ሠርቀ
"stole", ወርቀ "gold" among them) with no place as this clause's verb. The
TEI spelling is the grid's (LIT1819, ch. 4).

### Analysis

*Attested:* the lexeme and its sense (በረቀ n3884, headword); this very
collocation presented in the entry's own citations, from a Maccabees
manuscript (በረቀ ሥጋሆሙ); the subject's gender, which the 3ms perfect
matches (ሥጋ "plerumque m.", n2003); the verse's frame — incorrupt flesh
unpacked by two light similes. *Inferred:* our string is that perfect in
this witness's one-letter-shorter spelling. *Unknown:* any attestation of
the exact string በርቀ (canon 0×, Dillmann 0).

**Recommendation: "shone" — MEDIUM, top of the band.** A headword verb in
the entry's own cited collocation from this book, in the verse whose whole
work is the shining; kept below HIGH because the entry's citation spells
በረቀ in full and the exact string is attested nowhere — the ruling, not a
chain, does the work (the batch-35 item-1 shape, one step closer: there
the presented form was quoted from Jeremiah, here it is quoted from
Meqabyan itself). The single rendering is the entry's central sense:
"their flesh shone".

---

## 3. በርኩ — 1M 4:16 (1 token)

### Occurrence

**1M 4:16** — ወአውሥእዎ ቡሩካን ሰማዕት ወይቤልዎ ንሕነሰ ኢንፈድየኩ እኩየ ህየንተ ዘገ
**በርኩ** ላዕሌነ ሀሎ እግዚአብሔር አምላክነ ዘይፈድየከ እስመ ፍዳሰ ዚእግዚአብሔር ውእቱ —
"And the blessed martyrs answered him and said to him: As for us, we do
not repay evil in return for **ዘገ በርኩ** upon us; there is the Lord our
God, who will repay you — for the repayment belongs to God." The verse is
the martyrs' answer to the penitent king of 4:13–15, and it is built as
the mirror of his own words. In his plea the king had said: "ምንተ እሁበክሙ
ዓሰበ ህየንተ **ዘገበርኩ** ላዕሌክሙ እኩየ — what reward shall I give you in
return for **the evil that I did** to you, for I did not know that this
judgment would find me?" — writing the relative clause whole. The martyrs
take up his frame piece by piece (ህየንተ … ላዕሌ—, the evil, the repaying)
and hand the repayment to God. Our form is the tail of their relative
clause, where the mirror wants "that you did". Book 93 is Ge'ez-only by
Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "(bless? be strong?) + I"; missing: "stem attested
only as a mention inside an unrelated entry (n12485); demoted from Layer
3". Refs: 1M 4:16.

### Evidence

The TEI divides the clause: LIT1819 ch. 4 writes "ህየንተ፡ ዘገ፡ በርኩ፡
ላዕሌነ" with dividers after both pieces — the witness's own segmentation,
as in items 1 and 4. The rejoined target is passim: **ዘገበርኩ** "that I
did" is 30× canon and **ዘገበርከ** "that you did" 42× (ገበርከ alone 87×) —
and the 1cs twin stands whole in the king's clause in this same speech,
two verses earlier in the TEI's continuous text, in the identical frame
(ህየንተ + relative clause + ላዕለ + suffix + እኩየ). The martyrs' clause is
that frame with the persons reversed: 1pl subject (ንሕነሰ ኢንፈድየኩ "we do
not repay"), the evil fronted as the thing not repaid (እኩየ after the
verb), the suffix turned to -ነ "us" (ላዕሌነ) — and the relative clause's
verb is therefore the 2ms, ዘገበርከ. Our string differs from that tail
(-በርከ) in the final letter only (ኩ for ከ), with the witness's divider
before it. The bulk run's blessing alternative was checked and set aside
on the sources: **በረከ** (n3900) is in its first sense "in genua
procumbere" (to kneel), no noun በርኩ is attested anywhere (canon 0×; no
headword or variant in the CSV on hand), and a free-standing "blessing"
leaves the martyrs' clause without the relative clause its parallel
demands. In this layer the clause's first piece, ዘገ (1 token, this verse
only in the corpus), stands gloss-NULL; canon gives it 1× elsewhere.

### Analysis

*Attested:* the parallel clause written whole in the king's mouth in the
immediately preceding speech (ዘገበርኩ, same frame); the rejoined target
forms passim in canon (ዘገበርከ 42×, ዘገበርኩ 30×); the witness's divided
writing of the clause in the TEI. *Inferred:* our divided, final-letter-
shifted string is the tail of that clause — ዘገበርከ with ከ written ኩ.
*Unknown:* any attestation of the exact string በርኩ (canon 0×, Dillmann
0); any form of the blessing reading.

**Recommendation: ARTIFACT rejoin — "part of ዘገበርከ, 'that you did'
(split after ዘገ in this witness, and written with final ኩ for ከ)" —
MEDIUM.** The parallel clause in the king's own speech is as close a
control as this corpus offers, and the mirror structure of the martyrs'
answer leaves the slot no other occupant; kept at MEDIUM — below the
band's top — because the identification takes both a word-division step
and a final-letter step, and the exact string is attested nowhere. The
mate ዘገ is named in the artifact text and is not settled by it (the
batch-34 precedent).

---

## 4. በቍላ — 2M 1:1 (1 token)

### Occurrence

**2M 1:1** — በእንተ ዘረከቦሙ መቃቢስ ለአይሁድ በመሰጴጦምያ ዘሶርያ (flag 9)
ወቀተሎሙ (flag 10) **በቍላ** ቲሆሙ እስከ ዓውደ ለኢየሩሳሌም እምኢያቦቅ ወእምጥፍዓ
ለገረግ ቅድስት — "Concerning what the Maccabee found for the Jews in
Mesopotamia of Syria: and they killed them **በቍላ** ቲሆሙ, as far as the
environs of Jerusalem, from Jabbok, and from the destruction of the holy
city." The verse is 2 Meqabyan's opening sentence, the book's whole
programme in one breath: the Moabite Maccabee's slaughter of the Jews of
Syrian Mesopotamia, its extent swept in a geographic arc (their valleys —
the environs of Jerusalem — from Jabbok — the holy city destroyed), which
1:2–3 then unpack (the camp from Samaria to Jerusalem, the killing by the
sword's edge, none spared but a few). Our form heads the extent phrase.
The Wikisource 2 Meqabyan draft renders the sentence (its ch. 1 unit [1]):
"…and killed them **in that region**, beginning from Jabbok all the way to
the square of Jerusalem; and it tells how he destroyed the country" —
cited for the geographic-extent reading only; the draft is loose and
reorders the arc's ends.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በላ, በሴላ, በቅላ, በቍለ, በቍላት,
በቍላዊ, በቍል, በቍር, በቍዐ, በቍዕ, በቍጠ, በቍጸ, በእላ, በኵላ, በዋላ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 2M 1:1.

### Evidence

The TEI divides the phrase: LIT5840 ch. 1 writes "ወቀተሎሙ፡ በቍላ፡ ቲሆሙ"
with dividers after both pieces — the witness's own segmentation, as in
items 1 and 3. The rejoined form's every component is attested: the stem
**ቈላ** (n3175: "subst., m. et fem., **Pl. ቈላት**፡… **vallis, locus
depressus et humilis**, regio…") is 30× canon and its presented plural
ቈላት 34×; the stem stands glossed in this layer through Kit's batch-34
ruling ቈላአ "valley of" (recorded target ቈላ, entry n3175); the 3mpl
suffix -ሆሙ is passim. The rejoined በቍላቲሆሙ — በ + the plural in its
construct-and-suffix shape, with this witness's ቍ-for-ቈ first vowel (the
batch-35 item-1 step) — is 0× canon as a whole string. The second piece,
ቲሆሙ, is no lexeme: its only other corpus occurrence is the same divided
tail of a suffixed plural, 1M 4:27's "አስይፍ ቲሆሙ" (for አስይፍቲሆሙ, "their
swords") — this witness splits the -ቲሆሙ tail off suffixed plurals, here
and there alike. The bulk run's other strings (በቅላ, በቍለ…) are
letter-neighbours of no lexeme that governs an extent phrase; the draft
reads the phrase as region (above).

### Analysis

*Attested:* the lexeme and its plural (ቈላ n3175, headword, Pl. ቈላት
presented; ቈላ 30× and ቈላት 34× canon); the stem's gloss standing in this
layer (ቈላአ "valley of", Kit's batch-34 ruling); the witness's divided
writing of the phrase, and its twin division of the same tail at 1M 4:27;
the arc structure of the sentence, which wants a land-word at its head.
*Inferred:* our string is the head of በቍላቲሆሙ, "in their valleys", in
that divided writing. *Unknown:* any attestation of the exact rejoined
string, or of our string as a free form (both 0× everywhere).

**Recommendation: ARTIFACT rejoin — "part of በቍላቲሆሙ, 'in their valleys'
(split before ቲሆሙ in this witness)" — MEDIUM.** The stem's gloss already
stands in the layer on Kit's own ruling, the plural is the entry's
presented form, and the mate fragment is demonstrably this witness's split
tail elsewhere in the corpus; kept below HIGH because the rejoined string
itself is attested nowhere and the first-vowel step rides with it — the
ruling, not a chain, does the work. The mate ቲሆሙ is named in the
artifact text and is not settled by it (the batch-34 precedent).

---

## 5. በትእዛኡ — 2M 3:11 (1 token)

### Occurrence

**2M 3:11** — ወውእተ ጊዜ ወጽአ እምግብ ወሰገደ ለነቢይ እንዘ ይብል ከመዝ ወከመዝ
ለይረሰየኒ (flag 12) እግዚአብሔር ከመ ኢይትፈለጥ እምኔከ አላ ረሰየኒ ዘፍቀድከ እስመ አነ
አምዓዕክዎ ለእግዚአብሔር ወኢሖርኩ **በትእዛኡ** ከመ አበውየ እስመ ንሕነሰ አልብነ ሕግ
ወለሊከ ተአምር ከመ ናመልክ ጣዖተ በከመ መሐሩነ አበዊነ — "And at that time he came
out of the pit and bowed to the prophet, saying: Thus and thus — may God
make me [such] that I not be separated from you; rather, make me what you
desire. For I angered God, and I did not walk **በትእዛኡ** as my fathers
[did]; for we have no law, and you yourself know that we worship idols,
as our fathers taught us." The verse stands in 2 Meqabyan 3's
Manasseh-shaped confession: the penitent has heard God's covenant answer
(3:9–10, flags 11 and 13), comes up out of the pit, and confesses — and
in the next verse he repeats our very clause of himself in the standard
spelling (3:12: "ዘአምዓዕኩ ትእዛዘ እግዚአብሔር ወኢሖርኩ በትእዛዙ ወኵነኔሁ ዘአዘዘኒ —
that I angered the commandment of God, and did not walk in his command
and his judgment that he commanded me"). Our form is the confession's
central admission: the commandment not walked in. The Wikisource 2
Meqabyan draft renders the verse (its ch. 3 unit [11]): "As we had no Law,
**I did not live firmly in His Command like my fathers**" — cited for the
sense, which it gives directly.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በትእዛዘ, በትእዛዙ, በትእዛዝ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 3:11.

### Evidence

Dillmann n5845: headword **ትእዛዝ**, "subst., fem. et m., Pl. ትእዛዛት፡,
potestas, imperium: እስመ፡ **በትእዛዝ**፡ ውእቱ፡ ቃሉ፡ ἐν ἐξουσίᾳ Luc. 4,32…" —
authority, command; the layer's own brief for its construct ትእዛዘ (28
tokens) is "command of". The suffixed paradigm is passim: ትእዛዘ 122×
canon, ትእዛዙ 36×, በትእዛዘ 31×, በትእዛዙ 5×, በትእዛዝ 4×. Our exact string
በትእዛኡ is 0× — it differs from the standard suffixed spelling in the
final syllable only (ኡ for ዙ: the suffix syllable's consonant unwritten)
on an identical frame (በ + ትእዛዝ + 3ms suffix). The verse itself fixes
the suffix: the speaker's God is third person throughout the confession
("I angered God… make me what you desire"), and the draft reads "His
Command". The control is the speaker's own repetition: 3:12 repeats the
clause with በትእዛዙ in the standard spelling, in the identical frame
(ወኢሖርኩ በ- + suffix + the judgment that follows) — the same speaker, the
same admission, one verse later; both በትእዛዙ and its stem-form ትእዛዙ
stand gloss-NULL in the layer (adjacency, below). The bulk run's three
strings are the paradigm's own members (the construct በትእዛዘ, the
suffixed በትእዛዙ, the bare stem በትእዛዝ): the run saw the family and
could not choose; the verse and its doublet choose the suffixed member.
The TEI spelling is the grid's (LIT5840, ch. 3).

### Analysis

*Attested:* the lexeme and its sense (ትእዛዝ n5845, headword; the layer's
brief "command of" for its construct); the suffixed paradigm in canon
(በትእዛዙ 5× among it); the doublet clause in the speaker's own repetition
in the next verse, in the standard spelling and the identical frame; the
draft's rendering of the verse with the 3ms suffix ("His Command").
*Inferred:* our string is that suffixed form in this witness's spelling,
the suffix syllable's ዝ unwritten. *Unknown:* any attestation of the
exact string በትእዛኡ (canon 0×, Dillmann 0).

**Recommendation: "in his command" — MEDIUM, top of the band.** A headword
noun in its presented suffix paradigm, in the frame its own speaker
repeats in the standard spelling in the next verse; kept below HIGH
because that doublet stands in the neighbouring verse, not the same
verse, and the exact string is attested nowhere — the ruling, not a
chain, does the work (the batch-35 item-3 shape, inverted: there the
control stood in the same verse in a different slot; here it stands in
the next verse in the identical slot). The single rendering follows the
layer's own brief for the stem: "I did not walk in his command, as my
fathers did".

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | በም | 1M 28:40 | ARTIFACT — part of በምድረ, "in the land of" (split before ድረ in this witness) | MEDIUM, top (the rejoined compound is 140× canon and its stem ምድር n1586 "terra" is glossed in this layer; the TEI itself divides the phrase, ድረ is 0× canon and no lexeme, and the Esther formula — Persia, from India to Ethiopia — fixes the place; the bulk run's interrogative "in what?" does not parse in the decree; the exact string as a free form is attested nowhere) |
| 2 | በርቀ | 1M 4:7 | "shone" | MEDIUM, top (በረቀ n3884 "fulgere, splendere", whose entry's own citations close with this collocation from a Maccabees manuscript — በረቀ ሥጋሆሙ; the subject ሥጋ is "plerumque m.", matching the 3ms perfect; ours is one vowel letter shorter and the exact string is attested nowhere) |
| 3 | በርኩ | 1M 4:16 | ARTIFACT — part of ዘገበርከ, "that you did" (split after ዘገ in this witness, final ኩ for ከ) | MEDIUM (the king's parallel clause in the immediately preceding speech writes the 1cs twin ዘገበርኩ whole in the identical frame, and the martyrs' answer is its person-reversed mirror; the targets are 42×/30× canon; the bulk run's blessing reading has no attested form — በረከ n3900 is "to kneel" in its first sense and no noun በርኩ exists on hand; the identification takes a division step and a final-letter step, exact string 0×) |
| 4 | በቍላ | 2M 1:1 | ARTIFACT — part of በቍላቲሆሙ, "in their valleys" (split before ቲሆሙ in this witness) | MEDIUM (ቈላ n3175 "vallis", Pl. ቈላት presented in the entry and 34× canon; the stem stands glossed in this layer by Kit's batch-34 ruling ቈላአ "valley of"; the mate ቲሆሙ is this witness's split tail of suffixed plurals, seen again at 1M 4:27; the draft reads the phrase as region; the rejoined string is attested nowhere and the first vowel is this witness's ቍ-for-ቈ step) |
| 5 | በትእዛኡ | 2M 3:11 | "in his command" | MEDIUM, top (ትእዛዝ n5845 "potestas, imperium", the layer's brief for its construct "command of"; the suffixed paradigm is passim — በትእዛዙ 5× canon — and the speaker repeats this very clause in the standard spelling in the next verse, 3:12; the draft renders "in His Command"; ours writes the suffix syllable without its ዝ and the exact string is attested nowhere) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk took no skip — indices 150–154 were all unsettled — so the batch
is those five indices in order. Landing-base arithmetic (verified live
above): if all five settle as recommended, **five** rows change from null
for **+5 forms / +5 tokens**. From the current live base that is **4,343 →
4,348 forms, 13,254 → 13,259 tokens**. The three artifact recommendations
(items 1, 3, 4) settle only the in-batch row each; their mates (ድረ at 1M
28:40, ዘገ at 1M 4:16, ቲሆሙ at 2M 1:1) are named in the artifact texts and
their rows are not settled, per the batch-34 precedent. The live-error
flags at the head of this file — ወበህየኒ (4 tokens), በህየኒ (1), ያብዕ (1),
ኢይትርፍ (1), ወአዕዋፍ (2), ለሥጋሆሙ (1), ወመከረ (1), ለኃምስቱ (1), ዘሶርያ (1),
ወቀተሎሙ (4), ወእትዌከፍ (1), ለይረሰየኒ (1), ዘምስሌከ (1), ክሣድየ (1);
**fourteen flags, 21 tokens in all** — are replacement-only and change no
totals. Twelve of the flag counter-glosses carry HIGH-grade evidence from
their own headwords, presented forms or exact canon strings (ያብዕ n4055,
ኢይትርፍ n4269, ወአዕዋፍ n7262, ለሥጋሆሙ n2003, ለኃምስቱ n4455, ዘሶርያ n10390,
ወቀተሎሙ n3450, ወእትዌከፍ n6699, ለይረሰየኒ n2129, ዘምስሌከ n1270, ክሣድየ
n6068, and flag 1's stem ህየ n74); two are graded MEDIUM and are labeled as
such in their entries (ወበህየኒ / በህየኒ — one family counted once here:
the locative stem is a headword but the -ኒ suffix's force is inferred;
and ወመከረ — the lexeme is a headword but its plot sense rests on the
entry's cognate note and the context). The cascade check found no
candidates, so no cascade gains ride with this batch. Adjacency items
ride with the batch for Kit's awareness, none of them settled by any
ruling here: ድረ, ዘገ and ቲሆሙ, the three artifact mates; በትእዛዙ and
ትእዛዙ, item 5's doublet pair in 3:12; በእከዮሙ, በምዕር, መዓተ and አርጤክስስ in
item 1's verse; ርእይዎሙ in item 2's; ወአውሥእዎ and ወይቤልዎ in item 3's;
አበውየ in item 5's verse; and ቃለ at 2M 3:12, a different form from the
held-over ቃልየ, which is not in this stretch.
