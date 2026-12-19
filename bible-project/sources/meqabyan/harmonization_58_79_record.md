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
