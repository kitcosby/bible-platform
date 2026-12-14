#!/usr/bin/env python3
"""Build the Meqabyan gloss layer: a Ge'ez word layer for books 93-95
(MeQabyan I-III), the analogue of the Greek gloss bridge (CR-009).

Two new tables, nothing pre-existing touched:

  meqabyan_words(verse_id, position, surface)
      Every Ge'ez token of books 93-95, tokenized from the Beta
      masaheft TEI (sources/meqabyan/tei/) with the coverage study's
      own tokenizer (p3_classify.py toks_of: Ethiopic punctuation
      becomes space, edge punctuation stripped, a token must contain
      a fidel character). Verse = the TEI <l> unit's ordinal position
      within its chapter, exactly the grid rule of
      promote_meqabyan.py.

  meqabyan_gloss(form PK, tokens, bucket, gloss, gloss_lang, route,
                 target, entry_n, evidence, proper_name)
      One row per distinct form (9,276). Every gloss carries its
      source route, like the Greek bridge's route column. Routes, in
      precedence order:
        kit_ruling             Kit's ruled English gloss, verbatim
                               (RULINGS_2026-12-14.md: batch 1 CSV,
                               volleys 1-5, bulk layer 1).
        kit_ruling_variant     Bulk layer 2: Kit-ruled one-edit
                               variant; gloss is the target's gloss
                               (recorded in the rulings table where
                               given, else resolved from the target).
        kit_ruling_segmentation Bulk layer 3: Kit-ruled segmentation;
                               gloss is the stem's gloss (recorded
                               where given, else resolved).
        kit_ruling_artifact    Bulk layer 4 / batch 1 artifacts:
                               split-token forms, not lexemes.
        dillmann_headword      Form is a Dillmann headword (entry
                               gloss verbatim, Latin, tables/dillmann).
        dillmann_body          Form occurs in exactly one Dillmann
                               entry's body (passes' rule).
        fold_canon/fold_dillmann Pass-3 fold match (proven fold
                               classes: ha-series, 'a, sa, tsa).
        segmentation           Passes 4-5 segmentation onto an
                               attested stem (chain recorded).
        canon_stem             Coverage bucket-B rule: stem attested
                               in the Ethiopian canon; gloss is the
                               stem's Dillmann gloss.
        name                   Pass-6 confirmed/probable proper name;
                               gloss is the authority identification.
        artifact_split         Pass-recorded split-word tail/head.
        unresolved             No gloss. Gloss is NULL, never guessed.
      Kit's rulings override every lexicon route (the Greek bridge's
      ruling-first rule). Medium/low candidates from the bulk run are
      NOT glosses and are never loaded here; they stay unresolved
      until ruled.

Homograph rule: a form cited under several Dillmann entries is
resolved only by the lexicon's own structure — the entry whose
headword IS the form wins, and a bare-pointer stub ('<word>: vid.
sub ...' naming a different word first) is dropped when a full
headword entry remains. Anything still tied stays unglossed
(route dillmann_headword_ambiguous), never guessed.

Gates (all must pass before commit):
  * Tokenization reproduces the coverage study exactly: per-book
    Ge'ez tokens 12,113 / 6,651 / 3,530 (total 22,294), distinct
    forms 9,276, buckets A 5,291 forms / 17,706 tokens, B 894 /
    1,061, C 3,091 / 3,527, and every C form's token count equals
    tables/meqabyan/meqabyan_residue_classification.csv.
  * The ruled set extracted from the records is exactly 462 forms
    (20 batch 1 + 25 volleys + 417 bulk).
  * Pre-existing tables unchanged (books/verses counts), FK
    violations unchanged vs the pre-count (baseline 176,042, all
    kjv_words.strongs), quick_check ok.

Inputs beyond the repo: canon_forms.json and dillmann_index.json
from the Lampy study directory (/home/mcpgw/projects/meqabyan-study/,
the coverage study's own indices), staged in the working directory
named by --study-dir. The Dillmann entry texts themselves come from
the repo's tables/dillmann/dillmann_entries.csv (PR #65), whose
CC BY-SA-NC 4.0 term rides with anything derived from it.

Usage: build_meqabyan_gloss.py --db DB --study-dir DIR [--apply]
Without --apply the build runs in a transaction and rolls back
(trial mode); pass a copy for trials.
"""
import argparse, csv, json, re, sqlite3, sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

