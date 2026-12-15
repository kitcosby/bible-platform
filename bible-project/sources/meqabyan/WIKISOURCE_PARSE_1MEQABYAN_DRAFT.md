# Wikisource 1 Meqabyan — draft parse against the Ge'ez grid (2026-12-14)

Prepared under Kit's 2026-12-14 ruling: ingest all three Wikisource
Meqabyan books, but parse 1 Meqabyan first. **This is a draft parse
map only. Nothing has been ingested; the database was not touched.**
Sources: the three fetched pages archived in `wikisource/`
(`translation-1-meqabyan.txt`, `translation-2-meqabyan.txt`,
`translation-3-meqabyan.txt`, retrieved 2026-12-14 via the MediaWiki
API, CC BY-SA 4.0), read against `bible_v2.db` (`verses`,
`meqabyan_words`, `meqabyan_gloss`) for books 93–95.

## Headline finding — the prep document's premise needs correcting

`WIKISOURCE_DECISION_PREP_2026-12-14.md` described the Wikisource
1 Meqabyan as "re-divided into 7 long chapters against the Ge'ez 36,
with verse units fusing Ge'ez verses pervasively." Verification
against the grid shows that is not what the page is:

- **The page's 7 chapters are the Ge'ez's own first 7 chapters.**
  Every Wikisource chapter opens exactly on the corresponding grid
  chapter's verse 1 (content-verified at 1:1, 2:1, 3:1, 4:1, 5:1,
  6:1, 7:1), and 34 individual units are pinned to single grid verses
  by name or distinctive-content anchors, all inside grid chapters
  1–7, at offsets of 0, −1, or +1.
- **The page stops at Ge'ez chapter 7.** It contains no text
  corresponding to grid chapters 8–36. A MediaWiki API search
  (2026-12-14) returns exactly one page for the work —
  `Translation:1 Meqabyan`, no subpages or continuation.
- **Size check agrees.** The page is 41,686 characters of wikitext
  for grid chapters 1–7's 3,695 Ge'ez tokens (≈11.3 chars/token, the
  same ratio the complete books show). Grid chapters 8–36 hold
  8,418 of the book's 12,113 tokens (69.5%); at the same ratio they
  would need roughly 95,000 more characters. They are not there.
- The prep's example of fusion, WS 1:11, is in fact an exact match:
  grid 1:11 is itself the longest verse of its chapter (41 tokens),
  the name ሰይጣን (Satan) sits at grid 1:11, 1:13, and 1:15, and the
  Wikisource units 11, 13, and 15 carry "Satan" at exactly those
  numbers. The prep's "king's dream" element likewise does not occur
  in the fetched text (no "dream" anywhere in it); WS 4:26–27 is the
  martyrs' post-death appearance and the king's recognition that the
  dead will rise, matching grid 4:28.

**Consequence for the ingest ruling:** ingesting this page gives
book 93 an English rendering for Ge'ez chapters 1–7 only (244 of 762
verses). Chapters 8–36 (518 verses) have no Wikisource text to
ingest. That gap — not a re-division — is the real decision the
book-93 ingest now turns on.

## Counts

| Side | Chapters | Units / verses |
|---|---|---|
| Wikisource 1 Meqabyan | 7 | 240 numbered units (28, 28, 38, 37, 39, 38, 32) |
| Ge'ez grid book 93, chs 1–7 | 7 | 244 verses (29, 28, 38, 38, 41, 37, 33) |
| Ge'ez grid book 93, chs 8–36 | 29 | 518 verses — **no Wikisource counterpart** |

Chapter-level mapping is therefore complete and unambiguous: WS
chapter *n* ↔ grid chapter *n*, for *n* = 1–7. Within chapters the
texts track verse-for-verse with small local drift: net −1 verse in
chs 1, 4, 7 (one fusion each), net −2 in ch 5 (two fusions), net 0
in chs 2 and 3, net +1 in ch 6 (at least one split — the only
chapter where the translation has more units than the grid has
verses).

Confidence over the 240 units, per the map below:

- **HIGH — 34 units** pinned by a name anchor or a distinctive
  content match to a single grid verse.
- **MEDIUM — 120 units** assigned by sequence inside a run whose
  offset is fixed by anchors at both ends (or by a chapter whose
  anchors spread across it at a constant offset).
- **LOW — 86 units** inside a zone where the offset changes and the
  exact fusion/split seam has not been located; the proposed verse
  is the sequential best estimate and may be off by one.

## Translator name substitutions (verified — read before using name anchors)

The translation (or its Amharic intermediary) does not always render
the Ge'ez name on the page. Verified substitutions, each pinned by
surrounding content that matches the grid verse word-for-word:

