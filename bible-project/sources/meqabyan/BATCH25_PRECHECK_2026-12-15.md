# Batch 25 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 24, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 25 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 90 (batch 24, indices
85–89 — ማዕደተ, ሜዶና, ምሉሐን, ምልዓተ, ምሬተ — has been ruled and applied),
checking every candidate against the live layer read-only (`bible_v2.db`,
`mode=ro`). Two forms intervene before the batch proper and neither is taken:
index 90's ምሬት is null-gloss but records batch 24's ምሬተ — now glossed
"earth" — as its segmentation target, so it sits in the class-approved
recorded-target chain and its gloss comes by the cascade, not by a ruling;
index 91's ምርዓተ is already glossed (route `fold_canon`). The walk lands on
indices 92–96 — ምሮትከ, ምሰአል, ምስሐለ, ምስኢሆሙ, ምውቀ — all one-token
forms, all currently null-gloss in the layer, all route `unresolved` with
recorded target NULL. The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ
and ፈንዎቶሙ are not in this stretch of the list and were not passed; neither
of the two known split-word pairs awaiting their own rulings (ትእም + ርተ at
3M 1:13, ወፈ + ጠሮ at 3M 4:10) is in this stretch either. Live glossed totals
verified before the walk: **4,107 forms / 13,015 tokens** (null-gloss residue
5,169 forms / 9,279 tokens of 9,276 forms / 22,294 tokens in all; `PRAGMA
foreign_key_check` 176,042 rows, the standing baseline).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. None carries a recorded target, so no recorded-target
chain can fire for any of them. Item 5 is construct-shaped before the
following word, but it is not recorded as a construct in the layer (route
`unresolved`, target NULL) and its stem ምውቅ has no row in the layer at all,
so the uncited-construct class — which cascades off a glossed stem row —
cannot fire. Items 1 and 4 are suffix forms, item 2 a place noun, item 3 a
list accusative. All five stay case-by-case for ruling, at the grades stated.
There is no hold in this batch.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords — with the standing caution
that a word may be filed under a sister spelling, as ምስኣል is filed with ኣ
for this witness's አ, n2864, and ምስሓል with ሓ for this witness's ሐ, n13710);
the corpus itself (`bible_v2.db`: `meqabyan_words` + `verses` +
`meqabyan_gloss`, read-only); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus; the
TEI spellings of the items spot-checked — ምሮትከ, ምስሐለ, ምውቀ — agree with
the grid); the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens) —
reachable this pass, so canon attestation counts are cited and were re-read
from that file. The Wikisource community draft translations (CC BY-SA 4.0,
via Amharic) are cited only as sense corroboration where they render the
verse at all — they are a draft, not an authority; the 1 Meqabyan draft
covers only Ge'ez chs 1–7 and its chapter divisions diverge from the grid,
so no draft rendering is claimed for items 1, 4 or 5, and the 2 Meqabyan
draft's chapter 11 is cited at item 2 and in flag 2 with its shifted
division noted.

A note on the batch's shape: four of the five are a certain lexeme standing
one letter from its attested shape, with the verse — in item 4's case a
canon quotation standing in the verse — supplying the selecting evidence;
item 2's lexeme is attested in a phrase Dillmann cites from Maccabees
itself. All five therefore sit at MEDIUM, four at the top of the band.
Item 3 carries the batch's one genuine fork (its stem's only other corpus
occurrence stands where Exodus puts the mercy seat), stated in its dossier;
the lexicon backs only one side of it, which is why item 3 sits below the
top of the band.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Three flags, 9 tokens in all, spread over three of the five items' verses.
Every row below was re-read from the live DB in this pass; all carry
non-null glosses, so any correction Kit orders **replaces** an existing
gloss and changes no totals. Repair is a ruling-batch matter, not part of
this pre-check. Flag 1 is a spurious segmentation (a verb carved until a
noun falls out); flags 2 and 3 are the recurring citation-word class (the
form merely *occurs inside* the entry whose text it wears). Flag 3 is the
largest of the three and the most consequential: ፀሐየ is this witness's
regular word for "the sun" in all seven of its occurrences, and every one
of them currently wears a verb entry about adorning.

