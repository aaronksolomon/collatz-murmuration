# CTF Closure-Structure Preregistration

**Date:** 2026-07-29

**Status:** Frozen reusable schema; initial CS-1/CS-2 executions retired
after nonvacuity preflight; no analyzer launched

**Schema version:** `ctf-closure-structure-cs1-cs2-v1`

**Governing proposal:**
[`research-proposals/closure-structure-2026-07-29.md`](research-proposals/closure-structure-2026-07-29.md)

**Gate A proof:**
[`ctf-legal-ideal-interfaces-proof-audit.md`](ctf-legal-ideal-interfaces-proof-audit.md)

**Governing work ledger:**
[`cap-tower-first-return-work-04.md`](cap-tower-first-return-work-04.md)

## 1. Purpose and launch boundary

This document freezes the first two read-only analysis contracts. A
read-only nonvacuity preflight was completed before implementation; its
disposition is recorded below. It does not authorize a probe launch.

Gate A supplies three mandatory constraints:

1. fixed-height obstruction comparisons use one declared
   $H_{\text{hom}}$;
2. a legal cover is never class-neutral for $D>1$, so no inherited Hasse
   connectivity statistic is part of CS-1; and
3. CS-2 compares raw cap classes, never normalized
   $\operatorname{NCap}_k$ states or source-to-child edge charges.

Any implementation must have a focused test file, stream accepted records
and progress, persist a partial checkpoint, refuse overwrite, and be
launchable detached under the repository probe rules. Those implementation
requirements do not change the mathematical schemas below.

### 1.1 Nonvacuity preflight

The pinned inputs do not exercise either central predicate:

1. all 13 selected M3 representative pairs have native heights differing
   by one and a nonzero native residue; after the common
   $H_{\text{hom}}=z$ reindexing, zero of 13 retain equal endpoint classes;
2. the M4b database contains 25 unordered same-source proper-depth pairs
   and zero equal raw-cap residues.

The first fact follows directly from (S.4): when the heights differ by one,
the two homogenization multipliers differ by a unit factor of $2$, so a
nonzero native class cannot remain equal. The second count is an exact
read-only grouping of the independently reconstructed raw residues.

Accordingly, an analyzer over these exact inputs would never evaluate the
CS-1 seam split and would never instantiate CTF-R14a in CS-2. The initial
executions are retired under the proposal's reconstruction-without-
selectivity stopping rule. The schemas remain frozen for a future,
explicitly reviewed nonvacuous input set; selecting such a set is a proposal
revision, not an automatic domain expansion.

## 2. CS-1 — Thirteen exchange cones

### 2.1 Authoritative inputs and selection

| Input | SHA-256 | Role |
|---|---|---|
| `working_data/cap_tower_first_return/ctf_m3_exchange_pairs_full_20260728_pairs.csv` | `f99057def75dcff443e8903dd7f6f3b016f1d03eb92df4c4291adb73d1fa2d8c` | Authoritative representative pair, endpoint, and signed-history records |
| `working_data/cap_tower_first_return/ctf_m3_pair_analysis_full_20260728_minimal_exchanges.csv` | `33bb57e648db54ced06c87a496f1c018a4604bfcca4841e6f754a5321dd9ccd3` | Authoritative rowwise exchange classification |

Select exactly the 13 sign-quotiented exchange rows satisfying
`minimum_cardinality == 1` in the classification file. Join each selected
row to the pair file by

```text
(n, u, representative_pair_id)
    = (n, u, pair_id).
```

The implementation must reject a missing or nonunique join. The pair's
stored `delta_v` and `delta_y` must agree with the classified exchange up
to simultaneous sign; `source_support`, support size, support span, and
response norms must reconstruct independently.

All CS-1 differences use the representative pair's fixed orientation

```text
endpoint2 - endpoint1.
```

The field `classification_sign` is `+1` when the classification row has
that orientation and `-1` when both classified differences are its
negative. `native_delta_v`, `native_delta_y`, and every
`native_signed_history` record retain the endpoint-2-minus-endpoint-1
orientation regardless of `classification_sign`.

No pair enumeration is permitted.

### 2.2 Fixed-height reconstruction

For each selected row, put

```math
z=n-u,
\qquad
D=2^n-3^u,
\qquad
H_{\text{hom}}:=z,
\qquad
A:=\mathsf A_a^{\mathrm{br}}.
\tag{S.1}
```

