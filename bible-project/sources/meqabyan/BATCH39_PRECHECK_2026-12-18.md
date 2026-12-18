# Batch 39 pre-check dossiers — 2026-12-18

The next five front-list bulk-run MEDIUM forms after batch 38, in list
order. Research only — nothing here is a ruling and nothing has been
written to the gloss layer. Batch 39 was found by walking
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens descending)
in order from index 165 (batch 38, indices 160–164, was ruled by Kit
2026-12-18 "items 1–4 as recommended, item 5 held" and its apply has
committed: verified in this pass at 4,779 forms / 13,690 tokens),
checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). **No skip was needed**: indices 165–169 are
all currently null-gloss in the layer, so the batch is those five in
order — በፈካደ, በፈዓ, ቢሦሙ, ባላዕሌየ, ባሕሩሰ — all one-token forms, all
route `unresolved` with recorded target NULL and the residue evidence
"pass residue: no attestation survived the passes". The standing holds
ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not in this stretch
of the list and were not passed; neither of the two unruled split pairs
(ይገ + ብር at 2M 8:18, ጠሮሙ at 2M 3:8) is in this stretch either. Live
glossed totals verified in this pass, read 2026-12-18 ~09:05 PT:
**4,779 forms / 13,690 tokens** (null-gloss residue 4,497 forms /
8,604 tokens of 9,276 forms / 22,294 tokens in all; the FK baseline is
the standing 176,042, not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle
without Kit. All five were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. One hit: ባሕሩሰ is a
recorded construct (classes_parsed constructs[81], stem ባሕሩስ) — but
the construct class fires only when the stem carries a display-grade
gloss, and ባሕሩስ has no row in the layer at all (no corpus tokens of
its own), so the class cannot fire and the form comes to Kit. The
cascade check found no candidates: ruling this batch glosses none of
the recorded chain targets (ፈቃደ, the target behind the recorded
chain form በፈቃደ at chainsB[88], is not glossed by this batch — only
its ካ-spelled doublet በፈካደ is ruled), and the ይሰግዱ chain was
re-checked: it still stands gloss-NULL (route `segmentation`,
recorded target ሰግዱ), its standing rejection on person-marking
unchanged, and nothing in this batch touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only
where a word genuinely carries dual meanings; otherwise a single
rendering. Every recommendation in this dossier is a single rendering.

Grading discipline (binding): HIGH only on lexicon attestation for the
form itself, an unambiguous stem + proven-affix analysis, a same-verse
spelling doublet, or a unique one-edit variant target. Context-only
inference caps at MEDIUM. Attested / inferred / unknown are stated
separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords); the corpus
itself (`bible_v2.db`: `meqabyan_words` + `verses` + `meqabyan_gloss`,
read-only); the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (all five
batch forms spot-checked in the TEI — በፈካደ, በፈዓ, ቢሦሙ, ባላዕሌየ in
LIT5840SecondEthioMaccabees.xml, ባሕሩሰ in
LIT5839ThirdEthioMaccabees.xml — each present once, with the grid's
spelling); the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens).
The Wikisource community draft translations (CC BY-SA 4.0, via
Amharic) are cited only as sense corroboration where their verse
alignment matches the grid's — the draft's numbering diverges from the
grid's in places (its 2M 13:[1] is the grid's 13:2; its 19:5–6, 20:7
and 21:6–7 align), and every citation below was checked for alignment
before use. Books 94–95 are rendered by the draft; book 93 is not
cited here.

