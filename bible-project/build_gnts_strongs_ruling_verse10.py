"""GNTS lemma->Strong's bridge, pass 22: Kit's
tenth and FINAL batch of verse-by-verse rulings
on the Groups 4/5 residue (CR-009) -- the last
four review lemmas. This pass CLOSES the
bridge: every one of the 5,461 GNTS lemmas
displayable, every one of the 137,554 tokens
covered, the shipped review CSV empty of data
rows.

Kit ruled on the last four review lemmas on
2026-12-14 (main chat), one at a time by
widget, reading each in its verse -- the last
four rows of the post-pass-21 review file, in
the file's own order. All four are route-E
leftovers: TBESG and Dodson list no
middle/passive headword for any of them, which
is why their review rows carried thin or empty
votes. All four carry a lemma-level rendering
ruling on top of the number assignment. One of
the four has NO Strong's number of its own in
any source on hand and closes on a number
BORROWED by Kit's ruling (documented as a
borrow everywhere, never as the lemma's own
number). The four assignments (lemma ->
Strong's):

    hoplizomai       -> G3695 (1 token,
        1Pe.4:1, hoplisasthe; 'since Christ
        suffered in the flesh, arm yourselves
        with the same mind' -- an aorist middle
        imperative. TBESG has no hoplizomai
        headword, but its G3695 body (hoplizo,
        the active) files this very token
        there: 'to make ready, equip; of
        soldiers, to arm. Mid., to arm oneself;
        figuratively, ennoian: 1Pe.4:1'. Route
        E voted the number (1 vote, carried).
        No LXX gloss rows for the number; the
        machinery would serve Dodson's brief
        'I arm, equip' -- active dress on a
        middle imperative. PLUS a rendering
        ruling: displays 'arm yourselves')
    hyperekchynnomai -> G5240 (1 token,
        Luk.6:38, hyperekchynnomenon; 'good
        measure, pressed down, shaken
        together, running over, will be put
        into your lap' -- a present passive
        participle. The review row carried NO
        candidate number and no route votes.
        The number rests on Kit's ruling plus
        the batch-10 dossier's finding: TBESG
        on G5240 (hyperekchynno): 'to pour out
        over. Pass., to overflow, run over:
        Luk.6:38 (not elsewhere)' -- it cites
        this token, in the passive; TFLSJ
        agrees. The extended variant G9547
        (hyperekcheo) was considered and
        rejected -- no Dodson row, no tier
        row, would display blank. No LXX gloss
        rows and no tier row for G5240; the
        machinery would serve Dodson's brief
        'I pour out so that it overflows' --
        active dress on a passive participle.
        PLUS a rendering ruling: displays
        'running over')
    rhipizomai       -> G4494 (1 token,
        Jas.1:6, rhipizomeno; the doubter is
        'like a wave of the sea, driven by the
        wind and tossed' -- a passive
        participle. TBESG has no rhipizomai
        headword, but its G4494 body (rhipizo,
        the active) cites this token in the
        passive: 'to be tossed or blown by the
        wind: of waves, anemidzomeno kai
        rhipizomeno... Jas.1:6'. Route E voted
        the number (1 vote, carried). The
        number's only LXX gloss row is 'fan;
        blow around' (the Dan LXX 2:35
        fire-fanning sense) -- the wrong sense
        for a tossed wave -- while Dodson's
        'I toss to and fro' sits one tier down
        and never shows. Kit first tapped
        'driven by the wind' and then refined
        the gloss in plain words. PLUS a
        rendering ruling: displays 'driven and
        buffeted')
    rhypareuo        -> G4510 BORROWED (1
        token, Rev.22:11, rhypareutheto; 'let
        the filthy one be filthy still' -- an
        aorist passive imperative. The review
        row carried NO candidate number and no
        route votes, and NO number of its own
        exists in any source on hand --
        verified in the batch-10 dossier:
        TBESG.txt, TFLSJ, Dodson, and the
        Strong's dictionary carry no rhypare-
        entry at all; Abbott-Smith (TBESG's
        parent lexicon) enters rhypareuomai
        only as an UNNUMBERED cross-reference
        ('= rhypainomai, q.v.: Re 22:11, WH mg.
        (nowhere else)'), and rhypaino is
        likewise unnumbered. Kit ruled to
        borrow G4510 (rhypoo): TBESG's G4510
        body is the only numbered entry
        touching this verse's verb -- 'to make
        filthy: Rev.22:11 Rec. (AV, tr. as =
        rhypao, to be filthy)'. The borrow is
        recorded as a borrow, never as the
        lemma's own number. No LXX gloss rows
        and no tier row for G4510; the
        machinery would serve Dodson's brief
        'I am filthy' -- a stative sense that
        fits the passive imperative, but the
        ruling pins the verse's own register.
        PLUS a rendering ruling: displays 'be
        filthy still')

(Greek lemmas above are transliterated in this
docstring only to keep it ASCII; the RULINGS
and RULING_GLOSSES tables below carry the
exact Unicode forms from gnts_words.lemma_source.)

All four numbers were re-verified at build
time as unused in the bridge; none of the four
numbers carries a strongs_name_meaning row (no
parenthetical append trap). G4508 (rhyparos,
the adjective in the Rev.22:11 verse) is NOT
in play -- it is carried by the rhyparos
lemma for its own sake and was the weaker
alternative Kit did not choose. There is no
shared-number twin this pass.

Each assignment is inserted as a new
gnts_lemma_strongs row with route =
'ruling_verse' and status = 'ruling_verse' (the
assignment rests on Kit's verse-by-verse ruling
-- the same self-mirroring convention as pass
8's 'ruling_dodson', pass 9's 'ruling_phrase' /
'ruling_homograph', pass 11's
'ruling_correction', and passes
12/13/15/16/17/18/19/20/21's 'ruling_verse'),
carrying the B/C/D vote projections of its
shipped review-CSV row (hoplizomai 0/0/1,
hyperekchynnomai 0/0/0, rhipizomai 0/0/1,
rhypareuo 0/0/0 -- read from the shipped
post-pass-21 review CSV at build time).

The four rendering rulings add one row each
to gnts_lemma_gloss_ruling (27 -> 31 rows; the
twenty-seven standing rows -- koprion 'dung'
as corrected at pass 14 through Iorim 'Jorim'
at pass 21 -- are untouched). No tier-table
change this pass. The app needs no change: it
already applies the lemma-keyed ruling step in
_gnts_bridge_gloss (deployed SHA dcdae06b...);
only the bible supervisor program is restarted
(its gloss maps are cached at startup).

The shipped review CSV drops the four resolved
rows (4 -> 0 data rows; the header row
remains), CRLF line endings preserved exactly.
The review list is then EMPTY -- the Groups
4/5 residue is closed.

Gates (same discipline as passes 5-21; --gates
runs them inside a transaction that is ROLLED
BACK, so gates mode never persists anything).
The gates replicate the CURRENT display rule
via display_map11 from the pass-11 builder
(post-pass-9 display_map9 plus the pass-11
ruling step):

  GATE A (no regression): every lemma
    displayable before the pass (5,457) keeps a
    byte-identical displayed gloss after it --
    with the twenty-seven standing ruling
    displays and kopria ('dung hill') checked
    by name.
  GATE B (the gain): exactly the four ruling
    lemmas gain a gloss, and each displays
    EXACTLY the string verified for its number
    / ruling (EXPECTED_DISPLAY below). Any
    deviation FAILS the gate -- the build
    stops; nothing is adjusted silently.
  GATE C (accounting): displayable lemmas
    5,457 -> 5,461 of 5,461; displayable tokens
    137,550 -> 137,554 of 137,554 (token split
    1+1+1+1 = 4). THE BRIDGE CLOSES: every
    lemma displayable, every token covered.

Canonical hashes: the bridge hash (sha256 over
the 'lemma|strongs|route|status|votes_b|votes_c|
votes_d' lines of the whole gnts_lemma_strongs
table, rows sorted by lemma in Python --
identical rule in SQLite and PG) and the
pass-11 ruling hash (sha256 over
'lemma|gloss|source' lines sorted by lemma),
identical across stores. --export writes
exactly the bridge lines to a file, so the
file's sha256 IS the canonical bridge hash;
--export-ruling does the same for the ruling
table.

Usage:
  python3 build_gnts_strongs_ruling_verse10.py --gates [db]
  python3 build_gnts_strongs_ruling_verse10.py --apply-sqlite [db]
  python3 build_gnts_strongs_ruling_verse10.py --export <path> [db]
  python3 build_gnts_strongs_ruling_verse10.py --export-ruling <path> [db]
  python3 build_gnts_strongs_ruling_verse10.py --gates-pg
  python3 build_gnts_strongs_ruling_verse10.py --apply-pg
  python3 build_gnts_strongs_ruling_verse10.py --export-pg <path>
  python3 build_gnts_strongs_ruling_verse10.py --export-ruling-pg <path>

Default sqlite db: the bible_v2.db next to this
script. PG modes run on the Lampy host (psycopg2,
dbname 'bible', host '/tmp', user 'postgres'), as
in the earlier builders.
"""
import hashlib
import os
import re
import sqlite3
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_gnts_strongs_ruling_correction import (
    display_map11, ruling_rows_of, ruling_hash)

