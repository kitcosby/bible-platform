# Batch 21 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 20, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 21 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 70 (batch 20, indices
65–69 — መስፍርት, መቃቢሰ, መቃብሰ, መቢይ, መተሕተ — has been presented and is
awaiting Kit's ruling; it is not re-presented here), checking every candidate
against the live layer read-only (`bible_v2.db`, `mode=ro`). No settled form,
no presented form and no standing hold intervenes: the walk lands directly on
indices 70–74 — መነብርት, መንብረ, መንደፈ, መዋዕሌክሙ, መደንግጾ — all one-token
forms, all currently null-gloss with route `unresolved` in the layer. The
standing holds ለሌሎሙ, ለታልየ and ሉብኦ are not in this stretch of the list
and were not passed. ሰበዎተ and ፈንዎቶሙ remain open questions (glossed,
flagged in batches 17 and 18), not front items. Live glossed totals verified
before the walk: **4,036 forms / 12,943 tokens** (null-gloss residue 5,240
forms / 9,351 tokens of 9,276 forms / 22,294 tokens in all) — unchanged from
batch 20's verification, as batch 20 is still unruled.

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class. None carries a recorded target in the layer (all five
rows have `target` NULL), so no recorded-target chain fires. Items 2 and 3 are
construct-shaped, but neither is an uncited construct of a display-glossed
stem: item 2's stem መንበር has a layer row with a **null** gloss (route
`dillmann_headword_ambiguous`, homograph entries n4931/n11826), and item 3's
stem መንጸፍ has no layer row at all; neither reading is recorded in the layer
as a construct, and item 3's sense is not of the "stem gloss + of" shape.
Item 4 is a suffixed form whose stem መዋዕል carries only a cross-reference
stub ("mawāʿǝl for በዓለ፡ መዋዕል፡ vid. በዓል፡", n12572), not a display gloss.
All five stay case-by-case for ruling, at the grades stated.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords; DillmannData-derived evidence
carries its CC BY-SA-NC 4.0 term; the Leslau-derived rows appended to that
table are cited by their entry number and verified by English gloss + root
context, never by OCR'd fidel); the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the Beta maṣāḥǝft
TEI in `sources/meqabyan/tei/` (single-witness transcriptions, no apparatus;
the TEI spellings of items 2, 3 and 5 agree with the grid). The Lampy study
dir's `canon_forms.json` was **not reachable** in this pass (the lampy route
refused the connection), so no canon attestation counts are cited anywhere
below — canon-frequency claims from earlier batches are not repeated as if
re-verified. The Wikisource community draft translations (CC BY-SA 4.0, via
Amharic) are cited only as sense corroboration where they render the verse at
all — they are a draft, not an authority, and their verse numbering drifts by
a unit in places (2M ch. 9: their unit 13 renders grid 9:14).

A note on the batch's shape: items 1 and 2 are the same lexeme — መንበር
"throne, seat" — in its plural (item 1, at 2M 9:14) and its construct
(item 2, at 3M 2:1), each with one vowel written otherwise than Dillmann's
house spelling. They are presented separately, as the list gives them, but
each dossier cites the other, and a ruling on one is evidence for the other.
The stem row itself (መንበር, 1 token at 1M 6:19) is still null-gloss in the
layer, held by the homograph ambiguity noted above; neither item's ruling
settles it.

---

## ⚠ Live-error flags — wrong live glosses on verse-mate forms (verified read-only)

