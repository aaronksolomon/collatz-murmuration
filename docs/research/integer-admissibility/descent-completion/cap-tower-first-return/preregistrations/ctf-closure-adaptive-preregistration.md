# CTF Adaptive Closure Computation Preregistration

**Date:** 2026-07-30

**Status:** Accepted execution amendment; implementation and exact E1 census
authorized

**Schema version:** `ctf-closure-adaptive-e1-v1`

**Governing proposal:**
[`research-proposals/closure-structure-2026-07-29.md`](research-proposals/closure-structure-2026-07-29.md)

**Earlier frozen contracts:**
[`ctf-closure-structure-preregistration.md`](ctf-closure-structure-preregistration.md)

**Governing work ledger:**
[`cap-tower-first-return-work-04.md`](cap-tower-first-return-work-04.md)

## 1. Purpose and authority

The initial 13-pair and 58-node calibration sets did not instantiate a
fixed-height-neutral exchange or a raw proper-cap collision. The user has
therefore authorized an adaptive computation round that does not pause
between locally determined branches. This amendment replaces the proposal's
small-calibration launch boundary for this round; it does not change any
theorem, conjecture, canonical direction, or cross-workspace priority.

The computation remains finite and exact. "Adaptive" means that an exact
incidence result selects the next preregistered analyzer. It does not mean
that a predicate, rank, seam rule, row panel, or modulus may be fitted after
seeing its outcomes.

## 2. Authoritative finite universe

The sole profile input for the first pass is

`working_data/cap_tower_first_return/ctf_cap_towers_all_heights_20260727_records.csv.gz`

with SHA-256

`0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621`.

It contains 1,552,622 nonzero endpoint-displayed legal profiles on

```math
(5,3),(7,4),(8,5),(12,7),(13,8),
(18,11),(21,13),(23,14),(27,17),(29,18).
```

For these rows, $z=n-u\le 11$. The legal inequalities and displayed
endpoints imply

```math
0\le L_t\le \sum_{\ell<t}a_\ell\le z,
```

so the source run's height ceiling 11 contains the complete legal lattice on
every listed row. The analyzer must add exactly one omitted zero profile
$L=0$ per row and keep it explicitly marked as a control.

Every stored bridge, height, raw cap residue, proper-zero list, and status
flag must be independently reconstructed before use. Input row order and
ordinal continuity are validation data, not mathematical assumptions.

## 3. Common-height class convention

Fix one row and put

```math
D=2^n-3^u,
\qquad
H_{\text{hom}}:=z,
\qquad
A:=\mathsf A_a^{\mathrm{br}}.
```

For a profile of native height $h$, compute

```math
\operatorname{Obs}_{z}(L)
=
2^{z-h}
\operatorname{cl}_{A}
\left(v^{\mathrm{temp}}(L)\right).
\tag{A.1}
```

The analyzer groups only the scalar character labels of (A.1) modulo $D$.
It must not group by native-height class. For the zero control it must
reconstruct the common-height source $2^z\mathbf 1$ directly.

The exact first-pass outputs per row are:

1. augmented profile count and distinct fixed-height class count;
2. every class of size at least two, its exact size and height range, and
   whether it contains the zero control;
3. the number of unordered fixed-height-neutral pairs;
4. zero-class population; and
5. the maximum fiber size and a deterministic witness.

If a repeated full class exists, a second input pass must recover every
member of every repeated class. No pair sample may substitute for complete
member recovery.

All witness orderings are frozen. A positive member has kind code 1 and its
E1 ordinal; a zero control has kind code 0 and ordinal sentinel $-1$.
Within a fixed class, use

```text
(kind code, ordinal sentinel).
```

The maximum-fiber witness first minimizes `(n,u,fixed residue)` among
maximum-size fibers and then uses that member order.

## 4. Raw proper-cap collision convention

For each positive-height profile, independently reconstruct

```math
\operatorname{cl}_{A}
\left(\operatorname{Cap}_k(L)\right),
\qquad
0\le k<\operatorname{ht}(L).
\tag{A.2}
```

The census examines every unordered proper-depth pair $i<j$. A full raw
collision is recorded exactly when the two residues in (A.2) agree modulo
$D$. Equality of normalized cap states, equality of source-to-child
charges, and equality only after projection do not satisfy this predicate.

