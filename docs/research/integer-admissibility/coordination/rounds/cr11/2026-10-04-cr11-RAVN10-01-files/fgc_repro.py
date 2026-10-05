from math import gcd

u=890
kb=329
A=231
K0=422
W = [1]*A + [0]*kb + [1]*kb + [0]
assert len(W)==u
e=[1+x for x in W]
n=sum(e)
z=n-u
D=(1<<n)-pow(3,u)
assert D>0

factors=set()
for i in range(u):
    fac=tuple(W[(i+j)%u] for j in range(K0))
    factors.add(fac)
assert len(factors)==u

def block_num(start, ell):
    C=0
    E=0
    for j in range(ell):
        C=3*C + (1<<E)
        E += e[(start+j)%u]
    return C

bad=[]
for i in range(u):
    C1=block_num(i,K0)
    C2=block_num((i+K0)%u,u-K0)
    g=gcd(C1,C2)
    if g != 1:
        bad.append((i,g))
        break

rho0=block_num(0,u)
gDrho=gcd(D,rho0)
assert not bad
assert gDrho==1

result={
    "u":u,"kb":kb,"A":A,"K0":K0,"n":n,"z":z,
    "D_digits":len(str(D)),
    "rho0_digits":len(str(rho0)),
    "cyclic_K0_distinct_count":len(factors),
    "all_K0_complement_gcds_one":not bad,
    "gcd_D_rho0":gDrho,
}
print(result)
