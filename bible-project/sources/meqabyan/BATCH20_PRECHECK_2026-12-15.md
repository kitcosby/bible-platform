# Batch 20 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 19, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 20 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from batch 19's last form
(መስተዓግሠ, index 64), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). No settled form, no presented form and no standing
hold intervenes: the walk lands directly on indices 65–69 — መስፍርት, መቃቢሰ,
መቃብሰ, መቢይ, መተሕተ — all one-token forms, all currently null-gloss with
route `unresolved` in the layer. The standing holds ለሌሎሙ, ለታልየ and ሉብኦ
are not in this stretch of the list and were not passed (ለሌ itself was
settled 2026-12-15 by Kit's reversed ruling, "to the Levite"). ሰበዎተ and
ፈንዎቶሙ remain open questions (glossed, flagged in batches 17 and 18), not
front items. Live glossed totals verified before the walk: **4,036 forms /
12,943 tokens** (null-gloss residue 5,240 forms / 9,351 tokens of 9,276 forms
/ 22,294 tokens in all).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. None carries a recorded target in the layer (all five
rows have `target` NULL), so no recorded-target chain fires. Item 2 is a case
form of a glossed stem and item 5 of a lexicon-attested stem, but neither is
*recorded* as a construct in the layer, neither stem row carries the
recorded parse the class rule fires on, and neither reading is of the
"stem gloss + of" shape the class approves — all five stay case-by-case for
ruling, at the grades stated.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords; DillmannData-derived evidence
carries its CC BY-SA-NC 4.0 term; the Leslau-derived rows appended to that
table are cited by their entry number and verified by English gloss + root
context, never by OCR'd fidel); the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Lampy study
dir's `canon_forms.json` (canon attestation counts: 518,791 tokens / 83,990
distinct forms over 82 canon files); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus). The
Wikisource community draft translations (CC BY-SA 4.0, via Amharic) are cited
only as sense corroboration where they render the verse at all — they are a
draft, not an authority, and their verse numbering drifts by a unit in
places.

