# Batch 33 pre-check dossiers — 2026-12-15

The next five front-list bulk-run MEDIUM forms after batch 32, in list order.
Research only — nothing here is a ruling and nothing has been written to the
gloss layer. Batch 33 was found by walking `BULK_RUN_2026-12-14.json`'s medium
list (739 forms, tokens descending) in order from index 134 (batch 32, indices
129–133 — ሳህዮሙ, ስሕተቱ, ስዕዎ, ስጋድያነ, ሶቤሂ — was presented 2026-12-15
~17:48 PT and **has not landed**: all five rows were re-read live in this pass
and are still gloss NULL, route `unresolved`, recorded target NULL), checking
every candidate against the live layer read-only (`bible_v2.db`, `mode=ro`).
(The local `BULK_RUN_2026-12-14.json` is the same list the batch-25–32 walks
used, and its indices 124–128 and 129–133 reproduce batches 31 and 32
exactly, which cross-checks the numbering.) **No skip was needed**: indices
134–138 — ቀሩብ, ቀብከ, ቀድከ, ቂቅሐ, ቂዕከ — are all one-token forms, all
currently null-gloss in the layer, all route `unresolved` with recorded
target NULL and the residue evidence "pass residue: no attestation survived
the passes". (The batch-28 lesson is applied throughout: a row's state is
reported as gloss-null vs glossed exactly, never inferred from its route.)
The standing holds ለሌሎሙ, ለታልየ, ሉብኦ, ሙኮኑ, ሰበዎተ and ፈንዎቶሙ are not
in this stretch of the list and were not passed; neither of the two known
split-word pairs awaiting their own rulings (ትእም + ርተ at 3M 1:13, ወፈ + ጠሮ
at 3M 4:10) is in this stretch — but items 2 and 3 of this batch are
themselves halves of two new split-word pairs (ኢዓ + ቀብከ at 1M 7:10,
ዘፈ + ቀድከ at 1M 36:12), presented there for their own artifact rulings as
part of this batch. Live glossed totals verified before the walk: **4,204
forms / 13,114 tokens** (null-gloss residue 5,072 forms / 9,180 tokens of
9,276 forms / 22,294 tokens in all; the FK baseline is the standing 176,042,
not re-run in this read-only pass).

Class-approval check (Kit, 2026-12-15): none of the five falls in a
blanket-approved class as recorded, so none of them would settle without
Kit. None carries a recorded target in the layer, so no recorded-target
chain can fire for any of them; none is a recorded construct of a glossed
stem, so the uncited-construct class cannot fire either. Item 4 is
construct-*shaped* (ቂቅሐ before ሥርናይ), but its stem ቄቅሕ has no row in the
layer at all, glossed or otherwise — it is not one of the class-approved
recorded constructs, so it stays case-by-case like the rest. Items 2 and 3
are split-word artifacts whose rejoined forms (ኢዓቀብከ, ዘፈቀድከ) are not a
glossed rejoin the artifact class cascades off — ኢዓቀብከ has no row, and
ዘፈቀድከ's row wears a wrong gloss (flag 15) — so the identifications come
to Kit with the batch. There is no hold in this batch. The cascade check is
reported in its own section below the flags: **no candidates**, for the
fifth consecutive check, with the adjacency items named there (ዓቀብከ and
the ዓቀበ-target rows, ፈቀድከ / ወፈቀድከ, ጠሮሙ, and ቃሊ at index 139).

Wording rule (Kit, 2026-12-15, standing): dual (slash) renderings only where
a word genuinely carries dual meanings; otherwise a single rendering. Every
recommendation in this dossier is a single rendering; sense ranges a lexicon
records are discussed in the analyses, not folded into the gloss strings.

Grading discipline (binding): HIGH only on lexicon attestation for the form
itself, an unambiguous stem + proven-affix analysis, a same-verse spelling
doublet, or a unique one-edit variant target. Context-only inference caps at
MEDIUM. Attested / inferred / unknown are stated separately throughout.

