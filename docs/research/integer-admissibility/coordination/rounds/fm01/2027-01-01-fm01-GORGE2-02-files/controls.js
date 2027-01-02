"use strict";

// f is in ascending order, monic term omitted. All operations are integral.
function controls() {
  const lines = [];
  function step(x,f,m) {
    const n=f.length, e=x[0]&1;
    let y=x.slice();
    if (e) {
      const p=Array(n+m.length-1).fill(0n);
      p[0]=1n;
      for (let i=0;i<n;++i) for (let j=0;j<m.length;++j)
        p[i+j]+=BigInt(x[i])*BigInt(m[j]);
      for (let i=p.length-1;i>=n;--i)
        for (let j=0;j<n;++j) p[i-n+j]-=BigInt(f[j])*p[i];
      y=p.slice(0,n).map(v=>Number(v));
    }
    if (f[0]!==2 || y[0]%2 || y.some(v=>!Number.isSafeInteger(v)))
      throw Error("division");
    const k=y[0]/2;
    const next=y.slice(1).map((v,j)=>v-k*f[j+1]).concat(-k);
    if (next.some(v=>!Number.isSafeInteger(v))) throw Error("range");
    return next;
  }
  function test(seed,q,f,m,r) {
    let x=[seed,...Array(f.length-1).fill(0)], y=seed;
    for (let i=0;i<r;++i) {
      if ((x[0]&1)!==y%2) return false;
      x=step(x,f,m);
      y=(y%2===1 ? q*y+1 : y)/2;
    }
    return true;
  }
  lines.push("trace,T,sign,q,c1,c2,c3,c4");
  for (const [s,T] of [[1,5],[-1,7]]) for (const sign of [1,-1]) {
    const f=[2,-s*T,1+T,-2*s], m=[sign,-2*s*sign,sign];
    for (let q=1;q<16;q+=2) {
      const row=[s,T,sign,q];
      for (let r=1;r<=4;++r) {
        let count=0;
        for (let seed=1;seed<=2**r;++seed)
          if (test(seed,q,f,m,r)) ++count;
        row.push(count);
      }
      lines.push(row.join(","));
    }
  }
  const winners=[];
  for (let t=1;t<=16;++t)
    if (test(2*t,3,[2,1],[1,-1],5)) winners.push(t);
  lines.push(["even",winners.length,...winners].join(","));
  return lines.join("\n")+"\n";
}
if (typeof module !== "undefined") process.stdout.write(controls());
