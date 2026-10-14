#!/usr/bin/env node
// FR04 OAK04/15 second preregistered 28-word same-length two-complete-packet test.
import assert from "node:assert/strict";
const p2=n=>1n<<BigInt(n),p3=n=>3n**BigInt(n);
function inverseOdd(a,bits){
 const m=p2(bits);let [t,t1,r,r1]=[0n,1n,m,a%m];
 while(r1){let q=r/r1;[t,t1]=[t1,t-q*t1];[r,r1]=[r1,r-q*r1]}
 assert.equal(r,1n);return (t%m+m)%m;
}
function cylinder(word){
 let C=0n,E=0;for(const e of word){C=3n*C+p2(E);E+=e}
 const mod=p2(E+1),src=((p2(E)-C)*inverseOdd(p3(word.length),E+1)%mod+mod)%mod;
 let state=src,states=[src];for(const e of word){
  const a=3n*state+1n;assert.equal(a%p2(e),0n);state=a/p2(e);
  assert(state>0n&&(state&1n)===1n);states.push(state);
 }
 return {E,src,states,postOne:(3n*state+1n)%4n===2n};
}
const output=[];
let first=null;
for(let ell=1;ell<=7;ell++){
 const r1=12-ell,r2=41-ell,Q1=7-ell,Q2=24-ell;
 assert(2*ell+5*Q1<=3*r1+29&&2*ell+5*Q2<=3*r2+29);
 for(const loc1 of ["first","last"])for(const loc2 of ["first","last"]){
  let t1=Array(ell).fill(2),t2=Array(ell).fill(2);
  t1[loc1==="first"?0:ell-1]+=Q1;t2[loc2==="first"?0:ell-1]+=Q2;
  let word=[...Array(r1).fill(1),...t1,...Array(r2).fill(1),...t2];
  const out=cylinder(word);assert.equal(word.length,53);assert.equal(out.E,84);
  let bounds=out.src>p2(81)&&4n*out.src<3n*p2(84);
  let unit=out.src%3n!==0n;
  let row={ell,r1,r2,Q1,Q2,loc1,loc2,source:out.src.toString(),
    source_bits:out.src.toString(2).length,lower:out.src>p2(81),
    upper:4n*out.src<3n*p2(84),unit3:unit,reset_e53:out.postOne,
    success:bounds&&unit&&out.postOne};
  output.push(row);
  if(row.success&&!first)first={...row,actual_word:word,
    min_state:out.states.reduce((a,b)=>a<b?a:b).toString(),
    max_state:out.states.reduce((a,b)=>a>b?a:b).toString(),
    image:out.states[12].toString(),later:out.states[53].toString()};
 }
}
console.log(JSON.stringify({status:"PASS",tested:output.length,all:output,first_success:first},null,2));
