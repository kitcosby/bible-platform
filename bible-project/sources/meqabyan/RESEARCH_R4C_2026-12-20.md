# Research Round 4, Pass C — Other lexica and textual witnesses

Date: 2026-12-20 (executed ~18:15–18:45 PT). Read-only; no DB writes.
Scope: scout and live-test candidate authorities beyond the Dillmann CSV
extraction, against the residue of **609 forms / 649 tokens** (97.1% glossed).
Kit's source rule applies throughout: public-domain / openly licensed only;
Beta maṣāḥǝft CC BY-SA 4.0 admitted; DillmannData CC BY-SA-NC 4.0 travels
with derivatives.

Residue by route (live census, this pass): unresolved 279/308 tok,
segmentation 134/135, kit_ruling_variant 68/70, fold_canon 42/45,
canon_stem 33/35, dillmann_body_ambiguous 23/26, artifact_split 11/11,
dillmann_headword_ambiguous 6/6, fold_ambiguous 5/5,
kit_ruling_segmentation 4/4, name 3/3, dillmann_body 1/1.

## Baseline fact established first: what the Dillmann CSV does NOT contain

Checked against `tables/dillmann/dillmann_entries.csv` (13,731 rows) in this
pass. The following held stems are **absent from the CSV entirely** — no
headword, no variant: ጠናፈ, ጸናፈ, ሜጠወ, ጽልሐ, ዓጣሌ, አናኵዕ, እብል. Any source that
merely republishes Dillmann cannot decide these; they need Leslau, a
manuscript reading, or a cognate witness. Conversely አመከረ **is** in the CSV
(n1439: "II,2 explorare, examinare, probare, experimento probare") — the
root is attested; what blocks አመክሮ (3M 7:2) is the verse's reading/syntax,
not the lexicon. And ዋሲ's CSV entry (n11018, headword "ዋሲ፡ ጋሲ") reads
"terminus Aethiopiae (Lud. e N.T. rom. f. 100b)" — Dillmann took the gloss
from Ludolf outright; n11178 ጋሲ is a bare cross-reference back to it. The
CSV's `latin_gloss` field is also visibly truncated on long entries
(n1439 ends mid-phrase), so full entry bodies are a real, if modest, gain
(see §3).

---

## 1. Ludolf, *Lexicon Aethiopico-Latinum* (1699) — public domain

**Identity.** Hiob Ludolf's Ethiopic–Latin lexicon (1st ed. 1661; 2nd ed.
1699), the pre-Dillmann standard. Dillmann cites it constantly ("Lud."),
and at least one residue gloss descends from it (ዋሲ, above).

**Access / license.** Digitized and verified on the Internet Archive:
item `bub_gb_29TgaaiSy24C` (Google Books scan), **Public Domain Mark 1.0**,
406 pp, ABBYY FineReader OCR, with FULL TEXT / EPUB / DAISY download
options listed. Also a free Google Play Books ebook of the same scan.