1. **ዘከትልከነ (1 token: 1M 4:17, item 1's verse) — "that you killed us"
   wearing a "worm" entry.** Its live gloss (route `segmentation`,
   recorded target ትል, entry n7428) is the text of **ዕፄ** "vermis,
   vermiculus cujusvis generis" — the worm/moth entry (n7428, whose own
   tail records the Vocabularium equation ዕፄ = ትል). The row's evidence
   states the parse plainly: "segmentation ዘ+ከ+ትል+ነ+ከ -> stem ትል" — the
   pass carved the verb ከተልከነ until the noun ትል fell out of its middle.
   The form is ዘ + ከተልከነ, the perfect of **ቀተለ** "occidere,
   interficere, necare" (n3450; the form writes ከ for ቀ, this witness's
   habit) with 2ms subject and 1cp object suffix: "እንዘ ታመስል ከመ
   ዘከትልከነ አስተዳሎከ ለነ ሕይወተ — while it seems as though you had
   killed us, you have prepared life for us" — the martyrs' paradox to
   the king, in a verse whose every other clause is about killing and
   life. No worm is in the verse. Counter-gloss available: "that you
   killed us" (n3450).
2. **ወአብሕርተ (1 token: 2M 11:13, item 3's verse) — "and the seas"
   wearing a "stir oneself" entry.** Its live gloss (route
   `segmentation`, recorded target አብሕርተ, entry n2478) is the text of
   **አንሳሕስሐ** "se movere vel commovere, moveri" — the same wrong entry
   batch 24 flagged on ወእሳተ at 3M 4:10, attached here by a bare
   two-piece parse (ወ + አብሕርተ) to a form that does not occur in that
   entry at all. The form is ወ + አብሕርተ, the plural of **ባሕር** "mare,
   lacus magnus" in the list accusative: Dillmann's ባሕር entry itself
   presents the plural — "Pl. **አብሕርት** {Pl. etiam ባሕራት} mare"
   (n3818). The verse is the tabernacle-furnishing list, and the temple
   "sea" — the great laver of 3 Reg. 7 — is a furnishing; Dillmann,
   cataloguing this very passage's vessels, lists the word without
   identifying it: "inter vasa tabernaculi sacri enumerantur **አብሕርት**
   ወመዳቅሕ ወመሣውር ወመዋድድ al., Macc. f. 18" (n7948). The Wikisource 2
   Meqabyan draft renders the list at its [12] with "the sea" among the
   items ("he prepared the rings, the joiners, and the sea with the
   image of the Cherubim" — its division is shifted, but the word it
   renders "the sea" is this one). Counter-gloss available: "and the
   seas" (n3818). The caveat is recorded, not hidden: in the list the
   word denotes the temple sea/laver by sense, and what the correction
   asserts is the lexeme — the present "stir oneself" text is wrong
   under any reading.
3. **ፀሐየ (7 tokens, incl. 1M 8:10, item 5's verse) — "the sun" wearing
   an "adorn" entry.** Its live gloss (route `dillmann_body`, entry
   n2624) is the text of a quadriliteral verb "ornare, comere, exornare"
   (its citations run on አሰርገወ, e.g. Sir. 42:21); the row's evidence
   states the form occurs in Dillmann entry n2624 only — it stands
   inside that entry's citations. The form is **ፀሐይ**, the spelling
   Dillmann's own sun entry lists as its variant: n9643 headword
   **ፀሓይ** "(vel **ፀሐይ**) subst. … sol". All seven occurrences were
   read in this pass and every one is the sun word: "ዘዓሠርቅ ፀሐየ
   በዲበ ምድር — who makes the sun rise over the earth" (1M 5:3); "ፈጠረ
   ፀሐየ ወወርኃ — he created the sun and the moon" (1M 5:16; again
   1M 27:8; 2M 6:18); "ዓቀመ ፀሐየ በገባዖን — he made the sun stand still
   at Gibeon" (2M 8:24, the Joshua token); "ዘአሠርቅ ፀሐየ — who makes
   the sun rise" (2M 12:12); and item 5's verse, where the token stands
   in construct, "ምውቀ ፀሐየ — the heat of the sun" (1M 8:10).
   Counter-gloss available: "the sun" (n9643) — the form-level gloss;
   the 1M 8:10 token reads "of the sun" in its construct, as the item 5
   dossier states.

Adjacency notes (unglossed verse-mates and near forms, not flags):
ኡረተ (1M 4:17, null-gloss, fold target ዑረተ — Dillmann n7229 ዑረት
"caecitas", whose entry cites ዑረተ ልብ "blindness of heart" from Marc.
3:5, Rom. 11:25 and Macc. f. 1; it is item 1's frame phrase and awaits
the walk in its own right); ሕፀፀ, አእ, አስተርአይናከ, ወኪያነሰ, ታመስል,
አስተዳሎከ and ልብከ (1M 4:17, null-gloss); ኃጢአተ, ያስተርኢ, ለካህናቲሁ,
የሐውሩ and በየዋሃተ (2M 11:21, null-gloss); ወኆፃደተ (2M 11:13,
null-gloss — the list's remaining unidentified item; no lexicon hit was
found for it under any spelling tried in this pass, and there is no live
gloss to correct, so it is noted, not flagged); ግበሪሃ (2M 11:13,
null-gloss); ምስሐል (2M 11:25, null-gloss, fold target ምሥሀል — item 3's
stem in its absolute spelling, in the same chapter; see item 3);
ባሕቲቱ and ወአልቦ (1M 5:22, null-gloss); ወነፋስኒነበረት, ወእሳትኒ, ነበረት,
ዘዚአሃ and ወኮነት (1M 8:10, null-gloss); ኀበ (1M 8:10, twice,
headword-ambiguous with no gloss taken — not a flag). Verse-mates
checked and **not** flagged: ወምስትሥራየ (2M 11:21) wears its own
lexeme's entry n2613 (ምስትስራይ, "locus expiatorius"), which cites this
verse's very phrase from Macc. f. 18 — the form's own entry, not a
citation-word match; መርሖሙ (1M 5:22) wears its own stem's entry n1199
(መርሕ, "dux, ὁδηγός") — "their guide", the verse's word; ወባሕቱ
(1M 4:17) wears its own entry n3838 (the restrictive particle); በእንተ
(1M 4:17) wears its own entry n5742 (the standing homograph resolution);
ወዓሠነየ (2M 11:13) is a Kit ruling and ወኪሩበ (same verse) a Kit
variant ruling (n6100, the cherub) — both stand; ደብተራ (2M 11:13)
wears its own headword entry n7989; ነፋስ (1M 8:10) wears its own
headword entry n5325.

---

## 1. ምሮትከ — 1M 4:17 (1 token)

### Occurrence

**1M 4:17** — ወባሕቱ አስተርአይናከ ከመ ሕያዋን ንሕነ በእንተ ኡረተ ልብከ ወሕፀፀ
አእ ምሮትከ ወኪያነሰ እንዘ ታመስል ከመ ዘከትልከነ አስተዳሎከ ለነ ሕይወተ —
"But we appeared to you like animals, because of the blindness of
your heart (ኡረተ ልብከ — see the adjacency note) and the deficiency
and your ምሮትከ; and while it seems as though you had killed us
(flag 1), you have prepared life for us." The speakers are the blessed
martyrs, answering the king: 4:16 opens "ወአውሥእዎ ቡሩካን ሰማዕት
ወይቤልዎ — and the blessed martyrs answered him and said", and 4:18
turns the sentence back on him ("but you and your gods will descend
into the judgment of the fire"). ምሮትከ is the last of the king's
defects in the martyrs' charge — a moral quality of the persecutor,
in the company of blindness of heart. The 1 Meqabyan draft's chapter 4
division diverges from the grid and renders the martyrs' answer in
other words; no draft rendering of this token is identifiable, and
none is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምረትከ, ምንትከ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 4:17.

### Evidence

Dillmann n1211: headword **ምረት**, "n. act. et subst., i.q. ምረር, ut
Deut. 29,17; Num. 33,9; Sap. 8,16; **ምረተ፡ ሕምዝየ** Thren. 3,20;
**በምረተ፡ ነፍሱ** Sir. 4,6; contumacia Kuf. 1", with the Leslau line:
"mǝrrat — bitterness, anger, rancor, rebellion". The entry presents
the construct ምረተ itself, in a suffixed environment (በምረተ ነፍሱ,
"in the bitterness of his soul", Sir. 4:6). Canon: ምረት 3×, ምረተ 1×;
ምረትከ 0×, ምሮትከ 0×. With the 2ms suffix the paradigm gives ምረትከ
"your bitterness"; our form differs from it in one vowel order, ሮ
for ረ (ምሮትከ for ምረትከ) — this witness's commonest wobble. The bulk
run's other target does not construe: ምንትከ would be ምንት "quid?"
(n1366, the interrogative pronoun, 3× canon as ምንትከ) + -ከ — "and
the deficiency and your what?" is not a charge the martyrs bring, and
the pronoun stands in no defect list. The verse's frame is a defect
list of the king (blindness of heart, deficiency, X), and ምረት's
sense range — bitterness, anger, rancor, with the Kufale's
"contumacia" (stubbornness) recorded in the same entry — is the only
candidate that fills it.

### Analysis

*Attested:* the lexeme and its senses (n1211, headword; 3× canon);
its construct ምረተ presented in the entry's citations, once in a
suffixed phrase (Sir. 4:6); the martyrs' speech frame and the defect
list the form closes (4:16–18). *Inferred:* our form is ምረትከ with
ሮ written for ረ. *Unknown:* any attestation of the ምሮትከ spelling
itself, in canon or in the lexicon.

**Recommendation: "your bitterness" — MEDIUM, top of the band.** The
lexeme, the presented construct, the regular -ከ suffixation and the
verse's defect list select the reading out of the formally non-unique
target set; the single rendering takes the headword's first sense,
the one the Leslau line leads with — the entry's wider range (anger,
rancor, and the Kufale's stubbornness) is recorded here, not folded
into the gloss, per the wording rule. What keeps it below HIGH is
that the target is not formally unique (ምንትከ stands one edit away,
excluded by sense alone) and the spelling as written is attested
nowhere — the batch-23 item-1 and batch-24 item-1 shape. A ruling
accepts the ሮ spelling as written.

---

## 2. ምሰአል — 2M 11:21 (1 token)

### Occurrence

**2M 11:21** — እስመ ምሰአል ወምስትሥራየ ኃጢአተ ይእቲ በኀበ ያስተርኢ
ለካህናቲሁ ለእለ የሐውሩ በየዋሃተ — "For a place of petition and a
propitiation of sin is that which appears before his priests, who
walk in humility." The chapter is the tent chapter: 11:12–13 give the
furnishings (item 3's verse), and the chapter closes by naming what
the tent *is* — our verse is that naming, predicated (ይእቲ, "it is")
of the tent before its priests. The phrase's second half is already
glossed in the layer: ወምስትሥራየ wears its own entry n2613
(ምስትስራይ, "locus expiatorius" — checked, not flagged, in the
adjacency notes). The Wikisource 2 Meqabyan draft renders this
chapter's tent theology at its [20]–[21]: "For the Temple is a place
of supplication and atonement for sin for those who live in
innocence and for the priests. It is a place for those who do His
Will, where He will hear their pleas…" — the draft's division is
shifted against the grid, but the phrase it renders is our verse's,
and it reads both halves as place-and-function nouns, as below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምሰል, ሰአል, ተሰአል";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 11:21.

### Evidence

Dillmann n2864: headword **ምስኣል**, "subst. **locus petitionis,
sacellum precibus fundendis destinatum, oratorium**, praedicatur de
ecclesia: Clem. f. 108; **ትኩን፡ ምስኣለ፡ ወምስጋደ፡ ወምስትስራየ፡ ኀጢአት**
Clem. f. 194; Clem. f. 231; Deg.; Org. 4" — "a place of petition, a
chapel appointed for offering prayers, an oratory, predicated of the
church". The Clem. f. 194 citation is our verse's own frame: "let it
be a place of petition and a place of worship and a propitiation of
sin" — the same triad our verse compresses to its first and third
members. And the sister entry cites the phrase from this book
itself: n2613 (ምስትስራይ) gives "(ecclesia) ንስኣል፡ ወምስትስራየ፡ ኀጢአት፡
Clem. f. 108; Clem. f. 194; **Macc. f. 18**; Deg.; Org. 4" — the
Maccabees folio is this passage. The root is ሰአለ "rogare… petere,
poscere, postulare" (n2858; canon ሰአለ 7×, ሰአል 5×, ተሰአለ 2×). The
noun itself stands in no canon count (ምስኣል 0×, ምስኣለ 0×, ምሰአል
0×) — its attestations are the lexicon's citations, two of them from
the phrase our verse carries. Our form differs from the headword in
the glottal's vowel order alone: ምሰአል for ምስኣል (ሰአ for ስኣ — the
አ/ኣ order swap on the second radical, with the first radical's
vowel carried). The bulk run's targets are the verb's own forms and
fail as nouns in the predication: ምሰል has no entry; ሰአል and ተሰአል
are verb forms ("he asked", "he was asked") — "for he-asked and a
propitiation of sin is that which appears…" does not construe, where
the place noun completes the chapter's naming of the tent and
matches its parallel member's shape (ምስትሥራየ, likewise a መ-noun of
place/function).

### Analysis

*Attested:* the lexeme and its place-of-petition senses (n2864,
headword); the very phrase, cited in n2864 from Clem. f. 194 and in
n2613 from Macc. f. 18 — this passage; the root and its asking
senses (n2858); the draft's "place of supplication and atonement
for sin… for the priests". *Inferred:* our form is that noun with
the glottal's vowel order swapped. *Unknown:* any attestation of
the ምሰአል spelling itself.

**Recommendation: "a place of petition" — MEDIUM, top of the band.**
Lexeme, phrase attestation from Maccabees itself, the chapter's
predication and the draft all select the reading; the single
rendering takes the headword's lead gloss ("locus petitionis" —
the entry's "oratorium" is its church application, recorded in the
entry, not folded into the gloss). What keeps it below HIGH is
that the form as spelled is attested nowhere — the headword stands
one vowel order away, the batch-24 item-4 shape (a construct
presented in an entry's Maccabees citation, our spelling one letter
off). A ruling accepts the ሰአ spelling as written.

