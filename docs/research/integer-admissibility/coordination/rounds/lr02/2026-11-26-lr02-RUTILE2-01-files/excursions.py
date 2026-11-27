"""Bounded native sliding-window deep excursion contrasts."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
from arrival import states, evaluate_request


def frac(v: dict) -> F:
    return F(int(v['numerator']), int(v['denominator']))


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    out=parser.parse_args().out
    origins=[(9780657630,485,306,96),(75128138247,485,306,96),
             (41,62,39,16),(108,62,39,16),(871,62,39,96),(6171,62,39,96)]
    chosen={}; summaries=[]
    for seed,n,u,h in origins:
        ss=states(seed,n+h); w=[x%2 for x in ss[:-1]]
        counts=[sum(w[i:i+n]) for i in range(h+1)]
        hits=[i for i,c in enumerate(counts) if c==u]
        ctr=Counter(windows=h+1,row_hits=len(hits)); incomplete=None
        if hits and hits[-1]<h:
            lo=hits[-1]; incomplete={'start':lo,'last_offset':h,'counts':counts[lo:]}
        for i,j in zip(hits,hits[1:]):
            if j==i+1:
                ctr['plateau']+=1; continue
            trace=counts[i:j+1]
            direction=1 if trace[1]>u else -1
            if not all(direction*(c-u)>0 for c in trace[1:-1]):
                raise ArithmeticError('Noncontiguous excursion')
            depth=max(abs(c-u) for c in trace)
            ctr[f'direction_{direction}_depth_{depth}']+=1
            if depth<2: continue
            windows=[ss[t:t+n+1] for t in (i,j)]
            if not all(min(v)>2 and len(set(v[:-1]))==n and v[0]<=2**n for v in windows):
                ctr['deep_ineligible']+=1; continue
            ctr['deep_eligible']+=1
            key=(n,u,direction)
            if key not in chosen:
                chosen[key]={'seed':seed,'n':n,'u':u,'i':i,'j':j,'depth':depth,'direction':direction,
                             'trace':trace,'paired_prefixes':[''.join(map(str,w[i:j])),''.join(map(str,w[i+n:j+n]))],
                             'states_x':ss[i:j+1],'states_y':ss[i+n:j+n+1]}
        summaries.append({'seed':seed,'n':n,'u':u,**ctr,'incomplete':incomplete})
    requests=[]; results=[]
    for key,choice in chosen.items():
        n,u,direction=key; records=[]
        for phase,t in [('before',choice['i']),('after',choice['j'])]:
            req={'seed':str(choice['seed']),'offset':t,'length':n,'expected_row':[n,u],
                 'provenance':{'generator':'RUTILE2 native sliding deep excursion','phase':phase,
                               'reason':'MICA2 depth>=2 direction challenge',
                               'prior_coverage':'SRRA R7-R8 unit-depth only',
                               'contrast':f"seed={choice['seed']},i={choice['i']},j={choice['j']},direction={direction},depth={choice['depth']}"}}
            rec=evaluate_request(req)
            if rec['observed_or_lifted'] is not None: raise ArithmeticError('Not least-address')
            requests.append(req); records.append(rec); results.append(rec)
        a,b=[v['least'] for v in records]
        ra,rb=frac(a['root_share']),frac(b['root_share']); da,db=frac(a['root_relative_error']),frac(b['root_relative_error'])
        choice.update({'starts':[a['start'],b['start']],'ends':[a['end'],b['end']],
                       'misses':[a['signed_miss'],b['signed_miss']],'word_ids':[a['word_id'],b['word_id']],
                       'shares_exact':[str(ra),str(rb)],'errors_exact':[str(da),str(db)],
                       'shares':[float(ra),float(rb)],'errors':[float(da),float(db)],
                       'alignment_improved':db<da,'crossed_root':(ra-1)*(rb-1)<0})
    if len(requests)>8: raise ArithmeticError('Output cap exceeded')
    with (out/'requests-excursions.jsonl').open('x') as f:
        for req in requests: f.write(json.dumps(req,sort_keys=True)+'\n')
    with (out/'witnesses-02.jsonl').open('x') as f:
        for rec in results: f.write(json.dumps(rec,sort_keys=True)+'\n')
    data={'summaries':summaries,'chosen':list(chosen.values())}
    with (out/'excursions.json').open('x') as f:
        json.dump(data,f,indent=2,sort_keys=True); f.write('\n')
    print(json.dumps(data,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
