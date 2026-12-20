# NAME RESIDUE SCAN — 2026-12-20

READ-ONLY scan (no DB writes; DB opened read-only). Question from Kit: is there
significant residue of proper names in the unglossed Meqabyan gloss layer?

Script: `name_residue_scan.py` (this folder); raw output: `name_scan_results.json`.

## Census basis

- Live unglossed layer at scan time: **3,174 forms / 4,121 tokens** (6,102 forms
  glossed). Batch 87's apply was running concurrently; its 661 dossier-settled
  singleton forms (BATCH87_DOSSIER §3 HIGH + §4 MEDIUM) were treated as settled,
  per the tasking.
- **Effective residue scanned: 2,513 forms / 3,460 tokens** (1,879 tokens in
  book 93, verse_ids 34110–34871).
- Settled proper-name base for context signals: only 26 glossed rows carry
  `proper_name=1` (59 tokens) — and the flag is under-applied in the layer
  itself (e.g. ዳዊት "David", 10 tok, is glossed with Latin dump text at
  `proper_name=0`; ከለዳውያን "the Chaldeans" likewise `proper_name=0`). Context
  signals below are therefore a floor, not a ceiling.

## Method (three signals, strongest wins)

1. **Dillmann host entry is a name entry** — form, recorded `target`, or a
   proclitic/suffix-stripped stem matched against `dillmann_entries.csv`
   headwords and variant forms; entry counts as a name entry iff `pos = 'n. pr.'`
   or the gloss carries a strong name pattern ("nomen proprium", "nom. pr.",
   "nomen viri/urbis/loci/…").
   - *Guard:* the TraCES tail-note "X **part of n. pr.**" on common-noun entries
     (ገብር "servant", ሕዝብ "people", አምላክ "God", ባሕር "sea", ጸጋ "grace", ፀር "enemy",
     ተሰምየ) means the noun is used as a name *element* — it does **not** make the
     entry a name, and was excluded. An early pass that matched it produced
     ~14 false positives (ገብርከ, ሕዝብከ, አምላክክሙ, …), all removed.
   - *Homograph rule:* if the same headword also heads a common entry
     (subst./adj./verb), the name reading is a fork → bucket B, not A.
2. **Name-slot context** in `meqabyan_words`: preceded by ወልደ / ሀገረ / ምድረ,
   followed by ወልደ ("X ወልደ …" = X the father), or sitting in a list verse
   (≥3 settled proper-name surfaces) within ±3 of a name. Bare adjacency to a
   single name was **not** counted — in name-bearing verses it flags ordinary
   vocabulary (ሖሩ "they went", ወይበልዑ "they devour") and was dropped.
3. **Dossier flags**: batch-87 R6 "name" sub-class, the route=`name` name-hunt
   rows still unglossed, and RR2 §1's ሬማት identification.

## Result — 33 forms / 55 tokens (23 in book 93)

### Bucket A — identified name, transliteration candidate: 21 forms / 38 tokens (16 b93)
**Settle-ready at HIGH by transliteration under Kit's 2026-12-19 name ruling.**

| form | tok | b93 | candidate | basis |
|---|---|---|---|---|
| ወለያዕቆብ | 4 | 3 | Jacob | ወ+ለ + ያዕቆብ, Dillmann n11086 n. pr. "Jacobus" |
| ለበለዓም | 3 | 0 | Balaam | ለ + በለዓም, n11366 n. pr. "balaʿām, personal name" |
| ሬማት | 3 | 0 | Remath | RR2 §1: Moabite place (ሀገሩ ሬማት ዘሞዓብ; ምድረ ሬማት); context-identified, no Dillmann entry |
| ባላቅ | 3 | 0 | Balak | all 3 occ. "ባላቅ ወልደ ሶፎር" — Balak son of Zippor, Balaam pericope (2M 10) |
| እምአዳም | 3 | 2 | Adam | እም + settled አዳም "Adam" |
| በለዓም | 2 | 0 | Balaam | n11366 n. pr. |
| ወለአሮን | 2 | 0 | Aaron | ወ+ለ + አሮን, n10733 n. pr. |
| ወመርደክዮስኒ | 2 | 2 | Mordecai | ወ + መርደክዮስ (passage spelling of settled መርዶክዮስ) + enclitic -ኒ |
| ወአዳም | 2 | 1 | Adam | ወ + settled አዳም |
| ወኢያቡሴዎን | 2 | 1 | the Jebusites | ወ + n11922 n. pr. (ethnic group) "Jebusite" |
| ወፈንቶስ | 2 | 2 | Fentos (translit.) | saint-name triad አብያ ወሲላ ወፈንቶስ beside settled ወሲላ "Sila", both occ. |
| ብንያም | 1 | 1 | Benjamin | "እምሕዝበ ብንያም ዘስሙ መቃብዮስ" — tribe of Benjamin (1M 2:11) |
| ተርሴስ | 1 | 0 | Tarsus | n10591 n. pr. |
| ወለኤልያስ | 1 | 0 | Elias | ወ+ለ + ኤልያስ, n10694 n. pr. |
| ወለከለዳውያን | 1 | 1 | the Chaldeans | ወ+ለ + settled ከለዳውያን "the Chaldeans" |
| ወለዳዊት | 1 | 1 | David | ወ+ለ + ዳዊት, n8121 n. pr. |
| ወበለዓም | 1 | 0 | Balaam | ወ + በለዓም, n11366 |
| ወኖኅ | 1 | 1 | Noah | ወ + ኖኅ, n10664 n. pr. |
| ወአሮንሃ | 1 | 1 | Aaron | ወ + አሮን + -ሃ, n10733 |
| ወአዳምኒ | 1 | 0 | Adam | ወ + አዳም + -ኒ |
| ወዮፍታሔሃ | 1 | 0 | Yoftāhe Nǝguśe | ወ + settled ዮፍታሔ + -ሃ |

