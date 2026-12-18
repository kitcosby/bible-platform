# Batch 37 pre-check dossiers — 2026-12-17

The next five front-list bulk-run MEDIUM forms after batch 36, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 37 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 155 (batch 36, indices
150–154 — በም, በርቀ, በርኩ, በቍላ, በትእዛኡ — was presented 2026-12-17 and is
awaiting Kit's ruling; all five verified in this pass as still gloss-NULL,
route `unresolved`, recorded target NULL), checking every candidate against
the live layer read-only (`bible_v2.db`, `mode=ro`). **No skip was needed**:
indices 155–159 are all currently null-gloss in the layer, so the batch is
those five in order — በትዕ, በአዕዖዳተ, በእሰት, በከቱ, በካልከ — all one-token
forms, all route `unresolved` with recorded target NULL and the residue
evidence "pass residue: no attestation survived the passes". (The batch-28
lesson is applied throughout: a row's state is reported as gloss-null vs
glossed exactly, never inferred from its route.) The standing holds ለሌሎሙ,
ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list
and were not passed — though ሉብኦ stands in item 5's neighbouring verse
(2M 14:23, adjacency below); neither of the two unruled split pairs
(ይገ + ብር at 2M 8:18, ጠሮሙ at 2M 3:8) is in this stretch either. Live
glossed totals verified before the walk: **4,387 forms / 13,298 tokens**
(null-gloss residue 4,889 forms / 8,996 tokens of 9,276 forms / 22,294 tokens
in all; the FK baseline is the standing 176,042, not re-run in this
read-only pass). The base has moved since batch 36's pre-check (4,343 /
13,254) by the tail pace work recorded since; batch 36 itself is not in it.

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle without
Kit. All five were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs / chainsA /
chainsB) and none appears in any of them as form, stem or target; none
carries a recorded target in the layer, so no recorded-target chain can
fire for any of them, and none is a recorded construct of a glossed stem, so
the uncited-construct class cannot fire either. Item 1 is recommended below
as an artifact rejoin, but it is **not** a member of the recorded artifact
class as recorded — its row is plain `unresolved` with no recorded rejoin —
so that class cannot reach it and it comes to Kit case-by-case like the
rest. There is no hold in this batch. The cascade check is reported in its
own section below the flags: **no candidates**, for the ninth consecutive
check, with the adjacency items named there (the artifact mate ግሥት; the
same-chapter relatives በአዕፃዳተ / ወአዕፃዳተ; the null standard spellings
በእሳት, ወበከዩ and ቃልከ; and the standing holds re-verified untouched).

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
በትዕ with its mate ግሥት in LIT5839ThirdEthioMaccabees.xml, በአዕዖዳተ and
በካልከ in LIT5840SecondEthioMaccabees.xml, በእሰት and በከቱ in
LIT1819Maccab.xml — each present once, with the grid's spelling, including
item 1's divided writing); the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens), so
canon attestation counts are cited from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Books 94 and 95 (items 1, 2, 5) are rendered by the draft and
cited; book 93 (items 3, 4) is Ge'ez-only by Kit's ruling, so no draft
rendering is claimed for them.

