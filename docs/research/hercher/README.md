# Hercher

Hercher-style integer admissibility, local-minimum affine systems, and the
Knight high-cycle bridge.

## Contents

- `hercher.md` — why Hercher-style integer admissibility is stronger than the
  direct AB envelope; why a naive Hercher + rational minimax hybrid is
  insufficient; open question about rational block contrasts.
- `hercher2.md` — extra-zero distance from the AB boundary; why long descent
  structure gives only constant-factor penalties without stronger discrepancy.
- `hercher-qodd-bridge-directions.md` — corrected follow-up directions for
  connecting $Q_{\text{odd}}$ / cyclic quotient coordinates to Hercher--Simons
  rise/fall block systems.
- `hercher-local-minimum-affine-program.md` — next Hercher-facing direction:
  local-minimum affine system with integer, positivity, ordering, and
  size-forcing constraints.
- `integer-admissibility-defect-program.md` — broader defect program around
  local-minimum count $m$, descent defect $L-m$, and whether integer
  admissibility pushes words away from the maximal-alternation boundary.
- `knight-high-cycle-bridge.md` — detailed mapping from Knight's 2026
  high-cycle notation into the repository's $\rho/(2^n-3^u)$ coordinates,
  including the exact proof cancellation, R37 singleton residual, R38
  one-variable normalization, and R40 first boundary-family exclusion.

## Status

Most Hercher-facing probes are parked as negative/clarifying results.  The
useful residual is the local-minimum affine system in
`hercher-local-minimum-affine-program.md` and the Knight bridge calibration in
`knight-high-cycle-bridge.md`. The former sampled near-frontier experiments
remain historical calibration; current singleton work uses the exact R37
reverse-root residual, R38 Knight polynomial, and R40 boundary closure.
