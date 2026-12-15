# Batch 30 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 29, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 30 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 118 (batch 29, indices
113–117 — ሬያተ, ርሱሐተ, ርስሑ, ርስዓታ, ርትዓተ — has been ruled and applied,
with its artifact pair and the cascade ኢረስየ / ወረስይዋ), checking every
candidate against the live layer read-only (`bible_v2.db`, `mode=ro`). (The
Lampy study copy named in older passes, `bulk_layer2_variants.json`, is not
present on the host; the local `BULK_RUN_2026-12-14.json` is the same list the
batch-25–29 walks used, and its indices 92–96, 97–101, 103–107, 108–112 and
113–117 reproduce batches 25, 26, 27, 28 and 29 exactly, which cross-checks
the numbering.) **One skip was needed**: index 121 — ሮድክዋ (2M 3:5) — is
already glossed in the layer (route `segmentation`, recorded target ሮደ,
entry n2293, gloss the non-null entry text "I,1 [رَادَ…] ultro citroque
discurrit, libere vagatus est…"), so it is settled for walk purposes and the
batch takes index 123 in its place. Batch 30 is therefore indices **118, 119,
120, 122, 123** — ርኵሳት, ርጥብት, ሮምሰ, ሰልቦቱ, ሰሕተተ — all one-token forms,
all currently null-gloss in the layer, all route `unresolved` with recorded
target NULL. (The batch-28 lesson is applied throughout: a row's state is
reported as gloss-null vs glossed exactly, never inferred from its route —
the skipped ሮድክዋ is the mirror case, a `segmentation` row whose gloss is
in fact non-null.) The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and
ፈንዎቶሙ are not in this stretch of the list and were not passed; neither of
the two known split-word pairs awaiting their own rulings (ትእም + ርተ at
3M 1:13, ወፈ + ጠሮ at 3M 4:10) is in this stretch, and no item in this batch
is a split-word pair. Live glossed totals verified before the walk:
**4,139 forms / 13,049 tokens** (null-gloss residue 5,137 forms / 9,245 tokens
of 9,276 forms / 22,294 tokens in all; the FK baseline is the standing
176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target in the
layer, so no recorded-target chain can fire for any of them (item 4's
identification target, አልቦቱ, is itself unglossed — see the item); none is a
recorded construct of a glossed stem, so the uncited-construct class cannot
fire either. All five stay case-by-case for ruling, at the grades stated.
There is no hold in this batch. The batch-29 cascade check is reported in
its own section below the flags: **no candidates** — the first batch since
batch 28 whose predecessor left nothing for the fixpoint.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords); the corpus itself
(`bible_v2.db`: `meqabyan_words` + `verses` + `meqabyan_gloss`, read-only);
the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness
transcriptions, no apparatus; the TEI spellings of all five items
spot-checked — ርኵሳት and ርጥብት in LIT5840SecondEthioMaccabees.xml, ሮምሰ,
ሰልቦቱ and ሰሕተተ in LIT1819Maccab.xml — as the grid has them); the local
study copy of `canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82
canon files, 518,791 tokens) — reachable this pass, so canon attestation
counts are cited and were re-read from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Books 94 (items 1–2) are rendered by the 2 Meqabyan draft; book 93
(items 3–5) is Ge'ez-only by Kit's ruling, so no draft rendering is claimed
for them.

A note on the batch's shape: the five items scatter across the corpus — the
purity discourse of 2M 9 (item 1, in batch 29 item 3's very verse), the
resurrection analogies of 2M 14 (item 2), the kingdoms prophecy of 1M 34
(item 3), and two verses of 1 Meqabyan's opening discourses (items 4–5, at
5:9 and 4:26). Two items are spelling variants of words the layer already
knows (items 1 and 5), one is a proper name with the proven topicalizing
enclitic (item 3), one is identified by a twice-repeated clause in its own
book (item 4), and one rests on a headword stem attested only in a
Maccabees citation (item 2). The flag haul is small for once — **two wrong
live glosses, 3 tokens** — but both are verse-mates of batch items, and one
of them (flag 2) is the citation's-other-member mechanism in its purest
form yet: the wrong entry's own citation contains the flagged form standing
next to the entry's word.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Two flags, 3 tokens in all, both in the batch items' own verses. Every row
below was re-read from the live DB in this pass; both carry non-null
glosses, so any correction Kit orders **replaces** an existing gloss and
changes no totals. Repair is a ruling-batch matter, not part of this
pre-check. Both are citation-word matches: flag 1's form is named inside
the wrong entry's own vocabulary note; flag 2's form stands inside the
wrong entry's own citation, as the citation's other member.

1. **ወሙቅ (1 token: 1M 5:9, item 4's verse) — "and hot" wearing the
   "mud" entry.** Its live gloss (route `dillmann_body`, entry n9406) is
   the text of **ጽንጕን** (n9406: "subst. coenum, lutum [dubito an cum
   ጸንቈቈ componendum sit], πηλός…") — mud, mire. The form is ወ + ሙቅ, of
   **ሞቀ** (n1464: "I,1 … calere, calescere, incalescere, calefieri") —
   "to be hot": the verse's Sheol pit is "ግብ ዓቢይ ወሙቅ — a great and
   **hot** pit", in the catalogue of the pit's terrors (darkness, weeping,
   gnashing of teeth, no exit forever). No mud is in the verse. The match
   mechanism is visible in the wrong entry itself: its tail carries the
   vocabulary note "Voc. Ae.: ጽጉን ዘ ሙቅ" — the mud word is *explained by*
   ሙቅ in the old vocabularies, and the body match took the entry for the
   word it mentions. Counter-gloss available: "and hot" (n1464 family).
   Removed gloss begins: "et ጽንጉን፡ subst. coenum, lutum [dubito an cum
   ጸንቈቈ፡ componendum sit], πηλός ከመ፡ ጽንጉን፡ ዘይከይዱ፡ Mich. 7,10; ጽንጉነ፡".
2. **ወአምልኮ (2 tokens: 1M 4:26, item 5's verse; 1M 14:11) — "and
   worship" wearing the "soothsayer" entry.** Its live gloss (route
   `dillmann_body`, entry n7184) is the text of **መዐንስብ** (n7184:
   "part.; in quibusdam locis significare videtur hariolum seu
   divinatorem…") — a soothsayer, a diviner. The form is ወ + **አምልኮ**,
   the n. act. of አምለከ "to worship" (verb n1109: "II,1 Deum vel deos
   colere…"; the noun in Leslau, n13217: "አምልኮ ʾamlǝko «culte (latrie)»…
   cult, godliness, Godhead, divine worship, adoration; አምልኮ ጣዖት
   idolatry"). At item 5's verse it is the positive pole of the
   exhortation — "ኅድግ ዘንተ ሰሕተተ ወአምልኮ ለእግዚአብሔር አምላክነ — abandon
   this error and (the) worship of the Lord our God"; at 1M 14:11 it
   closes a sin-list — "…ወሐሰት ወአምልኮ አማልክት — and lying and worship of
   gods". No soothsayer is in either verse. The mechanism is the wrong
   entry's own citation: n7184 quotes Did. 13 — "(ረሐቁ እምነ) ተውኔት
   ወአምልኮ ጣዖት ወማርያን ወመዓስባን — (keep far from) sorcery and idolatry
   and lots and soothsayers" — where our string is the citation's second
   member and the entry's word is its last; the body match filed the
   whole entry under the wrong member (the batch-29 flag-15 shape).
   Counter-gloss available: "and worship" (n13217; n1109 family).
   Removed gloss begins: "(መዐስብ፡ Did. 13) part. ; in quibusdam locis
   significare videtur hariolum seu divinatorem : መዐንስባን፡ Const. Ap. 8".

Adjacency notes (unglossed verse-mates and near forms, not flags):
ነነዌ (1M 34:1, null-gloss, route `dillmann_headword_ambiguous`) is the only
unglossed kingdom name in item 3's verse — its fellow names ሜዶን, መቄዶንያ
and ፋርስ all carry their name entries; the ambiguity that left it null is
between entries, not a wrong gloss, and it awaits the walk in its own
right. ቈፅለ (2M 14:30, route `fold_canon`, gloss NULL) is item 2's
verse-mate — "shoot of", a whole word, not a fragment. ኢእዝዙ, ዘንተ and
ኃጥአን (2M 9:25), ጸናፌ, ጽልት, ዓቢይ and ለዓለም (1M 5:9), and ኅድግ, አምላክነ,
ወአንተሰ, ይኩነነ, ሞትነ, ንርብሐ and ለነፍስነ (1M 4:26) are likewise null-gloss
whole words with nothing to correct. Verse-mates checked and **not**
flagged: ሠምረ (2M 14:30 — brief gloss "to be pleased with", route
`dillmann_headword`; the Leslau tail at n1726 records exactly this
sense-field for the verb — "delight in, be pleased, be well pleased…
approve, grant" — and the draft renders the clause "if the Lord wills
it"; batch 29's "serve" correction concerned the unsuffixed relative
form wearing a stranger's entry, a different configuration, and no
headword check contradicts this row); ሰነን (1M 5:9, kit_ruling_segmentation
— a Kit-route row, stands by the standing precedent); the name-entry
dumps at 1M 34:1 (ሜዶን n10319, መቄዶንያ n10283, ፋርስ n11269 — their own
entries, grain, not wrong lexemes); ርኩስ (1 token, n2258's own participle
entry) and ርኵሰት (2 tokens, n2260's own n. act. brief) — item 1's family,
both wearing their own entries. The skipped ሮድክዋ (2M 3:5) wears its
recorded target ሮደ's entry (n2293) — its own segmentation analysis,
grain; no headword contradiction was established for it in this pass,
and it is reported as the walk's skip, not as a flag. Split-word pairs
noticed among unglossed forms in these verses: **none** — no adjacent
pair of non-words presents as one word split in two; the nulls in these
verses are whole words.

Cascade check against batch 29 (Kit's class approval, 2026-12-15): the
forms batch 29 glossed (ሬያተ and ወፍ, the artifact pair; ርሱሐተ
"uncleanness"; ርስሑ "impure"; ርስዓታ "her forgetfulness"; ርትዓተ
"uprightness" — all verified live in this pass, routes kit_ruling /
artifact_split) and its cascade (ኢረስየ "he did not lay on", ወረስይዋ "and
he laid on her", both route cascade_chain, verified live) were checked
three ways. (a) Recorded-target chains in the live layer: **none** — the
only rows recording a batch-29-related target are the artifact pair's
own rows, whose recorded target is the rejoined ወፍሬያተ itself (the
pair's own record, not a chain); no unglossed row records ርሱሐተ, ርስሑ,
ርስዓታ, ርትዓተ, ኢረስየ or ወረስይዋ as its target. (b) The bulk lists
(medium, low, still_unresolved): an exact-token scan of every entry's
candidate list found no entry outside batch 29's own records naming any
batch-29 form as a candidate target — the substring hits (ወፍዲ and
ወፍቅሮሙ, whose strings contain ወፍ; ፍራ's long candidate list) are
accidents of string containment, checked and excluded. (c) Uncited
constructs: **none** — no unglossed layer form shares a batch-29 stem
(the ርስሐ / ርስዐ / ርተዐ / ርሱሕ strings are all settled), and no unglossed
row is recorded as the construct of any batch-29 form. Standing
adjacency re-verified live in this pass, all still unglossed:
ምግባሮሙ (23 tokens, route `segmentation`, recorded target ምግባሮ — which
has no row in the layer, so no chain can fire for it), ምግባሪከ (14
tokens, `unresolved`, target NULL), ምግባሪነ (1 token, `unresolved`,
target NULL) and ምግባሪክሙ (3 tokens, `segmentation`, recorded target
ምግባሪከ — itself unglossed, so no chain can fire through it).
**ወሳምራውያንሰ** (1 token, 2M 14:2) and **ፍሬያተ** (1 token, 1M 14:4) also
remain as earlier batches left them — route `unresolved`, gloss null,
no recorded target; **no batch-30 item touches the Samaritan word
family or ፍሬያተ** (the batch's verses are 2M 9, 2M 14, 1M 34, 1M 5 and
1M 4, and no item's stem or verse-mates reach 2M 14:1–2 or 1M 14:4);
both await the walk in their own right. One further adjacency belongs
to item 4: **አልቦቱ** (2 tokens, 1M 7:3; 1M 23:7) stands unresolved in
the layer and is not itself an entry in the bulk medium/low/
still_unresolved lists (its only occurrence in the bulk file is as
item 4's candidate) — the phrase doublet that identifies item 4 rests
on a form the walk has not yet reached, and the chain class cannot
fire through an unglossed target.

---

## 1. ርኵሳት — 2M 9:25 (1 token)

### Occurrence

**2M 9:25** — ወይትዓቀቡ እምኵሉ ምግባር ርስሑ ወመባልዕት ርኵሳት እለ ኢእዝዙ ውስተ ሕግ
ወእምግባር ርሱሕ ዘኢይሠምሮ እግዚአብሔር እስመ ዘንተ ኵሉ ይግብሩ ኃጥአን — "And they
keep themselves from every work of impure (batch 29, item 3), and foods
(batch 29, flag 10) of ርኵሳት that are not commanded in the law, and
from a work of ርሱሕ that God does not approve — for all this sinners do
(batch 29, flag 11)." The verse is the righteous man's rule in 2
Meqabyan 9's purity discourse, already worked by batches 29 (three of
its forms ruled or corrected there); our form is the verse's last
unruled word of substance. It stands in the food clause: the foods in
question are the unclean ones the law does not command — the Levitical
field of the whole passage (9:24's abstinence from unclean foods,
9:26's turning from evil ways).

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ርሑሳት, ርኡሳት, ርኩሳት, ርኵሰት,
ርኵሳ, ርኵሳነ, ርኵሳን, ርኵስት"; missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution". Refs:
2M 9:25.

### Evidence

The form is the feminine plural of the participle **ርኩስ** "unclean",
in the spelling with ʷ that the headword itself records as its common
form. Dillmann n2258: headword **ርኩስ**, "part. (**passim ርኵስ**), fem.
ርኵስት (passim ርኩስት, ut Hen. 5,4) **immundus, impurus, profanus,
contaminatus, pollutus**, plerumque sensu levitico et ethico…" — and
its Leslau tail presents the plurals outright: "Pl. ርኩሳን rǝkusān,
**fem. ርኩሳት rǝkusāt**". Dillmann's own citations for the participle
include the feminine plural in use: "**መዋዕል ርኩሳት** (opp. ቅዱሳት)
Kuf. 6 — unclean days (opp. holy)". The sister noun **ርኵስ** (n2259:
"subst. (passim ርኩስ), impuritas, pollutio; **res immunda,
detestabilis, turpis**…") and the n. act. ርኵሰት (n2260) stand beside
it; the verb is ረኵሰ (n2253). In this layer the participle is glossed
under its unpointed spelling ርኩስ (1 token, 1M 17:3, n2258's entry)
and the n. act. under ርኵሰት (2 tokens, n2260's brief) — the family is
in the layer; our string is its feminine plural, written with the ʷ
the headword calls passim. Canon attestation: ርኩሳት 4×, ርኵስ 30×,
ርኩስ 114×; the ʷ-plural string itself is not in the canon file, whose
witnesses write the plural unpointed. In the verse the plural stands
with መባልዕት (feminine plural "foods", batch 29's correction) — the
participle agreeing with it, "unclean foods"; the entry also records
the participle used substantively ("Etiam substantive usurpatur: res
immunda, βδέλυγμα"), which is how batch 29's flag text phrased the
phrase ("foods of unclean things"). The TEI spelling is the grid's
(LIT5840, ch. 9).

### Analysis

*Attested:* the participle and its senses (n2258, headword); the
feminine plural itself, presented in the entry's paradigm record
(Pl. fem. ርኩሳት) and in Dillmann's own cited phrase (መዋዕል ርኩሳት);
the ʷ spelling as the headword's passim form; the plural in canon
(4×, unpointed spelling); the family glossed in this layer under its
sister forms. *Inferred:* nothing beyond the spelling — our string
is the paradigm's plural written with the headword's own common
letter. *Unknown:* any attestation of the exact string ርኵሳት outside
this verse.

**Recommendation: "unclean" — HIGH (lexicon attestation for the form
itself).** The feminine plural is presented in the lexicon's own
record for the headword, the headword's passim spelling is ours, and
the single rendering is the participle's sense — the exact parallel
of batch 29's item 3 in the same verse, where the masculine
participle ርስሑ took "impure". A ruling accepts ርኵሳት as the feminine
plural of ርኵስ, agreeing with መባልዕት: "and unclean foods".

---

## 2. ርጥብት — 2M 14:30 (1 token)

### Occurrence

**2M 14:30** — ወከመ ታወፅኦ ርጥብት ዕፅ ቈፅለ ሶበ አርወያ ለምድር ዝናመ ወበከመ
ትገብር ፍሬ ሥርናይ አው ሰብለ እክል ወኢይትከሃል ከመ ትክላዕ ፍሬሃ ለአመ ሠምረ
እግዚአብሔር — "And as ርጥብት brings forth the tree's shoot when rain
has watered the earth, and as it makes the fruit of wheat or the
produce of grain, and it cannot withhold its fruit when the Lord is
pleased…" The verse is the second of 2 Meqabyan 14's resurrection
analogies: 14:29 has the earth sending forth grass when the rain
strikes it (the dead shall arise likewise), 14:30 turns to the tree
and the grain, and 14:31 to the womb that cannot close in labour. The
Wikisource 2 Meqabyan draft renders the verse (its unit [30]): "**As
moist wood drinks dew and sends forth leaves** when He satisfies the
Earth with rain — as wheat bears fruit and grain produces buds — it
is not possible to withhold the fruit if the Lord wills it" — the
draft reads our form as the tree's moisture, loosely (its "drinks
dew" has no separate counterpart in the Ge'ez), and is cited for the
sense field only.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ርሕብት, ርብብት, ርኅብት, ርጥበት,
ርጥብ, ርጥብና"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 2M 14:30.

### Evidence

Dillmann n2408: headword **ርጥብ**, "subst. **succus**: ይቡስ ዕፅ ዘአልቦ
ርጥበ Macc. f. 10" — "dry wood that has no **sap**", cited from a
Maccabees folio: the lexicon's one citation for the stem is from this
literature, and it is about exactly our verse's matter — the juice
whose absence leaves wood dry and whose presence makes it shoot. Its
Leslau tail: "rǝṭb ርጥብ sap". The stem is a headword, but it is a
rare one: ርጥብ is 0× in the canon file, and the exact string ርጥብት
is attested **nowhere** — no Dillmann headword or body hit, canon 0×;
the bulk run's nearest string, ርጥበት (the construct shape), is likewise
0×. Our form is the stem + the feminine/abstract ending **-ት**,
standing as subject of ታወፅኦ "brings forth" (3fs): what brings the
tree's shoot out, once rain has watered the earth, is the sap risen
in the wood — the n2408 citation's dry-wood saying read from the
other side. The remaining bulk strings are not lexemes in this field
(ርሕብት, ርብብት, ርኅብት, ርጥብና construe nothing here). The draft's
"moist wood" reads the same substance from the wood's side. The TEI
spelling is the grid's (LIT5840, ch. 14).

### Analysis

*Attested:* the stem as a headword (ርጥብ n2408, "succus"), with its
single citation drawn from a Maccabees text and turning on sap in
wood; the -ት noun formation as a regular Ge'ez pattern; the verse's
frame (rain, shoot, fruit that cannot be withheld) and the draft's
moisture reading. *Inferred:* our form is that stem in its -ት noun
shape, subject of "brings forth". *Unknown:* any attestation of the
exact string ርጥብት (Dillmann 0, canon 0×), and with it any lexicon
statement of the -ት form's own sense as distinct from the stem's.

**Recommendation: "sap" — MEDIUM, top of the band.** The stem is a
headword whose only citation is this literature's dry-wood saying,
the formation is regular, and the verse's analogy selects the stem's
recorded sense; what keeps it below HIGH is that the form itself is
attested nowhere and the -ት step is an analysis, not a presentation.
The single rendering is the stem's own gloss ("succus", Leslau
"sap"); the draft's looser "moisture" is recorded here as the
alternative the translation chose, not folded into the gloss.

---

## 3. ሮምሰ — 1M 34:1 (1 token)

### Occurrence

**1M 34:1** — መንግሥተ ሜዶን ትማስን ወመንግሥተ ሮምሰ ትፀንዕ ፈድፋደ ላዕለ
መንግሥተ መቄዶንያ ወመንግሥተ ነነዌ ወበላዕለ መንግሥተ ፋርስ — "The kingdom of
the Medes will perish, and the kingdom of ሮምሰ will be established
exceedingly over the kingdom of Macedonia and the kingdom of Nineveh
and over the kingdom of Persia." The verse opens 1 Meqabyan 34's
succession-of-empires prophecy, and 34:2 continues the list in the
same shape: "and the kingdom of Ethiopia (will be established) over
the kingdom of Alexandria, and the kingdom of Moab over Amalek, for
they will arise…". Every other kingdom in the two verses is a bare
proper name — ሜዶን the Medes, መቄዶንያ Macedonia, ነነዌ Nineveh, ፋርስ
Persia (all carrying their name entries in this layer, ነነዌ's null
state noted in the flags' adjacency) — and ours is the list's
climax, the empire set over three of the others. Book 93 is Ge'ez-only
by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሕምሰ, ሮም, ሮምያ, ሮሰ, ሴምሰ,
ኀምሰ, ኃምሰ, ኅምሰ, አምሰ, ዮምሰ, ደምሰ, ጾምሰ"; missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 34:1.

### Evidence

Dillmann n10334: headword **ሮም** — ", ሮምያ:, ሮሜ: **Roma**; ሰብአ ሮሜ
Romani; ብሔረ ሮሜ vel ምድረ ሮሜ terra Romana…" — the name Rome, with its
recorded variants. Our form is that name + the topicalizing enclitic
**-ሰ**, the proven enclitic of the batches immediately preceding
(ሠርጕሰ "adornment", batch 27; ሥጋነሰ "our flesh", batch 28; ሥርናይሰ
"wheat", batch 27 — each ruled with the stem's gloss and the enclitic
untranslated): "and the kingdom of Rome, for its part, will be
established…". Canon: ሮም 1×, ሮሜ 24×, ሮምሰ 0× — the name is common,
the enclitic spelling is this witness's. The bulk run's other strings
are common-noun shapes (ጾምሰ and its kin, fasting and fifth-day
words) that a succession-of-empires list excludes by its frame: the
slot is a kingdom's name, the verbs are perish and be-established,
and the name's own entry is in the candidate list. The TEI spelling
is the grid's (LIT1819, ch. 34).

### Analysis

*Attested:* the name as a headword (ሮም n10334, "Roma", with
variants); the enclitic -ሰ as a proven formative across this layer's
recent rulings; the verse's frame (a list of named empires, three of
them glossed from their name entries in this layer). *Inferred:*
nothing beyond the enclitic's attachment — headword name + proven
affix is the whole form. *Unknown:* any attestation of the exact
string ሮምሰ outside this verse (canon 0×).

**Recommendation: "Rome" — HIGH (lexicon attestation for the name +
proven-affix analysis).** The batch-28 item-1 shape: the stem is a
headword, the only addition is the proven topicalizing enclitic,
which the layer's practice leaves untranslated, and the single
rendering is the name itself, capitalized as a proper name.

---

## 4. ሰልቦቱ — 1M 5:9 (1 token)

### Occurrence

**1M 5:9** — ወዓዲ ውስተ ሲኦል ጸናፌ ጽልት ኀበ ብካይ ወሐቀየ ሰነን መትሕተ ታሕቲተ
ውስተ ግብ ዓቢይ ወሙቅ ኀበ ሰልቦቱ ሙፃዕ እስከ ለዓለም — "And also in Sheol, …
darkness, where there is weeping and gnashing of teeth, below the
nether part, into a great and hot (flag 1) pit, where ሰልቦቱ exit
forever." The verse is the pit at the bottom of 1 Meqabyan 5's
woe-oracle against the proud: 5:8 has the addressee (the translator's
draft names him Zerubbabel; the Ge'ez writes ጺሩጻይዳን) warned he will
be brought down from his pride "into the earth of death", 5:9 digs
below that to Sheol itself, and 5:10 turns back to the mortal
addressee ("you are a man and earth, who today dies like those proud
kings who abandoned the dwelling of this world"). The clause our form
stands in — ኀበ ___ ሙፃዕ እስከ ለዓለም, "where ___ exit forever" — is the
pit's definition: the place with no way out.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሰልቦሙ, አልቦቱ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 5:9.

### Evidence

The clause stands **twice more in this same book, word for word, with
አልቦቱ in our form's place**: 1M 7:3 — "ወይወድየከ ውስተ ኵነኔ ኀበ አልቦቱ
ሙፃዕ እስከ ለዓለም — and he will cast you into condemnation, where
there is no exit forever"; and 1M 23:7 — "ይወድዩሙ ውስተ ኵነኔ ነደ እሳት
ኀበ አልቦቱ ሙፃዕ እስከ ለዓለም — they will cast them into the
condemnation of flaming fire, where there is no exit forever". Same
book, same damnation frame, same following words (ሙፃዕ እስከ ለዓለም) —
a fixed phrase of this text, written at 5:9 with ሰ for አ.
**አልቦ** itself is a headword (n5395: "non est, non habet") and one
of the commonest words in this layer (44 tokens, glossed); አልቦቱ is
29× in canon. The rival target fails on every test: a derivative
ሰልቦት of ሰለበ (n2448, "to strip off, despoil") is attested **nowhere**
— no Dillmann headword or body hit, canon 0× for ሰልቦት and ሰልቦቱ
alike — and ሰልቦሙ ("they stripped him", 1× canon) construes nothing
with ሙፃዕ "exit": nothing is stripped in the clause, and no subject
for a plural verb exists in it. Two disclosures belong on the record.
First, the substitution itself — ሰ written for አ — has no stated
mechanism: ሰ/አ is not one of the layer's standing fold pairs, and the
exact string ሰልቦቱ is attested nowhere else (canon 0×; the TEI
writes it so at ch. 5, LIT1819). Second, አልቦቱ itself stands
**unresolved** in this layer (2 tokens — the 7:3 and 23:7 occurrences
themselves), so the recorded-target chain class cannot settle our
form through it: the identification rests on the phrase doublet
directly, not on a chain. ሙፃዕ carries its own gloss in the layer
(n6881: "locus unde quid exit, exitus, egressus"), so the form's own
contribution to the clause is the negation: "where **there is no**
exit forever".

### Analysis

*Attested:* the fixed clause twice in the same book with አልቦቱ
(1M 7:3; 1M 23:7); አልቦ as a headword and a glossed common word;
አልቦቱ 29× canon; the total absence of any ሰለበ-derivative of this
shape (Dillmann 0, canon 0×). *Inferred:* our string is that clause's
አልቦቱ written with initial ሰ. *Unknown:* the substitution's
mechanism, and any attestation of the string ሰልቦቱ outside this
verse.

**Recommendation: "there is no" — MEDIUM, top of the band.** A
twice-attested same-book phrase doublet is the strongest evidence
short of attestation the discipline admits, and the rival parse is
not merely weaker but nonexistent as a word; what keeps it below
HIGH is the unexplained initial-letter substitution and the fact
that the identified form is itself still unglossed, so no chain
supports the ruling. The single rendering gives the form's own
contribution to its clause — "where there is no exit forever" — with
ሙፃዕ's "exit" carried by its own row.

---

## 5. ሰሕተተ — 1M 4:26 (1 token)

### Occurrence

**1M 4:26** — ወአንተሰ ኅድግ ዘንተ ሰሕተተ ወአምልኮ ለእግዚአብሔር አምላክነ
ወዝንቱ ይኩነነ ህየንተ ሞትነ ዓሰበ ከመ ንርብሐ ለነፍስነ — "And you, abandon
this ሰሕተተ and (the) worship (flag 2) of the Lord our God; and this
will be for us, instead of our death, a ransom, so that we may
profit our soul." The verse closes 1 Meqabyan 4's warning: 4:25 has
the spirits of demons and satans gathering "to lead you astray, as
they wished, so as to make you fall into the sea of fire", and 4:26
is the counter-command — abandon the thing the demons are selling,
and worship God instead; the abandoning is itself the ransom from
death. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is
claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ማሕተተ, ሰተተ, ሰክተተ, ስሕተተ,
አሕተተ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 4:26.

### Evidence

Dillmann n2496: headword **ስሕተት**, "n. act., m. et fem., Pl.
ስሕተታት: **aberratio, error, errores (vitium, peccatum)**… πλάνη
ፍኖተ ስሕተት Sap. 12,24; ስሕተቶሙ እምአእምሮ እግዚአብሔር Sap. 14,22…" —
and the entry's own citations present the construct: "**ስሕተተ ልቦሙ**
Kuf. 1; Kuf. 12; **ስሕተተ አሕዛብ** Kuf. 6"; its Leslau tail:
"seductio, error, aberratio, séduction, égarement… error,
transgression, going astray, mistake, seduction". That construct,
**ስሕተተ**, is glossed in this layer ("error of", route
`dillmann_body`, 2 tokens), and both its occurrences are this word's
home ground: 1M 19:6 — "ወዲያብሎስሂ ተማልዖሙ ለአቡነ አዳም ወለእምነ ሔዋን
ውስተ ስሕተተ ዚአሁ — and the devil led our father Adam and our mother
Eve **into his error**"; 2M 18:1 — "ሚመጠነ ስሕተተ ትስሕቱ — how great an
error you err, who do not believe in the resurrection of the dead".
The lexeme's own Maccabees citations in Dillmann are the same frame:
at n1122 the entry quotes "ዲያብሎስ ተማልዖሙ ለአዳም ወለሔዋን ውስተ ስሕተተ
ዚአሁ Macc. f. 8; Macc. f. 22; Macc. f. 24" — the devil's seduction
is this noun's dictionary example. Canon: ስሕተተ 8×, ስሕተት 6×. Our
form differs from the glossed doublet only in the first letter's
vowel — ሰ for ስ, the same consonant in its other vowel order, a
spelling variant of the kind this layer has repeatedly met (the
exact string is 0× in canon; the TEI writes it so at ch. 4, LIT1819).
The bulk run's rival strings answer themselves: ማሕተተ (1× canon)
would be the construct of ማሕተው "a lamp / torch" (batch 23, n4592) —
a lamp is not what a demon-seduction speech tells its hearer to
abandon for the worship of God; ሰተተ, ሰክተተ and አሕተተ are not
lexemes (canon 0×, no entries).

### Analysis

*Attested:* the n. act. and its senses (n2496, headword); the
construct presented in the entry's own citations; the construct
glossed in this layer, in the devil's-seduction frame at 1M 19:6;
the lexeme's Maccabees citations in Dillmann turning on the same
seduction; the doublet 8× in canon. *Inferred:* our form is that
construct written with the first letter's other vowel. *Unknown:*
any attestation of the exact string ሰሕተተ (canon 0×), and a stated
mechanism for the vowel choice beyond the witness's spelling habit.

**Recommendation: "error" — MEDIUM, top of the band.** The batch-27
item-4 shape (ሥራናይ "wheat"): the selecting target is glossed in
this layer and its construct is presented in its own entry, the one
live rival string is excluded by the verse's frame, and the single
rendering is the noun's central sense. What keeps it below HIGH is
the unattested exact string together with the rival's existence as a
word, however impossible its sense here. In this verse the construct
stands after ዘንተ with no following genitive — "this error" — so the
display gloss is the noun itself, where the doublet's row carries
the construct gloss "error of" in its own verses.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ርኵሳት | 2M 9:25 | "unclean" | HIGH (the feminine plural is presented in the lexicon's own paradigm record for the headword ርኩስ n2258 — "Pl. fem. ርኩሳት" — and in Dillmann's cited phrase መዋዕል ርኩሳት; our spelling is the headword's own passim ʷ form; the family is glossed in the layer) |
| 2 | ርጥብት | 2M 14:30 | "sap" | MEDIUM, top (stem ርጥብ a headword, n2408 "succus", whose single citation is a Maccabees dry-wood saying in this verse's own field; the -ት formation is regular and the draft reads the moisture sense; the exact form is attested nowhere) |
| 3 | ሮምሰ | 1M 34:1 | "Rome" | HIGH (name a headword, n10334 "Roma", in a list of named empires; the only addition is the proven topicalizing enclitic -ሰ of batches 27–28) |
| 4 | ሰልቦቱ | 1M 5:9 | "there is no" | MEDIUM, top (the clause ኀበ አልቦቱ ሙፃዕ እስከ ለዓለም stands twice more in this same book, word for word, at 1M 7:3 and 1M 23:7; the ሰለበ rival is a word nowhere; the initial ሰ for አ is unexplained and አልቦቱ itself is still unglossed, so no chain supports it) |
| 5 | ሰሕተተ | 1M 4:26 | "error" | MEDIUM, top (construct of ስሕተት n2496 headword, the construct presented in the entry's own citations and glossed in this layer at 1M 19:6 / 2M 18:1 in this word's seduction frame; our spelling varies only the first letter's vowel; the lamp rival is excluded by the frame; exact string unattested) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk's one skip — index 121's ሮድክዋ — is already glossed and is not
part of the batch. If all five settle as recommended, **five** rows change
from null: **4,139 → 4,144 forms, 13,049 → 13,054 tokens** (+5/+5). The
live-error flags at the head of this file — ወሙቅ (1 token, "and hot"
wearing ጽንጕን "mud" n9406, in item 4's verse) and ወአምልኮ (2 tokens, "and
worship" wearing መዐንስብ "soothsayer" n7184, one token in item 5's verse) —
are replacement-only and change no totals. The batch-29 cascade check
found no candidates, so no cascade gains ride with this batch.