A note on the batch's shape: items 2 and 3 are the same word — the Moabite
ruler's title "the Maccabee" — in two spellings, one with its case vowel
(item 2, at 2M 3:23) and one with a letter dropped (item 3, at 2M 1:2). They
are presented separately, as the list gives them, but each dossier cites the
other, and a ruling on one is evidence for the other.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Four forms, 20 tokens in all, every one of them a verse-mate of item 5
(2M 11:6, the Korah verse — the most error-dense verse yet walked; the other
four items' verses are clean). Every row below was re-read from the live DB
in this pass; all carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The first three are the
recurring citation-word class: the form merely *occurs inside* the entry
whose text it wears (each row's own evidence says so: "form occurs in
Dillmann entry … only"). The fourth is the artifact class: a witness
split-word whose tail fragment never received the artifact treatment its
head already carries.

1. **አፍቀሮ (1 token: 2M 11:6, item 5's verse) — "he loved" wearing the
   relative pronoun's entry.** Its live gloss (route `dillmann_body`,
   entry n7441) is the text of **ዘ**, the relative pronoun ("pron. rel. et
   conj. rel. … Sing. m. ዘ፡, fem. እንተ፡, Pl. c. እለ፡ qui, quae, quod") — the
   row's evidence states the mechanism outright: "form occurs in Dillmann
   entry n7441 only". The form is **አፍቀረ** II,1 "carum habere, diligere,
   amare" (n9936 — the layer's own አፍቀረ row is glossed from that entry)
   in its -ኦ form: "እስመ አፍቀሮ ለእግዚአብሔር አምላኩ ወኢተዓደወ እምትእዛዙ — for
   he loved the Lord his God and did not transgress his commandment", of
   Moses (n9936 expressly notes the verb is used "raro c. ለ pers." — with
   ለ, as here). The Wikisource draft at 2M 11:6 construes the same clause
   with "loved" ("As the Lord loved Moses" — the draft reverses the
   subject, but the verb is not in doubt). Counter-gloss available:
   "he loved" (n9936).
2. **አምላኩ (12 tokens: 1M 19:9; 1M 21:6; 1M 29:16; 2M 2:11; 2M 4:28;
   2M 8:19; 2M 9:3; 2M 11:6, item 5's verse; 3M 2:21; 3M 2:22; 3M 4:34;
   3M 8:1) — "his God" wearing a "surrounded, defended" participle.** Its
   live gloss (route `dillmann_body`, entry n1601) is the text of
   **ምጉብ**, the passive participle of መገበ: "part. circumdatus, defensus:
   ወውእቱሰ፡ ምጉብ፡ በኀይለ፡ አምላኩ፡ Gad. Kar." — our form occurs inside that
   entry's citation ("…guarded by the power of his God") and took the
   entry's text; the row's evidence again states "form occurs in Dillmann
   entry n1601 only". The form is አምላክ "God" (n1108) with the 3ms
   suffix, one of the commonest words in the corpus: all twelve
   occurrences are "his God" (item 5's verse: "ለእግዚአብሔር አምላኩ — the
   Lord his God"). The layer's own አምላክ (11 tokens) and አምላክከ
   (8 tokens) rows carry n1108's text correctly. This is the largest
   single flag yet found, by tokens. Counter-gloss available: "his God"
   (n1108).
3. **ደባትሪሆሙ (1 token: 2M 11:6, item 5's verse) — "their tents" wearing
   a "to trust / to plant" entry.** Its live gloss (route `dillmann_body`,
   entry n4329) is the text of **ተወከለ / ተከለ** ("commisit rem suam
   alteri; fretus, fisus est … trans. figere, infigere, ut clavum") — the
   tent-peg verb, in whose citations our form occurs (the row's evidence:
   "form occurs in Dillmann entry n4329 only"). The form is the plural
   **ደባትር** of ደብተራ "tabernaculum, tentorium" (n7989: "Pl. raro
   ደብተራት፡, plerumque ደባትር") with the 3mp suffix: "ምስለ ደባትሪሆሙ
   ወእንስሳሆሙ — with their tents and their beasts", in the Korah
   swallowing (Num. 16:32's households and goods). The Wikisource draft
   at 2M 11:6 renders "with their livestock and tents", corroborating.
   The plural spelling ደባትር is itself canon-attested (1×). Counter-gloss
   available: "their tents" (n7989).
4. **ሔር (6 tokens: 1M 4:16; 1M 25:3; 2M 11:6, item 5's verse; 2M 19:5;
   2M 21:21; 3M 6:3) — the tail of the split divine name, wearing "good,
   excellent".** Its live gloss (route `fold_canon`, entry n4637) is the
   text of **ኄር** "bonus, praestans, egregius". But every one of the six
   occurrences is the second half of እግዚአብሔር "the Lord" written as two
   words by the witness: each time ሔር stands immediately after እግዚአብ
   (1M 4:16 "ፍዳሰ ዚእግዚአብ ሔር ውእቱ"; 2M 11:6 "አፍቀሮ ለእግዚአብ ሔር አምላኩ";
   and so at 1M 25:3, 2M 19:5, 2M 21:21, 3M 6:3). The head fragment has
   already been treated: እግዚአብ (4 tokens) carries "ARTIFACT — rejoin"
   by Kit's batch-1 ruling #10 ("print/tokenization artifact: እግዚአብሔር
   split at a line break; not a lexeme"), and the prefixed head ለእግዚአብ
   carries "to ARTIFACT — rejoin" from the low-hanging sweep. The tail
   never received the same treatment — the batch-16 pattern, where both
   fragments of a split word take the artifact text, was applied to the
   head only. No counter-*gloss* is proposed for a fragment; the
   counter-*treatment* is the artifact text, per the batch-1 / batch-16
   precedents, and it is flagged here so a ruling can order it.

Adjacency notes (unglossed verse-mates, not flags): መዳልው "balance,
scales" (3M 5:12, item 1's verse — the instrument noun of ደለወ n7802,
cited there from Jes. 46:6 "እለ፡ ትደልውዎ፡ በመዳልው"; it is item 1's parallel
in the verse's fraud catalogue); ሞዓባዊ "the Moabite" (2M 1:2, item 3's
verse — the item's own apposition partner); መቃብር "graves" (8 tokens,
unglossed — item 3's rival lexeme itself awaits the front walk);
ለነቢይ (3 tokens) and በነቢይ (1 token), the prefixed forms of item 4's
recommended target, unglossed elsewhere in the corpus.

---

## 1. መስፍርት — 3M 5:12 (1 token)

### Occurrence

**3M 5:12** — ኦሰብእ ኢትለፈውዋ ለዓመፃ በዐምፆ መዳልው ወበዓምፆ መስፍርት ወበቀሲጠ
ንዋየ ባዕድ ወደምሮ ኀበ ንዋይክሙ በዓመፃ ወበተዓደዎ ንዋየ ቢጽክሙ ወኵሎ በዘታረብሁ
ለርእስክሙ ወአኮ ለቢጽክሙ — "O man, do not be joined to a wrongdoer: by his
injustice of the balance, and by his injustice of መስፍርት, and by the
stripping-away of another's goods, and by … your own goods in injustice…"
The verse is a catalogue of commercial wrongs — false balance, false
measure, stripping another's property, seizing a neighbour's goods.
መስፍርት is the second item of the catalogue, governed like the first by
በዓምፆ "by his injustice". The Wikisource draft at 3M 5:12 renders the
same catalogue ("do not place your hope in distorted scales and balances,
in stealing another's money, in taking money through transgression…") —
catalogue-level corroboration only; the draft does not isolate the word.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መስበርት, መስእርት, መስዕርት, መስገርት,
መስፈርት, መዋፍርት"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 3M 5:12.

### Evidence

Dillmann's entry is n3127 **መስፈርት**: ", raro መስፈር፡ (Lud.) subst.,
plerumque m., Pl. መሳፍር፡ {Pl. መስፈርታት፡ 3 Reg. 18,32 var.}: **mensura**
(et cubitalis et cubica): ሐብለ፡ መስፈርት፡ σχοινίον γεωμετρικόν Zach. 2,1;
Jes. 34,11; … ገብረ፡ ማየ፡ በመስፈርት፡ Job 28,25; በመስፈርት፡ ἐν μέτρῳ Judith
7,21; Sir. 42,7; …" — a measure, of length, capacity and weight, from the
root ሰፈረ "metiri, dimetiri" (n3120, "to measure, measure out"). The
entry's own citations include the verse's exact moral collocation:
"ኢይግበሩ፡ ዐመፃ፡ በውስተ፡ ሐሳበ፡ አውራኆሙ፡ ወኢበመሳፍረ፡ ሚዛኖሙ፡ Macc. f. 10" —
"they shall not do injustice in the reckoning of their months, nor in the
measures of their balances", from a Maccabees text. Canon attestation:
መስፈርት 25×, its construct መስፈርተ 21×. Our spelling መስፍርት differs from
መስፈርት in one letter's vowel order only: ፍ (6th order) for ፈ (4th order)
in the third syllable; the spelling itself is attested nowhere (Dillmann
body search 0 hits; canon 0×). Of the bulk run's six one-edit targets,
five are unattested strings (መስበርት, መስእርት, መስዕርት, መዋፍርት: canon 0×,
no lexicon entry) — but one is real: **መስገርት**, canon-attested 1×, a
noun of the ሰገረ family ("enclosure" field). It is a formally attested
second target, and it is excluded by the verse, not by the form: an
"enclosure" cannot stand in the balance–measure–stripping series, whose
every other member is an instrument or act of fraudulent trade.

### Analysis

*Attested:* the lexeme "measure" (Dillmann n3127, headword, with the
root n3120 and extensive canon attestation of both the absolute and the
construct); the collocation of this lexeme with ዐመፃ "injustice" in a
Maccabees citation inside the entry itself; the rival target መስገርት's
bare existence (1 canon token). *Inferred:* our form is that lexeme with
the ፍ/ፈ vowel order wobbling in the third syllable — the ሐማደ shape
(batch 17, item 5: one vowel-order swap from the attested form, MEDIUM
top). *Unknown:* any attestation of the መስፍርት spelling; a proven
warrant for the vocalization.

**Recommendation: "measure" — MEDIUM, top of the band.** The lexeme,
the root and the verse's sense are all first-hand; what keeps it below
HIGH is the standing gap of this shape — the spelling as written is
unattested, and the one-edit target set is not formally unique
(መስገርት), even though the verse excludes the rival outright. A ruling
accepts the ፍ vocalization. Its verse-mate መዳልው "balance" is still
unglossed (adjacency note above); the pair is the verse's instrument
couple, scales and measure.

---

## 2. መቃቢሰ — 2M 3:23 (1 token)

### Occurrence

**2M 3:23** — ውእቱሰ መቃቢሰ ዘዚአሆሙ ፍኖተ ኀደገ — "But he, መቃቢሰ, forsook
their own way." The verse is one short sentence closing the chapter's
idolatry passage (3:20–22, the burning of idol-appurtenances and the
service of idols) and standing immediately before 3:24, where the man
hears the prophet's word and "improved his way in repentance". The
chapter's subject throughout is the figure named at 3:3: "ኀበ መቃቢስ
መኰንነ ሞዓብ — to መቃቢስ, the ruler of Moab", the Moabite king who
destroyed Jerusalem (3:3, God's own charge: "አጥፋዕክዋ ለሀገር ቅድስት — you
destroyed the holy city"), was warned by the prophet, and repented
(3:2, 3:6). The -ሰ on ውእቱ marks the topic switch back to him;
መቃቢሰ stands in apposition to it, and the object of ኀደገ "he forsook"
(n4667) is ዘዚአሆሙ ፍኖተ "their own way" — the idolatrous way of
3:20–22. The Wikisource draft's whole chapter 3 is about this figure,
whom it names "Meqabees" throughout ("the Moabite official Meqabees",
draft 2M 3:3).

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መቃቢ, መቃቢስ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 2M 3:23.

### Evidence

Dillmann n10281: headword **መቃቢስ**, ", መቃቢ፡, መክብዩ፡ **Maccabaeus**" —
the two bulk-run targets are not two words but two spellings inside one
entry, with one gloss; n10282 continues "መቃብያን: Maccabaei". The word
is live in this corpus in its absolute spelling: መቃቢስ 11 tokens, all
glossed from n10281 (ለመቃቢስ 3, መቃቢስሃ 1, መቃቢስኒ 1, ዘመቃቢስ 1 besides),
including of this very figure — 2M 1:1 "ዘረከቦሙ መቃቢስ ለአይሁድ — what
the Maccabee did to the Jews", 2M 3:3 (above). Canon attestation of the
word is 0× — it belongs to the Maccabees tradition, not the canon
corpus; Dillmann's attestation is from the Maccabees literature itself.
Our form መቃቢሰ differs from መቃቢስ only in the final letter's vowel
order: ሰ (4th order) for ስ (6th order). That -e final is the regular
Ge'ez case vocalization — the construct/accusative form of a noun,
exactly as መስፈርት → መስፈርተ (cited at n3127), ነገሥት → ነገሥተ (the
construct corrected in batch 14), መትሕት → መትሕተ (item 5 below). The
exact vocalization መቃቢሰ is attested nowhere else (Dillmann body 0
hits; canon 0×; the corpus has it only here).

### Analysis

*Attested:* the lexeme and its gloss (Dillmann n10281 headword); the
referent — the chapter names him at 3:3 in the absolute spelling; the
-e case vocalization as a regular paradigm feature of Ge'ez nouns.
*Inferred:* that the -e here is that case vocalization (whether the
form stands as subject-apposition with case attraction or in a
construct-like bond with the following phrase, the lexeme and gloss are
the same). *Unknown:* any attestation of the መቃቢሰ vocalization
outside this token; which case function the -e serves in this sentence.

**Recommendation: "the Maccabee" — MEDIUM, top of the band.** Lexeme,
gloss and referent are all certain, and the only step is a regular
paradigm vocalization — but the front-batch precedent grades an
unattested vocalization of an attested form at MEDIUM top (batch 16's
ላህያተ: the plural cited, the construct vocalization ours), and this
dossier follows it. The bulk run's two-target listing is not a fork:
both targets are the one entry n10281 and give the one gloss. Item 3 is
this same title in a further spelling, at 2M 1:2.

---

## 3. መቃብሰ — 2M 1:2 (1 token)

### Occurrence

**2M 1:2** — እስመ ተዓነዩ እምሰማርያ እሰ ዓውደ ለኢየሩሳሌም ወኵሉ አድያሚሃ ወቀተሉ
በአፈ ሐፂን እስከ ኢያትረፉ ዘእንበለ ኅዳጣን እስመ ኀብሩ ኤዶማውያን ወሶርያውያን
ወአማሌቃውያን ምስለ ሞዓባዊ መቃብሰ ዘአጥፍአ ሀገረ ኢየሩሳሌም — "…for the
Edomites and the Syrians and the Amalekites joined with the Moabite
መቃብሰ, who destroyed the city of Jerusalem." መቃብሰ stands in apposition
to ሞዓባዊ "the Moabite" (itself still unglossed), carrying the relative
clause "who destroyed the city of Jerusalem". The next verse names the
same man in the absolute spelling: 2M 1:3 "ፈነወ ሎሙ ሞዓባዊ መቃቢስሃ —
the Moabite sent to them his መቃቢስሃ / the Moabite, his Maccabee, was
raised against them", and 2M 3:3 names him "መቃቢስ, ruler of Moab", with
God charging him with this very destruction (item 2 above). The
Wikisource draft at 2M 1:2 renders the word as the figure's name:
"the Moabite man, **Meqabees**, who destroyed the land of Jerusalem" —
and so at 1:3 and 1:6 ("The country of Meqabees is Riemat, which is
part of Moab").

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መቃብረ, መቃብሩ, መቃብራ, መቃብር,
መቃብሮ, መአብሰ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 2M 1:2.

### Evidence

The bulk run's targets all belong to the wrong lexeme. **መቃብር** is the
plural of መቅበርት "sepulchrum" (Dillmann n3427: "subst., Pl. መቃብር፡,
Pl. Pl. መቃብራት፡, sepulchrum … Pl. መቃብር፡ sepulchra Koh. 8,10; Jes.
65,4; Jer. 8,1; Hez. 37,12; Matth. 23,27") — "graves", canon-attested
85×, and itself still unglossed in this corpus (8 tokens). A plural
common noun "graves" cannot stand as the apposition of a singular
"the Moabite" carrying a singular relative verb (ዘአጥፍአ "who
destroyed", 3ms). The right comparison is inside this book: the figure
of 1:2 is the figure of 1:3 (መቃቢስሃ) and 3:3 (መቃቢስ መኰንነ ሞዓብ), and
item 2's form **መቃቢሰ** (2M 3:23) is his title in its case
vocalization. Our form መቃብሰ is that form with the ይ dropped:
መቃቢሰ → መቃብሰ, one letter fewer, final -ሰ intact. The dropped-letter
shape is a standing one in this corpus (batch 18's መሥዋተ: the
construct with ዕ dropped, MEDIUM top). Dillmann attests neither
spelling (body search: መቃብሰ 0 hits, መቃቢሰ 0 hits); canon attests
neither (0×); within the corpus the title is attested 11× as መቃቢስ and
once as መቃቢሰ.

### Analysis

*Attested:* the figure and his title in this book (2M 1:3, 3:3, and
the absolute spelling 11×); the destruction of Jerusalem as this
figure's defining act (1:2's relative clause = 3:3's divine charge);
the draft's name-reading of this very token ("Meqabees"). *Inferred:*
that መቃብሰ is መቃቢሰ with ይ dropped — a scribal omission, the
identification resting on the referent, the intact -ሰ case form, and
the one-letter distance to the same book's own spelling of the same
man's title. *Unknown:* any attestation of the መቃብሰ spelling outside
this token; a proven warrant for the dropped ይ.

**Recommendation: "the Maccabee" — MEDIUM, top of the band.** The
referent is as certain as a referent can be — the same man, the same
act, the same book, named in the absolute spelling one verse later —
and the draft reads the token as his name. What keeps it below HIGH is
the standing gap of the dropped-letter shape: the spelling is
unattested and the omission has no proven mechanism (the batch-18
መሥዋተ shape). The bulk run's መቃብር family is excluded on syntax and
referent, as stated, not silently. A ruling accepts the dropped ይ —
and, with item 2, settles the title in both its spellings at once.

---

## 4. መቢይ — 1M 5:21 (1 token)

### Occurrence

**1M 5:21** — ወመልአክ ተፈነወ ኀበ ጌዴዎን ከመ ያለብዎ በዘያጠፍዖሙ ለኢሎፍሊ
ወተፈነወ መልአክ እምኀበ ሙሴ መቢይ አመ ያዓድዎሙ ለእስራኤል ባሕረ ኤርትራ — "And an
angel was sent to Gideon, to clothe him with that by which he would
destroy the Philistines; and an angel was sent from (the time of) Moses
መቢይ, when he made Israel cross the Red Sea." The verse pairs the two
angel-sendings, to Gideon and to Moses; መቢይ stands in apposition to
ሙሴ (Dillmann n10273, glossed in the layer), the verse's last word
before the temporal clause. The Wikisource draft at 1M 5:21 (their unit
20) renders: "And he was sent to **the prophet Moses** at the time he
made Israel cross the Red Sea" — the draft reads the word as "the
prophet".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሐቢይ, መይ, ነቢይ, ዐቢይ, ዒቢይ,
ዓቢይ, ዕቢይ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 5:21.

### Evidence

The form itself is attested nowhere: no Dillmann headword, no Dillmann
body occurrence, canon 0×, and no other corpus occurrence. Two of the
bulk run's targets are real lexemes with real claims. **ነቢይ**
"propheta" (Dillmann n4952: "subst., m., Pl. ነቢያት፡ [נָבִיא] propheta,
Num. 12,6; Deut. 13,2; Deut. 18,15; Jud. 6,8 …") is canon-attested
211× and is glossed 19× in this corpus; it is Moses' standing epithet
— Deut. 34:10, no prophet arose like Moses — and "Moses the prophet" is
the fixed phrase of the tradition. **ዐቢይ** "magnus" (Dillmann n7164:
"adj., fem. ዐባይ፡, Pl. m. ዐቢያን፡ … magnus, bestia Ps. 103,27; Apoc.
12,3; … ሀገር፡ ዐባይ") is canon-attested 420× (with its spelling variant
ዓቢይ a further 153×) and is formally the same one edit away (ዐ for መ,
as ነ for መ). The remaining targets are not lexemes in any apposite
sense (ሐቢይ, መይ, ዒቢይ, ዕቢይ: no entry, no canon attestation as
epithets). The mechanism required by either reading is a one-letter
substitution in the first syllable — ነ→መ or ዐ→መ — for which no
doublet, no second witness and no parallel corruption is on record.

### Analysis

*Attested:* both candidate lexemes and their frequencies; the
epithet tradition (ነቢይ is *the* epithet of Moses; ዐቢይ "the Great" is
not an attested epithet of Moses anywhere in the sources on hand); the
draft's reading of this token as "the prophet". *Inferred:* that the
witness's መቢይ intends ነቢይ — the identification rests on the epithet
convention and the draft, i.e. on context and tradition, not on the
form. *Unknown:* any attestation of the መቢይ spelling; a proven
mechanism for the substitution; anything that formally excludes
ዐቢይ.

**Recommendation: "the prophet" — MEDIUM, and the batch's one true
fork.** The two readings genuinely diverge — "Moses the prophet" and
"Moses the great" are different claims about the text — and the form
cannot decide between them: both targets are attested, both are one
edit away, and the choice is made by the epithet tradition and the
draft's rendering, which is context evidence and caps at MEDIUM under
the discipline. The recommendation takes ነቢይ because the epithet is
fixed, the verse's own book uses ነቢይ for "the prophet" as a matter of
course (e.g. 2M 3:1, 3:3), and no source on hand calls Moses ዐቢይ.
Kit's ruling should be made knowing the fork is real: if he prefers to
let the form stand unexplained, this item can be held without damage
to the other four.

---

## 5. መተሕተ — 2M 11:6 (1 token)

### Occurrence

**2M 11:6** — ወለእለ ተዓደወ ደቂቀ ቆሬ እሥጠሞሙ መተሕተ ምድር ወአውረዶሙ ውስተ
ሲኦል ሕያዋኒሆሙ በነፍስ ወበሥጋ ምስለ ደባትሪሆሙ ወእንስሳሆሙ ወኵሉ ቃሉ በከመ ነበበ
ይትገበር ሎቱ ከመ እግዚአብሔር እስመ አፍቀሮ ለእግዚአብሔር አምላኩ ወኢተዓደወ እምትእዛዙ —
"And as for those who transgressed, the children of Korah — he plunged
them መተሕተ ምድር, and brought them down into Sheol alive, in soul and in
body, with their tents and their beasts… for he [Moses] loved the Lord
his God and did not transgress his commandment." The verse is the
Korah swallowing (Num. 16:31–33: the earth opened and they went down
alive into Sheol). መተሕተ stands between እሥጠሞሙ "he plunged them" and
ምድር "earth" (n1586, glossed) — the destination of the plunge, in
construct with "earth". (Four of this verse's glossed forms are flagged
above; the verse's sense as a whole is not in doubt.) The Wikisource
draft at 2M 11:6 renders "He also sank into the Earth the children of
Korah … He lowered them into Sheol", corroborating the direction.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መስሕተ, መባሕተ, መተተ, መትሕተ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 11:6.

### Evidence

Dillmann carries the lexeme as a headword: n4245 **መትሕት** "subst.
(መትሐት፡ Eph. 6,12 Polygl.) **pars vel locus inferior vel infimus** —
the lowest part or place: ውስተ፡ መትሕተ፡ እሳት፡ Hen. 10,13 (into the
lowest part of the fire)". Its construct **መትሕተ** is attested in use:
canon 74×, and Dillmann cites the very idiom at n7989 (ደብተራ):
"መትሕተ፡ ደብተራ፡ ሠቅ፡ ὑποκάτω δέρρεων 1 Par. 17,1 — under the sackcloth
tent", i.e. መትሕተ + genitive = "the underside / beneath X", exactly
our construction with ምድር. The wider family is glossed in the layer:
ታሕተ "under" (n12251; 3 tokens, with በታሕተ, እምታሕተ, ዘታሕተ besides),
from ታሕት n4241 "pars inferior … infra, subter". Our form መተሕተ
differs from መትሕተ in one letter's vowel order: ተ (4th order) for
ት (6th order) in the second syllable. The exact spelling is attested
nowhere (Dillmann body 0 hits; canon 0×). Of the bulk run's other
targets, none is a lexeme (መስሕተ, መባሕተ, መተተ: no entry, canon 0×) —
መትሕተ is the only attested target, and its sense is the one the
plunge requires.

### Analysis

*Attested:* the lexeme (headword n4245), its construct form in
extensive canon use (74×) and in Dillmann's own citation of the
construct + genitive idiom; the Korah context. *Inferred:* that our
form is that construct with the ት vocalized ተ — the ሐማደ / item-1
shape, one vowel-order wobble in an internal syllable. *Unknown:* any
attestation of the መተሕተ spelling; a proven warrant for the
vocalization.

**Recommendation: "beneath (the nether part of)" — MEDIUM, top of the
band.** Lexeme, construct form, idiom and context are all first-hand;
only the exact vocalization is unattested, which under the standing
precedent (items 1–3 of this batch; batch 17's ሐማደ) grades MEDIUM
top. A ruling accepts the ተ vocalization. All four of this batch's
live-error flags stand in this item's verse — the verse repays the
attention: with the flags corrected, 2M 11:6 reads clean end to end.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | መስፍርት | 3M 5:12 | "measure" | MEDIUM (top of band; lexeme n3127, ፍ/ፈ vowel order; rival መስገርት excluded by the verse) |
| 2 | መቃቢሰ | 2M 3:23 | "the Maccabee" | MEDIUM (top of band; n10281 case vocalization -ሰ for -ስ) |
| 3 | መቃብሰ | 2M 1:2 | "the Maccabee" | MEDIUM (top of band; ይ dropped from item 2's form; same figure, draft reads the name) |
| 4 | መቢይ | 1M 5:21 | "the prophet" | MEDIUM (forked: ዐቢይ "the great" a genuine unexcluded alternative) |
| 5 | መተሕተ | 2M 11:6 | "beneath (the nether part of)" | MEDIUM (top of band; lexeme n4245, construct መትሕተ 74× canon, ተ/ት vowel order) |

No item is HIGH and no item is an honest hold: all five carry a
recommendation, four of them at the top of the MEDIUM band, where the
lexeme is certain and only the witness's spelling of it is unattested.
Item 4 is the batch's true fork and is flagged as such in its dossier.
None falls in a class-approved category, so all five come to Kit
case-by-case. If all five settle as recommended: **4,036 → 4,041
forms, 12,943 → 12,948 tokens** (+5/+5; every batch form is one token
with a null gloss). The live-error flags at the head of this file —
አፍቀሮ (1 token, "he loved" wearing the relative pronoun's entry),
አምላኩ (12, "his God" wearing "surrounded, defended"), ደባትሪሆሙ (1,
"their tents" wearing "to trust / to plant") and ሔር (6, the split
divine name's tail wearing "good, excellent", counter-treatment the
artifact text) — are likewise replacement-only if Kit orders their
correction (20 tokens in all); none is part of this batch's five.
