# RESEARCH ROUND 3 — PASS C (2026-12-20)

**Scope:** split artifacts under Kit's compound rule (2026-12-19) + the no-signal pools (batch-87 R6, batch-88 R6) + the batch-87 fresh-composition annex (R5), competing parses (R5b), and ambiguous Dillmann attestation (R4) leftovers. **Read-only; no DB writes.** Layer state at pass start: 7,165 forms / 19,932 tok glossed (89.4%); residue 2,111 forms / 2,362 tok.

**Grading conventions:** HIGH = lexicon attestation for the form itself, unambiguous stem + proven-affix analysis, same-verse doublet, unique one-edit variant, or (widened attestation, 2026-12-19) unambiguous attestation in another Ge'ez text. Context-only inference caps at MEDIUM. In §2 the pool definition is "no recorded stem, no Dillmann attestation, no parse onto a settled form," so **every §2 settlement is context-only and therefore MEDIUM at best** — the candidates below are occurrence-read readings, each with its verse anchor, not lexicon settlements.

**Totals (pass C):**

| Section | Pool | Settle-ready | Still-held |
|---|---|---|---|
| §1 Split artifacts | 13 forms / 19 tok | 13 forms (12 full, 1 partial) | 1 occurrence (ይት at 1M 36:23) |
| §2 No-signal R6 (b87) | 395 forms live (396 in dump) / 395 tok | 262 MEDIUM | 134 |
| §2 No-signal R6 (b88) | 56 forms / 135 tok | 51 MEDIUM | 5 |
| §3 R4 ambiguous attestation | 53 forms / 61 tok | 7 HIGH + 36 MEDIUM | 10 |
| §3 R5 fresh composition | 116 forms / 116 tok | 22 HIGH + 89 MEDIUM | 5 |
| §3 R5b competing parses | 83 forms / 83 tok | 83 MEDIUM | 0 |
| **Pass total** | **729 forms** | **563 forms (29 HIGH, 534 MEDIUM)** | **154 forms + 1 occurrence** |

---

## §1 — Split artifacts under the compound rule

Method: every occurrence located in `meqabyan_words`; the whole form reconstructed from the adjacent token(s); the whole checked against `meqabyan_gloss`. Under the compound rule the fragment row carries the whole word's gloss, with the split disclosed in evidence. Per-occurrence glosses follow the sense-split convention where a fragment's occurrences belong to different wholes.

