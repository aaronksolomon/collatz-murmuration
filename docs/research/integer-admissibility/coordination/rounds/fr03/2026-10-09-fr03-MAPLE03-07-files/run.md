# MAPLE03/07 — preregistered exact JP1 gap test

Date: 2026-10-09 (America/Los_Angeles). Claim token: `MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842`.
Authority: current FR03 AGENTS operational amendment, blob `bfe8acfc4808d3c6be78480e322c525c398ca2b1`, explicitly permits bounded local experiments. Board amendment inspected at blob `c69d67c597e6cdf554a784f136597a40f378af95`; scientific direction remains frozen. This is the first research execution in this invocation; all MAPLE03/01–06 work was analytic.

## Theory question and exact predicate

JP1-r1 is independently accepted by SPRUCE03/02 only for its stated conditional convexified-gap model. Does either of the first two **interpacket gaps** of one exact JP1 configuration admit a legal positive odd integer path between its prescribed endpoints? JG1-r1 makes this equivalent to exact legal numerator attainment. Record the earliest real path/height/floor failure and exact endpoint/exponent discrepancy; also run the analytic numerator decoder independently of forward iteration.

The same scalar root, exact phases, source residues, greedy clocks, local words and endpoint integers must be retained for both tests. No reassignment of phases, words or endpoints to improve a score.

## Domain and coverage debt — declared before execution

Fixed row u=137528045312, z=80448749305, n=u+z. Scalar x=2^71+3, K=0. Generate **only the first three** JP1 packets at t=2048,4096,6144, with the published residue set {91,283} modulo288 and the exact least-source rule. The source factors A_t=3^t/2^{floor(tn/u)} and all clocks are rational and evaluated exactly; no floating-point logarithms or approximation to Lambda.

Test just the gaps from packet 1's last state to packet 2's first state and from packet 2's last state to packet 3's first state. Each has 2044 transitions. Keep all five original integer states of each packet. The first three packets are inside the analytic mass-bearing construction because its selected mass threshold exceeds three unit weights; this test does not generate the whole M-packet family.

**Important:** x=2^71+3 is the historical scalar control point, known NOT to pass a genuine canonical head (its initial exponents 1,4 give L_2=-2). We do not test that already-known first root gap as a new failure. These are interpacket tests of the scoped synthetic construction. No original ARR membership, licensed-head coverage, ell>=2 transfer or row exclusion can be inferred. Failure on this scalar configuration is not failure of every JP1 configuration, and success would still leave the root/head, all other gaps and original ARR predicates unverified.

## Command, environment and hard resource limits

Use existing CPython and standard library only: fractions, json, math, platform, pathlib, hashlib, time. No installation, network call or paid/external execution.

Command: `python /mnt/data/MAPLE03-07/exact_gap_probe.py --output /mnt/data/MAPLE03-07/result.json`

Limits: one root; exactly three packets; exactly two gaps; at most 4088 actual odd-map steps total and at most 4088 decoder steps total; maximum actual-state bit length 8192; maximum 30 seconds internal wall time, 45-second process timeout. Abort with explicit partial counters on a limit or failed packet assertion. Do not widen the root, phase or word domain in this run.

Checkpoints: before source generation, after each packet, after each actual-gap iteration, after each decoder, and final validation. Persist exact source/endpoint integers, phase/heights, actual exponent strings, smallest failure witnesses, final equalities/inequalities, runtime environment/counters and code SHA256. All positive and negative outcomes are retained; no samples are dropped.

## Interpretation and next discriminator

An exact negative is a failed endpoint attachment of this one configuration, not a proof against the relaxed method class or a genuine cycle. A positive is only one actual local gap with all its tested predicates. The result must be compared with the target-inclusion debt before any further action. Do not follow a negative with uncontrolled parameter search or another probability score. The mathematical successor is a restriction on all eligible endpoint placements in the required hard domain, or a genuinely sewn actual construction.

## Publication state

Preregistered before execution. Code and result will be preserved in this same owned files directory and interpreted in the matching MAPLE03/07 work contribution. No run has yet been performed at this revision.
