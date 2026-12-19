# Carve-out resolution dossier — the seven held Meqabyan gloss items

Prepared 2026-12-19 under Kit's expanded-canon instruction (same day). Sources
worked, in weight order: the project Dillmann CSV (13,731 entries; its
`latin_gloss` column carries the full entry bodies, i.e. the digitized 1865
*Lexicon Linguae Aethiopicae* text plus the marked modern supplement rows);
whole-text grep of those bodies for each held form; Beta maṣāḥǝft / TraCES
(the TraCES lexicon is the same Dillmann text, enlarged — checked via its
project description and lemma coverage; the betamasaheft.eu Dillmann web app
itself was unreachable from this machine, a network error, so no claim below
rests on it); Wiktionary (entries probed directly); SEDonline (Militarev /
Kogan — its Ge'ez words are keyed to CDG pages, so it can add cognates but
cannot substitute for the CDG, which is not yet in hand; the library request
is pending). Leslau CDG claims are marked PENDING wherever they would be
load-bearing. Nothing in this dossier is applied; Kit rules on each item.

Live-row states below were read from `meqabyan_gloss` on 2026-12-19;
verse texts are reconstructed from `meqabyan_words`.

---

## 1. ድሞፀ (1M 14:16) — the doubled noun

**Live row:** unresolved, gloss NULL, 1 token.

**Verse (1M 14:16):** ወይቤሎ ሙሴ ለኢያሱ አኩ ድምፀ ድሞፀ ፀባዒት አላ ድምፀ ፋህሉ ለወይን —
"And Moses said to Joshua: it is not the sound of ድሞፀ of hosts, but the
sound of revelry over wine." The verse retells Ex 32:17–18; the verse before
(14:15) has ድምፀ ፀባዒት, "the sound of hosts," and ድምፀ occurs twice more in
this verse itself.

**The fork (batch 76, item 9):** ድሞፀ is recommended as this text's spelling
of ድምፀ, "sound of" — but the phrase then reads "sound of sound of hosts."
Does the doubled rendering stand?

**Canon findings:**
- Dillmann n7889 (ድምፅ): "sonus, sonitus — sound, noise"; of a multitude the
  entry cites Ex 32:17 and Ex 32:18 expressly — the very passage retold here.
  ድምፀ (construct) is glossed "sound of" in the layer from this entry (HIGH,
  low-hanging sweep 2026-12-15).
- Whole-text grep of the Dillmann bodies: ድሞፀ occurs nowhere — no headword,
  no citation. The form itself is unattested in Dillmann.
- Wiktionary: no entry for ድሞፀ (probed 2026-12-19, 404). Its Ge'ez coverage
  holds ድምጽ only as an Amharic entry ("voice, sound"), not a Ge'ez lemma.
- TraCES / Beta maṣāḥǝft: no additional lemma; the project's TEI witness is
  the only attestation of the spelling.
- Of the bulk run's one-edit set (ድሕፀ, ድምፀ, ድሞት, ድኅፀ, ድንፀ), ድምፀ is the
  only lexicon-attested form that fits a sound context — the target is unique.

**Recommendation:** gloss **"sound of"**, grade **MEDIUM**. The doubling is
the text's own, not an artefact of the gloss: the verse already sets ድምፀ
and ድሞፀ side by side, and any non-doubling rendering would have to invent a
second lexeme no source attests. The expanded canon did **not** move this
item beyond batch 76 — the form remains unattested everywhere checked, and
the grade stays MEDIUM for exactly that reason. A second manuscript witness
of 1M 14:16, or Leslau CDG s.v. ድምፅ, remains the named missing evidence.

---

## 2. ይትሊዓል (1M 6:35) and its target ይትሌዓል — the entry-dump pair

**Live rows:** both wear the n13426 supplement dump for the noun ምጥቀት
("height") as their gloss text. ይትሊዓል: route kit_ruling_variant (Kit's bulk
layer), 1 token. ይትሌዓል: route dillmann_body, 3 tokens.

