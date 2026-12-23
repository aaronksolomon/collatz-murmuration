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
