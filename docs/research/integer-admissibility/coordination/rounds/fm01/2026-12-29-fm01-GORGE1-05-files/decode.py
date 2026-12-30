"""Reconstruct integer counts from D and check against C."""
import csv
import math
from collections import defaultdict

rows = defaultdict(list)
for row in csv.reader(open('residues.csv')):
    g, n, v, s, m, k = map(int, row)
    assert 0 <= k < m
    rows[g,n,v,s].append((m,k))
old = {(int(d['n']),int(d['weight']),s): int(d[key]) for d in csv.DictReader(open('verified.csv'))
       for s,key in [(-1,'reverse'),(1,'keep')]}
def exact(key):
    a, M = 0, 1
    assert len(rows[key]) == 4
    for m, k in rows[key]:
        assert math.gcd(M, m) == 1
        a += M*(((k-a)*pow(M, -1, m)) % m)
        M *= m
    assert M > 2**125 and 0 <= a <= math.comb(key[1], key[2])
    assert all(a%m == k for m,k in rows[key])
    return a
print('n,v,sign,small,large,above_002,above_005,gain_millibits_floor')
for n in (62,63,124,125):
    for v in ((39,40) if n<100 else (78,79)):
        for s in (-1,1):
            x=exact((6,n,v,s))
            y=exact((12,n,v,s))
            if n>=124:
                assert x == old[n,v,s]
            assert y >= x > 0
            gain = (y**1000 // x**1000).bit_length()-1
            print(n,v,s,x,y,int(y**50>x**50*2**n),int(y**20>x**20*2**n),gain//n,sep=',')
