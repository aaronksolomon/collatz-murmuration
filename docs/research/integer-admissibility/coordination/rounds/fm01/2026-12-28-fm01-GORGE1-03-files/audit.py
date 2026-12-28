from collections import defaultdict
from csv import DictReader,writer
from fractions import Fraction as F
from statistics import median
from summarize import show
from math import comb

def read(name):
    with open(name+'.csv') as f:return list(DictReader(f))

def join(base):
    g,p=read(base+'_grid'),read(base+'_pairs')
    assert len(g)==len(p)
    for a,b in zip(g,p):
        assert all(a[key]==b[key] for key in a.keys()&b.keys())
        m,v,s,k=[int(b[key]) for key in ['m','v','sign','K']]
        assert k==comb(m,v) and int(a['Q'])==k*(k-1)
        h=int(b['h'])**2 if 'h' in b else int(b['index'])
        d,e=int(b['minus']),int(b['plus'])
        assert d%2==e%2==0 and min(d,e)>=0 and max(d,e)<=k*(k-1)
        yield (m,v,s),k,h,F(d*h,k*k),F(e*h,k*k),a,b

def summary(base):
    return {tuple(int(r[x]) for x in ['m','v','sign']):r for r in read(base+'_summary')}

def check(r,**kw):
    for key,value in kw.items():assert r[key]==show(value),(key,r[key],value)

def periods(t):
    return sum(int(x.split('x')[1]) if 'x' in x else 1 for x in t.split())

meds={}
with open('ratios.csv','w') as f:
    w=writer(f,lineterminator='\n')
    w.writerow('m v sign K h N tag minus plus mean_D mean_S R_D R_S'.split())
    for base in ('fit','hold','high'):
        groups=defaultdict(dict)
        for key,k,h,d,e,a,b in join(base):
            x,y=(F(int(a[t]),h*k*(k-1)) for t in ['D','S'])
            for tag in a['tags'].split('/'):
                assert tag not in groups[key]
                groups[key][tag]=(d,e)
                w.writerow([*key,k,b['h'],h,tag,b['minus'],b['plus'],*map(show,[x,y,d,e])])
        rows=summary(base)
        for key,z in groups.items():
            assert len(z)==21 and all('b'+str(i) in z for i in range(-8,3))
            d,e=zip(*(z['d'+str(i)] for i in range(-4,5)))
            assert median(d)<median(e)
            check(rows[key],D_mid=z['d0'][0],S_same=z['d0'][1],S_mid=z['s0'][1],
                  D_med=median(d),S_med=median(e),D_min=min(d),D_max=max(d),
                  at_b0_D=z['b0'][0],at_b0_S=z['b0'][1])
            meds[key]=median(d)
assert set(meds)=={(m,v,s) for m in [*range(14,29),30] for v in (m//2,(m+1)//2) for s in (1,-1)}
passes=0
for s,lo,hi in [(1,40,65),(-1,33,60)]:
    ref=median(meds[m,m//2,s] for m in (14,16,18))
    for m in (28,30):
        r=meds[m,m//2,s]
        assert lo<=100*r<=hi
        passes+=int(r<=ref)
        print('frozen',m,s,show(ref),show(r),r<=ref)
assert passes==3
for base in ('ring','integer'):
    groups=defaultdict(dict)
    for key,k,h,d,e,a,b in join(base):
        if not h:
            assert b['minus']==b['plus']=='0'
        else:groups[key][a['tag']]=(d,e)
    rows=summary(base)
    assert set(rows)==set(groups)
    for key,z in groups.items():
        if base=='ring':
            d,e=zip(*z.values())
            assert len(z)==9 and median(d)<median(e)
            check(rows[key],D_med=median(d),S_med=median(e))
        else:
            g,t=(median(z[tag+str(j)][0] for j in range(-2,3)) for tag in 'gd')
            assert t<F(4,5)<=min(g,z['g0'][0])<=max(g,z['g0'][0])<=F(5,4)
            check(rows[key],D_g=z['g0'][0],S_g=z['g0'][1],D_g_med=g,D_d_med=t)
bins=read('bins')
last=0
for j in range(1,7):
    z=[r for r in bins if int(r['X'])==10**j]
    assert len(z)==4
    for r in z:
        assert periods(r['periods_cumulative'])==int(r['total'])
        assert periods(r['added_periods'])==int(r['increment'])
    n=sum(int(r['total']) for r in z)
    k=sum(int(r['unique_periods']) for r in z)
    assert n-last==sum(int(r['increment']) for r in z)
    added=sum(periods(x) for r in z for x in r['added_periods'].split() if x.split('x')[0]=='1504')
    print(10**j,n,k,n-k,n-last,added)
    last=n
assert last==84 and added==27 and k==49
print('scalar cells',len(meds),'tags',21*len(meds))
