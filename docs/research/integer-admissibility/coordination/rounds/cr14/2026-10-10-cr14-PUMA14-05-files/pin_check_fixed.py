#!/usr/bin/env python3
"""Single preregistered exact BISON14-C1 physical PIN check, CR14 PUMA14/05."""
import argparse
import json
from math import gcd
from functools import reduce

U = 17
N = 27
E = (1,1,1,2,2,1,1,1,2,3,1,1,2,1,3,1,3)
X = (47,71,107,161,121,175,263,395,593,445,167,251,377,283,221,83,125)
D = 5077565
RHO_MECH = 548440271
CUTS = (4, 13)
P = 25
Q = 13

def block_num(seq):
    out, power = 0, 1
    k = len(seq)
    for j, exp in enumerate(seq):
        out += 3 ** (k-1-j) * power
        power *= 2 ** exp
    return out

def phase_numerator(t):
    word = [E[(t+j)%U] for j in range(U)]
    return block_num(word)

def check():
    assert len(E)==len(X)==U and sum(E)==N and D==2**N-3**U
    m = [(t*N)//U for t in range(U+1)]
    Eprefix = [0]
    for et in E:
        Eprefix.append(Eprefix[-1]+et)
    L = [m[t]-Eprefix[t] for t in range(U+1)]
    assert L == [0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0]
    assert RHO_MECH == sum(2**m[j]*3**(U-1-j) for j in range(U))
    outgoing = []
    for t in range(U):
        numerator = 3*X[t]+1
        assert numerator%(2**E[t])==0
        y = numerator//(2**E[t])
        assert y>0 and y%2==1
        outgoing.append(y)
    assert all(outgoing[t] == X[(t+1)%U] for t in range(U) if t not in CUTS)
    assert outgoing[4]==91 and outgoing[13]==425
    assert all(X[t]>0 and X[t]%2==1 and X[t]%3!=0 for t in range(U))
    assert len(set(X))==U
    assert P%2==Q%2==1 and gcd(P,Q)==1 and P-Q==12
    assert outgoing[13]*Q==X[14]*P
    assert outgoing[4]*P==X[5]*Q
    assert outgoing[13]*outgoing[4]==X[14]*X[5]
    alpha = X[5]//P
    beta = X[14]//Q
    assert alpha==7 and beta==17 and X[5]==P*alpha and X[14]==Q*beta

    v3 = 0
    delta = abs(P-Q)
    while delta%3==0:
        delta//=3
        v3+=1
    assert v3==1
    result=[]
    for t in range(U):
        strict_cap = D*X[t] < 2**(L[t]+1)*RHO_MECH
        assert strict_cap
        s=1
        while D*(3**s) < 2**(L[t]+1)*RHO_MECH:
            s+=1
        assert 1<=s<U
        word=[E[(t-s+j)%U] for j in range(s)]
        cum=sum(word)
        bn=block_num(word)
        pin=(pow(2**cum,-1,3**s)*bn)%(3**s)
        rho=phase_numerator(t)
        assert (rho*pow(D,-1,3**s))%(3**s)==pin
        assert pin >= 0 and pin<3**s
        if t in range(5,14):
            h=t-5
            arc='A'
        else:
            h=(t-14)%U
            arc='B'
        assert 0<=h< (9 if arc=='A' else 8)
        match=bool(X[t]==pin)
        pred=bool(h+v3>=s)
        assert match==pred, (t,X[t],pin,h,s,v3)
        residue_diff = D*X[t]-rho
        assert residue_diff!=0
        vd=0
        rem=abs(residue_diff)
        while rem%3==0:
            rem//=3
            vd+=1
        assert vd==h+v3
        result.append({'t':t,'x':X[t],'e':E[t],'L':L[t], 'pin_depth':s,
                       'pin':pin,'matched':match,'arc':arc,'h':h,
                       'v3_Dx_minus_rho':vd,
                       'margin_numerator':2**(L[t]+1)*RHO_MECH-D*X[t],
                       'rho':rho})
    assert len(result)==U
    assert sum(t['matched'] for t in result)==8
    assert {t['t'] for t in result if t['matched']}=={1,2,3,4,10,11,12,13}
    return {'witness_source':'BISON14/02 B14-C1','u':U,'n':N,'D':D,
            'canonical_x':X,'canonical_e':E,'L':L,
            'cut_edges':CUTS,'post_cut_starts':(5,14),
            'p':P,'q':Q,'v3_p_minus_q':v3,
            'outgoing_odd_successors':outgoing,
            'product_balanced':True,'all_caps_pass':True,'all_outgoing_valuations_pass':True,
            'exact_indexed_edges':15,'full_endpoint':False,
            'occupied_pin_count':sum(int(t['matched']) for t in result),
            'occupied_phase_indices':[t['t'] for t in result if t['matched']],
            'data':result}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    result=check()
    with open(args.output,'w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
        f.write('\n')
    print('u',result['u'],'n',result['n'],'cap',result['all_caps_pass'],
          'exact_edges',result['exact_indexed_edges'],'occupied_PINs',
          result['occupied_pin_count'],'phases',result['occupied_phase_indices'])
    for r in result['data']:
        print(r['t'],r['L'],r['pin_depth'],r['h'],r['x'],r['pin'],int(r['matched']))

if __name__=='__main__':
    main()
