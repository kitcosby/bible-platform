# Batch 17 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 16, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 17 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order, skipping every form already
glossed in the live layer (verified read-only against `bible_v2.db`,
`mode=ro`), every form presented in batches 6–16, and the standing holds
ለሌ (ruled by Kit 2026-12-15 to stay unresolved until a manuscript spelling
surfaces — not re-offered), ለሌሎሙ, ለታልየ and ሉብኦ. The walk passes **50
settled, presented or held forms** (46 already glossed, and the 4 holds) and
lands on: ልብኩ, ልኖሙ, ሐመልሚላተ, ሐመደወ, ሐማደ — all one-token forms, all
currently null-gloss with route `unresolved` in the layer. Live glossed totals
verified before the walk: **3,535 forms / 10,776 tokens**, matching the
post-batch-16 record.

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
Ge'ez chs 1–7; its 2 Meqabyan verse numbering drifts from the grid — the
2M 18:2 match below is pinned by the phrase "will not rise", not by number).

---

## ⚠ Live-error flags — wrong live glosses on target/verse-mate forms (verified read-only)

This batch carries the batch-13/14/16 flag class in three places. Every row
below was re-read from the live DB in this pass; all carry non-null glosses,
so any correction Kit orders **replaces** an existing gloss and changes no
totals. Repair is a ruling-batch matter, not part of this pre-check.

1. **ሐመደ (16 tokens) — the noun "dust" wearing the homograph verb's entry.**
   Its live gloss (route `dillmann_headword`, entry n589) is the VERB ሐመደ
   "concrevit, congelata fuit" — "to congeal, freeze (of fluids)". The noun
   "dust, ashes" is a different headword, **n593 ሐመድ**, and ሐመደ is that
   noun's -e form (construct/accusative). All 16 corpus occurrences are
   nominal, without exception: "became dust" (ኮኑ/ኮነት ሐመደ — 1M 3:34;
   4:28; 5:13; 11:5; 3M 10:7), "will become dust" (ይከውን/ትከውን ሐመደ —
   2M 14:4; 14:5 ×2; 3M 4:36; 5:3), "sprinkled/threw dust on his/her head"
   (1M 15:9; 28:45; 28:46 — Esther; 2M 2:11), "wore dust" (2M 2:9),
   "brought forth earth, dust" (1M 8:16). Not one token can be read as the
   verb "congeal". Dillmann himself cites the -e form as the noun: n593
   gives "አውዐያ ለሀገር ወኮነት ሐመደ Jos. 8:28" ("he burned the city and it
   became ashes"). This is the target lexeme of items 4 and 5 below — both
   dossiers point at a row that is itself misglossed. (The absolute form
   ሐመድ, 11 tokens, is correctly glossed from n593.)
2. **በዕበደ (2 tokens: 1M 1:3; 1M 10:5) — a right parse wearing the wrong
   entry's text.** Its live gloss (route `segmentation`, recorded target
   ዕበደ) is the text of entry **n75, ህየንተ** "instead of, in place of,
   for" — a preposition entry that has nothing to do with this form. The
   parse itself is correct: በ + ዕበደ, the construct of ዕበድ "folly,
   madness" (glossed in the layer from its own entry, route
   `fold_dillmann`). Both occurrences are the same phrase: "በዕበደ ልቡ —
   in the folly of his heart" (1M 1:3, of the idolater king) and item 1's
   "በዕበደ ልብኩ — in the folly of my heart" (1M 10:5). The segmentation
   attached the wrong entry's text to a sound parse.
