# KITE13/10 prerecord: exact finite automaton for the phase-residue connector

- Active identity KITE13, 2026-10-09, token KITE13-20261009-F5T9Q2R7M4J8.
- Target domain is the ONE cycle-facing finite row (n,u,z)=(65,41,24), automatic a=1, binary exponent words e in {1,2}, canonical legal H_t in {0,1,2}, H_0=H_u=0. The row is only a calibration, not an actual large-cycle theorem.
- Compute ordinary mechanical scale M and r=min{r:3^r>=4M}; here the observed probe gave r=8, q=3^r=6561.
- For each cyclic past r-bit block b_{t-r}..b_{t-1}, compute the exact backward ternary necessary state residue for a genuinely integer cyclic orbit, and reject if the *least positive* representative is not strictly below 2^(H_t+1) M at H_t<=1.
- **All-word enumeration by deterministic finite-state dynamic programming**, NOT random sampling: initial memory is the last r binary letters (<=2^8 choices). For each initial memory propagate (t,H,memory), with legal b_t in{0,1} and updated H'=H+c_t-b_t. Filter state-residue/height before each step; terminal condition H_u=0 and memory_u=initial memory makes cyclic past windows consistent. Count paths exactly; preserve a witness if nonzero.
- Command: python3 /mnt/data/kite13_phase_automaton.py, mirrored as KITE13-10-files/phase_automaton.py; Python standard library integers, no network/installation.
- Limits: 256 initial memories × 41 time steps × 3 heights × 256 memories ×2 edges, <=17 million transitions; abort if exceeded. No middle Collatz trajectory or integer endpoint computation.
- Output exact survivor count, total considered profiles, first survivor if any, and the first failed-at-phase example. If no survivors, this excludes only the declared binary-height-two class on this one small row, not generic cycles. If survivors exist, identify the unmet next predicate and do not generalize 217/217 sample rejection.
- This is a test of a **same-word** connector, not an independent second closing equation. Strongest known precursor: XRS-R30a single-root suffix CRT, TRA-S135 state cap, TRA-S136 factor injection. No external novelty claimed.

## Results

Pending exact DP run.

## Completed exact automaton result

Source: [phase_automaton.py](phase_automaton.py), reproduced in Python 3.13.5, exact standard-library integers; no network, install or paid resource.

At `(n,u,z)=(65,41,24)`:
- `D=420491770248316829`; mechanical `M=364625035073295549935/420491770248316829` (about 867.14).
- `r=8`, `3^r=6561>=4M`, memory alphabet 2^8=256; 3 legal height states.
- Exactly **1,024,696,597** rooted complete binary height<=2 legal profiles before the ternary/height gate (independently recomputed by ordinary 3-height suffix path DP).
- Exactly **zero** closed height/memory paths after the necessary low-height phase-residue predicate at every phase; the filtered dynamic program visited **8793** state entries in total, including all initial past-memory masks.
- Terminal memory equality is essential: initial last-8-bit seed must equal the actual last-8-bit suffix of the produced length-41 word, ensuring all cyclic past residues are grounded in **that same word**. H_0=H_u=0 enforces exact quotient weight 24, not a separately selected weight.
- No positive genuine integer cycle is in the filtered set on this row and binary-height-two class, since actual states must satisfy both the backward ternary congruence and TRA-S135 at each phase. This is a **finite exact row/class exclusion certificate**, *not* a generic cycle exclusion or exclusion of the whole row if alphabets/heights are unrestricted.

**Crucial method/reconstruction limit:** since root H_0=0 has the necessary bound X_0<2M≈1734.3, already `3^8=6561>2M` uniquely pins the possible integer root from the last eight exponent letters. The automaton therefore operates in a root-reconstructive regime (XRS-R30a), even though its local transition tables are finite. Do **not** claim this as a new lossy target-rejection mechanism or as an all-scale bound; the earlier 217/217 sample result is subsumed by this exact finite certificate.

**Transfer debt:** for generic cycle exclusion a theorem would need to force a cycle's actual word into the bounded-height/binary class, or prove the corresponding state/residue automaton has no closed path uniformly across all admissible rows and larger alphabets/heights. Neither was proved here. For large u, a bounded-height full-state decoder can be finite-state with O(log n) memory using CC-R11's polynomial mechanical bound, but decoding actual integer states at the physical window is precisely the existing reconstruction pole. Next research should broaden to a genuinely lossy same-word selection or formal method limit rather than counting more easily excluded small words.
