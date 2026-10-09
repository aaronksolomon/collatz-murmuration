#!/usr/bin/env python3
"""PINE03/13: independently coded exact arithmetic review of MAPLE03 ND1."""
import hashlib
import json
from fractions import Fraction

MAPLE08_TABLE = {
 47: [0,1,3,3,7,16,33,64,128,257],
 48: [2,3,4,9,18,35,65,129,258,511],
 49: [2,3,5,9,16,32,64,128,257,512],
 50: [2,4,6,10,17,33,64,127,256,512],
 51: [4,8,12,20,36,67,129,258,513,1028],
}
MAPLE08_WEIGHTED = {
 47: Fraction(2345,512),
 48: Fraction(6079,512),
 49: Fraction(3041,256),
 50: Fraction(1643,128),
 51: Fraction(6627,256)
}

def floor_sum(n, m, a, b):
    # Independently programmed Euclidean loop (AtCoder/Euclidean lattice count).
    # Returns sum_{0<=j<n} floor((a*j+b)/m), no iteration over n.
    assert n>=0 and m>0 and a>=0 and b>=0
    total=0
    while True:
        d,a=divmod(a,m)
        total+=d*n*(n-1)//2
        d,b=divmod(b,m)
        total+=d*n
        y=a*n+b
        if y<m:return total
        n,b=divmod(y,m)
        m,a=a,m

def direct_modular_check(A, M, K, r, j):
    Z=(1<<(r+1))*(2*j+1)
    denom=1<<150
    Zi=2*((pow(3,94)*Z+denom-1)//denom)
    via_map=(Zi%(2*K)==0)
    via_remainder=((A*(2*j+1))%(M*K)> M*K-M)
    m=M*K//2
    via_half=((A*j+(A-1)//2)%m >=m-M//2)
    return via_map,via_remainder,via_half

def main():
    table={}
    weights={}
    controls=0
    for ell in range(47,52):
        r=94-ell
        r0=(2*ell-9+2)//3  # ceil((2ell-9)/3)
        A=pow(3,94)
        M=1<<(149-r)
        K=1<<r0
        m=M*K//2
        b=(A-1)//2
        c=M//2
        vals=[]
        for h in range(10):
            N=1<<(h+75-r)
            value=floor_sum(N,m,A,b+c)-floor_sum(N,m,A,b)
            assert value>=0
            vals.append(value)
        table[ell]=vals
        weights[ell]=sum((Fraction(v,2**h) for h,v in enumerate(vals)),Fraction(0,1))
        # Second representation checks: actual R5 output, 2m residue, m half-residue.
        for j in range(256):
            triple=direct_modular_check(A,M,K,r,j)
            assert triple[0]==triple[1]==triple[2], (ell,j,triple)
            controls+=1
        # Direct enumeration verifies EUCLIDEAN floor_sum for 3 finite upper counts.
        for n in (64,128,512):
            fast=floor_sum(n,m,A,b+c)-floor_sum(n,m,A,b)
            slow=sum(direct_modular_check(A,M,K,r,j)[0] for j in range(n))
            assert fast==slow,(ell,n,fast,slow)
    mismatches={str(k):[i for i,(x,y) in enumerate(zip(table[k],MAPLE08_TABLE[k])) if x!=y] for k in table}
    mismatches={k:v for k,v in mismatches.items() if v}
    weight_mismatches=[k for k in table if weights[k]!=MAPLE08_WEIGHTED[k]]
    json_obj={str(k):table[k] for k in table}
    canonical=json.dumps(json_obj,sort_keys=True,separators=(",",":")).encode()
    digest=hashlib.sha256(canonical).hexdigest()
    print("Exact source review: 50 floor-sum counts")
    print(json.dumps(json_obj, sort_keys=True))
    print("SHA256(sorted_compact_table_json)",digest)
    print("weighted Fractions",[(k,str(weights[k])) for k in sorted(weights)])
    print("maximum_weighted_bound",str(max(weights.values())))
    print("controlled_same_input_modular_cases",controls)
    print("small_direct_ranges",3*5,"all equal by assert")
    print("50_count_mismatches",mismatches)
    print("five_weight_mismatches",weight_mismatches)
    print("ND1_input_bound_verified",len(mismatches)==0 and not weight_mismatches and max(weights.values())<26)

if __name__=="__main__":main()