3. **ሰበዎተ (1 token, 3M 3:8) — a bulk variant ruling whose target cannot
   stand in its only verse.** It carries a Kit-blanket bulk-layer-2 variant
   gloss (route `kit_ruling_variant`, target ሰበክተ, entry n2733): the
   entry text of ሰባኪ "preacher" (Pl. ሰበክት "preachers"). But its sole
   occurrence is item 3's verse, where it is the object of ይትከሉ "so that
   they may plant" in the Eden-expulsion consolation (God gives Adam's
   sons growth from the garden's trees, "to plant them and be consoled by
   the fruit of the garden and the fruit of the earth", vv. 8–9).
   Preachers cannot be planted, and no seed/shoot lexeme of the spelling
   ሰበዎተ is attested in Dillmann (zero body hits; the nearest seed-word
   is ሰብል "ear of grain", n2681, a different spelling). Flagged as a
   question, in the posture of the earlier flags: the ruling's target and
   the verse do not meet, and no counter-gloss is proposed here — the word
   the verse needs is unattested in the sources checked. Item 3's own
   analysis does not depend on resolving it.

---

## 1. ልብኩ — 1M 10:5 (1 token)

### Occurrence

**1M 10:5** — ወሶበ ትሬኢ ውስተ መቃብር ኢይትረከብ ምልዓ እድ ሐመድ ወበአይቲ
ይትነሥኡ አዕፅምቲሆሙ ለምውታን ትብል ዘንተ **በዕበደ ልብኩ**
"And when you see in a grave — no handful of dust is found, and whence are
the bones of the dead taken up — you say this: **in the folly of my
heart**…" The memento-mori meditation of 1M 10: the viewer at the grave
quotes his own saying (v. 6 continues in quoted speech: "'The plant you
sowed will not sprout,' you say; 'it will sprout for you, you who sowed
it'"). The TEI (LIT1819, ch. 10) writes ልብኩ whole, at the end of the
line — no split in the witness.

### Bulk-run record

Candidate: "my heart". Missing: "ልብ 'heart' is attested, but -ኩ as a
nominal possessive is not in the proven inventory; demoted from Layer 3".

### Evidence

- **Dillmann n289, ልብ** — subst., "cor" (heart; also mind, will,
  counsel). The lexeme is first-hand attested; its suffixed forms in the
  entry's citations run ልብየ ("ኖሎት ዘከመ ልብየ", a shepherd after my
  heart), ልብከ, ልቡ, ልቦሙ. **ልብኩ occurs nowhere**: no headword, zero
  standalone occurrences in the entry bodies.
- **The corpus's regular spellings stand beside it**: ልብየ "my heart"
  (2 tokens) and ልብከ "your heart" (14 tokens) both occur — both still
  unglossed, omissions noted below. The writer of this token used neither.
