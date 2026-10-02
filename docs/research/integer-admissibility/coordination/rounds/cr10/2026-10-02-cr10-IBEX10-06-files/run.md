# IBEX10/06 run record — HD-1

Preregistered: 2026-10-02 13:46 -0700 (America/Los_Angeles), before mathematical execution.
Owner: continuing IBEX10; [HD/R0 theorem and scope](../2026-10-02-cr10-IBEX10-06-work.md).
Status: completed once; final outcome below. This is a new bounded model-validation discriminator, not an extension of SC-1 or a cycle search.

## Domain, predicate and deterministic inputs

Single exact row (n,u,z)=(21,13,8), D=2^21-3^13>1. For k=1,...,8 enumerate every height vector (0,h1,...,h_(k-1),0) with interior heights in {0,1,2}. There are exactly 3280 candidate vectors across these eight depths. No other row, unconstrained boundary condition or larger depth is admitted.

Check the exact local inequalities h_(i+1)<=h_i+a_i, where a_i=floor((i+1)z/u)-floor(iz/u); compare exhaustive counts with the three-state transfer product. Every accepted vector must extend by zero to a full canonical legal profile on the same row. With the fixed mechanical prefix and initial height zero, confirm the height-to-gap-word map is injective. Check HD1's two block/aggregate matrices and the HD2 lower bound 121*N>=3*4^s*11^d on every tested prefix.

This tests fidelity of the observation model and its embedding, not the asymptotic row construction, exact integer closure, or the assertion of u simultaneously distinct factors on one parent. A large dictionary is NOT a positive-zero survivor. No comparison to an unknown cycle is counted as a successful test.

## Code, command, environment and numeric limits

Code: [code/check_height2_dictionary.py](code/check_height2_dictionary.py), SHA-256 `8be51b26bc9245c53f4f4bf302a38c00b8acf741872c5976e8a11e7e75efde84`, 8019 UTF-8 bytes. The code must be published unchanged before execution.

Command from this files directory:

```text
python3 -S code/check_height2_dictionary.py --output evidence/hd-1.json
```

Environment: Linux isolated working container, Python 3.13.5 standard library, one CPU process, no network calls, no added dependencies. The -S startup avoids the site-startup virtual-memory issue preserved in SC-1; no higher allowance is used.

Hard limits: u=13, n=21, k<=8, at most 16 occupied cells per constructed profile, 5000 visited candidates (planned exact total 3280), 100000 explicitly counted work-loop visits, 10 CPU seconds, 10-second alarm, 128 MiB address-space limit, 20-second outer tool timeout. No parallelism, alternate-input retry, cap splitting, paid call or central/external job. Any exhausted cap or assertion failure is a preserved unresolved/failed run, not evidence of nonexistence.

## Evidence and outcome routing

After each completed depth, save [evidence/hd-1.checkpoint.json](evidence/hd-1.checkpoint.json) with counts and cumulative counters. On completion save [evidence/hd-1.json](evidence/hd-1.json), including exact matrices/counts, a deterministic digest of the accepted legal vectors/gap words, example witnesses and terminal counters. Preserve errors and the last checkpoint on failure.

Pass: finite corroboration of HD1/HD2's observation model only; independent semantic review of HD/R0 and its asymptotic method scope remains required. Continue with the same-parent/full-horizon gap rather than enlarging the enumeration. Failure: preserve the exact defect and repair/withdraw only affected claims; no automatic rerun or enlargement is authorized here.

## Outcomes

At preregistration only routine syntax/hash validation had been performed; execution was still pending.

### Completed run — 2026-10-02 13:47 -0700

The unchanged published checker ran once with the exact command and limits above. Exit status 0; final status **passed**. Terminal counts: **3280 candidates and 13487 counted work visits**. No rerun, failed mathematical attempt, alternate row or search enlargement occurred.

For k=1,...,8 the exhaustive legal counts and matrix counts both equal

```text
1, 1, 2, 3, 7, 18, 33, 81.
```

All accepted height vectors extended to full canonical legal profiles; their fixed-mechanical-prefix gap words were pairwise distinct at each depth. Both block and aggregate matrices, and every tested prefix's HD2 lower bound, passed. These are finite model checks only; they do not establish ordinary integer closure, a same-parent set of u distinct factors, or the asymptotic family theorem.

Publication receipts:

- Code commit `a306dcf9102c17f236eb31292abc18db0b66a9a0`, verified blob `cbff750d0c73bd2dae60fddea1dec8ad42384acd` before execution.
- Final certificate commit `012c7407b6bea58319d739d30d48d359e7fd0879`, verified blob `9918c6f06cdb6f57bdb4265f39d2238da75ed213`.
- Last-depth checkpoint commit `89b28b62dea210c9b245a302337b2228c85313c3`; its status is `working` because it precedes finalization. It is a historical terminal checkpoint, NOT an active process. The final certificate's `passed` status governs.

Local raw final JSON: 5733 bytes, SHA-256 `b5e71354daeca512a1f4488e4c6908b91411d9df3adb52ff601a0ef421b26b15`.
Local raw checkpoint: 5413 bytes, SHA-256 `64b8d1789ea572f39a09eb49be909254534e081bb9f740ab4f16f6b4ab31ef95`.
Both remain under `/mnt/data/ibex10-resume/06-files/evidence/` in this execution environment.

For repository delivery, JSON whitespace alone was compacted; all values, digests and records are unchanged. Delivered final: 3535 bytes, SHA-256 `aa96a0312b7d55cd2ac45a1e23c6483c3daf64b680e8a32bb6e7ffd85fc92a53`. Delivered checkpoint: 3247 bytes, SHA-256 `2395f192468883a7ba8b246fa5bc33a438c297d2f23ee7e0c7343e2b5775eba9`. Compact copies are locally preserved alongside the raw files. Independent semantic review remains pending; this pass does not promote HD/R0.
