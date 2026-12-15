# Batch 14 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 13, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 14 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order, skipping every form already
glossed in the live layer, every form presented in batches 6–13, and ለሌ
(ruled by Kit 2026-12-15 to stay unresolved). The walk passes 35 settled or
presented forms and lands on: ለነገሦት, ለእኪይ, ለኵ, ለውለደ, ለውዘ — all
one-token forms, all currently `unresolved` with null gloss in the layer.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited; DillmannData-derived evidence carries its CC BY-SA-NC 4.0 term);
the corpus itself (`bible_v2.db`: `meqabyan_words` + `verses`, read-only);
the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness
transcriptions, no apparatus); published translations consulted as evidence
of how readers have taken a phrase, cited as such, never copied into the
corpus (the Wikisource community translation, CC BY-SA 4.0; Curtin 2018,
consulted as evidence only; the Clear Text Editions translation and its
verse-by-verse notes, ethiopiancanon.com; the bookofscribes.com edition,
translated from the same LIT1819 text and corrected word by word against
the Bible Society of Ethiopia printing).

---

## ⚠ Adjacency flag — a live gloss error on ነገሥት (not a batch-14 form)

**ነገሥት** "kings" (26 tokens) currently carries a **wrong live gloss**: its
segmentation-route text is a long encyclopedia excerpt about **ʾAǧam**
("non-Arabs" — Mār Gälawdewos, the kings of Persia, Somali coast geography),
matched via the string ነገሥተ inside "ነገሥተ አጀም" in a reference-work body.
It is not a gloss of ነገሥት at all. Dillmann n5189 (ንጉሥ) states the plural
plainly: "Pl. ነገሥት (forma mutuata a ነጋሢ), rex" — ነገሥት is "kings". This
is the batch-13 class of live error (a misparse wearing a gloss), on the
very lexeme item 1 below points to, and it is flagged here prominently
because batch 14's first dossier cannot be read correctly without knowing
the target form's own row is corrupt. Repair is a ruling-batch matter, not
part of this pre-check. (Two smaller adjacency notes: ለኵሎሙ, 7 tokens, and
ኵሎሙ, 10 tokens, are both still unglossed despite Dillmann n5982 — see
item 3; ለውሉደ and ውሉደ are likewise unglossed — see item 4.)

---

## 1. ለነገሦት — 2M 18:13 (1 token)

### Occurrence

**2M 18:13** — ወአይቴ ሀለወ ኃይሎሙ **ለነገሦት** ወክብሮሙ ለመኳንንተ ወተረስዮ
በአፍራሰ ወተሠርግዎ በወርቅ ወበብሩር ወተረሥዮ በንዋየ ሐቅል ዘያንፀበርቅ
"And where is their might — **(gone) to the kings** — and their glory to the
rulers? …" The chapter is the taunt over fallen kings (the batch-13
artifact ለመቅሠፍቶሙ "for their punishment" is 18:3, ten verses earlier).
The form stands in a pair of parallel ለ-datives: ለነገሦት ∥ ለመኳንንተ
"for the rulers" (መኳንንት, rulers/judges — glossed in the layer).

### Bulk-run record

Candidate: "one-edit target(s): ለነገሥት, ወነገሦት". Missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution."

### Evidence

- **Dillmann n5189, ንጉሥ**: plural **ነገሥት** (a form borrowed from ነጋሢ,
  n5192), "rex" — the lexeme "kings" is attested, spelled with ሥ.
- **ነገሦት itself is attested nowhere**: no Dillmann headword, no occurrence
  in any Dillmann entry body (searched), and 0 tokens in the Meqabyan
  corpus. The corpus spells ነገሥት 26×, always with ሥ.
- The difference is one letter: ሦ (7th order of the ሠ-series) for ሥ (6th
  order) in the syllable before ት. ሦ/ሥ interchange is **not** in the
  project's proven fold classes (ሐ/ኀ→ሀ, ዐ→አ, ሠ→ሰ, ጸ→ፀ).
