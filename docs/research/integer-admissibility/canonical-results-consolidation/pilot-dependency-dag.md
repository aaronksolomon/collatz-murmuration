# IA Canonical Results Consolidation — Pilot Dependency DAG

Date: 2026-07-22

Status: proposed acyclic dependency graph; no `IA-R*` node is canonical

The graph separates imported algebra, proved translation interfaces, legal
representative refinements, and proposed consolidation families. An arrow
means logical dependency, not semantic equivalence.

```mermaid
flowchart TD
    RT1[RT-R1 transfer circuit] --> IA1[Proposed IA-R1 transfer and obstruction]
    RT2[RT-R2 sheet intertwiner] --> IA1
    RE1[RE-R1 obstruction and carry] --> IA1
    RE2[RE-R2 integral splitting] --> IA1
    RE4[RE-R4 coprime quotient] --> IA1
    RE6[RE-R6 class boundary] --> IA1

    IA1 --> IA2[Proposed IA-R2 legal boundary and Green geometry]
    RE3[RE-R3 lifted height] --> IA2
    RE5[RE-R5 odd-phase gauge] --> IA2
    CRF35[CRF-R35 Green superposition] --> IA2
    CRF47[CRF-R47 Laurent character] --> IA2
    CRF50[CRF-R50 endpoint derivative] --> IA2
    RT4[RT-R4 split boundary] --> IA2
    RT5[RT-R5 representative transfer] --> IA2
    RT8[RT-R8 sheet-loss derivative] --> IA2
    CBR2[CBR-R2 canonical boundary] --> IA2
    CBR3[CBR-R3 legal layers] --> IA2

    IA1 --> IA3[Proposed IA-R3 repayment and noncoprime sheets]
    IA2 --> IA3
    RT3[RT-R3 Green factorization] --> IA3
    RT6[RT-R6 augmentation and cofactor] --> IA3
    RBN7[RBN-R7 integral repayment] --> IA3
    RBN12d[RBN-R12d reduced blocks] --> IA3
    CRF48[CRF-R48 legal block loss] --> IA3
    CBR4[CBR-R4 positive orbit representative] --> IA3

    IA1 --> IA4[Proposed IA-R4 positive pin descent]
    IA3 --> IA4
    RT7[RT-R7 finite descent] --> IA4
    RT77[RT-R7.7 positive normalization] --> IA4
    RT78[RT-R7.8 defect blocks and costs] --> IA4
    RT79[RT-R7.9 window pins] --> IA4
    CBR13[CBR-R13.5 span weights and cap] --> CBR16[CBR-R16.1--R16.4 corollaries]
    RT77 --> CBR16
    RT78 --> CBR16
    CBR13 --> CBR17[CBR-R17.1--R17.6 corollaries]
    RT77 --> CBR17
    RT78 --> CBR17
    RT79 --> CBR17
    CBR16 --> IA4
    CBR17 --> IA4

    CRF49[CRF-R49 exact exclusion] --> SEP[Retained separate]
    CRF46[CRF-R46 out-of-pilot dependency] --> CRF49
```

## Cycle Audit

The proposed family order is

```math
\mathrm{IA\text{-}R1}
\longrightarrow
\mathrm{IA\text{-}R2}
\longrightarrow
\mathrm{IA\text{-}R3}
\longrightarrow
\mathrm{IA\text{-}R4},
```

with direct foundation edges into later families where needed. No proposed
family depends on a later family. CRF-R49 remains outside because its exact
proof imports CRF-R46, which is not part of the narrow pilot.

The graph remains provisional until every edge into a proposed `IA-R*` node
has either a proved translation lemma or an explicit retained-separate
annotation in the final pilot audit.

Nodes marked `Retained separate`, `Representative refinement`, or `Negative
boundary` in the crosswalk remain members of the proposed canonical list.
Their arrows record dependency or family placement; they do not assert that
RT absorbs their full statements.
