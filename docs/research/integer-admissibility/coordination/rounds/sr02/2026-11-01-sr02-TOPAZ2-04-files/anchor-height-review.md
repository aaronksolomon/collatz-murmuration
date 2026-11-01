# Independent review — actual anchor heights and the parsing boundary

Reviewer: internal task `connected_adversary`, 2026-11-01.  
Author of the reviewed continuation: TOPAZ2 root. The reviewer did not author AH1–AH5. The reviewer separately authored `connected-compensation-analysis.md`; **this receipt does not review or approve that artifact**.

## Exact sources and verdict

Reviewed [anchor-height-continuation.md](anchor-height-continuation.md) at SHA-256:

    2564011462fda15cbc0ddc84eed8b66b323d0f31fea25d36f681c399c95e8ad2

The prerequisite [fragment-correction-theory.md](fragment-correction-theory.md) was read at its reviewed SHA-256:

    f16e1205ba99d0dcf12de709b5503b752a21f2b207086c886987dc632fa6db40

The assembled [TOPAZ2/04 work](../2026-11-01-sr02-TOPAZ2-04-work.md), through Entry 3 only, was read at SHA-256:

    6b8e2fb4a48ae5c960147ea6c7a9d13bc7e46a288a11e6b397c19ac93a2439b6

**ACCEPT AH1–AH5 and the physical-anchor count, at the stated hypotheses and with the explicit one-bit parsing limitation.** No mathematical correction remains in the pinned revised text. The two-level bound is a necessary occupancy interface, not a proved contradiction or a second correction budget.

**ACCEPT the mathematical scope of assembled Entries 1–3.** Their displayed calibration agrees with the separately authored independent arithmetic receipt. This reviewer performed no numerical replay, code execution, trajectory check, or remote publication verification. Earlier proof/numerical reviews retain their own scope; this is not a replacement for them or a blanket adoption of other authors' results.

## 1. The actual anchor is the correct variable

For an A fragment the entrance is the endpoint used by FC5A. For a B fragment the terminal state is the endpoint used by FC5B. Every selected anchor is an actual state of the same cycle and is at least `m>=605`. Since `H_B(a)<H_A(a)` for `a>19/4`, both types satisfy

```math
0<C_i<\gamma_{a_i},\qquad
\gamma_x=\log(1+38/(11x)).
```

The strict lower bound applies because `s` counts only short fragments containing an odd source. The remaining long pieces have the already reviewed strict ceiling `gamma_32`. Summing gives AH1. The ignored short all-even pieces contribute exactly zero; they cannot weaken the sum's validity or strictness.

For a real threshold `H>m`, the quantity `gamma_m-gamma_H` is strictly positive. If `K` counts anchor records below H, monotonicity gives

```math
E<\ell\gamma_{32}+K\gamma_m+(s-K)\gamma_H.
```

Rearranging proves AH2 without reversing its sign. A negative numerator need not force a record. A zero numerator does force `K>0` because the inequality is strict. This equality case is correctly retained. If `H<=m`, this division argument is unavailable; for `H<m` the proposed low region is physically empty. The draft applies the bound only with its valid guard.

## 2. Anchor overlap and least period

A boundary has exactly one incoming and one outgoing fragment. It can be selected by the incoming fragment only when that fragment is B, and by the outgoing fragment only when that fragment is A. Restricting selection to short positive-correction pieces cannot increase these possibilities. Thus one boundary contributes at most two selected anchor records, with double selection possible at a B-to-A join.

Least period 10456 makes distinct boundary times modulo 10456 distinct physical source states. The circular root is identified once. Consequently `K` records below H require at least `ceil(K/2)` distinct physical boundary states below H. These states are not necessarily odd. Native E64 eligibility is not automatic, and the text correctly says so.

Without least period, temporal boundary distinctness would not guarantee numerical distinctness. The draft explicitly limits the physical-state conclusion accordingly; AH1–AH2 themselves do not need that distinctness step.

## 3. The seam identity keeps the same numerical state

