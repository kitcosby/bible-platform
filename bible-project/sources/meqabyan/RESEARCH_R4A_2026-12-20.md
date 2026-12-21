# RESEARCH ROUND 4, PASS A — the printed Dillmann, full text — 2026-12-20

Read-only research (web + local files). No DB writes. Question: can the PRINTED
*Lexicon Linguae Aethiopicae* (Dillmann, Lipsiae: T. O. Weigel, 1865) decide
residue items whose named missing witness is "printed Dillmann", beyond what
our DillmannData CSV extraction (13,731 entries) already gives?

**Headline verdict:** the printed lexicon is openly and lawfully available in
full, and its scholarly full-text transcription is downloadable as data — but
that transcription is the *same source* our CSV was extracted from, and our
CSV is in most respects the *fuller* of the two. In a 20-item test against
the blocked/held set, the full printed text cleanly decided **1 item** and
settled the lexeme for **1 more**; it recovered a handful of entries our CSV
truncated or dropped (notably ቀልዐ I, the tail of ቅኔ, 257 lemmas absent from
our CSV), worth a one-time supplement harvest. It does **not** unlock the
residue wholesale: most "printed Dillmann" witnesses in the dossiers are
boilerplate alternatives to Leslau CDG, and the underlying lemmas are simply
absent from Dillmann 1865, or the missing witness is a printed edition of the
*Meqabyan text*, not of the lexicon.

---

## 1. Copies of the 1865 Lexicon — existence, accessibility, status

The work is public domain (author d. 1894; published 1865). 1522 columns +
Latin index + Munzinger's Tigre vocabulary (64 col.).

| Copy | Identifier / URL | Actually retrievable? |
|---|---|---|
| **Internet Archive** (Univ. of Toronto scan) | `lexiconlinguaeae00dilluoft` — https://archive.org/details/lexiconlinguaeae00dilluoft ; ark:/13960/t7vm4pt1q; OCLC 492016; LCCN 08027002 | Details + download-directory pages reachable from here. Directory listing confirms: PDF 93.5 MB, `*_djvu.txt` 5.2 MB, `*_djvu.xml` 67.2 MB, JP2 zip 419 MB, hOCR searchtext. My browser fetch of the 5.2 MB djvu.txt **timed out** (tool limit on a large file — not an access denial; the file is public and listed). OCR: tesseract 5.0, Amharic model. |
| **HathiTrust** (Univ. of California copy) | Catalog record 000987123 — https://catalog.hathitrust.org/Record/000987123 | Record confirms **"Full view"** (public domain). Item-level page text not fetched this pass (the catalog API path I tried returned 404). |
| **Google Books** (Univ. of California copy) | id `swI2AQAAMAAJ` | Listed "Read free of charge" (full view) in search results. |
| **Beta maṣāḥǝft / TraCES full TEI transcription** of this very IA scan | App: https://betamasaheft.eu/Dillmann/ ; data deposit: Universität Hamburg FDR records 131 & 702, DOI 10.25592/uhhfdm.130 | The web app is **unreachable from here** (network error — same as earlier passes). The data is **not** app-bound: record 131's `gez-en-2.5.xar` (23.2 MB) was downloaded during this pass and its md5 matches the deposit listing exactly (`055859d251573a9bf5a5a55810d7b000`). Record 702 offers `gez-en-2.6.xar` (2.9 MB). |
| Gorgias Press 2014 reprint | ISBN 978-1-61143-476-7, $289 | Print only; not open. Not needed. |
| MDZ / Gallica | — | No copy surfaced in search. |

**The TEI deposit is the practical "printed full text."** The xar unpacks to
12,556 TEI files (one per lemma; 11,868 unique headwords after homonym/variant
merges), each file's sourceDesc stating it is "a thoroughly elaborated txt
version of" the IA scan of the 1865 edition, each carrying column structure.
Licence per file headers: **CC BY-SA-NC 4.0** — the same terms that already
travel with our DillmannData, so anything derived stays non-commercial, as
before. The 1865 original itself is public domain.

