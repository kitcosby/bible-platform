# Batch 23 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 22, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 23 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 80 (batch 22, indices
75–79 — መድኃኒቱ, መጽሑፍ, መፃ, መፍሕተ, ሙኮኑ — has been ruled and applied,
ሙኮኑ held), checking every candidate against the live layer read-only
(`bible_v2.db`, `mode=ro`). No settled form and no standing hold intervenes:
the walk lands directly on indices 80–84 — ሙጸሮሙ, ማሕተወ, ማርያኒሆሙ,
ማኀድር, ማዕሊተ — all one-token forms, all currently null-gloss in the layer
(four route `unresolved`; item 3 route `segmentation`, recorded target
ማርያ). The standing holds ለሌ, ለሌሎሙ, ለታልየ, ሉብኦ and ሙኮኑ are not in
this stretch of the list and were not passed. ሰበዎተ and ፈንዎቶሙ remain open
questions (glossed, flagged in batches 17 and 18), not front items. Live
glossed totals verified before the walk: **4,051 forms / 12,958 tokens**
(null-gloss residue 5,225 forms / 9,336 tokens of 9,276 forms / 22,294 tokens
in all; `PRAGMA foreign_key_check` 176,042 rows, the standing baseline).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. Item 3 alone carries a recorded target (ማርያ), but
that target has no row in the layer at all, so no recorded-target chain can
fire. Items 2 and 5 are construct-shaped before the following word, but
neither is recorded as a construct in the layer (both route `unresolved`,
target NULL), so the uncited-construct class does not fire for either —
item 2's stem ማኅቶት has no layer row, and item 5's stem ማዕሌት is glossed
only by a headword dump, not display-grade. Item 1 admits a possible
redivision (ኵሉ + ሙጸሮሙ = ኵሉሙ + ጸሮሙ, below), but the rejoined ጸሮሙ is
itself null-gloss, so the artifact class — which cascades off a *glossed*
rejoin — cannot fire; and the recommendation below is a gloss, not an
artifact ruling, in any case. All five stay case-by-case for ruling, at the
grades stated. There is no hold in this batch.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords — with the standing caution
that a word may be filed under a sister spelling, as መዓት is filed under
መዐት; the Leslau-derived rows appended to that table are cited by their entry
number and verified by English gloss + root context, never by OCR'd fidel);
the corpus itself (`bible_v2.db`: `meqabyan_words` + `verses` +
`meqabyan_gloss`, read-only); the Beta maṣāḥǝft TEI in
`sources/meqabyan/tei/` (single-witness transcriptions, no apparatus; the TEI
spellings of all five items agree with the grid); the local study copy of
`canon_forms.json` (`~/workspace/meqabyan-gloss-work/`, 82 canon files,
518,791 tokens) — reachable this pass, so canon attestation counts are cited
and were re-read from that file. The Wikisource community draft translations
(CC BY-SA 4.0, via Amharic) are cited only as sense corroboration where they
render the verse at all — they are a draft, not an authority; the 1 Meqabyan
draft covers only Ge'ez chs 1–7, so item 1 has no draft rendering, and the
3 Meqabyan draft drops item 3's closing clause entirely (below).

A note on the batch's shape: four of the five are a certain lexeme carrying
one or two letters no source accounts for (items 1, 2, 4, 5 — all MEDIUM,
top of the band where the verse itself supplies the selecting evidence);
the fifth (item 3) is the opposite shape — a form the bulk run demoted for
a competing name analysis that the lexicon in fact settles outright, plural
stem and suffix both presented. Item 1's unexplained ሙ- is the same shape
as batch 22's held ሙኮኑ, with one difference stated in its dossier: here
the stem after the ሙ- stands whole later in the same verse, and the exact
phrase stands whole elsewhere in the corpus.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Thirteen flags, 180 tokens in all, spread over all five items' verses.
Every row below was re-read from the live DB in this pass; all carry
non-null glosses, so any correction Kit orders **replaces** an existing
gloss and changes no totals. Repair is a ruling-batch matter, not part of
this pre-check. Most are the recurring citation-word class (the form merely
*occurs inside* the entry whose text it wears); flags 2 and 12 are the
fold/headword-collision shape (a common connective matched to a rare
homograph headword), and flag 6 is a spelling collision between two real
lexemes, stated with its split caveat. Two of the flags are very large:
ወሶበ (82 tokens) and ወካዕበ (54) are among the commonest connectives in
these books, and both currently wear animal/epithet entries.

