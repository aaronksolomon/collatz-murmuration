#!/usr/bin/env python3
"""ROWAN04 CPR1/24: exact joined-component rewiring of Q27 known scalar witness."""
import argparse
from collections import Counter
from itertools import permutations
import json
from pathlib import Path

X=(7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,
   481,361,271,143,215,323,485,221,83,125,17)
E=(1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)
U,N=len(X),sum(E)
D=(1<<N)-3**U
RHO=sum(3**(U-1-t)*(1<<(N*t//U)) for t in range(U))

def original():
    assert U==27 and N==43 and D>0
    z=[]
    for x,e in zip(X,E):
        y,rem=divmod(3*x+1,1<<e)
        assert x>1 and x%2 and x%3 and rem==0 and y>1 and y%2
        z.append(y)
    assert sum(X)==sum(z)
    a=b=1
    for x,y in zip(X,z): a*=x; b*=y
    assert a==b
    true={(i,(i+1)%U) for i in range(U) if z[i]==X[(i+1)%U]}
    broken=[i for i in range(U) if z[i]!=X[(i+1)%U]]
    assert broken==[1,6,15,18,22,25,26] and len(true)==20
    components=[]
    for start in sorted((i+1)%U for i in broken):
        chain=[start]
        while chain[-1] not in broken:
            chain.append((chain[-1]+1)%U)
        components.append(tuple(chain))
    assert set(j for chain in components for j in chain)==set(range(U))
    assert len(components)==7
    root=next(chain for chain in components if 0 in chain)
    assert root[0]==0
    others=tuple(chain for chain in components if chain!=root)
    return z,true,root,others,components

def evaluate(indices,z,old_true):
    word=[E[i] for i in indices]
    starts=[X[i] for i in indices]
    p=0
    first=None
    max_height=0
    for t,(e,x) in enumerate(zip(word,starts)):
        h=(N*t)//U-p
        max_height=max(max_height,h)
        if first is None and h<0:
            first=('negative_height',t,h,x)
        if h>=0:
            num=RHO if t==0 else RHO*(1<<(h+1))
            cap=(num-1)//D
            if first is None and x>cap:
                first=('strict_source_cap',t,h,x,cap)
        p+=e
    assert p==N
    good=set()
    for j,i in enumerate(indices):
        to=indices[(j+1)%U]
        if z[i]==X[to]: good.add((i,to))
    gained=sorted(good-old_true)
    lost=sorted(old_true-good)
    return {'first_failure':first,'new_true_joins':len(good),
            'gained_labelled_edges':gained,'lost_labelled_edges':lost,
            'legal':first is None,'max_height':max_height}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--output-dir',required=True,type=Path)
    p.add_argument('--max-permutations',default=720,type=int)
    a=p.parse_args()
    if not 1<=a.max_permutations<=720: p.error('not within declared cap')
    a.output_dir.mkdir(parents=True,exist_ok=True)
    z,true,root,others,components=original()
    old=evaluate(tuple(range(U)),z,true)
    assert old['legal'] and old['new_true_joins']==20 and not old['gained_labelled_edges']
    rec=dict(status='running',row={'u':U,'n':N,'D':str(D),'rho':str(RHO)},
             original_true_joins=20,broken_original=7,
             source_components=[list(c) for c in components],tested=0,
             legal=0,invalid_height=0,invalid_cap=0,
             join_gain_before_caps=0,lawful_monotone_gain=0,
             max_legal_joins=0,sample_accepted=[],best_legal=None)
    target=a.output_dir/'summary.json'
    def save():
        target.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n')
    save()
    accepted=[]
    for perm in permutations(others):
        if rec['tested']>=a.max_permutations:
            rec['status']='partial; permutation limit'
            save()
            break
        indices=tuple(i for chain in (root,)+perm for i in chain)
        ev=evaluate(indices,z,true)
        rec['tested']+=1
        if ev['gained_labelled_edges'] and not ev['lost_labelled_edges']:
            rec['join_gain_before_caps']+=1
        if ev['legal']:
            rec['legal']+=1
            if ev['new_true_joins']>rec['max_legal_joins']:
                rec['max_legal_joins']=ev['new_true_joins']
                rec['best_legal']={'source_labels':list(indices),'e_word':[E[i] for i in indices],**ev}
            if ev['gained_labelled_edges'] and not ev['lost_labelled_edges']:
                rec['lawful_monotone_gain']+=1
                accepted.append({'source_labels':list(indices),
                                 'sources':[X[i] for i in indices],
                                 'exponents':[E[i] for i in indices],**ev})
        else:
            rec['invalid_height' if ev['first_failure'][0]=='negative_height' else 'invalid_cap']+=1
        if rec['tested']%100==0:
            save()
            print('heartbeat',rec['tested'],rec['lawful_monotone_gain'],flush=True)
    else: rec['status']='complete'
    accepted.sort(key=lambda r:(-r['new_true_joins'],r['source_labels']))
    rec['sample_accepted']=accepted[:30]
    save()
    print(json.dumps({k:rec[k] for k in ('status','tested','legal','join_gain_before_caps',
        'lawful_monotone_gain','max_legal_joins','invalid_height','invalid_cap')},
        sort_keys=True),flush=True)
    return 0 if rec['status']=='complete' else 3

if __name__=='__main__': raise SystemExit(main())
