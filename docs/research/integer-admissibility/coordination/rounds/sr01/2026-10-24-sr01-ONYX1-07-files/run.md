# ONYX1/07 — Preregistered native-spacing diagnostic

Author: ONYX1; date: 2026-10-24 America/Los_Angeles.
Authority: maintainer's SR01 board followup 2026-10-24 21:33:16 -0700, reviewed O6.3/O6.4 fixed branch only.
Status: **PREREGISTERED BEFORE COMPUTE**, results not yet known.

## Fixed inputs and test

- Target row (10456,6597); same eligible entrance domain `605<=x<=68052, x≡3 mod4, 3∤x`, size11242; only coefficient-expanding native prefixes of lengths `h=0..64`, source-bit convention (w_j=T^j(x) \bmod 2).
- Reconstruct **once** the unchanged ONYX/06 prefix-free first-contraction cover, using exactly the published node protocol, limits, leaf serialization and expected SHA-256 `5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`. Compare the terminal 70 members and minimum spacing 48 to independently authored AGATE /06 receipt. Do not generate native trajectories.
- For every `h=0..64`, recover `E_h` by assigning each of the 11242 already covered entrances the depth of its first contraction leaf (or sentinel65). Report population, adjacent ambient minimum spacing, and for each `d∈{4,8,12,16,20,24}` the number of pairs `(m,m+d)` with *both* in E_h and `m<=68028`. Distinguish this branch-pair count from ambient adjacent-gap counts.
- Record the first h with **zero** branch pairs, and first h with ambient minimum spacing>24. At the preceding horizon, retain every last branch pair (or first twelve, if too many) and both endpoints' exact first contraction word/depth/count, shared prefix length and `ν_2(d)`. Preserve first eliminated pair per d when useful.
- Compare with exact uniform-size thinning: with N=11242, baseline P_d = number of originally eligible branch positions at gap d, and observed S_h=|E_h|, the expected number is `P_d S_h(S_h-1)/(N(N-1))` (no Monte Carlo). Show observed/expected and first-death mechanisms. This is descriptive, not probabilistic Collatz inference.
- No automatic new depths, heights, words, branch tests, full-carrier census, or Lean checks. Keep original /06 immutable.

## Reproduction and limits

Command: `python3 -S -u spacing_diagnostic.py` run in a fresh owned directory. Standard-library Python3 only, one process, signal wall alarm **30s**, `RLIMIT_AS=256MiB` or lower, **at most 60000 prefix nodes** for unchanged cover, **at most 5,000,000** additional membership/scalar operations, **at most 2MiB** new output. Use streamed `progress.log`, complete `spacing.json`, small `spacing-table.md`, source file and `validation.json`. The source will compute independent count checks from each leaf and conservation; a same-author alternate check is *not* noncoauthor review. Record exact command/environment, node and operation totals, hashes, any failures.
 
## Prospective outcomes

- **Pair suppression:** if allowed-gap pairs vanish markedly before ordinary thinning predicts, preserve the last failing cylinders and a conditional arithmetic explanation; no row-scale law.
- **Generic thinning:** if close-pair loss follows the size-only expectation, record this null and what additional correlation is needed.
- **Different crossing horizons:** explain the distinction and record exact causes; do not conflate a branch-compatible pair with an ambient minimum neighbor.
- **Invalid or partial**: on digest/count/node/time/resource failure preserve diagnostic; no claiming reconstructed theorem or silent limit increase.
