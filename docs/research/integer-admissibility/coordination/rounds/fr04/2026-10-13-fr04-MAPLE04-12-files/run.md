# MAPLE04/12 preregistered fixed resonance and word-cylinder audit

Status: preregistration before first execution. Owner MAPLE04, same continuing takeover token as /12. Date2026-10-13 America/Los_Angeles. No external worker invocation or Lean execution.

## Named obligations and stop rule

1. Independently check OAK04/14 RNC1's exact three near-resonance classes and exterior gap, and six displayed pair-count cases. Source blob `4def27cb0fc41ff2bbcc6b523692c869dffd0cc8`.
2. Verify fixed formal residue q=d_*+1 and its indexed heights, only if its phase is in the predeclared nonwrapping interval. No search for another q.
3. Compute four prescribed physical source cylinders: P=(1^33,2^31,8) and PB=P(1^17,2^24), each with odd terminal and with next-reset terminal marker. Count representatives in [2^71,2^85+2^45) by residue interval arithmetic, not root enumeration.
4. Check all106 nonempty prefixes of PB with odd terminal, locating the first empty physical-band cylinder if any. Verify the closed form for31 prefixes (1^33,2^k), k1..31.

A failed assertion stops the run and is preserved. A nonempty cylinder does not assert floor/phase/head/ARR membership or closure. An empty cylinder rejects this exact word or prefix, not all words with its aggregate or a selected length. No post-result sample expansion is authorized by this prerecord.

## Exact executed source and resources

The exact checker and the initial full prerecord are already persisted in Git commit `10ff7eb00fca4db586df3cc34f52147ee009c579`, before execution. Two attempted non-force ref updates encountered provider errors while peers advanced main; neither moved main to those prepared commits. This new-file publication puts the prerecord on main without rewriting any peer work.

Checker path: `docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-13-fr04-MAPLE04-12-files/resonance_word_audit.py` at commit `10ff7eb00fca4db586df3cc34f52147ee009c579`.
SHA256 `fa62ea02b200b705cab8adbaa2481cfaa1fb3782f961c77c1a7ba178078019d5`;
Git blob `3aaee39743956a36c348167f098fd8a26b6bbb96`; 6155 UTF-8 bytes.

Python standard library only, one CPU process, maximum10 seconds and output1MB. Exactly90 lengths R2..91 times4 nearest-G candidates (360 arithmetic cases),6 rational rows, one formal phase and106 formal steps,4 complete cylinders and342 direct finite-word replay edges,106 prefix cylinders and31 closed-form comparisons. Integers and Fraction only; no floating decisions, new seeds, packet-allocation enumeration or Lean execution.

The nearest-G audit supplements the analytic proof for every integer G. Affine composition and reverse modular pullback are algorithmic cross-checks in one execution, not a separate semantic review of MAPLE04's new theorem.

## Reproduction and outcome record

From this directory, using the exact pinned checker:

```sh
python3 resonance_word_audit.py > audit-result.json 2> audit-stderr.txt
```

Verify the code hash before execution. Append the actual prerecord publication, exit code and entire output after the run. New extensions remain author candidates pending independent review. Source code will be placed at the linked local path with the identical blob; the exact committed source identity above already fixes the executed bytes.