Seven forms, 10 tokens in all, spread over four of the five items' verses
(item 2's verse is clean). Every row below was re-read from the live DB in
this pass; all carry non-null glosses, so any correction Kit orders
**replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. Five are the recurring
citation-word class: the form merely *occurs inside* the entry whose text it
wears (each such row's own evidence says so: "form occurs in Dillmann entry …
only"). Two are segmentation/fold errors of the same practical shape: the
parse landed on a wrong stem and the row wears that stem's entry. One of the
seven (flag 2) is a low-hanging-sweep error, disclosed as such.

1. **ኃያላን (1 token: 2M 9:14, item 1's verse) — "the mighty ones" wearing
   a "circuit, ambit" entry.** Its live gloss (route `dillmann_body`,
   entry n7253) is the text of **ዐውድ** "circuitus, ambitus, circulus …
   circa" — the row's evidence states the mechanism outright: "form occurs
   in Dillmann entry n7253 only" (the form occurs there in a Leslau citation
   about fallen warriors, "ኃያላን፡ ወመስተቃትላን"). The form is the plural of
   **ኀያል** "fortis, potens, validus, strenuus" (n4629: "Pl. ኀያላን"),
   written with ኃ for ኀ: "ወገፍታዒ መነብርት ኃያላን ውእቱ — and he is the
   overturner of the thrones of the mighty", the exact phrase Dillmann
   cites at n8740 from a Maccabees text ("Deus ገፍታኤ፡ መናብርተ፡ ኀያላን፡
   Macc. f. 17"). The Wikisource draft (their unit 13) renders "overturns
   the thrones of the powerful", corroborating. Counter-gloss available:
   "the mighty / powerful ones" (n4629).
2. **ወበላዕኪ (2 tokens: 2M 19:7, item 3's verse; 2M 19:8) — "and you ate"
   wearing "and in a messenger".** Its live gloss is the English display
   gloss "and in a messenger" (route `fold_dillmann`), applied by the
   low-hanging sweep of 2026-12-15 on the folded spelling ወበላእኪ
   (evidence: "folded spelling ወበላእኪ resolves in Dillmann entry n350
   (ላእኪ)"). Both occurrences are the earth-address of 2M 19, where the
   verb is በልዐ "edere, comedere" (n3794) with the 2fs suffix -ኪ, in
   strict parallel with በላዕነ "we ate": 19:7 "በላዕነ ፍሬኪ ወበላዕኪ ሥጋነ —
   we ate your fruit and you ate our flesh"; 19:8 "ወበላዕኪ እምአንጕዓ
   አዕፅምትኒ — and you ate of the marrow of our bones". A messenger cannot
   stand in either clause. This is a sweep-applied error of the same fold
   shape the sweep's own §4 corrections repaired elsewhere, disclosed here
   as such. Counter-gloss available: "and you ate" (n3794).
3. **ትብጻሕክሙ (1 token: 3M 6:7, item 4's verse) — "it reaches you"
   wearing "prayer".** Its live gloss (route `segmentation`, recorded
   target ትብጻሕ, entry n9180) is the text of **ጸሎት** "precatio, preces
   ad Deum fusae, oratio". The form is the imperfect of **በጽሐ**
   "pervenire, advenire" (n4190: "Subj. ይብጻሕ"; of time, "በጽሐት፡ ዕለተ፡
   እግዚአብሔር — the day of the Lord has come, Joel 2,1") with the 3fs
   prefix ት- (subject ዕለተ ሞትክሙ "the day of your death") and the 2mp
   object suffix -ክሙ: "እምቅድመ ትብጻሕክሙ ዕለተ ሞትክሙ — before the day of
   your death reaches you". The Wikisource draft at 3M 6:7 renders the
   clause with the day's arrival ("before the day of your death arrives"),
   corroborating. Counter-gloss available: "it reaches / comes upon you"
   (n4190).
4. **ዘኃለፈ (1 token: 3M 6:7, item 4's verse) — "that have passed" wearing
   "to be dissolved".** Its live gloss (route `segmentation`, recorded
   target ኃለፈ, entry n2989) is the text of **ተስዕረ** "dissolvi, discindi
   … solvi, aboleri, irritum fieri" — the stem ኃለፈ merely occurs inside
   that entry's citation ("ዘግብሮሙ፡ የኀልፍ፡ ወይሰዐር"). The form is ዘ +
   **ኀለፈ** "transire, praeterire" (n4433, written with ኃ for ኀ; of time
   expressly: "ኀለፈ፡ ቀሥም፡ Jer. 8,20 — the harvest is past"; "ኀለፈት፡
   ሌሊት፡ Rom. 13,12 — the night is far spent"): "መዋዕሌክሙ ዘኃለፈ — your
   days that have passed", which the next verse takes up ("ዘእንበለ ይኅልፍ
   መዋዕሊክሙ — before your days pass away", 6:8). Counter-gloss available:
   "that have passed" (n4433).
5. **ወይሰግድ (1 token: 2M 8:17, item 5's verse) — "and he bows down"
   wearing "to embrace".** Its live gloss (route `segmentation`, recorded
   target ይሰግድ, entry n733) is the text of **አሕቀፈ** "amplexum concedere
   alicui … cingere, circumdare" — ይሰግድ merely occurs inside that
   entry's citation (2 Reg. 15,5, Absalom's embrace). The form is ወ + the
   imperfect of **ሰገደ** "se prosternere … adorare, submisse venerari"
   (n3070: "Subj. ይስግድ"; "ወይሰግድ፡ ለፀሓይ — and he worships the sun" is
   cited inside the entry's own family): "ወይሰግድ ለጣዖት — and he bows
   down to idols", opening the verse's catalogue of the ruler's idolatry.
   The Wikisource draft at 2M 8:17 renders "He would bow to idols",
   corroborating. Counter-gloss available: "and he bows down / worships"
   (n3070).
6. **ወደመ (2 tokens: 2M 5:7; 2M 8:17, item 5's verse) — "and blood"
   wearing "marble".** Its live gloss (route `dillmann_body`, entry n2251)
   is the text of **ርኳም** "marmor" — the row's evidence again states
   "form occurs in Dillmann entry n2251 only" (the citation's "ወደመ፡
   ቅቱላን — and the blood of the slain"). The form is ወ + the construct of
   **ደም** "sanguis" (n7838), and both occurrences are the dietary
   prohibition: 2M 8:17 "ወይበልዕ ማውታ ወደመ ወብትከ — and he eats carrion
   and blood and the strangled"; 2M 5:7 "ወኢይበልዑ ኵሎ ማውታ ወደመ ወብልዓ
   አርዌ ወብትከ — and they shall not eat any carrion, or blood, or the
   tearing of beasts, or the strangled". Counter-gloss available: "and
   blood" (n7838).
7. **ወመዓት (2 tokens: 2M 8:17, item 5's verse; 3M 1:10) — "and wrath"
   wearing "to be slothful".** Its live gloss (route `dillmann_body`,
   entry n55) is the text of **ተሀከየ** "segnitiae vel desidiae deditum
   esse; segnem, pigrum, otiosum, tardum esse" — the form occurs inside a
   Leslau citation appended to that entry ("ኀበ፡ ቍጥዓ፡ ወመዓት — to anger
   and wrath"), and the row's evidence states "form occurs in Dillmann
   entry n55 only". The form is ወ + **መዓት** "ira (furor, aestus), ὀργή,
   θυμός" (n1522, headword መዐት "vel መዓት"): 2M 8:17 "ዘእንበለ ፍትሕ ወመዓት
   ወቍጥዓ — without justice, but with wrath and anger" (the pair መዓት /
   ቍጥዓ is Dillmann's own collocation, Sir. 27,30, cited at n1522);
   3M 1:10 lists it among the sins shown to the tempted. Counter-gloss
   available: "and wrath" (n1522).

Adjacency notes (unglossed verse-mates and near forms, not flags): አሐዜ
(2M 9:14, item 1's verse — "the taker/holder" of the kings' authority, the
verse's first predicate, still null-gloss); መንበረ "throne of" in the
Dillmann spelling (5 tokens: 1M 6:19; 1M 6:25; 2M 14:24; 3M 1:20; 3M 4:4 —
item 2's lexeme in its cited construct spelling, itself still unglossed and
awaiting the walk; a ruling on item 2 does not settle it, and it is not
recorded as item 2's target or vice versa); መዋዕሊክሙ (3M 6:8, the verse
after item 4 — item 4's own word in the Dillmann spelling, null-gloss with
route `segmentation` and recorded target መዋዕሊከ; a ruling on item 4 does
not cascade to it, as neither form records the other as target); መዋዕል
"days" (7 tokens, wearing only the n12572 cross-reference stub noted in the
class check — the stub is not wrong, merely not a display gloss, so it is
not flagged; item 4's dossier rests on the lexeme's use, not on that row).

---

## 1. መነብርት — 2M 9:14 (1 token)

### Occurrence

**2M 9:14** — አሐዜ ሥልጣነ ነገሥተ ውእቱ ወገፍታዒ መነብርት ኃያላን ውእቱ — "He is
the holder of the authority of kings, and he is the overturner of the
መነብርት of the mighty." The verse stands in a doxology of God's reversals
(9:13, nothing is hidden from his eyes; 9:15, he raises the lowly and the
fallen). መነብርት is the object of ወገፍታዒ "and the overturner of" — whose
live gloss, correctly, is Dillmann n8740's agent noun, citing this very
phrase from a Maccabees text (below) — and ኃያላን "of the mighty" (flag 1
above) is its genitive. The Wikisource draft (their unit 13, numbering
drifted by one in this chapter) renders: "He is the one who takes away the
authority of kings and overturns the thrones of the powerful" — the draft
reads the word as "thrones".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መናብርት, መዛብርት, መዝብርት,
መጋብርት"; missing: "no UNIQUE one-edit target (Route F requires uniqueness);
no segmentation or root resolution". Refs: 2M 9:14.

### Evidence

Dillmann n4931: headword **መንበር**, "subst., m. et fem., **Pl. መናብርት**:
sedes i.e. sedile, sella, solium, **thronus**, cathedra, tribunal" — the
plural is presented in the stem's own entry. The plural's construct is
attested in use, and in this verse's exact phrase: n8740 **ገፍታኢ** "n. ag.
subversor, eversor: **Deus ገፍታኤ፡ መናብርተ፡ ኀያላን፡ Macc. f. 17**" — "God,
the overturner of the thrones of the mighty", from a Maccabees text; the
layer's own ወገፍታዒ row carries that entry correctly. Further plural
citations: "ያነብሮሙ፡ ለነገሥት፡ ዲበ፡ መናብርት፡ Job 12,18" (n4923);
"እገፈትእ፡ መናብርተ፡ ነገሥት — I will overturn the thrones of kings, Hagg.
2,22" (n8736). Our spelling መነብርት differs from መናብርት in one letter's
vowel order: ነ (1st order) for ና (4th order) in the second syllable; the
spelling itself is attested nowhere (Dillmann body search 0 hits). Of the
bulk run's other one-edit targets, none is a lexeme in any apposite sense
(መዛብርት, መዝብርት, መጋብርት: no Dillmann headword or body occurrence). The
near neighbour መንበርት "status, conditio; vita" (n4933) is a different
lexeme — "overturner of the *lives* of the mighty" is not what the cited
Maccabees phrase, the draft, or the kings/thrones parallelism of the verse
supports, and its spelling differs from ours by a transposition, not by the
single vowel order that separates ours from መናብርት.

### Analysis

*Attested:* the lexeme and its plural (Dillmann n4931, plural presented in
the entry); the verse's exact phrase in Dillmann's own Maccabees citation
(n8740), with the plural in construct; the draft's "thrones" reading of this
token. *Inferred:* our form is that plural with the ና vocalized ነ — the
ሐማደ shape (batch 17, item 5; batch 20, items 1 and 5: one vowel-order
wobble from the attested form, MEDIUM top), here standing in the absolute
where the citation has the construct መናብርተ, the genitive ኃያላን following
either way. *Unknown:* any attestation of the መነብርት spelling; a proven
warrant for the vocalization.

**Recommendation: "thrones" — MEDIUM, top of the band.** Lexeme, plural,
phrase and verse are all first-hand; what keeps it below HIGH is the
standing gap of this shape — the spelling as written is unattested. A ruling
accepts the ነ vocalization. Item 2 is this lexeme's construct, at 3M 2:1.

---

## 2. መንብረ — 3M 2:1 (1 token)

### Occurrence

**3M 2:1** — ወእለሰ ስዕንከ አንተ ከመ ኢዮብ ገብርየ አነ አወርሶሙ መንብረ ዚአከ በክብር
ለእለ አንተ ለእንኪ አስሕቶ መንግሥተ ሰማያት አዓሥዮሙ ይቤ እግዚአብሔር ዘኵሎ ይመልክ —
"And as for those whom you, in your powerlessness, failed to mislead, as
[with] Job my servant, I will make them inherit መንብረ ዚአከ in glory… I will
recompense them with the kingdom of heaven, says the Lord who rules all."
God is addressing the tempter (2:2 is the devil's reply): the un-misled
will inherit the tempter's own seat, in glory. መንብረ stands before ዚአከ
"your" (the possessive in its construct bond) as the object of አወርሶሙ "I
will make them inherit". The Wikisource draft at 3M 2:1 renders: "But I
shall bequeath **your throne** of lordship to those whom you failed to
mislead, like My servant Job" — the draft reads the word as "throne".

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መቃብረ, መንበረ, መንብሩ, መንክረ,
መንገረ, መንጸረ, መዝብረ, ዘንብረ"; missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution". Refs: 3M 2:1.

### Evidence

The lexeme is item 1's: **መንበር** "sedes, sella, solium, thronus" (Dillmann
n4931). Its construct in Dillmann's spelling is **መንበረ**, cited in the
entry itself ("መንበረ፡ ምስማክ፡ Herm. p. 2; 4 Reg. 18,16"; "ዘይነብር፡ ላዕለ፡
መንበረ፡ መንግሥት — who sits on the throne of the kingdom, Sir. 40,3; Luc.
1,32") and occurring five times in this corpus in that spelling (adjacency
note above), still unglossed there. Our spelling መንብረ differs from
መንበረ in one letter's vowel order: ብ (6th order) for በ (1st order) in the
third syllable; the spelling itself is attested nowhere (Dillmann body
search 0 hits; the TEI witness at 3M 2:1 writes መንብረ, agreeing with the
grid). The stem row መንበር (1M 6:19, "ዲበ ዝንቱ መንበር — on this throne") is
null-gloss in the layer, route `dillmann_headword_ambiguous` — the
homograph is the Leslau place-name row n11826 ("manbar n. pr. (place name),
for Mamre"), which is why the class check above does not treat this item as
an uncited construct of a display-glossed stem: the stem carries no display
gloss to inherit. Of the bulk run's other targets, none competes: መቃብረ
belongs to the "graves" family (batch 20, item 3), መንጸረ to no lexeme,
and the rest are unattested strings (no Dillmann headword or body hit).

### Analysis

*Attested:* the lexeme (n4931) and its construct form in Dillmann's
spelling, cited in the entry and used five times in this corpus; the
verse's sense and the draft's "your throne" reading of this token.
*Inferred:* our form is that construct with the በ vocalized ብ — the same
one-vowel-order shape as item 1. *Unknown:* any attestation of the መንብረ
spelling; a proven warrant for the vocalization.

**Recommendation: "throne / seat of" — MEDIUM, top of the band.** Lexeme,
construct and context are first-hand; only the exact vocalization is
unattested, which under the standing precedent grades MEDIUM top. A ruling
accepts the ብ vocalization — and, with item 1, settles the throne lexeme in
both its spellings at once, though neither ruling settles the stem row
መንበር or the five መንበረ tokens, which await their own turns.

---

## 3. መንደፈ — 2M 19:7 (1 token)

### Occurrence

**2M 19:7** — ወኮንኪ መንደፈ ለአብድንቲነ አንሶሰውነ ዲቤኪ ወኖምነ በውቲትኪ በላዕነ
ፍሬኪ ወበላዕኪ ሥጋነ — "And you became መንደፈ for our corpses; we walked upon
you, and we slept in your …; we ate your fruit, and you ate our flesh." The
verse is inside the address to the earth (19:6, "ወአንቲኒ ምድር — and you,
O earth"), a chain of reciprocities: we came from you and return to you;
we walked on you and slept in you; we ate your fruit and you ate our flesh
(flag 2 above). መንደፈ is the predicate of ወኮንኪ "and you became", with
ለአብድንቲነ "for our corpses" (አብድንት, plural of በድን "corpus mortuum,
cadaver", n4157). The Wikisource draft at 2M 19:7 renders: "You became a
**carpet** for our corpses; we walked upon you, and we were buried within
you. We ate your fruit, and you ate our flesh" — the draft reads the word
as a carpet/bedding.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መንደለ, መንደቀ, መንደቅ, መንደበ,
መንደብ, መንጸፈ, አንደፈ"; missing: "no UNIQUE one-edit target (Route F
requires uniqueness); no segmentation or root resolution". Refs: 2M 19:7.

### Evidence

Dillmann n5300: headword **መንጸፍ**, "subst., m. et fem., Pl. መናጽፍ፡ et
መንጸፋት፡ **stratum, lectus, stragulum**" — a bed, mattress, carpet. Its
construct **መንጸፈ** is cited in the entry, and the entry cites this
verse's exact idiom: "**እሞሙ፡ (sc. mortuorum) ይእቲ፡ ምድር፡ እምትካት፡
ወይእዜሰ፡ ኮነት፡ መንጸፈ፡ ለአብድንቲሆሙ፡ Genz. f. 74**" — "their mother is
the earth; of old, and now she has become a bed for their corpses". Our
verse is that sentence with the persons shifted: ወኮንኪ መንደፈ ለአብድንቲነ,
"you became a bed for *our* corpses". Our spelling መንደፈ differs from
መንጸፈ in one letter: ደ for ጸ in the third syllable; the spelling itself
is attested nowhere (Dillmann body search 0 hits; the TEI witness at
2M 19:7 writes መንደፈ, agreeing with the grid). Of the bulk run's other
targets, two are real strings with no claim here: መንደበ, a bare
cross-reference ("vid. sub ነደበ", n1409) into the affliction family
(ነደበ, n5142, whence መንደብ "periculum, calamitas, afflictio") — "you
became an affliction for our corpses" fits neither the idiom nor the
reciprocity chain, and the form is not that noun in any case; and መንደለ,
a Leslau denominative "wash, clean (the body)" (n13336), late and verbal.
The rest (መንደቀ, መንደቅ, አንደፈ in any apposite sense) are unattested or
belong to the shooting family (አንደፈ n5171, "telo feriri jubere"), which
the verse excludes.

### Analysis

*Attested:* the lexeme "bed, carpet" (n5300 headword), its construct form,
and the earth-as-bed-for-corpses idiom in Dillmann's own citation, word for
word but for the persons; the draft's "carpet" reading of this token.
*Inferred:* our form is that construct with ጸ written ደ — a one-letter
substitution, the batch-20 item-4 shape, here with the idiom, the draft and
the verse all pointing the one way and no attested rival surviving the
verse. *Unknown:* any attestation of the መንደፈ spelling; a proven
mechanism for the substitution.

**Recommendation: "a bed / carpet (for)" — MEDIUM, top of the band.** The
idiom is as close to a citation of the verse itself as this corpus gets,
and the draft agrees; what keeps it below HIGH is the standing gap of the
substituted-letter shape — the spelling as written is unattested. A ruling
accepts the ደ for ጸ.

---

## 4. መዋዕሌክሙ — 3M 6:7 (1 token)

### Occurrence

**3M 6:7** — አሌ ለክሙ ኃጥአን ብኩ ላዕለ ርእስክሙ እምቅድመ ትብጻሕክሙ ዕለተ ሞትክሙ
እስመ እምድኅረ ሞትክሙሰ ኢይገብዕ መዋዕሌክሙ ዘኃለፈ — "Woe to you, sinners;
weep over yourselves before the day of your death reaches you (flag 3
above), for after your death መዋዕሌክሙ that have passed (flag 4 above) will
not return." መዋዕሌክሙ is the subject of ኢይገብዕ "will not return", carrying
the relative clause ዘኃለፈ. The next verse takes the same word up in the
other spelling: 6:8 "አላ ዘእንበለ ይኅልፍ መዋዕሊክሙ ነስሑ — but repent before
your days pass away". The Wikisource draft at 3M 6:7–8 renders the warning
without isolating the word ("before the day of your death arrives"; "your
time will not return once you have died") — sense-level corroboration only.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መዋዕሊክሙ, መዋዕሌሆሙ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 3M 6:7.

### Evidence

The stem is **መዋዕል** "days" — the plural time-word of the corpus (7
tokens, e.g. 1M 6:19 "በውእቱ መዋዕል — in those days"; 2M 13:5), wearing in
the layer only the Leslau cross-reference stub n12572 (adjacency note
above); Dillmann's own text uses it throughout for "days" ("ለደኃሪ፡ መዋዕል፡
Ex. 12,10", n144; "ምሕዋረ፡ ሰሙን፡ መዋዕል — a journey of seven days, Gen.
31,23", n861). With the 2mp suffix the form is **መዋዕሊክሙ**, attested in
Dillmann's citations ("በመዋዕሊክሙ፡ Joel 1,2; Jer. 2,10 — in your days",
n6290) and used in this corpus in the very next verse (3M 6:8, adjacency
note above), where it is still null-gloss. Our spelling መዋዕሌክሙ differs
from መዋዕሊክሙ in one letter's vowel order: ሌ (5th order) for ሊ (3rd
order) before the suffix; the spelling itself is attested nowhere
(Dillmann body search 0 hits). The bulk run's other target, መዋዕሌሆሙ
"their days", is the same word with the 3mp suffix — not a rival lexeme,
and the verse's addressees are second person throughout (ለክሙ, ርእስክሙ,
ሞትክሙ), so the suffix as written, -ክሙ, is the one the verse requires.

### Analysis

*Attested:* the lexeme "days" in Dillmann's use and this corpus's; the
suffixed form መዋዕሊክሙ in Dillmann's citation and in the next verse of
this very passage. *Inferred:* our form is that suffixed form with the ሊ
vocalized ሌ — one vowel-order wobble. The doublet here is adjacent-verse,
not same-verse, so under the binding discipline it does not lift the grade
to HIGH. *Unknown:* any attestation of the መዋዕሌክሙ spelling; a proven
warrant for the vocalization.

**Recommendation: "your days" — MEDIUM, top of the band.** Lexeme, suffix
and context are certain, and the next verse spells the same word the
Dillmann way; only the exact vocalization is unattested. A ruling accepts
the ሌ vocalization. It does not settle the 6:8 spelling መዋዕሊክሙ, which
records neither this form nor any glossed target and awaits its own turn
(adjacency note above).

---

## 5. መደንግጾ — 2M 8:17 (1 token)

### Occurrence

**2M 8:17** — ወይሰግድ ለጣዖት ወይበልዕ ማውታ ወደመ ወብትከ ወዝቡሐ ለአማልክት ወአ
ልቦ ፍትሕ አላ በኵሉ ፍናዊሁ ዘእንበለ ፍትሕ ወመዓት ወቍጥዓ ወሀከክ እስመ ኮነ መደንግጾ
ለአሕዛብ እለ እምታሕተ እዴሁ ወያጌብሮሙ ግብረ በከመ ፈቀደ — "And he bows down to
idols (flag 5 above), and eats carrion and blood (flag 6) and the strangled
and what is sacrificed to gods; and he has no justice, but in all his ways
there is no justice, only wrath (flag 7) and anger and tumult; for he
became መደንግጾ to the peoples who are under his hand, and he exacts tribute
from them as he pleases." መደንግጾ is the predicate of ኮነ "he became", with
ለአሕዛብ "to the peoples" as its complement. The Wikisource draft at 2M 8:17
renders: "As he was **one who terrified** the people under his authority, he
would tax them exactly as he pleased" — the draft reads the word as
terrifying.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): መደንግፀ, መደንግፅ"; missing: "no
UNIQUE one-edit target (Route F requires uniqueness); no segmentation or
root resolution". Refs: 2M 8:17.

### Evidence

Dillmann n8089: headword **መደንግፅ**, "part., fem. መደንግፅት፡
**obstupefaciens, perterrefaciens, stupendus, horribilis, terribilis**" —
terrifying, horrible, terrible; of persons in authority expressly:
"መኳንንተ፡ ምድር፡ መደንግፃን፡ Sap. 8,15 — the rulers of the earth, terrible
ones" (plural መደንግፃን, also Jud. 9,4). The bulk run's two targets are
this one lexeme: the absolute መደንግፅ and its construct/accusative
መደንግፀ. Our spelling መደንግጾ differs from መደንግፀ in the final letter's
vowel order: ጾ (7th order) for ፀ (4th order); it is attested nowhere
(Dillmann body search 0 hits; the TEI witness at 2M 8:17 writes መደንግጾ,
agreeing with the grid). The -ኦ final admits two parses, and the dossier
does not hide the fork: (a) the participle in a vocalization variant of
its accusative/predicate form, "he became terrifying to the peoples" —
the draft's reading; (b) the noun of terror with the 3ms suffix -ኦ, "he
became his terror / a terror of him to the peoples". The two parses
diverge in morphology but converge in sense: under either, the ruler is
the terror of the peoples under his hand, and the recommended gloss is
worded to cover the convergence without asserting the parse.

### Analysis

*Attested:* the lexeme and its gloss (n8089 headword), including its use of
terrible rulers (Sap. 8,15); the verse's sense and the draft's "one who
terrified" reading of this token. *Inferred:* our form is that lexeme with
the final ፀ vocalized ጾ, or with the -ኦ suffix — either way the same
lexeme in the same predicate. *Unknown:* any attestation of the መደንግጾ
spelling; which of the two parses the witness intends.

**Recommendation: "terrifying / a terror" — MEDIUM.** Lexeme, gloss and
context are first-hand, and the fork is disclosed with its exact
consequence: it changes the parse a ruling records, not the sense a reader
receives. The grade sits below the top of the band, unlike items 1–4,
because the final -ኦ is not a mere internal vowel wobble — it carries a
genuine second parse, and a ruling should be made knowing that. If Kit
prefers the participle parse recorded, the gloss stands as "terrifying";
if the suffixed-noun parse, as "a terror (of him)"; the recommendation
above is the wording that survives either choice.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | መነብርት | 2M 9:14 | "thrones" | MEDIUM (top of band; plural መናብርት presented at n4931, exact phrase cited n8740, ነ/ና vowel order) |
| 2 | መንብረ | 3M 2:1 | "throne / seat of" | MEDIUM (top of band; construct መንበረ cited at n4931, ብ/በ vowel order; stem row null-gloss, so no class approval) |
| 3 | መንደፈ | 2M 19:7 | "a bed / carpet (for)" | MEDIUM (top of band; construct መንጸፈ n5300, earth-as-bed-for-corpses idiom cited in the entry, ደ for ጸ) |
| 4 | መዋዕሌክሙ | 3M 6:7 | "your days" | MEDIUM (top of band; መዋዕሊክሙ cited n6290 and used at 6:8, ሌ/ሊ vowel order; adjacent-verse doublet, not same-verse) |
| 5 | መደንግጾ | 2M 8:17 | "terrifying / a terror" | MEDIUM (lexeme መደንግፅ n8089; final -ኦ forked between participle vocalization and 3ms suffix, sense convergent) |

No item is HIGH and no item is an honest hold: all five carry a
recommendation, four of them at the top of the MEDIUM band, where the
lexeme is certain and only the witness's spelling of it is unattested.
Item 5 is the batch's one disclosed fork, morphological rather than
semantic, and is flagged as such in its dossier. None falls in a
class-approved category, so all five come to Kit case-by-case. If all five
settle as recommended: **4,036 → 4,041 forms, 12,943 → 12,948 tokens**
(+5/+5; every batch form is one token with a null gloss) — the same
arithmetic batch 20 carries, the two batches being independent until ruled.
The live-error flags at the head of this file — ኃያላን (1 token, "the mighty
ones" wearing "circuit"), ወበላዕኪ (2, "and you ate" wearing "and in a
messenger", a disclosed sweep error), ትብጻሕክሙ (1, "it reaches you"
wearing "prayer"), ዘኃለፈ (1, "that have passed" wearing "to be dissolved"),
ወይሰግድ (1, "and he bows down" wearing "to embrace"), ወደመ (2, "and blood"
wearing "marble") and ወመዓት (2, "and wrath" wearing "to be slothful") —
are likewise replacement-only if Kit orders their correction (10 tokens in
all); none is part of this batch's five.