### TEI transcription vs. our CSV — the uncomfortable comparison

Our CSV is *not* a uniformly truncated poor cousin of this text:

- Total gloss text: CSV 4.83 M chars vs. TEI 3.76 M chars. CSV-only headwords:
  1,221 (our extraction is a *later* DillmannData state — it merges homonym
  entries into single rows, e.g. ሥዩም CSV 13,779 chars vs. TEI 1,241, and
  includes material the 2019 xar lacks, e.g. ሆሄ: TEI is a 18-char stub
  "vid. col. 1" where CSV n2 carries the full 1,184-char entry).
- Where both have an entry, texts are usually near-identical (ስሕተ TEI 1,804 /
  CSV 2,202 — CSV longer; ወረደ 1,656 / 1,652; ሰረገላ 1,153 / 1,149;
  ዐንበር 386 / 381; መፍቅድ 1,059 / 1,054).
- **But the reverse cases exist and matter:** 257 headwords are in the TEI and
  absent from our CSV, and 17 matched headwords have TEI text exceeding the
  CSV row by ≥50 chars — including three real truncations (§3).

So "go to the printed full text" mostly re-reads what we already have. The
genuine print-only surplus is: (a) the 257 dropped lemmas, (b) the truncated
tails, (c) the printed page itself (column images) as a check on the
transcription — the transcription is a 2019 snapshot and could in principle
have dropped a lemma that print has (spot-check route, §4).

---

## 2. Test against the blocked/held set (20 items)

Method: for each item, the s.v. lemma named in RESEARCH_R3A / RESEARCH_ROUND_1
was looked up in the TEI full text and in our CSV in parallel; derivative
strings were also searched across all entry texts in both datasets.
Full side-by-side texts: `test_out.txt` and `entries_out.txt` beside this
file; the TEI index used is `tei_index.json` beside this file.

