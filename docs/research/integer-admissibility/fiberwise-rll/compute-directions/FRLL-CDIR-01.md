# FRLL-CDIR-01 — Endpoint-Return And Rank Falsification

Date: 2026-09-05

Status: active local compute companion; design only; no run authorized

Governing local direction:
[`Fiberwise RLL`](../fiberwise-rll-directions.md).

Theorem and finite-control basis:
[`RLL-R2`, `RLL-R3`, and `RLL-R5`](../../../rho-local-ladder/rho-local-ladder-results-v3.md),
[`EIS-R35`--`EIS-R36`](../../endpoint-image-tractability/endpoint-image-results.md),
and
[`CTF-E22`](../../cap-tower-first-return/cap-tower-first-return-emp-results.md).

## 1. Structural Question

On the exact coprime RLL graph, determine how repeated canonical endpoint
fibers intersect directed reachability and canonical-ideal containment. The
program is designed to falsify quickly each of the following hoped-for
implications:

```math
\boxed{
\begin{aligned}
\text{distinct RLL-comparable vertices}
&\Longrightarrow
\text{distinct endpoint residues},\\
\text{RLL endpoint return}
&\Longrightarrow
\text{proper legal containment or descent},\\
\text{RLL depth}
&\Longrightarrow
\text{nonreconstructive endpoint localization}.
\end{aligned}}
\tag{FRLL-CD01.1}
```

The expected worst case is mixed: directed returns may exist but fail to
align with ideal containment, while coarse depth fibers remain
endpoint-diverse and fine transcripts become reconstructive. Every phase
preserves that disposition rather than treating it as a failed experiment.

### Branch-completeness audit

- A maximally adverse first return is a shortest reachable pair with
  incomparable ideals and broad depth aliases; it closes return-alone descent
  and preserves the cocycle for structural classification.
- No directed return advances to the predeclared first-comparability control;
  it is not treated as confirmation from a zero-free row.
- A vacuous grade, a reconstructive grade or transcript, and a lossy
  non-firing survivor have separate dispositions below.
- A root, bridge, catalog, or endpoint mismatch is an invalid-model outcome
  preserving the minimal failed map; no downstream statistic is interpreted.
- Empty zero controls and the absence of a zero-inclusion theorem prohibit
  both zero-exclusion and severity conclusions in every branch.

## 2. Exact Coordinate Types

Each vertex record must contain, or be reproducibly linked to:

- the canonical necklace $[w]$, temporal gap word $\mathbf g$, legal bridge
  $L$, and canonical ideal $I(L)$;
- $\rho_{\min}([w])$, the canonical rooted numerator $\rho(w(L))$,
  $\operatorname{EndRes}_D(L)$, and the flat ideal endpoint $E_D(I(L))$;
- outgoing `RLL-R3`-improving transfers and their declared temporal phases;
- $\operatorname{depth}_{\mathrm{RLL}}([w])$, outdegree, and any selected
  shortest policy distance; and
- enough root-transport data to express every path increment in one common
  rooted endpoint coordinate.

The graph must be generated from exact legal objects, not from a sampled or
relaxed word space. Canonicalization must be checked as a bijection among the
necklace, bridge, and ideal presentations on every audited row.

For an endpoint-return path, preserve

```math
([w_0],\ldots,[w_k]),
\quad
(L_0,\ldots,L_k),
\quad
(I(L_0),I(L_k)),
\quad
\operatorname{EndRes}_D(L_0),
\quad
\text{the transported edge-increment ledger}.
\tag{FRLL-CD01.2}
```

No path is labeled a descent unless the corresponding integral states,
positivity, proper legality, containment or another well-founded decrease,
and genealogy are all certified.

The phase-to-direction map is:

| Compute phase | Governing direction nodes |
|---|---|
| `FRLL-C0` | `FRLL-0` |
| `FRLL-C1` return and grade audits | `FRLL-1`, then `FRLL-D` or `FRLL-K` |
| `FRLL-C2` comparability audit | `FRLL-1`, then `FRLL-D` |
| `FRLL-C3` observation audit | `FRLL-K` |

## 3. Phase `FRLL-C0` — Algebra And Representation Preflight

Before graph enumeration:

