# Corrected Unit-Seam Compute Return

Date: 2026-08-07

Status: authoritative corrected APS unit-seam data disposition; current
through the completed existing-census classification and focused validation
round of 2026-08-07

Supersedes:
[`unit-seam-compute-return-2026-08-07.md`](./unit-seam-compute-return-2026-08-07.md),
which is retained only as faulty provenance.

Handoff use: this file is the authoritative present data disposition for the
APS unit-seam question. Do not supply the superseded prompt as current fact.
The broader optional research context is
[`ia-state-packet-10.md`](../../state-packets/ia-state-packet-10.md), which is
current only through 2026-08-04. All post-packet APS definitions, proved
imports, finite outcomes, retractions, and open boundaries needed to assess
the unit-seam question are stated here. No repository access or prior
conversation is assumed.

## 1. Domain and corrected notation

Fix a coprime positive row

```math
n=u+z,\qquad 0<z<u,\qquad D=2^n-3^u>1,
```

in the cycle-facing strip

```math
\frac12<\frac zu<\frac23.
```

Let $a=(a_t)_{t\in\mathbb Z/u\mathbb Z}$ be the lower-mechanical word and
define

```math
(\mathsf A_a^{\mathrm{br}}x)_t
=2^{a_t+1}x_{t+1}-3x_t.
```

Let $L$ be a nonzero legal parent bridge of height $H=\max_t L_t$. Its top
mask and clipped child are

```math
e_t=\mathbf 1_{\{L_t=H\}},
\qquad
K_t=\min\{L_t,H-1\}=L_t-e_t.
```

Thus the child height is

```math
h:=\max_tK_t=H-1.
```

The child snap source, nearest shadow, and snap residual are

```math
v(K)_t=2^{h-K_t},
\qquad
m^{\mathrm{snap}}(K)
=\operatorname{nint}\!\left(\mathsf A^{-1}v(K)\right),
```

```math
q^{\mathrm{snap}}(K)_t
=2^{a_t+1}m^{\mathrm{snap}}(K)_{t+1}
-3m^{\mathrm{snap}}(K)_t-v(K)_t.
```

The exponent is $h-K_t=(H-1)-K_t$. The superseded prompt incorrectly used
$H-K_t$.

For a legal binary mask $e\in\{0,1\}^u$, let
$q^{\mathrm{par}}(e)$ be its exact parity-quantizer residual. The joint
seam-realizability problem does **not** permit an arbitrary legal child and an
independent legal mask. They must form one legal inverse-top lift:

```math
L=K+e\text{ is legal},
\qquad
e_t=1\iff L_t=\max_sL_s,
\qquad
K_t=\min\{L_t,\max_sL_s-1\}.
\tag{C1}
```

Equivalently, the mask is supported on child-top phases, raising those phases
must give a legal parent of height $h+1$, and clipping that parent must return
the same $K$ and $e$.

Define the primitive seam

```math
\delta^\star=(0,1,-2,1,0,1,0,\ldots,0)
\in\mathbb Z^u.
```

It has support size $4$ and longest cyclic zero run $u-5$. In this return the
rotation convention is the right cyclic rotation

```math
(\operatorname{Rot}^j x)_t=x_{t-j\bmod u}.
\tag{C2}
```

The exact question is whether a coupled pair satisfying (C1) realizes

```math
q^{\mathrm{snap}}(K)-q^{\mathrm{par}}(e)
=\pm\operatorname{Rot}^j\delta^\star
```

for some $j\in\mathbb Z/u\mathbb Z$.

## 2. Exact proved imports and scope boundaries

The following established APS statements may be used with their stated
scope. Full formula-first statements and proofs are in
[`adversarial-pseudocycle-results.md`](../adversarial-pseudocycle-results.md).

1. `APS-R18`: on the cycle-facing strip, the exact top-parity quantizer gives
   the canonical bounded parity residual $q^{\mathrm{par}}(e)$ for a legal
   binary top mask.
2. `APS-R20`: for a legal inverse-top pair $(K,e)$, the mismatch
   $\Delta q=q^{\mathrm{snap}}(K)-q^{\mathrm{par}}(e)$ represents the sole
   parent cokernel obstruction. This statement requires the coupled pair; it
   does not apply to independently chosen $K$ and $e$.
