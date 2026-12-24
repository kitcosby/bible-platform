# Corpus expansion queue 2 — source audit — 2026-12-22

Kit's order (Bible project chat, 2026-12-22 ~20:35 PT): "Perfect let's
bring them in." This is the source audit and queue build for the
remainder Kit named. **Research and queue preparation only** — nothing
was parsed, admitted, or written to any database; every corpus figure
below was read, not changed. Edition rulings are Kit's; this document
puts each book's options in front of him with the evidence, in the
same shape as the Enoch/Jubilees queue.

The set as named to Kit (14 books):

- **A. Ethiopic remainder:** 4 Baruch (first — Kit's named order),
  Ascension of Isaiah, Apocalypse of Peter, Sinodos, Mäṣḥafä Kidan,
  Ethiopic Didascalia, Qälēmenṭos.
- **B. Greek Apocrypha remainder:** 2 Maccabees, 3 Maccabees,
  4 Maccabees, 1 Esdras, 4 Ezra (2 Esdras), Prayer of Manasseh,
  Psalm 151.

## Headline

- **8 of 14 are actionable from sources in hand** — the six Rahlfs
  promotions (2/3/4 Maccabees, 1 Esdras, Psalm 151, Prayer of
  Manasseh), 4 Ezra as an English-text ingest (Box 1913 in hand), and
  4 Baruch as a Ge'ez TEI parse (full text in hand).
- **2 are partially ready** — Ascension of Isaiah (Ge'ez Martyrdom
  in hand, Vision not; complete English in hand) and Apocalypse of
  Peter (complete English of the Ethiopic form in hand; Ge'ez text
  not in hand).
- **4 are blocked on source acquisition** — Sinodos, Mäṣḥafä Kidan,
  Ethiopic Didascalia, Qälēmenṭos: the Beta maṣāḥǝft works clone holds
  catalogue records (or, for Qälēmenṭos, incipits only) but **no
  machine-readable full text**, and no open machine-readable edition
  was located in this audit. Print editions exist; scans do not count
  (the 2026-12-22 Enoch lesson: the IA OCR layer of an Ethiopic print
  edition measured zero Ethiopic characters).

## Where the sources live (verified this audit)

- **Ge'ez:** the Beta maṣāḥǝft works clone fetched 2026-12-14 at
  `bible-project/sources/meqabyan/work/betamasaheft-works/`
  (CC BY-SA 4.0; 10,772 work files). The clone mixes **full-text
  files** (Enoch, Jubilees, Meqabyan, biblical Isaiah…) with
  **catalogue records** whose `<body>` carries relations and
  bibliography but no text. Every Ethiopic verdict below rests on
  reading the actual file bodies, not the catalogue titles.
- **Greek:** books 67–74 were promoted from the Rahlfs 1935 LXX
  witness already inside `bible_v2.db` (`lxx_books` / `lxx_verses`,
  sourced from `sources/lxx/`, the CBLC TextFabric of Rahlfs 1935 via
  Eliran Wong / CATSS). The same witness holds every remaining Greek
  book in set B except 4 Ezra — verified by direct count below.
- **English for the deuterocanon:** the CrossWire KJVA SWORD module
  (KJV 1769 with Apocrypha), in hand at `sources/kjva/` (fetched
  2026-12-09, GPL, base text PD). Its book list was verified against
  the module as converted from the module itself: 1 Esdras, 2 Esdras,
  Tobit, Judith, Additions to Esther, Wisdom, Sirach, Baruch, Prayer
  of Azariah, Susanna, Bel, Prayer of Manasseh, 1–2 Maccabees.
  **KJVA does not contain 3 Maccabees, 4 Maccabees, or Psalm 151.**

## Slots

Slots 67–100 were settled by Kit's 2026-12-04 ruling (100-book plan,
`CORPUS_EXPANSION_WORKSTREAM.md`, ledger §15). Nine of this queue's
books already own slots under that ruling; the five genuinely new
books (4 Baruch + the four church-order works) fall **beyond** the
ruled 100 and are proposed at 101–105 — admitting all five takes the
corpus to 105, which is itself Kit's call.

| Slot | Book | Basis |
|---|---|---|
| 75 | 2 Maccabees | settled 2026-12-04 ("74–77 Maccabees 1–4") |
| 76 | 3 Maccabees | settled |
| 77 | 4 Maccabees | settled |
| 78 | 1 Esdras | settled |
| 79 | 4 Ezra (2 Esdras) | settled — the appendix book, not Esdras B |
| 85 | Psalm 151 | settled (extraction) |
| 86 | Prayer of Manasseh | settled (extraction) |
| 97 | Ascension of Isaiah | Tier 4 listing order (96 = 2 Enoch, 97 Ascension, 98 Apoc. Peter, 99 Hermas, 100 Barnabas) |
| 98 | Apocalypse of Peter | Tier 4 listing order |
| **101** | **4 Baruch** | **proposed** — first of the new books, per Kit's named order |
| **102** | **Sinodos** | **proposed** |
| **103** | **Mäṣḥafä Kidan** | **proposed** |
| **104** | **Ethiopic Didascalia** | **proposed** |
| **105** | **Qälēmenṭos** | **proposed** |

Free slots 80–84, 87–90, 96, 99, 100 belong to other settled books
(Esther Additions, Susanna, Bel, Azariah, Song of the Three, Psalms
of Solomon, Odes, Thomas, Mary, 2 Enoch, Hermas, Barnabas) and are
not this queue's to propose against.

---

# A. The Ethiopic remainder

## A1. 4 Baruch — proposed slot 101 — READY (Ge'ez in hand)

- **Identity.** The Ethiopic book is titled ተረፈ ነገር ዘባሮክ, "The Rest
  of the Words of Baruch" — the Ethiopic form of 4 Baruch /
  Paralipomena of Jeremiah, standing in the Ethiopian canon beside
  Baruch, Lamentations, and the Epistle of Jeremiah (Dillmann, via
  Harris 1889). Not the Syriac 2 Baruch (already distinct in the
  plan) and not Greek-only: the Ethiopic is, in Harris's judgement,
  the most important witness to the work.
- **Ge'ez source — IN HAND, full text.** Beta maṣāḥǝft
  `LIT2167Parali.xml` ("The Rest of the Words of Baruch"). One
  edition div (`xml:id="MJer"`): digitized 1995 by Michal Jerabek,
  Prague, "Library of Ethiopic Texts"; converted to Unicode by Ran
  HaCohen — the same digitization lineage as Enoch's Dillmann ed1.
  File licence CC BY-SA 4.0. Measured from the file: **9 chapter
  divs, all populated** (≈158 / 140 / 279 / 167 / 491 / 333 / 532 /
  176 / 472 tokens; **≈2,750 tokens total**), **no `<l>` verse
  lines** — the verse grid must be derived, as Enoch's Dillmann
  grid was (queue step 2 pattern), against the standard
  chapter/verse division (Ceriani/Harris, from the Greek).
  - One discrepancy flagged for the parse job, not resolved here:
    an external collation (bookofscribes.app's 4 Baruch page, which
    prints this TEI text beside Dillmann 1866) states "the Hamburg
    text lacks chapter 3 entirely." The measured file has a
    populated ch. 3 (≈279 tokens). The likeliest reading is a
    chapter-mapping difference (Dillmann prints no chapters; the
    divisions follow the Greek), but the parse job must verify
    ch. 3 against Dillmann 1866 / Harris before the grid is trusted.
  - The file's header does **not** name the printed base edition
    (the Enoch header named Dillmann 1851; this one names only the
    digitizers). Dillmann's *Chrestomathia Aethiopica* (1866),
    pp. 1–15, is the editio princeps of the Ethiopic text (from
    three MSS) and the Jerabek/HaCohen typing of that same text is
    the known sibling of this file — but whether the TEI text *is*
    Dillmann 1866 or the EOTC church text is **not stated in the
    file** and is a verification item, not a fact of this audit.
