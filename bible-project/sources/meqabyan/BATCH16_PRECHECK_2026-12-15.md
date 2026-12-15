# Batch 16 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 15, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 16 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order, skipping every form already
glossed in the live layer (verified read-only against `bible_v2.db`,
`mode=ro`), every form presented in batches 12–15, and the standing holds
ለሌ (ruled by Kit 2026-12-15 to stay unresolved until a manuscript spelling
surfaces — not re-offered), ለሌሎሙ and ለታልየ. The walk passes **45 settled,
presented or held forms** (37 already glossed, the 3 holds, and batch 15's
five presented forms ለዓቅብት, ለፍልፎ, ሉሙ, ሉብኦ, ሊለ) and lands on:
ላህያተ, ላሌሆሙ, ላቱ, ሌሁ, ሌዋውያኒሆሙ — all one-token forms, all currently
null-gloss in the layer (four `unresolved`; ሌዋውያኒሆሙ carries a null-gloss
`segmentation` row). Live glossed totals verified before the walk:
**3,525 forms / 10,766 tokens**, matching the post-batch-14 record.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited; DillmannData-derived evidence carries its CC BY-SA-NC 4.0 term);
the corpus itself (`bible_v2.db`: `meqabyan_words` + `verses` + `meqabyan_gloss`,
read-only); the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness
transcriptions, no apparatus); the Wikisource community translation
(CC BY-SA 4.0) consulted as evidence of how a reader has taken a phrase,
cited as such, never copied into the corpus (for 1 Meqabyan it covers only
Ge'ez chs 1–7; its 2 Meqabyan verse numbering drifts from the grid — both
disclosed where used).

---

## ⚠ Live-error flags — wrong live glosses on target/adjacent forms (verified read-only)

This batch, unlike batch 15, **does** carry the batch-13/14 flag class, in
three clusters. Every row below was re-read from the live DB in this pass;
all carry non-null glosses, so any correction Kit orders **replaces** an
existing gloss and changes no totals. Repair is a ruling-batch matter, not
part of this pre-check.

1. **Item 4's head fragment ዘበአምሳ** (1 token, its only occurrence) carries
   a live gloss from Dillmann n4464: "inus., i.q. ኀበዘ … amh. አምሳ: panis
   species" — **a species of bread** (route `segmentation`, parse
   ዘ+በ+አምሳ). Item 4 shows the form is the head of a split word
   (ዘበአምሳ + ሌሁ = ዘበአምሳሌሁ, "in his likeness"); the bread gloss is a
   misparse wearing a gloss, exactly the ፍቶሙ/ነገሥት class.