- **The phrase frame is attested in this book with the regular suffix**:
  1M 1:3 "ወይመስሎ ለውእቱሰ **በዕበደ ልቡ** ከመ እሙንቱ…" — "it seems to
  him, **in the folly of his heart**, that they are…" (of the idolater
  king; the frame recurs at 1M 1:4 and 1:11 of the king's heart). At
  10:5 the same frame carries -ኩ, and the person is fixed by the speech
  situation: the saying is the meditator's own confession, quoted in the
  first person inside a second-person address (v. 6's ዘዘራዕከ "that you
  sowed" is the address frame, not the saying). A 2ms reading would need
  ልብከ, the spelling the corpus uses 14 times.
- No competing parse exists: ልብ + ኩ admits no other stem, name, or
  segmentation in Dillmann or the corpus, and the በዕበደ frame (flag 2)
  requires a suffixed "heart" noun to complete "in the folly of X's
  heart".

### Analysis

*Attested:* the stem ልብ (n289); the phrase frame በዕበደ ልብ- + suffix at
1M 1:3; the corpus's regular 1cs spelling ልብየ. *Inferred:* -ኩ here does
the 1cs possessive's work — "my heart". *Unknown:* any attestation of -ኩ
as a nominal possessive on this noun, or its place in the proven suffix
inventory — the bulk record's stated gap, unchanged.

**Recommendation: "my heart" — MEDIUM.** The batch-13 ለብስት shape: right
stem, first-hand attested; an ending outside the proven inventory; the
context (a quoted first-person saying, with the 2ms spelling available
and not used) fixes the person. A ruling accepts -ኩ as the 1cs nominal
suffix in this token. Adjacency omissions: ልብየ (2 tokens) and ልብከ
(14) are unglossed; the phrase-mate በዕበደ's wrong live gloss is flag 2.

---

## 2. ልኖሙ — 1M 1:13 (1 token)

### Occurrence

**1M 1:13** — ወበእንተሰ እለ ይትአመንዎሙ እለ **ሐመድ ልኖሙ** ደቂቀ እጓለ
እመሕያው እስመ ይበውዕ መንፈሰ ሰይጣን ዘያስሕቶሙ ውስተ ውእቱ ምስለ ጣዖቶሙ
ወይትናኣገሮሙ በከመ ፍትወተ **ልቦሙ**
"And as for those who trust in them — those whose **ልኖሙ** is dust,
children of men — because Satan's spirit enters them in that [image],
with their idols, and converses with them according to the desire of
**their hearts**." The idolaters of ch. 1, whom v. 12 has just said it is
fitting to call dead. The TEI (LIT1819, ch. 1) writes ልኖሙ whole.

### Bulk-run record

Candidate: "one-edit target(s): ልሳኖሙ, ልሶኖሙ, ልቦሙ, ልኮሙ, ሥኖሙ,
ስኖሙ, ኖሙ, ኪኖሙ, ኮኖሙ, ወኖሙ". Missing: "no UNIQUE one-edit target
(Route F requires uniqueness); no segmentation or root resolution."

### Evidence

- Two of the ten targets are real forms; the other eight occur nowhere
  (0 corpus tokens, no lexeme). **ልቦሙ "their hearts"**: 21 corpus
  tokens (still unglossed — an omission), including the tail of this
  very verse ("ፍትወተ ልቦሙ"); ልብ n289. **ልሳኖሙ "their tongues"**:
  ልሳን n257 (subst., "lingua"; Pl. ልሳናት; suffixed forms cited
  throughout the entry), 15 standalone occurrences in Dillmann's entry
  bodies, but 0 corpus tokens.
- **The collocation selects between them.** Dillmann n593 (ሐመድ, the
  verse's predicate noun) cites the exact phrase: "**ሐመድ ልቦሙ** —
  σποδὸς ἡ καρδία αὐτῶν, Jes. 44:20" ("their heart is ashes"). Isaiah 44
  is the Bible's idol-making satire, and its deceived idolater is the
  figure 1M 1 is built on; our verse predicates ሐመድ of the idolaters
  in the same construction. No comparable collocation ሐመድ + ልሳን is
  attested anywhere in the sources checked.
- **The chapter's drumbeat is the heart**: 1:3 "በዕበደ ልቡ" (in the folly
  of his heart), 1:4, 1:11 the same frame of the king, and ልቦሙ spelled
  in full five words after our form. A heart-reading is the chapter's
  own anthropology: the idolaters are dead because their hearts are
  dust.
- Against the heart-reading, honestly stated: the scribe writes ልቦሙ
  correctly later in this same verse, so ልኖሙ as ልቦሙ asks for a
  one-off ብ→ን substitution in the same breath — a substitution that is
  not a proven fold and not graphically motivated. The tongue-reading
  asks instead for a ሳ-deletion (ልሳኖሙ → ልኖሙ), also unproven. Neither
  mechanism is attested; the choice between the targets is made by the
  collocation and the chapter, not by the letters.
- **Translator evidence**: the Wikisource rendering (which covers 1M
  ch. 1) absorbs the phrase: "…wherein 'Adam children trust — whose
  reasoning was like unto ashes." The translator takes the slot as a
  reasoning-seat word (ልብ's semantic field) with ሐመድ as "ashes"; the
  rendering is loose throughout and is cited as weak, direction-only
  evidence.

### Analysis

*Attested:* both candidate targets as forms (ልቦሙ in the corpus,
ልሳኖሙ in the lexicon's bodies); the collocation ሐመድ ልቦሙ at Jes
44:20, cited inside this verse's own predicate noun's entry.
*Inferred:* ልኖሙ is ልቦሙ with ብ written ን — "their hearts are dust".
*Unknown:* the graphic mechanism; any attestation of the ልኖሙ spelling.

**Recommendation: "their hearts" — MEDIUM, top of the band.** Route F
uniqueness fails (two real targets), so it cannot grade HIGH; but the
target is not selected by context alone — it is selected by an attested
biblical collocation quoted in the lexicon entry of the verse's own
predicate noun, in the Bible's idolater passage, matching this chapter's
recurring heart-frame. The fork is disclosed: if the target were
ልሳኖሙ, the gloss would be "their tongues" — nothing in the sources
checked supports that collocation. A ruling accepts the ብ→ን spelling.
Adjacency omission: ልቦሙ itself (21 tokens) is still unglossed.

---

## 3. ሐመልሚላተ — 3M 3:8 (1 token)

### Occurrence

**3M 3:8** — ወሶበ አውፃዕካሆሙ በቅንዓት እምገነት ወሀቦሙ እግዚአብሔር እምዕፀ
ገነት **ሐመልሚላተ** ሰበዎተ ከመ ይትከሉ ወይትናዘዙ በፍሬ ገነት ወበፍሬሃ ለምድር
ዘወሀቦሙ እግዚአብሔር
"And when he had driven them out of the garden in jealousy, God gave
them, from the trees of the garden, **ሐመልሚላተ** ሰበዎተ, so that they
might plant them and be consoled by the fruit of the garden and by the
fruit of the earth that God gave them." The expulsion from Eden (3:7:
driven out, not distanced, but consoled on the earth); v. 9 repeats the
consolation by the garden's and the earth's fruit. The TEI (LIT5839,
ch. 3) writes ሐመልሚላተ whole. (The verse-mate ሰበዎተ's live gloss is
flag 3; this dossier's analysis does not depend on it.)

### Bulk-run record

Candidate: "one-edit target(s): ሐመልሚላት, ሐመልሚላን". Missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution."

### Evidence

- **Dillmann n535, ሐመልሚል** — adj., "viridis" (green), fem. ሐመልማል,
  Pl. ሐመልሚላን (m.), **fem. Pl. ሐመልሚላት**; cited of grass (Apoc 8:7),
  of green rods (Gen 30:37 — Jacob's peeled rods), of trees (Hez 20:47;
  **Macc. f. 23**), of a gem (Gen 2:12), of a horse (subflavus, Apoc
  6:8). The lexeme and its feminine plural are first-hand attested; the
  entry cites the adjective from a Maccabees manuscript, of trees.
- Our form is that feminine plural in the **construct state**:
  ሐመልሚላት → ሐመልሚላተ (plural -ት → construct -ተ, the regular
  alternation — cf. batch 16 item 1, ላህያተ, the construct of ላህያት,
  ruled by Kit). It stands in construct before the plural noun ሰበዎተ:
  "the green (ones) of the ሰበዎተ" — green growth given for planting.
  The exact construct spelling ሐመልሚላተ is attested nowhere as a
  standalone form: zero occurrences in Dillmann's entry bodies, and
  neither ሐመልሚላት nor ሐመልሚላን occurs in the corpus (0 tokens each).
- The bulk run's other target, ሐመልሚላን, is the masculine plural; its
  construct would be ሐመልሚላነ, not our form — the -ተ ending is the
  feminine plural's construct, so the formal target set reduces to the
  one feminine form, selected by the ending itself rather than by
  context.

### Analysis

*Attested:* the lexeme ሐመልሚል "green" with fem. pl. ሐመልሚላት (n535),
cited of trees from a Maccabees manuscript. *Inferred:* ሐመልሚላተ is
that plural in the construct state before ሰበዎተ. *Unknown:* any
attestation of the exact construct spelling; construct -ተ remains
outside the project's proven affix inventory (the standing gap Kit
accepted at batch 16 item 1).

**Recommendation: "green (fem. pl.)" — MEDIUM, top of the band.** The
batch-16 ላህያተ shape exactly: stem and plural first-hand attested, the
spelling difference is the regular construct alternation, and the
one-edit target set reduces to the single feminine form on formal
grounds. Below HIGH solely because the exact construct form is
unattested and construct -ተ is not in the proven inventory. A ruling
accepts the construct analysis. The verse-mate ሰበዎተ's gloss problem
is flag 3.

---

## 4. ሐመደወ — 2M 18:2 (1 token)

### Occurrence

**2M 18:2** — ወትትዓሠዩ በከመ ገብርክሙ እመሂ ሠናየ ወእመሂ እኩየ እስመ
አሕሰምክሙ ልበ ካልዓኒክሙ እንዘ ትብሉ ንሕነ ነአምን ከመ ኢይትነሥኡ ምውታን እለ ኮኑ
**ሐመደወ** ወመሬት
"…and you will be requited according to your deeds, whether good or
evil, because you made evil the heart of your companions while saying,
'We believe that the dead will not rise' — those who have become
**ሐመደወ** and earth." The resurrection-denial taunt of 2M 18 (the
batch-13 artifact ለመቅሠፍቶሙ "for their punishment" is the next
verse). The TEI (LIT5840, ch. 18) writes the form whole —
"እለ፡ ኮኑ፡ ሐመደወ፡ ወመሬት" — the -ወ is inside the witness's own word
division, not a tokenization artifact of the project's build.

### Bulk-run record

Candidate: "one-edit target(s): ሐመወ, ሐመደ". Missing: "no UNIQUE
one-edit target (Route F requires uniqueness); no segmentation or root
resolution."

### Evidence

- **The lexeme is n593 ሐመድ "dust, ashes"**, whose entry (flag 1) cites
  the dust-and-earth pairing itself: "መሬት ወሐመድ Gen. 18:27; Job
  30:19" — our verse is that collocation reversed (dust … and earth).
  The noun's -e form ሐመደ is attested 16× in the corpus, all "dust"
  (flag 1), and cited as the noun by Dillmann (Jos. 8:28). ሐመወ, the
  bulk run's other target, is no lexeme.
- ሐመደወ itself is attested nowhere else: no headword, zero
  occurrences in Dillmann's entry bodies, this single corpus token.
  What is unexplained is only the final -ወ: the form is ሐመደ + ወ.
- The available account of the -ወ is an enclitic conjunction written
  fused — "dust-and" — with the free conjunction then written again
  before መሬት (ወመሬት follows as its own token in the witness): a
  dittographic doubling. It is an account, not an attestation: the
  layer's one proven enclitic is -ኒ "also" (ወሞጻሕተኒ, solved in the
  ለሌ research round, Dillmann n6857), and no -ወ enclitic is in the
  proven inventory.