For endpoint number $\ell\in\{1,2\}$, parse the endpoint-displayed profile
$L^{(\ell)}$ from the corresponding `endpoint1_bridge` or
`endpoint2_bridge` field, its native height $G_\ell$, and its native source.
Reconstruct

```math
v_t^{\mathrm{temp}}\left(L^{(\ell)}\right)
=2^{G_\ell-L_t^{(\ell)}}
\tag{S.2}
```

and require exact equality with the stored source.

Using the CTF-R8 weights

```math
\vartheta_{a,t}
=
2^{\,t+\sum_{m<t}a_m}3^{u-1-t},
\tag{S.3}
```

independently recompute the native residue and require it to equal the
pair's stored `residue`. Then compute

```math
c_\ell^{\mathrm{hom}}
:=
2^{z-G_\ell}
\operatorname{Char}_a
\left(v^{\mathrm{temp}}\left(L^{(\ell)}\right)\right)
\pmod D.
\tag{S.4}
```

The field `fixed_height_neutral` is true exactly when
$c_1^{\mathrm{hom}}=c_2^{\mathrm{hom}}$. Native same-class status and
fixed-height neutrality are separate fields.

The fixed-height differences are independently reconstructed in the same
orientation:

```math
\Delta q^{[z]}
:=
2^{z-G_2}v^{\mathrm{temp}}\left(L^{(2)}\right)
-
2^{z-G_1}v^{\mathrm{temp}}\left(L^{(1)}\right),
\tag{S.4a}
```

```math
\Delta N^{[z]}
:=
D A^{-1}\Delta q^{[z]}.
\tag{S.4b}
```

Store `homogenized_delta_source` as $\Delta q^{[z]}$ and the intentionally
unreduced integral vector $\Delta N^{[z]}$ as
`homogenized_delta_response_numerators`, with
`homogenized_delta_response_denominator = D`.
`homogenized_delta_response_integral` is true exactly when every coordinate
of $\Delta N^{[z]}$ is divisible by $D$.

### 2.3 Signed-history reconciliation

The joined pair's `signed_digit_debt_history` is authoritative but must be
rechecked. For every stored record require:

```text
scale
delta_debt
delta_bits
delta_response
```

with the exact bridge identity

```math
A\Delta y_B=\Delta Q_B
\tag{S.5}
```

and update

```math
\Delta y_{B+1}
=
\frac{\Delta y_B-\Delta b_B}{2}.
\tag{S.6}
```

At `common_tail_scale`, require both `terminal_delta_debt` and
`terminal_delta_response` to vanish and `tail_shared_exactly` to be true.
The analyzer records every pre-coalescence state; it must not replace the
history by aggregate support counts.

### 2.4 Canonical standard-word tree

Define the lower-mechanical increment word $W_{u,z}$ of length $u$ and
weight $z$. Its canonical standard-word tree is defined recursively.
The boundary leaves are

```math
W_{1,0}=(0),
\qquad
W_{1,1}=(1).
\tag{S.7}
```

For coprime $0<z<u$, let
$(u_{\mathrm L},z_{\mathrm L})$ and
$(u_{\mathrm R},z_{\mathrm R})$ be the unique ordered Farey parents with

```math
\begin{aligned}
(u,z)
&=
(u_{\mathrm L},z_{\mathrm L})
+
(u_{\mathrm R},z_{\mathrm R}),\\
\frac{z_{\mathrm L}}{u_{\mathrm L}}
&<
\frac zu
<
\frac{z_{\mathrm R}}{u_{\mathrm R}},\\
u_{\mathrm L}z_{\mathrm R}
-
z_{\mathrm L}u_{\mathrm R}
&=1.
\end{aligned}
\tag{S.8}
```

The exact word identity is

```math
W_{u,z}
=
W_{u_{\mathrm L},z_{\mathrm L}}
W_{u_{\mathrm R},z_{\mathrm R}}.
\tag{S.9}
```

Every tree node therefore owns a contiguous half-open temporal interval
$J=[b,b+u_J)$ and has the left/right child split at
$b+u_{\mathrm L}$. The implementation must reconstruct the mechanical word
both directly and from the leaves and reject any mismatch. No fitted
rotation is allowed.

Serialize the tree recursively as the JSON array

```text
[b, u_J, z_J, left_child_or_null, right_child_or_null]
```

in preorder, using decimal JSON integers, lowercase `null`, UTF-8, no
whitespace, and separators `,` and `:`. The field
`standard_tree_sha256` is the lowercase SHA-256 hex digest of those exact
bytes. This is the only accepted tree digest.

