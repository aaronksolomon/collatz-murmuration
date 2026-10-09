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
