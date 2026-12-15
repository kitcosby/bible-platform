# Batch 19 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 18, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 19 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from batch 18's last form
(መራራን, index 59), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). No settled form, no presented form and no standing
hold intervenes: the walk lands directly on indices 60–64 — መራናታ, መርስቱ,
መርዒቱ, መሳኬ, መስተዓግሠ — all one-token forms, all currently null-gloss with
route `unresolved` in the layer. The standing holds ለሌ (ruled by Kit
2026-12-15 to stay unresolved until a manuscript spelling surfaces — not
re-offered), ለሌሎሙ, ለታልየ and ሉብኦ are not in this stretch of the list and
were not passed. ሰበዎተ and ፈንዎቶሙ remain open questions (glossed, flagged in
batches 17 and 18), not front items. Live glossed totals verified before the
walk: **4,030 forms / 12,937 tokens** (null-gloss residue 5,246 forms /
9,357 tokens of 9,276 forms / 22,294 tokens in all).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. None carries a recorded target in the layer (all five
rows have `target` NULL), so no recorded-target chain fires; none is a regular
uncited construct of a stem carrying a display-grade gloss (item 3 is a
suffixed noun whose stem has no row in the layer at all). All five stay
case-by-case for ruling, at the grades stated.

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
dir's `canon_forms.json` (canon attestation counts); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus). The
Wikisource community draft translations (CC BY-SA 4.0, via Amharic) are cited
only as sense corroboration where they render the verse at all — they are a
draft, not an authority, and their verse numbering drifts by a unit in places
(1M ch. 5: their unit 26 renders grid 5:27).

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Five forms, 14 tokens in all. Every row below was re-read from the live DB in
this pass; all carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. Four of the five are the
recurring citation-word class: the form merely *occurs inside* the entry
whose text it wears (each row's own evidence says so: "form occurs in
Dillmann entry … only"). The fifth is a sweep-applied error, disclosed as
such under flag 5.

1. **ፈጠሮሙ (2 tokens: 2M 7:5; 2M 12:9, item 2's verse) — "he created
   them" wearing a "splendor" entry.** Its live gloss (route
   `dillmann_body`, entry n9558) is the text of **ጸዳል** "splendor,
   fulgor, claritas" — the row's evidence states the mechanism outright:
   "form occurs in Dillmann entry n9558 only". The form is ፈጠረ "creare,
   formare" (n10098) with the 3mp suffix -ኦሙ, and both occurrences are
   creation: 2M 12:9 "እስመ ፈጠሮሙ እምኀበ ኡሀለዉ — because he created them
   from where they were not" and 2M 7:5 "እንስሳ እለ ፈጠሮሙ እግዚአብሔር
   ለሲሳይክሙ — the beasts which the Lord created for your food". The
   Wikisource draft at 2M 12:9 renders "He created them", corroborating.
   Counter-gloss available: "he created them" (n10098).
2. **ወወሀቦ (5 tokens: 1M 5:30; 1M 27:19; 1M 28:41; 3M 2:15; 3M 8:3,
   item 5's verse) — "and he gave him" wearing a "sew" entry.** Its live
   gloss (route `dillmann_body`, entry n3153) is the text of **ሰፈየ**
   "subula contexere, suere" (to sew with an awl); the row's evidence
   again states "form occurs in Dillmann entry n3153 only". The form is
   ወ + ወሀቦ, from ወሀበ "dare" (n6398): 3M 8:3 "ወወሀቦ ብዕለ — and he gave
   him wealth", 1M 5:30 "ወወሀቦ ክፍለ ዓቢየ እምአኃዊሁ — and he gave him a
   great portion from among his brothers". Counter-gloss available:
   "and he gave (to) him" (n6398).
3. **ወካእበ (2 tokens: 1M 8:24; 2M 12:9, item 2's verse) — "and again"
   wearing a "green monkey" entry.** Its live gloss (route `fold_canon`,
   recorded target ወካዕበ, entry n12491) is a Leslau row: **ወዓግ**
   "Cercopithecus sabaeus, green monkey" — the fold matched our form to
   ወካዕበ, and the monkey entry's own citation passage happens to contain
   that spelling. The word in both our verses is the adverb ካዕበ "iterum,
   rursus, secundo" (n6311, which cites the very phrase ምዕረ ወካዕበ
   "semel atque iterum"). 1M 8:24 carries the proof inside itself: the
   verse opens with the correctly-glossed twin ወካዕበ (n6311) and then
   repeats the word as ወካእበ — "ወካዕበ ያነሥኦሙ ለምውታን ከመ ቅጽበተ ዓይን
   ወካእበ አመጽእ ለከ… — and again he raises the dead like the blink of an
   eye, and again I bring you…". 2M 12:9: "ወካእበ ውእቱ ነሥአ ነፍሶሙ — and
   again he took their souls"; the Wikisource draft renders "Again He
   separated their souls", corroborating. Counter-gloss available:
   "and again" (n6311).
4. **እምቍስሉ (1 token: 3M 8:3, item 5's verse) — "from his wound"
   wearing a "be healed" entry.** Its live gloss (route `dillmann_body`,
   entry n10051) is the text of **ተፈወሰ** III,2 "sanari, curari" — and
   that entry's own citations include this very form: "ከመ ይትፈወስ
   እምቍስሉ — that he be healed from his wound" (2 Par. 22:6). The form
   merely occurs inside the entry that glosses it: the batch-16
   ለሌዋውያን shape. The form is እም + ቍስሉ, from ቍስል "vulnus, plaga"
   (n3374) with the 3ms suffix: "ወፈወሶ እምቍስሉ — and he healed him from
   his wound". The Wikisource draft renders "He cured him of his
   wounds", corroborating the noun. Counter-gloss available: "from his
   wound" (n3374).
5. **ብዕሉ (4 tokens: 1M 21:9; 1M 25:17 ×2; 3M 8:3, item 5's verse) —
   "his wealth" wearing "fourth".** Its live gloss is the bare word
   "fourth" (route `fold_dillmann`, no entry number). The row's evidence
   shows this gloss was applied by the 2026-12-15 low-hanging sweep at
   HIGH grade under the blanket approval — the sweep's fold landed on a
   wrong target, and this pre-check discloses it as a sweep error of the
   same family as the ወይከውን miscount corrected at sweep-apply time.
   The form is ብዕል "divitiae, opulentia, opes" (n4073) with the 3ms
   suffix, and all four occurrences are wealth: 3M 8:3 "ብዕለ ዘይበዝኅ
   እምቀዲሙ ብዕሉ — a rich man, whose wealth was greater than his former
   wealth" (the verse's own second word is the absolute ብዕለ); 1M 21:9
   "ተወከሉ በብዝኃ ብዕሉ — they trusted in the abundance of his wealth";
   1M 25:17, of the righteous man's wealth that does not make God forsake
   him and that teaches the poor. "Fourth" (ራብዕ, n2186) has no path to
   this form. Counter-gloss available: "his wealth" (n4073).

Adjacency notes (unglossed verse-mates, not flags): ትዕግሥቱ "his patience"
(3M 8:3, item 5's verse; stem ትዕግሥት attested at n7355 — suffix analysis,
not batch-19 material); ወሚሎናት and ወደባትራተ (2M 4:19, item 1's verse —
further list items of the same furnishings catalogue); መዋዕሊከ "your days"
(1M 5:27, item 3's verse).

---

## 1. መራናታ — 2M 4:19 (1 token)

### Occurrence

**2M 4:19** — ወገብረ መራናታ ወሚሎናት ወጠረጴዛት ወደባትራተ ወባሕርያተ ወሖፃዳት
ወክብዓ ውጉዐ ለማሕቶተ ቅድሳት ወመንጦላዕት ከመ ይገብሩ በውስተ ቅዱሳተ ቅዱሳን እስራኤል
እመ አሥመርዎ ለእግዚአብሔር — "And he made a መራናታ, and ሚሎናት, and tables, and
ደባትራተ, and purses, and clasps … beaten work for the lamps of the
sanctuaries and the veils, as they made them in the Holy of Holies of
Israel, when they served the Lord." The verse is King Meqabis's catalogue
of temple furnishings (the chapter of the ለሌ passage, 2M 4:18). መራናታ
stands second word of the verse, first item of the list, object of
ወገብረ "and he made".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መራናታት, መራናት"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 2M 4:19.

### Evidence

Dillmann carries the lexeme under two pointer entries for the spelling
መራናት: n1227 "candelabrum, vid. sub መናራት" and n1228 "vid. sub ማር" — the
second is a homograph pointer to ማር (n1195), the Syriac title "dominus
(Mar)", which a furnishings catalogue excludes. The main entry is n1369
**መናረት**: "subst. peregr., sc. מְנוֹרָה, candelabrum (λυχνία) Ex. 38,13;
Ex. 40,4; Ex. 40,22. **At caeteris in locis reperitur forma መራናት
(transpositis liquidis)** Lev. 24,4; Num. 3,31; Num. 8,2-4; … Pl.
መራናታት 3 Reg. 7,35" — i.e. Dillmann expressly attests the metathesized
spelling መራናት as the form found in most places, with biblical citations,
and gives its plural as መራናታት (the bulk run's other one-edit target).
The appended Leslau material in the same entry concurs ("marānāt
candelstick, candelabrum, oil lamp"). Canon attestation: መራናት occurs
2× in the canon corpus (the Lev/Num lampstand passages); መራናታ itself
0× — a corpus hapax in this spelling either way. The Wikisource draft at
2M 4:19 renders the word "a candlestick" — singular — corroborating both
lexeme and number.

### Analysis

*Attested:* the lexeme "lampstand" in its metathesized spelling መራናት
(Dillmann n1227 pointer + n1369's express statement and citations); the
plural መራናታት (n1369). *Inferred:* our form መራናታ is that singular in
the accusative — the regular -a case ending (written አ) on an object of
ወገብረ; every item in the catalogue is governed by that verb. *Unknown:*
whether the witness intended a singular (so the draft translator read
it) or a collective; if a plural was intended, the form would be
መራናታት with its final ት dropped — the batch-18 መሥዋተ shape — but
nothing in the verse requires the plural, and the singular parse is
complete as written.

**Recommendation: "a lampstand (candelabrum)" — HIGH**, on lexicon
attestation of the variant lexeme itself plus the regular accusative
ending: no letter is missing and no mechanism is unproven under the
singular parse. The number question is disclosed above; the gloss is
number-marked singular, as the entry's lemma and the draft rendering
both have it.

---

## 2. መርስቱ — 2M 12:9 (1 token)

### Occurrence

**2M 12:9** — ወኢየአምሩ ሀበ ሀለዉ እስከ አመ ፈቀዶ እግዚአብሔር ከመ ያምጽኦሙ እምኀበ
ኢሀለዉ እስመ ፈጠሮሙ እምኀበ ኡሀለዉ ወካእበ ውእቱ ነሥአ ነፍሶሙ ወአግብአ መሬተ ውስተ
መርስቱ — "…they did not know where they were, until God willed to bring
them from where they were not — for he created them from where they
were not — and again he took their souls, and brought back the earth
into his መርስቱ." The verse is the resurrection passage: God reclaims
the dust of the dead. መርስቱ is the verse's last word, goal of ውስተ
"into" after ወአግብአ መሬተ "and he returned the earth/dust". (Two of
this verse's glossed forms are flagged above: ፈጠሮሙ, flag 1; ወካእበ,
flag 3.)

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ለርስቱ, መርስ, መርስን, መርስው,
መርስዒ, መርስዕ, መርዓቱ, መርዔቱ, ርስቱ"; missing: "no UNIQUE one-edit target
(Route F requires uniqueness); no segmentation or root resolution".
Refs: 2M 12:9.

### Evidence

Two lexemes stand one edit away. (a) **ርስት** "hereditas, heredium,
patrimonium" (n6524, with Pl. ርስታት and suffixed citations: "ወሀቦን
አቡሆን ርስቶን — their father gave them an inheritance", Job 42:15; Num.
27) — its suffixed form ርስቱ "his inheritance" (one of the bulk run's
targets) occurs **26× in the canon corpus**, a common form. (b) **መርስ**
"portus, tranquillum" (n2117, a harbour; also the pointer n1212 "portus,
vid. sub ረሰወ"). Neither መርስት nor መርስቱ is a Dillmann headword, and
neither occurs in the canon corpus. The Wikisource draft renders the
clause loosely — "the nature of the Earth returned to its earthliness" —
a paraphrase that decides neither lexeme and is recorded as such.

### Analysis

*Attested:* the noun ርስት "inheritance, patrimony" (n6524) and its
suffixed form ርስቱ in the canon (26×); the noun መርስ "harbour" (n2117).
*Inferred:* our form is ርስቱ with a መ- prefixed — "his inheritance /
his possession" — the only reading under which the clause construes:
what God "brings back" is መሬተ, the earth/dust of the bodies, and he
brings it back into his own possession, as he took their souls in the
clause before. The harbour lexeme cannot take መሬተ as its object
content ("he returned the earth into his harbour" construes in no
reading of the passage). *Unknown:* any warrant for the prefixed መ- —
no derived noun መርስት is attested in Dillmann, the Leslau rows, or the
canon corpus; whether it is a witness formation on ርስት or a scribal
prefix is not determinable from one token.

**Recommendation: "his inheritance" — MEDIUM.** The lexeme, its
suffixed form and the clause's sense are all first-hand; what keeps it
below HIGH is the unexplained prefixed መ-, the standing gap of this
shape (batches 17–18). The competing harbour reading is named and
excluded on the object, not silently dropped.

---

## 3. መርዒቱ — 1M 5:27 (1 token)

### Occurrence

**1M 5:27** — ወአንተኒ ርቱዕ ፈድፋደ ታፍቅሮ ለእግዚአብሔር አምላክከ በከመ አፍቀርከ
ወተአመንከ ዲበ ኵሉ መርዒቱ ወአንተ ግበር ፈቃደ ለእግዚአብሔር ከመ ይኑኅ መዋዕሊከ ዲበ ምድር
ወየሃሉ ምስሌከ — "And you are exceedingly upright; you love the Lord your
God as you loved him, and you trusted over all his መርዒቱ; and you, do
the will of the Lord, that your days may be long upon the earth and he
be with you." An exhortation verse; መርዒቱ is the object-domain of
ወተአመንከ "and you trusted", governed by ዲበ ኵሉ "over all".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መርዓቱ, መርዔቱ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation
or root resolution". Refs: 1M 5:27.

### Evidence

The root is first-hand: **ርዕየ** (also ርዐየ) I,1 "pascere, pastum
ducere" (n2318, Imperf. ይርዒ), with II,1 አርዐየ (n2319) and III,1 ተርዕየ
"pasci" (n2320). But the attested pasture noun of this root in Dillmann
is **ምርዓይ** "locus pascuus, pascuum, pascua (νομή)" (n2323) — a
different formation. The noun **መርዒት is attested nowhere**: no
Dillmann headword or body hit, no Leslau row (the marʿ- transcriptions
in the table belong to the wedding root መርዓ, n2313–2316), and neither
መርዒት nor መርዒቱ nor ርዒት occurs in the canon corpus. The -ቱ ending is
the proven 3ms possessive suffix (batches 14–17 passim). The Wikisource
draft (their unit 26, rendering this verse) reads "like He trusted you
over all **the people**" — the translator took the word in the flock
sense, the flock being the people, with the trust's direction reversed;
corroboration of the sense family only.

### Analysis

*Attested:* the root ርዕየ "to pasture" (n2318) and the proven -ቱ
suffix; the root's pasture noun under the formation ምርዓይ (n2323).
*Inferred:* መርዒቱ is a feminine-formation pasture/flock noun of the
same root with the 3ms suffix — "his flock" — the reading the verse's
frame (trust exercised "over all" of God's flock, in an exhortation to
a shepherd-figure) and the draft translation's "the people" jointly
support; "his pasture" (the place) is the same lexeme's other face and
cannot be formally excluded. *Unknown:* the missing evidence is named
plainly — **any attestation of the noun መርዒት itself**, in a lexicon or
in the canon; the መርዒት formation, as against attested ምርዓይ, has no
warrant beyond the root and this token.

**Recommendation: "his flock" — MEDIUM.** Root, suffix and sense are
sound; the grade is capped by the unattested noun formation, and the
place-reading "his pasture" is disclosed as the unexcluded alternative
within the same lexeme.

---

## 4. መሳኬ — 2M 3:9 (1 token)

### Occurrence

**2M 3:9** — ወለዕቡይኒ ይቤሎ እምድኅረ ስሕተ ሶበ ገብዓ ኀቤሁ በንስሐ በእንተ ድንጋፄከ
ወበፍርሃትከ እትዓደዋ ለኃጢአትከ እስመ አነ እግዚአብሔር መሳኬ ዚአከ ዘእፈዱ ኃጢአተ አብ
ላዕለ ውሉድ እስከ ሣልስ ወእስከ ራብዕ ትውልድ ወለእለሰ ያፈቅሩኒ ወየዓቅቡ ትእዛዝየ
እገብር ምሕረተ ምስሌሆሙ እስከ ትውልድ — "And to the proud he said, after his
error, when he returned to him in repentance: 'Because of your terror
and your fear they transgressed into your sin; for I am the Lord, your
መሳኬ, who visits the sin of the father upon the children to the third
and fourth generation, and to those who love me and keep my
commandments I do mercy unto generations.'" The second half is the
Decalogue formula of Ex. 20:5–6, nearly word for word. መሳኬ stands in
the self-predication slot: አነ እግዚአብሔር መሳኬ ዚአከ "I, the Lord, your
መሳኬ".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መላኬ, መሎኬ, መሳህ, መሳሊ, መሳሒ,
መሳቲ, መሳኪ, መሳዊ, መሳዌ, መሳጢ, ውሳኬ"; missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 2M 3:9.

### Evidence

The form መሳኬ is attested nowhere: no Dillmann headword or body hit,
no Leslau row, and 0 occurrences in the canon corpus (its near
neighbour መስኪ also 0). The only root that yields the shape is
**ሰከየ** I,1 (n2922), which carries two sense families: (1)
"confugere in locum vel ad aliquem — to flee to a place or person for
refuge; to approach with prayers, seeking help" (Num. 35; "ሰከይኩ ኀበ
እግዚአብሔር ወሰአልክዎ — I fled to the Lord and besought him", Sap. 8:21);
the Vocabularium gloss in the same entry gives ሰከየ as ተማሕፀነ "to
trust, take confidence". (2) "queri, incusare, accusare — to complain,
accuse, act as plaintiff" (Hen. 9; F.N. 43, where ዘይሰኪ is the actor,
the plaintiff). No derived noun of either family is cited in the
entry. The canonical occupant of this verse's slot is a different word
altogether: **ቀናኢ** "zelotypus, zelotes" (n3501), whose citations are
headed by Ex. 20:5 itself — but there is no lexical or paleographic
path from ቀናኢ to መሳኬ, and none is asserted. The Wikisource draft
renders the verse with the word passed over entirely ("I am the Lord
your Creator, who brings hardship upon children…"), so it offers no
reading.

### Analysis

*Attested:* the root ሰከየ with its two sense families (n2922, incl.
the Voc. gloss ተማሕፀነ); the verse's identity as an Ex. 20:5–6
paraphrase. *Inferred:* መሳኬ is an agent noun of ሰከየ predicated of
God with the 2ms suffix ዚአከ's referent — "your refuge": the one who
is fled to. The verse's own frame selects this family: the speech is
God's answer to a man who has *returned to him in repentance* after
terror and fear, forgiving his sin — and the entry's refuge citations
are precisely of fleeing *to the Lord*. *Unknown:* the form itself —
its agent-noun vocalism (መሳኬ) matches no pattern the passes have
proven for this root, and the accusation family yields a live second
reading, "your accuser" (God as the one who calls to account, which
the visiting-of-sins clause would then introduce). The two readings
diverge in meaning; that is the fork, stated, not smoothed over. The
canonical parallel's "jealous" is recorded as a third possibility with
no lexical path to this spelling.

**Recommendation: "your refuge" — MEDIUM, forked.** Kit's ruling
decides between "your refuge" and "your accuser"; the dossier's
recommendation is the refuge reading, on the verse's repentance frame
and the entry's usage, with the accusation reading named as live and
the jealous reading named as pathless. Nothing here is HIGH: the form
is unattested in every source on hand.

---

## 5. መስተዓግሠ — 3M 8:3 (1 token)

### Occurrence

**3M 8:3** — ወወሀቦ ብዕለ ዘይበዝኅ እምቀዲሙ ብዕሉ ወፈወሶ እምቍስሉ በእንተ ትዕግሥቱ
በኵሉ ዘበጽሖ እስመ ኮነ መስተዓግሠ ፈድፋደ — "And he gave to a rich man, whose
wealth was greater than his former wealth, and healed him from his
wound, because of his patience (ትዕግሥቱ) in all that befell him; for he
was መስተዓግሠ exceedingly." The verse closes the rich man's story: his
reward is ascribed to his endurance. መስተዓግሠ is the verse's
second-to-last word, predicate of ኮነ "he was", with ፈድፋደ "exceedingly"
after it. (Two of this verse's glossed forms are flagged above:
ወወሀቦ, flag 2; እምቍስሉ, flag 4; and ብዕሉ, flag 5.)

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መስተዓግስ, ወመስተዓግሠ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 3M 8:3.

### Evidence

The whole word-family is in Dillmann: the root **ዐገሠ** (n7351, "rad.
inus."); III,2 **ተዐገሠ** "se continere, abstinere — to restrain oneself,
abstain" (n7352, with ἐγκρατεύονται at 1 Cor. 7:9 among its citations);
IV,2 **አስተዐገሠ** (n7353); and the abstract noun **ትዕግሥት**
"abstinentia, continentia, temperantia, ἐγκράτεια" (n7355) — the very
noun whose suffixed form ትዕግሥቱ "his patience" stands in this verse
(adjacency note above). The agent noun መስተዓግሥ itself, however, is
attested nowhere: no Dillmann headword or body hit, no Leslau row, and
0 occurrences of either spelling (ሥ/ሠ) in the canon corpus. The
corpus's own spelling writes the final radical with ሠ where Dillmann's
house spelling is ሥ — the same letter-class the layer's proven folds
already treat (ሠ→ሰ). The Wikisource draft renders the clause "because
he had completely endured his tribulation", corroborating the patience
sense.

### Analysis

*Attested:* every member of the family except the agent noun itself —
root, reflexive stem, causative stem, and the abstract noun (n7351,
n7352, n7353, n7355). *Inferred:* መስተዓግሠ is the መስተ- agent noun of
the IV stem, "one who practices self-restraint, a patient man" — a
regular formation, and the verse fixes its sense twice over: the
abstract noun ትዕግሥቱ "his patience" two clauses earlier names the
quality, and መስተዓግሠ predicates the man who had it, intensified by
ፈድፋደ "exceedingly". *Unknown:* any attestation of the agent form
itself; and the final -ሠ's exact morphological value (nominative
agent noun with the witness's ሠ spelling, or an accusative -a written
on the ሥ radical) — the gloss is unaffected by the choice.

**Recommendation: "patient (self-controlled)" — MEDIUM, top of the
band.** Family, formation and verse all agree; the grade is capped
solely because the agent noun itself is lexicon-unattested — the
standing gap of this shape. It is the strongest of this batch's four
mediums.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | መራናታ | 2M 4:19 | "a lampstand (candelabrum)" | HIGH (lexicon-attested variant lexeme መራናት, n1227/n1369, + regular accusative) |
| 2 | መርስቱ | 2M 12:9 | "his inheritance" | MEDIUM (ርስት n6524, ርስቱ 26× in canon; prefixed መ- unexplained; harbour fork excluded on the object) |
| 3 | መርዒቱ | 1M 5:27 | "his flock" | MEDIUM (root ርዕየ n2318 + proven -ቱ; the noun መርዒት itself unattested — attested pasture noun is ምርዓይ n2323) |
| 4 | መሳኬ | 2M 3:9 | "your refuge" | MEDIUM, forked (root ሰከየ n2922 sense 1; live alternative "your accuser", sense 2; canonical "jealous" ቀናኢ n3501 has no path to this form; the form is unattested everywhere) |
| 5 | መስተዓግሠ | 3M 8:3 | "patient (self-controlled)" | MEDIUM, top of band (family n7351/7352/7353/7355 all attested; the agent form itself unattested) |

All five forms carry a recommendation; there is no honest-hold item,
and none falls in a class-approved category, so all five come to Kit
case-by-case. Item 4 is the batch's one true fork: the recommendation
is stated, the alternative is live, and the ruling is genuinely Kit's.
If all five settle as recommended: **4,030 → 4,035 forms,
12,937 → 12,942 tokens** (+5/+5; every batch form is one token with a
null gloss). The live-error flags at the head of this file — ፈጠሮሙ
(2 tokens, "he created them" wearing "splendor"), ወወሀቦ (5, "and he
gave him" wearing "sew"), ወካእበ (2, "and again" wearing "green
monkey" — with the correctly-glossed twin ወካዕበ standing in its own
verse), እምቍስሉ (1, "from his wound" wearing "be healed") and ብዕሉ
(4, "his wealth" wearing "fourth" — a 2026-12-15 sweep-applied HIGH,
disclosed here as a sweep error) — are likewise replacement-only if
Kit orders their correction (14 tokens in all); none is part of this
batch's five.