2. **The "in his image and likeness" formula family** (5 forms, 13 tokens),
   all in creation contexts parallel to በአርአያሁ "in his image":
   ወበአምሳሌሁ (3 tokens) glossed from n1272 **ምሳሌ "parable"** (parse
   ወ+በ+አ+ምሳሌሁ); ወበአምሳሊሁ (4 tokens) glossed from n10070 **ፊደል
   "letter of the alphabet"**; በአርአይሁ (1 token, item 4's verse) glossed
   from n2240, the verb አርአየ **"to show"**; በአርአያሁ (4 tokens) and
   ወበአርአያሁ (1 token) glossed from n194, the **"create/form"** entry.
   The noun is አርአያ "image, likeness" (n2248) and አምሳል "likeness"
   (n1269); none of the five live glosses is a gloss of the form it sits on.
3. **Item 5's verse and family** (5 forms, 7 tokens): ወመላእክቲ (1 token,
   in item 5's verse, between "their Levites" and "their scribes") glossed
   from n8547 **ጎር "neighbour, sojourner"**; its kin ወመላእክቲሁ (1) carries
   the same neighbour text, መላእክቲሁ (3) is glossed from n9560 "to justify",
   ለመላእክቲሁ (1) from n907 "to think, imagine"; and ለሌዋውያን (1 token,
   1M 14:17, "he commanded **the Levites**") is glossed from n2276
   **ምርካብ "wages, gain"** — the form merely occurs inside that entry's
   citation (ምርካቦሙ ለሌዋውያን, 2 Esr 23:5).

Unglossed-but-attested adjacencies (omissions, not errors) are noted inside
each dossier.

---

## 1. ላህያተ — 3M 1:7 (1 token)

### Occurrence

**3M 1:7** — ወሶበ አርእዮሙ ንዋየ ዓለም አስሕት ልቦሙ እምፍኖት ርትዕት ወሶበ
አርእዮሙ **ላህያተ** አንስተ ወደናግለ ወበእላንቱኒ አግኅሦሙ እምፍኖት ርትዕት
"And when I show them the goods of the world, I mislead their hearts from
the straight path; and when I show them **ላህያተ** women and virgins, by
these too I draw them away from the straight path." Satan's speech, a list
of his lures (wealth, women, jewels, fine clothes in vv. 7–9). The TEI
(LIT5839, ch. 1, l. 7) writes the word whole: ላህያተ — no split in the
witness.

### Bulk-run record

Candidate: "one-edit target(s): ላህያ, ላህያት". Missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root resolution."

### Evidence

- **Dillmann n212, ላሕይ** — part./adj., fem. ላሕይት, "nitidus, pulcher,
  speciosus, venustus" (beautiful, comely); the entry cites the feminine
  plural **ላሕያት**: ደናግል ላሕያት "beautiful virgins" (Am 8:13; Hen 6:1).
  The lexeme and its fem. pl. are attested; the noun "beauty" is n215.
- **The corpus spells this lexeme with ህ throughout — never ሕ.** ላህይት
  (2 tokens, 1M 19:2–3) is already glossed in the layer from n212 by the
  orthographic fold (route `fold_dillmann`); ላህያት occurs 3×; ላህዮሙ
  "their beauty" 5×; ላህይነ 2×; ላህይክሙ 1×; ላህየ 1×. Zero tokens of any
  ላሕ- spelling occur in books 93–95. ሕ→ህ is the proven fold class
  ሐ/ኀ→ሀ (batch 14, item 1), so ላህያተ = ላሕያተ under a proven fold — no
  unproven substitution is being asked for.
- **The phrase itself occurs in the corpus in the absolute form:**
  ላህያት አንስተ "beautiful women" at 3M 2:5 and 3M 2:6 (the vice list —
  "by the sight of beautiful women of this world…"), and ለአንስት ላህያት at
  2M 19:1. Our form is that fem. pl. in the construct state before አንስተ:
  plural -ት → construct -ተ is the regular alternation (cf. አምሳላተ እንስሳ
  "images of animals", Sap 13:10, cited in n1269; ሆህያተ ፊደል, n2), and
  Dillmann n214 records a construct of this very adjective (ላሕይተ, fem.
  sg., at Gen 12:11).
- The exact construct spelling ላሕያተ is **not** attested in Dillmann: zero
  standalone occurrences in the entry bodies. Of the bulk targets, ላህያ
  is not a form (0 corpus tokens, no lexeme); ላህያት is the absolute plural
  above.
- **Translator evidence**: the Wikisource rendering reads "when I show
  them beautiful and attractive daughters" — a reader taking the phrase
  as "beautiful women", consistent with the analysis; no independent
  parse of the letters.

### Analysis

*Attested:* the lexeme ላሕይ "beautiful" with fem. pl. ላሕያት (n212); the
corpus's uniform ህ-spelling of the lexeme, already fold-glossed at ላህይት;
the phrase ላህያት አንስተ twice in this book. *Inferred:* ላህያተ is the
construct of that plural before አንስተ. *Unknown:* any attestation of the
exact construct spelling.

**Recommendation: "beautiful (fem. pl.)" — MEDIUM, top of the band.** The
stem is first-hand attested, the spelling difference is a proven fold, and
the phrase doublet stands in the same book. What keeps it below HIGH: the
exact construct form is unattested in the lexicon, and construct -ተ is not
in the project's proven affix inventory, so the stem+affix route cannot be
claimed at HIGH under the discipline. A ruling accepts the construct
analysis. Adjacency omissions: ላህያት itself (3 tokens), አንስተ (4 tokens)
and ወደናግለ/ደናግል are all still unglossed.

---

## 2. ላሌሆሙ — 1M 1:7 (1 token)

### Occurrence

**1M 1:7** — ወሤመ **ላሌሆሙ** ገነውተ አማልክት
"And he appointed **ላሌሆሙ** priests of the gods." The subject is the king
ጺሩጻይዳን of v. 1, who sacrifices to his many idol-gods day and night
(vv. 2, 6); v. 8 goes on to the priests eating the defiled sacrifice
themselves. The TEI (LIT1819, ch. 1, l. 7) writes ላሌሆሙ whole — no split
in the witness.

### Bulk-run record

Candidate: "one-edit target(s): ላእሌሆሙ, ላኳሆሙ, ላዐሌሆሙ, ላዕሆሙ,
ላዕሌሆሙ". Missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution."

### Evidence

- **Dillmann n416, ላዕለ** — "praep. frequentissima … super, supra"; pronoun
  suffixes attach through ê (ላዕሌየ, ላዕሌከ…), and the entry gives the
  authority sense expressly: "de imperio in alios … ተሠይመ ላዕለ" (to be
  appointed over). The suffixed form ላዕሌሆሙ "over them" is attested
  72× as a standalone token in Dillmann's entry bodies, and **19× in this
  corpus** (currently unglossed — an omission, see below); ላዕለ itself
  (45 corpus tokens) is glossed in the layer from n416.
- **The exact collocation is attested**: Dillmann n1951 (ሤመ, "constituere,
  praeponere, praeficere", with ለ or ላዕለ for the person set over) cites
  **ሤመ ላዕሌሆሙ** መንፈሰ ቅዱሰ (Jes 63:11). Our verse is that construction:
  ሤመ + ላዕሌሆሙ + ገነውተ አማልክት, and ገነውተ አማልክት "priests of the
  idols" is itself the exact phrase cited in n8496 (ገናዊ, pl. ገነውት,
  "sacerdos idolorum": ገነውተ አማልክት, 3 Reg 12:30; 12:32; 13:2…); it is
  glossed in the layer from that entry.
- ላሌሆሙ differs from ላዕሌሆሙ by the **deletion of ዕ** and nothing else.
  Guttural deletion is **not** in the proven fold classes (ዐ→አ is a
  substitution fold; no deletion is proven). The spelling ላሌሆሙ is
  attested nowhere else: no Dillmann headword, zero standalone body
  occurrences, and it is the corpus's only ላሌ- form (against 45 ላዕለ and
  66 suffixed ላዕሌ- tokens).