ap = argparse.ArgumentParser()
ap.add_argument('--db', required=True)
ap.add_argument('--study-dir', required=True)
ap.add_argument('--apply', action='store_true')
a = ap.parse_args()

ROOT = __file__.rsplit('/', 1)[0]
TEI = {93: 'sources/meqabyan/tei/LIT1819Maccab.xml',
       94: 'sources/meqabyan/tei/LIT5840SecondEthioMaccabees.xml',
       95: 'sources/meqabyan/tei/LIT5839ThirdEthioMaccabees.xml'}
NS = {'t': 'http://www.tei-c.org/ns/1.0'}
NST = '{http://www.tei-c.org/ns/1.0}'

# ---------- tokenizer: the coverage study's own (p3_classify.py) ----------
ETH_PUNCT = '፡።፣፤፥፦፧፨'
EDGE = set(ETH_PUNCT + '.,;:!?()[]{}"\'«»“”‘’—–-*/\\<>_=+~`@#$%^&|')
def toks_of(text):
    for p in ETH_PUNCT: text = text.replace(p, ' ')
    out = []
    for raw in text.split():
        t = raw
        while t and t[0] in EDGE: t = t[1:]
        while t and t[-1] in EDGE: t = t[:-1]
        if t and any('\u1200' <= ch <= '\u137f' for ch in t): out.append(t)
    return out
def collect_no_note(elem, out):
    if elem.text: out.append(elem.text)
    for child in elem:
        if child.tag != NST + 'note': collect_no_note(child, out)
        if child.tail: out.append(child.tail)

# ---------- folding: the passes' proven classes (p3_classify.py) ----------
FOLD = {}
for src_base, tgt_base in [(0x1210, 0x1200), (0x1280, 0x1200), (0x12D0, 0x12A0),
                           (0x1220, 0x1230), (0x1340, 0x1338)]:
    for i in range(7):
        FOLD[chr(src_base + i)] = chr(tgt_base + i)
def fold(s): return ''.join(FOLD.get(ch, ch) for ch in s)

# ---------- load study indices ----------
canon = json.load(open(f'{a.study_dir}/canon_forms.json'))['forms']
canon_set = set(canon)
didx = json.load(open(f'{a.study_dir}/dillmann_index.json'))
HW = didx['headwords']          # form -> [entry_n, ...]
BODY = didx['body']             # form -> [[headword, entry_n], ...]
fold_canon = defaultdict(set)
for f in canon_set: fold_canon[fold(f)].add(f)
fold_hw = defaultdict(set)
for hw, ns in HW.items():
    for n in ns: fold_hw[fold(hw)].add((hw, n))

# ---------- Dillmann entry texts (repo table, PR #65) ----------
entries = {}                    # entry_n (str) -> (headword, latin_gloss)
with open(f'{ROOT}/tables/dillmann/dillmann_entries.csv') as fh:
    for r in csv.DictReader(fh):
        entries[r['entry_n']] = (r['headword'], r['latin_gloss'])
def entry_gloss(n):
    return entries.get(str(n), (None, None))[1]

SEG_PRE = ['እስከ', 'እም', 'ወ', 'ዘ', 'የ', 'በ', 'ለ', 'ከ', 'ኢ']
SEG_WEAK = ['ይ', 'ት', 'አ', 'ን']
SEG_SUF = ['ከሙ', 'ከን', 'ሆሙ', 'ሆን', 'ሙ', 'የ', 'ከ', 'ኪ', 'ሁ', 'ሃ', 'ነ', 'ኒ',
           'ዎ', 'ዋ', 'ኦ', 'ኩ', 'ክ']
