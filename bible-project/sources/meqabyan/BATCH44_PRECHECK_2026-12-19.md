# Batch 44 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 43, in
list order — the first front batch at the new size (Kit, 2026-12-19:
front batches of 15 rulings, tail batches of 120, because the
per-apply verification toll is fixed regardless of batch size).
Research only — nothing here is a ruling and nothing has been
written to the gloss layer. Batch 44 is indices 210–224 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **Settled check first**: all fifteen were re-read from
the live layer in this pass (`bible_v2.db`, `mode=ro`) — every one
is gloss-NULL, fourteen at route `unresolved` with recorded target
NULL, and ትሰት (item 11) at route `segmentation` with recorded
target ሰት but gloss NULL, which under the standing rule is **not**
settled. **No skip was needed**: the batch is indices 210–224 in
order — ታወርደ, ታወጽኦ, ታወፅኦ, ታድኅኑ, ታድክም, ታገብዓ, ታግርር, ትምይንቱ,
ትሣቀዩ, ትሬኢዮሙ, ትሰት, ትቀሥሮ, ትቅል, ትተልወከ, ትትመዓዖሙ — all one-token
forms. Live glossed totals verified in this pass, read 2026-12-19:
**4,889 forms / 13,801 tokens** (null-gloss residue 4,387 forms /
8,493 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline
is the standing 176,042, not re-run in this read-only pass). This
dossier is held outside the bible-project tree until presented, per
the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): none of the fifteen is
itself a recorded construct or chain form, so none of them would
settle without Kit. All fifteen were searched against the recorded
class lists (`recorded_classes.json` R1/R2; `classes_parsed.json`
constructs / chainsA / chainsB) as form, stem and target. One hit,
and it matters: **ታገብዓ (item 6) is the recorded target of
ወታገብዓከ** (R2[336]; chainsB[445], 1 token, gloss-NULL) — if item 6
settles, that chain form gains by cascade (see item 6). The ይሰግዱ
chain is untouched by anything in this batch and its standing
rejection on person-marking is unchanged; flag 5 below concerns the
different form ወዘኢይሰግድ (3ms), not the rejected chain.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Every recommendation in this dossier is a single
rendering.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout, and every limit (unexplained letters,
formal step size, draft non-corroboration) is stated plainly.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (ten of the batch forms
spot-checked in the TEI with the grid's spelling — ታወርደ, ታወጽኦ,
ታወፅኦ, ታድኅኑ, ታገብዓ, ትምይንቱ, ትሰት, ትቀሥሮ, ትተልወከ, ትትመዓዖሙ each
found; ታገብዓ's two TEI hits are the form itself and its chain
partner ወታገብዓከ); canon counts from `canon_forms.json` (`forms`
subdict, 82 canon files, 518,791 tokens). All fifteen exact forms
are canon 0× — stated per item where it matters. The Wikisource
community draft translations (CC BY-SA 4.0, via Amharic) are cited
only where their verse alignment matches the grid's, per the
standing alignment map: the 1M draft covers chapters 1–7 only, so
items at 1M 1:26 and 1M 6:28, 7:2, 7:4, 7:24 are in range in
principle, but no draft rendering is relied on for any
recommendation below — every grade rests on the lexicon, the canon,
or the corpus's own parallels, and the absence of draft
corroboration is noted where a grade turns on it. Leslau CDG was
not located in this pass either (no OCR copy locally or in the
Lampy study dir, per the 2026-12-19 open-questions round); the two
items where that avenue matters (items 11 and 12) say so.

The batch's shape: a causative chain in the Adam discourse (items
1–3 are one verb family — "bring down / bring forth" — with items 2
and 3 a cross-verse spelling-doublet pair), the verified n8025
lexeme in a 2mpl form (item 4), an ascetic pair from one verse
(items 5 and 7, both at 3M 10:19), a resurrection "give back" with
a cascade attached (item 6), a headword noun with a suffix (item
8), a torment verb with a person-prefix step (item 9), a see-verb
whose base form stands in the same verse (item 10), two holds
(items 11 and 12), a Saul-narrative slay-verb behind a dropped
letter (item 13), a follow-verb with a suffix (item 14), and an
anger verb whose sibling form stands glossed in the same verse
(item 15). The flag haul is twenty-six wrong live glosses, 38
tokens — headlined by ኃጢአቶሙ "their sins" (5 tokens) wearing the
entry for ሕብር "color", እምውታን "from the dead" (3 tokens) wearing
the entry for ሕይወት "life", and ማኅፀና "her womb" (3 tokens)
wearing the entry for ጠልቀ "to be defiled".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty-six flags, 38 tokens in all. Every row below was re-read
from the live DB in this pass, and every occurrence of each flagged
form was checked in the corpus; all twenty-six carry non-null
glosses, so any correction Kit orders **replaces** an existing
gloss and changes no totals. The sweep covered each item's verse
and its immediate neighbours (±1 verse); it did not range further,
and that bound is stated plainly. The mechanisms are the standing
ones: citation's-other-member matches (flags 1, 3, 6, 9, 14, 16,
24, 25), wrong-entry attachments on segmentation/fold/canon-stem
briefs (flags 2, 4, 5, 7, 8, 10, 12, 13, 15, 17, 18, 20, 21, 22,
23, 26), a proper name wearing a common-noun entry (flag 19), and
the right lexeme's wrong stem-section (flag 11).

1. **እምፍቅረ (2 tokens: 3M 2:21; 3M 2:22, item 1's neighbouring
   verse and verse) — "from the love of" wearing the entry for
   አጽነነ "to incline".** Its live gloss (route `dillmann_body`,
   entry n9386) is the text of **አጽነነ** (n9386: "II,1 trans.:
   inclinare deorsum, demittere") — the same wrong entry batch 41's
   flag 7 caught on ለነፍሳተ, whose citation contains a form of
   this shape. The form is እም + ፍቅረ, the construct of **ፍቅር**
   (n9941: "subst.… amor… dilectio, caritas", 23× canon), and both
   occurrences read "from the love of": "ወበእከየ ዚአከ አርኃቃሁ
   እምፍቅረ አምላኩ — and by your malice he distanced him **from the
   love of** his God" (3M 2:21); "ወከመ ታውጽኦ እምፍቅረ አምላኩ — and
   that you brought him out **from the love of** his God" (3M
   2:22). No inclining stands in either clause. Counter-gloss
   available: **"from the love of" (n9941)**. Removed gloss begins:
   "II,1 trans.: inclinare deorsum, demittere : አጽነነ፡ ርእሶ፡ Joh.
   19,30…".