# (lemma, Strong's, votes_b, votes_c, votes_d) --
# Kit's verse-by-verse rulings, tenth and final
# batch, 2026-12-14; votes carried from each
# lemma's shipped review-CSV row.
RULINGS = [
    ('ὁπλίζομαι', 'G3695', 0, 0, 1),
    ('ὑπερεκχύννομαι', 'G5240', 0, 0, 0),
    ('ῥιπίζομαι', 'G4494', 0, 0, 1),
    ('ῥυπαρεύω', 'G4510', 0, 0, 0),
]
# (lemma, gloss, source) -- Kit's rendering
# rulings, 2026-12-14, held lemma-keyed in
# gnts_lemma_gloss_ruling (the pass-11 mechanism).
# All four of this final batch carry one.
RULING_GLOSSES = [
    ('ὁπλίζομαι', 'arm yourselves', "Kit ruling 2026-12-14: hoplizomai rendered 'arm yourselves' -- Kit's verse-by-verse ruling (1Pe.4:1, hoplisasthe, 'since Christ suffered in the flesh, arm yourselves with the same mind' -- an aorist middle imperative); TBESG has no hoplizomai headword, but its G3695 body (hoplizo, the active) files this very token there: 'to make ready, equip; of soldiers, to arm. Mid., to arm oneself; figuratively, ennoian: 1Pe.4:1'; no LXX gloss rows for the number, so the machinery would serve Dodson's brief 'I arm, equip' -- active dress on a middle imperative (the helkoomai/phantazomai voice pattern); the ruling restores the middle register in the verse's own imperative form; Route E voted the number (1 vote, carried in the bridge row); number G3695"),
    ('ὑπερεκχύννομαι', 'running over', "Kit ruling 2026-12-14: hyperekchynnomai rendered 'running over' -- Kit's verse-by-verse ruling (Luk.6:38, hyperekchynnomenon, 'good measure, pressed down, shaken together, running over, will be put into your lap' -- a present passive participle); the review row carried NO candidate number and no route votes; the number rests on this ruling plus the batch-10 dossier's finding: TBESG on G5240 (hyperekchynno): 'to pour out over. Pass., to overflow, run over: Luk.6:38 (not elsewhere)' -- it cites this token, in the passive (TFLSJ agrees); no LXX gloss rows and no tier row for the number, so the machinery would serve Dodson's brief 'I pour out so that it overflows' -- active dress on a passive participle; the ruling restores the participle's own sense; the extended variant G9547 (hyperekcheo) was considered and rejected -- it has no Dodson row and no tier row and would display blank; number G5240"),
    ('ῥιπίζομαι', 'driven and buffeted', "Kit ruling 2026-12-14: rhipizomai rendered 'driven and buffeted' -- Kit's verse-by-verse ruling (Jas.1:6, rhipizomeno, the doubter 'like a wave of the sea, driven by the wind and tossed' -- a passive participle); Kit first tapped 'driven by the wind' and then refined the gloss in plain words to 'driven and buffeted' -- this row carries the refined wording; TBESG has no rhipizomai headword, but its G4494 body (rhipizo, the active) cites this token in the passive: 'to be tossed or blown by the wind: of waves, anemidzomeno kai rhipizomeno... Jas.1:6'; the machinery would serve the number's only LXX gloss row, 'fan; blow around' (the Dan LXX 2:35 fire-fanning sense) -- the wrong sense for a tossed wave -- while Dodson's 'I toss to and fro' sits one tier down and never shows; the ruling pins the verse's sense; Route E voted the number (1 vote, carried in the bridge row); number G4494"),
    ('ῥυπαρεύω', 'be filthy still', "Kit ruling 2026-12-14: rhypareuo rendered 'be filthy still' -- Kit's verse-by-verse ruling (Rev.22:11, rhypareutheto, 'let the filthy one be filthy still' -- an aorist passive imperative); THIS LEMMA HAS NO STRONG'S NUMBER OF ITS OWN in any source on hand (verified in the batch-10 dossier: TBESG.txt, TFLSJ, Dodson, and the Strong's dictionary carry no rhypare- entry at all; Abbott-Smith enters rhypareuomai only as an unnumbered cross-reference, '= rhypainomai... Re 22:11, WH mg. (nowhere else)', and rhypaino is likewise unnumbered); Kit ruled to BORROW G4510 (rhypoo), TBESG's G4510 body being the only numbered entry touching this verse's verb: 'to make filthy: Rev.22:11 Rec. (AV, tr. as = rhypao, to be filthy)' -- the borrow is recorded as a borrow, never as the lemma's own number; no LXX gloss rows and no tier row for G4510, so the machinery would serve Dodson's brief 'I am filthy' -- a stative sense that fits, but the ruling pins the verse's own register; number G4510 BORROWED"),
]
# The twenty-seven standing ruling rows (passes
# 11/13/15/16/17/18/19/20/21, koprion as corrected
# at pass 14), which must stand untouched
# before and after this pass.
PRE_RULING_ROWS = [
    ('κόπριον', 'dung', 'Kit ruling 2026-12-13, revised the same day: koprion rendered \'dung\' -- Kit: "\'Shit\' is ambiguous. The verse is clearly talking about fertilizer" (Luk.13:8, the vinedresser\'s manure); supersedes the earlier same-day pass-11 rendering \'shit\'; the pass-11 number G2874 (kopria) stands unchanged'),
    ('διόρθωμα', 'amelioration', "Kit ruling 2026-12-13: diorthoma rendered 'amelioration'; number G1357 shared with diorthosis, whose gloss 'improvement, reformation' stands -- the ruling rides the lemma key so the twin does not move"),
    ('εὐπορέομαι', 'have means', "Kit ruling 2026-12-13: euporeomai rendered 'have means' (chosen over the LXX-first machinery gloss 'prosper'); number G2141"),
    ('εὐρακύλων', 'an east-north-east wind', "Kit ruling 2026-12-13: eurakylon rendered 'an east-north-east wind'; the pass-13 GATE B stop found the machinery appending the pass-6 name meaning ('(broad)'); Kit ruled the override -- this lemma-keyed row pins the bare Dodson description; the G2148 name-meaning row stands untouched; number G2148"),
    ('θορυβάζω', 'hysteric', "Kit ruling 2026-12-13: thorybazo rendered 'hysteric' (Kit's one-word ruling, Luk.10:41 -- Martha's worked-up fussing, not crowd noise); number G2350 shared with thorybeo, whose LXX gloss 'make noise; in an uproar' stands -- the ruling rides the lemma key so the twin does not move"),
    ('κυλισμός', 'wallowing', 'Kit ruling 2026-12-13: kylismos rendered \'wallowing\' -- Kit: "Just wallowing", trimming Dodson\'s \'rolling, wallowing\' for the number; number G2946 (kylisma)'),
    ('μνηστεύομαι', 'betrothed', 'Kit ruling 2026-12-13: mnesteuomai rendered \'betrothed\' -- Kit\'s basis, verbatim: "This word specifically refers to the marriage contract the year of separation"; the machinery\'s LXX gloss \'engaged\' undersells the binding contract and Dodson\'s \'I ask in marriage\' is the wrong voice; number G3423'),
    ('μυέομαι', 'learned the secret', "Kit ruling 2026-12-13: myeomai rendered 'learned the secret' -- Kit chose the mystery-initiation register (TBESG on Php.4:12: 'pass., I have learned the secret') over Dodson's 'I initiate, instruct'; number G3453"),
    ('νοσσός', 'young pigeons', "Kit ruling 2026-12-13: nossos rendered 'young pigeons' -- Kit chose the verse-specified bird (Luk.2:24, nossos peristeron) over the LXX generic 'chick'; number G3502"),
    ('προαιρέομαι', 'purpose beforehand', "Kit ruling 2026-12-14: proaireomai rendered 'purpose beforehand' -- Kit's verse-by-verse ruling (2Co.9:7, 'as he purposes in his heart'); the machinery's LXX majority gloss 'choose before/deliberately' (12 rows) is literal but stiff for the heart's prior decision; number G4255"),
    ('στασιαστής', 'a rebel', "Kit ruling 2026-12-14: stasiastes rendered 'a rebel' -- Kit's verse-by-verse ruling (Mrk.15:7, the men imprisoned with Barabbas); Dodson's 'a fellow insurgent' imports the syn- of TBESG's headword systasiastes, which SBL's stasiastes lacks; TBESG's own body gloss for stasiastes is 'a rebel, revolutionist'; number G4955"),
    ('συκομορέα', 'a sycamore-fig tree', "Kit ruling 2026-12-14: sykomorea rendered 'a sycamore-fig tree' -- Kit's verse-by-verse ruling (Luk.19:4, Zacchaeus's tree); Dodson's 'a sycamore tree' is the bare name -- the tree is the sycamore-fig (Ficus sycomorus), not the American sycamore; number G4809"),
    ('συμμορφίζομαι', 'be made like', "Kit ruling 2026-12-14: symmorphizomai rendered 'be made like' -- Kit's verse-by-verse ruling (Phi.3:10, symmorphizomenos to thanato, a passive participle); Dodson's 'I bring to the same form with, conform' is active dress on a passive; TBESG's passive for the number is 'to be conformed to'; number G4833"),
    ('συνεπιτίθεμαι', 'joined in the charge', "Kit ruling 2026-12-14: synepitithemai rendered 'joined in the charge' -- Kit's verse-by-verse ruling (Act.24:9, synepephento, the Jews joining the charge Tertullus had laid against Paul); TBESG enters syn-epi-tithemi as a sub-entry under syntithemi G4934 and cites Act.24:9 ('Mid., to join in attacking (RV, joined in the charge)'); the machinery's LXX majority gloss for the number, 'conspire; conclude' (11 rows), is the twin's sense -- the Jews are joining a charge already made, not conspiring; number G4934 shared with syntithemai, whose display stands -- the ruling rides the lemma key so the twin does not move"),
    ('σύμφορον', 'gain', 'Kit ruling 2026-12-14: symphoron rendered \'gain\' -- Kit\'s verse-by-verse ruling (1Co.7:35; 10:33, the neuter participle of symphero used as a substantive); Kit\'s basis, in his words: "Gain has the connotation of both profitable and increase that is to say gathering" -- the one word carries both senses the machinery\'s LXX gloss \'advantageous; bring together\' (11 rows) splits in two, and the \'bring together\' half reads wrong on the substantive; number G4851 shared with symphero, whose display stands -- the ruling rides the lemma key so the twin does not move'),
    ('φαντάζομαι', 'the appearance', "Kit ruling 2026-12-14: phantazomai rendered 'the appearance' -- Kit's verse-by-verse ruling (Heb.12:21, to phantazomenon, the sight at Sinai); Dodson's 'I cause to appear' is active dress on a passive participle naming the sight itself; TBESG gives the passive 'to become visible, appear' and cites Heb.12:21; number G5324"),
    ('ἀπορίπτω', 'throw themselves overboard', "Kit ruling 2026-12-14: aporipto rendered 'throw themselves overboard' -- Kit's verse-by-verse ruling (Act.27:43, aporipsantas, the centurion's order that those who could swim should cast themselves overboard first and get to land); TBESG (head aporripto, body apo-ripto) gives 'to throw away, cast forth: reflexively, Act.27:43'; the machinery's LXX majority gloss for the number, 'toss away' (47 rows), is transitive dress with no object where the verse is reflexive -- nobody is tossed; the men throw themselves; number G641"),
    ('Ἀμπλιᾶτος', 'Ampliatus', "Kit ruling 2026-12-14: Ampliatos rendered 'Ampliatus' -- Kit's verse-by-verse ruling (Rom.16:8, 'greet Ampliaton, my beloved in the Lord'); TBESG's headword is Amplias but its body enters Ampliatos itself: 'Ampliatus'; no LXX gloss rows for the number and Dodson gives 'Ampliatus' -- Kit pinned the name by ruling at the lemma level even though the machinery would display the same string; number G291"),
    ('Ἀσάφ', 'Asaph (Asa)', "Kit ruling 2026-12-14: Asaph rendered 'Asaph (Asa)' -- Kit's verse-by-verse ruling (Mat.1:7-8, the genealogy slot of King Asa of Judah); the basis is form vs. person: the form as written in the best texts reads Asaph (the psalmist's name, a different man) -- TBESG on the number: 'Asaph, an obvious error for Asa, found in the best texts ... Mat.1:7-8' -- while the machinery's LXX majority gloss 'Asa' (55 rows; Dodson likewise 'Asa') names the person but not the written form; the ruling displays the form as written, with the person in parentheses; number G760"),
    ('ἐπιρίπτω', 'cast on', "Kit ruling 2026-12-14: epiripto rendered 'cast on' -- Kit's verse-by-verse ruling (Luk.19:35, epiripsantes, the disciples throwing their garments on the colt; and 1Pe.5:7, 'casting all your care on him' -- the same gesture, once with cloaks, once with anxieties); TBESG (head epirripto, Rec. double-rho; body epi-ripto) cites exactly these two verses, the second marked metaphorical; the machinery's LXX majority gloss 'fling on' (13 rows) fits both tokens, but Kit pinned the register of the verses themselves; number G1977"),
    ('ἐπισκευάζομαι', 'make preparations', "Kit ruling 2026-12-14: episkeuazomai rendered 'make preparations' -- Kit's verse-by-verse ruling (Act.21:15, episkeuasamenoi, the party readying itself for the road up to Jerusalem); TBESG's G643 body (headword aposkeuazo) carries epi-skeuazo as its second entry: 'to equip, make ready; mid., to make one's preparations: Act.21:15'; the machinery's LXX majority gloss 'pack' (1 row) is terse and Dodson (keyed to aposkeuazomai) reads 'I prepare for a journey, depart'; the rival extended number G7447 (episkeuazo, 'to repair') was expressly rejected by Kit -- nothing in the verse is being mended; number G643"),
    ('ἑλκόομαι', 'afflicted with sores', "Kit ruling 2026-12-14: helkoomai rendered 'afflicted with sores' -- Kit's verse-by-verse ruling (Luk.16:20, heilkomenos, Lazarus laid at the rich man's gate -- a perfect passive participle: the sores are his state, not his action); TBESG on the number: 'pass., to suffer from sores: pf. ptcp., eilkomenos (Rec. helk-), EV, full of sores, Luk.16:20' -- cites this token; no LXX gloss rows for the number, so the machinery would serve Dodson's brief 'I afflict with sores' -- active dress on a passive participle (the phantazomai pattern of pass 18); the ruling restores the passive register (Dodson's own longer entry: 'pass: I am afflicted with sores'); number G1669"),
    ('Ἰάϊρος', 'Jairus', "Kit ruling 2026-12-14: Iairos rendered 'Jairus' -- Kit's verse-by-verse ruling (Mrk.5:22 and Luk.8:41, 'one of the rulers of the synagogue, Iairos by name' -- the father whose daughter Jesus raises, in both accounts); TBESG's headword is spelled Iaeiros: 'Iaeiros, -ou, ho (Heb. Yair), Jairus: Mrk.5:22, Luk.8:41' -- cites exactly these two tokens; no LXX gloss rows for the number and Dodson gives 'Jairus' -- Kit pinned the name by ruling at the lemma level even though the machinery would display the same string; number G2383"),
    ('Ἰουνία', 'Junia', "Kit ruling 2026-12-14: Iounia rendered 'Junia' -- Kit's verse-by-verse ruling (Rom.16:7, Iounian, 'greet Andronikon and Iounian, my kin and fellow prisoners, who are noted among the apostles'); the text carries the feminine form; TBESG's headword is the masculine Iounias and its brief gloss reads 'Junias', but its own body carries the alternative 'or Iounia, -as, he, Junia'; no LXX gloss rows for the number, so the machinery would serve Dodson 'Junia' ('Junia, Junias, a Roman Christian'); Kit pinned the feminine form by ruling at the lemma level against the headword; Route D voted the number (1 vote, carried in the bridge row); number G2458"),
    ('Ἰωβήδ', 'Obed', "Kit ruling 2026-12-14: Iobed rendered 'Obed' -- Kit's verse-by-verse ruling (Mat.1:5 twice: Boes fathered Iobed by Ruth, and Iobed fathered Jesse -- David's grandfather in the genealogy); the Greek of H5744; TBESG's headword is Obed, but its body enters Iobed itself: 'Iobed (WH, -bel ...; Rec., RV, Obed), ho, indecl., Jobed (Obed): Mat.1:5, Luk.3:32' (the Luke token is lemmatized Iobel there and is not in this tail); the machinery would serve the LXX majority gloss 'Ōbēd; Ovith' (14 rows) -- a raw transliteration pair, not a clean name -- while Dodson, one tier down, reads 'Obed'; the ruling pins the name; number G5601"),
    ('Ἰωνάμ', 'Jonam', "Kit ruling 2026-12-14: Ionam rendered 'Jonam' -- Kit's verse-by-verse ruling (Luk.3:30, tou Ionam, Joseph son of Ionam son of Eliakim, in the genealogy); TBESG's headword is Ionan, but its body reads 'Ionam (Rec. -an), Jonam: Luk.3:30' -- cites this token; the machinery would serve the LXX gloss 'Iōnan; Ionan' (1 row) -- spelled with a nu, where the text writes a mu -- while Dodson and TBESG's brief both read 'Jonam'; the ruling pins the name as written; number G2494"),
    ('Ἰωρίμ', 'Jorim', "Kit ruling 2026-12-14: Iorim rendered 'Jorim' -- Kit's verse-by-verse ruling (Luk.3:29, tou Iorim, Eliezer son of Iorim son of Matthat, in the genealogy); TBESG's headword is spelled Ioreim: 'Ioreim, ho indecl., Jorim: Luk.3:29' -- cites this token, same man (the neighbouring G2496 is Ioram, Joram, a different person, not in play); no LXX gloss rows for the number and Dodson gives 'Jorim' -- Kit pinned the name by ruling at the lemma level even though the machinery would display the same string; number G2497"),
]
# Shared numbers: Strong's -> the standing
# bridge lemma that legitimately holds it. A
# ruled number NOT in this map must be entirely
# unused; a ruled number in this map must be
# held by exactly that lemma and no other.
SHARED = {}
# The exact display string the standing machinery
# (plus the four ruling rows) computes for each
# ruled lemma (verified from the stores before
# the build; GATE B asserts these).
EXPECTED_DISPLAY = {
    'ὁπλίζομαι': 'arm yourselves',
    'ὑπερεκχύννομαι': 'running over',
    'ῥιπίζομαι': 'driven and buffeted',
    'ῥυπαρεύω': 'be filthy still',
}
# Named GATE A guards: lemmas whose pre-pass
# display must survive byte-identical -- the
# twenty-seven standing ruling displays and the
# pass-11 guard (kopria).
NAMED_CHECKS = {
    'κόπριον': 'dung',
    'διόρθωμα': 'amelioration',
    'εὐπορέομαι': 'have means',
    'εὐρακύλων': 'an east-north-east wind',
    'θορυβάζω': 'hysteric',
    'κυλισμός': 'wallowing',
    'μνηστεύομαι': 'betrothed',
    'μυέομαι': 'learned the secret',
    'νοσσός': 'young pigeons',
    'προαιρέομαι': 'purpose beforehand',
    'στασιαστής': 'a rebel',
    'συκομορέα': 'a sycamore-fig tree',
    'συμμορφίζομαι': 'be made like',
    'συνεπιτίθεμαι': 'joined in the charge',
    'σύμφορον': 'gain',
    'φαντάζομαι': 'the appearance',
    'ἀπορίπτω': 'throw themselves overboard',
    'Ἀμπλιᾶτος': 'Ampliatus',
    'Ἀσάφ': 'Asaph (Asa)',
    'ἐπιρίπτω': 'cast on',
    'ἐπισκευάζομαι': 'make preparations',
    'ἑλκόομαι': 'afflicted with sores',
    'κοπρία': 'dung hill',
    'Ἰάϊρος': 'Jairus',
    'Ἰουνία': 'Junia',
    'Ἰωβήδ': 'Obed',
    'Ἰωνάμ': 'Jonam',
    'Ἰωρίμ': 'Jorim',
}
ROUTE = 'ruling_verse'
STATUS = 'ruling_verse'
VALID_STRONGS = re.compile(r'^G\d+$')
EXPECTED_PRE_ROWS = 5457
EXPECTED_PRE_LEMMAS = 5457
EXPECTED_POST_LEMMAS = 5461
EXPECTED_PRE_TOKENS = 137550
EXPECTED_POST_TOKENS = 137554


