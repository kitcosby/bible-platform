# TraCES HOLD recovery dossier — (c2) + (b1), 45 rows (2026-12-19)

**STATUS — RULED + APPLIED 2026-12-19.** Kit ruled 2026-12-19 13:05 PT:
"Rule the TraCES holds as recommended." The 44 replacements below were
applied exactly as presented (40 HIGH; ነዌ and ይፈኑ MEDIUM as
recommended; ቄፋዝ on fork branch B; የአምራኒ on fork branch A), each
with its superseded gloss preserved verbatim in evidence, `gloss_lang`
la→en, and briefs recomputed (44 changed). **Item 30 ወረርሁ is HELD**
— no write; it awaits Leslau CDG or the printed Dillmann. The 2 §D
excepted `(tr.)`-only watch rows (አስተርአይዎሙ, ዘያረትዕ) received no
writes. Independent read-back: exactly the 44 planned rows changed;
detector firing 5 → 0; totals unchanged (5,055 forms / 14,861 tokens);
gates `foreign_key_check` 176,042, `quick_check` ok. Backup:
`backups/bible_v2.db.bak-pre-tracesholds-20261219210803`. Records:
GLOSS_LAYER_2026-12-14.md ("TraCES-hold recovery" follow-up) and
RULINGS_2026-12-14.md ("TraCES holds" section), both 2026-12-19.

**Class:** the 45 rows the TraCES-tail investigation
(`TRACES_TAIL_INVESTIGATION_2026-12-19.md` §4–§5) held out of the
DEMOTE ruling for a 5b-style per-form recovery: (c2) 5 rows / 6 tokens
whose head lacks the identification, and (b1) 40 rows / 53 tokens with
no `||` split point. Plus, in §D, the 2 expressly-excepted `(tr.)`-only
watch rows. **Prepared as a pre-check; Kit has not yet ruled** on the
investigation's shape or on anything proposed here. No DB writes were
made for this dossier; every count and gloss state below was read from
the live `bible_v2.db` (`meqabyan_gloss`, read-only) on 2026-12-19 and
reconciles with `traces_investigation_data.json` with no drift
(membership re-derived in `build_traces_plan.py`; totals unchanged at
5,055 glossed forms / 14,861 tokens).

**Treatment proposed for every recovered row** (the class-5b /
ይትሊዓል pattern): the candidate gloss is set as the gloss
(`gloss_lang` `la`→`en`), the entire superseded gloss text is demoted
verbatim to evidence as a dated pure append, and `gloss_brief` is
recomputed via the v1→v2→v3 chain. No other column changes
(`proper_name` flags untouched). Totals cannot move: all 47 rows
already carry non-NULL glosses.

**Grades** use the layer's discipline: HIGH only on lexicon attestation
for the form itself, unambiguous stem + proven-affix analysis, a
same-verse doublet, a unique one-edit variant, or widened attestation
with unambiguous sense. Context-only inference caps at MEDIUM.
Nothing is guessed; the one form that meets no grade is held with its
missing source named.

## Two corrections to the investigation, found in this pass

1. **ተአምሪሁ (c2) is not "church."** The investigation (§4) read the
   head's *ecclesia* as the form's identification, garbled but present.
   The stored text is the supplement entry for አቅሌስያ (n5595); ተአምሪሁ
   occurs in it only inside the cited example, where it is translated
   "i miracoli del Padre nostro" — the form is ተአምር + ሁ, "his
   miracles," which is also what its sole occurrence (2M 16:14) and
   the book-94 English require. Bare demotion would have left a wrong
   identification standing, not merely a garbled one. Item 3 below.
2. **በኃይሉ was not a class-5b exclusion.** The investigation (§5)
   calls it "already one of the 17 5b exclusions"; the class-5
   manifest's 17 exclusions contain በኃይል (5b item 2, ruled and
   applied), not በኃይሉ. The row is untouched by any earlier apply —
   which the disjointness check in `build_traces_plan.py` confirms
   mechanically (zero overlap with the class-5/8/5b plan sets). No
   count in the investigation changes. Item 16 below.

A third, softer correction: the investigation describes (b1) as
"whole gloss is TraCES supplement text" in two flavours (name-variant
entries; TraCES-format lexical entries). Per-form checking shows
**21 of the 40 are bystander citations** — the stored text defines a
*different* headword and the form occurs only inside its examples
(በስመ inside ምፍጻም's entry, ወሰይጣንሰ inside ቢትወደድ's, ፈልሐ matched
to a military-unit homograph, and so on). The diagnosis (no split
point; do not demote) stands; the recovery route for those 21 is the
form's own stem, not extraction from the stored text.

---

## A. (c2) — head lacks the identification (5 rows / 6 tokens)

