#!/usr/bin/env python3
"""Promote an LXX witness book to a full corpus book (Tier 1, grid layer).

Grid layer only: inserts the `books` row, the `verses` grid rows (in
lxx_verses chapter/verse order), and `lxx_crosswalk` links with
relation='lxx_only', basis='tier1-promotion-2026-12-06'. English
rendering ingest and word alignment are separate later steps.
Existing books' data is never touched. Refuses to run if the book_id
is taken or the osis is already linked into the grid.

Usage: promote_tier1_book.py --db DB --osis TobBA --book-id 67 \
         --name-en Tobit --name-grk Τωβίτ [--apply]
Without --apply it runs against the given DB inside a transaction and
rolls back (trial mode); pass a copy for trials.
"""
import argparse, sqlite3, sys

ap = argparse.ArgumentParser()
ap.add_argument('--db', required=True)
ap.add_argument('--osis', required=True)
ap.add_argument('--book-id', type=int, required=True)
ap.add_argument('--name-en', required=True)
ap.add_argument('--name-grk', required=True)
ap.add_argument('--apply', action='store_true')
a = ap.parse_args()

db = sqlite3.connect(a.db)
db.execute('PRAGMA foreign_keys=ON')
cur = db.cursor()

if cur.execute('SELECT 1 FROM books WHERE book_id=?', (a.book_id,)).fetchone():
    sys.exit(f'ABORT: book_id {a.book_id} already exists')
if cur.execute("SELECT 1 FROM lxx_crosswalk WHERE osis=? AND relation='lxx_only' AND basis LIKE 'tier1-promotion%'", (a.osis,)).fetchone():
    sys.exit(f'ABORT: {a.osis} already promoted')
rows = cur.execute('SELECT verse_id, chapter, verse FROM lxx_verses WHERE osis=? ORDER BY chapter, verse', (a.osis,)).fetchall()
if not rows:
    sys.exit(f'ABORT: no lxx_verses for {a.osis}')

pre_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
pre_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
next_vid = cur.execute('SELECT max(verse_id) FROM verses').fetchone()[0] + 1
# FK baseline: the shipped DB carries 176,042 pre-existing violations, all
# kjv_words.strongs -> strongs (measured on the pristine DB 2026-12-06).
# The gate is "no NEW violations", not zero.
pre_fk = len(cur.execute('PRAGMA foreign_key_check').fetchall())

cur.execute('INSERT INTO books(book_id, name_en, name_he) VALUES (?,?,?)',
            (a.book_id, a.name_en, a.name_grk))
for i, (lxx_vid, ch, v) in enumerate(rows):
    gid = next_vid + i
    cur.execute('INSERT INTO verses(verse_id, book_id, chapter, verse) VALUES (?,?,?,?)',
                (gid, a.book_id, ch, v))
    cur.execute("INSERT INTO lxx_crosswalk(mt_verse_id, lxx_verse_id, osis, relation, basis) VALUES (?,?,?,'lxx_only','tier1-promotion-2026-12-06')",
                (gid, lxx_vid, a.osis))

post_books = cur.execute('SELECT count(*) FROM books').fetchone()[0]
post_verses = cur.execute('SELECT count(*) FROM verses').fetchone()[0]
grid_n = cur.execute('SELECT count(*) FROM verses WHERE book_id=?', (a.book_id,)).fetchone()[0]
x_n = cur.execute("SELECT count(*) FROM lxx_crosswalk WHERE osis=? AND basis='tier1-promotion-2026-12-06'", (a.osis,)).fetchone()[0]
old_n = cur.execute('SELECT count(*) FROM verses WHERE book_id<=66').fetchone()[0]
fk = cur.execute('PRAGMA foreign_key_check').fetchall()
qc = cur.execute('PRAGMA quick_check').fetchone()[0]
print(f'{a.osis} -> book {a.book_id} ({a.name_en}): books {pre_books}->{post_books}, '
      f'verses {pre_verses}->{post_verses}, grid rows {grid_n}, crosswalk links {x_n}, '
      f'pre-existing grid rows {old_n}, fk_violations {pre_fk}->{len(fk)}, quick_check {qc}')
assert grid_n == len(rows) == x_n and old_n == 31311 and len(fk) == pre_fk and qc == 'ok'

if a.apply:
    db.commit()
    print('COMMITTED')
else:
    db.rollback()
    print('TRIAL ONLY — rolled back')
