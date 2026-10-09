#!/usr/bin/env python3
"""FIR03/06: preregistered bounded audit of the accepted R6 N(L,q) binomial inventory. No orbits."""
import json
from math import comb
from fractions import Fraction

def ceil_div(a,b): return -(-a//b)
def N(L,q):
    return sum(comb(min(q,L-2*j+1)+j-1,j-1) for j in range(max(1,ceil_div(L-q,2)),(L+1)//2+1))
EXPECTED59 = [1,1,27,351,326,2625,2601,14974,66057,55177,187980,178893,489787,1116785,843944,1580345,1388293,2153308]
EXPECTED58LAST = [1116785,2151448,1580345,2532359,2153308]

def main():
    counts={}; data={}; fail=[]
    for ell in range(55,64):
        rows=[]
        for r in range(max(1,ceil_div(2*ell-29,3)),48):
            q=(3*r+29-2*ell)//5; L=85-r
            assert q>=0 and 2*ell+5*q<=3*r+29 and 2*ell+5*(q+1)>3*r+29
            assert ceil_div(L,2)<ell and N(L,q+1)>=N(L,q)
            rows.append([r,L,q,N(L,q)])
        data[ell]=rows;counts[str(ell)]=sum(a[3] for a in rows)
    for row, expected in zip(data[59],EXPECTED59):
        if row[3]!=expected: fail.append(["S59 row",row,expected])
    last=[a[3] for a in data[58] if 43<=a[0]<=47]
    if last!=EXPECTED58LAST:fail.append(["S58 last five",last,EXPECTED58LAST])
    if counts["59"]!=8081475:fail.append(["S59 total",counts["59"],8081475])
    if sum(last)!=9534245:fail.append(["S58 last five total",sum(last),9534245])
    threshold=Fraction(583575000,68)
    print(json.dumps({"status":"PASS" if not fail else "FALSIFIER","failures":fail,
      "s59_rows":data[59],"s59_total":counts["59"],
      "threshold":"583575000/68","margin":str(threshold-counts["59"]),
      "s58_last_five":last,"s58_last_five_total":sum(last),
      "total_by_ell":counts,
      "raw_count_excluded_lengths":[int(ell) for ell,c in counts.items() if c<threshold],
      "scope":"bounded closed accepted-R6 inventory, not integer-orbit realization"},indent=2,sort_keys=True))
    assert not fail
if __name__=="__main__":main()
