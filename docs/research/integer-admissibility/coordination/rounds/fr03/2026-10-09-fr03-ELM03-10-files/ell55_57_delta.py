"""FR03 ELM03/10 exact closed H85 stopped-code deltas from ell58 baseline."""
from fractions import Fraction
from math import comb
H=85
BASE_WEIGHT=Fraction(60469970,512)
NEEDED=Fraction(583575000,68)

def N(L,Q):
    assert L>=1 and Q>=0
    acc=0
    for j in range((L-Q+1)//2,(L+1)//2+1):
        s=min(Q,L-2*j+1)
        assert j>=1 and s>=0
        acc+=comb(s+j-1,j-1)
    return acc

base={r:N(H-r,(3*r-87)//5) for r in range(29,48)}
print('baseline',sum(base.values()),'existing weight upper',BASE_WEIGHT,'compulsory >',NEEDED)
for ell in (57,56,55):
    rmin=(2*ell-29+2)//3
    delta=0; total=0; rows=[]
    for r in range(rmin,48):
        q=(3*r+29-2*ell)//5
        current=N(H-r,q)
        old=base.get(r,0)
        assert current>=old
        if current>old: rows.append((r,q,current-old))
        delta+=current-old
        total+=current
    upper=BASE_WEIGHT+delta
    print('ell=',ell,'rmin=',rmin,'total_codes=',total,'extra_codes=',delta,
          'upper=',upper,'strict_below=',upper<NEEDED)
    print('extra_rows=',rows)