- The second one-edit target, ወነገሦት (ወ + ነገሦት), presupposes the same
  unattested stem ነገሦት and breaks the verse's syntax: the clause is a
  pair of ለ-datives, and an "and + noun" reading leaves ኃይሎሙ "their
  might" with no construction.

### Analysis

*Attested:* the lexeme ነገሥት "kings" (Dillmann n5189); the parallel
dative construction in the verse. *Inferred:* ለነገሦት is that lexeme with
the preposition ለ — "for the kings", in the verse's sense "the kings'
might … the rulers' glory". *Unknown:* any attestation of the ሦ spelling.

**Recommendation: "for the kings" — MEDIUM.** The one-edit route fails
uniqueness (two targets), and the surviving target is selected by syntax
and parallelism, not by attestation of the spelling. Exactly the ኬሉ
shape: the word's identity is not in doubt, its spelling is unattested.
A ruling accepts the ሦ-for-ሥ spelling as a scribal variant.

---

## 2. ለእኪይ — 1M 1:1 (1 token)

### Occurrence

**1M 1:1** — ወሀሎ ብእሲ ዘስመ ጺሩጻይዳን ፈታዊሃ **ለእኪይ** ወይትሜካህ በብዝኀ
አፍራሲሁ ወበጽንዐ ሖራ ዘታሕተ እዴሁ
"There was a man whose name was Ṣəruṣaydan, **a lover of evil**, and he
boasted in the multitude of his horses and in the strength of the host
under his hand." (The rendering of the phrase is the translators'
consensus — see Evidence; the bulk-run premise about it does not survive,
also see below.) Hapax: ለእኪይ and እኪይ occur nowhere else in the three
books (1 occurrence in the whole 1M TEI).

### Bulk-run record

Candidate: "(proper name?)". Missing: "at 1M 1:1 the word names the
interpreter — likely a proper name; the engine's ለ+እኪየ parse rests on a
coincidental entry-body mention; demoted from Layer 3; name-authority
check owed."

**That premise is superseded by this dossier.** The "interpreter" reading
takes ፈታዊሃ as ፈታዊ "interpreter" (+ -ሃ); every published translator
instead reads ፈታዊ from ፈተወ "to love, desire" — "lover" — and reads the
whole phrase as "lover of evil". No translator treats ለእኪይ as a name,
and nothing in the verse wants one: the man is already named (ጺሩጻይዳን).

### Evidence

- **Dillmann n5808, እኩይ** "malus, vilis…" — its feminine **እኪት** is used
  substantively for "evil" throughout the entry's citations (እኪት፡ ኀሳር
  "evil affliction", Sir 5:14; እኪተ፡ መዋዕል "evil day", 1 Reg 1:15). The
  lexeme እኪት "evil" is attested.
- **The engine's parse is indeed coincidental**, as the bulk run suspected:
  the only Dillmann body hits for እኪይ are substrings — እኪይት, the rare
  feminine of እኩይ named inside n5808 itself, and እከዪሃ (Sir 25:17)
  inside n6924 (ዐለወ). Neither supports a stem እኪየ.
