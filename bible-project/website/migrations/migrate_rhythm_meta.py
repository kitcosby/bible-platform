#!/usr/bin/env python3
"""Item 1 migration: canonical-ref identity for verse_feed_items.

Design: ~/workspace/design-docs/bible-rhythm-bibliomancy/
DESIGN_2026-12-21.md §1. Adds book_id/chapter/verse (canonical-ref
identity), draw_kind, because_* and theme_text to verse_feed_items,
drops the NOT NULL on verse_id (Meqabyan rows have no PG verses id),
and backfills the canonical ref of every existing row from the
corpus `verses` table via its verse_id — the mapping the design
verified exists and is exact. The audit then re-checks every row's
backfilled ref against `verses` AND cross-checks it against
meta_verse_embeddings' per-language verse_id bridges
(hebrew_verse_id / greek_verse_id / ylt_verse_id), a second,
independent path to the same ref.

draw_kind and because_* are NOT backfilled: pre-migration rows never
recorded their kind, and an explanation must be the one computed at
draw time — both stay NULL on old rows, honestly unknown.

Idempotent: a second run adds no columns and backfills 0 rows.
--dry-run reports counts and runs the audit without writing.

Connections follow the app's env contract (DEPLOYMENT.md):
  app DB:    BIBLE_APP_DATABASE_URL, else PG_HOST/PG_USER/APP_DB
  corpus DB: BIBLE_DATABASE_URL,     else PG_HOST/PG_USER/BIBLE_DB
"""
import argparse
import os
import sys

import psycopg2
import psycopg2.extras

COLUMNS = (
    ('book_id', 'INT'),
    ('chapter', 'INT'),
    ('verse', 'INT'),
    ('draw_kind', 'TEXT'),
    ('because_book_id', 'INT'),
    ('because_chapter', 'INT'),
    ('because_verse', 'INT'),
    ('theme_text', 'TEXT'),
)


