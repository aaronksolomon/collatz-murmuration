#!/usr/bin/env node
// FR04 OAK04/16 schema-corrected second fixed same-ell physical source continuation.
// Usage: node secondary_gate_check_v2.mjs PATH_TO_OAK04_15_cylinder-result.json
import {readFileSync} from "node:fs";
import assert from "node:assert/strict";
const C=JSON.parse(readFileSync(process.argv[2],"utf8"));
const hits=C.common_length_28.rows.filter(r=>r.success);
assert.equal(C.common_length_28.successes,2);
assert.equal(hits.length,2);
const F=hits[1];
assert.equal(F.ell,5);assert.equal(F.r1,7);assert.equal(F.r2,36);
assert.equal(F.Q1,2);assert.equal(F.Q2,19);
assert.equal(F.pos1,"last");assert.equal(F.pos2,"last");
assert.equal(F.source,"11917255968484093920092927");
const T1=Array(F.ell).fill(2),T2=Array(F.ell).fill(2);
T1[F.pos1==="first"?0:F.ell-1]+=F.Q1;
T2[F.pos2==="first"?0:F.ell-1]+=F.Q2;
const word=[...Array(F.r1).fill(1),...T1,...Array(F.r2).fill(1),...T2];
assert.equal(word.length,53);assert.equal(word.reduce((a,b)=>a+b,0),84);
const U=137528045312n,Z=80448749305n,S=65470613333n,FLOOR=1n<<71n;
const Uat=t=>t*Z/U;
let X=BigInt(F.source),h=9,events=[],firstNegative=null,firstFloor=null,firstOne=null;
let exponents=[],maxBits=X.toString(2).length,maxState=X,maxAt=0,reason="censored_8192";
for(let j=0;j<8192;j++){
 if(X===1n){firstOne??=j;reason="reached_one";break;}
 if(S+BigInt(j)+1n>U){reason="period_endpoint";break;}
 let t=3n*X+1n,e=0;while(t%2n===0n){e++;t/=2n;}
 assert(t>0n&&t%2n===1n);
 if(j<53)assert.equal(e,word[j],"first53 exponent mismatch j="+j);
 exponents.push(e);X=t;const k=j+1;
 h+=Number(Uat(S+BigInt(k))-Uat(S+BigInt(j)))-(e-1);
 let bit=X.toString(2).length;maxBits=Math.max(maxBits,bit);
 assert(bit<=512,"512 bit cap exceeded");if(X>maxState){maxState=X;maxAt=k;}
 const note=name=>events.push({offset:k,phase:(S+BigInt(k)).toString(),state:X.toString(),height:h,exponent:e,kind:name});
 if(k===12||k===53)note("packet_boundary");
 if(k===53){assert.equal(h,9);assert.equal(X%4n,3n,"true source marker");}
 if(h<0 && firstNegative===null){firstNegative={offset:k,phase:(S+BigInt(k)).toString(),state:X.toString(),height:h,exponent:e};note("first_negative_height");}
 if(X<FLOOR && firstFloor===null){firstFloor={offset:k,phase:(S+BigInt(k)).toString(),state:X.toString(),height:h,exponent:e};note("first_below_physical_floor");}
 if(X===1n){firstOne=k;reason="reached_one";note("reached_one");break;}
}
console.log(JSON.stringify({status:"PASS",source:F.source,selected_ell:F.ell,
  phase:S.toString(),length:exponents.length,reason,first53verified:exponents.length>=53,
  firstNegative,firstFloor,firstOne,maxBits,maxState:maxState.toString(),maxAt,
  terminal_state:X.toString(),terminal_height:h,exponent_sum:exponents.reduce((a,b)=>a+b,0),
  exponents_csv:exponents.join(","),events},null,2));
