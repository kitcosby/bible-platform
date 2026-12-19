# Batch 57 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 56, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 57 is indices 405–419 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **The two ends have fully met on this stretch**: the
coordination check in this pass — live layer read-only
(`bible_v2.db`, `mode=ro`) plus the tail store on Lampy
(`/home/mcpgw/projects/meqabyan-study/residue_batches/`) — found
**all fifteen forms already glossed live**, settled between
2026-12-15 and 2026-12-18 by the tail pace lane (batch 13, whose
mediums were brought under Kit's 2026-12-18 standing approval, and
its HIGHs applied under the 2026-12-14 blanket approval), by
cascade fixpoints at the tail-batch-2 close and with front batches
28–29 (Kit class approval 2026-12-15), and by two segmentation
unique parses. The tail lane's own `settled_skips.jsonl`
(2026-12-18) independently records five of the fifteen
(ወማዕደተ, ወሠርዓ, ወሥጋነሰ, ወረስይዋ, ወሰታይያን) as found already
settled. Each item's live evidence string was read in this pass and
its gloss verified against the verse and the lexicon; **no
disagreement was found for fourteen of the fifteen**. The one
exception is item 15 (ወሰታይያን), whose settlement is formal only:
it wears another word's entry text, and the defect is stated in
full in its section with a counter-gloss, for Kit's ruling with the
batch. Live glossed totals verified in this pass, read 2026-12-19:
**4,958 forms / 13,878 tokens** (null-gloss residue 4,318 forms /
8,416 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline
is the standing 176,042, not re-run in this read-only pass). This
dossier is held outside the bible-project tree until presented, per
the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. Hits: ወማዕደተ
(R2[290]; chainsB[407] form), ወሥጋነሰ (R2[295]; chainsB[411]
form), ወረስይዋ (R2[298]; chainsB[414] form), their targets ማዕደተ,
ሥጋነሰ and ረስየ (R2[197][2]/R2[298][2]; chainsB[342]/[414]), and
መምዕላይ (R1[9][2]; chainsA[17] target, the stem of item 4). Every
hit attaches to a form already settled, so **no cascade is
expected** from this batch: no open item glosses a recorded chain
target, and the flag corrections below replace glosses on forms
already glossed. The ይሰግዱ chain was re-checked: it still stands
gloss-NULL (route `segmentation`, recorded target ሰግዱ, at 1M
19:7), its standing rejection on person-marking unchanged, and
nothing in this batch touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Every counter-gloss proposed in this dossier is
a single rendering. (One settled item, ወራትዓ, carries a slash in
its live gloss as applied by the tail lane; it stands as settled
and is not re-opened here.)

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the live layer (`bible_v2.db`: `meqabyan_words` +
`verses` + `meqabyan_gloss`, read-only, including each item's
recorded evidence string); the tail store on Lampy
(`settled_skips.jsonl`; tail batch 16 stands open at 70/120,
`state.json` read 2026-12-19 — no batch-16 or batch-17 dossier
covers any of the fifteen, their settlements all predating it);
Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords) and
`dillmann_index.json`; canon counts from `canon_forms.json`
(`forms` subdict). All fifteen exact forms are canon 0×. Leslau
was not needed for any item or flag in this batch. The Wikisource
draft was not needed: no item required corroboration.

The batch's shape: fifteen settled forms (eight by tail batch 13
HIGHs, two by tail batch 13 mediums under the standing approval,
three by cascade, two by segmentation) and the batch's new content
is again its flag haul: **twenty wrong live glosses on other forms
in the touched verses, 28 tokens** — headlined by ይርግሞሙ "he
curses them" (3 tokens) wearing the entry for ለሖሳስ "whispering",
ወጽንዓ "and firmness" (3 tokens) wearing the entry for ጽንጹን
"fragile, worthless", አቡከ "your father" (2 tokens) wearing the
Apocalypse title note, and ምልዕት "full (of)" (2 tokens) wearing
the entry for ፓድረ "Jesuit". One further wrong gloss
(ወበበተስናነ) admits no verifiable counter-gloss and is filed as an
open question, and item 15's own worn gloss is defective in the
same way as the flags (see its section).

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty flags, 28 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged
form was checked in the corpus; all twenty carry non-null glosses,
so any correction Kit orders **replaces** an existing gloss and
changes no totals. The sweep covered each item's verse and its
immediate neighbours (±1 verse); it did not range further, and
that bound is stated plainly. The mechanisms are the standing
ones: citation's-other-member matches (flags 8, 13, 19),
wrong-entry attachments on segmentation/fold/canon-stem/headword
briefs (flags 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 14, 15, 16, 17,
18, 20), and a wrong-homograph neighbour entry (flag 7's class;
flag 4). No flag duplicates a flag filed by batches 42–49: the
touched verses are new ground for the flag sweep.