| Grid verse | Ge'ez | Gloss | Wikisource renders |
|---|---|---|---|
| 93:5:8, 93:5:15 | ጺሩጻይዳን | Tseerutsaydan, the king | "Zerubbabel" (WS 5:7, 5:14) |
| 93:5:2 | ናምሩድ | Nimrod ("built an iron bed" in both) | "Korah" (WS 5:2) |
| 93:6:2 | ሕዝቅኤል | Ezekiel | "Hezekiah" (WS 6:2) |
| 93:5:21 | መልአክ | "an angel" (sent to Gideon) | "Holy Michael" (WS 5:20) |
| 93:5:1 | ረዓይታዊ | "the Giant" (Kit's ruled gloss) | "one of the sixty warriors" (WS 5:1) |

Any automated name matching against this translation will silently
misfire on these; the parse map below uses them as anchors only
where the surrounding content independently matches.

## Hardest seams

1. **Ch 4, units 2–26 (25 units, LOW).** Anchors pin unit 1 and the
   offset-−1 run from unit 27 on, but the single fusion between them
   is unlocated across a 25-unit stretch with no name anchors.
2. **Ch 6, units 19–38 (Samuel/Saul zone).** Grid 6:19–36 repeats
   ሳሙኤል and ሳኦል so densely (Samuel at 19, 20, 22, 27, 29, 30, 31;
   Saul at 19, 20, 27, 31, 35, 36) that name anchors cannot pin
   individual units. The chapter's net +1 (a split) falls somewhere
   in units 19–24 by the David (6:24↔6:23) and Agag (6:28↔6:27)
   anchors, and whether the last unit covers grid 6:36 alone or
   6:35–36 is undetermined.
3. **Ch 5, units 29–39 (tail).** The offset-−1 run is anchored
   through unit 28 (↔ 5:29); one further fusion in the 11-unit /
   12-verse tail is unlocated.
4. **Ch 1, units 17–28 and Ch 7, units 8–24.** One unlocated fusion
   each; no name anchors inside either stretch.

## Draft parse map — all 240 Wikisource units

Proposed grid references are book 93 throughout ("93:ch:verse").
"Or +1" in a LOW row means: if the zone's unlocated fusion sits
before this unit, the unit corresponds to the next verse instead.

| Wikisource unit | Proposed grid verse | Confidence | Anchor evidence | Unit opening |
|---|---|---|---|---|
| WS 1:1:1 | 93:1:1 | HIGH | name ጺሩጻይዳን (Tseerutsaydan) at grid 1:1; opening line matches word-for-word | There was one man whose name was called Tseerutsaydan and he loved sin. He would… |
| WS 1:1:2 | 93:1:2 | MEDIUM | sequence between anchors at constant offset 0 | He had many priests who served his idols whom he worshipped, and for whom he bow… |
| WS 1:1:3 | 93:1:3 | MEDIUM | sequence between anchors at constant offset 0 | But in his heart's dullness, it would seem to him that they gave him firmness an… |
| WS 1:1:4 | 93:1:4 | MEDIUM | sequence between anchors at constant offset 0 | And in his heart, it would seem to him that they gave him authority in all his r… |
| WS 1:1:5 | 93:1:5 | MEDIUM | sequence between anchors at constant offset 0 | And again, in formation time, it would seem to him that they gave him all the de… |
| WS 1:1:6 | 93:1:6 | MEDIUM | sequence between anchors at constant offset 0 | And he would sacrifice sacrifice for them day and night.… |
| WS 1:1:7 | 93:1:7 | MEDIUM | sequence between anchors at constant offset 0 | He appointed priests who served his idols.… |
| WS 1:1:8 | 93:1:8 | MEDIUM | sequence between anchors at constant offset 0 | While they ate from that defiled sacrifice, they would tell him, pretending that… |
| WS 1:1:9 | 93:1:9 | MEDIUM | sequence between anchors at constant offset 0 | Again, they would make other persons diligent like unto them - that they might s… |
| WS 1:1:10 | 93:1:10 | MEDIUM | sequence between anchors at constant offset 0 | But he would trust in his idols that don't profit nor benefit.… |
| WS 1:1:11 | 93:1:11 | HIGH | name ሰይጣን (Satan) at grid 1:11; long verse (41 tokens) matches long unit | By his timeframe being small - and in his heart's dullness - it would seem to hi… |
| WS 1:1:12 | 93:1:12 | MEDIUM | sequence between anchors at constant offset 0 | As they are never well whenever, it is due that he might call them dead ones.… |
| WS 1:1:13 | 93:1:13 | HIGH | name ሰይጣን at grid 1:13 | As Satan's authority that misleads them will lodge in that idol image - and as h… |
| WS 1:1:14 | 93:1:14 | MEDIUM | sequence between anchors at constant offset 0 | And they will marvel upon the time they sight up that he fulfilled what they tho… |
| WS 1:1:15 | 93:1:15 | HIGH | name ሰይጣን at grid 1:15 | They were not sad, for Satan had enjoyed their sacrifice to fulfill their evil a… |
| WS 1:1:16 | 93:1:16 | HIGH | name ጺሩጻይዳን at grid 1:16; numbers fifty/twenty idols in both | But that Tseerutsaydan were arrogant. He had fifty idols worked in a males patte… |
| WS 1:1:17 | 93:1:17 (or 18) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | And he would boast in those idols that were of no benefit. He would totally glor… |
| WS 1:1:18 | 93:1:18 (or 19) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | And he would command people to offer sacrifices for the idols—and he would eat f… |
| WS 1:1:19 | 93:1:19 (or 20) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They had five houses built for themselves, decorated with idols made of iron, br… |
| WS 1:1:20 | 93:1:20 (or 21) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They adorned them with silver and gold, and covered them with curtains and tents… |
| WS 1:1:21 | 93:1:21 (or 22) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They appointed keepers for the idols and would continually sacrifice forty anima… |
| WS 1:1:22 | 93:1:22 (or 23) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They believed that their idols ate, so they presented them with fifty baskets of… |
| WS 1:1:23 | 93:1:23 (or 24) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They told their priests to take and give the offerings to them, and they would e… |
| WS 1:1:24 | 93:1:24 (or 25) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They commanded all to eat and drink from the defiled sacrifice.… |
| WS 1:1:25 | 93:1:25 (or 26) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | But out of their evil malice, they sent troops throughout the kingdom to find an… |
| WS 1:1:26 | 93:1:26 (or 27) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | They said, "For they are merciful and great, and they are angry with us for our… |
| WS 1:1:27 | 93:1:27 (or 28) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | And I will show them punishment and tribulation, for they have angered the Earth… |
| WS 1:1:28 | 93:1:28 (or 29) | LOW | one fusion unlocated in units 17-28; assignment shifts by one verse past the fusion | But those who worship them will be punished with firm tribulation, and it will n… |

| WS 1:2:1 | 93:2:1 | HIGH | name ብንያም (Benjamin) at grid 2:1; 'man born from the tribe of Benjamin' | There was a man born from the tribe of Benjamin whose name was called Maccabeus.… |
| WS 1:2:2 | 93:2:2 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | He had three children who were handsome and totally warriors. They had been love… |
| WS 1:2:3 | 93:2:3 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And like the king commanded them when he found them: "Don't you bow to the Seleu… |
| WS 1:2:4 | 93:2:4 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | But if you refuse, we will seize and take you to the king, and we will destroy a… |
| WS 1:2:5 | 93:2:5 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | These handsome youths replied to him, saying, "As for Him whom we bow, there is… |
| WS 1:2:6 | 93:2:6 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And these youths of the king were four, and the servants who carried shields and… |
| WS 1:2:7 | 93:2:7 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And when they wanted to seize these holy ones, they escaped from their hands, an… |
| WS 1:2:8 | 93:2:8 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And there was one among them who could strangle and kill a panther, and at that… |
| WS 1:2:9 | 93:2:9 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And there was one among them who killed a lion with one rock or struck it with a… |
| WS 1:2:10 | 93:2:10 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And there was one among them who killed a hundred people in formation with one s… |
| WS 1:2:11 | 93:2:11 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And they were warriors in power, and they had a thing being loved and comeliness… |
| WS 1:2:12 | 93:2:12 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And again, their features and comeliness were wondrous. However, because they wo… |
| WS 1:2:13 | 93:2:13 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And when they frightened the troops, there were none who could seize them, but t… |
| WS 1:2:14 | 93:2:14 | HIGH | name መቃብያን (Maccabees) at grid 2:14; 'those warriors, the Maccabees' | And those troops returned to the city and shut the fortress gate. They terrorize… |
| WS 1:2:15 | 93:2:15 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | And at that time, the country people - both rich and poor, daughters and sons -… |
| WS 1:2:16 | 93:2:16 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | At that time, they wept together and they feared, arising from JAH.… |
| WS 1:2:17 | 93:2:17 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | Returning their faces eastward and stretching forth their hands, they begged tow… |
| WS 1:2:18 | 93:2:18 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | Yet they believed in silver and gold and in the stone and wood that a person's h… |
| WS 1:2:19 | 93:2:19 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | "When Thou art the Creator who saves and who kills, he makes himself like unto t… |
| WS 1:2:20 | 93:2:20 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | But we don't love that we might see that criminal face nor hear his word," they… |
| WS 1:2:21 | 93:2:21 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | "However, if Thou command us, we will go toward him because we believe in
Thee.… |
| WS 1:2:22 | 93:2:22 | HIGH | names አብርሃም/ይስሐቅ/ያዕቆብ at grid 2:22, all three in unit | But we believe in Thee, Lord who examines kidneys and reasonings - our fathers'… |
| WS 1:2:23 | 93:2:23 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | Thou examine a person's reasoning and help the sinner and the righteous one - an… |
| WS 1:2:24 | 93:2:24 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | But we have no other Creator apart from Thee.… |
| WS 1:2:25 | 93:2:25 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | That we might give our bodies for death because of Thy glorified name - however… |
| WS 1:2:26 | 93:2:26 | HIGH | name ያዕቆብ (Jacob) + Israel/Gibeon at grid 2:26 | And on the time 'Israel entered toward Gibeon country, Thou heard Jacob's plea a… |
| WS 1:2:27 | 93:2:27 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | "And at that time, two men with handsome features were seen standing before them… |
| WS 1:2:28 | 93:2:28 | MEDIUM | sequence; chapter net offset 0 with anchors at 1, 14, 22, 26 | Their features' comeliness became totally handsome and they shone more than the… |

| WS 1:3:1 | 93:3:1 | HIGH | names አብያ/ወሲላ/ወፈንቶስ (Abya, Seela, Fentos) at grid 3:1; content matches word-for-word | Like unto you, these were the Most High JAH's slaves, Abya, Seela, and Fentos, w… |
| WS 1:3:2 | 93:3:2 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And they went with those men and received martyrdom there.… |
| WS 1:3:3 | 93:3:3 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | At that time, they begged, praised, and bowed to JAH. Death did not frighten the… |
| WS 1:3:4 | 93:3:4 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They went towards those youths and were as meek as sheep that have no evil. Yet,… |
| WS 1:3:5 | 93:3:5 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | The king answered them, saying, "How can you stubborn ones not sacrifice and bow… |
| WS 1:3:6 | 93:3:6 | HIGH | same three names at grid 3:6; 'answered with one word' matches | The brothers who were cleansed from sin, honoured, chosen, and blessed, and shon… |
| WS 1:3:7 | 93:3:7 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They told the king, who was a plague, "As for us, we will not bow nor sacrifice… |
| WS 1:3:8 | 93:3:8 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They again told him, "We will not bow to idols that were silver and gold, that w… |
| WS 1:3:9 | 93:3:9 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | The king asked them, "Why do you do this? And as you know who insulted you and w… |
| WS 1:3:10 | 93:3:10 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They answered him, saying, "As they are like a trifle compared to us, we will in… |
| WS 1:3:11 | 93:3:11 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | The king said to them, "I will punish you like your evil works and will destroy… |
| WS 1:3:12 | 93:3:12 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | "Now tell me whether you will give or not give sacrifices to my idols. Otherwise… |
| WS 1:3:13 | 93:3:13 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They answered him, saying, "As for us, we will not sacrifice nor bow to defiled… |
| WS 1:3:14 | 93:3:14 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | After this, they were bound and held in a jailhouse until the king's council dec… |
| WS 1:3:15 | 93:3:15 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They were taken without kindness, bound, and held in a firm imprisonment in a pr… |
| WS 1:3:16 | 93:3:16 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And after the third day, the king commanded that a proclamation speaker should a… |
| WS 1:3:17 | 93:3:17 | HIGH | names ወሲላ/አብያ/ወፈንቶስ + ጺሩጻይዳን at grid 3:17 | And at that time, King Tseerutsaydan sat in a square, and he commanded that the… |
| WS 1:3:18 | 93:3:18 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And the king told them, "During these three days that you have sat, have you tru… |
| WS 1:3:19 | 93:3:19 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And the honored Jah soldiers answered him, saying, "We have not worshiped the id… |
| WS 1:3:20 | 93:3:20 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And the king, being angry, commanded that they be taken to a high place, their w… |
| WS 1:3:21 | 93:3:21 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And he commanded that they be burned with a torch lamp and that their flesh be c… |
| WS 1:3:22 | 93:3:22 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And he commanded that bears, tigers, and lions, evil beasts, be sent upon them t… |
| WS 1:3:23 | 93:3:23 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And he commanded those who kept the beasts to release them upon the men, and the… |
| WS 1:3:24 | 93:3:24 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And the beasts were flung upon them while they roared, but as they arrived towar… |
| WS 1:3:25 | 93:3:25 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | They returned towards their keepers while they roared, and they frightened their… |
| WS 1:3:26 | 93:3:26 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And seventy-five men from the criminal's army were killed there.… |
| WS 1:3:27 | 93:3:27 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | Many persons panicked, some in anguish and others in fear, until the king quit h… |
| WS 1:3:28 | 93:3:28 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | Seela, 'Abya, and Fentos, two brothers, came and released the prisoners from the… |
| WS 1:3:29 | 93:3:29 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And those martyrs answered their brethren, saying, "It is not fitting that we mi… |
| WS 1:3:30 | 93:3:30 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And those little brethren said, "We will stand with you before the king, and if… |
| WS 1:3:31 | 93:3:31 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And after this, the king was on his lordship balcony and saw that these honored… |
| WS 1:3:32 | 93:3:32 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And until the king was counseled by money to punish all the five brethren, he co… |
| WS 1:3:33 | 93:3:33 | HIGH | name ጺሩጻይዳን at grid 3:33 | And the king Tseerutsaydan said, "These youths who erred wearied me. What should… |
| WS 1:3:34 | 93:3:34 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And I will bring hardship on them like their evil measure. And I will burn their… |
| WS 1:3:35 | 93:3:35 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And after he spoke this, he waited three days and commanded that those honored m… |
| WS 1:3:36 | 93:3:36 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And at the time the fire flamed in the pit, the messengers went to the king and… |
| WS 1:3:37 | 93:3:37 | MEDIUM | sequence; anchors at 1, 6, 17, 33, 38 all at offset 0 | And he commanded that they might receive and cast them into the fire pit, and th… |
| WS 1:3:38 | 93:3:38 | HIGH | names አብርሃም/ይስሐቅ at grid 3:38; souls received by angels to the Garden | And when the persons who cast them saw, angels received and took their souls to… |

| WS 1:4:1 | 93:4:1 | HIGH | content exact: burning flesh to ash, scattering in wind, hair unburned = grid 4:1 | When the criminals were sentenced to death, he commanded that their flesh be bur… |
| WS 1:4:2 | 93:4:2 (or 3) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | Again, they set fire to them from morning until evening, but the fire could not… |
| WS 1:4:3 | 93:4:3 (or 4) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | So, they did as the king commanded, and cast them into the sea, even adding grea… |
| WS 1:4:4 | 93:4:4 (or 5) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "Their death has wearied me more than their life. Let me cast their corpses to t… |
| WS 1:4:5 | 93:4:5 (or 6) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | The youths did as he commanded. Vultures and beasts did not touch the corpses. B… |
| WS 1:4:6 | 93:4:6 (or 7) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | When they were sighted, their bodies shone like the sun, and angels encircled th… |
| WS 1:4:7 | 93:4:7 (or 8) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | He sought counsel, but he did not know what to do. Finally, he dug a grave and b… |
| WS 1:4:8 | 93:4:8 (or 9) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | Later that night, as the king who had forgotten JAH's law lay in bed, the five m… |
| WS 1:4:9 | 93:4:9 (or 10) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | He thought they had entered his house at night to commit a crime. When he woke f… |
| WS 1:4:10 | 93:4:10 (or 11) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "My lords, what do you want? As for me, what should I do for you?" he asked.… |
| WS 1:4:11 | 93:4:11 (or 12) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | They answered, "Aren't we the ones you burned in the fire and commanded to be ca… |
| WS 1:4:12 | 93:4:12 (or 13) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "I did not know that punishment like this would find me. What reward should I gi… |
| WS 1:4:13 | 93:4:13 (or 14) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "And now, separate from me the reward I give you - lest you take my body in deat… |
| WS 1:4:14 | 93:4:14 (or 15) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | For I have wronged you, forgive my sin, for it was because of JAH's law that I r… |
| WS 1:4:15 | 93:4:15 (or 16) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | And those honoured martyrs answered him saying, "Because of the harm you have in… |
| WS 1:4:16 | 93:4:16 (or 17) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | However, we were spared for your sake, as it seemed to you that you killed us. Y… |
| WS 1:4:17 | 93:4:17 (or 18) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | But you and the priests of your idols will descend into Gehenna, where there is… |
| WS 1:4:18 | 93:4:18 (or 19) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | Woe to your idols, before which you bowed down, forsaking JAH who was angry with… |
| WS 1:4:19 | 93:4:19 (or 20) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | The king asked them, "What do you command me to do for you, since you have shown… |
| WS 1:4:20 | 93:4:20 (or 21) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | They replied, "Save yourself from entering the Gehenna of Fire, but you cannot s… |
| WS 1:4:21 | 93:4:21 (or 22) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "Your idols are made of silver and gold, stone and wood. They have no understand… |
| WS 1:4:22 | 93:4:22 (or 23) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "They do not kill or save, benefit their friends or harm their enemies, exalt or… |
| WS 1:4:23 | 93:4:23 (or 24) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "They especially do not desire the salvation of people like you, who are dull-he… |
| WS 1:4:24 | 93:4:24 (or 25) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "As Satan and the demons have made their abode in them, they will repay you with… |
| WS 1:4:25 | 93:4:25 (or 26) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | "But you, stop this error and let this be our reward instead. Even though we are… |
| WS 1:4:26 | 93:4:26 (or 27) | LOW | one fusion unlocated in units 2-27; assignments shift by one verse past the fusion | The king was alarmed and completely astonished. As all five drew their swords, h… |
| WS 1:4:27 | 93:4:28 | HIGH | content: king's 'then I knew the dead will rise' = grid 4:28 wording | "Then I knew that even after death, those who are dust will truly rise. As for m… |
| WS 1:4:28 | 93:4:29 | HIGH | name ጺሩጻይዳን at grid 4:29 | From that day on, the king no longer burned the corpses of the Tseerutsaydan who… |
| WS 1:4:29 | 93:4:30 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | As they have misled many for many eras, the idolaters reasoned in error and misl… |
| WS 1:4:30 | 93:4:31 | HIGH | name ሰይጣን at grid 4:31 (pair with next) | They sacrificed their daughters and sons to demons, practicing seduction and dis… |
| WS 1:4:31 | 93:4:32 | HIGH | name ሰይጣን at grid 4:32 (pair with previous) | They married their mothers and abused their aunts and sisters, defiling their bo… |
| WS 1:4:32 | 93:4:33 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | But the Tseerutsaydan, who didn't know JAH's wrath, were completely arrogant and… |
| WS 1:4:33 | 93:4:34 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | If they say, "How will JAH give the Kingdom to people who don't know Him in LAW… |
| WS 1:4:34 | 93:4:35 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | But if they completely repent, He will love them and keep their Kingdom. However… |
| WS 1:4:35 | 93:4:36 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | It is fitting for a king to fear JAH's wrath like his lordship's reputation, and… |
| WS 1:4:36 | 93:4:37 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | It is fitting for elders, chiefs, envoys, and petty kings to be commanded by tho… |
| WS 1:4:37 | 93:4:38 | MEDIUM | offset -1 run pinned by anchors at units 27, 28, 30, 31 | JAH is the Lord of Heaven and Earth, who instills all wrath, for there is no oth… |

| WS 1:5:1 | 93:5:1 | HIGH | content exact: spoonful, swelling foot-to-head, death = grid 5:1 (name ረዓይታዊ 'the Giant' rendered 'one of the sixty warriors') | "One of the sixty warriors was proud, but JAH made his body swell from his foot… |
| WS 1:5:2 | 93:5:2 | HIGH | content: iron bed = grid 5:2 (name ናምሩድ Nimrod rendered 'Korah') | And again, Korah, who built an iron bed, was proud of his power and abundance, b… |
| WS 1:5:3 | 93:5:3 | HIGH | name ናቡከደነፆር (Nebuchadnezzar) at grid 5:3 | And again, Nebuchadnezzar was proud, saying, 'There is no other king besides me,… |
| WS 1:5:4 | 93:5:4-5 (zone) | LOW | fusion zone: units 4-7 cover verses 4-8 (4 units / 5 verses); fusion unlocated in this zone | And JAH separated him from people and sent him to the wilderness for seven years… |
| WS 1:5:5 | 93:5:5-6 (zone) | LOW | fusion zone: units 4-7 cover verses 4-8 (4 units / 5 verses); fusion unlocated in this zone | And when he knew Him in worship, He returned him to his kingdom. Who is it that… |
| WS 1:5:6 | 93:5:6-7 (zone) | LOW | fusion zone: units 4-7 cover verses 4-8 (4 units / 5 verses); fusion unlocated in this zone | How about those who demolished His law and His order, and whom the earth did not… |
| WS 1:5:7 | 93:5:8 | HIGH | name ጺሩጻይዳን at grid 5:8, vocative 'you... proud of your Creator' matches (rendered 'Zerubbabel') | And you, Zerubbabel, love that you might be proud of your Creator, but again, yo… |
| WS 1:5:8 | 93:5:9 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And again, after they entered Sheol, where there is grinding of teeth and mourni… |
| WS 1:5:9 | 93:5:10 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | As for you, you are a man who will die and be destroyed tomorrow, like arrogant… |
| WS 1:5:10 | 93:5:11 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | As for me, I say, 'You are demolished ruins, but you are not JAH, for JAH is the… |
| WS 1:5:11 | 93:5:12 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | He downbases the arrogant ones and honors those who are downbased. He gives firm… |
| WS 1:5:12 | 93:5:13 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | He kills the well ones and raises up the persons who were on the earth, who were… |
| WS 1:5:13 | 93:5:14 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And He sends slaves forth free in life from sin rulership.… |
| WS 1:5:14 | 93:5:15 | HIGH | name ኦ ንጉሥ ጺሩጻይዳን at grid 5:15, 'O king... why do you boast in your idols' word-for-word (rendered 'Zerubbabel') | O King Zerubbabel, why do you boast in your defiled idols who have no benefit?… |
| WS 1:5:15 | 93:5:16 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | But JAH created the earth and heaven and the great seas. He created the moon and… |
| WS 1:5:16 | 93:5:17 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | Man grazes in his field, and he plows until it is dusk, and the stars of heaven… |
| WS 1:5:17 | 93:5:18 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And He calls all in heaven. There is nothing done without Jah knowing it.… |
| WS 1:5:18 | 93:5:19 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | He commanded the angels in heaven to serve Him and to praise His glorified name.… |
| WS 1:5:19 | 93:5:20 | HIGH | names ሩፋኤል (Raphael) + ለጦብያ (Tobiah) at grid 5:20 | Raphael, who was a servant, was sent to Tobit, and he saved Tobiah from death in… |
| WS 1:5:20 | 93:5:21 | HIGH | names ጌዴዎን (Gideon) + ሙሴ (Moses) + Red Sea at grid 5:21 ('angel' rendered 'Holy Michael') | And Holy Michael was sent to Gideon, that he might draw his attention by money,… |
| WS 1:5:21 | 93:5:22 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | As only JAH has said, He led them. There was no different idol with them.… |
| WS 1:5:22 | 93:5:23 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And He sent them forth to crops on the earth.… |
| WS 1:5:23 | 93:5:24 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And He fed them His plantation grain. As He totally loved them, He cherished the… |
| WS 1:5:24 | 93:5:25 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And that you might totally keep His kindreds by what is due, and that you might… |
| WS 1:5:25 | 93:5:26 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | For He has crowned you, making you loftier than all, and your Creator totally cr… |
| WS 1:5:26 | 93:5:27 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And it is proper that you might love your Creator JAH like He loved you, like He… |
| WS 1:5:27 | 93:5:28 | MEDIUM | offset -1 run pinned by anchors at units 7, 14, 19, 20, 28 | And do JAH's accord that He might stand for you, being a guardian over your enem… |
| WS 1:5:28 | 93:5:29 | HIGH | name ለሳኦል (Saul) chosen/crowned over Israel at grid 5:29 | As for you, if you don't know, JAH chose and crowned you over Israel, like He ch… |
| WS 1:5:29 | 93:5:30 (or 31) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | And He gave him a lofty fortune, separating him from his kindreds. JAH crowned y… |
| WS 1:5:30 | 93:5:31 (or 32) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | As JAH has appointed you over them, that you might kill and might save, keep the… |
| WS 1:5:31 | 93:5:32 (or 33) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | "And as JAH has appointed you over all that you might do His accord, be it while… |
| WS 1:5:32 | 93:5:33 (or 34) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | For you are a slave of JAH, who rules all in heaven, and you, do JAH's accord th… |
| WS 1:5:33 | 93:5:34 (or 35) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | There is none who rules Him, but He rules all.… |
| WS 1:5:34 | 93:5:35 (or 36) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | There is none who appointed Him, but He appointed all.… |
| WS 1:5:35 | 93:5:36 (or 37) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | There is none who dismisses Him, but He dismisses all.… |
| WS 1:5:36 | 93:5:37 (or 38) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | There is none who reproaches Him, but He reproaches all.… |
| WS 1:5:37 | 93:5:38 (or 39) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | There is none who makes Him diligent, but He makes all diligent. As heaven and e… |
| WS 1:5:38 | 93:5:39 (or 40) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | He sees all, but there is none who sees Him. He hears the person's prayer who pr… |
| WS 1:5:39 | 93:5:40 (or 41) | LOW | tail: units 29-39 cover verses 30-41 (11 units / 12 verses); one further fusion unlocated in this tail | As He is a king who lives until eternity, He feeds all from His unchanging natur… |

| WS 1:6:1 | 93:6:1 | HIGH | content exact: 'kings write a straight thing because of Him' = grid 6:1 | As He crowns true kings who do His accord, the kings write a straight thing beca… |
| WS 1:6:2 | 93:6:2 | HIGH | name list አብርሃም/ይስሐቅ/ያዕቆብ/ዳዊት/ሰሎሞን/ሕዝቅኤል at grid 6:2 (ሕዝቅኤል Ezekiel rendered 'Hezekiah') | As they have done JAH's accord, He shall shine in a light that isn't examined by… |
| WS 1:6:3 | 93:6:3 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | Heaven's hall is what totally shines, yet Earth's halls aren't like Heaven's hal… |
| WS 1:6:4 | 93:6:4 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | And its totally shining features are unexamined by a person's reasoning. Heaven'… |
| WS 1:6:5 | 93:6:5 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | Like JAH, who is a nature knower, knew, the Heaven's hall that He created is une… |
| WS 1:6:6 | 93:6:6 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | It is quite totally beautiful like this.… |
| WS 1:6:7 | 93:6:7 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | Righteous ones who are firm in religion and virtue are those who shall inherit i… |
| WS 1:6:8 | 93:6:8 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | And there is welfare water that flows from it, and it totally shines like the su… |
| WS 1:6:9 | 93:6:9 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | A garden with beautiful and beloved fruit, with different features and tastes, i… |
| WS 1:6:10 | 93:6:10 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | When a fleshly, bloody person enters it, his soul would separate from his flesh… |
| WS 1:6:11 | 93:6:11 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | Beautiful kings who did JAH's accord shall be irie there. Their honor and place… |
| WS 1:6:12 | 93:6:12 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | He showed that their lordship on Earth was famed and honored, and that their lor… |
| WS 1:6:13 | 93:6:13 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | But kings who were evil in their rule and their kingdoms that JAH gave them, the… |
| WS 1:6:14 | 93:6:14 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | They don't save the destitute and poor ones from the wealthy hand that robs them… |
| WS 1:6:15 | 93:6:15 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | And He shall take them to Gehenna, which is a dark ending. When the lofty day ar… |
| WS 1:6:16 | 93:6:16 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | When nobles and kings who rule this world in this world, there are persons who d… |
| WS 1:6:17 | 93:6:17 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | But JAH, who rules all, is there in Heaven. All persons' souls and all persons'… |
| WS 1:6:18 | 93:6:18 | MEDIUM | sequence at offset 0 after anchors at units 1-2; no anchor inside this stretch | As He is the Earth and Heaven Lord, He examines and knows what kidneys transport… |
| WS 1:6:19 | 93:6:19 (zone) | LOW | Samuel/Saul split zone: units 19-38 cover verses 19-37 (20 units / 19 verses); at least one split in units 19-24, exact seam unlocated | He shall destroy powerful ones' arrogance, who work evil work upon the child who… |
| WS 1:6:20 | 93:6:20 (zone) | LOW | Samuel/Saul split zone: units 19-38 cover verses 19-37 (20 units / 19 verses); at least one split in units 19-24, exact seam unlocated | It isn't by your power that you seized this kingdom. It isn't by your ability th… |
| WS 1:6:21 | 93:6:21 (zone) | LOW | Samuel/Saul split zone: units 19-38 cover verses 19-37 (20 units / 19 verses); at least one split in units 19-24, exact seam unlocated | And JAH told the prophet Samuel, "Go, and as they have saddened Me by demolishin… |
| WS 1:6:22 | 93:6:22 (zone) | LOW | Samuel/Saul split zone: units 19-38 cover verses 19-37 (20 units / 19 verses); at least one split in units 19-24, exact seam unlocated | Because they saddened JAH, He sent Saul that he might destroy them.… |
| WS 1:6:23 | 93:6:23 (zone) | LOW | Samuel/Saul split zone: units 19-38 cover verses 19-37 (20 units / 19 verses); at least one split in units 19-24, exact seam unlocated | But he saved the king from death, and he saved many livestock, beauties, daughte… |
| WS 1:6:24 | 93:6:23 | HIGH | name ለዳዊት (David) son of Jesse anointed at grid 6:23 | Because he stead, anoint Jesse's child David that he might reign over Israel.… |
| WS 1:6:25 | 93:6:24 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | But upon him adjourn, a demon who will strangle and cast him.… |
| WS 1:6:26 | 93:6:25 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | As he refused if I-man gave him a kingdom that he might do My accord, upon the t… |
| WS 1:6:27 | 93:6:26 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | But you, tell him, "You didn't know JAH who gave around this much honor and famo… |
| WS 1:6:28 | 93:6:27 | HIGH | names ሳኦል + ወአጋግ (Saul, Agag) at grid 6:27 | And the prophet Samuel went to King Saul and entered, sitting at a dinner table,… |
| WS 1:6:29 | 93:6:28 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | "Why did you totally ignore JAH who commanded you that you might destroy the liv… |
| WS 1:6:30 | 93:6:29 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | And at that time, the king feared and arose from his throne and told Samuel, "Re… |
| WS 1:6:31 | 93:6:30 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | And Samuel told Saul, "JAH divided your kingdom."… |
| WS 1:6:32 | 93:6:31 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | And again Saul told Samuel before the people, "Honor me and atone my sin before… |
| WS 1:6:33 | 93:6:32 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | Because of this thing, he pierced Amalek's king Agag before he swallowed what he… |
| WS 1:6:34 | 93:6:33 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | Because he demolished JAH's law, and because He was the King of Kings who rules… |
| WS 1:6:35 | 93:6:34 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | For He is all the iration Lord who dismisses all the nobles and kings' authority… |
| WS 1:6:36 | 93:6:35-36 or 36 | LOW | names ዳዊት (6:35) + ሳኦል (6:35, 6:36) both in play; whether this unit covers one verse or two is undetermined | Like Like He spoke, saying, "David's kindred shall go while it was famed and hon… |
| WS 1:6:37 | 93:6:36 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | Because it saddened Him, and because He destroyed the criminals who saddened Him… |
| WS 1:6:38 | 93:6:37 | LOW | offset +1 run suggested by anchors at units 24 and 28, but the Samuel/Saul name cluster (grid 6:19-36) repeats too densely to pin individual units | When it is possible for him to revenge and destroy, and when he has authority, a… |

| WS 1:7:1 | 93:7:1 | HIGH | content exact: 'whether you are a king or a ruler, what are you?' = grid 7:1 | And whether you are a king or a ruler, what important thing are you?… |
| WS 1:7:2 | 93:7:2 | MEDIUM | sequence between anchors at units 1 and 7, offset 0 | Isn't it JAH who created you, bringing you from not living to living, so that yo… |
| WS 1:7:3 | 93:7:3 | MEDIUM | sequence between anchors at units 1 and 7, offset 0 | Just as you beat without mercy those who committed sin, so also there is JAH who… |
| WS 1:7:4 | 93:7:4 | MEDIUM | sequence between anchors at units 1 and 7, offset 0 | Just as you whip him who was not ruled by you and didn't bring a tribute to you,… |
| WS 1:7:5 | 93:7:5 | MEDIUM | sequence between anchors at units 1 and 7, offset 0 | Since He is the One who created you so that you love those who might fear you, a… |
| WS 1:7:6 | 93:7:6 | MEDIUM | sequence between anchors at units 1 and 7, offset 0 | Judge by what is just and true, just as JAH appointed you; yet do not show parti… |
| WS 1:7:7 | 93:7:7 | HIGH | name ሙሴ (Moses) at grid 7:7; water/fire choice (Deut. exhortation) | Just as Moses commanded the children of Israel, saying, "I have presented water… |
| WS 1:7:8 | 93:7:8 (or 9) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | Hear His word that I tell you, so that you might hear His word and might do His… |
| WS 1:7:9 | 93:7:9 (or 10) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | Lest you say, "Who will go up to Heaven again and bring down that word of JAH to… |
| WS 1:7:10 | 93:7:10 (or 11) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | And you did not hear your Creator JAH unless you heard His Book, and you did not… |
| WS 1:7:11 | 93:7:11 (or 12) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | He made you above all, and He crowned you over all His people so that you might… |
| WS 1:7:12 | 93:7:12 (or 13) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | There are those whom you whip for wronging you, and there are those whom you par… |
| WS 1:7:13 | 93:7:13 (or 14) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | And do not show favor or partiality when they argue before you, for earthly poss… |
| WS 1:7:14 | 93:7:14 (or 15) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | If you do His will, JAH will multiply your days in this world for you; but if yo… |
| WS 1:7:15 | 93:7:15 (or 16) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | Consider that you will rise after you die, and that you will be examined standin… |
| WS 1:7:16 | 93:7:16 (or 17) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | If you do good work, you will live in a Garden in the Kingdom of Heaven, in hous… |
| WS 1:7:17 | 93:7:17 (or 18) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | But when you see your feared fame, your warriors' reward, your hanging shield an… |
| WS 1:7:18 | 93:7:18 (or 19) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | But when you see all this, you make your reasoning lofty, and you stiffen your c… |
| WS 1:7:19 | 93:7:19 (or 20) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | For you have totally neglected the appointment He appointed you, and He shall gi… |
| WS 1:7:20 | 93:7:20 (or 21) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | For death shall suddenly come upon you, and judgment shall be done in the resurr… |
| WS 1:7:21 | 93:7:21 (or 22) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | There are none who will honor this world's kings, for because He is the True Jud… |
| WS 1:7:22 | 93:7:22 (or 23) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | Judgment is prepared, and a soul shall quake; at that time sinners' and righteou… |
| WS 1:7:23 | 93:7:23 (or 24) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | And there are none who shall be hidden. When a daughter arrived for birthing, an… |
| WS 1:7:24 | 93:7:24 (or 25) | LOW | one fusion unlocated in units 8-25; assignments shift by one verse past the fusion | And just as clouds cannot prevent rain unless they take and rain toward the plac… |
| WS 1:7:25 | 93:7:26 | HIGH | name ሙሴ at grid 7:26; 'not only by grain/bread' saying | Just as Moses spoke, saying, "It is by words that proceed from JAH's tongue; yet… |
| WS 1:7:26 | 93:7:27 | MEDIUM | offset -1 run after anchor at unit 25 | Behold, it was known that dead persons shall arise by JAH's word.… |
| WS 1:7:27 | 93:7:28 | MEDIUM | offset -1 run after anchor at unit 25 | And again JAH said thus in Deuteronomy because of nobles and kings who do His wi… |
| WS 1:7:28 | 93:7:29 | MEDIUM | offset -1 run after anchor at unit 25 | And again JAH told those who know His judgment, "Know that I was your Creator JA… |
| WS 1:7:29 | 93:7:30 | MEDIUM | offset -1 run after anchor at unit 25 | "I chastise in tribulation and I pardon; I lower toward See'ol and again I send… |
| WS 1:7:30 | 93:7:31 | MEDIUM | offset -1 run after anchor at unit 25 | JAH said thus because of nobles and kings who did not keep His Law, "As earthly… |
| WS 1:7:31 | 93:7:32 | MEDIUM | offset -1 run after anchor at unit 25 | For JAH's calling of righteous ones is for glory, and of sinners for tribulation… |
| WS 1:7:32 | 93:7:33 | MEDIUM | offset -1 run after anchor at unit 25 | He will dismiss the person who did not do His will, but He will appoint the pers… |

## Books 94 and 95 — structural count check

Chapter counts match the grids exactly (21 chapters for book 94,
10 for book 95). Unit counts against grid verses, by chapter:

**Book 94 (2 Meqabyan) — Wikisource 421 units vs grid 433 verses (−12)**

| Chapter | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grid verses | 13 | 11 | 29 | 32 | 19 | 24 | 9 | 26 | 28 | 29 | 26 | 15 | 16 | 36 | 21 | 16 | 12 | 14 | 15 | 14 | 28 |
| WS units | 13 | 11 | 29 | 32 | 18 | 24 | 8 | 24 | 27 | 28 | 25 | 15 | 14 | 36 | 21 | 14 | 12 | 14 | 15 | 14 | 27 |
| Diff | 0 | 0 | 0 | 0 | −1 | 0 | −1 | −2 | −1 | −1 | −1 | 0 | −2 | 0 | 0 | −2 | 0 | 0 | 0 | 0 | −1 |

**Book 95 (3 Meqabyan) — Wikisource 208 units vs grid 209 verses (−1)**

| Chapter | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Grid verses | 24 | 24 | 11 | 36 | 16 | 16 | 5 | 12 | 36 | 29 |
| WS units | 24 | 23 | 11 | 36 | 16 | 16 | 5 | 12 | 36 | 29 |
| Diff | 0 | −1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Findings:

- **Not a clean 1:1 at verse level.** 12 of 21 chapters of book 94
  and 9 of 10 chapters of book 95 match exactly; the rest run short
  by one or two units, i.e. they contain fusions (or omissions) that
  a count check alone cannot locate. Book 94's shortfall totals 12
  verses; book 95's is a single verse in ch 2.
- **Label gaps in book 94, chs 16 and 21:** the bracketed labels run
  1–8, 10–15 (ch 16) and 1–8, 10–28 (ch 21) — label [9] is absent in
  both. The neighbouring units are not double-length (ch 16: units 8
  and 10 run 304/348 chars against a 190-char median; ch 21: 110/120
  against 165), so the gap reads as a dropped or merged label in
  transcription rather than a visibly fused double unit; in ch 16
  the chapter is short a further verse beyond the label gap (labels
  top out at 15 against 16 grid verses). Unresolved at count level.
- **Chapter openings verified by content for ch 1 of each book:**
  WS 2 Meqabyan 1:1 ↔ grid 94:1:1 (Mesopotamia, Syria, Jabbok,
  Jerusalem — word-for-word) and WS 3 Meqabyan 1:1 ↔ grid 95:1:1
  (joy to Egypt, the later era, revenge on the Devil — word-for-word).
  Other chapters' openings are count-checked only, not
  content-verified.
- Numbering formats differ by book and even within book 93 (plain
  "1 " in chs 1–4 and 7, "1." in chs 5–6; bracketed "[1]" throughout
  books 94–95). Any ingest parser must handle all three.

## Provenance note

All three pages, as fetched on 2026-12-14, carry a `{{delete}}`
template tag at the head of their wikitext. Whatever that tag's
outcome on Wikisource, the archived copies in `wikisource/` are the
stable source of record for this parse and for any later ingest;
the live pages should not be assumed permanent.

## What verification this map still needs before any ingest

1. **A gloss-level read of the four LOW zones** (ch 4 units 2–26;
   ch 6 units 19–38; ch 5 units 29–39; ch 1 units 17–28 and ch 7
   units 8–24) to locate the five fusions and the ch 6 split
   exactly. Until then, per-verse alignment inside those zones is
   provisional.
2. **A decision on the name substitutions** (Zerubbabel for
   Tseerutsaydan, Korah for Nimrod, Hezekiah for Ezekiel, Michael
   supplied for "angel", "sixty warriors" for "the Giant"): ingest
   as-is under the draft-translation label, or annotate. The parse
   map treats them as translation artifacts, not as grid errors.
3. **A decision on the chapters 8–36 gap.** This source cannot
   supply English for 518 of book 93's 762 verses. Ingest of the
   page as the book's English rendering would leave those chapters
   Ge'ez-only, visibly gapped — the outcome one downstream carrier
   already refuses on principle.
4. **Books 94–95 seam location:** the 12 shortfall verses of book 94
   and the one of book 95 need the same gloss-level seam check
   before those books are treated as chapter-true at verse level;
   the [9] label gaps in 94 chs 16 and 21 need a ruling on whether
   they are transcription slips or real fusions.
5. **MEDIUM runs** are sequence assignments between anchors, not
   independent verifications; a sample re-check at each chapter
   tail (where drift would show first) is the cheap confirmation
   before ingest relies on them.

*Draft prepared 2026-12-14 from the fetched wikitext and
`bible_v2.db`. No database writes, no ingest, no git operations.*
