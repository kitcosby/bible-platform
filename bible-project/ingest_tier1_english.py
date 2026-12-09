#!/usr/bin/env python3
"""Tier 1 English-rendering ingest + Greek word alignment for one book.

Step after `promote_tier1_book.py` (grid layer). For the given book:
  1. Extracts the book's KJV Apocrypha text from the CrossWire SWORD
     KJVA module (public-domain KJV 1769; CrossWire general public
     license — see sources/kjva/README.md) and inserts verse-level
     English tokens into `kjv_words`, keyed to the book's existing
     grid verses through a hand-adjudicated verse remap TSV (the U-9
     pattern: KJV versification != LXX versification; a KJV verse is
     assigned to exactly one grid verse, grid verses whose content is
     folded into a neighbouring KJV verse are marked GAP and receive
     no rows — never duplicated, never guessed).
  2. Builds the Greek->English word alignment into `lxx_alignment`
     (new table, modelled on `gnt_alignment`) with the gloss-evidence
     bridge over `lxx_words`: a Greek word is aligned to a KJV token
     in the same verse when a normalized gloss / bol_gloss / lemma
     token of the Greek word equals the normalized KJV token;
     one-to-one, greedily by relative-position distance. Honest gaps
     where no gloss evidence matches. Method label 'gloss-bridge' —
     COMPUTED best-effort, not a source alignment.

The KJVA Apocrypha carries no Strong's keying (verified on extraction),
so `kjv_words.strongs` is inserted NULL; the script aborts if any
extracted token unexpectedly carries a Strong's number.

Refusals: book already has kjv_words rows; lxx_alignment already has
rows for the book; a remap row targets a grid verse that does not
exist; a grid verse is unaccounted for by the remap; an assigned KJV
verse is missing from the extracted text; a KJV verse is assigned
twice.

Gates (asserted before commit): books/verses counts unchanged;
kjv_words rows for all OTHER books unchanged; PRAGMA quick_check ok;
scoped PRAGMA foreign_key_check(kjv_words) count unchanged from its
pre-run value (the 176,042 baseline violations live in kjv_words
itself — strongs -> strongs; new rows carry strongs NULL) and
foreign_key_check(lxx_alignment) = 0 rows. The full-DB
foreign_key_check baseline is re-verified separately.

Usage: ingest_tier1_english.py --db DB --book-id 67 --osis TobBA \
         --kjva-abbr Tob --remap tier1_remap_tobit_ba.tsv [--limit N] [--apply]
Without --apply the transaction is rolled back (trial mode).
The zText decode and OSIS word extraction are adapted from
worker-out/kjv/build_kjv_words.py (same CrossWire source family).
"""
import argparse, re, sqlite3, struct, sys, unicodedata, zipfile, zlib
from html import unescape

ap = argparse.ArgumentParser()
ap.add_argument('--db', required=True)
ap.add_argument('--book-id', type=int, required=True)
ap.add_argument('--osis', required=True, help='lxx_crosswalk osis, e.g. TobBA')
ap.add_argument('--kjva-abbr', required=True, help='OSIS book abbr in KJVA, e.g. Tob')
ap.add_argument('--remap', required=True, help='grid->KJV verse remap TSV')
ap.add_argument('--zip', default='sources/kjva/KJVA-crosswire.zip')
ap.add_argument('--limit', type=int, default=0, help='only first N assigned verses (slice test)')
ap.add_argument('--apply', action='store_true')
a = ap.parse_args()

STRIP_CHARS = " \t.,;:!?\"'()[]{}<>«»‹›—–-–‐‑“”‘’…*†‡¶§\u00a0"

