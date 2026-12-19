# Wikisource 2 Meqabyan — draft parse against the Ge'ez grid (2026-12-19)

Prepared under Kit's 2026-12-14 ruling (Option 2: ingest books 94–95
only; book 93 held) and his 2026-12-19 name ruling (a transliteration
is sufficient if a translation is not available). **This is a draft
parse map only. Nothing has been ingested; the database was not
touched.** Source: `wikisource/translation-2-meqabyan.txt` (English
Wikisource, `Translation:2 Meqabyan`, retrieved 2026-12-14 via the
MediaWiki API, CC BY-SA 4.0), read against `bible_v2.db` (`verses`,
`meqabyan_words`, `meqabyan_gloss`) for book 94. Method follows the
1 Meqabyan parse (`WIKISOURCE_PARSE_1MEQABYAN_DRAFT.md`): anchor
pinning by names and distinctive content, HIGH/MEDIUM/LOW grades,
fusion/split accounting per chapter.

## Headline finding

Unlike book 93's page — which stops at Ge'ez chapter 7 — **the
2 Meqabyan page is complete and chapter-true.** It carries all 21
chapters, and Wikisource chapter *n* corresponds to grid chapter *n*
for every *n* = 1–21: each draft chapter opens on its grid chapter's
opening content (verified at 1:1, 2:1, 3:1, 4:1, 5:1, 12:11, 21:17
and throughout), and the per-chapter character/token ratios sit in
one band (9.3–12.1 chars per Ge'ez token; book mean ≈10.6, the same
ratio the 1 Meqabyan complete chapters show). No chapter is missing,
doubled, or displaced. Within chapters the draft tracks the grid
verse-for-verse with a small number of fusions and exactly one local
transposition (13:2–3). This book can be ingested on the normal
Tier 1 pattern with the remap below.

## Counts

| Side | Chapters | Units / verses |
|---|---|---|
| Wikisource 2 Meqabyan | 21 | 421 numbered units |
| Ge'ez grid book 94 | 21 | 433 verses (6,651 tokens) |

Chapter-level mapping is complete and unambiguous: WS chapter *n* ↔
grid chapter *n*, *n* = 1–21. Per-chapter accounting (units / grid
verses / GAP verses):

| Ch | WS units | Grid verses | GAPs | Note |
|---|---|---|---|---|
| 1 | 13 | 13 | 0 | verse-for-verse |
| 2 | 11 | 11 | 0 | verse-for-verse |
| 3 | 29 | 29 | 0 | verse-for-verse |
| 4 | 32 | 32 | 0 | verse-for-verse |
| 5 | 18 | 19 | 1 | one fusion (5:3+4) |
| 6 | 24 | 24 | 0 | verse-for-verse |
| 7 | 8 | 9 | 1 | grid 7:9 has no draft text anywhere |
| 8 | 24 | 26 | 2 | one fusion of three verses (8:23–25) |
| 9 | 27 | 28 | 1 | one fusion (9:8+9) |
| 10 | 28 | 29 | 1 | one fusion (10:26+27) |
| 11 | 25 | 26 | 1 | one fusion (11:10+11) |
| 12 | 15 | 15 | 0 | verse-for-verse |
| 13 | 14 | 16 | 2 | two fusions (13:1+2, 13:10+11); one transposition (13:2–3) |
| 14 | 36 | 36 | 0 | verse-for-verse |
| 15 | 21 | 21 | 0 | verse-for-verse |
| 16 | 14 | 16 | 2 | draft skips printed number [9] (no text lost); one fusion of three (16:14–16) |
| 17 | 12 | 12 | 0 | verse-for-verse |
| 18 | 14 | 14 | 0 | verse-for-verse |
| 19 | 15 | 15 | 0 | verse-for-verse |
| 20 | 14 | 14 | 0 | verse-for-verse |
| 21 | 27 | 28 | 1 | draft skips printed number [9]; grid 21:9 has no draft unit |

Totals reconcile exactly: 421 units, each assigned to exactly one
grid verse; 421 + 12 GAP verses = 433 grid verses, all accounted
for. **Splits: none** — no grid verse receives two units. Several
draft units are printed as continuations of the previous unit
(trailing/leading “…”: 10:3–4, 11:17–19, 15:4–6, 16:11–12, 19:2–4,
20:2–4, 21:4–5 and others), but each numbered unit still aligns to
its own grid verse, so the continuation marks are punctuation, not
seams. **Fusions: eight units** carry more than one grid verse
(5:3, 8:23, 9:8, 10:26, 11:10, 13:1, 13:9, 16:15 in draft numbering).
Of the 12 GAP verses, ten are fragments or short verses folded into
a neighbouring unit (named in the table); **two have no draft text
at all**: grid **7:9** (the king goes to bury the righteous' corpses
and does not find them — God hid them; the draft's ch. 7 ends at
7:8) and grid **21:9** (multiplied livestock become the enemy's
plunder; the draft prints no unit [9] in ch. 21 and no unit carries
the verse's substance).

Confidence over the 421 units:

- **HIGH — 235 units** pinned by a name anchor or a distinctive
  content match to a single grid verse.
- **MEDIUM — 182 units** assigned by sequence inside a run whose
  offset is fixed by anchors at both ends, or whose content matches
  the grid verse without a unique anchor.
- **LOW — 4 units** where the draft's rendering diverges enough that
  the assignment rests on sequence position alone (14:13, 14:14,
  14:20, 21:18).

## Hardest seams

1. **Ch. 13 — a two-verse transposition and a mid-sentence split.**
   Draft unit [2]'s content is grid 13:4 (God's reproach worse than
   men's, God's anger worse than a king's) and unit [3]'s is grid
   13:3 (souls given to the fire, to be saved from heaven's fire).
   The identifications are HIGH — the content is distinctive — but
   the draft (or its source) presents the two verses in the opposite
   order from the grid. Ingest must assign by content here, not by
   sequence. Later in the chapter, units [12] and [13] split grid
   13:14–15 between them mid-sentence (unit [12] ends without a
   main verb); each is assigned to one verse and the seam inside
   the pair is unlocated beyond that.
2. **Ch. 14:11–15 — the cord-of-Sheol passage is rendered loosely.**
   The Ge'ez develops one image across five verses: a cord (ሀብለ
   ሲኦል) woven for the sinner from his mother's womb, growing with
   him, put on his neck at death, dragging all sinners' souls from
   the ends of heaven to the river of Sheol. The draft reworks the
   passage into sin-and-demons imagery; verses 14:13 and 14:14 are
   assignable by sequence only (LOW), 14:11–12 and 14:15 by
   sequence plus partial anchors (MEDIUM). No offset change is
   involved — anchors at 14:10 and 14:16 fix both ends — but a
   word-level alignment inside 14:11–15 should not be trusted.
3. **Ch. 16 — a skipped printed number and a three-verse tail
   fusion.** The draft prints units [1]–[8], then [10]–[15]: there
   is no unit [9]. The text sequence is nevertheless continuous —
   printed [10] is grid 16:9 (the horn's blast, the Garden of Joy) —
   so the skip is a numbering slip, not lost text. At the tail,
   printed [15] fuses grid 16:14 with the two fragment verses 16:15
   (3 tokens) and 16:16 (5 tokens). Ingest must key on this remap,
   never on the draft's printed numbers.
4. **Ch. 21 — the skipped number [9] is a real gap.** As in ch. 16
   the draft prints no [9]; here, unlike ch. 16, a verse's substance
   is missing with it: grid 21:9 (multiplied livestock become the
   enemy's plunder, because you did not do God's will) has no draft
   unit. Printed [10] is grid 21:10 exactly. Grid 21:18 is also a
   six-token fragment whose draft unit is the translator's
   expansion (LOW).
5. **Grid 7:9 — a whole verse with no draft counterpart.** The
   draft's ch. 7 ends at the king trembling until dawn (7:8). The
   Ge'ez continues one more verse (he goes to the place where the
   righteous' corpses were cast, does not find them, and would bury
   them; God hid them). Nothing in ch. 8's opening carries it.
   At ingest, 7:9 simply receives no English text.
6. **Ch. 5:3–4 — the 'five years' numeral.** Unit [3] fuses grid
   5:3 ('they lived doing thus') with the one-token verse 5:4
   (ዓመተ, 'years'). The draft reads 'five years'; the numeral has no
   counterpart in the extracted grid tokens of 5:3–4 (it may stand
   in the source as a numeral glyph the tokeniser did not carry,
   or come from the Amharic intermediary). The fusion itself is
   certain — the name anchor at 5:5 pins the far side.

Two smaller draft-side features, recorded so ingest is not
surprised by them: (i) ch. 4 unit [26]'s second half — a defeat of
the Amalekites, Philistines and Syrians and 'five hundred horses
that wore breastplates' — has no counterpart in grid 4:26–27 (the
grid says only 'horses that wear iron'); it is an expansion carried
inside an otherwise certain unit. (ii) The draft inserts a refrain
'do not walk on the path of Satan' at 10:1, 10:2, 10:4 and 10:7
with no Ge'ez counterpart in those verses. (iii) Number drift at
3:9: the grid's 'third and fourth generation… mercy to generations'
is rendered 'seven generations… ten thousand generations'. None
of these moves a seam.

## Name audit

Every proper name in the draft was checked against the Ge'ez at its
mapped verse. Most stand as transliterations or genuine
translations: Meqabees (መቃቢስ), Tseerutsaydan (ጺሩጻይዳን), Riemat
(ሬማት), Jabbok (ኢያቦቅ), Mesopotamia (መሰጴጦምያ), Samaria (ሰማርያ),
Gilead's neighbours Syria (ሶርያ) and Jerusalem (ኢየሩሳሌም), the
gentilics (Edomites, Amalekites, Philistines, Moabites, Chaldeans),
Baal-Peor (ብኤል ፌጎር), Gideon (ጌዴዎን), Samson (ሶምሶን), Barak
(ባርቅ), Deborah (ዲቦራ), Judith (ዮዲት), Daniel (ዳንኤል), Zebulun
(ዛብሎን), Macedonia (መቄዶንያ), Sidon (ሲዶና), Achaia (አካይያ),
Tarshish (ተርሴስ), Jericho (ኢያሪኮ), Joshua (ኢያሱ, at 8:23 and
21:17), Gibeon (ገባዖን), the five peoples of 8:25 (ከናኔዎን, ኤዊዎን,
ኬጤዎን, ፌሬዜዎን, ኢያቡሴዎን), Adam (አዳም), Balak (ባላት/ባላቅ), Zippor
(ሶፎር), Balaam (በለዓም), Amalek (አማሌቅ), Jacob (ያዕቆብ), Moses
(ሙሴ), Aaron (አሮን), Korah (ቆሬ — the gloss layer's Dillmann entry
reads 'Core (Num. 16)'), Asaph (ዓሳፍ), Levi (ሌዊ), Abraham
(አብርሃም), Isaac (ይስሐቅ), Samuel (ሳሙኤል), Elijah (ኤልያስ), Solomon
(ሰሎሞን), Cain (ቃየን), Seth (ሴት), Nun (ነዌ), David (ዳዊት), Satan
(ሰይጣን), the Devil (ዲያብሎስ), Zion (ጽዮን). Two draft forms are
transliteration variants of the layer's spelling and stand:
'Thilimyakos' (12:13) for ጥልምያኮስ — the layer reads '(name of the
angel of death:) Talmiyakos'; and 'Re`ay / Ra`ay' (2:1, 3:24) for
ረዓይ — with the caveat that ረዓይ is in Dillmann a common noun,
'seer, prophet' (raʾāyi), used as the prophet's designation rather
than a personal name; the draft's transliteration of it stands
either way.

Note on method: the gloss layer's `proper_name` flag proved
unreliable in this book (only 8 forms flagged, most of them false
positives — e.g. ዘሞዓ at 4:27 carries a manuscript colophon string
as its 'gloss'). The audit was therefore done by reading every
verse, not by trusting the flag.

### Substitutions — the draft renders a different name than the Ge'ez carries

Under Kit's 2026-12-19 ruling, each of these is replaced at ingest
by a transliteration of the Ge'ez name:

