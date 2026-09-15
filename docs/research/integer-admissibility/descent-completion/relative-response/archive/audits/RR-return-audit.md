# Relative-Response Return Audit

Date: 2026-09-06

Status: completed symbolic and claim-scope review; `RR-R1`–`RR-R8` promoted
with the qualifications below. No numerical search or strategy reconciliation.

## Source And Review Boundary

The user supplied “IA 16 — Relative-Response Theory at the Neutral-Descent
Corner” as a follow-up GPT theory return. Its exact text is preserved in
[2026-09-06-RR-return.txt](./snapshots/2026-09-06-RR-return.txt), SHA-256
`8889bdc3075ffd3adca8900c240659344b387618d6b81e2fa6082b924f91c48f`.
The date records repository receipt, not an independently known generation date.
The exact follow-up prompt and submission attachment set were not supplied;
the preceding handoff's recorded attachment hashes are not attributed to
this submission.

Review uses the current canonical symbol glossary, `IA-R1`/`IA-R2`,
`CRF-R6`–`CRF-R6a`, `SDP-R18e`–`SDP-R18g`, `SDP-R18j`, `OAC-R2`/`OAC-R18`/
`OAC-R21`, `GES-R2`, `EIS-R17`, and the prior open-return audit.
All mathematics promoted here is verified by algebra and exact source
hypotheses, without new finite-data premises.

## Claim Disposition

| Received material | Disposition | Destination |
|---|---|---|
| §1: `OAC-R21` “closes” bottom-layer neutral descent | Overstatement: its witness is neither cycle-facing nor full zero; exposure-only ambient sufficiency fails, while zero-cycle `BMC` and `MCC` remain open | Work ledger and this audit |
| 2.1: determinant, Smith form, scalar exact sequence | Correct; canonical odd transfer specialization, not a second obstruction | `RR-R1` |
| 3.1: legality inequalities, dyadic source, same-fiber equivalence, positive inverse | Correct after explicitly making the profiles integer and retaining $D>1$ | `RR-R2` |
| 3.2: denominator and prime dichotomy | Correct; vector denominator is the order of the source in the cyclic cokernel | `RR-R2` |
| 4.1: zero equivalence, odd-state recovery, parity, rung drop | Correct except the displayed strict positivity must exclude the zero profile | `RR-R3` |
| §4: response-only parametrization | Correct with power-of-two positivity, canonical legality, and nonzero-profile tests retained | `RR-R3` |
| 5.1: semidirect composition and atoms | Correct for legal intermediate zeros; source splitting alone is insufficient | `RR-R4` |
| 5.2: constant gauge and “another cycle” | Constant gauge statement correct; distinct canonical zero bridges represent distinct necklaces by coprime unique rooting, not merely by removal of constants | `RR-R4`, scope in this audit |
| 6.1: stochastic recurrence and multiplier | Already `GES-R2.5`–`GES-R2.6` on integral pairs; explicit weights and real-source extension verified | `RR-R5` |
| 6.2: strict averages and raw-state reversal | Correct for nonzero canonical difference, also for rational descendant states | `RR-R6` |
| 6.3: hysteresis and “variation diminution” | Recurrence and monotone-arc sign bound correct; zero-lag convention supplied; no general total-positivity theorem inferred | `RR-R6` |
| §6: all Archimedean approaches cannot close | Not proved at that breadth; the displayed universal properties alone do not distinguish neutrality | Narrow scope note in `RR-R6`; wider proposal retained in ledger |
| 7.1–7.2: polynomial lamination, determinant and chord sums | Correct, including blocks ending at the terminal boundary; no termwise neutrality follows | `RR-R7` |
| 8.1: cumulative valuation walk equals bridge difference and detects containment | Correct under canonical maximum-walk rooting | `RR-R8` |
| §8: canonical roots are minimum-state roots | Unsupported without a locking premise; `IA-R2.22` supplies an explicit sufficient threshold | Conditional import only in `RR-R8` |
| §9: response/descendant bijection is order preserving | Wrong for coordinatewise source-profile order; it is order reversing | Corrected in `RR-R8.3` |
| §9: lattice-intersection reformulation of `MCC` | Exact for existence of a proper zero child on the stated coprime domain; does not prove existence or the full all-gcd `OAC-R6` alternative | `RR-R8`; open exposure implication in ledger |
| §9: response-atom classification and preferred successor | Open proposal; no classification or existence proof supplied | Work ledger only |
| §10: full response reconstructs, first bit gives support | Correct on the integral branch with the parent known | `RR-R3.2` |
| §10: prime denominator rules out a lossy middle | Only proper denominator layers and proper homomorphic phase quotients are ruled out; nonlinear policies remain uncovered | `RR-R2` scope note; ledger |
| §11 and net advance | Useful proposed synthesis after the above repairs; not adopted program direction | Work ledger only |