**Verse (1M 6:35):** …ቤተ ዳዊትሰ ኀበ ይትሊዓል የሐውር ወቤተ ሳኦልሰ ኀበ ይቲሐት የሐውር —
"the house of David goes on toward rising, and the house of Saul goes on
toward sinking" (the 2 Sam 3:1 motif: David's house waxes, Saul's wanes).
ይትሊዓል stands in exact antonym parallel to ይቲሐት, "goes down."

**The fork (batch 74, open question 1):** the dump text is a modern-dictionary
entry for a noun, not a brief for this verb; its embedded citation shows the
sense ("Il s'élève au-dessus de nous comme la hauteur du ciel" — BNFet535,
inside n13426), but batch 74 verified no clean Dillmann brief for the verb,
and one of the two rows is Kit's own variant ruling. What should the settled
gloss and evidence be?

**Canon findings — this item MOVED:**
- Dillmann **n411 (ተልዕለ)**, the derived-stem entry, expressly paradigms the
  verb: perfect ተለዐለ (III,2), **imperfect ይትሌዐል**, subjunctive ይትለዐል,
  infinitive ተልዕሎ(ት); glossed "pass. et refl.: se efferre, efferri, tolli,
  extolli, exaltari — to raise oneself, be raised, be exalted," with the
  comparative sense "altiorem, excelsum, exaltatum esse" and the
  progress sense "efferri, augeri, proficere" (citing Gen 26:13 — the
  waxing-stronger sense our verse needs). Batch 74's "no clean Dillmann
  brief verified" is superseded: the brief was in the CSV all along, under
  the stem entry rather than under the noun the dump came from.
- n13426's citation (ይትሌዓል እምኔነ ከመ ምጥቀተ ሰማይ, BNFet535) remains a valid
  supporting example of the form in use, and belongs in the evidence field,
  not in the gloss field.
- ይትሊዓል itself: whole-text grep — no occurrence in Dillmann. It is the
  vowel-order variant of ይትሌዓል (as the bulk layer already ruled), its
  target is unique, and the in-verse antonym (ይቲሐት) plus the n411
  "proficere" sense fix the reading in 1M 6:35.

**Recommendation:** both rows take the brief **"is exalted, rises"**, with
the dump removed from the gloss field on both.
- ይትሌዓል: grade **HIGH** — the form is attested in its own stem's paradigm
  with gloss (Dillmann n411).
- ይትሊዓል: grade **MEDIUM** (top) — variant spelling, unattested itself;
  unique one-edit target + fixed in-verse parallel. In evidence, note the
  1M 6:35 nuance: with የሐውር, "goes on rising," i.e. grows ever stronger.
Evidence on both rows should cite n411 first and the n13426 BNFet535
citation second.

---

## 3. ሰብልያኖስ (1M 17:3; 2M 9:2; 3M 1:1) — transliteration or identification

**Live row:** gloss is the n10412 entry text ", ሰብልዮስ፡, ሰብልያኖስ፡ Sabellius.",
route dillmann_body (target ሰባልዮስ), 3 tokens, proper_name flag 0.

**Verses:** 1M 17:3 — "በከመ መሀሮሙ አቡሆሙ ሰብልያኖስ — as their father
Seblyanos taught them"; 2M 9:2 — "መምህርከ ሰብልያኖስ ዘአግብኦ ዲበ ርእሱ ኃጢአተ ኵሉ
ዓለም በእንተ ዘአስሐቶ ለአቡነ አዳም — your teacher Seblyanos, who drew on his own
head the sin of the whole world, because he deceived our father Adam";
3M 1:1 — "ሰብልያኖስ ዘይጻረራ ለፍኖተ ፈጣሪሁ — Seblyanos, who opposes the way of
his Creator."

**The fork (batch 79, open question a):** Dillmann's entry identifies the
name as "Sabellius." Kit's name ruling (2026-12-19): a transliteration is
sufficient where no translation is available, with a parenthetical literal
meaning only where a lexicon states one. Keep the identification, or replace
with the transliteration "Seblyanos"?

