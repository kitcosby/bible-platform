# Meqabyan front batch 60 — pre-check dossier (2026-12-19)

Bulk-run medium list, indices 450–464 (15 forms) of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). Research only — nothing here is a ruling and nothing
has been written to the gloss layer (all DB reads were `mode=ro`).
Live layer at dossier time (read 2026-12-19, after the batches
50–57 combined apply was ruled but before it ran — totals match
the post-strays state): **4,963 forms / 13,885 tokens glossed;
4,313 / 8,409 unglossed** (9,276 forms / 22,294 tokens). The front
queue is **not** exhausted at this slice: indices 450–464 all
exist, and the list continues past 464.

Coordination check in this pass — live layer read-only plus the
tail store on Lampy (`/home/mcpgw/projects/meqabyan-study/
residue_batches/`, `state.json` read 2026-12-19: tail batch 16 in
progress, `tail_next` 1170/1,183; no tail dossier file names any
of the fifteen) — found **fourteen of the fifteen already settled
live**: eight by tail batch 13 HIGHs under the 2026-12-14 blanket
approval (route `pace_high`), three by tail batch 13 mediums
brought under Kit's 2026-12-18 standing approval (route
`kit_ruling`), and three by segmentation (one of them the
2026-12-15 low-hanging sweep's HIGH, applied under the blanket
approval). The tail recommendations and grades are **adopted**
for those fourteen — cited as provenance, not re-derived — and
each item's live evidence string was read in this pass and its
gloss verified against the verse and the lexicon; **no
disagreement was found for thirteen of the fourteen**. The one
exception is item 12 (ወአከብሮሙ), whose segmentation gloss is
defective in the same way as the flags (see §1, flag 1, and its
item section). The remaining form (ወአነፂ) is still gloss-NULL
live and is worked fresh in this pass: it is a **HOLD** with the
missing evidence named. This batch therefore brings Kit **no new
gloss recommendations**; its actionable content is the
flagged-error sweep: **8 flagged glosses (13 tokens)** in the
verses the fifteen forms touch, each with an entry-backed
counter-gloss.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target — **no hits**, so **no
cascade is expected** from this batch. The ይሰግዱ chain was
re-checked: it still stands gloss-NULL (route `segmentation`,
recorded target ሰግዱ), its standing rejection on person-marking
unchanged, and nothing in this batch touches it. None of the
fifteen is on the standing-hold list (ለሌሎሙ, ለታልየ, ሉብኦ,
ሙኮኑ, ሰበዎተ, ስዕዎ, ፈንዎቶሙ, በጎድ); ፆር does not occur in the
touched verses. Canon counts for all fifteen forms are 0×.
Wording rule observed throughout: single renderings; a slash
appears only where a word genuinely carries dual meanings. (One
settled item, ወአቀድሞሙ, carries a slash in its live gloss as
applied by the tail lane; it stands as settled and is not
re-opened here, on the batch-57 item-12 pattern.)

Grading discipline (binding): HIGH only on lexicon attestation
for the form itself, an unambiguous stem + proven-affix analysis,
a same-verse spelling doublet, or a unique one-edit variant
target. Context-only inference caps at MEDIUM. No evidence =
HOLD with the missing evidence stated exactly.

