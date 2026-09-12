# CTF Fixed-Height Neutral-Atom Preregistration

**Date:** 2026-07-30

**Status:** Accepted and frozen; exact incidence input pinned; execution
authorized

**Schema version:** `ctf-closure-fixed-height-atoms-v1`

**Adaptive parent contract:**
[`ctf-closure-adaptive-preregistration.md`](ctf-closure-adaptive-preregistration.md)

**Governing work ledger:**
[`cap-tower-first-return-work-04.md`](cap-tower-first-return-work-04.md)

## 1. Input and reconstruction boundary

The sole profile input is the complete repeated-fiber member CSV emitted by
the accepted E1 incidence census:

`working_data/cap_tower_first_return/ctf_closure_adaptive_round_20260730_repeated_members.csv`

Its SHA-256 is

`b27d89fb44d9ef7d99a2151bd4707f243c4abbfd1657d7e7821768a8656ae067`.

The completed incidence census fixes:

```text
member records:             10,447
repeated fixed fibers:       5,211
maximum fixed-fiber size:        3
prospective unordered pairs: 5,261
prospective splitter checks:    75
```

The resource ceilings for the accepted launch are therefore exactly 5,261
pairs and 75 splitter checks. These are administrative insertions only; no
predicate below changed after the incidence result was observed.

Every member record must carry the row, denominator, fixed class, native and
common-height sources, bridge, height, member kind, and source E1 ordinal.
The analyzer independently rechecks:

```math
D=2^n-3^u,
\qquad
H_{\text{hom}}=z=n-u,
\qquad
A=\mathsf A_a^{\mathrm{br}},
```

bridge legality, the direct character of

```math
v_t^{\mathrm{temp},[z]}(L)=2^{z-L_t},
```

and agreement of every member in a group with its declared
$\operatorname{Obs}_z$ class. The explicit zero control remains a typed
member and is never silently treated as an E1 input row.

## 2. Complete pair population and orientation

For each full fixed-height fiber $F$, enumerate every unordered pair of
distinct members. Orient it by the numeric member key

```text
(height, bridge tuple, member-kind code, ordinal sentinel).
```

The member-kind code is 0 for `zero_control` and 1 for `positive`; the zero
control uses ordinal sentinel $-1$, and a positive member uses its E1
ordinal. The tuple is compared lexicographically and is a total order.

Before any pair artifact is created, compute

```math
N_{\text{pair}}
=
\sum_F\binom{\lvert F\rvert}{2}.
\tag{B.1}
```

The launcher must declare a resource ceiling at least
$N_{\text{pair}}$. A ceiling smaller than the exact prospective count is a
hard refusal, not a sampling instruction.

Define the profile edit distance

```math
d_1(L,M)
:=
\sum_{t=0}^{u-1}\lvert L_t-M_t\rvert.
\tag{B.2}
```

No rank-one pair may be neutral by CTF-R13a. A rank-one observation is
therefore a fatal validation witness.

## 3. Frozen decomposition relations

For distinct $L,M,K\in F$, call $K$ a **geodesic splitter** when it lies
coordinatewise between $L$ and $M$. Equivalently,

```math
d_1(L,K)+d_1(K,M)=d_1(L,M).
\tag{B.3}
```

Independently call $K$ a **strict-rank splitter** when

```math
\max\{d_1(L,K),d_1(K,M)\}<d_1(L,M).
\tag{B.4}
```

Choose the canonical strict-rank splitter by minimizing

```text
(
  max(d1(L,K), d1(K,M)),
  d1(L,K) + d1(K,M),
  numeric member key of K
).
```

A pair is a `fixed_height_interval_atom` exactly when it has no geodesic
splitter in its complete fiber. This is the parent contract's
lattice-interval notion. A pair is a `fixed_height_strict_rank_atom` exactly
when it has no strict-rank splitter. The two flags and counts must remain
separate: a nongeodesic third member can split a pair under (B.4) without
splitting its lattice interval.

Recursively applying the canonical strict-rank splitter terminates because
both child ranks decrease strictly. The analyzer must emit the complete
recursive strict-rank-atom multiset for every pair and verify that each leaf
is an emitted strict-rank atom. The output must preserve multiplicity when
the same atom occurs in more than one branch.

Connectivity under the strict-rank atoms is reconstructive by definition:
every non-atom under (B.4) has a decreasing split. It is not to be reported as an
independently discovered fiber-connectivity theorem. The meaningful output
is the pair of exact residual atom populations, their difference, and their
geometry.

## 4. Lattice and response annotations

For every oriented pair, reconstruct

```math
(L\wedge M)_t=\min\{L_t,M_t\},
\qquad
(L\vee M)_t=\max\{L_t,M_t\}.
\tag{B.5}
```

Both profiles must be legal. Compute their fixed-height classes directly and
verify the valuation identity