**Test results.**
- Item-level verification: PASS (identity, PD status, OCR availability all
  confirmed from the item's own metadata).
- The ዋሲ chain is documented from our own CSV (above): the live gloss
  "border (of Ethiopia)" at 2M 4:18 is Ludolf's, transmitted by Dillmann
  from a note on a Romans manuscript folio — i.e., Ludolf has already been
  load-bearing in this layer once, and that gloss is precisely the one
  under suspicion (the form occurs 0× elsewhere in the canon counts; the
  "the Levite Wasi" name reading is context-only).
- A direct headword lookup inside the 1699 OCR text was **not executed**:
  the fetch tools could not surface a verbatim file URL from the item page,
  and Ethiopic OCR on 1699 type is unreliable for headword search in any
  case (an independent scan-register source notes Ge'ez OCR in archive.org
  text layers is "mostly unusable"). The practical route is Ludolf's Latin
  index ("index latinus copiosissimus"): download the FULL TEXT file and
  grep the Latin side. This is a download-and-grep follow-up, not done here.

**Plausible slice of the 609.** Small: ~2–5 forms, mostly corroboration.
Ludolf can confirm or kill ghost entries Dillmann inherited, but where
Ludolf and a manuscript disagree, the manuscript outranks him (ዋሲ is the
test case, and even there §4 is the decider).

## 2. TraCES lexical resources — and Mermru, its usable English surface

**Identity.** TraCES (Hamburg, ERC 2014–2019) retyped Dillmann's lexicon
into TEI (Bausi/Ellwardt), each lemma with a unique ID, and — per the
project's own publications — **significantly enlarged the word list with
lemmata not in Dillmann**, drawn from the corpus texts it processed and
from other dictionaries/indices. A morphological parser validates against
it. This is the same TEI tradition our layer's TraCES tails derive from.

**Access / license.** The lexicon app lives at betamasaheft.eu/Dillmann —
**unreachable from this environment** (fetch failed 2026-12-20 with a
network error, no HTTP status; consistent with every earlier pass — not
retried through other endpoints). Open routes that do exist: the
TraCES-Lexicon GitHub repository (parser code, source tables, XML format;
described on the Alpheios project page, alpheios.net/pages/traces/), and
the annotated corpus (~100 MB) publicly downloadable in Ge'ez Text Archive
/ TEI / ANNIS formats.

**Mermru (mermru.com/dictionary)** — the live, testable surface of this
data: a Ge'ez–English dictionary built on the TraCES TEI, Dillmann's Latin
senses translated into structured English, entries linked to a
Ge'ez–English parallel corpus. **Live test executed:** the front page and
one full entry were fetched successfully 2026-12-20. Entry format verified:
headword + root, POS, numbered English senses, Ge'ez example citations
(e.g. መጕረጽ (ግ), noun: "instrument for scratching, scraper; hooked claw,
talon", with a corpus citation). The dictionary was announced 2026-12-03
as extracted from "the TraCES structured edition of Dillmann's lexicon."
License: not stated on the pages fetched — treat as a reading/verification
aid, not a citable source of record, until its terms are checked.

**Test results against residue items.** Per-word lookups for the held
stems (ጠናፈ, ሜጠወ, አመከረ) were **not executable** with text-fetch tools:
the dictionary is query-driven (entry URLs are `?q=<word>`), and search
engines have not indexed the relevant entry pages. Whether the
TraCES-enlarged lemma list contains the CSV-absent stems is therefore
**the single cheapest untested question in this round** — it needs one
live-browser session (or a bulk pull of the TraCES tables) with the ~30
named held stems as the query list.

**Plausible slice.** Unknown until swept; bounded by the CSV-absent and
ambiguous sets. If the enlarged lemmata cover even the named held stems,
that is ~10–30 forms at HIGH/MEDIUM; the corpus-citation feature also
upgrades context-only MEDIUMs layer-wide.

## 3. Beta maṣāḥǝft data beyond the web app

**Identity / access.** The Beta maṣāḥǝft project (Hamburg) publishes its
data openly outside the (unreachable) eXist-db app:
- GitHub org **BetaMasaheft** — repos include Dillmann (the app serving the
  Online Lexicon), Manuscripts, Works, Authority files, BetMas, Schema.
  Raw-file access via raw.githubusercontent.com is a verified pattern.
- Hamburg FDR deposits: **BetMasData.zip (291.3 MB, DOI 10.25592/uhhfdm.705,
  v4.0, 2019)** and the TEI data set (DOI 10.25592/uhhfdm.132); the
  university's data note states the data "can be used freely."
- License: CC BY-SA 4.0 (admitted under Kit's rule).
- Works records for Meqabyan: LIT1819Maccab (1M),
  LIT5840SecondEthioMaccabees (2M), LIT5839 (3M), LIT5841EthioMaccabBooks.

**Test results.** Retrievability verified at the level of: org and repo
existence (project documentation), FDR DOIs and file sizes (university
repository pages), and the Works-record structure for our three books.
A full TEI lemma pull was not executed in this pass.

**What it adds over our CSV.** The TEI carries **full Dillmann entry
bodies** — complete sense lists and citations — where our CSV holds a
headword plus a truncated `latin_gloss`. That directly addresses the
dillmann_body_ambiguous (23 forms) and dillmann_headword_ambiguous (6)
routes, and supports segmentation/unresolved items whose stems are in
Dillmann but whose CSV gloss was cut.

**Plausible slice.** ~30 forms directly (the two ambiguous routes + the
1 dillmann_body item), plus evidence support for a further band of
segmentation items. Note the 2019 FDR dump may predate later TraCES
additions (§2).

## 4. Second manuscript witnesses of Meqabyan — the strongest new lever

No critical edition of Meqabyan exists; our base text descends from the
Beta maṣāḥǝft TEI. Four independent witnesses are identified, three of
them openly viewable:

**a) BnF Éthiopien d'Abbadie 55 (BNFabb55).** The only witness Beta
maṣāḥǝft cites for all three books. Digitized on **Gallica,
ark:/12148/btv1b525112698**, 203 pp, IIIF (viewing open; reuse listed as
restricted). Folio loci from the Beta maṣāḥǝft record: 1M
ff.178rc–191rb, 2M ff.191rb–199rb, 3M ff.199rb–202v — so **3M 7:2
(አመክሮ) falls within a page or two of f.199rb**. Caution: if our TEI base
derives from this very manuscript, it is not an independent witness;
(b)–(d) are.

**b) EMML 515** (Ethiopian Manuscript Microfilm Library; vHMML object
202354). 106 leaves, all three books in one item, dated 1900–1975; the
base manuscript of Clear Text Editions' English translation. Images lack
only 2M 20:1–21:3 — **3M is present, so it covers 3M 7:2**, and it covers
2M 4:18 (ዋሲ). Access: **vHMML, one-time no-cost registration**; the EMML
collection (9,000+ MSS) is fully online in the HMML Reading Room
(announced Jan 2026). Images remain under holding-institution rights —
free viewing, reuse restricted. Viewing suffices for collation.

**c) British Library Or. 506** (18th c., Magdala collection). All three
books, ff.4r–87r; 2M starts f.53r, 3M starts f.75r — so 3M 7:2 sits
roughly ff.82–84. **Digitized and openly viewable** in the BL's digitised
manuscripts viewer (http://www.bl.uk/manuscripts/FullDisplay.aspx?ref=Or_506).
Proof of usability: an independent verse-by-verse study site
(samscripture.com) already quotes Or. 506 folio readings against the
printed text throughout 1M and 3M (e.g. 3M 2 at ff.78r–78v). Sibling BL
witnesses also catalogued: Or. 487, Or. 489, Or. 502, Or. 504, Or. 505.
A 2026 commercial edition (Fifth Estate) used Or. 506 as base with
Or. 502 and Or. 487 compared — the translation itself is © the publisher,
not openly licensed; the manuscripts are what matter.

**d) IES EAP286/1/1/426** (Institute of Ethiopian Studies, Addis Ababa;
late 15th/early 16th c. — the oldest witness). All three books; digitized
under the British Library's Endangered Archives Programme, whose images
are openly accessible. A published edition introduction reports it
preserves a verse at 2M 9:19 missing from all three BL copies — direct
evidence this witness decides real readings.