- **A second witness spells the word ለእኪት.** The bookofscribes.com
  edition — translated from this same LIT1819 text, corrected word by word
  against the Bible Society of Ethiopia printing — prints its corrected
  text of 1:1 with **ለእኪት** and expressly gives the church text's
  (our witness's) reading as ለእኪይ beside it. Two printings of the same
  church text differ in exactly the final letter (ይ vs ት).
- **Translator consensus**: the phrase is rendered "a lover of evil"
  (Clear Text Editions; bookofscribes; legeverbum), "loved his sin"
  (Curtin), "he loved iniquity" (the EOTC translation at ambientbible.com),
  "he loved sin" (the Wikisource community translation, which absorbs the
  phrase into "he loved sin"). No rendering takes it as a name or as
  "interpreter".
- The Clear Text Editions verse-by-verse notes — which log every point
  where their base manuscript EMML 515, the Bible Society texts, or
  Horovitz diverge — have **no entry at 1:1** (their first 1 Meqabyan
  entry is the chapter heading, then 1:2): no witness they collated
  presented a difficulty at this word. EMML 515's own spelling is not
  quoted there, so this is attestation of untroubled transmission, not
  of its letters.
- Residual oddity, disclosed: the -ሃ on ፈታዊሃ is not explained by the
  "lover of evil" reading (or by any other); the translators uniformly
  absorb it. It does not touch ለእኪይ's own analysis (ለ + noun), but it
  is part of why the phrase resisted the passes.

### Analysis

*Attested:* the lexeme እኪት "evil" (Dillmann n5808); the reading ለእኪት
in a second printing of this very verse; the unanimous translator
tradition "lover of evil". *Inferred:* our witness's ለእኪይ is that same
word with the final letter written ይ for ት — a one-edit variant whose
target is the unique lexeme that fits the slot (no other one-edit
neighbour of ለእኪይ is a lexeme at all: the እኪየ stem is a substring
phantom). *Unknown:* a manuscript-grade collation of the variant — the
ለእኪት spelling reaches this dossier through a modern edition's reported
correction, not through a manuscript image or apparatus inspected here.

**Recommendation: "of evil" (the phrase: "a lover of evil") — MEDIUM,
top of the band.** Stronger than a context inference — there is a real
variant reading and a real lexeme — but the decisive witness is a printed
edition's variant reported secondhand, and the form itself has no lexicon
attestation, so it does not meet the HIGH bar as the discipline is
written. What would raise it: direct inspection of the Bible Society
printing (or EMML 515) at 1M 1:1 confirming ለእኪት as a witness reading
of this verse. A ruling accepts the ይ-for-ት variant on the printed
witness + translator consensus. The proper-name hypothesis is closed:
no evidence supports it.

---

## 3. ለኵ — 2M 1:3 (1 token) — ARTIFACT

### Occurrence

**2M 1:3** — ወሶበ አበሱ ደቂቀ እስራኤል ፈነወ ሎሙ ሞዓባዊ መቃቢስሃ ወቀተሎሙ
**ለኵ** ሎሙ በመጥባሕት
As written: "…and he killed them **ለኵ** for-them with the sword."
Rejoined: ወቀተሎሙ **ለኵሎሙ** በመጥባሕት — "and he killed them, **all of
them**, with the sword." The TEI confirms the split is in the witness
itself: the line writes ለኵ፡ ሎሙ with the word-divider between them
(LIT5840, ch. 1, l. 3) — the scribe split the word; it is not a
tokenization artifact of the project's build.

### Bulk-run record

Candidate: a 51-member one-edit target list (ለ, ለለ, ለኵሉ, ለኵሎሙ-class
spellings, etc.). Missing: "no UNIQUE one-edit target; no segmentation
or root resolution." The bulk run had no artifact route for this shape;
the split-word analysis is this dossier's.

### Evidence

- **Dillmann n5982, ኵሉ**: the suffixed forms are documented in the
  entry — "Pl. m. ኵሎሙ" — i.e. **ኵሎሙ "all of them"** is a lexicon form,
  and ለኵሎሙ is its ordinary dative.
- **The rejoined form occurs whole 7× in the corpus**: 1M 5:18; 21:20;
  30:16; 34:18; 2M 12:3 ("ወከማሁ አጠፍዖሙ ለኵሎሙ እለ ይገብርዋ ለእኪት" — the
  same verb-object frame, destroyed them, all of them); 3M 1:16; 8:9.
- As written, the verse does not parse: ለኵ is no lexeme (51 one-edit
  neighbours, none a word that fits), and the following ሎሙ "for them"
  dangles — the verb ቀተሎሙ already carries the object suffix -ኦሙ
  "them", so a second free dative has no construction. Rejoined, every
  word in the verse has a regular function.
- Same class as the batch-12 artifact መም + ህሩ = መምህሩ and the batch-13
  artifact ለመቅሠ + ፍቶሙ = ለመቅሠፍቶሙ, both ruled by Kit.

### Analysis

*Attested:* ለኵሎሙ as a corpus form (7×) and ኵሎሙ as a lexicon form
(n5982); the split in the witness's own word division. *Inferred:*
nothing beyond the rejoin itself. *Unknown:* nothing material.

**Recommendation: ARTIFACT — split-word: ለኵ + ሎሙ = ለኵሎሙ, "all of
them" — HIGH (identification).** On a ruling, ለኵ's row takes the
artifact text (route `kit_ruling_artifact`, the batch-12/13 pattern).
Note the asymmetry with batch 13: there the tail ፍቶሙ had no other
occurrence, so its row flipped too; here the tail ሎሙ is a genuine form
with 80 other tokens, and its row stays untouched — only this one token
is the artifact's tail. Adjacency: ለኵሎሙ itself (7 tokens) and ኵሎሙ
(10 tokens) are both still unglossed in the layer despite n5982 — a
segmentation-obvious pair (ለ + ኵሎሙ; ኵል + -ኦሙ) whose resolution is
separate from this artifact.

---

## 4. ለውለደ — 3M 9:14 (1 token)

### Occurrence

**3M 9:14** — ወኵሎ በረከታተ ወፍግዓ ወጽጋባተ ዘይጼጉ እግዚአብሔር **ለውለደ**
ሰብእ ከመ ይጽገቡ ወያእኵትዎ ለእግዚአብሔር ለዘወሀቦሙ እምፍሬሃ ለምድር
"And all the blessings and gladness and satisfactions with which God
blesses **the children of men**, so that they are satisfied and thank
God, who gave them from the fruit of the earth." The plural verb ይጽገቡ
"they are satisfied" and the suffix -ኦሙ in ለዘወሀቦሙ "who gave them"
both refer back to the phrase's referent — plural "children".

### Bulk-run record

Candidate: "one-edit target(s): ለውለወ, ለውሉደ, ትውለደ, አውለደ". Missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution."

### Evidence

- **Dillmann n6436, ወልድ** "son": plural ውሉድ; the construct phrase
  family is cited throughout the entry (ወልደ እጓለ እምሕያው "son of man",
  Matt 11:19, etc.). The construct plural **ውሉደ** is the regular form.
- **The exact phrase occurs in the corpus spelled ለውሉደ ሰብእ**: 2M 21:22
  — "…ወእምኵሉ ዘኢይደሉ **ለውሉደ ሰብእ** ከመ ይግብርዎ" ("…and from everything
  that is not fitting **for the children of men** to do"). Same
  preposition, same construct, same head noun ሰብእ.
- ውሉደ standalone occurs 3× (2M 5:1; 2M 21:8; 3M 3:9). **ውለደ occurs
  0×** anywhere in the corpus, and in no Dillmann headword or body (the
  one body hit is inside the verb entry n6431 አውለደ, a verb form, not
  this noun).
- The difference is one letter: ለ (4th order) for ሉ (2nd order) in the
  second syllable — a vowel-order variant, not in the proven fold classes.
- The other three one-edit targets cannot stand in the slot: ትውለደ and
  አውለደ are verb forms (a verb cannot follow ለ as the head of a noun
  phrase before ሰብእ, and the verse's plural resumptives need the noun);
  ለውለወ is no lexeme.

### Analysis

*Attested:* the lexeme and its construct plural ውሉደ (n6436); the whole
phrase ለውሉደ ሰብእ at 2M 21:22. *Inferred:* ለውለደ is that phrase with
the construct spelled ውለደ. *Unknown:* any attestation of the spelling
ውለደ itself.

**Recommendation: "to the children of men" — MEDIUM.** The phrase-level
doublet at 2M 21:22 is strong — same phrase, same construction — but it
is a different verse, so it is not the discipline's same-verse doublet,
and Route F uniqueness fails formally (four targets, three excluded by
syntax and agreement rather than by the variant space itself). A ruling
accepts the ለ-for-ሉ vowel-order spelling. Adjacency: ለውሉደ (2M 21:22)
and ውሉደ (3×) are themselves still unglossed in the layer — their
resolution is segmentation-obvious once the stem is glossed, but it has
not been done.

---

## 5. ለውዘ — 1M 8:32 (1 token)

### Occurrence

**1M 8:32** — … ወእምውስተ ዕፀውኒ ለእመ ተክልከ በለሰ ቦኑ ይበቍልኑ **ለውዘ**
ወለእመ ተከልከ ገውዘ ይበቍልኑ ለከ ወይነ
"…if you plant a balsam, will **an almond** sprout? And if you plant a
nut tree, will a vine sprout for you?" — a sowing parable of mismatched
outcomes. (The head of the verse is a separate crux, not in this batch;
the two conditional clauses are the form's whole environment.) ገውዘ in
the second clause is already glossed in the layer (route
`dillmann_body`, "nux, juglans").

### Bulk-run record

Candidate: "one-edit target(s): ለው, ለውሀ, ለውህ, ለውሕ, ለውዝ, ለዘ, ሐውዘ".
Missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution."

### Evidence

- **Dillmann n405, ለውዝ** — subst., "amygdalus arbor" (the almond tree;
  Heb. לוּז, Amharic ለውዝ). The entry **cites this very passage**: "እመ፡
  ተከልከ፡ በለሰ፡ ቦኑ፡ ይበቍል፡ ለከ፡ ለውዝ፡ Macc. f. 5" — "if you plant a
  balsam, will an almond sprout for you, Maccabees f. 5" (= this verse).
- **Dillmann n8551, ገውዝ** cites the verse's second half from the same
  passage — "እመ፡ ተከልከ፡ ገውዘ፡ ይበቍልኑ፡ ወይን፡ Macc. f. 5" — and there
  Dillmann's witness spells the nut tree **ገውዘ**, with the final -e,
  exactly as our witness does. Our witness carries the same -e spelling
  on both tree names (ገውዘ … ለውዘ); Dillmann's carries it on one.
- The difference between our ለውዘ and the headword ለውዝ is the final
  syllable's vowel order only (ዘ, 1st order, for ዝ, 6th order) — the
  same spelling class the layer already accepted at this very verse
  when it glossed ገውዘ from the ገውዝ entry.
- The other six one-edit targets are not lexemes that fit a planting
  parable (ለው, ለውሀ/ሀ/ሕ fragments; ለዘ "to this"; ሐውዘ unattested).

### Analysis

*Attested:* the lexeme ለውዝ "almond tree" (n405), attested **from this
passage**; the -e final spelling in Dillmann's own citation of the
paired word in the same verse. *Inferred:* nothing beyond identifying
our spelling with the cited word. *Unknown:* nothing material — the
residual is the single final-letter vowel order, disclosed.

**Recommendation: "an almond tree" — HIGH**, with the spelling caveat
stated: the headword is ለውዝ and our witness writes ለውዘ. This is the
ሃይትዌዳዕ shape (lexicon cites the verse; the witness's spelling differs
in one syllable) — except that here the differing syllable is a vowel
order, and the same verse in Dillmann's citation already shows that
spelling behaviour on the paired word.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ለነገሦት | 2M 18:13 | "for the kings" | MEDIUM |
| 2 | ለእኪይ | 1M 1:1 | "of evil" (phrase: "a lover of evil") | MEDIUM (top of band) |
| 3 | ለኵ | 2M 1:3 | ARTIFACT: ለኵ + ሎሙ = ለኵሎሙ, "all of them" | HIGH (identification) |
| 4 | ለውለደ | 3M 9:14 | "to the children of men" | MEDIUM |
| 5 | ለውዘ | 1M 8:32 | "an almond tree" | HIGH |

Plus the adjacency flag at the head of this file: **ነገሥት's live gloss
is a wrong ʾAǧam encyclopedia excerpt** (26 tokens) — a live error of the
batch-13 class, on item 1's own target lexeme, awaiting a repair ruling.
No holds in this batch: all five forms carry a recommendation.
