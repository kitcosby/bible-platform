# Manuscript collation — BL Or. 506 against the Meqabyan base text

**Date:** 2026-12-20
**Task:** Round-4 follow-through, step 2 — manuscript collation of 3M 7:2 and 2M 4:18.
**Scope:** Read-only. No database writes were made. Any gloss change arising from this collation is for the parent lane to apply, or not, under the normal batch discipline.
**Base text:** the project's Beta maṣāḥǝft TEI-derived text, reconstructed token by token from `meqabyan_words` in `bible_v2.db`.
**Principal witness collated:** British Library **Or. 506** (18th c., Magdala), read from IIIF folio images saved under `collation/`. Reading order on every page is left column → right column (verified by content sequence); the scribe marks verse/sentence ends with red ፥.

## Witness access status

- **BL Or. 506 — collated.** IIIF manifest: `https://bl.digirati.io/iiif/ark:/81055/vdc_100132596830.0x000001` (Presentation 3; canvas labels = folio labels). 3M starts f.75r; 2M starts f.53r. Both target verses were located by anchor-verse sequence, not by foliation estimate alone.
- **EMML 515 (vHMML) — not accessed.** Access is via vHMML with a one-time no-cost registration; registration is a user step and was not performed. Its gating was not independently re-verified in this pass. Not collated.
- **IES EAP286/1/1/426 (BL Endangered Archives) — not read.** The IIIF manifest fetch returned HTTP 403 from this environment; the denial was not bypassed. EAP286 remains the outstanding arbitration witness (late 15th/early 16th c., the oldest known witness; catalogue data: 1M starts f.88r, 2M f.143r, 3M f.175r). Estimated locations if pursued later: 3M 7:2 ≈ ff.181–183; 2M 4:18 ≈ ff.148–150.
- **BnF d'Abbadie 55 (Gallica) — not used.** Gallica returned an HTTP 403 Cloudflare page to a manifest fetch earlier in this work. In any case it is corroboration-only, since it may underlie the project's TEI base (independence caveat).

---

## 1. 3M 7:2 (book 95, verse_id 35433) — the አመክሮ verse

**Location in Or. 506:** f.83v, left column, lines 10–17. The crux is at line 11.
**Key images:** `or506_f83v.jpg`, `or506_f83v_big.jpg`, `f83v_line_crux.jpg`, `f83v_line_cruxB.jpg`, `f83v_line_cruxC.jpg`, `f83v_line_sealkwo.jpg`, `f83v_crux1.jpg`, `f83v_crux2.jpg`.

**Base text (21 tokens):**
ወካዕበ ይቤ **አመክሮ** ዱኒ ፀባዒት አንሰ ቦቱ ተወከልኩ አሐተ ሰአልክዎ ለእግዚአብሔር ወኪያሃ አኃሥሥ ወዘተወከለ ቦቱ የሐዩ ለዓለም ወኢይፈርህ እም ነገር እኩይ

**Or. 506 transcription (diplomatic):**
ወካዕበ ይቤ **አመ ርድኢ ዐባይተ** አንሰ ቦቱ ተወከልኩ አሐተ ሰአልከዎ ለእግዚአብሔር ወኪያሃ አኃሥሥ **አስመ ዘተወከለ** ቦቱ የሐዩ ለዓለም ወኢይፈርህ እም ነገር እኩይ

**Line layout (left column):**
- L10: ተ፡ ይሬስየኒ፥ ወካዕበ፡ ይቤ፡ (7:1 ends; 7:2 begins)
- L11: አመ፡ ርድኢ፡ ዐባይተ፡ አንሰ፡
- L12: ቦቱ፡ ተወከልኩ፥ አሐተ፡ ሰ
- L13: አልከዎ፡ ለእግዚአብሔር፡
- L14: ወኪያሃ፡ አኃሥሥ፡ አስ
- L15: መ፡ ዘተወከለ፡ ቦቱ፡ የሐዩ፡
- L16: ለዓለም፥ ወኢይፈርህ፡ እ
- L17: ምነገር፡ እኩይ፡ (7:3 follows in the same column)

