# Charged Order-Ideal Bridge Proof Audit

Date: 2026-08-03

Status: completed claim, dependency, scope, and architecture audit

## 1. Audit Question

Can the cyclic full-zero OAC system be treated as the $e=0$ specialization
of the charged-open UT system strongly enough to yield one common coordinate
descent for cycles and hypothetical unbounded trajectories?

The audit separates four issues that must not be conflated:

1. the weighted-ideal scalar algebra;
2. the endpoint-constrained linear operator;
3. local first-crossing admissibility; and
4. preservation of the global counterexample class.

## 2. Claim Disposition

| Claim | Status | Disposition |
|---|---|---|
| One lifted-$e$ mass ladder $S=G_e+jD$ exists on every typed positive row. | **Proved** | COI-R1; exact reformulation of UT-R14 with OAC specialization. |
| $e=0$ recovers the OAC ground on both gcd branches. | **Proved** | COI-R1.5--R1.6; noncoprime scaling is SDN-R7e. |
| Residue charge zero is the same as closure of the selected segment. | **False as stated** | It means $D\mid e$ and makes the word integer-admissible at $\rho/D$; selected-start closure requires $e=0$. |
| Neutral-filter translation is all-row. | **Proved after scope extraction** | COI-R2; UT-R15's translation proof does not use its coprime Knight clauses. |
| The ballot-barrier criterion is all-row. | **Proved after scope extraction** | COI-R2.4--R2.8; only temporal exponent counts and typed cell correspondence are used. |
| A ballot-safe child remains a finite first crossing. | **Proved** | COI-R2 under the stated top-row and legal-decoding hypotheses. |
| A ballot-safe child inherits unbounded continuation. | **Open / unsupported** | The translated endpoint is not on the known parent tail. |
| Ballot failure forces a state below the source root. | **Open / unsupported** | It exposes an earlier positive denominator only. |
| The fixed-$e$ matrix changes rank at $e=0$. | **False** | COI-R3: the same square matrix has Smith form $\operatorname{diag}(1,\ldots,1,D)$ for every right-hand side. |
| The zero target is arithmetically and dynamically special. | **Proved** | COI-R3: target order and noncoprime cofactor stratum change; closure also supplies period data. |
| An arbitrary repeated realized segment has unconstrained endpoint rise. | **False** | COI-R4 proves that its odd repetition cofactor divides the exact rise. |
| A physical rising first crossing may be a repeated shorter word. | **Excluded in two ways** | COI-R4 applies, and the strict first-crossing definition already excludes a positive-denominator base prefix. |
| Cycles and unbounded tails have no common finite crossing object. | **False** | COI-R5 gives the least-state cycle first-crossing cut. |
| The common finite object gives a common counterexample descent. | **Not proved** | Rung descent raises the start and does not transport continuation. |

## 3. Exact Algebra Audit

### 3.1 Ground representative

For a nonempty lifted-$e$ fiber,

```math
4S=M-Dx-2^ne.
```

Because $D$ is odd, the congruence
$4G_e\equiv M-2^ne\pmod D$ has one representative in
$\{1,\ldots,D\}$.  Positivity rules out a lower representative
$G_e-D$, including the $G_e=D$ zero-residue convention.  This makes
$j\ge0$ exhaustive.

At $e=0$, $\rho=Dx$ and $x\equiv3\pmod4$, so the maximal quotient used by
UT-R14 is exactly the OAC $X_\star$.  No untyped reduced-row identification
is made on a noncoprime row; `SDN-R7e` supplies the typed cofactor scaling.

### 3.2 Child orientation

If the removed mass is $rD$, then

```math
\rho(K)-\rho(L)=4rD.
```

The cylinder change is $+4r$, not $-4r$.  Therefore

```math
j\mapsto j-r,
\qquad
x\mapsto x+4r,
\qquad
x+4j\mapsto x+4j.
```

