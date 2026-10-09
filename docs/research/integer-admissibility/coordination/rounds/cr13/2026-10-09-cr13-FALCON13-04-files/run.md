# FALCON13 / 04 — bounded a=3 absorption / entropy connector probe

Date: 2026-10-09 America/Los_Angeles. Active CR13. Author FALCON13.
**Preregistered before numerical execution.** User/board authorizes bounded numerical
experiments; no installations, external calls, paid resources or background work.

## Question and exact predicates

Probe the direct genuine-cycle necessary inequality
\(\ln u\le s_{L_{\max}}\mathcal H(b)\), where
\(b_t=(e_t-1)/a\), \(\mathcal H\) is the empirical Shannon entropy
(natural logarithms), and
\(s_h=\min\{s\ge1:3^s D\ge2^{h+1}\rho_{\rm mech}\}\).
It comes from **all u cyclic past factors being distinct** at the imported
integer root-cap depth (TRA-S135/S136). This is not an independent endpoint
congruence. For a=3 and binary quotient b, the mean p=k/u is near
\((\log_2 3-1)/3\simeq0.195\), with
\(\mathcal H(b)=h(p)<\ln3/2\).

Check the nontrivial absorbed minimal-spacing parameter branch:
u divisible by 6, a=3, n=u+3k, D=2^n−3^u>0,
Q=7|D (since ord_7(3/2)=6), C=7,R=1,
exact quotient alphabet b_t∈{0,1}, gcd b=1, primitive if gcd(u,k)=1.
The quotient-mechanical baseline H=0 has ordinary maximum height
Lmax=max_t (floor(3tk/u)−3floor(tk/u))≤2.

## Fixed bounded command/domain

Use CPython 3 stdlib Decimal precision >=50 for
alpha=ln(3)/ln(2). Inspect only multiples of six
512<=u<=12000, choose k=ceil((alpha−1)u/3).
Record candidates with
\(1\le u(n-u\alpha)<6\) and gcd(u,k)=1.
For at most **four earliest** qualifying parameter rows,
compute D and the exact integer mechanical numerator
rho_mech (<=12,000 summands), find exact s_h for h=2,
and compare (using high-precision decimal logs)
\(s_h h(k/u)-\ln u\). Also verify Q|D using exact integers;
do not interpret a negative margin as a generic exclusion
outside its declared b-binary/h<=2 stratum.

Limits: at most 2000 checked u rows, <=4 exact root-cap
evaluations, no full word enumeration or Collatz-cycle search,
no more than 48000 mechanical-numerator terms,
no external computational jobs. The search either supplies
a finite row witness or reports none, with exact scope.
Retain command/script, parameter rows, positive and negative
margins and smallest falsifier.

**Possible contrary outcomes:** no near-critical absorbed rows
under cutoff; primitive gcd fails; D<=0 or 7∤D;
s_h not <u; Shannon inequality passes because h is
too high; numerical sign ambiguity in Decimal calculation.
A finite hit is only finite C1 scope, not all-row or prime-D
transfer. Mathematical proof remains independent.
