# IA Canonical Family DAG And Topological Order

Date: 2026-07-25

Status: complete unnumbered family DAG and stable-core-compatible family-and-child topological order; exact coverage of 109 addressable results in sixteen top-level nodes; final `IA-R*` numbering remains deferred until symbol and equation-label migration

This document replaces the provisional sixteen-bin review graph with the final family graph derived from all 117 attachment decisions. Eight source results are fully subsumed or definitional and require no independent canonical address. The remaining 109 independently addressable results occupy six existing IA families, seven new families, and three standalone theorem nodes.

The machine-readable node and edge tables are:

- [`canonical-family-topology.csv`](./canonical-family-topology.csv);
- [`canonical-family-dependencies.csv`](./canonical-family-dependencies.csv); and
- [`canonical-child-topology.csv`](./canonical-child-topology.csv), which gives the exact order of all 109 independently citable children; and
- [`independent-result-attachment-decisions.csv`](./independent-result-attachment-decisions.csv), which assigns every source result to exactly one target or no-code disposition.

## Edge Semantics

An edge $A\to B$ means at least one retained theorem in $B$ uses an established theorem or canonical object from $A$. It does not mean every child of $B$ uses every theorem in $A$, and it never means $A$ subsumes $B$.

The graph contains only proved theorem dependencies. Definitions and external imports remain stated locally but do not become family nodes merely to make the graph connected.

## Canonical Family DAG

```mermaid
%%{init: {"themeVariables": {"lineColor": "#d8dee9"}}}%%
flowchart TD
    R1["IA-R1 cyclic transfer<br/>and obstruction"]
    R2["IA-R2 legal transfer boundary<br/>and Green geometry"]
    R3["IA-R3 integral repayment<br/>and noncoprime sheets"]
    R4["IA-R4 positive circuits<br/>and finite pin descent"]
    R5["IA-R5 low-height<br/>span circuits"]
    R6["IA-R6 chord resonance<br/>and prime depth"]

    ROW["Direct AB<br/>row-floor bounds"]
    RHO["Mixed-radix rho cylinders<br/>and Christoffel residuals"]
    STU["Sturmian determinant<br/>geometry"]
    CDR["Centered-damage<br/>and reset geometry"]
    RUN["Run-skeleton<br/>and endpoint clearance"]
    BCE["Boundary complexity<br/>and exclusion"]
    SEL["Selector<br/>and terminal arithmetic"]

    EXT["External cycle-length<br/>bound"]
    LOSS["Universal-loss<br/>counterfamily"]
    PIN["Span-pin counterexample<br/>certificate"]

    R1 --> R2
    R1 --> R4
    R2 --> R3
    R3 --> R5
    R4 --> R5
    R5 --> R6

    R1 --> ROW
    R2 --> RHO
    R2 --> STU
    R2 --> CDR
    R2 --> RUN
    R3 --> BCE
    RHO --> SEL

    BCE --> LOSS
    R5 --> PIN

    linkStyle default stroke:#d8dee9,stroke-width:2px,color:#d8dee9
```

The external cycle-length theorem is intentionally disconnected. It is an imported proved conclusion and is not derived from the direct AB row-floor family.

## Stable-Core-Compatible Topological Order

| Order | Family key | Kind | Addressable children | Dependency role |
|---:|---|---|---:|---|
| 1 | `IA-R1` | Existing family | 2 | Affine cycle and obstruction foundation. |
| 2 | `IA-R2` | Existing family | 32 | Legal representatives, rooted loss, boundary, and Green foundation. |
| 3 | `IA-R3` | Existing family | 9 | Integral repayment and noncoprime sheet foundation. |
| 4 | `IA-R4` | Existing family | 0 | Generic positive circuit, CRT pin, and finite-descent foundation. |
| 5 | `IA-R5` | Existing family | 5 | Low-height span contraction and closest-row localization. |
| 6 | `IA-R6` | Existing family | 3 | Chord and prime-depth arithmetic. |
| 7 | `new-family:direct-row-floor-bounds` | New family | 5 | Direct AB minimax and continued-fraction bounds. |
| 8 | `new-family:rho-cylinder-christoffel` | New family | 18 | Binary/ternary addresses, composition, localization, and Christoffel residuals. |
| 9 | `new-family:sturmian-determinant` | New family | 9 | Mechanical walls, determinant rays, and parent-anchor interfaces. |
| 10 | `new-family:centered-damage-reset` | New family | 3 | Local shifted-margin and last-reset geometry. |
| 11 | `new-family:run-skeleton-endpoint-clearance` | New family | 8 | Positive run recurrence and endpoint-root arithmetic. |
| 12 | `new-family:boundary-complexity-exclusion` | New family | 5 | Sparse repayment, unit-free complexity, and exact cap exclusion. |
| 13 | `new-family:selector-terminal-arithmetic` | New family | 7 | Dyadic selector filters, terminal carries, and the finite certificate. |
| 14 | `new-standalone:external-cycle-length-bound` | Standalone | 1 | Strongest retained imported positive-cycle length bound. |
| 15 | `new-standalone:universal-loss-bound-counterfamily` | Standalone | 1 | Infinite symbolic negative theorem. |
| 16 | `new-standalone:span-pin-counterexample-certificate` | Standalone | 1 | Exact finite computer-assisted negative theorem. |

