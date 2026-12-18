# Batch 35 pre-check dossiers — 2026-12-16

The next five front-list bulk-run MEDIUM forms after batch 34, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 35 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 144 (batch 34, indices
139–143 — ቃሊ, ቃያል, ቅዶመ, ቅጽሮሙ, ቈላአ — was ruled and applied 2026-12-16),
checking every candidate against the live layer read-only (`bible_v2.db`,
`mode=ro`). **One skip was needed**: index 146's ቍፅለ (2M 17:1) already stands
glossed ("shoot, branch of", route `segmentation`, applied under the
2026-12-15 medium-class treatment as an uncited construct) — a glossed row,
so the walk passed it and took index 149 as the fifth form. The batch is
therefore indices 144, 145, 147, 148, 149 — ቍላፋን, ቍልዒየ, በለይስ, በሐሚተ,
በማዕይተ — all one-token forms, all currently null-gloss in the layer, all
route `unresolved` with recorded target NULL and the residue evidence "pass
residue: no attestation survived the passes". (The batch-28 lesson is applied
throughout: a row's state is reported as gloss-null vs glossed exactly, never
inferred from its route.) The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ,
ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list and were not passed;
neither of the two unruled split pairs (ይገ + ብር at 2M 8:18, ጠሮሙ at 2M 3:8)
is in this stretch either. Live glossed totals verified before the walk:
**4,338 forms / 13,249 tokens** (null-gloss residue 4,938 forms / 9,045
tokens of 9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle without
Kit. None carries a recorded target in the layer, so no recorded-target
chain can fire for any of them; none is a recorded construct of a glossed
stem, so the uncited-construct class cannot fire either. Items 4 and 5 are
construct-*shaped* (በሐሚተ before ቢጾሙ, በማዕይተ before ዮርዳኖስ), but neither
is *recorded* as a construct in the layer, and neither stem (ሐሜት, ማዕዶተ)
has a row in the layer at all, glossed or otherwise — they stay case-by-case
like the rest. Item 3's stem በለስ *does* stand glossed in the layer, but
በለይስ is not a construct of it and is recorded as nothing; the class cannot
reach it. There is no hold in this batch. The cascade check is reported in
its own section below the flags: **no candidates**, for the seventh
consecutive check, with the adjacency items named there (ቃልየ and the ቃል
relatives, ወእምቅድመ, and the stems of this batch's own five, none of which
has a layer row for a chain to run through).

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
ቍላፋን, ቍልዒየ and በማዕይተ in LIT1819Maccab.xml, በለይስ in
LIT5840SecondEthioMaccabees.xml, በሐሚተ in LIT5839ThirdEthioMaccabees.xml —
each present once, with the grid's spelling, including the two construct
spellings); the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens), so
canon attestation counts are cited from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Book 94 (item 3) is rendered by the draft and cited; book 95
(item 4) is rendered loosely with offset units and is cited with that limit
stated; books 93 (items 1, 2, 5) are Ge'ez-only by Kit's ruling, so no draft
rendering is claimed for them.

