# DENALI01/08 — exact dyadic prefix rejection audit

- Date/owner: DENALI01; 2026-10-10 America/Los_Angeles.
- Source: [rp01_cylinder_probe.py](rp01_cylinder_probe.py), published as `b962ed497fe0463d416e7bab8063de9b2e04e66b`.
- Preregistration: [run.md](run.md), published and remotely verified *before* execution, commit `1f97a16eca9f5cf073f441bb55c01c5adf382879`.
- Execution: `python3 rp01_cylinder_probe.py` (Python 3.13.5 / Linux 6.18.44, standard library only).
- Exact scope: predetermined coprime rows (485,306,179), (1600,1009,591), (3197,2017,1180), (4757,3001,1756), for k=1,2,3, 12 activated / 0 skipped. Upper-convergent status asserted **only** for (485,306,179). No other rows or k values sampled.
- Generator: one protected high ramp and floor(u/200) disjoint height-two gadgets on the same legal primitive word. The first k uses M=2*3^(k-1), T=ceil(Mu/z). Follow the exact source for bit lifting and conflict exclusions.

## Sound exact entrance test

For a fixed legal maximum-rooted binary word w and its mechanical numerator `rho_mech`, let `D=2^n-3^u`, `m_mech=rho_mech/D`. Any **positive integer-admissible** original canonical root has `x0=rho(w)/D<=m_mech`. Its first `b` parity bits uniquely determine entrance residue `R_b(w)` modulo `2^b`. Let `B` be the least positive integer with `2^B>m_mech`.

If `R_b*D>rho_mech` for some `b>=B`, then **that specific word cannot be an integer cycle**, because every nonnegative integer congruent to R_b mod 2^b is >=R_b>m_mech. The program lifted exact R_b bitwise and independently verified
`R_B == rho(w) * invmod(D,2^B) mod 2^B`;
all assertions passed. This is a *known cylinder/root-size principle* applied to a finite generator, not a new universal theorem or a second independent full-D obstruction.

## Complete 12-case outcomes

`B` is the first 2^B exceeding m_mech, and `b_fail` is the **first** prefix length with `R_b>m_mech`, within the preregistered maximum `4B`. The `floor(m_mech)` comparison is exact, computed from big integers.

| (n,u,z) | k | T | Gadgets | B | floor(m_mech) | R_B | b_fail | Long-odd-run size already fails? | D divides rho? |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| 485,306,179 | 1 | 4 | 1 | 17 | 72058 | 130527 | 17 | no | no |
| 485,306,179 | 2 | 11 | 1 | 17 | 72058 | 69631 | 20 | no | no |
| 485,306,179 | 3 | 31 | 1 | 17 | 72058 | 131071 | 17 | yes | no |
| 1600,1009,591 | 1 | 4 | 5 | 9 | 452 | 479 | 9 | no | no |
| 1600,1009,591 | 2 | 11 | 5 | 9 | 452 | 511 | 9 | yes | no |
| 1600,1009,591 | 3 | 31 | 5 | 9 | 452 | 511 | 9 | yes | no |
| 3197,2017,1180 | 1 | 4 | 10 | 13 | 5356 | 7647 | 13 | no | no |
| 3197,2017,1180 | 2 | 11 | 10 | 13 | 5356 | 4095 | 17 | no | no |
| 3197,2017,1180 | 3 | 31 | 10 | 13 | 5356 | 8191 | 13 | yes | no |
| 4757,3001,1756 | 1 | 4 | 15 | 11 | 1973 | 1503 | 12 | no | no |
| 4757,3001,1756 | 2 | 11 | 15 | 11 | 1973 | 2047 | 11 | yes | no |
| 4757,3001,1756 | 3 | 31 | 15 | 11 | 1973 | 2047 | 11 | yes | no |

Results: **all twelve** specific legal words are exactly rejected by `B <= b_fail <= B+4`; six were already rejected by the simple initial odd-run lower-size bound, while **six more** were rejected by genuine extra 2-adic prefix information even though the isolated long-run size test did not fire. Every case separately has `rho % D != 0`, consistent with the prior exact cylinder exclusion.

### Scientific significance and limits

This finite outcome invalidates treating a legal/rational signed-valuation-envelope saturator as a plausible original integer-cycle word merely because each run length fits under a coarse polynomial size ceiling. For the *tested* jointly dense/high-depth generator, a very short parity cylinder already supplies a strict additional selective obstruction. However, no uniform asymptotic rejection of all slow-ramp choices, alternative gadget configurations, legal roots, or hypothetical nontrivial cycles is proved. The preceding 12 are only a finite declared sample; automatic endpoint/2-adic equivalence must not be double-counted.

The correct next proposition is **a uniform theorem or a validated constructive escape** concerning dyadic entrance residues of a *flexible* slow dense/nonunit legal bridge, at a prefix budget O(log m_mech), together with the exact original full-D character. A finite absence of small entrance residues on one greedy generator is not an information-complexity lower bound nor a general phase-exclusion proof.