1. verify the bridge-to-gap-to-word round trip;
2. verify $\rho_{\min}$ against all rooted numerators;
3. verify every declared edge against `RLL-R3`;
4. verify the signed-monomial one-edge numerator change in a common root;
5. verify the fixed row-unit relation and identical equality-fiber partition
   between the rooted and flat endpoint coordinates; and
6. verify that a one-edge full-zero return is rejected algebraically.

| Branch | Discriminator | Preserved payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-C0P` | All representations and edge identities agree | Exact checksums and smallest nontrivial edge examples | `FRLL-C1` |
| `FRLL-C0X` | A map, orientation, or endpoint normalization disagrees | Minimal typed counterexample and first failed equality | `FRLL-0O`; prove or refute that exact representation map |
| `FRLL-C0O` | The input leaves the coprime canonical-bridge domain | Minimal out-of-domain object and missing map | Terminal invalid-domain outcome |

## 4. Phase `FRLL-C1` — First-Multiplicity Prime Control

Audit the smallest certified coprime positive row having an off-diagonal
canonical endpoint collision and prime full determinant. The concrete
preregistration must pin the exact row, complete vertex population, input
collision catalog, hashes, and resource ceiling.

Construct the complete RLL DAG. For every certified repeated-endpoint pair,
test both possible directed orientations, retain the shortest directed path
when one exists, and compare the endpoint ideals. On the same graph compute
the declared depth fibers and their endpoint-label multiplicities.

### Return dispositions

| Branch | Discriminator | Preserved payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-C1R` | At least one collision pair is RLL-reachable | Shortest path, cocycle, endpoint ideals, and depth sequence | containment subaudit below |
| `FRLL-C1T` | No collision pair is RLL-reachable | Complete pair query, reachability-cone separation, and graph checksum | `FRLL-1T`; `FRLL-C2` |
| `FRLL-C1V` | No repeated fiber is recovered or a certified pair fails endpoint equality | Minimal inconsistency | Invalid input or implementation; stop |

### Containment disposition after `FRLL-C1R`

| Branch | Discriminator | Preserved payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-C1DX` | A reachable return has incomparable endpoint ideals | Minimal path and incomparable ideal pair | `FRLL-DX`; close return-alone containment and retain the cocycle |
| `FRLL-C1DC` | A reachable return has comparable endpoint ideals | Oriented containment, path, and all typed checks | `FRLL-DC`; direct typed descent audit before any claim |
| `FRLL-C1DN` | Reachability exists but root or genealogy transport is non-firing | Path and exact missing transport | `FRLL-DN`; exact root- or genealogy-transport lemma |

### Grade dispositions

| Branch | Discriminator | Preserved payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-C1GA` | One depth fiber contains multiple endpoint labels | Smallest alias, complete fiber multiplicities, and extreme fibers | `FRLL-1A`; depth does not determine the endpoint; `FRLL-C3` |
| `FRLL-C1GR` | Depth or the accumulated declared transcript reconstructs endpoint or word data | Decoder and earliest reconstruction depth | `FRLL-0R`; exact reconstruction boundary; `FRLL-C3` |
| `FRLL-C1GL` | A proper depth family has a nontrivial endpoint restriction | Exact finite restriction and extremizers | `FRLL-1L`; formulate the sharp restriction; no zero claim |
| `FRLL-C1GN` | The grade statistic is constant, singleton-valued, or otherwise vacuous | Complete distribution | `FRLL-1N`; close that statistic and retain return data |

The return and grade dispositions are independent and may both fire.

## 5. Phase `FRLL-C2` — First-Comparability Control

This phase opens after `FRLL-C1T`, or after `FRLL-C1R` when a narrower
containment-correlated mechanism remains to be tested. Audit the first
certified coprime positive row containing comparable equal-endpoint ideals.
The concrete preregistration pins the complete repeated-fiber and
comparable-pair catalogs.

Query directed RLL reachability for every repeated-endpoint pair and partition
the exact catalog into:

```math
\begin{aligned}
\mathcal P_{\mathrm{CR}}
&:=\{\text{comparable and RLL-reachable pairs}\},\\
\mathcal P_{\mathrm{IR}}
&:=\{\text{incomparable and RLL-reachable pairs}\},\\
\mathcal P_{\mathrm{CM}}
&:=\{\text{comparable but not RLL-reachable pairs}\},\\
\mathcal P_{\mathrm{IM}}
&:=\{\text{incomparable and not RLL-reachable pairs}\}.
\end{aligned}
\tag{FRLL-CD01.3}
```

