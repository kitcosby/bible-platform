# Charles-alignment candidate pass — 2026-12-22

Kit approved 2026-12-22 ~17:05 PT ("Run the Charles-alignment candidate pass").
**Candidates only. Nothing was written to the gloss layer or any live table.**
The live DB was opened read-only; post-pass verification: meqabyan_gloss still
holds 9,276 rows with 458 unresolved.

## Why this pass exists

Books 91 (1 Enoch) and 92 (Jubilees) entered the corpus today carrying something
the Meqabyan books never had: a complete, verse-aligned English translation
(Charles 1917 for Enoch; Charles for Jubilees) tokenized beside the Ge'ez.
Kit's observation: that English could help fill the gaps of the Meqabyan gloss
layer. This pass mines the alignment for gloss *candidates* — for the Meqabyan
residue forms that occur in 91/92 (Population A) and for the new books' own
uncovered forms (Population B).

**Standing caution:** Charles is a translation, not a lexicon. His English is
evidence of sense-in-context, filtered through his judgment; it is graded
accordingly below, and every candidate returns to Kit as a batch list for
ruling. Nothing here is applied.

## Method (Greek Phase 2 discipline)

For each of the 2,364 verses in books 91/92 (2,344 carry English; 89,557 English
tokens): Ge'ez tokens in position order, English in kjv_pos order.
*Anchors* — Ge'ez tokens whose form already carries a gloss. The gloss's content
words consume matching English tokens, earliest-first, in Ge'ez order.
*Unique-remainder* (strong) — a verse with exactly ONE unglossed Ge'ez token and
exactly ONE unaccounted English content word. *Contested* (weak) — monotone-order
assignment within segments bounded by anchors: where a segment's unglossed tokens
and unaccounted English content words are equal in count, they pair off in order;
unequal segments assign nothing. Per form, evidence aggregates across all
occurrences; consistency is judged on a light inflection stem (hyphen-insensitive;
-ing/-ed/-es/-s stripped) so Charles's 'saying' and 'say' count as one witness,
while the candidate displays his most frequent surface word. A form whose
occurrences point at different stems gets NO candidate — the split is listed.

Run totals: 1,616 segments resolved, 4,635 segments count-mismatched (no
assignment), 3,637 contested events, and only **2 unique-remainder events in the
entire corpus** — because nearly every verse in 91/92 carries several unglossed
forms, the whole-verse unique-remainder almost never fires. That is a property
of the data, stated plainly: this route yields breadth at MEDIUM, not HIGH.

### Closed class (English function words, excluded from 'unaccounted content')

Articles: the, a, an. Pronouns: i, thou, thee, thy, thine, ye, you, your, yours,
he, him, his, she, her, hers, it, its, we, us, our, ours, they, them, their,
theirs, who, whom, whose, which, what, this, that, these, those. Auxiliaries:
am, is, are, was, were, be, been, being, shall, will, would, should, can, could,
may, might, must, do, does, did, have, has, had, hath, doth, dost, art, wert,
wast. Prepositions: of, to, in, on, upon, at, by, for, with, from, into, unto,
against, among, through, over, under, before, after, between, concerning, about,
out, up, down, as, like, per, within, without, toward, towards. Conjunctions:
and, but, or, nor, so, yet, because, if, when, while, than, then. Particles:
not, no, now, there, here, also, even, lo. (Gloss-side, the same list plus
gloss-meta words — pl, sg, lit, fusion, numeral, stem, denominative, etc. — is
removed before an anchor gloss may consume English.) Candidates are Charles's
own surface words, unlemmatized.

### Grades proposed (Kit rules whether the route earns them)

- **HIGH-candidate** — ≥1 unique-remainder occurrence and no contradicting
  occurrence anywhere (route label if adopted: *charles-alignment / widened
  attestation*).
- **MEDIUM-candidate** — contested evidence consistent across all occurrences
  (or unique evidence with contested divergence). Most MEDIUMs here rest on a
  single contested event; treat those as the weakest tier.
- **No candidate** — split evidence, or no verse ever left a usable remainder.

## Populations (re-derived from source)

- **A — 37 forms**: unresolved meqabyan_gloss forms occurring in 91/92
  (123 tokens there; 488 unresolved tokens in 93–95 ride on these forms).