The order is a valid topological sort with the stable IA-R1--IA-R6 block preserved. Within the unnumbered additions, established foundations and reusable geometry precede dependent arithmetic and negative results. The order does not assign `IA-R7` or later labels.

IA-R4 has zero children from the 117-result promotion queue because its present master theorem already contains its accepted pin-descent content. It remains a required top-level canonical family and a predecessor of IA-R5.

## Independently Citable Child Order

[`canonical-child-topology.csv`](./canonical-child-topology.csv) is the complete exact order of the 109 addressable children. Within each family it orders results first by the reviewed dependency tier in the frozen promotion map and then by frozen source-map position. The second key is a deterministic tie-break, not an assertion of a theorem dependency between results in the same tier.

| Family order | Family key | Global child range |
|---:|---|---:|
| 1 | `IA-R1` | 1--2 |
| 2 | `IA-R2` | 3--34 |
| 3 | `IA-R3` | 35--43 |
| 4 | `IA-R4` | none |
| 5 | `IA-R5` | 44--48 |
| 6 | `IA-R6` | 49--51 |
| 7 | `new-family:direct-row-floor-bounds` | 52--56 |
| 8 | `new-family:rho-cylinder-christoffel` | 57--74 |
| 9 | `new-family:sturmian-determinant` | 75--83 |
| 10 | `new-family:centered-damage-reset` | 84--86 |
| 11 | `new-family:run-skeleton-endpoint-clearance` | 87--94 |
| 12 | `new-family:boundary-complexity-exclusion` | 95--99 |
| 13 | `new-family:selector-terminal-arithmetic` | 100--106 |
| 14 | `new-standalone:external-cycle-length-bound` | 107 |
| 15 | `new-standalone:universal-loss-bound-counterfamily` | 108 |
| 16 | `new-standalone:span-pin-counterexample-certificate` | 109 |

The table is generated by `tools/build_ia_canonical_child_topology.py` from the frozen promotion audit, final attachment decisions, and family order. `--check` verifies that later edits have not silently changed or invalidated it. This is ordering metadata for the numbering pass: the final decimal labels remain unassigned.

## Deliberate Non-Edges

The following missing edges are mathematically substantive:

| Absent edge | Why it is absent |
|---|---|
| Sturmian determinant $\nrightarrow$ run skeleton | L2-R26's exact AB counts are proved, but equality of the Layer 1 support-gap coding with the rooted Layer 2 run coding remains open. The run family states its AB-skeleton hypotheses directly. |
| Centered damage/reset $\nrightarrow$ selector arithmetic | SP-R12's global D3/L5B lift and SP-R36/SP-R37 routing to a selector exclusion remain open. |
| First-loss cylinder $\nrightarrow$ selector progression | WU-R17 explicitly leaves six coordinate, segment, odd-count, residue, range, and harmful-window identifications unresolved. The established parity-cylinder foundation still supports the selector family's address arithmetic. |
| Direct row floor $\nrightarrow$ external cycle-length bound | CB-R11 is imported through Hercher and Barina and is not a consequence of AB minimax or the CB-R5 certificate. |
| Run skeleton $\nrightarrow$ span-pin certificate | CBR-C2 tests the low-height contracted span and CRT pin architecture of IA-R5, not the Layer 2 AB run recurrence. |

These non-edges prevent conditional or conjectural interfaces from becoming hidden theorem dependencies.

## Family-Boundary Reconsideration

The completed DAG supports the existing IA-R1--IA-R6 boundaries:

- IA-R1 remains the affine and obstruction foundation.
- IA-R2 remains broad but cohesive: every one of its 32 retained children concerns a legal representative, rooted loss, boundary, Green response, or representative carry consequence.
- IA-R3 remains the integral repayment and sheet family.
- IA-R4 remains the generic positive-circuit and finite-pin family rather than being folded into low-height repayment.
- IA-R5 remains specifically low-height and closest-row; general sparse complexity is correctly separated.
- IA-R6 remains chord and prime-depth arithmetic; global resultant refinements fit as addressable children without merging the separate sparse-complexity family.

The seven new families each have a distinct canonical object. None is an alias for an existing master, and no additional consolidation-only connector is required.

## Next Sequence

The unnumbered theoretical spine is now topologically fixed. The next authorized sequence is:

1. build `ia-canonical-symbol-glossary.md` from these sixteen families and audit every planned symbol for a unique canonical meaning or explicitly local scope;
2. migrate display equations from `IA-Rk.x` to `IA-EQk.x` and verify all references;
3. assign final family and decimal child codes while preserving IA-R1--IA-R6;
4. expand and validate the theorem-only canonical results file; and
5. synchronize provenance, crosswalk, conjecture, and navigation artifacts.
