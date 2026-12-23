# Ascension of Isaiah ingest — slot 97 — Tier 4 English pattern — 2026-12-22

Kit's ruling (Bible project chat, 2026-12-22 ~21:06 PT): "Ascension:
English-pattern at 97 on Charles 1900, like Peter." This package is
**STAGED only** — a candidate for admission. No live-DB writes, no repo
changes, no production. Audit basis:
`CORPUS_EXPANSION_QUEUE2_2026-12-22.md` §A2 and the Tier 4 dossier
(`bible-project/acquisition/tier4-early-church.md` §2).

## Headline numbers

- **Book 97, 'Ascension of Isaiah'** (name_he: ዕርገተ ኢሳይያስ, from the
  Ge'ez title in LIT1671Isaiah.xml).
- **296 verses** on Charles's printed chapter/verse grid, 11 chapters.
- **8,482 English tokens** in `kjv_words` shape, `strongs` NULL throughout.
- Staging DB: `~/workspace/ascension-ingest-work/bible_v2_ascisaiah_staging.db`
  (634,728,448 bytes, md5 `8f6af0cd5346dd139b2e558dd4ab5a3b`) — a copy of
  the live DB plus this book. Live DB verified untouched (79 books,
  38,874 verses, 991,323 kjv_words, no book 97).
- New rows: verse_id **38,875–39,170**, kjv_word_id **991,324–999,805**.
- Gates: FK violations 176,042 before and after (the known live
  baseline — the new rows add none); `quick_check` ok; 0 zero-token
  verses; 0 duplicate (chapter, verse); 0 non-NULL strongs in new rows.
  Independent read-back: all 296 verses' token streams reproduce the
  cleaned verse texts exactly (0 mismatches).

## Source verification

- **Edition.** R. H. Charles, *The Ascension of Isaiah* (London: Adam
  and Charles Black, 1900). Title page as printed: "THE ASCENSION OF
  ISAIAH — TRANSLATED FROM THE ETHIOPIC VERSION, WHICH, TOGETHER WITH
  THE NEW GREEK FRAGMENT, THE LATIN VERSIONS AND THE LATIN TRANSLATION
  OF THE SLAVONIC, IS HERE PUBLISHED IN FULL — EDITED WITH
  INTRODUCTION, NOTES, AND INDICES BY R. H. CHARLES, D.D., PROFESSOR
  OF BIBLICAL GREEK, TRINITY COLLEGE, DUBLIN — LONDON, ADAM AND
  CHARLES BLACK, 1900."
- **File in hand.** `bible-project/sources/ascension-isaiah/ascension-of-isaiah_charles1900.txt`
  (422,742 bytes) + `PROVENANCE.md`: raw djvu OCR of the complete
  edition, Internet Archive id `cu31924014590529` (Cornell copy),
  downloaded 2026-12-06. Public domain (1900; Charles d. 1931).
- **Completeness against the volume's own contents.** Contents page:
  Introduction xi–lxxiv; **Translation and Notes pp. 1–82**; Ethiopic
  Version pp. 83–139; Greek text, Latin versions, Latin translation of
  the Slavonic, appendix, Greek Legend, indices. The ingest covers the
  whole Translation (pp. 1–82): the Martyrdom (chs. 1–5), the
  Testament-of-Hezekiah material inside chs. 3–4, and the Vision
  (chs. 6–11) — all 11 chapters present, ending at XI.43 with the
  colophon "Here endeth the vision of Isaiah the prophet with his
  ascension" (excluded from the verses; it is not a verse).
- **The APOT II "Martyrdom of Isaiah" was NOT used** — it covers
  chs. 1–5 material only and is not a substitute for the whole book
  (Tier 4 dossier §2).

## Grid and token counts (Charles's printed numbering)

| Ch | Verses | Tokens | | Ch | Verses | Tokens |
|----|--------|--------|-|----|--------|--------|
| I | 13 | 473 | | VII | 37 | 1,212 |
| II | 16 | 557 | | VIII | 28 | 672 |
| III | 31 | 898 | | IX | 42 | 1,084 |
| IV | 22 | 809 | | X | 31 | 868 |
| V | 16 | 381 | | XI | 43 | 980 |
| VI | 17 | 548 | | **Total** | **296** | **8,482** |

Numbering notes — Charles 1900's verse divisions govern, and they are
not identical to some modern editions':

- **VIII has 28 verses and IX has 42** in Charles's printing (the
  markers 27./28. on p. 59 and 37.–42. on pp. 66–67 are printed verse
  numbers in the translation block, verified on the page). Early
  working estimates of IX = 36 came from the running heads, which lag
  the text; the printed markers are the authority.
