# MINK14/02 E2 — fixed-test preregistration and empirical proposal

Identity: MINK14; owner token `MINK14-20261016-8b61d2ee8f204e76a993b467`.
Status: **preregistered before author fixture execution**. An exploratory empirical run is **NOT** authorized for execution by this author. Revision pins/observations are appended after publication/execution; earlier prerecord preserved.
Authority: CPR1/20 §§4,6 as refined by CPR1/21–22, CR14 AGENTS and shared contract.

## Mathematics and exact source

Use consecutive genuine odd-to-odd blocks with each exact valuation exponent `e >= 1`, source (x_i) odd, terminal (z_i) odd and
`2**N_i*z_i = 3**ell_i*x_i + B_i`. Each variable block uses its **full native** residue class modulo `2**(N_i+1)`; finite physical source, intermediate and endpoint bounds filter it. In all E2 cases precisely three block starts may vary and any other block starts/histories are fixed. Retain the **same ordinary-integer assignment** under (1) exact sum of terminals vs starts, (2) exact product of terminals vs starts, and (3) selected indexed joins `z_i = x_(i+1)`. Do not multiply coupled marginal counts.

For free block choices `x_i=a_i+2*2**N_i*k_i`, `z_i=b_i+2*3**ell_i*k_i`, eliminate the third index by the first-moment equation. Every pair checked counts toward the finite budget, whether or not it yields an admissible third integer. `D=2**n-3**u <= 0` is an analytic scalar-empty control, not a numeric nonfiring observation, since each block `z_i/x_i > 3**ell_i/2**N_i`.

An inclusion-minimal incompatible subset of selected joins is certified only after full finite enumeration of the **nonempty exact two-scalar** baseline, with a witness after each individual deletion. An interrupted/partial case cannot certify emptiness. A representative-to-representative edit is only **observed**, not minimum or a proof of inability to repair. AOP-R55–61 (especially R56, R57, R59, R60, R61), IAHS-R5–9 and LYRA16 §3 are the adopted comparisons; root selection, hard basin, genuine-cycle coverage and physical receiving PINs remain unproved.

## Predeclared fixtures (author, not empirical study)

Run only fixed correctness tests for native parity/valuation and affine residue, the genuine trivial `[2],[2],[2]` return, `D<=0` analytic control, saved OTTER14/27 Q27 scalar witnesses `(11,71,161)` and `(71,11,161)` on fixed original 27-position word, strict rational canonical cap, exact moment elimination, inclusion-minimal join-core deletion witnesses, and a one-pair truncation with partial marker. No discovery panel under author permission. Expected Q27: exact scalars true and several genuine original indexed joins false; changes of alternative free starts change selected masks. These controls are not a positive nontrivial cycle.

Source witness provenance: [OTTER14/27](../cr14/2026-10-13-cr14-OTTER14-27-work.md), blob `d4af4b575bde75e64f0dba491e99dd1054781ed7`, particularly §5 Q27 triples. Test code independently of any AOP-R59 factorization/classifier.

Intended author commands, from the matching `-02-files/` directory:

```sh
python3 -m py_compile mink_e2.py test_mink_e2.py
python3 -m unittest -v test_mink_e2.py
```

Record Python version, exit status and failures after actual execution. This prerecord is not a test-pass claim.

## Reviewed-only bounded empirical configurations for Codex

1. `e2-tiny.json`: all 27 ordered triples of 1-odd-step blocks with exponents {1,2,3}; every state and terminal in [1,63]. Fully finite independent-of-endpoint-divisibility regression target. Separate `D>0` from `D<=0`, and repeated/heterogeneous map strata. If scalar nontrivial baseline empties, do not infer a seam theorem.
2. `e2-q27-control.json`: selected already-published Q27 27-block source, exactly three free positions (1,3,5), original canonical strict phase upper caps, with 24 fixed actual positive integer histories; preserve both documented scalar survivors as *adverse controls*. It does not cover the hard basin and uses uniform terminal bound 700 (canonical terminal receiver cap not imposed).
3. `e2-stress-proposal.json` (**optional**, subject to review and aggregate allowance): LYRA's 1/2-odd-step, exponents {1,2,3}, state/terminal bound 255, deterministic enumeration; may terminate at 600,000 trial pairs or before five minutes. If partial, no global counts/cores.

