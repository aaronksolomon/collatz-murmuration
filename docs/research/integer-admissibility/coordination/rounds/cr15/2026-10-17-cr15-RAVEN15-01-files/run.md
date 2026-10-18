# RAVEN15/01 bounded preregistration — ordinary one-step exact scalar compatibility

Owner: RAVEN15; 2026-10-17 America/Los_Angeles.
Role: adversarial candidate discovery, not an exclusion proof.
Intended first execution: local Python 3 with installed SciPy/HiGHS (no installs, network, external jobs or Lean).
Source: CR15 direct r3; AOP-R54 (product-only five-state witness), AOP-R56/R60 (two scalar filters), R61 (at-most-two-break barrier).
Hypothesis under test: some set of distinct positive odd ordinary integers, paired with their **true one-step accelerated Collatz outputs**, has the same exact sum and product as its outputs, is **not** the same indexed cycle, and has a legal row $2^n>3^u$, $u<n<2u$.

## Frozen domain and protocol

- Candidate inputs: odd $x\in[5,401]$ with $3\nmid x$ and actual odd accelerated output $T(x)>1$. Native exponent $e(x)=\nu_2(3x+1)$ is exact.
- Test pairs $(u,n)=(5,8)$ and $(7,12)$ only; both have $2^n>3^u$ and $\gcd(u,n)=1$.
- Choose *distinct* inputs by binary 0/1 variables. Enforce precisely $\sum1=u$, $\sum e=n$, $\sum(T(x)-x)=0$, and for every prime dividing any source/target, $\sum[v_p(T(x))-v_p(x)]=0$. The prime rows mean exact product equality, not floating logs.
- Use scipy.optimize.milp (HiGHS), available local environment only, with one solve per fixed $(u,n)$, deterministic objective minimizing $\sum x$, at most **12 seconds per solve** and no further size/exponent expansion without a new prerecord/authorization.
- Accept a returned candidate only after Python big-integer checks of all exact identities, full exact valuations, row primality/coprimality as specified and count of original indexed false joins (in sorted order used only as a declared original ordering). Distinguish outcome `witness` / `proven-infeasible by solver` / `timeout-or-unknown`. Solver status is not a number-theoretic proof absent exported certificate.
- Record omitted target gates: canonical cut, physical phase caps and root, high basin $2^{71}$, full index joins, least period; no inference from nonattainment of this small box to all rows. Do not interpret a reordering that closes as a spurious countercycle.

Next mathematical action for a witness: attempt an exact symbolic family/source transfer or identify a stronger attachment that kills it; for a null result: derive a structural reason for the simplest domain or change to an analytic connector without automatically extending the finite panel.


## Executed bounded outcome (one frozen panel only)

Environment: local Python 3 with SciPy `scipy.optimize.milp` (HiGHS), SymPy integer prime factorization, and Python arbitrary-precision integers. Candidate count 130; 89 primes in the full source/output factor support. Each 0/1 selection was constrained by the 89 exact prime-exponent balance rows, native exponent sum, exact terminal-minus-start sum and source count. Deterministic objective: sum of selected source integers. No extra rows, source expansion, package installs, Lean or external compute.

| $(u,n)$ | HiGHS status | Scientific disposition |
|---|---|---|
| $(5,8)$ | `status=2`, infeasible; elapsed about 0.06 s | No full two-scalar selected set found in the **declared** 130-source box. Not a certified infinite/domain-wide impossibility theorem. In particular AOP-R54's *product-only* witness includes sources beyond this input cutoff and fails the first-moment test; it is not contradicted. |
| $(7,12)$ | `status=2`, infeasible; elapsed about 0.06 s cumulative | The input floor itself gives an analytic product rejection: for $x\ge5$, $\Pi(x)\le(16/5)^7/2^{12}<1$, since $5^7=78125>2^{16}=65536$. Hence **any** seven actual one-step starts $x\ge5$ with total exponent $n=12$ violate exact product. This is already contained in AOP-R55's monotone product envelope, not a new budget. |

No witness was returned. The solver's 'infeasible' status is kept as finite computational evidence, **not** an independently checkable unsatisfiability certificate for $(5,8)$. Thus the experiment advances neither hard-basin attainment nor generic cycle exclusion. The $(7,12)$ null is an absorbed gate, not a reason for automatic expansion. Changed approach: exact analytic varying-outside geometry on a fixed original three-block partition.

Data check: $2^8-3^5=13>0$, $2^{12}-3^7=1909>0$, and both row pairs are coprime. No original least-period, cap or basin test can be inferred from null output. The installed solver runtime is only an observation; no formal complexity bound is claimed.
