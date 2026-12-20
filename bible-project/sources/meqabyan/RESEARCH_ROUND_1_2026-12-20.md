# RESEARCH ROUND 1 — 2026-12-20 (read-only; no DB writes, no applies)

Live state verified at census time: layer 5,889 glossed forms / 17,750 tokens (79.6%);
residue **3,387 forms / 4,544 tokens**, of which **2,495 tokens fall in book 93**
(verse_ids 34110–34871). All counts below are recomputed from the live DB
(`meqabyan_gloss` gloss IS NULL; book-93 split from `meqabyan_words`).

---

## 1. Fresh residue census

### 1a. By route

| route | forms | tokens | book-93 tok |
|---|---|---|---|
| unresolved | 1,885 | 2,745 | 1,519 |
| segmentation | 766 | 983 | 535 |
| canon_stem | 217 | 239 | 123 |
| kit_ruling_variant | 183 | 191 | 115 |
| fold_canon | 157 | 175 | 101 |
| dillmann_body_ambiguous | 99 | 118 | 54 |
| dillmann_headword_ambiguous | 24 | 35 | 16 |
| kit_ruling_segmentation | 21 | 21 | 14 |
| fold_ambiguous | 17 | 18 | 10 |
| artifact_split | 11 | 11 | 6 |
| name | 5 | 6 | 2 |
| dillmann_body | 2 | 2 | 0 |
| **total** | **3,387** | **4,544** | **2,495** |

### 1b. Token-weight distribution

| band | forms | tokens |
|---|---|---|
| ≥5 tokens | 41 | 205 |
| 3–4 tokens | 227 | 749 |
| 2 tokens | 471 | 942 |
| 1 token | 2,648 | 2,648 |

The residue is a long tail: 78% of unglossed forms are singletons, and the
≥3-token head is only 268 forms / 954 tokens.

### 1c. Class map — every unglossed form in exactly one class

Precedence (a form is claimed by the first class that names it):
(vii) named holds → (ii) §7 blocked stems + dependents → (i) §7 forked
dependents → (iii) segmentation with non-corpus stem → (iv) kit_ruling_variant
→ (v) canon_stem / fold_canon → (vi) remainder. Partition asserted in code:
3,387 forms / 4,544 tokens, no double-assignment.

| class | forms | tokens | book-93 tok |
|---|---|---|---|
| (i) §7 forked dependents (stems graded HIGH/MEDIUM) | 56 | 68 | 41 |
| (ii) §7 blocked stems (17) + their dependents (19) | 36 | 42 | 20 |
| (iii) segmentation, recorded stem is a non-corpus canon/index string | 681 | 878 | 474 |
| (iv) kit_ruling_variant residue | 183 | 191 | 115 |
| (v) canon_stem + fold_canon residue | 374 | 414 | 224 |
| (vi) plain unresolved (remainder — see sub-lines) | 2,025 | 2,919 | 1,602 |
| (vii) named holds | 32 | 32 | 19 |
| **total** | **3,387** | **4,544** | **2,495** |

Class (iii) detail: of the 766 unglossed segmentation forms, 682 have a
non-corpus target (879 tok); 681 land in (iii) after precedence (one was
claimed earlier). 21 segmentation forms point at a still-unglossed corpus row
and 63 at a glossed corpus row whose chain did not fire — of those, all but 6
are claimed by (i)/(ii)/(vii); the 6 remainder forms sit in (vi):
ለቃለ, ቃለከ, ወቃለ (target ቃለ, glossed — chain silent), ወአኃጕል (target ኃጕል,
glossed), ኢይት, ወይት (target ይት, NULL — see §3).

Class (vi) sub-lines by route: unresolved 1,844 forms / 2,701 tok ·
dillmann_body_ambiguous 95 / 114 · dillmann_headword_ambiguous 24 / 35 ·
kit_ruling_segmentation 21 / 21 · fold_ambiguous 17 / 18 · artifact_split
11 / 11 · segmentation remainder 6 / 11 · name 5 / 6 · dillmann_body 2 / 2.
(Batch 84's blocked ሐተ, ይት, አስሕቶ sit inside (vi) — ሐተ in
dillmann_body_ambiguous, ይት and አስሕቶ in unresolved — and are researched in §3.)

