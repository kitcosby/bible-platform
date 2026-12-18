# Batch 31 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 30, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 31 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 124 (batch 30, indices
118–123 with 121 skipped as glossed — ርኵሳት, ርጥብት, ሮምሰ, ሰልቦቱ, ሰሕተተ — has
been ruled and applied; tail batch 2's pace_high apply and its cascade have
also landed since), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). (The local `BULK_RUN_2026-12-14.json` is the same
list the batch-25–30 walks used, and its indices 92–96, 97–101, 103–107,
108–112, 113–117 and 118–123 reproduce batches 25, 26, 27, 28, 29 and 30
exactly, which cross-checks the numbering.) **No skip was needed**: indices
124–128 — ሰማዕካ, ሰጊዶ, ሰግዱ, ሰፊደ, ሲሰዮሙ — are all one-token forms, all
currently null-gloss in the layer, all route `unresolved` with recorded
target NULL. (The batch-28 lesson is applied throughout: a row's state is
reported as gloss-null vs glossed exactly, never inferred from its route.)
The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in
this stretch of the list and were not passed; neither of the two known
split-word pairs awaiting their own rulings (ትእም + ርተ at 3M 1:13, ወፈ + ጠሮ
at 3M 4:10) is in this stretch. Live glossed totals verified before the walk:
**4,155 forms / 13,065 tokens** (null-gloss residue 5,121 forms / 9,229 tokens
of 9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target in the
layer, so no recorded-target chain can fire for any of them; none is a
recorded construct of a glossed stem, so the uncited-construct class cannot
fire either. All five stay case-by-case for ruling, at the grades stated.
There is no hold in this batch. The cascade check against batch 30 and tail
batch 2 is reported in its own section below the flags: **no candidates** —
the third consecutive check whose predecessor left nothing for the fixpoint,
with one prefix relative of a batch-30 stem (ወርኵስ) named there as
checked-and-not-a-candidate.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords) and the Lampy study dir's
`dillmann_index.json` (`headwords` and `body` maps — reachable this pass; all
five batch forms return no headword and no body hit there, which is stated
per item where it matters); the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness transcriptions, no
apparatus; the TEI spellings of items 1, 2 and 4 spot-checked — ሰማዕካ and
ሰጊዶ in LIT5839ThirdEthioMaccabees.xml, ሰፊደ in
LIT5840SecondEthioMaccabees.xml — as the grid has them); the local study copy
of `canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82 canon files,
518,791 tokens) — reachable this pass, so canon attestation counts are cited
and were re-read from that file. The Wikisource community draft translations
(CC BY-SA 4.0, via Amharic) are cited only as sense corroboration where they
render the verse at all — they are a draft, not an authority. Books 95
(items 1–2) and 94 (item 4) are rendered by the drafts; book 93 (items 3, 5)
is Ge'ez-only by Kit's ruling, so no draft rendering is claimed for them.
One draft caution is recorded at item 1: the 3 Meqabyan draft's unit [17] in
its second chapter does not match the grid's 2:17 in content, so no draft
rendering is borrowed for that verse.

A note on the batch's shape: this is the heaviest flag haul since batch 23 —
**eight wrong live glosses, 15 tokens** — because two of the batch's verses
(1M 3:5 and 1M 13:24) are dense with the layer's early body/segmentation
matches, and four of the eight flags stand in item 3's single verse. The five
items themselves are a different shape from batch 30's: not one is a
headword-presented form. Two are spelling variants of words the layer knows
but has not glossed (items 1 and 5 — their doublets ሰማዕከ and ሴሰዮሙ stand in
the canon but carry no gloss here), one is a verb form whose prefix stands in
the preceding token (item 3), one is a verbal noun in its infinitival -o
shape (item 2), and one is identified only by its doublet in the immediately
preceding verse (item 4 — the batch's hardest item, and the one where the
evidence runs out soonest: its stem is in no lexicon on hand at all).

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Eight flags, 15 tokens in all. Every row below was re-read from the live DB
in this pass; all eight carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 1–2 are the citation's-other-member mechanism in its
purest form yet (the flagged strings occur in Dillmann's body *only* inside
the wrong entry's own Maccabees citation, quoted there for a different word);
flag 3 is a citation-word match; flag 4 is the citation's other member again;
flags 5–6 are wrong-entry attachments on correct segmentation parses; flag 7
is a headword-route collision with a Leslau place name; flag 8 is a body
match onto a same-field verb.

1. **ኢትሠውዑ (1 token: 1M 3:5, item 3's verse) — "you (pl.) do not listen"
   wearing the entry for አው "or".** Its live gloss (route `segmentation`,
   recorded target ትሠውዑ, entry n5813) is the text of **አው** (n5813:
   "conjunctio disjunctiva [אוֹ ܐܰܘ أَوْ], aut, vel, -ve…") — the disjunctive
   particle "or". The form is ኢ (negation) + ትሠውዑ, the 2mpl imperfect
   standing in the fixed collocation of this corpus — ትሠውዑ ወትሰግዱ ለ-,
   "you ___ and prostrate yourselves to…" — at 2M 7:2 ("ወእለ ትሠውዑ ወትሰግዱ
   ሎሙ ከመ እግዚአብሔር ፈጣሪክሙ — and those who ___ and prostrate themselves
   to them as to God your Creator", the second verb's ት written whole) and
   here, where the king demands the pair of acts toward his gods from the
   rebels he is addressing ("አንትሙ ዓላውያን — you rebels"). No "or" is in
   the clause. The mechanism is visible in the wrong entry itself: in the
   Lampy Dillmann index the string ትሠውዑ occurs in the body of **n5813
   only**, inside a citation Dillmann quotes from this very literature for
   the word አው — "ንግሩኒ ፤ አው፡ ትሠውዑ፡ አው፡ ኣነሥእ፡ ላዕሌክሙ፡ ጥብጣቤ፡ ሐብል፡
   Macc. f. 2" ("tell me: either you ___ or I will take up the rope of …
   against you") — where our string is the citation's other member and the
   entry's word is its frame. Counter-gloss available, with its limit
   stated plainly: **"you (pl.) do not listen" — MEDIUM.** The collocation
   (paired with prostration to a god, ለ-object, in both Meqabyan verses and
   in Dillmann's ultimatum citation) fixes the sense field as
   cultic obedience — hearing/obeying the god addressed — but the lexeme
   behind the spelling is **not identified**: no headword ሠወዐ / ሰወዐ /
   ሠምዐ exists in Dillmann or in the CSV's Leslau range, the string is 3×
   in canon, and its middle radical ው does not match ሰምዐ's ም letter for
   letter, so the ሰምዐ (n2545) identification is *not* claimed. The
   replacement rests on the collocation and the frames, and is graded
   accordingly. Removed gloss begins: "conjunctio disjunctiva [אוֹ ܐܰܘ
   أَوْ], aut , vel , -ve : Gen. 44,8; Gen. 44,19; Lev. 5,2; Lev. 5,3;
   Lev. 5,4; Lev. 5,6; Lev. 5".
2. **ትሠውዑ (1 token: 2M 7:2) — "you (pl.) listen" wearing the same አው
   entry.** Item 3's verse-mate's recorded target, and the collocation's
   other home (quoted in full at flag 1). Its live gloss (route
   `dillmann_body`, entry n5813) is the same n5813 text, taken by the body
   match that found the string inside that entry — the only body hit the
   string has. The form is the bare 2mpl imperfect of the same unidentified
   lexeme, without flag 1's negation. Counter-gloss available:
   **"you (pl.) listen" — MEDIUM**, on the same evidence and with the same
   limit as flag 1. Removed gloss begins: "conjunctio disjunctiva [אוֹ
   ܐܰܘ أَوْ], aut , vel , -ve : Gen. 44,8; Gen. 44,19; Lev. 5,2; Lev. 5,3;
   Lev. 5,4; Lev. 5,6; Lev. 5".
3. **ወአውሥአ (4 tokens: 1M 3:5, item 3's verse; also 1M 3:11, 1M 4:20,
   2M 3:13) — "and he answered" wearing a Leslau gloss for ፃመወ "restrain
   oneself".** Its live gloss (route `dillmann_body`, entry n12502) is the
   Leslau text of **ፃመወ** (n12502: "ḍāmawa v. restrain oneself, contain
   oneself, 'contenersi'…") — self-restraint. The form is ወ + **አውሥአ**
   (n6509: "II,1 loqui, verba facere… **plerumque respondere**, sexcenties,
   ut Matth. 25,37; Joh. 1,26…") — "and he answered", the narrative
   response verb, 15× in canon under its bare stem; at 1M 3:5 it opens the
   king's reply ("ወአውሥአ ንጉሥ ወይቤሎሙ — and the king answered and said to
   them") and at 1M 3:6 the saints' reply is told with its plural
   (ወአውሥእዎ). No self-restraint is in any of its verses. The mechanism is
   the wrong entry's own citation, which narrates a man restraining
   himself *in* an answer: "…ወፃምዎ፡ ወአውሥአ፡ ወይቤሎ፡ ፃመውኩሂ — …and he
   restrained himself, and he answered and said: 'I have restrained
   myself…'" — our string is the citation's second member. Counter-gloss
   available: "and he answered" (n6509). Removed gloss begins: "ḍāmawa v.
   restrain oneself , contain oneself , ‘ contenersi ’ ይትከሀለከሁ፡ ከዊነ፡ ኄር፡
   ወፃምዎ፡ ወአውሥአ፡ ወይቤ".
4. **ለአማልክትየ (5 tokens: 1M 3:5, item 3's verse; also 1M 1:27, 1M 2:21,
   1M 3:12, 2M 6:10) — "to my gods" wearing the entry for ግልፎ "a sculpted
   idol".** Its live gloss (route `canon_stem`, entry n8275) is the text of
   **ግልፎ** (n8275: "subst. (m.), Pl. ግልፍዋት et ግልፈዋት: **opus sculptum,
   sculptile**… idolum sculptum, simulacrum…") — a graven image. The form
   is ለ + **አማልክት**, the plural of አምላክ "god" (n1108: the entry
   presents አማልክት as the plural form — "est formâ pl.… et dominos,
   dominatores significat"), + the 1s suffix -የ: "to my gods" — the king's
   own words for his own gods at 1M 3:5, and the same phrase at its other
   four occurrences. አማልክት is 94× in canon, አማልክትየ itself 2×. The
   mechanism is the wrong entry's own citation: n8275 quotes "አማልክተ፡
   ግልፎ፡ Jes. 44,17" — "gods of sculpture" — where our string (in its
   construct spelling) is the citation's first member and the entry's word
   its second. Counter-gloss available: "to my gods" (n1108 family).
   Removed gloss begins: "subst. ( m. ), Pl. ግልፍዋት፡ et ግልፈዋት፡ opus
   sculptum , sculptile : ዕንቈ፡ ግልፎ፡ Ex. 35,8; አማልክተ፡ ግልፎ፡ Jes. 44,17;
   አርእስ".
5. **እምዘአፉከ (1 token: 3M 2:17, item 1's verse) — "from your mouth"
   wearing the entry for መጠነ "as much as".** Its live gloss (route
   `segmentation`, recorded target አፉከ, entry n1635) is the text of
   **መጠነ** (n1635: "pron., i.e. መጠን in st. constr. positum (gramm.
   § 157) usurpatur variis pronominibus quantitatis circumscribendis
   **tantus quantus**…") — a quantity pronoun. The form is እም + ዘ +
   **አፉከ**, "your mouth" — አፍ "mouth" is a headword (n5952: "subst., m.,
   rarius fem., Pl. አፈው… [פֶּה]") and is glossed in this layer; አፉከ is 39×
   in canon. The verse's phrase is "ኅምዘ እምዘአፉከ — the wrath from your
   mouth". The row's own parse is right (እም + ዘ + አፉከ, per its recorded
   evidence); the entry attached to the parse is a stranger's — a
   wrong-entry attachment, not a wrong analysis. Counter-gloss available:
   "from your mouth" (n5952 family). Removed gloss begins: "i.e. መጠን፡ in
   st. constr. positum (gramm. § 157) usurpatur variis pronominibus
   quantitatis circumscribendis tantus q".
6. **እምግብፃውያን (1 token: 1M 13:24, item 5's verse) — "from the Egyptians"
   wearing the entry for ሐሳብ "reckoning".** Its live gloss (route
   `segmentation`, recorded target ግብፃውያን, entry n689) is the text of
   **ሐሳብ** (n689: "subst., m., Pl. ሐሳባት: **supputatio, computus,
   aestimatio**…") — computation, arithmetic. The form is እም +
   **ግብፃውያን**, the gentilic plural of ግብፅ "Egypt" — glossed in this
   layer under ግብፅ (route `fold_dillmann`, n11183: "Aegyptus, Aegyptii."),
   39× in canon — in the Exodus retelling: "ወአልቦ ወኢምንተኒ ዘረከቦሙ እኪት
   እምግብፃውያን — and there was no evil at all that they found for them
   from the Egyptians" (the middle words partly unglossed; the phrase's
   sense is not in doubt). No reckoning is in the verse. As at flag 5, the
   row's parse is right (እም + ግብፃውያን) and the attached entry is a
   stranger's. Counter-gloss available: "from the Egyptians" (n11183
   family, via the layer's own ግብፅ row). Removed gloss begins: "subst. ,
   m. , Pl. ሐሳባት፡ supputatio , computus , aestimatio : erravisti in
   computatione , አግብእ፡ ሐሳበከ፡ repetas c".
7. **ደብረ (1 token: 1M 13:24, item 5's verse) — "mount of" wearing a
   Leslau place-name entry.** Its live gloss (route `dillmann_headword`,
   entry n12484) is the Leslau text of **ደብረ መክዳ** (n12484: "dabra
   makǝdā n. pr. (place name) **Makǝdā Mountain** 111a l. 8…") — one
   specific Ethiopian mountain. The form is the construct of **ደብር**
   "mountain" (n7972: "subst. m.… mons…"), 217× in canon under this
   spelling, standing before ሲና — itself glossed from its own entry
   (n10418: "Sinai mons.") — in the phrase ደብረ ሲና, "Mount Sinai". The
   headword route matched the string to the Leslau proper name instead of
   the common noun's construct: a headword collision, the batch-29
   ነገሥት shape in reverse (there a common word wore an encyclopedia
   excerpt; here it wears a gazetteer entry). Counter-gloss available:
   "mount of" (n7972). Removed gloss begins: "dabra makǝdā n. pr. (place
   name) Makǝdā Mountain 111a l. 8, 111 n. 19 (ed.); ደብረ፡ ማክዳ፡ dabra
   mākǝdā 110b l. 1".
8. **በኮከብ (1 token: 3M 9:31, item 2's verse) — "by a star" wearing the
   entry for አስገለ "to divine".** Its live gloss (route `dillmann_body`,
   entry n3051) is the text of **አስገለ** (n3051: "II,1 **divinare,
   ominari, augurari, hariolari**, μαντεύεσθαι 4 Reg. 21,6; Mich. 3,11…")
   — the sorcery verb "to practise divination". The form is በ +
   **ኮከብ** "star" (n6299: "subst., plerumque m.… **stella** (sidus,
   astrum)"), a headword glossed in this layer from its own entry; the
   verse's phrase is "ወተጠይሮ በኮከብ — and divination by a star", where
   the divination is carried by ወተጠይሮ (null-gloss, route
   `dillmann_body_ambiguous` — nothing to correct on that row) and our
   form contributes the instrument. The row's evidence states the
   mechanism itself: "form occurs in Dillmann entry n3051 only" — the
   string was found inside the divination verb's entry (whose citations
   concern star-omens) and took the whole entry. Counter-gloss available:
   "by a star" (n6299). Removed gloss begins: "II,1 divinare , ominari ,
   augurari , hariolari , μαντεύεσθαι 4 Reg. 21,6; Mich. 3,11; ያሰግሉ፡ ከንቶ፡
   Hez. 13,6; ከመ፡ ያስግል፡".

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ሰጊደ** (3 tokens: 1M 4:19; 2M 6:9; 2M 9:3, route `unresolved`, gloss
NULL) is item 4's doublet — and it is in **none** of the bulk residue lists
(medium, low, still_unresolved all checked): the original passes classified
it attested, so the front walk will never reach it, and the layer's generic
machinery left it null. Item 4's ruling, if Kit gives it, identifies this
form's lexeme but cannot settle this row; ሰጊደ needs a ruling of its own or
a cascade rule Kit approves. **ስሕተቱ** (index 130 of the medium list,
1 token, still unglossed) is batch 30 item 5's family (the ስሕተት noun with a
suffix), awaiting the walk in its own right; **አልቦቱ** (2 tokens, still
unglossed) remains batch 30 item 4's unglossed target, unchanged. Verse-mates
checked and **not** flagged: ኅምዘ (3M 2:17, brief gloss "wrath", route
`fold_canon` — the fold is right: ኅምዝ n4466 is "aestus irae, venenum", and
the sweep's HIGH grading stands); አበይከ (2M 9:4, route `segmentation` —
the n. act.'s neighbour wears its own verb's entry, አበየ n5647 "nolle,
recusare", as a dump: grain, not a wrong lexeme); መምህርከ (2M 9:4 — መምህር's
own entry, n1046, grain); አምላክከ (2M 9:4 — አምላክ's own entry, n1108,
grain); ወኵሉ and ወኵሎ (3M 9:31 — ኵል's own entries, nn5982/12310, grain);
ማዕከለ (1M 13:24 — its own entry, n5784, grain); ግብፅ (1M 13:24's family —
its own brief Leslau gloss "Aegyptus, Aegyptii.", correct); ሲና (n10418,
its own entry); ርሱሐተ (3M 9:31 — batch 29's ruling, stands). One observation
is recorded without any proposal: **4ዓመተ** at 1M 13:24 (item 5's verse)
stands as Kit ruled it (`kit_ruling_artifact`: the numeral fusion ፬ + ዓመተ,
"four years"); the Exodus frame the verse retells traditionally counts the
manna years as forty. The ruling is Kit's and stands by the standing
precedent; the tension is noted here only because this batch worked the
verse. Split-word pairs noticed among unglossed forms in these verses:
**none** — ለዛቲቃል (3M 2:17) is a single fused token (ለ + ዛቲ + ቃል written
as one word), not two fragments; ገቦሁ (3M 2:17, route `segmentation`, gloss
NULL — the batch-28 lesson case, a route with no gloss), ሔዋን, ዓፅመ, ለአዳም
(3M 2:17), ለጣዖት, ምግባራተ, ዘኢኮነ, ተምህሩ (3M 9:31), ወይቤሎሙ, አንትሙ,
እፎኑ (1M 3:5), ወአንተኒ (2M 9:4), and ወለእስራኤል, አኅለፎ, በእግር, ወአልቦ,
ወኢምንተኒ, ዘረከቦሙ, እኪት, ወአብጽሖሙ, ወበህየ (1M 13:24) are whole words
with nothing to correct. The one cross-token split in these verses is item
3's own matter — the ት of ትሰግዱ standing inside ወኢት at 1M 3:5 — and is
handled in that item, not as an artifact pair: both tokens are real words'
parts by the tokenizer's cut, and neither fragment is a non-word.

Cascade check against batch 30 and tail batch 2 (Kit's class approval,
2026-12-15): the forms batch 30 glossed (ርኵሳት "unclean", ርጥብት "sap",
ሮምሰ "Rome", ሰልቦቱ "there is no", ሰሕተተ "error" — all verified live in
this pass, route `kit_ruling`), the forms tail batch 2's pace_high apply
glossed (ዘነከዮሙ, ዘነሣአካሁ, ወጽጋባተ, ወጸወውኩ, ወጐጻጕጻን, ወዲያብሎስሂ, ወደጎነሂ,
ወይጤየሩ, ወይዓሥዮሙ, ወይኰልርዕ — verified live, route `pace_high`) and its
cascade gain (ወማዕደተ "and the far shore", route `cascade_chain`, verified
live) were checked three ways. (a) Recorded-target chains in the live layer:
**none** — no unglossed row records any of those sixteen forms as its
target. (b) The bulk lists (medium, low, still_unresolved): an exact-token
scan of every entry's candidate text found no entry outside the newly
glossed forms' own records naming any of them. (c) Uncited constructs and
stem-sharers: **none that the classes reach** — a substring scan of
unglossed forms against the newly glossed stems returned exactly one hit,
**ወርኵስ** (1 token, route `unresolved`, recorded target NULL): ወ + ርኵስ,
"and unclean", a prefix relative of batch 30 item 1's stem. It is **not** a
cascade candidate — it records no target, so the chain class cannot fire
for it, and it is a prefix form, not a construct, so the construct class
cannot fire either; it awaits the walk in its own right (as a one-token
form it is also tail-queue territory). Standing adjacency re-verified live
in this pass, all still unglossed: ምግባሮሙ (23 tokens, route
`segmentation`, recorded target ምግባሮ — which has no row in the layer, so
no chain can fire for it), ምግባሪከ (14 tokens, `unresolved`, target NULL)
and ምግባሪነ (1 token, `unresolved`, target NULL) and ምግባሪክሙ (3 tokens,
`segmentation`, recorded target ምግባሪከ — itself unglossed, so no chain can
fire through it). **ወሳምራውያንሰ** (1 token, 2M 14:2) and **ፍሬያተ** (1 token,
1M 14:4) also remain as earlier batches left them — route `unresolved`,
gloss null, no recorded target; **no batch-31 item touches the Samaritan
word family, ፍሬያተ, or the ምግባር family** (the batch's verses are 3M 2,
3M 9, 1M 3, 2M 9 and 1M 13); all await the walk in their own right.

---

## 1. ሰማዕካ — 3M 2:17 (1 token)

### Occurrence

**3M 2:17** — ወሶበ ሰማዕካ ለዛቲቃል ቂዕከ ኅምዘ እምዘአፉከ ላዕለ ሔዋን ዓፅመ ገቦሁ
ለአዳም — "And when you heard this word, … the wrath from your mouth
(flag 5) against Eve, the bone of Adam's side…" (ቂዕከ and ገቦሁ are
unglossed; the translation gives the clause's established words only). The
verse stands in 3 Meqabyan 2's Eden discourse: 2:15–16 retell the creation
and the command ("he set him over all he had made… 'eat from every tree in
the garden, but from the one tree, the thorn of death, do not eat'"), and
2:18–19 turn on the same singular addressee's deception of Eve ("you misled
Eve, who was created like a harmless dove… you misled her with the twisting
of your word"). Our form is the discourse's pivot from narration to
address: the hearer is the "you" whose hearing of the word — and whose
mouth's wrath against Eve — the speech now takes up. Book 95 is rendered
by the Wikisource 3 Meqabyan draft, but its unit [17] for this chapter
renders a different verse's content (the draft's unit alignment in this
chapter is offset), so no draft rendering is borrowed for this verse; the
identification rests on the Ge'ez alone.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሰማዕ, ሰማዕስ, ሰማዕተ, ሰማዕቱ,
ሰማዕት, ሰማዕቶ, ሰማዕነ, ሰማዕከ, ሰማዕኩ, ሰማዕክ, ሰማዕያ"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 3M 2:17.

### Evidence

The form is the infinitive **ሰማዕ** of **ሰምዐ** "to hear" with the 2ms
pronominal suffix written **-ካ**. Dillmann n2545: headword ሰምዐ, "I,1
[שָׁמַע, ܫܡܰܥ, سَمِعَ] Subj. ይስማዕ: **audire**…" — and the entry's own
citations present the infinitive with suffixes in exactly our shape:
"በከመ፡ ሰማዕክሙ፡ በእዘኒክሙ፡ Jer. 33,11" ("as you heard with your ears" —
ሰማዕ + -ክሙ) and "ሰማዕክዎ፡ ይብለኒ፡ Hez. 2,2" (ሰማዕ + -ክዎ). The suffixed
infinitive is the verb's ordinary way of saying "your hearing / you heard"
after ሶበ: "ወሶበ ሰማዕካ — and when you heard". Canon: the doublet
**ሰማዕከ** is 22×, ሰማዕ 3×, the bare verb ሰምዐ 77×; the perfect-spelled
ሰምዐከ is 1×; our exact string ሰማዕካ is 0× — the -ካ allomorph of the
suffix (written with አ where the doublet writes እ) is this witness's
spelling. In this layer the doublet ሰማዕከ stands as a row (route
`segmentation`, recorded target ሰማዕ, evidence "unique parse ሰማዕ+ከ") but
its gloss is **NULL**, and ሰማዕ itself stands `unresolved`, gloss NULL —
so no chain can settle our form through either: the identification rests
on the lexicon's presentation directly. The bulk run's other strings are
the same stem with other suffixes (ሰማዕተ, ሰማዕነ, ሰማዕያ…) — a suffix
paradigm, not rival lexemes; the verse's addressee is singular (the whole
discourse addresses one "you": አስሐትካ "you deceived", አፉከ "your mouth"),
which selects -ካ/-ከ, the 2ms. The TEI spelling is the grid's (LIT5839,
ch. 2). Dillmann index: no headword or body hit for the exact string.

### Analysis

*Attested:* the verb and its senses (ሰምዐ n2545, headword); the suffixed
infinitive presented in the entry's own citations with the 2pl and 3ms
suffixes (ሰማዕክሙ, ሰማዕክዎ); the 2ms doublet ሰማዕከ 22× in canon; the
singular addressee throughout the discourse. *Inferred:* our string is
that infinitive + the 2ms suffix, written with the -ካ allomorph. *Unknown:*
any attestation of the exact string ሰማዕካ (canon 0×, Dillmann 0), and a
stated reason for this witness's -ካ spelling beyond its spelling habit.

**Recommendation: "you heard" — MEDIUM, top of the band.** The batch-30
item-5 shape (ሰሕተተ "error"): the selecting doublet is attested and its
shape is presented in its own entry's citations, the suffix is proven, and
the single rendering is the verb's central sense in this clause. What
keeps it below HIGH is the unattested exact string together with the fact
that neither the doublet nor the stem carries a gloss in this layer, so
the ruling — not a chain — does the work. A ruling accepts ሰማዕካ as
ሰምዐ's suffixed infinitive addressed to the discourse's singular hearer:
"and when you heard this word".

---

## 2. ሰጊዶ — 3M 9:31 (1 token)

### Occurrence

**3M 9:31** — ወኢዓቀቡ ትእዛዘ እግዚአብሔር ዘተምሕሩ አላ ተምህሩ ሰጊዶ ለጣዖት ወኵሉ
ምግባራተ ርሱሐተ ዘኢኮነ መፍትወ ወተጠይሮ በኮከብ ወሰገለ ወጣዖተ ወፍትወተ ወኵሎ
ዘኢይሠምር እግዚአብሔር — "And they did not keep the commandment of God which
they were taught, but they taught ሰጊዶ to an idol, and all the works of
uncleanness (batch 29's ruling) that are not proper, and divination by a
star (flag 8) and sorcery (batch 29's correction) and idols and lust
(batch 29's correction) and everything that God does not serve (batch
29's correction)." The verse is batch 29's own verse — three of its forms
were ruled or corrected there — and its catalogue of the apostates'
curriculum is 3 Meqabyan 9's charge against those who abandoned the
commandment. Our form is the curriculum's first item, the object of
ተምህሩ "they taught": what they taught was prostration directed ለጣዖት,
"to an idol". The Wikisource 3 Meqabyan draft renders the verse (its unit
[31]): "**They learned to bow to idols** and all improper, stained
work—fortune-telling by stars, sorcery, idol worship, evil desires, and
all the work the Lord does not love" — the draft reads our form as the
bowing itself ("to bow"), cited for the sense only (its "learned" for
ተምህሩ is the draft's choice between the verb's two voices).

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሰደዶ, ሰጊደ"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 3M 9:31.

### Evidence

Dillmann n3070: headword **ሰገደ**, "I,1 [סָגַד ܣܓܶܕ سَجَدَ] Subj. ይስግድ:,
**se prosternere vel procumbere coram aliquo, fronte humum tangendo,
honoris testificandi vel adorandi causa**; provolutum in genua vel
prostratum in terra humillime adorare, submisse venerari…" — and the
entry presents the verb's n. act. **ሰጊድ** in its own citations: "ንሰግድ፡
ወሰጊደነ፡ ንገብእ፡ Kuf. 18" ("we will prostrate ourselves, and our
prostration we will repeat" — ሰጊደ-, the construct, + -ነ) and "ዘእንበለ፡
ሰጊድ፡ ዲበ፡ ምድር፡ II Can. Nic. 32" ("without prostration on the ground").
Our form is that n. act. in its **-o shape**: ሰጊድ written with the final
ድ in its seventh order (ዶ), the infinitival form the word takes as a
verb's object — "they taught prostration / to bow" — the shape the draft
independently reads ("to bow to idols"). Canon: ሰጊደ 1×, ሰገደ 11×; the
exact string ሰጊዶ is attested **nowhere** (canon 0×; Dillmann index: no
headword, no body hit). The bulk run's other string, ሰደዶ, construes
nothing here (no such n. act. in this field). In this layer the n. act.'s
plain spelling ሰጊደ stands `unresolved`, gloss NULL (3 tokens — see the
flags' adjacency note), so no chain supports the ruling; the
identification rests on the entry's presentation of ሰጊድ and on the
verse's frame. The TEI spelling is the grid's (LIT5839, ch. 9).

### Analysis

*Attested:* the verb and its senses (ሰገደ n3070, headword); the n. act.
ሰጊድ presented in the entry's own citations, in construct (ሰጊደነ) and
absolute (ሰጊድ) shapes; the verse's frame (the word is the object of
"they taught", directed "to an idol"); the draft's infinitival reading.
*Inferred:* our form is that n. act. in its -o infinitival shape — the
final letter's seventh order carries the -o. *Unknown:* any attestation
of the exact string ሰጊዶ, and a lexicon statement of the -o form as a
form in its own right (the analysis is grammatical, not presented).

**Recommendation: "prostration" — MEDIUM, top of the band.** The batch-30
item-2 shape (ርጥብት "sap"): a regular formation on a presented stem,
selected by the verse's frame and corroborated by the draft's reading,
kept below HIGH because the exact form is attested nowhere and the -o
step is an analysis, not a presentation. The single rendering is the
n. act.'s central sense; the infinitival use in this verse ("they taught
prostration to an idol") is recorded here, not folded into the gloss.

---

## 3. ሰግዱ — 1M 3:5 (1 token)

### Occurrence

**1M 3:5** — ወአውሥአ ንጉሥ ወይቤሎሙ አንትሙ ዓላውያን እፎኑ ኢትሠውዑ ወኢት ሰግዱ
ለአማልክትየ — "And the king answered (flag 3) and said to them: 'You
rebels, how is it that you do not listen (flag 1) and do not ሰግዱ to my
gods (flag 4)?'" The verse is the king's rebuke in 1 Meqabyan 3's martyr
narrative: 3:4 has the saints seized, beaten, bound and brought before
the king, and 3:6 names them in their answer — "the holy and blessed and
chosen and joyful ones, our fathers Abiya and Sila and Fentos, glorious
as a pearl of the sea…" The king addresses them in the plural (አንትሙ
"you", ዓላውያን "rebels"), and his demand is the corpus's fixed pair of
cultic acts — hearing/obeying and prostrating — directed ለአማልክትየ, to
his gods. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is
claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሰደዱ, ሰገዱ, ሰግሉ, ሰግላ, ስግዱ,
ትሰግዱ, ንግዱ, ይሰግዱ, ግዱ"; missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution". Refs: 1M 3:5.

### Evidence

The form is the 2mpl imperfect of **ሰገደ** (n3070, quoted at item 2)
**minus its ት- prefix — because the prefix stands in the preceding
token**: the clause runs ወኢት ሰግዱ, where ወኢት is ወ + ኢ (negation) + ት,
the imperfect's person prefix, cut off by the tokenizer and left at the
end of the negative token. The parallel first verb keeps its prefix
inside its token: ኢትሠውዑ (ኢ + ትሠውዑ, flag 1) — the two verbs of the
pair are tokenized differently, one's prefix inside, the other's split
off. That the complete form is ትሰግዱ is not conjecture: canon has
**ትሰግዱ 2×**, and one of this corpus's own verses writes the same
collocation whole — 2M 7:2, "ወእለ ትሠውዑ ወትሰግዱ ሎሙ — and those who
listen and prostrate themselves to them" (flag 1's quotation), the
second verb carrying its ት. The stem's other canon shapes: ይሰግዱ 31×
(3mpl), ሰገዱ 13× (perfect 3mpl "they prostrated"); the exact string
ሰግዱ as an independent word is 0× — it is also, in shape, the verb's
imperative plural, but the frame excludes the imperative reading: the
clause is a negative rebuke ("how is it that you do **not**…"), parallel
to the imperfect ኢትሠውዑ, not a command. The bulk run's other strings
answer themselves: ሰገዱ is the perfect (wrong tense for the negative
imperfect frame), ይሰግዱ is 3mpl (the king addresses the saints, not a
third party), and ሰግሉ / ሰግላ / ንግዱ / ግዱ are not this verb. The TEI
spelling is the grid's.

### Analysis

*Attested:* the verb (ሰገደ n3070, headword); the complete 2mpl form
ትሰግዱ (2× canon, and written whole in this corpus's parallel verse,
2M 7:2); the plural addressees and the negative-imperfect frame; the
parallel verb's prefix carried inside its own token in the same clause.
*Inferred:* the ት at the end of ወኢት is this verb's prefix, split off by
the token cut — an inference from the parallel structure, not a
presentation. *Unknown:* any attestation of ሰግዱ as a standalone word in
this function (canon 0×).

**Recommendation: "you (pl.) prostrate" — MEDIUM, top of the band.** The
identification is unambiguous in context — headword stem, the plural
ending -ኡ, the parallel verse writing the whole form — and the single
rendering gives the form's own contribution (the negation and the ት-
stand in the neighbouring tokens and carry their own rows). What keeps
it below HIGH is that the form as tokenized is incomplete: its prefix is
in the preceding token, and completing it is an analysis across the
token boundary, however certain. A ruling accepts ሰግዱ as the 2mpl
imperfect of ሰገደ with its prefix carried by ወኢት: "and do not
prostrate to my gods".

---

## 4. ሰፊደ — 2M 9:4 (1 token)

### Occurrence

**2M 9:4** — ወአንተኒ በከመ መምህርከ አበይከ ሰፊደ ለእግዚአብሔር አምላክከ — "And
you also, just as your teacher refused (አበይከ) ሰፊደ to the Lord your
God…" The verse is the application of the two verses before it: 9:2
names the addressee's teacher — "for you, your teacher is Sabellianus
(a name of Satan, per tail batch 1's ruling), who brought upon his own
head the sin of the whole world, because he misled our father Adam by
his pride" — and 9:3 states the general case: "እስመ ዘአበየ ሰጊደ ለግብረ
አምላኩ በአዕብዮ ርእሱ ወበግዝፈት ክሣዱ — for he who refused **ሰጊደ** to the work
of his God, by magnifying himself and by the thickness of his neck
(stiff-neckedness)…" Verse 4 then turns the same construction on the
addressee: same verb (አበየ, n5647 "nolle, recusare, denegare" — the
form አበይከ wears that entry in this layer, as a dump), same
ለ-phrase to God, and in the slot where 9:3 has ሰጊደ, 9:4 has our form.
The Wikisource 2 Meqabyan draft renders the verse (its unit [4]): "**You
also have refused to bow before your Creator, the Lord, just as your
teacher the Devil did**" — the draft reads our form as the bowing, i.e.
as 9:3's word.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሰደደ, ሰዲደ, ሰገደ, ሰጊደ, ሰፊሖ,
ሰፊራ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 2M 9:4.

### Evidence

First, the negative result, stated plainly: **the stem ሰፈደ is in no
lexicon on hand.** Dillmann has no headword ሰፈደ, ሰፊድ or ስፍድ (CSV
checked); the Lampy Dillmann index returns no headword and no body hit
for ሰፊደ or ሰፈደ; canon attests ሰፊደ, ሰፈደ and ሰፊዳ 0× each. There is
no lexeme for this spelling to be. What there is, is the doublet in the
immediately preceding verse: **ሰጊደ**, the n. act. of ሰገደ (n3070,
presented at item 2: "ንሰግድ ወሰጊደነ ንገብእ Kuf. 18"), standing in the
identical construction — አበየ + [the word] + ለ + God — one verse earlier,
in a passage built as statement (9:3) and application (9:4: "and you
**also**, **just as** your teacher…"). The draft, translating
independently, renders both verses with the bowing. Our form differs
from the doublet in one letter — ፊ for ጊ — a substitution for which no
mechanism can be stated: ፊ/ጊ is not one of the layer's standing fold
pairs, and no scribal rule on hand produces it. The bulk run's other
strings are not lexemes in this field (ሰደደ, ሰዲደ, ሰፊሖ, ሰፊራ construe
nothing with አበየ … ለእግዚአብሔር). Two further limits belong on the
record. The doublet itself is **unglossed** in this layer (ሰጊደ,
3 tokens, route `unresolved`, gloss NULL — and in no bulk residue list;
see the flags' adjacency note), so no chain can settle our form through
it. And the identification, however strongly the parallel presses it,
rests on that parallel and the draft — there is no attestation of ሰፊደ
as ሰጊደ's variant anywhere. The TEI spelling is the grid's (LIT5840,
ch. 9).

### Analysis

*Attested:* the construction's doublet — ሰጊደ in the identical
አበየ … ለ- frame at 9:3, one verse earlier, in a statement-and-
application pair; the n. act. ሰጊድ presented in n3070's citations; the
draft's "refused to bow" for this verse. *Inferred:* our string is that
n. act. written with ፊ for ጊ. *Unknown:* the substitution's mechanism;
any attestation of the string ሰፊደ outside this verse (canon 0×,
Dillmann 0); any lexeme of the spelling ሰፈደ at all.

**Recommendation: "prostration" — MEDIUM, top of the band.** The
adjacent-verse doublet in an identical construction is the strongest
evidence short of attestation this discipline admits, and the only
rival — a lexeme ሰፈደ — does not exist in any source on hand; what
keeps it below HIGH is that the doublet is adjacent-verse rather than
same-verse, the letter substitution is unexplained, and the doublet is
itself still unglossed, so no chain supports the ruling. The single
rendering is the n. act.'s central sense, the same word 9:3 uses: "just
as your teacher refused prostration to the Lord your God". If Kit
prefers the draft's verbal colour, "bowing" says the same thing; the
noun is recommended for consistency with the layer's n. act. glosses.

---

## 5. ሲሰዮሙ — 1M 13:24 (1 token)

### Occurrence

**1M 13:24** — ወለእስራኤል አኅለፎ በእግር እንተ ማዕከለ ባሕር ወአልቦ ወኢምንተኒ
ዘረከቦሙ እኪት እምግብፃውያን ወአብጽሖሙ ውስተ ደብረ ሲና ወበህየ ሲሰዮሙ መና 4ዓመተ —
"And for Israel — he made them pass on foot through the midst of the
sea, and there was no evil at all that they found for them from the
Egyptians (flag 6), and he brought them up to Mount (flag 7) Sinai, and
there ሲሰዮሙ them manna [4ዓመተ — the numeral as Kit ruled it] years."
(The verse's middle words አኅለፎ, ወአብጽሖሙ and ወበህየ are unglossed; the
translation gives the established words and the item's own clause in
full.) The verse is 1 Meqabyan 13's Exodus retelling in one breath —
sea, Sinai, manna — and our form is its last verb: what God did with
the manna, for them (the -ኦሙ is Israel), in the wilderness years.
Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ረሰዮሙ, ሲሳዮሙ, ሴሰዮሙ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 13:24.

### Evidence

Dillmann n3015: headword **ሴሰየ**, "quadril. I [vicinum videtur זוּן…]
**alere, nutrire, cibum vel victum praebere, sustentare** animalis,
homines; c.c. Acc. vel dupl. Acc.: Gen. 7,3; ከመ፡ እሴሲክሙ፡ Gen. 45,7;
Gen. 45,11; Gen. 50,21…" — "to feed, nourish, provide food", the
Genesis verb of Joseph feeding his family, governing a double object
(the fed and the food) exactly as here (ኦሙ "them" + መና "manna" — መና
itself glossed in this layer, "manna"). The bulk run's selecting target
**ሴሰዮሙ** — the perfect of that verb + the 3mpl object suffix — is
attested 1× in canon; the imperfect suffixed shape ይሴስዮሙ is 2×. Our
form differs from the selecting target only in the first syllable's
vowel — ሲ for ሴ, the same consonant ስ in its other vowel order, the
batch-30 item-5 configuration (ሰሕተተ for ስሕተተ). The other bulk
strings answer themselves: ረሰዮሙ would be ረሰየ "he laid on" (batch
28's verb) + "them" — laying-on takes no manna object and belongs to
other frames; ሲሳዮሙ is not a lexeme. In this layer the stem ሴሰየ has
**no row of its own**; the lexeme is present only through batch 29's
correction of its relative ዘይሴስያ ("who nourishes her", n3015), so no
chain can settle our form. The exact string ሲሰዮሙ is attested nowhere
(canon 0×; Dillmann index: no headword, no body hit).

### Analysis

*Attested:* the verb and its senses (ሴሰየ n3015, headword), with the
double-object construction our verse shows; the suffixed perfect
ሴሰዮሙ 1× in canon and the suffixed imperfect 2×; the lexeme's
presence in this layer via batch 29's ዘይሴስያ correction. *Inferred:*
our string is that suffixed perfect written with the first vowel
lowered (ሲ for ሴ). *Unknown:* any attestation of the exact string
ሲሰዮሙ, and a stated mechanism for the vowel choice beyond the
witness's spelling habit — the same unknown batch 30 recorded for
ሰሕተተ.

**Recommendation: "he fed them" — MEDIUM, top of the band.** A unique
one-edit variant target whose stem is a headword and whose construction
(double object: them + manna) is the entry's own; kept below HIGH by
the unattested exact string and the unglossed state of every relative
in the layer, on the batch-30 item-5 pattern. The single rendering is
the perfect's sense in this narrative verse: "and there he fed them
manna".

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሰማዕካ | 3M 2:17 | "you heard" | MEDIUM, top (the suffixed infinitive of ሰምዐ n2545, presented in the entry's own citations with other suffixes — ሰማዕክሙ Jer. 33:11, ሰማዕክዎ Hez. 2:2; the 2ms doublet ሰማዕከ is 22× in canon but stands unglossed in this layer, as does ሰማዕ itself, so no chain fires; our -ካ spelling is unattested) |
| 2 | ሰጊዶ | 3M 9:31 | "prostration" | MEDIUM, top (the n. act. ሰጊድ of ሰገደ n3070, presented in the entry's own citations — ሰጊደነ Kuf. 18 — in its -o infinitival shape as the object of "they taught … to an idol"; the draft reads "to bow"; the exact form is attested nowhere) |
| 3 | ሰግዱ | 1M 3:5 | "you (pl.) prostrate" | MEDIUM, top (2mpl imperfect of ሰገደ n3070 whose ት- prefix stands in the preceding token ወኢት — the parallel verb ኢትሠውዑ keeps its prefix inside its token, and 2M 7:2 writes the same collocation's ትሰግዱ whole; the identification is unambiguous, the completion across the token boundary is an analysis) |
| 4 | ሰፊደ | 2M 9:4 | "prostration" | MEDIUM, top (no lexeme ሰፈደ exists in Dillmann, the index, or canon; the identical construction at 9:3, one verse earlier, has ሰጊደ in this slot, and the draft renders this verse "refused to bow"; the ፊ for ጊ substitution is unexplained and the doublet itself is still unglossed) |
| 5 | ሲሰዮሙ | 1M 13:24 | "he fed them" | MEDIUM, top (unique one-edit target ሴሰዮሙ, 1× canon, the suffixed perfect of headword ሴሰየ n3015 "alere, nutrire", in the entry's own double-object construction — them + manna; our first vowel is lowered, ሲ for ሴ, the batch-30 item-5 shape; exact string unattested) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk needed no skip — indices 124–128 were all unsettled as recorded.
If all five settle as recommended, **five** rows change from null:
**4,155 → 4,160 forms, 13,065 → 13,070 tokens** (+5/+5). The live-error
flags at the head of this file — ኢትሠውዑ (1 token) and ትሠውዑ (1), ወአውሥአ
(4), ለአማልክትየ (5), እምዘአፉከ (1), እምግብፃውያን (1), ደብረ (1), በኮከብ (1);
15 tokens in all — are replacement-only and change no totals. Two of the
flag replacements (flags 1–2) are themselves graded MEDIUM and are stated
as such in the flag entries; the other six carry HIGH-grade counter-glosses
from their own headwords. The batch-30 / tail-batch-2 cascade check found
no candidates, so no cascade gains ride with this batch.