Any statement calling this numerical descent is wrong.  The scalar
“mismatch” coordinate does not contract along the edge; its natural affine
combination is conserved.

### 3.3 Sheet protection

The barrier condition is independent of gcd.  For an internal seam
$t=su_0$,

```math
\left\{\frac{tz}{u}\right\}=\{sz_0\}=0,
```

so the seam bottom cell is protected on every top row.  This excludes a
bottom-seam-containing filter only from the ballot-safe child class.  It does
not exclude the filter algebraically and does not make the earlier crossing
a descent.

## 4. Operator And Target Audit

The free open path has $k$ equations in $k+1$ states and trivial rectangular
Smith cokernel.  Adding $x_k-x_0=e$ creates a square matrix of determinant
$D$ and Smith form $\operatorname{diag}(1,\ldots,1,D)$.  Since the matrix
does not contain $e$, zero is not a matrix-rank singularity.

The target does change sharply:

```math
\operatorname{ord}_D[2^ne]
=\frac D{\gcd(D,e)}.
```

On sheets, the affine congruence is uniform but its decoder stratum is not:
endpoint zero has $D_{\mathrm{cof}}\mid S$, while a physical positive first
crossing has $D_{\mathrm{cof}}\nmid S$.  This is why closure-free carry
mechanics transfer and absolute cyclic sheet-rigidity results do not.

## 5. Proper-Power Audit

For $w=v^m$, both determinant and numerator acquire the same odd cofactor
$C_m$.  The endpoint identity forces $C_m\mid e$.  Thus any realized segment
with $C_m\nmid e$, in particular $0<|e|<C_m$, is primitive.  The physical
bound $0<e<mU/3$ and elementary estimate $C_m>mU/3$ trigger this gate.

This divisibility statement is sign-independent: $N,U\ge1$ imply
$D_0=2^N-3^U\ne0$, and the proof uses no positive-row, legal-profile, or
order-ideal hypothesis. A physical rising first crossing returns to
$D_0>0$ because its full determinant is $C_mD_0>0$.

No coprimality, cycle-scale bound, or computation enters.  At $e=0$, the
same identity instead permits cofactor cancellation and recovers the
existing SDN proper-period reduction.  A strict first-crossing word is also
primitive for the simpler reason that a repeated base with positive full
denominator would be an earlier positive-denominator prefix.  COI-R4's new
content is the divisibility gate for arbitrary finite realized segments.

## 6. Cycle-Cut Audit

For a least-period positive cycle, the full denominator is positive because
$\rho_N=D_Nm>0$.  Multiplicative independence excludes intermediate
$D_t=0$.  Minimality forces the first bit to be one, since an initial
zero-bit would send $m$ to $m/2<m$; thus the crossing occurs after a strictly
negative prefix.  A negative-to-positive first crossing cannot end with a
one-bit, because that changes $t-u_t\lambda_3$ by
$1-\lambda_3<0$.

Least-period distinctness makes the least state unique within the period.
Thus a proper cut rises strictly, while a full-period cut has $e=0$.  The
trivial $1\leftrightarrow2$ cycle is a boundary case outside $0<z<u$; no
nontrivial-cycle size theorem is imported.

## 7. Architecture Verdict

The opening push supports the following exact statement:

> Cyclic and open first-crossing problems share a boundary-marked charged
> order-ideal system.  Charge zero is a regular affine specialization but a
> singular target/decoder/dynamical stratum.

It does not support a shared well-founded descent.  The global properties
are hereditary under different operations:

- cyclic closure survives neutral deletion and proper-period reduction;
- unbounded continuation has no proved invariance under the $+4r$
  translation.

Accordingly, the new workspace is promoted as a common theorem layer.  IA
Direction 07 and UT Direction 02 remain separate and current.  A strategy
merger is gated on continuation transport, original-orbit realization, or a
ballot-failure descent theorem.

No computation was run because every deciding issue was exact and no
candidate finite predicate survived as the bottleneck.
