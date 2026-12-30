"use strict";
// Basis 1,h,tau,h*tau, h=alpha (h^2=tau) or i (h^2=-1).
// Affine constants of two halves. All coordinate and norm operations are BigInt.
const emit = typeof checkpoint === "function" ? checkpoint : console.log;
const begin = Date.now();
const one = [1n,0n,0n,0n], zero = [0n,0n,0n,0n];
const add = (x,y) => x.map((v,i) => v+y[i]);
const neg = x => x.map(v => -v);
const eq = (x,y) => x.every((v,i) => v === y[i]);
const abs = v => v < 0n ? -v : v;
const height = z => z.map(abs).reduce((p,q) => p>q ? p : q);
function check(test) { if (!test) throw Error("inconsistent row"); }
function choose(n,k) {
    let c=1;
    for(let j=1;j<=k;j++) c=c*(n+1-j)/j;
    return c; // intermediate integers < 2^30
}
function rotateMin(word,m) {
    const mask=(1<<(2*m))-1;
    let t=word;
    for(let j=1;j<2*m;j++) {
        t=((t<<1)&mask) | (t>>(2*m-1));
        if(t<=word) return false; // also rejects imprimitive words
    }
    return true;
}
function panel(name,tower,twist) {
    function mul([a,b,c,d],[e,f,g,h]) {
        // (a+c*tau)+(b+d*tau)*h_base
        const p=a*e-2n*c*g,q=a*g+c*e+c*g,r=b*f-2n*d*h,s=b*h+d*f+d*h;
        return [tower?p-2n*s:p-r,a*f-2n*c*h+b*e-2n*d*g,
                tower?q+r+s:q-s,a*h+c*f+c*h+b*g+d*e+d*g];
    }
    const beta=tower?[0n,1n,0n,0n]:[-1n,-1n,0n,1n];
    const mu=mul(twist,tower?[1n,0n,-1n,0n]:[3n,0n,-1n,-2n]);
    const bp=[one],mp=[one],prim=[0];
    for(let k=1;k<=26;k++) { bp.push(mul(bp[k-1],beta)); mp.push(mul(mp[k-1],mu)); }
    let halves=[[zero,0,0]];
    for(let m=1;m<=13;m++) {
        const D=add(bp[2*m],neg(mp[m]));
        const [a,b,c,d]=D, dual=[a,-b,c,-d];
        const [p,r,q,s]=mul(D,dual);
        check(!r && !s);
        const adj=mul(dual,[p+q,0n,-q,0n]), norm=p*p+p*q+2n*q*q;
        check(norm>0n && eq(mul(adj,D),[norm,0n,0n,0n]));
        const key=z=>z.map(v=>((v%norm)+norm)%norm).join(",");
        halves=halves.flatMap(([z,k,w])=>[
            [z,k,w*2],[add(mul(mu,z),bp[m-1]),k+1,w*2+1]
        ]);
        const index=new Map(), byWeight=Array(m+1).fill(0);
        for(const [z,k,w] of halves) {
            const v=mul(adj,mul(mp[m-k],z));
            const id=k+":"+key(v);
            if(!index.has(id)) index.set(id,[]);
            index.get(id).push([v,w]);
            byWeight[k]++;
        }
        let total=0,hits=0,canonical=0,sample=null;
        const heights=[];
        for(const [z,k,w] of halves) {
            if(Date.now()-begin>180000) throw Error("wall limit");
            const v=mul(adj,mul(bp[m],z));
            const match=index.get((m-k)+":"+key(neg(v))) || [];
            total+=byWeight[m-k];
            hits+=match.length;
            if(m!==13) continue;
            for(const [u,y] of match) {
                const sum=add(u,v), root=sum.map(x=>x/norm);
                check(eq(mul(adj,mul(D,root)),sum));
                const word=(y<<m)+w;
                if(!rotateMin(word,m)) continue;
                canonical++;
                let point=root,best=root;
                for(let j=0;j<2*m;j++) {
                    const bit=(word>>(2*m-1-j))&1;
                    const num=bit ? add(mul(mu,point),one) : point;
                    // Verify each transition independently in the order.
                    const inv2=tower ? [0n,1n,0n,-1n] : [1n,1n,-1n,1n];
                    const dbl=mul(num,inv2);
                    check(dbl.every(x=>x%2n===0n));
                    point=dbl.map(x=>x/2n);
                    check(eq(mul(beta,point),num));
                    if(height(point)<height(best)) best=point;
                    check(eq(point,root)===(j===2*m-1));
                }
                const h=height(best);
                heights.push(h);
                if(!sample || h>sample.h) sample={h, best, root, word:word.toString(2).padStart(2*m,"0")};
            }
        }
        check(total===choose(2*m,m));
        let full=hits;
        for(let j=1;j<m;j++) if(m%j===0) full-=prim[j];
        check(full>=0 && full%(2*m)===0);
        prim[m]=full;
        const row={name,m,norm,hits,cycles:full/(2*m)};
        if(m===13) {
            check(canonical===row.cycles);
            heights.sort((a,b)=>a<b?-1:a>b?1:0);
            row.byRadius=[1n,2n,3n,5n,10n,100n,1000n].map(n=>heights.filter(h=>h<=n).length);
            row.extremes=heights.length?[heights[0],heights[heights.length-1]]:[];
            row.sample=sample;
        }
        emit(JSON.stringify(row,(_,v)=>typeof v==="bigint"?v.toString():v));
    }
}
const imag=[0n,1n,0n,0n];
for(const [label,isTower,phase] of [
    ["T+",true,one],["T-",true,neg(one)],["O+",false,one],
    ["O-",false,neg(one)],["O+i",false,imag],["O-i",false,neg(imag)]
]) panel(label,isTower,phase);
