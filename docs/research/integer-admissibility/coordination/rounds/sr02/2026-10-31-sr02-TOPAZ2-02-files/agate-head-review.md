# Independent review of AGATE2/03 A7 — same-root head budget

**Date:** 2026-10-31, America/Los_Angeles. **Reviewer:** internal task
`repair_theory`, under TOPAZ2; a noncoauthor of AGATE2's A7 result.
**Object:** [AGATE2/03](../2026-10-31-sr02-AGATE2-03-work.md), sections
4.2–4.3, equations A7.1–A7.4, at Git blob
`5e30487b921efb6955ec9a86c33f43437a8c5642`.
**Verdict:** **ACCEPT the analytic implication, the same-root interpretation,
the certificate design and the all-sector coverage argument.** Conditional
on the adopted E64 certificate and the three supplied exact native-head
witnesses, the conclusion $m\ge2111$ follows. No analytic proof gap was found.
**Finite-evidence boundary:** the new three-word arithmetic certificates are
author-executed evidence. This review inspected their contents and checker
semantics but performed **no independent numerical replay**. It must not be
reported as independent computation or canonical promotion.

## 1. Inspected source pins and scope

| Source | Git blob | Role |
|---|---|---|
| [AGATE2/03 sections 4.2–4.3](../2026-10-31-sr02-AGATE2-03-work.md) | `5e30487b921efb6955ec9a86c33f43437a8c5642` | Exact new theorem and corollary under review |
| [Three-root certificate](../2026-10-31-sr02-AGATE2-03-files/three-root-certificate.json) | `2cc08c36a96bb0e8eace92fd997f1d0ed83dc605` | Complete words, counts, endpoints, head numerators and positive witnesses |
| [Canonical SRNP-R2/R3/R4](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | `94c51247dee8be2cc1463d585cac57c8612497fb` | Basin-free scalar/root bounds, E64 completeness, low-minimum transfer |
| [Original independent E64 receipt](../../sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json) | `9472ec3c754365fe9c0eee1031b03d1dbf0d1868` | Directly inspected ordered survivor list underlying canonical R3 |
| [AGATE copied E64 input](../2026-10-31-sr02-AGATE2-03-files/e64-input.json) | `1ad48fd8f215bde3d521776d5ebf199e9cf26394` | Pinned import used by the author check |
| [Saved-head checker](../2026-10-31-sr02-AGATE2-03-files/verify_head_budget.py) | `6f92cd8208461edfe582031dfe84e689988c13a5` | Source inspection only; not executed in this review |
| [Saved-head preregistration and run account](../2026-10-31-sr02-AGATE2-03-files/head-budget-run.md) | `ea157914ab8902d2e8a94ac4d836224ddc933020` | Exact author domain, commands, counters and outcome |
| [Evidence receipt](../2026-10-31-sr02-AGATE2-03-files/evidence-receipt.md) | `6128d8bb6dbada37afb281d69d6a6d492980b0a4` | Author execution, file identities and raw-archive availability |

The reviewer did not author A7, its checker or its source certificates.
The scope is the analytic proof and the semantics/adequacy of the supplied
finite evidence. No new trajectory transitions, exponent/numerator replay,
root census, parameter scan, E64 reconstruction or formal check was run.
The expanded raw evidence archive was not fetched or independently hash-checked
in this review. Its existence and hashes remain the author's documented
provenance statements. The three-root corollary has a self-contained compact
verification route through the inspected JSON and the imported E64 receipt;
it does not require accepting all seventy saved-head outcomes.

## 2. A7.1 and A7.2: the same-root numerator budget — ACCEPT

Fix one ordinary integer entrance $m$, its retained native head $U$ of length
$h$ and weight $a$, and a completion $W=UV$ of the prescribed total counts
$(n,u)$. Put $v=u-a>0$. Concatenation gives exactly

```math
\rho(W)=3^v\rho(U)+2^h\rho(V).
```

For any feasible suffix of length $n-h$ and weight $v$, its ordered odd
positions satisfy $p_t\ge t$. Hence

```math
\rho(V)\ge\sum_{t=0}^{v-1}3^{v-1-t}2^t
=3^v-2^v>0.
```

Placing all suffix ones before all its zeros attains this lower numerator
symbolically. This is the complete unrestricted binary-word lower extremum
for those suffix counts. It supplies no assertion that this minimizing
suffix is native at the actual head endpoint or returns to $m$.

If the completed word returns to that SAME $m$, the full affine equation is
$\rho(W)=Dm$, where $D=2^n-3^u>0$. Dividing by $3^u$ yields

```math
\eta m
=\frac{\rho(U)}{3^a}+\frac{2^h\rho(V)}{3^u}
>\frac{\rho(U)}{3^a},\qquad \eta=\frac{D}{3^u}.
```

Substituting the fixed-count suffix minimum gives the stronger inequality

```math
Dm\ge3^v\rho(U)+2^h(3^v-2^v).
```

Both statements are necessary conditions on the same root and same head.
The strict inequality uses $v>0$; it would need modification for a head
already containing all odd inputs. Here the actual heads have length 64,
so $v=6597-a>0$ is indisputable. Feasibility of the remaining counts is
also automatic in the stated fixed-row application.

No separate numerical witness, independently optimized prefix or different
rational fixed point is substituted for $m$. The unknown suffix contributes
positively and cannot remove head credit that already exceeds the complete
return budget. This correctly applies the established affine identity rather
than proposing an independent second closure equation.

## 3. A7.3: product interpretation — ACCEPT with precise equivalence

On the same native prefix, the exact affine equation gives

```math
\Pi_U=\frac{2^h T^h(m)}{3^a m}
=1+\frac{\rho(U)}{3^a m}.
```

It is also the product of $1+1/(3x_j)$ over the actual odd-source states
of that head. Thus $\Pi_U<1+\eta$, or the corresponding logarithmic
pressure inequality, is equivalent to the FIRST, prefix-only inequality
of A7.2. It is not equivalent to the stronger fixed-remaining-count lower
envelope. The later source text already distinguishes the first weaker
inequality from the stronger one; this precision does not expose a proof
defect and does not affect the three exclusions.

## 4. The strict eta inference and native certificate logic — ACCEPT

The canonical SRNP-R2 scalar states

```math
\left\lceil\frac{3^u-2^u}{D}\right\rceil=605.
```

The exact implication is the strict chain

```math
604<\frac{3^u-2^u}{D}
=\frac{1-(2/3)^u}{\eta}
<\frac1\eta.
```

Therefore $\eta<1/604$. This inference neither approximates logarithms nor
uses an unstated lower-period or convergence result. Accordingly,

```math
604\rho(U)>m3^a
\quad\Longrightarrow\quad
\frac{\rho(U)}{3^a}>\frac m{604}>\eta m,
```

contradicting the first inequality of A7.2. The source correctly needs only
this weaker criterion for its three particular exclusions.

The JSON provides each complete chronological word, its claimed weight,
integer endpoint, exact head numerator and positive witness. Its prescribed
verification is logically sufficient: count the ones, derive $\rho(U)$
directly from their positions, and verify

```math
3^a m+\rho(U)=2^{64}x_{64}.
```

Given an integer start and that integer endpoint, the whole prescribed word
must be native. At a first incorrect parity branch, the next value has an
odd numerator over 2. If a subsequent value is $A/2^b$ with $A$ odd and
$b\ge1$, an even branch gives $A/2^{b+1}$ and an odd branch gives
$(3A+2^b)/2^{b+1}$, again with odd numerator. The denominator cannot cancel.
Thus the endpoint identity and independently derived word numerator provide
a native certificate, without requiring a separate assertion that the word
was observed on the correct trajectory.

## 5. Finite evidence and checker inspection — sufficient structure, no replay

The inspected three-root certificate specifies:

| Candidate minimum | Head weight | Claimed boundary-64 endpoint | Reported positive witness $604\rho(U)-m3^a$ |
|---:|---:|---:|---:|
| 703 | 44 | 37624 | 362504351443283167449421 |
| 1055 | 43 | 18812 | 81954443084794117742543 |
| 1583 | 42 | 9406 | 7877977330114570210549 |

These are source-recorded exact integer witnesses, not values newly computed
by this reviewer. Their decimal signs are positive; independent validation
of their derivation requires the explicit word-sum and endpoint checks above.
This receipt does not claim to have executed those checks.

The saved-head checker was read, not run. It pins the copied E64 input by
Git blob identity, checks the saved-history hash against the author's earlier
receipt, takes the 64 source parities, and obtains the head numerator in two
ways: from the saved endpoint and from the odd-position sum. Their equality
is enough to establish the native word and endpoint by the preceding lemma.
Individual intermediate saved integers need not be trusted to establish this
head-budget implication once the word and endpoint identity are correct.

The checker then forms the required numerator $Dm$, the prefix contribution,
and the exact full-count lower envelope with integer arithmetic. It records
negative required-minus-lower margins as exclusions. Its weaker prefix test
uses $3^v\rho(U)\ge Dm$, correctly including equality because the remaining
suffix numerator is strictly positive. Zero lower-envelope margin is not
misreported as exclusion; a passed envelope is not asserted to attain a
native completion.

No code-level mathematical defect was found in these operations. This is a
source-semantic finding, not independent execution, output hash verification
or certification of the author's full seventy-root run. Section 4.4's claims
about the other 67 roots, exact full-count ceilings and unchanged strip
capacities are outside this scoped acceptance. They are unnecessary for A7.4.

## 6. A7.4: all-sector minimum improvement — ACCEPT conditional on the witnesses

The original independently authored E64 receipt was read directly, rather
than accepting only the new certificate's copied initial entries. It lists
the first four survivors as

```math
703,\quad1055,\quad1583,\quad2111.
```

Canonical SRNP-R3 supplies the complete covered set in $[605,68052]$;
the original receipt's survivor list is reused with that adopted completeness
theorem, not treated as a new unproved census.

For a target of least shortcut period 10456 and odd count 6597, SRNP-R2
first gives $m\ge605$ and the native residue conditions. If $m\le68052$,
SRNP-R4 forces full-period first coefficient contraction. Its actual minimum
therefore has the 64 expanding native bits required for membership in the
complete E64 set. Subject to the three exact witness checks, A7.2 excludes
its first three entries, leaving $m\ge2111$.

If instead $m>68052$, the new lower bound holds automatically. This covers
both high and low minima and all proper/full-period first-hit alternatives.
It does not strengthen the separate proper-hit lower bound $m\ge68059$.
No minimum/canonical-cut identification is used, and no convergence basin,
external period floor or local-minimum-count theorem is imported.

## 7. Final disposition and remaining verification obligation

**ACCEPT** A7.1–A7.3 as analytic consequences at their exact hypotheses.
**ACCEPT** the eta inference, integer-endpoint native certificate principle,
and the all-sector inference to A7.4 from canonical E64 completeness plus
the three supplied native-head witnesses. The improvement is a new fixed-row
use of an existing compulsory head budget, not a new independent closure
identity or a full-row exclusion.

**Retain the finite-evidence boundary:** this no-execution review does not
upgrade author arithmetic into an independently reproduced certificate.
Before describing the three-root evidence as independently checked by
computation, perform an authorized exact check of the three supplied words,
their weights, numerators, integer endpoint identities and positive margins.
Reconstructing all E64 or replaying all seventy heads is not logically
necessary for that narrow new obligation when the adopted E64 theorem is
reused. Canonical adoption and any promotion-critical reproduction remain
with Codex under the existing process.

No analytic correction or blocking mathematical gap was found. No remote
files or AGATE-owned work were changed by this review.
