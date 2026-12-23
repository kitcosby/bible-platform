# 4 Baruch parse (Queue 2, Q2-1, corpus slot 101) — 2026-12-22

**Status: PARSED AND STAGED. Not promoted.** All writes went to a
staging copy (`~/workspace/4baruch-parse-work/bible_v2_4baruch_staging.db`);
the live corpus was verified untouched after the build (79 books,
38,874 verses, no book 101). Admission is a separate step.

Authority: Kit's rulings 2026-12-22 ~20:59 PT (slots past 100
approved — "that was a rough target"; 4 Baruch English per the
audit's recommendation = Harris 1889; the book parses first in
Queue 2). Queue: `CORPUS_EXPANSION_QUEUE2_2026-12-22.md` §A1.
**One element of that ruling could not be executed as stated —
the Harris English layer — because the premise was factually
wrong; see "English" below. The parse was staged without English,
per the fallback, and the discrepancy is stated plainly, not
papered over.**

## Sources (verified from the files themselves)

- **Ge'ez:** `sources/meqabyan/work/betamasaheft-works/2001-3000/LIT2167Parali.xml`,
  edition div `MJer` ("The Rest of the Words of Baruch", ተረፈ ነገር
  ዘባሮክ). Header: digitized 1995 by Michal Jerabek, Prague,
  "Library of Ethiopic Texts"; converted to Unicode by Ran HaCohen.
  CC BY-SA 4.0; header also carries Jerabek's 1995 noncommercial-use
  note. 9 chapter divs, no `<l>` verse lines. Markup quirk: the
  chapter divs for chs. 4–9 are nested inside ch. 3's div; each
  chapter's own text is its `<ab>` child (the parse reads the `<ab>`
  only, dropping the ክፍል N `<label>`, as Enoch's build did).
- **Grid scaffold:** the verse-divided Dillmann text at Book of
  Scribes, https://bookofscribes.app/039-4Bar.html (see
  `4baruch-parse-work/sources/PROVENANCE.md`).
- **Harris 1889:** IA item `restofwordsofbar00harruoft`, djvu text
  acquired and title-page-verified (Clay, 1889, J. Rendel Harris) —
  used for the versification cross-check and edition evidence only.

## Audit flags — resolutions

**Flag 1 — the file never names its printed base edition.
RESOLVED (on convergent external evidence): the base text is
Dillmann, *Chrestomathia Aethiopica* (Leipzig 1866), pp. 1–15.**
The TEI header names only the digitizers. Three independent
witnesses converge: (i) Harris 1889, "Authorities for the Text":
"In the year 1866 Dillmann published the Ethiopic version of the
Christian Baruch from several Mss." in "the Ethiopic Chrestomathy"
— the only printed Ethiopic edition then or in 1995; (ii) Charles,
*Apocalypse of Baruch* (1896), introduction: "The Ethiopic Version
was edited from three MSS. by Dillmann in his Chrestomathia
aethiopica in 1866"; (iii) the Book of Scribes provenance note for
this very typing: "Source: A. Dillmann, Chrestomathia Aethiopica
(Leipzig 1866), pp. 1–15 'Liber Baruch'… the typing by M. Jerabek /
R. HaCohen", with page images `Baruch1-15.png` (15 pages = Dillmann
pp. 1–15). One honest caveat: the TEI carries the typing
*unproofread* — the Book of Scribes proofread against the scans
found 58 corrections; measured here, the TEI token stream differs
from the proofread Dillmann at 128 of 2,730 token positions
(4.7%), every one logged in the divergence CSV. The staged text is
therefore the Jerabek/Ran typing of Dillmann 1866, not a
scan-verified Dillmann.

