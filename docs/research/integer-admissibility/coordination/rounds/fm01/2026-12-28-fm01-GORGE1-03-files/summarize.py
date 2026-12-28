from csv import DictReader,writer
from collections import defaultdict
from statistics import median
from fractions import Fraction as F
from sys import argv

def show(x):
    t=round(10**6*x)
    return f'{t//10**6}.{t%10**6:06}'

def rows(base):
    groups=defaultdict(dict)
    with open(base+'_grid.csv') as f,open(base+'_pairs.csv') as g:
        p=list(DictReader(g));a=list(DictReader(f))
        assert len(p)==len(a)
        for t,r in zip(p,a):
            for q in ['m','v','sign','K','h','tags']:assert r[q]==t[q]
            k,h=map(int,[r['K'],r['h']])
            col=tuple(map(int,[r['m'],r['v'],r['sign']]))
            for label in r['tags'].split('/'):
                groups[col][label]=(h,F(int(r['D']),int(r['Q'])*h*h),F(int(r['S']),int(r['Q'])*h*h),
                                    F(int(t['minus'])*h*h,k*k),F(int(t['plus'])*h*h,k*k))
    return groups

if __name__=='__main__':
    base=argv[1]
    with open(base+'_summary.csv','w') as f:
        o=writer(f,lineterminator='\n')
        o.writerow('m v sign h mean_D D_mid D_med D_min D_max S_same S_med h_sum mean_S S_mid at_b0_D at_b0_S'.split())
        for col,z in rows(base).items():
            h,d,_,x,y=z['d0']
            ds=[z['d'+str(i)][3] for i in range(-4,5)]
            ss=[z['d'+str(i)][4] for i in range(-4,5)]
            hs,_,s,_,ys=z['s0']
            ans=[*col,h,*map(show,[d,x,median(ds),min(ds),max(ds),y,median(ss)]),hs,*map(show,[s,ys,*z['b0'][3:]])]
            o.writerow(ans)
            if col[0]%2==0:print(*ans)