Also noted: **EMML 652** (1911) covers EMML 515's 2M 20:1–21:3 gap;
**Horovitz 1905** (Zeitschrift für Assyriologie 19) is a partial German
translation of 1M from a now-lost Ge'ez manuscript. Vatican (DigiVatLib:
Barb.or., Borg.et., Cerulli.et., Vat.et.) and Staatsbibliothek Berlin
(335 Ethiopic MSS) hold digitized Ethiopic collections, but **no
Meqabyan codex was specifically identified in either during this pass** —
unverified, not absent.

**Test items this decides.** አመክሮ (3M 7:2): the root is lexically attested
(§0), so a variant reading — or confirmation that all witnesses read the
same — is the decider; three viewable witnesses cover the verse. ዋሲ
(2M 4:18): EMML 515 and Or. 506 both cover it; a reading other than ዋሲ
kills the Ludolf ghost. Beyond these, worn/garbled and
kit_ruling_variant items (68 forms) are exactly the class collation
addresses.

**Plausible slice.** ~20–50 forms — small count, highest value per item:
these are the contested forms no lexicon can settle.

## 5. Cognate lexica (Tigre / Tigrinya / Amharic) — MEDIUM-grade witnesses

**Coulbeaux & Schreiber, *Dictionnaire de la langue tigraï* (1915,
Tigre–French).** Public domain; verified on the Internet Archive (item
`dictionnairedela00coul_0`). Tigre is Ge'ez's closest living relative, and
the dictionary's Latin-script transcription makes its OCR genuinely
searchable (unlike Ethiopic-script scans). Word-level test not executed
(same file-URL constraint as §1); identity and access verified.

**Munziger's *Vocabularium Tigre*.** Appended to the printed Dillmann
(1865), which is fully scanned on the Internet Archive
(`lexiconlinguaeae00dilluoft`) — a Tigre wordlist already inside a volume
we treat as a source, public domain, no new acquisition needed.

**TigrinyaBridge (tigrinya-translator.com).** Free, no sign-up; built-in
dictionary of 19,000+ Tigrinya–English entries plus Tigre support.
Homepage fetched 2026-12-20. The dictionary is an in-app JavaScript tool —
**per-word lookups were not executable with text-fetch tools**; needs a
live-browser session.

