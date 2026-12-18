# Batch 32 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 31, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 32 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 129 (batch 31, indices
124–128 — ሰማዕካ, ሰጊዶ, ሰግዱ, ሰፊደ, ሲሰዮሙ — has been ruled and applied since
the batch-31 dossier was written), checking every candidate against the live
layer read-only (`bible_v2.db`, `mode=ro`). (The local
`BULK_RUN_2026-12-14.json` is the same list the batch-25–31 walks used, and
its indices 92–96, 97–101, 103–107, 108–112, 113–117, 118–123 and 124–128
reproduce batches 25, 26, 27, 28, 29, 30 and 31 exactly, which cross-checks
the numbering.) **No skip was needed**: indices 129–133 — ሳህዮሙ, ስሕተቱ, ስዕዎ,
ስጋድያነ, ሶቤሂ — are all one-token forms, all currently null-gloss in the
layer, all route `unresolved` with recorded target NULL and the residue
evidence "pass residue: no attestation survived the passes". (The batch-28
lesson is applied throughout: a row's state is reported as gloss-null vs
glossed exactly, never inferred from its route.) The standing holds ለሌሎሙ,
ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list and
were not passed; neither of the two known split-word pairs awaiting their own
rulings (ትእም + ርተ at 3M 1:13, ወፈ + ጠሮ at 3M 4:10) is in this stretch. Live
glossed totals verified before the walk: **4,204 forms / 13,114 tokens**
(null-gloss residue 5,072 forms / 9,180 tokens of 9,276 forms / 22,294 tokens
in all; the FK baseline is the standing 176,042, not re-run in this read-only
pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target in the
layer, so no recorded-target chain can fire for any of them; none is a
recorded construct of a glossed stem, so the uncited-construct class cannot
fire either. Item 2's stem (ስሕተት) is glossed in the layer, but the form
itself is recorded with target NULL — it is not one of the class-approved
recorded constructs, so it stays case-by-case like the rest. There is one
hold in this batch (item 3). The cascade check is reported in its own
section below the flags: **no candidates**, for the fourth consecutive
check, with four adjacency items named there (item 1's unglossed doublet
ላህዮሙ, the ላህይ-target rows whose target has no row, the ወሶቤሃ family
outside every residue list, and ምውታን).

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
ሳህዮሙ, ስዕዎ and ሶቤሂ in LIT1819Maccab.xml, ስሕተቱ in
LIT5840SecondEthioMaccabees.xml, ስጋድያነ in LIT5839ThirdEthioMaccabees.xml —
each present with the grid's spelling); the local study copy of
`canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82 canon files,
518,791 tokens), so canon attestation counts are cited from that file. The
Lampy study dir's `dillmann_index.json` was **not** separately consulted
this pass — the repo CSV is the same Dillmann data the index was built
from, and every headword/body question below was settled from the CSV
directly; where a negative result matters (items 1, 3, 4) it is stated as
a CSV result. The Wikisource community draft translations (CC BY-SA 4.0,
via Amharic) are cited only as sense corroboration where they render the
verse at all — they are a draft, not an authority. Book 94 (item 2) is
rendered by the draft and cited; book 95 (item 4) is rendered loosely —
the draft's unit [28] covers grid 9:28's first two-thirds and stops before
our form's clause, so nothing is borrowed for item 4 beyond the field.
Book 93 (items 1, 3, 5) is Ge'ez-only by Kit's ruling, so no draft
rendering is claimed for them.

A note on the batch's shape: this is the largest flag haul yet — **eleven
wrong live glosses, 76 tokens** — because two common words (ሙታን "the dead",
26 tokens; ወቦ "and there is" and ፀሐይ "the sun", 17 tokens each) have been
wearing strangers' entries since the layer's early body/segmentation
matches, and item 1's single verse (1M 2:28) holds three of the eleven.
The five items themselves split three ways: one suffixed noun whose stem
is a glossed headword (item 2), one presented form of a common particle
(item 5), one agent-noun plural whose presented spelling the bulk run
looked past in favour of a merchants word (item 4), one beauty word a
single letter from its attested canon form (item 1), and one form for
which no lexeme exists in any source on hand (item 3 — the batch's hold).

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Eleven flags, 76 tokens in all. Every row below was re-read from the live
DB in this pass; all eleven carry non-null glosses, so any correction Kit
orders **replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 1, 5 and 6 are citation's-other-member matches (the
flagged string occurs in the wrong entry's text only inside a citation
quoted for a different word); flags 2, 3, 4, 8, 9 and 10 are wrong-entry
attachments on parses or body matches; flag 7 is a fold-route match onto a
homograph; flag 11 is a segmentation gloss whose sense cannot construe in
its only verse.

1. **ወቦ (17 tokens: 1M 1:2; 1M 2:8, 2:9, 2:10; 1M 6:7; 1M 12:31; 1M 28:2
   ×2, 28:8, 28:9 ×2, 28:10; 2M 4:1, 4:2, 4:3, 10:16, 10:17) — "and there
   is" wearing a Leslau entry for ጥቅጥቆ "cooked grain".** Its live gloss
   (route `dillmann_headword`, entry n12313) is the Leslau text of
   **ጥቅጥቆ** (n12313: "ṭǝqṭǝqqo subst. 'cooked grain' ወቦ፡ አመ፡ ይገብሩ፡
   ጥቅጥቆ፡ 'Some times they prepared…'") — a dish of cooked grain. The
   form is ወ + **ቦ**, the existential particle "there is", heading this
   corpus's catalogue clauses: 1M 2:8, 2:9 and 2:10 open three verses in
   a row "ወቦ እምኔሆሙ ዘ… — and there is among them one who…", and the
   bare particle ቦ is 236× in canon, ወቦ itself 223×. No cooked grain is
   in any of its seventeen verses. The mechanism is visible in the wrong
   entry itself: our string is the first word of the citation Leslau
   quotes for ጥቅጥቆ ("ወቦ አመ ይገብሩ ጥቅጥቆ — when they prepare cooked
   grain"), and the headword route took the whole entry. Counter-gloss
   available, with its limit stated plainly: **"and there is" —
   MEDIUM.** The identification is not in doubt — the particle has no
   other sense, its distribution is 223× in canon, and three consecutive
   verses of this very chapter run on it — but no Dillmann or Leslau
   article for ቦ was located in the sources on hand (the CSV has no ቦ
   headword; the existential is treated grammatically, not as a
   lexicon article), so no entry number can be cited and the grade
   follows the discipline's letter. The bare form ቦ stands `unresolved`,
   gloss NULL, in this layer (3 tokens) — nothing to correct on that
   row. Removed gloss begins: "ṭǝqṭǝqqo subst. ʻ cooked grain ʼ ወቦ፡
   አመ፡ ይገብሩ፡ ጥቅጥቆ፡ ʻ Some times they prepared cooked grain from
   hulled emmer wheat ( Tritic".
2. **ፀሐይ (17 tokens) — "the sun" wearing the entry for ሰርጐ "adornment".**
   Its live gloss (route `segmentation`, recorded target ፀሐየ, entry
   n2624) is the text of **አሰርገወ** (n2624: "quadril. II **ornare,
   comere, exornare**: Ex. 39,6; አሰርገወ፡ ዕበያ፡ ለጥበቢሁ፡ Sir. 42,21…") —
   the adorn verb of batches 27–28. The form is the noun **ፀሓይ** "sun",
   whose own entry is a headword: n9643, "ፀሓይ (vel ፀሐይ) subst. … **sol**,
   m. Joel 3,4; Jes. 60,19; Koh. 1,5…" — the entry itself names our
   spelling as its variant. In this corpus the word stands in creation
   lists ("ፈጣራ ፀሐይ ወወርህ ወከዋክብት — creator of sun and moon and stars",
   1M 2:5) and comparisons (item 1's verse). No adorning is in any of
   its verses. The mechanism is the segmentation parse onto the
   look-alike stem ፀሐየ "to adorn" (n2624's family; ሰርጐ n2623 is its
   n. act.). Counter-gloss available: **"the sun" (n9643)** — the same
   entry batch 29's correction of ፀሐየ already drew on. Removed gloss
   begins: "quadril. II ornare , comere , exornare : Ex. 39,6;
   አሰርገወ፡ ዕበያ፡ ለጥበቢሁ፡ Sir. 42,21; c. Acc. et በ፡ rei Hen. 18,1; c.
   dupl. Acc. Gen. 2".
3. **እምፀሐይ (2 tokens: 1M 2:28, item 1's verse; 2M 13:16) — "than the
   sun" wearing the entry for ሐጸጸ "to cut down, diminish".** Its live
   gloss (route `dillmann_body`, entry n997) is the text of **ሐጸጸ**
   (n997: "et ሐጸ, etiam per ፀ, I,1 [significatio radicis חָצַץ prima est
   **secuit, abscidit, discidit**…") — a cutting/diminishing verb. The
   form is እም + **ፀሐይ** (flag 2): the comparative እም before the sun —
   at 1M 2:28 "ወበርሁ እምፀሐይ — and its light [was greater] than the sun",
   the Wisdom 7:29 comparison (see item 1). No cutting is in either
   verse. The mechanism is a body match: the string was found inside
   n997's etymological discussion, whose root is "also written with ፀ".
   Counter-gloss available: **"than the sun" (n9643 family)**. Removed
   gloss begins: "et ሐጸ፡, etiam per ፀ, I,1 [significatio radicis חָצַץ
   prima est secuit , abscidit , discidit vid. Ges. thes. p. 510;
   Aethiopibus notio concid".
4. **ወበርሁ (1 token: 1M 2:28, item 1's verse) — "and its light" wearing
   a Leslau entry for አሞሌ "a bar of rocksalt".** Its live gloss (route
   `dillmann_body`, recorded target አሞሌ, entry n12485) is the Leslau
   text of **አሞሌ** (n12485: "ʾamole subst. **bar of rocksalt** ወኮነ፡
   ሤጠ፡ ኅልቅ፡ ፴አሞሌ፡ 'Eine Unze Gold wurde für 30 Amolē (Stangen aus
   Salz) gegeben'…") — salt-bar currency. The form is ወ + **በርህ** +
   -ኡ: በርህ is a headword noun, n3864: "subst. **lux, lumen** Ps. 96,12;
   በርህ፡ ወጽልመት፡ Dan. apocr. 3,47" — so ወበርሁ is "and its light", the
   subject of this verse's comparison ("and its light [was greater]
   than the sun", flag 3). No rocksalt is in the verse. The mechanism
   is a body match into the salt entry's long citation block, which is
   full of በር አሞሌ phrases ("a bar of amole") — our string's letters
   occur there across the word boundary (ከወንበርታ፡ በር፡ አሞሌ…). The
   layer's own ብርሃን row (13 tokens, n3865 "lux, lumen", headword
   route) is the same field's long form and stands correct.
   Counter-gloss available: **"and its light" (n3864)**. Removed gloss
   begins: "ʾamole subst. bar of rocksalt ወኮነ፡ ሤጠ፡ ኅልቅ፡ ፴አሞሌ፡ ‘ Eine
   Unze Gold wurde für 30 Amolē (Stangen aus Salz) gegeben ’ 20 l. 4-5,
   20 l. 4".
5. **አቡነ (3 tokens: 1M 27:19; 2M 18:8 ×2, item 2's neighbouring verse)
   — "our father" wearing the article for አቡቀለምሲስ "the Apocalypse".**
   Its live gloss (route `segmentation`, entry n5634) is the text of
   the CSV's **አቡ** article (n5634: "ቀለምሲስ፡ አቡቀለምሲስ፡ n. peregr.
   corruptum sc. **ἀποκάλυψις** i.e. Apocalypsis Joannis, liber N.T.,
   ut: ራእየ፡ ዮሐንስ፡ አቡቀለምሲስ፡ Sx. Tachs. 1…") — an article about the
   corrupted Greek loan-name of the book of Revelation. The form is
   **አብ** "father" (n5601: "subst. [אָב, אַבָּא] m., st.c. et Acc. አበ…")
   + the 1pl suffix -ነ: "our father" — at 2M 18:8 "ምስለ ውእቱ አዳም አቡነ —
   with that Adam, our father", twice in the verse. No Apocalypse is in
   any of its verses. The mechanism is a segmentation match onto the
   wrong አቡ article: the lexicon files the father word at n5601 (አብ)
   and the Revelation name at n5634 (አቡ), and the parse took the
   latter. Counter-gloss available: **"our father" (n5601 family)**.
   Adjacency: the prefixed form ለአቡነ in item 2's own verse (2M 18:7)
   stands `unresolved`, gloss NULL — nothing to correct there, and a
   ruling on this flag does not settle it. Removed gloss begins:
   "ቀለምሲስ፡ አቡቀለምሲስ፡ n. peregr. corruptum sc. ἀποκάλυψις i.e.
   Apocalypsis Joannis, liber N.T., ut: ራእየ፡ ዮሐንስ፡ አቡቀ".
6. **ሙታን (26 tokens) — "the dead" wearing the entry for ቍጡዕ "an angry
   man".** Its live gloss (route `segmentation`, entry n3668) is the
   text of **ቍጡዕ** (n3668: "part. **indignabundus, stomachosus,
   iracundus**: ብእሲ፡ ቍጡዕ፡ ἀνὴρ ὀργίλος Prov. 29,22…") — the
   wrathful-man participle. The form is the plural of ምውት "dead":
   "the dead" — in resurrection clauses across all three books (1M
   4:28; 7:24, 7:25; 8:21, 8:30; 9:3, 9:8; 11:3; 36:40, 36:42; 2M 13:10;
   14:7, 14:9, 14:17, 14:24, 14:34; 15:17, 15:21; 16:3 ×2; 18:1 ×2,
   18:6; 3M 5:5; 10:1, 10:29). At 2M 18:6, item 2's neighbouring verse,
   the same verse carries both spellings of the same referent —
   "ይትነሥኡ ምውታን ወይትኴነኑ … ትንሣኤ ሙታን — the dead (ምውታን) will rise
   and be judged … the resurrection of the dead (ሙታን)" — a same-verse
   doublet. The mechanism is visible in the wrong entry itself: n3668's
   own citations contain our word in its singular suffixed shape —
   "ይቤ፡ አባ፡ አጋቶን፤ ብእሲ፡ ቍጡዕ፡ ለእመ፡ አንሥአሂ፡ **ሙታነ**፡ ኢትእመንዎ፡ Phlx.
   145" ("Father Agathon said: an angry man, even if he raises a dead
   man (ሙታነ), do not believe him") — where our string is the
   citation's other member and the entry's word is ቍጡዕ. Counter-gloss
   available: **"the dead"** (ሞተ family, n1472; the same-verse doublet
   and the wrong entry's own citation fix the sense). Adjacency: the
   doublet **ምውታን** itself (27 tokens, incl. 2M 18:6) stands
   `unresolved`, gloss NULL — a correction of ሙታን identifies its
   lexeme but does not settle that row. Removed gloss begins: "part.
   indignabundus , stomachosus , iracundus : ብእሲ፡ ቍጡዕ፡ ἀνὴρ ὀργίλος
   Prov. 29,22; አልቦ፡ ምሕረት፡ ለቍጡዕ፡ Prov. 27,4; Syn.; ይቤ፡ አባ፡ አጋቶን፤".
7. **ዕብነ (3 tokens: 1M 2:9, item 5's neighbouring verse; 2M 8:25; 3M
   9:8) — "stone" wearing a plant name.** Its live gloss (route
   `fold_dillmann`, entry n10812) is "(**filius sapientis**) i.q.
   ምንይልክ" — "son of the wise", a plant's name in the lexica. The form
   at 1M 2:9 is the missile of the feat catalogue: "ዘይቀትል አንበሳ
   በአሐቲ ዝብጠተ ዕብነ አው በውግረተ ዕፅ — who kills a lion with one blow of
   a stone, or with one throw of a stick" — the two missiles are stone
   and wood, in parallel. The lexicon's stone word is **እብን** (n5638:
   "[אֶבֶן] m. et fem., sing. et coll., Pl. እበን et አእባን… **lapis**,
   Gen. 11,3; Gen. 31,45; Ex. 7,19…"), whose entry itself shows the
   ዐ-spelling in composition ("እብን፡ ዐበይት፡ Deut. 27,2"). Counter-gloss
   available, with its limit stated: **"stone" — MEDIUM.** The sense is
   fixed by the 2:9 parallel and the word's other verses, but our
   spelling's first letter (ዕ) against the headword's (እ) is not one of
   the layer's standing fold pairs, so the identification is graded
   below the entry's own attestation. Removed gloss begins: "(filius
   sapientis) i.q. ምንይልክ፡".
8. **ወይሬኢ (2 tokens: 1M 5:40; 3M 9:27, item 4's neighbouring verse) —
   "and he sees" wearing the article for the prefix ወ.** Its live gloss
   (route `dillmann_body`, entry n6397) is the text of **ወ** (n6397:
   "conj. inseparabilis praefixa [וְ] **copulativa: et, que, atque**…")
   — the conjunction article. The form is ወ + **ይሬኢ**, the imperfect
   of ርእየ "to see" — and that verb's entry presents this exact form:
   n2239, "ርእየ I,1 [רָאָה] **Imperf. ይሬኢ** (raro ይርኢ)…". At 3M 9:27:
   "ውእቱሰ ይኴንን ኵሎ ወይሬኢ ኵሎ — he judges all and he sees all". The
   mechanism is a body match onto the prefix's own article (the string
   ወይሬኢ occurs in that article's grammatical discussion). Counter-gloss
   available: **"and he sees" (n2239)**. Removed gloss begins: "conj.
   inseparabilis praefixa [וְ ܘ, وَ فَ] copulativa: et , que , atque ;
   copulandis et verbis et sententiis inservit, neque grae".
9. **በዓለም (3 tokens: 1M 8:23; 2M 13:14; 2M 18:8, item 2's neighbouring
   verse) — "in the world" wearing a verb-etymology article.** Its live
   gloss (route `dillmann_body`, entry n6580) begins "I,2 [non tam ad
   وَزَنَ መዘነ, quam ad وَسَمَ **signo notavit**…]" — the etymological
   discussion of the verb ዓለመ. The form is በ + **ዓለም** "world", whose
   own entry is n6918 ("subst., m. et fem.…") — the entry this layer
   itself uses for the bare noun (e.g. ዓለም at 3M 9:27, glossed from
   n6918). At 2M 18:8: "ተቀንየ በዓለም ለሞት — he was subjected in the
   world to death". Counter-gloss available: **"in the world"
   (n6918)**. Removed gloss begins: "I,2 [non tam ad وَزَنَ אִזֵּן መዘነ፡,
   quam ad وَسَمَ signo notavit , סמן, (an سَنَ".
10. **ወይትኴነኑ (1 token: 2M 18:6, item 2's neighbouring verse) — "and
    they will be judged" wearing the entry for ኀሠሠ "to seek".** Its
    live gloss (route `segmentation`, recorded target ይትኴነኑ, entry
    n4474) is the full text of **ኀሠሠ** (n4474: "I,1 [pertinet ad
    familiam radicum late propagatam…] Subj. ይኅሥሥ: **quaerere**,
    absentem Luc. 2,44…") — the seek verb. The form is ወ + ይትኴነኑ, the
    III,1 imperfect of the denominative of **ኵነኔ** "judgment" (n6250:
    "subst., m. et fem.… **judicium**, damnatio") — the noun glossed
    from its own entry in the very next verse (2M 18:7, ኵነኔ ሞት "the
    judgment of death"). At 18:6 the clause is the resurrection pair:
    "ይትነሥኡ ምውታን ወይትኴነኑ በእንተ ዘኢአምኑ ትንሣኤ ሙታን — the dead will rise
    and will be judged, because they did not believe in the resurrection
    of the dead (flag 6)". The mechanism is visible in the wrong entry
    itself: n4474's citations contain our string — "ኢትኅሥሥ፡ እፎ፡
    **ይትኴነኑ**፡ 4 Esr. 9,14" ("do not seek how they will be judged") —
    where our word is the citation's second member. Counter-gloss
    available, with its limit stated: **"and they will be judged" —
    MEDIUM.** The stem ኵነኔ is a glossed headword and the frame is
    unambiguous, but no entry on hand presents the verb ተኴነነ itself,
    so the counter-gloss rests on the stem + the frame, graded
    accordingly. Removed gloss begins: "I,1 [pertinet ad familiam
    radicum late propagatam ܠܰܣܶܣ عَشَّ, نَحَسَ II V X; نَجَثَ نَقَشَ,
    قَسَّ, sine dubio etiam בִּקֵּשׁ al. Subj. ይኅሥሥ፡ quaer".
11. **ነዋሃ (1 token: 1M 36:35, item 3's neighbouring verse) — "long"
    wearing a segmentation gloss "behold!".** Its live gloss (route
    `segmentation`, no entry) is the bare string "behold!" — the
    interjection ነዋ. The verse: "ወይነብሩ ነዋሃ መዋዕለ — and they shall
    live ___ days", closing 1M 36's consolation (36:35: "and when he
    scourges them, they cry out to him and he saves them from their
    afflictions that they found, and again they rejoice openly and live
    ___ days"). An interjection cannot stand between the verb and its
    object "days"; the slot takes the adjective — ነዋሃ, the plural of
    ነዊሕ "long": "they shall live long days", the stock phrase for a
    lengthened life. Counter-gloss available, with its limit stated:
    **"long" — MEDIUM.** The reading rests on the slot and the
    collocation alone; no entry presenting ነዊሕ or its plural was
    located in the CSV on hand, so no entry number can be cited.
    Removed gloss: "behold!" (the whole gloss).

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ምውታን** (27 tokens, route `unresolved`, gloss NULL) is flag 6's own
doublet — see there. **ወኢይኪን** and **ለባሕተቱ** in item 4's verse (3M
9:28) both carry route `kit_ruling_variant` with gloss **NULL** — the
batch-28 lesson case in its sharpest form: a ruling route wearing no
gloss at all. Nothing wrong is asserted on those rows, so they are not
flags; but if their rulings exist in the batch records, the rows do not
show them, and a ruling on item 4 does not touch them. **ስሕተቶሙ**
(2 tokens, route `dillmann_body`) wears its own stem's entry (n2496) as
a dump — grain, not a wrong lexeme; it is also item 2's key citation
(see there). Verse-mates checked and **not** flagged: አስተርአይዎሙ (1M
2:27 — a ruled segmentation dump of its own stem's entry); ስነ and ላ
(1M 2:28 — both gloss NULL, nothing to correct; ስነ is the ሥነ "beauty"
spelling, 4× canon, awaiting the walk); ዝብጠተ (1M 2:9 — brief gloss
"beating of", its own entry's n. act.); አንበሳ (1M 2:9 — brief "leo",
pointer to ዐንበሳ, its own word); ዕፅ and ጊዜ (1M 2:9 — their own
entries, grain); እምኔሆሙ (1M 2:8/9 — እምነ n1400, its own entry, grain);
አሚረ (2M 18:6 — brief "day of"); ፍጥረተ (2M 18:6 — brief "creation of");
ለኵሉ (2M 18:6 — the ኵል article, its own word, grain); ኵነኔ, ሞት, በእንተ,
እስመ (2M 18:7 — their own entries; ኵነኔ n6250 and ሞት n1475 are the
verse's anchors and stand correct); ወካዕበ (2M 18:8 — "and again",
batch-corrected, stands); ምስለ (2M 18:8 — ምስሌ n1270, its own entry,
grain); ዘተመነዩ (1M 36:33 — Kit's ruling, stands); አምላኮሙ (1M 36:33 —
አምላክ n1108's own article, grain); ይቀሥፎሙ (1M 36:35 — ቀሥፈ's own entry
n3284, grain); ገሃደ (1M 36:35 — brief "manifest of"; in its verse it is
the adverb "openly" — sense-adjacent, the standing grain, not a wrong
lexeme); የዓወይው (1M 36:35 — tail batch 1's pace_high ruling, stands);
ትውልድ, ዓለም, ኵሎ (3M 9:27 — their own entries/briefs); ልበ (3M 9:28 —
ልብ n290's own article, grain — its dump opens with a citation, but the
lexeme is the verse's word); ወኵልያተ (3M 9:28 — brief "kidney of");
አምልኮተ (3M 9:28 — its own stem ምልኮተ's article n1105, grain); ዚአሁ and
ዘእንበለ (3M 9:28 — pointer stubs to ዘ/እንበለ, the layer's standing
pointer form, not wrong lexemes); ግብረ, እደ, ሰብእ (3M 9:29 — briefs and
own entry). Split-word pairs noticed among unglossed forms in these
verses: **none** — ወውእቶሙሰ (1M 36:34), ወሢሠዮሙ, ወአልሐቆሙ, ወአዕበዮሙ
(3M 9:28), ድበ, የሐንቅ (1M 2:8), ሞትነ, ለኵልነ, እምኀበ (2M 18:7) and ስነ,
ወሠነዩ (1M 2:28) are whole words with nothing to correct.

Cascade check against batch 31 and tail batch 2's rulings (Kit's class
approval, 2026-12-15): the forms batch 31 glossed (ሰማዕካ "you heard",
ሰጊዶ "prostration", ሰግዱ "you (pl.) prostrate", ሰፊደ "prostration",
ሲሰዮሙ "he fed them" — all verified live in this pass, route
`kit_ruling`, totals 4,204/13,114) and the 44 tail-batch-2 rulings
(applied the same afternoon, route `kit_ruling`) were checked three
ways. (a) Recorded-target chains in the live layer: **none** — no
unglossed row records any batch-31 or tail-2-ruling form as its target,
and no unglossed row records any of batch 32's five forms, or their
stems ሰገደ / ሰጋዲ / ሶቤ, as target either. (b) The bulk lists (medium,
low, still_unresolved): no entry outside the newly glossed forms' own
records names any of them as a candidate target in a way the chain class
reaches. (c) Uncited constructs and stem-sharers: **none that the
classes reach** — the substring scan of unglossed forms against the five
returned only the five themselves and the adjacency forms below.
Standing adjacency re-verified live in this pass: **ላህዮሙ** (5 tokens,
route `unresolved`, gloss NULL — item 1's attested doublet, standing
unglossed in this corpus at 1M 2:12; 1M 15:8; 2M 18:12; 2M 19:11,
19:12; see item 1); **ላህይነ** (2 tokens,
route `canon_stem`, recorded target ላህይ) and **ላህይክሙ** (1 token, route
`segmentation`, recorded target ላህይ) both wait on **ላህይ**, which has
**no row in the layer at all** — no chain can fire through a target that
is not a row, and item 1's form is a different string (ሳህዮሙ), so even a
ruling there does not reach them; they await a ላህይ row of their own.
**ወሶቤሃ** (5 tokens, route `unresolved`, gloss NULL) and **ወሶቤሃኒ**
(1 token, route `canon_stem`, recorded target ወሶቤሃ — itself unglossed)
stand in **none** of the bulk residue lists (medium, low and
still_unresolved all checked): the front walk will never reach them, and
item 5's ruling, if Kit gives it, identifies their stem (ወ + ሶቤ + ሃ,
"and at that time") but cannot settle either row; they need rulings of
their own or a cascade rule Kit approves. **ምውታን** (27 tokens) is
flag 6's adjacency, above. No batch-32 item touches the Samaritan word
family, ፍሬያተ, or the ምግባር family; all await the walk in their own
right.

---

## 1. ሳህዮሙ — 1M 2:28 (1 token)

### Occurrence

**1M 2:28** — ወፈድፋደ ስነ ላ ሳህዮሙ ወበርሁ እምፀሐይ ወሠነዩ እምዘቀዳሚ — "And
exceeding in beauty (ስነ, unglossed) was … their ሳህዮሙ, and its light
(flag 4) [was greater] than the sun (flag 3), and they were more
beautiful (ወሠነዩ, unglossed) than the former." The verse closes 1
Meqabyan 2 — it is the chapter's last verse — and it completes the short
verse before it: 2:27, "ወሶበ አስተርአይዎሙ — and when he appeared to
them". Chapter 2 is the Meqabis narrative's opening: the saints confess
the Creator (2:5), refuse the king's gods (2:3), and are described as
mighty men whose feats fill 2:7–10; at the chapter's end someone appears
to them — the appearance is described in the language of transfigured
beauty: a beauty exceeding, a light beyond the sun, a fairness greater
than before. Our form is the beauty word itself, with the 3mpl suffix:
the possessor is the "them" of 2:27. Book 93 is Ge'ez-only by Kit's
ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "variant of ላህዮሙ (Layer 2 target)"; missing:
"unique target; fit unverifiable at 1M 2:28; demoted". Refs: 1M 2:28.

### Evidence

The field's noun is **ላሕይ** "beauty, fairness", from **ለሐየ** (n210:
"I,1 **nitidum, pulchrum, venustum esse** [zab. ܠܚܘܝܐ venustas… vicina
sunt لاَحَ splenduit, micuit]") — and that entry's own first citation is
this verse's exact frame: "እስመ፡ ትልሂ፡ ይእቲ፡ በሥን፡ **እምፀሓይ**፡
(εὐπρεπεστέρα ἡλίου) Sap. 7,29" — "for she is fairer **than the sun**",
Wisdom's praise of Wisdom herself, quoted by Dillmann with the Greek
comparative spelled out. The participle article confirms the noun:
n213, ልሑይ, "part. pass. **i.q. ላሕይ**, sed rarius usitatum: Hez. 31,7 et
Dan. 1,4… ብእሲ፡ ልሑይ፡ Jsp. p. 280; ኮኑ፡ **ልሑያነ**፡ በብርሃን፡ ዐቢይ፡ (Adam et
Eva) Abush." — "they became beautiful ones in great light", the
Abush. citation pairing the word with ብርሃን "light" as our verse pairs
it with በርህ (flag 4). The suffixed form is attested in canon in the
fold spelling: **ላህዮሙ** — ላሕይ written with ሀ for ሐ, the layer's
standing ሐ→ሀ fold — is 1× in canon, and ላህይ itself is 1× (ላህያ 3×).
Our string differs from that attested canon form in exactly one letter:
**ሳ** for **ለ** in the first syllable. The verse's own close is the
same field twice over: ወሠነዩ "and they were beautiful" is ሠነየ (n1871:
"I,2 **formosum, speciosum, pulchrum esse vel fieri**… ይሤኒ፡ ላሕዩ፡ Ps.
44,3" — the entry cites the noun ላሕዩ in a beauty clause of its own),
and ስነ at the verse's head is the ሥነ "beauty" spelling (ሥነ 13× canon,
ስነ 4×). Canon: our exact string ሳህዮሙ is 0×; Dillmann has no headword
ሳህይ or ሳሕይ (CSV checked; the only ሳህ- hit in the whole CSV is a
Leslau citation form ስህቦ, a different word). In this layer the family
stands thus: ላህያተ is glossed (batch 16's ruling, "beautiful (fem.
pl.)"); the attested doublet **ላህዮሙ itself stands as a row, gloss
NULL** (route `unresolved`, 5 tokens in this corpus: 1M 2:12 — item
1's own chapter — 1M 15:8; 2M 18:12; 2M 19:11, 19:12); and ላህይ has no
row at all (see the cascade section). No chain can settle our form
through any of them — and a ruling on our form, if Kit gives it,
identifies the doublet's lexeme but does not settle the doublet's own
row either; ላህዮሙ awaits the walk or a ruling of its own.

### Analysis

*Attested:* the lexeme and its senses (ለሐየ n210, headword; ላሕይ
presented at n213 as the participle's equivalent); the suffixed form
ላህዮሙ 1× in canon, in the standing fold spelling; the verse's frame —
the Sap. 7:29 beauty-beyond-the-sun comparison, quoted in the entry
itself with our verse's own comparator word (እምፀሐይ/እምፀሓይ); the same
field at the verse's head (ስነ) and close (ወሠነዩ). *Inferred:* our
string is that suffixed form with its first letter written ሳ for ለ.
*Unknown:* any mechanism for the ሳ/ለ substitution — it is not a fold
pair, not a scribal confusion the sources on hand record, and not
explained by the witness's other habits; any attestation of the exact
string ሳህዮሙ (canon 0×, Dillmann 0); any other lexeme of this spelling
at all.

**Recommendation: "their beauty" — MEDIUM.** A unique one-edit variant
of an attested canon form whose stem is a presented headword, in a
verse whose frame the stem's own entry quotes — the strongest evidence
short of attestation this discipline admits for a variant. What keeps
it below HIGH is the substitution itself: the bulk run demoted this
very variant as unverifiable, and this pass can add the frame evidence
(the Sap. 7:29 parallel, the Abush. light pairing, the verse's own
ሠነየ close) but cannot explain the letter. **The fork, stated
exactly:** ruling accepts ሳህዮሙ as ላሕዮሙ's witness spelling, "their
beauty", and the row takes the gloss with the substitution disclosed
in its evidence; holding leaves the form with the residue, gloss NULL,
until a second witness or a Leslau attestation of a ሳህይ-shaped word
appears. Either way the clause's sense is not in doubt — what is at
issue is only whether the identification may be recorded.

---

## 2. ስሕተቱ — 2M 18:7 (1 token)

### Occurrence

**2M 18:7** — እስመ ኵልነ ፍሬ አዳም ወአእንተ አዳም ሞትነ እስመ ለኵልነ በእንተ
ስሕተቱ ለአቡነ አዳም ረከበነ ኵነኔ ሞት እምኀበ እግዚአብሔር — "For we are all
Adam's offspring, and because of Adam we died; for upon us all, because
of ስሕተቱ of our father Adam (ለአቡነ, unglossed), we received the
judgment of death (ኵነኔ ሞት, both glossed from their own entries) from
God." The verse is 2 Meqabyan 18's resurrection argument at its root:
18:1–6 address those who deny the resurrection ("how great is your
error!" the draft's unit [1] opens), 18:6 states the rising and the
judgment (flags 6 and 10), and 18:7 grounds both in Adam — his act is
why all die and all are judged. Our form names that act, with Adam
named in apposition after it. The Wikisource 2 Meqabyan draft renders
the verse (its unit [7]): "For we are all Adam's children, and we have
died because of Adam; **the judgment of death has found us all from the
Lord because of the error of our father, Adam**" — the draft reads our
form inside the "error of" frame (see the fork below), cited for the
sense only.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ስሕተ, ስሕተተ, ስሕተት, ስሕቱ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 18:7.

### Evidence

Dillmann n2496: headword **ስሕተት**, "n. act., m. et fem., Pl. ስሕተታት:
**aberratio, error, errores, (vitium, peccatum)**: ስሕተት፡ ጸዋግ፡
περιφέρεια πονηρά Koh. 10,13; Koh. 7,25 (var. ስሕታት); πλάνη ፍኖተ፡
ስሕተት፡ Sap. 12,24; **ስሕተቶሙ፡ እምአእምሮ፡ እግዚአብሔር፡ Sap. 14,22**;
ስሕተተ፡ ልቦሙ፡ Kuf. 1; Kuf. 12; ስሕተተ፡ አሕዛብ፡ Kuf. 6…" — the entry
presents the stem in both shapes our question needs: the suffixed form
**ስሕተቶሙ** "their error" (Sap. 14:22, the stem + the 3mpl suffix
written with the same ተ our form carries) and the construct ስሕተተ
("ስሕተተ ልቦሙ — the error of their heart"). Our form is the stem + the
3ms suffix -ኡ: ስሕተት + ኡ, "his error" — the -ኡ allomorph of the
suffix whose -ኦሙ spelling the entry presents (the suffix pair stands
as batch 31 item 1's -ካ/-ከ did). In this layer the stem is glossed
from its own entry (ስሕተት, route `dillmann_headword`, n2496 — an entry
dump, grain, but the right lexeme), the construct spelling ሰሕተተ
carries batch 30's ruling "error" (route `kit_ruling`, target ስሕተት),
ስሕተተ (2 tokens) carries "error of" (route `dillmann_body`), and
ስሕተቶሙ (2 tokens) wears the n2496 dump itself — the presented
suffixed form, standing in the layer as grain. Canon: ስሕተት 6×, ስሕተተ
8×; our exact string ስሕተቱ is 0× — the suffix spelling is this
witness's. The bulk run's other strings are the same stem in other
shapes (ስሕተ, ስሕቱ) — a paradigm, not rival lexemes.

### Analysis

*Attested:* the stem and its senses (ስሕተት n2496, headword, glossed in
this layer); the suffixed paradigm presented in the entry's own
citations (ስሕተቶሙ, Sap. 14:22); the construct presented likewise
(ስሕተተ ልቦሙ); the verse's frame (በእንተ + the word + ለአቡነ አዳም, the
judgment of death as its consequence). *Inferred:* our string is the
stem + the 3ms suffix in the -ኡ spelling. *Unknown:* any attestation
of the exact string ስሕተቱ (canon 0×).

**Recommendation: "his error" — HIGH.** An unambiguous stem +
proven-affix analysis on a presented headword: the stem is glossed in
the layer, its suffixed forms are presented in its own entry, and the
suffix is the ordinary 3ms. **The fork, stated exactly:** the same
letters also admit the construct analysis — "error of", with ለአቡነ
አዳም as the possessor phrase — which is how the Wikisource draft reads
the verse, and the entry presents the construct shape (spelled ስሕተተ)
as well. The two readings name the same error and the same man; they
differ only in the gloss string. "His error" is recommended because
the form's final syllable is the suffix spelling (ቱ, as in the entry's
ስሕተቶሙ) where the layer's construct rows are spelled ተ (ስሕተተ "error
of", ሰሕተተ "error"); a ruling for the construct wording takes
"error of" instead, with no other consequence.

---

## 3. ስዕዎ — 1M 36:34 (1 token) — HOLD

### Occurrence

**1M 36:34** — ወውእቶሙሰ ኢየኃድጉ አምዕዖቶ ለእግዚአብሔር ወሶበ ያስተፈሥሆሙ ይረ
ስዕዎ ለእግዚአብሔር — "And they did not cease provoking (አምዕዖቶ, a ruled
variant of አምዕዖ n1517) the Lord; and when he gladdened them
(ያስተፈሥሆሙ, glossed), ይረ (unglossed) ስሕተቱ's neighbour ስዕዎ to the
Lord." The verse stands in 1 Meqabyan 36's retrospect of Israel: 36:32
recalls the manna ("who fed them the food of manna", ዘሴሰዮሙ — batch
31's verb family), 36:33 God's giving them what they desired, 36:35
the scourging, the crying out, the rescue and the long life (flag 11).
Our clause is the retrospect's dark half: provocation answered by
gladness, and then a further act toward the Lord that the verse's two
unglossed words (ይረ and our form) carry between them. Book 93 is
Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "ስዐ + him"; missing: "stem fold-matches a single
canon token (ሥአ); lexeme unidentified; demoted from Layer 3". Refs:
1M 36:34.

### Evidence

The negative result, stated plainly: **no lexeme of this spelling
exists in any source on hand.** Dillmann has no headword ስዕወ, ሥዕወ,
ሰዐወ or ስዐወ (CSV checked in full); the neighbouring articles are
other words — ሠዐለ "to form, fashion" (n1928, also written ሰዐለ n2982),
ሥዕረ "to grow green" (n1936), ሰዐረ "to remove, abolish" (n2987, batch
27's verb — its forms are ሰዐረ/ሠዓር- shapes, not ours), ሥዕርት "hair"
(n1940). Canon attests ስዕዎ, ሥዕዎ and ሰዕዎ 0× each; the bulk run's one
canon anchor is a single token ሥአ, a string too short to identify a
lexeme from. The letter sequence recurs in this corpus only inside
**ረስዕዎ** (1 token, 1M 28:33), itself a segmentation-glossed row whose
recorded target is ረስዐ (n2118, the "old age" article batch 31 met) —
a different stem claim, unverified, which if anything shows the
sequence being absorbed by the layer's machinery without a lexeme
behind it. The verse cannot fix the word either: its partner verb ይረ
is also unglossed, so the clause's syntax — who acts, and what ስዕዎ
contributes (verb? object? suffixed noun?) — cannot be settled from
the layer. The TEI spelling is the grid's (LIT1819, ch. 36).

### Analysis

*Attested:* the string, once, at 1M 36:34; the sequence once more
inside ረስዕዎ at 1M 28:33. *Inferred:* nothing that survives the
discipline — a ስዐ stem with a 3ms suffix is the bulk run's guess, and
the single canon token it rests on (ሥአ) cannot carry it. *Unknown:*
the lexeme, its sense, its grammatical role in the clause, and any
attestation anywhere.

**Recommendation: HOLD — no recommendation.** What is missing, exactly:
(i) any lexicon attestation of a stem ስዕወ/ሥዐወ in Dillmann, the CSV's
Leslau range, or canon; (ii) a doublet or parallel verse that fixes the
word's role; (iii) a resolution of the clause-mate ይረ, without which
even a context reading cannot be framed. A context-only guess (the
verse's neighbours suggest a response to God's gladness — gratitude,
or further rebellion) would cap at MEDIUM if it could be framed at
all; it cannot, and the "plunder" discipline says what has no evidence
stays openly unresolved. The form joins the standing holds.

---

## 4. ስጋድያነ — 3M 9:28 (1 token)

### Occurrence

**3M 9:28** — ወይፈትን ልበ ወኵልያተ እስመ ለሊሁ ዘገብሮ ለሰብእ በአርአይሁ
ዘበአምሳ ሌሁ ከመ ይኩን ለስብሐቲሁ ወከመ ያእምሩ አምልኮተ ዚአሁ ዘአንበለ ኑፋቄ በልብ
ርቱዕ ወኢይኪን ስጋድያነ ለባዕዳን አማልክት ዘእንበለ ለባሕተቱ እግዚአብሔር
ዘፈጠሮሙ ወሢሠዮሙ ወአልሐቆሙ ወአዕበዮሙ — "And he tests the heart and the
kidneys, for it is he who made man in his image, in his likeness
(batch 16's artifact pair), so that he would be for his praise and so
that they would know his dominion, without division, in an upright
heart; and there shall not be ስጋድያነ for other gods (ለባዕዳን
አማልክት), except for God alone, who created them and nourished them
(ወሢሠዮሙ, unglossed — batch 31's verb) and … them and magnified them."
The verse is 3 Meqabyan 9's turn from God's knowledge to man's
response: 9:27 has just said he judges all and sees all (flag 8), 9:29
answers with the apostates' practice — "yet they prostrate (ወይሰግዱ)
to wood and stone, to gold and silver, the work of men's hands" — and
9:31, batch 31's verse, has prostration (ሰጊዶ) taught to idols. Our
form is the verse's prohibition term: the class of persons that must
not exist for other gods. The Wikisource 3 Meqabyan draft's unit [28]
renders this verse's first two-thirds (the testing of heart and
kidneys, the creation in the image) and stops before our clause, so
no draft rendering of the clause exists to borrow; the draft's
neighbouring units run in the same worship field ("they bow to stone,
to wood…", its unit [29]).

### Bulk-run record

Tokens 1; candidate: "variant of ነጋድያነ (Layer 2 target)"; missing:
"unique target, but the ስ→ነ substitution is implausible and the gloss
fit is unconvincing (3M 9:28); demoted". Refs: 3M 9:28.

### Evidence

Dillmann n3075: headword **ሰጋዲ**, "**n. ag. adorator** προσκυνητής
Joh. 4,23; **ሰጋድያን፡ ለአምላከ፡ ሰማይ**፡ Sx. Mag. 13; **ሰጋድያን፡
ለክርስቶስ**፡ Vit. Pach." — the agent noun of ሰገደ (n3070, batch 31's
verb: "se prosternere… adorare"), and the entry presents its plural
**ሰጋድያን** in its own citations, twice, each time with a ለ-object of
worship ("worshippers of the God of heaven", "worshippers of
Christ") — the exact construction our verse negates ("there shall not
be ___ ለባዕዳን አማልክት — for other gods"). The plural in -ያነ is a
presented shape in this lexicon: n213 cites ልሑያነ as the plural of
ልሑይ, and the bulk run's own target shows it too (below). Canon:
ሰጋድያን 1×; our exact string ስጋድያነ 0× — it differs from the
presented plural in vowel orders only (ስ for ሰ, ድ for ዲ, ነ for ን) on
an identical consonant skeleton (s-g-d-y-n), in a witness whose
vowel spellings are loose (batch 31: ሰማዕካ for ሰማዕከ). The bulk run's
target is the other n. ag. of the same shape: **ነጋዲ** (n5224: "n.
ag. peregrinator, viator… Lud. **mercator, institor**…"), whose entry
likewise presents a -ያነ plural ("ነጋድያነ፡ ኢየሩሳሌም፡ qui Hierosolyma
peregrinantur") — merchants, travellers, pilgrims. In this layer
neither ሰጋዲ nor ነጋዲ has a row; ስጋድያን and ሰጋድያን have no rows
either — the agent noun stands only in the lexicon. The TEI spelling
is the grid's (LIT5839, ch. 9).

### Analysis

*Attested:* the agent noun and its plural, presented in its own
entry's citations with ለ-objects of worship (ሰጋድያን n3075); the
-ያነ plural shape (n213's ልሑያነ; n5224's ነጋድያነ); the verse's field
— the prohibition runs ለባዕዳን አማልክት "for other gods", between
9:29's prostration to wood and stone and 9:31's prostration taught to
idols, in the chapter batch 31 worked. *Inferred:* our string is that
plural in this witness's vowel spelling. *Unknown:* any attestation
of the exact string ስጋድያነ (canon 0×, Dillmann 0).

**Recommendation: "worshippers" — MEDIUM, top of the band.** The
presented plural of a headword agent noun, in the entry's own
construction, selected by a verse whose whole field is worship of
gods; kept below HIGH because the exact spelling is attested nowhere
and the ruling — not a chain — does the work (the batch-31 item-5
shape). **The fork, stated exactly:** the bulk run's target ነጋድያነ
would give "merchants / pilgrims" — a class of persons that has
nothing to do with gods in this or any verse on hand, requiring a
ስ→ነ substitution the bulk run itself called implausible; ruling for
it would record a gloss the verse cannot carry. Ruling as recommended
records ሰጋዲ's plural with the vowel spellings disclosed. Holding
leaves the prohibition term unglossed. The single rendering is the
agent noun's sense: "and there shall not be worshippers for other
gods, except for God alone".

---

## 5. ሶቤሂ — 1M 2:8 (1 token)

### Occurrence

**1M 2:8** — ወቦ እምኔሆሙ ዘይቀትል እንዘ የሐንቅ ድበ ወየሐነቆ ከመ እንተ ዶርሆ
ሶቤሂ — "And there is (flag 1) among them one who kills, while he
strangles upon (ድበ, unglossed) …, and he strangles like a hen
(ዶርሆ, glossed "hen") ሶቤሂ." The verse is the first of 1 Meqabyan 2's
feat catalogue: 2:7 has the saints escape their captors unharmed,
carrying their field tools, "mighty warriors, exceeding strong"; then
three verses open with the same catalogue formula — 2:8 (our verse),
2:9 ("and there is among them one who kills a lion with one blow of a
stone (flag 7) or one throw of a stick"), 2:10 ("and there is among
them, in the midst of killing, one who kills a hundred at one time
with one sword"). Our form is the verse's last word, closing the hen
simile. Book 93 is Ge'ez-only by Kit's ruling; no draft rendering is
claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሶቤ, ሶቤሁ, ሶቤሃ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 2:8.

### Evidence

Dillmann n2677: headword **ሶበ**, "vel **ሶቤ**: **particula temporis;
forma ሶቤ antiquitus usitatior erat**, posthac ሶበ communi usu recepta
est, **nisi quod ante pron. suff. ሃ forma ሶቤ semper conservata
est**… adv. **eo tempore, tunc, tum, illico, confestim, statim**…" —
the temporal adverb "then, at that time", whose older form is ሶቤ,
and whose ሶቤ shape is expressly the one kept before suffixes. The
entry is this layer's own: ሶበ's suffixed family is glossed from it
(ወሶበ "and when", batch-corrected, stands at n2677 throughout these
chapters). Our form is that presented form + the enclitic **-ሂ**
"also, even" — an enclitic this layer knows well (ወዲያብሎስሂ "and the
devil also", ወደጎነሂ "and Dagon also", both tail batch 2): ሶቤ + ሂ,
"at that time also". Canon: ሶቤ 4×, ሶቤሁ 2×, and the suffixed
**ሶቤሃ** — the very formation the entry describes, ሶቤ kept before
ሃ — 104×; our exact string ሶቤሂ is 0×, the -ሂ enclitic being this
witness's choice where canon prefers -ሃ. The bulk run's three strings
are not rival lexemes: they are this one word with its three suffix
spellings (bare, -ሁ, -ሃ), which is why Route F's uniqueness failed —
the paradigm is the identification. In this layer the word's other
suffixed forms stand unglossed (ወሶቤሃ, 5 tokens, route `unresolved`;
ወሶቤሃኒ, 1 token, recorded target ወሶቤሃ — see the cascade section),
so no chain supports the ruling; it rests on the entry's presentation
directly. The TEI spelling is the grid's (LIT1819, ch. 2).

### Analysis

*Attested:* the word and its senses (ሶበ n2677, headword); the ሶቤ
form presented in the entry itself, expressly as the shape kept
before suffixes; the suffixed formation in canon at scale (ሶቤሃ
104×); the -ሂ enclitic proven across the layer. *Inferred:* our
string is that presented form with the -ሂ enclitic. *Unknown:* any
attestation of the exact string ሶቤሂ (canon 0×); and the temporal
adverb's exact scope in this verse — it closes the hen simile, and
whether it colours the strangling ("he strangles, like a hen, at
that time also") or reaches back over the catalogue clause is a
translator's question the identification does not need.

**Recommendation: "at that time also" — HIGH.** A presented form of a
headword + a proven enclitic: the unambiguous stem + proven-affix
analysis the discipline grades HIGH, with the paradigm — not a rival
lexeme — as the bulk record's only obstacle. The single rendering is
the adverb's central sense with the enclitic's force; the scope note
above rides in the row's evidence, not in the gloss.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሳህዮሙ | 1M 2:28 | "their beauty" | MEDIUM (unique one-edit variant of the attested canon form ላህዮሙ 1× — ላሕይ + -ኦሙ in the standing ሐ→ሀ fold spelling; stem ለሐየ n210, whose own first citation is the Sap. 7:29 "fairer than the sun" frame our verse shares, comparator and all; the ሳ for ለ substitution has no mechanism, and the bulk run demoted this variant as unverifiable — the fork is rule-with-disclosure vs hold) |
| 2 | ስሕተቱ | 2M 18:7 | "his error" | HIGH (stem ስሕተት n2496, a glossed headword whose entry presents the suffixed paradigm — ስሕተቶሙ Sap. 14:22 — in our form's shape; the -ኡ suffix is the ordinary 3ms; fork: the construct reading "error of", which the draft takes, is a wording choice on the same lexeme, stated in the item) |
| 3 | ስዕዎ | 1M 36:34 | — | **HOLD, no recommendation** (no lexeme of this spelling in Dillmann, the Leslau range, or canon; the bulk run's single canon anchor ሥአ cannot identify a stem; the clause-mate ይረ is also unglossed, so even the word's role cannot be framed; missing evidence stated in the item) |
| 4 | ስጋድያነ | 3M 9:28 | "worshippers" | MEDIUM, top (the plural of ሰጋዲ n3075 "n. ag. adorator", presented in the entry's own citations — ሰጋድያን ለአምላከ ሰማይ — in the entry's own ለ-construction, which our verse negates for other gods; our spelling differs from the presented plural in vowel orders only, on an identical skeleton; the bulk run's ነጋድያነ "merchants" target is excluded by the verse's field and by its own implausible ስ→ነ substitution) |
| 5 | ሶቤሂ | 1M 2:8 | "at that time also" | HIGH (ሶቤ is the presented older form of the headword ሶበ n2677 "particula temporis", expressly the shape kept before suffixes — ሶቤሃ 104× canon; + the proven enclitic -ሂ; the bulk record's non-unique targets are this word's own suffix paradigm, not rivals; the adverb's scope in the verse is noted, not glossed) |

Four of the five carry recommendations; item 3 is a hold with no
recommendation, and none falls in a class-approved category, so the
four come to Kit case-by-case. The walk needed no skip — indices
129–133 were all unsettled as recorded. If the four settle as
recommended, **four** rows change from null: **4,204 → 4,208 forms,
13,114 → 13,118 tokens** (+4/+4); item 3 stays null and joins the
standing holds. The live-error flags at the head of this file — ወቦ
(17 tokens) and ፀሐይ (17), ሙታን (26), እምፀሐይ (2), ወበርሁ (1), አቡነ (3),
ዕብነ (3), ወይሬኢ (2), በዓለም (3), ወይትኴነኑ (1), ነዋሃ (1); **eleven
flags, 76 tokens in all** — are replacement-only and change no totals.
Seven of the flag counter-glosses carry HIGH-grade evidence from their
own headwords (ፀሐይ n9643, እምፀሐይ, ወበርሁ n3864, አቡነ n5601, ሙታን —
same-verse doublet, ወይሬኢ n2239, በዓለም n6918); four are graded MEDIUM
and are labeled as such in their entries (ወቦ — no lexicon article for
ቦ on hand; ዕብነ — the ዕ/እ step is not a standing fold; ወይትኴነኑ — no
entry presents the verb; ነዋሃ — context-only). The batch-31 /
tail-batch-2-rulings cascade check found no candidates, so no cascade
gains ride with this batch. Four adjacency items ride with the batch
for Kit's awareness, none of them settled by any ruling here: ምውታን
(27 tokens, flag 6's doublet, itself unglossed), ላህዮሙ (5 tokens,
item 1's attested doublet, itself unglossed — see item 1), the
ላህይ-target rows ላህይነ and ላህይክሙ (whose target has no row in the
layer), and the ወሶቤሃ family (ወሶቤሃ 5 tokens, ወሶቤሃኒ 1 — in no
residue list, so the walk will never reach them).
