# Corpus Expansion Scope — prepared 2026-11-30

**RULED 2026-12-04 (Kit, main chat): ALL FOUR TIERS — exactly 100 books.**
The ingestion workstream is open; plan and step order in
`CORPUS_EXPANSION_WORKSTREAM.md`, ruling recorded in NOTATION_LEDGER.md §15.
One correction flagged at workstream opening: enumerating the Tier 1 list
below item by item yields 20 named books (Daniel additions counted as 3),
not 22. **Step 0 reconciliation SETTLED 2026-12-06** (ledger §15): the
Prayer of Azariah and the Song of the Three count as two books, and Tobit
promotes in both complete editions (BA + S) — Tier 1 = 22 exactly, total
100 as ruled. Also settled there: the dataset's "2 Esdras" is Esdras B and
is not promoted; Tier 1's 2 Esdras is the appendix book (acquisition).

Kit's directives (2026-11-30, main chat):
- Include the apocryphal books; he believes the total is closer to 100 than 66.
- Include the Gospel of Thomas and the Gospel of Mary Magdalene (Gnostic tradition).
- Ethiopian Orthodox source text = the Book of Enoch (confirmed by Kit).

Current state: the corpus `books` table holds exactly 66 (39 OT + 27 NT).
Most Apocrypha source texts already sit in the LXX witness table (Tobit in both
recensions, Judith, Wisdom, Sirach, Baruch, Epistle of Jeremiah, 1–4 Maccabees,
1 Esdras, Psalms of Solomon, Odes, Susanna, Bel and the Dragon in both Greek
forms) — those need promotion to full corpus books plus the
rendering/alignment pipeline, not text acquisition.

## A counted path to exactly 100 (Kit's pick governs every tier)

| Tier | Contents | Count | Running total |
|---|---|---|---|
| 0 | Current canon | 66 | 66 |
| 1 | Union-of-traditions additions: Tobit, Judith, Wisdom, Sirach, Baruch, Epistle of Jeremiah, 1–4 Maccabees, 1 Esdras, 2 Esdras, Esther additions, Daniel additions (Susanna, Bel and the Dragon, Prayer of Azariah/Song of the Three), Psalm 151, Prayer of Manasseh, Psalms of Solomon, Odes | 22 | 88 |
| 2 | Gnostic gospels directed by Kit: Gospel of Thomas, Gospel of Mary Magdalene | 2 | 90 |
| 3 | Ethiopic uniques: Enoch, Jubilees, Meqabyan I, Meqabyan II, Meqabyan III | 5 | 95 |
| 4 | Early-church books carried in the great codices / Apostolic Fathers orbit: 2 Enoch (Slavonic), Ascension of Isaiah, Apocalypse of Peter, Shepherd of Hermas, Epistle of Barnabas | 5 | **100** |

Notes / counting choices (all Kit's to change):
- Tier 3 counts the three Meqabyan as three books; counting them as one work
  gives 98, which is why earlier in-chat estimates landed at ~93–95 depending
  on the convention.
- Tier 4 is the only tier not anchored in any living canon; it is offered
  purely because Kit's stated target is ~100. Hermas and Barnabas both stand
  in Codex Sinaiticus; the Apocalypse of Peter was treated as scripture by
  Clement of Alexandria and appears in the Muratorian fragment.
- Gospel of Mary is fragmentary (pages 1–6 and 11–14 lost) and must be carried
  honestly as a fragment. Thomas survives complete in Coptic with Greek
  fragments. Neither is in the LXX table; public-domain translations exist
  for both, fitting the project's source rule.
- Enoch survives complete only in Ge'ez; public-domain English text
  (Charles, 1917) is available.

## What changes when Kit picks a tier set
- The "100% complete" corpus status reopens as a new ingestion workstream:
  promote/acquire source texts → run rendering + alignment pipeline per book →
  extend lexicon. No change to the existing 66 books' data.
- BibleApp QA end condition 2 (CEG cleanup NOT_DONE, empty battery list) is
  unaffected and remains the separate downstream hold.