def ruling_rows():
    return [(lem, st, ROUTE, STATUS, vb, vc, vd)
            for lem, st, vb, vc, vd in RULINGS]


def expected_ruling_table():
    return sorted(PRE_RULING_ROWS + RULING_GLOSSES)


def check_preconditions(fetch, dialect):
    """Each ruling lemma must currently be
    UNASSIGNED (absent from gnts_lemma_strongs)
    and each Strong's well-formed and free of a
    strongs_name_meaning row; each ruled number
    must be either entirely UNUSED in the bridge
    or held by exactly its one named SHARED
    twin; the ruling table must hold exactly the
    twenty-seven standing rows. Returns the bridge
    row count."""
    have = {r[0] for r in fetch(
        'SELECT lemma FROM gnts_lemma_strongs')}
    holders = {}
    for lem, st in fetch(
            'SELECT lemma, strongs FROM '
            'gnts_lemma_strongs'):
        holders.setdefault(st, []).append(lem)
    named = {r[0] for r in fetch(
        'SELECT strongs FROM strongs_name_meaning')}
    for lem, st, _vb, _vc, _vd in RULINGS:
        assert VALID_STRONGS.match(st), st
        assert lem not in have, \
            f'{lem} already in gnts_lemma_strongs'
        hs = sorted(holders.get(st, []))
        if st in SHARED:
            assert hs == [SHARED[st]], \
                f'{st} held by {hs}, want exactly ' \
                f'[{SHARED[st]}]'
        else:
            assert hs == [], \
                f'{st} already used by {hs}'
        assert st not in named, \
            f'{st} has a strongs_name_meaning row'
    rr = ruling_rows_of(fetch, dialect)
    assert rr == sorted(PRE_RULING_ROWS), \
        f'ruling table pre-state differs: {rr}'
    return len(have)


