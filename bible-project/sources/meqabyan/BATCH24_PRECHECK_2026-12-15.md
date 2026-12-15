# Batch 24 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 23, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 24 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 85 (batch 23, indices
80–84 — ሙጸሮሙ, ማሕተወ, ማርያኒሆሙ, ማኀድር, ማዕሊተ — has been ruled and
applied), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). No settled form and no standing hold intervenes:
the walk lands directly on indices 85–89 — ማዕደተ, ሜዶና, ምሉሐን, ምልዓተ,
ምሬተ — all one-token forms, all currently null-gloss in the layer, all route
`unresolved` with recorded target NULL. (The next form, index 90's ምሬት, is
likewise null-gloss and records item 5 as its target; it is not needed for
this batch and its chain cannot fire while item 5 is unglossed. Index 91's
ምርዓተ is already glossed, route `fold_canon`.) The standing holds ለሌሎሙ,
ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch of the list
and were not passed. Live glossed totals verified before the walk: **4,073
forms / 12,981 tokens** (null-gloss residue 5,203 forms / 9,313 tokens of
9,276 forms / 22,294 tokens in all; `PRAGMA foreign_key_check` 176,042 rows,
the standing baseline).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. None carries a recorded target, so no
recorded-target chain can fire for any of them. Items 1, 4 and 5 are
construct-shaped before the following word, but none is recorded as a
construct in the layer (all route `unresolved`, target NULL), so the
uncited-construct class does not fire — item 1's stem ማዕዶት is glossed only
by its headword dump, item 4's stem's layer forms wear dumps or nothing, and
item 5 is itself the recorded *target* of index 90's ምሬት, not a chain
source. Item 2 is split-word-shaped (below), but the rejoined form
ሜዶናውያን has no row in the layer at all, so the artifact class — which
cascades off a *glossed* rejoin — cannot fire; the pair comes to Kit with
the item. All five stay case-by-case for ruling, at the grades stated.
There is no hold in this batch.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords — with the standing caution
that a word may be filed under a sister spelling, as ርሕቀ is filed with ሕ
for this witness's ኅ, n2036); the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta
maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness transcriptions, no
apparatus; the TEI spellings of all five items agree with the grid); the
local study copy of `canon_forms.json` (`~/workspace/meqabyan-gloss-work/`,
82 canon files, 518,791 tokens) — reachable this pass, so canon attestation
counts are cited and were re-read from that file. The Wikisource community
draft translations (CC BY-SA 4.0, via Amharic) are cited only as sense
corroboration where they render the verse at all — they are a draft, not an
authority; the 1 Meqabyan draft covers only Ge'ez chs 1–7, so item 2
(1M 36:3) has no draft rendering, and the 3 Meqabyan draft renders both of
this batch's 3M verses (items 4 and 5).

A note on the batch's shape: all five are a certain lexeme standing one
letter — or, in item 2, one word-division — from its attested shape, with
the verse itself supplying the selecting evidence; all five therefore sit
at MEDIUM, top of the band, and the batch has no HIGH and no hold. Item 3
carries the batch's one genuine fork (a formally identical plural of a
different lexeme), stated in its dossier; the verse's noun excludes it.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Five flags, 31 tokens in all, spread over four of the five items' verses.
Every row below was re-read from the live DB in this pass; all carry
non-null glosses, so any correction Kit orders **replaces** an existing
gloss and changes no totals. Repair is a ruling-batch matter, not part of
this pre-check. Four are the recurring citation-word class (the form merely
*occurs inside* the entry whose text it wears — each row's own evidence
says so); flag 4 is the headword-collision shape (a verb form matched to
the common noun its first letters spell). The largest, ወበከመ at 27 tokens,
is a common connective of these books wearing a "cry out" entry.

1. **ወበከመ (27 tokens, incl. 1M 7:8, item 1's verse) — "and as / and
   when" wearing a "call, cry out" entry.** Its live gloss (route
   `dillmann_body`, entry n9470) is the text of **ጸውዐ** "vocare…"
   (Jes. 44,7; Job 1,…); the row's evidence states the form occurs in
   Dillmann entry n9470 only — it stands inside that entry's citations.
   The form is ወ + በ + **ከመ**, the books' standard subordinating
   connective: "ወበከመ ኢትበል — and [do not] say, as you say…" (1M 7:8;
   cf. 7:4, 7:5, 6:11, 8:34 twice, 11:1, 12:2…). Counter-gloss available:
   "and as / and when" (ከመ, n6045, glossed in its own row).
