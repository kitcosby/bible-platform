# Greek promotions + 4 Ezra — Queue 2 staging build (2026-12-22)

Status: **STAGED ONLY.** Everything below lives in the staging copy
`~/workspace/greek-promotions-work/bible_v2_greek_staging.db` (copy of the
live DB, 79 books / 38,874 vv at copy time). **No live-DB writes, no repo
changes, no production.** Six Greek books are admission-ready as staged;
4 Ezra is **partially staged** — see its section; two premise corrections
need Kit's ratification at admission.

Method: grid promotion follows the Tier 1 precedent
(`promote_tier1_book.py`: books row + verses grid in `lxx_verses` order +
`lxx_crosswalk` relation='lxx_only', basis `tier1-promotion-2026-12-22`).
English ingest follows `ingest_tier1_english.py` (same remap format,
refusals and gates) via a JSON-source variant (`ingest_json.py` in the
workdir) because the English sources are extractor JSONs, not the KJVA
module directly. Verse remaps are hand-adjudicated: computation (DP
alignment over gloss overlap, `build_remap.py`) proposed, and **every
divergent chapter was then read Greek-vs-English by content** under the
span-begin rule (an English verse spanning two grid verses is assigned to
the grid verse where its span begins; the other grid verse is GAP; an
English verse that is the second half of a split Greek verse is left
unassigned — never duplicated, never forced). Final remaps:
`remap_{2macc,3macc,4macc,1esdras,ps151,manasseh}_final.tsv` in the
workdir, each with its adjudication header.

Gates, every book: grid rows == crosswalk links == witness rows;
books/verses counts of all other books unchanged; `kjv_words` scoped FK
count unchanged; `lxx_alignment` FK = 0; quick_check ok. **Final full-DB
`foreign_key_check` on the staging DB: exactly 176,042 violations, all in
`kjv_words` (the known strongs baseline) — no new violations anywhere.
quick_check ok.** Staging totals after the build: **86 books / 40,822
verses** (79 live + 6 promoted + 4 Ezra partial; verses 38,874 + 1,719 +
229).

English sources verified: KJVA = the CrossWire SWORD KJVA module already
in project sources (KJV 1769 Apocrypha; zero Strong's-carrying tokens in
any extraction, as the tier-1 precedent requires). Brenton = eBible
`eng-Brenton` USFX, metadata-verified as Sir Lancelot C. L. Brenton's
English Septuagint (completed 1851, public domain). Box = see 4 Ezra.

---

## 75 — 2 Maccabees (KJVA)

- Source: Greek already in the live `lxx_verses` witness (osis `2Mac`);
  counts re-verified against the audit: **555 vv**, 15 chapters.
- Grid: 555 verses; **Greek words 11,917**, all placed via crosswalk.
- English: KJVA `2Macc`, 555 vv — per-chapter counts identical to the
  Greek in all 15 chapters; identity remap (DP chapter means 0.37–0.46;
  two short verses score ~0 overlap by gloss sparsity — the pattern the
  Baruch precedent accepted). Divergences: **none**.
- Staged: kjv_words **16,333**; lxx_alignment (gloss-bridge) **6,128**.
- Spot-read 1:1: Greek τοῖς ἀδελφοῖς τοῖς κατ᾿ Αἴγυπτον Ιουδαίοις χαίρειν…
  ↔ "The brethren the Jews that be at Jerusalem and in the land of Judea
  wish unto the brethren the Jews that are throughout Egypt health and
  peace" ✓.

## 76 — 3 Maccabees (Brenton)

- Greek in witness (osis `3Mac`): **228 vv**, 7 chapters. Greek words
  **5,110**.
- English: Brenton `3MA`, 228 vv — per-chapter counts identical in all 7
  chapters; identity remap (DP means 0.33–0.42). Divergences: **none**.
- Staged: kjv_words **6,689**; alignment **2,348**.
- Spot-read 1:1 ✓ (Philopater/Arsinoe opening matches both languages).

## 77 — 4 Maccabees (Brenton)

- Greek in witness (osis `4Mac`): **479 vv**, 18 chapters. Greek words
  **7,859**.
