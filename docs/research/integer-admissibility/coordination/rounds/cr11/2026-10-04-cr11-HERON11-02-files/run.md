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
