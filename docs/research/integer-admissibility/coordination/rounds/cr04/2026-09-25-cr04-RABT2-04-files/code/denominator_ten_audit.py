"""Second preregistered RABT2/04 audit; exact local denominator-ten boundary."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json, platform, sys, time
from cyclic_grid_audit import cyclic, ceil


def odd_unit(x: F) -> bool:
    return x.denominator==1 and x>0 and x.numerator%2==1 and x.numerator%3!=0

def valuation(x: int) -> int:
    assert x>0
    return (x&-x).bit_length()-1

def main(output: Path) -> None:
    start=time.monotonic()
    source=Path(__file__)
    out={'status':'running','source_sha256':sha256(source.read_bytes()).hexdigest(),
         'imported_source_sha256':sha256(source.with_name('cyclic_grid_audit.py').read_bytes()).hexdigest(),
         'python':sys.version,'platform':platform.platform(),
         'full_R1_gate_test':False,'independent_review':False,'phases':{}}
    def save():
        output.parent.mkdir(parents=True,exist_ok=True)
        output.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    save()
    coeff=[4,2,4,2,4,2,4]
    h={0:0,1:1,2:1,5:0,6:0,7:1}
    traces=[]
    for name,R0,Q0,s in [('A',3647,5195,F(17,10)),('B',1439,2051,F(13,10))]:
        for k in range(16):
            R,Q=R0+6144*k,Q0+8748*k
            sigma=[F(2),F(1),F(1),s,s,F(2),F(2)]
            w=[F(2*R)]
            for c,y in zip(coeff,sigma):w.append((3*w[-1]+y)/c)
            actual={j:w[j]*F(2**hh,2) for j,hh in h.items()}
            assert all(odd_unit(x) for x in actual.values())
            assert actual[0]==R and actual[6]==Q
            for i,j,e in [(0,1,1),(1,2,1),(5,6,1),(6,7,1)]:
                assert 3*actual[i]+1==2**e*actual[j]
                assert valuation(3*int(actual[i])+1)==e
            assert (2*Q)%9 in (4,7)
            assert w[3].denominator==2 and w[4].denominator==10
            assert 512*Q==729*R+769+48*(3*s+2*s)
            assert s.denominator==10
            traces.append({'branch':name,'k':k,'w':list(map(str,w)),
                           'actual':{str(i):str(v) for i,v in actual.items()}})
    out['phases']['local']={'traces':traces,'count':len(traces),'weights':['7/10','0','3/10']};save()
    rows=[];starts_count=0
    for n,u in [(65,41),(485,306),(24727,15601)]:
        a=[(t+1)*n//u-t*n//u-1 for t in range(u)]
        hits=[t for t in range(u) if ''.join(str(a[(t+j)%u]) for j in range(7))=='1010101']
        assert len(hits)==8*u-5*n
        starts_count+=u
        rows.append({'n':n,'u':u,'count':len(hits),'formula':8*u-5*n,'first_occurrences':hits[:8]})
    assert starts_count==15948
    out['phases']['mechanical']={'phase_starts':starts_count,'rows':rows};save()
    common={12,13,18,24,25,30};extras=({26,27},{14,26},{14,15})
    profiles=[[int(t in common|ee) for t in range(41)] for ee in extras]
    a=[(t+1)*65//41-t*65//41-1 for t in range(41)]
    rises=[]
    for L in profiles:
        assert L[0]==L[1]==L[40]==0 and sum(L)==8
        assert all(L[(t+1)%41]<=L[t]+a[t] for t in range(41))
        rises.append([t for t in range(41) if L[(t+1)%41]>L[t]])
    assert rises==[[11,17,23,29]]*3
    vs=[cyclic(L) for L in profiles];roots=[x[0][0] for x in vs]
    lo,hi=min(roots),max(roots)
    ints=list(range(ceil(lo),hi.numerator//hi.denominator+1))
    pins=[x for x in ints if x%4==3 and x%3==1]
    candidates=[];survivors=[]
    for j in range(11):
        for k in range(j+1):
            weights=[F(10-j,10),F(j-k,10),F(k,10)]
            root=sum(w*r for w,r in zip(weights,roots))
            item={'j':j,'k':k,'root':str(root)};candidates.append(item)
            if root.denominator==1:survivors.append(item)
    assert len(candidates)==66
    out['phases']['completed_triangle']={'profiles':profiles,'rises':rises,
       'root_numerators':[str(x[1]) for x in vs], 'root_interval':[str(lo),str(hi)],
       'interval_integers':ints,'interval_root_pins':pins,'candidate_count':len(candidates),
       'integer_roots':survivors,'candidates':candidates,
       'named_mixture_root':str(F(7,10)*roots[0]+F(3,10)*roots[2])}
    out['status']='passed';out['wall_seconds']=time.monotonic()-start;save()
    print(json.dumps({'local_bases':[traces[0],traces[16]],'mechanical':rows,
          'completed_triangle':{k:v for k,v in out['phases']['completed_triangle'].items() if k not in ('profiles','candidates')}},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True)
    main(p.parse_args().output)