def tbesg_of(fetch):
    try:
        rows = fetch('SELECT strongs, gloss FROM '
                     'strongs_gloss_fallback_tbesg')
    except Exception:
        return None
    return {s: g for s, g in rows if g}


def canonical_lines(fetch):
    rows = fetch('SELECT lemma, strongs, route, status, '
                 'votes_b, votes_c, votes_d FROM '
                 'gnts_lemma_strongs')
    lines = []
    for lem, st, route, status, vb, vc, vd in sorted(
            rows, key=lambda r: r[0]):
        lines.append(f'{lem}|{st}|{route}|{status}|'
                     f'{vb}|{vc}|{vd}\n')
    return lines


def canonical_hash(fetch):
    h = hashlib.sha256()
    for line in canonical_lines(fetch):
        h.update(line.encode('utf-8'))
    return h.hexdigest()


def ruling_lines(rows):
    return [f'{lem}|{gloss}|{src}\n'
            for lem, gloss, src in sorted(rows)]


def run_gates(fetch, dialect, apply_changes):
    """apply_changes() performs the four bridge
    INSERTs and the four ruling INSERTs inside
    the caller's transaction. Returns 0 on ALL
    PASS."""
    n_pre = check_preconditions(fetch, dialect)
    assert n_pre == EXPECTED_PRE_ROWS, \
        f'pre rows {n_pre} != {EXPECTED_PRE_ROWS}'
    tg = tbesg_of(fetch)
    pre, _b = display_map11(fetch, dialect, tg)
    assert len(pre) == EXPECTED_PRE_LEMMAS, len(pre)
    pre_named = {}
    for lem, exp in NAMED_CHECKS.items():
        got = pre.get(lem)
        pre_named[lem] = got
        assert got == exp, \
            f'named pre-check {lem}: {got!r} != {exp!r}'
    apply_changes()
    tg2 = tbesg_of(fetch)
    post, _b2 = display_map11(fetch, dialect, tg2)
    ok = True
    bad_a = [l for l in pre if post.get(l) != pre[l]]
    print(f'GATE A (no regression): {len(pre)} lemmas '
          f'displayable pre; mismatches post: {len(bad_a)}')
    for l in bad_a[:10]:
        print(f'  MISMATCH {l}: {pre[l]!r} -> '
              f'{post.get(l)!r}')
    if bad_a:
        ok = False
    for lem, exp in NAMED_CHECKS.items():
        got = post.get(lem)
        mark = 'OK' if got == exp else 'DEVIATES'
        print(f'  named check {lem}: {pre_named[lem]!r} '
              f'-> {got!r} (expected {exp!r}) {mark}')
        if got != exp:
            ok = False
    gained = sorted(set(post) - set(pre))
    want = sorted(lem for lem, _s, *_v in RULINGS)
    print(f'GATE B (the gain): targets {len(want)}; '
          f'gained {len(gained)}; exact match: '
          f'{gained == want}')
    if gained != want:
        ok = False
        print(f'  missing: {sorted(set(want) - set(gained))}')
        print(f'  extra: {sorted(set(gained) - set(want))}')
    for lem in want:
        got = post.get(lem)
        exp = EXPECTED_DISPLAY[lem]
        mark = 'OK' if got == exp else 'DEVIATES'
        print(f'  {lem}: {got!r} (expected {exp!r}) {mark}')
        if got != exp:
            ok = False
    rr = ruling_rows_of(fetch, dialect)
    want_rr = expected_ruling_table()
    print(f'ruling table post: {len(rr)} rows (want '
          f'{len(want_rr)}); ruling hash '
          f'{ruling_hash(rr)}')
    if rr != want_rr:
        ok = False
        print(f'  ruling rows differ: {rr}')
    lemma_tokens = Counter()
    all_lemmas = set()
    for (lem,) in fetch('SELECT lemma_source FROM '
                        'gnts_words WHERE lemma_source '
                        'IS NOT NULL'):
        lemma_tokens[lem] += 1
        all_lemmas.add(lem)
    tot_tokens = sum(lemma_tokens.values())
    pre_tok = sum(lemma_tokens[l] for l in pre)
    post_tok = sum(lemma_tokens[l] for l in post)
    print(f'GATE C (accounting): displayable lemmas '
          f'{len(pre)} -> {len(post)} of {len(all_lemmas)}; '
          f'displayable tokens {pre_tok} -> {post_tok} of '
          f'{tot_tokens} '
          f'({100.0 * post_tok / tot_tokens:.2f}%)')
    if len(post) != EXPECTED_POST_LEMMAS:
        ok = False
    if pre_tok != EXPECTED_PRE_TOKENS or \
            post_tok != EXPECTED_POST_TOKENS:
        ok = False
        print(f'  token expectation mismatch: pre '
              f'{pre_tok} (want {EXPECTED_PRE_TOKENS}), '
              f'post {post_tok} (want '
              f'{EXPECTED_POST_TOKENS})')
    print('GATES:', 'ALL PASS' if ok else 'FAILURE')
    return 0 if ok else 1


