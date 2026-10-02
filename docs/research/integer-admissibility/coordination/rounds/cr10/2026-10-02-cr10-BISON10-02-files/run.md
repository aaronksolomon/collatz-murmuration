# BISON10 R2 — Fixed R1 cube versus exact product

Preregistered 2026-10-02 before execution; the creation commit timestamp is the authoritative clock. Owner: continuing BISON10. Authority: CR10 r2 connected-researcher portable tier. One bounded supporting calculation, no central run, paid service, new dependency or network.

## Exact question and mathematical interpretation

Use only the two completed R1 anchor arrays from [BISON10 R1](../../2026-10-02-cr10-BISON10-01-files/run.md). At each nonroot phase choose either its minus or plus anchor, independently; the common root remains fixed. This defines one finite binary-choice cube inside the fixed legal scaffold, not a search over new rows, roots, windows or trajectory depths.

For each prime p dividing the common root or its forced successor, put

```math
d_t^\pm(p)=\nu_p(f(x_t^\pm))-\nu_p(x_t^\pm),\qquad
A_p=\sum_t\min(d_t^-,d_t^+),\quad B_p=\sum_t\max(d_t^-,d_t^+).
```

Exact product equality requires the selected total valuation to be zero at every prime. If `0` is outside any `[A_p,B_p]`, every mixed selection is rejected, even before imposing cross-window collision constraints. If all tested intervals contain zero, report only nonrejection of this prime-box relaxation. It is not an exact simultaneous valuation solution, a valid collision-free mixture, J2, or a cycle.

This is a different discriminator from R1's trace construction. There is no enlarged R1 panel or repeated forest search. It tests one omitted condition on a fixed delivered finite cube, and cannot establish feasibility or rejection outside that cube.

## Deterministic input and code

Input: `/mnt/data/bison10-session/files/results/r1/full-anchors-local.json`, 468066 bytes, SHA-256 `7ef43976fef4f9418defa3b395e38a8b7d7cb1fc54f167af3f571c2f15d5c960`. This is a local/conversation attachment, not a claimed GitHub file. The published R1 code can regenerate it; no regeneration is part of R2.

Exactly two 15601-entry arrays, root 171816095, row `(n,u,z)=(24727,15601,9126)`, R1's same deterministic eligible-phase height rule. Factor only the common root and its exact forced successor by elementary trial division. Evaluate only their prime union across the fixed arrays. No adaptive choice of additional primes or anchors is authorized.

Code: `code/product_cube.py`, SHA-256 `fc865963da806e37597c9cb9a51b02f659fd9b8ef862cad66c24b1b0193bc14e`, expected Git blob `2da482732d04d334f339e9bfb4e50886a927b1ad`. Publish and verify the blob before execution. Before this preregistration only source writing, syntax compilation and hashing occurred; no research function was executed.

Pure arithmetic controls: the fixed product permutation `(5,7)->(7,5)` must have zero total valuations; a denominator factor 5 unavoidable in the one-phase choices `5->7` and `5->11` must reject. They are arithmetic test fixtures, not Collatz trajectories.

## Work and host ceilings

One CPU process, isolated standard-library Python, no installations/network. At most 65000 prime-valuation scalar records; the fixed preliminary array validation visits exactly 31202 supplied integers, so these two input-record passes total at most 96202, below 100000. No binary selection is enumerated. Reconstructing the fixed phase labels and trial factoring the two fixed integers are deterministic arithmetic, not additional candidate branches.

At most 5000000 instrumented divisibility operations, internal wall cap 10 seconds, CPU cap 10 seconds, external timeout 15 seconds, 256 MiB address-space ceiling. Maximum trajectory depth remains one. Respect any tighter host limit; do not silently split or expand after a failure.

Local command, after remote code verification:

```sh
ulimit -v 262144
ulimit -t 10
timeout 15s python3 -S /mnt/data/bison10-session/r2/code/product_cube.py \
  --input /mnt/data/bison10-session/files/results/r1/full-anchors-local.json \
  --output /mnt/data/bison10-session/r2/results/r2.json
```

## Checkpoint and delivery contract

Atomic checkpoints every 1024 processed phases, plus final JSON on normal termination or handled error. Preserve any incomplete output and exact stop reason; a cap is not a mathematical rejection. Report interval endpoints, factorization, tested primes, both pure-selection valuations, counters and controls in `results/r2.json`. The full assignments are the pinned existing R1 input, not an invented new witness.

Outcome routing: an excluding prime supplies an exact finite cube obstruction and identifies the first failed product premise; a surviving box leaves simultaneous exact product unresolved and requires a stronger discrete argument, not a larger row scan. Either result feeds the return checkpoint with exact scope. Independent review remains necessary; the author run does not provide it.

Latest relevant request cutoff: board blob `8afc392d04a0b8cc35f675d370fa25f329f136a7`; FALC10/01 read at `a98fcfb9e10209bdb051626893f8266ef11c00ed`. Its exact connected-block conditioning and open-seam boundary are compatible with this test; no extra prior is silently counted as passed.

## Execution receipt

Not executed at preregistration. Preserve this record and append outcome separately after the one bounded attempt.