- **B — 9,291 forms**: forms occurring in 91/92 and absent from meqabyan_gloss
  entirely (4,867 occurring in Enoch, 5,121 in Jubilees, 697 in both).

## Results

**Population A: 0 HIGH, 12 MEDIUM, 5 split, 20 no candidate.**
**Population B: 2 HIGH, 2,235 MEDIUM (140 with ≥2 consistent events; 2,095 on a
single event), 317 split, 6,737 no candidate.**

Known failure mode, shown honestly in the list below: in narrative verses a
neighbouring proper name can migrate onto a common word — ሞተት is offered
'rachel' from Jub 36:23, where the name almost certainly belongs to the
adjacent token (ሞተት itself is far likelier 'died'). Single-event MEDIUMs are
leads for Kit's ruling, not conclusions. Spot checks that do hold: ሰማዕተ
'testimony' at Enoch 99:3 ("place them as a testimony before the angels") and
ወጽድቅ 'righteousness' at Jub 20:2 ("do judgment and righteousness").

## Population A — batch list for ruling (all 37)

| Form | Candidate | Grade | Occ 91/92 | Meq tokens | Evidence | Example | Note |
|---|---|---|---|---|---|---|---|
| መክፈልቶ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ማኅደሩ | dwelling | MEDIUM | 1 | 1 | dwellingx1 | 91 60:20 |  |
| ምግባሪነ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ሞተት | rachel | MEDIUM | 5 | 1 | rachelx1 | 92 36:23 |  |
| ሰማዕተ | testimony | MEDIUM | 4 | 1 | testimonyx1 | 91 99:3 |  |
| ሳራ | — | none | 11 | 1 | — | — | segment count mismatch (11) |
| በቈለት | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ብእሲቱ | — | none | 19 | 1 | diedx1; wifex1 | 92 36:21; 92 44:27 | split contested: diedx1; wifex1 |
| ብእሲቶ | — | none | 4 | 1 | ednax1; saraix1 | 92 4:27; 92 13:13 | split contested: ednax1; saraix1 |
| ብዝኁ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ቲሆሙ | — | none | 1 | 2 | — | — | segment count mismatch (1) |
| ትመጽእ | — | none | 4 | 1 | judgementx1; dayx1 | 91 67:10; 91 96:8 | split contested: judgementx1; dayx1 |
| ነጽር | look | MEDIUM | 2 | 2 | lookx1 | 92 14:4 |  |
| አልቦቱ | — | none | 1 | 2 | — | — | segment count mismatch (1) |
| አመክሮ | tried | MEDIUM | 1 | 1 | triedx1 | 92 17:17 |  |
| አሞን | amnion | MEDIUM | 3 | 1 | amnionx1 | 92 29:10 |  |
| አስሕቶ | begun | MEDIUM | 1 | 1 | begunx1 | 92 7:27 |  |
| አውራኂሆሙ | — | none | 2 | 1 | — | — | segment count mismatch (2) |
| ኢይብልዑ | eat | MEDIUM | 2 | 1 | eatx1 | 92 6:13 |  |
| ኢይገብር | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| እምከ | mother | MEDIUM | 5 | 1 | motherx1 | 92 25:23 |  |
| እብል | — | none | 10 | 3 | say[sayingx2, sayx1]x3; thusx1 | 91 56:2; 91 61:2; 91 94:3 | split contested: say[sayingx2, sayx1]x3; thusx1 |
| ኮና | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ወሰትይ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ወስብሐ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ወትረ | — | none | 3 | 1 | — | — | segment count mismatch (3) |
| ወኢ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ወጽድቅ | righteousness | MEDIUM | 11 | 2 | righteousnessx1 | 92 20:2 |  |
| ወፂአ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ዕራቃ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ያርትዕ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ያስተሐይጹ | — | none | 1 | 1 | — | — | segment count mismatch (1) |
| ይሰግዱ | — | none | 5 | 1 | — | — | segment count mismatch (5) |
| ግብተ | — | none | 1 | 2 | — | — | segment count mismatch (1) |
| ጠሊ | — | none | 5 | 1 | madex1; dippedx1 | 92 6:2; 92 34:12 | split contested: madex1; dippedx1 |
| ጽንሐሐ | burntoffering | MEDIUM | 8 | 1 | burntoffer[burntofferingx1, burnt-offeringx1]x2 | 92 16:22; 92 21:7 |  |
| ፍናወ | paths | MEDIUM | 1 | 1 | pathsx1 | 91 18:5 |  |

