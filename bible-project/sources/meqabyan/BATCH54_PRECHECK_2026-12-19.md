# Batch 54 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 53, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 54 is indices 360–374 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); all fifteen are 1-token forms. **The two ends have met
on this stretch too**: the tail pace job's batch 14 (closed and
applied 2026-12-18) already dossiers all fifteen of these forms,
and the coordination check in this pass — live layer read-only
(`bible_v2.db`, `mode=ro`) plus the tail store on Lampy
(`/home/mcpgw/projects/meqabyan-study/residue_batches/
batch_014.jsonl`) — found **twelve of the fifteen already glossed
live, in every case with exactly the tail batch-14 recommendation**,
and the remaining three (ኦሁ, ኦዓብዳን, ከዕወተ) graded UNRESOLVED by
the tail dossier and still gloss-NULL live. Per the coordination
instruction, the tail recommendations and grades are **adopted**
for all fifteen — cited as provenance, not re-derived — and no
disagreement with the lexicon evidence visible in this pass was
found for any of them. Live glossed totals verified in this pass,
read 2026-12-19: **4,958 forms / 13,878 tokens** (null-gloss
residue 4,318 forms / 8,416 tokens of 9,276 forms / 22,294 tokens
in all; the FK baseline is the standing 176,042, not re-run in this
read-only pass). This dossier is held outside the bible-project
tree until presented, per the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. The hits are ከሙነ
(constructs[50], the form itself, stem ከሙን — the form is settled,
item 7, so no class action), and three of the fifteen standing as
recorded chain TARGETS: ኩነነ (chainsB[613], chain form ይኩነነ),
ካህናቲሆሙ (chainsB[498], chain form ወካህናቲሆሙ) and ካል
(chainsB[389], chain form ካልየ). All three cascades have **already
fired**: ይኩነነ stands glossed "let it be for us" (route
`cascade_chain`), ወካህናቲሆሙ stands glossed "and their priests"
(route `kit_ruling`), and ካልየ stands glossed "my word" (route
`pace_high`, recorded target ካል). **No cascade is expected from
this batch**: no open item glosses a recorded chain target. The
ይሰግዱ chain was re-checked: it still stands gloss-NULL (route
`segmentation`, recorded target ሰግዱ, at 1M 19:7), its standing
rejection on person-marking unchanged, and nothing in this batch
touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Every recommendation adopted or proposed in
this dossier is a single rendering, except item 8's settled tail
wording, which stands as applied and is not re-proposed here.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout. Kit's compound ruling (2026-12-19)
is noted where it bears: no item in this batch is a compound or
split form, but two split pairs stand in the swept verses and are
carried in the adjacency notes for the future compound pass.

Sources: the tail store dossiers (`batch_014.jsonl` and
`batch_014_summary.md` on Lampy — the provenance for all fifteen
items); Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); canon
counts from `canon_forms.json` (`forms` subdict, 82 canon files,
518,791 tokens). All fifteen exact forms are canon 0×. The
Wikisource community draft (CC BY-SA 4.0, via Amharic) was checked
for the three unresolved items — all in 2 Meqabyan, whose draft is
complete — through the ingest remap (`wikisource_2m_units.json`):
at 2M 6:7 the draft dissolves ኦሁ into its idiom ("they refused to
agree"), at 2M 21:7 it addresses the verse to "you lazy ones", and
at 2M 9:22 (draft unit 9:21) it renders the ከዕወተ ደም phrase "the
shedding of blood". None of the three is a lexicon attestation, so
**no draft corroboration is claimed for any gloss**; the 9:22
rendering is recorded in item 10 as a lead, nothing more. Leslau
was not needed for the adopted items; for the three holds it
remains the unchecked avenue, as the tail dossiers state.

The batch's shape: the front walk has converged with the tail —
twelve settled forms whose tail dossiers stand, three holds the
tail also could not resolve, and the batch's new content is its
flag haul: **twelve wrong live glosses, 25 tokens** — headlined by
a three-form cluster in a single verse (3M 1:16) all wearing the
entry for ማእኰት "gift of glory", whose own citation is that very
verse (Macc. f. 22), ወያከብር "and he honours" (4 tokens) wearing
the entry for ልብስ "garment", and ወጽንዓ "and might" (3 tokens)
wearing the entry for ጽንጹን "fragile, rotten" — the opposite sense,
named as the opposite inside the worn entry's own text. No flag in
this batch duplicates a flag filed by batches 42–49; flag 8's form
is the spelling sibling of batch 44's corrected አስሐትኮሙ, a
distinct form, and the kinship is noted on the flag.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twelve flags, 25 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all twelve carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and
changes no totals. The sweep covered each item's verse and its
immediate neighbours (±1 verse); it did not range further, and
that bound is stated plainly. The mechanisms are the standing
ones: citation's-other-member matches (flags 1, 2, 3, 6, 7, 8, 10,
12) and wrong-entry attachments on segmentation/fold/headword
briefs (flags 4, 5, 9, 11).