3. `APS-R21`: in the stricter band

   ```math
   n=\lceil u\log_2 3\rceil,
   \quad
   \frac12<\frac zu<\frac35,
   \quad
   \log_2\frac{64}{63}<n-u\log_2 3<\log_2\frac{28}{27},
   ```

   there are arbitrarily large **abstract transfer-level** copies of
   $\delta^\star$. This does not prove any legal bridge, parity decoder, or
   coupled inverse-top realization. The first coprime member of this strict
   abstract band is $(n,u,z)=(46,29,17)$, with
   $D=1{,}738{,}366{,}812{,}781$. It is not the first coprime row in the
   broader cycle-facing strip.
4. `APS-R22`: the exact legal $(u,z)=(17,10)$ lift `59469` has unit-seam
   mismatch of full cokernel order $D$. Its seam and complementary corridor
   separately admit the stated local exact trajectories, but they retain one
   global gluing obstruction. This finite witness does not imply an unbounded
   legal family.

The central legal-realizability question remains open. In particular, none of
the imports above proves or excludes a coupled unit-seam realization on
$(u,z)=(29,17)$.

## 3. Completed exact finite outcomes

### 3.1 Quantizer-mismatch census through $u=14$

Every legal inverse-top lift was exhausted on the five cycle-facing coprime
rows

```math
(u,z)\in\{(5,3),(8,5),(11,7),(13,8),(14,9)\}.
```

- Legal bridges: `47,095`.
- Legal positive-height inverse-top lifts: `47,089`.
- Exact quantizer collisions: `0`.
- Minimum mismatch support: `3`, first attained at $(u,z)=(14,9)$.
- Minimum mismatch infinity norm: `1`.

Per-row minima:

| $(n,u,z)$ | lifts | minimum support | longest zero run at the recorded minimum | realizing $J$ |
|---|---:|---:|---:|---|
| $(8,5,3)$ | $6$ | $4$ | $1$ | $\{2,3\}$ |
| $(13,8,5)$ | $98$ | $3$ | $3$ | $\{5,6,7\}$ |
| $(18,11,7)$ | $1{,}767$ | $4$ | $6$ | $\{2,4,8,9,10\}$ |
| $(21,13,8)$ | $9{,}689$ | $4$ | $8$ | $\{5,7,8\}$ |
| $(23,14,9)$ | $35{,}529$ | $3$ | $6$ | $\{10\}$ |

Method, commands, row files, raw lift CSVs, and SHA-256 checksums:
[`aps_quantizer_collision_probe_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_quantizer_collision_probe_summary.md).

### 3.2 Exact $u=17$ extension

Both cycle-facing coprime rows $(u,z)=(17,10)$ and $(17,11)$ were exhausted.

- Legal inverse-top lifts: `1,079,388`.
- Exact quantizer collisions: `0`.
- Minimum mismatch support: `4` on both rows.
- Minimum mismatch infinity norm: `1`.

| $(n,u,z)$ | $D$ | lifts | minimum support | recorded zero run |
|---|---:|---:|---:|---:|
| $(27,17,10)$ | $5{,}077{,}565$ | $312{,}454$ | $4$ | $12$ |
| $(28,17,11)$ | $139{,}295{,}293$ | $766{,}934$ | $4$ | $7$ |

At $(u,z)=(17,10)$, lift `59469` has $J=\{11,12\}$ and

```math
\Delta q
=(0,0,0,0,0,0,0,0,0,0,0,1,-2,1,0,1,0)
=\operatorname{Rot}^{10}\delta^\star
```

under convention (C2). Its support size is $4$, its longest cyclic zero run
is $12=u-5$, and $\lVert\Delta q\rVert_\infty=2$. The row-wide minimum
mismatch infinity norm is $1$, but that minimum is attained by other lifts;
it is not the norm of this unit-seam witness.

Method, commands, raw artifacts, and checksums are recorded in the same
[probe-series summary](../../../../../working_data/adversarial_pseudocycle/aps_quantizer_collision_probe_summary.md).

### 3.3 Exact top-mask parity atlas through $u=20$

Every nonzero legal binary top mask was exhausted on ten cycle-facing coprime
rows with $3\le u\le20$.

- Legal masks: `97,448`.
- Full neutral masks $q^{\mathrm{par}}(e)=0$: `0`.
- Proper positive-state component unions tested: `6,969`.
- Proper neutral component unions: `0`.
- Top-atomic masks: `97,448`.
- Positive-everywhere parity states: `96,637`.

Method, commands, raw artifacts, and checksums:
[`aps_quantizer_collision_probe_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_quantizer_collision_probe_summary.md).

### 3.4 Exact primitive-seam classification of the completed lift censuses

