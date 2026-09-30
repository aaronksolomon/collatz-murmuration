# LYNX8/02 run record

**Owner:** LYNX8, execution token `PUMA8-chat-sol-20260930T0835-0700-93AC52`, generation 0.

## Preregistration 1 — maximum-bridge transition diagnostic

Preregistered 2026-09-30 12:41 -07:00. Scan the canonical maximum legal bridge on coprime positive rows with 13 <= u <= 128. Compute exact ideal exposure, test the L22-C1 thin mass strip, then test only aggregate C1.6 feasibility. Standard-library exact arithmetic; one bridge per row; stop after 20 strip hits. No external services or random sampling. Evidence is carrier nonvacuity only.

**Outcome:** the first useful aggregate hit was (u,z)=(41,25). It reached the strip but failed canonical CBR-R29: height 24, first uniqueness depth k=18, and only 19 distinct cyclic length-18 gap factors versus u=41. The scan reached 20 strip hits after 306 tested rows. No claim uses exhaustion beyond that stopping rule.

## Preregistration 2 — deterministic low-height search

Rows 35 <= u <= 64, coprime z with D>1. Generate bounded legal profiles deterministically, initially height <=6 and beam <=2048, ranked by strip proximity, recent factor diversity, and smaller height. Test exact mass strip and CBR-R29. No random sampling. A later recorded refinement widened only the height cap to 12 with a smaller beam on the same targeted row list; it did not expand the row range.

**Outcome before coordinator pivot:** a deterministic refinement produced the preserved (44,27) parent in [stopped-c1-candidate.json](stopped-c1-candidate.json). Its exact transition data are

```
E_L = 3741037395169628223993
D   = 1376412339251211373967
Q   = 2361183241434822606848
(m_*,q_*,R) = (2,1,1)
parent seam h_2 = 3.
```

The formal aggregate point U=V=1,F=0 satisfied the then-current relaxed C1 arithmetic, but it violates reviewed L23-C3 because that theorem gives U+V <= floor(m_*/2)=1. The search therefore stopped at the r2 boundary. The missing nested-seam prior fully explains the false nonvacuity. No C1 exclusion evidence is retained.

A compact replay checker is [code/check_stopped_c1.py](code/check_stopped_c1.py). It reconstructs the legal bridge, exact ideal mass/exposure, transition quantities, parent seam, and L23-C3 rejection. The search scripts themselves were exploratory inline processes and were not preserved byte-for-byte; this is a reproducibility limitation, so no result here depends on search exhaustiveness.

## r2 analytical phase — no computation

After reading LOP8/23 r2, no further mathematical search was run. The root-free total-population carrier and its R=2 minimal surviving case were derived analytically from reviewed L23-C2/C3 and canonical OAC-R13/R14 source/seam arithmetic.

Artifacts:

- [armb-r2-spec.json](armb-r2-spec.json): compact carrier specification and smallest surviving source pattern.
- [stopped-c1-candidate.json](stopped-c1-candidate.json): preserved negative design artifact.
- [code/check_stopped_c1.py](code/check_stopped_c1.py): deterministic checker for the stopped candidate.

No E3 census, paid call, external worker, or post-r2 filter enumeration was launched.


## r3 preregistration — smallest RR-R61 saturated carrier

Preregistered after reading coordinator r3 / reviewed L23-C5. Test only the smallest saturated branch R=2, not a general E3 census.

**Row/depth domain:** 13 <= u <= 64, coprime 0<z<u, D>1, depth b=2 only, and row arithmetic q_*=floor(2^n/D)=6. Rows outside that exact q_* class are skipped.

**Parent search:** deterministic legal-profile beam, height <=8 and at most 256 partial profiles per phase. Ranking uses only distance of current exact ideal mass to the R=2 target strip, smaller height, and recent physical-gap factor diversity; no randomness. A completed parent must satisfy the reviewed RR-R61/L23-C5 scalar branch exactly:

```
parent seam h=3
R=2
A=floor((E_L-Q)/D)=2
m_*=q_*+R=8
CBR-R29 factor uniqueness whenever its threshold fires.
```

Stop at the first such parent.

**Individual literal-filter test:** for the forced sources m=2 (plus), m=q_*+1=7 (minus), and m=q_*+2=8 (minus), solve exactly for legal children K<=L with removed-filter masses

```
2D+Q, 7D-Q, 8D-Q.
```

Use backward dynamic search in the legal height variables with exact ternary suffix congruence pruning from the canonical cell-mass formula. No response/root condition is imposed. Record all solutions only up to 5000 per source; reaching that cap gives INDETERMINATE, never emptiness.

**Joint R=2 test:** only if all three individual candidate sets are nonempty. Search choices P2,N7,N8 for:
(1) N7 and N8 incomparable, as required by OAC-R13 unit-carry obstruction; and
(2) both cross intersections have mass nonzero modulo D, the two C7 conditions.
Stop at the first surviving triple. If no triple exists, call joint incompatibility only when every individual choice was exhaustively enumerated below the cap; otherwise INDETERMINATE.

**Limits:** standard-library exact integers only; no external services, random sampling, paid calls, or rows beyond u=64. This is a one-branch carrier feasibility assay, not E3.


## r3 outcome — smallest reviewed RR-R61 branch

Reviewed L23-C5/RR-R61 confirms the saturated source pattern. The r3 preregistration restricted execution to b=2, q_*=6, u<=64, R=2.

Exactly one row in that range has q_*=6: (u,z)=(56,33). The deterministic beam found a scalar-compatible parent with seam h=3, m_*=8, R=2, A=2, and passing CBR-R29.

The three forced individual source tests terminate with zero literal filters:
```
plus source 2:  0
minus source 7: 0
minus source 8: 0
```
The checker proves this directly from RR-R14 terminal ternary arithmetic, so no conclusion depends on DFS exhaustion. Because an individual forced source already fails, the protocol stops before joint C7 enumeration.

Outcome: OLD_PRIOR_SOURCE_REJECTION for this one frozen family.

Artifacts:
- [rr61-r2-old-prior-rejection.json](rr61-r2-old-prior-rejection.json)
- [code/check_rr61_r2_rejection.py](code/check_rr61_r2_rejection.py)

No broader R=2 search, R=4 search, E3 census, paid call, or external worker was run after this result.
