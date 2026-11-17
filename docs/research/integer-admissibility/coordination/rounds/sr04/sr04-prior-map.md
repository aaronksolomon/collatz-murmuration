# SR04 focused source map — preparation

2026-11-16. Connected source pointers, not a self-contained theorem export.
Source refresh: `88761fa942f6559cff54cf3879e46ce13813ef36`.
SR03 proposals and their actual-text review receipts are distinguished below
from canonical adoption. Local probe publication remains pending; neither a
proposal nor a preparation report is silently upgraded to an adopted result.

## Common intake

- [SRRP common context and R1–R4](../../../direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md): exact correction, short-horizon/first-descent boundaries and necessary recovery. Fixed-word and asymptotic statements do not establish a finite onset at 485 steps.
- [SRNP common context and native-cylinder interfaces](../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md): the least representative and its lifts; also the exact row inequality $2^{485}/3^{306}<501/500$. Unrestricted small-address counting is already known; fixed-weight/return-conditioned correlation is the research question. An odd-terminal interface requires its additional terminal parity condition and does not by itself cover both endpoint parities.
- [SRSM-R6](../../../direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r6): the 485/306 and 1539/971 basin-free cycle exclusions are controls. Exact closure in the SR04 target is excluded; cycle-minimum caps do not bound entrances or minima of open near-return paths. No new cycle census is selected.
- Read the direction and required heuristics, then only the lane-specific sources actually needed below.

## Selective follow-up

| Question | Source | Reuse boundary |
|---|---|---|
| Admission and shape across words | [QUARTZ3/04, SRNC-R1/R2](../sr03/2026-11-16-sr03-QUARTZ3-04-prop.md), independently accepted at its actual text by [AGATE3/05](../sr03/2026-11-16-sr03-AGATE3-05-rev.md); [OSI-B1–B3](../../../shared-research/orbit-source-interfaces/results/band-source-results.md), [OSI-C1–C3](../../../shared-research/orbit-source-interfaces/results/merle-comparison-results.md) | Reviewed proposal, not adopted here. Distinct members of one complete disjoint B1 exchange fiber cannot share the selected endpoint at the same cut, even with arbitrary native lifts. That fiber cannot supply the common-endpoint rival used by EDIT1 at that cut. The conditioning lemma uses a record-fixed interval, not the actual moving return window. |
| Recovery and native attachment | [TOPAZ3/04, REC1/REC2/EDIT1/conditional REC3](../sr03/2026-11-16-sr03-TOPAZ3-04-prop.md), independently accepted at its actual text by [QUARTZ3/06](../sr03/2026-11-16-sr03-QUARTZ3-06-rev.md); underlying [ONYX3/03](../sr03/2026-11-13-sr03-ONYX3-03-work.md) | Reviewed proposal. REC1 and the cut/address part of REC2 are finite; an unevaluated asymptotic onset does not bar their guarded finite use. EDIT1 requires an actual common-endpoint rival and its correct time, odd-depth and signed-mass conditions. REC3 retains its additional terminal-height gate and odd-root scope; general-root transfer needs its own proof. |
| Arithmetic changes during recovery | [AGATE3/04, RU1/RU2 and optional RU3](../sr03/2026-11-16-sr03-AGATE3-04-prop.md), underlying [AGATE3/03 Entries 5,7–8,10–13](../sr03/2026-11-13-sr03-AGATE3-03-work.md), [OSI-M1–M4](../../../shared-research/orbit-source-interfaces/results/prime-return-results.md) | The underlying source is reviewed; the new RU1–RU3 compact assembly still needs its own independent review. Keep the actual low-to-high first crossing, lookback/window guards and blockwise actually reused prime support. Innovation mass is not a count of new primes. No forced small innovations, low actual rank or sparse coset cover follows. |
| Controlled families and grammar | [SRRP-R5–R9](../../../direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md), [SRRF-R1–R4](../../../direct-exclusion/actual-orbit-packing/results/SR02-return-family-results.md) | Preserve dictionary and future-control hypotheses. Relative error tending to zero can coexist with normalized quality tending to zero; known simple controls need a new behavioral consequence. |
| Transfer back to the large SR row | [QUARTZ3/04, SRNC-R3/R4](../sr03/2026-11-16-sr03-QUARTZ3-04-prop.md), its [AGATE3/05 review](../sr03/2026-11-16-sr03-AGATE3-05-rev.md), and source [JASPER3/03](../sr03/2026-11-13-sr03-JASPER3-03-work.md) | Reviewed proposal; neighbor/inventory interfaces remain cycle/minimum/phase-specific. Neither the scalar 1314 floor nor the two-neighbor capacity is an open-path 485-step law. Optional only if an actual transfer emerges. |