Class (vii) — the 32 named holds, each verified still gloss-NULL:
ዱኒ (carve-out hold) · fork holds ንሕነሰኪ, ይበክዩነ · standing holds ለሌሎሙ,
ለታልየ, ሉብኦ, ሙኮኑ, ስዕዎ, በጎድ · the ይሰግዱ exclusion (ይሰግዱ itself; its
target ሰግዱ is glossed — the chain is excluded on the person-marking ruling,
and no other unglossed form targets the chain) · batches-50–79 Leslau-avenue
holds ወጠልማ, ያተ, ይረ, ይከ, ይዝቲ, ዘታስት, ፍራ, ገልቡ, ገራዊሆሙ, ዘያዐርሁ, ዘይትመ,
ውገፍትዖን · Leslau queue ወአነፂ, ወዊኖ, ወየሐዑ, አዓትት, ኢለምኒ, እሲዝዝ, እኢዝዝ,
ወሊቱኒ, ወይትረ, ወይከም. All are 1-token forms.
Note: several names carried as "holds" in older records are NOT in the
residue — አመክሮ, ወኃጥአ, ዓረፍት, ወረርሁ, ሰበዎተ, ፈንዎቶሙ, ዋሲ, ተሐየይክዋ carry
(non-NULL) dump-era glosses and so count as glossed under the standing
definition; they are quality items, not residue.

---

## 2. §7 forked dependents — the 75 leads worked

All 75 forms verified still gloss-NULL (90 tokens live, matching the register).
Each lead was worked against the live occurrence contexts (full verse text
reconstructed from `meqabyan_words` — several dossier pulls had truncated
mid-verse, and the full verses decide a dozen items the register left open)
and against the Dillmann CSV where an entry was claimed.

**Result: 67 direct-settle-ready (82 tok) · 2 still-forked (2 tok) · 6 dead
leads (6 tok).**

### 2a. Direct-settle-ready (67 forms / 82 tokens)

Provisional grades: MEDIUM throughout, except the three stacking forms on
HIGH-adjudged stems (HIGH). Groups:

