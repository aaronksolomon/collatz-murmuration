# Direct-exclusion container reorganization 01

Date: 2026-09-14. Status: implemented structural move; no theorem or strategy
claim.

## Purpose

Implement the adopted three-thrust architecture at the filesystem level. The
former direct-exclusion intake workspace became the populated
`preimage-cover/` constituent workspace. The parent `direct-exclusion/` is now
the thrust container and owns only portfolio navigation, directions and
cross-branch planning.

## Move map

| Former location under `direct-exclusion/` | Current location |
|---|---|
| `directions/DX-directions-01.md` | `preimage-cover/directions/DX-directions-01.md` |
| `work/` | `preimage-cover/work/` |
| `results/` | `preimage-cover/results/` |
| `proofs/` | `preimage-cover/proofs/` |
| `planning/` | `preimage-cover/planning/` |
| `preregistrations/` | `preimage-cover/preregistrations/` |
| `state-packets/` | `preimage-cover/state-packets/` |

The existing `DX-R1`–`DX-R16` codes, filenames, internal chronology and
operational data under `working_data/direct_exclusion/` are preserved. Links
and the IA layout resolver were updated for the additional directory level.

## Boundary

No source theorem was moved from TRA, CRF, CCA, RBN, selector-phase, SZA or
another specialist workspace. The six additional portfolio branches are
named but not instantiated. This move launches no probe, theory handoff or
new research direction outside the direct-exclusion container.
