# Tokenizer defect audit — 2026-12-22

**The defect.** A `STRIP_CHARS` literal written with a
double-backslash escape (`" \\t.,;..."`) evaluates to a strip set
containing a backslash and a **literal letter 't'** instead of a
TAB character. Any build whose tokenizer carries that set shaves
edge t's off every English token: "the"→"he", "that"→"ha",
"Christ"→"Chris", "to"→"o", "it"→"i". The defect was first found
and fixed in the Ascension of Isaiah build (its dossier documents
the find; its corrected strip set is the reference pattern used
here). This audit checked every staging build produced today,
plus — read-only — the live DB books admitted from today's
staging builds.

**Method.** Three independent tests per build, as applicable:
(1) *pattern* — the build scripts' strip-set literals were
evaluated programmatically and inspected for a letter 't' /
backslash vs a real TAB; (2) *signature* — token-frequency scan
of the built DB (the defect zeroes 'the', 'that', 'this', 'they',
'them', 'to', 'it', 'not', 'but', 'Christ' and manufactures 'ha',
'hem', 'hey', 'hou', 'bu', 'Chris', 'grea', 'spiri', …), plus an
edge census (under the defect, no token can begin or end with
't'); (3) *reproduction* — re-tokenizing the build's own source
texts with its own tokenizer and diffing against the DB, where
the source texts are retained.

## Headlines

| Build | Verdict |
|---|---|
| Apocalypse of Peter (book 98, staging) | **DEFECT CONFIRMED → tokens rebuilt, re-verified 52/52** |
| 4 Baruch (book 101, staging) | **CLEAN** |
| Greek promotions (books 75–79, 85, 86, staging) | **CLEAN** |
| 1 Enoch (book 91, staging → live) | **CLEAN — live DB checked, no finding** |
| Jubilees (book 92, staging → live) | **CLEAN — live DB checked, no finding** |
| Ascension of Isaiah (book 97, staging) | Defect found and fixed by that build itself (296/296); reference pattern |

## Apocalypse of Peter — DEFECT CONFIRMED, rebuilt

`build_staging.py`'s strip set evaluated to backslash + literal
't' (no TAB). Defective staging: 4,337 tokens with 'the' 0,
'that' 0, 'Christ' 0 ('Chris' ×10), 'ha' ×97, 'hem' ×85, 'hey'
×78, 'he' inflated ×308, and **0 tokens beginning or ending with
't'**; all 52 verses affected. The extraction paragraphs were
clean — only tokenization was wrong.

Repair: strip set replaced with the Ascension build's verified
set (commented in the script; on this corpus the two candidate
corrected sets yield identical streams — no '+' occurs in the
source). Staging DB rebuilt from scratch from the same
`ethiopic_paragraphs.json`; verses/grid unchanged. Re-verified:
**token-exact 52/52 verses**, 52/52 token streams changed, 4,340
tokens, restored frequencies ('the' 284, 'that' 97, 'Christ'
10), signature panel empty, edge census 849 leading-t / 419
trailing-t, FK violations **176,042** (baseline), quick_check
ok. Defective and rebuilt build reports preserved in the workdir
(`build_report_defective.json`, `build_report_rebuilt.json`).
Detail: `APOC_PETER_INGEST_2026-12-22.md`.

## 4 Baruch — CLEAN

`build_4baruch.py` does no tokenization (inserts `grid.json`
lists). Both upstream tokenizers (`extract_tei.py`,
`align_grid.py`) strip edges against an `EDGE` set that evaluates
to Ethiopic punctuation + ASCII punctuation only — **zero ASCII
letters** — and tokens must contain an Ethiopic-range character.
Read-back: all 198 verses / 2,730 staged tokens byte-identical
to `grid.json`; 0 tokens contain any ASCII letter. A Latin-'t'
strip has nothing to act on in this build. Detail:
`4BARUCH_PARSE_2026-12-22.md`.

## Greek promotions — CLEAN

All three strip-set definitions feeding the build
(`ingest_json.py`, `kjva_extract.py`, `brenton_extract.py`)
evaluate to a real TAB, no 't', no backslash; book 79's frame
tokens derive from the same clean `kjva_extract.py` output.
Signature scan: 'the' = 1206 / 453 / 680 / 1121 / 358 / 5 / 24
across books 75 / 76 / 77 / 78 / 79 / 85 / 86, all common
t-edged words at natural rates; edge census shows thousands of
tokens per book still beginning or ending with 't' (book 75:
3,351 / 1,625). Only signature-panel hits are genuine archaic
words ('nigh', 'hen') with positive controls intact. Detail:
`GREEK_PROMOTIONS_2026-12-22.md`.

## 1 Enoch — CLEAN, no live finding

`build_enoch.py`'s strip set evaluates clean (real TAB, no 't').
Full-population reproduction: the build's own `eng_tokens` over
`charles_verses.json` matches the staged token stream of all
**1,039 English verses exactly (0 mismatches)**; 'the' 3,268;
edge census 7,358 / 2,733. The live DB's book 91 (admitted from
this staging) was checked read-only: 36,843 English tokens,
identical total, 'ha' 0, 'Chris' 0. **The live admission is
unaffected.** Detail: `ENOCH_PARSE_2026-12-22.md`.

## Jubilees — CLEAN, no live finding

`build_staging.py`'s strip set evaluates clean (real TAB, no
't'). Full-population reproduction: the build's own
`tokenize_en` over `charles_verses.json` matches the staged
token stream of all **1,305 English verses exactly (0
mismatches)**; 'the' 3,962; edge census 9,646 / 3,994. The live
DB's book 92 checked read-only: 52,714 English tokens, identical
total, 'ha' 0, 'Chris' 0. **The live admission is unaffected.**
Detail: `JUBILEES_PARSE_2026-12-22.md`.

## Bottom line

The defective strip set existed in exactly one of today's
builds — Apocalypse of Peter — and that build was staging-only;
its tokens have been rebuilt and re-verified. Every other build
used the correct single-backslash pattern, and the two builds
that fed the live DB (Enoch, Jubilees) are proven clean by
exact reproduction, with the live books themselves confirmed
clean on a read-only check. **No live-DB defect exists; no
live-DB change is needed or was made.**
