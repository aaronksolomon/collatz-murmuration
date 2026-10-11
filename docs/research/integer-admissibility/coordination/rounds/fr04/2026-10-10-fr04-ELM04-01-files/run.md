# ELM04/01 bounded root-connected prefix experiment

## Prerecord — 2026-10-10, before execution

- Authority: explicit ELM04 FR04 invocation and local/shared standing permission
  for bounded theory-supporting generators. No installation, paid call, external
  model, full test suite or open-ended search.
- Question: does a finite genuine integer prefix beginning at its own root
  realize several original-ARR local packet predicates with one common short
  positive-run length, literal incoming54 histories, and actual shared integer
  paths after the head? This tests the omitted head/path attachment of detached
  local controls. It does not test compulsory global mass or cycle closure.
- Source cutoff: claim commit `4727e36f4652d5548e0e2e8cb0fea65cb56cba18`.
  FR03 results `d8d37cefd34418db592c8c6b9101618cac0e3e46`;
  TRA head results `918fb722c083ff3e4a97d4611a336587408fc020`;
  OAC results `2505a435d34b795ee9d2544b58984310c9e73e14`;
  ASPEN02 ARR9 source `4bd4ee877f99db49a4b40eaad95113fc28dbfc41`.
- Mathematical root domain: the exact sixteen first-support indices
  $d\in\{2,\ldots,28:a_{d-1}=1\}$ on the fixed FR04 row. For each $d$ use the
  mechanical exponent prefix before $d-1$, then exponent-one letters until
  total exponent 68. Enumerate **all** odd roots in the resulting odd-terminal
  residue class modulo $2^{69}$ within
  $2^{71}+3\le x<2^{74}$, omitting multiples of three. This upper is below the
  independently certified mechanical ceiling. S129 first-support membership is
  checked; no unstated root-feedback/support band is asserted.
- Trajectory domain: exact deterministic odd Collatz iteration, at most 2048
  steps per root, stopping at the first negative canonical height. Preserve
  the last legal prefix and the first failed edge if any. Hard cap 1024 roots
  and 4096-bit integers. This domain has at most 16*28=448 roots before the
  three-free filter; no adaptive widening is authorized by this record.
- Packet predicate on that one prefix: source is an actual reset, $0\le h\le9$,
  renewal $1\le r\le47$, complete positive run $1\le\ell\le25$ with excess $Q$,
  actual ratio $\alpha=3^{r+\ell}/2^{r+2\ell+Q}>1/64$ and the adopted cone,
  at least two actual height changes in the literal incoming54 window,
  source after the first exponent-34 head and its 54-step margin, and a verified
  next-reset exponent-one marker. Record separately whether $P_s>30$ and
  whether $s\ge666$.
- One-root packet selection: keep all qualifying packets, group by their
  actual common $\ell$. For each first-support head choose the earliest numeric
  root attaining the largest same-length packet count; then smallest $\ell$.
  For the clock-interior subpredicate, apply the same selection independently
  and report its exact scope. No cross-root pooling or arbitrary weighted
  success score.
- Fine phases: compute $m_t=\lfloor tn/u\rfloor$ and $L_t=m_t-B_t$ exactly.
  For every retained prefix $L_t\ge0$ gives $A_t>1$ for $0<t<u$.
  Thus $0<P_t<t/3<683<\delta x$ by the adopted fixed-row lower bound.
  This proves all retained phase tubes and the floor, without floating-point
  evaluation of the enormous determinant.
- Exact weights: use $\widetilde w_s=2^{B_s}/3^s=\Lambda w_s$ and the
  certified $1<\Lambda<1+2^{-40}$ to report rational enclosures for one
  selected sum. Clock values are rational $P_s=2^{B_s}X_s/3^s-x$.
- Controls: recompute the designed prefix and residue; verify all successor
  edges, canonical heights, first support, incoming54 changes, complete packet
  boundaries, real gaps and absence of repeat states. Record numerical
  root-strip/S129 status separately from untested global root predicates.
- Terminal branches: nonempty shared-path witnesses refute only the declared
  bounded local emptiness test and export compulsory mass/global completion as
  separate gates. Empty panel is a finite failure of this generator, not
  impossibility. Any arithmetic, phase or head failure is preserved and
  invalidates only the corresponding purported witness. No sampled frequency
  is a cycle probability.