---

## 3. ምስሐለ — 2M 11:13 (1 token)

### Occurrence

**2M 11:13** — ወዓሠነየ ግበሪሃ ለቅድስት ደብተራ ምስሐለ ወኆፃደተ ወኪሩበ
ወአብሕርተ — "And he adorned its work for the holy tent: the ምስሐለ
and the ኆፃደተ and the cherub and the seas (flag 2)." The list
continues at 11:14 (ወመቅድሐ ወመሣውረ ወመዋድደ — "and the ladles(?)
and the … and the …", the implements Dillmann puzzles over at
n7948) and the chapter's frame is the sanctified censers of Korah's
company gathered into the tent (11:11–12). Our form stands first in
the furnishing list, in the accusative the list's other members
share (ኪሩበ, አብሕርተ carry the same final -e). The stem's absolute
spelling stands once more in the same chapter, at 11:25: "ወይትናገር
በመልዕልተ ምስሐል በደብተራ መርጡል — and he speaks from above the
ምስሐል in the appointed tent, and his glory appears to his chosen
ones" — where Exodus puts the voice from above the mercy seat
between the cherubim (Ex. 25:22; Num. 7:89); that occurrence is
null-gloss in the layer (fold target ምሥሀል) and is *not* part of
this item — see the fork below. The 2 Meqabyan draft's list
renderings (its [12]–[13]: "the rings, the joiners, and the sea…",
"He made the cups, the curtains, the grounds of the Tent…, the
altar, and the jugs") are too loose and too divergent in division
to select a candidate for our form, and none is claimed from them.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምስለ, ምስሐ, ምስሐብ,
ምስሐከ, ምስሐገ, ምስሐግ, ምስሐፍ, ምጽሐለ, አስሐለ"; missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 2M 11:13.

### Evidence

The root is Dillmann's: n2471 **ሰሐለ**, "I,1 [سَحَلَ decorticavit,
derasit, detersit; مِسْحَلٌ lima, dolabra; amh. ሳለ acutum esse]
Subj. ይስሐል, (detergere, polire) **acuere**" — to sharpen, to
polish; the Arabic cognate cited in the entry is itself the
instrument noun مِسْحَلٌ "a file". Leslau's family is complete and
consistent (CDG 493b, carried in the CSV's Leslau rows): አስሐለ
"causative of ሰሐለ" (n13708), ሰሓሊ "who sharpens" (n13709), and the
instrument noun itself — n13710: headword **ምስሓል**, "mǝsḥāl (Lt)
**means of sharpening, whetstone**". A መqtāl instrument noun from
"to sharpen" is a whetstone; among the tent's implements — the
list's other members are vessels and furnishings, and Dillmann
guesses the neighbouring list-word መዳቅሕ (11:14) as spoons or
fire-irons (n7948) — a whetstone stands in the implement class the
list is made of. Our form is that noun in the list accusative, with
ሐ written for the lexicon's ሓ (the witness's ሐ/ሓ variation is
passim in these books). Canon: ምስሐለ 0×, ምስሐል 0×, መስሐለ 0×; the
fold spelling ምሥሀል 1× — the tradition knows the word. The corpus
knows it too: the absolute ምስሐል at 11:25 (above) is this stem,
whatever its furniture identity there. The bulk run's rivals fail:
ምስለ is the preposition "with"; ምስሐብ is Dillmann's "extractio"
(n2488, from ስሐበ "to draw out") — an abstract act, not a list
item, and one letter further; ምስሐፍ, አስሐለ and the rest are verb
forms or unattested nouns, and none construes as a furnishing.

