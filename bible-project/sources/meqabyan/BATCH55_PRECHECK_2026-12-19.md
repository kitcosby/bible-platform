# Batch 55 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 54, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 55 is indices 375–389 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **The two ends have met on this stretch too**: the tail
pace job's batch 14 (closed and applied 2026-12-18) already
dossiers fourteen of the fifteen forms, and the fifteenth
(ኵነኒሁ) was already settled before the tail lane reached it
(`settled_skips.jsonl`, 2026-12-18). The coordination check in this
pass — live layer read-only (`bible_v2.db`, `mode=ro`) plus the tail
store on Lampy (`/home/mcpgw/projects/meqabyan-study/residue_batches/
batch_014.jsonl`) — found **twelve of the fifteen already glossed
live, in every case with exactly the tail batch-14 recommendation**,
and the remaining three (ክሠት, ወለብአሰ, ወሉተሰ) graded UNRESOLVED by
the tail dossier and still gloss-NULL live. Per the coordination
instruction, the tail recommendations and grades are **adopted** for
the fourteen dossiered forms — cited as provenance, not re-derived —
and no disagreement with the lexicon evidence visible in this pass
was found for any of them. ኵነኒሁ's provenance is different and is
stated on its item: it settled by segmentation before the tail lane
arrived, so no tail grade exists for it. Live glossed totals
verified in this pass, read 2026-12-19: **4,958 forms / 13,878
tokens** (null-gloss residue 4,318 forms / 8,416 tokens of 9,276
forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass). This dossier is held
outside the bible-project tree until presented, per the batch-38
precedent.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. The hits are ካልየ
(R2[263][0]; chainsB[389] form, target ካል) and ዓመታት (R2[506][0];
chainsB[554] form) — both already settled — and **no cascade is
expected**: this batch settles nothing new, and a scan of every
recorded-chain form against the live layer found no gloss-NULL form
whose recorded target is any of the fifteen. The ይሰግዱ chain was
re-checked: it still stands gloss-NULL (route `segmentation`,
recorded target ሰግዱ, at 1M 19:7), its standing rejection on
person-marking unchanged, and nothing in this batch touches it.
None of the fifteen is on the standing-hold list (ለሌሎሙ, ለታልየ,
ሉብኦ, ሙኮኑ, ሰበዎተ, ስዕዎ, ፈንዎቶሙ, በጎድ). No item in this batch is a
split/compound form requiring Kit's compound ruling (2026-12-19);
the one transcription anomaly, the digit inside ወ2ዓመታት, is handled
on its item.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Every recommendation adopted or proposed in this
dossier is a single rendering (ኵነነ's settled gloss "he judged,
condemned" is the tail's comma pair, carried as applied).

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail store dossiers (`batch_014.jsonl` and
`batch_014_summary.md` on Lampy — the provenance for fourteen
items; `settled_skips.jsonl` for ኵነኒሁ); Dillmann via
`tables/dillmann/dillmann_entries.csv` (entry numbers cited and
verified against the CSV headwords in this pass) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); canon
counts from `canon_forms.json` (`forms` subdict). All fifteen exact
forms are canon 0× (verified in this pass). The Wikisource
community draft (CC BY-SA 4.0, via Amharic) was checked for the two
in-range holds (1M 2:23 and 1M 6:24 — the 1M draft covers chapters
1–7 only): at 2:23 the draft's unit renders the clause loosely ("and
there be none hidden from Thee. And he who took refuge is revealed
alongside Thee") with no separable rendering of ክሠት, and at 6:24
the draft unit renders the verse's tail ("a demon who will strangle
and cast him") with no separable rendering of ወሉተሰ, so **no draft
corroboration** is claimed for any item in this batch. Leslau was
not needed for the adopted items; for the three holds it remains
the unchecked avenue, as the tail dossiers state.

The batch's shape: the front walk has converged with the tail —
twelve settled forms whose tail dossiers stand, three holds the
tail also could not resolve, and the batch's new content is its
flag haul: **fifteen wrong live glosses, 35 tokens** — headlined by
ወትዕግልት "and fraud" (15 tokens) wearing the entry for its
list-neighbour ጺእ "filth", ይሡዑ "they sacrifice" (4 tokens) wearing
a noun entry for "exhortation", and ወሰገዱ "and they worshipped"
(3 tokens) wearing the entry for እሳት "fire". No flag in this batch
duplicates a flag already filed by batches 42–49 (the one form a
batch-44 dossier also touches, ወሥሉጥ, appears there only inside a
verse quotation, not as a flag).

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Fifteen flags, 35 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all fifteen carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 1, 6), wrong-entry
attachments on segmentation/fold/headword briefs (flags 2, 3, 4, 5,
7, 8, 9, 10, 11, 13, 14, 15), and a wrong-homograph brief (flag 12).

