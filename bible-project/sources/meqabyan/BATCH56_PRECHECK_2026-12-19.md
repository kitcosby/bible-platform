# Batch 56 pre-check dossiers — 2026-12-19

The next fifteen front-list bulk-run MEDIUM forms after batch 55, in
list order. Research only — nothing here is a ruling and nothing has
been written to the gloss layer. Batch 56 is indices 390–404 of
`BULK_RUN_2026-12-14.json`'s medium list (739 forms, tokens
descending). **The two ends have met on this stretch too**: the tail
pace job's batches 13 and 14 (closed and applied 2026-12-18) already
dossier thirteen of these fifteen forms, and the coordination check
in this pass — live layer read-only (`bible_v2.db`, `mode=ro`) plus
the tail store on Lampy (`/home/mcpgw/projects/meqabyan-study/
residue_batches/`, state read this pass: batch 16 in progress at
70/120, `tail_next` 1170/1,183) — found **thirteen of the fifteen
already glossed live, in every case with exactly the tail batch-13
or batch-14 recommendation** (the MEDIUMs applied under Kit's
2026-12-18 standing approval for tail-batch mediums, the HIGHs
under the 2026-12-14 blanket approval). Per the coordination
instruction, the tail recommendations and grades are **adopted** for
those thirteen — cited as provenance, not re-derived — and no
disagreement with the lexicon evidence visible in this pass was
found for any of them. The remaining two (ወሊቱኒ, ወሐሰትያ) have
**no tail dossier** (neither appears in tail batches 16, 17 or the
open `batch_current.jsonl`, grepped this pass) and are still
gloss-NULL live; they are worked fresh in this pass: ወሐሰትያ
carries a new MEDIUM recommendation, ወሊቱኒ is a HOLD with the
missing evidence named. Live glossed totals verified in this pass,
read 2026-12-19: **4,958 forms / 13,878 tokens** (null-gloss
residue 4,318 forms / 8,416 tokens of 9,276 forms / 22,294 tokens
in all; the FK baseline is the standing 176,042, not re-run in this
read-only pass). This dossier is held outside the bible-project
tree until presented, per the batch-38 precedent.

Class-approval check (Kit, 2026-12-15): the two open forms, plus
their candidate stems, were searched against the recorded class
lists (`recorded_classes.json` R1/R2; `classes_parsed.json`
constructs / chainsA / chainsB) as form, stem and target — no hits
for ወሊቱኒ, ሊቱኒ, ወሐሰትያ, ሐሰትያ or ሰሐትያ. The settled thirteen
were class-handled at their tail closes. **No cascade is
expected**: the one new recommendation (item 7, ወሐሰትያ) records
target አስሐትያ, and no gloss-NULL row in the layer records target
ሐሰትያ, ሰሐትያ or አስሐትያ (checked this pass), so no recorded chain
fires if it settles; the four flag corrections replace glosses on
already-glossed forms and cannot cascade. The ይሰግዱ chain was
re-checked: it still stands gloss-NULL (route `segmentation`,
recorded target ሰግዱ, at 1M 19:7), its standing rejection on
person-marking unchanged, and nothing in this batch touches it.
None of the fifteen is a standing-hold form (ለሌሎሙ, ለታልየ, ሉብኦ,
ሙኮኑ, ሰበዎተ, ስዕዎ, ፈንዎቶሙ, በጎድ).

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings
only where a word genuinely carries dual meanings; otherwise a
single rendering. The one new recommendation in this dossier is a
single rendering. (Four of the adopted tail glosses — items 8, 10,
12, 15 — carry slash wordings from the tail lane, applied
2026-12-18 under the standing approval with Kit's wordings
preserved; they are reported as they stand, not re-opened here.)
Compound rule (Kit, 2026-12-19): compound/split forms receive a
gloss as compounds; all fifteen forms in this batch are ወ-
compounds, and the adopted tail dossiers already treat them so.

Grading discipline (binding): HIGH only on lexicon attestation for
the form itself, an unambiguous stem + proven-affix analysis, a
same-verse spelling doublet, or a unique one-edit variant target.
Context-only inference caps at MEDIUM. No evidence = HOLD with the
missing evidence stated exactly. Attested / inferred / unknown are
stated separately throughout.

Sources: the tail store dossiers (`batch_013.jsonl`,
`batch_014.jsonl` on Lampy — the provenance for the thirteen
adopted items); Dillmann via `tables/dillmann/dillmann_entries.csv`
(entry numbers cited and verified against the CSV headwords) and
`dillmann_index.json`; the corpus itself (`bible_v2.db`:
`meqabyan_words` + `verses` + `meqabyan_gloss`, read-only); the
Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (ወሊቱኒ and ወሐሰትያ
spot-checked in LIT5840SecondEthioMaccabees.xml with the grid's
spelling — both stand); canon counts from `canon_forms.json`
(`forms` subdict). All fifteen exact forms are canon 0×. The
Wikisource community draft (CC BY-SA 4.0, via Amharic) was checked
for both open items from the verified unit files
(`wikisource_2m_units.json`): at 2M 15:20 the draft renders the
torment list "fire, sulphur, whirlwinds, **frost**, hail, and
sleet" — a one-to-one match with the grid list, corroborating
item 7's slot; at 2M 20:9 the draft fuses the verse ("He is alone
among demons, and there is no one who knows him") and gives
ወሊቱኒ no separate rendering, so **no draft corroboration** is
claimed for item 1. Leslau's CDG was not located for either open
item and remains the unchecked avenue, as stated on each.

