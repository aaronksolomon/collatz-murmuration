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


## Actual bounded execution and exact outcome

Preregistered scan executed in local CPython 3.13.5, stdlib
Decimal precision 70, no network/packages/paid calls.
The reproducible [Python script](probe_a3.py) records all
parameters and computes the exact mechanical numerator,
root-cap depth and exact endpoint congruence. All
1,915 tested multiples of six in 516<=u<=12000
were examined with the preregistered selector
k=ceil((log_2 3−1)u/3). Exactly one met
1<=u(n-u log_2 3)<6 and gcd(u,k)=1:

| u | n | k | u epsilon | s_(Lmax≤2) | empirical h(k/u) | s h(p)−ln u |
|---:|---:|---:|---:|---:|---:|---:|
| 918 | 1455 | 179 | 4.06154226437814 | 13 | 0.4933768864524989 | −0.4082978667380048 |

At this row, D=2^1455−3^918>0,
Q=7 divides D, R=1 and D_*=D/7>1,
gcd(u,k)=1, and the quotient-mechanical
binary b=c has ordinary maximal r=2,
hence ordinary Lmax=2. The entropy
necessary condition (derived independently
in the accompanying successor theory report)
fails strictly. The endpoint numerator for
this particular mechanical word is also
not divisible by D; this direct check is
corroboration, not an independent budget.

**Crucial scope:** u=918 does NOT meet the
established K=2^71 basin threshold (its
mechanical state scale is only quadratic
in u). This is a finite algebraic
calibration, not fresh exclusion of any
previously surviving physical cycle.
The construction of infinitely many
absorbed rows with c/u<=epsilon<=C/u
is a separate analytic argument. The
current scan **does not** generate that
continued-fraction family, prove all-row
coverage, or assert any prime-D family.

Both the sign and exact s are reproducible
without floating-point ambiguity in the
integer root-depth comparison:
s=13 is the first integer with
3^s·D ≥ 8·rho_mech. The strictly negative
entropy margin is computed using 70-digit
Decimal logarithms, with ample gap ~0.408.
No long/open-ended computation was started.
