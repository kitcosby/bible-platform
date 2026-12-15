# Meqabyan gloss layer — low-hanging-fruit sweep (2026-12-15)

Kit's order (2026-12-15): *"return to our lexicons to see if we can find any more low hanging fruit in the text itself, to fill in these missing pieces."* Research and dossier only — nothing in this file has been applied to the database.

**Live state at sweep time** (post-batch-17): 9,276 forms; 3,540 glossed / 10,781 tokens; **5,736 unglossed / 11,513 tokens**. This sweep re-examined every unglossed form against Dillmann (the DillmannData entry table, headwords *and* entry bodies), the canon form index, and the builder's own machinery in `build_meqabyan_gloss.py` (same affix tables, same folds, same attested sets), extended only by the two affixes proven since the build: the enclitic -ኒ 'also' (proven 2026-12-15) and the -ኢ- link vowel (Kit-accepted, batches 7/16).

**Grading (binding).** HIGH = the form itself is attested in the lexicon, OR it segments uniquely onto an attested stem with proven affixes only, OR its gloss carries over mechanically under a proven fold/variant from a glossed form. Context-only inference caps at MEDIUM. Nothing is guessed; forms short of HIGH are listed as mediums with the exact gap, or left in the unresolved remainder (counted only).

**Sources and licences.** Dillmann evidence is drawn from the DillmannData tables (**CC BY-SA-NC 4.0** — non-commercial). Leslau has no machine-readable copy on hand; no HIGH verdict in this dossier rests on Leslau, and forms whose only path would be Leslau stay below HIGH with that gap stated.

## Headline results

- **HIGH: 481 forms / 2139 tokens** (§1). If applied in full, coverage would rise from 3,540 to 4021 forms and from 10,781 to 12920 tokens glossed. (Projection only — no apply is authorised by this dossier.)
- **MEDIUM: 1580 forms / 2896 tokens** (§3) — a candidate exists but a named gap blocks HIGH.
- **Unresolved remainder: 3675 forms / 6478 tokens** — no lexicon path found; counted only.
- **Live-error flags: 17 glossed forms / 36 tokens** wearing a wrong gloss (§4), plus one metadata note.

---

## §1 — The HIGH list

Proposed glosses are short English display glosses in the style of the batch 12–17 corrections. For segmentation rows the chain is shown in the evidence; verb-stem glosses are the stem's infinitive, with the chain giving the form's own analysis.

### Paradigm forms listed in the stem's own Dillmann entry — 23 forms / 548 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| እለ | 268 | who, which (pl.) | paradigm (entry lists the form) | presented as the plural of the relative pronoun in ዘ's own paradigm (Dillmann nn7441/7442: Sing. m. ዘ, fem. እንተ, Pl. c. እለ — qui, quae, quod); the form's only standalone entry (n5381) is a pointer to ዘ; the remaining index entries are multi-word name headwo… |
| ሎሙ | 81 | to them | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ኵሎ | 52 | all of it | paradigm (entry lists the form) | presented in the suffix paradigm of ኵል (Dillmann n5982: Acc. ኵሎ; fem. ኵላ; Pl. m. ኵሎሙ; fem. ኵሎን; ኵልነ) |
| ለከ | 27 | to you (m.) | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ሎቱ | 24 | to him | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ሊተ | 17 | to me | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ለሊሁ | 15 | himself | paradigm (entry lists the form) | listed in the suffix paradigm of the pronoun ለለ (Dillmann n180: ለሊየ vel ለልየ, ለሊከ, ለሊሁ; ለሊነ, ለሊክሙ, ለሊሆሙ — ipse-forms) |
| ለክሙ | 13 | to you (pl.) | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ኵሎሙ | 10 | all of them | paradigm (entry lists the form) | presented in the suffix paradigm of ኵል (Dillmann n5982: Acc. ኵሎ; fem. ኵላ; Pl. m. ኵሎሙ; fem. ኵሎን; ኵልነ) |
| ብከ | 9 | in you | paradigm (entry lists the form) | listed in the pronominal-suffix paradigm of በ (Dillmann n3740: ብየ, ብነ, ብከ, ብኪ, ብክሙ, ብክን) |
| ብየ | 8 | in me | paradigm (entry lists the form) | listed in the pronominal-suffix paradigm of በ (Dillmann n3740: ብየ, ብነ, ብከ, ብኪ, ብክሙ, ብክን) |
| ለሊሆሙ | 6 | themselves | paradigm (entry lists the form) | listed in the suffix paradigm of the pronoun ለለ (Dillmann n180: ለሊየ vel ለልየ, ለሊከ, ለሊሁ; ለሊነ, ለሊክሙ, ለሊሆሙ — ipse-forms) |
| ለሊከ | 3 | yourself | paradigm (entry lists the form) | listed in the suffix paradigm of the pronoun ለለ (Dillmann n180: ለሊየ vel ለልየ, ለሊከ, ለሊሁ; ለሊነ, ለሊክሙ, ለሊሆሙ — ipse-forms) |
| ለሊክሙ | 3 | yourselves | paradigm (entry lists the form) | listed in the suffix paradigm of the pronoun ለለ (Dillmann n180: ለሊየ vel ለልየ, ለሊከ, ለሊሁ; ለሊነ, ለሊክሙ, ለሊሆሙ — ipse-forms) |
| እምኔክሙ | 3 | from you (pl.) | paradigm (entry lists the form) | member of the እምኔ- suffix paradigm (Dillmann n1400 lists እምኔክሙ in the entry); every sibling form of the paradigm is already glossed |
| ለነ | 2 | to us | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ለኪ | 1 | to you (f.) | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ላቲ | 1 | to her | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ሎን | 1 | to them (f.) | paradigm (entry lists the form) | listed verbatim in the pronominal-suffix paradigm at the head of the ለ entry (Dillmann n144: ሊተ, ለከ, ለኪ, ሎቱ, ላቲ; ለነ, ለክሙ, ለክን, ሎሙ, ሎን) |
| ኵሎን | 1 | all of them (f.) | paradigm (entry lists the form) | presented in the suffix paradigm of ኵል (Dillmann n5982: Acc. ኵሎ; fem. ኵላ; Pl. m. ኵሎሙ; fem. ኵሎን; ኵልነ) |
| ኵልነ | 1 | all of us | paradigm (entry lists the form) | presented in the suffix paradigm of ኵል (Dillmann n5982: Acc. ኵሎ; fem. ኵላ; Pl. m. ኵሎሙ; fem. ኵሎን; ኵልነ) |
| ለልየ | 1 | myself | paradigm (entry lists the form) | listed in the suffix paradigm of the pronoun ለለ (Dillmann n180: ለሊየ vel ለልየ, ለሊከ, ለሊሁ; ለሊነ, ለሊክሙ, ለሊሆሙ — ipse-forms) |
| ብክሙ | 1 | in you (pl.) | paradigm (entry lists the form) | listed in the pronominal-suffix paradigm of በ (Dillmann n3740: ብየ, ብነ, ብከ, ብኪ, ብክሙ, ብክን) |

### Construct forms cited in the stem's own Dillmann entry — 179 forms / 788 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| ደቂቀ | 36 | children of | Dillmann body attestation | construct of ደቂቅ; the stem's own entry n7957 cites this construct form |
| ዕለተ | 34 | time of | Dillmann body attestation | construct of ዕለት; the stem's own entry n6714 cites this construct form |
| ሠናየ | 31 | goodness of | Dillmann body attestation | construct of ሠናይ; the stem's own entry n1876 cites this construct form |
| ፈድፋደ | 30 | excess, surplus of | Dillmann body attestation | construct of ፈድፋድ; the stem's own entry n10083 cites this construct form |
| ትእዛዘ | 28 | command of | Dillmann body attestation | construct of ትእዛዝ; the stem's own entry n5845 cites this construct form |
| እኩየ | 26 | evil of | Dillmann body attestation | construct of እኩይ; the stem's own entry n5808 cites this construct form |
| ግብረ | 25 | work, deed of | Dillmann body attestation | construct of ግብር; the stem's own entry n8427 cites this construct form |
| ሕዝበ | 21 | people of | Dillmann body attestation | construct of ሕዝብ; the stem's own entry n911 cites this construct form |
| ምድረ | 19 | earth of | Dillmann body attestation | construct of ምድር; the stem's own entry n1586 cites this construct form |
| መንግሥተ | 17 | kingdom of | Dillmann body attestation | construct of መንግሥት; the stem's own entry n5194 cites this construct form |
| ኅቡረ | 17 | joined together of | Dillmann body attestation | construct of ኅቡር; the stem's own entry n4547 cites this construct form |
| እከየ | 16 | evil, wickedness of | Dillmann body attestation | construct of እከይ; the stem's own entry n5809 cites this construct form |
| ምግባረ | 15 | deeds of | Dillmann body attestation | construct of ምግባር; the stem's own entry n8435 cites this construct form |
| መንፈሰ | 15 | spirit of | Dillmann body attestation | construct of መንፈስ; the stem's own entry n5329 cites this construct form |
| አሚረ | 14 | day of | Dillmann body attestation | construct of አሚር; the stem's own entry n5452 cites this construct form |
| ክብረ | 11 | glory of | Dillmann body attestation | construct of ክብር; the stem's own entry n6176 cites this construct form |
| ፍኖተ | 11 | way of | Dillmann body attestation | construct of ፍኖት; the stem's own entry n10027 cites this construct form |
| ወልደ | 11 | son of | Dillmann body attestation | construct of ወልድ; the stem's own entry n6436 cites this construct form |
| ንጉሠ | 10 | king of | Dillmann body attestation | construct of ንጉሥ; the stem's own entry n5189 cites this construct form |
| አምላከ | 10 | God of | Dillmann body attestation | construct of አምላክ; the stem's own entry n1108 cites this construct form |
| እግዚአ | 10 | lord of | Dillmann body attestation | construct of እግዚእ; the stem's own entry n8600 cites this construct form |
| ፍትሐ | 9 | judgment of | Dillmann body attestation | construct of ፍትሕ; the stem's own entry n9977 cites this construct form |
| ዕበየ | 7 | greatness of | Dillmann body attestation | construct of ዕበይ; the stem's own entry n7163 cites this construct form |
| ነደ | 7 | flame of | Dillmann body attestation | construct of ነድ; the stem's own entry n5163 cites this construct form |
| ዝናመ | 7 | rain of | Dillmann body attestation | construct of ዝናም; the stem's own entry n7621 cites this construct form |
| እደ | 7 | hand of | Dillmann body attestation | construct of እድ; the stem's own entry n5872 cites this construct form |
| ገጸ | 7 | face of | Dillmann body attestation | construct of ገጽ; the stem's own entry n8728 cites this construct form |
| አምሳለ | 7 | likeness of | Dillmann body attestation | construct of አምሳል; the stem's own entry n1269 cites this construct form |
| ደመ | 7 | blood of | Dillmann body attestation | construct of ደም; the stem's own entry n7838 cites this construct form |
| ባዕደ | 7 | another of | Dillmann body attestation | construct of ባዕድ; the stem's own entry n4091 cites this construct form |
| ሀገረ | 7 | city of | Dillmann body attestation | construct of ሀገር; the stem's own entry n127 cites this construct form |
| መጠነ | 6 | measure of | Dillmann body attestation | construct of መጠን; the stem's own entry n1634 cites this construct form |
| ዕፀ | 6 | tree, wood of | Dillmann body attestation | construct of ዕፅ; the stem's own entry n7419 cites this construct form |
| ስመ | 6 | name of | Dillmann body attestation | construct of ስም; the stem's own entry n2562 cites this construct form |
| ጽድቀ | 6 | righteousness of | Dillmann body attestation | construct of ጽድቅ; the stem's own entry n9563 cites this construct form |
| ብእሲተ | 6 | woman of | Dillmann body attestation | construct of ብእሲት; the stem's own entry n4019 cites this construct form |
| ባሕረ | 6 | sea of | Dillmann body attestation | construct of ባሕር; the stem's own entry n3818 cites this construct form |
| ብሔረ | 6 | land, region of | Dillmann body attestation | construct of ብሔር; the stem's own entry n3817 cites this construct form |
| መሬተ | 5 | earth of | Dillmann body attestation | construct of መሬት; the stem's own entry n1224 cites this construct form |
| ሥልጣነ | 5 | authority of | Dillmann body attestation | construct of ሥልጣን; the stem's own entry n1710 cites this construct form |
| ማየ | 5 | water of | Dillmann body attestation | construct of ማይ; the stem's own entry n1555 cites this construct form |
| ምንተ | 5 | anything of | Dillmann body attestation | construct of ምንት; the stem's own entry n1366 cites this construct form |
| መጽሐፈ | 5 | book of | Dillmann body attestation | construct of መጽሐፍ; the stem's own entry n9221 cites this construct form |
| መትሕተ | 5 | lower part of | Dillmann body attestation | construct of መትሕት; the stem's own entry n4245 cites this construct form |
| በረከተ | 5 | blessing of | Dillmann body attestation | construct of በረከት; the stem's own entry n3907 cites this construct form |
| ቅጽበተ | 5 | nod of | Dillmann body attestation | construct of ቅጽበት; the stem's own entry n3714 cites this construct form |
| ዘልፈ | 4 | perpetuity of | Dillmann body attestation | construct of ዘልፍ; the stem's own entry n7464 cites this construct form |
| ድምፀ | 4 | sound of | Dillmann body attestation | construct of ድምፅ; the stem's own entry n7889 cites this construct form |
| ጣዖተ | 4 | idol of | Dillmann body attestation | construct of ጣዖት; the stem's own entry n9014 cites this construct form |
| ኪዳነ | 4 | covenant of | Dillmann body attestation | construct of ኪዳን; the stem's own entry n6355 cites this construct form |
| ነፋሰ | 4 | wind of | Dillmann body attestation | construct of ነፋስ; the stem's own entry n5325 cites this construct form |
| ብካየ | 4 | weeping of | Dillmann body attestation | construct of ብካይ; the stem's own entry n4038 cites this construct form |
| ወርቀ | 4 | gold of | Dillmann body attestation | construct of ወርቅ; the stem's own entry n6534 cites this construct form |
| ገነተ | 4 | garden, paradise of | Dillmann body attestation | construct of ገነት; the stem's own entry n8489 cites this construct form |
| መቅሠፍተ | 4 | punishment of | Dillmann body attestation | construct of መቅሠፍት; the stem's own entry n3289 cites this construct form |
| ጥዑመ | 4 | sweetness of | Dillmann body attestation | construct of ጥዑም; the stem's own entry n9007 cites this construct form |
| ማኅደረ | 4 | dwelling of | Dillmann body attestation | construct of ማኅደር; the stem's own entry n4665 cites this construct form |
| ወኵልያተ | 3 | kidney of | Dillmann body attestation | construct of ወኵልያት; the stem's own entry n6026 cites this construct form |
| ምቅዋመ | 3 | station, place of | Dillmann body attestation | construct of ምቅዋም; the stem's own entry n3553 cites this construct form |
| ንጹሐ | 3 | pure of | Dillmann body attestation | construct of ንጹሕ; the stem's own entry n5275 cites this construct form |
| ሕይወተ | 3 | life of | Dillmann body attestation | construct of ሕይወት; the stem's own entry n944 cites this construct form |
| ፍትወተ | 3 | desire of | Dillmann body attestation | construct of ፍትወት; the stem's own entry n10002 cites this construct form |
| ሚመጠነ | 3 | how much of | Dillmann body attestation | construct of ሚመጠን; the stem's own entry n1636 cites this construct form |
| መሪረ | 3 | bitter of | Dillmann body attestation | construct of መሪር; the stem's own entry n1209 cites this construct form |
| ሠቀ | 3 | sackcloth of | Dillmann body attestation | construct of ሠቅ; the stem's own entry n1825 cites this construct form |
| ሕገ | 3 | law of | Dillmann body attestation | construct of ሕግ; the stem's own entry n974 cites this construct form |
| ውሉደ | 3 | children of | Dillmann body attestation | construct of ውሉድ; the stem's own entry n6435 cites this construct form |
| ፍጥረተ | 3 | creation of | Dillmann body attestation | construct of ፍጥረት; the stem's own entry n10101 cites this construct form |
| ክሡተ | 3 | uncovered of | Dillmann body attestation | construct of ክሡት; the stem's own entry n6062 cites this construct form |
| ኀይለ | 3 | strength of | Dillmann body attestation | construct of ኀይል; the stem's own entry n4628 cites this construct form |
| ፍጡነ | 3 | swift of | Dillmann body attestation | construct of ፍጡን; the stem's own entry n10111 cites this construct form |
| ትዕቢተ | 3 | pride of | Dillmann body attestation | construct of ትዕቢት; the stem's own entry n7165 cites this construct form |
| ኅዳጠ | 3 | few of | Dillmann body attestation | construct of ኅዳጥ; the stem's own entry n4702 cites this construct form |
| ሳሕወ | 2 | scattering of | Dillmann body attestation | construct of ሳሕው; the stem's own entry n2510 cites this construct form |
| ሕፅነ | 2 | bosom of | Dillmann body attestation | construct of ሕፅን; the stem's own entry n1010 cites this construct form |
| ቅዱሰ | 2 | holy of | Dillmann body attestation | construct of ቅዱስ; the stem's own entry n3631 cites this construct form |
| ምስብዒተ | 2 | sevenfold of | Dillmann body attestation | construct of ምስብዒት; the stem's own entry n2745 cites this construct form |
| ሀብተ | 2 | gift of | Dillmann body attestation | construct of ሀብት; the stem's own entry n6403 cites this construct form |
| ሐሰተ | 2 | falsehood of | Dillmann body attestation | construct of ሐሰት; the stem's own entry n700 cites this construct form |
| ስብሐተ | 2 | praise of | Dillmann body attestation | construct of ስብሐት; the stem's own entry n2695 cites this construct form |
| መኰንነ | 2 | ruler of | Dillmann body attestation | construct of መኰንን; the stem's own entry n6254 cites this construct form |
| ክፍለ | 2 | part of | Dillmann body attestation | construct of ክፍል; the stem's own entry n6378 cites this construct form |
| ክቡደ | 2 | heavy of | Dillmann body attestation | construct of ክቡድ; the stem's own entry n6209 cites this construct form |
| ጸባሕተ | 2 | morning of | Dillmann body attestation | construct of ጸባሕት; the stem's own entry n9298 cites this construct form |
| አስካለ | 2 | cluster of | Dillmann body attestation | construct of አስካል; the stem's own entry n2876 cites this construct form |
| ዓመተ | 2 | year of | Dillmann body attestation | construct of ዓመት; the stem's own entry n6940 cites this construct form |
| ስሕተተ | 2 | error of | Dillmann body attestation | construct of ስሕተት; the stem's own entry n2496 cites this construct form |
| ቡሩከ | 2 | blessed of | Dillmann body attestation | construct of ቡሩክ; the stem's own entry n3906 cites this construct form |
| ድካመ | 2 | weariness of | Dillmann body attestation | construct of ድካም; the stem's own entry n8101 cites this construct form |
| እክለ | 2 | food of | Dillmann body attestation | construct of እክል; the stem's own entry n5774 cites this construct form |
| ሕማመ | 2 | sickness of | Dillmann body attestation | construct of ሕማም; the stem's own entry n550 cites this construct form |
| ሁከተ | 2 | tumult of | Dillmann body attestation | construct of ሁከት; the stem's own entry n70 cites this construct form |
| ኅብስተ | 2 | bread of | Dillmann body attestation | construct of ኅብስት; the stem's own entry n4574 cites this construct form |
| ትውልደ | 2 | generation of | Dillmann body attestation | construct of ትውልድ; the stem's own entry n6448 cites this construct form |
| ፈለገ | 2 | stream of | Dillmann body attestation | construct of ፈለግ; the stem's own entry n9841 cites this construct form |
| አክሊለ | 2 | crown of | Dillmann body attestation | construct of አክሊል; the stem's own entry n5991 cites this construct form |
| ጽልመተ | 2 | darkness of | Dillmann body attestation | construct of ጽልመት; the stem's own entry n9145 cites this construct form |
| እሙነ | 2 | faithful of | Dillmann body attestation | construct of እሙን; the stem's own entry n5474 cites this construct form |
| ሕቀ | 2 | measure of | Dillmann body attestation | construct of ሕቅ; the stem's own entry n724 cites this construct form |
| ልብሰ | 2 | garment of | Dillmann body attestation | construct of ልብስ; the stem's own entry n283 cites this construct form |
| ግድመ | 2 | side of | Dillmann body attestation | construct of ግድም; the stem's own entry n8680 cites this construct form |
| ዳግመ | 2 | second of | Dillmann body attestation | construct of ዳግም; the stem's own entry n8173 cites this construct form |
| ጽፍረ | 1 | nail, claw of | Dillmann body attestation | construct of ጽፍር; the stem's own entry n9613 cites this construct form |
| በኵረ | 1 | firstborn of | Dillmann body attestation | construct of በኵር; the stem's own entry n4032 cites this construct form |
| ቀስተ | 1 | bow of | Dillmann body attestation | construct of ቀስት; the stem's own entry n3396 cites this construct form |
| ዘ | 1 | this of | Dillmann body attestation | construct of ዝ; the stem's own entry n7440 cites this construct form |
| መምህረ | 1 | teacher of | Dillmann body attestation | construct of መምህር; the stem's own entry n1046 cites this construct form |
| አማነ | 1 | faithful, true of | Dillmann body attestation | construct of አማን; the stem's own entry n5475 cites this construct form |
| ኵስሐ | 1 | dung of | Dillmann body attestation | construct of ኵስሕ; the stem's own entry n6146 cites this construct form |
| ነጠብጣበ | 1 | dripping of | Dillmann body attestation | construct of ነጠብጣብ; the stem's own entry n5253 cites this construct form |
| እግረ | 1 | foot of | Dillmann body attestation | construct of እግር; the stem's own entry n5910 cites this construct form |
| ኮከበ | 1 | star of | Dillmann body attestation | construct of ኮከብ; the stem's own entry n6299 cites this construct form |
| ተውኔተ | 1 | delight of | Dillmann body attestation | construct of ተውኔት; the stem's own entry n6667 cites this construct form |
| ማኅተመ | 1 | seal of | Dillmann body attestation | construct of ማኅተም; the stem's own entry n4587 cites this construct form |
| ልገተ | 1 | hut of | Dillmann body attestation | construct of ልገት; the stem's own entry n6450 cites this construct form |
| ሞገደ | 1 | wave of | Dillmann body attestation | construct of ሞገድ; the stem's own entry n6832 cites this construct form |
| መክፈልተ | 1 | part of | Dillmann body attestation | construct of መክፈልት; the stem's own entry n6383 cites this construct form |
| መርበብተ | 1 | dragnet of | Dillmann body attestation | construct of መርበብት; the stem's own entry n2174 cites this construct form |
| ገሃደ | 1 | manifest of | Dillmann body attestation | construct of ገሃድ; the stem's own entry n8228 cites this construct form |
| ዐፀ | 1 | bone of | Dillmann body attestation | construct of ዐፅ; the stem's own entry n7435 cites this construct form |
| ልደተ | 1 | birth of | Dillmann body attestation | construct of ልደት; the stem's own entry n6439 cites this construct form |
| ዋዕየ | 1 | burning of | Dillmann body attestation | construct of ዋዕይ; the stem's own entry n6728 cites this construct form |
| ትምህርተ | 1 | doctrine of | Dillmann body attestation | construct of ትምህርት; the stem's own entry n1050 cites this construct form |
| ዕሩየ | 1 | equal of | Dillmann body attestation | construct of ዕሩይ; the stem's own entry n7033 cites this construct form |
| መርገመ | 1 | curse of | Dillmann body attestation | construct of መርገም; the stem's own entry n2376 cites this construct form |
| ጽርሐ | 1 | tower of | Dillmann body attestation | construct of ጽርሕ; the stem's own entry n9256 cites this construct form |
| መዓረ | 1 | honey of | Dillmann body attestation | construct of መዓር; the stem's own entry n1502 cites this construct form |
| ሐሳበ | 1 | reckoning of | Dillmann body attestation | construct of ሐሳብ; the stem's own entry n689 cites this construct form |
| ንብረተ | 1 | session of | Dillmann body attestation | construct of ንብረት; the stem's own entry n4926 cites this construct form |
| ምእተ | 1 | hundred of | Dillmann body attestation | construct of ምእት; the stem's own entry n1418 cites this construct form |
| ስላቀ | 1 | mockery of | Dillmann body attestation | construct of ስላቅ; the stem's own entry n2444 cites this construct form |
| ጢሰ | 1 | smoke of | Dillmann body attestation | construct of ጢስ; the stem's own entry n9036 cites this construct form |
| ዝሙተ | 1 | fornication of | Dillmann body attestation | construct of ዝሙት; the stem's own entry n7524 cites this construct form |
| ጣዕመ | 1 | taste of | Dillmann body attestation | construct of ጣዕም; the stem's own entry n9008 cites this construct form |
| ምሕረተ | 1 | mercy of | Dillmann body attestation | construct of ምሕረት; the stem's own entry n1152 cites this construct form |
| መሥገርተ | 1 | snare of | Dillmann body attestation | construct of መሥገርት; the stem's own entry n2001 cites this construct form |
| ሐመልማለ | 1 | greenery of | Dillmann body attestation | construct of ሐመልማል; the stem's own entry n536 cites this construct form |
| ይምነ | 1 | right side of | Dillmann body attestation | construct of ይምን; the stem's own entry n7750 cites this construct form |
| ሊቀ | 1 | elder of | Dillmann body attestation | construct of ሊቅ; the stem's own entry n159 cites this construct form |
| ስታየ | 1 | drinking of | Dillmann body attestation | construct of ስታይ; the stem's own entry n2768 cites this construct form |
| ጠዋየ | 1 | crooked of | Dillmann body attestation | construct of ጠዋይ; the stem's own entry n8998 cites this construct form |
| ዕንቈ | 1 | jewel of | Dillmann body attestation | construct of ዕንቍ; the stem's own entry n7188 cites this construct form |
| ግዘፈ | 1 | thickness of | Dillmann body attestation | construct of ግዘፍ; the stem's own entry n8626 cites this construct form |
| ሣህለ | 1 | mercy of | Dillmann body attestation | construct of ሣህል; the stem's own entry n1679 cites this construct form |
| ሐሊበ | 1 | milk of | Dillmann body attestation | construct of ሐሊብ; the stem's own entry n512 cites this construct form |
| ተባዕተ | 1 | male of | Dillmann body attestation | construct of ተባዕት; the stem's own entry n4301 cites this construct form |
| ተግባረ | 1 | work, creature of | Dillmann body attestation | construct of ተግባር; the stem's own entry n8439 cites this construct form |
| ረድኤተ | 1 | help of | Dillmann body attestation | construct of ረድኤት; the stem's own entry n2354 cites this construct form |
| ዲናረ | 1 | denarius of | Dillmann body attestation | construct of ዲናር; the stem's own entry n8045 cites this construct form |
| ቀርነ | 1 | horn of | Dillmann body attestation | construct of ቀርን; the stem's own entry n3338 cites this construct form |
| ስካረ | 1 | drunkenness of | Dillmann body attestation | construct of ስካር; the stem's own entry n2889 cites this construct form |
| ሐይቀ | 1 | shore of | Dillmann body attestation | construct of ሐይቅ; the stem's own entry n935 cites this construct form |
| ሕምዘ | 1 | wrath of | Dillmann body attestation | construct of ሕምዝ; the stem's own entry n579 cites this construct form |
| ትዕይንተ | 1 | camp of | Dillmann body attestation | construct of ትዕይንት; the stem's own entry n7302 cites this construct form |
| ባዕለ | 1 | rich of | Dillmann body attestation | construct of ባዕል; the stem's own entry n4074 cites this construct form |
| ከርሠ | 1 | belly of | Dillmann body attestation | construct of ከርሥ; the stem's own entry n6084 cites this construct form |
| ምሕዋረ | 1 | journey of | Dillmann body attestation | construct of ምሕዋር; the stem's own entry n861 cites this construct form |
| ሙቀተ | 1 | heat of | Dillmann body attestation | construct of ሙቀት; the stem's own entry n1470 cites this construct form |
| ጥውየተ | 1 | curvature of | Dillmann body attestation | construct of ጥውየት; the stem's own entry n8999 cites this construct form |
| በለሰ | 1 | sycamore of | Dillmann body attestation | construct of በለስ; the stem's own entry n3775 cites this construct form |
| ብሕውሰ | 1 | weed (a worthless herb) of | Dillmann body attestation | construct of ብሕውስ; the stem's own entry n3858 cites this construct form |
| ዓለመ | 1 | world, age of | Dillmann body attestation | construct of ዓለም; the stem's own entry n6918 cites this construct form |
| ሕያወ | 1 | living of | Dillmann body attestation | construct of ሕያው; the stem's own entry n943 cites this construct form |
| ዝብጠተ | 1 | beating of | Dillmann body attestation | construct of ዝብጠት; the stem's own entry n7605 cites this construct form |
| ፍቅረ | 1 | love of | Dillmann body attestation | construct of ፍቅር; the stem's own entry n9941 cites this construct form |
| መልእክተ | 1 | mission of | Dillmann body attestation | construct of መልእክት; the stem's own entry n353 cites this construct form |
| መፍትወ | 1 | desired of | Dillmann body attestation | construct of መፍትው; the stem's own entry n10006 cites this construct form |
| እምአፈ | 1 | mouth of | Dillmann body attestation | construct of እምአፍ; the stem's own entry n5952 cites this construct form |
| አዕጹቀ | 1 | branch of | Dillmann body attestation | construct of አዕጹቅ; the stem's own entry n7387 cites this construct form |
| ምክዕቢተ | 1 | double of | Dillmann body attestation | construct of ምክዕቢት; the stem's own entry n6315 cites this construct form |
| ሕልያነ | 1 | gift, present of | Dillmann body attestation | construct of ሕልያን; the stem's own entry n527 cites this construct form |
| ጸሎተ | 1 | prayer of | Dillmann body attestation | construct of ጸሎት; the stem's own entry n9180 cites this construct form |
| ብርሃነ | 1 | light of | Dillmann body attestation | construct of ብርሃን; the stem's own entry n3865 cites this construct form |
| ዕቅፍተ | 1 | stumbling of | Dillmann body attestation | construct of ዕቅፍት; the stem's own entry n7139 cites this construct form |
| መዝበረ | 1 | wilderness of | Dillmann body attestation | construct of መዝበር; the stem's own entry n7585 cites this construct form |
| ቀላየ | 1 | depth of | Dillmann body attestation | construct of ቀላይ; the stem's own entry n3228 cites this construct form |
| ልደ | 1 | house-born servant of | Dillmann body attestation | construct of ልድ; the stem's own entry n6437 cites this construct form |
| ትንቢተ | 1 | prophecy of | Dillmann body attestation | construct of ትንቢት; the stem's own entry n4959 cites this construct form |
| መልአከ | 1 | angel of | Dillmann body attestation | construct of መልአክ, cited in the stem's own entry (n352); context 2M 12:13 መልአከ ሞት 'the angel of death' — the formal parse መልአ+ከ ('he filled you') is the wrong lexeme for this form |

