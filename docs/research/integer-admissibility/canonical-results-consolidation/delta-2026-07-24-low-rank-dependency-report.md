# IA Canonical Results Consolidation — 2026-07-24 Low-Rank Delta

Date: 2026-07-24

Status: manuscript low-rank sequence dispatched to stable canonical labels;
pre-restructuring blocker cleared; canonical families remain unnumbered

This named delta reconciles theorem-source commits `1cba0f5` and `06d1497`
without reopening the frozen `29a30c5` population. The first promotes the
all-row zero-bridge exclusion as CRF-F7.1. The second dispatches the remaining
manuscript low-rank sequence to CRF-R12, CRF-R42, RBN-R8.6, RBN-R9.5, and
CRF-R45.

## Dependency Closure

```mermaid
flowchart TD
    F6[CRF-F6 primitive least-period reduction] --> F7[CRF-F7 least-period zero-bridge exclusion]
    M[Mechanical gcd-fold word identity] --> F71[CRF-F7.1 all-row exclusion]
    A[Affine fixed-point reduction] --> F71
    F7 --> F71
    R12[CRF-R12 singleton primitivity] --> R45[CRF-R45 complete singleton exclusion]
    R42[CRF-R42 noncoprime exclusion] --> R45
    R8[RBN-R8 sparse repayment] --> R86[RBN-R8.6 singleton specialization]
    R86 --> R95[RBN-R9.5 coprime large-row exclusion]
    L[Laurent Corollary 2] --> R95
    H[Hercher--Bařina odd-count domain] --> R45
    R95 --> R45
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

CRF-R12 and CRF-R42 already canonically state singleton primitivity and the
noncoprime cofactor exclusion. RBN-R8.6 promotes the exact three-term
singleton specialization of RBN-R8. RBN-R9.5 promotes the explicit
$u>137{,}500{,}000{,}000$ coprime singleton exclusion obtained from RBN-R8.6,
RBN-R9, and Laurent. CRF-R45 remains the complete singleton theorem; the
repayment route is recorded as an alternative proof, not a duplicate result.

## Provenance And Non-Duplication

- The manuscript formal chains now use CRF-F7.1, CRF-R12, CRF-R42,
  RBN-R8.6, RBN-R9.5, and CRF-R45 directly.
- CRF-F7.1 and CRF-R45 each retain an alternative manuscript proof without a
  parallel LRX theorem label.
- RBN-R8.6 and RBN-R9.5 are reusable canonical corollaries inside the existing
  sparse-cap-complexity family, not new result families.
- The CBR-R5.7/CBR-R8 change from bare `\Lambda` to `\mathcal L` and the
  glossary definition are notation repairs only; their prior dispositions do
  not change.

## Exact Boundary

- The theorem assumes $D>0$ and excludes nontrivial positive integer cycles.
- It does not exclude the trivial $\{1,2\}$ cycle.
- RBN-R8.6 and RBN-R9.5 are coprime singleton statements; CRF-R42 supplies
  the noncoprime singleton branch.
- CRF-R45's repayment proof remains externally dependent on Laurent and the
  Hercher--Bařina cycle domain.
- No empirical result is admitted.
