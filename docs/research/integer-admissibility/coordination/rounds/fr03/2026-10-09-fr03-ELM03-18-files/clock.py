#!/usr/bin/env python3
"""ELM03/18 preregistered exact necessary-clock and convex-gap DAG test.

Only the already frozen 38 RLC38 candidates and three original sources.
All decisions use Fraction intervals; no floating-point comparisons.
"""
import json
import hashlib
from fractions import Fraction as F
from pathlib import Path
from fr03_elm03_17_same_root import ROOTS, U, Z, H, N
from fr03_elm03_17_certify import log_ratio_bounds, SCALE

DATA_PATH=Path('/mnt/data/fr03_elm03_17_results.json')
OUT=Path('/mnt/data/fr03_elm03_18_clock.json')
ln2lo, ln2hi = log_ratio_bounds(2,1)
ln3lo, ln3hi = log_ratio_bounds(3,1)
la_lo = F(N)-U*F(ln3hi,ln2lo)
la_hi = F(N)-U*F(ln3lo,ln2hi)
assert 0<la_lo<la_hi<F(1,4*U)


def source_intervals(root,X,s,q):
    lrlo,lrhi=log_ratio_bounds(X,root<<9)
    ylo,yhi = U*F(lrlo,ln2hi), U*F(lrhi,ln2lo)
    assert F(q)-F(1,4)<ylo<=yhi<F(q)+F(1,4)
    philo = ylo-q+s*la_lo
    phihi = yhi-q+s*la_hi
    assert 0 < philo < phihi < U*la_lo
    a0=F(ln2lo, SCALE)*philo/U
    a1=F(ln2hi, SCALE)*phihi/U
    assert 0<a0<a1<F(1,2)
    # e^a -1 in [a,a/(1-a)] for a>=0, a<1.
    return root*a0, root*a1/(1-a1)


def delta_intervals(root):
    b0=F(ln2lo,SCALE)*la_lo
    b1=F(ln2hi,SCALE)*la_hi
    assert 0<b0<b1<F(1,2)
    return root*b0, root*b1/(1-b1)


def clock_pair(a,b):
    if b['s']-a['s']<=110: return 'overlap'
    dl=b['plo']-a['phi']
    dh=b['phi']-a['plo']
    cap=F(b['s']-a['s'],3)
    if b['phi']<=a['plo']: return 'reverse'
    if dl>=cap: return 'too_fast'
    if dl>0 and dh<cap: return 'safe'
    return 'undecided'


def gap_pair(a,b):
    gap=b['s']-a['s']-110
    if gap<=2001: return False
    min_change=b['plo'] - a['phi'] - 19  # incoming P loss<1/3, 56 edges <56/3
    max_change=b['phi'] - a['plo']
    return min_change>F(4,3) and max_change < F(gap-2001,6)


def enter_source(root,node):
    if node['original']:
        # At original s=1000 the backward continuation starts at s-54=946
        # with original L=484,453,471. 840 terminal phases contain >=491
        # mechanical ones, more than each of these heights.  The first 106
        # phase heights can remain zero; their price exceeds 106/6.
        assert node['s']==1000
        assert node['h_pre']<=484
        assert (946*Z)//U - (106*Z)//U >= 491
        assert node['plo'] - F(1,3) > F(4,3)
        assert node['phi']<F(106,6)
        return True
    g=node['s']-54
    return (g>2001 and node['plo']-F(1,3)>F(4,3)
            and node['phi']<F(g-2001,6))


def tail_source(dlo,dhi,node):
    g=U-node['s']-56
    return (g>2001 and dlo-(node['phi']+F(56,3))>F(4,3)
            and dhi-node['plo']<F(g-2001,6))


def nec_root(node):
    return node['plo']>0 and node['phi']<F(node['s'],3)


def nec_tail(dlo,dhi,node):
    return dlo - node['phi']>0 and dhi - node['plo'] < F(U-node['s'],3)


def best_chain(nodes, entry_fn, edge_fn, tail_fn):
    ordered=sorted(nodes,key=lambda n:n['s'])
    dp=[-1]*len(ordered)
    pred=[None]*len(ordered)
    for j,b in enumerate(ordered):
        if entry_fn(b): dp[j]=1
        for i in range(j):
            if dp[i]>0 and edge_fn(ordered[i],b) and dp[i]+1>dp[j]:
                dp[j]=dp[i]+1
                pred[j]=i
    best_open=max(dp,default=-1)
    eligible=[(dp[i],i) for i,n in enumerate(ordered) if dp[i]>0 and tail_fn(n)]
    done=max(eligible,default=None)
    def restore(j):
        path=[]
        while j is not None:
            path.append(ordered[j]);j=pred[j]
        return list(reversed(path))
    open_choice=dp.index(best_open) if best_open>0 else None
    return (restore(open_choice) if open_choice is not None else [],
            restore(done[1]) if done is not None else [],dp)


