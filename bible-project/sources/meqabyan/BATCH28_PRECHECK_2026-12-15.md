# Batch 28 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 27, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 28 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 108 (batch 27, indices
103–107 — ሠርጕሰ, ሠናይትሰ, ሠዓርክዎ, ሥራናይ, ሥርናይሰ — has been ruled and applied,
and the ምግባርኪ extension with it), checking every candidate against the live
layer read-only (`bible_v2.db`, `mode=ro`). (The Lampy study copy named in
older passes, `bulk_layer2_variants.json`, is not present on the host; the
local `BULK_RUN_2026-12-14.json` is the same list the batch-25, 26 and 27
walks used, and its indices 92–96, 97–101 and 103–107 reproduce batches 25,
26 and 27 exactly, which cross-checks the numbering.) **No skip was needed**:
indices 108–112 — ሥጋነሰ, ሥጥጣ, ረስየ, ረውየት, ራውያን — are all one-token forms,
all currently null-gloss in the layer, all route `unresolved` with recorded
target NULL. The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ
are not in this stretch of the list and were not passed; neither of the two
known split-word pairs awaiting their own rulings (ትእም + ርተ at 3M 1:13,
ወፈ + ጠሮ at 3M 4:10) is in this stretch either — but item 5 *is* a split-word
pair of a new find (ወሳም + ራውያን at 2M 14:1), presented there for its own
artifact ruling as part of this batch. Live glossed totals verified before
the walk: **4,124 forms / 13,034 tokens** (null-gloss residue 5,152 forms /
9,260 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline is the
standing 176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target, so no
recorded-target chain can fire for any of them; none is a recorded construct
of a glossed stem (item 1 is a suffixed stem + enclitic, item 4 a derived
n. act., items 2 and 3 verb forms, item 5 an artifact pair), so the
uncited-construct class cannot fire either. All five stay case-by-case for
ruling, at the grades stated. There is no hold in this batch. One chain
candidate internal to the batch is recorded at item 1: ወሥጋነሰ (2M 14:4), whose
recorded target is item 1's own form. The batch-27 cascade check is reported
in its own section below the flags: no chain or construct candidates exist;
the standing ምግባር- adjacency was re-verified and is recorded there.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.
Item 1 carries the topicalizing enclitic **-ሰ** ("as for"), as three of
batch 27's items did; the recommendation gives the plain stem gloss, with
the enclitic noted in the analysis and the ወአለሰ precedent ("and as for
(those who…)") named for the alternative shape.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords; the local `dillmann_index.json`
headword/body maps were also consulted — ሥጋነ body-maps to four entries'
citations only, ሥጥጣ and ራውያን map to nothing, which is itself evidence at
items 2 and 5); the corpus itself (`bible_v2.db`: `meqabyan_words` +
`verses` + `meqabyan_gloss`, read-only); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus; the
TEI spellings of all five items spot-checked — ሥጋነሰ and the ወሳም / ራውያን
spacing stand in LIT5840SecondEthioMaccabees.xml, ሥጥጣ at LIT1819Maccab.xml
line 298 and ረስየ in the same file, ረውየት in LIT5840 — as the grid has them);
the local study copy of `canon_forms.json` (`~/workspace/meqabyan-gloss-work/`,
82 canon files, 518,791 tokens) — reachable this pass, so canon attestation
counts are cited and were re-read from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Books 93 (items 2–3) are Ge'ez-only by Kit's ruling, so no draft
rendering is claimed for them; the 2 Meqabyan draft is cited at items 1, 4
and 5, whose verses it renders.

A note on the batch's shape: items 1 and 5 stand in the same two verses of
2 Meqabyan 14, the resurrection controversy — item 5's rejoined word names
the speakers of item 1's saying. Item 4 stands one verse after batch 27's
item 5 in the wheat-and-vine discourse, and its root is the previous verse's
verb. Item 2 stands in batch 27 item 3's chapter (1M 6, the Samuel–Saul
narrative), three verses before it; item 3 opens the giants chapter 1M 5.
Two HIGHs (items 1, 4), one HIGH of identification (item 5, an artifact
pair), two at MEDIUM, both at the top of the band. The flag haul is the
largest yet by tokens: eight wrong live glosses, 33 tokens, six of them
citation-word matches — and flag 2, at 14 tokens, is the largest single
wrong row any batch has found.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Eight flags, 33 tokens in all, in the five items' verses and their immediate
passages. Every row below was re-read from the live DB in this pass; all
carry non-null glosses, so any correction Kit orders **replaces** an existing
gloss and changes no totals. Repair is a ruling-batch matter, not part of
this pre-check. Six of the eight are the recurring citation-word class: the
form merely *occurs inside* the entry whose text it wears — flags 3, 6 and 8
wear entries whose own citations contain the flagged form itself, which
betrays the mechanism. Flag 1 is the ሐመደ class (batch 17): a homograph
wearing the wrong lexeme's entry, here with every one of its 14 tokens read.
Flag 5's counter-gloss is the one item in this section whose own grade is
below certainty, and it is labelled as such.