2. **አኀደጋሁ (1 token: 3M 2:21, item 1's neighbouring verse) —
   "he made him forsake" wearing the entry for እፎ "how?".** Its
   live gloss (route `segmentation`, target ኀደጋሁ, entry n5941)
   is the text of **እፎ** (n5941: "adv. interrog.… quomodo?") — an
   interrogative adverb's entry attached to a verb form. The form
   is the causative of **ኀደገ** (n4667: "I,1… relinquere") with
   the 3ms suffix: "ወበዕቅፍት ዚአከ አኀደጋሁ እምበልዓ ገነት — and by
   your stumbling-block **he made him forsake** eating of the
   garden", the third member of the verse's causative chain
   (አርኃቃሁ "he distanced him", አውፆዕካሁ "he expelled him", both
   glossed in this layer). No "how?" stands in the clause.
   Counter-gloss available: **"he made him forsake" (n4667) —
   MEDIUM, top of band** (stem and both affixes are proven and the
   clause fixes the sense; the causative section of n4667 was not
   sighted in the text pulled in this pass). Removed gloss begins:
   "adv. interrog., [compositum ex እ፡ … et ፎ፡ …] quomodo? እፎ፡
   ትጠብብ፡ Sir. 25,3…".
3. **ያምጽዕዎ (1 token: 1M 1:26, item 8's verse) — "they bring
   him" wearing the brief "elder".** Its live gloss (route
   `fold_dillmann`, no entry) is the brief "elder". The form is
   the 3mpl subjunctive of **አምጽአ** (n1654: "II,1… afferre,
   adducere", 24× canon) with the 3ms suffix: "ዘኢይሠውእ ወዘኢይሰግድ
   ሎሙ ያምጽዕዎ ወይኰንንዎ ቅድሜሁ — whoever does not call on them and
   does not worship them, **they bring him** and judge him before
   him". No elder stands in the clause. Counter-gloss available:
   **"they bring him" (n1654)**. Removed gloss: the whole "elder"
   brief.
4. **ወይኰንንዎ (1 token: 1M 1:26, item 8's verse) — "and they
   judge him" wearing the entry for መንኰራኵር "wheel".** Its live
   gloss (route `dillmann_body`, entry n6113) is the text of
   **መንኰራኵር** (n6113: "subst.… rota, τροχός"). The form is ወ +
   the imperfect of **ኰነነ** (n6244: "I,2… judicare"; ይኰንን 13×
   canon) with the 3ms suffix, in flag 3's clause: "**and they
   judge him** before him, with sword and with fire". No wheel
   stands in the clause. Counter-gloss available: **"and they
   judge him" (n6244)**. Removed gloss begins: "(raro መንኵራኵር፡)
   subst.… Pl. መንኰራኵራት፡ rota , τροχός, Koh. 12,6…".
5. **ወዘኢይሰግድ (1 token: 1M 1:26, item 8's verse) — "and who
   does not worship" wearing the brief "to embrace".** Its live
   gloss (route `segmentation`, target ኢይሰግድ, no entry) is the
   brief "to embrace". The form is ወ + ዘ + ኢ + the subjunctive
   of **ሰገደ** (n3070: "I,1… Subj. ይስግድ፡, se prosternere…
   adorare (προσκυνεῖν)" — the entry presents the very stem
   ይስግድ), in flag 3's clause: "and who **does not worship**
   them, they bring him…". No embracing stands in the clause.
   Counter-gloss available: **"and who does not worship"
   (n3070)**. Removed gloss: the whole "to embrace" brief. (This
   form is the 3ms ይሰግድ; it is not the rejected ይሰግዱ chain.)
6. **ወያውዕይዎ (1 token: 1M 1:26, item 8's verse) — "and they
   burn it" wearing the entry for ዕግተት "besieging".** Its live
   gloss (route `segmentation`, target ያውዕይዎ, entry n7364) is
   the text of **ዕግተት** (n7364: "n. act. circumsessio,
   circummunitio") — and that entry's own citation contains our
   form ("ወኢረድኣ፡ ያውዕይዎ፡ F.N. 48"). The form is ወ + the
   imperfect of **አውዓየ** "to burn" (3× canon) with the 3ms
   suffix: "ወይበርብርዎ ንዋዮ ወያውዕይዎ ቤቶ በእሳት — and they plunder
   his goods **and burn** his house **with fire**". No besieging
   stands in the clause. Counter-gloss available: **"and they
   burn it" — MEDIUM** (the lexeme is canon-attested and the
   clause, with its own በእሳት, fixes the sense; no Dillmann
   headword row for አውዓየ was sighted in the CSV in this pass).
   Removed gloss begins: "n. act. circumsessio a) circummunitio :
   ወሶበ፡ ጸንዐ፡ ላዕሌሆሙ፡ ዕግተት፡…".
7. **ኃጢአቶሙ (5 tokens: 1M 20:4; 2M 12:4, item 4's neighbouring
   verse; 2M 15:12; 3M 4:22; 3M 9:30) — "their sins" wearing the
   entry for ሕብር "color".** Its live gloss (route
   `dillmann_body`, entry n757) is the text of **ሕብር** (n757:
   "subst.… color"). The form is **ኃጢአት** "sins" (43× canon)
   with the 3mpl suffix, and all five occurrences read "their
   sins": "ወይሠሪ ሎሙ ኃጢአቶሙ ወአበሳሆሙ — and he forgives them
   **their sins** and their iniquities" (2M 12:4); "ይበክዩ…
   በእንተ ኃጢአቶሙ ዘገብሩ — they weep because of **their sins**
   which they committed" (2M 15:12; the same at 3M 4:22); the same
   construction at 1M 20:4 and 3M 9:30. No color stands in any of
   the five clauses. Counter-gloss available: **"their sins" —
   MEDIUM, top of band** (the noun is canon-common and every
   clause fixes it; its Dillmann entry number was not sighted in
   this pass — the CSV probe found no headword row under ኃጢአት or
   ኃጥአ). Removed gloss begins: "subst. , m. et fem. , Pl. ሕበር፡
   et ሕብራት፡ color : ሕብሩ፡ እሳተ፡ ይመስል፡ 4 Esr. 14,41…".
8. **ለአለ (3 tokens: 2M 11:3; 2M 12:4, item 4's neighbouring
   verse; 2M 17:11) — "to those who" wearing the entry for ለዐለ
   "to be high".** Its live gloss (route `fold_dillmann`, target
   ለዐለ, entry n409) is the text of **ለዐለ** (n409: "I,1… altum,
   superiorem, excelsum esse"). The form is ለ + አለ "to those
   who" (አለ, the plural relative, glossed in this layer at 268
   tokens as እለ "who, which (pl.)"), and all three occurrences
   read so: "ወያፈቅሮሙ ለአለ ያፈቅርዎ — and he loves them, **those
   who** love him" (2M 12:4); "ከመ ይትአኰት ሰሙ ለአለ ይገብሩ ፈቃዶ —
   that his name be praised **by those who** do his will" (2M
   17:11); "አስተሥርየ ሎሙ ለአለ ሐመይዎ — he forgave them, **those
   who** had grieved him" (2M 11:3). No height stands in any of
   the three clauses. Counter-gloss available: **"to those who"**.
   Removed gloss begins: "I,1 [pro ለዐዐለ፡, ዐልዐለ፡ vid. gramm. §
   71 a, α עָלָה ascendit…".
9. **ኃይል (1 token: 3M 10:18, items 5/7's neighbouring verse) —
   "strength" wearing the entry for አስተላከፈ "to dash against
   each other".** Its live gloss (route `dillmann_body`, entry
   n13008) is the text of **አስተላከፈ** (n13008, a Leslau-note
   entry) — whose citations contain our form ("አስተላከፈ፡ በኃይል፡
   አፃብዒሁ።"). The form is the headword lexeme **ኃይል** "strength,
   power" itself: "ወእንዘ ብከ ኃይል ኢትጋደልከ — and while you have
   **strength**, you did not contend". The layer glosses the
   suffixed by-form ኃይለ "strength" from n4628 in the very next
   verse. No dashing stands in the clause. Counter-gloss
   available: **"strength"**. Removed gloss begins: "ʾastalākafa
   አስተላከፈ፡ ʾastalākafa IV,3 faire s'entre-choquer…".
10. **ኢይሰዱ (1 token: 1M 7:25, item 6's neighbouring verse) —
    "they are not sent forth" wearing the entry for ቤት
    "house".** Its live gloss (route `segmentation`, target ይሰዱ,
    entry n4114) is the text of **ቤት** (n4114: "subst.… domus,
    domicilium"). The form is ኢ + the subjunctive of **ሰደደ**
    (n3044: "I,1… Subj. ይስድድ፡ propellere, expellere, extrudere…
    ይሰዱከ፡ እምሰብእ፡ Dan. 4,22" — the entry presents ይሰዱ itself):
    "ዓቍረ ዝናም ከመ ኢይሰዱ ኀበ አዘዞሙ እግዚአብሔር — bind up the rain,
    so that they **are not sent forth** to where God commanded
    them". No house stands in the clause. Counter-gloss
    available: **"they are not sent forth" (n3044)**. Removed
    gloss begins: "subst. , m. et fem. , Pl. አብያት፡ domus ,
    domicilium , Matth. 2,11…".
11. **ኢይወርዱ (1 token: 1M 7:25, item 6's neighbouring verse) —
    "they do not come down" wearing the doubted II,1 subsection
    of ወረደ.** Its live gloss (route `segmentation`, target
    ይወርዱ, entry n562) is only the tail of the **ወረደ** entry:
    "II,1 fortasse: in pinguia pascua ire et pinguescere" — a
    subsection Dillmann himself marks "ut lectio haud satis
    firmata, ita perobscurus est hic locus". The form is ኢ + the
    I,1 imperfect of **ወረደ** (n6556: "I,1… descendere"), in the
    rain discourse of 1M 7:25: "ከመ ኢይወርዱ — so that they **do
    not come down**", parallel to "it is not possible that the
    dead rise until his time for resurrection comes". No fat
    pastures stand in the clause. The mechanism differs from the
    other flags — right lexeme, wrong stem-section — and is
    stated as such. Counter-gloss available: **"they do not come
    down" (n6556)**. Removed gloss begins: "II,1 fortasse: in
    pinguia pascua ire et pinguescere : (ለአባግዕ፡) ቦሙ፡ ልማደ፡…".
12. **ለትንሣኤ (1 token: 1M 7:25, item 6's neighbouring verse) —
    "for the resurrection" wearing the entry for ኰሰየ "to
    wound, divide".** Its live gloss (route `dillmann_body`,
    entry n6163) is the text of a cutting entry (n6163: "I,1…
    intransit. saucium esse… II) transit.: dividere,
    discindere"). The form is ለ + **ትንሣኤ** (n4810: "subst.…
    resurrectio mortuorum: Matth. 22,23; Joh. 5,29; Joh. 11,24",
    glossed in this layer at 53 tokens): "እም ከመ በጽሐ ጊዜሁ
    ለትንሣኤ — when his time **for the resurrection** has come".
    No wounding or dividing stands in the clause. Counter-gloss
    available: **"for the resurrection" (n4810)**. Removed gloss
    begins: "I,1, rarius I,2, Subj. I,1 ይኵሲ፡ [referendum videtur
    ad familiam radicum חָצָה, קָצָה…".
13. **እምኅበ (1 token: 1M 7:25, item 6's neighbouring verse) —
    "from where" wearing the entry for አዕየየ "to show".** Its
    live gloss (route `segmentation`, target ኅበ, entry n12295)
    is the text of **አዕየየ** (n12295, a Leslau-note entry) —
    whose citation contains our segment ("ወሶበ፡ ገብአ፡ ቅዱስ፡ ኅበ፡
    ማኅደሩ፡"). The form is እም + ኀበ "from where": "ቃለ እግዚአብሔር
    አምጽአ ለኵሉ እምኅበ አልቦ — the word of God brought everything
    **from where** there is nothing (into being)". No showing
    stands in the clause. Counter-gloss available: **"from
    where" — MEDIUM** (the composition is proven, but the base
    form ኀበ itself stands gloss-NULL at 103 tokens in this
    layer, route `dillmann_headword_ambiguous`, so the counter
    rests on the composition and the clause alone). Removed gloss
    begins: "ʾaʿyaya v. causative form of ዐየየ; ወሶበ፡ ገብአ፡ ቅዱስ፡
    ኅበ፡ ማኅደሩ፡…".
14. **እሙታን (2 tokens: 2M 14:36, item 10's neighbouring verse;
    2M 15:1) — "from the dead" wearing the entry for ግሑሥ "one
    who withdrew".** Its live gloss (route `dillmann_body`,
    entry n8290) is the text of **ግሑሥ** (n8290: "part. is qui
    declinavit, recessit, discessit") — and that entry's own
    citation contains our form in our sense: "ተስፋ፡ ጻድቃን፡
    በእንተ፡ ትንሣኤነ፡ (እሙታን፡) ዘግሑሥ፡ እምነ፡ ሐሰት፡ F.N. 22 — the
    hope of the righteous concerning our resurrection **(from
    the dead)**, which is far from falsehood". The form is እም +
    ሙታን "the dead" (ሙታን glossed in this layer at 26 tokens),
    and both occurrences read "from the dead": "ወተአምረ ከመ
    ትትነሣእ እሙታን — and you know that you will rise **from the
    dead**" (2M 14:36); "ሶበ ርእዩ ከመ ተንሥኡ እሙታን — when they saw
    that they had risen **from the dead**" (2M 15:1). No
    withdrawing stands in either clause. Counter-gloss available:
    **"from the dead"**. Removed gloss begins: "part. is qui
    declinavit , recessit , discessit : ዐላውያን፡ እለ፡ ርሑቃን፡
    ወግሑሣን፡ እምኔከ፡ Dan. apocr. 3,8…".
15. **እምውታን (3 tokens: 2M 14:7; 2M 14:35, item 10's verse; 2M
    16:2) — "from the dead" wearing the entry for ሕይወት
    "life".** Its live gloss (route `dillmann_body`, target
    ሕይወት, entry n944) is the text of **ሕይወት** (n944: "m. et
    fem. vita") — the opposite pole of the clause's sense. The
    form is እም + ውታን, the by-form of ሙታን (flag 14's lexeme,
    standing in the adjacent verse at 2M 14:36), and all three
    occurrences read "from the dead": "ኢንትነሣእ እምውታን — we do
    not rise **from the dead**" (the Sadducees, 2M 14:7);
    "ትትነሣእ እምውታን — you will rise **from the dead**" (2M
    14:35); "ትንሣኤ ምውታን… ትትነሥእ እምውታን — the resurrection of
    the dead… you will rise **from the dead**" (2M 16:2). No
    life stands in any of the three clauses. Counter-gloss
    available: **"from the dead" — MEDIUM, top of band** (the
    by-form ውታን is not separately attested; the three clauses
    and the adjacent-verse doublet እሙታን fix it). Removed gloss
    begins: "(nonnumquam, ut in Liturgiarum ed. rom., ሒወት፡), m.
    et fem. vita : ይኄይስ፡ መዊት፡ እመራር፡ ሕይወት፡ Sir. 30,17…".
16. **ወዕፄያት (1 token: 2M 9:1, item 14's neighbouring verse) —
    "and worms" wearing the entry for ቃህም "ants".** Its live
    gloss (route `dillmann_body`, entry n3173) is the text of
    **ቃህም** (n3173: "subst.… formicarum species; μύρμηξ") — and
    that entry's own citation contains our form ("ንሬእዮ፡ ለሰብእ፡
    ከመ፡ ቃህም፡ ወዕፄያት፡ μύρμηκας Chrys. Ta. 16"). The form is ወ +
    the plural of **ዕፄ** (n7428: "subst.… vermis"), whose
    singular stands glossed in the same clause: "ወትከውን ዕፄ
    ወዕፄያት ውስተ መቃብሪከ — and you will become a worm **and
    worms** in your grave". Counter-gloss available: **"and
    worms" (n7428)**. Removed gloss begins: "et ቅህም፡ subst. ( m.
    Prov. 6,6), coll. et sing., formicarum species; μύρμηξ,
    ተመየጥ፡ ኀበ፡ ቃህም፡…".
17. **መቃብሪከ (1 token: 2M 9:1, item 14's neighbouring verse) —
    "your graves" wearing the entry for አተወ "to come home".**
    Its live gloss (route `dillmann_body`, entry n5674) is the
    text of **አተወ** (n5674: "I,1… domum venire vel ire vel
    abire"). The form is the plural of **መቅበርት** (n3427:
    "subst.… Pl. መቃብር፡, sepulchrum" — the entry presents the
    plural መቃብር itself) with the 2ms suffix, in flag 16's
    clause: "ውስተ መቃብሪከ — in **your grave**". No coming home
    stands in the clause. Counter-gloss available: **"your
    graves" (n3427)**. Removed gloss begins: "I,1 [אָתָה ܐܶܬܳܐ
    أَتَا et أَتَى] Subj. ይእቱ፡… domum (vel in patriam) venire…".
18. **ለተድላ (1 token: 3M 10:20, items 5/7's neighbouring
    verse) — "for the delight of" wearing the entry for ተፀምደ
    "to be yoked".** Its live gloss (route `dillmann_body`,
    entry n9673) is the text of **ተፀምደ** (n9673: "III,1 jungi
    curru, alligari, subjungi jugo"). The form is ለ + **ተድላ**
    (n7813: "subst.… affluentia rerum bonarum, fortunae,
    prosperitas, felicitas", 17× canon): "ወአኮ ለተድላ ዘበዓለም
    ለመባልዕት ጥዑማት — and not **for the delight of** the world,
    for eating delicacies". No yoke stands in the clause.
    Counter-gloss available: **"for the delight of" (n7813) —
    MEDIUM** (n7813's pulled text runs to preparation, decorum
    and prosperity; the pleasure sense is the clause's, fixed by
    the delicacies parallel). Removed gloss begins: "III,1 jungi
    curru, alligari , subjungi jugo, c. በ፡ jugi Kuf. p. 135;
    ተፀምደ፡ ታሕተ፡ አርዑተ፡ ኀጢአት…".
19. **ወአጋግ (1 token: 1M 6:27, item 13's neighbouring verse) —
    the name Agag wearing the entry for ጋጋ "iron collar".** Its
    live gloss (route `canon_stem`, target አጋግ, entry n8711) is
    the text of **ጋጋ** (n8711: "subst.… vinculum (ferreum) jugo
    simile… collare ferreum"). The form is the proper name, in
    the Samuel–Saul narrative that item 13's verse continues:
    "ወአጋግ ንጉሥ አማሌቅ በጸጋሙ — **and Agag**, king of Amalek, at
    his left" — its verse-mates ሳሙኤል, ሳኦል and አማሌቅ are all
    name-glossed in this layer. No collar stands in the clause.
    Counter-gloss available: **"and Agag"** (proper name; compare
    አማሌቅ's name entry n11024 in the same verse). Removed gloss
    begins: "et ጋጋ፡ subst. ( m. ), Pl. ጋጋት፡ [גָּג tectum ]
    vinculum ( ferreum ) jugo simile…".
20. **ትዘብጥ (1 token: 1M 7:3, item 12's neighbouring verse) —
    "you strike" wearing the entry for ትዘብጥ "jubilation".**
    Its live gloss (route `dillmann_body`, entry n7763) is the
    text of the homograph noun (n7763: "subst. jubilatio,
    jubilum, laetus clamor, ἀλαλαγμός"). The form is the 2ms
    imperfect of **ዘበጠ** (n7600: "I,1… Subj. ይዝብጥ፡ verberare,
    percutere, plagas infligere"): "በከመ አንተ ትዘብጥ ዘችንገለ
    ምሕረት ለእለ ይገብሩ አበሳ — as **you strike** without mercy
    those who commit sin" — and the next clause's ዘይዘብጠከ "who
    strikes you" is glossed in this layer from n7600 itself. No
    jubilation stands in the clause. Counter-gloss available:
    **"you strike" (n7600)**. Removed gloss begins: "subst.
    jubilatio , jubilum , laetus clamor , ἀλαλαγμός Ps. 43,14…".
21. **አስሐትኮሙ (1 token: 3M 1:23, item 9's neighbouring verse)
    — "you led them astray" wearing the entry for ተአመነ "to
    trust".** Its live gloss (route `kit_ruling_variant`, target
    አስሐትዎሙ, entry n5472) is the text "III,2 confidere,
    fiduciam ponere" — the sense of the variant's other lexeme
    (Jes. 10,20's አስሐትዎሙ "those who trusted"). The form is
    **አስሐተ** (n2492: "II,1 errare vel oberrare facere… in
    errorem inducere, seducere") with the 2mpl suffix: "ወለእመ
    አንተ አስሐትኮሙ ይትኰነኑ ምስሌከ — and if **you led them
    astray**, they will be judged with you". The layer glosses
    the same lexeme's ዘአስሐቶ from n2492 at 2M 9:2. No trusting
    stands in the clause. Counter-gloss available: **"you led
    them astray" (n2492) — MEDIUM, top of band** (the
    variant-pair shape አስሐትዎሙ/አስሐትኮሙ is what misled the
    machinery; the clause and the layer's own n2492 use fix the
    lexeme). Removed gloss: the whole "III,2 confidere,
    fiduciam ponere : ኢይትኤመንዎሙ፡…" text.
22. **አእምርኩ (1 token: 2M 14:29, item 3's neighbouring verse)
    — "I know" wearing the entry for ልዑል "exalted".** Its live
    gloss (route `kit_ruling_segmentation`, entry n414) is the
    text of **ልዑል** (n414: "part. excelsus, altus, editus").
    The form is the 1cs of **አእመረ** (n5446: "II,1 cognoscere,
    nosse, scire"): "**አእምርኩ** ከመ ይትነሥኡ ምውታን — **I know**
    that the dead will rise", opening the resurrection discourse
    of 2M 14:29–36. No height stands in the clause. Counter-gloss
    available: **"I know" (n5446)**. Removed gloss begins: "part.
    excelsus , altus , editus , sublimis , superior , summus…".
23. **ለወጺእ (1 token: 1M 7:24, item 6's verse) — "for the going
    out" wearing the entry for አዘዘ "to command".** Its live
    gloss (route `dillmann_body`, target አዘዘ, entry n5841) is
    the text of **አዘዘ** (n5841: "I,2… potentem esse, dominari…
    imperare, jubere"). The form is ለ + ወጺእ, the nomen of
    **ወፅአ** (n6870: "I,1… exire, egredi"), in item 6's
    childbirth simile: "ወአልጸቀ ለወጺእ ዘውስተ ከርሣ — and it
    presses **for the going out** of what is in her belly". No
    commanding stands in the clause. Counter-gloss available:
    **"for the going out" (n6870) — MEDIUM, top of band** (the
    nomen ወጺእ is not separately entered in the CSV; the verb
    entry and the clause fix it). Removed gloss begins: "I,2
    [significatione tantum non etymo differt ab ዐዘዘ፡…] potentem
    esse , dominari…".
24. **ወአልጸቀ (1 token: 1M 7:24, item 6's verse) — "and it
    presses toward" wearing a Leslau note on ሥጉር "ensnared".**
    Its live gloss (route `dillmann_body`, entry n13559) is a
    Leslau note on **ሥጉር** ("śǝgur «attrapé, pris au piège»") —
    whose quoted text contains our form ("ወአንተሰ፡ እምድኅረ፡
    ረሳዕከ፡ ወአልጸቀ፡ ለመዊት፡"). The form is ወ + the causative of
    **ለጸቀ** (n470: "I,1… adhaerere, conjunctum vel affixum
    esse"), in item 6's simile: the womb in labour "**presses
    toward** the going out of what is in her belly" (flag 23).
    No snare stands in the clause. Counter-gloss available:
    **"and it presses toward" (n470) — MEDIUM** (the root is a
    headword and the labour frame fixes the direction of the
    sense; the exact display brief is interpretive). Removed
    gloss begins: "śǝgur ሥጉር፡ śǝgur «attrapé, pris au piège».
    Texte et référence: ወአንተሰ፡ እምድኅረ፡ ረሳዕከ፡ ወአልጸቀ፡…".
25. **ማኅፀና (3 tokens: 1M 7:24, item 6's verse; 2M 14:31; 2M
    14:32) — "her womb" wearing the entry for ጠልቀ "to be
    defiled".** Its live gloss (route `dillmann_body`, entry
    n8771) is the text of **ጠልቀ** (n8771: "I,1… oblini i.e.
    contaminari, inquinari") — and that entry's own citation
    contains our form in our sense: "ὁ Λόγος ኢጠለቀ፡ ኀዲሮ፡ ውስተ፡
    ማኅፀና፡ οὐκ ἐμιάνθη οἰκήσας — the Word was not defiled,
    dwelling in **her womb**" (Proclus, in Cyr.). The form is
    **ማኅፀን** "womb" with the 3fs suffix, and all three
    occurrences are the identical childbirth collocation:
    "ብእሲት ኢትክል ዓፂወ ማኅፀና — a woman cannot hold back **her
    womb**" (1M 7:24; the same at 2M 14:31 and 2M 14:32, where
    this layer's own ruling on ዓፂወ already renders the phrase
    "to shut/hold back (her womb)"). No defilement stands in
    any of the three clauses. Counter-gloss available: **"her
    womb" — MEDIUM, top of band** (the three clauses, the
    citation's own sense, and the layer's ዓፂወ ruling fix it;
    the lexeme's Dillmann headword row was not located in the
    CSV in this pass — the nearest row, ማሕፀንት n1016, is a
    different word, "deposit, pledge"). Removed gloss begins:
    "et ጠልቀ፡ I,1 [vicina sunt طَلَا illevit , inunxit…] oblini
    i.e. contaminari , inquinari : ὁ Λόγος ኢጠለቀ፡…".
26. **ይዘብጣ (1 token: 2M 14:29, item 3's neighbouring verse) —
    "he beats down (rain)" wearing the entry for አነኀ "to
    stretch out".** Its live gloss (route `dillmann_body`,
    entry n5075) is the text of **አነኀ** (n5075: "II,1; Imperf.
    ያነውኅ፡… tendere, extendere, protendere") — a paradigm our
    form cannot belong to (its consonants are ነኅ, ours ዘብጥ).
    The form is the imperfect of **ዘበጠ** (n7600, flag 20's
    entry) with the accusative ending, in item 3's simile chain:
    "ወበከመ ታወፅዕ ምድር ሣዕረ ሶበ ይዘብጣ ዝናም — and as the earth
    brings forth grass when **he beats down** rain". No
    stretching stands in the clause. Counter-gloss available:
    **"he beats down (rain)" (n7600) — MEDIUM** (the worn entry
    is certainly wrong; the counter rests on the root and the
    rain clause, the subject being unexpressed). Removed gloss
    begins: "(pro አነኀ፡), rarius አኖኀ፡), II,1; Imperf. ያነውኅ፡;
    Subj. ያኑኅ፡… tendere , extendere…".

Adjacency notes (verse-mates and near forms, not flags):
**ታውጽኦ** (1 token at 3M 2:22, gloss NULL, route `fold_canon`,
target ታውፅኦ — item 1's verse-mate and the same-verse parallel
that fixes item 1's causative frame; it is items 2/3's sibling
form in the ጽ spelling); **ትሬኢ** (5 tokens, gloss NULL — item
10's uncompounded base, standing at [2] of item 10's own verse;
it awaits its own place in the walk and no chain from item 10 to
it is recorded); **ወአድኅንክሙ** (2M 12:5, gloss NULL, route
`canon_stem`) and **ወአድኅነክሙ** (2M 12:6, gloss NULL) — item 4's
verse-mates, the same n8025 lexeme with suffixes, themselves
unsettled; **ወታገብዓከ** (1 token, gloss NULL — the recorded
chain form whose target is item 6; see the cascade note there);
**ማኅፀንታ** (1 token at 1M 7:24, gloss NULL — item 6's object,
the -ታ by-form of flag 25's lexeme, itself unglossed);
**ዚአከ** (23 tokens, gloss NULL — a frequent verse-mate in items
1–3's discourse, awaiting the walk); **ታወፅዕ** (2 tokens at 2M
14:29 and 2M 14:32, gloss NULL, route `fold_canon` — item 3's
same-chapter parallels, see item 3).

**Open questions, not flags.** (a) **ትሰት** (1M 13:19) is item 11
below — held, not flagged: it carries no gloss to correct. (b)
**ትቀሥሮ** (1M 7:4) is item 12 below — held on the same terms.
No other open question arose in this batch's verses; ዋሲ (2M 4:18)
stands as left by the 2026-12-19 research round and nothing here
touches it.

---

## 1. ታወርደ — 3M 2:22 (1 token; index 210)

**Recommendation: "you bring (him) down" — MEDIUM, top of band.**
Target: the causative stem of ወረደ, entry 6556.

The verse: "አንተ ተፃረርካሁ እምትካት ለየዋህ ልሕኵት ከመ ታወርደ ውስተ ሞተ
ዚአከ ሲኦል ወከመ ታውጽኦ እምፍቅረ አምላኩ — you have been his enemy
from of old, toward the weak creature, **bringing him down** into
the death of your Sheol, and bringing him out from the love of his
God". The preceding verse is a chain of 2ms causatives addressed
to the same "you" (አርኃቃሁ "you distanced him", አውፆዕካሁ "you
expelled him", አኀደጋሁ "you made him forsake" — flag 2), and the
second half of our own verse is the parallel causative ታውጽኦ
(gloss-NULL, adjacency above). **ወረደ** (n6556: "I,1… Subj.
ይረድ፡, descendere") in its causative gives "bring down"; the
form is ታ (2ms) + the causative stem. Stated limits: the exact
string is canon 0× with no Dillmann headword or body hit; the
causative (II,1) section of n6556 was not sighted in the entry
text pulled in this pass; and the form carries no overt object
suffix — the "(him)" is supplied by the 2:21 chain, whose verbs
all carry -ሁ. The bulk run's other one-edit candidates (ተወርደ,
ታወርሱ, ታወርስ) offer no sense here.

## 2. ታወጽኦ — 2M 16:8 (1 token; index 211)

**Recommendation: "she brings forth" — MEDIUM, top of band.**
Target: the causative stem of ወፅአ, entry 6871.

The verse: "ከማሁ ምድርኒ ታወጽኦ በዘዘርአ እግዚአብሔር ታበቍል ነፍሰ
ወሥጋ — so also the earth **brings forth** that which God sowed;
it makes soul and body sprout…". **አውፅአ** (n6871: "II,1 exire
facere vel jubere… educere… ejicere, expellere", the causative of
**ወፅአ** n6870 "exire, egredi" — whose headword line itself
carries the variant "et ወጽአ") is the lexeme; the subject ምድር
(fem.) fixes the ታ- as 3fs. The preceding verse ends with the
same verb in the 3ms: "ወያወፅ ፍሬ — and it brings forth fruit"
(glossed in this layer, route `pace_high`). **The doublet
question, answered plainly:** items 2 and 3 (ታወጽኦ with ጽ here,
ታወፅኦ with ፅ at 2M 14:30) are spelling doublets of one form —
but they stand in **different verses**, so the same-verse doublet
rule does **not** fire, and neither item borrows the other's
grade. What keeps this at MEDIUM, top of band: the exact string
is canon 0× and unattested in Dillmann, and the final -ኦ admits
two analyses (3ms object suffix; plene imperfect ending), though
both give the same lexeme, person and sense. The bulk run's other
candidates (ታመጽኦ, ታወጽሕ, ወታወጽኦ…) offer no competing sense.

## 3. ታወፅኦ — 2M 14:30 (1 token; index 212)

**Recommendation: "she brings forth" — MEDIUM, top of band.**
Target: the causative stem of ወፅአ, entry 6871.

The verse: "ወከመ ታወፅኦ ርጥብት ዕፅ ቈፅለ ሶበ አርወያ ለምድር ዝናመ —
and as **[the earth] brings forth** the sap of a tree, a leaf,
when rain waters the earth…". The subject is carried from the
preceding verse's simile, where the same verb stands twice in
the chapter in the ዕ-final by-form: "ታወፅዕ ምድር ሣዕረ — the earth
brings forth grass" (2M 14:29, gloss-NULL) and "ምድርኒ ታወፅዕ —
the earth too brings forth" (2M 14:32, gloss-NULL). Entry and
analysis as item 2 (n6871). **Doublet status as item 2:** the
ጽ/ፅ pair is cross-verse, not same-verse; the rule does not fire.
Stated limits: exact string canon 0×, no Dillmann hit; the -ኦ
ambiguity of item 2; the same-chapter parallels are themselves
gloss-NULL, so the corroboration is contextual and paradigmatic,
not from a settled sibling — which is why this grades MEDIUM,
top of band, and not higher.

## 4. ታድኅኑ — 2M 12:5 (1 token; index 213)

**Recommendation: "you save" — HIGH.** Target አድኅኑ, entry 8025.

The verse: "ወአርትዑ ነፍስክሙ ለአግዚአብሔር ወተመሰሎ ቦቱ ከመ ታድኅኑ
ነፍስክሙ ወአድኅንክሙ እምእደ ፀርክሙ አመ ዕለተ ምንዳቤክሙ — and direct
your souls to God and imitate him in this, **that you save** your
souls; and he saved you from the hand of your enemy in the day of
your affliction". The lexeme is **አድኀነ** (n8025: "II,1
liberare, servare, eripere, salvare"), verified in the 2026-12-19
open-questions research round: the entry presents the suffixed
stem in both spellings — "ስእኑ አድኅኖ Job 4,20" and "**አድኅኑ**
ግፉዐ Jes. 1,17" — and አድኅኑ is 2× canon. Our form is that
presented stem with the proven 2mpl subjunctive prefix ታ-, and
the same verse's second half (ወአድኅንክሙ "and he saved you",
gloss-NULL) fixes the lexeme in the clause. This is lexicon
attestation for the stem in the entry's own citations plus a
proven affix — HIGH under the standing discipline. Stated limit:
the exact string ታድኅኑ is canon 0× and is not a headword. The
bulk run's other candidates (ታድኅና, ትድኅኑ, ድኅኑ…) are the same
lexeme in other shapes and offer no competing sense.

## 5. ታድክም — 3M 10:19 (1 token; index 214)

**Recommendation: "you weaken" — HIGH.** Target አድከመ, entry
8099.

The verse: "ወእንዘ ብከ ፅንዕ ኢጾምከ ወኢጸለይከ ከመ ታድክም ኃይለ
ውርዝውትከ ዘበሥጋ — and while you had severity, you did not fast
and did not pray, **to weaken** the strength of your fleshly
youth". **አድከመ** (n8099: "II,1… fatigare, defatigare…
infirmare, debilitare, languidum reddere") presents the very
collocation: "ያደክም፡ ኀይሎ፡ Sir. 38,30" and the 2ms form itself
with a suffix: "ከማሁ፡ ታደክሞ፡ ብእሲት፡ Sir. 25,20". Our form is
ታ (2ms subjunctive) + the stem ድክም (I,1 **ደክመ** n8098
presents "Subj. ይድክም፡"). Stem presented in the entry in the
exact person shape, object identical to the entry's own citation
— HIGH. Stated limit: the exact string is canon 0× and not a
headword. The bulk run's other candidates (መድክም, ትድክም,
ይድክም) are the same lexeme in other shapes.

## 6. ታገብዓ — 1M 7:24 (1 token; index 215)

**Recommendation: "she will give back" — MEDIUM, top of band.**
Target: the causative stem of ገብአ, entry 8455. **Cascade
expected if settled** (below).

The verse: "አመ ትንሣኤ ሙታን እስመ ምድር ታገብዓ ማኅፀንታ ዘተሠይመ
ላዕሌሃ በከመ ብእሲት ኢትክል ዓፂወ ማኅፀና — at the resurrection of
the dead, for the earth **will give back** her womb['s charge]
that was appointed upon her, as a woman cannot hold back her
womb when the time to give birth has come…". **ገብአ** (n8455:
"I,1… recedere, reverti, redire") in its causative is "bring
back, restore, give back" — the reading this layer itself
applied at batch 39 (ወአግብኦሙ "and he brought them back",
n8455). The subject ምድር (fem.) fixes ታ- as 3fs; the object is
ማኅፀንታ (gloss-NULL, adjacency above), flag 25's lexeme. Stated
limits: the exact string is canon 0× with no Dillmann headword or
body hit; the final radical writes ዓ for the root's አ — a real
orthographic step, stated plainly; and the causative sense rests
on the entry as the layer has already used it, the pulled I,1
text running to "return" intransitive. **Cascade:** ወታገብዓከ
(1 token, gloss-NULL) is recorded with target ታገብዓ
(chainsB[445]; R2[336]) — under the approved recorded-target
class it would gain by composition (ወ + this gloss + ከ) if item
6 settles: **+1 form / +1 token** beyond the batch's own count.
The bulk run's other candidates (ታገብኡ, ታገብኢ, ታገብኦ) are the
same stem in other endings.

## 7. ታግርር — 3M 10:19 (1 token; index 216)

**Recommendation: "you subdue" — HIGH.** Target አግረረ, entry
8378.

The verse (item 5's verse, second member): "ወከመ ታግርር ርእሰከ
ለጽድቅ ወአኮ ለአድልዎ ሥጋ ዘበዓለም — and **to subdue** your head to
righteousness, and not to the pleasure of the flesh that is in
the world". **ገረረ** (n8376) presents "Subj. ይግርር፡" for the
stem ("se submittere, se subjicere"), and its causative
**አግረረ** (n8378: "II,1 subjicere imperio… subigere, perdomare,
domare") presents the ታ- forms in its own citations:
"ታገርረከ፡ ምሕረተ፡ እግዚአብሔር፡ Rom. 2,4" and "እስከ፡ ታገርራ፡
ለነፍሱ፡ Sir. 4,17". Our form is the 2ms subjunctive with the
transitive object ርእሰከ "your head", parallel to item 5's
causative in the same verse. Stem presented in the entry in the
exact prefix shape — HIGH. Stated limit: the exact string is
canon 0× and not a headword. The bulk run's other candidates
(ታሠርር, ታሥርር) offer no sense with an object "your head" before
ለጽድቅ.

## 8. ትምይንቱ — 1M 1:26 (1 token; index 217)

**Recommendation: "his craftiness" — HIGH.** Target ትምይንት,
entry 1569.

The verse: "ወውእቱሰ በእከየ ትምይንቱ ፈነወ ሐራሁ እለ ያስተሐይጹ ውስተ
ኵሉ መንግሥቱ — and he, because of **his craftiness**, sent his
troops who search throughout all his kingdom…" (the persecution
clause of flags 3–6 follows). **ትምይንት** is a Dillmann headword
(n1569: "subst. astutia, versutia, calliditas, fraus, insidiae,
πανουργία 1 Cor. 3,19; 2 Cor. 4,2; Luc. 20,23; δόλος Job 13,16")
and stands 2× canon; ours adds the proven 3ms suffix -ኡ
(ትምይንት + ኡ → ትምይንቱ). Headword attestation for the stem plus a
proven suffix — HIGH, the batch-41 item-5 shape exactly. Stated
limit: the exact suffixed string is canon 0×. The bulk run's
other candidates (ትምይንተ, ትምይንት, ትዕይንቱ) are the same noun in
other shapes or offer no sense.

## 9. ትሣቀዩ — 3M 1:24 (1 token; index 218)

**Recommendation: "they will be tormented" — MEDIUM, top of
band.** Target ሣቀየ, entry 1831.

The verse: "ወአልብክሙ ኑፃዕ እስከ ለዓለመ ዓለም ወእለ ስሕቱ ብከ ውስተ
ኵነኔ ደይን አላ ትሣቀዩ ውስተ እሳት እስከ ለዓለመ ዓለም — and you have
no escape for ever and ever; and those who erred in you are in
the judgment of condemnation, but **they will be tormented** in
fire for ever and ever". **ሣቀየ** (n1831: "I,3… affligere,
vexare, male habere, aspere tractare, cruciare (plerumque
θλίβειν vel κακοῦν)… saepissime de cruciatibus martyrum") is the
lexeme, and the clause's subject (እለ ስሕቱ, 3mpl) and its fire
fix person and sense. Stated limits, plainly: the classical 3mpl
imperfect would write ይሣቀዩ — ours writes ት- for ይ-, a step
stated here (the bulk run's candidate list itself offers
ይሣቀዩ); the exact string is canon 0× with no Dillmann hit; and
ሣቀየ itself is canon 0× in the local canon copy though a full
headword. Context fixes the rest, which is MEDIUM, top of band —
not higher.

## 10. ትሬኢዮሙ — 2M 14:35 (1 token; index 219)

**Recommendation: "you see them" — HIGH.** Target ርእየ, entry
2239.

The verse: "አሜሃ ትሬኢ ከመ ትትነሣእ እምውታን ወታነክር በኵሉ ምግባሪከ
ዘገበርከ አንተ በዲበ ምድር ወሶበ ትሬኢዮሙ ጽሑፋነ ቅድመ አዕይንቲከ — then
**you will see** that you rise from the dead, and you will marvel
at all your deeds which you did on earth, and when **you see
them** — the writings — before your eyes…". **ርእየ** (n2239:
"I,1… Imperf. ይሬኢ፡… videre") presents the imperfect stem ሬኢ
(ይሬኢ 46× canon); the uncompounded 2ms form ትሬኢ stands at [2]
of this very verse (gloss-NULL, adjacency above), and ours adds
the proven 3mpl object suffix -ኦሙ with the regular glide
(ትሬኢ + ኦሙ → ትሬኢዮሙ), its object ጽሑፋነ "the writings"
following. Base form in the same verse, stem presented in the
entry, suffix proven — HIGH. Stated limit: the exact string is
canon 0× and not a headword; ትሬኢ itself remains for its own
place in the walk. The bulk run's other candidates (ትሬስዮሙ,
ትሬእዮሙ) are the same lexeme misspelled or offer no sense.

## 11. ትሰት — 1M 13:19 (1 token; index 220)

**Recommendation: HOLD.** No gloss proposed.

The verse is the wilderness-stations indictment: "ወለቀዳሚኒ
እንዘ ሀሎ ሙሴ ገብረ እግዚአብሔር ወአምዓዕክምዎ በኮረብ ወበኀበ ማየ ትሰት
ወበደብረሲና ወበአማሌቅ — and the first ones, while Moses was the
servant of God — you angered him at Horeb, and at the place of
the water of ትሰት, and at Mount Sinai, and at Amalek". The
form's live row is route `segmentation` with recorded target ሰት
and gloss NULL — the machinery's own segmentation (ት + ሰት) was
never glossed. What the evidence does and does not support: the
slot, between Horeb and Sinai in a list whose other members are a
place, a mountain and a people, would fit a proper name (the
water of Massah is the Exodus parallel that suggests itself);
but **no name or noun ትሰት/ሰት is attested in any source
reached** — Dillmann has no headword ሰት (the string occurs only
inside the citations of ስማዝ n2558 and ስት n2766), the exact form
is canon 0× (the bare ሰት is 1× canon, unlocated), and the bulk
run offers twenty-three competing one-edit targets (ሀሰት, ሐሰት,
ሰት, ትሰሪ, ትካት…), none unique and none verifiable. Missing
evidence, stated exactly: a lexicon attestation for ሰት/ትሰት as
noun or name, or a second witness to the station list; Leslau
CDG is unchecked (no OCR copy located). The form holds,
unglossed, until one of those arrives.

## 12. ትቀሥሮ — 1M 7:4 (1 token; index 221)

**Recommendation: HOLD.** No gloss proposed; the hold is the
recommendation.

The verse: "ወበከመ አንተ ትቀሥሮ ለዘኢተጋነየ ለከ ወኢያብአ አምኃ ለከ
ወአንተ ለምንት አምኃ ኢታበውዕ ለእግዚአብሔር — and as you ትቀሥሮ the
one who did not submit to you and did not bring you a kiss, why
do you not bring a kiss to God?" The discourse frame (1M 7:2–5)
is a tyrant who rages at his servants (item 15), strikes without
mercy (flag 20) and demands to be feared — a punishment verb
fits the slot, and the bulk run's candidates point at a stem
ቀሥፍ- (ትቀሥፊ, ትቀሥፍ). But **no verb ቀሥፈ or ቀሥረ is attested
in any source reached**: Dillmann carries only the noun
**ቀሥፍ** (n3294: "subst. quidquid foris est — what is outside"),
which cannot fill a verb slot with a personal object; the exact
form is canon 0× with no headword or body hit; and the -ኦ ending
(object suffix? plene ending?) cannot be resolved without the
stem. Missing evidence, stated exactly: a lexicon attestation
for a verb ቀሥፈ/ቀሥረ "to flay, strip, punish" (Leslau CDG is
the unchecked avenue — no OCR copy located in this pass or in
the 2026-12-19 open-questions round), or a parallel passage.
The form holds, unglossed, with በጎድ and item 11.

## 13. ትቅል — 1M 6:28 (1 token; index 222)

**Recommendation: "you slay" — MEDIUM, top of band.** Target
ቀተለ, entry 3450.

The verse is Samuel's indictment of Saul: "ወይቤሎ ለምንት ተዓውር
ተዓውርኮ ለእግዚአብሔር ዘአዘዘከ ከመ ትቅል ሰብአ ወእንስሳ — and he said
to him: Why did you disobey, you disregarded God who commanded
you **to slay** men and cattle?" **ቀተለ** (n3450: "I,1…
Subj. ይቅትል፡, occidere, interficere, necare, trucidare") is the
lexeme — the 1 Samuel 15 frame (Samuel, Saul, Agag at his left
in the preceding verse, Amalek) fixes it: the command was the
utter destruction of Amalek, man and beast. The formal step is
stated plainly: ours writes ትቅል for the subjunctive ትቅትል — one
letter (the second ት) dropped — but the bulk run's candidate
field is crowded (ሐቅል, ቅል, ትቅትል, ትከል… eighteen targets), so
the one-edit route is not unique and HIGH is not claimed; the
entry's presented subjunctive stem and the narrative frame carry
it to the top of MEDIUM. Stated limits: the exact string is
canon 0× with no Dillmann hit, and the 1M draft (chapters 1–7)
was not relied on for corroboration.

## 14. ትተልወከ — 2M 9:2 (1 token; index 223)

**Recommendation: "follows you" — HIGH.** Target ተለወ, entry
4221.

The verse: "ወዓዲ ሲኦል ትተልወከ ወለእለ ይገብሩ ምግባረ ዚአከ — and
Sheol, moreover, **follows you**, and those who do your deeds…".
**ተለወ** (n4221: "I,1… Subj. ይትሉ፡… adhaerere, adhaescere…
sequi") presents the suffixed-stem shape in its own citation:
"ትተሉ፡ ነፍሶሙ፡ ኀቤየ፡ Kuf. 1". Our form is that stem in the 3fs
(the subject ሲኦል is fem.) with the proven 2ms suffix -ከ:
ትተልወ + ከ. Stem presented in the entry, both affixes proven,
subject fixing person and gender — HIGH. Stated limit: the exact
string is canon 0× and not a headword (ትተሉ in the entry is the
mpl shape). The bulk run's other candidates (ትተልወኒ,
ንተልወከ) offer no competing sense.

## 15. ትትመዓዖሙ — 1M 7:2 (1 token; index 224)

**Recommendation: "you are angry with them" — HIGH.** Target
ተምዕዐ, entry 1518.

The verse: "በከመ አንተ ትትመዓዖሙ ለአግብርቲከ ወሥሉጥ እንተ ዲቤሆሙ
ከማሁ ለከኒ ሀሎ ዘይትመዓዓከ ወሥሉጥ ዲቤከ — as **you are angry with**
your servants and have dominion over them, so there is one who
is angry with you and has dominion over you". The lexeme is
**ተምዕዐ** (n1518: "III,1 irasci, ira ardere, succensere"), whose
entry presents the very 2ms form: "ሶበ፡ ትትመዓዕ፡ ተዘከር፡ ዕለተ፡
ሞትከ፡ Sir. 18,24" (ትትመዓዕ 3× canon) — and the verse's own
second half carries the 3ms sibling ዘይትመዓዓከ, glossed in this
layer from n1518 itself. Ours is that presented form with the
proven 3mpl object suffix (ዓ + ኦሙ written ዓዖሙ), its object
phrase ለአግብርቲከ "your servants" following. Form presented in
the entry, sibling glossed in the same verse, suffix proven —
HIGH. Stated limit: the exact string is canon 0× and not a
headword. The bulk run's other candidate (ይትመዓዖሙ) is the same
lexeme in the 3ms shape the verse itself uses for God.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ታወርደ | 3M 2:22 | "you bring (him) down" | MEDIUM, top (ወረደ n6556 causative frame; the verse's causative chain at 2:21 and the parallel ታውጽኦ in the same verse; stated: II,1 section of n6556 not sighted, no object suffix on the form, exact string attested nowhere) |
| 2 | ታወጽኦ | 2M 16:8 | "she brings forth" | MEDIUM, top (አውፅአ n6871; subject ምድር fixes 3fs; ወያወፅ at 16:7 glossed in the layer; stated: the ጽ/ፅ doublet with item 3 is cross-verse so the doublet rule does not fire, the -ኦ admits two analyses, exact string attested nowhere) |
| 3 | ታወፅኦ | 2M 14:30 | "she brings forth" | MEDIUM, top (n6871 as item 2; same-chapter parallels ታወፅዕ at 14:29 and 14:32, themselves gloss-NULL; stated limits as item 2) |
| 4 | ታድኅኑ | 2M 12:5 | "you save" | HIGH (አድኀነ n8025 presents አድኅኑ itself, Jes. 1:17, and አድኅኖ, Job 4:20 — verified in the 2026-12-19 research round; አድኅኑ 2× canon; proven 2mpl prefix; the verse's own ወአድኅንክሙ fixes the lexeme) |
| 5 | ታድክም | 3M 10:19 | "you weaken" | HIGH (አድከመ n8099 presents ታደክሞ, Sir. 25:20, and the collocation ያደክም ኀይሎ, Sir. 38:30 — our verse's object is ኃይለ itself; ደክመ n8098 presents Subj. ይድክም) |
| 6 | ታገብዓ | 1M 7:24 | "she will give back" | MEDIUM, top (ገብአ n8455 causative, as applied at batch 39 for ወአግብኦሙ; stated: final radical writes ዓ for አ, exact string attested nowhere; **cascade: ወታገብዓከ +1 form / +1 token if settled**) |
| 7 | ታግርር | 3M 10:19 | "you subdue" | HIGH (ገረረ n8376 presents Subj. ይግርር; አግረረ n8378 presents ታገርረከ, Rom. 2:4, and ታገርራ, Sir. 4:17; transitive object ርእሰከ in item 5's verse) |
| 8 | ትምይንቱ | 1M 1:26 | "his craftiness" | HIGH (ትምይንት is headword n1569 "astutia, calliditas, fraus", 2× canon; proven 3ms suffix -ኡ; the batch-41 item-5 shape) |
| 9 | ትሣቀዩ | 3M 1:24 | "they will be tormented" | MEDIUM, top (ሣቀየ n1831 "cruciare", of martyrs' torments; subject እለ ስሕቱ and the fire fix person and sense; stated: ት- written for classical ይ- in the 3mpl, exact string attested nowhere) |
| 10 | ትሬኢዮሙ | 2M 14:35 | "you see them" | HIGH (ርእየ n2239 presents Imperf. ይሬኢ, 46× canon; the uncompounded ትሬኢ stands at [2] of the same verse; proven 3mpl suffix with glide; object ጽሑፋነ follows) |
| 11 | ትሰት | 1M 13:19 | HOLD | (no lexicon standing for ሰት/ትሰት — no Dillmann headword, body hits only inside other entries' citations; 23 competing one-edit targets; a proper-name reading fits the station list but no such name is attested; Leslau unchecked) |
| 12 | ትቀሥሮ | 1M 7:4 | HOLD | (no verb ቀሥፈ/ቀሥረ attested — Dillmann carries only the noun ቀሥፍ n3294 "what is outside", which cannot fill the slot; the punishment sense is the clause's inference only; Leslau unchecked) |
| 13 | ትቅል | 1M 6:28 | "you slay" | MEDIUM, top (ቀተለ n3450 presents Subj. ይቅትል; the 1 Samuel 15 frame — Samuel, Saul, Agag, Amalek — fixes the lexeme; stated: one letter dropped from ትቅትል and the one-edit field is crowded, so the unique-target route to HIGH fails) |
| 14 | ትተልወከ | 2M 9:2 | "follows you" | HIGH (ተለወ n4221 presents ትተሉ in its own citation, Kuf. 1; subject ሲኦል fem. fixes 3fs; proven 2ms suffix -ከ) |
| 15 | ትትመዓዖሙ | 1M 7:2 | "you are angry with them" | HIGH (ተምዕዐ n1518 presents ትትመዓዕ itself, Sir. 18:24, 3× canon; the verse's own ዘይትመዓዓከ is glossed from n1518 in this layer; proven 3mpl suffix) |

Thirteen of the fifteen carry recommendations; two (items 11 and
12) are HOLDs with the missing evidence stated exactly. None of
the thirteen falls in a class-approved category as a form, so all
thirteen come to Kit case-by-case; seven carry HIGH-grade
evidence (items 4, 5, 7, 8, 10, 14 and 15), and six are MEDIUM,
top of band (items 1, 2, 3, 6, 9, 13). The walk took no skip — indices 210–224 were all
unsettled — so the batch is those fifteen indices in order.
Landing-base arithmetic (verified live above): if all thirteen
recommendations settle as recommended, **thirteen** rows change
from null for **+13 forms / +13 tokens**, and item 6's recorded
chain target status adds one cascade gain (ወታገብዓከ, +1 form /
+1 token) — from the current live base that is **4,889 → 4,902
forms, 13,801 → 13,814 tokens** without the cascade, **4,903 /
13,815** with it. The two HOLDs change nothing. The live-error
flags at the head of this file — እምፍቅረ (2 tokens), አኀደጋሁ (1),
ያምጽዕዎ (1), ወይኰንንዎ (1), ወዘኢይሰግድ (1), ወያውዕይዎ (1), ኃጢአቶሙ
(5), ለአለ (3), ኃይል (1), ኢይሰዱ (1), ኢይወርዱ (1), ለትንሣኤ (1),
እምኅበ (1), እሙታን (2), እምውታን (3), ወዕፄያት (1), መቃብሪከ (1),
ለተድላ (1), ወአጋግ (1), ትዘብጥ (1), አስሐትኮሙ (1), አእምርኩ (1),
ለወጺእ (1), ወአልጸቀ (1), ማኅፀና (3), ይዘብጣ (1); **twenty-six
flags, 38 tokens in all** — are replacement-only and change no
totals. Fifteen of the flag counter-glosses carry HIGH-grade
evidence (እምፍቅረ n9941, ያምጽዕዎ n1654, ወይኰንንዎ n6244, ወዘኢይሰግድ
n3070, ለአለ, ኃይል, ኢይሰዱ n3044, ኢይወርዱ n6556, ለትንሣኤ n4810,
እሙታን, ወዕፄያት n7428, መቃብሪከ n3427, ወአጋግ, ትዘብጥ n7600,
አእምርኩ n5446 — each standing in the wrong entry's own citation,
presented in the right entry, or the right entry's headword in a
proven affix form); the remaining eleven
are graded MEDIUM or MEDIUM, top of band, and are labeled as such
in their entries (አኀደጋሁ, ወያውዕይዎ, ኃጢአቶሙ, እምኅበ, እምውታን,
ለተድላ, አስሐትኮሙ, ለወጺእ, ወአልጸቀ, ማኅፀና, ይዘብጣ). Adjacency items
ride with the batch for Kit's awareness, none of them settled by
any ruling here: ታውጽኦ, item 1's parallel; ትሬኢ, item 10's base;
ወአድኅንክሙ and ወአድኅነክሙ, item 4's verse-mates; ወታገብዓከ, item
6's chain partner (counted in the cascade arithmetic above, not
here); ማኅፀንታ, item 6's object; ዚአከ; ታወፅዕ, item 3's parallels;
and the two held items themselves, ትሰት and ትቀሥሮ, which join
በጎድ on the hold shelf until a witness or Leslau speaks.

---
RULED by Kit 2026-12-19 01:12 PT: "Proceed with batch 44 as recommended and correct the flagged errors" — all 13 recommendations + 26 flagged-error corrections approved; 2 HOLDs (ትሰት, ትቀሥሮ) stay open. Apply is combined with batches 42/43 into one transaction (Kit's larger-batch ruling, 2026-12-19).
