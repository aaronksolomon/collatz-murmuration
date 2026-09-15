# IA Tractability Boundary Work Ledger

Date opened: 2026-08-14

Status: active append-only ledger; no positive-cycle exclusion claimed

## Seed Context

This ledger records broad IA work at the tractability boundary exposed by the
Direction 10 whole-language and legal-kernel push. The governing theorem layer
is [tractability-boundary-results.md](./tractability-boundary-results.md).
Canonical notation follows the
[IA symbol glossary](../ia-canonical-symbol-glossary.md). Earlier source
theorems remain authoritative under their exact hypotheses.

## Entry 1: Direction 10 Whole-Language And Kernel Return

**Status: theory return preserved, reconciled, and audited 2026-08-14;
`TB-R1`--`TB-R5` promoted; strategy reconciliation deferred.**

The received return is preserved verbatim at
[IA-D10-theory-return-20260814.txt](./snapshots/IA-D10-theory-return-20260814.txt)
with SHA-256
`c0c9f6d7b12db1622c1eb2c914af0cac01f1b185c33ff6f6bfff62c819517358`.
Its source is the user-supplied GPT theory pass against frozen State Packet
12.3 and the IA Direction 10 open-theory prompt.

The return yielded four independent boundary advances and one exact extension:

1. the complete legal flat-core language is an exact arithmetic specialization
   of the multivariate order-ideal polynomial;
2. the unspecialized order-ideal polynomial is irreducible exactly when the
   poset is connected, hence on the rational-Catalan gap poset;
3. the canonical determinant norm fails the all-legal strict separator bound
   on the coordinatewise maximal legal ideal by an exact formula;
4. unrestricted interval flat-core syntax admits infinitely many exact kernel
   polynomials, all blocked by the first semimodule predecessor axiom; and
5. the binary/ternary Apéry resultant gcd gives a nonzero integer divisible by
   $D$ under admissibility, with split-root control still open.

The audit made three material corrections. First, the order-ideal
irreducibility proof now derives the variable partition from degrees and the
factor supports from specialization before invoking connectivity. Second, the
received positivity argument did not prove that the Apéry resultants were
nonzero; irreducible-binomial degree reductions do. Third, the resultant-gcd
proposal is not strategically independent of the earlier RBN/CRF/PLC
complementary-resultant program: it extends that program from cap polynomials
to the full Apéry language and inherits its root-switching debt.

Received `D10-R1` and `D10-R4` are already contained in `AOP-R7`. Received
`D10-R5`--`D10-R7` are reciprocal-coordinate restatements of `SDP-R18`,
`CBR-R2`, `RBN-R7`, and `IA-R3.35`--`IA-R3.36`. They are cross-referenced in
the [audit](./D10-theory-return-audit.md), not promoted under duplicate codes.

No broad resultant census was run in this integration pass. The exact open
issue is mathematical: define and control same-root and split-root
prime-power contributions, including ramified primes. A concise
[clarification prompt](./prompts/2026-08-14-IA-D10-clarify-prompt.md) records
that handback. Frozen Packet 12.3, Direction 10, and the current debt stack
remain unchanged pending an explicit strategy reconciliation.

## Entry 2: Exact Diagonal/Off-Diagonal Clarification

**Status: clarification return preserved and audited 2026-08-14; `TB-R6`--`TB-R7`
promoted; no search launched.**

The return answering Entry 1's clarification prompt is preserved at
[IA-D10-resultant-return-20260814.txt](./snapshots/IA-D10-resultant-return-20260814.txt)
with SHA-256
`493650fec58ec07708dcb21cc303a27eabfb0782330f3cf172011cdcf8d0cdb3`.
The complete claim and notation review is
[D10-resultant-clarification-audit.md](./D10-resultant-clarification-audit.md).

`TB-R6` promotes the exact full-Apéry factorization of the capped pairwise
resultant gcd into the original distinguished endpoint factor and a residual
off-diagonal factor. Its prime-power version remains valid when a row prime
divides $u$ or $z$. Exact recovery of common root labels returns the original
triple quotient and therefore creates no stronger endpoint.

`TB-R7` promotes two exact nonzero primitive legal witnesses. At
$(u,z,p)=(10,9,17)$, two separable off-diagonal factors fill the complete
$17$-component while the distinguished evaluation is nonzero. At
$(u,z,p)=(11,10,5)$, the same complete local filling occurs with $5\mid z$.
Thus ramification is neither necessary nor sufficient to explain the
contamination, and the scalar resultant gcd cannot be a prime-local legality
separator.

The global target remains unrefuted:

```math
A_L(\alpha)\ne0\pmod D
\Longrightarrow
\exists p^e\parallel D:
\quad
d_p^{\mathrm{Ap}}(L)+s_p^{\mathrm{off}}(L)<e.
```

Its content is now necessarily cross-prime: complete split filling must be
prevented at at least one defective prime power, even though it can occur at
individual tame or ramified primes. The audit records a narrow falsification
probe interface on $z=u-1$ rows, but this integration pass launched no search
and made no strategy-stack changes.

## Entry 3: Exact And High-Row Split-Cover Probe Round

**Status: compute round complete 2026-08-14; supporting evidence only; no
strategy-stack reconciliation.**

The exact $z=u-1$ probe exhausted every nonzero legal profile for
$3\le u\le16$: `13,402,681` profiles and `18,445` local off-saturation
records produced no global split-cover hit. At $u=16$, all four off-saturation
records have signature `11801:O|178327:0`. A seven-row exploratory panel at
$u\in\{26,27,28,31,35,39,40\}$ completed `700,007` uniform or
score-directed proposals, `389,323` unique exact classifications, and no
sampled global hit; its mutation component is not distributional.

A focused exact-uniform panel then sampled `25,022` nonzero legal profiles at
$u=191$, $z=190$, where $D=5q$ is squarefree, $D$ has 381 bits, and $q$ is a
379-bit prime. The
$p=5$ states were `0=15,836`, `D=5,160`, and `T=4,026`, with no `O` or `B`.
Every `D` profile received an exact all-prime followup, and all `5,160` full
signatures were `5:D|q:0`; there was not even a one-sided contact at $q$.

The checkpoint-consistent exact-row report is
`working_data/tractability_boundary/d10-split-analysis-01.md`. The high-row
operational manifest is
`working_data/tractability_boundary/d10-u191-gate-summary.md`, and the compact
factual theory handoff is
[2026-08-14-IA-D10-u191-compute.md](./prompts/2026-08-14-IA-D10-u191-compute.md).
No empirical or theoretical result is promoted from this finite probe round.

## Entry 4: Catalan Cofactor-Avoidance Successor

**Status: theory return contained and audited 2026-08-14; detailed work moved
to a distinct successor workspace.**

The GPT response to Entry 3's compute handoff found a positive bounded lift
that excludes every legal endpoint on $z=u-1$, then sharpened the remaining
two-resultant false-cover problem into a diagonal-free cyclotomic norm and an
injective quotient decoder. Because this is a new row-specific theorem program
rather than another broad tractability-boundary clarification, its source,
audit, `CCA-R1`--`CCA-R8`, proof, strategy, and debts are contained in
[catalan-cofactor-avoidance](../catalan-cofactor-avoidance/).

The tractability-boundary results remain authoritative for the imported
all-row Apéry and diagonal/off-diagonal foundations. Frozen Packet 12.3,
Direction 10, and the canonical debt stack remain unchanged.
