# BISON10/08 NI-1 — Exact product without any literal incidence

Preregistered 2026-10-02 before execution. Git commit timestamp is authoritative. Owner: continuing BISON10; authority: explicit maintainer resume under wave3/r2 and frozen CR10 portable-tier rules.

## Competing mechanisms and fixed domain

Hypothesis being attacked: for a finite nonempty set S of positive odd 3-free integers greater than one, actual odd successors, successor injectivity and exact product already force S intersect f(S) to be nonempty.

Domain: every subset of X={x: 5<=x<=2000, x odd, 3 does not divide x}. Each x has its actual odd successor y=(3x+1)/2^v2(3x+1), and one Boolean selector. Impose simultaneously:

- exact product: for every prime appearing in any x or y, sum selectors*(vp(y)-vp(x))=0;
- source distinctness by Boolean selection;
- successor distinctness: two selected x cannot share y;
- zero literal incidence: selecting x and selecting any source equal to f(x) is forbidden;
- at least one selected source.

No primes are omitted. No separate witnesses per prime, free rational states, or interpolated product are allowed. Output all selected x, actual y, exact exponents and products; compute n=sum exponents, u=number of selected sources, z=n-u and gcd(n,u).

This is NOT a fixed-row cycle search or a claim of full CBR/AOP admissibility. Strong numerical cycle floors would reject this entire calibration; they are not hypotheses of the implication being tested. FALC's published product controls have internal incidences and do not decide the zero-incidence question. B2 has no exact product and likewise does not decide it. A found witness will be audited against further genealogy/phase/root conditions before any strengthened claim. Failure here will not be extrapolated.

## Algorithm

Standard-library exact factorization of these bounded integers. Deterministic Boolean depth-first search with interval propagation of the integer prime equations and binary exclusion clauses. Branch on the first highest-scoring unresolved variable, value 1 before 0; score is determined only by row/constraint incidence. A successful leaf is checked independently by direct exact integer products and actual successor recomputation. Initial controls validate simple binary equations and the preserved FALC product example.

Stop on the first verified witness, complete exhaustion, or any resource cap. Preserve counters and witness immediately. An interrupted search is unresolved, not empty.

## Numeric ceilings and execution

One CPU process; Python standard library only, no network/installation/new dependencies, paid calls or external jobs. One registered search; no enlargement by splitting.

- Source ceiling fixed at 2000; successor ceiling 3001.
- At most 100000 total input-candidate plus search-node visits.
- At most 10000000 metered factor/constraint operations.
- Internal wall limit 20 seconds; outer host call limit 30 seconds.
- Address-space cap 256 MiB; output cap 8 MiB.
- Checkpoint every 1024 search nodes and every 50000 operations; compact JSON state, not a claim of proof before terminal status.

Code: `code/nonincidence.py`.
Output: `results/ni-1.json`.
Checkpoint: `results/ni-1.checkpoint.json`.
Local command: `python3 -S nonincidence.py --output /mnt/data/bison10-wave3/ni-1.json`.

## Outcome routing

Verified nonincident exact-product integer witness: refutes ONLY the displayed implication; inspect induced row, canonical ordering and first unmet stronger premise. Preserve the small witness instead of adding a grid.

Exhaustive unsatisfiability: finite theorem only for this source ceiling and these constraints, subject to independent code/proof review; not a universal implication.

Cap/exception: preserve visited counts, domain and unresolved status. No increase in source bound or search budget is automatic.

Genuine-target inclusion: this is an adversarial test of a proposed intermediate implication, not an inclusion of all genuine cycles into a model forbidding their incidences. The all-incidences-omitted model retains every hypothesis of the proposed intermediate statement while negating only its conclusion. Wrong-phase matching cannot repair a witness with no literal incidence at all.
