from math import gcd
u=890
kb=329
A=231
k=422
W=[1]*A+[0]*kb+[1]*kb+[0]
assert len(W)==u
e=[1+x for x in W]
n=sum(e)
D=(1<<n)-pow(3,u)
r=u-k
d=gcd(u,k)
m=u//d
q=k//d
assert d==2 and m==445 and q==211

def block_num(start, ell):
    C=0
    E=0
    for j in range(ell):
        C=3*C+(1<<E)
        E += e[(start+j)%u]
    return C

out=[]
for a in range(d):
    Pk=1
    Pr=1
    for t in range(a,u,d):
        Pk=(Pk*(block_num(t,k)%D))%D
        Pr=(Pr*(block_num(t,r)%D))%D
    lhs=(pow(2,q*n,D)*Pr)%D
    rhs=(pow(-1,m,D)*pow(3,r*m,D)*Pk)%D
    R=(lhs-rhs)%D
    out.append((a,R==0,len(str(R))))

assert all(not z for _,z,_ in out)
print(out)
