# ORCA13 / CR13 / 01 — bounded corroboration prerecord

- Owner: ORCA13; active resumed invocation, 2026-10-09 America/Los_Angeles.
- Research discriminator: whether distinct canonical legal service vectors in the minimal-spacing \(a=1,R=1,D_*=D\) rows can have the same endpoint *residue* modulo \(D\), without assuming target zero or actual integer cycles. This probes the scope of a proposed deep-delay anti-cancellation theorem and searches for one shallow-mode counterexample to global injectivity.
- **Authorized class:** bounded local supporting check for the explicitly active CR13 mathematical attempt. No paid/external jobs or installations.
- **Exact domain:** integer \(4\le u\le14\); \(n=\lfloor u\log_2 3\rfloor+1\), \(k=n-u\), only \(u<n<2u\), \(D=2^n-3^u>0\). For robust exactness compute the minimal positive \(n\) with \(2^n>3^u\) using integer arithmetic rather than floating point.
- **Population:** all nondecreasing \(v=(v_0,\ldots,v_{k-1})\) with \(p_j=\lceil(j+1)u/k\rceil\le v_j\le u\), up to 100,000 service profiles per row; stop any row on the cap and mark truncated. No extrapolation of finite results to all rows or positive cycles.
- **Predicate/outputs:** exact integer \(F(t)=2^t3^{u-t}\); mass \(S(v)=\sum_j 2^j(F(p_j)-F(v_j))\); group by \(S\bmod D\). Record number of profiles, number of residue collisions, first pair with distinct profiles if one appears, and its first-difference \(2\)-valuation and delays. Cross-check the exact difference via integer arithmetic. Check candidate exposure bound against the exact \(D\); never infer that a residue collision attains target zero.
- **Command/environment:** execute a short Python stdlib-only in-memory script (Python 3 version reported by runtime), deterministic recursive service-vector enumeration, exact integer arithmetic, row/profile caps above; no packages or network. One pass, terminate after bounded rows.
- **Limits:** at most 11 rows, 100,000 profiles each, max 1.1 million exact evaluations, at most 60 seconds runtime; no long search. Preserve any interesting witness explicitly in this run.md.
- **Status:** preregistered; no experiment executed as of this record.


## Recorded results — completed after preregistration

- Executed an exact-integer, standard-library Python 3.13.5 pass. Wall time approximately 0.11 s. Python version differs from repository target 3.12 but integer behavior is stable. No third-party dependencies, installations, paid calls, background jobs, files outside this record, or network were used.
- Completed the entire predeclared \(u=4,\ldots,14\) population, using least \(n\) satisfying \(2^n>3^u\) by integer comparison, \(a=1\), \(D>0\), and sorted legal service vectors. Total **55,319** enumerated; no row approached the 100,000-vector cap.
- Rows \(u=4,5,6,7,8,9,10,11,12,13,14\) had respectively \(5,7,23,66,99,377,525,1768,7229,9690,35530\) vectors. Repeated-residue encounters were \(0,0,0,0,0,0,4,0,0,2,0\). (These count second-or-later appearances of an existing residue in deterministic enumeration; they are **not** unconditional numbers of pairwise collisions.)
- On \(u=13,n=21,k=8,D=502829\), **prime** by exact trial division for all \(2\le d\le\lfloor\sqrt D\rfloor\), the first nontrivial collision has \(v=(2,5,9,13,13,13,13,13)\), \(w=(5,5,5,7,9,10,13,13)\), \(S(v)=2982048\), \(S(w)=970732\), difference \(-2011316=-4D\). Independently reconstructed numerators \(\rho(v)=2823167\), \(\rho(w)=4834483\) share the **nonzero** residue \(309022\bmod D\), with positive rational roots differing by \(4\). Earliest index \(j_0=0\), minimum time \(t_0=2\), latest mismatch \(V=13\); observed \(\nu_2(\Delta S)=j_0+t_0=2\).
- On \(u=10,n=16,k=6,D=6487\), first repeated residue pair \(v=(2,5,9,10,10,10)\), \(w=(5,5,5,7,10,10)\) yields numerators \(98797,124745\); difference \(25948=4D\), shared nonzero residue \(1492\), \(\nu_2(\Delta S)=2\).
- At \(u=13\), the row-adaptive delay threshold \(T=7\) meets \(k2^{n-1}(2/3)^T<D\), whereas \(T=6\) does not. Pair \(v'=(10,13,13,13,13,13,13,13)\), \(w'=(11,12,13,13,13,13,13,13)\) has opposite-sign changes in two service positions with both minimum delays 8 and equal clipped transcript \(\pi_7\), but \(S(v')=4199628\), \(S(w')=4200652\); difference \(1024<D\), so no reduced-residue collision.
- These are **finite rational legal profiles**, not actual nontrivial integer cycles, and not a count/density/probability assertion for the genuine zero fiber. Analytic theorem and strongest-prior comparison are in [ORCA13/02](../2026-10-09-cr13-ORCA13-02-work.md).

**Reproducer** (the executed pass used equivalent recursive generation and a dictionary retaining the first profile at each residue; the code below gives the published counts):

~~~python
def minimal_n(u: int) -> int:
    n = u + 1
    while (1 << n) <= 3 ** u:
        n += 1
    return n

def vectors(p: list[int], u: int, j: int = 0, lo: int = 0, prev=()):
    if j == len(p):
        yield prev
    else:
        for t in range(max(p[j], lo), u + 1):
            yield from vectors(p, u, j + 1, t, prev + (t,))

for u in range(4, 15):
    n = minimal_n(u)
    if not (u < n < 2 * u):
        continue
    k, D = n - u, (1 << n) - 3 ** u
    p = [((j + 1) * u + k - 1) // k for j in range(k)]
    F = [(1 << t) * 3 ** (u - t) for t in range(u + 1)]
    baseline = sum((1 << j) * F[p[j]] for j in range(k))
    residues = {}
    collisions = count = 0
    for v in vectors(p, u):
        S = baseline - sum((1 << j) * F[v[j]] for j in range(k))
        r = S % D
        if r in residues:
            collisions += 1
        else:
            residues[r] = v
        count += 1
        if count >= 100000:
            break
    print(u, n, D, count, collisions)
~~~

**Next:** no further numerical work currently preregistered. A proposed larger row or additional filter would require a fresh bounded prerecord. No external compute executed.