def bound_restore(s):
    if s and (ord(s[-1]) % 8) == 5: return s[:-1] + chr(ord(s[-1]) - 5)
    return None
def seg_parses(f, attested):
    """(stem, chain) parses with the passes 4-5 inventory plus the bulk
    run's three disclosed extensions (-ዎ/-ኦ, -ኩ, bound-stem
    restoration). `attested(stem)` decides which stems count."""
    out = []
    def rec(rest, pre, suf, weak):
        variants = [rest] + ([bound_restore(rest)] if bound_restore(rest) else [])
        for st in variants:
            # A parse must transform the form: the zero-affix parse
            # (stem = the whole form) attests nothing and poisons
            # uniqueness for every canon-attested form.
            stripped = bool(pre) or bool(suf) or weak or st != rest
            if stripped and len(st) >= 2 and attested(st):
                out.append((st, '+'.join(pre + [st] + suf)))
        if len(suf) < 2:
            for s in SEG_SUF:
                if rest.endswith(s) and len(rest) > len(s):
                    rec(rest[:-len(s)], pre, [s] + suf, weak)
        if not weak:
            for w in SEG_WEAK:
                if rest.startswith(w) and len(rest) > 1:
                    rec(rest[1:], pre + [w], suf, True)
        if len(pre) < 2:
            for p in SEG_PRE:
                if rest.startswith(p) and len(rest) > len(p):
                    rec(rest[len(p):], pre + [p], suf, weak)
    rec(f, [], [], False)
    return out

def pick_entry(s):
    """Resolve a multi-entry headword index hit by the lexicon's own
    structure: prefer entries whose CSV headword IS the string; among
    those, drop bare-pointer stubs (a gloss that is only '<word>:
    vid. sub ...' naming a different word first) when a full entry
    remains. Returns entry_n or None (genuinely ambiguous)."""
    exact = [n for n in HW.get(s, []) if entries[str(n)][0] == s]
    if len(exact) == 1: return exact[0]
    if len(exact) > 1:
        full = []
        for n in exact:
            g = entries[str(n)][1] or ''
            m = re.match(r'\s*(\S+?)[:፡]?\s*vid\. sub', g)
            if m and m.group(1) != s: continue  # bare pointer elsewhere
            full.append(n)
        if len(full) == 1: return full[0]
    return None

def gloss_of_string(s):
    """Dillmann gloss for an arbitrary string (canon target/stem):
    headword (unique entry) -> body (unique entry) -> fold headword
    (unique) -> segmentation onto a unique Dillmann-headword stem.
    Returns (gloss, entry_n) or (None, None)."""
    ns = HW.get(s, [])
    if len(ns) == 1: return entry_gloss(ns[0]), ns[0]
    if len(ns) > 1:
        n = pick_entry(s)
        if n is None: return None, None
        return entry_gloss(n), n
    bs = {nn for _hw, nn in BODY.get(s, [])}
    if len(bs) == 1:
        n = next(iter(bs)); return entry_gloss(n), n
    if len(bs) > 1: return None, None
    fh = fold_hw.get(fold(s), set())
    if len(fh) == 1:
        _hw, n = next(iter(fh)); return entry_gloss(n), n
    stems = {st for st, _c in seg_parses(s, lambda st: st in HW)}
    if len(stems) == 1:
        st = stems.pop()
        ns = HW[st]
        if len(ns) == 1: return entry_gloss(ns[0]), ns[0]
        n = pick_entry(st)
        if n is not None: return entry_gloss(n), n
    return None, None

# ---------- tokenize the TEI, verse by verse ----------
db = sqlite3.connect(a.db)
db.execute('PRAGMA foreign_keys=ON')
cur = db.cursor()
grid = {}                       # (book, chapter, verse) -> verse_id
for vid, b, c, v in cur.execute(
        'SELECT verse_id, book_id, chapter, verse FROM verses '
        'WHERE book_id IN (93,94,95)'):
    grid[(b, c, v)] = vid
