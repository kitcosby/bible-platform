# Works Cited — Bible Project

The authorities this project cites: the corpus source texts and lexica the
database is built from, and the academic references designated for the
lexicon and grammar work. Data sources are public-domain per the project
rule (see README.md: "Public-domain sources only. No NIV, no HALOT."). Two licensed exceptions, both admitted by Kit's ruling of 2026-12-14: the Beta maṣāḥǝft Ge'ez texts (CC BY-SA 4.0) and the DillmannData lexicon encoding (CC BY-SA-NC 4.0); see LICENSE, "Third-party material."

## Grammar references — academic resources

Designated by Kit Cosby, 2026-11-12, as the project's academic grammar
resources (from his own bookshelf; the reference standard for grammar
questions in the lexicon-and-grammar prong, alongside the corpus's own
morphology data):

- Mounce, William D. *Basics of Biblical Greek Grammar*. Grand Rapids, MI:
  Zondervan. (Copy held in Kit's library; edition not recorded.)
- Pratico, Gary D., and Miles V. Van Pelt. *Basics of Biblical Hebrew
  Grammar*. Grand Rapids, MI: Zondervan. (Copy held in Kit's library;
  edition not recorded.)

## Corpus source authorities

- Open Scriptures Hebrew Bible (OSHB) — Hebrew text and morphology codes;
  the Strong's crosswalk for the `words` table.
- Brown–Driver–Briggs (BDB) — Hebrew lexicon glosses (`glosses` table).
- Strong, James. *The Exhaustive Concordance of the Bible* — Strong's
  numbering, kept as a foreign key into the dictionary forms.
- King James Version (KJV) — English rendering corpus (`kjv_words`,
  `kjv_renderings`).
- CrossWire SWORD KJVA module (KJV 1769 with Apocrypha, KJV2003
  Project, module v3.1, 2023) — English rendering source for the
  Tier 1 Apocrypha books (`ingest_tier1_english.py`); base text public
  domain, module under CrossWire's general public license. Staged at
  `sources/kjva/` with provenance README.
- Young, Robert. *Young's Literal Translation* (YLT) — the literal English
  rendering the computed-YLT work is measured against.
- Brenton, Lancelot C. L. *The Septuagint with Apocrypha* (1844) — English
  bridge for the Septuagint (LXX) witness layer.
- Robinson, Maurice A. — parsed Textus Receptus Greek New Testament
  (Robinson–Pierpont tradition), the NT Greek basis.
- SBL Greek New Testament (SBLGNT) and the Byzantine textform — NT variant
  witnesses carried in the corpus.
- Dodson, John Jeffrey. *A Greek-English Lexicon of the New Testament*
  (compiled from Abbott-Smith 1922, Berry 1897, Souter 1917, and Strong
  1890) -- brief and longer English glosses keyed by Strong's number
  (`strongs_gloss_fallback` table, CR-009 pass 5: consulted only when a
  Strong's number carries no LXX gloss). Public domain (dedication,
  2010); machine-readable edition: biblicalhumanities/
  Dodson-Greek-Lexicon (`dodson.csv`, CC0 1.0), conversion by Ulrik
  Sandborg-Petersen.
- STEP Bible (Tyndale House, Cambridge). *TBESG - Translators Brief
  lexicon of Extended Strongs for Greek* (STEPBible.org; the brief
  lexicon is based on Abbott-Smith's definitions, edited to conform
  with the extended Strongs) -- Unicode Greek headwords and name
  meanings keyed by Strong's number (CR-009 pass 6: Route E headword
  matching for the lemma -> Strong's bridge, and the literal name
  meanings in the `strongs_name_meaning` table). CC BY 4.0; used
  locally under the licence's attribution terms and not redistributed
  with this repository, per the source's request.
- Beta maṣāḥǝft: Manuscripts of Ethiopia and Eritrea (Universität Hamburg) — Ge'ez text of Meqabyan I–III (EOTC printed text), TEI editions, CC BY-SA 4.0. The project's first licensed (non-public-domain) source, admitted by Kit's ruling of 2026-12-14; the corpus-expansion exclusion of Meqabyan I–III (2026-12-06) stood on no public-domain text being in hand.
- DillmannData (Beta maṣāḥǝft: Manuscripts of Ethiopia and Eritrea, Universität Hamburg; TraCES project) — TEI encoding of Dillmann, Christian Friedrich August. *Lexicon Linguae Aethiopicae* (Leipzig: T. O. Weigel, 1865), the Ge'ez lexicon behind the `tables/dillmann/` table and the Meqabyan unknown-words passes (2026-12-14). The 1865 text is public domain; the digital encoding is licensed CC BY-SA-NC 4.0 (Attribution-ShareAlike-NonCommercial), as declared in the source files' own licence elements — the NonCommercial term is stricter than the CC BY-SA 4.0 terms of the Meqabyan texts cited above.
- Wikisource (English), Translation: namespace — community draft translations of 2 and 3 Meqabyan, made via Amharic; CC BY-SA 4.0. English rendering source for books 94–95 (`kjv_words`), ingested 2026-12-19 under Kit's 2026-12-14 Option-2 ruling with the permanent label "Wikisource community draft translation (CC BY-SA 4.0), via Amharic" (`ingest_meqabyan_english.py`; record at `sources/meqabyan/WIKISOURCE_INGEST_2026-12-19.md`). Retrieved 2026-12-14 via the MediaWiki API; archived at `sources/meqabyan/wikisource/`. The draft's name substitutions were replaced at ingest by transliterations of the Ge'ez names under Kit's 2026-12-19 name ruling. Book 93 (1 Meqabyan) is held: its Wikisource page covers only Ge'ez chapters 1–7.

## Transmission and scribal-practice references

Secondary scholarship the gloss work cites for how Ge'ez texts vary in
transmission — the authority for which spelling differences count as
recognised scribal variants when a residue form is graded against a
glossed target:

- Kogan, Leonid. "Additions and Corrections to Wolf Leslau's
  *Comparative Dictionary of Ge'ez* (1987–2017)." *Journal of the
  American Oriental Society* 139.4 (2019). Cited in gloss evidence
  (route `kogan_2019`) from 2026-12-21: its note quoting LLA 1014 on
  taʕaggala settled ወተዓገልዎሙ (2M 6:8), and its Hebrew cognate
  ḥäläd 'lifespan' supported the ruling on ወሐልደዋ.
- Bazezew, Fikremariam, and Abba Daniel Assefa. "Polygenetic Errors in
  the Ethiopic Witnesses of the Epistle to the Galatians." *e-Journal
  of Linguistics* 18.2 (2024). DOI: 10.24843/e-jl.2024.v18.i02.p01.
  Open access. A collation of 16 Ge'ez Galatians manuscripts classifying
  the scribal errors scribes produce independently — transposition,
  banalization, incongruity of grammatical number, omission of letters,
  polar errors, and metathesis — adopted 2026-12-21 as the project's
  typology for grading spelling-variant chains in the Meqabyan gloss
  layer (checklist: `SCRIBAL_ERROR_TYPOLOGY_2026-12-21.md` in the gloss
  work files).
