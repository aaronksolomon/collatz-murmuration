"use strict";

function check() {
  const out = [];
  const line = (...items) => out.push(items.join(","));
  const requireTrue = x => { if (!x) throw Error("consistency"); };

  // Generate inverse pairs, with 0 as endpoint. An odd square is 1 mod 8.
  const odds = [1,3,5,7,9,11,13,15];
  for (const q of odds) {
    const hist = Array(9).fill(0);
    let seed = 0;
    for (const m of [1,7,9,15]) for (const b of [1,3,5,7]) {
      const pairs = [];
      for (let digits=0; digits<16; ++digits) {
        let x=0, w=0;
        for (let j=3; j>=0; --j) {
          const e = (digits >> j) & 1;
          x = ((2*x-e)*(e ? q**3 : 1)) & 15;
          w = ((2*b*w-e)*(e ? m**3 : 1)) & 15;
        }
        pairs.push([x,w]);
      }
      for (const a of odds) {
        const bins = Array(16).fill(0);
        for (const [x,w] of pairs) ++bins[(w-a*x)&15];
        if (a===1) seed = Math.max(seed,bins[0]);
        for (const n of bins) { requireTrue(n%2===0); ++hist[n/2]; }
      }
    }
    line("inverse",q,...hist,seed);
  }

  // Independent norm census by rectangular search. Coordinates lie in [-4,4].
  for (let d=3; d<=400; ++d) {
    if (d%4!==0 && d%4!==3) continue;
    const t=d%2, h=(d+t)/4;
    const sets={2:[],4:[]};
    for (let i=-4; i<=4; ++i) for (let j=-4; j<=4; ++j) {
      const n=i*i+t*i*j+h*j*j;
      if (sets[n]) sets[n].push([i,j]);
    }
    for (const [i,j] of sets[2]) for (const [a,b] of sets[4]) {
      // Solve for divisibility by beta using the inverse matrix.
      if (((i+t*j)*(a-1)+h*j*b)%2===0 && (i*b-j*(a-1))%2===0)
        line("pair",d,i,j,a,b);
    }
    if (sets[2].length) line("divisors",d,sets[2].length);
  }

  const mod=1n<<80n, mask=mod-1n;
  let tau=0n;
  for (let j=0;j<80;++j) tau=(2n+tau*tau)&mask;
  requireTrue((tau*tau-tau+2n)%mod===0n && tau%2n===0n);
  const depths=[1,2,3,4,8,12,16,32,48,64,80];
  for (const q of [3n,5n]) {
    // Ramified control. Each x mod 2^ceil(r/2) fixes the critical word.
    // Recover the one integer residue of this word by the inverse branches.
    let qi=1n;
    for (let j=0; j<7; ++j) qi=(qi*(2n-q*qi))&mask;
    requireTrue((qi*q & mask)===1n);
    for (let r=1; r<=12; ++r) {
      const n=1n<<BigInt(Math.ceil(r/2));
      let count=0;
      for (let x=0n; x<n; ++x) {
        let u=x, v=0n, z=0n;
        const bits=[];
        for (let i=0; i<r; ++i) {
          const e=u&1n, m=e ? 1n-tau : 1n;
          bits.push(e);
          [u,v]=[(m*v)&mask, (((m*u+e)*(1n-tau))>>1n)&mask];
        }
        for (const e of bits.reverse()) z=((2n*z-e)*(e ? qi : 1n))&mask;
        if (z%n===x) ++count;
      }
      if (depths.includes(r)) line("words",q,0,0,r,count);
    }

    // Prefix recursion on the graph w=A*y+B in the canonical binary quotient.
    for (const ds of [1n,-1n]) for (const ms of [1n,-1n]) {
      const b=ds*(1n-tau), m=ms*(1n+tau);
      let list=[[1n,0n]], f=0n, g=1n;
      for (let r=1; r<=80; ++r) {
        const next=[], keep=(1n<<BigInt(80-r))-1n;
        for (const [a,c] of list) if (!(c&1n)) {
          next.push([b*a&keep, b*(c>>1n)&keep]);
          const h=m*a*qi;
          next.push([b*h&keep, b*((m*c+1n-h)>>1n)&keep]);
        }
        list=next;
        if (depths.includes(r)) line("words",q,ds,ms,r,list.length);
        if (r>1 && BigInt(list.length)>4n*f) line("excess",q,ds,ms,r,list.length);
        requireTrue(list.length<=20000);
        [f,g]=[g,f+g];
      }
    }
  }
  line("done");
  return out.join("\n")+"\n";
}
if (typeof module !== "undefined") process.stdout.write(check());