if len(grid) != 1404: sys.exit(f'ABORT: grid rows for 93-95 = {len(grid)}, want 1404')

words = []                      # (verse_id, position, surface)
form_tokens = Counter()
form_books = defaultdict(Counter)
for book, path in TEI.items():
    root = ET.parse(f'{ROOT}/{path}').getroot()
    ed = root.find(".//t:div[@type='edition']", NS)
    if ed is None: sys.exit(f'ABORT: no edition div in {path}')
    chs = ed.findall("t:div[@subtype='chapter']", NS)
    for c in chs:
        chno = int(c.get('n'))
        for i, l in enumerate(c.findall('.//t:l', NS)):
            vid = grid.get((book, chno, i + 1))
            if vid is None: sys.exit(f'ABORT: no grid verse {book} {chno}:{i+1}')
            parts = []; collect_no_note(l, parts)
            for pos, t in enumerate(toks_of(' '.join(parts)), 1):
                words.append((vid, pos, t))
                form_tokens[t] += 1
                form_books[t][book] += 1

# ---------- buckets (coverage study rules) ----------
PROCL = ['እም', 'ወ', 'በ', 'ለ', 'ከ', 'ዘ', 'የ']
SUFF = ['ከሙ', 'ከን', 'ሆሙ', 'ሆን', 'የ', 'ከ', 'ኪ', 'ሁ', 'ሃ', 'ነ', 'ኒ', 'ዎ', 'ዋ']
def b_stem(f):
    """Coverage bucket-B stem: strip <=1 proclitic and/or <=1 suffix,
    remainder >= 2 fidel and attested exactly in the canon."""
    cands = [f]
    for p in PROCL:
        if f.startswith(p) and len(f) > len(p): cands.append(f[len(p):])
    base = list(cands)
    for c in base:
        for s in SUFF:
            if c.endswith(s) and len(c) > len(s): cands.append(c[:-len(s)])
    for c in cands[1:]:
        if len(c) >= 2 and c in canon_set: return c
    return None
bucket = {}
b_stems = {}
for f in form_tokens:
    if f in canon_set: bucket[f] = 'A'
    else:
        st = b_stem(f)
        if st: bucket[f] = 'B'; b_stems[f] = st
        else: bucket[f] = 'C'

# ---------- GATE: tokenization reproduces the coverage study ----------
per_book = Counter()
for (vid, _p, _s) in words: pass
book_of_vid = {vid: b for (b, c, v), vid in grid.items()}
for vid, _p, _s in words: per_book[book_of_vid[vid]] += 1
assert per_book[93] == 12113 and per_book[94] == 6651 and per_book[95] == 3530, per_book
assert len(words) == 22294, len(words)
assert len(form_tokens) == 9276, len(form_tokens)
bt = Counter(); bf = Counter()
for f, n in form_tokens.items(): bt[bucket[f]] += n; bf[bucket[f]] += 1
assert (bf['A'], bt['A']) == (5291, 17706), (bf, bt)
assert (bf['B'], bt['B']) == (894, 1061), (bf, bt)
assert (bf['C'], bt['C']) == (3091, 3527), (bf, bt)
with open(f'{ROOT}/tables/meqabyan/meqabyan_residue_classification.csv') as fh:
    classif = {r['form']: r for r in csv.DictReader(fh)}
assert set(classif) == {f for f in form_tokens if bucket[f] == 'C'}
for f, r in classif.items():
    assert form_tokens[f] == int(r['token_count']), f
print('GATE tokenization/buckets/classification: PASS '
      f'(22,294 tokens; 9,276 forms; A 5,291/17,706 B 894/1,061 C 3,091/3,527)')

# ---------- Kit's rulings: extract the ruled set (must total 462) ----------
rulings = {}   # form -> dict(gloss, lang, route, target, evidence, proper_name)
def add_ruling(form, **kw):
    if form in rulings: sys.exit(f'ABORT: duplicate ruling for {form}')
    rulings[form] = kw