**Canon findings:**
- Dillmann n10412 (ሰባልዮስ) expressly lists ሰብልያኖስ among its variant
  spellings and equates the name with "Sabellius." That is an identification
  of the borrowed *name* — the entry gives no literal meaning for it, so
  under Kit's ruling no parenthetical is licensed.
- The narrative figure is not the third-century heresiarch: in 2M/3M he is
  the tempter who deceived Adam, a fallen-angel figure; in 1M a legendary
  apostate teacher-king. "Sabellius" in the gloss field asserts an identity
  the text does not make.
- The shipped Wikisource ingest (PR #86 records, 2026-12-19) already uses
  "Seblyanos" at 2M 9:2 and 3M 1:1 under Kit's name ruling; the
  Wikisource-derived English at 2M 9 likewise renders "Seblyanos." Leaving
  "Sabellius" in the gloss layer would put the project's two layers at odds.
- Wiktionary: no entry for ሰብልያኖስ (probed 2026-12-19, 404). TraCES adds
  no lemma. SEDonline: no entry under this name (it is a Greek loan-name,
  not a Semitic root).

**Recommendation:** gloss **"Seblyanos"**, proper name, grade **HIGH** for
the reading itself (the form is attested in Dillmann's own variant list,
n10412). The evidence field should preserve Dillmann's identification
verbatim ("Dillmann n10412 lists ሰብልያኖስ among the spellings of
ሰባልዮስ, 'Sabellius'") so the identification is on record without standing
as the gloss. This follows Kit's name ruling and matches the ingest layer.

---

## 4. አመክሮ + ዱኒ (3M 7:2) — the entangled pair (one section, by instruction)

**Live rows:** አመክሮ wears the n13135 entry text (አስተሓይጾ, "sharp
observation") via dillmann_body, 1 token. ዱኒ: unresolved, gloss NULL,
1 token.

**Verse (3M 7:2):** ወካዕበ ይቤ አመክሮ ዱኒ ፀባዒት አንሰ ቦቱ ተወከልኩ አሐተ ሰአልክዎ
ለእግዚአብሔር — David speech paraphrasing Ps 27:3–4 (LXX 26:3–4): "… hosts;
as for me, I have trusted in him; one thing I have asked of the Lord." The
clause አመክሮ ዱኒ ፀባዒት occupies the psalm's encamping-host slot ("if a host
encamp against me"); the Wikisource community draft renders the whole
clause "If warriors surround me," with no separable equivalent for either
word.

**The forks (batch 76, item 6 and open question c):** አመክሮ's natural lexeme
is አመከረ II,2 (n1439, "explorare, examinare, probare, tentare"), giving
"he tested him" — but no testing verb stands in the psalm slot. ዱኒ has no
attestation anywhere. The two stand or fall together; neither can be glossed
honestly while the other's reading is unknown.

**Canon findings:**
- አመክሮ *the form* is attested in Dillmann's cited corpus, twice over:
  (i) n1439's paradigm citations include አመክሮሙ, "he tested them" (Dan
  1:12; Jud 7:4) — the perfect with object suffix; (ii) the BNFet110 text
  quoted inside n13135 uses the bare form as a **verbal noun**: "እምድኅረ
  አመክሮ ወአስተሓይጾ — after examination and sharp observation," and "ምንት
  ውእቱ ዝንቱ አመክሮ ወአስተሓይጾ — what is this examination and observation?"
  So the form is real, and its attested values are "he tested him/them"
  (perfect) and "testing, examination" (verbal noun). Neither value fits
  the 3M 7:2 slot: the clause has no object for a testing verb, and
  "examination of ዱኒ of hosts" construes nothing.
- ዱኒ: whole-text grep of the Dillmann bodies returns eleven hits — every
  one is the enclitic suffix -ኒ ("me") on another verb (ይምዕዱኒ, ሮዱኒ,
  ክሕዱኒ, ኬዱኒ, ገደገዱኒ, ስዱኒ …). No headword ዱን, ደኒ, ዲኒ, or ድን exists.
  Wiktionary: no entry (probed, 404). SEDonline: no Ge'ez root *dwn/*dn
  with a value that could fill the slot. TraCES: no added lemma. The form
  remains unattested in every canon source checked; a corruption or a
  witness variant cannot be excluded, and no reading can be verified.
- The Ge'ez Psalter's own wording of Ps 26:3 was not retrieved in this
  pass, so the slot analysis rests on the LXX/Hebrew sense and the
  Wikisource draft, as batch 76 already documented — stated plainly so the
  gap is on record.

**Recommendation:** **HOLD the pair** — the expanded canon clarified
አመክሮ's attestation but did **not** resolve the pair, and glossing either
form alone would strand the other and misstate the clause. If Kit prefers a
partial step, the only defensible one is አመክሮ → "testing, examination"
(verbal noun, n13135 citation) at MEDIUM, with ዱኒ left held — this dossier
recommends against it, because in this verse that gloss would be a label,
not a reading. Missing evidence, named: Leslau CDG s.v. ዱኒ and s.v.
አመከረ (PENDING, library request in), or a second witness reading of
3M 7:2.

---

## 5. ኢነምር (2M 20:4) — the elided spelling, and the person fork

**Live row (as read 2026-12-19):** gloss "we do not know", route kit_ruling,
evidence citing a batch-61-flags correction. Per the anomaly disclosure
recorded earlier today (a transient "we do not know" seen during the merged
apply's read-back window, later reverted), this row is treated here as
**not settled**; the batch-76 question stands open.

**Verse (2M 20:4):** ወአነ ኢነምር ፍኖቶ ለኀበ ይወስዱነ — "and I, ኢነምር, [do not
know] the way to where they take me." The next clauses give the parallels:
ኢነአምሮሙ (same verse series, gloss NULL, segmentation) and ኢነሰምዕ, "we do
not hear" (Kit ruling); the sister flag ኢተአምሩ was resolved to "do not
know" under Kit's batch-61 correction.

**The fork (batch 76, open question a):** the sense is fixed by the verse's
own negative series and the know-stem family, but the spelling ኢነምር — for
expected ኢነአምር — has no entry backing anywhere in Dillmann, and unlike
batch 61's item there is no attested doublet in the verse to carry it. Does
Kit accept the gloss on parallel + family evidence alone? A second,
smaller fork rides with it: **person**. The clause's speaker is singular
(ወአነ, "and I"), and batch 76 read the parallels as 1sg in context; the
transient wording was "we do not know" (the ነ- prefix is strictly 1pl).

**Canon findings:**
- Dillmann n5446 (አእመረ II,1): "cognoscere, nosse, scire — to know,
  perceive"; n5445 (አመረ I,2) and n5447 (አእመረ II,2) are the show/indicate
  side of the family; n5454 (አእምሮ) is the noun "cognitio." The know-stem
  behind the verse's series is አእመረ, and ኢነአምር is its regular negative
  1pl imperfect — the spelling ኢነአምሮሙ in the same verse proves the
  unelided shape in this very text.
- Whole-text grep: ኢነምር occurs nowhere in Dillmann — no attestation of
  the elided spelling (loss of አ after ነ) in any cited text. Wiktionary,
  TraCES, SEDonline: nothing for the form.
- The elision target is unique: no other stem yields a candidate, and the
  worn segmentation gloss it replaces (ነምር, n4793, "pardus — leopard") is
  impossible in the clause.

**Recommendation:** gloss **"I do not know"**, grade **MEDIUM** — unique
elision target (ኢነአምር, of አእመረ n5446), the unelided sister form in the
same verse, and the ruled parallels fix the sense; the spelling itself is
unattested, which caps the grade. Kit's word is needed on the person: this
dossier recommends 1sg "I do not know" on the verse's own evidence (the
speaker is አነ and speaks in the first person throughout 20:4–5), against
the strict-morphology 1pl "we do not know" that the transient wording wore.
If Kit prefers the layer's person-neutral habit (cf. ኢተአምሩ → "do not
know"), "do not know" is the fallback wording. Leslau CDG s.v. አእመረ
remains PENDING but is not load-bearing for the sense.

---

## 6. ሐደሶ (1M 8:21) — renewal, not old age

**Live row:** gloss is the n3808 entry text (ብልየት, "vetustas, senium — old
age") via dillmann_body, 1 token.

**Verse (1M 8:21):** ወከመዝኪ ይዝቲ ዛቲ ሐደሶ ዓለም ወትንሣኤ ሙታን እስመ ዝንቱ ዓለም
ኃላፊ — "and likewise, this (is) the ሐደሶ of the world and the resurrection
of the dead, for this world is transient." The passage's own continuation
(1M 8:23) speaks of the ሐዲስ ዓለም, the new world. "Old age" inverts the
parallel.

**The fork (batch 75, item 4):** the worn entry defines ብልየት; ሐደሶ occurs
in it only as a citation member ("ሐደሶ ለቤት እምብልየቱ, F.N. 33,4"). The
counter-gloss "renewal" (stem ሐደሰ, n951) was offered at MEDIUM top, with
the limit stated: the nomen ሐደሶ is not itself a CSV headword.

**Canon findings — modest movement:**
- The F.N. citation inside n3808 is itself an attestation of the form in
  the required function: "ሐደሶ ለቤት እምብልየቱ — the renewal of a house
  from its old age" (Fetha Nagast 33,4, as cited by Dillmann). ሐደሶ there
  is the -o infinitive-noun of ሐደሰ standing in construct — the same
  formation as አእምሮ (n5454) and ተልዕሎ (n411) — and its sense is fixed by
  its own parallel (እምብልየቱ, "from its old age"), exactly as in our verse.
- The paradigm around it is complete in Dillmann: n951 ሐደሰ I,2 "renovare,
  redintegrare, reficere, instaurare"; n952 ተሐደሰ III,2 "novum fieri,
  renovari"; n953 አስተሐደሰ IV,2 "renovare"; n955 ሕዳሴ "renovatio" (the
  abstract noun); n954 ሐዲስ "novus, recens." The entry sequence 951–955
  leaves no slot for a competing ሐደሶ headword with another sense.
- Wiktionary: ሐዲስ has an entry ("new"); ሐደሶ has none. SEDonline /
  TraCES: nothing beyond Dillmann for this form.

**Recommendation:** gloss **"renewal"**, grade **MEDIUM** (top). The
evidence is stronger than batch 75 stated — the form is attested as a noun
in Dillmann's own corpus citation, in the same construct-and-parallel
shape as 1M 8:21 — but no headword or paradigm lists the nomen itself, so
the grade does not rise to HIGH under the project's discipline.

---

## 7. ወኢበዓረፍት (1M 22:9) — display wording only

**Live row:** gloss is the n13724 addendum text (ሰቋሪ, "piercer") via
segmentation (target ዓረፍት), 1 token.

**Verse (1M 22:9):** …ወኢያትርፍ ዘያስተአዝብ ውስተ አድባር ወኢበዓረፍት — "and he
will not leave one who urinates on the mountains, nor one on a wall" — the
tail of the 1 Kings formula (1 Kgs 14:10; 16:11; 21:21; cf. 1 Sam 25:22),
the verb and subject carried over from the preceding clause, not repeated.

**The fork (batch 76, open question d):** the substance is settled — the
lexeme is አረፍት, "wall" (Dillmann n5545: "paries, murus"), spelled here
with ዓ for አ; the segmentation ወ + ኢ + በ + ዓረፍት is compositional from
proven parts. What is Kit's is the *display wording* for an elliptical
clause: how much of the carried-over sense should the gloss show?

**Canon findings:**
- Dillmann n5833 (አስተአዘበ, "mingere") cites the formula itself with the
  lexeme spelled አረፍት: "ዘያስተአዝብ ኀበ አረፍት, 1 Reg 25:22; 1 Reg 25:34;
  3 Reg 21:21; 4 Reg 9:7–8; Macc. f. 14" — our verse's own construction,
  with the Maccabees citation (Macc. f. 14) standing behind the Meqabyan
  retelling.
- n5545 (አረፍት): "paries, τοῖχος … murus, moenia — wall." The ዓ-spelling
  ዓረፍት is unattested as a headword (the n13724 addendum's citation
  "ሰቋርያነ ዓረፍት" is a different word's entry and a false home for this
  row); ዓ/አ interchange in this text is routine.
- No other canon source adds anything: the question was never evidence,
  only wording. The expanded canon did **not** move this item, and none
  was needed.

**Recommendation:** gloss **"and not (one) on a wall"**, grade **MEDIUM**
(compositional gloss from proven parts; the formula attested at n5833; the
ዓ-spelled form itself unattested). The parenthetical "(one)" is the point
of the ruling: it carries the ellipsed subject ("one who urinates…") that
the clause borrows from ዘያስተአዝብ, so the fragment reads as the clause
means. The plainer alternative, "and not on a wall," loses that subject;
"nor on a wall" is a third option if Kit prefers the conjunction smoothed.
Kit picks the wording; the analysis does not change.

---

## Summary

| # | Item | Recommendation | Grade | Governing source |
|---|------|----------------|-------|------------------|
| 1 | ድሞፀ (1M 14:16) | "sound of" — the doubling stands (it is the text's own) | MEDIUM | Dillmann n7889 (ድምፅ, citing Ex 32:17–18); unique one-edit target |
| 2 | ይትሊዓል / ይትሌዓል (1M 6:35) | Both rows: "is exalted, rises"; dump removed from the gloss field | MEDIUM (top) / HIGH | Dillmann n411 (ተልዕለ paradigm: impf. ይትሌዐል, "exaltari… proficere"); n13426 citation demoted to evidence |
| 3 | ሰብልያኖስ (1M 17:3; 2M 9:2; 3M 1:1) | "Seblyanos" (transliteration alone; Dillmann's "Sabellius" preserved in evidence) | HIGH (reading) | Kit's name ruling 2026-12-19 + Dillmann n10412 variant list; consistency with the shipped Wikisource ingest |
| 4 | አመክሮ + ዱኒ (3M 7:2) | **HOLD both** — no gloss proposed | — | Dillmann nn1439/13135 attest አመክሮ but not in this slot; ዱኒ unattested in every source checked; Leslau CDG pending |
| 5 | ኢነምር (2M 20:4) | "I do not know" (person is Kit's call; fallback "do not know") | MEDIUM | Dillmann n5446 (አእመረ); unelided sister form ኢነአምሮሙ in the same verse; ruled parallels |
| 6 | ሐደሶ (1M 8:21) | "renewal" | MEDIUM (top) | Dillmann n3808's F.N. 33,4 citation (the form as noun, same parallel); stem n951; paradigm nn952–955 |
| 7 | ወኢበዓረፍት (1M 22:9) | "and not (one) on a wall" (wording is Kit's call) | MEDIUM | Dillmann n5545 (አረፍት) + n5833 (the formula itself); compositional segmentation |

**Where the expanded canon did not move the evidence (stated plainly):**
- ድሞፀ — no movement; the form is unattested in Dillmann's full text,
  Wiktionary, TraCES, and SEDonline alike. Recommendation rests on the
  unique-target analysis from batch 76, unchanged.
- ወኢበዓረፍት — no movement, and none was possible: the fork is display
  wording, which is a ruling, not an evidence question.
- አመክሮ + ዱኒ — partial movement only: አመክሮ's attestation is now
  precise (perfect and verbal noun, both in Dillmann citations), but
  neither value fits the verse, and ዱኒ drew a blank everywhere. The pair
  stays held for Leslau CDG or a second witness — honestly unresolved.
- ሐደሶ — modest movement: batch 75's stem-based counter-gloss is now
  backed by an attestation of the form itself in Dillmann's F.N. citation;
  grade unchanged at MEDIUM (top) because no headword lists the nomen.
- ይትሊዓል / ይትሌዓል — the one full movement: n411 supplies the clean
  Dillmann brief batch 74 could not find, and upgrades ይትሌዓል to HIGH.

**Leslau CDG status:** not in hand (Spokane Public Library purchase
request submitted 2026-12-19; ILL is the fallback). No recommendation
above depends on it except the held pair, where it is named as the
missing evidence.
