"use strict";
// Usage: node verify.cjs control run2.out@3 run4.out@1 ...
// Input ordinals count physical lines, beginning at 1. Outputs are JSON Lines.
function audit(cases, emit) {
  const deadline = Date.now() + 90000;
  const weights = {};
  for (let i=0; i<16; i++) weights[i.toString(16)] = i ? 1+weights[(i & (i-1)).toString(16)] : 0;
  function pop(x) {
    let s=0;
    for (const digit of x.toString(16)) s+=weights[digit];
    return s;
  }
  function track(a,w,t) {
    if (w>a.weight) Object.assign(a,{weight:w,first:t,count:1});
    else if (w===a.weight) a.count++;
  }
  function rank(row,split,t) {
    const {k,r}=split, width=BigInt(r), mask=(1n<<width)-1n;
    const basis=new Map();
    for (let i=0; i<k && basis.size<r; i++, row>>=width) {
      let x=row & mask;
      while (x) {
        const col=x & -x;
        if (!basis.has(col)) { basis.set(col,x); break; }
        x^=basis.get(col);
      }
    }
    const v=basis.size;
    if (t===0) split.initial=v;
    if (v<split.min) { split.min=v; split.firstMin=t; }
    if (v>split.max) { split.max=v; split.firstMax=t; }
    if (v<k) split.deficient++;
  }
  for (const [id,line] of cases) {
    emit({id,start:true});
    try {
      let K=4, q=256, seed=1n, common=null;
      if (id!=="control") {
        K=Number(line.match(/\bK=(\d+)/)[1]);
        q=Number(line.match(/\bq=(\d+)/)[1]);
        if (K<1 || K>256 || (K&(K-1)) || q!==64*K) throw Error("dimension");
        const words=line.split("| words ")[1].trim().split(/\s+/);
        if (words.length!==K || words.some(h=>!/^[a-fA-F0-9]{16}$/.test(h))) throw Error("word count or format");
        seed=0n;
        let diffs=0n, first=BigInt("0x"+words[0]);
        for (let i=0; i<K; i++) {
          const word=BigInt("0x"+words[i]);
          diffs |= first^word;
          for (let j=0; j<64; j++) seed|=((word>>BigInt(j))&1n)<<BigInt(K*j+i);
        }
        common=0;
        while (common<64 && !((diffs>>BigInt(common))&1n)) common++;
      }
      if (!(seed&1n)) throw Error("constant coefficient zero");
      const mask=(1n<<BigInt(q))-1n, splits=[];
      for (let k=2; k<=q; k*=2) splits.push({k,r:q/k,min:k+1,max:0,deficient:0});
      const all={weight:-1}, critical={weight:-1}, other={weight:-1};
      let prev;
      for (let t=0; t<=q; t++) {
        if (!(t%64) && Date.now()>deadline) throw Error("timeout at "+t);
        let row=seed;
        for (let b=1; b<=t; b*=2) if (b&t) row=(row^(row<<BigInt(b)))&mask;
        if (t && row!==((prev^(prev<<1n))&mask)) throw Error("recurrence at "+t);
        if (!(row&1n) || ((row===seed)!==(t===0 || t===q))) throw Error("unit or period at "+t);
        if (t===q) break;
        prev=row;
        const n=pop(row);
        track(all,n,t);
        track(t%K ? other : critical,n,t);
        for (const split of splits) if (t<split.r) rank(row,split,t);
        if (!((t+1)%1024)) emit({id,rows:t+1,all:{...all},critical:{...critical},other:{...other}});
      }
      emit({id,q,K,common,period:q,all,critical,other,splits});
    } catch (err) { emit({id,error:String(err)}); }
  }
}
if (typeof module!=="undefined" && require.main===module) {
  const fs=require("node:fs");
  const cases=process.argv.slice(2).map(id=>{
    if (id==="control") return [id,""];
    const [path,num]=id.split("@");
    return [id,fs.readFileSync(path,"utf8").split("\n")[Number(num)-1]];
  });
  audit(cases,e=>console.log(JSON.stringify(e)));
}
