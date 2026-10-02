# BISON10/01 run register — TF/R0 R1

Preregistered 2026-10-02 13:05 -0700, before research-code execution.
Owner: BISON10. Authority: explicit maintainer invocation and CR10 r2 bounded connected-researcher tier. This is neither central E1 nor E2, and no external job, paid call or new dependency is authorized.

## Mathematical object and discriminator

Object: [B2 / TF-R0](results/trace-forest-r0.md), author proof pending independent review; [B3 diversity](results/pattern-diversity-r0.md) is analytic and will not be claimed from this run.

Test the centered CRT cylinder by exact physical replay. Then attempt two all-phase bounded local forests on one fixed legal parent and one common root, with no selected successor incidence and exact product-cost signs on opposite sides of the row demand. Candidate placement uses Decimal; acceptance, local branches, 3-freeness, strict same-root phase ceilings, mechanical root bound, node distinctness, total gap and product signs use exact integers.

**Explicit omissions:** exact product equality/J2, full-D parent-zero, cross-window phase identification, all R28 restrictions, a numerical external basin floor, minimality, neutral filters and source population. The finite parent is a deterministic implementation control; it is not asserted to have B3's asymptotic diversity.

## Fixed domain and deterministic inputs

1. Micro cylinder controls on rows `(n,u)=(8,5),(65,41),(485,306)`, depths `k=1,2,3`, beta=1, every phase. For each row set height one at even-indexed eligible phases `t in 1..u-1` with `a[t-1]=1`, zero elsewhere. Pick the first progression representative above 1,000,000. These controls do not impose the cycle ceiling. At phase zero/depth one, shift the valid anchor by 2 and require physical replay to reject it.
2. Main forest attempt only on `(n,u)=(24727,15601)`, `k=1`, beta=1, the same deterministic parent rule. Fix one root to the nearest exact centered progression representative to `A/(3 log Lambda)`, with `A=sum 2^(-L_t-[tz]_u/u)`. Decimal precision is 60 digits. Candidate band width is `root*(2^(1/u)-1)/7`. Minus nonroot anchors use `[c_t root-w,c_t root-w/2]`; plus anchors use `[c_t root+w/2,c_t root+w]`. At each phase choose the first exact progression point whose replay obeys all declared predicates and avoids all previous local nodes. Root remains identical in both assignments.

No alternative row, depth, height template, root search or band scan is authorized by this record. An empty band or collision-saturated band is a failed construction in that declared band, not nonexistence of a forest or a counterexample to an eventual theorem.

## Code, environment and limits

Code: `code/trace_forest.py`, SHA-256 of the preregistered local bytes:
`2e8c46d83e3e5a5d770b034639a1f994fb79403ddf4bf20579d6b87448efff59`.
The code is to be published and its blob verified before execution. Only syntax compilation, file writing and hashing preceded this register; no research function has been executed.

One CPU process; standard-library Python only; isolated `python3 -S`; no network or installations. Maximum 100,000 candidate/local-window evaluations, including final replay evaluations, and 600,000 deterministic local-node arithmetic operations. The latter are operations inside an evaluated candidate, not additional search nodes. Maximum depth 3 for micro controls and 1 for the main parent. Wall guard 40 seconds in code, external timeout 45 seconds, CPU limit 40 seconds, address-space ceiling 512 MiB. Respect any tighter host limit. Do not silently split, resume or expand the search after a cap.

Command from this files directory:

```sh
ulimit -v 524288
ulimit -t 40
timeout 45s python3 -S code/trace_forest.py --output results/r1
```

Local working directory: `/mnt/data/bison10-session/files`.
The runnable code carries the fixed panel rather than arbitrary size arguments.

## Checkpoints, artifacts and outcome routing

Atomic JSON checkpoints after micro controls, every 1,024 accepted main anchors, each band failure, each forest completion and final termination. Counters include replay work. On a cap preserve the last checkpoint and report incomplete, not exhaustive.

Expected portable record: `results/r1/r1.json`, containing exact row parameters, root, phase/template recipe, counters, checks, product-comparison signs, sample anchors and SHA-256 of each complete anchor list. Exact product signs use products of forced successors versus products of anchors; no floating-point sign decision. Root/ceiling checks use integer cross multiplication or exact strict integer floors.

The full anchor arrays will also be saved locally as `results/r1/full-anchors-local.json`. Unless separately transferred, these are local-only evidence, not claimed as a repository artifact. The deterministic code reconstructs the arrays from the fixed inputs and validates their hashes; any review needing their bytes must use reconstruction or the transferred full artifact. Compact evidence alone is supporting candidate evidence, not independent verification.

- All checks pass: retain the exact scoped escape and reproduction instructions; continue the missing-coupling analysis, without calling the object a J2 witness or cycle.
- Micro failure or exact predicate failure: preserve the smallest bad row/phase and implementation error; correct the proof/model or code before any newly authorized execution.
- Main band failure: retain exact phase, interval, modulus, residue and rejection counts; distinguish finite bandwidth failure from the asymptotic B2 theorem.
- Cap/interruption: preserve counts and frontier; no absence claim or automatic enlarged run.

## Pre-run source/request check

Latest board read: blob `73c3d67e9ad2f6ebefaaba462dbaa956222e87e6`. IBEX10/02 M4, blob `9b81d6247617665dd4c6d3e4368f25a99731e47c`, announces a height-one exclusion in the different regime `epsilon >= u^(-a)`, fixed `a<log_2(3)-1`. That is not TF/R0's `log Lambda <=1/u` asymptotic regime. No acceptance or novelty claim for IBEX's candidate is inferred from this comparison. FALC10/PUMA10 still have no new linked claim in this board snapshot; B2's precise review request remains pending.

## Execution record

Not yet executed at preregistration. Append exact outcome and code/publication receipts after the bounded attempt; do not rewrite failed history.