2. **ወአግበር (1 token: 1M 7:8, item 1's verse) — "and I will do"
   wearing a "fetter" entry.** Its live gloss (route `segmentation`,
   recorded target ግበር, entry n964) is the text of **ሐግል** "subst.
   (arab. compes) vinculum (numella)" — the stem ግበር occurs inside that
   entry's citation ("ግበር፡ ለከ፡ ጋጋ፡ ወሐግለ፡ ወደዮ፡ ውስተ፡ ክሣድከ —
   fetters and a chain… Jer."). The form is ወ + አግበር, the 1cs
   subjunctive of **ገብረ** (n8420: "Subj. ይግበር — actuosum esse,
   laborare, operari, facere"): "ከመ አርአይ ወእሰማዕ ቃሎ ወአግበር ትእዛዞ
   ለእግዚአብሔር — that I may show, and hear his voice, and do the
   commandments of the LORD". No fetter is in the clause. Counter-gloss
   available: "and I will do" (n8420).
3. **ወይፈርህ (1 token: 1M 4:27, item 3's verse) — "and he feared"
   wearing a "fix the eyes" entry.** Its live gloss (route
   `dillmann_body`, entry n6645) is the text of **አውተረ** "II,1
   intendere, attendere, oculos" (Am. 9,4; Prov. 9,18); the row's
   evidence states the form occurs in Dillmann entry n6645 only. The form
   is ወ + ይፈርህ, the imperfect of **ፈርሀ** "timere, metuere" (n9884 —
   the lexeme batch 23's flag 13 restored on ፈርሃ), and it closes the
   verse's chain of terror verbs: "ይደነግፅ ወይደመም ወያነክር ወይፈርህ —
   he was terrified and astonished and wondered and feared".
   Counter-gloss available: "and he feared" (n9884).
4. **ወርኅከ (1 token: 3M 6:11, item 4's verse) — "and departed"
   wearing the "month" entry.** Its live gloss (route `canon_stem`,
   recorded target ወርኅ, entry n6536) is the text of **ወርኅ** "subst., m.
   et fem., Pl. አውራኅ" — the month. The form is ወ + ርኅከ, of **ርሕቀ**
   "procul abesse, remotum esse, distare" (n2036, filed with ሕ; Subj.
   ይርሐቅ), with the root's final ቀ written ከ: "ወርኅከ እምእግዚአብሔር
   ሕይወቱ — and his life departed from the LORD", the departure the
   next verse's paraphrase of Deut. 32:15 (3M 6:10, "ወኀደጎ እግዚአብሔር
   ፈጣሪሁ — and he forsook the LORD his creator") sets up.
   Counter-gloss available: "and departed / went far (from)" (n2036).
5. **ወእሳተ (1 token: 3M 4:10, item 5's verse) — "and fire" wearing a
   "stir oneself" entry.** Its live gloss (route `dillmann_body`, entry
   n2478) is the text of **አንሳሕስሐ** "V intransit. se movere vel
   commovere, moveri"; the row's evidence states the form occurs in
   Dillmann entry n2478 only. The form is ወ + እሳተ, the construct of
   **እሳት** "ignis" (n5566), standing in the creation verse's element
   list between ማየ "water" and ወነፋሰ "and wind": "ወቲስሐ ማየ ወእሳተ
   ወነፋሰ — and he mixed water and fire and wind". Counter-gloss
   available: "and fire" (n5566).

Adjacency notes (unglossed verse-mates, split pairs, and near forms, not
flags): ውያን (1M 36:3, item 2's verse — the tail fragment of item 2's
split, null-gloss, sole occurrence in the corpus; see item 2); ወፈ and
ጠሮ (3M 4:10, item 5's verse — a split-word pair, both null-gloss: ወፈ
route `dillmann_body_ambiguous` with no gloss taken, ጠሮ route
`unresolved`; the rejoin ወፈጠሮ "and he created (him)" is the ፈጠረ
family — cf. batch 19's corrected ፈጠሮሙ, n10098 — an artifact pair
awaiting its own ruling, noted here as batch 23 noted ትእም); አስይፍ and
ቲሆሙ (1M 4:27, item 3's verse — item 3's noun phrase "their swords",
itself written as two tokens, both null-gloss; አስይፍ is the plural of
ሰይፍ, 25× canon); ወቲስሐ and እምድር (3M 4:10, null-gloss; እምድር 8 tokens
in all); ሕይወቱ, ዓቅም (twice), ዘገዳም, ወሰትይ and ወዝሙት (3M 6:11,
null-gloss); ቃለ, ቃሎ and ትእዛዞ (1M 7:8, null-gloss); ቀዳሜ (1M 36:3,
null-gloss). Verse-mates checked and **not** flagged: ሐራውያን (3M 6:11)
wears its own headword entry n659 (ሐራውያ, whose plural the entry itself
presents as ሐራውያን in Cod. Tubing.); ይቤ (1M 36:3) wears its own pointer
entry n7755 ("dixit, vid. sub ብህለ") — the form's own entry, not a
citation-word match; ኢትትመክሁ (1M 36:3) folds to ኢትትመክሑ, its own root's
entry n1430 ("gloriari"); ወይደመም (1M 4:27) is a Kit ruling
(`kit_ruling_segmentation`, "obstupuit"); ሃለሌ (3M 6:11) is Kit-ruled "a
stallion" (batch 12) and stands.

---

## 1. ማዕደተ — 1M 7:8 (1 token)

### Occurrence

**1M 7:8** — ወሰማዕ ቃለ ዘአቀውም ለከ ከመ ትሰማዕ ቃሎ ወትገብር ትእዛዞ
ወበከመ ኢትበል ሀሎ ማዕደተ ፈለግ መኑ ያመጽ ሊተ ከመ አርአይ ወእሰማዕ ቃሎ
ወአግበር ትእዛዞ ለእግዚአብሔር — "And he heard the voice of the one I
appoint for you, that you may hear his voice and do his commandments;
and do not say, as you say (flag 1): 'Is [it] at ማዕደተ of the river?
Who will bring [it] to me, that I may show, and hear his voice and do
(flag 2) the commandments of the LORD?'" The chapter is a
Deuteronomy-style exhortation (7:7 names Moses and the children of
Israel; 7:5–6, fear the LORD and judge in righteousness). Our verse is
the chapter's Deut. 30:13 movement and the next verse is Deut. 30:12
verbatim in substance: "ወእመ ትቤ ካዕበ መኑ የዓርግ ሊተ ውስተ ሰማይ ወያወርዳ
ሊተ ለይእቲ ቃል — and if you say again, Who will ascend into heaven for
me and bring this word down to me…" (1M 7:9). ማዕደተ stands in construct
shape before ፈለግ "river, stream" (n9841, glossed in its own row). The
Wikisource draft at 1M 7:8 renders the forbidden saying: "It is beyond
the sea or beyond the deep or **beyond the river**; who will bring it to
me so that I might see it and might hear His word and might do His
command?" — the draft reads our phrase as the across-the-river saying,
corroborating the sense below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ማዕሌተ, ማዕደ, ማዕደይ, ማዕዶተ,
ማዕገተ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 7:8.

### Evidence

Dillmann n7334: headword **ማዕዶት**, "(rarissime ማዕዶ፡) subst., m. et
fem., Pl. መዓድው፡ 1) **regio ulterior trans flumen vel mare vel montem
vel aliam regionem sita, ripa opposita**, nec non in genere ripa,
litus: **ማዕዶተ፡ ዮርዳኖስ** Jes. 8,23; Num. 21,13; Num. 32,19; Jos.
18,7; 2 Esr. 4,17; 1 Reg. 31,7; Matth. 4,15; Matth. 4,25; Luc. 8,22;
ነገሥት፡ እለ፡ ማዕዶተ፡ ባሕር፡ Jer. 32,8; … በጺሖ፡ ማዕዶተ፡ εἰς τὸ πέραν Matth.
8,28" — the entry presents the construct ማዕዶተ itself, before ዮርዳኖስ
"of the Jordan" and ባሕር "of the sea", the two phrases our verse's
ፈለግ-phrase is built from. Canon: ማዕዶተ 89×, ማዕዶት 9×. The verb of
the same root, ዐደወ "transire, transgredi, (se) trajicere, c. Acc.
fluminis, maris" (n7326), governs this noun in the entry's own
citations: "c. ማዕዶተ፡ Gen. 32,23 (the Jabbok crossing); ዐደወ፡
ማዕዶተ፡ Marc. 5,21". And the verse's frame is Deut. 30:13 — "nor is it
beyond the sea, that you should say, Who will go over the sea for us
and bring it to us" — with ፈለግ written for ባሕር and the heaven-saying
of Deut. 30:12 following in 7:9. Our form differs from the presented
construct in one vowel order, ደ for ዶ (ማዕደተ for ማዕዶተ), this
witness's commonest wobble. The bulk run's rivals do not construe:
ማዕሌተ is batch 23's lexeme "rebellion of" (n6934) — "is there a
rebellion of the river?" is not a saying this chapter forbids; ማዕገተ
(n7365, "circumscriptio… insidiae") — "an ambush of the river" —
shares no root with the crossing frame and leaves the Deut. 30
parallel idle; ማዕደ and ማዕደይ have no lexicon entry as nouns of this
root (no ማዕደወ noun exists in Dillmann; canon ማዕደወ 0×, ማዕደተ 0×).

### Analysis

*Attested:* the lexeme and its far-shore senses (n7334, headword); its
construct ማዕዶተ presented in the entry's citations before a river
name and before "sea"; the construct 89× canon; the verb's government
of the noun at Gen. 32:23 and Marc. 5:21 (n7326); the draft's "beyond
the river" for this token. *Inferred:* our form is that construct with
ደ written for ዶ. *Unknown:* any attestation of the ማዕደተ spelling
itself.

**Recommendation: "the far shore / opposite bank of" — MEDIUM, top of
the band.** Lexeme, construct shape, the Deut. 30:13 frame (with 30:12
in the next verse) and the draft all select the reading out of the
formally non-unique target set; what keeps it below HIGH is that the
spelling as written is attested nowhere and stands one vowel order from
the presented construct — the ማዕሊተ shape (batch 23, item 5). A ruling
accepts the ደ spelling as written.

---

## 2. ሜዶና — 1M 36:3 (1 token)

### Occurrence

**1M 36:3** — ወአመ ቀዳሜ በዓቶሙ ለእስራኤል ውስተ ምድረ ግብፅ በመንግሥተ
ሜዶና ውያን ወሞዓባውያን ይቤ ኢትትመክሁ እስመ ኢይደሉ ትዕይርተ እግዚአብሔር
ላዕሌክሙ ከመ ትትዓየርዎ — "And when Israel first entered the land of
Egypt, in the kingdom of ሜዶና ውያን and the Moabites, he said: Do not
boast, for the reproach of the LORD is not fitting over you, that you
should be reproached." The chapter is an address to the nations in
turn: 36:1 opens "ኢትትመካሁ መቄዶናውያን ወኢታዕበዩ ክሣደክሙ አማሌቃውያን — Do
not boast, you Macedonians, and do not lift up your necks, you
Amalekites", and 36:4 turns to "ወልደ ዓመት ይስማኤላዊ — son of Hagar the
Ishmaelite". ሜዶና stands in the nation list between በመንግሥተ "in the
kingdom of" and ወሞዓባውያን "and the Moabites", with ውያን (null-gloss,
its sole occurrence in the corpus) immediately after it. The 1
Meqabyan Wikisource draft covers only Ge'ez chs 1–7, so no draft
rendering of this verse exists.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሜዶት, ሜዶናዊ, ሜዶን, ሲዶና,
ኤዶና, ወዶና"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 36:3.

### Evidence

Dillmann n10319: headword **ሜዶን**, "Medi, Media (etiam Midian, Lud.
ex Sx. Nah. 19 Enc.)"; n10320: ሜዶናዊ "Medus, Medicus". Canon: ሜዶን 8×;
ሜዶና 0×, ሜዶናውያን 0×, ዮናውያን 0×, ውያን 0×. In this corpus the
gentilic plural in -አውያን is a live, whole-written shape: መቄዶናውያን
"Macedonians" stands whole at 1M 36:1, two verses earlier, and
ወሞዓባውያን "and the Moabites" stands whole in this very verse,
immediately after our pair. Against that background the two adjacent
hapax fragments ሜዶና + ውያን read as that plural split in the witness's
own word division — ሜዶናውያን "the Medes" — the same division slip this
witness commits at 3M 1:13 (ትእም + ርተ, batch 23) and at 3M 4:10 in
this batch's item 5 verse (ወፈ + ጠሮ, adjacency note above). The
alternative segmentation — ውያን as a second nation, "the Greeks" —
would require ዮናውያን written without its ዮና, a deletion no mechanism
on record performs, and ዮናውያን itself occurs nowhere in canon or
corpus. A third possibility, ሜዶና as a standalone collective "the
Medes" in its own right with ውያን unexplained, leaves the tail
fragment with no account at all. The bulk run's other targets fail on
sense: ሲዶና would be Sidon (a city, in a list of peoples under a
kingdom), ሜዶት and ወዶና have no gentilic use, and ሜዶናዊ is the
singular adjective "a Mede". Under either surviving mechanism — the
split, or a collective ሜዶና — the English is the same: the Medes.

### Analysis

*Attested:* the lexeme ሜዶን "the Medes, Media" (n10319, headword; 8×
canon); the -አውያን gentilic plural written whole in this corpus
(መቄዶናውያን 1M 36:1; ወሞዓባውያን in this verse); this witness's
split-word habit (3M 1:13; 3M 4:10). *Inferred:* our form is the head
fragment of the split gentilic ሜዶናውያን — or, failing that, a
collective of the same lexeme. *Unknown:* any attestation of ሜዶና as a
standalone form, of ውያን as a word, or of ሜዶናውያን whole, in canon or
corpus.

**Recommendation: "the Medes" — MEDIUM, top of the band,
artifact-shaped.** The sense is fixed by the lexeme and the nation
list under either mechanism, and the gloss is the same either way (the
batch-23 item-1 shape); what keeps it below the HIGH identification of
batch 22's በዓመፃ is that the rejoin stands whole nowhere — not in this
corpus, not in canon — so the split rests on adjacency, list syntax
and the witness's division habit, not on a whole attestation. A ruling
on the pair gives both fragments the artifact text (as batch 22 gave
በዓ alongside መፃ); ውያን is settled by the same ruling, not by a
separate item.

---

## 3. ምሉሐን — 1M 4:27 (1 token)

### Occurrence

**1M 4:27** — ወውእቱሰ ይደነግፅ ወይደመም ወያነክር ወይፈርህ እስመ ምሉሐን
አስይፍ ቲሆሙ ለ — "And he was terrified and astonished (ወይደመም,
Kit-ruled) and wondered and feared (flag 3), because ምሉሐን [were]
their swords…" The verse is the king's terror at the martyrs'
apparition: 4:25–26 set the demons' threat and the martyrs' resolve,
and 4:28 has the king confess, "Now I know that the dead who became
dust truly rise". The apparition itself is the chapter's earlier scene
(4:9–10, the martyrs standing over the sleeping king with swords — the
terror batch 23's item 5 dossiers). ምሉሐን stands before አስይፍ ቲሆሙ
"their swords" (written as two tokens, both null-gloss; አስይፍ is the
plural of ሰይፍ, 25× canon). The Wikisource draft renders this scene
"As all five **drew their swords**, he feared for his life" —
corroborating the sense below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምሉሓን, ምሉኃን, ምሉአን, ምሉኣን,
ምሉጣን"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 4:27.

### Evidence

Dillmann n1081: headword **ምሉኅ**, "part. **evulsus, extractus,
destrictus**: Ps. 79,17; **ሰይፍ፡ ምሉኅ፡ Num. 22,23; Jos. 5,13; 1 Par.
21,16**; መጥባሕት፡ ምልኅት፡ Num. 22,31" — the drawn-sword idiom itself:
the angel's drawn sword in Num. 22, the captain's in Jos. 5, David's
in 1 Par. 21. The same entry continues: "Etiam Jes. 18,7 ሕዝብ፡
ትሑታን፡ ወምሉኣን፡ … huc referendum videtur, **si ወምሉኃን፡
emendaveris**" — Dillmann himself refers a plural of this participle
to this entry — and notes a ሐ-spelled variant inside the lexeme's own
tradition ("at Voc. Ae. Cyr. ad Reg. exhibet: **ምልሐት**፡ ዘ፡ አራሚ").
The Leslau portion of the same row, verified by gloss + root: "mǝluḫ,
fem. ምልኅት mǝlǝḫt; **Pl. ምሉኃን mǝluḫān**, fem. ምሉኃት mǝluḫāt «
**dégainé** » (drawn, of a sword)… pass. part. of መልኀ (343b)". Canon:
ምሉኅ 2×; the plural under either spelling 0×. Our form differs from
the presented plural ምሉኃን in the guttural alone, ሐ for ኃ — the
witness's guttural instability (its proven fold family maps ሐ/ኀ to ሀ,
and this lexeme's own tradition already writes the feminine with ሐ).
**The fork, stated plainly:** the bulk run's other first target,
ምሉሓን, is also a presented plural — of a different lexeme, n13208
**ምሉሕ** mǝlluḥ « assaisonné » (seasoned, salted), "Pl. ምሉሓን
mǝlluḥān" — so the spelling as written belongs formally to the salt
lexeme's plural. But "their swords [were] seasoned" does not construe,
in this verse or anywhere; the noun the participle agrees with is
swords, and the drawn-sword idiom is this root's standing phrase. The
verse excludes the salt reading; the fork is recorded because the
spelling, taken alone, points at it.

### Analysis

*Attested:* the lexeme, its drawn sense, and its plural presented in
the entry (n1081, Dillmann text + Leslau portion verified by gloss);
the drawn-sword citations (Num. 22,23; Jos. 5,13; 1 Par. 21,16); a
ሐ-spelled variant of the feminine inside the lexeme's own tradition;
the draft's "drew their swords" for this scene. *Inferred:* our form
is that plural with ሐ written for ኃ. *Unknown:* any attestation of
the ምሉሐን spelling under the drawn lexeme; the plural is lexicon-only
under both spellings.

**Recommendation: "drawn (unsheathed)" — MEDIUM, top of the band.**
Lexeme, idiom, presented plural and verse are first-hand and the
formally competing salt plural is excluded by the noun it must agree
with; what keeps it below HIGH is the double gap — the guttural stands
one letter from the drawn lexeme's presented plural, and the exact
spelling is another lexeme's plural. The fork is the reason this is
not a unique-target case. A ruling accepts the ሐ spelling under the
drawn lexeme.

---

## 4. ምልዓተ — 3M 6:11 (1 token)

### Occurrence

**3M 6:11** — ወርኅከ እምእግዚአብሔር ሕይወቱ እስመ ምልዓተ ከርሥ ዘእንበለ ዓቅም
ከመ ሃለሌ ፈረስ ወከመ ሐራውያን ዘገዳም በሊዕ ወሰትይ ዘእንበለ ዓቅም ወዝሙት —
"And his life departed (flag 4) from the LORD, because of ምልዓተ of
the belly without restraint, like a stallion (ሃለሌ, Kit-ruled) [and]
a horse, and like wild asses of the desert — eating and drinking
without restraint, and fornication." The passage is the chapter's
gluttony warning: 6:9 (a sated soul without restraint does not
remember the LORD's name), 6:10 (the Deut. 32:15 paraphrase — "Jacob
ate and was sated and grew fat and kicked and forsook the LORD his
creator"), 6:12 (the counter-case of the belly filled "in the
ordinance of the LORD"). ምልዓተ stands in construct shape before
ከርሥ "belly" (n6084, glossed in its own row). The Wikisource draft at
3M [11] renders: "a **belly full without measure** is like a boar or a
wandering horse" — the draft reads our phrase as the belly's fullness,
corroborating the sense below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ምልእተ, ምልዓል, ብልዓተ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 3M 6:11.

### Evidence

Dillmann n1093: headword **ምልአት**, "n. act. **impletio, repletio**:
ወለለምልአቱ፡ (ለኮራ፡) quotiescumque impletum est Kedr f. 88; **ምልአተ፡
ከርሥ፡ ዘእንበለ፡ ዐቅም፡ immodice ventrem (cibis) implere Macc. f. 24**;
Lit. 165,4; Lit. 172,4" — the entry cites this verse's exact phrase,
from Maccabees itself, and translates it: "to fill the belly with food
beyond measure". The construct ምልአተ is thus presented in the entry,
in this construction, from this textual tradition. The stem's sibling
spelling stands at n1092 **ምልእ** "subst. plenitudo i.e. id, quod
implet vel quo impletur spatium" (Ex. 9,8; Lev. …), and canon writes
the word with እ: ምልእት 6×, ምልእተ 3× (the bulk run's first target —
the same construct in the እ-spelling). Our form writes the stem's
first guttural with ዐ (ምልዓተ) where the Macc. citation writes አ
(ምልአተ) and canon writes እ — a third writing of the same guttural,
in a verse that itself writes ዓቅም with ዐ twice in this very phrase.
The bulk run's remaining targets are not lexemes of this family at
all: ምልዓል and ብልዓተ have no entry and no canon attestation in this
sense.

### Analysis

*Attested:* the lexeme and its filling/fullness senses (n1093,
headword); its construct presented in the entry in this exact phrase,
cited from Maccabees and translated there; the እ-spelled sibling
construct in canon (ምልእተ 3×); the draft's "belly full without
measure" for this token. *Inferred:* our form is that construct with
ዐ written for the stem's first guttural. *Unknown:* any attestation
of the ምልዓተ spelling itself.

**Recommendation: "fullness of" — MEDIUM, top of the band.** The
entry's own Maccabees citation is the strongest selecting evidence a
medium can carry — lexeme, construct and phrase are all first-hand;
what keeps it below HIGH is the single guttural letter: the form as
spelled is attested nowhere, and the presented construct writes አ —
the መተሕተ shape (batch 20), where the same one-letter distance from a
presented construct took MEDIUM top. A ruling accepts the ዐ spelling
as written.

---

## 5. ምሬተ — 3M 4:10 (1 token)

### Occurrence

**3M 4:10** — ወነሥአ ምሬተ እምድር በእደዊሁ ቅድስት ወቲስሐ ማየ ወእሳተ
ወነፋሰ ወፈ ጠሮ ለአዳም በዘዚአሁ አርአያ ወአምሳል — "And he took ምሬተ from
the earth with his holy hands, and mixed water and fire (flag 5) and
wind, and created (ወፈ + ጠሮ, the split pair of the adjacency notes)
Adam in his own image and likeness." The verse is the chapter's
creation account, spoken against the devil: 4:8–9 (the devil forgot
his creator's praise and was bound), 4:11 ("ወተደመረ ስብሐቲሁ ለመሬታዊ —
and his glory was joined to the earthly one"), 4:14 (Adam created in
the devil's place). ምሬተ is the material taken እምድር "from the earth"
and mixed with the three other elements. The Wikisource draft at 3M
ch. 4 [10] renders: "He brought **soil** from the Earth with His
glorified Hands; and adding fire, water, and wind, He created Adam in
His own Example and Features" — corroborating the sense below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መሬተ, ምረተ, ምሴተ, ምተ,
ምነተ, ምንተ, ምእተ, ምዉተ, ምውተ, ፍሬተ"; missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 3M 4:10.

### Evidence

Dillmann n1224: headword **መሬት**, "subst. (sine dubio pro መሪት፡ vel
መራት፡), [amh. id.], m. et fem.: „terra omnis generis, quae artefacta
in pulverem et madefacta in lutum seu coenum resolvitur“ (Lud.),
**pulvis terrae, humus**, γῆ Gen. 3,19; **አንተ፡ መሬት፡ 4 Esr. 5,15**
(you are dust); ታገብአኒ፡ ውስተ፡ መሬት፡ Job 10,9 (the formation text —
'you will bring me back to earth'); Job 34,15; **ከመ፡ እኩን፡ መሬተ፡
Tob. 3,6**; መሬት፡ ወሐመድ፡ Job 42,6; … χῶμα መሬተ፡ ምድር፡ Ex. 8,13" —
the entry presents the construct መሬተ itself, and Ludolf's definition
is precisely the creation material: earth which, worked into powder
and wetted, becomes mud or clay. Canon: መሬተ 27×, መሬት 44×. In this
corpus the lexeme already stands in our item's own spelling family:
ምሬት (1 token, 2M 18:10 — "ወተደፍነ ሥጋነ በመሬት ወቃልነ ሠናይ ተደፍነ
በውስተ ምሬት — our flesh was buried in the earth, and our good word
was buried in ምሬት") is the absolute in the ም-spelling, and the layer
records ምሬተ as that form's segmentation target (medium list index
90) — the corpus's own analysis already treats our form as the
family's construct. The next verse's መሬታዊ "the earthly (one)"
(3M 4:11) continues the family. Our form differs from the presented
construct መሬተ in the first vowel alone, ም for መ — the same
first-syllable wobble the corpus's ምሬት shows against canon's መሬት.
The bulk run's other targets fail on sense or attestation: ምሴተ,
ምነተ, ምንተ and the rest have no entry that construes after ወነሥአ …
እምድር in a creation account, and ፍሬተ "fruit of" would leave the
mixing of water, fire and wind without its earthly ingredient.

### Analysis

*Attested:* the lexeme and its earth/dust senses (n1224, headword;
44× canon); its construct መሬተ presented in the entry's citations
(Tob. 3,6; Ex. 8,13); the formation context in the entry's own Job
10:9 citation; the ም-spelled absolute ምሬት in this corpus, whose
layer record names our form as its target; the draft's "soil" for
this token. *Inferred:* our form is that construct in the corpus's
ም-spelling. *Unknown:* any attestation of the ምሬተ spelling outside
this corpus's own analysis; canon writes only the መ-spelling (ምሬተ
0×).

**Recommendation: "earth / dust" — MEDIUM, top of the band.** Lexeme,
presented construct, the entry's own formation citation and the
corpus's internal spelling family all select the reading; what keeps
it below HIGH is that the form as spelled is attested only by this
corpus's own usage (ምሬት at 2M 18:10 and the layer's recorded
target), not by the lexicon — the first vowel stands one letter from
the presented construct. The material sense (dust that wetted becomes
clay, Ludolf's definition; the draft's "soil") is recorded here; the
gloss keeps the entry's headword senses. A ruling accepts the ም
spelling as written.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ማዕደተ | 1M 7:8 | "the far shore / opposite bank of" | MEDIUM, top (construct ማዕዶተ presented in n7334's citations; Deut. 30:13 frame with 30:12 in the next verse; ደ for ዶ) |
| 2 | ሜዶና | 1M 36:3 | "the Medes" | MEDIUM, top, artifact-shaped (head fragment of split ሜዶናውያን; tail ውያን adjacent; rejoin whole nowhere — sense the same under the collective reading) |
| 3 | ምሉሐን | 1M 4:27 | "drawn (unsheathed)" | MEDIUM, top (plural ምሉኃን presented in n1081 + drawn-sword idiom; ሐ for ኃ; fork: the exact spelling is n13208's "seasoned" plural, excluded by the swords) |
| 4 | ምልዓተ | 3M 6:11 | "fullness of" | MEDIUM, top (construct ምልአተ presented in n1093 in this exact phrase, cited from Maccabees; ዐ for አ) |
| 5 | ምሬተ | 3M 4:10 | "earth / dust" | MEDIUM, top (construct መሬተ presented in n1224; corpus's own ም-spelling at ምሬት, 2M 18:10; ም for መ) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit
case-by-case. If all five settle as recommended: **4,073 → 4,078 forms,
12,981 → 12,986 tokens** (+5/+5). If item 2's pair ruling also settles
its tail fragment ውያን with the artifact text (the batch-22 pattern),
the gain is +6/+6: **4,079 forms / 12,987 tokens**. The live-error flags
at the head of this file — ወበከመ (27 tokens, "and as/when" wearing
"call, cry out"), ወአግበር (1, "and I will do" wearing "fetter"),
ወይፈርህ (1, "and he feared" wearing "fix the eyes"), ወርኅከ (1, "and
departed" wearing "month") and ወእሳተ (1, "and fire" wearing "stir
oneself") — are likewise replacement-only if Kit orders their correction
(31 tokens in all); none is part of this batch's five.