*Suffix stacking — true parse (Kit's 2026-12-20 class shape), 24 forms:*
ስሞሙ "their name" HIGH · ቤቶሙ "their house" HIGH · ደሞሙ "their blood" HIGH ·
እምንዳቤሆሙ "from their affliction" · እምንዳቤክሙ "from your (pl.) affliction" ·
ይከውኖሙ "it will be theirs" (rides the MEDIUM ይከውን stem) · ወያመልኮሙ "they
worship them" (number fork closed by 1M 1:2) · እደዊክሙ "your (pl.) hands" ·
ዓውደሙ "around them" · ሐመይዎሙ "they wronged them" (number fork closed by
2M 6:8) · መዋዕሊክሙ "your (pl.) days" · ቅኔክሙ "your bondage" · አልህምቲክሙ
"your (pl.) cattle" · ፍናዊክሙ "your (pl.) ways" · ወአሥራተኒ "and my tithe" ·
ወይከውሙ "and it will be theirs" (truncated spelling of ይከውን + -ኦሙ) ·
ይስሕብዎ "he draws him" · ይትቃወምዎ "he opposes him" · ትፈድዮሙ "you repay
them" · ሀለዉከ (lead verse 2M 14:15, "from where you are") · ኢየአምሩክሙ "they
do not know you (pl.)" · ኅድግዎ "forsake them" · ይፍዲከ "he will repay you" ·
ገቢሮሙ "their doing" (see context note below).

*Paradigm cells — settle directly as their own cell, 18 forms:*
ንሑር "let us go" · ይሑር "that he go" · ትዕቀብ "you keep" · ይዕቀብ "he keeps" ·
ይነግሡ "they will reign" · አንብብ "that I speak" · አድኅኑ "save! (pl.)" (a
different cell from its stem's) · ወኊልቆሙ "and count them!" (1M 36:41, the
imperative — a different category from its noun stem) · ይፍልጡ "they know,
they distinguish" (cell on the ፍልጡ stem, whose headword was not located) ·
ትበጽሑ "you (pl.) will reach" (3M 6:8 — the
address is plural throughout: መዋዕሊክሙ, ዘሀሎክሙ; the dossier's 2ms/3fs fork
missed the 2mpl reading the full verse decides) · ወሞቱ "and they died"
(1M 15:15 ወወድቁ ወሞቱ) · አፈቅሮሙ "I love them" (1M 31:6, 1sg frame decisive) ·
ተፈሣሕነ "we rejoiced" (1pl perfect context, 2M 19:6) · የሐዩ "he lives" ·
ንስማዕ "let us hear" · ይወርዱ "they will go down" (see §3, ወርዱ) ·
አፍርህዎሙ "they frightened them" · ወአፍርህዎ "and he frightened them"
(causative cells; their own contexts at 1M 2:13 / 2M 6:15 carry them even
though the stem's own occurrence reads nominal — §3, ፍርህዎ).

*Variant / absolute spellings and corrected parses, 5 forms:*
ሠናያት "good things" · ኃዘን "grief" · ዕቤር "widows" · እምድረ "from the land
of" (corrected parse እም + ምድረ; the recorded stem ድረ is a split tail — §3) ·
እሰከ "until" (2M 3:12, the እስከ compound reading verified in context).

*Context-opaque in the dossier, decided by the full verse, 13 forms:*
በዓውደ "around" (1M 1:20 — hangings worked around the frame of his house;
the stem's 'around' reading holds) · በአልባሰ "in garments" (3M 10:20 —
negated luxury list: "not in fine garments, adorned with gold and silver") ·
ዘገብረት "maidservant of" (1M 28:48 ዘገብረት አስቴር, "Esther's maidservant",
is decisive) · ለአበ "to (your) fathers" (1M 14:19 — the Exodus oath formula;
the ዊክሙ tail completes the possessive) · ለዕቤራተ "for the captive women"
(1M 25:13, parallel to ለእጓለ ማውታ) · የሀቡ "that they give" (1M 25:17 —
"what God gave them, that they give to the stranger and the poor") ·
ወትትክል "and you can" (2M 9:11 — the same verse opens with the whole form
ወትትፌሣሕ; the doubled-ት parse is the verse's own pattern) · ወዓቅምዎሙ "and
they bound them" (1M 3:4 — a chain of 3mpl perfects: seized, beat, bound,
flogged, brought before the king; the noun reading cannot enter the chain) ·
ወይሴስዮሙ "and he nourishes them" (the feed/shelter fork closes on FEED at
both occurrences: 1M 36:23 "he feeds them manna in the wilderness", 36:33) ·
ወኢይትከሃል "and it is not able" (2M 14:30, full form displayed) ·
ዘድልወ "that is prepared" (2M 20:11; the n7809 'dignitas' rival is named in
§3 under ድልወ) · ወሦከ "and a thorn" (2M 17:10, paired with ዕቅፍት
'stumbling-block'; headword ሦክ n1904) · ካልዓነ "another" (1M 1:9 — the verse
uses ካልዓን and ካልዓነ for the same word; grade MEDIUM because ካልዓን itself
is still unglossed).

*Name/catalogue and nominal dependents, 3 forms:*
ወባርቅሃ "her Barak" (3M 8:7 catalogue construction — 'their Esther, her
Mordecai, her Barak'; possessive-on-name is the construction itself) ·
ወቀዳሜ "and the former things" (2M 4:18 nominal occurrence; the stem's
adverbial candidate does not govern this occurrence) · አጽንዓ "he hardened"
(causative cell on the fold-identified noun ጽንዕ n9399).

*Under blocked stems, settled by their own leads, 4 forms:*
አኃው "brothers" (both occurrences, 1M 15:10 / 15:14, unambiguous) · ሀበኒ
"give me!" (2M 10:11) · የዋሃነ "the gentle ones" (የዋህ n7776 now
CSV-confirmed) · ዘዓለወ "who disobeyed" (riding the stem yield in §3).
(The group lists above mix both populations; the blocked-stem dependents
in the ready set are አኃው, አፍርህዎሙ, ወአፍርህዎ, እምድረ, እሰከ, የሐዩ, ንስማዕ,
ሀበኒ, የዋሃነ, ወሦከ, ወኢይትከሃል, ዘድልወ, ይወርዱ, ዘዓለወ = 14 forms / 17 tok.
Arithmetic: ready 53 graded-stem (65 tok) + 14 blocked-stem (17 tok) = 67
forms / 82 tok; group lists 24 + 18 + 5 + 13 + 3 + 4 = 67.)

### 2b. Still-forked (2 forms / 2 tok)

- ውእቶሙኒ (1 tok) — the -ኒ enclitic on the pronoun: 'they indeed' vs 'they
  also'; the enclitic rendering on pronouns is not a ruled composition.
- ቀዳሜሁ (1 tok) — possessive suffix on the adverbial stem ቀዳሜ: a 'his
  former state' reading is not generable from the adverbial candidate, and
  no nominal anchor exists at its occurrence.

### 2c. Dead leads (6 forms / 6 tok)

- ለዝ — its sole occurrence (1M 4:32) is the severed head of ለዝንቱ 'to
  this' (see §3, ንቱ). Not a gloss item; remedy is the split-word rejoin.
- ወትት — severed ትት- prefix (1M 33:6); rejoin machinery.
- ወእ — severed head (3M 10:10); rejoin machinery.
- ወኢያ — severed head (1M 21:10, the passage itself annotates '[fragment of
  ያፈጥን]'); rejoin machinery.
- እምንቱ — verse-final at 2M 3:27 and the next verse does not continue the
  clause; the demonstrative lead is unconfirmable. Missing witness: a
  printed-edition reading of 2M 3:27.
- እሰኩ — verse-initial at 2M 16:1; the እስከ-compound lead does not verify
  against the full context ('እሰኩ ሐሊ ለሊከ' — no temporal clause follows).
  Missing witness: a printed-edition reading of 2M 16:1.

---

## 3. Blocked re-examination — 17 §7 stems + batch 84's 3

One fresh attempt per stem: spelling variants against the Dillmann CSV,
all occurrences read in full-verse context, and neighbor checks for
split-fragment hypotheses. **Yielded: 7 gloss candidates + 2 split-tail
identifications. Still blocked: 11, each with its missing witness named.**

### Yielded

- **ዓለወ** — candidate **"he disobeyed, he transgressed" — HIGH.** The
  dossier blocked it on the entry's head sense (n6924 'reflectere,
  retorquere sonum'). The entry's tail carries the governing senses:
  ἀπειθεῖν, ἀσεβεῖን, ἀνομεῖν, deficere a religione (Jes 33:14 ዐለዉኒ
  ἀπέστησαν). At 1M 6:22 (the Saul passage, Samuel addressed) 'እስመ ዓለወ
  ቃልየ ወኢሰምዓ ትእዛዝየ' — "because he disobeyed my word and did not heed
  my commandment" — is decisive. Its dependent ዘዓለወ yields with it (§2a).
- **ሀበ** — candidate **"where" — HIGH** (same-verse doublet). At 2M 12:9
  the verse itself uses እምኀበ twice ('from where they are not… he created
  them from where they were not'); ሀበ is the ኀበ spelling variant in the
  same verse: 'they do not know where they are'. (The dependent ሀበኒ 'give
  me!' is a separate verbal homograph — §2a.)
- **ፍርህዎ** — candidate **"fear of (the Lord)" — MEDIUM.** The sole
  occurrence (2M 10:1) is addressed to kings and judges: 'ኢትሑሩ በፍኖተ
  ዚአሁ አላ ፍርህዎ ለእግዚ አብሔር ዘፈጠርክሙ' — the causative-perfect rival
  ('he frightened him') has no subject/object fit; the nominal possessive
  is the only parse the syntax admits. The dependents presuppose the
  verbal reading but are carried by their own contexts (§2a).
- **ስማዕ** — candidate **"hear!" — MEDIUM.** Both occurrences take the
  imperative: 3M 10:1 is verse-initial before a conditional ('ስማዕ ለእመ
  ኢተአምን…' — "Hear: if you do not believe…"), where the noun rival
  ስማዔ 'fame' (n2554) cannot parse; 1M 8:1 fits the same interjection
  ('…also — hear — I tell you'). The ሰምዐ entry (n2545) paradigm family
  supports the cell.
- **ሦከ** — candidate **"thorn (of)" — MEDIUM.** Headword ሦክ n1904
  ('spina') is attested in the CSV; the stem's occurrence is the construct
  'ዕፅ ሦከ ሞት' — 'a tree, a thorn of death' (3M 2:16) — and the dependent
  ወሦከ corroborates (2M 17:10).
- **ኢይትከሃል** — candidate **"it is not able, it cannot be" — MEDIUM.**
  The dossier's pull truncated the verse; the full form IS displayed at
  1M 7:25: 'ከማሁኪ ኢይትከሃል ከመ ኢይትነሥኡ ሙታን እም ከመ በጽሐ ጊዜሁ' — "just
  so, it cannot be that the dead rise before the time has come". The
  ኢ + ይትከሃል (ከሃለ) morphology and the context agree.
- **ድልወ** — candidate **"prepared" — MEDIUM.** The dependent's clause
  (2M 20:11, 'the eternal judgment ዘድልወ ሎሙ, that they be repaid
  according to their deeds') anchors the participle reading for the stem's
  own 'በኵነኔ ድልወ' (1M 7:23). Standing rival, named: n7809 attests a
  substantive ድልወ 'dignitas' (Ludolf's example) — it parses at neither
  occurrence, but it is why the grade stays MEDIUM.

### Split-tail identifications (diagnosis yields — the form is not a lexeme;
closure is the rejoin machinery, not a gloss)

- **ሐዩ** — tail of ወተሐዩ at 1M 2:19: the preceding token ወተ is the
  severed head; rejoined, 'ዘትቀትል ወተሐዩ' — "who kills and gives life"
  (the address is to God, the Creator). Rejoined reading MEDIUM; the
  printed edition would confirm the word division.
- **ንቱ** — tail of ለዝንቱ 'to this' at 1M 4:32 ('ዘይመስሎ ለዝ ንቱ ምግባር' =
  ለ + ዝንቱ split as ለዝ|ንቱ). ዝንቱ is attested (n7625; its paradigm's
  እሎንቱ shows the -ንቱ formative). Its dependent እምንቱ remains a dead
  lead (§2c) — the same tail analysis is available there but the
  2M 3:27 clause cannot be verified.

### Still blocked (11) — missing witness named for each

- **ኃው** (2M 14:33) — the full verse is now read and the syntax still
  does not resolve ('ወይትረ ኃው አብያተ መዛግብተ ነፍሳት'). Missing: a
  printed-edition reading of 2M 14:33, or Leslau CDG s.v. ኃው.
- **ድረ** — not a lexeme: tail of በምድረ, proven in-verse at 1M 28:40
  ('ዘርዖሙ በም ድረ ፋርስ' = 'their seed shall not remain in the land of
  Persia'). No witness missing — closure is the split-form rejoin, the
  same remedy its dependent እምድረ already takes (§2a).
- **እሰ** — sole occurrence 2M 1:2 ('እምሰማርያ እሰ ዓውደ ለኢየሩሳሌም') has
  no ከ neighbor and does not fit the እስከ-compound pattern the dossier
  supposed. Missing: a printed-edition reading of 2M 1:2.
- **ትት** — severed ትት- prefix; the artifact is now PROVEN at 3M 5:6,
  where the same verse carries the whole form ትትፈደይ beside the split
  ትት ፈደይ. Not a lexeme. The 2M 14:22 rejoin (ትት + ዓሠር) is
  unidentified — missing: a printed-edition reading of 2M 14:22.
- **ወአ** — severed head at both occurrences. The 2M 8:17 rejoin
  (ወአ|ልቦ, 'and there is not in his heart judgment') is fairly secure;
  the 1M 27:11 rejoined whole (ወአ|ስተናቢሮ) is unidentified. Missing: a
  printed-edition reading of 1M 27:11.
- **ኢያ** — fused negation head (ኢ + ይ) at 3M 9:19: 'ከመ ኢያ ጥፍዕክሙ'
  reads as the split of ኢያጥፍዕክሙ, 'that he not destroy you', in a series
  of ኢ- purpose clauses. A fragment, not a lexeme. Missing: a
  printed-edition reading of 3M 9:19 to confirm the division.
- **የዋሃ** — the lexeme is now CSV-confirmed (የዋህ n7776, 'comis, mitis,
  lenis, mansuetus'), but the stem form's category (feminine adjective vs
  noun 'gentleness') is undecidable: its sole occurrence is verse-final
  at 2M 11:4 and 2M 11:5 opens a new sentence. Missing: a printed-edition
  reading of 2M 11:4's full clause.
- **ወርዱ** — the dependent yields verbally (1M 36:42, 'they will go down
  into Sheol'), but the stem's own occurrence (2M 20:13, the Balaam fee
  passage, 'በነሢኦ ህልያን ወርዱ') still splits between the noun 'youths'
  and the verb. Missing: Leslau CDG s.v. ወርድ, or a second occurrence of
  the stem form.
- **ሐተ** (batch 84) — no headword in the CSV; sole occurrence 2M 6:14
  ('ምሉ ሐተ እንዘ ይነውም' — 'full of ___, while sleeping') admits only
  guesses ('drowsiness', 'fear'). Missing: Leslau CDG s.v. ሐተ, or a
  printed-edition reading of 2M 6:14.
- **ይት** (batch 84) — severed ይት- prefix; the rejoin is PROVEN at
  2M 20:11 (ይት|ፈደዩ = ይትፈደዩ, 'they will be repaid' — the same verse
  as ዘድልወ) and probable at 1M 36:23 (ይት|ዔሦሙ). Not a lexeme; closure
  is the rejoin machinery. Its dependents ኢይት, ወይት (class vi) inherit
  the diagnosis.
- **አስሕቶ** (batch 84) — sole occurrence 3M 2:1 does not close: the
  causative-noun reading ('deception of the kingdom of heaven') and a
  verbal reading both stand open in a garbled clause. (Fork 16 settled
  the dependent ለአስሕቶ 'for deception', not this stem.) Missing:
  Leslau CDG s.v. ስሕተ, or a printed-edition reading of 3M 2:1.

---

## Round summary

- Residue mapped exactly: 3,387 forms / 4,544 tokens in seven classes;
  the working mass is (vi) plain unresolved (2,025 / 2,919) and (iii)
  non-corpus-stem segmentation (681 / 878).
- §7 fork register: **67 of 75 leads settle directly (82 of 90 tokens)**,
  2 remain forked, 6 are dead (4 of them split artifacts whose remedy is
  the rejoin machinery, not glossing).
- Blocked stems: **7 gloss yields** (ዓለወ HIGH, ሀበ HIGH, ፍርህዎ, ስማዕ,
  ሦከ, ኢይትከሃል, ድልወ — MEDIUM) + 2 split-tail identifications (ሐዩ,
  ንቱ); 11 still blocked, every one with its missing witness named —
  six of the eleven are artifacts or fragments whose closure is
  mechanical (rejoin) or edition-dependent, and only ኃው, እሰ, የዋሃ,
  ወርዱ, ሐተ, አስሕቶ await a lexical witness (Leslau CDG / printed
  edition).
