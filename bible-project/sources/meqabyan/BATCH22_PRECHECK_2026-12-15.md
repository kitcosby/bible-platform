# Batch 22 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 21, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 22 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 75 (batch 21, indices
70–74 — መነብርት, መንብረ, መንደፈ, መዋዕሌክሙ, መደንግጾ — has been ruled and
applied), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). No settled form and no standing hold intervenes:
the walk lands directly on indices 75–79 — መድኃኒቱ, መጽሑፍ, መፃ, መፍሕተ,
ሙኮኑ — all one-token forms, all currently null-gloss with route `unresolved`
in the layer. The standing holds ለሌሎሙ, ለታልየ and ሉብኦ are not in this
stretch of the list and were not passed. ሰበዎተ and ፈንዎቶሙ remain open
questions (glossed, flagged in batches 17 and 18), not front items. Live
glossed totals verified before the walk: **4,046 forms / 12,953 tokens**
(null-gloss residue 5,230 forms / 9,341 tokens of 9,276 forms / 22,294 tokens
in all).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. None carries a recorded target in the layer (all five
rows have `target` NULL), so no recorded-target chain fires. Item 1 is a
suffixed form, not a construct, and its stem rows are null-gloss (below), so
the uncited-construct class does not fire. Item 3 is a split-word artifact
whose rejoined form በዓመፃ is itself still null-gloss in the layer, so the
standing artifact class — which cascades off a *glossed* rejoin — cannot
fire either; the identification comes to Kit with the batch, as the artifact
items of batches 12–20 did. Item 4 is construct-shaped but is not recorded as
a construct in the layer, and the lexeme its reading rests on (መትሕት) is not
its own stem. All five stay case-by-case for ruling, at the grades stated —
item 5 as an honest hold.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords — with the standing caution
that a word may be filed under a sister spelling, as መዓት is filed under
መዐት; the Leslau-derived rows appended to that table are cited by their entry
number and verified by English gloss + root context, never by OCR'd fidel);
the corpus itself (`bible_v2.db`: `meqabyan_words` + `verses` +
`meqabyan_gloss`, read-only); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus; the TEI
spellings of all five items agree with the grid); the local study copy of
`canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82 canon files,
518,791 tokens) — reachable this pass, so canon attestation counts are cited
and were re-read from that file. The Wikisource community draft translations
(CC BY-SA 4.0, via Amharic) are cited only as sense corroboration where they
render the verse at all — they are a draft, not an authority; the 1 Meqabyan
draft covers only Ge'ez chs 1–7, so items 2 and 5 have no draft rendering,
and the 2 Meqabyan draft compresses item 4's verse (below).

A note on the batch's shape: this is the first front batch with an honest
hold in it (item 5) and the first whose artifact (item 3) rejoins to a form
that stands whole elsewhere in the same chapter. Items 1 and 2 both turn on
a single letter the lexicon does not account for — item 1's is fully
accounted for by canon attestation instead (hence its grade), item 2's is
not (hence its grade); the contrast is stated in each dossier rather than
smoothed over.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Four forms, 8 tokens in all, spread over four of the five items' verses
(item 4's verse is clean). Every row below was re-read from the live DB in
this pass; all carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. Three are the recurring
citation-word class (the form merely *occurs inside* the entry whose text it
wears); one is a fold misfire of the same practical shape.

1. **ወሰጊድ (2 tokens: 1M 6:20; 3M 4:33, item 1's verse) — "and
   prostration" wearing a "breath" entry.** Its live gloss (route
   `dillmann_body`, target ምስትንፋስ, entry n12425) is the text of the
   Leslau row **ምስትንፋስ** "breath, breathing, 'respiration'" — the form
   occurs inside that entry's citation ("…ወሐመ ርእስክሙ እምብዝኃ ትጋህ
   ወሰጊድ ዘለያልይ — your head suffers from the abundance of vigils and the
   night's prostration…"), and the row's own evidence states the mechanism
   ("whole-token match in Dillmann entry bodies"). The form is ወ +
   **ሰጊድ** "prostration, worship", the noun of ሰገደ (n3070, whose entry
   presents the word in use: "ንሰግድ ወሰጊደነ ንገብእ — let us worship, and
   our prostration… Kuf. 18"). Both occurrences are worship, neither is
   breath: 3M 4:33 "ተጋነየ ቅድሜሁ በብዙኅ ንስሐ ወሰጊድ — he pleaded before
   him with much repentance and prostration"; 1M 6:20 "ወበአምልኮ አማልክት
   ወሰጊድ ለጣዖት — and by the worship of idols and prostration to idols"
   (in strict parallel with አምልኮ "worship"). Counter-gloss available:
   "and prostration / worship" (n3070).
2. **ክሣውዲሆሙ (3 tokens: 1M 23:5, item 2's verse; 2M 8:25; 2M 14:14) —
   "their necks" wearing a "bind with ropes" entry.** Its live gloss (route
   `dillmann_body`, recorded target ኀመየ, entry n4468) is the text of
   **ኀመየ** "vinculis constringere vel ligare, vincire" (to bind in
   fetters) — the row's evidence states the form occurs as a whole-token
   match inside that entry's body. The form is the plural **ክሣውድ** of
   ክሣድ "neck" with the 3mp suffix: Dillmann n6169 (headword ክሳድ) presents
   the plural in the stem's own entry — "Pl. ክሳዳት et **ክሳውድ** (passim
   ከሳውድ scriptum), collum, cervix". All three occurrences are necks:
   1M 23:5 "ውስተ ክሣውዲሆሙ … በመታክፍቲሆሙ — in their necks … on their
   shoulders"; 2M 8:25 "አሠረ እገሪሆሙ ውስተ ክሣውዲሆሙ — he bound their
   feet into their necks" (and then slew them); 2M 14:14 "ኃጥአን እኁዛን
   ውስቴታ ከመ አህባል ሀሎ ውስተ ክሣውዲሆሙ — sinners caught in it, as ropes
   are in their necks". Counter-gloss available: "their necks" (n6169).
3. **ዘኢይመውቱ (1 token: 2M 21:6, item 3's verse) — "who do not die"
   wearing a "sin, error" entry.** Its live gloss (route `canon_stem`,
   recorded target ኢይመውቱ, entry n8661) is the text of **ጌጋይ** "error,
   fraus, destitutio, πλάνη … delictum, peccatum". The form is ዘ + ኢይመውቱ,
   the negative imperfect of ሞተ "to die" (n1472): "እንዘ ኢይመስሉ
   ዘኢይመውቱ — while they are like those who do not die", the sinners of
   the verse fancying themselves immortal (the Wikisource draft at 2M 21:6
   reads "it seemed to them they would not die"). A "sin/error" text cannot
   stand on a "who do not die" form, in this verse or anywhere.
   Counter-gloss available: "who do not die" (n1472).
4. **ውፁዓነ (2 tokens: 1M 21:9, item 5's verse; 3M 9:19) — "they went out"
   wearing a "to marry" entry.** Its live gloss (route `fold_dillmann`,
   recorded target ውፁኣነ, entry n6571) is the text of **አውሰበ** "se
   cohabitare facere i.e. ducere uxorem, in matrimonium ducere" (to take a
   wife) — picked up by an orthographic fold from the form ውፁኣነ occurring
   inside that entry; the row's own evidence even names the right family in
   passing ("ውፁእ (Dillmann n 6873)"). The form is the plural verb of
   **ወጽአ** "to go out" (n6863, pointer to ወፅአ; the family's participle
   ውፁእ at n6873: "egressus … destitutus re, expers rei: ውፁኣን እምሃይማኖት
   — destitute of the faith, 1 Tim. 6,5"), written with ዓ for ኣ. Both
   occurrences are departures with እም: 1M 21:9 "ውፁዓነ እምጸጋሁ ዘወሀቦሙ —
   they went out from his grace which he had given them"; 3M 9:19 "ከመ
   ኢትኩኑ ውፁዓነ እምዘነ በርክሙ ቀዲሙ ርስተ አበዊክሙ — lest you become cast
   out from what your fathers formerly blessed you with, the inheritance
   of your fathers". No marriage is in either verse. Counter-gloss
   available: "they went out / were cast out" (n6873).

Adjacency notes (unglossed verse-mates and near forms, not flags):
መድኃኒት (2 tokens: 1M 36:15; 2M 4:17 — item 1's stem, still null-gloss in
the layer with a recorded segmentation parse to its construct መድኃኒተ) and
መድኃኒተ itself (2 tokens, both at 1M 24:4, null-gloss, route `unresolved`)
— a ruling on item 1 settles neither, and neither form records item 1 as
target or vice versa; በዓመፃ (10 tokens, incl. 2M 21:1 — item 3's rejoined
form standing whole, still null-gloss with a recorded segmentation parse;
the artifact ruling proposed for item 3 does not settle it, and it awaits
the walk in its own right), and ዓመፃ (8 tokens, null-gloss) beside it;
በመታክፍቲሆሙ (1M 23:5, item 2's verse — "on their shoulders", null-gloss);
ወያወርደከ (2M 6:24, item 4's verse — "and he will bring you down",
null-gloss). Two verse-mates were checked and are **not** flagged:
እምእንተ (3M 4:33) wears the pronoun entry n7441, but that entry treats the
form itself ("አድኅነኒ እምእንተ እፈርህ — save me from that which I fear,
Esth. 4 apocr."), so the row wears its own governing entry, unlike the
citation-word flags above; ኢያደሉ (1M 21:9) wears its own root's entry
n7804 (አድለወ), which itself cites the ለገጽ collocation of this verse
("አድለውኩ ለገጽኪ, 1 Reg. 25,35") — the "shows favour/partiality" family is
the verse's sense ("እግዚአብሔር ኢያደሉ ለገጽ — God shows no partiality"),
so that row stands.

---

## 1. መድኃኒቱ — 3M 4:33 (1 token)

### Occurrence

**3M 4:33** — ወውእቱከ ዘበአማን ነስሐ ወፍኖተ መድኃኒቱ ረከበ ከመ ያራኅርኅ ልበ
እግዚኡ ወተጋነየ ቅድመ ሊቁ — "And that one who truly repented found the way
of መድኃኒቱ, so that the heart of his Lord might be softened; and he
pleaded before his superior…" The verse stands in the discourse on
repentance that closes the devil's temptation scene (4:32, the one who
pleads and weeps in repentance; 4:34, perfect repentance defined). The
penitent is the subject throughout: the salvation whose way he finds is
his own. The Wikisource draft at 3M 4:33 renders: "he has truly repented.
He has found the work by which he will be saved" — the draft reads the
phrase as the penitent's salvation (its ፍኖት as "work" rather than "way"
is the draft's own wobble, not evidence about our form).

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መድኀኒቱ, መድኃኒተ, መድኃኒት,
መድኃኒነ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 3M 4:33.

### Evidence

Dillmann n8034: headword **መድኀኒት**, "subst., fem. et m., Pl. መድኀኒታት:
**conservatio, liberatio, redemtio, salus**" (1 Reg. 11,9; Jes. 33; 40,5;
46,13; 51,6; 52,10; Ps. 110,8; Judith 8,17 al.), "pro concr. **σωτήρ**,
Jud. 3,9; 3,15" — the abstract senses lead the entry, the concrete
"Savior" is expressly secondary. The entry presents the suffixed form
itself: "ብከ ትትረከብ **መድኀኒቱ** ለእስራኤል — by you shall his salvation
for Israel be found, Kuf. 31"; "ይሠውዕ ለመድኀኒቱ, Sir. 32,2". Canon
attestation (canon_forms.json, re-read this pass): the stem stands in
canon under both spellings — መድኀኒት (Dillmann's) 47×, **መድኃኒት (our
spelling) 13×** — so the ኃ-for-ኀ writing of the stem is not an invention
of this witness but a canon-attested variant. The suffix -ኡ is the proven
3ms possessive (the layer's commonest suffix: እግዚኡ, ብዕሉ, ሎቱ paradigms).
The bulk run's other one-edit targets are accounted for by the same parse:
መድኃኒተ is this stem's construct (the form a construct analysis would
predict before a suffix), መድኃኒነ a form with the -ነ enclitic — both are
the one stem under other proven affixes, not rival lexemes; no other stem
candidate exists. In this corpus the stem itself (መድኃኒት, 2 tokens) and
its construct (መድኃኒተ, 2 tokens) stand unglossed (adjacency note above);
neither is this form's recorded target.

### Analysis

*Attested:* the lexeme and its sense (n8034); the suffixed form መድኀኒቱ
presented in the stem's own entry (Kuf. 31; Sir. 32,2); the stem in our
exact spelling 13× in canon; the -ኡ suffix as a proven affix; the draft's
salvation reading of this token. *Inferred:* nothing beyond the parse
itself — stem (in this spelling) + 3ms suffix. *Unknown:* any attestation
of the whole form መድኃኒቱ spelled with ኃ; the entry's suffixed citations
are spelled with ኀ.

**Recommendation: "his salvation" — HIGH**, on unambiguous stem +
proven-affix analysis: every letter of the form is accounted for by a
canon-attested stem spelling and the regular 3ms suffix, the parse is
unique, and the suffixed form is presented in the stem's own lexicon
entry — the ወሞጻሕተኒ shape (the ለሌ research round, applied HIGH under
the blanket approval). The abstract sense is recommended over the
concrete "his Savior" because the entry's abstract senses lead and are
the ones its citations multiply, and because the verse's finder is the
penitent himself; the concrete alternative is disclosed, not hidden. A
ruling takes the gloss as recommended.

---

## 2. መጽሑፍ — 1M 23:5 (1 token)

### Occurrence

**1M 23:5** — ወለእኩያንሰ ይትሔየዮሙ እግዚአብሔር ወጽኑሕ ደይኖሙ ውስተ
ክሣውዲሆሙ መጽሑፍ በመታክፍቲሆሙ ወያነብብዋ አመ ኵነኒ በቅድመ መላእክት ወሰብእ
ወኵሉ ፍጥረት — "And as for the wicked, the LORD will hold them in
contempt; and their judgment lies in wait in their necks, መጽሑፍ on their
shoulders, and it will be read aloud at the time of judgment before
angels and men and all creation." The verse is a judgment tableau: the
sentence against the wicked is carried on their own bodies — in their
necks (flag 2 above), written on their shoulders — until it is read out
at the judgment. መጽሑፍ stands in strict parallel with ወጽኑሕ "and (their
judgment) lies in wait / is imminent" (n9363, the form's own headword
entry: "part. insidians … paratus imminens, instans"), a participle like
it. The 1 Meqabyan Wikisource draft covers only Ge'ez chs 1–7, so no
draft rendering of this verse exists.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መጽሐፍ, ወጽሑፍ, ዘጽሑፍ, ጽሑፍ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 23:5.

### Evidence

Dillmann n9217: headword **ጽሑፍ**, "part. **scriptus, inscriptus,
perscriptus, conscriptus**, de iis, quae scripta sunt in libro, tabula
al." — the passive participle of ጸሐፈ "to write" (n9214), attested 79×
in canon. The entry's own citations include this verse's exact
construction and subject: "adscriptus i.e. sententia scripta destinatus:
እለ ጽሑፋን ለዝንቱ ደይን — those written down for this judgment, Judae 4" —
a judgment (ደይን, our verse's ደይኖሙ) to which persons stand written
down. The bulk run's መጽሐፍ target is the book-noun (n9221, 194× canon)
and does not construe: a "book" cannot stand in the participle parallel
"…in their necks, ___ on their shoulders, and it will be read aloud".
The form መጽሑፍ itself is attested nowhere: no Dillmann headword or body
occurrence (body search 0 hits), no Leslau row, no canon occurrence. What
separates it from the headword participle is the prefixed መ- alone, for
which no mechanism is on record — it is not a proven affix on a passive
participle of this stem, and no derived-stem participle of ጸሐፈ in this
shape is presented in n9214.

### Analysis

*Attested:* the lexeme ጽሑፍ and its sense (n9217, headword); the
judgment-inscription construction in the entry's own Jude 4 citation;
the participle parallel in the verse. *Inferred:* our form is that
participle carrying a prefixed መ-. *Unknown:* any attestation of the
መጽሑፍ spelling; a proven warrant for the prefix (a causative-stem
participle is conceivable in the abstract but is presented nowhere for
this root).

**Recommendation: "written (inscribed)" — MEDIUM.** The lexeme, its
sense and the verse's construction are all first-hand; what keeps it
below HIGH is the standing gap of the መርስቱ shape (batch 19, item 2): a
certain lexeme carrying one prefixed letter no source accounts for. A
ruling accepts the መ- as written.

---

## 3. መፃ — 2M 21:6 (1 token) — ARTIFACT

### Occurrence

**2M 21:6** — ወከመ ዝኪ ጥፍዓቶሙ ለኃጥአን በምዕር ከመ ኢይትመክሁ እለ ይኤምፁ
ቢሦሙ እንዘ ኢይመስሉ ዘኢይመውቱ በእንተ ዘአስተጋብዑ ንዋየ ባዕድ በዓ መፃ — "And so
is the destruction of sinners sudden, lest those who wrong their
companions boast, while they are like those who do not die (flag 3
above), because they gathered another's goods በዓ መፃ." The verse closes
the chapter's meditation on ill-gotten wealth (21:1, those who gather a
foreigner
...[truncated 8532 chars]'s money, which was not their own). መፃ is the verse's last word and
construes with nothing that precedes it except through the rejoin
analysed below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መ, መላ, መም, መረ, መሪ, መራ, መሮ,
መሰ, መስ, መሸ, መቃ, መባ, መቶ, መነ, መኑ, መኒ, መና, መን, መኛ, መከ, መካ, መዓ, መየ,
መይ, መጣ, መፀ, መፃፅ, ሞፃ, ኆፃ, ኖፃ, አመፃ, ዊፃ, ዐመፃ, ዓመፃ, ዕፃ, ፃ, ፅፃ, ፋፃ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 21:6.

### Evidence

መፃ alone is attested nowhere: no Dillmann headword or body occurrence,
no Leslau row, no canon occurrence. But the two verse-final tokens rejoin
without remainder: **በዓ + መፃ = በዓመፃ**, the prepositional phrase በ +
**ዓመፃ**, the ዓ-spelling of **ዐመፃ** "injustitia, iniquitas, improbitas"
(Dillmann n6962, whose entry itself cites the phrase: "በዐመፃ: injuste,
inique: Prov. 1,11; Lev. 5,24"). The rejoined form is not a conjecture:
በዓመፃ stands whole **10× in this corpus** (1M 13:25; 17:4; 17:5; 17:7;
24:10; 24:17; 2M 9:21; 20:13; **21:1 — this same chapter**; 3M 5:12) and
**14× in canon**; the ዓ-spelling of the noun stands 71× in canon beside
ዐመፃ's 164×. The head fragment በዓ has exactly one occurrence in the
corpus — this verse (its layer row: 1 token, null-gloss, route
`unresolved`) — so both fragments' sole occurrence is this split, and
both take the artifact text (the batch-13/15/16 pattern, not the
batch-14/18 head-survives pattern). The Wikisource draft at 2M 21:6
renders the clause "Because they gathered money through transgression" —
the draft reads the phrase as the gathering's injustice, corroborating
the rejoin's sense.

### Analysis

*Attested:* the rejoined form በዓመፃ whole, in this corpus (10×, incl.
this chapter) and in canon (14×); the lexeme and its በ-phrase in the
lexicon (n6962); the split in the witness's own word division. *Inferred:*
nothing beyond the rejoin itself. *Unknown:* nothing material.

**Recommendation: ARTIFACT — split-word: በዓ + መፃ = በዓመፃ, "by
injustice" — HIGH (identification).** On a ruling, both fragment rows
take the artifact text (route `kit_ruling_artifact`, the batch-13/15/16
pattern). The rejoined form's own row (10 tokens, null-gloss) is not
settled by this ruling and awaits the walk in its own right (adjacency
note above).

---

## 4. መፍሕተ — 2M 6:24 (1 token)

### Occurrence

**2M 6:24** — ወትትዔበይ በግብረ እደዊከ ወበጣዖትከ እስከ የኃሥረከ እግዚአብሔር
ወያወርደከ መፍሕተ ገሃነም ወይትቤቀለከ በእንተ ኵሉ አበሳ ወኃጢአት ዘገበርከ በዲበ
ምድር — "And you are arrogant in the work of your hands and in your
idols, until the LORD brings you low and brings you down to the መፍሕተ of
Gehenna, and avenges on you all the sins and iniquity you worked on the
earth." The verse is the curse on the self-exalting idolater that closes
the chapter's warning (6:23, "you did not know the LORD your Creator";
6:25 turns to those like him). መፍሕተ is a construct before ገሃነም,
governed by ወያወርደከ "and he will bring you down to". The Wikisource
draft's unit for this verse ([24]) compresses the sentence and passes
over the Gehenna clause ("until the Lord makes you wretched. He shall
convict you of all your sin and iniquity"), so the draft offers no
rendering of our word.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መስሕተ, መባሕተ, መትሕተ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 6:24.

### Evidence

No lexeme ፍሕተ or መፍሕት exists in the sources: no Dillmann headword
(ፍሐተ, ፈሕተ, መፍሕት all absent), no body occurrence of መፍሕተ or ፍሕተ,
no Leslau row, no canon occurrence of either spelling. The bulk run's
rivals fail on lexeme-existence, not merely on sense: መባሕተ would
presuppose በሐተ (n3836), a root Dillmann marks *inusitata* and treats
only as a cognate of ወሐደ/አሐደ "one" (Arabic baḥuta, "pure,
unmixed") — no place-noun from it is presented, and "oneness of
Gehenna" is not a reading; መስሕተ presupposes a ሰሐተ noun that is no
headword in either lexicon. The one form that construes is the bulk
run's third target: **መትሕተ**, construct of **መትሕት** (Dillmann n4245:
"subst. **pars vel locus inferior vel infimus**: ውስተ መትሕተ እሳት — into
the nether part of the fire, Hen. 10,13 … in specie: pars ima terrae,
inferna: በመትሕተ ምድር, Ps. 138,14; Eph. 4,9; ዘመትሕት: infernus"),
attested 74× in canon in this exact construct spelling, and ruled in
this project at batch 20 (መተሕተ, "beneath (the nether part of)"). "He
will bring you down to the nether part of Gehenna" is the Hen. 10,13
idiom with Gehenna in the fire's place. What separates our form from
መትሕተ is the second consonant: ፍ written for ት — a substitution no
proven fold of this witness covers (the proven folds are vowel-order
wobbles and ሐ/ኀ→ሀ, ዐ→አ, ሠ→ሰ, ጸ→ፀ).

### Analysis

*Attested:* the lexeme መትሕት, its construct, and its "nether part of
the fire/inferno" idiom (n4245); the verse's syntax (a construct of
place before ገሃነም under a verb of bringing down). *Inferred:* our form
is that construct with ፍ written for ት. *Unknown:* any attestation of
the መፍሕተ spelling or of a ፍሕት lexeme of any sense; a proven warrant
for the ፍ/ት substitution.

**Recommendation: "the nether part of" — MEDIUM.** Lexeme, idiom and
verse are first-hand and the formally attested rivals are excluded
above; what keeps it below HIGH — and below the top of the band — is
that the letter standing between the witness's spelling and the
attested construct is a consonant, not one of this corpus's proven
vowel-order wobbles (contrast batch 20, item 5, where the same
construct differed by vowel order only and took MEDIUM top). A ruling
accepts the ፍ spelling. The missing evidence that would raise it: any
attestation of መፍሕተ, or of a ፍ/ት interchange elsewhere in this
witness.

---

## 5. ሙኮኑ — 1M 21:9 (1 token) — HOLD

### Occurrence

**1M 21:9** — ወእለሰ ኢተወከሉ በእግዚአብሔር ወተወከሉ በብዝኃ ብዕሉ ሙኮኑ
ውፁዓነ እምጸጋሁ ዘወሀቦሙ እስመ እግዚአብሔር ኢያደሉ ለገጽ — "And those who did
not trust in the LORD, but trusted in the abundance of his wealth —
ሙኮኑ — they went out from his grace which he had given them (flag 4
above), for God shows no partiality." The verse is the dark twin of
21:8 ("whoever trusts in the LORD will live and be glorified and be
exalted exceedingly") and is taken up by 21:10 (those who trust in him,
he guards). ሙኮኑ stands between "the abundance of his wealth" and
"they went out", in a psalm-like meditation on trust; no person or
place is named anywhere in the chapter's movement. The 1 Meqabyan
Wikisource draft covers only Ge'ez chs 1–7, so no draft rendering of
this verse exists.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሙኑ, አኮኑ, ኢኮኑ, እኮኑ, ኮኑ,
ወኮኑ, ዘኮኑ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 21:9.

### Evidence

The form is attested nowhere: no Dillmann headword or body occurrence,
no Leslau row, no canon occurrence (all searches 0 hits this pass). It
is not new to the project's lexicon work: the four Dillmann passes of
2026-12-14 (DILLMANN_PASS1–4_2026-12-14.md) each carried ሙኮኑ through
unresolved, and the bulk run could offer only one-edit targets, every
one of them built on **ኮኑ**, the 3pl perfect of ኮነ "to be, become"
(83× canon) — i.e. every recorded candidate presupposes the same
unexplained prefix ሙ-. No Ge'ez particle, prefix or enclitic ሙ- is on
record in the sources used here. The readings that suggest themselves
are all speculation and are named as such: a proper name (nothing in
the chapter's discourse supports one, and no name-list or lexicon
attests it); a misdivision for ብዕሉም ኮኑ "their wealth — they were…"
(the -ም of a 3mp suffix migrated across the word boundary — but ብዕሉ
in this verse was ruled "his wealth" with the batch-19 corrections on
its other occurrences' evidence, and no witness writes the phrase so);
an unrecorded adverbial particle. None rises to a recommendation under
the grading discipline.

### Analysis

*Attested:* the token, its verse, and the exhaustive negative record
above. *Inferred:* nothing that can be stated as a reading. *Unknown:*
what ሙኮኑ is.

**Recommendation: HOLD — no recommendation.** What is missing, named:
any attestation of ሙኮኑ in a lexicon or a second witness; or a
manuscript spelling at 1M 21:9 (e.g. ወኮኑ or ምኮኑ) that would give the
form a proven parse; or a name attestation if it is a name. Until one
of those surfaces, the form stays openly unresolved — the ለሌ posture,
except that here even the referent is unknown.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | መድኃኒቱ | 3M 4:33 | "his salvation" | HIGH (stem in this spelling 13× canon; suffixed form presented in the stem's own entry n8034; proven -ኡ suffix, unique parse) |
| 2 | መጽሑፍ | 1M 23:5 | "written (inscribed)" | MEDIUM (headword participle n9217 certain; prefixed መ- unexplained — the መርስቱ shape) |
| 3 | መፃ | 2M 21:6 | ARTIFACT: በዓ + መፃ = በዓመፃ, "by injustice" | HIGH (identification; rejoin whole 10× in corpus incl. 2M 21:1, 14× in canon) |
| 4 | መፍሕተ | 2M 6:24 | "the nether part of" | MEDIUM (lexeme + idiom n4245 first-hand; ፍ-for-ት substitution unwarranted by any proven fold) |
| 5 | ሙኮኑ | 1M 21:9 | — | HOLD (attested nowhere; missing evidence named in the dossier) |

Items 1–4 carry recommendations; item 5 is an honest hold, the first
in the front batches since the held pile that batch 12 cleared. None
falls in a class-approved category, so all five come to Kit
case-by-case. If items 1–4 settle as recommended: **4,046 → 4,051
forms, 12,953 → 12,958 tokens** (+5/+5 — the artifact item settles two
one-token rows, its head fragment በዓ included; item 5 held). The
live-error flags at the head of this file — ወሰጊድ (2 tokens, "and
prostration" wearing "breath"), ክሣውዲሆሙ (3, "their necks" wearing
"bind with ropes"), ዘኢይመውቱ (1, "who do not die" wearing "sin,
error") and ውፁዓነ (2, "they went out" wearing "to marry") — are
likewise replacement-only if Kit orders their correction (8 tokens in
all); none is part of this batch's five.
