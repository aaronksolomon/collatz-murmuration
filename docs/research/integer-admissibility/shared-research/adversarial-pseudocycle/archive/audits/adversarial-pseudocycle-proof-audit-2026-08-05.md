# Adversarial Pseudocycle Pushes — Proof, Scope, And Symbol Audit

Date: 2026-08-05

Status: completed claim-by-claim algebraic verification and repository overlap
audit; `APS-R1`--`APS-R7` promoted at repaired scope

Sources:

- [`analytic closure assessment`](./snapshots/analytic-closure-adversarial-assessment-theory-return-2026-08-05.txt),
  SHA-256
  `65d849e8405ebbdef8b245cfe41c85c8e9b7976013cfee94921401bc9a29e52d`;
- [`canonical pseudocycle return`](./snapshots/canonical-pseudocycle-theory-return-2026-08-05.txt),
  SHA-256
  `8cbb1d96b600ae59ed217dfb124abedd06e78055999c96729629de0d01496274`.

## 1. Claim Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Single linear torsion obstruction and factorization of additive invariants | Exact group-theoretic consequence of `IA-R1.3`; not new | Imported in work ledger only |
| Open-path torsion disappears | Already `COI-R3` | Imported in work ledger only |
| Exact legal-profile count and entropy rate | Count already `SDP-R18a`; entropy asymptotic is elementary; random-residue implications are heuristic | No re-promotion |
| Strong adversarial atomic pseudocycle hypothesis | Open existence hypothesis | Work ledger only |
| Signed seam lift, nonrejoining, and bounded-witness theorems | Proposed interfaces, not proofs | Recorded as open routes only |
| Nearest shadow, residual alphabet, $1/7$ gap | Exact | `APS-R1` |
| Exact numerator valuation | Exact | `APS-R2` |
| Valuation coherence forces top-only alternating corrections and $2/7$ gap | Exact after typing the coherence hypothesis | `APS-R3` |
| Endpoint $2$/$3$ tomography and height lower bound | Exact for a nonzero coherent residual | `APS-R4` |
| Positive excursion and integral quotient circuits | Exact after cyclic-index audit | `APS-R5` |
| Two-correction determinant split | Exact | `APS-R6` |
| Every “minimal positive-height” exact cycle produces a nonzero peeled pseudocycle | Overstated as received | `APS-R7` after replacing it by fixed-row height minimality and explicitly retaining the height-zero boundary |
| Local-wall, excursion-extraction, and top-excursion exclusion | Open | `APS-C1`--`APS-C3`, unavailable as premises |
| Algebra automatically closes noncoprime rows | False as an interpretation | Quantization is gcd-free; legality/primitivity extraction remains sheet-sensitive |

## 2. Symbol Reconciliation

The source notation was repaired as follows.

1. The phrase **canonical carry** is not used for the new vector. The canonical
   physical carry is already $\kappa$, and an OAC exact carry is a neutral
   legal upper filter. The new vector is the **nearest-lattice transfer
   residual** $\mathbf q^{\mathrm{snap}}$.
2. The nearest integer, error, and centered residue acquire the typed symbols
   $\mathbf m^{\mathrm{snap}}$,
   $\boldsymbol\xi^{\mathrm{snap}}$, and
   $\mathfrak r_t^{\mathrm{snap}}$. Bare $\xi_t$ remains available as a
   proof-local nearest-integer error elsewhere.
3. The source's bare $N_t$ becomes $N_t^{\mathrm{Green}}$ for the Green
   numerator and $N_i^{\mathrm{exc}}$ for an excursion exponent.
4. The source's bare $R_i$ and $M_i$ become
   $R_i^{\mathrm{exc}}$ and $M_i^{\mathrm{exc}}$, avoiding the canonical
   parity-cylinder residue $R_j$ and established minimax/height symbols.
5. Excursion lengths, zero-gap totals, multipliers, and correction signs are
   typed by `exc` or `snap`. The mechanical loss weight remains $\omega_t$.

## 3. Algebraic Verification

### 3.1 Nearest-lattice residual

The character identity gives
$\eta_t=\operatorname{Char}_{a,t}(\mathbf v)/D$. Since $D$ is odd, no
coordinate is a half-integer. Thus coordinatewise nearest rounding is unique.
With
$\boldsymbol\xi^{\mathrm{snap}}=\mathbf m^{\mathrm{snap}}-\boldsymbol\eta$,

```math
q_t^{\mathrm{snap}}
=2^{a_t+1}\xi_{t+1}^{\mathrm{snap}}
-3\xi_t^{\mathrm{snap}}.
```

The open half-unit bounds give the exact integer alphabets. If every error has
magnitude below $1/7$, then every integer residual coordinate has magnitude
below one. Invertibility of $\mathsf A$ then identifies the shadow with the
rational repayment. This proves `APS-R1` without a positivity or coprimality
assumption beyond the common context.