| Fragment | Occurrence(s) | Whole form | Verdict |
|---|---|---|---|
| ሐዩ (1) | 1M 2:19, after ወተ | ወተሐዩ — settled "and you live" | **Settle-ready** — carries "and you live" |
| ንቱ (1) | 1M 4:32, after ለዝ | ለዝንቱ — row exists; its gloss is the Latin dump of ዝንቱ "this" | **Settle-ready** — compound gloss derivable "to this (one)" (dump-rendering on the whole's row noted) |
| ለዝ (1) | 1M 4:32, head of the same whole | ለዝንቱ (as above) | **Settle-ready** — carries "to this" |
| ድረ (1) | 1M 28:40, after በም | በምድረ "in the land of" — ምድረ settled "earth of"; the በም partner row already carries "part of በምድረ, 'in the land of' (split before ድረ in this witness)" | **Settle-ready** — compound gloss already established on the partner row |
| ትት (2) | 3M 5:6 + ፈደይ; 2M 14:22 + ዓሠር | ትትፈደይ settled "you will be repaid"; ትትዓሠር — ዓሠር's row already reads "part of ትትዓሠር, 'you will be punished' (split after ትት in this witness)" | **Settle-ready** — per-occurrence compound glosses |
| ወአ (2) | 2M 8:17 + ልቦ; 1M 27:11 + ስተናቢሮ | ወአልቦ settled "and there is not"; ወአስተናቢሮ not a row, but ስተናቢሮ settled "he arranged, ordered (it)" | **Settle-ready** — 2M 8:17 attested-whole; 1M 27:11 derived "and he arranged, ordered (it)" (MEDIUM-grade occurrence) |
| ኢያ (1) | 3M 9:19 + ጥፍዕክሙ | ኢያጥፍዕክሙ not a row; paradigm sibling ኢያጥፍዖሙ settled "he will not destroy them" | **Settle-ready MEDIUM** — "he will not destroy you (pl.)" by suffix swap |
| ይት (2) | 2M 20:11 + ፈደዩ; 1M 36:23 + ዔሦሙ | ይትፈደዩ is a row but carries a Latin dump gloss (ፈደየ II "impose tribute" entry text); paradigm (ትትፈደይ "you will be repaid"; context "that they be repaid according to their deeds") gives "they will be repaid". ይትዔሦሙ not a row and ዔሦሙ itself unglossed | **Partially settle-ready** — 2M 20:11 MEDIUM "they will be repaid"; **1M 36:23 occurrence still-held** (whole ይትዔሦሙ unidentified; witness: Leslau CDG s.v. ዔሠ or a printed-edition reading) |
| ኢይት (3) | 1M 8:37, 3M 10:6 + ነሥኡ; 1M 19:11 + ገሃሡ | ኢይትነሥኡ settled "they will not rise" (×2); ኢይትገሃሡ not a row, but ይትገሃሡ settled "they turn aside" and ገሃሡ settled "turn aside (depart)" | **Settle-ready** — 2 occurrences attested-whole; 1M 19:11 derived "they will not turn aside" (MEDIUM) |
| ወይት (2) | + ዌከፍ; + ፌሥሑ | ወይትዌከፍ settled "and he is accepted"; ወይትፌሥሑ settled "and they rejoice" | **Settle-ready** — per-occurrence compound glosses (different wholes) |
| ወትት (1) | 1M 33:6 + ዔበይ | ወትትዔበይ settled "and you exalt yourself" | **Settle-ready** |
| ወእ (1) | 3M 10:10 + መኒ | ወእመኒ settled "and if" | **Settle-ready** |
| ወኢያ (1) | 1M 21:10 + ፈጥን | ወኢያፈጥን settled "and he will not hasten" | **Settle-ready** |

**Further split artifact found in the §2 pool:** ፈጽም (1M 36:19 in the verse's numbering as dumped, 3M 1:19) is the tail of ወይፈጽም split as ወይ + ፈጽም ("…that they do your commandment ወይ **ፈጽም** your will") — whole derivable "and that they fulfil". Counted in §2 below, flagged here as belonging to this class.

**§1 coverage:** 13/13 forms worked; 12 fully settle-ready, 1 (ይት) settle-ready for one of two occurrences. Held remainder: the single occurrence ይት + ዔሦሙ at 1M 36:23.

---

## §2 — No-signal pools (occurrence-reading tranche)

Pool: batch-87 R6 — 395 forms live / 395 tok (the working dump carried 396 forms; one form settled between dossier and live check; all 396 dump forms were worked). Batch-88 R6 — 56 forms / 135 tok. Every occurrence of every form was read in token order with settled neighbours' glosses in view. Context-only ⇒ MEDIUM cap throughout.

### §2a — Batch-88 R6: settle-ready MEDIUM (51 forms / 124 tok)

- ለንጹሐን — "for the pure" — ለ + pl. of ንጹሕ "pure"; prayer of the pure accepted (1M 25:14), paradise prepared ለንጹሐን (2M 16:9)
- ለድኂን — "for salvation" — "they have no hope ለድኂን" ×3 (1M 36:25; 2M 14:9 ×2)
- መይጠ — "the measure of (his wrath)" — ይበዝኅ መይጠ መዓቱ "his wrath abounds in measure" (1M 19:17; 2M 12:8)
- ሞዓባዊ — "the Moabite" — gentilic epithet (2M 1:2, 1:3, 4:15)
- ርጉማነ — "cursed ones" — pl. of ርጉም; antithetic to ቡሩካነ "blessed ones" (2M 10:8, 10:14)
- ስብሐቲሆሙ — "their praises" — ስብሐተ + ሆሙ; parallel settled ስብሐቲሁ (3M 4:11 ×2)
- በአፍቅሮ — "in (his) loving" — በ + አፍቅሮ infinitive; parallel settled አፍቅሮ "and his loving" (3M 2:3–4)
- በኢያእምሮ — "unwittingly, in not knowing" — manslaughter-law frame, antithetic to በአእምሮ "knowingly" (2M 21:19 ×2, 21:20 ×2; 3M 10:18)
- ተጋብኡ — "they gathered together" — winds gather (1M 8:14); resurrection gathering (1M 8:17)
- ትርግም — "that you curse (for me)" — Balaam frame; antithetic to ባረከ "you bless" (2M 10:4 ×2)
- ትእዛዛተ — "commandments of" — construct pl. of ትእዛዝ (1M 36:31; 2M 5:7)
- ኃሣርኪ — "your (f.) shame, disgrace" — ኃሣር + ኪ; Jerusalem addressed (1M 12:1–2)
- ነቢያቲሁ — "his prophets" — ነቢያተ + ሁ (1M 24:7; 2M 3:12)
- ነባቢት — "speaking (f.)" — መንፈሰ እግዚአብሔር ነባቢት (2M 17:6); voice of a speaking instrument (2M 19:2)
- ነትዑ — "they were uprooted, routed" — king fell, ነትዑ and fled (1M 15:13, 15:15)
- አህጉሪሆሙ — "their cities" — አህጉረ pl. of ሀገር + ሆሙ (2M 4:24; 2M 21:17)
- አምሠጡ — "they slipped away, escaped" — youths escaping captors (1M 2:7, 2:13)
- አባግዒሁ — "his sheep" — አባግዕ pl. of በግዕ + ሁ (1M 25:10; 2M 4:16)
- አብዕልት — "the rich (ones)" — antithetic to ነዳያን "the poor" (1M 26:1); resurrection of the አብዕልት (2M 15:16). Cf. b87 አብዕልተ below
- አድያሚሃ — "its districts" — Tyre/Sidon and all አድያሚሃ (1M 13:1); Jerusalem and all አድያሚሃ (2M 1:2)
- አግብርቲሁ — "his servants" — አግብርተ pl. of ገብር + ሁ (1M 36:16, 36:21)
- ኢሰማዕኮ — "you (m.) did not hear" — ኢ + ሰማዕኮ 2ms perfect (1M 7:10 ×2)
- ኢይሠርፅ — "it does not sprout" — root/shoot frame (1M 26:1 ×2)
- ኢይክል — "cannot" — ኢ + ይክል "he is able"; "I cannot transgress" (2M 10:12); wheat cannot fruit without sun/wind (2M 17:3–4)
- እማኅበረ — "from the assembly of" — እም + construct of ማኅበር (2M 4:21; 3M 4:8)
- እፈቅድ — "I desire, I seek" — 1sg impf. of ፈቀደ (1M 24:4; 1M 35:3)
- ከነዓን — "Canaan" — name; kings of Canaan (2M 8:23), idols of Canaan (1M 36:29)
- ወሀቦሙ — "and he gave them" — ወሀበ + ሙ; God gives firmness / authority / of the tree (1M 15:8, 21:22; 3M 3:8; variant subject at 1M 14:5)
- ወሥርዓትየ — "and my ordinances" — parallel ትእዛዝየ (1M 7:31, 12:25, 33:11)
- ወቦእምኒሆሙ — "and there are among them (those who…)" — ቦ existential + እምኒሆሙ; the two classification verses (1M 16:3, 16:4)
- ወኀዘን — "and sorrow" — "no pain ወኀዘን" (2M 13:14–15; 2M 5:2; 3M 6:15)
- ወአማሰኑ — "and they destroyed" — causative of ማሰነ; lands destroyed (2M 10:18, 10:23)
- ወአውግር — "and the valleys" — pl. of ወግር; paired with አድባር "mountains" ×3 (1M 9:9, 21:28; 3M 4:16)
- ወኢትኩኑ — "and do not be" — ወ + ኢ + ትኩኑ 2pl subj. (1M 17:7; 2M 12:4)
- ወኢያነድድ — "and he does not kindle" — parallel መይጠ verse (1M 19:17; 2M 12:8)
- ወኢይቀውም — "and he does not stand" — in God's law / in judgment (1M 14:8, 21:17)
- ወእምድኅሬሁ — "and after him/it" (1M 3:13, 13:8; 2M 5:5)
- ወይሣሃል — "and he has mercy" — series "he kills, makes alive, chastises, ወይሣሃል" (1M 21:24, 21:26; 2M 6:19; 3M 8:11)
- ወይፄውውዎሙ — "and they led them captive" — doubled stem of ፄወወ (1M 28:24, 28:28, 34:13)
- ወፍኖቶሙሰ — "and as for their ways" — ወ + ፍኖቶሙ + ሰ (2M 9:21, 9:24)
- ዓብዳን — "servants" — pl. of ዓብድ (2M 5:19, 7:3)
- ዘወሀብክዎሙ — "that I gave them" — ዘ + ወሀብክ + ዎሙ (1M 30:7, 30:8)
- ዘይክል — "who is able" — ዘ + ይክል (1M 25:11; 2M 6:19; 3M 9:12, 9:26)
- ዛብሎን — "Zabulon" — place name (1M 11:1; 2M 8:8)
- የአምሮሙ — "he knows them" — "he knows them, that they are flesh and blood" (2M 4:9; 2M 12:8)
- የዓብዱ — "they exalt themselves" — የዓብድ + ዉ from ዓበየ (2M 14:8, 18:3)
- ይቀትሎሙ — "that he kill them" — ይ + ቀትል + ዎሙ (1M 6:21, 28:20, 36:17; 2M 4:8)
- ይትመዓዕ — "he is angry" — from መዓት "wrath" (1M 35:1; 2M 1:11; 3M 4:33)
- ይትዔገሥ — "he is patient" — "he does not hasten to destroy but ይትዔገሥ until they return" (1M 24:19, 36:18)
- ይወስዱነ — "they lead me" — ይወስድ + ነ 1sg obj. (2M 20:4, 20:5)
- ደወለ — "region, district" — region of Jordan / Caesarea / Kedar (1M 13:3, 16:9; 2M 8:9)

### §2b — Batch-88 R6: still-held (5 forms / 11 tok)

- ስፍሕት (2) — "ስፍሕት ፍኖተ ወርብብት መርበብተ ሰይጣን" (2M 9:23); "ከመ ምድር ስፍሕት" (2M 17:10). ሰፍሐ "spread out" gives no decidable reading. Witness: Leslau CDG s.v. ሰፍሐ
- ወመገብት (2) — ruler lists (1M 3:16, 4:37). Witness: Leslau CDG s.v. መገብት / ገብተ
- ወጽልሕዋን (2) — see b87 ጽልሕዋን below; undecidable across all three occurrences. Witness: Leslau CDG s.v. ጽልሐ
- ይትሜጠውዎሙ (2) — angel-escort frame (3M 6:5–6); cf. b87 ይትመጠዉ held on the same frame. Witness: Leslau CDG s.v. ሜጠወ
- ጸናፌ (3) — fixed phrase ጸናፌ ጽልመት "— of darkness" in Sheol (1M 5:9, 6:14; 2M 16:12); "depths" is a guess only. Witness: Leslau CDG s.v. ጸናፈ / ጠናፈ

### §2c — Batch-87 R6: settle-ready MEDIUM (262 forms / 262 tok)

Proclitic / suffix compositions on identifiable stems:

- ለሞቶሙ "for their death" (2M 18:3) · ለሠናይት "for good" (1M 22:1) · ለርኁባን "for the hungry" — parallel ለዕሩቃን "for the naked" (2M 4:31) · ለኅሩያኒሁ "to his chosen ones" (2M 11:25) · ለአህጉሪሆሙ "to their cities" (1M 12:31) · ለዝሉፉ "for ever" — variant of ዘልፍ "perpetuity" (1M 1:11) · ለዞይቲሐት "to him who is brought low" (3M 1:15) · ለግዩራን "for the exiles" (1M 24:14)
- ሊቃነ "the elders, chiefs" (3M 2:13) · ሐዋርያተ "apostles, messengers" — "he sent ሐዋርያተ to Israel" (1M 15:2) · መሠረታተ "foundations of" (3M 4:15) · መሠረታቲሆን "their (f.) foundations" (1M 12:31) · መቄዶናውያን "Macedonians" — gentilic, transliteration (1M 36:1) · መንበሮ "his seat, throne" — "the king left መንበሮ and fled" (1M 3:27) · መካኖ "his place" — "I sought the sinner and did not find መካኖ" (2M 21:5) · መደልዋነ "respecters of persons" — "do not be መደልዋነ to the face of man" (1M 17:7) · መጋቤ "provider, gatherer" — "I am መጋቤ of food for the poor and the rich" (1M 30:12) · መጻእኩ "I came" — "if I have not come to judge you" (1M 15:2)
- ሙኀዘ "bank of" — "a tree planted by ሙኀዘ of the water" (3M 9:8) · ሚጣ "he turned" — "God turned the cursing into blessing" (2M 10:7) · ማኅበሮሙ "their assembly" (1M 28:44) · ማኅፀንታ "her womb" — parallel settled ማኅፀና in the same verse (1M 7:24) · ምሕዋሪሁ "its course" — the eagle's course in the sky (3M 9:2) · ምስኪነ "a poor one" — variant of ምስኪን (2M 19:10) · ምስካቦሙ "their resting-place" (1M 26:1) · ምክንያተ "excuse" — "you have no ምክንያተ" (3M 10:11) · ምዕራቢሁ "its setting (west)" — "I send the sun into ምዕራቢሁ" (1M 34:11) · ምግባራቲነ "our deeds" (1M 34:16)
- ረዋጽያነ "runners (couriers)" — "ረዋጽያነ of my horses are worn out" (2M 2:2) · ሠረሩ "they roared" — beasts over the martyrs, crying out (1M 3:24) · ሠራዊቶሙ "their armies" (1M 15:1) · ራጉኤል "Raguel" — name, Tobit frame (1M 5:20) · ሰአሉ "they asked" (1M 28:50) · ሱቱፋነ "partakers, companions" — "they will be ሱቱፋነ with the blessed kings" (1M 29:14) · ስእርተ "the hair of" — fire "cannot burn ስእርተ of their heads" (1M 4:1) · ቀላያተ "the depths" (3M 1:3) · ቀዳሚሁሰ "as for his former (days)" (1M 18:7) · ቄዳር "Kedar" — name (2M 8:9)
- በሐውርተ "in the environs of" (2M 8:2) · በሥርዓትየ "in my ordinance" (1M 33:3) · በበአስማቲሆሙ "by their names" — distributive በበ; "he counts them all by their names" (1M 5:18) · በንዕሶን "in their (f.) youth" (1M 11:1) · በአንብዕ "with tears" — parallel ወበብካይ "and with weeping" (2M 2:8) · በውስቴትከ "in your (m.) midst" (1M 22:7) · በዘመነ "in the time of" (1M 12:6) · በግብሮሙ "in their doing" (1M 14:6) · በፈሪሆቱ "in his fear" (2M 6:16)

Verb paradigm cells and derived stems (context-confirmed):

- ተሣሃለኒ "you (m.) had mercy on me" (2M 11:2) · ተዘርዉ "they were scattered" — the giant's army (1M 28:36) · ተዘኪሮ "remembering" — "he had mercy, ተዘኪሮ the covenant" (2M 3:25) · ተፈደይነ "we were repaid" (2M 18:9) · ተፈጥረት "she was created" — Eve (3M 2:19) · ታስተርእዩ "you (pl.) appear" (1M 4:19) · ታጥፍእ "that you (m.) destroy" (2M 3:3) · ታፈቅረኒ "you (m.) love me" (3M 1:19) · ታፍቅሮ "you (m.) love (him)" — "ታፍቅሮ ለእግዚአብሔር" (1M 5:27) · ትትጋነይ "you (m.) submit" (1M 5:33) · ትክሀድ "you (m.) deny" (3M 10:11) · ትዕግሥቱ "his patience" (3M 8:3) · ትጌግዩ "you (pl.) err" — parallel ወትስሕቱ (2M 7:4) · ትፀውጎ "you (m.) oppress (him)" — "as ትፀውጎ your brother" (3M 5:6) · ትፈቅዱ "you (pl.) desire" — "what ትፈቅዱ, my lords?" (1M 4:11)
- ኀዲጎሙ "forsaking them" — gerund + ሙ (3M 1:23) · ኃለፈት "it (f.) passed away" (1M 25:16) · ኃለፉ "they passed away" (2M 7:7) · ኃብዑ "they hid" — "they hid a snare for me" (2M 20:7) · ኃጣውኢሆሙ "their sinners" (3M 9:36) · ኅሩያነ "chosen ones" (1M 36:14) · ነሠቱ "they tore down" — wall and fence of the holy city (2M 10:19) · ነሳሕከ "you (m.) repented" (2M 2:8) · ነሳሕኩ "I repented" (1M 14:2) · ነጽሮ "looking, seeing" (3M 2:4) · ንውሩ "let us cast" — "let us cast their bodies into the sea" (1M 4:2) · ንጉፋነ "afflicted ones" — "they were not ንጉፋነ by thirst" (2M 18:3) · ንጸርፎሙ "we revile them" (1M 3:10) · ንፉቀ "a hypocrite" — variant of ናፍቅ (2M 3:6)
- አህጉሪ "cities" — pl. variant of አህጉር (2M 10:23) · አምሥጦ "escaping" — "you cannot escape my wrath" (1M 36:10) · አምታቲሆን "their (f.) handmaids" (2M 10:21) · አርእስቲሆሙ "their heads" — dust cast on them (1M 15:9) · አሰበእምሶርያ "tribute from Syria" — አሰበ construct + እም + ሶርያ (2M 8:8) · አስተፋጥን "make haste" — imperative; "make haste to repentance" (3M 10:14) · አብዕልተ "the rich ones" — pl. of ባዕል; "he did not abandon the mighty… nor አብዕልተ and the poor" (2M 19:11) · አብያቲሆሙ "their houses" (1M 24:17) · አትራኖስ "throne" — Greek θρόνος loan; Saul sat ዲበ አትራኖስ (1M 5:29) · አናቅጸ "the gates of" (1M 2:14) · አክሊላቲሆሙ "their crowns" (1M 33:8) · አዕይንትየ "my eyes" (1M 25:6) · አዕፁቂሃ "its branches" (2M 14:14) · አዘዝክዎሙ "I commanded them" (3M 1:6) · አድዋሊሆሙ "their districts" (1M 16:7) · አግብርተ "servants of" — "Abya, Sila, Phinehas, አግብርተ of God Most High" (1M 3:1)
- ኢታንቀልቅል "it is not shaken" — earth founded on the waters (1M 27:1) · ኢትትራከቡ "that you (pl.) not meet" — Pharaoh's army (1M 13:22) · ኢትትአመኑ "do not trust" (1M 24:2) · ኢትንሥኡ "that you (pl.) not take away" — "my soul in death" (1M 4:14) · ኢትኩኑ "do not be" (3M 9:19) · ኢየሐስም "he does not act wickedly" (2M 5:17) · ኢይሰምዑ "they do not hear" (1M 12:5) · እመንበሩ "from his seat" (1M 6:29) · እምንዋሞሙ "from their sleep" (1M 24:9) · እሞቅስሞ "I will cut (them) off" — from my gift (1M 30:8) · እትቤቀለኪ "I will avenge myself on you (f.)" (1M 12:26) · እነብብ "I speak" — Balaam (2M 10:12)
- ኦዓብዳን "O servants" — vocative (2M 21:7) · ከለባት "dogs" — "demons surround you like ከለባት" (3M 5:10) · ከሐድያን "deniers" (1M 24:13) · ክህዱ "they denied" — the resurrection (3M 10:25) · ክሠት "hidden" — "nothing ክሠት is hidden from you" (1M 2:23) · ክቡራኒሆሙ "their nobles" (1M 15:9) · ክነፊሁ "his wing" — "may ክነፊሁ shade your head" (1M 5:28)

ወ- compounds:

- ወለመኳንንተ "and to the rulers of" (1M 7:22) · ወለራጽዮን "and to Ratzion" — name in the idol list (1M 36:29) · ወሊቃናት "and the elders" (1M 25:7) · ወሊቃውንትኒ "and the elders also" (1M 4:37) · ወሐረጎሙኒ "and their vine-shoots also" — Sodom/Gomorrah vine frame (1M 11:7) · ወመንክሮሂ "and his wonders" (1M 19:13) · ወመኳንንቲሆሙኒ "and their rulers also" (1M 24:13) · ወመፋልሐተ "and the kindling of" — furnace-fuel list (1M 3:35) · ወቀነዮሙ "and they oppressed them" (1M 16:4) · ወቅዱሳኒሁ "and his holy ones" (2M 11:25)
- ወበምክንያተ "and by the excuse of" (3M 2:21) · ወበሣልስተ "and on the third" — day (1M 27:6) · ወበራብዕት "and on the fourth" — day (1M 27:8) · ወበዘይመጽእ "and in the (world) to come" (1M 29:13) · ወበዘይረትዕ "and in what is right" (1M 27:2)
- ወተመየጥኩ "and I turned" (2M 20:7) · ወተሠረዋ "and they perished" (1M 12:31) · ወተበሀሉ "and they said" — "they counselled ወተበሀሉ: let us go" (1M 15:10) · ወተአምኅዎሙ "and they kissed them" — beasts and martyrs (1M 3:24) · ወትነብሩ "and you (pl.) dwell" (1M 35:2) · ወኃሣር "and shame" — "his glory into dust ወኃሣር" (3M 1:2) · ወኅሩያን "and chosen ones" (1M 3:6) · ወነዳያንሰ "and as for the poor" (1M 26:1)
- ወአበዊሆሙሰ "and as for their fathers" (1M 18:3) · ወአብጽሖሙ "and he brought them" — to Sinai (1M 13:24) · ወአውሥኦሙ "and he answered them" (1M 3:9) · ወአዝማን "and the seasons" — creation frame (3M 4:16) · ወአግማል "and camels" — livestock list (2M 4:26) · ወአጽንዖሙ "and he made them firm" (1M 27:5) · ወኢለከፎሙ "and it did not touch them" — the fire (1M 4:2) · ወኢረከቦሙ "and he did not find them" — the righteous' corpses hidden (2M 7:9) · ወኢበከያ "and they did not weep" (2M 10:21) · ወኢተዘክሮ "and they did not remember" — their God (2M 5:6) · ወኢታስተርኢ "and it does not appear" — the soul like breath (2M 14:3) · ወኢትበሉ "and do not say" — "we will not rise" (3M 10:24) · ወኢትንሣእ "and do not take" — a bribe (1M 7:14) · ወኢትፍቱ "and do not covet" — Decalogue frame (1M 14:10) · ወኢኃብኡ "and they did not hide" — from the next generation (1M 19:13) · ወኢንሬኢ "and we do not see" — their face (2M 20:6) · ወኢያአምሮ "and he does not know" (2M 8:6) · ወኢይመይጥ "and he does not turn away" — his face (1M 22:10) · ወኢይሰቲ "and he does not drink" — parallel ወኢይበልዕ (2M 5:14) · ወእመአኮሰ "and if not" (1M 15:2) · ወእማኅርክ "and I will plunder you (pl.)" (1M 15:4) · ወእምኵሉሰ "and than all" (1M 2:12) · ወእምድኅሬሁሰ "and after him" (1M 14:3) · ወእትመዓዕ "and I am angry" (1M 12:36) · ወእኔስሕ "and I will repent" (1M 30:4) · ወእፈድዮሙ "and I will repay them" (1M 12:36) · ወወደዮሙ "and they cast them" — into the fire (2M 6:13)
- ወዓልያኒሁ "and his nobles" — "the king's ወዓልያኒሁ, four princes" (1M 2:6) · ወዓመቲከኒ "and your (m.) years also" — "you remain forever, ወዓመቲከኒ do not fail" (2M 13:7) · ወአማስኖ "and destroying it" — gerund (2M 9:22) · ወአምድኅረ "and afterwards" (3M 2:19) · ወአስማቲሆሙ "and their names" — the three brothers (1M 15:8) · ወአስተባዝኆ "and the multiplying of" — their cattle (2M 4:5)
- ወየዓብዱ "and they exalt themselves" (1M 9:6) · ወያሰቅቅዉ "and they lamented" (1M 15:9) · ወያነብራ "and he places it" — the spirit in God's hand (1M 8:11) · ወያንብርከ "and he sets you" — on your throne (1M 5:28) · ወያወርዳ "and brings it down" — the word from heaven (1M 7:9) · ወይለብሱ "and they put on" — sackcloth (1M 15:9) · ወይመጸውቱ "and they give (alms)" — their goods to the poor (2M 5:2) · ወይሠይም "and he appoints" (1M 21:26) · ወይሣሃሎሙ "and he has mercy on them" (2M 3:27) · ወይረግምዎ "and they curse him" (2M 4:28) · ወይርከቡ "and they will find" — their dwelling with their fathers (2M 21:23) · ወይበኪ "and he weeps" (3M 4:32) · ወይትናገሮሙ "and he speaks to them" — Satan in the idols (1M 28:13) · ወይትአመንዎ "and they trust him" — Baal Peor (2M 5:13)
- ወደናግል "and virgins" — spoil list (1M 6:22) · ወጥሪቶሙ "and their possessions" (1M 15:5) · ወፀረፉ "and they blasphemed" (2M 6:8) · ወፈሪሳውያን "and the Pharisees" (2M 14:1)

ዘ- compounds and bare paradigm cells:

- ዘበኢያእምሮ "who in ignorance" — manslaughter frame, parallel ዘበአእምሮ (2M 21:17) · ዘበየዋሃት "who in meekness" — Abel (1M 23:1) · ዘትፈትን "who tests" — "who tests the heart and kidneys" (1M 2:22) · ዘነገሩክሙ "what they told you (pl.)" (1M 20:1) · ዘአንገሦ "whom he made king" (1M 21:21) · ዘአግብኡ "that they brought in" — the censers (2M 11:11) · ዘኢይክል "who cannot" (3M 4:8) · ዘያነድድ "that kindles" — fire (2M 12:2) · ዘይባርከከ "who blesses you (m.)" (2M 10:14) · ዘይጸልእ "who hates" (2M 8:13) · ዘገበርካሁ "that you (m.) did it" (2M 3:3)
- የሐልቁ "they perish" (1M 24:19) · የዓቅቦሙ "he guards them" (1M 21:10) · ያሕዩ "he makes alive" — "he ያሕዩ and he kills" (3M 8:10) · ያምጽኡ "that they bring" — the beasts (1M 3:22) · ያስተኃፍረከ "he will put you (m.) to shame" (3M 4:1) · ያስተፌሥሑ "they gladden" (2M 19:3) · ያቀድም "he first (takes up)" — his sanctuary (2M 10:23) · ያብርሁ "that they give light" — sun and moon (1M 27:8) · ያንግሥ "that he make (him) king" (1M 29:16) · ያውዒ "that it burn" (1M 4:1) · ያውዕዩ "that they burn" (1M 4:1) · ያዓፅዎን "they shut them (f.) in" — souls of sinners (1M 8:12) · ያገርር "he will be humbled" — "all your enemies ያገርር to you" (2M 9:10) · ያግብዑ "that they gather in" — to the king's treasuries (1M 28:42)
- ይሄልዉ "they remain" — the nations as God ordained (1M 16:2) · ይመሲ "it becomes evening" (1M 5:17) · ይረክቦሙ "it will befall them" (2M 8:26) · ይርዐዩ "they see" — variant of ይሬእዩ (1M 24:12) · ይሰድድዎሙ "that they set (them) on them" — the beasts (1M 3:23) · ይስእልዎ "they ask him" (1M 21:27) · ይቀርቦሙ "it comes near them" — no evil (1M 19:11) · ይብልዕዎሙ "that they devour them" (1M 4:4) · ይብራህ "shines" — variant of ያበርህ (3M 4:16) · ይብጻሕ "that it reach" — all the cities of Persia (1M 28:41) · ይተከል "is planted" — the cedar (1M 8:35) · ይትሐሰቦሙ "it will be reckoned to them" (3M 10:24) · ይትረከቡ "will be found" — resurrection bodies (2M 14:6) · ይትቃተሉ "that they fight one another" — the Levites (1M 14:17) · ይትኀጐሉ "they perish" (3M 1:15) · ይትኀጐል "he perishes" (3M 1:15) · ይትኔበዩ "they prophesy" (1M 28:2) · ይትአመን "he trusts" — in his idol (1M 1:10) · ይትወለዱ "they are born" — souls in winter (3M 10:1) · ይትዌደስ "he is praised" (3M 10:14) · ይትዔገሡ "they abstain" — from all evil (2M 21:22) · ይትገፍዑ "they are wronged" (1M 13:11) · ይንሣእ "that he take away" — the kingdom (Absalom) (1M 29:12) · ይወስዱክሙ "they will lead you (pl.)" (2M 18:1) · ይውዒ "he burns" — the sinner burns the poor (1M 19:9) · ይዔምፁ "they falsify" — the scales (3M 5:11) · ይዝብጥዎሙ "that they beat them" — with rods (1M 3:13) · ይዝፍኑ "to dance" — "they arose ይዝፍኑ" (1M 14:13) · ይደነግፅ "he is terrified" — parallel ወይደመም "and is amazed" (1M 4:27) · ይግዕዝ "he helps" — "to him who has no helper, he ይግዕዝ all" (1M 5:37) · ይጐይይ "he flees" — the wicked, none pursuing (3M 6:12) · ይጼልል "hovers, overshadows" — the Spirit over the water (3M 10:5) · ይጽብዕዎ "that they make war on him" (2M 4:28) · ይፈደፍድ "it increases exceedingly" — their shame (1M 6:14)
- ድኂነ "salvation" — construct; Satan: "that they cannot (attain) ድኂነ" (3M 2:7) · ጌጋዩ "his former error" (3M 4:33) · ግነይ "submit yourself" — imperative (3M 4:35) · ግንፋሎሙ "their oppression" — by Egypt (1M 29:2) · ግፍዓ "the violent (ones)" (1M 24:21) · ጽሑፋነ "written (ones)" — deeds seen ጽሑፋነ before your eyes (2M 14:35) · ፈሪሳውያን "the Pharisees" (2M 14:6) · ፈጽም "fulfil, complete" — **split tail of ወይፈጽም** (see §1 note): "…and ፈጽም your will" (3M 1:19) · ዓቢያተ "great deeds" — "who did ዓቢያተ in Egypt" (1M 13:21) · ዕዘኒሁ "his ear" — "his ear is open" (2M 2:10) · ተከዜ "Tekeze" — river name (2M 8:9) · አሜኔሴር "Amenemser" — name, king of Syria (1M 16:4) · አረባማያን "Arbamayans" — gentilic (2M 5:11) · አርጤክስስ "Artaxerxes" — name (1M 28:40) · አክራንድስ "Akrandes" — name, king of Midian (1M 15:1) · ለበዉ "they knew, they learned" — spelling variant of ለብዉ; parallel ይለብዉ in the same verse (1M 19:13)

### §2d — Batch-87 R6: still-held (134 forms / 134 tok)

Witness for the whole set: Leslau CDG s.v. the form, or a printed-edition reading of the occurrence. Sub-groups by blocker:

**Garbled / unparseable compounds (witness: printed-edition reading):** ለአልክምዎሙ (3M 6:3) · አልብክንፈርሃ (1M 12:38) · ነዋኀተወይበስል (2M 17:7) · እምውታምወትቀውም (1M 7:16) · ወእንተኒኢተስሕት (1M 10:3) · ያርብህኒህየ (1M 13:20) · ዮምበዕክሙ (1M 13:20) · ዘንችበለ (1M 17:3) · አሌለለ (1M 13:17)

**Context does not decide between live senses:** ለረአታይ (1M 15:11) · ለገረግ (2M 1:1) · ልሁያተ (1M 19:3) · መናስግቲሁ (1M 27:5) · መንትዕተ (3M 9:5) · መካብ (2M 18:11) · መጽያሕቶ (1M 9:9) · ማዕዘንተ (1M 28:35) · ሞጣሕተ (3M 9:15) · ሰቁኢለ (1M 7:18) · ሰንዳሊ (1M 1:23) · ቅኀዓታት (3M 1:10) · በህይብ (3M 9:30) · በቍምቍኒ (1M 25:15) · በበእገዋሊሁ (1M 14:4) · በትሑት (3M 4:19) · በውቲትኪ (2M 19:7) · ብነውስተ (1M 25:5) · ተሊዎቶ (1M 4:30) · ተላቢ + ተዓርርኑ + የዓርርኑ (agriculture riddle, 1M 8:31–32) · ተዓምነ (1M 19:5) · ተዓይልሂ (3M 9:5) · ትረክቦሙ (2M 15:18) · ትቀሥሮ (1M 7:4) · ትዌውዕ (1M 12:21) · ቶሳሕካሁ (3M 2:20) · ናሕሰ (1M 3:31) · አሐሰዩ (2M 15:11) · አሐፅፅ (1M 33:4) · አሕሰምክሙ (2M 18:2) · አምኮቶ (1M 15:18) · አምዓዓኒ (1M 12:32) · አረሲስ (1M 3:21) · አስተዳሎከ (1M 4:17) · አቅስስቲሆሙ (1M 15:13) · አቤሐሰ (1M 23:3) · አብክቋላቲሁ (1M 21:12) · አኅሠሮሙ (1M 19:8) · አውራኂሆሙ (1M 25:18) · አድባሪከ (2M 2:7) · አጥረዋይ (1M 9:3) · ኢበላህኮ (3M 10:17) · ኢትትሐከዩ (1M 36:15) · ኢያስተፂንሶሙ (2M 21:12) + ወኢያስቲፂንሶሙ (1M 21:29) · ኢያእኰቶ (2M 12:13) · እምሰሲትከ (1M 8:24) · እምአግዕዎ (2M 21:22) · እምዕዓተኒ (2M 3:4) · እራሱ (1M 4:4) · እንትጎ (3M 2:11) · ከዕወተ (2M 9:22) · ኵያንው + ወአክኮኪ (bow-shot verse, 2M 2:4) · ኵይንዊሆሙ (1M 15:13) · ወለብአሰ (1M 21:21) · ወለታሕይ (1M 27:4) · ወለአበሪ (1M 25:5) · ወለእንጐታትኒ (1M 30:14) · ወሐልደዋ (3M 6:1) · ወሚሎናት (2M 4:19) · ወቀሪቦሙ (1M 3:35) · ወበበምርዉ (2M 16:7) · ወበአፍአ (2M 15:20) · ወበእተዝኪ (1M 19:4) · ወበኮሬብሂ (1M 14:12) · ወበጉዕትያ (1M 27:20) · ወተማላዕካሁ (3M 4:29) · ወተበቀሎሙ (2M 9:6) · ወተፌሲ (2M 6:23) · ወኆፃደተ (2M 11:13) · ወንዒዎሙኒ (1M 2:10) · ወአልዓሉ (1M 21:5) · ወአልዓሎ (1M 27:3) · ወአመተርኅዉ (3M 9:34) · ወአሰሰልኩ (1M 12:15) · ወአስመረሰ (3M 4:14) · ወአብጽንቲሆሙ (1M 4:6) · ወአዕኰቱ (1M 3:3) · ወአፍላጢስ (1M 3:35) · ወኢየዓርዝዋ (1M 12:19) · ወኢይምሰልከ (3M 10:9) · ወኤምሕርከ (2M 19:11) · ወኪያነሰ (1M 4:17) · ወኵዓትዋ (2M 1:8) · ወውዋዒሆሙ (1M 36:30) · ወዓሣዕነ (2M 20:3) · ወዓረዝኩክሙ (1M 24:3) · ወዕፀብጦሙ (3M 1:3) · ወዘበዕልዕ (3M 1:10) · ወየአኪ (2M 13:4) · ወይትዌ (2M 21:27) · ወይዜንዉ (3M 1:14) · ወዲማሶ (1M 9:3 — name in the soothsayer list; identification unproven) · ወገረሞሙ (2M 6:12) · ወጽጡህ (2M 9:13) · ዓባኡ (1M 12:32) · ዕሩፋነ (3M 6:16) · ዕራቃ (3M 9:33) · ዘውኀጥዎ (1M 24:12) · ዘየአኪ (2M 2:4) · ዘይረድኦሙ (1M 15:7) · የሐርጽ (2M 8:4) · ያስተሐይጹ (1M 1:26) · ያቀብዖሙ (3M 10:24) · ይሃረኒ (1M 6:31) · ይመከንዩ (2M 20:13) · ይሴፎ (2M 10:5) · ይትሃከሎሙ (2M 14:29) · ይትመጠዉ (2M 20:10 — angel-escort frame, same blocker as b88 ይትሜጠውዎሙ; Leslau s.v. ሜጠወ) · ይትሜ (2M 4:13) · ይትበቀሉ (2M 1:5) · ይትከዓው (1M 22:7) · ይትካፈሉ (1M 12:41) · ይዴግኑከ (2M 2:3) · ይጣዕጣዕ (3M 4:15) · ይፍርሁከ (1M 7:5) · ደምሰሶሙ (2M 10:16) · ጽልሕዋን (1M 28:39 — third occurrence of the b88 pair; undecidable across all three) · ጽንሐሐ (2M 11:24) · ፍናወ (1M 33:2 — ፍኖት "way" hypothesis noted, spelling unproven) · ለዓጣሌ (1M 9:2 — a wild animal? Leslau s.v. ዓጣሌ)

**§2 coverage:** b87 396/396 dump forms read (262 settle-ready MEDIUM, 134 held); b88 56/56 read (51 settle-ready MEDIUM, 5 held). Combined §2: 313 settle-ready MEDIUM / 139 held of 452 forms. No HIGH in §2 by construction (context-only pool).

---

## §3 — R4 + R5 + R5b leftovers

### §3a — R4 ambiguous Dillmann attestation (53 forms)

Method: candidate entries pulled from `dillmann_entries.csv` by the entry numbers in each form's recorded evidence; occurrence contexts read. HIGH where candidate entries converge on one sense or the exact form/phrase is attested in a host entry's body with identical context; MEDIUM where context chooses between live rivals or the gloss is compositional; held where neither host fits.

**HIGH (7):**
- ሃይማኖት — "faith" — homograph hosts n79/n5483 converge (b87 R4)
- ሐጣብያነ — "hewers (of wood)" — n983 body cites ሐጣብያነ ዕፅ at Jos 9:25; the occurrence is that exact phrase
- ሰዋቅ — "prop, support" — n2956 headword lists ሰዋቅ as variant of ስዋቅ; second host converges
- ያንድዱ — "they kindle" — n5169 body cites ያንድዱ እቶነ, the Daniel-furnace phrase; occurrence is that context
- ጣቃ — "gloom, darkness" — n8837/n8855/n8979 converge; day-of-darkness list
- ሊባኖስ — "Lebanon" — name, 3 tok; "cedar of Lebanon", "mountains of Lebanon" (b88 R4)
- ብሩሃት — "shining (f. pl.)" — n3863 cites ብሩሃተ in its body; contexts stars/eyes shining (b88 R4)

**MEDIUM (36):**
- ሀብልከ "your rope" (n742 ሐብል "rope" + ከ; "your rope draws you"; n61 "mock" rejected) · ለሐሣር "to shame, for disgrace" (fold of ለኀሣር) · ለኃጥዕ "for the sinner" (context-only; recorded hosts are body-string false friends; true parse ለ + ኃጥዕ participle) · ለንፍሐተ "for the blowing (of the horn)" (n3154 body cites the exact phrase በዳግም ንፍሐተ ቀርን) · መናግንተ "kindling material" (n5169's body cites this very Daniel-furnace list; n1411 "siege engine" rejected) · መናፍቃን "heretics" (n5346 participle plural) · ቀዊም "upright, standing" (n3551 ቀዋም, Lud. variant ቀዊም) · ተቀንየ "was subjected" (n3520 over n3515 "sing"; Rom 8:20 frame) · ንፍሐተ "blowing (of the horn)" (as ለንፍሐተ) · አህባለ "cords, fibres (of the root)" (fold plural of ሐብል) · አህባል "ropes, cords" ("like ropes in their necks") · አሕሩግ "vine shoots" (n665 lists አሕሩግ as plural of ሐረግ; trellis context over n666 "rams") · አቍያጽ "legs, shins" (n3597 lists the plural of ቍይጽ) · አክማሪሁ "his heaps (of grain)" (n6053 ክምር + ሁ) · ኢትትአመንዋ "do not trust (pl.)" (n5471 ተአምነ III,1) · እምበልዓ "from eating" (context-only; parse እም + በልዓ from በልዐ) · ወመቅዓን "and narrow, straitened" (n11695 Voc. Ae. ጸቢብ "narrow") · ወመቅድሐ "and the borer (ear-awl)" (n3609, torture-instrument list) · ወመናፍቃን "and heretics" · ወተጠይሮ "and divination, augury" (n9029 ተጠየረ; "— by stars" sin list) · ወታወፅዕ "and it brings forth" (fold; grain context) · ወአሥተፌሥሆሙ "and he will gladden them" (fold variant; cf. corrected ያስተፌሥሖሙ) · ወኢተክህሎ "and it cannot be" (n5969 ተክህለ "to be possible") · ወዲባጋተ "and brocades (silk cloths)" (garment list decisive; ዲባጋት = brocade, cf. Arabic dībāj) · ውስጦሙ "their interior" (n6596 ውስጥ + ሙ) · ዘአውፃዕኩክሙ "(who) I brought you (pl.) out" (fold; "I am the LORD your God who brought you out…") · ይጸልዖ "he hates him" (fold of ይጸልኦ; antithetic to ይፈቅር "loves") · ደይዎሙ "put them, cast them" (n12254 body cites ወደይዎሙ "and they cast them into…") · ጠይቁ "they observed, they saw" (n9037 ጠየቀ) · ፀውዕዎ "call upon him" (fold ጸውዕዎ; parallel ሰአልዎ "ask him") · ፍጹም "complete, perfect" (n10123 over n10134 "foremost")
- b88 R4: መካን "place" (n6296 over n1457 "barren (f.)") · ቀጠንት "fine linen, thin cloth" (context-only; garment lists at both occurrences) · ትትፈጋዕ "you delight, you live in delight" (n10089 ተፈግዐ) · ወመንሥኤ "and the one who raises" (n4811 መንሥኢ) · የኃዝኑ "they grieve" (hosts false friends; true lexeme ኀዝነ; antithetic to ይትፌሥሑ at both occurrences)

**Still-held (10):**
- ሰፊሆሙ — hosts ርሒብ "wide" / ረፋኢ "healer" both fail the "hands joined in prayer" context. Witness: Leslau CDG s.v. ሰፍሐ / ስፍሕ
- አባይ — hosts ሐባሊ "fraudulent" / አባዊ "the Nile, flood" neither fits 1M 6:14. Witness: Leslau CDG
- ወሕፀፀ — fold variants ወሕጸጸ/ወኅፀፀ ungrounded. Witness: Leslau CDG s.v. ሕፀፀ / ኅፀፀ
- ወቈሳቍሰ — hosts (ብሳጥ "carpet" etc.) fail the spoil list. Witness: Leslau CDG
- ወኢታንኅ — hosts ፈተለ "twist" / ፀፈረ "plait" fail. Witness: Leslau CDG
- ዘኀለ — hosts ኅሊና "thought" / ቅጽበት fail. Witness: Leslau CDG
- ይትመላህ — folds ይትመላሕ/ይትመላኅ ungrounded. Witness: Leslau CDG
- ይፅብዕዎሙ — witness: Leslau CDG s.v. ጽብዐ
- ፆላዕት — witness: Leslau CDG
- እብል (b88, 3 tok) — the dossier's own fork unresolved; the n12309 epithet sense does not fit the subordinating use at 3M 1:17–18; a ብህለ-subjunctive hypothesis ("while I say") noted but NOT verified. Witness: Leslau CDG s.v. እብል, or a second witness

### §3b — R5 fresh-composition annex (116 forms)

Conventions: pure proclitic + settled target exact = HIGH; suffix / paradigm / construct compositions = MEDIUM; recorded target a false friend or affix pattern unproven = held with the reason named.

**HIGH (22)** — proclitic exact on settled targets: እምላዕሌሁ "from over him" · እምርኁቅ "from afar" · እምቀደምት "from the former ones" · እምአቡሁ "from his father" · እምአብድንቲሆሙ "from their corpses" · እምአፉሁ "from his mouth" · እምእሳት "from fire" · እምዕበየ "from the greatness of" · እምዘየአምሩ "from what they know" · እምጽባሕ "from the morning" · ወለኃጥእ "and to the sinner" · ወለእስራኤል "and to Israel" · ወበሕይወቶሙ "and in their life" · ወበምንዳቤ "and in affliction" · ወበእከየ "and in evil" · ወበይእቲ "and in that (f.)" · ወኢየሐውሩ "and they do not go" · ወኢይግበሩ "and they do not do" · ወእምላዕለ "and from above" · ወእምአሐቲ "and from the one (f.)" · ወእምአሕዛበ "and from the peoples of" · ወእምይእቲ "and from that (f.)"

**MEDIUM (89):**
- ሀብትየ "my gift" · ለመርገም "to cursing" (turned from cursing into blessing) · ለርእስክሙ "for yourselves" (idiom, 3M 5:12) · ለቢጽክሙ "to your (pl.) neighbour" (same verse; ቢጽ = neighbour — the dump's neighbour gloss "your (pl.) house" for ቢጽክሙ is itself suspect) · ርእስነ "ourselves" · ርእስኪ "your (f.) head" · ሕይወተክሙ "your (pl.) life" · ለውእቶሙኒ "to them also" (ኒ enclitic; ሞዓብኒ pattern) · ለዓማፅያን "to the violent ones" · ለዕፀው "to the trees" · ለዘአንተ "to that you (m.)" · ለዘይመልክ "to (him) who rules" · ርእይዎሙ "they saw them" · በኀቤነ "before us, in our regard" · በኀይልከ "by your (m.) strength" · በእግር "on foot" · በዘዘርአ "by what (God) sowed"
- ተወከልክሙ "you (pl.) trusted" · ትመጽአክሙ "you (pl.) will come" · አሀብክሙ "I will give you (pl.)" and አሀብክዎ "I will give him" (**recorded target ሀበ "where" is a false friend**; true parse አሀብ, 1sg imperfect of ወሀበ "to give", + object suffix; both contexts decisive) · አርእየከ "I show you (m.)" · አበስኩ "I sinned" · ኢሖርክሙ "you (pl.) did not go" · ኢሰማዕኩ "I did not hear" (recorded target ሰማዕ "hear!" is the paradigm neighbour, not the stem) · ኢተአመንዎ "they did not trust" · ኢትኩን "do not be" · ኢየኃልቅ "it will not fail" · ኢየዓቀብኩሙ "you (pl.) did not keep" (ኢ + 2mpl perfect, the ኢገበርክሙ pattern) · ኢጾምከ "you (m.) did not fast" (parallel ኢጸለይከ "you did not pray")
- ወለባዕዳን "and to others" · ወለብሩርኒ "and to silver also" · ወለዕብን "and to stone" · ወመዓዛሁ "and its fragrance" · ወረከብዎሙ "and they found them" · ወሶቤሃኒ "and at that time also" · ወቀተልዎሙ "and they killed them" · ወበመሰንቆ "and with the harp" (መሰንቆ = lyre/harp; music context) · ወበምሕራማቲሆሙ "and by their sacred (precincts)" (weak; target Latin "sacrum septum") · ወበርእየ "and by the sight of" · ወበዕብን "and in stone" · ወበዘይትፈቀድ "and in what is fitting" · ወተአመንከ "and you (m.) trusted" · ወተውኔት "and sport, and play" · ወነገሥቶሙኒ "and their kings also" · ወነፍሶሙኒ "and their souls also" · ወአልባሲሆሙኒ "and their garments also" · ወአመጽእ "and I will bring" · ወአምሳል "and likeness" · ወአኅደሮሙ "and he settled them" · ወአዕዱግ "and the donkeys" · ወአድኃንክዎሙ "and I saved them" · ወአድኅንክሙ "and I will save you (pl.)" · ወአገብርዎሙ "and he enslaved them" (causative አገብረ + ሙ; "their enemy afflicted them — and subjugated them") · ወኢምንተኒ "and nothing at all" · ወኢረከብኩ "and I did not find" · ወኢየአምርዋ "and they do not know it (f.)" · ወኢይመስልከ "and do not be like (him)" (weak)
- ወኪያሆሙኒ "and them also" · ወውሉደከ "and your (m.) children" · ወዘርአከ "and your (m.) seed" (1M 36:8, blessing series ተግባረከ / ወዘርአከ / ወውሉደከ — noun reading, NOT the recorded verb target ዘርአ "he sowed") · ወዘተርፈ "and what remains" · ወዘገዳም "and what is in the wilderness" · ወዝክሮሙኒ "and their remembrance also" · ወየሀቦሙ "and that he give them" · ወየማኖሙ "and their right (side)" (recorded target's Latin is a body-string; የማን = right hand/side) · ወየአምርዎ "and they know him" · ወይማህርክዎሙ "and they take them captive" (ይማህርክ from ማረከ "take captive"; recorded target is a dump string) · ወይሥረይ "and he forgives (him)" (ሥረይ ሎቱ ኃጢአቶ frame) · ወይኤዝዞሙ "and he commands them" (ኤዘዘ = አዘዘ variant; recorded target false) · ወድካም "and weariness"
- ዕፀውኒ "the trees also" · ዘሖርኩ "that I went" · ዘበኅቡዕ "which is in secret" (ዘ + በ + ኅቡዕ) · ዘትፈርሃኒ "that you (f.) fear" (the 1M 12:18 feminine frame form) · ዘአመጽእ "who brings" · ዘአበስከ "that you (m.) sinned" · ዘአገብርዎሙ "that they imposed on them" (Egypt frame: "all the work ዘአገብርዎሙ") · ዘአግብኦ "who brought (it) upon" (Seblyanos frame) · ዘኢአምኑ "that they did not believe" · ዘዘልፍ "of perpetuity" ("the perpetual sacrifice") · ዘያነሥኦ "which lifts (it) up" (storm wind lifting dust) · ዘይስሕት "who leads astray" (the tyrant) · የዓውድ "it encompasses, it goes around" · ይሢም "he appoints" · ይቤሉክሙ "they say to you (pl.)" (1M 13:20 verse pair with ፈነውክሙ) · ይወድቅ "he casts down" · ጸሎትየ "my prayer" · ፈነውክሙ "you (pl.) sent" (1M 13:20)

**Still-held (5):**
- ነገድከ — target ነገደ's sense not cleanly established in-house. Witness: Leslau CDG s.v. ነገደ
- እምካልዓኒከ — suffix stack on ካልዓ unproven
- ወመጠውክዋ — parse/sense unproven
- ወኢይብልዋ — context does not decide
- ዘአደሞ — recorded target ደሞ "his blood"; the verb reading the context wants is unverified

### §3c — R5b competing parses (83 forms)

All 83 worked against their occurrences. In every case the competing parses are base / construct / suffixed variants of one lexeme, and the occurrence decides the composition; all settle **MEDIUM** (composition on settled stems, context-confirmed):

- ሀገርክሙ "your (pl.) city" (1M 35:5) · ለሲሳይክሙ "for your (pl.) food" (2M 7:5) · ለቤትየ "for my house" (2M 11:12) · ለነፍስነ "for our soul" (1M 4:26) · ለነፍስየ "for my soul" (2M 6:15) · ለካህናትኒ "for the priests also" (2M 11:5) · ለወርቅኒ "to gold also" (3M 9:29) · ለዘአድኀኖሙ "to him who saved them" (2M 3:26) · ለዘይመጽእ "to him who comes" (1M 25:8) · ለፀርክሙ "to your (pl.) enemy" (2M 21:9 — note: the settled neighbour row ፀርክሙ itself carries the gloss "your blessing" in the layer, which this reading contradicts; flagged for the correction queue, not settled here) · ርእሰክሙ "yourselves" (2M 12:1) · በሕይወትከ "in your (m.) life" (3M 10:15) · በምንትኒ "in anything at all" (2M 10:25) · በበሥርዓቶሙ "in their own ordinance" (1M 21:20) · በኃጢአትከ "in your (m.) sin" (3M 10:11) · በኃጢአትየ "in my sin" (2M 3:12) · በዘአልቦሙ "in that they have nothing" (1M 1:17) · በዘገብርነ "by what we have done" (2M 18:8) · በዘገብርከ "by what you (m.) have done" (1M 18:1) · ነገርዎሙ "their words" (3M 1:13) · አዘዝከነ "you (m.) commanded us" (1M 2:21) · አፍቀርኩኪ "I loved you (f.)" (1M 12:36) · እምሕግየ "from my law" (2M 12:6) · እምኀቤሁ "from before him" (2M 9:16) · እምኀቤከ "from before you (m.)" (3M 4:29) · እምነፍስየ "from my soul" (2M 10:13) · እምእግዚኦሙ "from their Lord" (3M 1:6) · እምዘርእየ "from what I saw" (2M 4:11 — weakest of the set: the rival stem ዘርአ "seed" rejected on the hearing-the-report frame) · እምደቂቆሙ "from their children" (1M 19:13) · እከይክሙ "your (pl.) evil" (1M 3:18) · ከርሥክሙ "your (pl.) belly" (2M 21:11) · ክሣደክሙ "your (pl.) neck" (1M 36:1) · ወሀብከኒ "you (m.) gave me" (3M 1:19) · ወለሕይወት "and for life" (1M 8:37) · ወለሠናያት "and to the beautiful (f. pl.)" (2M 19:1) · ወለሠናይ "and to the good" (1M 12:10) · ወለሰብእኒ "and to man also" (1M 1:18) · ወለሳኦልኒ "and to Saul also" (1M 6:35) · ወለአራዊትኒ "and to the wild beasts also" (1M 30:13) · ወለአዕዋፍኒ "and to the birds also" (1M 30:13) · ወለእምነ "and to our mother" — Eve (1M 19:6) · ወሖርከ "and you (m.) go" (1M 36:13) · ወመሥዋዕትኒ "and sacrifices also" (2M 4:16) · ወመንግሥትየ "and my kingdom" (1M 30:3) · ወምንትኪ "and what are you (f.)" (2M 13:6) · ወሠራዊትከኒ "and your (m.) hosts also" (3M 2:13) · ወርቅክሙ "your (pl.) gold" (2M 21:7) · ወሰብእኒ "and man also" (1M 21:22) · ወቃልነ "and our voice" (2M 18:10) · ወበሌሊት "and by night" (1M 27:8) · ወበማይ "and with water" (3M 3:11) · ወበትሕትናሁ "and in his humility" (2M 11:1) · ወበፍርሃትከ "and in your (m.) fear" (2M 3:9) · ወኃጢአትነ "and our sins" (1M 18:9) · ወአራዊትኒ "and the wild beasts also" (1M 35:7) · ወአዘዝከነ "and you (m.) commanded us" (1M 4:12) · ወአግበርዎሙ "and they made them serve" (1M 29:2) · ወኢምንትኒ "and nothing at all" (1M 15:14) · ወኢረስይዎ "and they did not place (him)" — before them (1M 18:2) · ወኢይሡዑ "and they do not sacrifice" (1M 29:3) · ወኢገበርክሙ "and you (pl.) did not do" (2M 12:1) · ወእምነገር "and from evil speech" (2M 21:16) · ወእምነፋስ "and from the wind" (1M 8:8) · ወእሳትኒ "and the fire also" (1M 8:10) · ወከዋክብትኒ "and the stars also" (1M 13:6) · ወዘሐፂን "and what is of iron" (1M 1:19) · ወዘገዳምኒ "and what is in the wilderness also" (2M 4:6) · ወይሁብዎሙ "and they give them" (3M 1:13) · ወይነስሕ "and he repents" (3M 10:18) · ወፍሥሐሆሙኒ "and their joy also" (1M 25:15) · ወፍሬሁኒ "and its fruit also" (2M 16:5) · ዘበሰማያትኒ "who are in the heavens also" (1M 22:4) · ዘበትዕቢት "that in pride" (3M 1:10) · ዘተወከልነ "that we trusted" (1M 4:12) · ዘትዘርዕ "that you (f.) sow" (1M 8:24) · ዘአዘዘኒ "which he commanded me" (2M 3:12) · ዘአዘዝከነ "which you (m.) commanded us" (1M 3:36) · ዘእምፀሮሙ "that from their enemy" (1M 21:14) · ዘይዘርዕ "that he sows" (1M 8:24) · ዘይገብርዎ "that they do it" (2M 6:5) · ዘገበርክዎ "that you (m.) did to him" (1M 14:2) · ይኩንክሙ "he will be for you (pl.)" (3M 8:5) · ገጽክሙ "your (pl.) face" (1M 3:1)

**§3 coverage:** R4 53/53 worked (43 settle-ready, 10 held); R5 116/116 worked (111 settle-ready, 5 held); R5b 83/83 worked (83 settle-ready, 0 held). §3 total: 237 settle-ready (29 HIGH, 208 MEDIUM), 15 held, of 252 forms / 263 tok.

---

## Pass C — overall coverage statement

Every form in every assigned pool was worked against its occurrences: §1 13/13 forms (19 tok, one occurrence held), §2 452/452 forms (b87 dump 396 + b88 56; 313 settle-ready MEDIUM, 139 held), §3 252/252 forms (237 settle-ready — 29 HIGH, 208 MEDIUM — 15 held). **Pass total: 563 forms settle-ready (29 HIGH, 534 MEDIUM); 154 forms still-held, plus 1 held occurrence (ይት at 1M 36:23).** All held items name their witness — overwhelmingly Leslau CDG (the library request is already in) or a printed-edition reading of the occurrence. Nothing in this file has been applied to the DB; settlement happens only on Kit's ruling, in a batch, under the standing apply discipline.

Two flags for the parent pass, surfaced by the reading: (1) the settled row ፀርክሙ carries the gloss "your blessing" in the layer, but both its own context (2M 21:9 area) and the R5b form ለፀርክሙ read "your (pl.) enemy" — a correction-queue candidate; (2) ቢጽክሙ's neighbour gloss "your (pl.) house" for ቢጽ looks wrong against ለቢጽክሙ "to your (pl.) neighbour" (3M 5:12) — same queue.
