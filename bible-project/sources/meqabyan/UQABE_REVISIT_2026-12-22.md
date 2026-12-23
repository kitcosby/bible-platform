# ዑቃቤ — single-form revisit dossier (2026-12-22)

Prepared for Kit's ruling. Candidates only; nothing changed. All DB reads
read-only against `~/workspace/bible-platform/bible-project/bible_v2.db`.

## The live row, exactly as it stands

`meqabyan_gloss` row for ዑቃቤ: tokens 1, bucket A, route
`charles-alignment+lexicon`, proper_name 0.

- **gloss:** `ordinance, observance`
- **gloss_brief:** `ordinance, observance`
- **evidence (verbatim):**

> Charles-alignment research round (REMAINING_MEDIUMS_RESEARCH_2026-12-22.md): REFINED via lexicon; medium reason: hapax; lexicon [synonym/headword/headword-gloss]: base ዑቃቤ (identity) = Dillmann n7114, ዓቃቤ 'keeping, guard'; Latin core: law, part; paradigm: አቃቤሁ 'its keeper' via አቃቤ [mismatch]; fit: single occurrence — no cross-verse check possible; lexicon sense family agrees; its wording is sharper AUDIT CORRECTION 2026-12-22 (audit-B.md): original candidate 'keeping, guard' NOT applied — noun object of ተዐቀብ 'observe' (92 21:23 'observe the ordinance of the Most High God'); candidate 'observe' migrated the neighbouring verb onto the noun, and REFINED 'keeping, guard' is the lexicon headword sense of ዓቃቤ 'keeper', which does not fit; audit's correction 'ordinance / observance' applied (audit flagged it as the likely correction). Gloss applied is the audited correction. Kit ruling 2026-12-22 ('Rule in the 354 plus the 33 with their audited corrections').