1. **ዘተዓደወ (1 token: 1M 30:1, item 1's verse) — "who
   transgressed" wearing the entry for ገራድ, a governor's title.**
   Its live gloss (route `dillmann_body`, target ገራድ, entry
   n12510) is the text of **ገራድ** (n12510: "garād… subst. title
   given to a governor of some particular areas") — and that
   entry's own citation contains our form in our sense: "ወዘተዓደወ፡
   ዘንተ፡ እመሂ፡ ባሕረ፡ ነጋሢ… — 'Chi l'ha trasgredito, sia il bāḥra
   nagāsi sia il garāda Ṣamʾa…'" ("whoever has transgressed this,
   be he a bahr nagash or a garad of Ṣamʾa…"). The form is ዘ +
   **ተዐደወ** (n7328: "III,1 transire, transgredi…"), in the clause
   "በእንተ ዘተዓደወ ካልየ — because of (him) **who transgressed** my
   word". No governorship stands in the form. Counter-gloss
   available: **"who transgressed" (ተዐደወ, n7328) — HIGH** (the
   worn entry's own citation attests the form in this sense).
   Removed gloss begins: "garād, ገራጃ፡ garāǧā subst. title given to
   a gouvernor of some particular areas…".
2. **ወሰትዩ (1 token: 1M 14:13, item 6's neighbouring verse) —
   "and they drank" wearing the entry for ድኵም "tender, weary".**
   Its live gloss (route `segmentation`, target ሰትዩ, entry n8100)
   is the text of **ድኵም** (n8100: "part. (passim ድኵም፡) tener,
   mollis… lassus, fessus, languidus…") — whose citation reached
   our form in a banquet context of its own ("ፈድፋደ፡ ሰትዩ፡ Judith
   13,1"). The form is ወ + ሰትዩ, the 3pl perfect of **ሰትየ**
   (n2762: "I,1… bibere"; its entry cites the very collocation
   "በሊዕ፡ ወሰትይ፡ Ruth 3,3"), and its one corpus occurrence is the
   golden-calf feast: "ወበልዑ ወሰትዩ ወፀግቡ — and they ate **and
   drank** and were filled". No weariness stands in the form.
   Counter-gloss available: **"and they drank" (ሰትየ, n2762) —
   MEDIUM, top of band** (the stem is a headword and the
   eat/drink/filled chain fixes the sense; capped because the
   string ሰትዩ is also cited inside the worn entry in a
   wine-weariness sense at Judith 13:1). Removed gloss begins:
   "part. (passim ድኵም፡) tener, mollis: ድኩማን፡ ደቂቅ፡ ἁπαλώτερα Gen.
   33,13…".
3. **ዘአውፃዕከ (1 token: 1M 14:14, item 6's verse) — "who brought
   you out" wearing the brief for a divorced woman.** Its live
   gloss (route `fold_canon`, target ዘአውፃእከ, entry n6874) is the
   brief "adj. fem. expulsa i.e. divortio dimissa, Lev. 21,14" —
   the entry for the divorced woman (አውፃእት). The form is ዘ +
   አውፃዕከ, the causative of **ወፅአ** (n6870: "I,1… exire,
   egredi"; II,1 አውፅአ "to bring out") + the 2ms suffix: "ሕዝብከ
   ዘአውፃዕከ እምድኅረ ግብፅ — your people **whom you brought out** from
   the land of Egypt". No divorced woman stands in the form.
   Counter-gloss available: **"who brought you out" (አውፅአ, n6870)
   — HIGH** (unambiguous causative stem + proven suffix; the
   clause fixes the sense). Removed gloss: the whole "adj. fem.
   expulsa i.e. divortio dimissa, Lev. 21,14" brief.
4. **ወሰገዱ (3 tokens: 1M 3:3; 1M 14:12; 1M 14:14, item 6's verse)
   — "and they worshipped" wearing the entry for እሳት "fire".**
   Its live gloss (route `segmentation`, target ሰገዱ, entry
   n5566) is the text of **እሳት** (n5566: "subst.… [אֵשׁ] ignis:
   Gen. 22,6; Gen. 22,7…") — the fire entry, attached to the
   homograph-shaped target. The form is ወ + the 3pl perfect of
   **ሰገደ** (n3070: "I,1… se prosternere vel procumbere coram
   aliquo… adorare"), and all three occurrences read the same:
   "ጸለዩ ወአዕኰቱ ወሰገዱ ለእግዚአብሔር — they prayed and gave thanks
   **and worshipped** God" (1M 3:3); "ወሰገዱ ወይቤሉ ነዋ አማልክቲነ —
   **and they bowed down** and said: behold our gods" (1M 14:12);
   "ወሰገዱ ለፍልፎ — **and they worshipped** an idol" (1M 14:14). No
   fire stands in any of the three clauses. Counter-gloss
   available: **"and they worshipped" (ሰገደ, n3070) — HIGH**
   (headword stem + regular 3pl perfect; every clause fixes the
   sense). Removed gloss begins: "subst., m. et fem. [אֵשׁ,
   אֶשָּׁא…] ignis: Gen. 22,6; Gen. 22,7; Num. 21,28…".
5. **ወግብሩ (1 token: 1M 14:14, item 6's verse) — "and they made"
   wearing the entry for ህላዌ "being, essence".** Its live gloss
   (route `dillmann_body`, entry n18) is the text of **ህላዌ**
   (n18: "subst.… τὸ εἶναι, esse (i.q. ሀልዎት፡)… essentia,
   existentia, substantia"). The form is ወ + ግብሩ, the 3pl
   perfect of **ገብረ** (n8420: "I,1… facere, creare…"): "ወግብሩ
   ሰብኮ ላህም — **and they made** a molten calf". No metaphysics
   stands in the form. Counter-gloss available: **"and they made"
   (ገብረ, n8420) — HIGH**. Removed gloss begins: "subst., m. et
   fem. τὸ εἶναι, esse (i.q. ሀልዎት፡): ህላዌ፡ ክህነቱ፡ ለዓለም…".
6. **ይፈድዮሙ (1 token: 1M 16:8, item 5's neighbouring verse) —
   "he repays them" wearing the entry for ምግባር "deeds".** Its
   live gloss (route `segmentation`, target ይፈድዮ, entry n8435)
   is the text of **ምግባር** (n8435: "subst.… actio, agendi ratio…
   facinora, facta vel opera") — and that entry's own citation
   contains our stem in our sense: "ለኵሉ፡ ሰብእ፡ ይፈድዮ፡ በከመ፡
   ምግባሩ፡ κατὰ τὰς πράξεις Sir. 32,24; Ps. 27,5; Matth. 16,27"
   ("**he repays** every man according to his deeds"). The form
   is the imperfect of **ፈደየ** (n10071: "I,1… soluto pretio
   redimere…") + the 3mpl suffix: "ውእቱኒ ይፈድዮሙ በከመ እከየ
   ምግባሮሙ — he too **will repay them** according to the
   wickedness of their deeds". The deeds stand in the next word,
   not in this form. Counter-gloss available: **"he repays them"
   (ፈደየ, n10071) — HIGH** (the form ይፈድዮ is attested in the
   worn entry's own citation in this sense; the suffix is proven).
   Removed gloss begins: "subst., plerumque m., Pl. ምግባራት፡
   actio, agendi ratio, institutum vitae, facinora…".
7. **ወይብልዖሙ (1 token: 1M 21:22, item 12's neighbouring verse) —
   "and he eats them" wearing the entry for ባዕድ "another".** Its
   live gloss (route `segmentation`, target ይብልዖ, entry n4091)
   is the text of **ባዕድ** (n4091: "(part.) adj. alius, alter…").
   The form is ወ + the imperfect of **በልዐ** (n3794: "I,1…
   edere, comedere… deglutivit, devoravit") + the 3mpl suffix:
   "ወይብልዖሙ ከመ ሣዕር ዘውስተ ምድር — **and he eats them** like the
   grass of the earth". No otherness stands in the form.
   Counter-gloss available: **"and he eats them" (በልዐ, n3794) —
   HIGH**. Removed gloss begins: "(part.) adj. alius, alter, et
   adj. et substantive: ዘእምባዕድ፡ ዘመድ፡ Lev. 22,10…".
8. **ልብነ (1 token: 1M 2:22, item 3's neighbouring verse) — "our
   heart" wearing the entry for a man's name, ልብነ ድንግል.** Its
   live gloss (route `dillmann_headword`, entry n12509) is the
   text of **ልብነ ድንግል** (n12509: "lǝbna dǝngǝl… n. pr. m.
   (personal name)… 'Weihrauch der Jungfrau'…") — a sixteenth-
   century royal name. The form is **ልብ** (n290, "heart") + the
   1pl suffix: "ወንሕነሰ እግዚኦ በኵሉ ልብነ ኪያከ ተወከልነ — and we, O
   Lord, with all **our heart** trusted in you". No king stands
   in the form. Counter-gloss available: **"our heart" (ልብ,
   n290) — HIGH** (stem + proven suffix; the clause fixes the
   sense). Removed gloss begins: "lǝbna dǝngǝl, ንብለ፡ ድንግል፡
   nǝbla dǝngǝl… n. pr. m. (personal name)…".
9. **በሕገከ (1 token: 1M 2:22, item 3's neighbouring verse) —
   "in your law" wearing the entry for ዐለየ "to reverse, echo".**
   Its live gloss (route `canon_stem`, target ሕገከ, entry n6924)
   is the text of **ዐለየ** (n6924: "I,1… reflectere, retorquere,
   repercutere sonum… pervertere, mutare, transformare"). The
   form is በ + **ሕግ** (n974: "subst.… statutum, lex, νόμος") +
   the 2ms suffix: "ወሖሩ በሕገከ — and they walked **in your
   law**", in the same breath as "with all our heart" (flag 8's
   clause). No echoing or reversing stands in the form.
   Counter-gloss available: **"in your law" (ሕግ, n974) — HIGH**.
   Removed gloss begins: "I,1 [vid. ዐለየ፡ et ለወወ፡; עול…] Subj.
   ይዕሉ፡ (Perf. ዐልወ፡ semel inveni 2 Par. 10,19…)…".
10. **ወምሉዓን (1 token: 2M 5:11, item 2's neighbouring verse) —
    "and filled" wearing the entry for ምሉኅ "drawn (of a sword)".**
    Its live gloss (route `fold_canon`, target ወምሉኣን, entry
    n1081) is the text of **ምሉኅ** (n1081: "part. evulsus,
    extractus, destrictus: Ps. 79,17; ሰይፍ፡ ምሉኅ፡ Num. 22,23…")
    — the drawn-sword participle. The form is ወ + ምሉዓን, the
    participle of **መልአ** (n1086: "I,1… implere, replere,
    complere"; its participle ምሉእ n1091: "part. plenus,
    repletus") written with ዓ: "ወምሉዓን ጺዕ ወርኵስ ወትዕግልት — **and
    filled** with filth and impurity and fraud", in the catalogue
    of the Chaldeans' children. No sword stands in the form.
    Counter-gloss available: **"and filled" (መልአ, n1086;
    participle ምሉእ, n1091) — MEDIUM, top of band** (the stem and
    participle are headwords and the catalogue fixes the sense;
    capped for the ዓ-spelling of the participle and the -ዓን
    shape). Removed gloss begins: "part. evulsus, extractus,
    destrictus: Ps. 79,17; ሰይፍ፡ ምሉኅ፡ Num. 22,23; Jos. 5,13…".
11. **ወትዕግልት (15 tokens: 1M 12:3; 1M 12:30; 1M 12:33; 1M 13:4
    ×2; 1M 13:16; 1M 13:25; 1M 14:11; 1M 17:3; 1M 17:4; 1M 36:28;
    2M 5:9; 2M 5:11, item 2's neighbouring verse; 2M 8:13; 2M
    9:21) — "and fraud" wearing the entry for ጺእ "filth".** Its
    live gloss (route `dillmann_body`, entry n9545) is the text
    of **ጺእ** (n9545: "subst. sordes, foeditas") — the
    list-neighbour's entry, whose own citation is the Maccabees
    triad itself: "gentiles ምሉኣነ፡ ጺእ፡ ወርኵስ፡ ወትዕግልት፡ Macc. f.
    16". The form is ወ + **ትዕግልት**, which has its own headword
    (n7348: "subst.… fraudatio, defraudatio, lucrum iniquum,
    lucri iniqui cupiditas, avaritia, συκοφαντία"), and all fifteen
    occurrences stand in sin-catalogues where fraud keeps company
    with oppression, injustice, theft and falsehood: "ጹግ
    ወትዕግልት ወዓመፃ ወኅብል" (1M 13:25); "ወትዕግልት ወስስዕት ወዝሙት"
    (1M 12:30); at 2M 5:11 the word closes the triad its worn
    entry's citation quotes — "ወምሉዓን ጺዕ ወርኵስ ወትዕግልት — and
    filled with filth (ጺዕ) and impurity (ርኵስ) and **fraud**". The
    filth stands two words earlier, in ጺዕ itself (whose own row
    correctly wears this same entry). Counter-gloss available:
    **"and fraud" (ትዕግልት, n7348) — HIGH** (the stem is a
    headword in its own right + the proven ወ prefix; every
    catalogue fixes the sense). Removed gloss: the whole
    "subst. sordes, foeditas: gentiles ምሉኣነ፡ ጺእ፡ ወርኵስ፡
    ወትዕግልት፡ Macc. f. 16" text, on this form only — ጺዕ's own row
    keeps it.
12. **ወሥሉጥ (2 tokens: both at 1M 7:2, item 8's verse) — "and
    having authority" wearing the homograph brief "complete".**
    Its live gloss (route `fold_dillmann`, no entry) is the brief
    "complete" — the sense of the homograph participle "completed,
    perfect" (cf. ምሉእ n1091 "plenus, repletus, completus"). The
    form is ወ + **ሥሉጥ**, itself a headword (n1709: "part.
    facultate, potestate, auctoritate praeditus: ንጉሥ፡ ሥሉጥ፡ Koh.
    8,4; 1 Petr. 3,22… ἐξουσίαι"), and both occurrences take ዲበ
    "over": "ወሥሉጥ እንተ ዲቤሆሙ — **and having authority** over
    them"; "ወሥሉጥ ዲቤከ — **and having authority** over you" (the
    batch-44 dossier's own translation of this verse reads "have
    dominion over them… has dominion over you"). No completeness
    stands in either clause. Counter-gloss available: **"and
    having authority" (ሥሉጥ, n1709) — HIGH** (the participle is
    attested as a headword in this sense; both occurrences fix
    it). Removed gloss: the whole "complete" brief.
13. **ረሰይክዎ (1 token: 1M 13:2, item 4's verse) — "I have set
    him" wearing the entry for ስምዕ "rumor, report".** Its live
    gloss (route `dillmann_body`, entry n2550) is the text of
    **ስምዕ** (n2550: "subst.… res audita, rumor, nuntius…"). The
    form is **ረሰየ** (n2129: "I,2… ponere, τιθέναι, injicere,
    indere, admovere") + the 1s subject and 3ms object suffixes:
    "እስመ አርአያ ረሰይክዎ ለመዓትየ — for (as) a spectacle **I have set
    him** for my wrath". No rumor stands in the form.
    Counter-gloss available: **"I have set him" (ረሰየ, n2129) —
    HIGH** (headword stem + proven suffixes; the clause fixes the
    sense). Removed gloss begins: "subst., m. et fem., Pl.
    ስምዓት፡, Pl. Pl. ስምዐታት፡ res audita, rumor, nuntius: መኑ፡
    ገብረ፡ ዘንተ፡ ስምዐ፡ እምትካት…".
14. **ዘአግዘፍከ (1 token: 2M 3:5, item 14's verse) — "you
    thickened" wearing the entry for ግዘፍ "thickness".** Its live
    gloss (route `segmentation`, target ግዘፍ, entry n8626) is the
    text of **ግዘፍ** (n8626: "subst. id. [thickness], 3 Reg. 7,9;
    3 Reg. 7,11…") — the derived noun of the stem. The form is ዘ
    + አግዘፍከ, the II,1 causative perfect of **ገዝፈ** (n8621:
    "I,1… crassum, spissum esse vel fieri") + the 2ms subject
    ending, with its object standing next to it: "ዘአግዘፍከ
    ክሣደከ — **you who thickened** your neck", the stiff-neck
    idiom (cf. items 4–5). No lumber thickness stands in the
    form. Counter-gloss available: **"you thickened" (ገዝፈ,
    n8621) — MEDIUM, top of band** (the stem family is attested
    and the idiom's object fixes the sense; capped because the
    exact II,1 suffixed string is attested nowhere and the worn
    gloss is the same family's noun, not a foreign lexeme).
    Removed gloss begins: "subst. id., 3 Reg. 7,9; 3 Reg. 7,11; 1
    Par. 20,5; Jer. 52,21 vers. nov.…".
15. **ይሡዑ (4 tokens: 1M 1:9; 1M 1:18, item 10's verse; 2M 6:5;
    2M 6:6) — "they sacrifice" wearing a noun entry for
    "exhortation".** Its live gloss (route `segmentation`, target
    ሡዑ, entry n1535) is the text of **ሡዑ** (n1535: "n. act.
    exhortatio, paraenesis, Lud. sine auct.…") — a verbal noun of
    exhorting. The form is an imperfect verb in all four
    occurrences, and all four are sacrificial: "ከመ ይሥዑ ወይብልዑ
    ካልዓን ከመሆሙ — that **they sacrifice** and eat calves like
    them" (1M 1:9); "ያጌብሮሙ ይሡዑ ወለሊሆኒ ይበልዕ እምይእቲ መሥዋዕት
    ርኩሰት — they prepare them, **they sacrifice**, and themselves
    also he eats from that impure sacrifice" (1M 1:18); "ከመ ይሡዑ
    ለአማልክቲሆሙ — that **they sacrifice** to their gods" (2M 6:5;
    the same clause at 2M 6:6). No exhorting stands in any of the
    four clauses; the Wikisource draft's rendering of the 1:18
    passage ("offer sacrifices… and he would eat") corroborates
    the sacrificial chain. Counter-gloss available: **"they
    sacrifice" — MEDIUM** (all four contexts are unanimous and the
    draft corroborates one; stated limit: the stem identification
    — a contracted spelling of ሠወዐ "to sacrifice", whose
    uncontracted imperfect ወይሠውዕ stands gloss-NULL at 1M 1:17 —
    is not proven against a Dillmann attestation of this string,
    so the grade does not rise). Removed gloss begins: "n. act.
    exhortatio, paraenesis Lud. sine auct. || mǝʿdat ምዕደት፡…".

Adjacency notes (verse-mates and near forms, not flags):
**ቃልየ** (1M 30:2, gloss NULL — item 1's same-passage doublet
partner, itself awaiting the walk); **አምፅዓኒ** (1M 30:1, gloss
NULL — item 1's verse-mate); **ኢዓቀበ** (1M 30:2, gloss NULL);
**ወይሠውዕ** (1M 1:17, gloss NULL — the uncontracted twin of flag
15's stem); **ወጾላዕኪ** (1M 30:1, wearing the entry text of ጾላዕ
n9175 — NOT flagged: the gloss is its recorded stem's own entry,
and whether the suffixed form is that noun or a proper name could
not be separated in this pass); **ወብትከ** (2M 5:11, glossed "and
the strangled (carcass)" by Kit ruling — a ruled row, not flagged;
the spelling differs from batch 49's ወብትክ by its final vowel
letter).

**Open question, not a flag.** **ወይትቀሥፋ** (1 token: 1M 13:1,
item 4's neighbouring verse): "የኃሥራ ወይትቀሥፋ — they are brought
low and ወይትቀሥፋ" — its live gloss (route `segmentation`, target
ቀሥፋ, entry n3293) is the text of **ቀሥፋ** (n3293: "subst.
secessus foras, vel locus, ad quem exitur foras") — a noun of
place worn by what reads as a verb form parallel to የኃሥራ "they
are brought low". No verb entry for a stem ቀሥፈ was located in
this pass, so no counter-gloss can be verified; the form's family
is already open in the batch-45 open questions (ትቅሥፍ). Named as
an open question, not a flag.

---

## Items 1–15 — the fifteen forms

**Adoption note.** Items marked SETTLED are already glossed in the
live layer; for each of the eleven tail-dossiered settled items,
the live gloss was compared against the tail batch-14 dossier and
found identical to its recommendation, and the tail grade is
carried as the item's grade. Item 8 (ኵነኒሁ) is settled by a
different provenance, stated on the item. Items marked HOLD are
the tail dossier's UNRESOLVED verdicts, adopted: the missing
evidence is stated exactly, and nothing is guessed. No item in
this batch needs a new ruling to settle it — the twelve are done,
and the three holds stand open on the evidence stated.

## 1. ካልየ — 1M 30:1 (1 token) — SETTLED (tail-adopted)

**Live gloss: "my word"** (route `pace_high`, recorded target ካል)
— identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: same-verse spelling doublet — the verse itself
spells the word both ways in parallel clauses: "ዘተዓደወ ካልየ —
**who transgressed my word**" and, two clauses later in 30:2's
continuation of the oracle, "ኢዓቀበ ቃልየ — did not keep **my
word**". **ቃል** is Dillmann n3542 ("vox, verbum"; the live layer's
short gloss "voice, word"), and ቃልየ = ቃል + የ (1s possessive);
the ካል- spelling is doublet-proven in this very passage. This is
the batch's one class-record hit (chainsB[389], target ካል) —
already settled, so no cascade arises. No disagreement found; no
action. (Its verse-mate ዘተዓደወ is flag 1.)

## 2. ክሉ — 2M 5:12 (1 token) — SETTLED (tail-adopted)

**Live gloss: "all"** (route `kit_ruling`) — identical to the tail
batch-14 recommendation, **MEDIUM**. Tail batch 14, provenance
`batch_014.jsonl`.

The tail dossier: ክሉ is the unmarked spelling of **ኵሉ** (n5982:
"omnis", expressly including the cum negatione sense "nullus,
nihil"), and the same ክ-for-ኵ spelling appears in this corpus at
ዘክሉይመልክ (2M 3:10, graded MEDIUM in an earlier tail batch on
exactly this ground). Verse 2M 5:12 is the negation construction:
"ወአልቦ ላዕሌሆሙ ክሉ ዘይሠምር እግዚአብሔር ፈጣሪሆሙ — and there is over
them **no one at all** who pleases God their Creator". Capped at
MEDIUM: the bulk-run one-edit targets are many and non-unique. No
disagreement found; no action.

## 3. ክሠት — 1M 2:23 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse, the people's prayer: "ወአልቦ ዘይሤወረከ ኅቡዕኒ ክሠት
በኀቤከ — and there is nothing hidden, or **ክሠት**, from you".
Attested: the form stands in the corpus at this verse. Inferred:
nothing bankable. Unknown — and missing exactly: any attestation
of the form itself. The nearest lexicon material is the root
**ከሠተ** (n6060: "I,1 detegere, revelare", subj. ይክሥት) with its
derived nouns ክሥተት "detectio, revelatio" (n6063) and መክሥት
"apertura" (n6065) — but the form ክሠት itself, with ሠ for the
root's ሥ, is attested in no Dillmann headword and no gloss-layer
row, the bulk-run one-edit candidate list is non-unique (ኁሠት,
ክሡት, ክሥት, ክሪት…), and no proven stem+affix parse exists. A
"revelation/uncovering" sense would be context-only inference,
which the grading discipline refuses to bank. The Wikisource
draft was checked in this pass: its unit for this verse renders
the clause loosely and gives the form no separable rendering.
**The missing evidence is an attestation of the form ክሠት or a
proven parse of its ሠ.** Leslau remains the unchecked avenue.

## 4. ክሣይ — 1M 13:2 (1 token) — SETTLED (tail-adopted)

**Live gloss: "his neck"** (route `kit_ruling`) — identical to the
tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: **ክሣድ** (n6169: ክሳድ et ክሣድ, "collum,
cervix"; the live layer's ክሣድ row cites n6068, "collum vid. sub
ክሳድ") + the 3ms possessive -ይ, with the stem-final ድ weakened in
the suffixed spelling. Verse 1M 13:2, God of the proud wicked
man: "ዘያገዝፍ ክሣይ ወይትሜካህ — who thickens **his neck** and
boasts", the stiff-neck idiom (cf. 1M 36:1 ኢታዕበዩ ክሣደክሙ "do not
lift up your neck"). Capped at MEDIUM: the bulk-run one-edit
targets are non-unique and the suffixed string is attested
nowhere. No disagreement found; no action. (Its verse-mate
ረሰይክዎ is flag 13; its parallel at 1M 13:3, ክሣድ in the same
ግዙፍ collocation, is item 5's corroboration.)

## 5. ክሣፍ — 1M 16:7 (1 token) — SETTLED (tail-adopted)

**Live gloss: "neck"** (route `kit_ruling`) — identical to the
tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: the same-work parallel phrase at 1M 13:3 —
"አሕዛብ ግዙፍነ ክሣድ — peoples thick of **neck**" — with ክሣድ
"neck" (n6169 family, as item 4). ክሣፍ differs from ክሣድ only in
the final letter (ፍ for ድ) and stands in the identical ግዙፍ(ነ)
"thick" collocation: "ሕዝብ ግዙፋነ ክሣፍ — a people thick of
**neck**, who do not know God", the stiff-necked idiom again.
Capped at MEDIUM: the ፍ-final form is itself unattested and the
one-edit targets are non-unique. No disagreement found; no
action.

## 6. ክኔ — 1M 14:14 (1 token) — SETTLED (tail-adopted)

**Live gloss: "servitude"** (route `kit_ruling`) — identical to
the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: **ቅኔ** (n3522: "subst. servitus, servitium")
expressly cites this exact collocation — ቤተ ቅኔ (Jer. 41:13;
Mich. 6:4), the biblical "house of bondage" for Egypt. Verse 1M
14:14, Moses recalling the Exodus: "ሕዝብከ ዘአውፃዕከ እምድኅረ ግብፅ
እምቤተ ክኔ — your people whom you brought out of the land of
Egypt, from the house of **servitude**". The form here is spelled
ክኔ for ቅኔ (initial ክ for ቅ), a spelling fold not in the proven
inventory, and the bulk-run one-edit candidates are non-unique —
hence MEDIUM. No disagreement found; no action. (Its verse-mates
ዘአውፃዕከ, ወሰገዱ and ወግብሩ are flags 3, 4 and 5.)

## 7. ኵነነ — 2M 8:15 (1 token) — SETTLED (tail-adopted)

**Live gloss: "he judged, condemned"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: stem analysis with the ኵ-spelling of a
Dillmann-attested verb — **ኰነነ** (n6244: "I,2 judicare — to
judge"); the ኵ-spelling is the same one seen in the derived noun
ኵነኔ "judgment, condemnatio" (n6250; the live layer's short gloss
"condemnation" at ኵነኒ). Verse 2M 8:15, of the tyrant: "ወመላእክተ
ፀርኒ ኵነነ ወአሕዛበ ብዙኃነ አግረረ — and the angels of my enemy **he
judged, condemned**, and many peoples he subdued". Capped at
MEDIUM: the bulk-run one-edit targets are sixteen and non-unique.
No disagreement found; no action.

## 8. ኵነኒሁ — 1M 7:2 (1 token) — SETTLED (pre-tail provenance)

**Live gloss: "condemnation"** (route `segmentation`, recorded
target ኵነኒ). Settled before the tail lane reached it: the tail
store's `settled_skips.jsonl` records the form skipped on
2026-12-18 with exactly this gloss and route, so tail batch 14
carries no dossier and no grade for it — this item's provenance is
the skip record, stated plainly, not a tail adoption.

The live row's basis is the segmentation ኵነኒ + the 3ms suffix
ሁ: ኵነኒ itself stands in the live layer glossed "condemnation"
(4 tokens, route `kit_ruling`; the noun of ኰነነ n6244, cf. item
7). Verse 1M 7:2: "ወትፍራህ ኵነኒሁ — and you fear **his
condemnation**, just as you are angry with your servants…". The
settled gloss is consistent with the stem evidence visible in
this pass. No disagreement found; no action. (Its verse-mates
ወሥሉጥ ×2 are flag 12.)

## 9. ወ2ዓመታት — 1M 18:7 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and years"** (route `kit_ruling`) — identical to
the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: **ዓመታት** is the attested plural of ዓመት "year"
(n6940: "subst., Pl. ዓመታት, annus"), and ወ is the proven
conjunction prefix. The "2" inside the recorded form is a TEI
transcription character (the same "2" appears in ወ2በአምሳለ at 1M
1:18 and beside lacuna parentheses in this verse) and is not
resolved, so the grade stays MEDIUM. Verse 1M 18:7: "ቀዳሚሁሰ
መዋዕሊሁ ለሰብእ እንዘ ገብኡ ውስተ ወ2ዓመታት — the former days of man,
when they entered into **years**…". No disagreement found; no
action.

## 10. ወለሊሆኒ — 1M 1:18 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and themselves also"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis with a
same-verse parallel — ወ + ለሊሆ + ኒ. ለሊ- is the reflexive pronoun
of Dillmann's pronoun entry (n180: ለሊሆሙ "themselves", glossed
"themselves" in the live layer), and the final -ኒ enclitic
("also") is paralleled in this very verse by ወለሰብእኒ "and for man
also". Verse 1M 1:18: "ወለሰብእኒ ያጌብሮሙ ይሡዑ ወለሊሆኒ ይበልዕ
እምይእቲ መሥዋዕት ርኩሰት — and for man also they prepare them, they
sacrifice, **and themselves also** he eats from that impure
sacrifice". No disagreement found; no action. (Its verse-mate
ይሡዑ is flag 15.)

## 11. ወለሰ — 3M 4:3 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and those, as for them"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: same-chapter spelling doublet + the chapter's
X+ሰ enclitic pattern — the doublet ወእለሰ (ወ + እለ + ሰ, "and
those, as for them") occurs twice in the immediately following
verses of this same passage (3M 4:3–4), and the pattern is
paralleled by ወአንተሰ "and you, as for you" in the next verse.
Verse 3M 4:3: "ወለሰ ዓቀቡ ሕጎ ለእግዚአብሔር አምላኮሙ — **and those,
as for them**, kept the law of the LORD their God". Capped at
MEDIUM: the bulk-run one-edit targets are ~68 and non-unique, so
the doublet route does not rise to HIGH. No disagreement found;
no action.

## 12. ወለብአሰ — 1M 21:21 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse: "ወለብአሰ ይትዓደው ላዕለ ዘአንገሦ ላዕለ ኵሉ አራዊት ወእንስሳ
ወላዕለ ኵሉ አዕዋፍ ዘፈጠረ እግዚአብሔር — **ወለብአሰ** transgresses
against him whom He enthroned over all beasts and cattle and
over all birds that God created". Attested: the form stands in
the corpus at this verse, as the subject of ይትዓደው "he
transgresses". Unknown — and missing exactly: any lexicon
attestation for the form or for a stem ለብአ in Dillmann (none
located), and the bulk-run one-edit targets (ወለብሰ, ወለአሰ) are
two, neither unique, so Route F cannot fire; ወለብሰ would be from
ለበሰ "to wear/clothe" (a Dillmann headword) but a clothing verb
does not fit the syntax, and a ለብእሲ "man" connection would need
two edits. Context names no gloss for the form itself. **The
missing evidence is a lexicon attestation of the form or of a
stem ለብአ, or a witness reading.** The verse is outside the
Wikisource draft's range (chapters 1–7), so no draft check was
possible. Leslau remains the unchecked avenue.

## 13. ወለዓከ — 1M 15:2 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and he sent"** (route `kit_ruling`) — identical to
the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: stem analysis with a common አ/ዓ spelling
variant — **ለአከ** (n346: "I,1 legare, nuntium mittere — to send
a messenger"; its derivative መልአክ is glossed "messenger, angel"
in the live layer); ወለዓከ = ወ + ለዓከ, the ዐ-spelled perfect 3ms.
Verse 1M 15:2: the Midianite king Akrandes, encamped by the
waters of the Jordan, "ወለዓከ ሐዋርያተ ኀበ እስራኤል — **and he sent**
apostles to Israel, saying: give me a tribute of dinars…". Capped
at MEDIUM: the bulk-run one-edit targets are seven and non-unique.
No disagreement found; no action.

## 14. ወለድኮ — 2M 3:5 (1 token) — SETTLED (tail-adopted)

**Live gloss: "whom you begot"** (route `kit_ruling`) — identical
to the tail batch-14 recommendation, **MEDIUM**. Tail batch 14,
provenance `batch_014.jsonl`.

The tail dossier: stem + suffix analysis with context
confirmation — **ወለደ** (n6430: "I,1 parere, gignere — to bear,
beget"); ወለድኮ = ወለድ + ኮ, the -ኮ spelling of the 2ms perfect
ending (cf. -ከ used in this same verse, አግዘፍከ). Verse 2M 3:5,
God to the king of Moab: "ወይእዜኒ በእንተ ደቂቅከ እለ ወለድኮ ተዓደዋ
እግዚአብሔር ለኃጢአትከ — and now, because of your children, **whom
you begot**, who transgressed against God, for your sin". Capped
at MEDIUM: the bulk-run one-edit targets are seven and non-unique.
No disagreement found; no action. (Its verse-mate ዘአግዘፍከ is
flag 14.)

## 15. ወሉተሰ — 1M 6:24 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 14, provenance `batch_014.jsonl`.

The verse, in the Samuel/Saul/David narrative (1M 6:22–26):
"ወሉተሰ አብሕ ቦቱ ጋኒነ ዘየሐንቆ — **ወሉተሰ**, he gave pardon in him
[for] the demon who strangles him" — the rest of the verse is
clear without the form: አብሕ "he gave pardon" (live layer, sub
ቦሐ), ጋኒነ "his demon", ዘየሐንቆ "who strangles him". Attested: the
form stands in the corpus at this verse. Unknown — and missing
exactly: any Dillmann entry for a stem ሉተ/ሉት (none located), any
standalone ሉት anywhere else in the three TEI books (only
ጽሉት/ጕሕሉት false matches), and any glossed live-layer row. The
bulk-run one-edit targets (ወሊተሰ, ወንተሰ) are two, neither
glossed, so Route F cannot fire. A ወ + ሉት + ሰ enclitic parse
("and Lut, as for him") would need a person ሉት, but the narrative
here names Samuel, Saul and David — no ሉት is named, and naming an
unattested person on context alone would be a guess. The
Wikisource draft was checked in this pass: its unit renders the
verse's tail ("a demon who will strangle and cast him") and gives
the form no separable rendering. **The missing evidence is a
lexicon attestation of a stem ሉተ/ሉት or a witness reading of the
verse.** Leslau remains the unchecked avenue.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / state |
|---|---|---|---|---|
| 1 | ካልየ | 1M 30:1 | "my word" | SETTLED — tail-adopted HIGH (same-verse doublet with ቃልየ; ቃል n3542 + 1s possessive) |
| 2 | ክሉ | 2M 5:12 | "all" | SETTLED — tail-adopted MEDIUM (unmarked spelling of ኵሉ n5982, cum negatione sense; ክ-for-ኵ spelling paralleled at 2M 3:10) |
| 3 | ክሠት | 1M 2:23 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no attestation of the form; ከሠተ n6060 family gives no proven parse of the ሠ — missing evidence: an attestation of ክሠት or a proven parse) |
| 4 | ክሣይ | 1M 13:2 | "his neck" | SETTLED — tail-adopted MEDIUM (ክሣድ n6169 + 3ms possessive; stiff-neck idiom) |
| 5 | ክሣፍ | 1M 16:7 | "neck" | SETTLED — tail-adopted MEDIUM (same-work parallel ግዙፍነ ክሣድ at 1M 13:3; final-letter variant ፍ for ድ) |
| 6 | ክኔ | 1M 14:14 | "servitude" | SETTLED — tail-adopted MEDIUM (ቅኔ n3522 cites the very collocation ቤተ ቅኔ; ክ-for-ቅ spelling fold unproven) |
| 7 | ኵነነ | 2M 8:15 | "he judged, condemned" | SETTLED — tail-adopted MEDIUM (ኵ-spelling of ኰነነ n6244; sixteen non-unique one-edit targets) |
| 8 | ኵነኒሁ | 1M 7:2 | "condemnation" | SETTLED — pre-tail provenance (segmentation on ኵነኒ + 3ms suffix; tail settled_skips record, 2026-12-18; no tail grade exists) |
| 9 | ወ2ዓመታት | 1M 18:7 | "and years" | SETTLED — tail-adopted MEDIUM (ዓመታት, attested plural of ዓመት n6940; the "2" is an unresolved TEI transcription character) |
| 10 | ወለሊሆኒ | 1M 1:18 | "and themselves also" | SETTLED — tail-adopted HIGH (ለሊ- reflexive n180 + -ኒ enclitic, paralleled in the same verse by ወለሰብእኒ) |
| 11 | ወለሰ | 3M 4:3 | "and those, as for them" | SETTLED — tail-adopted MEDIUM (same-chapter doublet ወእለሰ; X+ሰ enclitic pattern) |
| 12 | ወለብአሰ | 1M 21:21 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no attestation for the form or a stem ለብአ; two non-unique one-edit targets — missing evidence: a lexicon attestation or a witness reading) |
| 13 | ወለዓከ | 1M 15:2 | "and he sent" | SETTLED — tail-adopted MEDIUM (ለአከ n346, ዐ-spelled perfect; seven non-unique one-edit targets) |
| 14 | ወለድኮ | 2M 3:5 | "whom you begot" | SETTLED — tail-adopted MEDIUM (ወለደ n6430 + -ኮ 2ms perfect ending, cf. አግዘፍከ in the same verse) |
| 15 | ወሉተሰ | 1M 6:24 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no stem ሉተ/ሉት attested; the ሉት-person parse would name an unattested person — missing evidence: a lexicon attestation or a witness reading) |

**Flagged errors (for correction if Kit rules so):** 15 flags,
35 tokens — ዘተዓደወ "who transgressed" HIGH (1); ወሰትዩ "and they
drank" MEDIUM top (1); ዘአውፃዕከ "who brought you out" HIGH (1);
ወሰገዱ "and they worshipped" HIGH (3); ወግብሩ "and they made"
HIGH (1); ይፈድዮሙ "he repays them" HIGH (1); ወይብልዖሙ "and he
eats them" HIGH (1); ልብነ "our heart" HIGH (1); በሕገከ "in your
law" HIGH (1); ወምሉዓን "and filled" MEDIUM top (1); ወትዕግልት "and
fraud" HIGH (15); ወሥሉጥ "and having authority" HIGH (2);
ረሰይክዎ "I have set him" HIGH (1); ዘአግዘፍከ "you thickened"
MEDIUM top (1); ይሡዑ "they sacrifice" MEDIUM (4). All fifteen
corrections replace an existing gloss; no totals change. **Open
question (not a flag):** ወይትቀሥፋ (1M 13:1) — a verb-shaped form
wearing the place-noun ቀሥፋ's entry (n3293); no verb entry
verified, no counter-gloss proposed; its family is already open
from batch 45 (ትቅሥፍ).

**Cascades:** none. The batch settles nothing new (twelve already
settled, three holds), and no gloss-NULL recorded-chain form
targets any of the fifteen.

**Already settled:** twelve of the fifteen — items 1, 2, 4, 5, 6,
7, 9, 10, 11, 13, 14 with exactly the tail batch-14
recommendations (batch 14, closed and applied 2026-12-18), and
item 8 (ኵነኒሁ) by segmentation before the tail lane reached it
(settled_skips record, 2026-12-18).

**Open questions for Kit:** none requiring a ruling beyond the
flag list above. ወይትቀሥፋ (1M 13:1) is named as an open question
in the flag section; the three holds await evidence (a Leslau
check is the standing unchecked avenue for ክሠት, ወለብአሰ and
ወሉተሰ), not a ruling.

---
RULED by Kit 2026-12-19 02:55 PT: "Proceed with batch 55 as recommended and correct the flagged errors" — 15 corrections approved; no new glosses; holds ክሠት, ወለብአሰ, ወሉተሰ stay open. Apply is combined with batches 50-57 into one transaction.
