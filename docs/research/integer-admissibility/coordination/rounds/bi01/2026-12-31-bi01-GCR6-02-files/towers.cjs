"use strict";
// Independent relative norms. Elements in the quadratic base use [1,z].
// The candidate is (i+j z)+(k+l z) beta. beta^2 = a beta - b.
function towers(emit) {
  const deadline=Date.now()+30000;
  const cases=[
    ["source",1,-2,[0,0],[0,-1]],
    ["negative",1,-2,[0,0],[0,1]],
    ["orders",1,-2,[-2,1],[0,1]],
    ["CM",0,2,[1,0],[2,1]]
  ];
  for (const [name,s,t,a,b] of cases) {
    const checked=x=>{
      if (!Number.isSafeInteger(x)) throw Error("integer range");
      return x;
    };
    const add=([x,y],[u,v])=>[checked(x+u),checked(y+v)];
    const scale=(c,[x,y])=>[checked(c*x),checked(c*y)];
    const mul=([x,y],[u,v])=>[checked(x*u+t*y*v),checked(x*v+y*u+s*y*v)];
    const norm=([x,y])=>checked(x*x+s*x*y-t*y*y);
    function polynomial([i,j,k,l]) {
      function at(T) {
        const U=add(scale(-T,b),[-i,-j]);
        const V=add(scale(T,a),[-k,-l]);
        return norm(add(mul(U,U),mul(V,add(mul(a,U),mul(b,V)))));
      }
      const c0=at(0), c4=checked(norm(b)**2);
      const c2=checked((at(1)+at(-1))/2-c0-c4);
      const r=checked((at(1)-at(-1))/2);
      const c3=checked(((at(2)-at(-2))/4-r)/3);
      return [c0,r-c3,c2,c3,c4];
    }
    function unitCircle([d,c,b2,a3,h]) {
      if (h!==4) throw Error("leading coefficient");
      return d===4 && c===a3 && Math.abs(a3)<=16 &&
        checked(a3*a3-16*(b2-8))>=0 && 8+b2>=2*Math.abs(a3);
    }
    const beta2=scale(-1,b).concat(a);
    const excluded=polynomial(beta2);
    const hits=[];
    let tested=0;
    for (const i of [-1,1]) for (let j=-2;j<=2;j++)
      for (let k=-2;k<=2;k++) for (let l=-2;l<=2;l++) {
        const mu=[i,j,k,l], P=polynomial(mu);
        tested++;
        if (unitCircle(P)) hits.push({mu,P,power:name!=="orders" || (j+l)%3===0});
      }
    emit({name,tested,hits,beta2,excluded,critical:unitCircle(excluded)});
    if (Date.now()>deadline) throw Error("time bound");
  }
}
if (typeof module !== "undefined" && require.main===module)
  towers(row=>console.log(JSON.stringify(row)));
