# IBEX9-R2-R0 execution boundary

2026-09-30 21:20 -0700. Baseline `282cbd06`.
No research computation was executed in this contribution.

Artifact: `code/r2_projection.py`, standard-library exact finite discriminator.
It enumerates one common parent and three child induced ideals on the frozen
K5/K6 low-cell carrier, with CRT-compatible quotient/root labels and direct
weighted residues. Direct recomputation retains inherited-cell carries.

K5 command, if independently invoked within authorized tiny-check scope:
`python3 code/r2_projection.py --depth 5`.
K6 command, **not authorized/executed here**:
`python3 code/r2_projection.py --depth 6`.
The latter is for the reviewed E1 decision, not a silent depth expansion.

Code bounds: at most 10 cells, 100000 counted enumeration candidates,
60 seconds monotonic wall time; exceptions stop without a completion claim.
The script emits each state as JSON, followed by a terminal summary. Preserve
stdout externally if an authorized executor runs it. No dependencies,
network, random sampling, testsuite, paid calls or depth above six.
Environment/version and exact command must be appended by that executor
before execution, and terminal counters/outcomes afterward. This file is
an execution boundary/design record, not a completed-run manifest.
