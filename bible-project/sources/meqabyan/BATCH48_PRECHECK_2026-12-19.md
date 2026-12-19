# Batch 48 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 47, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 48 is indices 270–284 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). This batch is where the two ends of the walk meet:
**every one of the fifteen forms already carries a tail-pace dossier**
(fourteen of them) or a live gloss (five of them), because the tail
job, working the one-token forms from the back, has already passed
through this stretch of the list. Per the coordination rule for this
batch, each tail dossier's recommendation and grade is **adopted
as-is** and cited as provenance; nothing was re-derived. Live glossed
totals verified in this pass, read-only (`bible_v2.db`, `mode=ro`;
totals and the fifteen batch forms only — no full FK or quick_check
re-run): **4,889 forms / 13,801 tokens** (null-gloss residue 4,387
forms / 8,493 tokens of 9,276 forms / 22,294 tokens in all; the FK
baseline is the standing 176,042, not re-run in this read-only pass).
This dossier is held outside the bible-project tree until presented,
per the batch-38 precedent.

**Settled check — five of the fifteen are already settled, so the
batch takes no skip but five items close on the spot:**

- **አሐሥም** (3M 1:6) — glossed "do evil to, harm", route `pace_high`
  (tail batch 15, HIGH, Dillmann n602). Item 6 below.
- **አሕመ** (2M 10:17) — glossed "afflicted (them)", route
  `kit_ruling` (tail batch 15's MEDIUM, applied under the standing
  approval). Item 10 below.
- **አምዕዑ** (1M 12:28) — glossed "they provoked (to anger)", route
  `pace_high` (tail batch 15, HIGH, Dillmann n1517). Item 14 below.
- **አሥጠሞ** (1M 29:4) — glossed "He drowned him (Pharaoh)", route
  `pace_high` (tail batch 15, HIGH, Dillmann n3086). Item 15 below.
- **አሊለክሙ** (1M 4:19) — carries a segmentation artifact text
  ("Split-word artifact: አክ + ሊለ = አክሊለ, 'crown' (Dillmann
  n5991)"), route `segmentation`. It is not a rendering, but the row
  carries its recorded analysis and is not an open item; no tail
  dossier exists for it and no change is proposed. Item 3 below.

The remaining ten are all gloss-NULL and all carry tail dossiers
grading them **unresolved** (tail batch 15: አሌሳ, አሐሰዩ, አሐዜ, አሐፅፅ,
አምብዓ, አምተ, አምኮቶ; tail batch current, in progress: ንጉፋነ, ንጽኡ,
አሌለለ). Each is adopted below as a **HOLD** with the tail evidence
summarized and the missing evidence stated exactly. A housekeeping
note for the pace store: the batch_current.jsonl lines for ንጉፋነ,
ንጽኡ and አሌለለ each appear **twice** in the file (identical records,
appended in two runs); the duplication is harmless to this dossier
but the store carries it.

Class-approval check (Kit, 2026-12-15): none of the fifteen falls in
a blanket-approved class as recorded, so none of them would settle
without Kit. All fifteen were searched against the recorded class
lists (`recorded_classes.json` R1/R2; `classes_parsed.json`
constructs / chainsA / chainsB) as form, stem and target. Two hits,
neither of which fires: **አምተ** stands in the parsed constructs list
(constructs[104], stem አምት) — but አምት itself is unglossed, so the
construct class, which fires only when the stem carries a
display-grade gloss, cannot fire; and **አምዕዑ** is a recorded chain
target (chainsB[152]; also R2[168][2]) — it is already glossed, and
the chain fixpoint is the pace job's batch-close business, not this
batch's. **No cascade is expected from this batch.** The ይሰግዱ chain
was re-checked in the class search: nothing in this batch touches
it, and its standing rejection on person-marking is unchanged.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. Every recommendation in this dossier is a single
rendering.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail-pace store on Lampy
(`/home/mcpgw/projects/meqabyan-study/residue_batches/batch_015.jsonl`
and `batch_current.jsonl`, read 2026-12-19) for the adopted dossiers;
Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords in this pass) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (አሊለክሙ spot-checked in
LIT1819Maccab.xml with the grid's spelling at 1M 4:19; the remaining
forms' TEI citations ride on their tail dossiers, each of which cites
its TEI line); canon counts from `canon_forms.json` (`forms` subdict,
82 canon files, 518,791 tokens). The Wikisource community draft
translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where their verse alignment matches the grid's: the 1M
draft covers chapters 1–7 only, so of this batch only items 2
(1M 1:24) and 3 (1M 4:19) fall inside it, and **no grade in this
dossier rests on a draft rendering** — the adopted tail dossiers
worked from the TEI and Dillmann, and the flags below stand on the
lexicon and the clauses. Leslau was not needed.

The batch's shape: the meeting of the two ends. Five items are
already settled (four by tail batch 15's apply, one by a segmentation
artifact record), and ten are adopted HOLDs — the tail passes
searched Dillmann headword and body, the recorded classes, and the
bulk-run one-edit lists for each, and no evidence survived. The live
work of this batch is its flag haul: **twenty-one wrong live glosses,
50 tokens** — headlined by ትብል "you say" (8 tokens) wearing the
entry for ዕፄ "worm", ኢይትነሥኡ "they will not rise" (5 tokens)
wearing the ለሊ pronoun entry, ኃጢአቶሙ "their sins" (5 tokens,
already flagged by batch 44) wearing the entry for ሕብር "color", and
አዕፅምቲሆሙ "their bones" (4 tokens, already flagged by batch 42)
wearing a verb entry for ወሰደ "to lead".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Twenty-one flags, 50 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all twenty-one carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. Two flags (20, 21) repeat flags already filed by
earlier front batches whose applies have not yet run; they are listed
again, with the overlap noted, because their verses fall inside this
batch's sweep. The mechanisms are the standing ones: citation's-
other-member matches (flags 1, 2, 4, 6, 14, 15, 18, 19), wrong-entry
attachments on segmentation/fold/canon-stem briefs (flags 3, 5, 7, 8,
9, 10, 11, 12, 13, 16, 17, 20, 21).