### 3.2 Green-numerator valuation

The initial term of
$N_t^{\mathrm{Green}}=\operatorname{Char}_{a,t}(\mathbf v)$ has dyadic
valuation $H-L_t$. Every later term exceeds it by

```math
\sum_{i=0}^{j-1}(a_{t+i}+1)
+H-L_{t+j}-(H-L_t)
=\sum_{i=0}^{j-1}(g_{t+i}+1)>0.
```

The least valuation is unique, so cancellation is impossible. This proves
`APS-R2`.

### 3.3 Valuation-coherent correction

Under
$m_t^{\mathrm{snap}}=2^{H-L_t}y_t$ with $y_t$ positive odd,

```math
q_t^{\mathrm{snap}}
=2^{H-L_t}(2^{g_t+1}y_{t+1}-3y_t-1).
```

The parenthesis is even. Below top height the residual is divisible by four,
but its absolute value is at most three, so it vanishes. At top height it is
even and belongs to $\{-2,0,2\}$. A $+2$ residual forces the error to cross
from negative to positive; a $-2$ residual forces the reverse. Between
corrections the homogeneous relation preserves sign. Hence nonzero
corrections alternate and occur in even number.

At a correction,

```math
3|\xi_t^{\mathrm{snap}}|
+2^{a_t+1}|\xi_{t+1}^{\mathrm{snap}}|=2,
```

giving a maximum error of at least $2/5$ for $a_t=0$ and $2/7$ for
$a_t=1$. This proves `APS-R3`.

### 3.4 Endpoint tomography

The character expansion is

```math
\mathfrak r_0^{\mathrm{snap}}
=-2\sum_t\sigma_t^{\mathrm{snap}}
2^{t+U_t}3^{u-1-t}.
```

The dyadic exponents strictly increase and the ternary exponents strictly
decrease. The first support point is therefore uniquely visible $2$-adically,
and the last is uniquely visible $3$-adically. Their prime powers divide the
same nonzero integer, proving the product lower bound. Legality gives
$L_p=H\le U_p$ and the height refinement. This proves `APS-R4`; the nonzero
residual hypothesis is essential.

### 3.5 Excursion circuit and cyclic indices

Multiplying the residual equation by $-D$ gives

```math
2^{a_t+1}\mathfrak r_{t+1}^{\mathrm{snap}}
=3\mathfrak r_t^{\mathrm{snap}}
-2D\sigma_t^{\mathrm{snap}}.
```

Contracting from one correction to the next leaves only the source at the
initial correction. The next centered residue has the opposite sign. This
produces `APS-R5.2` with a positive left side. Re-rooting endpoint tomography
at correction $p_i$ gives

```math
\nu_2(R_i^{\mathrm{exc}})=1,
\qquad
\nu_3(R_i^{\mathrm{exc}})=\ell_{i-1}^{\mathrm{exc}}-1.
```

The predecessor index $i-1$ is required: it is the gap from the preceding
correction, which becomes the last support point in the rooted full cycle.
Substitution gives the integral quotient circuit exactly. Direct substitution
checks the two-correction formulas and their centered inequalities, proving
`APS-R5`--`APS-R6`.

### 3.6 Top-peel implication

IA-R3.42 gives
$\mathsf A\mathbf y'=\mathbf v^-+\mathbf b^J$. Therefore

```math
\mathsf A^{-1}\mathbf v^-
=\mathbf y'-\mathsf A^{-1}\mathbf b^J.
```

Nearest rounding commutes with subtraction from the integral $\mathbf y'$,
so the peeled residual is
$\mathbf b^J-\mathsf A\operatorname{nint}(\mathsf A^{-1}\mathbf b^J)$.
If it vanished, the peeled legal source would have positive integral Green
repayment. This contradicts only genuine fixed-row height minimality. It does
not follow merely from being minimal among profiles of positive height when a
height-zero exact profile has not been excluded. The repaired hypothesis in
`APS-R7.1` is exactly what the proof uses.

## 4. Assessment Boundary

The first return's statement that a bounded-rank or bounded-local mechanism is
“effectively ruled out” is too broad as a theorem. `OAC-R11` excludes uniformly
bounded generator rank for comparable exact carries along an unbounded
cycle-facing sequence. It does not exclude a bounded nonlinear witness,
bounded correction subcircuit, or signed holonomy extracted from a high-rank
profile.

Likewise, entropy sparsity relative to a modulus is not a zero-free theorem.
It supplies no independence or equidistribution. The random-residue estimate
for the expected minimum defect is retained only as a heuristic motivation
for a future adversarial probe.

## 5. Verification Boundary

No new computation was run. This audit checks exact algebra, cyclic signs and
indices, hypotheses, overlap with existing results, and persistent symbol
types. It does not prove `APS-C1`--`APS-C3`, choose a replacement IA strategy,
or reconcile directions, debts, priorities, TODOs, or state packets.

