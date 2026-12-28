from csv import DictReader
from fractions import Fraction as F
from math import comb,gcd
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def count(n,u):
    return comb(n,u)-sum(count(n//d,u//d) for d in range(2,gcd(n,u)+1) if n%d==u%d==0)

def fmt(r):
    t=round(r*10**8)
    return f"{t//10**8}.{t%10**8:08d}"

if __name__=="__main__":
    direct=Counter()
    for n in range(1,13):
        for k in range(1<<n):
            w=f"{k:0{n}b}"
            if all(w<w[j:]+w[:j] for j in range(1,n)):
                direct[n,w.count('1')]+=1
    data=[]
    for r in DictReader(open("rows.csv")):
        s=r.pop("system")
        n,u,p,a,b,d,num,den,large,hits,ok=map(int,r.values())
        assert n*p==count(n,u) and (n>12 or direct[n,u]==p)
        assert (p,d)==(num,den)
        assert d==(a*a+a*b+2*b*b if s[0]=="T" else abs(2**n-3**u))
        assert ok<=hits<=p and (not u or hits<=large)
        if not u: continue
        if s[0]=='T':kind='balance' if n==2*u else ('low' if n>2*u else 'high')
        else:kind='positive' if (a>0)==(s=='I+') else 'negative'
        data.append((s,n,kind,p,d,large,hits,ok))
    for s in ['T+','T-','I+','I-']:
        for g in ['all']+(['low','balance','high'] if s[0]=='T' else ['positive','negative']):
            rows=[r[3:] for r in data if r[0]==s and (g=='all' or r[2]==g)]
            print(s,g,sum(r[0] for r in rows),sum(r[2] for r in rows),sum(r[3] for r in rows),sum(r[4] for r in rows),fmt(sum(F(r[0],r[1]) for r in rows)),fmt(sum(F(r[2],r[1]) for r in rows)))
    print('rows',len(data))
