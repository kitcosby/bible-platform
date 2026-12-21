# CORRECTION QUEUE — Meqabyan gloss layer — 2026-12-20

Research and proposed corrections only. **No applies were made.** Built
read-only against the live `bible_v2.db` (read-only URI), the batch-87/88
apply records in `sources/meqabyan/GLOSS_LAYER_2026-12-14.md`, the apply
plans in `~/workspace/meqabyan-gloss-work/`, `NEXT_PASS_PREP_2026-12-20.md`
(§2, whose re-derivation this pass verified item by item against the live
DB), `NAME_RESIDUE_SCAN_2026-12-20.md`, and
`tables/dillmann/dillmann_entries.csv`.

Layer state: **7,150 forms / 19,910 tokens glossed (89.3%)** of 9,276 /
22,294. Book key: 93 = 1M, 94 = 2M, 95 = 3M.

**Confirmed queue: 119 graded correction items (108 HIGH, 11 MEDIUM) +
1 NEEDS-KIT + 3 blast-radius items (all HIGH, counted in the 119's
classes where noted) + a flag/entry hygiene list.** Detail and counts in
§7. Every "current gloss" below was re-read from the live DB in this pass.

---

## 1. Detector method and honest yield

Four detectors were run over **all 7,150 settled rows**:

| # | Detector | Flagged | Confirmed defects | False positives / out-of-scope |
|---|---|---|---|---|
| D1 | Latin/dump typography in gloss (Latin stopwords, `፡` citation runs, supplement markers, length) | 2,502 | feeds D3/D4 | **~2,100+ are the layer's designed storage**: 1,976 rows carry Latin-content glosses, of which 1,687 have a clean computed `gloss_brief`; the 2026-12-19 dirt program verified own-entry full-text glosses as *no-change* (e.g. ዳዊት, ወያዕቆብ class-7 verdicts). Own-entry Latin text is storage, not this defect class — except on name rows (§6). |
| D2 | Form cited inside its derivation entry's text, entry headword unrelated (citation-host shape) | 877 | 30 (via D3 subset) | ~847: legitimate paradigm/body attestation — a form cited in its own lexeme's entry is the norm, not a bystander. |
| D3 | D2 refined: gloss is dump text **and** host headword skeleton-unrelated to the form **and** form not a listed variant of the host | 463 | 30 confirmed into §3–§5; 3 refuted (§8) | **≈430 not individually examined in this pass** — neither confirmed nor cleared; they need the same per-row re-derivation (entry read + occurrence census) that produced §3–§5. Count stated plainly so the queue is not mistaken for the whole class. |
| D4 | Dump text on English-gloss routes (`kit_ruling*`, `cascade_*`, `pace_*`, `name`) | 152 | 5 (§5) | ~147: right-lexeme Latin text stored verbatim on batch-87 segmentation/variant settles (rendering class, continuous with D1's design storage), or dossier-decided English. |

Plus a targeted audit of batch 88's 387 applied rows (skeleton-unrelated
derivation entries: 29) — **0 new gloss defects**: 17 are the known
at-apply render-level corrections (gloss already right; `entry_n` still
points at the false-friend host — hygiene, §9), the rest are legitimate
hostings or dossier-decided readings. Two text artifacts noted in §9.

**The batch-87 "~14" flag, resolved:** no record enumerated the ~14. The
re-derivation in `NEXT_PASS_PREP_2026-12-20.md` §2.0–2.1 (batch-87's 213
rendered items matched to their source entries; 49 renders derive from an
entry whose headword is unrelated to the form; of those, 10 read correct
anyway and **39 are wrong**) is the full set, and all 39 current glosses
were verified live in this pass. The worker's "~14" was an undercount.

---

## 2. Class 1 — batch-87 bystander-dump renders (39 forms, all 1 tok)

Mechanism, one line for the class: the batch-87 one-edit/variant render
took the settled twin's source-entry head senses, but the twin's gloss
itself derived from an entry in which the form stands only as a bystander
inside a quotation — so the render defines a neighbouring lexeme.
Derivations below are the occurrence-checked re-derivations of
NEXT_PASS_PREP §2.1 (entry numbers = Dillmann CSV).

**HIGH (36):**

