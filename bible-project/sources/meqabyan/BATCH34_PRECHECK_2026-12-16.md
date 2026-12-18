# Batch 34 pre-check dossiers — 2026-12-16

The next five front-list bulk-run MEDIUM forms after batch 33, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 34 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 139 (batch 33, indices
134–138 — ቀሩብ, ቀብከ, ቀድከ, ቂቅሐ, ቂዕከ — was ruled and applied 2026-12-16),
checking every candidate against the live layer read-only (`bible_v2.db`,
`mode=ro`). **No skip was needed**: indices 139–143 — ቃሊ, ቃያል, ቅዶመ,
ቅጽሮሙ, ቈላአ — are all one-token forms, all currently null-gloss in the
layer, all route `unresolved` with recorded target NULL and the residue
evidence "pass residue: no attestation survived the passes". (The first form
past the batch, index 146's ቍፅለ, already stands glossed via `segmentation`
— it would have been a skip had the walk reached it; it did not.) The
standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this
stretch of the list and were not passed. Live glossed totals verified before
the walk: **4,333 forms / 13,244 tokens** (null-gloss residue 4,943 forms /
9,050 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline is the
standing 176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle without
Kit. None carries a recorded target in the layer, so no recorded-target
chain can fire for any of them; none is a recorded construct of a glossed
stem, so the uncited-construct class cannot fire either. Item 5 is
construct-*shaped* (ቃል-style -a construct, see the item), but it is not
*recorded* as a construct in the layer, and its stem ቈላ has no row in the
layer at all, glossed or otherwise — it stays case-by-case like the rest.
There is no hold in this batch. The cascade check is reported in its own
section below the flags: **no candidates**, for the sixth consecutive check,
with the adjacency items named there (ቃልየ, ዓቀብከ, ቅድሜሁ, the ይገ + ብር
split in item 3's verse, and ወፅኑዕ).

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
transcriptions, no apparatus; all five batch forms spot-checked in the TEI —
ቃሊ, ቃያል, ቅጽሮሙ and ቈላአ in LIT1819Maccab.xml, ቅዶመ in
LIT5840SecondEthioMaccabees.xml — each present with the grid's spelling);
the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens), so
canon attestation counts are cited from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority. Book 94 (item 3) is rendered by the draft and cited; books 93
(items 1, 2, 4, 5) are Ge'ez-only by Kit's ruling, so no draft rendering is
claimed for them.

A note on the batch's shape: four of the five are a spelling's distance from
a presented lexicon form — ቃል with its 1cs suffix written -ኢ for -የ
(item 1), Cain's name in the spelling the lexicon's own transcription
records (item 2), ቅድመ in the very collocation its entry cites from
Rom. 3:18 (item 3), and ቈላ wearing its construct ending (item 5) — and the
fifth (item 4) is a headword stem carrying the regular 3mpl suffix, the
batch's one HIGH. The flag haul is smaller than batch 33's — **six wrong
live glosses, 11 tokens** — but two of them are the wrath verb of item 2's
own verse wearing strangers' entries, and item 4's verse (1M 13:20) alone
carries three.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Six flags, 11 tokens in all. Every row below was re-read from the live DB in
this pass, and every occurrence of each flagged form was checked in the
corpus; all six carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 1, 2, 3 and 6 are wrong-entry attachments on body or
segmentation matches; flag 4 is a citation's-other-member match (the flagged
string occurs in the wrong entry's text inside a citation quoted for a
different word); flag 5 is a segmentation onto a letter's name.

