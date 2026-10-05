# FALC11/02 bounded word-level adversary check

Prerecorded: 2026-10-04 (America/Los_Angeles), before execution.

## Purpose

Test one narrow discriminator suggested by LGP/R0:

> Does high cyclic factor complexity / phase uniqueness at the one-third odd-step
> horizon already force nontrivial complementary-numerator gcd content?

This is an adversarial **word-level** check only. A sampled word is not called an
integer cycle unless the full root divisibility condition is separately verified.
The check is intended to find controls or sharpen the next analytic predicate,
not to prove generic existence/nonexistence.

## Domain and exact predicates

- Odd-step counts: integers `15 <= u <= 30`.
- Gap alphabet: `g_t in {0,1}`, so exponents `e_t=g_t+1 in {1,2}`.
- Require `0<z=sum g_t<u`, `D=2^(u+z)-3^u>0`, and cyclic gap word primitive.
- Horizon: `k=floor(u/3)`.
- Require all cyclic length-k gap factors pairwise distinct for the strongest
  searched control. Also retain the best result if full uniqueness is absent.
- For every phase t, compute exact positive block numerators
  `C_t^(k)` and `C_(t+k)^(u-k)`, then
  `H_t=gcd(C_t^(k),C_(t+k)^(u-k))`.
- Record count `N1=#{t:H_t=1}`, the complete H_t list for any
  all-coprime fixture, and best `N1/u` among phase-unique fixtures.

## Numerical / resource limits

- Python standard library only; exact integer arithmetic.
- Deterministic PRNG seed: 11042026.
- At most 5,000 sampled words per u, `15 <= u <= 30`.
- Stop early at a given u if a primitive, positive-D, fully
  length-k-unique word with `H_t=1` for every phase is found.
- No dependency installation, external service, central run, paid call or worker.

## Environment / command

Run in the chat Python environment, Python standard library only. Executed logic:

    import math, random
    SEED=11042026; SAMPLES=5000; rng=random.Random(SEED)
    def primitive(a):
        u=len(a)
        for d in range(1,u):
            if u%d==0 and all(a[i]==a[i%d] for i in range(u)): return False
        return True
    def factor(a,t,k):
        u=len(a); return tuple(a[(t+j)%u] for j in range(k))
    def numerator_from_gaps(a,t,k):
        u=len(a); S=0; C=0
        for j in range(k):
            C += pow(3,k-1-j)*pow(2,S)
            S += 1+a[(t+j)%u]
        return C
    for u in range(15,31):
        k=u//3; best=None; found=None
        for _ in range(SAMPLES):
            a=[rng.randrange(2) for _ in range(u)]; z=sum(a)
            if not (0<z<u): continue
            if pow(2,u+z) <= pow(3,u): continue
            if not primitive(a): continue
            fs=[factor(a,t,k) for t in range(u)]
            unique=(len(set(fs))==u)
            H=[]
            for t in range(u):
                A=numerator_from_gaps(a,t,k)
                B=numerator_from_gaps(a,(t+k)%u,u-k)
                H.append(math.gcd(A,B))
            n1=sum(h==1 for h in H)
            if unique and (best is None or n1>best[0]): best=(n1,a,H)
            if unique and n1==u: found=(a,H); break
        print(u,k,found,best)

## Outcomes

Pending execution.