| Branch | Discriminator | Preserved payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-C2CR` | $\mathcal P_{\mathrm{CR}}\ne\varnothing$ | Minimal and shortest such paths with containment data | `FRLL-DC`; typed descent-connector audit |
| `FRLL-C2IR` | $\mathcal P_{\mathrm{IR}}\ne\varnothing$ | Minimal incomparable return and cocycle | `FRLL-DX`; return alone does not force containment |
| `FRLL-C2CM` | $\mathcal P_{\mathrm{CM}}\ne\varnothing$ | Minimal missed comparable pair and cone separation | `FRLL-DM`; RLL order is incomplete for neutral descent |
| `FRLL-C2T` | No repeated-endpoint pair is RLL-reachable | Complete partition and graph certificate | `FRLL-1T`; formulate chainwise endpoint injectivity |
| `FRLL-C2V` | Catalog, map, or graph validation fails | Minimal inconsistency | Invalid result; stop |

The first three sets may be simultaneously nonempty. The compute return must
report each independently rather than selecting a favorable category.
$\mathcal P_{\mathrm{IM}}$ is retained as the fourth partition cell and a
completeness control; it changes the route only when no reachable pair exists.

## 6. Phase `FRLL-C3` — Rank And Transcript Boundary

This phase uses only observations declared before seeing `FRLL-C1`--`C2`:
$\rho_{\min}$, RLL depth, selected-policy distance, outdegree, and accumulated
edge-label transcripts. It measures:

1. vertex and endpoint multiplicity in each observation fiber;
2. endpoint diversity in extreme depth intervals;
3. the earliest transcript prefix that reconstructs endpoint or word; and
4. whether any apparent localization survives after removing reconstructive
   coordinates.

| Branch | Discriminator | Preserved payload | Successor or conclusion |
|---|---|---|---|
| `FRLL-C3A` | Every proper declared observation leaves endpoint aliases | Minimal aliases and worst surviving fiber | `FRLL-1A`; exact endpoint or translated-target blindness boundary |
| `FRLL-C3R` | Successful target separation begins only at reconstruction | Decoder and earliest reconstructing transcript | `FRLL-KR`; exact noncompression boundary |
| `FRLL-C3L` | A proper nonreconstructive endpoint restriction survives | Observation fibers and sharp finite bound | `FRLL-1L`; symbolic restriction theorem target |
| `FRLL-C3N` | The statistic never separates the declared target controls | Worst survivor and complete non-firing counts | `FRLL-1N`; close the statistic |

No outcome in this phase proves zero localization. A zero-specific successor
requires an independent symbolic inclusion theorem.

## 7. Controls And Method Boundaries

Every concrete run must include:

- independent word, bridge, ideal, numerator, and endpoint reconstruction;
- rotation and canonical-root consistency checks;
- all certified repeated endpoint pairs on the exact row;
- known incomparable and comparable pair labels where available;
- occupied nonzero endpoint controls and empty-target controls; and
- transcript-level, not single-state, reconstruction tests.

The zero fiber is expected to be empty on the finite controls. Its non-firing
is recorded and does not count for or against zero exclusion. Translation of
the endpoint labels may test a target-blind method class, but it must not be
reported as a property of the canonical zero target.

## 8. Witness Preservation And Run Boundary

For every phase, preserve the first and shortest witness of each fired branch,
the complete branch counts, graph and input checksums, current progress, and
enough state to reproduce interrupted partial work. Probe outputs must stream
to durable files and logs under `working_data/fiberwise-rll/`, with one compact
operational manifest and one compact ledger entry for the completed round.

Exact panels, filenames, schemas, commands, seeds if any, resource ceilings,
and detached `screen` launch records belong in the phase preregistration. This
companion authorizes neither implementation nor launch.

## 9. Program Stop

Stop this companion after the first exact disposition that establishes one of:

- a shortest full-$D$ RLL endpoint-return cocycle;
- chainwise endpoint injectivity on the declared exact domains;
- a strict mismatch between RLL reachability and ideal containment;
- target-blindness of every declared proper rank observation; or
- reconstruction as the first successful target-separation depth.

A further row extension requires a new local compute companion or an explicit
amendment after review. Zero localization, severity, and cycle exclusion are
outside this compute companion.
