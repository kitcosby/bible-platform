# Batch 51 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 50, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 51 is indices 315–329 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending); all fifteen are 1-token forms. **The two ends have met
on this stretch, as on batches 48–49**: the tail pace job's batch 15
(closed and applied 2026-12-18) already dossiers fourteen of the
fifteen, and the fifteenth (ኢዓ) stands in the tail store's
`settled_skips.jsonl` as a Kit artifact ruling. The coordination
check in this pass — live layer read-only (`bible_v2.db`, `mode=ro`)
plus the tail store on Lampy (`/home/mcpgw/projects/meqabyan-study/
residue_batches/batch_015.jsonl` and `settled_skips.jsonl`) — found
**thirteen of the fifteen already glossed live, in every case with
exactly the tail batch-15 recommendation (ኢዓ with its ruled
ARTIFACT label)**, and the remaining two (ኢያስ, ኢያስተፂንሶሙ) graded
UNRESOLVED by the tail dossier and still gloss-NULL live. Per the
coordination instruction, the tail recommendations and grades are
**adopted** for all fifteen — cited as provenance, not re-derived —
and every Dillmann entry the tail dossiers cite was verified
against the CSV in this pass (nn278, 1206, 1207, 1517, 4416, 5446,
5967, 6452, 7105, 9731, 5325, 5329, 5384 — all stand as cited; n5967's
headword is spelled ክህለ, the entry itself noting the ከሀለ variant).
No disagreement with the lexicon evidence visible in this pass was
found for any of them. Live glossed totals verified in this pass,
read 2026-12-19: **4,958 forms / 13,878 tokens** (null-gloss residue
4,318 forms / 8,416 tokens of 9,276 forms / 22,294 tokens in all;
the FK baseline is the standing 176,042, not re-run in this
read-only pass). This dossier is held outside the bible-project
tree until presented, per the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): the fifteen, plus their
candidate stems, were searched against the recorded class lists
(`recorded_classes.json` R1/R2; `classes_parsed.json` constructs /
chainsA / chainsB) as form, stem and target. **No hits** for any of
the fifteen or their stems, so no class action arises from this
batch and **no cascade is expected**. The ይሰግዱ chain was
re-checked: it still stands gloss-NULL (route `segmentation`,
recorded target ሰግዱ, R2[584] / chainsB[603], at 1M 19:7), its
standing rejection on person-marking unchanged, and nothing in this
batch touches it.

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. No new recommendation is proposed in this batch —
the thirteen settled items carry the tail dossiers' own wordings
verbatim, as applied live (several are comma-paired renderings from
the tail lane's dossiers; they stand as settled text, not as dual
renderings proposed here).

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail store dossiers (`batch_015.jsonl` and
`settled_skips.jsonl` on Lampy — the provenance for all fifteen
items); Dillmann via `tables/dillmann/dillmann_entries.csv` (entry
numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); canon
counts from `canon_forms.json` (`forms` subdict, 82 canon files,
518,791 tokens). All fifteen exact forms are canon 0×. The
Wikisource community draft (CC BY-SA 4.0, via Amharic) was checked
for the two holds and for the batch's largest flag verse: at 2M
21:12 the draft renders item 4's clause "He will not trouble those
who kept His Order and Law" (corroborating the slot's negative
polarity only — no stem), and at 3M 10:27 the draft renders item
3's clause "If we do not enter into repentance in this world"
without isolating the form; neither lifts a hold, since a draft
rendering is not lexicon attestation. The same draft unit renders
the flag verse 3M 10:27's first clause "If we do not weep in this
world by our own choice, demons will make us weep against our will
in Gehenna", corroborating flags 1–3 below. Leslau was not needed
for the adopted items; for the two holds and open question (a) it
remains the unchecked avenue, as the tail dossiers state.

The batch's shape: the front walk has converged with the tail —
thirteen settled forms whose tail dossiers stand, two holds the
tail also could not resolve, and the batch's new content is its
flag haul: **eleven wrong live glosses, 12 tokens** — headlined by
the 3M 10:27 trio (ኢበከይነ, በፈቃድነ, ፈቃድነ, three forms in one
verse all wearing the causative አብከየ entry whose own citation is
that very verse), ሐፂነ "iron" (2M 2:4) wearing the entry of the
verb that governs it, and በርክሙ (3M 9:19) wearing the entry for
አሞሌ "bar of rocksalt".

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Eleven flags, 12 tokens in all. Every row below was re-read from
the live DB in this pass, and every occurrence of each flagged form
was checked in the corpus; all eleven carry non-null glosses, so
any correction Kit orders **replaces** an existing gloss and changes
no totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 1, 2, 3, 5, 8, 9, 10, 11)
and wrong-entry attachments on segmentation/fold/headword briefs
(flags 4, 6, 7). No flag in this batch duplicates a flag filed by
an earlier batch.