**Lexilogos Tigrinya page** (fetched 2026-12-20) is the reliable index to
the PD cognate shelf: Coulbeaux & Schreiber 1915 (above); Cimino,
*Vocabolario italiano-tigrai* (1904); Beurmann & Merx, *Vocabulary of the
Tigré language* (1868); Schreiber, *Manuel de la langue tigraï* (1887);
Zecarias, *Tigrigna-English dictionary* (2007, via web.archive.org — the
Wayback capture returned 403 to the fetcher in this pass; not retried).

**Kane, *Amharic-English Dictionary* (1990).** Copyrighted (Harrassowitz).
Google Books shows no/limited preview; a Scribd upload exists but is an
**unauthorized copy — not an openly licensed route, excluded under Kit's
rule**. Used print ~US$93. No open access route verified.

**Plausible slice.** Cognate senses witness at MEDIUM under the project's
discipline. For unresolved stems with living Tigre/Tigrinya cognates,
~30–80 forms could reach MEDIUM; they do not produce HIGHs alone.

## 6. Other resources checked

- **Ran Ha-Cohen's tau.ac.il Dillmann page** — effectively dead as an
  independent source: fetched 2026-12-20, it now only links onward to
  betamasaheft.eu.
- **Printed Dillmann (1865) full scan** (Internet Archive,
  `lexiconlinguaeae00dilluoft`) — full entry bodies (vs our truncated CSV)
  plus the Munziger Tigre appendix (§5). Public domain. Same content class
  as §3's TEI, in page-image form.
- **biniama/ethiopic-bible-data** (GitHub, Apache-2.0) — verified: 66
  books only (Protestant canon), **no Meqabyan**. Dead end, checked and
  closed.
- **A 2026 CC0 English Meqabyan rendering** exists on archive.org
  (`three-books-of-meqabyan-cc0-translation`) but was translated **from
  Amharic**, with no Ge'ez critical base — not a witness for Ge'ez
  readings. (Also confirms: no public-domain English Meqabyan translation
  exists; Clear Text Editions' 2026 translation is © CTE.)
- **Glosbe** — no substantive Ge'ez dictionary pair found.
- **Leslau, *Comparative Dictionary of Ge'ez*** — appears on Scribd
  (unauthorized) and as a 178-of-813-page Google Books preview; copyrighted,
  not openly licensed. The sanctioned route remains the pending Spokane
  Public Library purchase suggestion (submitted 2026-12-19); an ILL request
  is the open fallback. Leslau remains the named missing witness for the
  largest single slice: the 25-item RR2 hold list, R3A's blocked items
  naming "Leslau s.v. stem," and the CSV-absent stems of §0 — plausibly
  **60–120 forms**, more than any source in this pass.

## Ranked summary

| Rank | Source | Status | Plausible slice of 609 |
|---|---|---|---|
| 1 | MS witnesses: BL Or. 506 (open), d'Abbadie 55 (Gallica IIIF), EMML 515 (vHMML free reg.), EAP286/1/1/426 (open) | Verified, viewable | ~20–50 forms, highest value (አመክሮ, ዋሲ, variants) |
| 2 | Beta maṣāḥǝft TEI / FDR dumps (full Dillmann bodies) | Verified retrievable, CC BY-SA 4.0 | ~30 forms direct + segmentation support |
| 3 | TraCES-enlarged lexicon via Mermru | Live, structure-tested; word-level sweep untested | Unknown; ~10–30 if enlarged lemmata cover held stems |
| 4 | Cognate lexica: Coulbeaux Tigre 1915 (PD), Munziger in Dillmann print, TigrinyaBridge | Verified; word tests need download/browser | ~30–80 forms at MEDIUM |
| 5 | Ludolf 1699 (PD) | Item verified; headword test = download + Latin-index grep | ~2–5 forms, corroboration |
| — | Leslau CDG (not open; SPL request pending) | Still the biggest single lever | ~60–120 forms |

Realistic combined yield of everything openly reachable today:
roughly 100–200 of the 609 forms. The remainder is the source-boundary
core: stems attested nowhere we can openly read, decidable only by
Leslau, by manuscript collation at scale, or by Kit ruling.

**Recommended next tests (cheap first):** (1) one live-browser session
running the ~30 named held stems through Mermru and TigrinyaBridge;
(2) pull the Beta maṣāḥǝft TEI Dillmann data and diff entry bodies against
the CSV for the 30 ambiguous-route forms; (3) collate 3M 7:2 and 2M 4:18
in Or. 506 (open viewer) — two verses that decide አመክሮ and ዋሲ;
(4) download Ludolf's FULL TEXT and grep the Latin index for the ghost
entries Dillmann cites.
