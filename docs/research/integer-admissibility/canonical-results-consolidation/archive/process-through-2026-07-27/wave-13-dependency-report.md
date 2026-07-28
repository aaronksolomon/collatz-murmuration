# IA Canonical Results Consolidation — Wave 13 Dependency Report

Date: 2026-07-24

Status: twelve-label selector-alignment and dyadic-deficit audit complete;
canonical families remain unnumbered

Wave 13 covers SP-R13--SP-R23 and SP-N1. It separates the exact
selector-alignment interface and corrected mechanical arithmetic from the
generic dyadic-deficit lemmas and from one inactive sufficient gate.

## Dependency Closure

```mermaid
flowchart TD
    S13[SP-R13 selector alignment] --> S14[SP-R14 floor normal form]
    S14 --> S15[SP-R15 defect residues]
    S15 --> S16[SP-R16 no-wrap lemma]
    B[Mechanical Beatty support] --> S17[SP-R17 corrected Beatty formula]
    S17 --> S18[SP-R18 concatenation recurrence]
    S17 --> N1[SP-N1 corrected valuation]
    D[Positive-D denominator identity] --> S19[SP-R19 D/M criterion]
    S15 --> S23[SP-R23 sufficient gate]
    S19 --> S23
    S20[SP-R20 one-candidate reduction] --> S21[SP-R21 backward deficit ray]
    G[Dyadic unit subgroup] --> S22[SP-R22 discrete-log set]
```

SP-R20--SP-R22 are intrinsic arithmetic statements. A selector application
must separately prove that its failure interval is the displayed deficit
problem.

## Reciprocal Minimality And Family Affinity

SP-R13--SP-R19 and SP-N1 form
`family:selector-alignment-arithmetic`.

- SP-R13 retains the exact one-residue active-window equivalence. It remains
  the potential meeting interface for WU-R17, but no connector is asserted.
- SP-R14--SP-R16 are successive floor-phase specializations and coordinate
  consequences.
- SP-R17 retains the corrected Beatty expansion and its exact parity
  conclusion.
- SP-R18 is obtained by splitting that expansion under Christoffel
  concatenation.
- SP-R19 is an elementary denominator/phase equivalence and retains no
  independent obstruction.
- SP-N1's corrected theorem $v_2(X)=0$ is already a direct corollary of
  SP-R17. Its falsified predecessor remains a provenance warning, not a
  second canonical theorem.

SP-R20--SP-R22 form `family:dyadic-deficit-arithmetic`. SP-R20 independently
reduces a bounded deficit interval to at most one Hensel candidate. SP-R22
independently classifies fixed odd deficits by membership and discrete log in
$\langle3\rangle_m$. SP-R21 is the no-wrap backward propagation corollary.

SP-R23 is routed to the historical-reference register. Its sufficient
inequality is proved, but the source records that it closed none of the
tested theorem-scope rows and is not a primary route; no live theorem imports
it.

Four of the twelve reviewed statements therefore require independent
canonical coverage: SP-R13, SP-R17, SP-R20, and SP-R22. No new canonical
number is reserved.

## Exact Boundary

- SP-R13 does not supply the one-residue active-window regime or prove its
  offset inequality.
- SP-R14--SP-R19 do not provide the missing uniform control of $p^*$, $h$,
  or the wrapped residue $T$.
- SP-R18 is a recurrence only for $X$; it does not close under $T$ without
  transformation laws for $p^*$ and $h$.
- SP-R20 does not identify an arbitrary selector-failure interval with its
  intrinsic deficit setup.
- SP-R22 covers $m\ge3$ and odd deficits in the generated subgroup; shallow
  depths require direct treatment.
- No result in this wave proves a uniform selector or cycle exclusion.