Suggested Codex command for exactly **one reviewed and approved** config (replace paths), not executed here:

```sh
mkdir -p working_data/CPR1/e2-MINK14
screen -dmS cpr1-e2-mink14 /bin/zsh -lc 'ulimit -v 1048576; python3 -u docs/research/integer-admissibility/coordination/rounds/cr14/2026-10-16-cr14-MINK14-02-files/mink_e2.py --config docs/research/integer-admissibility/coordination/rounds/cr14/2026-10-16-cr14-MINK14-02-files/e2-tiny.json --output-dir working_data/CPR1/e2-MINK14 > working_data/CPR1/e2-MINK14/stdout.log 2>&1'
screen -ls
```

Scope/timing: same shared E2 five-minute producer allocation and ten-minute combined E1+E2 total, one process at a time; capped 2,048 roots, 2,048 steps/root and 2,000,000 total forward transitions, 1,000,000 pair trials, <=512-bit states, <=4096 exponent sum, <=1GiB memory (OS limit), <=256MiB output. Smaller config-specific caps control actual work. Do not run duplicated producers simply for availability. No installation, external job or Lean execution.

Expected output: `summary.json` checkpoint (source/config SHA, terminal status, pair/transition/case counts), `cases.jsonl` one exact stage census per word family/case, `survivors.jsonl` one reconstructible original-word/root/selected-seam record per exact scalar witness. On interruption retain flushed partial counts/witnesses and distinguish completed from partial cases. stdout supplies periodic checkpoints; unusual boundary exceptions must remain explicit, not asserted as zero survivors.

Adverse outcomes/routes: (a) empty native/physical or moment/scalar baseline is recorded at first empty stage, not a later seam collapse; (b) scalar integer survivors with three mismatched joins retain exact words/roots and a missing hard original receiving/selection gate; (c) minimal incompatible cores require complete exhaustion and removal witnesses; (d) lawful representative repair must recheck both scalars/native/physical caps and is not a proved minimal cost; (e) known R61/R59/R57 collapse is marked absorbed; (f) interruption/output/memory/time budget produces partial evidence only. Follow CPR1/21 outcome routing; no generic exclusion inferred.

## Execution receipt (append only after tests/review/Codex)

Pending: Python/version, exact published source/config blob IDs, author commands and their statuses, independent ROWAN04 actual-file verdict, Codex accepted configuration/series manifest, terminal counters. No empirical E2 run or independent semantic acceptance recorded.

## Author's actual fixed-test receipt — 2026-10-16 local date

- Preregistration was published before author fixtures in commit 89c90b16fa1c1e55c2144aa12a45bce28ae1f72e.
- Exact tested producer Git blob: c17c2bd98b6ba6600701d864cefe1946025c0d5e, SHA-256 a3d0af29b0946d2fb53f30da963a24e4655882b868f73c4837cb1856ee18c668. Test Git blob: 9e09dc40fe9f0ba384a6eb9a145c24b5a792dd93, SHA-256 6971dd6bf1ca0fbbf7dc3d86d208ac932350649ba597ea5c82bd30b6c9fac6ba.
- Environment Python 3.13.5, standard library. Actual Python 3.12 was not run.
- Executed: python3 -m py_compile mink_e2.py test_mink_e2.py — exit 0. python3 -m unittest -v test_mink_e2.py — exit 0, **13/13 PASS**, 1.158s, including one exact trivial-cycle CLI JSON/JSONL smoke.
- Direct fixed Q27 source replay: two OTTER14/27 saved scalar-equal positive integer vectors; same exact original caps, 17→20 true original indexed joins under the repeated-map source swap; no full Q27 or new family empirical panel performed.
- Fixed tests cover native complete-odd cylinders and affine moment weights, valuation parity, strict rational cap, D<=0 scalar control, trivial cycle, Q27 saved alternatives, join-component analytic count vs fixed brute, minimal-core deletion-witness API, subset/full-join preserving repair, partial pair limit, 2048-odd-transition-per-root ceiling, CLI output durability.
- Unexecuted: all three JSON empirical proposals (e2-tiny, e2-q27-control, e2-stress-proposal); no Codex screen session/operational manifest or empirical counts. No author independent review claimed.
- Work link: [MINK14/02](../cr14/2026-10-16-cr14-MINK14-02-work.md). Pending independent actual-file review and one E2 budget allocation, not a request to launch every proposed config.