### Analysis

*Attested:* the root and its sharpen/polish senses (n2471,
headword, with the Arabic instrument cognate in the entry); the
instrument noun itself in Leslau (n13710); the stem's second corpus
occurrence at 11:25 and its one canon occurrence under the fold
spelling. *Inferred:* our form is that noun, accusative, ሐ for ሓ.
*Unknown:* any attestation of the ምስሐለ spelling itself; and the
furniture identity of the stem at 11:25 (next paragraph).

**Fork, flagged:** the stem's only other occurrence (11:25) stands
where Exodus puts the mercy seat, and the 2 Meqabyan draft renders
that verse "He would speak from the mercy seat (joiner) where He
forgives in the special Tent" (its [24] — the parenthetical is the
draft's own hesitation). If the stem names the mercy seat there, a
ruling on this item in the whetstone sense does not settle 11:25,
and a mercy-seat sense for the stem would have to be argued
separately. But no lexicon on hand supports a mercy-seat sense for
this stem — Dillmann's propitiation word is ምስትስራይ (n2613), the
word this chapter itself uses at 11:21 — and the draft is a draft,
Amharic-mediated, guessing at a compound. The fork is therefore
disclosed, not followed: the recommendation rests on the lexicon
alone.

**Recommendation: "a whetstone" — MEDIUM, fork flagged.** The
instrument noun is Leslau-attested and the root is Dillmann's; the
single rendering takes Leslau's concrete noun. What keeps it below
the top of the band is the fork: the form itself is attested
nowhere, the lexicon files the stem under ሓ, and the stem's sister
occurrence raises a furniture question the lexicon does not answer.
A ruling settles this token (2M 11:13); whether it extends to the
absolute ምስሐል at 11:25 is a separate question the ruling should
state.

