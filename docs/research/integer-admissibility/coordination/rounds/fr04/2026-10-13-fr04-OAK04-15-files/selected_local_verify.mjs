#!/usr/bin/env node
// OAK04/15 deterministic selected local trajectory and incoming54 source review.
// Usage: node selected_local_verify.mjs cylinder-result.json
import {readFileSync} from "node:fs";
import assert from "node:assert/strict";
const D=JSON.parse(readFileSync(process.argv[2],"utf8")).chosen_same_ell3;
const U=137528045312n,Z=80448749305n, p2=n=>1n<<BigInt(n), p3=n=>3n**BigInt(n);
const s=BigInt(D.phase_s),w=D.full_59_edges,X=BigInt(D.source);
assert.equal(w.length,59);
const UU=j=>j*Z/U;
assert.equal(s*Z%U,BigInt(D.q_s));
assert.equal((s+53n)*Z%U,BigInt(D.q_b));
let states=[X],h=[9];
for(let j=0;j<w.length;j++){
 let t=s+BigInt(j),e=w[j],N=3n*states[j]+1n;
 assert.equal(N%p2(e),0n);
 let V=N/p2(e);assert(V>p2(71)&&V%2n===1n&&V%3n!==0n);
 states.push(V);
 h.push(h[j]+Number(UU(t+1n)-UU(t))-(e-1));
 assert(h.at(-1)>=0&&BigInt(h.at(-1))<=UU(t+1n));
}
assert.deepEqual([h[0],h[12],h[53],h[59]],[9,9,9,5]);
assert.equal(states[12].toString(),D.states_checkpoint.image_s12);
assert.equal(states[53].toString(),D.states_checkpoint.return_source_s53);
assert.equal(states[59].toString(),D.states_checkpoint.next_reset_s59);
assert.equal((3n*states[59]+1n)%4n,2n);
let source=X,olderH=9;
const backwards=D.backward_54.backward_exponents_chronological.slice().reverse();
assert.equal(backwards.length,54);
for(let i=1;i<=54;i++){
 const t=s-BigInt(i), e=backwards[i-1];
 const N=p2(e)*source-1n;assert.equal(N%3n,0n);
 const prior=N/3n;assert(prior>source && prior%2n===1n&&prior%3n!==0n);
 olderH+=e-1-Number(UU(t+1n)-UU(t));
 assert(olderH>=0 && BigInt(olderH)<=UU(t));
 source=prior;
}
assert.equal(source.toString(),D.backward_54.oldest_state);
assert.equal(olderH,D.backward_54.oldest_height);
const one=53n*Z-31n*U,d=12n*Z-7n*U;
assert(D.q_s && BigInt(D.q_s)>d && BigInt(D.q_b)<2n*d);
for(const p of D.original_local_packet_eligibility)
  assert(p.cone && p.alpha_gt_1_over_64 && 64n*p3(p.R)>p2(p.E));
console.log(JSON.stringify({status:"PASS",phases:[String(s),String(s+12n),String(s+53n),String(s+59n)],
 heights:[h[0],h[12],h[53],h[59]],minState:states.reduce((x,y)=>x<y?x:y).toString(),
 reverse54:true,sourceEvenParity:false,source3Unit:X%3n!==0n,
 note:"One local physical tube, no true root-to-source or cycle"}));
