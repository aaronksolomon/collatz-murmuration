# BI01 · GALENA1/03 · Independent checks

## Run 1 · registered before execution, 2026-12-23 Pacific

Function field, specific pair, pointwise certificate. Inputs at [8f62734f](https://github.com/aaronksolomon/Collatz_Project/commit/8f62734f01df269a38af8fdfa4281f0061ca3e4b) are the exact rows of [COPPER1/03 §2](../2026-12-20-bi01-COPPER1-03-work.md) and the rational weights of [run4.out](../2026-12-20-bi01-COPPER1-03-files/run4.out). No peer code or floating-point data. Reconstruct both substitutions by polynomial division. Check all ten rows, twenty inclusions, seven coordinates per case, minimum, equality seed and strict numeric bounds. Compare the counts of exact, rational and tight witnesses to the written proof. A failed assertion requires investigation. Control checks for other bases follow separately.

One local V8 isolate, no network or dependencies. Command `(fn)(paper,output)` via functions.exec using the two UTF-8 file contents as arguments, BigInt throughout the field and root comparisons. Time guard 20 s, single small table, largest power comparison under one million bits, live data below 100 MB. Output at completion, one sign string per nonidentity edge, in digit order, 1 positive and 0 exact equality.

```javascript
(paper,output)=>{
const start=Date.now(), guard=b=>{if(!b)throw Error('failed')};
// Decode actual rows. A = 32 times a row. Work modulo z^3-z-2.
const Y=new Map();
for(let line of paper.split('\n')){
 const m=line.match(/^\| (.+?) \| \((.+?) \|$/);
 if(!m||!m[2].includes(' · '))continue;
 let a=Array.from(line.replaceAll('−','-').matchAll(/\((-?\d+),(-?\d+),(-?\d+)\)\/(\d+)/g),
   t=>t.slice(1,4).map(x=>BigInt(x)*(32n/BigInt(t[4]))));
 guard(a.length===7);Y.set(m[1].includes('empty')?'':m[1],a);
}
guard(Y.size===10);
const add=(a,b)=>a.map((x,i)=>x+b[i]),sc=(a,n)=>a.map(x=>x*n);
const z=([a,b,c])=>[2n*c,a+c,b];
const eq=(a,b)=>a.every((x,i)=>x===b[i]),diff=(a,b)=>add(a,sc(b,-1n));
const D=10n**20n,l=152137970680456756960n;
const f=x=>x**3n-x*D*D-2n*D**3n;
guard(f(l)<0n&&f(l+1n)>0n);
function sign([a,b,c]){
 if(!a&&!b&&!c)return 0;
 let lo=a*D*D+b*D*(l+(b<0n?1n:0n))+c*(l+(c<0n?1n:0n))**2n;
 let hi=a*D*D+b*D*(l+(b>0n?1n:0n))+c*(l+(c>0n?1n:0n))**2n;
 guard(lo>0n||hi<0n);return lo>0n?1:-1
}
guard(1000n*D**4n>186n*(l+1n)**4n && l**10000n>D**10000n*2n**6053n);
const unit=[32n,0n,0n], m=diff(z(z(unit)),unit),u=[sc(unit,0n),unit,unit,z(unit),z(unit),m,m];
guard(u.every((v,i)=>eq(v,Y.get('')[i])&&sign(diff(z(unit),v))>=0));
function sub(c,b){
 let r=0,a=0;
 for(let i=0;i<3;i++)if(c&(1<<i))r^=1<<(2*i+b);
 for(let i=2;i>=0;i--)if(r&(8<<i)){r^=11<<i;a|=1<<i}
 return [r,a].filter(Boolean)
}
const image=(y,b)=>y.map((_,j)=>sub(j+1,b).map(c=>y[c-1]).reduce(add));
let identical=0, rational=0, tight=0, stats=[], minimizers=[];
for(const [w,y] of Y){
 let h=sign(diff(z(z(y[1])),unit));guard(h>=0);if(!h)minimizers.push(w);
 for(const b of [0,1]){
  guard(Date.now()-start<20000);
  let A=image(y,b),W=w+b;
  if(W==='0'||Y.has(W)){
   const row=Y.get(W==='0'?'':W);
   guard(row.every((a,i)=>eq(z(a),A[i])));identical++;continue
  }
  let v;
  if(['111','1000','10010'].includes(W)){
   let e=W==='111'?2:3,B=Y.get(W==='10010'?'10':'');
   v=B.map((a,i)=>{
     let s=diff(A[i],z(a));for(let j=1;j<e;j++)s=z(s);
     return diff(s,diff(Y.get('1')[i],a))
   });tight++
  }else{
   let L=output.split('\n').find(t=>t.startsWith(w+' ')&&t.includes('b='+b+': weights {'));
   let a=Array.from(L.matchAll(/'([-01]+)': '(\d+)\/(\d+)'/g),t=>[Y.get(t[1]==='-'?'':t[1]),BigInt(t[2]),BigInt(t[3])]);
   let den=a.reduce((d,t)=>d*t[2],1n);
   guard(a.length&&a.every(t=>t[1]>0n&&t[2]>0n)&&a.reduce((s,t)=>s+den/t[2]*t[1],0n)===den);
   v=A.map((p,i)=>a.reduce((r,[y,n,d])=>diff(r,sc(z(y[i]),n*(den/d))),sc(p,den)));
   rational++
  }
  let signs=v.map(sign);guard(!signs.includes(-1));stats.push([W,signs.join('')])
 }
}
guard(eq(z(z(Y.get('11')[1])),unit));
let digits=[2];for(let j=0;j<2;j++)digits=digits.flatMap(c=>sub(c,1));
return {identical,rational,tight,stats,minimizers,digits}
}
```

**Outcome 1.** Passed. The seven rational and three algebraic tests have the following sign patterns. All other images are exact rows, including the fixed starting row.

```text
{"identical":10,"rational":7,"tight":3,"stats":[["111","0001111"],["1000","0001100"],["1011","1111111"],["1100","1111111"],["1101","1111111"],["10010","0100100"],["10011","1111111"],["10101","1111111"],["101000","1111111"],["101001","1111111"]],"minimizers":["11"],"digits":[1,1,2]}
```

## Run 2 · registered before execution

Function field. Classify all 60 monic $h$ over $\mathbb F_2$ of degrees 2–5, encoded by coefficient bits. Different representation from the submitted primal certificates. For the proposed 40 power bases try a finite collection of integer **rows**, starting at scaled total weight and pushing backward under each substitution. Keep a rounded-down and capped row unless an earlier one lies below it coordinatewise. Check every transition again without rounding and require the $x$ coordinate at least $25/36$ of the scale. A failure to close is undecided. Also test $6/5>2^{263/1000}$ exactly.

For controls test growth along $2^j$ or, for 30, the initial 1 followed by $j$ copies of 01. For each return the first degree, period and onset found by a recurrence test against at least $2^{\deg h}-1$ successive vanishing differences, plus twelve initial counts. Check boundedness of the clocks separately by identities when the sampled family differs. Code forms monomial images by successive multiplication by $x$ and XOR. All entries in the first 45 steps are bounded by $2^{44}$ for single steps. For 30 the 01 iteration is evaluated on all digits, so check separately that no entry exceeds the exact integer range. Any overflow invalidates that test.

One V8 isolate, exact integer arithmetic, no external dependencies. Invoke `(fn)()` on the source below. Time guards 135/165 s, max 4,002 rows per attempt of length at most 32, working storage under 200 MB. A run ending on a guard or failed check counts as incomplete. Single output with controls, accepted [base, scale, cap multiplier, row count, minimum] and undecided bases.

```javascript
()=>{
const start=Date.now(), guard=b=>{if(!b)throw Error('failed')};
function maps(h){
 const D=h.toString(2).length-1,m=1<<D;
 const rem=[],quo=[];
 for(let i=0;i<2*D;i++){
   let r=i?2*rem[i-1]:1,a=i?2*quo[i-1]:0;
   if(r>=m){r^=h;a^=1}
   rem.push(r);quo.push(a);
 }
 return [0,1].map(b=>Array.from({length:m},(_,c)=>{
   let r=0,a=0;
   for(let i=0;i<D;i++)if(c>>i&1){r^=rem[2*i+b];a^=quo[2*i+b]}
   return [r,a]
 }))
}
const clock=[4,5,8,9,15,16,17,32,33,51],slow=[6,7,18,19,20,21,22,23,24,30];
let controls=[],power=[],left=[];
for(let h=4;h<=63;h++){
 const A=maps(h),m=A[0].length;
 const act=(v,b)=>A[b].map(([r,a])=>v[r]+v[a]);
 const one=Array(m).fill(1);one[0]=0;
 if(clock.includes(h)||slow.includes(h)){
  let w=h===30?[1,0]:[0],v=one,seq=[];
  for(let j=0;j<45;j++){seq.push(v[2]);for(let b of w){v=act(v,b);guard(v.every(Number.isSafeInteger))}}
  let fit=null;
  outer:for(let d=0;d<=2;d++)for(let p=1;p<=3;p++)for(let i=0;i<=6;i++){
   let z=seq.slice(i);
   for(let j=0;j<=d;j++)z=z.slice(p).map((t,k)=>t-z[k]);
   if(z.length>=m-1&&z.slice(0,m-1).every(t=>t===0)){fit=[d,p,i];break outer}
  }
  controls.push([h,fit,seq.slice(0,12)]);continue
 }
 let ok=false;
 for(let [scale,cap] of [[36,2],[360,3],[3600,5]]){
  let Q=[one.map(t=>scale*t)],min=scale,fail=false;
  for(let i=0;i<Q.length&&!fail;i++){
   if(Q.length>4000||Date.now()-start>135000){fail=true;break}
   for(let b of [0,1]){
    const f=act(Q[i],b).map(t=>Math.min(scale*cap,Math.floor(5*t/6)));
    if(f[2]*36<25*scale){fail=true;break}
    let closed=false;
    rows:for(let v of Q){
     for(let j=1;j<m;j++)if(v[j]>f[j])continue rows;
     closed=true;break
    }
    if(!closed){Q.push(f);min=Math.min(min,f[2])}
   }
  }
  if(!fail){
   for(let v of Q)for(let b of [0,1]){
    let a=act(v,b);guard(Q.some(y=>y.every((u,j)=>6*u<=5*a[j])))
   }
   power.push([h,scale,cap,Q.length,min]);ok=true;break
  }
 }
 if(!ok)left.push(h);
 guard(Date.now()-start<165000)
}
guard(6n**1000n>5n**1000n*2n**263n);
return {controls,power,left}
}
```

**Outcome 2.** All 40 proposed power bases closed and passed the independent unrounded edge check. No guard failed. A null in the control column means the chosen powers-of-two trial did not give a slow recurrence for that clock. The review supplies its bounded family.

```text
controls
[4,[0,1,0],[1,1,1,1,1,1,1,1,1,1,1,1]]
[5,[0,1,1],[1,2,2,2,2,2,2,2,2,2,2,2]]
[6,[1,1,0],[1,2,3,4,5,6,7,8,9,10,11,12]]
[7,[1,1,0],[1,2,3,4,5,6,7,8,9,10,11,12]]
[8,[0,1,0],[1,1,1,1,1,1,1,1,1,1,1,1]]
[9,null,[1,1,2,2,4,4,8,8,16,16,32,32]]
[15,[0,1,2],[1,1,2,2,2,2,2,2,2,2,2,2]]
[16,[0,1,0],[1,1,1,1,1,1,1,1,1,1,1,1]]
[17,[0,1,2],[1,1,2,2,2,2,2,2,2,2,2,2]]
[18,[1,2,0],[1,1,2,2,3,3,4,4,5,5,6,6]]
[19,[1,2,0],[1,1,2,2,3,3,4,4,5,5,6,6]]
[20,[1,1,1],[1,1,2,3,4,5,6,7,8,9,10,11]]
[21,[1,1,1],[1,1,2,3,4,5,6,7,8,9,10,11]]
[22,[1,3,0],[1,1,2,3,3,4,5,5,6,7,7,8]]
[23,[1,3,0],[1,1,2,3,3,4,5,5,6,7,7,8]]
[24,[2,2,4],[1,1,2,3,5,8,12,16,21,26,32,38]]
[30,[1,1,0],[1,2,3,4,5,6,7,8,9,10,11,12]]
[32,[0,1,0],[1,1,1,1,1,1,1,1,1,1,1,1]]
[33,null,[1,1,1,2,4,4,4,8,16,16,16,32]]
[51,[0,1,3],[1,1,1,2,2,2,2,2,2,2,2,2]]
power
[10,36,2,47,30]
[11,36,2,26,30]
[12,36,2,28,30]
[13,36,2,15,30]
[14,36,2,30,30]
[25,36,2,16,30]
[26,36,2,30,30]
[27,36,2,16,30]
[28,36,2,31,30]
[29,36,2,15,30]
[31,36,2,17,30]
[34,36,2,96,25]
[35,360,3,104,250]
[36,36,2,30,25]
[37,36,2,15,25]
[38,36,2,31,25]
[39,36,2,15,25]
[40,36,2,77,25]
[41,36,2,28,25]
[42,36,2,61,25]
[43,36,2,28,25]
[44,36,2,30,25]
[45,36,2,15,25]
[46,36,2,31,25]
[47,36,2,15,25]
[48,36,2,32,25]
[49,36,2,15,25]
[50,36,2,31,25]
[52,36,2,30,25]
[53,36,2,17,25]
[54,36,2,33,25]
[55,36,2,16,25]
[56,36,2,38,25]
[57,36,2,16,25]
[58,36,2,31,25]
[59,36,2,17,25]
[60,36,2,62,25]
[61,36,2,15,25]
[62,36,2,31,25]
[63,36,2,16,25]
left
```
