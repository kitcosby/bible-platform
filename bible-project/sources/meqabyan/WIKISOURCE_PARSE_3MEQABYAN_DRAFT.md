# Wikisource 3 Meqabyan — draft parse against the Ge'ez grid (2026-12-19)

Prepared under Kit's 2026-12-14 ruling (Option 2: ingest books
94–95 only; book 93 held) and his 2026-12-19 name ruling
(transliteration sufficient where no translation is available).
**This is a draft parse map only. Nothing has been ingested; the
database was not touched.** Sources: the fetched page archived in
`wikisource/translation-3-meqabyan.txt` (English Wikisource,
Translation: namespace, retrieved 2026-12-14 via the MediaWiki API,
CC BY-SA 4.0), read against `bible_v2.db` (`verses`,
`meqabyan_words`, `meqabyan_gloss`) for book 95. Method follows
`WIKISOURCE_PARSE_1MEQABYAN_DRAFT.md`: anchor pinning by names and
distinctive content, HIGH/MEDIUM/LOW grades, fusion/split accounting
per chapter. Draft units are extracted in
`~/workspace/meqabyan-gloss-work/wikisource_3m_units.json`.

## Headline finding — the cleanest of the three books

3 Meqabyan is chapter-true and almost verse-true:

- **All 10 draft chapters open exactly on the corresponding grid
  chapter's verse 1** (content-verified at 1:1 Egypt, 2:1 Job,
  4:1 sheep-from-the-wolf, 5:1 Israel/Garden, 6:1 day of death,
  7:1 David, 8:1 Job, 9:1 heaven/earth order, 10:1 resurrection —
  ch. 3 opens on a fragment verse, see below).
- **208 draft units against 209 grid verses.** Nine of the ten
  chapters match verse-for-verse in count; the single net loss is
  one fusion in ch. 2 (grid 2:14 folded into WS 2:13).
- **No splits.** No grid verse needs two draft units.
- The only genuinely hard ground is the ch. 2 tail / ch. 3 opening,
  where the Ge'ez grid itself breaks a long sentence into fragment
  verses (grid 2:24 = 2 tokens, 3:1 = 1 token, 3:2 = 2 tokens,
  3:5 = 3 tokens) and the translator has re-assembled them into
  readable units. Three units there are LOW and a fourth (WS 3:2) is MEDIUM on its clause head alone.

## Counts

| Side | Chapters | Units / verses |
|---|---|---|
| Wikisource 3 Meqabyan | 10 | 208 numbered units (24, 23, 11, 36, 16, 16, 5, 12, 36, 29) |
| Ge'ez grid book 95 | 10 | 209 verses (24, 24, 11, 36, 16, 16, 5, 12, 36, 29) |

Chapter-level mapping is complete and unambiguous: WS chapter *n*
↔ grid chapter *n*, for *n* = 1–10. Within chapters the texts track
verse-for-verse at offset 0 everywhere except ch. 2, where one
fusion at grid 2:14 shifts units 14–23 to offset +1 (WS unit *u* =
grid verse *u*+1 for *u* = 14–23), and ch. 3, whose opening fragment
verses carry LOW confidence (below).

Confidence over the 208 assigned units (the one GAP carries no unit):


- **HIGH — 52 units** pinned by a name anchor or a distinctive content match to a single grid verse.

- **MEDIUM — 149 units** assigned by sequence inside a run whose offset is fixed by anchors at both ends (or by a chapter whose anchors spread across it at a constant offset).

- **LOW — 7 units** at the ch. 2 tail / ch. 3 opening fragment zone and inside the ch. 2 snare catalogue, where the seam is unlocated or the Ge'ez wording is too fragmentary to check.

- **GAP — 1 grid verse** (2:14) folded into a neighbouring unit, receiving no text of its own.


## Hardest seams

