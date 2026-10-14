"use strict";
/* WILLOW04/10 bounded exact saved-witness audit.
 * Input: CPR1/14 witnesses.json, pinned at
 * c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d.
 * Run: node height_dual.js /path/to/witnesses.json > result.json
 * The proof of the height-dual criterion is in WILLOW04/10-work.
 * This finite audit cannot certify original ARR selection or a cycle.
 */
const fs = require("fs");
const U=137528045312n, Z=80448749305n;
const EPS=f(7781n,5440000n);
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b!==0n){const t=a%b;a=b;b=t;}return a;}
function f(n,d=1n){if(d===0n)throw Error("zero denom");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return {n:n/g,d:d/g};}
function add(a,b){return f(a.n*b.d+b.n*a.d,a.d*b.d);}
function mul(a,b){return f(a.n*b.n,a.d*b.d);}
function div(a,b){return f(a.n*b.d,a.d*b.n);}
function gt(a,b){return a.n*b.d>b.n*a.d;}
function str(a){return String(a.n)+"/"+String(a.d);}
function app(a){return Number(a.n)/Number(a.d);}
function value(w,ex,B,a,b){let K=f(0n),R=f(1n);for(let t=a;t<b;t++){K=add(K,R);R=mul(R,f(1n<<BigInt(ex[t]),3n));}const wa=f(1n<<BigInt(B[a]),3n**BigInt(a));return {K,R,wa,I:mul(wa,K)};}
function floorU(t){return Number(BigInt(t)*Z/U);}
function cuts(){return [-Z,0n,...Array.from({length:54},(_,i)=>BigInt(i+1)*Z)].map(x=>((x%U)+U)%U).sort((a,b)=>a<b?-1:a>b?1:0);}
const CUTS=cuts();
if(CUTS.length!==56||new Set(CUTS.map(String)).size!==56)throw Error("cell cuts");
function cell(t){const q=(BigInt(t)*Z)%U;if(CUTS.some(x=>x===q))return -1;let i=-1;for(let j=0;j<CUTS.length;j++)if(CUTS[j]<q)i=j;return i;}
function summarize(input){
 const witnesses=[],groups=[];
 for(const w of input){
  const ex=w.exponents.map(Number),B=[0],X=[BigInt(w.root)];
  for(let t=0;t<ex.length;t++){
   const m=1n<<BigInt(ex[t]),num=3n*X[t]+1n;
   if(num%m!==0n)throw Error("bad valuation "+w.seed_id+" "+t);
   const next=num/m;
   if(next<=0n||next%2n!==1n)throw Error("bad odd state "+w.seed_id+" "+t);
   X.push(next);B.push(B[t]+ex[t]);
  }
  if(w.first_failure.phase!==ex.length||BigInt(w.first_failure.state)!==X.at(-1))throw Error("failure mismatch");
  const h=t=>t+floorU(t)-B[t];
  if(B.slice(0,-1).some((_,t)=>h(t)<0))throw Error("pre-failure height");
  const k=B.findIndex(x=>x>=34);
  const packet=(a,limit)=>{
   if(ex[a]!==1)throw Error("source not reset");
   let j=a;while(j<limit&&ex[j]===1)j++;
   const r=j-a;let ell=0,Q=0;
   while(j<limit&&ex[j]>=2){Q+=ex[j]-2;j++;ell++;}
   if(r<1||ell<1)throw Error("incomplete packet");
   return{start:a,end:j,r,ell,Q,cone:(2*ell+5*Q<=3*r+29),height:h(a),low:h(a)<=9};
  };
  const edges=[];
  for(const it of w.same_length_positive_gaps){
   const {source_phase:a,next_source_phase:b,reset_phase:v,ell}=it;
   if(it.gap!==b-v||ex[b]!==1||ex[b-1]<2||
      ex.slice(v,b).join(",")!==it.word.join(","))throw Error("gap mismatch");
   const p=packet(a,ex.length),later=packet(b,ex.length);
   if(p.end!==v||p.ell!==ell||later.ell!==ell||!p.cone||!later.cone||
     !p.low||!later.low)throw Error("actual selected local packet mismatch");
   const omitted=[];let j=v;
   while(j<b){const ip=packet(j,b);omitted.push(ip);j=ip.end;}
   if(j!==b)throw Error("omitted partition mismatch");
   const V=value(w,ex,B,a,b);
   const surplus=ex.slice(v,b).reduce((s,t)=>s+t-1,0);
   const endpointHeightDelta=h(b)-h(v);
   const ellKey=String(ell);
   edges.push({seed:w.seed_id,ell,a,b,v,gap:b-v,earlier:p,later,omitted,
      from:h(a),to:h(b),cell_from:cell(a),cell_to:cell(b),
      head_k:k,literal_incoming_after_head:a-54>k&&b-54>k,
      connector_surplus:surplus,connector_height_delta:endpointHeightDelta,
      K:V.K,R:V.R,wa:V.wa,I:V.I});
  }
  witnesses.push({seed:w.seed_id,steps:ex.length,root:w.root,
    head_k:k,first_failure_phase:ex.length,first_failure_height:h(ex.length),
    before_failure_nonnegative:true,root_in_fr04_band:
      X[0]>=((1n<<71n)+3n)&&X[0]<(1n<<75n),
    locally_named_pairs:edges.length});
  const by={};
  for(const e of edges)(by[e.ell]??=[]).push(e);
  for(const [ell,ee] of Object.entries(by)){
    const cycles=[];
    for(let start=0;start<10;start++){
      const dfs=(node,used,route)=>{
        for(const edge of ee.filter(e=>e.from===node)){
          if(edge.to===start){
            const rows=[...route,edge];
            const ordered=[...rows].sort((a,b)=>a.a-b.a);
            const disjoint=ordered.every((r,i)=>i===0||ordered[i-1].b<=r.a);
            const numer=rows.reduce((s,e)=>add(s,e.wa),f(0n));
            const denom=rows.reduce((s,e)=>add(s,e.I),f(0n));
            const kappa=div(numer,denom);
            cycles.push({intervals:rows.map(e=>[e.a,e.b]),
             disjoint,kappa,defeats_epsilon:gt(kappa,EPS)});
          }else if(edge.to>start&&!used.has(edge.to)&&route.length<9){
            dfs(edge.to,new Set([...used,edge.to]),[...route,edge]);
          }
        }
      };
      dfs(start,new Set([start]),[]);
    }
    const cmp=(a,b)=>gt(a.kappa,b.kappa)?-1:gt(b.kappa,a.kappa)?1:0;
    const best=[...cycles].sort(cmp)[0];
    const bestDisjoint=cycles.filter(x=>x.disjoint).sort(cmp)[0];
    const outCycle=c=>c?{intervals:c.intervals,disjoint:c.disjoint,
       kappa:str(c.kappa),approx:app(c.kappa),defeats_epsilon:c.defeats_epsilon}:null;
    groups.push({seed:w.seed_id,ell:Number(ell),
      edges:ee.map(e=>({a:e.a,b:e.b,v:e.v,g:e.g,
        earlier_r:e.earlier.r,earlier_Q:e.earlier.Q,
        omitted:e.omitted.map(p=>({start:p.start,end:p.end,r:p.r,ell:p.ell,
          Q:p.Q,cone:p.cone,low:p.low,height:p.height})),
        h_a:e.from,h_b:e.to,cell_a:e.cell_from,cell_b:e.cell_to,
        source_incoming_after_head:e.literal_incoming_after_head,
        connector_surplus:e.connector_surplus,
        connector_height_delta:e.connector_height_delta,
        K:str(e.K),R:str(e.R),ratio_if_self_loop:
         e.from===e.to?str(div(f(1n),e.K)):null})),
      cycles_found:cycles.length,best:outCycle(best),
      best_disjoint:outCycle(bestDisjoint)});
  }
 }
 const seed=input.find(w=>w.seed_id==="P0112"),ex=seed.exponents,B=[0];
 for(const e of ex)B.push(B.at(-1)+e);
 return{source_witness_sha:"c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d",
   method:"height-only additive source endpoint potential",
   epsilon:str(EPS),witnesses,groups,
   lifted_family:{seed:"P0112",N:100,B_N:B[100],
      x0:seed.root,root_shift_modulus_exponent:B[100]+1,
      formula:"x_m=x0+m*2^(B_N+1), m>=0; all e_0..e_(N-1) unchanged",
      note:"m>=1 exceeds fixed FR04 root band; only m=0 is the saved finite-band root"}};
}
if(require.main===module){
 if(process.argv.length!==3)throw Error("usage: node height_dual.js witnesses.json");
 console.log(JSON.stringify(summarize(JSON.parse(fs.readFileSync(process.argv[2],"utf8"))),null,2));
}
module.exports={summarize};
