# VLT9A/04 bounded audit — K9-F3.24 B11 common-parent projection

Status before execution: **preregistered, unrun**.

Purpose: independently test the earliest F4/r4 inclusion gate for the exact
K9-F3.24 scale-valid staircase packet, without widening K-depth or claiming
full-mass realization.

## Frozen domain

- K=11 universal low geometry used in KITE9/04.
- Exact q30 R2 B6 parent projection P1+i.
- K9-F3.24 only: a=4, d=5, r0=2, (ell1,ell2)=(9,7), q=158.
- Exact B11 principal-core projection:
  {(3,5,8),(3,6,9),(3,7,10),(4,5,9),(4,6,10)}.
- Require one B11 parent down-set whose principal cone at (4,5,9) equals
  exactly that staircase projection.
- Require on that same parent one plus filter with B6 projection
  {c1,c2,g,i} and normalized mass 2 mod 2048.
- Require one N2 filter with B6 projection {i} (because q=158=30 mod64)
  and normalized mass q+2=160 mod 2048.
- Direct D2.1 normalized weights and down-set/upper-filter complements only.
- This deliberately omits full masses, cells A>=11, F4-C16 residual-spectrum
  equality over the full ideal, F4-C20 parent zero, and actual returns.

## Intended evidence

A survivor is an outward common-parent projection control only. Zero survivors
would reject K9-F3.24 before full realization. A survivor means F4 must proceed
to the full residual-spectrum/parent-zero gates; it is not a cycle witness.

## Limits / environment / command

- Python standard library only.
- At most the finite threshold-parent enumeration already used by KITE
  (well below 200 parents), all finite child ideals of those parents, and at
  most 20 stored survivor pairs.
- No K12, no network/dependencies/paid service/E1/E2, no automatic widening.
- Environment: local Python tool supplied by this ChatGPT session.
- Command-equivalent evidence source:
  `python check_f324_b11_realization.py`.
- Code path: `2026-10-01-cr09-VLT9A-04-files/code/check_f324_b11_realization.py`.

Outcome will be appended after execution.
