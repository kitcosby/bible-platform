# NEXT PASS PREP — Meqabyan gloss layer — 2026-12-20

Read-only prep (no DB writes, no GitHub). Verified live from `bible_v2.db`
(read-only URI), `name_scan_results.json`, `NAME_RESIDUE_SCAN_2026-12-20.md`,
`batch87_apply_plan.json`, `BATCH87_DOSSIER_2026-12-20.md`, the GLOSS_LAYER
record (`sources/meqabyan/GLOSS_LAYER_2026-12-14.md`), and
`tables/dillmann/dillmann_entries.csv`.

Live state verified: **7,150 forms / 19,910 tokens glossed (89.3%)** of
9,276 forms / 22,294 tokens; book 93 (1M) 10,811 / 12,113 tokens.
Book key: 93 = 1M, 94 = 2M, 95 = 3M. Occurrences below are in reading order.

## 0. Verification of the parent check — CONFIRMED, with two additions

- Of the name scan's 21 Bucket-A forms, exactly the 8 named were settled by
  batch 88: ለበለዓም "to Balaam", በለዓም "Balaam", እምአዳም "from Adam",
  ወለአሮን "and to Aaron", ወመርደክዮስኒ "and Mordecai", ወአዳም "and Adam",
  ወኢያቡሴዎን "and the Jebusites", ወፈንቶስ "and Phinehas (personal name)"
  (not the scan candidate "Fentos").
- **Remaining: 13 forms / 20 tokens, all still gloss-NULL** — confirmed.
- Two scan misses found while checking all dressed forms of these names,
  both unglossed and settle-ready on the same evidence (§1.14–1.15):
  ወኖኅሰ (1 tok) and ወአዳምሰ (1 tok). Including them: 15 forms / 22 tokens.
- Scan erratum: ብንያም's occurrence is **1M 2:1**, not 1M 2:11 as the scan
  report states (DB: ወሀሎ ብእሲ እምሕዝበ ብንያም ዘስሙ መቃብዮስ).

---

## 1. Remaining ready names — 13 forms / 20 tokens (+2 scan misses)