1. **ኢየአምኑ (4 tokens: incl. 2M 14:1, item 5's verse) — "who do not
   believe" wearing the "be dissolved / litigate" entry.** Its live gloss
   (route `dillmann_body`, entry n9974) is the text of **ተፋትሐ** (n9974:
   "III,3 solvi a se invicem , dissolvi , ኢይትፋትሑ፡ Job 41,8. litigare ,
   ኢትትፋታሕ፡ ምስለ፡ ኤጲስ፡ ቆጶሳት፡ Did. 9; **ኢይትፋትሑ፡ ምእመናን፡ በኀበ፡ እለ፡ ኢየአምኑ፡
   F.N. 43,9**…") — the entry's own F.N. citation contains our form, in a
   sentence about believers not litigating before unbelievers, which is
   how the match was made. The form is ኢ + የአምኑ, the negated imperfect of
   **አመነ** "to believe": "እለ ኢየአምኑ ትንሣኤ ምውታን — who do not believe in
   the resurrection of the dead". Canon: ኢየአምኑ itself 16×, የአምን 8×. No
   dissolving or litigating is in any of its verses. Counter-gloss
   available: "who do not believe" (አመነ family). Removed gloss begins:
   "III,3 solvi a se invicem , dissolvi , ኢይትፋትሑ፡ Job 41,8. litigare ,
   ኢትት".
2. **ነፍሰ (14 tokens: incl. 2M 14:3, the verse after item 1's) — "soul"
   wearing the verb "to breathe".** Its live gloss (route
   `dillmann_headword`, entry n5320) is the text of the verb **ነፍሰ**
   (n5320: "I,1 [נפשׁ ܢܦܫ نفس] spirare , flare , de vento: ፬ ነፋሳት፡ ነፍሱ፡…")
   — "to breathe, to blow (of wind)". The disclosure belongs with the
   flag, as at batch 27's flag 6: the string is a true homograph and the
   lexicon's filing is divided — Dillmann's headword for this spelling is
   the verb, and the noun's headword is spelled **ነፍስ** (n5324: "subst. ,
   fem. et m. , Pl. ነፍሳት፡ **anima , animus , halitus , spiritus**…").
   What removes the doubt is the corpus: **all 14 tokens were read in
   this pass, and every one is the noun** — idols "which have no soul"
   (አልቦሙ ነፍሰ, 1M 4:22; 2M 7:2), "murder of a human soul" (ቀቲለ ነፍሰ ሰብእ,
   1M 17:5), "to destroy many souls" (1M 24:22), "the hungry soul"
   (1M 28:22), God "brought forth a soul" at a resurrection (1M 8:17),
   "the resurrection of soul and flesh" (ትንሣኤ ነፍሰ ወሥጋ, 2M 16:13),
   the earth that "sprouts soul and flesh" (2M 16:8), "save the soul of
   the Hebrew" (3M 7:5), "the journey of the soul… if the soul is
   righteous, if the soul is sinful" (3M 9:4, three tokens), "every soul
   of life" (3M 10:5), and item 1's own argument: "for the **soul**, if
   the flesh dies, does not die" (2M 14:3). No token is the verb "he
   breathed". Counter-gloss available: "soul" (n5324). Removed gloss
   begins: "I,1 [נפשׁ ܢܦܫ نفس] spirare , flare , de vento: ፬ ነፋሳት፡ ነፍሱ፡
   (v. pro ይነ".
3. **ለመንግሥቱ (1 token: 1M 6:22, item 2's verse) — "for his kingdom"
   wearing the "comprehended, ready at hand" entry.** Its live gloss
   (route `dillmann_body`, entry n8460) is the text of **ጉቡእ** (n8460:
   "(passim ጕቡእ፡) part. comprehensus , ጉቡእ፡ በእድ፡ vel ጉቡአ፡ እድ፡
   πρόχειρος…"). The form is ለ + መንግሥቱ, the suffixed form of **መንግሥት**
   "regnum" (n5194) — batch 26 corrected this word's prefixed sister
   (በመንግሥቱ "in his kingdom") and batch 27 its bare form (መንግሥቱ "his
   kingdom"); the ለ- form still wears a stranger's entry: "ሑር ሥጥጣ
   ለመንግሥቱ — go, tear away, for his kingdom". Nothing is comprehended or
   at hand in the verse. Counter-gloss available: "for his kingdom"
   (n5194). Removed gloss begins: "(passim ጕቡእ፡) part. comprehensus ,
   ጉቡእ፡ በእድ፡ vel ጉቡአ፡ እድ፡ πρόχειρος pr".
4. **ወቀብዖ (1 token: 1M 6:23, the verse after item 2's) — "and he
   anointed him" wearing the "minium, red ochre" entry.** Its live gloss
   (route `dillmann_body`, entry n131) is the text of **ህጕሬ** (n131:
   "subst. : minium , rubrica : **ወቀብዖ፡ በህጕሬ**፡ (var. ኅጉሬ፡, ሂጉሬ፡,
   ሄጎሬ፡) ወሤረዮ፡ καταχρίσας μίλτῳ Sap. 13,14…") — the entry's own citation
   contains our form, in a Wisdom sentence about smearing an idol with
   red pigment, which is how the match was made. In our verse the form
   is ወ + ቀብዖ, the perfect of **ቀብአ** "to anoint" (n3429): "ወቀብዖ
   ለዳዊት ወልደ እሴይ — and he anointed David, the son of Jesse", the
   anointing item 2's charge leads to. No pigment is in the verse.
   Counter-gloss available: "and he anointed him" (n3429). Removed gloss
   begins: "subst. : minium , rubrica : ወቀብዖ፡ በህጕሬ፡ (var. ኅጉሬ፡, ሂጉሬ፡,
   ሄጎሬ፡) ወሤረዮ፡ ".
5. **ተዓበየ (5 tokens: 1M 5:1, 5:2, 5:3, 13:7; 3M 1:2) — "he magnified
   himself" wearing the reciprocal "resist one another" entry.** Its
   live gloss (route `fold_dillmann`, recorded target ተኣበየ, entry
   n5649) is the text of **ተኣበየ** (n5649: "III,3 sibi invicem
   repugnare , se invicem aspernari : ይትኣበዩ፡ በበይናቲሆሙ፡ ἀλλήλοις
   ἀντίκειται Gal. 5,17") — the III,3 reciprocal of አበየ "to refuse"
   (n5647), reached by folding our form's ዓ to አ. The reciprocal sense
   is impossible in all five verses, whose subjects are singular and
   whose frames are greatness and pride: the Giant (5:1, item 3's
   verse), Nimrod (5:2), Nebuchadnezzar — "ወካዕበ ተዓበየ ናቡከደነፆር ወይቤ
   አልቦ ካልዕ ንጉሥ ዘእንቢሌየ — and again Nebuchadnezzar magnified himself
   and said: there is no other king besides me" (5:3) — the man who
   "ተዓበየ ላዕለ ፍጥረተ እግዚአብሔር ወገብረ በከመ ፈቀደ — magnified himself
   against God's creation and did as he pleased" (13:7), and the one
   who "ተዓበየ በሕሊናሁ — was great in his own thought" (3M 1:2). The form
   belongs to **ዐብየ** (n7158: "I,1 … crescere , magnum vel majorem
   fieri… **magnificari** : 2 Reg. 7,26; Ps. 19,5") — its በ is our
   form's second radical and its ዓ the first — and the ተዓበየ spelling
   itself is canon-attested (3×). Disclosure: the entry text on hand
   does not present the ተ- stem of ዐብየ by name; the counter-gloss
   rests on the root family, the canon attestation of the spelling, and
   the unanimity of the five verses. Counter-gloss available: "he
   magnified himself" (n7158 family). Removed gloss begins: "III,3 sibi
   invicem repugnare , se invicem aspernari : ይትኣበዩ፡ በበይናቲሆሙ፡ ".
6. **ወበአሐቲ (1 token: 1M 5:1, item 3's verse) — "and with one" wearing
   the "forum, court" entry.** Its live gloss (route `dillmann_body`,
   entry n6618) is the text of **ሙቃሥ** (n6618: "subst. , m. et fem. ,
   locus litigationis i.e. judicii , forum : ይመጽእ፡ አብ፡ ወወልድ፡ ወመንፈስ፡
   ቅዱስ፡ ከመ፡ ይኰንን፡ ሕያዋነ፡ ወሙታነ፡ በ፡ ፩ ዐውድ፡ **ወበአሐቲ፡ ሙቃሥ**፡ M.M.
   f. 2…") — the entry's own citation contains our form ("in one
   court"), which is how the match was made. The form is ወ + በ + አሐቲ,
   "and with one (fem.)": "ወበአሐቲ ፈጸንተ — and with one fever" (flag 7).
   **አሐቲ** is the feminine of አሐዱ "one" (n5433), 184× in canon. No
   court is in the verse. Counter-gloss available: "and with one"
   (n5433). Removed gloss begins: "subst. , m. et fem. , locus
   litigationis i.e. judicii , forum : ይመጽእ፡ ".
7. **ፈጸንተ (2 tokens, both 1M 5:1, item 3's verse) — a feminine noun,
   "fever", wearing the verb "to be sick".** Its live gloss (route
   `dillmann_body`, recorded target ሐመ, entry n543) is the text of the
   verb **ሐመ** (n543: ", rarius ሐመመ፡, I,1 [amh. ሐመ፡ et { አመመ፡}]
   Subj. ይሕመም፡ et plerumque ይሕምም፡ morbo laborare , aegrotare…") — and
   that entry's citations contain our form: "ተሐምም፡ **ፈጸንተ**፡ Luc.
   4,38", which is how the match was made. But ፈጸንተ is not the verb:
   in both its tokens it is a feminine noun in construct, the object of
   the preposition በ — "ወበአሐቲ ፈጸንተ — and with one ፈጸንተ" and "ወበይእቲ
   ንሰቲት ፈጸንተ ሞተ — and by that little ፈጸንተ he died", where ንሰቲት
   "little" is feminine in agreement with it. Dillmann has no headword
   for the noun; it survives in his citations, and they fix its field:
   at Luc. 4,38 it is the ailment of Simon's mother-in-law, where the
   Greek is πυρετῷ μεγάλῳ, a great fever; and the F.N. 50 sentence three
   entries quote in identical form — "አዝልፎ፡ ስካር፡ ያመጽእ፡ ኮብሰ፡ ወፈጸንተ፡
   ወቍስለ፡ አማዑት፡ ወሕበጠ፡ ናላ" (cited at n785 ሕበጥ, n1654 አምጽአ, n6186
   ኮብስ) — lists it among the ailments drunkenness brings: dizziness,
   sudden death, **ፈጸንተ**, wounds, and swelling of the belly. In 5:1
   the sequel is the same complex: the Giant's belly fills from his
   foot to his head, and he dies of the little ፈጸንተ. **The flag itself
   is certain** — a noun is wearing a verb's entry text by citation-word
   match — **but the counter-gloss is MEDIUM-grade**, resting on
   citation contexts, not on a headword: no lexicon on hand presents
   the word. Counter-gloss proposed: "fever" (Luc. 4,38 context; F.N.
   50 ailment list). Removed gloss begins: ", rarius ሐመመ፡, I,1 [amh.
   ሐመ፡ et { አመመ፡}] Subj. ይሕመም፡ et plerumque ይሕምም".
8. **ወመሬት (5 tokens: incl. 2M 17:5, item 4's verse) — "and earth"
   wearing the "sling" entry.** Its live gloss (route `dillmann_body`,
   entry n6888) is the text of **ሞፀፍ** (n6888: "(minus bene ሞፃፍ፡),
   rarius ሞፀፍት፡, subst. , Pl. መዋፅፍት፡ funda : ሞፀፍተ፡ እብን፡ Jud.
   20,16…") — "a sling". The form is ወ + መሬት, of **መሬት** (n1224:
   "subst. … **terra** omnis generis… **pulvis terrae , humus , γῆ**
   Gen. 3,19") — Kit's batch-24/25 word family (ምሬተ "dust"): "ረውየት
   ሐመድ ወመሬት — the watering of dust and earth" (item 4's verse). No
   sling is in any of its verses. Counter-gloss available: "and earth"
   (n1224). Removed gloss begins: "(minus bene ሞፃፍ፡), rarius ሞፀፍት፡,
   subst. , Pl. መዋፅፍት፡ funda : ሞፀፍተ፡ እብን".

Adjacency notes (unglossed verse-mates and near forms, not flags):
ወፈሪሳውያን (2M 14:1, null-gloss) and ወሰዱቃውያን (segmentation analysis,
null-gloss) are item 5's list-mates — unglossed, nothing to correct.
ወሥጋነሰ (2M 14:4) is item 1's doublet and chain candidate, treated at
item 1. ወያረውያ (2M 17:4, segmentation analysis, null-gloss) is item 4's
root in the causative, treated at item 4; its verse-mate ዘያሠቅያ is the
pace lane's recorded MEDIUM "that waters/irrigates the earth" (tail
batch 2, in progress), not a flag. ንዮሙ (1M 6:22) already carries an
artifact_split row. Verse-mates checked and **not** flagged: የኃዝነኒ
(2M 14:1, kit_ruling_variant — a Kit-ruling row, stands by the batch-26
precedent); ወያቴክዘኒ and ወይቀልየኒ (2M 14:1, n3224 entry dumps — the
entry's transferred sense, urere "to burn, to vex", fits the verse's
grief frame and no contradicting headword was found; their morphology
is not fully explained here and no counter-lexeme is proposed, so no
flag is made); ፈድፋደ (brief, "excess, surplus of", own family);
እለ (brief, correct); ትንሣኤ (n4810, own headword, grain); ነፍሳቲነ
(dillmann_body_ambiguous, null-gloss). ረዓይታዊ (1M 5:1, kit_ruling "the
Giant", stands); ንሰቲት (Kit's class gloss "a little (while)", stands —
at 5:1 it modifies flag 7's noun adjectivally); ይምላዕ (fold_canon,
null-gloss); እምእግሩ (segmentation, null-gloss). ወእቱሰ (1M 6:22,
dillmann_body_ambiguous, null-gloss); ብዙኅ (n4102, own headword, grain);
ወለእንስሳሂ (canon_stem dump, own family). ሐመድ (2M 17:5, n593 — the
"dust" of batches 17–18, own lexeme, grain); ወይትሊዓል (kit_ruling_variant,
stands); መልዕልተ (n430, own); ወትፈሪ (segmentation onto ትፈሪ of ፈረየ
n9917, null-gloss); በአምጣነ (segmentation, null-gloss). Split-word
pairs noticed among unglossed forms in these verses: **one — item 5
itself** (ወሳም + ራውያን, 2M 14:1); no other adjacent pair of non-words
presents as one word split in two.

Cascade check against batch 27 and the ምግባርኪ extension (Kit's class
approval, 2026-12-15): the forms batch 27 glossed (ሠርጕሰ, ሠናይትሰ, ሠዓርክዎ,
ሥራናይ, ሥርናይሰ — all verified live as kit_ruling rows: "adornment",
"goodness", "I removed him", "wheat", "wheat") and the extension's
ምግባርኪ (verified live: "your deeds", kit_ruling) were checked three ways.
(a) Recorded-target chains in the live layer: **no** unglossed row records
any of the six as its target. (b) The bulk lists (medium, low,
still_unresolved): **no** entry outside the batch-26/27 items' own records
names any of the six as a candidate target (the single string hit is the
medium record of ምግባሪኪ itself, whose candidate list names its batch-mate
ምግባርኪ — already glossed, not a new candidate). (c) Uncited constructs:
the one shape-match, **ሠናይት** (1 token, null-gloss, route `segmentation`,
recorded target ሠናይተ), is **not** a construct of a batch-27 form — it is
the bare stem relative of batch 27's item 2 (ሠናይትሰ), and its recorded
target ሠናይተ has no row in the layer at all (the ምግባሮ shape), so no
construct gain fires; it awaits the walk in its own right. **No cascade
candidates from batch 27 or the extension exist to report.** Standing
adjacency re-verified live in this pass, all still unglossed: ምግባሮሙ
(23 tokens, route `segmentation`, recorded target ምግባሮ — which has no
row in the layer, so no chain can fire for it), ምግባሪከ (14 tokens,
`unresolved`, target NULL), ምግባሪነ (1 token, `unresolved`, target NULL)
and ምግባሪክሙ (3 tokens, `segmentation`, recorded target ምግባሪከ — itself
unglossed, so no chain can fire through it). One chain candidate internal
to *this* batch is recorded at item 1 (ወሥጋነሰ, whose recorded target is
item 1's own form).

---

## 1. ሥጋነሰ — 2M 14:2 (1 token)

### Occurrence

**2M 14:2** — ወሳምራውያንሰ ይብሉ ሥጋነሰ ኢይትነሣእ እስመ ፀበለ ይከውን — "And the
Samaritans say: ሥጋነሰ shall not rise, because it will become dust."
The verse is the Samaritans' contribution to the chapter's resurrection
controversy: 14:1 has just divided the Jews into Samaritans (item 5's
rejoined word), Pharisees and Sadducees "who do not believe in the
resurrection of the dead", and 14:3 answers with the book's own
doctrine — the soul does not die when the flesh dies (flag 2). The
form stands a second time in the chapter, wearing the conjunction:
**2M 14:4** — ወሥጋነሰ ትትረአይ በኵሉ ወትከውን ሐመደ ወፀበለ እስመ አራዊት ይበልዕዋ
ወዕፄያትኒ ይበልዕዋ በውስተ መቃብር — "And ሥጋነሰ is seen everywhere, and
becomes ashes and dust, for beasts eat it, and trees eat it, in the
graves." The Wikisource 2 Meqabyan draft renders 14:2: "The Samaritans
say, '**As our flesh will become dust, it won't arise**'" — the draft
reads the form exactly as the analysis below does, topicalizer and
all.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሥጋሰ, ሥጋነ, በሥጋነሰ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 14:2.

### Evidence

Dillmann n2003: headword **ሥጋ**, "subst. , plerumque m. , Pl.
(signif. 2) ሥጋት፡ … **caro , vivi corporis σάρξ, σάρκες**: Gen. 41,2;
Gen. 41,19; Lev. 13,10; ሥጋ፡ ነፍስትከ፡ Prov. 5,11…" — "flesh", 187× in
canon, and standing bare in this very passage at 14:3 ("እመኒ ሞተ ሥጋ —
if the flesh dies"), glossed in the layer from this entry. The bulk
run's middle target is the form minus its last letter: **ሥጋነ** —
ሥጋ + the 1cp suffix -ነ, "our flesh" — and that suffixed stem is
itself attested: 8× in canon, and glossed in this layer (5 tokens,
route `segmentation`, recorded target ሥጋ, entry n2003). Our form adds
one element to that attested stem: the topicalizing enclitic **-ሰ**
("as for"), the particle batch 27's items 1, 2 and 5 all carry — the
Samaritans' saying is a topicalized denial, "as for our flesh, it
shall not rise", and the draft's rendering ("**As** our flesh…")
carries the topicalizer the same way. The witness's own usage
confirms the whole form inside the same argument: at 14:4 the
identical string with ወ- prefixed (ወሥጋነሰ) is the subject of the
flesh's fate in the graves, and that row's recorded target in the
layer is ሥጋነሰ itself (route `segmentation`, null-gloss) — so a
ruling here makes ወሥጋነሰ a recorded-target chain candidate at apply
time ("and our flesh", +1 form / +1 token beyond this batch's five).
The bulk run's other targets do not parse our string: ሥጋሰ (1× canon)
is the bare stem + enclitic with no suffix — it is our form *minus*
the ነ, a deletion, not a parse; በሥጋነሰ is our form with a prefix
added. The suffix the string actually carries is -ነ, and the speakers
fix its person: the Samaritans speak of their own flesh, against 14:3's
reply about the soul — "our flesh" is the saying's whole point.

### Analysis

*Attested:* the stem and its sense (n2003, headword; 187× canon;
glossed in this layer, and standing bare at 14:3); the suffixed stem
ሥጋነ "our flesh" (8× canon; glossed in this layer); the enclitic -ሰ
and its topicalizing function (batch 27, three items); the whole
string in this witness at 14:4 (as ወሥጋነሰ); the draft's "as our
flesh will become dust, it won't arise". *Inferred:* nothing beyond
the segmentation — attested suffixed stem + proven enclitic is the
whole form. *Unknown:* any attestation of the exact string ሥጋነሰ
outside this chapter (canon 0×).

**Recommendation: "our flesh" — HIGH (unambiguous stem + proven-affix
analysis, the batch-27 item-5 shape).** The base is not merely a
headword but a canon-attested, layer-glossed suffixed form, and the
only addition is the proven topicalizing enclitic — the same
construction batch 27 ruled HIGH three times. The single rendering is
"our flesh"; the draft carries the topicalizer in the string ("As
our flesh…"), and the ወአለሰ precedent would give "as for our flesh"
if Kit prefers it carried.

---

## 2. ሥጥጣ — 1M 6:22 (1 token)

### Occurrence

**1M 6:22** — ወእቱሰ አድኀኖ ለንጉሦሙ ወለእንስሳሂ ብዙኅ ወአንስት ወደናግል ወመሠ ንዮሙ
ለወራዙት ወበእንተዝ ይቤሎ እግዚአብሔር ለሳሙኤል ነቢይ እስመ ዓለወ ቃልየ ወኢሰምዓ ትእዛዝየ
ሑር ሥጥጣ ለመንግሥቱ — "And he [Saul] saved their king, and much livestock,
and women and maidens, and … for the youths; and therefore God said
to Samuel the prophet: Because he has transgressed my word and not
heard my command — go, ሥጥጣ, for his kingdom." The chapter is 1
Samuel 15–16 retold: 6:21 has God sending (Samuel) to kill them; the
first half of 6:22 is Saul's sparing of Agag and the spoil, the sin of
1 Samuel 15; God's charge to Samuel follows; and 6:23 executes it —
"ወቀብዖ ለዳዊት ወልደ እሴይ ከመ ይንግሥ ህየንቲሁ — and he anointed David the
son of Jesse, to reign in his place" (flag 4). The charge's verb is
the deposition act itself. Book 93 is Ge'ez-only by Kit's ruling; no
draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሥጥው, ሥጥጡ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 6:22.

### Evidence

Dillmann n2019: headword **ሠጠጠ**, "I,1 [vic. ሠጠቀ፡ q.v. …] Subj.
ይሥጥጥ፡ **scindere , discindere , divellere , dirumpere** , vestem Gen.
37,29; Lev. 10,6; Lev. 21,10; Job 1,20; Job 2,12; Koh. 3,7; Esth. 4,1;
Judith 14,16; Jes. 37,1; Jer. 43,24; Joel 2,13; Hez. 44,21; 2 Esr.
9,3; Matth. 26,65; Joh. 19,24; … aquam maris Ex. 14,21; ventrem
alicujus: ሠጠጡ፡ ከርሦ፡ Jsp. p. 370. **abscindere , avellere 1 Reg.
15,28; 1 Reg. 28,17**…" — "to tear, rend, tear away". The entry's own
citation list ends on this chapter's canonical original twice over:
1 Samuel 15:28, Samuel's sentence on Saul — "the LORD has torn the
kingdom of Israel from you today" — and 1 Samuel 28:17, "the LORD
has torn … and given it to David", the very transfer 6:23 performs.
The root's family stands around it: n2011 ሠጠቀ "scindere, discindere,
findere, disrumpere" (the cognate byform), n2022 ሥጠት, the n. act.
"scissio, diruptio". Canon: ሠጠጠ 8×, and the bulk run's second target
**ሥጥጡ** — the stem with a 3ms object suffix — 1×. Our form is the
stem addressed to Samuel in a charge that opens with the imperative
ሑር "go" (the chapter's other charge, at 6:25, strings its imperatives
the same way: ሑር ንግር ወበሎ "go, speak, say"). The paradigm imperative
of I,1 would be ሥጥጥ; our string carries a final -አ beyond it. The
bulk run's other target, ሥጥው, points away from the tearing root
altogether — at n3098's ስጥው, in the ሰጠወ cluster whose note (n3095)
records the Amharic use ሰጠ "dare", to give; a "give/gift" reading
construes nothing after ሑር in a deposition charge, and no gift is in
the narrative. The TEI spelling is the grid's (LIT1819Maccab.xml line
298). The ለ of ለመንግሥቱ (flag 3) is the verse's remaining oddity:
classically "for / concerning his kingdom", it is also the later
object-marking use; the gloss below does not rest on choosing between
them, since the tearing's object in the scene is the kingdom either
way (15:28 tears the kingdom *from* Saul; the charge sends Samuel to
effect it).

### Analysis

*Attested:* the stem and its senses (n2019, headword), including the
"tear away" register with this very scene's canonical verses cited
in the entry (1 Reg. 15,28; 28,17); the stem 8× in canon and its
suffixed shape ሥጥጡ 1×; the charge frame (ሑር + Samuel + the
deposition, executed by David's anointing in the next verse); the
TEI spelling. *Inferred:* our form is that stem's imperative,
addressed to Samuel — the slot the charge requires. *Unknown:* any
attestation of the exact string ሥጥጣ (canon 0×; no Dillmann headword
or body hit), and the mechanism of its final -አ — a paragogic -a on
the imperative describes the shape, but no rule on hand proves it,
and the paradigm imperative ሥጥጥ is not what the witness writes.

**Recommendation: "tear away" — MEDIUM, top of the band.** Lexeme,
scene and sense are as certain as a citation can make them — the
entry itself files this verb under Saul's deposition — and the
single rendering is the entry's abscindere/avellere register. What
keeps it below HIGH is the batch-27 item-3 shape: the form as written
deviates from the paradigm form the lexicon presents, by a final
letter no proven mechanism performs, and the exact spelling is
attested nowhere. A ruling accepts ሥጥጣ as the imperative of ሠጠጠ,
addressed to Samuel.

---

## 3. ረስየ — 1M 5:1 (1 token)

### Occurrence

**1M 5:1** — ተዓበየ ረዓይታዊ ወበአሐቲ ፈጸንተ ረስየ እግዚአብሔር ከመ ይምላዕ ከርሦ እምእግሩ
እስከ ርእሱ ወበይእቲ ንሰቲት ፈጸንተ ሞተ — "The Giant magnified himself
(flag 5); and with one fever (flags 6–7) God ረስየ (him), so that his
belly filled from his foot to his head; and by that little fever he
died." The chapter is the giants sequence: the Giant here, Nimrod at
5:2, Nebuchadnezzar at 5:3 — each "magnified himself" (ተዓበየ, the
same form three times) and each struck down. Our verb is God's act
in the first striking: verb before subject, the instrument phrase
(በአሐቲ ፈጸንተ) before the verb, the result clause after (ከመ ይምላዕ
ከርሦ — "so that his belly was filled"). Book 93 is Ge'ez-only by
Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሐስየ, መስየ, ረመየ, ረሰየ, ረስሐ,
ረስሓ, ረስሕ, ረስቦ, ረስነ, ረስን, ረስአ, ረስዐ, ረስዑ, ረስዓ, ረስዕ, ረስዖ, ረስየነ,
ረስየኒ, ረስዩ, ረስያ, ረስዮ, ረቀየ, ረወየ, ረውየ, ረደየ, ተረስየ, ኰስየ, ዐስየ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 5:1.

### Evidence

Dillmann n2129: headword **ረሰየ**, "I,2 [contiguum est ረሰወ፡ q.v.]
**ponere τιθέναι, injicere , indere , admovere** , ut: ረሰዩ፡ አሕባለ፡
ውስተ፡ ክሣዱ፡ Sx. Mij. 30; ረሰዩ፡ ውስተ፡ ገበዋቲሁ፡ ቅንዋተ፡ ኀጺን፡ Sx. Mij. 27;
ረሰዩ፡ መኃትወ፡ እሳት፡ ውስተ፡ ገበዋቲሁ፡ (martyris) Sx. Jac. 9; ረሰይዎ፡
(martyrem) ውስተ፡ ላህም፡ ዘብርት፡ Sx. Mij. 16. transponere , transferre…
constituere , praeponere , praeficere… c. ታሕተ፡ subdere , subjicere…
parare , praeparare… imputare…" — "to put, place, lay on, appoint".
The lexeme is live in this corpus under its standard spelling:
**ረሰየ** is glossed in the layer from this entry (1 token — the
Manasseh verse, "ኢረሰየ፡ ይውክልቶ፡ ላዕለ፡ እግዚአብሔር — he did not place
his trust upon God"), and its paradigm is canon-attested (ረሰዩ, the
3mp perfect, 10×). Our form differs from the headword by one letter:
ረስየ for ረሰየ, the second syllable's vowel letter dropped — a
defective writing, the inverse of the plene spellings batches 26 and
27 kept meeting (ምድሌሁ's substituted letter; ሥራናይ's added አ). The
frame selects this target out of the bulk run's twenty-seven: the
clause needs a transitive verb with God as subject, an instrument
(በ + the ailment noun of flag 7) and a result (the belly filling).
The string-neighbours fail it one by one — ረስሐ (n2101, "squalere,
sordidum, pollutum esse, de vestibus", to be filthy, of clothes) is
an intransitive state; ረስዐ (n2118, "to forget") takes no such
instrument or result; ረስነ (n2108, "fervescere, ignescere", to glow
with heat) is likewise intransitive and differs in its final radical,
not by a spelling mechanism; the suffixed shapes (ረስየነ, ረስዩ…) have
no possessor or object to be in the clause. What God does to the
Giant, with a fever as the instrument, is lay it on him.

### Analysis

*Attested:* the target lexeme and its senses (n2129, headword),
glossed in this layer under its standard spelling; its paradigm
(ረሰዩ 10× canon); the clause's grammar (instrument phrase, divine
subject, result clause). *Inferred:* our form is that verb written
defectively, its object the Giant of the first clause. *Unknown:*
any attestation of the exact spelling ረስየ (canon 0×), and a stated
mechanism for the dropped vowel letter beyond the defective/plene
variation this witness shows throughout.

**Recommendation: "he laid on him" — MEDIUM, top of the band.** The
batch-27 item-4 shape: the selecting target is a headword glossed in
this corpus, every rival is excluded by the frame, and the single
rendering takes the entry's injicere — the laying-on of the ailment
whose own dossier is flag 7. What keeps it below HIGH is that the
target is not formally unique on the bulk record (twenty-seven
one-edit strings) and the spelling as written is attested nowhere. A
ruling accepts the defective writing as written.

---

## 4. ረውየት — 2M 17:5 (1 token)

### Occurrence

**2M 17:5** — ወእምከመ ረውየት ሐመድ ወመሬት ይገብር ሥርወ ወይትሊዓል መልዕልተ ወትፈሪ
በአምጣነ ባረካ እግዚአብሔር — "And as the ረውየት of the dust and the earth
(flag 8) makes a root, and is raised up above, and bears fruit in the
measure of God's blessing." The verse is the middle of the
wheat-and-vine discourse batch 27's items 4–5 stood in: 17:4 sets the
terms — wind in place of fire, without wind the wheat cannot fruit,
"ወማይኒ ዘያሠቅያ ወያረውያ ለምድር — and water, which waters and saturates
the earth" — and 17:5 draws the consequence for the soil itself,
before 17:6 turns to the grain in Adam's likeness. Our form is the
subject of the simile: the dust-and-earth's ረውየት is what makes the
root. The Wikisource 2 Meqabyan draft renders the verse: "After the
Earth, which is ashes, **drinks the water**, it produces roots, and
its tips grow high. It bears fruit according to how the Lord blessed
it" — and 17:4: "the water **gives the Earth drink to satisfy it**".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሥውየት, ረሰየት, ረውየ, ርውየት,
ጥውየት"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 2M 17:5.

### Evidence

Dillmann n2287: headword **ረወየ**, "(Gen. 24,22; **Macc. f. 20**) et
**ረውየ**፡ (Sx. Mag. 10 Enc.) I,1 Subj. ይርወይ፡ [רָוָה رَوِيَ] 1) **potu
satiari , sitim explere , largius bibere , potare** Gen. 24,14; Gen.
24,18; Gen. 24,22; ትሰትዩ፡ ወኢትረውዩ፡ Hagg. 1,6; Am. 4,8… **rigari ,
irrigari** Ps. 64,13; **እምከመ፡ ረወየት፡ መሬት፡ (fructifera fit) Macc.
f. 20**" — "to drink one's fill, be saturated; to be watered,
irrigated" — and the entry's own Maccabees citation is our simile:
"as the earth is watered, (it becomes fruitful)", cited from a
Maccabees manuscript, in the very construction our verse stands in
(እምከመ + the n. act. + earth, with fruitfulness as the outcome —
17:5 ends ወትፈሪ, "and it bears fruit"). The derived noun has its own
headword: n2291 **ርውየት**, "n. act. **potus praebitio , propinatio**"
— "the giving of drink, watering". The bulk run's target list
contains that headword (ርውየት) and the bare verb (ረውየ) both. Our
form is the n. act. built on the verb's second recorded spelling:
ረውየ (the Sx. spelling n2287 itself records) + the n. act. ending
-ት, where the headword writes the same formation syncopated
(ርውየት) and Dillmann's Maccabees citation writes it in the first
spelling (ረወየት). The root is the previous verse's verb: 17:4's
ወያረውያ "and it waters/saturates (the earth)" — the causative of
this same stem, standing in the layer as a segmentation analysis —
so the passage itself supplies the paradigm the form belongs to.
The remaining targets are not lexemes in this frame: ረሰየት would
belong to item 3's verb ("a placing of dust and earth makes a root"
construes nothing, and no water is in that root), and ሥውየት / ጥውየት
have no entry and no sense to bring. Canon: ረውየት 0×, ርውየት 0× —
the formation is lexicon-carried, not canon-carried, and the entry
says where its attestation lives: a Maccabees manuscript.

### Analysis

*Attested:* the verb in both its spellings (n2287, headword, the
ረውየ spelling recorded in the entry itself); the n. act. as a
headword (ርውየት, n2291); the n. act. in this very construction —
እምከመ + watering + earth → fruitfulness — cited in the entry from a
Maccabees witness (Macc. f. 20); the root's causative in the
adjacent verse (ወያረውያ, 17:4); the draft's "drinks the water…
produces roots". *Inferred:* nothing beyond the derivation — stem
(as the entry records it) + the n. act. ending is the whole form.
*Unknown:* any attestation of the exact string ረውየት in canon (0×);
its attestation is the lexicon's Maccabees citation, which writes
the sister spelling ረወየት.

**Recommendation: "watering" — HIGH (lexicon attestation for the
form in this construction + unambiguous proven derivation).** The
n. act. is a Dillmann headword, the entry cites the form in this
verse's own simile from a Maccabees manuscript, and the only step
from the cited spelling to ours is the choice between the verb's
two spellings the same entry records — the batch-27 item-1 shape,
where the stem's variant spelling stood in its own entry. The
single rendering is the n. act.'s sense, fixed by the passage: the
watering of the soil is what makes the root.

---

## 5. ራውያን — 2M 14:1 (1 token) — split-word artifact, with ወሳም

### Occurrence

**2M 14:1** — ሊተሰ የኃዝነኒ ፈድፋደ ወያቴክዘኒ ወይቀልየኒ ልብየ በእንተ አይሁድ ወሳም
ራውያን ወፈሪሳውያን ወሰዱቃውያን እለ ኢየአምኑ ትንሣኤ ምውታን — "As for me, it
grieves me exceedingly, and my heart … me, because of the Jews — and
ሳምራውያን, and Pharisees, and Sadducees — who do not believe
(flag 1) in the resurrection of the dead." The verse is the chapter's
programme: the author grieves over the divided Jews and their
denial, and the chapter then takes the parties in turn — the
Samaritans speak at 14:2 (item 1), in a word that stands whole:
**ወሳምራውያንሰ** ይብሉ "and the Samaritans say…". The Wikisource 2
Meqabyan draft renders our verse: "But the beliefs of **the
Samaritans** and the Jews—the Sadducees who do not believe the dead
will rise, and the Pharisees—totally sadden me and trouble my
reasoning" — the draft reads the two tokens as the one word they
are.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሐራውያን, ሠራውያን, ቆራውያን,
አውያን, ድውያን"; missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution". Refs:
2M 14:1. (None of the five candidate strings is a word; the record
had no way to see the split.)

### Evidence

The token is the tail of a word the witness split in two. The TEI
itself writes the pair as separate tokens (LIT5840, ch. 14: "ወሳም፡
ራውያን") — a spacing split of the kind the layer has ruled on
repeatedly (batches 12, 20, 22, 26) — and the head fragment stands in
the layer wearing the split's other half of the record: **ወሳም**
(1 token, this verse only) carries a segmentation analysis (recorded
target ሳም, null-gloss). Rejoined, the pair is **ወሳምራውያን** — ወ +
ሳምራውያን, "and Samaritans". Every test the artifact identifications
have used is met. (i) *The rejoined form is a real word, attested
whole in the same passage:* ሳምራውያን "Samaritans" stands 2× in
canon, and in the very next verse the whole word carries the
conjunction and the enclitic — ወሳምራውያንሰ, the subject of item 1's
saying. (The bare stem has no layer row of its own: its only corpus
occurrences are this split and 14:2's whole form.) (ii) *The tail is
not a word:* ራውያን is attested nowhere — canon 0×, no Dillmann
headword, no body hit in the local index — and none of the bulk
run's five one-edit strings (ሐራውያን, ሠራውያን, ቆራውያን, አውያን,
ድውያን) is a lexeme either. (iii) *The frame requires the word:* the
list's other members follow as parallel ወ- forms — ወፈሪሳውያን "and
Pharisees", ወሰዱቃውያን "and Sadducees" — and a first member
ወሳምራውያን is exactly their shape; the chapter then expounds the
Samaritans' doctrine first, as the list's order promises. (iv) *The
draft reads it so* (above). The one rival parse must be answered on
the record: ወሳም could in principle be ወ + ሳም, "and some" — the
analysis its layer row currently wears. It fails on both halves:
it strands ራውያን as a group name that exists nowhere, in a list
whose other names are the standard sects; and ወሳም itself occurs
nowhere else in the corpus (its single occurrence is this verse),
so no independent "and some" use supports it — while the word it
would have to displace stands whole one verse later, spoken by the
same party the list has just named.

### Analysis

*Attested:* the rejoined word (canon 2×; whole, with both affixes,
at 14:2); the sect-list frame and its parallel ወ- members; the
draft's "the Samaritans"; the head fragment's confinement to this
verse. *Inferred:* that the witness's spacing split one word into
two tokens — the identification every previous artifact ruling in
this layer has rested on. *Unknown:* nothing material; the split's
mechanism (scribal spacing in the witness the TEI transcribes) is
the standing explanation for the class.

**Recommendation: split-word ARTIFACT — HIGH (identification).**
Both fragments take the artifact text, per the batch-12/20/26
precedent: ራውያን as the tail of ወሳምራውያን "and Samaritans"
(ወሳም + ራውያን, 2M 14:1), and ወሳም's row — whose present
segmentation analysis is the split's misreading of its head — takes
the pair's record with it. The rejoined form is attested whole in
the next verse; this ruling is the pair's completion, exactly as
batch 26's ምግባ completed the pair ሪሆሙ's row already recorded.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሥጋነሰ | 2M 14:2 | "our flesh" | HIGH (suffixed stem ሥጋነ attested 8× canon and glossed in the layer from ሥጋ n2003; only addition the proven enclitic -ሰ; the whole string stands at 14:4 as ወሥጋነሰ; draft "As our flesh will become dust, it won't arise") |
| 2 | ሥጥጣ | 1M 6:22 | "tear away" | MEDIUM, top (stem ሠጠጠ n2019 headword, whose own citations end on this scene's verses — 1 Reg. 15,28 and 28,17, Saul's deposition; charge frame with imperative ሑር and David's anointing in the next verse; kept below HIGH by the final -አ beyond the paradigm imperative ሥጥጥ, exact spelling attested nowhere) |
| 3 | ረስየ | 1M 5:1 | "he laid on him" | MEDIUM, top (one-edit target ረሰየ n2129 headword, glossed in the layer under its standard spelling, paradigm 10× canon; the frame — divine subject, ailment instrument, belly-filling result — excludes all 26 rival strings; defective spelling attested nowhere) |
| 4 | ረውየት | 2M 17:5 | "watering" | HIGH (n. act. headword ርውየት n2291; n2287 cites the form in this very construction — እምከመ ረወየት መሬት, "as the earth is watered (it becomes fruitful)" — from a Maccabees witness, Macc. f. 20; our spelling is the stem's second form, recorded in the same entry; the root's causative stands in 17:4) |
| 5 | ራውያን | 2M 14:1 | split-word ARTIFACT (pair: ወሳም + ራውያን = ወሳምራውያን "and Samaritans") | HIGH, identification (rejoined word attested whole at 14:2 as ወሳምራውያንሰ and 2× in canon; the tail is a word nowhere; the sect list's parallel ወ- members and the draft's "the Samaritans" fix the frame; the "and some" rival strands a non-word) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
If all five settle as recommended: **4,124 → 4,129 forms, 13,034 → 13,039
tokens** (+5/+5). One further gain rides with item 1 at apply time, not
counted in the five: ወሥጋነሰ (1 token, 2M 14:4), whose recorded target is
item 1's own form, is a recorded-target chain candidate for the apply's
fixpoint ("and our flesh", +1/+1). The live-error flags at the head of
this file — ኢየአምኑ (4 tokens, "who do not believe" wearing "be
dissolved / litigate", n9974), ነፍሰ (14, "soul" wearing the verb "to
breathe", n5320, all 14 tokens read), ለመንግሥቱ (1, "for his kingdom"
wearing "comprehended, at hand", n8460), ወቀብዖ (1, "and he anointed him"
wearing "minium, red ochre", n131), ተዓበየ (5, "he magnified himself"
wearing "resist one another", n5649), ወበአሐቲ (1, "and with one" wearing
"forum, court", n6618), ፈጸንተ (2, "fever" wearing the verb "to be sick",
n543 — the flag certain, the counter-gloss MEDIUM-grade and labelled so)
and ወመሬት (5, "and earth" wearing "sling", n6888) — are likewise
replacement-only if Kit orders their correction (33 tokens in all); none
is part of this batch's five. The batch-27 cascade check found no chain
or construct candidates (see the cascade section above); the standing
unglossed relatives ምግባሮሙ (23), ምግባሪከ (14), ምግባሪነ (1), ምግባሪክሙ (3)
and the stem relative ሠናይት (1) were re-verified and await the walk in
their own right. The next forms down the list after this batch, ሬያተ
(index 113) and ርሱሐተ (index 114), belong to batch 29's walk.