- **Translator evidence**: the Wikisource rendering of this verse
  (phrase-matched on "will not rise") reads "the dead, who are dust and
  ashes, will not rise" — the translator takes ሐመደወ as "dust" and
  absorbs the -ወ entirely; the sense is not in dispute in the reading
  tradition.

### Analysis

*Attested:* the lexeme and its -e form; the dust-and-earth collocation
in the lexicon (Gen. 18:27; Job 30:19); the witness's own whole-word
spelling. *Inferred:* the gloss "dust", with -ወ an enclitic
conjunction fused in writing. *Unknown:* a proven warrant for the -ወ
tail — no mechanism in the proven inventory produces it.

**Recommendation: "dust" — MEDIUM.** The word's identity is not in
doubt (the ሃይትዌዳዕ shape: a certain lexeme carrying one unexplained
syllable), but unlike ሃይትዌዳዕ no lexicon citation attests this form
itself, and the -ወ analysis is unproven, so it does not grade HIGH. A
ruling accepts the fused-enclitic spelling as written. Its target
lexeme's -e form row is misglossed — flag 1.

---

## 5. ሐማደ — 1M 8:9 (1 token)

### Occurrence

**1M 8:9** — መሬት ነበረት ውስተ ዘዚአሀ ወኮነት **ሐማደ** ወማይኒ ነበረት ኀበ
ዘዚአሃ ወኮነት ጠለ
"Earth was in its place and became **ሐማደ**; and the water was by its
place and became dew." The cosmogony series of 1M 8: each element takes
its appointed form — earth → dust (v. 9), water → dew (v. 9), wind →
wind (v. 10), fire → the sun's heat (v. 10). The TEI (LIT1819, ch. 8)
writes ሐማደ whole.

