# Batch 43 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 42, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 43 is indices 195–209 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); the batch size is fifteen under Kit's 2026-12-19
direction ("we should do much larger batches" / "Please" — front
batches 15 rulings, was 5). Batch 42 (indices 180–194) is being
pre-checked in a parallel pass; this dossier was prepared
independently of it, and the one shared verse (3M 2:18, batch 42's
ተረሰዮ and this batch's ተዓደዊ) was researched from this side only.
**No skip was needed**: indices 195–209 are all currently null-gloss
in the layer (verified read-only in this pass — every one of the
fifteen stands route `unresolved`, recorded target NULL, one token
each), so the batch is those fifteen in order — ተአዘዞ, ተወከሎ,
ተዓለ, ተዓምነ, ተዓሥራ, ተዓውር, ተዓደዊ, ተዓደዋ, ተጸወዋ, ተጼውዑኒ, ተፈሥሖ,
ታልዕል, ታመስል, ታነሥአከ, ታክብር. Live glossed totals verified in this
pass, read 2026-12-19 (`bible_v2.db`, `mode=ro`): **4,889 forms /
13,801 tokens** (null-gloss residue 4,387 forms / 8,493 tokens of
9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass). This dossier is held
outside the bible-project tree until presented, per the batch-38
precedent.

Class-approval check (Kit, 2026-12-15): none of the fifteen falls in
a blanket-approved class as recorded, so none of them would settle
without Kit. All fifteen, plus their candidate stems (አዘዘ, ወከለ,
ዐለወ, አምነ, አሠረ, ተዐወረ, ዐደወ, ተዐደወ, ፄወወ, ጸውዐ, ተፈሥሐ, አልዐለ,
አምሰለ, አንሥአ, አክበረ), were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. One hit, and it is a
target-side record, not a class membership: ተዓውር (item 6) stands as
the recorded target of the chain form ተዓውርከ (R2[130];
chainsB[311]) — and ተዓውርከ is already glossed ("you disregarded",
route `pace_high`, 1M 7:20), so **no cascade gain is expected from
this batch**: no recorded chain target is newly glossed by it, and
no construct fires. The ይሰግዱ chain was re-checked: it still stands
gloss-NULL (route `segmentation`, recorded target ሰግዱ, at 1M 19:7),
its standing rejection on person-marking unchanged, and nothing in
this batch touches it.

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
maṣāḥǝft TEI in `sources/meqabyan/tei/` (all fifteen batch forms
spot-checked in the TEI with the grid's spelling — each stands once
in its book's TEI file); canon counts from `canon_forms.json`
(`forms` subdict, 82 canon files, 518,791 tokens). The Wikisource
community draft translations (CC BY-SA 4.0, via Amharic) are cited
only as sense corroboration where their verse alignment matches the
grid's, and every citation below was checked for alignment before
use: the 1M draft covers chapters 1–7 only, and in chapter 4 it runs
one behind the grid (its 4:16 carries the grid's 4:17 content); the
2M draft's chapter 10 aligns at 10:21 and its chapter 14 at 14:16,
its chapter 13 runs one behind (its 13:[4] is the grid's 13:5); the
3M draft's 4:14 and 8:8 align with the grid. Items at 1M 12:32,
1M 19:5, 1M 21:18 and 1M 36:12 have **no draft corroboration** (the
1M draft ends at chapter 7), and no aligned draft passage was found
for 2M 3:5 or 2M 12:6. Leslau was not needed.

The batch's shape: two HIGHs standing on a same-verse doublet and an
entry-presented subjunctive (items 6, 12); a long run of paradigm
forms one letter-step from a headword stem, each carried to the top
of MEDIUM by its clause (items 2, 5, 8, 9, 10, 11, 13, 14, 15); one
form whose sense the draft had to settle between two stems
(item 3); one participle (item 7); one passive perfect whose final
letter stays unexplained (item 1); and one genuine fork, held
(item 4). The flag haul is fourteen wrong live glosses, 28 tokens —
headlined by ለንጉሥ "to the king" (7 tokens) wearing the entry for
አቄት "artisan", ወይሁቦሙ "and he gives them" (5 tokens) wearing the
entry for አስተጼነሰ "to impoverish", and መዓቱ "his wrath" (4 tokens)
wearing the entry for መሥኃቲ "one who appeases".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Fourteen flags, 28 tokens in all, plus one knock-on row named under
flag 13 (እምትእዛዘ, 1 token, carrying the same wrong text — 29 tokens
in all if both rows are corrected). Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all fourteen carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 2, 3, 4, 5, 6, 7, 9, 10,
and 13 with its knock-on), wrong-entry attachments on
segmentation/fold/canon-stem/dillmann_body briefs (flags 8, 11,
12, 14), a noun entry standing in a verb slot (flags 2, 12), and a
proper name wearing a common-noun entry (flag 1).

1. **ወአጋግ (1 token: 1M 6:27, item 6's neighbouring verse) — the
   proper name "and Agag" wearing the entry for ጋግ "iron
   neck-chain".** Its live gloss (route `canon_stem`, target አጋግ,
   entry n8711) is the text of **ጋግ** (n8711: "subst.… vinculum
   (ferreum) jugo simile, cervici impositum, collare ferreum,
   numella: κλοιός…"). In the verse the form is the Amalekite king's
   name, in apposition to his title: "ወአጋግ ንጉሥ አማሌቅ በጸጋሙ —
   **and Agag, king of Amalek**, in his left hand['s grip]". No
   neck-chain stands in the clause. Counter-gloss available:
   **"and Agag"** (proper name). Removed gloss begins: "et ጋጋ፡
   subst. (m.), Pl. ጋጋት፡ [גָּג tectum] vinculum (ferreum)…".
2. **ኢንፈድየኩ (1 token: 1M 4:16, item 13's neighbouring verse) —
   "we do not repay you" wearing the entry for ልቃሕ "a loan".** Its
   live gloss (route `kit_ruling_segmentation`, entry n266) is the
   text of **ልቃሕ** (n266: "subts., m. et fem.: mutuum, res mutuo
   data vel accepta…") — a noun entry, whose own text contains the
   phrase "ፈድየ፡ ልቃሕ፡ (reddere mutuum)". The form is a verb: ኢ +
   the 1pl subjunctive of **ፈደየ** (n10071: "I,1… solvere,
   persolvere debitum") + the 2ms suffix: "ንሕነሰ ኢንፈድየኩ እኩየ
   ህየንተ ዘገበርከ ላዕሌነ — **we do not repay you** evil in return for
   what you did to us" (the blessed martyrs to the tyrant). No loan
   stands in the clause. The route is a Kit segmentation ruling, so
   the row's provenance is named here plainly; the gloss text it
   carries is nevertheless the noun's, not the verb's.
   Counter-gloss available: **"we do not repay you" (n10071) —
   MEDIUM, top of band**. Removed gloss begins: "subts., m. et
   fem.: mutuum, res mutuo data vel accepta; nec non mutui datio…".
3. **ትከውኑ (2 tokens: 1M 19:6, item 4's neighbouring verse;
   3M 8:4) — "you will be" wearing the entry for ንሡት "destroyed".**
   Its live gloss (route `dillmann_body`, entry n4796) is the text
   of the destroyed-participle entry (n4796: "part. destructus,
   eversus, Jud. 6,28… transl. de hominibus: ትከውኑ፡ ንሡታነ፡
   Jer. 49,18" — our exact string inside that citation, there the
   verb of the clause, not the participle). The form is the 2mpl
   subjunctive of **ኮነ** (n6290: "I,1… Subj. ይኩን፡ accidere,
   evenire, fieri"), and both occurrences read "you will be": "ትከውኑ
   አማልክተ ከመ እግዚአብሔር — **you will be** gods, like God" (the
   devil's promise, 1M 19:6); "ትከውኑ ብፁዓነ — **you will be**
   blessed" (3M 8:4). No destruction stands in either clause.
   Counter-gloss available: **"you will be" (n6290)**. Removed
   gloss begins: "part. destructus, eversus, Jud. 6,28; ናሕስ፡
   ንሡት፡ Prov. 25,24…".
4. **ወይሁቦሙ (5 tokens: 1M 21:29; 2M 6:4; 2M 21:13; 2M 21:27;
   3M 8:9, item 2's neighbouring verse) — "and he gives them"
   wearing the entry for አስተጼነሰ "to impoverish".** Its live gloss
   (route `dillmann_body`, entry n9378) is the text of
   **አስተጼነሰ** (n9378: "IV,2… ad inopiam redigere, egestate
   affligere, privare") — and that entry's own citation contains
   our form: "ኢያስተጻንሶሙ፡ (Deus) እምበረከቱ፡ ወይሁቦሙ፡ ዐስበ፡ ስብሐቶሙ፡
   Macc. f. 9" — the very line our corpus carries at 1M 21:29
   ("ወኢያስቲፂንሶሙ እምበረከቱ ወይሁቦሙ ዓሰበ ስብሐቶሙ"). The form is ወ +
   ይሁብ, the imperfect of **ወሀበ** (n6398: "I,1… Imperf. ይሁብ፡
   dare"), + the 3mpl suffix, and all five occurrences read "and he
   gives them": "ወይሁቦሙ ክብረ ወሞገሰ — **and he gives them** glory
   and favour" (3M 8:9); "ወይሁቦሙ ኵሎ በረከተ — **and he gives them**
   every blessing" (2M 21:13); "ወይሁቦሙ ኃይለ ወፀንዓ — **and he gives
   them** strength and firmness" (2M 21:27); the same construction
   at 1M 21:29; the fifth occurrence stands at 2M 6:4. No
   impoverishing stands in the form.
   Counter-gloss available: **"and he gives them" (n6398)**.
   Removed gloss begins: "IV,2 (etiam አስተጻነሰ፡ IV,3) ad inopiam
   redigere, egestate affligere, privare…".
5. **ዘይሴብሖ (1 token: 3M 4:13, item 3's neighbouring verse) —
   "who praises him" wearing the entry for አስተራመመ "to make
   silent".** Its live gloss (route `segmentation`, target ይሴብሖ,
   entry n2072) is the text of **አስተራመመ** (n2072: "IV,3 tacere
   facere, silentium poscere vel imperare…") — and that entry's own
   citation contains our form: "እንዘ፡ ይሴብሖ፡ ሕፃን፡ ለእግዚአብሔር፡
   መኑ፡ ያስተራምም፡ M.M. f. 91 — while a child **praises** God, who
   can silence him?". The form is ዘ + ይሴብሖ, the imperfect of
   **ሰብሐ** (n2690: "I,2… laudare, magnificare, celebrare Deum"),
   ይሴብሖ 7× canon: "ገብረ ዘይሴብሖ በምክረ ፈቃዱ — he made the one **who
   praises him** by the counsel of his will" (3M 4:13). No silencing
   stands in the form. Counter-gloss available: **"who praises
   him" (n2690)**. Removed gloss begins: "IV,3 tacere facere,
   silentium poscere vel imperare, ad silentium redigere, abs.…".
6. **ወለደኒ (1 token: 3M 4:15, item 3's neighbouring verse) — "he
   begot me" wearing the entry for ፈጠረ "to create".** Its live
   gloss (route `dillmann_body`, entry n10098) is the text of
   **ፈጠረ** (n10098: "I,1… creare, formare, κτίζειν") — and that
   entry's own citation names our form as the variant reading of
   this very verse tradition: "እግዚአብሔር፡ ፈጠረኒ፡ (v. ወለደኒ፡)
   Prov. 8,22". The verse is Wisdom's Prov. 8 / Sir. 24 speech:
   "እምቅድመ አውግር ወለደኒ ወእምቅድመ ይጣዕጣዕ ዓለም ፈጠረኒ — before the
   hills **he begot me**, and before … the world he created me" —
   ወለደኒ and ፈጠረኒ stand in parallel, each with its own verb;
   the layer gives both of them ፈጠረ's entry. The form is **ወለደ**
   (n6430: "I,1… parĕre… plerumque seq. Acc.") + the 1s suffix.
   Counter-gloss available: **"he begot me" (n6430)**. Removed
   gloss begins: "I,1 [فَطَر fidit (פטר), incepit, creavit] Subj.
   ይፍጥር፡ de Deo: creare, formare…".
7. **ለሔዋን (1 token: 3M 2:19, item 7's neighbouring verse) — "to
   Eve" wearing the entry for ሕብለት "ruse".** Its live gloss (route
   `dillmann_body`, entry n13085) is the text of **ሕብለት** (n13085:
   "ḥǝblat… «ruse, craft, guile»") — and that entry's own citation
   contains our form: "በሕብለት፡ አስሐታ፡ ከይሲ፡ ለሔዋን — by guile the
   serpent deceived **Eve**" (Ms. BAVet33). In our verse the same
   clause stands with the serpent's tempter addressed: "ወሶበ
   አስሐትካ ለሔዋን እንተ ተፈጥረት — and when you led **Eve** astray, who
   was created…". The form is ለ + **ሔዋን**, Eve's name (the name
   itself stands gloss-NULL at its three corpus tokens). No ruse
   stands in the form. Counter-gloss available: **"to Eve"**.
   Removed gloss begins: "ḥǝblat ሕብለት፡ ḥǝblat « ruse » (ce nom
   d'action du fondamental simple…)".
8. **ወትቤ (1 token: 2M 3:5, item 8's verse) — "and you said"
   wearing the entry for ቀደመ "to precede".** Its live gloss
   (route `dillmann_body`, entry n3610) is the text of **ቀደመ**
   (n3610: "I,1… Subj. ይቅድም፡ praeire, praecedere, antecedere…").
   The form is ወ + ትቤ, the perfect of **ብህለ** (n3743) — whose
   entry itself presents the shape: "vice Perfecti frequentant
   (abjecto ል) ይቤ፡ ትቤ" (the perfect is commonly replaced by ይቤ /
   ትቤ with the ል dropped); ትቤ is 69× canon. The clause: "ወትቤ አነ
   ሮድክዋ ለሀገር — **and you said**: 'I pursued her to the city…'".
   No preceding stands in the clause. Counter-gloss available:
   **"and you said" (n3743)**. Removed gloss begins: "I,1, (raro
   I,2 (ut Jes. 11,14 var.) [קָדַם…] Subj. ይቅድም፡ praeire,
   praecedere…".
9. **ወገብርክሙ (1 token: 2M 12:6, item 10's verse) — "and you did"
   wearing the entry for ኀንካሪ "meaning unknown".** Its live gloss
   (route `canon_stem`, target ገብርክሙ, entry n12628) is the text
   of **ኀንካሪ** (n12628: "ḫankāri subst. meaning unknown") — that
   entry's citation contains the string in its other sense: "አነ፡
   ገብርክሙ፡ ኀደራ፡ እግዚእ፡ ኀንካሪ — I, **your servant** Ḫadära
   Ǝgǝziʾǝ, ḫankari…". In our verse the form is a verb, one of three
   parallel 2mpl perfects with ትእዛዝየ as its object: "እስመ
   ተወከልክሙ ብየ ወገብርክሙ ትእዛዝየ ወኢተዓደውክሙ እምሕግየ — because you
   trusted in me, **and you did** my commandment, and you did not
   transgress from my law" — the layer's own pace evidence for the
   third of those verbs (ወኢተዓደውክሙ, pace_high) translates this
   very clause with "and you did my commandment". The noun reading
   ("your servant") leaves the clause without a verb. The form is
   ወ + the 2mpl perfect of **ገብረ** (n8420: "I,1… facere").
   Counter-gloss available: **"and you did" (n8420) — MEDIUM, top
   of band** (the clause's parallelism and the layer's own dossier
   translation fix it; the string's other attested use is the
   noun). Removed gloss begins: "ḫankāri subst. meaning unknown
   ተማኅፀንኩ፡ በጸሎትክሙ፡ አነ፡ ገብርክሙ፡ ኀደራ፡ እግዚእ፡ ኀንካሪ…".
10. **መዓቱ (4 tokens: 1M 19:17; 1M 35:8; 2M 12:8; 2M 13:4, item
    11's neighbouring verse) — "his wrath" wearing the entry for
    መሥኃቲ "one who appeases".** Its live gloss (route
    `dillmann_body`, entry n13318) is the text of **አሥኃቲ /
    መሥኃቲ** (n13318: "ʾaśḫāti, መሥኃቲ maśḫāti… «celui qui apaise,
    délivre»") — and that entry's own citation contains our form:
    "ነዋ፡ ናሁኬ፡ መዓቱ፡ ለእሳት፡ ይመጽእ፡ ላዕሌከ — behold, **the wrath**
    of fire comes upon you". The form is **መዐት** (n1522: "vel
    መዓት፡ subst.… ira (furor, aestus) ὀργή, θυμός… saepissime de
    ira Dei"; መዓት 27× canon, መዓተ 37×) + the 3ms suffix — the
    entry itself presents the suffixed shape ("መዐቱ፡ ላዕለ፡
    ባቢሎን"). All four occurrences read "his wrath": "ወየአኪ መዓቱ
    አእግዚአብሔር እመዓቱ ለንጉሥ — and **the wrath of** God is more
    grievous than the wrath of the king" (2M 13:4, our form
    standing for God's wrath in the comparison);
    "ወሰትየት እምጽዋዓ መዓቱ — and she drank from the cup of **his
    wrath**" (1M 35:8); "በያበዝኅ መይጠ መዓቱ — in the abundance of the
    turning of **his wrath**" (1M 19:17; 2M 12:8). No appeaser
    stands in any of the four clauses. Counter-gloss available:
    **"his wrath" (n1522)**. Removed gloss begins: "ʾaśḫāti,
    መሥኃቲ፡ maśḫāti, መሥሕት፡ maśḥǝt « celui qui apaise, délivre »…".
11. **ለንጉሥ (7 tokens: 1M 2:6; 1M 3:3; 1M 3:25; 1M 6:31; 1M 6:33;
    1M 12:17; 2M 13:4, item 11's neighbouring verse) — "to the
    king" wearing the entry for አቄት "artisan".** Its live gloss
    (route `fold_canon`, target ለንጉስ, entry n12770) is the text of
    **አቄት** (n12770: "ʿāqet, አቄት ʾaqet subst. 'artisan (mason,
    carpenter, silver or goldsmith, ironworker, saddle or harness
    maker)'"). The form is ለ + **ንጉሥ** (n5189: "subst.… rex"),
    and all seven occurrences read "to/of the king": "ቅድመ ገጹ
    ለንጉሥ — before the face **of the king**" (1M 3:25); "ወኢፈርሆ
    ለንጉሥ መዋቲ — and he did not fear **the** mortal **king**"
    (1M 6:31); "ሀገሩ ለንጉሥ ዓቢይ — the city **of the great king**"
    (1M 12:17); "እመዓቱ ለንጉሥ — than the wrath **of the king**"
    (2M 13:4); the same construction at 1M 2:6, 1M 3:3 and
    1M 6:33. No artisan stands in any of the seven clauses.
    Counter-gloss available: **"to the king" (n5189)**. Removed
    gloss begins: "ʿāqet, አቄት፡ ʾaqet subst. ' artisan (mason,
    carpenter, silver or goldsmith, ironworker…'".
12. **ትሕንጽ (1 token: 1M 36:12, items 12/15's verse) — "you build"
    wearing the noun entry ሕንጽ "building".** Its live gloss (route
    `segmentation`, target ሕንጽ, entry n829) is the text of the noun
    (n829: "subst. aedificatio, aedificium: ሕንጸ፡ ጥቅም፡ Jes.
    59,12…"). The form stands in the verse's chain of 2ms
    subjunctive verbs — "ትቅትል ወታሁ ትሕንጽ ወትንስት — you kill and
    give life(?), **you build** and you demolish" — and the verb's
    own entry presents the exact stem: **ሐነጸ** (n825: "I,1…
    Subj. ይሕንጽ፡ aedificare, exstruere, condere"). A building (the
    noun) stands in no verb slot. Counter-gloss available: **"you
    build" (n825)**. Removed gloss: the whole n829 noun text.
13. **እንትእዛዘ (1 token: 2M 14:17, item 14's neighbouring verse) —
    "commandment of" wearing the entry for መንዲል "head-cloth".**
    Its live gloss (route `kit_ruling_variant`, target እምትእዛዘ,
    entry n1408) is the text of **መንዲል** (n1408: "subst. [arab.
    مَنْدِيلٌ] mantile; linteum, quo mulieres caput cingunt… Pl.
    መንዲላት"). The form is እንተ + ትእዛዘ, the construct of
    **ትእዛዝ** (n5845: "subst.… praeceptum, mandatum, edictum"):
    "ከመ ይስሕቱ እንትእዛዘ እግዚአብሔር — as they err [against] **the
    commandment of** God". No head-cloth stands in the clause.
    Counter-gloss available: **"commandment of" (n5845)**.
    **Knock-on:** the variant-parent row **እምትእዛዘ** (1 token:
    1M 19:11, "ከመ ኢይትገሃሡ እምትእዛዘ እግዚአብሔር — that they not
    depart **from the commandment of** God") carries the same n1408
    text (route `dillmann_body`, evidence "form occurs in Dillmann
    entry n1408 only"); it sits outside this pass's ±1 sweep and is
    named here because flag 13's gloss is inherited from it. Its
    counter-gloss is **"from the commandment of" (n5845)**.
    Removed gloss begins (both rows): "subst. [arab. مَنْدِيلٌ
    مِنْدِيلٌ mantile; linteum, quo mulieres caput cingunt] Pl.
    መንዲላት…".
14. **ታምጽእ (1 token: 2M 14:15, item 14's neighbouring verse) —
    "it brings" wearing the entry for ቀጸበ "to make a sign".** Its
    live gloss (route `dillmann_body`, entry n3710) is the text of
    **ቀጸበ** (n3710: "I,1… Subj. ይቅጽብ፡ innuere (oculis, vultu,
    manu), nutu significare, nutare, nictare"). The form is the
    subjunctive of **አምጽአ** (n1654: "II,1 venire facere… afferre,
    adducere" — a headword, glossed in this layer at its six
    tokens; አምጽአ 24× canon), in a purpose clause between two
    parallel subjunctives: "ትስሕበከ ሀብልከ ከመ ታምጽእ ነፍሰከ እምኀበ
    ሀለዉከ ወታገብዓከ — your rope draws you, **so that it brings**
    your soul from where you are, and returns you…" (the last verb
    is Kit-ruled "and it will bring you back / return you"). No
    nodding or signing stands in the clause. Counter-gloss
    available: **"it brings" (n1654) — MEDIUM, top of band**.
    Removed gloss begins: "I,1 [vic. قَطَبَ caperavit frontem;
    قَصَبَ contorsit cirrum; innuere autem significantes…".

Adjacency notes (verse-mates and near forms, not flags):
**ተዓውርከ** (1 token at 1M 7:20, glossed "you disregarded", route
`pace_high`, recorded target ተዓውር — item 6's chain partner, already
settled; no cascade fires from item 6 because the chain's only
recorded dependent is already glossed); **ዘይትዓደዉ** (1M 21:19,
gloss NULL, route `segmentation`, target ይትዓደዉ — the ተዐደወ stem's
imperfect, awaiting the walk; items 7–8's stem-mate) and
**ወኢተዓደውክሙ** (2M 12:6, glossed "and you did not transgress",
route `pace_high` — the same stem's 2mpl perfect, in item 10's own
verse); **ወተጼወዋ** (2M 10:21, gloss NULL, route `fold_canon` —
item 9's own first occurrence under the ወ- spelling, a separate
form awaiting its own walk) and **ወተጼወዉ** (2M 10:20, gloss NULL —
the same verb in the neighbouring verse); **ዕቤራተ** (2M 10:21,
gloss NULL — the widows of item 9's verse, on the draft's reading);
**ወአስመረሰ** and **አዕለውኮ** (3M 4:14 — the latter Kit-ruled "you
exalted him"; item 3's verse-mates, read in item 3's dossier);
**ወታኅሥር** (1M 36:12, gloss NULL, route `kit_ruling_variant` — the
"and you abase" of items 12/15's antithetic chain, itself awaiting
the walk); **ሔዋን** (3 tokens, gloss NULL — Eve's name standing
bare, flag 7's stem-mate).

**Open questions, not flags.** (a) **ተአቲቶ** (2M 14:16, item 14's
verse): "ወሥጋከኒ ተአቲቶ ወዊኖ ምስብዒተ — and your flesh, ተአቲቶ, and
its wine, sevenfold…". Its live gloss (route `dillmann_body`,
target መክረሚያ, entry n12661) is the text of **መክረሚያ** (n12661:
"makramiyā subst. shelter for spending the rainy saison") — and
that entry's citation contains our form in an adverbial-looking
use: "ወእምዝ፡ ሕቀ፡ ተአቲቶ፡ እምውእቱ፡ ኀረዩ — and then, having moved a
little from there, they chose…". Whether the citation's use and our
verse's use are the same word, and what either means, could not be
verified in this pass: the form is canon 0×, no Dillmann headword
or body hit stands for it beyond that citation, and the 2M draft's
aligned 14:16 ("the Lord's dew of charity shall arouse you, being
seven-fold like the flesh of our father Adam") does not render the
word separately. Because no counter-gloss can be verified, the form
is named here as an open question rather than a flag; it is NOT
settled by any ruling in this batch. (b) **ተዓምነ** (1M 19:5) is
item 4 of this batch, held there on a stated fork — named here so
the open-question count is complete in one place.

---

## Item 1 — ተአዘዞ (1M 21:18; 1 token) — recommendation: "commanded" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 21:18 (from the layer):
"…ወመፍትሕ ለቤተ ሠናያተ ተአዘዞ እምእግዚአብሔር በእደ ዚአሁ ይፍዲ ለኵሉ
ሰብእ በጽድቁ እስመ ሠናይተ ፍጻሜ ለኵሉ — …and a key for the house of
the good ones, **ተአዘዞ** from God by his hand; he redeems every
man in his righteousness, for good is the end of all." (Verse-mates:
ወመፍትሕ "and a key" via n9981; ሠናያተ "good ones" via n2714; ይፍዲ
gloss NULL; ለኵሉ and ለኵሉ ሰብእ settled.)

**What is attested.** The stem **ተአዘዘ** is a Dillmann headword:
n5842 "ተአዘዘ III,2 1) imperari, juberi, mandari, (i.e. passivum
verbi I,1) c. Acc. rei et በኀበ vel እምኀበ ab aliquo… ተአዘዘ እምኀበ
እግዚአብሔር Dan. apocr. 1,55" — the III,2 (passive) of **አዘዘ**
(n5841: "I,1… jubere, praecipere, mandare"). The entry's own
government is the verse's exact construction: a command issuing
**እም** ("from/by") God — "ተአዘዞ እምእግዚአብሔር በእደ ዚአሁ" =
"commanded from God by his hand". The stem's paradigm is well
attested in canon (ተአዘዘ 12×, ተአዘዙ 7×, ተአዘዛ 1×); the governing
root is attested in this layer at አዘዘ and ትእዛዝ (n5845,
"commandment"). The clause's subject field is plural (ሠናያተ, "the
good ones"), and the form functions as their predicate or
participle: the good ones are those commanded by God.

**What is inferred / the stated limit.** The exact string ተአዘዞ is
canon 0×, and its final **-ኦ** is not the regular III,2 perfect
ending (-ኦ for -አ, or the form is the stem's passive participle in
the corpus's final-ኦ writing, as in ተመይጦ and ገብሮ elsewhere in
this layer). The plural agreement (plural subject, singular-looking
form) is part of the same informality. Neither step touches the
stem or the sense, which the entry's government fixes; but because
the exact form is unattested and the final letter is unexplained,
the grade stops at MEDIUM — top of band on the strength of the
entry's own government matching the clause word for word. The 1M
draft ends at chapter 7: **no draft corroboration exists for this
verse**, stated plainly.

**Recommendation: "commanded"** (MEDIUM, top of band; entry
n5842).

## Item 2 — ተወከሎ (3M 8:8; 1 token) — recommendation: "trusted" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 3M 8:8 (from the layer):
"ወባዕደንሂ እለ ከማሆሙ አጥብኡ ተወከሎ በእግዚአብሔር ወኢምዕዎሙ ፀሮሙ —
and others also, who were like them, were eager, **ተወከሎ** in
God, and their enemies did not overcome them." (Verse-mates:
አጥብኡ "were eager" via n950; ወኢምዕዎሙ "and did not overcome them"
via n1543; ፀሮሙ "their enemies" settled.)

**What is attested.** The stem **ተወከለ** is a Dillmann headword:
n6675 "ተወከለ III,2 [توكل] 1) confidere, sperare in aliquo, c. c.
በ… ተወከለ፡ በእግዚአብሔር፡ (Deo) ይኩን፡ ረዳኤከ፡ Ps. 36,3" — the III,2
of ወከለ (n6674), and its stated construction, "confidere c. በ",
is the verse's own: ተወከሎ **በ**እግዚአብሔር, "trusted **in** God".
The stem is canon-attested (ተወከለ 6×, ተወከሉ 3×). The verse is a
heroes catalogue (the previous verse names Mordecai and Esther,
Judith and Gideon, Deborah and Barak, Jephthah and Samson), and
"trusted in God" is the catalogue's predicate for these figures.
The 3M draft aligns at this verse (its ch. 8 [8]): "…and other
persons like them who were disciplined to believe in the Lord and
whose enemies did not defeat them" — a loose rendering, via
Amharic, but it reads the verb as trust/belief in the Lord and the
clause's tail ("enemies did not defeat them") matches ወኢምዕዎሙ
ፀሮሙ exactly. The final **-ኦ** is the proven 3ms suffix in this
very verse series (አጥብኡ … ወኢምዕዎሙ … ፀሮሙ — the -ኡ/-ኦሙ suffixes
run through the clause), or the corpus's final-ኦ perfect writing;
either way the stem and sense stand.

**What is inferred / the stated limit.** The exact string ተወከሎ
is canon 0×, and whether the form is singular with suffix or a
plural perfect in -ኦ writing is not separable from the string
alone; the gloss is therefore number-neutral ("trusted"), as the
layer's briefs often are. The sense is not in doubt: the entry's
own construction (c. በ) is the clause's, and no rival stem presents
itself (ተወከለ is a headword, not a reconstruction).

**Recommendation: "trusted"** (MEDIUM, top of band; entry n6675).
The gloss leaves the number unmarked, matching the form's
ambiguity.

## Item 3 — ተዓለ (3M 4:14; 1 token) — recommendation: "you perverted" (MEDIUM)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 3M 4:14 (from the layer):
"እስመ ያአምር ኵሎ እምቅድመ ይትገበር እስመ ያአምርከ እምቅድመ ይፍጥርከ ከመ
ተዓለ ትእዛዞ ወአስመረሰ እምቅድመ ይፍጥርከ ወአዕለውኮ ወሶበ አዕለውኮ
ፈጠረ ለገብሩ አዳም ከመ አርአያሁ ወምስሉ — for he knows all things
before they are done; for he knew you before he created you, that
**ተዓለ** his commandment; and … before he created you, and
አዕለውኮ; and when አዕለውኮ, he created his servant Adam in his
image and likeness." (Verse-mates: ያአምር "he knows" via n5446;
ትእዛዞ "his commandment" via n5845; አዕለውኮ Kit-ruled "you exalted
him"; አዳም settled.)

**The fork, stated first.** Two stems present themselves, and the
dossier does not hide that the choice between them is the item:
(a) **አልዐለ** (n410: "II,1 exaltare, elevare") — the stem of the
verse's own አዕለውኮ, Kit-ruled "you exalted him" two words later;
but no paradigm of አልዐለ yields the string ተዓለ: its II,1 perfect
is አልዐለ / አዕለውከ-shaped (as the verse itself shows) and its
subjunctive is ያልዕል (item 12 of this batch). The exalt reading is
formally impossible for this string. (b) **ዐለወ** (n6924: "I,1…
1) pervertere, mutare, transformare… ተዐለውከ፡ እምትእዛዝየ፡ Num.
32,17… 2) depravare, corrumpere… ይፈቅዱ፡ ይዕልዉ፡ ትምህርቶ፡ Gal.
1,7" — to pervert the teaching) — whose III,1 ተዓለወ is the
"pervert / transgress" stem, and whose entry cites exactly our
construction: perverting a **commandment/teaching** (Gal. 1:7;
Num. 32:17 "ተዐለውከ እምትእዛዝየ — you turned aside from my
commandment"). The 3M draft aligns at this verse (its ch. 4 [14])
and reads the clause as violation, not exaltation: "He knew you
before He created you — **that you would demolish His Command**.
…when you denied Him, He created His servant Adam in His own
Features and Example." The addressee is a pre-Adam figure who
would violate the command and then falls — the frame the
"perverted" reading fits and the "exalted" reading does not.

**What is inferred / the stated limits.** The III,1 stem ተዓለወ is
itself canon 0× (ዐለወ's own forms: ዐለወ 12×, ዐለዉ 10×, ዐለዋ 5×),
and our form takes two formal steps from it: **ዓ for ዐ** (the
corpus's standing homophone spelling) and the **final ወ
unwritten** (ተዓለ for ተዓለወ). The draft is a loose witness — it
renders አዕለውኮ itself as "when you denied Him", against Kit's
ruled "you exalted him" — so it is cited only for the field of the
verb (violation, not exaltation), not for wording. Because the
stem is unattested in this conjugation and two letters are
involved, the grade is MEDIUM, not the top of the band; the rival
reading is not merely weaker but formally excluded, which is what
keeps the item out of HOLD.

**Recommendation: "you perverted"** (MEDIUM; entry n6924, the
stem ተዓለወ of ዐለወ, "pervertere" — of the commandment, on the
entry's own Gal. 1:7 / Num. 32:17 construction).

## Item 4 — ተዓምነ (1M 19:5; 1 token) — HOLD

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 19:5 (from the layer):
"አኮኑ አአምር ከመ ተዓምነ እግዚአብሔር ወመላእክቲሁ አላ ሰብአኒሁ —
is it not that I know that **ተዓምነ** God and his angels, or his
humans…?" (Verse-mates: አአምር "I know" via n5446; መላእክቲሁ "his
angels" via n1363; ሰብአኒሁ "his humans" via n2500. The speaker is
the devil, answering God's question why he envies Adam.)

**The fork, stated.** Two one-step candidates present themselves,
and the clause separates neither:
(a) **ተአምነ**, the III,2 of አምነ (n5471: "ተአምነ III,2
confidere, fidere, fiduciam ponere in aliquo, c. Acc. vel ለ…") —
our form differs by one letter (ዓ for አ), and the sense "trusted"
is the bulk record's candidate. But the clause's subject is God:
"that God trusted his angels / his humans" — the devil's speech
argues God's favour toward Adam; God "trusting" the angels or
mankind is not a reading the passage supports, and ተአምነ itself
is canon 0× (the stem is a headword without canon attestation in
this corpus's canon set).
(b) **ተዓይነ**, the III,1 of ዐይነ (n7029: "ዐየነ I,2… ተዓየነ III,1
apparere, conspici, manifestari") — canon-attested 16×, differing
by one letter the other way (ም for ይ): "that God **appeared** [to]
his angels / his humans" — a theophany reading the clause can
also carry, with ወ as "and" joining the objects loosely.
Neither candidate is attested for the exact string (canon 0×);
both are one letter away; the context (the devil's rhetorical
question about God's dealings with angels and men) does not decide
between trust and appearance, and the verse's own tail (አላ
ሰብአኒሁ, "or his humans") is itself unsettled in construction.

**What is missing, stated exactly.** A second witness to the
string — a variant reading in the TEI tradition or a parallel
clause elsewhere in the corpus — or a Leslau/CDG attestation of
either stem in this shape. Neither exists in the sources this pass
could reach. Per the binding discipline (context-only inference
caps at MEDIUM, and here the context does not even select between
two stems), the item is **held**, not guessed.

**Recommendation: HOLD** — open question, carried in the flags
section's open-questions paragraph.

## Item 5 — ተዓሥራ (1M 12:32; 1 token) — recommendation: "she was bound" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 12:32 (from the layer):
"ወይጸንሕ እስከ ዕለተ ኵነኔ እስከ ለዓለም ወዕለተ ደይን ዓባኡ እስመ ተዓሥራ
በኃጢአት — and it remains until the day of judgment, forever; and
the day of judgment is great, because **ተዓሥራ** in sin."
(Verse-mates: ይጸንሕ "it remains" via n9224; ኵነኔ "judgment" via
n6216; ደይን "judgment" via n7780; በኃጢአት "in sin" via n1178.)

**What is attested.** The bulk record's candidate is the passive
of **አሰረ** (n5550: "I,1… ligare, vincire, colligare, obligare"),
whose entry itself notes the spelling with ሠ: the CSV headword
carries "አሠረ" as its variant, and the cross-reference entry
n5492 ("አሠረ vid. አሰረ") points the ሠ-spelled stem to the same
lexeme. The stem's passive (III,1/III,2) is the "was bound" of the
judgment frame. The decisive parallel stands one verse later, in
the same judgment speech, and Kit has already ruled it: **ትትዓሠሪ**
(1M 12:33, "ነፍሰ ርቱዓን ወነፍሰ ኃጥአን ይትዐሰሩ… ወነፍሰ ጻድቃንሰ ትትዓሠሪ
ወትትዐሰይ ለኪ — the soul of the righteous **you (f.) will be
bound** and repaid"), glossed "you (f.) will be bound" by Kit's
ruling of 2026-12-18 (route `kit_ruling`), with the homograph fork
disclosed in that dossier (the ሠ-spelled stem against ዐሠረ n6965,
"to invite to a feast"). Our form is the same stem's 3fs perfect
in the same discourse: "[she] **was bound** in sin" — the feminine
subject continuous with the daughter-of-Jerusalem address of
12:33 and the personified city/soul of 12:31–32.

**What is inferred / the stated limits.** This is a homograph
fork of the standing kind (ሰ/ሠ variation), and by Kit's
2026-12-15 ranking the homograph-fork class stays case-by-case —
which is what this dossier is. The feast stem (ዐሠረ n6965) cannot
read the clause: nothing is invited or feasted "in sin" on the way
to the day of judgment, and the next verse's ruled parallel
carries the binding sense in the identical frame. The exact
string ተዓሥራ is canon 0×; the grade rests on the ruled
same-discourse parallel + the entry's own ሠ-spelling note, which
is paradigm evidence, not form attestation — MEDIUM, top of band.
The 1M draft ends at chapter 7: **no draft corroboration exists
for this verse**.

**Recommendation: "she was bound"** (MEDIUM, top of band; entries
n5492/n5550, stem አሰረ "ligare", III passive).

## Item 6 — ተዓውር (1M 6:28; 1 token) — recommendation: "you disregarded" (HIGH)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 6:28 (from the layer):
"ተዓውር ተዓውርኮ ትእዛዘ እግዚአብሔር ወኢትትመሀር እምአቡከ አዳም —
**ተዓውር**, you disregarded, the commandment of God, and you did
not learn from your father Adam." (Verse-mates: ትእዛዘ "the
commandment of" via n5845; ወኢትትመሀር "and you did not learn" via
n13191; አዳም settled.)

**What is attested — a same-verse spelling doublet, and a ruled
one.** The verse itself carries the suffixed doublet
**ተዓውርኮ**, glossed in this layer "you disregarded" (route
`kit_ruling`, Kit's ruling of 2026-12-18: "the commandment of
God" as its object, stem ተዐወረ). The
doublet's parse is on record in that ruling and in the pace
dossier for its unsuffixed twin **ተዓውርከ** (1M 7:20, glossed
"you disregarded", route `pace_high`): **ተዐወረ** (n7226: "III,2
[pt. et intrans.] negligere, non curare, despicere, in specie
praecepta divina et humana" — to disregard, in particular divine
and human precepts). Our form is that stem's bare perfect with
**ዓ written for ዐ** — the corpus's standing homophone spelling —
standing in the same verse, with the same object (ትእዛዘ
እግዚአብሔር), as its own ruled doublet. The form is also the
recorded chain target of ተዓውርከ (classes R2[130]; chainsB[311]),
i.e. the layer's own class records already analyse the pair
exactly this way.

**Grade.** HIGH on two of the binding grounds at once: a
same-verse spelling doublet whose gloss is settled by Kit's own
ruling, and the recorded-target analysis. The only formal step is
the ዓ/ዐ letter, which the doublet itself exhibits (the verse
writes both ተዓውር and ተዓውርኮ with ዓ). No inference is involved.

**Recommendation: "you disregarded"** (HIGH; entry n7226, stem
ተዐወረ III,2 — identical to the ruled doublet's gloss in the same
verse).

## Item 7 — ተዓደዊ (3M 2:18; 1 token) — recommendation: "transgressor of" (MEDIUM)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 3M 2:18 (from the layer):
"ዘከመ ተረሰዮ ላቲ ከማከ ተዓደዊ ትእዛዘ እግዚአብሔር — as [ተረሰዮ] to her,
so you, **ተዓደዊ** the commandment of God." (Verse-mates: ተረሰዮ
is batch 42's item in the same verse — researched independently
there, and not analysed here; ትእዛዘ "the commandment of" via
n5845; the addressee is the serpent/tempter figure of the
surrounding speech, whose fall the chapter recounts.)

**What is attested.** The stem is **ተዐደወ**, the III,1 of ዐደወ
(n7328: "ዐደወ I,1… transgredi… ተዐደወ III,1 id. q. I,1"), and the
entry presents the stem's imperfect in the exact -ዊ shape:
"ኢትትዐደዊ፡ አፍላገ፡ Job 38,11 (thou shalt not transgress the
rivers)". The I,1 participle stands one entry earlier: **ዕደዊ**
(n7326: "ዕደዊ part.… transgrediens: ዕደዊ፡ አፍላገ፡ transgressor of
rivers") — the -ዊ ending is this root's participle formation. Our
form, with **ዓ for ዐ**, is the III,1 participle in that same
formation: "transgressor of", standing in apposition to ከማከ
("like you") with ትእዛዘ እግዚአብሔር as its object — "like you,
**transgressor of** the commandment of God". The stem's other
corpus forms corroborate the family in this layer: ወኢተዓደውክሙ
(2M 12:6, "and you did not transgress", `pace_high`) and item 8 of
this batch (ተዓደዋ, 2M 3:5).

**What is inferred / the stated limits.** The III,1 *participle*
itself is not presented in n7328 (the entry presents the III,1
imperfect; the participle parallel comes from the I,1 entry
n7326), and the exact string is canon 0× — so the grade is
MEDIUM, not the top of the band. A finite reading ("you
transgressed") is not formally excluded; the participle is
recommended because the -ዊ ending is the root's attested
participle formation (ዕደዊ) and because the clause's ከማከ frame
("like you, X of the commandment") takes a nominal predicate more
naturally than a second finite verb. If Kit prefers the finite
reading, the stem, entry and sense are unchanged.

**Recommendation: "transgressor of"** (MEDIUM; entries n7326/
n7328, stem ተዐደወ III,1 participle).

## Item 8 — ተዓደዋ (2M 3:5; 1 token) — recommendation: "they transgressed" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 2M 3:5 (from the layer):
"ወትቤ አነ ሮድክዋ ለሀገር ወተዓደዋ እግዚአብሔር ውሉድከ እለ ወለድከሙ
በኃጢአትከ — and you said: 'I pursued her to the city'; and
**ተዓደዋ** God, your children whom you begot, for your sin."
(Verse-mates: ወትቤ is flag 8 above — currently wearing ቀደመ's
entry, counter-gloss "and you said" (n3743); ውሉድከ "your
children" via n6430; ወለድከሙ "whom you begot" via n6430;
በኃጢአትከ "for your sin" via n1178.)

**What is attested.** The same form under the ዐ spelling,
**ተዐደዋ**, is canon-attested (1×) — the III,1 perfect 3mpl of
**ተዐደወ** (n7328, item 7's stem: "ዐደወ I,1… transgredi… ተዐደወ
III,1 id. q. I,1"). Our form differs by the single standing
letter, **ዓ for ዐ**. The clause fixes person and sense: the
subject is ውሉድከ እለ ወለድከሙ ("your children whom you begot",
plural), the object እግዚአብሔር, the ground በኃጢአትከ ("for your
sin") — "your children **transgressed** God for your sin". The
corpus parallel with the identical ዓ spelling stands glossed in
this layer: ወኢተዓደውክሙ (2M 12:6, "and you did not transgress",
route `pace_high`, its evidence citing n7328).

**What is inferred / the stated limit.** The exact string with ዓ
is canon 0× (the ዐ twin is 1×), and the stem's III,1 is presented
in the entry without a full paradigm — the grade is therefore
MEDIUM, top of band: one letter from a canon-attested form of a
headword stem, with the clause and a same-spelling corpus parallel
both fixed. No draft corroboration was found for this verse (the
2M draft's early chapters retell the judges cycle under different
numbering; no aligned passage carries the clause).

**Recommendation: "they transgressed"** (MEDIUM, top of band;
entry n7328, stem ተዐደወ III,1).

---

## Item 9 — ተጸወዋ (2M 10:21; 1 token) — recommendation: "were taken captive" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 2M 10:21 (from the layer):
"ወተጼወዋ ዕቤራተ ወኢበከያ ላዕለ አምታቲሆን እለ ሞቱ እስመ ተጸወዋ ወሀለዋ
ላዕለ ርእሶን — and the widows **were taken captive**, and they did
not weep over their [husbands] who had died, because **ተጸወዋ**
and they were upon their own heads." (Verse-mates: ወተጼወዋ and
ዕቤራተ gloss NULL — see the adjacency notes; ወኢበከያ "and they did
not weep" via n4035; ሞቱ "who died" via n1472; ርእሶን "their
heads" via n2244. The verb stands twice in the verse, once under
the ወተጼወዋ spelling at its head and once as our bare form.)

**What is attested.** The stem is a Dillmann headword family:
**ፄወወ** (n9763: "quadril.… capere (armis), captivum facere vel
ducere, in captivitatem abducere, praedari") and its passive
**ተፄወወ** (n9764: "III,1 pass.… ከመ፡ ኢይፄወዋ፡ አንስቲያሆሙ፡ Judith
4,12 — that their wives not be taken captive"). The passive is
canon-attested (ተፄወወ 6×, ተፄወዋ 3×), and its entry's own
citation has women as the captive subject — our verse's widows.
The 2M draft aligns at this verse (its ch. 10 [21]) and renders
both occurrences as capture: "**The widows were captured**; as
they were taken, they wept for themselves, yet they did not weep
for their dead husbands" — fixing the clause's sense (and reading
አምታቲሆን as the husbands) independently of the lexicon.

**What is inferred / the stated limits.** Our form writes **ጸ
for ፄ** (the standing homophone letter) and the 3mpl ending as
**-ዋ** where the canon twin writes -ዉ; the exact string is canon
0×. Two small steps, both of the corpus's standing kinds, with the
stem a headword, its passive paradigm canon-attested, the
same-verse doublet (ወተጼወዋ) attesting the verb's presence in the
clause, and the aligned draft rendering it "were captured" — the
grade is MEDIUM, top of band; it is not HIGH because the form
itself is attested under neither spelling in canon.

**Recommendation: "were taken captive"** (MEDIUM, top of band;
entry n9764, stem ተፄወወ III,1, passive of ፄወወ n9763).

## Item 10 — ተጼውዑኒ (2M 12:6; 1 token) — recommendation: "you call me" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 2M 12:6 (from the layer):
"ወሶበ ተጼውዑኒ ወታአምኑ ብየ ወታገብዑ ሀየ ወኢትትዐሰሩ ወኢትትዐሰዩ ነዋ
ሀሎኩ ምስሌክሙ ወአድኅነክሙ — and when **ተጼውዑኒ** and you believe
in me and you return there, and you are not bound and not repaid
— behold, I am with you, and I will save you." (Verse-mates:
ወታአምኑ "and you believe" via n5459; ወታገብዑ "and you return" via
n8455; ወኢትትዐሰሩ "and you are not bound" via n5550 — item 5's
stem in the same speech; ወአድኅነክሙ "and I will save you" via
n8025. The speaker is God, promising presence and deliverance.)

**What is attested.** The stem is **ጸውዐ** (n9470: "I,2…
vocare, clamare, invocare… እጼውዐከ፡ እስመ፡ ስምከ፡ Jes. 45,4 — I
call you by your name"), a headword whose entry presents the
imperfect with an object suffix in exactly our frame. The
suffixed imperfect is canon-attested in both persons of our
frame: ትጼውዑኒ 2× ("you call me") and ይጼውዑኒ 4× ("he calls me") —
the ት-…-ኒ frame (2nd-person imperfect + 1s object suffix) is
itself attested, only the initial letter differs. The clause
fixes the sense: God's speech, "and when you call me… behold, I
am with you, and I will save you" — the call-and-answer frame.

**What is inferred / the stated limit.** Our form writes **ተ
for ት** (ተጼውዑኒ for ትጼውዑኒ) — one letter, of the kind this
manuscript varies freely; the exact string is canon 0×. Stem,
frame, suffix and sense are each attested; the single letter step
keeps the grade at MEDIUM, top of band. No aligned draft passage
was found for this verse.

**Recommendation: "you call me"** (MEDIUM, top of band; entry
n9470, stem ጸውዐ I,2 imperfect + 1s suffix).

## Item 11 — ተፈሥሖ (2M 13:5; 1 token) — recommendation: "rejoicing" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 2M 13:5 (from the layer):
"አሐቲ ዕለት ተፈሥሖ በአዕፃዳተ ገነት ይኄይስ እምአእላፍ ዓመታተ ሕይወት
በምድር ወአሐተ ሰዓተ ሣህለ ዚአከ ይኄይስ እምአእላፍ ዓመታተ ሕይወተ ዓለም —
one day of **ተፈሥሖ** in the courts of Paradise is better than
thousands of years of life on earth; and one hour of your pardon
is better than thousands of years of the life of the world."
(Verse-mates: አሐቲ "one" via n24; ዕለት "day" via n6714; ገነት
"Paradise" via n8576; ይኄይስ "is better" via n1170; ሣህለ "pardon
of" via n2902.)

**What is attested.** The stem **ተፈሥሐ** is a Dillmann headword:
n9875 "ተፈሥሐ III,2 [فرح] gaudere, laetari, exsultare" — the III,2
of ፈሥሐ (n9874: "I,1… gaudere, laetari"), canon-attested as a
stem (ተፈሥሐ 19×, ተፈሥሑ 38×, ተፈሥሓ 2×). Our form is its verbal
noun in the -ኦ shape, standing as the genitive of measure after
አሐቲ ዕለት ("one day of rejoicing") — the nominal slot the clause
requires, parallel to the second colon's አሐተ ሰዓተ ሣህለ ("one hour
of pardon", ሣህለ likewise a verbal noun). The 2M draft's ch. 13
runs one behind the grid, and its 13:[4] carries this verse's
saying ("being righteous in the Garden (Paradise) for one day is
better than living many eras in this world — and that finding
Your pardon for one hour, O Lord, is better than many eras") —
confirming the verse's identity and its two-colon structure; its
rendering of the noun itself ("being righteous") is loose, via
Amharic, and is not relied on for the gloss.

**What is inferred / the stated limit.** The exact string ተፈሥሖ
is canon 0×, and the -ኦ final is read as the stem's nomen
actionis shape rather than a perfect — the clause's syntax (a
day **of** X, parallel to an hour **of** pardon) is what fixes
the nominal reading. Stem and sense are headword-attested; the
grade is MEDIUM, top of band, on the unattested exact string.

**Recommendation: "rejoicing"** (MEDIUM, top of band; entry
n9875, stem ተፈሥሐ III,2, verbal noun).

## Item 12 — ታልዕል (1M 36:12; 1 token) — recommendation: "you exalt" (HIGH)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 36:12 (from the layer):
"ወአንተሰ ትቅትል ወታሁ ትሕንጽ ወትንስት ታክብር ወታኅሥር ታልዕል ወታትሕት
ዘታሕቲከ ላዕሌከ — and you: you kill and give life(?), you build
and you demolish, **ታክብር** and you abase, **ታልዕል** and you
make low those below you, above you." (Verse-mates: ትቅትል "you
kill" via n3652; ትሕንጽ is flag 12 above — counter-gloss "you
build" (n825); ትንስት "you demolish" via n4796; ወታኅሥር gloss NULL;
ወታትሕት "and you make low" via n1159. The verse is a chain of 2ms
subjunctives addressed to the proud ruler.)

**What is attested — the entry presents the stem itself.** The
verb is **አልዐለ** (n410: "II,1 [cf. ለዓለ] 1) attollere,
extollere, exaltare, elevare… **Subj. ያልዕል**… Imperat. አልዕል"),
whose entry presents the subjunctive stem አልዕል in its own text.
Our form is that subjunctive with the 2ms prefix: ታ- + አልዕል =
ታልዕል, "you exalt" — the proven-affix analysis on an
entry-presented stem, standing in the verse's antithetic chain
(exalt / make low: ታልዕል ወታትሕት). The stem is canon-attested
(አልዕል 3×, ያልዕል 1×).

**Grade.** HIGH on the binding ground of an unambiguous stem +
proven-affix analysis: the lexicon itself presents the
subjunctive, and the ታ- 2ms prefix is the paradigm's regular
imperfect marker (the verse's own chain shows it throughout:
ትቅትል, ታክብር, ታትሕት). The exact string ታልዕል is canon 0×, but
no inference about stem or sense is involved — the entry and the
paradigm carry the whole analysis. The 1M draft ends at chapter
7: **no draft corroboration exists for this verse**, and none is
needed.

**Recommendation: "you exalt"** (HIGH; entry n410, II,1
subjunctive of አልዐለ, 2ms).

## Item 13 — ታመስል (1M 4:17; 1 token) — recommendation: "you supposed" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 4:17 (from the layer):
"እንዘ ታመስል ከመ ዘከትልከነ ከመዘ ኵልከነ ጽቡዓነ በእደ ጽላኢተነ — while
**ታመስል** as though you killed us, as though we were all
subdued by the hand of our enemy." (Verse-mates: ዘከትልከነ "that
you killed us" via n3652; ጽቡዓነ "we are subdued" via n9304;
ጽላኢተነ "our enemy" via n9688. The speakers are the righteous
souls, addressing the devil who boasts over them.)

**The fork, and how the clause + draft settle it.** Two stems
present themselves, and the dossier states both: (a) **አምሰለ**
(n1261: "II,1… similem putare vel existimare, putare… ከመ፡
አምሰልዎ፡ ለገብርኪ፡ Dan. 3,96 in similitudinem servi tui eum
habuerunt") — "to deem, suppose, regard as"; (b) **መሰለ**
(n1259: "I,1… similis fuit vel visus est"), whose imperfect
ይመስል is canon 32× — "to be/seem like". Our form is the ታ- 2ms
imperfect of either stem's subjunctive base (አምስል / መስል —
the two bases converge in the string ታመስል). The clause selects
(a): the souls' point is that the devil's killing of them was
only in his own supposing — "while **you supposed**, as though
you had killed us" — a verb of deeming with the devil as its
subject and the ከመ-clause as its content; reading (b) ("while
you are like, as though you killed us") leaves the clause
without its argument. The 1M draft, which in chapter 4 runs one
behind the grid, carries this verse at its 4:16 and reads it the
same way: "…and you thought you had conquered us in your
thoughts, **as it seemed to you that you killed us**, as though
you had subdued us by our enemy's hand" — "it seemed to you" is
the draft's rendering of our form, in the supposing field.

**What is inferred / the stated limits.** The exact string is
canon 0× under either stem; አምሰለ's own subjunctive base is
presented in its entry only through the perfect citation
(አምሰልዎ), and the selection between the two stems rests on the
clause's argument structure plus the draft — context-grade
evidence, honestly stated. That is exactly the MEDIUM band; the
selection is strong enough (the rival reading does not construe)
for the top of it.

**Recommendation: "you supposed"** (MEDIUM, top of band; entry
n1261, II,1 of አምሰለ, 2ms imperfect).

## Item 14 — ታነሥአከ (2M 14:16; 1 token) — recommendation: "will raise you up" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 2M 14:16 (from the layer):
"ወሥጋከኒ ተአቲቶ ወዊኖ ምስብዒተ ታነሥአከ ጠለ ምሕረቱ ለእግዚአብሔር —
and your flesh, ተአቲቶ (open question, flags section), and its
wine, sevenfold: **ታነሥአከ** the dew of the mercy of God."
(Verse-mates: ወሥጋከ "and your flesh" via n2003; ምስብዒተ
"sevenfold" via n2457; ጠለ "the dew of" via n1623; ምሕረቱ "the
mercy of" via n13192. The next verse runs on the resurrection:
"ወትትነሥእ ሥጋከ እምአልባሲሃ ወትገብእ ነፍስከ ውስተ ሥጋከ — and your
flesh **will rise** (ትትነሥእ) from its garments, and your soul
will return into your flesh".)

**What is attested.** The stem is **አንሥአ** (n4803: "II,1
tollere, extollere, attollere, sublevare… humi jacentem, lapsum"
— to raise up one lying fallen), whose entry presents the
imperfect with an object suffix: "ያነሥእዎ፡ እምውስተ፡ ሐቅለ፡ ጽዮን፡
Zach. 9,16". Our form is that imperfect with the ታ- prefix and
the 2ms suffix **-ከ**: ታነሥአከ. The frame's roles are fixed by
the clause: the subject is the feminine noun phrase ጠለ ምሕረቱ
ለእግዚአብሔር ("the dew of God's mercy" — the ታ- is its 3fs
agreement), the object is "you" (the dead addressee), and the
next verse's ትትነሥእ (the same root's passive, "will rise")
confirms the raising frame. The 2M draft aligns at this verse
(its ch. 14 [16]) and renders it: "After your flesh has lived
separate from your soul, **the Lord's dew of charity shall
arouse you**, being seven-fold like the flesh of our father
Adam" — "shall arouse you" for our form, corroborating stem,
roles and sense.

**What is inferred / the stated limit.** The exact suffixed
string is canon 0× (አነሥአ 3×, ያነሥእ 2×, ያነሥአ 2× are the stem's
attested neighbours), and the subject's femininity is read from
ጠለ's gender in the clause, not from the string alone. Stem,
suffix frame and sense are each entry- or clause-attested; the
grade is MEDIUM, top of band.

**Recommendation: "will raise you up"** (MEDIUM, top of band;
entry n4803, II,1 imperfect of አንሥአ + 2ms suffix).

## Item 15 — ታክብር (1M 36:12; 1 token) — recommendation: "you honour" (MEDIUM, top of band)

**Live state:** gloss NULL, route `unresolved`, target NULL,
1 token. Verse 1M 36:12 — the same verse as item 12 (quoted in
full there): "…ትንስት **ታክብር** ወታኅሥር ታልዕል ወታትሕት — you
demolish, **ታክብር**, and you abase, you exalt, and you make
low."

**What is attested.** The verb is **አክበረ** (n6172: "II,1
[כבד I,2] magni aestimare (facere), honorare, in honore habere,
honore afficere…") — the Decalogue's own verb: its imperative
አክብር is "honour your father and your mother" (the layer glosses
አክብር at 3 tokens on this entry). The II,1 subjunctive stem
አክብር is canon-attested (8×; ያክብር 1×), and our form is that
stem with the verse's running 2ms prefix: ታ- + አክብር = ታክብር,
"you honour". The gloss is kept distinct from item 12's "you
exalt" (አልዐለ, n410, "exaltare, elevare") on purpose: the verse
pairs the two different verbs in sequence, and ከብረ's core
(honour/glory) and ለዓለ's core (height) are rendered by their own
English words.

**What is inferred / the stated limit.** The exact string
ታክብር is canon 0×; the analysis is stem + proven prefix on an
attested subjunctive base, in a verse whose whole chain is 2ms
subjunctives. It stops short of item 12's HIGH for one stated
reason: n6172's entry presents the imperative and the sense, but
does not itself print the subjunctive stem the way n410 prints
ያልዕል — the subjunctive base here rests on the canon
attestations (አክብር 8×) rather than the entry's own presentation.
The 1M draft ends at chapter 7: **no draft corroboration exists
for this verse**.

**Recommendation: "you honour"** (MEDIUM, top of band; entry
n6172, II,1 subjunctive of አክበረ, 2ms).

---

## Summary for Kit

Batch 43 — fifteen forms, all unsettled, none in a
blanket-approved class; no skip needed. Fourteen recommendations
and one hold:

| # | Form | Tokens | Recommendation | Grade | Entry |
|---|---|---|---|---|---|
| 195 | ተአዘዞ | 1 (1M 21:18) | "commanded" | MEDIUM, top | n5842 |
| 196 | ተወከሎ | 1 (3M 8:8) | "trusted" | MEDIUM, top | n6675 |
| 197 | ተዓለ | 1 (3M 4:14) | "you perverted" | MEDIUM | n6924 |
| 198 | ተዓምነ | 1 (1M 19:5) | — HOLD — | fork unresolved | n5471 / n7029 |
| 199 | ተዓሥራ | 1 (1M 12:32) | "she was bound" | MEDIUM, top | n5492 / n5550 |
| 200 | ተዓውር | 1 (1M 6:28) | "you disregarded" | HIGH | n7226 |
| 201 | ተዓደዊ | 1 (3M 2:18) | "transgressor of" | MEDIUM | n7326 / n7328 |
| 202 | ተዓደዋ | 1 (2M 3:5) | "they transgressed" | MEDIUM, top | n7328 |
| 203 | ተጸወዋ | 1 (2M 10:21) | "were taken captive" | MEDIUM, top | n9764 |
| 204 | ተጼውዑኒ | 1 (2M 12:6) | "you call me" | MEDIUM, top | n9470 |
| 205 | ተፈሥሖ | 1 (2M 13:5) | "rejoicing" | MEDIUM, top | n9875 |
| 206 | ታልዕል | 1 (1M 36:12) | "you exalt" | HIGH | n410 |
| 207 | ታመስል | 1 (1M 4:17) | "you supposed" | MEDIUM, top | n1261 |
| 208 | ታነሥአከ | 1 (2M 14:16) | "will raise you up" | MEDIUM, top | n4803 |
| 209 | ታክብር | 1 (1M 36:12) | "you honour" | MEDIUM, top | n6172 |

**Fourteen flagged-error corrections, 28 tokens** (all verified
from the live layer in this pass; replacement-only — no total
changes), each with a verified counter-gloss: ወአጋግ "and Agag"
(1); ኢንፈድየኩ "we do not repay you" (n10071, 1); ትከውኑ "you
will be" (n6290, 2); ወይሁቦሙ "and he gives them" (n6398, 5);
ዘይሴብሖ "who praises him" (n2690, 1); ወለደኒ "he begot me"
(n6430, 1); ለሔዋን "to Eve" (1); ወትቤ "and you said" (n3743, 1);
ወገብርክሙ "and you did" (n8420, 1); መዓቱ "his wrath" (n1522, 4);
ለንጉሥ "to the king" (n5189, 7); ትሕንጽ "you build" (n825, 1);
እንትእዛዘ "commandment of" (n5845, 1); ታምጽእ "it brings" (n1654,
1) — plus the knock-on row እምትእዛዘ (1 token, 1M 19:11) carrying
flag 13's wrong text, counter-gloss "from the commandment of"
(n5845), named outside the sweep bound: **29 tokens in all if
both rows are corrected**.

**Open questions carried, not settled by any ruling in this
batch:** item 198 ተዓምነ (fork: ተአምነ "trusted" against ተዓይነ
"appeared", neither separable in the clause) and ተአቲቶ
(2M 14:16 — wearing መክረሚያ's entry text, no counter-reading
verified).

If all fourteen recommendations settle as recommended: **+14
forms / +14 tokens → 4,903 forms / 13,815 tokens glossed**
(4,373 forms / 8,479 tokens remaining). No cascade is expected —
the batch's only recorded chain target (ተዓውር, item 6) has its
sole recorded dependent (ተዓውርከ) already glossed. The totals
above are stated against the live base verified in this pass
(4,889 / 13,801); the pace job and batch 42 are both live, so the
base must be re-verified at presentation and at apply, per the
batch-41 addendum precedent.

---
RULED by Kit 2026-12-19 01:17 PT: "Proceed with batch 43 as recommended and correct the flagged errors" — all 14 recommendations + 14 flagged-error corrections approved, including the knock-on parent row እምትእዛዘ named in flag 13 (29 tokens in all); HOLD ተዓምነ stays open; ተአቲቶ stays an open question untouched. Apply is combined with batches 42/44–49 into one transaction (Kit's larger-batch ruling, 2026-12-19).
