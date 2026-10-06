# IA Independent Results — Band 8 Cylinder And Row-Bound Attachment Audit

Date: 2026-07-24

Status: complete; three results attach to the mixed-radix $\rho$-cylinder family; five results form a direct row-floor family; one strongest imported cycle-length theorem remains standalone; two narrower results are genuinely subsumed

Band 8 reviews three downstream cylinder-localization results and eight row/cycle-bound results. The cylinder results complete the address-side input needed for final Band 7A placement. The bound results split by proof architecture: direct AB minimax and continued-fraction control form one family, while the strongest external cycle-length import remains a standalone theorem.

## Downstream Cylinder Localization

| Result | Surviving content | Decision |
|---|---|---|
| WU-R16 | Hensel continuation quotient, transported endpoint valuation, and explicit first-loss window. | Retain as an addressable mixed-radix $\rho$-cylinder member. |
| WU-R17 | Finite binary first-loss parameter, exact ternary endpoint progression, and continuation cells. | Retain as an addressable mixed-radix $\rho$-cylinder member. |
| WU-R18 | Exact partial closure comparison, mechanical prefix bounds, and reciprocal budget additivity. | Retain as an addressable mixed-radix $\rho$-cylinder member. |

WU-R16 refines the mechanical binary entrance address with an exact Hensel continuation depth. WU-R17 transports the first-loss cylinder into a ternary endpoint progression, but it explicitly does not identify that progression with SP-R13's selector coordinate: its six listed coordinate, segment, weight, residue, range, and harmful-window matches remain unresolved. WU-R18 supplies a scalar closure comparison and exact complement additivity while leaving suffix numerator-language membership coupled.

All three therefore attach to the Band 5 mixed-radix cylinder family. None is a seam theorem, and none closes the selector or suffix-language interfaces.

## New Direct Row-Floor Family

| Result | Surviving content | Decision |
|---|---|---|
| CB-R1 | Strict monotonicity of the minimax floor in one-count and reduction to the top positive row. | Admit as the family foundation. |
| CB-R3 | Direct AB analytic envelope throughout the displayed positive-$D$ strip. | Retain as an addressable family member. |
| CB-R5 | Exact rational continued-fraction certificate and next upper approximant. | Retain as an addressable computer-assisted proved member. |
| CB-R7 | Exact finite top-row floor bound for $2\le n\le114{,}208{,}327{,}603$. | Retain as the completed direct-envelope theorem. |
| CB-R9 | Exact endpoint and failure of this particular direct-envelope certificate at the next numerator. | Retain as an addressable negative boundary. |

These five results form a cohesive direct row-floor family. CB-R1 reduces all positive rows at fixed $n$ to the top row. CB-R3 bounds that row through AB minimax and the one-sided Diophantine gap. CB-R5 supplies the exact continued-fraction certificate used to close the finite range. CB-R7 states the resulting top-row theorem, and CB-R9 marks the exact limit of this certificate without claiming that the true AB floor crosses there.

CB-R6 requires no independent code. Its conclusion

```math
M(n,u(n))<2^{71}
\qquad
(4\le n\le114{,}208{,}327{,}603)
```

is exactly the restriction of CB-R7's identical inequality to the smaller domain beginning at $n=4$. CB-R7 adds the direct $n=2,3$ cases and therefore strictly generalizes the complete CB-R6 theorem statement. CB-R6 remains a proof step and provenance record for the exact rational threshold calculation.

The direct family does not absorb the basin-dependent cycle-exclusion corollary CB-R8, which was not a member of the independent promotion queue. This audit concerns the unconditional finite row-floor theorem, not a re-promotion of its already disposed corollary.

## External Cycle-Length Bound

CB-R11 is retained as one standalone imported theorem:

```math
n>2.179\cdot10^{11}
```

for every nontrivial positive integer cycle, by Hercher's odd-count theorem combined with Barina's exact verified basin and $D>0$.

CB-R10 receives no independent canonical code. Its proved Simons–de Weger conclusion applies to the same nontrivial positive-cycle domain and gives only

```math
n>17{,}087{,}915.
```

CB-R11 therefore strictly implies the complete numerical conclusion of CB-R10. The independent linear-forms proof of CB-R10 remains important provenance and an alternative proof route, but proof-method diversity alone does not create a second canonical theorem when a stronger proved theorem has identical hypotheses.

CB-R11 remains separate from the direct row-floor family because its object is a cycle-length exclusion and its proof imports Hercher and Barina rather than AB minimax or the CB-R5 continued-fraction certificate.

## Dependency Shape

```mermaid
flowchart TD
    A[Mixed-radix rho-cylinder family]
    B[First-loss localization]
    C[Direct AB row-floor family]
    D[Exact continued-fraction certificate]
    E[Finite top-row floor bound]
    F[External cycle-length bound]

    A --> B
    C --> D
    D --> E
```

The external bound is intentionally disconnected: it is not a consequence of the direct AB family. The graph records prerequisite direction rather than result numbering.

## Reciprocal-Minimality Decision

Band 8 removes CB-R6 and CB-R10 from the independent-code queue by genuine logical implication. WU-R16--WU-R18 remain addressable cylinder members. Five direct AB/continued-fraction results populate one new row-floor family, and CB-R11 remains one standalone external cycle-length theorem.

After Bands 1–6, 7B, and 8, eight of the first 108 audited candidates have left the independent-code queue, 100 remain addressable, and nine members of the initial 117-result queue remain unaudited. Seven are the deferred Band 7A placements and two are the Band 9 architectural boundaries.