1. **ይቁሙ (2 tokens: 2M 18:3; 3M 2:2, item 1's verse) — "they
   stand" wearing the entry for ፍኖት "way, journey".** Its live
   gloss (route `segmentation`, target ቁሙ, entry n10027) is the
   text of **ፍኖት** (n10027: "subst.… via, iter, quod quis
   facit") — whose citations contain the imperative ቁሚ at Jer.
   31:19 ("ቁሚ ውስተ ፍኖት — stand in the way"). The form is the
   imperfect of **ቆመ** (n3543: "I,1… Subj. ይቁም, stare"), whose
   entry presents this very subjunctive, and both occurrences are
   the verb: "ሀለዎሙ ይቁሙ ቅድመ ምኵናኑ ለእግዚአብሔር — they are present,
   **they stand** before the judge of God" (2M 18:3); "ወኢየኃድጎሙ
   ይቁሙ ውስተ ሠናይ ምግባር — and I will not let them **stand** in a
   good work" (3M 2:2). No journey stands in the form.
   Counter-gloss available: **"they stand" (n3543)**. Removed
   gloss begins: "subst. , fem. et m. , Pl. ፍናው፡ et ፍናዌ፡, Pl.
   Pl. ፍናዋት፡ … via , iter , quod quis facit: ይሜርድ፡ ፍኖቶ፡ Ps.
   18,6…".
2. **ወነፍሳተ (1 token: 2M 14:21, item 5's neighbouring verse) —
   "and the souls" wearing the entry for ከበበ "to wind round".**
   Its live gloss (route `dillmann_body`, entry n6187) is the
   text of **ከበበ** (n6187: "I,1… in orbem circumsistere,
   orbis instar cingere, circuire") — whose own citation contains
   our exact phrase: "ርእየቶ (Maria) ለዳዊት ምስለ ኵሎሙ ማኅበረ ነቢያት
   ወነፍሳተ ጻድቃን ከቢቦሙ ከመ አረፍት Sx. Jac. 16" ("she saw David
   with all the company of the prophets **and the souls of the
   righteous**, encircling them like a wall"). The form is ወ +
   **ነፍሳት**, the plural **ነፍስ** (n5324: "subst.… Pl. ነፍሳት,
   anima") itself presents: "ወነፍሳተ ጻድቃንሰ ውስተ ገነት በፍሥሐ
   ይትዓፅዋ — and **the souls** of the righteous will be shut in
   paradise in joy". No winding stands in the form.
   Counter-gloss available: **"and the souls" (n5324)**. Removed
   gloss begins: "I,1 [كَبَّ convolvit , in glomos collegit fila…
   Subj. ይክብብ፡, in orbem circumsistere…".
3. **ወዳዊትኒ (1 token: 3M 9:23, item 8's verse) — "and David
   also" wearing the entry for ዐጽፍ "garment, robe".** Its live
   gloss (route `dillmann_body`, entry n7414) is the text of
   **ዐጽፍ** (n7414: "subst.… amictus: amiculum, pallium, stola,
   tunica") — whose own citation contains our form: "ወዳዊትኒ
   ቅኑት በዐጽፍ ዘዕጹብ ሤጡ 1 Par. 15,27" ("**and David**, girt with
   a costly robe"). The form is ወ + **ዳዊት** (n8121, n. pr.
   David) + the enclitic -ኒ "also": "ወዳዊትኒ ተነበየ በእንቲአሁ —
   and **David also** prophesied concerning him". No robe stands
   in the form. Counter-gloss available: **"and David also"
   (n8121)**. Removed gloss begins: "subst. ( m. ), Pl. አዕጽፍት፡
   et ዐጽፋት፡, amictus : et amiculum , pallium , stola , et
   tunica…".
4. **ወያከብር (4 tokens: 1M 4:38; 1M 28:50; 3M 8:12; 3M 9:22,
   item 8's neighbouring verse) — "and he honours" wearing the
   entry for ልብስ "garment".** Its live gloss (route
   `dillmann_body`, entry n283) is the text of **ልብስ** (n283:
   "subst.… vestimentum, vestis (ἱμάτιον, ἔνδυμα)"). The form is
   ወ + the imperfect of **አከብረ**, the causative of **ከብረ**
   (n6171: "I,1… magni aestimari, honorari"), and all four
   occurrences stand in the one divine-attribute series: "ዘያነዲ
   ወዘያብዕል ዘየኀሥር ወያከብር — who impoverishes and enriches,
   brings low **and honours**" (1M 4:38); "እስመ ውዕቱ ያብዕል ወያነዲ
   ያኃሥር ወያከብር — for He enriches, impoverishes, brings low,
   **and honours**" (3M 9:22; likewise 3M 8:12; at 1M 28:50 the
   series runs over those who love Him). No garment stands in
   the form. Counter-gloss available: **"and he honours"
   (n6171)**. Removed gloss begins: "subst. , plerumque m. ,
   Plur. አልባስ፡, Pl. Pl. አልባሳት፡ … vestimentum , vestis
   (ἱμάτιον, ἔνδυμα) Hebr. 1,11…".
5. **ወጽንዓ (3 tokens: 1M 2:25, item 11's verse; 1M 13:10;
   1M 21:6) — "and might" wearing the entry for ጽንጹን "fragile,
   rotten".** Its live gloss (route `dillmann_body`, entry
   n9416) is the text of **ጽንጹን** (n9416: "part. fragilis,
   caducus, putridus, futilis") — and that entry's own text sets
   our word against its headword: the libellus it cites is
   inscribed "በእንተ ጽንዕት ወጽንጽንት (de firmo et caduco, i.e. utili
   et inutili)" — of the firm and the rotten. The form is ወ +
   **ጽንዕ** (n9399: "subst.… firmitas… fortitudo, virtus, robur,
   potentia"), and all three occurrences read "and might":
   "ኩነነ ኀይለ ወጽንዓ ወፀውነ — be for us strength **and might** and
   refuge" (1M 2:25); "ይሁቦሙ ኃይለ ወጽንዓ ለድኩማን — he gives them
   strength **and might** to the weak" (1M 13:10, whose own
   parallel names ጽኑዓን "the strong"); "ይኩኖ ኃይለ ወጽንዓ — be to
   him strength **and might**" (1M 21:6). No rottenness stands
   in the form. Counter-gloss available: **"and might"
   (n9399)**. Removed gloss begins: "part. fragilis , caducus ,
   putridus , futilis : ብሂልሰ፤ ኢሀሎ፡ ቃለ፡ እግዚአብሔር፤ ሕስው፡ ወጽንጹን፡
   ኅሊና፡ ነገር፡ ውእቱ…".
6. **ወአፅንዓ (2 tokens: 1M 27:1 and 1M 27:2, item 14's verse and
   its neighbour) — "and he established (it)" wearing the entry
   for ሰዋቅ "prop, support".** Its live gloss (route
   `fold_canon`, target ወአጽንዓ, entry n2956) is the text of
   **ሰዋቅ** (n2956: "subst.… fulcrum, fulcimentum, adminiculum,
   pedamen, columen, sustentaculum") — whose own citation is our
   very scene: "(Deus) ሳረራ ለምድር ዲበ ማይ ወአጽንዓ ዘእንበለ ሰዋቅ
   Macc. f. 25" ("God founded the earth upon the water **and
   made it firm** without a prop"). The form is ወ + **አጽንዐ**
   (n9393: "II,1 durum et firmum reddere… stabilire, solidare",
   with the earth-on-waters texts at Ps. 92:2; 103:6; 135:6):
   "ወአፅንዓ ለምድር ዲበ ማይ — and **he established** the earth upon
   the water" (1M 27:1); "ወአፅንዓ ለዓለም — and **he established**
   the world" (1M 27:2). No prop stands in the form.
   Counter-gloss available: **"and he established (it)"
   (n9393)**. Removed gloss begins: "et ሰዋቅ፡ subst. , Pl.
   አስዋቅ፡ … fulcrum , fulcimentum , adminiculum , pedamen ,
   columen , sustentaculum…".
7. **ዘፈጠረኒ (1 token: 3M 1:16, item 15's neighbouring verse) —
   "who created me" wearing the entry for ማእኰት "gift of
   glory".** Its live gloss (route `dillmann_body`, entry
   n5801) is the text of **ማእኰት** (n5801: "subst. donum
   gloriae vel glorificationis") — whose own citation is this
   very verse, Satan speaking (Macc. f. 22): "ወብየ ማእኰተ እምኀበ
   ዘፈጠረኒ ከመ እለ አስሐትክዎሙ ይትወደዩ ምስሌየ ውስተ እሳት". The form is
   ዘ + **ፈጠረ** (n10098: "I,1… creare, formare") + the 1cs
   suffix: "እምኀበ ዘፈጠረኒ — from him **who created me**". No
   gift of glory stands in the form. Counter-gloss available:
   **"who created me" (n10098)**. Removed gloss begins: "et
   ማእኮት፡ subst. donum gloriae vel glorificationis : ሀቦ፡ (sc.
   da mortuo) እግዚኦ፡ ማእኰተ፡ መንፈስ፡ ቅዱስ…". Flags 7, 8 and 11 are
   one cluster: three forms in this single verse all wear this
   one entry, whose citation is the verse itself.
8. **አስሐትክዎሙ (4 tokens: 3M 1:16; 3M 1:18; 3M 1:19 ×2, item
   15's neighbouring verses) — "you led them astray" wearing the
   same ማእኰት entry.** Its live gloss (route `dillmann_body`,
   recorded target ማእኰት, entry n5801) is the entry text of flag
   7. The form is **አስሐተ** (n2492: "II,1 errare vel oberrare
   facere (a recta via abducere)… in errorem inducere, seducere,
   decipere") + the 2ms subject and 3mpl object suffixes, in
   Satan's speeches: "ከመ እለ አስሐትክዎሙ ይትወደዩ ምስሌየ — so that
   those **you led astray** will be cast with me" (3M 1:16);
   "እለ አስሐትክዎሙ ይኩኑ ምስሌየ — those **you led astray** will be
   with me" (3M 1:18); "ዘከመ አስሐትክዎሙ — as **you led them
   astray**" (3M 1:19, twice). This is the spelling sibling of
   አስሐትኮሙ (3M 1:23), whose identical wrong attachment batch 44
   flagged and whose ruled gloss stands in the layer as **"you
   led them astray"** (route `kit_ruling_variant`, n2492) — a
   distinct form, not an overlap: one correction here, matching
   the sibling's ruled text. No gift of glory stands in the
   form. Counter-gloss available: **"you led them astray"
   (n2492)**. Removed gloss begins: "et ማእኮት፡ subst. donum
   gloriae vel glorificationis…".
9. **አፍቀሮሙ (2 tokens: 1M 5:24; 1M 36:39, item 12's
   neighbouring verse) — "he loved them" wearing the entry for
   the relative pronoun ዘ.** Its live gloss (route
   `segmentation`, target አፍቀሮ, entry n7441) is the text of
   **ዘ** (n7441: "pron. rel. et conj. rel.… Sing. m. ዘ, fem.
   እንተ, Pl. እለ: qui, quae, quod"). The form is አፍቀሮ, the
   causative perfect of **ፍቅረ** "to love" (the entry family at
   ፍቅር n9941: "subst.… amor"), + the 3pl suffix: "አፍቀሮሙ ፈድ
   ፋደ — **he loved them** exceedingly" (1M 5:24); "ወለእለ
   አፍቀርዎ ወዓቀቡ ትእዛዞ አፍቀሮሙ ከመ ያብዝኅ ዘርኦሙ — and those who
   loved him and kept his commandments, **he loved them**, that
   he might multiply their seed" (1M 36:39). No relative pronoun
   stands in the form. Counter-gloss available: **"he loved
   them" (ፍቅረ; family anchor ፍቅር n9941) — MEDIUM, top of
   band** (the stem and both clauses fix the sense; stated: the
   suffixed string is attested nowhere and the verb is carried
   in the CSV extract by its noun, no separate verb headword
   row). Removed gloss begins: "pron. rel. et conj. rel. (
   gramm. § 147; gramm. § 169,5). Pron. rel. : Sing. m. ዘ፡,
   fem. እንተ፡, Pl. c. እለ፡ qui , quae , quod…".
10. **እመንበርየ (3 tokens: 3M 1:15; 3M 1:18, item 15's
    neighbouring verse; 3M 2:7) — "from my seat" wearing the
    entry for ተንሥአ "to rise".** Its live gloss (route
    `dillmann_body`, target ተንሥአ, entry n4805) is the text of
    **ተንሥአ** (n4805: "III,1… surgere, assurgere, exsurgere") —
    whose citations contain our phrase: "እመንበር Jud. 3,20"
    (Ehud rising **from the seat**). The form is እም +
    **መንበር** (n4931: "subst.… sedes i.e. sedile, sella, solium,
    thronus") + the 1cs suffix, in Satan's fall narrative, all
    three times: "አውድቀኒ እግዚአብሔር እመንበርየ — God cast me down
    **from my seat**" (3M 1:15); "ተሰደድኩ እመንበርየ — I was
    exiled **from my seat**" (3M 1:18; likewise 3M 2:7). No
    rising stands in the form. Counter-gloss available: **"from
    my seat" (n4931)**. Removed gloss begins: "III,1 (proprie
    Refl. ab አንሥአ፡, sed in libris Mss. crebro cum ተነሥአ፡
    confunditur…) Imperf. et Subj. ይትነሣእ፡, Imperat. ተንሥእ፡…
    surgere , assurgere , exsurgere…".
11. **ወብየ (1 token: 3M 1:16, item 15's neighbouring verse) —
    "and by me" wearing the same ማእኰት entry.** Its live gloss
    (route `dillmann_body`, entry n5801) is the entry text of
    flags 7–8; the form is the first word of that entry's own
    Macc. f. 22 citation. The form is ወ + **ብየ** (በ + the 1cs
    suffix; the layer glosses ብየ "in me", 8 tokens), in Satan's
    claim: "ወብየ ማዕኰት እምኀበ ዘፈጠረኒ — and **by me** [is] the
    granted favour, from him who created me". The instrumental
    reading is the speaker's own idiom (ኢስሕቱ ብየ "they did not
    go astray **by me**", 3M 1:19). No gift of glory stands in
    the form itself. Counter-gloss available: **"and by me" —
    MEDIUM, top of band** (the segmentation is a proven-affix
    analysis and the clause fixes the instrumental sense;
    stated: the layer's standing gloss for ብየ is the locative
    "in me", and Kit may prefer the compound to match it).
    Removed gloss begins: "et ማእኮት፡ subst. donum gloriae vel
    glorificationis…".
12. **በውሁዳን (1 token: 1M 24:1, item 4's neighbouring verse) —
    "with few" wearing the entry for ኈልቍ "number".** Its live
    gloss (route `segmentation`, target ውሁዳን, entry n4418) is
    the text of **ኈልቍ** (n4418: "subst.… enumeratio,
    numerus"). The form is በ + **ውኁዳን**, the plural of
    **ውኁድ** (n6656: "part.… paucus, exiguus, minimus"), whose
    entry itself cites the plural: "ውኁዳን 4 Esr. 6,20; 4 Esr.
    8,2; 4 Esr. 8,6; 4 Esr. 10,72; Judith 9,11; Ps. 16,14…"
    — ours writes ሀ for ኀ. The verse is Gideon's battle, built
    on the contrast the worn gloss destroys: "ጌዴዎንሰ ሶበ ተአመኖ
    ለእግዚአብሔር በውሁዳን ሠራዊት ሞዓ ወአዕላፈ ሠራዊት እለ አልቦሙ ኊልቍ ከመ
    አንበጣ — Gideon, when he trusted in God, **with few** troops
    conquered, and thousands of troops who had no number (ኊልቍ,
    glossed in the layer "number, count"), like locusts". The
    number-word stands in the verse — on the enemy. Counter-
    gloss available: **"with few" (n6656) — MEDIUM, top of
    band** (the entry presents the plural itself and the verse's
    contrast fixes the sense; stated: our spelling folds ኀ to
    ሀ, and the collective construction with ሠራዊት is the
    translator's, not the lexicon's). Removed gloss begins: "et
    ኈልቍ፡ subst. , plerumque m. , Pl. ኍለቍ፡ … enumeratio ,
    numerus : Ps. 38,6; Hen. 5,9; Dan. 9,2…".

Adjacency notes (verse-mates and near forms, not flags):
**አብሎቶሙ** (1 token at 2M 6:7, glossed with the full entry text
of አብሎተ/አብሀለ n3744 — item 3's verse-mate: NOT flagged, because
the text is the form's own entry: the entry presents the idiom
"ስእነ ኦሆ አብሎቶ Sx. Tachs. 5" ("he could not persuade him"), and
our clause is that idiom with the plural suffix — "ወስእንዎሙ ኦሁ
አብሎቶሙ — and they could not persuade them"; under the batch-41
grain convention the lexicon-dump display of a form's own entry is
not flagged); **ትት + ዓሠር** (2M 14:22, item 5's verse — a split
pair: ትት stands gloss-NULL and ዓሠር wears an artifact note,
"part of ትትዓሠር, 'you will be punished' (split after ትት in this
witness)"; the note is a correct join label, not a wrong gloss,
and under Kit's compound ruling of 2026-12-19 the pair is material
for the future compound pass — no gloss is proposed here, and the
note's rendering "punished" is not reconciled with batch 45's
ruled ትትዓሠይ "you will be repaid" in this pass); **ሐተከ** (2M
14:23 — the matching split tail of ዘአስሐተከ, wearing its own
artifact note; same disposition); **ሉብኦ** (1 token at 2M 14:23,
gloss NULL — a standing hold, untouched); **ኃው** (1 token at 2M
14:33, gloss NULL — batch 46's hold, untouched); **ወሐዊር** (1
token at 2M 9:22, wearing the entry text of n8729 — already filed
as an open question by batch 46; not re-filed here); **አንሀ** (1
token at 3M 1:17, wearing the entry text of its recorded stem
አንሀየ n4773 — its own entry's text, grain only, not flagged).

**Open questions, not flags.** (a) **ንመጡ** (1 token: 1M 2:25,
item 11's verse): "ከመ ንመጡ ነፍስነ እሞት በእንተ ስምከ ቅዱስ — that we
may … our life unto death for your holy name". Its live gloss
(route `dillmann_body`, entry n7802) is the text of **ደለወ**
(n7802: "I,1… librare, pendĕre, ponderare" — to weigh out, pay
out), but ንመጡ cannot be a form of ደለወ (the radicals do not
match: ደ-ለ-ወ against መ-ጡ), so the worn text is not the form's
own entry. The clause wants a verb of giving up or delivering,
but no stem for the form was located in this pass — no Dillmann
headword or body hit for መጥወ or any parse of ንመጡ was found
(canon 0×) — so no counter-gloss can be verified. Named as an
open question, not a flag; **the missing evidence is a lexicon
attestation of the stem** (Leslau unchecked). (b) **ወይደዩኒ** (1
token: 3M 1:17, item 15's neighbouring verse): "ወአዘዘ ከመ
ይዕሥሩኒ ወይደዩኒ ውስተ ገሃነም — and he ordered that they bind me
and … me into Gehenna". Its live gloss (route `canon_stem`,
target ወይደዩ, entry n5169) is the text of **አንድድ** (n5169:
"subst.… materia, qua accenditur vel inflammatur" — tinder),
whose citation contains the string ወይደዩ in the furnace text
(Macc. f. 2: "አዘዘ ያንድዱ እቶነ ወይደዩ ውስቴቱ መናግንተ ጽህርት…"). In our
clause the form is a verb with the 1cs object suffix — "and they
cast me" is the sense the frame requires — but no Dillmann
headword or body attestation for a stem ደየ was located in this
pass (canon 0× for the form), so no counter-gloss can be
verified. Named as an open question; **the missing evidence is a
lexicon attestation of the stem** (Leslau unchecked). (c)
**ተማእከኒ** (1 token: 3M 1:17, the same verse): "እግዚእየ እስመ
ተማእከኒ ወበመቅሠፍትከ ገሠጽከኒ ወበመዓትከ ቀሠፍከኒ — my Lord, since you
…, and with your rod you chastised me and with your wrath you
smote me". Its live gloss (route `kit_ruling_variant`, recorded
target ተልእከኒ) is the text of **ተለአከ** (n347: "III,1 mitti
vel se mitti sinere" — to be sent) — the provenance is a Kit
variant ruling, named here plainly, as batch 49 named flag 14's.
The string ተማእከኒ does not match ተልእከኒ letter for letter (ም
against ልእ), the parallel punishment verbs fix only that a 2ms
verb of affliction stands here, and this pass located no
attestation that separates the candidates. No counter-gloss is
proposed; named as an open question for a future case-by-case
ruling, and neither (a), (b) nor (c) is settled by any ruling in
this batch.

---

## Items 1–15 — the fifteen forms

**Adoption note.** Items marked SETTLED are already glossed in the
live layer; for each, the live gloss was compared against the tail
batch-14 dossier and found identical to its recommendation, and
the tail grade is carried as the item's grade. Items marked HOLD
are the tail dossier's UNRESOLVED verdicts, adopted: the missing
evidence is stated exactly, and nothing is guessed. No item in
this batch needs a new ruling to settle it — the twelve are done,
and the three holds stand open on the evidence stated.

## 1. እጠበቦሙ — 3M 2:2 (1 token) — SETTLED (tail-adopted)

**Live gloss: "I deceive them cunningly"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis — 1sg
imperfect prefix እ-/አ- (both spellings occur in the verse itself:
አጠበቦሙ, እጠበቦሙ) + stem ጠበብ + the 3mpl object suffix -ኦሙ.
Dillmann n8894 (ጠበበ I,1 "sapere") and n8896 (ተጠበበ III: "in
malam partem, callide decipere, artibus circumvenire aliquem")
cite the exact paradigm: 1sg እጠበብ (Koh. 7:23) and the
object-suffixed ተጠበቦሙ at Judith 5:11. The bulk record's two
one-edit targets (ተጠበቦሙ, ንጠበቦሙ) are other persons of this
same stem, not rival lexemes. Verse 3M 2:2, the deceiver
speaking: "እስመ አነ እጠበቦሙ በኵሉ ለደቂቀ አዳም — for **I deceive
them cunningly** in everything, for the children of Adam". No
disagreement found; no action.

## 2. እፍዚአብሔር — 1M 15:16 (1 token) — SETTLED (tail-adopted)

**Live gloss: "God (the Lord)"** (route `kit_ruling`) — identical
to the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: the slot is the divine subject of አድኃኖሙ "he
saved them" — "ወከመዝ አድኃኖሙ እፍዚአብሔር ለደቂቀ እስራኤል — and thus
**God** saved the children of Israel" (1M 15:16) — and the
surrounding passage uses እግዚአብሔር repeatedly in that role,
including the doubled-final variant እግዚአብሔርር at 1M 15:14. The
form differs from እግዚአብሔር "God, the Lord" (n8605) by a single
fidel (ፍ for ግ), and every one-edit target in the bulk record
(እዚአብሔር, እገዚአብሔር, እጊዚአብሔር, እግዚአብሔር) is a spelling variant
of that same lexeme, so the sense is not in doubt. Capped at
MEDIUM: Route F requires a UNIQUE one-edit target and four
orthographic targets are recorded. No disagreement found; no
action.

## 3. ኦሁ — 2M 6:7 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse: "ወስእንዎሙ ኦሁ አብሎቶሙ እስመ ትእዛዘ አቡሆሙ የዓክቡ — and
they could not … them, because they kept their father's command"
— the idol-worshippers failing to persuade the sons of Meqabis
to eat the unclean sacrifice (the persuasion idiom is carried by
አብሎቶሙ, flag-sweep adjacency note above). Attested: the token
stands in the corpus at this verse. Unknown — and missing
exactly: any segmentation of ኦሁ that survives scrutiny — ሁ in
Dillmann is either the 3ms pronominal suffix (n3) or the
interrogative suffix particle (n4), neither of which yields a
proven parse in this slot after ስእንዎሙ, and the bulk record
lists 30+ one-edit targets (ሁ, አሁ, እሁ, ኦ, ኦሆ, ኦነ…) with no
unique target. Whether the form is an interjection, a corrupt
pronoun form, or a scribal artifact cannot be proven from the
sources on hand. **The missing evidence is a lexicon attestation
of the form or a proven parse.** The Wikisource draft (unit 6:7)
dissolves the word into its idiom ("they refused to agree") and
attests nothing for the form itself. Leslau remains the
unchecked avenue.

## 4. ኦነገሥት — 1M 24:2 (1 token) — SETTLED (tail-adopted)

**Live gloss: "O kings"** (route `pace_high`) — identical to the
tail batch-14 recommendation, **HIGH**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis —
vocative prefix ኦ (n5374: "acclamantis, o nota Vocativi", prefixed
to nouns) + ነገሥት, glossed "kings" in the live layer (route
`dillmann_body`). Verse 1M 24:2: "አልቦ ባዕድ አምላክ ዘእንበሌየ ኦነገሥት
ወመኳንንት — there is no other god besides me, **O kings** and
princes"; the coordinated ወመኳንንት "and princes" confirms the
vocative address. No disagreement found; no action.

## 5. ኦአይሁዳዊ — 2M 14:22 (1 token) — SETTLED (tail-adopted)

**Live gloss: "O Jew (Judaean)"** (route `pace_high`) — identical
to the tail batch-14 recommendation, **HIGH**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis —
vocative prefix ኦ (n5374) + አይሁዳዊ, itself a Dillmann headword
(n7745: "adj. rel. et subst., Judaeus et Judaicus"). Verse 2M
14:22: "ወአንተሰ ኦአይሁዳዊ ወሳምራዊ ወፈሪሳዊ ወሰዱቃዊ — and you — **O
Jew**, and Samaritan, and Pharisee, and Sadducee — until the time
of your judgment…"; the parallel series of -አዊ relational
adjectives in the same clause confirms the parse. No disagreement
found; no action.

## 6. ኦዓብዳን — 2M 21:7 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse: "ኦዓብዳን ተዘከሩ ከመ ተኃልፉ ወብዕልክሙኒ የኃልፍ ምስሌክሙ — O
**ዓብዳን**, remember that you will pass away, and your wealth
will pass away with you", addressed to the wealthy sinners of
the preceding verses. Attested: the initial ኦ is the proven
vocative prefix (n5374, as items 4–5). Unknown — and missing
exactly: any attestation of the stem ዓብዳን itself — no Dillmann
headword ዓብዳን/ዓብድ exists, and the bulk record's one-edit
targets (ለዓብዳን, ወዓብዳን, ዓብዳን) are all themselves unglossed. A
vocative frame with an unattested stem cannot carry a gloss
under the binding discipline (the "plunder" precedent). **The
missing evidence is a lexicon or witness attestation of the
stem.** The Wikisource draft (unit 21:7) addresses the verse to
"you lazy ones", which fits the vocative frame but attests no
stem and is not claimed as corroboration. Leslau remains the
unchecked avenue.

## 7. ከሙነ — 1M 8:32 (1 token) — SETTLED (tail-adopted)

**Live gloss: "cumin"** (route `kit_ruling`) — identical to the
tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: seed-list context — "ለእመ ዘራእከ ሥርናየ … ሰገመ …
ከሙነ — if you sow wheat…, barley…, **cumin** likewise yields"
(1M 8:32), a grain/seed list where ከሙን "cumin" is the expected
third seed. The form differs from ከሙን by the final letter only
(ነ for ን), but that variant is not a unique one-edit target in
the bulk run and the form itself is not Dillmann-attested, so
MEDIUM. The class lists record the form as a construct candidate
(constructs[50], stem ከሙን); it is settled, so no class action
arises. No disagreement found; no action.

## 8. ከምቶ — 3M 9:23 (1 token) — SETTLED (tail-adopted)

**Live gloss: "vanity (a breath)"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`. The settled wording
stands as applied under the standing approvals; it is reported,
not re-proposed.

The tail dossier: the verse is David quoted — "ሰብእሰ ከምቶ ይመስል
ወመዋዕሊሁ ከመ ጽላሎት የኃልፍ — man is like **ከምቶ**, his days pass
like a shadow" (3M 9:23) = Ps. 144:4 (ሰብእ ከምተ/הבל ይመስል, "man
is like a breath/vanity"). The Psalm parallel fixes the sense,
but the form's own morphology (ከምቶ against ከምተ) is not
lexicon-attested in Dillmann, so MEDIUM on the parallel-text
evidence, not HIGH. No disagreement found; no action. (Its
verse-mate ወዳዊትኒ is flag 3.)

## 9. ከርን — 2M 14:34 (1 token) — SETTLED (tail-adopted)

**Live gloss: "trumpet"** (route `kit_ruling`) — identical to the
tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: Dillmann n3338 ቀርን ("cornu, buccina, tuba,
σάλπιγξ"); ከርን read as a spelling variant of ቀርን
"horn/trumpet". Verse 2M 14:34: "በንፍሐተ ከርን ይትነሥኡ ሙታን — at
the blowing of the **trumpet** the dead will rise". The blowing +
resurrection context fits "trumpet" uniquely in sense, but the
identification rests on context plus a non-unique one-edit
neighbourhood, so MEDIUM. No disagreement found; no action.

## 10. ከዕወተ — 2M 9:22 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse, in the catalogue of the sinners' ways: "ወረዊጽ ውስተ
ከዕወተ ደም — and rushing into the **ከዕወተ** of blood" (2M 9:22).
Attested: the token stands in the corpus at this verse. Unknown
— and missing exactly: any lexicon attestation for the form
itself and any proven segmentation — the bulk-run one-edit
targets ከዕበተ and ክዕወተ are not unique and neither resolves in
Dillmann. A sense inferred from the catalogue alone is exactly
the context-only inference the grading discipline refuses to
bank. **The missing evidence is a lexicon attestation of the
form or its stem.** One lead is recorded, not banked: the
Wikisource draft (unit 9:21) renders the phrase "the shedding of
blood", which points toward ከዐወ "to pour out" with the ዐ/ዕ fold
— a direction for a future Leslau or witness check, not an
attestation. Leslau remains the unchecked avenue.

## 11. ኩነነ — 1M 2:25 (1 token) — SETTLED (tail-adopted)

**Live gloss: "be for us"** (route `pace_high`) — identical to
the tail batch-14 recommendation, **HIGH**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis —
Dillmann n6290 ኮነ (I,1) presents the imperative ኩን and cites
the verb with a pronominal suffix pro dativo: "ኮነነ በከመ ፈከረ
Gen. 41:13". ኩነነ = imperative ኩን + the 1pl suffix -ነ. Verse
1M 2:25, the martyrs' prayer: "ወባሕቱ ኩነነ ኀይለ ወጽንዓ ወፀውነ —
but **be for us** strength, might and protection"; the second
occurrence ይኩነነ ህየንተ ሞትነ "let it be for us in place of our
death" confirms the suffixed stem. The form is a recorded chain
target (chainsB[613]); its chain form ይኩነነ already stands
cascade-glossed "let it be for us", so no cascade arises. No
disagreement found; no action. (Its verse-mates ወጽንዓ and ንመጡ
are flag 5 and open question (a).)

## 12. ኪዲኖ — 1M 36:38 (1 token) — SETTLED (tail-adopted)

**Live gloss: "his covenant"** (route `kit_ruling`) — identical
to the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: ኪዲኖ = ኪዳን (n6355: "stipulatio, testamentum",
covenant) + -ኦ (3ms possessive/accusative), the -ኦ spelling of
the suffixed form (cf. one-edit target ኪዳኖ). Verse 1M 36:38:
God relents "በእንተ አበዊሆሙ ዘመሐለ ወዓቀመ ኪዲኖ ምስለ አብርሃም ወይስሐቅ
ወያዕቆብ — for the sake of their fathers, to whom he swore and
established **his covenant** with Abraham and Isaac and Jacob".
The oath/covenant collocation fits exactly, but the bulk-run
one-edit targets (ኪዳኖ, ዲኖ) are two and not unique, so MEDIUM.
No disagreement found; no action.

## 13. ካህናቲሆሙ — 1M 28:38 (1 token) — SETTLED (tail-adopted)

**Live gloss: "their priests"** (route `kit_ruling`) — identical
to the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: parse ካህናት + ኢ + ሆሙ — ካህናት is the
Dillmann-attested plural of ካህን "priest" (n5974: "Pl. ካህናት,
sacerdos"), and -ሆሙ is the proven 3mp possessive, paralleled in
the tail dossier's reading of the verse by መሳፍንቲሆሙ "their
princes" with the same -ኢሆሙ shape. The bulk-run record's own
candidate is "their priests"; its stated gap — the -ኢ- link
vowel is not in the proven affix inventory — keeps this at
MEDIUM. The form is a recorded chain target (chainsB[498]); its
chain form ወካህናቲሆሙ already stands glossed "and their
priests", so no cascade arises. No disagreement found; no
action.

## 14. ካሉ — 1M 27:1 (1 token) — SETTLED (tail-adopted)

**Live gloss: "his word"** (route `kit_ruling`) — identical to
the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: the creation account — "እስመ ቀዳሚ ካሉ
ለእግዚአብሔር ይቤ ለይኩን ብርሃን — for the first **word** of God: he
said, Let there be light" (1M 27:1; Gen. 1:3). ካሉ = ቃል (n3542:
"vox, verbum") + the 3ms possessive -ኡ, in the same ካ-for-ቃ
spelling as ካልየ/ካል in this batch's tail dossier set; a divine
utterance is the only fit for the ቀዳሚ slot before ይቤ. No
same-verse doublet and the bulk-run one-edit list is non-unique,
so MEDIUM. No disagreement found; no action. (Its verse-mates
ወአፅንዓ ×2 are flag 6.)

## 15. ካል — 3M 1:17 (1 token) — SETTLED (tail-adopted)

**Live gloss: "word"** (route `kit_ruling`) — identical to the
tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: "አብሐኒ አሐተ ካል አንብብ በቅድሜከ — grant me
that **one word** I may speak before you" (3M 1:17), where አንብብ
"I will speak" requires a "word" object. ካል is the ካ-spelling
of ቃል "vox, verbum, word" (n3542), the same spelling fold
doublet-proven for this stem at 1M 30:1 (ካልየ beside ቃልየ, tail
batch 14) — but no doublet occurs in this verse itself and the
bulk-run one-edit list is non-unique (~55 targets), so MEDIUM.
The form is a recorded chain target (chainsB[389]); its chain
form ካልየ already stands glossed "my word" (route `pace_high`),
so no cascade arises. No disagreement found; no action. (Its
verse-mates ወይደዩኒ and ተማእከኒ are open questions (b) and (c).)

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / state |
|---|---|---|---|---|
| 1 | እጠበቦሙ | 3M 2:2 | "I deceive them cunningly" | SETTLED — tail-adopted HIGH (ጠበበ paradigm attested at nn8894/8896, incl. suffixed ተጠበቦሙ Jud. 5:11; 1sg prefix + 3mpl suffix) |
| 2 | እፍዚአብሔር | 1M 15:16 | "God (the Lord)" | SETTLED — tail-adopted MEDIUM (one fidel from እግዚአብሔር n8605; four orthographic one-edit targets, so Route F HIGH does not fire) |
| 3 | ኦሁ | 2M 6:7 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no proven parse: ሁ is suffix or interrogative particle only, nn3/4; 30+ non-unique one-edit targets — missing evidence: a lexicon attestation or a proven parse) |
| 4 | ኦነገሥት | 1M 24:2 | "O kings" | SETTLED — tail-adopted HIGH (vocative ኦ n5374 + ነገሥት "kings") |
| 5 | ኦአይሁዳዊ | 2M 14:22 | "O Jew (Judaean)" | SETTLED — tail-adopted HIGH (vocative ኦ n5374 + headword አይሁዳዊ n7745; -አዊ series in the same clause) |
| 6 | ኦዓብዳን | 2M 21:7 | HOLD — no recommendation | Tail-adopted UNRESOLVED (vocative frame proven, stem ዓብዳን attested nowhere on hand — missing evidence: a lexicon or witness attestation of the stem) |
| 7 | ከሙነ | 1M 8:32 | "cumin" | SETTLED — tail-adopted MEDIUM (seed-list context; final-letter variant of ከሙን, not a unique one-edit target) |
| 8 | ከምቶ | 3M 9:23 | "vanity (a breath)" | SETTLED — tail-adopted MEDIUM (Ps. 144:4 parallel fixes the sense; the form's morphology is not lexicon-attested) |
| 9 | ከርን | 2M 14:34 | "trumpet" | SETTLED — tail-adopted MEDIUM (ቀርን n3338 spelling variant; blowing + resurrection context; non-unique one-edit neighbourhood) |
| 10 | ከዕወተ | 2M 9:22 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no attestation; one-edit targets ከዕበተ/ክዕወተ non-unique and unresolved in Dillmann — missing evidence: a lexicon attestation of the form or stem; a draft lead toward ከዐወ is recorded in the item, not banked) |
| 11 | ኩነነ | 1M 2:25 | "be for us" | SETTLED — tail-adopted HIGH (ኮነ n6290 presents imperative ኩን + dative suffix use; cascade to ይኩነነ already fired) |
| 12 | ኪዲኖ | 1M 36:38 | "his covenant" | SETTLED — tail-adopted MEDIUM (ኪዳን n6355 + -ኦ; two non-unique one-edit targets) |
| 13 | ካህናቲሆሙ | 1M 28:38 | "their priests" | SETTLED — tail-adopted MEDIUM (ካህናት, attested plural of ካህን n5974, + -ኢሆሙ; the -ኢ- link vowel is not in the proven inventory; cascade to ወካህናቲሆሙ already fired) |
| 14 | ካሉ | 1M 27:1 | "his word" | SETTLED — tail-adopted MEDIUM (ቃል n3542 + 3ms -ኡ in the ካ-spelling; no same-verse doublet) |
| 15 | ካል | 3M 1:17 | "word" | SETTLED — tail-adopted MEDIUM (ቃል n3542 in the ካ-spelling; the doublet proof is at 1M 30:1, not in this verse; cascade to ካልየ already fired) |

Flags (for correction if Kit orders, on the batches 33–36 pattern —
replacement only, no totals change): flag 1 ይቁሙ "they stand"
(n3543), 2 tokens; flag 2 ወነፍሳተ "and the souls" (n5324), 1;
flag 3 ወዳዊትኒ "and David also" (n8121), 1; flag 4 ወያከብር "and
he honours" (n6171), 4; flag 5 ወጽንዓ "and might" (n9399), 3;
flag 6 ወአፅንዓ "and he established (it)" (n9393), 2; flag 7
ዘፈጠረኒ "who created me" (n10098), 1; flag 8 አስሐትክዎሙ "you led
them astray" (n2492, matching the ruled sibling አስሐትኮሙ), 4;
flag 9 አፍቀሮሙ "he loved them" (ፍቅረ; n9941 family), 2 —
MEDIUM top; flag 10 እመንበርየ "from my seat" (n4931), 3; flag 11
ወብየ "and by me", 1 — MEDIUM top; flag 12 በውሁዳን "with few"
(n6656), 1 — MEDIUM top. **Twelve flags, 25 tokens.** Open
questions (no counter-gloss proposed): ንመጡ (1M 2:25), ወይደዩኒ
(3M 1:17), ተማእከኒ (3M 1:17, a Kit variant attachment named
plainly). Cascades: none expected — all three chain cascades
touching this batch (ይኩነነ, ወካህናቲሆሙ, ካልየ) have already
fired. Already settled: twelve of the fifteen items; the three
holds (ኦሁ, ኦዓብዳን, ከዕወተ) are the tail's UNRESOLVED verdicts,
adopted.

---
RULED by Kit 2026-12-19 02:54 PT: "Proceed with batch 54 as recommended and correct the flagged errors" — 12 corrections approved; no new glosses; holds ኦሁ, ኦዓብዳን, ከዕወተ stay open. Apply is combined with batches 50-57 into one transaction. Note: ወጽንዓ overlaps batches 50 and 57 (same correction n9399-family, apply once).