def main():
    raw=DATA_PATH.read_bytes()
    data=json.loads(raw)
    assert hashlib.sha256(raw).hexdigest()=="0c59ba0c26b08960184c926992b0f8729f6c1785cf3fa9d1c0f2bca6f2fc5030"
    answer=[]
    for record in data['roots']:
        label=record['witness_root']
        root=int(record['scalar_root'])
        original=next(x for x in ROOTS if x[0]==label)
        assert original[1]==root
        dlo,dhi=delta_intervals(root)
        nodes=[{'s':1000,'plo':F(2),'phi':F(4),
                'X':str(original[2]),'original':True,
                'h_pre':{'A':484,'B':453,'C':471}[label]}]
        for rec in record['new_nonoverlap']:
            X,s,q=int(rec['X']),int(rec['phase']),int(rec['q'])
            plo,phi=source_intervals(root,X,s,q)
            nodes.append({'s':s,'plo':plo,'phi':phi,'X':str(X),'original':False})
        assert len(nodes)==1+len(record['new_nonoverlap'])
        edge_counts={}
        convex_edge_count=0
        for i,a in enumerate(nodes):
            for j,b in enumerate(nodes):
                if a['s']>=b['s']:continue
                decision=clock_pair(a,b)
                edge_counts[decision]=edge_counts.get(decision,0)+1
                if gap_pair(a,b): convex_edge_count+=1
        clock_open,clock_seamed,_=best_chain(
            nodes,nec_root,lambda a,b:clock_pair(a,b)=='safe',
            lambda x:nec_tail(dlo,dhi,x))
        convex_open,convex_closed,_=best_chain(
            nodes,lambda v:enter_source(root,v),gap_pair,
            lambda v:tail_source(dlo,dhi,v))
        def project(chain):
            return [{'s':n['s'],'original':n['original'],
                     'P_lower_floor':n['plo'].numerator//n['plo'].denominator,
                     'P_upper_ceil':-((-n['phi'].numerator)//n['phi'].denominator)}
                    for n in chain]
        answer.append({
            'root':label,'scalar_root':str(root),'candidate_count':len(nodes),
            'delta_x_lower_floor':dlo.numerator//dlo.denominator,
            'delta_x_upper_ceil':-((-dhi.numerator)//dhi.denominator),
            'source_pairs':edge_counts,
            'convex_pair_edges':convex_edge_count,
            'root_admissible_necessary':sum(nec_root(n) for n in nodes),
            'tail_admissible_necessary':sum(nec_tail(dlo,dhi,n) for n in nodes),
            'root_admissible_convex':sum(enter_source(root,n) for n in nodes),
            'tail_admissible_convex':sum(tail_source(dlo,dhi,n) for n in nodes),
            'longest_clock_open_chain':project(clock_open),
            'longest_clock_two_endpoint_chain':project(clock_seamed),
            'longest_convex_open_chain':project(convex_open),
            'longest_convex_complete_chain':project(convex_closed),
        })
    payload={'scope':'frozen 41 actual local packets on 3 scalar roots, not global orbit',
             'gap_bound':'high legal height-price>(T-2001)/6; low<4/3',
             'predicate':'exact rational source-P intervals, no numerical decisions',
             'case_results':answer,
             'unverified':['actual integer edges between packets','original ARR mass/selected membership',
                           'licensed S129 root head','cyclic integer seam']}
    OUT.write_text(json.dumps(payload,indent=2,sort_keys=True)+'\n')
    compact=json.dumps(payload,sort_keys=True,separators=(',',':'))
    print(json.dumps({'per_root':[{
        'root':z['root'],'N':z['candidate_count'],
        'delta_x_floor':z['delta_x_lower_floor'],
        'pair_decisions':z['source_pairs'],
        'convex_pair_edges':z['convex_pair_edges'],
        'root_ok_necessary':z['root_admissible_necessary'],
        'tail_ok_necessary':z['tail_admissible_necessary'],
        'root_ok_convex':z['root_admissible_convex'],
        'tail_ok_convex':z['tail_admissible_convex'],
        'clock_open':z['longest_clock_open_chain'],
        'clock_closed':z['longest_clock_two_endpoint_chain'],
        'convex_open':z['longest_convex_open_chain'],
        'convex_closed':z['longest_convex_complete_chain']}
        for z in answer],
        'canonical_sha256':hashlib.sha256(compact.encode()).hexdigest(),
        'result_file':str(OUT)},indent=2))


if __name__=='__main__':
    main()
