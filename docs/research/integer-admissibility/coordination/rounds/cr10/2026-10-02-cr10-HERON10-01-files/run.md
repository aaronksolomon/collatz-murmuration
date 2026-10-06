# HERON10/01 — bounded arithmetic verification

Preregistered 2026-10-02 12:36 -0700 (America/Los_Angeles), before execution.
Owner: HERON10; parent work [HERON10/01](../2026-10-02-cr10-HERON10-01-work.md#m1).
Authority: explicitly invoked CR10 r2 connected-agent portable tier.
Status at preregistration: not run. This is not E1/R0, a central run or a
substitute for independent proof review.

## Domain, predicate and purpose

1. Exactly the 128 subsets of H1's seven normalized low-cell weights
   (243,162,108,216,144,96,192). Check distinct residues modulo 128 and
   recover the four asserted pins from residues of 510, 288, 96 and 0.
2. Two quotient labels only: q=16414 and q=49182. Check beta=2,...,20 with
   G=2^(beta-2), h=704/6561 and a=19/243. This is an arithmetic relaxation,
   not a census of legal rows, parents, filters or actual survivor populations.
   For q>G the exact prior interval is
   delta>h/2, delta<h, delta>G/(q+1-G), delta<G/(q-G),
   and delta>=(G+a)/(q+1-G), where delta=D/3^u.
   The last inequality is the full RR-R63.4 condition D-s>=a*3^u,
   not merely its weaker criticality corollary delta>a.
3. Check the fixed exact inequalities used in H2 and the all-depth rejection
   of q=16414. The latter proof splits G<=1024 and G>=2048; the bounded
   beta panel is only a cross-check, not the proof of all-depth rejection.

Deterministic inputs; no seed, floating-point arithmetic or external data.
The purpose is to catch transcription/arithmetic errors and certify nonvacuity
only of a continuous arithmetic interval for q=49182, beta=14. That interval
is not an actual row, legal completion or positive-zero witness.

## Code, command and limits

Code: [code/check_h1_h4.py](code/check_h1_h4.py).
Output: [outcomes/check.json](outcomes/check.json) after a completed run;
the link is a declared output path, not an assertion that output exists yet.
From this files directory:

```text
python3 code/check_h1_h4.py --output outcomes/check.json
```

Environment: Python 3.13.5 standard library, Linux 6.18.44 x86_64.
One CPU process; no dependency installation, network, paid calls or external jobs.
Host command timeout 15 seconds; internal wall cap 10 seconds; memory ceiling
256 MiB if resource.RLIMIT_AS is supported. Numeric ceilings: 200 visited
candidates total, 7 cells, beta<=20, at most 64-bit integer numerators in this
fixed input. Expected work count: 128 subsets + 2*19 depth cases = 166.
Fixed proof-identity assertions are reported separately from visited candidates.

Checkpoint policy: write an atomic partial JSON after every 32 subsets and
after each quotient panel, then final JSON with exact visited count and status.
On interruption retain the last checkpoint; do not infer exhaustiveness.
No enlarged search or silent split into additional runs is authorized by this
preregistration.

## Outcome routing

- Arithmetic failure: preserve the failing witness; pause affected H1/H2 or
  proposed criticality claim and publish a correction before reuse.
- Complete success: evidence for the fixed finite arithmetic only; H1–H3 still
  need independent semantic review, and no E1 acceptance follows.
- Empty arithmetic interval: label prior-dominated under the exact imported
  RR-R63.4/core hypotheses, not a new compulsory-mass rejection.
- Nonempty arithmetic interval: retain exact endpoints; no legal realization
  or integer-row nonvacuity claim.
- Cap/interruption: save counters and unresolved frontier, without absence claim.

## Outcomes

Pending execution and append-only outcome receipt.

### Completed arithmetic receipt — 2026-10-02 12:40 -0700

Preregistration was published at `6066884b95a76ccbc72677930945d3bfeb4209c3`.
A publication-only extra parenthesis in the initial code commit was repaired
before any research execution. Executed code commit:
`d600d8dae0fc083cb3ecfc5a3ebec82db2ff8a25`, blob
`7df065de493674223cad95bc1077e097298f5b39`. The local Git blob hash matched
this remote blob and syntax was checked before execution. No predicate or
numeric limit changed in that transcription repair.

One run completed successfully: 128 subsets, 38 depth cases, 166 visited;
200-candidate cap not reached; 256 MiB address-space limit applied. Measured
script elapsed time was 0.002913 seconds. All fixed arithmetic assertions passed.
Output was published at `1d8b05c94eb84410815b867b0cfebfa75fabfd67` in
[outcomes/check.json](outcomes/check.json). Code SHA-256:
`28221683fa5c514e1a99bec35fe60309f50e32cfb083d1f7fd161909ee61a01f`.

The normalized low-subset map has 128 distinct residues modulo 128 and recovers
all four specified pins. The full-prior continuous interval is empty for q=16414
at every tested beta, consistent with the separate all-depth dyadic proof.
For q=49182, beta=14 is the only admitted depth in the finite beta panel and its
interval is

```math
\frac{995347}{10956141}\le\delta<\frac{2048}{22543}.
```

This certifies only a nonempty continuous arithmetic interval. No integer row,
common legal parent, actual survivor population, positive-zero witness, or
independent semantic proof review was produced by the run. No next run is
scheduled or implied. The next discriminator is the E1 object/omission audit,
not enlargement of this finite panel.
