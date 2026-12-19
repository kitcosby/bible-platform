# Batch 53 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 52, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 53 is indices 345–359 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **The two ends have met on this stretch**: the tail pace
job's batch 14 (closed and applied 2026-12-18) already dossiers all
fifteen of these forms, and the coordination check in this pass —
live layer read-only (`bible_v2.db`, `mode=ro`) plus the tail store
on Lampy (`/home/mcpgw/projects/meqabyan-study/residue_batches/
batch_014.jsonl`) — found **thirteen of the fifteen already glossed
live, in every case with exactly the tail batch-14 recommendation**,
and the remaining two (እንትጎ, እኢዝዝ) graded UNRESOLVED by the tail
dossier and still gloss-NULL live. Per the coordination instruction,
the tail recommendations and grades are **adopted** for all fifteen
— cited as provenance, not re-derived — and no disagreement with
the lexicon evidence visible in this pass was found for any of
them. Live glossed totals verified in this pass, read 2026-12-19:
**4,958 forms / 13,878 tokens** (null-gloss residue 4,318 forms /
8,416 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline
is the standing 176,042, not re-run in this read-only pass). This
dossier is held outside the bible-project tree until presented, per
the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. No hit touches any of
the fifteen forms themselves. The stem hits are targets of *other*
forms — እንተ (chainsB[108] ወእንተ, chainsB[131] ለእንተ), ዓቀበ
(chainsB[163]/[504]/[505]/[580]; constructs[16] form), እደዊሁ
(chainsB[144] በእደዊሁ) — and none of those stems is glossed by this
batch (እንትጎ's tail dossier expressly finds no proven እንተ + -ጎ
segmentation; እዓቀብዎ and እደዊሁን are distinct suffixed forms,
already settled by the tail), so **no cascade is expected**: the
live layer was also queried directly and no gloss-NULL row records
any of the fifteen as its target. The ይሰግዱ chain was re-checked:
it still stands gloss-NULL (route `segmentation`, recorded target
ሰግዱ, at 1M 19:7), its standing rejection on person-marking
unchanged, and nothing in this batch touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Every recommendation adopted or proposed in this
dossier is a single rendering.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail store dossiers (`batch_014.jsonl` and
`batch_014_summary.md` on Lampy — the provenance for all fifteen
items); Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); canon
counts from `canon_forms.json` (`forms` subdict). All fifteen exact
forms are canon 0×. The Wikisource community draft (CC BY-SA 4.0,
via Amharic) was checked for item 1 (3M 2:11, in the ingested 3M
draft's range): its unit renders the clause "that he might praise
His Name without ceasing", so the እንትጎ slot carries a
"without ceasing" phrase sense in the draft — phrase-level
corroboration only, no form attestation, and the tail HOLD stands
(see item 1). Item 4's verse (1M 25:7) is outside the 1M draft's
chapters 1–7, so no draft check was possible there. Leslau was not
needed for the adopted items; for the two holds it remains the
unchecked avenue, as the tail dossiers state.

The batch's shape: the front walk has converged with the tail —
thirteen settled forms whose tail dossiers stand, two holds the
tail also could not resolve, and the batch's new content is its
flag haul: **seventeen wrong live glosses, 23 tokens** — headlined
by ወበምድር "and on earth" (5 tokens) wearing the entry for ፍቱሕ
"open, loosed", whose own citation contains the phrase; መብልዓ
"food" (2 tokens) wearing a verb entry "to be sluggish"; and
ይወስድዎሙ "they take them away" (2 tokens) wearing the tribunal
noun's entry, whose citation likewise contains the form.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Seventeen flags, 23 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all seventeen carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 3, 5, 9, 11, 13, 16, 17),
wrong-entry attachments on segmentation/fold/headword briefs
(flags 1, 2, 4, 6, 7, 8, 10, 12, 14, 15), and two Kit-ruling
attachments whose provenance is named in their entries (flags 10,
11). No flag in this batch duplicates a flag filed by an earlier
batch.

1. **ዓለውከ (1 token: 3M 2:11, item 1's verse) — "you transgressed"
   wearing the entry for ዐልዋ "aloe".** Its live gloss (route
   `dillmann_body`, target ዐልዋ, entry n6931) is the text of
   **ዐልዋ** (n6931: "n. peregr., sc. ἀλόη… aloe"). The clause is
   God's charge to Satan: "እስመ አንተ ምስለ አጋንንቲከ ዓለውከ ትእዛዘ
   እግዚአብሔር — for you, with your demons, **transgressed** the
   command of God". The stem is **ዐለወ** (n6924: "I,1…
   praevaricari, migrare, **transgredi, violare legem, praecepta,
   foedus**… plerumque c. Acc.: ዐለዉ፡ ሕገከ Dan. 9,11"), perfect +
   the 2ms subject ending, with ትእዛዘ as its object — the entry's
   own construction. No aloe stands in the clause. Counter-gloss
   available: **"you transgressed" (n6924)**. Removed gloss begins:
   ", ዓልው፡, ዓልወ፡ n. peregr., sc. ἀλόη… aloe, ዓልወ፡ (Nomin.) Cant.
   4,14…".
2. **ይስብሕ (1 token: 3M 2:11, item 1's verse) — "he praises"
   wearing the entry for ስብሕ "fat".** Its live gloss (route
   `segmentation`, target ስብሕ, entry n1842) is the text of
   **ስብሕ** (n1842: "subst. pinguedo, adeps, στέαρ"). The form is
   the imperfect of **ሰብሐ** (n2690: "I,2… laudare, magnificare,
   celebrare Deum laudibus… αἰνεῖν"): "ከመ ይስብሕ ስሞ — that he might
   **praise** His name". No fat stands in the form. Counter-gloss
   available: **"he praises" (n2690)**. Removed gloss begins:
   "subst. pinguedo, adeps, στέαρ Ex. 29,13; Lev. 3,3…".
3. **ወኢለንስሐ (1 token: 3M 4:25, item 2's neighbouring verse) —
   "and not for repentance" wearing the gloss "sedes episc. Aeg."**
   Its live gloss (route `segmentation`, target ለንስሐ, entry
   n10362) is the whole of its brief: "sedes episc. Aeg." — an
   Egyptian bishop's see, the tail of some other form's entry. The
   form segments into proven elements — ወ + ኢ (negative) + ለ +
   **ንስሐ** (n4826: "subst.… poenitentia") — in the indictment
   "ኢያእመርካ ለፍኖተ ሰላም ወኢለንስሐ — you did not know the way of
   peace, **and not for repentance**", and the same verse closes
   "ተጋንዮ… በንስሐ — you humbled yourself **in repentance**". No
   bishopric stands in the clause. Counter-gloss available: **"and
   not for repentance" (n4826) — MEDIUM, top of band** (the
   segmentation is into proven elements and the verse's own closing
   በንስሐ fixes the noun; the exact clause syntax of the negative
   is stated, not concealed). Removed gloss: the whole "sedes
   episc. Aeg." brief.
4. **ኢገብርከ (1 token: 3M 10:15, item 3's neighbouring verse) —
   "you do not do" wearing the entry for ተሐበየ "to take up a
   guardianship".** Its live gloss (route `segmentation`, target
   ገብርከ, entry n776) is the text of **ተሐበየ** (n776: "III,1…
   refl. tutelam, curam, administrationem rei vel personae
   suscipere… fidejubere") — whose citation contains our segment
   in its other sense: "ገብርከ፡ ተሐበዮ፡ ለዝ፡ ሕፃን፡ — **your servant**
   stood surety for this child" (Gen. 43:9). The form is ኢ
   (negative) + the subjunctive of **ገብረ** (n8420) + the subject
   ending: "ወእመሰ ኢገብርከ ሠናየ በሕይወትከ — and if **you do not do**
   good in your life", the same -ከ negative pattern as the
   verse's own ኢያፍአምከ "you did not feed". No suretyship stands in
   the form. Counter-gloss available: **"you do not do" (n8420)**.
   Removed gloss begins: "III,1 et ተሐበየ፡ III,2 refl. tutelam,
   curam, administrationem… suscipere…".
5. **ወበምድር (5 tokens: 1M 4:38; 1M 21:25; 1M 25:6, item 4's
   neighbouring verse; 1M 30:10; 2M 6:19) — "and on earth" wearing
   the entry for ፍቱሕ "open, loosed".** Its live gloss (route
   `dillmann_body`, entry n9976) is the text of **ፍቱሕ** (n9976:
   "part. apertus, de portis… solutus… absolutus a culpa") — whose
   own citation contains our phrase's other half: "ዘፈታሕከ፡
   በምድር፡ ይከውን፡ ፍቱሐ፡ በሰማያት፡ — what you loose **on earth**
   shall be loosed in heaven" (Clem. f. 265). All five occurrences
   are the one fixed confession: "በሰማይ በላዕሉ ወበምድር በታሕቱ — in
   heaven above **and on earth** below". The form is ወ + በ +
   **ምድር** (n1586: "subst.… terra"). No loosening stands in any
   of the five clauses. Counter-gloss available: **"and on earth"
   (n1586)**. Removed gloss begins: "part. apertus, de portis Hen.
   34,2; animo liberali: ዘወሀበ፡ እንዘ፡ ፍቱሕ፡ ልቡ…".
6. **ኢአቀብኪ (1 token: 1M 12:37, item 5's neighbouring verse) —
   "you (f.) did not keep" wearing the entry for አቀብ "steep
   place".** Its live gloss (route `segmentation`, target አቀብ,
   entry n7121) is the text of **አቀብ** (n7121: "subst.… locus
   acclivis, clivus"). The form is ኢ (negative) + **ዐቀበ** (n7105:
   "I,1… Subj. ይዕቀብ፡… custodire") + the 2fs suffix, in Eve's
   sentence: "እስመ ኢአቀብኪ ቃልየ — because **you did not keep** my
   word". No slope stands in the form — a wrong-homograph brief
   (the noun አቀብ for the verb ዐቀበ). Counter-gloss available:
   **"you (f.) did not keep" (n7105)**. Removed gloss begins:
   "subst. [עֲקֹב…] locus acclivis, clivus: ዐቀበ፡ ኆፃ፡ ἀνάβασις
   ἀμμώδης Sir. 25,20…".
7. **ዘዘርዓከ (1 token: 2M 14:10, item 6's neighbouring verse) —
   "who sowed you" wearing the entry for ሊቅ "elder".** Its live
   gloss (route `dillmann_body`, target ሊቅ, entry n159) is the
   text of **ሊቅ** (n159: "subst.… provectus, senior aetate",
   the elders entry). The form is ዘ + **ዘርአ** (n7547: "I,1…
   semen spargere, seminare, serere"; the spelling ዘርዐ is the
   entry's own rarer variant, cross-referred at n7565) + the 2ms
   suffix: "ይሥዕነከሁ ዘዘርዓከ ዓብቍሎ ነፍስከ ወሥጋከ — who is able —
   **he who sowed you**, who produced your soul and your body",
   with the parallel agent noun ዓብቍሎ glossed in the layer "who
   produced / made to grow". No elder stands in the form.
   Counter-gloss available: **"who sowed you" (n7547)**. Removed
   gloss begins: "(forma e ልሂቅ፡ contracta, gramm. § 47) subst.
   (fem. ሊቅት፡…)… provectus, senior aetate…".
8. **ይትገሃሡ (1 token: 2M 9:26, item 9's verse) — "they turn aside"
   wearing the entry for ክርስቲያን "Christians".** Its live gloss
   (route `fold_canon`, target ይትገኃሡ, entry n6089) is the text of
   **ክርስቲያን** (n6089: "subst. Pl. (Sing. non usitatur)
   Christiani Act. 11,26…"). The clause: "ወጻድቃንሰ ይትገሃሡ እምኵሉ
   ፍናዋት እኵያተ — and the righteous **turn aside** from all the
   wicked ways", continuing the previous verse's catalogue of
   things guarded against. No Christians stand in the clause.
   Counter-gloss available: **"they turn aside" — MEDIUM** (the
   sense is fixed by the verse and its parallel frame; stated: no
   Dillmann headword for a stem ገሀሰ was located in the CSV in
   this pass, so the counter-gloss rests on the clause, not on a
   lexicon attestation). Removed gloss begins: "subst. Pl. (Sing.
   non usitatur) Christiani Act. 11,26; ኮኑ፡ አበዊሁ፡ ክርስቲያነ፡ Sx.
   Nah. 5…".
9. **ወእምግባር (1 token: 2M 9:25, item 9's neighbouring verse) —
   "and from the deed" wearing the entry for ተበየነ "to be made
   clear".** Its live gloss (route `kit_ruling_segmentation`,
   entry n4120) is the text of **ተበየነ** (n4120: "III,2
   demonstrari, perspicuum factum esse, elucere") — whose citation
   contains our segment in its other construction: "ውእቱኬ፡
   ይትቤየን፡ እምግባረ፡ ማርታ፡ ወማርያም፡ — this may be shown **from the
   deed** of Martha and Mary" (Phlx. 54). The provenance is a Kit
   segmentation ruling, named here plainly. The form is ወ + እም +
   **ምግባር** (n8435: "subst.… actio… facinora, facta vel opera",
   glossed in this very verse at position 3 as the layer's own
   headword text): "ወእምግባር ርሱሕ ዘኢይሠምሮ እግዚአብሔር — **and from
   the** impure **deed** that God does not approve". No being-made-
   clear stands in the form. Counter-gloss available: **"and from
   the deed" (n8435)**. Removed gloss begins: "III,2 demonstrari,
   perspicuum factum esse, elucere: በከመ፡ ተበየነ፡ sicut
   demonstratum est Phlx. 3…".
10. **ወሠራዊቱ (1 token: 1M 13:22, item 10's neighbouring verse) —
    "and his army" wearing the entry for ሰዐረ "to dissolve".** Its
    live gloss (route `segmentation`, target ሠራዊቱ, entry n2989)
    is the text of **ሰዐረ** (n2989: "III,1 dissolvi, discindi…
    solvi, aboleri, abrogari"). The form is ወ + ሠራዊት "army" +
    the 3ms suffix: "ወሶበ አፍርሁክሙ ፈርዖን ወሠራዊቱ አውየውክሙ — when
    Pharaoh **and his army** frightened you, they cried out
    against you" — and the same verse's second occurrence of the
    noun, ሠራዊቱ at position 19, is glossed in the layer "his army"
    (route `dillmann_body`), the layer's own correct treatment of
    the same word in the same clause. No dissolving stands in the
    form. Counter-gloss available: **"and his army"** (the
    same-verse sibling's gloss; stated: no separate Dillmann
    headword number for ሠራዊት was located in the CSV in this
    pass). Removed gloss begins: "III,1 dissolvi, discindi:
    ይሰዐር፡ ተዋስቦ፡ (matrimonium) F.N. 24,1…".
11. **አውየውክሙ (1 token: 1M 13:22, item 10's neighbouring verse) —
    "they cried out against you (pl.)" wearing the entry for
    አሕየወ "to make alive".** Its live gloss (route
    `kit_ruling_variant`, target አሕየውክሙ, entry n941) is the text
    of **አሕየወ** (n941: "II,1 vivificare, vivere jubere…") — the
    provenance is a Kit variant ruling, named here plainly. The
    form is the spelling variant Dillmann himself records for
    **ዐውየወ** (n7246: "quadril. I [**pro አውየወ**]… ejulare,
    ululare, flebilem clamorem tollere; lamentari, plorare,
    clamare, vociferari") + the 2pl object suffix: "ወሠራዊቱ
    አውየውክሙ ወጾራኅክሙ ኀበ ሙሴ — and his army **cried out against
    you**, and you cried to Moses", with the parallel ጾራኅክሙ
    "your crying out" in the same clause. No making-alive stands
    in the form. Counter-gloss available: **"they cried out
    against you (pl.)" (n7246)**. Removed gloss begins: "II,1
    vivificare, vivere jubere Koh. 7,12; 4 Esr. 8,16…".
12. **ይወስድዎሙ (2 tokens: 1M 6:14, item 11's neighbouring verse;
    2M 20:12) — "they take them away" wearing the entry for
    ምኵናን "tribunal".** Its live gloss (route `dillmann_body`,
    entry n6255) is the text of **ምኵናን** (n6255: "subst. locus
    judicii i.e. tribunal, forum, praetorium, βῆμα") — whose own
    citation contains our form: "በእንተ፡ ሰማዕታት፡ እለ፡ ይወስድዎሙ፡
    ኀበ፡ ምኵናን፡ Did. 25" ("concerning the martyrs **who are
    brought** before the tribunal"). The form is the imperfect of
    **ወሰደ** (n6593: "I,1… ducere et ferre") + the 3mpl object
    suffix, and both occurrences read the same: "ይወስድዎሙ ውስተ
    ማኅደረ ሲኦል — **they will take them** into the dwelling of
    Sheol" (1M 6:14); "እለ ይወስድዎሙ ውስተ ኃጕል — who **are taken**
    into perdition" (2M 20:12). No tribunal stands in the form.
    Counter-gloss available: **"they take them away" (n6593)**.
    Removed gloss begins: "subst. locus judicii i.e. tribunal,
    forum, praetorium, βῆμα Rom. 14,10…".
13. **ያከብርዎ (1 token: 1M 6:16, item 11's neighbouring verse) —
    "they honour him" wearing the entry for ካቶሊካ "Catholic".**
    Its live gloss (route `dillmann_body`, entry n6214) is the
    text of **ካቶሊካ** (n6214: "(Lud.: ካቶሊካ፡) n. peregr.
    catholicus, catholica (καθολικός)") — whose citation contains
    our form in its naming use: "episcopum Ephesi ያከብርዎ፡ በስም፡
    ዐቢይ፡ ዘኮቶሊካ፡ — they **style** the bishop of Ephesus by the
    great name 'Catholic'". The form is the imperfect of the
    causative of **ከብረ** (n6171: "I,1… honorari, celebrari",
    the honour stem) + the 3ms suffix: "ዘይሁቦሙ ክብረ ለእለ
    ያከብርዎ — who gives them glory, to those who **honour him**",
    in parallel with ለእለ ያፈቅርዎ "to those who love him" in the
    same verse. No Catholic stands in the form. Counter-gloss
    available: **"they honour him" (n6171 family)**. Removed gloss
    begins: "(Lud.: ካቶሊካ፡) n. peregr. catholicus, catholica
    (καθολικός): ሃይማኖት፡ ኮቶሊካ፡ እንተ፡ ይእቲ፡ ሐዋርያዊት…".
14. **ኢገብአ (1 token: 3M 4:34, item 12's neighbouring verse) —
    "did not enter" wearing a gloss note for ለቅለቀ "to smear".**
    Its live gloss (route `dillmann_body`, target ለቅለቀ, entry
    n260) is the text of **ለቅለቀ** (n260: "est amharicum:
    illinere…") — a note on an Amharic smearing word, whose own
    citation contains our form in its own sense: "ኢገብአ፡
    ውስቴቶሙ፡ ማይ፡ ወለቅለቅዎሙ፡ በዐረር" (the gloss to Jer. 2:13).
    The form is ኢ (negative) + **ገብአ** (n8455: "I,1… se
    recipere… colligere", the entering/returning stem, glossed in
    the layer as a headword): "ወለእመ ኢገብአ ውስተ እንተ ቀዳሚ አበሳሁ —
    and if he **did not enter** into his former sin". No smearing
    stands in the form. Counter-gloss available: **"did not enter"
    (n8455)**. Removed gloss: the whole "est amharicum: illinere
    (in glossa codicis Abbad. XXXV ad Jer. 2,13 legitur…)" text.
15. **ወዝንቱሰ (1 token: 3M 4:34, item 12's neighbouring verse) —
    "and this" wearing the entry for ሀጐለ "to perish".** Its live
    gloss (route `dillmann_body`, entry n118) is the text of
    **ሀጐለ** (n118: "III,1 (ad interitum vocari, i.e.) perire,
    interire, perdi, pessum ire (ἀπόλλυμαι)"). The form is ወ +
    **ዝንቱ** (n7625: "pron. demonstr. (vid. ዝ፡)") + the -ሰ
    particle: "ወዝንቱሰ ፍጹም ንስሐሁ — **and this** is his complete
    repentance". No perishing stands in the clause. Counter-gloss
    available: **"and this" (n7625)**. Removed gloss begins:
    "(nonnunquam ተሀጐለ፡) III,1 (ad interitum vocari, i.e.) perire,
    interire, perdi, pessum ire…".
16. **ይለትይ (1 token: 1M 27:8, item 14's verse) — "day" wearing
    the entry for ተይ "sulphur".** Its live gloss (route
    `segmentation`, target ትይ, entry n4374) is the text of
    **ተይ** (n4374: "subst., θεῖον, sulphur, Gen. 19,24…"). The
    clause is the fourth day of creation: "ወበራብዕት ይለትይ ይቤ
    እግዚዚአብሔር ይኩን ብርሃን — and on the fourth **day** God said:
    let there be light". The form is the verse's day-word (ዕለት,
    n6714: "subst.… temporis spatium, tempus", the creation
    account's own day noun throughout this chapter) in a spelling
    whose exact segmentation is not proven. No sulphur stands in
    the clause. Counter-gloss available: **"day" (n6714) —
    MEDIUM, top of band** (the phrase በራብዕት ይለትይ "on the fourth
    day" and the chapter's day-by-day frame fix the sense; the
    segmentation of ይለትይ itself is stated as unproven). Removed
    gloss begins: "et ተይ፡ subst., θεῖον, sulphur, Gen. 19,24; Kuf.
    16…".
17. **መብልዓ (2 tokens: 1M 27:7, item 14's neighbouring verse; 2M
    1:10) — "food" wearing a verb entry "to be sluggish".** Its
    live gloss (route `dillmann_body`, entry n55) is the text of
    the entry at n55 ("III,1 segnitiae vel desidiae deditum esse;
    segnem, pigrum, otiosum, tardum esse vel fieri" — the
    ተሀከየ entry). The form is **መብልዕ** (n3803: "subst.…
    edulium, esca, cibus, pabulum") in its suffixed-vowel spelling,
    and both occurrences read "food": "ወሠርዓ መብልዓ ለኵሉ እንስሳ —
    and he ordained **food** for every beast" (1M 27:7, the
    creation account); "ወረሰዩ አብድንቲሆሙ… መብልዓ ለአዕዋፈ ሰማይ —
    and they made their servants **food** for the birds of heaven"
    (2M 1:10) — the very clause of n3803's own citation "ይከውን፡
    አብድንቲሆሙ፡ መብልዐ፡ ለአዕዋፍ፡ Jer. 7,33". No sluggishness stands
    in either clause. Counter-gloss available: **"food" (n3803)**.
    Removed gloss begins: "III,1 segnitiae vel desidiae deditum
    esse; segnem, pigrum, otiosum, tardum esse vel fieri: አፍቀሩ፡
    ጽሕ፡ በእገሪሆሙ፡ ወኢይትሀከዩ፡ Jer. 14,10…".

Adjacency notes (verse-mates and near forms, not flags):
**መርሆሙ** (1 token at 1M 13:23, glossed with the entry for
መዐርዒር "honey-sweet", n1503 — item 10's verse: already named as
open question (b) in the batch-49 dossier, where no counter-gloss
could be verified; carried here, not re-flagged); **ምራት** (1 token
at 2M 14:10, route `dillmann_headword` n12030, gloss "ብ፡ ገበያ፡
V.A." — the headword's own cryptic variant note, not demonstrably
another form's text; not flagged); **ፍናዋት** (1 token at 2M 9:26,
route `segmentation`, n4020 — its entry text was not shown in this
pass to belong to a different form; not flagged); **ተዓበይከ** (2
tokens, at 3M 2:10, route `kit_ruling_segmentation` — the entry of
its recorded target ተዓበየ; not demonstrably a segmentation
artifact; not flagged).

**Open questions, not flags.** None new in this batch beyond item
1's draft note: the Wikisource 3M draft renders the እንትጎ clause
"that he might praise His Name without ceasing" (see the Sources
note above and item 1) — phrase-level corroboration that does not
attest the form, so it changes no verdict.

---

## Items 1–15 — the fifteen forms

**Adoption note.** Items marked SETTLED are already glossed in the
live layer; for each, the live gloss was compared against the tail
batch-14 dossier and found identical to its recommendation, and the
tail grade is carried as the item's grade. Items marked HOLD are
the tail dossier's UNRESOLVED verdicts, adopted: the missing
evidence is stated exactly, and nothing is guessed. No item in this
batch needs a new ruling to settle it — the thirteen are done, and
the two holds stand open on the evidence stated.

## 1. እንትጎ — 3M 2:11 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse (Satan's speech): "ወፈጠረ ዘማሬ ህየንተ ዘአኮ ከመ ይስብሕ ስሞ
ዘእንበለ እንትጎ እስመ አንተ ምስለ አጋንንቲከ ዓለውከ ትእዛዘ እግዚአብሔር — He
created Adam in place of the one who would not praise His name,
except/without **እንትጎ**, for you with your demons transgressed
God's command". Attested: the form stands in the TEI
(LIT5839ThirdEthioMaccabees.xml) with the grid's spelling. The
Wikisource 3M draft renders the phrase "that he might praise His
Name without ceasing" — the slot's phrase sense in the draft, but
a phrase rendering is not a form attestation. Inferred: nothing
bankable. Unknown — and missing exactly: any Dillmann attestation
for እንትጎ itself (none located), a proven segmentation (an
እንተ + -ጎ parse uses no proven affix), and a unique one-edit
target (the bulk run records five — እንት, እንትሙ, እንትኩ, እንትኰ,
እንትያ — none unique). **The missing evidence is a lexicon or
witness attestation of the form, or a proven parse.** Leslau
remains the unchecked avenue.

## 2. እንአ — 3M 4:24 (1 token) — SETTLED (tail-adopted)

**Live gloss: "while (he)"** (route `kit_ruling`) — identical to
the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: context places እንአ as a temporal conjunction
akin to እንዘ "while" — "መሬት ገብአ በንስሐ እንአ ይበኪ ወያስቆቁ በእንተ
ኃጢአቱ — the earth/man returned in repentance, **while** weeping
and lamenting over his sin" — but the bulk run records no unique
one-edit target (candidates include እን, እንተአ, እንከአ and many
others) and no lexicon attestation for this spelling exists.
Context-only inference caps at MEDIUM. No disagreement found; no
action.

## 3. እንዘብከ — 3M 10:16 (1 token) — SETTLED (tail-adopted)

**Live gloss: "while in you (is)"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous segmentation into proven elements —
**እንዘ** conj. "while, when" (Dillmann headword, gloss layer s.v.
እንዘ) + በ- "in" + 2ms suffix -ከ "you". Verse 3M 10:16: "ደለውከ
እንዘብከ አእምሮ ሤጥ ወምሥያጥ ወእንዘ ብከ ንዋይ — you ought, **while in
you is** knowledge of buying and selling and while in you is
property…" — the verse itself spells the parallel clause እንዘ ብከ
unjoined, confirming the segmentation. HIGH per the
stem+affix rule. No disagreement found; no action.

## 4. እኢዝዝ — 1M 25:7 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse (God speaking): "ወአነ እኢዝዝ በመልዕልተ መላእክት ወሊቃናት —
and I **እኢዝዝ** above the angels and elders", paralleled at 1M
25:5 by እሲዝዝ of the serpent "under the earth". Attested: the
form and its 25:5 pair stand in the TEI (LIT1819Maccab.xml).
Inferred: a 1sg verb, from the paired forms and the speaker
frame. Unknown — and missing exactly: any lexicon attestation,
any unambiguous stem+affix parse, and a unique one-edit target
(the bulk candidates are two — እናዝዝ, እኤዝዝ — neither unique nor
attested as this verb). Context alone cannot fix the verb's
sense. **The missing evidence is a lexicon attestation of the
stem or a witness parallel that fixes the sense.** Leslau remains
the unchecked avenue.

## 5. እኩዮሙ — 1M 12:36 (1 token) — SETTLED (tail-adopted)

**Live gloss: "their wickedness"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven affix — **እኩይ**
"evil, wicked" (Dillmann headword: malus; subst. malum, malitia)
+ the 3mpl possessive suffix -ኦሙ. Verse 1M 12:36: "ወእፈድዮሙ
በከመ እኩዮሙ በእለተ ኵነኔ — I will repay them according to **their
wickedness** on the day of judgement". Identical formation to
batch 14's እክዮሙ "their wickedness" (1M 15:18, item 7). HIGH per
the stem+affix rule. No disagreement found; no action.

## 6. እኬ — 2M 14:11 (1 token) — SETTLED (tail-adopted)

**Live gloss: "evil, wickedly"** (route `kit_ruling`) — identical
to the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: "ትትነሣ እኬ እንዘ ኢትፈክድ ወትትኳነን እንዘ ኢትሠምር —
you will be raised **እኬ**, unwilling, and judged, unpleasing" —
the parallel unwilling/unpleasing clauses place እኬ in the እኩይ
"evil, wicked" field (Dillmann s.v. እኩይ, fem. እኪት), but the bulk
run records no unique one-edit target (dozens of candidates) and
no lexicon attestation for እኬ itself. Context-only inference caps
at MEDIUM. No disagreement found; no action.

## 7. እክዮሙ — 1M 15:18 (1 token) — SETTLED (tail-adopted)

**Live gloss: "their wickedness"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven affix — **እኩይ**
"evil, wicked" (Dillmann headword) in its እክይ- combining form +
the 3mpl possessive suffix -ኦሙ. Verse 1M 15:18: "ገብዑ ካዕበ ኀበ
እክዮሙ — the children of Israel returned again to **their
wickedness**". Compare the gloss layer's እከየ "evil, wickedness
of" (construct) and እኩያን in the same chapter's context. HIGH per
the stem+affix rule. No disagreement found; no action.

## 8. እኰንክሙ — 1M 15:2 (1 token) — SETTLED (tail-adopted)

**Live gloss: "that I judge you (pl.)"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven affixes — 1sg
subjunctive prefix እ- + ኰን- (verb ኰነነ/ኵነነ "judge, condemn";
cf. the gloss layer's ኵነኔ "judgement") + the 2mpl object suffix
-ክሙ. Verse 1M 15:2, the Midianite king's threat: "መጻእኩ ከመ
እኰንክሙ ወእማህረከ ንዋየክሙ — I have come **to judge you** and to
plunder your goods", with parallel 1sg+object forms እማህረከ /
አጥፍዕክሙ in the same speech. HIGH per the stem+affix rule. No
disagreement found; no action.

## 9. እኵያተ — 2M 9:26 (1 token) — SETTLED (tail-adopted)

**Live gloss: "wicked things"** (route `pace_high`) — identical
to the tail batch-14 recommendation, **HIGH**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: Dillmann headword **እኩይ** "(etiam እኵይ) part.
et adj. malus, vilis…; Subst. Pl. እኩያት" — the lexicon attests
both the variant spelling እኵይ and the plural እኩያት. እኵያተ =
እኵይ + plural -አተ (spelling variant of the cited -አት). Verse 2M
9:26: "ይትገሃሡ እምኵሉ ፍናዋት እኵያተ ዘኢይሠምሮ እግዚአብሔር — they turn
aside from all the **wicked** ways that do not please God".
Lexicon attestation for the form's stem and plural = HIGH. No
disagreement found; no action. (Its verse-mate ይትገሃሡ is flag 8
above.)

## 10. እውስቴቶሙ — 1M 13:23 (1 token) — SETTLED (tail-adopted)

**Live gloss: "from among them"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: same-verse spelling doublet in Dillmann — the
ነፋፂተ entry (gloss layer, route `fold_canon`) cites this very
passage as "ነፋጺተ ኢያትረፈ እምውስቴቶሙ Macc. f. 7" — i.e. እውስቴቶሙ
is the TEI spelling of እምውስቴቶሙ = እም "from" + **ውስተ** "in,
among" (Dillmann headword, incl. እምውስተ "e medio, ex") + -ቶሙ
"their (mpl)". Verse 1M 13:23: "ኢያትረፈ ነፋፂተ እውስቴቶሙ — no
survivor remained **from among them**". Lexicon attestation for
the passage itself = HIGH. No disagreement found; no action.

## 11. እዓቀብዎ — 1M 6:15 (1 token) — SETTLED (tail-adopted)

**Live gloss: "I keep it"** (route `kit_ruling`) — identical to
the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: "ወለእለሰ እዓቀብዎ ለሕግከ — as for those who… I
**keep it**, your law". Parse: እ- (1sg) + **ዓቀበ** "keep, guard,
observe" (the verb widely attested in the corpus itself: ዓቀበክሙ
2M 10, ይትዓቀቡ 2M 9:26) + the object suffix -ዎ. The bulk-run
candidates ተዓቀብዎ/ዓቀብዎ are not attested in the gloss layer and
ዓቀበ itself is unresolved there, and the 1sg subject reading
rests on context — capped at MEDIUM. No disagreement found; no
action.

## 12. እደዊሁን — 3M 4:35 (1 token) — SETTLED (tail-adopted)

**Live gloss: "of their hands"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: "ወኢታንኅ አበሳ ላዕሌሁ ወላዕለ ግብረ እደዊሁን — and do
not impute sin to him, nor to the work of **their hands**".
Parse: ግብረ "work, deed of" + እደዊ-, the suffixed plural stem of
**እድ** "hand" (Dillmann 5872: እድ, Pl. እደው; suffixed forms per
ê, e.g. እዴሆሙ, and ዲበ እደዊሁ ለጳውሎስ "by the hand of Paul") +
the possessive suffix. Capped at MEDIUM: the bulk record lists
two one-edit targets, እደዊሁ ("of his hands") and እደዊሆን ("of
their hands"), with no unique target, and the -ሁን suffix's
person/gender cannot be proven against -ሁ from the sources on
hand; the plural reading is favoured by the verse's plural frame
(እግዚኦሙ, ዘፈጠሮሙ, ድካሞሙ — "their Lord who created them knows
their toil"). No disagreement found; no action.

## 13. እግዚአብሔርር — 1M 15:14 (1 token) — SETTLED (tail-adopted)

**Live gloss: "God (the Lord)"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: "ወእሙቱሰ እኩያን ተቀጥቀጡ በበይናቲሆሙ እስመ
እግዚአብሔርር አግብአ መቅሠፍተ ላዕሌሆሙ — and they were evil, crushed
among themselves, because **God** brought punishment upon them"
— the slot is the divine agent, and the next verse but two uses
the variant spelling እፍዚአብሔር in the same role (1M 15:16). The
form is **እግዚአብሔር** "God, the Lord" (live gloss layer, route
`dillmann_headword`, Dillmann 8605) with a doubled final ር
(dittography). Capped at MEDIUM, not HIGH: the bulk record lists
seven one-edit targets (እግዚአብሔር and six suffixed spellings),
so Route F's unique-target criterion fails, though the base
target is the same lexeme and the sense is not in doubt. No
disagreement found; no action.

## 14. እግዚዚአብሔር — 1M 27:8 (1 token) — SETTLED (tail-adopted)

**Live gloss: "God (the Lord)"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: the creation account, fourth day — "ወበራብዕት
ይለትይ ይቤ እግዚዚአብሔር ይኩን ብርሃን ውስተ ጠፈረ ሰማይ — and on the
fourth day **God** said: let there be light in the firmament of
heaven" — the slot is the divine speaker, and the surrounding
verses use እግዚአብሔር repeatedly in that role (ገብረ እግዚአብሔር
ፀሐየ ወወርኀ immediately after, in this very verse). The form is
እግዚአብሔር (Dillmann 8605) with a doubled ዚ (dittography).
Capped at MEDIUM, not HIGH: the bulk record lists three one-edit
targets (እግአዚአብሔር, እግዘዚአብሔር, እግዚአብሔር), so Route F's
unique-target criterion fails, though every target is a spelling
variant of the same lexeme and the sense is not in doubt. No
disagreement found; no action. (Its verse-mate ይለትይ is flag 16
above.)

## 15. እጓክለ — 1M 18:4 (1 token) — SETTLED (tail-adopted)

**Live gloss: "human"** (route `kit_ruling`) — identical to the
tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: "ፈጠረ ሎሙ እግዚአብሔር ሥጋ እጓክለ እመሕያው ከመ
ያስተዓብዶሙ — God created for them the flesh of ___, **human**, to
subdue them" — of the fallen angels taking wives from the
daughters of men; the parallel phrase in the same passage is
ደቂቀ እጓለ እመሕያው "children of human(kind)" (and the same verse
opens እምደቂቀ እጓለ እመሕያው). Dillmann 5906: **እጓለ እመሕያዊ**,
"adj. rel. ad genus humanum pertinens, humanus" — the live gloss
layer carries እጓለ with that Dillmann headword entry. The bulk
record lists two one-edit targets (እክለ, እጓለ) with no unique
target, and the medial ክ element of እጓክለ has no proven
segmentation (no Dillmann headword ክለ on hand), so the
form-itself HIGH criteria are not met; the እጓለ target is
strongly favoured by the verse's own parallel እጓለ እመሕያው
collocation. Capped at MEDIUM, per Kit's compound/split-form
ruling noted in the tail dossier's terms. No disagreement found;
no action.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / state |
|---|---|---|---|---|
| 1 | እንትጎ | 3M 2:11 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no Dillmann attestation; እንተ + -ጎ parse uses no proven affix; five non-unique one-edit targets; the Wikisource draft's "without ceasing" is phrase-level only — missing evidence: a lexicon/witness attestation or a proven parse) |
| 2 | እንአ | 3M 4:24 | "while (he)" | SETTLED — tail-adopted MEDIUM (context-only conjunction akin to እንዘ; no unique target, no attestation for the spelling) |
| 3 | እንዘብከ | 3M 10:16 | "while in you (is)" | SETTLED — tail-adopted HIGH (እንዘ + በ- + -ከ proven elements; the verse's own unjoined parallel እንዘ ብከ) |
| 4 | እኢዝዝ | 1M 25:7 | HOLD — no recommendation | Tail-adopted UNRESOLVED (paired with እሲዝዝ at 25:5 suggesting a 1sg verb, but no attestation, no proven parse, two non-unique one-edit targets — missing evidence: a lexicon attestation of the stem or a sense-fixing parallel) |
| 5 | እኩዮሙ | 1M 12:36 | "their wickedness" | SETTLED — tail-adopted HIGH (እኩይ headword + proven 3mpl suffix) |
| 6 | እኬ | 2M 14:11 | "evil, wickedly" | SETTLED — tail-adopted MEDIUM (እኩይ field by parallel clauses; no unique target, no attestation for እኬ itself) |
| 7 | እክዮሙ | 1M 15:18 | "their wickedness" | SETTLED — tail-adopted HIGH (እኩይ combining form + proven 3mpl suffix) |
| 8 | እኰንክሙ | 1M 15:2 | "that I judge you (pl.)" | SETTLED — tail-adopted HIGH (ኰነነ stem + proven 1sg prefix and 2mpl object suffix) |
| 9 | እኵያተ | 2M 9:26 | "wicked things" | SETTLED — tail-adopted HIGH (እኩይ headword attests the እኵይ spelling and the plural እኩያት) |
| 10 | እውስቴቶሙ | 1M 13:23 | "from among them" | SETTLED — tail-adopted HIGH (Dillmann's ነፋፂተ entry cites this passage with the እምውስቴቶሙ spelling; እም + ውስተ + -ቶሙ) |
| 11 | እዓቀብዎ | 1M 6:15 | "I keep it" | SETTLED — tail-adopted MEDIUM (ዓቀበ corpus-attested stem; 1sg reading rests on context) |
| 12 | እደዊሁን | 3M 4:35 | "of their hands" | SETTLED — tail-adopted MEDIUM (እድ n5872 suffixed plural stem; -ሁን person not provable against -ሁ; plural frame favours "their") |
| 13 | እግዚአብሔርር | 1M 15:14 | "God (the Lord)" | SETTLED — tail-adopted MEDIUM (እግዚአብሔር n8605 with doubled final ር; seven non-unique one-edit targets) |
| 14 | እግዚዚአብሔር | 1M 27:8 | "God (the Lord)" | SETTLED — tail-adopted MEDIUM (እግዚአብሔር n8605 with doubled ዚ; three non-unique one-edit targets, all the same lexeme) |
| 15 | እጓክለ | 1M 18:4 | "human" | SETTLED — tail-adopted MEDIUM (እጓለ n5906 favoured by the verse's own parallel collocation; medial ክ unsegmented; two non-unique targets) |

**Flags:** 17 wrong live glosses, 23 tokens (flag 5 ወበምድር 5
tokens; flags 12 and 17, 2 tokens each; the rest 1 token each) —
all replacements, no totals change. **Cascades:** none expected
(no gloss-NULL row records any of the fifteen as target; the class
hits are stems of other forms, none glossed here). **Already
settled:** 13 of 15 (all tail batch-14, applied at its close
2026-12-18). **Holds:** 2 (እንትጎ, እኢዝዝ — both tail-adopted
UNRESOLVED). **Open questions for Kit:** none new; item 1's
Wikisource phrase note and the carried መርሆሙ open question (batch
49, at 1M 13:23 in item 10's verse) are recorded in place, and
neither changes a verdict in this batch.

---
RULED by Kit 2026-12-19 02:54 PT: "Proceed with batch 53 as recommended and correct the flagged errors" — 17 corrections approved; no new glosses; holds እንትጎ and እኢዝዝ stay open. ወኢለንስሐ conflict (b51 verb reading n4823 vs b53 noun reading n4826) left to Muse to resolve against the verse before the combined apply, with disclosure in the report (ተሐዩ pattern). Apply is combined with batches 50-57 into one transaction.
