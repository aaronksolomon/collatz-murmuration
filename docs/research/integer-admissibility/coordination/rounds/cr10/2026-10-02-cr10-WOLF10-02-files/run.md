# WOLF10/02 bounded exact checks — run record

Owner: WOLF10, continuing token `WOLF10-650c9b21-d803-44c4-a02d-399a310dbc68`.
Created before research execution on 2026-10-02, America/Los_Angeles.
Authority: CR10 r2 portable bounded local evidence allowance; shared coordination research-computation contract.
Target: [WOLF10/02 W2.1–4](../2026-10-02-cr10-WOLF10-02-prop.md); repeated-sheet rooting is an additional discriminator for the M1 extremal-root route.
State at registration: **not run**. No central experiment, paid service, dependency installation, other worker, or external job is requested.

## Predicate and domain

1. Exhaust every nonempty subset of `{0,...,A-1}`, `2 <= A <= 10`, and every orientation with all upward sources preceding all downward sources. Returns are adjacent `m +/- 1`, must remain in the interval, and two-cycles are removed for the W2.3 test. Check one external exit per source run, at most one external double alias, and the exact vacancy/parent-hit inequality under four deterministic parent annotations. These are finite ordered-graph **relaxations**, not legal Collatz parents or actual cycles.
2. Enumerate weight-`U` binary words of length `5 <= N <= 12` in the positive strip `N/2 < U < N`, `2^N-3^U > 1`, and all rotations. Check equivalence of the legal height encoding and minimum ballot-walk rooting, existence of a legal root, and at most `gcd(N,U)` tied roots. This includes noncoprime words and does not assume integer cycle closure.
3. Check exact rational mechanical-root invariance under one through four repetitions on base rows `(N,U)=(5,3),(8,5),(13,8),(27,17),(65,41)`. Check the primitive positive rational control `1101011100` with the two distinct legal roots `1229/295` and `1249/295`. It is explicitly **not** a positive integer zero.
4. On exact coprime rows `2 <= u <= 80`, `u < n < 2u`, `D > 1`, compare the single-sheet, double-sheet and joint-three-sheet packing inequalities, first with the elementary common floor `B=5`, then with the fixed `B=2^71` floor already quoted in pinned AOP-R8's context. Also inspect the specified arithmetic control `(51,32)` and near-critical controls `(8,5),(27,17),(65,41),(485,306)`. A small-row calibration passing the `B=5` comparison is not a survivor of stronger priors and is not an actual cycle.

Falsifiers: a graph satisfying all retained combinatorial hypotheses that violates W2.3; a mismatch in rooting/height encoding or mechanical root invariance; a failure of the stated exact row discrimination. No finite success will verify W2.1 on hypothetical integer cycles or establish the new population premise.

## Code, execution and numerical limits

Code: [`code/check_w2.py`](code/check_w2.py).
Expected source SHA-256 before execution: `f143eaeb735bb81290e40b399ac2078990d81e7f21827f762cfd178bdfcda919`.
Environment inspected without running the research: CPython **3.13.5**, Linux container, Python standard library only. Integer and `fractions.Fraction` arithmetic; no floating-point acceptance tests.

Reproduction from this directory:

```sh
ulimit -v 524288
timeout 45s python3 code/check_w2.py \
  --max-nodes 100000 --max-a 10 --max-word-n 12 --max-u 80 \
  --output evidence/check-w2.json
```

One single-threaded Python process; at most 45 seconds wall time and 512 MiB virtual memory. The script counts graph orientations, parent annotations, word rotations, profile/row/control cases as visited nodes and refuses to exceed **100,000** total. No exhaustive profile census outside the stated word domain is authorized. No network or new package is needed.

The actual local working copy is under `/mnt/data/wolf10-session-650c9b21/2026-10-02-cr10-WOLF10-02-files/`. This is a local path, not a second repository or durable evidence destination.

Checkpoint/output: the script writes terminal counters, bounds, source hash, typed controls and failure information to `evidence/check-w2.json`, also on a Python exception. A wall timeout may prevent that final write; such a run will be marked incomplete. After execution, append outcome and hashes here and publish the compact JSON beside the code. No resource expansion or retry with larger ceilings is authorized by this record.

## Outcomes

Not run at preregistration. The code and this record will both be published before execution.

### Completed execution — 2026-10-02 12:57 -0700

Preregistration commit `deff01b767d5941a26bb6857bcd51f9283af353a`; code publication commit `b48465527bab7eb95c0b648aa7c1b7e0a29b3dcf`. The local source Git blob was checked equal to the remote source blob `0f49a0c38dee539abbe0bb7a2ff2a9c1589b7956` before execution. One run, no expansion or retry.

The declared command completed with exit code **0**, elapsed **0.76 seconds**, maximum resident set **93,872 KiB**. Terminal visited-node count: **51,923**, below the registered 100,000 ceiling. No assertion failed and no timeout occurred.

- 11,251 graph orientations examined; 5,110 admitted acyclic bounded graphs, checked under 20,440 parent annotations. An additional 4,097 bounded orientations contained a two-cycle and were excluded from the positive sublemma check, not silently accepted.
- 18,563 word rotations checked; 20 mechanical sheet identities and the exact ten-step rational control checked.
- 816 exact positive coprime rows tested at each of the two stated floors, for 1,632 row comparisons. At `B=5`, individual parent/double-cycle tests pass but the joint test fails on `(n,u)=(51,32),(59,37),(78,49),(97,61)`. These are arithmetic strictness controls only.
- **Strongest-prior calibration:** every small row in that panel already fails the single-cycle test at the pinned common floor `B=2^71`. Therefore this finite panel supplies **zero new full-baseline exclusions**. W2.4's unbounded arithmetic family is a separate analytic discrimination statement, not a finite survivor census.
- All four selected near-critical controls pass the `B=5` tests at sheet totals 1, 2 and 3. The new span-free threshold does not address those controls. The ordered two-cycle control also shows that deleting acyclicity would invalidate the exit conclusion.

Portable certificate: [`evidence/check-w2.json`](evidence/check-w2.json), published at commit `7a679f9c4269d7dd8855d72f754f312a8a948e9a`.
Certificate SHA-256: `d928124216505bdca36f60bc27ca36d7a96fa12dcbcb504e6d89b795a26f274e`.
Source SHA-256 remains `f143eaeb735bb81290e40b399ac2078990d81e7f21827f762cfd178bdfcda919`.

These are candidate supporting checks, not independent review, actual positive-zero witnesses, or canonical promotion. No further computation is queued or running.
