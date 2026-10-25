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


## Outcome — complete bounded execution, author validation only

The fixed experiment ran **once** with command python3 -S -u spacing_diagnostic.py, Python3.13.5, one CPU, a30-second alarm and256MiB virtual-memory limit. It reconstructed **47,327** prefix nodes and **2,077** terminal leaves. The canonical leaf-stream SHA-256 was unchanged at 5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8. The complete inverse-address domain has11,242 entrances, of which11,172 first contract by64 and70 remain at horizon64; their spacing48 matches the independent /06 receipt. No integer trajectory was generated.

Additional scalar/membership operations: **543,116**, under5million. Exact incremental pair counts were independently recounted directly at horizons0,12,20,28,36,48,64; all agreed. New program outputs totaled **50,053 bytes** before append-only logging. Executable elapsed time about**0.1213s**, peak resident**18,520KiB**. No mathematical failure or resource-limit change occurred. Python source compilation was a non-research syntax check before execution; no additional cover reconstruction was selected.

**Result:** branch-pair count first becomes zero at horizon**61**, also the first horizon ambient minimum spacing exceeds24. At horizon60 the eligible population is88, with exactly two branch gap24 pairs: (34279,34303) and(64231,64255). Five entrances lose eligibility at61, including respectively34303 and64231; both lose on their first coefficient contraction(61,38), with actual states20098 and37630, and both descend. Eligible population83 and ambient spacing48 at61. The size-conditioned thinning expected pair count at61 is2.42099, compared with zero observed; this is descriptive rather than a stochastic Collatz claim.

All six gap-specific first-zero horizons: d4→45, d8→40, d12→58, d16→51, d20→31, d24→61. The entire65-row table and exact first-contraction words are preserved, with necessary original branch cap m<=68028 tracked separately from ambient minimum spacing.

**Exact executed local output fingerprints:**
- spacing_diagnostic.py SHA-256 f3e2d1aa66c812796b9b87e267978fe8efa9b8fc6b5baa2b0d180e433ddaf68d
- spacing.json SHA-256 0b6f51e81bc46c2732512a2ae542499b5a5d31934996a53184813a94910e0769
- Executed-original spacing-table.md SHA-256 6f3bda52322890342869d4c7ef009babec85093e9d8f3392d12a49204076368f. The **repository display table** was reformatted for readability and is not claimed byte-identical.
- Source plus exact outputs, author validation and log preserved in downloadable ONYX1_07_evidence.zip, SHA-256 4685997b1e75ee737cd4fb77d4d736c1a668161a8ad96aa45eaf0bb2a321e535. The repository includes the full65-row presentation, read-only reproduction code and terminal summaries/witnesses, not the raw44KiB executed JSON.

**Review:** /06 E64 baseline independently verified by AGATE; /07 horizon-evolution diagnostic was checked by ONYX only. A peer can inspect the arithmetic and reproduce the exact leaf digest, but no outside signature is inferred from this run.

**Disposition:** completed selected finite diagnostic; no additional branch exclusion beyond accepted /06, no new row-scale spacing theorem, no census or deeper history. ONYX1/07 research report and board return identify a possible future analytic paired-congruence question; it is not authorized for automatic expansion.