A streaming exact post-processing pass classified the recorded mismatch of
every one of the `1,126,477` legal inverse-top lifts already exhausted through
$u=17$. It compared each mismatch with all signed rotations under convention
(C2); no bridge or mask relaxation was introduced.

| $(u,z)$ | lifts classified | seam hits | exact outcome |
|---|---:|---:|---|
| $(5,3)$ | $6$ | $0$ | ineligible: the five-phase primitive seam requires $u\ge6$ |
| $(8,5)$ | $98$ | $0$ | `UNSAT` |
| $(11,7)$ | $1{,}767$ | $0$ | `UNSAT` |
| $(13,8)$ | $9{,}689$ | $0$ | `UNSAT` |
| $(14,9)$ | $35{,}529$ | $0$ | `UNSAT` |
| $(17,10)$ | $312{,}454$ | $1$ | `SAT` |
| $(17,11)$ | $766{,}934$ | $0$ | `UNSAT` |

The unique hit in the complete input domain is $(u,z)=(17,10)$, lift
`59469`, rotation `10`, sign $+1$, with top set $J=\{11,12\}$, infinity norm
$2$, and cyclic zero run $12$. Thus the previously highlighted witness is not
merely the first occurrence: it is the only primitive seam in the completed
through-$u=17$ census domain.

Command, streamed rows and hits, checkpoint, log, and SHA-256 checksums:
[`aps_unit_seam_probe_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_unit_seam_probe_summary.md).

### 3.5 Corrected two-phase join validation at $(u,z)=(9,7)$

After repairing the join to enforce (C1), the corrected implementation
exhausted:

- all `95` legal parity masks;
- all `714` positive-height legal bridge enumerations; and
- all `18` signed rotations of $\delta^\star$.

The outcome was exact `UNSAT` on this single row. A former apparent hit at
child enumeration index `352` was rejected because its independently matched
parity mask did not form an inverse-top pair with that child.

This is a corrected-code validation outcome on one finite row. It makes no
claim about $(29,17)$ or an unbounded family. This row lies outside the
cycle-facing strip because $z/u=7/9>2/3$; it is retained only as an
implementation regression domain.

Command, raw artifacts, checksums, and boundary:
[`aps_unit_seam_probe_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_unit_seam_probe_summary.md).

### 3.6 Focused implementation and certificate validation

The focused validation command

```text
./.venv/bin/pytest tests/test_analyze_aps_unit_seam_census.py tests/test_probe_aps_unit_seam_two_phase_join.py tests/test_aps_r22_certificate.py -q
```

passed all `16` tests. These checks include:

- optimized snap residual equals the canonical exact implementation on every
  distinct child in the small $(8,5)$ census;
- the full corrected join and the direct coupled-lift census agree on zero
  seam hits for all `98` $(8,5)$ lifts;
- the Phase-A map accounts for every enumerated parity mask;
- the known $(17,10)$ lift reconstructs one legal coupled parent with rotation
  `10`; and
- the `APS-R22` seam charge, maximal cokernel order, open correction equation,
  corrected states, and strict positivity all hold exactly.

## 4. Partial and inconclusive $(u,z)=(29,17)$ work

### 4.1 SMT pilot

Only the canonical template $(j,\operatorname{sign})=(0,+1)$ was attempted.
The centered-cell gate was `SAT`. The parity-decoder SMT gate returned
`unknown` after its configured 60-second timeout. This is neither a positive
nor a negative seam-realizability outcome.

### 4.2 Enumeration attempt

For the same single template, exact parity enumeration found a centered
parity candidate after scanning `989` masks. The next dyadic-decoder gate did
not return a solver status. The process disappeared without a terminal event;
the last durable heartbeat was

```math
25676.953449958004\ \mathrm{s}.
```

The termination cause is unknown. Completed template count is `0`; no dyadic,
shared-decoder, inverse-top, or full-template conclusion is available.