A note on the batch's shape: three of the five are a spelling's distance
from a presented lexicon form — the plural ቈላፋን quoted in its own entry
from Jer. 9:26 (item 1), the suffixed ቍልዔየ that is 17× canon (item 2), and
በለስ standing in the first clause of item 3's own verse — and the other two
are construct spellings whose stems have no layer row at all (items 4, 5),
one of them (item 5) a single consonant away from the entry's own first
citation, ማዕዶተ ዮርዳኖስ. There is no HIGH in this batch: every form's exact
string is attested nowhere, and each analysis carries one stated step the
ruling — not a chain — must do. The flag haul is large again — **twelve
wrong live glosses, 39 tokens** — because two of the five verses are dense
with strangers' entries: 1M 36:22 (item 2's verse) alone carries four,
including the parallel epithet "my beloved" wearing the entry for
"sanctities", and 1M 15 (item 5's chapter) carries three, one of them the
covet entry whose own citation quotes the flagged string verbatim.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twelve flags, 39 tokens in all. Every row below was re-read from the live
DB in this pass, and every occurrence of each flagged form was checked in
the corpus; all twelve carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 3, 4, 5, 9, 10 and 11 are wrong-entry attachments on
body or segmentation matches; flags 1 and 6 are name-route
misidentifications (a verb and a relative verb form wearing persons'
names); flags 2, 7 and 8 are folds or segmentations onto look-alike stems;
flag 12 is a citation's-other-member match (the flagged string occurs in
the wrong entry's text inside a citation quoted for a different word).

1. **ሞዓ (1 token: 1M 24:1, item 1's verse) — "he conquered" wearing a
   modern person's name.** Its live gloss (route `name`) is the bare string
   "ʾIyasus Moʿā Baʾǝda Māryām". The form is the 3ms perfect of **ሞአ**
   (n1481: "I,1… superare, praepollere"): "ጌዴዎንሰ ሶበ ተአመኖ ለእግዚአብሔር
   በውሁዳን ሠራዊት ሞዓ ወአዕላፈ ሠራዊት — Gideon, when he trusted in God, with a
   few soldiers **conquered** tens of thousands of soldiers". No person of
   that name is in the verse; the name route matched the verb's letters to
   a modern bearer. Counter-gloss available: **"he conquered" (n1481)**.
   Removed gloss: "ʾIyasus Moʿā Baʾǝda Māryām" (the whole gloss).
2. **ወሠራዊተ (2 tokens: 1M 24:1, item 1's verse; 2M 12:14) — "and the
   army of" wearing the brief "request".** Its live gloss (route
   `fold_dillmann`, recorded target ሠራዊተ) is the bare string "request".
   The form is ወ + **ሠራዊተ**, the construct of ሠራዊት "army, host", in
   both verses: "ወሠራዊተ ቍላፋን — and the army of the uncircumcised"
   (1M 24:1) and "ወሠራዊተ ንጉሠ ከለዳውያን — and the army of the king of the
   Chaldeans" (2M 12:14). No request is made in either verse. Counter-gloss
   available, with its limit stated: **"and the army of" — MEDIUM.** The
   lexeme is not in doubt (ሠራዊት is the corpus's army word, 4 tokens in
   this layer's books and passim in canon), but no Dillmann entry number
   for ሠራዊት was located in the CSV on hand, so no entry can be cited
   (the batch-33 flags 10/14 limit). Removed gloss: "request" (the whole
   gloss).
3. **ባዕዳነ (4 tokens: 1M 14:4; 14:9; 24:2, item 1's neighbouring verse;
   36:32) — "others" wearing the entry for ስንእ "peace".** Its live gloss
   (route `dillmann_body`, entry n2818) is the text of **ስንእ** (n2818:
   "subst., pax, concordia, consensus…"). The form is the plural of
   **ባዕድ** (n4091: "adj. alius, alter"), and all four occurrences are the
   one formula: "ኢያምልኩ ባዕዳነ አማልክተ — they shall not worship **other**
   gods" (so 14:4; 14:9; 36:32; at 24:2 "ኢትትአመኑ ባዕዳነ አማልክተ — do not
   trust in other gods"). No peace is in any of the four verses.
   Counter-gloss available: **"others" (n4091 family)**. Removed gloss
   begins: "et ስንኣ፡ (etiam ስንአ፡ scriptum), subst., pax, concordia,
   consensus: በብሔረ፡ ስንእ፡ እንተ፡ ትትአመን…".
4. **ፍቁርየ (1 token: 1M 36:22, item 2's verse) — "my beloved" wearing
   the entry for ቅድሳት "sanctities".** Its live gloss (route
   `dillmann_body`, entry n3635) is the text of **ቅድሳት** (n3635: "subst.
   sanctitas, sanctimonia, (et sanctificatio) personarum: ἁγιότης
   Hebr. 12,10…"). The form is **ፍቁር** (n9940: "part. carus, dilectus,
   amatus, (amicus)") + the 1cs suffix -የ, the first of the verse's three
   patriarch epithets: "አብርሃም ፍቁርየ — Abraham, **my beloved**". No
   holiness noun stands in the list. Counter-gloss available: **"my
   beloved" (n9940)**. Removed gloss begins: "subst. sanctitas,
   sanctimonia, (et sanctificatio) personarum: ἁγιότης Hebr. 12,10;
   ἁγιωσύνη 1 Thess. 3,13…".
5. **ወይስሐቅ (4 tokens: 1M 10:1; 36:22, item 2's verse; 36:38; 2M 3:25) —
   "and Isaac" wearing the entry for ሕፅን "bosom".** Its live gloss (route
   `dillmann_body`, entry n1010) is the text of **ሕፅን** (n1010: "subst.
   [חֹצֶן] Plur. ሕፀን፡ (Ex. 4,7) margo circumdans… gremium, sinus
   corporis…"). The form is ወ + **ይስሐቅ** (n11062, "Isaac"), the
   patriarch's name, in all four verses — at 36:22 the second epithet of
   item 2's list. The name's own row stands glossed from n11062 in this
   layer (1M 36:21 among its verses). No bosom is in any of the four
   verses. Counter-gloss available: **"and Isaac" (n11062)**. Removed
   gloss begins: "subst. [חֹצֶן حِضْنٌ] Plur. ሕፀን፡ (Ex. 4,7) margo
   circumdans አብጽሕዎ፡ ውስተ፡ ሕፅነ፡ ርእሰ፡ ደብር…".
6. **ዘሠምረት (1 token: 1M 36:22, item 2's verse) — "that (my soul)
   approved" wearing a saint's name.** Its live gloss (route `name`) is
   the bare string "Qǝddǝst Māryām Śamrat". The form is ዘ + **ሠምረት**,
   the 3fs perfect of **ሠምረ** (n1726: "I,1… gratum habere, probare,
   delectari (Gefallen haben an, εὐδοκεῖν)… in specie de beneplacito Dei"
   — the verb of Mt. 3:17, "in whom I am well pleased"), with ነፍስየ "my
   soul" as its subject: "ወያዕቆብ ዘሠምረት ነፍስየ — and Jacob, **whom my
   soul approved**", the third epithet of the verse's list. No saint is in
   the verse. Counter-gloss available: **"that (my soul) approved"
   (n1726)**. Removed gloss: "Qǝddǝst Māryām Śamrat" (the whole gloss).
7. **አቡሆሙ (13 tokens: 1M 4:31; 14:3; 17:3; 18:5; 28:10; 28:11; 36:21,
   item 2's neighbouring verse; 2M 5:1; 5:2; 5:9; 6:7; 10:14; 3M 1:15) —
   "their father" wearing the entry for አቡቀለምሲስ.** Its live gloss
   (route `segmentation`, recorded target አቡ, entry n5634) is the text of
   the corrupted Greek loan-name **አቡቀለምሲስ** (n5634: "n. peregr.
   corruptum sc. ἀποκάλυψις i.e. Apocalypsis Joannis…"). The form is
   **አብ** (n5601, "father") + the 3mpl suffix -ሆሙ, in all thirteen
   verses — at 1M 36:21 "በከመ ገብረ አቡሆሙ ዘርአ አብርሃም — as **their
   father**, the seed of Abraham, did". The mechanism is the batch-32
   flag-5 one at thirteen times the scale: a segmentation onto the
   look-alike first syllables of the Apocalypse name. No Apocalypse is in
   any of the thirteen verses. Counter-gloss available: **"their father"
   (n5601)** — the correction batch 32 applied to this same wrong entry
   on አቡነ. Removed gloss begins: "ቀለምሲስ፡ አቡቀለምሲስ፡ n. peregr.
   corruptum sc. ἀποκάλυψις i.e. Apocalypsis Joannis, liber N.T., ut:
   ራእየ፡ ዮሐንስ፡ አቡቀለምሲስ፡…".
8. **ሰብአ (6 tokens: 1M 2:15; 3:36; 6:28; 15:1, item 5's chapter; 2M
   14:10; 21:11) — "men" wearing the entry for ሰብዐ "to make sevenfold".**
   Its live gloss (route `fold_dillmann`, recorded target ሰብዐ, entry
   n2734) is "I,2 septem vel septies vel septuplum facere…". The form is
   the plural of **ሰብእ** (n2714: "subst.… homo, homines"), whose own row
   stands glossed from that entry in this layer (37 tokens). All six
   occurrences were checked and all six are the noun: "ወፅኡ ሰብአ ሀገር —
   the **men** of the city went out" (1M 2:15); "ፈኑ ሰብአ — send men"
   (1M 3:36); "ከመ ትቅል ሰብአ ወእንስሳ — that you kill men and beasts"
   (1M 6:28); "ተንሥኡ ላዕሌሆሙ ሰብአ ምድያም — the men of Midian rose against
   them" (1M 15:1); "ምስለ ኵሉ ሰብአ ቢትክሙ — with all the men of your
   house" (2M 21:11); and 2M 14:10 in the same nominal use. Nothing is
   made sevenfold in any of the six. Counter-gloss available: **"men"
   (n2714 family)**. Removed gloss begins: "I,2 septem vel septies vel
   septuplum facere: በስመ፡ አብ፡ ዘይሴብዖን፡ ለምዕዋደ፡ ሰንበታት…".
9. **ወእንሣእ (1 token: 1M 15:2, item 5's verse) — "and I will take"
   wearing the entry for ምልጣን "alternation of singing".** Its live gloss
   (route `segmentation`, recorded target እንሣእ, entry n1130) is the text
   of **ምልጣን** (n1130: "subst. alternatio canendi, cantus alternus.
   Sexcenties legitur in hymnologiis et antiphonariis…") — the hymnody
   term in whose entry the look-alike noun እንሣእ is discussed. The form
   is ወ + እንሣእ, the 1cs imperfect of **ነሥአ** (n4801: "I,1… suscipere,
   tollere, elevare"): "ወእንሣእ ኵሉ ጥሪተክሙ — and **I will take** all your
   property", in the invading king's ultimatum. No singing is in the
   verse. Counter-gloss available: **"and I will take" (n4801)**.
   Removed gloss begins: "subst. alternatio canendi, cantus alternus.
   Sexcenties legitur in hymnologiis et antiphonariis, et significare
   videtur itera canendo…".
10. **ንዋየክሙ (3 tokens: 1M 2:4; 15:2, item 5's verse; 15:4) — "your
    (pl.) goods" wearing the entry for ተሰቈቈ "to covet".** Its live gloss
    (route `dillmann_body`, entry n2664) is the text of **ተሰቈቈ** (n2664:
    "III,1 appetere vel concupiscere bona aliena; ea intervertere…").
    The form is **ንዋይ** (n5083: "subst.… coll. et sing., Pl. ንዋያት፡ vas
    et vasa" — goods, property) + the 2mpl suffix -ክሙ, in all three
    verses: "ናጠፍዕ ኵሉ ንዋየክሙ — we will destroy all **your goods**"
    (1M 2:4); "ወእማኅርክ ንዋየክሙ — and I will plunder your goods"
    (1M 15:4; so also 15:2). The mechanism is visible in the wrong entry
    itself: n2664's first citation is "ኢተሰቆቁ፡ ንዋየክሙ፡ οὐκ ἐπεθύμησα
    Act. 20,33" ("I did not covet **your goods**") — where ንዋየክሙ is the
    citation's other member and the entry's word is the covet verb. No
    coveting is predicated in any of the three verses. Counter-gloss
    available: **"your (pl.) goods" (n5083)**. Removed gloss begins:
    "III,1 appetere vel concupiscere bona aliena; ea intervertere, c.c.
    Acc.: ኢተሰቆቁ፡ ንዋየክሙ፡ οὐκ ἐπεθύμησα Act. 20,33…".
11. **ያስሕቶሙ (2 tokens: 3M 2:5; 2:6, item 4's verse) — "leads them
    astray" wearing the entry for ረሰየ "to place".** Its live gloss
    (route `dillmann_body`, entry n2129) is the text of **ረሰየ** (n2129:
    "I,2 [contiguum est ረሰወ፡ q.v.] ponere τιθέναι, injicere, indere,
    admovere…"). The form is ያስሕት + -ኦሙ, the imperfect of **አስሕተ**,
    the II,1 causative of **ስሕተ** (n2491: "I,1… errare, aberrare…
    πλανᾶσθαι"), and it is the closing verb of Satan's catalogue in both
    verses: "ወፂና መዓዛተ ያስሕቶሙ — and the smell of perfumes **leads them
    astray**". The causative is presented in the stem entry's own
    citations ("ነቢይ፡ እመ፡ ስሕተ፡ አነ፡ አስሐትክዎ፡ Hez. 14,9" — "if the prophet
    errs, I have led him astray"). No placing is in either verse.
    Counter-gloss available: **"leads them astray" (n2491 family)**.
    Removed gloss begins: "I,2 [contiguum est ረሰወ፡ q.v.] ponere
    τιθέναι, injicere, indere, admovere, ut: ረሰዩ፡ አሕባለ፡ ውስተ፡ ክሣዱ፡…".
12. **ይትቄበል (1 token: 2M 16:7, item 3's neighbouring verse) —
    "receives" wearing the entry for ወገረ "to stone".** Its live gloss
    (route `dillmann_body`, entry n6789) is the text of **ወገረ** (n6789:
    "I,1 et I,2 [amh. ወገረ፡ lapidare…] Subj. I,1 ይውግር፡ et ይገር፡…"). The
    form is the III-stem imperfect of **ቀበለ** (n3415: "I,2 obviam eundo
    vel mittendo excipere aliquem"; n3416 ተቀበለ III,2): "ይትቄበል በረከተ
    በጠለ ምሕረት ዘእምኀበ እግዚአብሔር ወያወፅ ፍሬ — [every seed] **receives** the
    blessing by the dew of mercy from God, and brings forth fruit", the
    resurrection chapter's seed parable. No stoning is in the verse.
    Counter-gloss available: **"receives" (n3415/3416 family)**. Removed
    gloss begins: "I,1 et I,2 [amh. ወገረ፡ lapidare; vestigium hujus
    verbi habent Aramaei in יְגַר…] Subj. I,1 ይውግር፡ et ይገር፡…".

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ተአመኖ** (1M 24:1, gloss NULL — "he trusted", item 1's verb of faith);
**አልቦሙ** (1M 24:1, gloss NULL); **አግብርቲሁ** (1M 36:21, gloss NULL —
"his servant", of Abraham, the verse before item 2's list; the same
servant word in the 3ms suffix, awaiting the walk in its own right);
**ነፍስየ** (1M 36:22, gloss NULL — "my soul", flag 6's subject);
**ዔሦሙ** (1M 36:23, route `artifact_split`, gloss NULL — a recorded split
fragment wearing no gloss; nothing wrong is asserted on the row, so it is
not a flag); **ወተዓየነ** (1M 15:2, gloss NULL — "and he encamped", the
III,1 of ዐየነ n7300 "castra locare"; item 5's verb, awaiting the walk);
**ቢጾሙ** (3M 2:6, route `segmentation`, gloss NULL — "their companions",
item 4's genitive; ቢጽ's own row stands glossed from n4142) and
**በፅልዕ** (3M 2:6, route `fold_canon`, gloss NULL — "at (their) side",
item 4's closing phrase; a fold route wearing no gloss asserts nothing
wrong, the batch-28 lesson); **ቃልየ** (18 tokens, gloss NULL — the
standard spelling of batch 34 item 1's stem-form, still awaiting the walk)
with its prefixed relatives ለቃልየ, ቃልከ, ወቃል, ወቃልነ (all gloss NULL).
Verse-mates checked and **not** flagged: ጌዴዎን (1M 24:1 — Kit's variant
ruling "Gideon."); ኊልቍ (1M 24:1 — Kit's ruling "number, count"); አንበጣ
(1M 24:1 — locust, own headword entry n4961); ባዕድ, አምላክ (1M 24:2 — own
entries); አቡሆሙ is flag 7; ገብረ, ዘርአ, ነገረ, ይብሎሙ (1M 36:21 — own
entries and segmentations, grain); ብየ (1M 36:21 — brief "in me"); አርክ
(1M 36:21 — the friend noun's entry n7022, grain); ፈድፋደ (1M 36:23 —
brief "excess, surplus of"); ያምዕዕዎሙ (1M 36:23 — the provoke-to-anger
entry n1517, the verse's sense); መና (1M 36:23 — manna); ዕፅ, ወይን (2M
16:5 — own entries); በቍለ (2M 16:5 — the herb entry n3958, its own
headword family); ኢይትዌለጥ (2M 16:5–7 — the change verb's entry n6452);
ተከልከ (2M 16:6 — the plant verb's own article); ሰገመ (2M 16:6–7 — the
barley entry n3060, grain); ስታይ, ወሰካር (3M 2:5 — drink and drunkard,
own headwords); ላህያት, ወፂና, መዓዛተ (3M 2:5–6 — "beautiful (fem. pl.)"
brief and Kit's two rulings, standing); እትቃረኖሙ (3M 2:7 — pace HIGH "I
oppose them"); ተሰደድኩ (3M 2:7 — Kit's ruling); እመንበርየ (3M 2:7 — the
throne entry n4805, grain); ዮርዳኖስ (1M 15:2 — own name entry n11059);
ይብል (1M 15:2 — batch 33's correction "he says", standing); ህቡኒ (1M
15:2 — Kit's ruling "give me!"); ዲናር (1M 15:2 — own entry); ጸባሕተ (1M
15:2 — brief "morning of", grain); ወአስተጋብአ (1M 15:1 — the gather verb's
entry n8459); ወደማስቆ (1M 15:1 — Damascus, own entry); እሬስየክሙ (1M 15:3 —
the appoint verb's entry n2129, its own word there — "I will appoint you
hewers of wood": the same entry flag 11's form wrongly wears in 3M 2);
**ፅፅ** (1M 15:3 — wears only its own entry's cross-reference stub, n11800
"vid. sub አፒልያኖስ", a stub of its own family in the batch-32 አበድር
shape, not a wrong lexeme; the word stands where the Josh. 9 formula
leads one to expect ዕፅ "wood" — "hewers of wood and drawers of water",
cf. ወቀደሕያነ ማይ "and drawers of water", pace HIGH, in the same verse —
but no counter-treatment is proposed here; it rides as an observation);
ሐጣብያነ (1M 15:3 — ambiguous body route, gloss NULL, nothing to correct).

Cascade check against batch 34's newly glossed forms (ቃሊ, ቃያል, ቅዶመ,
ቅጽሮሙ, ቈላአ) and the standing class approval (Kit, 2026-12-15): checked
three ways. (a) Recorded-target chains in the live layer: **none** — no
unglossed row records any batch-34 form or stem (ቃል, ቃየን, ቅድመ, ቅጽር,
ቈላ), or any batch-35 form or stem (ቈላፍ, ቍልዔ, በለስ, ሐሜት, ማዕዶተ), as
its target. (b) The bulk lists (medium, low, still_unresolved): no entry
outside the five's own records names any of them as a candidate target in
a way the chain class reaches. (c) Uncited constructs and stem-sharers:
**none that the classes reach** — the unglossed relatives the substring
scan returns (ቃልየ, ለቃልየ, ቃልከ, ወቃል, ወቃልነ, ለዛቲቃል, ወእምቅድመ) carry no
recorded target and are not recorded constructs, so the classes cannot
settle them; they await the walk. Standing holds re-verified untouched:
ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ, ፈንዎቶሙ — none is in this stretch and
no ruling proposed here touches any of them. The unruled split pairs
(ይገ + ብር at 2M 8:18; ጠሮሙ at 2M 3:8) are not in this stretch and are not
touched.

---

## 1. ቍላፋን — 1M 24:1 (1 token)

### Occurrence

**1M 24:1** — ጌዴዎንሰ ሶበ ተአመኖ ለእግዚአብሔር በውሁዳን ሠራዊት ሞዓ (flag 1)
ወአዕላፈ ሠራዊት እለ አልቦሙ ኊልቍ ከመ አንበጣ ወሠራዊተ (flag 2) ቍላፋን — "And
Gideon, when he trusted in God, with a few soldiers conquered (ሞዓ, flag
1) tens of thousands of soldiers, who were without number like locusts,
and the army of **ቍላፋን**." The verse opens 1 Meqabyan 24's Gideon
retrospect — the Judges 6–8 story told as a faith exemplum, answered in
24:2 by the warning against trusting other gods (ባዕዳነ, flag 3). Our form
is the final object of the conquering verb: the enemy host, named by its
religious mark. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering
is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቄላፋን, ቆላፋን, ቈላፋን"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 24:1.

### Evidence

Dillmann n3237: headword **ቈላፍ**, "adj. et ቈላፊ፡ (Jud. 14,3F; Jud. 15,18)
adj., praeputiatus, incircumcisus Ex. 12,48; 1 Reg. 17,56; 1 Reg. 18,25;
Jes. 52,1; Jer. 9,25; **ኵሎሙ፡ አሕዛብ፡ ቈላፋን፡ ነፍስቶሙ፡ Jer. 9,26**; Hez.
31,18; Hez. 31,21 seq.; Hez. 44,7; Hez. 44,9…" — the uncircumcised, and
the entry's own Jeremiah citation presents the plural in -ān that our
form is: "all the nations are **uncircumcised** (ቈላፋን) in flesh". Canon:
ቈላፋን 14×, ቈላፍ 12×; our exact string ቍላፋን is 0× — it differs from the
presented plural in the first syllable's vowel only (ቍ for ቈ, qʷə- for
qʷa-) on an identical skeleton (q-l-f-n). In this layer the stem has no
row at all — neither ቈላፍ nor ቈላፋን — so no chain supports the ruling;
it rests on the entry's presentation and the verse. The bulk run's other
two strings (ቄላፋን, ቆላፋን) are vowel spellings of no lexeme on hand. The
TEI spelling is the grid's (LIT1819, ch. 24).

### Analysis

*Attested:* the lexeme and its sense (ቈላፍ n3237, headword); its plural
in -ān presented in the entry's own citation (ቈላፋን, Jer. 9:26) and 14×
canon; the verse's frame — a foreign enemy host in a Gideon retrospect,
closed by the army's religious name. *Inferred:* our string is that
plural in this witness's first-vowel spelling. *Unknown:* any attestation
of the exact string ቍላፋን (canon 0×, Dillmann 0).

**Recommendation: "the uncircumcised" — MEDIUM, top of the band.** The
presented plural of a headword, in a verse whose whole work is naming the
conquered host; kept below HIGH because the exact spelling is attested
nowhere and the ruling — not a chain — does the work (the batch-33 item-1
shape). The single rendering is the entry's own sense for the plural:
"and the army of the uncircumcised".

---

## 2. ቍልዒየ — 1M 36:22 (1 token)

### Occurrence

**1M 36:22** — በዲበ ምድር አብርሃም ፍቁርየ (flag 4) ወይስሐቅ (flag 5) ቍልዒየ
ወያዕቆብ ዘሠምረት (flag 6) ነፍስየ ዘእምኔሆሙ ተሰባሕኩ ይቤ እግዚአብሔር ዘኵሎ
ይመልክ — "Upon the earth: Abraham, **my beloved**, and Isaac, **ቍልዒየ**,
and Jacob, whom my soul approved — from them I was glorified, says God,
who rules all." The verse stands in 1 Meqabyan 36's closing retrospect
(36:21: the Israelites did not transgress as their father Abraham, God's
servant — አግብርቲሁ, gloss NULL — did not; 36:23: the children of Israel
provoking him in the wilderness). God names the three patriarchs by
their epithets, in the Isa. 41:8 pattern (servant / chosen / friend
distributed across the list): Abraham carries "my beloved", Jacob
"whom my soul approved", and our form is Isaac's epithet, between the
name (ወይስሐቅ, flag 5) and Jacob's clause. Book 93 is Ge'ez-only by Kit's
ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቍልዒሁ, ቍልዔየ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 1M 36:22.

### Evidence

Dillmann n3219: headword **ቍልዔ**, "subst., m., Pl. ቍልዔያት፡ [ei Lud.
comparavit قَلَّاعٌ satelles praetoris; fortasse propagatum est e rad.
primaria ቀለለ፡…] famulus (domesticus, minister) παῖς, παιδάριον, θεράπων
Gen. 18,7; Jud. 7,10; Jud. 19,3 seq.… **In specie nomine ቍልዔ፡
እግዚአብሔር፡ honorifico distinguuntur viri pietate eximii** Gen. 18,17;
Num. 14,24; Jos. 1,2; Jos. 11,12; Jos. 11,15; Kuf. 24; Job 2,3; Job
42,7; Job 42,8; Jes. 20,3…" — the servant, and in specie "servant of
God" as the honorific of the eminently pious (Caleb at Num. 14:24,
Moses at Jos. 1:2, Job at Job 2:3). Canon: the 1cs suffixed form
**ቍልዔየ** "my servant" is 17×, and the 3ms suffixed ቍልዒሁ is 1×; our
exact string ቍልዒየ is 0× — it differs from the attested 1cs form in the
third syllable's vowel order only (ዒ for ዔ) on an identical skeleton,
the same 3rd-for-4th-order interchange as batch 33's ቂዕከ. In this layer
the stem has no row at all — neither ቍልዔ nor ቍልዔየ occurs as a form in
these books — so no chain supports the ruling. The bulk run's two
strings are the suffixed variants themselves (ቍልዔየ, ቍልዒሁ): the run
saw the family and could not choose the suffix. The verse chooses it:
the speaker is God ("ይቤ እግዚአብሔር"), the flanking epithets carry the
1cs suffix and the 1cs subject (ፍቁርየ "my beloved", ነፍስየ "my soul"),
so the suffix is -የ, "my". The TEI spelling is the grid's (LIT1819,
ch. 36).

### Analysis

*Attested:* the lexeme and its honorific use (ቍልዔ n3219, headword,
with "servant of God" named as the title of the pious); the 1cs
suffixed form itself, 17× canon (ቍልዔየ), with a second suffixed shape
also attested (ቍልዒሁ 1×); the verse's speaker and its two flanking 1cs
epithets. *Inferred:* our string is that suffixed form in this
witness's vowel-order spelling. *Unknown:* any attestation of the exact
string ቍልዒየ (canon 0×, Dillmann 0).

**Recommendation: "my servant" — MEDIUM, top of the band.** An attested
suffixed form of a headword, in the entry's own honorific register, in
a verse whose speaker and parallel epithets fix the suffix; kept below
HIGH because the exact spelling is attested nowhere (the batch-34
item-2 shape — a name-grade certainty carried by the passage, one
spelling step from the presented form). The single rendering is the
honorific itself: "and Isaac, my servant".

---

## 3. በለይስ — 2M 16:6 (1 token)

### Occurrence

**2M 16:6** — ወእመኒ ተከልከ ወይነ ኢይትዌለጥ ከመ ይኩን በለስ እመኒ ተከልከ በለይስ
ኢትዌለጥ ከመ ይኩን ወይነ ወእመኒ ዘራዕከ ሥርናየ ኢይትዌለጥ ከመ ይኩን ሰገመ — "And if
you plant a vine, it does not change to become a fig (በለስ); and if you
plant **በለይስ**, it does not change to become a vine; and if you sow
wheat, it does not change to become barley." The verse stands in 2
Meqabyan 16's resurrection argument from seeds (16:4–8): what is sown
keeps its kind — nails and hair in 16:1–3, then fig and vine in 16:5
("whether it is a fig tree or a grapevine, its fruit and leaves do not
change"), the chiasm of our verse (vine→fig, fig→vine, wheat↔barley),
and 16:8's application to the flesh that rises. Our form is the second
clause's planted thing, the chiasm's return leg. The Wikisource 2
Meqabyan draft renders the verse (its ch. 16 unit [6]): "If you plant
grapes, they do not change into figs; **if you plant figs, they do not
change into grapes**; if you sow wheat, it does not change into
barley" — cited for the sense only.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በለስ, በለይ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 2M 16:6.

### Evidence

Dillmann n3775: headword **በለስ**, "subst. [بَلَسٌ, בָּלַס], m. et fem.…
coll. et sing., Pl. በለሳት፡ et አብላስ፡ **ficus arbor** Jud. 9,10; Jud.
9,11; Num. 13,23; Deut. 8,8… **fructus** Jes. 28,4; Jac. 3,12… **sycaminus,
sycomorus arbor (aliâs ሰግላ)** Ps. 77,52; ዕፀ፡ በለስ፡ 2 Par. 9,27…" — the
fig, tree and fruit, with the sycamore sense recorded under the same
headword. In this layer በለስ's own row (2 tokens) stands glossed from
this entry — and one of its tokens is in this very verse's first clause,
three words before ours; the other is 16:5's ዕፀ በለስ. Canon: በለስ 37×;
our exact string በለይስ is 0×, and no headword, variant or body mention
of ለይስ exists anywhere in the CSV on hand — the inserted ይ writes the
stem's ē vowel as a letter, in a witness whose vowel letters are loose
(batch 35 items 1, 2 and 5 in this dossier alone). The bulk run's other
string, በለይ, is no lexeme on hand. The one rival referent the field
offers, the sycamore, is in this language ሰግላ (n3058, a different word,
with no row in this stretch) — and even the sycamore sense, where a text
wants it, is carried by በለስ itself in the entry. The draft reads both
clauses as figs (above). The TEI spelling is the grid's (LIT5840,
ch. 16).

### Analysis

*Attested:* the lexeme, its fig sense, and its place in this chapter's
argument (በለስ n3775, headword, glossed in this layer; 37× canon; the
standard spelling standing in 16:5 and in this verse's first clause);
the chiasm's structure, which assigns our slot the fig's role (the
non-vine tree, planted against the vine in both directions); the
draft's reading of both clauses as figs. *Inferred:* our string is
በለስ with the ē written by the glide ይ. *Unknown:* any attestation of
the exact string በለይስ (canon 0×, Dillmann 0); a mechanism for the
glide beyond this witness's loose vowel-letter habit.

**Recommendation: "fig" — MEDIUM, top of the band.** The headword
standing in the same verse as its own control, in a chiasm that leaves
the slot no other occupant, with the draft reading it the same way;
kept below HIGH because the two tokens stand in different slots of the
chiasm (planted thing against result), so it is not the same-verse
doublet in the discipline's strict shape, and the exact spelling is
attested nowhere — the ruling, not a chain, does the work (the batch-34
item-3 shape). The single rendering is the lexeme's central sense, the
planted tree of the chapter's parable.

---

## 4. በሐሚተ — 3M 2:6 (1 token)

### Occurrence

**3M 2:6** — ወእመሂ በሐሚተ ቢጾሙ በፅልዕ ወእመሂ በርዕየተ ላህያት አንስተ ዝዓለም
ወፂና መዓዛተ ያስሕቶሙ (flag 11) — "And if [it be] by **በሐሚተ** of their
companions at their side, or by the sight of the beauty of the women of
this world, or by the smell of perfumes, [he] leads them astray." The
verse stands in 3 Meqabyan 2's catalogue of Satan's means, spoken by
Satan himself (2:2: "I provoke all the children of Adam, and I make the
pleasures of this world sweet to them"): 2:5 works by much drinking and
drunkenness, then by sight and smell; 2:6 repeats the sight and smell
clauses around our form's clause; 2:7 sums up ("by all this I hate them,
so that they cannot be saved"). Our form heads the verse's first means,
governing ቢጾሙ "their companions" (gloss NULL; the noun ቢጽ stands
glossed from n4142) before the closing phrase በፅልዕ (gloss NULL — "at
the side", see the adjacency notes). The Wikisource 3 Meqabyan draft's
rendering of this catalogue stretch works in the insult field — its
units, which are offset against the grid's verses, carry "through
increasing insults and anger" and "through quarrels and backbiting
their companions" — and offers no heat or lust rendering of any element
here; cited as field corroboration only, with the draft's looseness
stated (batch 33 found its 3M units recasting clauses wholesale).

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በሐሤተ, በሐሰተ, በሐተ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 3M 2:6.

### Evidence

Dillmann n587: headword **ሐሜት**, "subst. **convicium, contumelia,
calumniatio**: καταλαλιά Sap. 1,11; Herm. p. 24; ዝንጓጔ፡ ወሐሜት፡ ወዝክር፡
ሕሡም፡ Jsp. p. 351; ዘአልቦ፡ ሐሜት፡ ἀνέγκλητος Tit. 1,7…" — insult, abuse,
slander; its Leslau section reads "reviling, calumny, abuse, slander,
invective, blame". The family is a live one: n585 ሕሙይ "ignominiosus",
n586 ሐማዪ "conviciator, calumniator, susurro" (the backbiter,
ψιθυρός, Rom. 1:30). Canon: ሐሜት 2×; the construct spelling ሐሜተ and our
exact string በሐሚተ are both 0×. Our form is በ + that noun in its
construct shape before the genitive ቢጾሙ, with two of this witness's
standing spelling steps: the 3rd vowel order for the 4th (ሚ for ሜ, the
interchange of items 2 and 5 in this batch and of batch 33's ቂዕከ), and
the construct ending written ተ. In this layer the stem has no row at
all. The rival the letters suggest, the heat field, was checked and set
aside on the sources: the root ሐመመ's first sense is indeed "caluit,
incaluit" (n542), but no Ge'ez noun of that root on hand carries the
heat sense — its derivatives in Dillmann run to sickness (ሐመ I,1
"morbo laborare", n543), affliction (ሕማም n550) and soot (ሕመት n556) —
and no form ሐሚት or ሐሚተ is attested in the CSV or in canon. The bulk
run's three strings are letter-neighbours of other roots (ሐሰተ "to
lessen" among them) with no place as the head of a means-phrase in this
catalogue. The TEI spelling is the grid's (LIT5839, ch. 2).

### Analysis

*Attested:* the lexeme and its sense (ሐሜት n587, headword; its agent
noun n586 the "backbiter"); the catalogue's field — Satan's social and
sensory means (drink, sight of beauty, smell of perfume), in which a
companions-clause of slander sits naturally and a heat-clause has no
parallel; the draft's in-field rendering of the stretch ("insults and
anger", "quarrels and backbiting their companions"). *Inferred:* our
string is the construct of ሐሜት in this witness's spelling, governing
"their companions" — "by the slander of their companions"; the closing
በፅልዕ is not resolved by this item (its row is NULL and awaits the
walk), and the recommendation does not rest on it. *Unknown:* any
attestation of the exact string, or of the construct spelling (canon
0×, Dillmann 0); the stem itself is rare in canon (2×).

**Recommendation: "slander of" — MEDIUM.** A headword noun in its
construct shape before a genitive, in the catalogue slot its sense
fits, with the draft working in the same field; kept at MEDIUM — below
the band's top — because the identification takes two spelling steps
from a rare stem, the exact string is attested nowhere, and the
corroborating draft is loose and offset (the heat alternative is
stated and set aside in the evidence, on the sources, not silently).
The single rendering is the noun's central sense in construct: "by the
slander of their companions".

---

## 5. በማዕይተ — 1M 15:2 (1 token)

### Occurrence

**1M 15:2** — ወተዓየነ በማዕይተ ዮርዳኖስ ወለዓከ ሐዋርያተ ኀበ እስራኤል እንዘ ይብል
ህቡኒ ጸባሕተ ዲናር ወእመአኮሰ መጻእኩ ከመ እኰንክሙ ወእማህረከ ንዋየክሙ (flag 10)
ወእንሣእ (flag 9) ኵሉ ጥሪተክሙ ወእፄውዉ ደቂቀክሙ — "And he encamped
(ወተዓየነ, gloss NULL — the III,1 of ዐየነ, n7300 'castra locare') at
**በማዕይተ ዮርዳኖስ**, and sent messengers to Israel, saying: Give me a
morning-gift of dinars; if not, I have come to fight you, and I will
plunder your goods and take all your property and carry off your
children." The verse stands in 1 Meqabyan 15's Midianite oppression
(15:1: the men of Midian — ሰብአ, flag 8 — rose against Israel, and
their king Akrands mustered a great army from Syria, Cilicia and
Damascus). Our form is the invader's station, the place-phrase of the
encamping verb: where the army sits while its ultimatum goes out, a
chapter before the threats are executed (15:4). Book 93 is Ge'ez-only
by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): በማዕሌተ, በማዕዶተ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 15:2.

### Evidence

Dillmann n7334: headword **ማዕዶት**, "(rarissime ማዕዶ) subst., m. et
fem., Pl. መዓድው፡ 1) regio ulterior trans flumen vel mare vel montem
vel aliam regionem sita, **ripa opposita**, nec non in genere ripa,
litus: **ማዕዶተ፡ ዮርዳኖስ፡ Jes. 8,23**; Num. 21,13; Num. 32,19; Jos.
18,7; 2 Esr. 4,17; 1 Reg. 31,7; Matth. 4,15… adv. ማዕዶተ፡ ἐκ τοῦ πέραν…
praep. ማዕዶተ፡ trans, ultra: Gen. 32,23; Gen. 50,10… **transitus i.e.
vadum Jud. 3,28**; Jer. 28,32…" — the far bank of a river, and the
crossing itself, the ford; and the entry's first citation for the word
is our very collocation, ማዕዶተ ዮርዳኖስ, "the far side of the Jordan"
(Jes. 8:23, the πέραν τοῦ Ἰορδάνου of Mt. 4:15). Canon: ማዕዶተ 89×,
ማዕዶ 1×; our exact string ማዕይተ (and the whole form በማዕይተ) is 0× — it
differs from the entry's form in one consonant (ይ for ዶ) inside an
otherwise identical frame (በ- + -ተ construct before ዮርዳኖስ). In this
layer the stem has no row at all, and no surface containing ማዕዶ occurs
anywhere in these books, so no layer gloss and no in-corpus control
supports the ruling either way. The competing analysis was checked:
the verse's own verb belongs to ዐየነ (n7300, III,1 "tentoria ponere,
castra locare" — prop. to settle by a spring), but no noun ማዕይተ,
ማዕየን or መዓይን derived from it is attested in the CSV or in canon
(all 0×), and a locative "in the encampment of the Jordan" after a verb
that already says "he encamped" is the weaker reading; a spring-word
derivative (ዐይን) is likewise unattested in this shape. The bulk run's
other string, በማዕሌተ, is no lexeme on hand. The TEI spelling is the
grid's (LIT1819, ch. 15).

### Analysis

*Attested:* the lexeme, its river senses, and its Jordan collocation
(ማዕዶት n7334, headword, with ማዕዶተ ዮርዳኖስ as the entry's first
citation; 89× canon); the verse's frame — an invading army from Syria
and Damascus encamped at a Jordan station, sending its ultimatum into
Israel. *Inferred:* our string is that noun in this witness's
spelling, the locative of the encampment; between the entry's two
place senses, the ford (transitus, vadum) is the mustering station an
army sits on, and the far-bank sense is stated as the standing
alternative the same gloss would carry in other frames. *Unknown:* any
attestation of the exact string (canon 0×, Dillmann 0); a mechanism
for the ዶ→ይ substitution, which is a consonant step, not one of this
witness's vowel-order interchanges, and is disclosed as such.

**Recommendation: "at the ford of" — MEDIUM.** The entry's own first
citation is this collocation, and the bulk run saw the same target;
kept at MEDIUM — below the band's top — because the step from ማዕዶተ is
a consonant substitution attested nowhere, the exact string is 0×
everywhere, and the weaker camp analysis, though it rests on an
unattested noun, is stated rather than suppressed. The single
rendering takes the entry's transitus sense in the mustering frame:
"he encamped at the ford of the Jordan".

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ቍላፋን | 1M 24:1 | "the uncircumcised" | MEDIUM, top (the plural of ቈላፍ n3237 "praeputiatus, incircumcisus", presented in the entry's own citation — ኵሎሙ አሕዛብ ቈላፋን ነፍስቶሙ, Jer. 9:26 — and 14× canon; our spelling differs in the first vowel only and the exact string is attested nowhere; the stem has no layer row) |
| 2 | ቍልዒየ | 1M 36:22 | "my servant" | MEDIUM, top (ቍልዔ n3219 "famulus, minister", whose entry names ቍልዔ እግዚአብሔር the honorific of the pious; the 1cs form ቍልዔየ is 17× canon and the speaker and flanking epithets of the verse fix the suffix; ours differs in one vowel order, exact string 0×; the stem has no layer row) |
| 3 | በለይስ | 2M 16:6 | "fig" | MEDIUM, top (በለስ n3775 "ficus arbor, fructus", glossed in this layer and standing in this verse's first clause and in 16:5 as its own control; the chiasm assigns our slot the fig's role and the draft reads both clauses as figs; ours writes the ē with a glide ይ and is attested nowhere; the sycamore is a different word, ሰግላ) |
| 4 | በሐሚተ | 3M 2:6 | "slander of" | MEDIUM (ሐሜት n587 "convicium, contumelia, calumniatio", with the backbiter agent noun at n586; the construct before ቢጾሙ in Satan's catalogue of means, the draft's stretch rendering in the insult field; two spelling steps from a rare stem — ሐሜት 2× canon — the exact string and construct spelling both 0×, and the draft loose and offset; the heat alternative from ሐመመ's root sense stated and set aside, no Ge'ez noun of that root on hand carrying it) |
| 5 | በማዕይተ | 1M 15:2 | "at the ford of" | MEDIUM (ማዕዶት n7334, whose first citation is this collocation — ማዕዶተ ዮርዳኖስ, Jes. 8:23 — with the senses "ripa opposita" and "transitus i.e. vadum, Jud. 3:28"; 89× canon; ours differs by one consonant, ዶ→ይ, a step with no mechanism on hand, and the exact string is 0× everywhere; the far-bank sense and the weaker ዐየነ camp analysis both stated in the item; the stem has no layer row) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk took one skip — index 146's ቍፅለ, already glossed under the
2026-12-15 medium-class treatment — so the batch is indices 144, 145, 147,
148, 149. Landing-base arithmetic (verified live above): if all five
settle as recommended, **five** rows change from null for **+5 forms / +5
tokens**. From the current live base that is **4,338 → 4,343 forms,
13,249 → 13,254 tokens**. The live-error flags at the head of this file —
ሞዓ (1 token), ወሠራዊተ (2), ባዕዳነ (4), ፍቁርየ (1), ወይስሐቅ (4), ዘሠምረት (1),
አቡሆሙ (13), ሰብአ (6), ወእንሣእ (1), ንዋየክሙ (3), ያስሕቶሙ (2), ይትቄበል (1);
**twelve flags, 39 tokens in all** — are replacement-only and change no
totals. Eleven of the flag counter-glosses carry HIGH-grade evidence from
their own headwords or presented forms (ሞዓ n1481, ባዕዳነ n4091, ፍቁርየ
n9940, ወይስሐቅ n11062, ዘሠምረት n1726, አቡሆሙ n5601, ሰብአ n2714, ወእንሣእ
n4801, ንዋየክሙ n5083, ያስሕቶሙ n2491 family, ይትቄበል n3415/3416 family);
one is graded MEDIUM and is labeled as such in its entry (ወሠራዊተ — the
lexeme certain in both its military verses, but no Dillmann entry number
for ሠራዊት located in the CSV on hand). The cascade check found no
candidates, so no cascade gains ride with this batch. Adjacency items
ride with the batch for Kit's awareness, none of them settled by any
ruling here: ተአመኖ and አልቦሙ in item 1's verse; አግብርቲሁ (the servant
word in the 3ms suffix) and ነፍስየ in item 2's; ወተዓየነ, item 5's own verb;
ቢጾሙ and በፅልዕ, item 4's genitive and closing phrase; ቃልየ and its
prefixed relatives, batch 34's stem-family still awaiting the walk; and
ፅፅ at 1M 15:3, wearing its own entry's cross-reference stub where the
Josh. 9 formula leads one to expect ዕፅ "wood", recorded as an observation
with no counter-treatment proposed.