- The one real competitor, **ለሊሆሙ "themselves"** (n180; 6 corpus tokens,
  including vv. 8–9 of this very passage, of the priests eating), is
  eliminated twice over: it differs in two vowel orders, not one letter;
  and as an apposition to the subject it would need a plural subject —
  the subject here is the singular king, and "he appointed themselves
  idol-priests" is not a sentence. The other four bulk targets occur
  nowhere (0 corpus tokens, no lexeme).
- **Translator evidence**: Wikisource (which covers 1M chs 1–7) reads
  "He appointed priests who served his idols" — the ላሌሆሙ phrase is
  absorbed without a parse; consistent with an appointment construction,
  no independent gloss.

### Analysis

*Attested:* ላዕሌሆሙ "over them" (n416, 19 corpus tokens); the ሤመ +
ላዕሌሆሙ appointment construction (n1951); ገነውተ አማልክት (n8496).
*Inferred:* ላሌሆሙ is ላዕሌሆሙ with ዕ unwritten — "he appointed over
them priests of the gods". *Unknown:* any attestation of the ዕ-less
spelling, and a proven mechanism for the deletion.

**Recommendation: "over them" — MEDIUM, top of the band.** The target is
unique among real forms, the construction is lexicon-cited in this exact
shape, and the competitor is grammatically impossible. Below HIGH because
the ዕ-deletion is outside the proven folds and the spelling is
unattested; a second witness spelling ላዕሌሆሙ here would raise it. A
ruling accepts the ዕ-less spelling. Adjacency omissions: ላዕሌሆሙ
(19 tokens), ወሤመ (3) and አማልክት (6) are still unglossed.

---

## 3. ላቱ — 2M 11:12 (1 token)

### Occurrence

**2M 11:12** — ወበእንተዝ ይቤሎሙ እግዚአብሔር ለሙሴ ወለአሮን አስተጋብዑ
መዓጥኒሆሙ ውስተ ደብተብራ ወይኩን ለቤትየ ግበሪሃ ወኵሉ ዘሠራዕኩ **ላቱ**
እምአፍኣ እስከ ውሥጥ
"And therefore the Lord said to Moses and Aaron: Gather their censers into
the tabernacle, and let it be an instrument for my house, and everything
that I ordained **ላቱ**, from outside to inside." The Korah censers
(vv. 8–11): the bronze censers are to become part of the tabernacle's
furnishing, with all its ordained equipment. The TEI (LIT5840, ch. 11,
l. 11 — its numbering runs one behind the grid here) writes ላቱ whole.
(ደብተብራ in this verse is already variant-ruled to ደብተራ in the layer.)

