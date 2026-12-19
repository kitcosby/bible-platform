# Batch 49 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 48, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 49 is indices 285–299 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **The two ends have met on this stretch**: the tail pace
job's batch 15 (closed and applied 2026-12-18) already dossiers all
fifteen of these forms, and the coordination check in this pass —
live layer read-only (`bible_v2.db`, `mode=ro`) plus the tail store
on Lampy (`/home/mcpgw/projects/meqabyan-study/residue_batches/
batch_015.jsonl`) — found **eleven of the fifteen already glossed
live, in every case with exactly the tail batch-15 recommendation**,
and the remaining four (አረሲስ, አቤሐሰ, አኀዜ, አእ) graded UNRESOLVED by
the tail dossier and still gloss-NULL live. Per the coordination
instruction, the tail recommendations and grades are **adopted** for
all fifteen — cited as provenance, not re-derived — and no
disagreement with the lexicon evidence visible in this pass was
found for any of them. Live glossed totals verified in this pass,
read 2026-12-19: **4,889 forms / 13,801 tokens** (null-gloss residue
4,387 forms / 8,493 tokens of 9,276 forms / 22,294 tokens in all; the
FK baseline is the standing 176,042, not re-run in this read-only
pass). This dossier is held outside the bible-project tree until
presented, per the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. The only hits are አኀበ
(R2[175][0]; chainsB[333] form) and its target ኀበ (R2[175][2],
R2[234][2]; chainsB[0]/[333] targets) — and አኀበ is already settled
(item 7), so no class action arises from this batch and **no cascade
is expected**: no open item glosses a recorded chain target. The
ይሰግዱ chain was re-checked: it still stands gloss-NULL (route
`segmentation`, recorded target ሰግዱ, at 1M 19:7), its standing
rejection on person-marking unchanged, and nothing in this batch
touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only
where a word genuinely carries dual meanings; otherwise a single
rendering. Every recommendation adopted or proposed in this dossier
is a single rendering.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail store dossiers (`batch_015.jsonl` and
`batch_015_summary.md` on Lampy — the provenance for all fifteen
items); Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (አረሲስ, አቤሐሰ and አኀዜ
spot-checked in LIT1819Maccab.xml with the grid's spelling — all
three stand); canon counts from `canon_forms.json` (`forms` subdict,
82 canon files, 518,791 tokens). All fifteen exact forms are canon
0×. The Wikisource community draft (CC BY-SA 4.0, via Amharic) was
checked by keyword for the two in-range unresolved items (1M 3:21,
1M 4:17 — the 1M draft covers chapters 1–7 only); no rendering of the
አረሲስ address or of the አእ clause was located, so **no draft
corroboration** is claimed for any item in this batch. Leslau was
not needed for the adopted items; for the four holds it remains the
unchecked avenue, as the tail dossiers state.

The batch's shape: the front walk has converged with the tail —
eleven settled forms whose tail dossiers stand, four holds the tail
also could not resolve, and the batch's new content is its flag
haul: **twenty-two wrong live glosses, 45 tokens** — headlined by
ወተንሥኡ "and they arose" (5 tokens) wearing the entry for ሎዛን
"ladanum resin", ደፈኖሙ "covered them" (4 tokens) wearing the entry
for ማዕበል "wave" whose own citation is Ex. 15:5, ወዘበእንተ "and
concerning" (4 tokens) wearing an ascetic verb's entry, and ወብትክ
"and what is torn" (4 tokens) wearing its list-neighbour's entry for
ማውታ "carrion". Four of the twenty-two flags (flags 4, 20, 21, 22)
duplicate flags already filed by batches 42, 43 and 44 and are
noted as overlaps where they stand.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty-two flags, 45 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all twenty-two carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 2, 5, 6, 7, 8, 10, 12, 13,
16), wrong-entry attachments on segmentation/fold/headword briefs
(flags 1, 3, 4, 9, 11, 15, 17, 18, 20, 21, 22), a Kit-ruling
variant attachment (flag 14, provenance named in its entry), and a
wrong-homograph brief (flag 19).
Flags 4, 20, 21 and 22 duplicate flags already filed by batches
42/43/44; they are listed because the forms stand in this batch's
verses, and the overlap is noted on each so no correction is
applied twice.