1. **ኢበከይነ (1 token: 3M 10:27, item 3's verse) — "we do not
   weep" wearing the entry for አብከየ "to make weep".** Its live
   gloss (route `dillmann_body`, target አብከየ, entry n4036) is the
   text of **አብከየ** (n4036: "II,1 flere vel plorare facere, ad
   flendum movere") — and that entry's own citation is this very
   verse: "ለእመ፡ ኢበከይነ፡ በፈቃድነ፡ በዝየ፡ ያበክዩነ፡ በህየ፡ ዘእንበለ፡
   ፈቃድነ፡ Macc. f. 25". The form itself is the negated 1pl
   imperfect of **በከየ** (n4035: "I,1… flere, plorare"): "ወለ እመ
   ኢበከይነ በፈቃድነ ዝየ ይበክዩነ በህየ ዘእንበለ ፈቃድነ — if **we do
   not weep** by our will here, they will make us weep there
   against our will" — the causative ያበክዩነ later in the same
   clause is the n4036 stem; our form is its I,1 counterpart. The
   Wikisource draft's rendering of the clause agrees ("If we do
   not weep in this world by our own choice, demons will make us
   weep against our will"). Counter-gloss available: **"we do not
   weep" (n4035)**. Removed gloss begins: "II,1 flere vel plorare
   facere, ad flendum movere: በከየ፡ ብካየ፡ መሪረ፡ እስከ፡ አብከየ፡…".
2. **በፈቃድነ (1 token: 3M 10:27, item 3's verse) — "by our will"
   wearing the same አብከየ entry.** Its live gloss (route
   `dillmann_body`, entry n4036) is the identical n4036 text —
   attached because the form stands inside that entry's Macc. f. 25
   citation (flag 1). The form is በ + **ፈቃድነ** "our will"
   (**ፈቃድ** n9956: "subst.… appetitus, desiderium, studium",
   the layer's "will"): "ኢበከይነ **በፈቃድነ** — we do not weep
   **by our will**". No making-weep stands in the form.
   Counter-gloss available: **"by our will" (n9956)**. Removed
   gloss begins: as flag 1.
3. **ፈቃድነ (1 token: 3M 10:27, item 3's verse) — "our will"
   wearing the same አብከየ entry.** Its live gloss (route
   `dillmann_body`, entry n4036) is again the n4036 text, from the
   same citation. The form is **ፈቃድ** (n9956) + the 1pl suffix:
   "ዘእንበለ **ፈቃድነ** — against **our will**", the second half of
   the clause flags 1–2 stand in. Counter-gloss available: **"our
   will" (n9956)**. Removed gloss begins: as flag 1.
4. **ወኢለንስሐ (1 token: 3M 4:25, item 6's verse) — "and you did
   not repent" wearing a place-name fragment, "sedes episc.
   Aeg."** Its live gloss (route `segmentation`, target ለንስሐ,
   entry n10362) is the whole text of n10362, whose headword is
   **ስሐ** — "sedes episc. Aeg." (an episcopal see in Egypt). The
   form is the negated 2ms verb of the clause's second half,
   parallel to item 6's ኢያእመርካ: "ኢያእመርካ ለፍኖተ ሰላም
   **ወኢለንስሐ** — you did not know the way of peace, **and you did
   not repent**" (the tail dossier for item 6 reads the parallel
   the same way). The repent stem is **ተነስሐ** (n4823: "III,2
   poenitere, poenitentiam agere"). No Egyptian see stands in the
   clause. Counter-gloss available: **"and you did not repent"
   (n4823) — MEDIUM, top of band** (the parallel clause fixes
   person and sense; stated: the exact stem shape ለንስሐ is not the
   form the lexicon presents for this verb). Removed gloss: the
   whole "sedes episc. Aeg." brief.
5. **ይሁቡሙ (1 token: 3M 9:18, item 7's neighbouring verse) —
   "they give them" wearing the entry for ሕፍን "handful".** Its
   live gloss (route `segmentation`, target ይሁቡ, entry n1034) is
   the text of **ሕፍን** (n1034: "subst., proprie: manipulus,
   pugillus…") — whose citation contains our segment: "ይሁቡ፡
   ሐፍሠ፡ በእንቲአሁ፡ δῶρα δοῦναι Jes. 8,20". The form is ይሁቡ, the
   imperfect of **ወሀበ** (n6398 "to give"), + the 3pl suffix:
   "ወኵሎ በከመ ሰአልዎ **ይሁቡሙ** — and all that they asked, **they
   give them**", in a verse whose next clauses run on giving and
   doing God's will. No handful stands in the form. Counter-gloss
   available: **"they give them" (n6398)**. Removed gloss begins:
   "subst., proprie: manipulus, pugillus (vid. ሕፍን፡), sed
   nonnisi contentim usurpari videtur…".
6. **ወግበሩ (1 token: 3M 9:18, item 7's neighbouring verse) —
   "and do" wearing the entry for ዐርቀ "to be made equal /
   reconciled".** Its live gloss (route `dillmann_body`, entry
   n6998) is the text of **ዐርቀ** (n6998: "I,1… aequalem,
   congruum esse… reconciliari"). The form is ወ + ግበሩ, the
   plural imperative of **ገብረ** (n8420 "to do, make"): "**ወግበሩ**
   ፍቃደ ለእግዚአብሔር — **and do** the will of God". No being-made-
   equal stands in the clause. Counter-gloss available: **"and
   do" (n8420)**. Removed gloss begins: "et ዐርቀ፡ I,1 [vicina
   videntur ዐረከ፡ et ዐረየ፡] intransit. ዐርቀ፡ et ዐረቀ፡ aequalem,
   congruum esse…".
7. **በርክሙ (1 token: 3M 9:19, item 7's verse) — "your blessing"
   wearing the entry for አሞሌ "bar of rocksalt".** Its live gloss
   (route `segmentation`, target በር, entry n12485) is the text of
   **በር** the rocksalt bar (n12485: "ʾamole subst. bar of
   rocksalt…"). The clause: "ከመ ኢትኩኑ ውፁዓነ እምዘነ **በርክሙ**
   ቀዲሙ ርስተ አበዊክሙ — so that you are not cast out from this
   **your** former **blessing**, the inheritance of your fathers"
   — በርክሙ stands in apposition to ርስተ "inheritance", and the
   blessing stem is **በረከት** (n3907: "subst.… benedictio").
   No salt bar stands in the clause. Counter-gloss available:
   **"your blessing" (n3907) — MEDIUM** (the form is a truncated
   spelling of በረከትክሙ, the suffix and the parallel fixing the
   sense; stated: the exact string is canon 0× and attested
   nowhere). Removed gloss begins: "ʾamole subst. bar of
   rocksalt ወኮነ፡ ሤጠ፡ ኅልቅ፡ ፴አሞሌ…".
8. **ሐፂነ (1 token: 2M 2:4, item 11's verse) — "iron" wearing
   the entry of the verb that governs it.** Its live gloss (route
   `dillmann_body`, entry n278) is the text of **ለብሰ** (n278:
   "I,1… induere vestem, indutum esse veste") — whose citation
   contains our form as the verb's object: "ልበሱ፡ ሐፂነ፡ Jer.
   26,3" ("they put on iron"). The form is the accusative of
   **ሐፂን** (n4714: "subst.… ferrum"), item 11's object: "እለብስ
   **ሐፂነ** — I will put on **iron**"; the same verse's second
   half carries ሐፂን itself wearing n4714 correctly. No putting-
   on stands in the form. Counter-gloss available: **"iron"
   (n4714)**. Removed gloss begins: "I,1 (ለበሰ፡ occurrit Luc.
   12,7 rom., modo ne errore typographi exscriptum sit) Subj.
   ይልበስ…".
9. **ወደርብዮ (2 tokens: both at 2M 2:4, item 11's verse) — "and
   its shot" wearing the entry for ሄጰ "to hurl whizzing".** Its
   live gloss (route `dillmann_body`, target ሄጰ, entry n97) is
   the text of **ሄጰ** (n97: "I,1… jaculando attingere, ferire")
   — whose citation ends with this very verse's clause:
   "ኢይክህለኒ፡ ሀይጶተ፡ ቀስት፡ ወደርብዮ፡ ኰያንው" (the bow's shot and
   its casting cannot pierce me). The form is ወ + ደርብዮ, the
   verbal noun of **ደርበየ** (n7912: "quadril. I… jaculando
   infigere") + the 3ms suffix; the same verse's በደርብዮ wears
   n7912's own text, its own lexeme. Counter-gloss available:
   **"and its shot" (n7912) — MEDIUM** (the stem and suffix are
   proven and the n97 citation fixes the collocation; the short
   rendering is this pass's composition). Removed gloss begins:
   "I,1 [vicina videntur هَبَّ et هَفَّ flavit ventus; commotus
   fuit (vento)…".
10. **ዘይረድአከ (1 token: 2M 2:5, item 11's neighbouring verse) —
    "who helps you" wearing the entry for ከመ "as, like".** Its
    live gloss (route `dillmann_body`, entry n6045) is the text of
    **ከመ** (n6045: "adv. rel., praep., conj.… ut, sicut,
    quemadmodum"). The form is ዘ + ይረድአከ, the imperfect of
    **ረድአ** (n2347: "I,1… juvare, adjuvare, auxiliari") + the
    2ms suffix: "ወተኃጥእ **ዘይረድአከ** — and you will lack **the
    one who helps you**", in God's threat to the boaster of item
    11's verse. No comparison stands in the form. Counter-gloss
    available: **"who helps you" (n2347)**. Removed gloss begins:
    "adv. rel., praep., conj. [כְּמוֹ, כְּמָא, ܐܰܟܡܳܐ, كَمَا; gramm.
    § 63, a…".
11. **ኀደጊ (1 token: 1M 12:23, item 12's verse) — "you (f.)
    forsook" wearing the entry for ረብሐ "to profit".** Its live
    gloss (route `dillmann_body`, entry n2154) is the text of
    **ረብሐ** (n2154: "I,1… lucrari, lucrificare, utilitatem
    percipere"). The form is the 2fs perfect of **ኀደገ** (n4667:
    "I,1" — the forsaking stem, tritissima in Ge'ez): "እስመ
    **ኀደጊ** ኪያየ ዘፈጠርኩኪ — because **you forsook** me, who
    created you", God to Jerusalem in item 12's woe. No profiting
    stands in the clause. Counter-gloss available: **"you (f.)
    forsook" (n4667)**. Removed gloss begins: "I,1 [amh. ረባ፡ id.,
    رَبِحَ lucratus fuit mercatura; contigua sunt…".

Adjacency notes (verse-mates and near forms, not flags):
**ኢያስተባልሀክሙ** (2M 21:11, glossed with the entry text of
አስተባልሐ n3768, IV,3 "eripiendum curare, liberari jubere", whose
citation is this very passage, "Macc. f. 21" — the lexeme is its
own, so under the batch-41 grain convention the lexicon-dump
display is not flagged); **አሌሳ** (1M 12:22, gloss NULL — the
parallel woe opening item 12's verse-mate; the tail lane graded it
UNRESOLVED in batch 15 and it awaits the walk, not this batch);
**እምትእ / ዛዙ** (3M 9:18, item 7's neighbouring verse — the split
pair እምትእዛዙ "from his commandment": እምትእ carries its ruled
ARTIFACT label, ዛዙ stands gloss-NULL; the pair is settled
bookkeeping, untouched here); **እም4ነፍሳት** (1M 8:13, glossed
"from the four spirits" by Kit ruling — the sibling spelling of
item 15's form, a separate form with its own settled row; the
ነፋስ/ነፍስ divergence between the two spellings is the tail
dossier's own discussion, noted for awareness only); **ለታልየ**
(1M 12:24, gloss NULL — a standing-hold form standing in item 12's
sweep; it stays held, untouched).

**Open questions, not flags.** (a) **በለውከ** (1 token: 3M 2:8,
item 11's neighbouring verse): "ሶበ አንተ **በለውከ** ትእዛዘ
እግዚአብሔር — when you … the commandment of God" — its live gloss
(route `dillmann_headword`, target በለው, entry n12104) is the
fragment "ዘ፡ ሰራውር፡ V.A. inter nomina vestium" (a garment-list
note), which cannot be the clause's sense; the slot wants a verb
of transgressing or breaking, but no Dillmann headword or body hit
for a stem በለወ or ለውከ was located in this pass (canon 0×), so
no counter-gloss can be verified — named as an open question, not
a flag. Leslau remains the unchecked avenue. (b) **ሄጰ** (1 token:
1M 28:36, item 5's verse) — re-noted from batch 49's open
question (c): the verb entry it wears (n97, "to hurl a javelin
whizzing") has no construction to govern in its clause, and no
lexicon attestation for the presentative sense was located;
unchanged by this batch. (c) **ፆር** (1 token: 1M 34:14, item
13's neighbouring verse) — the split tail of the name
ናቡከደነፆር, wearing the verb entry for ፆረ (n9444); its adjacency
to the settled head ናቡከደነ is a standing item awaiting Kit's
word from before this batch, noted here because the verse stands
in the sweep; nothing proposed.

---

## Items 1–15 — the fifteen forms

**Adoption note.** Items marked SETTLED are already glossed in the
live layer; for each, the live gloss was compared against the tail
batch-15 dossier (item 1: the tail store's settled-skips record of
its Kit artifact ruling) and found identical to its
recommendation, and the tail grade is carried as the item's grade.
Items marked HOLD are the tail dossier's UNRESOLVED verdicts,
adopted: the missing evidence is stated exactly, and nothing is
guessed. No item in this batch needs a new ruling to settle it —
the thirteen are done, and the two holds stand open on the evidence
stated.

## 1. ኢዓ — 1M 7:10 (1 token) — SETTLED (tail-record adopted)

**Live gloss: the ruled ARTIFACT label** (route
`kit_ruling_artifact`, recorded target ኢዓቀብከ, entry n7105):
"ARTIFACT: first half of the split word ኢዓቀብከ 'you did not
keep' (ኢዓ + ቀብከ, 1M 7:10); the rejoined verb stands whole at
1M 33:8 in the identical collocation (ዓቀብከ ቃልየ). Not a
standalone word." Provenance: tail store `settled_skips.jsonl`
(Kit artifact ruling; the tail lane skipped the form as already
settled, 2026-12-18).

The verse: "ወለእመ **ኢዓ ቀብከ** ቃሊ ኢያፈቅረከ ኪያሁ — and if **you
did not keep** my word, he will not love you" — the two tokens
ኢዓ and ቀብከ stand adjacent at positions 8–9, both carrying
their ruled artifact labels, the stem **ዐቀበ** (n7105: "I,1…
custodire") verified against the CSV in this pass. Under Kit's
2026-12-19 compound ruling the split is glossed as a compound —
here by the artifact pair, which is this layer's settled form of
that treatment for a negated verb split at its prefix. No action.

## 2. ኢየአምርሩ — 1M 7:29 (1 token) — SETTLED (tail-adopted)

**Live gloss: "they do not provoke, are not embittered"** (route
`kit_ruling`) — identical to the tail batch-15 recommendation,
**MEDIUM**. Tail batch 15, provenance `batch_015.jsonl`.

The tail dossier: negated imperfect + stem analysis — root መረረ /
causative አምረረ (n1206: "I,1… amarescere, amarum esse"; n1207:
"II,1 amarum reddere… dolore exacerbare", citing the exact plural
ያምርሩ at Jer. 51:8, "that they provoke me by the work of their
hands"). Our form = ኢ (negation) + the 3pl imperfect with the
initial የ- spelling variant. Verse 1M 7:29: "ለእለ **ኢየአምርሩ**
ኵነኔሁ ለእግዚአብሔር — to those who **do not provoke / are not
embittered** at the judgment of the Lord". Capped at MEDIUM: the
spelling variant and the four non-unique one-edit targets. Both
entries verified against the CSV in this pass. No disagreement
found; no action.

## 3. ኢያስ — 3M 10:27 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 15, provenance `batch_015.jsonl`.

The verse: "ወሶበ **ኢያስ** ተዳሎነ ንስሐ በዝየ ናስተዳሉ ብካየ ወገዐረ
በህየ በኀበ ኢይበቍዓነ — and when …, repentance is prepared for us
here; we prepare weeping and rebuke there, where it will not
benefit us". Attested: the token stands in the corpus at this
verse. Unknown — and missing exactly: any lexicon attestation for
the form itself (none located); the bulk-run one-edit targets are
eighteen (ኢልያስ, ኢያ, ኢያማ, ኢያሱ, ኢያሱስ…) and none is unique or
fixes this clause, so Route F cannot fire; and no segmentation
into a proven stem + affix analysis survived scrutiny (a
split-word artifact reading was checked against the verse's own
tokenisation — no unsplit doublet occurs in the chapter). The
Wikisource draft renders the clause "If we do not enter into
repentance in this world" without isolating the form — sense
corroboration for the clause, not evidence for the word. **The
missing evidence is a lexicon attestation of the form or a proven
parse.** Leslau remains the unchecked avenue.

## 4. ኢያስተፂንሶሙ — 2M 21:12 (1 token) — HOLD (tail-adopted)

**Tail verdict adopted: UNRESOLVED, no recommendation.** Tail
batch 15, provenance `batch_015.jsonl`.

The verse: "ወለእለሰ ዓቀቡ ሕጎ ወትእዛዞ ወሥርዓቶ **ኢያስተፂንሶሙ**
እምበረከቱ ወይሆቦሙ ኵሎ ዘሰአልዎ — and as for those who kept his law
and commandment and ordinance, he will not … them from his
blessing, and will give them all they asked". The slot demands a
verb of excluding or depriving. Attested: the only Dillmann route
in reach is **ፀንሰ** (n9731: "I,1… gravidam vel praegnantem esse
vel fieri, concipere" — verified against the CSV in this pass),
whose sense does not fit the እምበረከቱ construction, and no
አስተ- derivative of it with an exclusion sense is attested in the
entries checked. The bulk-run one-edit targets (ኢያስተጻንሶሙ,
ኢያስተጼንሶሙ) are two spelling neighbours of the same unverified
stem, neither glossed, so Route F cannot fire. The Wikisource
draft renders the clause "He will not trouble those who kept His
Order and Law" — corroborating the slot's negative polarity only.
Context alone cannot fix a gloss (the "plunder" discipline).
**The missing evidence is an attested stem with the exclusion
sense, or a witness reading.** Leslau remains the unchecked
avenue.

## 5. ኢያቦክ — 1M 28:36 (1 token) — SETTLED (tail-adopted)

**Live gloss: "the Jabbok"** (route `kit_ruling`) — identical to
the tail batch-15 recommendation, **MEDIUM**. Tail batch 15,
provenance `batch_015.jsonl`.

The tail dossier: place-name variant analysis — the verse's
pursuit clause: "ወቀተልዎሙ ደቂቀ እስራኤል እስከ **ኢያቦክ**
ወኢያትረፉ — and the children of Israel killed them **as far as
the Jabbok**, and left none remaining"; እስከ + a place name is
the regular "as far as" construction, and the layer also carries
the still-unglossed compound እምኢያቦቅ ("from the Jabbok") with
the ቅ spelling, confirming the name circulates in this corpus in
both spellings. No verbal parse of a root በከ/ቦከ fits the እስከ
slot. Capped at MEDIUM: the attested form writes ክ for ቅ, the
two one-edit targets (ኢያቦቅ, ኢያቦክሃ) are non-unique, and no
lexicon attestation for this exact ክ spelling was found. No
disagreement found; no action. (Its verse-mate ሄጰ is open
question (b) above.)

## 6. ኢያእመርካ — 3M 4:25 (1 token) — SETTLED (tail-adopted)

**Live gloss: "you did not know"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: negated perfect + verse-address analysis — root
**አእመረ** (n5446: "II,1 cognoscere, nosse, scire", verified
against the CSV in this pass; the entry itself cites the negated
construction ኢያአምር at Koh. 8:5). Our form = ኢ (negation) +
አእመርካ, the 2ms perfect "you knew", with the ያ- spelling of the
negated perfect. Verse 3M 4:25: "ወአንተሰ በትዕቢተ ልብከ ወበግዝፈተ
ክሣድከ **ኢያእመርካ** ለፍኖተ ሰላም ወኢለንስሐ — but you, in the pride
of your heart and the stiffness of your neck, **did not know**
the way of peace, and did not repent" — every surrounding suffix
is 2ms, and the parallel clause ወኢለንስሐ (flag 4 above) is the
same negated 2ms shape. Capped at MEDIUM: the seven non-unique
one-edit targets. No disagreement found; no action.

## 7. ኢይትመዕ — 3M 9:19 (1 token) — SETTLED (tail-adopted)

**Live gloss: "he be provoked to anger"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: truncated-variant + parallel-series analysis —
the root is **አምዕዐ** (n1517: "II,1 ad iram concitare vel
provocare, irritare", Imperf./Subj. ያምዕዕ; verified against the
CSV in this pass); its reflexive/passive ይትመዐዕ/ይትመዓዕ is "to be
provoked to anger", and our form is that stem with the final
syllable unwritten. Verse 3M 9:19: "ከመ **ኢይትመዕ** ላዕሌክሙ
ወከመ ኢያጥፍዕክሙ በምዕር ወኢይቅሥፍክሙ በመዓቱ — so that **he be not
provoked to anger** against you, and so that he not destroy you
in a moment and strike you with anger" — a series of three
parallel negative purpose clauses in the anger vocabulary of the
same root field. Capped at MEDIUM: the two one-edit targets
(ኢይትመዐዕ, ኢይትመዓዕ) are non-unique and the attested form lacks
the final syllable of both. No disagreement found; no action.

## 8. ኢይትኋለቍ — 1M 8:29 (1 token) — SETTLED (tail-adopted)

**Live gloss: "it cannot be numbered, counted"** (route
`kit_ruling`) — identical to the tail batch-15 recommendation,
**MEDIUM**. Tail batch 15, provenance `batch_015.jsonl`.

The tail dossier: variant analysis — **ተኈለቈ** (n4416: "III,2…
numerari, enumerari", verified against the CSV in this pass; the
entry itself cites this exact negated construction, "እስከ፡
ኢይትኈለቍ፡, v. ኢይትኌለቍ፡ Gen. 16,10", and ዘኢይትኌለቍ
"ἀναρίθμητος", unnumberable). Our form writes ኋ for the entry's
ኈ/ኌ. Verse 1M 8:29, the growth catalogue: "ወቈፅልዕ ወብርዕ
ወኃሠር ወቅርንብ **ኢይትኋለቍ** ለከ — the shoots and leaves **cannot
be numbered** for you; but see how much the sin of the one who
sowed you has multiplied". Capped at MEDIUM on the spelling
variant alone: the two one-edit targets are non-unique, so Route
F does not fire. No disagreement found; no action. (Its
verse-mate ኅጠቱ "its grain (seed)" was a batch-47 item, settled
there.)

## 9. ኢይትዌለጡ — 2M 16:8 (1 token) — SETTLED (tail-adopted)

**Live gloss: "they are not changed, do not change"** (route
`pace_high`) — identical to the tail batch-15 recommendation,
**HIGH**. Tail batch 15, provenance `batch_015.jsonl`.

The tail dossier: lexicon attestation for the negated singular +
proven plural suffix — **ተወለጠ** (n6452: "III,2 mutari,
commutari, transformari", verified against the CSV in this pass)
cites the exact negated form ኢይትዌለጥ at Mal. 3:6; Ps. 101:28;
Hebr. 1:12. Our form is that same form with the regular 3pl
imperfect suffix -ኡ. The same verse carries the singular itself
in parallel: "እንዘ **ኢይትዌለጡ** በገባርያነ እኪት… ወገባርያነ እኪት
እንዘ ኢይትዌለጥ በገባርያነ ሠናይ — while **they are not changed**
among the workers of evil… and the workers of evil, while he is
not changed among the workers of good" — plural and singular
side by side in identical slots, fixing person and number
exactly. No disagreement found; no action.

## 10. ኢይክኃሉ — 3M 2:7 (1 token) — SETTLED (tail-adopted)

**Live gloss: "they cannot, are not able"** (route `kit_ruling`)
— identical to the tail batch-15 recommendation, **MEDIUM**.
Tail batch 15, provenance `batch_015.jsonl`.

The tail dossier: negated imperfect + spelling-variant analysis
— **ክሀለ** (n5967: "I,1, Imperf. usually ይክል, Subj. ይክሀል,
posse, valere"; the CSV headword is spelled ክህለ and the entry
itself notes the ከሀለ variant — verified in this pass). Our form
= ኢ (negative) + the 3pl imperfect, with ኃ written for ሀ. Verse
3M 2:7: "ከመ **ኢይክኃሉ** ድኂነ — so that **they cannot** be
saved, and I will drive them from the ways of the Lord" — the
negative-ability reading is the only parse the clause admits.
Capped at MEDIUM: the stem identification is certain but the
attested spelling is a variant, and the two one-edit targets are
non-unique. No disagreement found; no action.

## 11. እለብስ — 2M 2:4 (1 token) — SETTLED (tail-adopted)

**Live gloss: "I will put on, wear"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: stem + spelling-variant analysis — **ለብሰ**
(n278: "I,1, Subj. ይልበስ, induere vestem, indutum esse veste",
verified against the CSV in this pass). The regular 1sg
subjunctive counterpart of ይልበስ is እልበስ; our form carries the
same stem ለብስ with the vowel on ለ. Verse 2M 2:4, the boaster's
speech: "ወትብልኑ **እለብስ** ሐፂነ ወኢይክለኒ ሂጵተ ቀስት ወደርብዮ — and
you say to me: **I will put on** iron, and the shot of the bow
and its casting cannot pierce me" — a first-person boast of
wearing iron as armour, exactly the ለብሰ + accusative-of-garment
construction the entry records (its own citation "ልበሱ፡ ሐፂነ፡
Jer. 26,3" is flag 8's form). Capped at MEDIUM: the vowel
placement differs from the expected 1sg subjunctive and the
seven one-edit targets are non-unique. No disagreement found; no
action. (Its verse carries flags 8 and 9.)

## 12. እሌለኪ — 1M 12:23 (1 token) — SETTLED (tail-adopted)

**Live gloss: "woe to you (f.)"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: segmentation + lexicon analysis — እሌ is the
spelling variant of **አሌ** (n5384: "interj. dolentis vel
minantis: vae", the entry stating it is followed by the
preposition ለ; verified against the CSV in this pass), and ለኪ
"to you (f.)" is glossed in the live layer. Verse 1M 12:23,
opening the verse: "**እሌለኪ** ወለተ ኢየሩሳሌም ኅሥርተ — **Woe to
you**, daughter of Jerusalem, you are shamed, because you
forsook me who created you" — God addressing Jerusalem as a
woman, the feminine suffixes -ኪ running through the verse, so
the feminine ለኪ is exact; the chapter's parallel woe at 12:22
uses አሌሳ in the same construction. Capped at MEDIUM: the
initial-vowel spelling variant and the five non-unique one-edit
targets. No disagreement found; no action. (Its verse carries
flag 11.)

## 13. እመንፈሰ — 1M 34:15 (1 token) — SETTLED (tail-adopted)

**Live gloss: "from the spirit of"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: compositional parse — እም (from) + መንፈሰ, the
construct "spirit of" (**መንፈስ** n5329: "subst.… spiritus";
መንፈሰ is glossed "spirit of" in the live layer; both verified
in this pass). Under Kit's 2026-12-19 compound ruling this is
the compound treatment: the composed form carries the composed
gloss. Verse 1M 34:15: "ወአልቦ ዘይትኀባዕ **እመንፈሰ** እግዚአብሔር
አላ የአምር ኵሎ — and there is nothing hidden **from the Spirit
of** God, but he knows everything", in a passage whose whole
point is that whoever has the Spirit of God knows all hidden
things. Capped at MEDIUM per the እምኬሎሙ precedent: the eight
one-edit targets are non-unique, so no Route F HIGH. No
disagreement found; no action.

## 14. እሙንት — 1M 12:5 (1 token) — SETTLED (tail-adopted)

**Live gloss: "they (fem.)"** (route `kit_ruling`) — identical
to the tail batch-15 recommendation, **MEDIUM**. Tail batch 15,
provenance `batch_015.jsonl`.

The tail dossier: same-verse variant analysis — እሙንቱ stands in
this same verse, glossed in the live layer from Dillmann
(n5485: "ii, እማንቱ: eae, vid. sub ውእቱ") as the feminine plural
pronoun "they"; our form is its spelling variant without the
final -ኡ vowel letter, in the identical syntactic slot before
the plural relative እለ: "ዓፀደ ወይነ ሰዶም እሙንቱ ሐረገ ወይን ገሞራ
**እሙንት** እለ ኢይፈርዩ አስካለ ጥዑመ — the vine of Sodom — they —
the shoot of the vine of Gomorrah — **they** — which do not bear
sweet clusters". The doublet and the parallel slots fix the
sense. Capped at MEDIUM: the five one-edit targets are
non-unique, and the doublet target's layer gloss is lexicon entry
text, not a short gloss, so the doublet HIGH does not fire
cleanly. No disagreement found; no action.

## 15. እም4ነፋሳት — 1M 8:14 (1 token) — SETTLED (tail-adopted)

**Live gloss: "from the four winds"** (route `kit_ruling`) —
identical to the tail batch-15 recommendation, **MEDIUM**. Tail
batch 15, provenance `batch_015.jsonl`.

The tail dossier: compositional parse — እም (from) + 4 (፬, the
digit written in the text) + ነፋሳት, the plural of **ነፋስ**
(n5325: "subst., Pl. ነፋሳት, ventus"; verified against the CSV
in this pass). Under Kit's 2026-12-19 compound ruling the
composed form carries the composed gloss. Verse 1M 8:14: "ወሶበ
ነበበ ከመዝ በአሐዱ ቃል ተጋብኡ **እም4ነፋሳት** — when he spoke thus
with one word, they gathered **from the four winds**"; the
command itself at 1M 8:13 spells the same word እም4ነፍሳት
(without አ; that sibling form carries its own settled gloss,
"from the four spirits" — adjacency note above), and the
chapter's series fixes the sense: the four gathered sources are
water, sun, earth and wind (1M 8:15–17), the Ezekiel 37 pattern.
Capped at MEDIUM: the parallel occurrence is a spelling variant
and the one-edit targets are non-unique. No disagreement found;
no action.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / state |
|---|---|---|---|---|
| 1 | ኢዓ | 1M 7:10 | Ruled ARTIFACT label stands (split of ኢዓቀብከ "you did not keep", with ቀብከ) | SETTLED — Kit artifact ruling via tail settled-skips record (ዐቀበ n7105) |
| 2 | ኢየአምርሩ | 1M 7:29 | "they do not provoke, are not embittered" | SETTLED — tail-adopted MEDIUM (መረረ/አምረረ nn1206/1207; የ- spelling variant; four non-unique one-edit targets) |
| 3 | ኢያስ | 3M 10:27 | HOLD — no recommendation | Tail-adopted UNRESOLVED (no lexicon attestation; eighteen non-unique one-edit targets; no proven parse — missing evidence: an attestation or a proven parse) |
| 4 | ኢያስተፂንሶሙ | 2M 21:12 | HOLD — no recommendation | Tail-adopted UNRESOLVED (the only stem in reach, ፀንሰ n9731 "conceive", does not fit; no attested አስተ- derivative with the exclusion sense — missing evidence: an attested stem or a witness reading) |
| 5 | ኢያቦክ | 1M 28:36 | "the Jabbok" | SETTLED — tail-adopted MEDIUM (place name; ክ for ቅ; እምኢያቦቅ doublet in the layer; two non-unique one-edit targets) |
| 6 | ኢያእመርካ | 3M 4:25 | "you did not know" | SETTLED — tail-adopted MEDIUM (አእመረ n5446; negated 2ms perfect; seven non-unique one-edit targets) |
| 7 | ኢይትመዕ | 3M 9:19 | "he be provoked to anger" | SETTLED — tail-adopted MEDIUM (አምዕዐ n1517; truncated variant; parallel anger series in the verse) |
| 8 | ኢይትኋለቍ | 1M 8:29 | "it cannot be numbered, counted" | SETTLED — tail-adopted MEDIUM (ተኈለቈ n4416 cites the negated construction; ኋ spelling variant) |
| 9 | ኢይትዌለጡ | 2M 16:8 | "they are not changed, do not change" | SETTLED — tail-adopted HIGH (ተወለጠ n6452 cites the exact negated singular; regular 3pl suffix; same-verse singular parallel) |
| 10 | ኢይክኃሉ | 3M 2:7 | "they cannot, are not able" | SETTLED — tail-adopted MEDIUM (ክሀለ n5967; ኃ for ሀ variant; two non-unique one-edit targets) |
| 11 | እለብስ | 2M 2:4 | "I will put on, wear" | SETTLED — tail-adopted MEDIUM (ለብሰ n278; 1sg subjunctive with shifted vowel; seven non-unique one-edit targets) |
| 12 | እሌለኪ | 1M 12:23 | "woe to you (f.)" | SETTLED — tail-adopted MEDIUM (አሌ n5384 + ለኪ; እሌ initial-vowel variant; five non-unique one-edit targets) |
| 13 | እመንፈሰ | 1M 34:15 | "from the spirit of" | SETTLED — tail-adopted MEDIUM (compound እም + መንፈሰ; መንፈስ n5329; eight non-unique one-edit targets) |
| 14 | እሙንት | 1M 12:5 | "they (fem.)" | SETTLED — tail-adopted MEDIUM (same-verse doublet እሙንቱ, n5485; five non-unique one-edit targets) |
| 15 | እም4ነፋሳት | 1M 8:14 | "from the four winds" | SETTLED — tail-adopted MEDIUM (compound እም + ፬ + ነፋሳት; ነፋስ n5325; 1M 8:13 spelling variant) |

**Flags: 11 wrong live glosses, 12 tokens** (flags 1–3 at
3M 10:27; flag 4 at 3M 4:25; flags 5–6 at 3M 9:18; flag 7 at
3M 9:19; flags 8–9 at 2M 2:4; flag 10 at 2M 2:5; flag 11 at
1M 12:23), each with a verified counter-gloss (flags 4, 7 and 9
at MEDIUM / MEDIUM-top; the rest rest on a headword stem whose
entry or citation fixes the form). **Cascades: none** (no class
record hits for the fifteen or their stems; the ይሰግዱ chain
re-checked, standing, untouched). **Open questions for Kit:**
(a) በለውከ (3M 2:8) — worn gloss a garment-list fragment, no
counter-gloss verifiable, Leslau unchecked; (b) ሄጰ (1M 28:36) —
re-noted from batch 49, unchanged; (c) ፆር (1M 34:14) — the
standing split-name adjacency item. The two holds (items 3–4)
also stand open on the evidence stated in their sections.

---
RULED by Kit 2026-12-19 02:53 PT: "Proceed with batch 51 as recommended and correct the flagged errors" — 11 corrections approved; no new glosses; holds ኢያስ and ኢያስተፂንሶሙ stay open. Apply is combined with batches 50-57 into one transaction.
