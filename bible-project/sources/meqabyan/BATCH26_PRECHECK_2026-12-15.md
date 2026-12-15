# Batch 26 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 25, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 26 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 97 (batch 25, indices
92–96 — ምሮትከ, ምሰአል, ምስሐለ, ምስኢሆሙ, ምውቀ — has been ruled and applied,
with the cascade settling ምሬት), checking every candidate against the live
layer read-only (`bible_v2.db`, `mode=ro`). (The Lampy study copy named in
earlier passes, `bulk_layer2_variants.json`, is not present on the host this
pass; the local `BULK_RUN_2026-12-14.json` is the same list the batch-25 walk
used, and its indices 92–96 reproduce batch 25 exactly, which cross-checks the
numbering. The Lampy `bulk_layers23.json` L2 key set contains the same forms
in the same neighbourhood.) **No skips were needed**: indices 97–101 —
ምይእዜ, ምድሌሁ, ምግባ, ምግባሪኪ, ምግባሮን — are all one-token forms, all
currently null-gloss in the layer, all route `unresolved` with recorded
target NULL. Index 102's ሠመርክዎ, the next form down, already wears a
(segmentation) gloss and was not reached. The standing holds ለሌሎሙ, ለታልየ,
ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list and were
not passed; neither of the two known split-word pairs awaiting their own
rulings (ትእም + ርተ at 3M 1:13, ወፈ + ጠሮ at 3M 4:10) is in this stretch
either — but item 3 of this batch is itself one half of a split-word pair,
already identified as such in the layer (see its dossier). Live glossed
totals verified before the walk: **4,113 forms / 13,021 tokens** (null-gloss
residue 5,163 forms / 9,273 tokens of 9,276 forms / 22,294 tokens in all;
the FK baseline is the standing 176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target, so no
recorded-target chain can fire for any of them. Item 5's stem is glossed in
the layer only as a full entry dump (ምግባር, route `dillmann_headword`), not
at display grade, and item 5 is a suffix form, not a recorded construct, so
the uncited-construct class cannot fire for it either. Item 3 is an artifact
completion (its pair-mate already carries the artifact text), which rides
the standing artifact pattern, not the construct/chain classes. All five
stay case-by-case for ruling, at the grades stated. There is no hold in
this batch, but item 3's recommendation is the artifact text, not a lexical
gloss, and item 4 carries a collateral question (the canon spelling
ምግባርኪ, 3 tokens in the same chapter, stands unglossed — see its dossier).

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
transcriptions, no apparatus; the TEI spellings of the items spot-checked —
ምይእዜ, ምድሌሁ, ምግባሪኪ, ምግባሮን all stand in LIT1819Maccab.xml as the grid
has them); the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens) —
reachable this pass, so canon attestation counts are cited and were re-read
from that file. The Wikisource community draft translations (CC BY-SA 4.0,
via Amharic) are cited only as sense corroboration where they render the
verse at all — they are a draft, not an authority. Book 93 (items 2–5) is
Ge'ez-only by Kit's ruling, so no draft rendering is claimed for them; the
2 Meqabyan draft is cited at item 1, whose verse it does render (its
division matches the grid at the book's close).

A note on the batch's shape: three of the five (items 3–5) are one lexeme —
ምግባር "deeds" (n8435) — in three shapes: a split-word fragment, the 2fs
suffixed form, and the archaic 3mp suffixed form, all in book 93, two of
them in the same chapter (1M 12). Item 1 is the stock doxology phrase with
its first letter lost; item 2 is the commonest suffixed preposition in the
language with one letter substituted, standing in the Genesis 15 covenant
scene. One HIGH (item 4, on a paradigm the lexicon itself presents), one
artifact (item 3), three at MEDIUM, two of those at the top of the band.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Three flags, 3 tokens in all, in two of the five items' verses (two in
item 1's verse, one in item 4's). Every row below was re-read from the live
DB in this pass; all carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. All three are the
recurring citation-word class: the form merely *occurs inside* the entry
whose text it wears — flag 1's entry even betrays the mechanism, citing a
Maccabees passage for a different word of its paradigm.