Every full collision is a durable witness containing the row, source
ordinal, bridge, height, depths, and common raw residue. If at least one
exists, the next analyzer must reconstruct all hypotheses and conclusions of
CTF-R14a, including exact response divisibility, positive even $Z$, child
legality, child-class equality, and the $Z/2$ response identity. If none
exists, that analyzer is retired as empty on the complete ten-row universe.

## 5. Primary-quotient diagnostics

Only after the full-class and full raw-collision counts are stable, factor
each composite $D$ exactly. For every proper prime-power divisor $p^e$ of
$D$, report:

1. fixed-height projected class count, repeated projected class count,
   maximum projected fiber size, and unordered projected-neutral pairs;
2. projected-zero profiles whose full class is nonzero;
3. the number of distinct nonzero full classes represented in projected
   zero; and
4. projected raw proper-cap collisions and a deterministic first witness.

All powers $p^e<D$ are included; prime rows have no quotient record.
Projected equality is always labeled `quotient_only`. A projected-zero
profile is not a full admissible tower, and a projected raw collision does
not instantiate CTF-R14a. The diagnostic is useful only to identify which
primary factors obstruct lifting and to supply a finite target for later
theory.

The quotient continuation is exhausted in this census itself. For every
modulus, partition the projected fixed-height pair count into:

```text
full-class lifts
quotient-only failures to lift
```

and partition projected proper-cap collision pairs in the same way. The
full-lift counts are independently known from the corresponding full-$D$
classes and raw collisions; quotient-only counts are the exact differences.
No projected pair analyzer is authorized after these partitions. The fixed
projected-zero witnesses minimize

```text
(full residue, kind code, ordinal sentinel),
```

with at most the first two distinct nonzero full classes retained. A
projected cap witness minimizes

```text
(source E1 ordinal, lower depth, upper depth).
```

## 6. Adaptive branch protocol

The round proceeds without another pause inside this exact scope:

1. run the complete incidence census;
2. if repeated full fixed-height fibers exist, recover their complete
   membership and run an exact intrinsic neutral-composite analysis;
3. if full raw cap collisions exist, run the CTF-R14a witness analyzer;
4. inspect every proper-primary lift/nonlift partition regardless of whether
   the corresponding full branch is populated;
5. stop every quotient branch at that frozen aggregate and witness record;
   do not import positive-Green or full-cokernel conclusions into it; and
6. stop a branch when it is empty, tautologically reconstructive, or lacks
   the hypothesis needed to evaluate a closure-specific discriminator.

For a repeated full fiber, the intrinsic composite analysis must be frozen
before execution. Its basic candidate relation is the exact lattice-interval
betweenness relation: a neutral pair is an interval atom when no third member
of that same fixed-height fiber lies coordinatewise between its endpoints.
The analysis may additionally measure the broader strict-rank lens, but it
must keep its atom population and recursive decomposition separately typed.
Any standard-seam or rank claim requires a separate frozen definition and a
proved decreasing decomposition. That second-stage definition is frozen in
[`ctf-closure-atom-preregistration.md`](ctf-closure-atom-preregistration.md).

The round does not extend to new rows, sampled profiles, larger genealogy
depth, or generic vertical-gap enumeration. The E1 panel already contains
the complete legal lattices on its ten rows; E1 has no nonzero full-zero
profile; and a generic gap replay without a new discriminator would be
reconstruction without selectivity.

## 7. Durability and stopping conditions

Every executable must:

- have a focused test file;
- refuse overwrite;
- pin the input hash;
- stream progress at least every few seconds;
- commit class counts, accepted witnesses, attempt counters, and the current
  worst case before the next chunk;
- leave an interpretable partial database, event stream, checkpoint, and log
  after interruption; and
- run detached with `screen`, with its launcher and status command recorded
  in the factual round summary.

One `working_data/` summary will cover the adaptive multi-run round. The
active work ledger receives one compact computation entry after the round,
not one entry per launch. Exact finite findings are promoted only if they are
strong enough to shape the program and their complete domain, method,
arithmetic model, artifacts, command, and boundary are stated.

The computation round is ready for theory handoff when every populated full
branch above has been analyzed, every quotient observation is explicitly
separated from the full quotient, and the remaining question requires a new
proof invariant or architecture rather than another unselected finite scan.
