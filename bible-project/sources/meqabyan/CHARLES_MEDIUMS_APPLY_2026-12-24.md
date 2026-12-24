# Charles MEDIUMs apply — 2026-12-24

**Ruling (Kit, Bible project chat, 2026-12-24 ~00:16 PT):** "Rule the 37 in now; verse-audit the 1,059, then in."

Source list: `charles_mediums_list_2026-12-24.csv` (built from the 2026-12-23 residue round's candidates file). Verified from source before any write: 1,096 forms = 37 subclass A (multi-event, charles_events ≥ 2) + 1,059 subclass C (single-event, Charles only); every form's occurrence count matches its token count in books 91/92 in the word table; none of the 1,096 was already in the gloss layer; none is on the held list. Route tag for the whole pass: `charles-mediums-2026-12-24`. Layer before the pass: 13,769 rows / 13,322 glossed forms / 32,124 glossed tokens / 447 unresolved rows.

## Phase 1 — the 37 multi-event forms, ruled in directly

Applied **37 forms / 176 tokens** in one transaction, no audit gate (per the ruling). Backup first: `bible_v2.db.bak-pre-charles-mediums-20261224082719`; dry-run on a workspace copy (13,769 → 13,806, 0 skipped); live apply 13,769 → 13,806; per-row in-transaction read-back assertions; independent read-back 37/37 byte-exact; quick_check ok; FK gate 176,042 (all kjv_words, = baseline, no new violations); tracked CSV regenerated and matched at 13,806 rows.

Name-casing normalization (disclosed): three of the 37 carried lowercase name transliterations from the Charles alignment. The layer's settled convention glosses proper names capitalized with proper_name=1 (in-table precedent: ለራሔል 'Rachel', route charles-alignment). These three were applied capitalized with proper_name=1, each recorded in its evidence string:

- ራሔል — proposed 'rachel' → applied 'Rachel' (proper_name=1)
- ለላባ — proposed 'laban' → applied 'Laban' (proper_name=1)
- ስምዖን — proposed 'simeon' → applied 'Simeon' (proper_name=1)

All other 34 glosses byte-exact as proposed.

Process note: the first phase-1 attempt rolled back on `database is locked` (a concurrent long read held the DB); the live DB was verified unchanged (13,769 rows, none of the 37 present) before the successful re-run.

## Phase 2 — verse audit of the 1,059 single-event forms

Method: per-form context files (10 chunks) giving every occurrence verse — Ge'ez line with the target marked and neighbouring tokens glossed from the layer, plus Charles's English — audited form by form against every occurrence, the round-1 discipline: PASS only if the gloss fits every occurrence; FIX where the sense is right and the verse plainly corrects the wording; PULL where the gloss fails any occurrence (wrong person/number asserted, suffix person asserted against the form, wrong lexeme, alignment landed on a neighbouring token, name read as common word or the reverse, negation ignored, unverifiable). Nothing guessed: unverifiable stayed pulled.

| chunk | PASS | FIX | PULL |
|---|---|---|---|
| 1 | 64 | 14 | 28 |
| 2 | 60 | 19 | 27 |
| 3 | 72 | 5 | 29 |
| 4 | 44 | 16 | 46 |
| 5 | 55 | 21 | 30 |
| 6 | 67 | 14 | 25 |
| 7 | 48 | 12 | 46 |
| 8 | 66 | 12 | 28 |
| 9 | 67 | 2 | 37 |
| 10 | 63 | 10 | 32 |
| **total** | **606** | **125** | **328** |

Survivors **731** (PASS 606 + FIX 125) applied in one transaction: 963 tokens. Pulls **328** (582 tokens) stay unglossed, listed below for Kit. Backup first: `bible_v2.db.bak-pre-charles-mediums-phase2-20261224083353`; dry-run on a workspace copy (13,806 → 14,537, 0 skipped); live apply committed 731 rows; independent read-back 731/731 byte-exact, and 0 pulled forms present; quick_check ok; FK gate 176,042 (all kjv_words, = baseline).

Dominant pull patterns reported by the auditors: the single alignment event had landed on a neighbouring token (the largest class); ኢ- negation carried by the form but ignored by the gloss (19 forms in chunk 4 alone); proper names read as common words and the reverse; demonstratives glossed as nouns; OCR garble in Charles's text carried into the proposed gloss (the FIX class cleaned the survivable cases: footnote digits and garbled letters stripped, name spellings capitalized per Charles).

### Wording fixes (125) — proposed → applied

- ሄኖስ — 'enos' → 'Enos' — Charles treats it as the proper name 'Enos' at 91 37:1; proposed is lowercase
- ለሄኖክ — 'enoch' → 'Enoch' — Charles treats it as the proper name 'Enoch' at 91 12:3 and 91 71:5 (Enoch's own spirit, he is the narrator); proposed is lowercase
- ለሮቤል — 'reuben' → 'Reuben' — Charles treats it as the proper name 'Reuben' at 92 33:15; proposed is lowercase
- ለሰቂሞን — 'shechem' → 'Shechem' — Charles treats it as the proper name 'Shechem' at 92 30:26; proposed is lowercase
- ለሰዊማ — 'shechem' → 'Shechem' — Charles treats it as the proper name 'Shechem' at 92 30:1; proposed is lowercase
- ለሴሎም — 'shelah' → 'Shelah' — Charles treats it as the proper name 'Shelah' at 92 41:20; proposed is lowercase
- ለትዕማር — 'tamar' → 'Tamar' — Charles treats it as the proper name 'Tamar' at 92 41:6; proposed is lowercase
- ለአርስየላልዩር — 'uriel' → 'Uriel' — Charles treats it as the proper name 'Uriel' at 91 10:1; proposed is lowercase
- ለአውናን — 'onan' → 'Onan' — Charles treats it as the proper name 'Onan' at 92 41:4; proposed is lowercase
- ለኢዮክቤት — 'jochebed' → 'Jochebed' — Charles treats it as the proper name 'Jochebed' at 92 47:8; proposed is lowercase
- ለዘለፋ — 'zilpah' → 'Zilpah' — Charles treats it as the proper name 'Zilpah' at 92 28:9; proposed is lowercase
- ላሜክ — 'lamech' → 'Lamech' — Charles treats it as the proper name 'Lamech' in all occurrences (e.g. 91 106:4, 92 4:27); proposed is lowercase
- መጥሪት — 'matarat' → 'Matarat' — Charles treats it as the proper name 'Matarat' at 92 38:23; proposed is lowercase
- ምልክኤል — 'milki'el' → 'Milki'el' — Charles treats it as the proper name 'Milki'el' at 91 82:13; proposed is lowercase
- ራሱእያል — 'rasuial' → 'Rasuial' — Proper name in Charles at 92 4:16 ('daughter of Rasuial'); capitalize
- ራኪኤል — 'rak6'el' → 'Rak6'el' — Proper name in Charles at 92 4:33 ('daughter of Rak6'el'); capitalize
- ሮቤልሃ — 'reuben' → 'Reuben' — Proper name in Charles at 92 28:17; capitalize
- ሰቂማ — 'shechemites' → 'Shechemites' — Proper collective name in Charles at 92 30:5 ('men of the Shechemites'); capitalize
- ሱሰን — 'susan' → 'Susan' — Proper name in Charles at 92 8:1 ('daughter of Susan'); capitalize
- ሲናአር — 'shinar' → 'Shinar' — Proper name in Charles at 92 13:22 ('king of Shinar'); capitalize
- ሳሌምሃ — 'salem' → 'Salem' — Proper name in Charles at 92 30:1 ('went up to Salem'); capitalize
- ሴለሳር — 's&l'asar' → 'S&l'asar' — Proper name in Charles at 92 13:22 ('king of S&l'asar'); capitalize
- ስምዖንሃ — 'simeon' → 'Simeon' — Proper name in Charles at 92 42:6 ('detained Simeon'); capitalize
- ስምያዛ — 'samjiza' → 'Samjiza' — Proper name (the angel leader) at 91 69:2 in Charles as 'Samjiza'; capitalize
- ቀራናኤም — 'knrnaim' → 'Knrnaim' — Proper place name in Charles at 92 29:10; capitalize
- ቃላት — 'voices8' → 'voices' — Footnote digit in Charles at 92 2:2 is not part of the gloss; form means 'voices' at both 2:2 and 17:15
- ቃይናን — 'cainan' → 'Cainan' — Proper name in Charles at 91 37:1 ('son of Cainan'); capitalize
- ቄልጥ — 'qelt' → 'Qelt' — Proper place name in Charles at 92 8:26 ('mountains of Qelt'); capitalize
- በዐስብከ — 'wagesj' → 'wages' — Trailing 'j' in Charles at 92 28:26 is a footnote artifact, not part of the gloss 'wages' (for thy wages)
- ቤልሖር — 'beliar' → 'Beliar' — Proper name in Charles at 92 1:20 ('spirit of Beliar'); capitalize
- ቤልአር — 'beliar' → 'Beliar' — Proper name in Charles at 92 15:33 ('sons of Beliar'); capitalize
- ብናሴ — 'benass' → 'Benass' — Proper name (a name of the moon) in Charles at 91 78:2; capitalize
- ቦኤር — 'beor' → 'Beor' — Proper name in Charles at 92 38:16 ('son of Beor'); capitalize
- ተርሙት — 'tharmuth' → 'Tharmuth' — 92 47:5: Charles treats it as a proper name, 'Tharmuth the daughter of Pharaoh'; proposed gloss is lowercase
- ቴምናታ — 'timnah' → 'Timnah' — 92 41:9: Charles treats it as a place name, 'the way to Timnah'; proposed gloss is lowercase
- ቶማስ — 't6mas' → 'Tomas' — 91 78:1: a proper name, second name of the sun in Charles's list; proposed 't6mas' is a lowercase OCR-garbled form of the name
- ናን — 'kenan' → 'Kenan' — 92 4:13: a proper name, 'he called his name Kenan' in Charles; proposed gloss is lowercase
- ኔስታግ — 'ne'stag' → 'Ne'stag' — 92 11:9: a proper name, 'the daughter of Ne'stag of the Chaldees' in Charles; proposed gloss is lowercase
- አመርፋል — 'amraphel' → 'Amraphel' — proper name, capitalized in Charles at 92 13:22
- አሜዛራክ — 'semjaza' → 'Semjaza' — proper name, capitalized in Charles at 91 8:3
- አራሃ — 'ara' → 'Ara' — proper name (city), capitalized in Charles at 92 11:3
- አራን — 'haran' → 'Haran' — proper name, capitalized in Charles at 92 12:14 and 12:30
- አርሜን — 'armen' → 'Armen' — proper name, capitalized in Charles at 91 69:2
- አስኔት — 'asenath' → 'Asenath' — proper name, capitalized in Charles at 92 44:24
- አብርሃምሰ — 'abraham' → 'Abraham' — proper name, capitalized in Charles at 92 23:10 (topical -ሰ unglossed)
- አካዕ — 'akae' → 'Akae' — proper name (of the oath), capitalized in Charles at 91 69:15
- አውኡቱ — 'avith' → 'Avith' — proper name (city), capitalized in Charles at 92 38:19
- አዛዝኤል — 'azazel' → 'Azazel' — proper name, capitalized in Charles at 91 9:6, 54:5 and 69:2
- አዱራም — 'aduram' → 'Aduram' — proper name, capitalized in Charles at 92 37:9
- አድናርኤል — 'adnar'el' → 'Adnar'el' — proper name, capitalized in Charles at 91 82:14
- ኢያሲኤል — 'jahziel' → 'Jahziel' — proper name, capitalized in Charles at 92 44:30
- ኢዮምና — 'imnah' → 'Imnah' — proper name, capitalized in Charles at 92 44:21
- ኤራዕ — 'erae' → 'Erae' — proper name (of the moon), capitalized in Charles at 91 78:2
- እምፋርሞን — 'paran' → 'Paran' — proper name, capitalized in Charles at 92 20:12 ('from Paran'; እም- unglossed)
- እዝራኤል — 'azrial' → 'Azrial' — 92 4:27: Charles treats it as the proper name 'Azrial', proposed gloss is lowercase
- እድና — 'edna' → 'Edna' — 91 85:3: Charles treats it as the proper name 'Edna', proposed gloss is lowercase
- ከልዴዎን — 'chaldees' → 'Chaldees' — 92 11:3: Charles treats it as the proper name 'Chaldees', proposed gloss is lowercase
- ከደለጎሞር — 'chedorlaomer' → 'Chedorlaomer' — 92 13:22: Charles treats it as the proper name 'Chedorlaomer', proposed gloss is lowercase
- ኬጥኤም — 'kittim' → 'Kittim' — 92 24:29: Charles treats it as the proper name 'Kittim', proposed gloss is lowercase
- ወሄኖስ — 'enos' → 'Enos' — 92 19:24: Charles treats it as the proper name 'Enos', proposed gloss is lowercase
- ወህልእምሜሌክ — 'hel'emmelek' → 'Hel'emmelek' — 91 82:13: Charles treats it as the proper name 'Hel'emmelek', proposed gloss is lowercase
- ወለሎጥ — 'lot' → 'Lot' — 92 16:7: Charles treats it as the proper name 'Lot', proposed gloss is the lowercase common noun 'lot'
- ወለመሲሑ — 'anointed' → 'Anointed' — 91 48:10: Charles treats it as the title 'His Anointed', capitalised; proposed gloss is lowercase
- ወለአዳምሂ — 'adam' → 'Adam' — 92 3:25: Charles treats it as the proper name 'Adam', proposed gloss is lowercase
- ወለዱ — 'begotten' → 'they begot' — 91 106:14: the occurrence is the 3pl perfect 'they begot (children)', not the passive participle 'begotten'
- ወለገብርኤል — 'gabriel' → 'Gabriel' — 91 10:9: Charles treats it as the proper name 'Gabriel', proposed gloss is lowercase
- ወላባሂ — 'laban' → 'Laban' — 92 29:7: Charles treats it as the proper name 'Laban', proposed gloss is lowercase
- ወመጽሬም — 'mizraim' → 'Mizraim' — 92 10:30: Charles treats it as the proper name 'Mizraim', proposed gloss is lowercase
- ወሚሱር — 'misur' → 'Misur' — 92 29:10: Charles treats it as the place name 'Misur', proposed gloss is lowercase
- ወሜልኤየል — 'mel'ejal' → 'Mel'ejal' — 91 82:13: Charles treats it as the proper name 'Mel'ejal', proposed gloss is lowercase
- ወራሔልሰ — 'rachel' → 'Rachel' — 92 28:12: Charles treats it as the proper name 'Rachel', proposed gloss is lowercase
- ወራኤ — 'rosh' → 'Rosh' — 92 44:25: Charles treats it as the proper name 'Rosh' in the list of Benjamin's sons, proposed gloss is lowercase
- ወርብቃሰ — 'rebecca' → 'Rebecca' — 92 26:3: Charles treats it as the proper name 'Rebecca', proposed gloss is lowercase
- ወሰናኒም — 'muppim' → 'Muppim' — 92 44:25: Charles treats it as the proper name 'Muppim' in the list of Benjamin's sons, proposed gloss is lowercase
- ወሳራ — 'serah' → 'Serah' — 92 44:21: Charles treats it as the proper name 'Serah', proposed gloss is lowercase
- ወሴምሰ — 'shem' → 'Shem' — 92 7:16: Charles treats Shem as the proper-name subject 'And Shem dwelt'
- ወስምዖንሂ — 'simeon' → 'Simeon' — 92 42:10: Charles treats Simeon as a proper name
- ወስምዖንሃ — 'simeon' → 'Simeon' — 92 28:17: Charles treats Simeon as a proper name in Leah's sons list
- ወሶቦኤም — 'zeboim' → 'Zeboim' — 92 16:5: Charles treats Zeboim as a proper place name
- ወበረቅዓል — 'baraqijal' → 'Baraqijal' — 91 8:3: Charles treats Baraqijal as a proper name
- ወበሰቆራር — 'abominations.8' → 'abominations' — 92 23:14: Charles reads 'abominations' — the '.8' in the proposal is a footnote artifact, not part of the gloss
- ወባኮር — 'becher' → 'Becher' — 92 44:25: Charles treats Becher as a proper name in Benjamin's sons list
- ወቤርያ — 'beriah' → 'Beriah' — 92 44:21: Charles treats Beriah as a proper name in Asher's sons list
- ወቤዎን — 'beo' → 'Beo' — 92 29:10: Charles treats Beo as a proper place name
- ወብንያምሃሰ — 'benjamin' → 'Benjamin' — 92 42:4: Charles treats Benjamin as a proper name
- ወቴርጋል — 'tfirgal' → 'Tfirgal' — 92 13:22: Charles treats Tfirgal as a proper name, king of nations
- ወናሬል — 'narel' → 'Narel' — 91 82:13: Charles treats Narel as a proper name in the leaders list
- ወናኤልታ — 'na'61atama'uk' → 'Na'61atama'uk' — 92 7:17: Charles treats Na'61atama'uk as a proper city name in the three-cities list
- ወንኤማን — 'naaman' → 'Naaman' — 92 44:25: Charles treats Naaman as a proper name in Benjamin's sons list
- ወአሪአክ — 'arioch' → 'Arioch' — Proper name in Charles at 92 13:22 ('Arioch king of Ellasar'); capitalize
- ወአሰአር — 'jezer' → 'Jezer' — Proper name in Charles at 92 44:30 (sons of Naphtali list); capitalize
- ወአስቢል — 'ashbel' → 'Ashbel' — Proper name in Charles at 92 44:25 (sons of Benjamin list); capitalize
- ወአስጠሮስ — 'ashtaroth' → 'Ashtaroth' — Proper name in Charles at 92 29:10; capitalize
- ወአብዮድ — 'ehi' → 'Ehi' — Proper name in Charles at 92 44:25 (sons of Benjamin list); capitalize
- ወአዛዝኤል — 'azazel' → 'Azazel' — Proper name in Charles at 91 8:1; capitalize
- ወአድራኦ — 'edrei' → 'Edrei' — Proper name in Charles at 92 29:10; capitalize
- ወአፊም — 'huppim' → 'Huppim' — Proper name in Charles at 92 44:25 (sons of Benjamin list); capitalize
- ወኢየሱሳኤል — 'ijasusa'61' → 'Ijasusa'61' — Proper name in Charles at 91 82:14 ('Ijasusa'61', a leader of the orders); capitalize
- ወኢይሉሚኤል — 'el&me'el' → 'El&me'el' — Proper name in Charles at 91 82:14 ('El&me'el', a leader of the orders); capitalize
- ወኤው — 'iv.2' → 'Iv.2' — Proper name in Charles at 92 44:30 (sons of Naphtali list, 'Iv.2'); capitalize
- ወኵስ — 'cush' → 'Cush' — Proper name in Charles at 92 10:30 ('Ham his father and Cush and Mizraim his brothers'); capitalize
- ወያፌት — 'japheth' → 'Japheth' — proper name; Charles treats as a name at 92 7:9 and 92 9:7, capitalize
- ወይሱአ — 'ishvah' → 'Ishvah' — proper name; Charles treats as a name at 92 44:21, capitalize
- ወይኡኤል — 'ishvi' → 'Ishvi' — proper name; Charles treats as a name at 92 44:21, capitalize
- ወዳን — 'dan' → 'Dan' — proper name; Charles treats as a name at 92 38:6, capitalize
- ወጋሂኒ — 'guni' → 'Guni' — proper name; Charles treats as a name at 92 44:30, capitalize
- ወጋአም — 'ard' → 'Ard' — proper name; Charles treats as a name at 92 44:25, capitalize
- ወጠናይስ — 'tanais' → 'Tanais' — proper name; Charles treats as a name at 92 13:12, capitalize
- ዕብራይስጥ — 'hebrew' → 'Hebrew' — proper name/language; Charles treats as 'Hebrew' at 92 12:26, 92 12:27 and 92 43:15, capitalize
- ዘሄኖክ — 'enoch' → 'Enoch' — proper name; Charles treats as a name at 91 1:1 and 91 69:29, capitalize
- ዘምብሪ — 'mebri' → 'Mebri' — proper name; Charles treats as a place name at 92 9:2, capitalize
- ዘሰቂሞን — 'shechem' → 'Shechem' — proper name; Charles treats as a place name at 92 34:7, capitalize
- ዘሳብዕ — 'fseventhf' → 'seventh' — OCR garble in proposed gloss; 92 21:1 'of the seventh week'
- ዘዐሡር — 'evening4' → 'evening' — 92 49:1 Charles's word carries an OCR digit: 'evening4' for 'evening'
- ዛራ — 'zara' → 'Zara' — 92 38:17 Charles treats Zara as a proper name ('son of Zara'); capitalize
- ይኴንኑ — 'tjudgef' → 'judge' — OCR garble tjudgef; judge fits 91 46:7 and 92 31:15
- ደናባ — 'danaba.2' → 'Danaba' — proper name, OCR footnote garble .2; 92 38:16 name of his city was Danaba
- ዳንሃ — 'dan' → 'Dan' — proper name; 92 44:27 Dan and Naphtali
- ዴዳን — 'd£dan' → 'Dedan' — OCR garble d£dan; place name at 92 9:2 waters of Dedan
- ጉአድ — 'gera' → 'Gera' — proper name in list at 92 44:25
- ጋድሃ — 'gad' → 'Gad' — proper name; 92 44:19 Gad and Asher
- ግማኔሆሙ — 'pollution.6' → 'pollution' — OCR footnote garble .6 attached; 92 23:21 corruption of their pollution
- ጎሞር — 'gomorrah' → 'Gomorrah' — proper name; 92 13:22 king of Gomorrah
- ጳርቴ — 'parthians' → 'Parthians' — proper name; 91 56:5 upon the Parthians and Medes
- ፈርናክ — 'pharnak' → 'Pharnak' — proper name; 92 9:2 on the side of Pharnak

### Audit pulls (328) — stay unglossed, for Kit's list

- ሀውክ — proposed 'thereupon' — 91 56:5, 60:4, 65:9, 67:5: form is the noun 'commotion' (spirit of commotion; great convulsion), not the adverb 'thereupon'
- ሄሎያሴፍ — proposed 'called' — 91 82:17: form is the leader's name itself (Charles: 'called Hilujasph'); 'called' is the preceding verb, proper name read as a common verb
- ለምንትዝ — proposed 'profit' — 92 24:4: form is the interrogative 'for what' (cf. neighbour ለምንትኪ 'why, for what'); 'profit' is Charles's interpretive addition, not this form
- ለባቱኤላዊያን — proposed 'bethuel' — 92 19:10: form is a plural gentilic in -ዊያን, not the name Bethuel itself; Charles's 'Bethuel' corresponds to the preceding ባቱኤል tokens
- ለአዙራ — proposed 'daughter' — 92 4:8 and 4:11: form is the proper name Azura in both; 'daughter' is the separate token ወለተ/ወለዳ, proper name read as a common word
- ለአጋር — proposed 'egyptian' — 92 17:2 and 17:8: form is the proper name Hagar in both; 'Egyptian' at 17:2 is the following token ግብጻዊት and is absent at 17:8
- ለእልክቱ — proposed 'imprison' — 91 32:3 ('those trees'), 60:9 ('those monsters'), 69:2 ('those angels'), 89:48 ('those sheep'): form is the demonstrative 'those', not the verb 'imprison' (only 67:4 aligns with Charles's 'imprison')
- ለዝሕግ — proposed 'this4aw' — 92 6:14: proposed gloss 'this4aw' is a garbled OCR fragment, not a verifiable gloss for this form
- ለጋዲር — proposed 'gadir.7' — 92 8:26 and 9:12: proposed gloss 'gadir.7' carries a footnote artifact '.7' and is not a clean gloss as proposed
- ለጌጋይ — proposed 'deeds' — 91 53:2: 'deeds' is the earlier token ጌጋየ; this form is the adverb 'lawlessly' in 'all whom they lawlessly oppress'
- ላእኪታ — proposed 'zilpah' — 92 28:20: form is 'her handmaid' (cf. ላእኪተ 'handmaid'); Zilpah is the preceding token ዘለፋሃ, wrong lexeme
- ል — proposed 'jaws' — 91 56:8: the single letter ል cannot mean 'jaws'; Charles's 'jaws' is አፉሃ 'its mouth' preceding it, evidence too thin
- ሐስለ — proposed 'cup' — 92 43:7: form is Benjamin's sack, in which the cup was found (cf. neighbour አሕስሊሆሙ 'their sacks' at 43:1); 'cup' fails there
- ሐቃላዊ — proposed 'field' — 92 19:14: form is the derived adjective 'of the field, rustic' modifying 'man' (ብእሲ ሐቃላዊ), not the noun 'field'
- ሐወጸ — proposed 'monlh' — 92 16:12: proposed 'monlh' is garbled, and the form is the verb 'visited' (the Lord visited Sarah); 'month' is ወርኅ
- መሀርናሁ — proposed 'things' — 92 10:13: form is the verb 'we instructed/taught him' (cf. መሐሮ 'he taught him'); 'all things' is ኵሎ ዘ preceding it, verbal form with nominal gloss
- መሳክው — proposed 'twelve' — 91 72:7: 'twelve' is the preceding ዐሥሩ ወክልኤ 'ten and two'; this form is the noun 'windows/openings' (cf. መስኮተ 'windows'), wrong lexeme
- መስሌከ — proposed 'mayest' — 92 22:15: form is 'with thee' (ምስለ + 2ms suffix); Charles's 'mayest' corresponds to ትኩኖ 'thou mayest be' following it
- መስቴማ — proposed 'mast£ma,f' — 92 10:8, 18:9, 48:2 et al.: proposed gloss 'mast£ma,f' is a garbled OCR fragment, not a verifiable gloss as proposed
- መቅድመ — proposed 'name' — 91 61:7 ('first words'), 92 7:21 ('beginning of uncleanness'), 92 11:2 ('beginnings of kingdoms'), 92 31:13 ('first'): sense is first/beginning/before; 'name' at 91 48:2 is ስሙ preceding it
- መብዝኅቶሙ — proposed 'greater' — 91 89:33: Charles has 'the greatest part of them'; the form is the nominal 'majority/greater part of them', not the bare comparative adjective 'greater'
- መንፈቀ — proposed 'south' — 91 73:7 ('half of one part of light') and 78:8 ('half of a seventh'): sense is half/part, not 'south' (only 57:1 aligns with 'south')
- ማሴቅ — proposed 'my' — 92 14:2: form is the proper name Maseq ('the son of Maseq'); 'my' belongs to አመትየ 'my handmaid', proper name read as a possessive
- ማኡክ — proposed 'south' — 92 7:17: form is part of the place name Na'elatama'uk; Charles's 'south' is the following ገጸ ሰሜኑ 'face of the south'
- ማዳይ — proposed 'land' — 92 10:35 and 10:36: form is the person Madai in both (subject who saw the land; 'their father Madai'); 'land' is ምድረ following it at 10:35, proper name read as a common word
- ሜተቤድዛአብ — proposed 'metab&lza'ab.14' — 92 38:23: proposed gloss 'metab&lza'ab.14' is a garbled OCR fragment with footnote artifact, not a verifiable gloss as proposed
- ምስክ — proposed 'bend' — 92 7:19: in the sons-of-Japheth list the form is the proper name Meshech, not 'bend' (only 92 38:1 is the imperative 'bend')
- ምታ — proposed 'abram' — 92 33:15: form is 'her husband' and the husband there is Jacob, not Abram; at 92 14:22 'Abram' is the preceding ለአብራም and this form again means 'her husband'
- ምንተሂ — proposed 'perform' — Fails 92 44:4, 50:8, 50:9: there it is 'any/anything' (any work, no work whatever), not the verb 'perform'; only 48:11 is verbal
- ምግባኢኪ — proposed 'husband' — 92 3:24: form is 'your return' (root gb'); 'husband' in the verse is ምትኪ, not this form
- ምጽላል — proposed 'booths' — Fails 92 48:2: Charles has singular 'the lodgingplace', not plural 'booths' (booths fits only 16:30)
- ሥልሰ — proposed 'me' — 91 65:2: form is 'three times/thrice' after the repeated 'hear me' (ስምዐኒ); 'me' is the -ኒ suffix on ስምዐኒ, not this form
- ራአቦት — proposed 'stead' — 92 38:21: form is part of the place name Ra'aboth ('Saul of Ra'aboth'); 'stead' is ህየንቴሁ earlier in the verse
- ርኋት — proposed 'window-openings' — Fails 91 75:7 and 76:1: there it is 'open' (windows/portals open), not 'window-openings'; that sense fits only 72:7
- ሮቤል — proposed 'forth' — All 11 occurrences are the proper name Reuben (e.g. 92 28:11, 33:2, 44:12); 'forth' at 38:7 is ወወፅኡ 'went forth', not this form
- ሰሰሉ — proposed 'till' — 91 89:7: 'till' is እስከ preceding; this form is the verb 'were removed' (those torrents were removed)
- ሰዳይ — proposed 'approve' — Fails both 92 15:3 and 27:11: form is the divine name (God) Almighty/Shaddai; 'approve' at 15:3 is a different word (አሥምር)
- ስራሐ — proposed 'every' — 91 103:9: 'every' is ኲሎ preceding; this form is the noun 'trouble' (experienced every trouble)
- ስራሕነ — proposed 'toiled' — Nominal 'our toil', not the verb 'toiled': 91 63:7 has no 'toiled' (day of our toil) and 103:9 is 'days of our toil' with ጻማ
- ቀረብኩ — proposed 'range' — Fails both: form is 1s verb 'I approached/proceeded' (91 29:1, 30:3); 'range' at 29:1 is ደብር 'mountain', not this form
- ቀዲመ — proposed 'me' — Fails 92 24:4 and 24:6: form is 'first-' in ቀዲመ ተወልዶ 'birthright' (first birth); 'me' is expressed by other words (e.g. ለምንት/ሊተ), not this form
- ቀፍራቴፋ — proposed 'living' — 92 34:15: form is a place name (she was living in Qafratefa); 'living' is ሀለወት ትነብር preceding, not this form
- ቃይ — proposed 'name' — 92 4:13: 'name' is ስሞ preceding; this form is the first part of the proper name Kenan (ቃይናን), not 'name'
- ቅዳሴ — proposed 'sanctification' — Fails 92 22:13: there it is the adjective 'sacred' (the sacred head of thy seed), not the noun 'sanctification' (that sense fits only 2:2)
- ቅድመተ — proposed 'my' — 92 37:3: form is 'first- of' in 'first of my birth' = birthright; 'my' is the -የ suffix on ልደትየ, not this form
- ቅድሜክሙ — proposed 'lordship' — Form means 'before you (pl.)' at all three: 91 14:6 fall before you, 96:1 sinners perish before you, 92 43:18 sent before you; 'lordship' at 96:1 is ሥልጣን, a different word
- በልጓም — proposed 'draws' — Fails both: form is the noun phrase 'with a bridle/rein' (91 60:15 held in with a bridle; 60:16 with a rein), not the verb 'draws' (60:16 'draws' is ያገብኣ)
- በሠርቁ — proposed 'sernnh' — 92 5:23: proposed 'sernnh' is an OCR garble, not a gloss; the form denotes the new moon (on the new moon of the second month)
- በረቡዑ — proposed 'issachar' — 92 28:22: form is 'on the fourth' (of the fifth month); 'Issachar' is ይሳኮር preceding, not this form
- በኊልቊ — proposed 'definite' — Fails both: form is '(by) number' — 91 89:60 'duly numbered', 89:68 'a definite number' where the head word is number, not the adjective 'definite'
- በኵለሄ — proposed 'goest' — Fails both: form is 'in all/everywhere' (92 27:24 whithersoever, 32:18 everywhere); 'goest' at 27:24 is ሖርከ, not this form
- በጻሕኩ — proposed 'went' — 91 17:6: form is 'I came/arrived' (reached the great darkness); 'went' in the verse is ሖርኩ following, not this form
- ባይ — proposed 'wickedness' — 91 93:4: form is the tail of ዐባይ 'great'; 'wickedness' in the verse is እኪት following, not this form
- ቤርሳቦ — proposed 'wilderness' — 92 17:9: form is the place name Beersheba; 'wilderness' is ገዳመ preceding (wilderness of Beersheba), not this form
- ቦሲር — proposed 'stead' — 92 38:17: form is the place name Boser ('of Boser'); 'stead' is ህየንቴሁ preceding, not this form
- ተሐጕለ — proposed 'died' — 92 34:15, 92 34:20: Charles renders this form 'perished' (Joseph had perished); 'died' in 34:15 is ሞተት, a different form
- ተሐፅፅ — proposed 'accomplished' — 91 72:18, 91 72:32: Charles renders the form 'decreases' (day/night decreases by parts), not 'accomplished', which fits only 91 72:16
- ተመጠወ — proposed 'received' — 91 60:8: Charles renders the form 'was taken up' (my grandfather was taken up), not 'received'; 'received' fits only 91 100:12
- ተማሠጡ — proposed 'herds' — 92 34:5: 'herds' is already carried by መራዕዮሙሂ immediately before this form; the form's own sense cannot be verified from the verse
- ተርኅው — proposed 'how' — 91 90:26: 'how' is ከመ; this form is Charles's 'was opened' (a like abyss was opened)
- ተርእየ — proposed 'shown' — 91 38:4 and 91 69:29: Charles renders the form intransitively, 'has caused His light to appear' / 'that Son of Man has appeared', not passive 'shown', which fits only 91 59:3, 90:41, 93:13
- ተብሲለ — proposed 'sod' — 92 24:6 and 92 26:12: the form is a noun, the pottage/meat given and eaten, not the verb 'sod'; at 92 24:3 the verb is አብሰለ and this form is the cooked lentil dish
- ተገመንኩ — proposed 'clean' — 92 33:7: the form is Charles's 'I have been defiled' (1s); 'clean' in the verse is ንጽሕተ, in 'I am not clean'
- ተገብረት — proposed 'judgement' — 91 68:2: the form is a verb, Charles's 'which has been executed'; 'judgement' is the following noun ኲነኔ — nominal gloss for a verbal form
- ተፈቅደ — proposed 's' — 91 47:4: proposed 's' is a stray fragment, not a gloss; in the verse the form is Charles's 'been required' (the blood of the righteous been required)
- ቲ — proposed 'black' — 91 85:3: 'black' later in the verse is ጸሊመ (one of them black); this form sits in 'along with this (latter)' before the two bulls are described
- ታዐርፍ — proposed 'punishment' — 91 60:25 (both occurrences): the form is the verb 'shall rest' (punishment shall rest upon them); 'punishment' is the preceding noun መቅሠፍቱ — nominal gloss for a verbal form
- ትላሕዎ — proposed 'perished' — 92 34:15: the form is Charles's 'mourning him' (she died mourning him); 'perished' in the verse is ተሐጕለ, and 'died' is ሞተት
- ትሤሮ — proposed 'day' — 92 15:14: the form is the verb 'will be cut off' (that soul will be cut off); 'day' is ዕለተ in 'on the eighth day' — nominal gloss for a verbal form
- ትራፍ — proposed 'remain' — 91 83:8: the form is the noun 'a remnant' (that a remnant may remain on the earth); proposed 'remain' is the preceding verb ይትርፍ — verbal gloss for a nominal form
- ትቤሎ — proposed 'sought' — 92 33:7 and 92 35:7: the form is 'she said to him' (cf. ይቤሎ 'he said to him'); 'sought' at 33:7 is ወኀሠሣ, and at 35:7 Charles has 'his mother had said unto him'
- ትትከበት — proposed 'pass' — 91 71:1: Charles renders the form 'was translated' (my spirit was translated and ascended); 'pass' does not fit the occurrence
- ትትፋቀሩ — proposed 'mother' — 92 35:20: the form is Charles's 'will love each other' (thou and Jacob will love each other, reciprocal of ተፋቅሮ); 'mother' belongs to እመ አቡከ, 'thy father's mother', elsewhere in the verse
- ትኩን — proposed 'manifested' — 92 21:25, 92 22:9, 92 25:22 and 91 90:31: the form is subjunctive 'be / may be / took place' (that thou mayest be a blessing; that they may be; before the judgement took place), not 'manifested', which fits only 92 32:28
- ትኩኖ — proposed 'nation' — 92 22:15: the form is the verb 'be' with suffix (that thou mayest be to Him); 'nation' is the following noun ሕዝበ — nominal gloss for a verbal form
- ትዕማር — proposed 'more' — 92 41:1 and 92 41:19: the form is the proper name Tamar in both verses ('a wife named Tamar'; 'Tamar is more righteous than I'); 'more' is the comparative construction, not this form
- ትጥብሖ — proposed 'shouldst' — 92 49:1: the form carries the lexical verb, Charles's 'thou shouldst kill it' (slaughter the passover); proposed 'shouldst' keeps only the auxiliary and drops the verb's sense
- ኀቤሆን — proposed 'defile' — 91 7:1: the form is 'unto them' (ኀቤ + f.pl. suffix; they began to go in unto them); 'defile' is the following ወተደመሩ, 'defile themselves with them'
- ኀቤነ — proposed 'see' — 92 27:16 and 92 41:14: the form is 'to us / with us' (return in peace to us; no harlot here with us); 'see' at 27:16 is the following ንሬእዮ
- ኀጢአተክሙ — proposed 'all' — 91 104:7 and 91 104:8: the form is 'your sins' in both verses; 'all' is the separate ኲሉ (write down all your sins; see all your sins)
- ኀፍረቶሙ — proposed 'privy' — 92 3:31: Charles renders the form 'their shame' (cover their shame); 'privy' fits only as part of 'privy members' at 91 88:3 and 91 90:21
- ነጺሐ — proposed 'save' — 92 21:19: the form is Charles's 'be cleansed' (the earth cannot be cleansed from the blood of man); 'save' in the verse is the preposition ዘእንበለ, 'except'
- ኑኅ — proposed 'fugitive' — 91 26:4: the form there is Charles's 'of small elevation' (another mountain lower, of small elevation), not 'fugitive', which fits only 92 4:4 (Cain)
- ናህስ — proposed 'removed' — 91 89:7: the form sits in the phrase እምዝኩ ናህስ ልዑል, 'from that high roof'; 'removed' is not this form — its sense cannot be verified as 'removed' from the verse
- ንግበር — proposed 'let' — 'let' is only the cohortative auxiliary; at 91 97:9 and 92 3:4 the form is the 1pl verb 'let us do/make'
- ኖላውያን — proposed 'destroyed' — form is plural of ኖላዊ 'shepherds': 'shepherds' at 91 89:65, 89:76, 90:1, 90:13; 'destroyed' at 89:70 belongs to the preceding passive form
- አሕማሮሙ — proposed 'sore' — at 91 101:4 'sore' modifies 'trouble' (ወይትመነደብ); the form is the plural noun with -ሙ 'their …' (their ships), not the adjective
- አሜሁ — proposed 'till' — at 92 16:8 'till' is እስከ preceding; the form is አሜ+ሁ 'his time/then', not 'till'
- አምጣናት — proposed 'reveal' — nominal form 'measures': subject noun at 91 61:4 ('those are the measures') and 61:5 ('these measures shall reveal'); verbal gloss 'reveal' fails 61:4
- አርስጢቂፋ — proposed 'art&qtfa' — at 91 69:2 the Charles token is OCR-garbled ('Art&qtfa'); the angel's name spelling cannot be verified from the verse shown
- አርባዓ — proposed 'forty-four' — at 92 44:22 the token is 'forty', followed by ወአርባዕቱ 'and four'; 'forty-four' is the value of the pair, not of this form alone
- አንቀጸ — proposed 'front' — form is 'gate(s) of': 'gates of heaven' at 91 9:2 and 9:10, 'gate of heaven' at 92 27:25; 'front' fits only 92 31:6
- አንቅዕት — proposed 'fountains' — 'fountains' fits 91 54:7 only; at 91 60:12 Charles has 'the portals of the winds are reckoned', where the form is the portals/openings, not fountains
- አንብር — proposed 'incline' — 'incline' fits only 92 1:5; at 92 21:13 Charles 'lay (upon the altar)' and 92 22:24 'put (my name)' — the form is put/lay
- አዕጽምቲሆሙኒ — proposed 'too' — at 91 90:4 the form is 'their bones' + enclitic -ኒ 'too'; glossing only 'too' drops the main lexeme 'bones'
- አዳተኔሴስ — proposed 'west' — at 92 7:17 the form is the city name Adataneses in Charles; 'west' is the direction phrase that follows it, a proper name read as a common word
- ኢተኀልፈከ — proposed 'departs' — ኢ- negation ignored: at 91 84:3 the form is 'does not depart from you (m.)', not 'departs'
- ኢተዓርጉ — proposed 'ascend' — ኢ- negation ignored: at 91 14:5 'you shall not ascend', not 'ascend'
- ኢታምልክዎሙ — proposed 'worship' — ኢ- negation ignored: at 92 12:3 and 12:5 Charles 'Worship them not', not 'worship'
- ኢትብክዩ — proposed 'weep' — ኢ- negation ignored: at 92 43:16 Charles 'Weep not over me' (2pl), not 'weep'
- ኢትብክዪ — proposed 'weep' — ኢ- negation ignored: at 92 27:17 Charles 'Weep not' (2fs), not 'weep'
- ኢትነጽሕ — proposed 'clean' — ኢ- negation ignored: at 92 7:33 'the earth will not be clean/cleansed', not 'clean'
- ኢትፀራእ — proposed 'vain' — ኢ- negation ignored: at 91 47:2 the prayer 'may not be in vain'; gloss 'vain' drops the negation the form carries
- ኢትፈኑ — proposed 'lay' — ኢ- negation ignored: at 92 18:11 Charles 'Lay not thy hand', not 'lay'
- ኢንሙት — proposed 'die' — ኢ- negation ignored: at 92 42:15 'that we die not' (1pl), not 'die'
- ኢክህልኩ — proposed 'able' — ኢ- negation ignored: at 91 60:4 'I had not been able' and 91 90:41 'I could no longer (endure)'; gloss 'able' asserts the opposite
- ኢየአብስ — proposed 'sinning' — ኢ- negation ignored: at 92 25:7 the form is negated 1sg 'that I sin not / against sinning', not the bare gerund 'sinning'
- ኢያስለጠ — proposed 'appoint' — ኢ- negation ignored: at 92 15:32 'He did not appoint any angel or spirit', not 'appoint'
- ኢያስተዋድዮሙ — proposed 'accuse' — ኢ- negation ignored: at 92 48:15 and 48:18 'that he might not accuse them', not 'accuse'
- ኢይረዱ — proposed 'descending' — ኢ- negation ignored: at 91 100:11 the rains are withheld 'from descending / so that they do not descend' on you, not bare 'descending'
- ኢይትኀበር — proposed 'united' — ኢ- negation ignored: at 91 60:19 'the spirit of the mist is not united with them', not 'united'
- ኢይትኈለቁ — proposed 'counted' — ኢ- negation ignored: at 91 71:8 angels 'who could not be counted', not 'counted'
- ኢይትወለድ — proposed 'produced' — ኢ- negation ignored: at 91 65:8 lead and tin 'are not produced from the earth', not 'produced'
- ኢይከውነከ — proposed 'shalt' — at 91 13:1 and 13:2 the form is negated 'there shall not be to you (m.)' (no peace / no toleration); bare auxiliary 'shalt' drops the negation and the verb sense
- ኢይወልጡ — proposed 'change' — ኢ- negation ignored: at 92 6:4 day and night 'should not change their order', not 'change'
- ኢይግሥሥዎሙ — proposed 'touch' — ኢ- negation ignored: at 91 89:17 and 89:18 'not to touch the sheep', not 'touch'
- ኢይግበሩ — proposed 'commit' — ኢ- negation ignored and wrong lexeme: at 92 2:26 'not do any work' and 92 6:38 'will not make the year…', not 'commit'; 'commit (sin)' fits only 92 30:21
- እሄሉ — proposed 'keep' — at 92 27:24 'keep' is the next token ወአዐቅበከ 'and I will keep you'; this form is 'I will be (with you)'
- እልክቱ — proposed 'where' — demonstrative 'those', not 'where': 'those angels' 91 66:2, 'those waters' 67:8, 'those twelve sheep' 89:13, 'those wild beasts' 89:55; 'where' at 67:7 is Charles's clause word, not this form
- እሎንቱ — proposed 'rise' — demonstrative 'these/those', not 'rise': 'these spirits' 91 15:12 (rise is ይትነሥኡ), 'those valleys' 30:3, 'What are these?' 43:3, 'these cords' 61:2
- እሙራን — proposed 'seasons' — at 91 75:4 the form is 'appointed (for them)' ('seasons' is በአዝማን preceding); at 91 94:2 Charles 'to certain men of a generation', no 'seasons' at all
- እሙንቱሂ — proposed 'where' — form is እሙንቱ+ሂ 'they too/also': at 91 102:8 'they too have died'; at 91 108:15 'where' is በኀበ following, not this form
- እማንቱ — proposed 'forefathers' — demonstrative 'those/these', not 'forefathers': 'after those days' 91 52:1, 'upon those mountains' 52:6, 'these (books) written' 92 12:27; 'forefathers' at 92 23:9 rests on ቀደምት, not this form
- እምስካባቲሆሙ — proposed 'seats' — 'seats' fits only 91 46:4; Charles has 'from their beds' at 91 46:6 and 'as lions from their lairs' at 91 56:5, where 'seats' does not fit
- እምእሉ — proposed 'profit' — at 92 12:2 the form is እም+እሉ 'from those (idols)'; 'profit' belongs to ተድላ earlier in the verse
- እምድኅረዝ — proposed 'came' — form is እምድኅረ+ዝ 'after this': sentence-initial 'after that/this' at 91 40:1, 57:1, 70:1, 71:1; 'came (to pass)' is ወኮነ, not this form
- እምጸምር — proposed 'white' — at 91 106:10 ጸምር is 'wool' ('whiter than white wool'); 'white' is the following token ጸዐዳ
- እቤራዊት — proposed 'eaten' — at 91 32:6 the form is the feminine adjective 'aged' ('thy aged mother'); 'have eaten' is በልዑ earlier in the verse
- እትርስዑ — proposed 'sins' — at 91 104:8 'your sins' is the preceding token ኀጢአተክሙ; this final form is not separately rendered by Charles, so 'sins' cannot be verified for it
- እትሰምዕዎሙ — proposed 'good' — at 91 98:9 'good' is ሠናይ following; this form belongs to the preceding clause ('transgress against the wise' in Charles), not to 'good hap'
- እንቲአከሰ — proposed 'o' — 92 26:32: form stands before አባ 'father'; Charles's 'O' is the vocative to 'father', the long suffixed form is not verifiable as 'o'
- እወዲ — proposed 'pledge' — 91 67:2: form is the verb 'I will place/set' with እዴየ 'my hand' following; 91 55:2 likewise verbal, 'pledge' is a later noun in the verse
- እድናሃ — proposed 'wife' — 92 4:27: target is the name Edna (with suffix); 'wife' is the following token ብእሲቶ
- ከማነ — proposed 'die' — 91 106:5 and 92 2:28: form means 'like us / like unto us'; 91 102:7 likewise 'as we', the dying is ሞቱ — 'die' landed on the neighbouring token
- ከፈሉ — proposed 'sons' — 92 9:14: target is the verb 'divided'; 'sons' is the following ውሉደ ኖኅ 'sons of Noah'
- ኬሴድ — proposed 'k6s6d' — 92 8:6, 92 11:1, 92 11:3: Charles's renderings of the name are garbled differently at every occurrence (KfiS&j / K£s£d / K6s6d), so the proposed spelling 'k6s6d' cannot be verified from the verses shown
- ክህሉ — proposed 'effort' — 92 11:13: target is the verb 'they could' (save); 'effort' corresponds to the earlier phrase በኃይል ዐቢይ 'with great strength'
- ክበቦሙ — proposed 'luminaries' — 91 78:3: target is 'their circumference' (ከመ ክበበ ሰማይ 'like the circumference of heaven'); 'luminaries' is the preceding ብርሃናት
- ክቦ — proposed 'forth' — 92 28:28: 'brought forth' is ይወልድ at the head of the verse; the target sits among the marking/colour terms (speckled, black), so 'forth' cannot be verified for it
- ክነፍየ — proposed 'my' — 92 33:7: target is the noun 'my skirt' (ከሠተ ክነፍየ 'he uncovered my skirt'), not the bare possessive 'my'
- ኮናኒ — proposed 'me' — 92 22:7: target is a verb form 'have been (unto) me' with መዋዕልየ 'my days' as subject; the bare gloss 'me' drops the verb
- ኲልያቲሁ — proposed 'troubled' — 91 68:3: target is the noun 'his reins', subject of the preceding verb 'troubled'; 'troubled' landed on that neighbouring verb
- ወለአክት — proposed 'rebecca' — 92 35:18: target is the verb 'sent'; 'Rebecca' is the following token ርብቃ
- ወለወ — proposed 'jubilee' — 92 3:15: 'jubilee' is the preceding token ኢዮቤልዉ; the target before አዳም 'Adam' cannot be verified as that noun
- ወለዘይነግሥ — proposed 'king' — 91 63:4: form is a relative verbal form, ለዘይነግሥ 'to him who reigns / is king'; the nominal gloss 'king' does not match the verbal form
- ወለዶሙ — proposed 'bethuel' — 92 19:10: the name Bethuel is ባቱኤል on both sides of the target; ወለዶሙ is a suffixed common form, not the name
- ወሐመት — proposed 'land' — 92 45:8: target is the verb 'suffered' agreeing with its subject; 'land' is the following token ምድረ ግብጽ 'land of Egypt'
- ወሐቀፈ — proposed 'goshen' — 92 45:2: 'Goshen' is the preceding token ጌሤም; the target is the verb before ክሳደ 'neck', i.e. he fell (on his father's neck)
- ወመራዕዮሙሂ — proposed 'plundered' — 92 34:5: target is the noun 'their herds'; the plundering verb is the following token ተማሠጡ
- ወመሰውዎሙ — proposed 'strange' — 92 31:2: target is the verb 'they gave up (them)'; 'strange' is the following ነኪር modifying ለአማልክተ 'gods'
- ወመባርቅት — proposed 'all' — 91 14:8 and 91 14:11: form is 'lightnings'; 91 17:3 'all' is the following token ኲሉ, the target there is again 'lightnings'
- ወማእከሌከ — proposed 'generations' — 92 1:5, 92 15:4, 92 15:9: form is 'and between thee' (ማእከሌየ ወማእከሌከ 'between Me and thee') at every occurrence; 'generations' is a different word later in 92 1:5 and 92 15:9 and absent at 92 15:4
- ወማእከሌክሙ — proposed 'me' — 92 15:11: target suffix is ክሙ 'you (pl.)' — 'between Me and you'; 'me' is the preceding token ማእከሌየ
- ወምስሌሆን — proposed 'commit' — 91 106:14: target is the prepositional phrase 'and with them (f.)'; 'commit' is the following verb ይገብሩ with ኀጢአተ 'sin'
- ወምናኔ — proposed 'pollution' — 92 21:21: in Charles's order uncleanness (ርኵስ) is followed by 'abomination' then 'pollution'; the target is the first of the two following tokens, i.e. 'abomination', and 'pollution' falls on the next token ወግማኔ
- ወረስዖ — proposed 'chief' — 92 39:18: target is the verb 'he forgot' (cf. ረስዐ 'he forgot' later in the same verse); 'chief' is the following ሊቀ መዘርት 'chief butler'
- ወረቡዐ — proposed 'days' — 92 6:32 and 92 6:38: target is the numeral 'and four' in 'three hundred and sixty-four'; 'days' is the following token መዋዕለ in 92 6:32
- ወርሳኮር — proposed 'north' — 92 38:7: target is the name Issachar, standing between ሮቤል 'Reuben' and ወዛብሎን 'and Zebulon' in the list; 'north' is the later phrase ገጸ ሰሜኑ 'north side'
- ወሰሐቀት — proposed 'sarah' — 92 16:2: target is the verb 'laughed'; 'Sarah' is the following token ሳራ
- ወሰማኒተ — proposed 'forty-nine' — 92 32:4: target is 'and eight' in the twenty-eight rams (forty-nine is አርብዓ ወተስዐተ, following); 92 40:12: likewise 'and eight' in eighteen hundred
- ወስሳ — proposed 'sixty-four' — 92 6:32 and 92 6:38: form is the 'sixty' component of 364 (300+60+4), not sixty-four; 92 31:27 likewise sixty in 165; 92 3:11 in sixty-six
- ወቀዲሙሰ — proposed 'used' — 92 27:26: Charles renders the clause 'the name of the place was Luz at the first' — no 'used'; form there is the former/at-first element, 'used' fits only 92 29:9
- ወቅንአተ — proposed 'frankincense' — 92 3:27 and 92 16:24: frankincense is the first item of the spice list, corresponding to the preceding ስሒነ/ስኂን token; alignment landed on the neighbouring token
- ወቅድመ — proposed 'prince' — 91 21:8: Charles has no 'prince' in the verse; 'prince' fits only 92 18:9 (መኰንነ), not this occurrence
- ወበእማንቱ — proposed 'lix' — Every occurrence (e.g. 91 10:18, 91 11:1, 91 47:3) is Charles's 'in those days' with following መዋዕል 'days'; 'lix' is only the chapter numeral LIX printed at 91 59:1
- ወበዛቲ — proposed 'day' — 92 44:6: form modifies ምድር 'land' — Charles 'in this land wilt thou be buried', not 'day'; it is the demonstrative 'this', cf. 92 14:20
- ወተሐጐልነ — proposed 'see' — 91 103:9 Charles 'been consumed' and 91 103:10 'we have been destroyed' — form is the destroyed/consumed verb; 'see' in 103:10 is the later ንርአይ token
- ወተረፈ — proposed 'hebron' — 92 46:10: form is the verb 'remained' before አብራም (Amram) — Charles 'Amram thy father remained with them'; Hebron is the preceding ደብረ ኬብሮን phrase
- ወተሰልጡ — proposed 'heavily' — 91 103:11: 'heavily' renders the earlier አክበዱ 'they made heavy'; the target form is the closing verb of the yoke clause (they exercised dominion), not the adverb
- ወተሴሰይዎ — proposed 'people' — 92 42:14: form is the verb 'fed themselves'; 'people' is the following ሰብአ token — alignment landed on the neighbouring token
- ወተስዓተ — proposed 'nineteen' — 92 10:9: Charles 'let nine parts descend' — form is 'nine' there, not nineteen; nineteen fits only 92 10:16
- ወተኀርየ — proposed 'seed' — 92 30:18: form is the verb 'was chosen'; 'seed' is the following ዘርአ token — alignment landed on the neighbouring token
- ወተውላጠ — proposed 'tinctures' — 91 67:2: Charles 'a change shall set in' — form there is 'change', not tinctures; tinctures fits only 91 8:1
- ወተዐጽወ — proposed 'canaan' — 92 46:7: form is the verb 'were closed' before አናቅጸ ግብጽ 'gates of Egypt'; Canaan is the earlier ምድረ ከናአን phrase
- ወተፅዕርነ — proposed 'hoped' — 91 103:10: 'hoped' belongs to the following negated ወኢተሰፈውነ 'did not hope'; this form is in the tortured/destroyed pair of the clause
- ወታንጌጊ — proposed 'departed' — 92 17:9: 'departed' is the preceding ወሖረት; this form, followed by 'in the wilderness of Beersheba', is Charles's 'wandered'
- ወትነጽሕ — proposed 'one' — 91 10:22 Charles 'the earth shall be cleansed' and 92 50:5 'the land will be clean' — form is the cleansed/clean verb; 'one' in 50:5 belongs to 'any evil one', a different phrase
- ወትኑኅ — proposed 'shorter' — 91 72:15: form governs ሌሊት 'night' — Charles 'the night longer'; 'shorter' belongs to the preceding day clause
- ወትጔጒዕ — proposed 'tremble' — 91 102:2: 'tremble' is the preceding ወትርዕድ token (glossed 'it trembles'); this form is the third verb, Charles's 'be alarmed'
- ወትጸንሑ — proposed 'good' — 91 108:2: form is Charles's 'shall wait / wait ye' ('Ye who have done good shall wait for those days'); 'good' belongs to the preceding clause
- ወናእክ — proposed 'tin' — 91 102:5: no metal in the verse — soul descending into Sheol in grief/sorrow; 'tin' fits only 91 65:8 and 91 67:4
- ወአልዐልኩ — proposed 'extolled' — 91 89:2: Charles 'I raised mine eyes towards heaven' — form there is 'raised' (of the eyes), not extolled; extolled fits only 91 71:11
- ወአሕጐሎሙ — proposed 'ii' — 92 29:11: form is the verb in Charles's 'the Lord destroyed them'; 'ii' is a page/chapter artifact in Charles's text, not a gloss
- ወአምከረቶ — proposed 'sarai' — 92 14:22: form is the verb 'advised' (Sarai advised Abram); 'Sarai' is the following ሰራይ token — alignment landed on the neighbouring token
- ወአሥምር — proposed 'thyself' — 92 15:3: form is the verb rendered by Charles 'approve thyself before Me' — a verbal form glossed with the pronoun 'thyself' alone
- ወአኀዝ — proposed 'began' — 92 26:2: form is 'catch' (Isaac: 'hunt and catch me venison'), not 'began'; 'began' fits only 92 11:17
- ወአኅጒሎሙ — proposed 'destroy' — 91 10:14: Charles gives no 'destroy' for this token (the 'destroyed' there is ይትኀጐሉ 'they perish'); gloss unverifiable at that occurrence
- ወአውሣእኩ — proposed 'enoch' — 91 1:3: form is the verb 'I took up (my parable)', and at 91 106:13 'I answered'; 'Enoch' is the separate token ሄኖክ at 106:13, absent at 1:3
- ወአዐቅበከ — proposed 'whithersoever' — 92 27:24: form is 'I shall keep thee'; 'whithersoever' is the following phrase በኵለሄ ወእደ ሖርከ 'wherever you go'
- ወአዕረጎ — proposed 'brought' — 92 18:12: form is 'offered (up)' (Abraham offered the ram as a burnt-offering), not 'brought'; 'brought' fits only 91 89:52
- ወአዝንቱ — proposed 'jn' — 92 16:10: proposed 'jn' is a garbled OCR fragment of Charles's 'And in this month', not a verifiable gloss for this form
- ወአዝእብትሰ — proposed 'behold' — 91 89:22: form is ወ+አዝእብት 'and the wolves' (cf. አዝእብት [wolves] at 91 89:55); Charles's 'to behold' belongs to ራእዩ 'their appearance', not this token
- ወኢለመኑሂ — proposed 'anyone' — ኢ- negation ignored: at 92 23:23 'nor any one' and 92 33:6 'did not tell it to anyone'; gloss 'anyone' drops the negation the form carries
- ወኢመነሂ — proposed 'any' — ኢ- negation ignored: at 92 15:32 'He did not appoint any angel or spirit'; the form is 'and no (angel)', not bare 'any'
- ወኢታምስሉ — proposed 'think' — ኢ- negation ignored: at 91 98:7 Charles 'do not think in your spirit', not 'think'
- ወኢታዕርቃ — proposed 'make' — ኢ- negation ignored: at 91 84:5 the form stands in the negated plea 'not to destroy all the flesh of man and make the earth without inhabitant'; bare 'make' drops the negation
- ወኢትሰውር — proposed 'hide' — ኢ- negation ignored: at 91 84:6 Charles 'hide not Thy face', not 'hide'
- ወኢትሰፈዉ — proposed 'hope' — ኢ- negation ignored: at 91 98:10 Charles 'do not hope to live, ye sinners', not 'hope'
- ወኢትተክዙ — proposed 'grieved' — ኢ- negation ignored: at 92 43:18 Charles 'do not be grieved for your possessions' (2pl), not 'grieved'
- ወኢትትመየጥ — proposed 'place' — 91 84:3: form is the negated verb 'departs not' (wisdom departs not from the place of Thy throne); 'place' is the noun መንበርታ/ምንባሪከ, verbal form with nominal gloss
- ወኢትኅበሩ — proposed 'sons' — 91 91:4: form is the negated verb 'associate not (with those of a double heart)'; 'sons' is ደቂቅየ 'my sons' later in the verse
- ወኢናማስን — proposed 'make' — ኢ- negation ignored and wrong lexeme: at 92 37:4 Charles 'and not make our ways corrupt' — the form is 'we shall not corrupt (our ways)', not bare 'make'
- ወኢየኀድጎሙ — proposed 'forsake' — 91 40:7: form is 'forbidding them to come / not letting them come' before the Lord of Spirits, not 'forsake'; and at 92 1:18 the ኢ- negation is ignored ('I shall not forsake them')
- ወኢያውዕይዋ — proposed 'righteous' — 92 41:19: form is the negated verb 'let them not burn her' (አውዕየ 'burn'); 'righteous' is ጸድቀት earlier in the verse ('Tamar is more righteous than I')
- ወኢያውፅኡ — proposed 'bring' — ኢ- negation ignored: at 92 2:30 Charles 'they shall not bring in nor take out from house to house', not 'bring'
- ወኢያግመሮሙ — proposed 'held' — ኢ- negation ignored: at 91 90:34 Charles 'all the sheep were invited into that house, but it held them not', not 'held'
- ወኢይሠረው — proposed 'rooted' — ኢ- negation ignored: at 92 15:28 Charles 'they will not be rooted out of the land', not 'rooted'
- ወኢይሰርቁ — proposed 'steal' — ኢ- negation ignored: at 92 43:4 the servants protest that they should not 'do this thing and steal from the house of thy lord'; bare 'steal' drops the negation
- ወኢይስድዶ — proposed 'pursue' — ኢ- negation ignored: at 92 35:9 Esau is to swear he 'will not injure Jacob nor pursue him with enmity'; bare 'pursue' drops the negation
- ወኢይበቊል — proposed 'grow' — ኢ- negation ignored: at 91 80:3 Charles 'the fruits of the earth shall not grow in their time', not 'grow'
- ወኢይትሀወክ — proposed 'reins' — 91 68:3 and 93:11: form is the negated verb 'is not troubled / without being troubled'; 'reins' is the separate token ኲልያቲሁ at 68:3, absent at 93:11
- ወኢይትኌለቊ — proposed 'inexhaustible' — 91 52:8 and 65:10: there the form is the negated verb (tin 'shall not be esteemed'; judgement 'shall not be withheld by Me'), not the adjective 'inexhaustible' of 91 48:1
- ወኢይትናከሮሙ — proposed 'fail' — ኢ- negation ignored: at 92 1:18 Charles 'I shall not forsake them nor fail them', not 'fail'
- ወኢይትገደፍ — proposed 'perish' — ኢ- negation ignored: at 92 27:17 Charles 'he is faithful and will not perish', not 'perish'
- ወኢይኅድጎ — proposed 'forsake' — ኢ- negation ignored: at 92 13:9 Charles 'that He should be with him and not forsake him', not 'forsake'
- ወኢይደምስሳ — proposed 'destroy' — ኢ- negation ignored: at 91 83:8 Charles 'that He may not destroy the whole earth', not 'destroy'
- ወኢይግበር — proposed 'lad' — 92 18:9: form is the negated verb 'nor do (anything to him)'; 'lad' is ሕፃን earlier in the verse
- ወእልኩ — proposed 'all' — Form is the demonstrative 'those', not 'all': 91 89:2 'those torrents', 91 89:15 'but those sheep', 91 90:32 'and those sheep were all white'
- ወእልክቱ — proposed 'two' — 91 77:6: form is the demonstrative 'these'; 'two' is the numeral ፪ carried in the following token ፪ይመጽኡ 'two come'
- ወእሙ — proposed 'rebecca' — 92 33:21: form is 'and his mother'; 'Rebecca' is the following token ርብቃ
- ወእሙንቱሂ — proposed 'besought' — 92 19:6: form is the pronoun 'and they (also)'; 'besought' is the following verb ያስተበቍዕዎ
- ወእማንቱሰ — proposed 'became' — 91 7:2: form is the pronoun 'and they (f.)'; 'became (pregnant)' is the following verb ፀንሳ
- ወእምኔሆን — proposed 'some' — 91 106:14: the ወ- form here is 'and from/by them' before ወለዱ 'they begot children'; 'some of them' in Charles belongs to the earlier unprefixed እምኔሆን after 'married'
- ወእከውኖሙ — proposed 'ever' — 92 1:17, 1:24 and 15:10: form is the verb 'and I shall be (their God / their Father)'; 'ever' at 15:10 is ለዓለም 'for ever' preceding it
- ወኲለንታየ — proposed 'way' — 91 60:3: form is 'and my reins' (subject of ተመስወ 'dissolved'); 'gave way' in Charles renders ተቀጽዐ/ተፈትሐ of the loins earlier in the verse
- ወወርቆሙሂ — proposed 'corn' — 92 42:7: form is 'and their gold also' (ወርቆሙ 'their gold' + ሂ); 'corn' is ሥርናየ [wheat] earlier in the verse, and 'put' is ወደየ following
- ወወጠነ — proposed 'affright' — Form is 'began/begin' in both occurrences: 91 14:9 'it began to affright me' and 92 10:22 'this they begin to do'; 'affright' at 14:9 is ያፍርሀኒ following it
- ወዐዛ — proposed 'raiment' — 92 26:22: 'raiment' is አልባሲሁ [his garment] following the form; the form stands with ጼና [smell] ('smelled the smell of … his raiment'), not 'raiment' itself
- ወዘሀሎ — proposed 'flaming' — 91 18:9: 'flaming' is ዘይነድድ [that burns, flaming] preceding the form; the form introduces what lies beyond these mountains
- ወዛቲ — proposed 'orders' — Form is the demonstrative 'this/these', not 'orders': 92 8:24 'this is the land', 92 27:25 'this is the gate of heaven', 92 49:3 'this is the sign'; at 91 82:9 'orders' is ሥርዐተ following it
- ወዝንቱኒ — proposed 'fragrant' — 91 25:4: form is the demonstrative 'and this (tree)'; 'fragrant' is መዐዛ [fragrance] following it (relatives: ወዝንቱ 'and this')
- ወየኀሪ — proposed 'choose' — 91 45:3: Charles has 'shall try their works', not choose; 'choose' fits only 91 51:2
- ወየአኀዝ — proposed 'bring' — 92 26:4: form is 'catch/take' in 'hunt and catch and bring'; 'bring' is the next token ወያምጽእ
- ወያምጽእ — proposed 'home' — 92 26:4: verbal form (ያምጽእ, bring); 'home' is the adverb in 'bring home', not this token
- ወያሰነብት — proposed 'throughout' — 92 2:28: form is the verb 'keep Sabbath'; 'throughout' belongs to በኵሉ መዋዕል 'throughout all days' following
- ወያስተራኵስዎሙ — proposed 'people' — 92 46:16: verbal form 'abominated'; 'people' is the subject noun ሰብአ ግብጽ, a neighbouring token
- ወያወሥእዎ — proposed 'eternity' — 91 69:21: verbal form 'they answer Him'; 'eternity' is እምዓለም…ለዓለም following
- ወያጔጒዖሙ — proposed 'hands' — 91 62:9: verbal form; 'at his hands' is እምኀቤሁ 'from before him', a neighbouring token
- ወይሄሉ — proposed 'my' — 92 27:15: form is 'will be (with him)', no 'my'; 92 35:8 'my' is the suffix on ኀይልየ 'my strength', the next token
- ወይእ — proposed 'hap' — 91 98:9: form is a function word (cf. relatives 'and that'); 'hap' is the noun in 'good hap' from the neighbouring ሠናይ phrase
- ወይእዜሂ — proposed 'my' — 92 7:34: form is 'and now (also)'; 'my' is the suffix on ውሉድየ 'my children', the next token
- ወይደመሰሱ — proposed 'destroyed' — 91 54:9: Charles has active 'they shall destroy all who dwell', not passive 'destroyed'
- ወይደግማ — proposed 'lambs' — 92 28:28: form is 'again' (they brought forth again); 'lambs' is not this token
- ወይጼለላ — proposed 'hearts' — 91 99:8: form is 'shall be blinded' (of the eyes); 'hearts' is ልቦሙ, a neighbouring token
- ወዲቤሆሙ — proposed 'oath' — 91 69:25: form is 'over them' (ዲበ + suffix); 'oath' is መሐላ, the following token
- ወዲናኒ — proposed 'f£)afratef,f' — 92 34:15: form is 'and Dinah also'; the garbled proposed gloss is the Ephrath place-name earlier in the verse
- ወገደፎሙ — proposed 'shepherds' — 91 89:59: verbal form 'cast (them)'; 'shepherds' is ኖላውያን, a neighbouring token
- ወግማኔ — proposed 'righteousness' — 92 21:21 and 92 50:5: in both sin-lists the form is 'pollution'; 'righteousness' is not this token
- ወጐድኦ — proposed 'black' — 91 85:4: form is the verb 'gored'; 'black' is ጸሊም in the following phrase 'that black bull'
- ወጠኑ — proposed 'seductions' — 91 89:15, 92 5:1, 92 11:2: form is 'began' in all three; 'seductions' is at most the object at 92 7:27
- ወጸምአ — proposed 'spent' — 92 17:9: form is 'thirsted' (of the child); 'spent' belongs to ተፈጸመ ማይ 'the water was spent' preceding
- ወጸንቀቁ — proposed 'coat' — 92 34:12: form is the verb 'dipped'; 'coat' is ልብሶ, the next token
- ወ፫ቀዳምያት — proposed 'north' — 91 76:2: form is 'the first ones' (ቀዳምያት); 'north' is not this token in the portal list
- ወ፫በየማነ — proposed 'left' — 91 76:2: form has የማነ 'right (side)', Charles 'three on the right'; proposed 'left' reverses it
- ወ፫በፀጋም — proposed 'i.e' — 91 76:2: form is 'and three on the left'; 'i.e' is Charles's editorial gloss, not a Ge'ez word
- ዘሎቱ — proposed 'one' — 91 46:3: form is a relative phrase 'who has (righteousness)'; no 'one' there — Charles 'who hath righteousness'
- ዘርኡሂ — proposed 'numbered.8' — 92 19:22: form is the noun 'his seed'; 'numbered' is ይትኌለቁ preceding it, and '.8' is footnote garble in the proposed gloss
- ዘቈረፁ — proposed 'writing' — 92 8:3: form is the relative verb 'which (former generations) carved'; 'writing' is መጽሐፈ, the preceding token
- ዘበአርአያሆን — proposed 'spotted' — 92 28:28: form is 'like themselves' (አርአያ, likeness) after ይወልዳ; 'spotted' corresponds to the ዘትእምርተ 'marked' tokens
- ዘቦሙ — proposed 'humble' — 91 5:8 'humble' is carried by preceding ይገንዩ 'they humble themselves'; target sense does not verify
- ዘታጸንን — proposed 'come' — 91 76:10 'come' corresponds to ይወጽእ 'goes out' (of dew/rain); target modifies the portal toward the south
- ዘትካየደ — proposed 'covenant' — 92 15:26 target is the verb 'covenanted/made' with the Lord as subject; the noun 'covenant' is preceding ሥርዓት — verbal form, nominal gloss
- ዘኀቤክሙ — proposed 'sojourner' — 92 50:7 'sojourner' is preceding ነኪርኒ 'stranger'; target means 'who is with you (pl.)'
- ዘአርከበኒ — proposed 'lord' — 92 26:15 'the Lord thy God' is following አምላክከ; target is the verb 'caused me to find'
- ዘአዘዝዎ — proposed 'things' — 92 7:38 target is the verb 'commanded him'; 'things' is preceding ኵሎ 'all'
- ዘኢኮኑ — proposed 'themselves' — 91 102:11 form means 'they had not been' (ኢ- negation), not 'themselves'; at 91 99:2 'themselves' is ርእሶሙ
- ዘኢይሤረው — proposed 'rooted' — 92 36:6 form carries ኢ- negation: 'will not be rooted out'; gloss 'rooted' ignores the negation
- ዘእምኔሆን — proposed 'proceed' — 91 72:7 'proceed' is ይወፅእ 'goes out'; target means 'from which (them)'
- ዘእኤዝዘክሙ — proposed 'everything' — 91 89:59 'everything' is ኲሎ 'all'; target is the verb 'I command you'
- ዘዝንቱ — proposed 'week' — 91 53:5 form is demonstrative 'this' ('of this earth'), not 'week'; at 92 21:1 and 92 41:21 'week' is ሱባዔ
- ዘይጻምዉ — proposed 'lawless' — 91 53:2 target is the verb 'they oppress' ('whom they lawlessly oppress'); 'lawless' is the modifier, not this verb
- ዘዲቤሁ — proposed 'polluted' — 91 89:73 'polluted' is following ርኩስ 'unclean'; target means 'on it'
- ዚአሆን — proposed 'uncleanness' — 91 10:11 'uncleanness' is preceding ርኲሰ; target is possessive 'their (f.)'
- ዝመሐላ — proposed 'mighty' — 91 69:25 'mighty/strong' is preceding ጸንዐ; target is the demonstrative phrase 'this oath'
- ዝኑ — proposed 'youngest' — 92 37:8 form is demonstrative 'this (too)', not 'youngest'
- ዝኰ — proposed 'ram' — 91 89:51 form is demonstrative 'that' before 'their house', not 'ram'
- ዝኲሉ — proposed 'come' — 91 92:1 form means 'complete/all this' modifying 'doctrine'; there is no 'come' verb there
- የሐዝኖ — proposed 'lor' — 92 34:3 'lor' is an OCR garble of 'for' in Charles's text; target is the verb 'was sorrowful' (his spirit)
- የኀድግ — proposed 'forgive' — 92 3:7 form means 'leave' (his father and his mother), not 'forgive'
- የዐልዉ — proposed 'transform' — 91 99:2 target is 'transgress' (the eternal law); 'transform themselves' is following ይሬስዩ ርእሶሙ
- የዐይ — proposed 'unclean' — 92 32:13 target is the verb 'be burnt' (with fire); 'unclean' is following ርኩሰ
- ያስምዕ — proposed 'admonish' — 92 4:24 form means 'testify' (against all the children of men), not 'admonish'
- ያስተበቍዕዎ — proposed 'saying' — 92 19:6 target is the verb 'besought him'; 'saying' is following እንዘ ይብሉ
- ያንብብዎሙ — proposed 'order' — 91 108:7 target is the verb 'read them'; 'order' comes only from the purpose phrase 'in order that'
- ያአምር — proposed 'knew' — 91 39:11 and 92 3:19 the form is present 'knows', and 92 42:25 'might learn'; past 'knew' does not fit every occurrence
- ያፍርሀኒ — proposed 'me' — 91 14:9 form is the verb 'affright me'; the gloss gives only the object pronoun 'me'
- ይሄሉ — proposed 'all' — 91 60:24 form means 'was with (me)', not 'all'; at 91 83:9 'all this' is ዝኲሉ
- ይሌብውዋ — proposed 'sleep' — 91 82:3 'sleep' is preceding ኢይነውሙ; target means 'understand'
- ይማስኑ — proposed 'denied' — 91 15:11 and 91 16:1 form means 'destroy', not 'denied'
- ይምሰይ — proposed 'kill' — 92 49:1 'kill' is preceding ትጥብሖ 'slaughter'; target means 'it is/becomes evening'
- ይርአይዎ — proposed 'name' — 91 69:14 target is the verb 'enunciate/pronounce it'; 'name' is the noun ስም following
- ይትሀወኩ — proposed 'earth' — 91 99:4, 91 101:4 and 91 102:2 form is a verb 'be stirred/tossed/affrighted', not the noun 'earth'
- ይትሐደስ — proposed 'fwhenf' — 92 1:29 'fwhenf' is an OCR garble of 'when' in Charles's text; the target verb means 'shall be renewed'
- ይትራዳእ — proposed 'every' — 92 46:1 target is the verb 'helped'; 'every' has no corresponding token (the subject is ብእሲ 'man')
- ይትቀወሙ — proposed 'ever' — 91 53:2 'for ever' is following ለዓለመ ዓለም; target is a verb (be banished)
- ይትባልዑ — proposed 'drink' — 91 7:5 target means 'devour' (one another's flesh); 'drink' is following ይስትዩ
- ይትኀሠሡ — proposed 'inquire' — 92 23:26 Charles renders study the laws; inquire fits only 91 100:10
- ይትኌለቁ — proposed 'seed' — verbal form glossed with noun seed; at 91 60:12, 92 16:17, 92 19:22 Charles has reckoned/numbered, seed is neighbouring ዘርአ/ዘርኡ
- ይትዐሰዩ — proposed 'elected' — 91 93:10 close relatives gloss recompensed/rewarded; elected translates neighbouring ኅሩያን chosen ones
- ይነፍኅ — proposed 'definite' — 91 34:3 and 91 73:2 form is the wind blowing; definite at 73:2 belongs to measure phrase በመስፈርት
- ይዘረው — proposed 'whole' — 91 93:8 form is verb shall be dispersed; whole translates neighbouring ኲሉ
- ይገንዩ — proposed 'wise' — 91 10:17 Charles has escape, no wise; at 91 5:8 wise is neighbouring ጥበብ wisdom
- ይገፈትዐክሙ — proposed 'declare' — 91 94:10 declare is neighbouring አየድዐክሙ; form with -ክሙ object is will overthrow you, subject ዘፈጠረክሙ
- ይገፈትዕ — proposed 'fill' — 91 46:6 fill is neighbouring ወይመልኦሙ fills; form is put down the countenance
- ይግበርዋ — proposed 'celebrate' — 92 30:21 Charles renders fulfil it (the covenant), not celebrate
- ይፌጽም — proposed 'perfected' — 91 41:7, 74:3, 74:6, 78:6 Charles has she accomplishes her light/course, not perfected; perfected fits only 92 39:13
- ይፍተው — proposed 'pleasure' — 92 20:9 verbal form (he may have pleasure/desire), glossed with bare noun pleasure
- ዮጊ — proposed 'indeed' — 91 65:3 Charles has lest perchance I shall perish; indeed fits only 91 6:3
- ደቡብ — proposed 'north' — proposed north contradicted at 92 10:28, 13:10, 38:5 where Charles renders south
- ድማመ — proposed 'very' — 92 26:28 form is cognate noun great astonishment; very is only an intensifier in Charles
- ጥምዓታተ — proposed 'all' — 91 8:1 all is neighbouring ኲሎ; form is the colouring tinctures
- ጸልኡ — proposed 'name' — 91 48:7 form is they have hated (cf ጸልእዎ above); name is neighbouring በስሙ
- ጸዓድወ — proposed 'bulls' — 91 90:38 form is white (pl.), agreeing with cattle; bulls is neighbouring አልህምተ
- ጸድቀት — proposed 'tamar' — 92 41:19 form is she is more righteous; Tamar is neighbouring ትዕማር
- ጻመውነ — proposed 'laboriously' — 91 103:9 and 103:11 form is 1pl verb we have toiled; laboriously is only Charles adverbial rendering
- ጼዴናታት — proposed 'wherefore' — 91 96:3 wherefore is verse-initial connective in Charles; target sits mid-verse after ከመ as, cannot be verified
- ጽሉላን — proposed 'all' — 91 89:74, 90:26, 93:8 form is blinded (eyes/sheep/all blinded); all is neighbouring ኲሉ/ኲሎሙ
- ፈቃደኪ — proposed 'walk' — 92 25:10 form is thy will, object of I shall do; walk is following አሐውር clause
- ፈቃዳ — proposed 'my' — 92 25:3 form is noun will (will of thy mother); my translates neighbouring ቃልየ/አቡየ
- ፈዳዪሃ — proposed 'pay' — 91 6:3 form is agent noun payer (of it), not the verb pay
- ፩ — proposed 'other' — 91 41:5 and 41:7 form is numeral one; the other is ካልኡ, proposed other reverses it
- ፩ማዕምቅ — proposed 'opened' — 91 90:26 form is one/a abyss; opened is preceding ተርኅው
- ፩እምኔሆሙ — proposed 'ram' — 91 77:3 first of them and 77:5 one of them; ram at 89:42 is following ሐርጌ
- ፩ዓመተ — proposed 'creator' — 91 81:5 Creator translates neighbouring ፈጠሮሙ he created them; form is numeral plus ዓመተ year
- ፩ዘይትሐጐል — proposed 'every' — 91 89:70 form is one who was destroyed; every is distributive rendering, head is one not every
- ፩፩እምኔሆሙ — proposed 'other' — 91 89:70 Charles has each one of them, not other; other at 89:68 is ለካልኡ phrase
- ፪ኀዋኅው — proposed 'middle' — 91 74:5 form is two portals; middle is Charles adjective describing them, not the form head
- ፴ጽባሐ — proposed 'manner' — form is thirty mornings at 91 72:8, 72:11, 72:15 and passim; manner at 72:23 is neighbouring ከመዝ and thus

## Concurrency note (disclosed)

During the phase-2 apply window a second lane (route `residue-round2-2026-12-24`, the round-2 cascade/variant pass) inserted **111 rows / 235 tokens** into the same table. The phase-2 script's post-apply total assertion tripped on the +111 (13,806 + 731 + 111 = 14648); the state was then verified by direct diff against the phase-2 backup: my 731 rows exact, the other lane's 111 rows disjoint, 0 rows changed, 0 deleted, unresolved unchanged at 447. The tracked CSV was regenerated after both applies and matched the DB at 14648 rows.

## Final layer counts (counted from the DB)

- Total rows: **14648**
- Glossed: **14201 forms / 33498 tokens**
- Unresolved rows: **447** (unchanged)
- This pass (route `charles-mediums-2026-12-24`): **768 rows / 1139 tokens** (37 phase-1 + 731 phase-2; 176 + 963 tokens)
- Concurrent lane (route `residue-round2-2026-12-24`): 111 rows / 235 tokens — not part of this pass
- Gates: quick_check ok; FK violations 176,042, all kjv_words.strongs, = baseline (no new)
- Tracked CSV `tables/meqabyan/meqabyan_gloss.csv` regenerated, 14648 rows, matched

Held for Kit: the 328 audit pulls above stay unglossed. The remaining held classes from the residue round (258 round pull-outs) are untouched by this pass.
