# TIGR2B/03 — independent periodic-return audit

Owner: [TIGR2B/03](../2026-09-26-cr05-TIGR2B-03-work.md).  
Preregistered: 2026-09-26 08:24 -07:00 (America/Los_Angeles); repository commit time is authoritative.  
Environment: existing CPython 3.13.5, Linux, standard library only; exact integers and fractions.Fraction. No external jobs, model calls, installation or paid service.  
Source: LYNX2 LA1–LA4 proof blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`. Its implementation has deliberately not been read before writing the independent checker.

## Phase A — complete independent H1-RETURN/R0 on the one stated row

Domain: exactly (n,u)=(65,41), H=1 with g=1 and g=2, plus the separate H=0 mechanical source. Regenerate the mechanical root from the recurrence and enlarge the root window to [ceil(m_mech/2),floor(m_mech)]. Check every original root/terminal congruence pair in this interval. This is not an additional-row census or a larger ceiling.

Independently enumerate possible first rises by exact propagation on every candidate fixed zero prefix, rather than using the author's first-mismatch implementation. Generate deterministic endpoints for EVERY plateau length in every possible later rise corridor by sequential Fraction propagation. Apply the actual left successor height and right predecessor residue jointly on the same plateau. Use all possible original next rises, same-root terminal states, exact G25 where applicable, and the g=2 endpoint normalization including d=1. Keep all reachable (time,original-rise-state) nodes and all accepted graph edges; merging histories is a named outer relaxation. Restore no omitted global gate merely to obtain emptiness.

Cross-check the independently enumerated first nodes with a separate first-mismatch scan, and the g=2 reverse collar with explicit constant-high suffix enumeration. Compare complete reachable node/edge lists with the author's JSON only AFTER independent output is written. Independent semantic proof of inclusion is separate from numerical agreement.

Limits: at most 200 root/terminal pairs, 10,000 graph nodes and 1,000,000 candidate endpoint/plateau predicate evaluations. Stop with a preserved partial on a cap. Expected result is not used as an assertion until counts have been computed. Any discrepancy, failed assertion or programming correction will be recorded.

## Phase B — named rapid-return structural discriminators

For every coprime row with 2<=u<=128, u<n<2u, D>1 and 3n<5u, inspect its cyclic mechanical word only (no cycle/R1 search). Verify that equal-base spacing-two rise chains require 101, that no four successive such links are geometrically possible, and record examples attaining each allowed run length. Cap 10,000 rows and 500,000 tested starts.

For k=1,2,3 and every positive r<=65536, verify the proposed equivalence between k successive rapid two-step integer rise returns and r+5 divisible by 2^(3k+2), with the initial odd-unit condition retained. Check every intermediate valuation, rise residue, unit state, exact formula (r_k+5)=(9/8)^k(r+5), and the claimed minimal entrances after unit filtering. Cap 200,000 root/k pairs. These are local arithmetic controls, not periodic witnesses.

Within Phase A, test the deterministic-reset implication: a rise whose original successor condition forces immediate fall (plateau K=1) has at most one subsequent rise candidate, selected by restarting the zero-height first-mismatch scan at the known valley. Compare that transition with the uncompressed graph. No new iteration of original observation predicates is imposed.

## Commands and outputs

From this files directory:

`python code/periodic_return_audit.py --output data/periodic-return-audit.json`

`python code/rapid_return_audit.py --output data/rapid-return-audit.json`

Deliver the exact executed source, full compact JSON with every finite root case and graph edge, counters, timing, SHA-256 and Git blob hashes. Append outcomes here. The independent audit does not turn the author's unrelated claims into accepted results; new structural corollaries require separate independent review.
