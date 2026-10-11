#!/usr/bin/env python3
"""CR14 KITE14/04 preregistered exact finite two-seam calibration; stdlib only."""
import itertools
import json
import math
import platform
import time
from collections import Counter
from pathlib import Path

T0 = time.perf_counter()
MAX_SECONDS = 20

def factors(n):
    a = []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            a.append(d)
            if d*d != n:
                a.append(n // d)
    return sorted(a)

def block(e):
    E = sum(e)
    B = sum((1 << sum(e[:j])) * (3 ** (len(e)-j-1)) for j in range(len(e)))
    return 1 << E, 3 ** len(e), B

def path(e, x):
    """Return assigned interior, odd actual outgoing endpoint, or None."""
    states = []
    if x <= 0 or x % 2 == 0:
        return None
    for ej in e:
        states.append(x)
        val = 3*x+1
        if val % (1 << ej) or (val // (1 << ej)) % 2 == 0:
            return None
        x = val // (1 << ej)
    return states, x

def v2(x):
    k = 0
    while x % 2 == 0:
        k += 1
        x //= 2
    return k

def prim_cont(e):
    u = len(e)
    n = sum(e)
    if not (u < n < 2*u and (1 << n) > 3 ** u and math.gcd(u,n-u)==1):
        return None
    E = 0
    L = []
    for t in range(u):
        h = (t*n)//u - E
        if h < 0:
            return None
        L.append(h)
        E += e[t]
    assert E == n
    return L

def mechanical_rho(u,n):
    return sum((1 << (t*n//u)) * (3 ** (u-1-t)) for t in range(u))

def classify(e,cut,d,dprime,D,P1,A1,B1,P2,A2,B2,L,M_num):
    if ((P1*d + A2*B1) % D or (P2*dprime + A1*B2) % D):
        return None
    x = (P1*d + A2*B1) // D
    y = (P2*dprime + A1*B2) // D
    left = path(e[:cut], x)
    right = path(e[cut:], y)
    assert left is not None and right is not None, ("D1 odd path failed",e,cut,d)
    X = left[0] + right[0]
    z, w = left[1], right[1]
    Tvals = [(3*t+1) >> v2(3*t+1) for t in X]
    assert all(v2(3*t+1)==e[j] for j,t in enumerate(X)), ("valuation failed",e,cut,d)
    assert Tvals[cut-1]==z and Tvals[-1]==w
    assert math.prod(Tvals)==math.prod(X)==math.prod(left[0]) * math.prod(right[0])
    assert z*w == x*y
    canonical = d==B2 and dprime==B1
    assert canonical == (z==y and w==x)
    G = math.gcd(z,y)
    a,b = z//G, y//G
    assert math.gcd(a,b)==1 and x%a==0 and w%b==0
    assert a|0 == a  # harmless integer identity / sanity
    assert B1%a==0 and B2%b==0
    assert math.gcd(x,z) * b == math.gcd(y,w) * a
    assert d == a*(B2//b) and dprime == b*(B1//a)
    capdiff = [((1 << (h+1))*M_num - D*t) for h,t in zip(L,X)]
    caps = all(q>0 for q in capdiff)
    primes3 = all(t%3 for t in X)
    distinct = len(set(X))==len(X)
    above1 = min(X)>1
    rootmin = X[0]<min(X[1:])
    return dict(e=list(e),u=len(e),n=sum(e),cut=cut,D=D,d=d,dprime=dprime,
                a=a,b=b,x=x,y=y,z=z,w=w,states=X,canonical=canonical,
                cap=caps,capmin_diff=min(capdiff),
                cap_prime_distinct=caps and primes3 and distinct and above1,
                rootmin=rootmin,upper_root=(D*X[0]<M_num),
                K_basin=(min(X)>(1<<71)),max_height=max(L))

def run():
    c = Counter()
    samples = {}
    for u in range(5,10):
        for e in itertools.product((1,2),repeat=u):
            L = prim_cont(e)
            if L is None:
                continue
            c["canonical_words"] += 1
            n = sum(e); D = (1<<n) - 3**u
            M_num = mechanical_rho(u,n)
            for cut in range(1,u):
                c["cuts"] += 1
                P1,A1,B1 = block(e[:cut])
                P2,A2,B2 = block(e[cut:])
                N=B1*B2
                for d in factors(N):
                    c["divisors_tested"] += 1
                    dp=N//d
                    q=classify(e,cut,d,dp,D,P1,A1,B1,P2,A2,B2,L,M_num)
                    if q is None: continue
                    c["balanced"] += 1
                    if q["canonical"]: c["canonical_balanced"] += 1
                    else: c["noncanonical_balanced"] += 1
                    c["cap"] += int(q["cap"])
                    c["cap_3free_distinct_gt1"] += int(q["cap_prime_distinct"])
                    c["cap_3free_distinct_gt1_rootmin"] += int(q["cap_prime_distinct"] and q["rootmin"])
                    c["cap_3free_distinct_gt1_rootmin_underM"] += int(q["cap_prime_distinct"] and q["rootmin"] and q["upper_root"])
                    c["K_basin"] += int(q["K_basin"])
                    for key,enabled in [
                        ("first_balanced",True),
                        ("first_noncanonical",not q["canonical"]),
                        ("first_noncanonical_cap",not q["canonical"] and q["cap"]),
                        ("first_noncanonical_cap_clean",not q["canonical"] and q["cap_prime_distinct"]),
                        ("first_noncanonical_rootmin",not q["canonical"] and q["cap_prime_distinct"] and q["rootmin"]),
                    ]:
                        if enabled and key not in samples: samples[key] = q
                if time.perf_counter()-T0 > MAX_SECONDS:
                    raise TimeoutError("Prereg wall clock maximum")
    # Prior exact control outside binary search; independently verify D1/D2 arithmetic.
    prior=(1,1,2,1,3);cut=2
    L=prim_cont(prior)
    priorcheck=classify(prior,cut,145,1,13,4,9,5,64,27,29,L,mechanical_rho(5,8))
    assert priorcheck is not None and priorcheck["states"]==[55,83,25,19,29]
    return dict(scope="binary e, u=5..9, canonical, gcd(u,n-u)=1, D>0",
                counts=dict(c),samples=samples,known_prior=priorcheck,
                elapsed_sec=round(time.perf_counter()-T0,5),
                python=platform.python_version(),complete=True)

if __name__=="__main__":
    try:
        result=run()
    except BaseException as ex:
        result=dict(complete=False,error=repr(ex),
                    elapsed_sec=round(time.perf_counter()-T0,5),
                    python=platform.python_version())
        raise
    finally:
        if "result" in locals():
            output=Path("/mnt/data/kite14_two_seam_output.json")
            output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
            print(json.dumps(result,indent=2,sort_keys=True))