**Parenthetical rule applied:** for every distinct name below, the Dillmann
CSV entry was read in full. **No entry states a literal meaning** for any of
them — they give identifications only (e.g. "Jacobus", "Tarsus urbs",
"n. pr. regis Israelitarum David", Adam "hominis protoplasti"). The in-house
`strongs_name_meaning` table (33 Greek-name rows, Strong's-keyed) has no
link to these Ge'ez forms. Therefore **no parenthetical is carried anywhere**
in this pass; transliteration/identification alone, per Kit's rule. Each
name's first occurrence across all dressed forms (settled included) is
marked ★ — that is where a parenthetical would sit if a lexicon ever
supplied one.

- **1.1 ወለያዕቆብ** — 4 tok — **"and to Jacob"** — HIGH
  - Composition: ወ + ለ + ያዕቆብ. Dillmann n11086 ያዕቆብ n. pr. "Jacobus
    (Ptrr. Al. L). || yāʿqob n. pr. m. (personal name) James…" — identification
    only, no literal meaning.
  - Occurrences: 1M 14:21 (…ለአብርሃም ወለይስሐቅ ወለያዕቆብ…), 1M 21:30, 1M 21:31,
    2M 10:25 — all in the Abraham/Isaac/Jacob triad with ለ.
  - ★ First occurrence of Jacob overall: ወያዕቆብ at 1M 2:22 (settled, gloss
    still the Latin dump "Jacobus (Ptrr. Al. L).", proper_name=0 — flag fix
    candidate, §1.16). Settled dresses: ለያዕቆብ, ወለያዕቆብኒ, ወያዕቆብ, ያዕቆብ,
    all dump-glossed, none proper_name-flagged.
- **1.2 ሬማት** — 3 tok — **"Remath"** — **MEDIUM (context-only; pull-out
  candidate)**
  - No Dillmann entry at all (zero hits in the CSV). Identification rests on
    context alone: 2M 1:6 ሀገሩ ሬማት ዘሞዓብ "his town, Remath of Moab";
    2M 3:1 ቀሩብ ሬማት ዘሞዓብ ለሶርያ; 2M 3:3 ምድረ ሬማት "land of Remath".
    Place-name slot is consistent in all three, but nothing lexically
    attests the reading — context-only caps at MEDIUM. Transliteration
    "Remath" is the scan's; no lexicon meaning, no parenthetical.
  - ★ First (and only form): 2M 1:6.
- **1.3 ባላቅ** — 3 tok — **"Balak"** — HIGH
  - No Dillmann name entry (n3777 በለቅ lists ባላቅ only as a variant spelling
    of "marble" — a homograph bystander, not this lexeme). Identification is
    occurrence-certain: all three are ባላቅ ወልደ ሶፎር "Balak son of Zippor" in
    the Balaam pericope — 2M 10:5, 2M 10:9, 2M 10:11. No literal meaning
    stated anywhere in-house; no parenthetical.
  - ★ First: 2M 10:5.
- **1.4 ብንያም** — 1 tok — **"Benjamin"** — HIGH
  - Dillmann n10552 ብንያምን n. pr. ", ብንያሚን፡ (passim ብንያሞን፡) Benjamin
    (Ptrr. Al. XXXVIII). || … ብንያም፡ bǝnyām 72 n. 44…" — the corpus spelling
    ብንያም is cited in the entry itself. No literal meaning.
  - Occurrence: 1M 2:1 እምሕዝበ ብንያም ዘስሙ መቃብዮስ "from the tribe of
    Benjamin, whose name was Maqabyos". ★ First and only occurrence.
- **1.5 ተርሴስ** — 1 tok — **"Tarshish" or "Tarsus" — FORK, MEDIUM/hold
  (pull-out candidate)**
  - Two Dillmann entries compete: n10591 ተርሴስ n. pr. "Tarsus urbs. ||
    tarses n. pr. (place name)"; n4256 ተርሴስ n. peregr. "θαρσίς, θαρσείς,
    תַּרְשִׁישׁ, nomen gemmae, chrysolithus vel topazius … n. pr. Tartessi
    emporii Hez. 27,12".
  - Occurrence: 2M 8:16 እምባሕረ ተርሴስ እስከ ባሕረ ኢያሪኮ "from the sea of
    ተርሴስ to the sea of Jericho" — a *sea* in a territorial-expansion
    catalogue. "Sea of Tarshish" (the biblical maritime horizon) fits the
    slot better than the inland city Tarsus, but the scan's candidate was
    "Tarsus" on n10591. This does not survive occurrence checking as a
    clean HIGH either way; it needs Kit's pick or a MEDIUM settle as
    "Tarshish". No literal meaning in either entry; no parenthetical.
  - ★ First and only occurrence: 2M 8:16.
- **1.6 ወለኤልያስ** — 1 tok — **"and to Elias"** — HIGH
  - Composition: ወ + ለ + ኤልያስ. Dillmann n10694 ኤልያስ n. pr. "Elias. ||
    ʾelyās n. pr. (personal name)". (Homograph n5406 ኤልያስ "olea, oliva"
    is excluded by context.) No literal meaning.
  - Occurrence: 2M 11:20 ወለሳሙኤል ወለኤልያስ በኢየሩሳሌም… "and to Samuel and
    to Elias in Jerusalem…". ★ First and only form of Elias in the corpus.
- **1.7 ወለከለዳውያን** — 1 tok — **"and to the Chaldeans"** — HIGH
  - Composition: ወ + ለ + ከለዳውያን (settled "the Chaldeans", 5 tok).
    Dillmann n10981 ከልዳዊ ", ከሌዳዊ፡, ከለዳዊ፡ Chaldaeus." No literal meaning.
  - Occurrence: 1M 2:10 …በኵሉ ምድረ ሞዓብ ወለከለዳውያን. ★ **This remaining
    form is itself the name's first occurrence** (settled ከለዳውያን first
    appears 1M 28:38; ከለዳውያንሰ 2M 12:14, the only proper_name=1 dress).
- **1.8 ወለዳዊት** — 1 tok — **"and to David"** — HIGH
  - Composition: ወ + ለ + ዳዊት. Dillmann n8121 ዳዊት n. pr. "n. pr. regis
    Israelitarum David . psalterium, liber biblicus…" — identification
    ("king of the Israelites"), no literal meaning.
  - Occurrence: 1M 21:30, in the patriarch list (…ወለያዕቆብ ወለዳዊት
    ወለሕዝቅያስ ወለሳሙኤል…). ★ First occurrence of David overall: ወዳዊት
    "and David" at 1M 6:2 (settled). Note ዳዊት (10 tok) and ለዳዊት (5 tok)
    still carry the Latin dump gloss, proper_name=0 (§1.16).
