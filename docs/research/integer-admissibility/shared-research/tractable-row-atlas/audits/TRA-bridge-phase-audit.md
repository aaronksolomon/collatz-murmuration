# Bridge, Coarea And Full-Phase Return Audit

Date: 2026-09-10. Status: mathematical and strategic review complete at the
scope below. One scoped corollary promoted; no probe, novelty certification
or adoption of a replacement program.

## Source And Disposition

The user reports submission of the amended
[general-abstraction follow-up](../prompts/2026-09-10-TRA-renewal-segment-followup.md).
The pasted response is preserved in
[the received-text snapshot](../snapshots/2026-09-10-bridge-phase-return.txt),
including its unresolved attachment names and original claim labels.
Snapshot SHA-256: `6dcb8c81b57c07ce46db9b570c741e50fe67109bebba312cce634cbcf21b042c`.

Those labels and broad interpretations are source statements, not automatic
repository theorem statuses. The user authorized recording, evaluation and
reconciliation of the theory claims; the strategic proposal is evaluated
here and preserved in the work ledger before any canonical adoption.

| Received claim | Verified status and disposition |
|---|---|
| A: block drift and DistinctScore scale by the endpoint-height difference | Correct for a fixed odd-phase channel. Direct corollary of `XRS-R19`; promote as `TRA-S97.1`–`.3`, explicitly independent of actual negative-path realization. |
| C: fixed-channel scores can miss internal numerator variation | Correct existential statement, not a statement that every channel has multiple numerators. `TRA-S97.4` supplies a two-word analytic witness. No zero/nonzero collision is asserted. |
| Any segment-length/count theory loses the internal bridge | Too broad. All indexed adjacent-channel lengths reconstruct the bridge, `TRA-S97.5`. A single channel summary, an aggregate maximum, and the complete indexed segment data are different observation maps. |
| B: height-coarea phase identity | Correct, already exactly `IA-R2.11` with the source-character identity and existing rooted-loss weights. Record the explicit full-$D$ specialization below; no duplicate named result. |
| Positive mass is the same target | Correct: the existing identity is $\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L))$. There is one full-$D$ target, not an additional independent obstruction. |
| Coarea and compulsory complexity | Existing `CBR-R3`, `CBR-R5`, `SDP-R18l`, not new bounds. Preserve nontrivial positive-cycle and coprime hypotheses; the plateau floor is asymptotic as $u\to\infty$. |
| Canonical candidates and completion fibers are distributive lattices | Retain the legal-bridge/order-ideal correspondence and the specified `XRS-R31` completion fibers. Do not extend this to arbitrary endpoint-residue fibers or arbitrary observation/window intersections. |
| Two directional boundary geometries | Valid after an explicit Knight permutation of both sets and weights. The plateau count is not the sum of level-boundary sizes; the latter counts height jump magnitudes. |
| Phase-preserving removal | Existing open neutral-descent interface, characterized by `RR-R8.3`. Strict legal subideal and exact phase preservation are needed; positivity of removed mass or exposure alone does not force neutrality. |
| The bottom-layer version has failed, hence global compensation is necessary | `OAC-R21` refutes a specified bottom-only reduction on an exposed legal ideal. It is not a zero-ideal counterexample and does not eliminate every zero-restricted bottom argument or force a unique replacement architecture. |
| Stop sharpening scalar drift; prioritize phase/coarea or neutral descent | Strategic recommendation, not a consequence excluding all scalar improvements. Worth preserving as a proposed change of emphasis; neither proposed connector is proved. |
| Novelty claims | Provisional. The named classical/Christoffel precedents are supported at the source-register scope; the project already records semimodule/path antecedents. No systematic prior-art review or priority claim is completed. |

## Symbol And Coordinate Reconciliation

| Received notation | Retained notation and scope |
|---|---|
| $p_t(L)=m_t-L_t$ | $j_t(L)=t+\lfloor tz/u\rfloor-L_t$ from `IA-R2`; these are physical one positions, not the zero-prefix coordinate $\mathfrak p_t(L)=j_t(L)-t$. |
| $m_t$ | Mechanical one position $t+\lfloor tz/u\rfloor=\lfloor tn/u\rfloor$; avoid confusing it with the mechanical minimax value. |
| $d=t_1-t_0$ | $u(B)$, avoiding the reserved sheet divisor $d=\gcd(n,u)$. |
| $N_B$, $A_B$, $h_\pm$ | Existing `XRS-R19` channel length $n(B;L)$, mechanical gap sum and endpoint heights. |
| $S(N,U)$ | $\operatorname{DistinctScore}(N,U)$; do not confuse with positive ideal mass $S_+$. |
| $c_t$ | Canonical rooted-loss weight $\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$. |
| $C(J)$ | Explicit sum of $\omega_t$ over temporal phases, or correctly permuted weights over Knight ranks; no new global operator. |
| $J_h^{\rm temp}$, $J_h$ | Temporal superlevel set versus its Knight image, defined below. |
| “Zero lives in the potential, not its gradient” | Interpret only for a declared lossy gradient summary. The anchored full gradient is equivalent to the potential. |

No new global notation or symbol-registry entry is required.

## Existing Phase Identity In Reconciled Coordinates

Use the legal domain and gap word in `TRA-S97.1`. Put
$H=\max_tL_t$, $J_h^{\mathrm{temp}}=\{t:L_t\ge h\}$ and
$\omega_t=2^{\lfloor tn/u\rfloor}3^{u-1-t}$. The source-character
identity and `IA-R2.11` give

