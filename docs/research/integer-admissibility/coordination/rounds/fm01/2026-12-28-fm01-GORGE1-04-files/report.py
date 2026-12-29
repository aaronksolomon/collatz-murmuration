from fractions import Fraction as F
from csv import DictReader,writer
from collections import defaultdict
import sys

def dec(x):
    if x is None:return 'NA'
    y=round(10**6*x)
    return str(y//10**6)+'.'+str(y%10**6).zfill(6)

def ratio(x,y):
    return F(x,y) if y else None

def make(name):
    a=defaultdict(lambda:defaultdict(int))
    with open(name+'.csv') as f:
        for row in DictReader(f):
            r={k:int(v) for k,v in row.items()}
            for nq in (0,r['Nq']):
                for factor in ('F','G'):
                    t=a[r['m'],r['s'],nq,factor]
                    t['K']=r['K']
                    t['N']=r['N'+factor]
                    e='D' if r['sigma']==1 else 'S'
                    t[e+'a']+=r['all']-r['diagonal']
                    t[e+'z']+=r['zero']
                    t[e+'h']+=r['keep' if factor=='F' else 'back']
                    t[e+'n']+=1
    with open(name+'_summary.csv','w') as f:
        w=writer(f,lineterminator='\n')
        w.writerow('m s Nq factor N K nq Da Sa Dz Sz Dh Sh D_to_S eligible_ratio D0_rate S0_rate survival_ratio target_ratio Dh_scaled Sh_scaled'.split())
        for key,r in sorted(a.items()):
            k,N,n=r['K'],r['N'],r['Dn']
            assert r['Sn']==n
            d,s,x,y,p,q=t=[r[i] for i in 'Da Sa Dz Sz Dh Sh'.split()]
            v=[ratio(p,q),ratio(d,s),ratio(x,d),ratio(y,s),ratio((d-x)*s,(s-y)*d),ratio(p*(s-y),q*(d-x)),ratio(p*N,k*k),ratio(q*N,k*k)]
            if all(j!=None for j in v):assert v[0]==v[1]*v[4]*v[5]
            w.writerow([*key,N,k,n,*t,*map(dec,v)])
            if not key[2] and N>=2**key[0]:
                print(*key,'N',N,'D/S counts',p,q,'ratios',*map(dec,v))
if __name__=='__main__':make(sys.argv[1])
