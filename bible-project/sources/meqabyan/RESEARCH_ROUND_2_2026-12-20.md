# RESEARCH ROUND 2 — Meqabyan gloss layer (2026-12-20)

Read-only research round, part 2 of 2. Nothing applied; the live layer
stands at 5,889 forms / 17,750 tokens (79.6%); residue 3,387 forms /
4,544 tokens. All grades below are **provisional** — recommendations
for the next batch, not rulings.

## Headline results

**§1 Canon-string stem identification.** Live population recomputed:
**682 forms / 879 tokens** (segmentation-route, unglossed, recorded
stem not a gloss-layer row) — down from 714 forms at the batch-83
census. This pass worked the whole ≥2-token band: **123 forms / 320
tokens identified down to 121** — **91 forms / 251 tok cleanly (HIGH),
30 forms / 64 tok with a named fork (MEDIUM), 2 forms / 5 tok
unidentified** (ሬማት, ወም — both context-only leans, no gloss offered).
The remaining 559 population forms are all singletons (559 tok).

**§2 Widened-attestation retry.** betamasaheft.eu attempted again —
**still unreachable** (fetch failed with no HTTP status; the
project's own tracker reports the production site behind a firewall
returning 403). The retry ran on the in-house Dillmann-citation
route. All 20 batch-82 §2 forms are now accounted for: 5 settled
since the queue, and of the 15 live-queued: **HIGH 6 · MEDIUM 4 ·
BLOCKED 5**. No unglossed row's evidence cites a Beta maṣāḥǝft
attestation by name — the queue was the whole widened population.

**§3 Leslau-queue triage.** 36 forms triaged, each with one concrete
previously-untried in-house attempt: **10 yielded candidates (1 HIGH,
3 MEDIUM top, 6 MEDIUM), 25 still held** with the exact missing
witness named (Leslau CDG for 17 of the 25), 1 found already settled.
Headline: **ዓረፍት = "wall", HIGH** — n7057 ዐረፍት is a lexicon
attestation for the ዐ-spelled form itself, missed by the 5b pass.
And the **Ge'ez Psalter wording for 3M 7:2 was retrieved** (see §3):
Ps 26:3 (LXX) contains neither አመክሮ nor ዱኒ; ዱኒ sits exactly in
ሮዱኒ's slot in the verbatim psalm tail — candidate "…pursued me",
MEDIUM top. አመክሮ itself stays held.

---
# §1A — Canon-string identification, ranks 1–41

# Research R2 — Section 1A: canon-string stem identification, ranks 1–41

READ-ONLY research round (no DB writes, no applies). Live state verified 2026-12-20 via sqlite3 (read-only) against `bible_v2.db`: **all 41 forms are still live as `route='segmentation'`, `gloss IS NULL`**, with tokens and recorded target exactly as in the assignment; evidence strings are the builder's "unique parse …" notes (ወበሥርዓቱ carries the longer pass-4 chain note). Occurrences below are book:chapter:verse in books 93–95, read from `meqabyan_words` reconstructed by position. Dillmann citations are from `tables/dillmann/dillmann_entries.csv` (entry_n + headword; latin_gloss = full entry body).

Grades follow the standing discipline: HIGH only on lexicon attestation for the form/stem itself, unambiguous stem + proven-affix composition, or a homograph fork decided by the form's own occurrences (stated where used). Fold-only identifications (ዐ/ዓ, ዐ/ዕ classes) are graded MEDIUM and flagged.

---

## Blocks

**1. ርትዕት (5) | stem ርትዕተ | host n2203 ርትዕ (root ረትዐ n2197) | cited phrase form** — ርትዕተ occurs in entry bodies only in the phrase ሃይማኖተ፡ ርትዕተ፡ "faith of righteousness = orthodox faith" (so nn1259, 7903, 9388). | stem gloss: righteousness, uprightness, truth (rectum, jus, veritas) | composed: **righteousness; the right / orthodox (way, faith)** — all 5 occurrences are ፍኖተ፡ ርትዕት "the way of righteousness" or standalone (94:4:24; 95:1:4, 1:7 ×2, 1:8) | **HIGH** | note: the form itself is the feminine form ርትዕ + ት, not a headword; identification rests on the cited construct phrase + the n2203 lexeme.

**2. በአፈ (5) | stem አፈ | host n5952 አፍ | headword's stated construct/accusative form** — entry: "in st. constr. et in Acc. አፈ፡". | stem gloss: mouth (os) | composed: በ + አፈ = **by / in the mouth of; (with ሐፂን) by the edge of** — በአፈ፡ ሐፂን "by the edge of the sword" (94:1:2, 8:25), በአፈ፡ ነቢይ(ዩ) "by the mouth of the prophet" (94:2:10, 4:22), በአፈ፡ ሚካኤል (93:9:8) | **HIGH**.

**3. ከለዳውያን (5) | stem ከለዳውያነ | host n10981 ከልዳዊ | listed variant's plural** — entry gives variants ከሌዳዊ፡, ከለዳዊ፡ "Chaldaeus"; the stem is ከለዳዊ + plural -ያን in its construct/accusative dress (-ያነ). | stem gloss: Chaldean | composed: **the Chaldeans** (people/land in all 5: ብሔረ፡ ከለዳውያን, ንጉሠ፡ ከለዳውያን, ደቂቀ፡ ከለዳውያን) | **HIGH** | proper name; plural composition is the regular gentilic plural.

**4. ክቡራን (5) | stem ክቡራነ | host n6175 ክቡር | plural form cited in entry body** — part. "honoured, glorious, noble"; entry body cites ዕድው፡ ክቡራን፡ (Sir 44,1). Stem = plural ክቡራን in construct/accusative (-ነ). | stem gloss: honoured, glorious, noble | composed: **honoured / glorious ones, nobles** (93:3:6, 3:9; ክቡራን፡ ነገሥት "glorious kings" 93:33:8, 33:10; of precious stones 95:10:21) | **HIGH**.

**5. ወሌሊተ (5) | stem ሌሊተ | host n386 ሌሊት | cited adverbial form in entry body** — entry: "ሌሊተ፡ noctu" and the exact phrase መዓልተ፡ ወሌሊተ፡ (Isa 21:12; 60:11; 1 Thess 3:10; Esth 4:16). | stem gloss: night (nox) | composed: ወ + ሌሊተ = **and at night** — all 5 occurrences are the fixed pair መዓልተ፡ ወሌሊተ "by day and by night" | **HIGH**.

**6. ይሴብሕዎ (5) | stem ይሴብሕ | host n2690 ሰብሐ (I,2) | cited form in entry bodies** — n2690 cites ሰብሕዎ፡ and the form ይሴብሕዎ፡ itself appears at n3629 (ይሴብሕዎ፡ ወይቄድስዎ፡, Clem.). | stem gloss: to praise, magnify, celebrate (God) in praise | composed: ይ- (3pl impf.) + -ዎ (him) = **they praise him** — subject angels/the righteous, object God/Creator in all 5 (93:13:15, 28:1; 95:4:5, 4:6, 10:15) | **HIGH**.

**7. ገበርከ (5) | stem ገበር | host n8420 ገብረ (I,1) | paradigm form (perfect stem)** — stem is the perfect stem of ገብረ; form = perfect + 2ms subject ending -ከ. | stem gloss: to do, make, work | composed: **you (m.) did / made** — all 5 in conditionals: ለእመ፡ ገበርከ፡ ሠናየ / እኩየ "if you did good / evil" (93:7:15, 7:17 ×2, 13:16; 95:10:10) | **HIGH**.

**8. ቀደምት (4) | stem ቀደምተ | host n3618 ቀዳሚ | plural listed in the entry head** — entry: "adj., fem. ቀዳሚት፡, Pl. ቀደምት፡". Stem = that plural in construct dress. | stem gloss: first, former (primus, prior) | composed: **the first / former ones** — ቀደምት፡ አበው "the former fathers" (93:10:1, 11:5), ቀደምት "those before them" (93:24:20), opposed to ደኃርት "the last" (94:21:28) | **HIGH**.

**9. ብዕሎሙ (4) | stem ብዕሎ | host n4073 ብዕል | suffixed form cited in entry body** — entry cites ዘይገብር፡ ብዕሎ፡ (Jer 17:11). | stem gloss: wealth, riches, opulence (divitiae, opes) | composed: ብዕል + -ኦሙ (recorded parse ብዕሎ+ሙ) = **their wealth** — all 4 of sinners / others (93:25:16 ×2; 94:21:2; 95:5:16) | **HIGH**.

**10. ትትነሣእ (4) | stem ትነሣእ | host n4804 ተነሥአ (III,1, passive of ነሥአ n4801) | the form itself cited in the entry body** — entry: "ተንሥኦ፡ (sic) ትትነሣእ፡ συλλήψει συλληφθήσῃ Jer 41:3". | stem gloss: to be taken up, taken away, assumed | composed: ት- (2fs impf. passive) = **you (f.) will be taken up / raised** — all 4 occurrences are resurrection contexts, "you will be raised from the dead (እምውታን / እሙታን) and requited" (94:14:35, 14:36; 95:10:9, 10:10) | **HIGH** | sense note: lexeme sense is the passive "be taken up"; the Meqabyan occurrences fix the resurrection reading "be raised".

**11. ኄራን (4) | stem ኄራነ | host n4637 ኄር | plural listed in the entry head** — entry: "adj., fem. ኄርት፡, Pl. m. ኄራን፡". Stem = plural in construct dress. | stem gloss: good, excellent, upright (bonus, probus) | composed: **good men, the good** (93:28:8, 28:10; ኄራን፡ ነገሥት "good kings" 94:13:15; 94:20:10) | **HIGH**.

**12. አፉሁ (4) | stem አፉ | host n5952 አፍ | the suffixed form itself cited in the entry head** — entry lists pron.-suffix forms "አፉየ፡, አፉከ፡, አፉሁ፡ caet." | stem gloss: mouth (os) | composed: አፍ + -ሁ = **his mouth** (93:6:16, 6:32, 15:12; 94:17:9) | **HIGH**.

**13. ወአማልክቲከ (4) | stem አማልክቲከ | host n1108 አምላክ | plural stem of the headword + suffix** — አምላክ is itself plural in form ("Deus; gods"); አማልክት is its oblique plural stem (the stem of the whole አማልክቲሁ/አማልክቲከ family), + -ከ "your". | stem gloss: God; gods | composed: ወ + አማልክት + -ከ = **and your gods** — all 4 addressed to an idolater: "you and your gods whom you worship" (93:4:18, 4:19; 94:6:21, 7:2) | **HIGH**.

**14. ወአንቲሰ (4) | stem አንቲሰ | host n5739 አንተ | feminine paradigm form listed in the entry head + enclitic** — entry: "pron. pers. II Sing. m., fem. አንቲ፡"; -ሰ is the contrastive enclitic ("for one's part", as in አንተሰ / አነሰ in the same verses). | stem gloss: you (fem. sing.) | composed: ወ + አንቲ + -ሰ = **and you (f.), for your part** — all 4 in the address to the woman/city, paired with አነሰ "and I, for my part" (93:12:27, 12:34 ×2, 12:35) | **HIGH**.

**15. ወይትፌሣሕ (4) | stem ይትፌሣሕ | host n9875 ተፈሥሐ (III,2; root ፈሥሐ n9874, inus.) | imperfect stem; entry body cites the spelling variant ይትፌሥሓ (Herm.)** | stem gloss: to be glad, rejoice (gaudere, laetari) | composed: ወ + ይትፌሣሕ (3ms impf.) = **and he rejoices** (93:4:30, 13:4, 26:3; 94:4:32) | **HIGH**.

**16. ዓውዶሙ (4) | stem ዓውዶ | host n7253 / n7254 ዐውድ | prepositional use treated in n7254, which cites እለ፡ ዐውድክሙ "those around you" (Ezek 36:3,7) and እምነ፡ ዐውዶሙ (Josh 21:42)** | stem gloss: circuit, surroundings; (as prep.) around | composed: ዓውድ + -ኦሙ = **(those) around them** — all 4 are አሕዛብ፡ እለ፡ ዓውዶሙ "the nations that are around them" (93:14:24, 36:30, 36:36; 94:21:13) | **MEDIUM** | **fold caveat:** the form is spelled with ዓ, the headword with ዐ (ዐ/ዓ fold class) — identification is certain from the n7254 citation pattern, but it is fold-only, not letter-exact.

**17. ይመስሎ (4) | stem መስሎ | host n1259 መሰለ (I,1) | the form itself cited in the entry head** — entry: "ይመስሎ፡ ዝንቱ፡ ወልድ፡ ለጦቢት፡ Tob 7,2"; the recorded stem መስሎ is the entry's cited perfect form (መሰሎ፡ ይሰክብ "it seemed to him he was sleeping"). | stem gloss: to be like; to seem, appear | composed: ይ- (3ms impf.) + -ኦ = **he is like / it seems (to him)** (93:1:5, 1:23, 23:1; 94:3:22) | **HIGH**.

**18. ይእተ (4) | stem እተ | host n6672 ውእቱ | accusative form listed in the entry head** — entry: "Acc. sing. ውእተ፡, ይእተ፡" (fem. demonstrative, fem. of ውእቱ; cf. ይእቲ n7766). Recorded stem እተ is ይእተ minus its prefix ይ- of the parse. | stem gloss: that (fem.), her/it (acc.) | composed: ይእተ + following noun in acc. = **that** — ይእተ፡ አሚረ "on that day" (93:11:4, 28:51, 34:8), ይእተ፡ ጊዜ "at that time" (94:18:1) | **HIGH**.

**19. ይኩኑ (4) | stem ኩኑ | host n6290 ኮነ (I,1) | paradigm forms listed in the entry head** — entry: "Subj. ይኩን፡, Imperat. ኩን፡"; stem ኩኑ is the plural subjunctive stem. | stem gloss: to be, become, happen (fieri) | composed: ይ- + ኩኑ (3pl subj.) = **they (may) be / become** (94:1:7, 10:8 ×2; 95:1:18) | **HIGH**.

**20. ይወርድ (4) | stem ወርድ | host n6556 ወረደ (I,1) — dossier identification carried forward and decided** — BATCH83_DOSSIER §A.4 left stem ወርድ as a homograph fork: n6565 ወርድ "width (latitudo)" and n11754 ወርድ "rose (rosa)". Both are still live readings of the bare stem string, **but the form's own occurrences decide against both**: ይወርድ is the 3ms imperfect of ወረደ, and n6556's body itself cites ይወርድ repeatedly of things descending (ይወርድ፡ ጠል፡ Num 11:9; rain, Jes 55:10). | stem gloss (n6556): to descend, come/go down | composed: ይ- + ወርድ (impf. stem) = **he descends / goes down** — to punishment (93:13:9), of dew from God (94:14:31, 14:32), of rain (95:10:4) | **HIGH (fork decided by occurrences)** | fork: n6565 width / n11754 rose — neither fits any occurrence; dossier grade was MEDIUM, raised here only because the occurrences + the n6556 paradigm decide it.

**21. ይግበሩ (4) | stem ግበሩ | host n8420 ገብረ (I,1) | paradigm form (plural imperfect/subjunctive stem; entry gives Subj. ይግበር)** | stem gloss: to do, make, work | composed: ይ- + ግበሩ (3pl) = **they do / that they do** — all 4 verbal, mostly ከመ፡ ይግበሩ፡ ፈቃዶ / ትእዛዘ "that they do his will / your commandment" (93:29:5; 94:11:16; 95:1:19, 8:9) | **HIGH** | fork named and rejected: ግብር n8427 "work, deed" (noun) — the surface carries the verbal prefix ይ- and every occurrence is a finite clause, so the noun reading ("their work") does not parse.

**22. ምድሮሙ (3) | stem ምድሮ | host n1586 ምድር | suffixed construct form (entry cites ምድረ፡ passim in construct)** | stem gloss: earth, land, country (terra, regio) | composed: ምድር + -ኦሙ (recorded parse ምድሮ+ሙ) = **their land** — ፍሬ፡ ምድሮሙ "the fruit of their land" (94:4:5, 21:12; 95:3:7) | **HIGH**.

**23. ረሲዓን (3) | stem ረሲዓነ | host n2124 ረሲዕ | plural listed in the entry head** — entry: "adj., Pl. ረሲዓን፡". Stem = plural in construct dress. | stem gloss: impious, wicked, godless (impius, scelestus) | composed: **the wicked / impious ones** (93:22:4, 22:5; 94:15:3) | **HIGH**.

**24. ረድኤቶሙ (3) | stem ረድኤቶ | host n2354 ረድኤት | construct form cited in entry body** — entry cites ረድኤተ፡ ምስለ፡ ዳዊት (1 Par 12:33). | stem gloss: help, aid; helper (auxilium, adjutor) | composed: ረድኤት + -ኦሙ = **their help / their helper** — sent to them in their affliction, Moses and Aaron named as it (93:21:10, 28:51, 29:3) | **HIGH**.

**25. ሬማት (3) | stem ሬማተ | host: none found | unidentified in Dillmann** — exhaustive CSV search (headword, variant_forms, entry bodies, fold variants) returns no ሬማት / ሬማተ; the only near lexeme, ርኤም n11531 "wild bull, rhinoceros, unicorn", does not fit any occurrence. | stem gloss: — | composed candidate (context only): **Remath — a place in Moab (transliteration)**: ሀገሩ፡ ሬማት፡ ዘሞዓብ "his town, Remath of Moab" (94:1:6), ሬማት፡ ዘሞዓብ (94:3:1), ምድረ፡ ሬማት "the land of Remath" (94:3:3) | **UNIDENTIFIED (lexicon); context-only candidate caps at MEDIUM** | blocker: proper place name with no Dillmann entry and no other attestation found in this pass; per the name ruling a transliteration would suffice *if* Kit rules it a name, but no lexeme identification can be claimed.

**26. በሊዕ (3) | stem በሊዐ (recorded) | host n3794 በልዐ (I,1) | the form itself cited in the entry body as a fixed phrase** — entry: "በሊዕ፡ ወሰትይ፡ Koh 5:17; Job 1:4; Jes 22:13" (gerund/infinitive "eating"). | stem gloss: to eat, devour (edere) | composed: በ + ሊዕ (gerund) = **in eating** — all 3 occurrences are the pair በሊዕ፡ ወሰተይ / ወሰቲይ "in eating and drinking" (93:24:8, 24:9; 95:6:11) | **HIGH** | note: the recorded stem string ends -ዐ (በሊዐ) where the form and the Dillmann citation have -ዕ (በሊዕ) — a ዐ/ዕ graphic discrepancy in the builder's stem, not in the identification.

**27. በሥነ (3) | stem ሥነ | host n1869 ሥን | construct form cited throughout the entry body** — entry cites ሥነ፡ ገጻ, ሥነ፡ ላሕይ, ሥነ፡ ራእዩ, ሥነ፡ ምግባሩ etc. | stem gloss: beauty, excellence, form (pulchritudo, κάλλος) | composed: በ + ሥነ = **in / by the beauty (excellence) of** — በሥነ፡ ምግባሮሙ "by the excellence of their deeds" (93:19:13), በሥነ፡ ሕይወቶሙ (94:10:29), በሥነ፡ ላህዮሙ (94:19:12) | **HIGH**.

**28. ነገሮሙ (3) | stem ነገሮ | host n5200 ነገር | suffixed form cited in entry body** — entry cites እለ፡ ካልእ፡ ነገሮሙ (Hez 3:6). | stem gloss: speech, word, language (sermo, verbum) | composed: ነገር + -ኦሙ = **their speech / their word** (93:28:11; 94:19:12, 20:5) | **HIGH**.

**29. አብድንቲሆሙ (3) | stem አብድንቲሆ (recorded) | host n4157 በድን | plural listed in the entry head and the exact suffixed form cited in the entry body** — entry: "Pl. አብድንት፡" and "በዝኀ፡ አብድንቲሆሙ፡ Jes 5:13; 14:19; 22:2; Jer 7:33…". | stem gloss: corpse, dead body (corpus mortuum, cadaver) | composed: አብድንት (pl.) + -ኢሆሙ = **their corpses** — given as food for the birds, thrown away, lying where they fell (94:1:10, 7:9, 14:33) | **HIGH**.

**30. አኃዝዎሙ (3) | stem አኃዘ | host n5693 አኀዘ (I,1) | paradigm form (perfect stem)** — form = perfect 3pl አኃዙ (root ኀዘ, written with ዝ) + object -ዎሙ. | stem gloss: to seize, grasp, take hold of (prehendere, comprehendere) | composed: **they seized them** — and beat, bound, dragged them (93:3:4, 3:27; 94:5:6) | **HIGH**.

**31. አእምር (3) | stem እምር | host n5446 አእመረ (II,1) | paradigm form (subjunctive stem; entry cites ከመ፡ ያእምር)** | stem gloss: to know, perceive, recognise (cognoscere, scire) | composed: አ- (1sg subj.) + እምር = **I know / let me know** — "again I know exactly their names" (93:22:3), "I know what you answer" (95:5:4), in a wisdom conditional (94:16:1) | **HIGH**.

