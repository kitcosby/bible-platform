# Batch 38 pre-check dossiers — 2026-12-18

The next five front-list bulk-run MEDIUM forms after batch 37, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 38 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 160 (batch 37, indices
155–159 — በትዕ, በአዕዖዳተ, በእሰት, በከቱ, በካልከ — was ruled by Kit 2026-12-18
"proceed as recommended" and its apply has committed: all five verified in
this pass as glossed, route `kit_ruling`, with the dossier's recommended
glosses), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). **No skip was needed**: indices 160–164 are all
currently null-gloss in the layer, so the batch is those five in order —
በኮረብ, በኵሉን, በዕከተ, በደወ, በጎድ — all one-token forms, all route
`unresolved` with recorded target NULL and the residue evidence "pass
residue: no attestation survived the passes". (The batch-28 lesson is
applied throughout: a row's state is reported as gloss-null vs glossed
exactly, never inferred from its route.) The standing holds ለሌሎሙ, ለታልየ,
ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list and were
not passed; neither of the two unruled split pairs (ይገ + ብር at 2M 8:18,
ጠሮሙ at 2M 3:8) is in this stretch either. Live glossed totals verified in
this pass, read 2026-12-18 08:09 and again 08:11 PT: **4,775 forms / 13,686
tokens** (null-gloss residue 4,501 forms / 8,608 tokens of 9,276 forms /
22,294 tokens in all; the FK baseline is the standing 176,042, not re-run in
this read-only pass). The base includes batch 37's five (pre-apply
4,770 / 13,681 + 5 / 5) and tail batch 13's mediums.

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle without
Kit. All five were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs / chainsA /
chainsB) and none appears in any of them as form, stem or target; none
carries a recorded target in the layer, so no recorded-target chain can
fire for any of them, and none is a recorded construct of a glossed stem, so
the uncited-construct class cannot fire either. There is one hold in this
batch (item 5). The cascade check is reported in its own section below the
flags: **no candidates**, with the adjacency items named there (ወበኮሬብሂ;
the glossed standard spellings በኵሉ, በዕለተ and በድወ / ወበድወ; ዛብሎን; and
the standing holds re-verified untouched). The ይሰግዱ chain was re-checked:
it still stands gloss-NULL (route `segmentation`, recorded target ሰግዱ),
its standing rejection on person-marking unchanged, and nothing in this
batch touches it.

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
በኮረብ, በኵሉን, በዕከተ and በደወ in LIT1819Maccab.xml, በጎድ in
LIT5840SecondEthioMaccabees.xml — each present once, with the grid's
spelling); the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens), so
canon attestation counts are cited from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Book 94 (item 5) is rendered by the draft and cited; book 93
(items 1–4) is Ge'ez-only by Kit's ruling, so no draft rendering is claimed
for them.

A note on the batch's shape: four of the five are each one letter away from
a standard spelling the corpus itself presents in the very collocation the
verse needs — at Horeb beside Mount Sinai (item 1), at all times with
ዘልፈ "always" standing guard (item 2), on the day of judgment, the exact
phrase four times elsewhere in this corpus (item 3), and desolate, the
standard spelling in the next verse of the same sentence (item 4). The
fifth, በጎድ (item 5), is the batch's hold: no lexeme of that spelling
exists in Dillmann, the CSV's Leslau range, or canon, and its forks —
the draft's "in power", a place name (Gad, Gog), "by fortune" — cannot be
separated on the evidence on hand, so it is presented as a hold with the
missing evidence stated, following the batch-32 precedent (ስዕዎ). There is
no HIGH among the recommendations: every form's exact string is attested
nowhere (canon 0× for all five), and each analysis carries one stated step
the ruling — not a chain — must do. The flag haul is again large —
**twenty-three wrong live glosses, 67 tokens** — headlined by ወኵሎ "and
all" (37 tokens) wearing the entry for አጥዋጥ, a land-measure word whose
citation happens to begin with our string.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty-three flags, 67 tokens in all. Every row below was re-read from the
live DB in this pass, and every occurrence of each flagged form was checked
in the corpus; all twenty-three carry non-null glosses, so any correction
Kit orders **replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The sweep covered each
item's verse and its immediate neighbours (±1 verse); it did not range
further, and that bound is stated plainly. The mechanisms are the standing
ones: citation's-other-member matches (flags 4, 10, 13, 18, 22, 23),
wrong-entry attachments on body, fold or segmentation matches (flags 3, 5,
6, 7, 8, 9, 11, 14, 15, 16, 17), noun-entry-for-verb-form attachments
(flags 12, 19), a name brief and a cross-reference brief wearing common
words (flags 1, 21), a segmentation onto a stranger's stem (flags 2, 20),
and one divided-writing tail (flag 21).