How it got here: the Charles-alignment pass proposed 'observe' (the
neighbouring verb's word, migrated); the research round REFINED it to the
Dillmann headword's lead sense 'keeping, guard'; the verse audit (audit-B)
pulled it out — neither candidate fit the verse — proposed
'ordinance / observance' as the *likely* correction and marked it
"needs Kit ruling"; it entered under Kit's blanket ruling on the 33
corrections, hesitation preserved in the row above.

## Occurrences

The bare form ዑቃቤ occurs **once** in the corpus (a true hapax as this
surface). Two dressed forms of the same word occur in Jubilees, and the
spelling variant ዓቃቤ occurs in Meqabyan. All six passages are the
evidence base.

### The bare form

**92 (Jubilees) 21:23** — Abraham's charge to Isaac. Ge'ez (form at
position 7):

> ረገሐሥ እምኵሉ ምግባሪሆሙ ወእምኵሉ ርኵሶሙ **ወተዐቀብ ዑቃቤ ዘአምላክ ልዑል** ወግበር ፈቃዳቲሁ ወታረትዕ በኵሉ

Charles: "Turn away from all their deeds and all their uncleanness, **and
observe the ordinance of the Most High God**, and do His will and be
upright in all things."

Supports: the noun is the direct object of ወተዐቀብ "and observe / take up
for observance" and is possessed by God — "the ___ of the Most High God"
that Isaac is to observe. That is the *thing laid down to be kept*:
ordinance (Charles), observance, or charge. It cannot be God's own act of
guarding — one does not "observe" someone else's keeping.

### The dressed forms (same word, not separate layer rows)

**92 24:11** — ዑቃቤየ "my ዑቃቤ", in a legal list:

> …ህየንተ ሰምዐ አቡከ ቃለ ዚአየ **ወዐቀበ ዑቃቤየ ወትእዛዛትየ ወሕገጊየ ወሥርዓትየ ወኪዳንየ**

Charles: "…because thy father obeyed My voice **and kept My charge and
My commandments and My laws and My ordinances and My covenant**…"

Supports: the word stands in a series with commandments, laws,
ordinances, covenant — the thing-kept family. This verse retells Gen 26:5,
where the Hebrew is מִשְׁמַרְתִּי "my charge" (mišmeret — the standard
Hebrew noun for a charge/ordinance to be kept, from שָׁמַר "keep"). Charles
renders the Ge'ez word here "charge."

**92 25:2** — ወዑቃቤ, "and a ዑቃቤ of the night":

> …ይባርከከ በኵሉ ጊዜ ዕለት **ወዑቃቤ ለያልይ**

Charles: "…bless thee every hour of the day **and watch of the night**."

Supports: here the word means a *watch* — a division of the night, the
guard-period. This is the guarding family, and it is real: the same noun
carries it. But it is this occurrence's sense, not 21:23's.

### The spelling variant ዓቃቤ in Meqabyan (93–95)

**94 (2 Meqabyan) 1:9** — ዓቃቤ bare: ወረስይዋ ለኢየሩሳሌም ከመ ልገተ ዓቃቤ ቀምሕ —
"they made Jerusalem like a watchman's hut (ልገተ ዓቃቤ) in a vineyard"
(cf. Isa 1:8). Project English: "like a hut in a vineyard, a temporary
shelter." Layer gloss for ዓቃቤ (route dillmann_headword): 'keeping, guard'.

**93 (1 Meqabyan) 28:4** — ዓቃቤሁ: Cain's answer, አነሁ ዓቃቤሁ ለአቤል እኁየ —
"am I the keeper of Abel my brother?" (Gen 4:9). Layer: 'his keeper'.

**93 13:16** — አቃቤሁ: አቃቤሁ አንተ ለኵሉ ዓመፃ — "you are the keeper of all
injustice…" Layer: 'its keeper'.

Supports: in Meqabyan the variant spelling does the *person/post* side of
the family — keeper, watch-hut. Those senses are already carried in the
layer by the ዓቃቤ rows themselves; nothing about them requires the
Jubilees 21:23 noun to be glossed from the same side of the family.

## The lexicon position (Dillmann, the lexicon in hand)

Leslau's *Comparative Dictionary* is not in the project's data (the
Leslau pool files hold nothing for this root); Dillmann is the authority
in hand. Entry numbers are Dillmann's as indexed in
`dillmann_index.json`; texts from the project's TEI extract.

**ዑቃቤ — Dillmann n7114** (subst., fem./masc.). The entry's own senses,
in Dillmann's order:

1. *custodia* (φυλακή, Job 7:12) — guarding, custody
2. *tutela, tuitio* — protection, sheltering
3. *cautio, attentio* — caution, heed
4. *observantia* — observance: ዑቃቤ ሕግ "observance of the law" (Org. 3);
   ዑቃቤ ሰንበት "observance of the Sabbath"
5. (of stars) *observatio* — observation; ሰብአ ዑቃቤ "observers"
6. *(pars noctis) vigilia* — a watch of the night, citing **Kuf. p. 91**
   (= Jubilees 25:2 above)
7. ***vel id quod observandum [est], ut servandum est: lex, ritus*** —
   "or that which is to be observed, as it is to be kept: **law, rite**" —
   citing **ተዐቀብ ዑቃቤ ዘአምላክ ልዑል (מִשְׁמֶרֶת) Kuf. 21** — *this is
   Jubilees 21:23 itself*, quoted word for word, with the Hebrew
   מִשְׁמֶרֶת (mišmeret, "charge, observance") printed as its equivalent
8. *fortasse bona servanda* — perhaps "goods to be kept" (Koh 7:11)

**ዐቃቢ — n7113**, the agent noun: *custos*, "keeper, guard" (Gen 4:9 and
a long list of keeper-of-X titles). This — not n7114 — is the "keeper"
word; the paradigm mismatch flagged in the row's evidence was the
machinery leaning on n7113's family for a n7114 form.

**ዐቀበ — the verb (I,1)** includes *custodire* "guard, keep watch",
*tueri* "protect", *observare* "attend to", and *servare praecepta,
legem* "keep commandments, law" (Gen 17:9; Ex 12:24; …; *foedus* Gen
17:10). **ተዐቀበ (III,1)**, the stem in our verse, ends its entry with:
*sibi observandum praeceptum vel ceremoniam servandum sumere* — "to take
upon oneself a precept or ceremony to be observed" (Mark 7:4; Gal 4:10) —
citing **ተዐቀብ ዑቃቤ ዘአምላክ, Kuf. 21** — our verse again, a second time,
under the precept/ceremony sense.

The research round's extraction took the entry's *first* sense
(custodia → 'keeping, guard'; its note "Latin core: law, part" shows the
extractor saw *lex* and *pars noctis* further down but weighted the
head). Read whole, the entry is not ambiguous about our passage:
**Dillmann himself files Jubilees 21:23 under "that which is to be
observed: law, rite."**

## The two candidates weighed

**'keeping, guard'**
- For: the entry's lead sense family (custodia/tutela); the gloss the
  layer carries for the variant spelling ዓቃቤ; the 25:2 "watch"
  occurrence is a cousin sense.
- Against: at the form's only occurrence it produces "observe the
  keeping/guard of the Most High God," which does not construe — the
  noun is what Isaac must observe, not an act of guarding by God or by
  Isaac. Dillmann's own citation of the verse puts it under the other
  sense. Charles renders "ordinance."

**'ordinance, observance'**
- For: Dillmann n7114 sense 7, with the very verse cited and the Hebrew
  equivalent מִשְׁמֶרֶת given; the same citation under ተዐቀበ; sense 4
  (*observantia*) attested with ሕግ "law" and ሰንበት "Sabbath" as its
  objects — exactly our construction; Charles's rendering; the 24:11
  list context (commandments, laws, ordinances, covenant) and its
  Gen 26:5 source, where the underlying word is again the mišmeret
  "charge."
- Against: nothing in the verse or the entry points the other way. The
  only cost is that the gloss, read alone, does not show the
  guard/watch side of the word — but that side belongs to other
  occurrences (25:2; the Meqabyan ዓቃቤ rows) and is glossed there.

**A third reading: 'charge'.** Charles's word at 24:11, and the standard
rendering of mišmeret. It fits 21:23 as well ("observe the charge of the
Most High God"). It is not a different sense from 'ordinance' — it is the
same thing-kept sense in another English word. It is a wording option
for Kit, not a rival analysis.

## Recommendation

**Keep 'ordinance, observance' — the applied gloss is right, and the
audit's hesitation can be retired.** Grade: **HIGH by the project's own
standard** — lexicon attestation for the form itself, at passage level:
Dillmann's entry for this exact derived form cites this exact verse
under the sense "that which is to be observed: law, rite," with the
Hebrew equivalent printed. The hesitation in the record arose because
the machinery had extracted only the entry's lead sense; read whole,
the entry decides the question it was asked. The evidence does not
fork.

Kit's call, as always: keep 'ordinance, observance', or take 'charge'
as the lead word ('charge, observance'), or rule otherwise — but
'keeping, guard' should not return for this form; it belongs to
ዓቃቤ's rows and to the 25:2 watch, not to Jubilees 21:23.