1. **ወተምዕዓ (3 tokens: 1M 3:20; 28:3, item 2's verse; 28:40) — "and he
   was angry" wearing the entry for አስተሐዘበ "to cast suspicion".** Its
   live gloss (route `segmentation`, recorded target ተምዕዓ, entry n908)
   is the text of **አስተሐዘበ** (n908: "IV,2 suspectum reddere aliquem…").
   The form is ወ + **ተምዕዐ** (n1518: "III,1 irasci, ira ardere,
   succensere"), the wrath verb, in all three verses: the ruler angry and
   ordering crucifixion (1M 3:20), God angry at Cain (1M 28:3), God angry
   in Persia (1M 28:40). The mechanism is visible in the wrong entry
   itself: n908's Leslau section quotes our verb as a body mention —
   "እመ፡ ተምዕዓ፡ እምነ፡ ዝንቱ፡ ቃል" ("if he is angry at this word") — inside
   the suspicion entry's discussion. No suspicion is cast in any of the
   three verses. Counter-gloss available: **"and he was angry" (n1518)**.
   Removed gloss begins: "IV,2 suspectum reddere aliquem: አኀዘ፡ አንደፊር፡
   ይድግም፡ ዘንተ፡ ነገረ፡ ኀበ፡ ህርቃኖስ…".
2. **ተምዓ (3 tokens: 1M 28:3, item 2's verse; 2M 6:10; 2M 10:23) — "he
   was angry" wearing the entry for መስተቃትል "fighter".** Its live gloss
   (route `dillmann_body`, entry n3463) is the text of **መስተቃትል**
   (n3463: "part. pugnax, pugnator, bellator, miles bellicosus…"). The
   form is the wrath verb **ተምዕዐ** (n1518) in its shortened spelling
   (ተምዓ 2× canon, ተምዕዐ 14×), in all three verses: God angry at the
   earth for Abel's blood (1M 28:3), "the king was angry and grieved"
   (ተምዓ ንጉሥ ወኀዘነ, 2M 6:10), "when God willed to be angry at his people"
   (ፈቀደ እግዚአብሔር ተምዓ ላዕለ ሕዝበ ዚአሁ, 2M 10:23). No fighter stands in any
   of them. Counter-gloss available: **"he was angry" (n1518)**. Removed
   gloss begins: "part. pugnax , pugnator , bellator , miles bellicosus ,
   pugnae aptus , vel strenuus…".
3. **ርኁቅ (2 tokens: 1M 13:20, item 4's verse; 2M 9:20) — "far" wearing
   the entry for ተሰምዐ "to be heard".** Its live gloss (route
   `dillmann_body`, entry n2547) is the text of **ተሰምዐ** (n2547: "III,1
   audiri…"). The form is **ርሑቅ** (n2040: "part. et adj. remotus,
   longinquus, distans") in this witness's vowel spelling — and the
   spelling itself is no nonce form: ርኁቅ is 17× canon against ርሑቅ's 16×.
   Both verses are distance statements: "ርኁቅ ፍኖቱ — its road is far"
   (1M 13:20, the spies' report) and "as heaven is high above the earth,
   so far (ርኁቅ) are the ways of the righteous from the ways of sinners"
   (2M 9:20, the Ps. 103:12 frame — and that entry, n2040, itself cites
   "ርሑቅ፡ ፍኖት፡ 1 Reg. 26,13"). Nothing is heard in either verse.
   Counter-gloss available: **"far" (n2040)**. Removed gloss begins:
   "III,1 audiri Gen. 45,2; Gen. 45,16; 1 Reg. 1,13…".
4. **ዘይበጽሕ (1 token: 1M 13:20, item 4's verse) — "which reaches"
   wearing the entry for አስተዋቀሠ "to admit to litigation".** Its live
   gloss (route `dillmann_body`, entry n6614) is the text of **አስተዋቀሠ**
   (n6614: "IV,3 litigare facere vel sinere…"). The form is ዘ + ይበጽሕ,
   the imperfect of **በጽሐ** (n4190: "I,1… pervenire, advenire"; ይበጽሕ
   56× canon, ዘይበጽሕ itself 10×): "ቅጽሮሙ ዘይበጽሕ እስከ ሰማይ — their wall,
   which reaches to heaven". The mechanism is visible in the wrong entry
   itself: n6614's citations contain our string — "መኑ፡ መኰንን፡ ዘይበጽሕ፡
   ኀቤከ፡ ለአስተዋቅሦ፡ Sap. 12,12" ("what judge will come/reach to you to
   litigate…") — where ዘይበጽሕ is the citation's other member and the
   entry's word is አስተዋቀሠ. No litigation is in our verse.
   Counter-gloss available: **"which reaches" (n4190)**. Removed gloss
   begins: "IV,3 litigare facere vel sinere i.e. ad litem agendam
   admittere aliquem…".
5. **ወለውክሙ (1 token: 1M 13:20, item 4's verse) — "and to you (pl.)"
   wearing the article for the letter ለ.** Its live gloss (route
   `segmentation`, recorded target ለው, entry n143) is "litera alphabeti
   Aethiopici secunda, quae ለው፡ vocatur" — the letter's name. The form
   is ወ + ለ + the 2mpl suffix in its ለውክሙ spelling: "ዮምበዕክሙ ወለውክሙ
   ቃለ እግዚአብሔር — they will … and [bring] to you the word of God" (the
   spies' foretold contempt, answered in 13:21). The segmentation matched
   the letter's *name* (ለው) inside the suffixed preposition. The plain
   suffixed form ለክሙ is 611× canon; our ለውክሙ spelling is 0×, which is
   the stated limit. Counter-gloss available, with its limit stated:
   **"and to you (pl.)" — MEDIUM.** Removed gloss: the letter article
   above (the whole gloss).
6. **ወደቂቃ (1 token: 1M 19:3, item 5's verse) — "and the daughters of"
   wearing the entry for ደቂቃ "a sixtieth part".** Its live gloss (route
   `segmentation`, recorded target ደቂቃ, entry n7960) is "subst. i.e.
   دَقِيقَةٌ, Pl. ደቃይቅ፡ pars sexagesima gradus astronomici (Minute),
   Abush. 54" — an astronomical minute, an Arabic-loan homograph. The
   form is ወ + **ደቂቃ**, the collective of **ደቂቅ** (n7957) in its
   children sense — that entry's own second article: "Adj. et plerumque
   subst.: parvus aetate… Coll. parvuli, pueri… liberi… παιδία, τέκνα"
   (ወደቂቃ itself 8× canon, ደቂቃ 17×). Our verse closes the Cain
   genealogy: "ወደቂቃ ለይእቲ ላህይት እለ ኮና ልሁያተ — and the daughters of
   that Lahayt, who were beautiful" (19:2 has just said daughters, አዋልድ,
   were born to Cain). No minute of arc is in the verse. Counter-gloss
   available: **"and the daughters of" (n7957 family)**. Removed gloss:
   the sexagesima text above (the whole gloss).

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ቃልየ** (18 tokens, gloss NULL — the standard 1cs suffixed form of item
1's stem, standing unglossed in this layer, 1M 33:8 among its verses; a
ruling on ቃሊ does not settle it); **ዓቀብከ** (1 token, 1M 33:8, gloss
NULL — batch 33 item 2's rejoined verb standing whole, still awaiting the
walk in its own right); **ቅድሜሁ** (13 tokens, gloss NULL — the suffixed
form of item 3's preposition, standing in item 3's own verse, "ይገብር
ቅድሜሁ", and **ቅድሜሆሙ** (1 token) likewise NULL); **ይገ + ብር** (2M 8:18 —
a split-word pair noticed among item 3's verse-mates: ይገብር "he does"
(141× canon) split across two tokens, both rows gloss NULL, route
`dillmann_body_ambiguous`; the pair awaits its own artifact ruling, like
batch 33's pairs — nothing wrong is asserted on either row, so it is not a
flag); **ወፅኑዕ** (1M 13:20, gloss NULL — "and strong", item 4's partner
adjective in the spies' report); **መዓተ** (3 tokens, gloss NULL — "wrath",
item 2's verse-mate; the noun of flags 1–2's verb); **ፍርሃተ** (7 tokens,
gloss NULL — "fear of", item 3's verse-mate); **ዘሰትየተ** (1M 28:3, route
`kit_ruling_variant`, gloss NULL — a ruled-variant row wearing no gloss is
not settled, the batch-28 lesson; nothing to correct on it here).
Verse-mates checked and **not** flagged: ለእግዚአብሔር, አምላክከ, ኪያሁ (1M 7:10
— own entries and briefs, grain; the verse's other flags were batch 33's,
in 7:11); እኅዋሁ, አቤልሃ (1M 28:3 — እኍ family entry and the name brief
"Abel.", grain); ወአልቦ, እስመ, ኵሎ, ቅድመ (2M 8:18 — ቅድመ stands glossed
from its own entry n3615 in this very verse, the headword spelling of item
3's word; the rest own entries/briefs); ሰብዓ (1M 13:20 — glossed from its
own headword entry n2742 "seventy"; however the verse's "ሰብዓ ዓይን" is
read, the row wears its own entry and is not a wrong lexeme — grain, not
flagged); ምድረ, ርስት, እስከ, ሰማይ, ግብፅ, ዕፁብ (1M 13:20 — briefs and own
entries); ቄፋዝ (1M 19:3 — glossed from its own headword entry n11593
"finest gold"; the entry's own Leslau note records that the Sawāsew
explained ቅፋዝ as a place name and calls that a misunderstanding of
Cant. 5:11 — whether item 5's verse uses ቄፋዝ as a place is left open in
item 5's analysis, but the row wears its own entry, so it is not flagged);
ላህይት (1M 19:3 — the name of Cain's wife, wearing its etymon adjective's
entry n212, ላሕይ "beautiful"; 19:2 itself explains the name by the
adjective — "ላህይት ይእቲ", she is Lahayt, i.e. beautiful — grain, not a
wrong lexeme); መንገለ, ኪያሆን (1M 19:3 — own entry/segmentation, grain).

Cascade check against batch 33's newly glossed forms (ቀሩብ, ቂቅሐ, ቂዕከ,
the artifact pairs ኢዓ + ቀብከ and ዘፈ + ቀድከ, ወታት + ሕት) and the standing
class approval (Kit, 2026-12-15): checked three ways. (a) Recorded-target
chains in the live layer: **none** — no unglossed row records any batch-33
form or stem (ቅሩብ, ቄቅሕ, ቄአ, ኢዓቀብከ, ዘፈቀድከ, ወታትሕት), or any batch-34
form or stem (ቃል, ቃየን, ቅድመ, ቅጽር, ቈላ), as its target. (b) The bulk
lists (medium, low, still_unresolved): no entry outside the five's own
records names any of them as a candidate target in a way the chain class
reaches. (c) Uncited constructs and stem-sharers: **none that the classes
reach** — the suffixed and compounded relatives of the five's stems that
stand unglossed (ቃልየ, ቃለ, ቅድሜሁ, ቅድሜሆሙ) carry no recorded target and
are not recorded constructs, so the classes cannot settle them; they await
the walk. Standing holds re-verified untouched: ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ,
ሰበዎተ, ፈንዎቶሙ — none is in this stretch and no ruling proposed here
touches any of them.

---

## 1. ቃሊ — 1M 7:10 (1 token)

### Occurrence

**1M 7:10** — ወለእመ ኢሰማዕኮ ለመጽሐፍ ኢሰማዕኮ ለእግዚአብሔር አምላክከ ወለእመ
ኢዓ ቀብከ ቃሊ ኢያፈቅረከ ኪያሁ ወእገብረከ ትእዛዞ — "And if you do not hear the
book, you do not hear the Lord your God; and if you do not keep (ኢዓ ቀብከ,
batch 33 item 2's rejoined verb) **ቃሊ**, he will not love you, and I will
make you [keep] his commandment." The verse stands in 1 Meqabyan 7's
charge, on the Deut. 30 frame of 7:9 ("behold, the word is near to you, in
your mouth and in your hand"): the word is near, and the charge turns on
keeping it. Our form is the kept thing — the object of batch 33's verb,
named there as this batch's first item. Book 93 is Ge'ez-only by Kit's
ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ለሊ, ሊ, ሐሊ, ሐቃሊ, ሰሊ, ሰቃሊ,
ሳሊ, ቃ, ቃለ, ቃሉ, ቃላ, ቃል, ቃሎ, ቃማ, ቃር, ቃስ, ቃቡ, ቃት, ቃና, ቃከ, ቃው, ቃይ,
ቃዴ, ቃጽ, ቃፍ, ቆሊ, በሊ, ኀሊ, ኅሊ, ኢሊ, ኤሊ, ኵሊ, ዓሊ, ጠሊ, ጠቃሊ, ጸሊ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 7:10.

### Evidence

Dillmann n3542: headword **ቃል**, "subst, m. et fem., Pl. ቃላት፡… vox vel
sonus cujusvis generis… quatenus sunt dicta, effata, verba. verbum… effata
numinis, doctrina vel verba a Deo vel Christo revelata, mandata" — voice,
word, and in specie God's spoken word and command. The entry presents the
1cs suffixed form itself, twice: "ይሰምዓ፡ ቃልየ፡ Joh. 10,16; Joh. 10,27"
and "ቃልየ፡ Sir. 41,16; Matth. 8,8" — "my word/voice" is **ቃልየ**, with the
suffix written -የ. Canon: ቃልየ 135×, ቃል 242×, ቃለ 814×; our exact string
ቃሊ is 0×. In this corpus the rejoined verb of batch 33 item 2 takes the
standard spelling's object in the identical collocation: 1M 33:8, "ወለእመሰ
**ዓቀብከ ቃልየ** ወትእዛዝየ — and if you keep my word and my commandment" —
the positive of our verse's condition, word for word, suffix spelled -የ.
In this layer ቃል's own row stands glossed "voice, word" (8 tokens) from
its headword, while ቃልየ's row (18 tokens) stands gloss NULL. The bulk
run's other strings are suffix shapes and look-alikes (ጠቃሊ "calumniator"
n8840 among them) with no place as the object of "keep" between the verb
and "he will not love you".

### Analysis

*Attested:* the lexeme and its word-sense (ቃል n3542, headword, glossed in
this layer); the 1cs suffixed form presented in the entry and 135× canon
(ቃልየ); the identical collocation in this corpus with that spelling
(ዓቀብከ ቃልየ, 1M 33:8). *Inferred:* our string is that suffixed form with
the suffix written -ኢ for -የ — a spelling step, in a witness whose suffix
and vowel spellings are loose (batch 31: ሰማዕካ for ሰማዕከ; batch 33 items 1
and 4). *Unknown:* any attestation of the exact string ቃሊ (canon 0×,
Dillmann 0); which speaker the charge's "my" belongs to — the verse's own
voice alternates between God and his spokesman (cf. "his commandment" in
the same breath), and the gloss does not depend on resolving it.

**Recommendation: "my word" — MEDIUM, top of the band.** The presented
suffixed form of a headword, in the entry's own sense-field and in this
corpus's identical collocation; kept below HIGH because the exact suffix
spelling is attested nowhere and the ruling — not a chain — does the work
(the batch-33 item-1 shape). The single rendering takes the sense the
collocation selects: what is kept is the spoken word, not the voice.

---

## 2. ቃያል — 1M 28:3 (1 token)

### Occurrence

**1M 28:3** — ወተምዕዓ እግዚአብሔር መዓተ ላዕለ ቃያል በእንተ ዘቀተለ እኅዋሁ አቤልሃ
ወለምድርኒ በእንተ ዘሰትየተ ደሞ ተምዓ እግዚአብሔር ላዕሌሃ — "And God was angry,
[with] wrath upon **ቃያል**, because he killed his brother Abel; and at the
earth too, because it drank his blood, God was angry at her." The verse
stands in 1 Meqabyan 28's Cain retrospect: 28:2 has just named him ቃየን
("ቃየን ቀዳሜ በኵሩ ለአዳም — Cain, Adam's firstborn, was a … and killed his
brother Abel"), and 28:4 returns to ቃየን twice ("አይቴ ሀሉ እኁከ አቤል — where
is your brother Abel?"). Our form is the chapter's middle naming of the
same man, between the two ቃየን passages, in the verse that states the
murder as the wrath's ground. Book 93 is Ge'ez-only by Kit's ruling; no
draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቃል, ቃቂል, ቃቄል, ቃቈል, ቃትል,
ቃኤል, ቃየል, ቃጽል, ኀያል, ኃያል, ዐያል, ገያል, ጋያል, ፍያል"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 28:3.

### Evidence

Dillmann n10493: headword **ቃየን**, "n. pr.… **, ቃየል፡ Cain.** ||
**qāyan, qāyal** n. pr. (personal name); ቀየን፡ qayan…; **ቃየል፡ qāyal** 128
n. 55 (ed.); ቃኤል፡ qāʾel…" — the entry records the name in three spellings,
and its Leslau section transcribes the variant **qāyal**. Canon: ቃየን 15×,
ቃየል 3×, ቃኤል 1×; our exact string ቃያል is 0× — it differs from the
printed variant ቃየል in the second syllable's vowel order only (ያ for የ)
on an identical skeleton (q-y-l), and it is the spelling that matches the
entry's own transcription qāyal letter for sound. In this layer ቃየን's own
row (8 tokens) stands glossed from this same entry. The referent is fixed
inside the passage itself: the man who "killed his brother Abel" in a
chapter that names Cain ቃየን in the verses on both sides (28:2, 28:4).
The bulk run's other strings are common words and look-alikes (ቃል item 1's
stem among them) — no other person in the canon kills his brother Abel.

### Analysis

*Attested:* the name and its variant spellings (ቃየን n10493, headword,
with variant ቃየል transcribed qāyal; ቃየን 15× and ቃየል 3× canon; the
headword spelling glossed in this layer); the passage's referent, named
ቃየን in the flanking verses and identified by the murder of Abel.
*Inferred:* our string is the qāyal variant in this witness's vowel
spelling. *Unknown:* any attestation of the exact string ቃያል (canon 0×,
and the entry prints the variant with የ).

**Recommendation: "Cain" — MEDIUM, top of the band.** A lexicon-recorded
name variant whose own transcription matches our spelling's sound, with
the referent unique in its passage; kept below HIGH because the exact
fidel string is attested nowhere — the tail-batch-7 ናቡከደነ shape, one
step closer (there the name-part had no lexicon variant at all). The
single rendering is the name itself.

---

## 3. ቅዶመ — 2M 8:18 (1 token)

### Occurrence

**2M 8:18** — ወአልቦ ፍርሃተ እግዚአብሔር ቅዶመ አዕይንቲሆሙ እስመ ኵሎ ዘአደሞ ይገ ብር
ቅድሜሁ ወየሐውር በትምይንት ቅድመ እግዚአብሔር ፈጣሪሁ — "And there is no fear of
God **ቅዶመ** their eyes, for all that Adam does, he does before him
(ቅድሜሁ), and he walks in deceit before (ቅድመ) God his creator." The verse
stands in 2 Meqabyan 8's portrait of the godless king (8:17: he worships
idols, eats the dead and blood, has no judgment in any of his ways), and
its first clause is the Psalm's sentence — "there is no fear of God
before his eyes" (Ps. 35:2 LXX), the clause Paul quotes at Rom. 3:18. Our
form is the placing word of that clause, and the verse itself then uses
the preposition twice more in its standard shapes (ቅድሜሁ suffixed,
ቅድመ bare) — the batch's one same-verse control. The Wikisource 2
Meqabyan draft renders the clause (its ch. 8 unit [18]): "there was no
fear of the Lord before him" — cited for the sense only, and noting that
the draft singularizes the eyes away.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቅደመ, ቅድመ"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 2M 8:18.

### Evidence

Dillmann n3615: headword **ቅድመ**, "Praep.… ante, prae… coram, in facie,
ἐνώπιον… **ቅድመ፡ አዕይንቲሁ፡ ἐν ὀφθαλμοῖς 1 Reg. 8,6; Rom. 3,18**" — the
entry presents our very collocation, preposition before "eyes", citing
the Romans verse our clause reproduces. The entry also states the
suffixing rule: "pron. suff. per ê sibi subjungit, ቅድሜየ፡, ቅድሜከ" — the
suffixed forms carry ê (ቅድሜሆሙ 64× canon, ቅድሜሁ 201×), which is why the
suffixed competitor cannot be our form: our verse carries the possessor
on the noun (አዕይንቲሆሙ, "their eyes"), leaving the preposition bare, and
the bare headword is 892× canon. In this layer ቅድመ's own row (24 tokens)
stands glossed from this entry — in this very verse, three words later
(ቅድመ እግዚአብሔር). Our exact string ቅዶመ is 0× canon and 0 in the entry:
it differs from the headword in the final vowel only (መ for መ, o for e —
ቅድ-**o**-መ against ቅድ-**e**-መ, the same syllable). The bulk run's other
string, ቅደመ, is a verb form ("he preceded") that cannot stand between a
noun and "their eyes".

### Analysis

*Attested:* the lexeme, its "before" sense, and its construction before a
possessed "eyes" (ቅድመ n3615, headword; the collocation cited in the
entry from Rom. 3:18; 892× canon; glossed in this layer, in this verse).
*Inferred:* our string is that preposition in this witness's final-vowel
spelling. *Unknown:* any attestation of the exact string ቅዶመ (canon 0×,
Dillmann 0).

**Recommendation: "before" — MEDIUM, top of the band.** The headword in
the entry's own cited collocation, with the verse itself supplying the
standard spelling twice as a control; kept below HIGH because the exact
spelling is attested nowhere (the batch-33 item-1 shape). The single
rendering is the preposition's central sense in the clause: "no fear of
God before their eyes".

---

## 4. ቅጽሮሙ — 1M 13:20 (1 token)

### Occurrence

**1M 13:20** — ወዓዲ አመ ፈነውክሙ ሰብዓ ዓይን ውስተ ምድረ ርስት ወሶበ ይቤለክሙ ርኁቅ
ፍኖቱ ወፅኑዕ ቅጽሮሙ ዘይበጽሕ እስከ ሰማይ… — "And again, when I sent you seven
eyes into the land of inheritance, and when they told you: far is its
road, and strong is **ቅጽሮሙ**, which reaches (ዘይበጽሕ, flag 4) to
heaven…" The verse stands in 1 Meqabyan 13's retrospect of the Exodus
generation's failures (13:19: Korah, the water, Sinai, Amalek), and its
report is the spies' report of Num. 13 / Deut. 1 retold — the fortified
cities of the land, "great and fenced up to heaven" (Deut. 1:28; cf.
Num. 13:28). Our form is the fortification the report magnifies, subject
(with the singular adjective ወፅኑዕ and singular verb ይበጽሕ) of the
reaching clause. Book 93 is Ge'ez-only by Kit's ruling; no draft
rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ለቅጽሮሙ, ቅጽሮን"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 1M 13:20.

### Evidence

Dillmann n3692: headword **ቅጽር**, "et ቀጽር፡ (Num. 32,17; Num. 32,38),
subst., m. et fem., Pl. አቅጻር፡… sepes, maceria, **murus**… moenia,
munitio, munimentum urbis, arcis: ሀገር፡ እንተ፡ ባቲ፡ ቅጽረ፡ Lev. 25,29…
Num. 13,19; Num. 32,17…" — the wall/fortification noun, cited from the
spies' own chapter (Num. 13:19, the cities "whether strong or weak").
The entry presents the stem's shapes: the construct **ቅጽረ** (13× canon;
ቅጽር itself 11×) and a suffixed form in this form's exact shape —
"አረፍተ፡ (v. አረፍተ፡) **ቅጽሮን**፡ Deut. 9,1", stem + -o- + suffix, from the
companion spies text ("cities great and fortified", Deut. 9:1; ቅጽሮን 1×
canon). Our form is that shape with the regular 3mpl suffix: ቅጽር +
-ኦሙ, the proven possessive suffix of አዕይንቲሆሙ, ፍኖቶሙ and a thousand
layer rows. In this layer ቅጽር's own row (1 token) stands glossed from
this entry. Canon: our exact string ቅጽሮሙ is 0×, but no rival parse
exists — the skeleton is the headword's own first four letters, the
suffix is the regular one, and the bulk run's only other string is our
form with a ለ prefixed. The verse's agreement is singular (ወፅኑዕ,
ይበጽሕ), so the noun is read as the collective singular it is in the
entry's moenia citations.

### Analysis

*Attested:* the stem, its sense, its construct and its suffixed shape
(ቅጽር n3692, headword, glossed in this layer; construct 13× canon; the
ቅጽሮ- suffixed shape presented in the entry from Deut. 9:1); the suffix
-ኦሙ as the regular 3mpl possessive; the verse's spies'-report frame,
which is the entry's own citation field (Num. 13:19). *Inferred:*
nothing beyond the composition itself. *Unknown:* any attestation of
the exact string ቅጽሮሙ (canon 0×) — the one fact that keeps the analysis
honest, though the grading criterion it falls under is the affix one,
not the attestation one.

**Recommendation: "their wall" — HIGH.** Unambiguous stem + proven-affix
analysis, the discipline's second HIGH criterion in its textbook shape:
a headword stem in its exact spelling, a suffix paradigm the entry
itself presents (ቅጽሮን), and no rival parse. The single rendering takes
the collective singular the verse's agreement marks: "strong is their
wall, which reaches to heaven".

---

## 5. ቈላአ — 1M 19:3 (1 token)

### Occurrence

**1M 19:3** — ወተግኀሠ እምአቡሁ ነሢኦ ኪያሆን ውስተ ቈላአ ቄፋዝ መንገለ ዓረብ
ወደቂቃ ለይእቲ ላህይት እለ ኮና ልሁያተ ከመ አሞን — "And he departed from his
father, taking them **into ቈላአ ቄፋዝ**, toward Arabia, and the daughters
(ወደቂቃ, flag 6) of that Lahayt, who were beautiful like Amon." The verse
stands in 1 Meqabyan 19's Cain genealogy: 19:2 has said daughters were
born to Cain, beautiful ones, from the wife of righteous Abel whom Cain
killed, and that he took her; 19:3 is the removal — the father left
behind, the women taken, the direction Arabia. Our form is the
destination's head noun, between the motion preposition ውስተ and ቄፋዝ.
Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቈላ, ቈላተ, ቈላቱ, ቈላት, ቈላፈ,
ቈላፊ, ቈላፍ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 19:3.

### Evidence

Dillmann n3175: headword **ቈላ**, "(minus bene ቆላ፡), subst., m. et fem.,
Pl. ቈላት፡… **vallis, locus depressus et humilis**, regio depressior,
κοιλάς, κοίλωμα, φάραγξ; Sing. ቈላ፡ Jes. 10,29; ቈላ፡ ዕሙቅ፡ Jes. 30,23;
Hen. 26; Hen. 27…" — the valley/lowland noun (canon: ቈላ 30×, ቈላት 34×,
ቈላተ 39×). Our exact string ቈላአ is 0× canon, and in this layer the stem
has **no row at all** — neither ቈላ nor any suffixed form — so no chain
and no layer gloss supports the ruling; it rests on the entry and the
syntax. The syntax is the evidence for the final አ: the form stands in
construct before a genitive (ቈላአ ቄፋዝ), and the Ge'ez construct state
is marked by the -a ending, which this witness writes with አ (its
letter discipline is loose throughout — ዕ for እ in batch 33's ቂዕከ, the
suffix -ኢ for -የ in item 1 above). The following word, ቄፋዝ, stands
glossed in this layer from its own headword entry n11593 ("finest
gold", κεφάζ, Cant. 5:11); that entry's own Leslau note records that
the Sawāsew explained ቅፋዝ as a place name (ያገር፡ ስም፡) and calls the
explanation a misunderstanding *of the Canticles verse* — it does not
settle what ቄፋዝ is in *this* verse, where the phrase sits in a
motion-to-place frame (ውስተ … መንገለ ዓረብ). The bulk run's other strings
are the stem's plural family (ቈላት) and the uncircumcised family (ቈላፍ
n3237) — neither can head a destination phrase before a genitive.

### Analysis

*Attested:* the lexeme and its sense (ቈላ n3175, headword; 30× canon);
the motion frame (ውስተ + place, መንገለ ዓረብ). *Inferred:* the final አ is
the construct ending -a in this witness's spelling, making the form the
construct of ቈላ before ቄፋዝ; the alternative treatment of the same
letters — a directional accusative -a on the bare noun, "into the
valley", with ቄፋዝ then an apposition — is stated because it cannot be
excluded, and it is why the item is not top of its band. *Unknown:* any
attestation of the exact string ቈላአ (canon 0×, Dillmann 0); what ቄፋዝ
denotes in this verse (its own row's "finest gold" is not touched by
this item, and no ruling is proposed for it).

**Recommendation: "valley of" — MEDIUM.** The headword stem in its
construct shape before a genitive, in a destination phrase; kept at
MEDIUM because the construct analysis is inferred from the syntax
rather than presented for this form in any source on hand, and the
directional-accusative alternative stands open. The single rendering
takes the construct reading the genitive selects: "into the valley of
Qefaz, toward Arabia".

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ቃሊ | 1M 7:10 | "my word" | MEDIUM, top (the headword ቃል n3542 "vox, verbum"; the entry itself presents the 1cs suffixed form ቃልየ — Joh. 10:16, Sir. 41:16 — 135× canon, and this corpus carries the identical collocation with that spelling, ዓቀብከ ቃልየ at 1M 33:8, the positive of this verse's condition; our suffix is written -ኢ for -የ and the exact string is attested nowhere; batch 33 item 2's object, as named there) |
| 2 | ቃያል | 1M 28:3 | "Cain" | MEDIUM, top (the name entry ቃየን n10493 records the variant ቃየል and transcribes it qāyal — the sound our spelling writes; ቃየን 15× and ቃየል 3× canon, the headword spelling glossed in this layer; the referent is fixed by the passage — the man who killed his brother Abel, named ቃየን in 28:2 and 28:4 on both sides; our exact string 0×) |
| 3 | ቅዶመ | 2M 8:18 | "before" | MEDIUM, top (the headword ቅድመ n3615, 892× canon and glossed in this layer in this very verse; the entry cites the exact collocation from Rom. 3:18 — ቅድመ አዕይንቲሁ, "no fear of God before his eyes", the clause our verse reproduces — and its ê-suffix rule excludes the suffixed competitor, the possessor here riding on አዕይንቲሆሙ; our final vowel is o for e and the exact string is attested nowhere; the draft reads "before him") |
| 4 | ቅጽሮሙ | 1M 13:20 | "their wall" | HIGH (the headword stem ቅጽር n3692 "murus, moenia, munitio" in its exact spelling, glossed in this layer, cited from the spies' own chapter Num. 13:19; the entry presents the suffixed shape ቅጽሮ- from Deut. 9:1 and the construct ቅጽረ is 13× canon; -ኦሙ is the regular 3mpl suffix and no rival parse exists — unambiguous stem + proven-affix analysis; the verse's singular agreement reads the collective singular) |
| 5 | ቈላአ | 1M 19:3 | "valley of" | MEDIUM (the headword ቈላ n3175 "vallis, locus depressus", 30× canon, but with no row in this layer at all; the final አ is read as the construct ending -a in this witness's spelling, the form standing before the genitive ቄፋዝ in a motion-to-place frame; the directional-accusative alternative is stated in the item and is what keeps it below top of band; ቄፋዝ's own row is not touched) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk needed no skip — indices 139–143 were all unsettled as recorded.
Landing-base arithmetic (verified live above): if all five settle as
recommended, **five** rows change from null for **+5 forms / +5 tokens**.
From the current live base that is **4,333 → 4,338 forms, 13,244 →
13,249 tokens**. The live-error flags at the head of this file —
ወተምዕዓ (3 tokens), ተምዓ (3), ርኁቅ (2), ዘይበጽሕ (1), ወለውክሙ (1),
ወደቂቃ (1); **six flags, 11 tokens in all** — are replacement-only and
change no totals. Five of the flag counter-glosses carry HIGH-grade
evidence from their own headwords or presented forms (ወተምዕዓ and ተምዓ
n1518, ርኁቅ n2040, ዘይበጽሕ n4190, ወደቂቃ n7957 family); one is graded
MEDIUM and is labeled as such in its entry (ወለውክሙ — the suffixed
preposition's plain spelling ለክሙ is 611× canon but the ለውክሙ spelling
itself is attested nowhere on hand). The cascade check found no
candidates, so no cascade gains ride with this batch. Adjacency items
ride with the batch for Kit's awareness, none of them settled by any
ruling here: ቃልየ (18 tokens, item 1's standard spelling, itself
unglossed) and ዓቀብከ (batch 33's rejoined verb standing whole); ቅድሜሁ
(13 tokens) and ቅድሜሆሙ in item 3's family; the ይገ + ብር split pair in
2M 8:18 awaiting its own artifact ruling; ወፅኑዕ, item 4's partner
adjective; መዓተ and ፍርሃተ, verse-mates of items 2 and 3; and ቄፋዝ,
whose place-name question item 5 leaves open.