- **1.9 ወበለዓም** — 1 tok — **"and Balaam"** — HIGH
  - Composition: ወ + በለዓም (settled "Balaam", batch 88). Spelling note: the
    form is ወ+በለዓም exactly, no variant letter; the scan JSON's candidate
    "balaʿām" is Dillmann's transcription (n11366 በለዓም "balaʿām n. pr.
    (personal name)"; cf. n10514 "Bileam."). With በለዓም settled as "Balaam",
    the composed gloss is "and Balaam". No literal meaning.
  - Occurrence: 2M 10:5 ወበለዓም መጽአ… "and Balaam came…". ★ First occurrence
    of Balaam overall: ለበለዓም "to Balaam" at 2M 10:4 (settled, batch 88).
- **1.10 ወኖኅ** — 1 tok — **"and Noah"** — HIGH
  - Composition: ወ + ኖኅ. Dillmann n10664 ኖኅ n. pr. "Noah. || noḫ n. pr.
    (personal name)". No literal meaning.
  - Occurrence: 1M 10:1 patriarch list (…እምአዳም ወአቤል ወሴት ወኖኅ ወሴም…).
    ★ **This remaining form is Noah's first occurrence** (settled ኖኅ first
    at 1M 28:10; ኖኅኒ 1M 14:4, glossed "Noah." without the -ኒ).
- **1.11 ወአሮንሃ** — 1 tok — **"and Aaron"** — HIGH
  - Composition: ወ + አሮን + -ሃ (accusative). Dillmann n10733 አሮን n. pr.
    "Aaron, Harun. || ʾaron n. pr. (personal name)". No literal meaning.
  - Occurrence: 1M 29:3 ፈነወ ሎሙ ረድኤቶሙ ሙሴሃ ወአሮንሃ "he sent them their
    help, Moses and Aaron" (both names carry -ሃ). ★ First occurrence of
    Aaron overall: ወአሮን at 1M 10:1 — currently mis-glossed "and amen",
    corrected in §2.3.
- **1.12 ወአዳምኒ** — 1 tok — **"and Adam also"** — HIGH
  - Composition: ወ + አዳም + -ኒ ("also"; cf. settled ወዳዊትኒ "and David
    also"). Dillmann n5879 አዳም "n. pers. hominis protoplasti (אָדָם),
    Adam" — descriptor, not a literal meaning; no parenthetical.
    (Homograph n5886 አዳም adj. "jucundus, amoenus" excluded by context.)
  - Occurrence: 3M 2:12 ወአዳምኒ ምስለ ደቂቁ… "and Adam also with his
    children…". ★ First occurrence of Adam overall: ወአዳም "and Adam" at
    1M 6:5 (settled, batch 88).
- **1.13 ወዮፍታሔሃ** — 1 tok — **"and Yoftāhe Nǝguśe"** — MEDIUM
  - Composition: ወ + ዮፍታሔ + -ሃ on settled ዮፍታሔ "Yoftāhe Nǝguśe"
    (proper_name=1). No Dillmann entry for ዮፍታሔ; the settled gloss is the
    authority. Suffix-bearing composition caps at MEDIUM by cascade
    practice, though the occurrence is unambiguous: 3M 8:7, a remembrance
    list where every name carries -ሃ (አስቴርሃ ወመርደክዮስሃ ውዮዲትሃ
    ወጌዴዎንሃ ወባርቅሃ ወዲቦራሃ ወሶምሶንሃ ወዮፍታሔሃ). No literal meaning
    stated; no parenthetical.
  - ★ First occurrence: ዮፍታሔ at 1M 28:28 (settled).
- **1.14 ወኖኅሰ** *(scan miss)* — 1 tok — **"and as for Noah"** — HIGH
  - ወ + ኖኅ + -ሰ (topic; cf. settled ዳዊትሰ "as for David"). Occurrence
    1M 14:4 ወኖኅሰ ተካየደ ስለ እግዚአብሔር ኪዳነ… "and as for Noah, he made a
    covenant with God…".
- **1.15 ወአዳምሰ** *(scan miss)* — 1 tok — **"and as for Adam"** — HIGH
  - ወ + አዳም + -ሰ. Occurrence 3M 4:34 ወአዳምሰ ኢረሥዓ ሐለዮ አምላኩ…
    "and as for Adam, he did not forget his God…".

### 1.16 proper_name flag audit

- The 8 batch-88-settled Bucket-A forms: only በለዓም carries proper_name=1.
  **7 need flagging in this pass:** ለበለዓም, እምአዳም, ወለአሮን, ወመርደክዮስኒ,
  ወአዳም, ወኢያቡሴዎን, ወፈንቶስ. (The flag is under-applied layer-wide — 32
  rows flagged, several of them non-names, e.g. ሞዓ "he conquered", አሊ
  "woe" — so this pass should flag its own rows without claiming a
  layer-wide cleanup.)
- Entry-number fixes riding along: ወለአሮን entry_n 5477 (አሜን, the "amen"
  host) → 10733; ለበለዓም entry_n NULL → 11366; ወኢያቡሴዎን entry_n NULL →
  11922 (ኢያቡሴዎን "ʾiyābusewon n. pr. (ethnic group) Jebusite").
- All 13 (+2) new name rows settle with proper_name=1. ሕዝቅያስ (§2.1) and
  ወአሮን (§2.3) corrections likewise.
- Optional, Kit's call: ወፈንቶስ/ወፊንቶስ gloss "and Phinehas (personal
  name)" — the parenthetical is a category tag, not a meaning; under the
  new rule's spirit it could strip to "and Phinehas". Not assumed.