with open(f'{ROOT}/tables/meqabyan/meqabyan_rulings_batch1.csv') as fh:
    for r in csv.DictReader(fh):
        add_ruling(r['form'], gloss=r['ruling'], lang='en', route='kit_ruling',
                   target=None, entry_n=None,
                   evidence=f"RULINGS batch 1 #{r['item']}: {r['basis']}",
                   proper_name=0)
n_batch1 = len(rulings)

rul_md = open(f'{ROOT}/sources/meqabyan/RULINGS_2026-12-14.md').read()
# volleys: the section between the volleys header and the bulk header
vsec = rul_md.split('# Volleys 1–5 rulings', 1)[1].split('## Bulk run', 1)[0]
lines = []
for ln in vsec.splitlines():
    if ln.startswith('- '): lines.append(ln)
    elif ln.startswith('  ') and lines: lines[-1] += ' ' + ln.strip()
    elif ln.strip() == '': pass
    else: lines.append(ln)  # headers etc. are filtered by the regex below
n_volley = 0
for ln in lines:
    m = re.match(r'- (\S+) \(\d+\) — (.*)$', ln)
    if not m: continue
    form, rest = m.groups()
    q = re.search(r'\*\*"([^"]+)"\*\*|"([^"]+)"', rest)
    gloss = (q.group(1) or q.group(2)) if q else None
    pn = 1 if ('NAME:' in rest or 'transliterate' in rest) else 0
    add_ruling(form, gloss=gloss, lang='en', route='kit_ruling', target=None,
               entry_n=None, evidence='RULINGS volleys 1-5: ' + rest[:160],
               proper_name=pn)
    n_volley += 1

# bulk layers: markdown tables under their ### headers
def table_rows(header):
    sec = rul_md.split(header, 1)[1]
    sec = sec.split('\n### ', 1)[0].split('\n## ', 1)[0]
    rows = []
    for ln in sec.splitlines():
        if ln.startswith('| ') and '---' not in ln and 'Form |' not in ln:
            rows.append([c.strip() for c in ln.strip('|').split('|')])
    return rows

n_l1 = 0
for cells in table_rows('### Layer 1'):
    form, gloss = cells[0], cells[2]
    ev = '|'.join(cells[3:])
    add_ruling(form, gloss=gloss, lang='en', route='kit_ruling', target=None,
               entry_n=None, evidence='RULINGS bulk layer 1: ' + ev[:200],
               proper_name=0)
    n_l1 += 1
layer2 = {}   # resolved after the table exists: form -> (target, edit, attestation, recorded gloss)
for cells in table_rows('### Layer 2'):
    layer2[cells[0]] = (cells[2], cells[3], cells[4], '|'.join(cells[5:]))
layer3 = {}   # form -> (analysis, stem_attestation, recorded gloss)
for cells in table_rows('### Layer 3'):
    layer3[cells[0]] = (cells[2], '|'.join(cells[3:-1]), cells[-1])
n_l4 = 0
for cells in table_rows('### Layer 4'):
    form, ident, ev = cells[0], cells[2], '|'.join(cells[3:])
    add_ruling(form, gloss=ident, lang='en', route='kit_ruling_artifact',
               target=None, entry_n=None,
               evidence='RULINGS bulk layer 4: ' + ev[:200], proper_name=0)
    n_l4 += 1
print(f'rulings extracted: batch1 {n_batch1}, volleys {n_volley}, '
      f'layer1 {n_l1}, layer2 {len(layer2)}, layer3 {len(layer3)}, layer4 {n_l4}')
assert n_batch1 == 20 and n_volley == 25 and n_l1 == 27 and n_l4 == 1
assert len(layer2) == 304 and len(layer3) == 85
assert n_batch1 + n_volley + n_l1 + n_l4 + len(layer2) + len(layer3) == 462
print('GATE ruled set = 462: PASS')

# ---------- pass records for C forms ----------
passes = {}
for n in range(1, 7):
    passes[n] = json.load(open(
        f'{ROOT}/sources/meqabyan/dillmann_pass{n}_2026-12-14.json'))['forms']

