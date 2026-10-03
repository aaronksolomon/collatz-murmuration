# HERON10/11 — SP/R0 fixed placement-pair preregistration

Created 2026-10-02 19:24 -0700 (America/Los_Angeles).
Owner: HERON10/11 SP/R0. Status before execution: preregistered, not run.
Authority: maintainer-resumed CR10 connected-agent portable tier.
This is a two-profile exact arithmetic check, not a row search, parent census,
cycle search, central job or external dispatch.

## Fixed domain and predicate

Exactly one positive coprime row (n,u,z)=(59,37,22), with
D=2^59-3^37. The common complete ambient/mechanical parent is
L_t=floor(22t/37) for 0<=t<37 and L_37=0.

Exactly two prescribed height-one children are checked:

```text
S_disp = {2,14,26}
S_blk  = {2,3,4}.
```

No other support set is generated. Verify:

1. row positivity/coprimality and the strip 1/2<z/u<2/3;
2. both profiles are legal and contained in the same complete parent;
3. both have support count three;
4. first-cell mass formula and direct full-ideal cell sums agree with
   (rho_mechanical-rho_K)/4;
5. their masses are unequal, as required by fixed-row injectivity, but their
   ratio is less than 2 Lambda in both directions;
6. with k=5, the dispersed profile has no all-zero interval with more than
   ten transitions while the block profile does;
7. report exact longest zero-vertex/transition counts, words, numerators,
   masses and the common parent digest.

This validates only the declared rational placement pair. It does not test
ordinary-integer entrance realization, positive-zero closure, RR survivor
populations, or WOLF contiguity.

## Program, command and limits

Program: [code/check_sp_pair.py](code/check_sp_pair.py).
Output: [evidence/sp-pair.json](evidence/sp-pair.json).

```bash
python3 code/check_sp_pair.py --output evidence/sp-pair.json
```

One standard-library Python process, deterministic, no random seed/network/new
dependency/parallelism. Numeric ceiling: two child profiles, u=37, fewer than
1,000 loop visits, integer bit length below 256 bits, output below 64 KiB.
Internal visit cap 2,000, wall cap 10 seconds. Checkpoint is the final atomic
JSON; the domain is too small to require intermediate chunks. Interruption or
cap means unknown, not absence.

## Routing

- Exact arithmetic/legality mismatch: suspend the affected concrete SP/R0
  calibration and retain the failing datum.
- Complete success: fixed evidence for the rational pair only; analytic SP1–SP4
  still require semantic review.
- Either profile unexpectedly realizes the same supplied integer entrance:
  investigate as a soundness failure of the deterministic-word distinction.
  This run does not search entrances.
- No result authorizes a larger placement grid.

## Outcome receipt

Pending execution.
