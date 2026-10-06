# ORCA3/01 — bounded exact arithmetic and erosion audit

Registered: 2026-09-25T22:22:37-07:00 (America/Los_Angeles), before research execution; verified publication time, with metadata correction recorded below.  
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

## Completed outcome and reproducibility

All four suites completed with no failed assertions under Python 3.13.5. The retained final run started at 2026-09-25T22:24:56.657315-07:00 and completed at 2026-09-25T22:24:57.224017-07:00. Its explicit domains are exactly those registered above; no search bound or resource allowance was expanded.

- Odd-endpoint cylinders: 5,461 unit starts, 32,766 exact prefix checks; distinct exponent words for q=1,...,6 were 13, 82, 331, 897, 1,853 and 3,048.
- Unit-cylinder packing: 520,192 half-integer interval cases, 672 inverse-span cases, and 224 attained minimum-span cases.
- Original-anchor erosion: 2,035 anchor systems through u=11 and 628,678 window/corridor checks. The nonanchor control u=8, A={0,7}, q=1 loses one original start but seven arbitrary temporal starts to the long corridor, illustrating the essential original-anchor hypothesis.
- Same-state tail transport: exponent 63 over 40 edges and exact floor 1,415,338,543. The rational lower bound has numerator 13054193922062580427794659427 and denominator 9223372036854775808.

Delivered artifacts: [exact script](code/audit_transfer.py), [complete JSON output](evidence/transfer-audit.json), and [analytic proof/use](results/joint-capacity-transfer.md). Script SHA-256: `fb58a1cb5d770670eb5277ec966c5edfc6698073996cc7d1bcffd53a0b513986`; Git blob `7ca7a062314bad99e950934ec13e515b8d51988a`, checked against the published file. Code commit `bb76dd38e7d579b5002a33145128e968f9b177c9`; evidence commit `567f6ba125367d654939fe9bf3d0edf516b2054c`.

The same bounded suites were rerun while normalizing comments and output timestamps; the final published script and its hash-matched output above are the retained reproducible pair. The initial local JSON ended at 2026-09-25T22:23:15.534505-07:00 and remains local-only at `/mnt/data/2026-09-25-cr05-ORCA3-01-files/evidence/transfer-audit-initial-local.json`; it is not the delivered hash-matched evidence. These runs are supporting checks, not independent review, an R1 census, or a proof of an unbounded occurrence theorem.

## Registration timestamp correction

The initial handwritten header said 22:24:00-07:00, which was ahead of the wall clock and therefore misleading relative to the initial test output. The ACTUAL preregistration commit `9da21480bd23694fa24aaa2a0683ec9a900d6eb4` has GitHub author/committer time `2026-09-26T05:22:37Z`, i.e. 22:22:37-07:00, before the first research execution. The header is corrected to that verified publication time; the domain and predicate registration were not changed after execution. This corrects timestamp metadata rather than concealing the earlier value or claiming an unperformed preregistration.
