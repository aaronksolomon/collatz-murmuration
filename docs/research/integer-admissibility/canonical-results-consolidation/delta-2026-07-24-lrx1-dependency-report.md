# IA Canonical Results Consolidation — 2026-07-24 LRX.1 Delta

Date: 2026-07-24

Status: manuscript LRX.1 promoted as CRF-F7.1 and canonically reconciled;
pre-restructuring blocker cleared; canonical families remain unnumbered

This named delta reconciles theorem-source commit `1cba0f5` without reopening
the frozen `29a30c5` population. It promotes the all-row zero-bridge
exclusion from manuscript label LRX.1 to stable results-file label CRF-F7.1.

## Dependency Closure

```mermaid
flowchart TD
    F6[CRF-F6 primitive least-period reduction] --> F7[CRF-F7 least-period zero-bridge exclusion]
    M[Mechanical gcd-fold word identity] --> F71[CRF-F7.1 all-row exclusion]
    A[Affine fixed-point reduction] --> F71
    F7 --> F71
```

## Canonical Disposition

CRF-F7.1 is a proved corollary in
`family:rank-zero-singleton-exclusion`. For
$d=\gcd(n,u)$, the zero word is the $d$-fold power of the reduced coprime
zero word. Positive denominator makes the reduced affine multiplier strictly
less than one, so the word and its power have the same unique fixed point.
The coprime word is primitive and therefore is the least-period
representation of any cycle it encodes; CRF-F7 excludes it.

The result strengthens the displayed scope of CRF-F7 from a least-period
zero word to every positive-$D$ row, but it introduces no new independent
mechanism or canonical family. It therefore receives no provisional
standalone `IA-R*` code. The final rank-zero family must state the stronger
all-row conclusion and cite CRF-F7.1.

## Provenance And Non-Duplication

- `LRX.1` remains the manuscript label for the alternative
  boundary-character derivation.
- `CRF-F7.1` is the stable theorem-source label for downstream citation and
  canonical promotion.
- The manuscript singleton boundary derivation remains an alternative proof
  of CRF-R45. It adds no stable theorem label and no canonical disposition.
- The CBR-R5.7/CBR-R8 change from bare `\Lambda` to `\mathcal L` and the
  glossary definition are notation repairs only; their prior dispositions do
  not change.

## Exact Boundary

- The theorem assumes $D>0$ and excludes nontrivial positive integer cycles.
- It does not exclude the trivial $\{1,2\}$ cycle.
- It asserts no singleton or higher-rank exclusion.
- No empirical result is admitted.
