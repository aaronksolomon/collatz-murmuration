"use strict";
// Separate check. Use 1,i,tau,i*tau (O) or powers of alpha (T).
const emit = typeof checkpoint === "function" ? checkpoint : console.log;
const startTime = Date.now();
function orders([a,b,c,d]) {
    const s=a*a+a*c+2n*c*c+b*b+b*d+2n*d*d,v=b*c-a*d;
    function log2floor(w) {
        function atLeast(k) {
            const m=1n<<BigInt(Math.max(0,-k)), r=(1n<<BigInt(Math.max(k,0)))-m*s;
            const sq=7n*w*w*m*m;
            return w>=0n ? (r<=0n || sq>=r*r) : (r<0n && sq<=r*r);
        }
        let hi=s.toString(2).length+2,lo=-hi;
        while(hi-lo>1) {
            const m=Math.floor((hi+lo)/2);
            if(atLeast(m)) lo=m; else hi=m;
        }
        return lo;
    }
    return [log2floor(v),log2floor(-v)];
}
function panel(name) {
    const T=name[0]==="T", sign=name[1]==="+"?1n:-1n;
    const cap=T?10n**60n:10n**40n,r=T?3:1,k=2*r+1;
    let exits=0,cycles=0,timeout=0;
    const rows=[];
    for(let i=0;i<k**4;i++) {
        const start=[1,k,k*k,k**3].map(p=>BigInt(Math.floor(i/p)%k-r));
        if(!start.some(x=>x!==0n)) continue;
        let [a,b,c,d]=start, odd=0, max=0,min=0,hit=0;
        let anchor=start,next=1,periodic=false;
        for(let t=0;t<100000;t++) {
            if(!hit) {
                if(t && a===anchor[0] && b===anchor[1] && c===anchor[2] && d===anchor[3]) {
                    periodic=true; break;
                }
                if(t===next) { next*=2; anchor=[a,b,c,d]; }
                if(a>cap||a< -cap||b>cap||b< -cap||c>cap||c< -cap||d>cap||d< -cap) hit=t;
            }
            if(T) {
                if(a&1n) {
                    odd++;
                    const p=sign*(a+2n*c)+1n;
                    [a,b,c,d]=[sign*(b+2n*d),(p>>1n)-sign*a,-sign*b,-(p>>1n)];
                } else [a,b,c,d]=[b,c+(a>>1n),d,-(a>>1n)];
            } else {
                if((a^b)&1n) {
                    odd++;
                    [a,b,c,d]=[1n+sign*(3n*a+2n*c-4n*d),sign*(3n*b+2n*d+4n*c),
                               sign*(2n*c-a+2n*b+2n*d),sign*(2n*d-b-2n*a-2n*c)];
                }
                const h=(a-b)>>1n,j=(a+b)>>1n;
                [a,b,c,d]=[h+c+d,j-c+d,-j-d,h+c];
            }
            const W=2*odd-t-1;
            min=Math.min(min,W); max=Math.max(max,W);
        }
        if(periodic) {cycles++; continue;}
        if(!hit) {
            // A long cycle may have gone undetected by the anchor. Recheck only here.
            const states=new Set(); let [x,y,z,w]=start;
            if(!T) throw Error("unexpected opposed timeout");
            for(let t=0;t<100000;t++) {
                const key=[x,y,z,w].join(",");
                if(states.has(key)) {periodic=true; break;}
                states.add(key);
                if(x&1n) [x,y,z,w]=[1n+sign*(x+2n*z),sign*(y+2n*w),-sign*x,-sign*y];
                [x,y,z,w]=[y,z+x/2n,w,-x/2n];
            }
            if(periodic) {cycles++; continue;}
            timeout++;
        } else exits++;
        const row=[i,odd,max-min,hit,...(T?[]:orders([a,b,c,d]))];
        rows.push(row);
        if(rows.length%10===0) emit(JSON.stringify({name,i,cycles,exits,timeout,row}));
        if(Date.now()-startTime>480000) throw Error("time");
    }
    const ranges=rows[0].map((_,i)=> {
        const sorted=rows.slice().sort((a,b)=>a[i]-b[i]);
        return [sorted[0],sorted.at(-1)];
    });
    emit(JSON.stringify({name,cycles,exits,timeout,above60:rows.filter(z=>z[1]>60000).length,
                         ranges:ranges.slice(1),rows}));
}
for (const name of (typeof selection==="string"?[selection]:["O+","O-","T+","T-"])) panel(name);
