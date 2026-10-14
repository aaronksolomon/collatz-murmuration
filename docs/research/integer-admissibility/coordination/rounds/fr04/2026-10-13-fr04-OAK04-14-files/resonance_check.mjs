#!/usr/bin/env node
// FR04 OAK04/14: finite exact resonance census and same-source fiber deletion.
import assert from "node:assert/strict";
const U=137528045312n,Z=80448749305n;
const A=53n*Z-31n*U,D=12n*Z-7n*U;
assert.equal(A,414308493n);assert.equal(D,2688674476n);
assert(53n*D+144n*A<2n*U);
function choose(n,k){if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v;}
function floorFraction(n,d){assert(n>=0n&&d>0n);return n/d;}
function sourcePairs(N,den,deleteMax){
 const remainingN=N-BigInt(deleteMax)*den;
 assert(remainingN>0n);
 return {later_weight_lower_numerator:remainingN.toString(),
  later_weight_lower_denominator:den.toString(),
  min_disjoint_pairs:Number(floorFraction(remainingN,1120n*den)+1n)};
}
let near=[],outsideMin=null,outer=[];
for(let R=2;R<=91;R++)for(let G=0;G<=91;G++){
 const diff=BigInt(G)*U-BigInt(R)*Z,abs=diff<0n?-diff:diff;
 if(abs<=D)near.push({R,G,absolute_residual:abs.toString()});
 else if(outsideMin===null||abs<outsideMin){outsideMin=abs;outer=[{R,G,absolute_residual:abs.toString()}]}
 else if(abs===outsideMin)outer.push({R,G,absolute_residual:abs.toString()});
}
assert.deepEqual(near.map(x=>[x.R,x.G]),[[12,7],[41,24],[53,31]]);
assert.equal(outsideMin,D+A);
assert(outer.some(x=>x.R===65&&x.G===38));
const ell25=sourcePairs(7529450987n,8704n,Number(choose(30,6)));
let high=[];
for(let ell=26;ell<=44;ell++){
 let q=31-ell,eligible=(q>=3&&q>=0);
 const count=eligible?choose(30,q):0n;
 if(eligible){const r=53-ell;assert(r>=1&&r<=47);assert(2*ell+5*q<=3*r+29);assert(84>=9+75);}
 const row=sourcePairs(8467384893n,4352n,Number(count));
 high.push({ell,exceptional_max:count.toString(),...row});
}
const uniform=sourcePairs(8467384893n,4352n,142506);
console.log(JSON.stringify({status:"PASS",u:U.toString(),z:Z.toString(),a:A.toString(),dmax:D.toString(),
  three_near_resonances:near,nearest_exterior:outer,nearest_exterior_residual:outsideMin.toString(),
  proof_check_53d_plus_144a_lt_2u:(53n*D+144n*A<2n*U),
  length25:{exceptional_max:"593775",...ell25},
  length26_to44:high,uniform_length26_to44:uniform},null,2));