For fragment i, FC4 contributes its entrance potential at `x_i` and subtracts its outgoing potential at `x_{i+1}`. Circular reindexing gives exactly

```math
E=\sum_i\log\frac{x_i+s_i^{\rm in}}{x_i+s_{i-1}^{\rm out}}.
```

All logarithms are defined because actual states exceed 2 and the only negative shifts are -1 and -2. The numerator and denominator at one seam use the same state. Negative contributions cannot be deleted while retaining equality. AH3 is inherited product accounting; it supplies no additional demand to charge alongside AH1.

## 4. What AH4–AH5 prove, and what they do not

The strict logarithm inequality

```math
\log(1+t)>t/(1+t)\quad(t>0)
```

proves the lower bound on `gamma_H`. The displayed positive-integer comparisons in AH4 and AH5 are valid, and the inherited `eta<1/604` gives `E=log(1+eta)<1/604`. Hence the one-bit specialization has `s=6597`, `ell=0`, and a negative AH2 numerator at `H=68052` whenever `m<68052`. Its unconditional scalar capacity is also larger than E throughout `605<=m<=960407`.

The adopted proper-hit floor `m>=68059` was checked directly in SRNP-R4 at blob `94c51247dee8be2cc1463d585cac57c8612497fb`. On that branch, 68052 is below the actual minimum. High-minimum full first hits have the same elementary obstacle.

The logical boundary matters: existence of a permissive one-bit parsing does **not** establish joint feasibility of the constraints for all parsings, and does not prevent another parsing known to exist on every target from yielding a contradiction. During review, one sentence was narrowed to state that the **one-bit specialization** supplies no E64 occupancy conclusion. The pinned revision also explicitly preserves the possibility of a different guaranteed parsing. This resolves the possible overreading; the theorem is not asserted to be globally powerless merely because one representation is permissive.

Even a successful count of physical boundary states below 68052 would not by itself activate A8/E64. The additional same-minimum guard `x<kappa*m-40/3` and native residue/history hypotheses must be established for those selected states. The draft retains this obligation.

## 5. Assembled Entries 1–3: scope and evidence boundary

The assembled work correctly states that every target has A/B representations, while no useful upper bound on the number of available short pieces has been proved. “Every representation” is a universal necessary condition; it is not an assertion that targets have a representation with few pieces.

T4-C1 correctly uses the same endpoint in native admission and correction capacity. Its derivation from the phase formulas matches the separately reviewed source. T4-C2 correctly counts only short pieces containing odd sources, allows omitted all-even pieces, and uses `32*ell+s<=10456` as a relaxation. The total correction remains a single resource.

The calibration table and strict demand interval in Entry 3 agree with [short-carrier-independent-receipt.md](short-carrier-independent-receipt.md), which was read. The provenance is described accurately as an independent implementation after inspecting primary code, with primary output withheld until after execution; no blind-independence claim is made. This reviewer did not reproduce the arithmetic.

The minimum thresholds are correctly used as **lower** bounds. In particular, the adopted proper-hit floor licenses the 33-short-piece consequence, while the 930707, 933143 and 960407 rows are not applied to all cycles merely because those numbers appear as upper caps elsewhere. The 2111 consequence retains A7's candidate status. The first unexcluded scalar count is not called an attained native word or a simultaneous length/height allocation.

The old all-sector 31-circular-fragment/seven-exchange result is preserved at its own scope. No new full-row exclusion, low-state visit theorem, native connected counterexample, all-time precision claim, or canonical promotion is asserted in the reviewed entries.

## Final disposition

**Accept the revised anchor-height continuation and the reviewed assembly scope.** The binding inequality is explicit, the same-state and overlap guards are paid, and the present nonfiring specialization is stated without an invalid all-parsing inference. The remaining mathematical requirement is target-valid control of a useful parsing or of compatible signed seams at the relevant heights.

This review used source reads and document hashes only. It is independent of AH1–AH5, but gives no self-review certification to the reviewer's separately authored constructive control.
