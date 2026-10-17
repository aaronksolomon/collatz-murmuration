#!/usr/bin/env python3
"""MINK14/05: exact heterogeneous Q27 integer-chain repair family.

Fixed 24 cyclic orders; all physical replay, scalar and join assertions exact.
Run preregistered in CR14 MINK14/05-files/run.md before execution.
"""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import permutations
import json
from math import prod
from pathlib import Path
import platform
import signal
import time

X=(7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,481,361,271,143,215,323,485,221,83,125,17)
E=(1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)
CHAINS=((0,1,26),(23,24,25,2,3,4,5,6),tuple(range(7,16)),(16,17,18),(19,20,21,22))
CANDIDATE_LIMIT=24
TRANSITION_LIMIT=1296
SECOND_LIMIT=20
SIZE_LIMIT=1024*1024

def step(x,e):
    z,r=divmod(3*x+1,1<<e)
    assert x>0 and x%2 and e>0 and not r and z%2 and z>0
    assert x.bit_length()<512 and z.bit_length()<512
    return z

def cyclic_signature(word):
    assert word.count(4)==1
    i=word.index(4)
    return word[i:]+word[:i]

def examine(ids, source, terminal, orig_good):
    x=[source[i] for i in ids]
    z=[terminal[i] for i in ids]
    word=[E[i] for i in ids]
    assert len(ids)==len(E)==27 and len(set(ids))==27
    assert all(step(x[i],word[i])==z[i] for i in range(27))
    assert all(1<=q<=700 for q in x+z)
    assert sum(x)==sum(z) and prod(x)==prod(z)
    good=[j for j in range(27) if z[j]==x[(j+1)%27]]
    bad=[j for j in range(27) if z[j]!=x[(j+1)%27]]
    actual_pairs={(ids[j],ids[(j+1)%27]) for j in good}
    assert orig_good <= actual_pairs
    assert len(good)==22 and len(bad)==5
    new_pairs=sorted(actual_pairs-orig_good)
    assert new_pairs==[(1,26),(25,2)]
    return {'edge_order':list(ids),'word':word,'cyclic_word_normalized':cyclic_signature(word),
            'sources':x,'terminals':z,'true_joins':good,'broken_joins':bad,
            'total_true':len(good),'total_bad':len(bad),
            'original_true_adjacencies_retained':len(orig_good),
            'new_labelled_true_adjacencies':new_pairs,
            'root':x[0],'max_source':max(x),'max_terminal':max(z)}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True,type=Path);args=ap.parse_args()
    start=time.monotonic(); src=Path(__file__).read_bytes()
    stopped=[False]
    signal.signal(signal.SIGINT,lambda *_:stopped.__setitem__(0,True))
    signal.signal(signal.SIGTERM,lambda *_:stopped.__setitem__(0,True))
    Y=[step(x,e) for x,e in zip(X,E)]
    assert len(set(X))==27 and len(X)==len(E)
    assert sum(X)==sum(Y) and prod(X)==prod(Y)
    assert len(set(i for chain in CHAINS for i in chain))==len(E)
    orig_good={(i,(i+1)%len(X)) for i in range(len(X)) if Y[i]==X[(i+1)%len(X)]}
    assert len(orig_good)==20
    outcount=Counter(Y);incount=Counter(X)
    upper=sum(min(outcount[v],incount[v]) for v in set(X)|set(Y))
    assert upper==22
    for chain in CHAINS:
        for a,b in zip(chain,chain[1:]):assert Y[a]==X[b]
    report={'status':'running','source_sha256':sha256(src).hexdigest(),
            'python':platform.python_version(),'X':X,'E':E,'chain_labels':CHAINS,
            'chain_endpoints':[[X[c[0]],Y[c[-1]]] for c in CHAINS],
            'D':str((1<<sum(E))-3**len(E)),'u':len(E),'n':sum(E),
            'old_true':20,'overlap_bound':upper,'implied_min_bad':len(X)-upper,
            'processed':0,'transitions':len(E),'orders':[]}
    def save():
        report['seconds']=round(time.monotonic()-start,6)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        payload=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode('utf8')
        assert len(payload)<=SIZE_LIMIT
        tmp=args.output.with_suffix('.tmp');tmp.write_bytes(payload);tmp.replace(args.output)
    save()
    try:
        for order in permutations(range(1,5)):
            if stopped[0] or time.monotonic()-start>=SECOND_LIMIT:raise TimeoutError('interrupted/time')
            assert report['processed']<CANDIDATE_LIMIT
            chain_order=(0,)+order
            ids=tuple(i for k in chain_order for i in CHAINS[k])
            record=examine(ids,X,Y,orig_good)
            record['chain_order']=chain_order
            report['orders'].append(record)
            report['processed']+=1
            report['transitions']+=len(E)
            assert report['transitions']<=TRANSITION_LIMIT
            save();print('checkpoint',chain_order,'true',record['total_true'],'cases',report['processed'],flush=True)
        signatures={tuple(row['cyclic_word_normalized']) for row in report['orders']}
        report['distinct_cyclic_exponent_words']=len(signatures)
        assert len(report['orders'])==24 and len(signatures)>=2
        report['status']='complete'
    except Exception as exc:
        report['status']='partial'
        report['error']=repr(exc)
        raise
    finally:
        save();print('final',report['status'],'processed',report['processed'],'different_words',report.get('distinct_cyclic_exponent_words'),flush=True)

if __name__=='__main__':main()
