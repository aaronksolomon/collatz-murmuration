# HERON11/02 bounded calibration run

Created 2026-10-04 (America/Los_Angeles).
Owner: HERON11. Contribution: CR11 HERON11/02.
Authority: current explicit CR11 resume; bounded local exact check permitted by local/shared contracts.

## Preregistered question

Test whether HERON cross-horizon first-lift consistency is strictly stronger than
two noncomplementary CIS2 product conditions on small exact cyclic words.

Search domain:
- odd lengths `u in {5,7,9,11}`;
- exponent alphabet `e_t in {1,2}`;
- primitive cyclic exponent words only;
- `D=2^n-3^u>0` and prime;
- horizons `k=1` and `k=2`;
- require every block numerator used by CIL at both horizons to be a `D`-unit;
- require CIS2 to hold on every shift orbit at both horizons.

Predicate:
1. compute ORCA CIL `Theta,S,T,Y=Theta-T` exactly modulo `D`;
2. because these odd `u` have `gcd(u,1)=gcd(u,2)=1`, each horizon gives one equation
   `Y_k=S_k x (mod D)`;
3. record whether the two equations admit one common `x`, using the exact
   zero-`S` solvability rule from HERON M1;
4. distinguish:
   - CIS/CIL survivor;
   - cross-horizon failure;
   - singular-`S` cases.

Limits:
- exhaustive enumeration of at most `2^11=2048` words per largest length;
- no random search, no external calls, no dependency installation;
- stop after the stated domain; report aggregate counts and the first at most
  ten exact cross-horizon failures.

Environment / command:
- Python 3 exact integer arithmetic in the current ChatGPT Python environment;
- self-contained checker implementing block numerators, cyclic primitivity,
  small-integer primality, CIS2 and CIL formulas directly from the published
  equations.

Evidence status:
- calibration only; any useful example must be copied into HERON11/02 with enough
  exact arithmetic for independent hand verification before being used as a claim.


## Outcome 1 — preregistered binary domain

Completed exact enumeration in the stated domain.

Aggregate counts:

| u | total | primitive | positive prime-D | D-unit at k=1,2 | CIS2 at k=1 | CIS2 at k=2 | CIS2 both |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 32 | 30 | 15 | 5 | 0 | 0 | 0 |
| 7 | 128 | 126 | 0 | 0 | 0 | 0 | 0 |
| 9 | 512 | 504 | 36 | 36 | 0 | 0 | 0 |
| 11 | 2048 | 2046 | 165 | 165 | 0 | 0 | 0 |

No word in this calibration passed either individual CIS2 test, so the intended
cross-horizon CIL comparison had no surviving input. No cross-horizon failure or
survivor is inferred from the empty conditioned sample.

This is finite calibration only; it does not imply that k=1 CIS2 or k=2 CIS2
forces integrality in general.

## Preregistered extension 1 — broader exponent alphabet

Purpose: find a nonintegral positive-prime-D word that survives the two
noncomplementary zeroth-order CIS2 tests, so HERON H-CIL can be calibrated on a
nonempty survivor set.

Expanded domain:
- `u in {5,6,7,8}`;
- exponent alphabet `e_t in {1,2,3}`;
- primitive cyclic words;
- positive prime `D`;
- horizons k=1 and k=2;
- same D-unit, CIS2 and exact CIL/H-CIL predicates as Outcome 1.

Limits:
- exhaustive, at most `3^8=6561` words at the largest length;
- stop after this domain;
- record aggregate counts, and at most ten exact words that pass both CIS2 tests,
  distinguishing H-CIL survivor versus cross-horizon failure;
- no randomization, external calls or new dependencies.

Environment remains the same self-contained Python 3 exact-integer checker.


## Outcome 2 — preregistered alphabet-{1,2,3} extension

Completed exact enumeration in Extension 1.

| u | total | primitive | positive prime-D | D-unit at k=1,2 | CIS2 k=1 | CIS2 k=2 | CIS2 both |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 243 | 240 | 125 | 105 | 5 | 0 | 0 |
| 6 | 729 | 696 | 132 | 132 | 0 | 0 | 0 |
| 7 | 2187 | 2184 | 399 | 399 | 0 | 0 | 0 |
| 8 | 6561 | 6480 | 0 | 0 | 0 | 0 | 0 |

Again there is no word satisfying both noncomplementary CIS2 conditions in the
registered domain, so H-CIL strictness cannot be calibrated there.

No further enumeration is authorized or planned from this run. The useful
conclusion is only methodological: small-alphabet prime-D controls are already
heavily filtered at zeroth order; a first-lift comparison needs a deliberately
constructed CIS survivor or an analytic common-root argument rather than a
larger blind census.


## Preregistered extension 2 — primitive composite-D CIS-survivor / DCIL-rejection calibration

Purpose:
find an exact **primitive** analogue of OTTR RLS strictness at the shortest
horizon, or establish that none occurs in a small declared domain.

