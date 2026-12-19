# Harmonization pass — the 8 wording-discrepancy skips of the merged batches 58–79 apply

Kit's instruction, 2026-12-19 04:37 PT: "do the harmonization items."
Executed 2026-12-19 ~04:40 PT. **Result: 0 applied, 8 held. No transaction was run and no backup was taken, because no write was made.**

## Why all 8 were held

The mandated provenance check (live route + evidence, read from `meqabyan_gloss`) showed that **every one of the 8 live wordings is itself a Kit-ordered correction**: each row's evidence reads "Kit-ordered correction 2026-12-19 (batch NN flags, replacement-only)", landed by the batches 50–57 combined apply under Kit's individual batch rulings of 2026-12-19 02:52–02:57 PT. The competing wordings were ruled later (batches 61–65 individually, 03:06–03:14 PT; batches 66–67 in the consolidated ruling, 03:59 PT). Under the task's rule — a live wording whose provenance is itself a Kit ruling is a ruling-vs-ruling conflict and must NOT be overwritten — all 8 are held for Kit's harmonization word, exactly the disposition the merged manifest's R21/R12 pattern prescribed. ወበኪነ is not exceptional in kind: the other seven share its provenance shape precisely.

## Per-item dispositions (all HELD)

| # | Form | Live wording (stands) — earlier ruling | Competing wording — later ruling |
|---|---|---|---|
| 1 | ኢአቀብኪ | "you (f.) did not keep" — b53 flag 6, n7105, route segmentation | b61 flag 3, n7105: "you (f) did not keep" — **identical in substance**; only the punctuation "(f.)" vs "(f)" differs. In substance this item is already harmonized; held formally, no wording conflict to settle. |
| 2 | ይወስድዎሙ | "they take them away" — b53 flag 12, n6593, route dillmann_body | "they take them" — b62 flag 7, n6593 |
| 3 | ያድኅንዎሙ | "that they may save them" — b56 flag 2, n8024, route segmentation | "that they save them" — b63 flag 2, n8025 (note: the two rulings also cite different entries, ድኅነ n8024 vs አድኀነ n8025) |
| 4 | ይሡዑ | "they sacrifice" — b55 flag 15, no entry, route segmentation | "that they sacrifice" — b65 flag 1, n1905 |
| 5 | ያከብርዎ | "they honour him" — b53 flag 13, n6171, route dillmann_body | "who honour him" — b65 flag 4, n6171 |
| 6 | ወለሐለስትዮ | "and for the wild ass" — b52 flag 7, n504, route dillmann_body | "and for the wild asses" — b66 flag, n504 (consolidated ruling) |
| 7 | ወበኪነ | "and by the skill of" — b57 flag 19, n6336, route canon_stem | "and by the art of" — b67 flag 15, n6336 (consolidated ruling; manifest resolution R21) |
| 8 | ለተባዕታይ | "for the males" — b57 flag 20, n4301, route dillmann_body | "for the male (waters)" — b67 flag 16, n4301, MEDIUM (consolidated ruling) |

## Corrections to the task brief's skip table (from source)

The brief's "ruled counter-gloss" column was wrong for four items; the dossiers/manifest govern:
- ኢአቀብኪ: b61's counter-gloss is "you (f) did not keep", not "I did not keep you (f.)" (b61's own analysis: the -ኪ is the 2fs subject suffix). The merged manifest's cross-apply resolution had already recorded this pair as identical wording (53,6 = 61,3).
- ይወስድዎሙ: b62's counter-gloss is "they take them", not "that he may take them".
- ይሡዑ: b65's counter-gloss is "that they sacrifice", not "they slaughter (sacrificially)".
- ያከብርዎ: b65's counter-gloss is "who honour him", not "and they honour him".

## Verification (independent read-back, two fresh read-only connections)

