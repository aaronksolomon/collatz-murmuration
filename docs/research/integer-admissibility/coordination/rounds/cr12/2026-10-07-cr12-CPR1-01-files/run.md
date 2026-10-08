# CPR1 promotion verification

Preregistered 2026-10-07T21:21:42-07:00 before execution.
Baseline: 2171b15c. Authority: authorized A7 certificate audit/reproduction and
current request to promote clean audited results; mandatory independent
promotion-critical verification under the root contract.

Operation: fixed certificate reproduction, not a probe or search. Python 3
standard fractions/integer arithmetic; one named I37 row and the fixed
HERON14 shell constants only. No dependencies, network, row generation,
trajectories or enumeration. Expected runtime below one second.

Command: python3 check.py from this directory. Exactly 40 atanh terms per
logarithm. Verify the named positive rational numerator/denominator, logarithm
orientations and the fixed gamma/eta and exponential-domination constants.
Print each check and stop with an explicit exception on failure. Preserve
stdout as checks.txt and append disposition here. Failure blocks the affected
promotion only.

## Outcome

Completed at the declared domain. The exact I37 numerator and denominator
match BOBCAT21 and IBEX14 bit-for-bit. The positive shell margin, gamma bound,
determinant and polynomial/exponential constants all passed.
The durable executable is [check.py](check.py); stdout is [checks.txt](checks.txt).
All decisions used exact integers/rationals. No decimal approximation or search
was used.

The initial invocation resolved to system Python 3.9.6. The identical declared
checks were then repeated with repository Python 3.12.4 using
UV_CACHE_DIR=/private/tmp/collatz-uv-cache uv run --no-sync python and the
repository-relative checker path. Its stdout is
[checks-py312.txt](checks-py312.txt); all checks passed again.
Ruff check and format were scoped to the checker and passed.