- ለአግብርት — "to grace, to favour" → **"to the servants"** — dump is n9592 ጸጋ "gratia"; form is ለ + አግብርት, n8428 ገብር Pl. አግብርት "servus"; 1M 5:14.
- ሐዳስ — "a handful (of money), a fee" → **"new"** — dump n1034 ሐፍሥ; n954 ሐዲስ "novus, recens"; 1M 8:23 በዓለም ሐዳስ, parallel በሐዲስ ዓለም in the same verse.
- ሕዝቅያስ — "kingdom, realm" → **"Hezekiah"** (proper_name=1) — dump n5194 መንግሥት; n10233 ሕዝቅያ "Hizkia"; 1M 21:4–5.
- ረዓይት — "observers, witnesses" → **"giants"** — dump n2247 ረኣዪ "spectator"; n2324 ረዐይት "(Plur. a Sing. ረዓዪ) gigantes"; 1M 18:2 stature context.
- ራዕዮሙ — "soot, blackness" → **"their appearance"** — form stands in a quotation inside n556 ሕመት "fuligo"; n2245 ራእይ "adspectus, species, forma" + -ሆሙ; 1M 25:15.
- ርስአን — "to complete, to finish" → **"their old age"** — dump n6764 ወድአ "perficere"; n2097 ርሥኣን "senectus"; 1M 11:1, cf. 11:4 ርስአታ.
- በመዓልት — "by turns, alternately" → **"by day"** — dump n3913 ተባረየ; n1497 መዓልት "dies"; 1M 27:8 ወበሌሊት pair.
- ንርአይ — "to be peeled away, to fall off (scales)" → **"we see"** — dump n1944 ተሥዕዐ; n2239 ርእየ Subj. ይርአይ "videre"; 1M 2:20.
- አውፅሶ — "to clothe, to provide clothing" → **"he brought him out"** — dump n7023 ዐረዘ "vestire"; n6871 አውፅአ "educere, expellere"; 1M 27:20 after 27:19's expulsion.
- ወበዕፁ — "and with severity" → **"and in its tree"** — dump via n8697 ግዱድ; n7419 ዕፅ "arbor" + -ሁ; 2M 16:7 plant-parts series.
- ወተዓየነ — "and they became hard" → **"and he encamped"** — dump n9393 አጽንዐ "indurare"; n7300 ተዐየነ "castra locare"; 1M 15:2, singular subject (King Akrandis).
- ወትሑር — "and each one, single ones" → **"and you walk/go"** — dump n4142 ቢጽ "singulus"; n854 ሖረ Subj. ይሑር "ire, incedere"; 1M 7:2.
- ወአምጽእዎሙ — "and he brought them out" → **"and they brought them"** — dump n6871 አውፅአ (wrong verb, wrong person); n1654 አምጽአ "afferre, adducere"; 2M 6:10.
- ወኢያድኅኑ — "head, chief" → **"and they do not rescue"** — form in a quotation inside n2232 ራእስ "caput"; n8025 አድኀነ "liberare, salvare" (exact collocation Jes. 1:17); 1M 6:12.
- ወኢያፈጥን — "sudden snatching away" → **"and he will not hasten"** — dump n1191 ምሥጠት "raptus"; n10108 አፍጠነ "celerare, festinare"; 1M 12:25 (3ms as written despite preceding 1sg — do not smooth).
- ወኢይንሥኡ — "decrease, diminution" → **"and they do not take (away)"** — dump n1001 ሕጸት; n4801 ነሥአ "auferre"; 1M 28:49.
- ወእቡያን — "and a people, a multitude" → **"and proud ones"** — dump n911 ሕዝብ; n7162 ዕቡይ "superbus"; settled ዕቡያን "proud ones"; 1M 18:2.
- ወየሐይጱ — "and they snatch away, tear off" → **"and they shoot/sling (missiles)"** — dump n1186 መሠጠ; n97 ሄጰ "jaculando attingere", citing the exact form at Jud. 20:16; 2M 19:4.
- ወይመርህዎ — "and they train him, accustom him" → **"and they lead him"** — dump n810 ሐነከ; n1196 መርሐ "viam monstrare, ducere"; 2M 20:8.
- ወይኰንንዋ — "and place of judgment, the court" → **"and they judge/govern it"** — dump is the ሙቃሥ "locus judicii" text; n6244 ኰነነ "judicare"; 1M 27:8 (fem. -ዋ, the earth).
- ወይፈልጡ — "and they depart, vanish" → **"and they distinguish/separate"** — dump n151 ልህሰ; n9843 ፈለጠ "separare"; settled ኢይፈልጥ; 3M 1:14.
- ወደናግለ — "riding she-camels" → **"and virgins"** — dump n2273 አርኩባት; n8072 ድንግል Pl. ደናግል "virgo", acc. -ለ; 3M 1:7.
- ዕዕዎ — "he conquered, he prevailed" → **"they provoked him to anger"** — dump n1481 ሞአ; n1517 አምዕዐ "ad iram concitare" (stem split across preceding አም token); settled እምዕዕዎ; 1M 28:29.
- ዘሰአልከ — "hard, harsh" → **"what you asked"** — form stands in the example ዕጹበ ሰአልከ inside n7394 ዕጹብ "durus"; n2858 ሰአለ "petere, rogare"; settled ዘሰአልዎ; 1M 5:33.
- ዘአዘዝክሙኒ — "that power, strength" → **"what you (pl.) commanded me"** — dump n4628 ኀይል; n5841 አዘዘ "imperare" + -ኒ "me"; 2M 6:15.
- ዘይረትዕ — "that he appears, shows himself" → **"that which is right"** — dump n2243 አስተርአየ "apparere"; n2197 ረትዐ "rectum esse"; 2M 4:24.
- ዘይነሥእዎ — "that a bribe, a handful (of money)" → **"which the winds carry away"** — dump n1034 ሐፍሥ; n4801 ነሥአ "auferre", subject ነፋሳት follows; 2M 2:6.
- ዘይነሥኦ — "that a handful, that a bribe" → **"which the wind carries away"** — same dump/entry; 2M 21:4.
- ያመጽኦሙ — "voice, sound" → **"he brings them"** — dump n3542 ቃል "vox"; n1654 አምጽአ "afferre"; settled አምጽኦሙ; 2M 12:10.
- ይሠይሞ — "a document, a deed" → **"he appoints/sets him"** — dump n6224 ክታብ; n1951 ሤመ "ponere, collocare"; 1M 7:33 antithesis.
- ይሬስዮ — "he makes fierce, makes wild" → **"he makes/sets him"** — dump n5524 አአርወየ; n2129 ረሰየ "constituere, praeponere"; settled ወኢይሬስዮ; 1M 21:15.
- ይበቍሉ — "they say" → **"they bring forth, produce"** — dump n3743 ብህለ; n3958 በቈለ "producere aliquid" (transitive selected by object ነፍስ ወሥጋ); 2M 16:8.
- ይኰንኑ — "place of judgment, the court" → **"they judge"** — dump n6618 ሙቃሥ "locus judicii"; n6244 ኰነነ "judicare"; 2M 21:13 antithesis ይኰንኑ / ይትኰነኑ.
- ይጼልዩ — "upon, over" → **"they pray"** — dump n416 ላዕለ "super"; n9177 ጸለየ "precari"; settled ይጼሊ, ጸሎቶሙ; 1M 25:14.
- ጽርፈተ — "staggering of, giddiness of" → **"blasphemy, reviling"** — form is a list bystander in n2335 መርዘም "titubatio"; n9708 ፅርፈት "maledictio, blasphemia" (ጽ/ፅ fold); 1M 3:19.
- ወኢሰገዱ — "and fire" → **"and they did not bow down/worship"** — dump is the እሳት "ignis" entry text standing on the twin ወሰገዱ; n3070 ሰገደ "se prosternere" c. ለ; 2M 13:12 ወኢሰገዱ ለጣዖት. (Row's entry_n 3070 already correct.)

**MEDIUM (3):**

- ወለዘአልቦ — "and to that which is of no use" → **"and he who has no one"** — dump n3972 በቍዕ "usus" imports a word absent from the form; n5378 አልቦ "non habere"; settled ዘአልቦ "that has no"; 1M 5:34 (ለ function; lexeme certain).
- ወያገብዕ — "voice, sound" → **"and he brings back/turns back"** — dump n3542 ቃል; n8456 አግብአ "reducere"; settled ወያገብእ; 2M 8:9 (verb secure; object opaque in the expansion catalogue).
- ካልዓኒክሙ — "seducers, impostors" → **"your others"** — dump n2500 መስሕት "impostor"; n6017 ካልእ Pl. ካልኣን "alius"; 2M 18:2. ("Your companions" nuance also possible — wording, not lexeme.)

---

## 3. Class 2 — settled citation-host artifacts (5 forms)

Mechanism: a `dillmann_body` settle stored the text of the entry in which
the form happens to be quoted; the entry's headword is a different lexeme.
The first three are the items named by the batch-88 record; the last two
were found by this pass's detectors and occurrence-checked here.

- ወአሮን (1 tok) — "and amen" → **"and Aaron"** (proper_name=1; entry_n 5477 → 10733) — **HIGH**. Batch-87 one-edit assignment to ወአሜን crossed lexemes; 1M 10:1 patriarch list …ወሙሴ ወአሮን decides. n10733 አሮን "Aaron, Harun."
- ያስተፌሥሖሙ (2 tok) — Latin dump of n283 ልብስ "vestimentum, vestis" → **"he gladdens them"** (entry_n 283 → 9876) — **HIGH**. Form stands inside a quotation in the ልብስ supplement; n9876 አስተፍሥሐ "exhilarare" (exact stem cited Sir. 40:20). 2M 13:13; 3M 6:5. (Secondary sense "consolari" — "comforts them" is a wording choice, not a fork.)
- መሰሎሙ (1 tok) — Latin dump of n127 ሀገር "ager cultus, terra inhabitata, regio…" → **"it seemed to them, they supposed"** (entry_n 127 → 1259) — **HIGH**. Form quoted inside ሀገር; n1259 መሰለ sense 2 "videri vel putari" with object suffix; settled መሰሎ "he supposed, it seemed to him". 1M 19:7.
- በጸሎቱ (1 tok) — dump of n12405 ቴጌር (a diabolic name; the form is a bystander in that entry's Italian/Latin citation) → **"in his prayer"** (entry_n 12405 → 9180) — **HIGH**. በ + ጸሎት + -u; settled ጸሎቶ "prayer of" (n9180). 2M 11:1 ተዘከሮ ለሙሴ … በጸሎቱ ወበትሕትናሁ "he remembered Moses … in his prayer and in his humility" — slot unambiguous.
- ሀገሮ (1 tok) — dump of n9393 አጽንዐ "indurare" → **"his city"** (entry_n 9393 → 127) — **HIGH**. ሀገር n127 "city" + -o. 2M 12:15 ወአውዓዩ በእሳት ሀገሮ "and they burned his city with fire". (The same n127 whose text wrongly glosses መሰሎሙ is ሀገሮ's own entry.)

---

## 4. Class 3 — twin contamination: settled relatives still carrying the wrong dumps (26 forms)

Mechanism: the settled relatives the batch-87 renders derived from mostly
still stand as the same wrong entries' dump text (verified live, all
1 tok). Corrections follow the same re-derivation as their §2 relatives.
Prep §2.2 counted 24 forms / 29 tok in this family; inspection here
**refutes 3** (the ረዓይ family, §8) and **adds 5** found by the detectors
(ፍስሐ, ፍስሐሆሙ, ነዳያነ, ይሰግድ, ኢይሰግድ), for 26 confirmed.

**HIGH (22):**

- ወአግብርት — n9592 ጸጋ dump ("gratia, favor") → **"and the servants"** — ወ + አግብርት (n8428); twin of ለአግብርት (§2).
- ለሕዝቅያስ — n5194 መንግሥት dump ("regnum") → **"to Hezekiah"** (proper_name=1) — twin of ሕዝቅያስ (§2).
- ወለሕዝቅያስ — same dump (target ለሕዝቅያስ) → **"and to Hezekiah"** (proper_name=1).
- ርስአታ — n6764 ወድአ dump ("perficere, finire") → **"her old age"** — n2097 ርሥኣን; twin of ርስአን (§2).
- ወመዓልት — n3913 ተባረየ dump ("vices alternare") → **"and by day"** — n1497 መዓልት; twin of በመዓልት (§2).
- ትርአይ — n1944 ተሥዕዐ dump ("desquamari") → **"you (m.) see"** — n2239 ርእየ Subj. ይርአይ; 1M 7:5, God addressing the king (2ms frame, parallel ተግባሩ).
- አውፅኡ — n7023 ዐረዘ dump ("vestire aliquem") → **"they brought out"** — n6871 አውፅአ 3pl; 2M 1:11 አውፅኡ ዘውስተ ከርሦን.
- አውፅኡነ — same dump (target አውፅኡ) → **"they brought us out"** — -ነ "us"; 1M 14:12 አማልክቲነ እለ አውፅኡነ እምድረ ግብፅ.
- ካልዓኒሆሙ — n2500 መስሕት dump ("impostor, seductor") → **"their others"** — n6017 ካልእ Pl. ካልኣን + -ሆሙ; 3M 1:11. ("Their companions" nuance as in §2.)
- ወተዓየኑ — n9393 አጽንዐ dump (target ተዓየኑ) → **"and they encamped"** — n7300 ተዐየነ, plural -ኡ; twin of ወተዓየነ (§2).
- ትሑር — n4142 ቢጽ dump ("singulus") → **"you (m.) walk, go"** — n854 ሖረ Subj. ይሑር; twin of ወትሑር (§2).
- ኢያድኅኑ — n2232 ራእስ dump ("caput"; its citation quotes the form itself, Ep. Jer. 49) → **"they do not rescue"** — n8025 አድኀነ; twin of ወኢያድኅኑ (§2).
- ኢያፈጥን — n1191 ምሥጠት dump ("raptus") → **"he will not hasten"** — n10108 አፍጠነ; twin of ወኢያፈጥን (§2).
- ጽርፈት — n2335 መርዘም dump ("titubatio, vertigo") → **"blasphemy, reviling"** — n9708 ፅርፈት; twin of ጽርፈተ (§2).
- ሰገዱ — n5566 እሳት dump ("ignis") → **"they worshipped"** — n3070 ሰገደ; settled ወሰገዱ "and they worshipped". This is the twin behind ወኢሰገዱ's "and fire" (§2).
- ታስተፌሥሕ — n7674 ተዛወገ dump (the form is a bystander in that entry's Prov. 28:7 citation) → **"it gladdens"** — 3fs of አስተፍሥሐ n9876; 2M 17:9 ወሶበ ይስትይዋ ታስተፌሥሕ ልበ ሰብእ "when he drinks it, it gladdens man's heart" (the wine saying). Twin of ያስተፌሥሖሙ (§3).
- ወሰአልከ — n7394 ዕጹብ dump (target ሰአልከ, canon_stem) → **"and you asked"** — n2858 ሰአለ; 2M 2:8 ወሰአልከ ኀቤሁ በንጹሕ ልብ. Twin of ዘሰአልከ (§2).
- ይኰንን — n6618 ሙቃሥ dump ("locus judicii") → **"he judges"** — n6244 ኰነነ; the dump's own citation quotes the form: ከመ፡ ይኰንን፡ ሕያዋነ፡ ወሙታነ. Twin of ይኰንኑ (§2).
- ፍስሐ — n4925 ንቡር dump ("part. sedens") → **"joy"** — ፍሥሐ settled "joy" (n9878, fold spelling); 2M 1:13 ወገብሩ ፍስሐ ወፋሕለ ወማዕሌተ.
- ፍስሐሆሙ — same dump (target ፍስሐ) → **"their joy"** — 2M 15:13 ኢየኃልቅ ፍስሐሆሙ እስከ ለዓለመ ዓለም.
- ነዳያነ — n2428 (a suffixed-particle entry) dump → **"the poor"** — ነዳይ "poor"; settled ወነዳያነ "the poor ones" (batch 88); 1M 24:17 ወኢይምህሩ ነዳያነ ወዝልጉሳነ.
- ይሰግድ — n733 ሐቀፈ dump ("amplexum concedere"; the form is a bystander in that entry's 2 Reg. 15:5 citation) → **"he prostrates himself, he bows down"** — n3070 ሰገደ. **Note:** adjacent to the standing ይሰግዱ-chain exclusion — that exclusion names the 3pl ይሰግዱ chain (person-marking conflict); ይሰግድ is the 3ms singular, a distinct form, but the adjacency is flagged here so the correction is not swept in silently.

**MEDIUM (4):**

- ለዘአልቦ (4 tok) — n3972 በቍዕ dump ("usus, utilitas"; the form is cited inside it as ዘአልቦ፡ በቍዕ) → **"to him who has no one"** — the 1M 5:35–38 series (ለዘአልቦ ዘይሠይሞ ውእቱሰ ይሠይም ኵሉ "to him who has no one to appoint him — he appoints all"); same ለ-function question as ወለዘአልቦ (§2).
- ወበዕፁብ — n8697 ግዱድ dump ("praedo… serius, gravis") → **"and with harshness"** — composition on settled ዕፁብ "hard, harsh" (n7394) is mechanical, but the single occurrence (1M 3:27, the fleeing king) leaves the adverbial nuance census-thin. Not to be confused with ወበዕፁ (§2, ዕፅ + -ሁ "in its tree", a different form).
- ወኢትሑር (3 tok) — English artifact "and not one" (the ቢጽ dump's sense, inherited via batch-87's assignment from ወትሑር) → **"and you shall not walk/go"** — ወ + ኢ + ትሑር; all 3 occurrences are 2ms prohibition/instruction frames (1M 14:9 Decalogue series beside ወኢትቅትል, ወኢትሥርቅ; 1M 23:1 "do not walk in Cain's way"; 1M 29:10).
- ኢይሰግድ — n733 ሐቀፈ dump (target ይሰግድ) → **"he does not bow down"** — ኢ + ይሰግድ (n3070); 3M 1:15, Adam's quoted refusal (the quote's sense is first-person; the gloss follows the form, per the lexical person-marking rule). Same ይሰግዱ-adjacency note as ይሰግድ above.

---

## 5. Class 4 — wrong-entry finds on English-gloss routes (5 forms, all 1 tok)

From detector D4's 152 flags; the rest are right-lexeme Latin text
(rendering class) or dossier-decided English. These five store a gloss
defining a different lexeme than the form's own:

- ኢትስግድኑ — "subst. amygdala arbor [almond tree]" (n3069 ሰጋድ, the homograph entry) → **"they do not prostrate themselves"** — **HIGH**. The form is ኢ + ትስግድ + ኑ of ሰገደ n3070 "prostrate"; the stored gloss defines the almond-tree homograph.
- ዘፍቀድከ — dump of n4049 ብውሕ ("potestatem vel licentiam habens") → **"that you (m.) willed"** — **HIGH**. ዘ + ፈቀድከ, settled "you (m.) willed" (batch-88 forks pass); the ብውሕ text belongs to neither form nor target.
- እምሰኪን — "nomen avis fictae…" (n3983, a fictitious-bird entry) → **"than a poor man"** — **MEDIUM**. እም comparative in the 2M 15:8 parallel series (ንጉሥ እምሰኪን ወመኰንን እምሕፃን ወአብ እምወልዱ "a king [not honoured more] than a poor man, a ruler than a youth, a father than his son"); ሰኪን "poor" via the መስኪን variant family (settled ወምስኪናንኒ "and the poor also"). Its recorded target እምሰሜን is also wrong.
- ዘተካየድኪ — dump of n289 ልብ ("heart") → **"that I entered into covenant with you (f.)"** — **MEDIUM**. ዘ + ተካየድ (ተካየደ "make a covenant", cf. 1M 14:4 ተካየደ … ኪዳነ) + -ኪ; composition and suffix are mechanical, the 1sg subject is read from the form's -ድ- cell in context.
- ያቲሕቶሙ — dump of n2129 ረሰየ ("ponere, τιθέναι") → **"he leads them astray"** — **MEDIUM**. Follows the row's recorded target ያስሕቶሙ (አስሐተ "lead astray"); the stored ረሰየ text matches neither the form nor the target. Grade rests on the dossier's variant identification of the form with ያስሕቶሙ.

---

## 6. Class 5 — name rows carrying Latin dump glosses / missing proper_name (41 forms)

Mechanism: name rows settled from entry text still carry the Dillmann
Latin identification dump as their gloss and (except እሌ) `proper_name=0`.
Under Kit's name rulings the gloss of a name is the transliteration
(identification), with a parenthetical literal meaning only where a
lexicon states one — **no entry read for these names states a literal
meaning**, so no parentheticals (checked in NEXT_PASS_PREP §1 for the
David/Jacob families; the same holds for the entries below). Corrections
set `proper_name=1`. Identifications are entry-certain: **HIGH** except
ወለማርያ.

- ዳዊት (10 tok) — "n. pr. regis Israelitarum David . psalterium, liber biblicus (ab auctore psalmorum potiss…" (n8121) → **"David"**
- ለዳዊት (5) — same n8121 dump → **"to David"**
- ወያዕቆብ (10) — "Jacobus (Ptrr. Al. L)." (n11086) → **"and Jacob"**
- ያዕቆብ (3) — same → **"Jacob"**
- ለያዕቆብ (3) — same → **"to Jacob"**
- ወለያዕቆብኒ (1) — same → **"and to Jacob also"**
- ወያቆብ (1) — same → **"and Jacob"**
- ይስሐቅ (8) — "Isaac (Ptrr. Al. XLI; rex Aeth. saeculi XV)." (n11062) → **"Isaac"**
- ለይስሐቅ (2) — same → **"to Isaac"**
- ይሁዳ (5) — "n. pr. viri: Juda Gen. 29,35, al. tribus Israeliticae…" (n7743) → **"Judah"**
- ወይሁዳ (2) — same → **"and Judah"**
- ይሁዳኒ (1) — same → **"Judah also"**
- ይሑዳ (1) — same → **"Judah"**
- ፋርስ (6) — "Persae, Persia (Esth. 1,3 al.), nec non Media…" (n11269) → **"Persia"**
- ቃየን (8) — "ቃየል፡ Cain." (n10493) → **"Cain"**
- ቀየን (1) — same → **"Cain"**
- ወለቀየንኒ (1) — same → **"and to Cain also"**
- ሆሤዕ (1) — "Hosea. || hoseʿ n. pr. (personal name); …" (n10169) → **"Hosea"**
- ሰማርያ (1) — "ሳምር፡ Samaria. || ሰማርያ samāryā n. pr. (place name) 68:23 (ed.) Chron. Am. 58" (n10368) → **"Samaria"**
- እምሰማርያ (2) — same → **"from Samaria"**
- ወሰማርያ (2) — same → **"and Samaria"**
- ዘሰማርያ (1) — same → **"of Samaria"**
- ወለማርያ (1) — same n10368 dump (target ወሰማርያ) → **"and to Samaria"** — **MEDIUM**: the derivation points to Samaria, but the ማርያም "Mary" reading exists for this spelling family (cf. the batch-87 fork noted on ወማርያነ); the fork is recorded, not hidden.
- ለምናሴ (1) — "መናሴ፡ Manasse." (n10291) → **"to Manasseh"**
- ሕንደኬ (2) — "ህንደኬ፡, ህንዳኬ፡ India." (n10175) → **"India"**
- ወሕንደኬ (2) — same → **"and India"**
- እምሕንደኬ (1) — same → **"from India"**
- ባቢሎን (1) — "Babylon (etiam ባቤል፡, በቤል፡ Kuf. 8). || bābilon n. pr. (place name)…" (n10544) → **"Babylon"**
- ኢትዮጵያ (2) — "Aethiopia, Aethiopes. || ʾityoṗyā n. pr. (place name) Ethiopia 50:3 (ed.)…" (n10829) → **"Ethiopia"**
- ወኢትዮጵያ (2) — same → **"and Ethiopia"**
- ኢያሪኮ (1) — "Jericho. || ʾiyāriko part of n. pr. (sea) vid. ባሕረ፡ ኢያሪኮ" (n10921) → **"Jericho"**
- በገባዖን (1) — "gabāʿon n. pr. (place name) Gibeon…" (n12610) → **"in Gibeon"**
- ኢያስ (1) — "Josua (ejusdem nominis reges Aeth., cognom. አድያም፡ ሰገድ፡, saeculi XVII; Josua II filius Bacaffae)." (n10922) → **"Joshua"**
- ሳኦልሰ (1) — "ሳውል፡ Saul, Saulus." (n10421) → **"as for Saul"**
- ወአብርሃምኒ (1) — "Abraham (Ptrr. Al. LXII, aliâs Ephrem)." → **"and Abraham also"**
- ለእስራኤል (4) — "to (nonnumquam ፳ኤል፡ scriptum) Israël." (n10753) → **"to Israel"**
- በእስራኤል (1) — "in (nonnumquam ፳ኤል፡ scriptum) Israël." → **"in Israel"**
- እስራኤልሰ (1) — "(nonnumquam ፳ኤል፡ scriptum) Israël." → **"as for Israel"**
- እስራኤልኒ (1) — same → **"Israel also"**
- ዘእስራኤል (1) — "that (nonnumquam ፳ኤል፡ scriptum) Israël." → **"that Israel"**
- እሌ (1) — "ʾǝle part of n. pr. (personal name) vid. እሌ፡ ዐሚዳ" (n12500; proper_name already 1) → **"Ele (name element)"**

Flag-only fixes (gloss already a clean transliteration; set
proper_name=1): ወዳዊት "and David", ዊት "David", ዳዊትሰ "as for David",
and the 7 batch-88 name forms ለበለዓም, እምአዳም, ወለአሮን, ወመርደክዮስኒ,
ወአዳም, ወኢያቡሴዎን, ወፈንቶስ (per NEXT_PASS_PREP §1.16; በለዓም already
flagged).

---

## 7. Blast radius

Settled rows whose recorded derivation (`target`) is a corrected row —
6 found. **2 inherit the error** and are correction items themselves;
**4 were checked and are already correct** (their glosses were settled
independently in batch 88 — no re-derivation needed):

Inherit the error (both HIGH):

- በራዕዮሙ (1 tok, target ራዕዮሙ §2) — gloss is the n556 ሕመት "fuligo" dump ("subst. fuligo (vid. rad. ሐመመ…") → **"in their appearance"** — በ + corrected ራዕዮሙ "their appearance".
- ይኴንን (3 tok, target ይኰንን §4) — gloss "place of judgment, the court", the §2 error verbatim → **"he judges"** — same correction as ይኰንን (subjunctive cell).

Also intra-queue: ሀገሮሙ (2 tok, target ሀገሮ §3) — gloss is the n9393
አጽንዐ dump → **"their city"** — **HIGH** (1M 28:50 ወኢያጥፍዑ ሀገሮሙ;
2M 5:5 ወአጥፍአ ኵሎ ሀገሮሙ). Counted as a blast item, not in §3's five.

Checked clean (no action): መሰሎ (target መሰሎሙ — "he supposed, it
seemed to him", correct), ወለአሮን (target ወአሮን — "and to Aaron",
correct), ወያስተፌሥሖሙ (target ያስተፌሥሖሙ — "and he gladdens them",
correct), ዘሰአልዎ (target ዘሰአልከ — "that they asked him", correct).

Dependents of corrected *stems* on other routes were spot-checked via
the target field layer-wide; no further inheritance was found. (The
one-edit twins of §2 items are the §4 set itself.)

---

## 8. Refuted on inspection (false positives, 3 forms)

Prep §2.2 grouped the ረዓይ family with the twin contamination. Reading
the occurrences refutes that for this family: their stored gloss is the
n2247 ረኣዪ dump, and n2247 **is** their lexeme's entry (it cites the
1 Reg. 9:9 seer usage) — own-entry Latin storage (design class), not a
wrong entry.

- ረዓይ (1 tok) — 2M 2:1 ይቤሎ ነቢይ ረዓይ "the prophet, the seer, said to him" — the seer reading is the verse's own. Rendering candidate if the rendering class is ever worked: "the seer".
- ዘረዓይ (1 tok) — 2M 3:24 ሰምዓ ዘረዓይ ነገረ ዘይብልዎ ነቢይ "the seer heard the word the prophet said" — rendering candidate: "the seer".
- በረዓይ (1 tok) — **NEEDS-KIT**: 1M 12:39 ትትኳነን ምስሌኪ በረዓይ ገሃነም — its single occurrence does not decide between "by/with the seer of Gehenna" (n2247 line) and a giants reading (n2324 line, the §2 ረዓይት correction). A genuine choice; no grade offered.

---

## 9. Hygiene notes (no gloss change proposed)

- Batch 88's 17 render-level corrections (§1 audit) still carry
  `entry_n` pointing at the false-friend host entry (e.g. ወያስተፌሥሖሙ
  entry_n 283, መሰሎ entry_n 127, ወለአሮን entry_n 5477, አስተጋብኦ/ዑ
  entry_n 7563). The glosses are correct; the pointers are not.
- ወኢታመሥጥ (batch 88) gloss reads "and ኢ escape, flee, slip away" — a
  stray ኢ artifact inside an otherwise correct gloss.
- Entry-number fixes riding with §6/§3: ወለአሮን entry_n 5477 → 10733;
  ለበለዓም NULL → 11366; ወኢያቡሴዎን NULL → 11922 (NEXT_PASS_PREP §1.16).
- Known held item, not a new correction: አመክሮ (in the D3 flag list)
  still carries a dump gloss and stays held for Leslau s.v. አመከረ / a
  second 3M 7:2 witness, per the standing hold.

---

## 10. Totals

| Class | Items | HIGH | MEDIUM | NEEDS-KIT |
|---|---|---|---|---|
| §2 batch-87 bystander renders | 39 | 36 | 3 | 0 |
| §3 citation-host artifacts | 5 | 5 | 0 | 0 |
| §4 twin contamination | 26 | 22 | 4 | 0 |
| §5 English-route wrong-entry finds | 5 | 2 | 3 | 0 |
| §6 name rows (dump gloss → transliteration) | 41 | 40 | 1 | 0 |
| §7 blast radius (በራዕዮሙ, ይኴንን, ሀገሮሙ) | 3 | 3 | 0 | 0 |
| **Total graded** | **119** | **108** | **11** | — |
| §8 በረዓይ (fork) | 1 | — | — | 1 |

Plus: 10 flag-only proper_name fixes and the §9 entry_n hygiene list
(no gloss changes). Token weight of the graded queue: 119 forms /
187 tokens (the heavy items are ዳዊት 10, ወያዕቆብ 10, ቃየን 8, ይስሐቅ 8,
ፋርስ 6, ለዳዊት 5, ይሁዳ 5, ለዘአልቦ 4, ለእስራኤል 4, ወኢትሑር 3, ይኴንን 3).

**Scope honesty:** the queue above is what this pass *confirmed*. The
D3 detector leaves ≈430 flags unexamined (§1) — the wrong-entry class
is larger than this queue, and clearing it is a per-row re-derivation
program, not a scan. The ~2,100 own-entry Latin-storage rows (D1) are a
separate rendering class that the layer's design (full entry text in
`gloss`, computed brief in `gloss_brief`) currently treats as storage;
they are listed here only where they touch names (§6).
