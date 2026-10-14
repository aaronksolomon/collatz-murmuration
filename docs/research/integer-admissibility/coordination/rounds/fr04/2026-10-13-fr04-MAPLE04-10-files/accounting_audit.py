"""Exact saved-path accounting audit; no seed generation or path extension.

SciPy only proposes finite dual supports. SymPy/Fraction must certify each
reported barrier exactly. This is an author check, not independent review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from typing import Any

U = 137528045312
Z = 80448749305
FLOOR = 1 << 71
EPSILON = F(7781, 5440000)


def frac(value: F) -> str:
    return str(value.numerator) + '/' + str(value.denominator)


def odd_step(x: int) -> tuple[int, int]:
    if x <= 0 or x % 2 == 0:
        raise ValueError('odd_step requires a positive odd integer')
    y = 3*x+1
    e = (y & -y).bit_length()-1
    return e, y >> e


def identity(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}


def replay(rec: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    es = rec['exponents']
    if len(es) != rec['failure_phase'] or len(es) > 124:
        raise ValueError('saved transcript length does not match the declared boundary')
    root = int(rec['root'])
    assert FLOOR+3 <= root < 1 << 75
    xs, bs = [root], [0]
    for i, expected in enumerate(es):
        e, y = odd_step(xs[-1])
        assert e == expected, (rec['seed_id'], i, expected, e)
        xs.append(y)
        bs.append(bs[-1]+e)
    hs = [i+(i*Z)//U-b for i,b in enumerate(bs)]
    bad = [i for i in range(1,len(xs)) if hs[i]<0 or xs[i]<FLOOR]
    assert bad and bad[0] == rec['failure_phase']
    assert str(xs[bad[0]]) == rec['failure_state']
    assert all(x % 2 == 1 and x > 0 for x in xs)
    failure = bad[0]
    ws = [F(1 << b, 3**i) for i,b in enumerate(bs)]
    cumulative = F(0)
    for t in range(len(xs)):
        assert xs[t]*ws[t] == root+cumulative/3
        if t<failure:
            assert hs[t]>=0 and xs[t]>=FLOOR
            assert root*(1 << hs[t]) <= xs[t] < root*(1 << (hs[t]+1))
        cumulative += ws[t]
    head = next(t for t,b in enumerate(bs) if b>=34)
    packets=[]
    for a in range(1, failure):
        if es[a]!=1 or es[a-1]<2:
            continue
        t=a
        while t<failure and es[t]==1:
            t+=1
        r=t-a
        v=t
        while v<failure and es[v]>=2:
            v+=1
        if v>=failure:
            continue  # The next reset marker must actually be observed.
        ell=v-t
        q=sum(e-2 for e in es[t:v])
        cone=2*ell+5*q<=3*r+29
        eligible=(a>=54 and 0<=hs[a]<=9 and 1<=r<=47 and 1<=ell<=44 and cone)
        packets.append({'a':a,'v':v,'h':hs[a],'r':r,'ell':ell,'Q':q,
                        'cone':cone,'eligible':eligible,'X_a':str(xs[a]),'X_v':str(xs[v])})
    groups=defaultdict(list)
    for p in packets:
        if p['eligible']:
            groups[p['ell']].append(p)
    rows=[]
    for ell,ps in sorted(groups.items()):
        for first,second in zip(ps,ps[1:]):
            a,b,v=first['a'],second['a'],first['v']
            k=sum(ws[a:b],F(0))/ws[a]
            ratio=ws[b]/ws[a]
            assert ratio==F(1 << (bs[b]-bs[a]),3**(b-a))
            gap_clock=sum(ws[v:b],F(0))/(3*ws[v])
            assert k==sum(ws[a:v],F(0))/ws[a]+3*(ws[v]/ws[a])*gap_clock
            rows.append({'root_id':rec['seed_id'],'root':str(root),'ell':ell,
                         'a':a,'v':v,'b':b,'h_a':hs[a],'h_b':hs[b],
                         'X_a':str(xs[a]),'X_v':str(xs[v]),'X_b':str(xs[b]),
                         'head':head,'incoming_after_head':a-54>head,
                         'K':frac(k),'R':frac(ratio),'D':frac(1-ratio),
                         'word':es[a:b],'gap_word':es[v:b],
                         'gap_clock':frac(gap_clock),
                         'omitted_packets':[p for p in packets if v<=p['a']<b],
                         'original_ARR_status':'not_certified',
                         'full_S129_license':'not_certified'})
    # Named previously exported controls, not new sample selection.
    expected={('P0108',1,88,98):F(10865,6561),
              ('P0149',2,68,87):F(38057327,177147),
              ('P0112',3,58,116):F(259551139597142877556442873,58149737003040059690390169)}
    for key,clock in expected.items():
        if key[0]==rec['seed_id']:
            selected=[r for r in rows if (r['root_id'],r['ell'],r['a'],r['b'])==key]
            assert len(selected)==1 and F(selected[0]['gap_clock'])==clock,key
    return rows, {'root_id':rec['seed_id'],'transitions':len(es),'first_failure':failure,
                  'head':head,'eligible_packets':sum(p['eligible'] for p in packets),
                  'all_observed_packets':packets,
                  'states':[{'t':t,'X':str(xs[t]),'B':bs[t],'h':hs[t]} for t in range(len(xs))]}


def scalar_certificate(rows: list[dict[str, Any]]) -> dict[str, Any]:
    best=F(0)
    answer={'status':'nonfiring','bound':frac(best)}
    for i,x in enumerate(rows):
        di,ki=F(x['D']),F(x['K'])
        if di==0 and 1/ki>best:
            best=1/ki
            answer={'status':'exact','indices':[i],'multipliers':['1/1'],'bound':frac(best)}
        if di<=0:
            continue
        for j,y in enumerate(rows):
            dj,kj=F(y['D']),F(y['K'])
            if dj>=0:
                continue
            nu,nv=-dj,di
            bound=(nu+nv)/(nu*ki+nv*kj)
            assert nu*di+nv*dj==0
            if bound>best:
                best=bound
                answer={'status':'exact','indices':[i,j],
                        'multipliers':[frac(nu),frac(nv)],'bound':frac(best)}
    answer['exceeds_epsilon']=best>EPSILON
    answer['intervals']=[[rows[i]['a'],rows[i]['b']] for i in answer.get('indices',[])]
    return answer


def height_certificate(rows: list[dict[str, Any]]) -> dict[str, Any]:
    try:
        import numpy as np
        from scipy.optimize import linprog
        import sympy as sp
    except ImportError as exc:
        return {'status':'not_run_dependency_absent','detail':str(exc)}
    # Each row is 1 <= kappa*K + c[h_a] - R*c[h_b].
    columns=[]
    for row in rows:
        col=[F(row['K'])]+[F(0)]*10
        col[1+row['h_a']]+=1
        col[1+row['h_b']]-=F(row['R'])
        columns.append(col)
    matrix=np.array([[float(v) for v in c] for c in columns]).T
    sol=linprog(-np.ones(len(rows)),A_eq=matrix,b_eq=np.array([1.]+[0.]*10),
                bounds=(0,None),method='highs',options={'time_limit':1.0})
    if not sol.success:
        return {'status':'no_certified_dual','solver_status':int(sol.status),
                'solver_message':sol.message}
    support=[i for i,v in enumerate(sol.x) if v>1e-9]
    def rat(q: F):
        return sp.Rational(q.numerator,q.denominator)
    exact_matrix=sp.Matrix([[rat(columns[j][i]) for j in support] for i in range(11)])
    target=sp.Matrix([1]+[0]*10)
    exact_set=sp.linsolve((exact_matrix,target))
    candidates=list(exact_set)
    if len(candidates)!=1 or any(v.free_symbols for v in candidates[0]):
        return {'status':'exact_support_recovery_failed','support':support}
    nu=[F(int(v.p),int(v.q)) for v in candidates[0]]
    if any(v<0 for v in nu):
        return {'status':'exact_support_negative','support':support}
    # Certificate checker uses Fraction, independent of the floating LP.
    for i in range(11):
        assert sum((nu[k]*columns[j][i] for k,j in enumerate(support)),F(0))==(1 if i==0 else 0)
    bound=sum(nu,F(0))
    return {'status':'exact_rational_dual','indices':support,
            'intervals':[[rows[j]['a'],rows[j]['b']] for j in support],
            'multipliers':[frac(v) for v in nu],'bound':frac(bound),
            'exceeds_epsilon':bound>EPSILON}


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',default='accounting-results.json')
    args=parser.parse_args()
    here=Path(__file__).resolve().parent
    source=here/'witness-inputs.json'
    data=json.loads(source.read_text())
    assert data['source_blob']=='c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d'
    assert sum(len(r['exponents']) for r in data['records'])==331
    all_rows=[]
    replays=[]
    for rec in data['records']:
        rows,rep=replay(rec)
        all_rows.extend(rows)
        replays.append(rep)
    groups=defaultdict(list)
    for row in all_rows:
        groups[(row['root_id'],row['ell'])].append(row)
    assert len(groups)<=15 and len(all_rows)<=124
    certs=[]
    for (root_id,ell),rows in sorted(groups.items()):
        scalar=scalar_certificate(rows)
        height=height_certificate(rows)
        certs.append({'root_id':root_id,'ell':ell,'rows':rows,
                      'scalar':scalar,'height':height})
        print('GROUP',root_id,ell,'ROWS',len(rows),'SCALAR',scalar,'HEIGHT',height)
        for row in rows:
            print('ROW',root_id,ell,row['a'],row['v'],row['b'],
                  'h',row['h_a'],row['h_b'],'K',row['K'],'R',row['R'],'D',row['D'])
    result={'status':'PASS_exact_transcript_and_accounting_checks',
            'source_blob':data['source_blob'],'epsilon':frac(EPSILON),
            'execution_scope':{'roots':3,'transitions':331,'groups':len(groups),'rows':len(all_rows),
                               'new_roots':0,'extensions':0,'lean_execution':False},
            'environment':{'python':platform.python_version()},
            'code':identity(Path(__file__)),'input':identity(source),
            'replays':replays,'groups':certs,
            'review_status':'author_computational_check_only',
            'boundary':'Local necessary eligibility only; no original ARR, full S129 license, or closure.'}
    (here/args.output).write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',result['execution_scope'])

if __name__=='__main__':
    main()