## Population B — summary

The 2 HIGH-candidates: ይትፌሣሕ 'rejoicing' (Jub 21:26, unique-remainder) and
ይደመስሶ 'destroy' (Jub 5:4, unique-remainder). The strongest MEDIUMs (≥5
consistent contested events) read like a core vocabulary surfacing on its own:
ወባረኮ 'blessed' ×12, ወናሁ 'behold' ×9, አዝዞሙ 'command' ×8, ርእያ 'mine' ×7,
ወአኀዙ 'began' ×6, ፩እምነ 'one' ×6, በስሙ 'name' ×5, ወተስእልክዎ 'asked' ×5,
ወውሉደ 'sons' ×5. Full per-form detail for all 9,291 forms — candidates,
counts, splits, example refs — is in `charles_alignment_candidates.csv`.

## Files

- `charles_alignment_candidates.csv` — every proposed candidate (2 HIGH + 2,247
  MEDIUM) plus every no-candidate form with its split/reason.
- `charles_alignment_pass.py` — the pass itself, rerunnable; reads the DB
  read-only and writes only the CSV.

## Apply record — 2026-12-22 (Kit's rulings applied)

Approvals: Kit, 2026-12-22 ~17:14 PT — (1) "Rule in the 11 A-list MEDIUMs
and the 2 B unique-remainder HIGHs"; (2) "Now let's try to get the low
hanging fruit in the same pass" — the Population B multi-event MEDIUMs,
audited by the main chat: 130 of 140 applied, 10 pulled out and held
(below). Applied by `apply_charles_2026-12-22.py` (dry-run on a copy
first: identical result; then one transaction on the live DB with
per-row assertions).

- Backup: `backups/bible_v2.db.bak-pre-charles-20261223012113`.
- A) 11 existing rows updated (each asserted gloss NULL before; prior
  evidence preserved, apply note appended; route → 'charles-alignment',
  MEDIUM): ማኅደሩ 'dwelling', ሰማዕተ 'testimony', ነጽር 'look', አመክሮ
  'tried', አሞን 'amnion', አስሕቶ 'begun', ኢይብልዑ 'eat', እምከ 'mother',
  ወጽድቅ 'righteousness', ጽንሐሐ 'burnt-offering' (Charles's hyphenated
  surface form), ፍናወ 'paths'.
- B) 2 rows inserted HIGH (unique-remainder; route 'charles-alignment';
  evidence records widened attestation per Kit's ruling): ይትፌሣሕ
  'rejoicing' (Jub 21:26), ይደመስሶ 'destroy' (Jub 5:4).
- C) 130 rows inserted from `charles_apply_list_2026-12-22.csv`
  (multi-event MEDIUMs, route 'charles-alignment'; tokens = occurrences
  in books 91/92; bucket 'A' — the generic class, these forms having no
  original-build bucket; proper names capitalized per the layer's
  name-row convention, e.g. ለራሔል 'Rachel', ኡር 'Ur').
- Applied 143, skipped 0. Gates: foreign_key_check violations unchanged
  at 176,042; quick_check ok; layer 9,276 → 9,408 rows; unresolved
  458 → 447. Independent read-back: all 143 forms present with the ruled
  glosses and route; CSV regenerated and matched (9,408 rows; glossed
  8,961 forms / 22,645 tokens).

HELD — the 10 pull-outs (`charles_pullouts_2026-12-22.csv`), NOT applied,
remain absent from the layer: ራእያ ('very'), ርእያ ('mine'), ስብሐ ('fat'),
ወአርባዕቱ ('fourteen'), ወይትባረክ ('name'), ወጸውዐ ('name'), ዘራሔል ('souls'),
ዘአርብዓ ('week'), ዘኢዮቤልዉ ('week'), ይከውኑኒ ('my') — each a suspected
migration/artifact or coin-flip per the audit reasons in the CSV.
Nothing else changed: no other tables, no PG, no production.
