#!/usr/bin/env python3
"""ASPEN04/16 offline exact 3-prefix replay from pinned CPR1/14 exponent words.

The recorded GitHub witnesses SHA is c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d.
The three strings below were read by the connected GitHub tool; compare
length/declared gap word and surplus before accepting the arithmetic.
Local finite odd-integer paths are NOT full cycles or ARR-selected populations.
"""
from fractions import Fraction as F
import hashlib
import json

U,Z = 137528045312,80448749305
CASES = {
"P0112": ("28086369906650861427707",
"1212122121221212111121111314221211211221131111311111113212123211112111211121222221211212312121211133111117113111131211133314",
58,62,116,3,"111121112111212222212112123121212111331111171131111312",31,124),
"P0108": ("28620478945370358832123",
"121212212122121111211222123121111313111123212112111116121111211151121131111131211111111312111222281131111234",
88,90,98,1,"11122228",11,108),
"P0149": ("22452399238371927284731",
"121212212122121212212111112212112221111111322112111311113112121112121111112217212132312113312223114",
66,68,79,1,"11111122172",9,99),
}
def fs(q):
    return str(q.numerator)+"/"+str(q.denominator)
def reset(es,j):
    return 0<j<len(es) and es[j]==1 and es[j-1]>=2
def trace(root, es):
    states=[int(root)]; As=[F(1)]; h=[0]; B=0
    for j,e in enumerate(es):
        t=3*states[-1]+1
        assert e>=1 and t%(1<<e)==0 and (t//(1<<e))%2==1,(j,e,"valuation")
        states.append(t>>e);B+=e
        As.append(F(3**(j+1),1<<B))
        h.append(((j+1)*Z)//U-(B-j-1))
    return states,As,h
def main():
    out={"status":"PASS","count":0,"blocks":0,"cases":[]}
    for name,(root,spec,s,v,b,ell,expword,expected_g,n) in CASES.items():
        es=list(map(int,spec))
        assert len(es)==n and b<n,("source-length",name,len(es),n)
        assert all(reset(es,i) for i in (s,v,b)),("reset",name)
        assert "".join(map(str,es[v:b]))==expword
        gsum=sum(e-1 for e in es[v:b])
        assert gsum==expected_g and b-v==len(expword)
        states,A,h=trace(root,es)
        assert min(h[:b+1])>=0
        Y=lambda j:F(states[j]+1)/A[j]
        direct=Y(b)-Y(v)
        edges=sum(((F(1)-F(1,1<<(es[j]-1)))/A[j+1]
                    for j in range(v,b)),F(0))
        price=sum((F(1,3)/A[j] for j in range(v,b)),F(0))
        boundary=1/A[b]-1/A[v]
        assert direct==edges==price+boundary and direct>0
        resets=[i for i in range(v,b+1) if reset(es,i)]
        assert resets[0]==v and resets[-1]==b
        summ=F(0);items=[]
        for a,c in zip(resets[:-1],resets[1:]):
            word=es[a:c]
            r=next((j for j,e in enumerate(word) if e>=2),len(word))
            assert 1<=r<len(word) and all(e==1 for e in word[:r])
            assert all(e>=2 for e in word[r:])
            following=len(word)-r;Q=sum(e-2 for e in word[r:])
            defect=F(states[c]+1)-(A[c]/A[a])*(states[a]+1)
            assert F(1,2)<=defect<2
            add=defect/A[c]
            assert add==Y(c)-Y(a)>0
            summ+=add
            items.append(dict(start=a,end=c,word="".join(map(str,word)),
                              r=r,ell=following,Q=Q,height=h[a],
                              cone=(2*following+5*Q<=3*r+29),height_le9=(h[a]<=9),
                              D=fs(defect),replenishment=fs(add)))
        assert summ==direct
        item=dict(seed=name,root=root,first_failure_phase=n,selected_source=s,
                  selected_length=ell,first_reset=v,later_selected_source=b,
                  connector_length=b-v,connector_surplus=gsum,
                  true_reset_boundaries=resets,intermediate_reset_count=len(resets)-2,
                  X_v=str(states[v]),X_b=str(states[b]),
                  R_direct=fs(direct),R_edges=fs(edges),R_blocks=fs(summ),
                  P_increment=fs(price),endpoint_term=fs(boundary),
                  source_exponent_sha256=hashlib.sha256(spec.encode()).hexdigest(),
                  blocks=items)
        out["cases"].append(item);out["count"]+=1;out["blocks"]+=len(items)
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":
    main()
