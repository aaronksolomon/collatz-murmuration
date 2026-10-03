# LYNX10 CW-1 preregistration

Date: 2026-10-03, America/Los_Angeles. Owner LYNX10.
Active authority: CR10 wave4/r0 maintainer resume.
Targets: [OA/R0](../2026-10-03-cr10-LYNX10-10-prop.md) and [CW/R0](../2026-10-03-cr10-LYNX10-11-work.md).
Status: **registered, not yet executed**. One connected-agent, single-process standard-library diagnostic; no central run or external service.

## Question and competing mechanisms

Test exact algebra and witness consistency, not the existence of a hypothetical cycle. Distinguish:

1. a genuine nonempty connected integer arc family whose endpoint-gcd demands are all source-step-absorbed;
2. the SAME prescribed block pattern realized by a different complete integer witness with nonabsorbed gcds;
3. candidate rejection or forced gcd content caused by independently supplied source/endpoint windows, rather than a change in word or a separate prime witness.

The generic proofs are the deliverable. Fixed inputs are diagnostics only and do not substitute a row census or FR01 fixed-row target.

## Frozen inputs and predicates

### A. Complete small odd words

Exactly 39 exponent words: all elements of `{1,2,3}^ell`, for `ell=1,2,3`. For each compute its affine numerator C, physical exponent E and odd-terminal cylinder c modulo Q=2^(E+1). The bounds are E<=9, C<=97 and Q<=1024.

For each word visit exactly the C sources c+Qt, 0<=t<C, which lie in one full cylinder period [1,QC]. Replay the actual odd map and check every prescribed 2-adic exponent, positivity, oddness, endpoint-gcd identity and OA2 prefix-absorption equivalence using rational factors rather than floating logarithms.

Check CW3's exact gcd-class counts against these same ordinary-integer candidates in four fixed windows: the full period; the middle interval [max(1,floor(QC/5)),floor(4QC/5)]; the full source interval with the endpoint interval shortened by one at both extremes; and [1,c-1], an empty-before-cylinder control. Empty endpoint/source intervals remain explicit. No new source, word or endpoint window will be substituted.

The full-period exact counts must also equal phi(C/d), d|C. This is a formula/checker test, not a claim that a cycle occupies that inventory.

### B. One connected witness for every repeated-block control

Base exponents (1,2,1,2,2), numerator C=319. Repeat r in {1,2,4,8}; prescribe block endpoint gcd d in {1,11,29,319}. Exactly 16 complete witnesses are constructed from the full repeated-word cylinder plus y=d modulo319.

Replay every intermediate actual odd state on ONE trajectory for each (r,d). Check that all r block gcds equal d, that all blocks use the prescribed word, that block boundaries strictly decrease, and that the endpoint is greater than two. Preserve the mechanical-entry omission y>319/13 and y=379 modulo512. These are open actual paths, never positive-zero parents or cycles. Total physical exponent is at most64; the largest odd-word length is40. No factorization of a large repeated numerator is used.

## Limits, environment and command

Python 3.13.5 on Linux, one CPU process, standard library only, no installations/network/paid calls. Use isolated site-free startup `python -S`. Explicit caps: 30,000 metered visits, 30 seconds wall/CPU, 256 MiB address-space limit, actual state bit length128, final output1 MiB. The host call timeout is45 seconds. No automatic retry, larger panel or cap-splitting.

Each integer candidate, replayed odd step, prefix comparison, window-membership visit, divisor-count comparison and repeated witness contributes to the metered counter as specified by the preserved code. Deterministic arithmetic inside a visit is bounded by the small input exponents/divisors above. No unmetered search tree exists.

Code path: `code/check_arc_transfer.py`.
Source SHA-256 before publication/execution: `c1e86f026b5b2b6e11a58db7c3887eb2eb6a5795f185c81e80db51496b69b21d`.
Expected Git blob: `282be808c28f20c87180b697409e1b1e1a0cfd76`.

Repository-relative command:

```text
python -S docs/research/integer-admissibility/coordination/rounds/cr10/2026-10-03-cr10-LYNX10-11-files/code/check_arc_transfer.py --output /mnt/data/lynx10_cw1/evidence/arc-transfer.json
```

The host has no repository mount. Execute the byte-identical source at `/mnt/data/lynx10_cw1/code/check_arc_transfer.py` after its remote code blob has been checked. Local preparation/hashing has not run the mathematical code.

## Checkpoints and outcome routing

Checkpoint after each completed small template and each repeated witness. Stop on the first failed assertion or resource cap, preserving last candidate and counters. Final evidence records all39 template summaries, the16 connected boundary witnesses, windows, gcd counts, scope, environment and source hash. Checkpoint stays local unless needed for an incomplete outcome.

- Licensed assertion failure: preserve the exact word/source and correct the affected claim before uptake.
- Completed diagnostic: implementation/adversarial evidence only; independent semantic review still required.
- Empty window: exact window miss, not absence of an actual cycle.
- Open same-word controls: retain both closure and mechanical-entry omissions; do not charge them to RBN-R14's cycle budget.
- Resource cap: unresolved diagnostic, not mathematical rejection.

No actual positive cycle, original-parent word population N, generic inequality N>N_small, or same-cycle overlap realization is claimed by this run. CW4's all-row coverage remains a proof obligation even if every check passes.
