#!/usr/bin/env python3
"""ROWAN04/09 bounded exact integer p=4 plus one B pair-ratio test."""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path

def pair_a(k):
    assert k > 0 and k % 3 != 0
    return (4*k+3, 8*k+9), (6*k+5, 6*k+7), (1, 2)

def pair_b(m):
    assert m > 0 and m % 3 == 1
    return (20*m+15, 16*m+13), (30*m+23, 6*m+5), (1, 3)

def ratio(triple):
    s, t, _ = triple
    return Fraction(t[0]*t[1],s[0]*s[1])

def verify(triples):
    roots=[v for s,_,_ in triples for v in s]
    ends=[v for _,t,_ in triples for v in t]
    exps=[e for _,_,ee in triples for e in ee]
    assert len(roots)==10 and sum(exps)==16
    assert sum(roots)==sum(ends)
    p=q=1
    for x,z,e in zip(roots,ends,exps):
        assert x>1 and z>1 and (x%2)==1 and (z%2)==1 and (x%3)!=0
        assert 3*x+1==(1<<e)*z
        p*=x; q*=z
    assert p==q
    joins=[(i,j,ends[i]) for i in range(10) for j in range(10)
           if i!=j and ends[i]==roots[j]]
    return dict(roots=roots,ends=ends,exponents=exps,product=str(p),
                sum=sum(roots),possible_join_edges=joins,u=10,n=16,D=6487)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-k',type=int,default=90)
    ap.add_argument('--max-m',type=int,default=90)
    ap.add_argument('--max-queries',type=int,default=100000)
    ap.add_argument('--max-witnesses',type=int,default=100)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args()
    if not (1<=args.max_k<=90 and 1<=args.max_m<=90 and
            1<=args.max_queries<=100000 and 1<=args.max_witnesses<=100):
        ap.error('outside preregistered limits')
    args.output_dir.mkdir(parents=True,exist_ok=True)
    A=[(k,pair_a(k)) for k in range(1,args.max_k+1) if k%3]
    B=[(m,pair_b(m)) for m in range(1,args.max_m+1) if m%3==1]
    db=defaultdict(list)
    for i in range(len(A)):
        for j in range(i+1,len(A)):
            db[ratio(A[i][1])*ratio(A[j][1])].append((i,j))
    summary=dict(status='running',max_k=args.max_k,max_m=args.max_m,
                 eligible_a=len(A),eligible_b=len(B),pair_count=sum(map(len,db.values())),
                 checked=0,hits=0)
    def checkpoint():
        (args.output_dir/'summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    checkpoint()
    seen=set()
    with (args.output_dir/'witnesses.jsonl').open('w') as out:
        for m,b in B:
            rb=ratio(b)
            for i in range(len(A)):
                for j in range(i+1,len(A)):
                    if summary['checked']>=args.max_queries or summary['hits']>=args.max_witnesses:
                        summary['status']='partial; cap'
                        checkpoint()
                        return 3
                    summary['checked']+=1
                    target=1/(rb*ratio(A[i][1])*ratio(A[j][1]))
                    for k,l in db.get(target,()):
                        if len({i,j,k,l})<4:
                            continue
                        parameters=tuple(sorted(A[t][0] for t in (i,j,k,l)))
                        key=(parameters,m)
                        if key in seen: continue
                        seen.add(key)
                        selected=[pair_a(v) for v in parameters]+[b]
                        result=verify(selected)
                        result.update(A_parameters=parameters,B_parameter=m)
                        out.write(json.dumps(result,sort_keys=True)+'\n')
                        out.flush()
                        summary['hits']+=1
                    if summary['checked']%1000==0:
                        checkpoint()
                        print('heartbeat',summary['checked'],summary['hits'],flush=True)
    summary['status']='complete'
    checkpoint()
    print(json.dumps(summary,sort_keys=True),flush=True)
    return 0
if __name__=='__main__':
    raise SystemExit(main())
