# BI01 · GALENA1/07 · Exact checks

2026-12-29, Pacific. [Review](../2026-12-29-bi01-GALENA1-07-rev.md). Independent reader on a Mac, Python 3.9.6, standard library, integer or rational arithmetic only. Per attempt one process, 120 s wall, 8 GB cap, planned working set below 100 MiB. No search expansion or external jobs. Full source below each registration. Save its code block at the named path to reproduce. No cases dropped on failure.

## Run 1 · the two cubic orbits and the restricted box

Whole orders as in COBALT1/06 at 22:15. Compare [COBALT1’s run 2](../../fm01/2026-12-28-fm01-COBALT1-06-files/run.md). Root brackets have dyadic width $2^{-512}$. A sign test with unresolved bounds is a failure. Require correct residues, in-strip images and inverse checks at every orbit step. Predict strict modulus growth, 97 odd steps in 200 forward steps for $B-3$, 38 points in the projected window with $|c_2|\le40$, only 0 and 1 returning through step 60. The box uses the necessary difference bound and then exact filters. For $1+B$ predict strict growth for 40 steps in each direction at the corresponding two places. The latter is a same-system comparison. Report counts as found, including any discrepancy.

Command: `timeout 120 python3 /tmp/galena1_bi01_w8_r1.py`

