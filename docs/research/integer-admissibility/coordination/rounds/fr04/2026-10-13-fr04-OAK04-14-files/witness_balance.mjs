#!/usr/bin/env node
// FR04 OAK04/14: exact saved-prefix witness and reset-path repayment audit.
// Usage: node witness_balance.mjs PATH_TO_CPR1_14_witnesses.json
import {readFileSync} from "node:fs";
import assert from "node:assert/strict";

const U=137528045312n, Z=80448749305n;
const pow3=n=>3n**BigInt(n);
const pow2=n=>1n<<BigInt(n);
const sum=(v)=>v.reduce((a,b)=>a+b,0);
function numerator(word){
  let c=0n,e=0;
  for(const x of word){c=3n*c+pow2(e); e+=x;}
  return {C:c,E:e,R:word.length};
}
const fraction=(p,q)=>String(p)+"/"+String(q);
const sign=(p,q)=>p>q?"increase":p<q?"decrease":"constant";
function analyze(rows) {
  const answer=[];
  for(const row of rows){
    const e=row.exponents, X=[BigInt(row.root)], L=[0];
    let failure=-1,maxBits=0;
    for(let i=0;i<e.length;i++){
      const t=(3n*X[i]+1n), q=pow2(e[i]);
      assert.equal(t%q,0n,row.seed_id+" e"+i+" integrality");
      const next=t/q;
      assert(next>0n&&(next&1n)===1n,row.seed_id+" e"+i+" exact odd valuation");
      X.push(next);
      const Ui=BigInt(i)*Z/U, Uj=BigInt(i+1)*Z/U;
      L.push(L[i]+Number(Uj-Ui)-(e[i]-1));
      if(L[i+1]<0&&failure<0)failure=i+1;
      maxBits=Math.max(maxBits,next.toString(2).length);
      assert(maxBits<=512);
    }
    assert.equal(failure,row.first_failure.phase);
    assert.equal(L[failure],row.first_failure.height);
    assert.equal(X[failure].toString(),row.first_failure.state);
    const checks=[];
    for(const pair of row.same_length_positive_gaps){
      const a=pair.source_phase,v=pair.reset_phase,b=pair.next_source_phase;
      const p=e.slice(a,v),c=e.slice(v,b),whole=e.slice(a,b);
      assert.deepEqual(c,pair.word);
      assert.equal(c.length,pair.gap);
      assert.equal(sum(c.map(x=>x-1)),pair.surplus);
      assert(e[a]===1&&e[a-1]>=2&&e[v]===1&&e[v-1]>=2&&e[b]===1&&e[b-1]>=2);
      const firstPos=p.findIndex(x=>x!==1);
      assert(firstPos>=1);
      assert(p.slice(firstPos).every(x=>x>=2));
      assert.equal(p.length-firstPos,pair.ell);
      const aN=numerator(p),cN=numerator(c),allN=numerator(whole);
      assert.equal(allN.C,pow3(c.length)*aN.C+pow2(aN.E)*cN.C);
      assert.equal(allN.E,aN.E+cN.E);
      assert.equal((X[v]*pow2(aN.E)-pow3(p.length)*X[a]),aN.C);
      assert.equal((X[b]*pow2(cN.E)-pow3(c.length)*X[v]),cN.C);
      assert.equal((X[b]*pow2(allN.E)-pow3(whole.length)*X[a]),allN.C);
      assert.deepEqual([cN.C.toString(),pow3(cN.R).toString()],pair.clock);
      const starts=[v];for(let t=v+1;t<b;t++)if(e[t]===1&&e[t-1]>=2)starts.push(t);
      starts.push(b);
      const omitted=[];
      for(let j=0;j<starts.length-1;j++){
        const s=starts[j],t=starts[j+1],w=e.slice(s,t),r=w.findIndex(z=>z>=2);
        assert(r>=1&&w.slice(r).every(z=>z>=2));
        const ell=t-s-r,Q=sum(w.slice(r).map(z=>z-2));
        const coneLeft=2*ell+5*Q, coneRight=3*r+29;
        const nn=numerator(w);
        omitted.push({source:s,end:t,r,ell,Q,height:L[s],
          cone_ok:coneLeft<=coneRight,low_height:L[s]<=9,
          packet_factor:fraction(pow2(nn.E),pow3(nn.R)),
          factor_direction:sign(pow2(nn.E),pow3(nn.R))});
      }
      checks.push({ell:pair.ell,a,v,b,source_height:L[a],later_height:L[b],image_height:L[v],
        original_local_packet:{r:firstPos,ell:pair.ell,Q:sum(p.slice(firstPos).map(x=>x-2)),
          factor:fraction(pow2(aN.E),pow3(aN.R)),
          direction:sign(pow2(aN.E),pow3(aN.R)),numerator:aN.C.toString()},
        connector:{R:cN.R,E:cN.E,G:cN.E-cN.R,
          factor:fraction(pow2(cN.E),pow3(cN.R)),
          direction:sign(pow2(cN.E),pow3(cN.R)),
          exact_clock_coefficient:fraction(cN.C,pow3(cN.R)),
          omitted},
        total:{R:allN.R,E:allN.E,G:allN.E-allN.R,
          factor:fraction(pow2(allN.E),pow3(allN.R)),
          direction:sign(pow2(allN.E),pow3(allN.R)),
          numerator:allN.C.toString()},
        packet_deficit_then_connector_replenishes:
          pow2(aN.E)<pow3(aN.R) && pow2(cN.E)>pow3(cN.R)});
    }
    answer.push({seed_id:row.seed_id,root:row.root,exact_edges:e.length,
      first_failure:failure,max_bits:maxBits,verified_pairs:checks});
  }
  return answer;
}
const records=JSON.parse(readFileSync(process.argv[2],"utf8"));
process.stdout.write(JSON.stringify({status:"PASS",witnesses:analyze(records)},null,2)+"\n");