# ---------- KJVA zText decode + OSIS word extraction (adapted) ----------
def decode_records(zip_path):
    z = zipfile.ZipFile(zip_path)
    base = "modules/texts/ztext/kjva/ot"
    comp, idx, txt = z.read(base + ".bzv"), z.read(base + ".bzs"), z.read(base + ".bzz")
    blocks = []
    for b in range(len(idx) // 12):
        bs, bz, us = struct.unpack_from("<III", idx, b * 12)
        data = zlib.decompress(txt[bs:bs + bz])
        assert len(data) == us
        blocks.append(data)
    recs = []
    for i in range(len(comp) // 10):
        bn, vs, vz = struct.unpack_from("<IIH", comp, i * 10)
        recs.append("" if vz == 0 else blocks[bn][vs:vs + vz].decode("utf-8", "replace"))
    return recs

def verse_words(text):
    t = re.sub(r"<note\b.*?</note>", " ", text, flags=re.S | re.I)
    t = re.sub(r'<title\b[^>]*type="(main|chapter)"[^>]*>.*?</title>', " ", t, flags=re.S | re.I)
    t = re.sub(r"<divineName>(.*?)</divineName>", lambda m: unescape(m.group(1)).upper(), t, flags=re.S | re.I)
    t = re.sub(r"<milestone[^>]*/>", " ", t, flags=re.I)
    t = re.sub(r'<div\b[^>]*type="x-milestone"[^>]*/>', " ", t, flags=re.I)
    t = re.sub(r"<chapter\b[^>]*>", " ", t, flags=re.I)
    t = re.sub(r'<div\b[^>]*type="book"[^>]*>', " ", t, flags=re.I)
    t = re.sub(r'<title\b[^>]*type="(psalm|acrostic)"[^>]*>(.*?)</title>', r" \2 ", t, flags=re.S | re.I)
    t = re.sub(r"<inscription>(.*?)</inscription>", r" \1 ", t, flags=re.S | re.I)
    t = re.sub(r"<foreign\b[^>]*>(.*?)</foreign>", r" \1 ", t, flags=re.S | re.I)
    t = re.sub(r"<div\b[^>]*/>", " ", t)
    def wsub(m):
        attrs, inner = m.group(1), m.group(2)
        nums = []
        lm = re.search(r'lemma="([^"]*)"', attrs)
        if lm:
            for tok in lm.group(1).split():
                if tok.startswith("strong:"):
                    nums.append(tok[7:].upper())
        inner = unescape(re.sub(r"<[^>]*>", "", inner))
        return " " + " ".join(f"\x01{','.join(nums)}\x02{w}" for w in inner.split()) + " "
    t = re.sub(r"<w\b([^>]*)>(.*?)</w>", wsub, t, flags=re.S | re.I)
    def asub(m):
        inner = unescape(re.sub(r"<[^>]*>", "", m.group(1)))
        return " " + " ".join(f"\x01\x02{w}" for w in inner.split()) + " "
    t = re.sub(r'<transChange\b[^>]*type="added"[^>]*>(.*?)</transChange>', asub, t, flags=re.S | re.I)
    t = re.sub(r"<transChange\b[^>]*>(.*?)</transChange>", r" \1 ", t, flags=re.S | re.I)
    t = unescape(re.sub(r"<[^>]*>", " ", t))
    words = []
    for tok in t.split():
        m = re.match(r"\x01([^\x02]*)\x02(.*)$", tok, re.S)
        strongs, w = (m.group(1), m.group(2)) if m else ("", tok)
        w = w.strip(STRIP_CHARS)
        if w:
            words.append((w, strongs))
    return words

def extract_book(zip_path, abbr):
    book = ch = None
    v = 0
    out = {}
    for e in decode_records(zip_path):
        if not e.strip() or "x-importer" in e:
            continue
        for m in re.finditer(r'<div\b[^>]*type="book"[^>]*>', e):
            if re.search(r"\ssID\s*=", m.group(0)):
                om = re.search(r'osisID="([A-Za-z0-9]+)"', m.group(0))
                book = om.group(1) if om else None
                ch, v = None, 0
        for m in re.finditer(r"<chapter\b[^>]*\ssID\s*=[^>]*>", e):
            om = re.search(r'osisID="[A-Za-z0-9]+\.(\d+)"', m.group(0))
            ch, v = int(om.group(1)), 0
        words = verse_words(e)
        if words:
            v += 1
            if book == abbr:
                out[(ch, v)] = words
    return out

# ---------- remap ----------
def load_remap(path):
    rows = []
    for line in open(path, encoding="utf-8"):
        if line.startswith('#') or line.startswith('grid_ch') or not line.strip():
            continue
        p = line.rstrip('\n').split('\t')
        g = (int(p[0]), int(p[1]))
        k = (int(p[2]), int(p[3])) if p[2] != '' else None
        rows.append((g, k))
    return rows

# ---------- alignment ----------
def norm(tok):
    t = unicodedata.normalize('NFKD', tok.lower())
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', t)

def gloss_tokens(gloss, bol_gloss, lemma):
    toks = set()
    for field in (gloss, bol_gloss, lemma):
        if field:
            for tok in re.split(r'[;,\s/]+', field):
                n = norm(tok)
                if len(n) >= 2:
                    toks.add(n)
    return toks

kjv = extract_book(a.zip, a.kjva_abbr)
if not kjv:
    sys.exit(f'ABORT: no verses extracted for KJVA book {a.kjva_abbr}')
bad = [(k, w) for k, ws in kjv.items() for w, s in ws if s]
if bad:
    sys.exit(f'ABORT: {len(bad)} extracted tokens carry Strongs numbers (expected none for Apocrypha); first: {bad[0]}')
remap = load_remap(a.remap)

db = sqlite3.connect(a.db)
db.execute('PRAGMA foreign_keys=ON')
cur = db.cursor()

grid = {(ch, v): vid for vid, ch, v in
        cur.execute('SELECT verse_id, chapter, verse FROM verses WHERE book_id=?', (a.book_id,))}
if not grid:
    sys.exit(f'ABORT: no grid verses for book {a.book_id}')
if cur.execute('SELECT count(*) FROM kjv_words kw JOIN verses v ON v.verse_id=kw.verse_id WHERE v.book_id=?',
               (a.book_id,)).fetchone()[0]:
    sys.exit(f'ABORT: book {a.book_id} already has kjv_words rows')
cur.execute("""CREATE TABLE IF NOT EXISTS lxx_alignment (
  grid_verse_id INTEGER NOT NULL REFERENCES verses(verse_id),
  kjv_pos INTEGER NOT NULL,
  lxx_position INTEGER NOT NULL,
  method TEXT NOT NULL,
  PRIMARY KEY (grid_verse_id, kjv_pos, lxx_position))""")
if cur.execute('SELECT count(*) FROM lxx_alignment WHERE grid_verse_id IN (SELECT verse_id FROM verses WHERE book_id=?)',
               (a.book_id,)).fetchone()[0]:
    sys.exit(f'ABORT: lxx_alignment already has rows for book {a.book_id}')

seen_grid, seen_kjv, assign = set(), set(), []
for g, k in remap:
    if g not in grid:
        sys.exit(f'ABORT: remap targets grid verse {g} which does not exist for book {a.book_id}')
    if g in seen_grid:
        sys.exit(f'ABORT: grid verse {g} appears twice in remap')
    seen_grid.add(g)
    if k is not None:
        if k not in kjv:
            sys.exit(f'ABORT: remap assigns KJV verse {k} which is missing from the extracted text')
        if k in seen_kjv:
            sys.exit(f'ABORT: KJV verse {k} assigned twice')
        seen_kjv.add(k)
        assign.append((grid[g], k))
missing = set(grid) - seen_grid
if missing:
    sys.exit(f'ABORT: {len(missing)} grid verses unaccounted for by remap, e.g. {sorted(missing)[:5]}')
if a.limit:
    assign = assign[:a.limit]

pre_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
pre_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
pre_other_kjv = cur.execute('SELECT count(*) FROM kjv_words kw JOIN verses v ON v.verse_id=kw.verse_id WHERE v.book_id<>?',
                            (a.book_id,)).fetchone()[0]
# The 176,042 baseline violations live IN kjv_words (strongs -> strongs), so
# the scoped check on kjv_words returns the baseline itself; the gate is
# post-count == pre-count (new rows carry strongs NULL and cannot add any).
pre_fk_kjv = len(cur.execute('PRAGMA foreign_key_check(kjv_words)').fetchall())

next_kid = cur.execute('SELECT coalesce(max(kjv_word_id),0) FROM kjv_words').fetchone()[0]
n_words = 0
verse_kjv = {}  # grid verse_id -> [(kjv_pos, word)]
for vid, k in assign:
    toks = kjv[k]
    verse_kjv[vid] = []
    for i, (w, s) in enumerate(toks, 1):
        next_kid += 1
        cur.execute('INSERT INTO kjv_words(kjv_word_id, verse_id, kjv_pos, kjv_word, strongs) VALUES (?,?,?,?,NULL)',
                    (next_kid, vid, i, w))
        verse_kjv[vid].append((i, w))
        n_words += 1

greek = {}  # grid verse_id -> [(position, gloss_tokens)]
xw = cur.execute(
    "SELECT mt_verse_id, lxx_verse_id FROM lxx_crosswalk WHERE osis=? AND relation='lxx_only'",
    (a.osis,)).fetchall()
cur2 = db.cursor()
for vid, lxx_vid in xw:
    greek[vid] = [(pos, gloss_tokens(gl, bol, lem)) for pos, gl, bol, lem in cur2.execute(
        'SELECT position, gloss, bol_gloss, lemma FROM lxx_words WHERE verse_id=? ORDER BY position', (lxx_vid,))]

n_align = 0
aligned_greek = set()
for vid, ktoks in verse_kjv.items():
    grows = greek.get(vid, [])
    if not grows or not ktoks:
        continue
    knorm = [(pos, norm(w)) for pos, w in ktoks]
    cand = []
    for gpos, gtoks in grows:
        for kpos, kw in knorm:
            if kw and kw in gtoks:
                cand.append((abs(gpos / len(grows) - kpos / len(ktoks)), gpos, kpos))
    cand.sort()
    used_g, used_k = set(), set()
    for _, gpos, kpos in cand:
        if gpos in used_g or kpos in used_k:
            continue
        used_g.add(gpos); used_k.add(kpos)
        cur.execute("INSERT INTO lxx_alignment(grid_verse_id, kjv_pos, lxx_position, method) VALUES (?,?,?,'gloss-bridge')",
                    (vid, kpos, gpos))
        n_align += 1
        aligned_greek.add((vid, gpos))

post_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
post_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
post_other_kjv = cur.execute('SELECT count(*) FROM kjv_words kw JOIN verses v ON v.verse_id=kw.verse_id WHERE v.book_id<>?',
                             (a.book_id,)).fetchone()[0]
fk_kjv = cur.execute('PRAGMA foreign_key_check(kjv_words)').fetchall()
fk_al = cur.execute('PRAGMA foreign_key_check(lxx_alignment)').fetchall()
qc = cur.execute('PRAGMA quick_check').fetchone()[0]
print(f'fk(kjv_words) pre {pre_fk_kjv} -> post {len(fk_kjv)}')
n_grid = len(grid)
n_eng = len(verse_kjv)
tot_greek = sum(len(v) for v in greek.values())
print(f'book {a.book_id} ({a.osis}): grid verses {n_grid}, with English {n_eng}, '
      f'kjv_words inserted {n_words}, alignment rows {n_align}, '
      f'Greek words aligned {len(aligned_greek)}/{tot_greek}')
print(f'books {pre_books}->{post_books}, verses {pre_verses}->{post_verses}, '
      f'other-book kjv_words {pre_other_kjv}->{post_other_kjv}, '
      f'fk(kjv_words) {len(fk_kjv)}, fk(lxx_alignment) {len(fk_al)}, quick_check {qc}')
assert (post_books, post_verses, post_other_kjv) == (pre_books, pre_verses, pre_other_kjv)
assert len(fk_kjv) == pre_fk_kjv and not fk_al and qc == 'ok'

if a.apply:
    db.commit()
    print('COMMITTED')
else:
    db.rollback()
    print('TRIAL ONLY — rolled back')
