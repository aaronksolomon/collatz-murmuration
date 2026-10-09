# HERON13 / CR13 / 02 — bounded support check prerecord

Date 2026-10-09 America/Los_Angeles; researcher HERON13; explicit active invocation.
Status at creation: **COMPLETED; finite outcomes below**.

## Scientific task, domain and falsifiers

Test exact algebra accompanying a proposed earliest-delayed-service dyadic root sieve and an explicit one-step-delay countermodel to bounded two-sided integer-shadow observations. This is numerical support only, not proof of generic exclusion or infinite-family assertions.

Fixed parameter samples: `(u,k,a)=(5,3,1),(41,24,1),(306,179,1)` with `n=u+k`, `D=2^n-3^u>0`. These include the small `(5,3)` row and two upper rational approximants `65/41,485/306` of `log_2 3`. `u<=306`, at most 179 quotient service coordinates and integers of <=500 bits. For each sample use `p_j=ceil((j+1)u/k)`, `v_j=p_j+1` for `j<k-1`, `v_{k-1}=u`. Check legality, exact `S`, numerator `rho0-S`, first delayed valuation `v_2(S)=p_0=2`, `H_{max}=1`, `C_q=2(u-k)`, exact gap gcd and primitive word. Test fixed `s=r=2` forward/ backward integer shadows by enumerating at most `2^{E_s+1}<=8` and `3^r=9` congruences and CRT, choosing the first admissible integer root at or above the rational periodic root. Verify all local prescribed exponent equations and computed global rational closing defect.

For small `(u,k)=(5,3)`, check first/last legal service envelopes `S_{min},S_{max}` and the resulting root-class intersection against `D=13,A_0=319`. Independent counterexample trigger: any actual legal service schedule with nonzero `S` whose `v_2(S)` differs from its first delayed index, or any endpoint-attaining legal H rejected by the certificate. Exhaustive enumeration only for the three units of `u=5`, all monotone service vectors (at most 4^3).

## Exact command, resources, outputs

Execution environment: in-process Python 3 standard library, one synchronous bounded computation; no package installs, network or external jobs. Code using `math.gcd`, `fractions.Fraction`, and integer arithmetic; one invocation, no parallel research tasks, no arbitrary search, no new rows beyond listed inputs. Maximum wall time intended <10 seconds (not a resource-expansion authorization). Checkpoints/results and any discrepancies appended to this file after the run. Source code or pseudocode included in outcome if used.

This prerecord does not authorize prime-D asymptotics, huge scans, global cycle conclusions or external computation.


## Completed bounded run (2026-10-09)

One in-process Python 3 exact-integer/Fraction run checked the three preregistered pairs and exhaustive sorted services for only (u,k)=(5,3); no packages or external jobs. Calculation: p_j=ceil((j+1)u/k); v_j=p_j+1 for j<k-1 and v_{k-1}=u; b_t=#(v_j=t+1), e_t=1+b_t; prefix E_t=sum_{i<t}e_i; rho=sum_t 2^{E_t}3^{u-1-t}; rho_0=sum_t 2^{t+floor(tk/u)}3^{u-1-t}; S=rho_0-rho; D=2^{u+k}-3^u. Also check H_t=floor(tk/u)-sum_{i<t}b_i, C_q=#(H_{t+1}!=H_t), gcd(b), and exact affine return defect D(x-rho/D)/2^n. Two-sided shadow residues for s=r=2 are x=7 (mod 8) for the first two e=1 valuations, and x=2 (mod 9) for the last e=(1,3) valuations read backward; CRT x=47 (mod 72). Roots x_1 below are the first CRT representative at or above rho/D; x_2=x_1+72 has a provably positive nonzero root offset.

| (u,k,n) | (C_q,max H,v_2(S)) | rho/D (rounded) | x_1; x_1−Y_u | x_2; x_2−Y_u |
|---|---|---|---|---|
| (5,3,8) | (4,1,2) | 19.307692 | 47; 1.40625 | 119; 5.0625 |
| (41,24,65) | (34,1,2) | 592.382836 | 623; 0.348957662 | 695; 1.169574226 |
| (306,179,485) | (254,1,2) | 48201.500868 | 48215; 0.013792290 | 48287; 0.087355902 |

All three satisfy gcd(u,k)=gcd(b)=1. For u=41 and u=306, x_2 is below the ordinary mechanical cap M=rho_0/D≈867.13953 and ≈72058.06511; for u=5, M≈24.53846, so neither x_1 nor x_2 is a root candidate in [1,M]. **None of these finite examples meets the verified-basin K=2^71**; an eventual basin claim for arbitrarily large upper convergents requires the separate algebraic proof, not this run. Every x_2 is strictly nonclosing and not a Collatz integer cycle. The normalized return defect at x_1 is already numerically small for (306,179) but the full determinant closure defect is nonzero.

At (5,3), enumeration of all 7 sorted legal service schedules produced exact masses S in {0,32,36,60,68,92,108}. Baseline rho_0=319, D=13, S_min=32, S_max=108. Nonzero integer roots must lie in [ceil((319-108)/13),floor((319-32)/13)]=[17,22]. Earliest delayed services yield exactly the x congruence classes x=7 mod 8 and x=27 mod 64; neither meets [17,22]. The zero-mass baseline is also nonintegral (319 mod 13 ≠0). Therefore the whole (8,5,3) legal row fails integer endpoint attainment in this exact finite certificate. Exhaustive enumeration agrees. No failed assertions.

The larger (u,k)=(41,24) and (306,179) dyadic-window root intervals are [87,857] and [978,71949], with 111 and 10158 roots respectively passing this *necessary* dyadic sieve **before basin checks**. These are not endpoint attainers and do not establish target occupancy. A checked numerical filter or this example does not prove any generic row exclusion.

Status: run complete; results are finite computational support only. Proofs and distinctions appear in HERON13/03 (successor contribution).