Sources: Dillmann via `tables/dillmann/dillmann_entries.csv` (entry numbers
cited and verified against the CSV headwords); the corpus itself
(`bible_v2.db`: `meqabyan_words` + `verses` + `meqabyan_gloss`, read-only);
the Beta maṣāḥǝft TEI in `sources/meqabyan/tei/` (single-witness
transcriptions, no apparatus; all five batch forms spot-checked in the TEI —
ቀብከ, ቀድከ and ቂቅሐ in LIT1819Maccab.xml, ቀሩብ in
LIT5840SecondEthioMaccabees.xml, ቂዕከ in LIT5839ThirdEthioMaccabees.xml
(its line n="16" for grid 3M 2:17) — each present with the grid's spelling,
including the two splits, which are in the witness's own word division);
the local study copy of `canon_forms.json`
(`~/workspace/meqabyan-gloss-work/`, 82 canon files, 518,791 tokens), so
canon attestation counts are cited from that file. The Lampy study dir's
`dillmann_index.json` was **not** separately consulted this pass — the repo
CSV is the same Dillmann data the index was built from, and every
headword/body question below was settled from the CSV directly; where a
negative result matters (items 4, 5) it is stated as a CSV result. The
Wikisource community draft translations (CC BY-SA 4.0, via Amharic) are
cited only as sense corroboration where they render the verse at all — they
are a draft, not an authority. Book 94 (item 1) is rendered by the draft and
cited; book 95 (item 5) is rendered loosely — the draft's unit [16] recasts
the clause as "you placed treachery in his heart" and offers no rendering of
our word, so nothing is borrowed for item 5 beyond the field. Book 93
(items 2, 3, 4) is Ge'ez-only by Kit's ruling, so no draft rendering is
claimed for them.

A note on the batch's shape: two of the five are not words at all but the
tail fragments of split words (items 2, 3), and in both cases the rejoined
word stands whole elsewhere in this very corpus — ዓቀብከ at 1M 33:8 in the
same "keep my word" collocation, ዘፈቀድከ three times — so the bulk run's
one-edit lists were chasing fragments. The other three are each a vowel-
spelling away from a presented lexicon form: ቅሩብ "near" (item 1), the
construct ቄቅሐ "finest flour of" cited by Dillmann from Deut. 32:14 and a
Maccabees witness (item 4), and ቄእከ "you vomited" cited by Dillmann from
this very clause, Macc. f. 23 (item 5). The flag haul is again large —
**seventeen wrong live glosses, 38 tokens** — because two ten-token words
(ኃይለ "strength", ይብል "he says") have been wearing strangers' entries, and
the verses around items 3 and 4 are dense with body-match errors.

---

## ⚠ Live-error flags — wrong live glosses (verified read-only)

Seventeen flags, 38 tokens in all. Every row below was re-read from the live
DB in this pass; all seventeen carry non-null glosses, so any correction Kit
orders **replaces** an existing gloss and changes no totals. Repair is a
ruling-batch matter, not part of this pre-check. The mechanisms are the
standing ones: flags 1, 5, 9, 13 and 15 are citation's-other-member matches
(the flagged string occurs in the wrong entry's text only inside a citation
quoted for a different word); flags 2, 3, 4, 6, 8, 10, 11, 12 and 14 are
wrong-entry attachments on parses or body matches; flag 7 is a split-word
fragment wearing a body match; flag 10 is a name-route misidentification;
flags 16 and 17 are a wrong sense selection carried over mechanically by
the low-hanging sweep's fold.

1. **ለሶርያ (1 token: 2M 3:1, item 1's verse) — "to Syria" wearing the
   entry for አፍርንጊ "the Franks".** Its live gloss (route
   `dillmann_body`, entry n10968) is the Leslau text of **አፍርንጊ**
   (n10968: "ʾafrǝngi, ʾafrǝnge… Franci") — Franks. The form is ለ +
   **ሶርያ** "Syria" (n10390: "Syria et Syri"; ሶርያ 94× canon, ለሶርያ
   itself 26×): at 2M 3:1 Remat of Moab is ቀሩብ … ለሶርያ, "near to
   Syria" (item 1). No Franks are in the verse. Counter-gloss
   available: **"to Syria" (n10390)**. Removed gloss begins: ",
   አፍርንጌ፡, አፍርንግ፡, አፍርንጅ፡ Franci. || ʾafrǝngi…".
2. **ትባዕ (1 token: 1M 7:11, item 2's neighbouring verse) — "you shall
   enter" wearing the entry for ባዕ "a span".** Its live gloss (route
   `segmentation`, recorded target ባዕ, entry n4067) is "subst.
   spithama, palmus major, σπιθάμη Ex. 36,16" — a handbreadth. The
   form is the 2ms imperfect of **ቦአ** "to enter" (n4054): "ወአንተ
   ሀለወከ ትባዕ ውስተ ኵነኔ ዘለዓለም — and you shall enter into eternal
   judgment". No span is in the verse. Counter-gloss available: **"you
   shall enter" (n4054 family)**. Removed gloss: the spithama text
   above (the whole gloss).
3. **ለዘአዕበየከ (1 token: 1M 7:11) — "to him who magnified you" wearing
   the entry for በጽዐ "to cut".** Its live gloss (route `canon_stem`,
   recorded target ዘአዕበየ, entry n4202) is the text of **በጽዐ**
   (n4202: "vel በፅዐ፡ I,1 [vis radicis prima est in secando,
   abscidendo…]") — a cutting verb. The form is ለ + ዘ + **አዕበየ**
   (n7159: "II,1 magnum facere, augere") + -ከ: "ወኢገበርከ ፈቃዶ
   ለዘአዕበየከ — and you did not do the will of him who magnified you".
   No cutting is in the verse. Counter-gloss available: **"to him who
   magnified you" (n7159)**. Removed gloss begins: "vel በፅዐ፡ I,1
   [vis radicis prima est in secando , abscidendo (בָּצַע, بَضَعَ
   al., vid. sub ቤጸ፡); hinc…".
4. **በጽድቅከ (1 token: 1M 7:11) — "in your righteousness" wearing the
   entry for ቦአ "to enter".** Its live gloss (route `dillmann_body`,
   entry n4054) is the enter verb's text. The form is በ + **ጽድቅ**
   (n9563: "subst.… rectum, jus et fas") + -ከ (በጽድቅከ 11× canon,
   ጽድቅከ 28×): "ከመ ትትርዓዮሙ በጽድቅከ — that you might shepherd them
   in your righteousness". No entering is in the clause. Counter-gloss
   available: **"in your righteousness" (n9563)**. Removed gloss
   begins: "I,1 [בּוֹא بَاءَ] Subj. ይባእ፡ intrare , ingredi ,
   introire , inire Gen. 6,18…".
5. **ወሀብኩከ (1 token: 1M 36:12, item 3's verse) — "and I gave you"
   wearing the entry for ፅፍዕ "dung".** Its live gloss (route
   `dillmann_body`, entry n9792) is the text of **ፅፍዕ** (n9792:
   "subst.… excrementa, stercus et hominum et bestiarum: ወሀብኩከ፡
   ፅፍዐ፡ ላ…") — dung. The form is ወ + **ወሀበ** (n6398: "I,1…
   dare") in the 1cs with the 2ms suffix (ወሀብኩከ 15× canon):
   "ወሀብኩከ ክብረ ወስብሐተ — and I gave you glory and praise". The
   mechanism is visible in the wrong entry itself: our string is the
   first word of the citation quoted for ፅፍዕ ("ወሀብኩከ ፅፍዐ — I gave
   you dung"), the citation's other member. Counter-gloss available:
   **"and I gave you" (n6398)**. Removed gloss begins: ", rarius
   ፀፍዕ፡, subst. [צְפִיעִים ضَفْعٌ] excrementa , stercus…".
6. **ወትንስት (1 token: 1M 36:12, item 3's verse) — "and you demolish"
   wearing the entry for ነቀለ "to transplant".** Its live gloss
   (route `segmentation`, recorded target ትንስት, entry n4864) is the
   text of **ነቀለ** (n4864: "I,1… transplantavit, transportavit…
   evellere, eradicare") — uprooting/transplanting. The form is ወ +
   ትንሥት, the imperfect of **ነሠተ** (n4794: "I,1… destruere,
   demoliri… ነሢት፡ (opp. ሐኒጽ፡) Koh. 3,3") — and it stands in the
   verse's antithesis chain in exactly that opposition: "ትሕንጽ
   ወትንስት — you build and you demolish", between "you kill and you
   spare" and "you honour and you dishonour". The mechanism is
   visible in the wrong entry itself: n4864's citations contain our
   word — "ትሥሩ፡ ወትንቅል፤ **ትንሥት፡ ወትሕንጽ**፡ (e Jer. 1,10)" —
   where ትንሥት is the citation's other member and the entry's word
   is ነቀለ. Counter-gloss available: **"and you demolish" (n4794)**.
   Removed gloss begins: "I,1 [amh. id.; arab. نَقَلَ transplantavit
   , transportavit ] Subj. ይንቅል፡, evellere , eradicare…".
7. **ሕት (1 token: 1M 36:12, item 3's verse) — a split-word fragment
   wearing the entry for ሐተተ "to inquire".** Its live gloss (route
   `dillmann_body`, recorded target ሐተተ, entry n789) is the inquire
   verb's text. The string is the tail of the verse's last antithesis
   pair, split in the witness: **ወታት + ሕት = ወታትሕት** "and you
   humble" (ታሕተ, cf. n12251), closing the chain "ታልዕል ወታትሕት —
   you raise and you humble". ወታት stands `unresolved`, gloss NULL —
   the pair awaits its own artifact ruling, like items 2 and 3; no
   counter-*gloss* is proposed for a fragment, the counter-*treatment*
   is the artifact text on both rows. Removed gloss begins: "I,1
   [חָתַת fractus est, contritus est , sed ܚܰܬܶܬ juste, recte,
   accurate fecit…".
8. **ኃይለ (10 tokens: 1M 13:10; 16:5; 21:6; 31:3, 31:6; 32:2, item 4's
   neighbouring verse; 36:32; 2M 21:27; 3M 4:21; 10:19) — "strength"
   wearing the entry for ሐቀላዊ "rustic".** Its live gloss (route
   `dillmann_body`, entry n717) is "adj. rel. qui ad agros pertinet,
   agrestis, rusticus, incultus, ዔሳው፡ ውእቱ፡ ብእሲ፡ ድሩክ፡
   ወሐቃላዊ…" — Esau the rustic. The form is the construct/accusative
   of **ኀይል** (n4628: "subst.… vis, vires, robur, potentia"; ኃይለ
   52× canon, ኃይል 42×): "ይሁቦሙ ኃይለ ወጽንዓ ለድኩማን — he gives
   strength and might to the weak" (1M 13:10), "ዲበ ኃይለ ምድር — upon
   the strength of the earth" (1M 32:2, 36:32). No rusticity is in
   any of its ten verses. Counter-gloss available: **"strength"
   (n4628 family)** — the exact string (construct "strength of" vs
   accusative "strength") varies by verse and is a wording choice at
   repair time, stated here so it is not silently flattened. Removed
   gloss begins: "adj. rel. qui ad agros pertinet , agrestis ,
   rusticus , incultus…".
9. **ኢተከሉ (1 token: 1M 32:2) — "they did not plant" wearing the
   entry for ሜስ "strong drink".** Its live gloss (route
   `segmentation`, recorded target ተከሉ, entry n1558) is the text of
   **ሜስ** (n1558: "subst.… vinum factitium cujuslibet generis:
   temetum, sicera…") — mead. The form is ኢ + **ተከለ** (n4329:
   "I,1… plantare, Luc. 17,28; 1 Cor. 3,6… ትተክሉ፡ ወይነ፡ Jes.
   37,30") in the 3mpl perfect: "አዕፃደተ ወይን እለ ኢተከሉ — vineyards
   which they did not plant". No strong drink is in the clause.
   Counter-gloss available: **"they did not plant" (n4329)**. Removed
   gloss begins: "subst. , plerumque m. , Pl. አምያስ፡ vinum
   factitium cujuslibet generis…".
10. **ወለቅብዓ (1 token: 1M 32:2) — "and for the anointing" wearing a
    proper name.** Its live gloss (route `name`) is the bare string
    "Qǝbʿā Krǝstos" — a saint's name. The form is ወ + ለ + **ቅብዕ**
    "anointing, unction" before ዘይት "oil": "ወለቅብዓ ዘይት — and for
    the anointing of oil", in the gift catalogue (vineyards, oil,
    sweet water). No saint is in the verse. Counter-gloss available,
    with its limit stated: **"and for the anointing" — MEDIUM.** The
    collocation with ዘይት fixes the sense, but no Dillmann headword
    ቅብዕ or ቀብዐ was located in the CSV on hand, so no entry number
    can be cited. Removed gloss: "Qǝbʿā Krǝstos" (the whole gloss).
11. **ዘኢከረዩ (1 token: 1M 32:2) — "which they did not dig" wearing
    the entry for ተመይጠ "to turn".** Its live gloss (route
    `segmentation`, recorded target ከረዩ, entry n1575) is the text of
    **ተመይጠ** (n1575: "III,1 refl. et pass. se vertere, verti…") —
    turning. The form is ዘ + ኢ + **ከረየ** (n6125: "I,1… fodere")
    in the 3mpl: "ወዘዘቅተ ማይ ጥዑመ ዘኢከረዩ — and wells of sweet water
    which they did not dig". No turning is in the clause.
    Counter-gloss available: **"which they did not dig" (n6125)**.
    Removed gloss begins: "III,1 refl. et pass. se vertere , verti :
    ተመየጡ፡ ወርእዩ፡ Thren. 1,12…".
12. **ይብል (10 tokens: 1M 2:21; 14:8; 15:2; 35:5; 2M 3:11; 8:6;
    11:1; 20:8; 3M 2:16, item 5's neighbouring verse; 9:23) — "he
    says" wearing the entry for ዕፄ "moth".** Its live gloss (route
    `segmentation`, recorded target ብል, entry n7428) is the text of
    **ዕፄ** (n7428: "subst.… [עָשׁ, عُثَّةٌ tinea] vermis,
    vermiculus…") — the clothes-moth. The form is the imperfect of
    **ብህለ** "to say" (ይብል 298× canon), in the stock frame እንዘ ይብል
    "saying": at 3M 2:16 "ወአለበዎ እንዘ ይብል ብላዕ እምኵሉ ዕፅ — and he
    taught him, saying: eat of every tree". No moth is in any of its
    ten verses. Counter-gloss available: **"he says"** (ብህለ family;
    the layer's own ይቤ row, 68 tokens, is the perfect of the same
    verb and stands correct). Removed gloss begins: "subst. ,
    plerumque m. , Sing. et coll., Pl. ዕፄያት፡ et ዕፀያት፡ [עָשׁ,
    عُثَّةٌ tinea ] vermis…".
13. **ኢትብላዕ (1 token: 3M 2:16) — "do not eat" wearing the entry for
    ማሕላ "oath".** Its live gloss (route `dillmann_body`, entry
    n1141) is the text of **ማሕላ** (n1141: "subst., i.q. መሐላ፡;
    ማሕላ፡ ዘሐሰት፡ Macc. f. 7…") — an oath. The form is the negated
    subjunctive of **በልዐ** "to eat" (ኢትብላዕ 10× canon): "ወእምአሐቲ
    ዕፅ ሦከ ሞት ኢትብላዕ እምኔሃ — and from the one tree, the thorn of
    death, do not eat of it". No oath is in the clause. Counter-gloss
    available: **"do not eat"**. Removed gloss begins: "subst. , i.q.
    መሐላ፡; ማሕላ፡ ዘሐሰት፡ Macc. f. 7…".
14. **ወአለበዎ (1 token: 3M 2:16) — "and he taught him" wearing the
    entry for ሐለበ "to milk".** Its live gloss (route
    `dillmann_body`, recorded target ሐለበ, entry n511) is the text of
    **ሐለበ** (n511: "I,1 [amh. አለበ፡; حَلَبَ mulsit lac…] Subj.
    ይሕልብ፡ mulgere lac…") — milking. The form in its verse is the
    teaching verb: "ወአለበዎ እንዘ ይብል ብላዕ እምኵሉ ዕፅ — and he taught
    him, saying: eat of every tree" — the instruction of Adam before
    the prohibition (flag 13). No milking is in the verse.
    Counter-gloss available, with its limit stated: **"and he taught
    him" — MEDIUM.** No Dillmann headword አለበ was located in the CSV
    on hand; the verb is attested in a citation inside another entry
    — "አለበዎሙ፡ ለሰብእ፡ መጽሐፈ፡ Hen. 69,9" ("they taught men writing",
    quoted at መጽሐፍ n9221) — which fixes the sense but gives no
    article of its own to cite. Removed gloss begins: "I,1 [amh.
    አለበ፡; حَلَبَ mulsit lac, ܚܠܰܒ munxit, emunxit, lac suxit ]
    Subj. ይሕልብ፡ mulgere lac…".
15. **ዘፈቀድከ (3 tokens: 1M 5:32; 7:7; 36:6) — "that you desired"
    wearing the entry for ብዉሕ "having authority".** Its live gloss
    (route `dillmann_body`, entry n4049) is the text of **ብዉሕ**
    (n4049: "vel ብውሕ፡ part. potestatem vel licentiam habens…") —
    licence/authority. The form is item 3's rejoined word standing
    whole: ዘ + **ፈቀደ** (n9950: "I,1… velle, cupere… desiderare")
    in the 2ms perfect (ዘፈቀድከ 1× canon, ፈቀድከ 19×): "ኀበ ዘፈቀድከ —
    to whichever you desire" (1M 7:7, fire and water set before
    you). The mechanism is visible in the wrong entry itself: n4049's
    citations contain our string — "ብዉሕ፡ ለከ፡ ትንብብ፡ ወትግበር፡
    **ዘፈቀድከ**፡ Clem. f. 242" ("you may speak and do what you
    desire") — where our word is the citation's other member.
    Counter-gloss available: **"that you desired" (n9950)**. Removed
    gloss begins: "vel ብውሕ፡ part. potestatem vel licentiam habens :
    ብእሲት፡ ኢኮነት፡ ብውሕተ፡ ላዕለ፡ ርእሳ፡ 1 Cor. 7,4…".
16. **ኅምዘ (1 token: 3M 2:17, item 5's verse) — "poison" wearing the
    sense "wrath".** Its live gloss (route `fold_canon`) is the bare
    string "wrath", carried over mechanically by the low-hanging
    sweep from ሕምዘ (flag 17) as a proven-fold spelling variant. The
    lexeme is right — **ሕምዝ** n579 — but the sense selected is the
    wrong member of the entry: n579 records "aestus irae, furor"
    *and* "venenum, virus (χολὴ, θυμὸς, ἰὸς, φάρμακον, θάνατος):
    ሕምዘ፡ አርዌ፡ ምድር፡ Deut. 32,33… ሕምዝ፡ ዘይቀትል፡ Ps. 7,14", and
    item 5's clause is the venom sense in the entry's own Maccabees
    citation frame: "ቂዕከ ኅምዘ እምዘአፉከ ላዕለ ሔዋን — you vomited
    poison from your mouth upon Eve" (see item 5). Counter-gloss
    available: **"poison" (n579)**. Removed gloss: "wrath" (the whole
    gloss).
17. **ሕምዘ (1 token: 1M 12:6) — "poison" wearing the sense "wrath
    of".** Its live gloss (route `dillmann_body`) is the bare string
    "wrath of", applied by the same sweep as the construct of ሕምዝ.
    Its verse is the same venom sense: "ወሶበኒ ዓፀርዎ ለወይኖሙ ይከውን
    ሕምዘ ዘይቀትል — and when they press their wine, it becomes a
    poison that kills" — the entry's own phrase (n579: "ሕምዝ፡
    ዘይቀትል፡ Ps. 7,14"). Flag 16's fold carried this row's wrong
    sense into item 5's verse; correcting the pair together is the
    honest repair. Counter-gloss available: **"poison" (n579)**.
    Removed gloss: "wrath of" (the whole gloss).

Adjacency notes (unglossed verse-mates and near forms, not flags):
**ቃሊ** (1M 7:10, item 2's verse — index 139, the next form down the
list, gloss NULL; see item 2); **ለዛቲቃል** (3M 2:17, item 5's verse —
ለ + ዛቲ + ቃል written as one token, gloss NULL; see item 5); **ወታት**
(1M 36:12 — flag 7's head fragment, gloss NULL); **ጠሮሙ** (2M 3:8 —
route `artifact_split` with gloss **NULL**, its evidence already
recording "split-word tail: ዘፈጠሮሙ (2M 3:8)"; the batch-28 lesson case:
an artifact route wearing no gloss. Nothing wrong is asserted on the
row, so it is not a flag; see item 3, whose head fragment ዘፈ it
shares). Verse-mates checked and **not** flagged: ነቢይ, እስመ (2M 3:1 —
their own entries, grain); ሬማት, ዘሞዓብ (2M 3:1 — segmentation routes,
gloss NULL, nothing to correct); ምድረ, ወቦአ, እስከ, ብካየ, መሪረ, በእንተ,
ዘገብረ, በቅድመ, እግዚአብሔር (2M 3:2 — briefs and own entries); ቅሩብ,
ነዋ, ቃል, ለከ (1M 7:9 — ቅሩብ is item 1's stem, glossed from its own
entry n3327 and stands correct; the rest own entries/briefs); ለእግዚአብሔር,
አምላክከ, ኪያሁ (1M 7:10 — own entries, grain); ሀለወከ, ውስተ, ኵነኔ,
በከመ, ወአክበርከ, እምነ, ኵሉ, ከመ (1M 7:11 — own entries, grain);
ውኢያብደርከ (1M 36:11 — Kit's ruling, stands); አበድር (1M 36:11 — the
stub gloss "ዘ፡ አበድር፡V.A." from n12153; a grain stub of its own
family, not a wrong lexeme, not flagged); እምስብሐትየ, ወእምአምልኮትየ,
እንዘ, አነ (1M 36:11 — own entries, grain); ክብረ, ወስብሐተ, በኀበ, ሰብእ,
እለ, ታሕቲከ, ከመ, ኵሎ, ውእቱ (1M 36:12 — briefs and own entries;
ታሕቲከ's dump opens on the inferior adjective, the verse's word,
grain); ትሕንጽ (1M 36:12 — the building noun's entry n829 for "you
build"; same stem, sense-adjacent grain, not a wrong lexeme); ለእመ,
ከመ, ምስሌሁ, በመንግሥቱ, ክፍለ, ምስሌሆሙ, ለእለ, ወረሰዋ, ሀገር (1M 36:13
— own entries/briefs); ዲበ, ምድር, ወበከመ, ወይን, እለ, ዘይት, ማይ, ጥዑመ
(1M 32:2 — own entries/briefs; ጥዑመ "sweetness of" for "sweet" is
grain); መዓር, በግዕ, ምስለ, ሥርናይ, ሠርጕ, ወኵሉ, ሎሙ (1M 32:3 — own
entries, grain; ሠርጕ "ornament" is item 4's verse-mate and stands);
ወሀሊበ, ወአልባሰ, ወፀቃውዓ (1M 32:3 — segmentation routes, gloss NULL);
ዘአኅጣዕክዎሙ (1M 32:4 — its own stem's entry, grain); ላዕለ, ኵሉ,
ዘፈጠረ, እንዘ, ዕፅ, ዘውስተ, ገነት, ሞት, እምኔሃ, ከመ, ሞተ (3M 2:16 — own
entries, grain); ብላዕ (3M 2:16 — the food noun's entry n3800 for the
imperative "eat"; same stem, grain); ርእሰከ (3M 2:16 — the head verb's
entry n2227 for "your head"; same stem, grain); ወሶበ, ሰማዕካ, ላዕለ
(3M 2:17 — ወሶበ n2677 stands, ሰማዕካ is batch 31's ruling, ላዕለ own
entry); እምዘአፉከ (3M 2:17 — brief "from your mouth", stands); ንጹሕ,
በህብል, እኩይ, ከመ, ትእዛዘ (3M 2:18 — own entries/briefs). Split-word
pairs noticed among unglossed forms in these verses: **three, all
already named** — items 2 and 3 themselves (ኢዓ + ቀብከ, ዘፈ + ቀድከ)
and flag 7's pair (ወታት + ሕት, 1M 36:12); no other adjacent pair of
non-words presents as one word split in two. ለዛቲቃል (3M 2:17) is the
inverse habit, three words written as one token, gloss NULL.

Cascade check against batch 32's five (unruled at walk time — see the
header) and the standing class approval (Kit, 2026-12-15): batch 32's
forms (ሳህዮሙ, ስሕተቱ, ስዕዎ, ስጋድያነ, ሶቤሂ) were checked three ways
against this batch. (a) Recorded-target chains in the live layer:
**none** — no unglossed row records any batch-32 form, any batch-33
form, or their stems/rejoins (ቅሩብ, ዓቀብከ, ኢዓቀብከ, ዘፈቀድከ, ፈቀድከ,
ቄቅሕ, ቄቅሐ, ቄአ, ቄእከ) as its target, except two adjacencies that do
not fire: **ወፈቀድከ** (1 token, route `canon_stem`, gloss NULL)
records target ፈቀድከ, whose own row (3 tokens) is gloss NULL — item
3's artifact ruling identifies the family but does not gloss the
ፈቀድከ row, so no chain settles ወፈቀድከ; and **ዘፍቀድከ** (1 token,
route `kit_ruling_variant`) records target ዘፈቀድከ and already
carries a gloss, so there is nothing to settle. (b) The bulk lists
(medium, low, still_unresolved): no entry outside the five's own
records names any of them, or any batch-32 form, as a candidate target
in a way the chain class reaches. (c) Uncited constructs and
stem-sharers: **none that the classes reach** — the substring scan of
unglossed forms against the five and their stems returned only the
five themselves and the adjacency forms below. Standing adjacency
re-verified live in this pass: **ዓቀብከ** (1 token, 1M 33:8, route
`unresolved`, gloss NULL — item 2's rejoined word standing whole, see
item 2) and the four rows recording target **ዓቀበ** (ኢዓቀበ 2 tokens,
ወዓቀበ, ወዓቀበክሙ, ዘዓቀበ, 1 each, all gloss NULL) wait on ዓቀበ's own
row (2 tokens, gloss NULL) — no chain can fire through an unglossed
target, and item 2's ruling does not gloss it. **ፈቀድከ** (3 tokens,
gloss NULL) and **ወፈቀድከ** (above) likewise await the walk.
**ጠሮሙ** (2M 3:8, gloss NULL) shares item 3's head fragment ዘፈ —
see item 3 for what a ruling there does and does not settle.
**ቃሊ** (index 139) is the next form down the list and belongs to
batch 34's walk. No batch-33 item touches the Samaritan word family,
ፍሬያተ, or the ምግባር family; all await the walk in their own right.

---

## 1. ቀሩብ — 2M 3:1 (1 token)

### Occurrence

**2M 3:1** — ወነበቦ ነቢይ እስመ ቀሩብ ሬማት ዘሞዓብ ለሶርያ — "And the prophet
spoke to him, for Remat of Moab is ቀሩብ to Syria (ለሶርያ, flag 1)." The
verse opens 2 Meqabyan 3: the prophet comes to Meqabis, the Moabite
official, and the narrator first places his country — Remat, of Moab,
near Syria — before 3:2's weeping and repentance and 3:3's oracle
("return from the land of Judah to Remat, to Meqabis ruler of Moab").
Our form is the placing word, between the place and its neighbour. The
Wikisource 2 Meqabyan draft renders the verse (its unit [1] of ch. 3):
"And the prophet came from Riemat and spoke to him (**for Riemat, which
is part of Moab, is near Syria**)" — cited for the sense only.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ሥሩብ, ቀቀብ, ቅሩብ, ኪሩብ,
ኬሩብ, ጽሩብ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 2M 3:1.

### Evidence

Dillmann n3327: headword **ቅሩብ**, "part. et adj. adj. propinquus de
loco: Gen. 19,20; Joh. 19,42; ለርሑቃን፡ ወለቅሩባን፡ Jes. 57,1; Dan.
9,7; **c. ለ፡ Deut. 21,6; Ps. 33,19; Joh. 11,18; Joh. 11,54; Joh.
19,20; Rom. 10,8**; c. ኀበ፡ Deut. 22,2…" — "near", of place, construed
with ለ exactly as our verse construes it (ቀሩብ … ለሶርያ). Canon: ቅሩብ
26× (ቅሩባን 5×, ወቅሩብ 4×, ዘቅሩብ 7×); our exact string ቀሩብ is 0× —
it differs from the headword in the first vowel order only (ቀ for ቅ)
on an identical consonant skeleton (q-r-b), in a witness whose vowel
spellings are loose (batch 31: ሰማዕካ for ሰማዕከ; batch 32 item 4:
ስጋድያነ for ሰጋድያን). In this layer the headword spelling stands
glossed from its own entry at 1M 7:9 — "ነዋ ቅሩብ ለከ ቃል ውስተ አፉከ —
behold, the word is near to you, in your mouth" (the Deut. 30:14
frame) — with the same ለ-construction, one chapter before item 2's
verse. The bulk run's other strings are not rival lexemes in this
frame: a place is not ሥሩብ, ኪሩብ "cherub" or ጽሩብ to Syria; the
geography and the ለ select ቅሩብ alone. The TEI spelling is the grid's
(LIT5840, ch. 3).

### Analysis

*Attested:* the lexeme, its sense, and its ለ-construction (ቅሩብ n3327,
headword, glossed in this layer at 1M 7:9; 26× canon); the verse's
frame — a place placed against its neighbour, which the draft also
reads "near". *Inferred:* our string is that adjective in this
witness's vowel spelling. *Unknown:* any attestation of the exact
string ቀሩብ (canon 0×, Dillmann 0).

**Recommendation: "near" — MEDIUM, top of the band.** The presented
headword in the entry's own construction, selected by a verse whose
whole work is placing a country; kept below HIGH because the exact
spelling is attested nowhere and the ruling — not a chain — does the
work (the batch-32 item-4 shape). The single rendering is the
adjective's central sense: "for Remat of Moab is near to Syria".

---

## 2. ቀብከ — 1M 7:10 (1 token) — split-word artifact, with ኢዓ

### Occurrence

**1M 7:10** — ወለእመ ኢሰማዕኮ ለመጽሐፍ ኢሰማዕኮ ለእግዚአብሔር አምላክከ
ወለእመ ኢዓ ቀብከ ቃሊ ኢያፈቅረከ ኪያሁ ወእገብረከ ትእዛዞ — "And if you do
not hear the book, you do not hear the Lord your God; and if **ኢዓ
ቀብከ** my word (ቃሊ, index 139, gloss NULL), he will not love you,
and I will make you do his commandment." The verse stands in 1
Meqabyan 7's charge, on the Deut. 30 frame of 7:9 ("behold, the word
is near to you, in your mouth and in your hand", item 1's stem): the
word is near, and the charge turns on keeping it. The token stream
splits the verb across two tokens: **ኢዓ + ቀብከ**. Book 93 is
Ge'ez-only by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ልብከ, ስብከ, ቀልከ, ቀረብከ,
ቀብለ, ቀብአ, ቀብአከ, ቀብኦ, ቀብዐ, ቀብዐከ, ቀብጸ, ቀብጹ, ብከ, አብከ, እብከ,
ወብከ, ዐቀብከ, ዓቀብከ, ዘብከ, ግብከ, ጸብከ"; missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 7:10.

### Evidence

Rejoined, the pair is **ኢዓቀብከ**: ኢ- (negation) + ዓቀብከ, the 2ms
perfect of **ዐቀበ** (n7105: "I,1… custodire… **servare, observare
praecepta, legem al.: Gen. 17,9; Ex. 12,24; Ex. 12,25; Lev. 19,37;
Num. 18,5; Ps. 102,17; Ps. 118,5; Ps. 118,8; Jer. 16,11… ዐቀበ፡ ኵሎ፡
ፍናውየ፡ Job 33,11") — "you did not keep", with ቃሊ "my word" as its
object: "if you do not keep my word". The rejoined verb stands whole
in this corpus in the identical collocation: 1M 33:8, "ወለእመሰ **ዓቀብከ
ቃልየ** ወትእዛዝየ አውርሰከ ሀገረ ቅድስተ — and if you keep my word and my
commandment, I will make you inherit the holy city" — the positive of
our verse's condition, word for word. Canon: ዓቀብከ 1×, ዐቀብከ 4×,
ዐቀበ 14×; our fragment ቀብከ alone is 0×, and ኢዓ alone is a word
nowhere in canon. In this layer ዓቀብከ's own row (1 token, 1M 33:8)
stands `unresolved`, gloss NULL, and ዓቀበ's row (2 tokens) likewise —
the rejoined form is not glossed, so no artifact cascade can fire; the
identification comes to Kit with the batch. The TEI has the split as
the grid does (LIT1819, ch. 7: "ወለእመ፡ ኢዓ፡ ቀብከ፡ ቃሊ") — the split
is in the witness's word division, the standing explanation for the
class.

### Analysis

*Attested:* the lexeme and its commandment-keeping sense (ዐቀበ n7105,
headword); the rejoined form whole in this corpus with the same
object (ዓቀብከ ቃልየ, 1M 33:8) and in canon (ዓቀብከ 1×, ዐቀብከ 4×); the
witness's split-word habit (items 3 and flag 7 in this batch alone).
*Inferred:* nothing beyond the rejoin itself. *Unknown:* nothing
material — except that the object ቃሊ (index 139) is itself still
unglossed and belongs to batch 34's walk; a ruling here does not
settle it.

**Recommendation: ARTIFACT — split-word: ኢዓ + ቀብከ = ኢዓቀብከ, "you
did not keep" — HIGH (identification).** On a ruling, both fragment
rows take the artifact text (route `kit_ruling_artifact`, the
batch-13/15/16/22/26/28 pattern): ቀብከ as the tail of ኢዓቀብከ, ኢዓ as
its head. The rejoined verb's own row (ዓቀብከ, 1 token, null-gloss)
is not settled by this ruling and awaits the walk in its own right
(adjacency note above).

---

## 3. ቀድከ — 1M 36:12 (1 token) — split-word artifact, with ዘፈ

### Occurrence

**1M 36:12** — ወሀብኩከ ክብረ ወስብሐተ በኀበ ሰብእ እለ ታሕቲከ ከመ ትግበር
ኵሎ **ዘፈ ቀድከ** ትቅትል ወታሁ ትሕንጽ ወትንስት ታክብር ወታኅሥር ታልዕል
ወታት ሕት ዚአከ ውእቱ — "And I gave you (flag 5) glory and praise among
the men who are under you, that you might do all **ዘፈ ቀድከ**: you
kill and you spare, you build and you demolish (flag 6), you honour
and you dishonour, you raise and you humble (flag 7) — it is yours."
The verse is 1 Meqabyan 36's retrospect of the king's God-given
authority, between 36:11's "I created you from where you were not"
and 36:13's "if you do the will of God…". The token stream splits the
relative verb across two tokens: **ዘፈ + ቀድከ**. Book 93 is Ge'ez-only
by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ቀልከ, ቀድሐ, ቀድሑ, ቀድሕ,
ቀድሖ, ቀድሙ, ቀድሱ, ቀድስ, ቀድሶ, ፈቀድከ"; missing: "no UNIQUE one-edit
target (Route F requires uniqueness); no segmentation or root
resolution". Refs: 1M 36:12.

### Evidence

Rejoined, the pair is **ዘፈቀድከ**: ዘ- (relative) + ፈቀድከ, the 2ms
perfect of **ፈቀደ** (n9950: "I,1… requirere, expetere, appetere…
**velle, cupere**, praemissa negatione nolle… **desiderare**") —
"that you desired": "that you might do all that you desired". The
rejoined word stands whole three times in this corpus (1M 5:32;
7:7; 36:6 — "ኀበ ዘፈቀድከ", "to whichever you desire", flag 15) and
once in canon (ፈቀድከ 19×, ፈቀደ 82×); the stem ፈቀደ is glossed in
this layer from its own entry (17 tokens, n9950). Our fragment ቀድከ
alone is 0× in canon. The head fragment **ዘፈ** carries a second
token in the corpus, and it is a second split: 2M 3:8, "ኀበ እግዚአብሔር
**ዘፈ ጠሮሙ** — to God who created them" (ዘፈ + ጠሮሙ = ዘፈጠሮሙ),
whose tail row already records the split in its evidence (route
`artifact_split`, gloss NULL — adjacency note above) while the head
row was left plain. So the ዘፈ row (2 tokens, route
`dillmann_body_ambiguous`, gloss NULL) is the head fragment of two
different words in two verses, and no single-pair artifact text can
honestly cover it. The TEI has the split as the grid does (LIT1819,
ch. 36: "ኵሎ፡ ዘፈ፡ ቀድከ").

### Analysis

*Attested:* the lexeme and its senses (ፈቀደ n9950, headword, glossed
in this layer); the rejoined form whole in this corpus (3×) and in
canon (1×, with ፈቀድከ 19×); the head fragment's second split,
already recorded on its mate's row. *Inferred:* nothing beyond the
rejoin itself. *Unknown:* nothing material about the identification;
what is open is only the form of the ዘፈ row's artifact text, below.

**Recommendation: ARTIFACT — split-word: ዘፈ + ቀድከ = ዘፈቀድከ, "that
you desired" — HIGH (identification).** On a ruling, ቀድከ takes the
artifact text as the tail of ዘፈቀድከ (route `kit_ruling_artifact`,
the standing pattern). For the head row, the honest text names both
splits — "split-word artifact — rejoins ቀድከ as ዘፈቀድከ 'that you
desired' (1M 36:12) and ጠሮሙ as ዘፈጠሮሙ 'who created them'
(2M 3:8)" — since a text naming only this batch's pair would leave
the row's second token unexplained; whether Kit wants the second
pair's tail (ጠሮሙ, gloss NULL) settled in the same ruling or left
for its own is stated here as the fork, exactly. The rejoined word's
own row (ዘፈቀድከ, 3 tokens) wears flag 15's wrong gloss and is not
settled by this ruling; ፈቀድከ's row (3 tokens, gloss NULL) likewise
awaits the walk.

---

## 4. ቂቅሐ — 1M 32:3 (1 token)

### Occurrence

**1M 32:3** — ወፀቃውዓ መዓር ወሀሊበ በግዕ ምስለ ቂቅሐ ሥርናይ ወአልባሰ ሠርጕ
ወኵሉ ዘይትፈከድ ሎሙ — "And honey (መዓር) and milk of sheep, with ቂቅሐ
wheat (ሥርናይ, n1941), and garments of ornament, and all that is
desired for them." The verse closes the gift catalogue of 32:2–3 —
vineyards they did not plant (flag 9), oil for anointing (flag 10),
wells they did not dig (flag 11), then honey, milk, our word with
wheat, and clothing — the Deut. 32:13–14 catalogue ("honey from the
rock… curds of the herd and milk of the flock, with fat of lambs…
and the finest of the wheat") retold as God's gifts to Israel. Our
form stands in construct before ሥርናይ "wheat". Book 93 is Ge'ez-only
by Kit's ruling; no draft rendering is claimed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ለቅሐ, ሞቅሐ, ቄቅሐ, ቅሐ,
ወቅሐ, ደቅሐ"; missing: "no UNIQUE one-edit target (Route F requires
uniqueness); no segmentation or root resolution". Refs: 1M 32:3.

### Evidence

Dillmann n3587: headword **ቄቅሕ**, "vel ቄቃሕ፡ subst. [referendum ad
radices قَيَّح…] proprie: pars rei purior meliorque, in specie:
farinae, hinc **flos farinae, simila, similago, ቄቅሐ፡ (v. ቄቀሐ፡)
ሥርናይ፡ Deut. 32,14; Ps. 147,3; Jsp. p. 276; ቄቀሐ፡ ሥርናይ፡ Macc.
f. 12**" — the finest flour, and the entry presents its construct
**ቄቅሐ** before ሥርናይ in the very collocation our verse carries,
citing Deut. 32:14 (the catalogue our chapter retells), Ps. 147:3,
and a Maccabees witness (Macc. f. 12, spelled ቄቀሐ). Canon: ቄቅሐ
2×; our exact string ቂቅሐ is 0× — it differs from the presented
construct in the first vowel order only (ቂ for ቄ) on an identical
skeleton, the same loose vowel spelling as item 1. In this layer
neither ቄቅሕ nor ቄቅሐ has a row, so no chain supports the ruling; it
rests on the entry's presentation directly. The bulk run's other
strings are other roots (ለቅሐ "to lend" n261, ሞቅሐ "to bind" n6605,
ደቅሐ "to pierce" n7946) with no place in a gift catalogue before
"wheat". The TEI spelling is the grid's (LIT1819, ch. 32).

### Analysis

*Attested:* the lexeme and its sense (ቄቅሕ n3587, headword); its
construct presented in the entry's own citations in our exact
collocation (ቄቅሐ ሥርናይ, Deut. 32:14; ቄቀሐ ሥርናይ, Macc. f. 12);
the verse's Deut. 32 frame. *Inferred:* our string is that construct
in this witness's vowel spelling. *Unknown:* any attestation of the
exact string ቂቅሐ (canon 0×, Dillmann 0).

**Recommendation: "finest flour of" — MEDIUM, top of the band.** The
presented construct of a headword, in the entry's own collocation,
in a verse retelling the entry's own first citation; kept below HIGH
because the exact spelling is attested nowhere and the ruling — not a
chain — does the work (the item-1 shape). It is not a class-approved
uncited construct: the stem has no glossed row for the class to
cascade from, and the construct is in fact cited — in the entry, not
in the layer. The single rendering is the noun's central sense in
construct: "with the finest flour of wheat".

---

## 5. ቂዕከ — 3M 2:17 (1 token)

### Occurrence

**3M 2:17** — ወሶበ ሰማዕካ ለዛቲቃል ቂዕከ ኅምዘ እምዘአፉከ ላዕለ ሔዋን ዓፅመ
ገቦሁ ለአዳም — "And when you heard (ሰማዕካ, batch 31's ruling) this
word (ለዛቲቃል, written as one token, gloss NULL), ቂዕከ poison
(ኅምዘ, flag 16) from your mouth upon Eve, the bone of Adam's side."
The verse stands in 3 Meqabyan 2's address to Satan: 2:15–16 set
Adam in the garden with the prohibition (flags 12–14), 2:17 turns on
the serpent who heard the word and answered it, 2:18–19 his misleading
of Eve, "created like an innocent dove". Our form is the serpent's
act, with ኅምዘ "poison" as its object and "from your mouth" as its
source. The Wikisource 3 Meqabyan draft's unit [16] recasts the
clause ("you placed treachery in his heart by the words you spoke
through your tongue to Eve") and renders neither our word nor the
poison, so no draft rendering is borrowed.

### Bulk-run record

Tokens 1; candidate: "one-edit target(s): ማዕከ, ምዕከ, ሦዕከ"; missing:
"no UNIQUE one-edit target (Route F requires uniqueness); no
segmentation or root resolution". Refs: 3M 2:17.

### Evidence

Dillmann n3591: headword **ቄአ**, "I,1 [קוֹא, قاءَ] Subj. ይቂእ፡
**vomere, evomere**: ከመ፡ ኢትቂእ፡ Prov. 25,16; ይቀይእ፡ Prov. 23,8;
ቄአ፡ እምአፉሁ፡ ደመ፡ ብዙኀ፡ Jsp. p. 302; ከመ፡ ይቂኦ፡ (sc. devoratum)
Sx. Masc. 1; Ex. 7,28; **(Satanae ait:) ሶበ፡ ሰማዕከ፡ ዘንተ፡ ቄእከ፡
ሕምዘ፡ እምአፉከ፡ ላዕለ፡ ሔዋን፡ Macc. f. 23**; etiam transl., revomere,
respuere…" — the entry cites this very clause, addressed to Satan,
from a Maccabees witness: "when you heard this, **you vomited poison
from your mouth upon Eve**", with the verb spelled **ቄእከ** (ቄአ +
the 2ms suffix -ከ). Our string ቂዕከ differs from that cited form in
two letters (ቂ for ቄ, ዕ for እ) — the witness's loose vowel spelling
plus the ዕ/እ interchange — on the same skeleton. Canon: ቂዕከ, ቄእከ
and ቄአ are all 0× (the verb is rare; its noun ቅያእ/ቂያእ "vomit" is
n3594). In this layer the stem has no row. The bulk run's three
strings (ማዕከ, ምዕከ, ሦዕከ) are suffix shapes of other words with no
verb for the clause. The TEI spelling is the grid's (LIT5839, ch. 2,
line n="16").

### Analysis

*Attested:* the lexeme and its sense (ቄአ n3591, headword); the
suffixed form presented in the entry's own citation of this clause
(ቄእከ ሕምዘ እምአፉከ ላዕለ ሔዋን, Macc. f. 23), object, source and
addressee all matching; the verse's frame — the serpent answering
the heard word. *Inferred:* our string is that suffixed form in this
witness's spelling. *Unknown:* any attestation of the exact string
ቂዕከ (canon 0×, Dillmann 0); any other lexeme of this spelling.

**Recommendation: "you vomited" — MEDIUM, top of the band.** The
entry's own Maccabees citation of the clause fixes the identification
beyond reasonable rivalry; kept below HIGH because the exact spelling
is attested nowhere and the step from ቄእከ to ቂዕከ is two letters, not
the unique one-edit variant the discipline grades HIGH. The single
rendering is the verb's central sense: "you vomited poison from your
mouth upon Eve" — with flag 16's counter-gloss "poison" riding
alongside, since the verse's two words stand or fall together.

---

## Summary for ruling

| # | Form | Ref | Recommendation | Grade |
|---|---|---|---|---|
| 1 | ቀሩብ | 2M 3:1 | "near" | MEDIUM, top (the headword ቅሩብ n3327 "propinquus de loco", construed with ለ in the entry and glossed in this layer at 1M 7:9 in the same construction; 26× canon; our spelling differs in the first vowel order only, exact string attested nowhere; the draft reads "is near Syria") |
| 2 | ቀብከ | 1M 7:10 | split-word ARTIFACT (pair: ኢዓ + ቀብከ = ኢዓቀብከ "you did not keep") | HIGH, identification (the rejoined verb stands whole at 1M 33:8 in the identical collocation ዓቀብከ ቃልየ; stem ዐቀበ n7105 "servare, observare praecepta"; both fragments take the artifact text; the object ቃሊ at index 139 is batch 34's) |
| 3 | ቀድከ | 1M 36:12 | split-word ARTIFACT (pair: ዘፈ + ቀድከ = ዘፈቀድከ "that you desired") | HIGH, identification (the rejoined word stands whole 3× in this corpus and 1× in canon, ፈቀድከ 19×; stem ፈቀደ n9950 glossed in the layer; the head row ዘፈ is also the head of the 2M 3:8 split ዘፈ + ጠሮሙ, so its artifact text must name both — fork stated in the item) |
| 4 | ቂቅሐ | 1M 32:3 | "finest flour of" | MEDIUM, top (the construct of ቄቅሕ n3587 "flos farinae, simila", presented in the entry in our exact collocation — ቄቅሐ ሥርናይ Deut. 32:14, ቄቀሐ ሥርናይ Macc. f. 12; 2× canon in the presented spelling; ours differs in one vowel order, attested nowhere; not a class-approved construct — the stem has no glossed row) |
| 5 | ቂዕከ | 3M 2:17 | "you vomited" | MEDIUM, top (ቄአ n3591 "vomere, evomere", whose entry cites this very clause from a Maccabees witness — ሶበ ሰማዕከ ዘንተ ቄእከ ሕምዘ እምአፉከ ላዕለ ሔዋን, Macc. f. 23; our spelling is two letters from the cited form and attested nowhere, which keeps it below HIGH; flag 16's "poison" rides with it) |

All five carry recommendations; there is no hold in this batch, and none
falls in a class-approved category, so all five come to Kit case-by-case.
The walk needed no skip — indices 134–138 were all unsettled as recorded.
Landing-base arithmetic, stated conditionally because batch 32 was still
unruled at walk time (verified live above): if all five settle as
recommended, **seven** rows change from null — the five items plus the two
split head fragments ኢዓ and ዘፈ — for **+7 forms / +8 tokens** (ዘፈ's row
carries 2 tokens). From the current live base that is **4,204 → 4,211
forms, 13,114 → 13,122 tokens**; if batch 32's four recommendations land
first (4,204 → 4,208 forms, 13,114 → 13,118 tokens, its hold ስዕዎ staying
null), batch 33 then lands on **4,208 → 4,215 forms, 13,118 → 13,126
tokens**. The live-error flags at the head of this file — ለሶርያ (1 token),
ትባዕ (1), ለዘአዕበየከ (1), በጽድቅከ (1), ወሀብኩከ (1), ወትንስት (1), ሕት (1,
a fragment), ኃይለ (10), ኢተከሉ (1), ወለቅብዓ (1), ዘኢከረዩ (1), ይብል (10),
ኢትብላዕ (1), ወአለበዎ (1), ዘፈቀድከ (3), ኅምዘ (1), ሕምዘ (1); **seventeen
flags, 38 tokens in all** — are replacement-only and change no totals.
Fourteen of the flag counter-glosses carry HIGH-grade evidence from their
own headwords or presented forms (ለሶርያ n10390, ትባዕ n4054, ለዘአዕበየከ
n7159, በጽድቅከ n9563, ወሀብኩከ n6398, ወትንስት n4794, ኃይለ n4628, ኢተከሉ
n4329, ዘኢከረዩ n6125, ይብል, ኢትብላዕ, ዘፈቀድከ n9950, ኅምዘ and ሕምዘ n579);
two are graded MEDIUM and are labeled as such in their entries (ወለቅብዓ —
no headword for ቅብዕ on hand; ወአለበዎ — no article for አለበ on hand, the
verb attested only in a citation at n9221); flag 7 (ሕት) is a fragment
whose counter-treatment is the artifact text, not a gloss. The cascade
check found no candidates, so no cascade gains ride with this batch.
Adjacency items ride with the batch for Kit's awareness, none of them
settled by any ruling here: ዓቀብከ (1 token, item 2's rejoined word,
itself unglossed) and the ዓቀበ-target rows; ፈቀድከ (3 tokens) and
ወፈቀድከ (1, waiting on it); ጠሮሙ (2M 3:8, gloss NULL, sharing item 3's
head fragment — the fork in item 3); ወታት + ሕት (flag 7's pair, 1M
36:12); ለዛቲቃል (item 5's verse-mate, gloss NULL); and ቃሊ (index 139,
item 2's object), which belongs to batch 34's walk.