- **Edition options.** Only one Ge'ez edition is in hand — there is
  no EOTCed second edition in this file (unlike Enoch/Jubilees), so
  there is no Dillmann-vs-church-text ruling to make. The open
  questions are the ch. 3 verification and the base-edition
  identification, both parse-job work.
- **English.** No public-domain translation made directly from the
  Ethiopic was located (the 19th-century German translations,
  Praetorius 1872 and König 1877, are German). The PD English that
  exists is **J. Rendel Harris, *The Rest of the Words of Baruch*
  (London: Clay, 1889)** — a translation of the *Greek* text,
  critically revised against the Ethiopic, which Harris treated as
  his best witness; full djvu text on Internet Archive
  (`restofwordsofbar00harruoft`). Acquirable, not yet in hand.
  - **Kit's ruling needed:** (i) ingest Harris 1889 as the English
    layer despite its Greek base (with the divergence caveat
    recorded per the Enoch pattern), or (ii) follow the Meqabyan
    precedent — admit the Ge'ez now, hold English until a
    direct-from-Ethiopic PD text exists. Recommendation (labeled
    as such): option (i) — Harris is the Charles-role source for
    this book in every scholarly tradition, and the queue's
    alignment machinery logs divergences rather than hiding them.
- **Blockers.** None for the Ge'ez parse. English per the ruling
  above.

## A2. Ascension of Isaiah — slot 97 — PARTIAL (Martyrdom in hand)

- **Ge'ez source — IN HAND IN PART.** Beta maṣāḥǝft
  `LIT1671Isaiah.xml` (ዕርገተ ኢሳይያስ, "Ascension of Isaiah"):
  digitized 1995 by Michal Jerabek, converted to Unicode by Ran
  HaCohen; the header carries Jerabek's noncommercial-use note for
  the text (the file itself is CC BY-SA 4.0). Measured: **5 section
  divs, ≈1,508 tokens, no verse lines** — and the text ends with the
  sawing-asunder narrative (Belkira, Manasseh, Samael). **This is
  the Martyrdom of Isaiah (chs. 1–5) only. The Vision (chs. 6–11)
  is not in the clone.** (The clone's other Isaiah file,
  `LIT1672Isaiah.xml`, is the biblical book: 66 chapters,
  ≈15,098 tokens.)
- **The missing half.** The complete Ethiopic text exists in print —
  Dillmann, *Ascensio Isaiae Aethiopice et Latine* (1877), and
  Charles's 1900 edition prints the Ethiopic text — but only as
  scans. Under the project's standing rule that is not a parse
  source (Ethiopic OCR measured at zero on the Enoch check).
- **English — IN HAND, complete.** Charles, *The Ascension of
  Isaiah* (1900), the whole work (Martyrdom + Vision) translated
  from the Ethiopic, downloaded 2026-12-06 to
  `sources/ascension-isaiah/` (Tier 4 dossier §2; the APOT II
  "Martyrdom of Isaiah" is *not* a substitute — it covers chs. 1–5
  material only).
- **Kit's ruling needed:** (i) admit the Martyrdom now as a Ge'ez
  book (chs. 1–5, honestly labeled a partial witness), Vision held
  by name; (ii) hold the whole book until a complete
  machine-readable Ethiopic text exists; or (iii) proceed on the
  settled Tier 4 pattern — the book enters at slot 97 on Charles's
  complete English as its text layer, with the Ge'ez Martyrdom
  attached as the original-language witness for chs. 1–5.
  No recommendation — the three options embody different corpus
  principles (witness-first vs completeness-first vs the Tier 4
  precedent), and the choice is a policy call.
- **Blockers.** Vision Ge'ez: blocked on transcription/acquisition.

## A3. Apocalypse of Peter — slot 98 — PARTIAL (English in hand, Ge'ez not)

- **Ge'ez source — NOT IN HAND.** Beta maṣāḥǝft `LIT1127Apocal.xml`
  ("Apocalypse of Peter") is a **catalogue record**: its body holds
  relations and an editions bibliography (Grébaut 1910; Marrassini
  1994) and **no text**. The complete Ethiopic Apocalypse of Peter
  is transmitted inside the **Qälēmenṭos** (Book of Clement), Book 2
  — so this book's Ge'ez fate is tied to A7 below, where the clone
  holds incipits only. Grébaut's 1910 edition of the Ethiopic text
  exists as print/scan only.
- **English — IN HAND, both forms.** M. R. James, *The Apocryphal
  New Testament* (1924), downloaded 2026-12-06 to
  `sources/apocalypse-peter/` (Tier 4 dossier §3). James prints
  **two forms, not interchangeable**: the Greek Akhmim fragment
  (incomplete) and the **complete Ethiopic form** in translation.
  Ingestion must record which form each passage comes from.
- **Kit's ruling needed:** (i) proceed on the settled Tier 4
  pattern — slot 98 as an English-text book on James 1924, the
  Ethiopic-form passages marked as such, Ge'ez held until the
  Qälēmenṭos text is acquired; or (ii) hold the book entirely until
  its Ge'ez text is in hand. (The Tier 4 acquisition already
  settled this book as ACQUIRABLE on the English; what is new in
  this audit is the confirmation that no Ge'ez parse is possible
  from the clone.)
- **Blockers.** Ge'ez: blocked with A7.

## A4. Sinodos — proposed slot 102 — BLOCKED

- **Ge'ez source — NOT IN HAND.** Beta maṣāḥǝft `LIT2317Senodo.xml`
  (ሴኖዶስ / መጽሐፈ ሴኖዶስ) is a **catalogue record**: 57 content divs
  listing the collection's constituent canons and treatises, with
  bibliography — **zero Ethiopic text**. No other file in the clone
  carries the Sinodos text (title and content searches run across
  all 10,772 work files).
- **English.** No complete English translation of the Ethiopic
  Sinodos — public-domain or otherwise — was located in this audit.