## Symbol Reconciliation

All new descriptive operators are local to this result family. No global
symbol reservation is needed; existing canonical bases are reused only for
the same mathematical object.

| Received | Integrated notation | Reason |
|---|---|---|
| $\mathsf B_L$ | $\mathsf A_{\mathbf g(L)}^{\mathrm{odd}}$ | Exactly the already reserved odd-phase transfer |
| $p_t(L)$ | $j_t(L)=t+U_t-L_t$ | Physical one position, not a new prime or prefix coordinate |
| $e_t(L)$ | $g_t(L)+1$ | Avoid a second exponent symbol and the reserved sheet basis $e_t$ |
| $d_t=L_t-K_t$ | local integer profile $k_t=L_t-K_t$ | Preserve $d=\gcd(u,z)$ |
| $\mathcal D(L)$ | $\operatorname{Desc}(L)$ | Explicitly a finite integer set in a bounded difference-constraint polytope, not a cone closed under scaling |
| $\Psi(d)$ | $\operatorname{DySrc}(\mathbf k)$ | Avoid canonical coordinate/return-map $\Psi$ families |
| $s^{L,K}$ | $\operatorname{Resp}_L(\mathbf k)$ | Avoid sheet index $s$, normalized cell weights, and collision-state aliases |
| $\ell_L$, $c_t(L)$ | $\operatorname{Lin}_L$ and its explicit coefficients | Avoid gap-row edge $\ell_L(b)$ and orbit carry coefficients |
| $T_d$ | $\operatorname{diag}(2^{\mathbf k})$ | Canonical no-new-symbol policy for diagonal gauges |
| $x_t,y_t$ | $X_t^{\mathrm{odd}}(L),X_t^{\mathrm{odd}}(K)$ | Exact temporal restrictions of canonical physical fixed coordinates |
| $j(I)$, $r$ as rung drop | $\operatorname{lev}_{4D}(L)$ and its difference | Preserve physical index $j$ and Knight rank $r$ |
| $q_{t,j}$ | $\operatorname{ArcLen}_{t,\ell}(L)$ | Temporal arc length; $\ell$ is an offset, not physical phase $j$ |
| $a_t$ in the stochastic equation | $\operatorname{Mix}_t(L)$ | $a_t$ remains the mechanical increment |
| $h_t,q_t,\omega_{t,j}$ | $\operatorname{Avg}_{L,t},\operatorname{Lag}_{L,t},\operatorname{Prob}_{t,\ell}$ | Avoid superlevel, transfer-source, and mechanical-weight collisions |
| $\operatorname{BlkNum}_{L;a,b}$ | canonical $\operatorname{Num}_{B_{L;t_-,t_+}}$ | It is an existing binary-block numerator polynomial |
| $A_t(L)$ | $\operatorname{Chord}_t(L)$ | Avoid transfer matrices and anchored Apéry polynomial families |
| $D_{K\mid L}(t)$ | $\operatorname{ValWalk}_{K\mid L}(t)$ | $D$ remains the determinant |
| $\mathfrak R(L)$ | $\operatorname{IntDesc}(L)$ | Distinguish height profiles from positive response vectors |

## Algebra, Dependencies, And Overlap

1. **Exact lattice.** Determinant expansion gives
   $(-3)^u+(-1)^{u-1}2^n=(-1)^{u-1}D$. Weighted telescoping gives
   $\operatorname{Lin}_L(\mathsf A\mathbf f)=Df_0$. The root coefficient
   $3^{u-1}$ is a unit modulo $D$, so kernel and image both have index
   $D$. This proves cyclicity without assuming an unverified Smith-form
   extension. Multiplying a source by an integer clears its inverse exactly
   when it kills this single cokernel class.
