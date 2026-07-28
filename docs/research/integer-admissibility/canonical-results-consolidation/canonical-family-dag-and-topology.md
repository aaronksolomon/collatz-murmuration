# IA Canonical Family DAG And Topological Order

Date: 2026-07-25

Status: complete frozen live-spine DAG and topology; its 62-live/47-historical overlay is construction provenance superseded for historical admission by the Phase C multi-axis classification

This document replaces the provisional sixteen-bin review graph with the family graph derived from all 117 attachment decisions. Eight source results are fully subsumed or definitional and require no independent address. The remaining 109 independently addressable results occupy six existing IA families, seven new families, and three standalone theorem nodes. The construction-era binary role decision kept nine nodes in the numbered live spine and routed seven nodes to the historical `IAH` register without reopening IA-R1--IA-R6. Phase C preserves that topology while superseding binary admission with a separate multi-axis treatment.

The machine-readable node and edge tables are:

- [`canonical-family-topology.csv`](./canonical-family-topology.csv);
- [`canonical-family-dependencies.csv`](./canonical-family-dependencies.csv); and
- [`canonical-child-topology.csv`](./canonical-child-topology.csv), which gives the exact order of all 109 independently citable children; and
- [`independent-result-attachment-decisions.csv`](archive/process-through-2026-07-27/independent-result-attachment-decisions.csv), which assigns every source result to exactly one target or no-code disposition.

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

    class RHO,STU,CDR,RUN,SEL,LOSS,PIN historical
    classDef historical fill:#3b4252,stroke:#d8dee9,color:#eceff4,stroke-width:2px,stroke-dasharray:5 3
    linkStyle default stroke:#d8dee9,stroke-width:2px,color:#d8dee9
```

Dashed boxes are historical families. Their arrows preserve proved survey dependencies but are not edges in the live theorem graph. The external cycle-length theorem is intentionally disconnected. It is an imported proved conclusion and is not derived from the direct AB row-floor family.

## Frozen Binary Live-Spine Overlay

The construction rule was family-wide and had no child-level exceptions:

- **live** nodes participate in canonical symbol restructuring and later live `IA-R*` numbering;
- **historical** nodes retain source-local notation and are organized in [`iah-family-register.md`](./iah-family-register.md).

IA-R1--IA-R6 are closed live families. The frozen split is exact:

```math
\boxed{
9\text{ live nodes with }62\text{ children},
\qquad
7\text{ historical nodes with }47\text{ children}.}
```

## Stable-Core-Compatible Topological Order

| Order | Family key | Kind | Addressable children | Canonical status | Dependency role |
|---:|---|---|---:|---|---|
| 1 | `IA-R1` | Existing family | 2 | Live | Affine cycle and obstruction foundation. |
| 2 | `IA-R2` | Existing family | 32 | Live | Legal representatives, rooted loss, boundary, and Green foundation. |
| 3 | `IA-R3` | Existing family | 9 | Live | Integral repayment and noncoprime sheet foundation. |
| 4 | `IA-R4` | Existing family | 0 | Live | Generic positive circuit, CRT pin, and finite-descent foundation. |
| 5 | `IA-R5` | Existing family | 5 | Live | Low-height span contraction and closest-row localization. |
| 6 | `IA-R6` | Existing family | 3 | Live | Chord and prime-depth arithmetic. |
| 7 | `new-family:direct-row-floor-bounds` | New family | 5 | Live | Direct AB minimax and continued-fraction bounds. |
| 8 | `new-family:rho-cylinder-christoffel` | New family | 18 | Historical | Binary/ternary addresses, composition, localization, and Christoffel residuals. |
| 9 | `new-family:sturmian-determinant` | New family | 9 | Historical | Mechanical walls, determinant rays, and parent-anchor interfaces. |
| 10 | `new-family:centered-damage-reset` | New family | 3 | Historical | Local shifted-margin and last-reset geometry. |
| 11 | `new-family:run-skeleton-endpoint-clearance` | New family | 8 | Historical | Positive run recurrence and endpoint-root arithmetic. |
| 12 | `new-family:boundary-complexity-exclusion` | New family | 5 | Live | Sparse repayment, unit-free complexity, and exact cap exclusion. |
| 13 | `new-family:selector-terminal-arithmetic` | New family | 7 | Historical | Dyadic selector filters, terminal carries, and the finite certificate. |
| 14 | `new-standalone:external-cycle-length-bound` | Standalone | 1 | Live | Strongest retained imported positive-cycle length bound. |
| 15 | `new-standalone:universal-loss-bound-counterfamily` | Standalone | 1 | Historical | Infinite symbolic negative theorem. |
| 16 | `new-standalone:span-pin-counterexample-certificate` | Standalone | 1 | Historical | Exact finite computer-assisted negative theorem. |

The order remains a valid survey-topology sort with the stable IA-R1--IA-R6 block preserved. Historical placement does not challenge any proved edge or theorem status; it records which nodes were omitted from the frozen live numbering workflow. The accepted numbering decision assigns the three remaining live nodes to `IA-R7`, `IA-R8`, and `IA-R9`. Phase C retains the globally unique source codes for historical-origin results and introduces no duplicate `IAH-R*` labels.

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

The completed DAG and the binary decision preserve the existing IA-R1--IA-R6 boundaries:

- IA-R1 remains the affine and obstruction foundation.
- IA-R2 remains broad but cohesive: every one of its 32 retained children concerns a legal representative, rooted loss, boundary, Green response, or representative carry consequence.
- IA-R3 remains the integral repayment and sheet family.
- IA-R4 remains the generic positive-circuit and finite-pin family rather than being folded into low-height repayment.
- IA-R5 remains specifically low-height and closest-row; general sparse complexity is correctly separated.
- IA-R6 remains chord and prime-depth arithmetic; global resultant refinements fit as addressable children without merging the separate sparse-complexity family.

The seven new families each have a distinct surveyed object. The construction-era overlay placed two in the live spine and five in the historical register. Phase C preserves those placements as provenance while independently assigning current role and canonical treatment in [`canonical-historical-classification.md`](./canonical-historical-classification.md).

## Successor Sequence

The live theoretical spine, family allocation, uniform `.0` policy, occupied-range audit, and exact numbering map are fixed. Phase C has completed the historical multi-axis classification and first five full companion statements. The successor sequence is:

1. audit typed symbols and RT/RE translation loss for admitted historical families;
2. extend the canonical glossary only where a persistent object is justified;
3. preserve source-local notation where no lossless translation exists; and
4. perform artifact cleanup only after the canonical bundle and inbound links validate.