```python
# Python 3.9+, cubic order coordinates (constant first).
import resource
D = 1 << 512
one = (1,0,0)
def comb(u,k,v): return tuple(a+k*b for a,b in zip(u,v))
def B(u):
    a,b,c = u
    return -d*c, a-h*c, b-g*c
def F(u):
    v = comb(comb(B(u),e,u),1,one) if u[0]%2 else u
    assert v[0] % d == 0
    c = -v[0]//d
    w = v[1]+h*c, v[2]+g*c, c
    assert B(w)==v
    return w
def P(x): return ((x+g*D)*x+h*D**2)*x+d*D**3
def root(left,right):
    a,b = left*D,right*D
    assert P(a)*P(b)<0
    while b-a>1:
        m = (a+b)//2
        if P(m)*P(a)<0: b=m
        else: a=m
    assert P(a)*P(b)<0
    return a
def bounds(u,x):
    a,b,c=u
    x2=[x*x,(x+1)**2]
    assert x*(x+1)>=0
    v=[b*x*D,b*(x+1)*D]
    w=[c*i for i in x2]
    return (a*D**2+min(v)+min(w),a*D**2+max(v)+max(w))
def sign(u,x):
    if not any(u): return 0
    l,r=bounds(u,x)
    assert l*r>0,(u,x)
    return 1 if l>0 else -1
def absolute(u,x):
    l,r=bounds(u,x)
    assert l*r>0
    return min(abs(l),abs(r)),max(abs(l),abs(r))
def strip(u):
    if e<0: return sign(u,b)>=0 and sign(comb(one,-1,u),b)>=0
    return sign(comb(one,1,u),b)>=0 and sign(comb(one,1,B(u)),b)>=0
def back(y):
    by=B(y)
    even = sign(comb(one,1,B(by)),b)>0 if e>0 else sign(comb(one,-1,by),b)>0
    if even: w=by
    else:
        u=comb(by,-1,one)
        m=g-e
        n=h-e*m
        rem=d-e*n
        assert abs(rem)==1
        q=comb(comb(B(B(u)),m,B(u)),n,u)
        w=tuple(-rem*i for i in q)
    assert F(w)==y and strip(w)
    return w
def path(u,n,x,reverse=False):
    assert strip(u)
    count=0
    start=u
    for _ in range(n):
        v = back(u) if reverse else F(u)
        assert strip(v)
        if not reverse: assert back(v)==u
        count+=(v if reverse else u)[0]%2
        assert absolute(v,x)[0]>absolute(u,x)[1]
        u=v
    a,c=absolute(u,x)
    assert a//D**2==c//D**2
    print(start,'back' if reverse else 'forward',n,'odd',count,'floor abs',a//D**2)
g,h,d,e = -4,0,2,-1
b,r,t=root(3,4),root(-1,0),root(0,1)
assert 2*t>D and abs(P(D))==D**3 and abs(d)==2
path((-3,1,0),200,r)
# A candidate satisfies |c1+(b+r)c2|<=2/3 and |value at r|<=1.
# b+r = 4-t. Use strict overbounds of one extra integer on each side.
count=0
cycles=[]
for j in range(-40,41):
    i0 = (j*(t-4*D))//D
    for i in range(i0-2,i0+3):
        a0 = -(bounds((0,i,j),r)[0]//D**2)
        for a in range(a0-2,a0+3):
            u=(a,i,j)
            if not strip(u): continue
            if sign(comb(u,1,one),r)<0 or sign(comb(u,-1,one),r)>0: continue
            count+=1
            v=u
            for k in range(1,61):
                v=F(v)
                if v==u:
                    cycles.append((u,k))
                    break
print('B candidates',count,'periodic',cycles)
g,h,d,e = 4,2,-2,1
b,r,t=root(-2,-1),root(-4,-3),root(0,1)
assert abs(P(-D))==D**3 and abs(d)==2
path((1,1,0),40,t)
path((1,1,0),40,r,True)
print('native ru_maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 1 result

Registration 829b9bfe1a84, exit 0.

```text
(-3, 1, 0) forward 200 odd 97 floor abs 33955594747638877004818708101815947286808223294161615622170
B candidates 38 periodic [((0, 0, 0), 1), ((1, 0, 0), 1)]
(1, 1, 0) forward 40 odd 20 floor abs 30040610014987213
(1, 1, 0) back 40 odd 16 floor abs 987758890118161
native ru_maxrss 10862592
```

All the predictions hold. The first line gives the floor of the absolute value at the negative root. For the second cubic the last two trajectory lines refer to the positive and far negative roots respectively. These are finite checks of the branch arithmetic. Infinite escape follows separately by inequalities.

## Run 2 · exact root counts for the corrected family

For $P_n$ of 06 at 22:22–25, $3\le n\le64$, count the roots with real part above $1/2$ and those inside the unit circle via signed polynomial remainders on the imaginary axis after two rational substitutions. The difference less one counts simultaneously contracting embeddings off the tiling root, as proved in the review. No approximate zeros. Abort on a nonconstant common factor, a failed half-plane control or parity check. Six known half-plane counts, including a conjugate pair on either side. Check the drift bracket $10^{-7}<\Delta_{12}<1.2\cdot10^{-7}$ by dyadic isolation and elementary log bounds. Predict one contracting pair at degrees 7 and 8 and none at the other degrees through 12 as corrected. Beyond that range test when the pair first persists, without fitting a cutoff to the data. Report every count. Additional prediction for the test, some pair at each degree 32 through 64.

Command: `timeout 120 python3 /tmp/galena1_bi01_w8_r2.py`

```python
from math import comb, gcd
from fractions import Fraction as F
import resource
def norm(a):
    while a and not a[-1]: a.pop()
    if not a: return []
    h=gcd(*a)
    return [v//h for v in a]
def negrem(a,b):
    # Multiply dividends only by POSITIVE scalars.
    while len(a)>=len(b):
        t=abs(b[-1])
        c=a[-1]*(1 if b[-1]>0 else -1)
        a=[t*v for v in a]
        for i,v in enumerate(b): a[len(a)-len(b)+i]-=c*v
        a=norm(a)
    return [-v for v in a]
def count_right(p):
    n=len(p)-1
    assert p[n]
    # i^(-n) P(i t), in ascending order
    u=norm([c*(1,0,-1,0)[(j-n)%4] for j,c in enumerate(p)])
    v=norm([c*(0,1,0,-1)[(j-n)%4] for j,c in enumerate(p)])
    seq=[u]
    while v:
        seq.append(v)
        u,v=v,negrem(u[:],v)
    assert len(seq[-1])==1
    def var(x):
        a=[f[-1]*x**(len(f)-1) for f in seq]
        return sum(s*t<0 for s,t in zip(a,a[1:]))
    r=n-var(1)+var(-1)
    assert 0<=r<=2*n and r%2==0
    return r//2
def transform(p,cayley):
    # z = (u-1)/(u+1), or z = (1+u)/2.
    n=len(p)-1
    a=[0]*(n+1)
    for j,c in enumerate(p):
        if not c: continue
        for i in range(j+1):
            if cayley:
                for k in range(n-j+1):
                    a[i+k]+=c*comb(j,i)*(-1)**(j-i)*comb(n-j,k)
            else:
                a[i]+=c*comb(j,i)*2**(n-j)
    return a
for a,r in [([-1,1],1),([1,1],0),([2,-3,1],2),([-2,1,1],1),([2,2,1],0),([2,-2,1],2)]:
    assert count_right(a)==r
print('six controls OK')
def drift12():
    l,h=F(2),F(3)
    for _ in range(90):
        t=(l+h)/2
        if (t-2)*t**11>2*(t-1): h=t
        else: l=t
    # x/(1+x) <= log(1+x) <= x
    a,b=[(t-2)**2/(4*(t-1)) for t in (l,h)]
    L=a/(2+2*a)
    H=b/2
    print('n=12 scaled drift bounds times 10^14',L*10**14//1,-((-H*10**14)//1))
    assert F(1,10**7)<L<H<F(12,10**8)
drift12()
pairs=[]
for n in range(3,65):
    p=[2,-2]+[0]*(n-3)+[-2,1]
    assert len(p)==n+1 and sum(p)==-1 and p[0]==2
    r=count_right(transform(p,False))
    d=count_right(transform(p,True))
    j=r-d-1
    assert j>=0 and j%2==0
    pairs.append(j//2)
    if n<=12: print('n, right, disk, both outside tiling (embeddings)',n,r,d,j)
print('contracting conjugate pairs in order n=3..64',*pairs)
print('no pair at',*[i+3 for i,m in enumerate(pairs) if not m])
print('native ru_maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 2 result

Registration 1776ef21b858, exit 0.

```text
six controls OK
n=12 scaled drift bounds times 10^14 11805605 11805609
n, right, disk, both outside tiling (embeddings) 3 2 1 0
n, right, disk, both outside tiling (embeddings) 4 2 1 0
n, right, disk, both outside tiling (embeddings) 5 2 1 0
n, right, disk, both outside tiling (embeddings) 6 2 1 0
n, right, disk, both outside tiling (embeddings) 7 4 1 2
n, right, disk, both outside tiling (embeddings) 8 4 1 2
n, right, disk, both outside tiling (embeddings) 9 4 3 0
n, right, disk, both outside tiling (embeddings) 10 4 3 0
n, right, disk, both outside tiling (embeddings) 11 4 3 0
n, right, disk, both outside tiling (embeddings) 12 4 3 0
contracting conjugate pairs in order n=3..64 0 0 0 0 1 1 0 0 0 0 1 1 1 1 1 0 1 1 1 1 1 1 2 2 1 1 1 1 2 2 2 2 1 1 2 2 2 2 2 2 3 2 2 2 2 2 3 3 3 3 2 2 3 3 3 3 3 3 3 3 3 3
no pair at 3 4 5 6 9 10 11 12 18
native ru_maxrss 12238848
```

Both predictions hold. There is a contracting pair at 7 and 8, again at 13 through 17, none at 18, and at least one at each degree 19 through 64. The last observation is finite here. The review supplies a separate argument from 65 on. The drift at degree 12 exceeds $10^{-7}$, although it rounds to that order of magnitude.

## Run 3 · independent fourth-root test and exact replays

Check B′ as a census of least heights. One Python driver running one native executable at a time, Apple clang++ 17 on arm64, integer arithmetic only. Budget 120 seconds including compilation and 8 GB memory. Read four coefficients from each line beginning `undecided ` of the tube4 section before the square-root section of [run3.out](../../fm01/2026-12-28-fm01-COBALT1-04-files/run3.out) at blob faa15b64d2441f1c7fbb41ce3b7903b0883d2700. No dependency on the authors’ branch code. Standard input is these four whitespace-separated decimal fields in order, one tuple per line. Recompute all such pasts. Then run independently at heights 100, 3000 and $10^7$ with a widened initial window. Measure throughput for the feasibility of a single repeat at the reported $10^{10}$ cutoff. No increase of the census domain.

Predict 1,587 replays all rejected, one returning minimum at each cutoff (1,1,1,1) of period five, no unresolved comparisons, counts at least 14, 387, 1272964 respectively. Rejection uses a sup norm lower bound in place of the exact complex radius and only after odd inverses. Count every candidate, stop or flag every ambiguity, retain any failed prediction. Options for a larger repeat depend on these results and the wall bound. Successful replays or a small census by themselves do not verify the full result.

Command (after writing the source to the given path and extracting the four fields as specified)

```sh
timeout 120 python3 /tmp/galena1_bi01_w8_r3.py 100 3000 10000000 < deferred.txt
```

```python
import math,sys,os,subprocess,tempfile
from pathlib import Path
import resource
src = r"""#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include "powers.h"
using L=long long;
using S=__int128;
using A=std::array<S,4>;
constexpr S R=S(1)<<52, p=P1>>68, q=P2>>68, r=P3>>68;
constexpr S pH=1+(P1>>108), qH=1+(P2>>108), rH=1+(P3>>108);
constexpr U top=U(1)<<127;
struct Counts {
  L seen=0, steps=0, cycle=0, cone=0, below=0, tube=0, open=0;
  int longest=0;
  void show() {
    assert(seen==cycle+cone+below+tube+open);
    std::printf("tested %lld steps %lld cycle %lld cone %lld below %lld tube %lld open %lld longest %d\n",
      seen,steps,cycle,cone,below,tube,open,longest);
    std::fflush(stdout);
  }
};
inline U distance0(U u) {return std::min(u,U(0)-u);}
inline S mag(S u){return u<0?-u:u;}
inline S pos(S u){return std::max(S(0),u);}
inline L lower(A v) {return L((R*(v[0]+1)+p*v[1]+q*v[2]+r*v[3])>>40);}
void trace(const A& start,Counts& ct) {
  ++ct.seen;
  U s0=lower(start);
  A v=start;
  int k=0;
  for (;;) {
    auto [a,b,c,d]=v;
    if (k==512 || a+b+c+d>=(S(1)<<85)) break;
    U w=(U(a)<<120)-P1*U(b)+P2*U(c)-P3*U(d)+(P2>>1);
    if (distance0(w)<=(U(1)<<88)) break;
    bool even=w<top;
    if(even) v={2*d,a,b,c};
    else {
      // (pi*y-1)/(1+pi) = (pi*y-1)(-1+pi-pi^2+pi^3)
      S u=2*d-1;
      v={-u+2*(a-b+c),u-a+2*(b-c),-u+a-b+2*c,u-a+b-c};
    }
    ++k; ++ct.steps;
    ct.longest=std::max(ct.longest,k);
    if(v==start) {
      ++ct.cycle;
      std::printf("return %lld %lld %lld %lld period %d\n",L(start[0]),L(start[1]),L(start[2]),L(start[3]),k);
      return;
    }
    if(even) continue;
    auto [f,g,h,j]=v;
    if(std::min(std::min(f,g),std::min(h,j))<0){++ct.cone;return;}
    U high=4096*(f+1)+g*pH+h*qH+j*rH;
    if(high<s0){++ct.below;return;}
    U re=(U(f)<<64)-U(h)*(P2>>56);
    U im=U(g)*(P1>>56)-U(j)*(P3>>56);
    U dist=std::max(distance0(re),distance0(im));
    U error=f+g+h+j;
    if(dist>error && 40*((dist-error)>>54)*s0 > (63*high<<10)){
      ++ct.tube;return;
    }
  }
  ++ct.open;
  if(ct.open<=10) std::printf("unresolved %lld %lld %lld %lld after %d\n",L(start[0]),L(start[1]),L(start[2]),L(start[3]),k);
}
int main(int argc,char **argv){
  assert(argc==2);
  L X=std::atoll(argv[1]);
  assert(0<X && X<=10000000000LL);
  Counts recheck;
  L A0,A1,A2,A3;
  while(std::scanf("%lld%lld%lld%lld",&A0,&A1,&A2,&A3)==4) {
    assert(std::min({A0,A1,A2,A3})>=0 && std::max({A0,A1,A2,A3})<=10000000000LL);
    trace({A0,A1,A2,A3},recheck);
  }
  if(recheck.seen){std::printf("replays ");recheck.show();}
  Counts ct;
  L last=L(((S(X)+4)*R)/(4*r));
  std::printf("X %lld d=0..%lld\n",X,last);
  for(L d=0;d<=last;++d){
    S bmid=q*d;
    L b0=L(pos(bmid-11*R/8+R-1)>>52), b1=L((bmid+11*R/8)>>52);
    for(L b=b0;b<=b1;++b) {
      S odd=b*p+d*r;
      S im=b*p-d*r;
      if(mag(im)>2*R) continue;
      S cmid4=b*r+2*d*p;
      L c0=L(pos(cmid4-3*R+4*R-1)>>54), c1=L((cmid4+3*R)>>54);
      for(L c=c0;c<=c1;++c) {
        S center=odd-q*c;
        if(center<0) continue;
        L a=2*L(center>>53)+1;
        S real=a*R-c*q, w=a*R-center;
        if(100*w < -51*R || 100*w>43*R || mag(real)>2*R) continue;
        if(10000*(real*real+im*im)>158*158*R*R) continue;
        if(a*R+odd+c*q>S(X)*R) continue;
        trace({a,b,c,d},ct);
      }
    }
    if(d && d%100000000==0){std::printf("through %lld ",d);ct.show();}
  }
  std::printf("complete ");ct.show();
  return ct.open || recheck.open || ct.cycle!=1 || recheck.cycle ? 2:0;
}
"""
with tempfile.TemporaryDirectory(prefix="galena8_") as tmp:
    folder=Path(tmp)
    hdr="using U=unsigned __int128;\n"
    for i in range(1,4):
        a=1<<(480+i)
        v=math.isqrt(math.isqrt(a))
        assert v**4<=a<(v+1)**4
        hdr+=f"constexpr U P{i}=(U({v>>64}ULL)<<64)|{v%(1<<64)}ULL;\n"
    print(hdr,flush=True)
    (folder/"powers.h").write_text(hdr)
    (folder/"past.cpp").write_text(src)
    exe=str(folder/"past")
    subprocess.run(["clang++","-std=c++17","-O3",str(folder/"past.cpp"),"-o",exe],check=True)
    for i,x in enumerate(sys.argv[1:]):
        subprocess.run([exe,x],stdin=None if i==0 else subprocess.DEVNULL,check=True)
    print("child maxrss",resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
```

### Run 3 result

Registration 63d8dd89b26e, exit 0.

```text
using U=unsigned __int128;
constexpr U P1=(U(85691403519881554ULL)<<64)|16036573105641784813ULL;
constexpr U P2=(U(101904826760412361ULL)<<64)|626839358907520381ULL;
constexpr U P3=(U(121185945036602069ULL)<<64)|16749816202232093311ULL;

replays tested 1587 steps 268228 cycle 0 cone 0 below 0 tube 1587 open 0 longest 270
X 100 d=0..15
return 1 1 1 1 period 5
complete tested 16 steps 223 cycle 1 cone 1 below 2 tube 12 open 0 longest 29
X 3000 d=0..446
return 1 1 1 1 period 5
complete tested 484 steps 7941 cycle 1 cone 1 below 82 tube 400 open 0 longest 79
X 10000000 d=0..1486509
return 1 1 1 1 period 5
complete tested 1629007 steps 27805325 cycle 1 cone 1 below 256747 tube 1372258 open 0 longest 178
child maxrss 85655552
```

The executable reported all 1,587 replays rejected by the transverse bound, no unresolved walk and only the five-cycle at each cutoff. The larger count is compatible with the deliberately wider filters. I will audit the printed constants and a small complete range separately before relying on this output. The combined compile and checks took under two seconds according to the execution tool.

## Run 4 · independent audit of run 3 output

V8 BigInt in the local orchestration runtime, no shell or remote service. Under 120 seconds, 8 GB, static arrays under 10 MiB. Evaluate the function below as `audit(rows,header)` with the same deferred tuples as run 3, each a single space-separated string, and the three printed 120-bit-scale constants from run 3 interpreted as high limb times $2^{64}$ plus low limb. Use bisection rather than nested integer square roots. Re-evaluate inverse signs without modular wrap, reconstruct candidates through 3000 by looping on the constant coefficient and three separate five-integer neighborhoods, and compare counts including rejections. The widened filters imply $|a-pb|,|a-p^3d|\le(0.51+\sqrt2\cdot1.58)/2$ and $|a-p^2c|\le1.58$ in the scaled coordinates up to negligible truncation error. Thus the neighborhoods suffice. Predict all three header values and both small count lines match, all 1,587 distinct inputs stop by the transverse bound, and only the five-cycle returns. A mismatch invalidates reliance on the affected output. Do not expand the search on the strength of a failed check.

```js
function audit(rows, header) {
  const report=[];
  const ok=(x)=>{if(!x)throw Error("failed invariant")};
  const max=(x,y)=>x>y?x:y, abs=x=>max(x,-x);
  function power(i) {
    let a=0n,b=1n<<122n,t=1n<<(480n+i);
    while(b-a>1n){let x=(a+b)>>1n;if(x**4n<=t)a=x;else b=x}
    ok(a**4n<=t && t<b**4n);
    return a;
  }
  const D=1n<<120n, R=1n<<52n, P=power(1n), Q=power(2n), T=power(3n);
  const [p,q,r]=[P,Q,T].map(x=>x>>68n);
  report.push("header agrees "+[P,Q,T].map((x,i)=>x===header[i]).join(" "));
  report.push("powers "+[P,Q,T].join(" "));
  const H=[P,Q,T].map(x=>1n+(x>>108n));
  function census(data) {
    let counts={tested:0,steps:0,cycle:0,cone:0,below:0,tube:0,open:0,longest:0},ret=[];
    for(const z of data){
      ++counts.tested;
      let [a,b,c,d]=z;
      const S=((a+1n)*R+b*p+c*q+d*r)>>40n;
      ok(S<1n<<46n);
      let k=0,stop="open";
      while(k<512 && a+b+c+d<1n<<85n) {
        const w=a*D-b*P+c*Q-d*T+(Q>>1n);
        ok(abs(w)<2n*D);
        if(abs(w)<=1n<<88n)break;
        if(w>0n) [a,b,c,d]=[2n*d,a,b,c];
        else {
          const f=2n*(a+c-b-d)+1n;
          [a,b,c,d]=[f,a-f,b-a+f,c-b+a-f]
        }
        ++k;
        if(a===z[0]&&b===z[1]&&c===z[2]&&d===z[3]){
          stop="cycle"; ret.push(z.join(",")+"@"+k); break;
        }
        if(w>0n) continue;
        if(a<0n||b<0n||c<0n||d<0n){stop="cone";break}
        const s=(a+1n)*4096n+b*H[0]+c*H[1]+d*H[2];
        if(s<S){stop="below";break}
        const A=(a<<64n)-c*(Q>>56n),C=b*(P>>56n)-d*(T>>56n);
        const small=x=>abs(BigInt.asIntN(128,x));
        const v=max(small(A),small(C))-(a+b+c+d);
        if(v>0n&&40n*(v>>54n)*S>63n*1024n*s){stop="tube";break}
      }
      counts[stop]++;counts.steps+=k;counts.longest=Math.max(counts.longest,k)
    }
    report.push(JSON.stringify(counts)+" returns "+ret.join(" "));
  }
  ok(rows.length===1587&&new Set(rows).size===1587);
  census(rows.map(x=>x.split(" ").map(BigInt)));
  const data=[];
  for(let a=1n;a<755n;a+=2n){
    // Each of b,c,d lies within two of a divided by the corresponding power.
    const m=a*R/p, n=a*R/q, t=a*R/r;
    for(let b=max(0n,m-2n);b<=m+2n;++b)
    for(let c=max(0n,n-2n);c<=n+2n;++c)
    for(let d=max(0n,t-2n);d<=t+2n;++d){
      const w=a*R-b*p+c*q-d*r, s=a*R+b*p+c*q+d*r;
      if(100n*w< -51n*R||100n*w>43n*R||s>3000n*R)continue;
      if(10000n*((a*R-c*q)**2n+(b*p-d*r)**2n)>158n**2n*R**2n)continue;
      data.push([a,b,c,d,s])
    }
  }
  for(const X of [100n,3000n])census(data.filter(z=>z[4]<=X*R).map(z=>z.slice(0,4)));
  return report.join("\n")
}
```

### Run 4 result

Registration 3c3c3acccdd1, exit 0.

```text
header agrees true true true
powers 1580727390048228883792942592411076077 1879812259125035246445576347481445757 2235486113420830684272311416439986815
{"tested":1587,"steps":268228,"cycle":0,"cone":0,"below":0,"tube":1587,"open":0,"longest":270} returns
{"tested":16,"steps":223,"cycle":1,"cone":1,"below":2,"tube":12,"open":0,"longest":29} returns 1,1,1,1@5
{"tested":484,"steps":7941,"cycle":1,"cone":1,"below":82,"tube":400,"open":0,"longest":79} returns 1,1,1,1@5
```

V8 completed normally. The three comparisons returned true. The three count lines, step counts and indicated returns match run 3. All 1,587 distinct deferred starts were again rejected by the transverse inequality.

## Run 5 · independent repeat at the original fourth-root cutoff

Same driver and exact C++ checker as run 3 above, unmodified, no replays on stdin. This is a separate bounded verification of the published result of COBALT1/04 §1.3 as extended in 06 line 43. One process doing the enumeration, 1,500 seconds wall including compilation, 8 GB, working set estimated below 100 MiB. This replaces the 120-second default for this run. Run 3 including compilation and the $10^7$ check finished within 1.5 s, and run 4 matched both small cutoffs and all the previously deferred cases. No larger height attempted.

Command

```sh
timeout 1500 python3 /tmp/galena1_bi01_w8_r3.py 10000000000 < /dev/null
```

**Precommitted test.** Every possible global minimum of a full native strip past at $s_0\le10^{10}$, relaxing the two initial windows as in run 3. Predict between 1.60 and 1.66 billion candidates and exactly one return at $(1,1,1,1)$ in five steps. Expect no unresolved branch, size or step stop. A false count prediction must be reported but does not decide coverage. A single unresolved path or failure to finish leaves this verification of the full census open. Stop without crediting a partial range as complete. Retain all progress lines, exit code, return and open counts. No dependency on agreement with the original number of candidates under its narrower windows.

### Run 5 result

Registration c3ebb99f2326, exit 1.

```text
using U=unsigned __int128;
constexpr U P1=(U(85691403519881554ULL)<<64)|16036573105641784813ULL;
constexpr U P2=(U(101904826760412361ULL)<<64)|626839358907520381ULL;
constexpr U P3=(U(121185945036602069ULL)<<64)|16749816202232093311ULL;

X 10000000000 d=0..1486508894
return 1 1 1 1 period 5
through 100000000 tested 109587059 steps 1870611202 cycle 1 cone 1 below 17268552 tube 92318505 open 0 longest 222
unresolved 189997057 159767845 134348208 112972926 after 8
through 200000000 tested 219174209 steps 3741238741 cycle 1 cone 1 below 34537391 tube 184636815 open 1 longest 222
unresolved 393598297 330975397 278316025 234034948 after 12
unresolved 427615909 359580685 302370109 254261941 after 7
unresolved 464573569 390658249 328503121 276237097 after 2
through 300000000 tested 328761191 steps 5611866223 cycle 1 cone 1 below 51806262 tube 276954923 open 4 longest 225
through 400000000 tested 438348253 steps 7482497027 cycle 1 cone 1 below 69073702 tube 369274545 open 4 longest 263
through 500000000 tested 547935253 steps 9353129793 cycle 1 cone 1 below 86341361 tube 461593886 open 4 longest 263
through 600000000 tested 657522344 steps 11223768697 cycle 1 cone 1 below 103608832 tube 553913506 open 4 longest 263
unresolved 1146777279 964320903 810893991 681877850 after 7
through 700000000 tested 767109339 steps 13094386282 cycle 1 cone 1 below 120877380 tube 646231952 open 5 longest 263
through 800000000 tested 876696609 steps 14965046231 cycle 1 cone 1 below 138145633 tube 738550969 open 5 longest 263
through 900000000 tested 986283716 steps 16835648629 cycle 1 cone 1 below 155413306 tube 830870403 open 5 longest 263
through 1000000000 tested 1095870746 steps 18706311914 cycle 1 cone 1 below 172681206 tube 923189533 open 5 longest 263
unresolved 1751517497 1472844785 1238509900 1041458535 after 7
unresolved 1766825861 1485717533 1249334548 1050560943 after 4
through 1100000000 tested 1205457800 steps 20576917434 cycle 1 cone 1 below 189950275 tube 1015507516 open 7 longest 263
through 1200000000 tested 1315044943 steps 22447569596 cycle 1 cone 1 below 207218248 tube 1107826686 open 7 longest 263
through 1300000000 tested 1424632007 steps 24318182405 cycle 1 cone 1 below 224485355 tube 1200146643 open 7 longest 270
unresolved 2243284789 1886370138 1586241887 1333865116 after 11
unresolved 2260041379 1900460694 1598090585 1343828644 after 7
through 1400000000 tested 1534219109 steps 26188861871 cycle 1 cone 1 below 241752092 tube 1292467006 open 9 longest 270
complete tested 1629021791 steps 27807129163 cycle 1 cone 1 below 256691141 tube 1372330639 open 9 longest 270
Traceback (most recent call last):
  File "/tmp/galena1_bi01_w8_r3.py", line 124, in <module>
    subprocess.run([exe,x],stdin=None if i==0 else subprocess.DEVNULL,check=True)
  File "/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/subprocess.py", line 528, in run
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['/var/folders/rn/6vvb1zdx0z59xqgkpcy8_fx00000gq/T/galena8_i1uzi7s5/past', '10000000000']' returned non-zero exit status 2.
```

The enumeration reached its end with one period-five return and nine open cases. The prediction on the candidate count holds. The prediction of zero guard stops fails. As designed, the native program returned 2 when it saw unresolved starts, so the Python wrapper exited 1. The nine starts were all printed (the print cap was ten). This run alone does not finish the check. A separate exact test will address the residual list.

## Run 6 · all nine open cases of run 5

V8 BigInt, call the function below on the printed output of run 5 (including the header). Same local limits as run 4, 120 s and 8 GB. Every printed unresolved tuple, no sampling. Re-isolate the three powers at 256 fractional bits. Check the header, an enlarged sanity window, the first visit to the 120-bit guard, the distance from the cut at the reported index, and whether an inverse leaves the cone or falls strictly below the starting height, with both height bounds directed. Stop after at most 512 steps per row. Output constant coefficient, window check, reported depth, first guard depth, cut distance below $2^{-31}$, exit and inverse depth.

**Prediction.** Header agrees, all nine are in the sanity window, first guard depths match and all nine subsequently fall below their starting heights or leave the cone. At reported depths $\le12$, ambiguous comparison means very near the common endpoint, forcing the backward itinerary toward the odd fixed point and a long string of odd inverses. Even a single inconsistent tuple would require examining the execution evidence before claiming confirmation.

```js
function verify(log) {
    const I=1n<<256n;
    function power(j){
        let low=I, high=2n*I;
        while(high-low>1n){
            const t=(low+high)>>1n;
            if((t*t)**2n < 2n**j*I**4n)low=t;else high=t
        }
        return low;
    }
    const P=power(1n),Q=power(2n),T=power(3n);
    const F=[P,Q,T].map(x=>x>>136n);
    const header=Array.from(log.matchAll(/U\((\d+)ULL\)<<64\)\|(\d+)ULL/g),
         x=>(BigInt(x[1])<<64n)+BigInt(x[2]));
    const headerOK=header.length===3&&header.every((x,j)=>x===F[j]);
    const out=['header '+headerOK];
    const indices=[];
    for(const row of log.split('\n')){
        if(!row.startsWith("unresolved ")) continue;
        const words=row.split(' ');
        let [a,b,c,d]=words.slice(1,5).map(BigInt);
        const k=Number(words[6]),input=[a,b,c,d];
        indices.push(k);
        const s=a*I+b*P+c*Q+d*T,w=a*I-b*P+c*Q-d*T;
        let window= -52n*I < 100n*w && 100n*w < 44n*I &&
          25n*((a*I-c*Q)**2n+(b*P-d*T)**2n)<64n*I*I && s<10000000001n*I;
        let first=-1,small=false,status='open',j=0;
        for(;j<512;j++){
            const e=a+b+c+d+2n;
            const V=(a*I-b*P+c*Q-d*T)+(Q>>1n);
            const A=(a<<120n)-b*F[0]+c*F[1]-d*F[2]+(F[1]>>1n);
            if(first<0&& -(2n**88n)<=A && A<=2n**88n)first=j;
            if(j===k)small= V-e>-(I>>31n) && V+e<(I>>31n);
            if(-e<=V&&V<=e){status="sign"; break}
            if (V>0n) [a,b,c,d]=[2n*d,a,b,c];
            else {
                let h=2n*(a-b+c-d)+1n;
                [a,b,c,d]=[h,a-h,b-a+h,c-b+a-h]
            }
            if(a<0n||b<0n||c<0n||d<0n){status='cone';break}
            if(a*I+b*(P+1n)+c*(Q+1n)+d*(T+1n)<s){status="lower";break}
            if(input.every((y,l)=>[a,b,c,d][l]===y)){status="return";break}
        }
        out.push([input[0],window,k,first,small,status,j+1].join(" "))
    }
    out.push("printed "+indices.length+" distinct depths "+[...new Set(indices)].join(","));
    return out.join("\n");
}
```

### Run 6 result

Registration 83f134678aa8, exit 0.

```text
header true
189997057 true 8 8 true lower 12
393598297 true 12 12 true lower 16
427615909 true 7 7 true lower 11
464573569 true 2 2 true lower 6
1146777279 true 7 7 true lower 8
1751517497 true 7 7 true lower 11
1766825861 true 4 4 true lower 8
2243284789 true 11 11 true lower 15
2260041379 true 7 7 true lower 12
printed 9 distinct depths 8,12,7,2,4,11
```

All nine passed both domain and depth checks. Each inverse walk hit a strictly smaller positive height, at depths 12, 16, 11, 6, 8, 11, 8, 15 and 12 respectively. This discharges all nine opens in run 5. It excludes these starts as global minima, without deciding the entire past of each start in isolation. No execution is running.