# ---------- gloss assembly ----------
G = {}   # form -> row dict
def put(form, gloss, lang, route, target=None, entry_n=None, evidence='', pn=0):
    G[form] = dict(gloss=gloss, lang=lang, route=route, target=target,
                   entry_n=entry_n, evidence=evidence, proper_name=pn)

# 1. rulings with an explicit gloss (batch 1, volleys, layer 1, layer 4)
for form, r in rulings.items():
    put(form, r['gloss'], r['lang'], r['route'], evidence=r['evidence'],
        pn=r['proper_name'])
# 2. C forms resolved by the passes (not ruled)
for form, r in classif.items():
    if form in G: continue
    disp = r['final_disposition']
    if disp == 'RESIDUE': continue
    ev = r['evidence']
    if disp == 'DILLMANN-HEADWORD':
        rec = passes[1][form]
        put(form, rec.get('gloss'), 'la', 'dillmann_headword',
            target=(rec.get('matched_headwords') or [None])[0],
            entry_n=rec.get('dillmann_entry_n'), evidence=ev,
            pn=1 if rec.get('proper_name') else 0)
    elif disp == 'DILLMANN-BODY':
        rec = passes[2][form]
        ents = rec.get('entries', [])
        if len(ents) == 1:
            n = ents[0]['entry_n']
            put(form, entry_gloss(n), 'la', 'dillmann_body',
                target=ents[0]['headword'], entry_n=n, evidence=ev)
        else:
            put(form, None, None, 'dillmann_body_ambiguous', evidence=ev)
    elif disp in ('FOLD-CANON', 'FOLD-DILLMANN'):
        rec = passes[3][form]
        matches = rec.get('matches', [])
        done = False
        for mch in matches:
            for src in mch.get('sources', []):
                if src['kind'] == 'dillmann-headword' and src['entries_n']:
                    n = src['entries_n'][0]
                    put(form, entry_gloss(n), 'la', 'fold_dillmann',
                        target=mch['form'], entry_n=n, evidence=ev); done = True; break
                if src['kind'] == 'dillmann-body' and src['in_entries']:
                    n = src['in_entries'][0]['n']
                    put(form, entry_gloss(n), 'la', 'fold_dillmann',
                        target=mch['form'], entry_n=n, evidence=ev); done = True; break
            if done: break
        if not done and matches and rec.get('ambiguity') == 1:
            t = matches[0]['form']
            g, n = gloss_of_string(t)
            put(form, g, 'la' if g else None, 'fold_canon', target=t,
                entry_n=n, evidence=ev)
        elif not done:
            put(form, None, None, 'fold_ambiguous', evidence=ev)
    elif disp in ('SEG-EXACT', 'SEG-FOLD', 'SEG-SUFFIX'):
        rec = passes[5].get(form) or passes[4].get(form)
        stem = rec.get('stem'); chain = rec.get('chain', '')
        n_found = None; hw_found = None
        for s in rec.get('stem_sources', []):
            if s['kind'] == 'dillmann-headword' and s.get('entries_n'):
                n_found = s['entries_n'][0]; break
            if s['kind'] == 'dillmann-body' and s.get('in_entries'):
                hw_found = s['in_entries'][0]['headword']; n_found = s['in_entries'][0]['n']; break
        if n_found:
            put(form, entry_gloss(n_found), 'la', 'segmentation', target=stem,
                entry_n=n_found, evidence=f'{ev} [chain {chain}]')
        else:
            g, n = (None, None)
            if stem: g, n = gloss_of_string(stem)
            put(form, g, 'la' if g else None, 'segmentation', target=stem,
                entry_n=n, evidence=f'{ev} [chain {chain}]')
    elif disp == 'ARTIFACT-SPLIT':
        put(form, None, None, 'artifact_split', evidence=ev)
    elif disp in ('NAME-CONFIRMED', 'NAME-PROBABLE'):
        rec = passes[6][form]
        evs = rec.get('evidence', [])
        ident = None
        for e in evs:
            ident = e.get('identification') or e.get('name')
            if ident: break
        put(form, ident, 'translit' if ident else None, 'name', evidence=ev, pn=1)
    else:
        sys.exit(f'ABORT: unknown disposition {disp} for {form}')

