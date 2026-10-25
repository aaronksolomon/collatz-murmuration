#!/usr/bin/env python3
"""Read-only same-author Phase B audit using suffix residuals, no producer import."""
from __future__ import annotations
import hashlib,json
from pathlib import Path

N,U=10456,6597

def sha(path:Path)->str:return hashlib.sha256(path.read_bytes()).hexdigest()

def main()->None:
    root=Path(__file__).resolve().parent
    raw=json.loads((root/'baseline-comparison.json').read_text())
    e=json.loads((root/'evidence.json').read_text())
    assert sha(root/'evidence.json')==raw['input_sha256']['evidence.json']
    p3=[1]
    for _ in range(U):p3.append(3*p3[-1])
    cap_b=[N*t//U for t in range(U)]
    cap_h=[N-p3[U-t].bit_length() for t in range(U)];cap_h[0]=0
    caps=[cap_b,cap_h];tails=[]
    for cap in caps:
        total=sum(p3[U-t-1]*(1<<cap[t]) for t in range(U))
        arr=[total]
        for a in range(64):arr.append(arr[-1]-p3[U-a-1]*(1<<cap[a]))
        tails.append(arr)
    def check(x:int,which:int)->dict|None:
        xs=e['traces'][str(x)];cap=caps[which];tail=tails[which]
        a=0;valid=True
        for k in range(65):
            if not valid or k>cap[a]:return {'k':k,'reason':'formal prefix geometry'}
            v=U-a
            E=(1<<(N-k))*x-p3[v]*xs[k]
            low=p3[v]-(1<<v);upper=tail[a]>>k
            assert tail[a]%(1<<k)==0
            if E<low or E>upper:
                return {'k':k,'reason':'lower' if E<low else 'upper','state':xs[k],'odd':a}
            if k<64 and xs[k]%2:
                valid &= k<=cap[a];a+=1
        return None
    recs=e['pairs']+e['zero_controls'];assert len(recs)==len(raw['rows'])==67
    for r,out in zip(recs,raw['rows']):
        m,c=r['m'],r['c']
        assert (m,c,r['gap'],r['branch'])==(out['m'],out['c'],out['gap'],out['branch'])
        cf=check(c,0);mf=check(m,1) if c!=m else cf
        assert cf==out['canonical_full'] and mf==out['minimum_deadline_full']
        seq=[r['local_first'],None if cf is None else cf['k'],None if mf is None else mf['k']]
        first=min((x for x in seq if x is not None),default=None)
        assert first==out['independent_full_baseline'] and r['baseline_first']==out['segment_union']
    for q in raw['product_comparisons']:
        xs=e['traces'][str(q['entrance'])];k=q['boundary'];a=sum(x%2 for x in xs[:k]);v=U-a
        left=xs[k]*(3*q['m']+1)**v
        right=(1<<(N-k))*q['entrance']*q['m']**v
        assert q['sign']==(left>right)-(left<right)==1 and q['necessary_cap_passes']
        assert [hashlib.sha256(x.to_bytes((x.bit_length()+7)//8,'big')).hexdigest() for x in (left,right)]==q['operand_sha256']
    paired=[r for r in raw['rows'] if r['branch']!='zero']
    gains=sum(r['segment_union']<r['independent_full_baseline'] for r in paired)
    assert gains==raw['segment_gains_over_independent_full']==29
    assert sum(r['segment_union']==r['independent_full_baseline'] for r in paired)==24
    out=dict(status='PASS_AUTHOR_SUFFIX_RESIDUAL_AUDIT',independent_noncoauthor_review=False,
             new_trajectories=0,samples_checked=67,paired_gains_over_full_hulls=gains,
             equal_paired_first_failures=24,exact_product_comparisons=4,
             method='required suffix residual from saved endpoint versus future-position sums; no producer import',
             sha256={p:sha(root/p) for p in ('baseline_compare.py','verify_baseline.py','baseline-comparison.json','baseline-summary.json','evidence.json')})
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
