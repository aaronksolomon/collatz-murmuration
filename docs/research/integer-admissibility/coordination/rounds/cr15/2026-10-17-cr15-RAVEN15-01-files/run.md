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
