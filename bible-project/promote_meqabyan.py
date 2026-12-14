#!/usr/bin/env python3
"""Promote a Beta masaheft TEI book (Meqabyan I-III) to a corpus book
(Tier 3, grid layer).

Grid layer only: inserts the `books` row and the `verses` grid rows.
There is NO lxx_crosswalk step -- Meqabyan has no LXX counterpart, so
there is nothing to crosswalk to. English rendering ingest and word
alignment are separate later steps. Existing books' data is never
touched. Refuses to run if the book_id is taken or the book already
has grid rows.

Source structure (measured 2026-12-14 on the TEI files in
sources/meqabyan/tei/): the edition div carries one
<div type="textpart" subtype="chapter" n="k"> per chapter, chapters
numbered consecutively from 1; each chapter's <ab> holds one <l> per
verse, in document order. The grid verse number is the <l>'s ordinal
position within its chapter: the <l> elements are the edition's own
verse units, but their @n labels carry 19 stray labels in 15 of the
67 chapters (duplicated small numbers / transpositions, after each of
which the label sequence resumes offset by the count of strays), so
the labels cannot serve as grid coordinates -- position can and does.
No verse boundaries are created, merged, or split by this script.

Usage: promote_meqabyan.py --db DB --tei TEI --book-id 93 \
         --name-en "Meqabyan I" --name-he መቃብያን [--apply]
Without --apply it runs against the given DB inside a transaction and
rolls back (trial mode); pass a copy for trials.
"""
import argparse, sqlite3, sys
import xml.etree.ElementTree as ET

NS = {'t': 'http://www.tei-c.org/ns/1.0'}

ap = argparse.ArgumentParser()
ap.add_argument('--db', required=True)
ap.add_argument('--tei', required=True)
ap.add_argument('--book-id', type=int, required=True)
ap.add_argument('--name-en', required=True)
ap.add_argument('--name-he', required=True)
ap.add_argument('--apply', action='store_true')
a = ap.parse_args()

# --- parse the TEI source -------------------------------------------------
root = ET.parse(a.tei).getroot()
ed = root.find(".//t:div[@type='edition']", NS)
if ed is None:
    sys.exit('ABORT: no edition div in TEI')
chs = ed.findall("t:div[@subtype='chapter']", NS)
ch_ns = [c.get('n') for c in chs]
if ch_ns != [str(i) for i in range(1, len(chs) + 1)]:
    sys.exit(f'ABORT: chapter numbering not consecutive from 1: {ch_ns}')
rows = []  # (chapter, verse) in TEI document order; verse = <l> position
for c in chs:
    ls = c.findall('.//t:l', NS)
    if not ls:
        sys.exit(f"ABORT: chapter {c.get('n')} has no <l> verses")
    for i, l in enumerate(ls):
        if not ''.join(l.itertext()).strip():
            sys.exit(f"ABORT: empty <l> at chapter {c.get('n')} position {i + 1}")
        rows.append((int(c.get('n')), i + 1))

# --- gate + insert ---------------------------------------------------------
db = sqlite3.connect(a.db)
db.execute('PRAGMA foreign_keys=ON')
cur = db.cursor()

if cur.execute('SELECT 1 FROM books WHERE book_id=?', (a.book_id,)).fetchone():
    sys.exit(f'ABORT: book_id {a.book_id} already exists')
if cur.execute('SELECT 1 FROM verses WHERE book_id=? LIMIT 1', (a.book_id,)).fetchone():
    sys.exit(f'ABORT: book_id {a.book_id} already has grid rows')

pre_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
pre_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
next_vid = cur.execute('SELECT max(verse_id) FROM verses').fetchone()[0] + 1
# FK baseline: the shipped DB carries 176,042 pre-existing violations, all
# kjv_words.strongs -> strongs (measured on the pristine DB 2026-12-06).
# The gate is "no NEW violations", not zero.
pre_fk = len(cur.execute('PRAGMA foreign_key_check').fetchall())

cur.execute('INSERT INTO books(book_id, name_en, name_he) VALUES (?,?,?)',
            (a.book_id, a.name_en, a.name_he))
for i, (ch, v) in enumerate(rows):
    cur.execute('INSERT INTO verses(verse_id, book_id, chapter, verse) VALUES (?,?,?,?)',
                (next_vid + i, a.book_id, ch, v))

post_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
post_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
grid_n = cur.execute('SELECT count(*) FROM verses WHERE book_id=?', (a.book_id,)).fetchone()[0]
old_n = cur.execute('SELECT count(*) FROM verses WHERE book_id<>?', (a.book_id,)).fetchone()[0]
fk = cur.execute('PRAGMA foreign_key_check').fetchall()
qc = cur.execute('PRAGMA quick_check').fetchone()[0]
print(f'{a.name_en} -> book {a.book_id}: books {pre_books}->{post_books}, '
      f'verses {pre_verses}->{post_verses}, grid rows {grid_n} '
      f'({len(chs)} chapters), pre-existing grid rows {old_n}, '
      f'fk_violations {pre_fk}->{len(fk)}, quick_check {qc}')
assert grid_n == len(rows) and old_n == pre_verses and len(fk) == pre_fk and qc == 'ok'

if a.apply:
    db.commit()
    print('COMMITTED')
else:
    db.rollback()
    print('TRIAL ONLY — rolled back')