# 3. generic machinery for the rest (mostly buckets A and B)
def headword_route(form):
    ns = HW.get(form, [])
    if len(ns) == 1:
        return entry_gloss(ns[0]), ns[0], None
    if len(ns) > 1:
        gs = {entry_gloss(n) for n in ns}
        if len(gs) == 1: return gs.pop(), ns[0], None
        n = pick_entry(form)
        if n is not None: return entry_gloss(n), n, None
        return None, None, f'homograph entries {sorted(ns)}'
    return None, None, None
for form in sorted(form_tokens):
    if form in G: continue
    g, n, amb = headword_route(form)
    if amb:
        put(form, None, None, 'dillmann_headword_ambiguous', evidence=amb); continue
    if g is not None:
        put(form, g, 'la', 'dillmann_headword', entry_n=n,
            evidence=f'Dillmann headword, entry n{n}'); continue
    bs = {nn for _hw, nn in BODY.get(form, [])}
    if len(bs) == 1:
        n = next(iter(bs))
        put(form, entry_gloss(n), 'la', 'dillmann_body', entry_n=n,
            evidence=f'form occurs in Dillmann entry n{n} only'); continue
    fh = fold_hw.get(fold(form), set())
    if len(fh) == 1:
        hw, n = next(iter(fh))
        put(form, entry_gloss(n), 'la', 'fold_dillmann', target=hw, entry_n=n,
            evidence='fold match to Dillmann headword'); continue
    parses = seg_parses(form, lambda st: st in canon_set or st in HW or st in G)
    stems = {st for st, _c in parses}
    if len(stems) == 1:
        st = stems.pop(); chain = next(c for s2, c in parses if s2 == st)
        g = G.get(st, {}).get('gloss'); n = G.get(st, {}).get('entry_n')
        if g is None: g, n = gloss_of_string(st)
        put(form, g, 'la' if g else None, 'segmentation', target=st, entry_n=n,
            evidence=f'unique parse {chain}'); continue
    if bucket[form] == 'B' and form in b_stems:
        st = b_stems[form]
        g = G.get(st, {}).get('gloss'); n = G.get(st, {}).get('entry_n')
        if g is None: g, n = gloss_of_string(st)
        put(form, g, 'la' if g else None, 'canon_stem', target=st, entry_n=n,
            evidence='coverage bucket-B stem attested in canon'); continue
    fc = {t for t in fold_canon.get(fold(form), set()) if t != form}
    if len(fc) == 1:
        t = next(iter(fc)); g, n = gloss_of_string(t)
        if g is not None:
            put(form, g, 'la', 'fold_canon', target=t, entry_n=n,
                evidence='fold match to canon form, gloss resolved from it')
            continue
    put(form, None, None, 'unresolved',
        evidence='no route attests a gloss' if bucket[form] != 'C'
                 else 'pass residue: no attestation survived the passes')

# 4. resolve layer 2 / layer 3 ruling glosses (target/stem dependent)
AFFIX = set(SEG_PRE + SEG_WEAK + SEG_SUF)
for form, (target, edit, attest, recorded) in layer2.items():
    g = recorded or None
    n = None
    if g is None:
        g = G.get(target, {}).get('gloss'); n = G.get(target, {}).get('entry_n')
        if g is None: g, n = gloss_of_string(target)
    put(form, g, 'la' if g and g != recorded else 'en', 'kit_ruling_variant',
        target=target, entry_n=n,
        evidence=f'RULINGS bulk layer 2: variant of {target} ({edit}; {attest})')