def connect(url_env, dbname_env, default_db):
    url = os.environ.get(url_env)
    if url:
        return psycopg2.connect(
            url, connect_timeout=10,
            application_name='rhythm-meta-migration')
    return psycopg2.connect(
        dbname=os.environ.get(dbname_env, default_db),
        host=os.environ.get('PG_HOST', '/tmp'),
        user=os.environ.get('PG_USER', 'postgres'),
        connect_timeout=10, application_name='rhythm-meta-migration')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true',
                    help='report counts and audit only; write nothing')
    args = ap.parse_args()

    app = connect('BIBLE_APP_DATABASE_URL', 'APP_DB', 'bible_app')
    app.autocommit = False
    ac = app.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    corpus = connect('BIBLE_DATABASE_URL', 'BIBLE_DB', 'bible')
    cc = corpus.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    ac.execute("SELECT to_regclass('verse_feed_items') AS t")
    if not ac.fetchone()['t']:
        print('verse_feed_items does not exist in this app DB yet '
              '(it is created lazily on first /rhythm visit); '
              'nothing to migrate.')
        return 0

    ac.execute('SELECT COUNT(*) AS n FROM verse_feed_items')
    total_before = ac.fetchone()['n']
    ac.execute('SELECT COUNT(*) AS n FROM verse_feed_items'
               ' WHERE feedback IS NOT NULL')
    feedback_before = ac.fetchone()['n']
    print(f'before: {total_before} feed rows, '
          f'{feedback_before} with feedback')

    if not args.dry_run:
        for col, typ in COLUMNS:
            ac.execute(f'ALTER TABLE verse_feed_items'
                       f' ADD COLUMN IF NOT EXISTS {col} {typ}')
        ac.execute('ALTER TABLE verse_feed_items'
                   ' ALTER COLUMN verse_id DROP NOT NULL')
        app.commit()
        print('columns ensured; verse_id nullable')

    # The mapping: PG verses (books 1-66) is the only space existing
    # feed verse_ids can live in — the v1 draw could produce no other.
    cc.execute('SELECT verse_id, book_id, chapter, verse FROM verses')
    ref_by_id = {r['verse_id']: (r['book_id'], r['chapter'], r['verse'])
                 for r in cc.fetchall()}

    ac.execute("SELECT column_name FROM information_schema.columns"
               " WHERE table_name='verse_feed_items'")
    have_cols = {r['column_name'] for r in ac.fetchall()}
    ref_cols = ("book_id, chapter, verse"
                if 'book_id' in have_cols
                else "NULL AS book_id, NULL AS chapter, NULL AS verse")
    ac.execute(f'SELECT feed_id, verse_id, {ref_cols}'
               ' FROM verse_feed_items ORDER BY feed_id')
    rows = ac.fetchall()
    to_fill = [r for r in rows
               if r['book_id'] is None and r['verse_id'] is not None]
    unmapped = [r for r in to_fill if r['verse_id'] not in ref_by_id]
    fillable = [r for r in to_fill if r['verse_id'] in ref_by_id]
    print(f'backfill: {len(fillable)} rows to fill, '
          f'{len(unmapped)} with a verse_id absent from verses')
    for r in unmapped:
        print(f"  UNMAPPED feed_id={r['feed_id']} "
              f"verse_id={r['verse_id']}")

    if not args.dry_run and fillable:
        ac.executemany(
            'UPDATE verse_feed_items SET book_id=%s, chapter=%s,'
            ' verse=%s WHERE feed_id=%s',
            [(*ref_by_id[r['verse_id']], r['feed_id'])
             for r in fillable])
        app.commit()
        print(f'backfilled {len(fillable)} rows')

    # Audit 1: every row with a verse_id must now carry exactly the
    # ref `verses` gives for it. (In --dry-run on a pre-migration DB
    # the backfill has not happened, so audit 1 is reported against
    # the refs the backfill WOULD write.)
    expected = {}
    for r in rows:
        if r['verse_id'] is not None and r['verse_id'] in ref_by_id:
            expected[r['feed_id']] = ref_by_id[r['verse_id']]
    if args.dry_run:
        audit_rows = [
            {'feed_id': r['feed_id'], 'verse_id': r['verse_id'],
             'book_id': (expected.get(r['feed_id']) or
                         (r['book_id'], r['chapter'], r['verse']))[0],
             'chapter': (expected.get(r['feed_id']) or
                         (r['book_id'], r['chapter'], r['verse']))[1],
             'verse': (expected.get(r['feed_id']) or
                       (r['book_id'], r['chapter'], r['verse']))[2]}
            for r in rows if r['verse_id'] is not None]
    else:
        ac.execute('SELECT feed_id, verse_id, book_id, chapter, verse'
                   ' FROM verse_feed_items WHERE verse_id IS NOT NULL'
                   ' ORDER BY feed_id')
        audit_rows = ac.fetchall()
    bad = 0
    checked = 0
    for r in audit_rows:
        checked += 1
        want = ref_by_id.get(r['verse_id'])
        got = (r['book_id'], r['chapter'], r['verse'])
        if want is None or got != want:
            bad += 1
            print(f"  AUDIT MISMATCH feed_id={r['feed_id']} "
                  f"verse_id={r['verse_id']} row ref={got} "
                  f"verses ref={want}")
    print(f'audit 1 (verses mapping): {checked} rows checked, '
          f'{bad} mismatches')

    # Audit 2: cross-check against the meta store's per-language
    # verse_id bridges — an independent path to the same ref.
    cc.execute('SELECT book_id, chapter, verse, hebrew_verse_id,'
               ' greek_verse_id, ylt_verse_id'
               ' FROM meta_verse_embeddings')
    bridge = {}
    for m in cc.fetchall():
        ref = (m['book_id'], m['chapter'], m['verse'])
        for key in ('hebrew_verse_id', 'greek_verse_id',
                    'ylt_verse_id'):
            if m[key] is not None:
                bridge.setdefault(m[key], ref)
    bridged = {vid: ref for vid, ref in bridge.items()
               if vid in ref_by_id}
    bridge_bad = sum(1 for vid, ref in bridged.items()
                     if ref_by_id[vid] != ref)
    print(f'audit 2 (meta bridges): {len(bridged)} verse_ids '
          f'cross-checked, {bridge_bad} disagreements with verses')

    ac.execute('SELECT COUNT(*) AS n FROM verse_feed_items')
    total_after = ac.fetchone()['n']
    if 'book_id' in have_cols or not args.dry_run:
        ac.execute('SELECT COUNT(*) AS n FROM verse_feed_items'
                   ' WHERE book_id IS NOT NULL')
        with_ref = ac.fetchone()['n']
    else:
        with_ref = len(expected)
    print(f'after: {total_after} feed rows, {with_ref} carrying a'
          ' canonical ref'
          + (' (projected, dry-run)' if args.dry_run else ''))
    ok = (bad == 0 and bridge_bad == 0 and not unmapped
          and total_after == total_before)
    print('RESULT:', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