- English: Brenton `4MA`, **480 vv**. Divergences (all content-read):
  - **Chapter 7/8 boundary (cross-chapter):** Brenton ends his ch. 7
    with Rahlfs 8:1 (his 7:24) and 8:2a (his 7:25); his ch. 8 opens at
    8:2b. Remap maps grid 8:1→Brenton 7:24 and 8:2→7:25; Brenton 8:1 is
    unassigned (second half of grid 8:2's span); grid 8:3–8:28 map to
    Brenton 8:2–8:27 (−1 shift); **grid 8:29 GAP** (Brenton 8:27 spans
    grid 8:28+8:29).
  - **Ch. 12:** Brenton splits Greek 14 into his 14+15 → grid 14 assigned
    to Brenton 14, Brenton 15 unassigned, +1 shift thereafter.
  - All other chapters identity **by verse number**, including the
    numbering gaps both witnesses share (no 10:4 in either; 11:7–8 absent
    from both — the grid's ch. 10 runs 1–3, 5–21 and ch. 11 runs 1–6,
    9–27, and Brenton's verse sets are identical).
  - Totals reconcile: 478 assigned + 1 GAP = 479 grid; 478 used + 2
    unassigned = 480 English.
- Staged: kjv_words **10,201**; alignment **4,092**.
- Spot-read 8:1: Greek διὰ τοῦτό γέ τοι καὶ μειρακίσκοι… ↔ Brenton 7:24
  "Whence it is that even boys imbued with the philosophy of religious
  reasoning have conquered still more bitter tortures" ✓ (cross-chapter
  mapping verified end-to-end).

## 78 — 1 Esdras (KJVA)

- Greek in witness (osis `1Esdr`): **434 vv**, 9 chapters. Greek words
  **8,994**.
- English: KJVA `1Esd`, **448 vv**. Chapters 3, 4, 7, 9 identity (DP
  means 0.40/0.48/0.51/0.48). Chapters 1, 2, 5, 6, 8 diverge and were
  **fully adjudicated by direct content reading**; the DP draft was
  corrected at 1:10–11, 1:16–18, 1:49–52, 2:1–26 (systematic
  second-half choices in the Cyrus edict), 5:41, 5:53, 5:70–71, 8:43,
  8:49–50, 8:56, 8:62–63, 8:90. Pattern throughout: KJVA splits single
  Greek verses (second halves unassigned) and occasionally folds two
  Greek verses into one (second grid verse GAP).
  - Ch. 1 (55 vs 58): GAP 11; KJVA 14, 16, 18, 52 unassigned; +2 shift
    vv. 17–49, +3 from v. 50. (Noted in passing: at Greek 1:32 the Greek
    names Ιεχονιαν where KJVA reads "Joachaz" — same verse, a name-reading
    difference in the traditions, mapping unaffected.)
  - Ch. 2 (26 vs 30): GAPs 10, 22, 26; KJVA 2, 4, 7, 12, 15, 21, 23
    unassigned.
  - Ch. 5 (71 vs 73): GAP 71 (KJVA 73 spans Greek 70+71); KJVA 42, 55,
    60 unassigned.
  - Ch. 6 (33 vs 34): KJVA 9 (= Greek 8b) unassigned; +1 from Greek 9.
  - Ch. 8 (92 vs 96): GAP 50 (KJVA 50 spans Greek 49+50); KJVA 44, 57,
    64, 66, 94 unassigned.
  - Totals reconcile per chapter and overall: 428 assigned + 6 GAP =
    434 grid; 428 used + 20 unassigned = 448 English.
- Staged: kjv_words **11,367**; alignment **5,106**.
- Spot-read 1:1 ✓ (Josias's passover, both languages).

## 85 — Psalm 151 (Brenton)

- Extraction from the witness: Ps ch. 151 → grid chapter 151, **7 vv**.
  Greek words **116**.
- English: Brenton `PSA` ch. 151, 7 vv, identity (DP mean 0.43).
  Brenton's superscription sits inside his v. 1, and the Greek Ps 151:1
  includes the superscription words — so they belong to kjv_words v. 1;
  verified in the spot-read.
- Staged: kjv_words **128**; alignment **53**. Divergences: **none**.
- Spot-read 151:1 ✓ (superscription + "I was small among my brethren…"
  in both).

## 86 — Prayer of Manasseh (KJVA)

- Extraction from the witness: Ode 12 → grid chapter 1, **16 grid
  verses (0–15)**; verse 0 is the title (προσευχὴ Μανασση), precedented
  by book 73's grid verse 0. Greek words **292**.
- English problem, solved by hand: the KJVA module stores Manasseh as
  **one undivided record** (no verse milestones). It was hand-segmented
  into the standard 15 KJV verses by unique in-order anchor phrases;
  **408/408 words accounted for** (`kjva_PrMan_seg.json`).
- Remap (hand-adjudicated by content): grid 0 GAP (title); grid 1–7 →
  KJV 1–7; **KJV 8 unassigned** — the "according to thy great goodness
  hast promised repentance…" sentence is a KJV-tradition plus **absent
  from Rahlfs Ode 12** (read and confirmed against Greek vv. 6–13);
  grid 8→KJV 9, 9→10, 10→11, 11→12; grid 12→KJV 13 (KJV 13 = Greek 12 +
  13a, the Baruch fold pattern); grid 13→KJV 14 (KJV 14 = Greek 13b +
  14); grid 14 GAP; grid 15→KJV 15.
- Staged: kjv_words **373** (14 of 16 grid verses carry English);
  alignment **147**.
- Spot-read 1:1 ✓ (κύριε παντοκράτωρ… ↔ "O Lord Almighty God of our
  fathers Abraham Isaac and Jacob…").

## 79 — 4 Ezra — PARTIALLY STAGED (two premise corrections)

**Premise correction 1 — Box does not cover the frame in APOT II.**
The in-hand extract (`sources/4ezra/4ezra_apot1913_box.txt`, IA
`cuaapocryphaandp00char`) contains Box's translation for **chs. 3–14
only**: the running heads end at "14. 43-50", the file ends with 14:49–50
and its notes, and the full APOT II djvu text confirms the volume prints
**no translation of chs. 1–2 or 15–16** (they are treated in Box's
introduction only). `PROVENANCE.md`'s claim of complete 5+4+6 coverage
is therefore wrong for the translation layer. Staging proceeded on the
adopted plan: frame from KJVA 2Esd. **Kit's ratification of this
correction is needed at admission** (alternatives: Box's standalone
*Apocalypse of Ezra*, 1917, covers the core only; a frame source would
still be needed).

**Premise correction 2 — the core is not segmentable from this OCR at
verse grade.** Three parser generations were built and run
(`box_parse.py`, `box_parse2.py`, `box_parse3.py` in the workdir):
block-classification + global sequential anchors; garble-tolerant
anchors; page-bounded anchors. All stall at ch. 4 (10/52). Worse, the
ch. 3 "36/36" segmentation is **contaminated**: vv. 1–2's extracted text
is the exegetical *notes* on those verses, the anchors having landed in
note blocks (the layout interleaves translation, apparatus and notes,
and verse numerals occur passim in the notes as references). Verse
numerals are also lost or garbled inside the translation itself — on
the "IV EZRA 4. 8-22" page, 4:9 and 4:11 have no recoverable numeral
and 4:16's numeral is absent (its text runs on from v. 15). No Box verse
is staged; staging a contaminated core would be worse than none.

**What is staged:** book 79 "4 Ezra" (name_he 'IV Ezra' — the APOT
running-head form; naming is Kit's call at admission), grid + kjv_words
for the **frame chapters 1, 2, 15, 16 from KJVA 2Esd: 229 vv, 5,184
words** (per-chapter 40/48/63/78, extraction verified). No Greek, no
alignment (correctly — the book has no Greek witness). Spot-read 1:1 ✓
("The second book of the prophet Esdras the son of Saraias…").

**Not staged:** core chs. 3–14 (726 vv in Box/Bensly versification:
36/52/56/59/140/63/55/60/46/51/58/50; whole book would be 955 vv).
Unblocking paths, in order of promise: (a) a cleaner OCR of Box —
e.g. the 1917 standalone *Apocalypse of Ezra* or a fresh IA OCR of
APOT II; (b) page-by-page hand segmentation against the running-head
verse ranges (~80 pages — a hand pass, not a script pass); (c) Kit
re-ruling the core's English source. KJVA's core (874 vv) differs from
Box's versification materially (ch. 7: 70 vs 140 — KJVA lacks the
7:36–105 fragment; 9: 47 vs 55; 10: 59 vs 60; 14: 48 vs 50) and is
**not** a silent substitute.

---

## Combined admission table (as staged)

| Slot | Book | English | Grid vv | Greek words | kjv_words | Alignment | Divergences | Status |
|---|---|---|---|---|---|---|---|---|
| 75 | 2 Maccabees | KJVA | 555 | 11,917 | 16,333 | 6,128 | none | admission-ready |
| 76 | 3 Maccabees | Brenton | 228 | 5,110 | 6,689 | 2,348 | none | admission-ready |
| 77 | 4 Maccabees | Brenton | 479 | 7,859 | 10,201 | 4,092 | 1 GAP, 2 unassigned (ch. 7/8 boundary, ch. 12 split) | admission-ready |
| 78 | 1 Esdras | KJVA | 434 | 8,994 | 11,367 | 5,106 | 6 GAP, 20 unassigned (chs. 1, 2, 5, 6, 8, content-adjudicated) | admission-ready |
| 85 | Psalm 151 | Brenton | 7 | 116 | 128 | 53 | none | admission-ready |
| 86 | Prayer of Manasseh | KJVA (hand-segmented) | 16 | 292 | 373 | 147 | title GAP + 1 GAP; KJV 8 unassigned (Greek-absent plus) | admission-ready |
| 79 | 4 Ezra | KJVA frame only | 229 of 955 | — | 5,184 | — | Box core not staged (premise corrections 1–2) | **partial — Kit's call** |

Greek-book totals staged: 1,719 grid verses, 34,288 Greek words placed,
45,091 kjv_words, 17,874 gloss-bridge alignment rows. 4 Ezra frame: 229
verses, 5,184 kjv_words.

**Admission will need, beyond Kit's go:** the live-DB apply of the six
promotions + ingests (scripts and remaps are in
`~/workspace/greek-promotions-work/` and are re-runnable against the live
DB), the 4 Ezra decisions above (frame-source ratification; core path
(a)/(b)/(c); the 'IV Ezra' name_he), and correction of
`sources/4ezra/PROVENANCE.md`'s coverage claim.

## Tokenizer defect audit — 2026-12-22 — CLEAN

Audited for the literal-'t' strip-set defect confirmed in the
Apocalypse of Peter staging build (see
`TOKENIZER_DEFECT_AUDIT_2026-12-22.md`). This build was **not**
affected:

- All three `STRIP_CHARS` definitions feeding the build —
  `ingest_json.py`, `kjva_extract.py`, `brenton_extract.py` — were
  evaluated programmatically: each contains a real TAB character,
  **no letter 't', no backslash** (the correct single-backslash
  escape). Book 79's frame tokens come from `kjva_2Esd.json`
  (produced by `kjva_extract.py`, same clean set) via
  `build_4ezra_frame.py`, which inserts pre-tokenized words.
- Defect-signature scan of the staging DB's English tokens, per
  book: 'the' counts 1206 / 453 / 680 / 1121 / 358 / 5 / 24 for
  books 75 / 76 / 77 / 78 / 79 / 85 / 86, with 'that', 'they',
  'them', 'to', 'it', 'not', 'but' all present at natural rates.
  The defective set zeroes every one of those words.
- Edge census: thousands of tokens per book still begin or end
  with 't' (book 75: 3,351 leading-t, 1,625 trailing-t; book 78:
  2,425 / 778) — impossible had the defective set run. The only
  signature-panel hits are genuine archaic words ('nigh' ×2 in
  book 76; 'nigh' ×3 and 'hen' ×1 in book 79) with all positive
  controls intact.

Verdict: **CLEAN** — no rebuild required.