### Complete variant list vs base

1. **Tokens 3–5 — a different reading, not a spelling variant.** Base አመክሮ ዱኒ ፀባዒት → Or. 506 **አመ ርድኢ ዐባይተ**: "when my Helper, the Great One" (አመ "when"; ርድኢ "my helper", from ረድአ "to help" + 1cs suffix; ዐባይተ "the Great One", from ዐባይ "great"). The crux line was read in three independent native-resolution IIIF region crops; word dividers ፥ are explicit after አመ, ርድኢ, ዐባይተ, አንሰ. ዐ (not ፀ) is confirmed by glyph shape and by sense: ዐባይ is a real lexeme; ፀባይተ is not.
2. **Token 10 — orthographic variant.** Base ሰአልክዎ → Or. 506 **ሰአልከዎ** (ከዎ, 4th-order ከ + ዎ, for ክዎ). Confirmed in two crops.
3. **Token 14 — wording variant.** Base ወዘተወከለ → Or. 506 **አስመ ዘተወከለ** (ወ- dropped; አስመ "for/because" added, split አስ/መ across L14–15).

All other tokens are identical to the base.

### Context variants on the same page (not target verses; recorded for the file)

- **3M 7:1** in Or. 506 is shorter and differently worded: ወእለሰ ተወከሉ በእግዚአብሔር **ይረድአኒ** ኢይፈርህ እጓለ እመሕያው ምንተ ይሬስየኒ (ይረድአኒ "he helps me" = the Ps 118:6 wording). The base instead has አልቦሙ ድንጋፄ ወፍርሃት በከመ ይቤ ዳዊት … ተወከልኩ — the Ps 56 framing with David named. Or. 506 lacks the ዳዊት framing entirely.
- **3M 7:4:** Or. 506 reads ኪያሃ (fem. suffix) for base ኪያሁ, and a conflated shorter ወለዘተመሐፀኖ for base ወለዘተመይጠ ኀቤየ እትመሐፀኖ.
- **3M 7:5:** Or. 506 has an extra word ወተማፀምምሙ after ወአንግፍምሙ, and variants ይድኅንከሙ / ዘይተታወም / ላዕሌከሙ against base ያድኅነክሙ / ዘይትቃወም / ላዕሌክሙ.

### አመክሮ verdict (graded)

- Or. 506 — an independent 18th-century witness — **does not contain the form አመክሮ at all**, nor any form of አመከረ. It reads a different, fully intelligible text.
- Therefore the collation does **not** corroborate አመክሮ as a form of አመከረ. The "second witness reading the same form" condition **fails**: the second witness reads otherwise.
- The base reading is now **textually suspect** — likely a corruption in the d'Abbadie-55-derived tradition. The graphic proximity is consistent with that (the አመ … አንሰ frame is shared; ዱኒ ~ ርድኢ and ፀባዒት ~ ዐባይተ share consonant skeletons), but the exact corruption path is speculative and is stated as consistency, not proof.
- **The gloss hold on አመክሮ STANDS — still undecided.** The evidence weakens the አመከረ parse (a genuine transmitted form would more likely transmit stably) but does not formally disprove it. Leslau s.v. አመከረ remains a named route; EAP286 is the named arbiter of which reading is older, and it has not yet been read.

---

## 2. 2M 4:18 (book 94, verse_id 34942)

