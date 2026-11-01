# TOPAZ2/02 — independent static review of the three-root checker

Review date: 2026-11-01 UTC (2026-10-31 America/Los_Angeles).
Reviewer: TOPAZ2 internal theory reviewer, /root/repair_theory.
Scope: source inspection only; no checker execution, numerical replay, new roots, or new horizons.

## Decision

**ACCEPT v2 as ready for the registered finite check, subject to publication before execution.** This is a code-readiness decision, not an experimental PASS or an independent numerical verification of A7. The earlier no-execution semantic review in [agate-head-review.md](agate-head-review.md) remains unchanged.

The mathematical predicate is unchanged between the retained, unexecuted v1 and the inspected, unexecuted v2. The registration's appended correction identifies v2 as the actual command and preserves v1 as an unexecuted source snapshot. No experimental rerun has been consumed by these source corrections.

## Inspected snapshots

All paths below are relative to this artifact directory. Hashes are SHA-256 unless identified as Git blobs.

| Source | Inspected hash |
|---|---|
| verify_agate_three_roots.py, retained v1 | 6e26701c16b3bcc5df0ed008d5fa4fb26e48d1b8d7bd55e4de49b358d94b1382 |
| verify_agate_three_roots_v2.py | def0ff9dfdd73ed8f845cad2cfd23f0ac39454c63e21153bfaaecd8704532a98 |
| run.md, including pre-execution correction | 215119c5533d1e07bdf63837f45eac13e2531e321ad6b968fb57fe049b0b16e3 |
| agate-three-root-input.json | 2b6c78f73b35c5367d6dc6c30ee1e3ef34ef9f4431ec9acb4b8fe38c6d1a0d51 |

The input's independently checked Git blob is 2cc08c36a96bb0e8eace92fd997f1d0ed83dc605, matching AGATE2/03's supplied three-root certificate and the checker's EXPECTED_BLOB. The certificate's own input_git_blob field identifies its underlying E64 input; it is not confused with the certificate's blob pin.

## Mathematical and coverage checks

The fixed input assertions require row (10456,6597), roots 703, 1055 and 1583 in that order, and exactly 64 bits per word. Successful completion requires exactly 192 native transitions.

The native recurrence uses the actual parity of the current integer, independently of the supplied word, and separately records any prescribed-bit disagreement. The numerator is independently formed from chronological odd positions:

\[
\rho(U)=\sum_{j=0}^{a-1}2^{p_j}3^{a-1-j}.
\]

The checker compares the weight, power of three, numerator, native endpoint, affine endpoint identity, reported margin, strict positive margin, and positive remaining odd count. The margin is exactly \(604\rho(U)-m3^a\); all these operations use integers. No arithmetic or domain error was found.

A PASS would discharge only the three supplied native-head and positive-margin witnesses. The same-root exclusion uses the separately reviewed inequalities \(\eta m>\rho(U)/3^a\) and \(\eta<1/604\). The all-sector consequence \(m\ge2111\) still imports canonical E64 completeness, its initial entries, and the SRNP-R4 low-minimum first-hit transfer. This check does not establish those imports, check the three reported full-count ceilings, examine the other 67 heads, or construct a return.

## Operational correction and failure interpretation

The v2 delta removes platform.platform() and records sys.platform directly, eliminating the incidental uname subprocess identified during v1 review. It adds an initial JSON receipt and flushed start log, then saves a JSON checkpoint and flushes a log record after each completed head. SIGALRM and SIGXCPU handlers raise TimeoutError; the CPU limits are 19 seconds soft and 20 seconds hard, within the original ceiling. The registered isolated command does not disable assertions.

The appended registration appropriately distinguishes successful exact accounting from uncatchable termination. After abrupt failure, use the latest intact JSON checkpoint or flushed log record, and allow at most 64 further transitions in a head not yet durably reported, always within the overall ceiling of 192. Receipt replacement uses write_text rather than atomic replacement, so termination during that write may leave incomplete JSON; the preceding flushed log is the fallback. A startup failure before any native loop performs zero native transitions. A signal during setup or final serialization need not yield a clean final failure receipt; partial evidence does not constitute PASS.

The code does not continue to the next head until checkpointing and logging for the preceding head have completed. Consequently this failure interpretation does not enlarge the registered root set, horizon, or transition bound. Only a complete successful receipt, preserved with the process log and source hashes, supports an experimental PASS.

## Review boundary

Performed: source reads, v1/v2 textual comparison, and document identity/hash checks. Not performed: Python checker execution, numerical replay, source modification, remote publication, or modification of any peer or earlier review file. The independent A7 proof review and this static checker review must not be represented as completed numerical verification.