### Headword resolved by the lexicon's own entry structure — 22 forms / 104 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| እምነ | 13 | from | Dillmann headword (entry structure) | unique gloss-bearing entry n1400 (praep. ex, a — from); nn1401 and 5484 are cross-references into n1400's own treatment |
| ልብ | 12 | heart | Dillmann headword (entry structure) | unique gloss-bearing headword entry n289 (cor — heart); n295 carries no gloss for the form (a note that ለበወ is denominated from it) |
| ወይን | 11 | wine | Dillmann headword (entry structure) | unique entry defining the standalone lexeme, n6743 (wine); the other index entry (n12487) is the compound term ወይነ፡ ደጋ, not this word |
| አዘዘ | 11 | to command | Dillmann headword (entry structure) | unique gloss-bearing headword entry n5841 (imperare, jubere — to command); n5840 is a bare pointer (vid. sub ዐዘዘ); the entry itself notes the ዐ wore down to አ in this spelling |
| እንስሳ | 11 | beast, cattle | Dillmann headword (entry structure) | unique gloss-bearing entry n2949; n5724 is a cross-reference note for the derived verb ተአንሰሰ, not a competing gloss |
| ቃል | 8 | voice, word | Dillmann headword (entry structure) | unique full entry n3542; n3174 is a bare stub (vox, verbum vid. sub ቆለ) carrying no competing gloss of the noun |
| ህየንተ | 5 | instead of | Dillmann headword (entry structure) | unique gloss-bearing entry n75; n82 is a bare cross-reference (vid. supra sub ህየ) |
| መና | 5 | manna | Dillmann headword (entry structure) | unique gloss-bearing entry n1368; n1367 is a pure pointer (i.q. መሀና q.v.) |
| ተስፋ | 4 | hope | Dillmann headword (entry structure) | unique gloss-bearing entry n3152; n4286 is a bare stub (spes vide sub ሰፈወ) |
| ሥርው | 4 | root | Dillmann headword (entry structure) | the classical entry n1793 and the DillmannData supplement n13488 treat the same lexeme (root); no competing sense |
| ሌሊት | 3 | night | Dillmann headword (entry structure) | unique gloss-bearing entry n386; n443 is a bare cross-reference (nox vid. supra col. 52) |
| ነዋ | 3 | behold! | Dillmann headword (entry structure) | both index entries (nn5050, 5081) are pointers to ና, whose entry gives ecce — pointer convergence on a single target |
| ለ | 3 | to, for | Dillmann headword (entry structure) | n144 is the preposition, the only word-entry; n143 is the letter-name entry, not a word sense |
| ወ | 2 | and | Dillmann headword (entry structure) | n6397 is the conjunction, the only word-entry; n6396 is the letter-name entry |
| መልአክ | 2 | messenger, angel | Dillmann headword (entry structure) | unique full entry n352; n1096 is a pointer (nuntius, angelus vid. sub ለአከ) |
| ዋሲ | 1 | border (of Ethiopia) | Dillmann headword (entry structure) | Dillmann headword, entry n11018 (ዋሲ፡ ጋሲ) |
| እብን | 1 | stone | Dillmann headword (entry structure) | Dillmann n5638 እብን: lapis (stone); the only other headword entry, n5641, is the Arabic loanword ibn 'son', restricted by its own text to the name phrase እብነ፡ እልሐኪም; occurrence 2M 21:19 ሐፂን አው እብን አው ዕፅ 'iron or stone or wood' |
| በ | 1 | in, with, by | Dillmann headword (entry structure) | n3740 is the preposition; n3739 is the letter-name entry; n3741 treats only the suffixed (habere) use |
| ሌዋውያን | 1 | Levites | Dillmann headword (entry structure) | presented in the entry as the plural of ሌዋዊ (Dillmann n404: Pl. ሌዋውያን ... Levitae); the only other body hit (n4416) is a citation occurrence, not a competing analysis |
| በበ | 1 | each by (distributive) | Dillmann headword (entry structure) | unique full entry n3742 (በ reduplicated, distributive preposition); n3981 is a bare pointer (vid. sub በ) |
| ሠምረ | 1 | to be pleased with | Dillmann headword (entry structure) | unique gloss-bearing entry n1726 under this headword; n1725 is a bare pointer (vid. sub ሰምረ) |
| ዶርሆ | 1 | hen | Dillmann headword (entry structure) | unique gloss-bearing entry n8120; n7894 is a bare pointer (vid. sub ደውርሀ) |

