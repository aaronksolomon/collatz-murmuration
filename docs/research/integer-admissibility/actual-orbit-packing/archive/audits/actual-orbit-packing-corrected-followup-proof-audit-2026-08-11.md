# Actual-Orbit Packing Corrected-Follow-Up Proof Audit

Date: 2026-08-11

Status: completed claim-level audit of the cokernel-corrected Packet 12
follow-up

## Claim Disposition

| Received claim | Status | Disposition |
|---|---|---|
| Corrected transfer-compatible factorization scope | consistent with frozen Packet 12 | scope boundary retained; no new theorem code |
| No cycle state is divisible by $3$ | proved | `AOP-R8` |
| Power-nine odd-state packing | proved | `AOP-R8.2`--`AOP-R8.3` |
| Even-run parity determines the mod-$3$ odd-state split | proved | `AOP-R8.4`--`AOP-R8.7` |
| Profile-sensitive run-tail inequality | proved | `AOP-R9.1` |
| Universal rank consequence | proved | `AOP-R9.2`--`AOP-R9.4` |
| Ground-rung and $\varepsilon\ge1$ numerical consequences | proved after downward-rounding repair | `AOP-R10` |
| Nested first-hit row ladder | proved | `AOP-R11`; $j=0$ overlaps and strengthens `COI-R5` quantitatively |
| Closest-row first-hit displacement and affine congruence | proved | `AOP-R12` |
| Displacement is the least positive residue | not proved | explicitly disclaimed in `AOP-R12` |
| Triangular odd-run cylinders | proved | `AOP-R13.1`--`AOP-R13.5` |
| Adjacent-excursion local-minimum cylinders | proved | `AOP-R13.6`--`AOP-R13.9` |
| Deterministic cylinder-capacity test | proved as a necessary skeleton criterion | `AOP-R14` |
| Uniform short-cylinder deficit | open | not promoted |
| First-hit completion exclusion | open proposed theorem | ledger only |
| First-hit enumerator coefficient vanishing | open proposed architecture | ledger only |
| Recommended program order | strategy | ledger only; no directions reconciliation |

## Algebraic Verification

The mod-$3$ support restriction follows by backwards uniqueness: a multiple
of three has no odd predecessor and would force the infinite predecessor
chain $2^qy$. The alternating gaps two and four among positive integers
coprime to six give `AOP-R8.1`. Centered integration of
$t\mapsto(x_{\min}-1+3t)^{-1}$ gives the exponent nine exactly.

For `AOP-R9`, the coefficient identity

```math
1-(2/3)^K=\frac13\sum_{j=1}^K(2/3)^{j-1}
```

was substituted into the exact excursion product. At depth $j$, the relevant
local minima occupy two classes modulo $3\cdot2^j$. Splitting the harmonic
sum between them and maximizing the two logarithms by concavity gives the
coefficient $3^{-(j+1)}$. Jensen with weights $2/3^j$ is valid because those
weights sum to one and their weighted mean of $2^{j-1}$ is two.

The first-hit identities were checked against `COI-R5`. The notation was
reconciled to its prefix one-count $u_t$ and discrepancy
$s_t=t-u_t\lambda_3$, avoiding collision with canonical temporal support
$\sigma(L)$. The full ladder is new relative to `COI-R5`; its $j=0$ member is
the same canonical least-state first-positive-denominator cut.

Direct iteration gives both cylinder systems. Exact valuation supplies
modulus $2^{r+1}$ in the triangular cylinder, while the outgoing excursion
must be reduced modulo $2^{K_i^{\mathrm{even}}+1}$ before multiplication by
$2^{K_i^{\mathrm{odd}}}$; this produces the stated modulus
$2^{K_i^{\mathrm{odd}}+K_i^{\mathrm{even}}+1}$. The incoming power of three
is coprime to it, so CRT applies.

For `AOP-R14`, the product identity gives a strict lower demand on the number
of states below $Y$, and the exact cylinders give the upper capacity. No
probabilistic distribution assumption enters.

## Numerical Verification And Repairs

At $x_{\min}=2^{71}$, direct high-precision evaluation of the exact
right-hand sides gives

```math
\frac{2^{71}-5/2}{3}
\left[\left(\frac{1915}{48}\right)^9-1\right]
=2.0153770362479304424\ldots\times10^{35},
```

```math
\frac{2^{71}}6
\left[
e^{-12/2^{71}}\left(\frac{1915}{48}\right)^6-1
\right]
=1.5868785406759924105\ldots\times10^{30}.
```

The response rounded both numbers upward, and did the same for the derived
$n$ bound and the two $\varepsilon\ge1$ bounds. `AOP-R10` replaces them with
strict downward truncations. Its exact-expression bounds are authoritative.

The deterministic verifier
[`tools/verify_aop_followup.py`](../../../../tools/verify_aop_followup.py)
recomputed all five quantities at 100-digit precision and checked both local
cylinder congruence systems for all $3{,}332$ odd inputs
$3\le m<10{,}000$ with $3\nmid m$. The focused regression file
[`tests/test_verify_aop_followup.py`](../../../../tests/test_verify_aop_followup.py)
passes all three tests. This computation checks arithmetic and formula
implementation only; it is not a finite cycle search.

## Cokernel And Residue Boundary

Every promoted statistic uses actual integer states, prefix order, exact
valuation/residue cylinders, or a transfer-compatible object already present
in Packet 12. No conclusion is inferred merely from additivity on legal
bridges.

The response's small-residue language required one further qualification.
The affine equation proves

```math
3^{-K}\rho(w)\equiv e_{\mathrm{FH}}\pmod{D_K},
```

but supplies no bound $e_{\mathrm{FH}}<D_K$. The promoted theorem therefore
calls $e_{\mathrm{FH}}$ a small positive integer lift, not the least positive
representative. A completion-exclusion theorem for that lift remains open.

## Source Verification

The current Hercher publisher page does link a corrigendum dated June 14,
2026. Inspection of the two-page PDF shows that it repairs an inequality in
Theorem 21's proof with a convexity argument; it does not retract Theorem 23.
This supersedes the first audit's earlier source-record finding.

The Simons--de Weger bibliographic data were checked through the Crossref DOI
record and registered only as historical comparison. No promoted theorem
depends on the response's SciSpace mirror. The Christoffel preprint remains
comparison-only as recorded in `AOP-S3`.