1. **ወኢየኀደጎሙ (1 token: 1M 20:3, item 1's verse) — "and he will not
   abandon them" wearing a "hate one another" entry.** Its live gloss
   (route `segmentation`, recorded target ኀደጎሙ, entry n9157) is the text
   of **ተጻልአ** "sese invicem odisse" — the form's stem occurs inside that
   entry's citation ("ለምንት፡ ኀደጎሙ፡ ይጻልኡ — why do they hate them,
   Phlx. 103"). The form is ወ + ኢ + የኀደጎሙ, the negative imperfect of
   **ኀደገ** "relinquere, discedere ab aliquo" (n4667) with the 3mp object:
   "ወኢየኀደጎሙ ውስተ ዕደ ጸሮሙ — and he will not abandon them into the hand
   of their enemy". No hatred is in the clause. Counter-gloss available:
   "and he will not abandon them" (n4667).
2. **ወካዕበ (54 tokens, incl. 1M 3:21, item 2's verse) — "and again"
   wearing a "green monkey" entry.** Its live gloss (route
   `dillmann_headword`, entry n12491) is the Leslau row **ወዓግ**
   "Cercopithecus sabaeus, green monkey, small monkey" — matched as a
   headword, but the entry's own citation shows the match is the
   connective occurring inside a monkey story ("ወካዕበ፡ ተብህለ፡ ቦአ፡
   ሐለስትዮ፡ እንተ፡ መስኮት፡ ቤተ፡ ክርስቲያን — and again it is said: a
   monkey entered the church window…"). The form is ወ + **ካዕበ** "iterum,
   rursus, secundo" (n6311: "ምዕረ፡ ወካዕበ — semel atque iterum, 2 Esr.
   23,30; πάλιν Jes. 23,16"), the books' standard narrative connective:
   "ወካዕበ አዘዘ — and again he commanded" (1M 3:21, 3:22 and passim).
   Counter-gloss available: "and again" (n6311).
3. **ያውዕይዎሙ (1 token: 1M 3:21, item 2's verse) — "that they burn them"
   wearing a "street, forum" entry.** Its live gloss (route
   `dillmann_body`, recorded target ጽጕ, entry n9604) is the text of
   **ጽጕ** "platea, vicus, forum"; the row's evidence states the
   whole-token body match. The form is the causative subjunctive of
   **ውዕየ** "uri, comburi, concremari" (n6724) with the 3mp object, under
   አዘዘ "he commanded": "አዘዘ ያውዕይዎሙ ቦ ማሕተወ ጹግ ወይኅርር ሥጋሆሙ — he
   commanded that they burn them with a lamp/torch and scorch their
   flesh". Counter-gloss available: "that they burn them" (n6724).
4. **ቡሩካን (7 tokens, incl. 1M 3:21, item 2's verse) — "the blessed
   ones" wearing a "standing-place" entry.** Its live gloss (route
   `dillmann_body`, entry n3553) is the text of **ምቅዋም** "locus standi,
   statio"; the row's evidence states the form occurs in that entry only.
   The form is the plural of **ቡሩክ** "benedictus… beatus, felix"
   (n3906), the standing epithet of the martyrs: "ወይቤልዎ ቡሩካን — and
   the blessed ones said to him" (1M 3:21; cf. 3:17, 3:19, 3:31).
   Counter-gloss available: "the blessed ones" (n3906).
5. **ታበዝኅ (1 token: 1M 3:21, item 2's verse) — "you multiply" wearing
   a "brotherhood" entry.** Its live gloss (route `dillmann_body`, entry
   n5692) is the text of **ታእኃ** "consanguinitas vel necessitudo
   fratrum". The form is the 2ms imperfect of **አብዝኀ** "multum facere,
   multiplicare, augere" (n4098): "በአምጣነ ታበዝኅ ኰንኖተነ ይበዝኅ ዕሤትነ —
   in proportion as you multiply our punishment, our reward will
   multiply". Counter-gloss available: "you multiply / increase" (n4098).
6. **ጹግ (5 tokens, incl. 1M 3:21, item 2's verse) and ወጹግ (7 tokens) —
   a spelling collision, split caveat.** ጹግ's live gloss (route
   `dillmann_headword`, entry n12219) is a Leslau row whose whole text is
   the Amharic "የጭራሮ መብራት" (torch-light); ወጹግ's (route
   `dillmann_body`, entry n4549) is the text of **ኅብረት** "consociatio,
   unitio, communio", picked up from the Wis. 10,5 citation "ኅብረት፡
   ወጹግ — ὁμόνοια πονηρίας". In this corpus the spelling overwhelmingly
   stands in vice lists where neither "torch" nor "union" can stand:
   "በኵሉ ጹግ ወትዕግልት ወዓመፃ ወኅብል" (1M 13:4), "ይትመየጡ ኀበ ጹግ ወጽልሁት
   ወዓመፃ" (1M 14:11), "ምግባረ ጹግ ወትዕግልት ወዓመፃ ወዝሙት" (2M 9:21), and
   all seven ወጹግ occurrences likewise — the lexeme there is **ፁግ**
   "perversitas, pravitas, malitia" (n9756: "ዐመፃ፡ ወፁግ — Macc. f. 6",
   cited from these very books), written with ጹ for ፁ. The caveat: at
   item 2's verse (1M 3:21) the torch sense is the one the phrase wants
   (see item 2), so ጹግ's row cannot simply be blanket-replaced with
   "perversity" without breaking that verse; ወጹግ's seven tokens have no
   such exception. Counter-glosses available: ወጹግ "and perversity"
   (n9756) for all 7; ጹግ "perversity" (n9756) for its 4 vice-list
   tokens, with 1M 3:21 held apart as the torch homograph. How the layer
   should carry a split of that shape is Kit's call, not this pre-check's.
7. **ወይትናገሩ (1 token: 3M 1:13, item 3's verse) — "and they speak"
   wearing a "murmur, bleat" entry.** Its live gloss (route
   `dillmann_body`, entry n4937) is the text of **ነበበ** "murmurare,
   fremere, strepere (sicut הָגָה)… plerumque loqui" — the generic
   "speak" sense does stand deep in that dump, but it is the wrong
   lexeme's entry. The form is ወ + ይትናገሩ, imperfect of **ተናገረ**
   "colloqui, confabulari, sermocinari" (n5198): "ወይትናገሩ ወይሁብዎሙ
   ትእምርተ ለቢጾሙ — and they speak and give a sign to their companion".
   Counter-gloss available: "and they speak / converse" (n5198).
8. **ትእምርተ (4 tokens: 3M 1:11, 1:12, 1:13, 1:14 — item 3's verse and
   its neighbours) and ርተ (1 token: 3M 1:13) — "sign of" wearing a
   "clear, illustrious" entry.** ትእምርተ's live gloss (route
   `segmentation`, recorded target ርተ, entry n5451) and ርተ's (route
   `dillmann_body`, recorded target እሙር, same entry) are both the text
   of **እሙር** "part. clarus, illustris, pellucidus". The form is the
   construct of **ትእምርት** "signum, nota, indicium" (n5457: "ትእምርተ፡
   ኪዳንየ — sign of my covenant, Gen. 9,12"), the devil's whole topic in
   this chapter: "ወይሁብዎሙ ትእምርተ ለቢጾሙ — and they give a sign to
   their companion" (3M 1:13). ርተ is the tail fragment of the same word
   split in that verse (ወእከውን ትእም ርተ, with ትእም itself null-gloss
   beside it — an artifact pair awaiting its own ruling, noted here
   because its gloss is the same wrong entry). Counter-gloss available:
   "sign of" (n5457) for ትእምርተ; ርተ takes whatever the artifact ruling
   gives the pair.
9. **ወእምከመ (7 tokens, incl. 2M 16:9, item 4's verse) — "and when"
   wearing a "snow, frost" entry.** Its live gloss (route
   `dillmann_body`, entry n2502) is the text of **አስሐትያ** "nix, pruina,
   grando, gelu, glacies". The form is ወ + እም + ከመ, the temporal
   connective: "ወእምከመ በጽሐ ጊዜሑ ለንፍሐተ ቀርን ይትነሥኡ ምውታን — and
   when the time of the trumpet-blast arrives, the dead will rise"
   (2M 16:9; cf. 1M 24:12 twice, 2M 3:24, 2M 12:8). Counter-gloss
   available: "and when".
10. **ዘአስተዳለወ (5 tokens, incl. 2M 16:9, item 4's verse) — "which he
    prepared" wearing a "hunter, trapper" entry.** Its live gloss (route
    `dillmann_body`, entry n1999) is the text of **አሥጋሪ** "laqueator,
    captator, venator, piscator" — the form occurs inside that entry's
    citation ("መሣግረ፡ ዘአስተዳለወ፡ አሥጋሪ — the snare which the hunter
    prepared, Genz. f. 115"). The form is ዘ + **አስተዳለወ**, presented in
    its own entry as the IV,3 of አስተደለወ "parare, praeparare, instruere"
    (n7807): "ማኀድር ለንጹሐን ዘአስተዳለወ ለኄራን — a dwelling for the pure,
    which he prepared for the righteous" (2M 16:9). Counter-gloss
    available: "which he prepared" (n7807).
11. **ኢይመውቱ (1 token: 2M 16:9, item 4's verse) — "they do not die"
    wearing a "sin, error" entry.** Its live gloss (route
    `dillmann_body`, entry n8661) is the text of **ጌጋይ** "error, fraus,
    destitutio, πλάνη… delictum, peccatum" — the same wrong entry batch
    22 flagged on ዘኢይመውቱ at 2M 21:6. The form is the negative imperfect
    of **ሞተ** "mori" (n1472): "ኀበ ኢይመውቱ እምዝ ደግመ — where they do not
    die again thereafter". Counter-gloss available: "they do not die"
    (n1472).
12. **ወሶበ (82 tokens, incl. 1M 4:10, item 5's verse) — "and when"
    wearing an epithet entry.** Its live gloss (route
    `dillmann_headword`, entry n12519) is the Leslau row **ቀጭን**, an
    epithet whose citation happens to begin with the connective ("ወሶበ፡
    በጽሓ፡ ምድረ፡ አደል፤ — and when he reached the land of Adal…"). The form
    is ወ + **ሶበ**, the temporal particle (n2677, "particula temporis…
    eo tempore, tunc"), glossed in its own row at 50 tokens beside this
    one: "ወሶበ ነቅሐ ፈርሃ — and when he awoke, he was afraid" (1M 4:10,
    and passim). Counter-gloss available: "and when" (n2677).
13. **ፈርሃ (3 tokens: 1M 4:10, 6:29, 6:31 — item 5's verse and two
    more) — "he feared" wearing a "go out to the fields" entry.** Its
    live gloss (route `segmentation`, recorded target ፈር, entry n6890)
    is the text of **ወፈረ** "rus ire, in agros exire… per agros
    deambulare". The form is **ፈርሀ** "timere, metuere" (n9884) written
    with ሃ for ሀ: "ወሶበ ነቅሐ ፈርሃ… ወርዕደ ብረኪሁ ወፈርሃ — and when he
    awoke he feared… and his knees trembled and he feared" (1M 4:10).
    Counter-gloss available: "he feared" (n9884).

Adjacency notes (unglossed verse-mates and near forms, not flags):
ጸሮሙ (1M 20:3, item 1's verse — "their enemy", null-gloss; the same-verse
doublet item 1 rests on, and itself awaiting the walk), ወጻላእቶሙ (same
verse, null-gloss, recorded variant of ወጻላእቶሙኒ), ይደልዎሙ and
ወያድኅኖሙ (same verse, null-gloss); ቦ (1M 3:21, item 2's verse, null-gloss,
3 tokens in the corpus), አረሲስ and ኰንኖተነ (same verse, null-gloss);
ለቢጾሙ, ነገርዎሙ, ወአቀድሞሙ and ወይሁብዎሙ (3M 1:13, item 3's verse, all
null-gloss), and ትእም (same verse, the head fragment of flag 8's split);
ለንጹሐን, ለኄራን and ወሕማም (2M 16:9, item 4's verse, null-gloss);
መሰሎ, ቤቱ, ዘቦኡ and ያጕይየ (1M 4:10, item 5's verse, null-gloss). Two
neighbouring forms outside the five verses were checked and carry the same
wrong-entry shape, noted for the repair batch rather than flagged here:
ማኅደርየ (2 tokens, both 3M 1:12, the verse before item 3's) wears the
"woe, lamentation" entry n3003 where the devil says "እስመ ማኅደርየ እሙንቱ —
for they are my dwelling" (counter: "my dwelling", n4665); ወማሕቶተ
(1 token, 1M 8:23) wears a fold-matched entry n9477 where "ወማሕቶተ
ዘኢይጠፍዕ — and a lamp that is not extinguished" wants item 2's lexeme
(n4592). Verse-mates checked and **not** flagged: እስመ and ኵሉ (1M 20:3)
wear their own headword entries; ወይኅርር (1M 3:21) wears its own root's
entry n632 (ሐረረ, "ferbuit… adustus est"), which is the verse's
"scorch"; በጠለ (2M 16:9) was applied HIGH in the low-hanging sweep as
"to be wet (with dew)" — its category sits oddly against "በጠለ ምሕረት",
but the dew family (ጠል, n8761) is the verse's sense and the row is a
fresh blanket-approved apply, not a citation-word error; ወፈቀደ (1M 4:10)
wears its own root's entry n9950, whose dump carries the "velle, cupere"
sense the verse wants ("ወፈቀደ ያጕይየ — and he wanted to flee");
ወተማዕለዩ (1M 4:10) wears its own entry n6935, which cites this very
passage ("ተማዕለዩ፡ ሎቱ፡ Macc. f. 2") — that row stands, and is item 5's
selecting evidence.

---

## 1. ሙጸሮሙ — 1M 20:3 (1 token)

### Occurrence

**1M 20:3** — ወያድኅኖሙ እምእደ ኵሉ ሙጸሮሙ ወጻላእቶሙ እለ ይደልዎሙ እስመ
በእንቲአሆሙ ይትዋቅስ ሉሙ ወኢየኀደጎሙ ውስተ ዕደ ጸሮሙ — "And he saves them
from the hand of all ሙጸሮሙ and their haters who wrong them, because for
their sake he contends for them (flag 1 above), and he will not abandon
them into the hand of their enemy." The verse is the assurance to the
righteous that opens the chapter's exhortation (20:1–2, God guards the
righteousness of those who do good; 20:4, he will be their helper in
their affliction). ሙጸሮሙ stands between ኵሉ "all" and ወጻላእቶሙ "and
their haters", and the verse's last word is ጸሮሙ — the same stem without
the ሙ-. The 1 Meqabyan Wikisource draft covers only Ge'ez chs 1–7, so no
draft rendering of this verse exists. (Batch 15's dossier on ሉሙ in this
same verse already translated the clause "from the hand of all their
oppressors and their haters… into the hand of their enemies" in passing;
this dossier is where that reading is evidenced.)

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ነጸሮሙ, ጸሮሙ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 1M 20:3.

### Evidence

The stem is **ፀር** "inimicus, adversarius, hostis" (Dillmann n9688,
headword; 43× canon), whose entry presents the suffixed form itself:
"ኮኖሙ፡ ፀሮሙ — he became their enemy, Jes. 63,10". ፀሮሙ stands 59× in
canon and 13× in this corpus (null-gloss, route `segmentation`), and the
exact phrase of our verse stands whole elsewhere in the corpus: "ከመ
ያድኅንዎሙ እምእደ ኵሉ ፀሮሙ — that he might save them from the hand of all
their enemies, 2M 4:3" — same verb, same እምእደ ኵሉ, same suffixed noun.
The verse's own last word ጸሮሙ is that form written with ጸ for ፀ, a
proven fold of this witness (batch 22's fold list). What separates our
form from ጸሮሙ is the prefixed ሙ- alone, for which no mechanism is on
record — no Ge'ez particle, prefix or enclitic ሙ- is attested in the
sources used here, the same gap that holds batch 22's ሙኮኑ. Two
mechanisms suggest themselves and neither is proven: an intrusive ሙ-
(the መጽሑፍ shape, batch 22 item 2), or a redivision ኵሉ + ሙጸሮሙ =
ኵሉሙ + ጸሮሙ ("from the hand of all of them — their enemy and their
haters…"), where ኵሉሙ is a real corpus form (1 token, 1M 15:13, glossed
by segmentation) but canon knows only ኵሎሙ (821×), and the apposition
syntax is the more awkward of the two readings. The bulk run's other
target, ነጸሮሙ (1× canon, no lexicon entry), presupposes a ነጸረ
"look" parse that does not construe after እምእደ ኵሉ.

### Analysis

*Attested:* the lexeme ፀር and its suffixed form ፀሮሙ (n9688; 59× canon,
13× corpus); the exact phrase እምእደ ኵሉ ፀሮሙ at 2M 4:3; the same stem
without the ሙ- as this verse's last word. *Inferred:* our form is that
suffixed noun carrying a prefixed ሙ-, or the tail of a redivision.
*Unknown:* any attestation of the ሙጸሮሙ spelling; a proven warrant for
the ሙ- or for the redivision.

**Recommendation: "their enemies" — MEDIUM, top of the band.** Lexeme,
phrase and same-verse doublet are all first-hand; what keeps it below
HIGH is the standing ሙ- gap — the difference from batch 22's held ሙኮኑ
is that there even the referent was unknown, while here the stem, the
phrase and the verse all fix the sense and only the mechanism is open.
A ruling accepts the ሙ- as written (or as a redivision — the gloss is
the same either way, and this dossier does not ask Kit to choose the
mechanism).

---

## 2. ማሕተወ — 1M 3:21 (1 token)

### Occurrence

**1M 3:21** — ወካዕበ አዘዘ ያውዕይዎሙ ቦ ማሕተወ ጹግ ወይኅርር ሥጋሆሙ ወገብሩ
ከማሁ ወይቤልዎ ቡሩካን በል አረሲስ በአምጣነ ታበዝኅ ኰንኖተነ ይበዝኅ ዕሤትነ —
"And again (flag 2) he commanded that they burn them (flag 3) with
ማሕተወ ጹግ and scorch their flesh; and they did so. And the blessed ones
(flag 4) said to him: Speak, Aresis — in proportion as you multiply
(flag 5) our punishment, our reward will multiply." The verse is one of
the king's escalating tortures of the three martyrs (3:20, crucifixion
and reopened wounds; 3:22, wild beasts). ማሕተወ stands as the instrument
of the burning, before ጹግ (flag 6). The Wikisource draft at 1M 3:21
renders: "And he commanded that they be burned with a torch lamp and
that their flesh be charred" — the draft reads the phrase as a
torch/lamp instrument, corroborating the sense below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ማሕተተ, ማሕተት, ባሕተወ,
አሕተወ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 3:21.

### Evidence

Dillmann n4592: headword **ማኅቶት**, "subst., **etiam ማኅትው፡ et ማኅተው**
(Deg.; Lud.), fem. et m., Pl. መኃትው፡ … **lucerna, lampas**, λύχνος"
(Ex. 30,8; Matth. 5,15; 6,22; Luc. 11,36 al.), "fax, taeda (λαμπάς):
**መኃትወ፡ ጽጕ** — Joh. 18,3; Jud. 15,4; Job 41,10; Dan. 10,6" — the
entry presents both the ማኅተው variant spelling and the construct-before-
a-second-noun phrase shape our verse shows. Canon: ማኅቶት 19×, ማሕቶት
1×, መኃትወ 6×; the ሕ-spelling of the stem stands in this corpus itself —
በማሕቶተ ጥበቡ "with the lamp of his wisdom" (1M 11:4) and ለማሕቶተ ቅድሳት
"for the lamp of the sanctuary" (2M 4:19), both already glossed from
n4592 by segmentation. Our form differs from the presented variant
ማኅተው in the guttural (ሕ for ኅ) and the final vowel order (ወ for ው);
from the construct plural መኃትወ in the first two syllables. The bulk
run's rivals fail on sense: ማሕተት (n796) is "testimonium… testis", and
"burn them with a witness" does not construe; ባሕተወ (n3842) is "solum
esse, separatum esse", a verb, not an instrument; አሕተወ (1× canon, no
entry) belongs to the same kindling root (ኀተወ, n4589: "accendi,
accensum ardere et lucere, de lucerna") and supports the family rather
than rivalling it. The following ጹግ is the torch homograph of flag 6 —
on the draft's reading the phrase is a lamp/torch instrument; what
ጹግ contributes beyond that (genitive of material, apposition, or the
ጽጕ of the Joh. 18,3 phrase miswritten) is not settled here, and the
recommendation covers ማሕተወ only.

### Analysis

*Attested:* the lexeme and its lamp/torch senses (n4592, headword); the
ማኅተው variant presented in the entry; the construct phrase shape
መኃትወ + noun in the entry's own citations; the ሕ-spelling of the stem
in this corpus (1M 11:4; 2M 4:19); the draft's torch-lamp reading of
this token. *Inferred:* our form is that lexeme in construct shape
before ጹግ, with the guttural and final vowel written as this witness
writes them. *Unknown:* any attestation of the ማሕተወ spelling itself;
the exact contribution of ጹግ in the phrase.

**Recommendation: "a lamp / torch (of)" — MEDIUM, top of the band.**
Lexeme, variant, phrase shape and verse are first-hand and the formal
rivals are excluded above; what keeps it below HIGH is that the form as
spelled is attested nowhere and stands two letters from the presented
variant — the መተሕተ shape (batch 20), not a unique one-edit target. A
ruling accepts the spelling as written.

---

## 3. ማርያኒሆሙ — 3M 1:13 (1 token)

### Occurrence

**3M 1:13** — ወይትናገሩ ወይሁብዎሙ ትእምርተ ለቢጾሙ ወአቀድሞሙ ወእከውን
ትእም ርተ በከመ ነገርዎሙ እሙንቱ ማርያኒሆሙ — "And they speak (flag 7) and
give a sign (flag 8) to their companion, and I go before them and will
be a sign, as they told them: they are ማርያኒሆሙ." The verse is the
devil's account of his sign-givers (1:11–12, he dwells in them and shows
them signs in stars, clouds, fire and beasts; 1:14, people will pay
wages to magicians and say there are no experts like so-and-so, who know
prophecy). The closing clause names what these sign-givers are. The
Wikisource draft at 3M 1:13 renders "They will speak and give signs to
their companions; and just as those naysayers told them, I will go
before them and be a sign for them" — it drops the closing clause
entirely, so the draft offers no rendering of our word.

### Bulk-run record

Tokens 1; candidate: "variant of ጥርያኒሆሙ (Layer 2 target)"; missing:
"unique one-edit target exists, but a competing gentilic/name analysis
stands and the target is variant-only attested; demoted on verse check
(3M 1:13)". Refs: 3M 1:13.

### Evidence

Dillmann n1238: headword **ማሪ**, "rarius ማርያ፡ … subst., st. constr.
ማርየ፡ et ማሬ፡, **Pl. ማርያን፡, ማርያት፡, ማረይት፡** … **sacerdos ethnicus,
sacrificulus**, ἱερεύς (Gen. 41,45; 47,22; Ex. 2,16; 3,1 al.);
**hariolus, divinus, fatidicus, magus**: … ἐγγαστριμύθοι ማርያን፡ 1 Par.
10,13; ማርያን፡ ወሰብአ፡ ሰገል፡ μάγοι Χαλδαῖοι Γαζαρηνοί Dan. 5,7" — the
Leslau portion of the same row, verified by English gloss and root:
"ማሪ māri, ማርያ mārǝyā, ማርይ mārǝy (Pl. ማርያን mārǝyān…) **heathen seer,
diviner, spiritual leader of the pagans, priest of idolaters, sorcerer,
magician**". Our form is that plural with the 3mp possessive suffix:
ማርያን + -ኢሆሙ = ማርያኒሆሙ, the -አኒሆሙ shape this corpus uses
throughout (ካልዓኒሆሙ "their others", 3M 1:11, two verses earlier). The
stem stands in this corpus in the same semantic field: ወማርያን in the
idolatry list at 1M 24:5 ("እምጣዖት ወሰገል ወማርያን — from idols and
divination and diviners"), ወማርያነ at 2M 3:16 (Meqabyan removes from his
house "ኵሎ ሰገለ ወጠዖተ ወማርያነ ወመጥዓውያን ወመሰግላን — all divination and
idols and diviners and deceivers and soothsayers"), ወለማርያ at 1M 36:29.
Canon: ማሪ 3×, ማርያን 2×. The bulk run's competing analyses are both
accounted for: the "gentilic/name" reading is this lexeme itself (the
recorded segmentation target ማርያ is the entry's own rarer spelling,
not the name Mary — ማርያም/ማርያ "Maria" is n10271, a different row, and
no Mary is in this chapter's discourse); the one-edit target
ጥርያኒሆሙ is the variant spelling in Dillmann n8829 (ጥራይ "possidens,
possessor", Pl. ጥራያን: "ወአልብክሙ፡ ጥራያኒሆሙ (v. ጥርያኒሆሙ) — nec
habebitis eos possidentes eos, Hen. 14,6"), which would require a
ማ-for-ጥ consonant substitution no fold covers, where the diviner parse
requires no substitution at all and fits the sign-giving context the
possessor reading leaves idle.

### Analysis

*Attested:* the lexeme, its plural ማርያን, and both its senses (n1238,
headword, with the Leslau English verified by gloss + root); the stem
in this corpus's idolatry/divination lists; the -አኒሆሙ suffix shape.
*Inferred:* nothing beyond the parse itself — plural stem + 3mp
possessive. *Unknown:* any attestation of the whole suffixed form
ማርያኒሆሙ; the entry's suffixed citations do not include it.

**Recommendation: "their diviners (heathen seers)" — HIGH**, on
unambiguous stem + proven-affix analysis: every letter is accounted for
by a headword-presented plural and the regular possessive suffix, and
the parse is unique once the possessor rival's unwarranted consonant
substitution is stated. The diviner sense is recommended over the
entry's first sense "pagan priests" because the chapter's topic is
signs and prophecy (1:11–14) and the corpus's own lists place the stem
among divination and soothsaying; the priest alternative is disclosed,
not hidden. A ruling takes the gloss as recommended.

---

## 4. ማኀድር — 2M 16:9 (1 token)

### Occurrence

**2M 16:9** — ወእምከመ በጽሐ ጊዜሑ ለንፍሐተ ቀርን ይትነሥኡ ምውታን በጠለ
ምሕረት ዘእምኀበ እግዚአብሔር እለ ገብሩ ሠናየ ውስተ ትንሣኤ ሕይወት ወዕሤቶሙ
ገነተ ትፍሥሕት ማኀድር ለንጹሐን ዘአስተዳለወ ለኄራን ኀበ አልቦ ደዌ ወሕማም ኀበ
ኢይመውቱ እምዝ ደግመ — "And when (flag 9) the time of the trumpet-blast
arrives, the dead will rise by the dew of mercy from the LORD; those
who did good, to the resurrection of life, and their reward is the
garden of joy, ማኀድር for the pure, which he prepared (flag 10) for the
righteous, where there is no disease or suffering, where they do not
die (flag 11) again thereafter." The verse is the resurrection promise
that closes the chapter's seed-and-growth argument (16:10 turns to the
wicked). ማኀድር stands in apposition to ገነተ ትፍሥሕት "garden of joy",
before ለንጹሐን "for the pure". The Wikisource draft renders this verse
as its [10]: "their reward is the Garden of Joy that the Lord prepared
for the righteous, where there is no tribulation or disease, and which
is **the dwelling of the clean** who will never die again" —
corroborating the sense below.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ተኀድር, ነኀድር, አኀድር, የኀድር,
ይኀድር"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 2M 16:9.

### Evidence

Dillmann n4665: headword **ማኅደር**, "subst., m., rarius fem., Pl.
መኃድር፡ … **habitatio vel sedes** cujusvis generis … **domicilium,
domus, habitaculum**: ማኅደሩ፡ ለኵሉ፡ ዘሞተ፡ ምድር፡ Job 30,23; … Hen.
1,3; 38,2; 39,4 … sedes, locus vel terra habitationis Ex. 12,20;
Hen. 59,2". Canon: ማኅደር 13×, its construct ማኅደረ 32×. In this corpus
ማኅደር stands twice glossed from its own headword entry (1M 33:9;
3M 10:23) and ማኅደረ four times as "dwelling of". Our form differs from
the headword in vowel placement only — ማ-ኀ-ድ-ር against ማ-ኅ-ደ-ር, the
same consonants in the same order with the vowel orders of the middle
syllables swapped, this witness's commonest wobble. The bulk run's
targets are all verb forms of ኀደረ "dwell" (ተኀድር, የኀድር 36× canon,
etc. — the same root), none of which construes as a noun in apposition
to "garden of joy" before ለንጹሐን; the noun the slot wants is the one
the lexicon presents. The devil's "እስመ ማኅደርየ እሙንቱ — for they are my
dwelling" (3M 1:12, adjacency note above) is the same noun with the 1cs
suffix, in the headword spelling.

### Analysis

*Attested:* the lexeme and its dwelling senses (n4665, headword; 13×
canon, construct 32×); the noun in this corpus in the headword spelling;
the draft's "dwelling of the clean" for this token. *Inferred:* our form
is that noun with the middle vowel orders swapped. *Unknown:* any
attestation of the ማኀድር spelling itself.

**Recommendation: "a dwelling" — MEDIUM, top of the band.** Lexeme,
syntax and draft are first-hand and the verb-form rivals do not
construe; what keeps it below HIGH is that the spelling as written is
attested nowhere and stands two vowel-order edits from the headword —
the መተሕተ shape (batch 20), where the same distance took MEDIUM top. A
ruling accepts the spelling as written.

---

## 5. ማዕሊተ — 1M 4:10 (1 token)

### Occurrence

**1M 4:10** — ወሶበ ነቅሐ ፈርሃ ወፈቀደ ያጕይየ እማእዘንት ለማእዘንተ ቢት እስመ
መሰሎ ማዕሊተ ዘቦኡ ውስተ ቤቱ ወተማዕለዩ ሎቱ ወርዕደ ብረኪሁ ወፈርሃ እስመ
መሰሎ ዘይቀትልዎ — "And when (flag 12) he awoke, he feared (flag 13) and
wanted to flee from corner to corner of the house, for it seemed to him
ማዕሊተ of those who entered his house and rebelled against him; and his
knees trembled and he feared, for it seemed to him they would kill
him." The verse is the king's night terror after the martyrs' apparition
(4:9, they appeared standing over him with swords; 4:11, he begs them).
ማዕሊተ is what the apparition seemed to him, in construct shape before
the relative clause ዘቦኡ "who entered", and the verse's own verb
ወተማዕለዩ "and they rebelled against him" is the same root. The
Wikisource draft compresses 4:9–10 ("He thought they had entered his
house at night to commit a crime. When he woke from his slumber, he was
afraid and fled…") — its "commit a crime" gestures at the clause
without rendering our word in a way that can corroborate a gloss.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ማዕሌተ, ማዕዶተ, ማዕገተ";
missing: "no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 1M 4:10.

### Evidence

Dillmann n6934: headword **ማዕሌት**, "subst., fem. et m., **defectio a
Deo vel lege ejus**: ዐለዉ፡ ማዕሌተ፡ እኩየ፡ Jer. 8,5 … **rei publicae
conversio, rebellio, seditio, conspiratio**: ማዕሌተ፡ ሀገር፡ διαβολὴ
πόλεως Sir. 26,5; ሀገረ፡ ማዕሌት፡ πόλις ἀποστάτις 2 Esr. 4,15; …
ማዕሌተ፡ ይገብር፡ ላዕሌከ፡ አሞጽ፡ Am. 7,11" — the entry presents the
construct ማዕሌተ itself, before a noun (ሀገር) and before a verb clause
(ይገብር), the two shapes our verse combines. Canon: ማዕሌተ 14×, ማዕሌት
6×; in this corpus ማዕሌት stands once (2M 1:7, "ውስተ ማዕሌት — in
rebellion", glossed from its headword entry). The denominative verb
ተማዕለየ "rebellionem facere" (n6935) cites this very passage:
"ተማዕለዩ፡ ሎቱ፡ Macc. f. 2" — the verse-mate ወተማዕለዩ is the lexicon's
own citation for the family. Our form differs from the presented
construct in one vowel order, ሊ for ሌ. The bulk run's rivals are real
constructs that do not construe: ማዕዶተ (89× canon) is "the far shore /
region beyond" (n7334, ማዕዶተ ዮርዳኖስ), and "it seemed to him a far
shore of those who entered his house" is not a reading; ማዕገተ (2×
canon) is "siege, ambush, encirclement" (n7365) — nearer in sense, but
it shares no root with the verse's own ወተማዕለዩ, where ማዕሌተ is that
verb's noun.

### Analysis

*Attested:* the lexeme, its rebellion/conspiracy senses, and its
construct form presented in the entry (n6934; 14× canon); the verb of
the same root in this verse, cited from this passage in its own entry
(n6935). *Inferred:* our form is that construct with ሊ written for ሌ.
*Unknown:* any attestation of the ማዕሊተ spelling itself.

**Recommendation: "a rebellion / conspiracy of" — MEDIUM, top of the
band.** Lexeme, construct shape and the same-verse root verb select the
reading out of the formally non-unique target set; what keeps it below
HIGH is that the selection is grammatical, not attestational — the
ሉሙ shape (batch 15, item 3), a vowel-order variant chosen by syntax.
A ruling accepts the ሊ spelling.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ሙጸሮሙ | 1M 20:3 | "their enemies" | MEDIUM, top (lexeme + exact phrase 2M 4:3 + same-verse doublet ጸሮሙ; prefixed ሙ- unexplained — cf. held ሙኮኑ) |
| 2 | ማሕተወ | 1M 3:21 | "a lamp / torch (of)" | MEDIUM, top (variant ማኅተው presented in n4592; ሕ-spelling in corpus; form itself unattested, two letters from the variant) |
| 3 | ማርያኒሆሙ | 3M 1:13 | "their diviners (heathen seers)" | HIGH (plural ማርያን presented in n1238 + proven -ኢሆሙ suffix, unique parse; possessor rival needs an unwarranted consonant substitution) |
| 4 | ማኀድር | 2M 16:9 | "a dwelling" | MEDIUM, top (headword n4665, draft "dwelling of the clean"; middle vowel orders swapped, form unattested) |
| 5 | ማዕሊተ | 1M 4:10 | "a rebellion / conspiracy of" | MEDIUM, top (construct ማዕሌተ presented in n6934; same-verse root verb ወተማዕለዩ cited from this passage n6935; ሊ for ሌ) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit
case-by-case. If all five settle as recommended: **4,051 → 4,056 forms,
12,958 → 12,963 tokens** (+5/+5). The live-error flags at the head of
this file — ወኢየኀደጎሙ (1 token, "will not abandon" wearing "hate"),
ወካዕበ (54, "and again" wearing "green monkey"), ያውዕይዎሙ (1, "burn
them" wearing "street"), ቡሩካን (7, "blessed ones" wearing
"standing-place"), ታበዝኅ (1, "you multiply" wearing "brotherhood"),
ጹግ/ወጹግ (5+7, the torch/perversity/union collision, split caveat
stated), ወይትናገሩ (1, "they speak" wearing "murmur"), ትእምርተ/ርተ
(4+1, "sign of" wearing "clear, illustrious"), ወእምከመ (7, "and when"
wearing "snow"), ዘአስተዳለወ (5, "which he prepared" wearing "hunter"),
ኢይመውቱ (1, "they do not die" wearing "sin, error"), ወሶበ (82, "and
when" wearing an epithet entry) and ፈርሃ (3, "he feared" wearing "go
to the fields") — are likewise replacement-only if Kit orders their
correction (180 tokens in all, the ጹግ split excepted as stated); none
is part of this batch's five.