**32. አድኅኖሙ (3) | stem አድኅኖ | host n8025 አድኀነ (II,1) | paradigm form; the host entry itself alternates the ኀ/ኅ spelling inside its own text** (ያድኅን፡, አድኅኑ፡ beside አድኀነኒ፡, አድኅኖ፡ "salus"). | stem gloss: to save, deliver, free (liberare, servare, salvare) | composed: አድኅነ (perf. 3ms) + -ሙ = **he saved / delivered them** — all 3 in the Judges survey, አመ፡ አድኅኖሙ "when he delivered them" by prophets/judges (93:28:25, 28:26, 28:28) | **HIGH** | note: not a mere fold guess — the ኅ spelling is attested inside the host entry itself.

**33. ኢይትረከብ (3) | stem ይትረከብ | host n2264 ተረክበ (III,1; root ረከበ n2262) | imperfect stem of the listed headword** — entry: "III,1 acquiri, comparari, se assequendum praebere: እምአይቴ፡ ተረክበት፡ ጥበብ፡ Job 28:12". | stem gloss: to be found, be obtained | composed: ኢ- (neg.) + ይትረከብ (3ms impf.) = **it / he will not be found** — of a handful of dust in graves, of work not blessed, of a trace/path (93:10:5; 94:21:9; 95:9:10) | **HIGH**.

**34. እምድኅሬሆሙ (3) | stem ድኅሬሆሙ | host n8012 ድኅር | the exact suffixed form cited in the entry head** — entry: "ድኅሬሆሙ፡ (pron. suff. per ê, quasi praep. esset)… 2 Par 4:4"; entry also gives Adv. ድኅረ "after, afterwards (post, postea)". | stem gloss: back, rear; (adv./prep.) after, behind | composed: እም + ድኅሬሆሙ = **after them** — all 3 temporal/genealogical: "to them and to their seed after them", "those after them", "their seed after them" (93:14:19, 28:12, 28:18) | **HIGH**.

**35. እሞሙ (3) | stem እሞ | host n5442 እም | stem form cited in the entry body** — entry lists "Voc. Sing. እሞ፡" for እም "mother". | stem gloss: mother (mater) | composed: እሞ + -ሙ (i.e. እም with its -ኦሙ suffix complex) = **their mother** — marrying their mother, from their mother's womb, their mother's sister (93:4:32; 94:5:8, 5:9) | **HIGH** | parse note: the recorded segmentation እሞ+ሙ and the alternative እም+ኦሙ give the same sense; the stem string እሞ is entry-attested either way.

**36. ኪሩቤል (3) | stem ኪሩቤለ | host n6100 ኪሩብ | the form itself listed in the entry body as the plural** — entry: "Pl. ኬሩቤን፡ vel ኪሩቤን፡ … et ኪሩቤል፡ (gramm. § 32) Gen 3:24; 3 Reg 6:21; Jes 37:16; Ps 17:12…". Stem = that plural in construct dress. | stem gloss: cherub; (pl.) cherubim | composed: **the cherubim** (93:16:9; 95:4:5, 4:6 — paired with ሱራፌል "seraphim") | **HIGH**.

**37. ወሤመ (3) | stem ሤመ | host n1951 ሤመ (I,1) — dossier identification carried forward and decided** — BATCH83_DOSSIER §A.4 left a homograph fork: n1951 ሤመ "ponere, collocare; constituere, praeponere (to put, set; to appoint)" vs n13540 ሤመ "uncover, show" (a supplement entry, II). **The form's own occurrences decide for n1951**: ወሤመ፡ ላሌሆሙ፡ ገነውተ፡ አማልክት "he set idolatrous abominations over them" (93:1:7), ወሤመ … ዓቀብተ (93:1:21), ወሤመ፡ እምደቂቀ፡ ፄዋ … ውስተ፡ ቤቱ "he appointed some of the captives … in his house" (94:3:18) — all put/appoint, none "uncover/show". | stem gloss: to put, set; to appoint | composed: ወ + ሤመ (perf. 3ms) = **and he set / appointed** | **HIGH (fork decided by occurrences)** | dossier grade was MEDIUM; raised only on the occurrence evidence above.

**38. ወበሥርዓቱ (3) | stem ሥርዓቱ | host n1803 ሥርዐት | suffixed construct form of the headword** — entry: "dispositio, ordinatio, ordo; institutum, praeceptum, mandatum; lex, statutum", with construct ሥርዐተ፡ cited passim. | stem gloss: order, ordinance, statute, law | composed: ወ + በ + ሥርዓት + -ኡ = **and in / by his ordinance (law)** — always paired with ሕጉ "his law": በሕጉ፡ ወበሥርዓቱ፡ ለእግዚአብሔር (93:14:8, 21:20; 94:4:20) | **MEDIUM** | **fold caveat:** the form/stem are spelled ሥርዓት with ዓ, the headword ሥርዐት with ዐ (ዐ/ዓ fold class) — identification certain, but fold-only.

**39. ወወርኃ (3) | stem ወርኃ | host n6536 ወርኅ | accusative form of the headword** — the dossier's working note ("stem occurs in 2 entry bodies; no lexeme recorded") is superseded by the fuller entry text: n6536 gives ወርኅ "moon; month" with accusative/plural dress in -ኀ (አውርኀ፡ cited, Act 7:20; ወርኁ in phrases); ወርኃ is that accusative form. | stem gloss: moon; month (luna, mensis) | composed: ወ + ወርኃ (acc.) = **and the moon** — all 3 in creation/luminaries lists as object: ፀሐየ፡ ወወርኃ "the sun and the moon" (93:1:28, 5:16, 27:9) | **HIGH**.

**40. ዓረብ (3) | stem ዓረበ | host n7008 ዐረብ | variant spelling given inside the host entry itself** — entry: "occidens (west)… Arabia", and its supplement line reads "ʿarab n. pr. (place name) Arabia; አረብ፡, ዓረብ፡ ʿarab" — i.e. the ዓ spelling is entry-attested, not a bare fold. | stem gloss: west; Arabia | composed: **Arabia / the Arabs** — the entry's two senses are a fork, and the occurrences decide for Arabia: አድባረ፡ ዓረብ "the mountains of Arabia" in a list of lands (93:16:6), መንገለ፡ ዓረብ (93:19:3), ደስያት፡ ዓረብ "the islands of Arabia" in a lands list with India, Nubia, Saba, Egypt, Ethiopia (93:34:9); no occurrence is a "west" directional | **HIGH (fork decided by occurrences)** | fork: west (occidens) vs Arabia — Arabia in all 3 occurrences, as above.

**41. ዘእቀትል (3) | stem እቀትል | host n3450 ቀተለ (I,1) | paradigm form (1sg subjunctive stem; entry gives Subj. ይቅትል)** | stem gloss: to kill, slay (occidere, interficere) | composed: ዘ + እቀትል (1sg subj.) = **that I kill / I who kill** — all 3 are the Deut 32:39 echo in God's mouth: አነ፡ እግዚአብሔር፡ ዘእቀትል፡ ወአሐዩ "I am the LORD, who kill and make alive" (93:25:3, 30:10, 34:10) | **HIGH**.

---

## Section tally

