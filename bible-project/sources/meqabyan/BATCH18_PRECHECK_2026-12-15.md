# Batch 18 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 17, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 18 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order, skipping every form already
glossed in the live layer (verified read-only against `bible_v2.db`,
`mode=ro` — this settled check is authoritative after the 2026-12-15
low-hanging sweep settled 482 forms), every form presented in batches 6–17,
and the standing holds ለሌ (ruled by Kit 2026-12-15 to stay unresolved until
a manuscript spelling surfaces — not re-offered), ለሌሎሙ, ለታልየ and ሉብኦ.
ሰበዎተ remains an open question (glossed, flagged in batch 17), not a front
item. The walk passes **55 settled, presented or held forms** (51 already
glossed — batch 17's five among them, now applied — and the 4 holds) and
lands on: ሐዐ, ሒር, መመሐዛኒሃ, መሥዋተ, መራራን — all one-token forms, all
currently null-gloss with route `unresolved` in the layer. Live glossed
totals verified before the walk: **4,025 forms / 12,932 tokens**, matching
the post-batch-17 / post-sweep / post-class-treatment record (null-gloss
residue 5,251 forms / 9,362 tokens of 9,276 forms / 22,294 tokens in all).

Class-approval check (Kit, 2026-12-15): none of the five falls squarely in
a blanket-approved class. None is a regular uncited construct of an attested
stem as written (item 4 is a construct spelling with a letter missing, item
5 a plural built on the feminine stem), and none is a recorded-target chain
link. All five stay case-by-case for ruling, at the grades stated.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited; DillmannData-derived evidence carries its CC BY-SA-NC 4.0 term; the
Leslau-derived rows appended to that table are cited by their entry number
and verified by English gloss + root context, never by OCR'd fidel); the
corpus itself (`bible_v2.db`: `meqabyan_words` + `verses` + `meqabyan_gloss`,
read-only); the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness
transcriptions, no apparatus). The Wikisource community translation covers
1 Meqabyan only through Ge'ez ch. 7, so it does not reach items 1, 3 or 4,
and no phrase-matched rendering was used for items 2 or 5.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

This batch carries the batch-13/14/16/17 flag class in every verse. Every
row below was re-read from the live DB in this pass; all carry non-null
glosses, so any correction Kit orders **replaces** an existing gloss and
changes no totals. Repair is a ruling-batch matter, not part of this
pre-check. Nine forms, 52 tokens in all.

