# BI01 · GALENA1/02 · Exact run record

## Run 1 · preregistration, 2026-12-20 Pacific

Integers, pointwise, the two specific orders. Test the newly frozen inequality
$$
\Delta_k=\min_{0\le s<t\le B}\|(p^{t-s}-1)q^k/p^t\|\ \ge\ 1/(p^2 k^{7/2}),\quad B=\lfloor\log_p(q^k)\rfloor.
$$
All $2\le k\le2048$ for $(p,q)=(2,3),(3,2)$, dependent control $(2,4)$ to 32 and analytic polynomial control in the report. Fractional parts over a common denominator are sorted with wraparound, then the winning pair is checked via the direct integer numerator at each exponent. All pairs are also checked independently through 48. A single negative difference $p^4 k^7\Delta_k^2-1$ refutes the corresponding statement. Output columns are $p,q,K$, cumulative points, represented unordered cut pairs, number of violating exponents, first violation, earliest minimizer $(k,s,t)$ of $p^4 k^7\Delta_k^2$, and the floor of one million times that minimum. Checkpoints 32, 512, 1024 and limit as applicable. No random sampling or word frequency test.

One process on Darwin arm64, /usr/bin/python3 3.9.6, standard library. Command `/usr/bin/timeout 220 /usr/bin/python3 work/galena02_cuts.py` after copying the following source to scratch. Wall cap 220 s, inner alarm 200 s, 1 GB data limit, at most 3,248 points for any word. No other process or retained dataset.

```python
import resource
import signal
signal.alarm(200)
resource.setrlimit(resource.RLIMIT_DATA, (1000000000, 1000000000))

def scan(p, q, limit):
    D, B, points, pairs, bad, first = 1, 0, 0, 0, 0, None
    best = None
    for k in range(2, limit+1):
        N = q ** k
        while p*D <= N:
            B += 1
            D *= p
        assert D == p**B <= N < p*D and B >= 1
        z, v = N % D, []
        for s in range(B, -1, -1):
            v.append((z, s))
            z = p*z % D
        v.sort()
        points += B+1
        pairs += B*(B+1)//2
        v.append((v[0][0]+D, v[0][1]))
        gap, s, t = min((v[i+1][0]-v[i][0],v[i][1],v[i+1][1]) for i in range(B+1))
        s, t = sorted((s,t))
        residue = (p**(t-s)-1)*N % p**t
        assert gap == p**(B-t)*min(residue, p**t-residue)
        if k <= 48:
            direct = [(N % (p**j))*p**(B-j) for j in range(B+1)]
            assert gap == min(min((a-b)%D,(b-a)%D) for j,a in enumerate(direct) for b in direct[:j])
        num, den = p**4*k**7*gap**2, D**2
        if num < den:
            bad += 1
            if first is None:
                first = (k,s,t)
        if best is None or num*best[1] < den*best[0]:
            best = (num, den, k, s, t)
        if k in (32,512,1024,limit):
            print(p,q,k,points,pairs,bad,first,best[2:],10**6*best[0]//best[1],flush=True)

for triple in [(2,4,32),(2,3,2048),(3,2,2048)]:
    scan(*triple)
```

**Outcome 1.** The host rejected setting the data limit at line 4 with `ValueError` before the scan started. No observations or counters.

## Run 2 · preregistration

Same inputs, domain, predicate, counters, controls, environment, alarm and wall limit as run 1. Check peak resident memory before each word and stop above 1 GB. At most 3,248 short integer pairs plus sorting storage per word. Print peak bytes at exit. Use `/usr/bin/timeout 220 /usr/bin/python3 work/galena02_cuts2.py` with the following source.

```python
import resource
import signal
signal.alarm(200)


def scan(p, q, limit):
    D, B, points, pairs, bad, first = 1, 0, 0, 0, 0, None
    best = None
    for k in range(2, limit+1):
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 1000000000:
            raise MemoryError("1 GB working set")
        N = q ** k
        while p*D <= N:
            B += 1
            D *= p
        assert D == p**B <= N < p*D and B >= 1
        z, v = N % D, []
        for s in range(B, -1, -1):
            v.append((z, s))
            z = p*z % D
        v.sort()
        points += B+1
        pairs += B*(B+1)//2
        v.append((v[0][0]+D, v[0][1]))
        gap, s, t = min((v[i+1][0]-v[i][0],v[i][1],v[i+1][1]) for i in range(B+1))
        s, t = sorted((s,t))
        residue = (p**(t-s)-1)*N % p**t
        assert gap == p**(B-t)*min(residue, p**t-residue)
        if k <= 48:
            direct = [(N % (p**j))*p**(B-j) for j in range(B+1)]
            assert gap == min(min((a-b)%D,(b-a)%D) for j,a in enumerate(direct) for b in direct[:j])
        num, den = p**4*k**7*gap**2, D**2
        if num < den:
            bad += 1
            if first is None:
                first = (k,s,t)
        if best is None or num*best[1] < den*best[0]:
            best = (num, den, k, s, t)
        if k in (32,512,1024,limit):
            print(p,q,k,points,pairs,bad,first,best[2:],10**6*best[0]//best[1],flush=True)

for triple in [(2,4,32),(2,3,2048),(3,2,2048)]:
    scan(*triple)
print("peak bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
```