- **XI has 43 verses**: vv. 42–43 ("And all these things Hezekiah
  delivered to Manasseh in the twenty-sixth year. / But Manasseh did
  not remember them…") are numbered verses in Charles, on p. 82.
- **IX.12/13** is printed as one paragraph headed "12,13.". The split
  was made at "Nevertheless" (v. 12 ends "…who will be called
  Christ."; v. 13 begins "Nevertheless they see and know whose will
  be thrones…") — the standard division, and Charles's own running
  heads treat 13 as a separate unit. Judgment call, recorded here.
- **XI.21 reads "…rise again and remain days."** — verified against
  the printed page (p. 78): Charles prints no numeral in the text
  (the 545 days are a variant he discusses in the notes). Kept as
  printed. Likewise the ellipsis ending III.5 is Charles's own
  (E is defective there) and is kept.

## Method

1. **Extraction.** The in-hand file is raw djvu OCR of the whole
  volume (introduction, Ethiopic text, versions, indices), unusable
  as-is. The same IA item's djvu XML (word coordinates) was fetched
  and the Translation pages (printed pp. 1–82 = scans 80–161) were
  extracted line-by-line: each page's large-type translation block
  was separated from the small-type notes by median word height,
  margin cross-reference fragments were removed by a per-page
  text-band filter (line-initial verse numbers exempt), running
  heads and the part-title on p. 42 were excluded, and the Vision's
  title-block verse (VI.1, printed at the foot of p. 42) was restored
  by hand from the word dump. Scripts: `extract3.py`, `patch_vi1.py`,
  `assemble.py` in `~/workspace/ascension-ingest-work/`.
2. **Segmentation** (`segment_final.py`). Chapter starts found on
  Charles's printed markers; verses split sequentially on the printed
  numbers. **16 marker repairs**, each asserted to match exactly once:
  OCR garbles of printed numbers ('g.' for 9. ×5, 'zo,' VII.10, 'ig.'
  VIII.19, 'iz.' X.11, 'jo.' IX.30, '1o/io' X.10 area, a misread '13.'
  for III.11, the dash-prefixed II.16, the doubled V.15 marker, the
  colon-printed IX.39, the ellipsis after XI.40, and the IX.12/13
  combined heading). After repairs the grid closed with **zero
  missing markers and zero empty verses**.
3. **Dropped-line audit.** A verse-final dangling-word scan of all
  296 verses found exactly one truncated verse: VI.17 ended "…taken
  from him and he" — its final line ("became as one dead.") had been
  cut by the extractor because the short line's word height measured
  under the type threshold. Restored from the page (`patch_p46.py`);
  the same scan pattern was checked on every page's cut line (the
  only other candidates were a Latin note line, p. 9, and a
  commentary line, p. 35 — both correctly excluded).
4. **Text cleanup** (`clean_verses.py`). **67 verse-level OCR repairs
  + 1 global**, each asserted once. Seven readings were verified
  against the printed page images (IA scans): I.6 "Jôsâb … standing
  by" (p. 5); II.4 "Matanbûchûs", II.5 "increased / the righteous",
  II.6 "book of the Kings" (p. 11); II.15 "Jâlerjâs of Mount †Joel†"
  (p. 15); II.16 "†Aguarôn†" (p. 16); VI.17 "†Îjôaqêm … †sweet smell†"
  (p. 46). The rest are unambiguous letter-level garbles (dropped
  pronoun "I" ×4, fused words, 'T'-for-'I' artifacts, stray glyphs
  from Charles's apparatus marks). The name "Jésib" (OCR) was
  normalized to Charles's printed "Jôsâb" (×4). One name-form is left
  as OCR'd and flagged: V.3 "Mechémbéchtis" (unverified against the
  page; a single token).
5. **Editorial-marks policy (decided, not silent).** Charles's
  apparatus signs are part of his printed presentation: `*…*`
  emendations, `+…+` / † corruption marks, `[…]` interpolations,
  `(…)` supplied words. The verse texts retain them as printed; the
  corpus tokenizer strips them as punctuation, exactly as it strips
  all punctuation in the existing `kjv_words` layer (verified against
  the live corpus: punctuation-bearing tokens are vanishingly rare
  there). Nothing was silently removed from the text itself.
6. **Tokenization** follows the Tier 4 staging pattern (cf. the
  Apocalypse of Peter build): whitespace split, edge punctuation and
  apparatus marks stripped, token must contain a letter, `kjv_pos`
  sequential per verse, `strongs` NULL. **Defect found and fixed
  during verification:** the first build's strip-set string contained
  a literal letter 't' (a `\\t` escape error), which shaved edge t's
  off tokens ("the" → "he"). The independent read-back caught it; the
  strip set was corrected, the staging DB rebuilt from scratch, and
  the re-verification passed 296/296. (The same escape error is
  present in the parallel Apocalypse of Peter staging script — see
  the handoff note; that file is not this package's to touch.)

## Spot-reads (end-to-end against the printed page)

- **I.1** (p. 1): "And it came to pass in the twenty-sixth year of
  the reign of Hezekiah king of Judah that he called Manasseh his
  son. Now he was his only one." — exact; the margin note "i. 1, 2a =
  Martyrdom of Isaiah" correctly excluded.
- **I.2** and the II.13–16 passage (pp. 15–16 images) match the
  cleaned text, including the parenthetical "(And he was)".
- **IX.1** (Vision, p. 59): "And he took me into the air of the
  seventh heaven, and moreover I heard a voice saying: 'How far will
  he ascend that dwelleth in the flesh?' and I feared and trembled."
  — exact.
- **XI.19–23** (p. 78 image) match, including XI.21 as printed
  (above) and XI.22 ending "and ascended".

## The Ge'ez position (for the record — not part of this ingest)

- The Beta maṣāḥǝft clone's `LIT1671Isaiah.xml` (ዕርገተ፡ ኢሳይያስ፡ ነቢይ,
  "Ascension of Isaiah the Prophet"; digitized 1995 by Michal
  Jerabek, converted to Unicode by Ran HaCohen; CC BY-SA 4.0 file,
  Jerabek noncommercial note on the text) holds **the Martyrdom only
  (chs. 1–5)**: 5 section divs, 2,998 whitespace tokens including the
  Ge'ez word-separator ፡ (≈1,499 lexical tokens). It was **not**
  mixed into this ingest, per Kit's ruling.
- The Vision's Ge'ez (chs. 6–11) exists only in print: Dillmann,
  *Ascensio Isaiae Aethiopice et Latine* (1877), and the Ethiopic
  text printed in Charles 1900 itself (pp. 83–139) — scans only,
  which under the project's standing rule is not a parse source
  (Ethiopic OCR measured at zero on the Enoch check).
- **Supplement possibility, recorded and nothing more:** if a
  machine-readable Ethiopic text of the whole work is ever acquired
  (or the Martyrdom is admitted on its own), the Martyrdom in hand
  could be parsed and attached as the original-language witness for
  chs. 1–5 against this book's Charles grid, the way the Enoch and
  Jubilees Ge'ez layers sit beside their Charles English. No action
  taken or queued by this package.

## Admission-ready summary

Book 97 is staged and fully gated: source verified (Charles 1900,
complete, PD), grid = Charles's own numbering (296 verses / 11
chapters), 8,482 tokens, all staging gates green, live DB untouched.
Admission itself — merging this staging copy into the live corpus —
is Kit's word, as with Enoch/Jubilees. Follow-ons after admission
would mirror the 91/92 pattern (reader wiring for the new book;
embeddings), none of which is started here.

Work files: `~/workspace/ascension-ingest-work/` (extraction and
build scripts, `verses_clean.json` / `verses_clean.txt`,
`build_report.json`, page-image crops used for verification).
