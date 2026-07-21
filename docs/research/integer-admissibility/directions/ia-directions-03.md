# Integer Admissibility Directions 03 — Full-Support Repayment Residual

Date: 2026-07-19

Status: frozen; superseded by
[`ia-directions-04.md`](./ia-directions-04.md)

Supersedes:
[`ia-directions-02.md`](./ia-directions-02.md)

## 1. Objective And Epoch Change

The objective remains full exclusion of nontrivial positive integer cycles.
CBR-R2--CBR-R7 complete the canonical boundary extraction, normalization,
full-support repayment, and all-gap packing steps that governed IA-02.  The
active problem is now to close the residual population forced into large or
highly distributed boundary complexity.

The exact theorem statements and hypotheses are in
[`central-bridge-results.md`](../central-bridge/central-bridge-results.md).
The theory return, audit, priority review, and computation provenance are in
[`central-bridge-work.md`, Entries 6--8](../central-bridge/central-bridge-work.md#entry-6-algebraic-reduction-theory-return-and-audit).
No all-bridge contradiction is currently proved.

## 2. Established Reduction

On a coprime positive-$D$ row in the IA strip $0<z<u$, a hypothetical
least-period positive cycle supplies a nonzero legal bridge $L$ with:

1. an exact content-one canonical boundary $Q_L^\partial$, support
   $K(L)$, a unimodular inverse, and complete fixed-row legality data
   (CBR-R2);
2. strictly nested legal binary layers, $M(L)\le K(L)-2$, exact coarea and
   Green pairing, near-flat mechanical weights, and Knight/temporal boundary
   ledgers (CBR-R3);
3. a positive dense representative and a full-support boundary repayment
   quotient recovering the exact odd orbit (CBR-R4);
4. simultaneous packing across every source-free Knight gap and the necessary
   plateau-rank inequality

   ```math
   3^{\lceil u/K\rceil-1}
   <\frac{2}{3\delta}\left((K+1)2^M-K\right),
   \qquad
   \delta=\frac{D}{2^n},
   ```

   together with $K\ge(\sqrt{\log_2 3}-o(1))\sqrt u$ on row families with
   $\log(1/\delta)=o(\sqrt u)$ (CBR-R5);
5. an exact constant-coefficient Fourier and positive boundary-work identity
   (CBR-R6);
6. coefficientwise positive repayment, equivalently strict octave ordering
   of the scaled odd orbit, whenever $M(L)\le2$ (CBR-R7); and
7. the unit-free row-uniform laws

   ```math
   K(L)(\log H_Q+\log u)=\Omega(u),
   \qquad
   K(L)(M(L)+\log u)=\Omega(u)
   ```

   for every least-period admissible canonical boundary in the coprime domain
   (CBR-R8).

CBR-R1 separately proves that the former universal all-legal loss shortcut
is false.  Loss arguments must use the admissible residual or another exact
connector.

## 3. Discharged IA-02 Work

- IA-02 A1/A2 and debts D1/D2 are discharged in the coprime IA strip by the
  canonical content-one boundary, exact legality decoder, valuation formulas,
  and nested layers of CBR-R2--CBR-R3.
- IA-02 B3/C4 all-gap packing is discharged for least-period admissible
  bridges by CBR-R4--CBR-R5, without the former coefficientwise primitive-exit
  hypothesis.
- The mechanical-weight distortion component of IA-02 Sequence C is proved
  by CBR-R3.  The universal loss forms remain retired by CBR-R1.
- CBR-R8 discharges IA-03/D1 by proving the unit-free row-uniform canonical
  boundary and bridge-height complexity laws.
- Further generic deficit sampling, larger undirected cap censuses, and a
  separate fixed-$K$ nested two-cap program are not current priorities.

## 4. Live Debts

| ID | Exact debt | Discharge condition |
|---|---|---|
| IA-03/D2 | Low-height octave exclusion | Prove that a least-period positive Collatz orbit cannot satisfy the CBR-R7 strict octave ordering when $M(L)\le2$. |
| IA-03/D3 | Sign-changing boundary-work closure | For $M(L)\ge3$, turn CBR-R6's positive boundary-work identity into an isolated-boundary contradiction or a quantitative diffuse-work lower bound. |
| IA-03/D4 | Two-order high-rank closure | Combine large Knight-order boundary complexity with the temporal budget $\sum_h|\partial_zJ_h|\le2z$, reciprocal sliding mass, or lift-zero rigidity. |
| IA-03/D5 | Noncoprime completion | Extend the canonical reduction across the RBN-R12d cyclotomic cofactor, or prove that the surviving cycle population avoids it. |

## 5. Live Closure Portfolio

The residual proof work has three coordinated branches.

| Branch | Proved entrance | Open closure |
|---|---|---|
| Low height | CBR-R7 gives positive repayment and $U_0<U_1<\cdots<U_{u-1}<2U_0$. | Contradict least-period Collatz recurrence inside one octave. |
| Sign-changing repayment | CBR-R6 forces positive average boundary work; CBR-R7 localizes every sign change to a source with $|q_t|\ge5$. | Separate an isolatable steep source from work diffuse across many steep sources. |
| High rank / diffuse boundary | CBR-R3 gives exact Knight and temporal boundary ledgers and Fourier formulas; CBR-R5 forces rank growth. | Convert the mismatch of the two orders into reciprocal sliding, Green, or lift-zero contradiction. |

Reciprocal-cut D/E methods from IA-02 remain available as closing mechanisms,
but boundary extraction and sparse packing are no longer open prerequisites.

## 6. Immediate Work Order

1. Attack IA-03/D2 as the cleanest remaining theorem interface.  CBR-R7 has
   reduced this branch to octave-ordered positive odd coordinates rather than
   an unstructured bridge search.
2. Formalize the isolated-versus-diffuse alternative in CBR-R6 boundary-work
   variables, then connect its diffuse branch to the CBR-R3 two-order Fourier
   ledger and RBN-R2 sliding closure.
3. Activate the noncoprime cofactor only when a surviving argument reaches
   that layer.

## 7. Computation

The completed CBR-R5 reclassification of the $40\le n\le300$ adversarial
grid exactly excludes 84,828 of 142,770 sampled bridges and leaves no
$K\le5$ record.  Its 57,942 not-excluded records are concentrated in tall,
quantized, and dense generators; 2,623 have $M\le2$.  This is a finite sampled
classification, not a distributional or asymptotic theorem.  See
[`central-bridge-work.md`, Entry 8](../central-bridge/central-bridge-work.md#entry-8-cbr-r2--cbr-r7-priority-audit-and-residual-reclassification).

The targeted low-height panel generated 155,220 unique exact-height bridges
through $n=300$.  CBR-R5 certified 142,330 and CBR-R7 response sign certified
another 9,151, leaving 3,739 positive/octave-ordered response candidates and
no exact congruence hit.  See
[`central-bridge-work.md`, Entry 10](../central-bridge/central-bridge-work.md#entry-10-targeted-cbr-r7-low-height-panel).

Generic unconditioned bridge sampling is paused.  A further low-height panel
is useful only as a factor-conditioned expansion of the positive-response
residual, preferably on larger denominator-diverse rows; it should not merely
increase the same sample count.  A high-branch probe remains deferred until
IA-03/D3 specifies an exact isolation or diffuse-work quantity.  Computation
should not invent that proof architecture.

## 8. Rapid-Update And Handoff

Substantial theory pushes and completed compute rounds append to
[`central-bridge-work.md`](../central-bridge/central-bridge-work.md).  Edit this
file only when a proved interface or accepted top-level debt changes.  Broader
research summaries, priorities, state packets, and navigation remain on their
slower explicit-checkpoint cadence.

- [Central bridge results](../central-bridge/central-bridge-results.md)
- [Central bridge empirical results](../central-bridge/central-bridge-emp-results.md)
- [Theory result index](../../theory-result-index.md)
- [RBN results](../reciprocal-band-norm/reciprocal-band-norm-results.md)
- [IA state packet 02](../state-packets/ia-state-packet-02.md)

## 9. Accepted Low-Height Span–Pin Target

**Accepted 2026-07-20, then retired the same day after exact
counterexamples.**

For a nonzero legal coprime-row bridge with $M\le2$, let $m_i$ be its
repayment-span lengths, $\mu_i$ its CRT-minimal contracted amplitudes, and
$\mathcal A_\alpha(L)$ its weighted layer area, with $\alpha=2^{1/u}$.
The target is

```math
\sum_{j=1}^{K}\alpha^{j-1}
\left[
\mu_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right)
\right]_{(j)}^\downarrow
>
2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
```

CBR-R13--CBR-R14 prove that positive integral repayment forces the reverse
nonstrict inequality.  The exact CBR-C2 pass found 30 legal sampled bridges
with certified negative displayed gap, so bridge legality alone does not
force the proposed strict inequality.  Retaining the actual Knight exponents
rescues eight, but leaves 22 certified negative height-two cases on rows
$(46,29)$ and $(65,41)$.  This universal target must not be reused.

IA-03/D2 remains open.  The computation establishes strong CRT-pin density
and short unit-skeleton runs, but no replacement closure inequality is
promoted pending a new theory synthesis.  Any replacement must add structure
beyond independent rearrangement and beyond merely restoring the actual
span-start exponents.