Bare demotion fails for all five for the investigation's reason: the
kept head would carry no definition (or, item 3, a wrong one).

### 1. ሞዓባውያን — 1 tok, 2M 3:19 — HIGH
- Stored gloss (57 ch): "adj. rel. || moʾabāwi Pl. ሞአባውያን፡ Moabian
  103a l. 5 (ed.)" — Dillmann n10301 (ሞአባዊ) with TraCES tail; route
  `kit_ruling_variant`, target ሞአባውያን (itself absent from the layer;
  ሞዓባዊ/ሞዓብ sit unresolved in the residue, so no settled cascade
  target exists — the recovery rests on the entry itself).
- The tail attests the plural form (ሞአባውያን, of which ሞዓባውያን is the
  recorded consonant variant) and its sense; the occurrence's English
  reads "the orders of the Moabites."
- **Candidate gloss: "Moabites"** (plural ethnonym, per the layer's
  ኤሎፍላውያን "the Philistines" pattern).

### 2. ቄፋዝ — 1 tok, 1M 19:3 — MEDIUM (fork)
- Stored gloss (252 ch): head "κεφάζ Cant. 5,11."; tail defines
  "qefāz subst. feinstes Gold … finest gold see kefās, kefāz 425a"
  and itself notes the Sawāsu explain ቅፋዝ as a place name
  (ያገር፡ ስም) from a misunderstanding of ወርቀ፡ ቅፋዝ.
- Occurrence: "ወተግኀሠ እምአቡሁ ነሢኦ ኪያሆን ውስተ ቈላአ ቄፋዝ መንገለ ዓረብ"
  — "he departed from his father, taking them into the valley of
  ቄፋዝ toward Arabia": in the verse the word functions as a place
  name, whatever its lexical origin.
- **Fork:** (A) lexical gloss **"finest gold"** — lexicon attestation
  for the form itself, but it does not fit the occurrence's syntax
  ("valley of finest gold"); (B) occurrence gloss **"Qefaz (place
  name; lexically 'finest gold')"** — transliteration per Kit's name
  ruling, with the lexical sense preserved in the gloss and the full
  entry in evidence.
- **Recommendation: (B) at MEDIUM.** The fork is genuine and named;
  ruling (A) flips only this row.

### 3. ተአምሪሁ — 1 tok, 2M 16:14 — HIGH
- Stored gloss (364 ch) is the አቅሌስያ entry (n5595, "church");
  ተአምሪሁ is a bystander in its cited example, translated there
  "i miracoli del Padre nostro" (see correction 1 above).
- Form = ተአምር + ሁ. Dillmann n5457 (ትእምርት) gives Pl. ተኣምር
  "crebro ተአምር scriptum," used for the singular, senses sign /
  portent / miracle. Occurrence: "ያርኢ እግዚአብሔር ዕበየ ተአምሪሁ" —
  "the Lord shows the greatness of His miracles" (book-94 English
  agrees verbatim).
- **Candidate gloss: "his miracles"** (stem attested in n5457 under
  this spelling + proven suffix + confirming example and occurrence).

### 4. አማሌቃውያን — 2 tok, 1M 21:2; 1M 36:1 — HIGH
- Stored gloss (140 ch): head "adj. rel."; tail "ʿamāleqāwi n. pr.
  (ethnonym) Amalekite Pl. ዓማሌቃውያን … ; Pl. አማሌቃውያን፡
  ʾamāleqāwǝyān 103 n. 25 (ed.)" — the form itself is attested in the
  tail as the plural spelling.
- Occurrences list it among David's enemies and address it in the
  vocative ("አማሌቃውያን እስመ ሀሎ እግዚአብሔር ዘይትቤቀል ላዕሌክሙ").
- **Candidate gloss: "Amalekites."**

### 5. ወአማሌቃውያን — 1 tok, 2M 1:2 — HIGH
- Same stored text as item 4; form = ወ + አማሌቃውያን. Occurrence:
  "ኤዶማውያን ወሶርያውያን ወአማሌቃውያን ምስለ ሞዓባዊ መቃብሰ" — "the Edomites
  and Syrians and Amalekites with the Moabite Meqabees" (English
  agrees). Ruled together with item 4.
- **Candidate gloss: "and the Amalekites"** (cascade on item 4).

## B. (b1) name entries — identification extractable from the stored text

For these, the stored supplement text *is* the form's own entry (or
attests the form as a variant) and carries the identification; bare
demotion fails only because there is no head to keep. Recovery =
extract the identification as the gloss, demote the whole text to
evidence. All HIGH: lexicon attestation for the form itself, with
occurrences confirming.

