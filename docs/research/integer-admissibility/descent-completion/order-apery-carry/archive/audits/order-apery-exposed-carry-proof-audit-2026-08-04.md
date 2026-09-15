# Order-Apéry Exposed-Carry Push — Proof Audit

Date: 2026-08-04

Status: completed claim, dependency, notation, and strategy audit

Received sources:

- [`snapshots/order-apery-exposed-carry-theory-return-2026-08-04.txt`](./snapshots/order-apery-exposed-carry-theory-return-2026-08-04.txt),
  SHA-256 `773e6c884064dfa87ee3702a6b286792a8e5533251b85a0c7a2327789a20bd4d`;
- [`snapshots/order-apery-second-minimum-confirmation-2026-08-04.txt`](./snapshots/order-apery-second-minimum-confirmation-2026-08-04.txt),
  SHA-256 `6ca2e0c4c54b22178e50339d6ee1cf6cf5b491c2ca5227084f76751456dfd133`.

## 1. Disposition

| Received claim | Verdict | Repository treatment |
|---|---|---|
| Exact second bottom-stratum formula | Proved after the supplied excitation, endpoint, and unavailable-move repairs | Promoted as `OAC-R7b` |
| Positive state envelope and integral zero-gap corridor | Proved after making integer-admissibility and the nonwrapping interval explicit | Promoted as `OAC-R8` |
| Principal exact-carry inequality and cycle-scale exclusion | Proved | Promoted as `OAC-R9` |
| Odd $S_+$ pins the first cell; simultaneous low-rung decodes are disjoint | Proved at the stated cycle-facing/no-wrap scope | Promoted as `OAC-R10` |
| Comparable fixed-corner exact carries are absent at cycle scale | Proved after restricting to comparable decoded profiles and completing the common-block bound | Promoted as `OAC-R11` |
| Every decoded exact exchange has logarithmically growing corner rank | Not established | Retained as a proposed theorem audit target |
| All fixed-corner exact carries are absent | Not established | Not used to retire the two-corner closure branch |
| Partial single sheet orbit cannot itself carry full cofactor closure | Direct scalar calculation is sound | Recorded as a useful local observation only; no new theorem is needed for the active closure split |
| Repeated minimum core and transverse defect | Proved in the stated scalar mass scope from SDN-R5 and SDN-R7e | Promoted as the local construction in `OAC-R12` |
| Nonempty repeated core on a no-wrap rung one forces a residue below $D_{\mathrm{red}}$ | Proved: no-wrap makes its transverse filter proper | Promoted as `OAC-R12` |

## 2. Verified Proof Repairs

### 2.1 Second minimum

The prior audit correctly withheld the schematic formula.  The confirmation
supplies the missing definitions and closes the proof in two exhaustive
classes: a changed ambient-bottom set, or a one-cell extension of the unique
bottom-only minimizer with the same set.  The latter has exactly two legal
forms, horizontal and vertical.  `OAC-R7b` retains the $m=z-1$ and
no-second-value cases explicitly.

### 2.2 State and zero-gap estimate

The transfer sum is valid on the positive integer-admissible response, not
for an arbitrary legal profile without a response.  Here a zero gap means
$a_t+L_t-L_{t+1}=0$.  Mechanical balance bounds
each length-$j$ binary exponent by $jn/u+1$, giving the geometric envelope in
`OAC-R8.1`.  Along a nonwrapping zero-gap interval,

```math
x_{s+\ell}+1=(3/2)^\ell(x_s+1),
```

and integrality supplies the needed $2^\ell$ divisibility.  The final
polynomial estimate uses the exact `CC-R11` consequence
$D/2^n>10^{-3}n^{-13.3}$ before division by $u$.

### 2.3 Principal carry

For a comparable principal exact filter, the existing SDP/SDN first and last
contact theorem pins both ends.  The one-generator formula supplies one
support interval and zero lower gaps inside it.  Applying `OAC-R8` to that
interval proves `OAC-R9.1`.  The cycle-scale numerical comparison uses only
the existing polynomial rung window and `IA-R9.0`; a coarse bound is

```math
2\nu_2(h)+\nu_3(h)+\Gamma_{\mathrm{zg}}+3
<53\log_2u+83<u
\qquad(u\ge1.375\times10^{11}).
```

Thus this is an all-gcd result, but only for comparable principal exact
carries.

### 2.4 Comparable multi-corner carry

For $M<L$, the exact generator formula genuinely partitions the positive
support of $L-M$: after each generator, the continued support has zero lower
gaps until the next generator, while separated support components have a
common-profile block.  The state-difference recurrence on a common block is
integral because both endpoints decode.  This gives `OAC-R11.1` (with the
endpoint-safe final additive $+1$) and its fixed-rank consequence.  It does
not extend to an incomparable pair through its meet.

### 2.5 Low rungs

The parity pin follows from the unique least dyadic term in the column
expansion.  For paired decodes, ground bottoms lie below $G$ and no-wrap
rung-one bottoms lie above $G$; finite ideal intersection would contain a
common ambient minimum.  No decoder-spectrum crossing theorem is inferred.

## 3. Unpromoted Boundaries

The proposed *incomparable* exchange-rank recurrence is not a complete proof
as received.  Its meet need not have integral repayment, so the zero-gap
divisibility step cannot be applied there.  This does not affect the complete
comparable proof in `OAC-R11`.

The proposed transverse variable is named $\Xi(L)$ in the source.  That glyph
already has the central meaning $\Xi(U,V)$ for a contact-factor prefix
numerator, so `OAC-R12` uses the OAC-local descriptive
$\operatorname{def}_{\mathrm{tr}}(L)$.  The rung-one bound is valid only with
both no-wrap and nonempty-core hypotheses: no-wrap makes the transverse filter
proper and therefore forces the required core-mass inequality.

`\Gamma_{\mathrm{zg}}$ is deliberately OAC-local.  It is a defined corridor
constant, not a new project-wide symbol.  The established `$\vartheta_k$`,
`$\beta_k$`, and `$\tau_k$` notation is retained; no `$q_k$` or
`$\widehat q_t$` collision is reintroduced.

## 4. Strategy Consequence

Direction 03 is active.  Bounded comparable exact carries are removed as a
closure front, but bounded-corner incomparable exchanges are not.  The
immediate debts are bounded-rank positive-overshoot exclusion, high-corner
completion, low-rung decoder rigidity, and a separate proof-or-falsification
audit of the incomparable exchange proposal.
