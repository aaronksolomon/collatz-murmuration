# ORCA2/02 bounded research run

Created before research execution: 2026-09-25 08:10:25 -07:00 (America/Los_Angeles).  
Owner: ORCA2; parent [ORCA2/02](../2026-09-25-cr04-ORCA2-02-work.md).  
Environment: Python 3.13.5, standard library only, one process; exact integers and fractions. No dependency installation, external jobs, paid services or expanded root census.

## Pivot and domain

FOX2/03 independently took the transported-prefix proof and TP4 replay; RAVN2/04 now reports an independent TP4 replay. ORCA2 will NOT duplicate that root enumeration. This run supports the distinct mechanical-phase coverage and non-singleton named-screen construction. TP4's existing certificate is an imported dependency, not a numerical predicate tested here.

Command from this files directory:

```sh
python3 code/guarded_phase_audit.py --output data/guarded-phase-audit.json
```

Fixed mathematical scope, no automatic enlargement:

1. Verify the two constant inequalities `2**3517 > 196611**200` and `2**8 * 10**5 < 31**5`. Check the common mechanical floor prefix through index 45 for slopes between 317/200 and 233/147, including every phase in [0,1/100). These are exact rational endpoint tests, not floating-point logarithms.
2. Rows `(n,u)=(317*k+233,200*k+147)` at k in {32,128,400,5243}; maximum u=1,048,747. Check gcd, rational slope bounds, all cyclic phases with residue `[p*n]_u < u/100`, the claimed phase count, literal local coefficient matching at every such phase, and existence of an interior choice p with margin B=4*ceil(log2 n)+100. At most 1.2 million phases; at most 55 million trivial integer coefficient comparisons (implementation may use endpoint inequalities to reduce them).
3. For each row construct the stated high sawtooth background, initial/post-motif ramps, guarded interior motif, terminal 64 zero heights, and independent local binary choices in disjoint 200-position cells. Use base heights 1 and min(14,H-3), H=ceil(log2 n). Compare two equal-cardinality occupancy assignments per base, swapping the first two motif plateau lengths as a same-histogram control. At most 16 complete profiles and 5 million aggregate temporal vertices, maximum byte height below 32. Check legality, exact complete-rise/anchor/histogram record equality, terminal gap, lower guard, canonical-prefix nonmembership, R>=n/3, physical low counts, and the conservative exact inequalities implying G1/G17/G18/G25. Check the combinatorial source-count lower bound without enumerating its vertices.
4. Verify the universal mechanical Green ceiling by direct exact cyclic recurrence on the auxiliary coprime rows with 5<=u<=30 and 317/200<=n/u<8/5, if any, and on (n,u)=(19,12),(27,17),(65,41). These are algebraic controls only; rows outside the main slope cell do not inherit its TP4 consequence. At most 80 rows and 2,500 exact Green coordinates. Check M_p<2*M_0 and the forward root-to-phase identity on a fixed positive rational source. No integer-cycle search.

Checkpoints after each phase and each constructed row. Stop on the first failed claimed identity/inclusion and preserve the exact input. A small calibration outside the eventual u>=2^20 theorem is labeled as such, not silently promoted. Intended evidence: code SHA-256, compact JSON counts and profile hashes, exact screen margins and record equality, and explicit output for the first row beyond the uniform onset.

## Intended analytic claims, not finite extrapolations

The row family is coprime by `200*n-317*u=1`. A phase in [0,1/100) matches the literal prefix; at least ceil(u/100) such phases exist. For every positive common mean source y<=1, `Green(y)_p <= Green(1)_p < 2*m_mech`. The constant power inequality implies `m_mech < 65536/3` on the slope cell, hence every actual base-at-most-14 entrance is below 2^30. The guarded transport invokes the already existing TP4 certificate.

The growing construction uses height H=ceil(log2 n), with independent local choices preserving one exact record. Dense outside rises keep R>=n/3. Thus EditEnt(R/N_h)=log2(3); for h<H the proof bounds N_h by 8*h+260, and for h>=H it uses N_h<=n<=2^H. Global-screen nonemptiness is not full R1 admission, nor a claim that every old gate or candidate-root window is nonempty.