**Location in Or. 506:** f.57r — the verse occupies the last five lines of the left column and continues at right column line 1. (Absolute line numbers depend on where the column's first line is counted from; the bottom-anchored reference is unambiguous.)
**Key images:** `or506_f57r.jpg`, `f57r_Lbot.jpg`, `f57r_Rtop.jpg`, `f57r_line_vedama.jpg`, `f57r_line_wasi2.jpg`.

**Base text (18 tokens):**
ወቀዳሜ ፍሬያት ወሞጻሕተኒ ዘያወጽሑ አይሁድ ከማሁ ያወጽሕ ወይሁብ ለሌ **ዋሲ** ዘሢመ ወኵሎ ዘይገብሩ አይሁድ ከማሁ ይገብር **ወጽዒጠ** ዕጣን

**Or. 506 transcription (diplomatic):**
**ወተዳሚ** ፍሬያተ ወሞጽሐተኒ ዘያወጽሑ አይሁድ ከማሁ ያወጽሕ ወይሁብ ለሌ **ዋሲ** ዘሢመ ወኵሎ **ዘከመ** ይገብሩ አይሁድ ይገብር **ወጽዒጠ** **ወዕጣነ**

Anchors verified in sequence on the same page: 4:15 tail, 4:16, 4:17, then 4:18, then 4:19 (መራናተ ወሚሎናተ ወጠረጴዛተ…).

### Complete variant list vs base

1. **Token 1.** Base ወቀዳሜ → Or. 506 **ወተዳሚ**. Read in two crops; the second glyph is the scribe's ተ-form (two-horned top), not ቀ. Either a genuine variant or an Or. 506 scribal substitution; recorded diplomatically as ወተዳሚ with the ቀ/ተ caveat. (Base gloss for ወቀዳሜ is Kit-ruled "and the former things"; ወተዳሚ is a new variant form not in the gloss table.)
2. **Token 2.** Base ፍሬያት → Or. 506 **ፍሬያተ** (final ተ for ት). This scribe systematically writes final ተ/ነ for base ት/ን in this catalogue (cf. 4:19 መራናተ, ሚሎናተ, ሖፃዳተ, ቅድሳተ) — an orthographic habit, not a different word.
3. **Token 3.** Base ወሞጻሕተኒ → Or. 506 **ወሞጽሐተኒ** (ጽ+ሐ written for ጻ+ሕ — same word, different syllabification spelling).
4. **Tokens 12–16 — transposition.** Base ወኵሎ ዘይገብሩ አይሁድ ከማሁ ይገብር → Or. 506 ወኵሎ **ዘከመ** ይገብሩ አይሁድ ይገብር. The ከማሁ element is transposed: Or. 506 has ዘከመ (ዘ + ከመ, split ዘከ/መ across the last two left-column lines) before ይገብሩ, and no ከማሁ after አይሁድ. Same sense ("everything the Jews do, so he does"), different arrangement.
5. **Token 18.** Base ዕጣን → Or. 506 **ወዕጣነ** (added ወ- prefix; final ነ for ን — the same catalogue spelling habit). Consequence: in Or. 506 the verse ends with two coordinated items, "…the unguent-compound **and** incense"; in the base, ዕጣን stands without ወ-, readable as construct/apposition, "the unguent-compound **of** incense".
6. **Identical at both cruxes.** Token 9 ለሌ — identical (not ለሌዊ). Token 10 **ዋሲ** — identical (ወ + ሲ, verified at native resolution). Token 17 **ወጽዒጠ** — identical, letter for letter (ወ-ጽ-ዒ-ጠ, right col. line 1). Tokens 4–8, 11, 13–14, 16 otherwise as base.

### 2M 4:18 verdicts

**ወጽዒጠ — SOLVED, HIGH.** Two independent deciders landed:

1. **Dillmann n9527, s.v. ጸዐጠ** (Dillmann CSV line 9528): ጸዐጠ I,1 "condire unguenta, aromata, ea parare miscendo vel temperare" (to compound unguents/aromatics by mixing). Its derivative noun **ጽዒጥ: "mixtura vel conditura unguenti, unguentum conditum"** (a compounded unguent, ointment mixture), citing Ex 30:25, 30:32, 37:29 — **and the exact collocation "ጽዒጥ ወዕጣን: Macc. f. 15"**, i.e. Dillmann cites this very word-pair from a Maccabees manuscript. The R3A dossier missed it because the noun is filed as a derivative inside the verb's entry, not as its own headword (the dossier searched s.v. ጽዒጠ as a headword).
2. **Or. 506 attests the identical form ወጽዒጠ** at the same verse — the R3A-named "second attestation of the form" also landed.

Analysis: ወጽዒጠ = ወ + ጽዒጠ, construct state of ጽዒጥ (final ጠ for ጥ in construct) governing ዕጣን: **"and the compounded unguent (mixture) of incense"** (Or. 506's ወዕጣነ variant: "and the unguent-compound and incense"). Grade **HIGH** — lexicon attestation for the lexeme, the book's own collocation quoted by the lexicon, and second-witness form attestation. It fits the occurrence: a cultic preparation in the priestly-duties catalogue, object of ይገብር. (Live gloss row is currently NULL, route segmentation. Applying this gloss is the parent lane's call; nothing was written by this collation.)

**ዋሲ — form CHECKED, sense unchanged.** Or. 506 reads ዋሲ identically, so the form is genuinely transmitted in two independent witnesses — it is **not** a ghost unique to the base's exemplar, and the "a different reading kills it" scenario did not occur. But the gloss "border (of Ethiopia)" still rests **solely on Ludolf**: Dillmann n11018 (CSV line 11019) reads in full "ዋሲ፡ ጋሲ — terminus Aethiopiae (Lud. e N.T. rom. f. 100b)" — Ludolf, citing a Roman-printed New Testament, f. 100b; n11178 ጋሲ is a bare "vid. ዋሲ" cross-reference. The collation confirms the **form**, not the **sense**; the gloss's confidence is **not raised** by this collation.

---

## 3. Other residue forms touched by this collation

- **ዱኒ** and **ፀባዒት** (base tokens 4–5 of 3M 7:2) belong to the reading Or. 506 replaces. Their existing glosses (ዱኒ: kit_ruling "…pursued me"; ፀባዒት: fold_dillmann "hosts, armies") now sit on a textually suspect base reading at this occurrence. Flagged for the parent lane; no change made here.
- **ወተዳሚ** (Or. 506, 2M 4:18 token 1) is a new variant form absent from the gloss table.
- **ፍሬያተ / ወሞጽሐተኒ / ወዕጣነ** are spelling-level variants of tabled forms (ፍሬያት / ወሞጻሕተኒ / ዕጣን); no new forms arise.
- **ሰአልከዎ** (Or. 506, 3M 7:2 token 10) is a spelling variant of tabled ሰአልክዎ ("I asked him").

## 4. Codicological anomaly in Or. 506 (observed; flagged, not explained away)

Written foliation was verified against canvas labels at high resolution ("82" on f.82r, "83" on f.83r, "84" on f.84r, "57" on f.57r — all match). Yet the digitized sequence around the 3M 7 locus is not base-shaped: f.82r right column carries base-like 3M 6:12–15, while f.82r left column carries a lion/Moses discourse, f.82v a wealth discourse and a souls discourse whose right column **ends mid-page with blank parchment below** (a unit end), f.83r a Job discourse matching base 8:2–3 wording, f.83v base-like 6:15tail–7:5, and f.84r a creation discourse (≈ ch. 9 themes). Distinctive discourse vocabulary (መስእንቶ, ተፈሥሐ, ተዝከቶ, በዕልከሙ, ሠጋከሙ) occurs **nowhere** in the base 3M text (DB-verified). Working statement: Or. 506 transmits a substantially **expanded recension** of 3M in its second half, or its leaves are disordered. No more than this is claimed. The two target verses were nonetheless located unambiguously by anchor-verse sequence (ff.83v and 57r), in near-base wording, so the anomaly does not affect either collation.

## 5. Images saved (`collation/`)

Full pages (1700 px): `or506_f56r.jpg`, `or506_f56v.jpg`, `or506_f57r.jpg`, `or506_f57v.jpg`, `or506_f80v.jpg`, `or506_f81v.jpg`, `or506_f82r.jpg`, `or506_f82v.jpg`, `or506_f83r.jpg`, `or506_f83v.jpg`, `or506_f84r.jpg`, `or506_f84v.jpg`, `or506_f85r.jpg`, `or506_f86v.jpg`, `or506_f87v.jpg`. Big pages: `or506_f82v_big.jpg`, `or506_f83v_big.jpg` (3400 px). Key evidence crops: `f83v_line_crux.jpg`, `f83v_line_crux2x.jpg`, `f83v_line_cruxB.jpg`, `f83v_line_cruxC.jpg`, `f83v_line_sealkwo.jpg`, `f83v_crux1.jpg`, `f83v_crux2.jpg`, `f83v_L1.jpg`–`f83v_L4.jpg`, `f83v_R1.jpg`–`f83v_R4.jpg`, `f83v_colL_top/mid/bot.jpg`, `f83v_colR_top/mid/bot.jpg`, `f82v_colL_top/mid/bot.jpg`, `f82v_colR_top/mid/bot.jpg`, `f57r_Lbot.jpg`, `f57r_Rtop.jpg`, `f57r_line_vedama.jpg`, `f57r_line_wasi.jpg`, `f57r_line_wasi2.jpg`, `f57r_line_zakama.jpg`, folio-number crops `or506_f82r_folionum.jpg`, `or506_f83r_folionum.jpg`, `or506_f84r_folionum.jpg`. Working files: `or506_manifest.json`, `or506_canvases.pkl`. (`abbadie55_manifest.json` in the same folder is the Gallica HTTP 403 error page, not a manifest — retained only as evidence of the failed fetch.)

## 6. Recommended follow-ups (not performed — read-only task)

1. Apply the ወጽዒጠ HIGH gloss ("compounded unguent (mixture)") under the normal batch discipline, with the Dillmann n9527 + Or. 506 evidence recorded.
2. Keep the አመክሮ hold; annotate the ዱኒ and ፀባዒት entries at 3M 7:2 as resting on a textually suspect base reading.
3. When access allows, read both verses in EAP286/1/1/426 — it arbitrates the age of the አመክሮ vs አመ ርድኢ ዐባይተ split. EMML 515 remains available as a further witness once a vHMML registration exists.

## 7. Addendum 2026-12-21 — EAP286 arbitration read

Follow-up 3 above is discharged for 3M 7:2. IES EAP286/1/1/426 (late 15th–early 16th c., the oldest witness; 3M begins f.175r) was read at **f.185r, right column, top third**, letter by letter at high magnification in the Endangered Archives site's own browser viewer — the site refuses fetches (the IIIF 403 recorded in §1) but opens in the browser; no denial was bypassed programmatically.

**3M 7:2 in EAP286 reads አመ ርድኢ ዐባይተ** ("when my Helper, the Great One") — exactly the BL Or. 506 f.83v reading. There is no አመክሮ, no ዱኒ, no ፀባዒት in the verse; from አንሰ onward it matches the printed base word for word. The base's 7:2 reading now stands against **two independent manuscripts**, the oldest of them. Consequences, as applied 2026-12-21 (evidence appends only, glosses unchanged; see GLOSS_LAYER_2026-12-14.md, "Browser night" follow-up):

- አመክሮ: the arbitration this row awaited is complete. Kit's 2026-12-20 clearing of the row to unresolved is doubly confirmed — its sole occurrence sits in a verse the manuscript tradition reads differently. The አመከረ parse remains undecided; Leslau CDG s.v. አመከረ remains a named route.
- ዱኒ (sole occurrence) and ፀባዒት (one of four): occurrence flags confirmed by a second independent witness; glosses and other occurrences unaffected.
- The variant itself is ordinary lexicon words (አመ "when," ርድኢ "my Helper," ዐባይተ "the Great One") — nothing new to gloss, since the layer's text follows the base.

Still open from §6: EMML 515 (vHMML registration is a user step) as a further witness; the 2M 4:18 locus in EAP286 was not read this night.
