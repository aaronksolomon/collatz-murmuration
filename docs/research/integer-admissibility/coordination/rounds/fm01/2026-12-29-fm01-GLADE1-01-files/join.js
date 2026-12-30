"use strict";
const emit=typeof checkpoint==="function"?checkpoint:console.log;
const startTime=Date.now();
const H=z=>z.reduce((h,t)=>h>t && h>-t?h:t<0n?-t:t,0n);
function step(z,sign) {
    let [a,b,c,d]=z;
    if(sign) {
        if(a&1n) [a,b,c,d]=[1n+sign*(a+2n*c),sign*(b+2n*d),-sign*a,-sign*b];
        if(a&1n) throw Error("tower parity");
        return [b,c+a/2n,d,-a/2n];
    }
    // -i*conj(beta)^2 = (-2*tau)+i*(-3+tau).
    if((a+b)&1n) {
        [a,b,c,d]=[1n+4n*c+3n*b+2n*d,4n*d-3n*a-2n*c,
                    -2n*a-2n*c-b+2n*d,-2n*b-2n*d+a-2n*c];
    }
    if((a+b)&1n) throw Error("opposed parity");
    return [(a-b)/2n+c+d,(a+b)/2n-c+d,-(a+b)/2n-d,(a-b)/2n+c];
}
function panel(sign) {
    const cap=sign?10n**60n:10n**40n, name=sign===1n?"T+":sign?"T-":"O-i";
    let n=0,exits=0,timeout=0,returns=0,reach26=0, witness=null;
    const periods={}, rings=new Set(), radii=[];
    for(let i=0;i<2401;i++) {
        const start=[1,7,49,343].map(p=>BigInt(Math.floor(i/p)%7-3));
        if(!H(start)) continue;
        let z=start,seen=new Map(),t=0;
        for(;t<100000;t++) {
            const key=z.join(",");
            if(seen.has(key)) {
                returns++;
                const period=t-seen.get(key);
                let rep=key,best=H(z),y=z;
                for(let j=0;j<period;j++) {
                    if(y.join(",")<rep) rep=y.join(",");
                    if(H(y)<best) best=H(y);
                    y=step(y,sign);
                }
                if(y.join(",")!==key) throw Error("cycle");
                if(period===26) {
                    reach26++;
                    if(best>3n && !witness) witness={start,tail:seen.get(key),point:z,best};
                }
                if(!rings.has(rep)) {
                    rings.add(rep);
                    periods[period]=(periods[period]||0)+1;
                    if(period===26) radii.push(Number(best));
                }
                break;
            }
            if(H(z)>cap) { exits++; break; }
            seen.set(key,t);
            z=step(z,sign);
        }
        if(t===100000) timeout++;
        if(++n%100===0) {
            if(n!==exits+timeout+returns) throw Error("missing outcome");
            emit(JSON.stringify({name,n,exits,timeout,returns,reach26,periods,radii,witness},
                (_,v)=>typeof v==="bigint"?v.toString():v));
            if(Date.now()-startTime>300000) throw Error("time");
        }
    }
}
for(const s of [1n,-1n,0n]) panel(s);