# ---------------- SQLite ----------------

def sqlite_fetch(db):
    return lambda sql: db.execute(sql).fetchall()


def _changes_sqlite(db):
    def apply_changes():
        db.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(?,?,?,?,?,?,?)', ruling_rows())
        db.executemany(
            'INSERT INTO gnts_lemma_gloss_ruling '
            'VALUES (?,?,?)', RULING_GLOSSES)
    return apply_changes


def gates_sqlite(db_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    try:
        rc = run_gates(fetch, 'sqlite',
                       _changes_sqlite(db))
    finally:
        db.rollback()
        db.close()
    return rc


def apply_sqlite(db_path):
    db = sqlite3.connect(db_path)
    fetch = sqlite_fetch(db)
    check_preconditions(fetch, 'sqlite')
    _changes_sqlite(db)()
    db.commit()
    back = fetch("SELECT lemma, strongs FROM "
                 "gnts_lemma_strongs WHERE route = "
                 f"'{ROUTE}' AND lemma IN "
                 f"({','.join(repr(l) for l, *_ in RULINGS)}) "
                 "ORDER BY lemma")
    print(f'sqlite apply: pass-22 ruling rows '
          f'{len(back)}: {back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    rr = ruling_rows_of(fetch, 'sqlite')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == expected_ruling_table(), rr
    print(f'canonical table hash {canonical_hash(fetch)}')
    db.close()
    return 0


def export_sqlite(db_path, path):
    db = sqlite3.connect(f'file:{db_path}?mode=ro',
                         uri=True)
    fetch = sqlite_fetch(db)
    lines = canonical_lines(fetch)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} lines to {path}; '
          f'sha256 {canonical_hash(fetch)}')
    db.close()
    return 0


