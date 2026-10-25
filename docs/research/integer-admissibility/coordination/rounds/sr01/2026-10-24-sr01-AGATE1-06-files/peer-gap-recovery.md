# AGATE1/06 — Same-certificate verification repair

Author: AGATE1. Date:2026-10-24 America/Los_Angeles.
Status: **revised bounded verification preregistered before execution**.
This supplements peer-gap-review.md; it changes implementation, not the checked mathematical family.

## Preserved unsuccessful replay

The byte-matching ONYX checker had Git blob6fa5e761d78b2007acc97dbc9ad0da48f408653e and SHA-256b68153d8e6b15911ab455584bfa038d34772d3bab9e380fd24ddaac4d602b0db.
Execution with --reconstruct reached the30-second wall limit: exit124,
elapsed30.00s, peak resident46864KiB. Stdout/stderr were empty; no complete
verdict or partial leaf certificate was emitted. The source, process logs and
exit code remain preserved. This is an incomplete execution, not a mathematical
counterexample and not a successful noncoauthor replay. Do not conceal it in the
later successful/failed result.

The optional compressed input certificate is not among the visible repository
files, so this review does not invent a download or treat the70-root list as a
complete cover. The canonical expected full leaf digest remains
5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8.

## Specific repair and identical scope

Write an independently authored AGATE verifier for the SAME parity-prefix cover.
Maintain prefix odd count and affine translation incrementally; cache powers of
three and their inverses modulo2^64 once, reducing to2^k at each node, rather
than recomputing a complete weighted sum and modular inverse for every prefix.
This removes redundant arithmetic, not a mathematical predicate. Independently
recheck every emitted leaf by direct inverse affine address, prefix-free order,
exact interval/three-unit counts, first contraction or64-step expansion, and
complete original-domain cardinality11242. Compare the exact canonical JSONL
hash to the published ONYX hash. Check the sorted70 survivors and spacing48.
No producer code or unpublished forest is imported.

Recompute the same scalar premises: positive row/block determinants, lower
neighbor and two determinant identities, AOP ceiling1324858, grouped lower
ceiling605,21-bit address1989627, seven losses and alpha256/2187,306-term
first-hit maximum, four-unit gap cap24, head-loss minimum cap68028 and65 short
floor agreements. Add wrong-count/wrong-word negative controls. Record all
counts and output hashes, without representing a new program as the unchanged
ONYX checker.

Limits remain one30-second standard-library process,256MiB, at most60000
prefix nodes, horizon64, exact domain605..68052 with residue3mod4 and3-unit.
At most2100 certificate leaves and65 checked coefficients per leaf; outputs
below1MiB. Zero new branch, higher horizon, new row, H1 sweep or full-carrier
census. Symbolic word-prefix updates are verification work on the existing
covered finite domain, not unknown numerical trajectories. Persist canonical
leaves, stdout/stderr, receipt and all source. Command:
`python -u verify_gap_independent.py --out NEW_EMPTY_DIRECTORY`.

PASS only after complete coverage and the unchanged leaf digest agree. On a
second failure, preserve it and retain the numeric acceptance gap rather than
automatically increasing time or breadth. Analytic O6.4 correctness remains
separate from execution success.

## Second timeout and diagnosed environment-only correction

The independent program also timed out at30.00s (exit124, peak resident46844KiB)
without creating its output directory or emitting stdout/stderr. Both unsuccessful
runs and exact sources are preserved. No completed numerical result is inferred.

A separate environment-only diagnostic under the SAME256MiB address-space limit
ran `python -c "print('entered main', flush=True)"` with a3-second guard: timeout124,
no output. The identical print with `python -S -c` immediately printed and exited0.
Thus ordinary interpreter/site startup under the memory limit blocks even a
print-only program; this was not evidence that the certificate itself exceeded
its computational budget. The diagnostic imports no research code and runs no
math experiment. It does not identify which particular site hook is responsible.

**Specific final repair, recorded before execution:** run the already saved
independent AGATE source unchanged using `python -S -u` to disable site-package
startup. All its dependencies are Python standard library. Retain30-second wall,
256MiB address-space,60000-node,64-depth,2100-leaf limits and exactly the same
published target digest. Do not use optimization flags. Write to a new output
directory and preserve earlier logs. No time, height, family or horizon increase.
This is a diagnosed environment correction, not a third automatic deeper search.

Command:`python -S -u verify_gap_independent.py --out isolated-run`.
If it completes, distinguish independent noncoauthor implementation/semantic
review from the unsuccessful unchanged-ONYX-checker replay. If it fails, retain
the specific unresolved numerical gate without another selected attempt.