Domain:
- odd-step lengths `5 <= u <= 13`;
- exponent alphabet `e_t in {1,2}`;
- primitive cyclic exponent words only;
- `D=2^n-3^u>0`, composite;
- horizon `k=1`;
- require CIS2 at the unique k=1 shift orbit;
- for every odd prime power `p^v || D`, use k=1 DCIL. Since
  `C_t^(1)=1`, every such factor is automatically unsaturated.

Predicate:
1. compute exact k=1 CIS product modulo D;
2. for each `p^v||D`, compute the first-visible DCIL digit modulo p;
3. compute the exact prefix coefficients `S^(p),T^(p)`;
4. record a strict DCIL rejection when
   `S^(p)=0` but `Theta^(p)-T^(p) != 0 mod p`;
5. report at most ten exact primitive witnesses, preferring the smallest u.

Limits:
- at most `sum_{u=5}^{13}2^u < 2^14` raw words per endpoint scale and
  fewer than 16384 at the largest u;
- exact integer arithmetic only;
- ordinary small-integer factorization in the existing Python environment;
- no randomization, dependency installation, external calls or target-cycle search;
- stop after u=13 regardless of outcome.

Evidence:
any witness used in HERON11/02 must include its exact word, row, determinant
factor, CIS residual, DCIL `Theta,S,T`, and a short independent-check recipe.
This is calibration of algebraic layers, not evidence of a genuine cycle.


## Preregistered extension 3 — primitive prime-D cross-horizon CIS survivor

Purpose:
calibrate HERON H-CIL on a genuinely noncomplementary, primitive prime-D CIS
survivor rather than a complementary/half-period or repeated carrier.

Domain:
- `5 <= u <= 9`;
- exponent alphabet `e_t in {1,2,3}`;
- primitive cyclic words;
- positive prime determinant D;
- test every proper odd-step horizon `1 <= k < u`;
- require all local/complement block products used by normalized CIL to be
  D-units;
- identify words having at least two CIS2-passing horizons `k,l` with
  `l != k` and `l != u-k`.

Predicate:
- compute CIL `Theta,S,T,Y` on every shift orbit for each passing horizon;
- test exact within- and cross-horizon common-root solvability, including the
  all-zero-S guard;
- report at most ten smallest witnesses, classified as:
  1. CIS-pair / H-CIL rejection;
  2. CIS-pair / H-CIL survivor;
  3. each horizon individually reconstructive but incompatible roots.

Limits:
- exhaustive only in the stated domain, at most `3^9=19683` words at the
  largest u;
- exact integer arithmetic and existing small primality/factor routines only;
- no randomization, external calls or dependency installation;
- stop at u=9 regardless of outcome.

Evidence:
any reported witness must include word, D, passing horizons, orbit structure and
exact `Theta,S,T` residues for independent reproduction.


## Outcome 3 — primitive composite-D binary k=1 DCIL calibration

Completed Preregistered Extension 2 exactly.

| u | raw | primitive | positive-D | composite-D | k=1 CIS | strict DCIL rejection |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 32 | 30 | 15 | 0 | 0 | 0 |
| 6 | 64 | 54 | 18 | 12 | 0 | 0 |
| 7 | 128 | 126 | 28 | 28 | 0 | 0 |
| 8 | 256 | 240 | 88 | 88 | 0 | 0 |
| 9 | 512 | 504 | 126 | 90 | 0 | 0 |
| 10 | 1024 | 990 | 370 | 370 | 0 | 0 |
| 11 | 2048 | 2046 | 561 | 396 | 0 | 0 |
| 12 | 4096 | 4020 | 768 | 768 | 0 | 0 |
| 13 | 8192 | 8190 | 2379 | 377 | 0 | 0 |

No primitive binary composite-D word in this domain passed even the zeroth-order
k=1 CIS predicate, so the requested primitive DCIL strictness witness did not
exist in the conditioned sample.

This does not imply k=1 CIS forbids primitive composite-D words in general.

## Outcome 4 — primitive prime-D noncomplementary cross-horizon calibration

Completed Preregistered Extension 3 exactly.

| u | raw | primitive | positive prime-D | total CIS-passing horizons | words with a noncomplementary CIS pair |
|---:|---:|---:|---:|---:|---:|
| 5 | 243 | 240 | 125 | 10 | 0 |
| 6 | 729 | 696 | 132 | 132 | 0 |
| 7 | 2187 | 2184 | 399 | 0 | 0 |
| 8 | 6561 | 6480 | 0 | 0 | 0 |
| 9 | 19683 | 19656 | 4608 | 0 | 0 |

At u=5 the CIS passes are confined to the complementary k=1/k=4 pair on the
same rotational family; at u=6 the passes are the half-period degeneracy.
No word in the registered domain supplied two genuinely noncomplementary CIS
horizons, so cross-horizon H-CIL had no nonempty primitive calibration carrier.

No further blind enumeration is planned. A future calibration should start from
an analytically constructed CIS survivor, not enlarge these panels.
