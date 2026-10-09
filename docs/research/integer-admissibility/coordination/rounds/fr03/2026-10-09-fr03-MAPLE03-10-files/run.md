# MAPLE03/10 — preregistered NC85 exact arithmetic test

Date: 2026-10-09 America/Los_Angeles. Identity/token: MAPLE03 / `MAPLE03-20261009-b915e043a7624cbf98d126e570ac3842`.
Authority: current FR03 local AGENTS `bfe8acfc4808d3c6be78480e322c525c398ca2b1` and maintainer resume. Mathematical prerecord: [NC85-r1 proof](../2026-10-09-fr03-MAPLE03-10-work.md), publication `37b7f37884003df87eba3168e077e3ad2022f3b0`.
Status: **preregistered; not executed** at this revision.

## Question, predicate and exact domain

On the original ARR selection, does the NC5 upper capacity, which charges each H85 stopped code once at its minimum excess and actual endpoint-weight ceiling, fall below the compulsory floor 145893750/17? Preserve every cone-admissible renewal and excess; no synthetic packet, root sampling or favorable phase reassignment.

Fixed row: u=137528045312, z=80448749305, n=217976794617. Absolute precision H=85. Evaluate exactly ell=36,...,63, every integer r from ceil((2ell-29)/3) through 47, and q=0,...,floor((3r+29-2ell)/5). Use the NC4 integer binomial inventory with N(L,-1)=0. Weight cap is the exact rational min(1,3^(r+ell)/2^(r+2ell+q)). Compare NC5 with the equivalent summation-by-parts formula NC6; compare with BIRCH GCW85 and OAK PH85 chord envelopes using exactly their published formulas.

Prerecorded baseline assertions: N(41,7)=353630; N(41,8)=843944; BIRCH B49=190107935/16 and B50=1073201355/128; ELM S59 raw renewal inventory=8081475, retaining its complete 18-row table. Any mismatch is reported and blocks acceptance, not silently repaired.

Validate the code-filtration interpretation independently by direct generation of formal preterminal tuples at L=2,...,16 and maximum excess 8. Each tuple records minimum excess max(S,L-2j). Compare its cumulative counts with NC4 for every q=0,...,8. This is a small symbolic code validation, not a frontier-cycle enumeration. Explicitly retain empty preterminal tuple and threshold-overshoot cases.

## Environment, command and hard bounds

Existing CPython standard library only: fractions, math, json, pathlib, hashlib, platform, time, argparse. No installation, network, paid call or external job.

Command: `python /mnt/data/MAPLE03-NC85/nested_capacity.py --output /mnt/data/MAPLE03-NC85/result.json`

Bounds: one fixed row; exactly 28 frontier length evaluations; at most 50,000 frontier (ell,r,q) summands; at most 200,000 generated small-code tuples total; no actual Collatz orbit generation and no expansion of root/word/phase domains. Maximum integer bit length 4096; internal wall cap 20 seconds; process timeout 45 seconds. Abort with explicit counters on a bound or assertion failure. The script must not start a larger search after any outcome.

Checkpoints: baseline checks; each small L; each frontier ell; final equality/monotonicity checks. Preserve all exact rational capacities, every positive/nonfiring result, per-renewal boundary terms, counters, Python/platform, elapsed time, and SHA256 of the executed code. Evidence remains candidate until noncoauthor review.

## Interpretation and successor

A strict firing inequality plus the NC85 proof is a candidate exclusion of the specified original selected length, uniform in the licensed root/head range. Monotonicity may cover larger lengths without another census. It is not a whole-row exclusion. A nonfiring upper envelope does not show integer realizability, phase attachment or cycle likelihood.

The first surviving length will be retained with its largest same-code minimum-excess strata and exact omitted source-residue/fine-phase/complete-word/shared-path predicates. Further scalar tuning is not authorized by this run; the mathematical successor is a more informative same-source test or an exact limit of the retained finite observation class.

Old /07 experiment is recovered, not rerun; its synthetic failures are not new evidence in this test.