| # | Item (occurrence) | Witness named | Full-text result | Decided? |
|---|---|---|---|---|
| 1 | **ሠገላቲሆሙ** (2M 3:20) | printed Dillmann s.v. ሠረገላት / ሰገላት | Print attests **both** plurals: ሰረገላት = pl. of ሰረገላ 'chariot' (ሰረገላ entry, full in both datasets), and **ሰገላት = pl. of ሰገል 'divinatio, magia'** (ሰገል entry: "subst., Pl. ሰገላት (Lud. e Syn.) divinatio, hariolatio… μαντεία"). The form's shape (ሠገላ-, no ረ) matches ሰገላት, and the 2M 3:20 cult-inventory context (veils, idols, altars) fits divination gear, not chariots — the dossier itself noted chariots fit poorly. | **YES** — candidate: 'their divination gear / magical implements' (ሰገላት + ሆሙ). The deciding attestation (the plural ሰገላት) stands in the full entry; earlier passes had graded the ሰገል parse "unwitnessed". |
| 2 | **ወአናብርተ** (1M 27:12) | printed Dillmann s.v. ዐንበር (CSV variant only a cross-ref) | Full ዐንበር entry (TEI 386 ≈ CSV n7191 381): 'bellua marina, cetus, balaena', Pl. ዐናብርት, with the note that manuscripts passim write አናምርት for ዐናብርት. The form is that plural (with አ for ዐ). | **Lexeme YES** — candidate 'and the whales / sea-monsters'. Whether it fits 1M 27:12 is now purely an occurrence question; the witness gap is closed. |
| 3 | **ኃው** (2M 14:33) | printed-edition reading of the verse, or Leslau s.v. ኃው | No lemma ኃው/ኃወ in the print transcription or the CSV (substring hits are false friends inside ምስኳዐ etc.). And the primary witness named is an edition of the *verse*, not the lexicon. | NO |
| 4 | **እሰ** (2M 1:2) | printed-edition reading of 2M 1:2 | No lemma እሰ; the እስከ-compound material was already in hand. Verse-edition witness, not lexicon. | NO |
| 5 | **ሐተ** (2M 6:14) | Leslau s.v. ሐተ, or printed-edition reading | Print has ሐተተ 'explorare, scrutari' (full entry, both datasets) but **no lemma ሐተ**. A 'drowsiness/fear' noun is not in Dillmann 1865. | NO (lexicon); witness is Leslau or the verse edition |
| 6 | **አስሕቶ** (3M 2:1) | Leslau s.v. ስሕተ, or printed-edition reading | ስሕተ full entry already in hand — CSV n2491 (2,202 chars) is *longer* than the TEI (1,804). The blocker is the garbled clause at 3M 2:1, a text problem; fork 16 already settled the dependent ለአስሕቶ 'for deception' from this entry. | NO — nothing left for print to add |
| 7 | **የዋሃ** (2M 11:4) | printed-edition reading of the clause | የዋህ full entry (both datasets): "adj., m. et fem." … "Substantive sumitur" — print itself licenses **both** the adjective and the substantive use. | NO — print confirms the ambiguity is real; only the (verse-final, cut-off) clause could decide |
| 8 | **ወርዱ** (2M 20:13) | Leslau CDG s.v. ወርድ | Print's ወርድ is a different word: 'rosa' (i.q. Arabic *ward*, 3 Reg 6 var.); CSV n6565 adds ወረድ 'latitudo, width'. Dillmann 1865 has **no noun ወርድ 'youth'** — that sense is post-Dillmann (Leslau). The verb paradigm (ወረደ, full entry) was already in hand. | NO — witness remains Leslau |
| 9 | **መቃጽሐ** (2M 15:21) | printed Dillmann s.v. መጽሐፍ | መጽሐፍ full entry in both (TEI 3,145 / CSV 3,491); the string መቃጽሐ / ቃጽሐ occurs **nowhere** in either dataset. No metathesized variant is attested in print. | NO |
| 10 | **ለአብድንቲነ** (2M 19:7) | printed Dillmann s.v. አብድንት | ዐብድ occurs **zero times** in the entire print transcription and CSV — Dillmann's 'servant' is ገብር; ዐብድ is not a Dillmann word. The only print አብድንት is the plural of በድን 'corpse' ("Pl. አብድንት: corpus mortuum… cadaver", Kuf. citation), which points *away* from the guessed 'our servants' parse. | NO — print evidence weakens the standing guess |
| 11 | **መሀርኮሙ** (2M 14:28) | printed Dillmann s.v. መሐር / መሀረ | መሀረ full entry in both (CSV n1041, 2,181 chars, is the longer, with supplement tail): verb 'docere' with infinitives ምህሮት etc., but **no agent noun መሐር 'teacher'** as a lemma in 1865. | NO — the 'your teachers' noun parse is not print-attested |
| 12 | **ወተአገሉ / ወተዓገልዎሙ** (2M 1:11; 6:8) | printed Dillmann s.v. ተዓገለ | ተዓገለ occurs 0 times in the TEI texts (3 CSV rows mention it, none as its entry). No ተዓገለ entry in print. | NO |
| 13 | **ወተጸርዓ** (2M 10:20) | printed Dillmann s.v. ተፀርዓ | ተፀርዓ absent from both datasets; ጸርዐ in TEI is a 48-char cross-reference stub. No print witness for a ተ- stem 'the law was…' reading. | NO |
| 14 | **ታነውህ** (1M 36:4) | printed Dillmann s.v. ታነቅህ / ነውሀ | ነውሀ absent from both datasets; ነቅሀ (full entry, both) is 'evigilare, awake' — a different root, irrelevant to the 'lengthen/stretch' guess. | NO |
| 15 | **ትክላዕ** (2M 14:30) | printed Dillmann s.v. ክላዕ / ትክላዕ | ከልዐ full entry in both (TEI 423 / CSV 419): Subj. ይክላዕ, only 'exuere, detrahere — strip off clothes/shoes/bonds'. No fruit-bearing sense; the entry's cross-reference to ቀልዐ leads to 'uncover/strip a covering' (see §3), still not 'bear fruit'. | NO — print closes the lexicon route for this guess |
| 16 | **በቈለት** (1M 8:27) | printed Dillmann s.v. ቈለት | No lemma ቈለተ/ቈለት in either dataset. | NO |
| 17 | **በፆሕብ** (1M 29:1) | printed Dillmann s.v. ፆሕብ | ጸሕብ/ፆሕብ absent from both datasets entirely. The mortar/brickwork word is not in Dillmann 1865. | NO |
| 18 | **ምዕዎሙ** (2M 3:29) | printed Dillmann s.v. ምዕዎ | ምዕወ absent from both datasets. | NO |
| 19 | **አዕሚረክሙ** (2M 21:19) | printed Dillmann s.v. ዕሚረ | ዕሚር / ዐመረ absent from both datasets (Ge'ez 'know' is አእመረ; ዕሚረ has no Dillmann witness). | NO |
| 20 | **ወአውግረ** (1M 27:1) | printed Dillmann s.v. አውግር | አውግር is not a lemma; its only print habitat is the citation inside ሐረፀ (full in both datasets): Jes 41:15 'ያደክም አድባረ ወየሐርፅ አውግረ (ἁλοήσεις)' — the same citation context our CSV already had. Print adds nothing. | NO |

**Score: 1 clean decision + 1 lexeme settled, of 20.** The pattern is
consistent: where the dossier said "no Dillmann signal of any kind", the full
print text confirms the absence — these are post-Dillmann or non-Dillmann
words, and their witness is Leslau CDG, exactly as the alternative witness
named. Where a signal existed, our CSV usually already carried the full entry.

## 3. Truncation tests — where the full text beats our CSV (5 checks)

| Entry | CSV state | Full (TEI/print) text | Consequence |
|---|---|---|---|
| **ቀልዐ I** | n3216 is a 40-char stub: "inus. scil. קָלַע … funda projicere" (the *sling* homonym's note) | 706 chars: ቀልዐ I,1 'revelare, retegere, aperire, detrahere vel exuere velamen, vestem' with citations (Sx. Ter 16; Chrys. Ta. 15; Lit. 172,1…). The main homonym's text is **missing from our CSV**. | Any residue form parsed onto ቀልዐ I was effectively unwitnessed in our data. Recovered text now available. (It does not rescue ትክላዕ — 'uncover' still doesn't fit the fig tree — but it repairs the entry.) |
| **ቅኔ** | split into n3516 'cantus modulatus' (138) + n3522 'servitus' (733, ends mid-entry at "Kid. 18") | One entry, 1,247 chars: after 'servitus, ministerium' it continues with ቅንየት/ቅኔት 'dominatio, dominium, possessio' and a second 'servitus, δουλεία' section (Esth. 7,4; Ex. 6,6…). | ~514 chars — the whole 'possession/dominion' sense-block — absent from our CSV. |
| **ዕፍረት** | n7437, 725 chars, ends at the Herm. citation | 1,041 chars; the tail (ልሳነ ዕፍረት as Paul's epithet, with a modern note) is cut in our CSV. | Modest recovery. |
| **ሆሄ** (reverse test) | n2, full 1,184 chars | TEI file is an 18-char stub "{vid. col. 1}" | Our CSV is the *fuller* source here — the 2019 TEI snapshot is not uniformly superior. Diffing must run both directions. |
| **ስሕተ** (reverse test) | n2491, 2,202 chars | TEI 1,804 chars | CSV again longer (later DillmannData state, supplement material merged). |

Plus the structural find: **257 TEI headwords absent from our CSV** (many are
homonym splits — ቀልዐII, ገደለII, ነገድII… — whose CSV rows are stubs or
missing) and **1,221 CSV headwords absent from the 2019 TEI** (our CSV is the
newer extraction overall). Only 17 matched headwords differ by ≥50 chars in
TEI's favour — truncation in our CSV is real but narrow.

## 4. Verdict — decidability of the 609-form residue, and a pipeline

**How much of the residue can printed Dillmann plausibly decide?**
The R3A dossier names "printed Dillmann" 200 times — but almost always as a
formulaic alternative ("printed Dillmann *or Leslau CDG* s.v. X"), i.e. as a
placeholder for "a fuller lexicon", not as a diagnosis that Dillmann has the
word. The test above shows what that placeholder is worth: of 20 such items,
print decided 1, settled 1 lexeme, actively weakened 2 standing guesses
(አብድንት, መሀርኮሙ), and confirmed absence for the rest. Extrapolating, and
adding the supplement-harvest cases (§3-type recoveries and the 257 dropped
lemmas, any of which may host a residue stem):

- **Plausibly decidable from the printed lexicon full text: ~2–5% of the
  609 forms (order of 10–30 forms)** — chiefly items whose s.v. entry is one
  of the truncated/dropped ones, and plural/derivative attestations (like
  ሰገላት) that earlier passes mis-graded as unwitnessed.
- The bulk of the residue is **not** a Dillmann problem: post-1865 or
  non-Dillmann vocabulary (Leslau CDG territory — the SPL purchase request
  remains the key that fits), garbled/split forms, and items whose missing
  witness is a printed edition of the *Meqabyan text itself* (ኃው, እሰ, ሐተ,
  አስሕቶ — a different book from the lexicon).

**A working pipeline, honestly scoped:**

1. **Merge, don't re-OCR.** Download the FDR xar (done in this pass; md5
   verified), unpack the TEI, and diff it against our CSV per lemma in both
   directions. Harvest into a supplement table: the 257 TEI-only lemmas, the
   17+ materially truncated entries (ቀልዐ I, ቅኔ, ዕፍረት pattern), keeping
   CSV where CSV is fuller (ሆሄ, ስሕተ pattern). One-time job; the index built
   for this pass is saved as `tei_index.json` beside this file.
2. **Re-run only the affected residue items** — those whose recorded stem or
   s.v. target touches a changed entry — against their occurrences, under the
   standing grading discipline. Expected yield per §2: small, real, cheap.
3. **Spot-check the transcription against the page images** for a few
   high-value roots where both datasets agree on absence (ሐተ, ዐብድ): the
   transcription is a 2019 snapshot of one scan; a dropped lemma would be
   invisible to every text route. IA serves per-leaf images (leaf ≈
   column ÷ 2 + front-matter offset); this is a *visual* check of one or two
   columns, not a bulk process.
4. **OCR expectations, stated plainly:** the IA OCR (tesseract 5, Amharic
   model) is serviceable for the Latin apparatus but unreliable for 1865
   Ethiopic type — headwords are Ethiopic script with Latin glosses, so
   raw-OCR searching mis-fires exactly where it matters. The TraCES TEI
   (human-elaborated from that scan) already supersedes raw OCR for the
   lexicon body; OCR of page images should be a last resort for individual
   columns, with a human reading the image. There is no bulk-OCR shortcut
   past the transcription.

**Bottom line:** expanding the canon to the printed Dillmann is worth doing
once, cheaply, as a data merge (§4.1–4.2) — it repairs real extraction damage
and decided the day's clearest fork (ሠገላቲሆሙ). It is not the door the
residue is waiting behind. That door is still Leslau.

---

*Sources checked from here, 2026-12-20: IA item `lexiconlinguaeae00dilluoft`
(details + download listing; djvu.txt fetch timed out at 5.2 MB — listed and
public, not fetched); HathiTrust record 000987123 (UC copy, Full view);
Google Books `swI2AQAAMAAJ` (full view); FDR records 131/702 (xar downloaded,
md5 `055859d251573a9bf5a5a55810d7b000` verified); Beta maṣāḥǝft app
unreachable; tau.ac.il Ha-Cohen page now only redirects to Beta maṣāḥǝft.
Supporting files beside this dossier: `tei_index.json`, `test_out.txt`,
`entries_out.txt`. No DB writes were made.*
