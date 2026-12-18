# Batch 40 pre-check dossiers — 2026-12-18

The next five front-list bulk-run MEDIUM forms after batch 39, in list
order. Research only — nothing here is a ruling and nothing has been
written to the gloss layer. Batch 40 is indices 170–174 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); batch 39 (indices 165–169) was ruled and its apply has
committed — verified in this pass from
`~/workspace/meqabyan-gloss-work/apply_batch39.log`
(`COMMITTED pre=(4779, 13690) post=(4784, 13695) fk=176042
quick_check=ok`) and by a light read-only DB check (`bible_v2.db`,
`mode=ro`; totals and the five batch-40 forms only — no full FK or
quick_check re-run). **No skip was needed**: indices 170–174 are all
currently null-gloss in the layer, so the batch is those five in
order — ባቁዕ, ባዕተ, ብልዓ, ብርሰን, ብበከ — all one-token forms, all
route `unresolved` with recorded target NULL. Live glossed totals
verified in this pass, read 2026-12-18 ~09:36 PT: **4,784 forms /
13,695 tokens** (null-gloss residue 4,492 forms / 8,599 tokens of
9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle
without Kit. All five, plus their candidate stems (ባቍዕ, ተባዕተ,
ተባዕት, ብልዐ, ብልዕ, ብርስን, በከ, በከመ), were searched against the
recorded class lists (`recorded_classes.json` R1/R2;
`classes_parsed.json` constructs / chainsA / chainsB) as form, stem
and target. No construct and no chain form matches any of the five.
One hit, and it is the cascade: **ብልዓ is a recorded chain target**
(chainsB[438], recorded R2[326]: form ወብልዓ, 1 token, target ብልዓ).
ወብልዓ stands gloss-NULL in the layer (route `segmentation`, target
ብልዓ, at 2M 5:7), so ruling item 3 would gloss the target behind a
recorded chain and the chain would be expected to fire under the
standing cascade rule (+1 form / +1 token; see item 3 and the landing
arithmetic). The ይሰግዱ chain was re-checked: it still stands
gloss-NULL (route `segmentation`, recorded target ሰግዱ), its standing
rejection on person-marking unchanged, and nothing in this batch
touches it. No other recorded chain target is glossed by this batch.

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
spot-checked in the TEI with the grid's spelling — ባቁዕ, ባዕተ, ብልዓ,
ብርሰን in LIT1819Maccab.xml, ብበከ in
LIT5839ThirdEthioMaccabees.xml; note the TEI's line numbering for
1M 5 runs one behind the grid's, its line 14 being the grid's 5:15);
canon counts from `canon_forms.json` (`forms` subdict, 82 canon
files, 518,791 tokens). The Wikisource community draft translations
(CC BY-SA 4.0, via Amharic) are cited only as sense corroboration
where their verse alignment matches the grid's, and every citation
below was checked for alignment before use: the 1M draft covers
chapters 1–7 only (its 1:16–17 align with the grid; its 5:14 is the
grid's 5:15, its 5:13 the grid's 5:14 and its 5:15 the grid's 5:16),
so items 3 and 4 (1M 35:4, 1M 8:24) have **no draft corroboration**;
the 3M draft's 5:5–7 align with the grid. Leslau was not needed: the
one Leslau gloss in play (ብርስን, item 4) is quoted inside Dillmann's
own entry.

The batch's shape: one same-phrase parallel in the same book (item 1),
one male/female contrast behind a dropped initial letter (item 2),
one lexicon-presented construct behind a vowel step, carrying the
batch's one cascade (item 3), one seed-list noun behind a sibilant
step (item 4), and one exact-phrase parallel with a two-letter formal
gap stated (item 5). The flag haul is fourteen wrong live glosses, 36
tokens — headlined by በትእዛዝየ "in my commandment" (10 tokens) wearing
the entry for ርእስ "head", ሕሊናከ "your thought" (5 tokens) wearing the
entry for ሜጠ "to turn aside", and ርኩሳን "unclean" (4 tokens) wearing
the entry for ስፍን "quantity".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Fourteen flags, 36 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all fourteen carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 2, 3, 6, 9, 11, 12, 13),
wrong-entry attachments on segmentation/fold briefs (flags 1, 4, 5,
7, 8, 10, 14), and a same-spelling neighbour entry (flag 6's
parchment).

