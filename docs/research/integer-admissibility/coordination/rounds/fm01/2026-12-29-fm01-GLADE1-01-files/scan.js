"use strict";
const emit=typeof checkpoint==="function"?checkpoint:console.log;
const startTime=Date.now(), cap40=10n**40n;
function fastExit([a,b,c,d]) {
    let x=a,y=b,z=c,w=d, tick=1;
    for(let t=0;t<100000;t++) {
        if(a>cap40||b>cap40||c>cap40||d>cap40||a< -cap40||b< -cap40||c< -cap40||d< -cap40)
            return true;
        if(t && a===x && b===y && c===z && d===w) return false;
        if(t===tick) { x=a; y=b; z=c; w=d; tick*=2; }
        const j=(a+b)>>1n;
        if((a^b)&1n) {
            const q=j+c-d;
            [a,b,c,d]=[1n+j-2n*b-c-d,q+a+1n,q,b-j+c+d];
        } else {
            const h=a-j;
            [a,b,c,d]=[h+c+d,j-c+d,-j-d,h+c];
        }
    }
    return false;
}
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
        if(fastExit(start)) exits++;
        else for(;t<100000;t++) {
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
            if(n===900 && (exits!==881||returns!==19||reach26!==16||radii.join()!=="11,55,15"))
                throw Error("prior checkpoint mismatch");
            if(Date.now()-startTime>480000) throw Error("time");
        }
    }
}
panel(0n);
