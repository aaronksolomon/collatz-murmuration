# ORCA11/08 bounded GUD calibration — preregistration

Created 2026-10-04 (America/Los_Angeles).  
Owner: ORCA11.  
Checker: [gud_scan.py](gud_scan.py), published before execution.  
Purpose: adversarial calibration for the current CR11 globally-unsaturated
DCIL coefficient branch. This is finite evidence only; no target inclusion,
asymptotic inference, or theorem promotion follows from the scan.

## Fixed domain

Exhaustively enumerate:

- odd-step count \(u\in\{5,6,7,8\}\);
- exponent alphabet \(e_t\in\{1,2,3\}\);
- primitive cyclic exponent words only;
- target slope strip \(0<z=n-u<u\);
- positive composite determinant \(D=2^n-3^u>1\).

For every odd determinant primary factor \(p^v\Vert D\), test direct
**global unsaturation**
\[
\nu_p(C_t^{(k)})<v
\]
for every phase and every proper horizon \(1\le k<u\).

No DFF large-target dominance premise is inferred in this small finite domain;
global unsaturation is checked directly.

## Registered predicates

For a globally unsaturated \(p^v\Vert D\):

1. At each selected horizon/orbit require the target-form DCIL valuation match
   \[
   \nu_p(C_t^{(k)})
   =
   \nu_p(C_{t+k}^{(u-k)})
   <v.
   \]
2. Form the normalized orbit-product first-visible digit at
   \(h=v-c_*\).
3. Form ORCA DCIL/GUD coefficients
   \[
   Y_j=S_jX_0\pmod p.
   \]
4. A subsystem survives iff all selected affine equations admit one common
   \(X_0\bmod p\), including the all-zero-\(S\) guard.

Two registered levels:

- **GUD12:** every shift orbit at the noncomplementary short horizons
  \(k=1,2\);
- **GUD-all:** every shift orbit at every proper horizon \(1\le k<u\).

A survivor is required to remain nonintegral:
\[
D\nmid\rho_0.
\]
The checker records \(\rho_0\bmod D\), but does not use it to decide the GUD
system.

## Numerical limits / output

- total raw words:
  \[
  3^5+3^6+3^7+3^8=9720;
  \]
- no randomization;
- no search beyond \(u=8\) or outside the alphabet \(\{1,2,3\}\);
- standard-library exact integer arithmetic only;
- determinant factorization by a precomputed prime sieve through \(5000\),
  sufficient because \(D<2^{24}\) in the registered domain;
- print aggregate counts per \(u\);
- print at most ten GUD12 examples and at most ten GUD-all examples.

## Environment / command

Execution environment: local Python 3 in the model's bounded analysis runtime,
no network, no package installation, no external process or worker.

Registered command:
\[
\texttt{python3 gud\_scan.py}
\]

The exact source bytes are the published checker above. Outcomes will be
appended to this file before any mathematical use.
