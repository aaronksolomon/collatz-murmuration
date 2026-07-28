# IA Canonical Results Consolidation — Wave 14 Dependency Report

Date: 2026-07-24

Status: six-label terminal-carry and exact finite-certificate audit complete;
canonical families remain unnumbered

Wave 14 covers SP-R24--SP-R29. It separates the reusable symbolic carry
dynamics from the exact 19-row computer-assisted terminal exclusion.

## Dependency Closure

```mermaid
flowchart TD
    S15[SP-R15 defect residues] --> S24[SP-R24 signed window]
    S17[SP-R17 corrected Beatty sum] --> S25[SP-R25 terminal split]
    S25 --> S26[SP-R26 carry recurrence]
    S24 --> S27[SP-R27 boundary localization]
    S26 --> S27
    S27 --> S28[SP-R28 finite-state descent certificate]
    S24 --> S29[SP-R29 finite boundary exclusion]
    S27 --> S29
    S28 --> S29
```

SP-R28 supplies an exact symbolic certificate on its declared finite
language; SP-R29 additionally verifies the row hypotheses and the absence of
both terminal boundary flags on every certified row.

## Reciprocal Minimality And Family Affinity

SP-R24 is a corollary in `family:selector-alignment-arithmetic`: it is the
signed-residue coordinate form of SP-R15's exact failure event under the
small-window hypothesis.

SP-R25--SP-R27 form `family:terminal-carry-dynamics`.

- SP-R25 is the direct terminal split of SP-R17's corrected Beatty sum.
- SP-R26 retains the exact prefix-carry recurrence.
- SP-R27 independently retains the two-boundary localization and its forced
  zero/maximal suffix conclusions.

The recurrence alone does not imply the boundary semantics, so SP-R26 and
SP-R27 both require independent canonical coverage.

SP-R28--SP-R29 form `family:finite-terminal-certificate`. SP-R28 is the exact
computer-assisted proof mechanism for the certified observed-factor graph.
SP-R29 is the theorem-facing finite exclusion: it combines the symbolic
certificate with row-level hypothesis and boundary-flag verification.
Because SP-R28 is wholly retained as the proof certificate for SP-R29, only
SP-R29 needs an independent canonical code.

Three of the six reviewed statements therefore require independent canonical
coverage: SP-R26, SP-R27, and SP-R29. No new canonical number is reserved.

## Exact Boundary

- SP-R24 requires $L-1<2^{m-1}$.
- SP-R26 assumes the mechanical support gaps are in $\{1,2\}$.
- SP-R27 localizes a hit but does not prove the two terminal boundary pairs
  absent uniformly.
- SP-R28 uses the observed Beatty-factor language, 12-bit state, certificate
  bound 12, and its exact declared terminal radius.
- SP-R29 covers exactly 19 positive-$D$ canonical convergent rows with
  $4\le n\le10000$.
- No finite result is extrapolated to untested rows or promoted as a general
  cycle exclusion.
