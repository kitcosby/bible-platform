# Batch 42 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 41, in
list order — the first front batch at the enlarged size Kit ordered
2026-12-19 (front batches of 15 rulings, tail batches of 120).
Research only — nothing here is a ruling and nothing has been
written to the gloss layer. Batch 42 is indices 180–194 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); batch 41 (indices 175–179) was ruled, applied and
verified, and the batch-41 open-questions research round's two
counter-glosses (ወቦአመ "and when", ዘአድኃ "who saved them") were
ruled by Kit 2026-12-19 and applied. **No skip was needed**: indices
180–194 are all currently null-gloss in the layer, route
`unresolved`, recorded target NULL, one token each, so the batch is
those fifteen in order — ተላቢ, ተሐወሩ, ተመውዓ, ተመይጦታ, ተማሰሎ,
ተማዕኩ, ተሠውዑ, ተረሰዮ, ተሰመዩ, ተሰበሩ, ተቃውም, ተበዓዱ, ተብለነ,
ተኃድጉ, ተኃፍር. Live glossed totals verified in this pass, read
2026-12-19 (`bible_v2.db`, `mode=ro`; totals and the batch forms
only — no full FK or quick_check re-run): **4,889 forms / 13,801
tokens** (null-gloss residue 4,387 forms / 8,493 tokens of 9,276
forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass). This dossier is held
outside the bible-project tree until presented, per the batch-38
precedent.

Class-approval check (Kit, 2026-12-15): none of the fifteen falls
in a blanket-approved class as recorded, so none of them would
settle without Kit. All fifteen, plus their candidate stems, were
searched against the recorded class lists (`recorded_classes.json`
R1/R2; `classes_parsed.json` constructs / chainsA / chainsB) as
form, stem and target. No construct, no chain form and no recorded
chain target matches any of the fifteen. The only stem-adjacent hits
concern other forms: መይጠ stands as a recorded construct of stem
መይጥ (constructs[23]) — a different form from item 4's ተመይጦታ;
ረስየ, ሰማዕ and ይሠውዑ stand as chain targets of other, unnamed
forms — none of them is an item, stem or target in this batch. So
**no cascade is expected from this batch**, and the ይሰግዱ chain is
untouched by it (ሰግዱ is not an item, stem or target here); its
standing rejection on person-marking is unchanged.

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
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the
Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (all fifteen batch
forms spot-checked in the TEI with the grid's spelling, one
occurrence each — the eight 1M forms in LIT1819Maccab.xml, ተማሰሎ
and ተብለነ in LIT5840SecondEthioMaccabees.xml, the five 3M forms in
LIT5839ThirdEthioMaccabees.xml); canon counts from
`canon_forms.json` (`forms` subdict, 82 canon files, 518,791
tokens). The Wikisource community draft translations (CC BY-SA 4.0,
via Amharic) are cited only as sense corroboration where their
alignment matches the grid's, and every citation below was checked
for alignment before use: the 1M draft covers chapters 1–7 only and
runs one behind at the end of chapter 6 (its 32 is the grid's
6:31), so items 1, 2, 6, 7, 10 and 12 (1M 8:32, 35:2, 12:15, 3:12,
3:27, 12:27) have **no draft corroboration**; the 2M draft's 11:5
aligns with the grid (its [5] is the grid's 11:5); the 3M draft's
chapter 2 carries the grid's 2:18 clause at its [17] and 2:19 at
its [18] (its ordering elsewhere in the chapter diverges, so the
corroboration there is clause-level), its 4:5–6 align with the
grid, and its 9:33–34 align clause-level with the grid. Leslau's
Comparative Dictionary is not held in the local sources (the
bulk-run query tooling holds no text for these forms) and was not
consulted; where it is the missing witness, that is stated.

The batch's shape: the enlarged batch is dominated by ተ- stem
verbs, most of them hapax spellings one step off a Dillmann
headword — two carried by headword derived stems (items 3, 4's
stem), two by same-verse doublets with settled glosses (items 12,
15), one by a regular stem + affix analysis (item 10), one a split
tail whose head stands gloss-NULL in the same verse (item 5), and
four that cannot be verified at all and hold (items 1, 6, 11, 13).
The flag haul is the largest yet: twenty-four wrong live glosses,
58 tokens — headlined by ቤተ "house of" (12 tokens) wearing the
verb "to pass the night", ሥጋት "bodies" (5) wearing "to make old",
በትዕቢትከ "in your pride" (5) wearing "to dare", and አዕፅምቲሆሙ
"their bones" (4) wearing "to lead away".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty-four flags, 58 tokens in all. Every row below was re-read
from the live DB in this pass, and every occurrence of each flagged
form was checked in the corpus; all twenty-four carry non-null
glosses, so any correction Kit orders **replaces** an existing
gloss and changes no totals. The sweep covered each item's verse
and its immediate neighbours (±1 verse); it did not range further,
and that bound is stated plainly. The mechanisms are the standing
ones: citation's-other-member matches (flags 3, 6, 7, 11, 12, 13,
14, 15, 21), wrong-entry attachments on segmentation/fold/
canon-stem briefs (flags 1, 2, 4, 5, 8, 9, 10, 16, 17, 18, 19, 20,
22, 23, 24).