| WS location | Draft renders | Ge'ez | Gloss layer | Proposed transliteration |
|---|---|---|---|---|
| 4:1 | "Joshua" | ሆሤዕ | "Hosea" (Dillmann: hoseʿ, n. pr.) | **Hosea** |
| 1:7 | "Gilead" | ጌላቡሄ | "Mount Gilboa" (n. pr., mountain range) | **Gilboa** |
| 8:13 | "the Devil" | ሰብላንዮስ | "inter nomina Satanae" — one of the names of Satan | **Seblanyos** |
| 9:2 | "the Devil" | ሰብልያኖስ | variant of the same name cluster (cf. ሰብሎንዮስ among Satan's names; a second entry reads "Sabellius") | **Seblyanos** |
| 8:8 | "Samaria" (2nd occurrence: 'presents from Samaria') | ሶርያ (አሰበ እምሶርያ, 'tribute from Syria') | — | **Syria** |

On 4:1: Hoshea was also Joshua's birth name (Num 13:16), which may
explain the draft's choice — but the name on the Ge'ez page is
ሆሤዕ, Hosea, in a list of deliverers (Gideon, Samson, Barak,
Deborah, Judith follow), and the ruling replaces it with the
Ge'ez name's transliteration. On 8:13/9:2: the Ge'ez twice gives
Meqabees' tempter a proper name — 'his teacher Seblanyos' (8:13),
'your teacher Seblyanos' (9:2, who misled our father Adam) — and
the draft flattens both to 'the Devil'. The two Ge'ez spellings
differ by one letter and are treated here as one name in two
spellings; ingest should carry each verse's own spelling.

### Names dropped into description (no name carried in the draft)

| WS location | Draft renders | Ge'ez | Proposed transliteration |
|---|---|---|---|
| 8:9 | "the flowing sea" | ባሕረ ተከዜ (the Sea of Takaze) | **Takaze** |
| 8:9 | "the regions of the nomads" | ደወለ ቄዳር (the border of Kedar) | **Kedar** |
| 21:5 | "a cordia or a cypress tree" | ዓርዘ ሊባኖስ (cedars of Lebanon) | **Lebanon** (render 'cedars of Lebanon') |

## Remap table — every grid verse

Grid verse → WS unit, with the unit's confidence and anchor
evidence. GAP rows name the unit the verse is folded into (or state
that no draft text exists). Unit openings are truncated to ~80
characters.

### Chapter 1

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:1:1 (16t) | WS 2:1:1 | HIGH | names Mesopotamia/Syria/Jabbok (ኢያቦቅ) and Jerusalem square match grid 1:1 — “This is a book that tells how Meqabees found the Israelites in Mesopotamia, whic…” |
| 94:1:2 (27t) | WS 2:1:2 | HIGH | allies Syrians/Edomites/Amalekites + camped Samaria to Jerusalem = grid 1:2 — “Because the Syrians, the Edomites, and the Amalekites were united with the Moabi…” |
| 94:1:3 (12t) | WS 2:1:3 | MEDIUM | sequence; Israel sinned, Moabite sent, sword — “When the children of Israel did wrong, the Lord aroused Meqabees, the man of Moa…” |
| 94:1:4 (10t) | WS 2:1:4 | MEDIUM | sequence; 'swore by their crimes' matches ተሰካተዩ በማዕሌቶሙ — “Because of this, the enemies of the Lord and the nations bragged over His honore…” |
| 94:1:5 (14t) | WS 2:1:5 | HIGH | Philistines (ኤሎፍሊ) and Edomites camped; hypocrisy re the Word — “The Philistines and the Edomites camped there; the Lord sent them because the pe…” |
| 94:1:6 (12t) | WS 2:1:6 | HIGH | name Riemat (ሬማት) of Moab — “The country of Meqabees is Riemat, which is part of Moab; he arose from his coun…” |
| 94:1:7 (25t) | WS 2:1:7 | HIGH | place ጌላቡሄ (draft 'Gilead' — see Name Audit); silver/gold/chariots/horses list — “They camped in the region of Gilead, which is the lot of Mesopotamia up to Syria…” |
| 94:1:8 (11t) | WS 2:1:8 | HIGH | 'blood like water' distinctive — “They came together and crushed the fortress; those who lived in it shed blood li…” |
| 94:1:9 (22t) | WS 2:1:9 | HIGH | 'hut in a vineyard' (ልገተ ዓቃቤ ቀምሕ) distinctive — “They made Jerusalem like a hut in a vineyard (a temporary shelter); he made a vo…” |
| 94:1:10 (10t) | WS 2:1:10 | HIGH | flesh of servants to beasts/birds of heaven (Ps 79 echo) — “They made the flesh of your friends and the corpses of your servants food for th…” |
| 94:1:11 (22t) | WS 2:1:11 | HIGH | orphans/widows, fetuses from bellies, kidneys-and-mind, Satan — “They robbed the orphans and the widows; without fearing the Lord, they acted as …” |
| 94:1:12 (17t) | WS 2:1:12 | MEDIUM | sequence; return rejoicing with plunder — “They returned to their own country rejoicing because they had worked evil agains…” |
| 94:1:13 (9t) | WS 2:1:13 | MEDIUM | sequence; entered houses, celebration and song — “When they returned and entered their houses, they made celebrations, songs, and …” |

### Chapter 2

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:2:1 (17t) | WS 2:2:1 | HIGH | name Re`ay (ረዓይ) the prophet at grid 2:1 — “The prophet called Re`ay told him this: "Rejoice today for a little while during…” |
| 94:2:2 (6t) | WS 2:2:2 | HIGH | 'my horses are swift' (ረዋጽያነ አፍራስየ) distinctive — “Will you say, ‘My horses are swift, and therefore I will escape by running’?” |
| 94:2:3 (11t) | WS 2:2:3 | HIGH | 'swifter than vultures' (አንስርት) distinctive — “I tell you: the people who follow you are swifter than vultures. You will not es…” |
| 94:2:4 (31t) | WS 2:2:4 | HIGH | iron clothes; heart sickness, itching (ሲሕ), rheumatism (አበቅ) — “Will you say, ‘I wear iron clothes, so spears and bows cannot hurt me’? The Lord…” |
| 94:2:5 (17t) | WS 2:2:5 | MEDIUM | sequence; heart sickness, helper lacking, name's memory destroyed — “"You have aroused My anger. I shall bring heart sickness upon you; you will lack…” |
| 94:2:6 (44t) | WS 2:2:6 | HIGH | 'blink of an eye' twice; grass before wind; dust scattered — “"Because you hardened your mind and elevated yourself over My country, when I qu…” |
| 94:2:7 (14t) | WS 2:2:7 | MEDIUM | sequence; anger, Creator unacknowledged, none spared — “For you have aroused My anger and did not acknowledge your Creator; I shall negl…” |
| 94:2:8 (23t) | WS 2:2:8 | HIGH | repent with tears and weeping, clean heart — “"And now, turn away from all the sin you have committed. If you turn from your s…” |
| 94:2:9 (13t) | WS 2:2:9 | HIGH | wore ash (ሐመደ) and mourned at that time — “At that time, Meqabees wore dust and mourned before the Lord because of his sin,…” |
| 94:2:10 (24t) | WS 2:2:10 | HIGH | eyes open and never sleep; ears open; word performed at once — “For His eyes are revealed and He does not withhold; His ears are opened and He d…” |
| 94:2:11 (17t) | WS 2:2:11 | HIGH | cast off clothes, sackcloth (ሠቅ), ash on head, wept — “He cast off his clothes, wore sackcloth, sprinkled dust on his head, and cried a…” |

### Chapter 3

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:3:1 (7t) | WS 2:3:1 | HIGH | prophet from Riemat near Syria = grid 3:1 — “And the prophet came from Riemat and spoke to him (for Riemat, which is part of …” |
| 94:3:2 (14t) | WS 2:3:2 | HIGH | dug a pit, in it up to his neck, bitter weeping — “He (Meqabees) dug a pit and entered it up to his neck, weeping bitter tears; he …” |
| 94:3:3 (44t) | WS 2:3:3 | HIGH | Judah, Riemat, Meqabees the Moabite official; 'I sent you by My will' — “And the Lord told the prophet: "Return from the land of Judah to Riemat, to the …” |
| 94:3:4 (6t) | WS 2:3:4 | HIGH | greed/treachery/lust triad (ስስዕታ ወዝሙታ ወጽልሑታ) — “"For that city saddened Me with all its greed, treachery, and lustfulness."” |
| 94:3:5 (23t) | WS 2:3:5 | MEDIUM | sequence; cast away by your hand; children you fathered — “"I neglected and cast her away by your hand. And now, the Lord has forgiven your…” |
| 94:3:6 (12t) | WS 2:3:6 | MEDIUM | sequence; doubters not disciplined for repentance — “"As those who doubt are not disciplined enough to enter repentance, do not be a …” |
| 94:3:7 (13t) | WS 2:3:7 | MEDIUM | sequence; whole-heart repentance admired — “However, those who enter into repentance with their whole mind and do not return…” |
| 94:3:8 (19t) | WS 2:3:8 | HIGH | 'You are My wealth' (እሊዓየ አንትሙ) distinctive — “Those who return to their Creator, the Lord, with discipline, mourning, sadness,…” |
| 94:3:9 (37t) | WS 2:3:9 | HIGH | father's sin visited on children / mercy to generations saying — “He told the arrogant Meqabees when he returned to Him in repentance after being …” |
| 94:3:10 (20t) | WS 2:3:10 | MEDIUM | sequence; covenant accepted because of the children — “"And now I will establish My oath with you because of these children you have fa…” |
| 94:3:11 (38t) | WS 2:3:11 | HIGH | came out of the pit (ወጽአ እምግብ) and bowed to the prophet — “At that time, he came out of the pit and bowed to the prophet. He swore, saying:…” |
| 94:3:12 (23t) | WS 2:3:12 | MEDIUM | sequence; 'I had not heard the prophets' word' — “"I am a sinner who lived firmly in my sin, in the hardness of my mind and the ar…” |
| 94:3:13 (14t) | WS 2:3:13 | MEDIUM | sequence; none of your kindred confessed before you — “The prophet told him, "As there were none from your kindred before you who confe…” |
| 94:3:14 (23t) | WS 2:3:14 | HIGH | leave idol worship; bowed at the prophet's feet — “"But now, leave your idol worship and return to knowing the Lord so that your re…” |
| 94:3:15 (7t) | WS 2:3:15 | MEDIUM | sequence; returned home doing as commanded — “And he returned to his house, doing exactly as the Lord commanded him.” |
| 94:3:16 (12t) | WS 2:3:16 | HIGH | removed sorcery, diviners, magicians list (ሰገለ ወጠዖተ ወማርያነ ወመጥዓውያን ወመሰግላን) — “Meqabees turned his body to the worship of the Lord; he removed from his house t…” |
| 94:3:17 (16t) | WS 2:3:17 | HIGH | captured children from Jerusalem examined morning and evening — “Morning and evening, just as the fathers do, he would examine the children he ha…” |
| 94:3:18 (6t) | WS 2:3:18 | MEDIUM | sequence; appointed knowledgeable ones over his house — “From the children he had captured, he appointed knowledgeable ones over his hous…” |
| 94:3:19 (31t) | WS 2:3:19 | HIGH | appointed teachers for the young children; Israel's order heard from captives — “He also appointed knowledgeable children to teach the smaller children, showing …” |
| 94:3:20 (21t) | WS 2:3:20 | HIGH | destroyed sanctuaries/idols; goat sacrifices morning and evening — “He destroyed those mosques, the idols, and the sorcery, as well as the sacrifice…” |
| 94:3:21 (15t) | WS 2:3:21 | MEDIUM | sequence; sacrificed at every hour, believed they saved him — “He destroyed the idols he used to worship and believe in, those he sacrificed to…” |
| 94:3:22 (8t) | WS 2:3:22 | MEDIUM | sequence; did not scorn anything they told him — “Previously, it seemed to him that they saved him in all things, and he did not s…” |
| 94:3:23 (5t) | WS 2:3:23 | MEDIUM | sequence; short closing 'Meqabees quit those works' — “But Meqabees quit those works.” |
| 94:3:24 (30t) | WS 2:3:24 | HIGH | name Ra`ay (ረዓይ) 'after he heard the words of Ra`ay' — “After he heard the words of Ra`ay (the prophet), he completed his work in repent…” |
| 94:3:25 (24t) | WS 2:3:25 | HIGH | names Abraham, Isaac, Jacob; covenant of their fathers remembered — “When the Lord heard that they were seized and abused by the nations who brought …” |
| 94:3:26 (8t) | WS 2:3:26 | MEDIUM | sequence; saved, they forget and return to idols — “But when He saved them, they would forget the Lord who saved them from tribulati…” |
| 94:3:27 (23t) | WS 2:3:27 | MEDIUM | sequence; nations aroused, they cry, He forgives — “Then He would arouse nations against them to bring tribulation. When they were s…” |
| 94:3:28 (12t) | WS 2:3:28 | MEDIUM | sequence; protected, they return to sin again — “But once He protected them, they again returned to sin, saddening Him with the w…” |
| 94:3:29 (23t) | WS 2:3:29 | HIGH | nations named: Philistines, Moab, Midian, Syria, Egypt; princes raised — “So He would arouse against them the Moabites, Philistines, Syrians, Midianites, …” |

### Chapter 4

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:4:1 (3t) | WS 2:4:1 | HIGH | name ሆሤዕ at grid 4:1 — draft renders 'Joshua' (see Name Audit) — “In the time of Joshua, there was a day when the Lord saved them.” |
| 94:4:2 (3t) | WS 2:4:2 | HIGH | name Gideon (ጌዴዎን) — “In the time of Gideon, there was a day when He saved them.” |
| 94:4:3 (23t) | WS 2:4:3 | HIGH | names Samson, Barak, Deborah, Judith (ሶምሶን ወባርቅ ወዲቦራ ወዮዲት) — “In the time of Samson, and in the time of Deborah, Barak, and Judith, there were…” |
| 94:4:4 (6t) | WS 2:4:4 | MEDIUM | sequence; 'because God loved them He saved them' — “And because God loved them, He would save them from those who brought tribulatio…” |
| 94:4:5 (14t) | WS 2:4:5 | MEDIUM | sequence; peace in land, seed, multiplying flocks — “They would be totally at peace in all the work He accomplished for them; they we…” |
| 94:4:6 (21t) | WS 2:4:6 | MEDIUM | sequence; bless livestock, eye of mercy, children of the righteous — “He would bless their plants and their livestock for them, for He looked upon the…” |
| 94:4:7 (9t) | WS 2:4:7 | MEDIUM | sequence; when evil in works, cast into enemies' hands — “But at the time they were evil in their works, He would cast them into the hands…” |
| 94:4:8 (11t) | WS 2:4:8 | MEDIUM | sequence; destroyed, they seek Him and return — “And when He destroyed them, they would seek Him in worship; they would return fr…” |
| 94:4:9 (22t) | WS 2:4:9 | HIGH | 'flesh and blood', misleading thoughts of this world, demons — distinctive — “And when they returned with their complete reasoning, He would atone for their s…” |
| 94:4:10 (12t) | WS 2:4:10 | MEDIUM | sequence; Meqabees heard the Order, moved to repentance — “But when Meqabees heard of this Order that the Lord worked in His place of worsh…” |
| 94:4:11 (28t) | WS 2:4:11 | MEDIUM | sequence; did not scorn the good works Israel did — “After he saw and heard this, he did not scorn doing good works; he did not scorn…” |
| 94:4:12 (12t) | WS 2:4:12 | MEDIUM | sequence; Meqabees straightened his works, kept the Law — “Meqabees likewise straightened his works; he kept His Law, and he lived firmly i…” |
| 94:4:13 (13t) | WS 2:4:13 | MEDIUM | sequence; boasted like Israel in keeping the Law — “At that time, after he heard all the works in which the children of Israel boast…” |
| 94:4:14 (9t) | WS 2:4:14 | MEDIUM | sequence; urged kindred and children to keep the commands — “He urged his kindred and children to live firmly in the commands of the Lord and…” |
| 94:4:15 (20t) | WS 2:4:15 | HIGH | a Moabite by people, yet kept Israel's prohibitions — distinctive — “He forbade what Israel forbade, and he heard and kept the Law that Israel kept. …” |
| 94:4:16 (18t) | WS 2:4:16 | HIGH | tithes, firstborn of flock/herd/donkeys, face toward Jerusalem — “He sent forth tithes; he gave the firstborn of all he owned from his cows, sheep…” |
| 94:4:17 (9t) | WS 2:4:17 | MEDIUM | sequence; offering list: sin, vow, peace, continual — “He offered sin offerings and vow sacrifices—sacrifices by which welfare is done,…” |
| 94:4:18 (18t) | WS 2:4:18 | MEDIUM | sequence; firstfruits; gave to the appointed Levite (ለሌ ዋሲ) — “He gave his first crops; he crushed and poured the grapes as Israel pours them. …” |
| 94:4:19 (22t) | WS 2:4:19 | MEDIUM | sequence; temple furnishings list, oil for the lamps, curtain — “He built a candlestick, a bowl, a seat, a tent, and the four links of rings. He …” |
| 94:4:20 (17t) | WS 2:4:20 | MEDIUM | sequence; as Israel lived in the Law and was not neglected — “Just as they did good works while they lived firmly in His Order and Law—and the…” |
| 94:4:21 (17t) | WS 2:4:21 | MEDIUM | sequence; prayed to be kept with chosen Israel — “He prayed to the Lord, the Creator of Israel, every time, that He might be his T…” |
| 94:4:22 (20t) | WS 2:4:22 | HIGH | prayer for a place in Zion and a house in Jerusalem; destruction spoken by the prophets — “Again he prayed that He might give his children a place in Zion and a house in J…” |
| 94:4:23 (12t) | WS 2:4:23 | MEDIUM | sequence; keep me in my going out and coming in — “He prayed that the Lord would not destroy his children in this world and that He…” |
| 94:4:24 (29t) | WS 2:4:24 | MEDIUM | sequence; Moabites under Meqabees pleased to believe — “The kindred of the Moabite people under the authority of Meqabees were pleased t…” |
| 94:4:25 (7t) | WS 2:4:25 | MEDIUM | sequence; they come to hear his judgments — “They would come to hear the charity and truthful judgments of Meqabees.” |
| 94:4:26 (12t) | WS 2:4:26 | MEDIUM | wealth/slaves/camels/horses in iron = grid 4:26; the unit's second half (a defeat of Amalekites/Philistines/Syrians, 'five hundred horses') has no grid counterpart — draft expansion, see dossier — “He had much wealth; he had female and male slaves, camels, and donkeys. He had f…” |
| 94:4:27 (12t) | WS 2:4:27 | HIGH | 'from the time he worshipped the Lord... no one defeated him' = grid 4:27 — “He prevailed from the time he began worshipping the Lord onward; when he went to…” |
| 94:4:28 (17t) | WS 2:4:28 | HIGH | enemies come in their idols' power, curse by their idols' names, trust in the Lord — “His enemies would come in the power of their idols to fight him; they would call…” |
| 94:4:29 (11t) | WS 2:4:29 | MEDIUM | sequence; defeated enemies, ruled peoples under him — “When he did this and defeated his enemies, he ruled the people under his authori…” |
| 94:4:30 (7t) | WS 2:4:30 | HIGH | revenge for the wronged; judge for the orphan (እጓለ ማውታ) — “He would take revenge and destroy the enemies of the wronged; he judged with tru…” |
| 94:4:31 (11t) | WS 2:4:31 | HIGH | widows received, hungry fed, naked clothed — triad — “He would receive widows in their time of trouble; he gave his food to satisfy th…” |
| 94:4:32 (18t) | WS 2:4:32 | HIGH | tithes to the house of the Lord; 'Meqabees rested in goodness' closes the life — “He was pleased with the work of his hands; he gave money without grudging and ga…” |

### Chapter 5

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:5:1 (19t) | WS 2:5:1 | HIGH | died leaving small children (ኀደገ ዕጐሊሁ ውሉደ ንዑሳነ); they kept the house's order — “He died leaving his children who were small, and they grew up as their father ta…” |
| 94:5:2 (25t) | WS 2:5:2 | MEDIUM | sequence; feared the Lord, alms, comforted widows/orphans — “They feared the Lord and gave alms to the poor. They kept all the trusts their f…” |
| 94:5:3 (4t) | WS 2:5:3 | HIGH | fusion: unit covers grid 5:3 ('they lived doing thus') + 5:4 (ዓመተ 'years'); sequence pinned both sides — “They lived for five years while doing these things.” |
| 94:5:4 (1t) | GAP → WS 2:5:3 | — | one-token verse ዓመተ 'years' completes 5:3; the draft's unit [3] reads 'They lived for five years while doing these things' — the numeral 'five' has no counterpart in the extracted grid tokens of 5:3–4 |
| 94:5:5 (14t) | WS 2:5:4 | HIGH | name Tseerutsaydan (ጺሩጻይዳን), king of the Chaldeans — “After this, the Chaldean king, Tseerutsaydan, came. He destroyed their whole cou…” |
| 94:5:6 (25t) | WS 2:5:5 | MEDIUM | sequence; plundered; seized to their country; adultery/insult/greed list — “He plundered all their money. The invaders lived firmly in all evil works and si…” |
| 94:5:7 (18t) | WS 2:5:6 | HIGH | ate carrion, blood, what a beast tore (ወብትከ); no law from the Torah (ኦሪት) — “They ate what a beast had bitten, blood, and carcasses—everything that a scaveng…” |
| 94:5:8 (12t) | WS 2:5:7 | MEDIUM | sequence; did not know the Creator who brought them from the womb — “They did not know the Lord their Creator, who brought them forth from their moth…” |
| 94:5:9 (25t) | WS 2:5:8 | HIGH | married father's wives, aunts, sisters — distinctive list — “They married their aunts and their father’s wives (stepmothers); they turned to …” |
| 94:5:10 (6t) | WS 2:5:9 | HIGH | 'all their roads are slippery and darkness' (ዳኅፅ ወጽልመት) — “All their roads are dark and slippery, and their work is sin and adultery.” |
| 94:5:11 (34t) | WS 2:5:10 | HIGH | 'works not written in this book' (ኢትጽሕፈ ውስተ ዝንቱ መጽሐፍ) distinctive — “But the children of Meqabees kept their Order; they would not eat what a scaveng…” |
| 94:5:12 (6t) | WS 2:5:11 | MEDIUM | sequence; short 'nothing the Lord loves was found among them' — “All the works the Lord God loves were not found among them.” |
| 94:5:13 (35t) | WS 2:5:12 | HIGH | name Baal-Peor (ብኤል ፌጎር); deaf and dumb; smith's work of silver and gold — “Furthermore, they would worship an idol called Baal-Peor; they trusted it as if …” |
| 94:5:14 (2t) | WS 2:5:13 | HIGH | litany: 'it does not eat or drink' = grid 5:14 verbatim sense — “It does not eat or drink.” |
| 94:5:15 (2t) | WS 2:5:14 | HIGH | litany: 'it does not kill or give life' = grid 5:15 — “It does not kill or save.” |
| 94:5:16 (2t) | WS 2:5:15 | MEDIUM | litany: 'it does not plant or sweep away' = grid 5:16 — “It does not plant or uproot.” |
| 94:5:17 (2t) | WS 2:5:16 | HIGH | litany: 'it does not harm or do good' = grid 5:17 — “It does not harm its enemy or benefit its friend.” |
| 94:5:18 (2t) | WS 2:5:17 | MEDIUM | litany: 'it does not impoverish or enrich' = grid 5:18 — “It does not impoverish or honor.” |
| 94:5:19 (10t) | WS 2:5:18 | HIGH | closing: 'does not chastise or forgive, only a snare for the lazy Chaldeans' = grid 5:19 — “It is a hindrance that misleads the lazy Chaldeans; yet it does not chastise or …” |

### Chapter 6

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:6:1 (9t) | WS 2:6:1 | HIGH | Tseerutsaydan arrogant, appointed priests of falsehood for his idols — “The enemy of God, Tseerutsaydan, who was arrogant, appointed priests of falsehoo…” |
| 94:6:2 (4t) | WS 2:6:2 | MEDIUM | sequence; sacrifices and libations to them — “He would offer sacrifices to them and pour out wine (grapes) for them.” |
| 94:6:3 (5t) | WS 2:6:3 | HIGH | 'it seemed to him they were eating and drinking' = grid 6:3 — “And it seemed to him as if the idols were actually eating and drinking.” |
| 94:6:4 (14t) | WS 2:6:4 | MEDIUM | sequence; cattle at dawn, sacrifices morning and evening — “When dawn broke, he would give them cows, donkeys, and heifers; he offered sacri…” |
| 94:6:5 (11t) | WS 2:6:5 | MEDIUM | sequence; forced others to sacrifice to his idols — “Furthermore, he would harass and force other people to sacrifice to his idols; i…” |
| 94:6:6 (24t) | WS 2:6:6 | HIGH | children of Meqabees handsome (ሠናያን), worshipped the Creator; priests sought to mislead them — “When they saw that the children of Meqabees were handsome and that they worshipp…” |
| 94:6:7 (13t) | WS 2:6:7 | MEDIUM | sequence; kept their father's command, feared the Lord — “Because they kept their father’s command, remained firm in doing good works, and…” |
| 94:6:8 (5t) | WS 2:6:8 | MEDIUM | sequence; bound, insulted, robbed — “Consequently, the priests bound them, insulted them, and robbed them.” |
| 94:6:9 (8t) | WS 2:6:9 | HIGH | told King Tseerutsaydan they refused sacrifice and bowing — “They told King Tseerutsaydan that the children refused to sacrifice or bow down …” |
| 94:6:10 (14t) | WS 2:6:10 | HIGH | king angry and grieved; 'offer sacrifice to my idols' — “Because of this, the king was provoked to anger; he was grieved and commanded th…” |
| 94:6:11 (8t) | WS 2:6:11 | HIGH | refusal speech: 'we will not answer you in this matter' — “But they spoke and told him, "We will not answer you in this matter, and we will…” |
| 94:6:12 (8t) | WS 2:6:12 | MEDIUM | sequence; terrified them with threats, could not overcome — “He tried to terrify them with many threats, yet he was unable to overcome them, …” |
| 94:6:13 (6t) | WS 2:6:13 | HIGH | lit a fire, cast them in, they gave up their souls — “He lit a fire and cast them into it, and they gave up their bodies for the Lord.” |
| 94:6:14 (17t) | WS 2:6:14 | HIGH | appeared after death holding swords, at night, on his royal bed; great fear — “After they died, they arose and appeared to him at night, drawing their swords w…” |
| 94:6:15 (14t) | WS 2:6:15 | MEDIUM | sequence; 'my lords, what should I do for you? do not take my life' — “He said, "My lords—tell me truly—what should I do for you? Do not take my life i…” |
| 94:6:16 (40t) | WS 2:6:16 | HIGH | long speech: Creator, Gehenna with your father the Devil, 'as you burned us in fire' — “They told him all that was required of him, saying, "Remember that the Lord was …” |
| 94:6:17 (10t) | WS 2:6:17 | MEDIUM | sequence; created heaven, earth, sea and all in them — “For He is the one who created all things: the Earth, the Heaven, the sea, and ev…” |
| 94:6:18 (8t) | WS 2:6:18 | HIGH | sun, moon, stars (ፀሐየ ወወርኀ ወከዋክብተ) — “And He is the one who created the moon, the sun, and the stars; the Lord is the …” |
| 94:6:19 (16t) | WS 2:6:19 | HIGH | no other god in heaven above or earth below; kills and gives life, chastises and forgives — “For there is no other creator besides Him in Earth or Heaven; He is capable of a…” |
| 94:6:20 (8t) | WS 2:6:20 | HIGH | 'none can snatch from His hand; ruler of heaven and earth' — “"As He is the one who rules Earth and Heaven, there is no one who can escape fro…” |
| 94:6:21 (28t) | WS 2:6:21 | HIGH | none transgresses His command but you and the arrogant; Satan blinded their hearts; Gehenna with no exit — “None of the creation He made has departed from His command, except for you, who …” |
| 94:6:22 (16t) | WS 2:6:22 | HIGH | 'Satan your teacher (ሰይጣን መምህረከ) taught you this evil work' — “Your teacher is Satan, who taught you this evil work so that you might do evil a…” |
| 94:6:23 (8t) | WS 2:6:23 | MEDIUM | sequence; you made yourself like your Creator, not knowing Him — “For you make your own self like your Creator, the Lord, yet you did not know the…” |
| 94:6:24 (18t) | WS 2:6:24 | MEDIUM | sequence; arrogant in idols until the Lord humbles you — “You are arrogant in your idols and the work of your hands, until the Lord makes …” |

### Chapter 7

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:7:1 (22t) | WS 2:7:1 | HIGH | woe: you do not know the Creator; regret that profits not in Sheol's distress — “Woe to you who do not know the Lord who created you; woe to your idols which are…” |
| 94:7:2 (25t) | WS 2:7:2 | HIGH | no exit forever; idols breathless, neither harm nor benefit — “You will have no exit from there for eternity—you and your priests who sacrifice…” |
| 94:7:3 (25t) | WS 2:7:3 | HIGH | work of human hands; Satan speaks in them (ይትናገር ሰይጣን); Gehenna of fire — “Woe to you who sacrifice to them, for they are the work of human hands where Sat…” |
| 94:7:4 (7t) | WS 2:7:4 | MEDIUM | sequence; short 'nothing will profit you; you err' — “Because you do not know that nothing will profit you, you do wrong and you err.” |
| 94:7:5 (18t) | WS 2:7:5 | HIGH | animals, beasts and dogs better than you; only one death — distinctive — “As for the animals that the Lord created to be food for you—even dogs and beasts…” |
| 94:7:6 (11t) | WS 2:7:6 | HIGH | you die and are judged again in Gehenna's fire with no exit — “But since you will die and receive hardship in the fire of Gehenna where there i…” |
| 94:7:7 (5t) | WS 2:7:7 | HIGH | 'having spoken this they departed and were hidden' = grid 7:7 — “Having spoken this, they departed and were hidden from him.” |
| 94:7:8 (9t) | WS 2:7:8 | HIGH | Tseerutsaydan in great fear, trembling, until dawn = grid 7:8; grid 7:9 has no draft counterpart (GAP) — “But Tseerutsaydan remained where he was, trembling and seized by a deep terror; …” |
| 94:7:9 (19t) | GAP → — none — | — | the king goes to where the righteous' corpses were cast, does not find them, and would bury them — God hid them. No draft unit in ch. 7 (or the opening of ch. 8) carries this content; the draft's ch. 7 ends at grid 7:8 |

### Chapter 8

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:8:1 (4t) | WS 2:8:1 | MEDIUM | sequence; chapter opens on the arrogant king: 'went in pride and arrogance of heart' — “He lived firmly established in the malice and arrogance of his mind.” |
| 94:8:2 (13t) | WS 2:8:2 | HIGH | iron called firm; Daniel (ዳንኤል) saw it of his kingdom — “And as iron is called "firm"—just as Daniel saw it regarding his kingdom—he turn…” |
| 94:8:3 (5t) | WS 2:8:3 | MEDIUM | sequence; in all sloth and harassment — “He lived firmly in evil, in all his laziness, and in the harassment of people.” |
| 94:8:4 (5t) | WS 2:8:4 | MEDIUM | sequence; what was spoken before he devours — “He totally destroyed what was spoken of formerly, and he consumed the wealth of …” |
| 94:8:5 (11t) | WS 2:8:5 | HIGH | remnant trampled underfoot; diligent like his father the Devil, stiff-necked — “For he was diligent in evil, like his father the Devil who strengthened his reso…” |
| 94:8:6 (12t) | WS 2:8:6 | MEDIUM | sequence; 'my days have become like the days of heaven' (draft reads 'Sun') — “He said, "My era has become like the era of the Sun"—yet he did not know the Lor…” |
| 94:8:7 (6t) | WS 2:8:7 | HIGH | 'he thought the sun rises from him' (ይሠርክ ፀሐይ) distinctive — “And in his mind, he thought that the Sun originated from him.” |
| 94:8:8 (14t) | WS 2:8:8 | HIGH | names Zebulun (ዛብሎን), Macedonia (መቄዶንያ), Samaria; camped and raised an army — “He rose up in power; he camped in the portion of the Tribe of Zebulun and began …” |
| 94:8:9 (21t) | WS 2:8:9 | HIGH | Sidon (ሲዶና), Achaia (አካይያ) taxed, messengers to the Indian Sea; Kedar and Takaze rendered descriptively (Name Audit) — “He camped in the regions of the nomads and reached as far as Sidon; he placed a …” |
| 94:8:10 (5t) | WS 2:8:10 | MEDIUM | sequence; exalted his neck to heaven — “And likewise, he elevated his pride even unto Heaven.” |
| 94:8:11 (7t) | WS 2:8:11 | MEDIUM | sequence; would not lower his head; in all evil and boasting — “He lived firmly in arrogance and evil, yet he would not humble his own self.” |
| 94:8:12 (10t) | WS 2:8:12 | MEDIUM | sequence; his paths to slipperiness, darkness, bloodshed — “His path led toward darkness, slipperiness, crime, and arrogance; toward the she…” |
| 94:8:13 (18t) | WS 2:8:13 | MEDIUM | sequence; all his ways what the Lord hates; teacher Seblanyos rendered 'the Devil' (Name Audit); orphans made to cry — “All his works were what the Lord hates. He acted according to the robbery and si…” |
| 94:8:14 (6t) | WS 2:8:14 | MEDIUM | sequence; kings of nations subdued under his hand and killed — “He defeated and destroyed the kings of peoples by his authority.” |
| 94:8:15 (9t) | WS 2:8:15 | MEDIUM | sequence; enemy chiefs and many peoples subdued and taxed — “He ruled over the chiefs of enemies and many peoples, and he taxed them accordin…” |
| 94:8:16 (8t) | WS 2:8:16 | HIGH | 'from the sea of Tarshish to the sea of Jericho' (ባሕረ ተርሴስ / ባሕረ ኢያሪኮ) — “Even if he destroyed, he did not stop; there was no person from whom he did not …” |
| 94:8:17 (30t) | WS 2:8:17 | HIGH | bows to idols; eats carrion, blood, torn flesh (ወብትከ); no justice in his ways — “He would bow to idols; he would eat what was found dead, blood, and what was cut…” |
| 94:8:18 (16t) | WS 2:8:18 | MEDIUM | sequence; no fear of the Lord before his eyes — “As he did all that he desired, there was no fear of the Lord before him; he live…” |
| 94:8:19 (14t) | WS 2:8:19 | MEDIUM | sequence; the Lord will repay him as he did evil to his fellow — “He did not act like his Creator; and just as he did evil to his companion when h…” |
| 94:8:20 (20t) | WS 2:8:20 | HIGH | the Lord's revenge saying: proud who keep not His command, memory erased from the earth — “As the Lord has said: "I shall take revenge and destroy sinful persons who do no…” |
| 94:8:21 (5t) | WS 2:8:21 | MEDIUM | sequence; the wicked repaid as they did evil — “And just as evil persons did evil things, they shall receive their hardship.” |
| 94:8:22 (6t) | WS 2:8:22 | MEDIUM | sequence; good follows those who do good — “But as commanded by the Lord, good works shall follow those who perform good wor…” |
| 94:8:23 (8t) | WS 2:8:23 | HIGH | fusion: unit covers grid 8:23 (Joshua destroyed Canaan's kings at one time), 8:24 (sun stood at Gibeon by his prayer), 8:25 (sun mid-heaven; armies destroyed; feet on necks; cave and stone) — “For just as Joshua destroyed the five Canaanite kings in a cave in one day, and …” |
| 94:8:24 (16t) | GAP → WS 2:8:23 | — | folded into the draft's single Joshua unit [23] |
| 94:8:25 (27t) | GAP → WS 2:8:23 | — | folded into the draft's single Joshua unit [23] |
| 94:8:26 (6t) | WS 2:8:24 | HIGH | closing verse: 'so shall it find those who angered the Lord with evil works' = grid 8:26 — “Tribulation like this shall find all persons who grieve the Lord with their evil…” |

### Chapter 9

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:9:1 (16t) | WS 2:9:1 | HIGH | O man, dust and ashes (መሬት ወሐመድ), worms in your grave — distinctive — “O you weak man, who are not God—why are you proud? You who are seen today as a m…” |
| 94:9:2 (22t) | WS 2:9:2 | HIGH | teacher Seblyanos (ሰብልያኖስ, rendered 'the Devil'); Sheol follows you; Adam misled — see Name Audit — “For your teacher is the Devil, who brings the hardship of sin back upon himself …” |
| 94:9:3 (9t) | WS 2:9:3 | HIGH | refused prostration (አበየ ሰጊደ) before Adam, stiffened neck — “Because he strengthened his pride and made himself arrogant, he refused to bow b…” |
| 94:9:4 (7t) | WS 2:9:4 | MEDIUM | sequence; you also refused to bow to your Creator — “You also have refused to bow before your Creator, the Lord, just as your teacher…” |
| 94:9:5 (9t) | WS 2:9:5 | MEDIUM | sequence; you go as your predecessors who knew not their God — “Like your ancestors before you, who did not know their Creator in worship and we…” |
| 94:9:6 (10t) | WS 2:9:6 | HIGH | He took revenge; they descended into Sheol for evil works on earth — “Just as He took revenge and destroyed them because of the evil works they did in…” |
| 94:9:7 (5t) | WS 2:9:7 | MEDIUM | sequence; short 'you also shall descend into Gehenna like them' — “You also will descend into Gehenna just like them.” |
| 94:9:8 (14t) | WS 2:9:8 | HIGH | fusion: unit covers grid 9:8 + 9:9 (the one-token verse መንግሥታት 'kingdoms' completes 9:8's phrase 'authority over kingdoms') — “Since you have aroused His anger and neglected to worship the Lord who gave you …” |
| 94:9:9 (1t) | GAP → WS 2:9:8 | — | one-token verse መንግሥታት 'kingdoms' completing 9:8's phrase |
| 94:9:10 (25t) | WS 2:9:9 | HIGH | examined whether you do His will; if your ways are good He blesses all your hand takes — “You do not act according to His Will, and so He examines you. But if you do good…” |
| 94:9:11 (25t) | WS 2:9:10 | HIGH | peace in going out and coming in, fruit of the womb, flocks and stores — “You will be at peace in your coming and going, in the children born of your natu…” |
| 94:9:12 (29t) | WS 2:9:11 | HIGH | if you refuse to hear His word: no escape from His hand; His judgment is righteous — “However, if you will not hear the Word of the Lord nor live firmly in His Law—li…” |
| 94:9:13 (8t) | WS 2:9:12 | HIGH | 'nothing is hidden; all is revealed before His eyes' distinctive — “All is totally revealed before Him; nothing is hidden from His sight.” |
| 94:9:14 (8t) | WS 2:9:13 | HIGH | 'taker of kings' authority, overturner of the mighty thrones' — “He is the one who takes away the authority of kings and overturns the thrones of…” |
| 94:9:15 (6t) | WS 2:9:14 | HIGH | 'raiser of the lowly, lifter of the fallen' — “He is the one who elevates those who were brought low and lifts up those who hav…” |
| 94:9:16 (20t) | WS 2:9:15 | HIGH | looser of the bound, raiser of the dead whose flesh became dust; dew of mercy — “He is the one who looses the bound and raises the dead. As the dew of pardon is …” |
| 94:9:17 (11t) | WS 2:9:16 | MEDIUM | sequence; raises evildoers to the resurrection of judgment, will repay them — “Having raised and judged those who worked evil, He will take them toward Gehenna…” |
| 94:9:18 (11t) | WS 2:9:17 | MEDIUM | sequence; destroys their seed on earth; transgressors of the Law — “For they are those who destroyed the Lord’s Order and His Law, and He will destr…” |
| 94:9:19 (13t) | WS 2:9:18 | MEDIUM | sequence; the righteous' path is hard; sinners shun their counsel — “As the work of kind persons is more difficult than the work of sinners, sinners …” |
| 94:9:20 (10t) | WS 2:9:19 | HIGH | 'as heaven is far from earth, so the righteous' ways from sinners'' — distinctive simile — “As the Heavens are distant from the Earth, so is the work of the righteous dista…” |
| 94:9:21 (14t) | WS 2:9:20 | MEDIUM | sequence; sinners' works list: robbery, adultery, greed, drunkenness — “The work of sinners is robbery, sin, adultery, iniquity, greed, and treachery; i…” |
| 94:9:22 (24t) | WS 2:9:21 | HIGH | rushing to shed blood; orphan weeping; eating blood, carrion, pig and camel flesh; woman in her blood — distinctive list — “It is the rushing toward the shedding of blood and toward useless destruction; i…” |
| 94:9:23 (15t) | WS 2:9:22 | HIGH | sinners' path = Satan's wide snare (መርበብተ ሰይጣን) to eternal destruction — “All this is the work of sinners; it is the trap of Satan, a wide and prepared pa…” |
| 94:9:24 (25t) | WS 2:9:23 | HIGH | righteous' path narrow: humility, love, peace, fasting, prayer, purity; abstaining from carrion and torn flesh — “But the path of the righteous is totally narrow; it leads toward welfare, innoce…” |
| 94:9:25 (19t) | WS 2:9:24 | MEDIUM | sequence; they keep from all unclean food and hated works — “They keep from what was not commanded by the Law, from eating disgusting food, a…” |
| 94:9:26 (7t) | WS 2:9:25 | MEDIUM | sequence; short 'the righteous distance themselves from all such works' — “As for the righteous, they distance themselves from all works that the Lord does…” |
| 94:9:27 (5t) | WS 2:9:26 | MEDIUM | sequence; He loves them, has mercy, saves from all tribulation — “He loves them and shall keep them from all their tribulation, guarding them like…” |
| 94:9:28 (9t) | WS 2:9:27 | HIGH | 'Satan rules the sinners, for they keep his law and order' = grid 9:28, chapter close — “For they keep His Order and His Law and all that He loves; but Satan rules the s…” |

### Chapter 10

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:10:1 (14t) | WS 2:10:1 | MEDIUM | sequence; kings and rulers: fear the Lord who created and kept you (draft adds its 'path of Satan' refrain, no grid counterpart) — “Fear the Lord who created you and kept you until today; and you, the nobles and …” |
| 94:10:2 (6t) | WS 2:10:2 | MEDIUM | sequence; walk in His law and judgment — “Live in the Law and Command of the Lord who rules all; do not walk on the path o…” |
| 94:10:3 (16t) | WS 2:10:3 | HIGH | Balak son of Zippor (ባላት ወልደ ሶፎር); Israel came toward Amalek to inherit Canaanites/Hittites/Perizzites — “As in the time when the children of Israel came toward Amalek to inherit the cou…” |
| 94:10:4 (24t) | WS 2:10:4 | HIGH | 'whom you curse is cursed, whom you bless blessed; I will give you much gold and silver to honour you' — “"Whom you curse is cursed, and whom you bless is blessed." Do not go on Satan’s …” |
| 94:10:5 (14t) | WS 2:10:5 | HIGH | Balaam came hoping for the hire of iniquity; Balak showed him Israel's camp — “For Balaam came making his reward for sorcery a motivation, and Balak the son of…” |
| 94:10:6 (13t) | WS 2:10:6 | HIGH | divination altars, sacrifices, slaughtered sheep and oxen to curse Israel — “For he performed his pessimism (divinations), offered his sacrifices, and slaugh…” |
| 94:10:7 (11t) | WS 2:10:7 | HIGH | the Lord turned the curse into a blessing by His word — “But the curse was returned as a blessing; since the Lord did not wish for him to…” |
| 94:10:8 (19t) | WS 2:10:8 | HIGH | 'who bless you blessed, who curse you cursed; a people chosen; dwelling of the Beloved from heaven' — “"As you are the people the Lord chose, as you are the Lord’s Dwelling that shall…” |
| 94:10:9 (14t) | WS 2:10:9 | HIGH | Balak son of Zippor grieved and angry when Balaam blessed them — “When he blessed them, Balak the son of Zippor was grieved and angry, and he comm…” |
| 94:10:10 (14t) | WS 2:10:10 | MEDIUM | sequence; 'I will not curse what the Lord has blessed' — “For the people whom the Lord blessed had come to this country, and Balaam told h…” |
| 94:10:11 (34t) | WS 2:10:11 | HIGH | 'a house full of gold and silver' (ምልዓ ቢትኒ ወርቀ ወብሩር) distinctive — “Balak said to Balaam, "I desired that you would curse them for me, but you bless…” |
| 94:10:12 (16t) | WS 2:10:12 | MEDIUM | sequence; 'what the Lord puts in my mouth, that I speak' — “Balaam said, "What the Lord tells me to speak with my tongue, I will speak; for …” |
| 94:10:13 (14t) | WS 2:10:13 | MEDIUM | sequence; will not prefer wealth to his soul and curse a blessed people — “I will not curse a blessed people, for the Lord shall be angry with me if I love…” |
| 94:10:14 (18t) | WS 2:10:14 | HIGH | the Lord's word to their father Jacob: blessers blessed, cursers cursed — “As the Lord told their father Jacob: 'Let those who bless you be blessed and tho…” |
| 94:10:15 (13t) | WS 2:10:15 | HIGH | 'who curses you unjustly is cursed; make good your work and your way' = grid 10:15 — “"...and a person who curses you unjustly is cursed." Complete your path and your…” |
| 94:10:16 (15t) | WS 2:10:16 | HIGH | some of the ancients destroyed in the waters of the flood (በማየ አይህ) — “Do not be like those of old who grieved the Lord in their sin and whom He neglec…” |
| 94:10:17 (17t) | WS 2:10:17 | HIGH | destroyed by enemies' hands; kings captured with their prophets and Levites — “There are those whom He destroyed by the hands of their haters and enemies—evil …” |
| 94:10:18 (11t) | WS 2:10:18 | MEDIUM | sequence; brought to a foreign land they knew not; plundered; land destroyed — “They delivered them to a foreign country they did not know; they captured them, …” |
| 94:10:19 (10t) | WS 2:10:19 | HIGH | Jerusalem made like a ploughed field (ገራኀተ); walls and ramparts demolished — “For they demolished the walls and ramparts of the honored city, Jerusalem, and t…” |
| 94:10:20 (7t) | WS 2:10:20 | HIGH | priests captured (ካህናት ተጼወዉ); hands fell by the sword — “The priests were captured, the Law was demolished, and warriors fell in battle.” |
| 94:10:21 (12t) | WS 2:10:21 | HIGH | widows captured; did not weep for their dead husbands, being taken themselves — “The widows were captured; as they were taken, they wept for themselves, yet they…” |
| 94:10:22 (8t) | WS 2:10:22 | MEDIUM | sequence; children wept; elders shamed; no mercy to the grey-haired — “The children wept and the elders were shamed; they showed no mercy to the grey-h…” |
| 94:10:23 (26t) | WS 2:10:23 | HIGH | when the Lord is angry He first lets His sanctuary be destroyed (ነሢተ መቅደሱ) — distinctive — “They destroyed all they found in the country; they showed no mercy for beauty or…” |
| 94:10:24 (17t) | WS 2:10:24 | HIGH | Jerusalem again ploughed like a field (ገራህት) because they always anger their Creator — “Because they grieved their Creator constantly, the Lord neglected the children o…” |
| 94:10:25 (27t) | WS 2:10:25 | HIGH | names Abraham, Isaac, Jacob; not destroyed at once, for the fathers' sake — “He is kind to them because of their fathers, but He did not destroy them all at …” |
| 94:10:26 (6t) | WS 2:10:26 | HIGH | fusion: unit covers grid 10:26 ('double honour, in heaven and on earth') + 10:27 (the two-token verse መንግሥተ አድምዑ, 'kingdoms') — “And He appointed them to a twofold honor; they found two Kingdoms: on Earth and …” |
| 94:10:27 (2t) | GAP → WS 2:10:26 | — | two-token verse መንግሥተ አድምዑ 'kingdoms' folded into unit [26]'s 'two Kingdoms' |
| 94:10:28 (24t) | WS 2:10:27 | HIGH | kings and nobles in this passing world: remember those before you who inherited heaven's kingdom — “And you, the kings and nobles who live in this passing world: just as your fathe…” |
| 94:10:29 (16t) | WS 2:10:28 | MEDIUM | sequence; chapter close: straighten your work like the good kings before you — “And you, straighten your work, that He might straighten your Kingdom for you, an…” |

### Chapter 11

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:11:1 (37t) | WS 2:11:1 | HIGH | Moses the Lord's servant: humble intercession for the brother and sister who wronged him — “Think of the Lord’s servant Moses, who was not angered when he kept this people …” |
| 94:11:2 (14t) | WS 2:11:2 | MEDIUM | sequence; 'forgive me, Your sinner servant; forgive them' — “"For I have wronged You; forgive me Your servant who am a sinner, for You are Me…” |
| 94:11:3 (5t) | WS 2:11:3 | MEDIUM | sequence; short 'and so he atoned for those who wronged him' — “And Moses likewise atoned for the sin of his sister and brother who spoke agains…” |
| 94:11:4 (4t) | WS 2:11:4 | MEDIUM | sequence; short 'therefore he was called innocent (የዋሃ)' — “Because of this, he was called innocent.” |
| 94:11:5 (15t) | WS 2:11:5 | MEDIUM | sequence; loved above all the Levite brothers; priests appointed from them — “The Lord loved him more than all the priests who were his brothers; for He appoi…” |
| 94:11:6 (31t) | WS 2:11:6 | HIGH | children of Korah (ደቂቀ ቆሬ) who transgressed: earth sank them, down to Sheol alive with their tents — “But He also sank into the Earth the children of Korah who challenged him; He low…” |
| 94:11:7 (15t) | WS 2:11:7 | MEDIUM | sequence; if you do not transgress, He will keep your kingdom — “Unless you also destroy the Command of the Lord, the Lord will fulfill your desi…” |
| 94:11:8 (14t) | WS 2:11:8 | HIGH | children of Korah and Asaph (ወዓሳፍ) grumbled against Moses — “Asaph and the children of Korah who departed from Moses' command grumbled agains…” |
| 94:11:9 (11t) | WS 2:11:9 | HIGH | 'are we not children of Levi, doing the priesthood's work in the tent?' — “They grumbled, saying, "Are we not also children of Levi who perform the work of…” |
| 94:11:10 (18t) | WS 2:11:10 | HIGH | fusion: unit covers grid 11:10 (censers taken, fire not accepted, burned and melted like wax) + 11:11 (nothing remained but the bronze censers; their censers sanctified by their bodies' burning) — “They went and offered incense, taking their censers to burn it; but the Lord did…” |
| 94:11:11 (18t) | GAP → WS 2:11:10 | — | folded into unit [10]'s censer passage |
| 94:11:12 (18t) | WS 2:11:11 | HIGH | the Lord to Moses and Aaron: gather the censers into the tent for the house's service — “Because of this, the Lord told Aaron and Moses: "Gather those censers toward the…” |
| 94:11:13 (8t) | WS 2:11:12 | MEDIUM | sequence; the tent's service prepared: lampstand, basins, cherubim — “And he prepared the honored instruments of the Tent; he prepared the rings, the …” |
| 94:11:14 (13t) | WS 2:11:13 | MEDIUM | sequence; cups, snuffers, curtains, altar list — “He made the cups, the curtains, the grounds of the Tent for mobilization, the al…” |
| 94:11:15 (10t) | WS 2:11:14 | MEDIUM | sequence; offerings list: freewill, salvation, vow, sin, by-law — “They offered the sacrifices according to their agreement—the welfare offerings, …” |
| 94:11:16 (10t) | WS 2:11:15 | MEDIUM | sequence; short 'all He commanded Moses in the tent, so He commanded them' — “All that He commanded Moses, he commanded them to perform in the special Tent.” |
| 94:11:17 (25t) | WS 2:11:16 | HIGH | land flowing with milk and honey (ሐሊበ ወመዓረ); sworn to Abraham — “They did not scorn being ruled by their Creator, the Lord, so that His Name migh…” |
| 94:11:18 (5t) | WS 2:11:17 | HIGH | sworn to Isaac; witness established for Jacob (continuation unit) — “They did not scorn being ruled by their Creator, who swore to Isaac and establis…” |
| 94:11:19 (5t) | WS 2:11:18 | HIGH | for Moses and Aaron in the tent of witness (continuation unit) — “...and who established for Aaron and Moses the Tent where His worship is kept...” |
| 94:11:20 (20t) | WS 2:11:19 | HIGH | Samuel and Elijah (ሳሙኤል ወኤልያስ) in Jerusalem; the temple Solomon (ሰሎሞን) built — “...and who established His worship for both Elijah and Samuel in the Temple and …” |
| 94:11:21 (11t) | WS 2:11:20 | MEDIUM | sequence; a place of supplication and atonement for sin — “For the Temple is a place of supplication and atonement for sin for those who li…” |
| 94:11:22 (6t) | WS 2:11:21 | MEDIUM | sequence; where He hears the prayers of those who do His will (continuation unit) — “It is a place for those who do His Will, where He will hear their pleas...” |
| 94:11:23 (6t) | WS 2:11:22 | MEDIUM | sequence; where the Law of the Lord, holy one of Israel, is established — “...and the construction of the Law of the Lord that honored Israel.” |
| 94:11:24 (10t) | WS 2:11:23 | MEDIUM | sequence; sacrifices and incense for a sweet savour — “It is where sacrifices are offered and incense is burned, so that the Lord who h…” |
| 94:11:25 (17t) | WS 2:11:24 | HIGH | He speaks from above the mercy seat (መልዕልተ ምስሐል); glory shown to the chosen children of Jacob — “He would speak from the mercy seat (joiner) where He forgives in the special Ten…” |
| 94:11:26 (22t) | WS 2:11:25 | HIGH | transgressors like the children of Korah whom the earth swallowed; sinners to the eternal fire — “But those who ignored the Law of the Lord will be like the children of Korah who…” |

### Chapter 12

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:12:1 (22t) | WS 2:12:1 | HIGH | woe to the mighty of Israel (ኃያላነ እስራኤል) who kept not the tent commands; sin list — “Woe to you who did not keep the Law He commanded you in the Tent; woe to you nob…” |
| 94:12:2 (28t) | WS 2:12:2 | HIGH | anger kindled like chaff before fire, fire on the mountains, whirlwind scattering chaff — distinctive similes — “Because of this, My anger is kindled. Like chaff is burnt before a fire, and lik…” |
| 94:12:3 (18t) | WS 2:12:3 | MEDIUM | sequence; 'I will destroy all who do evil from before My face' — “The Lord who honored Israel said: "I shall likewise destroy all persons who work…” |
| 94:12:4 (15t) | WS 2:12:4 | MEDIUM | sequence; He loves those who love Him; do not be dull of heart — “He loves those who love Him; and for those who live firmly in His Command, He wi…” |
| 94:12:5 (14t) | WS 2:12:5 | MEDIUM | sequence; straighten yourselves to the Lord and be saved from your enemy — “Make your reasoning straight to be ruled by the Lord, and believe in Him so that…” |
| 94:12:6 (27t) | WS 2:12:6 | HIGH | 'when you call Me, behold, I am with you; I will save you and not neglect you' distinctive — “In your time of prayer, I tell you: Look, I am there with you in support. I shal…” |
| 94:12:7 (11t) | WS 2:12:7 | MEDIUM | sequence; He loves those who love Him; keeps the command-keepers as a trust — “He loves those who love Him, for He is a Pardoner and He is kind; He keeps those…” |
| 94:12:8 (22t) | WS 2:12:8 | HIGH | anger delayed many times; they are flesh and blood; souls return to their dust — “He holds back His anger many times; because He knows they are flesh and blood an…” |
| 94:12:9 (23t) | WS 2:12:9 | MEDIUM | sequence; brought from non-being; soul taken, earth returned to its place — “As He created them, bringing them from non-existence to life, they will not know…” |
| 94:12:10 (8t) | WS 2:12:10 | MEDIUM | sequence; short 'again He will bring them from non-being by His will' — “And again, His Will shall bring them from non-existence to life."” |
| 94:12:11 (15t) | WS 2:12:11 | HIGH | Tseerutsaydan, the Lord's transgressor, multiplied arrogance before the Lord — “But Tseerutsaydan, who denied the Lord, increased his arrogance before the Lord;…” |
| 94:12:12 (13t) | WS 2:12:12 | HIGH | 'my days are like the days of heaven; I am he who makes the sun rise; I will never die' — “He said, "My era has become like the era of Heaven; I am the one who sends forth…” |
| 94:12:13 (23t) | WS 2:12:13 | HIGH | the Angel of Death named Thilimyakos (ጥልምያኮስ) struck his heart; he died that hour — “Before he finished speaking this, the Angel of Death, whose name is Thilimyakos,…” |
| 94:12:14 (24t) | WS 2:12:14 | HIGH | the Chaldean king's army outside his city; found him dead; destroyed and plundered the country — “When the army of the Chaldean king had camped in the city and country squares wi…” |
| 94:12:15 (11t) | WS 2:12:15 | MEDIUM | sequence; chapter close: plundered all his wealth, burned his city, returned home — “They plundered all his wealth, took even his small money, burned his country wit…” |

### Chapter 13

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:13:1 (1t) | GAP → WS 2:13:1 | — | one-token connective ወእሙንቱሰ 'and as for them' opening the verse that unit [1] renders |
| 94:13:2 (12t) | WS 2:13:1 | HIGH | fusion: unit covers grid 13:1 (the one-token connective ወእሙንቱሰ 'and as for them') + 13:2 (the Maccabees, children of Meqabees, believed, gave their souls to death, refused idol sacrifice) — “But these five children of Meqabees, who believed, gave their bodies to death, r…” |
| 94:13:3 (12t) | WS 2:13:3 | HIGH | TRANSPOSED — unit's content is grid 13:3 (gave their souls to the fire to be saved from heaven's fire; this world passes) — “Knowing that this world will totally pass away and that its pleasures will not l…” |
| 94:13:4 (18t) | WS 2:13:2 | HIGH | TRANSPOSED — see dossier: unit's content is grid 13:4 (God's reproach worse than men's, God's anger worse than a king's) — “For they knew that to be upright with God surpasses being upright with men, and …” |
| 94:13:5 (19t) | WS 2:13:4 | HIGH | one day rejoicing in the Garden's courts better than thousands of years; one hour of Your pardon better than long days — “As they knew that being righteous in the Garden (Paradise) for one day is better…” |
| 94:13:6 (12t) | WS 2:13:5 | HIGH | man's days like a shadow, like wax before the fire's face — distinctive similes — “What is our era? It is like a shadow, or like passing wax that melts and perishe…” |
| 94:13:7 (9t) | WS 2:13:6 | HIGH | 'You, Lord, remain forever; Your years do not end; Your memory to generation after generation' (Ps 102 echo) — “But You, Lord, live forever; Your era is never fulfilled, and the mention of You…” |
| 94:13:8 (14t) | WS 2:13:7 | HIGH | the children of Meqabees thought all this; chose trust in the Lord; refused the carrion sacrifice — “The children of Meqabees thought on all this; refusing to eat a disgusting sacri…” |
| 94:13:9 (16t) | WS 2:13:8 | HIGH | gave their bodies to martyrdom knowing the dead rise and judgment follows the resurrection — “Knowing they would arise with the dead, and acting because of the Lord—knowing t…” |
| 94:13:10 (8t) | WS 2:13:9 | MEDIUM | fusion: unit covers grid 13:10 ('you who do not believe the resurrection of the dead, know from these') + 13:11 (the good men together gave their souls to death, knowing the later life surpasses this passing earthly life) — “You people who do not know or believe that the dead will rise—know that the Life…” |
| 94:13:11 (15t) | GAP → WS 2:13:9 | — | folded into unit [9] (the good men together gave their souls to death) |
| 94:13:12 (21t) | WS 2:13:10 | HIGH | believed; all passes; did not bow to idols or eat the sacrifice; gave their bodies to find thanks (ምዝጋና) from the Lord — “Because they believed in Him, knowing all shall pass, and because they did not b…” |
| 94:13:13 (30t) | WS 2:13:11 | HIGH | though they had wives and children (ብእሲት ወውሉድ) they did not know this world's taste; resurrection on the last day in soul and body — “Because they knew He would make them righteous in flesh and soul in a later era,…” |
| 94:13:14 (17t) | WS 2:13:12 | MEDIUM | pair seam with next unit: the two draft units split grid 13:14–15 mid-sentence; this unit carries 13:14's opening (keepers of the Lord's order, with the believing kings and rulers) — “And knowing that those who kept the Lord's Law—along with the nobles and kings w…” |
| 94:13:15 (26t) | WS 2:13:13 | MEDIUM | pair seam with previous unit: carries 13:15's completion (no sickness, sorrow or death; witnesses amid fire, seeing what comes after) — “shall live reigning for generations for many eras in the Kingdom of Heaven, wher…” |
| 94:13:16 (14t) | WS 2:13:14 | HIGH | faces shine seven times brighter than the sun (ምስብዒተ እምፀሐይ); joyful in His love at the resurrection — “Believing that their faces would shine seven times brighter than the Sun, and th…” |

### Chapter 14

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:14:1 (25t) | WS 2:14:1 | HIGH | Jews, Samaritans, Pharisees, Sadducees named; 'let us eat and drink, tomorrow we die' — “But the beliefs of the Samaritans and the Jews—the Sadducees who do not believe …” |
| 94:14:2 (7t) | WS 2:14:2 | HIGH | Samaritans: 'our flesh will not rise, for it becomes dust' — “The Samaritans say, "As our flesh will become dust, it won't arise."” |
| 94:14:3 (24t) | WS 2:14:3 | MEDIUM | sequence; the soul like wind, invisible; 'if souls rise we will believe' — “Because the soul was invisible like the wind or a distant voice—look, it is here…” |
| 94:14:4 (13t) | WS 2:14:4 | HIGH | beasts and worms eat the flesh in the grave; it is seen by all, becomes dust and ash — “But as beasts and worms will eat the flesh in the grave, our flesh is seen by al…” |
| 94:14:5 (15t) | WS 2:14:5 | HIGH | those who ate them also become dust, like grass, no trace found — “"Those beasts who ate the flesh will become dust, for they have been like grass;…” |
| 94:14:6 (19t) | WS 2:14:6 | HIGH | Pharisees: 'we believe the resurrection, but He clothes souls in heaven with another flesh, not the earth's' — “And the Pharisees say, "We believe the dead will rise; however, He will bring an…” |
| 94:14:7 (17t) | WS 2:14:7 | HIGH | Sadducees: 'once the soul leaves the flesh we shall not rise, neither soul nor flesh' — “But the Sadducees say, "After our soul has left our flesh, we won't arise with t…” |
| 94:14:8 (12t) | WS 2:14:8 | MEDIUM | sequence; they err greatly and speak blasphemy against God and His glory — “Because of this, they are totally in error, and as they speak insults against th…” |
| 94:14:9 (13t) | WS 2:14:9 | MEDIUM | sequence; no hope of salvation, not believing Him who justifies — “As they did not believe the Lord who honors them, they have no hope of being sav…” |
| 94:14:10 (18t) | WS 2:14:10 | HIGH | blind Jew addressed; made man in His image and likeness (በአርዓያሁ ወበአምሳሌሁ) — “O Jew who is blind in reasoning—when you were created from non-existence to life…” |
| 94:14:11 (24t) | WS 2:14:11 | MEDIUM | you will not escape His hand; you will rise unwilling and be judged unwilling; the cord-of-Sheol passage begins (ሀብለ ሲኦል) — rendered loosely in the draft — “Since you won't escape the Lord's authority, do not think such a thing; you will…” |
| 94:14:12 (20t) | WS 2:14:12 | MEDIUM | cord passage: woven for you in your mother's womb; as you grow it grows — anchors present, rendering loose — “For the sin found in demons, which demons place in your reasoning, is worked wit…” |
| 94:14:13 (11t) | WS 2:14:13 | LOW | cord passage: sequence only; the draft reworks the verse's content (demons/sin imagery) — “They place it in your body when you die, and it will bring hardship upon them fo…” |
| 94:14:14 (13t) | WS 2:14:14 | LOW | cord passage: sequence only; draft reworks (sinners seized, presented to demons) — “Just as there is sin in their mind, there are people who work sin being seized b…” |
| 94:14:15 (20t) | WS 2:14:15 | MEDIUM | all sinners' souls come from the ends of heaven; your cord pulls you and brings your soul to the river of Sheol — partial anchors — “All sinners' souls shall come from the edge of Heaven where they are, and your s…” |
| 94:14:16 (20t) | WS 2:14:16 | HIGH | your flesh raised sevenfold (ምስብዒተ) like our father Adam's flesh; the dew of mercy raises you — “After your flesh has lived separate from your soul, the Lord's dew of charity sh…” |
| 94:14:17 (18t) | WS 2:14:17 | MEDIUM | sequence; do not seem to mislead only others; you dwell in the grave in your error — “You who live in the grave, you also err in your error; let it not seem to you th…” |
| 94:14:18 (12t) | WS 2:14:18 | MEDIUM | sequence; who will leave you in the dust? He will raise you to repay your work — “He shall arouse you so He might give you your hardship according to the work you…” |
| 94:14:19 (14t) | WS 2:14:19 | MEDIUM | sequence; whether from the winds, the earth your dust, the fire your flame, it will come — “At that time—whether your nature be wind in wind, or water in water, or earth in…” |
| 94:14:20 (8t) | WS 2:14:20 | LOW | sequence; the spirit of life breathed on you in the garden of darkness — draft rendering diverges — “And if a soul that dwelt in you is what lived in Sheol, she shall come.” |
| 94:14:21 (7t) | WS 2:14:21 | HIGH | 'the souls of the righteous are shut in the Garden in joy' (ገነት በፍሥሐ) — “And the souls of the righteous that live in the Garden in glory shall come.” |
| 94:14:22 (12t) | WS 2:14:22 | HIGH | 'you, Jew, Samaritan, Pharisee, Sadducee, bound in darkness until your judgment' — four groups named — “But you—Jew, Samaritan, Pharisee, Sadducee—will live in Sheol until you are judg…” |
| 94:14:23 (11t) | WS 2:14:23 | MEDIUM | sequence; repaid according to your work, 'because you misled people' (ሉብኦ) — “At that time you will see that the Lord shall pay you hardship according to your…” |
| 94:14:24 (18t) | WS 2:14:24 | HIGH | 'the dead will not live; let us eat and drink, tomorrow we die'; sitting on Moses' seat (መንበረ ሙሴ) — “Saying, "The dead won't arise; since we will die, let us eat and drink"—and beca…” |
| 94:14:25 (15t) | WS 2:14:25 | MEDIUM | sequence; you know the Torah book and teach the books, yet mislead — “Without knowing the Law (Torah), you taught the words of the books; because of t…” |
| 94:14:26 (9t) | WS 2:14:26 | MEDIUM | sequence; better not to know the books' word than to mislead the Lord's people — “It would have been better if you didn't know the word of the books, while you le…” |
| 94:14:27 (19t) | WS 2:14:27 | HIGH | repaid by your work and the fruit of your lips (ፍሬ ከናፍሪከ); the Lord shows no partiality — “For the Lord does not show favoritism; He shall give the grace and glory He prep…” |
| 94:14:28 (16t) | WS 2:14:28 | MEDIUM | sequence; no escape from the Judge's hand; you and those you taught judged together — “There is nothing by which you will escape the authority of the Lord who shall ju…” |
| 94:14:29 (22t) | WS 2:14:29 | HIGH | the dead will rise; earth brings forth grass when the rain beats on it (ይዘብጣ ዝናም) — distinctive — “Know that the dead shall arise; and if they are people who kept His Law, they sh…” |
| 94:14:30 (23t) | WS 2:14:30 | MEDIUM | sequence; moist wood puts out leaves; wheat and barley bear fruit (continuation unit) — “As moist wood drinks dew and sends forth leaves when He satisfies the Earth with…” |
| 94:14:31 (22t) | WS 2:14:31 | MEDIUM | sequence; the conceived woman cannot shut her womb when labour seizes her (continuation unit) — “...and as it is not possible for a woman who has conceived to close and prevent …” |
| 94:14:32 (23t) | WS 2:14:32 | HIGH | the earth likewise cannot shut its womb; the dew from the Lord descends on it — parallel verse to 14:31 — “...as dew has descended upon her being commanded by the Lord, she shall produce …” |
| 94:14:33 (19t) | WS 2:14:33 | HIGH | flesh gathered where the corpses fell; storehouses of souls opened (መዛግብተ ነፍሳት); souls return to flesh — “Flesh shall be gathered in the place where the corpses fell; the places where so…” |
| 94:14:34 (14t) | WS 2:14:34 | HIGH | at the horn's blast (በንፍሐተ ከርን) the dead rise in a blink of an eye; repaid by their hands' work — “When a drum is beaten, the dead shall quickly arise in the blink of an eye. Havi…” |
| 94:14:35 (22t) | WS 2:14:35 | HIGH | you will see yourself rise; your works written before your eyes (ጽሑፋነ ቅድመ አዕይንቲከ); useless regret — “At that time you will see that you arise with the dead, and you will marvel at a…” |
| 94:14:36 (8t) | WS 2:14:36 | MEDIUM | sequence; chapter close: you know you will rise and be repaid by your work — “You know that you will arise with the dead and that you will receive your hardsh…” |

### Chapter 15

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:15:1 (24t) | WS 2:15:1 | HIGH | those who found reward by good works rejoice; deniers ('the dead will not rise') grieve when they see the dead arisen — “But those who have found their reward through their good works shall be joyful a…” |
| 94:15:2 (12t) | WS 2:15:2 | MEDIUM | sequence; their own works convict them; none need accuse them — “The works they performed shall convict them; they themselves will know they are …” |
| 94:15:3 (13t) | WS 2:15:3 | MEDIUM | sequence; they stand in the place of the wicked on the day of weeping and judgment — “On the day when judgment and mourning are done—on the day when the Lord shall co…” |
| 94:15:4 (15t) | WS 2:15:4 | HIGH | day of darkness, day of mist (ጊሚ), day of lightning (መብረቅ) — the 'day of' litany (continuation unit) — “On the day of total darkness and thick mist, the day when flashes of light are s…” |
| 94:15:5 (11t) | WS 2:15:5 | MEDIUM | sequence; day of fear and trembling (continuation unit) — “...and on the day of earthquakes, terror, heatwaves, and freezing frost...” |
| 94:15:6 (18t) | WS 2:15:6 | HIGH | the repayment triad: evil repaid as he did evil, the clean as he did clean, the sinner as he did sin — “...on the day when the evil person who did evil receives hardship, and the clean…” |
| 94:15:7 (8t) | WS 2:15:7 | HIGH | 'a lord shall not be honoured above his servant, nor a lady above her maid' (continuation unit) — “For on that day, a master will not be more honored than his slave; a mistress wi…” |
| 94:15:8 (10t) | WS 2:15:8 | HIGH | king above the poor, ruler above the infant, father above son, mother above daughter — list (continuation unit) — “...the king will not be more honored than the poor man; the elder will not be mo…” |
| 94:15:9 (23t) | WS 2:15:9 | HIGH | rich above poor, proud above lowly, great above small; the day of judgment and requital — “...the wealthy will not be more honored than the poor; the arrogant will not be …” |
| 94:15:10 (9t) | WS 2:15:10 | MEDIUM | sequence; the day good workers are rewarded and evil workers repaid — “It is the day when those who did good works receive their reward, and those who …” |
| 94:15:11 (20t) | WS 2:15:11 | HIGH | liars who falsified the books (አሐሰዩ መጻሕፍተ) saying 'the dead will not rise' shall see the resurrection — “As it is the day when the rewarded are made joyful, those who forgot the Law of …” |
| 94:15:12 (18t) | WS 2:15:12 | MEDIUM | sequence; all earth's sinners weep, grief without comfort — “At that time, the sinners of this world, who did no good works, shall weep over …” |
| 94:15:13 (18t) | WS 2:15:13 | MEDIUM | sequence; the good workers' joy never ends to eternity — “Likewise, the righteous who did good works—their joy shall never end, for they d…” |
| 94:15:14 (9t) | WS 2:15:14 | MEDIUM | sequence; they did not transgress their Creator's command, knowing they would rise — “For they knew they would arise after they died, and they did not depart from the…” |
| 94:15:15 (4t) | WS 2:15:15 | MEDIUM | grid 15:15 is a four-token fragment ('and because they did not transgress His command, and they shall inherit'); the draft unit expands it — sequence certain, content partly the translator's — “Because they did not depart from His Law, they shall inherit two blessings: He m…” |
| 94:15:16 (13t) | WS 2:15:16 | HIGH | in heaven He bequeathed them the land of life sworn to their fathers; at the resurrection the rich become poor — distinctive — “He bequeathed to them the Kingdom of Heaven, where the welfare He swore to their…” |
| 94:15:17 (12t) | WS 2:15:17 | MEDIUM | sequence; evil workers who believe not the resurrection shall wail — “Those who worked sin, who did not believe the dead would rise, who did not keep …” |
| 94:15:18 (20t) | WS 2:15:18 | MEDIUM | sequence; they see the evil that finds them, without end, comfort or rest — “At that time, they will see the tribulation that finds them, which shall have no…” |
| 94:15:19 (4t) | WS 2:15:19 | HIGH | 'the worm that does not sleep and the fire that is not quenched' (ዕፄ ዘኢይነውም ወእሳት ዘኢይጠፍዕ) — “A fire that does not perish and worms that do not sleep shall find them.” |
| 94:15:20 (11t) | WS 2:15:20 | HIGH | fire, sulphur (ወተይ), whirlwind, frost, hail and sleet rain on their flesh — distinctive list — “In the place where their flesh is, fire, sulphur, whirlwinds, frost, hail, and s…” |
| 94:15:21 (6t) | WS 2:15:21 | MEDIUM | sequence; chapter close: a furnace of fire for those who believe not the resurrection — “For those who do not believe the dead will rise, there is the fire of Gehenna up…” |

### Chapter 16

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:16:1 (23t) | WS 2:16:1 | HIGH | consider your body's nails and head's hair: cut, they grow again; know the resurrection — “Please, consider your own body: your toenails, your fingernails, and the hair on…” |
| 94:16:2 (33t) | WS 2:16:2 | HIGH | 'from where do these come? is it not the Lord who ordained them to grow?' — your own flesh, not another's — “Regarding your nails and your hair, do you ask, "Where do these come from?" Is i…” |
| 94:16:3 (18t) | WS 2:16:3 | HIGH | 'because you misled people saying: there is no resurrection of the dead' — repaid at the resurrection — “Because you misled people by saying, "There is no Resurrection of the dead," whe…” |
| 94:16:4 (16t) | WS 2:16:4 | HIGH | the seed you sow does not refuse to sprout, wheat or barley (እክል ወሥራናይ) — “Just as the seed you plant now will not refuse to grow—whether it be wheat or ba…” |
| 94:16:5 (15t) | WS 2:16:5 | MEDIUM | sequence; the plant does not say 'I will not grow'; fig or vine, leaf and fruit unchanged — “Furthermore, the plant you sow does not say, "I will not grow." Whether it is a …” |
| 94:16:6 (21t) | WS 2:16:6 | HIGH | vine does not become fig, fig not vine, wheat not barley — the non-change list — “If you plant grapes, they do not change into figs; if you plant figs, they do no…” |
| 94:16:7 (23t) | WS 2:16:7 | HIGH | every seed after its kind receives blessing by the dew of mercy (ጠለ ምሕረት); barley sown at the verse's head — “Every seed, according to its kind—every fruit, every wood, every leaf, and every…” |
| 94:16:8 (25t) | WS 2:16:8 | HIGH | the earth brings forth what the Lord sowed in it, soul and body; good not changed into evil nor evil into good — “Likewise, as a grave produces flesh and soul, it shall produce persons exactly a…” |
| 94:16:9 (32t) | WS 2:16:10 | HIGH | at the horn's blast (ንፍሐተ ቀርን, draft 'drum') the dead rise by the dew of mercy; good workers to the resurrection of life; Garden of Joy (ገነተ ትፍሥሕት), no sickness, never die again. NOTE: the draft prints no unit [9] in this chapter — a numbering skip; the text sequence is continuous — “In the hour when the drum is beaten, the dead shall arise by the Dew of Pardon f…” |
| 94:16:10 (9t) | WS 2:16:11 | HIGH | evil workers to the resurrection of judgment, with the Devil (ዲያብሎስ) who misled them (continuation unit) — “But those who did evil works shall arise to the Resurrection of Final Judgment, …” |
| 94:16:11 (12t) | WS 2:16:12 | HIGH | 'and his demons, who do not wish even one of Adam's children to be saved' (continuation unit) — “...and with his armies—demons who do not love even one of Adam’s children to be …” |
| 94:16:12 (27t) | WS 2:16:13 | HIGH | down to the lowest pit of darkness, weeping and gnashing of teeth, no mercy or pardon, no exit forever; they did no good in the flesh — “They shall descend to the edge of the darkness of Gehenna, where there is grindi…” |
| 94:16:13 (6t) | WS 2:16:14 | MEDIUM | sequence; 'therefore they are judged at the resurrection of soul and body' — “Because of this, they shall be judged in the hour that flesh and soul arise unit…” |
| 94:16:14 (13t) | WS 2:16:15 | MEDIUM | fusion: unit covers grid 16:14 ('woe to those who believe not in the resurrection of soul and body together; God shows them His miracles' greatness') + the fragments 16:15 ('and all shall be repaid, each') and 16:16 ('according to his work and the labour of his hands') — “Woe to those who do not believe in the rising of flesh and soul, through which t…” |
| 94:16:15 (3t) | GAP → WS 2:16:15 | — | three-token fragment 'and all shall be repaid, each' folded into unit [15] |
| 94:16:16 (5t) | GAP → WS 2:16:15 | — | five-token fragment 'according to his work and the labour of his hands' folded into unit [15] |

### Chapter 17

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:17:1 (21t) | WS 2:17:1 | HIGH | the wheat grain (ኅጠተ ሥርናይ): unless it dies it does not sprout or bear fruit; dead, it roots, leafs, ears, fruits — “A wheat kernel will not grow or bear fruit unless it is first broken down (destr…” |
| 94:17:2 (8t) | WS 2:17:2 | MEDIUM | sequence; short 'you know one grain becomes many grains' — “You know that a single wheat kernel becomes many kernels.” |
| 94:17:3 (16t) | WS 2:17:3 | HIGH | 'the sun in place of fire' (ፀሐይሰ ሕየንተ እሳት); without sun wheat cannot fruit — distinctive — “Likewise, this kernel grows by rising up from water, wind, and the dew of the Ea…” |
| 94:17:4 (12t) | WS 2:17:4 | HIGH | 'the wind in place of breath/soul' (ነፋስኒ ህየንት ነድስ); water gives the earth to drink — “The wind serves in the place of a soul—for wheat cannot bear fruit without wind—…” |
| 94:17:5 (12t) | WS 2:17:5 | MEDIUM | sequence; the ash-earth drinks, roots, rises high, fruits by the Lord's blessing measure — “After the Earth, which is ashes, drinks the water, it produces roots, and its ti…” |
| 94:17:6 (22t) | WS 2:17:6 | HIGH | the wheat grain as likeness of Adam (አምሳለ አዳም); God's living spirit breathed on him; the vine drinks water and roots — “A wheat kernel is an example of Adam, in whom dwells a living soul created by th…” |
| 94:17:7 (21t) | WS 2:17:7 | MEDIUM | sequence; the vine's long shoots watered upward to the leaves by the dew of mercy; scorched by the sun's flame — “The Dew of Pardon from the Lord gives drink to the long tips of the vines, sendi…” |
| 94:17:8 (19t) | WS 2:17:8 | HIGH | sweet fragrance gladdening the heart; pressed, it makes the blood of the cluster (ደመ አስካል) — “It produces a good fragrance that makes the mind joyful. When eaten, it satisfie…” |
| 94:17:9 (26t) | WS 2:17:9 | HIGH | 'as it is said in the Psalm: wine gladdens man's heart' (ይቤ በመዝሙር) — citation anchor — “As it is said in the Psalms: "Wine makes a person's heart glad." When they drink…” |
| 94:17:10 (20t) | WS 2:17:10 | MEDIUM | sequence; wine's drunkenness maddens; pits and thorns in hands and feet unnoticed — “Because the drunkenness of grapes can mislead and deprive a man of his mind, it …” |
| 94:17:11 (16t) | WS 2:17:11 | MEDIUM | sequence; the Lord did this with the vine for praise from those who do His will and believe the resurrection — “The Lord did this with the fruit and the vine so that His Name might be praised …” |
| 94:17:12 (7t) | WS 2:17:12 | MEDIUM | sequence; chapter close: He will gladden believers in the resurrection in the dwelling of life — “In the Kingdom of Heaven, He shall make those who believe in the Resurrection jo…” |

### Chapter 18

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:18:1 (27t) | WS 2:18:1 | MEDIUM | sequence; chapter opens: how great your error, unbelievers; useless regret; cast into judgment — “You people who do not believe the dead will rise—how great is your error! When y…” |
| 94:18:2 (22t) | WS 2:18:2 | MEDIUM | sequence; repaid by your work, good or evil; you misled your companions' hearts — “whether you did good or evil, you will receive your reward according to your wor…” |
| 94:18:3 (19t) | WS 2:18:3 | MEDIUM | sequence; no escape for their death, no strength against the chastisement; they stand before the Lord's judge — “Since their death has no exit, and since they have no power against the chastise…” |
| 94:18:4 (21t) | WS 2:18:4 | MEDIUM | sequence; greatly ashamed when He rebukes them in anger for all their evil — “When He is angry with them in His wrath, they will be struck with total fear. Be…” |
| 94:18:5 (28t) | WS 2:18:5 | HIGH | crooked teachers (መራራን ወጐጻጕጻን) who teach their companions 'there is no resurrection of the dead' — distinctive — “They do not know the Gehenna to which they will go. Because they were angry and …” |
| 94:18:6 (15t) | WS 2:18:6 | MEDIUM | sequence; then they will know the dead rise and that they are judged for unbelief — “At that time, they shall know that the dead will rise, and they shall know they …” |
| 94:18:7 (18t) | WS 2:18:7 | HIGH | 'we are all Adam's fruit; we died for Adam; the sentence of death found us all for our father Adam's error' — “For we are all Adam's children, and we have died because of Adam; the judgment o…” |
| 94:18:8 (16t) | WS 2:18:8 | MEDIUM | sequence; we rise with Adam our father to be repaid by our works — “We will again arise there with our father Adam to receive our hardship according…” |
| 94:18:9 (10t) | WS 2:18:9 | MEDIUM | sequence; for Adam's transgression our flesh dissolved in the grave and our bones were crushed — “Because Adam infringed upon the Lord's Command, we received hardship. Our flesh …” |
| 94:18:10 (15t) | WS 2:18:10 | HIGH | the earth drank our marrow (አንጕዓነ); our beauty perished; our good words buried in the dust — distinctive — “The Earth drank our marrow; we perished, and our beauty perished in the grave. O…” |
| 94:18:11 (10t) | WS 2:18:11 | HIGH | 'worms came out of our shining eyes' (ዕደ እምአይንቲነ ብሩሃት) — distinctive — “Worms came from our shining eyes; our features perished in the grave and became …” |
| 94:18:12 (16t) | WS 2:18:12 | HIGH | 'where is the beauty of the handsome youths... where the strength of the mighty?' — the ubi-sunt litany opens — “Where is the beauty of the youth, who were attractive, whose stance was handsome…” |
| 94:18:13 (15t) | WS 2:18:13 | HIGH | kings' power, nobles' glory, horses' adornment, gold and silver, shining weapons — litany continues — “Where are the kings' armies, or the lordship of the nobles? Where is the adornme…” |
| 94:18:14 (6t) | WS 2:18:14 | MEDIUM | sequence; litany close: where is the taste of food in the sweet wine? — “Where is the sweet drink of the vine, or the flavor of food?” |

### Chapter 19

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:19:1 (12t) | WS 2:19:1 | HIGH | O Earth who gathered kings, rulers, great and honoured, beautiful women and maidens — the address to Earth opens — “O Earth, who has gathered the nobles, the kings, the rich, the elders, the attra…” |
| 94:19:2 (23t) | WS 2:19:2 | HIGH | strong men with beautiful limbs; speech like the harp (አርጋኖን) and lyre (መሰንቆ) — instruments named (continuation unit) — “O Earth, who gathered the warriors, the comely, those with fine limbs, those wit…” |
| 94:19:3 (15t) | WS 2:19:3 | HIGH | sweet song gladdening like wine; eyes bright like the morning star (ኮከብ ጽባሕ) (continuation unit) — “...and those who had a tune that brought joy like wine, and those whose eyes sho…” |
| 94:19:4 (14t) | WS 2:19:4 | MEDIUM | sequence; strong right hand; feet beautiful, running like wheels (continuation unit) — “...and those who sketched with firm right hands, those who lifted up what was gi…” |
| 94:19:5 (11t) | WS 2:19:5 | HIGH | 'O Death, from you (አእምኔከ ሞት) who took the souls of handsome men — you were sent by the Lord's will' — the address turns to Death — “O Death, who separated the souls of attractive persons from their flesh—woe aris…” |
| 94:19:6 (22t) | WS 2:19:6 | MEDIUM | sequence; O Earth, you gathered many bodies; from you He brought them out and to you they return — “As you have gathered many people whom the Lord produced from you and returned to…” |
| 94:19:7 (11t) | WS 2:19:7 | HIGH | 'you became a mat for our corpses; we ate your fruit and you ate our flesh' — distinctive — “You became a carpet for our corpses; we walked upon you, and we were buried with…” |
| 94:19:8 (12t) | WS 2:19:8 | HIGH | we drank your springs' dew, you drank our blood; you ate the marrow of our bones (አዕፅምትኒ) — “We drank the water from your springs, and you drank our springs of blood. We ate…” |
| 94:19:9 (18t) | WS 2:19:9 | MEDIUM | sequence; as the Lord commanded you for our food; you took our flesh's beauty and made it dust — “Just as the Lord commanded you to be our food, we ate grain from your earth that…” |
| 94:19:10 (16t) | WS 2:19:10 | HIGH | O Death again: you gathered many mighty kings and rulers and feared not their terror — “O Death, who gathered the powerful nobles and kings—woe arises from you. You did…” |
| 94:19:11 (16t) | WS 2:19:11 | MEDIUM | sequence; you spared neither beautiful, mighty, rich, poor, elder or child — “You were not merciful to those with beautiful features; you did not spare the po…” |
| 94:19:12 (22t) | WS 2:19:12 | MEDIUM | sequence; you spared neither the good-thinking nor the beast-like evil — “You did not spare those who thought of good things and did not depart from the L…” |
| 94:19:13 (16t) | WS 2:19:13 | MEDIUM | sequence; bitter words, mouths full of curses; souls gathered into your storehouses of light or darkness — “You did not spare those whose words were angry and whose mouths were full of cur…” |
| 94:19:14 (15t) | WS 2:19:14 | HIGH | earth gathered their flesh in rock caves or dust until the horn's blast (ንፍሐተ ቀርን) and the dead rise — “And the Earth gathered the flesh of all who lived, whether in caves or in the gr…” |
| 94:19:15 (21t) | WS 2:19:15 | HIGH | at the horn's blast and the Lord's command the dead rise in a blink of an eye (ቅጽበተ ዓይን); repaid by their works; the good rejoice — “As the dead shall arise quickly, in the blink of an eye, by the Lord’s Command w…” |

### Chapter 20

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:20:1 (14t) | WS 2:20:1 | MEDIUM | sequence; chapter opens: nothing we did on earth will be hidden when we stand before Him in fear and trembling — “Believe me, all the work we did in this world will not remain hidden when we sta…” |
| 94:20:2 (8t) | WS 2:20:2 | MEDIUM | sequence; no provisions for our journey, no clothing for our nakedness (continuation unit) — “In the hour when we have no provisions for our path and no clothes for our bodie…” |
| 94:20:3 (6t) | WS 2:20:3 | MEDIUM | sequence; no staff for our hands, no sandals for our feet (continuation unit) — “...in the hour when we have no staff for our hands or shoes for our feet...” |
| 94:20:4 (19t) | WS 2:20:4 | HIGH | we know not the path: slippery, smooth, darkness, thorns, depths of sea and of Sheol — distinctive list (continuation unit) — “...and in the hour when we do not know the paths where the demons take us—whethe…” |
| 94:20:5 (5t) | WS 2:20:5 | MEDIUM | sequence; we know not those who lead us, nor hear their speech — “We will not know the demons who take us, nor will we hear their words.” |
| 94:20:6 (8t) | WS 2:20:6 | MEDIUM | sequence; they are darkness and lead in darkness; we see not their faces — “As they are black ones and lead us toward darkness, we will not see their faces.” |
| 94:20:7 (27t) | WS 2:20:7 | HIGH | David the prophet's (ዳዊት ነቢይ) quoted words (Ps 142): 'You know my path; they hid a snare; I looked right and none knew me; no escape' — “As the prophet spoke, saying: "In the hour my soul was separated from my flesh—L…” |
| 94:20:8 (18t) | WS 2:20:8 | MEDIUM | sequence; the demons mock him and lead him where he knows not; none knows him — “Because he knows the demons ridicule him and will lead him toward a path he does…” |
| 94:20:9 (8t) | WS 2:20:9 | MEDIUM | sequence; short 'for me too there is none who knows me, alone among the angels of darkness' — “He is alone among demons, and there is no one who knows him.” |
| 94:20:10 (17t) | WS 2:20:10 | HIGH | spiritual angels of light (መንፈሳውያን መላእክተ ብርሃን) sent to the righteous to receive their souls to the garden of light — “Angels of Light, who are subtle, are sent to the righteous to receive their soul…” |
| 94:20:11 (22t) | WS 2:20:11 | HIGH | angels of darkness and demons sent to sinners' souls, to the eternal judgment prepared for them — “Demons and Angels of Darkness are sent to receive the sinners and take them towa…” |
| 94:20:12 (17t) | WS 2:20:12 | HIGH | 'woe to sinners' souls led to destruction (ኃጕል), no rest, no escape, no exit forever' — “Woe to the souls of sinners who are taken toward destruction, who have no welfar…” |
| 94:20:13 (25t) | WS 2:20:13 | HIGH | woe to sinners who walked in Cain's path (ፍኖተ ቃየን) and perished by Balaam's hire of iniquity (አሰበ ዓመፃሁ ለበለዓም) — names — “Because they lived firmly in the work of Cain, perished by the price of Balaam’s…” |
| 94:20:14 (8t) | WS 2:20:14 | MEDIUM | sequence; chapter close: they shall be repaid by their works in the fiery judgment — “They shall receive their hardship in Gehenna for the sins they committed.” |

### Chapter 21

| Grid verse | WS unit | Confidence | Anchor evidence / unit opening |
|---|---|---|---|
| 94:21:1 (10t) | WS 2:21:1 | MEDIUM | sequence; book's closing address opens: where are those who gather a foreigner's wealth by transgression? — “Where are those who gather the money of a foreigner, which was not the work of t…” |
| 94:21:2 (17t) | WS 2:21:2 | MEDIUM | sequence; they take a man's wealth for nothing and leave it to a stranger, not knowing their death day — “For they took a person's money for nothing; they shall be gathered without knowi…” |
| 94:21:3 (20t) | WS 2:21:3 | MEDIUM | sequence; a kindred of sinners like their fathers; children find no joy in their fathers' wealth — “Like their fathers, they are a kindred of sinners who worry and seize other sinn…” |
| 94:21:4 (29t) | WS 2:21:4 | HIGH | the simile chain: mist of cloud, smoke the wind carries, wilting grass, wax melting before fire (ሰምዕ ዘይትመሰው) — distinctive; the unit runs into David's saying at grid 21:5 — “Because they gathered it in transgression, it is like misty urine, or like smoke…” |
| 94:21:5 (16t) | WS 2:21:5 | HIGH | David (ዳዊት) quoted (Ps 37): 'I saw a sinner exalted like the cedars of Lebanon; I passed by — he was gone; I sought and found not his place' — “...being honored and famous like a cordia or a cypress tree; but when I returned…” |
| 94:21:6 (19t) | WS 2:21:6 | MEDIUM | sequence; so the sinners' destruction suddenly; they thought they would not die — “Because they gathered money through transgression, it seemed to them they would …” |
| 94:21:7 (13t) | WS 2:21:7 | HIGH | 'O lazy ones (ኦዓብዳን), remember you will pass, and your wealth with you; your gold and silver shall rust' — “You lazy ones, think: you will perish, and your money will perish with you. Thou…” |
| 94:21:8 (11t) | WS 2:21:8 | HIGH | many children — many graves (መቃብረ); many houses — demolished — “If you birth many children, they shall be for many graves; if you build many hou…” |
| 94:21:9 (18t) | GAP → — none — | — | if you multiply livestock they become your enemy's plunder, for you did not do God's will and nothing your hand takes will be found, for it is not blessed. The draft prints no unit [9] in ch. 21 and no draft unit carries this verse's substance; at most its tail clause echoes in unit [10]'s 'it will not be found' |
| 94:21:10 (12t) | WS 2:21:10 | HIGH | 'whether in a house or in the wilds, in thickets, in a vineyard or a threshing-floor of grain or wine — it will not be found' = grid 21:10. NOTE: the draft prints no unit [9] in this chapter, and grid 21:9's substance (livestock multiplied become the enemy's plunder) has no draft counterpart — GAP 21:9 — “Whether in a house or a forest, in the wilderness or a pasture, in the vineyard …” |
| 94:21:11 (21t) | WS 2:21:11 | HIGH | because you kept not His commands He will not save your house; grief from all your enemies; no joy in the fruit of your womb — “Because you did not keep the Lord's Command, He will not save you or your househ…” |
| 94:21:12 (16t) | WS 2:21:12 | MEDIUM | sequence; keepers of His order not grieved from His blessing; He gives all they ask; blesses children and land's fruit — “But from His abundance, He will not trouble those who kept His Order and Law. He…” |
| 94:21:13 (16t) | WS 2:21:13 | HIGH | 'He sets them above all the peoples around them, to rule and not be ruled' — distinctive — “He makes them rulers over the peoples in their area so they might rule rather th…” |
| 94:21:14 (13t) | WS 2:21:14 | MEDIUM | sequence; all their hands take He blesses; joyful in the fruit of their womb — “He blesses all they take in their hands—the field fruit and the livestock—and He…” |
| 94:21:15 (11t) | WS 2:21:15 | HIGH | He does not diminish their livestock; saves them from all tribulation, disease, weariness and destruction, from enemies known and unknown — “He does not diminish their livestock; He saves them from all tribulation, wearin…” |
| 94:21:16 (35t) | WS 2:21:16 | HIGH | He stands for them in judgment; the Levite (ሌዋዊ) who keeps the tent's service; tithes (ዓሥራተ) and firstfruits of man and beast — distinctive — “He will advocate for them in the time of Judgment and save them from evil and tr…” |
| 94:21:17 (17t) | WS 2:21:17 | HIGH | cities of refuge (ሀገረ ምስካይ) in all their lands, as Moses commanded Joshua son of Nun (ሙሴ ለኢያሱ ወልደ ነዌ), for the killer unwitting or witting — “As Moses commanded Joshua, son of Nun, there were cities of sanctuary in all the…” |
| 94:21:18 (6t) | WS 2:21:18 | LOW | grid 21:18 is a six-token fragment ('until they bring him the judgment, for the condemner and the acquitter'); the draft unit ('if a person killed a soul, he would be measured there so he might be saved') is the translator's expansion at the sequence position — “If a person killed a soul, he would be measured there so that he might be saved.” |
| 94:21:19 (28t) | WS 2:21:19 | HIGH | the examination: was there a prior quarrel? an axe, stone or wood fell from his hand unknowingly — examine and save him — “He told them, "Examine if there was a previous quarrel. If it was by an axe, a s…” |
| 94:21:20 (19t) | WS 2:21:20 | HIGH | if knowingly, he is repaid by his sin and none pities him; if unknowingly and you have examined, leave him lest he die — “But if he did it knowingly, he will receive hardship for his sin, and no one wil…” |
| 94:21:21 (16t) | WS 2:21:21 | MEDIUM | sequence; so Moses ordained for Israel's children not to transgress, to keep from all evil — “He worked for them so they might distance themselves from sin; Moses worked like…” |
| 94:21:22 (27t) | WS 2:21:22 | MEDIUM | sequence; commanded to keep far from torn flesh and carrion (ወብትክ ወማውታ) and all that is unfit — “He commanded the children of Adam to live firmly in the Lord's Command: to absta…” |
| 94:21:23 (23t) | WS 2:21:23 | HIGH | the command established in the pattern of the heavenly tent (አርአያ ዘበሰማያት... ደብተራ); to dwell with their fathers — “He commanded them not to depart from the Command He established in the pattern o…” |
| 94:21:24 (21t) | WS 2:21:24 | HIGH | believers called the generation of the righteous (ትውልደ ጻድቃን); from Adam and Seth (አዳም ወሴት) who did the Lord's will — “As they were born of Seth and Adam, who did the Will of the Lord, those who beli…” |
| 94:21:25 (15t) | WS 2:21:25 | MEDIUM | sequence; we are Adam's seed, created in His likeness to do the good the Lord loves — “As we are Adam's children, and as He created us in His Image and Appearance to d…” |
| 94:21:26 (15t) | WS 2:21:26 | MEDIUM | sequence; if we do good we inherit the land of life (ምድረ ሕይወት) with the good; He does not separate those who love Him — “He will not separate His friends. If we do good works, we shall inherit the King…” |
| 94:21:27 (21t) | WS 2:21:27 | MEDIUM | sequence; He loves them greatly, hears the prayers of the pure callers, accepts the disciplined repentance — “He loves those who ask Him with a clean heart; He hears them in their prayer and…” |
| 94:21:28 (19t) | WS 2:21:28 | MEDIUM | sequence; book close: joyful with Him in His eternal kingdom; praise from now to eternity — grid ends with አሜን, which the draft does not carry — “Those who did His Will shall be joyful with Him in His Kingdom forever; whether …” |

## Machine-readable remap (TSV)

One row per grid verse. Blank `ws_chapter`/`ws_unit` = GAP (the
verse receives no text of its own at ingest).

```tsv
grid_chapter	grid_verse	ws_chapter	ws_unit
1	1	1	1
1	2	1	2
1	3	1	3
1	4	1	4
1	5	1	5
1	6	1	6
1	7	1	7
1	8	1	8
1	9	1	9
1	10	1	10
1	11	1	11
1	12	1	12
1	13	1	13
2	1	2	1
2	2	2	2
2	3	2	3
2	4	2	4
2	5	2	5
2	6	2	6
2	7	2	7
2	8	2	8
2	9	2	9
2	10	2	10
2	11	2	11
3	1	3	1
3	2	3	2
3	3	3	3
3	4	3	4
3	5	3	5
3	6	3	6
3	7	3	7
3	8	3	8
3	9	3	9
3	10	3	10
3	11	3	11
3	12	3	12
3	13	3	13
3	14	3	14
3	15	3	15
3	16	3	16
3	17	3	17
3	18	3	18
3	19	3	19
3	20	3	20
3	21	3	21
3	22	3	22
3	23	3	23
3	24	3	24
3	25	3	25
3	26	3	26
3	27	3	27
3	28	3	28
3	29	3	29
4	1	4	1
4	2	4	2
4	3	4	3
4	4	4	4
4	5	4	5
4	6	4	6
4	7	4	7
4	8	4	8
4	9	4	9
4	10	4	10
4	11	4	11
4	12	4	12
4	13	4	13
4	14	4	14
4	15	4	15
4	16	4	16
4	17	4	17
4	18	4	18
4	19	4	19
4	20	4	20
4	21	4	21
4	22	4	22
4	23	4	23
4	24	4	24
4	25	4	25
4	26	4	26
4	27	4	27
4	28	4	28
4	29	4	29
4	30	4	30
4	31	4	31
4	32	4	32
5	1	5	1
5	2	5	2
5	3	5	3
5	4		
5	5	5	4
5	6	5	5
5	7	5	6
5	8	5	7
5	9	5	8
5	10	5	9
5	11	5	10
5	12	5	11
5	13	5	12
5	14	5	13
5	15	5	14
5	16	5	15
5	17	5	16
5	18	5	17
5	19	5	18
6	1	6	1
6	2	6	2
6	3	6	3
6	4	6	4
6	5	6	5
6	6	6	6
6	7	6	7
6	8	6	8
6	9	6	9
6	10	6	10
6	11	6	11
6	12	6	12
6	13	6	13
6	14	6	14
6	15	6	15
6	16	6	16
6	17	6	17
6	18	6	18
6	19	6	19
6	20	6	20
6	21	6	21
6	22	6	22
6	23	6	23
6	24	6	24
7	1	7	1
7	2	7	2
7	3	7	3
7	4	7	4
7	5	7	5
7	6	7	6
7	7	7	7
7	8	7	8
7	9		
8	1	8	1
8	2	8	2
8	3	8	3
8	4	8	4
8	5	8	5
8	6	8	6
8	7	8	7
8	8	8	8
8	9	8	9
8	10	8	10
8	11	8	11
8	12	8	12
8	13	8	13
8	14	8	14
8	15	8	15
8	16	8	16
8	17	8	17
8	18	8	18
8	19	8	19
8	20	8	20
8	21	8	21
8	22	8	22
8	23	8	23
8	24		
8	25		
8	26	8	24
9	1	9	1
9	2	9	2
9	3	9	3
9	4	9	4
9	5	9	5
9	6	9	6
9	7	9	7
9	8	9	8
9	9		
9	10	9	9
9	11	9	10
9	12	9	11
9	13	9	12
9	14	9	13
9	15	9	14
9	16	9	15
9	17	9	16
9	18	9	17
9	19	9	18
9	20	9	19
9	21	9	20
9	22	9	21
9	23	9	22
9	24	9	23
9	25	9	24
9	26	9	25
9	27	9	26
9	28	9	27
10	1	10	1
10	2	10	2
10	3	10	3
10	4	10	4
10	5	10	5
10	6	10	6
10	7	10	7
10	8	10	8
10	9	10	9
10	10	10	10
10	11	10	11
10	12	10	12
10	13	10	13
10	14	10	14
10	15	10	15
10	16	10	16
10	17	10	17
10	18	10	18
10	19	10	19
10	20	10	20
10	21	10	21
10	22	10	22
10	23	10	23
10	24	10	24
10	25	10	25
10	26	10	26
10	27		
10	28	10	27
10	29	10	28
11	1	11	1
11	2	11	2
11	3	11	3
11	4	11	4
11	5	11	5
11	6	11	6
11	7	11	7
11	8	11	8
11	9	11	9
11	10	11	10
11	11		
11	12	11	11
11	13	11	12
11	14	11	13
11	15	11	14
11	16	11	15
11	17	11	16
11	18	11	17
11	19	11	18
11	20	11	19
11	21	11	20
11	22	11	21
11	23	11	22
11	24	11	23
11	25	11	24
11	26	11	25
12	1	12	1
12	2	12	2
12	3	12	3
12	4	12	4
12	5	12	5
12	6	12	6
12	7	12	7
12	8	12	8
12	9	12	9
12	10	12	10
12	11	12	11
12	12	12	12
12	13	12	13
12	14	12	14
12	15	12	15
13	1		
13	2	13	1
13	3	13	3
13	4	13	2
13	5	13	4
13	6	13	5
13	7	13	6
13	8	13	7
13	9	13	8
13	10	13	9
13	11		
13	12	13	10
13	13	13	11
13	14	13	12
13	15	13	13
13	16	13	14
14	1	14	1
14	2	14	2
14	3	14	3
14	4	14	4
14	5	14	5
14	6	14	6
14	7	14	7
14	8	14	8
14	9	14	9
14	10	14	10
14	11	14	11
14	12	14	12
14	13	14	13
14	14	14	14
14	15	14	15
14	16	14	16
14	17	14	17
14	18	14	18
14	19	14	19
14	20	14	20
14	21	14	21
14	22	14	22
14	23	14	23
14	24	14	24
14	25	14	25
14	26	14	26
14	27	14	27
14	28	14	28
14	29	14	29
14	30	14	30
14	31	14	31
14	32	14	32
14	33	14	33
14	34	14	34
14	35	14	35
14	36	14	36
15	1	15	1
15	2	15	2
15	3	15	3
15	4	15	4
15	5	15	5
15	6	15	6
15	7	15	7
15	8	15	8
15	9	15	9
15	10	15	10
15	11	15	11
15	12	15	12
15	13	15	13
15	14	15	14
15	15	15	15
15	16	15	16
15	17	15	17
15	18	15	18
15	19	15	19
15	20	15	20
15	21	15	21
16	1	16	1
16	2	16	2
16	3	16	3
16	4	16	4
16	5	16	5
16	6	16	6
16	7	16	7
16	8	16	8
16	9	16	10
16	10	16	11
16	11	16	12
16	12	16	13
16	13	16	14
16	14	16	15
16	15		
16	16		
17	1	17	1
17	2	17	2
17	3	17	3
17	4	17	4
17	5	17	5
17	6	17	6
17	7	17	7
17	8	17	8
17	9	17	9
17	10	17	10
17	11	17	11
17	12	17	12
18	1	18	1
18	2	18	2
18	3	18	3
18	4	18	4
18	5	18	5
18	6	18	6
18	7	18	7
18	8	18	8
18	9	18	9
18	10	18	10
18	11	18	11
18	12	18	12
18	13	18	13
18	14	18	14
19	1	19	1
19	2	19	2
19	3	19	3
19	4	19	4
19	5	19	5
19	6	19	6
19	7	19	7
19	8	19	8
19	9	19	9
19	10	19	10
19	11	19	11
19	12	19	12
19	13	19	13
19	14	19	14
19	15	19	15
20	1	20	1
20	2	20	2
20	3	20	3
20	4	20	4
20	5	20	5
20	6	20	6
20	7	20	7
20	8	20	8
20	9	20	9
20	10	20	10
20	11	20	11
20	12	20	12
20	13	20	13
20	14	20	14
21	1	21	1
21	2	21	2
21	3	21	3
21	4	21	4
21	5	21	5
21	6	21	6
21	7	21	7
21	8	21	8
21	9		
21	10	21	10
21	11	21	11
21	12	21	12
21	13	21	13
21	14	21	14
21	15	21	15
21	16	21	16
21	17	21	17
21	18	21	18
21	19	21	19
21	20	21	20
21	21	21	21
21	22	21	22
21	23	21	23
21	24	21	24
21	25	21	25
21	26	21	26
21	27	21	27
21	28	21	28
```

*Parse prepared 2026-12-19 from the archived Wikisource wikitext
and the live gloss layer (4,958 glossed forms). Research only; no
database writes. Companion file: `wikisource_2m_units.json` (421
draft units, cleaned text) in the gloss-work directory.*