### 2.5 Preregistered seam split

For the two endpoint profiles define the temporal edit support

```math
E
:=
\left\{
t\in\{0,\ldots,u-1\}:
L_t^{(1)}\ne L_t^{(2)}
\right\}.
\tag{S.10}
```

Let $J_*$ be the unique smallest standard-tree node containing $E$. If
$J_*$ is a leaf, the record is unsplit. Otherwise let its child intervals
be $J_{\mathrm L}$ and $J_{\mathrm R}$. Minimality of $J_*$ ensures that
both children meet $E$.

Define the two candidate mixed profiles

```math
K_t^{\mathrm L}
:=
\begin{cases}
L_t^{(2)},&t\in J_{\mathrm L},\\
L_t^{(1)},&t\notin J_{\mathrm L},
\end{cases}
\qquad
K_t^{\mathrm R}
:=
\begin{cases}
L_t^{(2)},&t\in J_{\mathrm R},\\
L_t^{(1)},&t\notin J_{\mathrm R}.
\end{cases}
\tag{S.11}
```

with the repeated endpoint restored at $t=u$. A candidate is an accepted
fixed-height standard split exactly when:

1. the original pair has `fixed_height_neutral == true`;
2. the mixed profile is in $\operatorname{Legal}(a)$;
3. its independently recomputed
   $\operatorname{Obs}_{z}$ class equals the common endpoint class; and
4. both child edits are nonzero.

For an accepted $K$, the exact decomposition is

```math
v^{\mathrm{temp},[z]}(L^{(2)})
-
v^{\mathrm{temp},[z]}(L^{(1)})
=
\left(
v^{\mathrm{temp},[z]}(K)
-
v^{\mathrm{temp},[z]}(L^{(1)})
\right)
+
\left(
v^{\mathrm{temp},[z]}(L^{(2)})
-
v^{\mathrm{temp},[z]}(K)
\right).
\tag{S.12}
```

The well-founded finite rank is the profile edit distance

```math
\operatorname{Rank}(P,Q)
:=
\sum_{t=0}^{u-1}|P_t-Q_t|.
\tag{S.13}
```

Because both children of $J_*$ meet $E$, each accepted subexchange has
strictly smaller rank than the parent, and their ranks sum to the parent
rank. This decrease is checked recordwise; coalescence scale, causal-cone
volume, and response norms are diagnostics, not rank coordinates.

Test both candidates in the fixed order `left_mix`, `right_mix` and retain
both dispositions. If neither passes, store an exact unsplit witness with
the failed legality inequalities or nonzero class residue. If the original
pair is not fixed-height neutral, report
`split_scope = ineligible_native_only`; do not call it a fixed-height atom.

### 2.6 Required CS-1 record

Each of the 13 records contains:

```text
schema_version
n, u, z, D, H_hom
exchange_id, representative_pair_id, classification_sign
endpoint ordinals, profiles, native heights, native sources
stored native residue, recomputed native residues
homogenization multipliers, homogenized residues
native_same_class, fixed_height_neutral
native_delta_v, native_delta_y, native_source_support
native_common_tail_scale, native_signed_history, native_terminal_checks
homogenized_delta_source
homogenized_delta_response_numerators
homogenized_delta_response_denominator
homogenized_delta_response_integral
standard_tree_sha256
edit_support
first_containing_node and its Farey children
left_mix disposition and exact witness
right_mix disposition and exact witness
parent rank and candidate child ranks
split_status
validation_ok, validation_failures
```

The run summary reports all 13 records, the fixed-height-eligible subset,
accepted left/right splits, and unsplit witnesses. Counts are finite facts
only.

## 3. CS-2 — Raw cap-collision annotation

### 3.1 Authoritative input and producer audit

| Input | SHA-256 | Role |
|---|---|---|
| `working_data/cap_tower_first_return/ctf_m4b_cap_deletions_pilot_v2_20260728_cap_deletions.sqlite` | `1cd3b94ae25057a0078d738870172dd7b8759a87ec1c3e40ab206da5822ff85c` | Authoritative 58-node, 80-edge database |
| `working_data/cap_tower_first_return/ctf_m4b_cap_deletions_pilot_v2_20260728_edges.jsonl` | `e65fc69dad4b204a0b89c1dc3643160c2dfe0a98c2540c087c7ca3c88a53abe8` | Durable edge-stream cross-check |