---

## 4. ምስኢሆሙ — 1M 5:22 (1 token)

### Occurrence

**1M 5:22** — እስመ ይቤ እግዚአብሔር ባሕቲቱ መርሖሙ ወአልቦ ምስኢሆሙ
አምላከ ነኪር — "For the LORD said: He alone is their guide, and
there is no strange god ምስኢሆሙ." The verse is Deut. 32:12
standing in the text: "so the LORD alone did lead him, and there
was no strange god with him" — pluralized here, because the
antecedent is plural (መርሖሙ, "their guide", wearing its own stem's
entry n1199, checked in the adjacency notes). ምስኢሆሙ stands
exactly in the slot Deut. 32:12 fills with the suffixed
preposition "with him". No draft rendering of this verse is
claimed (the 1 Meqabyan draft's chapter 5 division diverges from
the grid); the canon quotation frame is the corroboration, and it
is stronger than the draft.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምስሊሆሙ, ምስሌሆሙ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness);
no segmentation or root resolution". Refs: 1M 5:22.

### Evidence

Dillmann n1270: headword **ምስለ**, "praep. (cujus forma antiquior
**ምስሌ** Gal. 2,9 Polygl.; c. pron. suff. ምስሌየ, ምስሌከ caet.)…
cum" — the preposition "with", whose suffixed forms the entry
presents in the ምስሌ- stem. Canon: ምስለ 1,468×; the suffixed form
ምስሌሆሙ 268×, its vowel variant ምስሊሆሙ 1×; ምስኢሆሙ 0×, ምስኢ 0×.
In this corpus the phrase already stands glossed in its standard
spelling: ምስሌሆሙ "with them" (9 tokens, route `segmentation`)
and ምስሌሁ "with him" (10 tokens). Our form is that phrase with
the preposition's ለ replaced by ኢ — ምስኢሆሙ for ምስሌሆሙ (or its
variant ምስሊሆሙ): both recorded targets are the same lexeme with
the same suffix, one fidel apart, and the English is identical
under either. No other candidate exists: the slot is Deut.
32:12's, the suffix -ሆሙ matches the verse's plural antecedent
(መርሖሙ), and nothing else in the lexicon fills "there is no
strange god ___" with a plural object.

