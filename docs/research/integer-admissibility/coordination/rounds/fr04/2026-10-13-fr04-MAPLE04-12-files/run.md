# MAPLE04/12 preregistered fixed resonance and word-cylinder audit

Status: preregistration before first execution. Owner MAPLE04, same continuing takeover token as /12. Date2026-10-13 America/Los_Angeles. No external worker invocation or Lean execution.

## Named obligations and stop rule

1. Independently check OAK04/14 RNC1's exact three near-resonance classes and the exterior gap, and six displayed pair-count cases. Source Git blob `4def27cb0fc41ff2bbcc6b523692c869dffd0cc8`.
2. Verify the one fixed formal residue q=d_*+1 and its indexed-height evolution, only if its phase is in the predeclared nonwrapping interval. No search for another q if it is not.
3. Compute exactly four prescribed physical source cylinders: the words P=(1^33,2^31,8) and PB=P(1^17,2^24), each with odd terminal and with next-reset terminal marker. Count representatives in [2^71,2^85+2^45), using arithmetic on residue intervals rather than enumerating roots.
4. Check all106 nonempty prefixes of PB with odd terminal, locating the first empty physical-band cylinder if any. Check the closed-form source residue for the31 prefixes (1^33,2^k), k1..31.

A failed constant/identity assertion stops the execution and will be preserved. A nonempty cylinder is only necessary finite-word feasibility, not floor/phase/head/ARR membership or closure. An empty cylinder rejects this exact word or prefix in the source band, not all words with its aggregate or a selected length. No post-result sample expansion is authorized by this prerecord.

## Exact executed source and resources

Source: [resonance_word_audit.py](resonance_word_audit.py).
SHA256 `fa62ea02b200b705cab8adbaa2481cfaa1fb3782f961c77c1a7ba178078019d5`;
Git blob `3aaee39743956a36c348167f098fd8a26b6bbb96`; 6155 UTF-8 bytes.

Python standard library only, one CPU process, maximum10 seconds and output1MB. The numerical domain is90 lengths R2..91 times4 nearest-G candidates (360 arithmetic cases);6 fixed rational matching rows; one formal phase and106 formal steps;4 complete cylinders and at most342 direct finite-word replay edges;106 prefix cylinders and31 closed-form comparisons. Integers and Fraction arithmetic only, no floating decisions. No Collatz trajectory seed search, packet-allocation enumeration, downloads or external computation.

The nearest-G audit is a bounded cross-check, not a substitute for the analytic proof covering every integer G. The two cylinder calculations (affine composition and reverse modular pullback) are algorithmic cross-checks in one author execution, not an independent semantic review of MAPLE04's later theorem.

## Reproduction

From this directory:

```sh
python3 resonance_word_audit.py > audit-result.json 2> audit-stderr.txt
```

Verify the source hash against the committed code before execution. Record the prerecord commit, exit code and whole output in a successor entry here. All stipulated output, including any failure, is retained. New mathematical claims derived from output remain author candidates until separately reviewed.