The batch's shape: thirteen settled forms whose tail dossiers
stand, one new MEDIUM recommendation, one hold, and a flag haul of
**four wrong live glosses, 7 tokens** — all four in just two
verses (2M 20:9 and 1M 15:10), headlined by ዘየአምር "who knows"
(3 tokens) wearing the entry for ሾተል "dagger", whose own citation
translates our form's phrase, and ያድኅንዎሙ "that they may save
them" (2 tokens) wearing the entry for ድቀት "ruin", whose own
citation at Job 33:17 uses our form in our sense.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Four flags, 7 tokens in all. Every row below was re-read from the
live DB in this pass, and every occurrence of each flagged form was
checked in the corpus; all four carry non-null glosses, so any
correction Kit orders **replaces** an existing gloss and changes no
totals. The sweep covered each item's verse and its immediate
neighbours (±1 verse); it did not range further, and that bound is
stated plainly. The mechanisms are the standing ones:
citation's-other-member matches (flags 1, 2) and wrong-entry
attachments on segmentation/dillmann-body briefs (flags 3, 4). No
overlap with flags filed by batches 42–49 was found.

1. **ዘየአምር (3 tokens: 2M 20:9, item 1's verse; 3M 9:3; 3M 9:4) —
   "who knows" wearing the entry for ሾተል "dagger".** Its live
   gloss (route `dillmann_body`, entry n12464) is the text of
   **ሾተል** (n12464: "šotal, ሾታል šotāl, ሾተል šotal, ሾቶል šotol
   subst. dagger") — a two-edged knife. The form occurs inside that
   entry only as a word in its long citation: "እግዚአብሔር፤ ማእምረ፡
   ኅቡአት፡ ዘየአምር፡ እምቅድመ፡ ይኩን…" — which the entry itself
   translates "Der Herr, **der das Verborgene kennt**, bevor es
   geschieht" ("the Lord, **who knows the hidden things**, before
   it happens"). The form is ዘ + the imperfect of **አእመረ**
   (n5446: "II,1 cognoscere, nosse, scire — to know, perceive"),
   and all three occurrences read the same: "አልቦ ዘየአምር — there
   is none **who knows**" (2M 20:9); "አልቦ ዘየአምር ፍኖቶ ዘእንበለ
   እግዚአብሔር ባሕቲቱ — none **knows** its way except God alone"
   (3M 9:3); "ወመኑ ዘየአምር ምሕዋረ ነፍሰ — and who **knows** the
   wandering of the soul…" (3M 9:4). No dagger stands in any of
   the three clauses. Counter-gloss available: **"who knows"
   (n5446) — HIGH** (the lexicon's own citation translates the
   phrase; stem + proven relative prefix; all occurrences agree).
   Removed gloss begins: "šotal, ሾታል፡ šotāl, ሾተል፡ šotal,
   ሾቶል፡ šotol subst. dagger እግዚአብሔር፤ ማእምረ፡ ኅቡአት፡ ዘየአምር…".
2. **ያድኅንዎሙ (2 tokens: 1M 15:10, item 2's verse; 2M 3:29) —
   "that they may save them" wearing the entry for ድቀት "ruin,
   fall".** Its live gloss (route `segmentation`, target ያድኅን,
   entry n6760) is the text of **ድቀት** (n6760: "subst.… casus,
   lapsus, ruina, (exitium) — fall, ruin, destruction") — and that
   entry's own citations contain our form in our sense: "ያድኅን፡
   ሥጋሁ፡ እምድቀት፡ Job 33,17" ("**that he may save** his flesh
   **from ruin**"). The form is the subjunctive of **አድኅነ** (II,1
   causative of **ድኅነ**, n8024: "I,1… salvum evadere — to escape
   safe"; II,1 "to save, deliver") + the 3mpl object suffix, and
   both occurrences are plural-subject purpose clauses: "ተሰነኣዉ
   ከመ ይሑሩ ወከመ ያድኅንዎሙ — they prepared themselves to go and
   **to save them**" (1M 15:10); "…መሳፍንተ ከመ ያድኅንዎሙ መሳፍንት —
   …princes, **that the princes may save them**" (2M 3:29). No
   ruin stands in the form. Counter-gloss available: **"that they
   may save them" (n8024, II,1) — HIGH** (the bare form ያድኅን is
   cited in the lexicon at Job 33:17 in exactly this sense; stem
   and suffix analysis unambiguous). Removed gloss begins:
   "subst., fem. et m., Pl. ድቀታት፡ casus, lapsus, ruina,
   (exitium), hominis: Luc. 2,34…".
3. **ወንመጡ (1 token: 1M 15:10, item 2's verse) — "and we will
   give up" wearing the entry for ደለወ "to weigh".** Its live
   gloss (route `segmentation`, target ንመጡ, entry n7802) is the
   text of **ደለወ** (n7802: "I,1, Subj. ይድሉ፡… librare, pendĕre,
   ponderare — to weigh, balance"). But ደለወ contains no መ: its
   1pl imperfect could only be ንደሉ. The form is ን + the
   imperfect stem of **መጠወ** (n1641: "I,2… porrigere, praebere,
   ministrare — to hand over, present, give"; the entry itself
   cites the imperfect shapes "አልቦ፡ ዘይሜጥወኪ፡ እዴሁ Jes. 51,18"
   and "መጥወኒ፡ እዴከ"), and the clause fixes the sense: "ወተበሀሉ
   ንሑር ወንመጡ ነፍስነ ለሞት በእንተ እሉ — and they said to one
   another: let us go **and give up our souls to death** for
   these" — the brothers' resolve in the same speech as flag 2.
   No weighing stands in the clause. Counter-gloss available:
   **"and we will give up" (n1641) — HIGH** (unambiguous stem +
   proven 1pl prefix; the recorded target's stem cannot produce
   the form). Removed gloss begins: "I,1, Subj. ይድሉ፡, Transit.:
   librare, pendĕre, ponderare, c. Acc.: እለ፡ ትደልውዎ፡
   በመዳልው…".
4. **ወሐመልማለ (1 token: 1M 21:13, item 15's verse) — "and green
   growth" wearing the entry for ፈውስ "healing, medicine".** Its
   live gloss (route `dillmann_body`, entry n10052) is the text of
   **ፈውስ** (n10052: "subst. (m.), Pl. ፈውሳት፡ medela, sanatio,
   curatio — healing, remedy"). The form is ወ + **ሐመልማለ**, the
   construct shape of **ሐመልማል** (n536: "subst.… viror, viride,
   viriditas — greenness, green growth": Job 8:11 βούτομον;
   "ኀበ፡ ሐመልማል፡ ይዴግን፡ (παντὸς χλωροῦ) Job 39,8 — where green
   growth of every kind sprouts"). The verse is a vegetation list
   in a prayer: "ወዘበፀደይ ወመፀዉ ወሣዕረ ወሐመልማለ ወዘበበአግዋሊሁ ከመ
   ይትፈሥሑ ሕዝብከ — and the spring growth, and the sprouts, and the
   grain, **and the green growth**, and that which is among its
   shoots, that your people may rejoice" — flanked by item 15
   (ወመፀዉ "and what sprouts") and ወሣዕረ "and grain" (glossed in
   the layer). No medicine stands in the list. Counter-gloss
   available: **"and green growth" (n536) — HIGH** (headword stem
   attested; ወ- prefix and construct shape proven; the list fixes
   the sense). Removed gloss begins: "subst. (m.), Pl. ፈውሳት፡
   medela, sanatio, curatio: ፈውስ፡ ይከውነከ፡ ለሥጋከ…".

Adjacency notes (verse-mates and near forms, not flags):
**ዘየአምሮ** (1 token at 2M 20:8, item 1's neighbouring verse,
gloss NULL — the same stem with the 3ms suffix, awaiting the walk;
flag 1's correction does not touch it); **ያድኅን** family forms at
2M 20:10's neighbour verses stand gloss-NULL and untouched;
**ባሕቲቱ** (2M 20:9, gloss NULL — item 1's verse-mate, unresolved);
**ወተይ** (2M 15:20, gloss NULL — item 7's list-mate, rendered
"sulphur" by the Wikisource draft; no attestation was sought for
it in this pass and none is claimed); **ወደደክ / ደደክ** (2M 15:20
and 2M 15:5 — the form wears its own headword's entry text, n8168
"frigus recreans… vapor congelatus pruinae similis", so under the
flag criterion it is not flagged; noted because tail batch 13's
dossier read ደደክ contextually as "crushing" beside ወመርቂ at
15:5 — the tension is the layer's, and this pass does not propose
to move it); **አሰሐትያ** (2M 15:5, glossed by Kit variant ruling
with the n5547 cross-reference text "nix, pruina, grando" — item
7's same-chapter parallel, standing as ruled).

**Open questions, not flags.** None beyond item 1's hold. The
passage-level question the hold turns on — whether a first-person
speaker stands behind 2M 20's teaching voice, which would settle
the suffixed-preposition reading of ወሊቱኒ — is a manuscript/
context question for the book as a whole, not a gloss-layer
question, and is named on item 1 rather than opened separately.

---

## Items 1–15 — the fifteen forms

**Adoption note.** Items marked SETTLED are already glossed in the
live layer; for each, the live gloss was compared against the tail
batch-13 or batch-14 dossier (as preserved in the live row's
evidence) and found identical to its recommendation, and the tail
grade is carried as the item's grade. Item 7 marked
RECOMMENDATION is this pass's new work, derived here. Item 1
marked HOLD states its missing evidence exactly; nothing is
guessed.

## 1. ወሊቱኒ — 2M 20:9 (1 token) — HOLD

**No recommendation.** Live state: gloss NULL, route `unresolved`
("pass residue: no attestation survived the passes"). No tail
dossier exists for this form.

The verse opens with the form: "ወሊቱኒ አልቦ ዘየአምር አላ ባሕቲቱ
ማዕከለ መላእክተ ጽልመት — ወሊቱኒ: there is none who knows, except
he alone, in the midst of the angels of darkness". The chapter
teaches about a man misled by demons (20:8: he turns right and
left and finds no one who knows him); 20:10 turns to the angels of
light sent to the righteous. Attested: the form stands in the TEI
(LIT5840) with the grid's spelling, and its near-twin ወሊተኒ
stands at 3M 1:23, likewise verse-initial before a first-person
clause ("ወሊተኒ ኢየኃዝነኒ ተኃጕሎቶሙ — ወሊተኒ, I am not saddened by
their perishing…", God speaking to the devil); the base ሊተኒ is
itself a canon word (8× canon; ወሊተኒ 10× canon), occurring inside
three Dillmann citations — "አልቦኑ፡ አባ፡ ዘአትረፍከ፡ በረከተ፡ ሊተኒ
Gen. 27,36" ("have you not reserved a blessing **for me**?"),
"ከማሁ፡ ሊተኒ፡ ይዳደቀኒ Koh. 2,15" ("so it happens **to me**
also"), "ሊተኒ፡ ይኄይሰኒ፡ መዊት 1 Cor. 9,15" ("it is better **for
me** to die") — in every case a suffixed-preposition shape, "for
me / to me". Inferred: ወሊቱኒ is plausibly ወ + that same
suffixed preposition (with the ዑ vowel spelling), "and for me /
as for me" — which fits 3M 1:23's first-person speech exactly.
Unknown — and missing exactly: (i) no Dillmann headword or Leslau
entry attests ሊተኒ or ሊቱኒ as a form (the citations above are
the only lexicon sightings; neither shape is a headword in the
CSV, and canon gives counts, not glosses); (ii) no first-person
speaker is established in 2M 20's teaching voice at v9, so the
"as for me" reading cannot be confirmed from this verse, and the
Wikisource draft fuses the verse without rendering the form;
(iii) the bulk-run one-edit targets are four and non-unique
(ወሊቅኒ, ወሊተኒ, ወሎቱኒ, ወቤቱኒ), so the one-edit route cannot
fire — and the closest of them, ወሊተኒ, is itself unglossed.
**The missing evidence is a lexicon attestation of the base
ሊተኒ/ሊቱኒ (Leslau CDG is the unchecked avenue), or a witness/
context establishing a first-person speaker at 2M 20:9.** A
discourse-word gloss banked on the 3M parallel alone would be
context-only inference across books; the discipline refuses it.

## 2. ወላህያን — 1M 15:10 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and the beautiful ones"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl` (applied 2026-12-18 under
Kit's standing approval for tail-batch mediums).

The tail dossier: stem + plural analysis with a Dillmann-attested
spelling variant — ለሀየ is itself a Dillmann entry (n178: "nitidum
esse vid. sub ለሐየ"), the ሀ-spelling of ለሐየ I,1 (n210: "nitidum,
pulchrum, venustum esse — to be shining/beautiful"), the same stem
as item 3. The -ያን plural-adjective pattern is paralleled in this
very verse by ሠናያን ("the good ones"), and v8 describes the same
brothers as ሠናይ ላህዮሙ ("good, their beauty"). Verse 1M 15:10:
"ወእሙንቱሰ አኃው ሠናያን ወላህያን ተሰነኣዉ ከመ ይሑሩ ወከመ ያድኅንዎሙ — and
those brothers, the good ones **and the beautiful ones**, prepared
themselves to go and to save them" (the purpose verb is flag 2's
form). Capped at MEDIUM: the exact form is not lexicon-attested
and the bulk-run one-edit targets are five, none unique. No
disagreement found; no action. (Flags 2 and 3 stand in this
item's verse.)

## 3. ወላሕያን — 1M 15:14 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and the beautiful ones"** (route `kit_ruling`) —
identical to the tail batch-14 recommendation, **MEDIUM**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: stem analysis + verse parallelism — ላሕይ-
plural in -ያን from ለሐየ I,1 (n210, as item 2), paralleled inside
this verse by ሠናያን ("the good ones") and እኩያን ("the evil
ones"). Verse 1M 15:14: "አኃው ሠናያን ወላሕያን ድኅኑ… ወእሙቱሰ እኩያን
ተቀጥቀጡ — the good brothers **and the beautiful ones** were
saved… while the evil ones were crushed". Capped at MEDIUM: the
exact plural form is not itself lexicon-attested. No disagreement
found; no action.

## 4. ወላደየት — 1M 28:46 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and she put (ashes) on her head"** (route
`kit_ruling`) — identical to the tail batch-14 recommendation,
**MEDIUM**. Tail batch 14, provenance `batch_014.jsonl`.

The tail dossier: context + non-unique variant analysis — the
bulk-run one-edit targets are ወወደየት and ወደየት, both from ወደየ
I,1 (n6767: "jacere, projicere; injicere — to throw, put", e.g.
"ወደየ ውስተ መምጠቂሁ — he put (stones) into his pouch", 1 Sam
17:40). Verse 1M 28:46, Esther in mourning: she wore sackcloth,
"ወነጸፈተ ሐመደ ወላደየት ርእሳ ወኢተቀብዓት መዓዛ — spread ashes **and
put (them) on her head**, and did not anoint herself with
perfume". The sense fits the mourning sequence exactly, but with
two one-edit candidates the target is not unique, so the HIGH
route does not fire. No disagreement found; no action.

## 5. ወሌሊትሰ — 1M 8:19 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and the night, as for it"** (route `pace_high`) —
identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl` (applied under the
2026-12-14 blanket approval).

The tail dossier: same-verse spelling doublet + unambiguous stem
+ proven-affix analysis — ወ + ሌሊት + the enclitic ሰ ("as for
it"). ሌሊት is glossed "night" in the live layer (Dillmann
headword), and the bare stem occurs again in this very verse
("ጽልመተ ሌሊት", "the darkness of night"). Verse 1M 8:19, the
resurrection likened to the night: "ወሌሊትሰ አምሳለ ዝንቱ ዓለም
ዘጽልመት… ወኵሉ ዓለም ይነውም ቦቱ እስመ ጽልመተ ሌሊት ደፈኖሙ — **and the
night, as for it**, is the likeness of this world of darkness…
for the darkness of night covered them". No disagreement found;
no action.

## 6. ወልቦሙሰ — 1M 36:25 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and their heart, as for it"** (route `pace_high`)
— identical to the tail batch-14 recommendation, **HIGH**. Tail
batch 14, provenance `batch_014.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis — ወ +
ልቦሙ + the enclitic ሰ (the same pattern as tail batch 13's HIGH
ወአቤልሰ). ልብ is a Dillmann headword glossed "heart"; ልቦሙ is
itself recorded in the layer with the unique segmentation parse
ልቦ + ሙ ("their"). Verse 1M 36:25: "ወልቦሙሰ ዘልፈ ይርኅቅ
እምእግዚአብሔር ወአልቦሙ ተስፋ ለድኂን — **and their heart, as for it**,
is always far from God, and they have no hope of salvation". No
disagreement found; no action.

## 7. ወሐሰትያ — 2M 15:20 (1 token) — RECOMMENDATION

**Recommendation: "and frost" — MEDIUM.** Live state: gloss NULL,
route `unresolved`. No tail dossier; this item is this pass's new
work. Target: አስሐትያ (Dillmann n2502).

The verse is the torment catalogue of the judgment: "ወበአፍአ
ሥጋሆሙኒ እሳት ወተይ ወመንፈስ ዓውሎ ወሐሰትያ ወበረድ ወደደክ ዘይዞንም
ላዕሌሆሙ — and outside their flesh: fire, and sulphur (ወተይ,
unglossed), and a stormy wind, **and frost**, and hail, and cold,
which rain down upon them". Attested: the frost lexeme itself is
a Dillmann headword — **አስሐትያ** (n2502: "nix, pruina, grando,
gelicidium, gelu, glacies — snow, frost, hail, freezing, ice";
cross-referenced at n5547), canon 23×, and it stands in this
layer already, at this chapter's own earlier catalogue (2M 15:5,
"አመ ዕለተ አሰሐትያ — on the day of frost", the spelling አሰሐትያ
settled by Kit variant ruling with target አስሐትያ). The lexeme
belongs to exactly this list-genre: Dillmann's ሐመዳ entry (n590)
cites the weather lists "በረድ፡ አስሐትያ፡ ሐመዳ Ps. 148,8" and "ቍር፡
ወበረድ፡ ወአስሐትያ፡ ወሐመዳ Hen. 34,2; 60,18; 76,11–12" — and our
verse's list-mates በረድ (hail, n3918) and ደደክ (frozen vapour,
n8168, whose entry cites the same Henoch list) are that family's
members. Inferred: ወሐሰትያ is that lexeme in a metathesised
spelling (ሐሰትያ for አስሐትያ/አሰሐትያ — the ሐ and ሰ/ስ pair
transposed, the initial አ absorbed after ወ-), standing in the
list slot the Wikisource draft renders "frost" in its one-to-one
rendering of this very list ("fire, sulphur, whirlwinds,
**frost**, hail, and sleet"). The single rendering "frost"
(pruina) is chosen because hail is separately present in the
verse as በረድ and snow has no list support. Capped at MEDIUM,
and the cap stated plainly: the shape ሐሰትያ is attested nowhere
(canon 0×, no Dillmann headword or body hit), the bulk-run
one-edit targets are four and none of them is the frost lexeme
(ወሐሰብያ, ወሐሰት, ወሰትያ, ወይሰትያ), and the identification rests
on the metathesis + the same-chapter parallel + the list slot —
variant and context evidence, not attestation of the form
itself. If Kit prefers, the item can hold with ዋሲ for a Leslau
CDG check of the ስሐተ/ሰሐጠ word-family (Dillmann's own n2502 note
wonders whether the lexeme derives from ሰሐጠ or compares to
Arabic saqīṭ "frost"); the recommendation stands as the best
present reading.

## 8. ወሕመሚ — 3M 10:22 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and suffering / affliction"** (route `kit_ruling`,
gloss_lang en) — identical to the tail batch-13 recommendation,
**MEDIUM**. Tail batch 13, provenance `batch_013.jsonl` (applied
2026-12-18 under the standing approval).

The tail dossier: TEI 3M 10:22, in the list of the believer's true
adornment: "…ወተፋቅሮ፡ በንጽሕ፡ ዘእንበለ፡ ተቃንዖ፡ ወሕመሚ፡ ዘእንበለ፡ ኑፋቄ፡
ወጽልዕ — and love in purity without envy, **and suffering**
without hypocrisy and hatred". The stem family is lexicon-
attested: ሕማም subst. "aegritudo, morbus; dolor; afflictio"
(n550) and ሕሙም part. "aeger, afflictus" (n548). But the exact
shape ሕመሚ is not a Dillmann-cited form, its nominal pattern is
not uniquely provable, and the bulk-run one-edit targets
(ማሕመሚ, ወሕመሜ, ወእመሚ) are non-unique. Stem + context only,
MEDIUM. The slash wording is the tail lane's, applied as ruled;
not re-opened here. No disagreement found; no action.

## 9. ወመልዓሌ — 2M 9:15 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and exalter (of the humble)"** (route
`pace_high`) — identical to the tail batch-13 recommendation,
**HIGH**. Tail batch 13, provenance `batch_013.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis with
the parse fixed by a parallel agent noun in the same verse — ወ +
መልዓሌ, the መ- agent noun of አልዐለ II,1 "exaltare, elevare"
(n410; root ለዐለ I,1 "altum, excelsum esse", n409), written with
ዓ for ዐ as throughout this text. TEI 2M 9:14 (grid 9:15):
"ወመልዓሌ፡ ትሑታን፡ ውእቱ፡ ወመንሥኤ፡ ውዱቃን፡ ውእቱ — **and he is the
exalter of the humble**, and the raiser of the fallen", where
መንሥኤ "raiser" (agent noun of አንሥአ) is the exact parallel
formation. The bulk-run one-edit targets (ወመልዓ, ወመልዓት) are
non-unique; the direct stem parse supersedes them. No
disagreement found; no action.

## 10. ወመርቂ — 2M 15:5 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and crushing / grinding"** (route `kit_ruling`,
gloss_lang en) — identical to the tail batch-13 recommendation,
**MEDIUM**. Tail batch 13, provenance `batch_013.jsonl`.

The tail dossier: TEI 2M 15:5, in the judgment-day catalogue:
"አመ፡ ዕለተ፡ ፍርሃት፡ ወረዓድ፡ አመ፡ ዕለተ፡ ደደክ፡ ወመርቂ፡ አመ፡ ዕለተ፡
አሰሐትያ — on a day of fear and trembling, on a day of **crushing
and grinding**, on a day of frost". The pairing with ደደክ
supports a crushing/grinding sense for መርቂ, but no Dillmann
headword or gloss-layer stem attests መርቂ itself, the root
resolution is not proven, and the bulk-run one-edit targets
(ወመርሐ, ወመርሕ, ወመርቄ, ወመርዎ, ወመርዐ) are non-unique. Context-only
inference, MEDIUM. (The ደደክ tension in this verse is noted in
the adjacency notes above, not moved.) No disagreement found; no
action.

## 11. ወመካንት — 1M 7:31 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and rulers"** (route `kit_ruling`, gloss_lang
en) — identical to the tail batch-13 recommendation, **MEDIUM**.
Tail batch 13, provenance `batch_013.jsonl`.

The tail dossier: TEI 1M 7:31: "ከመዝ፡ ይቤ፡ እግዚአብሔር፡ በእንተ፡
ነገሥት፡ ወመካንት፡ እለ፡ ኢዓቀቡ፡ ትእዛዞ — thus says God concerning
kings **and rulers** who did not keep his commandments", the
parallel ነገሥት "kings" fixing the sense. The lexeme is መኰንን
"judex, princeps, dominator" (n6254), fem. መኰንንት, Pl. መኳንንት,
and the same discourse at 1M 7:28 writes the standard plural
ነገሥት ወመኳንንት. But ወመካንት differs from መኳንንት by two changes
(ኳ > ካ and ንን > ን), so it is neither the attested form itself
nor a unique one-edit target (bulk-run targets ወመካት, ወመካናት,
ወመካን non-unique). Variant + context, MEDIUM. No disagreement
found; no action.

## 12. ወመዋድደ — 2M 11:14 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and the fittings / joined implements (of the
tabernacle)"** (route `kit_ruling`, gloss_lang en) — identical
to the tail batch-13 recommendation, **MEDIUM**. Tail batch 13,
provenance `batch_013.jsonl`.

The tail dossier: TEI 2M 11:13 (grid 11:14), a list of tabernacle
implements — "ወመቅድሐ፡ ወመሣውረ፡ ወመዋድደ፡ ወዓፀደ፡ ገድገድኒ፡ ለደብተራ" —
in the Numbers 4 frame. Stem connection: አስተዋደደ IV,3 "apte
inserere, bene committere vel componere — to fit in, join well"
(n6781), citing Num. 4:6–11 for inserting/fitting tabernacle
items, and the layer's glossed ያስተዋድድ "he set in place / fitted
together". But መዋድደ as a noun form itself is not Dillmann-
attested, its exact nominal pattern is not uniquely provable,
and the bulk-run one-edit targets (ለመዋድደ, ወመዋድደኒ) are
non-unique. Stem + context only, MEDIUM. No disagreement found;
no action.

## 13. ወመጢዉ — 2M 13:3 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and they gave up / surrendered"** (route
`kit_ruling`, gloss_lang en) — identical to the tail batch-13
recommendation, **MEDIUM**. Tail batch 13, provenance
`batch_013.jsonl`.

The tail dossier: TEI 2M 13:3: "ወመጢዉ፡ ነፍሶሙ፡ ለእሳት፡ ከመ፡ ይድኃኑ፡
እምእሳት፡ ዘበሰማያት — **and they gave up** their souls to the fire
so as to be saved from the heavenly fire". Parse ወ- + stem
መጢ- + -ዉ 3pl perfect suffix; the stem itself is unattested in
the gloss layer and the bulk-run one-edit targets diverge
(ወመሐዉ, ወመጠዉ), so the context-supported parse caps at MEDIUM.
No disagreement found; no action. (Stated for the record: this
tail parse takes the stem as መጢ-, unattested; it is a different
analysis from flag 3's መጠወ n1641, whose 1pl imperfect at 1M
15:10 retains the stem's ጠ. The two dossiers do not conflict —
different forms, different verses — but the resemblance is worth
naming so a future pass does not merge them.)

## 14. ወመጽአተ — 3M 3:6 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and she came"** (route `pace_high`) — identical to
the tail batch-13 recommendation, **HIGH**. Tail batch 13,
provenance `batch_013.jsonl`.

The tail dossier: unambiguous stem + proven-affix analysis — ወ +
መጽአ "come" (Dillmann headword, layer route `dillmann_headword`:
venire, ἥκειν/ἔρχεσθαι) + -ተ, the regular 3fs perfect suffix
(variant spelling of -ት). TEI 3M 3:6: "ወመጽአተ፡ ወአስሐተቶ፡
ለቀዳማዊ… — **she came** and deceived the first-formed"; the
feminine subject and the following fem.-agreeing verb confirm
the parse. No disagreement found; no action.

## 15. ወመፀዉ — 1M 21:13 (1 token) — SETTLED (tail-adopted)

**Live gloss: "and what sprouts / green growth"** (route
`kit_ruling`, gloss_lang en) — identical to the tail batch-13
recommendation, **MEDIUM**. Tail batch 13, provenance
`batch_013.jsonl`.

The tail dossier: TEI 1M 21:13 list: "ወዘበፀደይ፡ ወመፀዉ፡ ወሣዕረ፡
ወሐመልማለ፡" in a prayer that God's people rejoice — a list of
growing things (herbage). Context-only inference caps at MEDIUM;
the bulk-run one-edit targets are divergent (ወመሐዉ, ወመጠዉ, ወመፀው,
ወአፀዉ, ወዐፀዉ, ወዓፀዉ) — no unique target, no stem attestation
found. No disagreement found; no action. (Flag 4 stands in this
item's verse: the list-mate ወሐመልማለ wears the ፈውስ "healing"
entry, counter-gloss "and green growth" n536 — a different form
from this item, and the two corrections do not overlap.)

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade / state |
|---|---|---|---|---|
| 1 | ወሊቱኒ | 2M 20:9 | HOLD — no recommendation | UNRESOLVED (no lexicon attestation of the form or its base ሊተኒ/ሊቱኒ as a headword; the suffixed-preposition reading "as for me" is proven for the canon twin ወሊተኒ at 3M 1:23 but no first-person speaker is established at 2M 20:9; four non-unique one-edit targets — missing evidence: a Leslau CDG attestation of the base, or a witness/context establishing the speaker) |
| 2 | ወላህያን | 1M 15:10 | "and the beautiful ones" | SETTLED — tail-adopted MEDIUM (ለሐየ n210 via its ሀ-spelling n178; -ያን plural paralleled by ሠናያን in the verse; five non-unique one-edit targets) |
| 3 | ወላሕያን | 1M 15:14 | "and the beautiful ones" | SETTLED — tail-adopted MEDIUM (ለሐየ n210; -ያን plural paralleled by ሠናያን and እኩያን in the verse) |
| 4 | ወላደየት | 1M 28:46 | "and she put (ashes) on her head" | SETTLED — tail-adopted MEDIUM (ወደየ n6767; two non-unique one-edit targets; the mourning sequence fixes the sense) |
| 5 | ወሌሊትሰ | 1M 8:19 | "and the night, as for it" | SETTLED — tail-adopted HIGH (same-verse doublet: bare ሌሊት "night" in the same verse; enclitic ሰ proven) |
| 6 | ወልቦሙሰ | 1M 36:25 | "and their heart, as for it" | SETTLED — tail-adopted HIGH (ልብ headword; ልቦሙ uniquely parsed in the layer; enclitic ሰ proven) |
| 7 | ወሐሰትያ | 2M 15:20 | "and frost" | RECOMMENDATION — MEDIUM, new in this pass (target አስሐትያ n2502 "nix, pruina, grando"; metathesised spelling, same-chapter parallel at 15:5, weather-list slot; the shape itself attested nowhere — can hold for Leslau if Kit prefers) |
| 8 | ወሕመሚ | 3M 10:22 | "and suffering / affliction" | SETTLED — tail-adopted MEDIUM (stem family ሕማም n550 / ሕሙም n548 attested; exact shape ሕመሚ uncited; targets non-unique) |
| 9 | ወመልዓሌ | 2M 9:15 | "and exalter (of the humble)" | SETTLED — tail-adopted HIGH (አልዐለ n410 agent noun; parse fixed by the parallel መንሥኤ in the same verse) |
| 10 | ወመርቂ | 2M 15:5 | "and crushing / grinding" | SETTLED — tail-adopted MEDIUM (context-only; no stem attestation; targets non-unique) |
| 11 | ወመካንት | 1M 7:31 | "and rulers" | SETTLED — tail-adopted MEDIUM (መኰንን n6254, Pl. መኳንንት written at 1M 7:28; ours differs by two changes; targets non-unique) |
| 12 | ወመዋድደ | 2M 11:14 | "and the fittings / joined implements (of the tabernacle)" | SETTLED — tail-adopted MEDIUM (አስተዋደደ n6781 stem connection; noun form itself unattested; targets non-unique) |
| 13 | ወመጢዉ | 2M 13:3 | "and they gave up / surrendered" | SETTLED — tail-adopted MEDIUM (context-supported parse ወ- + መጢ- + -ዉ; stem unattested in the layer; targets divergent) |
| 14 | ወመጽአተ | 3M 3:6 | "and she came" | SETTLED — tail-adopted HIGH (መጽአ headword "come" + regular 3fs suffix -ተ; fem. agreement in the verse confirms) |
| 15 | ወመፀዉ | 1M 21:13 | "and what sprouts / green growth" | SETTLED — tail-adopted MEDIUM (context-only; vegetation list; targets divergent, no stem attestation) |

**Flags (separate from the fifteen): 4 wrong live glosses,
7 tokens** — ዘየአምር "who knows" (n5446, HIGH, 3 tokens),
ያድኅንዎሙ "that they may save them" (n8024 II,1, HIGH, 2 tokens),
ወንመጡ "and we will give up" (n1641, HIGH, 1 token), ወሐመልማለ
"and green growth" (n536, HIGH, 1 token). All four are
replacements on already-glossed forms; no totals change.
**Cascades: none** (no gloss-NULL row records a target this batch
settles; the ይሰግዱ chain is untouched and still rejected on
person-marking). **New forms settled if item 7 is ruled as
recommended: +1 form / +1 token.** Open questions for Kit: none
beyond item 1's hold and item 7's stated Leslau alternative.

---
RULED by Kit 2026-12-19 02:56 PT: "Proceed with batch 56 as recommended and correct the flagged errors" — ወሐሰትያ "and frost" (MEDIUM) approved as recommended (the Leslau-hold alternative not taken) + 4 corrections approved; hold ወሊቱኒ stays open. Apply is combined with batches 50-57 into one transaction.