2. **Gauge orientation.** With $K=L-\mathbf k$,
   $g_t(K)=g_t(L)+k_{t+1}-k_t$ proves
   $\mathsf A_L\operatorname{diag}(2^{\mathbf k})=
   \operatorname{diag}(2^{\mathbf k})\mathsf A_K$ in the displayed forward
   orientation. The gauge is not unimodular; integrality uses the exact
   sequence, not conjugacy alone. The root difference has positive sign and
   equals four times the parent's rung minus the child's.
   `SDP-R18j` proves that the mechanical numerator is a unit modulo $D$,
   so the zero bridge cannot be a zero on this $D>1$ domain. Thus no
   empty-ideal exception is hidden in the nonzero decoded-rung imports.
3. **Existing GES content.** On an integral pair, the received normalized
   response is exactly

   ```math
   1+\frac{\operatorname{Resp}_{L,t}(L-K)}{X_t^{\mathrm{odd}}(L)}
   =\frac{X_t^{\mathrm{clk}}(K)}{X_t^{\mathrm{clk}}(L)},\qquad
   \operatorname{Resp}_{L,t}(L-K)
   =2^{-\mathfrak p_t(L)}\Delta_t^{\mathrm{clk}}(K,L).
   ```

   Thus the stochastic recurrence and product are not newly independent
   invariants. The full-support kernel follows by normalizing the explicit
   odd Green formula. Its minimum and maximum bounds require a nonconstant
   profile; canonical nonzero profiles have $\min k_t=0<\max k_t$.
4. **Real scope.** The algebraic average works for every real source profile,
   without an integer word interpretation. Rationality is claimed only for
   integer profiles. Positivity, averaging, and sign constraints also hold
   for nonintegral responses, which proves their stated non-discrimination
   boundary, not an unrestricted analytic impossibility theorem.
5. **Block boundaries.** Expand each $X^{k_t}-1$ by its height layers.
   Every component avoids temporal zero and contains fewer than $u$ ones.
   The last component may end at $u-1$, with right endpoint $j_u=n$.
   Multiplying the exact odd recurrence by $2^{j_t}3^{u-1-t}$ gives the
   chord difference without missing a factor of $D$, two, or three. This
   is relative-height coarea; it is not the absolute bridge layers of
   `IA-R2.27` or the zero-prefix pulses of `GES-R1`.
6. **Canonical phase.** `CRF-R6a` identifies the unique maximum of the
   centered gap walk. It does not identify the least orbit state. The latter
   follows under `IA-R2.22`'s threshold, which the received return does not
   establish for every parent and child. Containment as a walk inequality
   remains valid without minimum-state locking.
7. **Order and atoms.** For fixed $L$, larger $\mathbf k$ means smaller
   $L-\mathbf k$. Atoms of the response category are covers between zeros;
   an order-Apéry atom is instead an inclusion-minimal nonzero zero ideal.
   These notions must not be identified. A proper descendant, if it exists,
   gives a response cover by finiteness; this supplies no new existence proof.

## Integration Boundary

The new workspace is justified by the joint relative-source, composition,
and lamination object, which crosses the OAC and GES scopes. The source,
audit, results, and append-only work ledger stay together. All eight named
results are added to the theory index with their domains. No old result is
rewritten or duplicated as a new independent invariant.

The manuscript, state packets/deltas, canonical directions, program
navigation, empirical results/index, and structural-heuristics register are
outside this ordinary integration pass. A local README supplies only the
new workspace's navigation. Proposed theory routes are recorded in the work
ledger, without promoting them into strategy or authorizing computation.

Document validation passed for the four new Markdown files: relative links,
math delimiters and fence balance, eight named/indexed theorem groups,
26 distinct equation tags, filename lengths, and trailing whitespace.
The snapshot was compared byte-for-byte with the attachment and its digest
recomputed. `git diff --check` passed. Concurrent changes elsewhere,
including a separate theory-index addition, were preserved.