### Bulk-run record

Candidate: a 46-member one-edit target list (ሉቱ, ላ, ላሀ, ላህ, ላለ, ላላ,
ላሐ, ላሑ, ላሓ, ላሕ, ላሖ, ላሚ, ላማ, ላም, ላሰ, ላቀ, ላባ, ላቲ, ላን, ላከ, ላኳ,
ላኴ, ላዊ, ላዕ, ላይ, ላጠ, ላፈ, ሎቱ, ሕቱ, ሙቱ, ሞቱ, ሽቱ, ቈላቱ, በቱ, ቢቱ,
ቤቱ, ቦቱ, ቱ, ንቱ, እቱ, ኮቱ, ኵቱ, ዛቱ, ዝቱ, ፍቱ, ፯ቱ). Missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution."

### Evidence

- **Dillmann n144, ለ** gives the suffixed paradigm expressly: ሊተ, ለከ,
  ለኪ, **ሎቱ** (3ms), **ላቲ** (3fs), ለነ, ለክሙ, ለክን, ሎሙ, ሎን. ላቱ is
  neither member of the paradigm: it has the ላ- of the feminine and the
  -ቱ of the masculine. It is attested nowhere as a standalone form — no
  headword, and its single Dillmann body hit is a substring inside n5609
  (አባል); this is its only corpus token.
- Both paradigm neighbours are real and frequent: **ሎቱ "to/for him"**
  occurs 24× in the corpus and 253× standalone in Dillmann's bodies;
  **ላቲ "to/for her"** 1× in the corpus (1M 35:6) and 41× in the bodies.
  ላቱ is one vowel-order edit from each (ላ for ሎ; ቱ for ቲ).
- The slot wants a dative pronoun resuming the tabernacle/house: "all
  that I ordained **for it**". The antecedent's gender does not settle
  the fork: ደብተራ is feminine (n7989, "subst., fem."; the verse's own
  ግበሪሃ "its work" carries the feminine suffix, and v. 13 has ለቅድስት
  ደብተራ), which points to ላቲ; but ለቤትየ "for my house" stands in the
  same clause, and a masculine resumptive (ሎቱ) is equally one edit
  away. **The English gloss is the same on either fork: "for it".**