### 6. ማታትዩ — 1 tok, 1M 28:35 — HIGH
- Stored (115 ch): መታትያስ entry (n11822) attesting "ማታትዩ፡ matātyo"
  as a variant. Occurrence: "በእደ ማታትዩ ወደቂቁ" — "by the hand of
  Mattathias and his sons."
- **Candidate: "Mattathias."**

### 7. ምድያም — 2 tok, 1M 15:1; 1M 36:29 — HIGH
- Stored (127 ch): own headword entry n11832, "mǝdyām n. pr. (place
  name)." Occurrences: "ሰብአ ምድያም" (men of Midian, making war on
  Israel) and the idol list at 36:29.
- **Candidate: "Midian."**

### 8. ወምድያም — 1 tok, 2M 3:29 — HIGH
- Same stored text; ወ + ምድያም. Occurrence lists "ሕዝበ ኤሎፍሊ ወሞዓብ
  ወምድያም ወሶርያ ወግብፅ" (English: "Moabites, Philistines, Syrians,
  Midianites and Egyptians"). Cascade on item 7.
- **Candidate: "and Midian."**

### 9. ሴት — 1 tok, 1M 28:6 — HIGH
- Stored (127 ch): own entry n11844, "set n. pr. (personal name)
  Seth." Occurrence: "ተወልደ ሴት ጻድቅ እስመ አዳም ወለደ" — "righteous Seth
  was born, for Adam begot…"
- **Candidate: "Seth."**

### 10. ናቡከደነፆር — 1 tok, 1M 5:3 — HIGH
- Stored (159 ch): ናቡክድናጸር entry (n11874) attesting the variant
  "ናቡከደነፆር፡ nābukadanaḍor." Occurrence: the king who says "there
  is no other king besides me."
- **Candidate: "Nebuchadnezzar."**

### 11. ኖባ — 1 tok, 1M 25:9 — HIGH
- Stored (300 ch, truncated in the gloss field; full text 714 ch in
  the CSV): own entry n11416, "nobā n. pr. (ethnonym) … n. pr. (place
  name) Nubia." Occurrence: "ምስለ ኖባ ወሳባ ወኢትዮጵያ ወሕንደኬ" — with
  Noba and Saba and Ethiopia and India.
- **Candidate: "Noba (Nubia)."**

### 12. ወኖባ — 1 tok, 1M 34:9 — HIGH
- Same stored text; ወ + ኖባ, in the same geographic list. Cascade on
  item 11.
- **Candidate: "and Noba."**

### 13. አብያ — 3 tok, 1M 3:1, 3:6, 3:17 — HIGH
- Stored (84 ch): ንያ entry (n11879) attesting "አብያ፡ ʾabyā" as a
  variant — the headword is a different name, but the form itself is
  attested with its transliteration. All three occurrences name the
  first of the three martyrs: "አብያ ወሲላ ወፈንቶስ."
- **Candidate: "Abya"** (transliteration per the name ruling; no
  translation is available in-house).

### 14. ጌላቡሄ — 1 tok, 2M 1:7 — HIGH
### 15. ጌላቡሔ — 1 tok, 1M 16:6 — HIGH
- Shared stored text (93 ch): ጌላቡሔ entry (n11970), "gelābuḥe n. pr.
  (mountain range) Mount Gilboa," attesting the ጌላቡሄ spelling.
  Occurrences: "ቍላተ ጌላቡሄ" (English: "the region of Gilboa") and
  "አድባረ ገለዓድ ወቈላተ ጌላቡሔ."
- **Candidate (both): "Gilboa."** Ruled together.

### 16. በኃይሉ — 1 tok, 1M 13:10 — HIGH
- Stored (3,478 ch) is the ዣን title entry (n11325); በኃይሉ occurs in
  it only as a man's name in a cited example ("ዛን፡ ሐጸና፡ በኃይሉ").
  See correction 2 above: this row was never a 5b exclusion.
- Form = በ + ኃይል + ሁ; ኃይል is settled in the layer ("strength"),
  and በኃይል was ruled in 5b item 2 ("with strength, in might").
  Occurrence: "ወኢይትመካህ ኃያል በኃይሉ" — "let not the strong man boast
  in his strength."
- **Candidate: "in his strength"** (cascade on the settled stem and
  the 5b-ruled በኃይል).


## C. (b1) lexical rows — recovery from the form's own stem

For these the stored text is a bystander citation, a homograph match,
or a supplement entry whose definition segment belongs to another
word. Bare demotion fails because there is no head, and extraction
from the stored text would set a wrong gloss. Recovery = the stem's
main entry / settled layer target, composed with the form's affixes
(the 5b bystander pattern, items 2/6/9/10 there).

### 17. ለም — 1 tok, 1M 8:6 — HIGH (split-word artifact)
- Stored (140 ch) is the አኪታለም name entry (n11916); ለም matched
  inside the variant spelling "አኪታ፡ ለም."