- All 8 rows byte-stable: gloss, route, and entry_n exactly as the merged apply's read-back recorded them.
- Glossed totals unchanged: **4,992 forms / 13,914 tokens**; books 77 / verses 36,510.
- FK count and quick_check were not re-run: no write occurred in this pass, so the merged apply's verified gates (FK 176,042, quick_check ok, post-state diff exact) remain the standing verification of this layer state.

## What Kit's word would settle

For each of items 2–8: keep the earlier (50–57) wording now standing, or replace it with the later (58–79) wording. Item 1 needs no decision (substance already agrees; at most a "(f)" → "(f.)" punctuation normalization, which the later ruling's text would actually reverse — b61 wrote "(f)", the live row writes "(f.)").

---

# Round 2 — harmonization apply (Kit's ruling received and executed)

Kit's ruling, 2026-12-19 04:41 PT: **"Later wordings (58–79) govern — apply them."**
Executed 2026-12-19 ~04:42–04:47 PT by `apply_harmonization2.py` (detached run, pid 5213; log `apply_harmonization2.log`). **Result: COMMITTED — 7 applied, 1 closed with no change.**

**Backup:** `backups/bible_v2.db.bak-pre-harmonization2-20261219124159` (623,702,016 bytes, size-identical to the live DB at copy time).

**Gates (from the apply's own COMMITTED line):** pre totals (4,992 forms / 13,914 tokens) = post totals — replacements only; FK count 176,042 (baseline); quick_check ok. Every update was guarded on the row still wearing exactly the expected live gloss + entry_n from the round-1 table; no row had moved, so nothing was skipped or forced. Each updated row now has route `kit_ruling`, the later ruling's gloss and entry_n, and evidence recording BOTH rulings plus the 04:41 harmonization ruling, with the superseded ruling's full prior evidence preserved verbatim inside the new evidence text (nothing silently erased).

## Per-item dispositions — round 2

| # | Form | Disposition |
|---|---|---|
| 1 | ኢአቀብኪ | **Closed, no change.** Live row verified standing: "you (f.) did not keep", n7105, route segmentation — the two rulings differ only in "(f.)" vs "(f)" punctuation; the harmonization ruling closes the item with the row untouched. |
| 2 | ይወስድዎሙ | **Applied.** "they take them away" (b53, n6593) → **"they take them"** (b62, n6593). |
| 3 | ያድኅንዎሙ | **Applied.** "that they may save them" (b56, n8024) → **"that they save them"** (b63, n8025) — entry changed n8024 → n8025 with the wording. |
| 4 | ይሡዑ | **Applied.** "they sacrifice" (b55, no entry) → **"that they sacrifice"** (b65, n1905). |
| 5 | ያከብርዎ | **Applied.** "they honour him" (b53, n6171) → **"who honour him"** (b65, n6171). |
| 6 | ወለሐለስትዮ | **Applied.** "and for the wild ass" (b52, n504) → **"and for the wild asses"** (b66, n504). |
| 7 | ወበኪነ | **Applied.** "and by the skill of" (b57, n6336) → **"and by the art of"** (b67, n6336). |
| 8 | ለተባዕታይ | **Applied.** "for the males" (b57, n4301) → **"for the male (waters)"** (b67, n4301). |

## Verification (independent read-back, fresh read-only connection)

- All 7 updated rows read back with exactly the later ruling's gloss, entry_n, and route `kit_ruling`; ወበኪነ's evidence spot-checked: it opens with the 04:41 harmonization ruling, names both rulings, and retains the superseded row's prior evidence verbatim.
- ኢአቀብኪ byte-identical to the backup (gloss, entry_n, route all unchanged).
- **Whole-table diff vs the pre-apply backup: exactly 7 rows differ** — the 7 forms above; no rows added or removed.
- Glossed totals unchanged: **4,992 forms / 13,914 tokens**.

All 8 harmonization items are now settled: 7 by the later wordings, item 1 closed with no change. Nothing from this round has been shipped to GitHub; the records addendum is handled separately.