### Spelling variants under the proven folds (ሐ/ኀ→ሀ, ዐ→አ, ሠ→ሰ, ጸ→ፀ) — 69 forms / 114 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| ዕደ | 7 | hand | fold → glossed form | proven-fold spelling variant of glossed እደ; gloss carries over mechanically |
| ሣዕረ | 6 | waterskin | fold → Dillmann stem | folded spelling ሳእረ resolves in Dillmann entry n2868 (ሳእር) |
| ፀረ | 5 | hawk | fold → Dillmann stem | folded spelling ጸረ resolves in Dillmann entry n5725 (አንቄ) |
| ብዕሉ | 4 | fourth | fold → Dillmann stem | folded spelling ብእሉ resolves in Dillmann entry n2186 (ራብዕ) |
| ክሣደከ | 4 | neck | fold → Dillmann stem | folded spelling ክሳደከ resolves in Dillmann entry n6169 (ክሳድ) |
| ፀባዒት | 4 | hosts, armies | fold → Dillmann stem | proven-fold match to Dillmann headword ጸባኢት, entry n9339 |
| አዕይንቲሁ | 3 | to detach | fold → Dillmann stem | folded spelling አእይንቲሁ resolves in Dillmann entry n12403 (ሰቅሰቀ) |
| ግዕዞሙ | 3 | to be free, be permitted | fold → glossed form | proven-fold spelling variant of glossed ግእዞሙ; gloss carries over mechanically |
| ወዕለት | 3 | time | fold → glossed form | proven-fold spelling variant of glossed ወእለት; gloss carries over mechanically |
| እምዕደ | 3 | hand | fold → glossed form | proven-fold spelling variant of glossed እምእደ; gloss carries over mechanically |
| ለዕለ | 3 | to those who | fold → glossed form | proven-fold variant of glossed ለእለ (fixpoint) |
| ወሥሉጥ | 2 | complete | fold → Dillmann stem | folded spelling ወስሉጥ resolves in Dillmann entry n2465 (ስሉጥ) |
| ወበላዕኪ | 2 | and in a messenger | fold → Dillmann stem | folded spelling ወበላእኪ resolves in Dillmann entry n350 (ላእኪ) |
| ወፀበለ | 2 | to strike | fold → Dillmann stem | folded spelling ወጸበለ resolves in Dillmann entry n5234 (ነገፈ) |
| ይሠምር | 2 | to be fruitful | fold → Dillmann stem | folded spelling ይሰምር resolves in Dillmann entry n2519 (ሰምረ) |
| ወበፃማ | 2 | thirst | fold → Dillmann stem | folded spelling ወበጻማ resolves in Dillmann entry n9250 (ጻማ) |
| ዘርዐ | 2 | to sow | fold → Dillmann stem | folded spelling ዘርአ resolves in Dillmann entry n7547 (ዘርአ) |
| ወሀከ | 2 | to provoke, incite | fold → Dillmann stem | proven-fold match to Dillmann headword ወሐከ, entry n6472 |
| ወሠራዊተ | 2 | request | fold → Dillmann stem | folded spelling ወሰራዊተ resolves in Dillmann entry n2862 (ስእለት) |
| ወገብዑ | 2 | to gather | fold → Dillmann stem | folded spelling ወገብኡ resolves in Dillmann entry n8455 (ገብአ) |
| ይምሕሮሙ | 2 | teaching | fold → Dillmann stem | folded spelling ይምህሮሙ resolves in Dillmann entry n13191 (ምህሮ) |
| ወይገይሡ | 2 | to go early in the morning | fold → glossed form | proven-fold spelling variant of glossed ወይገይሱ; gloss carries over mechanically |
| ይጸንሖሙ | 1 | to incline | fold → Dillmann stem | folded spelling ይጸንሆሙ resolves in Dillmann entry n9385 (ጸነ) |
| መራዕይሆሙ | 1 | spectacles | fold → Dillmann stem | folded spelling መራእይሆሙ resolves in Dillmann entry n13665 (መራእይ) |
| በሕቁ | 1 | breath | fold → Dillmann stem | folded spelling በህቁ resolves in Dillmann entry n12425 (ምስትንፋስ) |
| ጽልዕ | 1 | hatred | fold → Dillmann stem | proven-fold match to Dillmann headword ጽልእ, entry n9160 |
| ወበዝኁ | 1 | feast | fold → Dillmann stem | folded spelling ወበዝሁ resolves in Dillmann entry n12496 (ግብር) |
| ወኢይገብዕ | 1 | an animal (perh. a butterfly) | fold → Dillmann stem | folded spelling ወኢይገብእ resolves in Dillmann entry n692 (ሐሴን) |
| ለቃሕም | 1 | ant | fold → Dillmann stem | folded spelling ለቃህም resolves in Dillmann entry n3173 (ቃህም) |
| ወይምሕሮሙ | 1 | teaching | fold → Dillmann stem | folded spelling ወይምህሮሙ resolves in Dillmann entry n13191 (ምህሮ) |
| ወአኅጐልከ | 1 | to destroy | fold → Dillmann stem | folded spelling ወአህጐልከ resolves in Dillmann entry n117 (አህጐለ) |
| ዘመሐርዎሙ | 1 | to teach | fold → Dillmann stem | folded spelling ዘመሀርዎሙ resolves in Dillmann entry n1041 (መሀረ) |
| ይትሔየይ | 1 | to despise | fold → Dillmann stem | folded spelling ይትሄየይ resolves in Dillmann entry n86 (ተሀየየ) |
| ወይሠምር | 1 | to be fruitful | fold → Dillmann stem | folded spelling ወይሰምር resolves in Dillmann entry n2519 (ሰምረ) |
| ጐጻጕጽ | 1 | rough ground | fold → Dillmann stem | proven-fold match to Dillmann headword ጐፃጕፅ, entry n8735 |
| ማዕድ | 1 | table | fold → Dillmann stem | proven-fold match to Dillmann headword ማእድ, entry n1427 |
| ያምጽዕዎ | 1 | elder | fold → Dillmann stem | folded spelling ያምጽእዎ resolves in Dillmann entry n159 (ሊቅ) |
| ዘአድኃ | 1 | village | fold → Dillmann stem | folded spelling ዘአድሃ resolves in Dillmann entry n12706 (አድ) |
| በዋዕያነ | 1 | one who enters | fold → Dillmann stem | folded spelling በዋእያነ resolves in Dillmann entry n4060 (በዋኢ) |
| ወፅዓ | 1 | to be shared out equally | fold → Dillmann stem | folded spelling ወጽኣ resolves in Dillmann entry n4140 (ተባየጸ) |
| ወፃዕነ | 1 | news | fold → Dillmann stem | folded spelling ወጻእነ resolves in Dillmann entry n7694 (ዜና) |
| ወለዕደው | 1 | hands | fold → Dillmann stem | folded spelling ወለእደው resolves in Dillmann entry n5893 (እደው) |
| ዘመሐርዋ | 1 | to teach | fold → Dillmann stem | folded spelling ዘመሀርዋ resolves in Dillmann entry n1041 (መሀረ) |
| ኢትሠምር | 1 | to be fruitful | fold → Dillmann stem | folded spelling ኢትሰምር resolves in Dillmann entry n2519 (ሰምረ) |
| ተሐየይክዋ | 1 | to despise | fold → Dillmann stem | folded spelling ተሀየይክዋ resolves in Dillmann entry n86 (ተሀየየ) |
| ወኢመሐርዎሙ | 1 | to teach | fold → Dillmann stem | folded spelling ወኢመሀርዎሙ resolves in Dillmann entry n1041 (መሀረ) |
| ወግዖ | 1 | law | fold → Dillmann stem | folded spelling ወግኦ resolves in Dillmann entry n6787 (ወግ) |
| ፀዋገ | 1 | to make shine | fold → Dillmann stem | folded spelling ጸዋገ resolves in Dillmann entry n3885 (አብረቀ) |
| ወትርሢተ | 1 | artisan | fold → Dillmann stem | folded spelling ወትርሲተ resolves in Dillmann entry n12770 (ዓቄት) |
| ወይጠብሑ | 1 | to be wise | fold → Dillmann stem | folded spelling ወይጠብሁ resolves in Dillmann entry n8894 (ጠበ) |
| ዘይበልዖ | 1 | say! | fold → Dillmann stem | folded spelling ዘይበልኦ resolves in Dillmann entry n3760 (በል) |
| ማዕስ | 1 | hide, skin | fold → Dillmann stem | proven-fold match to Dillmann headword ማእስ, entry n1416 |
| ወእምዕደ | 1 | to snatch away | fold → Dillmann stem | folded spelling ወእምእደ resolves in Dillmann entry n1186 (መሠጠ) |
| ውሥጥ | 1 | inside, interior | fold → Dillmann stem | folded spelling ውስጥ resolves in Dillmann entry n6596 (ውስጥ) |
| ወግባዕ | 1 | to gather | fold → Dillmann stem | folded spelling ወግባእ resolves in Dillmann entry n8455 (ገብአ) |
| አጥፍዕክሙ | 1 | to extinguish | fold → Dillmann stem | folded spelling አጥፍእክሙ resolves in Dillmann entry n9070 (አጥፍአ) |
| ወተዓበይክሙ | 1 | to oppose one another | fold → Dillmann stem | folded spelling ወተኣበይክሙ resolves in Dillmann entry n5649 (ተኣበየ) |
| ወበሠርክ | 1 | prayer | fold → Dillmann stem | folded spelling ወበሰርክ resolves in Dillmann entry n9180 (ጸሎት) |
| ነፍሐ | 1 | to blow | fold → Dillmann stem | proven-fold match to Dillmann headword ነፍኀ, entry n5347 |
| ጊዜሑ | 1 | time | fold → glossed form | recorded fold_canon target ጊዜሁ now resolves: live gloss of ጊዜሁ (route segmentation) |
| አዕፁቀ | 1 | branch | fold → glossed form | proven-fold spelling variant of glossed አዕጹቀ; gloss carries over mechanically |
| ምርዓተ | 1 | subst. ut videtur: visus , acies oculorum, ምሑጽ፡ በምርኣየ፡ አዕይንቲከ፡ ወኢትሬኢ፡ Deut. 28,34 (divergi | fold → glossed form | proven-fold spelling variant of glossed ምርኣተ; gloss carries over mechanically |
| ኅምዘ | 1 | wrath | fold → glossed form | proven-fold spelling variant of glossed ሕምዘ; gloss carries over mechanically |
| ሣሕወ | 1 | scattering | fold → glossed form | proven-fold spelling variant of glossed ሳሕወ; gloss carries over mechanically |
| ዕክለ | 1 | food | fold → glossed form | proven-fold spelling variant of glossed እክለ; gloss carries over mechanically |
| ሞፃሕቶሙ | 1 | their libation | fold → glossed form | proven-fold spelling variant of glossed ሞጻሕቶሙ; gloss carries over mechanically |
| ዕሙነ | 1 | faithful | fold → glossed form | proven-fold spelling variant of glossed እሙነ; gloss carries over mechanically |
| በዕደ | 1 | hand | fold → glossed form | proven-fold spelling variant of glossed በእደ; gloss carries over mechanically |
| ሕየንተ | 1 | instead of | fold → glossed form | recorded fold_canon target ህየንተ resolves in the enlarged sweep (fixpoint) |

### Unique segmentation onto an attested stem (proven affixes only) — 172 forms / 562 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| ለእለ | 54 | to those who | unique segmentation | recorded segmentation target እለ resolves in the enlarged sweep (fixpoint) |
| ወእለ | 29 | and those who | unique segmentation | recorded segmentation target እለ resolves in the enlarged sweep (fixpoint) |
| እምእደ | 19 | from hand | unique segmentation | unique segmentation እም+እደ |
| ላዕሌሆሙ | 19 | over them | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| ለደቂቀ | 18 | to children | unique segmentation | unique segmentation ለ+ደቂቀ |
| ዘኵሎ | 18 | all of it | unique segmentation | recorded segmentation target ኵሎ resolves in the enlarged sweep (fixpoint) |
| ላዕሌሃ | 14 | over her | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| ላዕሌክሙ | 14 | over you (pl.) | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| በእደ | 13 | in hand | unique segmentation | unique segmentation በ+እደ |
| ለዓለመ | 10 | to world, age | unique segmentation | unique segmentation ለ+ዓለመ |
| ምስሌሁ | 10 | with him | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| በፍኖተ | 9 | in way | unique segmentation | unique segmentation በ+ፍኖተ |
| እም | 9 | if | unique segmentation | unique segmentation እመ |
| በግብረ | 9 | in work, deed | unique segmentation | unique segmentation በ+ግብረ |
| ምስሌሆሙ | 9 | with them | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| ላዕሌሁ | 9 | over him | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| ወእንስሳ | 9 | beast, cattle | unique segmentation | recorded segmentation target እንስሳ resolves in the enlarged sweep (fixpoint) |
| በዕለተ | 7 | in time | unique segmentation | unique segmentation በ+ዕለተ |
| እምደቂቀ | 7 | from children | unique segmentation | unique segmentation እም+ደቂቀ |
| በትዕቢተ | 7 | in pride | unique segmentation | unique segmentation በ+ትዕቢተ |
| ወፈድፋደ | 7 | and excess, surplus | unique segmentation | unique segmentation ወ+ፈድፋደ |
| ምስሌየ | 7 | with me | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| ምስሌከ | 7 | with you | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| ወዘሰ | 6 | and that which withers | unique segmentation | unique segmentation ወ+ዘሰ — segmentation ወ + stem body-attested under n7148 ዐብረ (to dry up, wither); unique parse |
| ለትውልደ | 6 | to generation | unique segmentation | unique segmentation ለ+ትውልደ |
| ወፍኖተ | 6 | and way | unique segmentation | unique segmentation ወ+ፍኖተ |
| ላዕሌከ | 6 | over you | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| እምእለ | 5 | from those who | unique segmentation | recorded segmentation target እለ resolves in the enlarged sweep (fixpoint) |
| እንስሳሆሙ | 5 | beast, cattle | unique segmentation | recorded segmentation target እንስሳ resolves in the enlarged sweep (fixpoint) |
| ወመንግሥተ | 4 | and kingdom | unique segmentation | unique segmentation ወ+መንግሥተ |
| እምፍኖተ | 4 | from way | unique segmentation | unique segmentation እም+ፍኖተ |
| በማየ | 4 | in water | unique segmentation | unique segmentation በ+ማየ |
| በጠለ | 4 | to be wet (with dew) | unique segmentation | unique segmentation በ+ጠለ |
| ወምድረ | 4 | and earth | unique segmentation | unique segmentation ወ+ምድረ |
| በመንግሥተ | 4 | in kingdom | unique segmentation | unique segmentation በ+መንግሥተ |
| ወባሕረ | 4 | and sea | unique segmentation | unique segmentation ወ+ባሕረ |
| ወደቂቀ | 4 | and children | unique segmentation | unique segmentation ወ+ደቂቀ |
| ምስሌክሙ | 4 | with you (pl.) | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| ላህያት | 3 | beautiful (fem. pl.) | unique segmentation | recorded segmentation target ላህያተ now resolves: live gloss of ላህያተ (route kit_ruling) |
| ታሕቲት | 3 | the lower (fs) | unique segmentation | recorded segmentation target ታሕቲተ now resolves: live gloss of ታሕቲተ (route kit_ruling) |
| በትእዛዘ | 3 | in command | unique segmentation | unique segmentation በ+ትእዛዘ |
| ወሣዕረ | 3 | and waterskin | unique segmentation | unique segmentation ወ+ሣዕረ |
| ለፍኖተ | 3 | to way | unique segmentation | unique segmentation ለ+ፍኖተ |
| ወግብረ | 3 | and work, deed | unique segmentation | unique segmentation ወ+ግብረ |
| ወመዓረ | 3 | and honey | unique segmentation | unique segmentation ወ+መዓረ |
| ወጣዖተ | 3 | and idol | unique segmentation | unique segmentation ወ+ጣዖተ |
| ለከኒ | 3 | to you (m.) | unique segmentation | recorded segmentation target ለከ resolves in the enlarged sweep (fixpoint) |
| በፍሥሐ | 2 | seated | unique segmentation | recorded segmentation target ፍሥሐ now resolves: live gloss of ፍሥሐ (route fold_canon) |
| መንግሥተከ | 2 | your kingdom | unique segmentation | unique segmentation መንግሥተ+ከ |
| ፀረከ | 2 | your hawk | unique segmentation | unique segmentation ፀረ+ከ |
| ይምህሮሙ | 2 | he teaches them | unique segmentation | unique segmentation ይ+ምህሮ+ሙ |
| ወዕለተ | 2 | and time | unique segmentation | unique segmentation ወ+ዕለተ |
| ለሀገረ | 2 | to city | unique segmentation | unique segmentation ለ+ሀገረ |
| በብሔረ | 2 | in land, region | unique segmentation | unique segmentation በ+ብሔረ |
| እምስብሐተ | 2 | from praise | unique segmentation | unique segmentation እም+ስብሐተ |
| ዘመጠነ | 2 | measure | unique segmentation | unique segmentation ዘ+መጠነ |
| እምከርሠ | 2 | from belly | unique segmentation | unique segmentation እም+ከርሠ |
| አየር | 2 | to make crawl up | unique segmentation | unique segmentation አየረ |
| ወኢይምህሩ | 2 | to teach | unique segmentation | unique segmentation ወ+ኢ+ይምህሩ |
| እምገነተ | 2 | from garden, paradise | unique segmentation | unique segmentation እም+ገነተ |
| ወመንፈሰ | 2 | and spirit | unique segmentation | unique segmentation ወ+መንፈሰ |
| እምዕፀ | 2 | from tree, wood | unique segmentation | unique segmentation እም+ዕፀ |
| ወማኅደረ | 2 | and dwelling | unique segmentation | unique segmentation ወ+ማኅደረ |
| ወትእዛዘ | 2 | and command | unique segmentation | unique segmentation ወ+ትእዛዘ |
| እምግብረ | 2 | from work, deed | unique segmentation | unique segmentation እም+ግብረ |
| በፍትወተ | 2 | in desire | unique segmentation | unique segmentation በ+ፍትወተ |
| ወኅብስተ | 2 | and bread | unique segmentation | unique segmentation ወ+ኅብስተ |
| ለገጸ | 2 | to face | unique segmentation | unique segmentation ለ+ገጸ |
| በመትሕተ | 2 | in lower part | unique segmentation | unique segmentation በ+መትሕተ |
| ምርዓት | 2 | subst. ut videtur: visus , acies oculorum, ምሑጽ፡ በምርኣየ፡ አዕይንቲከ፡ ወኢትሬኢ፡ Deut. 28,34 (divergi | unique segmentation | unique segmentation ምርዓተ |
| ምስሌኪ | 2 | with you (f.) | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| ላዕሌነ | 2 | over us | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| ወለሊከ | 2 | yourself | unique segmentation | recorded segmentation target ለሊከ resolves in the enlarged sweep (fixpoint) |
| ዘይመውዕዎ | 1 | to overcome | unique segmentation | recorded segmentation target ይመውዕ now resolves: live gloss of ይመውዕ (route fold_canon) |
| አሊለክሙ | 1 | Split-word artifact: አክ + ሊለ = አክሊለ, 'crown' (Dillmann n5991) | unique segmentation | recorded segmentation target ሊለ now resolves: live gloss of ሊለ (route kit_ruling_artifact) |
| ለሰብአ | 1 | to make sevenfold | unique segmentation | recorded segmentation target ሰብአ now resolves: live gloss of ሰብአ (route fold_dillmann) |
| ዓሠር | 1 | track, course | unique segmentation | recorded segmentation target ዓሠረ now resolves: live gloss of ዓሠረ (route kit_ruling) |
| ወዘኢይሰግድ | 1 | to embrace | unique segmentation | recorded segmentation target ኢይሰግድ now resolves: live gloss of ኢይሰግድ (route segmentation) |
| ቢትክሙ | 1 | your (pl.) house | unique segmentation | recorded segmentation target ቢት now resolves: live gloss of ቢት (route segmentation) |
| ለነገሥተ | 1 | non-Arabs | unique segmentation | recorded segmentation target ነገሥተ now resolves: live gloss of ነገሥተ (route fold_canon) |
| ወነፋሰ | 1 | and wind | unique segmentation | unique segmentation ወ+ነፋሰ |
| ለእግዚአብ | 1 | to ARTIFACT — rejoin | unique segmentation | unique segmentation ለ+እግዚአብ |
| ዘኢበቈለ | 1 | which did not sprout | unique segmentation | unique segmentation ዘ+ኢ+በቈለ |
| ዘምድረ | 1 | earth | unique segmentation | unique segmentation ዘ+ምድረ |
| ለብሔረ | 1 | to land, region | unique segmentation | unique segmentation ለ+ብሔረ |
| ረሰይ | 1 | to put | unique segmentation | unique segmentation ረሰየ |
| እንዝ | 1 | while | unique segmentation | unique segmentation እንዘ |
| ዘጽርሐ | 1 | tower | unique segmentation | unique segmentation ዘ+ጽርሐ |
| ወበኵረ | 1 | and firstborn | unique segmentation | unique segmentation ወ+በኵረ |
| እምውሉደ | 1 | from children | unique segmentation | unique segmentation እም+ውሉደ |
| እምትዕይንተ | 1 | from camp | unique segmentation | unique segmentation እም+ትዕይንተ |
| በበረከተ | 1 | in blessing | unique segmentation | unique segmentation በ+በረከተ |
| ወትትሜካህ | 1 | and you boast/glory | unique segmentation | unique segmentation ወ+ትትሜካህ |
| ወሞዓባውያን | 1 | and Moabite | unique segmentation | unique segmentation ወ+ሞዓባውያን |
| በጽፍረ | 1 | in nail, claw | unique segmentation | unique segmentation በ+ጽፍረ |
| ሥልጣናት | 1 | powers, authorities | unique segmentation | unique segmentation ሥልጣናተ |
| ወማየ | 1 | and water | unique segmentation | unique segmentation ወ+ማየ |
| ወአነደ | 1 | and flame | unique segmentation | unique segmentation ወ+አ+ነደ |
| በአምሳለ | 1 | in likeness | unique segmentation | unique segmentation በ+አምሳለ |
| ዘስመ | 1 | name | unique segmentation | unique segmentation ዘ+ስመ |
| ቤት | 1 | to spend the night | unique segmentation | unique segmentation ቤተ |
| ሰገም | 1 | to shut, close | unique segmentation | unique segmentation ሰገመ |
| እምብእሲተ | 1 | from woman | unique segmentation | unique segmentation እም+ብእሲተ |
| አፍቀር | 1 | to love | unique segmentation | unique segmentation አፍቀረ |
| ወሕይወተ | 1 | and life | unique segmentation | unique segmentation ወ+ሕይወተ |
| በምግባረ | 1 | in deeds | unique segmentation | unique segmentation በ+ምግባረ |
| ኢይበቍዓክሙ | 1 | uncircumcised | unique segmentation | unique segmentation ኢይበቍዓከ+ሙ |
| ወክሡተኒ | 1 | and uncovered also | unique segmentation | unique segmentation ወ+ክሡተ+ኒ |
| ለምድረ | 1 | to earth | unique segmentation | unique segmentation ለ+ምድረ |
| ወቀምሖሙኒ | 1 | and their grain also | unique segmentation | unique segmentation ወ+ቀምሖ+ሙ+ኒ |
| ኢይፈርዩ | 1 | they do not bear fruit | unique segmentation | unique segmentation ኢ+ይፈርዩ |
| ወዓሠረከ | 1 | and your track, course | unique segmentation | unique segmentation ወ+ዓሠረ+ከ |
| እምሕዝበ | 1 | from people | unique segmentation | unique segmentation እም+ሕዝበ |
| ወአግባዕከ | 1 | to gather | unique segmentation | unique segmentation ወ+አ+ግባዕ+ከ |
| ወስብሐተ | 1 | and praise | unique segmentation | unique segmentation ወ+ስብሐተ |
| ትእዛዘከ | 1 | your command | unique segmentation | unique segmentation ትእዛዘ+ከ |
| የሃቦሙ | 1 | that he give him | unique segmentation | unique segmentation የሃቦ+ሙ |
| ወምግባረ | 1 | and deeds | unique segmentation | unique segmentation ወ+ምግባረ |
| ዘይምህሮ | 1 | which teaches | unique segmentation | unique segmentation ዘ+ይ+ምህሮ |
| ወያጌብሮሙ | 1 | and he prepares (for) them | unique segmentation | unique segmentation ወ+ያጌብሮሙ |
| ለሕገ | 1 | to law | unique segmentation | unique segmentation ለ+ሕገ |
| ወዝሙተ | 1 | and fornication | unique segmentation | unique segmentation ወ+ዝሙተ |
| ፍትሐየ | 1 | my judgment | unique segmentation | unique segmentation ፍትሐ+የ |
| በሞፃሕቶሙ | 1 | in their libation | unique segmentation | unique segmentation በ+ሞፃሕቶሙ |
| እምባሕረ | 1 | from sea | unique segmentation | unique segmentation እም+ባሕረ |
| ወምርዓተ | 1 | and subst. ut videtur: visus , acies oculorum, ምሑጽ፡ በምርኣየ፡ አዕይንቲከ፡ ወኢትሬኢ፡ Deut. 28,34 (divergi | unique segmentation | unique segmentation ወ+ምርዓተ |
| በዕፀ | 1 | in tree, wood | unique segmentation | unique segmentation በ+ዕፀ |
| ለውሉደ | 1 | to children | unique segmentation | unique segmentation ለ+ውሉደ |
| ውዱቃን | 1 | withered | unique segmentation | unique segmentation ውዱቃነ |
| ወገብዓ | 1 | and he returned | unique segmentation | unique segmentation ወ+ገብዓ |
| ተግባረከ | 1 | your work, creature | unique segmentation | unique segmentation ተግባረ+ከ |
| ሕዝበከ | 1 | your people | unique segmentation | unique segmentation ሕዝበ+ከ |
| ለግብረ | 1 | to work, deed | unique segmentation | unique segmentation ለ+ግብረ |
| ወሕገ | 1 | and law | unique segmentation | unique segmentation ወ+ሕገ |
| ወዘልፈ | 1 | and perpetuity | unique segmentation | unique segmentation ወ+ዘልፈ |
| ወትዕቢተ | 1 | and pride | unique segmentation | unique segmentation ወ+ትዕቢተ |
| በሐሰተ | 1 | in falsehood | unique segmentation | unique segmentation በ+ሐሰተ |
| ምግባረኪ | 1 | your deeds | unique segmentation | unique segmentation ምግባረ+ኪ |
| በነፋሰ | 1 | in wind | unique segmentation | unique segmentation በ+ነፋሰ |
| እምነፋሰ | 1 | from wind | unique segmentation | unique segmentation እም+ነፋሰ |
| ወቀላየ | 1 | and depth | unique segmentation | unique segmentation ወ+ቀላየ |
| ባዕደኒ | 1 | another also | unique segmentation | unique segmentation ባዕደ+ኒ |
| ለእግዚአ | 1 | to lord | unique segmentation | unique segmentation ለ+እግዚአ |
| እምልብሶሙ | 1 | from clothing | unique segmentation | unique segmentation እም+ልብሶ+ሙ |
| እምፍጥረተ | 1 | from creation | unique segmentation | unique segmentation እም+ፍጥረተ |
| ሐርከ | 1 | you went | unique segmentation | unique segmentation ሐረ+ከ |
| ወለውለደ | 1 | and to the children of men | unique segmentation | unique segmentation ወ+ለውለደ |
| በመጽሐፈ | 1 | in book | unique segmentation | unique segmentation በ+መጽሐፈ |
| በስሕተተ | 1 | in error | unique segmentation | unique segmentation በ+ስሕተተ |
| ፍኖተከ | 1 | your way | unique segmentation | unique segmentation ፍኖተ+ከ |
| መምህረከ | 1 | your teacher | unique segmentation | unique segmentation መምህረ+ከ |
| ከማየ | 1 | water | unique segmentation | unique segmentation ከ+ማየ |
| ወዕፀ | 1 | and tree, wood | unique segmentation | unique segmentation ወ+ዕፀ |
| በጥብጣቢ | 1 | in subst. , m. et fem. , scutica , lorum , flagellum : sumsit ጥብጣቤ፡ ሐብል፡ in manum Sx. Sen. 27 | unique segmentation | unique segmentation በ+ጥብጣቢ |
| ወክውሉ | 1 | and all (of it) | unique segmentation | unique segmentation ወ+ክውሉ |
| ወጣዕመ | 1 | and taste | unique segmentation | unique segmentation ወ+ጣዕመ |
| ወፍትሐ | 1 | and judgment | unique segmentation | unique segmentation ወ+ፍትሐ |
| በመንፈሰ | 1 | in spirit | unique segmentation | unique segmentation በ+መንፈሰ |
| ወሕማመ | 1 | and sickness | unique segmentation | unique segmentation ወ+ሕማመ |
| መንሱት | 1 | temptation | unique segmentation | unique segmentation መንሱተ |
| ምስሌሃ | 1 | with her | unique segmentation | ምስለ joins pronominal suffixes on the form ምስሌ- (Dillmann n1270: c. pron. suff. ምስሌየ, ምስሌከ caet.; gramm. § 167,3); the suffix is proven |
| ላዕሌየ | 1 | over me | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| ላዕሌኪ | 1 | over you (f.) | unique segmentation | ላዕለ joins pronominal suffixes per ê (Dillmann n416: pron. suffixa per ê sibi subjungit, ut ላዕሌየ, ላዕሌከ caet.; gramm. § 167,3); the suffix is proven |
| በእለ | 1 | among those who | unique segmentation | recorded segmentation target እለ resolves in the enlarged sweep (fixpoint) |
| ለእንስሳ | 1 | beast, cattle | unique segmentation | recorded segmentation target እንስሳ resolves in the enlarged sweep (fixpoint) |
| ተስፋሁ | 1 | hope | unique segmentation | recorded segmentation target ተስፋ resolves in the enlarged sweep (fixpoint) |
| ላቲኒ | 1 | to her | unique segmentation | recorded segmentation target ላቲ resolves in the enlarged sweep (fixpoint) |
| ለሊተ | 1 | to me | unique segmentation | recorded segmentation target ሊተ resolves in the enlarged sweep (fixpoint) |
| ወለሊሆሙ | 1 | themselves | unique segmentation | recorded segmentation target ለሊሆሙ resolves in the enlarged sweep (fixpoint) |
| ዘሊተ | 1 | to me | unique segmentation | recorded segmentation target ሊተ resolves in the enlarged sweep (fixpoint) |
| ነዋሃ | 1 | behold! | unique segmentation | recorded segmentation target ነዋ resolves in the enlarged sweep (fixpoint) |
| ወኢእለ | 1 | and those who do not | unique segmentation | recorded segmentation target እለ resolves in the enlarged sweep (fixpoint) |

### Recorded-target resolutions (builder/Kit chains completed by this sweep) — 10 forms / 16 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| ወዘአመ | 4 | when | recorded stem | recorded canon_stem target ዘአመ now resolves: live gloss of ዘአመ (route segmentation) |
| ወበትዕቢተ | 3 | pride | recorded stem | recorded canon_stem target በትዕቢተ resolves in the enlarged sweep (fixpoint) |
| አዘዘኪ | 2 | to command | recorded stem | recorded canon_stem target አዘዘ resolves in the enlarged sweep (fixpoint) |
| በዘዚአሁ | 1 | his | recorded stem | recorded canon_stem target ዘዚአሁ now resolves: live gloss of ዘዚአሁ (route segmentation) |
| እምፍሬሃ | 1 | fruit | recorded stem | recorded canon_stem target ፍሬሃ now resolves: live gloss of ፍሬሃ (route segmentation) |
| ወፍኖተከ | 1 | way | recorded stem | recorded canon_stem target ፍኖተከ resolves in the enlarged sweep (fixpoint) |
| ወትእዛዘከ | 1 | command | recorded stem | recorded canon_stem target ትእዛዘከ resolves in the enlarged sweep (fixpoint) |
| ፃዖተ | 1 | idol | Kit-ruling variant | recorded kit_ruling_variant target ጣዖተ resolves in the enlarged sweep (fixpoint) |
| ወጠዖተ | 1 | idol | Kit-ruling variant | recorded kit_ruling_variant target ወጣዖተ resolves in the enlarged sweep (fixpoint) |
| ዘበትእዛዘ | 1 | command | recorded stem | recorded canon_stem target በትእዛዘ resolves in the enlarged sweep (fixpoint) |

### Split-word artifacts (wordlist-pass fragments) — 6 forms / 7 tokens

| form | tok | proposed gloss | route | evidence |
|---|---:|---|---|---|
| ኦሙ | 2 | split-word artifact — tail fragment: object suffix -ኦሙ 'them' (ያነሥኦሙ 'he lifts them up') | split-word artifact | pass-recorded split fragment; at every occurrence the neighbouring token rejoins it into an attested form (see gloss text), which fixes the identification mechanically |
| ንክሙ | 1 | split-word artifact — rejoins ወይከው as ወይከውንክሙ 'and it shall be to you (pl.)' | split-word artifact | wordlist-pass concatenation ወይከው + ንክሙ = ወይከውንክሙ; the formal parse ን+ክሙ is rejected — a pronoun cannot carry the 1cp verbal prefix ን- |
| ሪሆሙ | 1 | split-word artifact — rejoins ምግባ as ምግባሪሆሙ 'their deeds' | split-word artifact | pass-recorded split fragment; at every occurrence the neighbouring token rejoins it into an attested form (see gloss text), which fixes the identification mechanically |
| እግ | 1 | split-word artifact — rejoins as እግዚአብሔር 'the Lord God' | split-word artifact | pass-recorded split fragment; at every occurrence the neighbouring token rejoins it into an attested form (see gloss text), which fixes the identification mechanically |
| ለእግ | 1 | split-word artifact — rejoins as ለእግዚአብሔር 'to the Lord God' | split-word artifact | pass-recorded split fragment; at every occurrence the neighbouring token rejoins it into an attested form (see gloss text), which fixes the identification mechanically |
| ዖሙ | 1 | split-word artifact (ዐ-spelling) — tail fragment -ኦሙ 'them', as in ያነሥኦሙ | split-word artifact | proven-fold variant of glossed ኦሙ (fixpoint) |

**HIGH total: 481 forms / 2139 tokens.**

---

## §2 — Adjacency-backlog verdicts (batches 12–17)

| form | tok | verdict | gloss / candidate | evidence or gap |
|---|---:|---|---|---|
| ሎሙ | 81 | HIGH | 'to them' | listed in the ለ paradigm, Dillmann n144 ('c. pron. suff. … ሎሙ, ሎን') |
| ሎቱ | 24 | HIGH | 'to him' | listed in the ለ paradigm, n144 (ሎቱ) |
| ላዕሌሆሙ | 19 | HIGH | 'over them' | n416 prescribes the pre-suffixal ê-form (ላዕሌየ, ላዕሌከ caet.) — this answers batch 16's open gap: the junction is the entry's own ê-rule, not guttural deletion |
| ኵሎሙ | 10 | HIGH | 'all of them' | Pl. m. of ኵል presented in n5982; the form occurs in that entry's body |
| ለኵሎሙ | 7 | MEDIUM (top of band) | 'all of them' | segmentation not unique: ለኵሎ is also an attested stem, so ለ+ኵሎ+ሙ competes with ለ+ኵሎሙ; batch 14 identified the rejoined string, but the 7 standalone tokens were never ruled |
| አምሳለ | 7 | HIGH | 'likeness of' | construct of አምሳል, cited in the stem's own entry n1269 |
| ውሉደ | 3 | HIGH | 'children of' | construct of ውሉድ, cited in n6435 ("ውሉደ ልዑል", Sir 4:10) |
| ለውሉደ | 1 | HIGH | 'to the children of' | unique segmentation ለ + ውሉደ (the construct above) |
| ላህያት | 3 | HIGH | 'beautiful (fem. pl.)' | n212 attests the fem. pl. ላሕያት; the corpus spelling sits under the proven ሐ→ሀ fold; construct ruled batch 16 |
| አክሊለ | 2 | HIGH | 'crown of' | construct of አክሊል, cited in n5991 ("አክሊለ ርእስነ", Thren 5:16) |
| ወሌዋውያኒሆሙ | 1 | MEDIUM (top of band) | 'and their Levites' | direct parse is one proven prefix onto Kit-ruled ሌዋውያኒሆሙ, but a competing formal parse exists onto attested-but-unglossed stem ሌዋውያ via an enclitic stacking (-ኒ under -ሆሙ) the proven inventory never otherwise produces |
| ሌዋውያን | 1 | HIGH | 'Levites' | n404 presents "Pl. ሌዋውያን … Levitae" in the ለዊ entry itself |
| ወጸሐፍቲሆሙ | 1 | MEDIUM | 'and their scribes' | stem ጸሐፍቲ attested nowhere in Dillmann — no headword, no body token; even singular ጸሐፊ has no headword (only the verb ጸሐፈ, n9214) |
| አንስተ | 4 | MEDIUM (top of band) | 'women' | construct of አንስት (n5721, itself glossed) is not cited in the stem's own entry; the -ተ construct is exceptionless for -ት feminines, but this form's attestation under its lexeme is missing; a plural-variant analysis is also possible |

---

## §3 — The medium list

Each form has a candidate but a named gap blocks HIGH. Classes: homograph forks; individual cases; split-word artifacts whose rejoin is attested but unglossed; constructs not cited in the stem's entry; competing parses; the widened-attestation class; and the recorded-target classes (the builder or a Kit ruling already recorded an analysis whose target is itself unglossed — these resolve automatically if the target is ever glossed).

### Homograph forks — 32 forms

| form | tok | candidate | the exact gap |
|---|---:|---|---|
| ኀበ | 103 | 'to, toward, at' (praep., n4532) / 'where, when' (rel. adv., n4534) | two full, independent Dillmann entries; the lexicon does not subordinate either — a per-occurrence decision is needed |
| እንተ | 46 | relative fem. 'which, who' (under ዘ, nn7441/7442) / preposition 'concerning, for' (n5741) | two full entries; the form is glossed nowhere live, and the entries do not decide between the uses |
| አዳም | 25 | the name 'Adam' (n5879) / adjective 'pleasant, lovely' (n5886) | two full entries — proper name vs common adjective; per-occurrence decision |
| ኦ | 4 | letter-name 'ω' (n5373) / interjection 'o! ah!' (n5374) | two full entries |
| ንዋይ | 3 | 'vessel, goods, possessions' (n5083) / 'unit of mass (20 shekels)' (supplement n12668) | two full entries |
| ተካየደ | 3 | 'to trample one another' (n6344) / 'to covenant, testify mutually' (n6353) | two full entries |
| ሊባኖስ | 3 | 'frankincense; the frankincense tree' (n299) / 'Lebanon; a monk' (supplement n10195) | two full entries |
| መካን | 2 | 'barren (fem.)' (n1457) / 'place' (n6296) | two full entries (n1458 is a bare pointer to n1457 and does not break the tie) |
| ቅኔ | 2 | 'chant, song' (n3516) / 'service, servitude' (n3522) | two full entries |
| በጽሐ | 2 | I,1 'to arrive, reach' (n4190) / I,2 'to convict, transfer blame' (n4191) | two full verb entries |
| ኑዛዜ | 2 | headword homograph: entries ['12361', '5121'] (ኑዛዜ n12361; ኑዛዜ n5121) — lexicon structure does not decide; body attestation under 4 different lexemes (ኑዛዜ, አህየየ, አሠኀተ, ጾታ) — not unique | multiple full headword entries; lexicon structure does not decide |
| አብ | 2 | headword homograph: entries ['5601', '5606'] (አብ n5601; አብ n5606) — lexicon structure does not decide; body attestation under 80 different lexemes (ሀልዎ, ሃይማኖት, ህላዌ, ለከፈ, ሊቅ, ሐዊ, መሃኪ, መልከኛ, መልክእ, መርዓዊ, | multiple full headword entries; lexicon structure does not decide |
| በለዓም | 2 | headword homograph: entries ['10514', '11366'] (በለዓም n10514; በለዓም n11366) — lexicon structure does not decide; body attestation under 3 different lexemes (ለሖሳስ, በለዓም, በዐል) — not unique | multiple full headword entries; lexicon structure does not decide |
| ሐመር | 1 | 'ship' (n559) / 'red berry' (n560) / bound form of ሐመረ 'to carry' | three-way fork: two headword entries plus a bound-form parse; no mechanical decision |
| ለለ | 1 | reduplicated preposition 'to each' (n145) / pronoun element of ለለ- 'self' (n180) | two entries both formally available |
| እስኩ | 1 | headword homograph: entries ['2916', '5574'] (እስኩ n2916; እስኩ n5574) — lexicon structure does not decide; body attestation under 9 different lexemes (ተሀከየ, ተደርዐ, አሥኃቲ, አስተኳነነ, እስኩ, ወሰደ, ጠበ, ፈተነ, ፈትሐ) — | multiple full headword entries; lexicon structure does not decide |
| ሰአለ | 1 | headword homograph: entries ['2856', '2857', '2858'] (ሰአለ n2856; ሰአለ n2857; ሰአለ n2858) — lexicon structure does not decide; body attestation under 6 different lexemes (ሐንፈጸ, ሠዐለ, ሰንአለ, ሰአለ, ሰዐለ, ዘርዘረ) | multiple full headword entries; lexicon structure does not decide |
| ሃይማኖት | 1 | headword homograph: entries ['5483', '79'] (ሃይማኖት n5483; ሃይማኖት n79) — lexicon structure does not decide; body attestation under 97 different lexemes (ሃይማኖት, ልሳን, ልብ, ሐሳብ, ሐዋርያ, ሐዲስ, ሕግ, ሕጸት, ሕጸጽ, ሕጹጽ, | multiple full headword entries; lexicon structure does not decide |
| ነጸረ | 1 | headword homograph: entries ['5281', '5289'] (ነጸረ n5281; ነጸረ n5289) — lexicon structure does not decide; body attestation under 9 different lexemes (ለፌ, ላዕለ, ምጥው, ርእየ, ሶበ, ነጸረ, ነፀረ, ወድአ, ዖቀ) — not uni | multiple full headword entries; lexicon structure does not decide |
| መንበር | 1 | headword homograph: entries ['11826', '4931'] (መንበር n11826; መንበር n4931) — lexicon structure does not decide; body attestation under 17 different lexemes (ልዑል, ሐዋርያዊ, መንበር, ምንባር, ምጡቅ, በዓል, ብሩህ, ብሮት, ተዐ | multiple full headword entries; lexicon structure does not decide |
| በከየ | 1 | headword homograph: entries ['4035', '4042'] (በከየ n4035; በከየ n4042) — lexicon structure does not decide; body attestation under 9 different lexemes (ላዕለ, ሰዐት, በከየ, በክ, ብካይ, ተዛወገ, ትልም, አብከየ, ዲበ) — not  | multiple full headword entries; lexicon structure does not decide |
| ፍጹም | 1 | headword homograph: entries ['10123', '10134'] (ፍጹም n10123; ፍጹም n10134) — lexicon structure does not decide; body attestation under 11 different lexemes (ሀለወ, ላሕይ, መምለኪ, ማእከልና, ምክር, ሥምረት, ስምዕ, አባል, ወጣ | multiple full headword entries; lexicon structure does not decide |
| ነስሐ | 1 | headword homograph: entries ['4820', '4821'] (ነስሐ n4820; ነስሐ n4821) — lexicon structure does not decide; body attestation under 7 different lexemes (ቦአ, ተመይጠ, ነስሐ, ንስሓ, እስመ, ዘ, ፍጹም) — not unique | multiple full headword entries; lexicon structure does not decide |
| ጠሊ | 1 | headword homograph: entries ['8757', '8780'] (ጠሊ n8757; ጠሊ n8780) — lexicon structure does not decide; body attestation under 13 different lexemes (ሐርጌ, መቍዐል, ማሕስዕ, ሰራሬ, ቅብእ, ተመሰለ, እጕል, ዘብሐ, ዘብድ, ዘውግ, | multiple full headword entries; lexicon structure does not decide |
| አ | 1 | headword homograph: entries ['5369', '5370', '5371'] (አ n5369; አ n5370; አ n5371) — lexicon structure does not decide; body attestation under 13 different lexemes (መስቴማ, ሠዐለ, ቈልመመ, አ, አስፋሬዳ, አነዳ, አኮ, አ | multiple full headword entries; lexicon structure does not decide |
| ሲሳይ | 1 | headword homograph: entries ['10407', '3017'] (ሲሳይ n10407; ሲሳይ n3017) — lexicon structure does not decide; body attestation under 8 different lexemes (ለለ, ማኅደር, ሲሳይ, ተኀጥአ, አሰርጋዊ, እንበለ, ዐራዝ, ዕለት) — not | multiple full headword entries; lexicon structure does not decide |
| ስሕተ | 1 | headword homograph: entries ['2490', '2491'] (ስሕተ n2490; ስሕተ n2491) — lexicon structure does not decide; body attestation under 4 different lexemes (ሥኅተ, ስሕተ, ባሻ, ኀጥአ) — not unique | multiple full headword entries; lexicon structure does not decide |
| አሞን | 1 | headword homograph: entries ['10704', '10705'] (አሞን n10704; አሞን n10705) — lexicon structure does not decide; body attestation under 3 different lexemes (አሞን, አኅለቀ, ዐሞን) — not unique | multiple full headword entries; lexicon structure does not decide |
| ነነዌ | 1 | headword homograph: entries ['10665', '4995'] (ነነዌ n10665; ነነዌ n4995) — lexicon structure does not decide; body attestation under 3 different lexemes (ተገፍትአ, ነነዌ, አእተወ) — not unique | multiple full headword entries; lexicon structure does not decide |
| ተርሴስ | 1 | headword homograph: entries ['10591', '4256'] (ተርሴስ n10591; ተርሴስ n4256) — lexicon structure does not decide; body attestation under 5 different lexemes (ሐመር, ማዕረብት, ቀደመ, ተርሴስ, ነገደ) — not unique | multiple full headword entries; lexicon structure does not decide |
| ጣቃ | 1 | headword homograph: entries ['8837', '8855', '8979'] (ጣቃ n8837; ጣቃ n8855; ጣቃ n8979) — lexicon structure does not decide; body attestations all under headword ጣቃ but its entry unresolved | multiple full headword entries; lexicon structure does not decide |
| ተቀንየ | 1 | headword homograph: entries ['3515', '3520'] (ተቀንየ n3515; ተቀንየ n3520) — lexicon structure does not decide; body attestation under 5 different lexemes (ህየንተ, ተቀንየ, አብጥሊስ, ውኁድ, ገነየ) — not unique | multiple full headword entries; lexicon structure does not decide |

### Individual cases — 8 forms

| form | tok | candidate | the exact gap |
|---|---:|---|---|
| ለኵሎሙ | 7 | 'all of them' (ለ + ኵሎሙ, as ruled in batch 14 for the rejoined string) | segmentation is not unique: ለኵሎ is also an attested stem, so ለ + ኵሎ + ሙ competes with ለ + ኵሎሙ; the 7 standalone tokens were never ruled |
| አንስተ | 4 | 'women' (construct of አንስት, n5721) | the construct አንስተ is not cited in the stem's own entry; the -ተ construct is exceptionless for -ት feminines, but this form's attestation under its lexeme is missing (a plural-variant analysis is also possible) |
| ይምላዕ | 2 | 'he/it fills' (verb መልአ 'to fill') | the form's ዕ-spelling of the root's third radical is not one of the proven folds; the only mechanically reachable stem is ምላዕ 'incursion' (supplement noun), the wrong sense — contexts (1M 5:1; 3M 4:11) demand the verb |
| ወሌዋውያኒሆሙ | 1 | 'and their Levites' (ወ + ሌዋውያኒሆሙ, Kit-ruled batch 16) | a competing formal parse exists onto stem ሌዋውያ (attested, unglossed) via an enclitic stacking (-ኒ under -ሆሙ) the proven inventory never otherwise produces; the direct parse is one prefix onto a Kit-ruled form |
| ወጸሐፍቲሆሙ | 1 | 'and their scribes' (ወ + ጸሐፍቲ + ሆሙ) | the stem ጸሐፍቲ (plural agent noun) is attested nowhere in Dillmann — no headword, no body token; even the singular ጸሐፊ has no headword (only the verb ጸሐፈ, n9214) |
| ይምህኮሙ | 1 | 'he shows them mercy' (of ምህኮ 'mercy, kindness') | the stem is a noun attested only in a DillmannData supplement entry; a verbal analysis of ይ-…-ሙ onto it is not mechanically supported |
| ወለአናብርትኒ | 1 | 'and to the lightning-flashes also' (of አናብርት, lightning) | the stem resolves only to a bare pointer entry ('vid. sub ዐንበር'); the target lexeme's definition was never read from its home entry in this sweep |
| አሰቦሙ | 1 | 'their tribute(?)' (of ሰቦ) | the stem ሰቦ is attested only by a garbled supplement fragment ('redevance, tribut(?)'); no clean lexicon attestation |

### Split-word artifacts, rejoin attested but unglossed — 8 forms

| form | tok | candidate | the exact gap |
|---|---:|---|---|
| ድዮሙ | 1 | tail of ትፈድዮሙ 'you (pl.) will pay them' | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ስዮሙ | 1 | tail of ይሴስዮሙ | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ዊሆሙ | 1 | tail of አበዊሆሙ 'their fathers' | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ጠሮሙ | 1 | tail of ዘፈጠሮሙ 'who created them' | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ብሮሙ | 1 | tail of ይቀብሮሙ 'they will bury them' | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ምዎሙ | 1 | tail of አሕመምዎሙ | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ዊክሙ | 1 | tail of ለአበዊክሙ 'to your (pl.) fathers' | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |
| ክክሙ | 1 | tail of አምላክክሙ 'your (pl.) God' | the rejoined word is attested in the corpus but is itself unglossed, so no gloss carries over mechanically |

Six further pass-recorded fragments produced no attested rejoin and no parse, and stay in the unresolved remainder: ንዮሙ, ወክ, ክዎ, ነክሙ, ትኖሙ, ዔሦሙ.

### Constructs not cited in the stem's own entry — 137 forms

| form | tok | candidate | the exact gap |
|---|---:|---|---|
| በስነ | 6 | construct candidate of glossed stem በስን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ለዘጸለየ | 4 | construct candidate of glossed stem ለዘጸለይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወኢኀደገ | 4 | construct candidate of glossed stem ወኢኀደግ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ፀበለ | 4 | construct candidate of glossed stem ፀበል, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዘፈጠርከ | 4 | construct candidate of glossed stem ዘፈጠርክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአንገሠከ | 3 | construct candidate of glossed stem ወአንገሠክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ቡሩካነ | 3 | construct candidate of glossed stem ቡሩካን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ሠርከ | 3 | construct candidate of glossed stem ሠርክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዘፈጠረከ | 3 | construct candidate of glossed stem ዘፈጠረክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበውስተ | 3 | construct candidate of glossed stem ወበውስት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበፍትወተ | 2 | construct candidate of glossed stem ወበፍትወት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመዓተ | 2 | construct candidate of glossed stem ወመዓት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ንዑሰ | 2 | construct candidate of glossed stem ንዑስ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመላእክተ | 2 | construct candidate of glossed stem ወመላእክት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| በረከታተ | 2 | construct candidate of glossed stem በረከታት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ደግመ | 2 | construct candidate of glossed stem ደግም, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዓቀበ | 2 | construct candidate of glossed stem ዓቀብ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወሐዊረ | 2 | construct candidate of glossed stem ወሐዊር, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ለሠራዊተ | 2 | construct candidate of glossed stem ለሠራዊት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበመቅሠፍትከ | 2 | construct candidate of glossed stem ወበመቅሠፍትክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወወሀበከ | 2 | construct candidate of glossed stem ወወሀበክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዘወደይከ | 2 | construct candidate of glossed stem ዘወደይክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበትዕቢትከ | 2 | construct candidate of glossed stem ወበትዕቢትክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| መይጠ | 2 | construct candidate of glossed stem መይጥ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበግብረ | 2 | construct candidate of glossed stem ወበግብር, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ንሰቲተ | 2 | construct candidate of glossed stem ንሰቲት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወእምውስተ | 1 | construct candidate of glossed stem ወእምውስት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወሥጋከ | 1 | construct candidate of glossed stem ወሥጋክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወዖፈ | 1 | construct candidate of glossed stem ወዖፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ክብርከ | 1 | construct candidate of glossed stem ክብርክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ለማእዘንተ | 1 | construct candidate of glossed stem ለማእዘንት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወኢዘንመ | 1 | construct candidate of glossed stem ወኢዘንም, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ንፉቀ | 1 | construct candidate of glossed stem ንፉቅ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወማዕሌተ | 1 | construct candidate of glossed stem ወማዕሌት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአስተ | 1 | construct candidate of glossed stem ወአስት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ምውቀ | 1 | construct candidate of glossed stem ምውቅ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዘድንጋገ | 1 | construct candidate of glossed stem ዘድንጋግ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመጽአተ | 1 | construct candidate of glossed stem ወመጽአት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| በርእየ | 1 | construct candidate of glossed stem በርእይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ሐቅልከ | 1 | construct candidate of glossed stem ሐቅልክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወምክያደ | 1 | construct candidate of glossed stem ወምክያድ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአዕዋፈ | 1 | construct candidate of glossed stem ወአዕዋፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወግዩረ | 1 | construct candidate of glossed stem ወግዩር, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ለንስሐ | 1 | construct candidate of glossed stem ለንስሕ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ሀሊበ | 1 | construct candidate of glossed stem ሀሊብ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወዘርአከ | 1 | construct candidate of glossed stem ወዘርአክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዕሥረተ | 1 | construct candidate of glossed stem ዕሥረት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ኅጠታተ | 1 | construct candidate of glossed stem ኅጠታት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዕቤራተ | 1 | construct candidate of glossed stem ዕቤራት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበሣልስተ | 1 | construct candidate of glossed stem ወበሣልስት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ከሙነ | 1 | construct candidate of glossed stem ከሙን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዘአስሐትከ | 1 | construct candidate of glossed stem ዘአስሐትክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአናብርተ | 1 | construct candidate of glossed stem ወአናብርት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአፍቀርከ | 1 | construct candidate of glossed stem ወአፍቀርክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| እምነበልባለ | 1 | construct candidate of glossed stem እምነበልባል, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወቅድሳተ | 1 | construct candidate of glossed stem ወቅድሳት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ነሢተ | 1 | construct candidate of glossed stem ነሢት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ኡረተ | 1 | construct candidate of glossed stem ኡረት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወለዕጓለ | 1 | construct candidate of glossed stem ወለዕጓል, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወቀርነ | 1 | construct candidate of glossed stem ወቀርን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበፍኖተ | 1 | construct candidate of glossed stem ወበፍኖት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዘመንገነ | 1 | construct candidate of glossed stem ዘመንገን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወእምህየ | 1 | construct candidate of glossed stem ወእምህይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ገደገደ | 1 | construct candidate of glossed stem ገደገድ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አውፅአከ | 1 | construct candidate of glossed stem አውፅአክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወከረየ | 1 | construct candidate of glossed stem ወከረይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ስንቀ | 1 | construct candidate of glossed stem ስንቅ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመቅድሐ | 1 | construct candidate of glossed stem ወመቅድሕ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አፍቀርከ | 1 | construct candidate of glossed stem አፍቀርክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| መቃቢሰ | 1 | construct candidate of glossed stem መቃቢስ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አርእየከ | 1 | construct candidate of glossed stem አርእየክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወትእዛዝከ | 1 | construct candidate of glossed stem ወትእዛዝክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበሥጋከ | 1 | construct candidate of glossed stem ወበሥጋክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ማዕዘንተ | 1 | construct candidate of glossed stem ማዕዘንት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አስበ | 1 | construct candidate of glossed stem አስብ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበበአትከ | 1 | construct candidate of glossed stem ወበበአትክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዓሥራየ | 1 | construct candidate of glossed stem ዓሥራይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ስእርተ | 1 | construct candidate of glossed stem ስእርት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአንበረከ | 1 | construct candidate of glossed stem ወአንበረክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ይመጽአከ | 1 | construct candidate of glossed stem ይመጽአክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አዕላፈ | 1 | construct candidate of glossed stem አዕላፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ባሕሩሰ | 1 | construct candidate of glossed stem ባሕሩስ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአማሌቃውያነ | 1 | construct candidate of glossed stem ወአማሌቃውያን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| እምጕንደ | 1 | construct candidate of glossed stem እምጕንድ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበትእዛዘ | 1 | construct candidate of glossed stem ወበትእዛዝ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ርትዓተ | 1 | construct candidate of glossed stem ርትዓት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወተሐይከ | 1 | construct candidate of glossed stem ወተሐይክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወዓመታተ | 1 | construct candidate of glossed stem ወዓመታት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ቍፅለ | 1 | construct candidate of glossed stem ቍፅል, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ነምረ | 1 | construct candidate of glossed stem ነምር, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| በርእየተ | 1 | construct candidate of glossed stem በርእየት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወፈቀድከ | 1 | construct candidate of glossed stem ወፈቀድክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዝቡሐ | 1 | construct candidate of glossed stem ዝቡሕ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዓለወ | 1 | construct candidate of glossed stem ዓለው, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ፈጠርኩከ | 1 | construct candidate of glossed stem ፈጠርኩክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ፈቅደ | 1 | construct candidate of glossed stem ፈቅድ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ቈፅለ | 1 | construct candidate of glossed stem ቈፅል, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| በመሠረተ | 1 | construct candidate of glossed stem በመሠረት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወሰይፈ | 1 | construct candidate of glossed stem ወሰይፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወተአመንከ | 1 | construct candidate of glossed stem ወተአመንክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመስተቃትላነ | 1 | construct candidate of glossed stem ወመስተቃትላን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወምዕራፈ | 1 | construct candidate of glossed stem ወምዕራፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ሕግከ | 1 | construct candidate of glossed stem ሕግክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወአምጽአከ | 1 | construct candidate of glossed stem ወአምጽአክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አምተ | 1 | construct candidate of glossed stem አምት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ለዘአንተ | 1 | construct candidate of glossed stem ለዘአንት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| መንጦላእተ | 1 | construct candidate of glossed stem መንጦላእት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወሀይደ | 1 | construct candidate of glossed stem ወሀይድ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| በዑረተ | 1 | construct candidate of glossed stem በዑረት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወበእከየ | 1 | construct candidate of glossed stem ወበእከይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| እምስነ | 1 | construct candidate of glossed stem እምስን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| በዘአበሰ | 1 | construct candidate of glossed stem በዘአበስ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ስቃየ | 1 | construct candidate of glossed stem ስቃይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዓረፍተ | 1 | construct candidate of glossed stem ዓረፍት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| አከ | 1 | construct candidate of glossed stem አክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወእምግብረ | 1 | construct candidate of glossed stem ወእምግብር, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመዋድደ | 1 | construct candidate of glossed stem ወመዋድድ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወዝቡሐ | 1 | construct candidate of glossed stem ወዝቡሕ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ላዕከ | 1 | construct candidate of glossed stem ላዕክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| እኵየ | 1 | construct candidate of glossed stem እኵይ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወዘአንተ | 1 | construct candidate of glossed stem ወዘአንት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወመሠ | 1 | construct candidate of glossed stem ወመሥ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| እንስሳተ | 1 | construct candidate of glossed stem እንስሳት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ያወጽአ | 1 | construct candidate of glossed stem ያወጽእ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ኢአንተ | 1 | construct candidate of glossed stem ኢአንት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ፀባዖተ | 1 | construct candidate of glossed stem ፀባዖት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወንጽሐ | 1 | construct candidate of glossed stem ወንጽሕ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወገዐረ | 1 | construct candidate of glossed stem ወገዐር, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወለደቂቀ | 1 | construct candidate of glossed stem ወለደቂቅ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| መንደፈ | 1 | construct candidate of glossed stem መንደፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዕልፈ | 1 | construct candidate of glossed stem ዕልፍ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ፅንሰተ | 1 | construct candidate of glossed stem ፅንሰት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ዕጕለ | 1 | construct candidate of glossed stem ዕጕል, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወያስተፌሥሐ | 1 | construct candidate of glossed stem ወያስተፌሥሕ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ድኂነ | 1 | construct candidate of glossed stem ድኂን, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ወኢፈራህከ | 1 | construct candidate of glossed stem ወኢፈራህክ, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |
| ጽርፈተ | 1 | construct candidate of glossed stem ጽርፈት, but the form is not cited in the stem's entry | construct form not cited in the stem's own Dillmann entry |

### Widened attestation (body-unique stems) — 46 forms

These segment uniquely only if a stem attested inside the body of exactly one Dillmann entry counts as attested. The builder's attested set (canon ∪ headwords ∪ corpus forms) does not include body forms, so adopting this class is a methodology decision, not a mechanical extension. See §5 for the flip side.

| form | tok | candidate | the exact gap |
|---|---:|---|---|
| አሜሃ | 11 | segmentation onto አሜ, attested in the body of Dillmann n5435 (አመ) | stem አሜ is attested only inside the text of exactly one Dillmann entry (n5435); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ያምዕዕዎ | 11 | segmentation onto ያምዕዕ, attested in the body of Dillmann n1517 (አምዕዐ) | stem ያምዕዕ is attested only inside the text of exactly one Dillmann entry (n1517); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ይነብር | 2 | segmentation onto ነብር, attested in the body of Dillmann n4793 (ነምር) | stem ነብር is attested only inside the text of exactly one Dillmann entry (n4793); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ዕቡያን | 2 | segmentation onto ዕቡያነ, attested in the body of Dillmann n12898 (ህርቡዳን) | stem ዕቡያነ is attested only inside the text of exactly one Dillmann entry (n12898); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ትወስድ | 2 | segmentation onto ስድ, attested in the body of Dillmann n6593 (ወሰደ) | stem ስድ is attested only inside the text of exactly one Dillmann entry (n6593); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ተምዖሙ | 2 | segmentation onto ተምዖ, attested in the body of Dillmann n1518 (ተምዕዐ) | stem ተምዖ is attested only inside the text of exactly one Dillmann entry (n1518); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ገንየ | 2 | segmentation onto ገነ, attested in the body of Dillmann n5795 (አእኰተ) | stem ገነ is attested only inside the text of exactly one Dillmann entry (n5795); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወሴሰይክዎሙ | 2 | segmentation onto ሴሰይክዎሙ, attested in the body of Dillmann n3015 (ሴሰየ) | stem ሴሰይክዎሙ is attested only inside the text of exactly one Dillmann entry (n3015); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ግበር | 2 | segmentation onto ግበረ, attested in the body of Dillmann n8481 (ጌና) | stem ግበረ is attested only inside the text of exactly one Dillmann entry (n8481); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወባርቅ | 2 | segmentation onto ባርቅ, attested in the body of Dillmann n3145 (ምስፍና) | stem ባርቅ is attested only inside the text of exactly one Dillmann entry (n3145); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ሰን | 2 | segmentation onto ሰነ, attested in the body of Dillmann n2820 (አስተሰናአወ) | stem ሰነ is attested only inside the text of exactly one Dillmann entry (n2820); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ስፍሕት | 2 | segmentation onto ስፍሕተ, attested in the body of Dillmann n3113 (ስፉሕ) | stem ስፍሕተ is attested only inside the text of exactly one Dillmann entry (n3113); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ትቀውሙ | 1 | segmentation onto ቀው, attested in the body of Dillmann n13491 (ቈልመመ) | stem ቀው is attested only inside the text of exactly one Dillmann entry (n13491); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ኢይሠየሙ | 1 | segmentation onto ይሠየሙ, attested in the body of Dillmann n1952 (ተሠይመ) | stem ይሠየሙ is attested only inside the text of exactly one Dillmann entry (n1952); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ዘይበቍዓክሙ | 1 | segmentation onto ይበቍዓከ, attested in the body of Dillmann n12422 (ክፍቱር) | stem ይበቍዓከ is attested only inside the text of exactly one Dillmann entry (n12422); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ትቅል | 1 | segmentation onto ቅል, attested in the body of Dillmann n557 (ሐምሐም) | stem ቅል is attested only inside the text of exactly one Dillmann entry (n557); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ይሴስዮሙ | 1 | segmentation onto ሴስዮ, attested in the body of Dillmann n3015 (ሴሰየ) | stem ሴስዮ is attested only inside the text of exactly one Dillmann entry (n3015); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ሐቋሆሙ | 1 | segmentation onto ሐቋ, attested in the body of Dillmann n727 (ሐቌ) | stem ሐቋ is attested only inside the text of exactly one Dillmann entry (n727); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| አማላከ | 1 | segmentation onto ማላ, attested in the body of Dillmann n1141 (ማሕላ) | stem ማላ is attested only inside the text of exactly one Dillmann entry (n1141); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| አእ | 1 | segmentation onto አአ, attested in the body of Dillmann n5371 (አ) | stem አአ is attested only inside the text of exactly one Dillmann entry (n5371); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| በአክዋል | 1 | segmentation onto አክዋል, attested in the body of Dillmann n6274 (ኮል) | stem አክዋል is attested only inside the text of exactly one Dillmann entry (n6274); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወይመጸውቱ | 1 | segmentation onto ይመጸውቱ, attested in the body of Dillmann n1664 (መጽወተ) | stem ይመጸውቱ is attested only inside the text of exactly one Dillmann entry (n1664); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| የአርፍ | 1 | segmentation onto ርፈ, attested in the body of Dillmann n11834 (ሪፍ) | stem ርፈ is attested only inside the text of exactly one Dillmann entry (n11834); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወገረሞሙ | 1 | segmentation onto ገረሞሙ, attested in the body of Dillmann n8366 (ገረመ) | stem ገረሞሙ is attested only inside the text of exactly one Dillmann entry (n8366); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወአሥራተ | 1 | segmentation onto አሥራተ, attested in the body of Dillmann n12765 (ጽራግ) | stem አሥራተ is attested only inside the text of exactly one Dillmann entry (n12765); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| በልዩ | 1 | segmentation onto ልዩ, attested in the body of Dillmann n6827 (ውጉዝ) | stem ልዩ is attested only inside the text of exactly one Dillmann entry (n6827); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| አነብር | 1 | segmentation onto ነብር, attested in the body of Dillmann n4793 (ነምር) | stem ነብር is attested only inside the text of exactly one Dillmann entry (n4793); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ኢይበቍዖሙ | 1 | segmentation onto ይበቍዖ, attested in the body of Dillmann n4723 (ተኀፅበ) | stem ይበቍዖ is attested only inside the text of exactly one Dillmann entry (n4723); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ይደሉ | 1 | segmentation onto ደሉ, attested in the body of Dillmann n4747 (ማኅፈድ) | stem ደሉ is attested only inside the text of exactly one Dillmann entry (n4747); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| በየውሃት | 1 | segmentation onto የውሃት, attested in the body of Dillmann n7778 (የውሀት) | stem የውሃት is attested only inside the text of exactly one Dillmann entry (n7778); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወአምድኅረ | 1 | segmentation onto አምድኅረ, attested in the body of Dillmann n6244 (ኰነነ) | stem አምድኅረ is attested only inside the text of exactly one Dillmann entry (n6244); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ይቀውሙ | 1 | segmentation onto ቀው, attested in the body of Dillmann n13491 (ቈልመመ) | stem ቀው is attested only inside the text of exactly one Dillmann entry (n13491); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወእንታክትኒ | 1 | segmentation onto እንታክተ, attested in the body of Dillmann n7643 (ዝኩ) | stem እንታክተ is attested only inside the text of exactly one Dillmann entry (n7643); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ንግር | 1 | segmentation onto ግር, attested in the body of Dillmann n6789 (ወገረ) | stem ግር is attested only inside the text of exactly one Dillmann entry (n6789); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ዘእንበሌከ | 1 | segmentation onto እንበሌ, attested in the body of Dillmann n5735 (እንበለ) | stem እንበሌ is attested only inside the text of exactly one Dillmann entry (n5735); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ኀዲጎሙ | 1 | segmentation onto ኀዲጎ, attested in the body of Dillmann n7997 (ደበየ) | stem ኀዲጎ is attested only inside the text of exactly one Dillmann entry (n7997); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወይመርህዎ | 1 | segmentation onto መርሀ, attested in the body of Dillmann n1196 (መርሐ) | stem መርሀ is attested only inside the text of exactly one Dillmann entry (n1196); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወመቅዓን | 1 | segmentation onto መቅዓን, attested in the body of Dillmann n3567 (መቅዐን) | stem መቅዓን is attested only inside the text of exactly one Dillmann entry (n3567); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| በውግረተ | 1 | segmentation onto ውግረተ, attested in the body of Dillmann n6794 (ውግረት) | stem ውግረተ is attested only inside the text of exactly one Dillmann entry (n6794); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ፈጽም | 1 | segmentation onto ፈጽመ, attested in the body of Dillmann n10120 (ፈጸመ) | stem ፈጽመ is attested only inside the text of exactly one Dillmann entry (n10120); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ወሶበሂ | 1 | segmentation onto ሶበሂ, attested in the body of Dillmann n283 (ልብስ) | stem ሶበሂ is attested only inside the text of exactly one Dillmann entry (n283); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| በም | 1 | segmentation onto በመ, attested in the body of Dillmann n9627 (ተጸፍዐ) | stem በመ is attested only inside the text of exactly one Dillmann entry (n9627); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| አለውከ | 1 | segmentation onto ለው, attested in the body of Dillmann n143 (ለ) | stem ለው is attested only inside the text of exactly one Dillmann entry (n143); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ይውዕል | 1 | segmentation onto ውዕለ, attested in the body of Dillmann n6711 (ወዐለ) | stem ውዕለ is attested only inside the text of exactly one Dillmann entry (n6711); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| በእንቲአሃ | 1 | segmentation onto በእንቲአ, attested in the body of Dillmann n5742 (በእንተ) | stem በእንቲአ is attested only inside the text of exactly one Dillmann entry (n5742); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |
| ትክላዕ | 1 | segmentation onto ክላዕ, attested in the body of Dillmann n6022 (ከልዐ) | stem ክላዕ is attested only inside the text of exactly one Dillmann entry (n6022); it is not a headword and not a canon/corpus form — admitting body-unique stems as attested is a methodology extension beyond the builder's set |

### Competing parses — 528 forms

A segmentation or fold lands on a glossed stem, but a second parse onto another attested stem (or a fold onto glossed forms with different glosses) competes; uniqueness fails.

| form | tok | note |
|---|---:|---|
| አርእዮሙ | 8 | segmentation candidate onto glossed stem አርእዮ, but competing parse(s) onto attested stem(s) ርእዮ, ርእዮሙ whose gloss is unattested |
| ዘፈጠሮሙ | 8 | segmentation candidate onto glossed stem ፈጠሮሙ, but competing parse(s) onto attested stem(s) ዘፈጠሮ, ፈጠሮ whose gloss is unattested |
| ወያድኅኖሙ | 6 | competing segmentations onto glossed stems: ያድኅኖ, ያድኅኖሙ |
| ወበአንብዕ | 5 | competing segmentations onto glossed stems: አንብዐ, አንብዕ |
| ወለነፍሳተ | 5 | segmentation candidate onto glossed stem ለነፍሳተ, but competing parse(s) onto attested stem(s) ነፍሳተ whose gloss is unattested |
| ወበርትዕ | 5 | segmentation candidate onto glossed stem ርትዕ, but competing parse(s) onto attested stem(s) ርትዐ, በርትዕ, ወበርትዐ whose gloss is unattested |
| ወይሠውዕ | 5 | competing segmentations onto glossed stems: ሠውዐ, ይሠውዕ |
| ለፈጣሪሆሙ | 5 | competing segmentations onto glossed stems: ፈጣሪ, ፈጣሪሆሙ |
| ወወሰድዎሙ | 5 | competing segmentations onto glossed stems: ወሰደ, ወሰድዎሙ, ወወሰደ |
| ምድርኒ | 4 | competing segmentations onto glossed stems: ምድረ, ምድር |
| ይቀትሎሙ | 4 | segmentation candidate onto glossed stem ይቀትሎ, but competing parse(s) onto attested stem(s) ቀትሎሙ whose gloss is unattested |
| ወኀዘን | 4 | segmentation candidate onto glossed stem ኀዘን, but competing parse(s) onto attested stem(s) ኀዘነ, ወኀዘነ whose gloss is unattested |
| ሞትክሙ | 4 | competing segmentations onto glossed stems: ሞተ, ሞት |
| ወለያዕቆብ | 4 | competing segmentations onto glossed stems: ለያዕቆብ, ያዕቆብ |
| ወትእዛዝየ | 4 | competing segmentations onto glossed stems: ትእዛዘ, ትእዛዝ, ወትእዛዝ |
| ወአሐዩ | 4 | segmentation candidate onto glossed stem አሐዩ, but competing parse(s) onto attested stem(s) ሐዩ whose gloss is unattested |
| እምገነት | 4 | competing segmentations onto glossed stems: ገነተ, ገነት |
| ኢየአምርዎ | 4 | segmentation candidate onto glossed stem ኢየአምር, but competing parse(s) onto attested stem(s) ምር, የአምር, የአምርዎ whose gloss is unattested |
| ኢይከብር | 4 | competing segmentations onto glossed stems: ከብረ, ከብር, ይከብር |
| ወያገብእ | 3 | segmentation candidate onto glossed stem ያገብአ, but competing parse(s) onto attested stem(s) ወያገብአ, ያገብእ whose gloss is unattested |
| ወአውሥእዎ | 3 | competing segmentations onto glossed stems: አውሥአ, አውሥእ, ወአውሥአ, ወአውሥእ |
| ወበብካይ | 3 | competing segmentations onto glossed stems: በብካይ, ብካየ, ብካይ |
| ወሴሰዮሙ | 3 | segmentation candidate onto glossed stem ሴሰዮሙ, but competing parse(s) onto attested stem(s) ሴሰዮ whose gloss is unattested |
| ወአፍቅሮ | 3 | segmentation candidate onto glossed stem ፍቅሮ, but competing parse(s) onto attested stem(s) አፍቅሮ whose gloss is unattested |
| ወይሥዕር | 3 | competing segmentations onto glossed stems: ሥዕረ, ይሥዕር |
| እምአዳም | 3 | segmentation candidate onto glossed stem አዳመ, but competing parse(s) onto attested stem(s) አዳም, ዳመ whose gloss is unattested |
| ዘገብርከ | 3 | competing segmentations onto glossed stems: ዘገብረ, ገብረ, ገብር |
| ለዘለዓለም | 3 | segmentation candidate onto glossed stem ለዓለመ, but competing parse(s) onto attested stem(s) ለዓለም, ዘለዓለመ, ዘለዓለም whose gloss is unattested |
| በኵነኔሁ | 3 | competing segmentations onto glossed stems: በኵነኔ, ኵነኔ, ኵነኔሁ |
| ወያስተፌሥሖሙ | 3 | competing segmentations onto glossed stems: ወያስተፌሥሖ, ያስተፌሥሖ, ያስተፌሥሖሙ |
| ለባዕዳን | 3 | segmentation candidate onto glossed stem ባዕዳነ, but competing parse(s) onto attested stem(s) ባዕዳን whose gloss is unattested |
| ለነቢይ | 3 | segmentation candidate onto glossed stem ነቢይ, but competing parse(s) onto attested stem(s) ለነቢየ, ነቢየ whose gloss is unattested |
| ወለከሰ | 3 | segmentation candidate onto glossed stem ለከሰ, but competing parse(s) onto attested stem(s) ከሰ whose gloss is unattested |
| ወኢትሑር | 3 | segmentation candidate onto glossed stem ትሑር, but competing parse(s) onto attested stem(s) ሑር, ኢትሑር whose gloss is unattested |
| አመጽእ | 3 | competing segmentations onto glossed stems: መጽአ, መጽእ |
| በሕግየ | 3 | competing segmentations onto glossed stems: ሕገ, ሕግ |
| ወበከዩ | 3 | competing segmentations onto glossed stems: በከዩ, ከዩ |
| ወኢየአምርዎ | 3 | segmentation candidate onto glossed stem ኢየአምር, but competing parse(s) onto attested stem(s) ኢየአምርዎ, ወኢየአምር, የአምር, የአምርዎ whose gloss is unattested |
| ወይሰፍሕ | 3 | segmentation candidate onto glossed stem ሰፍሐ, but competing parse(s) onto attested stem(s) ይሰፍሕ whose gloss is unattested |
| እምቅድሜክሙ | 2 | segmentation candidate onto glossed stem እምቅድሜከ, but competing parse(s) onto attested stem(s) ቅድሜከ, ቅድሜክሙ whose gloss is unattested |
| ወአዕበዮሙ | 2 | competing segmentations onto glossed stems: ወአዕበዮ, ዕበዮሙ |
| ለዘፈጠሮሙ | 2 | segmentation candidate onto glossed stem ፈጠሮሙ, but competing parse(s) onto attested stem(s) ለዘፈጠሮ, ዘፈጠሮ, ዘፈጠሮሙ, ፈጠሮ whose gloss is unattested |
| ወፄወውዎሙ | 2 | competing segmentations onto glossed stems: ወፄወወ, ወፄወውዎ, ፄወወ, ፄወውዎ, ፄወውዎሙ |
| ወይሰትዩ | 2 | competing segmentations onto glossed stems: ሰትዩ, ይሰትዩ |
| ወፈርሃ | 2 | competing segmentations onto glossed stems: ወፈረ, ወፈር, ፈር, ፈርሃ |
| ዘአዘዝኩኪ | 2 | competing segmentations onto glossed stems: አዘዘ, ዘዘ |
| ወይወፍር | 2 | segmentation candidate onto glossed stem ወፍር, but competing parse(s) onto attested stem(s) ወፍረ whose gloss is unattested |
| ለአምላኮሙ | 2 | competing segmentations onto glossed stems: አምላኮ, አምላኮሙ |
| ወይገብዑ | 2 | segmentation candidate onto glossed stem ይገብዑ, but competing parse(s) onto attested stem(s) ገብዑ whose gloss is unattested |
| ወይሰብሑከ | 2 | competing segmentations onto glossed stems: ሰብሑ, ይሰብሑ |
| ወአውሥአኒ | 2 | competing segmentations onto glossed stems: አውሥአ, አውሥአኒ, ወአውሥአ |
| ዘነገርዎ | 2 | competing segmentations onto glossed stems: ነገረ, ነገር |
| በፈቃድየ | 2 | segmentation candidate onto glossed stem ፈቃድ, but competing parse(s) onto attested stem(s) በፈቃደ, በፈቃድ, ፈቃደ, ፈቃድየ whose gloss is unattested |
| ወለአሮን | 2 | segmentation candidate onto glossed stem አሮን, but competing parse(s) onto attested stem(s) ለአሮን, ሮን whose gloss is unattested |
| ዘአዘዘከ | 2 | competing segmentations onto glossed stems: አዘዘ, ዘዘ |
| ዘበዓለም | 2 | competing segmentations onto glossed stems: በዓለም, ዓለመ, ዓለም |
| ወኢያቡሴዎን | 2 | segmentation candidate onto glossed stem ኢያቡሴዎን, but competing parse(s) onto attested stem(s) ያቡሴዎን whose gloss is unattested |
| ምንዳቤክሙ | 2 | competing segmentations onto glossed stems: ምንዳቤ, ምንዳቤከ |
| ወነፍሳት | 2 | segmentation candidate onto glossed stem ወነፍሳተ, but competing parse(s) onto attested stem(s) ነፍሳተ, ነፍሳት whose gloss is unattested |
| ኢይሠርፅ | 2 | segmentation candidate onto glossed stem ሠርፅ, but competing parse(s) onto attested stem(s) ሠርፀ, ይሠርፅ whose gloss is unattested |
| አፍቀርዎ | 2 | competing segmentations onto glossed stems: አፍቀረ, አፍቀር |
| ወይቀትልዎሙ | 2 | competing segmentations onto glossed stems: ቀትል, ወይቀትል, ወይቀትልዎ, ይቀትልዎ, ይቀትልዎሙ |
| ይበልዕዋ | 2 | competing segmentations onto glossed stems: በልዐ, በልዕ, በልዕዋ |
| ወአስቴርኒ | 2 | competing segmentations onto glossed stems: አስቴር, ወአስቴር |
| ዘአዘዞሙ | 2 | segmentation candidate onto glossed stem ዘአዘዞ, but competing parse(s) onto attested stem(s) አዘዞ, አዘዞሙ whose gloss is unattested |
| ለሀገርክሙ | 2 | competing segmentations onto glossed stems: ሀገረ, ሀገር, ሀገርከ, ለሀገረ |
| ወውሉዶሙኒ | 2 | segmentation candidate onto glossed stem ውሉዶሙኒ, but competing parse(s) onto attested stem(s) ወውሉዶ, ወውሉዶሙ, ውሉዶ, ውሉዶሙ whose gloss is unattested |
| ወአማሰኑ | 2 | segmentation candidate onto glossed stem ማሰኑ, but competing parse(s) onto attested stem(s) አማሰኑ whose gloss is unattested |
| ወአበሳሆሙ | 2 | competing segmentations onto glossed stems: በሳ, አበሳ, ወአበሳ |
| አፍቀርኩ | 2 | competing segmentations onto glossed stems: አፍቀረ, አፍቀር |
| ወኢይበልዑ | 2 | segmentation candidate onto glossed stem ኢይበልዑ, but competing parse(s) onto attested stem(s) በልዑ, ይበልዑ whose gloss is unattested |
| ወለውእቱኒ | 2 | competing segmentations onto glossed stems: ለውእቱ, ወለውእቱ, ውእቱ, ውእቱኒ |
| ደቂቀክሙ | 2 | segmentation candidate onto glossed stem ደቂቀ, but competing parse(s) onto attested stem(s) ደቂቀከ whose gloss is unattested |
| ወይሰብሑ | 2 | competing segmentations onto glossed stems: ሰብሑ, ይሰብሑ |
| ወአብጽሕዎሙ | 2 | competing segmentations onto glossed stems: አብጽሐ, አብጽሕዎሙ, ወአብጽሐ, ወአብጽሕዎ |
| ወይበርህ | 2 | segmentation candidate onto glossed stem በርህ, but competing parse(s) onto attested stem(s) በርሀ, ይበርሀ, ይበርህ whose gloss is unattested |
| ወኢያደሉ | 2 | competing segmentations onto glossed stems: ኢያደሉ, ያደሉ |
| ወይነሥኦ | 2 | segmentation candidate onto glossed stem ነሥኦ, but competing parse(s) onto attested stem(s) ይነሥኦ whose gloss is unattested |
| ወአሕመምዎሙ | 2 | competing segmentations onto glossed stems: አሕመመ, አሕመምዎሙ, ወአሕመምዎ |
| ወይቀትል | 2 | segmentation candidate onto glossed stem ቀትል, but competing parse(s) onto attested stem(s) ቀትለ, ይቀትል whose gloss is unattested |
| ወመገብት | 2 | competing segmentations onto glossed stems: መገብተ, ወመገብተ |
| ወይገብኡ | 2 | segmentation candidate onto glossed stem ይገብኡ, but competing parse(s) onto attested stem(s) ገብኡ whose gloss is unattested |
| ያምጽእዎሙ | 2 | segmentation candidate onto glossed stem ያምጽእዎ, but competing parse(s) onto attested stem(s) ያምጽእ whose gloss is unattested |
| ወቡሩካን | 2 | segmentation candidate onto glossed stem ቡሩካን, but competing parse(s) onto attested stem(s) ቡሩካነ whose gloss is unattested |
| ወበሰማያትኒ | 2 | competing segmentations onto glossed stems: ሰማያተ, ሰማያት |
| ወዝክርከኒ | 2 | competing segmentations onto glossed stems: ወዝክረ, ዝክር |
| ወዕብን | 2 | segmentation candidate onto glossed stem ዕብነ, but competing parse(s) onto attested stem(s) ዕብን whose gloss is unattested |
| በዝየኒ | 2 | competing segmentations onto glossed stems: ዝየ, ዝየኒ |
| ይትሜጠውዎሙ | 2 | competing segmentations onto glossed stems: ይትሜጠው, ይትሜጠውዎ |
| ወኢተአምሩ | 2 | competing segmentations onto glossed stems: ተአምሩ, ኢተአምሩ |
| ዘጽልመት | 2 | competing segmentations onto glossed stems: ጽልመተ, ጽልመት |
| ወለሳሙኤል | 2 | competing segmentations onto glossed stems: ለሳሙኤል, ሳሙኤል |
| ወኃያላን | 2 | competing segmentations onto glossed stems: ኃያላነ, ኃያላን |
| ዘወሀብክዎሙ | 2 | competing segmentations onto glossed stems: ወሀብከ, ዘወሀብከ, ዘወሀብክዎ |
| የአምሮሙ | 2 | segmentation candidate onto glossed stem አምሮ, but competing parse(s) onto attested stem(s) የአምሮ whose gloss is unattested |
| ኢገበርክሙ | 2 | segmentation candidate onto glossed stem ኢገበርከ, but competing parse(s) onto attested stem(s) ገበር, ገበርከ, ገበርክ, ገበርክሙ whose gloss is unattested |
| በብካይ | 2 | competing segmentations onto glossed stems: ብካየ, ብካይ |
| ዘኢየአምር | 2 | segmentation candidate onto glossed stem ኢየአምር, but competing parse(s) onto attested stem(s) የአምር whose gloss is unattested |
| ወኢተርፈ | 2 | competing segmentations onto glossed stems: ተርፈ, ኢተርፈ |
| ወእሙንቱኒ | 2 | competing segmentations onto glossed stems: እሙንቱ, እሙንቱኒ, ወእሙንቱ |
| ወለምንት | 2 | competing segmentations onto glossed stems: ምንተ, ምንት |
| ወኢያሤንዩ | 2 | competing segmentations onto glossed stems: ኢያሤንዩ, ያሤንዩ |
| ወኢሖርኩ | 2 | competing segmentations onto glossed stems: ሖረ, ሖር, ወኢሖረ |
| ወኢይትመየጡ | 2 | segmentation candidate onto glossed stem ኢይትመየጡ, but competing parse(s) onto attested stem(s) ይትመየጡ whose gloss is unattested |
| ወኢየአምር | 2 | segmentation candidate onto glossed stem ኢየአምር, but competing parse(s) onto attested stem(s) የአምር whose gloss is unattested |
| እምድኅሬክሙ | 2 | segmentation candidate onto glossed stem ድኅሬክሙ, but competing parse(s) onto attested stem(s) እምድኅሬከ, ድኅሬከ whose gloss is unattested |
| ኢይፈርህዎ | 2 | competing segmentations onto glossed stems: ኢይፈርሀ, ኢይፈርህ, ይፈርህዎ, ፈርሀ, ፈርህ, ፈርህዎ |
| ወይብላዕ | 2 | segmentation candidate onto glossed stem ብላዕ, but competing parse(s) onto attested stem(s) ብላዐ, ይብላዕ whose gloss is unattested |
| ወለዘፈቀደ | 2 | competing segmentations onto glossed stems: ለዘፈቀደ, ዘፈቀደ |
| ወይፈኑ | 2 | competing segmentations onto glossed stems: ይፈኑ, ፈኑ |
| ወኢታመሥጥ | 2 | competing segmentations onto glossed stems: ታመሥጥ, ኢታመሥጥ |
| ዘበሰማይኒ | 2 | competing segmentations onto glossed stems: ሰማየ, ሰማይ, በሰማይኒ, ዘበሰማይ |
| ወነግህ | 2 | competing segmentations onto glossed stems: ነግሀ, ነግህ, ወነግሀ |
| ወማይኒ | 2 | competing segmentations onto glossed stems: ማየ, ማይ, ማይኒ |
| ወኢይገብሩ | 2 | segmentation candidate onto glossed stem ኢይገብሩ, but competing parse(s) onto attested stem(s) ይገብሩ, ገብሩ whose gloss is unattested |
| ኃይልየ | 2 | competing segmentations onto glossed stems: ኃይለ, ኃይል |
| ወአምጽአት | 2 | competing segmentations onto glossed stems: ምጽአት, አምጽአት |
| ዘሰአልዎ | 2 | competing segmentations onto glossed stems: ሰአል, ዘሰአለ |
| ወበምሕረት | 2 | competing segmentations onto glossed stems: ምሕረተ, ምሕረት |
| ወወረውዎሙ | 1 | competing segmentations onto glossed stems: ወረወ, ወረው, ወረውዎሙ, ወወረወ |
| ወኢገበርክሙ | 1 | segmentation candidate onto glossed stem ኢገበርከ, but competing parse(s) onto attested stem(s) ኢገበርክሙ, ወኢገበርከ, ገበር, ገበርከ, ገበርክ, ገበርክሙ whose gloss is unattested |
| ኢያድኅኖሙ | 1 | competing segmentations onto glossed stems: ያድኅኖ, ያድኅኖሙ |
| ለሕግየ | 1 | competing segmentations onto glossed stems: ሕገ, ሕግ |
| ወአድኅነክሙ | 1 | competing segmentations onto glossed stems: አድኅነከ, ወአድኅነከ, ድኅነ |
| ኢተዓደውከ | 1 | competing segmentations onto glossed stems: ተዓደወ, ኢተዓደወ |
| ፈጠርኩኪ | 1 | competing segmentations onto glossed stems: ፈጠረ, ፈጠርኩ |
| ዘበትዕቢት | 1 | competing segmentations onto glossed stems: በትዕቢተ, ትዕቢተ, ትዕቢት |
| ዘበአእምሮ | 1 | competing segmentations onto glossed stems: በአእምሮ, አእምሮ |
| ወይሁብዎሙ | 1 | segmentation candidate onto glossed stem ይሁብዎ, but competing parse(s) onto attested stem(s) ወይሁብ, ወይሁብዎ, ይሁብ, ይሁብዎሙ whose gloss is unattested |
| ወኢያድኅኑ | 1 | segmentation candidate onto glossed stem ኢያድኅኑ, but competing parse(s) onto attested stem(s) ያድኅኑ whose gloss is unattested |
| ለኃያላን | 1 | competing segmentations onto glossed stems: ኃያላነ, ኃያላን |
| ወበኃምስ | 1 | segmentation candidate onto glossed stem ኃምስ, but competing parse(s) onto attested stem(s) በኃምስ, ኃምሰ whose gloss is unattested |
| አኀዝኩኪ | 1 | segmentation candidate onto glossed stem አኀዘ, but competing parse(s) onto attested stem(s) አኀዝ, አኀዝኩ whose gloss is unattested |
| ወእምይእቲ | 1 | competing segmentations onto glossed stems: እቲ, ይእቲ |
| ወይሠርዕ | 1 | competing segmentations onto glossed stems: ሠርዐ, ይሠርዕ |
| ወቀስት | 1 | competing segmentations onto glossed stems: ቀስተ, ቀስት |
| ዘያስሕቶሙ | 1 | competing segmentations onto glossed stems: ዘያስሕቶ, ያስሕቶሙ |
| ሕይወተክሙ | 1 | competing segmentations onto glossed stems: ሕይወተ, ሕይወተከ |
| ዘእስራኤል | 1 | segmentation candidate onto glossed stem እስራኤል, but competing parse(s) onto attested stem(s) እስራኤለ whose gloss is unattested |
| ዘሕይወት | 1 | competing segmentations onto glossed stems: ሕይወተ, ሕይወት |
| ወይዜንዉ | 1 | competing segmentations onto glossed stems: ዜንዉ, ይዜንዉ |
| እምሥጋሃ | 1 | competing segmentations onto glossed stems: ሥጋ, እምሥጋ |
| ወኢተዘከርዎ | 1 | competing segmentations onto glossed stems: ተዘከረ, ተዘከር, ተዘከርዎ, ኢተዘከረ, ወኢተዘከረ |
| ወለነገሥተ | 1 | competing segmentations onto glossed stems: ለነገሥተ, ነገሥተ |
| አዘዝከነ | 1 | competing segmentations onto glossed stems: አዘዘ, አዘዝከ, ዘዘ |
| ወዘይሰምዕ | 1 | competing segmentations onto glossed stems: ሰምዐ, ሰምዕ, ዘይሰምዕ |
| ለነፍሳት | 1 | segmentation candidate onto glossed stem ለነፍሳተ, but competing parse(s) onto attested stem(s) ነፍሳተ, ነፍሳት whose gloss is unattested |
| ወአገብርዎሙ | 1 | competing segmentations onto glossed stems: ገብረ, ገብር |
| ወለባዕል | 1 | competing segmentations onto glossed stems: ለባዕለ, ባዕለ, ባዕል |
| ትመጽአክሙ | 1 | competing segmentations onto glossed stems: መጽአ, መጽአከ, መጽአክሙ, ትመጽአከ |
| ወኢዓቀብክሙ | 1 | competing segmentations onto glossed stems: ኢዓቀብክሙ, ዓቀብ |
| ዘበኅቡዕ | 1 | segmentation candidate onto glossed stem ኅቡዕ, but competing parse(s) onto attested stem(s) በኅቡዕ whose gloss is unattested |
| ወትበልዕ | 1 | competing segmentations onto glossed stems: በልዐ, በልዕ |
| ወያነሥኦሙ | 1 | segmentation candidate onto glossed stem ያነሥኦሙ, but competing parse(s) onto attested stem(s) ወያነሥኦ, ያነሥ, ያነሥኦ whose gloss is unattested |
| በውስቴትከ | 1 | competing segmentations onto glossed stems: ውስቴት, ውስቴትከ |
| በዘገብርከ | 1 | competing segmentations onto glossed stems: በዘገብረ, ዘገብረ, ገብረ, ገብር |
| ወበክየ | 1 | segmentation candidate onto glossed stem ወበ, but competing parse(s) onto attested stem(s) በከ, በክ, ወበከ whose gloss is unattested |
| ወዘአልቦ | 1 | segmentation candidate onto glossed stem አልቦ, but competing parse(s) onto attested stem(s) ልቦ, ዘአልቦ whose gloss is unattested |
| ወሐዋርያነ | 1 | competing segmentations onto glossed stems: ሐዋርያ, ሐዋርያነ, ወሐዋርያ |
| ለፍኖትነ | 1 | competing segmentations onto glossed stems: ለፍኖተ, ፍኖተ, ፍኖት |
| ዘኢአመንክሙ | 1 | competing segmentations onto glossed stems: አመንከ, አመንክሙ, ኢአመነ |
| ወርኢኩ | 1 | segmentation candidate onto glossed stem ወርኢ, but competing parse(s) onto attested stem(s) ርኢ, ርኢኩ whose gloss is unattested |
| ወአድኅንክሙ | 1 | competing segmentations onto glossed stems: አድኅን, ወአድኅን, ድኅነ, ድኅን, ድኅንክሙ |
| ዘትብል | 1 | competing segmentations onto glossed stems: ብል, ትብል |
| ወእምአሐቲ | 1 | segmentation candidate onto glossed stem አሐቲ, but competing parse(s) onto attested stem(s) እምአሐቲ whose gloss is unattested |
| ወመኳንንቲሆሙኒ | 1 | segmentation candidate onto glossed stem መኳንንቲሆሙ, but competing parse(s) onto attested stem(s) መኳንንቲ, ወመኳንንቲሆሙ whose gloss is unattested |
| ኢተዓደውዎ | 1 | competing segmentations onto glossed stems: ተዓደወ, ኢተዓደወ |
| በዘገብርነ | 1 | competing segmentations onto glossed stems: በዘገብረ, ዘገብረ, ገብረ, ገብር |
| ወአስተርአይዎሙ | 1 | competing segmentations onto glossed stems: አስተርአየ, አስተርአይዎሙ, ወአስተርአየ, ወአስተርአይዎ |
| ወአፍለስዎሙ | 1 | competing segmentations onto glossed stems: አፍለሰ, አፍለስዎሙ, ወአፍለሰ, ወአፍለስዎ |
| የአኀዝዎሙ | 1 | competing segmentations onto glossed stems: አኀዘ, አኀዝዎሙ, የአኀዝዎ |
| ወለሙሴ | 1 | competing segmentations onto glossed stems: ለሙሴ, ሙሴ |
| ወለዘይገብር | 1 | segmentation candidate onto glossed stem ለዘይገብር, but competing parse(s) onto attested stem(s) ዘይገብር whose gloss is unattested |
| እከይክሙ | 1 | competing segmentations onto glossed stems: እከየ, እከይ, እከይከ |
| ዘእምቤተ | 1 | competing segmentations onto glossed stems: ቤተ, እምቤተ |
| ነገርዎሙ | 1 | competing segmentations onto glossed stems: ነገረ, ነገር |
| ወአገብር | 1 | competing segmentations onto glossed stems: ገብረ, ገብር |
| ውሉድክሙ | 1 | competing segmentations onto glossed stems: ውሉደ, ውሉድ |
| ዘቤትኒ | 1 | competing segmentations onto glossed stems: ቤተ, ዘቤት |
| ቆምነ | 1 | competing segmentations onto glossed stems: ቆመ, ቆም |
| ዘሰአልከ | 1 | competing segmentations onto glossed stems: ሰአል, ሰአልከ, ዘሰአለ |
| ወዘያሠምር | 1 | segmentation candidate onto glossed stem ያሠምር, but competing parse(s) onto attested stem(s) ዘያሠምር whose gloss is unattested |
| ወሀብከኒ | 1 | competing segmentations onto glossed stems: ወሀበ, ወሀብ, ወሀብከ |
| ወበላዕለ | 1 | competing segmentations onto glossed stems: ላዕለ, በላዕለ |
| በሥጋሆሙ | 1 | competing segmentations onto glossed stems: ሥጋ, ሥጋሆሙ, በሥጋ |
| እምዘፈጠሮሙ | 1 | segmentation candidate onto glossed stem ፈጠሮሙ, but competing parse(s) onto attested stem(s) ዘፈጠሮ, ዘፈጠሮሙ, ፈጠሮ whose gloss is unattested |
| ወኢት | 1 | segmentation candidate onto glossed stem ኢተ, but competing parse(s) onto attested stem(s) ኢት whose gloss is unattested |
| ለውእቶሙኒ | 1 | segmentation candidate onto glossed stem ለውእቶሙ, but competing parse(s) onto attested stem(s) ውእቶሙ, ውእቶሙኒ whose gloss is unattested |
| ወበመሰንቆ | 1 | segmentation candidate onto glossed stem መሰንቆ, but competing parse(s) onto attested stem(s) በመሰንቆ whose gloss is unattested |
| ወኢትክሉ | 1 | segmentation candidate onto glossed stem ኢትክሉ, but competing parse(s) onto attested stem(s) ትክሉ, ክሉ whose gloss is unattested |
| ወለእስራኤል | 1 | segmentation candidate onto glossed stem እስራኤል, but competing parse(s) onto attested stem(s) ለእስራኤል, እስራኤለ whose gloss is unattested |
| ተወከልዎ | 1 | segmentation candidate onto glossed stem ተወከለ, but competing parse(s) onto attested stem(s) ተወከል whose gloss is unattested |
| ወለዘአልቦ | 1 | segmentation candidate onto glossed stem ለዘአልቦ, but competing parse(s) onto attested stem(s) ዘአልቦ whose gloss is unattested |
| ወበአፍቅሮ | 1 | segmentation candidate onto glossed stem ፍቅሮ, but competing parse(s) onto attested stem(s) በአፍቅሮ, አፍቅሮ whose gloss is unattested |
| ዘተከልከ | 1 | competing segmentations onto glossed stems: ተከለ, ተከል, ተከልከ, ዘተከለ |
| ወበሥጋሁ | 1 | competing segmentations onto glossed stems: ሥጋ, ሥጋሁ, በሥጋ, ወበሥጋ |
| ወረሰየከ | 1 | competing segmentations onto glossed stems: ረሰየ, ረሰየከ, ወረሰ |
| አፍርህዎሙ | 1 | segmentation candidate onto glossed stem አፍርሀ, but competing parse(s) onto attested stem(s) ፍርህዎ whose gloss is unattested |
| ወይሰብሕዎ | 1 | competing segmentations onto glossed stems: ሰብሐ, ወይሰብሕ, ይሰብሕዎ |
| አገብር | 1 | competing segmentations onto glossed stems: ገብረ, ገብር |
| ወአበይዎሙ | 1 | competing segmentations onto glossed stems: አበየ, አበይዎ, ወአበየ, ወአበይዎ |
| ተቃወምዎሙ | 1 | competing segmentations onto glossed stems: ተቃወመ, ተቃወምዎ |
| ዘፈነወኒ | 1 | competing segmentations onto glossed stems: ፈነወ, ፈነወኒ |
| ወፈጠሮሙ | 1 | segmentation candidate onto glossed stem ፈጠሮሙ, but competing parse(s) onto attested stem(s) ፈጠሮ whose gloss is unattested |
| ይፍርሁከ | 1 | segmentation candidate onto glossed stem ይፍርሁ, but competing parse(s) onto attested stem(s) ፍርሁ whose gloss is unattested |
| አፍቀርኩኪ | 1 | competing segmentations onto glossed stems: አፍቀረ, አፍቀር, አፍቀርኩ |
| እምዘቀዳሚ | 1 | segmentation candidate onto glossed stem ቀዳሚ, but competing parse(s) onto attested stem(s) ዘቀዳሚ whose gloss is unattested |
| ወየማኖሙ | 1 | segmentation candidate onto glossed stem የማኖ, but competing parse(s) onto attested stem(s) የማኖሙ whose gloss is unattested |
| ወበትንሣኤ | 1 | competing segmentations onto glossed stems: በትንሣኤ, ትንሣኤ |
| ለነገሥቶሙ | 1 | segmentation candidate onto glossed stem ነገሥቶሙ, but competing parse(s) onto attested stem(s) ነገሥቶ whose gloss is unattested |
| ዘንገብር | 1 | competing segmentations onto glossed stems: ገብረ, ገብር |
| ወኃጢአቶሙ | 1 | segmentation candidate onto glossed stem ኃጢአቶሙ, but competing parse(s) onto attested stem(s) ኃጢአቶ whose gloss is unattested |
| ይግብር | 1 | competing segmentations onto glossed stems: ግብረ, ግብር |
| ትእም | 1 | competing segmentations onto glossed stems: እመ, እም |
| ሀለውክሙ | 1 | competing segmentations onto glossed stems: ሀለወ, ሀለው, ሀለውከ |
| በዘርእዩ | 1 | segmentation candidate onto glossed stem ዘርእዩ, but competing parse(s) onto attested stem(s) ርእዩ whose gloss is unattested |
| ወአዳምኒ | 1 | segmentation candidate onto glossed stem አዳመ, but competing parse(s) onto attested stem(s) አዳም, ወአዳም, ዳመ whose gloss is unattested |
| ወለዓበይት | 1 | competing segmentations onto glossed stems: ወለዓበይተ, ዓበይት |
| ወእምዝንቱ | 1 | competing segmentations onto glossed stems: እምዝንቱ, ዝንቱ |
| ፈራህክሙ | 1 | competing segmentations onto glossed stems: ፈራህ, ፈራህከ |
| አይሁድኒ | 1 | segmentation candidate onto glossed stem አይሁድ, but competing parse(s) onto attested stem(s) አይሁደ, ይሁደ whose gloss is unattested |
| ለምሕረት | 1 | competing segmentations onto glossed stems: ምሕረተ, ምሕረት |
| ወበትዕቢት | 1 | competing segmentations onto glossed stems: በትዕቢተ, ትዕቢተ, ትዕቢት |
| ወበኵነኔ | 1 | competing segmentations onto glossed stems: በኵነኔ, ኵነኔ |
| ዘአዘዘኒ | 1 | competing segmentations onto glossed stems: አዘዘ, ዘዘ |
| በሰማይኒ | 1 | competing segmentations onto glossed stems: ሰማየ, ሰማይ |
| ወይቅትል | 1 | competing segmentations onto glossed stems: ቅትለ, ቅትል |
| ወይሁብዎ | 1 | segmentation candidate onto glossed stem ይሁብዎ, but competing parse(s) onto attested stem(s) ወይሁብ, ይሁብ whose gloss is unattested |
| ወርቅክሙ | 1 | competing segmentations onto glossed stems: ወርቀ, ወርቅ |
| ወኢይሠምር | 1 | segmentation candidate onto glossed stem ይሠምር, but competing parse(s) onto attested stem(s) ሠምረ whose gloss is unattested |
| ወአዕዱግ | 1 | segmentation candidate onto glossed stem አዕዱገ, but competing parse(s) onto attested stem(s) አዕዱግ, ወአዕዱገ whose gloss is unattested |
| ወለዕብን | 1 | segmentation candidate onto glossed stem ዕብነ, but competing parse(s) onto attested stem(s) ዕብን whose gloss is unattested |
| ይተከል | 1 | competing segmentations onto glossed stems: ተከለ, ተከል |
| ወኢትቅትል | 1 | competing segmentations onto glossed stems: ቅትለ, ቅትል, ኢትቅትል |
| ወለደኃሪኒ | 1 | segmentation candidate onto glossed stem ደኃሪ, but competing parse(s) onto attested stem(s) ለደኃሪ whose gloss is unattested |
| ወኢይፈቅዱ | 1 | segmentation candidate onto glossed stem ኢይፈቅዱ, but competing parse(s) onto attested stem(s) ይፈቅዱ whose gloss is unattested |
| ወዘይት | 1 | segmentation candidate onto glossed stem ዘይት, but competing parse(s) onto attested stem(s) ወዘይተ, ዘይተ, ይት whose gloss is unattested |
| ወኢየአምርዋ | 1 | segmentation candidate onto glossed stem ኢየአምር, but competing parse(s) onto attested stem(s) ኢየአምርዋ, ወኢየአምር, የአምር, የአምርዋ whose gloss is unattested |
| ወይከውንዎሙ | 1 | segmentation candidate onto glossed stem ይከውንዎ, but competing parse(s) onto attested stem(s) ወይከውነ, ወይከውን, ወይከውንዎ, ይከውን, ይከውንዎሙ whose gloss is unattested |
| ወኢታስተርኢ | 1 | segmentation candidate onto glossed stem ኢታስተርኢ, but competing parse(s) onto attested stem(s) ታስተርኢ whose gloss is unattested |
| ወትወርዱ | 1 | segmentation candidate onto glossed stem ትወርዱ, but competing parse(s) onto attested stem(s) ወርዱ whose gloss is unattested |
| ዘተወከልነ | 1 | competing segmentations onto glossed stems: ተወከለ, ዘተወከለ |
| እምነፍስየ | 1 | competing segmentations onto glossed stems: ነፍሰ, ነፍስ |
| ለዘይመልክ | 1 | competing segmentations onto glossed stems: መልከ, መልክ, ዘይመልክ, ይመልከ, ይመልክ |
| አንትኪ | 1 | segmentation candidate onto glossed stem አንተ, but competing parse(s) onto attested stem(s) ንተ, ንት, ንትኪ whose gloss is unattested |
| ወግቡር | 1 | segmentation candidate onto glossed stem ግቡር, but competing parse(s) onto attested stem(s) ወግቡረ, ግቡረ whose gloss is unattested |
| ይዕቀቦሙ | 1 | competing segmentations onto glossed stems: ዕቀቦ, ይዕቀቦ |
| እምዘውእቱ | 1 | segmentation candidate onto glossed stem ውእቱ, but competing parse(s) onto attested stem(s) ዘውእቱ whose gloss is unattested |
| ዓሠርዎሙ | 1 | competing segmentations onto glossed stems: ዓሠረ, ዓሠር |
| ወምርዓት | 1 | segmentation candidate onto glossed stem ምርዓተ, but competing parse(s) onto attested stem(s) ምርዓት, ወምርዓተ whose gloss is unattested |
| ወያከብርዎ | 1 | competing segmentations onto glossed stems: ወያከብር, ያከብር, ያከብርዎ |
| እምክሙ | 1 | competing segmentations onto glossed stems: እመ, እም, ክሙ |
| ወአግበርዎሙ | 1 | competing segmentations onto glossed stems: አግበረ, አግበር, ወአግበረ, ወአግበር |
| ሰማያትኒ | 1 | competing segmentations onto glossed stems: ሰማያተ, ሰማያት |
| ወበዘይረትዕ | 1 | competing segmentations onto glossed stems: በዘይረትዕ, ዘይረትዕ |
| አሕሰምክሙ | 1 | segmentation candidate onto glossed stem ሕሰም, but competing parse(s) onto attested stem(s) አሕሰምከ whose gloss is unattested |
| ዘሰአልከኒ | 1 | competing segmentations onto glossed stems: ሰአል, ሰአልከ, ዘሰአለ |
| አሠርዎሙ | 1 | competing segmentations onto glossed stems: አሠረ, አሠር |
| ወአድኃንክዎሙ | 1 | segmentation candidate onto glossed stem አድኃንክዎ, but competing parse(s) onto attested stem(s) ወአድኃንከ whose gloss is unattested |
| ወእምነገር | 1 | competing segmentations onto glossed stems: ነገረ, ነገር |
| ዘሖርኩ | 1 | competing segmentations onto glossed stems: ሖረ, ሖር, ዘሖረ |
| ወይለብሱ | 1 | segmentation candidate onto glossed stem ለብሱ, but competing parse(s) onto attested stem(s) ይለብሱ whose gloss is unattested |
| ወአሰሰልኩ | 1 | competing segmentations onto glossed stems: ሰሰለ, አሰሰለ |
| ወይእቲኒ | 1 | competing segmentations onto glossed stems: እቲ, ይእቲ, ይእቲኒ |
| ዘወሀበነ | 1 | competing segmentations onto glossed stems: ወሀበ, ወሀበነ |
| እምዘቀዲሙ | 1 | segmentation candidate onto glossed stem ቀዲሙ, but competing parse(s) onto attested stem(s) ዘቀዲሙ whose gloss is unattested |
| ዘገብሮሙ | 1 | segmentation candidate onto glossed stem ገብሮሙ, but competing parse(s) onto attested stem(s) ዘገብሮ, ገብሮ whose gloss is unattested |
| ወለነፍስ | 1 | competing segmentations onto glossed stems: ለነፍሰ, ነፍሰ, ነፍስ |
| ወመልአክ | 1 | competing segmentations onto glossed stems: መልአ, ወመልአከ |
| ለፍቁር | 1 | competing segmentations onto glossed stems: ፍቁረ, ፍቁር |
| ወበራብዕት | 1 | segmentation candidate onto glossed stem በራብዕት, but competing parse(s) onto attested stem(s) ራብዕተ, ራብዕት, በራብዕተ whose gloss is unattested |
| ወይኤዝዞሙ | 1 | segmentation candidate onto glossed stem ይኤዝዞ, but competing parse(s) onto attested stem(s) ወይኤዝዞ, ይኤዝዞሙ whose gloss is unattested |
| ወዘሐፂን | 1 | competing segmentations onto glossed stems: ሐፂነ, ሐፂን |
| ወከለባትኒ | 1 | segmentation candidate onto glossed stem ለባት, but competing parse(s) onto attested stem(s) ከለባተ, ከለባት, ከለባትኒ whose gloss is unattested |
| ወይቅንዮሙ | 1 | segmentation candidate onto glossed stem ቅንዮ, but competing parse(s) onto attested stem(s) ይቅንዮሙ whose gloss is unattested |
| ወያነብብዋ | 1 | segmentation candidate onto glossed stem ያነብብ, but competing parse(s) onto attested stem(s) ወያነብብ whose gloss is unattested |
| ኢጾምከ | 1 | competing segmentations onto glossed stems: ጾመ, ጾም |
| በእስራኤል | 1 | segmentation candidate onto glossed stem እስራኤል, but competing parse(s) onto attested stem(s) እስራኤለ whose gloss is unattested |
| ወአመጽእ | 1 | competing segmentations onto glossed stems: መጽአ, መጽእ, አመጽእ, ወአመጽአ |
| ኢተአምር | 1 | competing segmentations onto glossed stems: ተአምረ, ተአምር |
| ይስእልዎ | 1 | segmentation candidate onto glossed stem ስእለ, but competing parse(s) onto attested stem(s) ይስእል whose gloss is unattested |
| ዘይነሥእዎ | 1 | competing segmentations onto glossed stems: ነሥአ, ዘይነሥአ, ዘይነሥእ, ይነሥአ |
| ዘአዘዝከነ | 1 | competing segmentations onto glossed stems: አዘዘ, አዘዝከ, ዘአዘዝከ, ዘዘ |
| ወቀነይዎሙ | 1 | segmentation candidate onto glossed stem ቀነይዎሙ, but competing parse(s) onto attested stem(s) ቀነየ whose gloss is unattested |
| ኢትምህርከ | 1 | competing segmentations onto glossed stems: ምህረ, ምህር |
| ወይረግምዎ | 1 | segmentation candidate onto glossed stem ይረግምዎ, but competing parse(s) onto attested stem(s) ይረግም whose gloss is unattested |
| ዓቀብከ | 1 | segmentation candidate onto glossed stem ዓቀብ, but competing parse(s) onto attested stem(s) ዓቀበ whose gloss is unattested |
| ወሕፃናት | 1 | competing segmentations onto glossed stems: ሕፃናተ, ሕፃናት, ወሕፃናተ |
| ኢተአምን | 1 | competing segmentations onto glossed stems: ተአምነ, ተአምን |
| ወኢያሤኒ | 1 | segmentation candidate onto glossed stem ኢያሤኒ, but competing parse(s) onto attested stem(s) ያሤኒ whose gloss is unattested |
| ወውሉድ | 1 | competing segmentations onto glossed stems: ወውሉደ, ውሉደ, ውሉድ |
| ወሀገር | 1 | competing segmentations onto glossed stems: ሀገረ, ሀገር, ወሀገረ |
| ወአዘዝከነ | 1 | competing segmentations onto glossed stems: አዘዘ, አዘዝከ, ዘዘ |
| ወዘገዳምኒ | 1 | competing segmentations onto glossed stems: ወዘገዳም, ዘገዳመ, ገዳም, ገዳምኒ |
| ትረክቦሙ | 1 | segmentation candidate onto glossed stem ትረክቦ, but competing parse(s) onto attested stem(s) ረክቦሙ whose gloss is unattested |
| ወኢትረክብ | 1 | segmentation candidate onto glossed stem ረክብ, but competing parse(s) onto attested stem(s) ትረክብ whose gloss is unattested |
| ዘይትዔገሎሙ | 1 | segmentation candidate onto glossed stem ይትዔገሎ, but competing parse(s) onto attested stem(s) ዘይትዔገሎ, ይትዔገሎሙ whose gloss is unattested |
| እምጽንፍ | 1 | competing segmentations onto glossed stems: እምጽንፈ, ጽንፈ, ጽንፍ |
| ወኢንሰግድ | 1 | segmentation candidate onto glossed stem ንሰግድ, but competing parse(s) onto attested stem(s) ኢንሰግድ whose gloss is unattested |
| ይሥርዎሙ | 1 | competing segmentations onto glossed stems: ሥር, ይሥርዎ |
| ወሰተይኪ | 1 | segmentation candidate onto glossed stem ወሰተይ, but competing parse(s) onto attested stem(s) ሰተይኪ whose gloss is unattested |
| ወበርእየ | 1 | competing segmentations onto glossed stems: ርእየ, በርእየ |
| በዘይበርህ | 1 | segmentation candidate onto glossed stem በርህ, but competing parse(s) onto attested stem(s) በርሀ, ዘይበርህ, ይበርሀ, ይበርህ whose gloss is unattested |
| በአልባቢሆሙ | 1 | competing segmentations onto glossed stems: አልባቢ, አልባቢሆሙ |
| ወተመየጥኩ | 1 | segmentation candidate onto glossed stem ተመየጥኩ, but competing parse(s) onto attested stem(s) ተመየጥ, ወተመየጥ whose gloss is unattested |
| ወይዝርውዎ | 1 | segmentation candidate onto glossed stem ዝርው, but competing parse(s) onto attested stem(s) ዝርወ whose gloss is unattested |
| ወኢያእመርከ | 1 | segmentation candidate onto glossed stem ወኢያእመረ, but competing parse(s) onto attested stem(s) ኢያእመረ, ኢያእመርከ, ያእመር whose gloss is unattested |
| ወመንግሥትየ | 1 | competing segmentations onto glossed stems: መንግሥተ, መንግሥት, ወመንግሥተ |
| ወይኰንንዋ | 1 | segmentation candidate onto glossed stem ይኰንን, but competing parse(s) onto attested stem(s) ኰንን, ወይኰንን, ይኰንንዋ whose gloss is unattested |
| ወፍቅር | 1 | competing segmentations onto glossed stems: ወፍቅረ, ፍቅረ, ፍቅር |
| እምሕግየ | 1 | competing segmentations onto glossed stems: ሕገ, ሕግ |
| ወፅኑዕ | 1 | segmentation candidate onto glossed stem ፅኑዕ, but competing parse(s) onto attested stem(s) ፅኑዐ whose gloss is unattested |
| ዘእምኔሆሙ | 1 | competing segmentations onto glossed stems: እምኔ, እምኔሆሙ |
| ዘአዘዝክሙኒ | 1 | competing segmentations onto glossed stems: አዘዝከ, ዘአዘዝከ, ዘአዘዝክሙ |
| ወይከም | 1 | competing segmentations onto glossed stems: ከመ, ከም |
| ወይሥረይ | 1 | segmentation candidate onto glossed stem ሥረይ, but competing parse(s) onto attested stem(s) ይሥረይ whose gloss is unattested |
| ወኖኅ | 1 | competing segmentations onto glossed stems: ኖኀ, ኖኅ |
| ዘያከብሮሙ | 1 | segmentation candidate onto glossed stem ያከብሮሙ, but competing parse(s) onto attested stem(s) ያከብሮ whose gloss is unattested |
| በበሥርዓቶሙ | 1 | segmentation candidate onto glossed stem ሥርዓቶሙ, but competing parse(s) onto attested stem(s) ሥርዓቶ, በሥርዓቶሙ whose gloss is unattested |
| ወበአምልኮ | 1 | competing segmentations onto glossed stems: በአምልኮ, አምልኮ |
| ወነዳያነ | 1 | segmentation candidate onto glossed stem ነዳያነ, but competing parse(s) onto attested stem(s) ነዳያ whose gloss is unattested |
| ዘየአምሮ | 1 | segmentation candidate onto glossed stem አምሮ, but competing parse(s) onto attested stem(s) የአምሮ whose gloss is unattested |
| ኢይቀሥፍ | 1 | competing segmentations onto glossed stems: ቀሥፍ, ይቀሥፍ |
| ወአልበ | 1 | competing segmentations onto glossed stems: ልበ, አልበ |
| ወአዕረግዎሙ | 1 | competing segmentations onto glossed stems: አዕረገ, አዕረግዎ, አዕረግዎሙ, ወአዕረገ, ወአዕረግዎ |
| ወለዳዊት | 1 | competing segmentations onto glossed stems: ለዳዊት, ዳዊት |
| ኢተአመንዎ | 1 | competing segmentations onto glossed stems: ተአመነ, ተአመንዎ, ኢተአመነ |
| ወበምሕራማቲሆሙ | 1 | segmentation candidate onto glossed stem ምሕራማቲሆሙ, but competing parse(s) onto attested stem(s) በምሕራማቲሆሙ whose gloss is unattested |
| እምርኁቅ | 1 | competing segmentations onto glossed stems: ርኁቀ, ርኁቅ |
| ሰአልክዎ | 1 | competing segmentations onto glossed stems: ሰአል, ሰአልከ |
| አዘዘከ | 1 | competing segmentations onto glossed stems: አዘዘ, ዘዘ |
| ይሰምዕዎሙ | 1 | competing segmentations onto glossed stems: ሰምዐ, ሰምዕ, ይሰምዕዎ |
| አርአይ | 1 | segmentation candidate onto glossed stem አርአየ, but competing parse(s) onto attested stem(s) ርአይ whose gloss is unattested |
| ለካህናትኒ | 1 | segmentation candidate onto glossed stem ካህናትኒ, but competing parse(s) onto attested stem(s) ለካህናተ, ለካህናት, ካህናተ, ካህናት whose gloss is unattested |
| ዘይፈድየከ | 1 | competing segmentations onto glossed stems: ይፈድየከ, ፈድ |
| ወኢትበሉ | 1 | segmentation candidate onto glossed stem በሉ, but competing parse(s) onto attested stem(s) ትበሉ, ኢትበሉ whose gloss is unattested |
| ወፍሥሐሆሙኒ | 1 | competing segmentations onto glossed stems: ወፍሥሐ, ፍሥሐ |
| በጻድቅ | 1 | segmentation candidate onto glossed stem ጻድቅ, but competing parse(s) onto attested stem(s) ጻድቀ whose gloss is unattested |
| ኢትባዕ | 1 | competing segmentations onto glossed stems: ባዕ, ትባዕ |
| ከርሥክሙ | 1 | competing segmentations onto glossed stems: ከርሠ, ከርሥ, ከርሥከ |
| ወነገሥቶሙኒ | 1 | segmentation candidate onto glossed stem ነገሥቶሙ, but competing parse(s) onto attested stem(s) ነገሥቶ, ነገሥቶሙኒ, ወነገሥቶሙ whose gloss is unattested |
| ወበዘይመጽእ | 1 | competing segmentations onto glossed stems: በዘይመጽእ, ዘይመጽአ |
| ወኖምነ | 1 | segmentation candidate onto glossed stem ኖመ, but competing parse(s) onto attested stem(s) ወኖመ whose gloss is unattested |
| ወለዓሣትኒ | 1 | segmentation candidate onto glossed stem ለዓሣተ, but competing parse(s) onto attested stem(s) ዓሣተ, ዓሣት, ዓሣትኒ whose gloss is unattested |
| ወሠራዊትከኒ | 1 | segmentation candidate onto glossed stem ወሠራዊተ, but competing parse(s) onto attested stem(s) ሠራዊተ, ሠራዊት, ሠራዊትከ, ወሠራዊት whose gloss is unattested |
| ወእምነፋስ | 1 | competing segmentations onto glossed stems: ነፋሰ, ነፋስ |
| ወለሕይወት | 1 | competing segmentations onto glossed stems: ሕይወተ, ሕይወት |
| ወኢይመስልከ | 1 | competing segmentations onto glossed stems: መስል, ይመስል |
| ወበዝየኒ | 1 | competing segmentations onto glossed stems: በዝየኒ, ወበዘ, ዝየ, ዝየኒ |
| አገብእ | 1 | competing segmentations onto glossed stems: ገብአ, ገብእ |
| ወሀገረነ | 1 | competing segmentations onto glossed stems: ሀገረ, ወሀገረ |
| ወይሬስዮሙ | 1 | segmentation candidate onto glossed stem ወይሬስዮ, but competing parse(s) onto attested stem(s) ይሬስዮ, ይሬስዮሙ whose gloss is unattested |
| ለአምላኩ | 1 | segmentation candidate onto glossed stem አምላኩ, but competing parse(s) onto attested stem(s) ለአምላ, አምላ whose gloss is unattested |
| ወአምጽእዎሙ | 1 | competing segmentations onto glossed stems: አምጽአ, አምጽእዎሙ, ወአምጽአ, ወአምጽእ, ወአምጽእዎ |
| ወረከብዎሙ | 1 | competing segmentations onto glossed stems: ረከበ, ረከብ, ረከብዎሙ, ወረከበ, ወረከብዎ |
| ወለመቅሠፍት | 1 | competing segmentations onto glossed stems: ለመቅሠፍተ, መቅሠፍተ, መቅሠፍት |
| ኢሖርክሙ | 1 | competing segmentations onto glossed stems: ሖረ, ሖር, ሖርክሙ |
| ወኢይኪን | 1 | segmentation candidate onto glossed stem ኪን, but competing parse(s) onto attested stem(s) ኪነ whose gloss is unattested |
| በትሑት | 1 | segmentation candidate onto glossed stem ትሑት, but competing parse(s) onto attested stem(s) ሑት, ትሑተ whose gloss is unattested |
| ይበልዕዎ | 1 | competing segmentations onto glossed stems: በልዐ, በልዕ, በልዕዎ |
| ወአውረድዎሙ | 1 | competing segmentations onto glossed stems: አውረደ, ወአውረድዎ |
| ለወርቅኒ | 1 | competing segmentations onto glossed stems: ወርቀ, ወርቅ, ወርቅኒ |
| ለዘወሀቦሙ | 1 | segmentation candidate onto glossed stem ለዘወሀቦ, but competing parse(s) onto attested stem(s) ወሀቦ, ወሀቦሙ, ዘወሀቦ, ዘወሀቦሙ whose gloss is unattested |
| ነገድከ | 1 | segmentation candidate onto glossed stem ነገደ, but competing parse(s) onto attested stem(s) ነገድ whose gloss is unattested |
| ወኪያሆሙኒ | 1 | competing segmentations onto glossed stems: ኪያ, ኪያሆሙ, ኪያሆሙኒ, ወኪያ, ወኪያሆሙ |
| ወበሕሊናሁ | 1 | competing segmentations onto glossed stems: ሕሊና, ሕሊናሁ, በሕሊና, በሕሊናሁ |
| ወይመልዕ | 1 | competing segmentations onto glossed stems: መልዐ, ይመልዕ |
| ወይጸንሕ | 1 | segmentation candidate onto glossed stem ጸንሐ, but competing parse(s) onto attested stem(s) ይጸንሕ whose gloss is unattested |
| ይረስዮሙ | 1 | segmentation candidate onto glossed stem ረስዮሙ, but competing parse(s) onto attested stem(s) ረስዮ, ይረስዮ whose gloss is unattested |
| እምእግዚኦሙ | 1 | competing segmentations onto glossed stems: እግዚ, እግዚኦ |
| ወአጽንዖሙ | 1 | segmentation candidate onto glossed stem ወአጽንዖ, but competing parse(s) onto attested stem(s) አጽንዖ, አጽንዖሙ, ጽንዖሙ whose gloss is unattested |
| ወኢገበርከ | 1 | segmentation candidate onto glossed stem ኢገበርከ, but competing parse(s) onto attested stem(s) ገበር, ገበርከ whose gloss is unattested |
| ፈነውክሙ | 1 | competing segmentations onto glossed stems: ፈነወ, ፈነውከ |
| ለፀርክሙ | 1 | competing segmentations onto glossed stems: ለፀር, ለፀርከ, ፀረ, ፀር |
| ለዘገብረ | 1 | competing segmentations onto glossed stems: ዘገብረ, ገብረ |
| ወለከኒ | 1 | segmentation candidate onto glossed stem ወለከ, but competing parse(s) onto attested stem(s) ለከ, ለከኒ, ወለ whose gloss is unattested |
| ወይቀሥፍ | 1 | competing segmentations onto glossed stems: ቀሥፍ, ይቀሥፍ |
| ወለሠናይ | 1 | competing segmentations onto glossed stems: ሠናየ, ሠናይ |
| ወእምላዕለ | 1 | competing segmentations onto glossed stems: ላዕለ, እምላዕለ |
| ወሊቃውንትኒ | 1 | segmentation candidate onto glossed stem ወሊቃውንተ, but competing parse(s) onto attested stem(s) ሊቃውንተ, ሊቃውንት, ሊቃውንትኒ, ወሊቃውንት whose gloss is unattested |
| ይየውሆሙ | 1 | segmentation candidate onto glossed stem ይየውሆ, but competing parse(s) onto attested stem(s) የውሆሙ whose gloss is unattested |
| ወመጠውክዋ | 1 | competing segmentations onto glossed stems: መጠወ, መጠው, መጠውከ, ወመጠወ |
| ዘይባርከከ | 1 | competing segmentations onto glossed stems: ይባርከ, ይባርከከ |
| ዘአግብኦ | 1 | segmentation candidate onto glossed stem ግብ, but competing parse(s) onto attested stem(s) አግብኦ, ግበ whose gloss is unattested |
| ይግዕዝ | 1 | competing segmentations onto glossed stems: ግዕዘ, ግዕዝ |
| ወኢለከፎሙ | 1 | segmentation candidate onto glossed stem ለከፎ, but competing parse(s) onto attested stem(s) ኢለከፎ whose gloss is unattested |
| ለዕቤራት | 1 | segmentation candidate onto glossed stem ዕቤራት, but competing parse(s) onto attested stem(s) ለዕቤራተ, ዕቤራተ whose gloss is unattested |
| ለግፉዕ | 1 | segmentation candidate onto glossed stem ግፉዕ, but competing parse(s) onto attested stem(s) ግፉዐ whose gloss is unattested |
| ዘይሠውዕ | 1 | competing segmentations onto glossed stems: ሠውዐ, ይሠውዕ |
| በዘይረትዕ | 1 | competing segmentations onto glossed stems: ረትዐ, ዘይረትዕ |
| ወእሳትኒ | 1 | competing segmentations onto glossed stems: እሳት, እሳትኒ, ወእሳተ |
| ወአብጽሖሙ | 1 | competing segmentations onto glossed stems: አብጽሖ, አብጽሖሙ |
| ወይማህርክዎሙ | 1 | segmentation candidate onto glossed stem ይማህርክ, but competing parse(s) onto attested stem(s) ይማህርከ, ይማህርክዎሙ whose gloss is unattested |
| ዘነገሩክሙ | 1 | segmentation candidate onto glossed stem ዘነገሩከ, but competing parse(s) onto attested stem(s) ነገሩ, ነገሩክሙ whose gloss is unattested |
| በኃጢአትየ | 1 | segmentation candidate onto glossed stem ኃጢአትየ, but competing parse(s) onto attested stem(s) በኃጢአተ, በኃጢአት, ኃጢአተ, ኃጢአት whose gloss is unattested |
| ወዮፍታሔሃ | 1 | segmentation candidate onto glossed stem ዮፍታሔ, but competing parse(s) onto attested stem(s) ወዮፍታሔ whose gloss is unattested |
| ወተቀበልዎሙ | 1 | competing segmentations onto glossed stems: ተቀበለ, ወተቀበልዎ |
| ወአድኅኖሙ | 1 | segmentation candidate onto glossed stem ወአድኅኖ, but competing parse(s) onto attested stem(s) አድኅኖ, አድኅኖሙ whose gloss is unattested |
| ወፍሬሁኒ | 1 | competing segmentations onto glossed stems: ወፍሬ, ወፍሬሁ, ፍሬ, ፍሬሁ |
| ወየሐልዩ | 1 | segmentation candidate onto glossed stem የሐልዩ, but competing parse(s) onto attested stem(s) ሐልዩ whose gloss is unattested |
| ወበዕብን | 1 | segmentation candidate onto glossed stem ዕብነ, but competing parse(s) onto attested stem(s) በዕብነ, ዕብን whose gloss is unattested |
| ኢትበልዕ | 1 | competing segmentations onto glossed stems: በልዐ, በልዕ |
| በነቢይ | 1 | segmentation candidate onto glossed stem ነቢይ, but competing parse(s) onto attested stem(s) ነቢየ whose gloss is unattested |
| ወለብሩርኒ | 1 | competing segmentations onto glossed stems: ብሩር, ብሩርኒ |
| ወውሉደከ | 1 | competing segmentations onto glossed stems: ወውሉደ, ውሉደ |
| ወዘበጥዎሙ | 1 | competing segmentations onto glossed stems: ወዘበጠ, ወዘበጥዎ, ዘበጠ, ዘበጥዎሙ |
| ሀብትየ | 1 | competing segmentations onto glossed stems: ሀብተ, ሀብት |
| ወአዕዋም | 1 | competing segmentations onto glossed stems: አዕዋመ, አዕዋም |
| ወምንትኪ | 1 | competing segmentations onto glossed stems: ምንተ, ምንት, ወምንተ |
| ለዘይመጽእ | 1 | competing segmentations onto glossed stems: መጽአ, መጽእ, ዘይመጽአ, ይመጽአ |
| አዘዝክዎሙ | 1 | segmentation candidate onto glossed stem አዘዝከ, but competing parse(s) onto attested stem(s) አዘዝክዎ whose gloss is unattested |
| ወምስኪናንኒ | 1 | segmentation candidate onto glossed stem ወምስኪናን, but competing parse(s) onto attested stem(s) ምስኪናን, ወምስኪናነ whose gloss is unattested |
| ወኢሖርከ | 1 | competing segmentations onto glossed stems: ሖረ, ሖር, ወኢሖረ |
| ወሥጋሆሙኒ | 1 | competing segmentations onto glossed stems: ሥጋ, ሥጋሆሙ, ሥጋሆሙኒ, ወሥጋ, ወሥጋሆሙ |
| ወለብእሲ | 1 | competing segmentations onto glossed stems: ለብእሲ, ብእሲ |
| ወዕልወት | 1 | competing segmentations onto glossed stems: ዕልወተ, ዕልወት |
| ወኢያእመርዎ | 1 | competing segmentations onto glossed stems: ኢያእመርዎ, ወኢያእመረ |
| ኢፈራህክሙ | 1 | competing segmentations onto glossed stems: ኢፈራህከ, ፈራህ, ፈራህከ, ፈራህክሙ |
| ወኢሰምዑ | 1 | segmentation candidate onto glossed stem ኢሰምዑ, but competing parse(s) onto attested stem(s) ሰምዑ whose gloss is unattested |
| ወኢይብልዋ | 1 | competing segmentations onto glossed stems: ብል, ይብል |
| ተወከልክሙ | 1 | competing segmentations onto glossed stems: ተወከለ, ተወከልከ |
| እምዘርእየ | 1 | competing segmentations onto glossed stems: ርእየ, ዘርአ, ዘርእ |
| ወሶቤሃኒ | 1 | competing segmentations onto glossed stems: ሶቤ, ሶቤሃ |
| ክሣደክሙ | 1 | segmentation candidate onto glossed stem ክሣደከ, but competing parse(s) onto attested stem(s) ክሣደ whose gloss is unattested |
| ወለሰብእኒ | 1 | competing segmentations onto glossed stems: ለሰብአ, ሰብአ, ሰብእ, ሰብእኒ, ወለሰብእ |
| ወኪያሃ | 1 | competing segmentations onto glossed stems: ኪያ, ኪያሃ, ወኪያ |
| ወአፍርህዎሙ | 1 | competing segmentations onto glossed stems: አፍርሀ, አፍርህዎሙ, ወአፍርህዎ |
| ኢየዓቀብኩሙ | 1 | segmentation candidate onto glossed stem ዓቀብ, but competing parse(s) onto attested stem(s) ዓቀበ, ዓቀብኩ whose gloss is unattested |
| ወጽልዕ | 1 | segmentation candidate onto glossed stem ጽልዕ, but competing parse(s) onto attested stem(s) ጽልዐ whose gloss is unattested |
| ዓሠርክሙ | 1 | competing segmentations onto glossed stems: ዓሠረ, ዓሠር |
| ወኢያፈጥን | 1 | segmentation candidate onto glossed stem ኢያፈጥን, but competing parse(s) onto attested stem(s) ያፈጥን whose gloss is unattested |
| ወሰብእኒ | 1 | competing segmentations onto glossed stems: ሰብአ, ሰብእ, ሰብእኒ |
| ወኢኀደጋ | 1 | segmentation candidate onto glossed stem ኀደጋ, but competing parse(s) onto attested stem(s) ኢኀደጋ whose gloss is unattested |
| ወለእምነ | 1 | competing segmentations onto glossed stems: ለእመ, ለእምነ, እመ, እም |
| በመንግሥት | 1 | competing segmentations onto glossed stems: መንግሥተ, መንግሥት, በመንግሥተ |
| ወኢይሡዑ | 1 | competing segmentations onto glossed stems: ሡዑ, ኢይሡዑ, ይሡዑ |
| ዘፈጠርክዎሙ | 1 | competing segmentations onto glossed stems: ዘፈጠርከ, ፈጠርከ, ፈጠርክዎ |
| ወብድብድ | 1 | segmentation candidate onto glossed stem ብድብድ, but competing parse(s) onto attested stem(s) ብድብደ, ወብድብደ whose gloss is unattested |
| ዘበምድርኒ | 1 | competing segmentations onto glossed stems: ምድረ, ምድር, ምድርኒ, በምድርኒ |
| ወኢይምሕርዎሙ | 1 | competing segmentations onto glossed stems: ምሕረ, ወኢይምሕር, ወኢይምሕርዎ, ይምሕርዎሙ |
| ወቀተልዎሙ | 1 | competing segmentations onto glossed stems: ቀተለ, ቀተልዎ, ቀተልዎሙ, ወቀተልዎ |
| ለቤትየ | 1 | competing segmentations onto glossed stems: ለቤተ, ቤተ, ቤት |
| በተአምር | 1 | competing segmentations onto glossed stems: በተአምረ, ተአምረ, ተአምር |
| አፍራስየ | 1 | segmentation candidate onto glossed stem ፍራስ, but competing parse(s) onto attested stem(s) አፍራሰ, አፍራስ whose gloss is unattested |
| ወይበዝኅ | 1 | competing segmentations onto glossed stems: በዝኀ, በዝኅ |
| ዘአበሰነ | 1 | segmentation candidate onto glossed stem አበሰ, but competing parse(s) onto attested stem(s) ዘአበሰ whose gloss is unattested |
| በዘዘርአ | 1 | segmentation candidate onto glossed stem ዘርአ, but competing parse(s) onto attested stem(s) ዘዘርአ whose gloss is unattested |
| ወኢትንሥእዋ | 1 | segmentation candidate onto glossed stem ንሥእ, but competing parse(s) onto attested stem(s) ንሥእዋ whose gloss is unattested |
| በርኩ | 1 | competing segmentations onto glossed stems: በረ, በር |
| ወአልባሲሆሙኒ | 1 | competing segmentations onto glossed stems: አልባሲ, አልባሲሆሙ, ወአልባሲሆሙ |
| ለምንትኪ | 1 | competing segmentations onto glossed stems: ምንተ, ምንት |
| ዘትፈርሃኒ | 1 | competing segmentations onto glossed stems: ፈር, ፈርሃ |
| ወበቀቲለ | 1 | segmentation candidate onto glossed stem በቀቲለ, but competing parse(s) onto attested stem(s) ቀቲለ whose gloss is unattested |
| ወአሮን | 1 | segmentation candidate onto glossed stem አሮን, but competing parse(s) onto attested stem(s) ሮን whose gloss is unattested |
| ወይትናገሮሙ | 1 | segmentation candidate onto glossed stem ይትናገሮሙ, but competing parse(s) onto attested stem(s) ወይትናገሮ, ይትናገሮ whose gloss is unattested |
| ወበአእምሮ | 1 | competing segmentations onto glossed stems: በአእምሮ, አእምሮ |
| ኢይፈርህ | 1 | competing segmentations onto glossed stems: ኢይፈርሀ, ፈርሀ, ፈርህ |
| ርእይዎሙ | 1 | competing segmentations onto glossed stems: ርእየ, ርእይ, ርእይዎ |
| ወኢሰገዱ | 1 | segmentation candidate onto glossed stem ሰገዱ, but competing parse(s) onto attested stem(s) ኢሰገዱ whose gloss is unattested |
| ወለኃጥእ | 1 | competing segmentations onto glossed stems: ኃጥአ, ኃጥእ |
| ረሰይክዎሙ | 1 | competing segmentations onto glossed stems: ረሰይከ, ረሰይክዎ |
| ወአምዕዕዎ | 1 | competing segmentations onto glossed stems: አምዕዐ, አምዕዕዎ, ወአምዕዐ |
| ወአፍቅር | 1 | competing segmentations onto glossed stems: አፍቅር, ፍቅረ, ፍቅር |
| ወእምእዴሆሙ | 1 | segmentation candidate onto glossed stem እምእዴሆሙ, but competing parse(s) onto attested stem(s) እዴ, እዴሆሙ whose gloss is unattested |
| ይብልዕዎሙ | 1 | segmentation candidate onto glossed stem ይብልዕዎ, but competing parse(s) onto attested stem(s) ብልዐ, ብልዕዎ whose gloss is unattested |
| ኪያከኒ | 1 | competing segmentations onto glossed stems: ኪያ, ኪያከ |
| ወምክር | 1 | competing segmentations onto glossed stems: ምክር, ወምክረ |
| ወአብርሃምኒ | 1 | competing segmentations onto glossed stems: አብርሃም, አብርሃምኒ, ወአብርሃም |
| ተኀድግዎ | 1 | segmentation candidate onto glossed stem ተኀድገ, but competing parse(s) onto attested stem(s) ተኀድግ whose gloss is unattested |
| ዘትዘርዕ | 1 | competing segmentations onto glossed stems: ዘርዐ, ዘርዕ |
| ኢለምኒ | 1 | competing segmentations onto glossed stems: ለመ, ለም |
| ወለሳኦልኒ | 1 | competing segmentations onto glossed stems: ለሳኦል, ሳኦል, ሳኦልኒ, ወለሳኦል |
| ለአግብርት | 1 | segmentation candidate onto glossed stem ለአግብርተ, but competing parse(s) onto attested stem(s) አግብርተ, አግብርት whose gloss is unattested |
| ዘአመጽእ | 1 | competing segmentations onto glossed stems: መጽአ, መጽእ, አመጽእ |
| ወዘገዳም | 1 | competing segmentations onto glossed stems: ዘገዳመ, ገዳም |
| ወሖርከ | 1 | competing segmentations onto glossed stems: ሖረ, ሖር, ወሖረ, ወሖር |
| ወአምሳል | 1 | competing segmentations onto glossed stems: አምሳለ, አምሳል, ወአምሳለ |
| ወኢይበልዕ | 1 | competing segmentations onto glossed stems: በልዐ, በልዕ |
| ወትሴሰይ | 1 | segmentation candidate onto glossed stem ሴሰየ, but competing parse(s) onto attested stem(s) ትሴሰይ whose gloss is unattested |
| ወአፍርህዎ | 1 | segmentation candidate onto glossed stem አፍርሀ, but competing parse(s) onto attested stem(s) ፍርህዎ whose gloss is unattested |
| ዘበሰማያትኒ | 1 | competing segmentations onto glossed stems: ሰማያተ, ሰማያት |
| ወሶር | 1 | competing segmentations onto glossed stems: ሶረ, ሶር |
| ወኢንሰምዕ | 1 | competing segmentations onto glossed stems: ሰምዐ, ሰምዕ |
| በመዓልት | 1 | segmentation candidate onto glossed stem መዓልት, but competing parse(s) onto attested stem(s) መዓልተ whose gloss is unattested |
| በሕዝብ | 1 | competing segmentations onto glossed stems: ሕዝበ, ሕዝብ |
| ትፈርህ | 1 | competing segmentations onto glossed stems: ፈርሀ, ፈርህ |
| ዘይዘርዕ | 1 | competing segmentations onto glossed stems: ዘርዐ, ዘርዕ |
| ዘይሁብዎ | 1 | segmentation candidate onto glossed stem ይሁብዎ, but competing parse(s) onto attested stem(s) ዘይሁብ, ይሁብ whose gloss is unattested |
| ዘአገብርዎሙ | 1 | competing segmentations onto glossed stems: ገብረ, ገብር |
| ወበእንቲአሆሙ | 1 | competing segmentations onto glossed stems: በእንቲአሆሙ, እንቲአሆሙ |
| ወኢትፍቱ | 1 | segmentation candidate onto glossed stem ፍቱ, but competing parse(s) onto attested stem(s) ኢትፍቱ whose gloss is unattested |
| ፀሐይኒ | 1 | competing segmentations onto glossed stems: ፀሐየ, ፀሐይ |
| ሀብዎሙ | 1 | segmentation candidate onto glossed stem ሀብዎ, but competing parse(s) onto attested stem(s) ሀበ, ሀብ whose gloss is unattested |
| ወለባዕዳን | 1 | segmentation candidate onto glossed stem ባዕዳነ, but competing parse(s) onto attested stem(s) ለባዕዳን, ባዕዳን whose gloss is unattested |
| ወለምድርኒ | 1 | competing segmentations onto glossed stems: ለምድረ, ለምድርኒ, ምድረ, ምድር, ምድርኒ, ወለምድር |
| ወሤመከ | 1 | segmentation candidate onto glossed stem ሤመከ, but competing parse(s) onto attested stem(s) ሤመ, ወሤመ whose gloss is unattested |
| ዘአምጽእ | 1 | competing segmentations onto glossed stems: አምጽአ, ዘአምጽአ |
| ወወደዮሙ | 1 | competing segmentations onto glossed stems: ወወደዮ, ወደዮሙ, ደዮ |
| ይሰብሕዎ | 1 | segmentation candidate onto glossed stem ሰብሐ, but competing parse(s) onto attested stem(s) ሰብሕዎ whose gloss is unattested |
| በኵነኔየ | 1 | competing segmentations onto glossed stems: በኵነኔ, ኵነኔ, ኵነኔየ |
| ዘይነሥኦ | 1 | segmentation candidate onto glossed stem ነሥኦ, but competing parse(s) onto attested stem(s) ይነሥኦ whose gloss is unattested |
| ዘይረትዕ | 1 | segmentation candidate onto glossed stem ረትዐ, but competing parse(s) onto attested stem(s) ይረትዕ whose gloss is unattested |
| ዘይገብርዎ | 1 | competing segmentations onto glossed stems: ይገብረ, ገብረ, ገብር |
| ወአሮንሃ | 1 | competing segmentations onto glossed stems: አሮን, አሮንሃ, ወአሮን |
| ዘዕፁብ | 1 | segmentation candidate onto glossed stem ዕፁብ, but competing parse(s) onto attested stem(s) ዕፁበ whose gloss is unattested |
| ወመሥዋዕትኒ | 1 | competing segmentations onto glossed stems: መሥዋዕተ, መሥዋዕት, ወመሥዋዕተ |
| ወበዘይትፈቀድ | 1 | segmentation candidate onto glossed stem ዘይትፈቀድ, but competing parse(s) onto attested stem(s) በዘይትፈቀድ whose gloss is unattested |
| በዘአልቦሙ | 1 | competing segmentations onto glossed stems: በዘአልቦ, አልቦ |
| ወአመኒ | 1 | competing segmentations onto glossed stems: አመ, አመኒ, ወአመ |
| ወኢይፈርህ | 1 | competing segmentations onto glossed stems: ኢይፈርሀ, ኢይፈርህ, ፈርሀ, ፈርህ |
| እምሥጋሆሙ | 1 | competing segmentations onto glossed stems: ሥጋ, ሥጋሆሙ, እምሥጋ |
| አቍፅል | 1 | segmentation candidate onto glossed stem ቍፅል, but competing parse(s) onto attested stem(s) ቍፅለ whose gloss is unattested |
| ወሰብኦሙ | 1 | competing segmentations onto glossed stems: ሰብ, ሰብኦሙ, ወሰበ |
| አጋእዝትየ | 1 | segmentation candidate onto glossed stem አጋእዝት, but competing parse(s) onto attested stem(s) አጋእዝተ whose gloss is unattested |
| ወይሰብሖ | 1 | segmentation candidate onto glossed stem ሰብሖ, but competing parse(s) onto attested stem(s) ይሰብሖ whose gloss is unattested |
| ዘነገሮሙ | 1 | segmentation candidate onto glossed stem ዘነገሮ, but competing parse(s) onto attested stem(s) ነገሮ, ነገሮሙ whose gloss is unattested |
| እስራኤልኒ | 1 | segmentation candidate onto glossed stem እስራኤል, but competing parse(s) onto attested stem(s) እስራኤለ whose gloss is unattested |
| ወበትሕትናሁ | 1 | competing segmentations onto glossed stems: በትሕትና, ትሕትና |
| ወዓበይት | 1 | segmentation candidate onto glossed stem ዓበይት, but competing parse(s) onto attested stem(s) ወዓበይተ, ዓበይተ whose gloss is unattested |
| ወላህያት | 1 | competing segmentations onto glossed stems: ላህያተ, ላህያት |
| ወኢተዓደውክሙ | 1 | competing segmentations onto glossed stems: ተዓደወ, ኢተዓደወ, ወኢተዓደወ |
| ወይወድየከ | 1 | segmentation candidate onto glossed stem ወደ, but competing parse(s) onto attested stem(s) ወድ, ወድየ whose gloss is unattested |
| ዘለኵሉ | 1 | competing segmentations onto glossed stems: ለኵሉ, ኵሉ |
| ወትሑር | 1 | segmentation candidate onto glossed stem ትሑር, but competing parse(s) onto attested stem(s) ሑር whose gloss is unattested |
| ወዕቡይ | 1 | segmentation candidate onto glossed stem ዕቡይ, but competing parse(s) onto attested stem(s) ዕቡየ whose gloss is unattested |
| ወኢሖረት | 1 | segmentation candidate onto glossed stem ኢሖረት, but competing parse(s) onto attested stem(s) ሖረት whose gloss is unattested |
| ወለውእቱ | 1 | competing segmentations onto glossed stems: ለውእቱ, ውእቱ |
| ዘይሁቦሙ | 1 | competing segmentations onto glossed stems: ዘይሁቦ, ይሁቦ, ይሁቦሙ |

### Recorded-target class A — Kit-ruling chains (target unglossed): 200 forms / 208 tokens

The analysis itself is Kit-ruled; only the target's gloss is missing. Candidate = the target's eventual gloss, carried through the recorded chain.

ተኃልፉ (2) → ተኀልፉ, ተዓሠዩ (2) → ተዓበዩ, አሰይፍቲሆሙ (2) → አስይፍቲሆሙ, ወየኀዝኑ (2) → ወየኀዝ, ወያወርደከ (2) → ወያወርዱከ, ወፈንቶስ (2) → ወፈንሐስ, ዘኢይትኋለቍ (2) → ዘኢይትኌለቍ, ይትለዓክ (2) → ይትለአክ, ህየንቲሁ (1) → ህየንቴሁ, ለባሕተቱ (1) → ለባሕቲቱ, ለኄራንሂ (1) → ለኄራን, ለአማላክት (1) → ለአማልክት, ለአቢራት (1) → ለአቤራት, ለኣጢአቱ (1) → ለኃጢአቱ, ለእግዝኢአብሔር (1) → ለእግኢአብሔር, ለከይሱ (1) → ለከይሲ, ለዕጐለ (1) → ለዕጓለ, መምዕለይ (1) → መምዕላይ, መቃስመ (1) → መቃስም, መቃብዮስ (1) → መቃርዮስ, መቃጽሐ (1) → መጽሐ, መዋጽሕቲሆሙ (1) → መዋቅሕቲሆሙ, መጸብሐን (1) → መጸብሓን, ማኀደረክሙ (1) → ማኀበረክሙ, ምስሕ (1) → ምስሐ, ሞትክሙሰ (1) → ሞትክሙ, ሠገላቲሆሙ (1) → ሠረገላቲሆሙ, ርሰይክዎሙ (1) → ረሰይክዎሙ, ሲሰይክዎሙ (1) → ረሰይክዎሙ, ቀርኔዎን (1) → ወቀርኔዎን, ቅፍርናሆሙ (1) → ቅፍርናሆም, በ1ገጽ (1) → በገጽ, በመሰጴጦምያ (1) → በመስጴጦምያ, በበሊዓ (1) → በበሊዕ, በበዲር (1) → በበትር, በኢያምሮ (1) → በኢያእምሮ, በእያእምሮ (1) → በኢያእምሮ, በክድሜክሙ (1) → በቅድሜክሙ, በፀዓትከ (1) → ፀዓተ, በፆሕብ (1) → በርሕብ, ባላዕነ (1) → በላዕነ, ተሐይጠት (1) → ተመይጠት, ተመኀደቡ (1) → ተመንደቡ, ተኃጉሉ (1) → ተኃጕሉ, ተዓገሡኒ (1) → ተዓገሠኒ, ተዓገሡኬ (1) → ተዐገሡኬ, ታመልኮሙ (1) → ወታመልኮሙ, ታነውህ (1) → ታነቅህ, ትትሜክሂ (1) → ትትሜክሑ, ትትነሣ (1) → ትትነሣእ, ትትዓበይ (1) → ዓበየ, ትትፌጻሕ (1) → ትትፌሣሕ, ኃላፍያን (1) → ኃላፍያነ, ኃዲገክሙ (1) → ኃደገክሙ, ነርፍስየ (1) → ነፍስየ, ነድስክሙ (1) → ነፍስክሙ, አሀብክዎ (1) → አሀብከ, አማላክት (1) → አማላክተ, አማሰንኮ (1) → አማሰንዋ, አምፅዓኒ (1) → አምፅዐኒ, አሠምርዎ (1) → አአምርዎ, አርጤክሰስ (1) → አርጤክስስ, አስሐተኮሙ (1) → አስሐተቶሙ, አኀለቆሙ (1) → አኀልቆሙ, አኃዝኩ (1) → አኃዘ, አንግሦተ (1) → አንግሦ, አእመርከሰ (1) → አእመርከ, አውዓይከነ (1) → አውዓየ, አድዋሌሆሙ (1) → አድዋሊሆሙ, አድዋሌክሙ (1) → አድዋሊክሙ, ኢየሐወሩ (1) → ኢየሐውሩ, ኢየኃፍሮ (1) → ኢየኃፍር, ኢየዓቡ (1) → ኢየሀቡ, ኢያሠንየ (1) → ኢያሠነየ, ኢያስትቱ (1) → ኢያስትቶ, ኢያብቍሉ (1) → ኢያብዕሉ, ኢያነድዩ (1) → ወኢያነድዩ, ኢያጠብዑ (1) → ወያጠብዑ, ኢይትኃሥሥ (1) → ኢይትኃሠሥ, ኢይትዓደወ (1) → ኢይትዓደዎ, ኢይወፍዕ (1) → ኢይወፅዕ, ኢይድኃኑ (1) → ኢይድኅኑ, እም2ዘመደ (1) → እምዘመደ, እምሰቲሆሙ (1) → እምስቲሆሙ, እምታዕሉ (1) → እምላዕሉ, እምአይንቲነ (1) → እምአዕይንቲነ, እትመዓዖሙ (1) → ይትመዓዖሙ, እከልዕ (1) → እበልዕ, እያምጻእክምዎ (1) → ኢያምጻእክምዎ, እፈድየኪ (1) → እፈድየከ, ኦምእዴየ (1) → እምእዴየ, ካልዓመ (1) → ካልዓ, ወ2በአምሳለ (1) → ወበአምሳለ, ወሀያድያነ (1) → ወሀያድያን, ወለአድምሰ (1) → ወለአዳምሰ, ወለእኀስሳ (1) → ወለእንስሳ, ወለዓዕዋፍ (1) → ወለአዕዋፍ, ወለዕፃዳቲሆሙ (1) → ወአዕፃዳቲሆሙ, ወመሰንቅ (1) → ወመሰንቆ, ወሥሙራነ (1) → ወሥሙራት, ወስአንብዓ (1) → ወበአንብዓ, ወቃየንስ (1) → ወቃየንሰ, ወበ1ቃል (1) → ወበቃል, ወበበአድዋሌሆሙ (1) → ወበበአድዋሊሆሙ, ወበውኅዳተ (1) → ወበውኅደተ, ወበዓታት (1) → ወበዓታተ, ወበፀዓቶሙ (1) → ወበልዓቶሙ, ወባዕደንሂ (1) → ወባዕዳንሂ, ወብነከመ (1) → ወነከመ, ወተሐቀፎሙ (1) → ወሐቀፎሙ, ወታኅሥር (1) → ኢታኅሥር, ወትርዓይ (1) → ወትርአይ, ወትትማላዕ (1) → ወትትበላዕ, ወትትኳነን (1) → ወይትኳነን, ወትኬልሎ (1) → ወትኬልሕ, ወትጢይቆ (1) → ወትጠይቆ, ወነሳሕክሙ (1) → ነሳሕከ, ወአህደር (1) → ወአህደረ, ወአልዓልከ (1) → ወአልዓለ, ወአትናውያን (1) → ወአሞናውያን, ወአዘዞሙኢ (1) → ወአዘዞሙ, ወኢተቀብዓት (1) → ወተቀብዓት, ወኢታንጥዩ (1) → ወኢታንጥዩጁ, ወኢትትሐይ (1) → ወኢትትሐሠይ, ወኢክህሎሙ (1) → ወኢተክህሎሙ, ወኢያሠነይከ (1) → ኢያሠነየ, ወኢያሠነይኪ (1) → ኢያሠነየ, ወኢያስተፌሥሐ (1) → ወኢያስተፌሥሕ, ወኢይሠሃሎን (1) → ወኢይሠሃሎሙ, ወኢይትዓተቱ (1) → ወኢይትአተቱ, ወእምድሬሁሰ (1) → ወእምድኅሬሁሰ, ወእትቤከለኪ (1) → ወእትቤቀለኪ, ወእቶስሕ (1) → ወእኔስሕ, ወወራውረ (1) → ወወራውሬ, ወውሰት (1) → ውሰተ, ወዕፄይያተ (1) → ወዕፄያተ, ወያፈክሮሙ (1) → ወያፈቅሮሙ, ወይሁድ (1) → ይሁደ, ወይተነሣእ (1) → ወይትነሣእ, ወይትለዓክዎ (1) → ወይትለአክዎ, ወይትናኣገሮሙ (1) → ወይትናገሮሙ, ወይኋልቆሙ (1) → ወይኌልቆሙ, ወይናዝዙ (1) → ወይናዝዛ, ወይዒምፁ (1) → ወይዔምፁ, ወይጸይዎሙ (1) → ወይደይዎሙ, ወዱግና (1) → ወዴግና, ወጻላእቶሙ (1) → ወጻላእቶሙኒ, ወጽልሕዋነ (1) → ወጽልሕዋን, ወጽንንዐ (1) → ወጽንዐ, ውርሑቃነ (1) → ርሑቃነ, ውኅጠቶሙ (1) → ወውኅጠቶሙ, ዓሠነይከ (1) → አሠነይከ, ዓበይክሙ (1) → ዓበየ, ዕቢራተ (1) → ዕቤራተ, ዕጣኖሙ (1) → ዕቶኖሙ, ዘመርውል (1) → ዘመርጡል, ዘሰትየተ (1) → ዘሰትየ, ዘተከልካ (1) → ዘተከልከ, ዘችንገለ (1) → ዘመንገለ, ዘአለሐቶሙ (1) → ዘአስሐቶሙ, ዘአምዓዕኩ (1) → ዘአምጻዕኩ, ዘኢያሠነይክሙ (1) → ኢያሠነየ, ዘእቅሥፍ (1) → ዘእቀሥፍ, ዘእኳንን (1) → ዘእኴንን, ዘእፈዱ (1) → ዘእፈዲ, ዘዚእክሙ (1) → ዘዚእከ, ዘየዓክብ (1) → ዘየዓቅብ, ዘያስተርአ (1) → ዘያስተርኢ, ዘይሥዕሮ (1) → ወይሥዕሮ, ዘይገብሩን (1) → ዘይገብሩ, ዘይጼጉ (1) → ዘይጼሊ, የኃዝነኒ (1) → የሐዝነኒ, የኃድገከ (1) → የኀድገከ, የዓምፁ (1) → የዓምዑ, የዓብዮሙ (1) → የዐብዮሙ, የዓክቡ (1) → የዓቅቡ, ያበቍ (1) → ያበቁ, ያነግሦሙ (1) → ያነግፎሙ, ያወጽኦን (1) → ያወጽኦሙ, ያውሥኡክሙ (1) → አውሥኡክሙ, ያዕክዩ (1) → ያአክዩ, ያገኤብር (1) → ያገብር, ይሞቅሶሙ (1) → ይሞቅሖሙ, ይረእይዎሙ (1) → ይሬእይዎሙ, ይበቍልኬ (1) → ይበቍል, ይትአኃዝ (1) → አኃዘ, ይትዔየሩ (1) → ይትዔየሩከ, ይኀድግዎሙ (1) → ይኅድግዎሙ, ይኳንነከ (1) → ይኴንነከ, ይዕቅቡ (1) → ይዕቀቡ, ይጠሐሉ (1) → ይምሐሉ, ይጸብዑከ (1) → ይጸውዑከ, ድፈቂቀ (1) → ድቂቀ, ጋኒነ (1) → ጋኔነ, ግብሩን (1) → ግብሩ, ጣዖቶም (1) → ጣዖቶሙ, ጥፍዕክሙ (1) → ግፍዕክሙ, ጸዋጋነ (1) → ጸዋጋን, ጹሙኦ (1) → ጹሙአ, ፈታዕብዩ (1) → ኢታዕብዩ

### Recorded-target class B — builder-recorded chains (target unglossed): 621 forms / 1467 tokens

እምኀበ (35) → ኀበ, ወአነሂ (27) → አነሂ, ወእመሂ (27) → እመሂ, ይገብሩ (26) → ገብሩ, ወከማሁ (25) → ከማሁ, ወአንተሰ (24) → አንተሰ, ልቦሙ (21) → ልቦ, መላእክት (19) → መላእክተ, ኀቤሁ (19) → ኀቤ, ወእሙንቱሰ (18) → እሙንቱሰ, ይኩን (18) → ኩን, እምትእዛዙ (16) → ትእዛዙ, ወእለሰ (16) → እለሰ, ዘገብሩ (16) → ገብሩ, ወሖሩ (14) → ሖሩ, ፀሮሙ (13) → ፀሮ, ወውእቱሰ (12) → ውእቱሰ, በዓመፃ (10) → ዓመፃ, አኮኑ (10) → ኮኑ, በትእዛዙ (9) → ትእዛዙ, ኃጕል (9) → ኃጕለ, አጋንንት (9) → አጋንንተ, እኪት (9) → እኪተ, ዘዚአሆሙ (9) → ዚአሆሙ, መቃብር (8) → መቃብረ, ሠናያን (8) → ሠናያነ, ርእሶሙ (8) → ርእሶ, ንዋዮሙ (8) → ንዋዮ, አሕዛብ (8) → አሕዛበ, አራዊት (8) → አራዊተ, አዘዞሙ (8) → አዘዞ, እኩያን (8) → እኩያነ, ፍኖቶሙ (8) → ፍኖቶ, ብሔሮሙ (7) → ብሔሮ, ኀቤሆሙ (7) → ኀቤ, አሐተ (7) → ሐተ, አዕይንቲሆሙ (7) → አዕይንቲ, አድባር (7) → አድባረ, ወአንሰ (7) → አንሰ, ወውእተ (7) → ውእተ, ወገብሩ (7) → ገብሩ, ዓላውያን (7) → ዓላውያነ, ዓቢይ (7) → ዓቢየ, ፈቃዶሙ (7) → ፈቃዶ, ቃሎሙ (6) → ቃሎ, በቃለ (6) → ቃለ, አማልክት (6) → አማልክተ, ወሀሎ (6) → ሀሎ, ወቦቱ (6) → ቦቱ, ዘፈጠሮ (6) → ፈጠሮ, ያፈቅሮሙ (6) → ያፈቅሮ, ጸሎቶሙ (6) → ጸሎቶ, ቅድስት (5) → ቅድስተ, ነፍሳቲሆሙ (5) → ነፍሳቲ, ኢኮኑ (5) → ኮኑ, ከማሁኪ (5) → ከማሁ, ከዋክብት (5) → ከዋክብተ, ወመጠዉ (5) → መጠዉ, ወሥርዓቶ (5) → ሥርዓቶ, ወትትፈደይ (5) → ትትፈደይ, ወየሐውር (5) → የሐውር, ወይሁብ (5) → ይሁብ, ለአስሕቶ (4) → አስሕቶ, ሠራዊት (4) → ሠራዊተ, ስሕትክሙ (4) → ስሕተ, በቅድሜሁ (4) → ቅድሜሁ, በቅድሜከ (4) → ቅድሜከ, ባረኮሙ (4) → ባረኮ, ኀቤየ (4) → ኀቤ, ነፍሳት (4) → ነፍሳተ, አበዊነ (4) → አበዊ, ኢገብሩ (4) → ገብሩ, ወትከውን (4) → ትከውን, ወአዋልዲሆሙ (4) → አዋልዲሆሙ, ወከዋክብተ (4) → ከዋክብተ, ወየዓቅቡ (4) → የዓቅቡ, ወይሠውዑ (4) → ይሠውዑ, ይሑሩ (4) → ሑሩ, ይመጽኡ (4) → መጽኡ, ደቂቆሙ (4) → ደቂቆ, ገጾሙ (4) → ገጾ, ፈቃደከ (4) → ፈቃደ, ለምውታን (3) → ምውታን, ለንጉሦሙ (3) → ንጉሦሙ, ለአማልክቲሁ (3) → አማልክቲሁ, ለአግዚአብሔር (3) → አግዚአብሔር, ምግባሪክሙ (3) → ምግባሪከ, በውስቴታ (3) → ውስቴታ, በፈቃደ (3) → ፈቃደ, ብዙኃነ (3) → ብዙኃ, ትግበር (3) → ግበር, ኀቤሃ (3) → ኀቤ, ኃይሎሙ (3) → ኃይሎ, ኃጢአት (3) → ኃጢአተ, ነስሕ (3) → ነስሐ, አድኀኖሙ (3) → አድኀኖ, ኢሀሎከ (3) → ኢሀሎ, ኢይት (3) → ይት, ኢይትዓደዉ (3) → ይትዓደዉ, ከርሦሙ (3) → ከርሦ, ክብሮሙ (3) → ክብሮ, ወትእዛዞ (3) → ትእዛዞ, ወኃጢአተ (3) → ኃጢአተ, ወነሥኡ (3) → ነሥኡ, ወንሕነሰ (3) → ንሕነሰ, ወአንስተ (3) → አንስተ, ወአውየዉ (3) → አውየዉ, ወኢስሕቱ (3) → ስሕቱ, ወእንተ (3) → እንተ, ወኮኑ (3) → ኮኑ, ወዓላውያን (3) → ዓላውያን, ወዓቀቡ (3) → ዓቀቡ, ወየዓቅብ (3) → የዓቅብ, ወያነሥእ (3) → ያነሥእ, ወይቤሉ (3) → ይቤሉ, ወይትፌሥሑ (3) → ይትፌሥሑ, ዘውስቴታ (3) → ውስቴታ, ዘዘራዕከ (3) → ዘራዕከ, ዘይደሉ (3) → ይደሉ, የአምኑ (3) → አምኑ, ይበልዑ (3) → በልዑ, ይዕቀቡ (3) → ዕቀቡ, ጸዋጋን (3) → ጸዋጋነ, ፍርሃት (3) → ፍርሃተ, ሀለዎሙ (2) → ሀለዎ, ሀሎከ (2) → ሀሎ, ለመዛግብተ (2) → መዛግብተ, ለስሙ (2) → ስሙ, ለስብሐቲሁ (2) → ስብሐቲሁ, ለባሕቲቱ (2) → ባሕቲቱ, ለነፍሱ (2) → ነፍሱ, ለእንተ (2) → እንተ, ለዕቡያን (2) → ዕቡያን, ለደቂቁ (2) → ደቂቁ, መድኃኒት (2) → መድኃኒተ, መጻሕፍት (2) → መጻሕፍተ, ሠናያት (2) → ሠናያተ, ሰዓት (2) → ሰዓተ, ስሞሙ (2) → ስሞ, ቃለከ (2) → ቃለ, በልቡ (2) → ልቡ, በመዋዕለ (2) → መዋዕለ, በቃሉ (2) → ቃሉ, በኆፃ (2) → ኆፃ, በእደዊሁ (2) → እደዊሁ, በገቢረ (2) → ገቢረ, በገባርያነ (2) → ገባርያነ, ቤቶሙ (2) → ቤቶ, ትበልዑ (2) → በልዑ, ኀቤከ (2) → ኀቤ, ኃዘን (2) → ኃዘነ, አሜሃኪ (2) → አሜሃ, አምዕዑኒ (2) → አምዕዑ, አበዩኒ (2) → አበዩ, አኃው (2) → ኃው, አእምርኪ (2) → አእምር, አዕዋፍ (2) → አዕዋፈ, አድኃኖሙ (2) → አድኃኖ, አግብዖ (2) → አግብኦ, ኢሀሎ (2) → ሀሎ, ኢተወከሉ (2) → ተወከሉ, ኢተዓደዉ (2) → ተዓደዉ, ኢንትነሣእ (2) → ንትነሣእ, ኢዓቀበ (2) → ዓቀበ, ኢያከብሩኒ (2) → ያከብሩኒ, እምብዝኃ (2) → ብዝኃ, እምድረ (2) → ድረ, እደዊክሙ (2) → እደዊከ, ወለኃጥአንሰ (2) → ኃጥአንሰ, ወለአራዊት (2) → ለአራዊት, ወሕጎ (2) → ሕጎ, ወመቃብዮስ (2) → መቃብዮስ, ወመጽኡ (2) → መጽኡ, ወቃለ (2) → ቃለ, ወቈላተ (2) → ቈላተ, ወበሥርዓትየ (2) → በሥርዓትየ, ወበዓውደ (2) → በዓውደ, ወተቀጥቀጡ (2) → ተቀጥቀጡ, ወተካየደ (2) → ተካየደ, ወነበሩ (2) → ነበሩ, ወአመሂ (2) → አመሂ, ወአራዊተ (2) → አራዊተ, ወአበዩ (2) → አበዩ, ወአባግዓ (2) → አባግዓ, ወአዕባነ (2) → አዕባነ, ወአዝማዲሆሙ (2) → አዝማዲሆሙ, ወአድኃኖ (2) → አድኃኖ, ወኢተዓደዉ (2) → ተዓደዉ, ወኢኃደገ (2) → ኃደገ, ወኢያትረፉ (2) → ኢያትረፉ, ወእምትእዛዙ (2) → እምትእዛዙ, ወእገሪሁ (2) → እገሪሁ, ወዓበይተ (2) → ዓበይተ, ወዓፀደ (2) → ዓፀደ, ወየኃድር (2) → የኃድር, ወያመልክዎ (2) → ያመልክዎ, ወያመልኮሙ (2) → ያመልኮ, ወይሬእዩ (2) → ይሬእዩ, ወይሴስዮሙ (2) → ይሴስዮሙ, ወይቀውሙ (2) → ይቀውሙ, ወይበክዩ (2) → ይበክዩ, ወይት (2) → ይት, ወይትናዘዙ (2) → ይትናዘዙ, ወገባርያነ (2) → ገባርያነ, ወገጾ (2) → ገጾ, ወጻድቃንሰ (2) → ጻድቃንሰ, ዓመፃሁ (2) → ዓመፃ, ዘሀሎ (2) → ሀሎ, ዘሞዓብ (2) → ሞዓብ, ዘስሕቱ (2) → ስሕቱ, ዘኃረየ (2) → ኃረየ, ዘንተኪ (2) → ዘንተ, ዘኢያሠነዩ (2) → ኢያሠነዩ, ዘከማከ (2) → ከማከ, ዘያስተርኢ (2) → ያስተርኢ, ዘይሁብ (2) → ይሁብ, ዘይሠውዑ (2) → ይሠውዑ, ዘይከውን (2) → ይከውን, ዘገብረት (2) → ገብረት, ዘገብሮ (2) → ገብሮ, ዘጌሠመ (2) → ጌሠመ, ዘፈቀዱ (2) → ፈቀዱ, የሐዩ (2) → ሐዩ, ያፈቅሩኒ (2) → ያፈቅሩ, ይትቤቀሎሙ (2) → ይትቤቀሎ, ይነግሡ (2) → ነግሡ, ይከውኖሙ (2) → ይከውኖ, ይፍዲከ (2) → ይፍዲ, ደመናት (2) → ደመናተ, ደሞሙ (2) → ደሞ, ሀለዉከ (1) → ሀለዉ, ሀሎኩ (1) → ሀሎ, ሀበኒ (1) → ሀበ, ሄራን (1) → ኄራን, ለልቡ (1) → ልቡ, ለሕዝቡ (1) → ሕዝቡ, ለሕጉ (1) → ሕጉ, ለመላእክተ (1) → መላእክተ, ለመርዶክዮስ (1) → መርዶክዮስ, ለመዓትየ (1) → መዓትየ, ለመዓዛ (1) → መዓዛ, ለርሁባን (1) → ለርኁባን, ለሲሳየ (1) → ሲሳየ, ለቃለ (1) → ቃለ, ለቃሉ (1) → ቃሉ, ለቃሎ (1) → ቃሎ, ለአማልክቲሆሙ (1) → አማልክቲሆሙ, ለአራዊተ (1) → አራዊተ, ለአበ (1) → አበ, ለአኃዊሆሙ (1) → አኃዊሆሙ, ለአዕዋፈ (1) → አዕዋፈ, ለከዋክብተ (1) → ከዋክብተ, ለወይኖሙ (1) → ወይኖሙ, ለውእቱሰ (1) → ውእቱሰ, ለዓመፃ (1) → ዓመፃ, ለዓቀብተ (1) → ዓቀብተ, ለዓፀደ (1) → ዓፀደ, ለዕቤራተ (1) → ዕቤራተ, ለዘኢየዓቀቡ (1) → ዓቀቡ, ለዘዘራዕከ (1) → ዘዘራዕከ, ለዘፈጠሮ (1) → ዘፈጠሮ, ለዝ (1) → ለዘ, ለገቢረ (1) → ገቢረ, ለገጾ (1) → ገጾ, ለፈጣሬ (1) → ፈጣሬ, ሐመይዎሙ (1) → ሐመይዎ, ሕያዋን (1) → ሕያዋነ, መዋዕለኒ (1) → መዋዕለ, መዋዕሊክሙ (1) → መዋዕሊከ, መዳልው (1) → መዳልወ, ምሬት (1) → ምሬተ, ምግባራት (1) → ምግባራተ, ሞዓብኒ (1) → ሞዓብ, ርትእት (1) → ርትዕት, ርኢኩ (1) → ርኢ, ሰማዕከ (1) → ሰማዕ, ስሕተከ (1) → ስሕተ, ስዕለቶሙ (1) → ስእለቶሙ, ቀተሎሙ (1) → ቀተሎ, ቀደምትከ (1) → ቀደምት, ቀዳሜሁ (1) → ቀዳሜ, ቃሎኒ (1) → ቃሎ, ቅኔክሙ (1) → ቅኔ, በሐዊረ (1) → ሐዊረ, በመታክፍቲሆሙ (1) → መታክፍቲሆሙ, በመዋዕሊሁ (1) → መዋዕሊሁ, በሞቶሙ (1) → ሞቶሙ, በረዓደ (1) → ረዓደ, በርዕየተ (1) → በርእየተ, በስብሐቲሁ (1) → ስብሐቲሁ, በቃሎ (1) → ቃሎ, በቅድሜሆሙ (1) → ቅድሜሆሙ, በብዝኃ (1) → ብዝኃ, በተግባሩ (1) → ተግባሩ, በትሑታን (1) → ትሑታን, በትእዛዛቲሁ (1) → ትእዛዛቲሁ, በኃጢአተ (1) → ኃጢአተ, በነሢኦ (1) → ነሢኦ, በነፍሱ (1) → ነፍሱ, በአልባሰ (1) → አልባሰ, በአማልክቲሁ (1) → አማልክቲሁ, በክነፊሆሙ (1) → ክነፊሆሙ, በዓውደ (1) → ዓውደ, በዘርኡ (1) → ዘርኡ, በዘወሀቦሙ (1) → ዘወሀቦሙ, በዘያጠፍዖሙ (1) → ያጠፍዖሙ, በዘይኴንኖሙ (1) → ይኴንኖሙ, በጽንዓ (1) → ጽንዓ, በፅንዓ (1) → በጽንዓ, በፍሬያተ (1) → ፍሬያተ, ብዙኃን (1) → ብዙኃነ, ተዓውርከ (1) → ተዓውር, ተፈሣሕነ (1) → ተፈሣሕ, ትርኢ (1) → ርኢ, ትሰማዕ (1) → ሰማዕ, ትበጽሑ (1) → በጽሑ, ትትነሣዕ (1) → ትትነሣእ, ትዕቀብ (1) → ዕቀብ, ትፈድዮሙ (1) → ትፈድዮ, ኀቤኪ (1) → ኀቤ, ኃላፊት (1) → ኃላፊተ, ኅሥርት (1) → ኅሥርተ, ኅድግዎ (1) → ኅድግ, ነፍሣቲሆሙ (1) → ነፍሳቲሆሙ, ንሑር (1) → ሑር, ንሕነሰኪ (1) → ንሕነሰ, ንስማዕ (1) → ስማዕ, ንዑሳን (1) → ንዑሳነ, አለከ (1) → አለ, አልህምቲክሙ (1) → አልህምቲከ, አርኢ (1) → ርኢ, አብዝኃ (1) → ብዝኃ, አብያት (1) → አብያተ, አኀበ (1) → ኀበ, አንብብ (1) → ንብብ, አንተሒ (1) → አንተሂ, አዕይንቲከ (1) → አዕይንቲ, አድኅኑ (1) → ድኅኑ, አግብዖሙ (1) → አግብኦሙ, አጽንዓ (1) → ጽንዓ, አፈቅሮሙ (1) → አፈቅሮ, ኢሐፀ (1) → ሐፀ, ኢረስየ (1) → ረስየ, ኢሰምዓ (1) → ሰምዓ, ኢታእምር (1) → ታእምር, ኢትትረአይ (1) → ትትረአይ, ኢትነውም (1) → ትነውም, ኢትዜከር (1) → ትዜከር, ኢኀደጉ (1) → ኀደጉ, ኢኃደጉ (1) → ኃደጉ, ኢየአምሩክሙ (1) → ኢየአምሩ, ኢየዓቀቡ (1) → ዓቀቡ, ኢየዓቅቡ (1) → የዓቅቡ, ኢየዓቢ (1) → የዓቢ, ኢያመልክዎ (1) → ያመልክዎ, ኢያጥፍዖሙ (1) → ያጥፍዖሙ, ኢያፈቅረከ (1) → ያፈቅረከ, ኢይሁብ (1) → ይሁብ, ኢይትፌሥሑ (1) → ይትፌሥሑ, ኢይነብር (1) → ይነብር, ኢይደሉ (1) → ይደሉ, ኤሎፍላውያን (1) → ኤሎፍላውያነ, እምሐሩረ (1) → ሐሩረ, እምሕጉ (1) → ሕጉ, እምሲሳዮሙ (1) → ሲሳዮሙ, እምቅድስት (1) → ቅድስት, እምቤቱ (1) → ቤቱ, እምብዙኃ (1) → ብዙኃ, እምኃዘን (1) → ኃዘን, እምነፍሳቲሆሙ (1) → ነፍሳቲሆሙ, እምንቱ (1) → ንቱ, እምንዑሰ (1) → ንዑሰ, እምንዑሳን (1) → ንዑሳን, እምንዳቤሆሙ (1) → እምንዳቤ, እምንዳቤክሙ (1) → እምንዳቤ, እምአኃዊሁ (1) → አኃዊሁ, እምአንስርት (1) → አንስርት, እምአጽናፈ (1) → አጽናፈ, እምዓመፃ (1) → ዓመፃ, እምዘረከቦሙ (1) → ዘረከቦሙ, እምዘርኦሙ (1) → ዘርኦሙ, እምዘይትፌነዉ (1) → ይትፌነዉ, እምይእዜሰ (1) → ይእዜሰ, እምጽንፋ (1) → ጽንፋ, እሰከ (1) → እሰ, እሰኩ (1) → እሰ, እቤራተ (1) → ዕቤራተ, ካህናት (1) → ካህናተ, ካልዓነ (1) → ካልዓ, ካልየ (1) → ካል, ክሣደኪ (1) → ክሣደ, ወሀለዋ (1) → ሀለዋ, ወሀለዎ (1) → ሀለዎ, ወሀሊበ (1) → ሀሊበ, ወለአማልክቲሃ (1) → አማልክቲሃ, ወለዘርኡ (1) → ዘርኡ, ወሊተሰ (1) → ሊተሰ, ወሐራጊተ (1) → ሐራጊተ, ወሐፀ (1) → ሐፀ, ወሔራን (1) → ወኄራን, ወሕጉ (1) → ሕጉ, ወመስተሣሕል (1) → ወመስተሣህል, ወመንግሥትከሰ (1) → መንግሥትከሰ, ወመዊዓ (1) → መዊዓ, ወመዋዕሊሁ (1) → መዋዕሊሁ, ወመጻሕፍት (1) → መጻሕፍት, ወማህረኩ (1) → ማህረኩ, ወማዕደተ (1) → ማዕደተ, ወምህረት (1) → ወምሕረት, ወሞቱ (1) → ሞቱ, ወሞዓብ (1) → ሞዓብ, ወሥጋነሰ (1) → ሥጋነሰ, ወሦከ (1) → ሦከ, ወረሰዩ (1) → ረሰዩ, ወረስይዋ (1) → ረስየ, ወራዙት (1) → ወራዙተ, ወሰማዕ (1) → ሰማዕ, ወሰምዓ (1) → ሰምዓ, ወሰይጣናት (1) → ሰይጣናት, ወሰዱቃውያን (1) → ሰዱቃውያን, ወሲሰዮሙ (1) → ሲሰዮሙ, ወስሕቱ (1) → ስሕቱ, ወስብሐቲሁ (1) → ስብሐቲሁ, ወቀተሉ (1) → ቀተሉ, ወቀተሎ (1) → ቀተሎ, ወቀዳሜ (1) → ቀዳሜ, ወቃሎ (1) → ቃሎ, ወበለዓም (1) → በለዓም, ወበላዕያነ (1) → በላዕያነ, ወበልዑ (1) → በልዑ, ወበሕይወቶሙ (1) → በሕይወቶሙ, ወበመቅሠፍቱ (1) → መቅሠፍቱ, ወበመዓትከ (1) → በመዓትከ, ወበበሥርዓቶሙ (1) → በበሥርዓቶሙ, ወበአማልክቲሁ (1) → በአማልክቲሁ, ወበእንተዝኪ (1) → ወበእንተዝ, ወበዓውሎ (1) → ዓውሎ, ወባርቅሃ (1) → ወባርቅ, ወብልዓ (1) → ብልዓ, ወተመይጡ (1) → ተመይጡ, ወተሠወሩ (1) → ተሠወሩ, ወተወከሉ (1) → ተወከሉ, ወተዓነዩ (1) → ተዓነዩ, ወተዓውሮ (1) → ተዓውሮ, ወተዓደዉ (1) → ተዓደዉ, ወታገብዓከ (1) → ታገብዓ, ወትሁብ (1) → ትሁብ, ወትት (1) → ትት, ወትትክል (1) → ትክል, ወትትኳነኑ (1) → ትትኳነኑ, ወትትዔበይ (1) → ትትዔበይ, ወትትፌሣሕ (1) → ትትፌሣሕ, ወትትፌሥሁ (1) → ወትትፌሥሑ, ወትነውም (1) → ትነውም, ወትእዛዛቲሁ (1) → ትእዛዛቲሁ, ወኀቤኪ (1) → ኀቤኪ, ወኂራን (1) → ኂራን, ወኃሠር (1) → ኃሠር, ወኃጕል (1) → ኃጕል, ወኃጥአንሰ (1) → ኃጥአንሰ, ወኅጠተ (1) → ኅጠተ, ወኊልቆሙ (1) → ኊልቆሙ, ወነስሐ (1) → ነስሐ, ወነስሑ (1) → ነስሑ, ወንዑሰ (1) → ንዑሰ, ወአልህምተ (1) → አልህምተ, ወአልባሰ (1) → አልባሰ, ወአሕዛበ (1) → አሕዛበ, ወአሥራተኒ (1) → ወአሥራተ, ወአርትዑ (1) → አርትዑ, ወአስሐተቶ (1) → አስሐተቶ, ወአባግዓኒ (1) → ወአባግዓ, ወአብያተ (1) → አብያተ, ወአተዉ (1) → አተዉ, ወአኃዊሁ (1) → አኃዊሁ, ወአኃጕል (1) → ኃጕል, ወአንቲ (1) → አንቲ, ወአዕረፉ (1) → አዕረፉ, ወአድኀኖ (1) → አድኀኖ, ወአጠሊ (1) → ጠሊ, ወኢተአምኑ (1) → ኢተአምኑ, ወኢኃደጎ (1) → ኃደጎ, ወኢኑዛዜ (1) → ኑዛዜ, ወኢያ (1) → ኢያ, ወኢያምዕዕዎ (1) → ያምዕዕዎ, ወኢይትከሃል (1) → ኢይትከሃል, ወኢይትዓደዉ (1) → ይትዓደዉ, ወኢይትዓደው (1) → ኢይትዓደወ, ወኤዶምያስ (1) → ኤዶምያስ, ወእ (1) → ወአ, ወእምተወክሎ (1) → ተወክሎ, ወእሰምዓከ (1) → እሰምዓከ, ወእገሪሆሙ (1) → እገሪሆሙ, ወእገብር (1) → እገብር, ወእግዚኡ (1) → እግዚኡ, ወከመዝኪ (1) → ወከመዝ, ወከማሁኪ (1) → ወከማሁ, ወካህናተ (1) → ካህናተ, ወካህናቲሆሙ (1) → ካህናቲሆሙ, ወኮኖ (1) → ኮኖ, ወወርህ (1) → ወወርኅ, ወወእንተ (1) → ወእንተ, ወውእቶሙ (1) → ውእቶሙ, ወዓማፅያነ (1) → ዓማፅያነ, ወዓቀበ (1) → ዓቀበ, ወዓቀበክሙ (1) → ዓቀበ, ወዓቅምዎሙ (1) → ዓቅም, ወዓበየ (1) → ዓበየ, ወዓቢየ (1) → ዓቢየ, ወዕቀቡ (1) → ዕቀቡ, ወዕቤረ (1) → ዕቤረ, ወዕፀወ (1) → ዕፀወ, ወዘተናገሩ (1) → ተናገሩ, ወዘኢይትቤቀሎ (1) → ይትቤቀሎ, ወየዋሃ (1) → የዋሃ, ወያሠኒ (1) → ያሠኒ, ወያስተርኢ (1) → ያስተርኢ, ወያበርህ (1) → ያበርህ, ወያእምሩ (1) → ያእምሩ, ወያወጽሑ (1) → ያወጽሑ, ወያገብዕ (1) → ወያገብእ, ወያፈቅሩ (1) → ያፈቅሩ, ወይሜህሩ (1) → ይሜህሩ, ወይትመዓዖሙ (1) → ይትመዓዖሙ, ወይትመየጡ (1) → ይትመየጡ, ወይትቀነይ (1) → ይትቀነይ, ወይትነሣዕ (1) → ወይትነሣእ, ወይትናገር (1) → ይትናገር, ወይትዌከፍ (1) → ይትዌከፍ, ወይትገበራ (1) → ይትገበራ, ወይትጋብኡ (1) → ይትጋብኡ, ወይትፌሥሁ (1) → ወይትፌሥሑ, ወይኤዝዝ (1) → ይኤዝዝ, ወይኤዝዝዋ (1) → ወይኤዝዝ, ወይእዜሰ (1) → ይእዜሰ, ወይከውሙ (1) → ወይከው, ወይወርሱ (1) → ይወርሱ, ወይጼሊ (1) → ይጼሊ, ወይፀውሩ (1) → ይፀውሩ, ወደመናት (1) → ደመናት, ወደቂቆ (1) → ደቂቆ, ወዲቦራ (1) → ዲቦራ, ወዲቦራሃ (1) → ወዲቦራ, ወድበ (1) → ድበ, ወገብሮ (1) → ገብሮ, ወጸዋጋን (1) → ጸዋጋን, ወጽልሁት (1) → ወጽልሑት, ወፀሮሙ (1) → ፀሮሙ, ወፀብሐ (1) → ወጸብሐ, ወፀዋጋን (1) → ፀዋጋን, ወፍ (1) → ወፈ, ወፍሬያተ (1) → ፍሬያተ, ዊትኒ (1) → ዊት, ውእቶሙኒ (1) → ውእቶሙ, ዓመታት (1) → ዓመታተ, ዓሰቦሙ (1) → ዓሰቦ, ዓቃቤሁ (1) → ዓቃቤ, ዓበየኒ (1) → ዓበየ, ዓውደሙ (1) → ዓውደ, ዕቤር (1) → ዕቤረ, ዕገብር (1) → እገብር, ዘሢሞሙ (1) → ሢሞሙ, ዘሰከቡ (1) → ሰከቡ, ዘስሕተ (1) → ስሕተ, ዘቀተሎ (1) → ቀተሎ, ዘበዓውደ (1) → በዓውደ, ዘቦቱ (1) → ቦቱ, ዘታመክንዩ (1) → ታመክንዩ, ዘትመውት (1) → ትመውት, ዘኃረዮ (1) → ኃረዮ, ዘነስሐ (1) → ነስሐ, ዘአምላ (1) → አምላ, ዘኢሰማዕኪ (1) → ሰማዕ, ዘኢተዓደዉ (1) → ተዓደዉ, ዘኢየኃልቅ (1) → ኢየኃልቅ, ዘእቀሥፍሂ (1) → እቀሥፍሂ, ዘእገብር (1) → እገብር, ዘከማሁ (1) → ከማሁ, ዘወጽኡ (1) → ወጽኡ, ዘዓለወ (1) → ዓለወ, ዘዓቀበ (1) → ዓቀበ, ዘዓይን (1) → ዓይን, ዘዚአከ (1) → ዚአከ, ዘየሐውር (1) → የሐውር, ዘየኃልፍ (1) → የኃልፍ, ዘየዓቅቡ (1) → የዓቅቡ, ዘየዓቢ (1) → የዓቢ, ዘያወጽሑ (1) → ያወጽሑ, ዘይትኴነን (1) → ይትኴነን, ዘይትዓደዉ (1) → ይትዓደዉ, ዘይኔስሑ (1) → ይኔስሑ, ዘይገ (1) → ይገ, ዘድልወ (1) → ድልወ, የሀቡ (1) → ሀቡ, የሐውርዋ (1) → የሐውር, የኀብሩ (1) → ኀብሩ, የአምርኪ (1) → የአምር, የአኃዝዎሙ (1) → አኃዝዎሙ, የዋሃነ (1) → የዋሃ, ያመጽእ (1) → ያመጽአ, ይሄይስ (1) → ይኄይስ, ይሑር (1) → ሑር, ይሰይሞ (1) → ይሠይሞ, ይሰግዱ (1) → ሰግዱ, ይስሕብዎ (1) → ይስሕብ, ይበክዩነ (1) → ይበክዩ, ይትቃወምዎ (1) → ይትቃወም, ይትነሥኡኪ (1) → ይትነሥኡ, ይትጋብዑ (1) → ይትጋብኡ, ይትፌሥሁ (1) → ይትፌሥሑ, ይነሥኡ (1) → ነሥኡ, ይነብርዋ (1) → ይነብር, ይኤምፁ (1) → ይዔምፁ, ይኩነነ (1) → ኩነነ, ይክልኪ (1) → ይክል, ይወርዱ (1) → ወርዱ, ይዕቀብ (1) → ዕቀብ, ይፍልጡ (1) → ፍልጡ, ደስያት (1) → ደስያተ, ገቢሮሙ (1) → ገቢሮ, ፍናዊክሙ (1) → ፍናዊከ

**Medium total: 1580 forms / 2896 tokens.** Unresolved remainder after HIGH and medium: 3675 forms / 6478 tokens (no lexicon path found; includes the five live 'name'-route null-gloss forms).

---

## §4 — Live-error flags (currently glossed, wearing a wrong gloss)

Flagged only where the sweep's evidence shows the worn text belongs to a different lexeme. No changes proposed beyond the evidence.

| form | tok | currently wears | correct lexeme → gloss |
|---|---:|---|---|
| ወይነ | 9 | the text of n6741 ወይ, the interjection ('heu, eheu, vae!'), via a spurious parse ወይ+ነ | construct of ወይን 'wine' (n6743) → 'wine of / vine of'. All 9 occurrences are viticultural: ዓፀደ ወይነ ሰዶም 'the vine of Sodom' (1M 11:6; 12:5; 12:11), ወይነ ሞጻሕቶሙ 'the wine of their libation' (1M 12:20; 36:27), ተከልከ ወይነ (2M 16:6) |
| ነገሥተ | 3 | the ʾAǧam encyclopedia excerpt (fold copy of ነገሥት's pre-correction text) | construct of ነገሥት 'kings' (corrected batch 14) → 'kings of' |
| ወነገሥተ | 1 | the same ʾAǧam excerpt | ወ + construct → 'and kings of' |
| ነገሥትኒ | 1 | the same ʾAǧam excerpt (recorded canon stem) | ነገሥት + enclitic -ኒ 'also' → 'kings also' |
| ወሐመደ | 1 | n589, the verb ሐመደ 'to congeal' | ወ + ሐመደ 'dust' (noun n593, corrected batch 17) → 'and dust' — a stale copy of the target's old text |
| በዕበደሙ | 1 | a verb entry text ('III,1 vituperari, increpari') | በዕበደ 'in the folly of' (corrected batch 17) + -ሙ → 'in the folly of them' |
| እምአዕላፍ | 1 | the text of n75 (ህየንተ 'instead of') | the form merely occurs inside n75's citation (አዕላፍ ሰገድ ህየንተ…); correct: እም + አዕላፍ 'thousands' (plural of እልፍ, n5419) → 'from thousands' |
| ፈደይ | 2 | the text of n75 (cited there: ፈደይዎ…) | ፈደየ (n10071) 'to pay, ransom' → 'he paid' |
| ፈደዩ | 1 | the text of n75 | ፈደየ → 'he paid it' |
| ፈደዮሙ | 1 | the text of n75 (cited there verbatim) | ፈደየ → 'he paid them' |
| ይመስልክሙ | 1 | the text of n75 (on a መስለ segmentation) | መስለ I,2 'to liken, compare' → 'he likens you (pl.)' |
| ተዘከርዎሙ | 1 | a 'suavitas, jucunditas' (sweetness) entry text | ተዘከረ (n7649) 'to remember' → 'they remembered them' |
| ወኢበመልዕልተ | 1 | the text of the ቅህም 'ant' entry | ወ + ኢ + በ + መልዕልተ 'above' (n430, glossed) → 'and not upon' |
| ወይከውን | 8 | the text of n144 (the ለ preposition entry) | ወ + ይከውን, imperfect of ከወነ 'to be' → 'and it shall be' |
| ወይከውንክሙ | 1 | the same n144 text (via its recorded target ወይከውን) | → 'and it shall be to you (pl.)' |
| ምግባሪሆሙ | 1 | the text of n6040 ('negatio, infitiatio' — denial) | ምግባር 'deed, work' (n8427) + -ኢ- + ሆሙ → 'their deeds' |
| ያነሥኦሙ | 2 | the text of n3714 ('nutus' — a nod) | ያነሥ-, causative imperfect of ነሥአ 'to take up', + object suffix -ኦሙ → 'he lifts them up' |

**Metadata note (not a wrong gloss):** ሐመደ (16 tok) — the display gloss was corrected to 'dust' in batch 17, but its `entry_n` field still reads 589 (the verb 'to congeal'); the noun is n593.

**Cross-reference:** ሰበዎተ was flagged as an open question in the batch-17 pre-check (no change made); this sweep adds nothing new on it.

**Negative results:** a scan for `dillmann_body` rows whose worn text contradicts the form's own headword entry came back empty. Seven glossed forms show minor text-variant differences from their entries (ለይረሰየኒ, በዘመሐርክሙ, አእምኔከ, ልሁኵት, ደብተብራ, ገሃነመ, ጺርጻይዳን) — not provably wrong, not flagged.

**Construct-route spot-check:** ten cited constructs sampled against their entry texts all verified (ደቂቀ n7957, ዕለተ n6714, ትእዛዘ n5845, መንግሥተ n5194, ወልደ n6436, ንጉሠ n5189, እግዚአ n8600, አምሳለ n1269, አክሊለ n5991, ውሉደ n6435). The construct route is sound.

---

## §5 — Methodology notes for the ruling round

1. **The widened-attestation question (§3).** Admitting body-unique stems as attested would promote 46 medium forms, but it cuts both ways: 7 forms on the HIGH list gain a competing parse under the wider set. Three are plain segmentations whose HIGH rests on the builder's attested set — ቢትክሙ (1 tok), ኢይበቍዓክሙ (1 tok), ወቀላየ (1 tok) — and would drop to forks if the widening were adopted. The rest are paradigm/ê-rule forms (ላዕሌክሙ, ምስሌክሙ, ወለሊከ, ወለሊሆሙ and kin) whose entries prescribe the suffixed forms outright; the entry prescription outranks a bare competing parse, so they stand either way. This is a methodology call for Kit/GPT, flagged here, not taken.

2. **ንክሙ (§1, artifacts).** The machinery's segmentation ን+ክሙ was rejected: a pronoun cannot carry the 1cp verbal prefix ን-. The wordlist-pass artifact identification (ወይከው + ንክሙ = ወይከውንክሙ) is the sound analysis.

3. **Demoted during the sweep** (kept out of HIGH on inspection, now in §3): ሐመር (three-way fork), ወለአናብርትኒ (stem resolves to a bare pointer), አሰቦሙ (stem attested only by a garbled supplement fragment), ይምላዕ and ይምህኮሙ (mechanically reachable stem carries the wrong sense or word class).

4. **አዘዘ, ልብ, ወይን** were upgraded mid-sweep from segmentation parses to their headword entries (n5841 'to command' — the entry itself notes the ዐ wore down to አ; n289 'heart'; n6743 'wine'); the parses were spurious and are not used.

---

*Sweep method, in order: (a) Dillmann headword/body attestation the builder missed or left ambiguous, re-examined for a mechanical (lexicon-structure) decision; (b) unique segmentation onto an attested stem, builder affixes + -ኒ + -ኢ- only; (c) mechanical carry-over under the proven folds; (d) constructs cited in the stem's own entry; then paradigm presentations and ê-rule families read directly from entry texts; then a fixpoint over the enlarged resolved set; then the artifact concatenations. All database access was read-only; no git operations were performed.*