1. **Ch. 2 tail / ch. 3 opening (the fragment zone).** Grid 2:24
   (ወፈጠረ ሎቱ, 'and He created for him', 2 tokens), 3:1 (ወለከሰ,
   1 token, unresolved), 3:2 (ወለአድምሰ ትውህቡ, 'and to Adam were
   given', 2 tokens) and 3:5 (3 tokens, all unresolved) are sentence
   fragments in the Ge'ez grid. The translator re-assembled them:
   WS 2:23 carries grid 2:24's clause but words it mostly from grid
   2:23 and adds a 'many thoughts like the praise of harps' bridge
   that has no counterpart in the grid tokens; WS 3:1 anticipates
   grid 3:4's 'only one thought for you' clause; WS 3:2 supplies
   the 'five evil and five good thoughts' numbers, which appear
   nowhere in the grid tokens. The assignments given (2:24→WS 2:23,
   3:1→WS 3:1, 3:2→WS 3:2, 3:5→WS 3:5) are positional, graded
   LOW/MEDIUM, and are the one place an ingest will carry
   translator-supplied wording over fragmentary Ge'ez.
2. **Ch. 2 snare catalogue (grid 2:3–6).** The Ge'ez list repeats
   its refrains (the 'beautiful women of the world / smelling
   perfumes' clause closes both 2:5 and 2:6); the draft
   redistributes the items (drunkenness and games at 2:5, backbiting
   at 2:6). Endpoints 2:2 and 2:7 are anchored; the item seam inside
   the list is unlocated. Units graded LOW.
3. **Ch. 2 fusion point (grid 2:14).** The fusion itself is certain
   (draft 2:14's fig-tree content is grid 2:15's, and the offset +1
   run is anchored at 2:15, 2:16, 2:17, 2:19, 2:21, 2:23), but
   whether grid 2:14's clause sits in WS 2:13's tail (as mapped) or
   was dropped outright cannot be proved from the wording; the
   mapped reading is the natural one, since WS 2:13's tail ('you
   all went forth and erred from the praise of the Lord because of
   your useless arrogance and stubbornness') matches grid 2:14's
   content closely.

## Name audit

Every proper name in the draft was checked against the Ge'ez at its
mapped verse. Kit's ruling (2026-12-19): a transliteration is
sufficient if a translation is not available — substitutions will
be replaced by transliterations of the Ge'ez name at ingest.

### (a) Transliteration or genuine translation of the Ge'ez name — stands

| Draft name | Ge'ez | Where (grid) |
|---|---|---|
| Egypt | ግብፅ | 1:1 |
| Adam | አዳም | 1:3, 1:15, 2:2, 2:12, 2:15, 2:17, 3:3, 4:1, 4:10, 4:14, 4:18, 4:19, 4:34 |
| Eve | ሔዋን | 2:17, 2:19 (draft also names her at 3:5, 3:9 where the Ge'ez has pronouns only — supplied, referent unambiguous, stands) |
| Job | ኢዮብ | 2:1, 8:1, 8:2 |
| the Devil | ዲያብሎስ | 6:6, 6:9, 8:1, 10:24 (genuine translation; elsewhere in chs. 1–2 and 4 the draft's 'the Devil' renders the speech's speaker, whom the Ge'ez leaves to context — except at 1:1, see (b)) |
| Solomon | ሰሎሞን | 4:15 (draft also names him at 4:18, inside his own quotation — supplied, stands) |
| Moses | ሙሴ | 6:10 |
| Jacob | ያዕቆብ | 6:10 |
| David | ዳዊት | 7:1, 9:23, 9:25 |
| Saul | ሳኦል (እምሳኦል) | 9:25 |
| Israel | እስራኤል | 5:1 |
| Esther | አስቴር | 8:7 |
| Mordecai | መርደክዮስ | 8:7 |
| Judith | ዮዲት | 8:7 |
| Gideon | ጌዴዎን | 8:7 |
| Deborah | ዲቦራ | 8:7 |
| Barak | ባርቅ | 8:7 |
| Jephthah | ዮፍታሔ | 8:7 |
| Samson | ሶምሶን | 8:7 |
| Seraphim / Cherubim | ሱራፌል / ኪሩቤል | 4:6 |
| Indian (jewels) | ህንደኬ | 1:8, 10:21 |

Note on 8:7: the draft reorders the Ge'ez pairs (Mordecai before
Esther, Deborah before Barak, Jephthah before Samson). All eight
names are the Ge'ez names; the reordering is the translator's and
is noted, not corrected, by this parse.

### (b) Substitutions — draft renders a different name than the Ge'ez carries

| WS location | Draft name | Ge'ez name | Gloss layer's rendering | Proposed transliteration |
|---|---|---|---|---|
| WS 1:1 (grid 95:1:1) | "the Devil" (the name is dropped; the figure is carried by title through chs. 1–2) | ሰብልያኖስ | "Sabellius" (Dillmann n10412: ሰብልዮስ, ሰብልያኖስ 'Sabellius') | **Seblyanos** |

Grid 1:1 reads, in sequence: '...who will take revenge for what
[he] oppressed and misled, Seblyanos, who opposes the way of his
Creator' (ዘገፍዓ ወአስሐተ ሰብልያኖስ ዘይጻረራ ለፍኖተ ፈጣሪሁ) — the
postposed subject is the Devil-figure who then speaks chs. 1–2 in
the first person. The draft renders the clauses but nowhere the
name. This is the book-95 instance of the book-93 pattern
(Zerubbabel for ጺሩጻይዳን, Korah for ናምሩድ). At ingest, the name
is to be restored as the transliteration **Seblyanos** where the
draft's 'the Devil' carries it at 1:1; the later first-person
speech needs no name.

### (c) Translator-supplied name where the Ge'ez has no name

| WS location | Draft name | Ge'ez wording | Note |
|---|---|---|---|
| WS 1:1 (grid 95:1:1) | "Christ" | ኄር ወየዋህ ዘይመጽእ — 'the good and meek one who is to come' (no ክርስቶስ token anywhere in book 95) | An interpretive identification of a descriptive epithet, not a transliteration case: there is no Ge'ez name to restore. Flagged so the ingest label and any future word-alignment do not treat 'Christ' as a name match. The draft text stands as the translator's rendering; the epithet's literal sense is 'the good and meek one'. |

## Draft parse map — all 209 grid verses

Proposed Wikisource references are book 95 throughout. 'Unit
opening' quotes the first words of the assigned draft unit.

| Grid verse | Wikisource unit | Confidence | Anchor evidence | Unit opening |
|---|---|---|---|---|

| 95:1:1 | WS 1:1 | HIGH | name ግብፅ (Egypt) at grid 1:1; 'shall come... the good and meek one' = ዘይመጽእ ኄር ወየዋህ; see Name Audit on ሰብልያኖስ and 'Christ' | Christ shall bring joy to the people of Egypt; for He shall come to them… |
| 95:1:2 | WS 1:2 | HIGH | 'turn his lordship into misery and humiliation, for he has been arrogant in his reasoning' = ክብሮ ውስተ መሬት ወኃሣር, ተዓበየ በሕሊናሁ | He shall take revenge and destroy him. He shall turn the Devil's lordshi… |
| 95:1:3 | WS 1:3 | HIGH | 'I will enter the midst of the sea, I will ascend to Heaven... Who is higher than I?' = አበውዕ ውስተ ልበ አብሕርት ወአዓርግ, መኑ ይትሌዓል እምኔየ | He shall turn his lordship into humiliation; for the Devil said, "I will… |
| 95:1:4 | WS 1:4 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "Because I influenced their minds to distance them from the straight Law… |
| 95:1:5 | WS 1:5 | HIGH | 'return to a path smooth for going to Gehenna with me' = ፍኖተ ዚአየ, ይሑሩ ምስሌየ ውስተ ኃጕል | "For I will be the reason they return to a path that is smooth for going… |
| 95:1:6 | WS 1:6 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "Those who loved Him and kept His Law hate me for this reason; but those… |
| 95:1:7 | WS 1:7 | HIGH | 'when I show them the money of this world... beautiful daughters' = አርእዮሙ ንዋየ ዓለም / ላህያተ አንስተ, same show-list sequence as grid | "And when I show them the money of this world, I will mislead their reas… |
| 95:1:8 | WS 1:8 | HIGH | 'shining Indian jewels, silver, and gold' = አዕባነ ህንደኬ ዘያንጸባርቁ ወአዕባነ ወርቅ ወብሩር | "And when I show them shining Indian jewels, silver, and gold, I will di… |
| 95:1:9 | WS 1:9 | HIGH | 'fine clothes, red silk, white silk, and linens' = አልባሰ ቀጠንት ወቢሶሳት ወሲራያት ወዲባጋተ | "And when I show them fine clothes, red silk, white silk, and linens, I … |
| 95:1:10 | WS 1:10 | HIGH | 'jealousy born of arrogance over women, anger and quarrels' = ቅኀዓታት ዘበትዕቢት ወዘበእንተ አንስት ወዘበዕልዕ ወመዓት | "And when I show them jealousy born of arrogance over women, and show th… |
| 95:1:11 | WS 1:11 | HIGH | 'when I show them signs, I will dwell in the minds of their companions' = ትእምርታተ ወእበውዕ ውስተ ልበ ካልዓኒሆሙ | "And when I show them signs, I will dwell in the minds of their companio… |
| 95:1:12 | WS 1:12 | HIGH | 'movement of the stars, passing of clouds, flickering of fire, cries of beasts and birds' = በሩፀተ ከዋክብት, ሥረተ ደመናት (grid list, same order) | "And for those in whom I dwell, I will show them signs—whether it be in … |
| 95:1:13 | WS 1:13 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "They will speak and give signs to their companions; and just as those n… |
| 95:1:14 | WS 1:14 | HIGH | 'they will pay wages to magicians... they know prophecy, they distinguish good from evil' = የሀብዎሙ አሰበ, ማርያኒሆሙ (grid 1:13-14 sign-sayers) | "I will perform these signs for them so that those who examine them migh… |
| 95:1:15 | WS 1:15 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "I will be joyful when they speak this, so that those who perish and err… |
| 95:1:16 | WS 1:16 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "And I will take to destruction all his children who live firmly under m… |
| 95:1:17 | WS 1:17 | HIGH | 'when He commanded that I be bound and cast into Gehenna... grant me a delay that I might speak one thing' = ይዕሥሩኒ ወይደዩኒ ውስተ ኃጕል + plea sequence | "When He increased His anger against me, and when He commanded that I be… |
| 95:1:18 | WS 1:18 | HIGH | 'Speak, I will hear you' = ንብብ ወእሰምዓከ (grid 1:18) | "And my Lord answered me, saying: 'Speak, I will hear you.' At that time… |
| 95:1:19 | WS 1:19 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "'And let those who refused me, who did not err because of me, who did n… |
| 95:1:20 | WS 1:20 | HIGH | 'crown of the authorities called Satans... my throne at Your Right hand' = ሥልጣናት, እለ ተሰምዩ ሰይጣናት, አክሊለ ዚአሆሙ | "'Give them the crown of the authorities called Satans who were sent wit… |
| 95:1:21 | WS 1:21 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "'And let them praise You as You desire; let them be like my hosts and l… |
| 95:1:22 | WS 1:22 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "My Lord answered me, saying: 'As you have misled them while they saw an… |
| 95:1:23 | WS 1:23 | MEDIUM | sequence in the Devil's speech; Ge'ez and draft track clause-for-clause at offset 0 between anchors | "'If they leave the Word of the Books and My Command and come to you—and… |
| 95:1:24 | WS 1:24 | HIGH | 'you shall have no exit from Gehenna forever' = ወአልብክሙ ኑፃዕ እስከ ለዓለመ ዓለም | "You shall receive tribulation in Gehenna until eternity; you shall have… |
| 95:2:1 | WS 2:1 | HIGH | name ኢዮብ (Job) at grid 2:1: 'your throne of lordship to those whom you failed to mislead, like My servant Job' = አወርሶሙ መንብረ ዚአከ, ከመ ኢዮብ ገብርየ | "But I shall bequeath your throne of lordship to those whom you failed t… |
| 95:2:2 | WS 2:2 | MEDIUM | sequence at offset 0 between anchors (Job at 2:1, catalogue close at 2:7) | "And I (the Devil) provoke the children of Adam in all things; if it wer… |
| 95:2:3 | WS 2:3 | LOW | catalogue zone: grid 2:3-6 is a list of snares with repeated refrains (esp. 'beautiful women of the world / smelling perfumes' at both 2:5 and 2:6); draft 2:3-6 redistributes the items (drunkenness, insults, games, backbiting) and the item-for-item seam inside the list is unlocated; endpoints 2:2 and 2:7 are anchored | "Whether it be through the love of drink, food, and clothes; or through … |
| 95:2:4 | WS 2:4 | LOW | catalogue zone: grid 2:3-6 is a list of snares with repeated refrains (esp. 'beautiful women of the world / smelling perfumes' at both 2:5 and 2:6); draft 2:3-6 redistributes the items (drunkenness, insults, games, backbiting) and the item-for-item seam inside the list is unlocated; endpoints 2:2 and 2:7 are anchored | "...or through the desire to hear and see; or the desire to touch and go… |
| 95:2:5 | WS 2:5 | LOW | catalogue zone: grid 2:3-6 is a list of snares with repeated refrains (esp. 'beautiful women of the world / smelling perfumes' at both 2:5 and 2:6); draft 2:3-6 redistributes the items (drunkenness, insults, games, backbiting) and the item-for-item seam inside the list is unlocated; endpoints 2:2 and 2:7 are anchored | "...or through increasing drunkenness and drinking; or through increasin… |
| 95:2:6 | WS 2:6 | LOW | catalogue zone: grid 2:3-6 is a list of snares with repeated refrains (esp. 'beautiful women of the world / smelling perfumes' at both 2:5 and 2:6); draft 2:3-6 redistributes the items (drunkenness, insults, games, backbiting) and the item-for-item seam inside the list is unlocated; endpoints 2:2 and 2:7 are anchored | "...or through quarrels and backbiting their companions; or through look… |
| 95:2:7 | WS 2:7 | HIGH | 'I distance them from the Law of the Lord so they might enter with me into the destruction' = አግኅሦሙ እምፍኖተ እግዚአብሔር, ይባቡ ውስተ ኃጕል | "...I hate them through all this so that they cannot be saved. I distanc… |
| 95:2:8 | WS 2:8 | MEDIUM | sequence at offset 0 between anchors (Job at 2:1, catalogue close at 2:7) | And the prophet told him: "You who destroy people, perish! When you depa… |
| 95:2:9 | WS 2:9 | MEDIUM | sequence at offset 0 between anchors (Job at 2:1, catalogue close at 2:7) | "When your Creator was angry with you, He humbled you from your rank bec… |
| 95:2:10 | WS 2:10 | MEDIUM | sequence at offset 0 between anchors (Job at 2:1, catalogue close at 2:7) | "While you—who are subtle and were created from wind and fire—were arrog… |
| 95:2:11 | WS 2:11 | MEDIUM | sequence at offset 0 between anchors (Job at 2:1, catalogue close at 2:7) | "...when you boasted, the Lord saw your evil work. After you and your ho… |
| 95:2:12 | WS 2:12 | MEDIUM | sequence at offset 0 between anchors (Job at 2:1, catalogue close at 2:7) | "Because you made yourself prouder than all the hosts of Angels who are … |
| 95:2:13 | WS 2:13 | MEDIUM | unit also carries grid 2:14's clause ('you all went forth and erred from the praise of the Lord because of your useless arrogance' = grid 2:14 ምክር ስሕትክሙ እምስብሐተ እግዚአብሔር, ግዝፈተ አልባቢክሙ ወትዕቢተ ሕሊናክሙ); see GAP at 2:14 | "For this reason, the Lord destroyed you, separating you from all the An… |
| 95:2:14 | — (GAP) | GAP | no unit of its own: its clause (the counsel of erring from God's praise, hardness of heart and pride of thought) is folded into WS 2:13's tail; the fusion is what shifts every later unit in the chapter by one (draft 2:14 = grid 2:15, etc.) | — |
| 95:2:15 | WS 2:14 | HIGH | 'He created Adam from the earth so He might be praised by humble beings; He gave him a Command and Law: Do not eat from the fruit of the fig tree' = ፈጠሮ ለአዳም እምነ መሬተ ምድር, ወወሀቦ ሕገ ወትእዛዘ, ፍሬ ዕፅ | "For this reason, He created Adam from the earth so He might be praised … |
| 95:2:16 | WS 2:15 | HIGH | 'He appointed him over all the creation... Do not eat from the one fig tree that brings death... you may eat fruit from all the trees' = ወሤሞ ላዕለ ኵሉ ዘፈጠረ, ብላዕ እምኵሉ ዕፅ ዘውስተ ገነት, ወእምአሐቲ ዕፅ... ኢትብላዕ | "And He appointed him over all the creation He made. He notified him, sa… |
| 95:2:17 | WS 2:16 | HIGH | 'the words you spoke through your tongue to Eve, who was formed from Adam's rib' = ቃል, ላዕለ ሔዋን, ዓፅመ ገቦሁ ለአዳም (poison vomited from the mouth onto Eve) | "When you heard this Word, you placed treachery in his heart by the word… |
| 95:2:18 | WS 2:17 | MEDIUM | 'You misled Adam, who was clean, with firm treachery so that you might make him a law-breaker just like you' = ለበግዕ ንጹሕ በህብል እኩይ, ተረሰዮ ከማከ ተዓደዊ ትእዛዘ | "You misled Adam, who was clean, with firm treachery so that you might m… |
| 95:2:19 | WS 2:18 | HIGH | 'you misled Eve—created like an innocent dove... she also went and misled Adam' = አስሐትካ ለሔዋን, ከመ ርግብ የዋሕ, አስሐተቶ ለልሕኵተ እግዚአብሔር... ብእሲ ዘተፈጥረ እመሬት | "When you misled Eve—who was created like an innocent dove and did not k… |
| 95:2:20 | WS 2:19 | MEDIUM | 'You caused him to betray in a disturbance... you made him deny his Creator's Word' = ውስተ ዘኢኮነ ሁከተ, ይዕሉ ቃለ ፈጣሪሁ (offset +1 run) | "You caused him to betray in a disturbance that did not come from his ow… |
| 95:2:21 | WS 2:20 | HIGH | 'you distanced him from his Creator's Love; you sent him away from the Garden where joy is; you made him give up the food of the Garden' = አርኃቃሁ እምፍቅረ አምላኩ, አውፆዕካሁ እምገነተ ትፍሥሕት | "In your malice, you distanced him from his Creator’s Love; by your reas… |
| 95:2:22 | WS 2:21 | MEDIUM | 'by your lies, you made him thirst for a drink from the Garden... you have quarreled with the innocent creation, Adam, from antiquity, to lower him toward Sheol' = ወሐሰተ ዚአከ አጽማዕከሁ እምስታየ ገነት, ተፃረርካሁ እምትካት ለየዋህ ልሕኵት, ታወርደ ውስተ ሞተ ዚአከ ሲኦል | "For from antiquity, you have quarreled with the innocent creation, Adam… |
| 95:2:23 | WS 2:22 | HIGH | 'although he is earthly, the Lord made him like a subtle Angel who praises his Creator in his flesh, his soul, and his reasoning' = መሬታዊ ረሰዮ መንፈሳዊ ወነባቢ ዘይሴብሕ... በነፍሱ ወበሥጋሁ ወበሕሊናሁ | "And although he is earthly, the Lord made him like a subtle Angel who p… |
| 95:2:24 | WS 2:23 | LOW | FRAGMENT verse (2 tokens: ወፈጠረ ሎቱ 'and He created for him'). WS 2:23 is the unit that carries it, but that unit's wording mostly repeats grid 2:23's clause and adds 'He created many thoughts for him, like the praise of harps' — no harp or thoughts wording exists in grid 2:23-24; the expansion is the translator's (or the Amharic intermediary's). Seam unlocated; see Hardest Seams. | "He created many thoughts for him, like the praise of harps in all their… |
| 95:3:1 | WS 3:1 | LOW | FRAGMENT verse (1 token: ወለከሰ, unresolved in the gloss layer — evidently 'and for you'). WS 3:1's body ('He created only one thought for you, so that you might give total praise while you were sent where your Creator sent you') anticipates grid 3:4's clause; no other grid verse is available for the unit. Seam unlocated; see Hardest Seams. | "But He created only one thought for you, so that you might give total p… |
| 95:3:2 | WS 3:2 | MEDIUM | FRAGMENT verse (2 tokens: ወለአድምሰ ትውህቡ 'and to Adam were given'). WS 3:2's 'five evil thoughts and five good thoughts—ten thoughts in total' has NO numeral wording in the grid tokens at 3:2 (or 3:3); the numbers are supplied by the translator/intermediary. Assigned by position and clause head only. | "But to Adam were given five evil thoughts and five good thoughts—ten th… |
| 95:3:3 | WS 3:3 | HIGH | 'many thoughts like the waves of the sea, or like a whirlwind that scatters dust... like unnumbered raindrops' = ተሐዋስያን ሕሊናተ ከመ ሞገዳተ ባሕር ወከመ ነፋስ ዓውሎ... ወከመ ነጠብጣበ ዝናም ዘኢይትኋለቍ | "Furthermore, he has many thoughts like the waves of the sea, or like a … |
| 95:3:4 | WS 3:4 | HIGH | 'your thought is only one. As you are not fleshly, you have no other thought' = ወለከሰ አሐቲ ሕሊና ወአልቦ ባዕድ እስመ ኢኮንከ ዘሥጋ | "But your thought is only one. As you are not fleshly, you have no other… |
| 95:3:5 | WS 3:5 | LOW | FRAGMENT verse (3 tokens: ወአንተሰ አማሰንኮ ለዘ, all unresolved). WS 3:5's snake/Eve content ('you dwelled in the mind of the snake... Eve heard the words of the snake') is assigned by position between anchors at 3:4 and 3:6 only; the Ge'ez wording cannot be checked token-by-token. | "But you dwelled in the mind of the snake; in evil treachery, you destro… |
| 95:3:6 | WS 3:6 | HIGH | 'After she ate the fig fruit, she came and misled the Lord's first creation, Adam. She brought death upon him and upon her children because she broke her Creator's Command' = ወመጽአተ ወአስሐተቶ ለቀዳማዊ ልሕኵቱ ለእግዚአብሔር በበሊዓ ዕፅ ወአምጽአት ሞተ... ዘተዓደወት ትእዛዘ ፈጣሪሃ | "After she ate the fig fruit, she came and misled the Lord’s first creat… |
| 95:3:7 | WS 3:7 | HIGH | 'They were sent out from the Garden by the Lord's true Judgment. He comforted them in the land... through the children born of their nature and by the crops' = ወጽኡ እምገነት, ናዘዞሙ በምድር... በውሉዶሙ ወበፍሬ ከርሦሙ | "They were sent out from the Garden by the Lord’s true Judgment. He comf… |
| 95:3:8 | WS 3:8 | MEDIUM | sequence at offset 0 in ch. 3 between anchors | "When you expelled them directly from the Garden, so that they might pla… |
| 95:3:9 | WS 3:9 | MEDIUM | sequence at offset 0 in ch. 3 between anchors | "...the Lord gave them trees more green than the trees of the Garden. Ev… |
| 95:3:10 | WS 3:10 | MEDIUM | sequence at offset 0 in ch. 3 between anchors | "As the Lord knows how to comfort His creation, their minds were calmed … |
| 95:3:11 | WS 3:11 | HIGH | 'sent to this world that grows nettles and thorns, they strengthened their minds through water and grain' = ምድረ ሦክ ወአሜከላ, ወይሔድስ ልቦሙ በእክል ወበማይ | "Although they were sent to this world that grows nettles and thorns, th… |
| 95:4:1 | WS 4:1 | HIGH | 'He will save a sheep from a wolf's mouth—that is, Adam from the Devil' = ያነግፎ ለበግዕ እምእደ ተኵላ, ከመ ይትቤዘዎ ለአዳም | The Lord has it in His power to ransom Adam, and He shall put you (the D… |
| 95:4:2 | WS 4:2 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | However, you shall go toward Gehenna, taking with you the people whom yo… |
| 95:4:3 | WS 4:3 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | Those who kept the Law of their Creator, the Lord, shall be joyful with … |
| 95:4:4 | WS 4:4 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But the Lord—who chose you and gave you more than all the Angels like yo… |
| 95:4:5 | WS 4:5 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | Instead, you became infamous and were called one who loves false godhood… |
| 95:4:6 | WS 4:6 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But those who loved the Lord shall be His kindred, like the honored Ange… |
| 95:4:7 | WS 4:7 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But in your arrogance and laziness, you destroyed your own praise, thoug… |
| 95:4:8 | WS 4:8 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | Lest the praise of the Lord—who created you as a tenth tribe—be diminish… |
| 95:4:9 | WS 4:9 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But in the arrogance of your reasoning, you neglected the praise of the … |
| 95:4:10 | WS 4:10 | HIGH | 'He brought soil from the Earth with His glorified Hands; and adding fire, water, and wind, He created Adam' = ነሥአ ምሬተ እምድር በእደዊሁ ቅድስት ወቲስሐ ማየ ወእሳተ ወነፋሰ ወፈጠሮ ለአዳም | He brought soil from the Earth with His glorified Hands; and adding fire… |
| 95:4:11 | WS 4:11 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | He appointed him over all the creation He made by His authority, so that… |
| 95:4:12 | WS 4:12 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But in the stubbornness of your reasoning and your arrogance, you were h… |
| 95:4:13 | WS 4:13 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | Know that His praise was not diminished; for the Lord created Adam, who … |
| 95:4:14 | WS 4:14 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | For He knows all things before they are done. He knew you before He crea… |
| 95:4:15 | WS 4:15 | HIGH | name ሰሎሞን (Solomon) at grid 4:15: 'Just as Solomon spoke, saying: Before the hills were created...' = በከመ ይቤ ሰሎሞን እምቅድመ አውግር | Just as Solomon spoke, saying: "Before the hills were created, and befor… |
| 95:4:16 | WS 4:16 | MEDIUM | continuation fragment: 'before He established the foundations of the hills and mountains' = ወእምቅድመ ያስተዋድድ ምቅዋመ አድባር ወአውግር (sequence in the Solomon quotation, units 15-18) | "...and before He established the foundations of the hills and mountains… |
| 95:4:17 | WS 4:17 | MEDIUM | continuation fragment: 'before daylight and night alternated, and before the sea was bounded by sand' = ወዘእንበለ ተባርዮ ሌሊት ወመዓልት ወዘእንበለ ይኩን መናስግተ ባሕር | "...and before daylight and night alternated, and before the sea was bou… |
| 95:4:18 | WS 4:18 | MEDIUM | continuation fragment: 'before all that is seen today was seen, or any names called today were named' = ወዘእንበለ ያስተርኢ ዘይእዜ ያስተርኢ ወዘእንበለ ይሰመይ ኵሉ ስም; the draft's 'I, Solomon, was created' carries the 4:15 speaker forward (see Name Audit) | "...and before all that is seen today was seen, or any names called toda… |
| 95:4:19 | WS 4:19 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | He created Adam so that His glorified Name might be praised when you mut… |
| 95:4:20 | WS 4:20 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | For being in Heaven, the Lord hears the plea of the poor, and He loves t… |
| 95:4:21 | WS 4:21 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | He loves to save those in whom He dwells who fear Him; yet as He does no… |
| 95:4:22 | WS 4:22 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | And they shall weep while they cry out because of the sins they committe… |
| 95:4:23 | WS 4:23 | HIGH | 'You (the Devil) failed to plead in repentance' = ወአንተሰ ስእንከ ገንየ በንስሐ | You (the Devil) failed to plead in repentance.… |
| 95:4:24 | WS 4:24 | HIGH | 'Adam, who was created from Earth, returned in repentance, weeping bitterly' = ወውእቱሰ መሬት ገብአ በንስሐ እንአ ይበኪ ወያስቆቁ በእንተ ኃጢአቱ | But Adam, who was created from Earth, returned in repentance, weeping bi… |
| 95:4:25 | WS 4:25 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But in your stubbornness and your heart’s arrogance, you did not know th… |
| 95:4:26 | WS 4:26 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But Adam, who is ashes and earth, returned to repentance in mourning and… |
| 95:4:27 | WS 4:27 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But you did not humble your reasoning or yourself before the Lord who cr… |
| 95:4:28 | WS 4:28 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | As for Adam, he humbled himself and pleaded regarding the iniquity he co… |
| 95:4:29 | WS 4:29 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | As you have totally produced crime, it originated from you; yet it was n… |
| 95:4:30 | WS 4:30 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | Before He created you both, He knew you were sinners; and knowing your w… |
| 95:4:31 | WS 4:31 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | But He restored Adam—who was without arrogance or malice—through repenta… |
| 95:4:32 | WS 4:32 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | For a person who does wrong and does not plead in repentance has multipl… |
| 95:4:33 | WS 4:33 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | ...he has truly repented. He has found the work by which he will be save… |
| 95:4:34 | WS 4:34 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | If he does not return to his former sin and continues in this way, this … |
| 95:4:35 | WS 4:35 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | And you (the Devil)—plead in repentance toward your Creator, and do not … |
| 95:4:36 | WS 4:36 | MEDIUM | sequence at offset 0; ch. 4 anchors at 1, 10, 15, 23, 24 spread across the chapter at constant offset | And after their souls are separated from their flesh, their flesh shall … |
| 95:5:1 | WS 5:1 | HIGH | 'do not forget the Lord... whom Israel glorified. He placed you in the Garden' = ቅዱሰ እስራኤል (grid 5:1) | Know the Lord who created you; as He created you in His Features and Exa… |
| 95:5:2 | WS 5:2 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | When you broke His Command, He sent you away from the Garden toward this… |
| 95:5:3 | WS 5:3 | HIGH | 'you are Earth, and she is Earth; you are dust, and she is dust; you are soil, and she is soil' = አንተ ምድር ወይእቲ ምድር ወአንተ ሐመድ ወይእቲ ሐመድ ወአንተ መሬት ወይእቲ... | For you are Earth, and she (the ground) is Earth; you are dust, and she … |
| 95:5:4 | WS 5:4 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | Know what you will answer Him at that time. Think of the good and evil y… |
| 95:5:5 | WS 5:5 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | If you do good, it is a good thing for you, so that you might be joyful … |
| 95:5:6 | WS 5:6 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | But if you do evil, woe to you! For you will receive hardship according … |
| 95:5:7 | WS 5:7 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | And if you betray your companion, and if you call on the Lord’s Name and… |
| 95:5:8 | WS 5:8 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | You tell lies to your companion, pretending they are the Truth, even tho… |
| 95:5:9 | WS 5:9 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | You persuade those around you with your falsehoods as if they were the T… |
| 95:5:10 | WS 5:10 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | When you say "I will give" in your pure reasoning, demons make use of yo… |
| 95:5:11 | WS 5:11 | HIGH | 'Adam's lying children make a false balance' = ሐሳውያን ደቂቀ እጓለ እመሕያው ይዔምፁ መዳልወ | And again, as it has been said: "Adam’s lying children make a false bala… |
| 95:5:12 | WS 5:12 | HIGH | 'O people, do not place your hope in distorted scales and balances, in stealing another's money' = ኦሰብእ ኢትለፈውዋ ለዓመፃ... መዳልው ወበዓምፆ መስፍርት ወበቀሲጠ ንዋየ ባዕድ | O people, do not place your hope in distorted scales and balances, in st… |
| 95:5:13 | WS 5:13 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | If you do this, you will receive your hardship according to your work.… |
| 95:5:14 | WS 5:14 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | O people, be fed by the honest work of your hands; do not desire robbery… |
| 95:5:15 | WS 5:15 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | Even if you eat it, it will not satisfy you. When you die, you will leav… |
| 95:5:16 | WS 5:16 | MEDIUM | sequence at offset 0; ch. 5 anchors at 1, 3, 11, 12 | And if your money increases, do not let it distort your reasoning. As th… |
| 95:6:1 | WS 6:1 | HIGH | 'Think of the day when you will die—when your soul is separated from your flesh, when you leave your money for another' = ወተዘከሩ ዕለተ ሞትክሙ... ትወጽእ ነፍስክሙ እምሥጋክሙ | Think of the day when you will die—when your soul is separated from your… |
| 95:6:2 | WS 6:2 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | The demons that will receive you are evil; their features are ugly and t… |
| 95:6:3 | WS 6:3 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | Because you did not do the Will of your Creator, they will not hear you … |
| 95:6:4 | WS 6:4 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | But those who fulfilled the Lord’s Will have no fear, for the demons fea… |
| 95:6:5 | WS 6:5 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | But the souls of kind people shall be joyful with the Angels in happines… |
| 95:6:6 | WS 6:6 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | Angels of mercy shall receive the souls of kind and righteous people; th… |
| 95:6:7 | WS 6:7 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | O sinners, woe to you! Weep for yourselves before the day of your death … |
| 95:6:8 | WS 6:8 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | Enter into repentance in your current era before your time passes, so th… |
| 95:6:9 | WS 6:9 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | Lest you follow a vain path that distances you from the Lord, let love b… |
| 95:6:10 | WS 6:10 | HIGH | 'As Moses spoke: Jacob ate and was satisfied; he grew fat, tall, and wide' = በከመ ይቤ ሙሴ በልዓ ያዕቆብ ወፀግበ ወሰብሐ ወገዝፈ ወርኀበ (names ሙሴ, ያዕቆብ at grid 6:10) | As Moses spoke: "Jacob ate and was satisfied; he grew fat, tall, and wid… |
| 95:6:11 | WS 6:11 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | "And his lifestyle distanced him from the Lord." As a body sated without… |
| 95:6:12 | WS 6:12 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | But a person who eats in moderation shall live strengthened by the Lord’… |
| 95:6:13 | WS 6:13 | HIGH | 'A kind person shall live in respect, like a lion' = ወጽድቅሰ ከመ አንበሳ ውኩል | A kind person shall live in respect, like a lion.… |
| 95:6:14 | WS 6:14 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | But those who do not love the Lord won't keep His Law, and their reasoni… |
| 95:6:15 | WS 6:15 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | The Lord shall bring sadness and alarm upon them while they are in this … |
| 95:6:16 | WS 6:16 | MEDIUM | sequence at offset 0; ch. 6 anchors at 1, 10, 13; units 15-16 are consecutive fragments of one sentence in both texts | ...lest they be among those who rest from tribulation, and lest their li… |
| 95:7:1 | WS 7:1 | HIGH | 'as David spoke, saying: I have believed in the Lord; I will not fear' = በከመ ይቤ ዳዊት በእግዚአብሔር ተወከልኩ ኢይፈርህ (name ዳዊት at grid 7:1) | But as David spoke, saying: "I have believed in the Lord; I will not fea… |
| 95:7:2 | WS 7:2 | MEDIUM | sequence at offset 0 in the short ch. 7 between the David and widow anchors | And again, as he spoke, saying: "If warriors surround me, I have believe… |
| 95:7:3 | WS 7:3 | MEDIUM | sequence at offset 0 in the short ch. 7 between the David and widow anchors | Who is the person who was put to shame for believing in the Lord? Or who… |
| 95:7:4 | WS 7:4 | MEDIUM | sequence at offset 0 in the short ch. 7 between the David and widow anchors | As He has said: "I love him who loves Me, and I shall honor him who glor… |
| 95:7:5 | WS 7:5 | HIGH | 'Judge with Truth and save the widow; save them so that the Lord might save you' = አድኅኑ ነፍሰ ዕቤር ወአንግፍዎሙ ከመ እግዚአብሔር ያድኅነክሙ | Judge with Truth and save the widow; save them so that the Lord might sa… |
| 95:8:1 | WS 8:1 | HIGH | name ኢዮብ (Job) at grid 8:1: 'Job believed in the Lord... The Lord gave, the Lord withheld... let the Name of the Lord be praised' = ተወከለ ኢዮብ በእግዚአብሔር ወአድኀኖ እምኵሉ ምንዳቤሁ ዘአምጽአ ቦቱ ዲያብሎስ | Job believed in the Lord; because he did not neglect to praise his Creat… |
| 95:8:2 | WS 8:2 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | When the Lord saw that Job’s heart was cleansed from sin, He received hi… |
| 95:8:3 | WS 8:3 | HIGH | 'He gave him wealth that abounded more than his previous wealth... He cured him of his wounds because of his endurance' = ወወሀቦ ብዕለ ዘይበዝኅ እምቀዲሙ ብዕሉ ወፈወሶ እምቍስሉ በእንተ ትዕግሥቱ | And He gave him wealth that abounded more than his previous wealth, beca… |
| 95:8:4 | WS 8:4 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | And if you, like him, endure the tribulation coming from the demons sent… |
| 95:8:5 | WS 8:5 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | Endure the tribulation so that the Lord might be a fortress of refuge fo… |
| 95:8:6 | WS 8:6 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | Beg Him, and He will hear you. Have hope, and He will forgive you. Beg H… |
| 95:8:7 | WS 8:7 | HIGH | name list at grid 8:7: አስቴር, መርደክዮስ, ዮዲት, ጌዴዎን, ባርቅ, ዲቦራ, ሶምሶን, ዮፍታሔ — all eight names in the unit (draft reorders the pairs; see Name Audit) | Think of Mordecai and Esther, Judith and Gideon, Deborah and Barak, Jeph… |
| 95:8:8 | WS 8:8 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | ...and other persons like them who were disciplined to believe in the Lo… |
| 95:8:9 | WS 8:9 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | For the Lord is True, and He does not show favoritism. But those who lov… |
| 95:8:10 | WS 8:10 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | He shall make them joyful in their going out and their coming in, in the… |
| 95:8:11 | WS 8:11 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | For He brings sadness, and He brings pardon.… |
| 95:8:12 | WS 8:12 | MEDIUM | sequence at offset 0; ch. 8 anchors at 1, 3, 7 | He makes poor, and He honors; He makes wretched, and when He honors, He … |
| 95:9:1 | WS 9:1 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Whether it be what is in Heaven or what is on Earth, whether it be subtl… |
| 95:9:2 | WS 9:2 | HIGH | 'Even the track of a vulture that flies in Heaven—He commands it' = ዓሠረ ንስር ዘውስተ ሰማይ ወውእቱ ይኤዝዝ | There is nothing that has departed from the Law and Order of the Lord, w… |
| 95:9:3 | WS 9:3 | HIGH | 'the path of the earth-snake that lives in a cave... and the path of a boat on the sea' = ፍኖተ አርዌ ምድር ውስተ ኰኵሕ... ወፍኖተ ሐመር | He commands the path of the earth-snake that lives in a cave toward wher… |
| 95:9:4 | WS 9:4 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | And apart from the Lord alone, there is none who knows the path where a … |
| 95:9:5 | WS 9:5 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Who knows where it will turn—whether it turns in the wilderness or upon … |
| 95:9:6 | WS 9:6 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | ...or whether it is like the deep wind, or like lightning that straighte… |
| 95:9:7 | WS 9:7 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | ...or whether it is like stars that shine in the deep, or like sand on a… |
| 95:9:8 | WS 9:8 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | ...or whether it is like a foundation stone firmed up on the edge of the… |
| 95:9:9 | WS 9:9 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | ...or whether it is like the reed that the heat of the Sun burns, which … |
| 95:9:10 | WS 9:10 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Or whether it is like misty vapor whose trace is not found? Who knows th… |
| 95:9:11 | WS 9:11 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Since the Thoughts of the Lord are hidden from people, who can examine a… |
| 95:9:12 | WS 9:12 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | As He created Earth upon Water and firmed her up without stakes, there a… |
| 95:9:13 | WS 9:13 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | He commanded the clouds to rain upon the Earth, grew the grass, and grew… |
| 95:9:14 | WS 9:14 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | The Lord is the One who gives the children of Adam joy, fatness, and sat… |
| 95:9:15 | WS 9:15 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | ...and who dressed them in beautiful robes, giving them all love and ple… |
| 95:9:16 | WS 9:16 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | He gives love and honor in the house He prepared and in the Kingdom of H… |
| 95:9:17 | WS 9:17 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | He gives love and honor in the place He prepared and in the Kingdom of H… |
| 95:9:18 | WS 9:18 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | I have seen that He gives them all they ask of Him and fulfills their de… |
| 95:9:19 | WS 9:19 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Do not depart from His Command and His Law, lest He be angry with you an… |
| 95:9:20 | WS 9:20 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Keep the Law of your Creator when your soul is separated from your flesh… |
| 95:9:21 | WS 9:21 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | For the Kingdoms of Earth and Heaven are His; Kingdom and capability are… |
| 95:9:22 | WS 9:22 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | As He makes rich and poor, as He makes wretched and honors—keep the Lord… |
| 95:9:23 | WS 9:23 | HIGH | 'And David spoke because of Him, saying: Man seems vain, and his time passes like a shadow' = ወዳዊትኒ ተነበየ በእንቲአሁ እንዘ ይብል ሰብእሰ ከምቶ ይመስል ወመዋዕሊሁ ከመ ጽላሎት የኃልፍ | And David spoke because of Him, saying: "Man seems vain, and his time pa… |
| 95:9:24 | WS 9:24 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | He spoke of Him, saying: "But Lord, You live forever, and the invocation… |
| 95:9:25 | WS 9:25 | HIGH | 'You returned a kingdom to David, taking it from Saul' = አንተ ነሣእከ መንግሥተ እምሳኦል ወአግባዕከ ኀበ ዳዊት (names ሳኦል, ዳዊት at grid 9:25) | And again he said: "Your Kingdom is the Kingdom of all the world, and Yo… |
| 95:9:26 | WS 9:26 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | But there is none who can appoint You; there is none who can dismiss You… |
| 95:9:27 | WS 9:27 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Your Kingdom won't perish forever, for all generations. There is none wh… |
| 95:9:28 | WS 9:28 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | As He created man in His Features and His example so that they might pra… |
| 95:9:29 | WS 9:29 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Yet they bow to stone, to wood, and to silver and gold worked by a perso… |
| 95:9:30 | WS 9:30 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | They sacrifice sacrifices to them until the smoke of their sacrifice rea… |
| 95:9:31 | WS 9:31 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | They learned to bow to idols and all improper, stained work—fortune-tell… |
| 95:9:32 | WS 9:32 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Since they did not love to worship the Lord—though they could have saved… |
| 95:9:33 | WS 9:33 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | When they all arise together from the graves where they were buried and … |
| 95:9:34 | WS 9:34 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | But the souls of sinners shall live in Gehenna. When the graves are open… |
| 95:9:35 | WS 9:35 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | Just as they were born in their nakedness from their mother’s belly, the… |
| 95:9:36 | WS 9:36 | MEDIUM | sequence at offset 0; ch. 9 anchors at 2, 3, 23, 25 | They shall receive the punishment for their sins upon their bodies; whet… |
| 95:10:1 | WS 10:1 | HIGH | 'if you do not believe the dead will arise, observe how creatures arise in the rainy season without being born of a mother or father' = ኢተአምን ትንሣኤ ሙታን, ይትነሥኡ ነፍሳተ ዘእንበለ ይትወለዱ በክረምት | For the blood of the soul given by the Lord shall dwell in them as it di… |
| 95:10:2 | WS 10:2 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | He commanded them formerly by His Word to die.… |
| 95:10:3 | WS 10:3 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Their flesh being destroyed and rotten, yet renewed again, they shall ar… |
| 95:10:4 | WS 10:4 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Again, when the rain falls and satisfies the Earth, they shall arise as … |
| 95:10:5 | WS 10:5 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Just as those who are ever-living with a soul of blood, and those who li… |
| 95:10:6 | WS 10:6 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Since they are created by His authority and Word without a father or mot… |
| 95:10:7 | WS 10:7 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | As the dead—who were ashes and dust in the grave—shall arise by the Lord… |
| 95:10:8 | WS 10:8 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Just as His Word spoke formerly, they shall arise by the Dew of Pardon f… |
| 95:10:9 | WS 10:9 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Know that you will arise and stand before Him; do not let it seem to you… |
| 95:10:10 | WS 10:10 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | It is not so. You will arise and receive hardship according to the measu… |
| 95:10:11 | WS 10:11 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | In the time of Resurrection, you will receive hardship for all the sins … |
| 95:10:12 | WS 10:12 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Just as you make your false word seem like truth before you, and make th… |
| 95:10:13 | WS 10:13 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Because your soul knows all the evil work you did, and because she will … |
| 95:10:14 | WS 10:14 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | You will be ashamed there because of the sins you committed. You might w… |
| 95:10:15 | WS 10:15 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Those who praise the Lord with the Angels shall receive their reward fro… |
| 95:10:16 | WS 10:16 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Since you were not prepared while you had knowledge and while you had th… |
| 95:10:17 | WS 10:17 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | And because you did not clothe the naked when you had clothes, and you d… |
| 95:10:18 | WS 10:18 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Because you did not teach the sinner when you had knowledge, so that he … |
| 95:10:19 | WS 10:19 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | And because you did not fast or pray when you had the strength to weaken… |
| 95:10:20 | WS 10:20 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | ...which does not favor the pleasures of this world in fine drink and sw… |
| 95:10:21 | WS 10:21 | HIGH | 'honored Indian jewels like emeralds and topazes' = ወበአዕባነ ህንደኬ ክቡራን ወጳዝዮን ወበመረግድ | ...and as you did not fast or pray when you had the strength to subject … |
| 95:10:22 | WS 10:22 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | The true ornament of a person is purity, wisdom, and knowledge—loving on… |
| 95:10:23 | WS 10:23 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | ...and not doing evil to someone who did evil to you. This is true love,… |
| 95:10:24 | WS 10:24 | HIGH | 'the Devil cuts off the hope of those who speak and think this' = ያቀብዖሙ ተስፋ ዲያብሎስ (name ዲያብሎስ at grid 10:24) | Do not say, "After we die we won't arise," for the Devil cuts off the ho… |
| 95:10:25 | WS 10:25 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | For this reason, they shall be reproached according to the measure of th… |
| 95:10:26 | WS 10:26 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | They shall weep at that time because they did not do good works. It woul… |
| 95:10:27 | WS 10:27 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | If we do not weep in this world by our own choice, demons will make us w… |
| 95:10:28 | WS 10:28 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Prepare good works, so that you might cross from death to Life, and go f… |
| 95:10:29 | WS 10:29 | MEDIUM | sequence at offset 0; ch. 10 anchors at 1, 21, 24 | Refuse the pleasures of this world, so that you might be joyful beyond m… |

## Machine-readable remap (TSV)

grid_chapter, grid_verse, ws_chapter, ws_unit — one row per grid
verse; blank ws fields = GAP.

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
1	14	1	14
1	15	1	15
1	16	1	16
1	17	1	17
1	18	1	18
1	19	1	19
1	20	1	20
1	21	1	21
1	22	1	22
1	23	1	23
1	24	1	24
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
2	12	2	12
2	13	2	13
2	14		
2	15	2	14
2	16	2	15
2	17	2	16
2	18	2	17
2	19	2	18
2	20	2	19
2	21	2	20
2	22	2	21
2	23	2	22
2	24	2	23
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
4	33	4	33
4	34	4	34
4	35	4	35
4	36	4	36
5	1	5	1
5	2	5	2
5	3	5	3
5	4	5	4
5	5	5	5
5	6	5	6
5	7	5	7
5	8	5	8
5	9	5	9
5	10	5	10
5	11	5	11
5	12	5	12
5	13	5	13
5	14	5	14
5	15	5	15
5	16	5	16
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
7	1	7	1
7	2	7	2
7	3	7	3
7	4	7	4
7	5	7	5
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
9	1	9	1
9	2	9	2
9	3	9	3
9	4	9	4
9	5	9	5
9	6	9	6
9	7	9	7
9	8	9	8
9	9	9	9
9	10	9	10
9	11	9	11
9	12	9	12
9	13	9	13
9	14	9	14
9	15	9	15
9	16	9	16
9	17	9	17
9	18	9	18
9	19	9	19
9	20	9	20
9	21	9	21
9	22	9	22
9	23	9	23
9	24	9	24
9	25	9	25
9	26	9	26
9	27	9	27
9	28	9	28
9	29	9	29
9	30	9	30
9	31	9	31
9	32	9	32
9	33	9	33
9	34	9	34
9	35	9	35
9	36	9	36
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
10	27	10	27
10	28	10	28
10	29	10	29
```

*Parse prepared 2026-12-19 from the archived Wikisource page and
the live gloss layer (4,958 glossed forms). Research only — no
database writes. Ingest, if Kit calls it, is a separate gated step
and must restore 'Seblyanos' at 1:1 per the 2026-12-19 name ruling.*