- Occurrence: "ትንሣኤሆሙ ለም ውታን" — "their resurrection, of the
  dead." ለም + ውታን concatenates exactly to ለሙታን; ሙታን "the dead"
  is settled in the layer (26 tokens, same-verse doublet at 2M 18:6).
  Same artifact class as እግ/ዚአብሔር in this corpus.
- **Candidate: "of the dead (split-word artifact: ለም + ውታን rejoins
  ለሙታን)."** The partner row ውታን (1 tok, same verse) carries a
  Dillmann "life" gloss and would want the matching artifact note —
  it is outside this class; named here, not swept in.

### 18. ስብሐቶሙ — 1 tok, 1M 21:29 — HIGH
- Stored (1,951 ch) is the አዝማች title entry (n12737), matched via
  the personal name ስብሐቶ in a cited example; the recorded parse
  ስብሐቶ + ሙ follows that false trail.
- Form = ስብሐት + ሆሙ (bound stem ስብሐቶ-). ስብሐት is Dillmann n2695
  "laudatio, cantatio laudis"; ስብሐተ "praise of" is settled.
  Occurrence: "ወይሁቦሙ ዓሰበ ስብሐቶሙ" — "and He gives them the reward
  of their praise."
- **Candidate: "their praise, their glory."**

### 19. በስመ — 1 tok, 2M 4:28 — HIGH
- Stored (358 ch) is the ምፍጻም entry (n12265), which cites
  "በስመ፡ እግዚአብሔር" in its example. Form = በ + ስመ; ስመ "name of" is
  settled (construct of ስም, n2562). Occurrence: "ወይረግምዎ በስመ
  አማልክቲሆሙ" — "and curse him in the name of their idols" (English
  agrees).
- **Candidate: "in the name of."**

### 20. በበአቶሙ — 1 tok, 3M 8:10 — HIGH
- Stored (141 ch) is the አቶ "mister" entry (n12791); the recorded
  parse በ+በ+አቶ+ሙ follows it. The verse is the Psalm-121 pair:
  "በበአቶሙ ወበፀዓቶሙ በሞቶሙ ወበሕይወቶሙ" — in their entering and
  their going out, in their death and their life (the book-95 English
  renders the pair in reverse order).
- Form = በ + በአት + ሆሙ; በአት is Dillmann n4059 "ingressio,
  ingressus," which itself cites the pair "በበአትከ፡ ወበፀአትከ፡ Deut.
  28,6."
- **Candidate: "in their entering (coming in)."**

### 21. ታሕተ — 3 tok, 2M 3:14; 2M 4:29; 2M 8:14 — HIGH
### 22. በታሕተ — 1 tok, 2M 3:25 — HIGH
### 23. እምታሕተ — 3 tok, 1M 21:13; 2M 4:24; 2M 8:17 — HIGH
### 24. ዘታሕተ — 2 tok, 1M 1:1; 1M 7:18 — HIGH
- Shared stored text (401 ch): the ታሕተ supplement entry (n12251),
  whose own definition segment reads "subject, subordinate …
  below, under, beneath, underneath." The four forms are the bare
  preposition and its በ-/እም-/ዘ- compounds; ruled together.
- Occurrences uniformly take the spatial/authority sense: "ሰገደ
  ታሕተ እገሪሁ ለነቢይ" (bowed at/under the prophet's feet), "አግብኦሙ
  ታሕተ እዴሁ" (brought them under his hand), "ኃሠሩ በታሕተ እደዊሆሙ"
  (abused under their hands), "እለ እምታሕተ እዴከ" (those under your
  hand; English "under the authority of"), "ሐራ ዘታሕተ እዴከ" (the army
  under your hand).
- **Candidates: ታሕተ "under, beneath"; በታሕተ "under, beneath";
  እምታሕተ "from under; subject to"; ዘታሕተ "which is under."**

### 25. በኅብስተ — 1 tok, 1M 7:26 — HIGH
- Stored (420 ch) is the አርሳይሮስ name entry (n12417), citing
  "በኅብስተ፡ ቁርባን" (eucharistic bread). Form = በ + ኅብስተ; ኅብስተ
  "bread of" is settled (construct of ኅብስት, n4574). Occurrence is
  Deut. 8:3: "አኮ በኅብስተ … ዘየሐዩ ሰብእ አላ በኵሉ ቃል" — "not by bread
  alone does man live, but by every word."
- **Candidate: "by bread."**

### 26. ቡርከ — 1 tok, 3M 8:1 — HIGH
- Stored (71 ch) is the ቡር place-name entry (n11855), a homograph
  match; the row even carries `proper_name=1` on that basis (flag
  left untouched by this proposal).
