# CR05F1 REX1/01 — Codex integration handoff

Apply this package after the CR05 REX1/02 package.

## Placement

- `proposed/RR-propagation-closed-model.md` -> `docs/research/integer-admissibility/descent-completion/relative-response/results/RR-propagation-closed-model.md`
- `proposed/RR-propagation-cycle-core-results.md` -> `docs/research/integer-admissibility/descent-completion/relative-response/results/RR-propagation-cycle-core-results.md`
- `proposed/RR-propagation-rank-results.md` -> `docs/research/integer-admissibility/descent-completion/relative-response/results/RR-propagation-rank-results.md`

Proposed numbered IDs are RR-R53 and RR-R54 assuming CR05 receives RR-R51/R52 and no intervening integration takes the namespace. Resolve collisions by renumbering these new files only.

## Review burden for Codex

Mathematical verification and pruning are in [REX1/01](../2026-09-26-cr05f1-REX1-01-rev.md). Codex should perform only:

- source/attribution/version check;
- path/link/TeX rendering;
- result-ID collision check;
- compact theory-index and relative-response-work additions;
- normal diff review.

No new numerical run is needed. The bounded depth-two certificate has IBEX3's exact execution and ORCA3's independent semantic/certificate audit. The general PF/CQ/PF14–16 statements are analytic and independently reviewed by REX1 here, with existing ORCA/RABT cross-reviews reused where applicable.

Do not promote the pruned CQ/PF labels separately.
