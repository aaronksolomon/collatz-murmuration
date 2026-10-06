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


## Outcome 1 — registered exhaustive scan completed

Executed the published checker in the declared local Python environment with
the exact registered domain. No extension of \(u\), alphabet or predicates was
made.

Aggregate output:

| \(u\) | raw | primitive | strip | composite words | primary-factor tests | globally unsat | GUD12 | GUD-all |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 243 | 240 | 95 | 0 | 0 | 0 | 0 | 0 |
| 6 | 729 | 696 | 282 | 84 | 168 | 84 | 0 | 0 |
| 7 | 2187 | 2184 | 896 | 623 | 1246 | 602 | 7 | 7 |
| 8 | 6561 | 6480 | 2696 | 2288 | 5344 | 2376 | 32 | 32 |

Thus the registered domain contains **39 primitive globally-unsaturated
primary-factor cases satisfying the complete all-proper-horizon GUD
consistency system**. In this scan every GUD12 survivor also survived every
proper horizon.

First exact fixture emitted by the checker:
\[
u=7,\quad
e=(1,1,1,3,2,1,3),\quad
n=12,\quad z=5,
\]
\[
D=1909,\qquad p=23,\quad v=1,
\]
\[
\rho_0\bmod D=1702,\qquad
X_0^{\rm GUD}\equiv3\pmod{23}.
\]
The checker reports one common root residue for all six proper horizons.

A particularly simple emitted fixture for the analytic follow-up is
\[
\boxed{
e=(3,1,1,1,3,2,1),
\quad
D=1909=23\cdot83,
\quad
\rho_0\bmod D=1357=23\cdot59,
}
\]
with
\[
X_0^{\rm GUD}\equiv0\pmod{23}
\]
on **every** proper horizon.  It is primitive because \(u=7\) is prime and
the word is nonconstant.  It is globally nonintegral because \(83\nmid1357\).

These outputs are finite calibration only until the analytic explanation is
proved and the global-unsaturation certificate is independently checked.

## Preregistered extension 1 — same domain, p-local comparison only

The first outcome suggests the exact hypothesis:

> on a globally-unsaturated primary factor \(p^v\Vert D\), the entire GUD
> system may be automatically satisfied whenever \(p^v\mid\rho_0\).

Before any further numerical use, freeze the following **same-domain** extension.
No new words are searched.

For every globally-unsaturated primary-factor case already in the registered
domain, count:

1. \(p\)-local integrality:
   \[
   p^v\mid\rho_0;
   \]
2. GUD12 survival;
3. GUD-all survival.

Report the \(2\times\) comparison counts and whether any case satisfies:
- GUD-all but not \(p^v\mid\rho_0\);
- \(p^v\mid\rho_0\) but not GUD-all.

Also record, among GUD-all survivors, the maximum primary fraction
\[
p^v/D
\]
and at most five maximizing examples.

Domain, arithmetic implementation and environment remain unchanged.


## Outcome 2 — same-domain p-local comparison

Executed Extension 1 exactly as preregistered; no domain expansion.

Across the
\[
3062
\]
globally-unsaturated primary-factor cases in the frozen domain:

\[
\boxed{
\#\{p^v\mid\rho_0\}
=
\#\{\mathrm{GUD12}\}
=
\#\{\mathrm{GUD\text{-}all}\}
=
39.
}
\]

Moreover,
\[
\boxed{
\#\{\mathrm{GUD\text{-}all}\land p^v\nmid\rho_0\}=0,
}
\]
and
\[
\boxed{
\#\{p^v\mid\rho_0\land \neg\mathrm{GUD\text{-}all}\}=0.
}
\]

Per \(u\):

| \(u\) | globally unsat | \(p^v\mid\rho_0\) | GUD12 | GUD-all |
|---:|---:|---:|---:|---:|
| 5 | 0 | 0 | 0 | 0 |
| 6 | 84 | 0 | 0 | 0 |
| 7 | 602 | 7 | 7 | 7 |
| 8 | 2376 | 32 | 32 | 32 |

This numerical coincidence is calibration only. The forward implication
\(p^v\mid\rho_0\Rightarrow\) complete GUD consistency is proved analytically
in ORCA11/08; the reverse implication is **not** inferred from the scan.

Largest primary fraction among GUD-all survivors:
\[
\boxed{
\frac{359}{26207}\approx0.0136986301.
}
\]
Five maximizing rotations/words were emitted; one is
\[
e=(1,3,3,1,1,3,1,2),
\quad
u=8,\ n=15,\ z=7,
\]
\[
D=26207=73\cdot359,
\qquad
p=359,\ v=1.
\]
The surviving primary factor \(359\) is the larger prime factor of \(D\).

No further numerical search is authorized by this checkpoint.