1. **ሕፃናት (2 tokens: 1M 18:9, item 1's verse; 2M 10:22) — "children"
   wearing a "rag" entry.** Its live gloss (route `segmentation`, target
   ሕፃናተ, entry n9696) is the text of **ፀርቅ** "panniculus, pars vestis
   lacerae" (a rag, a torn piece of cloth). The form is the regular plural
   of ሕፃን "infans, parvulus" (n1012: "Pl. ሕፃናት"), and both occurrences
   are children: item 1's "እለ ይመውቱ እንዘ ሕፃናት እሙንቱ — those who die
   while they are children". The segmentation attached the wrong entry's
   text to a sound parse.
2. **ሰማያት (17 tokens, incl. 3M 9:21, item 2's verse) — "heavens"
   wearing a "bend down" entry.** Its live gloss (route `segmentation`,
   target ሰማያተ, entry n9386) is the text of **አጽነነ** "inclinare
   deorsum, demittere" (to bend down, lower) — an entry that cites ሰማይ
   inside its examples ("መኑ አጽነኖ ለሰማይ — who bent the heaven down",
   Job 38:37) and was evidently picked up from that body hit. The form is
   the plural of ሰማይ "coelum" (n2564: "Pl. ሰማያት"; the entry itself
   cites "መንግሥተ ሰማያት — kingdom of heaven", item 2's exact phrase).
   All 17 occurrences are "heavens".
3. **The መሥዋዕተ family (13 tokens) — "sacrifice" wearing an "evening"
   entry.** መሥዋዕተ (7 tokens, route `fold_canon`, target መስዋዕተ) and
   ወመሥዋዕተ (6 tokens, route `segmentation` onto መሥዋዕተ) both carry
   entry n2596, **ሰርክ** "vespera, tempus vespertinum" (evening) — picked
   up through the ሥ→ስ fold from the phrase መስዋዕተ ሰርክ "evening
   sacrifice" (Ps. 140:3) cited inside that entry. But መሥዋዕተ is the
   construct of መሥዋዕት "sacrificium" (n1912, whose citations include
   መሥዋዕተ ስብሐት, መሥዋዕተ አኰቴት, መሥዋዕተ ሰላም), and every one of the
   13 corpus occurrences is a sacrifice, none an evening: "እምይእቲ
   መሥዋዕተ ርኩሰት — from that unclean sacrifice" (1M 1:8), "ወሦዓ
   መሥዋዕተ — and he offered a sacrifice" (2M 10:6), "መሥዋዕተ ቍርባን"
   (1M 36:14), the offering lists of 2M 4:17 and 11:15. The absolute
   form መሥዋዕት (6 tokens) is correctly glossed from n1912. This is
   item 4's target lexeme — the dossier below points at a family whose
   construct rows are themselves misglossed.
4. **Item 4's verse (1M 29:3) carries four more, 16 tokens in all:**
   - **በትዕቢቱ (5 tokens)** — "in his pride" wearing **መንጸፍ**
     "stratum, lectus" (a bed, couch; n5300, route `segmentation`,
     target ትዕቢቱ). The noun is ትዕቢት "superbia, insolentia" (n7165);
     the verse reads "እስመ በትዕቢቱ ዓበየ — for in his pride he was
     great", of Pharaoh.
   - **እምቤተ (4 tokens)** — "from the house of" wearing the homograph
     verb **ቤተ** "pernoctare, noctem transigere" (to spend the night;
     n4112, route `segmentation`, target ቤተ). The form is እም + ቤተ, the
     construct of ቤት "house": item 4's "እምቤተ ቅንየት ዘፈርዖን — from the
     house of bondage of Pharaoh". The ሐመደ shape: a noun's construct
     wearing a same-spelling verb's entry.
   - **ሕዝቦ (6 tokens)** — "his people" wearing **ቅድስና**
     "sanctimonia, sanctitas" (holiness; n3637, route `dillmann_body`,
     picked up from the citation "ሴት ሕዝቦ በጽድቅ… ወበቅድስና" inside
     that entry). The noun is ሕዝብ "populus, natio" (n911); item 4's
     "ያውፅዑ ሕዝቦ — that they bring out his people" cannot be read as
     holiness, and neither can the other five occurrences.
   - **ፈንዎቶሙ (1 token, this verse only)** — carrying the text of
     **ጸልአ** "odisse" (to hate; n9154, route `dillmann_body`). The
     verse needs Pharaoh refusing to release the people ("ዓበየ
     ፈንዎቶሙ ለሕዝብ ከመ ኢይትቀነዩ — he was too great in his pride to
     let the people go, that they might not be enslaved…"); "he hated
     them" does not construe with ለሕዝብ and the ከመ clause. Flagged as
     a question in the ሰበዎተ posture: the live entry cannot stand, and
     no counter-gloss is asserted here beyond the sense the syntax
     requires.
5. **በምግባሮሙ (4 tokens, incl. 2M 18:5, item 5's verse) — "in their
   deeds" wearing a "turn" entry.** Its live gloss (route
   `dillmann_body`, entry n1575) is the text of **ተመይጠ** "se vertere,
   verti" (to turn oneself). The noun is ምግባር "actio, facta vel opera"
   (n8435, which cites "ኵሉ ምግባሮሙ ርኵስ — all their deeds are
   unclean"); item 5's "ወጐጻጕጻን በምግባሮሙ — and crooked in their
   deeds" is the same construction.

---

## 1. ሐዐ — 1M 18:9 (1 token)

### Occurrence

**1M 18:9** — ወበእንተ ዝኪ ሐፀ መዋዕሊነ ወዓዲ ቦሙ እለ ይመውቱ እንዘ ሕፃናት
እሙንቱ እስመ **ሐዐ መዋዕሊነ** እምቀደምት አበዊነ በእንተ አበሳነ ወኃጢአትነ
"And because of this our days were shortened, and there are also those
who die while they are children, because **our days were shortened**
[ሐዐ] compared with our former fathers, because of our transgression
and our sin." The shortened-lifespan argument of 1M 18: v. 7, man's days
cut down after the angels' fall with Cain's daughters; v. 10, the
fathers' days long because they kept the commandment. The TEI (LIT1819,
ch. 18, l. 9) writes ሐዐ whole, in the same line that writes ሐፀ whole
earlier in the verse — the two spellings stand side by side in the
witness itself.

### Bulk-run record

Candidate: a 55-member one-edit target list (ሐ, ሐሊ, ሐላ, … ሐፀ, ሐፄ,
ሐፅ, … ጦዐ). Missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution."

### Evidence

- **The same verse contains the doublet.** The verse's first clause is
  ሐፀ መዋዕሊነ "our days were shortened"; its last clause repeats the
  phrase as ሐዐ መዋዕሊነ, with the same following noun, the same subject,
  and a comparative tail (እምቀደምት አበዊነ, "than our former fathers").
  The phrase recurs twice more in the chapter with the ሐፀ spelling:
  18:5 "ሐፀ መዋዕል እምሰብእ" and 19:10 "ሐፀ መዋዕሊነ እመዋዕለ አበዊነ —
  our days were shortened from the days of our fathers", the exact
  construction of our clause. ሐፀ occurs 4× in the corpus, always in
  this phrase; ሐዐ occurs only here.
- **The lexeme is Dillmann n997, ሐጸጸ** (also ሐጸ, "etiam per ፀ" —
  also spelled with ፀ, i.e. ሐፀ): "minui, imminui, deficere,
  decrescere" (to be diminished, decrease, be less), cited of water
  subsiding (Gen. 8:3, 8:5), of the moon waning, and comparatively,
  "minorem, inferiorem esse". The Leslau-derived row n13156 gives the
  same root as "shorten". ሐጸ is attested standalone 9× in Dillmann's
  entry bodies; ሐዐ and ሐፀ occur in no entry body and have no headword
  — the ፀ spelling is warranted by n997's own "etiam per ፀ", the ዐ
  spelling by nothing but this verse's doublet.
- No competing parse exists: ሐዐ admits no other stem or segmentation
  in Dillmann or the corpus, and the clause requires the same verb as
  the verse's first clause — the argument is one claim stated twice,
  once as fact and once with its cause (በእንተ አበሳነ ወኃጢአትነ).

### Analysis

*Attested:* the lexeme ሐጸጸ/ሐጸ "be diminished, shortened" (n997, with
the ፀ spelling expressly noted); the phrase ሐፀ መዋዕሊነ in this verse
and at 19:10. *Inferred:* ሐዐ is that verb with ዐ written for ፀ.
*Unknown:* any attestation of the ሐዐ spelling outside this token.

**Recommendation: "were shortened (diminished)" — HIGH**, on the
same-verse spelling doublet: ሐፀ መዋዕሊነ and ሐዐ መዋዕሊነ stand in one
verse with one subject and one sense, and the lexeme behind the doublet
is first-hand attested. The residual is the unattested ዐ-for-ፀ
spelling, disclosed. Adjacency omissions: the doublet form ሐፀ itself
(4 tokens) and መዋዕሊነ (3) are still unglossed; the verse-mate
ሕፃናት's wrong live gloss is flag 1.

---

## 2. ሒር — 3M 9:21 (1 token) — ARTIFACT

### Occurrence

**3M 9:21** — እስመ መንግሥተ ሰማያት ወምድር ሎቱ ለባሕቲቱ ወክሂል ወነጊሥ ሎቱ
**ወም ሒር** ወምሒክ ሎቱ ለባሕቲቱ
"For the kingdom of heaven and earth is his alone, and might and
kingship are his, and **mercy** [ወም ሒር] and clemency are his alone."
The closing doxology of 3M 9's exhortation (v. 22: "for he makes rich
and makes poor, humbles and honours"). The TEI (LIT5839, ch. 9, l. 21)
shows the split is in the witness itself: ሎቱ፡ ወም፡ ሒር፡ ወምሒክ — the
scribe wrote the word-divider between ወም and ሒር.

### Bulk-run record

Candidate: a 72-member one-edit target list (ሀር, ሆር, ሐር, … ምሒር, …
ፌር). Missing: "no UNIQUE one-edit target (Route F requires uniqueness);
no segmentation or root resolution." The bulk run had no artifact route
for this shape; the split-word analysis is this dossier's.

### Evidence

- **Neither fragment is a word.** ሒር: no Dillmann headword, zero
  standalone occurrences in the entry bodies, this single corpus
  token. ወም: no headword; its gloss row is a null `segmentation`
  (target ወመ), and its only other corpus occurrence (1M 12:3) is a
  different context, not this split.
- **The rejoin is a first-hand attested noun.** ወም + ሒር = ወምሒር, "and
  mercy": ምሒር is the infinitive-noun of መሐረ "misereri, misericordiam
  esse" (n1146: "Infin. ምሒር", cited Jac. 2:13; Dan. 4:24; Hen.
  100:2; the same entry's ምሒረ ነዳይ, "mercy to the poor", Dan. 4:24).
  ምሒር occurs standalone in n1146's body; the joined spelling ወምሒር
  occurs nowhere else, as expected of a split.
- **The parallel member is already glossed and confirms the series.**
  The next word, ወምሒክ "and clemency", carries a live gloss from the
  Leslau-derived row n13241 (ምሂክ "clemency, pity, compassion,
  indulgence, sparing"). The verse is built of paired divine
  possessions — kingdom of heaven and earth / might and kingship /
  mercy and clemency — each pair closed by ሎቱ (ለባሕቲቱ). ወምሒር
  ወምሒክ is the mercy pair; no other rejoin or reading of the
  fragments produces a word that can stand in the series.

### Analysis

*Attested:* ምሒር "mercy" as the infinitive-noun of መሐረ (n1146); the
split in the witness's own word division; the glossed parallel
ወምሒክ. *Inferred:* nothing beyond the rejoin itself. *Unknown:*
nothing material.

**Recommendation: ARTIFACT — split-word: ወም + ሒር = ወምሒር, "and mercy"
— HIGH (identification).** On a ruling, ሒር's row takes the artifact
text (route `kit_ruling_artifact`, the batch-12/13/15/16 pattern).
Note the batch-14 asymmetry, not the batch-13/15/16 one: the head
fragment ወም has a second occurrence elsewhere (1M 12:3, a different
context), so its row stays untouched for its own resolution; only the
tail ሒር, whose sole occurrence is this split, takes the artifact
text. The verse-mate ሰማያት's wrong live gloss is flag 2.

---

## 3. መመሐዛኒሃ — 1M 12:15 (1 token)

### Occurrence

**1M 12:15** — ይትነሥኡኪ አማልክቲሃ ለእመ ኮኑ አማልክተ ዕሙነ ይሩፁምስሌሃ
ውስተ ገሃነም ወያድኅንዋ አመ ተማዕኩ አነ ላዕሌሃ በመዓትየ ወአሰሰልኩ ኵሎሙ
**መመሐዛኒሃ** እለ ይዜምው ምስሌሃ
"Will your gods rise for you, if they are true gods? They will run with
her into Gehenna and save her, when I am angry against her in my wrath
and sweep away **all her lovers** [መመሐዛኒሃ] **who sing with her**."
Jerusalem arraigned as the unfaithful wife (12:13–14: she did not know
her Creator; she did not return to my law), her idols challenged to
save her. The TEI (LIT1819, ch. 12, l. 15) writes መመሐዛኒሃ whole.

### Bulk-run record

Candidate: "one-edit target(s): ለመሐዛኒሃ, መሐዛኒሃ, ወመሐዛኒሃ".
Missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution."

### Evidence

- **The target form is attested in the lexicon, in this exact
  construction.** Dillmann n1166, መሐዝ (also ማኅዝ; Pl. መሐዛን):
  "amasius, amator, amatrix (adultera, meretrix)" — lover, adulterer,
  adulteress — citing "መሐዛንኪ እለ ይሰክቡ ምስሌኪ — your lovers who lie
  with you" (Jes. 57:8; Jer. 3:8; 4:30; Thren. 1:18; Hos. 2:9), the
  prophetic harlot-city figure this chapter is built on, and the exact
  suffixed form መሐዛኒሃ (Hos. 2:4; Mich. 1:7). Our verse's frame —
  ኵሎሙ + መሐዛኒሃ + እለ + plural verb + ምስሌሃ — is the Isaiah frame
  with the verb changed. መሐዛኒሃ occurs standalone in n1166's body;
  neither it nor any መሐዛ- form occurs elsewhere in the corpus.
- **The fork inside n1166 is disclosed and the syntax decides it.** At
  Hos. 2:4 Dillmann glosses መሐዛኒሃ abstractly, τὴν πορνείαν αὐτῆς
  ("her harlotry", concrete for abstract). That reading cannot stand
  here: ኵሎሙ "all of them" and the plural relative clause እለ ይዜምው
  require countable persons. The gloss is the concrete "her lovers".
  (The neighbouring headword መሐዛ "youth, young man; lover", n1167,
  Pl. መሐዛት, is a different plural and does not produce this form.)
- **What is unexplained is only the doubled initial መ-.** The form is
  መ + መሐዛኒሃ, standing immediately after ኵሎሙ — a dittographic
  repetition of the preceding syllable is the available account. It is
  an account, not an attestation: መመሐዛኒሃ itself is attested
  nowhere (no headword, zero body hits, this single token), and no
  prefix መ- in the proven inventory produces it. The bulk run's other
  targets (ለመሐዛኒሃ, ወመሐዛኒሃ) are the same lexeme with a proclitic
  the verse does not have — the preceding word is ኵሎሙ, already
  complete.
- The verse-mate ይዜምው carries Kit's ruling gloss "they sing" (2
  tokens; the other at 1M 9:5, with drums and harps). The fork is
  noted, not flagged: ይዘምዉ "they fornicate" (ዘመወ, n7522) is
  spelled with ዘ, our form with ዜ, and the spelling as written
  supports the ruling. Item 3's analysis does not depend on it —
  "her lovers who sing with her" and "her lovers who fornicate with
  her" select the same noun.

### Analysis

*Attested:* the lexeme መሐዝ "lover" with Pl. መሐዛን and the exact
suffixed form መሐዛኒሃ (n1166), in the harlot-city construction this
verse reproduces. *Inferred:* the gloss "her lovers", with the initial
መ- a dittography after ኵሎሙ. *Unknown:* a proven warrant for the
doubled መ-; any attestation of the መመሐዛኒሃ spelling.

**Recommendation: "her lovers" — MEDIUM, top of the band.** The
ሐመደወ shape (batch 17, item 4): a certain lexeme, here with its exact
suffixed form attested in the lexicon, carrying one unexplained
syllable. Below HIGH solely because the doubled መ- has no proven
mechanism. A ruling accepts the dittographic spelling as written.

---

## 4. መሥዋተ — 1M 29:3 (1 token)

### Occurrence

**1M 29:3** — …እስመ በትዕቢቱ ዓበየ ፈንዎቶሙ ለሕዝብ ከመ ኢይትቀነዩ
ወኢይሡዑ **መሥዋተ** ለእግዚአብሔር በገዳም
"…for in his pride he was too great to let the people go, that they
might not be freed from servitude **nor offer sacrifice** [መሥዋተ] **to
the Lord in the wilderness**." The Exodus retelling: Egypt's brick-
labour, Moses and Aaron sent, Pharaoh's refusal — the demand of Ex.
5:1–3 / 8:27 in the book's own words. The TEI (LIT1819, ch. 29, l. 3)
writes መሥዋተ whole.

### Bulk-run record

Candidate: "one-edit target(s): መሠዋተ, መሥረተ, መሥዋሰተ, መሥዋዕ,
መሥዋዕተ". Missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution."

### Evidence

- **The lexeme is Dillmann n1912, መሥዋዕት** "sacrificium cujusvis
  generis" (θυσία, προσφορά, ὁλοκαύτωμα), whose construct መሥዋዕተ is
  attested throughout the entry's citations (መሥዋዕተ ስብሐት Ps. 115:7;
  መሥዋዕተ አኰቴት Lev. 7:12; መሥዋዕተ ሰላም Lev. 7:11; መሥዋዕተ ፋሲካሁ
  Ex. 12:27) and standalone 27× in the entry bodies. In the corpus the
  absolute መሥዋዕት (6 tokens) is glossed from n1912, and the construct
  መሥዋዕተ occurs 7×, every time a sacrifice (flag 3 — its live gloss
  is the wrong entry's, but the form and its sense in the corpus are
  not in doubt).
- **The clause selects the target formally.** መሥዋተ is the object of
  ወኢይሡዑ "nor offer (sacrifice)", with ለእግዚአብሔር "to the Lord" and
  በገዳም "in the wilderness" — the Exodus demand verbatim in sense. Of
  the bulk run's five targets only መሥዋዕተ can stand as that object:
  መሠዋተ, መሥረተ and መሥዋሰተ are no lexemes, and መሥዋዕ is a fragment.
  The difference from the attested construct is one letter: the ዕ is
  missing (መሥዋተ for መሥዋዕተ).
- The exact spelling መሥዋተ is attested nowhere: no headword, zero
  occurrences in Dillmann's entry bodies, this single corpus token.
  A dropped guttural is an account, not a proven fold, and the
  class approval for uncited constructs does not cover it — as
  written, the form is not the regular construct of the attested stem;
  it is that construct with a letter gone.

### Analysis

*Attested:* the lexeme መሥዋዕት "sacrifice" and its construct መሥዋዕተ
(n1912; 7 corpus tokens, all sacrifices). *Inferred:* መሥዋተ is that
construct with the ዕ dropped, object of ይሡዑ in the Exodus demand.
*Unknown:* any attestation of the መሥዋተ spelling; a proven warrant
for the dropped ዕ.

**Recommendation: "sacrifice" — MEDIUM, top of the band.** Stem,
construct and clause are all first-hand; what keeps it below HIGH is
the unattested one-letter-short spelling, the standing gap of this
shape. A ruling accepts the dropped-ዕ spelling. Its target family's
construct rows wear the wrong live gloss — flag 3; the verse's other
wrong live glosses are flag 4.

---

## 5. መራራን — 2M 18:5 (1 token)

### Occurrence

**2M 18:5** — …እስመ በከመ ጥውየተ ልቦሙ ይሜህሩ ለቢጾሙ እስመ **መራራን**
እሙንቱ ወጐጻጕጻን በምግባሮሙ ወጸዋጋን ወእለ ይሜህሩ ጠዋየ ነገረ እንዘ ይብሉ
አልቦ ትንሣኤ ምውታን
"…for according to the crookedness of their hearts they teach their
companions, for **they are bitter** [መራራን] **and crooked in their
deeds and perverse**, and they teach crooked speech, saying, 'There is
no resurrection of the dead.'" The resurrection-deniers of 2M 18,
characterised before their taunt is quoted (18:2, batch 17 item 4's
verse). The TEI (LIT5840, ch. 18, l. 5) writes መራራን whole.

### Bulk-run record

Candidate: "one-edit target(s): መሪራን, መራራ, መራራት, መራቶን, መራን".
Missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution."

### Evidence

- **The lexeme is Dillmann n1209, መሪር** (fem. መራር) "amarus, acerbus"
  (bitter), with the moral transfer the entry itself documents:
  "immitis, crudelis: ሕዝብ መሪራን Hab. 1:6" (a bitter, fierce people),
  "refractarius, contumax: ቤተ መሪራን Hez. 2:5" (a rebellious house).
  The attested masculine plural is መሪራን (standalone 4× in the entry
  bodies, n1209 and the ቤት entry among them); the feminine plural is
  መራራት. The root verb is መረረ "amarescere, amarum esse; exacerbari
  dolore et ira" (n1206), and the participle ምሩር, Pl. ምሩራን,
  "amarus, exacerbatus" (n1208) is the near neighbour — a different
  spelling, two edits away, not a bulk target.
- **Our form is the feminine stem with the masculine plural ending:**
  መራር + -አን = መራራን, where the lexicon's paradigm has መሪር + -አን =
  መሪራን. The subject is እሙንቱ "they" (the deniers, masculine), and
  the verse's own series runs in -አን plurals: ወጐጻጕጻን "and crooked"
  (singular ጐጻጕጽ, glossed "rough ground") and ወጸዋጋን "and perverse"
  (singular ጸዋግ "pravus, perversus, malus", n9758, glossed in the
  layer). A plural adjective of character is what the slot requires,
  and "bitter" is the character word the chapter's argument needs —
  the deniers teach from the crookedness (ጥውየተ) of their hearts.
- The exact spelling መራራን is attested nowhere: no headword, zero
  occurrences in Dillmann's entry bodies, this single corpus token,
  and no other መራር- form occurs in the corpus (መሪር itself, 3
  tokens, is glossed from n1209). Of the bulk targets, መራራ and
  መራራት are the feminine singular and plural — the wrong gender for
  እሙንቱ and for the -አን series — and መራቶን, መራን are no lexemes.
  The selection is grammatical, not attestational.

### Analysis

*Attested:* the lexeme መሪር/መራር "bitter", its moral sense
"immitis, refractarius", and its masculine plural መሪራን (n1209).
*Inferred:* መራራን is that plural built on the feminine stem, "bitter
(embittered, rebellious)" of the deniers. *Unknown:* any attestation
of the መራራን spelling; a proven warrant for the stem-vowel
substitution.

**Recommendation: "bitter (pl.)" — MEDIUM.** Right lexeme, first-hand
attested, with the entry's own moral transfer matching the verse; the
spelling differs from the attested plural in one vowel order
(መራራን for መሪራን), selected by the -አን series and the masculine
subject out of a formally non-unique target set. A ruling accepts the
ራ-for-ሪ spelling. The verse-mate በምግባሮሙ's wrong live gloss is
flag 5.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሐዐ | 1M 18:9 | "were shortened (diminished)" | HIGH (same-verse doublet ሐፀ) |
| 2 | ሒር | 3M 9:21 | ARTIFACT: ወም + ሒር = ወምሒር, "and mercy" | HIGH (identification) |
| 3 | መመሐዛኒሃ | 1M 12:15 | "her lovers" | MEDIUM (top of band) |
| 4 | መሥዋተ | 1M 29:3 | "sacrifice" | MEDIUM (top of band) |
| 5 | መራራን | 2M 18:5 | "bitter (pl.)" | MEDIUM |

All five forms carry a recommendation; there is no honest-hold item,
and none falls in a class-approved category, so all five come to Kit
case-by-case. If all five settle as recommended: **4,025 → 4,030
forms, 12,932 → 12,937 tokens** (+5/+5; every batch form is one token
with a null gloss, the artifact tail ሒር included — its head fragment
ወም keeps its own row and its second occurrence at 1M 12:3). The
live-error flags at the head of this file — ሕፃናት (2 tokens,
"children" wearing the "rag" entry), ሰማያት (17, "heavens" wearing
"bend down"), the መሥዋዕተ family (13, "sacrifice" wearing "evening"),
በትዕቢቱ (5, "in his pride" wearing "bed"), እምቤተ (4, "from the house
of" wearing "spend the night"), ሕዝቦ (6, "his people" wearing
"holiness"), ፈንዎቶሙ (1, the "hate" entry that cannot stand in its
verse — a question, no counter-gloss asserted) and በምግባሮሙ (4, "in
their deeds" wearing "turn") — are likewise replacement-only if Kit
orders their correction (52 tokens in all); none is part of this
batch's five.
