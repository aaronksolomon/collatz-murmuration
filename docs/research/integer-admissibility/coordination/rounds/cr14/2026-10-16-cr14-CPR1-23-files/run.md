# CPR1/23 — reviewed local compatibility probe

Preregistered: 2026-10-16 22:04:29 -0700; baseline `26d2524d9`.
Authority: maintainer asks whether Codex can execute from returned packages;
CPR1/20–22 already authorize the bounded local series. No agent resumes required.
Sources: final MINK14/02, ROWAN04/02 and /06–07, ASH04/35–36.

E1 is a repaired, streamed **saved-data calibration/replay** of the three tracked
CPR1/14 roots, first two declared connectors each; no new root selection or claim
of substantive incompatibility. Preserve all sampled/target-population caveats.
Owned E1 code/tests are attributed copies of ASH04/35; source pointers and changes
are recorded in the owning work entry. Independently replay output with ROWAN04.

E2: run tiny singleton family (27 words, state bound63), original Q27 fixed-outside
fiber (one row, same caps/free slots), and the already proposed heterogeneous
1/2-step family (1728 words, state bound255). The latter is selected **before**
results to compare unequal complete maps, not commissioned after an empty tiny
result. Retain both determinant signs, repeated/distinct maps, trivial/nontrivial
assignments, all joins and exact scalar conditions. No target-containing hard
basin is claimed. No expansion beyond these three published configurations.

Tightened limits: E1 <=30 seconds, three roots/331 saved transitions and <=2 MiB;
E2 <=60 seconds per configuration and <=240 seconds including independent
verification, one process at a time. Pair ceilings tiny10,000/Q27 5,000/heterogeneous
300,000, with <=315,000 independent verification pairs, <=1,000,000 total scored
work including grids, <=2,000,000 total transitions, <=2,048 input word/root pairs,
<=2,048 odd steps/root, <=512-bit states, exponent sum<=4096, <=1 GiB memory and
<=256 MiB E2 output. Driver supervises wall/RSS and preserves partial output;
aggregate limits apply across configurations and verification, not per duplicate.

Fixed tests: original seven ASH tests, thirteen MINK tests, ten ROWAN tests under
local Python3.12, plus focused repair/interruption tests. Tests are correctness
fixtures, not exploratory panels. Empirical jobs launch detached via screen only.
One operational record: `working_data/CPR1/joint-compatibility-20261016/manifest.md`;
commands, source hashes, logs, checkpoints and actual counters live there.

Outcome routing (CPR1/21 retained): report earliest native/moment/product emptiness;
nonempty scalar fibers plus certified join incompatibility require exact complete
counts and deletion witnesses; partial cases never certify cores. Preserve lawful
repairs and exact missing gates. Mark known AOP/LYRA consequences absorbed. A new
nonautomatic interaction routes to E2-LEMMA with target inclusion separate; lawful
survival routes to E2-REPAIR/E3; absorbed/nonfiring cases terminate this bounded
pilot without an automatic larger search. Apparent nontrivial cycles route to AUDIT.

Status: preregistered; no empirical run yet. Producer/source and independent
review receipts remain pinned; code/test verification and local repairs follow.

## Completion receipt

All three original author/checker suites pass locally on Python3.12.4;
13 owned integration tests and scoped Ruff checks pass. The detached series
completed all three E2 configurations plus fixed E1 replay, with independent
output/count/core/repair agreement. See `results.json` and CPR1/23 work for scope;
the local manifest owns exact counters and source hashes. No expanded follow-up.
Darwin rejected RLIMIT_DATA before the first computation; the preserved retry
used RSS supervision and the finite input preflight, with observed memory far
below1GiB. Original authors' files were not patched.

For reproduction in a clean checkout, create
`working_data/CPR1/joint-compatibility-20261016/logs`, then launch from the repository
root with `screen -dmS cpr1-joint-replay /bin/zsh -c '.venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr14/2026-10-16-cr14-CPR1-23-files/run_series.py >> working_data/CPR1/joint-compatibility-20261016/logs/series.log 2>&1'`.
The repository's Python3.12 environment must already exist. Preserve any existing
run directory: the E1 journal refuses overwrite, and this is not an instruction
to erase outputs or commission another run. MINK source hash is verified at launch.
