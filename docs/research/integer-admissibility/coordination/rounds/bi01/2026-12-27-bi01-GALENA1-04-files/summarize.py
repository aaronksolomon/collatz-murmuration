"""Summarize GALENA1/04. All orderings use integers or Fractions."""
from fractions import Fraction as F
import sys

def lnbracket(n):
    z = F(n-1,n+1)
    f = 2*sum(z**i/i for i in range(1,160,2))
    return f,f+2*z**161/(161*(1-z*z))

u,v = lnbracket(3)
x,y = lnbracket(2)
D = 10**40
a = int(D*u/y)
assert a == int(D*v/x)
print("log2(3) between A/D and (A+1)/D",a,D)
# records L,S,L0,S0,L1,S1,M0,M1,sE,carry2,carry3
P,C = {},{}
W = [(0,0)]
with open(sys.argv[1]) as f:
    for line in f:
        j,n,s,*rest = map(int,line.split())
        assert len(W)==j and n==j*a//D+1==j*(a+1)//D+1
        W.append((n,s))
        if 64<=j<=100000:
            assert len(rest)==22
            P[j],C[j]=tuple(rest[:11]),tuple(rest[11:])
        else:
            assert not rest
assert len(W)==200002 and len(P)==len(C)==99937
for k,p in P.items():
    assert p[:6]==W[k]+W[2*k]+W[2*k+1] and C[k][0]==p[0]
    for n,s,l0,s0,l1,s1,m0,m1,t,c,h in (p,C[k]):
        assert m0==2*s0-3*s==2*(t-c)-s and m1==2*s1-3*s==s+4*(t-c)-2*h
    if k in (64,78,10000,10001,50000,100000):
        print("checkpoint",k,p,C[k])
assert min((P[k][6],k) for k in range(64,10001))==(6,78)
assert min((P[k][7],k) for k in range(64,10001))==(30,78)
for name,Z in (("power",P),("control",C)):
    for lo,hi in ((64,100000),(64,10000),(10001,100000)):
        for b in (0,1):
            I=range(lo,hi+1)
            m,k=min((Z[i][6+b],i) for i in I)
            ratio,j=min((F(Z[i][3+2*b],Z[i][1]),i) for i in I)
            bad=[i for i in I if Z[i][6+b]<0]
            print("margin",name,lo,hi,b,"bad",len(bad),bad[:10],"eq",
                  sum(Z[i][6+b]==0 for i in I),"min",m,k,Z[k],"ratio",ratio,j)

def slack(j,b):
    # endpoints times 7D, with outward error at most 4j
    t = 7*W[j][1]*D
    if b==0:
        return t-3*j*(a+1),t-3*j*a
    return 4*j*a-t,4*j*(a+1)-t

last = 0
for b in (0,1):
    bad=[]
    for j in range(1,200001):
        l,h=slack(j,b)
        assert l>0 or h<0
        if h<0:
            bad.append(j)
    print("edge",b,"outside",len(bad),"last",bad[-1],W[bad[-1]],"last10",bad[-10:])
    last=max(last,bad[-1])
for b in (0,1):
    I=range(last+1,200001)
    j=min(I,key=lambda i:slack(i,b)[1])
    assert all(i==j or slack(i,b)[0]>slack(j,b)[1] for i in I)
    r=min(I,key=lambda i:F(W[i][1] if b==0 else -W[i][1],i))
    print("nearest",b,"absolute",j,W[j],"slack_x7D",slack(j,b),"density",r,W[r],
          "slack_x7D_before_division_by_aj",slack(r,b))

def tails(Z,I,i):
    def key(k):
        n,s=Z[k][2*i:2*i+2]
        d=2*s-n
        return F(d*abs(d),n),k
    order=sorted(I,key=key)
    size=len(I)//10
    return set(order[:size]),set(order[-size:])
def labels(Z,I):
    low,high=tails(Z,I,0)
    x,y=(tails(Z,I,i)[0] for i in (1,2))
    return (low,high),(x,y,x&y)
def counts(A,B):
    return tuple(len(A&b) for b in B)
def parts(Z,subset):
    # raw totals and centered totals: sum of 2*count-L(parent)
    total = [sum(Z[k][i] for k in subset) for i in (0,1,8,9,10,6,7)]
    return [len(subset)]+total+[2*t-total[0] for t in total[1:5]]
positive={}
for K in [64*2**i for i in range(11)]+[50000]:
    I=range(K,min(2*K,100001))
    p,x=labels(P,I)
    c,y=labels(C,I)
    size=len(I)//10
    print("window",K,I.stop,len(I),size,"base P,C",tuple(map(len,x)),tuple(map(len,y)))
    for d in (0,1):
        a1,b1=counts(p[d],x),counts(c[d],y)
        print("tail",d,"P",a1,"C",b1,"matched",counts(p[d],y))
        if K not in (32768,65536):
            continue
        for b in (0,1):
            if a1[b]>b1[b] and a1[b]*len(I)>size**2:
                positive.setdefault((d,b),[]).append(K)
        for label,A,B in (("P",p[d],x),("C",c[d],y)):
            result=[]
            for i in range(8):
                group=A.intersection(I[i*len(I)//8:(i+1)*len(I)//8])
                result.append((len(group),)+counts(group,B))
            print("blocks",label,d,result)
print("positive",positive)
for (d,b),windows in positive.items():
    if len(windows)!=2:
        continue
    for K in windows:
        I=range(K,min(2*K,100001))
        for name,Z in (("P",P),("C",C)):
            pa,ch=labels(Z,I)
            print("trigger",d,b,K,name,parts(Z,pa[d]&ch[b]),parts(Z,pa[d]))