| Outcome | Forms | Tokens |
|---|---|---|
| Identified cleanly (HIGH — incl. 3 homograph forks decided by the form's own occurrences: ይወርድ, ወሤመ, ዓረብ; no form is left with an *undecided* fork) | 38 | 141 |
| Identified with fold caveat (MEDIUM — identification certain, spelling fold-only: ዓውዶሙ → n7254 ዐውድ; ወበሥርዓቱ → n1803 ሥርዐት) | 2 | 7 |
| Unidentified in the lexicon (context-only candidate only: ሬማት) | 1 | 3 |
| **Total** | **41** | **151** |

**Forms whose stem could not be identified at all in Dillmann: ሬማት only** (3 tok) — a Moabite place name (94:1:6, 3:1, 3:3); transliteration "Remath" is the context-only candidate, MEDIUM at best, awaiting a name ruling or a second witness.

**Dossier carry-forwards (Batch 83 §A.3/A.4 and working notes):** ይወርድ, ወሤመ, ወወርኃ were all verified still unglossed live. ይወርድ and ወሤመ were MEDIUM homograph forks in the dossier; in both cases the fuller CSV entry text plus the forms' own occurrences decide the fork (n6556 ወረደ "descend"; n1951 ሤመ "put/appoint"), and they are graded HIGH here on that stated basis. ወወርኃ's "no lexeme recorded" note is superseded: host n6536 ወርኅ, stem = its accusative form.

---

# §1B — Canon-string identification, ranks 42–82

# RESEARCH R2 — Section 1B: canon-string stem identification, ranks 42–82

READ-ONLY research, 2026-12-20. Population: unglossed route='segmentation' forms whose
recorded stem is not itself a gloss-layer row. Live state re-verified for every form
(form, tokens, target, evidence) in `bible_v2.db` — all 42 forms still unglossed
(gloss NULL), parse as recorded. Verse refs are book:chapter:verse (books 93/94/95);
verse text reconstructed from `meqabyan_words` by position. Dillmann citations are
entry_n + headword in `tables/dillmann/dillmann_entries.csv`; "what the string is"
states the stem string's status inside the host entry.

Grades: HIGH = lexicon attestation of the form/paradigm itself, unambiguous stem +
proven-affix composition, or same-verse doublet. Fold-only identifications
(ሀ/ሐ/ኀ, ሠ→ሰ, ጸ/ፀ, አ/ዐ classes) and reparses of a spurious recorded stem cap at
MEDIUM. Homograph forks cap at MEDIUM unless the form's own occurrences decide.

---

## 3-token forms

**ዘዚአሃ** (3) | stem ዚአሃ | host n7443 ዚአየ | stem is a paradigm form presented in
the host body: "ዚአሁ፡, ዚአሃ፡ al. praemisso ለለ፡ vel ዘዘ፡ … suus cujusque" — ዚአ- is the
possessive pronoun stem ("one's own") + -ሃ "her" | stem gloss "hers, her own" |
occurrences 93:8:9, 93:8:10 (×2): each element "was in / at ዘዚአሃ" — its own place |
composed **"that which is hers, her own (place)"** (ዘ- relative + ዚአሃ) | **HIGH** |
no fork.

**ዘይትሐወስ** (3) | stem ይትሐወስ | host n867 ተሐውሰ (III, refl./pass. of ሐወሰ) |
stem is a paradigm form cited in the host body ("ኢይትሐወስ፡ Job 41,14; ይትሐወስ፡ ጽላሎት፡
Cant. 4,6"), and n870 ተሐዋሲ glosses the whole phrase: "quidquid se movet, reptilia
(i.q. ዘይትሐወስ፡)" | stem gloss "moves, is stirred" | occurrences 93:1:28, 93:30:15,
95:10:5 — always ኵሉ ዘይትሐወስ "everything that moves" | composed **"that which moves,
every moving thing"** | **HIGH** | no fork.

**ዝክሮሙ** (3) | stem ዝክሮ | host n7651 ዝክር ("memoria, recordatio, mentio") |
stem+full form cited in the host body: "ቡሩከ፡ ይኩን፡ ዝክሮሙ፡ Sir. 46,11"; the suffixed
stem ዝክሮ also cited at Prov. 1,12 ("ንስዐሮ፡ ዝክሮ፡ እምድር") | stem gloss "remembrance,
memory" (ዝክር + -ኦ "his", here bearing -ኦሙ) | occurrences 93:12:28, 93:22:9, 94:8:20 —
all እሠሩ እምድር ዝክሮሙ "I will wipe their remembrance from the earth" | composed
**"their remembrance"** | **HIGH** | no fork.

**የአምሩ** (3) | stem ምሩ (recorded) | host n5446 አእመረ (II,1 "cognoscere, nosse,
scire — to know, perceive") | the recorded stem is a residue: the real form is
የ-አምሩ, the 3pl imperfect of አእመረ with the II-stem አእ- contracted (host paradigm
shows ያእምር; cf. body "ኢያአምር፡ ነገረ፡ እኩየ፡ Koh. 8,5"); ምሩ alone is not a lexeme |
stem gloss "they know" | occurrences decide the sense: 93:3:9 "እሙንቱኒ የአምሩ ዘይገፍዖሙ"
(they themselves know who oppresses them), 94:15:2 "ለሊሆሙ የአምሩ ርእሶሙ ዘከመ ይትኳነን",
94:18:6 "አያምሩ ከመ ይትነሥኡ ምውታን" (they know that the dead will rise — seq. ከመ, the
host's own construction) | composed **"they know"** | **MEDIUM** | blocker: stem
string itself unattested; identification rests on host paradigm + occurrence sense,
not on a cited አምሩ form.

**ይብልዑ** (3) | stem ብልዑ | host n3794 በልዐ (I,1 "edere, comedere — to eat,
devour"; Subj. ይብላዕ) | stem is the plural imperfect/subjunctive stem; the exact
form ይብልዑ is cited in other entries' bodies (e.g. n562 ሐመሠ "ይብልዑ፡ ኅቡረ", n819
ሐኖት) | stem gloss "they eat / devour" | occurrences 93:1:18, 93:1:24, 93:1:25 —
all ከመ ይብልዑ (እምነ ዝቡሕየ / መሥዋዕት) "that they may eat (of my sacrifices)" |
composed **"they eat, that they may eat"** | **HIGH** | no fork.

## 2-token forms

**ለአግብርቲከ** (2) | stem አግብርቲከ | host n8428 ገብር ("servus — servant"; entry
states Pl. አግብርት) | stem is the listed plural አግብርት + -ከ "your (m.)"; the exact
string ለአግብርቲከ is cited in bodies (n55 ተሀከየ, Jos. 10,6; n5991 አክሊል) | stem
gloss "your servants" | occurrences 93:7:2 "ትትመዓዖሙ ለአግብርቲከ" (as you are angry
with your servants), 94:1:10 "ረሰዩ አብድንቲሆሙ ለአግብርቲከ መብልዓ" (they made their
corpses food for your servants) | composed **"to your servants"** | **HIGH** | no fork.

**ሐቅሎሙ** (2) | stem ሐቅሎ | host n714 ሐቅል ("ager — field"; Pl. አሕቁል/አሕቃል) |
stem is ሐቅል in its suffixed construct form ሐቅሎ + -ሙ; the exact phrase is cited
in n9448 ጽዉር: "ጽዉራኒሆሙ፡ ንዋየ፡ ሐቅሎሙ፡ Joel 2,8" | stem gloss "field" | occurrences
93:2:6, 93:2:7 — both ይፀውሩ ንዋየ ሐቅሎሙ "carrying the gear of their field" (the Joel
2,8 picture) | composed **"their field"** (in context, their field-gear) | **HIGH** |
no fork.

**መሥዋዕቶሙ** (2) | stem መሥዋዕቶ | host n1912 መሥዋዕት ("sacrificium cujusvis generis
— sacrifice, offering"; θυσία, ὁλοκαύτωμα) | stem is the headword's suffixed form
መሥዋዕቶ + -ሙ; exact form cited in bodies: n6716 ሞዐልት "መሥዋዕቶሙ፡ ዘበበመዋዕል፡
1 Reg. 20,6", n7577 ዘብሐ "መሥዋዕቶሙ፡ ለአብዳን፡ ይዘብሑ፡ Kuf. 22" | stem gloss "sacrifice" |
occurrences 93:12:20 "ተሠውዕ ሎሙ ወትበልዕ መሥዋዕቶሙ" (she offers and eats their
sacrifices), 95:9:30 "የዓርግ ጢሰ መሥዋዕቶሙ እስከ ሰማይ" (the smoke of their sacrifices
rises to heaven) | composed **"their sacrifices"** | **HIGH** | no fork.

**ማያት** (2) | stem ማያተ | host n1555 ማይ ("aqua — water"; entry states Pl. ማያት) |
stem is the listed plural ማያት in citation (-ተ) dress; ማያተ is cited passim in
bodies (e.g. n714 "ማያተ፡ አሕቃላት፡ ὕδατα ἐρήμου Jer. 2,24") | stem gloss "waters" |
occurrences 93:25:4 "ባሕር ወቀላያት ማያት" (the sea and the deeps of waters),
94:21:23 "በአርአያ ዘበሰ ማያት" | composed **"waters"** | **HIGH** | no fork.

**ሰሞሙ** (2) | stem ሰሞ | host (primary) n2562 ስም ("nomen — name"; suffixed
paradigm ስምከ, ስሞሙ pattern regular) | stem is ስም + -ኦሙ spelled with ሰ for ስ —
an orthographic variant NOT in the standing fold classes; no exact or fold attestation
of ሰሞ as a headword (body search: 0 hits) | stem gloss "name" | occurrences:
93:22:1 "ተዘከር እስኩ ሰሞሙ ለእለ ይገብርዋ ለሠናይት" (remember, pray, the name of those who
do good) and 93:2:10 "ከመዝ ሰሞሙ ወንዒዎሙኒ ዝኩር በኵሉ ምድረ ሞዓብ" (thus their name and
their report are remembered in all Moab) — both demand a noun | composed **"their
name"** | **MEDIUM** | FORK: (a) ስም "name" + -ኦሙ (favoured — both occurrences are
nominal, parallel to ዝኩር "remembered"); (b) ሤሞሙ, perfect of n1951 ሤመ "he set them"
(ሠ→ሰ fold; the suffixed form ሤሞሙ is body-cited, Gen. 1,17) — rejected on
occurrence syntax, but the spelling evidence alone cannot exclude it.

**በላዕነ** (2) | stem ላዕ (recorded) | host n3794 በልዐ (I,1 "edere, comedere — to
eat") | the recorded stem is spurious: ላዕ is not a lexeme and the በ- is not a
prefix here. The form is the 1pl perfect በላዕነ (በልዐ + subject -ነ "we"), spelled
with አ as mater | stem gloss "we ate" | occurrences decide by same-verse doublet:
94:19:7 "በላዕነ ፍሬኪ ወበላዕኪ ሥጋነ" and 94:19:8 "በላዕነ እምአንጕዓ ምድርኪ ወበላዕኪ
እምአንጕዓ አዕፅምትኒ" — በላዕነ stands in exact parallel to በላዕኪ "you (f.) ate" in both
verses | composed **"we ate, we have eaten"** | **HIGH** (same-verse doublet) |
blocker noted: the recorded parse በ+ላዕ+ነ must be discarded; identification is of
the whole form, not of the recorded stem.

**በሌሊተ** (2) | stem ሌሊተ | host n386 ሌሊት ("nox — night"; Pl. ለያልይ) | stem is
a form presented in the host body: "ሌሊተ፡ noctu Ps. 41,3; Job 7,3…; በሌሊት፡ νυκτός
Jes. 15,1" — ሌሊተ is the adverbial/construct form "at night" | stem gloss "night;
at night" | occurrences 93:4:9 "አስተርአይዎሙ በሌሊተ ለውእቱ ንጉሥ" (they appeared by
night to that king), 93:36:41 "ነጽር ሰማየ በሌሊተ ወኊልቆሙ ለከዋክብተ" (look at the sky
at night and count the stars) | composed **"at night, in the night"** | **HIGH** |
no fork.

**በመንፈሱ** (2) | stem መንፈሱ | host n5329 መንፈስ ("spiritus, τὸ πνεῦμα — spirit,
breath"; Pl. መንፈሳት) | stem is the headword + -ኡ "his" (መንፈሱ is cited passim in
bodies, e.g. n952 "ተሐደሰት፡ ወሐይወት፡ መንፈሱ፡") | stem gloss "his spirit" |
occurrences 93:27:5 "አጽንዖሙ በመንፈሱ" (he strengthened them by his spirit),
95:10:6 "በመንፈሱ ወበቃሉ ይከውኑ" (by his spirit and by his word they come to be) |
composed **"by/in his spirit"** | **HIGH** | no fork.

**በአብዝኆ** (2) | stem አብዝኆ | host n4098 አብዝኀ (II,1 "multum facere, multiplicare
— to make much, multiply; multum comparare vel habere") | stem is the host's
infinitive/gerund form, and the exact phrase is presented in the host body:
"በአብዝኆ፡ ንዋይ፡ Luc. 12,15"; also n4942 ንባብ "በአብዝኆ፡ ንባቦሙ፡ πολυλογίᾳ Matth. 6,7" |
stem gloss "abundance, muchness (of)" | occurrences 95:2:4 "በአብዝኆ ነገር በትዕቢት"
(in much talking, with pride), 95:2:5 "በአብዝኆ ስታይ ወሰካር" (in much drinking and
drunkenness) — both exactly the Luc./Matth. construction | composed **"in the
abundance of, in much (talking/drinking)"** | **HIGH** | no fork.

**በአዕፃዳተ** (2) | stem አዕፃዳተ | host n7410 ዐጸድ ("area quaevis circumsepta,
impluvium, chors, αὐλή — enclosed court, courtyard"; entry states Pl. አዕጻድ,
Pl. Pl. አዕጻዳት, and cites ውስተ፡ አዕጻዳቲሆሙ፡ 2 Esr. 18,16) | stem is the listed
double plural አዕጻዳት with ጸ→ፃ fold spelling (አዕፃዳተ); no exact-spelling attestation
(body search for አዕፃዳተ: 0 hits) | stem gloss "courts, enclosures" | occurrences
94:13:5 "ተፈሥሖ በአዕፃዳተ ገነት" (rejoicing in the courts of paradise),
94:21:13 "ይሁቦሙ ኵሎ በረከተ በአዕፃዳተ ወፍሮሙ" (he gives them every blessing in the
courts/enclosures and their fruit) | composed **"in the courts (of paradise)"** |
**MEDIUM** | blocker: fold-only identification (ጸ/ፀ class) — weaker than exact.

**በአፍራሰ** (2) | stem አፍራሰ | host n9900 ፈረስ ("equus, equa — horse"; entry
states Pl. አፍራስ) | stem is the listed plural አፍራስ in accusative/construct -e
form; the phrase አፍራሰ፡ መራድ "war horses" is presented at n1248 ምራድ | stem gloss
"horses" | occurrences 93:21:7 "እምተወክሎ በአፍራሰ ወወልታ ወቀስት" (than trusting in
horses and shield and bow), 94:18:13 "ተረስዮ በአፍራሰ ወተሠርግዎ በወርቅ ወበብሩር"
(adorned with horses, decked with gold and silver) | composed **"in/with horses"**
| **HIGH** | no fork (the homograph verb n9898 አፍረሰ II,1 "to demolish" is a
different string and is excluded by the በ- + noun syntax).

**በእንቲአከ** (2) | stem እንቲአከ | host n5742 በእንተ ("concerning, for the sake of";
suffixed stem እንቲአ-, cross-ref n5749 እንቲአየ "vid. sub ዘ") | stem is the preposition's
2ms suffixed form, and the exact whole form is presented in the host body:
"ሰማዕኩ፡ በእንቲአከ፡ Gen. 41,15; እትናገር፡ ኀበ፡ አቡየ፡ በእንቲአከ፡ 1 Reg. 19,3" | stem gloss
"concerning you, on your account" | occurrences 94:3:5 "አኮ በእንቲአከ ዘአግዘፍከ
ክሣደከ" (it was not for your sake that you stiffened your neck), 95:5:2 "አንተ ረገማ
በእንቲአከ" (a curse … on your account) | composed **"concerning you, for your
sake"** | **HIGH** | no fork.

**በውስቴቶሙ** (2) | stem ውስቴቶሙ | host n6597 ውስተ (praep. "in, into"; entry
states the suffixed paradigm: "suffixis pronominibus ውስቴት፡, ut: ውስቴቱ, ውስቴታ፡
al.") | stem is ውስተ + -ቶሙ "their" in the entry's own suffixed shape (ውስቴቶሙ is
cited passim in bodies in the እምውስቴቶሙ "from among them" construction) | stem
gloss "their interior, their midst" | occurrences 93:24:8 "አልቦ ባዕድ ሕግ በውስቴቶሙ"
(there is no other law among them), 94:7:3 "ይትናገር ሰይጣን በውስቴቶሙ" (Satan speaks
in their midst) | composed **"in their midst, among them"** | **HIGH** | no fork.

**ትሑታን** (2) | stem ትሑታነ | host n4240 ትሑት (part., fem. ትሕት, "humilis,
demissus — humble, lowly") | stem is the masculine plural paradigm form presented
in the host body: "ትሑታነ፡ ገጽ፡ Hen. 48,8"; also n4479 "ይኩኑ፡ ትሑታነ፡" | stem gloss
"humble ones" | occurrences 94:9:15 "መልዓሌ ትሑታን ውእቱ" (he is the exalter of the
humble), 95:4:20 "ስብሐት ትሑታን ያፈቅር እግዚአብሔር" (God loves the glory of the humble)
— the form's final -ን is the absolute-state spelling of the plural -ነ | composed
**"the humble"** | **HIGH** | no fork.

**ትብሉ** (2) | stem ብሉ | host n3743 ብህለ (I,1 "dicere — to say") | stem is the
plural imperfect stem of the host's stated paradigm: "Imperf. ይብል፡ (ትብሊ፡, ይብሉ፡
caet.); Subj. ይበል፡, Imperat. በል" — ትብሉ is the regular 2pl imperfect on that stem
| stem gloss "you (pl.) say" | occurrences 93:15:4 "ኢትትመክሑ እንዘ ትብሉ ንሕነ ሕዝበ
እግዚአብሔር" (do not boast, saying "We are the people of God"), 94:18:2 "እንዘ ትብሉ
ንሕነ ነአምን ከመ ኢይትነሥኡ ምውታን" (saying "We believe the dead will not rise") — both
with direct speech following | composed **"you (pl.) say"** | **HIGH** | no fork.

**ትነብር** (2) | stem ትነብረ | host n4922 ነበረ (I,1 "sidere, considere, sedere —
to sit, dwell, remain"; Subj. ይንበር; entry notes Amh. ነበረ) | stem is the 2ms
imperfect of ነበረ in the Amharicised spelling ነብረ for ነበረ (ትነብር for classical
ትንበር); no exact-spelling attestation in the CSV | stem gloss "you remain, you
dwell" | occurrences are the Ps. 102:27 (LXX 101:28) quotation, twice: 94:13:7 and
95:9:24 "አንተሰ እግዚኦ ለዓለም ትነብር ወዓመቲከኒ ዘኢየኃልቅ" (but you, O Lord, remain
forever, and your years do not fail) — the quotation decides the verb and sense |
composed **"you remain (forever)"** | **MEDIUM** | blocker: spelling-variant
identification only (ነብረ ≠ ነበረ in the lexicon's orthography).

**ትወርድ** (2) | stem ወርድ | host n6556 ወረደ (I,1 "descendere — to descend,
go down"; Subj. ይረድ, Imperat. ረድ) | stem is the imperfect stem of this I-waw verb,
which retains the waw in the imperfect (ትወርድ, ይወርድ) — the suffixed-less imperfect
form is cited passim in bodies in exactly this shape (n1408 "ልብስ፡ ዘትወርድ፡ እስከ፡
አእጋረ፡ ካህናት", n2001 "ትወርድ፡ እግሩ፡ ውስተ፡ መሥገርት፡ Job 18,8", n1427 "ትወርድ፡
ማእድከ፡ Job 36,16") | stem gloss "descends, goes down" | occurrences decide
against the batch-83 reading: 93:12:22 "ምስሌሆሙ ትወርድ ውስተ ሲኦል መትሕተ ታሕቲት"
(with them you will go down into Sheol, beneath the depths), 94:9:7 "ከማሆሙ ትወርድ
ውስተ ገሃነም" (like them you will go down into Gehenna) — a verb of motion with
ውስተ + place, not a noun | composed **"you will descend, go down"** | **HIGH** |
CORRECTION to BATCH83_DOSSIER §A.4: that dossier (still the live state — form
unglossed, verified) identified the stem as the noun ወርድ, forking n6565 ወርድ
"latitudo — breadth" / n11754 ወርድ "rosa — rose", grade MEDIUM. The fuller CSV
text plus the form's own occurrences overturn the fork: ትወርድ here is the imperfect
of ወረደ. Carry forward as HIGH on the verb; the noun fork survives only for a
genuinely nominal ወርድ token, which neither occurrence is.

**ነቢያት** (2) | stem ነቢያተ | host n4952 ነቢይ ("prophet"; body shows the plural
in use: "አሐዱ፡ መካን፡ ኀበ፡ ዐፀዉ፡ ኖብያተ፡ (v. ነቢያተ፡) 1 Esr. 6,22") | stem is the
plural of ነቢይ in citation (-ተ) dress | stem gloss "prophets" | occurrences decide
the fork: 93:28:9 "ቦ እምኔሆሙ ነቢያት ወጻድቃን" (some of them are prophets and
righteous ones — persons, in parallel with ጻድቃን), 93:28:25 "አድኅኖሙ በእደ ነቢያት"
(he saved them by the hand of prophets) | composed **"prophets"** | **HIGH** |
FORK NAMED AND DECIDED: (a) plural of ነቢይ "prophets" — chosen, on both
occurrences; (b) ኖብያት "records, archives" (the 1 Esr. 6,22 variant reading in
the same entry) — excluded here, since records cannot be parallel to "righteous
ones" or have a saving "hand"; (c) plural of n4953 ነቢይት "prophetissa" would give
"prophetesses" — no feminine marker in either occurrence, and 28:25's agents are
the prophets of the people; not adopted.

**ነፋሳት** (2) | stem ነፋሳተ | host n5325 ነፋስ ("ventus — wind"; entry states
Pl. ነፋሳት) | stem is the listed plural in citation dress; the suffixed-shape plural
is presented in the host body: "አውፅአ፡ ነፋሳተ፡ እመዛግብቲሆሙ፡ Jer. 10,13; ፬ ነፋሳት፡
Dan. 4,2" | stem gloss "winds" | occurrences 94:2:6 "ሐመድ ዘይነሥእዎ ነፋሳት ወአውሎ"
(ash that winds and storm carry away), 94:14:19 "ዘውስተ ነፋሳት መናፍስቲከ" (what is
in the winds, your breathings) | composed **"winds"** | **HIGH** | no fork.

**ንቀውም** (2) | stem ቀውም | host n3543 ቆመ (I,1 "stare — to stand"; Subj. ይቁም) |
stem is the attested later imperfect stem ቀውም (ይቀውም is cited in bodies:
n487 "እቀውም፡ Ex. 17,6", n1876 "ዘሠናየ፡ ይቀውም፡ Jer. 30,9", n2240 "ይቀውም፡ Zach. 3,1");
adjectival by-forms exist at n3547 ቅዉም / n3548 ቃውም but the verbal stem is what
the ን- prefix composes with | stem gloss "stand" | occurrences 93:3:30 "ንሕነኒ
ንቀውም ምስሌክሙ ኀበብ ንጉሥ ወለእመ ሞትክሙ ንመውት ምስሌክሙ" (we too will stand with you
before the king, and if you die we will die with you — parallel 1pl ንመውት),
94:20:1 "አመ ንቀውም ቅድሜሁ በፍርሃት ወበርዓድ" (when we stand before him in fear and
trembling) | composed **"we shall stand, let us stand"** | **HIGH** | no fork.

**አማልክቲክሙ** (2) | stem አማልክቲከ | host n1108 አምላክ ("dominos — lords, gods";
entry notes it is itself formâ plural) | stem is the host's suffixed form as cited
in bodies: n4418 "በኍልቈ፡ አህጉሪከ፡ አማልክቲከ፡ Jer. 2,28; Jer. 11,13", n6672 "እሉ፡
እሙንቱ፡ አማልክቲከ፡ Ex. 32,5" — i.e. አማልክት (plural-of-plural) + -ከ "your (sg.)" |
stem gloss "your (sg.) gods" | occurrences carry the 2pl suffix instead:
93:4:22 "እሙንቱ አማልክቲክሙ ወርቅ ወብሩር ዕፀ ወዕብን ግብረ ዕደ ሰብእ" (those your gods are
gold and silver, wood and stone, work of men's hands — the Ex. 32,5 picture),
94:7:3 "ለገነውተ አማልክቲክሙ" (and for your idol-gods) | composed **"your (pl.)
gods"** | **MEDIUM** | blocker: the stem string as recorded embeds the singular
suffix -ከ of the Dillmann citations; the form itself bears -ክሙ. Stem lexeme and
composition are certain, but the recorded stem is a citation form, not the form's
own stem — hence not HIGH.

**አብትር** (2) | stem አብትረ | host n3989 በትር ("baculus, scipio — staff, rod;
also branch/shoot: ትወጽእ፡ በትር፡ እምሥርወ፡ ኤሰይ፡ Jes. 11,1") | stem is the broken
plural አብትር in citation dress; the exact string አብትረ is presented in the host
body: "አብትረ፡ ልብኔ፡ κλῶνες ἀγροῦ Job 40,17" (branches of the willow) | stem gloss
"rods, staffs, branches" | occurrences decide the local sense: 93:3:13 "አዘዘ ንጉሥ
ይዝብጥዎሙ በገዚፋን አብትር" (the king ordered them beaten with thick rods — instrument
of beating, so "rods"), 93:25:10 "በትረ ዚአሁ ይትሌዓል እምኵሉ አብትር" (his staff is
higher than all staffs) | composed **"rods, staffs"** | **HIGH** | no fork (the
Job 40,17 "branches" sense is the same lexeme's other contextual sense, named
here for completeness).

**አወርሶሙ** (2) | stem ርሶሙ (recorded) | host n6518 ወረሰ (I,1 "heredem esse —
to be heir, inherit by inheritance"; Subj. ይረስ) | the recorded stem is a residue
of a weak parse (the evidence itself flags "[weak person-prefix strip]"): the real
form is አ-ወርስ-ኦሙ, 1sg imperfect of ወረሰ + -ኦሙ "them", and the host body cites
the suffixed form with the እ- prefix variant: "እወርሶሙ፡ Hez. 35,10; Hen. 5,7" |
stem gloss "I will inherit them / make them inherit" | occurrences 93:36:14
"ለእመ ተዓገሡኒ አወርሶሙ ክብረ ወሞገሰ" (if you are patient with me, I will give them
glory and grace to inherit), 95:2:1 "አነ አወርሶሙ መንብረ ዚአከ በክብር" (I will make
them inherit your throne in glory) — both with a thing inherited as second object,
the causative-coloured use | composed **"I will make them inherit, I will give
them as inheritance"** | **MEDIUM** | blocker: recorded stem ርሶሙ is not a lexeme;
identification rests on the host body attestation of the suffixed imperfect +
occurrence sense.

**አዋልደ** (2) | stem ዋልደ | host n6436 ወልድ ("filius, natus — son, child"; Pl.
ውሉድ) | the stem is the broken plural አዋልድ in construct -e form; the host body
itself sets the opposition: "Pl. ውሉድ፡ filii (opp. አዋልድ፡)" — አዋልድ is the
feminine plural "daughters", and አዋልደ is cited passim in bodies (n6438 ወለት
"አዋልደ፡ አዋልዲሁ፡ Gen. 46,7", n2594 "አዋልደ፡ ሲርኖን፡ θυγατέρες σειρήνων Mich. 1,8",
n174 "አዋልደ፡ ዕብራውያን") | stem gloss "daughters" | occurrences are a doublet:
93:18:7 "ስሕቱ መላእክት ምስለ አዋልደ ቃየል" and 93:19:10 "መላእክትኒ እለ ስሕቱ ኀበ አዋልደ
ቃየል" (the angels who strayed with / to the daughters of Cain) | composed
**"daughters (of Cain)"** | **HIGH** | no fork (the recorded parse አ+ዋልደ is a
mis-segmentation — አዋልድ is itself the plural — but the identification is exact).

**አግኅሦሙ** (2) | stem አግኅሦ | host n8286 አግሐሠ (II,1 "de personis seducere,
seorsim ducere — to take aside, call apart, lead away") | stem is the host's
perfect stem under the ኅ→ሐ fold spelling (ኀ/ሐ class); the suffixed form is
presented in the host body in the exact composition: "አግሐሦሙ፡ እንዘ፡ ባሕቲቶሙ፡
Tob. 12,6; አግሐሦሙ፡ እምፍኖት፡ Matth. 20,17" | stem gloss "he took (them) aside" |
occurrences 95:1:7 and 95:1:8 — both "አግኅሦሙ እምፍኖት ርትዕት" (he drew them aside
from the right path, by showing them the world's goods / women / shining stones)
— the Matth. 20,17 እምፍኖት construction | composed **"he took them aside, he drew
them away"** | **MEDIUM** | blocker: fold-only identification (ኅ/ሐ) — no
exact-spelling attestation of አግኅሦ in the CSV; weaker than exact by the standing
rule, though the host's suffixed citation matches the form morpheme for morpheme.

**አፉሆሙ** (2) | stem አፉ | host n5952 አፍ ("os — mouth"; Pl. አፈው; entry states
the suffixed paradigm: "c. pron. suff. አፉየ፡, አፉከ፡, አፉሁ፡ caet.") | stem is አፍ in
its suffixed stem-shape አፉ- + ሆሙ; the exact string is cited in bodies (n55
"አድኅን፡ አባግዕየ፡ እምአፉሆሙ", n255 "ውስተ፡ አፉሆሙ፡ ለአብዳን፡ Sir. 20,19") | stem gloss
"mouth" | occurrences 93:24:13 "አልቦ እንከ ርትዕ ውስተ አፉሆሙ" (there is no
righteousness in their mouth), 94:19:13 "ምሉዕ መርገመ ውስተ አፉሆሙ" (full of cursing
in their mouth) | composed **"their mouth"** | **HIGH** | no fork.

**እሁበከ** (2) | stem እሁበ | host n6398 ወሀበ ("to give") | stem is the 1sg
imperfect እሁብ in its suffixed stem-shape + -ከ "you"; the exact form is presented
in the host body: "እሁበከ፡ ስእለተከ፡ Clem. f. 53", and cf. n1385 ምናን "እሁበከ፡ ፫፻
ምናናተ፡ ወርቅ፡ Jsp. p. 312", n1407 ተምኔት "አነ፡ እሁበከ፡ ተምኔተ፡ ልብከ፡ Clem. f. 221" |
stem gloss "I will give you" | occurrences 94:10:4 "አነ እሁበከ ብዙኃ ወርቀ ወብሩር"
(I will give you much gold and silver — Balak to Balaam), 95:5:9 "እሁበከ ኀበ
ዘኢትሁቦ ለቢጽከ" (I give you to one to whom you do not give to your neighbour) |
composed **"I will give you, I give you"** | **HIGH** | no fork.

**እማይ** (2) | stem እማየ (recorded) | host n1555 ማይ ("aqua — water") | the
recorded stem is spurious: the form is እም + ማይ contracted, "from water" — እም
takes the construct shape እም- before the noun, and no lexeme እማየ exists (the two
CSV body hits for እማየ are substring accidents) | stem gloss "from water" |
occurrences are a same-verse doublet with parallel እም- forms: 93:8:4 "አጥባት እማይ
ወእመሬት" (the teats of [that which is] from water and from earth), 93:8:8 "ነፍሳተ
እማይ ወእመሬት ወእምፀሐይ ወእምነፋስ" (souls from water and from earth and from the sun
and from the wind) — እማይ stands in a series እም-X / እም-X / እም-X | composed
**"from water"** | **MEDIUM** | blocker: reparse — identification is of the form
against the recorded stem, proven by the parallel series, not by attestation of
the recorded stem string.

**እምንዑሶሙ** (2) | stem ንዑሶሙ | host n4996 ንእሰ (I,1 "to be small, young") with
n5002 ንእስ ("infantia, pueritia, juventus — childhood, youth"; body: እምንእሶሙ
Jes. 46,3) | the stem is ንዑስ, the derived adjective "small, young", + -ኦሙ; ንዑስ is
not a CSV headword, but the suffixed phrase is attested in the CSV's modern section
at n13762 መስተቍጥዕ: "ለንዑሶሙ፡ ወለዓቢዮሙ" ("their small ones and their great ones") —
widened attestation with determinable sense | stem gloss "their small/young ones"
| occurrences are the fixed pair, twice: 93:12:29 and 93:14:6, both "እምንዑሶሙ
እስከ ዓቢዮሙ" (from their small ones to their great ones) | composed **"from their
small ones (to their great ones)"** | **MEDIUM** | blocker: no headword attestation
of ንዑስ in the classical section; identification rests on the root entry + the one
modern-section attestation + the fixed pair in both occurrences.

**እንግርከ** (2) | stem እንግር | host n5195 ነገረ ("to speak, tell, announce") |
stem is the 1sg subjunctive of the host, presented in its body in this exact
shape: "ከመ፡ እንግር፡ Job 32,7; Dan. 10,14…" and "አደመኒ፡ ቅድሜየ፡ እንግር፡ Dan. 3,32" |
stem gloss "that I may tell, let me tell" + -ከ "you" | occurrences 93:8:1 "ስማዕ
እንግርከ" (hear — let me tell you, of the resurrection of the dead), 93:8:31 "ካዕበ
ሰማዕ እንግርከ" (hear again — let me tell you) | composed **"let me tell you"** |
**HIGH** | no fork.

**እዴየ** (2) | stem እዴ | host n5872 እድ ("manus — hand"; Pl. እደው/አእዳው) | stem
is the headword's suffixed stem-shape, and the exact form is presented in the
host body as paradigm: "Sing. እድ፡ pronomina suff. per ê sibi annectit, ut እዴየ፡,
እዴሆሙ፡, caet. (gramm. § 154,d)" — እዴየ = "my hands" (the ê-stem with -የ) | stem
gloss "my hands" | occurrences 93:25:4 "ወአልቦ ዘይመሥጥ እምእዴየ … ነፍስ ኵሉ ውስተ እዴየ"
(no one snatches from my hands … every soul is in my hands), 94:3:5 "ሮድክዋ ለሀገር
በጽንዓ እዴየ" (I pursued the city with the strength of my hands) | composed **"my
hands"** | **HIGH** | no fork (the homograph headwords n5873 እድ "vir" and n5874
እዳ "debitum" are cross-references to ዐደወ and cannot take the hand paradigm the
entry spells out; occurrences are manual throughout).

**ወም** (2) | stem ወመ (recorded) | host: NONE FOUND | the stem string has no
headword, no variant listing, and no standalone body attestation in the CSV (411
raw substring hits are all word-internal accidents of ወ/መ sequences). ወመ is not
a Dillmann lexeme | stem gloss: — | occurrences: 93:12:3 "…ወትዕግልት ወክዒ ወም
ወረሲአ ስመ እግዚአብሔር አምላኮሙ" (in a catalogue of sins: neglect, pouring-out, ወም,
and forgetting the name of God), 95:9:21 "መንግሥተ ሰማያት ወምድር ሎቱ ለባሕቲቱ ወክሂል
ወነጊሥ ሎቱ ወም ሒር ወምሒክ ሎቱ ለባሕቲቱ" (where ወም recurs before ሒር and inside
ወምሒክ) | composed candidate: context alone suggests a connective "and also,
moreover" (ወም ሒር ወምሒክ ≈ "and also goodness and also …"), i.e. possibly ወ +
enclitic -ም/-መ (cf. n1038 መ, vocula enclitica) — but that is context-only
inference with no lexicon attestation | grade: **UNIDENTIFIED** | blocker: no
Dillmann attestation of the stem in any searched shape (exact, variant, body,
fold); do not gloss on this evidence.

**ወሤሞ** (2) | stem ሤሞ | host n1951 ሤመ (I,1 "ponere, collocare — to put, set,
appoint"; Subj. ይሢም) | stem is the host's perfect 3ms + -ኦ "him", presented in
the host body: "ሤሞ፡ ህየ፡ Gen. 2,8" (and n74 ህየ repeats the citation) | stem gloss
"he set/appointed him" | occurrences 95:2:16 "ወሤሞ ላዕለ ኵሉ ዘፈጠረ" (and he set
him over everything he had created — Adam), 95:4:11 "ወሤሞ ውስተ ኵሉ ግብረ እደዊሁ"
(and he set him in all the work of his hands) | composed **"and he set/appointed
him"** | **HIGH** | no fork (n2562 ስም "name" is a different consonant skeleton in
the relevant position — ሤም- verb vs ስም noun — and both occurrences are verbal
with object sense).

**ወሥርዓቱ** (2) | stem ሥርዓቱ | host n1803 ሥርዐት ("dispositio, ordinatio, ordo —
ordinance, order, arrangement"; Pl. ሥርዐታት) | stem is the headword + -ኡ "his"
in the regular suffixed shape (ሥርዐተ/ሥርዓቱ cited in the host body: "ይገብር፡
ሥርዐተ፡ Sir. 16,26") | stem gloss "his ordinance" | occurrences 93:5:7 "ወመኑ
ዘተዓደዎ ለሕጉ ወሥርዓቱ" (who has transgressed his law and his ordinance), 94:9:18
"ዓላውያን ሕጉ ወሥርዓቱ ለእግዚአብሔር" (transgressors of God's law and his ordinance) |
composed **"and his ordinance"** | **HIGH** | no fork.

**ወብሩረ** (2) | stem ብሩረ | host n3879 ብሩር ("(part.) subst. — silver";
"argentum: ብሩር፡ ጽሩይ፡ Job 22,25; Jes. 13,17; Ps. …") | stem is the headword in
its accusative/construct -e form; ብሩረ is cited in bodies (n261 "ለቃሕከ፡ ብሩረ፡
Ex. 22,24", n1568 "ብሩረ፡ ተምያን፡ Prov. 26,13") | stem gloss "silver" | occurrences
93:28:42 "ወርቀ ወብሩረ አዘዘ ከመ ያግብዑ ለመዛግብተ ንጉሥ" (he ordered the gold and the
silver gathered into the king's treasuries), 94:1:7 "ወሀቦሙ ብዙኃ ወርቀ ወብሩረ
ወአፍራሰ" (they gave them much gold and silver and horses) — both in the fixed
ወርቅ ወብሩር pair | composed **"and silver"** | **HIGH** | no fork (n3880 በረረ
I,1 "pervadere, to penetrate" is a verb and cannot stand in the gold-and-silver
pair; occurrences exclude it).

**ወተለዓለ** (2) | stem ተለዓለ | host n411 ተልዕለ (entry headword, with the Perf.
forms stated: "ተለዐለ፡ ተላዐለ፡ In Perf. forma ተለዐለ III,2 creberrime usitata est" —
III,2 "to be lifted up, exalted, to exalt oneself", of ለዐለ) | stem is the host's
usual perfect form ተለዐለ with ዐ→ዓ fold spelling (አ/ዐ class); no exact-spelling
attestation | stem gloss "he/it was exalted, lifted up" | occurrences 94:21:5
"ርኢክዎ ለኃጥአን ዓብየ ወተለዓለ ከመ ዓርዘ ሊባኖስ" (I saw the sinner grown great and
lifted up like the cedar of Lebanon — the Ps. 36:35 picture), 95:1:21 "ተሥዕረ
ሥልጣንየ ወተለዓለ ሥልጣነ ዚአሆሙ" (my authority was … and their authority was exalted)
| composed **"and he was exalted / and it was lifted up"** | **MEDIUM** |
blocker: fold-only identification (ዐ/ዓ) — weaker than exact.

**ወተፋቅሮ** (2) | stem ተፋቅሮ | host n9938 ተፋቀረ (III,3 "sese invicem diligere
— to love one another, have love among themselves") | stem is the host's verbal
noun ተፋቅሮ "mutual love", presented as a noun in bodies: n6678 ትውክልት "ሃይማኖት፡
ወትውክልት፡ ወተፋቅሮ፡ 1 Cor. 13,13", n4423 "ተፋቅሮ፡ ኢያኄሊ፡ እኩየ፡ 1 Cor. 13,5 rom." |
stem gloss "(mutual) love" | occurrences 93:17:6 "ትሕትና ወየውሃት ወአፍቀሮ ቢጽ ወአምዕዖ
እኁ ወተፋቅሮ ወሰላም ምስለ ኵሉ ሕዝብ" (humility, gentleness, love of neighbour, …
and mutual love and peace with all the people — a virtue list), 95:10:22 "ንጽሕና
ወጥበብ ወአእምሮ ወተፋቅሮ" (purity, wisdom, knowledge and love — again a virtue list)
| composed **"and (mutual) love"** | **HIGH** | no fork (the III,1 by-form n9937
ተፈቅረ "to be loved" would give a passive sense the virtue lists exclude).

---

## Section tally

| grade | forms | tokens |
|---|---|---|
| HIGH — identified cleanly | 31 | 66 |
| MEDIUM — identified with fork / fold / reparse / citation-form stem | 10 | 21 |
| UNIDENTIFIED | 1 | 2 |
| **Total** | **42** | **89** |

HIGH (31): ዘዚአሃ, ዘይትሐወስ, ዝክሮሙ, ይብልዑ, ለአግብርቲከ, ሐቅሎሙ, መሥዋዕቶሙ, ማያት,
በላዕነ (same-verse doublet; recorded stem discarded), በሌሊተ, በመንፈሱ, በአብዝኆ,
በአፍራሰ, በእንቲአከ, በውስቴቶሙ, ትሑታን, ትብሉ, ትወርድ (corrected from batch-83),
ነቢያት (fork decided by occurrences), ነፋሳት, ንቀውም, አብትር, አዋልደ, አፉሆሙ, እሁበከ,
እንግርከ, እዴየ, ወሤሞ, ወሥርዓቱ, ወብሩረ, ወተፋቅሮ.

MEDIUM (10): የአምሩ (paradigm contraction, stem string unattested), ሰሞሙ (fork:
ስም "their name" favoured over ሤሞሙ), በአዕፃዳተ (ጸ→ፃ fold), ትነብር (ነብረ for ነበረ
spelling), አማልክቲክሙ (stem is the -ከ citation form; form bears -ክሙ), አወርሶሙ
(recorded stem a weak-parse residue; host body attests እወርሶሙ), አግኅሦሙ (ኅ→ሐ
fold), እማይ (reparse እም+ማይ against recorded stem), እምንዑሶሙ (no classical
headword for ንዑስ; modern-section attestation + fixed pair), ወተለዓለ (ዐ→ዓ fold).

UNIDENTIFIED (1): ወም — no Dillmann attestation in any searched shape; context
suggests a connective "and also" but that is context-only and is NOT offered as a
gloss.

---

# §1C — Canon-string identification, ranks 83–123

# Research Round 2 — Section 1C: canon-string stem identification, ranks 83–123

READ-ONLY research, 2026-12-20. Population: unglossed route='segmentation' forms (all 2 tokens, all confirmed still unglossed live in `meqabyan_gloss`, gloss NULL) whose recorded target stem is not itself a gloss-layer row. Method per form: live DB state + occurrences (verse text reconstructed from `meqabyan_words`), then Dillmann CSV (`dillmann_entries.csv`) search for the stem string as headword / in variant_forms / inside latin_gloss bodies, plus fold variants (ሀ/ሐ/ኀ class, ሠ→ሰ, ጸ/ፀ class, አ/ዐ). Grades per standing discipline: HIGH only on lexicon attestation for the form itself, unambiguous stem + proven-affix composition, or occurrences deciding a fork; fold-only identification is weaker and caps at MEDIUM unless the occurrences decide it.

Occurrence references are verse_ids (book 93 = 34110–34871, book 94 = 34872–35304, book 95 = 35305–35513).

---

**ወኃጥኡ** (2) | stem ኃጥኡ | host n4689 ኀጥአ | stem string is a fold-spelled paradigm form (perfect 3pl) of the headword, presented in the entry body in the exact consonantal shape ኀጥኡ ("አርመሙ ወኀጥኡ ቃለ…" 2 Esr 15,8) | stem gloss "to sin; to miss, fail to find" | candidate **"and they sinned"** (ወ + perfect 3pl; occ 34518 "ወኃጥኡ ዘይረድኦሙ", 35275 in a catalogue of sins) | **MEDIUM** | fork/blocker: identification is fold-only (ኃ for ኀ, ሀ/ሐ/ኀ class); no exact-spelling attestation of ኃጥኡ itself.

**ወአልሐቆሙ** (2) | stem አልሐቆሙ | host n191 ለሐቀ | stem string is NOT in the CSV in any field; it is a transitive/causative perfect built on the headword root, which Dillmann marks *rad. inus.* and attests only intransitively (supplement: I,1 "stick together, fasten, cling", ይልሐቅ) | stem gloss "to cling, stick, be joined" (root) | candidate **"and he joined / attached them"** (ወ + causative perfect + -ሙ "them"; both occs, 35465 and 35476 book 95, run in a chain of transitive perfects ወሴሰዮሙ ወአልሐቆሙ ወአዕበዮሙ "and he fed them and joined them and magnified them") | **MEDIUM** | blocker: the transitive stem አልሐቀ itself is unattested in the CSV; the candidate rests on root identification + the parallel-verb context, i.e. context-supported composition, not lexicon attestation of the stem.

**ወአብደሩ** (2) | stem አብደሩ | host n4147 አብደረ | stem string is a paradigm form presented verbatim in the entry body, twice, as the perfect 3pl example ("እሙንቱ አብደሩ ፍኖቶሙ Jes. 66,3"; "እመ አብደሩ ዘአነ እፈቅድ Jes. 56,4") | stem gloss "to prefer, choose before, esteem more, love rather" | candidate **"and they preferred / chose"** (ወ + perfect 3pl; both tokens are the doubled occurrence at 35140, "ወአብደሩ ወአብደሩ ተወክሎ በእግዚአብሔር") | **HIGH** | —

**ወአእመረ** (2) | stem አእመረ | hosts n5446 አእመረ AND n5447 አእመረ (homograph pair, already catalogued in BATCH83_DOSSIER §A.4) | stem string is the headword itself, twice over | stem glosses: n5446 II,1 "to know, perceive, see, notice"; n5447 II,2 "to signify, indicate, teach, show" | candidate **"and he / I knew"** | **HIGH** | fork named (II,1 know vs II,2 show/teach) but the form's own occurrences decide it for II,1: 34894 "ወአእመረ ከመ ኢያጐነዲ እግዚአብሔር…" takes a ከመ-clause of perceived fact, and 35393 (God speaking) "አእመረክሙ ወአእመረ ፍናዊክሙ" takes "you / your ways" as objects known, with no audience taught. Both verses read "know", neither reads "show".

**ወአውረዶሙ** (2) | stem ወአውረዶ (recorded parse ወአውረዶ+ሙ; the ወ is inside the recorded stem) | host n6557 አውረደ | stem string is a one-syllable variant of the paradigm form presented in the entry body, አውርዶሙ ("አውርዶሙ ኀበ ማይ Jud. 7,4") — our spelling has ረ where the entry body has ር | stem gloss "to bring down, lead down, cause to descend" | candidate **"and he brought them down"** (occ 34551 "ወአውረዶሙ ውስተ ኵነኔ ነደ እሳት", 35097 "ወአውረዶሙ ውስተ ሲኦል" — both govern a downward destination) | **MEDIUM** | blocker: spelling variant (አውረዶ vs entry-body አውርዶ), not an exact attestation; sense itself is unambiguous in both occurrences.

**ወኢታድሉ** (2) | stem ኢታድሉ | host n7804 አድለወ (the exact string ኢታድሉ is presented in the body of n215 ላሕይ, quoting Sir. 11,2 "ኢታድሉ ለሰብእ እንበይነ ላሕዩ") | stem string is a cited phrase form: ኢ (neg.) + ታድሉ, 2ms subjunctive of the headword | stem gloss "to favour, show partiality; to do what pleases, satisfy, honour" (entry's later senses: "አድለውኩ ለገጽኪ 1 Reg. 25,35; Mal. 1,8") | candidate **"and do not favour (a face)"** (both occs, 34326 and 34334, are judicial: "ወኢታድሉ ለገጸ ዓቢይ ወንዑሰ… በጽድቅ", "ወኢታድሉ ለገጽ ወኢትንሣእ ሕልያነ") | **MEDIUM** | fork: the entry's sense range runs from "prepare / make fit" through "please" to "favour a face"; the partiality sense is selected by the occurrences' own ለገጽ collocation and by the Sir. 11,2 citation, but the stem is attested only inside other entries' bodies, not as its own paradigm presentation under n7804.

**ወኢፈርሆ** (2) | stem ፈርሆ | host n9884 ፈርሀ | stem string is the headword's perfect 3ms with a final -ኦ whose status is the fork (see below); the root's paradigm is presented at the headword (Subj. ይፍራህ) | stem gloss "to fear, be afraid" | candidate **"and he did not fear (him)"** (parse ወ+ኢ+ፈርሆ; occ 34314 "ፈርሃ ቃለ እግዚአብሔር… ወኢፈርሆ ለንጉሥ መዋቲ", 34584 "ወኢፈርሆ ለዘ አክበሮ ወአልዓሉ") | **MEDIUM** | fork: -ኦ reads either as 3ms object suffix ("did not fear him", with the ለ-phrase then appositive) or as the vocalic perfect ending (subject form, ለ-phrase as the object). Both occurrences have a ለ-marked feared object, which keeps both readings alive; the display choice is unruled.

**ወእከውን** (2) | stem እከውን | host n6290 ኮነ | stem string is a paradigm form presented in another entry's body: n2610 ሰራዪ cites 2 Par. 7,14 "መሓሬ እከውን ወሰራዬ ለአበሳሆሙ" with እከውን as the 1sg imperfect of ኮነ | stem gloss "to be, become, happen" | candidate **"and I will be"** (occ 34474 "ወእከውን ከመ ልዑል" — the presumptuous speaker's "I will be like the Most High"; 35317 "ወአቀድሞሙ ወእከውን ትእምርተ") | **HIGH** | —

**ወወርኀ** (2) | stem ወርኀ | host n6536 ወርኅ | stem string is a one-edit / fold-class variant of the headword (final ኀ for ኅ) | stem gloss "moon; month" | candidate **"and the moon"** | **HIGH** | fork named and decided: BATCH83_DOSSIER §A.3 routed a ወርኀ stem to n6517 ወርሐ "fan" (cross-reference entry) for a different form; for THIS form both occurrences are the fixed collocation "ፀሐየ ወወርኀ ወከዋክብተ" — sun, moon, stars (34681, the creation ordering; 34993) — which decides n6536 "moon" and excludes "fan". Identification of the spelling itself remains variant-grade; the lexeme is occurrence-decided.

**ወወድቁ** (2) | stem ወድቁ | host n6755 ወድቀ | stem string is the headword's perfect stem (ወድቅ) + proven 3pl perfect ending -ኡ; the entry body presents the same paradigm (ይወድቁ etc.) | stem gloss "to fall, fall down" | candidate **"and they fell"** (occ 34526 "ወወድቁ ወሞቱ", 35082 priests "ወወድቁ እደው በኵናት") | **HIGH** | —

**ወዓቂበ** (2) | stem ዓቂበ | host n7113 ዐቃቢ (root n7105 ዐቀበ "to guard, keep") | stem string is the construct-state form of the agent noun ዐቃቢ, spelled with ዓ for ዐ (አ/ዐ fold); not itself a headword or listed variant | stem gloss "keeper, guardian" (agent noun of "to guard, keep, observe") | candidate **"and keeper of"** (both occs identical in shape: 34589 "ወዓቂበ ትእዛዛቲሁ ለእግዚአብሔር", 34590 "ወዓቂበ ሕጉ" — construct before "his commandments / his law") | **MEDIUM** | fork/blocker: fold-only initial (ዓ/ዐ) and the construct form itself is not presented in the entry; identification rests on the root + agent noun + the fixed construct collocation in both occurrences.

**ወዘበጦ** (2) | stem ዘበጦ | host n7600 ዘበጠ | stem string is a paradigm form presented in another entry's body: n3109 ሰፌልያ cites "ዘበጦ ነሃቢ በሰፌልያ" (the smith struck with his hammer), and n7600's own body presents ዘበጦ with object ("ዘበጦ ላዕለ ቍየጹ Jsp. p. 328") | stem gloss "to strike, beat, smite" | candidate **"and he struck"** (occ 34316 "ወዘበጦ ርእሶ", 35130 the angel of death "ወዘበጦ ልቦ ወሞተ") | **HIGH** | —

**ወያረውያ** (2) | stem ያረውያ | host n2288 አርወየ | stem string is a one-edit variant of the paradigm form presented in the entry body, ያረዊያ ("እስከ ሶበ ያረዊያ ለምድር Jes. 55,10"); the body also presents ያረውዮሙ (Judith 7,21) | stem gloss "to water, give to drink, irrigate" | candidate **"and it waters (the earth)"** (both occs have rain as subject and ለመድር as object: 35225 "ወያረውያ ለመድር", 35488 "ሶበ ይወርድ ዝናም ወያረውያ ለመድር") | **MEDIUM** | blocker: spelling variant (ያረውያ vs entry-body ያረዊያ); the irrigate sense is occurrence-decided (rain + earth in both verses) but the string attestation is not exact.

**ወይሴሲ** (2) | stem ይሴሲ | host n3015 ሴሰየ | stem string is a paradigm form presented verbatim in another entry's body: n3410 ቀብለ cites Macc. f. 3 "ይሴሲ እመዝገቡ ዘኢይቀብል" — i.e. attested from this corpus's own source tradition | stem gloss "to feed, nourish, sustain, provide food for" | candidate **"and he feeds / nourishes"** (occ 34283 "ወይሴሲ ኵሉ እመዝገቡ ዘኢይቀብል", 34663 "ወይሴሲ ለኵሉ… ለቃሕም ወለአናኵዕ… ወለአራዊት ወለእንስሳ") | **HIGH** | —

**ወይቤለኒ** (2) | stem ይቤለኒ | host n3743 ብህለ | stem string is a paradigm-plus-suffix form presented verbatim in several entry bodies: n378 አልከፈ (Jes. 6,7 "ወይቤለኒ ናሁ ለከፈከ ዝንቱ ከናፍሪከ"), also n2718, n12999, n13253 | stem gloss "to say, speak" (ይቤ "he says" + ለ+ኒ "to me", fused) | candidate **"and he said to me"** (occ 35322 "ወአውሥአኒ ወይቤለኒ እግዚእየ ንብብ", 35326 "ወአውሥአኒ እግዚእየ ወይቤለኒ በከመ ፈቀድከ" — both introduce direct speech addressed to the speaker) | **HIGH** | —

**ወይትመሐፀኑ** (2) | stem ይትመሐፀኑ | host n1018 ተማሕፀነ (root family n1017 አማሕፀነ "to entrust, commit to someone's keeping"; n1020 ምሕፅና "deposit, thing entrusted") | stem string is the headword's imperfect 3pl; the entry body presents the same paradigm (ትትመሐፀኑ Jes. 10,3) | stem gloss "to receive a deposit / be entrusted; (refl.) to commit oneself to protection, take refuge" | candidate **"and they are entrusted with / receive in trust"** (occ 34704 "ወይትመሐፀኑ ፈቃደ እግዚአብሔር በከመ ነገሮሙ አቡሆሙ ኖኅ", 34958 "ወይትመሐፀኑ በኵሉ ዘአማሕፀኖሙ አቡሆሙ" — the object is what the fathers entrusted) | **MEDIUM** | fork: the entry carries two sense branches — deposit-receiving and refuge-taking. The occurrences' objects (the will of God; "all that their fathers entrusted to them", with አማሕፀነ used transitively in the same verse) favour the deposit branch, but the refuge branch is not excluded by the entry, so the display sense is unruled.

**ወይትዋነዩ** (2) | stem ይትዋነዩ | host n6666 ተዋነየ (III,3) | stem string is presented verbatim as a variant in the sibling entry's body: n6665 ተወነየ cites "ደቅ ወአዋልድ ዘይትዋነዩ (v. ዘይትዋነዩ) παίζοντες Zach. 8,5" and n6666's own body has "ደቂቆሙ ይትዋነዩ Job 21,11" | stem gloss "to play, sport, make merry" | candidate **"and they play / make sport"** (occ 34338 "ወይትዋነዩ በእንዚራ ቅድሜከ", 34852 "ወይዘፍኑ ወይትዋነዩ ምስለ አጋንንት" — paired with dancing) | **HIGH** | —

**ወይትጋነይ** (2) | stem ይትጋነይ | host n8508 ተጋነየ (III,3) | stem string is a paradigm form presented verbatim in the entry body ("ነገር ዘይትጋነይ ὑποπίπτουσα Prov. 15,1"; "እንዘ ይትጋነይ ለከ Job 40,22") | stem gloss "to submit oneself, humble oneself before; to supplicate" | candidate **"and he humbles himself / supplicates"** (both tokens at 35395, in the repeated clause "ዘይዔብስ ወይትጋነይ… ወይበኪ ቅድመ እግዚአብሔር" — humbling + weeping before God) | **HIGH** | —

**ወይግዕሩ** (2) | stem ይግዕሩ | host n8561 ግዕረ (also spelled ገዐረ) | stem string is a paradigm form presented verbatim in the entry body and in n7350's body: "ይግዕሩ እመዝራዕተ ብዙኃን Job 35,9" — the very collocation of occ 34744 | stem gloss "to cry out, wail, groan (of the oppressed, imploring help)" | candidate **"and they cry out"** (occ 34744 "ይእተ አሚረ ይበክዩ ወይግዕሩ ወየዓወይዉ", 34920 "ወይግዕሩ በቅድሜሁ") | **HIGH** | —

**ወጐዩ** (2) | stem ጐዩ | host n8648 ጐየ | stem string is the headword's perfect 3pl (ጐየ → ጐዩ), and the exact form is presented in another entry's body: n2700 አስበረ cites "ወአስበርዎሙ ወጐዩ 1 Par. 19,14" | stem gloss "to flee, run away" | candidate **"and they fled"** (occ 34524 "ነተዑ ወጐዩ ኵሉሙ", 34729 "ተዘርዉ ሠራዊቱ ወጐዩ ወቀተልዎሙ ደቂቀ እስራኤል") | **HIGH** | —

**ውሉዶሙ** (2) | stem ውሉዶ (recorded parse ውሉዶ+ሙ) | host n6436 ወልድ | stem string is the headword's listed plural ውሉድ (entry: "subst. m., Pl. ውሉድ filius, natus") carrying the possessive complex -ኦሙ "their" (linking -ኦ- + -ሙ, whence the recorded split) | stem gloss "son, child"; plural "sons, children" | candidate **"their sons / children"** (occ 34516 "ወጸወውኩ ውሉዶሙ ወደቂቆሙ", 34569 "ወይሜህሩ ውሉዶሙ ወአዋልዲሆሙ") | **HIGH** | —

**ዕሡራን** (2) | stem ዕሡራነ (recorded target; form itself is the plural in -አን) | host n5554 እሱር, participle of n5550 አሰረ (also spelled አሠረ) "to bind" | stem string is a double-fold spelling of the participle plural presented verbatim in the entry body: "እሱራን እሙንቱ ከመ ጾረ ኵስሕ Jes. 46,1"; "ከናፍር ጠበብት እሱራን በአእምሮ Prov. 15,7" | stem gloss "bound, tied (ones)" | candidate **"bound ones / prisoners"** (occ 34183 "እንዘ ዕሡራን ወቍሱላን" — bound and wounded, parallel plurals; 35050 "ወፈታሑ ዕሡራን ውእቱ" — "he is the one who looses the bound") | **MEDIUM** | blocker: fold-only identification on two classes at once (ዕ for እ, አ/ዐ class; ሡ for ሱ, ሠ→ሰ class). No exact-spelling attestation; sense is nonetheless fixed by the parallel ቍሱላን and the ፈታሑ collocation.

**ዘረከቡ** (2) | stem ረከቡ | host n2262 ረከበ | stem string is the headword's perfect 3pl; the entry's sense branch (b) is stated in the entry head itself ("potiri, assequi, invenire ረከበ I,1") with the derived agent n2271 ረካቢ "inveniens" | stem gloss "to obtain, get, find, acquire" (branch b; branch a is "to mount, ride") | candidate **"that they found / obtained"** (ዘ + perfect 3pl; occ 34645 "ወኵሎ ዘረከቡ ያተጋብዑ ከመ ይዝግቡ ውስተ አብያቲሆሙ", 35085 "ወኵሎ ዘረከቡ እምውስተ አህጉሪሆሙ አማሰኑ" — in both, the object is goods/spoil found and gathered or destroyed) | **HIGH** | fork noted, occurrence-decided: branch (a) "mount/ride" is impossible with these objects; branch (b) is the entry's own stated sense for the perfect stem.

**ዘራእከ** (2) | stem ራእ (recorded parse ዘ+ራእ+ከ) | host — the recorded stem string is NOT a lexeme; the true host is n7550 ዘርእ (subst.) / n7547 ዘርአ (verb), via reparse (below) | what the string is: residue of a mis-segmentation. The whole form ዘራእከ is attested verbatim in two entry bodies, n4220 ትለቤ and n6054 ከሚር, both citing Macc. f. 5: "እመ ዘራእከ ከሚረ ተአርርኑ ተልቤ / እመ ዘራእከ ሥርናየ ተአርርኑ ስገመ" — the very passage of both occurrences (34385 and 35212 are this sowing parable: barley → barley, flax → flax) | stem gloss (true lexeme) "seed; sowing" (n7550: "satio, sementis; semen cujusvis generis") | candidate **"that you sow / your sowing"** — reparse ዘርእ + -ከ "your" (ዘርእከ written ዘራእከ), i.e. "what you sow" | **MEDIUM** | blocker: the recorded stem ራእ cannot carry a gloss; the identification requires discarding the recorded parse in favour of ዘርእ+ከ, which the Dillmann citations of the whole word support but no entry states as a parse. A nominal reading ("your seed/sowing") and a verbal reading ("that you sow", ዘርአ + object/subject suffixes) also remain formally open.

**ዘርኦሙ** (2) | stem ዘርኦ (recorded parse ዘርኦ+ሙ) | hosts n7547 ዘርአ / n7550 ዘርእ (see note) | **carried forward from BATCH83_DOSSIER_2026-12-19.md §A.4, verified still unglossed live (gloss NULL, both occurrences re-read: 34864 book 93, 35052 book 94).** The dossier's identification: stem ዘርኦ → n7547 ዘርአ "[rarius ዘርዐ; vid. ዘረወ et ዘርዘረ] Subj. ይዝራእ; semen…", with the supplement entries n7565/n7566/n7568 ዘርዐ "to sow" — graded MEDIUM (homograph fork). **What the fuller CSV text changes:** the dossier's entry list omits n7550 ዘርእ, the noun entry ("subst., Pl. አዝርእት; satio, sementis; semen cujusvis generis Gen. 1,11…"), which is the natural host for the nominal reading, and n7547's own body is the verb "semen spargere, seminare, serere" (to sow), not primarily the noun. Both occurrences are nominal: 34864 "ከመ ያብዝኅ ዘርኦሙ ከመ ኆፃ ባሕር ወከመ ከዋክብተ ሰማይ" (their seed multiplied like sand / stars = offspring) and 35052 "ወዲበ ምድርኒ ያማስን ዘርኦሙ" (object of "destroy"). | stem gloss "seed, offspring" (n7550) / "to sow" (n7547, verbal branch) | candidate **"their seed (offspring)"** | **MEDIUM** (grade as carried forward) | fork: verb stem (ዘርአ "to sow", + -ኦ object: "sows it") vs noun (ዘርእ "seed" + possessive -ኦሙ "their"). The occurrences decide for the noun, and n7550 now documents that branch directly, but the dossier grade is retained pending a ruling, since the recorded stem's -ኦ split (ዘርኦ+ሙ) presupposes the linking-vowel analysis either way.

**ዘይትመሰው** (2) | stem ይትመሰው | host n1310 ተመስወ (III,1; rare variant ተመሰወ) | stem string is a paradigm form presented verbatim in the entry body: "ከመ ይትመሰው መዓረ ግራ እምገጸ እሳት Jes. 64,2" — the wax-before-fire simile that is also occ 35280's own wording ("ከመ ሰምዕ ዘይትመሰው በእሳተ") | stem gloss "to melt, liquefy, dissolve (of ice, wax, metal)" | candidate **"that melts"** (ዘ + imperfect 3ms; occ 35101 "ከመ ሰምዕ ዘይትመሰው በእሳተ ወኢተርፈ", 35280 as above) | **HIGH** | —

**ዘይኴንኖ** (2) | stem ይኴንኖ | host n6244 ኰነነ (I,2) | stem string is the headword's imperfect 3ms + -ኦ object; the entry body presents the paradigm ("በመዋዕለ ይኴንኑ መሳፍንት Ruth 1,1"; "ለኰንኖ Jes. 3,13") but not the -ኦ form itself | stem gloss "to judge, condemn" | candidate **"that judges him / who judges him"** (both occs are the fixed negative formula: 34276 and 35475 "ወአልቦ ዘይኴንኖ ውእቱ ሰይኴንን ኵሎ" — "there is none who judges him; he himself judges all") | **MEDIUM** | blocker: the -ኦ object form is composed, not attested; the imperfect stem spelling ይኴንን is paradigm-presented, so the only unproven link is the suffix attachment (regular, but unattested for this lexeme in the CSV).

**የሀቦ** (2) | stem ሀቦ (recorded parse የ+ሀቦ) | host n6398 ወሀበ | what the string is: not a standalone lexeme — it is the headword's subjunctive stem (entry presents Subj. የሀብ, Imperat. ሀብ) carrying the 3ms object suffix -ኦ, with the የ- of the whole form doing double duty in the recorded parse | stem gloss "to give" | candidate **"that he give (it/him)"** (occ 34709 "ከመ የሀቦ ምድረ ርስት ሎቱ ወለዘርኡ" — "that he give him the land as an inheritance"; 34946 "ከመ የሀቦ ዘርዓ በጽዮን") | **MEDIUM** | fork/blocker: -ኦ as object suffix ("give it") vs part of a subjunctive allomorph; and the recorded segmentation (የ+ሀቦ) misassigns the person prefix. Sense "give" is certain; the exact display composition is not paradigm-attested in the CSV.

**የኃሥሥዎ** (2) | stem የኃሥሥ (recorded parse የኃሥሥ+ዎ) | host n4474 ኀሠሠ | stem string is a fold-spelled form of the paradigm presented in the entry (Subj. ይኅሥሥ): ኃ for ኀ (ሀ/ሐ/ኀ class) and ሥ for ሠ (ሠ→ሰ class) | stem gloss "to seek, search for, inquire after" | candidate **"he seeks them"** (የ- imperfect 3ms + -ዎ "them"; occ 34713 "አመ ይቀትሎሙ ውእቱ አሚረ የኃሥሥዎ ወይተመየጡ ወይገይሡ ኀበ እግዚአብሔር", 34932 same clause) | **MEDIUM** | blocker: fold-only identification on two classes; no exact-spelling attestation of የኃሥሥዎ or its stem in the CSV.

**ያኃልቆሙ** (2) | stem ያኃልቆ (recorded parse ያኃልቆ+ሙ) | host n4407 አኅለቀ (II,1) | stem string is a fold-spelled form of the paradigm presented in the entry body, which cites the -ቆሙ form itself: "አኅለቆሙ በነደ እሳት καταναλῶσαι Sir. 45,19" (ኃ for ኀ) | stem gloss "to consume, burn up, finish off" | candidate **"he will consume / destroy them"** (ያ- imperfect 3ms of the causative + -ሙ; occ 34807 "ይእተ አሚረ ያኃልቆሙ እግዚአብሔር ለገባርያነ እኪት", 35033 "እስከ ያኃልቆሙ ለሠራዊተ ከናኔዎን ወኤዊዎን…") | **MEDIUM** | blocker: fold-only (ኃ/ኀ) on the stem's first radical; the -ቆሙ composition itself is entry-body attested under the exact-spelled host.

**ይረግሙከ** (2) | stem ይረግሙ (recorded parse ይረግሙ+ከ) | host n2370 ረገመ | stem string is the headword's imperfect 3pl (entry presents Subj. ይርግም; sense branch "male precari, maledicere, exsecrari") + proven 2ms suffix -ከ "you" | stem gloss "to curse, execrate" | candidate **"they curse you"** (both occs are the blessing/cursing formula: 35070 "ወእለ ይረግሙከ ርጉማነ ይኩኑ", 35076 "ወእለ ይረግሙከ ርጉማነ ለይኩኑ" — "those who curse you shall be cursed") | **HIGH** | —

**ይኄይስ** (2) | stem ይኄይሰ (recorded target; form ends in ስ) | host n4643 ኀየሰ (I,2) | stem string is a paradigm form presented verbatim in the entry body: "ዘይኄይስ ይከውን ኀቤከ βέλτιον ἔσται σοι Jer. 45,20" | stem gloss "to be better, be preferable, surpass" | candidate **"it is better / preferable"** (occ 35137 "ወይኄይስ አሐቲ ዕለት ተፈሥሖ… እምአዕላፍ ዓመታት" and "ይኄይስ አሐተ ሰዓተ ሣህለ ዚአከ"; 35415 "ይኄይስ ኅዳጥ ዘበጽድቅ እምብዙኅ ብዕለ ኃጥአን" — all comparative with እም) | **HIGH** | note: the recorded target ይኄይሰ carries a final ሠ/ሰ spelling wobble against the form ይኄይስ itself; the form, not the target string, is what the entry body attests.

**ይኳንንዎሙ** (2) | stem ይኳንን (recorded parse ይኳንን+ዎሙ) | host n6244 ኰነነ (I,2) | stem string is a vowel-order variant of the imperfect presented in the entry body (ይኴንኑ Ruth 1,1): ኳ for ኴ; + -ዎሙ "them" | stem gloss "to judge, condemn" | candidate **"he judges them"** (occ 34728 "እለ ይኳንንዎሙ አሕዛብ", 34730 "አሕዛበ እለ ይኳንንዎሙ" — in both, the nations are the judged object and God the implied judge who then delivers) | **MEDIUM** | blocker: imperfect stem spelling variant (ይኳንን vs entry ይኴንን) and the -ዎሙ form unattested; same lexeme as ዘይኴንኖ above, differently spelled in the corpus.

**ይፈቅርዎ** (2) | stem ይፈቅር (recorded parse ይፈቅር+ዎ) | host n9936 አፍቀረ (II,1), on the inus. root n9935 ፈቀረ | stem string is a variant imperfect of the headword: the entry's paradigm is ያፈቅር (II,1); our form has ይ- for ያ- and the plural -ኡ is absorbed before -ዎ "him" | stem gloss "to love, hold dear" (ἀγαπᾶν, φιλεῖν) | candidate **"(those who) love him"** (both occs are the identical relative clause ለእለ ይፈቅርዎ: 34508 "ለእለ ይፈቅርዎ ለአብርሃም…", 35175 "ለእለ ይፈቅርዎ" in a list of God's recompenses) | **MEDIUM** | blocker: the ይፈቅር imperfect allomorph is not presented in the CSV (no body hit for ይፈቅር or ያፈቅርዎ); identification rests on the root + the causative entry + the fixed relative-clause context.

**ይፌኑ** (2) | stem ፌኑ (recorded parse ይ+ፌኑ) | host n10022 ፈነወ (I,2) | stem string is the headword's subjunctive stem, attested in the same shape inside other entries' bodies with the 1sg prefix: n3206 ቁላቤ and n5090 ነዓዊ cite "እፌኑ ላዕሌሆሙ ቁላቤ" and "እፌኑ ብዙኃነ ነዓዊያነ Jer. 16,16" | stem gloss "to send" | candidate **"he sends"** (ይ- 3ms subjunctive; occ 34744 "ይፌኑ ኀቤሆሙ አሕዛበ እለ ያመነድብዎሙ", 34922 "ይፌኑ ቦሙ አሕዛበ እለ ይሣቅይዎሙ" — God sends afflicting nations in both) | **HIGH** | —

**ገራውህ** (2) | stem ገራውሀ (recorded target; form ends in ህ) | host n8363 ገራህት | stem string is (a spelling of) the plural presented in the entry itself: "subst., Pl. ገራውህ [i.q. قَرَاح campus ad serendum purus redditus] ager vel campus arabilis" | stem gloss "arable field, farmland"; plural "fields" | candidate **"fields"** — possibly **"his fields"** (occ 34266 "ወሲሰዮሙ እከ ገራውህ", 34857 "ሴሰዮሙ እክለ ገራውህ" — in both, the food comes from a possessor's fields, and the parallel phrases carry possessives) | **MEDIUM** | fork: the entry presents ገራውህ as the bare plural, but the form's final -ህ in both occurrences may instead/additionally be the 3ms possessive "his" on a plural ገራው-. The recorded target's final ሀ (for ህ) leaves the split unresolved; sense "field(s)" is not in doubt.

**ገበርነ** (2) | stem ገበር (recorded parse ገበር+ነ) | host n8420 ገብረ | stem string is the headword's perfect stem + proven 1pl subject suffix -ነ "we" | stem gloss "to do, make, work, act" | candidate **"we did / we have done"** (occ 34202, servants reporting: "ገበርነ ዘአዘዝከነ" — "we have done what you commanded us"; 35302 "ወለእመ ገበርነ ሠናየ" — "if we do good") | **HIGH** | —

**ግበሪሃ** (2) | stem ግበሪ (recorded parse ግበሪ+ሃ) | host n8427 ግብር (root n8420 ገብረ) | stem string is the headword's plural ግበር in its -ኢ- linked form before the suffix, and the whole suffixed form is presented verbatim in another entry's body: n8254 ግልወት cites "ንዋየ ግበሪሃ ለደብተራ" (the equipment/furnishings of the tabernacle) | stem gloss "work, operation; (plural/collective) works, equipment, furnishings" | candidate **"its / her equipment"** (ግበሪ + -ሃ "her/its"; occ 35103 "ወይኩን ለቤተ ይ ግበሪሃ", 35104 "ወዓሠነ የግበሪሃ ለቅድስት ደብተራ" — the holy tabernacle collocation of the n8254 citation) | **HIGH** | note: the ግብር sense range (act / labour / feast in the supplement n12496) is narrowed to "equipment, furnishings" by the tabernacle collocation in both the citation and occ 35104.

**ጽኑዓን** (2) | stem ጽኑዓነ (recorded target, accusative shape) | host n9398 ጽኑዕ | stem string is a paradigm form presented verbatim in the entry body, in both shapes: "ጽኑዓነ ገድ σκληροπρόσωποι Hez. 2,4" and "ዕፀው ጽኑዓን Kuf. 21" | stem gloss "hard, firm, solid, strong" (part./adj.) | candidate **"firm / strong ones"** (plural participle; occ 34145 "እሙንቱ ወራዙተ ጽኑዓን ወኀያላን" — firm and mighty young men; 34151 "እሙንቱሰ ጽኑዓን አምሠጡ ውስተ እዙዝ ደብር") | **HIGH** | —

**ፈነዎሙ** (2) | stem ፈነዎ (recorded parse ፈነዎ+ሙ) | host n10022 ፈነወ (I,2) | stem string is the headword's perfect 3ms, and the whole suffixed form is presented verbatim in another entry's body: n7237 ዕዉቅ cites "ፈነዎሙ ይስብኩ ውስተ ኵሉ በሓውርት Sx. Mag. 14" | stem gloss "to send" | candidate **"he sent them"** (occ 34747 "እግዚአብሔር ፈነዎሙ ከመ ያውፅዑ ሕዝቦ እምቤተ ቅንየት" — God sent Moses and Aaron; 34876 "ለሊሁ ፈነዎሙ በእንተ ዘተዓየሩ ቃለ እግዚአብሔር") | **HIGH** | —

---

## Tally

Assignment population: **40 forms / 80 tokens** (all 2 tokens each).

- **Identified cleanly (HIGH): 22 forms / 44 tokens** — ወአብደሩ, ወአእመረ*, ወእከውን, ወወርኀ*, ወወድቁ, ወዘበጦ, ወይሴሲ, ወይቤለኒ, ወይትዋነዩ, ወይትጋነይ, ወይግዕሩ, ወጐዩ, ውሉዶሙ, ዘረከቡ, ዘይትመሰው, ይረግሙከ, ይኄይስ, ይፌኑ, ገበርነ, ግበሪሃ, ጽኑዓን, ፈነዎሙ.
  (*ወአእመረ and ወወርኀ carry named homograph/variant forks that the forms' own occurrences decide, as documented in their blocks; the other HIGHs rest on verbatim paradigm/body attestation of the form itself or on unambiguous stem + proven-affix composition.)
- **Identified with fork / blocker (MEDIUM): 18 forms / 36 tokens** — ወኃጥኡ, ወአልሐቆሙ, ወአውረዶሙ, ወኢታድሉ, ወኢፈርሆ, ወዓቂበ, ወያረውያ, ወይትመሐፀኑ, ዕሡራን, ዘራእከ, ዘርኦሙ, ዘይኴንኖ, የሀቦ, የኃሥሥዎ, ያኃልቆሙ, ይኳንንዎሙ, ይፈቅርዎ, ገራውህ.
- **Unidentified: 0 forms / 0 tokens.** Every recorded stem was traced to a host lexeme. The single case where the recorded stem string itself is not a lexeme is ዘራእከ (recorded stem ራእ), where the whole form is nonetheless attested verbatim in Dillmann entry bodies (n4220, n6054, both citing Macc. f. 5, this corpus's own passage) and the lexeme is recovered by reparse (ዘርእ+ከ); it is counted under MEDIUM, not unidentified.

---

# §2 — Widened-attestation retry

# Research R2 — Section 2: The widened-attestation retry (Dillmann-citation route)

READ-ONLY research, 2026-12-20. No DB writes, no applies. Sources actually
consulted: the live DB (`bible_v2.db`, read-only connection —
`meqabyan_gloss` + `meqabyan_words` + `verses`), the class analysis in
`meqabyan-gloss-work/mediums.json` (every queued form's recorded
segmentation checked there), the Batch 82 pre-check dossier
(`proactivity/BATCH82_PRECHECK_2026-12-19.md` §2), and the full host-entry
text (`latin_gloss`) in `tables/dillmann/dillmann_entries.csv`.

## Reachability note

The Beta maṣāḥǝft web app (betamasaheft.eu) was **not** used and was not
retried in this pass. It was unreachable in both 2026-12-19 passes, and
the parent's fetch today failed again with no HTTP status; the project's
own issue tracker reports the production site behind a firewall returning
403. No claim below rests on it. It is also established that no unglossed
row's evidence field cites a Beta maṣāḥǝft attestation by name, so the
queue below (Batch 82 §2's widened class) is the whole widened
population. The route taken is the in-house one Kit's 2026-12-19 ruling
defines: a form attested in another Ge'ez text may support a gloss **only
if the attested sense is determinable in that context**; existence alone
supports nothing. Each item below therefore states what the attested
string actually is inside its host entry (cited form in a quoted passage /
paradigm form / spelling variant / vocab gloss), what sense that context
gives it, and whether that sense fits the Meqabyan occurrence.

## Settled-five verification (live, 2026-12-20)

All five forms the parent named as since settled are glossed live in
`meqabyan_gloss`, with the stated glosses:

| Form | Live gloss | Route / note |
|---|---|---|
| ወባርቅ | "Barak" | route `name`; §7 stem-residue HIGH apply 2026-12-20 (proper name, Judges figure; 1M 28:32, 2M 4:3) |
| ዕቡያን | "proud ones, the proud" | route `kit_ruling`; combined MEDIUM apply 2026-12-20 (batch 85 MEDIUMs) |
| ይሴስዮሙ | "he nourishes them" | route `kit_ruling`; combined MEDIUM apply 2026-12-20 (fork named in evidence: shelter vs feeding at 1M 8:5) |
| ይቀውሙ | "they stand" | route `kit_ruling`; combined MEDIUM apply 2026-12-20. Note: the evidence text cites the dependent's occurrence as "2M 14:34", but the form's own live occurrence is 1M 7:22 ("rich and poor stand together in judgment") — the gloss fits that verse |
| ይደሉ | "they are fitting, it is fitting" | route `kit_ruling`; batch 84 MEDIUM apply 2026-12-20 (1M 32:2, of vine shoots) |

**ዘእንበሌከ** (also queued in Batch 82 §2) has **not** settled: live it is
still gloss NULL, route `unresolved`, evidence "no route attests a
gloss", and it does not appear in the Batch 85 dossier. It is worked as a
queued item below (§15).

## Queued forms

### 1. ሐቋሆሙ — 1 token
- **Occurrence:** 1M 15:11 — ወሖሩ ተታቢዖሙ እንዘ ውስተ ሐቋሆሙ አሰይፍቲሆሙ
  ወአርማሂሆሙ ውስተ እደዊሆሙ ("they went in pursuit, with their swords in
  their ሐቋሆሙ and their spears in their hands").
- **Host entry:** n727 (ሐቌ). The attested ሐቋ is a **variant spelling**:
  "etiam ሐቋ, quod librarius libri Job in codice Curz. exarare solebat" —
  the Curzon Job scribe's habitual spelling of ሐቌ. The entry's sense is
  *lumbus, lumbi* "loins" (ቅንት ሐቌከ Job 38:3 etc.), and the plural with
  this very suffix is cited: ሐቌሆሙ "their loins" (ὀσφύες αὐτῶν, Job
  12:18; Isa 32:11; Judith 4:14).
- **Determinable?** Yes — the variant is expressly equated with the
  headword, and the sense is unambiguous.
- **Candidate: "their loins" — HIGH.** Segmentation ሐቋ + -ሆሙ; swords
  carried at the loins fits the verse exactly.

### 2. ሰን — 2 tokens total
- **Occurrences:** 1M 2:11 — ወጽኑዓን እሙንቱ በኀይል ወቦሙ ሰን ወሞገሰ ወቃል
  ("they are strong in power, and they have ሰን and favour and a voice");
  and 2M 19:2, in a parallel list of endowments (ሰን alongside fine
  features, understanding, and a fine voice).
- **Host entry:** n2820 (አስተሰናአወ). The attested ሰነ is **not a token at
  all**: it appears only in the headword note "(nonnumquam per ሳና vel
  ሰነ vel ነዓ scriptum)" — a spelling variant of the stem syllables of
  አስተሰናአወ (IV,3 "to make peace between parties"). No standalone form
  ሰነ/ሰን is quoted, and no sense is assigned to it on its own.
- **Determinable?** No. The host verb's sense ("reconcile, make peace")
  is not assigned to the fragment and does not fit either occurrence,
  where ሰን is a possessed noun in a list of personal endowments.
- **BLOCKED.** Blocker, exactly: the widened "attestation" is an
  orthographic variant note inside another verb's entry; it attests a
  spelling, not a word with a sense. No candidate on this route.

### 3. በአክዋል — 1 token
- **Occurrence:** 1M 6:7 — …ወክሉል በአክዋል ዘኤርሞን ("…and crowned with
  the አክዋል of Hermon", in a string of purity images: living water, the
  sun, a tent of light).
- **Host entry:** n6274 (ኮል). አክዋል is the entry's stated **plural**
  (Pl. አክዋል), cited at Cant 2:5, and the entry cites the near-exact
  phrase from another Ge'ez text: "አክዋል ዘአርሞን — Macc. f. 3". Sense:
  *malum (pomum), fructus malo similis* — "apple; apple-like fruit"
  (μῆλα, Cant 7:9; ኮለ ወርቅ "golden apple", Prov 25:11).
- **Determinable?** Yes — plural form, sense, and even the Hermon phrase
  are all attested in the entry body.
- **Candidate: "with apples (apple-like fruit)" — HIGH**
  (በ + አክዋል; "crowned with the apples of Hermon").

### 4. በእንቲአሃ — 1 token
- **Occurrence:** 1M 19:2 — …ዘቀተሎ በእንቲአሃ እስመ ላህይት ይእቲ ("…whom he
  killed because of her, since she is beautiful" — Cain and Abel, over
  Abel's wife).
- **Host entry:** n5742 (በእንተ). በእንቲአ is the entry's stated
  **pre-suffix form** of the preposition ("quae ante pron. suff. formam
  በእንቲአ assumit"), and the exact token is **cited**: "በእንቲአሃ (ለኀጢአት)
  ኵልነ ንመውት — Sir 25:24", under the sense *ob, propter, causa* —
  "because of, on account of" (በእንቲአሃ "because of her" is precisely
  the Sir 25:24 construction, of Eve).
- **Determinable?** Yes — exact form, exact sense, parallel context.
- **Candidate: "because of her" — HIGH.**

### 5. በውግረተ — 1 token
- **Occurrence:** 1M 2:9 — ወቦ እምኔሆሙ ዘይቀትል አንበሳ በአሐቲ ዝብጠተ ዕብነ አው
  በውግረተ ዕፅ በአሐቲ ጊዜ ("some of them kill a lion with one blow of a
  stone, or by ውግረተ of wood, at a single time").
- **Host entry:** n6794 (ውግረት). ውግረተ is the **construct form cited in
  quoted passages**: ውግረተ እብን "a throwing of a stone" (Clem. f. 170;
  Kedr; F.N. 50,3; "he killed by a throwing of a stone", Clem. f. 239).
  Head sense: *n. act. jactus, conjectus* — "throwing, hurling". (The
  entry's other cited phrase, ውግረተ ዕጣን "fumigation", is the incense
  application of the same "casting" and does not fit here.)
- **Determinable?** The attested sense ("throwing/hurling") is
  determinable, but the fit is imperfect: the Meqabyan object is ዕፅ
  (wood — a club or wooden missile), and the parallel member is a
  "blow/strike" of a stone, so "throw" vs "blow/strike with" is a live
  fork.
- **Candidate: "by a throw/hurling (of a wooden missile)" — MEDIUM**
  (fork named: throwing vs striking, against the ዝብጠተ parallel).

### 6. በየውሃት — 1 token
- **Occurrence:** 1M 25:10 — ወኵሎ ይርኢ በየውሃት በበትር እንተ ውስተ እዴሁ
  ወይርኢ በበትር አባግዒሁ ("he sees/regards all በየውሃት, with the rod in
  his hand, and regards his sheep with the rod" — the shepherd).
- **Host entry:** n7778 (የውሀት). የውሃት is the **parenthetical variant in
  the entry's own heading** — "(የውሃት) subst. (vid. etiam የዋሃት)" —
  with the head sense *comitas, lenitas, humanitas, mansuetudo*
  "gentleness, meekness" (ἐπιείκεια Sap 2:19; πραότης Sir 1:27 etc.),
  and በየውሀት is cited in passages (Asc. Isa 7:6; Prov 10:9; Job 2:9).
- **Determinable?** The main sense cluster is determinable, but the
  entry also carries *simplicitas, integritas, sinceritas* ("simplicity,
  integrity") and a noted "foolishness" reading in one cited passage, so
  the sense is not single.
- **Candidate: "in gentleness, with meekness" — MEDIUM** (fork named:
  gentleness/meekness vs simplicity/integrity in the same entry).

### 7. ንግር — 1 token
- **Occurrence:** 1M 6:25 — …ወአንተሰ ሑር ንግር ወበሎ ከመዝኑ ትትዒየሮ
  ለእግዚአብሔር… ("and you, go, ንግር, and say to him: 'why do you rebel
  against God…'").
- **Host entry:** n6789 (ወገረ). ግር is a **paradigm form**: "Imperat.
  ውግር et ግር et ገር" of ወገረ I,1/I,2 — *jacere, conjicere, projicere*
  "to throw, cast" (ግርዎ ውስተ ተከዚ "cast him into the river", Ex 1:22).
- **Determinable?** The attested sense is determinable — and it does
  **not fit**. The occurrence sits between "go" and "and say to him"
  introducing direct speech; nothing is thrown and no object is
  available to throw. The slot demands a speech verb.
- **BLOCKED on the widened route.** Blocker, exactly: the only sense the
  cited attestation gives ግር ("throw!") is incompatible with the
  occurrence's syntax; a speech-verb parse would need a different
  attestation than n6789's. No candidate on this route.

### 8. አማላከ — 1 token
- **Occurrence:** 1M 28:46 — …ወገዓረተ ኀበ እግዚአብሔር… ኀበ አማላከ አበዊሃ
  ("she cried to the LORD… to the አማላከ of her fathers" — Esther in
  sackcloth and ashes).
- **Host entry:** n1141 (ማሕላ). ማላ occurs only in the entry's
  **supplement/vocab apparatus**: "maḥalā, Pl. መሓላት «serment» — ማላ:
  Ms. BNFabb217, fol. 34v" — i.e. ማላ is a manuscript spelling cited for
  መሐላ/ማሕላ, "oath, adjuration, treaty".
- **Determinable?** The attested sense ("oath") is determinable — and
  does **not fit**: "to the oath of her fathers" is not the verse (the
  parallel member is እግዚአብሔር, and the phrase is the familiar
  "God of her fathers" construction, from አምላክ — a different lexeme
  that this entry does not attest).
- **BLOCKED on the widened route.** Blocker, exactly: the cited string
  attests an oath-word spelling, not the God-word the occurrence
  requires; glossing አማላከ from n1141 would borrow a sense the
  attestation does not carry. No candidate on this route.

### 9. አነብር — 1 token
- **Occurrence:** 1M 13:13 — እስመ ይቤ በትዕቢቱ ወበትምክህቱ አነብር መንበርየ
  መልዕልተ ሰማያት ወከዋክብት ("for he said in his pride: 'አነብር my throne
  above the heavens and the stars…'" — the Lucifer boast; a first-person
  verb governing መንበርየ "my throne").
- **Host entry:** n4793 (ነምር). ነብር occurs only as a **Voc. Ae. gloss
  word**: "Voc. Ae.: ነምር ብ ነብር" — the vocabularies gloss ነምር
  "leopard" (pardus, πάρδαλις, Isa 11:6 etc.) by ነብር. It is a noun, in a
  gloss list, with the sense "leopard".
- **Determinable?** The attested sense is determinable — and does **not
  fit**: a first-person verb slot ("I will ___ my throne above the
  heavens") cannot take "leopard". (Compare Batch 82 item 5, ይነብር,
  where the same recorded segmentation was expressly not allowed to
  borrow ነምር's sense; the sense there came from ነበረ.)
- **BLOCKED on the widened route.** Blocker, exactly: n4793 attests
  ነብር only as a noun gloss for "leopard"; the occurrence is a 1sg
  verb whose sense would have to come from ነበረ "to sit, dwell",
  which is not the cited attestation. No candidate on this route.

### 10. አእ — 1 token
- **Occurrence:** 1M 4:17 — …ወሕፀፀ አእ ምሮትከ ("…and the deficiency of
  the አእ of your ምሮት…", inside a nominal phrase: ወሕፀፀ አእ ምሮትከ is
  governed by "deficiency of").
- **Host entry:** n5371 (አ). አአ is attested as an **interjection**:
  "interjectio dolentis: heu; …acclamantis: heus", with the cited locus
  a proposed reading at Zech 2:6 ("legendum est አአ ጕዩ — ὢ ὢ φεύγετε").
- **Determinable?** The attested sense is determinable — and does **not
  fit**: an interjection ("alas! / ho!") cannot stand as the possessed
  middle term of a "deficiency of the ___ of your ___" construct chain.
- **BLOCKED.** Blocker, exactly: the only attestation gives an
  interjection, and the Meqabyan syntax requires a noun; existence of
  the string supports no gloss here. No candidate.

### 11. ኢይሠየሙ — 1 token
- **Occurrence:** 1M 31:1 — ነገሥትኒ ኢይሠየሙ ዘእንበለ ፈቃድየ ("even kings
  are not appointed except by my will" — parallel: the poor are not
  driven away, the mighty not strengthened, except by God's will/command).
- **Host entry:** n1952 (ተሠይመ, III,1 passive of ሤመ: *poni, collocari;
  constitui, praeponi* — "to be placed, appointed, put in office"). The
  exact form is **cited in a quoted passage**: "ኢይደሉ ይሠየሙ ውስተ ግብረ
  ክህነት — Clem. f. 130" ("it is not fitting that they be appointed to
  the priestly service"), i.e. ይሠየሙ = 3mpl imperfect passive, "they are
  appointed".
- **Determinable?** Yes — exact form, in a negative clause of the same
  shape, with the entry's sense unambiguous.
- **Candidate: "they are not appointed" — HIGH** (ኢ + ይሠየሙ).

### 12. ኢይበቍዖሙ — 1 token
- **Occurrence:** 1M 25:15 — ወርቆሙኒ ኢይበቍዖሙ አላ ውእቱ ማኅተቶሙ ለረሢዓን
  ("their gold too does/will not ኢይበቍዖሙ them; rather, it is their
  testimony against the wicked").
- **Host entry:** n4723 (ተኀፅበ "to wash oneself"). ይበቍዖ is a **word
  inside a quoted passage** cited for another lexeme: "ምንተ ይበቍዖ
  ተኀፅቦ — Sir 31:30" ("what does his washing profit/benefit?", on the
  one baptised from a corpse). The host entry does not gloss ይበቍዖ
  itself; its sense ("profits, benefits", from በቍዐ) is determinable
  from the quoted question's own context.
- **Determinable?** Yes, but at one remove: the sense comes from the
  cited passage's context, not from the host entry's definition, and
  the Meqabyan construction (gold as subject, -ሙ as object) must be
  composed.
- **Candidate: "it does not profit/benefit them" — MEDIUM** (named
  limitation: attestation is a word in a passage quoted for ተኀፅበ;
  sense fixed by that passage, not by the host entry).

### 13. ወእንታክትኒ — 1 token
- **Occurrence:** 1M 19:2 — …ነሥአ ኪያሃ ወእንታክትኒ እንቲአሁ ("…he took her,
  and that-one-ኒ, his እንቲአሁ" — Cain taking Abel's wife; the form
  refers back to the woman just named).
- **Host entry:** n7643 (ዝኩ). እንታክተ is listed as a **paradigm form —
  expressly unattested**: in the demonstrative's paradigm, fem.
  nominative እንታክቲ is attested (Hen 85:6; Ruth 2:6; Ex 2:8; 1 Reg
  1:26; Ezek 36:35…), but "Acc. እንታክተ: nondum reperi" — Dillmann
  states he has not found the accusative. The paradigm's sense is fully
  given: the remote demonstrative, fem. "that (woman/one)", ἐκεῖνος.
- **Determinable?** The family's sense is determinable and fits the
  occurrence (a feminine referent just mentioned), but the exact
  attested-sense condition fails for this case-form: Dillmann himself
  records it as not found, and the -ኒ enclitic ("also/too") stacked on
  it is a further composition.
- **Candidate: "and that (woman) also" — MEDIUM** (fork/limitation
  named: nominative እንታክቲ attested, accusative እንታክተ declared
  *nondum reperi* by the host entry; -ኒ read as the enclitic "also").

### 14. ይውዕል — 1 token
- **Occurrence:** 1M 5:17 — ወይወፍር ሰብእ ውስተ ተግባሩ ይውዕል ወይትቀነይ እስከ
  ይመሲ ("man goes out to his work; he ይውዕል and labours until evening").
- **Host entry:** n6711 (ወዐለ). ውዕለ is the entry's **headword variant**
  ("et ውዕለ I,1"), and the entry cites this very line: "homo ይውዕል
  ወይትቀነይ እስከ ይመሲ — Ps 103,24; ይወፍር ሰብእ ውስተ ተግባሩ ወይውዕል…
  Macc. f. 3", under the sense *diem agere vel transigere, opus diurnum
  facere* — "to spend/pass the day, do the day's work" (the broader
  entry sense is *morari, manere* "to stay, remain", narrowed here by
  the እስከ ይመሲ "until evening" frame).
- **Determinable?** Yes — the Meqabyan verse is one of the entry's own
  cited passages, with the day's-work sense assigned to it there.
- **Candidate: "he spends the day (at his work)" — HIGH.**

### 15. ዘእንበሌከ — 1 token (live state: still unglossed — see verification above)
- **Occurrence:** 1M 2:24 — ወንሕነሰ አልብነ ባዕድ አምላክ ዘእንበሌከ ("as for
  us, we have no other god ዘእንበሌከ").
- **Host entry:** n5735 (እንበለ). እንበሌ is the entry's stated
  **pre-suffix form**: "Praep.; ante pron. suff. formam (ዘ)እንበሌ
  assumit, ut: እንበሌየ al.", with the prepositional senses *praeter,
  extra, excepto* "except, besides" and *sine, absque* "without"
  (ዘእንበሌሆሙ Sir 38:32; ዘእንበለ ንጉሥ Hos 3:4…).
- **Determinable?** Yes — the form-with-suffix is expressly presented,
  and in a negative clause ("we have no other god ___ you") only the
  *praeter* sense ("except/besides") is available; "without you" would
  invert the verse.
- **Candidate: "except you, besides you (other than you)" — HIGH**
  (ዘ + እንበሌ + -ከ).

## Tally

Queue worked: **15 forms** (the 14 named in the task plus ዘእንበሌከ,
verified still unglossed live).

- **HIGH — 6:** ሐቋሆሙ "their loins" · በአክዋል "with apples (apple-like
  fruit)" · በእንቲአሃ "because of her" · ኢይሠየሙ "they are not appointed"
  · ይውዕል "he spends the day (at his work)" · ዘእንበሌከ "except you,
  besides you".
- **MEDIUM — 4:** በውግረተ "by a throw/hurling (of a wooden missile)"
  (throw vs strike fork) · በየውሃት "in gentleness, with meekness"
  (gentleness vs simplicity/integrity fork) · ኢይበቍዖሙ "it does not
  profit them" (sense fixed by the quoted passage, not the host entry)
  · ወእንታክትኒ "and that (woman) also" (exact accusative form declared
  unattested by Dillmann).
- **BLOCKED, no candidate on the widened route — 5:** ሰን (spelling-
  variant fragment, no sense assigned) · ንግር (attested sense "throw!"
  incompatible with a speech slot) · አማላከ (attested string = "oath"
  spelling; the occurrence needs the God-word) · አነብር (attested string
  = noun gloss "leopard"; the occurrence is a 1sg verb) · አእ (attested
  string = interjection; the occurrence is a construct-chain noun).

Settled before this pass and verified live: **5** (ወባርቅ, ዕቡያን,
ይሴስዮሙ, ይቀውሙ, ይደሉ). Together with the 15 above, that accounts for
all 20 forms of Batch 82 §2: 5 settled + 6 HIGH + 4 MEDIUM + 5 blocked.
The 5 blocked forms are not evidence failures of effort — in each case
the cited body attestation was located and read, and it either assigns
no sense to the string or assigns a sense the Meqabyan occurrence
cannot take; under Kit's ruling (existence alone supports nothing) they
stay unglossed on this route.

---

# §3 — Leslau-queue triage

# Research round 2 — Section 3: Leslau-queue triage

READ-ONLY research, 2026-12-20. No DB writes, no applies. For each held form:
one concrete in-house attempt not tried before, after checking the form's
dossier history (meqabyan-gloss-work dossiers + sources/meqabyan/RULINGS).
Live state re-verified from `meqabyan_gloss` / `meqabyan_words` on 2026-12-20;
every form below is 1 token unless noted. Attempt kinds: (a) spelling-variant
search across the Dillmann CSV (headwords, variant_forms, entry bodies) under
the layer fold (ሀ/ሐ/ኀ→አ class, ሠ→ሰ, ጸ/ፀ, አ/ዐ) and common alternations;
(b) fuller-entry reading of the complete `latin_gloss`; (c) corpus-internal
(all occurrences, same-verse/chapter parallels, corpus doublets, Wikisource
draft rendering for 2M/3M forms); (d) the Psalter attempt (አመክሮ only).

Grades: HIGH only on lexicon attestation for the form/stem with fitting sense,
unambiguous composition, same-verse doublet, unique one-edit variant, or
determinable widened attestation. Context-only caps at MEDIUM.

---

## 1. አመክሮ — 3M 7:2 (book 95, vid 35433)

- **Live state:** 1 tok; gloss = the 440-char n13135 (አስተሓይጾ) supplement dump,
  route dillmann_body — the standing carve-out HOLD row, not a settled gloss.
- **Tried before:** carve-out dossier §4 — form attested in Dillmann citations
  (n1439 paradigm አመክሮሙ "he tested them"; n13135 verbal noun "examination"),
  neither value fits the Ps 27:3 slot; ዱኒ blank everywhere; held for Leslau
  CDG or a second witness of 3M 7:2. The Ge'ez Psalter wording of Ps 26:3 was
  expressly named as NOT retrieved.
- **This attempt (d) — the Psalter wording, retrieved:** The Psalms work in
  the Beta maṣāḥǝft Works repo is **LIT2000Mazmur** ("Psalms (LIT2000Mazmur,
  41,205 words)" per the repo's secondary listings; repo root and its
  `1001-2000` directory verified live on github.com/BetaMasaheft/Works,
  master @ bc26f4b). betamasaheft.eu was not retried, per instruction. The
  LIT2000Mazmur church text was read via a Psalter page that prints it verse
  by verse beside Ludolf's 1701 text (bookofscribes.app/028-Ps, which states
  its church text is Beta maṣāḥǝft LIT2000Mazmur). **Ps 26:3 (LXX/Rahlfs
  numbering; MT 27:3), both witnesses identical in the relevant clause:**
  እመኒ ፀብአኒ ተዓይን ኢይፈርሀኒ ልብየ፤ **ወእመኒ ሮዱኒ ፀባኢት አንሰ ቦቱ ተወከልኩ** —
  "if a camp makes war on me, my heart will not fear; and if hosts pursue me
  (ሮዱኒ), as for me, I have trusted in him." No Psalter text exists in the
  project's own `sources/` (checked: no psalm/mazmur/dawit file). Dillmann
  entries citing the verse: none cite "Ps. 26,3" or "Ps. 26,4" (CSV body
  search; the "Ps. 27,3" hits, ሰሐበ n2481 and ገባሪ n8431, are MT-numbering
  citations of a different verse and do not touch this clause).
- **Result: STILL HELD** — but the named gap is now closed, and the answer is
  negative for a lexeme reading. The Psalter clause has **no አመክሮ and no
  ዱኒ**: its verbs are ተዓይን ("encamp", of the camp) and ሮዱኒ ("they pursued
  me", ሮደ n2293 "incurrere, invadere, oppugnare"; ሮዱኒ itself attested at
  Job 16:10, 16:14). 3M 7:2's tail (አንሰ ቦቱ ተወከልኩ) is verbatim Ps 26:3b, so
  the 3M clause is a compressed/worn paraphrase of this exact wording, and
  አመክሮ stands where the psalm has ወእመኒ (and the lost ተዓይን clause). No
  value of አመከረ (n1439) or of the n13135 verbal noun construes there.
  **Witness still missing:** Leslau CDG s.v. አመከረ, or a second manuscript
  witness of 3M 7:2 showing a different (fuller) reading of the clause.

## 2. ዱኒ — 3M 7:2 (book 95, vid 35433)

- **Live state:** 1 tok; gloss NULL, route unresolved — held with አመክሮ.
- **Tried before:** carve-out dossier §4 — whole-text Dillmann grep: all 11
  hits are the enclitic -ኒ on other verbs; no headword ዱን/ደኒ/ዲኒ/ድን;
  Wiktionary, SEDonline, TraCES blank.
- **This attempt (d)+(c):** the retrieved Ps 26:3 wording (see §1) read
  against the 3M clause token by token, plus n2293 (ሮደ) read in full.
  Alignment: 3M አመክሮ **ዱኒ ፀባዒት** አንሰ ቦቱ ተወከልኩ ↔ Ps ወእመኒ **ሮዱኒ
  ፀባኢት** አንሰ ቦቱ ተወከልኩ. ዱኒ occupies ሮዱኒ's exact slot, immediately
  before ፀባዒት, and ዱኒ is ሮዱኒ minus its first syllable ሮ- (ሮ|ዱ|ኒ →
  ዱ|ኒ) — the same worn-fragment shape as the batch-41 split-half precedent
  (ዘአድኃ, MEDIUM top).
- **Result: candidate "…pursued me" (the worn tail of ሮዱኒ, ሮደ n2293) —
  MEDIUM (top).** Basis: determinable widened attestation — the source
  verse's wording is now retrieved and the alignment is exact on both sides
  (ፀባዒት after, the verbatim psalm tail after that); ሮዱኒ is itself a
  Dillmann-presented form (Job 16:10, 16:14). Not HIGH: ዱኒ as written is a
  fragment — the ሮ- loss is attested nowhere else, and the reading stands
  only with its lost head restored. (Glossing ዱኒ alone does not settle
  አመክሮ; the pair's other half stays held, §1.)

## 3. ወኃጥአ — 1M 4:8 (book 93, vid 34212)

- **Live state:** 1 tok; gloss = the 236-char n13514 (አሠናዬ) bystander dump,
  route segmentation (target ኃጥአ) — held in the 5b dossier, item 16.
- **Tried before:** 5b dossier — "in-house the stem has no verb entry: the CSV
  holds only the participle ኃጥእ (n4693)"; held for Leslau CDG or printed
  Dillmann s.v. ኃጥአ/ኀጠአ.
- **This attempt (a)+(b)+(c):** variant search under the fold found the verb
  entry the 5b pass missed — **n4689 ኀጥአ I,1** (headword spelled with ኀ-,
  1st order; our form with ኃ-, 3rd order of the same letter), read in full:
  etymon gloss "aberravit a scopo, peccavit", but the entry's dominant,
  "creberrime" sense is **non habere, carere, egere, destitui re — "to lack,
  not have, be without"** (c. Acc. or a ዘ-clause; the peccare sense is
  expressly "rarius"). Corpus parallels in the identical construction:
  ወኃጥኡ ዘይረድኦሙ (1M 15:7, "and they lacked one who would help them") and
  ወኃጥኡ ዘይገብሩን (2M 20:13), which the Wikisource draft itself renders
  "and lacked a plan". Our verse has the same frame: ወኃጥአ ዘይገብር.
- **Result: candidate "and he lacked, was without (one who…)" — MEDIUM
  (top).** Basis: stem attested with fitting sense (n4689, read in full) +
  two same-construction corpus parallels, one draft-confirmed. Not HIGH:
  the ኃ-spelled perfect itself is unattested in Dillmann (entry and
  citations all spell ኀ-), and 1M 4:8's ዘይገብር object is elliptical (the
  persecutor plots, lacks an agent/occasion, then buries the martyrs).

## 4. ዓረፍት — 2M 12:14 (book 94, vid 35131)

- **Live state:** 1 tok; gloss = the 193-char n13724 (ሰቋሪ) bystander dump,
  route dillmann_body — held in the 5b dossier, item 17.
- **Tried before:** 5b dossier — "the stem's main entry n7050 (ዐረፈ) is a
  root note only, giving no entry for the -t noun"; a "rest" reading was
  floated from the root family as context inference; held for Leslau CDG or
  printed Dillmann s.v. ዐረፈ.
- **This attempt (a)+(b):** variant search across headwords under the አ/ዐ
  fold found the cross-reference entry the 5b pass missed — **n7057 ዐረፍት:
  "paries, vid. sub አረፈ"** — Dillmann lists the ዐ-spelled noun itself, with
  the sense "wall", pointing to n5545 አረፍት ("paries, τοῖχος … murus,
  moenia", incl. the 1 Sam/1 Kgs "urinate against the wall" formula's
  construction at n5833). The competing n7053 ዕረፍት "quies, requies" is a
  different headword (ዕ-, not ዐ-/ዓ-). Same-text doublet: ወኢበዓረፍት at
  1M 22:9 was Kit-ruled "and not (one) on a wall" on this same lexeme
  (carve-out §7). Our verse is the same formula tail: ኢያትረፉ እስከ
  አኢያስተአዝብ ውስተ ዓረፍት — "they did not spare (any) unto one who urinates
  on a wall"; the Wikisource draft renders the verse with "near the walls".
- **Result: candidate "wall" — HIGH.** Basis: lexicon attestation for the
  ዐ-spelled form itself (n7057, sense given in the cross-reference, body at
  n5545), the ruled same-text doublet, and the formula context. ዓረፍት is
  the ዓ- (4th-order) spelling of the attested ዐረፍት, inside the task fold's
  አ/ዐ class. The 5b "rest" float is superseded: it rested on n7053, a
  different letter.

## 5. ወረርሁ — 1M 2:16 (book 93, vid 34154)

- **Live state:** 1 tok; gloss = the 347-char n12630 (ወረረ) supplement text,
  route kit_ruling_segmentation (parse ወረረ+ሁ) — HELD, TraCES-hold dossier
  item 30 (the bulk-layer gloss was never a settlement).
- **Tried before:** TraCES-hold dossier — parse does not fit the occurrence
  (plural subject, singular suffix); held for Leslau CDG / printed Dillmann
  s.v. ወረረ (in-house entry is the TraCES supplement only).
- **This attempt (c)+(a):** full context read (1M 2:15–17: the townspeople's
  plea, the weeping, the prayer that follows) and a TEI spelling check —
  LIT1819Maccab.xml reads ወረርሁ፡, the same single witness, no variant.
  Variant search: no noun ወረር/ረር, no other ወረረ form, in CSV headwords,
  variants or bodies beyond n12630 itself.
- **Result: STILL HELD.** The context confirms the syntax problem rather
  than solving it ("በከቱ ኅቡረ ወረርሁ እምእግዚአብሔር" — a plural weeping
  subject with a 3ms suffix and an እም- phrase). **Witness still missing:**
  Leslau CDG or printed Dillmann s.v. ወረረ, or a second witness of 1M 2:16.

## 6. ድሞፀ — 1M 14:16 (book 93, vid 34503)

- **Live state:** 1 tok; gloss "sound of", route kit_ruling — Kit-ruled
  2026-12-19 as a carve-out, grade MEDIUM. This section's brief was only the
  second-witness want.
- **Tried before:** carve-out dossier §1 — form unattested in Dillmann's
  full text, Wiktionary, TraCES; unique one-edit target ድምፀ; named missing
  evidence: a second manuscript witness of 1M 14:16, or Leslau CDG s.v.
  ድምፅ distinguishing the spelling.
- **This attempt (b):** the complete n7889 (ድምፅ) entry body read in full,
  hunting a printed-Dillmann distinguishing sub-sense, a ድሞፀ citation, or
  Voc. Ae. material. Findings: the entry's only variant note is "(raro
  ደምፅ)"; its multitude-sense citations are Ex 32:17 and Ex 32:18 (the
  passage 1M 14:16 retells); there is **no ድሞፀ anywhere in the entry, no
  construct-form list that includes it, and no Voc. Ae. line at all**.
- **Result: STILL HELD at its ruled MEDIUM** — the fuller-entry route adds
  nothing. **Witness still missing:** a second manuscript witness of
  1M 14:16, or Leslau CDG s.v. ድምፅ.

## 7. ለታልየ — 1M 12:24 (book 93, vid 34441)

- **Live state:** 1 tok; gloss NULL, route unresolved — standing hold.
- **Tried before:** RULINGS batch 13 — HELD, lean only: ለቃልየ "to my word"
  (ቃል + -የ) named as one of three one-edit targets, no attestation; not a
  recommendation. Standing-hold lists since (batches 16–79) pass it by.
- **This attempt (c):** every corpus occurrence of the rival one-edit
  targets read in place: ለቃልየ at 1M 12:25 — the very next verse, in the
  parallel divine speech ("እምአዕኪዮ ለቃልየ ወኢተዓገሥኪ በምክርየ" — "you
  despised my word and did not submit to my counsel"); ለያልየ at 1M 3:15
  is "and three nights" (ሠሉሰ ለያልየ, a plural of ሌሊት), a different
  construction entirely. ለልየ
  "myself" does not fit the verb frame (ወተሐየይኪዮ ለታልየ, "you despised
  …"). The 12:25 parallel strengthens the ለቃልየ lean — 12:24's charge
  (despising + not doing good) is restated in 12:25 with ለቃልየ — but
  ለታልየ with ት for ቃ still has no attestation, and a proper-name reading
  (ለ + a woman's name ታልየ) cannot be excluded from in-house sources.
- **Result: STILL HELD.** **Witness still missing:** any attestation of
  ታልየ (lexeme or name), Leslau CDG s.v. ቃል/ታለ, or a second witness of
  1M 12:24. The lean remains ለቃልየ "to my word", ungraded.

## 8. ሙኮኑ — 1M 21:9 (book 93, vid 34588)

- **Live state:** 1 tok; gloss NULL, route unresolved — standing hold.
- **Tried before:** passes 1–6 residue; standing-hold lists only. No
  dedicated attempt on record.
- **This attempt (a)+(c):** CSV headword/variant/body search for ሙኮኑ,
  ሞኮኑ, መኮነ, ሙኮን — all zero (body-token search zero). Corpus one-edit
  neighbours under the fold are the ኮኑ family (አኮኑ 10 tok, ኢኮኑ 5, ኮኑ
  12, ወኮኑ 3, all settled), but the ሙ- onset has no parse: no prefix ሙ-
  exists in this layer, and reading ሙኮኑ as ምስለ-contraction or a noun
  ሙኮን is invention. Verse read whole: "ወተወከሉ በብዝኃ ብዕሉ ሙኮኑ ውፁዓነ
  እምጸጋሁ ዘወሀቦሙ" — the form sits between "the abundance of his wealth"
  and "they went out from the grace he gave them", where a verb or a
  wealth-noun is wanted and neither can be verified. TEI (LIT1819) reads
  ሙኮኑ፡ — same single witness.
- **Result: STILL HELD.** **Witness still missing:** Leslau CDG s.v. ኮነ
  (or any attestation of a ሙ- form), or a second witness of 1M 21:9.

## 9. ስዕዎ — 1M 36:34 (book 93, vid 34859)

- **Live state:** 1 tok; gloss NULL, route unresolved — held in RULINGS
  (batch record) with its clause-mate ይረ (see §15).
- **Tried before:** RULINGS — "no lexeme of this spelling in Dillmann, the
  Leslau range, or canon; the clause-mate ይረ is also unglossed."
- **This attempt (a):** the one apparent new lead checked and eliminated:
  the CSV body hit for ስዕዎ is inside n2118 (ረስዐ), and reading that entry
  in full shows the hit is a substring of **ይረስዕዎ** ("they forget him",
  Job 8:13) — a false friend, not an attestation. Variant search (ሠዖ, ሰዖ,
  ስዖ, ሥዕዎ, ስዕወ) across headwords, variants and bodies: no lexeme.
  Corpus one-edit neighbours (ሞዕዎ, ረስዕዎ) are settled forms of other
  stems and fit nothing here.
- **Result: STILL HELD.** **Witness still missing:** Leslau CDG s.v. ስዕዎ
  (or the stem it belongs to), or a second witness of 1M 36:34. The clause
  "ወሶበ ያስተፈሥሆሙ ይረ ስዕዎ ለእግዚአብሔር" still has two unglossed forms in
  a row; neither can carry the other.

## 10. ዋሲ — 2M 4:18 (book 94, vid 34942)

- **Live state:** 1 tok; gloss "border (of Ethiopia)", route
  dillmann_headword — the known-wrong Ludolf gloss; open question since
  batch 41, confirmed open by the 2026-12-19 open-questions round.
- **Tried before:** open-questions round §3 — full n11018 entry read, canon
  0× for both spellings, TEI single witness, whole of 2M 4 read, draft
  absorbs the word silently; Leslau expressly unchecked in that round.
- **This attempt (a), as briefed:** variant ጋሲ worked three ways.
  (i) CSV headword: **n11178 ጋሲ is a bare cross-reference — "vid. ዋሲ
  ጋሲ"** — it adds no sense, no citation, no second Ludolf source.
  (ii) CSV body search for ጋሲ/ዋሲ as tokens: the only hits are inside
  derived stems of other roots (ተሐዋሲ, ፈዋሲ "medicus, sanator" n10053,
  ሐዋሲ) — none is this word, none fits a Levite clause. (iii) In-corpus
  parallel: none exists — ዋሲ and ጋሲ are both 0× in the canon counts and
  the form is a single occurrence in the three books; the Wikisource draft
  at 4:18 renders "He gave these to the priest whom he had appointed",
  again with no separable equivalent.
- **Result: STILL HELD (open question; live gloss still known-wrong).**
  **Witness still missing:** Leslau CDG s.v. ዋሲ/ጋሲ — still never checked
  — or a second manuscript witness for 2M 4:18. The name/appositive reading
  ("the Levite Wasi") remains context-only and below recommendation.

## 11. ሐተ — 2M 6:14 (book 94, vid 34989)

- **Live state:** 1 tok; gloss NULL, route dillmann_body_ambiguous —
  batch-84 BLOCKED (item 35).
- **Tried before:** batch 84 — lexeme unidentified; the builder's body
  candidates (ብሕተ n3831, በሐተ n3836, ወሐደ n6492) are false friends; held
  for Leslau CDG or a printed-edition reading. (Its dependent አሐተ was
  separately settled as the free lexeme "one (f.)", n5433 — that does not
  touch ሐተ itself.)
- **This attempt (b)+(a):** the ሐተተ family read in full — n789 ሐተተ I,1
  "scrutari, explorare, examinare" (subj. ይሕትት), n791 ተሐተተ, n795 ሐተታ
  noun "exploratio, examen, inquisitio". No presented form of the family
  is ሐተ: the noun is ሐተታ, and a construct ሐተ (for ሐተተ) is nowhere
  cited. Variant search (ኀተ, ሓተ, ሀተ) across headwords/variants/bodies:
  no lexeme. Corpus/draft: the phrase is ምሉ ሐተ, standing between the
  drawn swords and the sleeping king; ምሉ is settled "full of", but
  "full of scrutiny/examination" construes nothing in the apparition
  scene, and the draft renders the verse with no equivalent for the pair.
- **Result: STILL HELD (BLOCKED stands).** **Witness still missing:**
  Leslau CDG s.v. ሐተ, or a printed-Dillmann / second-witness reading of
  2M 6:14.

---

# The accumulated queue

For these, "tried before" is uniform unless noted: the six Dillmann passes
(2026-12-14) left them as pass residue ("no attestation survived the
passes"), and no dedicated dossier attempt is on record. Each attempt below
is the first dedicated one.

## 12. ወጠልማ — 1M 6:3 (book 93, vid 34286)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** CSV search for ጠልም/ጠልማ/ዐጠልማ in headwords,
  variants and body tokens — zero everywhere. Context: a materials list —
  "ብሩህ በጳዝዮን ወበመረግድ ወጠልማ ወወራውረ" (topaz, emerald, ወጠልማ, …) —
  so a gem/precious-material sense is contextually likely, but no
  candidate lexeme exists in-house to attach it to.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ጠልመ, or a parallel
  jewel-list witness (Ex 28 / Rev 21 tradition) with this spelling.

## 13. ያተ — 1M 21:12 (book 93, vid 34591)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** variant search (አተ, ያቲ, ያተት) — no headword;
  body hits for ያተ are all substrings of other words. Context: a chain of
  genitives — rain of his vines, fruit of his plants, dew of his herdsmen,
  "ወበፍሬ ያተ ገነታቲሁ" ("and by the fruit of the ያተ of his gardens") —
  a plant/crop noun is wanted; none is attested.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ያተ/አተ, or a second
  witness of 1M 21:12.

## 14. ይረ — 1M 36:34 (book 93, vid 34859)

- **Live state:** 1 tok, gloss NULL, unresolved; clause-mate of ስዕዎ (§9).
- **This attempt (a)+(c):** one-edit targets under the fold are numerous
  (ሖረ, ኄረ, ዖረ, ይቤ, ይፈ…) and none fits "ወሶበ ያስተፈሥሆሙ ይረ ስዕዎ
  ለእግዚአብሔር"; no headword ይረ exists; body hits are substrings. With
  ስዕዎ also unattested, the clause has no anchor at either end.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ይረ (or its stem), or a
  second witness of 1M 36:34 — the same witness as §9; the pair stands or
  falls together.

## 15. ይከ — 2M 9:8 (book 94, vid 35042)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** CSV: ይከ occurs only inside other headwords
  (ሀይከል family); one-edit neighbours (ሆከ n64/65 "agitare", ሔከ "mandere")
  fit nothing. Context: "መዓቶ ወሀከ ወተሀከ ይከ አምልኮቶ እግዚአብሔር" — ወሀከ
  "to provoke" and ወተሀከ "and was tumultuous" are both settled, and the
  draft renders the whole as "aroused His anger and neglected to worship
  the Lord", with no separable equivalent for ይከ; a fragment of
  ይከውን/ይከውንነ cannot be verified from the single witness.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ይከ, or a second witness
  of 2M 9:8.

## 16. ይዝቲ — 1M 8:21 (book 93, vid 34374)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a):** the one-edit neighbour ይእቲ (n7766, "ea, illa",
  settled in the layer, 16 corpus tokens) examined and rejected as the
  target: ዝ/እ is not an attested alternation in this text, ይእቲ is
  feminine, and the verse already carries the feminine demonstrative ዛቲ
  in the same breath ("ይዝቲ ዛቲ ሐደሶ ዓለም"). No headword ይዝቲ/ዝቲ.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ይዝቲ, or a second
  witness of 1M 8:21.

## 17. ዘታስት — 2M 14:17 (book 94, vid 35165)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (b)+(c):** n2492 አስሐተ II,1 read in full — "in errorem
  inducere, seducere, decipere", imperfect ያስሕት, 2ms ታስሕት. Our form is
  that 2ms cell with the ሕ elided (ታስሕት → ታስት), the same elision shape
  as the ruled ኢነምር precedent (loss of a weak consonant inside a worn
  form). Same-verse doublet: the next clause carries the simplex
  ወትስሐት ለሊከ ("and you err yourself", ስሐተ I,1) — the causative/
  simplex pair stands side by side, exactly as the draft renders it:
  "let it not seem to you that you only mislead others (ዘታስት ባዕደ)…
  you err in your error".
- **Result: candidate "that you mislead, lead astray" — MEDIUM (top).**
  Basis: unique elision target (ታስሕት of አስሐተ n2492), same-verse
  simplex doublet, draft confirmation. Not HIGH: the elided spelling
  itself is unattested.

## 18. ፍራ — 1M 15:18 (book 93, vid 34529)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** one-edit targets are formally several (ሐራ,
  ግራ, ፍኖ, ፍዳ, ፍሬ), but sense and syntax select one: the clause is an
  እለ-triple of agricultural damage — "እለ የዓርሩ ፍራ ገራዊሆሙ ወእለ
  ያማስኑ ዓፀደ ወይኖሙ" ("who … the ፍራ of their fields, and who destroy
  the vineyard of their wine") — where ፍራ stands in the construct slot
  of ፍሬ (n?, "fructus, terrae fructus, fruges"; 21 corpus tokens,
  settled). ፍሬ's own entry lists worn variant spellings of the word
  (ፍረያት in Abb. LV, rom. variants), so a worn construct spelling is in
  family character.
- **Result: candidate "fruit (of)" — MEDIUM.** Basis: one-edit variant of
  a settled lexeme, uniquely selected by the parallel construction. Not
  HIGH: the one-edit set is not formally unique, and ፍራ itself is
  unattested. (Its pair ገራዊሆሙ is §20.)

## 19. ፈየአምሩ — 1M 15:18 (book 93, vid 34529)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** body-token search for ፈየ — all 15 hits are
  substrings (ተወፈየ, ለፈየ discussions); no lexeme ፈየ, and no parse
  ፈ + የአምሩ is licensed (አምሩ "they said" / የአምሩ "they know" are both
  settled forms, but a ፈ- onset is attested nowhere in the layer). The
  እለ-triple context (§18) wants a verb of knowing/saying; which one
  cannot be determined.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ፈየአምሩ/ፈየ, or a
  second witness of 1M 15:18.

## 20. ገራዊሆሙ — 1M 15:18 (book 93, vid 34529)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (b):** n8363 ገራህት read in full — "ager vel campus
  arabilis, terra arva, arvum, rus", with the plural **ገራውህ** expressly
  presented (Gen 26:14; Ps 106:37; Joel 1:10, etc.) and a Voc. Ae. line
  (ገራህት፡ ጉርን፡ ብ፡ እርሻ). Our form is that plural stem in a -ዊ- spelling
  + the 3mpl suffix -ሆሙ, in the possessive slot parallel to ዓፀደ ወይኖሙ
  ("the vineyard of their wine") in the same breath.
- **Result: candidate "their fields" — MEDIUM.** Basis: the plural stem
  is lexicon-presented (n8363) and the suffix composition is regular;
  the -ዊ- for -ውህ- spelling of the plural is not itself attested, which
  caps the grade. (Pair of §18: "the fruit of their fields".)

## 21. ገልቡ — 1M 8:28 (book 93, vid 34381)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(b):** ገለበ n8238 read — I,1 "piscari, to fish" (one
  Kid. citation); a noun ገልብ from it is nowhere presented, and "ወያለብሶ
  ሥጋ ማዕስ ገልቡ" ("he clothes the flesh … ገልቡ") wants a covering/skin
  noun, not fishing. The one-edit neighbour ገልዕ n8256 ("cortex, cru[s]ta"
  — skin/bark) fits the slot semantically but ቡ/ዕ is not an attested
  alternation and the target is not unique.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ገልቡ/ገለበ, or a
  second witness of 1M 8:28.

## 22. ዘያዐርሁ — 3M 9:7 (book 95, vid 35455)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** variant search (ዘያአርሁ, ዐረረ, አዐረ) — ዐረረ
  n6986 is a bare "rad. inus." note with no forms; no headword or body
  attestation for the form. Draft at 3M 9:7 renders the simile "or whether
  it is like stars that shine in the deep" — ዘያዐርሁ presumably carries
  "that shine", but presumably is all it is: no stem in-house yields it.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ዐረረ/ዘያዐርሁ, or a
  second witness of 3M 9:7.

## 23. ዘይትመ — 2M 21:16 (book 94, vid 35292)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a):** CSV body hits for ዘይትመ are substrings inside
  ተመ- stems (ተመላለሰ, ተመንገነ, ተመይጠ…); ትመ headwords are only ተለትመ /
  ተኀትመ family ("contundi", "claudi"), none fitting "እመቦ ሌዋዊ ዘይትመ
  ሐፀን ወየዓቅብ ግብረ ደብተራ" (a Levite who cherishes/nurses and keeps
  the Tent's work). The draft paraphrases the whole conditional without a
  separable equivalent.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ዘይትመ/ትመ, or a second
  witness of 2M 21:16.

## 24. ውገፍትዖን — 1M 12:31 (book 93, vid 34448)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a):** body-token search for ገፍት — zero; ገፈ headwords
  (ሐገፈ, ረገፈ, ነገፈ, አንገፈ…) are other roots and none yields a noun
  ገፍት; the -ዖን ending has no parse in this layer (a plural/collective
  -ዖን is not among the layer's settled suffixes). Verse: "ተሐየዮሙ
  እግዚአብሔር ውገፍትዖን ለአህጉሪሆሙ" — God despised the ውገፍትዖን of their
  cities; even the word class is unverifiable.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ውገፍትዖን/ገፈተ, or a
  second witness of 1M 12:31.

## 25. ወአነፂ — 2M 3:5 (book 94, vid 34900)

- **Live state:** 1 tok, gloss NULL, unresolved. (Its verse-mate
  ተሐየይክዋ is settled — §36.)
- **This attempt (a)+(c):** variant search — ነፀረ n5303 ("dirumpere,
  abrumpere") and ነጸረ are the only ነፀ/ነጸ headwords; a 1sg form አነፂ
  of either is nowhere presented, and "I tore" fits nothing in the
  verse. The draft renders ወአነፂ ተሐየይክዋ together as "I neglected",
  i.e. it loads the whole sense onto the settled ተሐየይክዋ and gives
  ወአነፂ no separable equivalent — consistent with a worn auxiliary or a
  corruption, neither verifiable.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ወአነፂ/አነፀ, or a
  second witness of 2M 3:5.

## 26. ወዊኖ — 2M 14:16 (book 94, vid 35164)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** no headword ዊን/ዊኖ anywhere in the CSV; the
  one-edit corpus neighbour ወይኖም ("their vine", settled) suggests a
  ወይን-family spelling (ወ + ይኖ/ዊኖ), but the resurrection context —
  "ወሥጋከኒ ተአቲቶ ወዊኖ ምስብዒተ በከመ ሥጋሁ ለአቡነ አዳም" — gives wine/vine
  no work to do, and the draft ("After your flesh has lived separate
  from your soul, the Lord's dew of charity shall arouse you, being
  seven-fold…") renders ምስብዒተ "seven-fold" and leaves ወዊኖ without an
  equivalent.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ወዊኖ/ዊነ, or a second
  witness of 2M 14:16.

## 27. ወየሐዑ — 1M 19:15 (book 93, vid 34573)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a):** no headword ሐዐ/ሓዐ; the one-edit glossed neighbour
  ወየሐዩ ("and he makes alive", causative of ሐየወ) examined and rejected
  for this slot: the subject is plural (ውሉዶሙ, "their children") and the
  object is ስብሐት ("praise") — "they make-alive praise to their Creator"
  does not construe, and a 3mpl causative would not be spelled ወየሐዑ.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ወየሐዑ/ሐዐ, or a second
  witness of 1M 19:15.

## 28. አዓትት — 1M 29:11 (book 93, vid 34755)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(b):** variant search under the fold found the stem
  the passes missed — **n5667 አተተ I,1**, subj. ይእትት, "amoveri, removeri,
  auferri, tolli — to be removed, taken away", whose own citation is
  1 Cor 5:2 "ከመ ይእትት **እምኔክሙ**" (ἵνα ἀρθῇ ἐκ μέσου ὑμῶν). Our verse is
  God's speech with the same collocation and a 1sg frame on both sides:
  "ወአነሂ አዓትት መዓትየ **እምኔክሙ** ወእትመየጠክሙ በሣሕል ወበምሕረት" — "and I,
  I will remove my anger **from you**, and I will return to you in
  compassion and mercy" (the parallel verb እትመየጠክሙ is unambiguous
  1sg). አዓትት reads as the 1sg imperfect of the አተተ family in its
  causative use, spelled with ዓ for አ.
- **Result: candidate "I will remove, take away" — MEDIUM.** Basis:
  stem attested (n5667) with the verse's exact እምኔክሙ collocation in
  the entry's own citation; person and sense fixed by the verse's 1sg
  frame. Not HIGH: the form አዓትት itself is unattested, and the
  causative stem-II presentation for አተተ is not in the CSV.

## 29. ኢለምኒ — 1M 9:2 (book 93, vid 34392)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** ኤል- headwords are all foreign names/loans
  (ኤልሳ, ኤልዮ, ኤልያስ…); no ኢለም/ኤለም place entry exists in the CSV, and
  the biblical Elim (ኢሊም) is not among them. Context is a place list —
  "ወአድባረ ገልዓድኒ ወቈላተ ኢለምኒ" ("the mountains of Gilead and the
  valleys of ኢለምኒ") — so a proper name is likely, but under Kit's name
  ruling a transliteration still needs the name to be identified, and no
  in-house source identifies it (the -ኒ may be enclitic, which would
  leave ኢለም, equally unattested).
- **Result: STILL HELD.** Missing: a place-name attestation (Leslau CDG
  s.v. ኢለም, a gazetteer, or a second witness of 1M 9:2).

## 30. እሲዝዝ — 1M 25:5 (book 93, vid 34655)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (c):** the doublet method — this form and እኢዝዝ (§31)
  are each other's only corpus neighbours, and they stand in strictly
  parallel boasts by ከይሲ (Satan) in adjacent verses: እሲዝዝ በመትሕተ
  ምድር ("…under the earth", 25:5) against God's own claim in 25:4, and
  እኢዝዝ በመልዕልተ መላእክት ("…over the angels", 25:7). The slot in both
  is a 1sg verb of ruling. The layer has since settled the family's 3ms
  cell: ይኤዝዝ "he commands" (አእዘዘ, ትእዛዝ family; CSV body attestations
  of እኤዝዝ "I command" at Jes 5:6, Job 37:5, F.N. 24,7 — n5841 አዘዘ and
  n1106 ምልክና bodies). እሲዝዝ is that 1sg cell (እኤዝዝ) in a worn
  spelling (ሲ for ኤ).
- **Result: candidate "I command, I rule" — MEDIUM.** Basis: settled
  paradigm mate (ይኤዝዝ) + the parallel-doublet slot + body-attested
  1sg shape እኤዝዝ. Not HIGH: the ሲ-spelling itself is unattested.

## 31. እኢዝዝ — 1M 25:7 (book 93, vid 34657)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (c):** same doublet attempt as §30, from the other side:
  እኢዝዝ is the nearer spelling to the body-attested 1sg እኤዝዝ (ኢ for ኤ,
  a vowel-order alternation), in the same boast frame ("ወአነ እኢዝዝ
  በመልዕልተ መላእክት ወሊቃናት" — "and I … over the angels and the rulers;
  every name that is named is mine").
- **Result: candidate "I command, I rule" — MEDIUM.** Basis as §30;
  the pair should be ruled together, as the አልባሲ pair was.

## 32. ወሊቱኒ — 2M 20:9 (book 94, vid 35271)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (c):** the corpus doublet ወሊተኒ (3M 1:23) read in
  place — it is itself unglossed and equally opaque ("ወሊተኒ ኢየኃዝነኒ
  ተኃጕሎቶሙ…"), so the doublet confirms the spelling family but yields
  no sense. Draft at 2M 20:9 ("He is alone among demons and there is no
  one who knows him") loads its sense onto አልቦ ዘየአምር / ባሕቲቱ and
  gives ወሊቱኒ no separable equivalent. ሊት headwords are the ሌሊት
  "night" family only; no ሊቱ lexeme exists.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ወሊቱኒ/ሊተ, or a
  second witness of 2M 20:9 (or of 3M 1:23 for the doublet).

## 33. ወይትረ — 2M 14:33 (book 94, vid 35181)

- **Live state:** 1 tok, gloss NULL, route segmentation (target ትረ,
  itself unglossed).
- **This attempt (b)+(c):** the ተረፈ family read — n4270 አትረፈ II,1
  "reliquum facere, relinquere… superstitem relinquere" — a verb
  ወይትረ(ፈ) "and there shall remain / be left" is constructible, but
  the elision of final ፈ is unattested and the draft renders the whole
  colon ("the places where souls live shall be opened") without a
  separable equivalent for ወይትረ or for its neighbour ኃው (§34), so
  the colon's verb cannot be fixed from in-house sources.
- **Result: STILL HELD.** Missing: Leslau CDG s.v. ትረ/ተረፈ, or a second
  witness of 2M 14:33 — the same witness as §34.

## 34. ኃው — 2M 14:33 (book 94, vid 35181)

- **Live state:** 1 tok, gloss NULL, unresolved; stem-residue dossier
  §4 #162 BLOCKED ("lexeme unidentified… syntactically opaque").
- **This attempt (a):** CSV body-token search for ኃው — all 9 hits are
  inside **አኃው** "brothers" (n159, n1955, n3459, n5692) or other words;
  no standalone ኃው lexeme exists in headwords, variants or bodies. The
  አኃው reading itself ("brothers") fits nothing in "ወይትረ ኃው አብያተ
  መዛግብተ ነፍሳት" (resurrection of bodies and souls), and §263's settled
  plural is spelled አኃው, not ኃው.
- **Result: STILL HELD (BLOCKED stands).** Missing: Leslau CDG s.v. ኃው,
  or a second witness of 2M 14:33 — the same witness as §33.

## 35. ወይከም — 1M 5:28 (book 93, vid 34270)

- **Live state:** 1 tok, gloss NULL, unresolved.
- **This attempt (a)+(c):** one-edit glossed neighbours: ወይከው "and he
  will be" (settled; ከወነ variant stem of ኮነ n6290). Verse is a
  blessing in parallel subjunctives: "ወይከም ለከ ላዕለ ኵሉ ፀርከ ወያንብርከ
  ዲበ ኵሉ መንበርከ" — "and may he be for you above all your enemies, and
  may he set you upon all your thrones" — where the second verb
  ወያንብርከ is an unambiguous jussive/subjunctive, fixing the slot as
  the same mood of ኮነ/ከወነ. The final -ም against -ው (ወይከው) or -ን
  (ይከን) is the only obstacle, and final-letter wear is in this text's
  character.
- **Result: candidate "and may he be" — MEDIUM.** Basis: subjunctive
  slot fixed by the parallel verb + one-edit distance from a settled
  form of the same stem. Not HIGH (and not MEDIUM top): two competing
  one-edit restorations (ይከው, ይከን) exist, so the target is not unique.

## 36. ተሐየይክዋ — 2M 3:5 (book 94, vid 34900) — SETTLED, SKIPPED

- **Live state:** gloss **"to despise"**, route fold_dillmann — settled
  in the low-hanging sweep 2026-12-15 at HIGH (folded spelling ተሀየይክዋ
  resolves in Dillmann; cf. the settled paradigm mate ተሐየይክዎሙ, whose
  full entry text — ተሀየየ III,2 "vilipendere, parvi facere, negligere"
  — is in the layer). Per the brief, a form that has settled since the
  queue was drawn is reported and skipped; no new attempt was made. Its
  verse-mate ወአነፂ remains held (§25).

---

## Tally

- **Forms triaged:** 36 (11 named + 25 accumulated queue).
- **Settled since the queue, skipped:** 1 (ተሐየይክዋ).
- **Yielded a candidate:** 10 —
  - HIGH: 1 — ዓረፍት "wall" (§4).
  - MEDIUM (top): 3 — ዱኒ "…pursued me" (§2), ወኃጥአ "and he lacked"
    (§3), ዘታስት "that you mislead" (§17).
  - MEDIUM: 6 — ፍራ "fruit (of)" (§18), ገራዊሆሙ "their fields" (§20),
    አዓትት "I will remove" (§28), እሲዝዝ "I command, I rule" (§30),
    እኢዝዝ "I command, I rule" (§31), ወይከም "and may he be" (§35).
- **Still held:** 25 — አመክሮ, ወረርሁ, ድሞፀ (ruled MEDIUM; second witness
  still missing), ለታልየ, ሙኮኑ, ስዕዎ, ዋሲ, ሐተ, ወጠልማ, ያተ, ይረ, ይከ,
  ይዝቲ, ፈየአምሩ, ገልቡ, ዘያዐርሁ, ዘይትመ, ውገፍትዖን, ወአነፂ, ወዊኖ, ወየሐዑ,
  ኢለምኒ, ወሊቱኒ, ወይትረ, ኃው.
- **Dominant missing witness, unchanged:** Leslau CDG (Spokane Public
  Library request pending) — named for 17 of the 25 held forms; a second
  manuscript witness of the relevant verse is the alternative for most
  of the rest. The one named gap that this round closed — the Ge'ez
  Psalter wording at Ps 26:3 — resolved ዱኒ to a MEDIUM (top) candidate
  and confirmed አመክሮ's hold on evidence rather than on absence.