### Analysis

*Attested:* the preposition and its suffixed paradigm (n1270,
headword, the antiquior ምስሌ- stem presented); the standard
suffixed form 268× canon and glossed in this corpus; the Deut.
32:12 frame standing in the verse. *Inferred:* our form is that
suffixed form with ኢ written for ለ. *Unknown:* the mechanism of
the substitution — ለ-deletion or letter confusion has no proven
fold on record, and the ለ-less spelling is attested nowhere, in
canon or corpus.

**Recommendation: "with them" — MEDIUM, top of the band.** The
sense is fixed by the lexeme, the suffix and the quotation frame;
the single rendering is the gloss the layer already carries on the
standard spelling. What keeps it below HIGH is the batch-22 ላቱ
shape: two one-edit targets (formally non-unique, though the same
lexeme and the same gloss under both) and a letter substitution
no proven mechanism performs. A ruling accepts the ኢ spelling as
written.

---

## 5. ምውቀ — 1M 8:10 (1 token)

### Occurrence

**1M 8:10** — ወነፋስኒ ነበረት ኀበ ዘዚአሃ ወኮነት ነፋስ ወእሳትኒ ነበረት
ኀበ ዘዚአሃ ወኮነት ምውቀ ፀሐየ — "And the wind also sat in its place
and became wind; and the fire also sat in its place and became
ምውቀ of the sun (flag 3)." A creation-disposition verse: each
element takes its station and becomes what it is — the wind
becomes wind, and the fire becomes the sun's heat. ምውቀ stands in
construct shape before ፀሐየ. The 1 Meqabyan draft covers only
Ge'ez chs 1–7, so no draft rendering of this verse exists.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምዉቀ, ምውቅ, ምውተ,
ምውት, ምውእ"; missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution". Refs:
1M 8:10.

