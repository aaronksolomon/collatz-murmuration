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