1. **ወብዙኃን (1 token: 1M 3:27, item 10's verse) — "and many"
   wearing the entry for ልብስ "garment".** Its live gloss (route
   `dillmann_body`, entry n283) is the text of **ልብስ** (n283:
   "subst.… vestimentum, vestis (ἱμάτιον, ἔνδυμα)… Plur. አልባስ").
   The form is ወ + the plural of **ብዙኅ** (n4102: "part. et adj.
   multus… ብዙኃን አዕርክት Sir. 28,13" — the entry presents our very
   plural), standing at the head of item 10's stampede clause:
   "ወብዙኃን ተሰበሩ እንዘ ይጸአቁ በፍርሃት — **and many** were broken,
   as they pressed on one another in fear". No garment stands in
   the clause. Counter-gloss available: **"and many" (n4102)**.
   Removed gloss begins: "subst., plerumque m., Plur. አልባስ,
   Pl. Pl. አልባሳት (ut Esr. 17,70). vestimentum, vestis…".
2. **ቤተ (12 tokens: 1M 3:15; 1M 3:32 ×2; 1M 6:35; 1M 6:36;
   1M 17:1; 1M 29:15; 1M 29:16; 1M 30:1; 1M 35:2, item 2's verse;
   2M 11:11; 2M 11:20) — "house of" wearing the entry for the verb
   ቢተ "to pass the night".** Its live gloss (route
   `dillmann_headword`, entry n4112) is the text of **ቢተ** (n4112:
   "I,1… Subj. ይቢት pernoctare, noctem transigere, alicubi noctu
   manere…"). All twelve occurrences are the construct of **ቤት**
   (n4114: "subst.… domus, domicilium") before a noun: "ነበሩ ውስተ
   ቤተ ሞቅሕ ሠሉሰ ዕለተ — they were in the **house of** confinement
   (prison) three days" (1M 3:15); "ቤተ ዳዊት… ወቤተ ሳኦል — the
   **house of** David… and the **house of** Saul" (1M 6:35); "ዘርዐ
   ቤተ ሳኦል — the seed of the **house of** Saul" (1M 6:36); "ከይደ
   ቤተ መቅደሱ — he trod the **house of** his sanctuary" (1M 17:1);
   "በውስተ ቤተ እግዚአብሔር — in the **house of** God" (1M 29:15;
   29:16; 2M 11:11); "ጾላዕኪ ቤተ ሳኦል — I abhor the **house of**
   Saul" (1M 30:1); "እለ ተሐወሩ ቤተ መያሲ — who go about the
   **house of** the wine-seller" (1M 35:2); "በቤተ መቅደስ — in the
   **house of** the sanctuary" (2M 11:20). Not one of the twelve
   is the verb. Counter-gloss available: **"house of" (n4114)**.
   Removed gloss begins: "I,1 [arm. בּוּת…] Subj. ይቢት
   pernoctare, noctem transigere…".
3. **ለሔዋን (1 token: 3M 2:19, item 8's neighbouring verse) — "to
   Eve" wearing the entry for ሕብለት "craft, ruse".** Its live
   gloss (route `dillmann_body`, entry n13085) is the text of
   **ሕብለት** (n13085: "ḥǝblat «ruse»… በሕብለት አስሐታ ከይሲ ለሔዋን —
   by craft the serpent led **Eve** astray", Ms. BAVet33 — our
   exact string inside that citation, there the object of the
   leading-astray). The form is ለ + **ሔዋን**, the proper name Eve
   (no CSV headword; the name is its own evidence), and the
   occurrence reads the same way: "ወሶበ አስሐትካ ለሔዋን እንተ ተፈጥረት
   ከመ ርግብ የዋሕ — and when you led **Eve** astray, who was
   created like a gentle dove". No ruse stands in the form.
   Counter-gloss available: **"to Eve"** (proper name; the wrong
   entry's own citation uses the string in this sense). Removed
   gloss begins: "ḥǝblat ሕብለት ḥǝblat «ruse» (ce nom d'action du
   fondamental simple…)".
4. **ኢፈቀዱ (1 token: 3M 9:32, item 11's neighbouring verse) —
   "they did not desire" wearing the entry for the noun "idol-
   offering".** Its live gloss (route `dillmann_body`, entry
   n7578) is the text of the offering-noun entry (n7578: "part.
   immolatus, in specie quod Diis idolisve immolatum est,
   idolothytum…") — and that entry's own citation contains our
   form in the verb sense: "Ananias Azarias Misael **ኢፈቀዱ** ከመ
   ይብልዑ እምዝቡሓት ባዕዳን — Ananias, Azariah and Misael **did not
   desire** to eat of the sacrifices of strangers" (Sx. Genb. 10).
   The form is ኢ + the 3mpl perfect of **ፈቀደ** (n9950: "I,1…
   velle, cupere, praemissa negatione nolle"), and the occurrence
   reads the same: "እስመ ኢፈቀዱ ወድሰ እግዚአብሔር — because **they
   did not desire** to praise God". No idol-offering stands in the
   clause. Counter-gloss available: **"they did not desire"
   (n9950)**. Removed gloss begins: "part. immolatus, in specie
   quod Diis idolisve immolatum est, idolothytum…".
5. **ነሥአከ (1 token: 3M 4:4, item 9's neighbouring verse) — "you
   took" wearing the entry for the suffix particle -ከ/-ሂ
   "also".** Its live gloss (route `dillmann_body`, entry n5) is
   the text of the pronominal-suffix entry (n5: "adv. suff., a
   radice pronominali propagatum… etiam, quoque, item (et ipse)").
   The form is the 2ms perfect of **ነሥአ** (n4801: "I,1… suscipere,
   tollere, elevare"), ነሥአ + the proven 2ms perfect ending -ከ:
   "ወአንተሰ በትዕቢትከ ነሥአከ መንበረ ልዑል እግዚአብሔር — but you, in your
   pride, **took** the throne of the Most High God". No "also"
   stands in the form. Counter-gloss available: **"you took"
   (n4801)**. Removed gloss begins: "adv. suff., a radice
   pronominali propagatum (gramm. § 62,1,b…) etiam, quoque…".
6. **ዘወሀበክ (1 token: 3M 4:4, item 9's neighbouring verse) —
   "which he gave you" wearing the entry for ሄይከል "temple".**
   Its live gloss (route `segmentation`, target ዘወሀበ, entry n83)
   is the text of **ሄይከል** (n83: "nom. peregr. הֵיכָל… templum in
   genere, templum Hierosolymitanum in specie…"). The form is ዘ +
   **ወሀበ** (n6398: "I,1… dare") + the 2ms object suffix: "መንበረ
   ልዑል እግዚአብሔር ዘወሀበክ እምኵሎሙ እለ ከማከ — the throne of the Most
   High God, **which he gave you** above all those like you". No
   temple stands in the form. Counter-gloss available: **"which
   he gave you" (n6398)**. Removed gloss begins: "nom. peregr.,
   הֵיכָל, ܗܰܝܟܠܳܐ, هَيْكَلٌ 1) templum in genere…".
7. **እምሥጋክሙ (2 tokens: 3M 6:1, item 14's verse; 3M 9:20) —
   "from your bodies" wearing the entry for ፍትው "desirable".**
   Its live gloss (route `dillmann_body`, entry n10001) is the
   text of **ፍትው** (n10001: "part. desiderabilis, exoptandus,
   jucundus, suavis… ዝክርክሙ ፍትው እምሥጋክሙ መዋቲ Sx. Tachs. 28" —
   our exact string inside that citation). The form is እም + **ሥጋ**
   (n2003: "subst.… caro") + the 2mpl suffix, and both occurrences
   read the same: "አመ ትወጽእ ነፍስ ክሙ እምሥጋክሙ — when your soul
   goes out **from your bodies**" (3M 6:1); "ወዘእንበለ ትፃዕ ነፍስክሙ
   እምሥጋክሙ — and [the soul] that does not depart **from your
   bodies**" (3M 9:20). No desirability stands in the form.
   Counter-gloss available: **"from your bodies" (n2003)**.
   Removed gloss begins: "part. desiderabilis, exoptandus,
   jucundus, suavis, Org. 2; Cant. 5,16 var.…".
8. **ወተዘከሩ (1 token: 3M 6:1, item 14's verse) — "and remember"
   wearing an entry headed "wandering".** Its live gloss (route
   `segmentation`, target ተዘከሩ, entry n2929) is the text of an
   entry headed "n. act. erratio, vagatio, peregrinationis" —
   whose own citation shows the remember sense: "እስመ ተዘከሩ
   በስክየት ምግባሮሙ ἐμέμνηντο γὰρ τῶν ἔργων — for **they
   remembered** their works in their sojourning" (Sap. 19,10).
   The form is ወ + the 2mpl imperative of **ተዘከረ** (n7649:
   "III,2 reminisci, recordari, meminisse"), opening item 14's
   verse: "ወተዘከሩ ዕለተ ሞትክሙ — **and remember** the day of your
   death". No wandering stands in the form. Counter-gloss
   available: **"and remember" (n7649)**. Removed gloss: the whole
   "n. act. erratio, vagatio, peregrinationis…" text.
9. **ትብጻሕየ (1 token: 3M 10:14, item 15's verse) — "my arrival"
   wearing the entry for ጸሎት "prayer".** Its live gloss (route
   `segmentation`, target ትብጻሕ, entry n9180) is the text of
   **ጸሎት** (n9180: "subst.… precatio, preces ad Deum fusae,
   oratio"). The form is the verbal noun of **በጽሐ** (n4190: "I,1…
   pervenire, advenire") + the 1s suffix: "ወእምቅድመ ትብጻሕየ
   አስተፋጥን ለገቢረ ንስሐ — and before **my arrival**, hasten to make
   repentance". No prayer stands in the form. Counter-gloss
   available: **"my arrival" (n4190) — MEDIUM, top of band** (the
   stem is a headword and the clause fixes the sense; the suffix
   analysis forks — a 2ms-imperfect + 1s-object reading "before
   you reach me" cannot be excluded, and either reading removes
   the prayer entry). Removed gloss begins: "subst., m. et fem.,
   Pl. ጸሎታት [a verbo tertiae ወ formatum…] precatio…".
10. **ትትወደስ (1 token: 3M 10:14, item 15's verse) — "you will be
    praised" wearing the entry for ነፈሰ "to breathe out, rest".**
    Its live gloss (route `segmentation`, target ደስ, entry n5321)
    is the text of **ነፈሰ** (n5321: "II,1 exhalare, exspirare…
    respirare, recipere animam, recreari, requiescere"). The form
    is the 2ms imperfect of the t-stem of **ወደሰ** (n6746: "I,2…
    laudare, collaudare, commendare"), in item 15's own clause:
    "አላ ከመ ትትወደስ ምስለ እለ ይትዌደስ በስነ ምግባሮሙ — but that **you
    may be praised** with those who are praised for the goodness
    of their works" — the verse-mate ይትዌደስ carrying the same
    stem, and Kit's own gloss for ወድሰ at 3M 9:32 standing in this
    layer as "to praise (God)". No breathing stands in the form.
    Counter-gloss available: **"you will be praised" (n6746)**.
    Removed gloss begins: "II,1 exhalare, exspirare: አራዊት
    ዘያነፍሱ እሳተ…".
11. **አዕፅምቲሆሙ (4 tokens: 1M 3:22; 1M 10:4; 1M 10:5; 3M 9:33,
    item 11's verse) — "their bones" wearing the entry for ወሰደ
    "to lead, carry".** Its live gloss (route `fold_canon`, target
    አዕጽምቲሆሙ, entry n6593) is the text of **ወሰደ** (n6593: "I,1…
    Subj. ይውስድ… ducere et ferre… ducere"). The form is the plural
    of **ዐጽም** (n7381: "os, vid. sub ዐፅም") + the 3mpl suffix, and
    all four occurrences read "their bones": "ከመ ይፈጽምዎሙ ሶቤሃ
    ምስለ አዕፅምቲሆሙ — that they might finish them then, together
    with **their bones**" (1M 3:22); "መቃብር ወበልየ አዕፅምቲሆሙ —
    tombs and the decay of **their bones**" (1M 10:4); "በአይቲ
    ይትነሥኡ አዕፅምቲሆሙ ለምውታን — by which **the bones** of the dead
    **will rise**" (1M 10:5); "ወተቀጥቀጡ አዕፅምቲሆሙ — and **their
    bones** were crushed" (3M 9:33). No leading-away stands in the
    form. Counter-gloss available: **"their bones" (n7381)**.
    Removed gloss begins: "I,1 [fortasse primitus ponere, שִׁית,
    יָסַד] Subj. ይውስድ…".
12. **ሥጋት (5 tokens: 2M 14:6; 2M 14:33 ×2; 3M 9:34, item 11's
    neighbouring verse, ×2) — "bodies" wearing the entry for
    አብለየ "to make old, wear out".** Its live gloss (route
    `segmentation`, target ሥጋተ, entry n3806) is the text of
    **አብለየ** (n3806: "II,1 vetustescere sinere vel facere,
    vetustate, senio, putredine consumere… ወትሔድስ ሥጋተ — and
    renews the bodies", Fal. f. 67 — our stem inside that
    citation). The form is the plural of **ሥጋ** (n2003, whose
    entry presents "Pl. (signif. 2) ሥጋት"), and all five
    occurrences are resurrection passages reading "bodies":
    "ወበይእቲ ይትረከቡ ሥጋት እለ በልዩ — and there are found the **bodies**
    that have decayed" (2M 14:6); "ወይትጋብኡ ሥጋት ውስተ መካናቲሆሙ…
    ወይገብኡ ነፍሳት ውስተ ሥጋት — and the **bodies** are gathered into
    their places… and souls return into the **bodies**" (2M 14:33);
    "ይትነሥኡ ሥጋት ወይገብዑ ነፍሳት ውስተ ሥጋት — **bodies** will rise,
    and souls will return into the **bodies**" (3M 9:34). No
    making-old stands in the form. Counter-gloss available:
    **"bodies" (n2003)**. Removed gloss begins: "II,1
    vetustescere sinere vel facere, vetustate, senio, putredine
    consumere…".
13. **ለአጋግ (1 token: 1M 6:32, item 4's neighbouring verse) —
    "to Agag" wearing the entry for ምናኔ "rejection".** Its live
    gloss (route `dillmann_body`, entry n1384) is the text of
    **ምናኔ** (n1384: "subst. repudiatio, aspernatio act.: እመ ሖረ
    በትምይንት ወምናኔ በከመ ገብረ ለአጋግ Did. 4" — our exact string
    inside that citation). The form is ለ + **አጋግ**, the proper
    name of the Amalekite king: "ወግዖ ለአጋግ ንጉሠ አማሌቅ — and he
    … **Agag**, king of Amalek" (see the open question on ወግዖ
    below). No rejection stands in the form. Counter-gloss
    available: **"to Agag"** (proper name; the wrong entry's own
    citation uses the string in this sense). Removed gloss begins:
    "subst. repdudiatio, aspernatio act.…".
14. **በዓቢይ (1 token: 1M 3:11, item 7's neighbouring verse) —
    "with great" wearing the entry for አስተላከፈ "to dash against
    each other".** Its live gloss (route `dillmann_body`, entry
    n13008) is the text of **አስተላከፈ** (n13008: "ʾastalākafa IV,3
    faire s'entre-choquer… ኢያአርፎን አስተላክፎ በዓቢይ ኃይል ለአፃብዒሁ —
    with **great** force", BnF Éthiopien d'Abbadie 211 — our exact
    string inside that citation). The form is በ + **ዓቢይ** (n7164:
    "adj.… magnus"), and the occurrence reads the same: "ወአኃጕል
    ስነ ላህይክሙ በዓቢይ ምንዳቤ — and I will destroy the beauty of
    your youth with **great** affliction". No dashing-together
    stands in the form. Counter-gloss available: **"with great"
    (n7164)**. Removed gloss begins: "ʾastalākafa አስተላከፈ
    ʾastalākafa IV,3 faire s'entre-choquer…".
15. **ይበቍልኑ (3 tokens: 1M 8:32 ×2; 1M 8:33, item 1's verse and
    its neighbour) — "does it sprout" wearing the entry for ገውዝ
    "walnut".** Its live gloss (route `dillmann_body`, target
    ገውዝ, entry n8551) is the text of **ገውዝ** (n8551: "subst.…
    nux, juglans: ገውዝ ወለውዝ Hos. 4,13; እመ ተከልከ ገውዘ ይበቍልኑ
    ወይን Macc. f. 5" — our exact string inside that citation,
    quoted from this corpus's own source text). The form is the
    3ms imperfect of the verb behind **በቍል** (n3960: "subst.…
    proventus terrae i.e. planta, herba, olus") + the interrogative
    -ኑ, and all three occurrences are item 1's rhetorical
    questions: "ለእመ ተክልከ በለሰ ቦኑ ይበቍልኑ ለውዘ — if you plant a
    fig, **does an almond sprout** for you?" (1M 8:32); "ወለእመ
    ተከልከ ገውዘ ይበቍልኑ ለከ ወይነ — and if you plant a walnut,
    **does a vine sprout** for you?" (1M 8:32); "ወለእመ ተከልከ
    ጥዑመ ፍሬ ይበቍልኑ መሪረ — and if you plant a sweet fruit,
    **does bitterness sprout**?" (1M 8:33). No walnut stands in the
    verb. Counter-gloss available: **"does it sprout" (n3960)**.
    Removed gloss begins: "subst. [אֱגוֹז…] nux, juglans: ገውዝ
    ወለውዝ Hos. 4,13…".
16. **ኃያላነ (4 tokens: 1M 35:1, item 2's neighbouring verse;
    2M 12:1; 2M 19:10; 2M 19:11) — "mighty ones" wearing a modern
    entry for ወባት "defender who sides with the wronged".** Its
    live gloss (route `dillmann_body`, target ወባት, entry n12631)
    is the text of **ወባት** (n12631: "wabbāt subst., defender who
    spontaneously sides with the wronged party 1537a…"). The form
    is the plural of ኃያል "mighty" (from **ኃይል** n4628: "subst.…
    vis, vires, robur, potentia"), and all four occurrences read
    "mighty ones": "አሌ ለክሙ ኃያላነ እስራኤል — woe to you, **mighty
    men** of Israel" (1M 35:1; the same woe at 2M 12:1); "ዘአስተጋባዕከ
    ብዙኃነ ኃያላነ ነገሥት — you who gathered many **mighty ones**,
    kings" (2M 19:10); "ወኢኀደገ ኃያላነ ወፅኑዓነ — and he did not
    abandon the **mighty** and the strong" (2M 19:11). No
    wronged-party defender stands in any of the four.
    Counter-gloss available: **"mighty ones" (n4628) — MEDIUM, top
    of band** (the adjective ኃያል is not itself a CSV headword;
    the counter rests on the ኃይል entry, the regular plural, and
    the four clauses). Removed gloss begins: "wabbāt subst.,
    defender who spontaneously sides with the wronged party
    1537a…".
17. **ኢንስግድ (1 token: 1M 3:13, item 7's neighbouring verse) —
    "we do not prostrate" wearing the entry for ሰጋድ "almond
    tree".** Its live gloss (route `segmentation`, target ንስግድ,
    entry n3069) is the text of **ሰጋድ** (n3069: "(v. ሰጋድ) subst.
    amygdala arbor [almond tree] Kuf. 21"). The form is ኢ + the
    1pl imperfect of **ሰገደ** (n3070: "I,1… se prosternere vel
    procumbere coram aliquo… adorare" — the entry presents our
    very form: "ንሰግድ ወሰጊደነ ንገብእ Kuf. 18"), in the martyrs'
    answer to item 7's king: "ንሕነሰ ኢንስግድ ወኢንሠውዕ ለአማልክት
    ርኩሳን — as for us, **we do not prostrate** and we do not
    sacrifice to unclean gods". No almond tree stands in the
    clause. Counter-gloss available: **"we do not prostrate"
    (n3070)**. Removed gloss: the whole "(v. ሰጋድ) subst. amygdala
    arbor…" text.
18. **ወአፍቀሮ (3 tokens: 1M 17:6; 2M 11:5, item 5's verse;
    3M 2:3) — "and he loved" wearing the entry for the relative
    pronoun ዘ.** Its live gloss (route `segmentation`, target
    አፍቀሮ, entry n7441) is the text of the relative-pronoun entry
    (n7441: "pron. rel. et conj. rel.… Pron. rel.: Sing. m. ዘ,
    fem. እንተ, Pl. c. እለ qui, quae, quod…"). The form is ወ +
    **አፍቀረ** (n9936: "II,1 carum habere, diligere, amare") + the
    3ms suffix, and all three occurrences read "and he loved":
    "ውእቱሰ ለእግዚአብሔር ትሕትና ወየውሃት ወአፍቀሮ ቢጽ ወአምዕዖ እኁ — he is,
    toward God, humility and gentleness, **and he loved** his
    neighbour and hated his brother['s evil]" (1M 17:6); item 5's
    verse (2M 11:5); "ወአፍቀሮ አራዝ — **and he loved** …" (3M 2:3).
    The unsuffixed አፍቀሮ stands glossed "he loved" from this same
    entry at 2M 11:6 in this layer. No relative pronoun stands in
    the form. Counter-gloss available: **"and he loved" (n9936)**.
    Removed gloss begins: "pron. rel. et conj. rel. (gramm. § 147;
    gramm. § 169,5)…".
19. **ይሰይሞሙ (1 token: 2M 11:5, item 5's verse) — "he appoints
    them" wearing an entry for ጸሐፈ "to write" (the census
    entry).** Its live gloss (route `segmentation`, target
    ሰይሞሙ, entry n9218) is the text of the writing/census entry
    (n9218: "subst. descriptio i.e. census: ἀπογραφή Luc. 2,2…").
    The form is the 3ms imperfect of the II,1 of **ሤመ** (n1951:
    "I,1… ponere, collocare" — the verb whose noun ሢመተ is
    "office, appointment"; cf. ነሥአ's entry: "ነሥአ ሢመተ — he took
    office") + the 3mpl object suffix, closing item 5's verse:
    "እስመ ለካህናትኒ ይሰይሞሙ — because **he appoints them** as
    priests". The 2M draft (aligned at 11:5) renders the clause
    "for He appointed the priests". No census stands in the form.
    Counter-gloss available: **"he appoints them" (n1951) —
    MEDIUM, top of band** (the II,1 stem is regular from the
    headword and the clause and draft fix the sense; the entry
    presents the I,1, not the derived form). Removed gloss begins:
    "subst. descriptio i.e. census: ἀπογραφή Luc. 2,2…".
20. **ወሱራፌል (2 tokens: 3M 4:5, item 9's verse; 3M 4:6) — "and
    seraphim" wearing the entry for ከለለ "to crown".** Its live
    gloss (route `dillmann_body`, entry n5987) is the text of
    **ከለለ** (n5987: "I,2… 1) coronare, c. Acc. pers.…"). The form
    is ወ + **ሱራፌል**, the seraphim, standing in both occurrences
    in the fixed pair with ኪሩቤል: "ይሰፍሑ ክነፊሆሙ ኪሩቤል ወሱራፌል
    እለ ይሴብሕዎ — the cherubim **and seraphim** spread their wings,
    who praise him" (3M 4:5; repeated 4:6). No crowning stands in
    the form. Counter-gloss available: **"and seraphim"** (proper
    name of the angel order; no CSV entry — the pair with ኪሩቤል
    in both occurrences is the evidence). Removed gloss begins:
    "I,2 كَلَّ II… 1) coronare, c. Acc. pers.: ከለላሃ…".
21. **ዘብርሃን (2 tokens: 1M 6:7; 3M 9:33, item 11's verse) — "of
    light" wearing the entry for ሕንጸት "building".** Its live
    gloss (route `dillmann_body`, entry n830) is the text of
    **ሕንጸት** (n830: "n. act. aedificatio, exstructio… Hierosolyma
    coelestia ሐንጸታ ዘብርሃን lumine exstructa Clem. f. 50" — our
    exact string inside that citation). The form is ዘ + **ብርሃን**
    (n3865: "subst.… lux, lumen"), and both occurrences read "of
    light": "ወደብተረ ዘብርሃን ወክሉል በአክዋል — and a tabernacle **of
    light**, encircled by perfume" (1M 6:7); "ወኃደረት ነፍሶሙ ውስተ
    አብያተ ዘብርሃን ለኄራን — and their souls dwelt in houses **of
    light**, for the righteous" (3M 9:33). No building stands in
    the form. Counter-gloss available: **"of light" (n3865)**.
    Removed gloss begins: "n. act. aedificatio, exstructio:
    ቀዳሚት ሕንጸታ ለኢየሩሳሌም…".
22. **በዘኢተሐዘብከ (1 token: 2M 2:1, item 13's neighbouring verse)
    — "because you did not consider" wearing the entry for ኀበ
    "where".** Its live gloss (route `segmentation`, target
    ኢተሐዘብከ, entry n4534) is the text of **ኀበ** (n4534: "adv.
    relativum… ubi, quo"). The form is በዘ + ኢ + the 2ms perfect
    of the t-stem of **ሐዘበ** (n904: "I,1… putare, opinari,
    imaginari… Usitatior est III,1 et III,2" — the t-stem is the
    usual one): "ወሀለዎ ይትበቀለከ እግዚአብሔር ቅዱስ እስራኤል በዘኢተሐዘብከ
    ገጽ — and behold, the Holy One of Israel will punish you,
    **because you did not consider** the face [shown you]". No
    "where" stands in the form. Counter-gloss available:
    **"because you did not consider" (n904) — MEDIUM, top of
    band** (the stem is a headword and the clause fixes the sense;
    the exact derived form is not presented in the entry).
    Removed gloss begins: "adv. relativum, (etiam ኀቤ in
    antiquioribus libris, ut Joh. 1,40 rom.), ubi, quo…".
23. **እመሬት (3 tokens: 3M 1:21; 3M 2:19, item 8's neighbouring
    verse; 3M 4:19) — "from the earth" wearing the entry for ኮነ
    "to be".** Its live gloss (route `dillmann_body`, entry
    n6290) is the text of **ኮነ** (n6290: "I,1 [proprie: erectum
    stare…] accidere, evenire, fieri"). The form is እም + ሜሬት, the
    later by-form of **ምድር** (n1586: "subst.… terra i.e. orbis
    terrarum… humus, solum terrae"), and all three occurrences
    read "from the earth": "ለእለ ተፈጥሩ እመሬት ወሐመድ — those who
    were created **from the earth** and ashes" (3M 1:21); "ብእሲ
    ዘተፈጥረ እመሬት — the man who was created **from the earth**"
    (3M 2:19); "ገብሩን ዘፈጠሮ እመሬት — his servant whom he created
    **from the earth**" (3M 4:19). No being or becoming stands in
    the form. Counter-gloss available: **"from the earth"
    (n1586) — MEDIUM, top of band** (the sense is certain in all
    three clauses; the formal identification rests on ሜሬት as the
    by-form of ምድር, which the CSV entry's head does not itself
    present). Removed gloss begins: "I,1 [proprie: erectum stare,
    vid. Ges. thes. p. 665…]".
24. **በትዕቢትከ (5 tokens: 1M 13:14; 3M 2:8; 3M 4:4, item 9's
    neighbouring verse; 3M 4:12; 3M 4:29) — "in your pride"
    wearing the entry for ደፈረ "to dare".** Its live gloss (route
    `dillmann_body`, entry n8193) is the text of **ደፈረ** (n8193:
    "I,1 [verbum inferioris aetatis…] audere, audere aggredi,
    audacem, protervum, irreverentem et impudentem esse"). The
    form is በ + **ትዕቢት** (n7165: "subst.… superbia, insolentia,
    arrogantia, fastus" — the entry itself presents our phrase:
    "በትዕቢት Lit. Orth.") + the 2ms suffix, and all five
    occurrences read "in your pride": "ዘንተኪ ደፈርከ በትዕቢትከ — this
    you dared **in your pride**" (1M 13:14 — ደፈርከ standing as its
    own word in the same verse, which is what drew the wrong
    entry); "አንተ በለውከ ትእዛዘ እግዚአብሔር በትዕቢትከ — when you broke
    God's commandment **in your pride**" (3M 2:8); item 9's verse
    (3M 4:4); "አንተሰ በትዕቢትከ ወበግዝፈተ ክሣድከ ተሰደድከ — but you,
    **in your pride** and in the stiffness of your neck, were
    driven out" (3M 4:12); "ኢአከ በትዕቢትከ — it is not you, [but]
    **in your pride**…" (3M 4:29). No daring stands in the form.
    Counter-gloss available: **"in your pride" (n7165)**. Removed
    gloss begins: "I,1 [verbum inferioris aetatis; amh. id.; دَفَرَ
    trusit in pectore…] audere…".

Adjacency notes (verse-mates and near forms, not flags):
**ወአስ** (1 token at 2M 11:5, gloss NULL, route `segmentation` —
item 5's split head, read below as ወ + the አስ- of አስተማሰሎ);
**ወተሰመይከ** (1 token at 3M 4:5, gloss NULL, route `segmentation`
— item 9's same-verse doublet partner, itself awaiting the walk);
**ኢትትኃፈር** (1 token at 3M 10:14, glossed "you will not be put to
shame", route `pace_high` — item 15's doublet partner, settled);
**ተበዓድኪ** (1 token at 1M 12:27, glossed "you (fs) departed",
route `pace_high` — item 12's doublet partner, settled);
**ወኢንሠውዕ** (2 tokens, glossed with ሠውዐ n1905 "I,1 incendere et
comburere" — item 7's answer-form in the next verse, correct);
**ወትሐውሩ** (1 token at 3M 6:1, gloss NULL, route `canon_stem`,
target ትሐውሩ — item 14's parallel verb and item 2's stem-mate,
awaiting the walk); **ሞዕዎ** (1 token at 1M 21:5, glossed from ሞአ
n1481 — item 3's root standing plain in the same verse, correct);
**ኢተመይጠት** (1 token at 1M 12:14, gloss NULL, route
`segmentation`, target ተመይጠት — item 4's stem standing elsewhere
in the corpus); **ይትቃወም** (1 token at 1M 21:6, gloss NULL —
item 11's stem standing elsewhere in the corpus, "ከመ ይትቃወም ሎቱ
ፀሮ — that his enemy may withstand him"); **ወዓበየ** (1 token at
1M 6:31, gloss NULL, route `segmentation`, target ዓበየ — item 4's
clause-mate, the refusal verb አበየ written with ዓ: "Samuel
**refused** to return"); **ለእግዚአብ / ሔር** (2M 11:6, the split
"God" pair carrying the `kit_ruling_artifact` rejoin glosses —
settled by design); **1ላዕለ** (1M 3:27, Kit-ruled numeral fusion
"one upon another" — settled).

**Open questions, not flags.** (a) **ወግዖ** (1M 6:32, item 4's
neighbouring verse): "ወበእንተዝ ወግዖ ለአጋግ ንጉሠ አማሌቅ እንዘ ሀሎ
መብልዕ ውስተ አፉሁ — and therefore he ወግዖ Agag, king of Amalek,
while food was still in his mouth". Its live gloss (route
`fold_dillmann`, no entry) is the brief "law", which fits no
reading of the clause — the 1 Samuel 15 frame wants a verb of
cutting or destroying for Samuel's act on Agag — but no attested
stem matches ግዖ in Dillmann (no headword ግዖ or ገዐ stands in the
CSV, and the form is canon 0×), so no counter-gloss can be
verified; named as an open question rather than a flag, exactly as
ዋሲ was in batch 41. (b) **ወበሠርክ** (1M 35:2, item 2's verse):
"በነግህ ወበሠርክ — at dawn and …". Its live gloss (route
`fold_dillmann`, no entry) is the brief "prayer". ሠርክ is 11×
canon but stands in no Dillmann CSV headword available here; the
pairing with ነግህ "dawn" suggests "evening" (compare Amharic
ሰርክ), but that reading could not be verified against a lexicon
in this pass, so no counter-gloss is proposed. Named for
awareness, not as a flag.

**Checked and cleared in this pass (suspected, verified, not
flags).** **ሰገመ** (3 tokens: 1M 8:32; 2M 16:6; 2M 16:7) carries
the head of its own entry n3060 ("rad. inus., cui primitus
potestas cohibendi vel occludendi infuisse videtur…") — the
display cut hides the barley sense, and the parallel sowing
passage at 2M 16:6–7 ("if you sow wheat, it does not change to
become **barley**") confirms the reading; not a wrong gloss.
**በጠዋይ** (3M 2:19) carries ከዋው's entry n6301, but that entry
itself cites this corpus's very phrase — "Satanas seduxit Evam
በጠዋይ ቃል ወበከዋው ነገር Macc. f. 23" — and glosses the pair as
deceitful speech ("glaber (fallax)"); the sense fits, so the
attachment stands. **ኅምዘ** (3M 2:17) wears the brief "poison"
behind a fold to ሕምዝ n579, whose entry lists "venenum, virus"
among its senses; the brief is its own. **ይትበቀለከ** (2M 2:1)
carries በቀለ's entry head n3950 rather than the derived stem's
treatment at n3952 ("III,2 animadvertere vel vindicare, punire"),
but n3950's own text carries the animadversio/punitio notion
("בִּקֹּרֶת animadversio, punitio"), so the attachment is a near
miss, not a wrong sense; not flagged.

---

## 1. ተላቢ — 1M 8:32 (1 token)

**Recommendation: HOLD.** No counter-gloss can be verified; the
missing evidence is stated at the end.

The verse is the sowing parable of kinds, continuing 8:31 ("ሰማዕ
እንግርከ… በከመ ኢይትዌለጥ ዘርዕ ኀበ ካልዕ ዘርአ — hear my word… as seed
does not change into another seed"): "ሰገመ ወለእመ ዘራእከ ከሙነ
ተዓርርኑ ተላቢ ወእምውስተ ዕፀውኒ ለእመ ተክልከ በለሰ ቦኑ ይበቍልኑ ለውዘ
ወለእመ ተከልከ ገውዘ ይበቍልኑ ለከ ወይነ — barley; and if you sow
cumin, does ተላቢ [sprout] for you? and from the trees, if you
plant a fig, does an almond sprout for you? and if you plant a
walnut, does a vine sprout for you?". Item 1's form is the
mismatched growth in the cumin pair — in context a plant or grain
name. Attested: nothing. The exact string is canon 0×, with no
Dillmann headword or body hit; the bulk run's one-edit candidates
(ሐላቢ, ሰላቢ, ተላቤ, ተላዊ, ተላዐ, ተላዕ, ተላዖ, ተአቢ, ተዐቢ) are all
canon 0× where checked and offer no sense here; the TEI confirms
the grid's spelling. The parallel retelling of the same saying at
2M 16:6–7 works its pairs with ሥርናየ/ሰገመ and በለስ/ወይነ and has no
counterpart for our form. The attested Ge'ez tares word, ክርዳድ
(n6136: "zizania, herba inutilis ut lolium… ζιζάνια Matth. 13,25"),
is a different word and cannot be imported. **What is missing:** a
lexicon attestation for the form or its stem (Leslau's Comparative
Dictionary is not held in the local sources and could not be
checked), or a second witness reading the word plainly. The form
holds unglossed until one of those appears.

## 2. ተሐወሩ — 1M 35:2 (1 token)

**Recommendation: "they go about" — MEDIUM, top of band.** Target
ሖረ, entry 854.

The verse is the woe on the drunkard mighty: "አሌ ለክሙ እለ ተሐወሩ
ቤተ መያሲ በነግህ ወበሠርክ ወትሠክሩ ወትገምፁ ወኢታጸምዑ ፍትሐ ዕጓለ ማውታ —
woe to you who **go about** the wine-seller's house at dawn and
at dusk, and get drunk, and bend, and do not heed the judgment of
mankind" (ቤተ here is flag 2's "house of"). The form is the t-stem
perfect 3mpl of **ሖረ** (n854: "I,1… ire, incedere, vadere,
proficisci"), whose imperfect stem is የሐውር — the ወ-infixed stem
our form carries (ተ + ሐወር + ዑ). The t-stem imperfect ትሐውሩ is
1× canon, and stands in this corpus at 3M 6:1 as the parallel verb
ወትሐውሩ "and you go" (gloss NULL — see the adjacency notes).
Stated limits: the exact string is canon 0× with no Dillmann
headword or body hit — Dillmann does not present the derived
perfect — and the 1M draft ends at chapter 7, so there is no draft
corroboration for 35:2. In the clause the sense is habitual
frequenting of the wine-house; the gloss gives the stem sense.
The bulk run's other candidates (ተሐወለ, ተሐወሰ, ተሐወዘ, ተሐወጸ,
ተሰወሩ, ተዐወሩ) offer no competing sense with a headword behind
them.

## 3. ተመውዓ — 1M 21:5 (1 token)

**Recommendation: "was conquered" — HIGH.** Target ተመውአ,
entry 1483.

The verse: "ወምናሴሰ ወልዱ ተመውዓ በእደ ፀሩ እስመ ኢረስየ በእግዚአብሔር
ትውክልቶ ወእሙንቱሰ እለ ሞዕዎ ፀሩ ለምናሴ ኢኮኑ ከማሁ አላ ሞቅህዎ ወወሰድዎ
ብሔሮሙ — and Manasseh his son **was conquered** into the hand of
his enemy, because he did not set his trust in God; and those who
had conquered his enemy for Manasseh were not so [with him], but
bound him and carried him to their land". **ተመውአ** is a Dillmann
headword in its own right (n1483: "III,1 vinci, superari,
inferiorem reddi Jes. 8,9; Jes. 20,5…"), the passive stem of
**ሞአ** (n1481: "I,1… superare, praepollere, vincere"), and the
entry presents the suffixed forms ተመውኦ and ተመዊኦቱ. Our form is
that headword with the root's third radical written ዓ — the
spelling this corpus itself uses for this root in this very verse,
whose ሞዕዎ "they conquered him" (glossed from n1481) stands six
words later. The analysis is the headword stem in the corpus's own
root spelling, which is HIGH-grade evidence under the standing
discipline. Stated limits: the exact string ተመውዓ is canon 0×
(ተመውአ itself is also 0× in the local canon copy, though
Dillmann cites it from Jes., Reg., Esr. and Petr.), and the 1M
draft ends at chapter 7, so there is no draft corroboration for
21:5. The bulk run's other candidates (ተመውአ, ተመውኡ, ተመውኦ) are
the same stem in other suffix shapes and offer no competing sense.

## 4. ተመይጦታ — 1M 6:31 (1 token)

**Recommendation: "returning" — MEDIUM, top of band.** Target
ተመይጠ, entry 1575.

The verse retells 1 Samuel 15: Saul begs ("ሰብሐኒ በቅድመ ሕዝብ
ወአስተሥሪ ሊተ… ከመ ይሃረኒ — honour me before the people and
intercede for me… that he may forgive me"), and the clause closes:
"ወዓበየ ሳሙኤል ተመይጦታ ለቃሎ እስመ ፈርሃ ቃለ እግዚአብሔር ፈጣሪሁ
ወኢፈርሆ ለንጉሥ መዋቲ — and Samuel **refused** [the] **returning**
at his word, because he feared the word of God his Creator and
did not fear the mortal king" (ወዓበየ is the refusal verb አበየ
written with ዓ — see the adjacency notes). The form is the verbal
noun of **ተመይጠ** (n1575: "III,1 refl. et pass. se vertere,
verti… averti (deflecti, declinari)"), a headword stem 46× canon;
the same stem stands in this corpus at 1M 12:14 (ኢተመይጠት, gloss
NULL). The draft (its 32, one behind the grid) renders the clause
"Samuel refused to return in his word", corroborating both the
refusal frame and the return sense. Stated limits, plainly: the
exact string is canon 0× with no Dillmann headword or body hit,
and the final አ is not explained by a presented form — the
expected verbal-noun shape is ተመይጦት (the bulk run's candidates
ተመይጦ, ተመይጦተ, ተመይጦት are the same noun in other endings) — and
that unexplained letter is why this grades MEDIUM, top of band,
and not higher.

## 5. ተማሰሎ — 2M 11:5 (1 token)

**Recommendation: "made him like" — MEDIUM.** Target አስተማሰለ
(IV,3 of መሰለ, entry 1260). The hold is the named alternative.

The verse: "ወአፍቀሮ እግዚአብሔር ፈድፋደ እምኬሎሙ ድፈቂቀ ሌዋውያን አኃዊሁ
ወአስ ተማሰሎ ከመ እግዚአብሔር በኀቤሆሙ እስመ ለካህናትኒ ይሰይሞሙ — and God
loved, more than all of them, the children of the Levites, his
brethren, and also **made him like** [himself], as God is among
them, because he appoints them as priests" (ወአፍቀሮ and ይሰይሞሙ
are flags 18 and 19). The form as it stands is the tail of a split
word: the preceding token ወአስ (gloss NULL, route `segmentation`)
carries the ወ and the አስ- head of **አስተማሰሎ**, the IV,3 of
**መሰለ** (n1260: "I,2 assimilare i.e. comparare, aequiparare…
effigiare, figurare, formare (ad similitudinem exempli)" — the
entry itself cites the IV,3 as a variant reading: "በመኑ ትሜስልዎ
(var. ታስተማስልዎ) ለእግዚአብሔር Jes. 40,18"), with the 3ms object
suffix carried inside our token's final ሎ. The draft (aligned at
11:5) renders the clause "but the Lord made Moses like Himself
among them" — the chapter's subject is Moses (its [6]: "As the
Lord loved Moses…"). Stated limits, plainly: the exact string is
canon 0× with no Dillmann headword or body hit (ተማሰለ itself is
also canon 0×; ተመሰለ III,2 is 3× and a headword at n1263, but our
form's አ-infix is the III,3/IV,3 shape, not III,2); the ruling
reads a split fragment whose head is supplied from the preceding
token; and the bulk run's one-edit list (ተማሰለ, ተማሰነ, ተማሰጠ)
contains no viable standalone reading. If Kit prefers not to
gloss a split tail, the form holds with በጎድ, unglossed, and ወአስ
with it — exactly the batch-41 item-4 alternative.

## 6. ተማዕኩ — 1M 12:15 (1 token)

**Recommendation: HOLD.** The two candidate readings cannot be
separated on the evidence available; the missing evidence is
stated at the end.

The verse is God's speech over the harlot-city: "ይትነሥኡኪ
አማልክቲሃ ለእመ ኮኑ አማልክተ ዕሙነ ይሩፁምስሌሃ ውስተ ገሃነም ወያድኅንዋ አመ
ተማዕኩ አነ ላዕሌሃ በመዓትየ ወአሰሰልኩ ኵሎሙ መመሐዛኒሃ እለ ይዜምው ምስሌሃ —
her gods will be raised up; if her gods are true, they will run
with her into Gehenna and save her, when I ተማዕኩ upon her in my
anger, and I scattered all her lovers who sing with her". Two
readings stand. (a) ሰማዕኩ "I heard" — a real form, 56× canon and
standing in five Dillmann entry bodies — one letter off ours (ተ
for ሰ), but nothing in the clause is heard, and the parallel
clauses are God's anger and scattering. (b) A denominative from
መዓት "anger" (27× canon; the noun stands in this very verse,
በመዓትየ "in my anger") — the sense the clause wants, but no verb
ተማዓ or ማዓ stands in Dillmann (no headword, no body hit), so the
stem itself is unattested as a verb. The exact string is canon 0×
with no Dillmann headword or body hit, and the 1M draft ends at
chapter 7, so there is no draft corroboration for 12:15. **What
is missing:** a lexicon attestation of an anger-verb of this shape
(Leslau's Comparative Dictionary, not held locally), or a second
witness. The form holds unglossed; guessing between a one-letter
step with the wrong sense and a right sense with no verb would
repeat the "plunder" error.

## 7. ተሠውዑ — 1M 3:12 (1 token)

**Recommendation: "you sacrificed" — MEDIUM, top of band.** Target
ሠውዐ, entry 1905.

The verse is the persecuting king's question to the martyrs:
"ወይእዜኒ ንግሩኒ እመ ተሠውዑ ለአማልክትየ አው አልቦ ወሚመ አንሥአ ላዕሌክሙ
መቅሠፍተ ጥብጣቢ ሐብል ወሰይፈ — and now, tell me (pl.) whether **you
sacrificed** to my gods or not; otherwise I will raise against
you the punishment of the scourge, the cord and the sword". The
stem is **ሠውዐ** (n1905: "I,1 [primitus incendere et comburere
significasse videtur…]" — the burning/holocaust root, whose entry
family includes the t-stem ተሦዐ n1906), and the martyrs' answer in
the next verse uses the same stem of themselves: "ኢንስግድ
ወኢንሠውዕ ለአማልክት ርኩሳን — we do not prostrate and we do not
sacrifice to unclean gods" (ወኢንሠውዕ glossed from n1905 in this
layer, correct; ኢንስግድ is flag 17). Our form is the 2mpl
imperfect of that stem with ተ written for ት (ንግሩኒ is the plural
imperative "tell me", fixing the person). Stated limits: the
exact string is canon 0× with no Dillmann headword or body hit
(ሠውዐ's own derived forms in the entry are spelled with ሦ), the
ተ/ት step is stated, and the 1M draft ends at chapter 7, so there
is no draft corroboration for 3:12. The bulk run's other
candidates (ተሠርዑ, ተሠውዐ, ተሠውጠ, ተጸውዑ, ትሠውዑ, ይሠውዑ) are the
same stem's spelling variants or offer no sense here — ይሠውዑ,
noted in the class lists as a chain target of other forms, is the
3mpl of this same stem.

## 8. ተረሰዮ — 3M 2:18 (1 token)

**Recommendation: "you made him" — MEDIUM.** Target ረሰዮ,
entry 2129.

The verse is the prophet's charge to Satan: "ወተፈየትኮ ለበግዕ ንጹሕ
በህብል እኩይ ከመ ተረሰዮ ከማከ ተዓደዊ ትእዛዘ — and you were despoiled
for the pure lamb by evil deceit, so that **you made him** like
yourself, a transgressor of the commandment". The form is the
2ms imperfect of **ረሰየ** (n2129: "I,2… ponere τιθέναι, injicere,
indere, admovere") + the 3ms object suffix — the suffixed stem
ረሰዮ is itself 5× canon — with ተ written for ት, standing after
ከመ in the purpose clause. The draft (its [17], carrying the
grid's 2:18 clause) renders it "so that you might make him a
law-breaker just like you", corroborating person, object and
sense. Stated limits: the exact string is canon 0× with no
Dillmann headword or body hit (ረሰየ the headword is 8× canon),
and the person rests on the ተ/ት step plus the clause frame —
the surrounding verbs are 2ms (አስሐትካ, ተፈየትኮ), which is what
carries it to MEDIUM rather than the top of the band. The bulk
run's other candidates (ረሰዮ, ተረሰየ, ተረሰዩ, ወረሰዮ, ዘረሰዮ) are
the same lexeme in other shapes. Adjacent chain note: ረስየ stands
in the class lists as a chain target of other forms (chainsB[342],
[414]); our item's target is the suffixed ረሰዮ, not ረስየ, so no
cascade runs through this item either way.

## 9. ተሰመዩ — 3M 4:5 (1 token)

**Recommendation: "they were called" — MEDIUM, top of band.**
Target ሰመየ, entry 2559.

The verse is the fall of the proud angel: "ወአንተሰ አበይከ ወተሰመይከ
ተሰመዩ አጋንንተ ወእለሰ ያፈቅርዎ ለእግዚአብሔር ይከውኑ ሎቱ ሕዝበ ከመ
መላእክት ቅዱሳን — but you refused and were called — **they were
called** demons; and those who love God will be his people, like
the holy angels". The form is the t-stem perfect 3mpl of
**ሰመየ** (n2559: "I,1… nomen imponere, nominare, nuncupare,
appellare"), and the same verse carries the stem's 2ms partner
ወተሰመይከ "and you were called" (gloss NULL — see the adjacency
notes), which fixes the stem in the verse itself. The plural
subject is the fallen one's host: the draft (aligned at 4:5)
renders "you became infamous and were called one who loves false
godhood, and **your hosts were called demons**". Stated limits:
the exact string is canon 0× with no Dillmann headword or body
hit, and the t-stem ተሰመየ is not itself a headword (ሰመየ is 2×
canon) — the grade rests on the headword stem, the same-verse
partner form, and the aligned draft. The bulk run's other
candidates (ተሰምዩ, ትሰመዩ, ወሰመዩ, ይሰመዩ) are the same stem in
other person shapes; the clause's shift to the plural host is
what selects ours.

## 10. ተሰበሩ — 1M 3:27 (1 token)

**Recommendation: "they were broken" — HIGH.** Target ሰበረ,
entry 2698.

The verse is the rout of the crowd in the martyrs' story:
"ወብዙኃን ተሰበሩ እንዘ ይጸአቁ በፍርሃት 1ላዕለ ካልኡ እስከ ለሊሁ ንጉሥ
ኀደገ መንበሮ ወጐየ — and many **were broken**, as they pressed
upon one another in fear, until the king himself left his throne
and fled" (ወብዙኃን is flag 1; 1ላዕለ is the settled numeral-fusion
artifact). The form is the regular t-stem perfect 3mpl of
**ሰበረ** (n2698: "I,1… frangere, confringere, effringere,
perfringere" — I,2 at n2699 "perfringere, diffringere"): ተ +
ሰበር + the proven 3mpl ending -ዑ, an unambiguous stem +
proven-affix analysis, which is HIGH-grade evidence under the
standing discipline. The crowd frame is fixed by the verse-mate
ይጸአቁ, glossed in this layer from n9500 ("sese invicem premere
ob angustiam loci, de turba" — a crowd pressing in a narrow
place). Stated limits: the exact string is canon 0× with no
Dillmann headword or body hit (ሰበረ is 9× canon, ሰበሩ 2×), and
the 1M draft ends at chapter 7, so there is no draft
corroboration for 3:27. The bulk run's one-edit neighbour ተሰወሩ
("they hid", from ሰወረ) is a different written form and a
different root; the form as written parses only to ሰበረ.

## 11. ተቃውም — 3M 9:33 (1 token)

**Recommendation: HOLD.** The near headword's senses fit the
clause poorly and both live readings carry a formal gap; the
missing evidence is stated at the end.

The verse is the resurrection of the righteous: "ወአነ ተቃውም
ነፍሶሙ ዕራቃ ወአመ ይትነሥኡ ኵሎሙ ህቡረ በውስተ ሐመድ ዘሰከቡ ወተቀጥቀጡ
አዕፅምቲሆሙ ወኃደረት ነፍሶሙ ውስተ አብያተ ዘብርሃን ለኄራን — and I,
ተቃውም, their naked souls; and when they all rise together from
the ashes in which they slept, and their bones were crushed,
their souls dwelt in houses of light for the righteous"
(አዕፅምቲሆሙ and ዘብርሃን are flags 11 and 21). The near evidence:
**ተቃወመ** is a Dillmann headword (n3546: "III,3 se opponere,
insurgere contra aliquem, resistere, obstare, adversari…
sustinere impetum alicujus… pro aliquo propugnare, protegere,
defendere") and our form is one letter off it (ም for መ). But no
reading verifies. As a 1s imperfect ("I withstand / I defend")
it lacks the 1s prefix አ- the paradigm requires (the entry's
forms are ይትቃወም, ተቃወሙ, ኢትትቃወም; the same stem stands in this
corpus at 1M 21:6 as ይትቃወም, gloss NULL). As a verbal noun
("their standing / my defending of their naked souls") the
construction ወአነ + infinitive is not explained by any presented
form. The draft (its [33], clause-aligned) renders loosely "their
souls shall stand empty before the Lord", which fits neither
reading exactly and cannot carry a gloss. The exact string is
canon 0× (ተቃወመ itself 1×). **What is missing:** a presented
form of the stem without a personal prefix in a comparable
construction, or a witness (Leslau, or a second manuscript
reading) that fixes the form's grammar. The form holds unglossed
with በጎድ and item 1.

## 12. ተበዓዱ — 1M 12:27 (1 token)

**Recommendation: "they departed" — HIGH.** Target በዐደ,
entry 4086.

The verse: "ወአንቲሰ ተበዓድኪ እምኔየ በከመ ተበዓዱ ሰዶም ወገሞራ — and
you departed from me, just as Sodom and Gomorrah **departed**".
The same verse carries the stem in its clearer suffixed form:
ተበዓድኪ, glossed in this layer "you (fs) departed" (route
`pace_high`), and ours is that stem's 3mpl perfect, the plural
subjects (ሰዶም ወገሞራ) standing in the clause. That is a
same-verse spelling doublet with a settled gloss, which is
HIGH-grade evidence under the standing discipline. Behind the
doublet stands the headword **በዐደ** (n4086: "I,1 [بَعُدَ
distitit, longius abfuit; IV removit]…") — the "be far off,
withdraw" verb, ours writing ዓ for ዐ as this corpus does
throughout. Stated limits: the exact string is canon 0× with no
Dillmann headword or body hit under the ዓ spelling (በዐደ is 1×
canon), and the 1M draft ends at chapter 7, so there is no draft
corroboration for 12:27. The bulk run's other candidate, ተበዓስ,
offers no sense here.

## 13. ተብለነ — 2M 2:2 (1 token)

**Recommendation: HOLD.** The verse is a fragment and no stem
verifies; the missing evidence is stated at the end.

The whole verse is six words: "ተብለነ ረዋጽያነ አፍራስየ ወበእንተዝ
አመሥጥ በበዲር — ተብለነ, runners of my horses; and because of this
my heart sinks …" (አመሥጥ is Kit-glossed "(my heart) sinks"; the
closing በበዲር is a Kit-ruled variant form, gloss NULL). The
prophet's speech in 2:1 threatens the boastful king, and the
draft (its [2]) reads our verse as the king's quoted boast —
"Will you say, 'My horses are swift, and therefore I will escape
by running'?" — which would make our form a speech verb ("you
will say"). But no attested stem ties ተብለነ to "say": the form
is canon 0× with no Dillmann headword or body hit, the bulk run's
candidates (ትብለነ, ይብለነ) are person-variants of the same unknown
stem, and the TEI confirms the grid's spelling, so no variant
reading rescues it. A plant/name reading and a "wear out" reading
(from በለየ, itself not a CSV headword) were both considered and
neither verifies. **What is missing:** a lexicon attestation for
the stem ብለነ/በለነ in any sense (Leslau's Comparative Dictionary,
not held locally), or a parallel witness to the verse. The form
holds unglossed; the draft's speech-frame reading is recorded
here as an unverified pointer, not a recommendation.

## 14. ተኃድጉ — 3M 6:1 (1 token)

**Recommendation: "you leave" — MEDIUM, top of band.** Target
ኀደገ, entry 4667.

The verse is the memento mori: "ወተዘከሩ ዕለተ ሞትክሙ ወሐልደዋ
ለእንተ ትመጽአክሙ አመ ትወጽእ ነፍስ ክሙ እምሥጋክሙ ወአመ ተኃድጉ ለባዕድ
ብዕለክሙ ወትሐውሩ ፍኖተ ኀበ ኢተአምሩ — and remember the day of your
death, and consider what will come to you when your soul goes out
from your bodies, and when **you leave** your husbands to another,
and go on a road you do not know" (ወተዘከሩ and እምሥጋክሙ are
flags 8 and 7). The form is the 2mpl imperfect of **ኀደገ**
(n4667: "I,1 [radix in Geez tritissima…]" — to leave, forsake;
29× canon, and standing in this corpus at 1M 3:27, ኀደገ መንበሮ
"he left his throne"), with two stated letter steps: ኃ for ኀ and
ተ for ት. The imperfect frame is fixed by the parallel verb in
the same clause, ወትሐውሩ "and you go" (the t-stem imperfect of
ሖረ, gloss NULL — item 2's stem-mate), and by አመ "when" with the
imperfect throughout the verse (ትወጽእ, ትመጽአክሙ). Stated limits:
the exact string is canon 0× with no Dillmann headword or body
hit, and a perfect reading ("you left") cannot be excluded on
form alone — the parallel imperfects are what select the
imperfect. The bulk run's other candidate, የኃድጉ, is the same
stem's 3mpl.

## 15. ተኃፍር — 3M 10:14 (1 token)

**Recommendation: "you will be put to shame" — HIGH.** Target
ኃፈረ (no CSV entry; the same-verse doublet carries it).

The verse: "ወበህየ ተኃፍር በእንተ ዘገበርከ ኃጢአት ወእምቅድመ ትብጻሕየ
አስተፋጥን ለገቢረ ንስሐ በዝየ ከመ ኢትትኃፈር በቅድመ መላእክት ወሰብእ አመ
ዕለተ ኵነኔ — and there **you will be put to shame** for the sin
you committed; and before my arrival, hasten here to make
repentance, so that you not be put to shame before the angels
and men on the day of judgment" (ትብጻሕየ is flag 9). The same
verse carries the stem in its settled form: ኢትትኃፈር, glossed in
this layer "you will not be put to shame" (route `pace_high`) —
our form is that form's affirmative twin, ተ written for ት and
the stem vowel in the 6th order (ፍር for ፈር). That is a
same-verse spelling doublet with a settled gloss, HIGH-grade
evidence under the standing discipline. The root's noun ኃፍረት
"shame" is 7× canon and stands in the next verse ("ዘእንበለ ኃፍረት
— without shame", 3M 10:15). Stated limits: the exact string is
canon 0×, and neither ተኃፍር nor a headword ኃፈረ stands in the
Dillmann CSV or index — the doublet and the noun are the whole
evidence, and they are stated as such. The bulk run's other
candidates (ተኃፍሩ, አኃፍር) are the same stem in other shapes.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ተላቢ | 1M 8:32 | HOLD | — (unidentified plant/grain in the sowing parable; canon 0×, no Dillmann headword or body hit, the parallel retelling at 2M 16:6–7 has no counterpart for it, and the attested tares word ክርዳድ n6136 is a different word; missing: a lexicon attestation — Leslau not held locally — or a second witness) |
| 2 | ተሐወሩ | 1M 35:2 | "they go about" | MEDIUM, top (t-stem of ሖረ n854 "ire", whose imperfect stem የሐውር carries the same ወ-infix; the t-stem imperfect ትሐውሩ is 1× canon and stands in this corpus at 3M 6:1; stated: the derived perfect is not presented in Dillmann and there is no draft — the 1M draft ends at ch. 7) |
| 3 | ተመውዓ | 1M 21:5 | "was conquered" | HIGH (ተመውአ is itself a Dillmann headword, n1483 "III,1 vinci, superari", the passive of ሞአ n1481, with suffixed forms presented; ours writes the root's third radical ዓ, the spelling this corpus uses for the root in this very verse — ሞዕዎ, glossed from n1481, six words later; stated: the exact string is canon 0× and there is no draft) |
| 4 | ተመይጦታ | 1M 6:31 | "returning" | MEDIUM, top (verbal noun of ተመይጠ n1575, a headword stem 46× canon, standing in this corpus at 1M 12:14; the draft, one behind, renders the clause "Samuel refused to return in his word"; stated: the final አ is unexplained against the expected ተመይጦት and the exact string is attested nowhere) |
| 5 | ተማሰሎ | 2M 11:5 | "made him like" | MEDIUM (split tail of ወአስተማሰሎ, IV,3 of መሰለ — n1260 cites the IV,3 as a variant at Jes. 40,18 — with the split head ወአስ gloss-NULL in the same verse; the draft aligned renders "the Lord made Moses like Himself"; stated: a fragment ruling — the hold is the named alternative) |
| 6 | ተማዕኩ | 1M 12:15 | HOLD | — (ሰማዕኩ "I heard" is 56× canon and one letter off but nothing in the clause is heard; the anger sense the clause wants rests on an unattested denominative from መዓት; missing: a lexicon attestation of an anger-verb of this shape or a second witness) |
| 7 | ተሠውዑ | 1M 3:12 | "you sacrificed" | MEDIUM, top (stem ሠውዐ n1905, whose answer-form ወኢንሠውዕ stands glossed from the same entry in the next verse; person fixed by the plural imperative ንግሩኒ; stated: ተ written for ት, the exact string attested nowhere, no draft) |
| 8 | ተረሰዮ | 3M 2:18 | "you made him" | MEDIUM (ረሰየ n2129 headword "ponere"; the suffixed stem ረሰዮ is 5× canon; the draft at its [17] renders the clause "so that you might make him a law-breaker just like you"; stated: ተ written for ት and the person rests on that step plus the clause frame) |
| 9 | ተሰመዩ | 3M 4:5 | "they were called" | MEDIUM, top (t-stem of ሰመየ n2559 "nominare, appellare"; the same verse carries the 2ms partner ወተሰመይከ; the draft aligned renders "your hosts were called demons"; stated: the t-stem is not itself a headword and the exact string is attested nowhere) |
| 10 | ተሰበሩ | 1M 3:27 | "they were broken" | HIGH (regular t-stem perfect 3mpl of the headword ሰበረ n2698 "frangere, confringere" — unambiguous stem + proven affixes; the crowd frame fixed by ይጸአቁ n9500 "sese invicem premere… de turba"; stated: the exact string is canon 0× and there is no draft) |
| 11 | ተቃውም | 3M 9:33 | HOLD | — (one letter off the headword ተቃወመ n3546 "resistere, propugnare", whose senses fit the clause poorly; the 1s reading lacks its አ- prefix, the verbal-noun reading's construction is unexplained, and the draft's rendering is loose; missing: a presented prefix-less form in a comparable construction or a second witness) |
| 12 | ተበዓዱ | 1M 12:27 | "they departed" | HIGH (same-verse spelling doublet: ተበዓድኪ in the same verse is glossed "you (fs) departed" in this layer, and ours is its 3mpl with the plural subjects named in the clause; behind it the headword በዐደ n4086 "distitit, longius abfuit" behind the ዐ/ዓ spelling; stated: no draft — the 1M draft ends at ch. 7) |
| 13 | ተብለነ | 2M 2:2 | HOLD | — (a six-word poetic fragment; the draft reads a speech frame, "Will you say…", but no attested stem ties the form to "say" or to any other sense, and its candidates are person-variants of the same unknown stem; missing: a lexicon attestation for the stem or a parallel witness) |
| 14 | ተኃድጉ | 3M 6:1 | "you leave" | MEDIUM, top (2mpl imperfect of ኀደገ n4667, 29× canon, standing in this corpus at 1M 3:27 "he left his throne"; the imperfect frame fixed by the parallel ወትሐውሩ in the same clause; stated: two letter steps, ኃ for ኀ and ተ for ት, and a perfect reading cannot be excluded on form alone) |
| 15 | ተኃፍር | 3M 10:14 | "you will be put to shame" | HIGH (same-verse spelling doublet: ኢትትኃፈር in the same verse is glossed "you will not be put to shame" in this layer, and ours is its affirmative twin; the root's noun ኃፍረት "shame" is 7× canon and stands at 3M 10:15; stated: no Dillmann headword for the verb stands in the CSV — the doublet and the noun are the whole evidence) |

Eleven of the fifteen carry recommendations (four HIGH, seven
MEDIUM); four hold (items 1, 6, 11, 13). None falls in a
class-approved category, so all eleven recommendations come to Kit
case-by-case, and the four holds stay open questions on the
record. The walk took no skip — indices 180–194 were all unsettled
— so the batch is those fifteen indices in order. Landing-base
arithmetic (verified live above): if all eleven settle as
recommended, **eleven** rows change from null for **+11 forms /
+11 tokens**, and no recorded chain target is glossed by this
batch, so no cascade is expected. From the current live base that
is **4,889 → 4,900 forms, 13,801 → 13,812 tokens**. The live-error
flags at the head of this file — ወብዙኃን (1 token), ቤተ (12),
ለሔዋን (1), ኢፈቀዱ (1), ነሥአከ (1), ዘወሀበክ (1), እምሥጋክሙ (2),
ወተዘከሩ (1), ትብጻሕየ (1), ትትወደስ (1), አዕፅምቲሆሙ (4), ሥጋት (5),
ለአጋግ (1), በዓቢይ (1), ይበቍልኑ (3), ኃያላነ (4), ኢንስግድ (1),
ወአፍቀሮ (3), ይሰይሞሙ (1), ወሱራፌል (2), ዘብርሃን (2), በዘኢተሐዘብከ
(1), እመሬት (3), በትዕቢትከ (5); **twenty-four flags, 58 tokens in
all** — are replacement-only and change no totals. Nineteen of the
flag counter-glosses carry HIGH-grade evidence (each form stands
in the wrong entry's own citation, is presented in the right
entry, or is the right entry's headword stem in a proven affix
form); the remaining five — ትብጻሕየ (n4190), ኃያላነ (n4628),
ይሰይሞሙ (n1951), በዘኢተሐዘብከ (n904) and እመሬት (n1586) — are
graded MEDIUM, top of band, and are labeled as such in their
entries — nineteen HIGH and five MEDIUM-top make the twenty-four. The
cascade check found no candidate, and the ይሰግዱ chain stands
rejected and untouched. Adjacency items ride with the batch for
Kit's awareness, none of them settled by any ruling here: ወአስ,
item 5's split head; ወተሰመይከ, item 9's doublet partner;
ኢትትኃፈር and ተበዓድኪ, items 15's and 12's settled doublet
partners; ወኢንሠውዕ, item 7's answer-form; ወትሐውሩ, item 14's
parallel and item 2's stem-mate; ሞዕዎ, item 3's root in the same
verse; ኢተመይጠት and ይትቃወም, items 4's and 11's stems elsewhere in
the corpus; ወዓበየ, item 4's clause-mate; the settled artifact pair
ለእግዚአብ/ሔር and the numeral fusion 1ላዕለ; and the two open
questions stated above the items, ወግዖ and ወበሠርክ. Four more
verse-mates were suspected, checked and cleared in this pass —
ሰገመ, በጠዋይ, ኅምዘ and ይትበቀለከ — and are recorded as cleared
above the items so the suspicion is not re-run.

---
RULED by Kit 2026-12-19 01:15 PT: "Proceed with batch 42 as recommended and correct the flagged errors" — all 11 recommendations + 24 flagged-error corrections approved; 4 HOLDs (ተላቢ, ተማዕኩ, ተቃውም, ተብለነ) stay open; ወግዖ and ወበሠርክ stay open questions untouched. Apply is combined with batches 43/44 into one transaction (Kit's larger-batch ruling, 2026-12-19).
