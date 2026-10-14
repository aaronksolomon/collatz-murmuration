#!/usr/bin/env node
// FR04 OAK04/16: only the second originally preregistered 28-panel same-ell success.
// Usage: node secondary_gate_check.mjs PATH_TO_OAK04_15_cylinder-result.json
import {readFileSync} from "node:fs";
import assert from "node:assert/strict";

const C=JSON.parse(readFileSync(process.argv[2],"utf8"));
const success=C.common_length_28.successes;
assert.equal(success.length,2,"OAK15 fixed success count");
const F=success[1];
assert.equal(F.ell,5);assert.equal(F.r1,7);assert.equal(F.r2,36);
assert.equal(F.Q1,2);assert.equal(F.Q2,19);
assert.equal(F.source,"11917255968484093920092927");
const U=137528045312n,Z=80448749305n,S=65470613333n,FLOOR=1n<<71n;
const Uat=t=>t*Z/U;
const P=F.word;
assert.equal(P.length,53);
let X=BigInt(F.source),h=9,events=[],firstNegative=null,firstFloor=null,firstOne=null;
let exponents=[],maxBits=0,maxState=X,maxAt=0,reason="censored_8192",truePrefix=true;
for(let j=0;j<8192;j++){
 if(X===1n){firstOne??=j;reason="reached_one";break;}
 if(S+BigInt(j)+1n>U){reason="period_endpoint";break;}
 let t=3n*X+1n,e=0;while(t%2n===0n){e++;t/=2n;}
 assert(t>0n&&t%2n===1n);
 if(j<53)assert.equal(e,P[j],"first53 exponent mismatch j="+j);
 exponents.push(e);X=t;const k=j+1;
 h+=Number(Uat(S+BigInt(k))-Uat(S+BigInt(j)))-(e-1);
 let bit=X.toString(2).length;maxBits=Math.max(maxBits,bit);
 assert(bit<=512,"512 bit cap exceeded");if(X>maxState){maxState=X;maxAt=k;}
 const note=name=>events.push({offset:k,phase:(S+BigInt(k)).toString(),state:X.toString(),height:h,exponent:e,kind:name});
 if((k===12||k===53))note("published_source_boundary");
 if(k===53){assert.equal(X.toString(),F.second_end);assert.equal(h,9);}
 if(h<0 && firstNegative===null){firstNegative={offset:k,phase:(S+BigInt(k)).toString(),state:X.toString(),height:h,exponent:e};note("first_negative_height");}
 if(X<FLOOR && firstFloor===null){firstFloor={offset:k,phase:(S+BigInt(k)).toString(),state:X.toString(),height:h,exponent:e};note("first_below_physical_floor");}
 if(X===1n){firstOne=k;reason="reached_one";note("reached_one");break;}
}
console.log(JSON.stringify({status:"PASS",source:F.source,selected_ell:F.ell,
  phase:S.toString(),length:exponents.length,reason,first53verified:exponents.length>=53,
  firstNegative,firstFloor,firstOne,maxBits,maxState:maxState.toString(),maxAt,
  terminal_state:X.toString(),terminal_height:h,exponent_sum:exponents.reduce((a,b)=>a+b,0),
  exponents_csv:exponents.join(","),events},null,2));