for form, (analysis, attest, recorded) in layer3.items():
    g = recorded or None
    n = None; stem = None
    m = re.search(r'Dillmann headword n(\d+)', attest)
    if g is None and m:
        n = m.group(1); g = entry_gloss(n)
    if g is None:
        m = re.search(r'n(\d+)', attest)
        if m: n = m.group(1); g = entry_gloss(n)
    if g is None:
        core = re.sub(r'\([^)]*\)', '', analysis).strip()
        parts = [p for p in core.split('+') if p not in AFFIX]
        if parts:
            stem = max(parts, key=len)
            g = G.get(stem, {}).get('gloss'); n = G.get(stem, {}).get('entry_n')
            if g is None: g, n = gloss_of_string(stem)
    put(form, g, 'la' if g else None, 'kit_ruling_segmentation', target=stem,
        entry_n=n, evidence=f'RULINGS bulk layer 3: {analysis} [{attest[:120]}]')

assert set(G) == set(form_tokens), (len(G), len(form_tokens))
by_route = Counter(G[f]['route'] for f in G)
glossed = sum(1 for f in G if G[f]['gloss'])
print('routes:', dict(by_route))
print(f'glossed {glossed} / {len(G)} forms; '
      f'tokens glossed {sum(form_tokens[f] for f in G if G[f]["gloss"])} / 22294')

# ---------- DB gates + insert ----------
# Explicit transaction: Python's legacy sqlite3 mode implicitly commits
# DDL, which would leak empty tables out of a rolled-back trial (found
# on the 2026-12-14 trial). isolation_level=None + BEGIN keeps the
# CREATE TABLEs inside the transaction like everything else.
db.isolation_level = None
db.execute('BEGIN')
if cur.execute("SELECT 1 FROM sqlite_master WHERE type='table' "
               "AND name IN ('meqabyan_words','meqabyan_gloss')").fetchone():
    db.rollback(); sys.exit('ABORT: gloss tables already exist (double build refused)')
pre_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
pre_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
pre_fk = len(cur.execute('PRAGMA foreign_key_check').fetchall())
cur.execute('''CREATE TABLE meqabyan_words (
  verse_id INTEGER NOT NULL, position INTEGER NOT NULL, surface TEXT NOT NULL,
  PRIMARY KEY (verse_id, position))''')
cur.execute('''CREATE TABLE meqabyan_gloss (
  form TEXT PRIMARY KEY, tokens INTEGER NOT NULL, bucket TEXT NOT NULL,
  gloss TEXT, gloss_lang TEXT, route TEXT NOT NULL, target TEXT,
  entry_n TEXT, evidence TEXT, proper_name INTEGER NOT NULL DEFAULT 0)''')
cur.executemany('INSERT INTO meqabyan_words VALUES (?,?,?)', words)
cur.executemany(
    'INSERT INTO meqabyan_gloss VALUES (?,?,?,?,?,?,?,?,?,?)',
    [(f, form_tokens[f], bucket[f], G[f]['gloss'], G[f]['lang'], G[f]['route'],
      G[f]['target'], G[f]['entry_n'], G[f]['evidence'], G[f]['proper_name'])
     for f in sorted(G)])
nw = cur.execute('SELECT count(*) FROM meqabyan_words').fetchone()[0]
ng = cur.execute('SELECT count(*) FROM meqabyan_gloss').fetchone()[0]
assert nw == 22294 and ng == 9276, (nw, ng)
assert cur.execute('SELECT count(*) FROM books').fetchone()[0] == pre_books
assert cur.execute('SELECT count(*) FROM verses').fetchone()[0] == pre_verses
fk = len(cur.execute('PRAGMA foreign_key_check').fetchall())
qc = cur.execute('PRAGMA quick_check').fetchone()[0]
assert fk == pre_fk, (pre_fk, fk)
assert qc == 'ok', qc
print(f'GATE db: words {nw}, gloss rows {ng}, fk {pre_fk}->{fk}, quick_check {qc}')
if a.apply:
    db.execute('COMMIT'); print('COMMITTED')
else:
    db.execute('ROLLBACK'); print('TRIAL ONLY — rolled back')