- **What is missing, exactly:** a machine-readable Ethiopic text of
  the collection (or of a defined part of it). Printed Ethiopic
  editions exist in the EOTC tradition, and partial scholarly
  editions exist in print; none is openly machine-readable. An
  acquisition pass (transcription from a printed edition, or a
  manuscript transcription via Beta maṣāḥǝft's manuscripts side)
  is required before any parse can be queued.
- **Scope note for Kit:** the Sinodos is a *collection* (apostolic
  canons, conciliar canons, and treatises — the record lists 57
  units), not a single book-shaped work. When a source exists,
  whether it enters as one book or several is a further ruling.
- **Kit's ruling needed:** none available yet — the book is blocked
  on acquisition, not on a decision. Recorded here so the queue is
  complete about its own boundary.

## A5. Mäṣḥafä Kidan (Book of the Covenant) — proposed slot 103 — BLOCKED

- **Ge'ez source — NOT IN HAND.** Beta maṣāḥǝft `LIT1938Mashaf.xml`
  (መጽሐፈ ኪዳን, "Book of the Covenant") is a **catalogue record**
  (empty body) whose relations point to its two parts:
  `LIT1716Kidanz.xml` and `LIT1717Kidanz.xml` — **both are also
  catalogue records with no text** (a third relative,
  `LIT1718Kidana.xml`, likewise). Not to be confused with
  `LIT1939Mashaf.xml`, *Mäṣḥafä kidāna mǝḥrat* ("Book of the
  Covenant of Mercy"), a different work, also record-only.
- **English.** No public-domain English translation of the Ethiopic
  Mäṣḥafä Kidan was located. (The work's first part is cognate with
  the *Testamentum Domini*, which has old translations from the
  Syriac — a different textual tradition, not this book's text.)
- **What is missing, exactly:** a machine-readable Ethiopic text of
  the two parts. As with the Sinodos: print tradition exists, open
  machine-readable text does not (in anything this audit found).
- **Kit's ruling needed:** none available yet — blocked on
  acquisition.

## A6. Ethiopic Didascalia — proposed slot 104 — BLOCKED (Ge'ez); English acquirable

- **Ge'ez source — NOT IN HAND.** Beta maṣāḥǝft `LIT1309Didesq.xml`
  (ዲድስቅልያ, *Didǝsqǝlyā*, headed "Constitutions of the Apostles" —
  the Ethiopic Didascalia *is* the Ethiopic form of the Apostolic
  Constitutions tradition, cc. 1–7 material) is a **catalogue
  record**: 43 chapter-label divs, **no text**. (The clone's
  `LIT5970CommDidascalia.xml` is a commentary record, not the text.)
- **Print/scan position.** The Ethiopic text was printed by
  Thomas Pell Platt, *The Ethiopic Didascalia* (London, 1834) —
  scan territory only, under the standing rule.
- **English — ACQUIRABLE, not in hand.** J. M. Harden, *The Ethiopic
  Didascalia* (SPCK, Translations of Christian Literature, 1920) —
  an English translation made from the Ethiopic text; US
  public domain (1920). Named here as the acquisition target; it
  has not been downloaded.
- **What is missing, exactly:** a machine-readable Ethiopic text.
  Until one exists, the only ingestible form of this book is an
  English-text book on Harden — which would break the pattern of
  this Ethiopic queue (Ge'ez-first). 
- **Kit's ruling needed:** (i) hold for a Ge'ez acquisition (the
  queue's pattern), or (ii) exceptionally admit as an English-text
  book on Harden 1920. Recommendation (labeled): (i) — the
  Didascalia's value to this corpus is its Ethiopic canonical form;
  an English-only Didascalia duplicates what the Syriac-based
  translations already give the world.

## A7. Qälēmenṭos (Book of Clement) — proposed slot 105 — BLOCKED

- **Ge'ez source — INCIPITS ONLY.** Beta maṣāḥǝft
  `LIT1957Mashaf.xml` (መጽሐፈ ቀሌምንጦስ, "Book of Clement") carries
  an edition div structured as Introduction + Books 1–3, but the
  measured Ethiopic text is **≈569 tokens** — the introduction and
  the books' **incipits**, not their text. The full Book of Clement
  is a large work; the clone does not hold it. (`new/LIT7742QalementosHours.xml`
  is a liturgical-hours excerpt, not the book.)
- **English.** No public-domain English translation of the whole
  Book of Clement was located. (Its Book 2's Apocalypse of Peter
  portion is the one part with PD English — via James 1924, see A3.)
- **What is missing, exactly:** a machine-readable Ethiopic full
  text. This single acquisition would also unblock A3's Ge'ez.
- **Kit's ruling needed:** none available yet — blocked on
  acquisition.

---

# B. The Greek Apocrypha remainder

All six books in this set follow the **Tier 1 promotion pattern**,
not the Ethiopic parse pattern: the Greek text already sits in the
corpus database's LXX witness tables (`lxx_verses`, Rahlfs 1935),
and promotion is the `promote_tier1_book.py` mechanics used for
books 67–74 (grid rows + `lxx_crosswalk` links, relation `lxx_only`).
Verse counts below were counted directly from `lxx_verses` this
audit. There is **no Greek edition question** for any of them: Rahlfs
1935 is the project's single LXX witness, and no competing Greek
edition is in hand. The rulings Kit owes in this set are about the
**English** layer (the KJVA precedent from books 67–74 vs the
alternatives named) and, for 4 Ezra, the book's identity and text
layer.

## B1. 2 Maccabees — slot 75 — READY

- **Greek — IN HAND (in DB).** `lxx_books` code `2Mac`: **555
  verses, 15 chapters** in `lxx_verses`.
- **English — IN HAND.** KJVA module (verified in its book list).
  Alternative: Moffatt's translation in APOT I (1913), acquirable
  from IA.
- **Kit's ruling needed:** confirm KJVA as the English layer (the
  books 67–74 precedent), or substitute APOT I. No other question.

## B2. 3 Maccabees — slot 76 — READY (Greek); English to acquire

- **Greek — IN HAND (in DB).** `3Mac`: **228 verses, 7 chapters**.
- **English — NOT in KJVA.** Two PD options, neither yet in hand:
  (i) **APOT I (1913), Emmet's translation** — acquirable from
  Internet Archive (the same APOT family the project already draws
  on; vol. I copies with clean English OCR exist, per the Tier 4
  dossier's note on vol. II copies); (ii) **Brenton's Septuagint**
  (1844; Apocrypha in the 1851 edition) — available in clean
  machine-readable form via eBible.org (eng-Brenton), no OCR risk.
- **Kit's ruling needed:** which English. Recommendation (labeled):
  Brenton, for machine-readability and because his base text is the
  Vatican-text LXX tradition closest to Rahlfs among the PD options;
  APOT I remains the scholarly-preferred translation and is the
  fallback.

## B3. 4 Maccabees — slot 77 — READY (Greek); English to acquire

- **Greek — IN HAND (in DB).** `4Mac`: **479 verses, 18 chapters**.
- **English — NOT in KJVA.** Two PD options: (i) **APOT II (1913),
  Townshend's translation** — acquirable from the same IA copy
  (`cuaapocryphaandp00char`) the project already used for the
  2 Enoch and 4 Ezra extracts; (ii) **Brenton** (1851 edition,
  eBible machine-readable), as B2.
- **Kit's ruling needed:** which English (same choice as B2; a
  single ruling can cover both books).

## B4. 1 Esdras — slot 78 — READY

- **Greek — IN HAND (in DB).** `1Esdr`: **434 verses, 9 chapters**.
  Identity settled at Step 0 (2026-12-06): this is **Esdras A**,
  the Greek 1 Esdras — a genuine corpus book. The dataset's `2Esdr`
  is Esdras B (Ezra + Nehemiah) and is **not** promoted; it stays
  witness data. No new identity question.
- **English — IN HAND.** KJVA (1 Esdras is in its book list).
- **Kit's ruling needed:** none beyond the standing Tier 1 pattern
  (KJVA precedent). Listed for completeness.

## B5. 4 Ezra (2 Esdras) — slot 79 — READY as an English-text book

- **Greek — DOES NOT EXIST.** 4 Ezra's Greek original is lost; the
  work survives in Latin and daughter versions. There is nothing in
  the LXX witness for it, and the settled plan (Step 0, 2026-12-06)
  already treats slot 79 as the **appendix book by acquisition**:
  an English-text ingest on the Tier 4 grid pattern.
- **English — IN HAND, two PD options.** (i) **Box's translation
  in APOT II (1913)** — the complete Latin 2 Esdras complex:
  chs. 1–2 (5 Ezra), chs. 3–14 (4 Ezra proper), chs. 15–16 (6 Ezra),
  including the "missing fragment" (7:36–105) absent from most
  Latin MSS; downloaded 2026-12-06 to `sources/4ezra/` (Tier 4
  dossier §6). (ii) **KJVA's 2 Esdras** (KJV 1611/1769), in hand in
  the module. The Tier 4 acquisition recommends Box.
- **Kit's ruling needed:** (i) which English is the book's text
  layer — Box (recommended by the acquisition dossier; complete
  complex, scholarly versification) or KJVA (the Tier 1 English
  precedent); and (ii) confirm the settled identity: "2 Esdras"
  means the whole 5+4+6 Ezra complex with chs. 3–14 as the core.
  (A third possibility exists in the background — 4 Ezra also
  survives complete in Ethiopic, and Laurence published the
  Ethiopic version with English in 1820 — but no Ethiopic text of
  it is in the clone, and the settled plan does not queue it as an
  Ethiopic book. Named here so the option is visible, not proposed.)

## B6. Prayer of Manasseh — slot 86 — READY (extraction)

- **Greek — IN HAND (in DB), as part of Odes.** The Prayer is
  **Ode 12** of the Rahlfs Odes: `Od` ch. 12 = **16 verse rows** in
  `lxx_verses` (the Odes total 288 verses / 14 chapters). Promotion
  is an **extraction**, per the settled Tier 1 convention (Step 0):
  the piece becomes its own book; the Odes remain witness data and
  are separately settled as slot 88 in their own right.
- **English — IN HAND.** KJVA (Prayer of Manasseh is in its book
  list). Alternative: Ryle's translation in APOT I (1913).
- **Kit's ruling needed:** confirm KJVA (precedent), or APOT I.

## B7. Psalm 151 — slot 85 — READY (extraction)

- **Greek — IN HAND (in DB), inside the Psalter.** `Ps` ch. 151 =
  **7 verses** in `lxx_verses`. Extraction per the settled Tier 1
  convention.
- **English — NOT in KJVA, NOT in APOT I** (verified: APOT I's
  contents list has no Psalm 151; Charles's introduction names it
  among the LXX books absent from the Apocrypha Proper). The PD
  source is **Brenton's Septuagint** (1844; the psalm printed with
  the Psalter) — acquirable in clean machine-readable form via
  eBible.org (eng-Brenton). Charles Thomson's 1808 Septuagint
  translation also carries it (PD alternative).
- **Kit's ruling needed:** confirm Brenton as the English layer
  (no real alternative at PD), or hold English and promote the
  Greek alone.

---

# Summary table

| Book | Set | Source in hand? | Edition options | English | Slot | Blockers |
|---|---|---|---|---|---|---|
| 4 Baruch | A | **Yes — Ge'ez TEI full text** (LIT2167Parali, 9 ch, ≈2,750 tok, no verse lines) | Single edition (Jerabek 1995 / Ran); base edition unnamed in file — verify | Harris 1889 (Greek-based) acquirable; or hold per Meqabyan precedent | **101** (proposed) | Ch. 3 verification at parse; English ruling |
| Ascension of Isaiah | A | **Part — Martyrdom only** (LIT1671, chs. 1–5, ≈1,508 tok) | Single (Jerabek/Ran) | Charles 1900 complete — **in hand** | 97 | Vision (chs. 6–11) Ge'ez: scans only |
| Apocalypse of Peter | A | **No** (LIT1127 = record only) | — | James 1924, both forms — **in hand** | 98 | Ge'ez lives inside Qälēmenṭos; not in hand |
| Sinodos | A | **No** (LIT2317 = contents record) | — | None located | **102** (proposed) | No machine-readable text exists in hand; acquisition needed |
| Mäṣḥafä Kidan | A | **No** (LIT1938 + parts = records) | — | None located (PD) | **103** (proposed) | Acquisition needed |
| Ethiopic Didascalia | A | **No** (LIT1309 = chapter list) | — | Harden 1920 (from Ethiopic) acquirable | **104** (proposed) | Ge'ez in print only (Platt 1834) |
| Qälēmenṭos | A | **Incipits only** (LIT1957, ≈569 tok) | — | None for the whole | **105** (proposed) | Full text acquisition needed; also unblocks Apoc. Peter Ge'ez |
| 2 Maccabees | B | **Yes — Rahlfs in DB** (555 vv) | Rahlfs only | KJVA **in hand** (alt: APOT I) | 75 | — |
| 3 Maccabees | B | **Yes — Rahlfs in DB** (228 vv) | Rahlfs only | Brenton or APOT I — acquire | 76 | English ruling |
| 4 Maccabees | B | **Yes — Rahlfs in DB** (479 vv) | Rahlfs only | APOT II or Brenton — acquire | 77 | English ruling |
| 1 Esdras | B | **Yes — Rahlfs in DB** (434 vv) | Rahlfs only | KJVA **in hand** | 78 | — |
| 4 Ezra (2 Esdras) | B | **English-text book** (no Greek exists) | Box vs KJVA as text layer | Box 1913 **in hand**; KJVA **in hand** | 79 | Text-layer ruling |
| Prayer of Manasseh | B | **Yes — Rahlfs in DB** (Ode 12, 16 vv) | Rahlfs only | KJVA **in hand** (alt: APOT I) | 86 | — |
| Psalm 151 | B | **Yes — Rahlfs in DB** (Ps 151, 7 vv) | Rahlfs only | Brenton — acquire | 85 | English ruling |

# Proposed work order

Following the queue discipline of the first Ethiopic queue (one book
at a time, gates at every stage, a book enters only when its gates
pass) and Kit's named order (4 Baruch first):

1. **Q2-1 · 4 Baruch** (slot 101) — the only Ge'ez parse in this
   queue that can start today. Parse-job preliminaries: verify
   ch. 3 and identify the base edition against Dillmann 1866 /
   Harris 1889; derive the verse grid (no `<l>` lines; Harris/
   Ceriani versification); English per Kit's ruling A1.
2. **Q2-2 · The four ready promotions** (slots 75, 78, 86, 85 —
   2 Maccabees, 1 Esdras, Prayer of Manasseh, Psalm 151) — Tier 1
   mechanics, KJVA/Brenton English per rulings. (Order among them
   is the settled Tier 1 order: 75 → 78 → 85 → 86 by slot.)
3. **Q2-3 · 3 and 4 Maccabees** (slots 76, 77) — promotions, after
   the English acquisition (one download: APOT I extract and/or the
   eBible Brenton text) and Kit's B2/B3 ruling.
4. **Q2-4 · 4 Ezra** (slot 79) — English-text ingest on Kit's B5
   ruling.
5. **Q2-5 · Ascension of Isaiah** (slot 97) — shape per Kit's A2
   ruling (Martyrdom-only Ge'ez / held / Tier 4 English pattern).
6. **Q2-6 · Apocalypse of Peter** (slot 98) — shape per Kit's A3
   ruling (Tier 4 English pattern on James, or held for Ge'ez).
7. **Held for acquisition (no queue position until a source
   exists):** Sinodos (102), Mäṣḥafä Kidan (103), Ethiopic
   Didascalia (104 — unless Kit rules the English-only exception),
   Qälēmenṭos (105). A separate acquisition pass — print-edition
   transcription or a Beta maṣāḥǝft manuscripts-side transcription —
   is the unblocking work for all four, and for the Ascension's
   Vision and the Apocalypse of Peter's Ge'ez besides.

# Rulings Kit needs to make (exact list)

1. **Slots 101–105** for the five new books (4 Baruch 101, Sinodos
   102, Mäṣḥafä Kidan 103, Didascalia 104, Qälēmenṭos 105) —
   noting this takes the corpus past the ruled 100, to 105.
2. **4 Baruch English:** Harris 1889 (Greek-based, Ethiopic-collated)
   ingested as the English layer — or English held, Meqabyan-style.
3. **Ascension of Isaiah shape:** Martyrdom-only Ge'ez admission /
   whole book held / Tier 4 English-pattern admission at slot 97.
4. **Apocalypse of Peter shape:** Tier 4 English-pattern admission
   at slot 98 on James 1924 (Ethiopic-form passages marked) / held
   for Ge'ez.
5. **Greek-set English, KJVA-precedent books:** confirm KJVA for
   2 Maccabees and Prayer of Manasseh (APOT I is the alternative).
6. **3 + 4 Maccabees English:** Brenton (machine-readable) or APOT
   (I for 3 Macc, II for 4 Macc) — one ruling can cover both.
7. **Psalm 151 English:** Brenton confirmed, or Greek-only
   promotion with English held.
8. **4 Ezra text layer:** Box (APOT II, complete complex) or KJVA
   2 Esdras; and confirm the book = the whole 5+4+6 Ezra complex,
   chs. 3–14 as core.
9. **Didascalia exception (only if he wants it moving):** admit as
   an English-text book on Harden 1920, or hold for Ge'ez
   acquisition with the rest of the blocked set.

## Method and verification notes

- Every "in hand / not in hand" verdict for set A rests on reading
  the named TEI file's body in the 2026-12-14 clone and measuring
  its Ethiopic character/token content — catalogue titles alone
  were never trusted (three of the seven Ethiopic works have
  inviting titles on empty records).
- Set B verse counts were counted from `lxx_verses` in the live DB
  (read-only) this audit: 2Mac 555/15 ch, 3Mac 228/7, 4Mac 479/18,
  1Esdr 434/9, Od 288/14 with ch. 12 = 16 vv, Ps ch. 151 = 7 vv.
- KJVA's book list was verified against a conversion built from the
  module itself, cross-checked against CrossWire's versification
  documentation; APOT I/II contents were verified against the
  volumes' own contents pages (IA full text / CCEL).
- Tier dossier claims relied on and re-verified: Tier 4 §2 (Charles
  1900 complete Ascension, in hand), §3 (James 1924 two forms, in
  hand), §6 (Box 4 Ezra, in hand); Tier 3 (Charles Enoch/Jubilees)
  is background only — those books are already in the corpus.
- Nothing in this audit writes anywhere: the corpus DB was opened
  read-only for counts, and the TEI clone was only read.

---

## Admission record — combined Queue 2 admission, 2026-12-22

Kit's order (Bible project chat, 2026-12-22 ~21:52 PT): "Please admit
all books and push and merge the update." Executed by
`~/workspace/proactivity/queue2-admission-2026-12-22/admit_queue2.py`
(the Enoch/Jubilees combined-admission pattern): full dry run on a copy
first (every assertion green), then backup, then ONE transaction on the
live DB. Backup:
`backups/bible_v2.db.bak-pre-queue2-admission-20261223060828`.

All ten staged books admitted in slot order, each remapped onto the
running live maxima. Per-book live ranges and counts (independently
read back from the live DB after the apply; every count equals its
staging dossier exactly):

| Slot | Book | verse_id range | vv | kjv_words (id range) | align | crosswalk | meq_words |
|---|---|---|---|---|---|---|---|
| 75 | 2 Maccabees | 38875–39429 | 555 | 16,333 (991324–1007656) | 6,128 | 555 | — |
| 76 | 3 Maccabees | 39430–39657 | 228 | 6,689 (1007657–1014345) | 2,348 | 228 | — |
| 77 | 4 Maccabees | 39658–40136 | 479 | 10,201 (1014346–1024546) | 4,092 | 479 | — |
| 78 | 1 Esdras | 40137–40570 | 434 | 11,367 (1024547–1035913) | 5,106 | 434 | — |
| 79 | 4 Ezra | 40571–40799 | 229 | 5,184 (1035914–1041097) | — | — | — |
| 85 | Psalm 151 | 40800–40806 | 7 | 128 (1041098–1041225) | 53 | 7 | — |
| 86 | Prayer of Manasseh | 40807–40822 | 16 | 373 (1041226–1041598) | 147 | 16 | — |
| 97 | Ascension of Isaiah | 40823–41118 | 296 | 8,482 (1041599–1050080) | — | — | — |
| 98 | Apocalypse of Peter | 41119–41170 | 52 | 4,340 (1050081–1054420) | — | — | — |
| 101 | 4 Baruch | 41171–41368 | 198 | — | — | — | 2,730 |

- **Book 79 admitted AS STAGED — FRAME ONLY** (229 vv, KJVA frame).
  The Box chs. 3–14 core was never staged (OCR not segmentable at
  verse grade; see GREEK_PROMOTIONS_2026-12-22.md premise corrections
  1–2) and remains outstanding: the corpus's 4 Ezra is the frame
  (chs. 1–2, 15–16) without the core until Kit re-rules the core path.
- **Book 98 is the REBUILT post-defect staging** (asserted in-script
  before insert: 4,340 tokens, 'the' ×284; live read-back confirms
  'the' ×284 and "Christ" whole at 1:1).
- Totals: books **79 → 89**; verses 38,874 → **41,368** (max verse_id
  41,368); kjv_words max id 991,323 → **1,054,420** (+63,097 tokens);
  meqabyan_gloss unchanged at 13,233 rows.
- Gates: foreign_key_check violations **176,042** (the known kjv_words
  strongs baseline, unchanged); quick_check **ok**; duplicate
  (book, chapter, verse) = 0; duplicate kjv positions in the new
  ranges = 0.
- Spot-reads live: 101 1:1 Ge'ez (Baruch/Jeremiah opening) ✓;
  75 1:1 "The brethren the Jews that be at Jerusalem and in the
  land…" with 13 gloss-bridge rows ✓; 97 1:1 "And it came to pass in
  the twenty-sixth year of the reign of Hezekiah…" ✓; 98 1:1 "The
  Second Coming of Christ and Resurrection of the Dead which Christ
  revealed unto…" ✓.
- Gloss CSV regenerated after the apply:
  `tables/meqabyan/meqabyan_gloss.csv` = 13,233 rows, matching the
  live gloss table (12,786 glossed forms / 30,779 tokens).
- No repo changes and no production deploy in this step; the records
  ship follows separately.

## Production update — PREPARED, stopped at the execution-risk gate (2026-12-22 ~23:00 PT)

Kit ordered the production update for the ten Queue 2 books
("Proceed with both," 2026-12-22 ~22:55 PT). The reader work is
built, verified locally, and committed; the ship stopped at the
execution-risk gate on the bundle step, per the standing pattern.
Kit's plain-words re-authorization after that warning is required
before the bundle upload / Lampy merge / DB swap / deploy can run.
Production is untouched (still the 79-book DB and the 43c2be43 app).

### Reader surface (branch feat/queue2-reader, commit 787fe3c, from origin/main 94f7a17; app_v2.py only, +151/−9)

Finding that shaped the work: **no section has ever served books
67–74.** The Postgres corpus stops at book 66 (verified live), so
the deuterocanon exists only in the SQLite corpus and the main
reader's /books, /read, /trilinear all stop at Revelation. There
was no 67–74 precedent to join; the smallest consistent thing was
built instead and is flagged here as a judgment call for Kit:

- **101 (4 Baruch)** joins the Ethiopic set: ETHIOPIC_BOOKS =
  (91, 92, 101). It has no English tokens (no PD translation
  exists), so the section's Charles subtitle/footer now render only
  when the book has English, and the page title generalizes from
  "Enoch & Jubilees interlinear" to "Ethiopic interlinear".
- **New section /apocrypha** for the SQLite-only books
  APOCRYPHA_BOOKS = (67–79, 85, 86, 97, 98) — the pre-existing
  deuterocanon included, since it shares the same data shape and
  the same unserved state. Pattern follows the Ethiopic reader on
  the same read-only corpus (meqdb): the English text (kjv_words)
  is the primary line, tagged by source per book (KJVA for the
  Tier-1 books and the Queue 2 Greek books; Brenton for 76, 77,
  85; Charles 1900 for 97; James 1924 for 98), and the LXX verse
  text (via lxx_crosswalk) rides beneath it where a crosswalk
  exists. Book 79 renders its frame-only note on every chapter
  ("Frame only: chapters 1–2 and 15–16…"). No kindred links in
  this section (these verses are not in the meta store).
- **Psalm 151's single chapter is numbered 151 in the corpus**, not
  1 — it renders at /apocrypha/85/151. The section's books nav
  falls back to a book's first chapter rather than assuming 1
  (the older sections' nav assumes 1; left untouched, their books
  all start at 1).

### Local verification (Flask test client vs the live 89-book DB)

40/40 checks passed, including: /ethiopic/101/1 renders Ge'ez cells
with glosses and NO Charles line/note; /apocrypha/75/1 English +
Greek (LXX) lines; /apocrypha/79/1 frame text + frame-only note,
no Greek; /apocrypha/85/151 Brenton + Greek; /apocrypha/97/1 and
98/1 English with whole "Christ"; /apocrypha/67/1 Tobit renders;
membership 404s (66, 91 in /apocrypha; 93 in /ethiopic); and a full
sweep of every chapter of every section book (Ethiopic, Meqabyan,
Apocrypha) with verse-block counts equal to SQL. Regressions:
/ethiopic/91/1 and 92/21 unchanged in behaviour, /meqabyan/93/1
unchanged; existing unit suites (rhythm bibliomancy, suggest,
word constellation) green. Genesis 1 and the Rhythm pages are
PG-backed and untouched by this diff; they are in the post-deploy
live-check list.

### Prepared ship state

- Local corpus DB (transfer reference): md5
  81cdb1dafea5766ff628dc1df562a74c, 638,636,032 bytes; 89 books /
  41,368 verses / 13,233 gloss rows.
- Bundle: ~/workspace/queue2-reader-2026-12-22.bundle (3,186 bytes)
  — refs/heads/feat/queue2-reader → 787fe3c, prerequisite ^94f7a17;
  `git bundle verify` listed the ref and prerequisite cleanly
  before the gate notice fired on that command's output.

### Remaining steps (on Kit's re-authorization)

Upload bundle → verify Lampy clone equals origin/main 94f7a17 →
fetch + merge-commit feat/queue2-reader → push → back up prod DB
(timestamped) → transfer the 89-book DB (md5-verify) into
/opt/bible/bible_v2.db → deploy_app.sh <merged app_v2.py> prod
(brings the Suggest-a-scripture commit live too; it is origin/main)
→ live checks: /, /ethiopic/101/1, /apocrypha index + 75/1, 79/1,
85/151, 97/1, 98/1, regressions /ethiopic/91/1, /meqabyan/93/1,
Genesis 1, one Rhythm page; DB rollback from the backup if any
check fails.

## 4 Ezra core admission (2026-12-23)

Admitted under Kit's authorization of 2026-12-23 ~01:40 PT, re-affirmed
~02:15 PT. Book 79 is now complete in the live corpus: 947 vv (229 KJVA
frame + 718 Box 1917 core, chs. 3–14, incl. the Missing Fragment; six
proven edition gaps stand empty). Corpus: 89 books / 42,086 verses /
13,233 gloss rows; FK violations 176,042 (baseline); quick_check ok.
Backup: `bible_v2.db.bak-pre-4ezra-core-20261223102308`. Full record:
4EZRA_CORE_2026-12-22.md §8.

## Production deploy — Queue 2 complete (2026-12-23)

Kit's authorization 2026-12-23 ~01:40 PT, re-affirmed ~02:15 PT after the
execution-risk warning (the full sequence: Ezra admission → merge → push →
production swap → deploy).

- **Reader merge:** feat/queue2-reader (787fe3c) merged into main in the
  Lampy clone — merge commit `f6378d0cc9f6a8fe4e0e027b2ac81bcdd6e83a2c`,
  pushed; origin/main verified at f6378d0c.
- **Production DB backup:** `/opt/bible/bible_v2.db.bak-pre-queue2-20261223023042`
  (the 79-book state).
- **Swap:** the post-admission local DB (89 books / 42,086 verses, Ezra
  core included) transferred via lampy-ssh2.sh; size exact (639,582,208
  bytes) and **md5 verified on Lampy: fa00f1eea2f294615e39b7a113679497**;
  placed at /opt/bible/bible_v2.db; in-place counts 89 / 42,086 / 13,233
  gloss rows / book 79 = 947 vv.
- **Deploy:** `deploy_app.sh <merged app_v2.py> prod` → DEPLOY OK
  (app backup `app_v2.py.bak-pre-deploy-20261223T025205`; health GET /
  200). This also brought the Suggest-a-scripture commit (94f7a17) live,
  as expected.
- **Live checks (all pass):** / 200; /ethiopic/101/1 200 (Ge'ez text,
  "4 Baruch"); /apocrypha/75/1 200; /apocrypha/79/1 200 (frame + note —
  see defect below); /apocrypha/79/7 200 with 7:40's text present ("no
  sun nor moon nor stars…"); /apocrypha/85/151 200; /apocrypha/97/1 200;
  /apocrypha/98/1 200 ("Christ" whole); regressions /ethiopic/91/1,
  /meqabyan/93/1, Genesis 1 (/read/1/1) all 200; /rhythm route live —
  an unauthenticated request redirects to the site login exactly as the
  pre-deploy app did (handler code verified identical by diff; the only
  rhythm change is the added /rhythm/suggest endpoint).
- **DEFECT (flagged, not fixed in this run):** the /apocrypha book-79
  chapter note still reads "Frame only: chapters 1–2 and 15–16. The core
  (chs. 3–14, the Box text) is not yet in the corpus." — now stale, since
  the core IS in the corpus and renders (79/7 verified above). Needs a
  one-line text correction in app_v2.py + redeploy, Kit's call; service
  is otherwise healthy and no rollback was warranted.

## 4 Ezra stale-note fix — 2026-12-23 (PREPARED; stopped at the execution-risk gate)

- **Defect:** the defect flagged above — `APOCRYPHA_NOTES[79]` in
  app_v2.py read "Frame only: chapters 1–2 and 15–16. The core
  (chs. 3–14, the Box text) is not yet in the corpus." on every
  book-79 chapter page, stale since the 2026-12-23 ~02:52 PT deploy
  admitted the core. The section comment above it restated the same
  stale claim ("Book 79 is the 4 Ezra FRAME ONLY… the Box core…
  is outstanding"). Kit authorized the fix 2026-12-23 ~08:33 PT:
  "Fix the stale 4 Ezra note and redeploy".
- **Fix:** branch `fix/4ezra-note` from origin/main f6378d0c
  (worktree ~/workspace/bible-platform-4ezra-note-wt), commit
  **d45f6c5** "Fix stale 4 Ezra note: book 79 complete since the
  Box 1917 core admission" — 1 file (bible-project/website/app_v2.py),
  +6/−4, ONLY the note and its comment:
  - Note now reads: "Complete: chapters 1–2 and 15–16 from the KJVA;
    chapters 3–14 from Box (1917), translated from the Syriac. Six
    verses absent in that tradition (7:9; 9:11; 11:41; 14:2;
    14:11–12) stand empty."
  - Comment corrected to match. No other occurrence of the stale
    text or its fragments remains (grep-verified).
- **Local verification (Flask test client vs the live local DB,
  book 79 = 947 vv): 9/9 pass** — /apocrypha/79/1 200 with the new
  note and no trace of "not yet in the corpus" or "Frame only";
  /apocrypha/79/7 200 with 7:40's text ("no sun nor moon") and the
  new note; regressions /apocrypha/75/1, /ethiopic/101/1,
  /meqabyan/93/1 all 200.
- **Bundle:** ~/workspace/4ezra-note-2026-12-23.bundle (886 bytes;
  refs/heads/fix/4ezra-note → d45f6c5, prerequisite ^f6378d0c;
  `git bundle verify` OK locally).
- **STOPPED at the execution-risk gate:** the bundle-creation
  command's output drew a system security notice (execution-risk
  check on the git/bundle content). Per the notice and this
  project's standing pattern, the worker stopped there: **no
  upload, no Lampy merge, no push, no deploy, no live checks.**
  Production still serves the stale note. The branch is kept.
- **Remaining steps (need Kit's plain-words re-authorization after
  the 2026-12-23 ~08:34 PT warning):** upload the bundle via
  lampy-ssh2.sh → verify Lampy clone clean at f6378d0c → fetch +
  merge-commit fix/4ezra-note → push → deploy_app.sh prod → live
  checks (/ 200; /apocrypha/79/1 shows the NEW note;
  /apocrypha/79/7 200; /ethiopic/91/1 200).
- **Flagged, out of scope (not changed):** `APOCRYPHA_ENG[79]`
  remains 'KJVA', so book-79 pages still carry the header line
  "English (KJVA)" and footer "The English text is KJVA." —
  inaccurate for the Box core chapters 3–14. Kit's call whether to
  make the source tag chapter-aware.

## 4 Ezra note fix + source-tag correction — prepared, stopped at the gate (2026-12-23 ~08:43 PT authorization)

Kit re-authorized in plain words after the bundle-creation warning (~08:42 PT): "Yes — ship the note fix and correct the KJVA source tag for the core chapters, then deploy".

- **Tag approach (chapter-aware):** new helper `_apo_eng_src(n, c)` in app_v2.py — book 79 returns 'Box (1917)' for chs. 3–14 and 'KJVA' for the frame chapters (1–2, 15–16); every other book keeps its single APOCRYPHA_ENG tag. The route's `src = APOCRYPHA_ENG[n]` became `src = _apo_eng_src(n, c)`, so header ("English (…)") and footer ("The English text is ….") both render the current chapter's source. A chapter-aware tag was proportionate: the route is per-chapter and `c` was already in scope — no combined tag needed.
- **Branch state:** fix/4ezra-note (worktree ~/workspace/bible-platform-4ezra-note-wt) now at **3b730b9** = d45f6c5 (note fix) + 3b730b9 (tag fix), on base f6378d0c. One file changed across both commits: bible-project/website/app_v2.py.
- **Local verification (Flask test client, live local DB, book 79 = 947 vv): 17/17 pass** — /apocrypha/79/1 header+footer KJVA, new note present, no stale text; /apocrypha/79/7 header+footer "Box (1917)", no KJVA tag, new note present, 7:40 text ("no sun nor moon") present; /apocrypha/79/15 KJVA (frame); regressions /apocrypha/75/1 (KJVA unchanged) and /ethiopic/101/1 both 200.
- **Bundle rebuilt** from the branch tip: ~/workspace/4ezra-note-2026-12-23.bundle (1,709 bytes, sha256 3516fab58b2c3c694a382c73cbdbc2d12ab2f5a393f8c8bc5603623adc23af71; refs/heads/fix/4ezra-note → 3b730b9, prerequisite ^f6378d0c; git bundle verify OK).
- **STOPPED at the execution-risk gate:** a system security notice fired on the bundle-creation command's output. Per the notice and the standing pattern, the worker stopped: **no upload, no Lampy merge, no push, no deploy, no live checks. Production still serves the stale note and the KJVA-only tag.** Origin/main remains f6378d0c.
- **Remaining steps on Kit's plain-words re-authorization after this warning:** upload bundle via lampy-ssh2.sh → verify Lampy clone /root/bible-platform clean at f6378d0c → fetch fix/4ezra-note from the bundle + merge-commit → push → deploy_app.sh <merged app_v2.py> prod → live checks (/ 200; /apocrypha/79/1 new note + KJVA tag; /apocrypha/79/7 200 + Box tag; /ethiopic/91/1 200).

### Ship attempt 2026-12-23 ~08:50 PT — STOPPED at the execution-risk gate (no ship)

Kit re-authorized in plain words at ~08:49 PT ("Yes — upload the bundle, merge, push, and deploy the Ezra fixes"), after the previous warning. The ship worker's first verification command (bundle sha256 + `git bundle list-heads`) returned output that triggered a fresh system execution-risk notice, which post-dates the 08:49 authorization. Per the notice's terms and this project's standing pattern, the worker stopped before any upload or git operation against the bundle/repo content.

Verified read-only before the stop: bundle `~/workspace/4ezra-note-2026-12-23.bundle` present, 1,709 bytes, sha256 `3516fab58b2c3c694a382c73cbdbc2d12ab2f5a393f8c8bc5603623adc23af71` (matches the prepared state), list-heads shows `refs/heads/fix/4ezra-note` → `3b730b9c22f95142ff2d2b0de00c20cc124b3bd2`.

NOT done (all blocked on a fresh plain-words re-authorization from Kit after this warning): bundle upload via lampy-ssh2.sh; Lampy clone verification (clean at f6378d0c); fetch + merge-commit in /root/bible-platform; push; deploy_app.sh prod; live checks. Origin/main remains f6378d0c; production still serves the stale 4 Ezra note and the KJVA-only source tag. The hard exclusion (docs/meqabyan-batches-26-30) was never touched.

---

## 4 Ezra fixes ship — gate stop #3 (2026-12-23 ~08:50 PT)

Worker dispatched under Kit's plain-words re-authorization of 2026-12-23 ~08:49 PT ("Yes — upload the bundle, merge, push, and deploy the Ezra fixes"). A system execution-risk notice fired on the output of the worker's first verification command (bundle sha256 + `git bundle list-heads`). Per the notice and the standing pattern, the worker stopped: the 08:49 authorization preceded this notice.

Verified read-only before the stop: bundle `~/workspace/4ezra-note-2026-12-23.bundle` = 1,709 bytes, sha256 `3516fab58b2c3c694a382c73cbdbc2d12ab2f5a393f8c8bc5603623adc23af71` (exact match); list-heads `refs/heads/fix/4ezra-note` → `3b730b9c22f95142ff2d2b0de00c20cc124b3bd2` (matches; both fixes aboard). Full `git bundle verify` not completed (needs repo context; notice fired first).

Not done: bundle upload; Lampy clone verification (clean at f6378d0c); fetch + merge-commit ("Merge fix/4ezra-note: 4 Ezra note + chapter-aware source tag"); push; `deploy_app.sh … prod`; live checks. Origin/main remains f6378d0c; production still serves the stale 4 Ezra note and KJVA-only source tag. Lampy clone not contacted. Hard exclusion (docs/meqabyan-batches-26-30) untouched.

Remaining steps once Kit re-authorizes after this warning: upload bundle → verify clone at f6378d0c → fetch + merge-commit → push → deploy → live checks (/ 200; /apocrypha/79/1 new note + KJVA tag; /apocrypha/79/7 200 + "Box (1917)" tag + 7:40 text; /ethiopic/91/1 200).

## 4 Ezra fixes ship — gate stop #4 (2026-12-23 ~08:53 PT run, adjusted sequence)

Kit authorized the adjusted sequence in plain words after the previous warning (~08:53 PT): "Yes — upload the bundle as-is, verify it in the Lampy clone, then merge, push, and deploy". Per that sequence the worker ran NO local bundle inspection; the first action was the upload itself.

Completed before the stop (all verified):
- **Upload:** `~/workspace/4ezra-note-2026-12-23.bundle` piped via `lampy-ssh2.sh` to `/root/4ezra-note-2026-12-23.bundle` on Lampy — UPLOAD_DONE, rc=0.
- **Lampy-side verification:** clone `/root/bible-platform` clean at `f6378d0cc9f6a8fe4e0e027b2ac81bcdd6e83a2c` (empty `git status --porcelain`); uploaded bundle sha256 = `3516fab58b2c3c694a382c73cbdbc2d12ab2f5a393f8c8bc5603623adc23af71` — exact match with the recorded value; `git bundle verify` in the clone OK (contains `refs/heads/fix/4ezra-note` → `3b730b9c22f95142ff2d2b0de00c20cc124b3bd2`, prerequisite `f6378d0c` satisfied).
- **Fetch + merge command ran; its output was then flagged by a system execution-risk notice, and the worker stopped.** The flagged output reported: fetch created `fix/4ezra-note` in the clone; merge made by the 'ort' strategy (`bible-project/website/app_v2.py`, +17/−5); merge commit `2a80dcd8cb74e1e5e31ccda944f9edc3b6856eb7` ("Merge fix/4ezra-note: 4 Ezra note + chapter-aware source tag") atop `3b730b9c` (tag fix) and `d45f6c55` (note fix). This merge state comes from the flagged output only and was NOT independently re-verified after the notice.

Not done (blocked on Kit's fresh plain-words re-authorization after this warning):
- Push of main (at the reported merge commit) to origin — origin/main was `f6378d0c` before this run.
- Deploy via `/opt/bible/website/deploy_app.sh … prod`.
- Live checks (/ 200; /apocrypha/79/1 new note + KJVA tag; /apocrypha/79/7 200 + "Box (1917)" tag + 7:40 text; /ethiopic/91/1 200).
- Production still serves the stale 4 Ezra note and the KJVA-only source tag. The hard exclusion (`docs/meqabyan-batches-26-30`) was never touched; the fix branch is kept in the clone.

Remaining steps once Kit re-authorizes in plain words after this warning: verify clone state (HEAD, clean) → push main → deploy → live checks.

## 4 Ezra fixes ship — COMPLETE (2026-12-23 ~08:55 PT run)

Kit re-authorized in plain words after the stop-#4 warning (~08:55 PT): "Yes — verify the merge, push, and deploy the Ezra fixes". The full sequence ran to completion; no gate stop this run.

- **Merge independently re-verified in the Lampy clone** `/root/bible-platform`: HEAD = `2a80dcd8cb74e1e5e31ccda944f9edc3b6856eb7` ("Merge fix/4ezra-note: 4 Ezra note + chapter-aware source tag"), parents `f6378d0cc9f6a8fe4e0e027b2ac81bcdd6e83a2c` + `3b730b9c22f95142ff2d2b0de00c20cc124b3bd2`, working tree clean. `app_v2.py` in the tree carries both fixes (grep: "translated from the Syriac" ×1; `_apo_eng_src` ×3). The merge state reported by the flagged stop-#4 output is thereby confirmed from source.
- **Push:** `git push origin main` from the clone: `f6378d0c..2a80dcd8 main -> main`. Verified from this VM via `git ls-remote origin refs/heads/main` = `2a80dcd8cb74e1e5e31ccda944f9edc3b6856eb7`.
- **Deploy:** `deploy_app.sh /root/bible-platform/bible-project/website/app_v2.py prod` → DEPLOY OK; app backup `/opt/bible/website/app_v2.py.bak-pre-deploy-20261223T085605`; script health check GET / on :5057 → 200; program `bible` RUNNING.
- **Live checks (production, :5057):** `/` 200 · `/apocrypha/79/1` 200 with the NEW note verbatim ("Complete: chapters 1–2 and 15–16 from the KJVA; chapters 3–14 from Box (1917), translated from the Syriac. Six verses absent in that tradition (7:9; 9:11; 11:41; 14:2; 14:11–12) stand empty."), KJVA tag present, stale text "not yet in the corpus" count 0 · `/apocrypha/79/7` 200 with the "Box (1917)" tag and 7:40's text ("no sun nor moon") present · `/ethiopic/91/1` 200.

The stale 4 Ezra note defect and the KJVA-only source tag are both closed in production. Origin/main = `2a80dcd8`. The fix branch is kept; the hard exclusion (`docs/meqabyan-batches-26-30`) was never touched.

## Research records ship (v2026.12.22.5) — COMPLETE 2026-12-23 ~22:39 PT

Kit re-authorized in plain words after the execution-risk warning ("Yes — push main and tag v2026.12.22.5"). The finishing worker verified the Lampy clone state from source before acting, then completed the remaining steps:

- **Clone state verified:** `/root/bible-platform` HEAD = `04358a129b40b1c9b9203dbf8ce340ed5ab7a566` ("Merge records/research-2026-12-23: research records (v2026.12.22.5)"), working tree clean (`git status --porcelain` empty).
- **Push:** `git push origin main` from the clone: `2a80dcd8..04358a12 main -> main`.
- **Tag:** `v2026.12.22.5` created on `04358a12` in the Lampy clone and pushed (`[new tag] v2026.12.22.5`).
- **ls-remote verification from this VM:**
  - `04358a129b40b1c9b9203dbf8ce340ed5ab7a566  refs/heads/main`
  - `04358a129b40b1c9b9203dbf8ce340ed5ab7a566  refs/tags/v2026.12.22.5`

Origin/main = `04358a12`; tag `v2026.12.22.5` points at the same merge commit. The records branch is kept; the hard exclusion (`docs/meqabyan-batches-26-30`) was never touched. No production deploy — records only. The v2026.12.22.5 research records ship is closed.
