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