### Bulk-run record

Candidate: an 18-member one-edit target list (ልማደ, ሐለደ, ሐመደ, ሐማ,
ሐማሁ, ሐማሚ, ሐማሰ, ሐማተ, ሐማቱ, ሐማታ, ሐማት, ሐማን, ሐማዪ, ሐማዬ, ሐማይ,
ሐምደ, ሐረደ, ሐደደ, ግማደ). Missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution."

### Evidence

- **The series closes the category.** The predicate of ኮነት "became"
  for primeval earth, in a list whose other members are dew, wind and
  heat, must be the Bible's earth-word: dust. Dillmann n593 cites the
  pairing from the other side — "መሬት ወሐመድ" (Gen. 18:27; Job 30:19;
  Sir. 17:32, "earth and ashes") — earth and this noun are the standing
  pair, and earth is this verse's subject.
- The target is the noun's -e form **ሐመደ** (16 corpus tokens, all
  "dust" — flag 1), differing from our spelling in one vowel order:
  ማ (1st order) for መ (4th order) in the second syllable. That is the
  batch-14/16 vowel-order shape (ለውለደ, ላቱ, ሉሙ), none of them a
  proven fold.
- Of the 18 bulk targets, only ሐመደ can stand in the slot: ልማደ
  ("custom"), ሐምደ ("praise"), ሐማ ("father-in-law") and the suffixed
  ሐማ- forms are nouns of the wrong world, and the rest are fragments
  or verb forms. The selection is by elimination within a closed
  series, not by attestation of the spelling — ሐማደ itself is
  attested nowhere (no headword, zero body hits, this single token).

