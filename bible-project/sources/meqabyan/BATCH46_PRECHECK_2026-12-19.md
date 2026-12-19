# Batch 46 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 45, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 46 is indices 240–254 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **No skip was needed**: indices 240–254 are all
currently null-gloss in the layer (verified read-only in this pass,
`bible_v2.db`, `mode=ro`), so the batch is those fifteen in order —
ትዝግብ, ትፀውጎ, ትፈ, ኀሡረ, ኂራን, ኃላፊተ, ኃልቅ, ኃሠሡ, ኃሠሩ, ኃሠራ, ኃብዑ,
ኃው, ኃይሎሂ, ኃጐል, ኃጕለ — all one-token forms, all route `unresolved`
except ኃልቅ (route `segmentation`, recorded target ኃልቀ). Live
glossed totals verified in this pass, read 2026-12-19: **4,889 forms
/ 13,801 tokens** (null-gloss residue 4,387 forms / 8,493 tokens of
9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass). This dossier is held
outside the bible-project tree until presented, per the batch-38
precedent.

**Coordination — the two ends have met on this stretch.** Every one
of the fifteen already carries a researched dossier in the tail pace
job's store (Lampy, `/home/mcpgw/projects/meqabyan-study/
residue_batches/batch_current.jsonl` — tail batch 16, in progress at
55/120, tail_next 986/1,183 at the last state read). Per the
coordination instruction for this pass, each item below **adopts the
tail dossier's recommendation and grade as its own**, cites the tail
batch as provenance, and adds this pass's independent verification
(live-layer state, the Dillmann CSV entry read directly, canon
counts, verse context ±1). No tail dossier was found to contradict
the lexicon evidence visible here; the single wording note is at
item 6. One consequence stated plainly: tail batch 16 has not yet
closed, but when it does, its HIGHs and (under Kit's 2026-12-18
standing approval) its mediums will be applied from the tail lane —
so some of these fifteen may already stand settled when this batch
is presented, and the settled check must be re-run at that time.

Class-approval check (Kit, 2026-12-15): none of the fifteen falls in
a blanket-approved class as recorded, so none of them would settle
without Kit on the front lane (the tail lane's own approvals are
separate, above). The fifteen, plus their candidate stems, were
searched against the recorded class lists (`recorded_classes.json`
R1/R2; `classes_parsed.json` constructs / chainsA / chainsB). Two
recorded chains point **at** batch items, so two cascade candidates
stand if those items settle: **ኃጕል** (9 tokens, chainsB[20], target
ኃጕለ — item 15) and **ኃላፊት** (1 token, chainsB[320], target ኃላፊተ
— item 6). Two more chains point at held items and cannot fire
unless the holds break: ወኂራን (1 token, chainsB[456], target ኂራን —
item 5) and አኃው (2 tokens, chainsB[154], target ኃው — item 12). The
ይሰግዱ chain was re-checked: it still stands gloss-NULL (route
`segmentation`, recorded target ሰግዱ, at 1M 19:7), its standing
rejection on person-marking unchanged, and nothing in this batch
touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Two adopted tail recommendations carry a slash
between English synonyms for one sense (items 6 and 15); they are
quoted verbatim from the tail dossiers and are single senses, not
dual glosses.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail pace dossiers (Lampy store, batch_current.jsonl,
tail batch 16); Dillmann via `tables/dillmann/dillmann_entries.csv`
(entry numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (all fifteen batch forms
spot-checked in the TEI with the grid's spelling — 1M forms in
LIT1819Maccab.xml, 2M forms in LIT5840SecondEthioMaccabees.xml, 3M
forms in LIT5839ThirdEthioMaccabees.xml, one occurrence each; ትፈ's
grep count is inflated by substring matches inside ትፈዲ-type forms);
canon counts from `canon_forms.json` (`forms` subdict, 82 canon
files, 518,791 tokens). The Wikisource community draft was not
needed: every recommendation here rests on the tail dossiers'
lexicon and verse evidence, independently re-verified. Leslau was
not needed. DillmannData evidence carries its CC BY-SA-NC 4.0 term.

The batch's shape: three HIGHs on direct lexicon attestation
(items 1, 8, 14), six MEDIUMs adopted from the tail lane (items 3,
6, 7, 9, 13, 15), and six HOLDs where the tail lane also found no
evidence that survives the discipline (items 2, 4, 5, 10, 11, 12).
The ኃ-merged spelling family dominates the back half (items 6–15):
ኃ for ኀ/ሀ is this corpus's standing orthography, and the tail
dossiers' parses all run through it. The flag haul is thirty wrong
live glosses, 57 tokens — headlined by ትብል "you say" (8 tokens)
wearing the worm entry, እግዚ (8 tokens) still wearing ድንዙዝ "dull"
(the batch-41 split-God mechanism, on the bare stem this time), and
ወብትክ "and torn flesh" (4 tokens) wearing the carrion entry. Two
of the thirty were already flagged by earlier front batches
(ሥጋት by batch 42, ማኅፀና by batch 44) and are listed with the
overlap noted, per instruction.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Thirty flags, 57 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all thirty carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones: the
citation's-other-member matches (the wrong entry's own citation
contains the form in its true sense), wrong-entry attachments on
segmentation/fold/canon-stem briefs, and one preposition-entry dump
(flag 12).

1. **ወታበዝኅ (1 token: 3M 5:9, item 1's neighbouring verse) —
   "and you multiply" wearing the entry for ታእኃ "fraternity".**
   Its live gloss (route `segmentation`, target ታበዝኅ, entry
   n5692) is the text of **ታእኃ** (n5692: "subst. consanguinitas
   vel necessitudo fratrum…") — and that entry's own citation
   contains our form in its true sense: "ታበዝኅ፡ ታእኃሁ፡
   πληθυνεῖ φίλους αὐτοῦ — **he multiplies** his friends" (Sir. 6,5).
   The form is ወ + the 2ms imperfect of **አብዝኀ** (n4098: "II,1
   multum facere, multiplicare, augere"): "ወታበዝኅ ነገረ ኀበ
   ዘኢኮነ እሙነ — **and you multiply** words where there is no
   truth". No fraternity stands in the form. Counter-gloss
   available: **"and you multiply" (n4098)**. Removed gloss begins:
   "(ተእኃ፡) et ተአኃ፡ et ታአኃ፡ subst., consanguinitas vel
   necessitudo fratrum…".
2. **ጽድክ (1 token: 3M 5:9, item 1's neighbouring verse) — "your
   righteousness" wearing the entry for ሰኖባር "pine tree".** Its
   live gloss (route `segmentation`, target ጽድ, entry n2807) is
   the text of **ሰኖባር** (n2807: "subst. i.q. صَنَوْبَرٌ pinus" —
   the Voc. note inside it lists ጽድ as a synonym string). The
   form is **ጽድቅ** (n9563: "subst.… rectum, jus et fas") with the
   2ms suffix: "ከመ ጽድቅ ቃልከ… ጽድክ ቃልከ — as the righteousness of
   your word… **your righteousness**, your word" — the unsuffixed
   twin ጽድቅ stands four words earlier in the same verse. No pine
   stands in the clause. Counter-gloss available: **"your
   righteousness" (n9563)**. Removed gloss: the whole pine entry.
3. **ትብል (8 tokens: 1M 10:3; 1M 10:5; 1M 10:6; 2M 16:2; 2M 16:3;
   3M 5:9, item 1's neighbouring verse; 3M 5:10, item 1's verse;
   3M 10:6) — "you say" wearing the entry for ዕፅ "worm".** Its
   live gloss (route `segmentation`, target ብል, entry n7428) is
   the text of the worm entry (n7428: "subst.… [עָשׁ, عُثَّةٌ
   tinea] vermis, vermiculus…"). The form is the 2ms imperfect of
   **ብህለ** (n3743: "I,1… dicere"), and all eight occurrences read
   "you say": "እንዘ ትብል በአይቲ ይትነሥኡ ምውታን — **while you say**,
   by what shall the dead rise?" (1M 10:3); "አንተ ትብል እሁበከ —
   **you say**, I will give you" (3M 5:9); "ወሶበ ትብል በንጹሕ
   ልብከ — **and when you say** with a pure heart" (3M 5:10); the
   remaining five are the same frame (1M 10:5, 10:6; 2M 16:2,
   16:3; 3M 10:6 ×1 form, two clauses). No worm stands in any of
   the eight clauses. Counter-gloss available: **"you say"
   (n3743)**. Removed gloss begins: "subst., plerumque m., Sing.
   et coll., Pl. ዕፄያት፡ et ዕፀያት፡ [עָשׁ…] vermis…".
4. **ዘኢትሁቦ (1 token: 3M 5:9, item 1's neighbouring verse) —
   "and what you do not give" wearing the entry for ርዴ
   "interest".** Its live gloss (route `canon_stem`, target
   ኢትሁቦ, entry n2362) is the text of **ርዴ** (n2362: "subst.…
   foenus, usura: ኢትሁቦ፡ ወርቀከ፡ በርዴ፡ — **do not give** your
   money at interest", Lev. 25,37 — our verb inside that entry's
   citation). The form is ወ + ዘ + ኢ + the 2ms subjunctive of
   **ወሀበ** (n6398: "I,1… dare"): "ኀበ ዘኢትሁቦ ለቢጽከ — where
   **what you do not give** to your neighbour". No interest stands
   in the form. Counter-gloss available: **"and what you do not
   give" (n6398) — MEDIUM, top of band** (the verb is a headword
   and the clause fixes the sense; the ርዴ entry borrowed the form
   in a lending frame). Removed gloss begins: "subst., m. et
   fem., foenus, usura…".
5. **ነሣእከ (2 tokens: 3M 5:10, item 1's verse; 3M 9:25) — "you
   took" wearing the entry for ሚጠት "turning".** Its live gloss
   (route `dillmann_body`, entry n1578) is the text of **ሚጠት**
   (n1578: "n. act., Pl. ሚጠታት፡ conversio astrorum…") — and that
   entry's own citation contains our form: "ወለእመ፡ ነሣእከ፡ ሚጠተ፡
   እምኔሁ፡ — and if **you receive** an answer from him" (Jsp.
   p. 321). The form is **ነሥአ** (n4801: "I,1… suscipere, tollere,
   elevare") with the 2ms suffix, and both occurrences read "you
   took": "ኵሎ እመኒ ነሣእከ ወፈቀድከ — all that **you took** and
   desired" (3M 5:10); "አንተ ነሣእከ መንግሥተ እምሳኦል — **you took**
   the kingdom from Saul" (3M 9:25). No turning stands in either
   clause. Counter-gloss available: **"you took" (n4801)**.
   Removed gloss begins: "n. act., Pl. ሚጠታት፡ conversio
   astrorum Hen. 43,2…".
6. **ተሀብ (1 token: 3M 5:10, item 1's verse) — "you give" wearing
   the entry for ተሀበበ "to defame".** Its live gloss (route
   `segmentation`, target ተሀበ, entry n39) is the text of
   **ተሀበበ** (n39: "III,1: in ingerendis probris et contumeliis
   versari, infamare, diffamare, conviciari"). The form is the 2ms
   subjunctive of **ወሀበ** (n6398, "dare") with the ት prefix:
   "ከመ ተሀብ ያፈትወከ ንዋየ ዓለም — that **you give** the wealth of
   the world, to make him desire you". No defaming stands in the
   clause. Counter-gloss available: **"you give" (n6398) —
   MEDIUM, top of band**. Removed gloss begins: "(ተሀበበ፡) III,1:
   in ingerendis probris et contumeliis versari…".
7. **ለዘኢይበቍዓከ (1 token: 3M 5:10, item 1's verse) — "for what
   does not profit you" wearing the entry for ክፍቱር
   "uncircumcised".** Its live gloss (route `segmentation`, target
   ይበቍዓከ, entry n12422) is the text of **ክፍቱር** (n12422:
   "kǝftur adj. uncircumcised") — and that entry's citation is
   this very clause's canonical twin, translated in the entry
   itself: "እፎ፡ እንከ፡ ለከ፡ ይበቍዓከ፡ ለሮማዊ፡ ቆላፍ፡ — come allora
   **gioverà** a te… — how will it **profit** you, a Roman…"
   (Rom. 2 frame). The form is ለ + ዘ + ኢ + the imperfect of
   **በቍዐ** (n3967: "I,1… Subj. ይብቋዕ፡ proficere, utilitatem
   percipere"): "ከመ ትዝግብ ለዘኢይበቍዓከ — that you store up **for
   what does not profit you**" (item 1's own clause). No
   uncircumcision stands in the form. Counter-gloss available:
   **"for what does not profit you" (n3967)**. Removed gloss
   begins: "kǝftur adj. uncircumcised…".
8. **ትትቀትል (1 token: 1M 5:31, item 3's neighbouring verse) —
   "you kill" wearing the entry for ዋሕድ "only, unique".** Its
   live gloss (route `segmentation`, target ትቀትል, entry n6497)
   is the text of **ዋሕድ** (n6497: "part. et adj. [יָחִיד]
   unicus, unigenitus… ትቀትል፡ ወልዳ፡ ዋሕደ፡ — an only daughter",
   Jsp. p. 368 — a different word in that citation). The form is
   the 2ms t-stem of **ቀተለ** (n3450: "I,1… occidere,
   interficere"), standing in the divine-prerogative pair:
   "አመገበከ ዲቤሆሙ ከመ ትትቀትል ወታሕዩ — he set you over them, that
   **you kill** and you make alive" (the verse-mate ወታሕዩ is
   glossed "and you make alive / give life", route `pace_high`).
   No only-ness stands in the clause. Counter-gloss available:
   **"you kill" (n3450) — MEDIUM, top of band** (the t-stem
   formation is regular and the pair fixes the sense; the exact
   string is attested nowhere). Removed gloss begins: "part. et
   adj. [יָחִיד وَاحِدٌ], fem. ዋሕድ፡… unicus, unigenitus…".
9. **ተሐዩ (1 token: 1M 5:32, item 3's verse) — "you make alive"
   wearing the entry for ሥርዐት "order, arrangement".** Its live
   gloss (route `dillmann_body`, entry n1803) is the text of
   **ሥርዐት** (n1803: "n. act. et subst.… dispositio, ordinatio,
   ordo, classis"). The form is the 2ms causative of ሐይወ — the
   same verb as the previous verse's ወታሕዩ, glossed in this layer
   "and you make alive / give life" (route `pace_high`): "እመሂ
   እንዘ ትቅሥፍ ወእመሂ እንዘ ተሐዩ — whether…, and whether **you make
   alive**". No ordering stands in the clause. Counter-gloss
   available: **"you make alive" (አሕየወ n941: "II,1
   vivificare") — MEDIUM, top of band** (the same-verb parallel
   in the adjacent verse is the evidence). Removed gloss begins:
   "n. act. et subst., m. et fem., Pl. ሥርዐታት፡ dispositio,
   ordinatio…".
10. **ወኮንከ (1 token: 1M 13:16, item 4's verse) — "and you
    became" wearing the entry for ድሕንጻ "plectrum".** Its live
    gloss (route `dillmann_body`, entry n7829) is the text of
    **ድሕንጻ** (n7829: "subst. [referendum ad ደጐጸ፡] pecten vel
    plectrum quo fides pulsantur" — its citation contains the
    string ወኮንከ in a harp-tuning frame). The form is ወ + the
    2ms perfect of **ኮነ** (n6290: "I,1… accidere, evenire,
    fieri"): "ገበርከ በትዕቢተ ልብከ እኩየ ወኮንከ ኀሡረ እምካልዓኒከ —
    you acted in the pride of your evil heart **and became**
    ኀሡረ from your companions" (item 4's own clause). No plectrum
    stands in the clause. Counter-gloss available: **"and you
    became" (n6290)**. Removed gloss begins: "vel ድሕንፃ፡ subst.
    [referendum ad ደጐጸ፡] pecten vel plectrum…".
11. **ዘይበልዓ (1 token: 1M 12:43, item 5's neighbouring verse) —
    "who eats" wearing the entry for አዝማች "commander".** Its
    live gloss (route `segmentation`, target በልዓ, entry n12737)
    is the text of **አዝማች** (n12737: "ʾāzmač subst. (title)
    commander, war-lord") — and that entry's own citation
    contains our stem in its true sense: "ርእዩ፡ እንዘ፡ ይበልዑ፡ —
    seeing **while they eat**". The form is ዘ + the imperfect of
    **በልዐ** (n3794: "I,1… edere, comedere"): "ውእቱኪ ዘይበልዓ
    ለበረከት ወይከብር በኀቤየ — he it is **who eats** the blessing
    and is honoured with me". No commander stands in the clause.
    Counter-gloss available: **"who eats" (n3794)**. Removed gloss
    begins: "ʾāzmač subst. (title) commander, war-lord…".
12. **ለበረከት (1 token: 1M 12:43, item 5's neighbouring verse) —
    "to the blessing" wearing the entry for the preposition ለ
    itself.** Its live gloss (route `dillmann_body`, entry n144)
    is the whole grammatical entry for **ለ** (n144:
    "praepositio inseparabilis…"). The form is ለ + **በረከት**
    "blessing" (its construct በረከተ is glossed "blessing of" in
    this layer): "ዘይበልዓ ለበረከት — who eats **to the blessing**
    [i.e. receives the blessing]". The preposition's own entry is
    not a gloss of the compound. Counter-gloss available: **"to
    the blessing" (በረከት) — MEDIUM, top of band**. Removed gloss
    begins: "praepositio inseparabilis (eadem quae לְ…)…".
13. **ይበውዕ (2 tokens: 1M 1:13; 1M 12:44, item 5's verse) — "he
    enters" wearing the entry for ለሖሳስ "whispering".** Its live
    gloss (route `dillmann_body`, target ለሖሳስ, entry n208) is
    the text of **ለሖሳስ** (n208: "n. act. susurrus, mussitatio,
    loquela submissa"). The form is the imperfect of **ቦአ**
    (n4054: "I,1… intrare, ingredi" — the entry itself presents
    the suffixed imperfect in citation: "ዘይበውኡ፡ አብያተ፡ ሰብእ፡
    — **who enter** men's houses", F.M. 17,7), and both
    occurrences read "enters": "ይበውዕ መንፈሰ ሰይጣን ዘያስሕቶሙ —
    the spirit of Satan **enters**, who deceives them" (1M 1:13);
    "ኂራን ወራትዓን ይበውዕ ወየኀድር — ኂራን and ራትዓን: **he enters**
    and dwells" (1M 12:44). No whispering stands in either
    clause. Counter-gloss available: **"he enters" (n4054)**.
    Removed gloss begins: "n. act. susurrus, mussitatio…".
14. **ወየኀድር (1 token: 1M 12:44, item 5's verse) — "and he
    dwells" wearing the entry for ተደረ "to dine".** Its live
    gloss (route `dillmann_body`, entry n7899) is the text of
    **ተደረ** (n7899: "III,1 et ተደረረ፡ III,2 coenare,
    δειπνεῖν") — and that entry's own closing note contains our
    form in its true sense: "In loco ከመ፡ ዘይተክል፡ ደብተራሁ፡
    ወየኀድር፡ ወይዴረር፡ (Jes. 38,12) ወይዴረር፡ tamquam
    interpretamentum additum est — at that place **ወየኀድር** ['and
    he dwells/pitches'] stands, and ወይዴረር ['and he dines'] was
    added as a gloss on it". The form is ወ + the imperfect of
    **ኀደረ** (n4656: "I,1… considere, domicilium collocare"):
    "ይበውዕ ወየኀድር — he enters **and dwells**". No dining stands
    in the clause. Counter-gloss available: **"and he dwells"
    (n4656)**. Removed gloss begins: "III,1 et ተደረረ፡ III,2
    coenare, δειπνεῖν…".
15. **እግዚ (8 tokens: 1M 21:22; 1M 28:20; 1M 28:48; 2M 4:8;
    2M 13:12, item 6's neighbouring verse; 3M 2:8; 3M 2:14;
    3M 3:10) — split half of "God" wearing the entry for ድንዙዝ
    "dull".** Its live gloss (route `dillmann_body`, target
    ድንዙዝ, entry n8069) is the text of **ድንዙዝ** (n8069: "part.…
    hebes, segnis, socors, tardus" — the same Rom. 11:8 citation
    as batch 41's flags 4–5: "ወሀቦሙ፡ እግዚ አብሔር፡ መንፈሰ፡ ድንዙዘ፡
    — God gave them a spirit of dullness"). In all eight
    occurrences እግዚ stands immediately before አብሔር as the first
    half of the split spelling እግዚ አብሔር (**እግዚአብሔር** n8605,
    glossed in this layer at 435 + 162 tokens): "ወሀቦሙ እግዚ
    አብሔር ከመ ይትአዘዙ ለሰብእ — **God** gave them to be subject to
    man" (1M 21:22); "ይገይሡ ኀበ እግዚ አብሔር — they flee to
    **God**" (1M 28:20; the same at 2M 4:8); the remaining five
    are the same split. Batch 41 corrected the prefixed half
    ለእግዚ (3 tokens) and the second half አብሔር (11 tokens); this
    bare first half was not in that batch's sweep and still wears
    the dullness entry. No dullness stands in any of the eight
    clauses. Counter-gloss available: **"God" (n8605) — MEDIUM,
    top of band** (split fragment, as batch 41's flags 4–5).
    Removed gloss begins as flags 4–5's in batch 41: "part. (a
    ደንዘዘ፡) hebes, segnis, socors, tardus…".
16. **ዘአምንዎ (1 token: 2M 13:12, item 6's neighbouring verse) —
    "which they believed" wearing the entry for ምዝጋና
    "reward".** Its live gloss (route `dillmann_body`, entry
    n7720) is the text of **ምዝጋና** (n7720: "subst. praemium,
    gratia, beneficium…") — and that entry's own citation is this
    verse's canonical source: "ከመ፡ ይርከቡ፡ (martyres) ምዝጋና፡
    እምኀበ፡ እግዚአብሔር፡ በእንተ፡ ዘአምንዎ፡ — that the martyrs may
    receive a **reward** from God **because of what they
    believed**" (Macc. f. 19). The form is ዘ + the perfect of
    **አምነ** (n5469: "I,1… fidem habere, credere") with the 3ms
    suffix read collectively: "ይርከቡ ምዝጋና በእንተ ዘአምንዎ — they
    receive a reward **because of what they believed**". No
    reward stands in the form (the reward is the verse-mate
    ምዝጋና itself, correctly glossed from the same entry).
    Counter-gloss available: **"which they believed" (n5469)**.
    Removed gloss begins: "subst. praemium, gratia, beneficium
    pro re bene gesta…".
17. **ፍሥሐ (1 token: 3M 10:29, item 7's verse) — "joy" wearing
    the entry for ንቡር "seated".** Its live gloss (route
    `fold_canon`, target ፍስሐ, entry n4925) is the text of
    **ንቡር** (n4925: "part. sedens: ትዜሀር፡ ንቡረከ፡ — boast while
    **seated** in your house"). The form is the noun **ፍሥሓ**
    (n9878: "subst.… laetitia, gaudium, εὐφροσύνη"): "ትትፌጻሕ
    ፍሥሐ ዘኢየ ኃልቅ — you will rejoice with a **joy** that does
    not fail" (item 7's own clause). This is the bare noun of
    batch 41's flag 9 (በፍሥሐ "in joy", corrected there to n9874);
    the bare form is a different row and still wears the sitting
    brief behind the ሰ/ሥ fold. No sitting stands in the clause.
    Counter-gloss available: **"joy" (n9878) — MEDIUM, top of
    band**. Removed gloss begins: "part. sedens: ትዜሀር፡
    ንቡረከ፡…".
18. **ዘይሠርር (1 token: 1M 30:15, item 8's neighbouring verse) —
    "that flies" wearing the entry for ደቂቅ "small, crushed".**
    Its live gloss (route `dillmann_body`, entry n7957) is the
    text of **ደቂቅ** (n7957: "adj. et subst.… comminutus,
    contusus, contritus… minutus, parvus") — and that entry's own
    citation contains the stem in its true sense: "ይሣርር፡ ዲበ፡
    ማይ፡ — **he glides/flies over the water** (of God)" (Lit.
    Joh.). The form is ዘ + the imperfect of **ሠረረ** (n1753:
    "volare, vid. sub ሰረረ" — the main entry ሰረረ n2576 compares
    the root to طَارَ "to fly"): "ወኵሉ ዘይትሐወስ ውስተ ማይ ውኵሉ
    ዘይሠርር መልዕልተ ነራስ — and all that moves in the water, and
    all **that flies** above the birds" (the 1M 30 catalogue of
    creatures). No smallness stands in the clause. Counter-gloss
    available: **"that flies" (n1753/n2576) — MEDIUM, top of
    band** (the attestation runs through a cross-reference entry).
    Removed gloss begins: "adj. et subst. Adj., fem. ደቃቅ፡…
    comminutus, contusus, contritus…".
19. **ይምሕሮሙ (2 tokens: 2M 3:25, item 9's verse; 2M 3:27) —
    "he had mercy on them" wearing the brief "teaching".** Its
    live gloss (route `fold_dillmann`, target ምሕሮ, no entry) is
    the brief "teaching" — the fold took ምሕሮ to the መሀረ
    "docere" homograph. The form is the imperfect of **መሐረ**
    (n1146: "I,1… misereri, misericordia affici") with the 3mpl
    suffix, and both occurrences read "had mercy": "ውእተ አሚረ
    ይምሕሮሙ ተዘኪሮ ኪዳነ አበዊሆሙ — that day **he had mercy on
    them**, remembering the covenant of their fathers" (2M 3:25);
    "ይምሕሮሙ ወይሣሃሎሙ እስመ ያፈቅሮሙ — **he has mercy on them** and
    spares them, because he loves them" (2M 3:27, with the
    mercy-parallel ወይሣሃሎሙ). No teaching stands in either
    clause. Counter-gloss available: **"he had mercy on them"
    (n1146)**. Removed gloss: the whole "teaching" brief.
20. **ዘገብራ (1 token: 1M 11:2, item 10's neighbouring verse) —
    "which she did" wearing the entry for በዓል "feast".** Its
    live gloss (route `segmentation`, target ገብራ, entry n4078)
    is the text of **በዓል** (n4078: "subst.… festum, dies festus…
    convivium, epulum") — and that entry's own citation contains
    our form in its verbal sense: "ገብራ፡ ላቲ፡ ዐቢየ፡ በዓለ፡ —
    **she made** for her a great feast" (Judith 15:12). The form
    is ዘ + the 3fs perfect of **ገብረ** (n8420: "I,1… agere…
    transit., facere, creare"): "በእንተ ዘገብራ ምርኣተ ወርኩሰ
    ወዝሙተ — because of **what she did**: abomination and
    uncleanness and fornication" (item 10's own context, of
    Jerusalem). No feast stands in the form. Counter-gloss
    available: **"which she did" (n8420)**. Removed gloss begins:
    "subst, m. et fem. (ut Kuf. 6), Pl. በዓላት፡… festum, dies
    festus…".
21. **እከያ (1 token: 1M 11:4, item 10's neighbouring verse) —
    "evil" wearing the entry for ቈሪር "cold".** Its live gloss
    (route `dillmann_body`, entry n3310) is the text of **ቈሪር**
    (n3310: "adj., fem. ቈራር፡, frigidus, gelidus") — and that
    entry's own citation contains our form as the noun it
    modifies: "ከማሁ፡ ቈሪር፡ እከያ፡ — so is **evil** cold" (Jer.
    6,7, transl.). The form is **እኩይ** (n5808: "part. et adj.…
    malus, vilis… noxius, perniciosus") in its -a case form:
    "ወይትቤቀላ በኵሉ ዘገብረት እከያ — and he will take vengeance for
    all **the evil** she did". No cold stands in the form.
    Counter-gloss available: **"evil" (n5808)**. Removed gloss
    begins: "adj., fem. ቈራር፡, frigidus, gelidus…".
22. **ተዘግቡ (1 token: 2M 14:32, item 12's neighbouring verse) —
    "its being stored up" wearing the entry for ቤት "house".**
    Its live gloss (route `dillmann_body`, target ቤት, entry
    n4114) is the text of **ቤት** (n4114: "subst.… domus,
    domicilium…"). The form is the t-stem infinitive of **ዘገበ**
    (n7710: "I,1… colligere, coacervare, recondere, reponere" —
    item 1's own stem): "ምድርኒ ታወፅዕ ዕለተ ተዘግቡ ኀቤሃ — the
    earth too brings forth at the time of **its being gathered
    in** to it". No house stands in the clause. Counter-gloss
    available: **"its being stored up" (n7710) — MEDIUM, top of
    band**. Removed gloss begins: "subst., m. et fem., Pl.
    አብያት፡ domus, domicilium…".
23. **ማኅፀና (3 tokens: 1M 7:24; 2M 14:31; 2M 14:32, item 12's
    neighbouring verse) — "her womb" wearing the entry for ጠልቀ
    "to be defiled". — ALREADY FLAGGED BY BATCH 44 (its flag list,
    from the 1M 7:24 sweep); listed here because 2M 14:32 stands
    in this batch's sweep, with the overlap noted.** Its live
    gloss (route `dillmann_body`, entry n8771) is the text of
    **ጠልቀ** (n8771: "I,1… oblini i.e. contaminari, inquinari —
    its citation contains our form: ኢጠለቀ፡ ኀዲሮ፡ ውስተ፡ ማኅፀና፡
    — the Word was **not defiled** by dwelling in **her womb**",
    ho. Procli). All three occurrences are the childbirth frame:
    "ኢትክል ዓፂወ ማኅፀና — she cannot shut **her womb**" (1M 7:24;
    2M 14:31; 2M 14:32). Counter-gloss per batch 44: **"her womb"
    — MEDIUM, top of band** (the lexeme's headword row was not
    located in batch 44's pass; the nearest row ማሕፀንት n1016 is
    "deposit", a different word). Removed gloss begins: "et
    ጠልቀ፡ I,1 [vicina sunt طَلَا illevit…] oblini i.e.
    contaminari…".
24. **ሥጋት (5 tokens: 2M 14:6; 2M 14:33 ×2, item 12's verse;
    3M 9:34 ×2) — "bodies" wearing the entry for አብልየ "to let
    grow old". — ALREADY FLAGGED BY BATCH 42 (its flag list:
    "ሥጋት 'bodies' (5, n2003)"); listed here because 2M 14:33
    stands in this batch's sweep, with the overlap noted.** Its
    live gloss (route `segmentation`, target ሥጋተ, entry n3806)
    is the text of the አብልየ entry (n3806: "II,1 vetustescere
    sinere vel facere, vetustate, senio, putredine consumere —
    its citation contains our form: ወትሔድስ፡ ሥጋተ፡ — and renews
    **bodies**", Fal. f. 67). The form is the plural of **ሥጋ**
    (n2003: "subst.… caro"), and all five occurrences read
    "bodies": "ወይትጋብኡ ሥጋት ውስተ መካናቲሆሙ — the **bodies**
    gather into their places" (2M 14:33, twice); "ይትነሥኡ ሥጋት
    ወይገብዑ ነፍሳት ውስተ ሥጋት — the **bodies** rise and the souls
    return into the **bodies**" (3M 9:34, twice); the same frame
    at 2M 14:6. Counter-gloss per batch 42: **"bodies" (n2003)**.
    Removed gloss begins: "II,1 vetustescere sinere vel facere,
    vetustate, senio, putredine consumere…".
25. **ወበንፍሐተ (1 token: 2M 14:34, item 12's neighbouring
    verse) — "and at the blowing of" wearing the entry for
    ተሰፍየ "to sew".** Its live gloss (route `segmentation`,
    target ንፍሐተ, entry n3154) is the text of **ተሰፍየ** (n3154:
    "III,1 sui, consui, contexi") — and that entry's only citation
    is our very collocation: "በዳግም፡ ንፍሐተ፡ ቀርን፡ ይሰፈያ፡
    አዕፅምት፡ — at the second **blowing of the trumpet** the bones
    are joined" (Lit. Jac. Sar.). The form is ወ + በ + the noun
    ንፍሐት of **ነፍኀ** (n5347: "I,1… flare, spirare"): "ወበንፍሐተ
    ከርን ይትነሥኡ ሙታን — **and at the blowing of** the trumpet the
    dead shall rise". No sewing stands in the clause.
    Counter-gloss available: **"and at the blowing of" (n5347)**.
    Removed gloss: the whole sewing entry.
26. **ዘይበቍዖሙ (2 tokens: 1M 19:12, item 13's neighbouring
    verse; 2M 21:4) — "who profits them" wearing the entry for
    ተኀፅበ "to wash oneself".** Its live gloss (route
    `segmentation`, target ይበቍዖ, entry n4723) is the text of
    **ተኀፅበ** (n4723: "III,1… reflex. se vel sibi corpus lavare,
    abluere") — and that entry's own citation contains our stem
    in its true sense: "ምንተ፡ ይበቍዖ፡ ተኀፅቦ፡ — what does the
    washing **profit**?" (Sir. 31,30). The form is ዘ + the
    imperfect of **በቍዐ** (n3967) with the 3mpl suffix, and both
    occurrences read the same: "ወአልቦ ዘይበቍዖሙ — and there is
    none **who profits them**" (1M 19:12; 2M 21:4, of the
    sinners' hoarded goods). No washing stands in either clause.
    Counter-gloss available: **"who profits them" (n3967)**.
    Removed gloss begins: "III,1 (nonnisi semel 3 Reg. 22,38…)
    reflex. se vel sibi corpus, membra al. lavare…".
27. **ወነገሩ (1 token: 1M 19:13, item 13's verse) — "and they
    told" wearing the entry for ልኩእ "affixed, inscribed".** Its
    live gloss (route `dillmann_body`, entry n370) is the text of
    **ልኩእ** (n370: "part. affixus, agglutinatus… impressus,
    inscriptus"). The form is ወ + the perfect of **ነገረ**
    (n5195: "I,1… loqui vel dicere"): "ወነገሩ ስብሐቲሁ
    ለእግዚአብሔር ኃይሎሂ ወመንክሮሂ ዘገብረ — **and they told** his
    glory to the LORD, his power and his wonders that he did"
    (item 13's own clause, the Ps. 78 frame). No inscribing
    stands in the clause. Counter-gloss available: **"and they
    told" (n5195)**. Removed gloss begins: "part. affixus,
    agglutinatus: መልክአ፡ ሥጋሁ፡ ልኩእ፡…".
28. **ወገመል (1 token: 2M 9:22, item 14's neighbouring verse) —
    "and camel" wearing the entry for ጣዕዋ "suckling".** Its live
    gloss (route `dillmann_body`, entry n9012) is the text of
    **ጣዕዋ** (n9012: "subst.… pullus (lactens)") — and that
    entry's own citation contains our form as a separate animal:
    "ጣዕዋ፡ ላህም፡ ወፈረስ፡ ወአድግ፡ ወገመል፡ — a young one of cow,
    horse, donkey, **and camel**" (F.N. 40). The form is ወ +
    **ገመል** (n8307: "camelus, Lev. 11,4; Deut. 14,7" — the very
    food list our verse follows): "ወበሊዓ ሥጋ ሐራውያን ወገመል —
    and eating the flesh of swine **and camel**". No suckling
    stands in the form. Counter-gloss available: **"and camel"
    (n8307)**. Removed gloss begins: "subst., m. et fem., sing.
    et coll., Pl. አጣዕዋ፡… pullus (lactens)…".
29. **ወብትክ (4 tokens: 1M 17:2; 1M 17:4; 2M 9:24, item 14's
    neighbouring verse; 2M 21:22) — "and torn flesh" wearing the
    entry for ማውታ "carrion".** Its live gloss (route
    `dillmann_body`, entry n1479) is the text of **ማውታ** (n1479:
    "subst.… morticinum, cadaver") — and that entry's own
    citation contains the pair: "ማውታ፡ ወደም፡ ወብትክ፡ — carrion
    and blood **and torn flesh**" (Clem. f. 96). The form is ወ +
    **ብትክ** (n3996: "subst. discerptum, dilaniatum", Lev. 19,7),
    and all four occurrences are the food-law lists pairing it
    with ማውታ: "ወበሊዓ ዝቡሕ ወብትክ ወማውታ — and eating sacrifice
    **and torn flesh** and carrion" (1M 17:2); "ዘኢይበቍዕ ማውታ
    ወብትክ ወዝሙት — what does not profit: carrion **and torn
    flesh** and fornication" (2M 9:24); the same pair at 1M 17:4
    and 2M 21:22. Counter-gloss available: **"and torn flesh"
    (n3996)**. Removed gloss begins: "subst. (gramm. § 127,1,b)
    morticinum, cadaver (τὸ θνησιμαῖον)…".
30. **ወተዓቅቦ (1 token: 2M 9:24, item 14's neighbouring verse) —
    "and keeping (from)" wearing the entry for ተመስከነ "to
    become poor".** Its live gloss (route `dillmann_body`, entry
    n2912) is the text of **ተመስከነ** (n2912: "III,1 ad
    paupertatem redigi, egenum fieri") — and that entry's own
    citation contains our form in its true sense: "ወተዓቅቦ፡
    በተመስሎተ፡ ተመስክኖቱ፡ — and **his being kept/guarded** in
    the likeness of his poverty" (Ms. BNFet110). The form is ወ +
    the t-stem infinitive of ዐቀበ, **ተዐቀበ** (n7107: "III,1
    Pass. custodiri… servari"): "ወተዓቅቦ እመባልዕት ዘኢይበቍዕ
    ማውታ — **and keeping from** eating what does not profit:
    carrion…". No poverty stands in the form. Counter-gloss
    available: **"and keeping (from)" (n7107) — MEDIUM, top of
    band**. Removed gloss begins: "III,1 ad paupertatem redigi,
    egenum fieri…"

Adjacency notes (verse-mates and near forms, not flags):
**ድዮሙ** (1 token at 1M 5:32, gloss NULL, route `artifact_split`
— item 3's split tail, read with ትፈ as ትፈድዮሙ); **ትፈድዮሙ**
(1 token at 1M 5:32, gloss NULL, route `segmentation`, target
ትፈድዮ — item 3's unsplit twin in the same verse; its recorded
chain target is ትፈድዮ, not ትፈ, so no cascade runs from item 3);
**ወራትዓን** (1 token at 1M 12:44, gloss NULL — item 5's pair-mate,
itself unglossed; the chain form ወኂራን, 1 token, chainsB[456],
points at item 5); **ኃላፊት** (1 token at 3M 10:28, gloss NULL,
route `segmentation`, target ኃላፊተ — item 6's cascade candidate,
chainsB[320]); **አኃው** (2 tokens, gloss NULL, chainsB[154] —
item 12's chain form); **ኢየኃልቅ** (1 token, gloss NULL, route
`unresolved` — item 7's unsplit relative; its own chain form
ዘኢየኃልቅ, 1 token, chainsB[574], is likewise NULL) and **ኃልቀ**
(item 7's recorded segmentation target — not a row in the gloss
table at all); **ወመንክሮሂ** (1 token at 1M 19:13, gloss NULL,
route `unresolved` — item 13's parallel suffix-mate, መንክር
"wonder" + -ኦሂ, itself awaiting the walk); **ኃይሎ** (1 token,
gloss NULL) and **ኃይሎሙ** (3 tokens, gloss NULL, route
`segmentation`, target ኃይሎ, chainsB[92] — item 13's stem family
in the other suffix); **ኃጕል** (9 tokens, gloss NULL, chainsB[20]
— item 15's cascade candidate).

**Open questions, not flags.** (a) **ትቅሥፍ** (1M 5:32, item 3's
verse): "እመሂ እንዘ ትቅሥፍ ወእመሂ እንዘ ተሐዩ — whether… and whether
you make alive". Its live gloss (route `segmentation`, target
ቅሥፍ, entry n3293) is the noun entry "subst. secessus foras, vel
locus ad quem exitur foras — a place to go out" — a noun in a verb
slot, parallel to flag 9's verb. But no verb ቀሥፈ/ቀሥረ is attested
in Dillmann (only the noun ቀሥፍ n3294 "what is outside"), and
batch 44 held the sibling form ትቀሥሮ (1M 7:4) on exactly this
ground. Because no counter-gloss can be verified, the form is
named here as an open question rather than a flag. (b) **ወሐዊር**
(2M 9:22, item 14's neighbouring verse): "ወበሊዓ ሥጋ ሐራውያን
ወገመል ወሐዊር ውስተ ብእሲት ሐራሰ — and eating the flesh of swine
and camel and ወሐዊር into a pregnant woman…". Its live gloss
(route `dillmann_body`, entry n8729) is the text of **ገጸወ**
(n8729: "I,2 repraesentare") — a verb of representing in a
food-list slot that wants an animal name; but ሐዊር has no
Dillmann headword and no counter-reading could be verified in
this pass. Named as an open question, not a flag. (c)
**ወኢተዓበየ** (3M 4:28, item 15's neighbouring verse): "አትሒቶ
ርእሰ ገነየ በዘአበሰ ወኢተዓበየ — he humbled himself, bowed his head
for his sin, and did not…". Its live gloss (route
`segmentation`, target ተዓበየ, entry n5649) is the text of
**ተኣበየ** (n5649: "III,3 sibi invicem repugnare, se invicem
aspernari — to oppose one another", Gal. 5,17), the አበየ
"refuse" homograph. The clause's antithetic pairing with
አትሒቶ "he humbled himself" wants the ዐበየ stem ("exalt
oneself"), but ዐበየ's own entry (n7167) is a cross-reference stub
and the two stems are homographs in the merged spelling, so no
counter-gloss can be verified uniquely. Named as an open
question, not a flag.

---

## 1. ትዝግብ — 3M 5:10 (1 token)

**Recommendation: "you store up / treasure up" — HIGH.** Adopted
from the tail pace dossier (Lampy store, tail batch 16,
batch_current.jsonl); verified independently in this pass.

The verse: "ከመ ትዝግብ ለዘኢይበቍዓከ ወለዘኢትበልዕ እስመ ይቤ ይዘግቡ
ወኢየአምሩ ለዘያስተጋብዑ — that **you store up** for what does not
profit you and what you do not eat, for he said: they store up and
do not know for whom they gather". **ዘገበ** (n7710: "I,1…
Subj. ይዝግብ፡ colligere, coacervare, recondere, reponere,
condere, c. Acc., ut fruges in horrea… opes, bona") — verified
against the CSV in this pass — presents the subjunctive ይዝግብ in
its own entry and cites the same 2nd-person form at Tob. 4,9
("ሠናየ መዝገበ ትዘግብ ለከ"); ትዝግብ is the regular 2ms ት- form of
that stem, and the same verse carries the 3mpl ይዘግቡ, glossed in
this layer from n7710 itself. Canon: the exact string is 0×, the
stem ዘገበ 1× — the HIGH rests on the entry's own presentation of
the form-class, not on canon attestation, and that is stated
plainly. No competing root fits the slot. The tail grade (HIGH,
unambiguous stem + proven affix) stands.

## 2. ትፀውጎ — 3M 5:6 (1 token)

**Recommendation: HOLD.** Adopted from the tail pace dossier
(tail batch 16: unresolved, no gloss guessed); verified
independently in this pass.

The verse: "ወበከመ ትፀውጎ ለእኁከ ወበከመ ኢትፈርሆ ለእግዚአብሔር
ትትፈደይ በከመ ምግባሪከ — and according as you ትፀውጎ your brother,
and do not fear God, you will be repaid according to your deeds".
No Dillmann headword ትፀውጎ or ጸወገ was located in this pass
either; the bulk run's three one-edit targets (ተፀውጎ, ትፀውር,
ትፀውሮ) are non-unique, and the neighbouring stems do not select
one: ጸውዐ "call/invoke" (n9470, verified) has the wrong final
radical, and ጸገወ "grant graciously" (n9588, verified) would
require ትጸግዎ and contradicts the evil-requital frame (the verse
pairs the act with not fearing God, under the measure-for-measure
clauses of 3M 5:5–7). The exact string is canon 0×. **Missing
evidence, stated exactly:** a lexicon attestation for the stem
ጸወገ, or a second corpus occurrence that fixes the sense. Context
alone cannot carry a gloss. The form holds, unglossed.

## 3. ትፈ — 1M 5:32 (1 token)

**Recommendation: "you repay / requite (them) — split form of
ትፈድዮሙ" — MEDIUM.** Adopted from the tail pace dossier (tail
batch 16, on its ኃልቅ split-token precedent); verified
independently in this pass.

The verse: "ወለእለ ይገብሩ ሠናየ ከመ ትፈድዮሙ ሠናየ ወለእለ ይገብሩ
እኩየ ከመ ትፈ ድዮሙ እኪተ — and to those who do good, that **you
repay them** good; and to those who do evil, that **you repay
them** evil". The same verb stands unsplit in the verse's first
half (ትፈድዮሙ, gloss NULL) and split in the second (ትፈ +
ድዮሙ, the tail gloss NULL, route `artifact_split`). **ፈደየ**
(n10071: "I,1… solvere, rependere, retribuere" — verified
against the CSV) cites the exact stem form ትፈዲ (Sir. 8,13:
"ዘከመ ትፈዲ ለሊከ"); ትፈዲ is 3× canon, the exact string ትፈ 0×.
Graded MEDIUM, not HIGH, on the split-token discipline: the
unsuffixed split head is not an independently attested spelling.
The recorded chain for ትፈድዮሙ (chainsB[318]) targets ትፈድዮ, not
ትፈ, so no cascade runs from this item.

## 4. ኀሡረ — 1M 13:16 (1 token)

**Recommendation: HOLD.** Adopted from the tail pace dossier
(tail batch 16: unresolved, no gloss guessed); verified
independently in this pass.

The verse (on the fallen angel): "ወአንተሰ ገበርከ በትዕቢተ ልብከ
እኩየ ወኮንከ ኀሡረ እምካልዓኒከ — and you acted in the pride of your
evil heart **and became** ኀሡረ from your companions, for you are
the keeper of all the injustice…". The context wants a
separation/diminution sense, but no Dillmann headword ኀሡረ or
ኀሡር was located in this pass either, and the bulk run's twenty
one-edit targets (incl. ኀሠረ, ኀሣረ, ዐሡረ) are non-unique, none
glossed in the layer and none selected by the context. The exact
string is canon 0×. **Missing evidence, stated exactly:** a
lexicon attestation for a stem ኀሡር/ኀሠረ in a separation or
diminution sense, or a parallel occurrence. Taking any candidate
would be a context-only guess. The form holds, unglossed.

## 5. ኂራን — 1M 12:44 (1 token)

**Recommendation: HOLD.** Adopted from the tail pace dossier
(tail batch 16: unresolved, no gloss guessed); verified
independently in this pass.

The verse: "ወኀበ ሙባዓ ነገሥት ኂራን ወራትዓን ይበውዕ ወየኀድር — and he
shall enter and dwell at the assembly of kings, ኂራን and ራትዓን".
Both paired forms are unglossed in the live layer (ወራትዓን, 1
token, NULL; ራትዓን itself is not a gloss-table row), neither has
a Dillmann headword, and the slot admits a proper-name pair as
readily as common nouns. The bulk run's nine one-edit targets
(መራን, ኂሳን, ኂጣን, ኄራን, አራን, ካራን, ጌራን, ጕራን, ፋራን) are
non-unique and the context selects none. The exact string is
canon 0× (ራትዓን, the pair-mate's near form, is 8× canon but
unattested as a lexeme here). The recorded chain ወኂራን
(chainsB[456]) points at this form and cannot fire while it
holds. **Missing evidence, stated exactly:** any lexicon
attestation for ኂራን or its pair ራትዓን, or a parallel list that
fixes them as names or nouns. The form holds, unglossed.

## 6. ኃላፊተ — 2M 13:11 (1 token)

**Recommendation: "transitory / passing (fem.)" — MEDIUM.**
Adopted from the tail pace dossier (tail batch 16); verified
independently in this pass. (The slash joins two English synonyms
for the one sense of ኀላፊ, not two meanings.)

The verse (the righteous who gave their souls to death): "አእሚሮሙ
ከመ ትሤኒዩኃሪት ሕይወቶሙ እምዛቲ ምድራዊት ኃላፊተ — knowing that
their latter life is better than this earthly, **passing** [life]".
**ኀላፊ** (n4440: "n. ag. of ኀለፈ I,1… transiens, periens,
fluxus, fugax, caducus, temporalis" — verified against the CSV;
the entry cites the feminine in -ተ: "ኀለፍተ፡ ፍኖት፡", M.M. f. 164)
in the merged ኃ-for-ኀ spelling, with the regular feminine -ተ,
agreeing with the feminine life/earth it qualifies. The same stem
stands at 3M 10:28 as ኃላፊት "this transitory earth" (gloss NULL),
whose recorded segmentation target is this very form — so
**ኃላፊት is a cascade candidate (chainsB[320], +1 form / +1
token) if this item settles**. ኀለፈ is 53× canon, ኀላፊ 10×,
ኃላፊት 2×; the exact string ኃላፊተ is 0×. Graded MEDIUM, not
HIGH: the bulk run's one-edit targets are two (ኃላፊ, ኃላፊት), so
Route F uniqueness fails, and the exact spelling is not itself
cited.

## 7. ኃልቅ — 3M 10:29 (1 token)

**Recommendation: "fails / comes to an end — (joy that) does not
fail, unfailing" — MEDIUM.** Adopted from the tail pace dossier
(tail batch 16, on its ንብረ split-token precedent); verified
independently in this pass.

The verse (3M's closing doxology): "ፍሥሐ ዘኢየ ኃልቅ በመንግሥተ
ሰማያት — a **joy that does not fail** in the kingdom of heaven".
The token is the verb of ኢየኃልቅ split after the negative prefix
ኢየ (the layer's own segmentation records the unique parse
ኃልቀ). **ኀልቀ** (n4406: "I,1… confici, consumi, deficere,
evanescere; perire; desinere" — verified against the CSV)
repeatedly cites this exact negated collocation: ኢየኀልቅ ወርኅኪ
"your moon shall not fail" (Jes. 60,20), ኢየኀልቅ መቅሠፍተ ቤቱ
(Sir. 23,11), ዘኢየኀልቅ "infinitus" (4 Esr. 8,24). The unsplit
collocation ኢየኃልቅ is 2× canon; the bulk run's rival sense
"created" has no lexicon support. Graded MEDIUM, not HIGH, on
the split-token discipline: the unsuffixed split token itself is
not an independently attested spelling.

## 8. ኃሠሡ — 1M 30:16 (1 token)

**Recommendation: "they seek (me)" — HIGH.** Adopted from the
tail pace dossier (tail batch 16); verified independently in
this pass.

The verse: "ወአነ ዘእሴሲ በዘይደሉ ወበዘይትፈቀድ ለኵሎሙ እለ ኃሠሡ
ኪያየ — and I am the one who feeds, as is fitting and required,
all who **seek me**" (God as feeder of those who seek him, in
the 1M 30 catalogue of creatures God nourishes, 30:14–16).
**ኀሠሠ** (n4474: "I,1… Subj. ይኅሥሥ፡ quaerere" — verified against
the CSV) cites the 3mpl form የኀሥሡ "they seek" (Job 38,41);
ኃሠሡ is that stem in the merged ኃ-for-ኀ spelling with the
regular 3mpl ending -ሡ. The stem is 2× canon (ኀሠሠ), its
subjunctive 8× (ይኅሥሥ); the exact string is 0×, and the HIGH
rests on the unambiguous stem + proven-affix analysis. No
competing root fits the slot.

## 9. ኃሠሩ — 2M 3:25 (1 token)

**Recommendation: "they were destroyed" — MEDIUM.** Adopted from
the tail pace dossier (tail batch 16); verified independently
in this pass.

The verse: "ወሶበ ርእዮሙ ከመ ኃሠሩ በታሕተ እደዊሆሙ ለዕለ ይሣቅይዎሙ —
and when they saw that **they were destroyed** under the hands
of those who tormented them, that day he had mercy on them,
remembering the covenant of their fathers". **ሠረወ** (n1794:
"denom. a ሥርው፡ I,2 et I,1… eradicare, exstirpare, funditus
delere, stirpem perdere, plerumque de hominibus et populis" —
verified against the CSV; the entry presents the imperfect
ይሠሩ). The form reads as the plural perfect of that stem with
prosthetic ኃ-, and the people-destruction sense fits the clause
exactly. The stem is 1× canon (ሠረወ), its base noun ሥርው 22×;
the exact string is 0×. Graded MEDIUM, not HIGH: the ኃ-
prosthesis / truncated stem is not a proven unique analysis.

## 10. ኃሠራ — 1M 11:3 (1 token)

**Recommendation: HOLD.** Adopted from the tail pace dossier
(tail batch 16: unresolved, no gloss guessed); verified
independently in this pass.

The verse: "አመ ትንሣኤ ሙታን ይትከሠት ኃሠራ ለኢየሩሳልውም እስመ ኢሖረት
በሕጉ — at the resurrection of the dead, ኃሠራ will be revealed
to Jerusalem, because she did not walk in his law". A connection
to ሠረወ (n1794, item 9's stem — "eradicate, destroy utterly, of
peoples") fits the judgement context, but the ኃ- prefix and stem
shape admit rival parses (the bulk run's one-edit targets ሠራ,
አሠራ, ዓሠራ, ይሠራ, ኃሠር are all unglossed), and no form-level
attestation exists — the contrast with item 9 is that there the
plural-perfect reading and the tormentors clause fix the parse,
while here the subject and construction stay open. The exact
string is canon 0×. The neighbouring verse's የኃሥራ (1M 11:2,
3 tokens) is a different form, already Kit-ruled ("they are
brought low / (God) brings low") and not evidence for this one.
**Missing evidence, stated exactly:** a form-level attestation
of ኃሠራ, or a parallel judgement clause that fixes its subject
and sense. The form holds, unglossed.

## 11. ኃብዑ — 2M 20:7 (1 token)

**Recommendation: HOLD.** Adopted from the tail pace dossier
(tail batch 16: unresolved, no gloss guessed); verified
independently in this pass.

The verse (the David frame): "በዛቲ ፍኖት ሖርኩ ኃብዑ ሊተ መሥገርተ
ወተመየጥኩ መንገለ የማንየ ወርኢኩ ወኃጣእኩ — in this way I walked
ኃብዑ, to me a snare, and I turned to my right and saw and
sinned…". The bulk run's one-edit targets are all the "fourth"
family (ረብዑ, ራብዑ, ሰብዑ, ስብዑ, ቆብዑ, አብዑ…), none glossed in the
layer and none fitting the verse; no Dillmann attestation for
the form was located in this pass either, and no unique parse
survives. The exact string is canon 0×. **Missing evidence,
stated exactly:** any lexicon attestation or second occurrence
that takes the form out of the "fourth" family or fixes another
stem. The form holds, unglossed.

## 12. ኃው — 2M 14:33 (1 token)

**Recommendation: HOLD.** Adopted from the tail pace dossier
(tail batch 16: unresolved, no gloss guessed); verified
independently in this pass.

The verse (the resurrection of the bodies): "ወይትጋብኡ ሥጋት
ውስተ መካናቲሆሙ ኀበ ወድቀ አብድንቲሆሙ ወይትረ ኃው አብያተ መዛግብተ
ነፍሳት — and the bodies gather into their places where their
corpses fell, and there remain ኃው the houses of the treasuries
of souls…". The bulk run lists 25+ non-unique one-edit targets
(ሀው, ሐው, አኃው, አው "or", ዋው, ው…); no unique target, no
segmentation or root resolution survived, and the context —
bodies gathering to the places where the treasuries of souls
fell — does not disambiguate any candidate. The recorded chain
አኃው (2 tokens, chainsB[154]) points at this form and cannot
fire while it holds. The exact string is canon 0×. **Missing
evidence, stated exactly:** any attestation for the form itself.
The form holds, unglossed.

## 13. ኃይሎሂ — 1M 19:13 (1 token)

**Recommendation: "his power" — MEDIUM.** Adopted from the tail
pace dossier (tail batch 16); verified independently in this
pass.

The verse (the Ps. 78 frame): "ወነገሩ ስብሐቲሁ ለእግዚአብሔር ኃይሎሂ
ወመንክሮሂ ዘገብረ — and they told his glory to the LORD, **his
power** and his wonders that he did" (cf. Ps. 78:4, "his
strength, and his wonderful works"). **ኀይል** (n4628: "subst.…
vis, vires, robur, potentia — Dei: Ps. 64,7" — verified against
the CSV) with the ኃ/ኀ spelling variation, + the suffixed -ኦሂ,
in exact parallel with the following ወመንክሮሂ "and his wonders"
in the same verse (itself gloss-NULL). The stem is heavily
attested (ኀይል 101× canon, ኃይል 42×), but the -ኦሂ suffix
spelling is not a proven unique affix analysis — the stem's
other suffix chains in the layer (ኃይሎ, ኃይሎሙ, chainsB[92]) are
themselves unglossed — so stem + context caps at MEDIUM. The
exact string is canon 0×.

## 14. ኃጐል — 2M 9:23 (1 token)

**Recommendation: "perdition (destruction)" — HIGH.** Adopted
from the tail pace dossier (tail batch 16); verified
independently in this pass.

The verse: "ወዝንቱ ኵሉ ምግባሮሙ ለኃጥአን ስፍሕት ፍኖተ ወርብብት
መርበብተ ሰይጣን እንተ ትወስድ ውስተ ኃጐል ወኵነኔ ዘለዓለም — all this
is the works of sinners: the broad road and the woven net of
Satan, which leads into **perdition** and eternal judgment".
**ሀጕል** (n120: "subst.… perditio, interitus, exitium; locus
perditionis i.e. orcus" — verified against the CSV, whose row
reads "(nonnunquam ሀጉል፡ et **ሀጐል**፡, haud bene) subst.…
perditio, interitus, exitium… Matth. 7,13") explicitly records
the spelling variant ሀጐል; ኃጐል is that attested variant in the
merged ኃ-for-ሀ spelling. The noun slot after ውስተ, parallel to
ኵነኔ "judgment", matches the attested sense exactly (ሀጕል
itself 11× canon; the exact string 0×). HIGH per lexicon
attestation of the form's own spelling variant.

## 15. ኃጕለ — 3M 4:29 (1 token)

**Recommendation: "perdition / destruction" — MEDIUM.** Adopted
from the tail pace dossier (tail batch 16); verified
independently in this pass. (The slash joins two English synonyms
for the one sense, not two meanings.)

The verse: "አንተ ፈጠርከ ወአሥረፅካ ለዕልወት ወተማላዕካሁ ምስሌከ ውስተ
ኃጕለ ኢአከ በትዕቢትከ — you created him and made him a partner
with you, into **perdition**… by your pride". The stem is
**ሀጕለ** I,1 (n115/n116: "perire; perdere" — both rows verified
against the CSV), whose noun ሀጕለት is glossed "interitus,
exitium" (n121); ኃጕለ is that stem in the merged ኃ-for-ሀ
spelling, in a destruction sense governed by ውስተ and በትዕቢትከ
"by your pride". The stem is 9× canon (ሀጕለ); the exact string
is 0×. Graded MEDIUM, not HIGH: whether the token is the
construct noun ("perdition of…") or the infinitive ("to destroy
him") cannot be uniquely proven from this single occurrence.
**Cascade candidate:** the recorded chain ኃጕል (9 tokens,
chainsB[20]) targets this form — if this item settles, ኃጕል is
a candidate for the apply-time chain fixpoint (+1 form / +9
tokens), subject to that fixpoint's own rules.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ትዝግብ | 3M 5:10 | "you store up / treasure up" | HIGH (tail batch 16, adopted; ዘገበ n7710 presents Subj. ይዝግብ and cites the 2nd-person form at Tob. 4,9; the same verse's ይዘግቡ is glossed from n7710; stated: exact string canon 0×) |
| 2 | ትፀውጎ | 3M 5:6 | HOLD | (tail batch 16 unresolved; no headword ትፀውጎ/ጸወገ; three non-unique one-edit targets; ጸውዐ n9470 wrong final radical, ጸገወ n9588 wrong spelling and wrong frame) |
| 3 | ትፈ | 1M 5:32 | "you repay / requite (them)" (split form of ትፈድዮሙ) | MEDIUM (tail batch 16; same-verse unsplit twin ትፈድዮሙ; ፈደየ n10071 cites ትፈዲ, Sir. 8,13; stated: split head not independently attested) |
| 4 | ኀሡረ | 1M 13:16 | HOLD | (tail batch 16 unresolved; no headword ኀሡረ/ኀሡር; twenty non-unique one-edit targets) |
| 5 | ኂራን | 1M 12:44 | HOLD | (tail batch 16 unresolved; pair with ራትዓን, both unglossed and unattested; name pair as likely as nouns) |
| 6 | ኃላፊተ | 2M 13:11 | "transitory / passing (fem.)" | MEDIUM (tail batch 16; ኀላፊ n4440 with the feminine cited; cascade candidate ኃላፊት +1/+1) |
| 7 | ኃልቅ | 3M 10:29 | "does not fail, unfailing" | MEDIUM (tail batch 16; ኀልቀ n4406 cites the exact negated collocation three times; split-token discipline caps the grade) |
| 8 | ኃሠሡ | 1M 30:16 | "they seek (me)" | HIGH (tail batch 16, adopted; ኀሠሠ n4474 cites የኀሥሡ, Job 38,41; merged ኃ-for-ኀ + regular 3mpl ending) |
| 9 | ኃሠሩ | 2M 3:25 | "they were destroyed" | MEDIUM (tail batch 16; ሠረወ n1794, people-destruction sense; stated: ኃ- prosthesis not a proven unique analysis) |
| 10 | ኃሠራ | 1M 11:3 | HOLD | (tail batch 16 unresolved; ሠረወ connection fits the context but the parse is not unique and no form-level attestation exists) |
| 11 | ኃብዑ | 2M 20:7 | HOLD | (tail batch 16 unresolved; all one-edit targets are the "fourth" family and none fits the verse) |
| 12 | ኃው | 2M 14:33 | HOLD | (tail batch 16 unresolved; 25+ non-unique one-edit targets; context does not disambiguate) |
| 13 | ኃይሎሂ | 1M 19:13 | "his power" | MEDIUM (tail batch 16; ኀይል n4628, Ps. 78 frame, parallel ወመንክሮሂ; stated: -ኦሂ suffix spelling not a proven unique affix analysis) |
| 14 | ኃጐል | 2M 9:23 | "perdition (destruction)" | HIGH (tail batch 16, adopted; ሀጕል n120 records the variant ሀጐል in its own row, Matth. 7,13) |
| 15 | ኃጕለ | 3M 4:29 | "perdition / destruction" | MEDIUM (tail batch 16; ሀጕለ n115/n116 + ሀጕለት n121; stated: construct-noun vs infinitive not uniquely provable; cascade candidate ኃጕል +1/+9) |

Nine of the fifteen carry recommendations (three HIGH, six
MEDIUM); six are HOLDs, each with its missing evidence stated.
Every recommendation is adopted from the tail pace lane's batch-16
dossiers under the coordination instruction, and every one was
re-verified against the live layer, the Dillmann CSV and the
canon in this pass — no disagreement found. Landing-base
arithmetic (verified live above): if all nine settle as
recommended, **nine** rows change from null for **+9 forms / +9
tokens**; the two recorded-chain cascade candidates (ኃጕል, 9
tokens, via item 15; ኃላፊት, 1 token, via item 6) would add **+2
forms / +10 tokens** if the apply-time fixpoint takes them. From
the current live base that is **4,889 → 4,898 forms, 13,801 →
13,810 tokens** without cascade, **4,900 / 13,820** with both
cascade candidates. The live-error flags at the head of this
file — ወታበዝኅ (1 token), ጽድክ (1), ትብል (8), ዘኢትሁቦ (1),
ነሣእከ (2), ተሀብ (1), ለዘኢይበቍዓከ (1), ትትቀትል (1), ተሐዩ (1),
ወኮንከ (1), ዘይበልዓ (1), ለበረከት (1), ይበውዕ (2), ወየኀድር (1),
እግዚ (8), ዘአምንዎ (1), ፍሥሐ (1), ዘይሠርር (1), ይምሕሮሙ (2), ዘገብራ
(1), እከያ (1), ተዘግቡ (1), ማኅፀና (3, already flagged by batch
44), ሥጋት (5, already flagged by batch 42), ወበንፍሐተ (1),
ዘይበቍዖሙ (2), ወነገሩ (1), ወገመል (1), ወብትክ (4), ወተዓቅቦ (1);
**thirty flags, 57 tokens in all** — are replacement-only and
change no totals. The HIGH-grade flag counter-glosses are those
where the form stands in the wrong entry's own citation or is
presented in the right entry (ወታበዝኅ n4098, ጽድክ n9563, ትብል
n3743, ነሣእከ n4801, ለዘኢይበቍዓከ n3967, ወኮንከ n6290, ዘይበልዓ
n3794, ይበውዕ n4054, ወየኀድር n4656, ዘአምንዎ n5469, ይምሕሮሙ n1146,
ዘገብራ n8420, እከያ n5808, ወበንፍሐተ n5347, ዘይበቍዖሙ n3967, ወነገሩ
n5195, ወገመል n8307, ወብትክ n3996); the rest are graded MEDIUM,
top of band, and are labeled as such in their entries (ዘኢትሁቦ
n6398, ተሀብ n6398, ትትቀትል n3450, ተሐዩ n941, ለበረከት, እግዚ n8605,
ፍሥሐ n9878, ዘይሠርር n1753/n2576, ተዘግቡ n7710, ወተዓቅቦ n7107,
and the two overlap flags at their original grades). The three
open questions stated above the items — ትቅሥፍ, ወሐዊር and
ወኢተዓበየ — are not settled by any ruling here. Adjacency items
ride with the batch for Kit's awareness: ድዮሙ and ትፈድዮሙ (item
3's split tail and unsplit twin), ወራትዓን (item 5's pair-mate),
ኃላፊት and ኃጕል (the cascade candidates), አኃው and ወኂራን (the
held items' chain forms), ኢየኃልቅ and ኃልቀ (item 7's relatives),
ወመንክሮሂ, ኃይሎ and ኃይሎሙ (item 13's family). One standing
caution closes the dossier: the tail lane's batch 16 is still
open, and its close will apply its own HIGHs and mediums from
that lane — the settled check on these fifteen must be re-run
before this batch is presented or applied, and any form the tail
lane settles first drops out of this batch as already settled.

---
RULED by Kit 2026-12-19 01:24 PT: "Proceed with batch 46 as recommended and correct the flagged errors" — all 9 recommendations + 30 flagged-error corrections approved; 6 HOLDs stay open. Note: tail batch 16 may settle the same 9 first at its close (identical tail-adopted recommendations); the combined apply skips any form already glossed at apply time. Cascades ኃላፊት and ኃጕል fire only if their targets settle in this apply. Apply is combined with batches 42-49 into one transaction (Kit's larger-batch ruling, 2026-12-19).