- The remaining 44 bulk targets are non-forms, fragments, or
  wrong-category words; none can stand as the dative complement of
  ዘሠራዕኩ "that I ordained" (ሠርዐ, n1800, "instituere, statuere" — the
  verse's ዘሠራዕኩ is glossed in the layer from that entry).
- **Translator evidence**: the Wikisource rendering (its [11] = grid
  11:12; numbering drift disclosed) reads "let them be an instrument for
  My Dwelling, for which I have prepared everything from the outside to
  the inside" — the dative sense "for it/which" is taken, the gender
  question is not separable from the rendering.

### Analysis

*Attested:* the paradigm ሎቱ / ላቲ (n144) and both forms' corpus
presence. *Inferred:* ላቱ is one of them with a vowel order swapped, the
dative complement of "ordained" — "for it". *Unknown:* which member of
the paradigm the scribe meant; any attestation of the ላቱ spelling.

**Recommendation: "for it" — MEDIUM.** The batch-15 ሉሙ shape: a
vowel-order variant of an attested pronoun, selected by syntax out of a
formally non-unique target set — with the disclosed fork that the target
may be ሎቱ or ላቲ, a fork the gloss does not depend on. Route F
uniqueness fails on paper; the selection is grammatical, not
attestational. A ruling accepts the ላቱ spelling as written. Adjacency
omissions: ሎቱ (24 tokens) and ላቲ (1) are themselves still unglossed,
as are ግበሪሃ (2) and ለቤትየ (1).

---

## 4. ሌሁ — 3M 9:28 (1 token) — ARTIFACT

### Occurrence

**3M 9:28** — ወይፈትን ልበ ወኵልያተ እስመ ለሊሁ ዘገብሮ ለሰብእ በአርአይሁ
ዘበአምሳ **ሌሁ** ከመ ይኩን ለስብሐቲሁ ወከመ ያእምሩ አምልኮተ ዚአሁ…
"And he tries the heart and the reins, for he himself made man in his
image, ዘበአምሳ **ሌሁ**, that he might be for his glory and that they
might know his worship…" The creation formula "in his image and
likeness" (Gen 1:26–27). The TEI (LIT5839, ch. 9, l. 28) shows the split
is in the witness itself: በአርአይሁ፡ **ዘበአምሳ፡ ሌሁ** — the scribe wrote
the word-divider between ዘበአምሳ and ሌሁ.

### Bulk-run record

Candidate: a 24-member one-edit target list (ሁ, ሌ, ሌሙ, ሌም, ሌሳ, ሌቀ,
ሌብ, ሌተ, ሌት, ሌዊ, ሌጠ, ሌጣ, ርሁ, ሲሁ, ቆሁ, ቦሁ, ትሌሁ, ናሁ, አሁ, እሁ,
ካሁ, ዊሁ, ጽሌሁ, ፴ሁ). Missing: "no UNIQUE one-edit target; no segmentation
or root resolution." The bulk run had no artifact route for this shape;
the split-word analysis is this dossier's.

### Evidence

- **Neither fragment is a word.** ሌሁ: no Dillmann headword, zero
  standalone occurrences in the entry bodies (its body hits are all
  substrings inside longer words, e.g. ላዕሌሁ), and this is its only
  corpus token. ዘበአምሳ: likewise only this token — and it currently
  carries the wrong live gloss "a species of bread" (n4464; see the head
  flag). As written, "in his image, ዘበአምሳ ሌሁ" has no second member
  for the formula.
- **The rejoined form is the corpus's creation formula.** አምሳል,
  Dillmann n1269 — "similitudo" (Gen 1:11; 1:26; 1:27), construct
  አምሳለ, cited in the entry as በአምሳለ ዚአሁ "in his likeness"
  (Sir 17:3). With the 3ms suffix through ê (the ላዕሌሁ pattern):
  አምሳሌሁ "his likeness". The whole form **ወበአምሳሌሁ** occurs 3× in the
  corpus, each time completing this exact formula: በአርአያሁ ወበአምሳሌሁ
  "in his image and in his likeness" (1M 27:11; 2M 14:10; 3M 5:1), with
  the spelling variant ወበአምሳሊሁ 4× more (1M 5:40; 27:14; 2M 21:25;
  3M 4:14). Our verse's በአርአይሁ is the same first member with ይ for ያ.
- Rejoined, every word in the verse has a regular function: ዘገብሮ
  ለሰብእ በአርአይሁ ዘበአምሳሌሁ — "who made man in his image, in his
  likeness" — the relative ዘ- carrying the second member, exactly as
  the formula requires.
- Same class as batch 15's ሊለ (አክ + ሊለ = አክሊለ) and the batch-12/13/14
  artifacts, all ruled by Kit: a word split by the witness's own
  divider, neither fragment a lexeme, the rejoined form attested and
  occurring whole in the corpus.

### Analysis

*Attested:* አምሳል "likeness" (n1269, Gen 1:26–27; construct and
በአምሳለ ዚአሁ cited in the entry); ወበአምሳሌሁ occurring whole 3× in this
formula; the split in the witness's own word division. *Inferred:*
nothing beyond the rejoin itself (the ዘ- for ወ- prefix is the verse's
own relative, already written). *Unknown:* nothing material.

**Recommendation: ARTIFACT — split-word: ዘበአምሳ + ሌሁ = ዘበአምሳሌሁ, "in
his likeness" — HIGH (identification).** On a ruling, ሌሁ's row takes the
artifact text (route `kit_ruling_artifact`, the batch-12/13/15 pattern).
Note the batch-13/15 asymmetry, not the batch-14 one: the head fragment
ዘበአምሳ, like ፍቶሙ and አክ, has its **only** occurrence here, so its row
would take the artifact text too — **replacing** its wrong live "bread"
gloss (no totals change for that row; see head flag 1). Adjacency:
አምሳለ (7 tokens) and አምሳሊሁ (1) are still unglossed; the formula
family's wrong live glosses are head flag 2.

---

## 5. ሌዋውያኒሆሙ — 1M 14:7 (1 token)

### Occurrence

**1M 14:7** — እመሂ **ሌዋውያኒሆሙ** ወመላእክቲ ወጸሐፍቲሆሙ ኵሎሙ
ይትዓደዉ ትእዛዘ እግዚአብሔር
"Whether **their Levites**, and their angels(?) and their scribes — all
of them transgress the commandment of the Lord." The indictment of
Israel (vv. 5–6: they did not walk as Abraham, Isaac and Jacob; young
and old alike unkept), running through every estate of the people. The
TEI (LIT1819, ch. 14, l. 6 — its numbering runs one behind the grid
here) writes ሌዋውያኒሆሙ whole. (ወመላእክቲ in this verse carries a wrong
live gloss — head flag 3; its own analysis is not this dossier's.)

### Bulk-run record

Candidate: "their Levites". Missing: "ሌዋውያን 'Levites'; the -ኢ- link
vowel before the suffix is not in the proven inventory."

### Evidence

- **Dillmann n404, ሌዋዊ** — "n. peregr. Levita … Pl. **ሌዋውያን** vel
  ሌዋዊያን, creberrime in Bibliis, Levitae". The plural stem is
  first-hand attested; the singular ሌዋዊ occurs in the corpus (2M 21:16)
  and is glossed in the layer from n404.
- **The form recurs in the corpus**: ወሌዋውያኒሆሙ at 2M 10:17 — "they
  carried off their kings, with their prophets **and their Levites**"
  (ምስለ ነቢያቲሆሙ ወሌዋውያኒሆሙ) — the same suffixed form with ወ-, in a
  parallel estate-list, currently unresolved. The bare plural ሌዋውያን
  occurs at 2M 11:5 (ደቂቀ ሌዋውያን, "children of the Levites", of Korah's
  sons), currently unglossed.
- The analysis is ሌዋውያን + -ኢ- link vowel + -ሆሙ "their". The link
  vowel is the one unproven piece — the same gap the bulk run recorded
  for ካህናቲሆሙ "their priests" (1M 28:38, still in the medium list) and
  the same gap Kit accepted by ruling at batch 7 for አጋንንቲከ "your
  demons" and ወአጋንንቲሁ "and his demons", where the plural stem itself
  was additionally unattested in Dillmann. Here the stem is attested.
  The same link shape stands in this very verse: ወጸሐፍቲሆሙ "and their
  scribes" (ጸሐፍት + -ኢ- + ሆሙ).
- No competing parse exists: no other stem, name, or segmentation of
  ሌዋውያኒሆሙ is available in Dillmann or the corpus, and the estate-list
  slot (Levites / angels / scribes, all transgressing) admits only the
  Levite reading.

### Analysis

*Attested:* ሌዋዊ, pl. ሌዋውያን "Levites" (n404); the suffixed form
recurring at 2M 10:17; the -ኢ- link shape in the same verse
(ወጸሐፍቲሆሙ). *Inferred:* the link-vowel analysis of this token.
*Unknown:* a proven-inventory warrant for the -ኢ- link vowel — the
standing gap, accepted by ruling in the batch-7 parallels.

**Recommendation: "their Levites" — MEDIUM, top of the band.** Attested
stem, recurring form, no competitor; below HIGH solely on the
link-vowel inventory gap, exactly as the bulk record states. A ruling
accepts the -ኢ- link analysis (and would presumably carry
ወሌዋውያኒሆሙ at 2M 10:17 with it as a separate form). Adjacency
omissions: ሌዋውያን (1 token), ወሌዋውያኒሆሙ (1) and ወጸሐፍቲሆሙ (1,
null-gloss variant row) are unglossed; the verse's wrong live gloss on
ወመላእክቲ and the ለሌዋውያን "wages" gloss are head flag 3.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ላህያተ | 3M 1:7 | "beautiful (fem. pl.)" | MEDIUM (top of band) |
| 2 | ላሌሆሙ | 1M 1:7 | "over them" | MEDIUM (top of band) |
| 3 | ላቱ | 2M 11:12 | "for it" (fork ሎቱ/ላቲ, gloss unaffected) | MEDIUM |
| 4 | ሌሁ | 3M 9:28 | ARTIFACT: ዘበአምሳ + ሌሁ = ዘበአምሳሌሁ, "in his likeness" | HIGH (identification) |
| 5 | ሌዋውያኒሆሙ | 1M 14:7 | "their Levites" | MEDIUM (top of band) |

All five forms carry a recommendation; there is no honest-hold item in
this batch. If all five settle as recommended: **3,525 → 3,530 forms,
10,766 → 10,771 tokens** (+5/+5; every batch form is one token with a
null gloss). Item 4's head fragment ዘበአምሳ would additionally take the
artifact text, **replacing** its wrong live "bread" gloss — no count
change. The further live-error flags at the head of this file (the
image/likeness formula family, 5 forms / 13 tokens; item 5's verse and
family, 5 forms / 7 tokens) are likewise replacement-only if Kit orders
their correction; none is part of this batch's five.