**Outcome 2.** Exit 0. Terminal output as returned, pending independent verification.

```text
2 4 32 1085 23405 31 (2, 0, 1) (2, 0, 1) 0
2 3 32 851 14364 0 None (2, 0, 3) 32000000
2 3 512 208404 56359250 0 None (2, 0, 3) 32000000
2 3 1024 832299 450217739 0 None (2, 0, 3) 32000000
2 3 2048 3326554 3599108344 0 None (2, 0, 3) 32000000
3 2 32 348 2275 0 None (2, 0, 1) 1152000000
3 2 512 83114 8931036 0 None (66, 30, 36) 216612786
3 2 1024 331623 71342486 0 None (66, 30, 36) 216612786
3 2 2048 1324824 570319951 0 None (66, 30, 36) 216612786
peak bytes 13352960
```

## Run 3 · preregistration

Independent implementation in the local V8 isolate with built-in BigInt. Command is the following function invoked once as `(fn)()` via functions.exec. Same predicate, checkpoints, domains and counters as run 2. Construct fractional residues from low digits upward by dividing the previous scaled fraction by the base and inserting the next digit. Verify winning residuals and check all pairs through 48 by direct modular differences. Tie-breaking for witnesses is lexicographic here. Check a 210 s wall budget every exponent. One word at a time, at most 3,248 pairs of a position and a nonnegative integer of at most 3,247 bits. Live arrays well below 100 MB, no files or network. The last output field is a decimal string. Cross-check counts and minima before drawing inferences.

```javascript
()=>{
 const time0=Date.now(), out=[];
 for(const [p,q,K] of [[2n,4n,32],[2n,3n,2048],[3n,2n,2048]]){
  let N=q, points=0, pairs=0, bad=0, first=null, win=null, a=0n,b=1n;
  for(let k=2;k<=K;k++){
   if(Date.now()-time0>210000)throw Error("time");
   N*=q;
   const W=N.toString(Number(p)), B=W.length-1, D=p**BigInt(B), high=D/p;
   let z=0n,V=[[z,0]];
   for(let j=1;j<=B;j++){
    z=z/p+BigInt(W[B-j+1])*high;
    V.push([z,j]);
   }
   points+=B+1; pairs+=B*(B+1)/2;
   V.sort((x,y)=>x[0]<y[0]?-1:x[0]>y[0]?1:0);
   let gap=D-V[B][0], s=0,t=V[B][1];
   for(let j=1;j<=B;j++){
    const g=V[j][0]-V[j-1][0];
    if(g<=gap){
     const i=Math.min(V[j][1],V[j-1][1]),h=Math.max(V[j][1],V[j-1][1]);
     if(g<gap||i<s||(i===s&&h<t)){gap=g;s=i;t=h}
    }
   }
   const T=p**BigInt(t), r=((p**BigInt(t-s)-1n)*N)%T;
   if(gap*T!==(r<=T-r?r:T-r)*D)throw Error('witness');
   if(k<=48){
    for(let i=0;i<B;i++)for(let j=i+1;j<=B;j++){
     const U=p**BigInt(j), u=(p**BigInt(j-i)-1n)*N%U;
     if((u<U-u?u:U-u)*D<gap*U)throw Error('pair');
    }
   }
   const num=p**4n*BigInt(k)**7n*gap*gap, den=D*D;
   if(num<den){bad++;if(!first)first=[k,s,t]}
   if(!win||num*b<den*a){win=[k,s,t];a=num;b=den}
   if([32,512,1024,K].includes(k))out.push([Number(p),Number(q),k,points,pairs,bad,first,win,String(1000000n*a/b)]);
  }
 }
 return out
}
```

**Outcome 3.** Completed without assertion failures. No retained dataset. The independent low-to-high construction agrees with run 2 at every checkpoint, including counters, witnesses and the scaled floor.

```text
[2,4,32,1085,23405,31,[2,0,1],[2,0,1],"0"]
[2,3,32,851,14364,0,null,[2,0,3],"32000000"]
[2,3,512,208404,56359250,0,null,[2,0,3],"32000000"]
[2,3,1024,832299,450217739,0,null,[2,0,3],"32000000"]
[2,3,2048,3326554,3599108344,0,null,[2,0,3],"32000000"]
[3,2,32,348,2275,0,null,[2,0,1],"1152000000"]
[3,2,512,83114,8931036,0,null,[66,30,36],"216612786"]
[3,2,1024,331623,71342486,0,null,[66,30,36],"216612786"]
[3,2,2048,1324824,570319951,0,null,[66,30,36],"216612786"]
```

Three run slots used, including the setup failure. Two completed runs. No extrapolation beyond the reported domain.