- Occurrence is Job's confession: "ይኩን ቡርከ ስሙ ለእግዚአብሔር" —
  "blessed be the name of the Lord" (English agrees). ቡርከ is the
  unique one-edit variant of the construct ቡሩከ, attested in
  Dillmann n3906 (ቡሩክ "benedictus"): "ቡሩከ፡ ይኩን፡ ዝክሮሙ፡ Sir.
  46,11" — the same ይኩን construction.
- **Candidate: "blessed (be)."**

### 27. ተአቲቶ — 1 tok, 2M 14:16 — HIGH
- Stored (388 ch) is the መክረሚያ "rainy-season shelter" entry
  (n12661); ተአቲቶ occurs in its example ("ሕቀ፡ ተአቲቶ፡ እምውእቱ" —
  having moved a little apart from it), untranslated as a word.
- Stem ተአተተ is Dillmann n5669 "se amovere, discedere, recedere"
  (citing "ተአተተ፡ ሕቀ፡ እምህየ፡ Matth. 26,39"); ተአቲቶ is its regular
  gerund. Occurrence: "ወሥጋከኒ ተአቲቶ … ታነሥአከ ጠለ ምሕረቱ" — "your
  flesh, having separated (from your soul), the dew of His mercy
  shall raise you" (English agrees).
- **Candidate: "having withdrawn, having separated."**

### 28. ነዌ — 1 tok, 2M 21:17 — MEDIUM
- Stored (400 ch): own headword entry n12458 — but for the homograph
  ነዌ "Nineveh" ("storehouse of injustice"). The occurrence is
  "ኢያሱ ወልደ ነዌ" — Joshua son of Nun (English agrees), in the
  cities-of-refuge passage.
- No in-house lexicon entry attests ነዌ = Nun (canon count 24, all
  presumably this collocation, but no gloss). The identification
  rests on the fixed biblical collocation in the occurrence —
  unambiguous in context, but context-derived, so MEDIUM by
  discipline. Setting "Nineveh" from the stored text would be a
  wrong gloss; holding would leave a known name unglossed.
- **Candidate: "Nun" — MEDIUM.**

### 29. ኢይበቍዓከ — 1 tok, 3M 10:16 — HIGH
- Stored (281 ch) is the ክፍቱር "uncircumcised" entry (n12422),
  whose example contains the form's positive: "እፎ፡ እንከ፡ ለከ፡
  ይበቍዓከ" — "how then will it profit you…?" Form = ኢ + ይበቍዓከ.
- Stem በቍዐ is Dillmann n3967 "proficere, utilitatem percipere."
  Occurrence: "ይከውን ለከ ንስሐ በኀበ ኢይበቍዓከ" — repentance "where it
  will not profit you" (English: "useless regret").
- **Candidate: "it will not profit you."**