### Analysis

*Attested:* the lexeme ሐመድ (n593) and its -e form ሐመደ, 16× "dust"
in the corpus; the earth–dust collocation in the lexicon. *Inferred:*
ሐማደ is that -e form with the second syllable's vowel order swapped.
*Unknown:* any attestation of the ሐማደ spelling.

**Recommendation: "dust" — MEDIUM, top of the band.** The target is
fixed by the closed cosmogony series and the lexicon's earth–dust
pairing; what keeps it below HIGH is the unattested vowel-order
spelling, the standing gap of this shape. A ruling accepts the ማ-for-መ
spelling. Note the target form's own live row (ሐመደ, 16 tokens) wears
the wrong entry's gloss — flag 1; ruling this item "dust" points at
that lexeme either way.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ልብኩ | 1M 10:5 | "my heart" | MEDIUM |
| 2 | ልኖሙ | 1M 1:13 | "their hearts" (fork disclosed: ልሳኖሙ "their tongues") | MEDIUM (top of band) |
| 3 | ሐመልሚላተ | 3M 3:8 | "green (fem. pl.)" | MEDIUM (top of band) |
| 4 | ሐመደወ | 2M 18:2 | "dust" | MEDIUM |
| 5 | ሐማደ | 1M 8:9 | "dust" | MEDIUM (top of band) |

All five forms carry a recommendation; there is no honest-hold item and
no artifact in this batch. If all five settle as recommended: **3,535 →
3,540 forms, 10,776 → 10,781 tokens** (+5/+5; every batch form is one
token with a null gloss). The three live-error flags at the head of
this file — ሐመደ (16 tokens, the noun "dust" wearing the verb
"congeal" entry), በዕበደ (2 tokens, the ህየንተ "instead of" entry text
on a sound በ+ዕበደ parse) and ሰበዎተ (1 token, a "preachers" variant
gloss that cannot stand in its planting verse) — are likewise
replacement-only if Kit orders their correction (19 tokens in all);
none is part of this batch's five.