## Outcome

Not yet executed at registration. Exact source/output links and terminal counters will be appended after completion. Independent semantic review remains separate.

## Completed execution and delivery — 2026-09-25

The preceding paragraph records the pre-execution state. One research invocation ran AFTER preregistration commit `584677d557f641b60b23ecb0e4a276982e7ce018`, from 08:12:37.846977 to 08:12:40.747031 -07:00. It completed with zero failures, no enlarged domain, no dependency installation and no TP4/root replay. Normal Python assertions were enabled.

| Check | Completed scope | Discrepancies |
|---|---|---:|
| Exact constant and phase-cell bounds | Both power comparisons; 46 rational floor comparisons; minimum upper margin 53/14700 | 0 |
| Mechanical phase coverage | Four rows, 1,161,188 cyclic phases inspected; 11,614 eligible starts and 534,244 coefficient comparisons | 0 |
| Legal source construction and same-record controls | 16 profiles, 4,644,752 temporal vertices, eight pairs of equal-record/different-source hashes | 0 |
| Positive mechanical Green ceiling | Five positive-D auxiliary rows, 136 coordinates | 0 |
| Root-to-phase algebra | Six auxiliary rows, 148 coordinates | 0 |

The registered auxiliary (19,12) has negative D. It was retained as an algebra control but, consistently with the stated positive-D theorem, the ceiling was not applied there. This sign distinction is explicit in the executed code and output; it is not an undisclosed failed assertion or a post-failure change to a theorem.

The first three constructed rows are finite calibrations below the conservative analytic onset u>=2^20. The fourth is `(n,u)=(1662264,1048747)`, with H=21, actual maximum height 23, p=200 and M=5241. At each tested base the same-record family has at least `2**5228` legal profiles. Base 1 has R=602976 and chi=1032898; base 14 has the same R and chi=1032907. All named G1/G17/G18/G25 screen implications pass. This does not assert nonempty original candidate-root windows, tuple-conditioned supports or full R1 admission.

### Delivered artifacts and byte verification

- [Executed source](code/guarded_phase_audit.py), commit `9d1c389e839ef3b4df605bce5982b7c27832eae8`; SHA-256 `35498652ccf8f9b7a06f95a42878b60c4d00b2ef418966cdaaba9ae939fe0b65`; Git blob `eb3a1ed52f73e6989208970a10188d84e5074b3e`.
- [Complete JSON output](data/guarded-phase-audit.json), commit `833c6a884e0cbd00a37d579f49c76d6e1edaa904`; delivered SHA-256 `3420fc1d987731db83a9bdddcd91a3030f374a5032109938925d51985da675f4`; Git blob `2ab032335b3c5338fbf94b425fa610f7924c6d45`.
- [Analytic OR7–OR10 proof](results/guarded-phase-coverage.md), commit `f477b2ff03ba5f28f1db31f3739869361a6c86b9`; SHA-256 `8d97a5d0e0721432118ee04879cb43392f12fae0e4dd52fcb3d6d479f857c27c`; Git blob `2d5eb9349ee099a17e77ca6ce05af2bf7933a398`.

The executed output was losslessly compacted for publication; parsed JSON equality was checked before writing. The original pretty-printed execution output SHA-256 is `34e7a12f30fe4374d1e1c1c2436596359fb6a8e992515c6f49ffe63ff67af869`. All mathematical fields, timestamps and profile hashes are retained, including the executed source SHA-256. Rerunning the checker writes pretty JSON and fresh timestamps; compare mathematical fields rather than requiring identical run timestamps or formatting. The raw pretty output remains in the local artifact bundle as `data/guarded-phase-audit.execution.json`, not a promotion-critical absent repository artifact.

GitHub blob hashes for all three published artifacts were reread and matched against `git hash-object` of their intended local bytes. Those are reproducibility checks, not independent mathematical review. TP4's independent acceptance is imported from RAVN2/04; the new OR7–OR10 proof obligations remain separately reviewable.
