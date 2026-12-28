import sqlite3, csv, collections
db = sqlite3.connect('file:ghbridge-trial.db?mode=ro', uri=True)
gold = list(csv.DictReader(open('gold_alignment.tsv'), delimiter='\t'))
verses = {}
for line in open('gold_verses.tsv'):
    p = line.rstrip('\n').split('\t')
    if len(p) == 4 and p[0].isdigit():
        row = db.execute("SELECT verse_id FROM verses WHERE book_id=? AND chapter=? AND verse=?", (int(p[0]), int(p[1]), int(p[2]))).fetchone()
        verses[row[0]] = p[3]
errors = []
seen = collections.Counter(); links = 0; nulls = 0
by_stratum = collections.defaultdict(lambda: [0,0,0])
lxxpos = {}
for vid, pos in db.execute("SELECT verse_id, position FROM lxx_words"):
    lxxpos.setdefault(vid, set()).add(pos)
mtverse = dict(db.execute("SELECT word_id, verse_id FROM words"))
for r in gold:
    wid = int(r['mt_word_id']); seen[wid] += 1
    if wid not in mtverse:
        errors.append(f'word {wid} not in words table'); continue
    mtvid = mtverse[wid]
    if mtvid not in verses:
        errors.append(f'word {wid} verse {mtvid} not a gold verse'); continue
    s = verses[mtvid]; by_stratum[s][0] += 1
    if r['lxx_position']:
        links += 1; by_stratum[s][1] += 1
        lv = int(r['lxx_verse_id']); pos = int(r['lxx_position'])
        if pos not in lxxpos.get(lv, set()):
            errors.append(f'word {wid}: no lxx word at verse {lv} pos {pos}')
    else:
        nulls += 1; by_stratum[s][2] += 1
        if not r['note']: errors.append(f'word {wid}: null without reason')
dups = [w for w, c in seen.items() if c > 1]
if dups: errors.append(f'duplicate rows: {dups[:10]}')
goldword = set(seen)
for mtvid in verses:
    for (wid,) in db.execute("SELECT word_id FROM words WHERE verse_id=?", (mtvid,)):
        if wid not in goldword: errors.append(f'gold verse {mtvid} word {wid} has NO gold row')
print(f'gold rows={len(gold)} links={links} nulls={nulls} errors={len(errors)}')
for s, (n, l, u) in sorted(by_stratum.items()): print(f'  {s}: words={n} links={l} nulls={u}')
for e in errors[:30]: print('ERR:', e)
