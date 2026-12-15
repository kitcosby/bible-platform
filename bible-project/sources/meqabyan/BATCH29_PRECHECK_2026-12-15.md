# Batch 29 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 28, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 29 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 113 (batch 28, indices
108–112 — ሥጋነሰ, ሥጥጣ, ረስየ, ረውየት, ራውያን — has been ruled and applied,
with the cascade ወሥጋነሰ and Kit's own wording on ነፍሰ), checking every
candidate against the live layer read-only (`bible_v2.db`, `mode=ro`). (The
Lampy study copy named in older passes, `bulk_layer2_variants.json`, is not
present on the host; the local `BULK_RUN_2026-12-14.json` is the same list the
batch-25–28 walks used, and its indices 92–96, 97–101, 103–107 and 108–112
reproduce batches 25, 26, 27 and 28 exactly, which cross-checks the
numbering.) **No skip was needed**: indices 113–117 — ሬያተ, ርሱሐተ, ርስሑ,
ርስዓታ, ርትዓተ — are all one-token forms, all currently null-gloss in the
layer, all route `unresolved` with recorded target NULL. (The batch-28 lesson
is applied throughout this dossier: a row's state is reported as gloss-null
vs glossed exactly, never inferred from its route — item 1's pair-head ወፍ
carries a `segmentation` route with a **null** gloss and is therefore NOT
settled.) The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ
are not in this stretch of the list and were not passed; neither of the two
known split-word pairs awaiting their own rulings (ትእም + ርተ at 3M 1:13,
ወፈ + ጠሮ at 3M 4:10) is in this stretch either — but item 1 *is* a split-word
pair of a new find (ወፍ + ሬያተ at 3M 9:13), presented there for its own
artifact ruling as part of this batch, with an adjacency caution about ወፍ's
recorded segmentation target recorded at the item. Live glossed totals
verified before the walk: **4,131 forms / 13,041 tokens** (null-gloss residue
5,145 forms / 9,253 tokens of 9,276 forms / 22,294 tokens in all; the FK
baseline is the standing 176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded. None carries a recorded target, so no
recorded-target chain can fire for any of them; none is a recorded construct
of a glossed stem, so the uncited-construct class cannot fire either. All
five stay case-by-case for ruling, at the grades stated. There is no hold in
this batch. The batch-28 cascade check is reported in its own section below
the flags: **two chain candidates exist** (ኢረስየ and ወረስይዋ, both recording
batch 28's ረስየ as their target), and they are the first cascade candidates
any batch's check has found outside its own batch.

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
transcriptions, no apparatus; the TEI spellings of all five items
spot-checked — ሬያተ and the ወፍ / ሬያተ spacing stand in
LIT5839ThirdEthioMaccabees.xml, ርሱሐተ in the same file, ርስሑ and its doublet
ርሱሕ together in LIT5840SecondEthioMaccabees.xml's 9:25 line, ርስዓታ and
ርትዓተ in LIT1819Maccab.xml — as the grid has them); the local study copy of
`canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82 canon files,
518,791 tokens) — reachable this pass, so canon attestation counts are cited
and were re-read from that file. The Wikisource community draft translations
(CC BY-SA 4.0, via Amharic) are cited only as sense corroboration where they
render the verse at all — they are a draft, not an authority. Books 93
(items 4–5) are Ge'ez-only by Kit's ruling, so no draft rendering is claimed
for them; the 3 Meqabyan draft is cited at items 1 and 2 and at flags 2, 4,
6, 7 and 8, whose verses it renders, and the 2 Meqabyan draft at item 3's
passage (its rendering of the passage is loose and its verse numbering in
this chapter does not map one-to-one; it is cited for the frame only).

A note on the batch's shape: three of the five items belong to one word
family — ረስሐ "to be defiled" and its derivatives (items 2 and 3, standing
in sister passages at 3M 9:31 and 2M 9:25, the two books' parallel purity
discourses) — and the flags are dominated by the batch's own verses to a
degree no earlier batch has matched: **sixteen wrong live glosses, 31
tokens**, five of them in item 1's single verse (3M 9:13) and four in item
4's (1M 12:13). Two flags are the largest single wrong rows since batch
28's ነፍሰ: ሣዕረ (6 tokens, "grass" wearing "waterskin") and ዘኢይሠምር
(6 tokens, "that does not serve" wearing a verb "to croak"). Three HIGHs
(items 3, 4, 5 — item 4 with a demotion condition stated), one HIGH of
identification (item 1, an artifact pair), one at MEDIUM, at the top of
the band (item 2).

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Sixteen flags, 31 tokens in all, in the five items' verses and their
immediate passages. Every row below was re-read from the live DB in this
pass; all carry non-null glosses, so any correction Kit orders **replaces**
an existing gloss and changes no totals. Repair is a ruling-batch matter,
not part of this pre-check. The recurring mechanism is the citation-word
class in its several shapes: flags 11 and 14 wear entries whose own
citations contain the flagged form itself; flags 6, 7, 9, 12, 13 and 16
wear the entry of a different word altogether (in flag 9's case the wrong
target is recorded on the row); flag 1 is a homograph folded to the wrong
of two entries; flag 15 wears the entry of the participle its own string
accompanies inside a citation. Flag 7's counter-gloss carries a disclosure
about its evidence, stated there.

1. **ሣዕረ (6 tokens: 1M 9:1; 1M 14:12; 1M 25:12; 1M 27:6; 2M 14:29;
   3M 9:13, item 1's verse) — "grass" wearing "waterskin".** Its live
   gloss (route `fold_dillmann`, no entry recorded) is the brief string
   "waterskin" — the fold took the homograph entry n1942, **ሣዕር** "uter
   vid. sub ሳእር" (a leather bottle). The grass lexeme is the other
   entry: n1937 **ሣዕር**, "subst., plerumque m., Pl. አሥዕርት [Aethiopes et
   Arabes **herbas, quibus terra obsita est**, cum pilis corporis
   comparant…]" — the entry itself records that the word names both the
   body's hair and the herbs that cover the earth. **All six tokens were
   read in this pass, and every one is the grass**: rain withheld and
   "they do not sprout ሣዕረ for beast or wild animal" (1M 9:1); the calf
   "that grazes on ሣዕረ" in the golden-calf retelling (1M 14:12); "he
   makes ሣዕረ sprout for the animals below" (1M 25:12); the Genesis
   collocation "and all ሣዕረ and the trees… and the fruits that bear
   fruit" (1M 27:6); "as the earth brings forth ሣዕረ when the rain
   strikes it" (2M 14:29); and item 1's verse, where it sprouts beside
   the fruits (3M 9:13). No token is a waterskin, and none is hair.
   Counter-gloss available: "grass" (n1937). Removed gloss, whole:
   "waterskin".
2. **ለደመናት (1 token: 3M 9:13, item 1's verse) — "to the clouds"
   wearing the "to harden" entry.** Its live gloss (route
   `dillmann_body`, entry n9393) is the text of **አጽንዐ** (n9393: "II,1
   durum et firmum reddere, indurare, obfirmare…") — a causative verb
   "to make hard". The form is ለ + ደመናት, the plural of **ደመና** (n7880:
   "subst., coll. et Sing., **Pl. ደመናት: nubes**, nubila…") — the entry
   itself presents this plural: "ወአዘዞሙ ለደመናት ከመ ያውርዱ ዝናመ ዲበ ምድር —
   and he commanded the clouds to bring down rain upon the earth", and
   the draft renders it so ("He commanded the clouds to rain upon the
   Earth"). Nothing is hardened in the verse. Counter-gloss available:
   "to the clouds" (n7880). Removed gloss begins: "II,1 durum et firmum
   reddere , indurare , obfirmare : ዋዕየ፡ ፀሓይ፡ ያየብሳ፡ ለምድር፡ ወለጽቡ".
3. **ያውርዱ (1 token: 3M 9:13, item 1's verse) — "that they bring
   down" wearing the ዐቈረ entry.** Its live gloss (route `dillmann_body`,
   entry n7098) is the text of **ዐቈረ** (n7098, whose text opens with an
   etymology of roots in עקר). The form is the causative imperfect of
   **ወረደ** (n6556: "I,1 … descendere") — አውረደ "to bring down": the
   clouds are commanded "ከመ ያውርዱ ዝናመ — to bring down rain". No
   uprooting or sterilising (ዐቈረ's field) is in the verse. Counter-gloss
   available: "that they bring down" (n6556). Removed gloss begins:
   "I,1 [vicina sunt عَجَرَ et multae radices Arab. Syr. et Hebr., ab עק
   incipientes, quas e".
4. **ንትፈሣሕ (1 token: 3M 9:13, item 1's verse) — "that we rejoice"
   wearing the "clear, shining" participle.** Its live gloss (route
   `dillmann_body`, entry n5451) is the text of **እሙር** (n5451: "part.
   clarus, illustris, pellucidus (cfr. አሚር)…") — a participle "clear,
   illustrious". The form is ን + ትፈሣሕ, the 1cp imperfect of ተፈሥሐ "to
   rejoice" (ፈሥሐ family, n9874's root note): "ከመ ንትፈሣሕ ኀቡረ
   በእግዚአብሔር — that we may rejoice together in God", and the draft
   renders it "and be joyful in unity". Nothing shines in the clause.
   Counter-gloss available: "that we rejoice" (ፈሥሐ family). Removed
   gloss begins: "part. clarus , illustris , pellucidus (cfr. አሚር፡):
   ከመ፡ ደመናት፡ ወነፋሳት፡ ወዝናማት፡ እሙራ".
5. **ኀቡረ (1 token: 3M 9:13, item 1's verse) — "together" wearing the
   "baptistery" entry.** Its live gloss (route `dillmann_body`, entry
   n8798) is the text of **ምጥማቅ** (n8798: "subst. m. et fem. locus
   baptismi, baptisterium…") — a baptismal font. The form is the adverb
   **ኀቡረ** "together, jointly" (of ኀበረ, n4543, "conjunctus,
   consociatus fuit"): "ንትፈሣሕ ኀቡረ — we rejoice together", draft "in
   unity". No font is in the verse. Counter-gloss available: "together"
   (n4543 family). Removed gloss begins: "subst. m. et fem. locus
   baptismi , baptisterium : si aqua fluens est ውስተ፡ ምጥማቅ፡ Const".
6. **ዘተምሕሩ (1 token: 3M 9:31, item 2's verse) — "which they were
   taught" wearing the saints'-lives book entry.** Its live gloss
   (route `segmentation`, recorded target ተምሕሩ, entry n889) is the text
   of **ሐዊ** (n889: "subst.; መጽሐፈ ሐዊ: inscriptus est liber magnae
   molis, in quo de vitis Sanctorum…") — the entry for the great
   hagiographic collection. The form is ዘ + ተምሕሩ, the 3mp perfect of
   ተምህረ "to be taught": "ወኢዓቀቡ ትእዛዘ እግዚአብሔር ዘተምሕሩ — they did not
   keep the commandment of God which they were taught", and the draft
   renders it "the Lord's Command which they had learned". No book is
   in the verse. Counter-gloss available: "which they were taught"
   (ተምህረ). Removed gloss begins: "subst. ; መጽሐፈ፡ ሐዊ፡ inscriptus est
   liber magnae molis, in quo de vitis Sanctorum de ali".
7. **ወሰገለ (1 token: 3M 9:31, item 2's verse) — "and sorcery" wearing
   the "medicine" entry.** Its live gloss (route `dillmann_body`, entry
   n10052) is the text of **ፈውስ** (n10052: "subst., Pl. ፈውሳት: medela,
   sanatio, curatio…") — "medicine, healing". The form is ወ + ሰገለ, in
   the verse's catalogue of forbidden practices: "ወተጠይሮ በኮከብ ወሰገለ
   ወጣዖተ ወፍትወተ — and divining by a star, and sorcery, and idols, and
   lust"; the draft renders it "sorcery". Disclosure: ሰገለ's own entry
   (n3050) is a root note ("rad. inus."), so the counter-gloss rests on
   the family's attested divination vocabulary (ሰገል, መሰግል) and the
   draft, not on a presented headword gloss; the flag itself — a healing
   noun's entry on a divination verb in a sin-list — is certain.
   Counter-gloss available: "and sorcery" (n3050 family). Removed gloss
   begins: "subst. ( m. ), Pl. ፈውሳት፡ medela , sanatio , curatio :
   ፈውስ፡ ይከውነከ፡ ለሥጋከ፡ Prov. 3,8;".
8. **ወፍትወተ (1 token: 3M 9:31, item 2's verse) — "and lust" wearing
   the "dizziness" entry.** Its live gloss (route `dillmann_body`,
   entry n2335) is the text of **መርዝም** (n2335: "subst. titubatio,
   vertigo, tremor, ut videtur…") — the dizziness drunkenness brings
   (the entry's own text is the drunkenness complex batch 28's flag 7
   met). The form is ወ + ፍትወተ, construct of **ፍትወት** (n10002: "n.
   act. et subst., Pl. ፍትወታት: **cupiditas, concupiscentia, appetitus,
   libido**") — the last member of the verse's sin-list, draft "evil
   desires". No dizziness is in the verse. Counter-gloss available:
   "and lust" (n10002). Removed gloss begins: "vel መርዝም፡ subst.
   titubatio , vertigo , tremor , ut videtur: እምስካር፡ ይትወለድ፡ ምርዓት፡ ወ".
9. **ዘኢይሠምር (6 tokens: 1M 4:31; 1M 17:5; 1M 36:28; 2M 1:9; 2M 5:7;
   3M 9:31, item 2's verse) — "that does not serve" wearing the verb
   "to croak".** Its live gloss (route `dillmann_body`, recorded target
   ነቀወ, entry n4885) is the text of **ነቀወ** (n4885: "I,1 et I,2 [نَقَّ]
   coaxavit, glocitavit, sonuit…") — the croaking of frogs and ravens.
   The form is ዘ + ኢ + ይሠምር, of **ሠምረ** (n1726 family): at item 2's
   verse it closes the catalogue — "ወኵሎ ዘኢይሠምር እግዚአብሔር — and
   everything that does not serve God" — and its suffixed sibling
   ዘኢይሠምሮ (2M 9:25) already carries Kit's ruling "served" in this
   layer, the family's ruled shade (batch 1's ሥምር family ruling).
   Nothing croaks in any of the six verses. Counter-gloss available:
   "that does not serve" (n1726 family; Kit's family precedent).
   Removed gloss begins: "I,1 et I,2 [نَقَّ coaxavit , glocitavit ,
   sonuit ; نَقَعَ vocem , clamorem edidit ; نَقَعَ نَ".
10. **ወመባልዕት (2 tokens: 2M 9:25, item 3's verse; 3M 6:9) — "and
    foods" wearing the "inclination" entry.** Its live gloss (route
    `dillmann_body`, entry n800) is the text of **ሕንቃቄ** (n800:
    "subst. (meticulosus natura, Lud.) propensio, proclivitas…") — an
    inclination or propensity. The form is ወ + መባልዕት, the plural of
    **መብልዕ** (n3803: "subst., **Pl. መባልዕ et መባልዕት: edulium, esca,
    cibus, pabulum**") — the correct entry presents this very plural:
    at 2M 9:25, "ወመባልዕት ርኵሳት እለ ኢእዝዙ ውስተ ሕግ — and foods of unclean
    things that are not commanded in the law". No inclination is in
    either verse. Counter-gloss available: "and foods" (n3803).
    Removed gloss begins: "subst. (meticulosus natura, Lud.) propensio
    , proclivitas : ኢይኩን፡ በላዕሌክሙ፡ ነውረ፡ እኩየ፡".
11. **ይግብሩ (2 tokens: 2M 5:3; 2M 9:25, item 3's verse) — "they do"
    wearing the "to shine" entry.** Its live gloss (route
    `segmentation`, recorded target ግብሩ, entry n236) is the text of
    **ተለምዐ** (n236: "III,1 splendere, enitere…") — and that entry's own
    citation contains the string that made the match: "በውስተ እደ ኬንያሁ
    ይትለማዕ **ግብሩ** — in the craftsman's hand his work shines" (Sir.
    38). Our form is the 3mp imperfect of **ገብረ** "to do, make"
    (n8435 family): "እስመ ዘንተ ኵሉ ይግብሩ ኃጥአን — for all this sinners
    do". No shining is in either verse. Counter-gloss available: "they
    do" (n8435 family). Removed gloss begins: "III,1 splendere ,
    enitere : በውስተ፡ እደ፡ ኬንያሁ፡ ይትለማዕ፡ ግብሩ፡ ἐν χειρὶ τεχνιτῶν ἔργον ἐπ".
12. **ፈጣሪሃ (3 tokens: 1M 12:13, item 4's verse; 3M 3:6; 3M 10:13) —
    "her Creator" wearing the "eclipse" entry.** Its live gloss (route
    `dillmann_body`, entry n9145) is the text of **ጽልመት** (n9145: "n.
    act. et subst. obscuratio, defectus, eclipsis, solis…") — the
    darkening of the sun. The form is **ፈጣሪ** (n10102: "n. ag.
    **creator, conditor, auctor**, sc. Deus") + the suffix -ሃ: at item
    4's verse, "ወከመ ኢታእምር **ፈጣሪሃ** እግዚአብሔርሃ — and that she not
    know her Creator, her God". No eclipse is in any of the three
    verses. Counter-gloss available: "her Creator" (n10102). Removed
    gloss begins: "n. act. et subst. , m. et fem. obscuratio ,
    defectus , eclipsis , solis: ጸልመት፡ ፀሓይ፡ ሶበ".
13. **እግዚአብሔርሃ (2 tokens: 1M 12:13, item 4's verse; 1M 13:14) —
    "her God" wearing the "to praise" entry.** Its live gloss (route
    `dillmann_body`, entry n5795) is the text of **አእኰተ** (n5795:
    "II,1 laudibus celebrare, laudare, praedicare…") — a verb "to
    praise". The form is እግዚአብሔር (n8605, glossed throughout this
    layer) + the suffix -ሃ: "ፈጣሪሃ እግዚአብሔርሃ — her Creator, her God".
    No praising verb is in either verse. Counter-gloss available: "her
    God" (n8605). Removed gloss begins: "II,1 laudibus celebrare ,
    laudare , praedicare , honorem reddere alicui, c. Acc pers.;".
14. **ዘይሴስያ (1 token: 1M 12:13, item 4's verse) — "who nourishes
    her" wearing the "to clothe" entry.** Its live gloss (route
    `dillmann_body`, recorded target ዐረዘ, entry n7023) is the text of
    **ዐረዘ** (n7023: "I,2 vestire aliquem, vestitum praebere…") — and
    that entry's own citation betrays the mechanism: "maritus **ይሴስያ
    ወይዔርዛ**" — a husband *feeds* and *clothes*; the citation pairs
    two verbs, and our form is the first of them, **ሴሰየ** (n3015:
    "quadril. I … **alere, nutrire, cibum vel victum praebere,
    sustentare**"). In our verse the pair is feeding and raising:
    "ዘይሴስያ ወየሐንፃ — who nourishes her and brings her up". No clothing
    is in the verse. Counter-gloss available: "who nourishes her"
    (n3015). Removed gloss begins: "I,2 vestire aliquem, vestitum
    praebere vel parare alicui, c. Acc. pers.: maritus ይሴስያ፡".
15. **እምንዕሳ (1 token: 1M 12:13, item 4's verse) — "from her
    childhood" wearing the "hated" participle.** Its live gloss (route
    `fold_canon`, recorded target እምንእሳ, entry n9159) is the text of
    the **ጽልእት** entry (n9159: "part. odio habitus, invisus, odiosus,
    odibilis: ብእሲት ጽልእት **እምንእሳ** Jes. 54,6…") — "a wife hated
    እምንእሳ". The gloss defines the citation's participle; our form is
    the citation's other member, እም + ንዕስ "childhood" + -አ "her" —
    and in Jes. 54:6 itself the string means what it means here, "from
    her youth". In our verse it opens the life-span: "እምንዕሳ እስከ
    መዋዕለ ውርዙታ — from her childhood until the days of her
    maidenhood". No hatred is predicated of the form in either place.
    Counter-gloss available: "from her childhood" (እም + ንዕስ + -አ).
    Removed gloss begins: "part. odio habitus , invisus , odiosus ,
    odibilis : ብእሲት፡ ጽልእት፡ እምንእሳ፡ Jes. 54,6; F".
16. **ፍናዋተ (1 token: 1M 29:10, item 5's verse) — "ways of" wearing
    the "whatever is rough" entry.** Its live gloss (route
    `dillmann_body`, entry n4020) is the text of **መብእስ** (n4020:
    "subst., quidquid asperum et salebrosum est, ut locus, regio…") —
    whatever is rough and rugged. The form is the plural construct of
    **ፍኖት** (n10027: "subst., Pl. ፍናው et ፍናዌ, **Pl. Pl. ፍናዋት**…")
    — the correct entry presents this plural family: "ፍናዋተ ርትዓተ
    አፈቅር — the ways of uprightness I love" (item 5). Rough ground is
    not in the verse. Counter-gloss available: "ways of" (n10027).
    Removed gloss begins: "(etiam መብአስ፡ Lud.) subst. , m. et fem. ,
    quidquid asperum et salebrosum est , ut locus,".

Adjacency notes (unglossed verse-mates and near forms, not flags):
ፍሬያተ (1M 14:4, null-gloss, route `unresolved`) is item 1's rejoined
word standing bare in its own verse — a distinct row, awaiting the walk
in its own right; item 1's ruling, if given, glosses the pair at 3M
9:13, not this row. ርኵሳት (2M 9:25, null-gloss) is item 3's verse-mate —
the plural "unclean things", a whole word, not a fragment; it stands
first in batch 30's walk (index 118). ምግባራተ, ሰጊዶ and ለጣዖት (3M 9:31,
all null-gloss) and ኢእዝዙ (2M 9:25, null-gloss) have nothing to correct.
Verse-mates checked and **not** flagged: እጓለ (3M 9:13 — route
`dillmann_headword`, its own headword entry n5906; the dump leads with
the compound እጓለ እመሕያዊ's definition, which is the entry's grain, not
a wrong lexeme); ወይትዓቀቡ (2M 9:25, n7108 — the stem's own III,3 entry,
grain); ወእምግባር (2M 9:25, kit_ruling_segmentation — a Kit-route row,
stands by the standing precedent) and ዘኢይሠምሮ (2M 9:25, kit_ruling
"served", stands — it is flag 9's sibling, and the contrast is the
point: the suffixed form carries Kit's ruling, the unsuffixed form a
stranger's entry); ውርዙታ (1M 12:13, kit_ruling_variant, stands — and
see item 4, where it is evidence); አንጽሑ (1M 29:10, n5272, the
imperative's own entry) and ወአቀርበክሙ (n3320, own entry). Split-word
pairs noticed among unglossed forms in these verses: **one — item 1
itself** (ወፍ + ሬያተ, 3M 9:13); no other adjacent pair of non-words
presents as one word split in two.

Cascade check against batch 28 (Kit's class approval, 2026-12-15): the
forms batch 28 glossed (ሥጋነሰ "our flesh", ሥጥጣ "tear away", ረስየ "he
laid on him", ረውየት "watering", the artifact pair ራውያን + ወሳም, and its
cascade ወሥጋነሰ "and our flesh" — all verified live in this pass) and
its corrections carrying display-grade glosses (ኢየአምኑ "who do not
believe", ነፍሰ "breath (of life)" — Kit's own wording, route kit_ruling,
n5324 — ለመንግሥቱ "for his kingdom", ወቀብዖ "and he anointed him",
ተዓበየ "he magnified himself", ወበአሐቲ "and with one", ፈጸንተ "fever",
ወመሬት "and earth") were checked three ways. (a) Recorded-target chains
in the live layer: **two candidates** — **ኢረስየ** (1 token, 1M 21:5,
route `segmentation`, gloss null) and **ወረስይዋ** (1 token, 2M 1:9,
route `segmentation`, gloss null) both record **ረስየ** as their target,
and ረስየ was glossed by batch 28's item 3. The compositions are the
standing affix patterns: ኢረስየ = ኢ + ረስየ, "he did not lay on";
ወረስይዋ = ወ + ረስየ + -ዋ, "and he laid on her". These candidates were
*created* by batch 28's ruling — the batch-28 apply's own cascade took
only the batch-internal ወሥጋነሰ — so they stand ready for the next
fixpoint run, whenever it is made; they are reported here, not settled.
(b) The bulk lists (medium, low, still_unresolved): no entry outside
the batch-28 items' own records names any batch-28 form as a candidate
target — the string hits are the items' own records, ወሥጋነሰ's record
(already settled), ኢረስየ's record (candidate (a) above), and one
substring accident, ነፍሰቶሙ, whose candidates are ነፍሰክሙ and ነፍስቶሙ
and whose layer row records no target at all: **not** a chain candidate,
checked and excluded. (c) Uncited constructs: **none** — no unglossed
row is recorded as the construct of any batch-28 stem, and the
display-grade batch-28 glosses (incl. ነፍሰ "breath (of life)") have no
recorded constructs in the layer. Standing adjacency re-verified live
in this pass, all still unglossed: ምግባሮሙ (23 tokens, route
`segmentation`, recorded target ምግባሮ — which has no row in the layer,
so no chain can fire for it), ምግባሪከ (14 tokens, `unresolved`, target
NULL), ምግባሪነ (1 token, `unresolved`, target NULL) and ምግባሪክሙ
(3 tokens, `segmentation`, recorded target ምግባሪከ — itself unglossed,
so no chain can fire through it). **ወሳምራውያንሰ** (1 token, 2M 14:2)
also remains as batch 28 left it — route `unresolved`, gloss null, no
recorded target; **no batch-29 item touches the Samaritan word family**
(the batch's verses are 3M 9, 2M 9, 1M 12 and 1M 29, and no item's stem
or verse-mates reach 2M 14); it awaits the walk in its own right, as
does ፍሬያተ (1M 14:4), noted above.

---

## 1. ሬያተ — 3M 9:13 (1 token) — split-word artifact, with ወፍ

### Occurrence

**3M 9:13** — ወአዘዞሙ ለደመናት ከመ ያውርዱ ዝናመ ዲበ ምድር ወያበቍል ሣዕረ ወፍ ሬያተ
ዘአልቦ ኊልቍ ለሲሳየ እጓለ እመሕያው ከመ ንትፈሣሕ ኀቡረ በእግዚአብሔር — "And he
commanded the clouds (flag 2) to bring down (flag 3) rain upon the
earth, and to make grass (flag 1) sprout, and ፍሬያተ, whose number is
not (known), for the sustenance of the children of men, that we may
rejoice (flag 4) together (flag 5) in God." The verse is the creation
blessing at the head of 3 Meqabyan 9's discourse on God's governance:
9:12 has denied that anyone can fathom his wisdom, and 9:13–14 turn to
his provision — rain, grass, fruit, "and all the blessings… that God
showers on the children of men". The Wikisource 3 Meqabyan draft
renders the verse: "He commanded the clouds to rain upon the Earth,
grew the grass, and **grew fruits without number** to be food for
people, so that we might believe in the Lord and be joyful in unity"
— the draft reads the two tokens ወፍ ሬያተ as the one word they are,
and its "without number" is ዘአልቦ ኊልቍ, "for food" ለሲሳየ.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ማያተ, ሬማተ, አያተ, ኢያተ,
ፈያተ, ፍሬያተ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 3M 9:13. (One
of the six candidate strings is the word itself, minus the conjunction
that the split left on the head fragment: ፍሬያተ.)

### Evidence

The token is the tail of a word the witness split in two. The TEI
itself writes the pair as separate tokens (LIT5839, ch. 9: "ወፍ፡
ሬያተ") — a spacing split of the kind the layer has ruled on repeatedly
(batches 12, 20, 22, 26, 28) — and the head fragment stands in the
layer as **ወፍ** (1 token, this verse only), route `segmentation`,
recorded target ወፈ, **gloss NULL** — stated exactly, per the batch-28
lesson: the row is not settled, and a ruling here *adds* the pair's
record to both rows; it replaces no gloss. Rejoined, the pair is
**ወፍሬያተ** — ወ + ፍሬያተ, "and fruits of". Every test the artifact
identifications have used is met, and the first is stronger here than
in any earlier pair. (i) *The rejoined form is a real word, attested
whole in this corpus, in the same collocation:* at **1M 27:6** the
whole word stands as one token — "ወኵሎ ሣዕረ ወዕፀወ ዘበበዘመዱ **ወፍሬያተ**
ዘይፈሪ — and all the grass and the trees of their kinds, and the
fruits that bear fruit" (the Genesis 1 creation list) — grass and
fruits paired exactly as here; the bare construct **ፍሬያተ** stands at
1M 14:4 ("ለሰብእ ወለእኀስሳ **ፍሬያተ** ወሣዕረ ወአትክልተ — for man and for
the animals, fruits and grass and plants", its own row, still
unresolved) and prefixed at 1M 6:8 (በፍሬያተ); and the form is 3× in
canon. Its lexeme is **ፍሬ** (n9919: "subst., plerumque m., Sing. et
coll., **Pl. ፍሬያት**…") — ፍሬያተ is that plural in construct. (ii)
*The tail is not a word:* ሬያተ is attested nowhere — canon 0×, no
Dillmann headword, and of the bulk run's other candidate strings only
ፍሬያተ is a lexeme at all. (iii) *The head is not a word either:*
ወፍ occurs nowhere else in the corpus (its single occurrence is this
verse) and 0× in canon; as ወ + ዖፍ "and birds" it construes nothing —
birds are not sprouted by the verb ያበቍል, are not "without number for
the sustenance of men", and no bird is in the passage. (iv) *The frame
requires the word:* the verse's produce list (rain, grass, fruit) and
the relative clause (uncountable, for men's food) are the 1M 27:6 /
1M 14:4 collocation exactly. (v) *The draft reads it so* (above). One
adjacency caution, recorded so the apply does not trip on it: ወፍ's
recorded segmentation target is **ወፈ** — the held form of the standing
unruled pair ወፈ + ጠሮ at 3M 4:10. ወፍ and ወፈ are different rows at
different verses; this ruling concerns the 3M 9:13 pair only and does
not touch ወፈ or ጠሮ, which stand held as before.

### Analysis

*Attested:* the rejoined word whole in this corpus (1M 27:6, in the
same grass-and-fruit collocation; the bare form at 1M 14:4, prefixed
at 1M 6:8; 3× canon); the lexeme and its plural (ፍሬ n9919, Pl.
ፍሬያት); the head fragment's confinement to this verse; the draft's
"frew fruits without number". *Inferred:* that the witness's spacing
split one word into two tokens — the identification every previous
artifact ruling in this layer has rested on. *Unknown:* nothing
material; the split's mechanism (scribal spacing in the witness the
TEI transcribes) is the standing explanation for the class.

**Recommendation: split-word ARTIFACT — HIGH (identification).** Both
fragments take the artifact text, per the batch-12/20/26/28
precedent: ሬያተ as the tail of ወፍሬያተ "and fruits of" (ወፍ + ሬያተ,
3M 9:13), and ወፍ's row — whose present segmentation analysis is the
split's misreading of its head, and which carries no gloss to
replace — takes the pair's record with it. The rejoined form is
attested whole in this corpus; this ruling is the pair's completion.

---

## 2. ርሱሐተ — 3M 9:31 (1 token)

### Occurrence

**3M 9:31** — ወኢዓቀቡ ትእዛዘ እግዚአብሔር ዘተምሕሩ አላ ተምህሩ ሰጊዶ ለጣዖት ወኵሉ
ምግባራተ ርሱሐተ ዘኢኮነ መፍትወ ወተጠይሮ በኮከብ ወሰገለ ወጣዖተ ወፍትወተ ወኵሎ ዘኢይሠምር
እግዚአብሔር — "And they did not keep the commandment of God which they
were taught (flag 6), but learned worship of idols, and all the deeds
of ርሱሐተ, which is not permitted, and divining by a star, and sorcery
(flag 7), and idols, and lust (flag 8), and everything that does not
serve (flag 9) God." The verse is the indictment that closes 3
Meqabyan 9's first movement: 9:30 has the sacrifices rising to heaven
for the sins committed "in the worship of their idols", and 9:32
draws the moral — "all this they do in great sin, because they did
not want God to soften them, to save their souls". The Wikisource 3
Meqabyan draft renders the verse: "They learned to bow to idols and
**all improper, stained work**—fortune-telling by stars, sorcery,
idol worship, evil desires, and all the work the Lord does not love.
They did not keep the Lord's Command which they had learned" — the
draft reads our form as the defilement noun, in the list's head
position.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ርሱሐ, ርስሐተ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 3M 9:31.

### Evidence

Dillmann n2106: headword **ርስሐት**, "n. act. et subst., m. et fem.,
Pl. ርስሐታት: **pollutio, sordes, squalor, macula** (sensu physico et
ethico) Job 9,31; Job 11,15; Jes. 4,4; 1 Petr. 3,21; ῥυπαρία Jac.
1,21; σπῖλος Eph. 5,27… **culpa, crimen** Lit. Joh."; its Leslau tail:
"defilement, impurity, pollution, dirt, **uncleanness**, filth, crime,
guilt". The noun is glossed in this layer from this entry (1 token),
its absolute is 4× in canon, and its construct — **ርስሐተ**, the bulk
run's second target — is itself canon-attested (3×). The family
stands around it: the verb **ረስሐ** (n2101: "squalere, sordidum,
pollutum esse, de vestibus… de homine polluto… sensu ethico
ῥυπαρός"), and the participle ርሱሕ (n2104), item 3's doublet partner.
Our form is that construct with one letter's vowel written plene:
ርሱሐተ for ርስሐተ, the ሱ for ስ — the u written on the stem's second
letter, the same placement habit the family itself shows (ርሱሕ
beside the syncopated ርስሕት in n2104's own paradigm). The bulk run's
other target, ርሱሐ, would be the construct of the participle ርሱሕ
("deeds of the impure one"); the verse's list is a catalogue of
abstract practices — idol-worship, star-divination, sorcery, lust —
headed by the abstract noun of the same register, and the sister
passage (2M 9:25, item 3) works the same field with the family's
participle. The draft's "stained work" reads the abstract noun. The
TEI spelling is the grid's (LIT5839, ch. 9).

### Analysis

*Attested:* the stem noun and its senses (n2106, headword), glossed
in this layer; its construct form ርስሐተ (3× canon) and absolute
(4×); the family's spelling habit of placing the u on the second
letter (ርሱሕ, n2104); the verse's catalogue frame and the draft's
"stained work". *Inferred:* our form is that construct written with
the plene ሱ. *Unknown:* any attestation of the exact string ርሱሐተ
(canon 0×; no Dillmann headword or body hit for the string), and a
stated mechanism for the vowel placement beyond the family's own
variation.

**Recommendation: "uncleanness" — MEDIUM, top of the band.** The
batch-27 item-4 shape: the selecting target is the construct of a
headword noun glossed in this corpus and canon-attested in its own
right, the rival parse is answered by the verse's register, and the
single rendering is the n. act.'s central sense. What keeps it below
HIGH is the one letter whose vowel placement deviates from every
attested spelling of the construct, in a string attested nowhere. A
ruling accepts ርሱሐተ as ርስሐት's construct, written plene.

---

## 3. ርስሑ — 2M 9:25 (1 token)

### Occurrence

**2M 9:25** — ወይትዓቀቡ እምኵሉ ምግባር ርስሑ ወመባልዕት ርኵሳት እለ ኢእዝዙ ውስተ ሕግ
ወእምግባር ርሱሕ ዘኢይሠምሮ እግዚአብሔር እስመ ዘንተ ኵሉ ይግብሩ ኃጥአን — "And they
keep themselves from every work of ርስሑ, and foods (flag 10) of
unclean things that are not commanded in the law, and from a work of
ርሱሕ that God does not approve — for all this sinners do (flag 11)."
The verse is the righteous man's rule in 2 Meqabyan 9's purity
discourse: 9:24 has set out the narrow way (fasting, prayer, purity
of flesh, abstinence from unclean foods), and 9:26 answers with the
righteous who "turn away from all the evil ways God does not
approve". **The verse writes the word twice, in two spellings, in
parallel clauses** — ምግባር ርስሑ … ወእምግባር ርሱሕ — and the second
spelling is the layer-glossed one. The Wikisource 2 Meqabyan draft
renders the passage (its numbering in this chapter is loose): "As
for the righteous, they distance themselves from all works that the
Lord does not love" — cited for the frame only.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መስሑ, ምስሑ, ርስ, ርስሓ, ርስሕ,
ርስተ, ርስቱ, ርስታ, ርስት, ርስቶ, ርስነ, ርስን, ርስዓ, ርስዕ, ነስሑ, ንስሑ, ይስሑ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 2M 9:25. (Seventeen strings;
the operative evidence is not in the list — it is the verse's other
spelling, three clauses later.)

### Evidence

Dillmann n2104: headword **ርሱሕ**, "part. **squalidus, sordidus,
impuros**, de vestibus ῥυπαρός Jac. 2,2; Zach. 3,3; Zach. 3,4; de
argento…; sensu ethico, ἀκάθαρτος Koh. 9,2; ርኩስ ወርሱሕ Job 15,16;
**እለ ገብርዎ ለዝንቱ ምግባር ርሱሕ Clem. f. 82**; Clem. f. 85; Org.; reus,
noxius, sons…" — and that participle, in that spelling, is **glossed
in this layer** (3 tokens, route `dillmann_headword`, entry n2104),
standing in this very verse's second clause. Our form is the same
participle with its u written on the final letter instead of the
second: ርስሑ for ርሱሕ (ር-ስ-ሑ beside ር-ሱ-ሕ) — a vowel-placement
variant of one word, in one verse, in one construction (ምግባር +
the participle), with one referent (the defiled work the righteous
shun, which God does not approve). The TEI writes both spellings in
the one line (LIT5840, ch. 9), so the variation is the witness's own,
not an artefact of the grid. The family's spelling latitude is on
record in the entries themselves: n2104's paradigm gives the
feminine as ርስሕት beside plural ርሱሓት, and n2101's verb (ረስሐ) is
cross-referred to ረኵሰ — the root's vowels and sibilants move in this
family. Canon: ርሱሕ 1×, ርስሑ 0× — the doublet is this verse's, not
the canon's, which is exactly the configuration the doublet criterion
names. The bulk run's nearest strings (ርስሓ, ርስሕ — the syncopated
spellings) are the same participle's other shapes, not rivals; the
remaining fourteen are other roots' strings that the verse's second
clause excludes by identity.

### Analysis

*Attested:* the lexeme and its senses (n2104, headword), glossed in
this layer; the lexeme in this verse, in the glossed spelling, in
the parallel clause — with the entry's own citations presenting the
very phrase (ምግባር ርሱሕ, Clem. f. 82); both spellings in the TEI's
one line. *Inferred:* nothing beyond the identification — the two
spellings are one word. *Unknown:* any attestation of the exact
string ርስሑ outside this verse (canon 0×).

**Recommendation: "impure" — HIGH (same-verse spelling doublet).**
The doublet partner is a Dillmann headword glossed in this layer,
standing in the same verse in the same construction; the single
rendering is the participle's sense, as the entry's own cited phrase
(ምግባር ርሱሕ, "an impure work") fixes it. A ruling accepts ርስሑ as
ርሱሕ written with its vowel on the final letter.

---

## 4. ርስዓታ — 1M 12:13 (1 token)

### Occurrence

**1M 12:13** — ወከመ ኢታእምር ፈጣሪሃ እግዚአብሔርሃ በኩሉ ጊዜ ዘይሴስያ ወየሐንፃ
እምንዕሳ እስከ መዋዕለ ውርዙታ ወዓዲ እስከ መዋዕለ ርስዓታ ወእስከ ዕለተ ሞታ — "And
that she not know her Creator (flag 12), her God (flag 13), at any
time — (he) who nourishes her (flag 14) and raises her, from her
childhood (flag 15) until the days of her maidenhood, and further
until the days of her ርስዓታ, and until the day of her death." The
passage is 1 Meqabyan 12's portrait of the foreign woman who
worships Dagon (ደጎነ): 12:12 has her worshipping and honouring him,
learning from the demons "to do their will", and 12:14 continues —
"and further she will be deceived at the resurrection… for she did
not return to my law". The span is her whole life under feeding and
raising, told in stages: childhood (እምንዕሳ), maidenhood (መዋዕለ
ውርዙታ), our word, death (ዕለተ ሞታ). Book 93 is Ge'ez-only by Kit's
ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ርስታ, ርስዓ, ርስዓት, ርስዓን";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 12:13.

### Evidence

Dillmann n2125: headword **ርስዐት** (transcription rǝsʿat), "n. act.
et subst., plerumque m. **oblivio**: ርስዐት ዕሙቅ Sap. 16,11; Sap. 19,4;
… መከራሁ ለአእምሮ ርስዐት Fal. f. 23. **impietas** Sap. 14,16; Hen. 8,2;
Haim. Ab. 24"; its Leslau tail: "**forgetfulness, negligence,
impiety**". The verb is n2118 **ረስዐ** ("oblivisci… non curare,
negligere… impium esse adversum Deum"), and the sister noun **ርስዓን**
(n2126, "subst., impietas") is a different word — final ን for our
ት — not a parse of our string. Our form is the n. act. in the
spelling the canon itself writes — **ርስዓት**, with ዓ, 2× in canon
(Dillmann's headword writes ዐ; his own n2126 tail writes the family
with ዓ) — plus the 3fs possessive suffix **-አ**, "her": and that
suffix, on a life-stage noun after መዋዕለ, is paralleled inside this
very clause, where **ውርዙታ** is ውርዙት + -አ, "her maidenhood" (its
row a kit_ruling_variant, standing). The sense the verse selects is
the entry's first: the passage's purpose clause is "that she not
**know** her Creator… at any time" — her days are days of not-knowing
God, i.e. of forgetting him, and the n. act. of ረስዐ in its oblivio
sense is that state named. The impietas sense (Sap. 14:16; Hen. 8:2)
stands behind it and is recorded here, not folded into the gloss. One
rival reading is excluded by the lexicon itself: the life-stage
sequence might suggest "old age", but Leslau's note at n2118 states
expressly that the meaning "become old" given by his source 148
**belongs to ረሥአ (raśʾa), a different root** — it is not a sense of
ረስዐ or its n. act., and no rendering here takes it. Canon: ርስዓት
2×, ረስዐ 8×; the suffixed string ርስዓታ 0×.

### Analysis

*Attested:* the n. act. and its senses (n2125, headword; Leslau
"forgetfulness, negligence, impiety"); the stem in our spelling
(ርስዓት, 2× canon); the suffix -አ on a life-stage noun in this very
clause (ውርዙታ); the passage's own gloss on the sense (the purpose
clause "that she not know her Creator"); the express exclusion of
the "old age" sense (Leslau at n2118). *Inferred:* nothing beyond
the suffixation — attested stem + proven affix is the whole form.
*Unknown:* any attestation of the suffixed string itself (canon 0×);
Dillmann's headword writes the stem with ዐ where the canon and our
witness write ዓ.

**Recommendation: "her forgetfulness" — HIGH (unambiguous stem +
proven-affix analysis), with the demotion condition stated.** The
stem is canon-attested in this spelling, the suffix is proven by the
parallel form in the same clause, and the single rendering takes the
entry's first sense, which the verse's purpose clause selects. If
Kit holds that the ዐ/ዓ gap between Dillmann's headword spelling and
the attested stem, or the sense selection between "forgetfulness"
and "impiety", caps the grade, it demotes to MEDIUM, top of the
band — the batch-27 item-2 shape — with the same gloss either way.

---

## 5. ርትዓተ — 1M 29:10 (1 token)

### Occurrence

**1M 29:10** — ወኢትሑር ግድመ ግድመ ቅረቡኒ ወአቀርበክሙ እስመ ፍናዋተ ርትዓተ
አፈቅር ይቤ እግዚአብሔር ዘኵሉ ይመልክ አንጽሑ እደዊክሙ ኃጥአን ወጽልሕዋን ወአዕትቱ እከየ
ልብክሙ — "And do not go astray; draw near to me and I will draw near
to you, for the ways (flag 16) of ርትዓተ I love, says God who rules
all. Purify your hands, sinners and … and cleanse the wickedness of
your hearts." The verse is God's call in 1 Meqabyan 29's exhortation
(29:9: "plant in me, and I will save you, says God who rules all";
29:11: "and I will turn away my wrath from you and return to you in
… and in mercy") — a Malachi/James-shaped summons ("draw near to me
and I will draw near to you; purify your hands, sinners" — cf. Jac.
4:8), whose loved ways are named by our word and whose next clause
is the cleansing of hearts. Book 93 is Ge'ez-only by Kit's ruling; no
draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ርቱዓተ, ርትዓት, ርትዕተ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 29:10.

### Evidence

Dillmann n2204: headword **ርተዐት** (transcription rǝtʿat), "n. act.
**rectitudo**; et sensu physico, ut: …ይቀልል ርተዐቱ, facile est rectum
fieri Chrys. ho. 31; et ethico, ut: **ርተዐተ ልብ (opp. ጥውየተ ልብ)
probitas** F.N. 10,6"; its Leslau tail: "rectitude, probity". The
entry itself presents the noun's construct — ርተዐተ ልብ, "uprightness
of heart" — and our verse's next clause is about the heart ("cleanse
the wickedness of your hearts"). Our form is that construct written
with ዓ for ዐ: **ርትዓተ** — and the ዓ spelling of the stem is recorded
in the family's own material: the Leslau tail at n2201 (ርቱዕ, the
participle, glossed in this layer, 3 tokens) writes "**ርትዓት**
rǝtǝʿāt". The verb is n2197 **ረተዐ** ("rectum, directum, erectum
esse… justum esse, justam causam habere"), and the family's syncopated
noun ርትዕ (n2203, "subst. rectitudo", glossed in this layer, 2
tokens) stands beside the n. act. The bulk run's targets answer
themselves: ርትዓት is the stem (the entry's lexeme in its recorded
spelling); ርትዕተ would be the construct of the syncopated n2203 noun
— a different stem shape, without our ዓ; ርቱዓተ (5× canon) would need
a noun ርቱዓት attested nowhere, where the n2204 parse needs only the
recorded spelling variant. Canon: ርቱዕ 69×, ርትዕ 34×, ርትዓት 0× — the
n. act. in this spelling is lexicon-carried, as batch 28's item 4
was. The TEI spelling is the grid's (LIT1819, ch. 29).

### Analysis

*Attested:* the n. act. as a headword (ርተዐት, n2204) with its ethical
sense (rectitudo, probitas); the construct of the noun presented in
its own entry (ርተዐተ ልብ); our stem spelling in the family's Leslau
record (ርትዓት at n2201's tail); the family's two other members
glossed in this layer (ርቱዕ n2201, ርትዕ n2203); the verse's frame
(God's loved ways; hands purified; hearts cleansed). *Inferred:*
nothing beyond the derivation — headword noun in its recorded
spelling + the regular construct ending is the whole form.
*Unknown:* any attestation of the exact string ርትዓተ in canon (0×).

**Recommendation: "uprightness" — HIGH (lexicon attestation for the
form's stem in its recorded spelling + the construct presented in
the stem's own entry).** The batch-27 item-1 shape: the variant
spelling stands in the lexicon's own record for the family, the
entry cites the construct itself, and the single rendering is the
n. act.'s ethical sense — "the ways of uprightness", in a verse
whose next words are the cleansing of hearts, the entry's own cited
collocation.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሬያተ | 3M 9:13 | split-word ARTIFACT (pair: ወፍ + ሬያተ = ወፍሬያተ "and fruits of") | HIGH, identification (rejoined word attested whole in this corpus at 1M 27:6, in the same grass-and-fruit collocation, and at 1M 14:4 / 1M 6:8 in its bare and prefixed shapes; 3× canon; the tail is a word nowhere and the head occurs nowhere else; the draft reads "grew fruits without number"; ወፍ's row is gloss-NULL — the ruling adds the pair's record to both rows) |
| 2 | ርሱሐተ | 3M 9:31 | "uncleanness" | MEDIUM, top (construct of ርስሐት n2106 headword, glossed in the layer; the construct ርስሐተ is canon-attested 3×; our plene ሱ spelling attested nowhere; the abstract-noun parse selected by the verse's catalogue register and the draft's "stained work") |
| 3 | ርስሑ | 2M 9:25 | "impure" | HIGH (same-verse spelling doublet: ርሱሕ, a Dillmann headword glossed in this layer, stands in the parallel clause of the same verse in the same construction; the entry's own citations present the very phrase ምግባር ርሱሕ) |
| 4 | ርስዓታ | 1M 12:13 | "her forgetfulness" | HIGH, with demotion condition stated (n. act. ርስዐት n2125 headword, "oblivio… impietas"; the stem in our ዓ spelling is canon-attested 2×; the suffix -አ is proven by the parallel ውርዙታ in the same clause; the "old age" reading is excluded by Leslau's own note at n2118; if the spelling gap or the sense selection is held to cap the grade, MEDIUM top, same gloss) |
| 5 | ርትዓተ | 1M 29:10 | "uprightness" | HIGH (n. act. headword ርተዐት n2204, "rectitudo… probitas", whose entry itself cites the construct ርተዐተ ልብ; our ዓ spelling is Leslau-recorded in the family's tail at n2201; the family's participle and syncopated noun are glossed in this layer) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
If all five settle as recommended, **six** rows change from null — item 1's
pair has two fragments (ወፍ's row is gloss-null, verified, so the pair adds
a form as batch 28's pair did): **4,131 → 4,137 forms, 13,041 → 13,047
tokens** (+6/+6). The live-error flags at the head of this file — ሣዕረ
(6 tokens, "grass" wearing "waterskin", the n1942 homograph), ለደመናት
(1, "to the clouds" wearing አጽንዐ n9393), ያውርዱ (1, "that they bring
down" wearing ዐቈረ n7098), ንትፈሣሕ (1, "that we rejoice" wearing እሙር
n5451), ኀቡረ (1, "together" wearing ምጥማቅ n8798), ዘተምሕሩ (1, "which
they were taught" wearing ሐዊ n889), ወሰገለ (1, "and sorcery" wearing
ፈውስ n10052 — counter-gloss evidence disclosed at the flag), ወፍትወተ
(1, "and lust" wearing መርዝም n2335), ዘኢይሠምር (6, "that does not serve"
wearing ነቀወ n4885), ወመባልዕት (2, "and foods" wearing ሕንቃቄ n800),
ይግብሩ (2, "they do" wearing ተለምዐ n236), ፈጣሪሃ (3, "her Creator"
wearing ጽልመት n9145), እግዚአብሔርሃ (2, "her God" wearing አእኰተ n5795),
ዘይሴስያ (1, "who nourishes her" wearing ዐረዘ n7023), እምንዕሳ (1, "from
her childhood" wearing the ጽልእት entry n9159) and ፍናዋተ (1, "ways of"
wearing መብእስ n4020) — are likewise replacement-only if Kit orders
their correction (31 tokens in all); none is part of this batch's five.
The batch-28 cascade check found **two chain candidates** (ኢረስየ and
ወረስይዋ, both recording batch 28's ረስየ as target — see the cascade
section), which ride with the next fixpoint run and are not counted in
this batch; no construct candidates exist. The standing unglossed
relatives ምግባሮሙ (23), ምግባሪከ (14), ምግባሪነ (1), ምግባሪክሙ (3),
ወሳምራውያንሰ (1) and ፍሬያተ (1) were re-verified and await the walk in
their own right. The next forms down the list after this batch, ርኵሳት
(index 118) and ርጥብት (index 119), belong to batch 30's walk.