### Evidence

Dillmann n1468: headword **ምዉቅ**, "**vel ምውቅ**: part. **calidus
(fervidus)**: ምውቅ፡ ከመ፡ እሳት Hen. 14,13; ለከሰ፡ ምዉቅ፡ አልባሲከ፡
ውእቱ Job 37,16; ζεστός Apoc. 3,15; ኅብስት፡ ምውቅ 1 Reg. 21,6…;
**subst. Kuf. p. 38**", with the Leslau line: "mǝwwǝq — warm, hot,
burning, ardent, fervent". The entry itself gives our stem's
spelling (ምውቅ) as the variant of its headword, cites it of fire
(Hen. 14:13, "hot as fire"), and records its substantive use
(Kuf. p. 38). Canon: ምውቅ 2×. The noun twin of the phrase stands
in the next entry but one: n1470 **ሙቀት**, "n. act. calescere,
**calor**: **እስከ፡ ሙቀተ፡ ፀሓይ** (עַד־חֹם הַשֶּׁמֶשׁ) 2 Esr. 17,3;
ሙቀተ፡ ሐሩር Hen. 4" — "until the heat of the sun" is ሙቀተ ፀሓይ
in canon's own wording (canon ሙቀተ 1×), the exact phrase our
verse builds with the participle stem. Our form is that stem in
construct: ምውቀ, the final -e of the construct state before
ፀሐየ, the substantive participle standing where n1470's noun
stands in 2 Esr. The bulk run's other targets fail: ምውተ and
ምውት are the death family ("and the fire became death of the
sun" is not a creation disposition), ምውእ has no entry, and
ምዉቀ is the headword's own spelling of the same construct — the
same reading under either spelling of the stem.

### Analysis

*Attested:* the stem in our spelling, as the entry's own variant
(n1468, with a fire citation and a recorded substantive use);
the phrase's noun twin with this verse's exact genitive (n1470,
2 Esr. 17:3); the stem 2× canon; the verse's element parallelism
(wind→wind, fire→the sun's heat). *Inferred:* our form is the
stem's construct, the substantive participle read as "heat" on
the strength of n1470's identical phrase. *Unknown:* any
attestation of the construct ምውቀ itself.

**Recommendation: "heat of" — MEDIUM, top of the band.** Stem,
construct formation and the canon phrase-twin select the
reading; the single rendering takes the substantive sense the
phrase requires (the participle's adjectival base, "hot", is
recorded in the analysis, not folded into the gloss, per the
wording rule). What keeps it below HIGH is that the construct as
spelled is attested nowhere and the substantive equation rests
on the sister entry's phrase rather than on a presented
construct of this stem — the batch-24 item-5 shape, one step
further from the lexicon. A ruling accepts the construct as
written.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ምሮትከ | 1M 4:17 | "your bitterness" | MEDIUM, top (lexeme ምረት n1211 with construct presented; ሮ for ረ in the suffixed form; rival ምንትከ excluded by sense) |
| 2 | ምሰአል | 2M 11:21 | "a place of petition" | MEDIUM, top (headword ምስኣል n2864; the phrase cited from Macc. f. 18 at n2613 and from Clem. f. 194 at n2864; glottal vowel order swapped) |
| 3 | ምስሐለ | 2M 11:13 | "a whetstone" | MEDIUM, fork flagged (instrument noun ምስሓል in Leslau n13710, root ሰሐለ n2471; ሐ for ሓ, list accusative; fork: the stem at 2M 11:25 stands where Exodus puts the mercy seat — no lexicon support, disclosed not followed) |
| 4 | ምስኢሆሙ | 1M 5:22 | "with them" | MEDIUM, top (ምስለ n1270 paradigm; standard form 268× canon and glossed in this corpus; Deut. 32:12 frame; ኢ for ለ, mechanism unknown) |
| 5 | ምውቀ | 1M 8:10 | "heat of" | MEDIUM, top (stem ምውቅ given as the variant at n1468, substantive use recorded; the phrase's noun twin ሙቀተ ፀሓይ at n1470, 2 Esr. 17:3) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit
case-by-case. If all five settle as recommended: **4,107 → 4,112 forms,
13,015 → 13,020 tokens** (+5/+5). One collateral question rides with
item 3: if Kit's ruling on ምስሐለ is extended to the stem's absolute
spelling ምስሐል at 2M 11:25 (1 token, null-gloss), the gain is +6/+6:
**4,113 forms / 13,021 tokens** — the dossier's fork note states why
that extension should be ruled expressly, not assumed. The live-error
flags at the head of this file — ዘከትልከነ (1 token, "that you killed
us" wearing "worm"), ወአብሕርተ (1, "and the seas" wearing "stir
oneself") and ፀሐየ (7, "the sun" wearing "adorn") — are likewise
replacement-only if Kit orders their correction (9 tokens in all);
none is part of this batch's five.