A note on the batch's shape: one form is a single word this witness writes
in two pieces — በትዕ, the head of በትዕግሥት "in patience" (item 1), the TEI
itself carrying the division — and the other four are each one letter away
from a standard spelling the corpus or the lexicon presents in the very
collocation the verse needs: the folds of the field (item 2, Dillmann's own
Amos citation), burning with fire (item 3, the standard spelling eight
tokens strong elsewhere in this corpus), they wept together (item 4,
Dillmann's presented plural), and in your speech on Moses' seat (item 5,
the draft's "by your words"). There is no HIGH in this batch: every form's
exact string is attested nowhere (canon 0× for all five), and each analysis
carries one stated step the ruling — not a chain — must do. The flag haul is
again large — **twenty-two wrong live glosses, 48 tokens** — because these
verses are dense with citation's-other-member and wrong-entry attachments,
and three of the twenty-two are divided-writing heads wearing strangers'
entries (flags 10, 12 and 17).

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty-two flags, 48 tokens in all. Every row below was re-read from the
live DB in this pass, and every occurrence of each flagged form was checked
in the corpus; all twenty-two carry non-null glosses, so any correction Kit
orders **replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 1, 4, 6, 7, 9, 20 and 21 are citation's-other-member
matches (the flagged string occurs inside a citation quoted in the wrong
entry for a different word); flags 2, 3, 5, 8, 11, 13, 14, 15, 16, 18, 19
and 22 are wrong-entry attachments on body, fold or segmentation matches;
flags 10, 12 and 17 are divided-writing heads wearing a stranger's entry or
brief. Flag 7's row carries a Kit variant ruling on its spelling; the flag
touches only the inherited gloss text, not that ruling.

1. **ኢትፈዲ (1 token: 3M 10:23, item 1's verse) — "you shall not repay"
   wearing the entry for ኀለየ "to think".** Its live gloss (route
   `segmentation`, recorded target ትፈዲ, entry n4422) is the text of
   **ኀለየ** (n4422: "I,2 … cogitare, meditari, considerare…") — whose own
   citation runs "ኀሊ፡ እንከ፡ ዘከመ፡ **ትፈዲ**፡ ለሊከ" (Sir. 8:13), making our
   stem that entry's other member. The form is ኢ + the 2ms imperfect of
   **ፈደየ** (n10071: "I,1 … Subj. ይፍዲ፡ solvere, persolvere debitum…"
   — to pay, repay): "ወእንዘ ኢትፈዲ እኩየ ለዘገብረ ለከ እኩየ — and while you do
   **not repay** evil to the one who did evil to you", the patience
   teaching item 1 closes. No thinking is in the clause. Counter-gloss
   available: **"you shall not repay" (n10071)**. Removed gloss begins:
   "I,2 [خَالَ (جيل)] imaginatus et opinatus est, putavit] cogitare,
   meditari, considerare…".
2. **ወይሔልዩ (1 token: 3M 10:24, item 1's neighbouring verse) — "and
   they think" wearing the entry for ላዕለ "upon".** Its live gloss (route
   `canon_stem`, recorded target ይሔልዩ, entry n416) is the text of the
   preposition **ላዕለ** (n416: "praep. frequentissima … super, supra…").
   The form is ወ + the 3mpl imperfect of **ኀለየ** (n4422, flag 1's wrong
   entry, here the right lexeme): "እለ ይብሉ ወይሔልዩ ያቀብዖሙ ተስፋ ዲያብሎስ —
   those who say and **think** [this]: the Devil's hope cuts them off",
   the resurrection-deniers of 10:24. No "upon" stands in the clause.
   Counter-gloss available: **"and they think" (n4422)**. Removed gloss
   begins: "praep. frequentissima [e.q. על, ܥܰܠ, عَلَى, amh. ላይ፡]…".
3. **ትበጽሖሙ (2 tokens: 2M 21:2; 3M 10:24, item 1's neighbouring verse)
   — "it befalls them" wearing the entry for ዕልወት "catastrophe".** Its
   live gloss (route `dillmann_body`, recorded target ዕልወት, entry n6928)
   is the text of **ዕልወት** (n6928: "n. act. et subst. … conversio
   (rerum divinitus immissa), catastropha…"). The form is the 3fs
   imperfect of **በጽሐ** (n4190: "I,1 … Subj. ይብጻሕ፡ pervenire,
   advenire…") + the 3mpl object suffix, in both verses: "ወየአምሩ አመ
   ትበጽሖሙ — and they will know when it **befalls them**" (3M 10:24, the
   resurrection); "ኢየአምሩ ዕለተ ሞቶሙ አንተ ትበጽሖሙ — they do not know the
   day of their death, which **befalls them**" (2M 21:2). No catastrophe
   noun stands in either clause. Counter-gloss available: **"it befalls
   them" (n4190)**. Removed gloss begins: "n. act. et subst., fem. et m.,
   Pl. ዕልወታት፡, conversio (rerum divinitus immissa), catastropha…".
4. **ዘቤት (1 token: 2M 21:10, item 2's verse) — "of the house" wearing
   the entry for ምፍዋስ "hospital".** Its live gloss (route
   `dillmann_body`, entry n10057) is the text of **ምፍዋስ** (n10057:
   "subst. nosocomium (Heilanstalt)…") — whose own citation runs "ቦ፡ እለ፡
   መጽኡ፡ ውስተ፡ {ምፍዋስ፡} **ዘቤት፡ ክርስቲያን**", making our string that
   entry's other member. The form is ዘ + **ቤት**, the house word of the
   verse's place list: "እመሂ ዘቤት ወእመዚ ዘገዳም — whether **of the house**
   or of the desert". No hospital is in the verse. Counter-gloss
   available, with its limit stated: **"of the house" — MEDIUM** (ቤት as
   house is the corpus's ordinary word — ቢትክሙ "your house" stands
   glossed in the next verse — but the CSV's ቤት headwords on hand are
   the letter name and the measure, n3986/n3987, so no house headword is
   cited here). Removed gloss begins: "{} subst. nosocomium
   (Heilanstalt); (ei comparatur ecclesia:)…".
5. **ኢዓቀብክሙ (1 token: 2M 21:11, item 2's neighbouring verse) — "you
   did not keep" wearing a brief for ደበና "royal tent".** Its live gloss
   (route `segmentation`, recorded target ዓቀብ, entry n12771) is the brief
   text of **ደበና** (n12771: "dabanā … subst. royal tent…"). The form is
   ኢ + the 2mpl perfect of the keep/guard verb (cf. **ተዓቀበ** n7108:
   "III,3 se invicem custodire vel tueri" — to guard, keep): "እስመ
   ኢዓቀብክሙ ትእዛዛቲሁ ለእግዚአብሔር — for **you did not keep** his
   commandments", and its positive twin ዓቀቡ stands gloss-NULL in the
   next verse ("ወለእለሰ ዓቀቡ ሕጎ — but those who kept his law", 21:12).
   No royal tent is in the verse. Counter-gloss available, with its
   limit stated: **"you did not keep" — MEDIUM** (the guard root is a
   headword in its III,3, n7108, and the verse pair fixes the sense; no
   I,1 headword for ዓቀበ is in the CSV on hand). Removed gloss begins:
   "dabanā, ድበና፡ dǝbanā, ደበነ፡ dabana subst. royal tent…".
6. **እምበረከቱ (2 tokens: 1M 21:29; 2M 21:12, item 2's neighbouring
   verse) — "from his blessing" wearing the entry for አስተጸነሰ "to
   impoverish".** Its live gloss (route `dillmann_body`, entry n9378) is
   the text of **አስተጸነሰ** (n9378: "IV,2 … ad inopiam redigere, egestate
   affligere, privare…") — the entry of the neighbouring verb
   ኢያስተፂንሶሙ "he will not impoverish them", whose citation the body
   match rode in on. The form is እም + **በረከት** (n3907: "subst. …
   benedictio…") + the 3ms suffix, the exact string 4× canon, in both
   verses: "ኢያስተፂንሶሙ እምበረከቱ — he will not impoverish them **from
   his blessing**" (2M 21:12; 1M 21:29 the same clause). Counter-gloss
   available: **"from his blessing" (n3907)**. Removed gloss begins:
   "IV,2 (etiam አስተጻነሰ፡ IV,3) ad inopiam redigere, egestate
   affligere, privare…".
7. **ወይሆቦሙ (1 token: 2M 21:12, item 2's neighbouring verse) — "and he
   gives them" wearing the same impoverish entry.** Its live gloss
   (route `kit_ruling_variant`, recorded target ወይሁቦሙ, entry n9378) is
   again **አስተጸነሰ**'s text (n9378, flag 6). The form is ወ + the 3ms
   imperfect of **ወሀበ** (n6398: "I,1 … Imperf. ይሁብ፡ … dare") + the 3mpl
   suffix: "ወይሆቦሙ ኵሎ ዘሰአልዎ — and **he gives them** all that they
   asked of him". Kit's variant ruling on the spelling (ወይሁቦሙ) is not
   touched by this flag; only the inherited gloss text is wrong.
   Counter-gloss available: **"and he gives them" (n6398)**. Removed
   gloss begins as flag 6's.
8. **ወይባርክ (3 tokens: 2M 4:6; 9:10; 21:12, item 2's neighbouring
   verse) — "and he blesses" wearing a brief for ኰሰኰሰ "to prune a
   tree".** Its live gloss (route `dillmann_headword`, entry n12399) is
   the brief text of **ኰሰኰሰ** (n12399: "kʷasakʷ(kʷ)asa v. 'prune a
   tree'… ወይባርክ፡ ምሥራቃቲሃ…") — our string inside that brief's citation.
   The form is ወ + the 3ms imperfect of **ባረከ** (n3901: "I,3 genibus
   flexis laudare, celebrare…", in this corpus God's blessing of his
   people), the exact string 8× canon, in all three verses: "ወይባርክ ሎሙ
   ፍሬ ምድሮሙ — and **he blesses** for them the fruit of their land"
   (21:12); "ወይባርክ ሎሙ እንስሳሆሙ — and he blesses for them their cattle"
   (4:6); "ወይባርክ ለከ — and he blesses you" (9:10). No pruning is in any
   of the three. Counter-gloss available: **"and he blesses" (n3901)**.
   Removed gloss begins: "kʷasakʷ(kʷ)asa v. 'prune a tree' 1410…".
9. **ወትዕቢት (1 token: 1M 12:30, item 3's neighbouring verse) — "and
   pride" wearing the entry for መርዘም "dizziness".** Its live gloss
   (route `dillmann_body`, entry n2335) is the text of **መርዘም** (n2335:
   "vel መርዝም፡ subst. titubatio, vertigo, tremor…") — whose own citation
   runs "ጽርፈት፡ **ወትዕቢት**፡ ወመሐላ፡ በሐሰት", making our string that
   entry's other member. The form is ወ + **ትዕቢት** (n7165: "subst. …
   superbia, insolentia, arrogantia, fastus"), which stands glossed
   from its own headword in this layer (3 tokens), in the vice catalogue
   of 12:30: "ኵሉ ምግባረ እኩይ ወትዕቢት — every evil deed **and pride**".
   Counter-gloss available: **"and pride" (n7165)**. Removed gloss
   begins: "vel መርዝም፡ subst. titubatio, vertigo, tremor, ut videtur…".
10. **ወስስ (1 token: 1M 12:30, item 3's neighbouring verse) — head of
    ወሥሥዕት "and greed" wearing the entry for ረቂቅ "thin".** Its live
    gloss (route `dillmann_body`, recorded target ረቂቅ, entry n2140) is
    the text of **ረቂቅ** (n2140: "adj., fem. ረቃቅ፡ tenuis, subtilis, de
    vestibus…"). The form is the first piece of the divided **ወሥሥዕት**
    (ሥሥዕት n1742: "insatiabilitas ventris, aviditas ciborum… animi,
    aviditas, avaritia"), whose tail ዕት stands gloss-NULL in the same
    verse and whose whole spelling stands at 12:33 ("ወስስዕት", fold route
    to ወሥሥዕት, wearing this same መርዘም text — not flagged here, its
    route being a fold onto the right stem). The catalogue runs "ወትዕቢት
    ወትዕግልት **ወስስ ዕት** — and pride and filth **and greed**". No
    thinness is in the verse. Counter-gloss available, artifact shape:
    **"part of ወሥሥዕት, 'and greed' (split before ዕት in this witness)"
    — MEDIUM** (the lexeme is a headword, n1742, and the whole word
    stands three verses later; the head string itself is attested
    nowhere, canon 0×). Removed gloss begins: "adj., fem. ረቃቅ፡ tenuis,
    subtilis, de vestibus…".
11. **ኢትረክቢ (1 token: 1M 12:33, item 3's neighbouring verse) — "you
    will not find" wearing the entry for ሚመጠን "how much?".** Its live
    gloss (route `segmentation`, recorded target ትረክቢ, entry n1636) is
    the text of **ሚመጠን** (n1636: "i.e. መጠን፡ praefixo ሚ፡ interrogativo,
    usurpatur vice pronominis interrogativi…"). The form is ኢ + the 2fs
    imperfect of **ረከበ** (n2262: "I,1 … adipisci, nancisci, assequi,
    obtinere, potiri… invenire"), the exact string 1× canon: "እስመ
    ኢትረክቢ ዘታመክንዩ — for **you will not find** a pretext", God's word
    to daughter Jerusalem. No interrogative stands in the clause.
    Counter-gloss available: **"you will not find" (n2262)**. Removed
    gloss begins: "i.e. መጠን፡ praefixo ሚ፡ interrogativo, usurpatur vice
    pronominis interrogativi…".
12. **ለሕ (1 token: 1M 2:14, item 4's neighbouring verse) — head of
    ለሕዝብ "to the people" wearing the entry for ላሕ "lamentation".** Its
    live gloss (route `dillmann_body`, recorded target ላሕ, entry n12224)
    is the text of **ላሕ** (n12224: "(male ለሕ፡) subst. … planctus,
    luctus, lamentatio…"). The form is the first piece of the divided
    **ለሕዝብ** (ሕዝብ n911: "subst. … congregatio hominum: populus,
    natio"), whose tail ዝብ stands gloss-NULL in the same verse: "ወገረምዎሙ
    **ለሕ ዝብ** — and they terrified **the people**", the soldiers at the
    city gate. No lamentation noun stands in the clause. Counter-gloss
    available, artifact shape: **"part of ለሕዝብ, 'to the people' (split
    before ዝብ in this witness)" — MEDIUM** (the lexeme is a headword,
    n911, 982× canon; the head string as a free form is attested
    nowhere, canon 0×). Removed gloss begins: "(male ለሕ፡) subst. m.
    (Gen. 50,11) et fem. (4 Esr. 10,9) planctus, luctus, lamentatio…".
13. **ነዳያን (4 tokens: 1M 2:15, item 4's neighbouring verse; 6:12;
    24:14; 3M 4:20) — "the poor" wearing the entry for the particle ሰ.**
    Its live gloss (route `segmentation`, recorded target ነዳያነ, entry
    n2428) is the text of the suffixed particle **ሰ** (n2428: "particula
    inseparabilis suffixa…"). The form is the presented plural of
    **ነዳይ** (n5156: "adj. … Pl. m. **ነዳያን**፡ … pauper, egenus, inops"),
    the exact string 24× canon, in all four verses: "ሰብአ ሀገር ነዳያን
    ወብዑላን — the people of the city, **poor** and rich" (2:15); "ተሐየዩ
    ቃለ ነዳያን ወምስኪናን — they disregarded the word of **the poor** and
    destitute" (6:12; 24:14 the same pair); "ጸሎተ ነዳያን ይሰምዕ
    እግዚአብሔር — God hears the prayer of **the poor**" (3M 4:20).
    Counter-gloss available: **"the poor" (n5156)**. Removed gloss
    begins: "particula inseparabilis suffixa (gramm. § 62,1,a…)…".
14. **ወእጓለ (7 tokens: 1M 2:15, item 4's neighbouring verse; 6:12;
    15:9; 22:6; 2M 1:11; 5:1; 5:2) — "and orphans" wearing the entry for
    ጥሕረ "to roar".** Its live gloss (route `dillmann_body`, entry n8786)
    is the text of **ጥሕረ** (n8786: "et ጠሐረ፡ I,1 … rugire, de leone…")
    — whose citation neighbourhood contains our string. The form is ወ +
    **እጓለ** in its standing collocation እጓለ ማውታ "orphans" (lit.
    children of the dead), the exact string 17× canon, in all seven
    verses, every one the widow-and-orphan catalogue: "ወአንስተ ዕቢራተ
    ወእጓለ ማውታ — and widowed women **and orphans**" (2:15; the same pair
    at 6:12, 15:9, 22:6, 2M 1:11, 5:1, 5:2). No roaring is in any of
    them. Counter-gloss available, with its limit stated: **"and
    orphans" — MEDIUM** (the collocation and its sense are fixed by all
    seven contexts and the exact string is 17× canon; the CSV's እጓለ
    headword on hand, n5906, is the እጓለ እመሕያዊ "human" entry, so no
    orphan headword is cited here). Removed gloss begins: "et ጠሐረ፡ I,1
    [שָׁחַל rugiit …] rugire, de leone…".
15. **ወጸርሑ (1 token: 1M 2:15, item 4's neighbouring verse) — "and they
    cried out" wearing the entry for ኀበረ "to be joined".** Its live
    gloss (route `dillmann_body`, entry n4543) is the text of **ኀበረ**
    (n4543: "et ኀብረ፡ I,1 … conjunctus, consociatus fuit…"). The form is
    ወ + the 3mpl perfect of **ጸርኀ** (n9271: "I,1 … alta et clara voce
    clamare, vociferari"), the exact string 29× canon: "ወአንሥኡ
    አዕይንቲሆሙ ውስተ ደብር ወጸርሑ ኀቤሆሙ — and they lifted their eyes to the
    mountain **and cried out** to them", the city's plea — and the verse
    itself supplies the control, its first crying verb ጸርሑ standing
    gloss-NULL a clause earlier. Counter-gloss available: **"and they
    cried out" (n9271)**. Removed gloss begins: "et ኀብረ፡ I,1 [חָבֵר
    conjunctus, consociatus fuit …]…".
16. **እግዚኦ (9 tokens: 1M 2:17, item 4's neighbouring verse; 2:22;
    6:14; 12:18 ×2; 2M 13:5; 13:7; 20:7; 3M 9:24) — "O Lord" wearing the
    entry for ድንዙዝ "dull".** Its live gloss (route `segmentation`,
    recorded target እግዚ, entry n8069) is the text of **ድንዙዝ** (n8069:
    "part. (a ደንዘዘ፡) hebes, segnis, socors, tardus…") — whose citation
    "መንፈሰ፡ **ድንዙዘ**" the segmentation rode in on. The form is the
    presented vocative of **እግዚእ** (n8600: "subst. m., **Voc. crebro
    እግዚኦ**፡ (ut Ps. 3,1; Ps. 8,1; …) dominus"), the exact string 837×
    canon, in all nine verses, every one direct address to God:
    "ንዕበዮሙነ እግዚኦ ለእሉ ዓላውያነ ሕግከ — **O Lord**, [do not let us
    magnify] these rebels against your law" (2:17); "ወአንተሰ እግዚኦ
    ለዓለም ትነብር — but you, **O Lord**, abide forever" (2M 13:7; 3M 9:24
    the same). Counter-gloss available: **"O Lord" (n8600)**. Removed
    gloss begins: "part. (a ደንዘዘ፡) hebes, segnis, socors, tardus,
    νωθρός Hebr. 5,11…".
17. **ዓሠር (1 token: 2M 14:22, item 5's neighbouring verse) — tail of
    ትትዓሠር "you will be punished" wearing a brief "track, course".** Its
    live gloss (route `segmentation`, recorded target ዓሠረ, no entry) is
    the brief text "track, course". The form is the second piece of the
    divided **ትትዓሠር**, whose head ትት stands gloss-NULL in the same
    verse, in the judgment warning: "እስከ ጊዜ ኵነኔከ **ትት ዓሠር** በውስተ
    ጽልመት — until the time of your judgment **you will be punished** in
    darkness" — the same verb whole at 1M 12:33 ("ትትዓሠሪ", gloss-NULL)
    and 12:32 ("ተዓሥራ", gloss-NULL), and the draft renders the verse
    "you will live in Sheol until you are judged". No track or course is
    in the verse. Counter-gloss available, artifact shape: **"part of
    ትትዓሠር, 'you will be punished' (split after ትት in this witness)"
    — MEDIUM** (the whole verb stands in this corpus twice and the
    context fixes the sense; no Dillmann headword for the root is in the
    CSV on hand and the exact string is canon 0×). Removed gloss: the
    whole "track, course" brief.
18. **ይፈድየከ (1 token: 2M 14:23, item 5's neighbouring verse) — "he
    repays you" wearing the entry for ተወጥሐ "to be heaped up".** Its
    live gloss (route `segmentation`, recorded target ፈድ, entry n6837)
    is the text of **ተወጥሐ** (n6837: "III,2 (ut videtur), in struem
    cumulari, coacervari: ፈድ፡ ተወጣሕ…"). The form is the 3ms imperfect
    of **ፈደየ** (n10071, flag 1's lexeme) + the 2ms object suffix, the
    exact string 2× canon: "ትሬኢ በከመ ይፈድየከ እግዚአብሔር በከመ ምግባሪከ —
    you will see how God **repays you** according to your deeds", and the
    draft renders it "the Lord shall pay you hardship according to your
    sin". No heaping is in the verse. Counter-gloss available: **"he
    repays you" (n10071)**. Removed gloss begins: "III,2 (ut videtur),
    in struem cumulari, coacervari: ፈድ፡ ተወጣሕ፡ ምስለ፡ ዕፀወ፡ ትፍግዕት…".
19. **ሐተከ (1 token: 2M 14:23, item 5's neighbouring verse) — tail of
    ዘአስሐተከ "that you led astray" wearing the entry for ሐተተ "to
    scrutinise".** Its live gloss (route `dillmann_body`, recorded target
    ሐተተ, entry n789) is the text of **ሐተተ** (n789: "I,1 [חָתַת fractus
    est …] minutatim interrogare, minutius scrutari…"). The form is the
    second piece of the divided **ዘአስሐተከ** (አስሐተ n2492: "II,1 errare
    vel oberrare facere (a recta via abducere)… in errorem inducere,
    seducere, decipere"), whose head ዘአስ stands gloss-NULL in the same
    verse: "በእንተ **ዘአስ ሐተከ** ሉብኦ — because **you led astray** …"
    (ሉብኦ is the standing hold, untouched), and the draft renders "because
    you misled people". No scrutinising is in the verse. Counter-gloss
    available, artifact shape: **"part of ዘአስሐተከ, 'that you led astray'
    (split after ዘአስ in this witness)" — MEDIUM** (the lexeme is a
    headword, n2492, and the draft and context fix the sense; the tail
    string itself is attested nowhere, canon 0×). Removed gloss begins:
    "I,1 [חָתַת fractus est, contritus est, sed ܚܰܬܶܬ juste, recte,
    accurate fecit…".
20. **ንብላዕ (2 tokens: 2M 14:1; 14:24, item 5's verse) — "let us eat"
    wearing the entry for ሰትየ "to drink".** Its live gloss (route
    `dillmann_body`, entry n2762) is the text of **ስትየ** (n2762: "I,1
    [שָׁתָה …] Subj. ይስተይ፡ … bibere… **ንብላዕ፡ ወንስተይ**፡ Jes. 22,13")
    — the citation's other member, in Dillmann's own quotation of the
    Isaiah saying our verse repeats. The form is the 1pl subjunctive of
    **በልዐ** (n3794: "I,1 … Subj. **ይብላዕ**፡ edere, comedere"), the exact
    string 6× canon, in both verses: "ኢየሐይዉ ምውታን ንብላዕ ወንስተይ እስመ
    ጌሠመ ንመውት — the dead do not live; **let us eat** and drink, for
    tomorrow we die" (14:24; 14:1 the same saying). Counter-gloss
    available: **"let us eat" (n3794)**. Removed gloss begins: "I,1
    [שָׁתָה ܐܶܫܬܺܝ] Subj. ይስተይ፡, Imperat. ስተይ፡ et ስቲ፡ bibere…".
21. **ትትነብር (1 token: 2M 14:24, item 5's verse) — "you sit" wearing
    the entry for ማሕረፅ "millstone".** Its live gloss (route
    `segmentation`, recorded target ትነብር, entry n676) is the text of
    **ማሕረፅ** (n676: "subst. … mola: አመት፡ እንተ፡ **ትነብር**፡ ዲበ፡ ማሕረፅ፡
    Ex. 11,5…") — again the citation's other member, the maidservant at
    the mill. The form is the 2ms imperfect of **ነበረ** (n4922: "I,1 …
    Subj. ይንበር፡ sidere, considere, sedere"), whose entry presents this
    very construction ("ነበረ፡ ዲበ፡ መንበር፡ 1 Reg. 28,23" — sat on a
    seat): "እንዘ ትትነብር ዲበ መንበረ ሙሴ — while **you sit** on the seat of
    Moses". No millstone is in the verse. Counter-gloss available: **"you
    sit" (n4922)**. Removed gloss begins: "subst., m. et fem. mola:
    አመት፡ እንተ፡ ትነብር፡ ዲበ፡ ማሕረፅ፡ Ex. 11,5…".
22. **ተአምር (5 tokens: 2M 3:11; 14:25, item 5's neighbouring verse;
    20:7; 3M 5:8; 10:13) — "you know / she knows" wearing the entry for
    ተአምረ "to be known".** Its live gloss (route `segmentation`, recorded
    target ተአምረ, entry n5448) is the text of **ተአምረ** (n5448: "III,1 se
    cognoscendum praebere, nosci, cognosci, agnosci…"). The form in all
    five verses is the imperfect of **አእመረ** (n5446: "II,1 cognoscere,
    nosse, scire…"), 2ms or 3fs by context: "ወለሊከ ተአምር ከመ ናመልክ
    ጣዖተ — and you yourself **know** that we worship idols" (2M 3:11);
    "እንዘ ተአምር መጽሐፈ ኦሪት — while **you know** the book of the Torah"
    (14:25); "አንተ እግዚኦ ተአምር ፍኖትየ — you, O Lord, **know** my path"
    (20:7, the Psalm quotation); "ወአንተሰ ተአምር ከመ ሐሰተ ትነብብ — and you
    **know** that you speak falsehood" (3M 5:8); "ይእቲ ተአምር ኵሉ ምግባረ
    እከይከ — she **knows** all your evil deeds" (3M 10:13, the Spirit).
    Counter-gloss available, with its limit stated: **"know (2ms/3fs
    imperfect)" — MEDIUM** (the lexeme is a headword, n5446, and all five
    contexts fix the sense and person; the exact string is 62× canon but
    largely as the noun "sign", so the verbal reading rests on the
    contexts, not the string). Removed gloss begins: "III,1 se
    cognoscendum praebere, nosci, cognosci, agnosci, dignosci…".

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ግሥት** (3M 10:23, gloss NULL — item 1's pair mate, the second piece of
በትዕግሥት as this witness divides it; 0× canon as a standalone word);
**ትዕግሥቱ** (3M 8:3, gloss NULL — "his patience", the same lexeme suffixed,
awaiting the walk); **ወጥበብ**, **በንጽሕ**, **ቢጽከ**, **ነፍስከ** (3M 10:22,
all gloss NULL — item 1's neighbouring catalogue); **በአዕፃዳተ** (2M 13:5;
21:13, gloss NULL, 2 tokens — item 2's same-chapter relative in the
ፃ-spelling, "በአዕፃዳተ ገነት" at 13:5 and "በአዕፃዳተ ወፍሮሙ" at 21:13) and
**ወአዕፃዳተ** (2M 21:14, gloss NULL — "and the folds of their cattle");
**አዕፃደተ** (1M 32:2, gloss NULL, fold target አዕጻደተ); **ወበሐትል** (2M
21:10, Kit variant ruling to ወበቀትል standing, not re-opened here — the
place list's "and in the …" member, its sense not verified in this pass
and not flagged); **ዕክል** (2M 21:10 — fold to እክል n5774, grain);
**በእሳት** (8 tokens, gloss NULL — item 3's standard spelling, 1M 2:14
among them, in the same burning threat); **አውዓዮን**, **መሠረታቲሆን**,
**ውገፍትዖን**, **ለአህጉሪሆሙ** (1M 12:31, all gloss NULL — item 3's verse
frame, "they burned them … to their foundations"); **ዕት** (1M 12:30, gloss
NULL — flag 10's mate); **ዝብ** (1M 2:14, gloss NULL — flag 12's mate);
**ወበከዩ** (3 tokens, gloss NULL — item 4's standard spelling, 1M 28:30,
28:43, 2M 10:22) and **በከየ** (2M 2:9, gloss NULL, ambiguous headword
route); **ወረርሁ** (1M 2:16 — Kit segmentation ruling standing, not
re-opened here); **በወ ርቅ** (1M 2:18, both gloss NULL — the divided
በወርቅ "in gold" of the idol catalogue, adjacency only); **ቃልከ** (6 tokens,
gloss NULL — item 5's stem-form, 2M 14:26 in the next breath of the same
speech); **ሉብኦ** (2M 14:23, gloss NULL — the standing hold, in flag 19's
verse, untouched); **ትት** (2M 14:22, gloss NULL — flag 17's mate);
**ዘአስ** (2M 14:23, gloss NULL — flag 19's mate). Verse-mates checked and
**not** flagged: ለዕጉሣን (3M 10:23 — Kit segmentation ruling, the patient
ones, standing); ወበተሰፍዎ (3M 10:23 — the ተሰፎ entry n3149, grain);
መንግሥተ / ሰማያት (3M 10:23 — briefs, standing); ወፍር (2M 21:10 — own
headword n6893); ምኅርካ (2M 21:9 — fold to ምህርካ n30 "spoil", grain);
እንስሳ (2M 21:9 — brief "beast, cattle"); ተሐየዮሙ (1M 12:31 — Kit ruling
"he forsook them", standing); ወትዕግልት (1M 12:30 — its own entry's
sordes text, grain); ሐሰት (1M 12:33 — own headword n700); ሀገር (1M 2:14 —
own headword n127); መቃብያን (1M 2:14 — own headword n10282); ኅቡረ (1M
2:15–17 — brief "joined together of", grain); ኢንፈቅድ (1M 2:18, 2:20 —
the ፈቀደ entry n9950, whose presented senses include velle; not flagged);
ዘኢተአምኖ (1M 2:18 — the ሃይማኖት entry n79, near in sense, not flagged);
ወሳምራዊ / ወፈሪሳዊ (2M 14:22 — name entries, grain); ጽልመት (2M 14:22 — own
headword n9145); ኢየሐይዉ (2M 14:24 — the ሐየወ entry n940, grain); ሙሴ (2M
14:24 — own headword n10273); ኦሪት (2M 14:25 — own headword n5514).

Cascade check against batch 36's five forms (በም, በርቀ, በርኩ, በቍላ,
በትእዛኡ — all five verified in this pass as still gloss-NULL awaiting
Kit's ruling, so no cascade can yet ride on them) and the standing class
approval (Kit, 2026-12-15): checked three ways. (a) Recorded-target chains
in the live layer: **none** — no unglossed row records any batch-36 form or
any batch-37 stem (ትዕግሥት, ዐጸድ / አዕጻድ, እሳት, በከየ / በከዩ, ቃል / ቃልከ) as
its target. (b) Substring scan of the unglossed residue for relatives of
those stems: relatives exist but none is chain-reachable — ትዕግሥቱ (1
token), በአዕፃዳተ (2) / ወአዕፃዳተ (1) / አዕፃደተ (1), the በእሳት family (7
forms, 15 tokens, በእሳት itself 8), the በከየ family (በከየ, ወበከየ, ወበከዩ,
ወኢበከያ), and ቃልከ (6 tokens) all stand gloss-NULL with no recorded target
naming this batch, so a ruling here settles none of them; they are named
as adjacency above for Kit's awareness. (c) The bulk lists (medium, low):
no entry outside the five's own records names any batch-36 or batch-37
form as a candidate target in a way the chain class reaches. Standing
holds re-verified untouched in this pass: ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ,
ቃልየ, አግብርቲሁ, ነፍስየ, ወተዓየነ, ቢጾሙ and በፅልዕ all still gloss-NULL;
ሰበዎተ and ፈንዎቶሙ carry only their standing earlier rows; none is in this
stretch and no ruling proposed here touches any of them — ሉብኦ stands in
flag 19's verse and is named there only. The unruled split pairs (ይገ + ብር
at 2M 8:18; ጠሮሙ at 2M 3:8) are not in this stretch and are not touched.
Item 1's artifact mate ግሥት is adjacency only: following the batch-34
precedent, the mate is named in the item's recommended artifact text, and
the mate's row is not settled by anything proposed here.

---

## 1. በትዕ — 3M 10:23 (1 token)

### Occurrence

**3M 10:23** — ወእንዘ ኢትፈዲ (flag 1) እኩየ ለዘገብረ ለከ እኩየ ከመ ትባእ ውስተ
ማኅደር ዘተውህበ ለዕጉሣን ወከመ ይዕሢከ ምስሌሆሙ ለእለ ወረስዋ ለምድር ቅድስት **በትዕ**
ግሥት ወበአእምሮ ወልቡና ወበተሰፍዎ መንግሥተ ሰማያት ለአመ ትንሣኤ — "And while you
do not repay evil to the one who did evil to you, so that you may enter the
dwelling given to the patient ones, and so that he may reward you with
them, with those who inherited the holy land, **በትዕ** ግሥት and in
knowledge and understanding and in hope of the kingdom of heaven at the
resurrection." The verse closes 3 Meqabyan 10's ornament teaching: not
Indian jewels (10:21) but purity, wisdom and mutual love (10:22), and
non-retaliation, are the person's adornment — and our form heads the
virtue list that carries the patient into the inheritance. The Wikisource
3 Meqabyan draft renders the verse (its ch. 10 unit [23]) loosely —
"…not doing evil to someone who did evil to you… given to those who
endured tribulation… your reward for having hope in the Kingdom of
Heaven" — cited for the endurance frame only; it does not render our
phrase word for word.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ራትዕ, ርትዕ, በሊዕ, በልዕ, በርትዕ,
በቊዕ, በቍዕ, በትረ, በትሩ, በትር, በትሮ, በግዕ, በፂዕ, ነትዕ, ግትዕ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 3M 10:23.

### Evidence

The TEI itself divides the phrase: LIT5839 ch. 10 writes "ለምድር፡ ቅድስት፡
በትዕ፡ ግሥት፡ ወበአእምሮ" with word-dividers after both pieces — the division
is this witness's own, not the grid's. The rejoined compound is the
language's ordinary phrase: **በትዕግሥት** is 4× canon, and its stem
**ትዕግሥት** (n7355: "subst., fem. et m., Pl. ትዕግሥታት፡ abstinentia,
continentia, temperantia… constantia, **patientia**, (longanimitas),
tolerantia ὑπομονή Job 14,19; Sir. 16,13; Ps. 38,11; Jac. 1,3…") is 10×
canon. The verse's own frame closes the identification: the dwelling is
given ለዕጉሣን "to the patient ones" (ዕጉሥ n7354: "part. constans …
patiens, tolerans, (longanimis)" — the same root, standing glossed in
this layer by Kit's segmentation ruling), and the list that follows —
knowledge, understanding, hope of the kingdom — is a virtue catalogue
whose first member patience heads throughout the tradition the entry
cites. The second piece, ግሥት, is attested nowhere as a word: 0× canon,
and its layer row is plain `unresolved` wearing no gloss. The bulk run's
fifteen one-edit strings are letter-neighbours of other roots with no
place at the head of this list, and none of them accounts for the mate
standing next to our form. This witness's divided writing of compounds is
the batch-36 habit recurring (በምድረ, ዘገበርከ, በቍላቲሆሙ there).

### Analysis

*Attested:* the rejoined compound and its sense (በትዕግሥት, 4× canon;
ትዕግሥት n7355, headword, "patientia … ὑπομονή"); the same root's patient
ones in the same verse (ለዕጉሣን, glossed in this layer); the witness's own
divided spelling of the phrase in the TEI. *Inferred:* our string is the
compound's first piece in that divided writing, and ግሥት its second.
*Unknown:* any lexeme ግሥት, or any attestation of በትዕ as a free form
(canon 0× in both cases).

**Recommendation: ARTIFACT rejoin — "part of በትዕግሥት, 'in patience'
(split before ግሥት in this witness)" — MEDIUM, top of the band.** Every
component of the rejoin is attested and no rival reading parses in the
verse; kept below HIGH because the row's own string is a fragment attested
nowhere, and the step — taking the witness's word-division as division,
not lexis — is the ruling's to do. The mate ግሥት is named in the artifact
text and is not settled by it (the batch-34 precedent).

---

## 2. በአዕዖዳተ — 2M 21:10 (1 token)

### Occurrence

**2M 21:10** — እመሂ ዘቤት (flag 4) ወእመዚ ዘገዳም እመሂ **በአዕዖዳተ** ወፍር
ወበሐትል ወበዓውደ ዕክል ወምክያደ ወይን — "Whether of the house or of the
desert, whether **በአዕዖዳተ** of the field, or in the … , or in the
threshing-floor of grain, or the vineyard's storehouse." The verse stands
in 2 Meqabyan 21's curse catalogue: multiply children and they are for
graves, houses and they are ruins, cattle and they are spoil (21:8–9),
because God's will was not done and nothing laid hand to is found blessed
(21:9) — and our verse sweeps the places where the unblessed increase
will not be found: house, desert, our phrase, threshing-floor, vineyard.
The Wikisource 2 Meqabyan draft renders the sentence (its ch. 21 unit
[10]): "Whether in a house or a forest, in the wilderness or **a pasture**,
in the vineyard or the grain floor — it will not be found" — cited for
the pasture sense, which it gives directly.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በአዕጻዳተ, በአዕፃዳተ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 2M 21:10.

### Evidence

Dillmann n7410: headword **ዐጸድ**, "subst. m. et fem. … **Pl. አዕጻድ፡, Pl.
Pl. አዕጻዳት**፡ area quaevis circumsepta, area, impluvium, chors, αὐλή…
villa, vicus, pagus… septum, caula, pascuum, habitatio bestiarum:
**አዕጻዳተ፡ ወፍር፡ βουκόλια Am. 6,4**; Joh. 10,1; አዕጻደ፡ አባግዕ፡ Jer.
40,12…" — the entry presents the plural-of-plural our form carries, and
its own citations include this very collocation, "folds of the field"
(Amos 6:4's βουκόλια, cattle-folds). Canon: ዐጸድ 67×, አዕጻድ 2×, አዕጻደ
8×, and the rejoined spelling **በአዕጻዳተ** itself 1×; our exact string
በአዕዖዳተ is 0× — it differs from the standard in one letter only (ዖ for
ጻ) on an identical frame (በ + አዕ-ዳተ). The corpus itself supplies the
near control: the same chapter's blessing half writes the word in the
ፃ-spelling twice, gloss-NULL — "በአዕፃዳተ ወፍሮሙ — in the folds of their
field" (21:13) and "ወአዕፃዳተ እንስሳሆሙ — and the folds of their cattle"
(21:14) — and "በአዕፃዳተ ገነት — in the courts of the garden" at 13:5.
The bulk run's two strings are this word's two standard spellings; the run
saw the family and could not choose between spellings, but both spellings
are the same lexeme, so the choice does not touch the sense. The TEI
spelling is the grid's (LIT5840, ch. 21).

### Analysis

*Attested:* the lexeme, its presented plural-of-plural, and this
collocation in the entry's own citations (ዐጸድ n7410, አዕጻዳተ ወፍር at
Am. 6:4); the rejoined spelling in canon (በአዕጻዳተ 1×); the same word in
the same chapter's blessing half in this corpus (21:13–14); the draft's
rendering of the verse with "pasture". *Inferred:* our string is that
form in this witness's one-letter spelling, ዖ written for ጻ. *Unknown:*
any attestation of the exact string በአዕዖዳተ (canon 0×, Dillmann 0).

**Recommendation: "in the folds of" — MEDIUM, top of the band.** A
headword noun in its presented plural, in the collocation its entry
quotes, in the place list whose every other member is a farm place, with
the same word standing in the same chapter's blessing half; kept below
HIGH because the exact string is attested nowhere and the one-letter step
is the ruling's to do. The single rendering follows the entry's Amos
sense: "in the folds of the field".

---

## 3. በእሰት — 1M 12:31 (1 token)

### Occurrence

**1M 12:31** — ወበእንተዝ ተሐየዮሙ እግዚአብሔር ውገፍትዖን ለአህጉሪሆሙ ወቦ እለ
አውዓዮን **በእሰት** እስከ መሠረታቲሆን ወኢተርፈ 1እምውስቲቶን እለ ሐልቃ ወተሠረዋ
እስከ ለዓለም — "And therefore God forsook them, [and] … their cities; and
there were those who burned them **በእሰት** to their foundations, and
there did not remain one of them who … , and they were rooted out
forever." The verse is the sentence on 1 Meqabyan 12's vice catalogue
(12:29–30: no fear of God, every evil deed and pride and filth and greed
— flags 9 and 10): the cities that housed it are burned to their
foundations, and 12:32–33 carry the judgment forward to the day of
reckoning. Our form is the burning's instrument. Book 93 is Ge'ez-only by
Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በሐሰት, በሪሰት, በእመት, በእምት,
በእሳት, በእንት, በእከት, በእኪት"; missing: "no UNIQUE one-edit target (Route
F requires uniqueness); no segmentation or root resolution". Refs:
1M 12:31.

### Evidence

Dillmann n5566: headword **እሳት**, "subst., m. et fem. [אֵשׁ …] **ignis**:
Gen. 22,6; Gen. 22,7; Num. 21,28… ignis i.e. incendium". Canon: እሳት
367× and the prefixed **በእሳት** 162×. Our exact string በእሰት is 0× — it
differs from the standard in one vowel letter only (ሰ for ሳ) on an
identical skeleton (b-ʾ-s-t). The corpus itself writes the standard
spelling in the same burning idiom: "ናውዕያ ለሀገርክሙ በእሳት — we will burn
your city **with fire**" (1M 2:14, item 4's neighbouring verse, the form
standing gloss-NULL there as here), and seven further tokens besides
(1:26; 3:34; 4:1; 28:15; 34:17; 2M 6:16; 12:15). The governing verb
አውዓዮን "they burned them" wants an instrument, and the clause's extent
phrase "to their foundations" is fire's work; the bulk run's other strings
(በሐሰት "in falsehood" among them) name no instrument a city burns with.
The TEI spelling is the grid's (LIT1819, ch. 12).

### Analysis

*Attested:* the lexeme and its sense (እሳት n5566, headword, "ignis"); the
prefixed standard spelling passim in canon (በእሳት 162×) and eight tokens
strong in this corpus, in this book's own burning threat at 2:14; the
verse's frame — cities burned to their foundations. *Inferred:* our
string is that form in this witness's one-letter-shorter spelling, ሰ
written for ሳ. *Unknown:* any attestation of the exact string በእሰት
(canon 0×, Dillmann 0).

**Recommendation: "with fire" — MEDIUM, top of the band.** A headword noun
in its passim prefixed spelling, as the instrument of the verse's burning
verb, with the standard spelling standing in this book's parallel threat;
kept below HIGH because the exact string is attested nowhere — the ruling,
not a chain, does the work. The eight gloss-NULL በእሳት tokens are
adjacency, not settled by anything proposed here.

---

## 4. በከቱ — 1M 2:16 (1 token)

### Occurrence

**1M 2:16** — ወሶቤሃ **በከቱ** ኅቡረ ወረርሁ እምእግዚአብሔር — "And then
**በከቱ** together, and … from God." The verse is one breath long and
stands between the city's plea and its prayer: the soldiers have
threatened to burn the city with fire unless the Maccabee men are handed
over (2:14, item 3's control verse), the whole city — poor and rich, men
and widowed women and orphans (flags 13 and 14) — has cried out to the
mountain, "do not destroy us and our city" (2:15, flag 15) — and our
verse is their weeping, before they turn their faces east and pray
(2:17, flag 16). Our form is the verse's first verb, with ኅቡረ
"together" as its manner. Book 93 is Ge'ez-only by Kit's ruling; no draft
rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በሞቱ, በረከቱ, በቤቱ, በቱ, በንቱ,
በከ, በከሐ, በከመ, በከኑ, በከንቱ, በከየ, በከዩ, ዝከቱ"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 2:16.

### Evidence

Dillmann n4035: headword **በከየ**, "I,1 [בָּכָה …] Subj. ይብኪ፡ **flere,
plorare**, (vagire) deflere, deplorare, lamentari Matth. 11,17; Marc.
14,72; Luc. 6,25… **በከዩ፡ ብካየ፡ ዐቢየ**፡ Kuf. 23" — the entry's own
citations present the 3mpl perfect በከዩ "they wept". (The homograph
headword at n4042, በከየ "to become empty", of the waning moon, Job 31:26,
has no place in this verse.) Canon: በከየ 3×, በከዩ 6×. Our exact string
በከቱ is 0× — it differs from the presented plural in one letter only (ቱ
for ዩ) on an identical frame. The corpus writes the standard spelling
three times, gloss-NULL each time (ወበከዩ at 1M 28:30, 28:43, 2M 10:22),
and the subject the verse wants is the plural city of 2:15, weeping
together before the prayer of 2:17 — the mourning sequence the entry's
citations run through (weeping, then supplication). The bulk run's other
strings (በሞቱ "in their death", በቤቱ "in his house" among them) give the
verse no verb and leave ኅቡረ "together" ungoverned. The TEI spelling is
the grid's (LIT1819, ch. 2).

### Analysis

*Attested:* the lexeme and its sense (በከየ n4035, headword, "flere,
plorare"); the 3mpl perfect presented in the entry's own citations
(በከዩ, Kuf. 23) and standing in this corpus three times in the standard
spelling; the verse's frame — the plural city between its plea and its
prayer, weeping together. *Inferred:* our string is that plural perfect
in this witness's one-letter spelling, ቱ written for ዩ. *Unknown:* any
attestation of the exact string በከቱ (canon 0×, Dillmann 0).

**Recommendation: "they wept" — MEDIUM.** A headword verb in its presented
plural, in the verse whose whole work is the city's weeping between plea
and prayer; kept at MEDIUM — below the band's top — because the letter
step (ቱ for ዩ) is less travelled than items 2, 3 and 5's, and the exact
string is attested nowhere. The single rendering is the entry's central
sense: "then they wept together". The three gloss-NULL ወበከዩ tokens are
adjacency, not settled by anything proposed here.

---

## 5. በካልከ — 2M 14:24 (1 token)

### Occurrence

**2M 14:24** — ወትቤሎሙ ኢየሐይዉ ምውታን ንብላዕ (flag 20) ወንስተይ እስመ ጌሠመ
ንመውት ወትብል **በካልከ** እንዘ ትትነብር (flag 21) ዲበ መንበረ ሙሴ አልቦ ትንሣኤ
ሙታን — "And you say to them: The dead do not live; let us eat and drink,
for tomorrow we die; and you say **በካልከ**, while you sit on the seat of
Moses: There is no resurrection of the dead." The verse stands in
2 Meqabyan 14's indictment of the resurrection-deniers — Jew, Samaritan,
Pharisee, Sadducee (14:22, flag 17) — who will see God repay them for
leading the people astray (14:23, flags 18 and 19): our form is the
instrument of the leading astray, the speech from Moses' seat, and the
next verse carries it forward ("you taught the words of the books…
worthless words", 14:25–26, where ቃልከ stands gloss-NULL). The Wikisource
2 Meqabyan draft renders the verse (its ch. 14 unit [24]): "Saying, 'The
dead won't arise; since we will die, let us eat and drink' — and because
you sat in Moses' seat and **misled others by your words** — you will see
that He shall pay you your hardship" — cited for the sense, which it
gives directly.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በቃልከ, በካልኡ, በካልእ, በዓልከ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 14:24.

### Evidence

Dillmann n3542: headword **ቃል**, "subst., m. et fem., Pl. ቃላት፡ [קוֹל …]
vox vel sonus… **verba, sermo, oratio**: ቃሎሙ፡ ለጠቢባን፡ ድሉት… **ቃልከ፡
ያዐውቀከ**፡ (λαλιά) Marc. 14,70… **እምቃልከ**፡ Sir. 5,13" — the entry
presents the 2ms-suffixed form itself. Canon: ቃል 242×, ቃልከ 33×, and the
prefixed **በቃልከ** 16×. Our exact string በካልከ is 0× — it differs from
the standard in one letter only (ካ for ቃ) on an identical frame (በ +
ቃል + 2ms suffix). The verse fixes the suffix: the addressee is second
person throughout the indictment ("you say… while you sit"), and the
draft reads "by your words". The bulk run's other strings (በካልእ "in
another" among them) leave the saying without its instrument and the
suffix unexplained. The TEI spelling is the grid's (LIT5840, ch. 14).

### Analysis

*Attested:* the lexeme and its sense (ቃል n3542, headword, "verba, sermo,
oratio"); the suffixed form presented in the entry's own citations
(ቃልከ, Marc. 14:70) and the prefixed spelling passim in canon (በቃልከ
16×); the draft's rendering of the verse with "by your words". *Inferred:*
our string is that suffixed form in this witness's one-letter spelling,
ካ written for ቃ. *Unknown:* any attestation of the exact string በካልከ
(canon 0×, Dillmann 0).

**Recommendation: "in your speech" — MEDIUM, top of the band.** A headword
noun in its presented suffix paradigm, as the instrument of the saying
from Moses' seat, with the draft giving the sense directly; kept below
HIGH because the exact string is attested nowhere — the ruling, not a
chain, does the work. The single rendering follows the entry's sermo
sense: "and you say in your speech, while you sit on the seat of Moses".
The six gloss-NULL ቃልከ tokens are adjacency, not settled by anything
proposed here.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | በትዕ | 3M 10:23 | ARTIFACT — part of በትዕግሥት, "in patience" (split before ግሥት in this witness) | MEDIUM, top (the rejoined compound is 4× canon and its stem ትዕግሥት n7355 "patientia … ὑπομονή" is a headword; the TEI itself divides the phrase, ግሥት is 0× canon and no lexeme, and the same verse's ለዕጉሣን "to the patient ones" stands glossed in this layer; the exact string as a free form is attested nowhere) |
| 2 | በአዕዖዳተ | 2M 21:10 | "in the folds of" | MEDIUM, top (ዐጸድ n7410, Pl. Pl. አዕጻዳት presented, whose entry's own citations include this collocation — አዕጻዳተ ወፍር, Am. 6:4; the rejoined spelling በአዕጻዳተ is 1× canon and the same word stands in the same chapter's blessing half, 21:13–14; the draft reads "a pasture"; ours writes ዖ for ጻ and the exact string is attested nowhere) |
| 3 | በእሰት | 1M 12:31 | "with fire" | MEDIUM, top (እሳት n5566 "ignis", the prefixed በእሳት 162× canon and eight tokens strong in this corpus, in this book's own burning threat at 2:14; the governing verb is "they burned them … to their foundations"; ours writes ሰ for ሳ and the exact string is attested nowhere) |
| 4 | በከቱ | 1M 2:16 | "they wept" | MEDIUM (በከየ n4035 "flere, plorare", whose entry presents the 3mpl በከዩ in its citations, standing three times in this corpus in the standard spelling; the plural city weeps together between its plea and its prayer; ours writes ቱ for ዩ and the exact string is attested nowhere) |
| 5 | በካልከ | 2M 14:24 | "in your speech" | MEDIUM, top (ቃል n3542 "verba, sermo, oratio", the suffixed ቃልከ presented in the entry and በቃልከ 16× canon; the draft renders "misled others by your words"; ours writes ካ for ቃ and the exact string is attested nowhere) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk took no skip — indices 155–159 were all unsettled — so the batch
is those five indices in order. Landing-base arithmetic (verified live
above): if all five settle as recommended, **five** rows change from null
for **+5 forms / +5 tokens**. From the current live base that is **4,387 →
4,392 forms, 13,298 → 13,303 tokens** (batch 36, still awaiting ruling,
would add its own +5 / +5 ahead of this batch if ruled as recommended).
The artifact recommendation (item 1) settles only the in-batch row; its
mate ግሥት at 3M 10:23 is named in the artifact text and its row is not
settled, per the batch-34 precedent. The live-error flags at the head of
this file — ኢትፈዲ (1 token), ወይሔልዩ (1), ትበጽሖሙ (2), ዘቤት (1),
ኢዓቀብክሙ (1), እምበረከቱ (2), ወይሆቦሙ (1), ወይባርክ (3), ወትዕቢት (1), ወስስ
(1), ኢትረክቢ (1), ለሕ (1), ነዳያን (4), ወእጓለ (7), ወጸርሑ (1), እግዚኦ (9),
ዓሠር (1), ይፈድየከ (1), ሐተከ (1), ንብላዕ (2), ትትነብር (1), ተአምር (5);
**twenty-two flags, 48 tokens in all** — are replacement-only and change
no totals. Fourteen of the flag counter-glosses carry HIGH-grade evidence
from their own headwords, presented forms or exact canon strings (ኢትፈዲ
n10071, ወይሔልዩ n4422, ትበጽሖሙ n4190, እምበረከቱ n3907, ወይሆቦሙ n6398,
ወይባርክ n3901, ወትዕቢት n7165, ኢትረክቢ n2262, ነዳያን n5156, ወጸርሑ n9271,
እግዚኦ n8600, ይፈድየከ n10071, ንብላዕ n3794, ትትነብር n4922); eight are
graded MEDIUM and are labeled as such in
their entries (ዘቤት — no house headword in the CSV on hand; ኢዓቀብክሙ —
the guard root cited from its III,3 only; ወስስ, ለሕ, ዓሠር and ሐተከ — the
four divided-writing pieces, their whole words attested but the pieces
themselves nowhere; ወእጓለ — the orphan collocation fixed by seven
contexts with no orphan headword on hand; and ተአምር — the verbal reading
resting on its five contexts against the noun string). The cascade check
found no candidates, so no cascade gains ride with this batch. Adjacency
items ride with the batch for Kit's awareness, none of them settled by any
ruling here: ግሥት, item 1's artifact mate; ትዕግሥቱ; በአዕፃዳተ, ወአዕፃዳተ and
አዕፃደተ, item 2's relatives; በእሳት (8 tokens), item 3's standard spelling;
ወበከዩ (3 tokens) and በከየ, item 4's; ቃልከ (6 tokens), item 5's stem-form;
ዕት, ዝብ, ትት and ዘአስ, the flag mates; ሉብኦ, the standing hold in flag
19's verse; and ወበሐትል, whose Kit variant ruling stands unexamined here.