Sources: the live layer (`bible_v2.db`: `meqabyan_words` +
`verses` + `meqabyan_gloss`, read-only, including each item's
recorded evidence string); the tail store on Lampy (state read
this pass); Dillmann via `tables/dillmann/dillmann_entries.csv`
(entry numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; canon counts from `canon_forms.json`
(`forms` subdict); the Wikisource draft units for book 94
(`wikisource_2m_units.json`) for item 8's verse only. Leslau CDG
was not consulted — it is not held locally (the standing unchecked
avenue, named where it matters).

---

## 1. Flagged gloss errors in the batch's verses (8 flags, 13 tokens)

The sweep covered every glossed form in every verse the fifteen
forms touch (±1 verse). Each flag below names the worn gloss, why
it is wrong, and the counter-gloss. All eight flagged forms carry
non-null glosses, so any correction Kit orders **replaces** an
existing gloss and changes no totals. Two further wrong glosses
in the touched verses — ምልዕት at 2M 1:9 and መብልዓ at 2M 1:10 —
were **already flagged by batch 57** (its flags 3 and 11, both
ruled with that batch) and are **not re-flagged** here.

1. **ወአከብሮሙ** (1 token, 1M 22:11 — item 12 itself) wears the
   brief **"I will honor him."** (route `segmentation`, recorded
   parse ወ + አከብሮ + ሙ). The parse is right and the brief is
   wrong in both its number and its missing conjunction: -ሙ is
   the 3pl object suffix, and the clause is the 1 Sam 2:30
   sentence — "ወአከብሮሙ ለእለ ያከብሩኒ ወየዓቅቡ ቃልየ — **and I
   will honor them**, those who honor me and keep my word" —
   with the plural object fixed by ለእለ ያከብሩኒ ("those who
   honor me") in the same clause. **Counter-gloss available:
   "and I will honor them"** (አከብረ, II,1 of ከብረ, n6171
   "magni aestimari, honorari"; the 1sg imperfect + 3pl suffix
   parse is the row's own recorded segmentation).

2. **አልባቢሆሙ** (5 tokens: 1M 3:33 ×2, 1M 4:32, 1M 12:8,
   3M 1:12 — the last in item 4's verse) wears, via segmentation
   (target አልባቢ), the modern supplement's agent-noun entry
   (n12992: "ʾalbābi — qui donne l'intelligence (nom d'agent
   dénominatif, provenant du pluriel brisé አልባብ)"). All five
   occurrences are the broken plural **አልባብ** of ልብ + the 3pl
   suffix, in heart-idioms: "ሚመጠነ ይጸንዕ አልባቢሆሙ — however
   much **their hearts** are strong" (1M 3:33, twice in the
   verse); "ሰይጣን አጽንዓ አልባቢሆሙ — Satan hardened **their
   hearts**" (1M 4:32); "ያገዝፍ አልባቢሆሙ — it makes **their
   hearts** coarse" (1M 12:8); "ውስተ አልባቢሆሙ — in **their
   hearts**" (3M 1:12). No intelligence-giving agent stands in
   any of the five clauses. **Counter-gloss available: "their
   hearts"** (ልብ, n289 — whose entry expressly gives "Pl.
   አልባብ").

3. **እምከርሦሙ** (1 token, 1M 1:14, item 13's verse) wears the
   entry text of ነብሐ (n4937, "murmurare, loqui — to murmur,
   speak") via a body match. The clause: "ይዘብሑ ደቂቆሙ
   ወአዋልዲኦሙ ዘወጽኡ እምከርሦሙ — they sacrifice their sons and
   their daughters who came out **from their wombs**". The form
   is እም + ከርሦሙ, the suffixed form of ከርሥ. No murmuring
   stands in the clause. **Counter-gloss available: "from their
   wombs"** (ከርሥ, n6084, "venter, κοιλία, γαστήρ").

4. **እሬሲ** (1 token, 3M 1:12, item 4's −1 verse) wears the
   entry text of በእንተ (n5742, the "concerning" preposition) via
   a body match — that entry's own citation contains our form
   ("ምንተ፡ እሬሲ፡ በእንተ፡ ወልድየ፡ 1 Reg. 10,…"), and the
   citation's other member took the entry. The clause: "ወበዝንቱ
   ኵሉ እሬሲ ሎሙ ትእምርተ ውስተ አልባቢሆሙ — and in all this **I
   set** for them a sign in their hearts". **Counter-gloss
   available: "I set / I place"** (ረሰየ, n2129, "ponere,
   τιθέναι" — whose entry body itself presents the እሬሲ-
   family forms, e.g. እሬስዮሙ "transponere").

5. **አነሁ** (1 token, 1M 28:4, item 5's −1 verse) wears the
   entry text of the dubitative particle አንገ (n5761, "particula
   opinandi et dubitandi", found once, at Mic 6:6, in one codex).
   The clause is Gen 4:9: "ወይቤ ቃየን በትዕቢተ ልቡ አነሁ ዓቃቤሁ
   ለአቤል እኁየ — and Cain said in the pride of his heart: **Am
   I** my brother Abel's keeper?" The form is the pronoun አነ
   with the interrogative enclitic. **Counter-gloss available:
   "am I?"** (አነ, n5706, "pron. pers. I sing. ego"), MEDIUM top
   — the stem is a headword and the canonical question fixes the
   sense; stated: the exact string አነሁ is attested nowhere as
   a headword.

6. **ወእምዕደ** (1 token, 1M 29:12, item 14's −1 verse) wears the
   brief **"to snatch away"** (route `fold_dillmann`, target
   እምዕደ). The verse is a three-member parallel of David's
   deliverances — "አድኃንክዎ ለዳዊት … እምእደ ጎልያድ … ወእምዕደ
   ሳኦል … ወእምእደ አቤሴሎም — I saved David … **from the hand
   of** Goliath … **and from the hand of** Saul … **and from
   the hand of** Absalom" — whose first member እምእደ already
   wears the brief "from hand" in the live layer. Our form is
   ወ + እም + ዕደ, the construct of እድ. No snatching stands in
   the form. **Counter-gloss available: "and from the hand of"**
   (እድ, n5872, "manus").

7. **ወእምእደ** (2 tokens: 1M 29:12 — the third member of flag
   6's parallel — and 1M 31:5) wears the entry text of መሠጠ
   (n1186, "avellere, decerpere, deripere — to tear away") via a
   body match — that entry's own citation contains our form
   ("እምእደ፡ ዘመሠጠ፡ ወእምእደ፡ ዘሄደ፡ Jer. 21,12"), and the
   citation's other member took the entry. Both occurrences are
   the prepositional phrase: "ወእምእደ አቤሴሎም — **and from the
   hand of** Absalom" (29:12); "ወዓዲ እምእደ ሳኦል ንጉሥ ወዓዲ
   እምእደ ካልዑ ረዓይታዊ … ወእምእደ ኵሎሙ — and also **from the
   hand of** Saul the king, and also from the hand of the other
   giant … and from the hand of all…" (31:5). **Counter-gloss
   available: "and from the hand of"** (እድ, n5872).

8. **ዘበጥዎሙ** (1 token, 1M 15:12, item 15's verse) wears, via
   segmentation (target ዘበጥዎ), the text of ማሕመም (n555's
   second member: "subst. dolor, dolores parturientis — birth
   pangs") — that entry's citation pairs our stem with ዝብጠት
   ("ዘበጥዎ፡ ዝብጠተ፡ ዝብጠተ፡ ዐቢየ፡ ወማሕምመ"), and the
   citation's other member took the entry. The clause: "ወይሁዳ
   ወመቃብዮስ ዘበጥዎሙ በሰይፍ ለእለ እምየማኑ ወእምፀጋሙ ለንጉሦሙ —
   and Judah and Meqabyos, **who struck them** with the sword,
   those on their king's right and on his left". **Counter-
   gloss available: "who struck them"** (ዘበጠ, n7600, "I,1
   verberare, percutere", Subj. ይዝብጥ; the form is ዘ + the
   perfect + the 3pl suffix).

**Checked in the sweep and NOT flagged** (the distinction
matters): **ወአአመ** (2M 15:9, item 11) wears the same n5435
temporal-particle entry text as its three parallel siblings
ወአመ at 2M 15:8, 15:9 and 15:10 ("when the king is not honoured
above the poor … and when the great is not honoured above the
small") — the segmentation parse (ወ+አ+አመ) is the layer's
analysis, but the sense is continuous with the parallels and is
not demonstrably wrong; note only. **ወአነደ** (1M 12:35, item 7)
stands settled by the low-hanging sweep's HIGH segmentation
(ወ+አ+ነደ, "and flame"); the flame family is lexicon-anchored
(ንደት, n5165, "ardor, flamma"), and no demonstrably better
reading was found in this pass; note only. **ወረገዞ** (1M 15:12)
wears its own stem's entry text (ረገዘ II,1, n3199) — the layer's
lexicon-dump grain, not a flag. **ምልዕት** (2M 1:9) and
**መብልዓ** (2M 1:10) are wrong in the same way as ever but were
already flagged and ruled in batch 57 — not re-flagged.
**ወነስሑ** (1M 28:45), **ለሀወት** and **ወኢተቀብዓት** (1M 28:46),
and the **ትእም / ርተ** split pair at 3M 1:13 (the artifact
split of ትእምርተ, whose labels name their join) are gloss-NULL
residue or ruled artifact labels — adjacency notes only, not
flags.

---

## 2. The fifteen forms (indices 450–464)

Fourteen already settled, one hold. For the settled forms the
tail batch-13 or segmentation recommendation is adopted with
provenance; the live gloss was verified against the verse and
the lexicon in every case.

1. **ወነጸፈተ** (1M 28:46) — **already settled**, tail batch 13
   HIGH (adopted): **"and she spread / strewed (ashes)"**
   (ነጸፈ, n5295, I,1 "sternere, substernere", citing the Esther
   sackcloth-and-ashes collocation; the verse is Esther in
   mourning — "ለብስት ሠቀ ወነጸፈተ ሐመደ — she wore sackcloth
   and strewed ashes"). The live gloss's slash renders the
   entry's own sternere/substernere pair; it stands as settled.

2. **ወአልዓለት** (1M 35:6) — **already settled**, tail batch 13
   HIGH (adopted): **"and she lifted up"** (አልዐለ, n410, II,1
   "exaltare, elevare, attollere"; ወ + the 3fs perfect with the
   ዓ spelling; the object ርእሳ "her head" follows, matching the
   entry's attested collocations).

3. **ወአርኩሱ** (2M 1:9) — **already settled**, tail batch 13
   HIGH (adopted): **"and they defiled"** (አርኰሰ, n2254, II,1
   of ረኵሰ, "contaminare, polluere, profanare"; the entry's own
   citation ኢታርኵሱ at Lev 18:24 shows the ኵ spelling inside
   this stem; the clause's object is ሀገረ እግዚአብሔር, the city
   of God).

4. **ወአቀድሞሙ** (3M 1:13) — **already settled**, tail batch 13
   MEDIUM under the 2026-12-18 standing approval (adopted):
   **"and they put (them) first / presented (them) beforehand"**
   (ቀደመ headword family; causative አቀደመ "put before,
   present first" is the regular II,1). The tail dossier's own
   caveat stands on the record: the parse admits both a 3pl
   perfect + suffix and a 3ms + suffix reading, and the person
   ambiguity was the reason for its MEDIUM cap. The live gloss's
   slash stands as settled (see the header note).

5. **ወአቤልሰ** (1M 28:5) — **already settled**, tail batch 13
   HIGH (adopted): **"and Abel, for his part"** (ወ + አቤል,
   n10786, the proper name, + the contrastive enclitic -ሰ; the
   same verse carries the paired construction ወቃየንስ "and
   Cain, for his part", which proves the enclitic parse).

6. **ወአነውኅ** (1M 12:36) — **already settled**, tail batch 13
   HIGH (adopted): **"and I will prolong"** (አንኀ, n5075, II,1,
   whose entry gives Imperfect ያነውኅ; አነውኅ is its regular 1sg
   imperfect; God speaking — "ወአነውኅ እኩየ በቀለ ላዕሌኪ — and I
   will prolong my evil vengeance upon you").

7. **ወአነደ** (1M 12:35) — **already settled** (low-hanging
   sweep 2026-12-15, HIGH segmentation, blanket approval):
   **"and flame"** (route `segmentation`, target ነደ; the flame
   family is anchored at ንደት, n5165). See the
   checked-not-flagged note in §1: verified as far as this pass
   can verify it, and not re-opened.

8. **ወአነፂ** (2M 3:5) — **HOLD** (live route `unresolved`,
   gloss NULL; no tail dossier). The verse, God speaking of the
   city: "ወአነፂ ተሐየይክዋ ወመጠውክዋ ውስተ እዴከ ወአኮ በእንቲአከ
   ዘአግዘፍከ ክሣደከ — ወአነፂ [you] … her and delivered her into
   your hand; and it is not because of you, who hardened your
   neck…". Research in this pass: **no Dillmann headword or
   entry body exists for any stem ነፂ / ነጺ / አነፂ** (the
   neighbouring stems are ነጽሐ, n5271, "to be pure", Subj.
   ይንጻሕ, and ነጸየ, n5291, "to pluck out", Subj. ይንጺ — neither
   yields our form by a proven paradigm, and neither sense fits
   the slot); the bulk-run one-edit targets (ወአነ, ወአነሁ,
   ወአነሂ, ወአነኒ) are all pronoun-family and non-unique, so
   Route F cannot fire; no segmentation survived scrutiny. The
   Wikisource draft renders the verse's opening "I neglected
   and cast her away by your hand" — phrase-level corroboration
   of a first-person verb of neglecting/casting-away only, on a
   sequence-based (MEDIUM-confidence) unit assignment whose verb
   distribution differs from the token stream's; under the
   grading discipline that caps at MEDIUM and cannot carry a
   recommendation by itself. Missing evidence: a lexicon
   attestation for the stem (Leslau CDG unchecked — the standing
   avenue), or a witness reading of the verse. **No gloss
   recommended.**

9. **ወአንበሰ** (1M 3:22) — **already settled**, tail batch 13
   HIGH (adopted): **"and lion"** (ዐንበሳ, n7192, "leo", whose
   entry expressly notes "crebro አንበሳ scriptum"; the form is
   the -e member of the verse's three-beast parallel — ነምረ
   leopard, ወድበ and bear, ወአንበሰ and lion).

10. **ወአንኃት** (1M 35:6) — **already settled**, tail batch 13
    MEDIUM under the 2026-12-18 standing approval (adopted):
    **"and she lowered (her neck)"** (context-only inference,
    capped at MEDIUM by the tail dossier itself: the verse's
    three-member parallel — she magnified her heart, she lifted
    up her head, ወአንኃት her neck — fixes the sense
    antithetically against item 2; no lexicon attestation for
    an አንኃት stem was found by the tail lane or re-found here).

11. **ወአአመ** (2M 15:9) — **already settled** (segmentation):
    wears the temporal-particle entry text (አመ, n5435) under
    the recorded parse ወ+አ+አመ. Verified against its parallel
    siblings in §1's checked-not-flagged note: the sense "and
    when" is the series' own, and the settlement stands.

12. **ወአከብሮሙ** (1M 22:11) — **already settled formally**
    (segmentation, recorded parse ወ + አከብሮ + ሙ), **but its
    brief is defective**: see §1, flag 1. The settlement's parse
    is sound; the worn brief "I will honor him." misstates the
    suffix's number and drops the conjunction. The counter-gloss
    "and I will honor them" is presented for ruling with the
    flags, on the batch-57 item-15 pattern.

13. **ወአዋልዲኦሙ** (1M 1:14) — **already settled**, tail batch
    13 HIGH (adopted): **"and their daughters"** (አዋልድ is the
    attested plural "daughters" inside Dillmann's entries —
    ሮስ ወአዋልድ Ex 21:4, ሰብዑ አዋልድ Esth 2:9 — plural of ወለት;
    ወ + አዋልድ + construct -ኢ + -ኦሙ "their"; the verse's
    parallel ወአዋልዲሆሙ stands beside it).

14. **ወአውርሶሙ** (1M 29:13) — **already settled**, tail batch
    13 HIGH (adopted): **"and I will give them (glory) as an
    inheritance"** (አውረሰ, n6519, II,1 "hereditatem dare vel
    assignare alicui, c. dupl. Acc.", citing the exact inflected
    form አውረሶሙ at Sir 17:11; root ወረሰ, n6518).

15. **ወአውከዮ** (1M 15:12) — **already settled**, tail batch 13
    MEDIUM under the 2026-12-18 standing approval (adopted):
    **"and he broke/severed (his) neck"** (context-only
    inference, capped at MEDIUM by the tail dossier itself:
    Mebkius struck the giant "ወአውከዮ ክሣደ በአሐቲ ዝብጠት — and
    ወአውከዮ his neck with a single blow", after which the king
    fell; no ውከ/አውከየ stem exists in Dillmann — the tail lane
    checked አውከከ, አውከተ, አውከፈ, none fits — and the bulk-run
    one-edit targets are non-unique). The live gloss's slash is
    its applied form and stands as settled.

---

## 3. Open questions for Kit

(a) **ተሐየይክዋ** (2M 3:5, item 8's verse) wears the brief
"to despise" (route `fold_dillmann`, no entry number recorded).
No Dillmann entry sighted in this pass either verifies that
brief or supplies a counter-gloss: the stem is not identifiable
with the evidence at hand (the verse's verb distribution is
itself unsettled — see item 8 — and the Wikisource draft
distributes the verse's verbs differently from the token
stream). The brief may be right; it cannot be verified, and no
correction is proposed. It stands or falls with the evidence
that settles item 8 (a lexicon attestation, or a witness
reading of the verse; Leslau CDG unchecked).

---

**Batch 60 summary: 15 forms — 14 already settled (8 tail
batch-13 HIGHs under the 2026-12-14 blanket approval; 3 tail
batch-13 MEDIUMs under the 2026-12-18 standing approval; 3
segmentation settlements, one of them the low-hanging sweep's
HIGH), 1 hold (ወአነፂ — no attestation for any stem; missing
evidence named; Leslau CDG unchecked). No new gloss
recommendations and no cascades. Flagged-error sweep: 8 flags /
13 tokens, all replacement counter-glosses (flag 4's counter,
አነሁ "am I?", capped at MEDIUM top with the limit stated).
Item 12's own worn brief is flag 1. Two further wrong glosses in
the touched verses (ምልዕት, መብልዓ) were already flagged and
ruled in batch 57 and are not re-flagged. Open questions:
ተሐየይክዋ (new, tied to item 8's missing evidence).**

What a ruling does: "As recommended" applies the 8 replacement
counter-glosses as corrections on the batch 33–36 pattern; the
fourteen settlements stand untouched; ወአነፂ stays held;
ተሐየይክዋ stays as it stands until evidence arrives.

---
RULED by Kit 2026-12-19 03:11 PT: "Proceed with batch 60 as recommended and correct the flagged errors" — 8 corrections approved; no new glosses; hold ወአነፂ stays open. Apply is combined with batches 58-65 into one transaction once that run is fully ruled.