1. **ገብርክሙ (2 tokens: 2M 18:2, item 1's neighbouring verse;
   3M 5:13) — "you (pl.) did" wearing the entry for ኀንካሪ "meaning
   unknown".** Its live gloss (route `dillmann_body`, entry n12628)
   is the text of **ኀንካሪ** (n12628: "ḫankāri subst. meaning
   unknown"), whose own citation is a colophon containing the
   homograph noun ገብርክሙ "your servant" ("አነ፡ ገብርክሙ፡ ኀደራ፡
   እግዚእ፡ ኀንካሪ፡ — I, your servant Ḫadära Ǝgziʾ, ḫankari…"). Both
   corpus occurrences are the verb: "ወትትዓሠዩ በከመ ገብርክሙ እመሂ
   ሠናየ ወእመሂ እኩየ — and you will be repaid **according as you
   did**, whether good or evil" (2M 18:2); "ወዘንተሂ ለእመ ገብርክሙ
   ትትፈደዩ በከመ ምግባሪክሙ — and this too, **if you do**, you will
   be repaid according to your deeds" (3M 5:13). The form is the
   perfect of **ገብረ** (n8420: "I,1… agere… facere", 331× canon)
   with the 2mpl subject suffix. No ḫankāri stands in either clause.
   Counter-gloss available: **"you (pl.) did" (n8420) — MEDIUM, top
   of band** (the lexeme is a headword and both clauses fix person
   and sense; graded as batch 41's ወይገብሩ counter was). Batch 43's
   dossier flagged the sister form ወገብርክሙ on the same worn entry.
   Removed gloss begins: "ḫankāri subst. meaning unknown…".
2. **ኢይትነሥኡ (5 tokens: 1M 7:25; 2M 15:1; 2M 15:11, item 7's verse;
   2M 18:2, item 1's neighbouring verse; 3M 10:6) — "they will not
   rise" wearing the entry for ለሊ "self".** Its live gloss (route
   `dillmann_body`, entry n180) is the text of **ለሊ** (n180:
   "pronomen; non reperitur nisi cum pronominibus suffixis… ipse,
   a, um"). The form is ኢ + the t-stem imperfect of **ነሥአ** — ተነሥአ
   (n4804: "III,1 (Pass. a ነሥአ) tolli, auferri…"), the resurrection
   verb whose derived noun ትንሣኤ "resurrection" (n4810) anchors the
   sense — and all five occurrences are the book's refrain: "ከመ
   ኢይትነሥኡ ሙታን — that **the dead will not rise**" (1M 7:25);
   "እንዘ ይብሉ ኢይትነሥኡ ምውታን — while they say: **the dead will not
   rise**" (2M 15:1; the same at 2M 15:11 and 2M 18:2); "ዘትብል
   ኢይትነሥኡ ምውታን — who says **the dead will not rise**" (3M 10:6).
   No pronoun stands in the form. Counter-gloss available: **"they
   will not rise" (n4804) — MEDIUM, top of band** (the t-stem entry's
   own lead glosses are "tolli, auferri"; the rise-sense is fixed by
   the derived noun ትንሣኤ n4810 and by all five clauses — stated
   plainly). Removed gloss begins: "pronomen; non reperitur nisi
   cum pronominibus suffixis (ለሊየ፡ vel ለልየ…)".
3. **በመዓቱ (4 tokens: 1M 24:18; 2M 8:19; 2M 18:4, item 1's
   neighbouring verse; 3M 9:19) — "in his wrath" wearing an entry
   for መሥኃቲ "one who appeases".** Its live gloss (route
   `segmentation`, target መዓቱ, entry n13318) is a Leslau-style entry
   text for **መሥኃቲ** (n13318: "ʾaśḫāti, መሥኃቲ maśḫāti… «celui qui
   apaise, délivre»"), whose citation contains the string መዓቱ in an
   unrelated clause. The form is በ + **መዐት** (n1522: "ira", cited in
   the index under the spelling መዓት; 27× canon as መዓት) with the 3ms
   suffix, and all four occurrences read "in his wrath": "አመ
   ይእኅዞሙ እግዚአብሔር በመዓቱ — when God seizes them **in his wrath**"
   (1M 24:18); "ይእኅዞ በመዓቱ" (2M 8:19); "ይጌሥጾሙ በመዓቱ — he
   chastises them **in his wrath**" (2M 18:4); "ወኢይቅሥፍክሙ በመዓቱ —
   and lest he smite you **in his wrath**" (3M 9:19). No appeaser
   stands in any of the four clauses. Counter-gloss available:
   **"in his wrath" (n1522) — HIGH** (headword stem + proven
   affixes, as batch 41's በሕጉ "in his law"). Batch 43's dossier
   flagged the sister form መዓቱ "his wrath" on the same worn entry.
   Removed gloss begins: "ʾaśḫāti, መሥኃቲ maśḫāti…".
4. **ትብል (8 tokens: 1M 10:3; 1M 10:5 and 1M 10:6, item 12's
   neighbouring verse and verse; 2M 16:2; 2M 16:3; 3M 5:9; 3M 5:10;
   3M 10:6) — "you say" wearing the entry for ዕፄ "worm".** Its live
   gloss (route `segmentation`, target ብል, entry n7428) is the text
   of **ዕፄ** (n7428: "subst.… [עָשׁ, عُثَّةٌ tinea] vermis,
   vermiculus…"). The form is the 2ms imperfect of **ብህለ** (n3743:
   "I,1… dicere" — the say-verb whose imperfect drops the ሀ: ይብል,
   298× canon), and the exact string ትብል stands in that entry's own
   body text (dillmann_index body hit, n3743). All eight occurrences
   read "you say": "እንዘ ትብል በአይቲ ይትነሥኡ ምውታን — while **you
   say**: by what will the dead rise?" (1M 10:3); "ትብል ይበቍልኬ —
   **you say**: it will sprout for you" (1M 10:6); "እንዘ ትብል አልቦ
   ትንሣኤ ሙታን — while **you say**: there is no resurrection of the
   dead" (2M 16:3); "በከመ አንተ ትብል — according as **you say**"
   (3M 5:9); the remaining four are the same frame. No worm stands
   in any of the eight clauses. Counter-gloss available: **"you say"
   (n3743) — HIGH** (the form stands in the right entry's body and
   every clause fixes the sense). Removed gloss begins: "subst.,
   plerumque m., Sing. et coll., Pl. ዕፄያት፡ et ዕፀያት፡ [עָשׁ, عُثَّةٌ
   tinea] vermis…".
5. **ወኮንከ (1 token: 1M 13:16, item 4's neighbouring verse) — "and
   you became" wearing the entry for ድሕንፃ "plectrum".** Its live
   gloss (route `dillmann_body`, entry n7829) is the text of
   **ድሕንፃ** (n7829: "subst. [referendum ad ደጐጸ] pecten vel
   plectrum quo fides pulsantur"), whose citation contains a
   proper-name phrase with the string ኮንከ. Our clause: "ገበርከ
   በትዕቢተ ልብከ እኩየ ወኮንከ ኀሡረ እምካልዓኒከ — you did evil in the
   pride of your heart, **and you became** despised above your
   peers". The form is ወ + the 2ms perfect of **ኮነ** (n6290, 421×
   canon). No plectrum stands in the clause. Counter-gloss
   available: **"and you became" (n6290) — MEDIUM, top of band**
   (lexeme a headword, the clause fixes the sense; the exact string
   is attested only inside the wrong entry's citation). Removed
   gloss begins: "vel ድሕንፃ፡ subst. [referendum ad ደጐጸ፡] pecten
   vel plectrum…".
6. **ፍቅሮሙ (1 token: 1M 12:21, item 5's neighbouring verse) —
   "their love" wearing the entry for አኅደገ "to make leave".** Its
   live gloss (route `segmentation`, target ፍቅሮ, entry n4669) is
   the text of **አኅደገ** (n4669: "II,1 causative… facere ut aliquis
   relinquat, dimittat…"), whose citation contains the string ፍቅሮ
   ("መኑ፡ ያኀድገነ፡ ፍቅሮ፡ ለኢየሱስ፡ Rom. 8,35 — who shall make us
   leave **the love** of Jesus"). Our clause: "እስመ ትዌውዕ ሎሙ
   በእንተ ፍቅሮሙ — for she burns for them **because of their
   love**". The form is **ፍቅር** (n9941: "subst.… amor", 23× canon)
   with the 3pl suffix. No leaving stands in the form.
   Counter-gloss available: **"their love" (n9941) — HIGH**
   (headword + proven suffix, as batch 41's አድጎ "his donkey").
   Removed gloss begins: "II,1 causative c. dupl. Acc., facere ut
   aliquis relinquat, dimittat, remittat, omittat…".
7. **ከናፍሪሃ (1 token: 1M 12:21, item 5's neighbouring verse) —
   "her lips" wearing the entry for አሖሰ "to shake the head".** Its
   live gloss (route `dillmann_body`, entry n866) is the text of
   **አሖሰ** (n866: "II,1 movere, quatere, concutere, caput…"),
   whose citation contains our exact string ("ታሐውስ፡ ከናፍሪሃ፡
   1 Reg. 1,13 — she moved **her lips**", of Hannah). Our clause:
   "ወበፃማ ከናፍሪሃ — and with the thirst **of her lips**". The form
   is the plural of **ከንፈር** (n6263: "subst.… Pl. ከናፍር፡
   labium, labrum", 7× canon as ከናፍር) with the 3fs suffix — the
   plural is presented in the entry itself. No head-shaking stands
   in the form. Counter-gloss available: **"her lips" (n6263) —
   HIGH**. Removed gloss begins: "II,1 movere, quatere, concutere,
   caput አሖሰ፡ ርእሶ፡ ዲቤኪ፡ Jes. 37,22…".
8. **አጥፍኦሙ (1 token: 2M 10:17, item 10's verse) — "he destroyed
   them" wearing the entry for ጸድፍ "abyss".** Its live gloss
   (route `dillmann_body`, entry n9576) is the text of **ጸድፍ**
   (n9576: "subst., plerumque m., Pl. አጽዳፍ, locus praeceps vel
   praeruptus, praecipitium, hiatus, vorago, abyssus"), whose
   citation contains our string ("በውስተ፡ ጸድፍ፡ አጥፍኦሙ፡ ἐν
   καταβάσει Sir. 46,6"). Our clause: "ወቦ እለ አጥፍኦሙ በእደ ፀሮሙ —
   and there are those **whom he destroyed** by the hand of their
   enemies". The form is **አጥፍአ** (n9070: "II,1 exstinguere…", 3×
   canon; the destroy-sense for persons is the Sir. 46:6 citation's
   own) with the 3pl suffix. No abyss stands in the form.
   Counter-gloss available: **"he destroyed them" (n9070) — MEDIUM,
   top of band** (the entry's lead sense is "extinguish"; the
   destroy-sense rests on the Sir. citation and this clause —
   stated plainly). Removed gloss begins: "subst., plerumque m.,
   Pl. አጽዳፍ, locus praeceps vel praeruptus, praecipitium…".
9. **ወፄወውሙ (1 token: 2M 10:17, item 10's verse) — "and they
   captured them" wearing a Leslau entry for ቀጭን "thin".** Its live
   gloss (route `kit_ruling_segmentation`, entry n12519) is a Leslau
   CDG entry text for **ቀጭን** (n12519: "qač̣č̣ǝn adj. (epithet)…"),
   whose citation contains the string ወፄወወ ("ወፄወወ፡ ዘውስቴታ፡
   ሰብአ፡ ወእንስሳ — and he captured the people and the animals in
   it"). Our clause: "እለ አሕመ ምዎሙ ወፄወውሙ ለነገሥቶሙ — who
   afflicted them **and captured** their kings". The form is ወ +
   **ፄወወ** (n9763: "quadril. I… capere armis vel bello, captivum
   facere vel ducere") in its 3pl perfect with the 3pl object
   suffix. No thinness stands in the form. Counter-gloss available:
   **"and they captured them" (n9763) — HIGH** (headword stem +
   proven affixes). Removed gloss begins: "qač̣č̣ǝn adj. (epithet)
   ወሶበ፡ በጽሓ፡ ምድረ፡ አደል…".
10. **ወቀሠፍዎሙ (2 tokens: 1M 3:4; 2M 10:18, item 10's neighbouring
    verse) — "and they scourged them" wearing the entry for ሆባይ
    "kite".** Its live gloss (route `dillmann_body`, entry n45) is
    the text of **ሆባይ** (n45: "subst.… Pl. ሆባያት, avis e genere
    rapacium: ἴκτινος milvus…"). Both occurrences are the verb in a
    punishment chain: "አኃዝዎሙ ወዘበጥዎሙ ወዓሠርዎሙ ወቀሠፍዎሙ — they
    seized them and beat them and bound them **and scourged them**"
    (1M 3:4); "ወፅወውዎሙ ወማኀርክዎሙ ወቀሠፍዎሙ ወአማሰኑ ብሔሮሙ — and
    they captured them and ensnared them **and scourged them** and
    destroyed their country" (2M 10:18). The form is ወ + **ቀሠፈ**
    (n3284: "I,1… virga, fuste, flagro, scutica caedere vel
    percutere, verberibus castigare, flagellare", 3× canon) with
    the 3pl suffix. No kite stands in either clause. Counter-gloss
    available: **"and they scourged them" (n3284) — HIGH**.
    Removed gloss begins: "subst. (cujus ô, sequentem literam b ex
    v ortam esse, indicat). Pl. ሆባያት, avis e genere rapacium…".
11. **አዕይንቲሁ (3 tokens: 1M 5:39; 1M 22:8, item 11's neighbouring
    verse; 2M 2:10) — "his eyes" wearing the brief "to detach".**
    Its live gloss (route `fold_dillmann`, target አዕይንቲ, no entry)
    is the brief "to detach". The form is the plural of **ዐይን**
    (n7297: "subst., fem. et m., Pl. አዕይንት፡ oculus") with the 3ms
    suffix — the plural is presented in the entry itself — and all
    three occurrences read "his eyes": "ወአልቦ ሥውር ቅድመ አዕይንቲሁ —
    and nothing is hidden before **his eyes**" (1M 5:39); "እስመ
    አዕይንቲሁ ለእግዚአብሔር ኀበ ጻድቃኑ — for **the eyes of the LORD**
    are toward the righteous" (1M 22:8, the Ps. 34:15 frame);
    "ትጉሕ አዕይንቲሁ ወኢይነውም — **his eyes** are watchful and do not
    sleep" (2M 2:10). No detaching stands in any of the three
    clauses. Counter-gloss available: **"his eyes" (n7297) —
    HIGH**. Removed gloss: the whole "to detach" brief.
12. **ዘዘርዓ (1 token: 1M 10:7, item 12's neighbouring verse) —
    "who sowed" wearing the entry for ሊቅ "elder".** Its live gloss
    (route `dillmann_body`, target ሊቅ, entry n159) is the text of
    **ሊቅ** (n159: "subst.… provectus, senior aetate… presbyter,
    magister"). Our clause: "ወከማሁኪ እግዚአብሔርኒ ዘዘርዓ ነፍሳተ
    ይትነሥኡ — and so also God, **who sowed** souls — they will
    rise". The form is ዘ + **ዘርአ** (n7547: "I,1… semen spargere,
    seminare, serere"; the headword is spelled ዘርአ, ours writing
    ዐ for አ). No elder stands in the clause. Counter-gloss
    available: **"who sowed" (n7547) — MEDIUM, top of band** (the
    headword stands behind the ርአ/ርዓ spelling step; the clause
    fixes the sense). Removed gloss begins: "(forma e ልሂቅ፡
    contracta, gramm. § 47) subst. (fem. ሊቅት…) provectus, senior
    aetate…".
13. **ወአድኅን (1 token: 1M 22:6, item 11's neighbouring verse) —
    "and I will save" wearing the entry for ተሀከየ "to be
    sluggish".** Its live gloss (route `dillmann_body`, entry n55)
    is the text of **ተሀከየ** (n55: "III,1 segnitiae vel desidiae
    deditum esse; segnem, pigrum, otiosum, tardum esse vel fieri").
    Our clause: "ወፍታሕ ለጽድቅ ወአጽድቅ ዕቤረ ወእጓለ ማውታ ወአድኅን
    እምእደ እለ ይትዔገልዎሙ ኃጥአን — and I will open for righteousness,
    and justify the … and the children of the dead, **and I will
    save** (them) from the hand of the sinners who defraud them".
    The form is ወ + the 1sg subjunctive of **አድኀነ** (n8025: "II,1
    liberare, servare, eripere, salvare", 4× canon). No sluggishness
    stands in the clause. Counter-gloss available: **"and I will
    save" (n8025) — MEDIUM, top of band** (headword lexeme and the
    clause fixes person and sense; the exact string is attested
    nowhere else). Removed gloss begins: "III,1 segnitiae vel
    desidiae deditum esse; segnem, pigrum, otiosum, tardum esse…".
14. **ኢየሐልዉ (1 token: 1M 12:28, item 14's verse) — "that they
    should not be" wearing the entry for ምሳ "banquet".** Its live
    gloss (route `segmentation`, target የሐልዉ, entry n1281) is the
    text of **ምሳ** (n1281: "subst., plerumque m., [amh. ምሳ] Pl.
    ምሳሓት, epulae lautae, convivium"), whose citation contains the
    string የሀልዉ ("ዕደው፡ ጻድቃን፡ የሀልዉ፡ ውስተ፡ ምሳሕከ፡ Sir. 9,16 —
    the righteous shall **be** at your banquet"). Our clause:
    "ወአጥፋዕኩ እምድር ዝክሮሙ ከመ ኢየሐልዉ በፍግዓሆሙ — and I blotted out
    their memory from the earth, **so that they should not be** in
    their pleasures". The form is ኢ + the imperfect of **ሀለወ**
    (n15: "to be, exist", 96× canon), ours writing ሐ for ሀ. No
    banquet stands in the form. Counter-gloss available: **"that
    they should not be" (n15) — MEDIUM, top of band** (the ሐ/ሀ step
    stated; the mechanism is batch 41 flag 8's). Removed gloss
    begins: "subst., plerumque m., [amh. ምሳ] Pl. ምሳሓት, epulae
    lautae, convivium: πότος…".
15. **ይጌሥጾሙ (1 token: 2M 18:4, item 1's neighbouring verse) — "he
    chastises them" wearing the entry for አፍ "mouth".** Its live
    gloss (route `dillmann_body`, entry n5952) is the text of
    **አፍ** (n5952: "subst., m., Pl. አፈው, Pl. Pl. አፈዋት [פֶּה…] os
    (oris)"). The form is the imperfect of **ገሠጸ** (n8354: "I,2…
    castigare: መኑ፡ ይጌሥጾ፡ ሊተ፡ ለልብየ — who **will chastise** my
    heart for me" — the unsuffixed form presented in the entry's own
    citation; ours writes ሥ for the headword's ሠ) with the 3pl
    suffix: "ሶበ ይጌሥጾሙ በመዓቱ — when **he chastises them** in his
    wrath". No mouth stands in the clause. Counter-gloss available:
    **"he chastises them" (n8354) — HIGH** (the form stands in the
    right entry's citation; the ሥ/ሠ spelling is the corpus's
    regular interchange). Removed gloss begins: "subst., m., rarius
    fem., Pl. አፈው, Pl. Pl. አፈዋት [פֶּה, فُوهٌ…] os (oris)…".
16. **ትዕቢቱ (2 tokens: 1M 29:4, item 15's verse; 2M 12:13) — "his
    pride" wearing the entry for መንጸፍ "bed, mat".** Its live gloss
    (route `dillmann_body`, target መንጸፍ, entry n5300) is the text
    of **መንጸፍ** (n5300: "subst., m. et fem., Pl. መናጽፍ, stratum,
    lectus, stragulum"). Both occurrences read "his pride": "ወበእንተ
    ትዕቢቱ ለፈርዖን — and **because of Pharaoh's pride**" (1M 29:4,
    item 15's own clause); "ወእምብዝኃ ትዕቢቱ — and from the abundance
    of **his pride**" (2M 12:13). The form is **ትዕቢት** (n7165:
    "subst., fem. et m., superbia, insolentia, arrogantia", 10×
    canon) in construct with the 3ms suffix. No bedding stands in
    either clause. Counter-gloss available: **"his pride" (n7165) —
    HIGH**. Batch 42's dossier flagged the sister form በትዕቢትከ
    "in your pride" on the same lexeme. Removed gloss begins:
    "subst., m. et fem., Pl. መናጽፍ et መንጸፋት, stratum, lectus,
    stragulum: στρωμνή Hez. 27,7…".
17. **ሠራዊቱ (3 tokens: 1M 13:22; 1M 28:36; 1M 29:4, item 15's
    verse) — "his army" wearing the entry for ተስዕረ "to be
    dissolved".** Its live gloss (route `dillmann_body`, entry
    n2989) is the text of **ተስዕረ** (n2989: "III,1 dissolvi,
    discindi… solvi, aboleri, abrogari"). All three occurrences
    read "his army": "ወሠራዊቱ አውየውክሙ — **and his army** pursued
    you" (1M 13:22); "ተዘርዉ ሠራዊቱ — **his army** was scattered"
    (1M 28:36); "አሥጠሞ እግዚአብሔር ምስለ ሠራዊቱ — God drowned him
    **with his army**" (1M 29:4). The form is **ሠራዊት** "army,
    host" (19× canon) with the 3ms suffix. No dissolving stands in
    any of the three clauses. Counter-gloss available: **"his army"
    — MEDIUM, top of band** (stated limit: no headword row for
    ሠራዊት was located in the CSV in this pass — the lexeme stands
    in the index's body text only; the counter rests on the canon
    attestation and all three clauses). Removed gloss begins:
    "III,1 dissolvi, discindi: ይሰዐር፡ ተዋስቦ፡ (matrimonium)…".
18. **ወኢያሠነዩ (1 token: 1M 29:5, item 15's neighbouring verse) —
    "and they did not do well" wearing the entry for ጼተሎ
    "inebriating drink".** Its live gloss (route `dillmann_body`,
    entry n9352) is the text of **ጼተሎ** (n9352: "subst. potus
    quidam inebrians, (ut zythum, sicera)"), whose own citation
    contains our exact string ("ወኢያሠነዩ፡ ሎቱ፡ Hos. 8,4"). Our
    clause: "እንዘ ነገሥት ወመኳንንት ወኢያሠነዩ በኵሉ ዘሢሞሙ ወአንገሦሙ ከመ
    ይግበሩ ፈቃዶ — while kings and princes — **and they did not do
    well** in all that he appointed them — and he made them king,
    to do his will". The form is ወ + ኢ + the 3pl imperfect of
    **አሠነየ** (n1872: "II,2 pulchrum reddere, ornare, exornare,
    comere, mundare" — the causative of ሠነየ "to be good,
    beautiful", n1870/1871). No drink stands in the clause.
    Counter-gloss available: **"and they did not do well" (n1872)
    — MEDIUM, top of band** (the exact string is attested at
    Hos. 8:4 in the worn entry's own citation, where the verb is
    this stem; the rendering of the causative in this clause is
    context-fixed — stated plainly). Removed gloss begins: "subst.
    potus quidam inebrians, (ut zythum, sicera al.)…".
19. **ወየሀብዎሙ (2 tokens: 1M 29:5, item 15's neighbouring verse;
    3M 1:14) — "and he gives them" wearing the entry for ፃእፃእ
    "embryo; expenses".** Its live gloss (route `canon_stem`, target
    የሀብዎሙ, entry n6882) is the text of **ፃእፃእ** (n6882: "subst.
    (m.), sing. et coll., abortus, embryo, fetus… sumtus, expensa,
    impensae"), whose citation contains the string የሀብዎሙ
    ("የሀብዎሙ፡ እምቤተ፡ ንጉሥ፡ ለፃእፃኦሙ፡ 2 Esr. 6,4 — **they give
    them** from the king's house for their expenses"). Both corpus
    occurrences read "and he gives them": "ወየሀብዎሙ ዓሰቦሙ — **and
    he gives them** their wages" (1M 29:5); "ወየሀብዎሙ አሰበ —
    **and he gives them** wages" (3M 1:14). The form is ወ + the
    imperfect of **ወሀበ** (n6398: "I,1… Imperf. ይሁብ, dare", 38×
    canon) with the 3pl suffix. No embryo and no expense-account
    stands in the form. Counter-gloss available: **"and he gives
    them" (n6398) — HIGH**. Batch 43's dossier flagged the sister
    form ወይሁቦሙ on the same lexeme. Removed gloss begins: "subst.
    (m.), sing. et coll., abortus, embryo, fetus [cfr. צֶאֱצָאִים,
    ضِئْضِيءٌ proles] ἔκτρωμα…".
20. **አዕፅምቲሆሙ (4 tokens: 1M 3:22; 1M 10:4; 1M 10:5, item 12's
    neighbouring verse; 3M 9:33) — "their bones" wearing the entry
    for ወሰደ "to lead". OVERLAP: already flagged by batch 42's
    dossier (its flag list, 4 tokens); listed again because three of
    its verses fall inside this batch's sweep, and batch 42's apply
    has not yet run.** Its live gloss (route `fold_canon`, target
    አዕጽምቲሆሙ, entry n6593) is the text of **ወሰደ** (n6593: "I,1
    [fortasse primitus ponere, שִׁית, יָסַד] Subj. ይውስድ… ducere et
    ferre…, ducere"). All four occurrences read "their bones":
    "ምስለ አዕፅምቲሆሙ — with **their bones**" (1M 3:22); "ወበአይቲ
    ይትነሥኡ አዕፅምቲሆሙ ለምውታን — and by what will **the bones of the
    dead** rise?" (1M 10:5); "ተቀጥቀጡ አዕፅምቲሆሙ — **their bones**
    were crushed together" (3M 9:33); the grave context at 1M 10:4.
    The form is the plural of **ዐፅም** ("subst.… Pl. አዕፅምት, os
    (ossis)") with the 3pl suffix — the plural is presented in the
    entry itself. No leading stands in any of the four clauses.
    Counter-gloss available: **"their bones" — HIGH**. Entry number
    as read from the CSV in this pass: **n7417** (batch 42's dossier
    cited n7381 for the same flag; the apply pass should use the
    CSV-verified number). Removed gloss begins: "I,1 [fortasse
    primitus ponere, שִׁית, יָסַד] Subj. ይውስድ (Kuf. p. 155; Jsp.
    p. 334)…".
21. **ኃጢአቶሙ (5 tokens: 1M 20:4; 2M 12:4; 2M 15:12, item 7's
    neighbouring verse; 3M 4:22; 3M 9:30) — "their sins" wearing the
    entry for ሕብር "color". OVERLAP: already flagged by batch 44's
    dossier (its flag list, 5 tokens); listed again because
    2M 15:12 falls inside this batch's sweep, and batch 44's apply
    has not yet run.** Its live gloss (route `dillmann_body`, entry
    n757) is the text of **ሕብር** (n757: "subst., m. et fem., Pl.
    ሕበር et ሕብራት, color"). All five occurrences read "their
    sins": "ወይሠሪ ሎሙ ኵሉ ኃጢአቶሙ — and he will forgive them all
    **their sins**" (1M 20:4); "በእንተ ኃጢአቶሙ ዘገብሩ — because of
    **their sins** which they did" (2M 15:12); "ወይበክዩ ወአውይው
    በእንተ ኃጢአቶሙ — and they will weep and wail because of **their
    sins**" (3M 4:22); the same construction at 2M 12:4 and 3M 9:30.
    The form is **ኃጢአት** "sin" (43× canon) in construct with the
    3pl suffix. No color stands in any of the five clauses.
    Counter-gloss available: **"their sins" — MEDIUM, top of band**
    (as graded by batch 44; stated limit, theirs and this pass's: no
    headword row for ኃጢአት was sighted in the CSV — the counter
    rests on the canon attestation and all five clauses). Removed
    gloss begins: "subst., m. et fem., Pl. ሕበር et ሕብራት, color:
    ሕብሩ፡ እሳተ፡ ይመስል…".

Adjacency notes (verse-mates and near forms, not flags):
**ምዎሙ** (1 token at 2M 10:17, gloss NULL, route `artifact_split` —
item 10's split-off object suffix, standing between አሕመ and
ወፄወውሙ; the tail dossier's reading "afflicted them" rides on it;
it is left unglossed here, the batch-41 ኖሙ pattern); **ለመቅሠ** and
**ፍቶሙ** (2M 18:3, item 1's verse — a split pair carrying
`kit_ruling_artifact` notes that compose ለመቅሠፍቶሙ "for their
punishment", መቅሠፍት n3289; settled as artifacts, correct);
**ሰጊደ** (3 tokens, gloss NULL, route `unresolved`, at 1M 4:19 five
positions after item 3 — it stands in no residue list and awaits an
express word; untouched by this batch); **ጽኡ**, **ሌሳ**, **ምተ** (the
segmentation targets of items 2, 5 and 12 — ጽኡ has no gloss row at
all in the layer; ሌሳ and ምተ are gloss-NULL rows; the recorded parses
yield no gloss, which is why the items hold); **አምዕዖሙ** (1M 15:18,
item 13's verse, glossed from አምዕዐ n1517 by segmentation — item
14's lexeme with the 3pl suffix, correct); **አድኅኖቶሙ** and
**ያምዕዕዎ** (1M 15:18, gloss NULL — item 13's and item 14's wider
families, untouched).

**Open questions, not flags.** (a) **አቃቤሁ** (1M 13:16, item 4's
neighbouring verse): "እስመ አቃቤሁ አንተ ለኵሉ ዓመፃ ወጹግ — for you are
the keeper of all iniquity and perversity". Its live gloss (route
`segmentation`, target አቃቤ, entry n15) is the text of **ሀለወ**
(n15, "to be") — which cannot be the sense of the clause — but no
counter-reading could be verified in this pass: አቃቤ has no
Dillmann headword and no body hit in the index (canon 0×), and the
"keeper/guardian" reading, though it fits the clause and the word is
a known divine epithet in the wider tradition, rests on context
alone here. Named as an open question rather than a flag; it is NOT
settled by any ruling in this batch. (b) **ፈንዎቶሙ** (1M 29:3, item
15's neighbouring verse): "እስመ በትዕቢቱ ዓበየ ፈንዎቶሙ ለሕዝብ ከመ
ኢይትቀነዩ — because in his pride he grew great, ፈንዎቶሙ the people,
so that they would not be enslaved". Its live gloss (route
`dillmann_body`, entry n9154) is the text of **ጸልዐ** "to hate" —
which a ፈ-initial form cannot wear — but no counter-gloss is
verified: the plausible reading, ፈነወ (n10022, "mittere, to send";
the same verse's ፈነዎሙ "he sent them" stands a few words earlier)
behind a ነ/ን metathesis and a -ቶሙ suffix shape, is two unproven
steps. Named as an open question, not a flag. (c) **በቅብዕ** (1M 1:23,
item 2's neighbouring verse): "ፃሕለ ብሩር ዘግቡር በቅብዕ ሰንዳሊ — a
silver image, made በቅብዕ of sandal(wood)". Its live gloss (route
`dillmann_body`, entry n1912) is the text of **መሥዋዕት** "sacrificium"
— the ቅብዕ lexeme could not be verified in this pass (ቅብእ n3432 is
"oleum", batch 41 item 4, and no reading of በቅብዕ here — "with the
offering of", "with the oil of" — could be carried to proof). Named
as an open question, not a flag.

---

## 1. ንጉፋነ — 2M 18:3 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch
current). Live row: gloss NULL, route `unresolved`, target NULL.

The verse: "ወበእንተዝ የዓብዱ ቢጾሙ እስመ አልቦ ሳሕት ለሞቶሙ ወኢኀይል
ለመቅሠ ፍቶሙ ወበፃማሂ ኢኮኑ ንጉፋነ እስመ ሀለዎሙ ይቁሙ ቅድመ ምኵናኑ
ለእግዚአብሔር — and in thirst they were not ንጉፋነ, for they were
standing before the judge of the LORD". Tail dossier (batch_current,
adopted): a derivation from **ነገፈ** I,1 "shake off, cast off"
(Dillmann n5234) is morphologically suggestive, but no nominal form
ንጉፋነ is attested there or elsewhere located, the plural/subject
agreement is unproven, and the bulk-run one-edit targets (ንጉሥነ,
ንጉፋት) are two and non-unique. The exact string is canon 0×, with
no Dillmann headword or body hit (verified in this pass).
**Missing evidence, stated exactly:** an attestation of the nominal
form ንጉፋነ (or of a proven nominal pattern from ነገፈ with this
shape) anywhere in the lexicon or canon. Context alone cannot carry
a gloss.

## 2. ንጽኡ — 1M 1:24 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch
current). Live row: gloss NULL, route `segmentation`, target ጽኡ.

The verse: "ወይቤሎሙ ለገነውቱ ንጽኡ ሀብዎሙ ይብልዑ አማልክትየ እምነ
ዝቡሕየ — and he said to his priests: ንጽኡ — give them to eat of my
gods from my sacrifice". Tail dossier (batch_current, adopted): the
live layer records only a segmentation "unique parse ን + ጽኡ", but
ጽኡ has no gloss row at all in the layer, so the parse yields no
gloss; whether ንጽኡ is a 1pl form of ወጽአ "go out" or an
imperative-shaped form cannot be proven from this single occurrence,
and the bulk-run one-edit targets are ten and non-unique. The exact
string is canon 0×, no Dillmann headword or body hit (this pass).
**Missing evidence:** a glossed ጽኡ, or a lexicon attestation of the
form or its stem in this shape.

## 3. አሊለክሙ — 1M 4:19 (1 token)

**SETTLED — carries a segmentation artifact text; no recommendation,
no change proposed.** Live row: route `segmentation`, target ሊለ,
gloss "Split-word artifact: አክ + ሊለ = አክሊለ, 'crown' (Dillmann
n5991)", 1 token.

The verse: "አሊለክሙ አንተ ወአማልክቲከ እለ ታመልኮሙ ወትሰግዱ ሎሙ
ኃዲገክሙ ሰጊደ ለእግዚአብሔር ዘፈጠርክሙ — አሊለክሙ, you and your gods
whom you worship and bow down to, having forsaken worship of God
who created you". The form stands verse-initial with the grid's
spelling, spot-checked in the TEI (LIT1819Maccab.xml) in this pass.
The layer's recorded analysis reads the token as the tail of
አክሊለ "crown" (n5991) carrying the 2pl suffix — "your crown" — and
that artifact note, not a rendering, is what the row carries. No
tail dossier exists for this form (it never entered the tail queue
as an open item, the row being non-null), and this pass located no
evidence that contradicts the recorded analysis. It is reported
settled for the walk's purposes, with the nature of its gloss stated
plainly: an artifact explanation, not a display rendering.

## 4. አሌለለ — 1M 13:17 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch
current). Live row: gloss NULL, route `unresolved`, target NULL.

The verse: "አሌለለ አንተ ወእለ አስሐትከ በትምይንተሰ ትወርዱ ኅቡረ ውስተ
ሙስና — አሌለለ, you and those who led you astray, in your
presumption you will go down together into corruption". Tail
dossier (batch_current, adopted): no Dillmann headword አሌለለ/አለለ
was located; the nearest attested stems (ሐለለ "be burning", n495;
አሕለለ II,1 "scorch, burn", n496) establish no sense verse-initially
here, and the bulk-run one-edit targets are thirteen and
non-unique. The exact string is canon 0×, no headword or body hit
(this pass). Its verse-mate አሊ (1M 13:18, route `name`, glossed
"woe") shows the lament frame, but a woe-reading for አሌለለ itself
would be context inference alone. **Missing evidence:** any lexicon
attestation of the form or of a stem አለለ/አሌለለ in a sense that
fits the verse-initial slot.

## 5. አሌሳ — 1M 12:22 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `segmentation`, target ሌሳ.

The verse: "አሌሳ በዕለተ ደይን ላቲኒ ወለአማልክቲሃ እለ ታፈቅሮሙ
ወተሐቀፎሙ ወምስሌሆሙ ትወርድ ውስተ ሲኦል — አሌሳ, in the time of Latin
judgment, and her gods, whom she loves and embraces, and with them
she will go down into Sheol" — the lament over Jerusalem (the next
verse: "እሌለኪ ወለተ ኢየሩሳሌም — woe to you, daughter of Jerusalem").
Tail dossier (batch 15, adopted): the live layer records only a
segmentation "unique parse አ + ሌሳ", but ሌሳ itself has no gloss row
and no Dillmann headword ሌሳ/ሊሳ was located, so the parse yields no
gloss; whether the form is a name, a vocative cry, or a verb cannot
be proven from this single occurrence, and the bulk-run one-edit
targets are nineteen and non-unique. The exact string is canon 0×
(this pass). **Missing evidence:** a glossed ሌሳ, or any attestation
separating the name / vocative / verb readings.

## 6. አሐሥም — 3M 1:6 (1 token)

**SETTLED — "do evil to, harm", route `pace_high`** (tail batch 15,
HIGH; adopted, not re-derived). Live row verified in this pass:
gloss "do evil to, harm", 1 token.

Tail dossier (batch 15): lexicon attestation for the form itself —
**አሕሠመ** II,1 (Dillmann n602: "turpiter vel prave agere,
malefacere; malefacere vel maledicere alicui, vim vel injuriam
afferre alicui") cites this exact imperfect shape ("ኢያሐሥም
እግዚአብሔር Zeph. 1:12"; "አሕሠሙ ለቀቲሎቱ Gen. 37:18"). Form = the
regular 1sg imperfect prefix አ- + the stem ሐሥም of that causative:
"I will do evil to / harm". The verse (God speaking): "እስመ አነ
አሐሥም ልቦሙ ወአጠዊ ሕሊናሆሙ — because **I will harm** their hearts
and twist their thoughts" — the parallel አጠዊ "I twist/pervert"
(now glossed by Kit's ruling) and the object ልቦሙ fit the attested
sense exactly. Nothing in the lexicon evidence visible to this pass
contradicts the tail grade.

## 7. አሐሰዩ — 2M 15:11 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `unresolved`, target NULL.

The verse: "ወይሬእዩ እለ አሐሰዩ መጻሕፍተ እንዘ ይብሉ ኢይትነሥኡ ምውታን —
and they will see those who አሐሰዩ the books, while they say: the
dead will not rise". Tail dossier (batch 15, adopted): the nearest
Dillmann stem, **ሐሰየ** I,1 (n707: "fricare, confricare, terere —
to rub", e.g. ወሐሰዩ በእደዊሆሙ Luc. 6:1), is attested in the shape
ሐሰዩ **without** the initial አ- of this form, and "rubbing books"
establishes no sense for the resurrection-denial clause; ሐሠየ
"gaudere" (n613–614) is a different sibilant and equally unproven
here. No proven segmentation of አ- + ሐሰዩ survived, and the
bulk-run one-edit targets are four and non-unique. The exact string
is canon 0× (this pass). **Missing evidence:** an attestation of the
አ-initial shape, or of any stem in this form whose sense fits the
clause.

## 8. አሐዜ — 2M 9:14 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `unresolved`, target NULL.

The verse is a series of divine titles each closed by ውእቱ "he is":
"አሐዜ ሥልጣነ ነገሥተ ውእቱ ወገፍታዒ መነብርት ኃያላን ውእቱ — አሐዜ of the
authority of kings is he, and the cast-down-er of the thrones of
the mighty is he", followed at 9:15 by "exalter of the humble is
he, raiser of the fallen is he" (both glossed in this layer). Tail
dossier (batch 15, adopted): no Dillmann headword or body
attestation for አሐዜ or a stem ሐዜ was located; a connection to
አኅዘ "seize/hold" (cross-referenced at አሐዝ, n5430) would require an
unproven ዜ/ዝ spelling equation and gives no proven segmentation of
the final -ዜ, and the bulk-run one-edit targets are thirteen and
non-unique. The exact string is canon 0× (this pass). The title-slot
context alone cannot bank a gloss. **Missing evidence:** any
attestation of the form or stem, or a proven ዜ/ዝ equation for it.

## 9. አሐፅፅ — 1M 33:4 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `unresolved`, target NULL.

The verse: "ወበምድርኒ አሐፅፅ መዋዕሊሆሙ እስመ ኢዓቀቡ ትእዛዝየ ወአነሂ
እትመዓዖሙ — and on earth [I will] አሐፅፅ their days, because they did
not keep my commandment, and I am angry with them". Tail dossier
(batch 15, adopted): the clause invites a "shorten/cut short" sense
(compare **አኅፀረ** II,1, n4706: "decurtare, breviorem reddere",
Marc. 13:20), but አሐፅፅ is not that stem — consonants ሐ-ፅ-ፅ against
ኅ-ፅ-ር — and no Dillmann headword or body attestation for አሐፅፅ /
ሐፅፅ / ሐፀፀ was located (full index + entries search), and the
bulk-run one-edit targets (ተሐፅፅ, አሐንፅ, የሐፅፅ) are three and
non-unique with no proven segmentation. The exact string is canon
0× (this pass). **Missing evidence:** any attestation of the form
or its stem; a clause-invited sense is exactly the context-only
inference the discipline refuses to bank.

## 10. አሕመ — 2M 10:17 (1 token)

**SETTLED — "afflicted (them)", route `kit_ruling`** (tail batch
15's MEDIUM, applied at batch close under Kit's standing approval
of 2026-12-18; adopted, not re-derived). Live row verified in this
pass: gloss "afflicted (them)", 1 token.

Tail dossier (batch 15): stem attested, exact form unattested (caps
at MEDIUM). The causative **አሕመመ** is Dillmann n544, II,1 "dolore
afficere, affligere, vexare" (to afflict, make suffer), citing
suffixed forms of this shape (አሕመሞ, Jon. 4:8); root ሐመ/ሐመመ
n543, I,1 "morbo laborare, dolere, pati". The verse: "ወአምጽአ ፀር
ሕዝበ እኩያነ እለ አሕመ ምዎሙ ወፄወውሙ ለነገሥቶሙ — and the enemy
brought wicked people who **afflicted them** and captured their
kings" — the parallel plural verb ወፄወውሙ (flag 9) and the
hostile-agent context fix the affliction sense; the form itself is
a shortened causative shape not cited in Dillmann, so
stem + proven-affix HIGH does not fire. Its split-off object token
ምዎሙ stands gloss-NULL beside it (adjacency note above).

## 11. አምብዓ — 1M 22:7 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `unresolved`, target NULL.

The verse: "ሶበ ይትከዓው አምብዓ እጓለ ማውታ በውስቴትከ ከመ ኢትደንግፅ
በባሕር እሳት — when አምብዓ, the children of the dead, are poured into
you, so that you are not terrified by the sea of fire". Tail
dossier (batch 15, adopted): no Dillmann headword or body
attestation for አምብዓ or a stem ምብዐ/አምብዐ was located, and the
bulk-run one-edit targets (አምስብዓ, አርብዓ, አንብዓ) are three and
non-unique — አርብዓ "four" among them fits neither the syntax nor
the clause. No proven segmentation survived scrutiny. The exact
string is canon 0× (this pass). **Missing evidence:** any attestation
of the form or a stem ምብዐ in a sense the clause can carry.

## 12. አምተ — 1M 10:6 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `segmentation`, target ምተ.

The verse is a dialogue: "አምተ ዘዘራዕከ ኢይበቍልኑ ትብል ይበቍልኬ አንተ
ዘዘራዕከ — አምተ, what you sowed, will it not sprout? You say: it
will sprout, **you**, what you sowed". Tail dossier (batch 15,
adopted): the live layer records only a segmentation "unique parse
አ + ምተ", but ምተ itself is unglossed there and no Dillmann
headword ምተ was located, so the parse yields no gloss; the parallel
አንተ ("you") in the reply suggests a vocative or pronoun-like form,
but that is context inference alone, and the bulk-run one-edit
targets are thirty-six and non-unique. This pass adds one record
the tail dossier did not cite: አምተ also stands in the parsed
constructs list (`classes_parsed.json` constructs[104], stem አምት) —
but አምት is likewise unglossed, so the construct class cannot fire
(it needs the stem to carry a display-grade gloss). The exact
string is canon 0× (this pass). **Missing evidence:** a glossed ምተ
or አምት, or any lexicon attestation of the form.

## 13. አምኮቶ — 1M 15:18 (1 token)

**Recommendation: HOLD** (tail-adopted: unresolved, tail batch 15).
Live row: gloss NULL, route `unresolved`, target NULL.

The verse: "ወተሐከዩ አምኮቶ ለእግዚአብሔር ደቂቀ እስራኤል በንጹሕ — and
the children of Israel rebelled አምኮቶ against God in purity(?)".
Tail dossier (batch 15, adopted): the form stands between ተሐከዩ
("they rebelled"; glossed by Kit's ruling) and ለእግዚአብሔር, but no
Dillmann headword or body attestation for a stem ምከተ / አምኮተ /
ምኮት was located (full search of dillmann_entries.csv), and the
bulk-run one-edit targets አምልኮቶ and አምአቶ are non-unique and give
no proven segmentation or suffix analysis for the final -ቶ. The
exact string is canon 0× (this pass). **Missing evidence:** any
attestation of the form or stem, or a proven analysis of the final
-ቶ.

## 14. አምዕዑ — 1M 12:28 (1 token)

**SETTLED — "they provoked (to anger)", route `pace_high`** (tail
batch 15, HIGH; adopted, not re-derived). Live row verified in this
pass: gloss "they provoked (to anger)", 1 token.

Tail dossier (batch 15): unambiguous stem + proven affix —
**አምዕዐ** II,1 (Dillmann n1517: "ad iram concitare vel provocare,
irritare", Imperf./Subj. ያምዕዕ, citing Deut. 4:25; Ps. 73:11;
Isa. 1:4). Form = the perfect of that causative + the regular 3pl
subject suffix -ኡ. The verse (God speaking, in the Sodom/Gomorrah
indictment): "እስመ አምዕዑ ኪያየ ዘፈጠርክዎሙ — because **they provoked
me**, who created them", the object ኪያየ "me" following the verb.
The stem spelling matches the headword exactly except the regular
plural inflection. This pass's class search adds: አምዕዑ is a
recorded chain target (chainsB[152]) — its glossing already happened
in tail batch 15's apply, whose cascade fixpoint is the pace job's
record, not this batch's.

## 15. አሥጠሞ — 1M 29:4 (1 token)

**SETTLED — "He drowned him (Pharaoh)", route `pace_high`** (tail
batch 15, HIGH; adopted, not re-derived). Live row verified in this
pass: gloss "He drowned him (Pharaoh)", 1 token.

Tail dossier (batch 15): unambiguous stem + proven-affix analysis —
**አስጠመ** II,1 (Dillmann n3086: "demergere, submergere", root ሰጠመ
n3085), cited with object suffixes in the entry itself (አስጠምኮሙ
ወስተ ቀላይ, 2 Esr. 19:11; ያሰጥሞን ለኀጣውኢነ, Mich. 7,19). Form = the
stem አሥጠመ (ሥ spelling for the headword's ሰ, the regular sibilant
interchange) + the 3ms object suffix -ሞ. The verse is explicit:
"ወበእንተ ትዕቢቱ ለፈርዖን አሥጠሞ እግዚአብሔር ምስለ ሠራዊቱ ውስተ ባሕር
ኤርትራ — and **because of Pharaoh's pride, God drowned him** with
his army in the Red Sea" — the subject እግዚአብሔር follows the verb
and the suffix's referent is Pharaoh. Two of this verse's
verse-mates are flags above (ትዕቢቱ "his pride", flag 16; ሠራዊቱ
"his army", flag 17) — the clause that carries this settled item
currently reads with a mattress and a dissolving in it.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / status |
|---|---|---|---|---|
| 1 | ንጉፋነ | 2M 18:3 | HOLD | tail-adopted unresolved (tail current; ነገፈ n5234 derivation unproven — no nominal form attested) |
| 2 | ንጽኡ | 1M 1:24 | HOLD | tail-adopted unresolved (tail current; segmentation target ጽኡ has no gloss row; 10 non-unique one-edit targets) |
| 3 | አሊለክሙ | 1M 4:19 | — settled | carries a segmentation artifact text (አክሊለ "crown", n5991); not a rendering; no change proposed |
| 4 | አሌለለ | 1M 13:17 | HOLD | tail-adopted unresolved (tail current; no headword; nearest stems establish no sense; 13 non-unique targets) |
| 5 | አሌሳ | 1M 12:22 | HOLD | tail-adopted unresolved (tail 15; target ሌሳ unglossed, no headword; 19 non-unique targets) |
| 6 | አሐሥም | 3M 1:6 | — settled | "do evil to, harm", pace_high (tail 15, HIGH; n602 cites the exact imperfect shape) |
| 7 | አሐሰዩ | 2M 15:11 | HOLD | tail-adopted unresolved (tail 15; ሐሰየ n707 lacks the initial አ-; "rubbing books" carries no sense) |
| 8 | አሐዜ | 2M 9:14 | HOLD | tail-adopted unresolved (tail 15; no attestation; ዜ/ዝ equation unproven) |
| 9 | አሐፅፅ | 1M 33:4 | HOLD | tail-adopted unresolved (tail 15; አኅፀረ n4706 is a different stem; clause sense not bankable) |
| 10 | አሕመ | 2M 10:17 | — settled | "afflicted (them)", kit_ruling (tail 15, MEDIUM; አሕመመ n544 stem attested, exact form not) |
| 11 | አምብዓ | 1M 22:7 | HOLD | tail-adopted unresolved (tail 15; no attestation for form or stem ምብዐ) |
| 12 | አምተ | 1M 10:6 | HOLD | tail-adopted unresolved (tail 15; targets ምተ / አምት both unglossed; constructs[104] cannot fire) |
| 13 | አምኮቶ | 1M 15:18 | HOLD | tail-adopted unresolved (tail 15; no attestation; final -ቶ unanalysed) |
| 14 | አምዕዑ | 1M 12:28 | — settled | "they provoked (to anger)", pace_high (tail 15, HIGH; አምዕዐ n1517 + proven 3pl suffix) |
| 15 | አሥጠሞ | 1M 29:4 | — settled | "He drowned him (Pharaoh)", pace_high (tail 15, HIGH; አስጠመ n3086 + proven 3ms suffix) |

No item in this batch carries a new recommendation: five are
already settled and ten are adopted HOLDs, so **no ruling on a batch
item changes any total**. Landing-base arithmetic (verified live
above): the batch settles **zero** new rows — the live base stands
at **4,889 forms / 13,801 tokens** before and after any ruling on
these fifteen, and no recorded chain target is newly glossed by this
batch, so no cascade is expected. The live-error flags at the head
of this file — ገብርክሙ (2 tokens), ኢይትነሥኡ (5), በመዓቱ (4), ትብል
(8), ወኮንከ (1), ፍቅሮሙ (1), ከናፍሪሃ (1), አጥፍኦሙ (1), ወፄወውሙ (1),
ወቀሠፍዎሙ (2), አዕይንቲሁ (3), ዘዘርዓ (1), ወአድኅን (1), ኢየሐልዉ (1),
ይጌሥጾሙ (1), ትዕቢቱ (2), ሠራዊቱ (3), ወኢያሠነዩ (1), ወየሀብዎሙ (2),
አዕፅምቲሆሙ (4), ኃጢአቶሙ (5); **twenty-one flags, 50 tokens in all** —
are replacement-only and change no totals. Ten of the flag
counter-glosses carry HIGH-grade evidence (በመዓቱ n1522, ትብል
n3743, ፍቅሮሙ n9941, ከናፍሪሃ n6263, ወፄወውሙ n9763, ወቀሠፍዎሙ n3284,
አዕይንቲሁ n7297, ይጌሥጾሙ n8354, ትዕቢቱ n7165, ወየሀብዎሙ n6398,
አዕፅምቲሆሙ n7417 — eleven counting the overlap flag 20); the
remaining ten are graded MEDIUM, top of band, and are labeled as
such in their entries (ገብርክሙ, ኢይትነሥኡ, ወኮንከ, አጥፍኦሙ, ዘዘርዓ,
ወአድኅን, ኢየሐልዉ, ሠራዊቱ, ወኢያሠነዩ, ኃጢአቶሙ). Two flags repeat
earlier batches' flags whose applies have not yet run — አዕፅምቲሆሙ
(batch 42) and ኃጢአቶሙ (batch 44) — and are marked as overlaps in
their entries; a correction ordered here and there must land once,
not twice. Adjacency items ride with the batch for Kit's awareness,
none of them settled by any ruling here: ምዎሙ, item 10's split-off
suffix; ለመቅሠ + ፍቶሙ, the settled artifact pair in item 1's verse;
ሰጊደ, gloss-NULL in item 3's verse and awaiting an express word;
ጽኡ / ሌሳ / ምተ, the unglossed segmentation targets under items 2,
5 and 12; and the three open questions stated above the items,
አቃቤሁ, ፈንዎቶሙ and በቅብዕ.

---
RULED by Kit 2026-12-19 01:22 PT: "Proceed with batch 48 as recommended and correct the flagged errors" — the batch settles no new rows (all 15 forms already tail-covered: 5 settled, 10 holds stay open); its 21 flagged-error corrections approved. Overlaps noted: ኃጢአቶሙ also flagged by batch 44 (apply once); አዕፅምቲሆሙ also flagged by batch 42 with an entry-number disagreement (n7381 vs n7417) to resolve against the lexicon before apply. Apply is combined with batches 42-49 into one transaction (Kit's larger-batch ruling, 2026-12-19).
