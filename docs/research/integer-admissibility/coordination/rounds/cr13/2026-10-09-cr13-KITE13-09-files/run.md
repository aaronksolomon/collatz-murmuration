# KITE13/09 prerecord — phase-indexed ternary residue-placement connector

- **Identity:** KITE13, resumed and active, 2026-10-09 America/Los_Angeles, immutable token `KITE13-20261009-F5T9Q2R7M4J8`.
- **Scientific target:** one genuine least-period positive odd Collatz cycle at a canonical legal root, whose SAME word e obeys both backward-`3^r` integer-state residue and TRA-S135 phase-specific bound `0<X_t<2^(H_t+1)M`. Test whether the conjunction removes configurations that pass IAQH-R4 full factor-injection requirement and cannot be rejected by its factor count alone. Do not claim this is a novel source-independent obstruction; compare XRS-R30a and TRA-S135/136.
- **Domain:** exact fixed cycle-facing coprime rows `(u,n,k)=(41,65,24)` and `(306,485,179)`, automatic a=1,R=1, full D; **calibrations only**, not within actual large-cycle basin. All numerators, determinants, ceilings and residues computed by integer fractions (no float target decisions).
- **Generator:** deterministic RNG seed 20261009. From exact backward-DP completion counts, sample at most 2000 complete binary height<=2 canonical FIFO profiles for u=41 and at most 150 for u=306; uniform on each finite legal sample space via weighted choices; H0=Hu=0, output b_t in {0,1}, weight k. No search across all cycles, no unbounded enumeration.
- **Necessary predicate:** for each sample compute `M=rho_mech/D`, `s_h=min{s:3^s>=2^(h+1) M}`, and test `u` distinct cyclic past binary factors at the **max** h=2 depth `s_2` (this suffices for all lower depths only as their required s_h are <=s_2; record distinction). For each phase t, `r=min{r:3^r>=4M}` and `R_t=2^{-sum(e_{t-r},...,e_{t-1})} rho(past_r) mod 3^r`. Check whether the least positive integer in that residue class is strictly BELOW `2^(H_t+1)M`, restricting the decisive proper filter to H_t<=1. The residue condition is required for an *actual integer cycle* but **not** for a legal rational word.
- **Command/environment:** Python 3 `/mnt/data/kite13_residue_placement.py` (source mirrored in matching owned files folder) using `fractions.Fraction`, `random.Random` and integer modular inverses only, no network/packages/installation/GPU.
- **Limits:** <=2150 profiles, <=306 phases/word, <=max 40 past symbols/residue, <=10^7 arithmetic update steps; print summary plus first complete factor-diverse but residue-failing witness, plus first survivor if any. Abort if numerical constraints exceeded.
- **Evidence/discriminator:** real same-H factor/phase attachment, factor-rich witness explicitly named, first failure phase t/r/height/exact residue and bound, and whether any profile passes both. A positive sample would refute a claim that the new sieve is automatic; a failed sample does not prove generic impossibility. Assess strongest prior XRS-R30a (boundary jet) and TRA-S135, and whether predicate crosses root reconstruction.
- **Scope:** tiny finite panels do not transfer to enormous critical rows or prime D; only a universal same-profile theorem plus a rowwise coverage proof would yield exclusion. No finite frequency is a cycle likelihood.
- **Status:** preregistered before computation.

## Results

Pending.

## Registered correction and additional gate, BEFORE second execution

**Correction to the preflight wording:** distinct cyclic factors at the largest depth s_2 **do not imply** distinct factors at smaller depths s_1 or s_0; lower-height states require their own injection tests among the corresponding low-height population. The first run therefore checked *all-phase maximum-depth diversity* only. Any label "full R4" on that first result is provisional and must be narrowed until the additional tests pass.

Second exact check, using the SAME deterministic seed, row list, sampled legal words, and limits (no added trials): compute `s_h=min{s:3^s>=2^(h+1)M}` independently for h=0,1,2. A word passes the **entire low-height factor-injection package** iff for EACH h in {0,1,2}, all cyclic length-s_h past factors at phases with H_t<=h are distinct. Record for each row: all-phase s2 distinct count, three-height-package passing count, packet-pass profiles rejected by the previously preregistered height<=1 ternary residue-placement predicate, and one exact same-word first-failure witness. The suffix modular residue formula, state cap and sample budget remain unchanged.

Use a separate local `/mnt/data/kite13_residue_placement_levels.py` derived from the owned fixed-seed generator, and mirror it to `KITE13-09-files/placement_levels.py`. Any absence of a packet-qualified word is an inconclusive small-panel outcome, not a claim that the sieve is independent of full factor injection. No new runtime authority is requested.
