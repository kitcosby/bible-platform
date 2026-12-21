#!/usr/bin/env python3
"""U-14 YLT alignment recall pass, round 4 ('gloss-bridge-r4').
Extends build_ylt_recall_pass2.py verbatim where possible: same widened
evidence (>=2 of 3 families via R2.load_context2), same content class,
same FUNCTION ban, same H3068 guard (no claims), same one-to-one
insert-only rule, never a held position. ONLY change: window cap,
parameterised, tried at 0.30/0.40/0.50 in gate mode.
Gate: anchored -> U-11 -> U-12(r2, cap .20) -> U-13(r3, cap .50) -> round4(cap) over gold;
require combined precision >=0.8009 (U-13 operating point; floor 0.7923)
and H3068 drift 0.
Usage: --gate [--caps 0.60,0.75,1.00] | [--cap X] [--limit N] [--dry-run]
"""
import argparse, os, sqlite3, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ylt_align as B
import build_ylt_recall_pass as R1
import build_ylt_recall_pass2 as R2

LABEL='gloss-bridge-r4'
CAP=0.60
FUNCTION=R2.FUNCTION

def match_verse4(hw, yt_tokens, held_pos, covered_wids, ev2, content, cap=None):
    cap=CAP if cap is None else cap
    n_heb,n_ylt=len(hw),len(yt_tokens)
    if not n_heb or not n_ylt: return []
    cands=[]
    for w in hw:
        wid=w['word_id']
        if wid in covered_wids or wid not in content: continue
        if 'H3068' in w['strongs']: continue
        ev=ev2.get(wid)
        if not ev: continue
        rel_h=(w['word_pos']-1)/max(1,n_heb)
        for pos in range(1,n_ylt+1):
            if pos in held_pos: continue
            tok=yt_tokens[pos-1]
            if B.norm_word(tok) in FUNCTION: continue
            if B.stem(tok) not in ev: continue
            d=abs(rel_h-(pos-1)/max(1,n_ylt))
            if d<=cap: cands.append((d,wid,pos))
    cands.sort()
    used_w,used_p,rows=set(),set(),[]
    tok_of={i+1:t for i,t in enumerate(yt_tokens)}
    for _d,wid,pos in cands:
        if wid in used_w or pos in used_p: continue
        used_w.add(wid); used_p.add(pos)
        rows.append((wid,tok_of[pos],pos,LABEL))
    return rows

def derive_new_rows(con, limit_words=None, cap=None):
    cap=CAP if cap is None else cap
    con.row_factory=sqlite3.Row
    cur=con.cursor()
    ev2,content,_meta=R2.load_context2(con)
    ylt,kjv,heb=B.load_data(cur)
    held=defaultdict(set); covered=set(); key_of_wid={}
    for r in cur.execute('SELECT w.word_id, v.book_id, v.chapter, v.verse FROM main.words w JOIN verses v ON v.verse_id=w.verse_id'):
        key_of_wid[r[0]]=(r[1],r[2],r[3])
    for wid,pos in cur.execute('SELECT word_id, ylt_word_pos FROM ylt_renderings'):
        covered.add(wid); held[key_of_wid[wid]].add(pos)
    rows=[]; stats={'verses':0,'words_repaired':0}; targets_seen=0
    for key in sorted(set(ylt)&set(heb)):
        hw=heb[key]
        if not any(w['word_id'] not in covered for w in hw): continue
        stats['verses']+=1
        vr=match_verse4(hw,B.tokenize(ylt[key]),held[key],covered,ev2,content,cap=cap)
        if limit_words is not None:
            keep=[]
            for r in vr:
                if targets_seen>=limit_words: break
                keep.append(r); targets_seen+=1
            vr=keep
        rows.extend(vr); stats['words_repaired']+=len({r[0] for r in vr})
        if limit_words is not None and targets_seen>=limit_words: break
    return rows,stats

