"use strict";
// BI01 GCR6/02. No inputs. Each output line is one exact checkpoint.
function review(emit) {
  const stop = Date.now() + 60000;
  function timed() {
    if (Date.now() > stop) throw Error("time bound");
  }
  function wt(x) {
    let n = 0;
    while (x) { x &= x - 1; ++n; }
    return n;
  }
  // The longest word has 16 bits. Include the initial row, exclude its repeat.
  for (const [p,tri] of [[1,0],[2,0],[4,0],[8,0],[16,0],[8,1]]) {
    const mask = (1 << p) - 1;
    const next = x => (x ^ (x << 1) ^ (tri ? x << 2 : 0)) & mask;
    const orbit = new Set();
    let x = 1;
    for (let i=0; i<p; i++) { orbit.add(x); x = next(x); }
    const state = {p,tri,units:0,orbit:orbit.size,min:null,firstMin:null,
      ties:0,outMin:null,firstOut:null,outTies:0,firstMismatch:null,firstPeriodError:null};
    for (let v=1; v<=mask; v+=2) {
      let y=v, sum=0, period=0;
      for (let t=0; t<p; t++) {
        sum += wt(y);
        y = next(y);
        if (y===v && !period) period=t+1;
      }
      state.units++;
      if (period!==p && state.firstPeriodError===null) state.firstPeriodError={v,period};
      if (state.min===null || sum<state.min) {
        state.min=sum; state.firstMin=v; state.ties=0;
      }
      if (sum===state.min) state.ties++;
      const inside = orbit.has(v);
      if (!inside) {
        if (state.outMin===null || sum<state.outMin) {
          state.outMin=sum; state.firstOut=v; state.outTies=0;
        }
        if (sum===state.outMin) state.outTies++;
      }
      const goal = 3 ** Math.log2(p);
      if ((sum<goal || ((sum===goal)!==inside)) && state.firstMismatch===null)
        state.firstMismatch = {v,sum,inside};
      if (state.units%8192===0 || v===mask) { emit({...state}); timed(); }
    }
  }
  // Integer coefficient polynomials, constant first. All arrays in the
  // determinant are lists of columns. Scalar entries are constant polynomials.
  const exact = n => {
    if (!Number.isSafeInteger(n)) throw Error("integer bound");
    return n;
  };
  function add(x,y) {
    return Array.from({length:Math.max(x.length,y.length)},
      (_,i)=>exact((x[i]??0)+(y[i]??0)));
  }
  const scale = (c,x) => x.map(t=>exact(c*t));
  function mul(x,y) {
    let z = [0];
    for (let j=0; j<x.length; j++) z=add(z,Array(j).fill(0).concat(scale(x[j],y)));
    return z;
  }
  function det(cols) {
    if (!cols.length) return [1];
    let total = [0];
    for (let i=0; i<cols.length; i++) {
      const minor = cols.slice(1).map(col=>col.filter((_,j)=>j!==i));
      total=add(total,scale(i%2 ? -1 : 1,mul(cols[0][i],det(minor))));
    }
    return total;
  }
  const scalarDet = cols => det(cols.map(col=>col.map(t=>[t])))[0];
  const cramer = (cols,rhs) => {
    const den=scalarDet(cols);
    if (!den) throw Error("singular basis");
    const num=cols.map((_,j)=>scalarDet(cols.map((c,i)=>i===j ? rhs : c)));
    return {num,den,integral:num.every(n=>n%den===0)};
  };
  // z^2 = s z + t, beta^2 = a beta - b. Basis 1,z,beta,z beta.
  const one=[1,0,0,0], z=[0,1,0,0], beta=[0,0,1,0], zb=[0,0,0,1];
  const basis=[one,z,beta,zb];
  const fixtures=[
    ["tower",1,-2,[0,0],[0,1],[-1,1,0,0]],
    ["orders",1,-2,[-2,1],[0,1],[-1,1,2,0]],
    ["CM",0,2,[1,0],[2,1],[-1,-1,-1,0]]
  ];
  for (const [tag,s,t,a,b,mu] of fixtures) {
    const prod = ([h,i],[j,k]) => [exact(h*j+t*i*k),exact(i*j+h*k+s*i*k)];
    function times(x,y) {
      const u=x.slice(0,2),v=x.slice(2),w=y.slice(0,2),l=y.slice(2);
      const vl=prod(v,l);
      return add(prod(u,w),scale(-1,prod(b,vl))).concat(
        add(add(prod(u,l),prod(v,w)),prod(a,vl)));
    }
    const matrix = w => basis.map(e=>times(w,e));
    const B=matrix(beta), M=matrix(mu), square=times(beta,beta), C=matrix(square);
    const power=[one,beta,square,times(square,beta)];
    const pencil = M.map((col,j)=>col.map((n,i)=>[-n,C[j][i]]));
    emit({tag,nBeta:scalarDet(B),nMu:scalarDet(M),poly:det(pencil),
      muInPowers:cramer(power,mu),oddInLarger:cramer(B,add(mu,scale(-1,one)))});
    timed();
  }
}
if (typeof module !== "undefined" && require.main===module)
  review(row=>console.log(JSON.stringify(row)));