def export_ruling_sqlite(db_path, path):
    db = sqlite3.connect(f'file:{db_path}?mode=ro',
                         uri=True)
    fetch = sqlite_fetch(db)
    rows = ruling_rows_of(fetch, 'sqlite')
    lines = ruling_lines(rows)
    h = hashlib.sha256()
    for line in lines:
        h.update(line.encode('utf-8'))
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} ruling lines to '
          f'{path}; sha256 {h.hexdigest()}')
    db.close()
    return 0


# ---------------- PostgreSQL (Lampy host) ----------------

def pg_connect():
    import psycopg2
    return psycopg2.connect(dbname='bible', host='/tmp',
                            user='postgres')


def pg_fetch(cur):
    def fetch(sql):
        cur.execute(sql)
        return cur.fetchall()
    return fetch


def _changes_pg(cur):
    def apply_changes():
        cur.executemany(
            'INSERT INTO gnts_lemma_strongs VALUES '
            '(%s,%s,%s,%s,%s,%s,%s)', ruling_rows())
        cur.executemany(
            'INSERT INTO gnts_lemma_gloss_ruling '
            'VALUES (%s,%s,%s)', RULING_GLOSSES)
    return apply_changes


def gates_pg():
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    try:
        rc = run_gates(fetch, 'pg', _changes_pg(cur))
    finally:
        con.rollback()
        con.close()
    return rc


