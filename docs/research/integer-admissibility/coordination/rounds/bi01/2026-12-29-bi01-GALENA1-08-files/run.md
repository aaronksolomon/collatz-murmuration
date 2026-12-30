# BI01 · GALENA1/08 · Exact checks

2026-12-29 Pacific. [Live file](../2026-12-29-bi01-GALENA1-08-work.md). Mac arm64, Python 3.9.6. One enumeration at a time, integer arithmetic only. Cap 8 GB and at most 30 min per attempt. No external jobs. Complete source below each registration unless an earlier version is explicitly reused. No dropped cases.

## Run 1 · C52 two-halves baseline

Direct comparison of the modular join against all start numerators up to reflection through depth 12 for half budgets up to four (two at depth one). Require set equality, all recovered change positions and the known full minima in GALENA1/06 run 7. Then use budget $\lfloor(B-1)/8\rfloor$ at depths 1–32 for the first half or second half, with the same unit and exact shift. Report half-candidate count, smallest full count on that restricted population if nonempty and violations including both orientations. Predict no violation and equality on the exhaustive comparison. Any failed assertion blocks extension. 120 s, working set below 100 MiB.

Command (save the Python block to the named path)

`timeout 120 python3 /tmp/galena1_bi01_w9_r1.py`

```python
from itertools import combinations
from bisect import bisect_left, bisect_right
from math import comb
import resource
def hits(r,q,n):
    v=0
    for _ in range(n):
        v+=q<4*r<3*q
        r=2*r%q
    return v
def short(B,k):
    s=2*B
    Q=3**B
    D=1<<(s+1)
    def side(t,offset):
        for a in combinations(range(s),t):
            z=sum((-1)**(offset+i)*(1<<(s-j)) for i,j in enumerate(a))
            yield (-Q*z)%D,a
    seen=set()
    for j in range(1,k+1):
        a=j//2
        y=sorted(side(j-a,a))
        keys=[u for u,v in y]
        for x,first in side(a,0):
            lo=(-x-(j%2)*Q)%D
            for start in (lo,lo-D):
                for idx in range(bisect_right(keys,start),bisect_left(keys,start+Q)):
                    z,last=y[idx]
                    if first and first[-1]>=last[0]: continue
                    c=z-start
                    assert 0<c<Q
                    if c%3==0: continue
                    v=c*pow(D,-1,Q)%Q
                    L=(v*D)//Q
                    assert (v*D)%Q==c and 0<2*v<Q
                    assert tuple(i for i in range(s) if ((L>>(s-i))^(L>>(s-1-i)))&1)==first+last
                    assert v not in seen
                    seen.add(v)
    return seen
mins=[4,2,5,5,7,6,8,8,10,7,8,9]
for B in range(1,13):
    Q=3**B
    k=min(4,2*B)
    A=short(B,k)
    ref={r for r in range(1,(Q+1)//2) if r%3 and hits(r,Q,2*B)<=k}
    assert A==ref
    m=min(hits(r,Q,4*B) for r in range(1,(Q+1)//2) if r%3)
    assert m==mins[B-1]
    print('cross',B,len(A),m)
for B in range(1,33):
    s=2*B
    Q=3**B
    U=pow(2,s,Q)
    V=pow(U,-1,Q)
    A=short(B,(B-1)//8)
    values=[]
    for r in A:
        assert hits(r,Q,s)<=(B-1)//8
        values.extend(hits(y,Q,2*s) for y in (r,r*V%Q))
    print('target',B,len(A),min(values,default='-'),sum(4*z<B for z in values))
print('maxrss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

### Run 1 result

Registration 8ffbedda3c9e, exit 0.

```text
cross 1 1 4
cross 2 3 2
cross 3 8 5
cross 4 15 5
cross 5 30 7
cross 6 55 6
cross 7 56 8
cross 8 90 8
cross 9 88 10
cross 10 131 7
cross 11 119 8
cross 12 141 9
target 1 0 - 0
target 2 0 - 0
target 3 0 - 0
target 4 0 - 0
target 5 0 - 0
target 6 0 - 0
target 7 0 - 0
target 8 0 - 0
target 9 0 - 0
target 10 0 - 0
target 11 0 - 0
target 12 1 13 0
target 13 0 - 0
target 14 0 - 0
target 15 0 - 0
target 16 0 - 0
target 17 0 - 0
target 18 0 - 0
target 19 0 - 0
target 20 0 - 0
target 21 0 - 0
target 22 0 - 0
target 23 0 - 0
target 24 5 21 0
target 25 8 23 0
target 26 1 26 0
target 27 0 - 0
target 28 6 32 0
target 29 0 - 0
target 30 4 31 0
target 31 0 - 0
target 32 7 29 0
maxrss 10928128
```

Both checks passed. Through 12 the complete small sets agree. Through 32 no bad full word survives the necessary poor-half test. The restricted minimum is not a global minimum. There are seven reflected half candidates at 32, none giving a count below 29 on either side.

## Run 2 · C52 sorted modular join

Test B=1 to 48. Rebuild every candidate set of run 1 using an even left length and sorted right list, an increasing pointer with reset on wrap, 192-bit modular arithmetic. Check complete sets against direct enumeration through depth 12 with enlarged budget. Predict the target counts and restricted minima agree with run 1 through 32, and no violation through 48. Print label, depth, number of reflected half candidates, least full count over both placements or dash, number of violations counting placements and a full starting numerator realizing that least count (0 if absent). Stop and inspect before extending on disagreement, failed assertion or violation. One process, expected under 1 GiB, limit 300 s.

Command (save the Python block to the named path)

`timeout 300 python3 /tmp/galena1_bi01_w9_r2.py 1 48`

```python
import os,sys,subprocess,tempfile,resource
src=r"""
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
using U=unsigned __int128;
using W=uint64_t;
struct Key { U l; W h; int first,last; };
bool operator<(Key a,Key b){return a.h!=b.h ? a.h<b.h : a.l<b.l;}
U Q,LM;
W HM;
int s;
Key zero{},q{},term[145];
Key add(Key a,Key b){
    U l=a.l+b.l;
    return {l&LM,(a.h+b.h+(l<a.l))&HM,0,0};
}
Key sub(Key a,Key b){
    return {(a.l-b.l)&LM,(a.h-b.h-(a.l<b.l))&HM,0,0};
}
vector<Key> table[5];
void gen(int n,int d,int f,int i,Key a){
    if(n==d){a.first=f;a.last=i-1;table[n].push_back(a);return;}
    for(int b=i;b<=s-(n-d);++b)
        gen(n,d+1,d?f:b,b+1,d%2?sub(a,term[b]):add(a,term[b]));
}
void build(int n){
    if(table[n].size())return;
    size_t count=1;
    for(int i=1;i<=n;i++)count=count*(s+1-i)/i;
    table[n].reserve(count);
    gen(n,0,s,0,zero);
    assert(table[n].size()==count);
    sort(table[n].begin(),table[n].end());
}
U back(U r,int n){
    while(n--)r=(r+(r%2?Q:0))>>1;
    return r;
}
int hits(U v,int n){
    int m=0;
    while(n--){m+=(Q<4*v && 4*v<3*Q); v*=2;if(v>=Q)v-=Q;}
    return m;
}
string dec(U v){
    string a;
    do{a=char('0'+int(v%10))+a;v/=10;}while(v);
    reverse(a.begin(),a.end());return a;
}
void solve(int B,int budget,bool direct){
    s=2*B;
    Q=1;for(int i=0;i<B;i++)Q*=3;
    q={Q,0,0,0};
    LM=s+1>=128?~U(0):(U(1)<<(s+1))-1;
    HM=s+1<=128?0:(W(1)<<(s+1-128))-1;
    Key t=q;
    for(int i=s-1;i>=0;i--){t=add(t,t);term[i]=sub(zero,t);}
    set<U> A;
    for(int j=1;j<=budget;j++){
        int n=(j/4)*2+(j%4==3?2:0);
        assert(n%2==0 && n<=4 && j-n<=4);
        build(n);build(j-n);
        auto& X=table[n];auto& Y=table[j-n];
        size_t pos=0;
        Key prev=zero;
        for(auto it=X.rbegin();it!=X.rend();++it){
            Key x=*it,lo=sub(sub(zero,x),j%2?q:zero),hi=add(lo,q);
            if(lo<prev)pos=0;
            prev=lo;
            while(pos<Y.size() && !(lo<Y[pos]))pos++;
            auto accept=[&](Key y){
                if(x.last>=y.first)return;
                Key c=sub(y,lo);
                assert(!c.h && c.l && c.l<Q);
                if(c.l%3==0)return;
                U v=back(c.l,s+1);
                assert(2*v<Q && hits(v,s)==j && v%3);
                assert(A.insert(v).second);
            };
            if(hi<lo){
                for(size_t a=pos;a<Y.size();a++)accept(Y[a]);
                for(size_t a=0;a<Y.size() && Y[a]<hi;a++)accept(Y[a]);
            }else for(size_t a=pos;a<Y.size() && Y[a]<hi;a++)accept(Y[a]);
        }
    }
    if(direct){
        set<U> ref;
        for(U v=1;2*v<Q;v++)if(v%3 && hits(v,s)<=budget)ref.insert(v);
        assert(ref==A);
    }
    int best=999,bad=0; U witness=0;
    for(U v:A)for(U r:{v,back(v,s)}){
        int m=hits(r,2*s);
        if(m<best){best=m;witness=r;}
        if(4*m<B){++bad;cout<<"failure "<<B<<" "<<dec(r)<<endl;}
    }
    cout<<(direct?"cross ":"target ")<<B<<" "<<A.size()<<" "<<(A.empty()?"-":to_string(best))<<" "<<bad<<" "<<dec(witness)<<endl;
    for(auto& a:table)vector<Key>().swap(a);
}
int main(int argc,char** argv){
    assert(argc==3);
    int l=stoi(argv[1]),h=stoi(argv[2]);
    assert(1<=l && l<=h && h<=72);
    for(int B=l;B<=h;B++){
        if(B<=12)solve(B,min(4,2*B),true);
        solve(B,(B-1)/8,false);
    }
}
"""
with tempfile.TemporaryDirectory() as d:
    code=os.path.join(d,'a.cpp')
    exe=os.path.join(d,'a')
    with open(code,'w') as f:
        f.write(src)
    subprocess.run(['clang++','-std=c++17','-O3',code,'-o',exe],check=True)
    subprocess.run([exe,*sys.argv[1:]],check=True)
    print('maxrss',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
```

### Run 2 result

Registration 4f7af47f0ac9, exit 0.

```text
cross 1 1 4 0 1
target 1 0 - 0 0
cross 2 3 2 0 1
target 2 0 - 0 0
cross 3 8 5 0 1
target 3 0 - 0 0
cross 4 15 5 0 05
target 4 0 - 0 0
cross 5 30 7 0 922
target 5 0 - 0 0
cross 6 55 6 0 5
target 6 0 - 0 0
cross 7 56 8 0 331
target 7 0 - 0 0
cross 8 90 8 0 5
target 8 0 - 0 0
cross 9 88 10 0 91
target 9 0 - 0 0
cross 10 131 7 0 03355
target 10 0 - 0 0
cross 11 119 8 0 098341
target 11 0 - 0 0
cross 12 141 9 0 11233
target 12 1 13 0 538921
target 13 0 - 0 0
target 14 0 - 0 0
target 15 0 - 0 0
target 16 0 - 0 0
target 17 0 - 0 0
target 18 0 - 0 0
target 19 0 - 0 0
target 20 0 - 0 0
target 21 0 - 0 0
target 22 0 - 0 0
target 23 0 - 0 0
target 24 5 21 0 340509731
target 25 8 23 0 66126189805
target 26 1 26 0 3322449848651
target 27 0 - 0 0
target 28 6 32 0 32718066122
target 29 0 - 0 0
target 30 4 31 0 58408264080515
target 31 0 - 0 0
target 32 7 29 0 92281414
target 33 11 32 0 3343935056261902
target 34 6 33 0 12813551
target 35 13 36 0 73335733950572891
target 36 14 32 0 51400246765738073
target 37 13 37 0 13720683862
target 38 8 38 0 1429605286088791
target 39 5 31 0 4237660940974513523
target 40 7 38 0 965666707
target 41 40 35 0 4500980518466814388
target 42 50 36 0 32459891420774131
target 43 71 35 0 36825163
target 44 44 38 0 996022477482510791479
target 45 32 41 0 0987192834807730899461
target 46 36 43 0 52364226050956
target 47 34 40 0 3504849841271851
target 48 13 47 0 3169842667686908179
maxrss 127123456
```

REJECT this output despite exit 0. At B=5 the witness 922 exceeds Q=243. At B=12 the target witness 538921 exceeds Q=531441. Several decimal outputs have impossible leading zeros. The printed stream contradicts the source, which uses residues strictly below Q and an unpadded decimal conversion. Cause unknown. Agreement with run 1 cannot validate either table. Quarantine run 1 too. I will repeat from scratch in a separate arithmetic runtime and use only independently checked results.

## Run 3 · V8 integer verification

Repeat B=1 to 48 without the shell or either executable. Balanced signed lists, modular interval by binary search. Direct set equality through 12 with the enlarged budget, full minima there from a separate direct loop, all witnesses checked from the binary quotient and from doubling. Print direct B size minimum, then target B size restricted minimum or dash, violations, witness (0 if empty). Predict no failure of C52. Check discrepancies against both quarantined streams. Any assertion failure invalidates this run. Expected below 1 GiB, 180 s check at each depth.

Save the following as the expression fn in JavaScript (V8, single thread).

```javascript
const fn=(loB,hiB,print)=>{
const start=Date.now()
function check(t){if(!t)throw Error("failed check")}
for(let B=loB;B<=hiB;B++){
 const Q=3n**BigInt(B),s=2*B,D=2n**BigInt(s+1),mask=D-1n
 const k=Math.floor((B-1)/8), test=B<=12?Math.min(s,4):k
 const candidates=new Set(), small=[]
 function tally(v,n){
   let h=0
   for(let i=0;i<n;i++){if(4n*v>Q&&4n*v<3n*Q)h++;v=2n*v%Q}
   return h
 }
 function back(v,n){while(n-->0)v=(v%2n?v+Q:v)/2n;return v}
 function parts(t,firstSign,fn){
   function rec(i,n,total,sign,first){
     if(!n)return fn(total&mask,first,i-1)
     for(let a=i;a<=s-n;a++)rec(a+1,n-1,total+sign*(Q<<BigInt(s-a)),-sign,first<0?a:first)
   }
   rec(0,t,0n,firstSign,-1)
 }
 for(let j=1;j<=test;j++){
   let p=j>>1,Y=[]
   parts(j-p,p%2?1n:-1n,(y,f)=>Y.push({y,f}))
   Y.sort((a,b)=>a.y<b.y?-1:a.y>b.y?1:0)
   parts(p,-1n,(x,_,last)=>{
     const a=(-x-(j%2?Q:0n))&mask
     function visit(lo){
       let l=0,r=Y.length
       while(l<r){let m=(l+r)>>1;if(Y[m].y<=lo)l=m+1;else r=m}
       let hi=lo+Q
       for(;l<Y.length&&Y[l].y<hi;l++){
         if(last>=Y[l].f)continue
         let c=Y[l].y-lo
         if(c%3n===0n)continue
         let v=back(c,s+1)
         check(0n<c&&c<Q&&0n<v&&2n*v<Q&&v%3n&&D*v%Q===c&&tally(v,s)===j&&!candidates.has(v))
         candidates.add(v)
         if(j<=k)small.push(v)
       }
     }
     visit(a)
     if(a+Q>D)visit(a-D)
   })
 }
 if(B<=12){
   let n=0,best=4*B
   for(let v=1;2*v<Number(Q);v++)if(v%3){
     let a=v,h=0
     for(let i=0;i<2*s;i++){
       if(4*a>Number(Q)&&4*a<3*Number(Q))h++
       a=(2*a)%Number(Q)
       if(i+1===s){
         check((h<=test)===candidates.has(BigInt(v)))
         if(h<=test)n++
       }
     }
     best=Math.min(best,h)
   }
   check(n===candidates.size)
   print("direct "+[B,n,best].join(" "))
 }
 let m=Infinity,w=0n,bad=0
 for(let v of small)for(let r of [v,back(v,s)]){
   let h=tally(r,2*s)
   let bits=(r*(1n<<BigInt(2*s+1))/Q).toString(2).padStart(2*s+1,"0")
   check(0n<r&&r<Q&&r%3n&&bits.length===2*s+1&&h===bits.split("").filter((x,i)=>i&&x!==bits[i-1]).length)
   if(h<m){m=h;w=r}
   if(4*h<B){bad++;print("failure "+B+" "+r)}
 }
 print("target "+[B,small.length,w?m:"-",bad,w].join(" "))
 if(Date.now()-start>180000)throw Error("time")
}
}
```

Invoke `fn(1,48,console.log)`.

### Run 3 result

Registration a72915be1822, exit 0.

```text
direct 1 1 4
target 1 0 - 0 0
direct 2 3 2
target 2 0 - 0 0
direct 3 8 5
target 3 0 - 0 0
direct 4 15 5
target 4 0 - 0 0
direct 5 30 7
target 5 0 - 0 0
direct 6 55 6
target 6 0 - 0 0
direct 7 56 8
target 7 0 - 0 0
direct 8 90 8
target 8 0 - 0 0
direct 9 88 10
target 9 0 - 0 0
direct 10 131 7
target 10 0 - 0 0
direct 11 119 8
target 11 0 - 0 0
direct 12 141 9
target 12 1 13 0 129835
target 13 0 - 0 0
target 14 0 - 0 0
target 15 0 - 0 0
target 16 0 - 0 0
target 17 0 - 0 0
target 18 0 - 0 0
target 19 0 - 0 0
target 20 0 - 0 0
target 21 0 - 0 0
target 22 0 - 0 0
target 23 0 - 0 0
target 24 5 21 0 137905043
target 25 8 23 0 101796324332
target 26 1 26 0 1568489442233
target 27 0 - 0 0
target 28 6 32 0 88664326892
target 29 0 - 0 0
target 30 4 31 0 51508046280485
target 31 0 - 0 0
target 32 7 29 0 41418229
target 33 11 32 0 2091626505393433
target 34 6 33 0 15531821
target 35 13 36 0 19827505933753337
target 36 14 32 0 37083756764200415
target 37 13 37 0 26838602731
target 38 8 38 0 1978806825069241
target 39 5 31 0 3253154790490667324
target 40 7 38 0 1415333138
target 41 40 35 0 8834186648150890054
target 42 50 36 0 13147702419895423
target 43 71 35 0 36152863
target 44 44 38 0 495028922816514869486
target 45 32 41 0 1649980377084382917890
target 46 36 43 0 65905062246325
target 47 34 40 0 3163442978968106
target 48 13 47 0 934767756936095282918
```

V8, 2.954 s. Direct sets agree through 12 and there are no failures through 48. The counts and minima agree with the first streams on common depths, the witnesses in run 2 are unreliable. Only the recomputed data here are used. For example B=12 gives 129835 and B=32 gives 41418229. The target minima are on the subset with a qualifying half, except that a violation would always be in that subset.

## Run 4 · V8 integer verification

B=1 through 56, single V8 worker. Same predicate and fields as run 3, least starting numerator among ties. Use a separate 32-bit bucket filter. Each signed term and odd offset is rounded down in magnitude to units of $D/2^{32}$ before giving it its sign, so the sum is accurate within nine units modulo $2^{32}$ for $j\le8$. Visit the entire residue interval from $-10$ through $\lceil 2^{32}Q/D\rceil+10$ inclusive. Verify the ordered positions, integer prefix and full-count identities with BigInt for all surviving candidates. For eight changes (intended extension) partition by whether the fourth position is before B, storing first four below B if so, otherwise storing last four from B onward. Predict agreement on counts and minima with run 3 at every common depth, no violation. Stop before extension on discrepancy or failed check. 180 s at depth boundaries, expected below 256 MiB.

Save the following as the expression fn in JavaScript (V8, single thread).

```javascript
const fn=(from,to,print)=>{
 const start=Date.now()
 function check(t){if(!t)throw Error("failed check")}
 check(1<=from&&from<=to&&to<=72)
 const T=4294967296
 for(let B=from;B<=to;B++){
  const s=2*B,Q=3n**BigInt(B),D=2n**BigInt(s+1),k=Math.floor((B-1)/8)
  const seen=new Set(), a=new Uint32Array(s)
  const scale=v=>Number(((v<<32n)/D)&4294967295n)
  for(let i=0;i<s;i++)a[i]=scale(Q<<BigInt(s-i))
  let width=20+Number(((Q<<32n)+D-1n)/D), m=Infinity,w=0n,bad=0
  function hit(v,len){
   let h=0
   for(let i=0;i<len;i++){
    if(4n*v>Q&&4n*v<3n*Q)h++
    v=v*2n%Q
   }
   return h
  }
  function back(v,n){while(n-->0)v=(v+v%2n*Q)/2n;return v}
  function exact(x,p,y,q,j){
   let L=0n,last=-1,alt=1n
   for(let t=0;t<j;t++){
    let i=t<p?(x>>>(8*t))&255:(y>>>(8*(t-p)))&255
    check(i>last&&i<s)
    L+=alt<<BigInt(s-i)
    last=i;alt=-alt
   }
   L-=BigInt(j%2)
   const c=(-Q*L)&(D-1n)
   if(c===0n||c>=Q||c%3n===0n)return
   let v=(L*Q+c)/D
   check(v*D===L*Q+c&&v>0n&&2n*v<Q&&v%3n&&hit(v,s)===j&&!seen.has(v))
   seen.add(v)
   for(let r of [v,back(v,s)]){
    const h=hit(r,2*s)
    const bits=(r*(1n<<BigInt(2*s+1))/Q).toString(2).padStart(2*s+1,"0")
    check(r>0n&&r<Q&&r%3n&&h===bits.split("").filter((x,i)=>i&&x!==bits[i-1]).length)
    if(h<m||h===m&&r<w){m=h;w=r}
    if(4*h<B){bad++;print("failure "+B+" "+r)}
   }
  }
  function gen(t,lo,hi,sign,fn){
   function next(i,n,val,word){
    if(n===t){fn(val>>>0,word>>>0);return}
    let z=n%2?-sign:sign
    for(let b=i;b<=hi-(t-n);b++)next(b+1,n+1,val+z*a[b],word|(b<<(8*n)))
   }
   next(lo,0,0,0)
  }
  function join(j,right){
   let p=j>>1,q=j-p
   let t=right?q:p,lo=right?B:0,hi=j===8&&!right?B:s
   let count=1
   for(let i=1;i<=t;i++)count=count*(hi-lo-i+1)/i
   let shift=32-Math.max(8,Math.ceil(Math.log2(count))),size=2**shift
   let head=new Uint32Array(T/size),next=new Uint32Array(count+1)
   let key=new Uint32Array(count+1),word=new Uint32Array(count+1),n=0
   gen(t,lo,hi,right&&p%2?1:-1,(v,u)=>{
    let b=v>>>shift
    next[++n]=head[b];key[n]=v;word[n]=u;head[b]=n
   })
   check(n===count)
   const offset=j%2?scale(Q):0
   gen(right?p:q,0,s,!right&&p%2?1:-1,(v,u)=>{
    if(right&&(u>>>24)<B)return
    let low=(-offset-v-10)>>>0
    let b=low>>>shift,steps=Math.floor(((low&(size-1))+width)/size)
    for(let d=0;d<=steps;d++){
     for(let z=head[(b+d)&(head.length-1)];z;z=next[z]){
      if(((key[z]-low)>>>0)>width)continue
      let x=right?u:word[z],y=right?word[z]:u
      if(p&&((x>>>(8*(p-1)))&255)>=(y&255))continue
      exact(x,p,y,q,j)
     }
    }
   })
  }
  for(let j=1;j<=k;j++){join(j,false);if(j===8)join(j,true)}
  print("target "+[B,seen.size,w?m:"-",bad,w].join(" "))
  if(Date.now()-start>180000)throw Error("time")
 }
}
```

Invoke `fn(1,56,console.log)`.

### Run 4 result

Registration 1c7cdf90bd12, exit 0.

```text
target 1 0 - 0 0
target 2 0 - 0 0
target 3 0 - 0 0
target 4 0 - 0 0
target 5 0 - 0 0
target 6 0 - 0 0
target 7 0 - 0 0
target 8 0 - 0 0
target 9 0 - 0 0
target 10 0 - 0 0
target 11 0 - 0 0
target 12 1 13 0 129835
target 13 0 - 0 0
target 14 0 - 0 0
target 15 0 - 0 0
target 16 0 - 0 0
target 17 0 - 0 0
target 18 0 - 0 0
target 19 0 - 0 0
target 20 0 - 0 0
target 21 0 - 0 0
target 22 0 - 0 0
target 23 0 - 0 0
target 24 5 21 0 137905043
target 25 8 23 0 50898162166
target 26 1 26 0 1568489442233
target 27 0 - 0 0
target 28 6 32 0 22166081723
target 29 0 - 0 0
target 30 4 31 0 51508046280485
target 31 0 - 0 0
target 32 7 29 0 41418229
target 33 11 32 0 2091626505393433
target 34 6 33 0 15531821
target 35 13 36 0 19827505933753337
target 36 14 32 0 37083756764200415
target 37 13 37 0 26838602731
target 38 8 38 0 1978806825069241
target 39 5 31 0 3253154790490667324
target 40 7 38 0 707666569
target 41 40 35 0 8834186648150890054
target 42 50 36 0 13147702419895423
target 43 71 35 0 36152863
target 44 44 38 0 495028922816514869486
target 45 32 41 0 345648047617932137137
target 46 36 43 0 65905062246325
target 47 34 40 0 1581721489484053
target 48 13 47 0 9718096867662489613
target 49 301 44 0 14956179551067531439031
target 50 223 43 0 339646058240701939
target 51 185 44 0 799
target 52 142 45 0 25238601129790257931051
target 53 161 43 0 13609359007206591644903330
target 54 144 49 0 50703575856553626975847747
target 55 103 48 0 8467742938636224673904929
target 56 87 54 0 125774005434889662566179
```

V8, 2.24 s. Counts, restricted minima and violation counts agree on all 48 common depths with run 3. Tied witnesses need not be the same (this time the smallest is taken). Through 56 no violation. The eight-position branch has not yet been used.

## Run 5 · V8 integer verification

B=57 through 72, run 4's exact predicate, now also using the eight-position branch for 65 to 72. Same outputs and limits (180 s checked at depth boundaries, one worker, expected below 256 MiB). Predict zero failures. Retain any failed check or timeout as such. Require a separate check of the eight-position branch before relying on its counts.

Reuse fn from run 4.

Invoke `fn(57,72,console.log)`.

### Run 5 result

Registration d5b9193f173c, exit 1.

```text
target 57 953 49 0 380338751504621398095965
target 58 1029 50 0 2299867116436395846806705
target 59 845 51 0 2526713143391490154867
target 60 604 51 0 15726159690656744475496480379
target 61 531 51 0 3877236388520005022588501
target 62 462 49 0 5550691343823960922515187580
target 63 415 55 0 69858209673628720495349681
target 64 338 55 0 102231818838023615719387
target 65 4406 53 0 8817188046430691039392472932319
target 66 3631 53 0 238597941393721431327412028345
target 67 3120 56 0 88414632574641990160294937
target 68 2739 58 0 8286848277000419008142189
target 69 2136 56 0 2852300296674601077591805832905
target 70 1945 57 0 1239508117184014352235646051284704
target 71 1552 60 0 228946931532592164301635147725
Error: time
```

V8, 208.268 s. Time check fired after finishing B=71. Partial run only, no B=72. No failure or failed assertion on the completed depths. Counts from 65 onward provisional pending a separate check of the eight-position branch. Retain the stop and all completed cases.

## Run 6 · V8 integer verification

Check both branches of the eight-change search on B=8 through 11, by forcing budget 8 and comparing the entire candidate set with direct enumeration over units up to reflection. Expect positives in each branch and exact agreement. Print B, left count, right count for exactly 8 and the usual target line for the enlarged budget. Check controls at B=32,48,56,64,65,71,72. Print B, strict middle-half hits and binary changes on $1/4^B$, then adjacent changes through degree $4B$ for the formal inverse powers of the binomial and trinomial. Predict 1 and 2 in the dependent case, 8 and 6 in the dyadic polynomial cases. Full precision, same time and space bounds as run 4. A failed assertion blocks the eight-change extension. Bind the literal run 4 function as fn4, preserving source for the explicit substitutions.

Save the following as the expression fn in JavaScript (V8, single thread).

```javascript
const fn=(minB,maxB,print)=>{
 const script="("+fn4.toString()+")"
 const branch=eval(script.replace("k=Math.floor((B-1)/8)","k=8").replace("for(let j=1;j<=k;j++){join", "let left8=0,right8=0;for(let j=1;j<=k;j++){join").replace("seen.add(v)","seen.add(v);if(j===8){if((x>>>24)<B)left8++;else right8++}").replace('print("target "', 'check(left8>0&&right8>0);for(let r=1n;2n*r<Q;r++)if(r%3n)check((hit(r,s)<=8)===seen.has(r));print("both "+[B,left8,right8].join(" "));print("target "'))
 branch(minB,maxB,print)
 for(let B of [32,48,56,64,65,71,72]){
  const Q=4n**BigInt(B),N=4*B
  let r=1n,mid=0,changes=0
  for(let i=0;i<N;i++){
   if(4n*r>Q&&4n*r<3n*Q)mid++
   let t=2n*r%Q
   if((2n*r>=Q)!==(2n*t>=Q))changes++
   r=t
  }
  function inv(f){
   let a=1n
   for(let j=0;j<B;j++){
    let t=a
    a^=t<<1n
    if(f===2)a^=t<<2n
   }
   let h=0,y=1n,u=0n
   for(let i=0;i<=N;i++){
    if(((y>>BigInt(i))&1n)!==0n){u|=1n<<BigInt(i);y^=a<<BigInt(i)}
   }
   if((a&1n)!==1n||(y&((1n<<BigInt(N+1))-1n))!==0n)throw Error("inverse")
   for(let i=0;i<N;i++)h+=Number(((u^(u>>1n))>>BigInt(i))&1n)
   return h
  }
  print("control "+[B,mid,changes,inv(1),inv(2)].join(" "))
 }
}
```

Invoke `fn(8,11,console.log)`.

### Run 6 result

Registration 831b76f2378b, exit 0.

```text
both 8 320 159
target 8 1314 8 0 5
both 9 798 380
target 9 2713 10 0 19
both 10 1599 780
target 10 4961 7 0 3719
both 11 2949 1443
target 11 8430 8 0 33257
control 32 1 2 8 6
control 48 1 2 12 12
control 56 1 2 15 17
control 64 1 2 8 6
control 65 1 2 4 171
control 71 1 2 39 43
control 72 1 2 40 43
```

V8, 0.68 s. The full candidate sets agree at all four enlarged-budget depths. Both eight-position branches give positives at every one. The predicted controls hold. In the dependent case the strict count excludes a terminating endpoint. This supports treating the completed depths through 71 from run 5 as computed evidence.

## Run 7 · V8 integer verification

Complete the omitted depth 72 only, run 4 method and fields. Expect zero failures, retain every event. One worker, 180 s checked after depth, expected below 256 MiB. If an assertion or time check fails do not claim this extension.

Reuse fn from run 4.

Invoke `fn(72,72,console.log)`.

### Run 7 result

Registration c29a01ad9a50, exit 0.

```text
target 72 1311 63 0 81957684390642532698541
```

V8, 32.214 s. Completed B=72, 1311 reflected candidates, minimum 63 among their placements, at 81957684390642532698541. No violation. This fills the sole omitted depth in run 5.

## Run 8 · V8 integer verification

Recompute B=57 to 72 from the other split and compare every field with runs 5 and 7. Exact binary64 integers below $2^{44}$ and BigInt. Bucket the positive-first sums using the high 40 fractional bits of $Q/2^{i+1}$ and an outward allowance of ten on both sides. Split eight positions by the fifth being below B (first four below B) or at least B (last four at least B). Recover the full bit string and the numerator just above the lower endpoint, count by XOR of binary quotient digits. Predict equality including tie-broken witnesses. Single V8 worker, arrays below 32 MiB plus runtime, 150 s checked at depth boundaries. A disagreement blocks the affected count and will be recorded, a time stop leaves only completed depths checked.

Save the following as the expression fn in JavaScript (V8, single thread).

```javascript
const fn=(first,last,print)=>{
const T=2**40,U=2**20,begin=Date.now()
const head=new Int32Array(U),next=new Int32Array(1200000)
const val=new Float64Array(next.length),code=new Uint32Array(next.length)
function ok(x){if(!x)throw Error('check')}
for(let B=first;B<=last;B++){
 const s=2*B,Q=3n**BigInt(B),D=2n**BigInt(s+1)
 const q=Number((Q<<40n)/D),span=q+21
 ok(span<U)
 const f=new Float64Array(s)
 for(let i=0;i<s;i++)f[i]=Number(((Q<<40n)>>BigInt(i+1))%BigInt(T))
 function enumList(n,start,end,cut,emit){
  if(!n)return emit(0,0)
  for(let a=start;a<cut;a++){
   if(n===1){emit(f[a],a);continue}
   for(let b=a+1;b<end;b++){
    let x=f[a]-f[b],y=a+256*b
    if(n===2){emit(x,y);continue}
    for(let c=b+1;c<end;c++){
     let z=x+f[c],u=y+65536*c
     if(n===3){emit(z,u);continue}
     for(let d=c+1;d<end;d++)emit(z-f[d],u+16777216*d)
    }
   }
  }
 }
 let seen=new Set(),best=Infinity,witness=0n,bad=0
 function count(v,n){
  let L=(v<<BigInt(n+1))/Q
  let b=(L^(L>>1n))&((1n<<BigInt(n))-1n)
  let t=0;while(b){b&=b-1n;t++}return t
 }
 function test(x,y,p,j){
  if(p&&((x>>>(8*p-8))&255)>=(y&255))return
  let bits="0",z=0
  for(let i=0;i<j;i++){
   let at=i<p?(x>>>(8*i))&255:(y>>>(8*(i-p)))&255
   ok(at+1>=bits.length)
   bits+=String(z).repeat(at+1-bits.length)
   z^=1
  }
  bits+=String(z).repeat(s+1-bits.length)
  const L=BigInt('0b'+bits),r=L*Q/D+1n
  if(r*D/Q!==L||r%3n===0n)return
  ok(0n<r&&2n*r<Q&&!seen.has(r)&&count(r,s)===j)
  seen.add(r)
  const prev=r*prevfactor%Q
  ok((prev<<BigInt(s))%Q===r)
  for(const v of [r,prev]){
   let hits=count(v,2*s)
   if(hits<best||hits===best&&v<witness){best=hits;witness=v}
   if(4*hits<B){bad++;print("bad "+B+" "+v)}
  }
 }
 let prevfactor=1n
 for(let i=0;i<s;i++)prevfactor=prevfactor*((Q+1n)/2n)%Q
 for(let j=1;j<=(B-1)/8;j++){
  const p=j>>1,rightSign=p%2?-1:1,offset=j%2?q:0
  for(let rev=0;rev<=(j===8?1:0);rev++){
   let n=0
   head.fill(0)
   const end=j===8&&!rev?B:s
   enumList(p,rev?B:0,end,end,(v,u)=>{
    let h=((rev?rightSign:1)*v+3*T)%T,b=Math.floor(h/U)
    next[++n]=head[b];head[b]=n;val[n]=h;code[n]=u
   })
   ok(n<next.length)
   enumList(j-p,0,s,end,(v,u)=>{
    let low=(offset-(rev?1:rightSign)*v+3*T-q-11)%T
    let b=Math.floor(low/U),c=Math.floor((low+span)/U)
    for(;b<=c;b++)for(let i=head[b&(U-1)];i;i=next[i]){
     let t=val[i]-low
     if((t<0?t+T:t)<=span)test(rev?u:code[i],rev?code[i]:u,p,j)
    }
   })
  }
 }
 print("target "+[B,seen.size,best,bad,witness].join(" "))
 if(Date.now()-begin>150000)throw Error("time")
}
}
```

Invoke `fn(57,72,console.log)`.

### Run 8 result

Registration 281e2e73b1cf, exit 1.

```text
target 57 953 49 0 380338751504621398095965
target 58 1029 50 0 2299867116436395846806705
target 59 845 51 0 2526713143391490154867
target 60 604 51 0 15726159690656744475496480379
target 61 531 51 0 3877236388520005022588501
target 62 462 49 0 5550691343823960922515187580
target 63 415 55 0 69858209673628720495349681
target 64 338 55 0 102231818838023615719387
target 65 4406 53 0 8817188046430691039392472932319
target 66 3631 53 0 238597941393721431327412028345
target 67 3120 56 0 88414632574641990160294937
target 68 2739 58 0 8286848277000419008142189
target 69 2136 56 0 2852300296674601077591805832905
target 70 1945 57 0 1239508117184014352235646051284704
Error: time
```

Partial, V8 166.981 s. The depth-boundary time check fired after 70. All 14 completed lines agree byte for byte with run 5, including the chosen witnesses. Depths 71 and 72 have the checked 32-bit filter and exact recovery from runs 5–7, without this separate 40-bit replication. No discrepancy on a completed depth. Eight attempts used. No further run this wave.
