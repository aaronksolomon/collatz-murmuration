# ASH03 / FR03 / 10 — executed exact CRT evidence

- Date: 2026-10-09 America/Los_Angeles; author ASH03, same verified claim.
- Preregistered [run.md](run.md) was published at 68e0525900b359d942642f066b446bd79e5e31eb before executing. [Exact code](joint_crt_probe.py) was published at bc8d04998b1678a14f42c324082ade46052346cf, Git blob e2a31beae9af4adb6f4915b44341cf948d41ecd9. Independently checked that the executed file's Git blob SHA equals this pinned published SHA.
- Execution: Python 3.13.5, stdlib only, bounded local container; no installation, paid/external job, internet or asynchronous work. All script assertions passed; all source residue and excess-word checks use exact integers. This is a **candidate computational subtype certificate pending independent math/code review**, not an exclusion of the complete frontier row.

## Executed preregistered commands and outcomes

| Command after python3 joint_crt_probe.py | Exhaustive cases | CRT+source-bound surviving cases | Both floors | Entrance parity | Wall seconds / peak KB |
|---|---:|---:|---:|---:|---|
| --ell-min 52 --ell-max 63 --q-min 0 --q-max 2 --audit-n | 323,954 | 0 | 0 | 0 | 2.09 / 96,144 |
| --ell-min 52 --ell-max 58 --q-min 3 --q-max 3 | 3,201,193 | 0 | 0 | 0 | 5.06 / 95,896 |
| --ell-min 40 --ell-max 51 --q-min 0 --q-max 2 | 311,866 | 0 | 0 | 0 | 2.00 / 96,148 |
| **Total** | **3,837,013** | **0** | **0** | **0** | |

SHA-256 of raw local stdout files (reproducible by exact command): 52–63 Q<=2 a011d9b879a2895d01c37da9f6e70bcde2ca5dcb3be38f2535c6172968b73788; 52–58 Q=3 e033f4388ff7f2d780240d14d3e0afc4411d499fce3f7f1a450ee61afa9378e8; 40–51 Q<=2 65c2e4cec470e57bf884e7ff1662254fd08fa629553b966ed3dafbd833f27a73. Executed code SHA-256 64c01373b93bbc317c900f7a30fa6010e9e503efc44fe0da547477387d0ecae5. All full stdout bytes also remain in the run's local working directory while active. All per-(ell,Q) group survivors are zero; the rows below aggregate groups only by ell.

### Independent reproduction of SPRUCE03 SJC1, Q=0,1,2, ell=52..63

| Selected ell | Cases (all zero survivors) |
|---:|---:|
| 52 | 27,297 |
| 53 | 28,271 |
| 54 | 27,831 |
| 55 | 27,246 |
| 56 | 28,160 |
| 57 | 27,493 |
| 58 | 26,670 |
| 59 | 27,512 |
| 60 | 26,597 |
| 61 | 25,515 |
| 62 | 26,273 |
| 63 | 25,089 |


### Extension: original-ARR Q=0,1,2, ell=40..51

| Selected ell | Cases (all zero survivors) |
|---:|---:|
| 40 | 23,331 |
| 41 | 24,425 |
| 42 | 24,683 |
| 43 | 24,840 |
| 44 | 25,922 |
| 45 | 26,037 |
| 46 | 26,040 |
| 47 | 27,098 |
| 48 | 27,049 |
| 49 | 26,877 |
| 50 | 27,899 |
| 51 | 27,665 |


### New high-excess probe: original-ARR Q=3, ell=52..58

| Selected ell | Cases (all zero survivors) |
|---:|---:|
| 52 | 446,472 |
| 53 | 445,995 |
| 54 | 443,520 |
| 55 | 468,160 |
| 56 | 462,840 |
| 57 | 455,126 |
| 58 | 479,080 |


## Checks and original-target implication

The fixed genuine source upper bound is U=2^85+2^45. For every cone-admissible complete reset block with r initial exponent-one edges and ell following positive exponents of excess Q, define Y=X_{v+r}-1 and H_d=4 sum_{j<ell} 3^(ell-1-j) 2^(2j+sum_{i<j}d_i)(2^d_j-1). Genuine predecessors necessarily satisfy Y=-2 (mod 3^r), 3^ell Y=H_d+2^E V with E=2ell+Q and V=X_{v+r+ell}-1=2 (mod 4), and 0<Y<=floor(3^r U/2^r)-2. The program solves the resulting unique CRT class modulo 2^(E+2)*3^r; this modulus provably exceeds the Y upper bound throughout each preregistered domain (already at ell40,Q0,r17, E+r+2=99>86). All actual root/head and reset paths in the tested subtype satisfy these necessary tests, including seam-crossing blocks via lifted integer recurrence. Each word count is compared to binomial(ell+Q-1,Q), and all Q<=2 H values have an independent left-to-right expansion; Q3 first five and every 4096th word are additionally expanded. No sample or favorable independent witness selection is used for the main exhaustive CRT candidate search.

**Conditional fixed-row subtype consequence (code and mathematical audit pending):** If a hypothetical genuine original ARR-selected population has its common ell in 40..51, each actual selected packet has Q>=3; for ell in 52..58 each has Q>=4. The ell<=39, Q>=3 or Q>=4 high-excess, full fine-phase, S129 heads, shared reset paths and global seam remain open. Other selected or independently constructed populations were not substituted. No selected-mass upper bound below the compulsory (7781/5440000)W has been proved.

**Independent stopping-inventory check:** the same first command re-evaluated accepted FR02-R6 N(85-r, floor((3r+29-2ell)/5)) in all allowed renewal rows: ell59 sum **8,081,475** (18 rows; matches ELM03/08) and ell58 sum **11,071,526** (19 rows). The raw global source count cannot exclude ell58 by itself, and the new CRT subtype result must not be charged as a second mass budget without a joint transfer.

**Next discriminator:** independent review of the code, modulus/source bound and comprehensive cone, followed by a high-Q ell52..58 same-root/phase/whole-word/R5-image capacity or a documented actual integer-block escape within a declared weakened method. A zero finite subtype count alone is not full cycle exclusion.