def apply_pg():
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    check_preconditions(fetch, 'pg')
    _changes_pg(cur)()
    con.commit()
    cur.execute("SELECT lemma, strongs FROM "
                "gnts_lemma_strongs WHERE route = "
                f"'{ROUTE}' AND lemma IN "
                f"({','.join(repr(l) for l, *_ in RULINGS)}) "
                "ORDER BY lemma")
    back = cur.fetchall()
    print(f'PG apply: pass-22 ruling rows {len(back)}: '
          f'{back}')
    assert sorted(back) == sorted(
        (lem, st) for lem, st, *_v in RULINGS), back
    rr = ruling_rows_of(fetch, 'pg')
    print(f'ruling rows {len(rr)}; ruling hash '
          f'{ruling_hash(rr)}')
    assert rr == expected_ruling_table(), rr
    print(f'canonical table hash {canonical_hash(fetch)}')
    con.close()
    return 0


def export_pg(path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    lines = canonical_lines(fetch)
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} lines to {path}; '
          f'sha256 {canonical_hash(fetch)}')
    con.close()
    return 0


def export_ruling_pg(path):
    con = pg_connect()
    cur = con.cursor()
    fetch = pg_fetch(cur)
    rows = ruling_rows_of(fetch, 'pg')
    lines = ruling_lines(rows)
    h = hashlib.sha256()
    for line in lines:
        h.update(line.encode('utf-8'))
    with open(path, 'w', encoding='utf-8') as f:
        f.writelines(lines)
    print(f'exported {len(lines)} ruling lines to '
          f'{path}; sha256 {h.hexdigest()}')
    con.close()
    return 0


def main():
    args = sys.argv[1:]
    here = os.path.dirname(os.path.abspath(__file__))
    default_db = os.path.join(here, 'bible_v2.db')
    if not args:
        print(__doc__)
        return 2
    mode = args[0]
    if mode == '--gates':
        return gates_sqlite(args[1] if len(args) > 1
                            else default_db)
    if mode == '--apply-sqlite':
        return apply_sqlite(args[1] if len(args) > 1
                            else default_db)
    if mode == '--export':
        return export_sqlite(args[2] if len(args) > 2
                             else default_db, args[1])
    if mode == '--export-ruling':
        return export_ruling_sqlite(
            args[2] if len(args) > 2 else default_db,
            args[1])
    if mode == '--gates-pg':
        return gates_pg()
    if mode == '--apply-pg':
        return apply_pg()
    if mode == '--export-pg':
        return export_pg(args[1])
    if mode == '--export-ruling-pg':
        return export_ruling_pg(args[1])
    print(f'unknown mode {mode}')
    return 2


if __name__ == '__main__':
    sys.exit(main())
