import sys, hashlib, ast, re
from pathlib import Path
from fractions import Fraction as F
row, report = Path(sys.argv[1]), Path('summary.txt')
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(row)=='dba01cea1c085b2ebb67478f1b558dfa568108e68924c690c6ecf61b9c37dacb'
assert digest(report)=='c6a24ada232aff508b39a5d7a9e9b8b836d7cfd8ab1f3d341e2aa486292da510'
A,B={},{}
w=[(1,1)]
v=1
with row.open() as f:
    for line in f:
        j,n,s,*t=map(int,line.split())
        v=(v<<1)+v
        assert j==len(w) and (v.bit_length(),v.bit_count())==(n,s)
        w.append((n,s))
        if 64<=j<=100000:
            A[j]=t[:11]
            B[j]=t[11:]
assert len(w)==200002 and len(A)==len(B)==99937
for k,r in A.items():
    assert tuple(r[:6])==w[k]+w[2*k]+w[2*k+1]
    for z in (r,B[k]):
        assert z[0]==w[k][0] and z[1]+z[8]-z[9]==z[3] and 2*z[3]-z[10]==z[5]
        assert z[6:8]==[2*z[i]-3*z[1] for i in (3,5)]
for b in (0,1):
    for lo,hi in ((64,100000),(64,10000),(10001,100000)):
        ps=range(lo,hi+1)
        m,i=min((2*w[2*k+b][1]-3*w[k][1],k) for k in ps)
        r,j=min((F(w[2*k+b][1],w[k][1]),k) for k in ps)
        assert m>0
        line=next(l for l in report.read_text().splitlines() if l.startswith(f'margin power {lo} {hi} {b} '))
        assert f'bad 0 [] eq 0 min {m} {i} ' in line and line.endswith(f'ratio {r} {j}')
        print('pass',lo,hi,b,m,i,r,j)
    assert [i for i in B if B[i][6+b]<=0]==([68] if b==0 else [])
def sign(h,j,c):
    # sign of h-c*j*log2(3), j may be negative
    if j<0:
        return -sign(-h,-j,c)
    if j==0:
        return (h>0)-(h<0)
    n=w[j][0]
    if h>=c*n:
        return 1
    if h<=c*(n-1):
        return -1
    return 1 if (1<<h)>3**(c*j) else -1
for c,d,p,num,last in [(3,1,226,4,104),(4,-1,262,28,218)]:
    bad=[j for j in range(1,200001) if sign(7*w[j][1],j,c)*d<0]
    assert (len(bad),bad[-1])==(num,last)
    for j in range(219,200001):
        assert d*sign(7*(w[j][1]-w[p][1]),j-p,c)>=(j!=p)
        assert d*(p*w[j][1]-j*w[p][1])>=0
    print('edge',c,len(bad),bad[-1],p,w[p])
# Independent prefix of the control stream (all first five parents use two words).
mask=(1<<64)-1
state=[2026122704]
for i in range(1,312):
    x=state[-1]
    state.append((6364136223846793005*(x^(x>>62))+i)&mask)
def word(i):
    u=(state[i]&0xffffffff80000000)|(state[i+1]&0x7fffffff)
    x=state[i+156]^(u>>1)^((u&1)*0xb5026f5aa96619e9)
    x^=(x>>29)&0x5555555555555555
    x^=(x<<17)&0x71d67fffeda60000
    x^=(x<<37)&0xfff7eee000000000
    return x^(x>>43)
for k in range(64,69):
    i=2*(k-64)
    n=w[k][0]
    x=(1<<(n-1))|1|(((word(i)+(word(i+1)<<64))% (1<<(n-2)))<<1)
    assert B[k][:6]==[a for y in (x,x*x,3*x*x) for a in (y.bit_length(),y.bit_count())]
print('control 68',x,B[68])
# Non-equal signed squared scores differ by at least 1/320000^2.
def rank(T,I,j):
    def key(k):
        n=T[k][j]
        assert n<=320000
        x=2*T[k][j+1]-n
        return (x*abs(x)<<60)//n
    return sorted(I,key=key)
def stats(T,I):
    f=len(I)//10
    u,x,y=[rank(T,I,j) for j in (0,2,4)]
    v=set(x[:f])
    z=set(y[:f])
    return [set(u[:f]),set(u[-f:])],[v,z,v&z]
def count(P,Q):
    return tuple(sum(k in q for k in P) for q in Q)
def amount(T,S):
    z=[len(S)]+[sum(T[k][i] for k in S) for i in (0,1,8,9,10,6,7)]
    return z+[2*v-z[1] for v in z[2:6]]
tails=blocks=triggers=0
for l in report.read_text().splitlines():
    r=l.split()
    if r[0]=='window':
        I=range(int(r[1]),int(r[2]))
        p,x=stats(A,I)
        q,y=stats(B,I)
        assert str(count(I,x))+' '+str(count(I,y))==l.split('base P,C ')[1]
    if r[0]=='tail':
        i=int(r[1])
        assert [ast.literal_eval(z) for z in re.findall(r'\([^)]*\)',l)]==[count(p[i],x),count(q[i],y),count(p[i],y)]
        tails+=1
    if r[0]=='blocks':
        P,Q=(p,x) if r[1]=='P' else (q,y)
        groups=[set() for _ in range(8)]
        for k in P[int(r[2])]:
            groups[((k-I.start+1)*8-1)//len(I)].add(k)
        assert [(len(g),)+count(g,Q) for g in groups]==ast.literal_eval(l[l.index('['):])
        blocks+=1
    if r[0]=='trigger':
        i,b,K=map(int,r[1:4])
        T=A if r[4]=='P' else B
        P,Q=stats(T,range(K,min(2*K,100001)))
        assert [ast.literal_eval(z) for z in re.findall(r'\[[^\]]*\]',l)]==[amount(T,P[i]&Q[b]),amount(T,P[i])]
        triggers+=1
assert (tails,blocks,triggers)==(24,8,4)
print('pass: 200001 rows, tails, blocks, triggers',tails,blocks,triggers)
