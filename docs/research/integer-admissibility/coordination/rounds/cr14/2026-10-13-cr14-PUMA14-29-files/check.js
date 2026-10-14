// CR14 PUMA14/29 exact certificate source audit; executable verifier body as called.
const verify = function(data) {
 const inv2={1:3,2:4}, states=data.states, stateLookup=new Map(states.map((s,i)=>[s.join(","),i]));
 const exactStates=[];for(let q=0;q<5;q++)for(let a=1;a<=2;a++)for(let b=1;b<=2;b++)exactStates.push([q,a,b]);
 if(JSON.stringify(exactStates)!==JSON.stringify(states))throw Error("State order mismatch");
 const types=(q,a,b,c,branch)=>{const E=a===2&&b===1&&c===(branch===0?1:2),C=a===1&&b===2&&c===(branch===0?2:1);return {E,C,qU:q===1||q===2||q===4,q12:q===1||q===2,q4:q===4};};
 const forbidden=(q,a,b,c,branch,letter)=>{
  const t=types(q,a,b,c,branch);
  if(letter==="A")return t.E&&t.qU;
  if(letter==="B")return t.C&&t.qU;
  if(letter==="C")return (t.E&&t.q4)||(t.C&&t.q12);
  throw Error("Unexpected letter "+letter);
 };
 const table={};
 for(const [key,entry] of Object.entries(data.tests)){
  let recon=[],edgeCount=0;
  for(let i=0;i<20;i++){
   let [q,a,b]=states[i],res=[];
   for(let c=1;c<=2;c++){
    if(forbidden(q,a,b,c,0,key[0])||forbidden(q,a,b,c,1,key[1]))continue;
    const q2=((3*q+1)*inv2[b])%5,ix=stateLookup.get([q2,b,c].join(","));
    if(ix===undefined)throw Error("Invalid graph target");
    res.push([ix,1]);edgeCount++;
   }
   recon.push(res);
  }
  if(JSON.stringify(recon)!==JSON.stringify(entry.successors))throw Error(key+" independently generated successors differ");
  let v=entry.integer_v;
  if(v.length!==20||v.some(x=>!Number.isSafeInteger(x)||x<=0))throw Error(key+" v not strictly positive integral");
  const margin=recon.map((edges,i)=>17589*v[i]-10000*edges.reduce((s,[j,m])=>s+m*v[j],0));
  if(margin.some(m=>m<=0))throw Error(key+" fails strict 17589/10000 eigenvector bound");
  let [p,d]=entry.lambda.split("/").map(Number);
  const localmargin=recon.map((edges,i)=>p*v[i]-d*edges.reduce((s,[j,m])=>s+m*v[j],0));
  if(localmargin.some(m=>m<0))throw Error(key+" fails own "+entry.lambda+" subeigen bound");
  table[key]={edges:edgeCount,min17589Margin:Math.min(...margin),minLocalMargin:Math.min(...localmargin),maxV:Math.max(...v),declaredLambda:entry.lambda};
 }
 const mm=(a,b)=>a.map(row=>b[0].map((_,j)=>row.reduce((s,x,k)=>s+x*b[k][j],0)));
 const mv=(a,v)=>a.map(row=>row.reduce((s,x,i)=>s+x*v[i],0));
 const U=[[1,1,0],[0,1,1],[0,0,1]],V=[[1,0,0],[1,1,0],[0,1,1]],v=[20,44,29];
 const TA=mm(V,U),TC=mm(mm(mm(V,U),V),mm(U,U));
 const av=mv(TA,v),cv=mv(TC,v);
 if(JSON.stringify(av)!==JSON.stringify([64,137,102]))throw Error("Tile A product incorrect");
 if(JSON.stringify(cv)!==JSON.stringify([376,746,501]))throw Error("Tile C product incorrect");
 const mA=av.map((x,i)=>625*x-1936*v[i]),mC=cv.map((x,i)=>9765625*x-164916224*v[i]);
 if(mA.some(x=>x<=0)||mC.some(x=>x<=0))throw Error("44/25 tile bound fails");
 if(!(17589*25<44*10000))throw Error("Graph rate not below source rate");
 const unit={1:4,2:4,4:3},jac=[];
 for(let a of [1,2,4])for(let b of [1,2,4])jac.push({expanding:a,contracting:b,val:(unit[a]+2*unit[b])%5,allowed:(unit[a]+2*unit[b])%5!==0});
 if(jac.filter(x=>!x.allowed).length!==2)throw Error("Unexpected 5 Jacobian zeros");
 return {inputSha:"e000376f6abd0a1bd3de30b70be9939604d21ff7",verified:true,tests:table,sourceGamma:"44/25",graphLambda:"17589/10000",tileAValues:av,tileAIntegerMargins:mA,tileCValues:cv,tileCIntegerMargins:mC,allNineGraphNames:Object.keys(table).sort(),jacobianResidues:jac,claim:"Exact finite graph, dyadic tile and 5-adic residue arithmetic only; no source population or integer attainment inferred."};
};