1. **ይሰቅልዎሙ (1 token: 1M 3:20, item 1's neighbouring verse) —
   "that they hang them" wearing the entry for ሰቅል "shekel".**
   Its live gloss (route `segmentation`, target ሰቅል, entry n2650)
   is the text of **ሰቅል** (n2650: "n. peregr., sc. σίκλος, שֶׁקֶל
   siclus (didrachma): pondus… numus…") — a weight and coin. The
   clause is the prefect's order against the martyrs: "ወአዘዘ
   ይሰቅልዎሙ ወየሐድሱ ቍስሎሙ — and he ordered **that they hang them**,
   and that they reopen their wounds". The stem is **ሰቅለ**, whose
   entry cluster stands at nn2642–2645 (ተሰቅለ n2642 "III,1
   suspendi, in specie crucifigi"; ስቁል n2643 "suspensus, in specie
   crucifixus"; ስቅለት n2644 "suspendium, crucifixio"), 3× canon.
   No shekel stands in the clause. Counter-gloss available: **"that
   they hang them" (ሰቅለ, n2642 cluster) — MEDIUM, top of band**
   (the stem family is attested and the order-frame fixes the sense;
   the active subjunctive string itself is attested nowhere).
   Removed gloss begins: ", ስቅል፡, ሰቅሎ፡, ሰቅሎስ፡, ሰቅሎን፡ n. peregr.,
   sc. σίκλος…".
2. **ኢይበልዑ (1 token: 1M 3:22, item 1's neighbouring verse) —
   "they do not eat" wearing the entry for ፃኵ "thigh".** Its live
   gloss (route `dillmann_body`, entry n9747) is the text of **ፀኵ**
   (n9747: "subst.… coxa, coxendix") — and that entry's own citation
   contains our form in our exact construction: "ወበእንተዝ፡ ኢይበልዑ፡
   አይሁድ፡ ሥርዋተ፡ ፃኵ፡ — and therefore the Jews **do not eat** the
   sinew of the thigh" (Sx. Nah. 28). The form is ኢ + the imperfect
   of **በልዐ** (n3794: "I,1… edere, comedere… deglutivit,
   devoravit", 14× canon), and its one corpus occurrence reads the
   same: the beasts are set on the martyrs "እንዘ ኢይበልዑ ሲሳዮሙ —
   while **not eating** their flesh". No thigh stands in the form.
   Counter-gloss available: **"they do not eat" (n3794)**. Removed
   gloss begins: "(ጸኵ፡) vel ፃኵ፡ subst. [שׁוֹק…] coxa, coxendix…".
3. **ይፈጽምዎሙ (1 token: 1M 3:22, item 1's neighbouring verse) —
   "they finish them off" wearing the entry for ምግብ
   "administration".** Its live gloss (route `segmentation`, target
   ይፈጽም, entry n1602) is the text of **ምግብ** (n1602: "subst.
   administratio, dispensatio, munus, procuratio, tutela,
   οἰκονομία"). The form is the imperfect of **ፈጸመ** (n10120:
   "I,2… finire") with the 3mpl suffix — and n10120's entry itself
   presents our spelling: "Stirpem I,1 sc. ፈጽመ፡ Marc. 4,29 et
   ይፈጽም፡ Rom. 5,3 exhibet… Platt". The clause: the beasts are set
   on the martyrs "ከመ ይፈጽምዎሙ ሶቤሃ ምስለ አዕፅምቲሆሙ — so that they
   **finish them off** at once, together with their bones". No
   stewardship stands in the form (ours writes ጽ for the entry's
   ጸ, stated). Counter-gloss available: **"they finish them off"
   (n10120)**. Removed gloss begins: "subst. administratio,
   dispensatio, munus, procuratio, tutela, οἰκονομία…".
4. **አዕፅምቲሆሙ (4 tokens: 1M 3:22, item 1's neighbouring verse;
   1M 10:4; 1M 10:5; 3M 9:33) — "their bones" wearing the entry for
   ወሰደ "to lead/bring".** Its live gloss (route `fold_canon`,
   target አዕጽምቲሆሙ, entry n6593) is the text of ወሰደ ("I,1…
   ducere et ferre… bringen"). All four occurrences read "their
   bones": "ምስለ አዕፅምቲሆሙ — together with **their bones**" (1M
   3:22); "መቃብር ወበልየ አዕፅምቲሆሙ — graves and the decay of **their
   bones**" (1M 10:4); "ይትነሥኡ አዕፅምቲሆሙ ለምውታን — **the bones** of
   the dead will rise" (1M 10:5); "ተቀጥቀጡ አዕፅምቲሆሙ — **their
   bones** were crushed" (3M 9:33). **OVERLAP: this form is already
   flagged by batch 42** (counter-gloss "their bones", n7381, same
   four tokens); it is listed here because 1M 3:22 is in this
   batch's sweep — one correction, not two. Removed gloss begins:
   "I,1 [fortasse primitus ponere, שִׁית, יָסַד] Subj. ይውስድ…".
5. **ትወልዶሙ (2 tokens: 2M 14:31 and the same clause repeated at
   2M 14:32, item 2's neighbouring verses) — "she bears them"
   wearing the entry for ርክበት "acquisition, finding".** Its live
   gloss (route `segmentation`, target ወልዶሙ, entry n2269) is the
   text of **ርክበት** (n2269: "n. act.… acquisitio… inventio") —
   whose citation contains our target: "ርክበተ፡ ወልዶሙ፡ (amissi) Sx.
   Hed. 24" ("the finding of their lost offspring"). The form is
   ትወልድ (imperfect of **ወለደ** n6430: "I,1… parĕre de feminis",
   62× canon; ወልድ 150× canon) + the 3pl suffix, and both
   occurrences are the one clause, of the pregnant woman and in
   parallel of the earth: "ኢትክል ዓፂወ ማኅፀና… አላ ትወልዶሙ ሶቤሃ በምዕር
   — she cannot hold back her womb… but **she bears them** at once,
   in pain". No finding stands in the form. Counter-gloss
   available: **"she bears them" (n6430) — MEDIUM, top of band**
   (the stem is a headword and both clauses fix person and sense;
   the suffixed string is attested nowhere). Removed gloss begins:
   "n. act., Pl. ርክበታት፡, acquisitio, ut: ርክበተ፡ ንዋይ…".
6. **ይዕቀቦ (1 token: 2M 4:23, item 3's neighbouring verse) — "he
   guards him" wearing the entry for ጥዒና "health".** Its live
   gloss (route `segmentation`, target ዕቀቦ, entry n9023) is the
   text of **ጥዒና** (n9023: "subst. sanitas, bona valetudo") —
   whose citation contains our segment: "ዕቀቦ፡ በሰላም፡ ወበጥዒና፡
   Lit. 164,3". The form is the subjunctive of **ዐቀበ** (n7105:
   "I,1… Subj. ይዕቀብ፡, Imperat. ዕቅብ፡… custodire") + the 3ms
   suffix, in the prayer "ወከመ ይዕቀቦ በበዓቱ ወበፀአቱ — and that **he
   guard him** in his going out and his coming in". No health
   stands in the form. Counter-gloss available: **"he guards him"
   (n7105)** — stem presented in its entry with this subjunctive +
   the proven suffix. Removed gloss begins: "subst. sanitas, bona
   valetudo: F.M. 1,4…".
7. **ጽድቁ (3 tokens: 1M 26:4; 2M 4:25, item 3's neighbouring verse;
   3M 3:7) — "his righteousness" wearing the entry for ተዐወቀ "to
   be known".** Its live gloss (route `dillmann_body`, entry n7236)
   is the text of **ተዐወቀ** (n7236: "III,1 animadverti, percipi,
   cognosci, agnosci") — and that entry's own citation contains our
   form: "ከመ፡ ይትዐወቅ፡ ጽድቁ፡ Mich. 6,5" ("that **his righteousness**
   be known"). The form is **ጽድቅ** (n9563: "subst.… rectum, jus et
   fas", 349× canon) + the 3ms suffix, and all three occurrences
   read "his righteousness": "በእንተ ጽድቁ ዘገብረ — because of **the
   righteousness** he did" (1M 26:4); "ፍትሐ ጽድቁ ወኂሩቱ — the
   judgment of **his righteousness** and his goodness" (2M 4:25);
   "በኵነኔ ጽድቁ ለእግዚአብሔር — by the judgment of **God's
   righteousness**" (3M 3:7). No being-known stands in the form.
   Counter-gloss available: **"his righteousness" (n9563)**.
   Removed gloss begins: "(raro ተዐወቀ፡ ut Jes. 3,9) III,1
   animadverti, percipi, cognosci, agnosci…".
8. **ወኂሩቱ (1 token: 2M 4:25, item 3's neighbouring verse) — "and
   his goodness" wearing the entry for ነጎጋው "wandering,
   hesitation".** Its live gloss (route `segmentation`, target
   ኂሩቱ, entry n8558) is the text of **ነጎጋው** (n8558: "subst.
   vagatio, fluctuatio, haesitatio, trepidatio") — whose own
   citation uses our exact form in our sense: "ኂሩቱ፡ ለልብና፡
   ትዕግሥት፡ — **the goodness** of Lebanon is patience" (Fal. f. 53).
   The form is ወ + **ኂሩት** (the noun of **ኄር** n4637: "adj.…
   bonus, praestans, egregius", 85× canon) + the 3ms suffix:
   "ወይሰምዑ ፍትሐ ጽድቁ ወኂሩቱ ለመቃቢስ — and they hear the judgment of
   his righteousness **and his goodness**, of Maccabee". No
   wandering stands in the form. Counter-gloss available: **"and
   his goodness" (n4637)**. Removed gloss begins: "subst. vagatio,
   fluctuatio, haesitatio, trepidatio, Chrys. ho. 34…".
9. **እምቀቲል (1 token: 1M 4:28, item 5's neighbouring verse) —
   "from the slain" wearing the entry for ሐይወ "to live".** Its
   live gloss (route `dillmann_body`, entry n940) is the text of
   **ሐይወ** (n940: "I,1… vivere"). The form is እም + **ቀቲል** (the
   passive participle of **ቀተለ** n3450 "occidere", ቀቲል 3×
   canon), in the king's words: "ወአንሰ ሕቀ ክመ ዘእምተረፍኩ እምቀቲል —
   and I, a remnant, as one who was left over **from the slain**".
   No living stands in the form. Counter-gloss available: **"from
   the slain" (n3450) — MEDIUM, top of band** (the participle is
   the regular formation of a headword stem and the clause fixes
   the sense; ቀቲል as a standalone headword was not sighted in the
   CSV). Removed gloss begins: "I,1 (Marc. 1,42 rom. legitur
   ሐየወ፡, errore typographi)… vivere Gen. 5,3 seq.…".
10. **ወቀቲለ (1 token: 1M 17:5, item 8's verse) — "and killing"
    wearing the entry for ትሕጽጽት "scarcity".** Its live gloss
    (route `dillmann_body`, entry n1005) is the text of **ትሕጽጽት**
    (n1005: "subst. exiguitas, pusillitas") — whose citation
    contains our form in that other sense: "ይወልድ፡ ጽእለተ፡ ወጽልአ፡
    ወቀቲለ፡ Phlx. 79". In our clause the form stands in the sin
    list as the verbal noun of **ቀተለ** (n3450), which its own
    entry presents in this very collocation: "ቀቲለ፡ ነፍስ፡ Clem. f.
    147" and "sive subjuncto ነፍሰ፡, ut Matth. 5,21": "ወቀቲለ ነፍሰ
    ሰብእ በዓመፃ — **and killing** a human soul in iniquity". No
    littleness stands in the clause. Counter-gloss available:
    **"and killing" (n3450)**. Removed gloss begins: "subst.
    exiguitas, pusillitas: መዐት፡ ምስለ፡ ትሕጽጽተ፡ ልቡና…".
11. **ወብትክ (4 tokens: 1M 17:2; 1M 17:4, item 8's neighbouring
    verse; 2M 9:24; 2M 21:22) — "and what is torn" wearing the
    entry for ማውታ "carrion".** Its live gloss (route
    `dillmann_body`, entry n1479) is the text of **ማውታ** (n1479:
    "subst.… morticinum, cadaver") — the neighbouring list-word's
    entry, whose own citation lists our form as a separate item:
    "ማውታ፡ ወደም፡ ወብትክ፡ Clem. f. 96". All four occurrences are the
    one dietary-sin list: "ወበሊዓ ዝቡሕ ወብትክ ወማውታ — and eating
    sacrifice **and what is torn** and carrion" (1M 17:2); "ወበሊዓ
    ማውታ ወብትክ ወዝሙት" (1M 17:4); "ዘኢይበቍዕ ማውታ ወብትክ ወዝሙት"
    (2M 9:24); "ይርኁቁ እምአግዕዎ ወብትክ ወማውታ" (2M 21:22). The stem
    is **በትከ**, attested in the CSV by its t-stem **ተበትከ** (n3994:
    "III,1 rumpi, abrumpi, divelli, abscindi") — torn off, as flesh
    torn by beasts in the Lev. 11 / Ex. 22:31 frame the lists
    invoke. No carrion stands in the form itself. Counter-gloss
    available: **"and what is torn" (n3994 family) — MEDIUM**
    (the stem family is attested and every list fixes the sense;
    stated: the I,1 noun ብትክ is not separately headworded in the
    CSV, and the exact string is canon 0×). Removed gloss begins:
    "subst. (gramm. § 127,1,b) morticinum, cadaver (τὸ
    θνησιμαῖον)…".
12. **ደፈኖሙ (4 tokens: 1M 8:19; 1M 13:3 ×2; 1M 13:23, item 9's
    neighbouring verse) — "covered them" wearing the entry for
    ማዕበል "wave".** Its live gloss (route `dillmann_body`, target
    ማዕበል, entry n7146) is the text of **ማዕበል** (n7146: "subst.…
    fluctus, unda, undae, (inundatio, diluvium)") — and that entry's
    own citation contains our form: "ደፈኖሙ፡ ማዕበል፡ πόντος Ex.
    15,5" ("**the deep covered them**"). The form is **ደፈነ**
    (n8199: "I,1… operire, cooperire, obtegere, obruere
    (καλύπτειν): ጽልመት፡ ደፈና፡ ለምድር፡ Jes. 60,2") + the 3mpl suffix,
    and all four occurrences read "covered them": "ጽልመተ ሌሊት
    ደፈኖሙ — the darkness of night **covered them**" (1M 8:19); "እለ
    ደፈኖሙ ጽልመት ወጽላሎተ ሞተ — whom darkness and the shadow of
    death **covered**" and "እለ ደፈኖሙ ልቦሙ ሰብላንዮስ — whose hearts
    Sablanios **overwhelmed**" (1M 13:3); "ወለጸላእቶሙሰ ደፈኖሙ ውስተ
    ባሕር — and their enemies **he drowned** in the sea" (1M
    13:23). No wave stands in the form. Counter-gloss available:
    **"covered them" (n8199)**. Removed gloss begins: "(et
    ማዕብል፡), subst., m. et fem., coll. et Sing., Pl. ማዕበላት፡…
    fluctus, unda, undae…".
13. **ለርትዕ (1 token: 1M 13:25, item 9's neighbouring verse) —
    "righteousness" wearing the entry for ገፍትአ "to overturn".**
    Its live gloss (route `dillmann_body`, entry n8736) is the text
    of **ገፍትአ** (n8736: "quadril. I… vertere, invertere…
    pervertere") — and that entry's own citation contains our form:
    "እለ፡ ትገፈትእዋ፡ ለርትዕ፡ Mich. 3,9" ("who pervert
    **righteousness**"). The form is ለ + **ርትዕ** (n2203: "subst.…
    rectitudo… probitas, integritas… rectum, jus fasque", 34×
    canon): "አልቦ እምኔሆሙ ዘይፈቅዳ ለርትዕ — there is none among them
    who desires **righteousness**". No overturning stands in the
    form. Counter-gloss available: **"righteousness" (n2203)**.
    Removed gloss begins: "quadril. I [جَفَأَ et كَفَأَ vertit vel
    invertit vas et effudit…] vertere, invertere…".
14. **ይትኄረም (2 tokens: both at 2M 4:15, item 10's neighbouring
    verse) — "he observes" wearing the entry for ተቀረመ "to
    glean".** Its live gloss (route `kit_ruling_variant`, target
    ይትቄረም, entry n3302) is the text of **ተቀረመ** (n3302: "III,2
    frugum vel pomorum reliquias in agris colligere, spicas legere,
    racemari") — the provenance is a Kit variant ruling, named here
    plainly. Both occurrences stand in the one clause with their
    doublet partner: "ወኀርመተ አይሁድኒ ዘይትኄረሙ ውእቱኒ ይትኄረም — and
    the observance of the Jews, which they observe, he also
    **observes**", where the partner ዘይትኄረሙ wears the right
    entry, **ተሐረመ** (n623: "III,2 pass. et refl.: pass. interdici
    alicui, prohiberi a re… ከመ፡ ይዕቀቡ፡ ዘይትሔረሙ፡ Act." — the
    ሐረመ family's observance stem, n619/n620/n623). No gleaning
    stands in the clause. Counter-gloss available: **"he observes"
    (n623) — MEDIUM, top of band** (the same-verse partner wears
    the right entry and the clause fixes the sense; stated: the
    attachment being corrected is a Kit-ruling variant, and the
    exact string ይትኄረም is attested nowhere). Removed gloss
    begins: "III,2 frugum vel pomorum reliquias in agris
    colligere, spicas legere, racemari…".
15. **ዘአጥርየ (1 token: 2M 4:16, item 10's verse) — "which he
    acquired" wearing the entry for ሐጹር "enclosure".** Its live
    gloss (route `dillmann_body`, target ሐጹር, entry n992) is the
    text of **ሐጹር** (n992: "subst. locus circumseptus, septum") —
    the same wrong fold batch 41's flag 13 corrected for the
    spelling ዘአጠረየ. The form is ዘ + **አጥረየ** (n8825: "II,1
    acquirere, sibi comparare, opes, bona… ንዋይ፡ ዘአጥረየ፡ Job
    20,29"): "ወኵሎ ዘአጥርየ ይሁብ — and all **which he acquired**, he
    gives". No enclosure stands in the clause. Counter-gloss
    available: **"which he acquired" (n8825)**. Removed gloss
    begins: "subst. locus circumseptus, septum: ገብረ፡ ሎቱ፡ ሐጹረ፡
    ሎቱሂ…".
16. **ወዘበእንተ (4 tokens: 2M 4:17 ×2, item 10's neighbouring
    verse; 2M 11:15; 3M 1:10) — "and concerning" wearing the entry
    for ፃመወ "to restrain oneself".** Its live gloss (route
    `dillmann_body`, entry n12502) is the text of **ፃመወ** (n12502:
    "ḍāmawa v. restrain oneself, contain oneself") — whose long
    citation contains our form in our sense: "ወዘበእንተ፡ ኂሩት፡
    እትሐተት። — 'and **concerning** goodness I am interrogated'".
    The form is ወ + ዘ + **በእንተ** (n5742, the compound preposition
    "concerning, for the sake of", 85-token family in this layer),
    and all four occurrences read "and concerning / and for":
    "ወዘበእንተ ብፅዓት ወዘበእንተ ኃጢአት — and (offerings) **concerning**
    vows and **concerning** sin" (2M 4:17); "ወዘበእንተ ኃጢአት" (2M
    11:15); "ወዘበእንተ አንስት — and **concerning** women" (3M 1:10).
    No self-restraint stands in the form. Counter-gloss available:
    **"and concerning" (n5742)**. Removed gloss begins: "ḍāmawa v.
    restrain oneself, contain oneself, 'contenersi'…".
17. **ወተንሥኡ (5 tokens: 1M 3:1; 1M 14:13; 1M 28:31; 1M 28:34 and
    1M 28:37, item 11's neighbouring verses) — "and they arose"
    wearing the entry for ሎዛን "ladanum".** Its live gloss (route
    `dillmann_body`, entry n435) is the text of **ሎዛን** (n435:
    "subst. (لاذن) ledum, ladanum, resina pituitosa suaveolens") —
    a resin. The form is ወ + ተንሥኡ, the 3mpl t-stem perfect of
    **ነሥአ** (n4801: "I,1… suscipere, tollere, elevare", 108×
    canon), and all five occurrences read "and they arose": "እለ
    ሞቱ ወተንሥኡ በክድሜክሙ — who died and **arose** before you" (1M
    3:1); "ወተንሥኡ ይዝፍኑ — and they **arose** to dance" (1M 14:13);
    "ወተንሥኡ ከመ ያምዕዕዎ ለእግዚአብሔር — and they **arose** to anger
    God" (1M 28:31, 28:34, 28:37). No resin stands in any of the
    five clauses. Counter-gloss available: **"and they arose"
    (n4801)**. Removed gloss begins: "{ subst. (لاذن) ledum,
    ladanum, resina pituitosa suaveolens: ከርቤ፡ ወሚዓ፡ ወሎዛን…".
18. **ወበ (2 tokens: 1M 1:20; 1M 28:32, item 11's neighbouring
    verse) — "and with" wearing the entry for ቢትወደድ, a royal
    title.** Its live gloss (route `dillmann_body`, entry n12258)
    is the text of **ቢትወደድ** (n12258: "bitwaddad, ብሕት፡ ወደድ፡…
    subst. (title) a person appointed to act for a ruler in
    conducting military campaigns…"). Neither occurrence is that
    title: "ወዓአርገዎሙ በወርክ ወበ ብሩር — and he adorned them with
    gold **and with** silver" (1M 1:20, ወ + the preposition በ);
    and at 1M 28:32 ወበ is the split head of ወበከዩ "and they
    wept", its tail ከዩ standing next to it wearing its own
    lexeme's entry (adjacency note below). No royal deputy stands
    in either clause. Counter-gloss available: **"and with" —
    MEDIUM, top of band** (the form as it stands is ወ + በ in both
    occurrences; stated: at 28:32 the በ is the first radical of
    በከየ carried on the fragment, so the counter-gloss reads the
    fragment as it stands and its other half rides in the adjacency
    note). Removed gloss begins: "bitwaddad, ብሕት፡ ወደድ፡ bǝḥt
    waddad, ብሕትወደድ፡ bǝḥtwaddad…".
19. **ቤት (1 token: 1M 28:35, item 15's neighbouring verse) —
    "house" wearing the verb brief "to spend the night".** Its
    live gloss (route `segmentation`, no entry) is the brief "to
    spend the night" — the homograph verb ቤተ "pernoctare". The
    clause: "በላዕለ ማዕዘንተ ቤት — on the upper part of the **house**"
    — the noun **ቤት** (n4114: "subst.… domus, domicilium", the
    same entry batch 42's flag for the sibling form ቤተ "house of"
    rests on). No night-spending stands in the clause.
    Counter-gloss available: **"house" (n4114)**. Removed gloss:
    the whole "to spend the night" brief.
20. **አእምርኩ (1 token: 2M 14:29, item 2's neighbouring verse) —
    "I know" wearing the entry for ልዑል "exalted".** Its live
    gloss (route `kit_ruling_segmentation`, entry n414) is the text
    of ልዑል ("part. excelsus, altus, editus, sublimis"). **OVERLAP:
    this form is already flagged by batch 44** (counter-gloss "I
    know", n5446, same single token); listed here because 2M 14:29
    is in this batch's sweep — one correction, not two. Removed
    gloss begins: "part. excelsus, altus, editus, sublimis,
    superior, summus…".
21. **ማኅፀና (3 tokens: 2M 14:31 and parallels, item 2's
    neighbouring verse) — "her womb" wearing the entry for ጠልቀ
    "defiled".** Its live gloss (route `dillmann_body`, entry
    n8771) is the text of ጠልቀ ("I,1… contaminavit…"). **OVERLAP:
    this form is already flagged by batch 44** (counter-gloss "her
    womb", MEDIUM top, same three tokens); listed here because 2M
    14:31 is in this batch's sweep — one correction, not two.
    Removed gloss begins: "et ጠልቀ፡ I,1 [vicina sunt طَلَا illevit,
    inunxit…".
22. **ኢንፈድየኩ (1 token: 1M 4:16, item 4's neighbouring verse) —
    "we do not repay you" wearing the entry for ልቃሕ "loan".** Its
    live gloss (route `kit_ruling_segmentation`, entry n266) is the
    text of ልቃሕ ("subst.… mutuum, res mutuo data vel accepta").
    **OVERLAP: this form is already flagged by batch 43**
    (counter-gloss "we do not repay you", n10071, same single
    token; batch 43's flag names the Kit segmentation provenance);
    listed here because 1M 4:16 is in this batch's sweep — one
    correction, not two. Removed gloss begins: "subts., m. et fem.:
    mutuum, res mutuo data vel accepta…".

Adjacency notes (verse-mates and near forms, not flags):
**ከዩ** (1 token at 1M 28:32, glossed with the full entry text of
በከየ n4035 — item flag 18's split tail: the lexeme is its own, so
under the batch-41 grain convention the lexicon-dump display is not
flagged; the pair ወበ + ከዩ rejoins as ወበከዩ "and they wept");
**እከዮን** (1 token at 1M 11:1, gloss NULL — item 14's same-verse
doublet partner, itself awaiting the walk); **በእከዮሙ** (7 tokens,
gloss NULL — the prefixed spelling twin standing at 1M 28:34 beside
item 13); **አድኀኖሙ / ወአድኃኖሙ** (1M 28:32–37, gloss NULL — the
"he saved them" family of the batch-41 open-questions round, in
items 13's and 15's verses; untouched here); **ወአኅደሮሙ** (1M 27:5,
gloss NULL — item 9's plural-suffixed twin); **ምሮትከ** (1M 4:17,
Kit-ruled "your bitterness", batch 25 — the standing ruling that
blocks item 12's rejoin, see its section); **ረዓይታዊ / ለረዓይታዊ**
(1M 28:36, glossed from ረዐይታዊ n2325 "giganteus, gigas" — NOT
flagged: Dillmann's entry itself attests that sense for this book
("Macc. f. 3; Macc. f. 7"), and the "shepherd" reading the context
suggests is context-only inference, which the grading discipline
refuses to bank against a lexicon attestation; noted for awareness
only).

**Open questions, not flags.** (a) **ወኀበ** (7 tokens: 1M 1:5;
1M 12:44; 1M 13:26; 2M 9:11; 2M 11:22, item 7's neighbouring verse;
2M 16:12; 3M 9:5): the form wears the entry for ወሀበ "to give"
(n6398, route `fold_dillmann`), but the occurrences split — at 2M
11:22 ("ወኀበ ይሰምዕ ጸሎቶሙ — **where** he hears their prayers", in
the five-verse ኀበ series of 2M 11:21–24) and 2M 16:12 ("ወኀበ አልቦ
ሣህል ወምህረት — and **where** there is no pity or mercy", in that
verse's own ኀበ series) the form is plainly ወ + ኀበ "and where",
while at 1M 1:5, 1M 12:44, 1M 13:26 and 2M 9:11 the clause admits
either "and where" or "and he gave" and this pass could not
separate them. A form-level correction would falsify whichever
occurrences genuinely read the other way, so no counter-gloss is
proposed; named as a homograph fork for a future case-by-case
ruling. (b) **መርሆሙ** (1 token: 1M 13:23, item 9's neighbouring
verse): "ይቤ እግዚአብሔር ባሕቲቱ መርሆሙ — God said: he alone is their
…" — its live gloss (route `dillmann_body`, target መዐርዒር, entry
n1503) is the text of **መዐርዒር** "honey-sweet", which cannot be
the sense; the clause wants "their guide/leader", but no Dillmann
headword or body hit for መሪሕ or any stem of this form was located
in this pass (canon 0×), so no counter-gloss can be verified —
named as an open question, not a flag. (c) **ሄጰ** (1 token: 1M
28:36, item 15's verse): "እስመ ሄጰ ርእሰ ለረዓይታዊ አኬሜሌክ — for …
the chief of the shepherds, Akemelek, who came…" — its live gloss
(route `dillmann_headword`, entry n97) is the text of **ሄጰ** the
verb "to hurl a javelin whizzing" (its verbal noun ሂጰት n99
"emissio teli"), which has no verb construction to govern in this
clause; the tail dossier's translation of the verse reads the word
as the presentative "behold", but no lexicon attestation for that
sense under this spelling was located in this pass (canon 0×), so
no counter-gloss is proposed — named as an open question, not a
flag. Neither (b) nor (c) is settled by any ruling in this batch,
and a future ruling on either would replace that live gloss.

---

## Items 1–15 — the fifteen forms

**Adoption note.** Items marked SETTLED are already glossed in the
live layer; for each, the live gloss was compared against the tail
batch-15 dossier and found identical to its recommendation, and the
tail grade is carried as the item's grade. Items marked HOLD are the
tail dossier's UNRESOLVED verdicts, adopted: the missing evidence is
stated exactly, and nothing is guessed. No item in this batch needs
a new ruling to settle it — the eleven are done, and the four holds
stand open on the evidence stated.

## 1. አረሲስ — 1M 3:21 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 15, provenance `batch_015.jsonl`.

The verse: the martyrs, after the prefect (መምዕላይ) orders their
wounds reopened, say "በል አረሲስ በአምጣነ ታበዝኅ ኰንኖተነ ይበዝኅ ዕሤትነ —
Say, O **Aresis**: in proportion as you multiply our torment, our
reward multiplies". The form stands in direct address after the
imperative በል "say!", consistent with an otherwise unidentified
proper name (the addressed persecuting official). Attested: the
form stands in the TEI (LIT1819Maccab.xml) with the grid's spelling.
Inferred: a proper name, from the address frame alone. Unknown —
and missing exactly: any Dillmann headword or name entry for
አረሲስ (none located), and both bulk-run one-edit targets (አርሲስ,
አብሲስ) are themselves unattested, so the one-edit route fails
uniqueness and attestation together. No stem parse is provable. A
proper-name identification from context alone is not bankable under
the grading discipline. **The missing evidence is a lexicon or
witness attestation of the name.** Leslau was not located for this
form in the tail pass and remains the unchecked avenue.

## 2. አርወያ — 2M 14:30 (1 token) — SETTLED (tail-adopted)

**Live gloss: "it waters, it saturates (the earth)"** (route
`kit_ruling`) — identical to the tail batch-15 recommendation,
**MEDIUM**. Tail batch 15, provenance `batch_015.jsonl`.

The tail dossier: stem attested — **አርወየ** (n2288: "II,1…
to give drink, saturate, water", causative of ረወየ n2287, with the
land-watering use at Hez. 32:5). The residue form differs from the
headword only in the final letter (አ for የ), but the bulk run
records seven one-edit targets, so the one-edit route is not unique
and form identity rests partly on context — capped at MEDIUM.
Context 2M 14:30 is decisive for sense: "ሶበ አርወያ ለምድር ዝናመ —
when the rain **waters the earth**", in a chain of nature similes.
No disagreement with the lexicon evidence was found in this pass;
the live row stands as applied. No action.

## 3. አስተሐወዙ — 2M 4:24 (1 token) — SETTLED (tail-adopted)

**Live gloss: "they took delight (in it), they deemed it
pleasing"** (route `pace_high`) — identical to the tail batch-15
recommendation, **HIGH**. Tail batch 15, provenance
`batch_015.jsonl`.

The tail dossier: lexicon attestation for the stem itself —
**አስተሐወዘ** (nn881/882: "IV,1 sibi delicias afferre, delectari
re" and "IV,2 rem gratam, suavem, jucundam esse dicere vel
censere"; root ሐወዘ nn877/878 "to please, delight"). Form =
attested headword + the regular 3pl perfect suffix. The rival
one-edit target አስተሐወጸ (root ሐወጸ "to watch", n890) is spelled
with ጸ and does not match the form's ዙ; the form's own spelling
selects ሐወዘ. Context 2M 4:24: the Moabite chiefs አስተሐወዙ ከመ
ይእምኑ — "took delight (in his righteous way) so as to believe".
No disagreement found; no action.

## 4. አስተርአይናከ — 1M 4:17 (1 token) — SETTLED (tail-adopted)

**Live gloss: "we have shown ourselves to you"** (route
`pace_high`) — identical to the tail batch-15 recommendation,
**HIGH**. Tail batch 15, provenance `batch_015.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis —
**አስተርአየ** (n2243: "IV,1 facere ut ipse videatur, se
conspiciendum praebere, apparere"). Form = stem አስተርአይ (final-
vowel spelling variant of the headword) + the 1pl perfect subject
suffix -ና + the 2ms object suffix -ከ. Context 1M 4:17: the
martyrs, presumed dead, address the king — "አስተርአይናከ ከመ ሕያዋን
ንሕነ — **we have shown ourselves to you** that we are alive", with
the explicit subject pronoun ንሕነ following. The bulk-run rival
candidates are rival suffix spellings, not rival stems. No
disagreement found; no action. (Its verse-mate አእ is item 12.)

## 5. አስይፍ — 1M 4:27 (1 token) — SETTLED (tail-adopted)

**Live gloss: "swords"** (route `kit_ruling`) — identical to the
tail batch-15 recommendation, **MEDIUM**. Tail batch 15,
provenance `batch_015.jsonl`.

The tail dossier: lexicon-attested plural stem, spelling variant —
**ሰይፍ** (n3026: "subst. gladius, ensis") gives the plurals in its
own entry: "Pl. አስያፍ (Mich. 4,3; Hagg. 2,22) et plerumque
አስይፍት" — our form is that plural written without the final -t.
Verse 1M 4:27, of the persecuting king: "እስመ ምሉሐን አስይፍ ቲሆሙ ለ
— because drawn **swords** are theirs", where ምሉሐን is glossed in
the live layer by Kit ruling as "drawn (unsheathed)", requiring
the plural noun as its subject. Capped at MEDIUM: the bulk-run
one-edit targets are three and non-unique. No disagreement found;
no action.

## 6. አቤሐሰ — 1M 23:3 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 15, provenance `batch_015.jsonl`.

The verse: "ወሖሩ በፍኖተ ቃየን ወአኮ በፍኖተ አቤል የዋህ እስመ አቤሐሰ የዋህ
ከመ በግዕ… — they went in the way of Cain and not in the way of
Abel the meek, because **አቤሐሰ** the meek, like a lamb…". The form
occupies the slot where the parallel first clause has the name
አቤል (Abel, glossed in the live layer as a Dillmann headword,
n10786), suggesting a corrupt or expanded spelling of the name.
Attested: the form stands in the TEI (LIT1819Maccab.xml) with the
grid's spelling. Inferred: the Abel identification, from the
parallel slot alone. Unknown — and missing exactly: any Dillmann
attestation for አቤሐሰ or for a stem ብሐሰ/አብሐሰ (none located), and
the bulk-run one-edit targets (አልሐሰ, አርሐሰ, አውሐሰ, አፅሐሰ) are four,
non-unique, and none of them is አቤል, so no unique-variant HIGH
fires and no segmentation survived scrutiny. A proper-name
identification from context alone is not bankable. **The missing
evidence is a witness reading or a lexicon attestation of the
form.** Leslau remains the unchecked avenue.

## 7. አኀበ — 2M 11:23 (1 token) — SETTLED (tail-adopted)

**Live gloss: "where"** (route `kit_ruling`, recorded target ኀበ) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: same-passage series doublet + segmentation
analysis — **ኀበ** is Dillmann n4532 (praep. "ad, apud, juxta") and
n4534 (adv. relativum "ubi, quo" — where, whither); the live
layer's segmentation record gives the unique parse አ + ኀበ
(prosthetic አ- + ኀበ). The verse is a single clause, "አኀበ ይሠራዕ ሕጉ
ለእግዚአብሔር ቅዱስ እስራኤል — **where** the law of the holy God of
Israel is ordained", standing in a five-verse series built on this
word (በኀበ ሐነጸ ሰሎሞን 11:21; በኀበ ያስተርኢ and ወኀበ ይሰምዕ ጸሎቶሙ
11:22; ወበኀበ ይትገበር 11:24). Capped at MEDIUM: the bulk-run
one-edit targets are thirty-two and non-unique. This is the batch's
one class-record hit (chainsB[333], target ኀበ) — already settled,
so no cascade arises. No disagreement found; no action. (Its
series-mate ወኀበ is open question (a) above: a different form,
whose occurrences split.)

## 8. አኀዜ — 1M 17:5 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 15, provenance `batch_015.jsonl`.

The verse: "…ወዘንተ ትምህርተ ያመጽእ ሎሙ ዝውእቱ ፀሮሙ ሰብላንዮስ ከመ
ያእትቶሙ እምፍኖተ እግዚአብሔር አኀዜ ኵሉ ዓለም — and this teaching their
enemy Sablanios brings them, so that he may turn them from the
ways of God, **አኀዜ** all the world". Attested: the form stands in
the TEI (LIT1819Maccab.xml) with the grid's spelling. Unknown —
and missing exactly: any Dillmann headword or body attestation for
a stem or form አኀዜ (none located); a connection to **አኀዘ**
(n5693: "I,1 prehendere, comprehendere") gives no proven
segmentation or suffix analysis for the final -ዜ, and the
bulk-run one-edit targets are thirteen and non-unique (አኀለ,
አኀሊ, አኀዘ, አኀዞ, አኃዜ, አእዜ…), so Route F cannot fire. A sense
inferred from the clause alone is exactly the context-only
inference the grading discipline refuses to bank (the "plunder"
rule). **The missing evidence is an attestation of the form or a
proven parse of its final letter.** Leslau remains the unchecked
avenue.

## 9. አኅለፎ — 1M 13:24 (1 token) — SETTLED (tail-adopted)

**Live gloss: "he brought (Israel) through"** (route `pace_high`)
— identical to the tail batch-15 recommendation, **HIGH**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: lexicon attestation of the suffixed causative
shape + unambiguous stem — root **ኀለፈ** (n4433: "I,1 transire,
praeterire"); its causative **አኅለፈ** (n4434: "II,1 transire
facere i.e. trajicere, traducere, transmittere") itself cites the
identically suffixed form for this very scene: "አኅለፎሙ
(ለእስራኤል) እንተ ማእከለ ባሕር, Did. 33". Our form = causative perfect
+ the 3ms/collective object suffix -o. Verse 1M 13:24: "ወለእስራኤል
አኅለፎ በእግር እንተ ማዕከለ ባሕር — and Israel **he brought through**
on foot through the midst of the sea", with the fronted object
ለእስራኤል and the parallel suffixed ወአብጽሖሙ in the same verse.
No disagreement found; no action.

## 10. አኅደሮ — 1M 27:4 (1 token) — SETTLED (tail-adopted)

**Live gloss: "he settled it"** (route `pace_high`) — identical to
the tail batch-15 recommendation, **HIGH**. Tail batch 15,
provenance `batch_015.jsonl`.

The tail dossier: unambiguous stem + proven affix, with the exact
suffixed shape attested in the lexicon — **አኅደረ** (n4657: "II,1
considere facere; habitare facere, domicilium vel sedem
constituere") itself cites the identically suffixed form
ወአኅድሮ at Isa. 58:7. Our form = አኅደረ + the 3ms object suffix.
Verse 1M 27:4, the creation account: "ወለታሕይ ማይ አኅደሮ መትሕተ
ምዕማቀ ባሕር — and the lower water **he settled** beneath the
depths of the sea"; the next verse continues with the
plural-suffixed twin አኅደሮሙ (gloss NULL, adjacency note above).
No disagreement found; no action.

## 11. አንጺሮ — 2M 4:16 (1 token) — SETTLED (tail-adopted)

**Live gloss: "facing (toward)"** (route `kit_ruling`) — identical
to the tail batch-15 recommendation, **MEDIUM**. Tail batch 15,
provenance `batch_015.jsonl`.

The tail dossier: stem attested, exact form unattested —
**አንጸረ** (n5282: "II,1 oculos vel faciem convertere", with
"አንጸሩ መንገለ ሶዶም Gen. 18:16 — they looked toward Sodom").
Verse 2M 4:16, in the catalogue of Jewish observances: "ከማሁ
ይሠውዕ አንጺሮ መንገለ ገጸ ለኢየሩሳሌም — so he offers, **facing
(toward)** the face of Jerusalem" — the same መንገለ collocation as
the Gen. 18:16 attestation. Capped at MEDIUM: the form አንጺሮ
itself (verbal-noun vocalisation + final -o) is attested nowhere,
and the function of the final -o is not uniquely determined. No
disagreement found; no action.

## 12. አእ — 1M 4:17 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 15, provenance `batch_015.jsonl`.

The verse, the martyrs' speech (the same verse as item 4): "ወባሕቱ
አስተርአይናከ ከመ ሕያዋን ንሕነ በእንተ ኡረተ ልብከ ወሕፀፀ አእ ምሮትከ — but we
have appeared to you as living men, because of the … of your
heart and the diminishing of **አእ**, your bitterness (ምሮትከ)".
Attested: the token stands in the corpus at this verse; the bulk
run itself flags the form "(fragment?)" with only a coincidental
engine match. The one available analysis — that አእ is the first
half of a split አእምሮትከ "your knowledge" (**አእምሮ/አእምሮት**
"knowledge", n5454) — **cannot be adopted**: the following token
ምሮትከ was ruled by Kit as a standalone word, "your bitterness"
(batch 25, 2026-12-15, target ምረትከ), so rejoining would
contradict a standing ruling. Unknown — and missing exactly: any
Dillmann headword or Leslau entry attesting a standalone word አእ
(none located), and no second manuscript witness was checked for
the phrase. **The missing evidence is a witness reading the
phrase joined, or a lexicon attestation of standalone አእ.** A
fragment with no attestation and a blocked rejoin stays
unresolved; nothing guessed.

## 13. አከዮሙ — 1M 28:33 (1 token) — SETTLED (tail-adopted)

**Live gloss: "their wickedness"** (route `pace_high`) — identical
to the tail batch-15 recommendation, **HIGH**. Tail batch 15,
provenance `batch_015.jsonl`.

The tail dossier: lexicon attestation for the suffixed form itself
+ proven spelling variant — **እከይ** (n5809: "subst. malitia,
pravitas, improbitas") cites the exact suffixed form እከዮሙ =
"their wickedness" (Ps. 7:10; Jer. 1:16; Gen. 6:5; Ex. 32:12;
Matth. 22:18). Our form differs only in the initial vowel letter
(አ for እ), a variant proven inside this corpus by the same-verse
doublet አከዮን/እከዮን at 1M 11:1 (item 14's verse). Verse 1M 28:33:
"ረስዕዎ ወአምዕዕዎ ለእግዚአብሔር በእንተ አከዮሙ ዘቀዳሜ — they forgot and
angered God because of **their former wickedness**"; the next
verse repeats the phrase with the እ-spelling as በእከዮሙ (gloss
NULL, adjacency note above). No disagreement found; no action.

## 14. አከዮን — 1M 11:1 (1 token) — SETTLED (tail-adopted)

**Live gloss: "their wickedness"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: stem attested, suffix not proven — **እከይ**
(n5809, as item 13). The verse contains BOTH spellings: "ፈደዮን
እግዚአብሔር በከመ እከዮን ወበከመ ግብረ እደዊሆን ይበክያ ጢሮስ ወሲዶና… በእንተ
አከዮን ወጣዖቶን — God redeemed them according to እከዮን and
according to the work of their hands; Tyre and Sidon weep…
because of **አከዮን** and the idols they made in their youth". The
አ~እ initial doublet inside one verse proves አከዮን = እከዮን, and
the parallel ግብረ እደዊሆን ("work of THEIR hands") fixes the
possessive sense. Capped at MEDIUM: the -ኦን possessive analysis
is not a proven standard suffix shape, and the doublet target
እከዮን is itself gloss-NULL in the layer (adjacency note above),
so neither the doublet rule nor stem+proven-affix HIGH fires
cleanly. No disagreement found; no action.

## 15. አኬሜሌክ — 1M 28:36 (1 token) — SETTLED (tail-adopted)

**Live gloss: "(name of a shepherd chief:) Akemelek"** (route
`kit_ruling`) — identical to the tail batch-15 recommendation,
**LOW**. Tail batch 15, provenance `batch_015.jsonl`. The tail
dossier stands, and the coordination check confirms the item is
already glossed live with that dossier's gloss.

The tail dossier: context only, capped at LOW — the verse presents
the form as a proper name: "እስመ ሄጰ ርእሰ ለረዓይታዊ አኬሜሌክ ዘመጽአ
ከመ ይፅባዕ ብሔረ ይሁዳ — for behold, the head of the shepherds,
**Akemelek**, who came to make war on the land of Judah", and the
narrative continues that when this shepherd died his troops were
scattered and fled. No Dillmann attestation for the name was
located, and the bulk-run one-edit targets are four and non-unique
(አሊሜሌክ, አቢሜሌክ, አቤሜሌክ, አኪሜሌክ): the biblical name Abimelech
(አቢሜሌክ) is among them but is not uniquely determined, so it is
not asserted. A proper-name transcription from context alone,
with no lexicon attestation and no unique variant target, stays
LOW (the tail dossier's own grade; the same grade as ጥልምያኮስ in
tail batch 1). No disagreement found; no action. (Its verse-mate
ሄጰ is open question (c) above.)

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / state |
|---|---|---|---|---|
| 1 | አረሲስ | 1M 3:21 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no lexicon or name attestation; both one-edit targets unattested; the address frame suggests an unidentified proper name — missing evidence: any attestation of the name) |
| 2 | አርወያ | 2M 14:30 | "it waters, it saturates (the earth)" | SETTLED — tail-adopted MEDIUM (አርወየ n2288; final-letter variant; seven non-unique one-edit targets) |
| 3 | አስተሐወዙ | 2M 4:24 | "they took delight (in it), they deemed it pleasing" | SETTLED — tail-adopted HIGH (አስተሐወዘ nn881/882 attested stem + regular 3pl suffix; the ጸ-rival does not match the spelling) |
| 4 | አስተርአይናከ | 1M 4:17 | "we have shown ourselves to you" | SETTLED — tail-adopted HIGH (አስተርአየ n2243 + proven 1pl subject and 2ms object suffixes) |
| 5 | አስይፍ | 1M 4:27 | "swords" | SETTLED — tail-adopted MEDIUM (ሰይፍ n3026 presents the plural አስይፍት; ours lacks the final -t; ruled neighbour ምሉሐን "drawn" requires the plural) |
| 6 | አቤሐሰ | 1M 23:3 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no attestation for the form or any stem; the parallel slot suggests a corrupt spelling of አቤል but no target is unique — missing evidence: a witness reading or lexicon attestation) |
| 7 | አኀበ | 2M 11:23 | "where" | SETTLED — tail-adopted MEDIUM (ኀበ n4532/n4534; unique segmentation parse አ + ኀበ; five-verse series in 2M 11:21–24) |
| 8 | አኀዜ | 1M 17:5 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no attestation; አኀዘ n5693 gives no proven parse of the final -ዜ; thirteen non-unique one-edit targets — missing evidence: an attestation or a proven parse) |
| 9 | አኅለፎ | 1M 13:24 | "he brought (Israel) through" | SETTLED — tail-adopted HIGH (አኅለፈ n4434 cites the suffixed form for this very scene, Did. 33) |
| 10 | አኅደሮ | 1M 27:4 | "he settled it" | SETTLED — tail-adopted HIGH (አኅደረ n4657 cites ወአኅድሮ, Isa. 58:7; proven 3ms suffix) |
| 11 | አንጺሮ | 2M 4:16 | "facing (toward)" | SETTLED — tail-adopted MEDIUM (አንጸረ n5282; the መንገለ collocation of Gen. 18:16; the final -o's function not uniquely determined) |
| 12 | አእ | 1M 4:17 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no standalone attestation; the split-rejoin to አእምሮትከ is blocked by Kit's batch-25 ruling on ምሮትከ — missing evidence: a witness reading the phrase joined, or a lexicon attestation) |
| 13 | አከዮሙ | 1M 28:33 | "their wickedness" | SETTLED — tail-adopted HIGH (እከይ n5809 cites እከዮሙ itself; the አ~እ variant proven by the 1M 11:1 doublet) |
| 14 | አከዮን | 1M 11:1 | "their wickedness" | SETTLED — tail-adopted MEDIUM (እከይ n5809; same-verse doublet እከዮን, itself unglossed; the -ኦን possessive not a proven suffix shape) |
| 15 | አኬሜሌክ | 1M 28:36 | "(name of a shepherd chief:) Akemelek" | SETTLED — tail-adopted LOW (context only: a proper name in the verse; no lexicon attestation; the Abimelech target not uniquely determined and not asserted) |

The walk took no skip — indices 285–299 are the batch, in order —
but the coordination check found the batch's work already done by
the tail: **eleven of the fifteen are settled** (five HIGH, five
MEDIUM, one LOW — items 2, 3, 4, 5, 7, 9, 10, 11, 13,
14, 15), each live gloss identical to its tail batch-15
recommendation, and **four are holds** (items 1, 6, 8, 12) whose
tail UNRESOLVED verdicts are adopted with the missing evidence
stated. Landing-base arithmetic (verified live above): ruling this
batch as recommended changes **no totals** — the eleven settled
forms are already inside the current base, the four holds stay
null, and no recorded chain target is glossed by this batch, so no
cascade is expected. The base stands at **4,889 forms / 13,801
tokens** before and after. The live-error flags at the head of
this file — ይሰቅልዎሙ (1 token), ኢይበልዑ (1), ይፈጽምዎሙ (1),
አዕፅምቲሆሙ (4, overlap batch 42), ትወልዶሙ (2), ይዕቀቦ (1), ጽድቁ (3),
ወኂሩቱ (1), እምቀቲል (1), ወቀቲለ (1), ወብትክ (4), ደፈኖሙ (4), ለርትዕ (1),
ይትኄረም (2), ዘአጥርየ (1), ወዘበእንተ (4), ወተንሥኡ (5), ወበ (2), ቤት (1),
አእምርኩ (1, overlap batch 44), ማኅፀና (3, overlap batch 44),
ኢንፈድየኩ (1, overlap batch 43); **twenty-two flags, 45 tokens in
all** — are replacement-only and change no totals. Twelve of the
eighteen new flag counter-glosses carry HIGH-grade evidence
(ኢይበልዑ n3794, ይፈጽምዎሙ n10120, ይዕቀቦ n7105, ጽድቁ n9563, ወኂሩቱ
n4637, ወቀቲለ n3450, ደፈኖሙ n8199, ለርትዕ n2203, ዘአጥርየ n8825,
ወዘበእንተ n5742, ወተንሥኡ n4801, ቤት n4114 — each form stands in the
wrong entry's own citation, is presented in the right entry, or is
the right entry's headword in a proven affix form); ይሰቅልዎሙ
(n2642 cluster), ትወልዶሙ (n6430), እምቀቲል (n3450), ይትኄረም (n623)
and ወበ are graded MEDIUM, top of band, and ወብትክ (n3994 family)
MEDIUM, and they are labeled as such in their entries. The cascade check found no candidate, and
the ይሰግዱ chain stands rejected and untouched. Open questions
ride with the batch for Kit's awareness, none of them settled by
any ruling here: ወኀበ (the give/where fork, seven occurrences
split), መርሆሙ (wrong gloss certain, counter unverified) and ሄጰ
(wrong gloss certain, counter context-only) — stated above the
items, with the adjacency notes (ከዩ, እከዮን, በእከዮሙ, አድኀኖሙ /
ወአድኃኖሙ, ወአኅደሮሙ, ምሮትከ, ረዓይታዊ).

---
RULED by Kit 2026-12-19 01:23 PT: "Proceed with batch 49 as recommended and correct the flagged errors" — the batch settles no new rows (11 forms already settled live per tail batch 15, 4 holds stay open); its 22 flagged-error corrections approved. Overlaps noted (አዕፅምቲሆሙ b42, አእምርኩ b44, ማኅፀና b44, ኢንፈድየኩ b43 — one correction each). Apply is combined with batches 42-48 into one transaction (Kit's larger-batch ruling, 2026-12-19).
