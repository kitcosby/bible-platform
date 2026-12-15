# Batch 27 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 26, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 27 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 102 (batch 26, indices
97–101 — ምይእዜ, ምድሌሁ, ምግባ, ምግባሪኪ, ምግባሮን — has been ruled and applied),
checking every candidate against the live layer read-only (`bible_v2.db`,
`mode=ro`). (The Lampy study copy named in earlier passes,
`bulk_layer2_variants.json`, is not present on the host; the local
`BULK_RUN_2026-12-14.json` is the same list the batch-25 and batch-26 walks
used, and its indices 92–96 and 97–101 reproduce batches 25 and 26 exactly,
which cross-checks the numbering.) **One skip was needed**: index 102's
ሠመርክዎ (1M 29:17) already wears a gloss in the layer (route `segmentation`,
recorded target ሠመረ, entry n1736 — the ሠመረ "sing/psalm" family entry dump,
"rad. inus., ut videtur i.q. זבר, זמר…"), so it is settled for walk purposes
and was not taken; the batch is indices **103–107** — ሠርጕሰ, ሠናይትሰ, ሠዓርክዎ,
ሥራናይ, ሥርናይሰ — all one-token forms, all currently null-gloss in the layer,
all route `unresolved` with recorded target NULL. The standing holds ለሌሎሙ,
ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list and
were not passed; neither of the two known split-word pairs awaiting their own
rulings (ትእም + ርተ at 3M 1:13, ወፈ + ጠሮ at 3M 4:10) is in this stretch either,
and no new split-word pair was noticed among the unglossed forms in the five
verses (see the flag section's adjacency notes). Live glossed totals verified
before the walk: **4,118 forms / 13,026 tokens** (null-gloss residue 5,158
forms / 9,268 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline is
the standing 176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target, so no
recorded-target chain can fire for any of them; none is a recorded construct
of a glossed stem (items 1, 2 and 5 are stem + enclitic, items 3 and 4 are
suffix/variant forms — none is a construct-state noun), so the
uncited-construct class cannot fire either. All five stay case-by-case for
ruling, at the grades stated. There is no hold in this batch. The batch-26
cascade check is reported in its own section below the flags: no chain or
construct candidates exist; the only finds are paradigm relatives of
ምግባሪኪ, recorded there as adjacency, not as cascade gains.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.
Three of the five items (1, 2, 5) carry the topicalizing enclitic **-ሰ**
("as for"). The recommendations give the plain stem gloss, with the enclitic
noted in each analysis; Kit's one ruled -ሰ form, ወአለሰ "and as for
(those who…)", shows the alternative shape ("as for adornment" etc.) if he
prefers the topicalizer carried in the gloss string.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords; the local
`dillmann_index.json` headword/body maps were also consulted — ሠርጕ
body-maps to ሰርጕ n2623, ሠናይት body-maps to ሠናይ n1876, ሥርናይ is a headword
at n1790/n1941); the corpus itself (`bible_v2.db`: `meqabyan_words` +
`verses` + `meqabyan_gloss`, read-only); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus; the
TEI spellings of all five items spot-checked — ሠርጕሰ stands in
LIT5839ThirdEthioMaccabees.xml, ሠናይትሰ and ሠዓርክዎ in LIT1819Maccab.xml,
ሥራናይ and ሥርናይሰ in LIT5840SecondEthioMaccabees.xml, as the grid has them);
the local study copy of `canon_forms.json` (`~/workspace/meqabyan-gloss-work/`,
82 canon files, 518,791 tokens) — reachable this pass, so canon attestation
counts are cited and were re-read from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Book 93 (items 2–3) is Ge'ez-only by Kit's ruling, so no draft
rendering is claimed for them; the 3 Meqabyan draft is cited at item 1 and
the 2 Meqabyan draft at items 4–5 and at flag 6, whose verses they render.

A note on the batch's shape: three of the five (items 1, 2, 5) are the same
construction — an attested noun stem carrying the topicalizing enclitic -ሰ —
and two of those stems are already glossed in the layer in their bare form.
Item 3 is a first-person perfect with a suffix cluster its own verse proves;
item 4 is a plene spelling of the wheat word, standing in a sowing parable
one chapter away from item 5's wheat verse. Three HIGHs (items 1, 2, 5 —
item 2's basis is stated in full, with its demotion condition), two at
MEDIUM, both at the top of the band. The flag haul is the largest yet:
eight wrong live glosses in the five verses and their immediate passage,
seven of them citation-word matches.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Eight flags, 16 tokens in all, in the five items' verses and (flag 1) the
verse immediately before item 1's. Every row below was re-read from the live
DB in this pass; all carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. Seven of the eight are the
recurring citation-word class: the form merely *occurs inside* the entry
whose text it wears — flags 2, 3 and 8 wear entries whose own citations
contain the flagged form itself, which betrays the mechanism. Flag 5 is the
same wrong numeral entry batch 26 corrected on a sister form.

