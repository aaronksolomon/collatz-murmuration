# CINT1 independent bounded audit

Created: 2026-09-23 14:03:00 -07:00 (America/Los_Angeles).
Status: preregistered before execution. Scope: independent corroboration of CR-01 analytic proofs, not replay of author censuses and not a row-exclusion search.

## Domain and predicates

1. Ordered-grid inventory and common-fiber optimizer: Q=8, grids {0,1,2,3}, {0,2,3}, {1,3,4}, N=1..3, labeled entrances from {1,3,5}, caps from {1,2,3,4}. Enumerate all feasible labeled quotient assignments. Compare exact Fraction products with the greedy optimum; when all caps coincide compare the first two distinct products with the stated bottom-drop/adjacent-swap formula. Separately check one-grid first gaps for capped domains on positive grids {1,3,5,7,9}, {1,5,7,11} with N<=3 and cap indices in their finite ranges.
2. Collision-repair and two-clock charge: unit-filtered cylinders 305+512k and 307+512k, k<=K for K=0..6, multiplicities 1 or2 per type; enumerate feasible distinct entrance inventories. Check the one-map and joint retained-set product bounds for F=T^9 and G=OddNext, including forced values and infeasible matching cases. Use exact rational products, no floating-point inequality decisions.
3. Affine cycle kernel and variance: A in {1,2,3,5}, B in {A+1,2A,3A+1}; simple cycles of 2..6 distinct states in {0,..,6}, normalized to start at their least state. Check both K1 bounds, the six-motif conclusion under its strict width gate, and V1's identity/lower bound using integer cross-products. Formal cycles are not asserted legal Collatz blocks.
4. Concrete families: directly verify CFOX's odd/unit diamond for parameters0..20; RABT's h=1..3, quotient1,2 cylinders; build TIGR's exact PS-hull witnesses for row(485,306), periods4,5,1000 using its exact fitting inequality rather than the u>=400 coarse gate. Check every affine edge, root/CRT/hull condition and variance equality. Iterate the first prescribed block from each initial state and record endpoint/odd count, exposing rather than assuming middle attainment.
5. Transport atom compression: fixed mixed-grade ternary cylinders at grades0..3 with small integer ceilings and optional excluded children; compare atom-bin capacity matching with direct distinct-endpoint matching on a deterministic bounded panel of at most500 instances.

## Execution contract

Command: `python3 audit.py`, with standard-library-only Python3, exact integers/Fraction, no network or installed dependencies. A process-wide 45-second CPU limit and at most500000 complete assignment/cycle visits are hard stop bounds; record partial output if reached. No enlargement after null outcomes. Persist JSON after each completed group; terminal outcome includes counters, failures and CPU elapsed. The source will be `code/audit.py`; its SHA256 and Git blob hash will accompany `data/audit.json`. This independent implementation is deliberately not represented as byte-for-byte replay of the original three agents' programs.

## Artifact map

`code/audit.py`: complete executed independent checker (to be committed before return).
`data/audit.json`: compact counters, exact calibration receipts, source hashes, failure list and terminal status.
Owning work: [CINT1/01](../2026-09-23-cr01-CINT1-01-work.md).

## Terminal counters

Pending execution. Analytic proof review is separate; no computational outcome is a premise of a newly promoted theorem.