The batch's shape: one same-verse doublet (item 1, the batch's only
HIGH), one parallel-verse reading with a two-letter formal gap stated
(item 2), one sibilant-step reading whose context tension is stated
(item 3), one lexicon-presented suffixed form behind a prefix variant
(item 4), and one recorded construct whose stem has no layer gloss
(item 5). The flag haul is six wrong live glosses, 12 tokens —
headlined by ዕደው "men" (5 tokens) wearing the entry for ዕዶ
"crossroads", and ተዘከሩ "remember" (3 tokens) wearing the entry for
ስክየት "sojourning", whose own citation glosses the form "they
remembered".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Six flags, 12 tokens in all. Every row below was re-read from the live
DB in this pass, and every occurrence of each flagged form was checked
in the corpus; all six carry non-null glosses, so any correction Kit
orders **replaces** an existing gloss and changes no totals. The sweep
covered each item's verse and its immediate neighbours (±1 verse); it
did not range further, and that bound is stated plainly. The mechanisms
are the standing ones: citation's-other-member matches (flags 1, 2, 3,
6), a wrong-entry attachment on a fold brief (flag 4), and a
presented-plural form wearing a neighbour entry (flag 5).

1. **ዘነሣእከ (1 token: 2M 19:5, item 1's neighbouring verse) — "who
   took" wearing the entry for the interjection ኦ.** Its live gloss
   (route `dillmann_body`, entry n5374) is the text of **ኦ** (n5374:
   "interj. inseparabilis dolentis et gementis: o, ah, eheu, proh")
   — and that entry's own citation quotes this very clause: "ኦእምኔከ፡
   ሞት፡ ዘነሣእከ፡ ነፍሳቲሆሙ፡ Macc. f. 20". The form is ዘ + the 2ms
   perfect of **ነሥአ** (n4801: "I,1 … suscipere, tollere, elevare"),
   the exact string 2× canon: "አእምኔከ ሞት ዘነሣእከ ነፍሳቲሆሙ ለሠናያን
   ዕደው — [I know] you, Death, **who took** the souls of good men".
   No interjection stands in the form. Counter-gloss available:
   **"who took" (n4801)**. Removed gloss begins: "interj.
   inseparabilis dolentis et gementis: o, ah, eheu, proh, ኦሞት፡
   Sir. 41,1…".
2. **ሥጋተ (1 token: 2M 19:6, item 1's verse) — "bodies" wearing the
   entry for አብለየ "to make old".** Its live gloss (route
   `dillmann_body`, recorded target አብለየ, entry n3806) is the text
   of **አብለየ** (n3806: "II,1 vetustescere sinere vel facere,
   vetustate, senio, putredine consumere") — our string inside that
   entry's citation ("…ወትሔድስ፡ ሥጋተ፡ … Fal. f. 67"). The form is the
   plural of **ሥጋ** (n2003: "subst. … Pl. (signif. 2) ሥጋት፡ …
   caro, vivi corporis σάρξ, σάρκες") in its -e form: "አስተጋባዖኪ
   ብዙኃት ሥጋተ እለ እምኔኪ አውፅኦሙ እግዚአብሔር — he gathered to you
   many **bodies** which the Lord brought out from you". No growing
   old is in the clause. Counter-gloss available: **"bodies"
   (n2003)**. Removed gloss begins: "II,1 vetustescere sinere vel
   facere, vetustate, senio, putredine consumere: ኢያብልይዎ፡ sc.
   fructus Kuf. p. 117…".
3. **ወአግብኦሙ (1 token: 2M 19:6, item 1's verse) — "and he brought
   them back" wearing the entry for ጼውው "captive".** Its live gloss
   (route `dillmann_body`, entry n9765) is the text of **ጼውው**
   (n9765: "part. captus, captivus: ፂውዋን፡ Jes. 61,1…") — our exact
   string inside that entry's citation ("ተዘከር፡ እግዚኦ፡ ኵሎ፡ ፂውዋነ፡
   ወአግብኦሙ፡ ኀበ፡ መኃድሪሆሙ፡ Genz. f. 138"). The form is ወ + the
   II,1 of **ገብአ** (n8455: "I,1 … recedere, reverti, redire") with
   the 3mpl suffix, the exact string 31× canon: "ወአግብኦሙ ኀቤኪ —
   and **he brought them back** to you". No captive stands in the
   form. Counter-gloss available: **"and he brought them back"
   (n8455)**. Removed gloss begins: "(passim ፄውው፡ scriptum, et
   ፂዉው፡) part. captus, captivus: ፂውዋን፡ Jes. 61,1; Tob. 13,10…".
4. **ወፃዕነ (1 token: 2M 19:6, item 1's verse) — "and we went out"
   wearing a brief "news".** Its live gloss (route `fold_dillmann`,
   recorded target ፃዕ, no entry) is the brief "news". The form is ወ
   + the 1pl perfect of **ወፅአ** (n6870: "I,1 … exire, egredi"),
   in the clause's own parallel: "እምኔኪ ወፃዕነ ወኀቤኪ ግባዕነ
   በፈካደ እግዚአብሔር — from you **we went out**, and to you we
   returned, by the will of God" — the second verb ግባዕነ "we
   returned" (1pl of ገብአ) stands in the same clause wearing its own
   root's entry and fixes the person and number. No news is in the
   clause. Counter-gloss available: **"and we went out" (n6870) —
   MEDIUM, top of the band** (the lexeme is a headword and the
   clause's parallel fixes person and sense; the exact string is
   canon 0×). Removed gloss: the whole "news" brief.
5. **ዕደው (5 tokens: 1M 3:2; 1M 3:33; 1M 24:8; 2M 13:11; 2M 19:5) —
   "men" wearing the entry for ዕዶ "crossroads".** Its live gloss
   (route `dillmann_headword`, entry n7330) is the text of **ዕዶ**
   (n7330: "subst., ut videtur transitus; nonnisi in Pl. ዕደዋት፡ τὸ
   ἄμφοδον bivium (sec. Lud.) Marc. 11,4"). The form is the plural
   presented in the entry for **ዕድ** (n7322: "subst. m., coll.,
   **Pl. ዕደው**፡, (vir), viri"), 208× canon, and every one of its
   five corpus occurrences reads "men": "ወሖሩ ምስሌሆሙ ለእሙንቱ ዕደው
   — they went with them, those **men**" (1M 3:2); "ለእሉ ዕደው — of
   these **men**" (1M 3:33); "ይመጽኡ ዕደው ፀዋጋውብ — **men** will
   come, singers…" (1M 24:8); "ዕደው ሠናያነ ዘውግ — **men**, good
   ones of the nation" (2M 13:11); "ለሠናያን ዕደው — of good **men**"
   (2M 19:5). No crossroads stands in any of the five clauses.
   Counter-gloss available: **"men" (n7322)**. Removed gloss begins:
   "vel ዕዶ፡ subst., ut videtur transitus; nonnisi in Pl. ዕደዋት፡
   τὸ ἄμφοδον bivium…".
6. **ተዘከሩ (3 tokens: 1M 20:1; 2M 21:7, item 3's neighbouring verse;
   3M 8:7) — "remember" wearing the entry for ስክየት "sojourning".**
   Its live gloss (route `dillmann_body`, entry n2929) is the text
   of **ስክየት** (n2929: "n. act. erratio, vagatio,
   peregrinationis") — and that entry's own citation contains our
   form with its sense given in Greek: "እስመ፡ ተዘከሩ፡ በስክየት፡
   ምግባሮሙ፡ **ἐμέμνηντο** γὰρ τῶν ἐν τῇ παροικίᾳ αὐτῶν Sap. 19,10"
   ("for they **remembered** their deeds in the sojourning"). The
   form is **ተዘከረ** (n7649: "III,2 reminisci, recordari,
   meminisse"), the exact string 15× canon; at 2M 21:7 it is the
   imperative: "ኦዓብዳን ተዘከሩ ከመ ተኃልፉ — O servants,
   **remember** that you will pass away". No wandering stands in
   the form. Counter-gloss available: **"remember" (n7649)**.
   Removed gloss: the whole "n. act. erratio, vagatio,
   peregrinationis…" text.

Adjacency notes (verse-mates and near forms, not flags):
**አእምኔከ** (2M 19:5, route `segmentation`, target እምኔከ, n300 —
it carries the ለበበ entry text as its live gloss; see the open
question below);
**በፈቃደ** (3 tokens, gloss NULL, route `segmentation` — item 1's
standard spelling, awaiting the walk) and **ፈቃደ** (30 tokens, gloss
NULL — its construct); **አቢዮሙ** (2M 13:2, gloss NULL — item 2's
"they refused" verb); **ይኤምፁ** (2M 21:6, gloss NULL — item 3's
"who wrong" verb; canon writes ይዔምፁ 2×); **ቢጾሙ** (6 tokens, gloss
NULL, route `segmentation` — item 3's standard spelling, awaiting the
walk); **ነርፍስየ** (2M 20:7, gloss NULL, route `kit_ruling_variant` —
item 4's "my soul", a variant row for ነፍስየ).

**Open question, not a flag — አእምኔከ (2M 19:5).** The word opens the
address to Death: "አእምኔከ ሞት ዘነሣእከ ነፍሳቲሆሙ ለሠናያን ዕደው". Two
readings stand and the evidence on hand does not separate them:
(a) "I know you" — the 1sg of አእመረ (n5446, "cognoscere, nosse")
with the 2ms suffix, the ን unexplained; the draft's parallel address
to the Earth in 19:6 is first-person throughout. (b) The
interjection phrase — Dillmann's own citation of this passage (under
ኦ, n5374) writes the word **ኦእምኔከ**, i.e. the interjection ኦ +
እምኔከ "from you", and the draft renders the clause "O Death, who
separated the souls of attractive persons from their flesh — woe
arises from you", reading an እምነ "from" element. Our witness writes
አእምኔከ (TEI confirmed). The row's live gloss is the ለበበ entry text
(n300, "animo percipere, intelligere, cognovisse") attached by
segmentation to the target እምኔከ — semantically near reading (a)
but the wrong lexeme's entry, and wholly wrong under reading (b).
Because the reading itself is unsettled, no counter-gloss can be
verified, so the form is named here as an open question rather
than a flag; it is NOT settled by any ruling in this batch, and a
future ruling on it would replace that live gloss. (Correction
entered 2026-12-18 after the first apply launch rolled back on
this dossier's earlier misstatement of the row as gloss-NULL; the
row was re-read from the live layer and is glossed, as stated
here.)

---

## 1. በፈካደ — 2M 19:6 (1 token)

**Recommendation: "by his will" — HIGH (same-verse spelling
doublet).** Target ፈቃደ, entry 9956.

The verse: "…ግባዕነ በፈካደ እግዚአብሔር ተፈሣሕነ በፈቃደ እግዚአብሔር ዲቤኪ —
…we returned **by the will of God**; we rejoiced **by the will of
God** over you". The phrase በፈቃደ እግዚአብሔር occurs twice in the
verse — once in our spelling (ካ for ቃ) and once in the standard
spelling — and a third time in the verse before: "እስመ በፈቃደ
እግዚአብሔር ተፈነውከ — because **by the will of God** you were sent"
(19:5). **ፈቃድ** (n9956: "subst. … voluntas: Ps. 39,11; Ps.
144,20…") with the construct and 3ms suffix gives ፈቃደ "his will"
(17× canon); the prefixed በፈቃደ is 11× canon. The draft (aligned
here) renders both of 19:6's clauses with the phrase: "we returned
to you by the Will of the Lord, and we were joyful upon you by the
Will of the Lord". Stated limit: the exact string በፈካደ is canon
0× — the ruling does the ካ/ቃ step, and the same-verse doublet is
what carries it to HIGH under the standing discipline.

## 2. በፈዓ — 2M 13:2 (1 token)

**Recommendation: "eating" — MEDIUM.** Target በልዐ, entry 3794. The
hold is the named alternative.

The verse: "መቃብያን ደቂቁ ለመቃቢስ እለ አምኑ ወመጠዉ ነፍሶሙ ለሞት አቢዮሙ
በፈዓ መሥዋዕተ ጣዖት — the Maccabees, the children of Maccabeus, who
believed and gave their souls to death, **refusing [አቢዮሙ] the
eating of the sacrifice of idols**". The book's own parallel fixes
the slot: at 2M 13:8 the same refusal is written "ወአበዩ **በሊዓ**
መሥዋዕተ ርኵሰት — and they refused **the eating of** the sacrifice
of abomination", with the infinitive of **በልዐ** (n3794: "I,1 …
edere, comedere de hominibus"; በልዐ 14× canon, its infinitive በልዖ
10×) standing exactly where በፈዓ stands here. The draft (aligned at
its 13:[1]) renders our clause "refusing to eat the sacrifice
offered to idols". Stated limits, plainly: no lexeme ፈዓ exists in
Dillmann, the Leslau range, or canon; the exact string is canon 0×;
and the formal step from በፈዓ to the በልዐ family is **two letters**
(ፈ/ል and ዓ/ዐ), not one — the bulk run's one-edit list (በሪዓ, በዓ,
በፅዓ) contains no viable reading. The recommendation rests on the
parallel verse and the draft, which is context-grade evidence; if
Kit prefers the batch-38 discipline for two-step forms, the form
holds with በጎድ, unglossed, until a witness reads it plainly.

## 3. ቢሦሙ — 2M 21:6 (1 token)

**Recommendation: "in their fasting" — MEDIUM.** Target ጾሙ, entry
9441.

The verse: "…ከመ ኢይትመክሁ እለ ይኤምፁ ቢሦሙ እንዘ ኢይመስሉ ዘኢይመውቱ
በእንተ ዘአስተጋብዑ ንዋየ ባዕድ በዓመፃ — …so that those who wrong
[others] do not boast **in their fasting**, while they do not
reckon that they will die, because they gathered another's goods
by injustice". The standard spelling **ቢጾሙ** — ቢ- + ጾሙ, "their
fasting", from **ጾም** (n9441: "subst. … jejunium") — is 28× canon
and stands 6× in this corpus (gloss-NULL, awaiting the walk); ours
writes ሦ for ጾ, a sibilant step. The hypocrite reading is the
coherent one: outward fasting, inward injustice, in a verse whose
second half charges exactly that injustice. Stated limits: the
exact string is canon 0×; the chapter's subject is oppressors, so
the context does not independently confirm the fasting sense; and
the draft's rendering of this verse is loose and does not
corroborate it. The other one-edit target, ቢሦስ (1× canon), offers
no sense here.

## 4. ባላዕሌየ — 2M 20:7 (1 token)

**Recommendation: "over me" — MEDIUM, top of band.** Target
ላዕሌየ, entry 416.

The verse is the Jonah 2 / Psalm 142 frame: "ሶበ ተኀልቅ ነፍስየ
ባላዕሌየ አንተ እግዚኦ ተአምር ፍኖትየ — when my soul fainted **over
me**, you, O Lord, knew my path" (ተኀልቀ's entry, n4408, cites the
Jonah parallel "ሶበ፡ ተኀልቀት፡ ነፍስየ፡ Jon. 2,8"). **ላዕለ** (n416:
"praep. frequentissima … super, supra") presents its suffixed
forms in the entry itself: "pron. suffixa per ê sibi subjungit,
**ut ላዕሌየ**፣ ላዕሌከ" — ላዕሌየ is a presented form, 224× canon,
and it stands glossed in this layer at its one corpus token as
"over me". The prefixed በላዕሌየ is 38× canon; ours writes ባ for
በ. Stated limit: the exact string ባላዕሌየ is canon 0× — the
ruling does the ባ/በ step.

## 5. ባሕሩሰ — 3M 9:9 (1 token)

**Recommendation: "reed" — MEDIUM, top of band.** Target ባሕሩስ,
entry 3824.

The verse continues 9:8's similes: "ወእመኒ ከመ ዕፀ ባሕሩሰ ዘያውዕዮ
ሐሩረ ፀሐይ ወይነሥኦ ነፋሰ ወይውሰደ ኀበ ካልዕ መካን ኀበ ዘኢበቈለ ወኢይትረከብ
ዓሠሩ — or whether it is like a **reed** plant, which the heat of
the sun scorches, and the wind lifts and carries to another place,
where it did not sprout and its root is not found". **ባሕሩስ**
(n3824: "(ብሕሩስ፡) subst. [sec. Lud. 'forsan sic dictum a ባሕር፡
quod in fluminibus crescat'] **arundo, canna, calamus** — a species
of reed used for writing pens; the entry's citation is ብርዐ፡
ባሕሩስ፡ at Jes. 1,31) is 4× canon. Ours is its construct — the
recorded construct list pairs the two (constructs[81]) — but the
construct class cannot fire, because the stem carries no gloss in
the layer (ባሕሩስ has no corpus tokens of its own), so the form
comes to Kit. The draft renders the simile "like the reed that
the heat of the Sun burns, which the wind lifts and takes to
another place where it did not grow". Stated limit: the exact
string ባሕሩሰ is canon 0×.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | በፈካደ | 2M 19:6 | "by his will" | HIGH (same-verse spelling doublet: በፈቃደ in this verse and 19:5; ፈቃድ n9956 "voluntas", ፈቃደ 17× and በፈቃደ 11× canon; ours writes ካ for ቃ and the exact string is attested nowhere) |
| 2 | በፈዓ | 2M 13:2 | "eating" | MEDIUM (the book's parallel at 13:8 writes the same refusal with በሊዓ, the infinitive of በልዐ n3794; the draft renders "refusing to eat the sacrifice offered to idols"; stated: no lexeme ፈዓ anywhere, and the formal step is two letters — the hold is the named alternative) |
| 3 | ቢሦሙ | 2M 21:6 | "in their fasting" | MEDIUM (ቢጾሙ 28× canon and 6× in this corpus, from ጾም n9441 "jejunium"; ours writes ሦ for ጾ; stated: the chapter's subject is oppressors, the hypocrite reading is the coherent one, and the draft does not corroborate) |
| 4 | ባላዕሌየ | 2M 20:7 | "over me" | MEDIUM, top (ላዕሌየ is presented in ላዕለ's entry n416, is 224× canon, and stands glossed "over me" in this layer; በላዕሌየ 38× canon; ours writes ባ for በ and the exact string is attested nowhere) |
| 5 | ባሕሩሰ | 3M 9:9 | "reed" | MEDIUM, top (ባሕሩስ n3824 "arundo, canna, calamus", 4× canon; ours is its recorded construct, whose class cannot fire because the stem has no layer gloss; the draft renders "the reed") |

All five carry recommendations; none falls in a class-approved
category, so all five come to Kit case-by-case. The walk took no
skip — indices 165–169 were all unsettled — so the batch is those
five indices in order. Landing-base arithmetic (verified live
above): if all five settle as recommended, **five** rows change
from null for **+5 forms / +5 tokens**. From the current live base
that is **4,779 → 4,784 forms, 13,690 → 13,695 tokens**. The
live-error flags at the head of this file — ዘነሣእከ (1 token),
ሥጋተ (1), ወአግብኦሙ (1), ወፃዕነ (1), ዕደው (5), ተዘከሩ (3);
**six flags, 12 tokens in all** — are replacement-only and change
no totals. Five of the flag counter-glosses carry HIGH-grade
evidence (ዘነሣእከ n4801, ሥጋተ n2003, ወአግብኦሙ n8455, ዕደው n7322,
ተዘከሩ n7649 — each form stands in the wrong entry's own citation
or is presented in the right entry); ወፃዕነ is graded MEDIUM, top
of band, and is labeled as such in its entry. The
cascade check found no candidates, so no cascade gains ride with
this batch. Adjacency items ride with the batch for Kit's
awareness, none of them settled by any ruling here: አእምኔከ (the
open question stated above the items); በፈቃደ and ፈቃደ, item 1's
standard spelling and its construct; አቢዮሙ, item 2's verb; ይኤምፁ
and ቢጾሙ, item 3's verb and standard spelling; ነርፍስየ, item 4's
variant row.
