# RABT1 CR-02 rise-coverage audit

Owner: `cr02/RABT1/01`. Shared model: `CR02-R0`, freeze commit `76a9d49d71cefe1cbd4a37b30a2c19ca5bd34c2a`. Status: complete; independent reproduction pending. The preregistration below was committed before execution as `565a048c9796dd320101c63bbf0f788cce22cab8`.

## Frozen domain and predicates

This is an exact finite audit of [rise-coverage.md](results/rise-coverage.md), not a cycle search or a strengthened-carrier feasibility census.

1. Enumerate every canonical legal bridge on every positive coprime core row with `5 <= n <= 14`. Use the complete one-position deadline characterization, not sampled profiles. For every anchor set containing `0,1,u-1` plus at most two other phases, compare the least rise attainable at each possible extra height against RC.2 and the mechanical capacity conditions. Check RC.3 containment, saturation monotonicity and the all-rise record construction/coverage for every enumerated profile.
2. Verify exactly the three displayed `(21,13)` profiles, common record of the first two, the extra rise of the third, nonreconstruction, observed `11` factors and source-order violation. These are legal geometric controls, not claimed integral R0 witnesses.
3. For odd integer starts `1 <= x <= 1023`, heights `0 <= h <= 6` and mechanical increments `a in {0,1}`, check the successor valuation/height formula and its interval-residue equivalence for every `0 <= lo <= hi <= 6`. A finite actual trajectory is not treated as a cycle. No empirical proof of the zero-only premise is inferred from empty zero data.

No randomness, dependency installation, external network/model calls, larger rows, continuation branch, root enumeration or full repository tests. Stop on the first discrepancy, preserve it, and suspend dependent claims.

## Resource and execution limits

Python 3 standard library only. Internal wall ceiling 45 seconds, external ceiling 60 seconds, intended memory below 128 MiB. Execute detached with unbuffered output and row-level flushed JSONL checkpoints; partial results survive timeout. Command from this files directory:

```sh
python3 -u code/rise_cover_audit.py --output data
```

Exact source will be placed in `code/rise_cover_audit.py` before execution. Generated durable evidence: `data/rise-cover-audit.json` and `data/progress.jsonl`; launch log is redundant local-only. The output records source SHA-256, Python version, row/profile/check counters, completion status and fixed controls.

## Outcome routing

Any discrepancy -> retain exact row/anchors/height or local state, correct the candidate argument before more computation. Complete agreement -> finite supporting self-check only; the analytic proofs remain the basis and independent review is pending. Absence of full-R0 nonvacuity -> retain that boundary, do not enlarge the audit into a search for witnesses. All artifacts will be transferred before the lane returns.

## Terminal receipt

Completed under Python `3.13.5`, standard library only, in the connected container. Launched with `nohup timeout 60s python3 -u code/rise_cover_audit.py --output data >launch.log 2>&1`, detached from the tool call; launcher PID 410. The output recorded 0.089068 seconds for the mathematical audit. No timeout or discrepancy; no enlarged follow-on run.

- Rows: 8 core rows in the exact n<=14 domain; 367 legal profiles.
- Anchored profiles: 4,152; one-height exact-minimum comparisons: 11,731; envelope containment checks: 11,582; saturated arcs: 8,760.
- All-rise covering records: 367, including one record class with multiple legal profiles in this small domain.
- Local successor cases: 7,168; valuation/height interval equivalences: 200,704.
- The three fixed (21,13) controls passed with rises (3,3,4), common histogram (7,5,1) and the specified common anchors. None is reported as an integer R0 witness.

Exact executed source: [code/rise_cover_audit.py](code/rise_cover_audit.py), committed before execution at `0449aed354dd032fc97daed49fa49479b4d99836`. SHA-256 `1267849a95fbf9c7580db6cac4a300cd415d9bb83cc5a1e115f0841d9b0b87ec`; Git blob `bf63e9b5b5e8db78acc87016d03d4fd1bd441039` independently matched between the local executed file and the fetched GitHub file.

Delivered outputs: [data/rise-cover-audit.json](data/rise-cover-audit.json) at commit `814af99d69c1ce38ac958420497060c065629450`; [data/progress.jsonl](data/progress.jsonl) at `45e0dc707d8e63b514db73d5de04245753fcc9a6`. The local launch log only duplicates these checkpoints. No inaccessible raw evidence is required for reproduction.

These are bounded self-check outcomes, not independently reviewed empirical results or theorem promotion. The later analytic six-class terminal table in rise-coverage §5 was not added to this frozen computation; its modular proof is separate. Codex owns independent reproduction and promotion decisions.