1. **ሠርጐ (1 token: 3M 10:21, the verse before item 1's) — "adornment of"
   wearing the "likeness" entry.** Its live gloss (route `dillmann_body`,
   entry n1268) is the text of **ምስል** "similitudo, forma, figura" (n1268:
   "subst. , plerumque m. , Pl. ምሰል፡, ምስላት፡, አምሳል፡ Pl. Pl. ምሳላት፡
   (Deut. 12,3; Deut. 7,5 ann.) similitudo , forma , figura Koh. 7,14
   var.…"). The form is the construct of **ሰርጕ** "ornatus, ornamentum"
   (n2623): "አኮ ዝንቱ ዘይደሉ ሠርጐ ብእሲ — this is not the adornment that
   befits a man", the sentence item 1's verse answers. No likeness is in
   the passage. Counter-gloss available: "adornment of" (n2623).
   Removed gloss begins: "subst. , plerumque m. , Pl. ምሰል፡, ምስላት፡,
   አምሳል፡ Pl. Pl. ምሳላት፡ (Deut. 12,3; Deut. 7,5 ann.) similitudo , for".
2. **ለገባርያነ (4 tokens: incl. 1M 21:17 and 1M 21:18, item 2's verse) —
   "for the workers" wearing the "be like one another" entry.** Its live
   gloss (route `dillmann_body`, entry n1264) is the text of **ተማሰለ**
   (n1264: "III,3 sibi invicem similes esse , inter se aequales esse ,
   aequiparare : Ex. 38,15; ዘኢይትማሰል፡ ነገር…") — and that entry's own
   citations contain our form: "ይትማሰሎሙ፡ ለገባርያነ፡ ብርት፡ μιμεῖται
   Sap. 15,9" ("he imitates the workers in bronze"), which is how the
   match was made. The form is ለ + ገባርያነ, the plural of **ገባሪ**
   "factor, worker" (n8431: "n. ag. , fem. ገባሪት፡, Pl. m. ገባርያን…");
   at 21:17 it stands in "ለገባርያነ እኪት — to the workers of evil" and at
   21:18 in item 2's own clause. No likening is in either verse.
   Counter-gloss available: "for the workers" (n8431). Removed gloss
   begins: "III,3 sibi invicem similes esse , inter se aequales esse ,
   aequiparare : Ex. 38,15; ዘኢይትማሰ".
3. **ታፈቅር (1 token: 3M 10:22, item 1's verse) — "you love" wearing an
   "agitation" entry.** Its live gloss (route `dillmann_body`, entry
   n8349) is the text of **ነገሥጋሥ** (n8349: "subst. concitatio ,
   commotio , agitatio , aestus : ኦአርጌንስ፡ (Origenes) ሀዋኪ፡ እፎ፡ ታፈቅር፡
   ነገሥጋሠ…") — again the entry's citation contains the flagged string,
   in an Origen sentence where the verb does other work. Our form is the
   2ms imperfect of አፈቅረ "to love", of **ፍቅር** "amor" (n9941):
   "ወእንዘ ታፈቅር ቢጽከ ከመ ነፍስከ — while you love your neighbour as
   yourself", the Leviticus 19:18 command, and the draft renders it so
   ("loving your companion as yourself"). Counter-gloss available:
   "you love" (n9941). Removed gloss begins: "subst. concitatio ,
   commotio , agitatio , aestus : ኦአርጌንስ፡ (Origenes) ሀዋኪ፡ እፎ፡ ታፈቅር፡
   ነገሥጋሠ".
4. **ወበሎ (1 token: 1M 6:25, item 3's verse) — "and say to him" wearing
   a "soldier" entry.** Its live gloss (route `dillmann_body`, entry
   n12493) is a Leslau entry for **አሽከር** "soldier" (n12493: "ʾaškar
   subst. soldier ፈኑ፡ ሊተ፡ አሽከር፡ ‘ Schicke uns {should be ‘mir’}
   Soldaten! ’ 41 l. 19 (…"). The form is ወ + በሎ, the imperative
   "say to him" of the verb "to say" (ብህለ family; በሎ "say to him"
   stands 32× in canon as the standard speech formula): "ሑር ንግር ወበሎ
   ከመዝኑ — go, speak, and say to him: thus…". No soldier is in the
   verse. Counter-gloss available: "and say to him". Removed gloss
   begins: "ʾaškar subst. soldier ፈኑ፡ ሊተ፡ አሽከር፡ ‘ Schicke uns {should
   be ‘mir’} Soldaten! ’ 41 l. 19 (".
5. **መንግሥቱ (6 tokens: incl. 1M 6:25, item 3's verse) — "his kingdom"
   wearing the numeral "one" — the batch-26 flag-1 entry again.** Its
   live gloss (route `fold_canon`, recorded target መንግስቱ, entry n5433)
   is the text of **አሐዱ** "one" (n5433: "n. numer., fem. አሐቲ፡ (pro
   አሐድቲ፡), Acc. m. አሐደ፡, fem. አሐተ፡ (gramm. § 158); raro c. pron.
   su…"). Batch 26 corrected the same entry off the sister form
   በመንግሥቱ; the bare suffixed form still wears it: "ወአንበረከ ዲበ መንበረ
   መንግሥቱ — and set you on the throne of his kingdom". The form is the
   3ms-suffixed form of **መንግሥት** "regnum" (n5194). No numeral is in
   any of its verses. Counter-gloss available: "his kingdom" (n5194).
   Removed gloss begins: "n. numer., fem. አሐቲ፡ (pro አሐድቲ፡), Acc. m.
   አሐደ፡, fem. አሐተ፡ (gramm. § 158); raro c. pron. su".
6. **ትሬእያ (1 token: 2M 16:4, item 4's verse) — "you will see" wearing
   the "make old" entry.** Its live gloss (route `dillmann_body`,
   recorded target አብለየ, entry n3806) is the text of **አብለየ** II,1
   (n3806: "II,1 vetustescere sinere vel facere , vetustate, senio,
   putredine consumere : ኢያብልይዎ፡ sc. …"). The string is a true
   homograph and the disclosure belongs with the flag: that entry's own
   Fal. f. 67 citation contains a ትሬእያ token, filed by Dillmann under
   አብለየ — so the lexicon's filing of the string is divided, and the
   match is a citation-word match of a divided string. In *this* verse
   the frame selects the other lexeme: "ወይእዜኒ ትሬእያ አመ ትብጽሐከ ዕለተ
   ፍዳከ — and now you will see when the day of your recompense reaches
   you", a prophetic threat whose verb is **ርእየ** "to see" (n2239,
   Imperf. ይሬኢ); the draft renders it "you will see this truth in the
   hour your hardship arrives". Counter-gloss available: "you will see"
   (n2239). Removed gloss begins: "II,1 vetustescere sinere vel facere ,
   vetustate, senio, putredine consumere : ኢያብልይዎ፡ sc. ".
7. **ይሠቀይ (1 token: 2M 17:6, item 5's verse) — "is watered" wearing
   the "except" entry.** Its live gloss (route `fold_dillmann`, recorded
   target ይሰቀይ, entry n5735) is the 3,949-character text of **እንበለ**
   "nisi, except" (n5735: "[compositum ex እም፡ si et በል፡ (i.e. בַּל non )
   in st. constr. gramm. § 57, ut proprie significet nisi ]…"). The form
   is the imperfect of **ሰቀየ** "rigare, irrigare" (n2669, Subj. ይስቂ):
   "ወዕፀ ወይንሂ ከማሁ ይሠቀይ በማይ — and the vine tree likewise is watered
   with water"; the draft renders the clause "a grapevine drinks
   water". No exception is in the verse. Counter-gloss available:
   "is watered" (n2669). Removed gloss begins: "[compositum ex እም፡ si
   et በል፡ (i.e. בַּל non ) in st. constr. gramm. § 57, ut proprie signi".
8. **ወይነሥእ (1 token: 2M 17:6, item 5's verse) — "and it takes up"
   wearing the "paint the eyes" entry.** Its live gloss (route
   `dillmann_body`, entry n6029) is the text of **ከሐለ** (n6029: "I,1
   כָּחַל ܟܚܰܠ, كَحَلَ Subj. ይኵሐል፡, illinere , oblinere oculos, in specie
   tingere vel fucare stibio…") — whose Sx. citation further on contains
   a ወይነሥእ token, the match's source. The form is ወ + ይነሥእ, the
   imperfect of **ነሥአ** "suscipere, tollere, elevare" (n4801; ይነሥእ
   stands 37× in canon): "ወይነሥእ ማየ አህባለ ሥርው ደቃቅ — and it takes up
   water [through] the cords of fine roots". No eye-painting is in the
   verse. Counter-gloss available: "and it takes up" (n4801). Removed
   gloss begins: "I,1 כָּחַל ܟܚܰܠ, كَحَلَ Subj. ይኵሐል፡, illinere ,
   oblinere oculos, in specie tingere vel fuc".

Adjacency notes (unglossed verse-mates and near forms, not flags): the
bare form ገባርያነ (5 tokens, incl. this chapter) is null-gloss — flag 2's
form with its ለ- is the glossed one. ወሀብክዎ "I gave him" (1M 6:25) is
null-gloss; it is item 3's suffix-cluster doublet, not a split fragment.
Verse-mates checked and **not** flagged: አላ (3M 10:22, n5380, its own
entry); ለብእሲ (n4018, own lexeme, entry grain); ንጽሕና (n5278, own
headword); ወአእምሮ (n5454, own lexeme); ዘእንበለ (n7641, the እንበለ pointer —
its own lexeme, unlike flag 7's form); ኑፋቄ (n5344, own headword);
ወእንዘ (n5756, own); ከመ (n6045, its own entry — the batch-16 correction —
passim). በእደ "in hand" (1M 21:18, brief, correct); ዚአሁ (n7642 pointer,
own lexeme); እምእግዚአብሔር (n8605, own entry, grain). እስመ (1M 6:25,
n5548, own); መንግሥተ "kingdom of" (brief, correct); ወሶበ "and when"
(n2677, the batch-23 correction); ከመዝኑ (n6045 via body, own lexeme);
ትትዒየሮ (kit_ruling_variant, n3740 — a Kit-ruling row, stands by the
batch-26 precedent); ዘአንገሠከ (n5188, own); ላዕል (n415, own entry, grain);
እስራኤል (n10753, own); ዲበ (n7980, own). አመ (2M 16:4, n5435, own);
ዕለተ "time of" (brief, own); ፍዳከ (n10074, own); አንተ (n5739, own);
እክል (n5774, own headword, grain). በአምሳለ "in likeness" (2M 17:6,
brief, own lexeme — the genuine likeness word of the corpus, unlike
flag 1's form); መንፈሰ "spirit of" (brief, own); እግዚአብሔር (n8605, own);
ወዕፀ "and tree, wood" (brief, own); ሥርው "root" (brief, own lexeme);
ደቃቅ (n7959 pointer, own). Unglossed verse-mates with no live gloss to
correct: ወጥበብ, ወተፋቅሮ, በንጽሕ, ቢጽከ, ነፍስከ (3M 10:22); ይፍዲ
(dillmann_body_ambiguous), ሠናያተ, ተአዘዞ, ይዕቀቦሙ (1M 21:18); ወሀብክዎ,
ይግበር, ፈቃድየ, ገቢረ, ሑር, ንግር, መንበረ, ሕዝቡ (1M 6:25); ወይእዜኒ, ትብጽሐከ,
ይበቍል, እመሂ (2M 16:4); ኅጠተ, ዘተነፍሐት, ነባቢት, ወይንሂ, ከማሁ, በማይ, ወይገብር,
ሥርወ, አህባለ (fold_ambiguous) (2M 17:6). Split-word pairs noticed among
unglossed forms in these verses: **none** — no adjacent pair of non-words
presents as one word split in two (ወሀብክዎ and ሥርወ are complete forms).

Cascade check against batch 26 (Kit's class approval, 2026-12-15): the
forms batch 26 glossed (ምይእዜ, ምድሌሁ, ምግባ, ምግባሪኪ, ምግባሮን) were checked
three ways. (a) Recorded-target chains in the live layer: **no** unglossed
row records any of the five as its target. (b) The bulk lists (medium,
low, still_unresolved): **no** entry outside the batch-26 items' own
records names any of the five as a candidate target (ግባሮሙ's candidates
name ምግባሮሙ — the standing unglossed relative, not a batch-26 form).
(c) Uncited constructs: **no** unglossed form is the construct (-ተ/-ት) of
any of the five. **No cascade candidates from batch 26 exist to report.**
Adjacency only (not cascade — no recorded target and no construct shape):
the ምግባሪ- paradigm relatives ምግባሪከ (14 tokens, route `unresolved`,
target NULL), ምግባሪነ (1 token, `unresolved`, target NULL) and ምግባሪክሙ
(3 tokens, `segmentation`, recorded target ምግባሪከ — itself unglossed, so
no chain can fire through it) remain unglossed and await the walk in their
own right, exactly as ምግባሮሙ (23 tokens, recorded target ምግባሮ, which has
no row in the layer) does. Standing collateral: **ምግባርኪ (3 tokens,
1M 12:1, 12:24, 12:33) remains unglossed** — Kit's batch-26 ruling was not
extended to it, and it still awaits an express extension ruling. No
batch-27 item touches it: all five items here are ሠ/ሥ-initial stems of
other lexemes, and none of their verses is in 1M 12.

---

## 1. ሠርጕሰ — 3M 10:22 (1 token)

### Occurrence

**3M 10:22** — አላ ሠርጕሰ ለብእሲ ንጽሕና ወጥበብ ወአእምሮ ወተፋቅሮ በንጽሕ ዘእንበለ
ተቃንዖ ወሕመሚ ዘእንበለ ኑፋቄ ወጽልዕ ወእንዘ ታፈቅር ቢጽከ ከመ ነፍስከ — "But
ሠርጕሰ for a man [is] purity and wisdom and knowledge and love, in purity
without envy, and pain without division and hatred, while you love your
neighbour as yourself." The verse is the turn of a two-verse argument.
10:20–21 renounces the world's adornment — dainty foods, fine and thin
garments, being adorned (ተሠርግዎ) with gold and silver, precious stones —
and closes "አኮ ዝንቱ ዘይደሉ ሠርጐ ብእሲ — this is not the adornment that
befits a man" (flag 1). 10:22 answers with the true one: the virtues
themselves. The Wikisource 3 Meqabyan draft renders the verse: "The true
**ornament** of a person is purity, wisdom, and knowledge—loving one
another as is right, without envy, jealousy, doubt, or quarrels. It is
loving your companion as yourself."

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሠርጕ, ሠርጕኪ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 3M 10:22.

### Evidence

Dillmann n2623: headword **ሰርጕ**, "subst. , plerumque m. , Pl. ሰርጓት፡
**ornatus , comtus , cultus , ornamentum**: ሰርጐ፡ ያክንት፡ κλῶσμα
ὑακίνθινον Sir. 6,30; κόσμος Koh. 12,9; ሰርጐ፡ ወርቅ፡ Ex. 32,2; … ሠናይ፡
ሰርጕ፡ εὐκοσμία Sir. 45,7…" — "adornment, ornament". The entry's own
Leslau tail records our spelling as a variant of the headword: "ሠርጕ፡
śargʷ … **ornament, adornment, trappings, beautification, beauty**". The
layer already acts on that equation: the bare form ሠርጕ (1 token) is
glossed in the layer from this very entry (route `dillmann_body`,
recorded target ሰርጕ, n2623), and the local `dillmann_index.json`
body-maps ሠርጕ to ሰርጕ n2623. The witness itself supplies a same-passage
doublet in the ሠ spelling: 10:21's construct **ሠርጐ** ብእሲ, "a man's
adornment", in the same frame (its own row is flag 1). Canon: ሰርጕ 2×,
ሠርጕ 0×, ሰርጐ 9×. Our form adds one element to the attested stem: the
topicalizing enclitic **-ሰ** ("as for"), the particle that opens a
contrasted topic — አላ ሠርጕሰ "but as for adornment" answering 10:21's
renunciation — and a proven affix of the language (Kit's own ruled
ወአለሰ "and as for (those who…)" carries it). The bulk run's other
target, ሠርጕኪ "your (fs) adornment", has no row in the layer and
nothing to stand on in the passage: the address is to the generic
ብእሲ "man", the verse's second person is the masculine ታፈቅር, and a
2fs suffix would strand the clause without its topic.

### Analysis

*Attested:* the stem and its senses (n2623, headword); the ሠ spelling
of the stem, recorded in the entry's own Leslau tail and already
glossed from that entry in this layer; the stem in the ሠ spelling in
this witness, one verse earlier, in the same "man's adornment" frame;
the enclitic -ሰ and its topicalizing function; the draft's "the true
ornament of a person". *Inferred:* nothing beyond the segmentation —
stem + enclitic is the whole form. *Unknown:* any attestation of the
exact string ሠርጕሰ itself, in canon or corpus (canon 0×).

**Recommendation: "adornment" — HIGH (lexicon attestation for the stem
in both spellings + unambiguous proven-affix analysis).** Every element
is attested: the stem is a headword, its ሠ spelling is the lexicon's
own recorded variant and this witness's own usage at 10:21, and the
only addition is the proven topicalizing enclitic. The single rendering
is the entry's headword sense; if Kit prefers the topicalizer carried
in the string, the ወአለሰ precedent gives "as for adornment".

---

## 2. ሠናይትሰ — 1M 21:18 (1 token)

### Occurrence

**1M 21:18** — ለገባርያነ ሠናይትሰ ከመ ይፍዲ ሠናያተ ተአዘዞ እምእግዚአብሔር በእደ
ዚአሁ ከመ ይዕቀቦሙ — "And for the workers of ሠናይት, that he may redeem
the good deeds (ሠናያተ) commanded by God by his hand, that he may keep
them." The verse is the second member of the chapter's great parallel.
21:17 ends the evil member: "…and he will repay the fruit of their
deeds to those who do evil **ለገባርያነ እኪት — to the workers of evil**,
when he repays evil". 21:18 turns to the good member with the same
opening words, ለገባርያነ + the contrary abstract: **ሠናይት**. 21:19
continues of the same company, "and he too, that he may keep the
commandment… that he may do good (ሠናየ) and give them eternal life".
Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሠናይሰ, ሠናይት, ሠናይትኒ,
ሠናይትአ, ሠናይትከ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 21:18.

### Evidence

Dillmann n1876: headword **ሠናይ**, "adj. καλός… **fem. ሠናይት**፡ raro
ሣኔት፡ (Jud. 8,32)" — the entry presents our stem as the adjective's
feminine form, and cites its abstract use in the same breath of the
entry: "ሠናይተ፡ ሥን፡ ወግዕዝ፡ Jsp. p. 321" — "beauty/goodness of conduct
and character", the construct of the abstract noun. The root family is
n1870/n1871 (ሠነየ "bonum, pulchrum esse… **bonum i.e. probum vel
egregium**"). Canon attests the form massively: ሠናይት 98×, its
construct ሠናይተ 34×. The local `dillmann_index.json` body-maps ሠናይት
to ሠናይ n1876. The verse's grammar fixes the abstract sense: ለገባርያነ
is masculine plural, so ሠናይት cannot be its feminine adjective; it
stands as the topicalized abstract in apposition — "the workers of
goodness" — the exact counterpart the parallel requires, since 21:17's
member is built on the abstract እኪት "evil". The same verse's ሠናያተ
"the good deeds" (the adjective's plural used substantivally, 17×
canon) and 21:19's verb ሠናየ "do good" keep the whole passage inside
this one lexeme's moral sense. The layer's own row for the bare stem
ሠናይት (1 token elsewhere) is null-gloss with recorded target ሠናይተ —
the stem is unglossed in the layer, so this item is not a chain; it is
the stem's first ruling. Our form adds the topicalizing enclitic -ሰ
(item 1), marking the turn from the evil member to the good one. The
bulk run's other targets are the stem wearing suffixes (ሠናይትኒ
"goodness of me(?)", ሠናይትአ, ሠናይትከ "your goodness") or the bare
adjective minus a letter (ሠናይሰ) — none construes after ለገባርያነ in
this parallel, and none has a row in the layer.

### Analysis

*Attested:* the stem as the entry's presented feminine form (n1876,
headword entry); its abstract use, cited inside that entry (ሠናይተ ሥን
ወግዕዝ); the form 98× canon; the chapter's parallel structure (እኪት ∥
ሠናይት after the identical ለገባርያነ); the enclitic -ሰ. *Inferred:*
that the abstract here is the moral "goodness" rather than physical
"beauty" — an inference the parallel forces, since its counterpart is
እኪት "evil" and its verse-mates are ሠናያተ "good deeds" and ሠናየ "do
good"; the entry records both registers and the passage admits only
one. *Unknown:* any attestation of the exact string ሠናይትሰ (canon 0×).

**Recommendation: "goodness" — HIGH (lexicon attestation for the form
+ unambiguous proven-affix analysis), with the basis stated in full so
the grade can be demoted if Kit reads the discipline more strictly.**
The form itself is lexicon-presented and canon-attested 98×, and the
only addition is the proven enclitic; what rests on the passage rather
than the lexicon is the choice between the entry's two registers
("beauty" / "goodness"), and the chapter's own parallel — workers of
*evil* against workers of *goodness*, good deeds redeemed in the same
clause — leaves no live rival. If Kit holds that a sense selection
made by the passage caps the grade, this item demotes to MEDIUM, top
of the band, with the same gloss. The single rendering is "goodness";
the ወአለሰ precedent would give "as for goodness" if he prefers the
topicalizer in the string.

---

## 3. ሠዓርክዎ — 1M 6:25 (1 token)

### Occurrence

**1M 6:25** — እስመ ወሀብክዎ መንግሥተ ከመ ይግበር ፈቃድየ ወሶበ ዓበየኒ ገቢረ ፈቃድየ
ሠዓርክዎ እምንጹሑ ወአንተሰ ሑር ንግር ወበሎ ከመዝኑ ትትዒየሮ ለእግዚአብሔር ዘአንገሠከ
ላዕል ሕዝቡ እስራኤል ወአንበረከ ዲበ መንበረ መንግሥቱ — "For I gave him the
kingdom, to do my will; and when he grew great in doing my will, I
ሠዓርክዎ from the pure (place/one); and you — go, speak and say to him:
thus you are … before the LORD, who made you king over his people
Israel and set you on the throne of his kingdom." The chapter is the
Samuel–Saul narrative retold: at 6:22 God sends Samuel ("go… for the
kingdom"), at 6:23 David is anointed in Saul's place, at 6:27 Samuel
goes to Saul. The speaker of 6:25 is God; the "him" is Saul; the "you"
addressed is Samuel. It is 1 Samuel 15's deposition, told by God
himself. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is
claimed.

### Bulk-run record

Tokens 1; candidate: "I removed/rejected you"; missing: "stem
fold-matches a single canon variant (ሰኣር, 1 token); no lexicon
attestation of the stem as spelled; demoted from Layer 3". Refs:
1M 6:25. (The bulk candidate's sense family is right and its object is
wrong — see the suffix evidence below: the object is "him", not
"you".)

### Evidence

Dillmann n2987: headword **ሰዐረ**, "transit. … **rescindere ,
dirumpere , dissolvere , violare** … **solvere , abolere , abrogare ,
irritum facere** … **abscindere , auferre , removere , cessare
facere**" — and, in the entry's own in-specie register, "**removere
aliquem a munere** ሰዐረኒ፡ እምግብየ፡ Luc. 16,4; **Act. 13,22**; 3 Reg.
2,27" — "to remove someone from office", citing Acts 13:22, where God
removed Saul; likewise "እስዕር፡ መንግሥተ፡ እምቤተ፡ እስራኤል፡ Hos. 1,4" ("I
will make the kingdom cease from the house of Israel"). The lexicon
also records the root in our first letter: n1935 **ሠዐረ** "abolere vid.
sub ሰዐረ" and n2869 ሰአረ "abolere vid. sub ሰዐረ" are pointer entries —
the ሠ spelling of this very root is Dillmann's own. Canon: ሰዐረ 1×,
ሠዐረ 1×, ሰኣር 1× (the bulk run's fold-match), and the standard
spelling's 1cs perfect ሰዐርኩ 1×. The suffixes are proven inside the
verse itself: **ወሀብክዎ** "I gave him" (11× canon) — ወሀብ + ኩ (1cs) +
ዎ (3ms object) — opens the same sentence with the identical -ክዎ
cluster, and our form is its parallel member: stem + ኩ + ዎ, "I X-ed
him". The verse's persons exclude every other parse: God speaks in
the first person throughout (ወሀብክዎ, ፈቃድየ "my will" twice), the
king is third person (ገቢረ ፈቃድየ "doing my will" — of Saul), and the
second person is Samuel, separately addressed (ወአንተሰ "and you",
imperatives ሑር ንግር ወበሎ). A 2ms object ("you") would make God
remove Samuel — the one person the sentence sends on the errand. The
spelling deviations from the headword are two: ሠ for ሰ — the
pointer-attested spelling of this root (n1935) — and ዐ written ዓ with
a plene አ (ሠዓር- for ሰዐር-), the deviation no rule on hand performs.

### Analysis

*Attested:* the stem and its senses (n2987, headword), including the
deposition sense with this very scene's canonical parallel (Act.
13:22, Saul removed); the root's ሠ spelling (n1935 pointer; 1×
canon); the 1cs perfect paradigm (ሰዐርኩ 1× canon); the -ክዎ cluster's
value, proven by the in-verse doublet ወሀብክዎ; the verse's persons
and its Samuel–Saul frame. *Inferred:* our form is that paradigm's
1cs + 3ms member in this witness's spelling. *Unknown:* any
attestation of the exact spelling ሠዓርክዎ (canon 0×), and the
mechanism of the ዓ-with-plene-አ writing of ዐ.

**Recommendation: "I removed him" — MEDIUM, top of the band.** Stem,
paradigm, suffixes and frame all select the reading, and the single
rendering takes the entry's deposition sense, the one its own
citation (Act. 13:22) ties to a king removed by God. What keeps it
below HIGH is the batch-26 item-2 shape one step further: the target
lexeme is certain, but the stem as written deviates from every
attested spelling by the ዐ→ዓ plene writing, a deviation no proven
mechanism performs, and the exact spelling is attested nowhere. A
ruling accepts the ሠዓር spelling as written — and corrects the bulk
record's object: "him", not "you".

---

## 4. ሥራናይ — 2M 16:4 (1 token)

### Occurrence

**2M 16:4** — ወይእዜኒ ትሬእያ አመ ትብጽሐከ ዕለተ ፍዳከ እስመ አንተ ዘዘራዕከ ኢየዓቢ
ከመ ይበቍል እመሂ እክል ወእመሂ ሥራናይ — "And now you will see (flag 6) when
the day of your recompense reaches you; for you who sowed shall not
grow, so that there sprout neither grain (እክል) nor ሥራናይ." The verse
is a sowing sentence in a recompense discourse: what a man sows is
what rises on him at the day of reckoning — the same discourse the
next chapter's wheat-and-vine passage (item 5's verse) continues. The
Wikisource 2 Meqabyan draft renders the passage (its [4] spans the
grid's 16:3–4 material): "Just as the seed you plant now will not
refuse to grow—**whether it be wheat or barley**—you will see this
truth in the hour your hardship arrives" — the draft reads the
እክል/ሥራናይ pair as the two grains, without assigning which is which;
the lexicon makes the assignment below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሥራይ, ሥርናይ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 2M 16:4.

### Evidence

Dillmann n1941: headword **ሥርናይ**, "subst. , plerumque m. , coll.
[… contractum e ሥዕርናይ፡ pilosus , hirsutus … sicut שְׂעֹרָה … **hordeum**
a spicis hirsutis dictum est] **triticum , passim frumentum , far ,
(annona) in genere**, πυρός et σῖτος in agro crescens: Ruth 2,23;
Job 31,40; Jes. 28,25; Jer. 12,13; አመ፡ ማእረረ፡ ሥርናይ፡ Judith 2,27;
… Matth. 13,25; Marc. 4,28. grana Gen. 27,28…" — "wheat, grain in
general", 22× in canon, and glossed in this layer (7 tokens, route
`dillmann_headword`, n1941). A pointer at n1790 (ሥርናይ "triticum vid.
sub ሠዐረ") records the word a second time. Our form differs from the
headword by one letter: ሥራናይ for ሥርናይ, the second syllable's vowel
written plene with አ (ሥ-ራ-ናይ for ሥር-ናይ). The bulk run's other
target is a real word and must be excluded on the record: **ሥራይ**
(n1809, "subst. , Pl. ሥራያት፡, plerumque **φάρμακον medicamentum ,
medicina , pharmacum**… venenum, veneficium", 37× canon) — "medicine /
poison" does not sprout (ይበቍል) in a field, does not pair with እክል
"food, grain" (n5774, 96× canon) as the second member of a sowing
list, and is not read by the draft, whose pair is two grains. Canon:
ሥራናይ 0×.

### Analysis

*Attested:* the wheat word and its senses (n1941, headword; 22×
canon; glossed in this layer); the rival's senses (n1809) and their
impossibility in a sprouting frame; the verse's sowing frame and its
grain pair; the draft's two-grain reading. *Inferred:* our form is
ሥርናይ written with the plene አ. *Unknown:* any attestation of the
ሥራናይ spelling itself, and the mechanism of the plene writing.

**Recommendation: "wheat" — MEDIUM, top of the band.** The batch-26
item-2 shape: the selecting target is a headword glossed in this
corpus, the rival is excluded by the frame and the draft, and the
single rendering is the headword's first sense. What keeps it below
HIGH is that the target is not formally unique (Route F fails on the
record as it stands) and the spelling as written is attested nowhere.
A ruling accepts the plene አ as written.

---

## 5. ሥርናይሰ — 2M 17:6 (1 token)

### Occurrence

**2M 17:6** — እስመ ኅጠተ ሥርናይሰ በአምሳለ አዳም ዘተነፍሐት ላዕሌሁ መንፈሰ
እግዚአብሔር ነባቢት ወዕፀ ወይንሂ ከማሁ ይሠቀይ በማይ ወይገብር ሥርወ ወይነሥእ ማየ
አህባለ ሥርው ደቃቅ — "For a grain of ሥርናይ — as for it — is in the
likeness of Adam, upon whom the spirit of God breathed, speaking; and
the vine tree likewise is watered (flag 7) with water, and makes its
root, and takes up (flag 8) water [through] the cords of fine roots."
ኅጠተ is the construct of ኅጠት "granum" (n4701, whose entry cites
Maccabees for its plural), so the phrase is "a grain of wheat" — the
Adam simile: as the wheat grain carries the living soul's likeness,
so the vine draws water up its roots. The Wikisource 2 Meqabyan draft
renders the verse: "**A wheat kernel is an example of Adam**, in whom
dwells a living soul created by the Lord. Likewise, a grapevine
drinks water and sends forth roots."

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሥርናይ, ሥርናይነ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 17:6.

### Evidence

The stem is item 4's headword: **ሥርናይ** "triticum, passim frumentum"
(n1941; also the n1790 pointer), 22× in canon, and glossed in this
layer (7 tokens, route `dillmann_headword`). The local
`dillmann_index.json` lists ሥርናይ among its headwords (n1790, n1941).
Our form adds one element to that attested stem: the topicalizing
enclitic **-ሰ** (items 1–2) — "a grain of wheat, as for it, is in the
likeness of Adam", the topicalized subject of the simile. The bulk
run's other target, ሥርናይነ "our wheat", has no row in the layer and
no first person anywhere in the passage to possess the grain; the
simile's subject is the grain itself, not the speakers' crop. Canon:
ሥርናይሰ 0×.

### Analysis

*Attested:* the stem and its senses (n1941, headword), glossed in
this layer; the enclitic -ሰ and its function; the draft's "a wheat
kernel". *Inferred:* nothing beyond the segmentation — stem +
enclitic is the whole form. *Unknown:* any attestation of the exact
string ሥርናይሰ itself.

**Recommendation: "wheat" — HIGH (unambiguous stem + proven-affix
analysis).** The stem is a Dillmann headword already glossed in the
layer, and the only addition is the proven topicalizing enclitic —
the batch-26 item-4 shape with an attested stem in place of the
paradigm cell. The single rendering is the headword's first sense,
confirmed in this verse by the draft's "wheat kernel"; the ወአለሰ
precedent would give "as for wheat" if Kit prefers the topicalizer in
the string.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሠርጕሰ | 3M 10:22 | "adornment" | HIGH (stem n2623 headword ሰርጕ, its ሠ spelling recorded in the entry's own Leslau tail and already glossed from that entry in the layer; the witness writes the construct ሠርጐ in the same frame at 10:21; only addition the proven enclitic -ሰ; draft "the true ornament of a person") |
| 2 | ሠናይትሰ | 1M 21:18 | "goodness" | HIGH, basis stated with its demotion condition (form presented in n1876 as ሠናይ's feminine, abstract use cited in-entry, 98× canon; the chapter's parallel ለገባርያነ እኪት "workers of evil" fixes the moral register; + enclitic -ሰ; if a passage-made sense selection caps the grade, MEDIUM top with the same gloss) |
| 3 | ሠዓርክዎ | 1M 6:25 | "I removed him" | MEDIUM, top (root ሰዐረ n2987 headword, ሠ-spelling pointer n1935; the entry's deposition sense cites Act. 13:22 — Saul removed; suffix cluster -ክዎ proven by the in-verse doublet ወሀብክዎ "I gave him"; kept below HIGH by the ዐ written ዓ with plene አ, exact spelling attested nowhere; the bulk record's "you" corrected to "him") |
| 4 | ሥራናይ | 2M 16:4 | "wheat" | MEDIUM, top (one-edit target ሥርናይ n1941 headword, glossed in the layer, 22× canon; rival ሥራይ n1809 "medicine" excluded by the sprouting frame and the draft's grain pair; plene አ spelling attested nowhere) |
| 5 | ሥርናይሰ | 2M 17:6 | "wheat" | HIGH (headword stem n1941, glossed in the layer at 7 tokens; unambiguous stem + proven enclitic -ሰ; draft "a wheat kernel") |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
If all five settle as recommended: **4,118 → 4,123 forms, 13,026 → 13,031
tokens** (+5/+5). The live-error flags at the head of this file — ሠርጐ
(1 token, "adornment of" wearing "likeness", n1268), ለገባርያነ (4, "for
the workers" wearing "be like one another", n1264), ታፈቅር (1, "you love"
wearing "agitation", n8349), ወበሎ (1, "and say to him" wearing "soldier",
n12493), መንግሥቱ (6, "his kingdom" wearing the numeral "one", n5433 — the
batch-26 flag-1 entry on a second form), ትሬእያ (1, "you will see" wearing
"make old", n3806, with the divided-filing disclosure), ይሠቀይ (1, "is
watered" wearing "except", n5735) and ወይነሥእ (1, "and it takes up"
wearing "paint the eyes", n6029) — are likewise replacement-only if Kit
orders their correction (16 tokens in all); none is part of this batch's
five. The batch-26 cascade check found no chain or construct candidates
(see the cascade section above). Standing collateral noted there:
ምግባርኪ (3 tokens, 1M 12) still awaits its express extension ruling, and
the unglossed paradigm relatives ምግባሪከ (14), ምግባሪነ (1), ምግባሪክሙ (3)
and ምግባሮሙ (23) await the walk in their own right. The next form down
the list after this batch, ሥጋነሰ (index 108), and index 109's ሥጥጣ —
which stands at 1M 6:22, in item 3's own chapter, in God's charge to
Samuel — belong to batch 28's walk.