1. **ወጽንዓ (3 tokens: 1M 2:25; 1M 13:10; 1M 21:6, item 7's
   neighbouring verse) — "and firmness" wearing the entry for
   ጽንጹን "fragile, worthless".** Its live gloss (route
   `dillmann_body`, entry n9416) is the text of **ጽንጹን** (n9416:
   "part. fragilis, caducus, putridus, futilis: ብሂልሰ፤ ኢሀሎ፡
   ቃለ፡ እግዚአብሔር፤ ሕስው፡ ወጽንጹን፡ ኅሊና…"). All three occurrences
   stand in the one collocation: "ኩነነ ኀይለ ወጽንዓ — be **strength
   and firmness** for us" (1M 2:25); "ይሁቦሙ ኃይለ ወጽንዓ ለድኩማን —
   he gives **strength and firmness** to the weak" (1M 13:10);
   "ከመ ይኩኖ ኃይለ ወጽንዓ — that he be **strength and firmness**"
   (1M 21:6). The form is ወ + **ጽንዕ** (n9399: "subst. durities:
   ጽንዐ፡ ልብ… severitas, rigor… firmitas… constantia"). No
   fragility stands in any of the three clauses. Counter-gloss
   available: **"and firmness" (n9399)**. Removed gloss begins:
   "part. fragilis, caducus, putridus, futilis: ብሂልሰ፤ ኢሀሎ፡
   ቃለ፡ እግዚአብሔር፤ ሕስው፡ ወጽንጹን፡ ኅሊና፡ ነገር፡ ውእቱ…".
2. **በሀገሮሙ (1 token: 1M 16:2, item 2's neighbouring verse) —
   "in their cities" wearing the entry for አጽንዐ "to harden".**
   Its live gloss (route `canon_stem`, target ሀገሮሙ, entry
   n9393) is the text of **አጽንዐ** (n9393: "II,1 durum et firmum
   reddere, indurare, obfirmare"). The clause is the peoples
   catalogue: "ወኵሎሙ አሕዛብ በሀገሮሙ ወበበነገዶሙ ወበበሥርዓቶሙ
   ወበበአድዋሌሆሙ — and all the peoples **in their cities**, in
   their tribes, in their ordinances, in their districts". The
   form is በ + **ሀገር** (n127: "subst.… ager cultus, terra…",
   the city/land headword) + the 3pl suffix. No hardening stands
   in the form. Counter-gloss available: **"in their cities"
   (n127)**. Removed gloss begins: "II,1 durum et firmum reddere,
   indurare, obfirmare: ዋዕየ፡ ፀሓይ፡ ያየብሳ፡ ለምድር፡ ወለጽቡር፡
   ወያጸንዕ፡ መሬታ…".
3. **ምልዕት (2 tokens: 1M 16:9; 2M 1:9, item 9's verse) — "full
   (of)" wearing the entry for ፓድረ "Jesuit".** Its live gloss
   (route `segmentation`, target ምልዕተ, entry n12843) is the
   text of **ፓድረ** (n12843: "pādra, Pl. ፓድሮች pādročč Jesuit,
   member of the Society of Jesus"). Both occurrences read the
   same: "አንተ ምልዕት ጽድቀ — you [the city] **full of**
   righteousness" (1M 16:9); "ሀገረ እግዚአብሔር እንተ ምልዕት ጽድቀ
   ወቅድሳተ — the city of God, **full of** righteousness and
   holiness" (2M 1:9). The form is the feminine participle of
   **መልአ** (n1086: "I,1… implere, replere, complere"). No Jesuit
   stands in either clause. Counter-gloss available: **"full
   (of)" (n1086)**. Removed gloss begins: "pādra, Pl. ፓድሮች፡
   pādročč Jesuit, member of the Society of Jesus ወኮነ፡ ምክንያተ፡
   ስደቶሙ…".
4. **ከልዕ (1 token: 1M 21:6, item 3's neighbouring verse) —
   "two" wearing the entry for ጳጳስ "pope, bishop".** Its live
   gloss (route `fold_canon`, target ከልእ, entry n9109) is the
   text of **ጳጳስ** (n9109: "subst. m., Pl. ጳጳሳት: sc. ὁ πάππας
   papa i.e. presbyter, episcopus, archiepiscopus"). The clause:
   "ወሶቤሃኒ ከልዕ እምሀብት ዘወሀቦ — and when **two** of the gifts
   he had given [had come]…", in the Manasseh narrative's
   counting frame. The form is the numeral ከልእ (canon 2×) in
   its -ዕ spelling. No bishop stands in the clause.
   Counter-gloss available: **"two" — MEDIUM, top of band**
   (stated: the numeral's own Dillmann headword row was not
   sighted in the CSV in this pass; the identification rests on
   the canon-attested form and the counting frame, and the
   exact string is canon 0× under this spelling). Removed gloss
   begins: "subst. m., Pl. ጳጳሳት፡ sc. ὁ πάππας papa i.e.
   presbyter, episcopus, archiepiscopus, ἐπίσκοπος…".
5. **ይኩኖ (2 tokens: 1M 21:6, item 3's neighbouring verse;
   2M 4:21) — "that he be" wearing the entry for ቤዛ
   "ransom".** Its live gloss (route `dillmann_body`, entry
   n4133) is the text of **ቤዛ** (n4133: "subst. redemptio…
   redemptionis pretium, compensatio, piaculum"). Both
   occurrences are the subjunctive of **ኮነ** (n6290: "I,1…
   exsistit, accidit, fuit") + the 3ms suffix: "ከመ ይኩኖ ኃይለ
   ወጽንዓ — **that he be** strength and firmness [for him]" (1M
   21:6); "ከመ ይኩኖ መርሐ — **that he be** a guide, and not
   separate from the congregation of Israel" (2M 4:21). No
   ransom stands in either clause. Counter-gloss available:
   **"that he be" (n6290)**. Removed gloss begins: "subst.
   redemptio Jes. 63,4. redemptionis pretium, (compensatio,
   piaculum vel placamen, pretium): λύτρον, λύτρα…".
6. **ይራእዩ (1 token: 1M 22:4, item 12's neighbouring verse) —
   "they see" wearing the entry for ተሀጕለ "to perish".** Its
   live gloss (route `segmentation`, target ራእዩ, entry n118)
   is the text of **ተሀጕለ** (n118: "III,1 (ad interitum vocari,
   i.e.) perire, interire, perdi, pessum ire"). The clause:
   "እንዘ ይራእዩ ወይሰምዑ ኢያሠነዩ ፍኖቶሙ — while **they see** and
   hear, they did not better their ways". The form is the
   imperfect of **ርእየ** (n2239: "I,1… Imperf. ይሬኢ"). No
   perishing stands in the form. Counter-gloss available:
   **"they see" (n2239) — MEDIUM, top of band** (the stem is a
   headword and the clause fixes the sense; stated: our
   imperfect writes ይራእዩ plene against the entry's ይሬኢ).
   Removed gloss begins: "(nonnunquam ተሀጐለ፡) III,1 (ad
   interitum vocari, i.e.) perire, interire, perdi, pessum
   ire (ἀπόλλυμαι, ἀπώλωλα)…".
7. **ኄረ (1 token: 1M 22:5, item 12's verse) — "good" wearing
   the root-note entry ኄረ "rad. inus."** Its live gloss (route
   `dillmann_headword`, entry n4636) is the text of **ኄረ**
   (n4636: "rad. inus., cogn. cum ኀረየ et ኀየሰ q.v.; arab.
   خَارَ praehabuit, praetulit, elegit") — the etymology stub
   for the root, not the adjective's gloss. The clause: "አላ
   ኩን ኄረ ወየዋሃ ወራትዓ — but be **good** and gentle and
   upright", the middle member of the three-term exhortation
   (item 12 is its third member). The adjective is **ኄር**
   (n4637: "adj.… bonus, praestans, egregius"). Counter-gloss
   available: **"good" (n4637)**. Removed gloss: the whole
   n4636 root note.
8. **ወሰካርያን (1 token: 1M 24:10, item 15's verse) — "and
   drunkards" wearing the entry for ሰቃዪ "cupbearer".** Its
   live gloss (route `dillmann_body`, entry n2673) is the text
   of **ሰቃዪ** (n2673: "n. ag. rigator, transl. potator") —
   whose own citation is this verse's list: "ሥሡዓን፡ በላዕያን፡
   ወሰቃይያን፡ ወሰካርያን፡ Macc. f. 9". The form stands in the
   vice list as the plural of **ሰካሪ** (n2892: "n. ag.…
   ebriosus, bibax, vinolentus; Pl. ሰካርያን") — the entry
   itself gives our exact plural. No cupbearer stands in the
   form. Counter-gloss available: **"and drunkards" (n2892)**.
   Removed gloss begins: "n. ag. rigator, transl. potator:
   ሥሡዓን፡ በላዕያን፡ ወሰቃይያን፡ ወሰካርያን፡ Macc. f. 9."
9. **አትክልተ (1 token: 1M 27:6, item 5's neighbouring verse)
   — "plants" wearing the entry for ትክት "menstruating".**
   Its live gloss (route `segmentation`, target ትክልተ, entry
   n4342) is the text of **ትክት** (n4342: "(pro ትክትት, fem.
   part. ትኩት) menstrua, fluxu mensium laborans, Gen. 31,35;
   Lev. 15,20…"). The clause is the third day of the creation
   account: "ገብረ እግዚአብሔር አትክልተ ዲቤሁ ለየብስ ወኵሎ ሣዕረ
   ወዕፀወ — God made the **plants** upon it for the dry land,
   and all grass and trees". The form is the construct state
   of **አትክልት**, the plural **ተክል** (n4333: "subst.…
   Pl. አትክልት, rarius ተክላት… plantatio, plantarium") itself
   presents. No menstruation stands in the clause.
   Counter-gloss available: **"plants" (n4333)**. Removed
   gloss begins: "(pro ትክትት፡, fem. part. ትኩት፡) menstrua,
   fluxu mensium laborans, Gen. 31,35; Lev. 15,20; Lev.
   15,33…".
10. **ለየብስ (1 token: 1M 27:6, item 5's neighbouring verse)
    — "for the dry land" wearing the entry for መለከ "to
    rule".** Its live gloss (route `dillmann_body`, entry
    n1098) is the text of **መለከ** (n1098: "I,1… possidere,
    regnavit"). Same clause as flag 9: "አትክልተ ዲቤሁ ለየብስ —
    the plants upon it **for the dry land**". The form is ለ +
    **የብስ** (n7759: "subst.… aridum vel siccum i.e. terra vel
    continens (opp. aquae, fluviis, mari): Gen. 1,9; Gen.
    1,10"). No ruling stands in the form. Counter-gloss
    available: **"for the dry land" (n7759)**. Removed gloss
    begins: "I,1 [مَلَكَ possedit, regnavit; מָלַךְ regnavit]
    Subj. ይምልክ፡ possidere, dominio tenere, occupare…".
11. **መብልዓ (2 tokens: 1M 27:7, item 5's verse; 2M 1:10,
    item 9's neighbouring verse) — "food" wearing the entry
    for ተሀከየ "to be slothful".** Its live gloss (route
    `dillmann_body`, entry n55) is the text of **ተሀከየ**
    (n55: "III,1 segnitiae vel desidiae deditum esse; segnem,
    pigrum, otiosum, tardum esse vel fieri"). Both occurrences
    read "food": "ወሠርዓ መብልዓ ለኵሉ እንስሳ ወአራዊት — and he
    ordained **food** for every beast and [wild] animal" (1M
    27:7, item 5's own clause); "ለአግብርቲከ መብልዓ ለአዕዋፈ
    ሰማይ — your servants as **food** for the birds of heaven"
    (2M 1:10). The form is the ም- noun of **በልዐ** (n3794:
    "I,1… edere, comedere"). No sloth stands in either
    clause. Counter-gloss available: **"food" (n3794)**.
    Removed gloss begins: "III,1 segnitiae vel desidiae
    deditum esse; segnem, pigrum, otiosum, tardum esse vel
    fieri: አፍቀሩ፡ ጽሕ፡ በእገሪሆሙ፡ ወኢይትሀከዩ፡ Jer. 14,10…".
12. **አቡከ (2 tokens: 2M 6:16; 2M 6:21, item 4's verse) —
    "your father" wearing the አቡቀለምሲስ Apocalypse note.**
    Its live gloss (route `segmentation`, target አቡ, entry
    n5634) is the text standing under **አቡ** (n5634), which
    is entirely the note on the corrupted loanword:
    "ቀለምሲስ: አቡቀለምሲስ: n. peregr. corruptum sc. ἀποκάλυψις
    i.e. Apocalypsis Joannis, liber N.T." Both occurrences
    are the common noun + the 2ms suffix: "ትፌጽም… ምስለ
    ዲያብሎስ አቡከ — you will be finished… with the devil
    **your father**" (2M 6:16); "እለ አዖረ አቡከ ሰይጣን ልቦሙ —
    whose hearts **your father** Satan blinded" (2M 6:21).
    The stem is **አብ** (n5601: "subst.… אָב, אַבָּא… m.").
    No Apocalypse stands in either clause. Counter-gloss
    available: **"your father" (n5601)**. Removed gloss
    begins: "ቀለምሲስ፡ አቡቀለምሲስ፡ n. peregr. corruptum sc.
    ἀποκάλυψις i.e. Apocalypsis Joannis, liber N.T., ut:
    ራእየ፡ ዮሐንስ፡ አቡቀለምሲስ፡ Sx. Tachs. 1…".
13. **ይርግሞሙ (3 tokens: 2M 10:6, item 8's verse; 2M 10:7;
    2M 10:9) — "he curses them" wearing the entry for ለሖሳስ
    "whispering".** Its live gloss (route `dillmann_body`,
    entry n208) is the text of **ለሖሳስ** (n208: "n. act.
    susurrus, mussitatio, loquela (vel vox) submissa"). All
    three occurrences stand in the Balaam pericope: "ወፈቀደ
    ይርግሞሙ ለደቂቀ እስራኤል — and he wanted **to curse** the
    children of Israel" (10:6); "ከመ ይርግሞሙ — **that he
    curse them**" (10:7); "አዘዘ ከመ ይርግሞሙ — he commanded
    **that he curse them**" (10:9). The form is the
    subjunctive of **ረገመ** (n2370: "I,1… maledicere,
    exsecrari", Subj. ይርግም presented in its entry) + the
    3pl suffix. No whispering stands in any of the three
    clauses. Counter-gloss available: **"he curses them"
    (n2370)**. Removed gloss begins: "n. act. susurrus,
    mussitatio, loquela (vel vox) submissa: ይትናገሩ፡
    በለሖሳስ፡ Jes. 8,6; አርአዮሙ፡ በለሖሳስ፡ መጻሕፍቲሁ…".
14. **ወእምእከየ (1 token: 2M 12:13, item 11's verse) — "and
    because of the wickedness of" wearing the entry for
    ተሠውጠ "to turn back".** Its live gloss (route
    `canon_stem`, target እምእከየ, entry n1920) is the text of
    **ተሠውጠ** (n1920: "III,1 retro se vertere, reverti,
    redire, revenire"). The clause is the angel of death's
    errand: "ወተአጐለ እምስነ ንብረቱ ወእምብዝኃ ትዕቢቱ ወእምእከየ
    ምግባሩ — and he perished because of his manner of life,
    and the greatness of his pride, **and because of the
    wickedness of** his deeds". The form is ወ + እም + **እከየ**,
    the construct of **እከይ** (n5809: "subst. malitia,
    pravitas, improbitas" — the stem of batch 49's items 13
    and 14). No turning-back stands in the form.
    Counter-gloss available: **"and because of the
    wickedness of" (n5809)**. Removed gloss begins: "III,1
    retro se vertere, reverti, redire, revenire (tam de
    motu revertendi coepto quam finito) ἐπι-, ἀνα-,
    ὑποστρέφειν…".
15. **ኢትመውት (1 token: 2M 14:3, item 7's neighbouring
    verse) — "does not die" wearing the entry for ሐሰ "God
    forbid".** Its live gloss (route `dillmann_body`, entry
    n680) is the text of **ሓሰ** (n680: "et frequentius ሐሰ…
    i.q. arab. حَاشَ لِلهِ" — the aversion particle). The
    clause is the resurrection argument: "ነፍሰ እመኒ ሞተ ሥጋ
    ኢትመውት — if the soul dies, the flesh **does not die**".
    The form is ኢ + the imperfect of **ሞተ** (n1472: "I,1…
    mori"). No aversion stands in the form. Counter-gloss
    available: **"does not die" (n1472)**. Removed gloss
    begins: "et frequentius ሐሰ፡ [de quo vid. gramm. § 163,3
    et gramm. § 199,d; i.q. arab. حَاشَ لِلهِ, حَاشَالَكَ…".
16. **ወዕፄያትኒ (1 token: 2M 14:4, item 7's verse) — "and the
    trees too" wearing the entry for ቃህም "ants".** Its live
    gloss (route `canon_stem`, target ወዕፄያት, entry n3173)
    is the text of **ቃህም** (n3173: "subst.… formicarum
    species; μύρμηξ"). The clause: "አራዊት ይበልዕዋ ወዕፄያትኒ
    ይበልዕዋ በውስተ መቃብር — beasts devour it, **and the trees
    too** devour it, in the graves". The form is ወ + the
    plural of **ዕፅ** (n7419: "subst.… [עֵץ]") + the
    additive -ኒ. No ants stand in the clause. Counter-gloss
    available: **"and the trees too" (n7419) — MEDIUM, top
    of band** (the stem is a headword and the clause fixes
    the sense; stated: the plural ዕፄያት is not the plural
    the entry presents — ዕፀው, rarius አዕፀው — though the
    formation is regular). Removed gloss begins: "et ቅህም፡
    subst. (m. Prov. 6,6), coll. et sing., formicarum
    species; μύρμηξ, ተመየጥ፡ ኀበ፡ ቃህም፡ ሀካይ፡ Prov. 6,6…".
17. **ኢይስሐብክሙ (1 token: 3M 6:9, item 14's neighbouring
    verse) — "that it not draw you (pl.)" wearing the entry
    for ሕንቃቄ "propensity".** Its live gloss (route
    `segmentation`, target ይስሐብክሙ, entry n800) is the text
    of **ሕንቃቄ** (n800: "subst. (meticulosus natura, Lud.)
    propensio, proclivitas") — the same text the verse's own
    ወሕንቋቌ rightly wears four positions earlier. The clause:
    "ከመ ኢይስሐብክሙ ውስተ ፍትወተ ከንቱ — so **that it not draw
    you** into vain desire". The form is ኢ + the subjunctive
    of **ሰሐበ** (n2481: "I,1… trahere (ducere)", Subj.
    ይስሐብ presented in its entry) + the 2pl suffix. No
    propensity stands in the form. Counter-gloss available:
    **"that it not draw you (pl.)" (n2481)**. Removed gloss
    begins: "subst. (meticulosus natura, Lud.) propensio,
    proclivitas: ኢይኩን፡ በላዕሌክሙ፡ ነውረ፡ እኩየ፡ ወሕንቃቄ፡
    አፍቅሮተ፡ ተድላ…".
18. **ወኢየኃድር (1 token: 3M 6:9, item 14's neighbouring
    verse) — "and does not dwell" wearing the entry for
    አውፋሪ, an Aksumite title.** Its live gloss (route
    `dillmann_body`, target አውፋሪ, entry n12712) is the text
    of **አውፋሪ** (n12712: "ʾawfāri subst. (title) precise
    meaning unknown, 'a title bestowed by the rulers of
    Aksum'"). The clause: "ወኢየኃድር ላዕሌሃ መንፈሰ ሕይወት አላ
    የኃድር ላዕሌሃ መንፈስ ዲያብሎስ — and the spirit of life
    **does not dwell** upon her, but the spirit of the devil
    dwells upon her". The form is ወ + ኢ + the imperfect of
    **ኀደረ** (n4656: "I,1… commoratus fuit, substitit…",
    26× canon), its first radical spelled ኃ as the verse's
    own second half (የኃድር) also spells it. No royal title
    stands in the clause. Counter-gloss available: **"and
    does not dwell" (n4656) — MEDIUM, top of band** (the
    stem is a headword and the same-verse doublet spelling
    fixes the identification; stated: the negative
    imperfect string itself is attested nowhere).
    Removed gloss begins: "ʾawfāri subst. (title) precise
    meaning unknown, 'a title bestowed by the rulers of
    Aksum', D. Conti Rossini in Rend. Acc. Lincei…".
19. **ወበኪነ (1 token: 3M 9:12, item 10's verse) — "and by
    the skill of" wearing the entry for አፍርንጊ "the
    Franks".** Its live gloss (route `canon_stem`, target
    በኪነ, entry n10968) is the text of **አፍርንጊ** (n10968:
    "Franci") — whose own citation contains our form in our
    sense: "ወዝንቱ፡ ግብር፡ ኮነ፡ በኪነ፡ ኪነቶሙ፡ ለሶርያ — and
    this work was [done] **by the skill of** their craft
    for Syria". The clause: "ወበኪነ ጥበቡ ዓመዳ ለሰማይ
    በነፋስ — **and by the skill of** His wisdom He propped
    up the heaven with wind". The form is ወ + በ + **ኪነ**,
    the construct of **ኪን** (n6336: "subst.… ars, ars
    operosa, opificium, artificium: τέχνη"). No Franks stand
    in the clause. Counter-gloss available: **"and by the
    skill of" (n6336)**. Removed gloss begins: ", አፍርንጌ፡,
    አፍርንግ፡, አፍርንጅ፡ Franci. || ʾafrǝngi, ʾafrǝnge,
    ʾafrǝng, ʾafrǝnǧ ወዝንቱ፡ ግብር፡ ኮነ፡ በኪነ፡ ኪነቶሙ፡
    ለሶርያ፡ ወአርሞን…".
20. **ለተባዕታይ (1 token: 3M 9:12, item 10's verse) — "for
    the males" wearing the entry for ሠቅ "sackcloth" — the
    preceding token's own gloss, duplicated.** Its live
    gloss (route `dillmann_body`, entry n1825) is the text
    of **ሠቅ** (n1825: "subst.… שַׂק, ܣܰܩܳܐ cilicium,
    pannus") — identical to the gloss the immediately
    preceding token ሠቅ itself wears in the same verse. The
    clause: "ወረብቦ ከመ ሠቅ ለተባዕታይ ማይ — and He spread it
    out like a sackcloth **for the males** of the water"
    (item 10's clause; ተባዕታይ, the male/upper waters). The
    form is ለ + the plural of **ተባዕት** (n4301: "subst. et
    adj.… mas, masculus"). No second sackcloth stands in
    the form. Counter-gloss available: **"for the males"
    (n4301)**. Removed gloss: the whole ሠቅ entry text,
    identical to the preceding token's.

Adjacency notes (verse-mates and near forms, not flags):
**መምዕልያን** (1 token at 2M 6:21, item 4's verse, wearing the
full entry text of መምዕሊ n6936 — NOT flagged: that entry's own
variant list presents መምዕላይ, so the text is the lexeme's own
entry and the display is the layer's lexicon-dump grain, exactly
as batch 49 treated ከዩ); **ወአጽድቅ** (1 token at 1M 22:6,
wearing the noun entry of its own root ጽድቅ n9563 for a
causative verb form — same-root derivative, grain convention,
not flagged); **ወሕንቋቌ** (3M 6:9, wearing n800's text rightly —
it is flag 17's wrongly-copied source, not itself a flag);
**ወፍ / ሬያተ** (3M 9:13, the artifact_split pair for ወፍሬያተ
"and fruits of" — ruled artifact labels naming their join, not
flags); **ኢረስየ** (1M 21:5, cascade "he did not lay on", the
chain sibling of item 9's target — settled, not a flag);
**አራዊተ** (2M 14:4, gloss NULL — item 13's stem standing
unprefixed in item 7's verse, awaiting the walk); **ወበላዕያን**
(1M 24:10, gloss NULL — the "and eaters" member of item 15's
list, awaiting the walk).

**Open question, not a flag.** **ወበበተስናነ** (1 token: 1M
16:2, item 2's neighbouring verse): its live gloss (route
`segmentation`, recorded target ተስናነ, entry n3740) is the
text of **በ** (n3740: "praepos. insepar. [בְּ…]") — the bare
preposition's entry, which cannot be the sense of the whole
form ወ + በ + በ + ተስናነ standing in the appurtenance list
("in their cities, in their tribes, in their ordinances, in
their districts, ወበበተስናነ ብሔሮሙ — and in the … of their
lands"). The gloss is wrong with the same certainty as the
twenty flags, but **ተስናነ is attested nowhere as a headword**
(no CSV headword or body hit located in this pass, canon 0×)
and no stem parse survived scrutiny, so no counter-gloss can
be verified — named as an open question for a future
case-by-case ruling (Leslau the unchecked avenue), not a flag.

---

## Item 1 — ወማክርቲሁ — "and his counsellor" — SETTLED

Bulk-run row: tokens 1; candidate "and his counsellor"; missing
"target ማክርቲሁ and ወማክርቲሁ not in Dillmann headwords". Ref: 3M
9:10 (only occurrence). Live layer: gloss **"and his counsellor"**,
route `kit_ruling`. Canon: 0×.

Status: **already settled** — not re-recommended. The row's
recorded evidence: tail batch 13 medium, brought under Kit's
2026-12-18 standing approval (batch 13 closed immediately before
the approval landed and was brought under the rule by the applying
script). Verification this pass: the verse is the Isa. 40:13
pericope — "መኑ ያአምር ኀይለ እግዚአብሔር ወመኑ ማክርቲሁ ወምስለ መኑ
ተማከረ — who knows the power of the LORD, and who [is] **his
counsellor**, and with whom did he take counsel?" — with ወ +
ማክርቲሁ + the 3ms suffix, the noun of the ምክር family (መከረ
n1442, whose verse-mates ወተማከሩ and ተማከረ in the same pericope
wear its text). The bulk-run candidate and the live gloss agree
word for word. No flag arises from this verse beyond its
neighbours already covered.

## Item 2 — ወማዕደተ — "and the far shore" — SETTLED

Bulk-run row: tokens 1; candidate "and the far shore"; missing
"stem ማዕደተ attested as a component but not an independent
headword". Ref: 1M 16:1 (only occurrence). Live layer: gloss
**"and the far shore"**, route `cascade_chain`, recorded target
ማዕደተ. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
cascade at the tail-batch-2 close, 2026-12-15, under Kit's
2026-12-15 class approval; the recorded target ማዕደተ was itself
glossed by Kit ruling (front batch 24) with Kit's wording "the
far shore". Class membership: recorded-target chains, R2[290] /
chainsB[407] — the chain's own form. Verification this pass: the
clause is the peoples' settlement — "ወአሕዛብ ብዙኃን እለ ሀለው
ውስተ ሐይቀ ባሕር ወማዕደተ ፈለገ ዮርዳኖስ — and many peoples who
dwell on the shore of the sea and **the far shore** of the
Jordan stream". The live gloss is Kit's ruled wording for the
stem with the proven ወ- composed. (The tail lane's
`settled_skips.jsonl`, 2026-12-18, records this form as found
already settled.)

## Item 3 — ወምናሴሰ — "and Manasseh (as for Manasseh)" — SETTLED

Bulk-run row: tokens 1; candidate "and Manasseh"; missing "stem
ምናሴ attested as a component but not an independent headword".
Ref: 1M 21:5 (only occurrence). Live layer: gloss **"and
Manasseh (as for Manasseh)"**, route `kit_ruling`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13 medium, brought under Kit's 2026-12-18 standing
approval. Verification this pass: the verse enumerates the
household — "አቡሆሙ አዛርያ ወአዛርያኒ አቡሁ ለኢዮብ ወኢዮብኒ አቡሁ
ለይስሐቅ ወይስሐቅኒ አቡሁ ለምናሴ ወምናሴሰ አቡሁ ለነዳባ — Azariah their
father, Azariah father of Job, Job father of Isaac, Isaac father
of Manasseh, **and Manasseh** father of Nadab" — with the verse's
own ለምናሴ wearing the proper name's entry (ምናሴ n10291) and
our form carrying ወ + the topic suffix -ሰ ("as for"), which
the live gloss's parenthetical renders. The gloss's parenthetical
is the layer's record of the topic marking, not a dual rendering.
No flag arises from this verse (ኢረስየ, the chain sibling of item
9's target, stands settled).

## Item 4 — ወምዕላይ — "and the tyrant" — SETTLED

Bulk-run row: tokens 1; candidate "and the tyrant"; missing
"one-edit variants መምዕላይ, ወማዕላይ of the same gloss; not
unique". Ref: 2M 6:21 (only occurrence). Live layer: gloss
**"and the tyrant"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence, read in this pass: "Same-verse
doublet with the lexeme's own plural, plus lexicon attestation:
Dillmann entry 6936 gives መምዕላይ 'subversor reipublicae
perfidus, tyrannus, dominus'". Verification this pass: the verse
pairs the form with that plural in one clause — "አዖረ አቡከ
ሰይጣን ልቦሙ ለመምዕልያን ወለገብርተ ክብርተ ወምዕላይ ዘይጼንዖሙ — your
father Satan blinded their hearts, [the hearts] of the tyrants
and the makers of glory, **and the tyrant** who rules over
them" — መምዕልያን wearing n6936's own text (see the adjacency
notes) and ወምዕላይ the singular with ወ-. The bulk-run
candidate and the live gloss agree. (The batch's flags 12 and
the መምዕልያን adjacency note both come from this verse.)

## Item 5 — ወሠርዓ — "He ordained, laid down." — SETTLED

Bulk-run row: tokens 1; candidate "and he ordained, established";
missing "target ሠርዓ and ወሠርዓ not in Dillmann headwords". Ref:
1M 27:7 (only occurrence). Live layer: gloss **"He ordained,
laid down."**, route `segmentation`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
segmentation unique parse ወ + ሠርዓ; the tail lane's
`settled_skips.jsonl` (2026-12-18) independently records the
form as found already settled. Verification this pass: the
verse is the creation ordinance — "ወሠርዓ መብልዓ ለኵሉ እንስሳ
ወአራዊት ወለኵሎሙ አዕዋፈ ሰማይ ወሠርዖሙ መብልዐ ለኵሉ አራዊተ ምድር —
and **he ordained** food for every beast and wild animal and
for all the birds of heaven, and ordained for them food, for
all the beasts of the earth" — with ሠርዓ and its suffixed
doublet ሠርዖሙ (wearing ሠርዐ n1800's text) in the one verse,
and the stem a headword family (ሠርዐ n1800 "I,1 [ܫܪܥ]… subst.
ሠርዕ"). The live gloss's capital and full stop are its applied
form and stand as settled; the sense agrees with the stem.
(Flags 9, 10 and 11 all come from this verse and its
predecessor.)

## Item 6 — ወሠነዩ — "and they became more beautiful" — SETTLED

Bulk-run row: tokens 1; candidate "and they became more
beautiful"; missing "stem ሠነዩ attested as a component but not
an independent headword". Ref: 1M 2:28 (only occurrence). Live
layer: gloss **"and they became more beautiful"**, route
`pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Unambiguous stem +
proven-affix analysis: ወ- 'and' + ሠነዩ, 3mp perfect of ሠነየ
'formosum, speciosum, pulchrum esse vel fieri' — to be or
become beautiful (Dillmann entry 1… [ሠነየ])". Verification
this pass: the clause is the youths' beauty outshining the
sun — "ሳህዮሙ ወሠነዩ እምዘቀዳሚ ወአንጸባረቀ ገጸ ዝኩ ሕፃን ሙሴ — their
beauty, and **they became more beautiful** than before, and
the face of that child Moses shone". The bulk-run candidate
and the live gloss agree word for word. No flag arises from
this verse.

## Item 7 — ወሥጋነሰ — "and our flesh" — SETTLED

Bulk-run row: tokens 1; candidate "and our flesh"; missing
"stem ሥጋነሰ attested as a component but not an independent
headword". Ref: 2M 14:4 (only occurrence). Live layer: gloss
**"and our flesh"**, route `cascade_chain`, recorded target
ሥጋነሰ. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
cascade applied with front batch 28, 2026-12-15, under Kit's
2026-12-15 class approval; the recorded target ሥጋነሰ was
glossed "our flesh" in that batch. Class membership:
recorded-target chains, R2[295] / chainsB[411] — the chain's
own form. Verification this pass: the clause is the
resurrection confession — "ኢይትነሥአ ሥጋነ ዘሞተ ወሥጋነሰ ይትነሥአ
— the flesh that died will not rise [say they]; **and our
flesh** will rise" — with the stem ሥጋ (n2003: "subst. f. et
m.… caro") + the 1pl suffix. The live gloss agrees. (Flag 16
comes from this verse; flag 15 from its predecessor.)

## Item 8 — ወሦዓ — "and he offered a sacrifice" — SETTLED

Bulk-run row: tokens 1; candidate "and he offered a sacrifice";
missing "one-edit variants ሦዐ, ሦዓ, ወሠውዐ of the same gloss; not
unique". Ref: 2M 10:6 (only occurrence). Live layer: gloss
**"and he offered a sacrifice"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Lexicon attestation for the
variant stem itself: Dillmann entry 1905 (ሠውዐ I,1
'sacrificare, sacrificium facere') records the by-form ሦዐ
(śoʿa) I,1, subj[unctive]…". Verification this pass: the clause
is Balaam's altar — "ወሦዓ መሥዋዕተ ወጠብሐ አባግዓ — and **he
offered a sacrifice** and slaughtered sheep" — the by-form
doing the entry's own work, with መሥዋዕተ in the same clause.
The bulk-run candidate and the live gloss agree. (Flag 13
covers this verse and its two successors.)

## Item 9 — ወረስይዋ — "and he laid on her" — SETTLED

Bulk-run row: tokens 1; candidate "and he laid on her"; missing
"stem ረስየ attested as a component but not an independent
headword". Ref: 2M 1:9 (only occurrence). Live layer: gloss
**"and he laid on her"**, route `cascade_chain`, recorded
target ረስየ. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
cascade applied with front batch 29, 2026-12-15, under Kit's
2026-12-15 class approval; the recorded target ረስየ was glossed
"he laid on him" in batch 28, and ወ + the target with the -ዋ
(her) suffix composes the live gloss. Class membership:
recorded-target chains, R2[298] / chainsB[414] — the chain's own
form. Verification this pass: the clause is Jerusalem's
desolation — "ወረስይዋ ላዕሌሃ ጕንደ እስጢፋኖስ ወረሰይዋ በሰይፈ — and
he laid on her the stump of Stephen(?), and laid on her the
sword" — with the unprefixed doublet ወረሰይዋ beside it in the
same verse. The tail lane's `settled_skips.jsonl` (2026-12-18)
independently records the form as found already settled. (Flag
3's second token stands in this verse; flag 11's second token
in its successor.)

## Item 10 — ወረብቦ — "and he spread it out" — SETTLED

Bulk-run row: tokens 1; candidate "and he spread it out";
missing "target ረብቦ not in Dillmann headwords". Ref: 3M 9:12
(only occurrence). Live layer: gloss **"and he spread it
out"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Unambiguous stem +
proven-affix analysis: ወ- 'and' + ረብቦ, the syncopated
spelling of ረበቦ, 3ms perfect of ረበበ I,1 'pandere, expandere,
extendere' (Dillmann entry 2169)". Verification this pass: the
clause is God spreading the heaven — "ወረብቦ ከመ ሠቅ ለተባዕታይ
ማይ ወበኪነ ጥበቡ ዓመዳ ለሰማይ በነፋስ — and **he spread it out**
like a sackcloth for the males of the water, and by the skill
of His wisdom propped up the heaven with wind". The bulk-run
candidate and the live gloss agree. (Flags 19 and 20 both come
from this verse.)

## Item 11 — ወረዶ — "and he came down on him" — SETTLED

Bulk-run row: tokens 1; candidate "and he came down on him";
missing "target ወረዶ not in Dillmann headwords". Ref: 2M
12:13 (only occurrence). Live layer: gloss **"and he came down
on him"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Lexicon attestation for the
form itself plus a proven suffix: ወረደ is itself a Dillmann
headword, entry 6556, I,1 'descendere' (subj. ይረድ, imperat.
ረድ)…". Verification this pass: the clause is the angel of
death's descent on the boaster — "ወመላእከ ሞትኒ ወረዶ ላዕሌሁ ወወለዶ
ውስተ ሞት ወአምጽአ ላዕሌሁ ጽልመተ — and the angel of death **came
down on him** and cast him into death and brought darkness
upon him". The bulk-run candidate and the live gloss agree.
(Flag 14 comes from this verse.)

## Item 12 — ወራትዓ — "and righteous/upright" — SETTLED

Bulk-run row: tokens 1; candidate "and righteous/upright";
missing "one-edit variants ራትዓ, ወራተዓ, ራተዓ of the same gloss;
not unique". Ref: 1M 22:5 (only occurrence). Live layer: gloss
**"and righteous/upright"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Unambiguous stem +
proven-affix analysis: ወ- 'and' + ራትዓ, the accusative form of
ራትዕ, participle 'rectus, probus, sincerus, verus' (Dillmann
entry 2202, rātǝʿ)". Verification this pass: the clause is the
three-term exhortation — "አላ ኩን ኄረ ወየዋሃ ወራትዓ ወተዐገሥ ሎቱ
በምጽዋተከ — but be good and gentle **and upright**, and be
patient toward him in your almsgiving". The live gloss's slash
is its applied form; under the 2026-12-15 wording rule it
stands as settled and is not re-opened here (see the header
note). (Flag 7 comes from this verse; flag 6 from its
predecessor.)

## Item 13 — ወራዊት — "and wild beasts" — SETTLED

Bulk-run row: tokens 1; candidate "and wild beasts"; missing
"one-edit variants አራዊተ, ሠራዊት, አራዊት of the same gloss; not
unique". Ref: 1M 4:5 (only occurrence). Live layer: gloss
**"and wild beasts"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Unambiguous stem +
proven-affix analysis with the referent fixed by the adjacent
verse: ወ- 'and' + አራዊት 'wild beasts', the plural of አርዌ
(Dillmann entry 5523)". Verification this pass: the adjacent
verse (1M 4:4) reads "ወኩሎሙ ምውታነ ሰብእ ትኩኖ ሥጋሆሙ ለአራዊት —
and all their dead shall be food for the wild beasts", and
item 13's clause continues the list of the dead's consumers —
"ወኩሉ እለ ይመውት ኢተረፈ ዘእምኔሆሙ ሥጋሆሙ ለአዕዋፍ ወራዊት ይትመዘቦ —
and of all who die, nothing of them remains; their flesh is
snatched away by the birds **and wild beasts**". The bulk-run
candidate and the live gloss agree. No flag arises from this
verse.

## Item 14 — ወርኀበ — "and he grew broad (waxed fat)" — SETTLED

Bulk-run row: tokens 1; candidate "and he grew broad (waxed
fat)"; missing "target ርኀበ not in Dillmann headwords". Ref:
3M 6:10 (only occurrence). Live layer: gloss **"and he grew
broad (waxed fat)"**, route `pace_high`. Canon: 0×.

Status: **already settled** — not re-recommended. Provenance:
tail batch 13, applied under the 2026-12-14 HIGH blanket
approval. Its recorded evidence: "Lexicon attestation for the
stem with the very source verse cited, plus unambiguous
segmentation: ወ- 'and' + ርኀበ, 3ms perfect of ርሕበ I,1
'amplum, latum, spatiosum esse v[el fieri]'…". Verification
this pass: the clause is the Deut. 32:15 Jeshurun pericope —
"በልዐ ወጸግበ ወረኀበ ወገድለ እምኔሁ — he ate and was full **and
grew broad** and waxed fat; he forsook [God]" — with ገድለ
"waxed fat" beside it in the same clause. The bulk-run
candidate and the live gloss agree word for word. (Flags 17
and 18 come from this item's neighbouring verse 3M 6:9.)

## Item 15 — ወሰታይያን — segmentation settlement whose gloss is another word's entry text — SETTLED, WITH A DEFECT STATED

Bulk-run row: tokens 1; candidate "n. ag., fem. በላዒት, Pl. c.
በላዕት, Pl. m. በላዕያን: edens, comedens, devorans, vescens,
(edax, vorax), qui edit Gen. 27,33; Jer. 22,25; Job 3,5. 24.
31,40; Ps. 126,5; 1 Cor. 9,7; Mt. 11,18. 19, qui manducat";
missing "stem attested only as a mention inside an unrelated
entry (በላዒ n3802); demoted from Layer 3". Ref: 1M 24:10 (only
occurrence). Live layer: gloss **the full text of the በላዒ
entry (n3802)**, route `segmentation`, recorded target
ወሰታይያነ. Canon: 0×.

Status: **already settled** — not re-recommended — **but the
settlement is formal only, and the defect is stated here in
full for Kit's ruling with the batch.** Provenance:
segmentation unique parse (ወ + ሰታይያነ); the tail lane's
`settled_skips.jsonl` (2026-12-18) records the form as found
already settled and itself describes what it wears: "Dillmann
entry text for በላዒ worn as gloss: 'devouring, devourer'".
The defect: n3802 is the agent-noun entry for **በልዐ "to eat"**
— "edens, comedens, devorans, vescens" — while our form is the
agent-noun plural of the parallel root **ሰትየ "to drink"**:
ሰታይ "drinker" + the plural -ያን, standing in the verse's vice
list "ዘሰብእ ስሱዓን ወበላዕያን ወሰታይያን ወሰካርያን ይጸልእ እግዚአብሔር
— the man [who is] insatiable, and eaters, **and drinkers**,
and drunkards, the LORD hates" — where በላዕያን "eaters" stands
gloss-NULL two positions earlier and ወሰካርያን "and drunkards"
is flag 8 above. Read as it stands, the layer tells a reader
that the "drinkers" member of the list means "eaters".
Counter-gloss available for a correction ruling: **"and
drinkers"** (the agent noun of ሰትየ, the list's own parallel
structure; the ሰትየ family's headword entry was not re-pulled
in this pass, so the counter-gloss is graded on the parse and
the list, not on a sighted entry — stated plainly). The item
is not numbered among the twenty flags only because the flags
section is by construction for other forms in the touched
verses; it belongs to the same class and should be ruled with
them.

---

## Summary — batch 57

| # | Form | Tokens | Ref | Status | Live gloss |
|---|------|--------|-----|--------|------------|
| 1 | ወማክርቲሁ | 1 | 3M 9:10 | SETTLED (kit_ruling, tail 13 medium, standing approval) | and his counsellor |
| 2 | ወማዕደተ | 1 | 1M 16:1 | SETTLED (cascade, tail-batch-2 close) | and the far shore |
| 3 | ወምናሴሰ | 1 | 1M 21:5 | SETTLED (kit_ruling, tail 13 medium, standing approval) | and Manasseh (as for Manasseh) |
| 4 | ወምዕላይ | 1 | 2M 6:21 | SETTLED (pace_high, tail 13) | and the tyrant |
| 5 | ወሠርዓ | 1 | 1M 27:7 | SETTLED (segmentation) | He ordained, laid down. |
| 6 | ወሠነዩ | 1 | 1M 2:28 | SETTLED (pace_high, tail 13) | and they became more beautiful |
| 7 | ወሥጋነሰ | 1 | 2M 14:4 | SETTLED (cascade, with batch 28) | and our flesh |
| 8 | ወሦዓ | 1 | 2M 10:6 | SETTLED (pace_high, tail 13) | and he offered a sacrifice |
| 9 | ወረስይዋ | 1 | 2M 1:9 | SETTLED (cascade, with batch 29) | and he laid on her |
| 10 | ወረብቦ | 1 | 3M 9:12 | SETTLED (pace_high, tail 13) | and he spread it out |
| 11 | ወረዶ | 1 | 2M 12:13 | SETTLED (pace_high, tail 13) | and he came down on him |
| 12 | ወራትዓ | 1 | 1M 22:5 | SETTLED (pace_high, tail 13) | and righteous/upright |
| 13 | ወራዊት | 1 | 1M 4:5 | SETTLED (pace_high, tail 13) | and wild beasts |
| 14 | ወርኀበ | 1 | 3M 6:10 | SETTLED (pace_high, tail 13) | and he grew broad (waxed fat) |
| 15 | ወሰታይያን | 1 | 1M 24:10 | SETTLED (segmentation) — **gloss defective, see item** | [n3802 በላዒ entry text] |

- New recommendations: **0** (no form needs one).
- HOLDs: **0**.
- Already settled: **15 of 15** — eight tail-batch-13 HIGHs,
  two tail-batch-13 mediums under the 2026-12-18 standing
  approval, three cascades (2026-12-15 class approval), two
  segmentation unique parses. Fourteen verified in agreement
  with the verse and the lexicon in this pass.
- Flagged errors: **20 wrong live glosses on other forms, 28
  tokens**, all with verified counter-glosses (three capped at
  MEDIUM top with the limit stated: ከልዕ "two", ይራእዩ "they
  see", ወዕፄያትኒ "and the trees too"; a fourth MEDIUM-top
  cap stands on ወኢየኃድር "and does not dwell").
  Corrections replace existing glosses — no totals change.
- Item-15 defect: ወሰታይያን wears the በላዒ "eater" entry text
  where its own sense is "and drinkers" — counter-gloss
  available, presented for ruling with the flags.
- Open question (1): ወበበተስናነ (1M 16:2) — gloss certainly
  wrong (the bare preposition's entry text), stem ተስናነ
  attested nowhere; no counter-gloss verifiable; Leslau the
  unchecked avenue.
- Cascades expected: **none** (every recorded-class hit
  attaches to a form already settled; the ይሰግዱ chain stands
  NULL and untouched).
- Standing holds: none of the fifteen is on the standing-hold
  list; none appears in this batch.

---
RULED by Kit 2026-12-19 02:57 PT: "Proceed with batch 57, and also correct ወሰታይያን to 'and drinkers'" — the 20 corrections approved PLUS the caveat correction ወሰታይያን -> "and drinkers" (1M 24:10; 21 corrections total for this batch). All of batches 50-57 are now ruled; the combined apply follows in one transaction.