- Settled name dresses still carrying Latin dump glosses (Jacob family
  4 forms/17 tok, David family ዳዊት+ለዳዊት 15 tok) are a rendering
  follow-on, not folded into the core pass (§3).

---

## 2. Correction queue

### 2.0 The "~14" set cannot be recovered exactly — re-derivation finds 39

Plainly: **no record names the ~14.** The batch-87 worker's handoff and the
GLOSS_LAYER batch-87 section flag the class with three examples
(ወኢሰገዱ "and fire", ዘሰአልከ "hard, harsh", ይኰንኑ "place of judgment, the
court") and no list. The exact set the worker had in mind is unrecoverable.

Re-derivation method: of batch 87's 213 rendered items (`batch87_apply_plan
.json`, `rendered=true`), each candidate dump was matched to its Dillmann
entry (210/213 matched by gloss-head; 3 unmatched are benign). 49 renders
derive from an entry whose headword is unrelated to the form (the form
stands only inside a quotation in that entry — the bystander pattern).
Reading each against its verse: **10 are correct senses anyway** (በእንተአሆሙ,
በእንቲዓሁ, ኑፃዕ, አትሕቶ, ወምስኪናንኒ, ወነዳያነ, ወኢያሤኒ, ወያነክር, ዘሐፂን,
ዘዕፁብ — leave untouched) and **39 are wrong glosses**, listed in §2.1.
The worker's "~14" was an undercount of the class as re-derived; all 39
below were occurrence-checked individually. Limits: renders whose dump
headword *is* related to the form were not re-read (a wrong-sense render
could hide there); batch 88's 137 renders had 17 render-level corrections
at apply and were not re-audited here.

Each item: current gloss → proposed, grade, why the current gloss is a
bystander artifact, evidence. All are 1-token forms.

### 2.1 Batch-87 bystander-dump renders — 39 forms

- ለአግብርት "to grace, to favour" → **"to the servants"** — HIGH. Dump is
  n9592 ጸጋ "gratia, favor"; form is ለ+አግብርት, Dillmann n8428 ገብር
  "Pl. አግብርት፡ servus"; settled ለአግብርቲከ "to your servants". 1M 5:14
  "he frees the servants into life from the servitude of sin".
- ሐዳስ "a handful (of money), a fee" → **"new"** — HIGH. Dump n1034 ሐፍሥ
  "manipulus…"; n954 ሐዲስ "fem. ሐዳስ፡ … novus, recens". 1M 8:23 በዓለም
  ሐዳስ "in a new world", parallel to በሐዲስ ዓለም in the same verse.
- ሕዝቅያስ "kingdom, realm" → **"Hezekiah"** (proper_name=1) — HIGH. Dump
  n5194 መንግሥት "regnum"; n10233 ሕዝቅያ "Hizkia". 1M 21:4 ተወከለ ሕዝቅያስ
  በእግዚአብሔር "Hezekiah trusted in God" (21:5 names his son Manasseh).
- ረዓይት "observers, witnesses" → **"giants"** — HIGH. Dump n2247 ረኣዪ
  "spectator"; n2324 ረዐይት "(Plur. a Sing. ረዓዪ፡) gigantes"; settled
  ረዓይታዊ "the Giant". 1M 18:2 ደቂቀ ረዓይት እኩያን ወእቡያን "children of
  giants, wicked and proud" — stature context, not observers.
- ራዕዮሙ "soot, blackness" → **"their appearance"** — HIGH. Form stands in
  a quotation inside n556 ሕመት "fuligo"; n2245 ራእይ "adspectus, conspectus
  … species, forma" + -ሆሙ. 1M 25:15 "the beauty of their appearance is
  passing".
- ርስአን "to complete, to finish" → **"their old age"** — HIGH. Dump n6764
  ወድአ "perficere, finire"; n2097 ርሥኣን "senectus, senilis aetas". 1M 11:1
  እስከ አመ ርስአን "until the time of their old age" (cf. 11:4 ርስአታ "her
  old age" against ንዕሳ "her youth").
- በመዓልት "by turns, alternately" → **"by day"** — HIGH. Dump n3913
  ተባረየ "vices alternare"; n1497 መዓልት "dies". 1M 27:8 ወይኰንንዋ በመዓልት
  ወበሌሊት "and govern it by day and by night".
- ንርአይ "to be peeled away, to fall off (scales)" → **"we see"** — HIGH.
  Dump n1944 ተሥዕዐ "desquamari"; n2239 ርእየ "Subj. ይርአይ፡ … videre".
  1M 2:20 ኢንፈቅድ ንርአይ ገጾ "we do not want to see his face".
- አውፅሶ "to clothe, to provide clothing" → **"he brought him out"** — HIGH.
  Dump n7023 ዐረዘ "vestire aliquem"; n6871 አውፅአ "educere … ejicere,
  expellere". 1M 27:20 "when God brought him (Adam) out into this land",
  after 27:19 "he expelled him from the garden". (-ሶ for expected -ኦ.)
- ካልዓኒክሙ "seducers, impostors" → **"your others"** — HIGH ("your
  companions" nuance MEDIUM). Dump n2500 መስሕት "impostor, seductor";
  n6017 ካልእ "Pl. ካልኣን፡ … alius". 2M 18:2 "you hardened the heart of
  your others" by denying the resurrection.
- ወለዘአልቦ "and to that which is of no use" → **"and he who has no one"**
  — MEDIUM (ለ function; lexeme certain). Dump n3972 በቍዕ "usus, utilitas"
  imports a word absent from the form; n5378 አል "አልቦ … non habere";
  settled ዘአልቦ "that has no". 1M 5:34 ወለዘአልቦ ዘይኴንኖ ውእቱሰ ይኴንን
  ኵሎ "he who has no one to judge him, he judges all" (parallel 5:35).
- ወበዕፁ "and with severity" → **"and in its tree"** — HIGH. Dump via
  ወበዕፁብ/n8697 ግዱድ; n7419 ዕፅ "arbor" + -ሁ. 2M 16:7 plant-parts series:
  "in its seed… in its fruit, and in its tree, in its leaf".
- ወተዓየነ "and they became hard" → **"and he encamped"** — HIGH. Dump
  n9393 አጽንዐ "indurare"; n7300 ተዐየነ "tentoria ponere, castra locare".
  1M 15:2 ወተዓየነ በማዕይተ ዮርዳኖስ "and he encamped at the ford of the
  Jordan" (singular; subject King Akrandis, 15:1).
- ወትሑር "and each one, single ones" → **"and you walk/go"** — HIGH. Dump
  n4142 ቢጽ "singulus"; n854 ሖረ "Subj. … ይሑር፡ … ire, incedere"; settled
  ሑር "go!", ንሑር "let us go". 1M 7:2 "that you do his will and walk in
  his commandment".
- ወአምጽእዎሙ "and he brought them out" → **"and they brought them"** —
  HIGH. Dump n6871 አውፅአ "educere" (wrong verb, wrong person); n1654
  አምጽአ "afferre, adducere". 2M 6:10 "he commanded that they bring them,
  and they brought them and stood them before him".
- ወኢያድኅኑ "head, chief" → **"and they do not rescue"** — HIGH. Form in a
  quotation inside n2232 ራእስ "caput"; n8025 አድኀነ "liberare, servare,
  eripere, salvare" (exact collocation አድኅኑ ግፉዐ, Jes. 1:17). 1M 6:12
  ወኢያድኅኑ ግፉዓ ወግዩረ ወእጓለ ማውታ "and they do not rescue the oppressed,
  the wronged, and the orphan".
- ወኢያፈጥን "sudden snatching away" → **"and he will not hasten"** — HIGH
  (person as written, 3ms despite preceding 1sg — do not smooth). Dump
  n1191 ምሥጠት "raptus"; n10108 አፍጠነ "celerare, festinare, properare …
  accelerare, c. Acc.". 1M 12:25 ወኢያፈጥን አድኅኖተኪ "and he will not
  hasten your deliverance".
- ወኢይንሥኡ "decrease, diminution" → **"and they do not take (away)"** —
  HIGH. Dump n1001 ሕጸት "deminutio"; n4801 ነሥአ "auferre, e medio tollere,
  abripere". 1M 28:49 ወኢይንሥኡ ንዋዮሙ "and they do not take their goods".
- ወእቡያን "and a people, a multitude" → **"and proud ones"** — HIGH. Dump
  n911 ሕዝብ "congregatio hominum"; n7162 ዕቡይ "part. superbus, arrogans,
  insolens"; settled ዕቡያን "proud ones", ለእቡያን "to the proud".
  1M 18:2 "children of giants, evil and proud".
- ወየሐይጱ "and they snatch away, tear off" → **"and they shoot/sling
  (missiles)"** — HIGH. Dump n1186 መሠጠ "avellere, deripere"; n97 ሄጰ
  "jaculando attingere, ferire", citing the exact form የሀይጱ at Jud.
  20:16 (slinging at a hair). 2M 19:4 martial praise, no snatching.
- ወያገብዕ "voice, sound" → **"and he brings back/turns back"** — MEDIUM
  (verb secure; object ግብረ በአካይያ opaque in the expansion catalogue).
  Dump n3542 ቃል "vox"; n8456 አግብአ "redire facere, reducere"; settled
  ወያገብእ "and he brings back". 2M 8:9.
- ወይመርህዎ "and they train him, accustom him" → **"and they lead him"** —
  HIGH. Dump n810 ሐነከ "imbuere, edocere"; n1196 መርሐ "viam monstrare,
  ducere". 2M 20:8 demons mock him "and lead him" toward an unknown way.
- ወይኰንንዋ "and place of judgment, the court" → **"and they judge/govern
  it"** — HIGH. Dump is the ሙቃሥ "locus judicii" text; n6244 ኰነነ
  "judicare"; settled ወይኰንንዎ "and they judge him" (here fem. -ዋ, the
  earth). 1M 27:8 sun/moon/stars "govern it by day and by night".
- ወይፈልጡ "and they depart, vanish" → **"and they distinguish/separate"**
  — HIGH. Dump n151 ልህሰ "discedere, evanescere"; n9843 ፈለጠ "separare,
  disjungere, dirimere"; settled ኢይፈልጥ "he does not distinguish".
  3M 1:14 "and distinguish goodness and evil".
- ወደናግለ "riding she-camels" → **"and virgins"** — HIGH. Dump n2273
  አርኩባት "cameli foeminae"; n8072 ድንግል "subst., Pl. ደናግል፡ … fem.
  virgo", acc. -ለ. 3M 1:7 "beautiful women and virgins".
- ዕዕዎ "he conquered, he prevailed" → **"they provoked him to anger"** —
  HIGH. Dump n1481 ሞአ "superare, vincere"; n1517 አምዕዐ "ad iram
  concitare vel provocare, irritare" (stem split across preceding አም
  token); settled እምዕዕዎ "they provoked (him) to anger". 1M 28:29
  "and again then they provoked God by the work of their hands".
- ዘሰአልከ "hard, harsh" → **"what you asked"** — HIGH. Form stands in the
  example ዕጹበ ሰአልከ inside n7394 ዕጹብ "durus, asper"; n2858 ሰአለ
  "petere, rogare, poscere, postulare"; settled ዘሰአልዎ "that they asked
  him". 1M 5:33 "in all that you asked, while you bow before him".
- ዘአዘዝክሙኒ "that power, strength" → **"what you (pl.) commanded me"** —
  HIGH. Dump n4628 ኀይል "vis, vires, robur"; n5841 አዘዘ "imperare, jubere,
  mandare", -ኒ "me". 2M 6:15 "I will do all that you commanded me".
- ዘይረትዕ "that he appears, shows himself" → **"that which is right"** —
  HIGH. Dump n2243 አስተርአየ "apparere"; n2197 ረትዐ "rectum, directum,
  erectum esse vel fieri". 2M 4:24 "they see that what is right is far
  better than that of Maccabeus".
- ዘይነሥእዎ "that a bribe, a handful (of money)" → **"which the winds
  carry away"** — HIGH. Dump n1034 ሐፍሥ "manipulus… munuscula"; n4801
  ነሥአ "auferre", subject ነፋሳት follows. 2M 2:6 "like ash which the winds
  carry away from before the face of the earth".
- ዘይነሥኦ "that a handful, that a bribe" → **"which the wind carries
  away"** — HIGH. Same dump/entry. 2M 21:4 "like smoke which the wind
  carries away".
- ያመጽኦሙ "voice, sound" → **"he brings them"** — HIGH. Dump n3542 ቃል
  "vox"; n1654 አምጽአ "afferre, adducere"; settled አምጽኦሙ "he brought
  them". 2M 12:10 "again he brings them from where they were not".
- ይሠይሞ "a document, a deed" → **"he appoints/sets him"** — HIGH. Dump
  n6224 ክታብ "liber, libellus"; n1951 ሤመ "ponere, collocare". 1M 7:33
  antithesis: who does not do his will he deposes; who does, "he
  appoints him".
- ይሬስዮ "he makes fierce, makes wild" → **"he makes/sets him"** — HIGH.
  Dump n5524 አአርወየ "ferum reddere, efferare"; n2129 ረሰየ "constituere,
  praeponere, praeficere"; settled ወኢይሬስዮ "and he will not appoint
  him". 1M 21:15 "he makes him plunder (ሕብልያ) for his enemy".
- ይበቍሉ "they say" → **"they bring forth, produce"** — HIGH. Dump n3743
  ብህለ; n3958 በቈለ "provenire, enasci, germinare, pullulare, crescere",
  transitive "germinare vel producere aliquid". 2M 16:8 ይበቍሉ ነፍስ ወሥጋ
  "God's seed bring forth soul and flesh" (object selects transitive).
- ይኰንኑ "place of judgment, the court" → **"they judge"** — HIGH. Dump
  n6618 ሙቃሥ "locus litigationis i.e. judicii, forum"; n6244 ኰነነ
  "judicare". 2M 21:13 antithesis ከመ ይኰንኑ ወአኮ ከመ ይትኰነኑ "that they
  judge and not be judged".
- ይጼልዩ "upon, over" → **"they pray"** — HIGH. Dump n416 ላዕለ "super,
  supra"; n9177 ጸለየ "precari ad Deum, preces facere, orare", c. ኀበ.
  1M 25:14 "the prayer of the pure who pray to him at all times";
  settled ይጼሊ "he prays", ጸሎቶሙ "their prayer".
- ጽርፈተ "staggering of, giddiness of" → **"blasphemy, reviling"** — HIGH.
  Form is a list bystander in n2335 መርዘም "titubatio, vertigo"; n9708
  ፅርፈት "maledictio, blasphemia, convicium" (ጽ/ፅ fold). 1M 3:19 "we
  will not say yes to what you speak — blasphemy full of evil".
- ወኢሰገዱ "and fire" → **"and they did not bow down/worship"** — HIGH.
  Dump is the እሳት "ignis" entry text standing on the twin; n3070 ሰገደ
  "se prosternere vel procumbere coram aliquo", c. ለ; settled ወሰገዱ
  "and they worshipped". 2M 13:12 ወኢሰገዱ ለጣዖት "and they did not
  worship idols". (Entry_n 3070 already correct.)

Grades: 36 HIGH, 3 MEDIUM (ወለዘአልቦ, ወያገብዕ, ካልዓኒክሙ nuance).

### 2.2 Contamination note — the twins still carry the dumps

The settled relatives these renders derived from mostly still stand as
Latin dump glosses of the same wrong entries (24 forms / 29 tok verified:
ወአግብርት, ለሕዝቅያስ, ወለሕዝቅያስ, ረዓይ, በረዓይ, ዘረዓይ, ርስአታ, ወመዓልት,
ትርአይ, አውፅኡ, አውፅኡነ, ካልዓኒሆሙ, ለዘአልቦ (4 tok), ወበዕፁብ, ወተዓየኑ,
ትሑር, ወኢትሑር ("and not one", English but same artifact), ኢያድኅኑ,
ኢያፈጥን, ጽርፈት, ሰገዱ, ታስተፌሥሕ, ወሰአልከ, ይኰንን). Each would correct by
the same pattern (e.g. ርስአታ "her old age", ትሑር "you walk", ሰገዱ "they
worshipped"). This is a larger pre-existing dump class, not batch-87's
doing; flagged as an optional extension, not assumed into the core pass.
(ያስተፌሥሕ is still unglossed — a residue item, not a correction.)

### 2.3 The three named settled artifacts — 3 forms / 4 tokens

- ወአሮን "and amen" → **"and Aaron"** (proper_name=1, entry 5477→10733) —
  HIGH. Batch-87 one-edit assignment to ወአሜን crossed lexemes; occurrence
  1M 10:1 patriarch list …ወሙሴ ወአሮን "…and Moses and Aaron" decides.
  Dillmann n10733 አሮን "Aaron, Harun."
- ያስተፌሥሖሙ (2 tok) Latin dump of n283 ልብስ "vestimentum, vestis" →
  **"he gladdens them"** (entry 283→9876) — HIGH. The form stands inside a
  quotation in the ልብስ supplement; n9876 አስተፍሥሐ "exhilarare, laetitia
  vel gaudio afficere" (exact stem cited Sir. 40:20). 2M 13:13 "that he
  will gladden them on the last day in soul and flesh"; 3M 6:5 "he
  gladdens them exceedingly". (Secondary sense "consolari" if rendering
  prefers "comforts them" — wording choice, not a fork.)
- መሰሎሙ Latin dump of n127 ሀገር "ager cultus, terra inhabitata, regio…"
  → **"it seemed to them, they supposed"** (entry 127→1259) — HIGH. Form
  in a quotation inside ሀገር; n1259 መሰለ sense 2 "videri vel putari",
  with object suffix "it seems to someone … think, suppose"; settled
  መሰሎ "he supposed, it seemed to him". 1M 19:7 በዕበደሙ መሰሎሙ አማነ
  "in their folly it seemed true to them".

---

## 3. Proposed single consolidated pass

Core pass (one transaction, prior practice: per-row assertions, evidence
append with superseded state, gloss_brief recomputed, CSV regen):

- **Names settle:** 13 forms / 20 tok (HIGH 10, MEDIUM 3: ሬማት, ተርሴስ,
  ወዮፍታሔሃ), all proper_name=1, no parentheticals. Optional +2 scan
  misses (ወኖኅሰ, ወአዳምሰ, both HIGH) → 15 forms / 22 tok.
- **Corrections:** 39 batch-87 renders + 3 settled artifacts = 42 forms /
  43 tok (HIGH 39, MEDIUM 3), entry_n corrected per §2, proper_name set on
  ሕዝቅያስ and ወአሮን.
- **Flag/entry fixes:** proper_name=1 on the 7 unflagged batch-88 name
  forms; entry_n fixes on ወለአሮን, ለበለዓም, ወኢያቡሴዎን.
- **Projected totals (core, 13 names):** 7,163 forms / 19,930 tokens
  glossed (89.4% of tokens); book 93: 10,819 / 12,113 (89.3%).
  With the +2 scan misses: 7,165 forms / 19,932 tokens; book 93 10,820.
  Corrections and flag fixes do not move totals (rows already counted).

What genuinely needs Kit's ruling (one list, no widgets):

- MEDIUM names: ሬማት "Remath" (context-only), ተርሴስ "Tarshish" vs
  "Tarsus" (fork — the one real pick), ወዮፍታሔሃ composition.
- MEDIUM corrections: ወለዘአልቦ, ወያገብዕ, ካልዓኒክሙ wording.
- Scope choices: include the 2 scan-missed names? Extend to the 24
  twin-dump rows (§2.2) and/or the Jacob/David dump-gloss dresses (§1.16)?
  Strip "(personal name)" from the Phinehas glosses?

Under standing blankets, no ruling needed: all HIGH names (transliteration
ruling 2026-12-19; parenthetical rule 2026-12-20 — none apply), all HIGH
corrections (HIGH blanket 2026-12-14; these restore the lexeme the
occurrence already decided), flag/entry fixes.

Pull-out recommendation: hold **ተርሴስ** and **ሬማት** out of any blanket
apply — ተርሴስ is a genuine Tarshish/Tarsus fork, ሬማት is context-only.
Everything else in the core pass is pre-checked and ready.
