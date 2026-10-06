# CINT1 independent bounded audit

Created: 2026-09-23. The authoritative preregistration receipt is commit `c84dbcd99346d3bb5fcc9927956d99d8fb46a1e2`, before code execution. The initially entered manual clock time is superseded by that commit's timestamp.
Status: completed. Scope: independent corroboration of CR-01 analytic proofs, not replay of author censuses and not a row-exclusion search.

## Domain and predicates (unchanged after preregistration)

1. Ordered-grid inventory and common-fiber optimizer: Q=8, grids {0,1,2,3}, {0,2,3}, {1,3,4}, N=1..3, labeled entrances from {1,3,5}, caps from {1,2,3,4}. Enumerate all feasible labeled quotient assignments. Compare exact Fraction products with the greedy optimum; when all caps coincide compare the first two distinct products with the stated bottom-drop/adjacent-swap formula. Separately check one-grid first gaps for capped domains on positive grids {1,3,5,7,9}, {1,5,7,11} with N<=3 and caps at their grid values.
2. Collision-repair and two-clock charge: unit-filtered cylinders 305+512k and 307+512k, k<=K for K=0..6, multiplicities 1 or2 per type; enumerate feasible distinct entrance inventories. Check the one-map and joint retained-set product bounds for F=T^9 and G=OddNext, including forced values and infeasible matching cases. Exact rational products, no floating-point inequality decisions.
3. Affine cycle kernel and variance: A in {1,2,3,5}, B in {A+1,2A,3A+1}, duplicate parameter pairs removed; simple cycles of 2..6 distinct states in {0,..,6}, normalized to start at their least state. Check both K1 bounds, the six-motif conclusion under its strict width gate, and V1's identity/lower bound using integer cross-products. Formal cycles are not asserted legal Collatz blocks.
4. Concrete families: CFOX's odd/unit diamond for parameters0..20; RABT's h=1..3, quotient1,2 cylinders; TIGR's exact PS-hull witnesses for row(485,306), periods4,5,1000 using the exact fitting inequality rather than the u>=400 coarse gate. Check every affine edge, root/CRT/hull condition and variance equality. Iterate the first prescribed block and record endpoint/odd count; do not assume middle attainment.
5. Transport atom compression: eight fixed mixed-grade ternary cylinders at grades0..3, small ceilings and optional excluded children; all subsets of sizes1..4 (162 instances, within the registered500 ceiling). Compare atom-bin matching with direct distinct-endpoint matching.

## Execution contract and environment

Executed `python3 /mnt/data/cr01-review/audit.py` using Python3.13.5 and only its standard library. All mathematical comparisons use exact integers/Fraction. No network, dependencies or models were invoked. A process-wide45-second CPU timer and500000 complete assignment/cycle visits are hard stops; neither fired. JSON checkpoints were saved after each completed group. No domain was enlarged after a null outcome.

For reproduction, copy [code/audit.py](code/audit.py) to a scratch directory and run `python3 audit.py`. The program writes `audit.json` beside itself. [data/audit.json](data/audit.json) is the retained final copy; compare all fields except measured CPU seconds. The checksum is computed from the executable's bytes.

## Terminal counters

Final:49,296 complete assignment/cycle/edge visits; no failed mathematical predicates.5,652 labeled common-grid models,4,149 feasible,279 common-cap first-gap checks;239 one-grid models;28 repair models,434 feasible inventory visits,284 F-injective and284 joint-injective inventories;18,095 affine cycles,275 under the six-motif gate,374 variance equalities;162 atom-flow instances;21 diamond parameters;3 RABT h-values;1,009 hull edges. Final CPU counter0.259360601 seconds in this environment.

The equality of the F-injective and joint-injective counts means this bounded concrete fixture establishes no extra two-clock strictness. The two-clock theorem is analytic; the abstract matching strictness example is not asserted to be a Collatz fixture.

At row(485,306), the period1000 outer circuit has states24679+12q,0<=q<1000, max36667 below root cap72058. Its first prescribed edge is24679->24703, but actual T^485(24679)=1 with249 odd steps, not306. The period5 calibration starts24691 and reaches1 with238 odd steps. These are explicit failures of discrete middle attainment, not genuine cycle witnesses.

## Checker correction and partial receipt

The first independent run stopped at its own `zigzag population` assertion after48,291 visits: the odd-period rank list duplicated a rank and omitted the top rank. This was a transcription bug in CINT1's checker, not in TIGR1's theorem or supplied construction. The previously completed optimizer, repair and affine groups had no failed predicates. No mathematical domain or expected result was changed.

The initial source is reconstructed exactly from the delivered source by replacing

```python
else: ranks=[0]+list(range(1,period-1,2))+[period-1]+list(range(period-3,1,-2))
```

with

```python
else: ranks=[0]+list(range(1,period,2))+list(range(period-2,1,-2))
```

Initial SHA256 `616daf44e70d87db88ccbc4af05c2f4fa50589848bbf1b00586491694c8e1357`; initial Git blob `eff3052f30fc834242e3d073654647474679ff3e`; initial status stopped, exception `AssertionError(('zigzag population', None))`, CPU0.2520060310000001 seconds. The correction restores exactly TIGR1's stated odd zigzag. The unchanged-domain rerun completed.

## Artifact map and identity

- [code/audit.py](code/audit.py): complete282-line executed final source; SHA256 `97a055d74c9c378b942f3d34c79c22ca8c9bc3edbe515dab27a5668a22a306be`; Git blob `cfb3b888333d8bef56963709af7f69d0527c0e5e`, confirmed by remote fetch after upload.
- [data/audit.json](data/audit.json): exact final output; local SHA256 `e5718dce48080abb414e5b395ae575f18fe98c6158c6dfa7d170e029f6915c0c`.
- [CINT1 work](../2026-09-23-cr01-CINT1-01-work.md): proof review, source/novelty dispositions and integration boundary.

The original agents' larger panel totals are not represented as independently replayed here. No computational outcome is promoted to a theorem or a new empirical-results entry by this audit; the staged result proofs are analytic.
