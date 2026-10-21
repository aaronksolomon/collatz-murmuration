#!/usr/bin/env python3
"""OAK6 preregistered independent checks of ASH6/04 and PINE6/03."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
from math import gcd
import json

U,Z=137528045312,80448749305
C0=F(23343*1036078,5440000*2**20*(2**40+1))

@lru_cache(None)
def N(L,q):
    if q<0: return 0
    states={0:1}; answer=0
    for k in range((L+1)//2):
        nxt=defaultdict(int)
        for a,multiplicity in states.items():
            if 2*k+a>=L: continue
            if a+max(0,L-2*k-a-2)<=q: answer+=multiplicity
            upper=min(q-a,L-1-2*(k+1)-a)
            for d in range(upper+1):
                nxt[a+d]+=multiplicity
        states=dict(nxt)
        if not states: break
    return answer

def b(v):
    return 1-F(4,7)*v if 2*v<=1 else F(13,14)-F(3,7)*v

def partial_cap(ell,J):
    k1=F(0); many=F(0); ct1=0; ctm=0
    for r in range(1,48):
        R=r+ell; k,t=divmod(R*Z,U); v=F(U-t,U)
        qc=(3*r+29-2*ell)//5
        for h in range(10):
            H=min(h+J,r+2*ell); L=H-r
            K=1<<(h+J-H)
            lo=N(L,min(qc,h+k-ell))
            hi=N(L,min(qc,h+k+1-ell))
            assert 0<=lo<=hi
            if hi==0:continue
            val=F(K,1<<h)*(lo+b(v)*(hi-lo))
            if K==1:ct1+=1;k1+=val
            else:ctm+=1;many+=val
    return {'ell':ell,'J':J,'k1':k1,'many':many,
            'K1_count':ct1,'many_count':ctm,
            'ratio':(1+k1)/(C0*2**J)}

def numerator(exponents):
    n=len(exponents); prefix=0; C=0
    for i,e in enumerate(exponents):
        C+=3**(n-1-i)*2**prefix
        prefix+=e
    return C,prefix

def local_path(X,word,Y):
    current=X; vals=[current]
    for e in word:
        term=3*current+1
        assert term%(1<<e)==0,('not divisible',current,e)
        current=term>>e
        assert current>0 and current%2==1,('wrong valuation',current,e)
        vals.append(current)
    assert current==Y
    assert vals[0]%4==3 and vals[-1]%4==3
    assert all((v%4==3 if e==1 else v%4==1) for v,e in zip(vals[:-1],word))
    assert all(word[i]!=1 or word[i-1]==1 for i in range(1,len(word)))
    return vals

if __name__=='__main__':
    records=[partial_cap(ell,J) for ell in range(25,32) for J in range(72,76)]
    assert len(records)==28
    assert all(p['ratio']>F(6,5) for p in records)
    special=next(p for p in records if p['ell']==31 and p['J']==75)
    assert special['k1']==F(1366108979816512359909,7701570537472)
    assert special['many']==F(78578884033211577,3850785268736)
    assert (special['K1_count'],special['many_count'])==(290,47)
    XA=6505806614349726784747; XB=6580811094702029799423
    Y=5489274330857581974631
    WA=[1,2,2];WB=[1]*42+[8,20]
    CA,EA=numerator(WA);CB,EB=numerator(WB)
    assert (CA,EA,CB,EB)==(23,5,984772001695239008881,70)
    assert (1<<EA)*Y==3**len(WA)*XA+CA
    assert (1<<EB)*Y==3**len(WB)*XB+CB
    A_values=local_path(XA,WA,Y)
    B_values=local_path(XB,WB,Y)
    assert 2**71<XA<XB<2**75 and 1000*XB<1013*XA
    assert 2*2+5*0<=3*1+29 and 2*2+5*24<=3*42+29
    M=3**44; da=128*3**41; db=4*2**70; dy=4*M
    assert 3**3*da==(1<<EA)*dy
    assert 3**44*db==(1<<EB)*dy
    assert da%(1<<(EA+2))==0 and db%(1<<(EB+2))==0
    assert Y%4==3 and dy%4==0
    output={'strata':28*470,'length_band_rows':28,
            'min_K1_ratio':str(min(p['ratio'] for p in records)),
            'min_K1_at':[[p['ell'],p['J']] for p in records if p['ratio']==min(x['ratio'] for x in records)],
            'K1_31_75':str(special['k1']),'Kgt1_31_75':str(special['many']),
            'nonzero_K1_31_75':special['K1_count'],
            'nonzero_Kgt1_31_75':special['many_count'],
            'distinct_DP_inputs':N.cache_info().currsize,
            'PINE3_C_A':CA,'PINE3_C_B':CB,
            'PINE3_A_path_len':len(A_values)-1,'PINE3_B_path_len':len(B_values)-1,
            'PINE3_shifts':[str(da),str(db),str(dy)],
            'rows':[{'ell':p['ell'],'J':p['J'],'K1':str(p['k1']),
                     'Kgt1':str(p['many']),'ratio':str(p['ratio']),
                     'K1_count':p['K1_count'],'Kgt1_count':p['many_count']} for p in records]}
    with open('/mnt/data/oak6_ash04_pine03_results.json','w') as f:
        json.dump(output,f,indent=2);f.write('\n')
    print('PASS: rows',len(records),'strata',len(records)*470,
          'DP inputs',N.cache_info().currsize,
          'smallest K=1/(c0 2^J)',float(min(p['ratio'] for p in records)))
    print('31,75 K1 and K>1:',special['k1'],special['many'],
          'nonempty counts',special['K1_count'],special['many_count'])
    print('PINE6/03 exact paths:',len(A_values)-1,len(B_values)-1,
          'affine numerators',CA,CB,'slope and cylinder checks PASS')