Almost all are proclitic/suffix dresses of already-known names (Adam ×3 forms,
Balaam ×3, Aaron ×2) — the name *inventory* behind bucket A is only ~14 distinct
names: Jacob, Balaam, Balak, Remath, Adam, Aaron, Mordecai, the Jebusites,
Fentos, Benjamin, Tarsus, Elias, the Chaldeans, David, Noah, Yoftāhe.

### Bucket B — probable name, candidate uncertain: 8 forms / 11 tokens (4 b93)
- **ተዓነዩ** (2 tok, 0 b93) — route=`name`, name-hunt cues: list (2M 1:2), place
  (2M 10:5); it stands in the Balaam pericope ("ኀበ ተዓነዩ ደቂቀ እስራኤል"). No
  authority ID, no Dillmann entry.
- **ረዓድ family** — ወረዓድ (2), ወበረዓድ (2, 1 b93), በረዓድ (1): Dillmann n11351
  ረዓድ is n. pr. ("raʿād, part of a personal name, e.g. ሸዋ ረዓድ") but the common
  entry n2329 ረዓድ "trembling" (subst.) competes for the same headword — a
  homograph fork; occurrences need reading before either reading settles.
- **መንበርከ** (1, 1 b93) — መንበር heads both n4931 subst. "throne, seat" and
  n11826 n. pr. "Manbar, place name (for Mamre)"; the form's own occurrence
  ("ዲበ ኵሉ መንበርከ", 1M 36) reads as the common noun with -ከ. Listed for
  completeness; the name reading is the unlikely branch.
- **ባላት** (1) — batch-87 R6 name; route=`name`, genealogy cue (2M 10:3);
  followed by ወልደ once. No authority ID.
- **ወናጠፍዓ** (1, 1 b93), **ወናጠፍዕ** (1, 1 b93) — batch-87 R6 name; route=`name`,
  name-hunt cues list/title (1M 2:14 / 1M 2:4). No authority ID. (Caution from
  the layer's own history: two earlier name-route attributions in this same
  1M 2 list area were Kit-corrected to common words — ወለቅብዓ "for the anointing",
  ዘሠምረት "that (my soul) approved" — so these two want occurrence reading, not
  a blanket transliteration.)

### Bucket C — name-context only: 4 forms / 6 tokens (3 b93)
Context flags with no lexical or dossier support; on their face most look like
ordinary words caught in name-bearing verses, and none should settle on this
evidence alone:
- ሞትነ (3 tok, 1 b93) — in a name-list verse once; reads as "our death".
- ረከበት (1, 1 b93) — followed by ወልደ once.
- ወአእንተ (1) — in a name-list verse once.
- ወዓደዉ (1, 1 b93) — preceded by ሀገረ once ("town of …" slot).

## Verdict

**No — the proper-name residue is not significant.** 33 forms / 55 tokens is
**1.0% of the 3,174-form live residue** (1.3% of the 2,513-form post-batch-87
residue; 1.6% of its tokens). Even if the context base's under-flagging means
the true figure is double this scan's, names would still be under ~3% of the
residue. The remaining unglossed layer is overwhelmingly common vocabulary —
inflected verbs, suffixed nouns, and unresolved stems — not names.

The one actionable slice: **bucket A's 21 forms / 38 tokens are identified
names and are settle-ready at HIGH by transliteration** under Kit's standing
name ruling (transliteration suffices where no translation is available) —
a single small name pass would clear them. Bucket B (8 forms) needs occurrence
reading first (two of its items, መንበርከ and the ረዓድ family, may well resolve
as common words); bucket C (4 forms) is context noise on current evidence.

Book-93 split: 23 of the 55 name-residue tokens (42%) sit in book 93, against
54% for the residue as a whole — the name residue actually leans *away* from
book 93; its densest cluster (Balaam, Balak, Remath, ተዓነዩ) is the Moab
narrative in book 94.
