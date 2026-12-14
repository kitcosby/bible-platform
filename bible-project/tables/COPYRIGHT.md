# Copyright and licensing — read this before redistributing anything in this directory

The tables in this directory derive from Ethiopian source material that is
**not public domain** and **not** covered by this repository's Unlicense /
public-domain dedication. The terms below are the terms stated by the
sources themselves, in their own files.

## Beta maṣāḥǝft (Universität Hamburg) — the Ethiopian source

**Beta maṣāḥǝft: Manuscripts of Ethiopia and Eritrea** (Hiob-Ludolf-Zentrum
für Äthiopistik, Universität Hamburg; Akademie der Wissenschaften in
Hamburg) — https://www.betamasaheft.uni-hamburg.de/

### Meqabyan I–III Ge'ez texts — CC BY-SA 4.0

The Ge'ez texts of Meqabyan I–III (the basis of `meqabyan_coverage.csv`,
`meqabyan_residue_classification.csv`, and `meqabyan_rulings_batch1.csv`)
are Beta maṣāḥǝft TEI editions, licensed under the **Creative Commons
Attribution-ShareAlike 4.0 International** license (CC BY-SA 4.0), as
stated in each TEI file's own `<licence>` element:

- License: https://creativecommons.org/licenses/by-sa/4.0/
- Attribution required; adaptations and redistributions must carry the
  same license terms (share-alike).

### DillmannData lexicon encoding — CC BY-SA-NC 4.0 (NonCommercial)

`dillmann/dillmann_entries.csv` is extracted from Beta maṣāḥǝft's
**DillmannData** TEI encoding of Dillmann's lexicon (TraCES project,
ERC Advanced Grant 338756). **Every entry file's own `<licence>` element
declares the Creative Commons Attribution-ShareAlike NonCommercial 4.0
license (CC BY-SA-NC 4.0)** — note the **NonCommercial** term, which is
stricter than the CC BY-SA 4.0 terms of the Meqabyan texts above:

- License: https://creativecommons.org/licenses/by-sa-nc/4.0/
- Attribution required; **no commercial use**; share-alike on
  redistributions and adaptations.

## Dillmann's 1865 text — public domain

Christian Friedrich August Dillmann, *Lexicon linguae aethiopicae*
(Leipzig: T. O. Weigel, 1865) is a public-domain work. What is licensed
above is Beta maṣāḥǝft's digital TEI encoding of it, not the 1865 text
itself.

## This project's own tables

The coverage measurements, the residue classification, and the ruling
records in `meqabyan/` are this project's own work (produced 2026-12-14).
They are, however, **derived from the Beta maṣāḥǝft material above**:
redistributions of the Beta-derived content carry the attribution and
share-alike obligations stated there, and the Dillmann-derived table
additionally carries the NonCommercial term. Do not strip this notice.

## Cross-reference

See also the "Third-party material" section of `bible-project/LICENSE`
(added 2026-12-14, PR #64), which records the same Beta maṣāḥǝft /
CC BY-SA 4.0 position for the Meqabyan texts held under
`sources/meqabyan/`. The DillmannData CC BY-SA-NC 4.0 terms stated here
come from the DillmannData files themselves and govern
`dillmann/dillmann_entries.csv`.