```math
\operatorname{Obs}_z(L\wedge M)
+
\operatorname{Obs}_z(L\vee M)
=
2\operatorname{Obs}_z(L)
\quad\text{in }\mathbb Z/D\mathbb Z.
\tag{B.6}
```

Record whether the endpoints are comparable and whether the meet or join
returns to the endpoint fiber.

With

```math
\Delta q
=
v^{\mathrm{temp},[z]}(M)
-v^{\mathrm{temp},[z]}(L),
\tag{B.7}
```

reconstruct the exact integral cyclic response

```math
\Delta y=A^{-1}\Delta q\in\mathbb Z^u
\tag{B.8}
```

by the mechanical character and forward recurrence. Store its sign pattern,
support, cyclic support span, $\ell^1$ norm, and $\ell^\infty$ norm. Any
integrality or cyclic-closure failure is fatal.

## 5. Frozen standard-tree seam test

Use the lower-mechanical word

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
\tag{B.9}
```

Its standard-word tree is the exact Farey tree already frozen in the CS-1
contract: the boundary leaves are $(u,z)=(1,0)$ and $(1,1)$; for
$0<z<u$, the ordered parents satisfy

```math
(u,z)=(u_{\mathrm L},z_{\mathrm L})
     +(u_{\mathrm R},z_{\mathrm R}),
\qquad
 \frac{z_{\mathrm L}}{u_{\mathrm L}}
 <
 \frac zu
 <
 \frac{z_{\mathrm R}}{u_{\mathrm R}},
\qquad
u_{\mathrm L}z_{\mathrm R}
-z_{\mathrm L}u_{\mathrm R}=1.
\tag{B.10}
```

Require the exact concatenation

```math
W_{u,z}
=
W_{u_{\mathrm L},z_{\mathrm L}}
W_{u_{\mathrm R},z_{\mathrm R}}
\tag{B.11}
```

at every internal node and reconstruct the root word as (B.9). Serialize a
node canonically as

```text
[start,u,z,left payload or null,right payload or null]
```

and store the SHA-256 of the compact root JSON. Tree intervals use the
displayed temporal indexing and no fitted rotation. For a pair, descend to
the least tree node whose interval contains the profile edit support.

If the least node is a leaf, record null child/seam data and set
`standard_seam_splittable = false`. Otherwise its two children divide the
edit support nontrivially and the mix test below applies.

Form the two symmetric endpoint mixes by taking $M$ on one child interval
and $L$ elsewhere, then reversing those choices. Call the pair
`standard_seam_splittable` exactly when:

1. both mixed profiles are distinct from both endpoints;
2. both are legal;
3. both have the same directly recomputed fixed class as the endpoints; and
4. both resulting child pairs have rank strictly below $d_1(L,M)$.

The test is symmetric and fixed before data inspection. One legal mix, one
class-neutral mix, a mix on a fitted rotation, or a full-graph path outside
the fiber does not pass.

Every interval atom and every strict-rank atom must fail this test because a
passing mix supplies a geodesic and strict-rank splitter. The analyzer must
check both implications rather than treat either as a new empirical
correlation. For both atom types, retain the least standard node, its depth,
child lengths, support split, and seam location as descriptive residual
geometry.

## 6. M3 cross-link

The authoritative M3 pair CSV may be supplied as an optional enrichment
input. Join only by the unordered pair of positive E1 ordinals. For every
match:

1. require the stored endpoint bridges and native heights to agree;
2. if the heights agree, verify that the common-height source and response
   differences are the stored native differences multiplied by the same
   power $2^{z-h}$;
3. require the stored signed-history terminal differences to vanish and its
   `tail_shared_exactly` flag to be true; and
4. retain the M3 pair identifier and history pointer without copying the
   large history payload into the new pair table.

An unmatched fixed-height pair is valid: cross-height common-height equality
need not be a native-height M3 equality. M3 enrichment does not define the
pair population or atom predicate.

## 7. Outputs, falsification, and stopping

The analyzer must stream durable:

- complete pair records;
- complete interval-atom and strict-rank-atom records;
- recursive decomposition records;
- row/fiber aggregates;
- validation failures;
- events, checkpoint, metadata, and log.

It must refuse overwrite, flush progress every few seconds, and leave usable
partial artifacts after interruption. The detached launcher, command,
session, hashes, and status command belong in the shared adaptive-round
summary.

The run fails if membership does not reproduce the incidence counts, pair
count differs from (B.1), any pair has unequal direct fixed classes, a
rank-one neutral pair appears, a response is nonintegral, a meet/join
valuation check fails, a recursive child does not decrease, either atom flag
has its prohibited splitter, an atom passes the standard-seam test, or a
standard-seam split violates any frozen condition.

This full-fiber branch is exhausted when every pair has one exact
strict-rank decomposition and every residual atom of both types has complete
response, lattice, standard-node, and M3-enrichment dispositions. The
computation then stops: another row panel or deeper genealogy requires a
theory-selected invariant, not merely more examples.