```math
\begin{aligned}
\rho(w(L))&=\sum_{t=0}^{u-1}\omega_t2^{-L_t},\\
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
&=\rho_{\mathrm{mech}}-\rho(w(L))
=\sum_{h=1}^{H}2^{-h}\sum_{t\in J_h^{\mathrm{temp}}}\omega_t
=4S_+(I(L)).
\end{aligned}
```

This is a restatement of an existing exact identity. To verify it directly,
substitute $j_t=\lfloor tn/u\rfloor-L_t$ into the word numerator,
then expand $1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$. Legality gives
$j_t\ge0$, hence every contributing $h\le L_t\le\lfloor tn/u\rfloor$;
the individual dyadic-weighted terms are integers. Modulo the odd
$D=2^n-3^u$, $2^{-h}$ equivalently denotes the modular inverse power.
Thus the sum equals $\rho_{\mathrm{mech}}$ modulo $D$ exactly when
$D\mid\rho(w(L))$. This is prime-compatible, but not an exclusion proof
for either prime or composite determinants.

For the directional geometry, use
$r=[zt]_u$, $t(r)=[z^{-1}r]_u$ and
$J_h=\{r:L_{t(r)}\ge h\}$. Then

```math
\sum_{t\in J_h^{\mathrm{temp}}}\omega_t
=\sum_{r\in J_h}\omega_{t(r)},\qquad
|\partial_qJ|=\sum_{r\bmod u}
|\mathbf1_J(r)-\mathbf1_J(r-q)|\quad(q\in\{1,z\}).
```

The established coarea identity gives
$\sum_h|\partial_zJ_h|=2\operatorname{rise}(L)\le2z$.
In the other direction,
$\sum_h|\partial_1J_h|=\sum_r|L_{t(r)}-L_{t(r-1)}|$.
The retained plateau count is
$1+\#\{1\le r<u:L_{t(r)}\ne L_{t(r-1)}\}$: it is an unweighted,
linearly cut count, not either displayed cyclic variation sum.
The existing square-root plateau floor therefore cannot be inserted as an
equality for a boundary sum. Support $\sigma(L)\ge1867$ and ideal-bottom
count at least $934$ apply to hypothetical nontrivial positive cycles in
their coprime scope, not to arbitrary legal test bridges.

## Information Boundary And Strategic Evaluation

The useful synthesis is to ask whether legal placement and full-phase
arithmetic can jointly impose a zero-necessary restriction, or force a
proper same-phase descendant. These are concrete connectors to existing
geometry, not claims that the scalar identities are false or useless.

The return overstates a potential/gradient dichotomy. Since $L_0=0$, all
adjacent differences determine $L$, its superlevels and its phase. A method
limit must specify which differences, aggregates or costs are retained.
Nor does different numerator within one channel prove inability to exclude
its entire zero population: a necessary scalar inequality could reject all
of it. The promoted theorem deliberately stops at nonresolution of the
numerator and exhibits no mixed zero/nonzero fiber.

The return's proposed phase/coarea equation adds no information by itself;
it gives a useful geometric presentation of the existing full target.
The research gain would be a uniform restriction or descent theorem that
uses that presentation without first solving or reconstructing the entire
endpoint problem. It need not add logically independent data to be useful.

The two proposals correspond to existing zero-selectivity and typed
neutral-descent questions. They do not establish that every hypothetical
zero belongs to a special TRA repair family. Both family realization and
coverage remain obligations. Replacing the current emphasis is not silently
adopted by recording this assessment.

## Compute Proposal Audit

No probe was launched. The suggested feature tuple requires three repairs
before it defines a discriminating experiment:

1. **Population.** Actual full-$D$ zero bridges need not exist on any small
   test row. “Zero-compatible” must name a relaxation fixed independently
   of the tested statistic; matched missing residues are empty fibers, not
   bridges with measured level data. Existing zero-free rows cannot supply
   a zero-versus-nonzero classifier. A hole comparison instead needs a
   target-indexed envelope or feasibility predicate, defined even on empty
   targets, and independently specified matching criteria.
2. **Target disclosure.** Retaining all $[\sum_{t\in J_h^{\mathrm{temp}}}
   \omega_t]_D$, with their level indices, determines the target by their
   weighted sum. A perfect zero classifier from that tuple is built in.
   Use it for exact auditing only unless a declared lossy statistic or
   separately costed decision procedure is the object being tested.
3. **Quantifiers.** A finite null comparison only limits its declared
   statistic on its finite population. It does not prove coarea geometry
   target-blind in general. A finite difference is a candidate invariant,
   requiring the same legality, prime/full-$D$ and physical-scope checks.

The ledger preserves proposed branch identifiers and successor obligations;
this audit is neither a preregistration nor compute authorization.

## Literature And Novelty

The [comparison register](../references/sources.md) identifies the inspected
sources, inherited verification and inaccessible full text. None is a logical
import to TRA-S97. In particular, the already documented rational-path and
semimodule literature broadens the prior-art comparison beyond Collatz word
papers. The distinctive candidate is the specific full-$D$ arithmetic
coupling to that geometry; the ambient lattice vocabulary alone is not a
novelty finding. This pass does not decide priority for the combination or
for individual renewal lemmas.
