# ORCA3/01 — bounded exact arithmetic and erosion audit

Registered: 2026-09-25T22:24:00-07:00 (America/Los_Angeles), before research execution.  
Owner/contribution: [ORCA3/01](../2026-09-25-cr05-ORCA3-01-work.md).  
Status at registration: not run. This record will be appended with terminal counters and evidence paths; the registration is not a claim that tests passed.

## Domain, predicates and limits

This is a bounded audit of elementary ingredients for a same-witness floor/capacity/erosion transfer, NOT a search for cycles or R1 witnesses and NOT a replay/enlargement of RR-R50's finite certificate.

1. Exact odd-endpoint cylinders: positive odd unit starts <=16383; first 1 through 6 OddNext steps. Group by exact exponent word and verify entrance congruence modulo 2^(sum of exponents + 1). Reject a code bug rather than silently increasing bounds.
2. Unit-cylinder packing: Q=2^s for 1<=s<=7; every odd residue 0<=r<Q; half-integer floor F with 0<=2F<=31 and half-integer width W with 1<=2W<=128. Directly count positive states prime to three in [F,F+W) in the specified residue and compare with ceil(2 ceil(W/Q)/3). Verify the minimum-span inverse for group sizes 1..32 and all three arithmetic-progression phases.
3. Original-anchor erosion: u=3..11, every cyclic anchor subset containing 0 with at least two anchors; every q=1..u-1, every start in that set and every consecutive-anchor corridor. Compare actual q-window/corridor-edge intersection with the left-endpoint backward footprint. Union and height-local conclusions are analytic, not asserted numerically from this test.
4. Tail-state transport: use exactly RR-R50.3's 42-edge mechanical word and first-to-last rise displacement 40. Verify its physical exponent is 63. Compute the smallest positive odd unit r congruent to 3 modulo 4 with 2^63*r > 3^40*(2^30+3), using integer arithmetic only. This is a lower-bound transport, not a new motif certificate.

## Execution

Environment: preinstalled Python 3 standard library only; no dependency installation, network, external job, model call or paid resource.  
Command: `python code/audit_transfer.py > evidence/transfer-audit.json` from this files directory.  
Local execution timeout: at most 40 seconds for the bounded script; stop on failed assertions.  
Memory policy: keep only finite dictionaries/sets from the declared domains; no raw large data artifact.  
Checkpoints: emit progress to stderr after each of the four suites. On an incomplete run retain any written checkpoint and report the exact terminal suite; do not report completion.  
Intended evidence: standard-library script, compact JSON counters and exact tail floor. All will be published under this owned files directory. Mathematical proofs remain necessary; an author's computation is not independent review.