1. **ርኩሳን (4 tokens: 1M 3:7; 1M 3:13; 1M 5:15, item 1's verse;
   2M 6:11) — "unclean" wearing the entry for ስፍን "quantity".** Its
   live gloss (route `segmentation`, target ርኩሳነ, entry n3140) is
   the text of **ስፍን** (n3140: "subst., proprie quantitas, numerus,
   copia…"). The form is the plural of **ርኩስ** (n2258: "part.…
   immundus, impurus, profanus"), 20× canon, and all four corpus
   occurrences read "unclean gods": "ኢንሠውዕ ወኢንሰግድ ለአማላክት ርኩሳን
   እለ አልቦሙ ልብ ወአእምሮ — we will not sacrifice or bow to **unclean**
   gods, who have no heart or mind" (1M 3:7); the same refusal at
   3:13 and 2M 6:11; "ትትሜካህ በአማልክቲከ ርኩሳን — you boast in your
   **unclean** gods" (1M 5:15). No quantity stands in any of the
   four clauses. Counter-gloss available: **"unclean" (n2258)**.
   Removed gloss begins: "subst., proprie quantitas, numerus,
   copia ut videtur…".
2. **ሰማያተ (1 token: 1M 5:16, item 1's neighbouring verse) — "the
   heavens" wearing the entry for አጽነነ "to incline".** Its live
   gloss (route `dillmann_body`, entry n9386) is the text of
   **አጽነነ** (n9386: "II,1 trans.: inclinare deorsum, demittere") —
   and that entry's own citation contains our form: "አጽኒኖ፡ ሰማያተ፡
   ወረደ፡ — bowing **the heavens**, he came down". The form is the
   plural presented in the entry for **ሰማይ** (n2564: "subst.… Pl.
   ሰማያት፡ coelum"), 16× canon: "እግዚአብሔር ሰማያተ ገብረ ወምድረ ሣረረ —
   God made **the heavens** and founded the earth". No inclining
   stands in the clause. Counter-gloss available: **"the heavens"
   (n2564)**. Removed gloss begins: "II,1 trans.: inclinare
   deorsum, demittere: አጽነነ፡ ርእሶ፡ Joh. 19,30…".
3. **ያከብሮሙ (1 token: 1M 1:17, item 2's neighbouring verse) — "he
   honors them" wearing the entry for አሥበጠ "to give a feast".** Its
   live gloss (route `dillmann_body`, target አሥበጠ, entry n1848) is
   the text of **አሥበጠ** (n1848: "II,1 (coctum) cibum apponere,
   coena excipere") — our exact string inside that entry's citation
   ("…ወያሠብጦሙ፡ ለዕሙፃን፡ ወያከብሮሙ፡ ለጻድቃን፡ Phlx. 3"). The form is
   the II,1 of **አክበረ** (n6172: "II,1 magni aestimare, honorare")
   with the 3mpl suffix: "ወፈድፋደ ያከብሮሙ ወይሠውዕ ሎሙ ሠርክ ወነግሃ —
   and exceedingly **he honors them** and sacrifices to them evening
   and morning". No feast stands in the clause. Counter-gloss
   available: **"he honors them" (n6172) — MEDIUM, top of band**
   (the lexeme is a headword and the clause fixes person and sense;
   the exact string is canon 0×). Removed gloss begins: "II,1
   (coctum) cibum apponere, coena excipere, c. Acc. pers. Luc.
   11,6…".
4. **ወነግሃ (2 tokens: 1M 1:17, item 2's neighbouring verse; 2M 3:17)
   — "and morning" wearing the entry for ጌሰም "tomorrow".** Its live
   gloss (route `dillmann_body`, target ጌሰም, entry n8643) is the
   text of **ጌሰም** (n8643: "subst.… dies posterus, crastinus"). The
   form is ወ + **ነግህ** (n5182: "subst. prima lux, diluculum… ነግሀ፡
   mane, bene mane" — the -a form is presented in the entry), and
   both occurrences stand in the evening/morning pair: "ወይሠውዕ ሎሙ
   ሠርክ ወነግሃ — he sacrifices to them evening **and morning**"
   (1M 1:17); "የሐትቶሙ ሠርከ ወነግሃ ኵሎ ትእዛዘ እግዚአብሔር — they
   examine them evening **and morning** in all the commandment of
   God" (2M 3:17). No tomorrow stands in either clause.
   Counter-gloss available: **"and morning" (n5182)**. Removed gloss
   begins: "vel ጌሠም፡ subst., m. et fem.… dies posterus,
   crastinus: ለጌሰም፡ Ex. 8,6…".
5. **በትእዛዝየ (10 tokens: 1M 12:14; 1M 12:43; 1M 29:7; 1M 31:1;
   1M 35:3, item 3's neighbouring verse; 1M 36:9; 1M 36:10 ×2;
   2M 8:20; 3M 1:16) — "in my commandment" wearing the entry for ርእስ
   "head".** Its live gloss (route `dillmann_body`, entry n2230) is
   the text of **ርእስ** (n2230: "subst.… caput corporis hominum et
   animalium"). The form is በ + **ትእዛዝ** (n5845: "subst.… praeceptum,
   mandatum, edictum") with the 1sg suffix, the exact string 15×
   canon, and all ten occurrences read "in my commandment": "ለእመ
   ኢሖርክሙ በትእዛዝየ ወኢዓቀብክሙ ቃልየ — if you do not walk **in my
   commandment** and keep my word" (1M 35:3); "ሑሩ በትእዛዝየ — walk
   **in my commandment**" (1M 29:7); the remaining eight are the
   same walk/keep construction. No head stands in any of the ten
   clauses. Counter-gloss available: **"in my commandment"
   (n5845)**. Removed gloss begins: "subst. [רוֹשׁ… amh. ራስ፡] m.…
   caput corporis hominum et animalium Matth. 5,36…".
6. **ብርሃና (1 token: 1M 8:23, item 4's neighbouring verse) — "her
   light" wearing the entry for ብርሃና "parchment".** Its live gloss
   (route `dillmann_headword`, entry n3871) is the text of the
   same-spelled **ብርሃና** (n3871: "subst., ut videtur amh. charta
   pergamena, membrana"). The clause is the Isaiah 60 frame: "ፀሐይ
   ዘኢየዓርብ ወማሕቶተ ዘኢይጠፍዕ ለሊሁ እግዚአብሔር ብርሃና — a sun that does
   not set and a lamp that does not go out; God himself is **her
   light**" — **ብርሃን** (n3865: "subst.… lux, lumen") with the 3fs
   suffix, the exact string 3× canon. No parchment stands in the
   clause. Counter-gloss available: **"her light" (n3865)**.
   Removed gloss begins: "subst., ut videtur amh. charta pergamena,
   membrana, Lud. ex Epist. Greg. sui…".
7. **ወማሕቶተ (1 token: 1M 8:23, item 4's neighbouring verse) — "and
   a lamp" wearing the entry for መጸዋዕት, a funeral instrument.** Its
   live gloss (route `fold_canon`, target ወማኅቶተ, entry n9477) is
   the text of **መጸዋዕት** (n9477: "subst.… nomen instrumenti musici,
   quod in funeribus adhibetur"). The form is ወ + **ማኅቶት** (n4592:
   "subst.… lucerna, lampas, λύχνος") in its -e form, the exact
   string canon 0× but the stem 19× canon as ማኅቶት: "ፀሐይ ዘኢየዓርብ
   ወማሕቶተ ዘኢይጠፍዕ — a sun that does not set **and a lamp** that
   does not go out". No funeral instrument stands in the clause.
   Counter-gloss available: **"and a lamp" (n4592) — MEDIUM, top of
   band** (the lexeme is a headword and the sun/lamp parallel fixes
   the sense; the exact string is canon 0× and the ሕ/ኅ step is
   stated). Removed gloss begins: "etiam መጻዋዕት፡ et መጸዋውዕት፡
   subst., sine dubio Pl.… nomen instrumenti musici…".
8. **ወተሐዩ (1 token: 1M 8:24, item 4's verse) — "and you live"
   wearing the entry for ረቀየ "to enchant".** Its live gloss (route
   `dillmann_body`, entry n2143) is the text of **ረቀየ** (n2143:
   "I,1… incantare, fascinare"). The form is ወ + the 2ms imperfect
   of **ሐይወ** (n940: "I,1… Imperf. የሐዩ፡… vivere"), the exact
   string 12× canon: "እምሰሲትከ ዘትዘርዕ ወተሐዩ ቦቱ — from your food
   which you sow **and live** by it". No enchantment stands in the
   clause. Counter-gloss available: **"and you live" (n940)**.
   Removed gloss begins: "I,1 Subj. ይርቂ፡ et ይርቀይ፡, et ረቀየ፡ I,2…
   incantare, fascinare…".
9. **ሰገም (1 token: 1M 8:24, item 4's verse) — "barley" wearing a
   brief "to shut, close".** Its live gloss (route `segmentation`,
   no entry) is the brief "to shut, close". The form is **ሰገም**
   (n3063: "et ስገም፡ subst.… hordeum Ex. 9,31; Lev. 27,16… Deut.
   8,8… Joh. 6,9"), 10× canon, standing in item 4's seed list:
   "ኅጠተ ሥርናይ ወእመሂ ኅጠተ ሰገም ወእመሂ ኅጠተ ብርሰን — a grain of wheat,
   or a grain of **barley**, or a grain of lentil". No shutting
   stands in the clause. Counter-gloss available: **"barley"
   (n3063)**. Removed gloss: the whole "to shut, close" brief.
10. **ኢሞተት (3 tokens: 1M 8:24, item 4's verse; 1M 8:27; 2M 17:1)
    — "it does not die" wearing the entry for ተቀጥቀጠ "to be
    broken".** Its live gloss (route `dillmann_body`, entry n3652)
    is the text of **ተቀጥቀጠ** (n3652: "III,1 rumpi, disrumpi") — and
    that entry's own citation contains our form: "ኢሞተት፡ ባሕቱ፡
    ተቀጥቀጠት፡ ወተመንደበት፡ Jsp. p. 436" ("she did not **die**, but
    was broken and afflicted"). The form is ኢ + the 3fs perfect of
    **ሞተ** (n1472: "I,1… mori"), the exact string 2× canon, and all
    three occurrences are the seed saying: "ለእመ ኢሞተት አልቦ ዘየሐዩ —
    if it **does not die**, there is none who lives" (1M 8:24);
    "ለእመ ኢሞተት ኢትክል ሐይወ — if it **does not die**, it cannot live"
    (1M 8:27); "ኅጠተ ሥርናይኒ ለእመ ኢሞተት ኢትበቍል… እስመ ለእመ ሞተት ኅጠተ
    ሥርናይ — a grain of wheat, if it **does not die**, does not
    sprout… for if the grain of wheat **dies**…" (2M 17:1, where the
    positive ሞተት stands in the same verse). No breaking stands in
    any of the three clauses. Counter-gloss available: **"it does
    not die" (n1472)**. Removed gloss begins: "III,1 rumpi,
    disrumpi: መሥገርት፡ ተቀጥቀጠት፡ Ps. 123,7…".
11. **ዘየሐዩ (2 tokens: 1M 7:26; 1M 8:24, item 4's verse) — "who
    lives / by which he lives" wearing the entry for the relative
    pronoun ዘ.** Its live gloss (route `dillmann_body`, entry n7441)
    is the text of **ዘ** (n7441: "pron. rel. et conj. rel.… qui,
    quae, quod"). The form is ዘ + the imperfect of **ሐይወ** (n940:
    "Imperf. የሐዩ፡… vivere" — the exact imperfect is presented in
    the entry), the exact string 7× canon: "ለእመ ኢሞተት አልቦ ዘየሐዩ —
    if it does not die, there is none **who lives**" (1M 8:24);
    "አኮ በኅብስተ ክመ ዘየሐዩ ሰብእ — not by bread alone does man
    **live**" (1M 7:26, the Deuteronomy 8:3 saying). The pronoun
    entry alone does not carry the clause. Counter-gloss available:
    **"who lives" (n940)**. Removed gloss begins: "pron. rel. et
    conj. rel. (gramm. § 147; gramm. § 169,5)…".
12. **ዘትሬኢ (1 token: 1M 8:25, item 4's neighbouring verse) —
    "which you see" wearing the entry for ነግሠ "to reign".** Its
    live gloss (route `dillmann_body`, entry n5187) is the text of
    **ነግሠ** (n5187: "I,1… regnare, regem vel reginam esse") — our
    exact string inside that entry's citation ("ወይነግሥ፡ ብሔር፡
    ዘትሬኢ፡ ይእዜ፡ ሙሱነ፡ 4 Esr. 3,4"). The form is ዘ + the 2ms
    imperfect of **ርእየ** (n2239: "I,1… videre"), the exact string
    10× canon: "በከመ ሥጋ ሰብእ ዘትሬኢ — like the flesh of a man
    **which you see**". No reigning stands in the clause.
    Counter-gloss available: **"which you see" (n2239)**. Removed
    gloss begins: "I,1 [נָגַשׂ…] Subj. ይንግሥ፡… regnare, regem vel
    reginam esse…".
13. **ሕሊናከ (5 tokens: 1M 7:13; 1M 7:19; 1M 10:3; 3M 5:6, item 5's
    verse; 3M 10:9) — "your thought" wearing the entry for ሜጠ "to
    turn aside".** Its live gloss (route `dillmann_body`, entry
    n1574) is the text of **ሜጠ** (n1574: "I,1… vertere, avertere") —
    and that entry's own citation contains our form: "ሜጣከ፡ አንስት፡
    ሕሊናከ፡ Sir. 47,19" ("women turned aside **your thought**"). The
    form is **ኅሊና** (n4428: "subst.… cogitatio, meditatio; mens,
    intellectus") with the 2ms suffix, ours writing ሕ for ኅ, the
    exact string 2× canon, and all five occurrences read "your
    thought": "ወበከመ እከየ ሕሊናከ — and as the evil of **your
    thought**" (3M 5:6); "ታሌዕል ሕሊናከ — you lift up **your
    thought**" (1M 7:19); the remaining three are the same
    construction. No turning aside stands in the form.
    Counter-gloss available: **"your thought" (n4428)**. Removed
    gloss begins: "I,1 [مَاطَ…] Subj. ይሚጥ፡ vertere (circumagere,
    flectere) Hen. 18,4…".
14. **ኢትፈርሆ (2 tokens: 1M 7:5; 3M 5:6, item 5's verse) — "you do
    not fear him" wearing the entry for ብጹዕ "blessed".** Its live
    gloss (route `segmentation`, target ትፈርሆ, entry n4206) is the
    text of **ብጹዕ** (n4206: "part. votus… felix, fortunatus,
    beatus") — and that entry's own citation contains the stem:
    "ብፅዕት፡ ነፍስ፡ እንተ፡ ትፈርሆ፡ ለእግዚአብሔር፡ Sir. 31,17" ("blessed
    the soul that **fears** the Lord"). The form is ኢ + the 2ms
    imperfect of **ፈርሀ** (n9884: "I,1… Subj. ይፍራህ፡ timere,
    metuere") with the 3ms suffix, the exact string canon 0×: "ወበከመ
    ኢትፈርሆ ለእግዚአብሔር — and as **you do not fear** the Lord"
    (3M 5:6); "ለምንት ኢትፈርሆ ለእግዚአብሔር አምላክከ — why **do you not
    fear** the Lord your God" (1M 7:5). No blessedness stands in
    either clause. Counter-gloss available: **"you do not fear him"
    (n9884) — MEDIUM, top of band** (the lexeme is a headword and
    both clauses fix person and sense; the exact string is canon
    0×). Removed gloss begins: "part. votus: ኵሉ፡ ዘብጹዕ፡ ዘበጽዑ፡
    መሃይምናን… felix, fortunatus, beatus…".

Adjacency notes (verse-mates and near forms, not flags):
**ባቍዕ** (5 tokens, glossed with its own entry n3970 — item 1's
standard spelling, at 1M 1:10, 1M 1:17, 1M 6:20, 2M 15:1, 3M 2:14);
**ተባዕተ** (1 token at 1M 28:8, glossed "male of", route
`dillmann_body` — item 2's full form) and **ወ2በአምሳለ** (1M 1:16,
gloss NULL, route `kit_ruling_variant` — the "and two in the likeness"
mate, its numeral written into the word); **ዓፄ** (1M 35:4, gloss
NULL, route `dillmann_body_ambiguous` — item 3's verse-mate, read
below as ዕፄ "worm" behind a ዓ/ዕ step, itself awaiting the walk);
**ወብልዓ** (1 token at 2M 5:7, gloss NULL — item 3's recorded chain
form, the cascade candidate); **ኅጠተ** (6 tokens, gloss NULL — item
4's "grain of", three times in the verse); **ትትፈደይ** (5 tokens,
gloss NULL — item 5's "you will be repaid" verb, at 1M 36:5, 2M 14:16,
3M 5:6, 3M 5:7, 3M 10:11); **እደዊከ** and **ምግባሪከ** (3M 5:6, gloss
NULL — item 5's "your hands" and "your work").

**Open questions, not flags.** (a) **አነጻሁ** (1M 8:25, item 4's
neighbouring verse): "ይትባላዕ ሥጋሁ በሐመድ ምስለ አነጻሁ — his flesh is
consumed in the dust with his አነጻሁ". Its live gloss (route
`segmentation`, target ነጻ, entry n5271) is the text of **ነጻ** "to be
pure" — almost certainly the wrong lexeme, but no counter-reading
could be verified in this pass: the exact string is canon 0×, no
Dillmann headword or body hit stands for it, and the plausible
neighbours (አዕጽምቲሁ "his bones", 7× canon, which the sense wants;
አንጻር "opposite", n5287) are each more than a one-letter step away.
Because no counter-gloss can be verified, the form is named here as
an open question rather than a flag; it is NOT settled by any ruling
in this batch, and a future ruling on it would replace that live
gloss. (b) **ፈደይ** (2 tokens: 2M 15:9; 3M 5:6, item 5's verse): both
occurrences are the second half of a split passive — "ትት ፈደይ በከመ
ምግባሪከ" (3M 5:6) and "በዘይት ፈደይ ኵሉ" (2M 15:9) — "you/he will be
repaid", while its live gloss (route `dillmann_body`, target ህየንተ)
is the brief "he paid". The lexeme is right and the voice/person is
wrong, but the form as it stands is a fragment of a split verb, so
no standalone counter-gloss is proposed here; named for awareness,
not as a flag.

---

## 1. ባቁዕ — 1M 5:15 (1 token)

**Recommendation: "benefit" — MEDIUM, top of band.** Target ባቍዕ,
entry 3970.

The verse: "ኦ ንጉሥ ጺሩጻይዳን ለምንት ትትሜካህ በአማልክቲከ ርኩሳን
ዘአልቦሙ ባቁዕ — O king Tseerutsaydan, why do you boast in your unclean
gods, who have no **benefit**". The same phrase stands twice earlier
in the book with the standard spelling: "ይትአመን በጣዖቱ ዘአልቦ ባቍዕ —
he trusts in his idol, which has no **benefit**" (1M 1:10) and
"ወይትሜካህ በእሙንቱ አማልክቲሁ በዘአልቦሙ ባቍዕ — and he boasts in those
his gods, in that they have no **benefit**" (1M 1:17, the very next
verse after item 2). **ባቍዕ** (n3970: "part. (passim በቍዕ፡
exscriptum)… utilis, fructuosus, frugi… Nonnumquam subst.… አልባቲ፡
ባቍዐ፡ Hebr. 7,18; etiam irritus") stands glossed in this layer at
its five corpus tokens with its own entry; its noun sibling **በቍዕ**
(n3972: "subst. usus, utilitas: … ዘአልቦ፡ በቍዕ፡ inutilis, vanus")
presents the exact "who has no benefit" construction. The draft
(aligned here at its 5:14, one behind the grid) renders our clause
"why do you boast in your defiled idols who have no benefit?".
Stated limit: the exact string ባቁዕ is canon 0× (and ባቍዕ itself is
canon 0× in the local canon copy, though it stands 5× in this
corpus) — the ruling does the ቁ/ቍ step, and the same-phrase
parallels at 1:10 and 1:17 are what carry it to the top of MEDIUM;
it is not a same-verse doublet, so HIGH is not claimed. The other
one-edit candidates offer no sense here (ባቊዕ, ብቁዕ "useful" n3971 —
a near-synonym but not the phrase's word — ንቁዕ "split" n4891, ባዕ
"span" n4067).

## 2. ባዕተ — 1M 1:16 (1 token)

**Recommendation: "males" — MEDIUM.** Target ተባዕተ, entry 4301.

The verse: "ውእቱሰ ጺሩጻይዳን ዕቡይ ውእቱ ወቦቱ አማልክት በአምሳሌተ ባዕተ
ወ2በአምሳለ አንስት — that Tseerutsaydan was arrogant, and he had gods
in the likeness of **males**, and two in the likeness of women". The
male/female contrast fixes the slot: **ተባዕት** (n4301: "(forma fem.
pro neutro: ein männliches, opp. አንስት፡), subst. et adj.… mas,
masculus, de hominibus: Gen. 1,27… ወለደት፡ ተባዕተ፡ Jes. 66,7") is
presented in its entry in the -e form ተባዕተ, which is 37× canon and
stands glossed "male of" in this layer at its one corpus token
(1M 28:8, "ተባዕተ ወቦ እምኔሆሙ ኄራን ወእኩያን — **males**, and there were
among them good and evil"). The draft (aligned at 1:16) renders our
clause "He had fifty idols worked in a males pattern and twenty
worked in a females pattern" — its numbers expand the grid's % and 2,
but the males/females reading is the draft's own. Stated limit: the
exact string ባዕተ is canon 0× and has no Dillmann headword or body
hit — the ruling restores a dropped initial ተ, a one-letter deletion
step, which is why this grades MEDIUM and not higher. The other
one-edit candidates offer no sense in the contrast (ባዕል "rich"
n4074, ባዕድ "other" n4091, ሰባዕተ "seven", ባዕ "span" n4067).

## 3. ብልዓ — 1M 35:4 (1 token)

**Recommendation: "eaten" — MEDIUM, top of band.** Target ብላዕ,
entry 3800.

The verse: "ወአነሂ አመጽእ ላዕሌክሙ መቅሠፍተ ወመንሡተ ወሕማመ ወተኃልቁ ከመ
ብልዓ ዓፄ ወቍንቍኒ ወአይትረከብ ዓሠርክሙ በውስተ አድዋሌክሙ — and I will
bring upon you punishment and affliction and sickness, and you will
be consumed like what is **eaten** by worm and moth, and your straw
will not be found in your dwellings". **ብላዕ** (n3800: "subst., st.
c. ብላዐ፡ et ብልዐ፡, res comesta: ብላዐ፡ (v. ብልዐ፡) አርዌ፡ θηριάλωτον
a feris discerptum… Gen. 31,39; Lev. 5,2… ብላዐ፡ (vel ብልዐ፡)
ቍንቍኔ፡ tineis vel blattis corrosum Job 27,18; Jes. 51,8; ብልዐ፡
ፃፄ፡ Nah. 1,10") presents its construct forms in the entry itself —
ብላዐ and ብልዐ — and its own citations are this verse's exact
collocation: the moth-eaten thing (Job 27:18; Isa 51:8, where
**ቍንቍኔ** n3483 likewise cites "ከመ፡ ብላዐ፡ ቍንቍኔ፡ Jes. 51,8").
Ours writes ዓ for the construct's ዐ. The verse-mate ዓፄ is read as
**ዕፄ** (n7428: "subst.… vermis, vermiculus… tinea") behind its own
ዓ/ዕ step — the same step, in the same phrase — but ዓፄ itself is
gloss-NULL and is not settled by this ruling (adjacency note above).
The cascade: ruling ብልዓ glosses the recorded chain target behind
**ወብልዓ** (2M 5:7, "ወኢይበልዑ ኵሎ ማውታ ወደመ ወብልዓ አርዌ ወብትከ — and
they do not eat any carcass or blood, or what a beast has **torn**,
or a corpse" — Dillmann's own first citation for the construct,
ብላዐ አርዌ θηριάλωτον), so the chain is expected to fire under the
standing cascade rule. Stated limits: the exact string ብልዓ is canon
0× (the presented construct ብልዐ is 1× canon, ብላዕ 24×); the 1M draft
ends at chapter 7, so there is no draft corroboration for 35:4; and
the reading of the verse-mate ዓፄ as ዕፄ is inference, stated as
such, though the moth half of the phrase (ወቍንቍኒ, glossed "and
moth / woodworm" in the layer) stands on its own.

## 4. ብርሰን — 1M 8:24 (1 token)

**Recommendation: "lentil" — MEDIUM, top of band.** Target ብርስን,
entry 3881.

The verse is the seed saying: "ወካእበ አመጽእ ለከ አሐተ አምሳለ እምሰሲትከ
ዘትዘርዕ ወተሐዩ ቦቱ እንተ እመሂ ኅጠተ ሥርናይ ወእመሂ ኅጠተ ሰገም ወእመሂ ኅጠተ
ብርሰን — and again I bring you one likeness from your food which you
sow and live by, whether a grain of wheat, or a grain of barley, or
a grain of **lentil**". **ብርስን** (n3881: "subst., coll. et sing.…
lens, lentes: Gen. 25,34; Kuf. 24; 2 Reg. 17,28; 2 Reg. 23,11;
Hez. 4,9") is 5× canon; ours writes ሰ for ስ, a sibilant step, in a
list whose other two members are the corpus's ordinary wheat
(ሥርናይ, n1941 "triticum") and barley (ሰገም, flag 9 above). The
entry's Leslau tail ("pisum, cicer, lens, pois, pois chiche,
lentille") is stated for completeness; the single rendering follows
Dillmann's headword sense. Stated limits: the exact string ብርሰን is
canon 0× and has no Dillmann headword or body hit; the 1M draft ends
at chapter 7, so there is no draft corroboration for 8:24. The other
one-edit candidates offer no sense in a seed list (ብርሃን "light"
n3865, 151× canon; ብርሀን, 1× canon).

## 5. ብበከ — 3M 5:6 (1 token)

**Recommendation: "according to" — MEDIUM.** Target በከመ, entry 6045.
The hold is the named alternative.

The verse: "ወለእመ አብዛኅኮ ለእከይ አሊ ለከ እስመ ትትፈደይ ብበከ ግብረ
እደዊከ ወበከመ እከየ ሕሊናከ ወበከመ ትፀውጎ ለእኁከ ወበከመ ኢትፈርሆ
ለእግዚአብሔር ትት ፈደይ በከመ ምግባሪከ — and if you multiply evil, woe to
you, for you will be repaid **according to** the work of your hands,
and as the evil of your thought, and as you wrong your brother, and
as you do not fear God, you will be repaid according to your work".
The exact phrase stands elsewhere with the standard spelling:
"አሜሃ ትትፈደይ በከመ ግብረ እደዊከ — then you will be repaid **according
to** the work of your hands" (1M 36:5), and the verse itself closes
with the same construction twice (ወበከመ … ትት ፈደይ በከመ ምግባሪከ), as
does the next verse (3M 5:7, "ትትፈደይ በከመ ምግባሪከ"). **በከመ** is
1,274× canon (entry n6045, ከመ). The draft (aligned at 3M 5:6)
renders our clause "you will receive hardship according to the work
of your hands and the evil of your reasoning". Stated limits,
plainly: no lexeme ብበከ exists in Dillmann or canon (exact string
canon 0×, no headword or body hit); the bulk run's one-edit list
(ሰበከ "preach" n2730, በከ "in vain" n4043, ብሩከ, ብርከ, ወበከ…) contains
no viable reading; and the formal step from ብበከ to በከመ is **two
differences** (an extra initial ብ and a missing final መ), not one —
the recommendation rests on the exact-phrase parallel at 1M 36:5,
the verse's own repeated construction, and the draft, which is
context-grade evidence. If Kit prefers the batch-38 discipline for
two-step forms, the form holds with በጎድ, unglossed, until a witness
reads it plainly.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ባቁዕ | 1M 5:15 | "benefit" | MEDIUM, top (the same phrase ዘአልቦሙ ባቍዕ at 1M 1:17 and ዘአልቦ ባቍዕ at 1:10; ባቍዕ n3970 "utilis", glossed in this layer at 5 tokens, and በቍዕ n3972 presents ዘአልቦ በቍዕ "inutilis"; the draft renders "idols who have no benefit"; stated: ours writes ቁ for ቍ and the exact string is attested nowhere) |
| 2 | ባዕተ | 1M 1:16 | "males" | MEDIUM (ተባዕት n4301 "mas, masculus, opp. አንስት", its -e form ተባዕተ presented in the entry, 37× canon and glossed "male of" in this layer; the male/female contrast in the verse and the draft's "males pattern… females pattern"; stated: the ruling restores a dropped initial ተ and the exact string is attested nowhere) |
| 3 | ብልዓ | 1M 35:4 | "eaten" | MEDIUM, top (ብላዕ n3800 presents its constructs ብላዐ et ብልዐ and cites the moth-eaten collocation itself, Job 27:18 and Isa 51:8; ours writes ዓ for ዐ; stated: no draft corroboration — the 1M draft ends at ch. 7 — and the verse-mate ዓፄ read as ዕፄ "worm" is inference, itself unsettled; ruling this fires the recorded ወብልዓ chain) |
| 4 | ብርሰን | 1M 8:24 | "lentil" | MEDIUM, top (ብርስን n3881 "lens, lentes", 5× canon, in the wheat/barley/lentil seed list; ours writes ሰ for ስ; stated: no draft corroboration — the 1M draft ends at ch. 7 — and the exact string is attested nowhere) |
| 5 | ብበከ | 3M 5:6 | "according to" | MEDIUM (the exact phrase ትትፈደይ በከመ ግብረ እደዊከ at 1M 36:5, the verse's own repeated በከመ construction, and the draft's "according to the work of your hands"; stated: no lexeme ብበከ anywhere, and the formal step to በከመ is two differences — the hold is the named alternative) |

All five carry recommendations; none falls in a class-approved
category, so all five come to Kit case-by-case. The walk took no
skip — indices 170–174 were all unsettled — so the batch is those
five indices in order. Landing-base arithmetic (verified live
above): if all five settle as recommended, **five** rows change from
null for **+5 forms / +5 tokens**, and the recorded chain behind
item 3 (ወብልዓ, 1 token) is expected to fire under the standing
cascade rule for a further **+1 form / +1 token**. From the current
live base that is **4,784 → 4,789 forms, 13,695 → 13,700 tokens**
without the cascade, or **4,784 → 4,790 forms, 13,695 → 13,701
tokens** with it. The live-error flags at the head of this file —
ርኩሳን (4 tokens), ሰማያተ (1), ያከብሮሙ (1), ወነግሃ (2), በትእዛዝየ (10),
ብርሃና (1), ወማሕቶተ (1), ወተሐዩ (1), ሰገም (1), ኢሞተት (3), ዘየሐዩ (2),
ዘትሬኢ (1), ሕሊናከ (5), ኢትፈርሆ (2); **fourteen flags, 36 tokens in
all** — are replacement-only and change no totals. Eleven of the flag
counter-glosses carry HIGH-grade evidence (ርኩሳን n2258, ሰማያተ n2564,
ወነግሃ n5182, በትእዛዝየ n5845, ብርሃና n3865, ወተሐዩ n940, ሰገም n3063,
ኢሞተት n1472, ዘየሐዩ n940, ዘትሬኢ n2239, ሕሊናከ n4428 — each form
stands in the wrong entry's own citation, is presented in the right
entry, or is the right entry's headword in a proven affix form);
ያከብሮሙ (n6172), ወማሕቶተ (n4592) and ኢትፈርሆ (n9884) are graded
MEDIUM, top of band, and are labeled as such in their entries. The
cascade check found exactly one candidate, ወብልዓ behind item 3, and
the ይሰግዱ chain stands rejected and untouched. Adjacency items ride
with the batch for Kit's awareness, none of them settled by any
ruling here: ባቍዕ, item 1's standard spelling; ተባዕተ and ወ2በአምሳለ,
item 2's full form and numeral mate; ዓፄ and ወብልዓ, item 3's
verse-mate and chain form; ኅጠተ, item 4's "grain of"; ትትፈደይ,
እደዊከ and ምግባሪከ, item 5's verb and suffix forms; and the two open
questions stated above the items, አነጻሁ and ፈደይ.
