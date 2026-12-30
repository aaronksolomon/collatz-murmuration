import numpy as np, mpmath as mp
mp.mp.dps = 60
zero=[]; tab=[]
for n in range(3,65):
    c=[0]*(n+1); c[0]=1; c[1]=-2; c[n-1]+=-2; c[n]+=2
    r0=np.roots(c)
    P=lambda z: z**n-2*z**(n-1)-2*z+2
    dP=lambda z: n*z**(n-1)-2*(n-1)*z**(n-2)-2
    rs=[]
    for z in r0:
        z=mp.mpc(z.real,z.imag)
        for _ in range(60):
            z=z-P(z)/dP(z)
        rs.append(z)
    res=max(abs(P(z)) for z in rs)
    sep=min(abs(rs[i]-rs[j]) for i in range(n) for j in range(i))
    assert res<mp.mpf(10)**-40 and sep>mp.mpf(10)**-6,(n,res,sep)
    big=[z for z in rs if abs(z.imag)<mp.mpf(10)**-30 and 2<z.real<3]
    assert len(big)==1
    oth=[z for z in rs if z is not big[0]]
    con=sum(1 for z in oth if abs(z)>1 and z.real>mp.mpf(1)/2)
    exp=sum(1 for z in oth if abs(z)<1 and z.real<mp.mpf(1)/2)
    d1=min(abs(abs(z)-1) for z in oth); d2=min(abs(z.real-mp.mpf(1)/2) for z in oth)
    tab.append((n,con,exp))
    if con==0: zero.append(n)
    print(n,"contracting",con,"expanding",exp,"dist to circle %.3e"%float(d1),"dist to line %.3e"%float(d2),"sep %.2e"%float(sep))
print("degrees with no contracting place:",zero)
print("clause a:",zero==[3,4,5,6,9,10,11,12,18])
print("clause b:",dict((n,c) for n,c,e in tab)[7]==2 and dict((n,c) for n,c,e in tab)[8]==2)
print("clause c:",all(e==0 for n,c,e in tab))
