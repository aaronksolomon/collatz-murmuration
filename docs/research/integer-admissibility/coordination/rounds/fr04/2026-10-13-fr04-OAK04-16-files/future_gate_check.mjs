#!/usr/bin/env node
// FR04 OAK04/16 exact forward necessary-gate test of one fixed IRL3 source.
// Usage: node future_gate_check.mjs PATH_TO_OAK04_15_cylinder-result.json
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import assert from "node:assert/strict";

const data=JSON.parse(readFileSync(process.argv[2],"utf8"));
const source=data.chosen_same_ell3;
const U=137528045312n,Z=80448749305n;
const floor=1n<<71n,limit=8192,cap=512;
const phase=BigInt(source.phase_s);
const Uat=j=>j*Z/U;
let x=BigInt(source.source),h=9;
let bits=0,maxState=x,maxStateIndex=0;
let exponents=[],records=[],firstNeg=null,firstFloor=null,firstOne=null,firstDiv3=null;
const checkpoints=new Set([0,12,53,59]);
function record(j,evt){
 records.push({offset:j,phase:(phase+BigInt(j)).toString(),state:x.toString(),
   bits:x.toString(2).length,height:h,event:evt});
}
record(0,"source");
let reason="censored_8192";
for(let j=0;j<limit;j++){
 if(x===1n){firstOne ??=j;record(j,"reached_one");reason="reached_one";break;}
 if(phase+BigInt(j)+1n>U){reason="period_endpoint";break;}
 const t=3n*x+1n;
 let r=t,e=0;
 while((r&1n)===0n){r>>=1n;e++;}
 assert(e>=1);assert(r>0n&&(r&1n)===1n);
 if(j<source.full_59_edges.length){
  assert.equal(e,source.full_59_edges[j],"published 59-exponent prefix mismatch at j="+j);
 }
 exponents.push(e);
 let nextH=h+Number(Uat(phase+BigInt(j)+1n)-Uat(phase+BigInt(j)))-(e-1);
 x=r;h=nextH;const k=j+1;
 const nbits=x.toString(2).length;
 if(x>maxState){maxState=x;maxStateIndex=k;}
 bits=Math.max(bits,nbits);assert(nbits<=cap,"bit ceiling");
 if(h<0&&!firstNeg){firstNeg={offset:k,phase:(phase+BigInt(k)).toString(),height:h,state:x.toString(),exponent:e};record(k,"first_negative_height");}
 if(x<floor&&!firstFloor){firstFloor={offset:k,phase:(phase+BigInt(k)).toString(),height:h,state:x.toString(),exponent:e};record(k,"first_below_physical_floor");}
 if(x%3n===0n&&!firstDiv3){firstDiv3={offset:k,phase:(phase+BigInt(k)).toString(),height:h,state:x.toString()};record(k,"first_divisible_by_3");}
 if(checkpoints.has(k))record(k,"published_checkpoint");
 if(k===12)assert.equal(x.toString(),source.states_checkpoint.image_s12);
 if(k===53)assert.equal(x.toString(),source.states_checkpoint.return_source_s53);
 if(k===59){assert.equal(x.toString(),source.states_checkpoint.next_reset_s59);assert.equal(h,5);}
 if(x===1n){firstOne=k;record(k,"reached_one");reason="reached_one";break;}
}
const word=exponents.join(",");
console.log(JSON.stringify({status:"PASS",reason,source:source.source,phase_s:source.phase_s,
  tested_edges:exponents.length,max_state:maxState.toString(),max_state_offset:maxStateIndex,
  max_bits:bits,first_height_violation:firstNeg,first_physical_floor_violation:firstFloor,
  first_divisible_by_3:firstDiv3,first_one:firstOne,
  original_59_prefix_verified:exponents.length>=59,
  total_exponent_sum:exponents.reduce((a,b)=>a+b,0),
  first_59:exponents.slice(0,59),all_exponents_csv:word,
  csv_sha256:createHash("sha256").update(word).digest("hex"),
  milestones:records},null,2));