The producer audit passes. In
`tools/probe_ctf_cap_deletions.py`, `cap_class_residue` is assigned as

```text
mechanical_character(cap_source, weights=row.weights) % row.denominator
```

before the target normalization step. Writing
$A:=\mathsf A_a^{\mathrm{br}}$, it is therefore the raw class

```math
\operatorname{cl}_A\left(\operatorname{Cap}_k(L)\right).
\tag{S.14}
```

not $\operatorname{NCap}_k(L)$. The field lives inside the `edges.payload`
JSON, not as a top-level SQLite column. `edge_charge_residue` is the
source-to-child class change and must not be substituted for it.

The implementation must independently recompute all 80 raw residues from
`cap_source`, the row `weights`, and `denominator`, and reconcile every
SQLite payload with the edge JSONL record.

### 3.2 Collision selection

Group all proper deletion edges by `source_node_id`. For each unordered
pair with

```math
0\le k_1<k_2<G
\tag{S.15}
```

using `cap_depth` as $k_1,k_2$, declare `raw_cap_collision` exactly when
the two recomputed `cap_class_residue` values are equal modulo $D$.

The paired edges must have the same row, source node, source profile,
source height, source class, and fixed indexing mode. Their target node IDs
must be retained separately.

### 3.3 CTF-R14a reconstruction

For every raw collision, orient the cap depths as $k_1<k_2$ and define

```math
Z
:=
A^{-1}
\left(
\operatorname{Cap}_{k_2}(L)
-
\operatorname{Cap}_{k_1}(L)
\right).
\tag{S.16}
```

The stored response vectors are numerators
$N(q)=D A^{-1}q$. Therefore reconstruct $Z$ independently as

```math
Z
=
\frac{
N(\operatorname{Cap}_{k_2}(L))
-
N(\operatorname{Cap}_{k_1}(L))
}{D}
\tag{S.17}
```

coordinatewise, requiring exact divisibility. Require:

```math
Z\in2\mathbb Z_{>0}^u,
\tag{S.18}
```

both deletion targets legal and of height $G-1$, and

```math
\begin{aligned}
\operatorname{cl}_A
\left(v^{\mathrm{temp}}(L^{\langle k_1\rangle})\right)
&=
\operatorname{cl}_A
\left(v^{\mathrm{temp}}(L^{\langle k_2\rangle})\right),\\
A^{-1}v^{\mathrm{temp}}(L^{\langle k_2\rangle})
-
A^{-1}v^{\mathrm{temp}}(L^{\langle k_1\rangle})
&=
\frac Z2
\in\mathbb Z_{>0}^u.
\end{aligned}
\tag{S.19}
```

At numerator level, the second equality requires

```text
target_response_numerators_high - target_response_numerators_low
    == (cap_response_numerators_high - cap_response_numerators_low) / 2
```

and division of either side by $D$ must recover $Z/2$ exactly.

### 3.4 Required CS-2 record

Each unordered same-source depth pair contains:

```text
schema_version
n, u, D, indexing_mode
source_node_id, source profile, source height, source class
cap_depth_low, cap_depth_high
edge_id_low, edge_id_high
stored and recomputed raw cap residues
raw_cap_collision
target_node_id_low, target_node_id_high
target profiles and target classes
child_class_equal
cap numerator difference
Z and exact divisibility flag
Z_positive, Z_even
child response difference and Z_over_2 equality
child legality and height checks
source_to_child_neutral_low
source_to_child_neutral_high
ctf_r14a_validation_ok
validation_failures
```

`source_to_child_neutral_*` is true exactly when that edge's independently
recomputed source and target classes agree. It is an annotation, never a
raw sibling-collision flag.

The summary reports the number of source/depth pairs, raw collisions, and
R14a validation failures on the fixed three-row domain. It makes no
full-zero, universal-collision, or closure claim.

## 4. Frozen falsification conditions

CS-1 fails validation if any selected exchange cannot be joined uniquely,
if stored endpoints or histories do not reconstruct, if a native class is
silently used as a fixed-height class, if the standard-word reconstruction
requires a rotation, or if an accepted split is illegal, nonneutral, or
nondecreasing in (S.13).

CS-2 fails validation if `cap_class_residue` does not independently
reconstruct as a raw cap class, if a claimed collision uses unequal raw
classes, or if any R14a collision fails exact divisibility, positivity,
parity, child legality, child-class equality, or the response identity
(S.19).

Any such failure is preserved as a durable witness. It is not filtered out
of the summary.