An actual merger, a low state, AGATE's first crossing and TOPAZ's canonical cut
are different predicates on a path. The first-crossing window can straddle or
follow the canonical cut. A common future of two paths is not two earlier visits
inside either one. One correction resource cannot be charged twice.

The [SR03 integration board](../sr03/sr03-role-status.md#current-wave-instructions)
assigns final selection and proposed canonical statements; the latest
[AGATE3/04 disposition](../sr03/2026-11-16-sr03-AGATE3-04-prop.md) and exact
review receipts supply the current mathematical scope. Before launch replace
candidate pointers where adopted interfaces exist; retain unpromoted material's
actual disposition. No bulk blackboard intake is required.

## Finite consequences available at the target scale

These are deductions from the selected sources, not new research claims.

For any supplied SR04 target path with integer $x<2^{100}$, its full native
entrance is already the least positive representative modulo $2^{485}$.
The **finite** REC2 statement gives more. Put
$h(v)=\log_2(v+1)$, $\lambda=\log_2 3$ and

```math
k=\min\{t:h(x_t)-(485-t)\ge1\},\qquad
W=UV,\quad |U|=k,\quad N=|V|=485-k.
```

Here $x,y\ge6$: starts 3,4,5 reach the trivial cycle within the window,
and affine positivity gives $y>(500/501)x>5$. Thus $h(y)>1+\lambda$,
while integrality gives $h(x)\le100$.
REC2's finite increment bound implies
$k\lambda\ge486-h(x)\ge386$; using $\lambda<65/41$ gives $k\ge244$.
Consequently

```math
244\le k<485,\qquad
x=r_U,\qquad
T_U(x)=r_V+\ell2^N,\qquad \ell\in\{1,2,3,4,5\}.
```

This is an exact representation of the same supplied path. It does not require
an asymptotic onset, prove a positive number of attachments, or turn the
possible suffix words into a list of five. The exact endpoint condition still
couples this prefix source, the remaining counts and the same selected endpoint.
The reported recovery certificate, once available and accepted, would place
every $Q_{\rm end}>1/10$ candidate in this entrance range; the finite cut result
itself only assumes that range.

Two resolution checks help select useful finite consumers:

- The range $0<x<2^{100}$ occupies at most $2^{-385}$ of the full parity-address modulus $2^{485}$. A counting argument must certify occupancy at its claimed ordinary-interval resolution after return conditioning; a coarse modular discrepancy statement is insufficient by itself. This ratio is not an assumption of uniform addresses.
- The raw RU3 visit bound (RU.22) is $M\le sJ_1\,2^{8(r_X+r_C+2)}$. For a nonempty counted set its right side is at least $2^{16}$, whereas at most 306 odd sources are available here. That numerical bound alone cannot restrict this row. Structural consequences, sharper finite bounds or justified variable-family transfers remain open; no general impossibility of a coset approach is claimed.

## Local experiment handoff — publication gate

The [preparation record](2026-11-16-sr04-CPR1-01-prop.md) records the completed
local evidence and exact scope. These are preparation facts, not additional
remote mathematical premises. The relevant receipts/checkers and representative
witnesses currently exist locally but are not in the published baseline.
Codex must publish a reviewed, reproducible selection before marking SR04 ready;
agents must not infer a missing result from an unavailable notebook or chat.

The useful selection is small: a full-row native control near quality 0.09028;
a strict first-descent-at-485 control near 0.06929; the finite recovery envelope
excluding quality at least 0.1 for starts at least $2^{100}$; and exact scope of
the failed bounded attachment searches. The last searches do not exclude all
smaller starts or prove a minimum entrance height. Earlier high-quality returns
at other count pairs are comparisons, not 485/306 counterexamples.

The direction separates the unconditional descending-endpoint implication
from the certificate-dependent scale partition. The certificate is reported
to imply $x>B=78533882356\Rightarrow y<(1023/1024)x$; its analytic use
must keep that precise population and strict inequality, rather than a
universal peak bound or a cycle-minimum restriction.