**Flag 2 — "the Hamburg text lacks chapter 3 entirely."
RESOLVED against the claim: ch. 3 is present, populated, and is
the standard ch. 3.** The claim is the Book of Scribes note about
the LIT2167 church text (their page prints the Dillmann text with
the Hamburg TEI "kept beside each verse for comparison"). Measured
in the clone's file, ch. 3's `<ab>` carries 277 tokens whose content
is exactly Greek ch. 3 — the sixth hour of the night (continuing
ch. 2's closing appointment verbatim), the angels with torches of
fire on the city wall, the vessels of the service committed to the
earth, Abemelek sent for figs — and it matches, verse by verse, the
Dillmann ch. 3 printed on the same Book of Scribes page (96.0%
token-identical under the grid alignment below). The likeliest
origin of the claim is the file's own markup: with chs. 4–9 nested
inside ch. 3's div, any extraction that reads chapter divs naively
mangles or drops ch. 3. Logged here so the claim is answered, not
repeated.

## Verse grid — derivation

The TEI has chapter blocks only, and — unlike Enoch — there is no
second Ge'ez edition with verse lines in hand to scaffold against.
The grid therefore follows the queue's stated standard, the
Ceriani/Harris chapter/verse division from the Greek, by the Enoch
method with a different scaffold: the Book of Scribes text is the
*same typing* of the *same edition* (Dillmann 1866), proofread and
divided into verses "made to follow the Greek". Per chapter, the
TEI token stream was aligned to the scaffold's verse token streams
(difflib opcodes; equal runs inherit the verse; gaps filled from
the nearest aligned neighbour, preceding preferred). Verse
boundaries are the scaffold's; the token stream is the TEI's own;
divergences logged, never harmonized.

Cross-check against Ceriani/Harris, independent of the scaffold:
Harris prints "The chapters and verses are taken from the text of
Ceriani." The maximum verse number cited in his apparatus, per
chapter, is 11 / 9 / 17 / 11 / 34 / 22 / 32 / 7 / 30 — in every
chapter ≤ the grid count and close to it (the apparatus cites only
verses with variants; final verses often go uncited). Anchor check:
the scaffold's letter passage falls at 6:19–24, exactly where the
Book of Scribes note (from Dillmann's own layout) puts it.

| ch | verses | TEI tokens | scaffold tokens | equal-token ratio |
|---|---|---|---|---|
| 1 | 12 | 156 | 156 | 0.974 |
| 2 | 10 | 138 | 137 | 0.964 |
| 3 | 22 | 277 | 276 | 0.960 |
| 4 | 12 | 165 | 165 | 0.970 |
| 5 | 35 | 489 | 488 | 0.924 |
| 6 | 24 | 331 | 329 | 0.921 |
| 7 | 37 | 530 | 527 | 0.960 |
| 8 | 12 | 174 | 174 | 0.989 |
| 9 | 34 | 470 | 469 | 0.964 |
| **Total** | **198** | **2,730** | **2,721** | — |

- Every one of the 198 grid verses received at least one TEI token
  (no empty verses).
- 87 of 198 verses diverge from the scaffold at token level
  (divergence CSV): 35 single-token substitutions (the proofread
  corrections — ሖ/ሐ orthography, አንዘ/እንዘ, እሰት/እሳት…), the rest
  mostly split/join differences (ወኢ ንደይ vs ወኢንደይ) that shift one
  token across a verse seam (1:8/1:9, 2:9/2:10, 3:10/3:11…).
- The single SUBSTANTIAL flag (3:22, Jaccard 0.4) is a 3-token
  chapter-tail verse where the orthographic variant ወሖረ/ወሐረ
  shifted the seam by one token; both sides read the same sentence
  ("and he went, as he had commanded"). Named here so the flag is
  explained, not buried.

## English — NOT STAGED (the audit's premise was wrong)

Harris 1889 was acquired and verified as the genuine volume
(title page: Clay, 1889; NYPL collation: 64 pp.). **The volume
contains no English translation.** Its contents are the
introduction (pp. 1–47), the revised Greek text (pp. 48–64), and
the critical apparatus — the subtitle is "The Text Revised with an
Introduction". The audit's description of it as "a translation of
the Greek text" is incorrect, and Kit's ruling ("English per the
audit's recommendation = Harris 1889") therefore has nothing to
ingest. No other public-domain English translation was located:
Praetorius 1872 and König 1877 (the translations Harris himself
used for the Ethiopic) are German; Robinson (OTP 1985) and
Kraft–Purintun (1972) are in copyright. Per the standing fallback
the book is staged **Meqabyan-style, Ge'ez only**; `kjv_words` is
untouched, so the FK baseline cannot move. If a PD English text is
ever acquired, it can be aligned to this grid as a later pass.

## Gloss coverage (starting point — no gloss layer built this pass)

Measured against the live `meqabyan_gloss` by exact-form match:

| | forms | tokens |
|---|---|---|
| distinct 4 Baruch forms | 1,402 | 2,730 |
| already glossed | 656 (46.8%) | **1,746 (64.0%)** |
| in layer, unresolved | 2 | 2 |
| not in layer | 744 | 982 (36.0%) |

Higher than Enoch's starting 49.4% — expected: the layer has grown
since (Enoch/Jubilees gloss passes), and 4 Baruch's vocabulary is
less exotic. The gloss pass itself is a separate job.

## Gates (staging copy, all asserted in the build)

- foreign_key_check: **176,042 → 176,042** (no new violations)
- quick_check: **ok**
- books 79 → 80; verses 38,874 → 39,072 (+198); verse_ids
  38,875–39,072; `meqabyan_words` 59,830 → 62,560 (+2,730);
  `kjv_words` unchanged
- Independent read-back: per-chapter verse counts as tabled above;
  token-position contiguity violations 0; zero-token verses 0.
- Live DB verified untouched (79 books / 38,874 verses / no
  book 101).

## Spot read (staging read-back; Ge'ez = TEI tokens; no English layer)

- **1:1** ወኮነ ሶበ ፄወዎሙ ለደቂቀ እስራኤል ንጉሠ ከላዴዎን ነበቦ እግዚአብሔር
  ለኤርምያስ ወይቤሎ ኤርምያስ ኅሩይየ ተንሥእ ወፃእ እምዛቲ ሀገር አንተ ወባሮክ እስመ
  ሀሎኩ ኣማስና እምብዝኀ ኀጢአቶሙ ለእለ ይነብሩ ውስቴታ — "And it came to pass,
  when the king of the Chaldeans took the children of Israel
  captive, that God spoke to Jeremiah…" ✓ (the scaffold's own
  English, for sense-check only)
- **3:9** ወምንተ ትፈቅድ ከመ እግበር ቅድስተ ቅኔነ በኅቡእ ዘንትቀነይ ወምንተ ትፈቅድ
  እግበር ዲቤሆሙ — Jeremiah asks what to do with "the holy things of
  our service in secret" — the ch. 3 vessels passage ✓
- **9:34** (final verse) ወሶበ ርእይዎ ሮጹ ምስለ ብዙኅ እብን ወፈጸሙ ዐልዎ ወቀበርዎ
  ወነሥኡ ውእተ እብነ ወአንበሩ ውስተ መቃብሪሁ ወረሰይዎ ከመ እንተ ማዕጾ ውጸሐፉ ውስቴቱ
  እንዘ ይብሉ ነዋ ዝንቱ ውእቱ ረድኡ ለኤርምያስ — the stone set on Jeremiah's
  tomb, inscribed "behold, this is the helper of Jeremiah" ✓

## Admission-ready summary

Staged and ready for an admission decision: book **101, '4 Baruch',
ተረፈ ነገር ዘባሮክ**; 198 verses on the Ceriani/Harris grid
(12/10/22/12/35/24/37/12/34); 2,730 Ge'ez tokens, all placed, no
empty verses; no English layer (held by fact, not by preference —
see above); FK baseline unmoved. Admission would copy the staging
rows into the live corpus exactly as the Enoch/Jubilees admission
did. Open items: none blocking. The gloss pass (744 new forms) and
any future English alignment are separate jobs.

## Files

- Staging DB: `~/workspace/4baruch-parse-work/bible_v2_4baruch_staging.db`
- Divergence log: `~/workspace/4baruch-parse-work/4baruch_divergences.csv`
  (87 rows, class `geez_scaffold`)
- Build/parse: `~/workspace/4baruch-parse-work/extract_tei.py`,
  `extract_scaffold.py`, `align_grid.py`, `build_4baruch.py`,
  `grid.json`, `tei_chapters.json`, `scaffold_verses.json`,
  `build_summary.json`
- Sources + provenance: `~/workspace/4baruch-parse-work/sources/`
  (`PROVENANCE.md`, `harris_1889_djvu.txt`, `bookofscribes_4bar.html`)

## Tokenizer defect audit — 2026-12-22 — CLEAN

Audited for the literal-'t' strip-set defect confirmed in the
Apocalypse of Peter staging build (see
`TOKENIZER_DEFECT_AUDIT_2026-12-22.md`). This build was **not**
affected:

- `build_4baruch.py` performs no tokenization — it inserts the
  pre-tokenized lists from `grid.json` into `meqabyan_words`.
- Both upstream tokenizers (`extract_tei.py`, `align_grid.py`) share
  one `toks_of`: Ethiopic punctuation is first replaced by spaces,
  then edge characters are stripped against an `EDGE` set. The `EDGE`
  set was evaluated programmatically from both files: Ethiopic
  punctuation plus ASCII punctuation only — **zero ASCII letters, no
  't'** — and tokens are additionally required to contain an
  Ethiopic-range character (U+1200–U+137F).
- Read-back verification: all 198 verses / 2,730 tokens in
  `bible_v2_4baruch_staging.db` are byte-identical to `grid.json`,
  and **0 tokens contain any ASCII letter** — a Latin-'t' strip
  could not have touched this build.

Verdict: **CLEAN** — no rebuild required.