### 30. ወረርሁ — 1 tok, 1M 2:16 — HOLD
- Stored (347 ch) is the ወረረ supplement entry (n12630, "invade,
  pillage, devastate"); the recorded parse is ወረረ + ሁ. The form is
  attested nowhere in-house (canon 0; no Dillmann body hit), and the
  occurrence does not fit the parse cleanly: "ወሶቤሃ በከቱ ኅቡረ
  ወረርሁ እምእግዚአብሔር" — "then they wept together, ወረርሁ from God,"
  between the townspeople's plea (2:15) and their prayer (2:17). A
  plural subject with a singular object suffix, or an unattested
  noun, cannot be decided from in-house sources; any candidate
  ("and he devastated him/them") would be a guess at the syntax.
- **Held for: Leslau CDG or the printed Dillmann s.v. ወረረ** (the
  in-house CSV entry is the TraCES supplement text only). No
  candidate.

### 31. ወሰይጣንሰ — 1 tok, 1M 28:13 — HIGH
- Stored (4,662 ch) is the ቢትወደድ title entry (n12258), matched
  through the personal name ዓምደ፡ ሰይጣን in a cited example.
- Form = ወ + ሰይጣን + ሰ; ሰይጣን is settled (n3023, "satanas,
  diabolus," 12 tokens). Occurrence: "ወሰይጣንሰ እንዘ ይፀብዖሙ" — "and
  Satan, for his part, while he fights them…"
- **Candidate: "and Satan (for his part)."**

### 32. ወብዕለ — 1 tok, 1M 25:15 — HIGH
- Stored (695 ch) is the አሽከር "soldier" entry (n12493), whose
  example itself translates the form: "ወብዕለ፡ ባሕር፡ ወደሰያት፡ ወብዕለ፡
  ሐበሽ" — "and the wealth of the sea and the islands and the wealth
  of Habäš." Stem ብዕል is Dillmann n4073 "divitiae, opulentia,"
  citing "ብዕለ፡ ባሕር፡ Jes. 60,5."
- Occurrence: "ወብዕለ አልባሲሆሙ ይትበላዕ" — "and the wealth of their
  garments shall be consumed" (the 5b fork pair's verse).
- **Candidate: "and the wealth of."**

### 33. ወቶራት — 1 tok, 1M 9:2 — HIGH
- Stored (94 ch) is the ቶራት place-name entry (n12855, Tigray), a
  homograph match; the row carries `proper_name=1` on that basis
  (flag untouched).
- Occurrence is a fauna list: "ወለእንስሳ ገዳምኒ ወይጠል ወቶራት ወኀያላት"
  — the beasts of the wilderness, gazelle and ቶራት and mighty ones.
  Dillmann n4361 (ቶራ) gives "Pl. ቶራት፡ bubalus, βούβαλος Deut.
  14,5" and cites this very collocation: "ወይጠል፡ ወቶራ፡ ወሀየላት፡
  Macc. f. 5."
- **Candidate: "and buffaloes (wild oxen)"** (form attested as the
  plural in n4361; same-collocation citation).

### 34. ወኢዓቀብኪ — 1 tok, 1M 12:26 — HIGH
- Stored (599 ch) is the ደበና "royal tent" entry (n12771), matched
  through ዓቀብ "slope" in an example.
- Form = ወ + ኢ + ዓቀብኪ (2fs perfect of ዐቀበ, Dillmann n7105
  "custodire"; cf. 5b item 9). The same verse carries the stem's
  doublet ኢዓአቀብኪ "I will not guard you (f)," already settled in
  the layer. Occurrence: "ወኢዓቀብኪ ቃልየ ወትእዛዝየ" — "and you did not
  keep my word and my commandment."
- **Candidate: "and you (f.) did not keep."**

### 35. ወኬጤዎን — 2 tok, 2M 8:25; 2M 10:3 — HIGH
### 36. ወፌሬዜዎን — 2 tok, 2M 8:25; 2M 10:3 — HIGH
- Shared pattern: stored texts are the ethnonym entries themselves
  (ኬጤዎን n11947 "Hittites"; ፌርዜዎን n11977 "Pheresite," attesting
  the ፌሬዜዎን spelling), with ወ- prefixed in the form. Both
  occurrences are the conquest lists ("ከናኔዎን ወኤዊዎን ወኬጤዎን
  ወፌሬዜዎን ወኢያቡሴዎን"; English at 10:3: "Hittites, Canaanites and
  Perizzites"). Ruled together.
- **Candidates: "and the Hittites"; "and the Perizzites."**

### 37. ወይትኃሠዩ — 1 tok, 1M 12:41 — HIGH
- Stored (364 ch) is the ግብር "feast" entry (n12496), whose example
  contains the form in the same pairing as the occurrence:
  "ይትፌሥሑ፡ ወይትኃሠዩ" — "in Freude und Fröhlichkeit."
- Stem ተሐሠየ is Dillmann n615 "laetari, laetitia exultare," citing
  "ይትሐሠዩ፡ Job 3,22"; the form is its ወ- prefixed imperfect under
  the ኃ/ሐ spelling variant. Occurrence: "ጻድቃን ወኄራን ይትፌሥሑ
  ወይትኃሠዩ" — "the righteous and the good rejoice and are glad."
- **Candidate: "and they rejoice, are glad."**

### 38. ዘምሉዕ — 1 tok, 1M 3:19 — HIGH
- Stored (269 ch) is the ዛራማ river entry (n12564); its example
  "ፈለገ፡ ዘምሉዕ" is translated "un fiume in piena" — a river *in
  flood*, i.e. full. Form = ዘ + ምሉዕ; ምሉ "full of" is settled in
  the layer (Kit-ordered correction from ምሉእ n1091), ወምሉዓን "and
  filled" likewise.
- Occurrence: "ጽርፈተ ዘምሉዕ እከየ ወርኩሰ" — "blasphemy full of evil
  and uncleanness."
- **Candidate: "full of."**

### 39. ዘቦ — 3 tok, 1M 1:26; 1M 3:6; 1M 34:15 — HIGH
### 40. እምዘቦ — 1 tok, 2M 4:32 — HIGH
- Shared stored text (554 ch): the ዘቦ supplement entry (n12821),
  whose definition segment is "(the) one which is, (the) one which
  has" — the rest is the ወርቅ፡ ዘቦ "gold brocade" material.
- Occurrences: "ወኵሎ ዘቦ ከመ ይንሥዕዎ" (and all that he has, that they
  may take it), "ከመ ዘቦ አሐዱ አፍ" (as who has one mouth), "ዘቦ መንፈሰ
  እግዚአብሔር" (who has the Spirit of God); እምዘቦ: "ወይሁብ እምዘቦ እንዘ
  ኢይከልዕ" (he gave from what he had, without grudging; English
  agrees). Ruled together.
- **Candidates: ዘቦ "who has; that which is (in)"; እምዘቦ "from what
  he has."**

### 41. የብአክዩ — 1 tok, 1M 6:18 — HIGH
- Stored (301 ch) is the ምግ "bandits" entry (n12395), whose example
  attests the target form: "እለ፡ የአክዩ፡ እምቀዳማውያን" — "who were
  worse than the first ones." የብአክዩ is the recorded variant of
  የአክዩ (deletion). Stem አክየ is Dillmann n5804 "malum vel pravum
  esse."
- Occurrence: "ለዕሃያላን እለ የብአክዩ ለአቢራት" — "the mighty ones who
  are worse than the proud…"
- **Candidate: "who are worse, more wicked."**

### 42. የአምራኒ — 1 tok, 1M 34:10 — MEDIUM (fork)
- Stored (91 ch) is the ምዕስብት "widow" entry (n12798), matched
  through its example "የአምራ፡ ከመ፡ ምዕስብት፡ ይእቲ" ("he understands
  that she is a widow") — where የአምራ is already the verb "he
  knows/understands," not part of the headword. The recorded parse
  የአምራ + ኒ follows the false trail.
- Stem አእመረ is Dillmann n5446 "cognoscere, nosse," construed with
  ከመ + indicative. Occurrence: "አሜሃ የአምራኒ ከመ አነ ውእቱ እግዚአብሔር"
  — "then ___ shall know me, that I am the Lord God." The sense is
  certain; the person/number of the subject is not determinable
  from the form as spelled (3ms የአምር + አኒ "he shall know me" vs a
  plural subject the context suggests).
- **Fork:** (A) **"he shall know me"** (form-literal); (B) **"they
  shall know me"** (context subject). **Recommendation: (A) at
  MEDIUM**, fork named; the layer's other የአምር/የአምሩ rows are
  themselves unresolved residue, so no settled paradigm decides it.

### 43. ይፈኑ — 2 tok, 1M 28:32; 1M 28:51 — MEDIUM
- Stored (695 ch) is the same አሽከር entry as item 32, matched
  through the imperative ፈኑ in "ፈኑ፡ ሊተ፡ አሽከር" ("send me
  soldiers"); ፈኑ "send!" is itself settled in the layer.
- Stem ፈነወ is Dillmann n10022 "mittere" (7 tokens in the layer).
  Both occurrences: "ከመ ይፈኑ ሎሙ" / "ከመ ይፈኑ ሎሙ ረድኤቶሙ" — "that
  he send to them / send them his help," subject God. The stem and
  sense are certain; the form's person/number morphology is
  irregular against the n10022 paradigm (no ይፈኑ attested there;
  canon 8), so the exact person reading rests on context.
- **Candidate: "he sends, may he send" — MEDIUM.**

### 44. ደምነ — 1 tok, 2M 19:8 — HIGH
- Stored (1,044 ch) is the ብላቴና title entry (n12514), whose
  example contains the form translated: "ደምነ፡ ላዕለ፡ ውሉድነ" — "Que
  notre sang soit sur nos enfants." Form = ደም + ነ; ደም is settled
  (n7838, "sanguis," 8 tokens).
- Occurrence: "ወሰተይኪ እምነቅዓ ደምነ" — "and you drank from the springs
  of our blood" (English agrees).
- **Candidate: "our blood."**

### 45. ፈልሐ — 1 tok, 1M 3:36 — HIGH
- Stored (72 ch) is the ፈልሐ military-unit homograph (n11403,
  RIÉ inscriptions); the row carries `proper_name=1` on that basis
  (flag untouched).
- The verb ፈልሐ is Dillmann n9804 "bullire, ebullire, aestuare"
  (Subj. ይፍላሕ). Occurrence: "ወሶበ ፈልሐ ዕቶን ሖሩ ኀበ ንጉሥ ላዕካኒሁ"
  — "and when the furnace boiled, his servants went to the king"
  (the three youths' furnace narrative).
- **Candidate: "it boiled, seethed."**


## D. The 2 excepted `(tr.)`-only watch rows

Both rows share one stored text (3,400 ch): the Dillmann አስተርአየ
article (n2243, 3,171 ch head) + a 225-char Leslau-voice tail
("ʾastarʾaya … manifest (tr.), become visible, show oneself, reveal
oneself, be manifested, be seen, be made visible, become
conspicuous, seem, show … 459a"). The investigation excepted both
from demotion because the tail is definition-bearing. Per-form
checking splits them: for one the tail defines the form's own stem;
for the other, head and tail alike define the wrong stem entirely.

### 46. አስተርአይዎሙ — 1 tok, 1M 2:27 — HIGH (replace; tail-as-gloss assessed)
- Form = አስተርአየ + ዎሙ (recorded segmentation, bound stem restored).
  The verse is a fragment — "ወሶበ አስተርአይዎሙ" ("and when he revealed
  himself to them / appeared to them") — between the prayer at 2:26
  and "their faces shone brighter than the sun" at 2:28.
- **Should the tail become the gloss?** The tail is an accurate
  definition of the *stem* አስተርአየ, and the head (Dillmann n2243)
  already defines the same stem at length — so demoting the tail
  alone would in fact be safe here, contrary to the blanket
  exception. But neither head nor tail glosses the *form*: both
  leave a 3,171-char article (or a stem definition) standing where
  "he revealed himself to them" belongs. The 5b-pattern replacement
  is strictly better and no riskier: candidate set as gloss, whole
  stored text (head + tail) demoted verbatim to evidence.
- **Candidate: "he revealed himself to them, appeared to them" —
  HIGH** (stem attested n2243 + proven suffix + context).
- Fork, named: if Kit prefers minimal intervention on the excepted
  pair, the fallback for this row is demote-tail-only (head stands);
  it should not be ruled together with item 47, where that fallback
  would entrench a wrong gloss.

### 47. ዘያረትዕ — 1 tok, 3M 9:6 — HIGH (replace; tail must NOT become the gloss)
- Form = ዘ + ያረትዕ, imperfect of አርትዐ (Dillmann n2198, II,1
  "rectum facere, dirigere," citing "ያረትዕ፡ ሎቱ፡ ምክረ፡ Sir. 39,7"
  and the way-making uses "አርትዕ፡ ኵሎ፡ ጠዋየ፡ Jes. 58,6"). The
  layer's bare ያረትዕ row sits unresolved in the residue.
- Occurrence: "ወእመኒ ከመ መብረቅ ዘያረትዕ ፍናዊሁ" — "or like lightning
  that straightens its own path" (English agrees).
- **Should the tail become the gloss? No.** Head and tail define
  አስተርአየ "become visible, reveal oneself," a different stem that
  this form does not contain; the row matched n2243 only because the
  form occurs somewhere in that article's body. Setting the tail as
  gloss would formalize a wrong definition. The whole stored text
  demotes to evidence under the replacement pattern.
- **Candidate: "that makes straight, that directs" — HIGH** (stem
  paradigm attested n2198 with this imperfect form + occurrence).

---

## Recommended ruling shape (one tap)

| Disposition | Rows | Tokens | Items |
|---|---|---|---|
| **Replace (HIGH)** — candidate set, superseded gloss to evidence | 40 | 53 | 1, 3–27, 29, 31–41, 44, 45 (all except 2, 28, 30, 42, 43) |
| **Replace (MEDIUM, as recommended)** | 2 | 3 | 28 ነዌ "Nun"; 43 ይፈኑ "he sends, may he send" |
| **Replace (MEDIUM, fork branch as recommended)** | 2 | 2 | 2 ቄፋዝ branch B (place name); 42 የአምራኒ branch A ("he shall know me") |
| **Hold** | 1 | 1 | 30 ወረርሁ — Leslau CDG / printed Dillmann s.v. ወረረ |
| **Replace (HIGH), excepted pair** — separately tappable with the above or apart | 2 | 2 | 46 አስተርአይዎሙ; 47 ዘያረትዕ |

Counts check (verified from the live rows): 40 + 2 + 2 + 1 = 45 HOLD
rows; 53 + 3 + 2 + 1 = 59 tokens — the investigation's HOLD total.
The excepted pair (2 rows / 2 tokens) is additional.

Named forks and exceptions for the ruling:
- **ቄፋዝ (item 2) and የአምራኒ (item 42)** are the two genuine forks;
  each flips only its own row if Kit prefers the other branch.
- **ወረርሁ (item 30) is not closable in-house** and is the dossier's
  only hold; its missing sources are named (Leslau CDG via the
  Spokane Public Library request, or the printed Dillmann).
- **Items 46–47 must not be ruled as a pair under one treatment:**
  46's tail defines its own stem (demote-tail-only is a safe
  fallback), 47's defines a wrong stem (replacement only). The
  recommended shape replaces both, which is uniform and safe.
- **ለም (item 17)** names its split partner ውታን as outside-class
  residue wanting a matching artifact note; ruling this dossier does
  not touch that row.
- With this ruling, the TraCES HOLD class is exhausted: 44 of 45
  closed, 1 held with named sources; and the `(tr.)` exception is
  discharged by replacement rather than left as a standing anomaly.