1. **በመንግሥቱ (1 token: 2M 21:28, item 1's verse) — "in his kingdom"
   wearing the numeral "one".** Its live gloss (route `segmentation`,
   recorded target መንግሥቱ, entry n5433) is the text of **አሐዱ** "one"
   (n5433: "n. numer., fem. አሐቲ (pro አሐድቲ), Acc. m. አሐደ, fem. አሐተ
   (gramm. § 158); raro c. pron. suff., ut: አሐድነ Macc. 10,37…"). The
   form is በ + መንግሥቱ, the suffixed form of **መንግሥት** "regnum" (n5194;
   the layer's own መንግሥተ wears "kingdom of", and this verse's clause is
   "ወይትፌሥሁ ምስሌሁ በመንግሥቱ ዘለዓለም — and he will rejoice with him in
   his kingdom forever"). No numeral is in the verse. Counter-gloss
   available: "in his kingdom" (n5194).
2. **የዓርጉ (1 token: 2M 21:28, item 1's verse) — "they ascend" wearing
   a "fortress" entry.** Its live gloss (route `segmentation`, recorded
   target ዓርጉ, entry n13161) is the text of **ሕጽን** (Leslau, n13161:
   "ḥǝṣn subst. fortress, Festung…"). The form is the 3mp imperfect of
   **ዐርገ** "ascendere" (n7042; canon የዓርጉ 3×, ዐርገ 78×): "ሎቱ የዓርጉ
   ስብሐተ ምይእዜ — to him let glory ascend from now". The recorded target
   ዓርጉ was matched to the fortress entry's citations, not to the verb.
   Counter-gloss available: "they ascend" (n7042).
3. **ለቅድሳት (1 token: 1M 12:35, item 4's verse) — "for the holy ones"
   wearing a "blossom" entry.** Its live gloss (route `dillmann_body`,
   entry n9917) is the text of **ፈርየ** "gemmas et flores emittere,
   florescere, florere" (n9917). The form is ለ + ቅድሳት, the plural of
   **ቅዱስ** "sanctus" (n3631, whose entry's own senses run "de hominibus…
   hominibus: Lev. 19,2… Ps. 33,10"; canon ቅድሳት 60×): "ፈኃርኩኪ ለቅድሳት
   — I created you for the holy ones", the verse's opening clause and the
   premise of its whole charge. No blossoming is in the verse.
   Counter-gloss available: "for the holy ones" (n3631).

Adjacency notes (unglossed verse-mates and near forms, not flags):
ምግባሮሙ (23 tokens, null-gloss, route `segmentation`, recorded target
ምግባሮ) — the standard spelling of item 5's phrase stands unglossed in
bulk in the layer, and its recorded target ምግባሮ has **no row in the
layer at all**, so no chain can fire for it; it awaits the walk in its own
right and is noted here because items 4–5 make its absence conspicuous.
ምግባርኪ (3 tokens: 1M 12:1, 12:24, 12:33 — item 4's own chapter) is
likewise null-gloss; see item 4's collateral question. ወኢይምህሮን
(1M 12:32) wears a Leslau entry dump for ምህሮ "teaching" — a
kit_ruling_variant row, and the lexeme is its own stem's family, so it
stands. Verse-mates checked and **not** flagged: ምስሌሁ "with him"
(2M 21:28, its own gloss, brief); ስብሐተ "praise of" (same verse, brief,
own lexeme); ዓለም and አሜን (same verse) wear their own headword entries
(n6918, n5477 — the standing grain caveat, not wrong lexemes); ኪዳነ
"covenant of", በፍኖተ "in way", ጽድቅ (1M 28:15) — own lexemes; ነገሥት
"kings" (1M 6:10, the batch-18 correction), ዕውቅ (n7237, its own lexeme's
entry), ምቅዋመ "station, place of" (same verse); ወአነደ "and flame",
በከመ (n6045, its own entry), እስከየ (1M 12:35) — እስከ's own entry via
canon_stem, grain only; እስከ, ኵነኔ "judgment", ደይን (1M 12:32) — own
headword entries, grain only. ፈኃርኩኪ (1M 12:35) is a kit_ruling_variant
row (the ፈጠረ identification is Kit's ruling) and stands. Unglossed
verse-mates with no live gloss to correct: ገብሩ, ፈቃዶ (2M 21:28; both
also at 1M 6:10), ዘለዓለም (2M 21:28), በእሳት, ሐዊረ (1M 28:15), ገብሩ,
ወምቅውሞሙኒ (1M 6:10), ኮንኪ, ኢትቤቀልኪ (1M 12:35), ወይጸንሕ, ዓባኡ,
ተዓሥራ, በእከየ, አምዓዓኒ (1M 12:32). Split-word pairs noticed among
unglossed forms in these verses: only item 3's own pair (ምግባ + ሪሆሙ,
1M 6:10 — see its dossier); no other verse-mate pair in the five verses
presents as a split.

Cascade check against batch 25 (Kit's class approval, 2026-12-15): the
forms batch 25 glossed (ምሮትከ, ምሰአል, ምስሐለ, ምስኢሆሙ, ምውቀ) and its
cascade (ምሬት) were checked three ways. (a) Recorded-target chains in the
live layer: **no** unglossed row records any of the six as its target.
(b) The bulk lists (medium, low, still_unresolved): **no** entry's
candidate string names any of the six as a target. (c) Uncited constructs:
**no** unglossed form is the construct (-ተ/-ት) of any of the six, and no
unglossed form contains any of the six as a stem — the only near relative
found is ምስሐ (null-gloss, no recorded target), a shorter stem relative of
ምስሐለ whose own resolution is not recorded, and the standing fork
collateral ምስሐል (2M 11:25, fold target ምሥሀል), which batch 25 expressly
left for its own ruling. **No cascade candidates from batch 25 exist to
report.**

---

## 1. ምይእዜ — 2M 21:28 (1 token)

### Occurrence

**2M 21:28** — ወይትፌሥሁ ምስሌሁ በመንግሥቱ ዘለዓለም እለ ገብሩ ፈቃዶ እመሂ
ቀደምት ወእመሂ ደኃርት ሎቱ የዓርጉ ስብሐተ ምይእዜ ወእስከ ለዓለመ ዓለም አሜን —
"And he will rejoice with him in his kingdom forever — those who did
his will, whether earlier or later; to him let glory ascend ምይእዜ and
unto the age of ages. Amen." The verse is book 94's closing doxology:
chapter 21 is the book's last, and the text ends here, on አሜን. The
clause our form closes is the stock biblical doxology frame "from now
and unto forever" (Ps. 113:2; 121:8; 125:2; Isa. 9:7 in the canon's
wording እምይእዜ ወእስከ ለዓለም). The Wikisource 2 Meqabyan draft renders
this verse (its [28], division matching the grid at the close): "Those
who did His Will shall be joyful with Him in His Kingdom forever;
whether they preceded us or come after, they will offer praise to Him
**from today** until eternity" — the draft reads our form as the
from-now member of the pair, as below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): እምይእዜ, ወይእዜ, ዘይእዜ, ይእዜ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 21:28.

### Evidence

Dillmann n7767: headword **ይእዜ**, "adv. (gramm. § 160,b) **hoc
tempore, nunc, jam**, Gen. 22,12; Gen. 26,22; Ex. 5,5…; ይእዜኒ ወዘልፈኒ
Judae 25; ወይእዜሰ νυνὶ δέ Job 7,21…" — the adverb "now", 187× canon.
The prepositional phrase built on it is one of the canon's stock
forms: **እምይእዜ** "from now" stands 63× in canon, and its pairing with
ወእስከ ለዓለም is the fixed doxology wording (Ps. 113:2 "blessed be the
name of the LORD እምይእዜ ወእስከ ለዓለም", likewise 121:8 and 125:2). Our
verse reproduces that pairing member for member — ምይእዜ ወእስከ ለዓለመ
ዓለም — with the እም- member written without its initial እ. Canon:
ወይእዜ 14×, ዘይእዜ 3×, ምይእዜ 0×. The bulk run's rivals fail in the
frame: ወይእዜ "and now" would strand the following ወእስከ with two
conjunctions and no first member for the "unto forever" to answer;
ዘይእዜ "which/that now" has no antecedent in a doxology; bare ይእዜ
"now" leaves ወእስከ ለዓለም answering nothing — the pair is a pair,
and only the እም- form makes "from now" the first member the second
member requires. The draft's "from today until eternity" reads the
same pair the same way.

### Analysis

*Attested:* the adverb and its senses (n7767, headword; 187× canon);
the እምይእዜ phrase 63× canon and its fixed pairing with ወእስከ ለዓለም;
the verse's doxology frame and closing position; the draft's "from
today". *Inferred:* our form is እምይእዜ with the initial እ lost — the
preceding word ስብሐተ ends in a vowel, and the loss is of the phrase's
first letter only; the mechanism (sandhi aphaeresis or scribal
omission) is not provable from a single witness. *Unknown:* any
attestation of the ምይእዜ spelling itself, in canon or in the lexicon.

**Recommendation: "from now" — MEDIUM, top of the band.** The stock
phrase, the verse's own second member, and the draft select the
reading out of the formally non-unique target set; the single
rendering takes the phrase's established English. What keeps it below
HIGH is the batch-25 item-1 shape: the target is not formally unique
(the rivals are excluded by the frame, not by the letters) and the
spelling as written is attested nowhere. A ruling accepts the lost እ
as written.

---

## 2. ምድሌሁ — 1M 28:15 (1 token)

### Occurrence

**1M 28:15** — ወተካየደ ምድሌሁ ኪዳነ እግዚአብሔር በእሳት ወበዓውሎ እስመ
ውእቱ ቀደመ ሐዊረ በፍኖተ ጽድቅ እምአዝማዲሁ — "And the covenant of God was
confirmed ምድሌሁ by fire and by storm, for he first walked in the
path of righteousness ahead of his kin." The chapter is the primeval
history retold: Adam, Cain and Abel, Seth, Noah (28:1–13), the idolatry
that followed (28:13–14), and then 28:14 closes "…until righteous
Abraham came forth, who did the will of God"; 28:16 continues "and God
swore to him to give him the land as an inheritance, to him and to his
seed forever". The "he" of 28:15 is Abraham, and the scene is the
Genesis 15 covenant — the covenant confirmed with fire passing
through (Gen. 15:17). Book 93 is Ge'ez-only by Kit's ruling; no draft
rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምለሌሁ, ምሳሌሁ, ምስሌሁ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 28:15.

### Evidence

Dillmann n1270: headword **ምስለ**, "praep. (cujus forma antiquior ምስሌ
Gal. 2,9 Polygl.; c. pron. suff. ምስሌየ, ምስሌከ caet.)… cum" — the
preposition "with", whose suffixed forms the entry presents in the
ምስሌ- stem. Canon: ምስሌሁ 541× — among the commonest suffixed forms
in the language — and it stands glossed in this corpus: ምስሌሁ "with
him" (10 tokens, route `segmentation`). Our form differs from it in
one letter, ድ for ስ: ምድሌሁ for ምስሌሁ. The construction selects it:
ወተካየደ … ኪዳነ እግዚአብሔር is "the covenant of God was established",
and a covenant is established *with* someone — the suffixed
preposition naming Abraham is the verse's missing member, and 28:16's
oath "to him (ሎቱ) and to his seed" resumes exactly that relation.
The bulk run's rivals do not construe: ምሳሌሁ is attested 3× in canon
but no lexicon on hand gives a stem ሳሌ a sense at all (Dillmann and
the CSV's Leslau rows carry no ሳሌ headword — only the name ሳሌም,
n11836), and ምለሌሁ (1× canon) likewise has no entry; neither yields
a reading of the covenant clause. No stem ድሌ/ደለየ exists in the
lexicon on hand either (no headword in the CSV), so a native parse of
ምድሌሁ as written has nowhere to stand. Canon: ምድሌ 0×, ምድሌሁ 0×.

### Analysis

*Attested:* the preposition and its suffixed paradigm (n1270,
headword, the antiquior ምስሌ- stem presented); the standard suffixed
form 541× canon and glossed "with him" in this corpus; the Abraham
frame (28:14–16) and the Genesis 15 fire-covenant scene the verse
retells. *Inferred:* our form is ምስሌሁ with ድ written for ስ.
*Unknown:* the mechanism of the substitution — ድ and ስ are neither
graphic neighbours nor a recorded fold in this corpus, and the
ድ-spelling is attested nowhere, in canon or corpus.

**Recommendation: "with him" — MEDIUM, top of the band.** The sense is
fixed by the lexeme, the suffix and the covenant frame; the single
rendering is the gloss the layer already carries on the standard
spelling. What keeps it below HIGH is the batch-25 item-4 shape: the
selecting target is the only one that construes, but the letter
substitution no proven mechanism performs, and the spelling as
written is attested nowhere. A ruling accepts the ድ spelling as
written.

---

## 3. ምግባ — 1M 6:10 (1 token) — split-word artifact, pair already identified in the layer

### Occurrence

**1M 6:10** — ወይትፌሥሑ በህየ ነገሥት ሠናያን እለ ገብሩ ፈቃደ ለእግዚአብሔር
**ምግባ ሪሆሙ** ወምቅውሞሙኒ ዕውቅ ውእቱ ኀበ ምቅዋመ ሕይወት ለዘለዓለም ውስተ
መንግሥተ ሰማያት — "And the good kings who did the will of God will
rejoice there; their deeds (ምግባሪሆሙ, rejoined) and their stand also
are known, at the station of eternal life in the kingdom of heaven."
The token stream splits the suffixed noun across two tokens: ምግባ +
ሪሆሙ. The layer itself already records the split on the second
fragment's row: ሪሆሙ (route `artifact_split`) carries the gloss text
"split-word artifact — rejoins ምግባ as ምግባሪሆሙ 'their deeds'". Only
the first fragment's row was left plain `unresolved`. Book 93 is
Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምግ, ምግበ, ምግባረ, ምግባሩ,
ምግባራ, ምግባር, ምግባሮ, ምግባአ, ምግባኡ, ምግባእ, ምግብ, ዘግባ, ዝግባ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 6:10. (The bulk run did not
know the split; the layer's artifact row on ሪሆሙ supersedes its
candidate list for this form.)

### Evidence

The rejoined form is attested whole: **ምግባሪሆሙ** stands as a single
token once elsewhere in this corpus, and its row in the layer is
already glossed "their deeds" (route `segmentation`); canon has it
10×. Its stem is Dillmann's headword n8435 **ምግባር**, "subst.,
plerumque m., Pl. ምግባራት: **actio, agendi ratio, institutum vitae,
facinora, facta vel opera** quae quis facere solet, πρᾶγμα Koh. 3,1;
Koh. 3,17… τὰ ἔργα Ps. 76,12…" — "deeds, works" (see item 4 for the
entry's suffixed citations). The verse construes only under the
rejoin: "who did the will of God — ምግባ alone is no word, and the
following ወምቅውሞሙኒ "and their stand also" is the rejoined noun's
parallel member, a second suffixed noun in the same clause ("their
deeds and their stand are known"). The split point is the regular
suffixed allomorph boundary of items 4–5's paradigm: ምግባሪ- + ሆሙ,
written here as two tokens.

### Analysis

*Attested:* the split itself, recorded in the layer on ሪሆሙ's row
with the rejoin named; the rejoined form as a whole token in this
corpus (glossed "their deeds") and 10× canon; the stem (n8435,
headword); the verse's parallel-member structure. *Inferred:*
nothing of substance — the identification is the layer's own record.
*Unknown:* nothing material; why the first fragment's row was left
unresolved when its mate took the artifact text is a build-history
question, not an evidence gap.

**Recommendation: the split-word artifact text, mirroring ሪሆሙ's row
("split-word artifact — rejoins ሪሆሙ as ምግባሪሆሙ 'their deeds'") —
HIGH (identification).** This follows the standing artifact pattern
of batches 12–24, under which both fragments of a ruled pair carry the
artifact text; here one fragment already does, and the ruling
completes the pair. It is not a lexical gloss and asserts no sense
beyond the rejoin the layer already records. If applied, the gain is
+1 form / +1 token (ምግባ); ሪሆሙ's row does not change.

---

## 4. ምግባሪኪ — 1M 12:35 (1 token)

### Occurrence

**1M 12:35** — ወአንሰ ፈኃርኩኪ ለቅድሳት ወአንቲሰ ኮንኪ ለዲያብሎስ ወአነደ
ኢትቤቀልኪ በከመ እስከየ ምግባሪኪ — "As for me, I created you for the
holy ones (flag 3); but you became for the devil, and the flame —
I will not avenge you according to your deeds (ምግባሪኪ)." The
speaker addresses a woman throughout: አንቲ "you (fs)", ኮንኪ "you (fs)
became", ኢትቤቀልኪ "I will not avenge you (fs)", and the -ኪ suffix of
our form is the same 2fs suffix those forms carry. Chapter 12 is one
sustained address to her (see the collateral note: the canon spelling
of this same suffixed noun stands at 12:1, 12:24 and 12:33). Book 93
is Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምግባረኪ, ምግባሪሁ, ምግባሪሃ,
ምግባሪነ, ምግባሪከ, ምግባርኪ, ምግባኢኪ"; missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 12:35.

### Evidence

Dillmann n8435: headword **ምግባር**, "subst… **actio, agendi ratio,
institutum vitae, facinora, facta vel opera** quae quis facere solet"
(as item 3) — and the entry presents this very suffixation: "**ምግባርኪ
τὰ ἐπιτηδεύματά σου** Jer. 4,18; Jer. 7,3; Jer. 23,2" — "your deeds",
addressed in Jeremiah to Jerusalem, a feminine addressee, in the
entry's own citations. The stem's suffixed allomorph is ምግባሪ-, and
canon attests the paradigm in full: ምግባሪከ 15×, ምግባሪሆሙ 10×,
ምግባሪሁ 8×, ምግባሪነ 6×, ምግባሪሃ 2× — the -ኢ- link vowel before the
suffix is the paradigm's regular shape, not an intrusion. Our form is
that paradigm's 2fs member: ምግባሪ + ኪ. The bulk run's rival targets
are the same lexeme wearing other persons' suffixes (ምግባሪሁ "his",
ምግባሪሃ "her", ምግባሪነ "our", ምግባሪከ "your (ms)") or other parses of
the stem (ምግባረኪ, the construct + suffix) — the verse's own grammar
selects among them, because every other second-person form in the
address is feminine singular (አንቲ, ኮንኪ, ኢትቤቀልኪ, and the -ኩኪ of
ፈኃርኩኪ), and -ኪ is the only 2fs suffix in the list. Canon:
ምግባሪኪ 0× (the 2fs member happens not to occur in the canon files),
ምግባርኪ 2×. In this corpus the paradigm already stands glossed at
ምግባሪሆሙ "their deeds" (item 3).

### Analysis

*Attested:* the stem and its senses (n8435, headword); the suffixed
lexeme with this very suffix, presented in the entry from Jeremiah
(ምግባርኪ, "your deeds"); the -ኢ- allomorph paradigm across five
suffixed forms in canon; the verse's uniformly feminine address.
*Inferred:* nothing beyond the paradigm's regular completion — the
2fs member is the one cell of an attested paradigm that canon does
not happen to exhibit. *Unknown:* any attestation of the exact
spelling ምግባሪኪ itself.

**Recommendation: "your deeds" — HIGH (unambiguous stem + proven-
affix analysis).** Every element is attested: the stem is a headword,
the allomorph is the paradigm's regular suffixed shape (15× canon
with -ከ alone), the suffix is proven, and the entry itself exhibits
the lexeme with this suffix from a feminine-addressee passage. The
single rendering is the entry's own Jeremiah gloss. This is the one
item in the batch graded HIGH, and the basis is stated in full so the
grade can be demoted if Kit reads the discipline more strictly: the
exact spelling is unattested, and what carries the grade is that no
rival parse survives the verse's grammar — the formally non-unique
target list is one lexeme in six suffixes, and five of them are
excluded by the addressee's gender and number, not by sense alone.

**Collateral question (not ruled by this item):** the canon spelling
ምግባርኪ itself stands 3× in this corpus — at 1M 12:1, 12:24 and
12:33, this item's own chapter and address — and is null-gloss in the
layer. If Kit's ruling on this item is extended to it, the gain is a
further +1 form / +3 tokens. The batch-25 precedent (ምስሐል at
2M 11:25) is that such an extension is ruled expressly, not assumed;
the dossier therefore records it as a question riding with the item.

---

## 5. ምግባሮን — 1M 12:32 (1 token)

### Occurrence

**1M 12:32** — ወይጸንሕ እስከ ዕለተ ኵነኔ እስከ ለዓለም ወዕለተ ደይን ዓባኡ
እስመ ተዓሥራ በኃጢአት ወኢይምህሮን ወኢይሠሃሎን እስመ አምዓዓኒ በእከየ ምግባሮን —
"He will wait until the day of judgment, until forever; and the day
of condemnation has come in, for they are bound in sin, and they will
not teach and will not be ashamed, for … because of the evil of
ምግባሮን." The verse is an awaiting-judgment sentence in the same
chapter-12 address as item 4, three verses earlier; its subjects are
plural throughout (ተዓሥራ "they are bound", ወኢይምህሮን "they will not
teach", ወኢይሠሃሎን "they will not be ashamed"). Book 93 is Ge'ez-only
by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምግባሮ, ምግባሮሙ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 12:32.

### Evidence

The stem is item 4's: **ምግባር** "deeds, works" (n8435, headword).
The suffix is the archaic 3mp possessive **-ኦን**, the older form of
-ኦሙ "their": canon attests it on nouns and pronouns in exactly this
function — ምስሌሆን "with them" 11× (the archaic doublet of batch 25
item 4's own preposition paradigm), አበዊሆን "their fathers" 3×,
ቃሎን "their voice" 1×. And this witness uses the archaic -ኦን ending
freely: the verse itself carries it twice in its verbal paradigm
(ወኢይምህሮን, ወኢይሠሃሎን, 3mp imperfects in -ኦን for classical -ኡ).
The bulk run's rivals fail: ምግባሮሙ "their deeds" (67× canon) is the
classical spelling of the same reading, two letters away in the
bulk run's own count it is listed as a target but the -ኦን form is
not a miswriting of it — it is the paradigm's archaic member;
ምግባሮ, the bare construct "deed of", leaves the final -ን with no
function and the phrase በእከየ ምግባሮን "because of the evil of X"
without the possessor its clause requires (the evil is *theirs* —
the bound, unteaching, unashamed plural subjects of the verse).
Canon: ምግባሮን 0×. In this corpus the classical spelling stands in
bulk — ምግባሮሙ, 23 tokens — but null-gloss (see the adjacency note);
the gloss recommended here is the rendering that spelling will carry
when its own turn comes.

### Analysis

*Attested:* the stem and its senses (n8435, headword); the archaic
-ኦን possessive on nouns in canon, including on a suffixed
preposition (ምስሌሆን 11×); this witness's -ኦን habit, twice in this
very verse; the verse's plural subjects. *Inferred:* our form is the
stem's archaic 3mp suffixed member. *Unknown:* any attestation of
the exact form ምግባሮን itself, in canon or corpus.

**Recommendation: "their deeds" — MEDIUM, top of the band.** Stem,
suffix function and the verse's subjects select the reading; the
single rendering is the paradigm's established English. What keeps
it below HIGH is that the -ኦን possessive, though canon-attested as
a suffix, is not exhibited on this stem anywhere, and the exact form
is attested nowhere — the batch-25 item-4 shape one step further
(the substitution there was a letter; here it is a whole archaic
suffix allomorph). A ruling accepts the -ኦን form as written.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ምይእዜ | 2M 21:28 | "from now" | MEDIUM, top (stock phrase እምይእዜ ወእስከ ለዓለም, እምይእዜ 63× canon, Ps. 113:2 frame; the draft reads "from today"; initial እ lost, spelling attested nowhere) |
| 2 | ምድሌሁ | 1M 28:15 | "with him" | MEDIUM, top (ምስሌሁ, n1270 paradigm, 541× canon and glossed in this corpus; the Genesis 15 fire-covenant with Abraham selects it; ድ for ስ, mechanism unknown) |
| 3 | ምግባ | 1M 6:10 | split-word artifact text (rejoins ሪሆሙ as ምግባሪሆሙ "their deeds") | HIGH, identification (the split is already recorded on ሪሆሙ's own row; the rejoined form is attested whole in corpus and glossed "their deeds"; stem n8435) |
| 4 | ምግባሪኪ | 1M 12:35 | "your deeds" | HIGH (stem + proven-affix: n8435 presents ምግባርኪ "your deeds" from Jer. 4:18; the -ኢ- allomorph paradigm is canon-attested — ምግባሪከ 15×, ምግባሪሆሙ 10×, ምግባሪሁ 8×; the verse's address is feminine throughout) |
| 5 | ምግባሮን | 1M 12:32 | "their deeds" | MEDIUM, top (stem n8435; archaic 3mp possessive -ኦን canon-attested — ምስሌሆን 11×, አበዊሆን 3× — and used twice in this verse's verbs; exact form attested nowhere) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
If all five settle as recommended: **4,113 → 4,118 forms, 13,021 →
13,026 tokens** (+5/+5). One collateral question rides with item 4: if
Kit's ruling is extended to the canon spelling ምግባርኪ (3 tokens, at
1M 12:1, 12:24, 12:33 — item 4's own chapter, currently null-gloss), the
gain is a further +1/+3: **4,119 forms / 13,029 tokens** — the dossier's
collateral note states why that extension should be ruled expressly, not
assumed. The live-error flags at the head of this file — በመንግሥቱ
(1 token, "in his kingdom" wearing the numeral "one", n5433), የዓርጉ
(1, "they ascend" wearing "fortress", n13161) and ለቅድሳት (1, "for the
holy ones" wearing "blossom", n9917) — are likewise replacement-only if
Kit orders their correction (3 tokens in all); none is part of this
batch's five. The batch-25 cascade check found no chain or construct
candidates (see the cascade section above); the conspicuous unglossed
relative the walk surfaced, ምግባሮሙ (23 tokens, recorded target ምግባሮ,
which has no row in the layer), is noted in the adjacency notes and
awaits the walk in its own right.