Durable checkpoint, log, outcomes, and audit:
[`aps_prescribed_unit_seam_20260807_u29_enumerate_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_prescribed_unit_seam_20260807_u29_enumerate_summary.md).

## 5. Retracted statements from the superseded return

The following statements in the superseded prompt must not be imported:

1. The dyadic-decoder did not return `unknown` after approximately 720
   seconds. It returned no solver status; the run is partial and inconclusive.
2. A two-phase join was not shown to cover $(29,17)$ in approximately 38
   minutes. That was a runtime projection, not a completed outcome.
3. The original join criterion was insufficient for a positive witness
   because it matched independently legal masks without verifying (C1). Any
   SAT row emitted by that version is invalid until reconstructed and checked
   as one coupled inverse-top pair.
4. The reported $(29,17)$ bridge-count timing is not a complete seam search
   and is not evidence for SAT or UNSAT.
5. Therefore the blanket sentence “all results above are exact and
   exhaustive” is withdrawn. Exactness and exhaustiveness apply only to the
   completed finite domains explicitly identified in Section 3.

## 6. Open claims and interpretation boundary

The following remain open:

- whether any of the `58` signed rotations is legally realizable on
  $(u,z)=(29,17)$;
- whether coupled legal unit-seam pairs occur for arbitrarily large coprime
  rows in the strict APS-R21 band; and
- whether the exact collision exclusion `APS-C4` holds on every cycle-facing
  coprime row.

Known scope failures that must not be reused are:

- abstract centered transfer realizability does not imply legal bridge
  realizability;
- a parity candidate does not imply a dyadic or coupled candidate;
- independently legal $K$ and $e$ do not imply the inverse-top condition
  (C1); and
- an SMT timeout, missing terminal event, or projected runtime supplies no
  mathematical outcome.

No computation reported here selects a proof architecture or changes the
accepted research direction. It supplies exact finite constraints and a
precise unresolved legal-realizability question only.

## 7. Present disposition of the latest theory return

The latest received theory material is
`unit-seam-maximal-torsion-theory-return-2026-08-07.txt`. Its present
disposition is:

1. `APS-R22` remains **proved** for the exact $(17,10)$ lift-`59469` finite
   certificate. The new regression tests independently verify its unit seam
   charge, full cokernel order, open correction equation, corrected positive
   states, and strict positivity. The corrected mismatch norm $2$ does not
   alter those proofs.
2. The completed census classification strengthens only the finite compute
   support: lift `59469` is the unique signed primitive seam among all
   `1,126,477` recorded lifts through $u=17$. This is supporting evidence, not
   a new promoted empirical or theoretical result.
3. The Farey-ladder arithmetic remains valid. Seam-preserving inflation,
   primitive-seam pumping, the unbounded legal family, and the bounded-local
   no-go application remain conjectural or conditional as originally scoped.
4. The theory return's statement that at $(29,17)$ “only the dyadic decoder
   remains unresolved” is withdrawn. A parity candidate is known, but the
   unresolved exact gate stack is

   ```math
   \text{dyadic realization}
   \longrightarrow
   \text{shared residual}
   \longrightarrow
   \text{inverse-top coupling}.
   ```

   If the exact dyadic gate is `UNSAT`, dyadic purity is the separator. If it
   is `SAT`, the shared-residual and inverse-top gates remain live and may be
   the actual separator. The corrected $(9,7)$ regression demonstrates that
   independently legal decoder data can fail inverse-top coupling.
5. Sections 6--9 of the received theory return therefore remain ledger-only
   proposals and assessments, with the dyadic-only diagnosis replaced by the
   three-gate boundary above. No canonical strategy reconciliation follows
   from these finite runs.

## 8. Durable artifact manifest

The exact census-classification inputs were:

- `working_data/adversarial_pseudocycle/aps_quantizer_mismatch_20260806_u14_lifts.csv`,
  SHA-256
  `207a5732ff990538c8b503c7d4515f541ca017f46cfb711a81d0deb8625f57cd`;
- `working_data/adversarial_pseudocycle/aps_quantizer_mismatch_20260806_u17_lifts.csv`,
  SHA-256
  `115cc0f838856ae35a120cd2ac565eff8019b36dec3a1e70effce8d139887904`.

The exact classification outputs were:

- hits CSV, SHA-256
  `d6827aa747e6445ec994d285fec416acb5cc91124f931d2adc9dcddab29f246c`;
- row-outcome CSV, SHA-256
  `71d37c2d0188c4488357b1a698610fa6fdce00ad51dea9d6b1e3b846a681d153`;
- events JSONL, SHA-256
  `038177ffa9ac881749fcde3b2288dd6dddcda22979ea50f4e82a5de26c52634c`;
- final checkpoint, SHA-256
  `70f7dfccccd5bdbf860d8a7992385ef3a6b67b3182b8aab8be79b36b8de590cd`;
- execution log, SHA-256
  `b1c03ec0154534eac6fde84fac58952bdf664d3451a5744d779b37edee67362e`.

Commands, relative paths, launch records, the corrected $(9,7)$ regression
artifacts, and all finite-domain boundaries are consolidated in
[`aps_unit_seam_probe_summary.md`](../../../../../working_data/adversarial_pseudocycle/aps_unit_seam_probe_summary.md).
