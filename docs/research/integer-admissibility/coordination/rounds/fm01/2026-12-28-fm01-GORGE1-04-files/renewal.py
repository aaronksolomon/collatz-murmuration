from csv import DictReader,writer
from fractions import Fraction as F
def load(p):
    with open(p) as f:return {int(r['n']):int(r['hits']) for r in DictReader(f)}
a,b=load('join.csv'),load('far.csv')
assert all(b[n]==a[n] for n in a) and set(b)==set(range(60)) and b[0]==1
s=0;f=[0]
with open('renewal.csv','w') as out:
    w=writer(out,lineterminator='\n')
    w.writerow('n hits first first_cumulative_num denom scaled_ppb first_cumulative_ppb n2_first_ppb'.split())
    for n in range(1,60):
        h=b[n]
        x=h-sum(f[j]*b[n-j] for j in range(1,n))
        assert 0<=x<=h
        f.append(x)
        s=2*s+x
        assert s<=2**n
        line=[n,h,x,s,2**n,*[round(F(10**9*u,2**n)) for u in (n*h,s,n*n*x)]]
        w.writerow(line)
        if n in (16,22,30,40,42,44,48,50,54,56,58,59):print(*line)
print('band',all(F(7,10)<=F(n*b[n],2**n)<=F(95,100) for n in range(43,60)))
print('end',F(59*b[59],2**59)<F(79,100),F(s,2**59)<F(76,100))