def run_gate(db_path,gold_path,caps):
    con=sqlite3.connect(f'file:{db_path}?mode=ro',uri=True); con.row_factory=sqlite3.Row; cur=con.cursor()
    gstems,kstems=R1.load_context(con)
    ev2,content,_meta=R2.load_context2(con)
    ylt,kjv,heb=B.load_data(cur)
    gold,verses,h3068=B.load_gold(gold_path)
    G={(w,p) for w,ps in gold.items() for p in ps}
    base_pred,r1_pred,r2_pred,r3_pred=set(),set(),set(),set()
    per_verse={}
    for v in verses:
        anchored=B.align_verse(v,ylt[v],kjv[v],heb[v],'anchored')
        held={yp for _w,_y,yp,_l in anchored}; covered={wid for wid,_y,_p,_l in anchored}
        for wid,_y,yp,_l in anchored: base_pred.add((wid,yp))
        r1=R1.match_verse(heb[v],B.tokenize(ylt[v]),held,covered,gstems,kstems,None)
        for wid,_y,yp,_l in r1: r1_pred.add((wid,yp))
        held2=held|{yp for _w,_y,yp,_l in r1}; covered2=covered|{wid for wid,_y,_p,_l in r1}
        r2=R2.match_verse2(heb[v],B.tokenize(ylt[v]),held2,covered2,ev2,content)
        for wid,_y,yp,_l in r2: r2_pred.add((wid,yp))
        held3=held2|{yp for _w,_y,yp,_l in r2}; covered3=covered2|{wid for wid,_y,_p,_l in r2}
        # U-13 stage: same matcher at cap 0.50 (identical logic, r3 label irrelevant for gate pairs)
        r3=match_verse4(heb[v],B.tokenize(ylt[v]),held3,covered3,ev2,content,cap=0.50)
        for wid,_y,yp,_l in r3: r3_pred.add((wid,yp))
        per_verse[v]=(held3|{yp for _w,_y,yp,_l in r3}, covered3|{wid for wid,_y,_p,_l in r3})
    con.close()
    def prec(p): return len(p&G)/len(p) if p else 0.0
    base_combined=base_pred|r1_pred|r2_pred|r3_pred
    print(f'gate: anchored pred={len(base_pred)} tp={len(base_pred&G)} precision={prec(base_pred):.4f}')
    print(f'gate: r1 pred={len(r1_pred)} tp={len(r1_pred&G)} precision={prec(r1_pred):.4f}')
    print(f'gate: r2 pred={len(r2_pred)} tp={len(r2_pred&G)} precision={prec(r2_pred):.4f}')
    print(f'gate: r3 pred={len(r3_pred)} tp={len(r3_pred&G)} precision={prec(r3_pred):.4f}')
    print(f'gate: anchored+r1+r2+r3 combined pred={len(base_combined)} tp={len(base_combined&G)} precision={prec(base_combined):.4f}')
    results={}
    for cap in caps:
        r4=set()
        for v in verses:
            held,covered=per_verse[v]
            for wid,_y,yp,_l in match_verse4(heb[v],B.tokenize(ylt[v]),held,covered,ev2,content,cap=cap):
                r4.add((wid,yp))
        combined=base_combined|r4
        drift=sum(1 for (wid,p) in (r1_pred|r2_pred|r3_pred|r4) if wid in h3068 and p not in gold.get(wid,set()))
        ok=prec(combined)>=0.8009 and drift==0
        results[cap]=(r4,prec(combined),drift,ok)
        print(f'gate cap={cap:.2f}: r4 pred={len(r4)} tp={len(r4&G)} standalone={prec(r4):.4f} combined pred={len(combined)} tp={len(combined&G)} precision={prec(combined):.4f} (require >=0.8009; floor 0.7923) H3068 drift={drift} -> {"PASS" if ok else "FAIL"}')
    passing=[c for c in caps if results[c][3]]
    chosen=max(passing) if passing else None
    print('gate chosen widest passing cap:', chosen)
    return chosen

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--db',required=True)
    ap.add_argument('--gold',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'eval','ylt_gold.tsv'))
    ap.add_argument('--gate',action='store_true'); ap.add_argument('--caps',default='0.60,0.75,1.00')
    ap.add_argument('--cap',type=float,default=CAP); ap.add_argument('--limit',type=int,default=None); ap.add_argument('--dry-run',action='store_true')
    a=ap.parse_args()
    if a.gate:
        caps=[float(x) for x in a.caps.split(',')]
        chosen=run_gate(a.db,a.gold,caps)
        sys.exit(0 if chosen is not None else 3)
    con=sqlite3.connect(a.db)
    rows,stats=derive_new_rows(con,limit_words=a.limit,cap=a.cap)
    print(f"verses with uncovered words processed: {stats['verses']}")
    print(f"new gloss-bridge-r4 rows (cap={a.cap}): {len(rows)}; words repaired: {len({r[0] for r in rows})}")
    if a.dry_run:
        print('dry-run: wrote nothing; sample:')
        for r in rows[:20]: print(' ',r)
    else:
        con.cursor().executemany('INSERT INTO ylt_renderings (word_id, ylt_word, ylt_word_pos, label) VALUES (?,?,?,?)',rows); con.commit(); print(f'inserted {len(rows)} rows')
    con.close()
if __name__=='__main__': main()
