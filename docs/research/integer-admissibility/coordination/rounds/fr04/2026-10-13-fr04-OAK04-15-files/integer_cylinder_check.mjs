#!/usr/bin/env node
// FR04 OAK04/15: deterministic two-packet exact 2-adic source-cylinder discriminator.
// No random search; finite 15 predeclared prescribed positive exponent words.
import assert from "node:assert/strict";
const pow2=n=>1n<<BigInt(n), pow3=n=>3n**BigInt(n);
const N=217976794617n,U=137528045312n,Z=80448749305n;
function inverseOddMod2(a, n){
  const m=pow2(n);let t=0n,newt=1n,r=m,newr=a%m;
  while(newr){const q=r/newr;[t,newt]=[newt,t-q*newt];[r,newr]=[newr,r-q*newr];}
  assert.equal(r,1n);return (t%m+m)%m;
}
function cylinder(word) {
  let C=0n,E=0;
  for(const e of word){C=3n*C+pow2(E); E+=e;}
  const mod=pow2(E+1), residue=((pow2(E)-C)*inverseOddMod2(pow3(word.length),E+1)%mod+mod)%mod;
  assert(residue>0n&&(residue&1n)===1n);
  const states=[residue];
  for(const e of word){
    const numer=3n*states.at(-1)+1n;assert(numer%pow2(e)===0n);
    const q=numer/pow2(e);assert(q>0n&&(q&1n)===1n);
    states.push(q);
  }
  return {word,E,mod,residue,final:states.at(-1),maxBits:Math.max(...states.map(x=>x.toString(2).length)),states};
}
const longWord=[...Array(33).fill(1),...Array(31).fill(2),8,...Array(17).fill(1),...Array(24).fill(2)];
const long=cylinder(longWord);
assert.equal(long.E,168);
const out={source:"FR04 OAK04/15 finite prerecord",status:"PASS",long106:{
  edge_count:long.word.length,exponent_total:long.E,mod_bits:169,
  least_source:long.residue.toString(),least_source_bits:long.residue.toString(2).length,
  no_source_below_2pow85:long.residue>=pow2(85),
  root_band_obstruction:long.residue>=pow2(85),final_odd:long.final.toString()
},short53:[]};
for(let ell=1;ell<=7;ell++){
 const r=12-ell,Q=7-ell;
 for(const location of Q===0?["terminal"]:["terminal","first"]){
  const tail=Array(ell).fill(2);if(location==="first")tail[0]+=Q;else tail[ell-1]+=Q;
  const word=[...Array(r).fill(1),...tail,...Array(17).fill(1),...Array(24).fill(2)];
  const c=cylinder(word);
  assert.equal(c.E,84);assert.equal(c.word.length,53);
  const after=(3n*c.final+1n);
  const resetAfter=after%2n===0n&&after%4n!==0n;
  out.short53.push({ell,r,Q,position:location,E:c.E,source:c.residue.toString(),
    source_bits:c.residue.toString(2).length,
    within_2pow80_to_2pow85:c.residue>pow2(80)&&c.residue<pow2(85),
    within_safe_root_tube_2pow81_to_2pow84:c.residue>pow2(81)&&c.residue<pow2(84),
    source_3unit:c.residue%3n!==0n,
    after_second_reset_outgoing_e1:resetAfter,
    final:c.final.toString()});
 }
}
console.log(JSON.stringify(out,null,2));
