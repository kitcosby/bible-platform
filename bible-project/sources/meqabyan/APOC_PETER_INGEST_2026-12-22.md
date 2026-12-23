# Apocalypse of Peter (slot 98) — Tier 4 English ingest, staged 2026-12-22

**Status: STAGED, candidate for admission. The live DB was not written**
(verified untouched after the build: 79 books / 38,874 verses /
991,323 kjv_words / no book 98).

**Ruling:** Kit, Bible project chat 2026-12-22 ~21:05 PT — "as for the
apocalypse of Peter let's include it from the James." Source audit:
`CORPUS_EXPANSION_QUEUE2_2026-12-22.md` §A3; Tier 4 dossier
`acquisition/tier4-early-church.md` §3.

## Source verification

- **Text:** M. R. James, *The Apocryphal New Testament* (Oxford:
  Clarendon Press, **1924, first edition**), Apocalypse of Peter
  section, pp. 505–524; the Ethiopic-form translation at pp. 511–519.
  File in hand: `bible-project/sources/apocalypse-peter/
  apocalypse-of-peter_james1924.txt` (djvu OCR extract, downloaded
  2026-12-06 from Internet Archive `JAMESApocryphalNewTestament1924`;
  see that directory's PROVENANCE.md). Identity confirmed against the
  file itself: title head "APOCALYPSE OF PETER", James's introduction
  (Akhmim fragment, Bodleian leaf, Ethiopic version in the Books of
  Clement), and his source note at the Ethiopic section (Grébaut,
  *Revue de l'Orient Chrétien* 1910; Duensing's fresh translation,
  *Zeitschr. f. ntl. Wiss.* 1913).
- **Public-domain basis** (per PROVENANCE.md, checked at acquisition):
  US — 1924 publication, 95-year term expired 1 Jan 2020; UK — James
  d. 1936, life+70 expired 1 Jan 2007. Only the 1924 first-edition
  text is used; the 1953/1975 corrected reprints were not used, and
  no modern translation (Hennecke–Schneemelcher; Elliott 1993) was
  substituted.
- **No Ge'ez text exists in hand:** the Beta maṣāḥǝft record
  `LIT1127Apocal.xml` is a catalogue record with no text; the complete
  Ethiopic text is transmitted inside Qälēmenṭos (Book of Clement)
  Book 2, which Kit has accepted as lost for now. Grébaut's 1910
  edition of the Ethiopic is print/scan only. The book therefore
  enters **English-only**, on the Tier 4 pattern.

## The two forms, and the choice

James prints **two forms, not interchangeable** (his introduction and
the Tier 4 dossier both insist on the distinction):

1. **The Greek Akhmim fragment** (pp. 510–511 of the section) — a
   partial Greek witness, incomplete: it breaks off during the
   description of paradise. James believed it is strictly a fragment
   of the *Gospel* of Peter quoting the Apocalypse almost in extenso.
2. **The complete Ethiopic form** (pp. 511–519) — James's translation
   of the Ethiopic version transmitted in the Books of Clement: the
   complete book, including the resurrection/ascension conclusion the
   Greek lacks.

**Staged: form 2, the complete Ethiopic form, as the book's text.**
Basis: it is the canonical form for this corpus (the Ethiopic canon
transmits this book in this form, inside Qälēmenṭos II), and it is the
only complete form. The Akhmim fragment is a partial witness of a
different form and was **not** staged; neither were the ancient
quotations James prints before it (Clement of Alexandria, Methodius,
Macarius Magnes — testimonia, not the book) nor his appendix (Sibylline
Oracles Book 2, ll. 190–338 — a paraphrase of the Apocalypse in
another work, pp. 521–524).

**Held back as not-in-James (flagged, not silent):** the Ethiopic
treatise continues past the end of the Apocalypse into a
pseudo-Clementine continuation ("Peter opened his mouth and said to
me: Hearken, my son Clement…"). James prints **no translation** of
that continuation — he judges it "very evidently of later date" and
gives a prose summary only (p. 520). The staged text therefore ends
exactly where James's translation of the Apocalypse ends: "…which
hath written the names of the righteous in heaven in the book of
life." (p. 519). The boundary is James's own: the revelation proper
ends there (the scholarly outline agrees — the Apocalypse ends with
the holy-mountain closure, Ethiopic chs. 15–17, and the treatise
continues without interruption into the Clement material).

## Grid — James has no chapter/verse structure; his paragraphs are the verses

James prints the Ethiopic form as **continuous prose with no chapter
or verse divisions** (verified by reading the whole section). The only
numbers in it are his margin cross-references to the Akhmim fragment
("Gr. 22", "Gr. 31", …), which are not a versification of this form.

The scholarly **17-chapter** division of the Ethiopic Apocalypse of
Peter (Buchholz's numbering, which the literature follows: 1–2 signs
of the end, 3–6 judgement, 7–12/13 punishments, 13–14 mercy and
paradise, 15–17 the holy mountain) could not be grounded
boundary-by-boundary from a checkable in-hand source — Buchholz's
edition is not in hand — so it was **not imposed** (this project's
rule: grids are derived from the source in hand, never guessed; cf.
the Enoch parse). **Grid as staged: one chapter (1) × 52 verses,
where a verse is one of James's printed paragraphs**, in order.
Verse 1 is the transmitted title paragraph ("The Second Coming of
Christ and Resurrection of the Dead (which Christ revealed unto
Peter)…"), part of the Ethiopic text as transmitted. A future
re-grid pass can split chapter 1 onto the 17-chapter grid when
Buchholz's boundaries are in hand; nothing in the staging blocks it.

One documented hand-join: extraction paragraphs 8 and 9 are a single
printed paragraph (the fig-tree explanation) split by the 511→512
page turn — the sentence flow proves it ("…he shall slay with the
sword, and there / shall be many martyrs…") — joined as verse 8.

## Extraction and cleaning (all removals logged in the build files)

Source range: djvu lines 354–928 (the Ethiopic section, pp. 511–519).
Build files: `~/workspace/apocpeter-ingest-work/`
(`extract_ethiopic.py`, `ethiopic_paragraphs.json` with the full
removal log, `build_staging.py`, `build_report.json`).

Removed, each logged: page furniture (page numbers 511–519, the
"APOCALYPSE OF PETER" running heads, one djvu scan-edge garbage line);
six footnote blocks (incl. "* The bracketed words are intrusive.",
the Hermas/Ezekiel/Third-Corinthians/Macarius notes); three
stand-alone editorial asides by James (his "(Here begins the
description of torments…)", "(Parts of these two sections are in the
Bodleian fragment…)", "(We now have the section descriptive of
paradise…)") and one bracketed editorial note embedded in the
fig-tree paragraph ("[Something is wrong here: the sense required
is…]" — the bracketed sentence only was removed; the paragraph
stands); the "Gr. N" margin cross-references; the folded-in margin
sidenotes citing Clement of Alexandria and Methodius (including the
"Methodius." sidenote the OCR split across an interleave — "Metho-"
before "naked" and "dius." later in the sentence — repaired to the
printed sense "…stand above them, naked; …stand over against them in
a place of delight…"). Thirteen page-turn paragraph splits were
rejoined where the first block carries no sentence-terminal
punctuation.

Kept as printed: James's inline parenthetical glosses ("(i. e.
foreseen)", "(prob. …)"), his supplied-word brackets ("[whom our
fathers did praise]"), alternative renderings (incl. the long
Duensing-omits parenthesis at verse 48, which carries translation
content), and the bracketed suspected-gloss paragraph (verse 17).
Letter-level OCR noise inherent to the djvu source remains in the
tokens, per the Enoch precedent, and is not silently corrected —
worst spots: verse 28 "tt° rmen t ; >t foulness" (printed "torment,
foulness"), verse 10 "fdof" ("do"), verse 38/48 "Grtbaut"
(Grébaut), verse 17 "gioss" (gloss), verse 41 "vithout"/"iheir",
verse 33 "fupon", verse 35 "|cutf"/"[fapostlest]", verse 36 "Ezra
el" (Ezrael). Bare footnote-reference digits in the text stream are
dropped by the tokenizer (no ASCII letter), as in the Enoch build.

## Build

- **Staging DB:** `~/workspace/apocpeter-ingest-work/
  bible_v2_apocpeter_staging.db` — a full copy of the live DB plus
  book 98 only. Distinct filename per instructions (the Greek
  promotions worker's staging copies are separate).
- **Books row:** (98, 'Apocalypse of Peter', 'Ἀποκάλυψις Πέτρου').
  Slot 98 is settled (Kit's 2026-12-04 Tier 4 listing order: 96 =
  2 Enoch, 97 Ascension, 98 Apoc. Peter, 99 Hermas, 100 Barnabas).
  `name_he` carries the Greek title by the books 67–74
  original-language-title convention; the Ge'ez title is not in hand
  and was not invented.
- **Verses:** 52 (chapter 1, verses 1–52), verse_ids 38,875–38,926.
- **English tokens:** 4,337 into `kjv_words` (kjv_word_ids
  991,324–995,660), strongs NULL — the Tier 1 / Enoch–Jubilees
  English-token pattern. Tokenizer: the Enoch build's (whitespace
  split, edge-strip of punctuation, ASCII-letter required).
- **Completeness against the volume:** James's Ethiopic section is
  staged entire — every printed paragraph of the translation,
  pp. 511–519, title to "book of life"; nothing in the section was
  skipped except the logged editorial apparatus above.

## Gates (staging copy)

- Books 79 → 80; verses 38,874 → 38,926 (+52); kjv_words
  991,323 → 995,660 (+4,337).
- `PRAGMA foreign_key_check`: 176,042 violations before and after —
  **zero new** (the baseline is the standing kjv_words.strongs
  residue; the new rows carry strongs NULL and a valid book_id).
- `PRAGMA quick_check`: ok. Zero-token verses: 0. Duplicate
  (chapter, verse) pairs: 0.
- **Token-exact verification: 52/52 verses** — the staged token
  stream of every verse was compared programmatically against the
  extracted source paragraphs and matches exactly.
- Spot-read (opening and close, from the staged tokens):
  1:1 "The Second Coming of Christ and Resurrection of the Dead
  which Christ revealed unto Peter who died because of their sins
  for that they kept not the commandment of God their creator" —
  matches James p. 511. 1:52 "And we prayed and went down from the
  mountain glorifying God which hath written the names of the
  righteous in heaven in the book of life" — matches p. 519.
- **Live DB verified untouched** after the build (79 books /
  38,874 verses / 991,323 kjv_words / no book 98).

## Admission-ready summary

Book 98 'Apocalypse of Peter' is staged as an English-only Tier 4
book: 1 chapter × 52 paragraph-verses, 4,337 James-1924 tokens,
complete Ethiopic form, gates green, ready for the combined
admission step on Kit's word. Held back / not staged, by record:
the Greek Akhmim fragment (different, partial form), the ancient
quotations, the Sibylline Oracles appendix, and the untranslated
pseudo-Clementine continuation (summary only in James). Open item
for a later pass: re-gridding chapter 1 onto the scholarly
17-chapter division if Buchholz's boundaries come into hand; and
the Ge'ez text itself, which waits on Qälēmenṭos II.

## Tokenizer defect — found, rebuilt, re-verified — 2026-12-22

**Defect (confirmed in this build's first staging).** The
`STRIP_CHARS` literal in `build_staging.py` was written with a
double-backslash escape (`" \\t.,;..."`), so the evaluated strip set
contained a backslash and a **literal letter 't'** instead of a TAB.
Every token therefore lost its edge t's. Damage in the defective
staging (4,337 tokens): 'the' 0, 'that' 0, 'this' 0, 'they' 0,
'them' 0, 'to' 0, 'it' 0, 'not' 0, 'but' 0, 'Christ' 0 — appearing
instead as 'ha' ×97, 'hem' ×85, 'hey' ×78, 'o' ×45, 'i' ×32,
'Chris' ×10, 'hou' ×10, 'grea' ×12, with 'he' inflated to 308; **0
of 4,337 tokens began or ended with 't'**, and all 52 verses were
affected (e.g. v1 'Chris' for 'Christ'; v2 'hereon', 'ha', 'migh'
for 'thereon', 'that', 'might'). The same defect had been found
and fixed in the Ascension build (see its dossier); this build's
script carried the error independently. The extraction layer
(`extract_ethiopic.py` / `ethiopic_paragraphs.json`) was not
involved — only tokenization.

**Repair.** `build_staging.py`'s strip set was replaced with the
Ascension build's verified set (byte-identical when evaluated;
the patch is commented in the script). On this corpus the choice
is immaterial: the Ascension set and the minimally corrected
original set produce identical token streams on all 52 paragraphs
(no '+' occurs in any raw token). The staging DB was rebuilt from
scratch from the **same** `ethiopic_paragraphs.json` (including
the documented 8+9 paragraph join); verses and grid unchanged —
tokens only. The defective build report is preserved as
`build_report_defective.json`, the rebuilt one as
`build_report_rebuilt.json`, alongside `build_report.json`.

**Re-verification.** Token-exact **52/52** verses against the
source paragraphs under the corrected tokenizer; **52/52** verses'
token streams changed vs the defective build; token total 4,340
(defective 4,337 — three tokens had been stripped out of
existence). Restored profile: 'the' 284, 'that' 97, 'them' 85,
'they' 78, 'Christ' 10; defect-signature panel completely empty;
edge census now 849 leading-t / 419 trailing-t. Gates: FK
violations **176,042** (unchanged, = baseline), quick_check ok,
zero-token verses 0, duplicate chapter/verse 0.

Full cross-build audit: `TOKENIZER_DEFECT_AUDIT_2026-12-22.md`.
