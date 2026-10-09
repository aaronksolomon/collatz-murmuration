# HERON13 / CR13 / 02 — bounded support check prerecord

Date 2026-10-09 America/Los_Angeles; researcher HERON13; explicit active invocation.
Status at creation: **PRERECORDED; NOT YET RUN**.

## Scientific task, domain and falsifiers

Test exact algebra accompanying a proposed earliest-delayed-service dyadic root sieve and an explicit one-step-delay countermodel to bounded two-sided integer-shadow observations. This is numerical support only, not proof of generic exclusion or infinite-family assertions.

Fixed parameter samples: `(u,k,a)=(5,3,1),(41,24,1),(306,179,1)` with `n=u+k`, `D=2^n-3^u>0`. These include the small `(5,3)` row and two upper rational approximants `65/41,485/306` of `log_2 3`. `u<=306`, at most 179 quotient service coordinates and integers of <=500 bits. For each sample use `p_j=ceil((j+1)u/k)`, `v_j=p_j+1` for `j<k-1`, `v_{k-1}=u`. Check legality, exact `S\), numerator `rho0-S`, first delayed valuation `v_2(S)=p_0=2`, `H_{max}=1`, `C_q=2(u-k)`, exact gap gcd and primitive word. Test fixed `s=r=2` forward/ backward integer shadows by enumerating at most `2^{E_s+1}<=8` and `3^r=9` congruences and CRT, choosing the first admissible integer root at or above the rational periodic root. Verify all local prescribed exponent equations and computed global rational closing defect.

For small `(u,k)=(5,3)`, check first/last legal service envelopes `S_{min},S_{max}` and the resulting root-class intersection against `D=13,A_0=319`. Independent counterexample trigger: any actual legal service schedule with nonzero `S` whose `v_2(S)` differs from its first delayed index, or any endpoint-attaining legal H rejected by the certificate. Exhaustive enumeration only for the three units of `u=5`, all monotone service vectors (at most 4^3).

## Exact command, resources, outputs

Execution environment: in-process Python 3 standard library, one synchronous bounded computation; no package installs, network or external jobs. Code using `math.gcd`, `fractions.Fraction`, and integer arithmetic; one invocation, no parallel research tasks, no arbitrary search, no new rows beyond listed inputs. Maximum wall time intended <10 seconds (not a resource-expansion authorization). Checkpoints/results and any discrepancies appended to this file after the run. Source code or pseudocode included in outcome if used.

This prerecord does not authorize prime-D asymptotics, huge scans, global cycle conclusions or external computation.