1. **አሊ (2 tokens: 1M 13:18, item 1's neighbouring verse; 3M 5:6) —
   "woe" wearing a name brief "Ḥawitu ʾAli".** Its live gloss (route
   `name`, no entry) is a personal-name brief. The form is the woe
   interjection in its standing construction: **አሌ** (n5384: "interj.
   dolentis vel minantis: vae … Pl. m. **አሌ፡ ለክሙ** … Matth. 23,13") —
   "አሊ ለክሙ ኅቡረ ትወርዱ ውስተ መቅሠፍት — **woe to you**, together you will go
   down into affliction" (13:18); "አሊ ለከ እስመ ትትፈደይ — **woe to you**,
   for you will be repaid" (3M 5:6). No person named Ali stands in either
   verse. Counter-gloss available: **"woe" (n5384) — MEDIUM** (the
   construction is presented in the entry; our spelling writes ሊ for ሌ
   and the exact string is canon 0×). Removed gloss: the whole
   "Ḥawitu ʾAli" brief.
2. **ወእቱ (1 token: 1M 13:18, item 1's neighbouring verse) — "and he"
   wearing the entry for አተወ "to come home".** Its live gloss (route
   `segmentation`, recorded target እቱ, entry n5674) is the text of
   **አተወ** (n5674: "I,1 … Imperat. እቱ፡ … domum venire vel ire…"). The
   form is ወ + **ውእቱ** (n6672: "pron. pers. III p. … he"), the exact
   string 12× canon: "በዘመሐርክሙ ወእቱ ወአጋንንቲሁ — in what he taught you,
   **he** and his demons". No coming or going is in the clause.
   Counter-gloss available: **"and he" (n6672)**. Removed gloss begins:
   "I,1 [אָתָה ܐܶܬܳܐ أَتَا et أَتَى] Subj. ይእቱ፡ … domum (vel in patriam)
   venire…".
3. **ያማስኑ (2 tokens: 1M 15:18, item 2's verse; 24:22) — "who spoil"
   wearing the entry for ጥንቃቄ "subtlety".** Its live gloss (route
   `dillmann_body`, entry n8944) is the text of **ጥንቃቄ** (n8944: "subst.
   subtilitas…"). The form is the 3mpl imperfect of **አማሰነ** (n1297:
   "II … corrumpere, vitiare… perdere, delere, conficere"), the exact
   string 13× canon, in both verses: "ወእለ ያማስኑ ዓፀደ ወይኖሙ — and those
   who **spoil** their vineyards" (15:18); "ከመ ያማስኑ ነፍሰ ብዙኃን — that
   they may **destroy** the souls of many" (24:22). No subtlety is in
   either clause. Counter-gloss available: **"who spoil" (n1297)**.
   Removed gloss begins: "subst. subtilitas, viri doctissimi et
   gnarissimi Jsp. p. 288…".
4. **ወይነሥኡ (3 tokens: 1M 15:18, item 2's verse; 21:14; 3M 10:15) —
   "and they take away" wearing the entry for አስተንድአ "to exact from
   others".** Its live gloss (route `dillmann_body`, entry n5149) is the
   text of **አስተንድአ** (n5149: "IV,1 … sibi ab aliis exigere vel abigere
   facere aliquid i.e. aliena ad se rapere: ዘአስተናድአ፡ **ወነሥአ**…") —
   our stem inside that entry's citation. The form is ወ + the 3mpl
   imperfect of **ነሥአ** (n4801: "I,1 … suscipere, tollere, elevare"),
   the exact string 18× canon, in all three verses: "ወይነሥኡ መራዕይሆሙ —
   and **they take away** their flocks" (15:18); "ወይነሥኡ ፄዋ ደቂቀ ፀሮሙ
   — and they take away the captives of their enemies' children" (21:14);
   "ወይነሥኡ አሰቦሙ — and they receive their reward" (3M 10:15).
   Counter-gloss available: **"and they take away" (n4801)**. Removed
   gloss begins: "IV,1 (Did. ed. Platt p. 32) et አስተናድአ፡ IV,3 sibi ab
   aliis exigere…".
5. **መራዕይሆሙ (1 token: 1M 15:18, item 2's verse) — "their flocks"
   wearing a brief "spectacles".** Its live gloss (route `fold_dillmann`,
   no entry) is the brief "spectacles". The form is the presented plural
   of **መርዔት** (n2322: "subst. … **Pl. መራዕይ**፡ … jumenta et armenta
   et pecus pastum ducta, grex (ἀγέλη, ποίμνιον…)") + the 3mpl suffix,
   the exact string 2× canon: "ወይነሥኡ መራዕይሆሙ ወይጠብኡ አልህምቲሆሙ — and
   they take away **their flocks** and slaughter their cattle". No
   spectacles are in the verse. Counter-gloss available: **"their
   flocks" (n2322)**. Removed gloss: the whole "spectacles" brief.
6. **ወይጠብኡ (1 token: 1M 15:18, item 2's verse) — "and they slaughter"
   wearing the entry for ልቡይ "rash, erroneous".** Its live gloss (route
   `segmentation`, recorded target ጠብኡ, entry n313) is the text of
   **ልቡይ** (n313: "part. temerarius, errore oriundus…"). The form is ወ +
   the 3mpl imperfect of **ጠብሐ** (n8873: "I,1 … mactare, jugulare ad
   esum"), in the livestock catalogue of 15:18 (flag 5's clause). No
   rashness is in the clause. Counter-gloss available: **"and they
   slaughter" (n8873) — MEDIUM, top of the band** (the lexeme is a
   headword and the clause fixes the sense; the exact string is canon
   0×). Removed gloss begins: "part. temerarius, errore oriundus, ob
   erroris periculum reprobandus…".
7. **አልህምቲሆሙ (2 tokens: 1M 15:18, item 2's verse; 21:12) — "their
   cattle" wearing the entry for መከነ "to be sterile".** Its live gloss
   (route `dillmann_body`, recorded target መከነ, entry n1452) is the text
   of **መከነ** (n1452: "I,1 … sterilem, infoecundum esse vel fieri").
   The form is the presented plural of **ላህም** (n149: "subst. … **Pl.
   አልህምት**፡ … bos … βόες, μόσχοι, βουκόλια, boves, armenta") + the 3mpl
   suffix, in both verses: "ወይጠብኡ አልህምቲሆሙ በቅድሜሆሙ — and they
   slaughter **their cattle** before them" (15:18); "ወበምህርካ
   አልህምቲሆሙ ለጸላዕቱ — and in the spoil of **their cattle** from his
   enemies" (21:12). No sterility is in either clause. Counter-gloss
   available: **"their cattle" (n149)**. Removed gloss begins: "I,1 [amh.
   id.; proprie, ut videtur, inhiberi, subsistere…] Subj. ይምክን፡
   sterilem…".
8. **ወኢይክሉ (1 token: 1M 15:18, item 2's verse) — "and they cannot"
   wearing the entry for ለበየ "to stammer".** Its live gloss (route
   `dillmann_body`, entry n310) is the text of **ለበየ** (n310: "I,2 …
   lingua hesitare, errare…"). The form is ወ + ኢ + the 3mpl imperfect of
   **ክህለ** (n5967: "I,1 … Imperf. plerumque **ይክል**፡ … posse, valere"),
   the exact string 26× canon: "ወኢይክሉ አድኅኖቶሙ — and **they cannot**
   save themselves". No stammering is in the clause. Counter-gloss
   available: **"and they cannot" (n5967)**. Removed gloss begins: "I,2
   [rad. in caeteris linguis haud obvia…] lingua hesitare…".
9. **ተዓውቀ (1 token: 1M 7:27, item 3's neighbouring verse) — "it is
   known" wearing the entry for ሃይማኖት "faith".** Its live gloss (route
   `dillmann_body`, entry n79) is the text of **ሃይማኖት** (n79: "subst. …
   fides qua creditur; fidelitas"). The form is the III,1 of the know
   root, presented as **ተዐውቀ** (n7236: "III,1 animadverti, percipi,
   cognosci, agnosci"), our spelling writing ዓ for ዐ: "ናሁኪ ተዓውቀ ከመ
   በቃለ እግዚአብሔር የሐይው ምውታን — behold, **it is known** that by the word
   of God the dead live". No faith noun stands in the clause.
   Counter-gloss available: **"it is known" (n7236)**. Removed gloss
   begins: "(ܗܰܝܡܳܢܽܘܬܐ) peregrinae formationis, ab Aramaeis petitum…
   fides…".
10. **እግሮሙ (2 tokens: 1M 7:28, item 3's verse; 34:7) — "their foot"
    wearing the entry for አድኀፀ "to make slip".** Its live gloss (route
    `dillmann_body`, entry n8039) is the text of **አድኀፀ** (n8039: "II,1
    facere ut aliquis lapset in lubrico… ኢይደግም፡ አድኅፆቶሙ፡ **እግሮሙ**፡
    4 Reg. 21,8") — our string inside that entry's citation. The form is
    **እግር** (n5910: "subst. … pes") + the 3mpl suffix, the exact string
    5× canon, in both verses, each the Deuteronomy 32:35 quotation: "ወበጊዜ
    ይድኅፅ እግሮሙ — and in time **their foot** shall slip" (7:28; 34:7 the
    same). Counter-gloss available: **"their foot" (n5910)**. Removed
    gloss begins: "II,1 facere ut aliquis lapset in lubrico vel fallatur
    pede…".
11. **ኊልቈሙ (1 token: 1M 7:28, item 3's verse) — "their reckoning"
    wearing the entry for ውኩፍ "accepted, pleasing".** Its live gloss
    (route `segmentation`, recorded target ኊልቈ, entry n6701) is the text
    of **ውኩፍ** (n6701: "part. acceptus, gratus…"). The form is the
    construct of the number/reckoning noun (**ኍልቍ** n4418: "subst. …
    enumeratio, numerus"; the construct spelling ኊልቈ is 12× canon) + the
    3mpl suffix, closing the Deuteronomy quotation: "እስመ ቀርበ ዕለት
    ኊልቈሙ — for the day of **their reckoning** is near" — and its twin
    ኊልቆሙ stands gloss-NULL in the parallel quotation at 34:7. No
    acceptance is in the clause. Counter-gloss available, with its limit
    stated: **"their reckoning" (n4418) — MEDIUM** (the noun is a
    headword and the construct string is canon-attested; the reckoning
    sense in this quotation — Deuteronomy's "day of their calamity" —
    rests on the context, not on a presented citation). Removed gloss
    begins: "part. acceptus, gratus: አእመርነ፡ ከመ፡ ውኩፍ፡ ስእለትከ…".
12. **አቀትል (1 token: 1M 7:29, item 3's neighbouring verse) — "I kill"
    wearing the entry for ቀትል "slaughter".** Its live gloss (route
    `segmentation`, recorded target ቀትል, entry n3457) is the text of the
    noun **ቀትል** (n3457: "subst. … caedes, interfectio, occisio"). The
    form is the 1sg imperfect of **ቀተለ** (n3450: "I,1 … occidere,
    interficere, necare"), in the Deuteronomy 32:39 quotation: "አነ
    እግዚአብሔር አቀትል ወአሐዩ — I, the Lord, **kill** and make alive".
    Counter-gloss available: **"I kill" (n3450) — MEDIUM, top of the
    band** (the lexeme is a headword and the quotation fixes person and
    sense; the exact string is canon 0×). Removed gloss begins: "subst.,
    plerumque m. … caedes, interfectio, occisio, nex, homicidium…".
13. **ወኵሎ (37 tokens; 1M 35:5 ×2, item 4's verse, and 35 further
    tokens across all three books) — "and all" wearing the entry for
    አጥዋጥ, a land measure.** Its live gloss (route `dillmann_headword`,
    entry n12310) is the text of **አጥዋጥ** (n12310: "subst. **ወኵሎ**፡
    ገራውሂሆን፡ ወፂኦታቲሆን፡ ወአንቅዕቲሆን፡ †ወአጥዋጢሆ(ን፡)† **ወኵሎ**፡ ዘቦን…
    ‘Tutti i campi, i pascoli, le sorgenti, gli ʾaṭwāṭ…’") — our string
    twice inside that entry's land-grant citation. The form is ወ + the
    accusative of **ኵሉ** (n5982: "Acc. **ኵሎ**፡ … omnis, omnes … et
    omnia"), the exact string 580× canon: "ወኵሎ ዘርእያ ቀዳሜ ይጠፍሕ እደዊሁ —
    and **everyone** who saw her before claps his hands"; "ምልዕተ ላዕሌሃ
    በረከተ ወኵሎ ሠናያተ — full of blessing and **all** good things" (35:5,
    both tokens). No land measure stands in any of the 37 clauses checked.
    Counter-gloss available: **"and all" (n5982)**. Removed gloss begins:
    "subst. ወኵሎ፡ ገራውሂሆን፡ ወፂኦታቲሆን፡ ወአንቅዕቲሆን፡ †ወአጥዋጢሆ(ን፡)†…".
14. **ዘርእያ (1 token: 1M 35:5, item 4's verse) — "who saw her" wearing
    the entry for ነገረ "to speak".** Its live gloss (route
    `dillmann_body`, entry n5195) is the text of **ነገረ** (n5195: "I,1 …
    loqui vel dicere"). The form is ዘ + the perfect of **ርእየ** (n2239:
    "I,1 … videre") + the 3fs suffix, the exact string 7× canon, in the
    Lamentations 2:15 frame of flag 13's clause. No speaking is in the
    clause. Counter-gloss available: **"who saw her" (n2239)**. Removed
    gloss begins: "I,1 [amh. id.; vicina videntur קָרָא קَرْقَرَ…], Subj.
    ይንግር፡, loqui vel dicere…".
15. **ወይትፋፀይ (1 token: 1M 35:5, item 4's verse) — "and he hisses"
    wearing the entry for ቈጸረ "to bind".** Its live gloss (route
    `fold_canon`, recorded target ወይትፋጸይ, entry n3693) is the text of
    **ቈጸረ** (n3693: "I,1 … constringere, colligare, nodare") — the fold
    target is the right stem, the entry attached to it is not. The form
    is ወ + the 3ms imperfect of **ተፋጸየ** (n10137: "III,3 … sibilare:
    መንፈስ፡ **ዘይትፋጸይ**፡ συρίζον Sap. 17,17"), the fold spelling
    ወይትፋጸይ 2× canon: "ወይትፋፀይ ላዕሌሃ እንዘ ይብል — and **he hisses** over
    her, saying", the Lamentations frame again (clap, hiss, "is this the
    city…?"). No binding is in the clause. Counter-gloss available:
    **"and he hisses" (n10137)**. Removed gloss begins: "vel ቈፀረ፡ I,1
    [ܩܛܰܪ קָשַׁר; amh. ቋጠረ፡] Subj. ይቍጽር፡ constringere…".
16. **ምልዕተ (1 token: 1M 35:5, item 4's verse) — "full of" wearing the
    entry for ፓድረ "Jesuit".** Its live gloss (route `dillmann_body`,
    recorded target ፓድረ, entry n12843) is the text of **ፓድረ** (n12843:
    "pādra, Pl. ፓድሮች፡ pādročč Jesuit, member of the Society of Jesus").
    The form is the feminine construct of **ምሉእ** (n1091: "part. plenus,
    repletus, completus … ምልእት፡ እምኵሉ፡ ጸጋ፡ … ሀገር፡ እንተ፡ **ምልእት**፡
    ሕዝበ፡ Thren. 1,1"), our spelling writing ዕ for እ: "አኮኑ ዛቲ ሀገር እንተ
    ምልዕተ ላዕሌሃ በረከተ — is this not the city that was **full of**
    blessing upon her?" No Jesuit is in the verse. Counter-gloss
    available: **"full of" (n1091) — MEDIUM** (the lexeme and its
    feminine form are presented, the Lamentations citation among them;
    the exact construct spelling is canon 0×). Removed gloss begins:
    "pādra, Pl. ፓድሮች፡ pādročč Jesuit, member of the Society of Jesus…".
17. **ክሣዳ (1 token: 1M 35:6, item 4's neighbouring verse) — "her neck"
    wearing the entry for መተረ "to cut".** Its live gloss (route
    `dillmann_body`, recorded target መተረ, entry n1345) is the text of
    **መተረ** (n1345: "I,1 … secuit, amputavit … desecare, praecidere").
    The form is **ክሳድ / ክሣድ** (n6169: "subst. … collum, cervix") + the
    3fs suffix: "ወአንኃት ክሣዳ እስከ የኃሥራ እግዚአብሔር — and she lowered
    **her neck** until God brings her low", the pride catalogue of 35:6
    (heart magnified, head lifted, neck lowered). No cutting is in the
    clause. Counter-gloss available: **"her neck" (n6169)**. Removed
    gloss begins: "I,1 [i.q. مَتَرَ et بَتَرَ secuit, amputavit…] Subj.
    ይምትር፡ desecare…".
18. **ትዕቢቶሙ (2 tokens: 1M 35:6, item 4's neighbouring verse; 6:18) —
    "their pride" wearing the entry for ሰዐረ "to rescind, abolish".**
    Its live gloss (route `dillmann_body`, entry n2987) is the text of
    **ሰዐረ** (n2987: "I,1 … rescindere, dirumpere, dissolvere, violare").
    The form is **ትዕቢት** (n7165: "subst. … superbia, insolentia,
    arrogantia, fastus") + the 3mpl suffix, the exact string 4× canon, in
    both verses: "ወበእንተ ትዕቢቶሙ ለዕለ ይነብሩ ውስቴታ — and because of
    **their pride**, [the pride] of those who dwell in her" (35:6);
    "ወይሥዕር ትዕቢቶሙ ለዕሃያላን — and he will abolish **the pride** of the
    mighty" (6:18, where the wrong entry's own verb stands as the
    clause's verb). Counter-gloss available: **"their pride" (n7165)**.
    Removed gloss begins: "transit. et ስዕረ፡ intransit. I,1 [potestas
    verbi prima est in disscindendo…] rescindere…".
19. **ወየሐሰብ (1 token: 2M 8:7, item 5's neighbouring verse) — "and he
    thinks" wearing the entry for ሐሳብ "reckoning, account".** Its live
    gloss (route `segmentation`, recorded target ሐሰብ, entry n689) is the
    text of the noun **ሐሳብ** (n689: "subst. … supputatio, computus,
    aestimatio"). The form is ወ + the 3ms imperfect of **ሐሰበ** (n685:
    "I,1 … putavit, imputavit, cogitavit … numeravit, putavit,
    reputavit"): "ወየሐሰብ በልቡ ከመ እምኔሁ ይሠርክ ፀሐይ — and **he thinks**
    in his heart that the sun rises from him". Counter-gloss available:
    **"and he thinks" (n685) — MEDIUM, top of the band** (the lexeme is a
    headword and the clause fixes person and sense; the exact string is
    canon 0×). Removed gloss begins: "subst., m., Pl. ሐሳባት፡ supputatio,
    computus, aestimatio…".
20. **ይሠርክ (1 token: 2M 8:7, item 5's neighbouring verse) — "rises"
    wearing the entry for ሰርክ "evening".** Its live gloss (route
    `segmentation`, recorded target ሠርክ, entry n2596) is the text of
    **ሰርክ** (n2596: "subst. vespera, vesperus, tempus vespertinum").
    The form is the 3ms imperfect of **ሠረቀ** (n1768: "I,1 … Subj.
    **ይሥርቅ**፡ oriri, exoriri, de sideribus: Gen. 32,32; Ex. 22,2;
    Num. 24,17; Ps. 103,23"), our spelling writing ክ for ቅ, in flag 19's
    clause — the sun **rising** from the tyrant, the opposite end of the
    day from the gloss attached. Counter-gloss available: **"rises"
    (n1768) — MEDIUM** (the lexeme and its subjunctive are presented;
    the exact string is canon 0× and the ክ/ቅ step is the ruling's to
    do). Removed gloss begins: "subst. vespera, vesperus, tempus
    vespertinum (ἑσπέρα, δείλη)…".
21. **ሥእ (1 token: 2M 8:8, item 5's verse) — tail of ወይነሥእ "and he
    takes" wearing the entry for ሥእነ "to be unable".** Its live gloss
    (route `dillmann_body`, recorded target ሥእነ, entry n1893) is the
    cross-reference text of **ሥእነ** (n1893: "non posse vid. sub ስእነ፡").
    The form is the second piece of the divided **ወይነሥእ** (ነሥአ n4801,
    flag 4's lexeme), whose head ወይነ stands in the same verse wearing
    its ordinary "wine of" gloss — correct at its other eight tokens, so
    the head is adjacency, not a flag: "ወይነ **ሥእ** ሲሳየ እምሰማርያ — and
    **he takes** his provision from Samaria", and the draft renders "He
    received his food from Samaria". No inability is in the verse.
    Counter-gloss available, artifact shape: **"part of ወይነሥእ, 'and he
    takes' (split after ወይነ in this witness)" — MEDIUM** (the whole
    verb is a headword, n4801, and the draft and context fix the sense;
    the tail string itself is attested nowhere, canon 0×). Removed
    gloss: the whole "non posse vid. sub ስእነ፡" cross-reference.
22. **ወያሌዕል (1 token: 2M 8:9, item 5's neighbouring verse) — "and he
    raises" wearing the entry for አሕቀፈ "to embrace, gird".** Its live
    gloss (route `dillmann_body`, entry n733) is the text of **አሕቀፈ**
    (n733: "II,1 amplexum concedere alicui: … ወያሌዕል፡ እዴሁ፡ ወያሐቅፎ፡
    2 Reg. 15,5. cingere, circumdare rem re") — our string inside that
    entry's citation, where it is the other verb of the pair. The form
    is ወ + the 3ms imperfect of the raise root (cf. **ልዑል** n414:
    "part. excelsus, altus, editus, sublimis"), the exact string 4×
    canon: "ወያሌዕል ክሣደ እስከ ባሕረ ተከዜ — and **he raises** his neck as
    far as the flowing sea", and the draft renders "he elevated his
    pride … as far as the flowing sea". No embracing is in the clause.
    Counter-gloss available, with its limit stated: **"and he raises" —
    MEDIUM** (the exact string is canon-attested and the context and
    draft fix the sense; no Dillmann headword for the verb stem is in
    the CSV on hand). Removed gloss begins: "II,1 amplexum concedere
    alicui: ሶበ፡ ይመጽእ፡ ሰብእ፡ ይሰግድ፡ ሎቱ፡ ወያሌዕል፡ እዴሁ…".
23. **ወይትመየጥ (2 tokens: 2M 8:9, item 5's neighbouring verse; 20:8) —
    "and he turns back" wearing the entry for ተወቀሠ "to be rebuked".**
    Its live gloss (route `dillmann_body`, entry n6612) is the text of
    **ተወቀሠ** (n6612: "III,1 redargui, reprehendi: … ወይትመየጥ፡ ኀበ፡
    መንበሩ፡ F.N. 5") — our string inside that entry's citation. The form
    is ወ + the 3ms imperfect of **ተመይጠ** (n1575: "III,1 se vertere,
    verti … averti, se avertere"), the exact string 11× canon, in both
    verses: "ወይትመየጥ ወይሰፍሕ መልእክቶ እስከ ባሕረ ሕንደኬ — and **he turns
    back** and extends his dominion as far as the Indian Sea" (8:9);
    "ወይትመየጥ ይምነ ወጽግመ — and **he turns** right and left" (20:8). No
    rebuke is in either clause. Counter-gloss available: **"and he turns
    back" (n1575)**. Removed gloss begins: "(an ተወቅሠ፡?) III,1 redargui,
    reprehendi…".

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ወበኮሬብሂ** (1M 14:12, gloss NULL — item 1's standard spelling with ወ-
and -ሂ, "and at Horeb also", awaiting the walk); **ወአምዓዕክምዎ** (1M
13:19, gloss NULL — "and you provoked him", item 1's verb);
**ወበኀበ** (1M 13:19, gloss NULL, 2 tokens) and **ትሰት** (1M 13:19, gloss
NULL — the waters member of item 1's place list, its sense not verified
in this pass and not claimed); **ወበደብረሲና** (1M 13:19 — name brief
"Dabra Sinā", standing); **ስሕትክሙ** (1M 13:18 ×2, gloss NULL),
**መምዕላይ** (1M 13:18, gloss NULL, 2 tokens), **ዘይስሕት** (1M 13:18,
gloss NULL), **ለዘለዓለም** (1M 13:18, gloss NULL, 3 tokens), **ከማሁ**
(gloss NULL, 33 tokens); **ፈቃደ** (gloss NULL, 30 tokens — item 3's
construct, see the item); **በዕለተ** (7 tokens, glossed "in time" by
segmentation — item 3's standard spelling, its brief standing, the
በዕለተ ኵነኔ tokens among them); **ኊልቆሙ** (1M 34:7, gloss NULL — flag
11's twin); **በኵሉ** (57 tokens, glossed from ኵሉ n5982 — item 2's
standard spelling, በኵሉ ጊዜ seven times in this corpus); **ዓፀደ** (1M
15:18, gloss NULL, 9 tokens), **ወይኖሙ** (1M 15:18, gloss NULL, 6
tokens), **ገራዊሆሙ**, **ፍራ**, **ፈየአምሩ**, **በሕዝብ**, **አምኮቶ**,
**እክዮሙ**, **ገብዑ**, **በንጹሕ** (all 1M 15:18, gloss NULL — item 2's
verse frame); **በድወ** (1M 35:6, glossed from its own headword n4158)
and **ወበድወ** (1M 35:7, glossed, n4163 — item 4's standard spelling in
the next two verses); **ወትከውን**, **ሀገርክሙ**, **ቀዳሜ**, **እደዊሁ**,
**አኮኑ**, **ሠናያተ**, **በእከዮሙ**, **ይነብሩ**, **ውስቴታ** (all 1M 35:5,
gloss NULL — item 4's verse frame); **ዛብሎን** (gloss NULL, 2 tokens —
item 5's Zebulun, 1M 11:1 and 2M 8:8); **ወይተነሣእ** (2M 8:8, gloss NULL,
Kit variant ruling to ወይትነሣእ standing, not re-opened here);
**ወየኃድር** (gloss NULL, 2 tokens), **ወያነሥእ** (gloss NULL, 3 tokens),
**ሲሳየ** (gloss NULL, 2 tokens), **ወይሁብዎ** (2M 8:8, gloss NULL),
**አሰበእምሶርያ** (2M 8:8, gloss NULL — the joined "tribute from Syria",
adjacency only); **ወይነ** (9 tokens, glossed "wine of" — correct at
eight tokens, the divided head at 2M 8:8 named in flag 21, not flagged
as a form); **ደወለ** (gloss NULL, 3 tokens), **ቄዳር**, **ተከዜ** (2M 8:9,
gloss NULL). Verse-mates checked and **not** flagged: በዘመሐርክሙ (1M
13:18 — the መሀረ entry n1041, "docere", grain); ገብረ (18 tokens — the
ገብረ entry n8420, correct as the verb "he made/did" at seventeen tokens;
the eighteenth, ሙሴ ገብረ እግዚአብሔር "Moses, servant of God" at 1M 13:19,
wears the verb entry for the construct of ገብር n8428, but the form-level
gloss is right elsewhere, so it is named here, not flagged); ሰብዓ (1M
13:20 — its own headword n2742 "septuaginta", standing; whether the
spies of the verse are seventy in this tradition was not verified and
is not claimed); ካዕበ (8 tokens — its own headword n6311, whose entry
presents "iterum, rursus" beside "duplum", grain); ዘልፈ (4 tokens —
brief "perpetuity of", the adverbial sense near, grain); ኅዳጠ (3 tokens
— brief "few of", grain); ግብረ (25 tokens — brief "work, deed of",
standing; the tribute sense at 2M 8:9 is within the word's range and no
form-level error is verified); ለዕለ (3 tokens — brief "to those who",
verified correct as ለእለ in its ዕ-spelling at all three tokens, 1M
13:11, 35:6, 2M 3:25; not flagged); ረሰይ (1M 35:5 — brief "to put",
grain); ከመዝኑ (3 tokens — the ከመ entry n6045, grain); ይጠፍሕ (1M 35:5 —
its own entry's clapping text, the Lamentations sense, grain);
ወበቍለ (1M 35:6 — the በቈለ entry n3958, thorns growing, grain); ነገሥት
(1M 7:28 — brief "kings", grain); እትቤቀሎሙ (1M 7:28 — its own entry's
vengeance text, grain); ፀብዓ (2M 8:8 — Kit ruling "war", standing);
ወመቄዶንያ, እምሰማርያ, ሲዶና, በአካይያ, ሕንደኬ (name entries, grain).

Cascade check against batch 37's five forms (በትዕ, በአዕዖዳተ, በእሰት,
በከቱ, በካልከ — all five verified in this pass as glossed by Kit's ruling,
so the question is whether anything rides on them or on this batch) and
the standing class approval (Kit, 2026-12-15): checked three ways. (a)
Recorded-target chains in the live layer: **none** — no unglossed row
records any batch-38 form or stem (ኮሬብ, ኵሉ, ዕለተ / ዕለት, በድወ, ጎድ) as
its target. (b) Substring scan of the unglossed residue for relatives of
those stems: relatives exist but none is chain-reachable — ወበኮሬብሂ (1
token), ደወለ (3) and ዕደወ (1) stand gloss-NULL with no recorded target
naming this batch, so a ruling here settles none of them; they are named
as adjacency above for Kit's awareness. (c) The bulk lists (medium, low):
no entry outside the five's own records names any batch-38 form as a
candidate target in a way the chain class reaches. Standing holds
re-verified untouched in this pass: ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ቃልየ,
አግብርቲሁ, ነፍስየ, ወተዓየነ, ቢጾሙ and በፅልዕ all still gloss-NULL; ሰበዎተ
and ፈንዎቶሙ carry only their standing earlier rows; none is in this
stretch and no ruling proposed here touches any of them. The ይሰግዱ chain
still stands gloss-NULL with recorded target ሰግዱ, its rejection on
person-marking unchanged. The unruled split pairs (ይገ + ብር at 2M 8:18;
ጠሮሙ at 2M 3:8) are not in this stretch and are not touched. Item 5's
hold, if Kit keeps it held, joins the standing holds; nothing proposed
here settles it.

---

## 1. በኮረብ — 1M 13:19 (1 token)

### Occurrence

**1M 13:19** — ወለቀዳሚኒ እንዘ ሀሎ ሙሴ ገብረ እግዚአብሔር ወአምዓዕክምዎ **በኮረብ**
ወበኀበ ማየ ትሰት ወበደብረሲና ወበአማሌቅ — "And the former ones, while Moses the
servant of God was [with you], you provoked him **በኮረብ** and at the waters
of ትሰት and at Mount Sinai and at Amalek." The verse stands in 1 Meqabyan
13's retrospect of rebellion: the children of God who erred with the
deceiver go down together into affliction (13:18, flags 1 and 2), and our
verse names the wilderness stations where the provocation happened, before
the spies' report (13:20) and the Exodus wonders forgotten (13:21). Our
form heads the place list. Book 93 is Ge'ez-only by Kit's ruling; no draft
rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በኮሬብ, በዐረብ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 1M 13:19.

### Evidence

Dillmann n10988: headword **ኮሬብ**, "Horeb mons." Canon: ኮሬብ 5× and the
prefixed **በኮሬብ** 9×. Our exact string በኮረብ is 0× — it differs from the
standard in one vowel letter only (ረ for ሬ) on an identical frame (በ +
ኮ-ረብ). The verse's own list closes the identification: Horeb, the waters,
Mount Sinai, Amalek are the wilderness stations of the Moses retrospect,
and the corpus writes the standard spelling once more, gloss-NULL —
ወበኮሬብሂ "and at Horeb also" at 1M 14:12, in the next chapter's
retrospect. The bulk run's other string, በዐረብ (ዐረብ n7008: "occidens,
plaga occidentalis … Arabia", 5× canon prefixed), names a direction or
Arabia, not a station between the waters and Sinai, and leaves the
Horeb/Sinai pairing — the two names of the mountain of the Law in this
tradition's retrospect — unmade. The TEI spelling is the grid's (LIT1819,
ch. 13).

### Analysis

*Attested:* the lexeme and its sense (ኮሬብ n10988, headword, "Horeb
mons"); the prefixed standard spelling in canon (በኮሬብ 9×) and once in
this corpus (ወበኮሬብሂ, 1M 14:12); the verse's frame — Moses, the
provocation, the Sinai and Amalek stations. *Inferred:* our string is
that form in this witness's one-letter spelling, ረ written for ሬ.
*Unknown:* any attestation of the exact string በኮረብ (canon 0×, Dillmann
0); the sense of the list's second member, ትሰት, not verified in this
pass and not claimed.

**Recommendation: "at Horeb" — MEDIUM, top of the band.** A headword place
name in its canon-attested prefixed spelling, heading the wilderness
station list whose every other member is a Moses-retrospect place; kept
below HIGH because the exact string is attested nowhere and the one-letter
step is the ruling's to do. The gloss-NULL ወበኮሬብሂ token is adjacency,
not settled by anything proposed here.

---

## 2. በኵሉን — 1M 15:18 (1 token)

### Occurrence

**1M 15:18** — …እስመ ሕዝብ ዓላውያነ ሕግ እሙንቱ እስመ ዘልፈ ያምዕዕዎ ለእግዚአብሔር
**በኵሉን** ጊዜ — "…for they are a people rebellious against the law, for
they always provoke God **በኵሉን** ጊዜ." The verse is the long close of
1 Meqabyan 15: Israel, delivered by the Maccabee brothers and briefly at
rest (15:16–17), returns to its evil, is provoked in turn by a people it
does not know — reaping its fields, spoiling its vineyards (flag 3),
taking its flocks (flags 4 and 5), slaughtering its cattle (flags 6 and
7) — and our phrase is the verse's last word on the cycle: the provocation
is perpetual. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is
claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በኵሉ, በኵሉአ, በኵሎን"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 15:18.

### Evidence

Dillmann n5982: headword **ኵሉ**, "i.e. ኵል፡ c. pron. suff. III pers. m.
Sing. … Refertur ad res multas, individua multa, et latine redditur
omnis … fem. ኵሎን፡, quamquam plerumque ኵሉ፡ sine ulla mutatione nominibus
fem. et m., Sing. et Pl., apponitur … omnis, omnes". Canon: ኵሉ 2,610× and
the prefixed **በኵሉ** 780×. Our exact string በኵሉን is 0×. The corpus
itself supplies the collocation control: **በኵሉ ጊዜ** "at all times"
stands seven times in this corpus (1M 5:33; 24:21; 25:14; 30:12; 36:10;
2M 4:21; 3M 4:7), በኵሉ glossed from n5982 and ጊዜ from its own headword
n8647 ("tempus definitum, statutum, certum, καιρός") — and our verse
carries ዘልፈ "always" two words earlier, the same perpetuity stated
twice. The bulk run's other strings lose on the syntax: በኵሎን (1× canon)
is the feminine-plural "in all of them", and no feminine-plural antecedent
stands for it to gather — ጊዜ, the noun it would have to modify, is
singular; በኵሉአ (3× canon) is a suffixed shape with no suffix referent in
the clause. What remains unexplained on the recommended reading is the
final ን itself: no proven affix accounts for it, and that residue is
stated, not smoothed over. The TEI spelling is the grid's (LIT1819,
ch. 15).

### Analysis

*Attested:* the lexeme and its sense (ኵሉ n5982, headword, "omnis,
omnes"); the prefixed standard spelling passim in canon (በኵሉ 780×) and
57 tokens strong in this corpus; the exact collocation በኵሉ ጊዜ seven
times in this corpus; the verse's frame — ዘልፈ "always" and the perpetual
provocation. *Inferred:* our string is that form with a final ን this
witness writes, in the collocation the corpus presents seven times.
*Unknown:* any attestation of the exact string በኵሉን (canon 0×, Dillmann
0), and any proven account of the final ን.

**Recommendation: "in all" — MEDIUM, top of the band.** A headword pronoun
in its passim prefixed spelling, in the collocation this corpus presents
seven times, with "always" standing guard in the same clause; kept below
HIGH because the exact string is attested nowhere and the final ን is
unexplained — the ruling, not a chain, does the work. The single
rendering glosses the form itself; the phrase reads "at all times" with
ጊዜ.

---

## 3. በዕከተ — 1M 7:28 (1 token)

### Occurrence

**1M 7:28** — ወካዕበ ይቤ በውስተ ዳግም ሕግ በእንተ እለ ይከውኑ ነገሥት ወመኳንንት
ወእለ ይገብሩ ፈቃደ **በዕከተ** ኵነኔ እትቤቀሎሙ ወበጊዜ ይድኅፅ እግሮሙ (flag 10)
እስመ ቀርበ ዕለት ኊልቈሙ (flag 11) — "And again he said in Deuteronomy
concerning those who will be kings and rulers and who do [their] will:
**በዕከተ** ኵነኔ I will repay them, and in time their foot shall slip, for
the day of their reckoning is near." The verse stands in 1 Meqabyan 7's
resurrection argument: by God's word the dead live (7:27, flag 9), and
the Deuteronomy quotation — the vengeance saying of Deuteronomy 32:35,
quoted again at 34:7 — is its warrant that the wicked kings do not escape.
Our form opens the quotation's repayment clause. Book 93 is Ge'ez-only by
Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በሁከተ, በረከተ, በዕለተ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 7:28.

### Evidence

Dillmann n6714: headword **ዕለት**, "subst., plerumque fem., Pl. ዕለታት፡
temporis spatium (Zeitdauer), tempus: **በዕለተ፡ ምንዳቤ**፡ ἐν καιρῷ
θλίψεως Sir. 2,11 … dies". Canon: ዕለት 773× and the construct **በዕለተ**
180×. Our exact string በዕከተ is 0× — it differs from the standard in one
letter only (ከ for ለ) on an identical frame (በዕ-ተ). The corpus itself
supplies the exact collocation: **በዕለተ ኵነኔ** "on the day of judgment"
stands four times in this corpus (1M 12:33; 12:40; 25:3; 34:7 — the last
in this quotation's twin), በዕለተ glossed by segmentation and ኵነኔ from
its own headword n6250 ("judicium"). The quotation's own frame closes it:
"their foot shall slip … the day of their reckoning is near" is a day
saying, and its first member wants the day. The bulk run's other strings
lose on the collocation: በረከተ (64× canon, "in blessing") makes the
repayment clause a blessing; በሁከተ (1× canon, "in turmoil") names no day
for the slip and the nearness to hang on. One limit stated plainly:
ፈቃደ, the construct before our form, is left without an expressed
genitive on this reading — "who do [their] will" — and its 30 tokens
stand gloss-NULL awaiting the walk; the reading does not depend on
resolving it, but the dangling construct is the verse's, not hidden. The
TEI spelling is the grid's (LIT1819, ch. 7).

### Analysis

*Attested:* the lexeme and its sense (ዕለት n6714, headword, "tempus …
dies", its entry presenting በዕለተ in citation); the construct spelling
passim in canon (በዕለተ 180×); the exact collocation በዕለተ ኵነኔ four
times in this corpus, once in this quotation's twin at 34:7; the
quotation's frame — slip, nearness, day. *Inferred:* our string is that
construct in this witness's one-letter spelling, ከ written for ለ.
*Unknown:* any attestation of the exact string በዕከተ (canon 0×, Dillmann
0); the resolution of the neighbouring construct ፈቃደ.

**Recommendation: "on the day of" — MEDIUM, top of the band.** A headword
noun in its passim construct spelling, in the exact collocation this
corpus presents four times, opening the Deuteronomy day-saying; kept
below HIGH because the exact string is attested nowhere and the one-letter
step is the ruling's to do. The phrase reads "on the day of judgment"
with ኵነኔ. The seven glossed በዕለተ tokens are adjacency, not settled or
touched by anything proposed here.

---

## 4. በደወ — 1M 35:5 (1 token)

### Occurrence

**1M 35:5** — ወትከውን **በደወ** ሀገርክሙ ወኵሎ (flag 13) ዘርእያ (flag 14)
ቀዳሜ ይጠፍሕ እደዊሁ ወይትፋፀይ (flag 15) ላዕሌሃ እንዘ ይብል አኮኑ ዛቲ ሀገር እንተ
ምልዕተ (flag 16) ላዕሌሃ በረከተ ወኵሎ ሠናያተ ከመዝኑ ረሰይ እግዚአብሔር በእከዮሙ
ለእለ ይነብሩ ውስቴታ — "And your city shall become **በደወ**, and everyone who
saw her before claps his hands and hisses over her, saying: Is this not
the city that was full of blessing and all good things? Thus has God
made her, for the evil of those who dwell in her." The verse stands in
1 Meqabyan 35's woe on the mighty of Israel: punishment, pestilence and
sickness (35:4), and then the city's fall in the Lamentations frame —
clapping, hissing, "is this the city…?" — carried forward in the next two
verses (35:6–7, flags 17 and 18): she magnified her heart, God brings her
low to the dust of the earth, thorns grow over her, beasts dwell in her.
Our form is the fall's predicate. Book 93 is Ge'ez-only by Kit's ruling;
no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቀደወ, በቀወ, በእደወ, በወ, በደ,
በደመ, በደሙ, በደማ, በደም, በደረ, በደሮ, በደነ, በደወለ, በደወሉ, በደዌ, በደየ,
በደዶ, በድወ, በፀወ, አደወ, እደወ, ዐደወ, ዕደወ, ገደወ"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 35:5.

### Evidence

Dillmann n4158: headword **በድወ**, "I,1 [بَدْوٌ desertum…] desolatum,
vastum, desertum, incultum esse vel fieri, de terris, urbibus,
domiciliis: **ምድርክሙ፡ በድወ**፡ ወአህጉሪክሙኒ፡ ውዕየ፡ Jes. 1,7" — the entry
presents our very construction, a land/city subject with this predicate.
Canon: በድወ 36× (and the noun በድው n4162, "locus vastus, desolatus …
vastitas, desertum", 66×). Our exact string በደወ is 0× — it differs from
the standard in one vowel letter only (ደ for ድ). The corpus itself
supplies the control in the next breath of the same sentence: "ወኮነት
**በድወ** — and she became desolate" (35:6, glossed from n4158) and
"ወኮነት ዐፀ **ወበድወ** ወአራዊትኒ የኃድሩ ውስቴታ — and she became … and
desolate, and beasts dwell in her" (35:7) — the standard spelling twice,
of the same city, in the same fall. The bulk run's nearest rival, በደዌ
(ደዌ n8127: "aegrotatio, morbus", 7× canon prefixed), makes the city
become "in sickness" — a predicate the woe's sickness member already
carried at 35:4, and one the thorns and beasts of 35:6–7 do not follow;
the remaining strings are letter-neighbours of other roots with no
predicate for a fallen city among them. The TEI spelling is the grid's
(LIT1819, ch. 35).

### Analysis

*Attested:* the lexeme and its sense (በድወ n4158, headword, "desolatum …
esse vel fieri, de terris, urbibus", its entry presenting ምድርክሙ በድወ at
Jes. 1,7); the standard spelling in canon (36×) and twice in this corpus
in the next two verses, of the same city; the verse's frame — the fallen
city of the Lamentations saying. *Inferred:* our string is that predicate
in this witness's one-letter spelling, ደ written for ድ. *Unknown:* any
attestation of the exact string በደወ (canon 0×, Dillmann 0).

**Recommendation: "desolate" — MEDIUM, top of the band.** A headword verb
in its presented city-predicate construction, with the standard spelling
standing in the next two verses of the same sentence; kept below HIGH
because the exact string is attested nowhere — the ruling, not a chain,
does the work. The single rendering is the entry's central sense: "and
your city shall become desolate".

---

## 5. በጎድ — 2M 8:8 (1 token) — HOLD

### Occurrence

**2M 8:8** — ወይተነሣእ **በጎድ** ወየኃድር በብሔረ ዛብሎን ወያነሥእ ፀብዓ
ወመቄዶንያ ወይነ ሥእ (flag 21) ሲሳየ እምሰማርያ ወይሁብዎ አሰበእምሶርያ — "And he
rises **በጎድ** and camps in the land of Zebulun and raises war and
Macedonia [sic] and takes his provision from Samaria and they give him
tribute from Syria." The verse stands in 2 Meqabyan 8's portrait of
Tseerutsaydan, the Daniel iron-kingdom tyrant: he walks in pride (8:1),
thinks the sun rises from him (8:7, flags 19 and 20), and our verse opens
the campaign geography — Zebulun, Macedonia, Samaria, Syria — carried
forward to Kedar, Sidon, Achaia and the Indian Sea (8:9, flags 22 and
23). Our form is the rising's adverbial or place member. The Wikisource
2 Meqabyan draft renders the verse (its ch. 8 unit [8]): "He rose up **in
power**; he camped in the portion of the Tribe of Zebulun and began a
military formation in Macedonia. He received his food from Samaria, and
they gave him presents from Samaria" — cited for the sense it gives,
which is one of the forks below, not an authority for it.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በረድ, በራድ, በእድ, በዓድ, በጸድ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 8:8.

### Evidence

The negative result, stated plainly: **no lexeme of this spelling exists
in any source on hand.** Dillmann has no headword ጎድ or በጎድ (CSV checked
in full; the neighbouring articles are other words — ጕድብ "axe" n8686,
ጕድአት "blow" n8691, ጕድፍ "refuse" n8707), and the string occurs in no
entry body. Canon attests በጎድ and ጎድ 0× each. The forks, and why none
can be chosen on the evidence on hand:

- **"in power"** (the draft's reading). The sense fits the clause — a
  tyrant rising in power before the campaign list — but no lexeme carries
  it: the language's power word is ኀይል (n4628: "vis, vires, robur,
  potentia", በኀይል 27× canon), a different string entirely, and no
  Dillmann, Leslau-range or canon attestation connects ጎድ to power. A
  context-and-draft reading only.
- **A place name, Gad or Gog.** ጋድ (n11195: "Gad", 68× canon, በጋድ 0×)
  is one vowel letter away (ጎ for ጋ) and would head the geography list
  as a station before Zebulun; ጎግ (12× canon, በጎግ 0×) is one consonant
  away (ድ for ግ). Neither prefixed spelling is attested anywhere, and
  the verse's geography — Zebulun, Macedonia, Samaria, Syria in one
  breath — is a conquest catalogue, not an itinerary that can confirm a
  first station.
- **"by fortune"** (ገድ n12694: "gadd … luck, fate", በገድ 0×), one vowel
  letter away (ጎ for ገ). The sense is possible for a rising tyrant and
  attested for nothing in this clause.
- The bulk run's one-edit strings (በረድ "in hail", n3918, 60× canon;
  በእድ "by hand", 24×; በራድ 3×; በዓድ, በጸድ 1× each) name no rising, no
  station and no manner the clause can use.

The TEI spelling is the grid's (LIT5840, ch. 8).

### Analysis

*Attested:* the string, once, at 2M 8:8, in the TEI as in the grid; the
clause's frame — a rising, then the campaign geography; the draft's
"in power" as a community reading via Amharic. *Inferred:* nothing that
survives the discipline — each fork needs a one-letter step to a form
whose prefixed spelling is itself unattested, or a sense with no lexeme
behind it. *Unknown:* the lexeme, its sense, and whether the member is
adverbial or a place.

**Recommendation: HOLD — no recommendation.** What is missing, exactly:
(i) any lexicon attestation of a stem ጎድ in Dillmann, the CSV's Leslau
range, or canon; (ii) a doublet or parallel verse that fixes the word's
role — adverbial of manner or first station of the geography; (iii) any
attested prefixed spelling (በጋድ, በጎግ, በገድ) for a fork to stand on. A
context-only guess ("in power", with the draft) would cap at MEDIUM if
it could be framed on a lexeme; it cannot, and the "plunder" discipline
says what has no evidence stays openly unresolved. The form joins the
standing holds if Kit keeps it held. If Kit rules it on the draft's sense
regardless, the gloss on the table is "in power" at LOW, context-and-draft
only, with the fork recorded in the row's evidence.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | በኮረብ | 1M 13:19 | "at Horeb" | MEDIUM, top (ኮሬብ n10988 "Horeb mons", the prefixed በኮሬብ 9× canon and ወበኮሬብሂ standing in this corpus at 1M 14:12; the place list runs Horeb, the waters, Mount Sinai, Amalek; ours writes ረ for ሬ and the exact string is attested nowhere) |
| 2 | በኵሉን | 1M 15:18 | "in all" | MEDIUM, top (ኵሉ n5982 "omnis, omnes", በኵሉ 780× canon and the exact collocation በኵሉ ጊዜ seven times in this corpus, with ዘልፈ "always" in the same clause; the final ን is unexplained and the exact string is attested nowhere) |
| 3 | በዕከተ | 1M 7:28 | "on the day of" | MEDIUM, top (ዕለት n6714 "tempus … dies", በዕለተ 180× canon and the exact collocation በዕለተ ኵነኔ four times in this corpus, once in this quotation's twin; ours writes ከ for ለ and the exact string is attested nowhere) |
| 4 | በደወ | 1M 35:5 | "desolate" | MEDIUM, top (በድወ n4158 "desolatum … esse vel fieri, de terris, urbibus", its entry presenting ምድርክሙ በድወ at Jes. 1,7, and the standard spelling in the next two verses of the same sentence; ours writes ደ for ድ and the exact string is attested nowhere) |
| 5 | በጎድ | 2M 8:8 | — | **HOLD, no recommendation** (no lexeme of this spelling in Dillmann, the Leslau range, or canon; the forks — the draft's "in power" with no lexeme behind it, Gad, Gog, "by fortune", each needing a step to an unattested prefixed spelling — cannot be separated on the evidence on hand; missing evidence stated in the item) |

Four of the five carry recommendations and one is a hold; none falls in a
class-approved category, so all five come to Kit case-by-case. The walk
took no skip — indices 160–164 were all unsettled — so the batch is those
five indices in order. Landing-base arithmetic (verified live above): if
items 1–4 settle as recommended and item 5 stays held, **four** rows
change from null for **+4 forms / +4 tokens**. From the current live base
that is **4,775 → 4,779 forms, 13,686 → 13,690 tokens** (if Kit also
rules item 5 on the draft's sense, +5 / +5, to 4,780 / 13,691). The
live-error flags at the head of this file — አሊ (2 tokens), ወእቱ (1),
ያማስኑ (2), ወይነሥኡ (3), መራዕይሆሙ (1), ወይጠብኡ (1), አልህምቲሆሙ (2),
ወኢይክሉ (1), ተዓውቀ (1), እግሮሙ (2), ኊልቈሙ (1), አቀትል (1), ወኵሎ (37),
ዘርእያ (1), ወይትፋፀይ (1), ምልዕተ (1), ክሣዳ (1), ትዕቢቶሙ (2), ወየሐሰብ (1),
ይሠርክ (1), ሥእ (1), ወያሌዕል (1), ወይትመየጥ (2); **twenty-three flags, 67
tokens in all** — are replacement-only and change no totals. Fourteen of
the flag counter-glosses carry HIGH-grade evidence from their own
headwords, presented forms or exact canon strings (ወእቱ n6672, ያማስኑ
n1297, ወይነሥኡ n4801, መራዕይሆሙ n2322, አልህምቲሆሙ n149, ወኢይክሉ n5967,
ተዓውቀ n7236, እግሮሙ n5910, ወኵሎ n5982, ዘርእያ n2239, ወይትፋፀይ n10137,
ክሣዳ n6169, ትዕቢቶሙ n7165, ወይትመየጥ n1575); nine are graded MEDIUM and
are labeled as such in their entries (አሊ — the presented construction in
a one-letter spelling; ወይጠብኡ — headword lexeme, exact string
unattested, top of the band;
ኊልቈሙ — the reckoning sense resting on the quotation; አቀትል and
ወየሐሰብ — headword lexemes in unattested exact strings; ምልዕተ — the
presented feminine in a ዕ-spelling; ይሠርክ — the presented subjunctive
with ክ for ቅ; ሥእ — the divided-writing tail, its whole verb attested
but the piece nowhere; ወያሌዕል — canon-attested string and fixed sense
with no verb headword on hand). The cascade check found no candidates,
so no cascade gains ride with this batch. Adjacency items ride with the
batch for Kit's awareness, none of them settled by any ruling here:
ወበኮሬብሂ, item 1's standard spelling; በኵሉ ጊዜ's seven corpus tokens,
item 2's collocation; በዕለተ (7 tokens) and ፈቃደ (30 tokens), item 3's;
በድወ and ወበድወ, item 4's standard spelling in the next two verses;
ዛብሎን (2 tokens), ወይነ (9 tokens, the divided head at 2M 8:8 among
them) and አሰበእምሶርያ, item 5's verse frame; ገብረ, whose servant token
at 1M 13:19 wears the verb entry while the form-level gloss stands
correct elsewhere; and ኊልቆሙ, flag 11's gloss-NULL twin.