- Runtime: Python standard library only; inspect interpreter version at launch.
  Use the platform managed execution session, streaming per-head progress.
  Append/flush `scan.jsonl` after every root; preserve exact selected exponent
  words, roots, packets and failed boundary in `witnesses.json`.
  Intended command: `python -u root_paths.py`; independent checker will read
  only the saved certificate and recompute its mathematics.
- Resource ceilings: 2048 odd steps per enumerated root, 1024 roots, 4096-bit
  states, 120 seconds total probe runtime, no workers or parallel numerical
  jobs. These are this probe's chosen limits, not an invocation return gate.

## Execution record

Pending; no research execution has occurred at prerecord creation.

### Pre-execution independent check and correction

Support ERV4 inspected the prerecord and generator without execution. The clock
bound above must read $0<P_t\le t/3$, with strict inequality for $t\ge2$;
$P_1=1/3$. This leaves the $683<\delta x$ conclusion unchanged. EQA4 independently
identified the same endpoint. The implementation's strict check is only at
packet phases greater than 54 and remains valid. Preserve a separate best
certificate satisfying both $P_s>30$ and $s\ge666$, using the same roots,
trajectories and already recorded predicates; this does not widen the run.

### First panel — completed outcome

Python 3.12.14 completed the prescribed panel: 297 three-free roots, 38,677
legal edges, maximum legal prefix 226. All sixteen first-support classes have
saved same-root, same-length short-packet witnesses (6–17 packets). No root in
this finite panel supplied a qualifying packet with clock above 30, and no
eligible phase reached 666. These are generator-reported coverage/ranking
claims; the saved-certificate checker below separately verifies only the
retained numerical witnesses. The probe took approximately 0.14 seconds and
hit no resource ceiling. `scan.jsonl` records every tested root, while
`witnesses.json` preserves each selected complete legal exponent word and its
first failed edge. `witnesses.partial.json` is the preceding local checkpoint
and need not be published redundantly.

The forced first negative canonical height **rules out genuine canonical
completion from that particular numeric root**. It is not merely an untested
cyclic seam. The retained positive prefix still certifies its declared local
integer/head/path predicates. Thus this panel neither supplies a genuine cycle
nor refutes a test that includes full canonical completion. The stronger
clock-interior target remains a failed construction on this panel.

### Independent saved-certificate verification — prerecord

Internal support EQA4 wrote `check_root_paths.py` independently, without
importing the generator or running it. Run sequentially, with no concurrent
numerical research job, using:

```sh
python -u check_root_paths.py witnesses.json > check-root-paths.jsonl
```

Domain: only the at most 48 non-null retained records in the three saved
per-head maps; each has at most 2048 edges and 4096-bit states. No new root is
enumerated. Limit: 60 seconds. Independently replay exact valuations, affine
numerators, canonical heights, first support/head cylinder, literal incoming54,
actual complete reset words and images, the head and interpacket attained
integer gaps, clocks, weights, and each forced first illegal edge. Check all
qualifying same-length packets within each saved word. Do not infer global
bestness, absent witnesses, tested-root count, exhaustive root coverage,
template membership, original ARR selection, or a full-period trajectory from
this certificate-only check. Preserve any failing assertion and its scope.

### Independent verification — completed outcome

The command exited successfully after approximately 0.34 seconds. It verified
16 retained records on 16 distinct trajectories, replaying 2,588 legal edges
plus their first failed edges. All checked integer/head/packet/gap/clock/weight
identities passed, as did each forced negative-height/first-descent boundary.
The 32 null entries in the two stronger maps are explicitly not independently
audited for nonexistence. The checker makes no global selection or exhaustive
scan claim. Preserved output: `check-root-paths.jsonl`.

Checked certificate SHA-256:
`5f8e97c30d4d6a72f0d7e5b9f3cc9d29399c9f43ac6ac57923ab83791ab02696`.
The generator, independent checker, all-root scan, selected certificates and
checker output are compact enough to publish together. No files from this
completed panel are treated as a theorem excluding untested roots or as
evidence for simultaneous original selected mass. The root-connected route
is retained as an orthogonal finite control; the next substantial effort
switches to the analytic shared-path exponent-budget restriction in ELM04/02.

