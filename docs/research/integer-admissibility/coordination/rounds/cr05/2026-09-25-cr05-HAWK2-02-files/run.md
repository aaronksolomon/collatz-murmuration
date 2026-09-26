# HAWK2 CR05/02 — bounded exact structural audit

Registered: 2026-09-25 22:19:10 -07:00 (America/Los_Angeles), BEFORE research execution. Owner: continuing HAWK2 under the explicit CR05 invocation. Python 3.13.5, standard library only. No code has run for mathematical evidence in this block.

## Predicate and fixed domains

1. Enumerate legal bridges ONLY for core rows with 3<=u<=10, 0<z<u, n=u+z, gcd(n,u)=1 and D=2^n-3^u>1. Keep at most 50000 legal profiles and 40000 distinct original all-rise records. On each positive-rise record check the pure geometric identities in HAWK2/01 AF1 and AF2: full-graph cycle rank R-H, level-crossing counts, residual cut inequalities, exact cyclic original-start footprint, and the height-local bound for all 1<=q<u and 0<=h<=H. Cap q/h tests at 2000000. This does not assert arithmetic rigidity for a geometric profile: the good-region certificate is interpreted conditionally on an R1 witness, as in the proof.
2. Construct the proposed six/seven-spacing height-one record on exactly (n,u)=(65,41),(485,306),(24727,15601). The first two are small controls, not instances of a theorem requiring u>=2048. Let t0=1, choose the first mechanically allowed rise at distance at least six (six or seven), and stop when the next allowed position would exceed u-7. Choose exactly floor(R/2) optional high cells after the R mandatory highs. Check at most three explicit profiles per row; no enumeration of the exponentially many choices.
3. Check the whole-record structural statistics: every nonconstant original-anchor corridor has at least five edges, residual graph K_(R,2), original good-edge components have maximum length three, and no cyclic rise-gap word (9,7,8,9,7) occurs. Check sufficient exact integer inequalities used by the analytic G1/G17/G18, original loss/prefix and class-91 G25 proofs, plus nonemptiness of the original g=1 PS candidate window. Full tuple-conditioned R1 feasibility is NOT tested or asserted. Record integer-root divisibility of the sample point masses only; a failed point mass does not reject mixtures.

## Limits and command

One process; 45-second timeout; hard counters above; n<=32000 and u<=20000 in the large controls; integer intermediates below 100000 bits. No dependencies, LP solver, paid calls, model jobs, larger root search or automatic expansion after failure.

From this owned files directory:

```sh
python3 code/structure_audit.py > outcomes/structure-audit.json
```

Flush a checkpoint after each small row and large control. On assertion failure or cap, stop and preserve the incomplete output; any correction or rerun must be recorded explicitly. Store code and outputs with SHA-256 and Git blob hashes after execution. The bounds on exponential family size are analytic; evaluate binomial coefficients directly, not by enumerating their members. Decimal diagnostics, if any, are not proof predicates.

## Intended evidence and state

Artifacts intended: code/structure_audit.py and outcomes/structure-audit.json, linked from the matching HAWK2/02 contribution. Supporting exact evidence is not independent semantic review. State: registered, not executed. Outcomes, terminal counters and any failures will be appended after execution.

## Completed execution and exact evidence

The statements of nonexecution above describe the registration state. One registered invocation subsequently completed, with no failed assertions, timeout, cap expansion or rerun. The runtime-reported duration was 1.808029949 seconds; timing is not a mathematical predicate. Output is JSON Lines (one complete JSON object per checkpoint) despite the retained .json suffix.

Terminal counters: 13 small core rows; 8,947 legal profiles; 8,816 distinct positive-rise records; 290,685 q/height tests; three fixed larger controls and nine sample profiles. The mechanical R=0 profiles were counted in the profile total but not in the positive-rise-record theorem tests. There were zero enumerated candidate roots and zero full R1 witnesses tested.

The bounded checks found no discrepancy in AF1's graph/rise identities or AF2's direct-edge versus backward-footprint identity and low-height bound. On all three six/seven controls the residual graph has rank R-1 and the longest certificate-good run is three; no retained rise-gap motif occurs. The (65,41) row fails the theorem's R>=u/8 sufficient datum; that false flag is retained. Only (24727,15601) meets the full u>=2048 row domain. Its values are R=2345, histogram (12084,3517), residual rank 2344 and binom(2345,1172) demonstrated profiles (2340-bit cardinality). Every registered large control has a nonempty class-91 original candidate window. Each of the nine explicit point masses has noninteger periodic root; this does not reject a common mixture.

[Executed code](code/structure_audit.py):
- SHA-256: `52d28626960455de70b302c45432c09cb0b8d6cbc875e232db42bbab6b334d08`.
- Git blob SHA: `51745654b3404d3aa4ff8c97fc3a9b4cc338e6bb`.
- Publication commit: `6a62fd55dcbd59a8ff90964bf41b137d957d08d7`.

[Complete output](outcomes/structure-audit.json):
- SHA-256: `cae67d16d8f39d82d2712ba073da2005fad9d4750c7e2810fb4171818b4f368b`.
- Git blob SHA: `788646594d8dedad2a37659536ea494dc00fae8c`.
- Publication commit: `acdaddcca269086cec9ff68e9995660c6b6c1c33`.

Both published blob SHAs were fetched and matched against hashes of the actual executed local bytes. Preregistration was published in `69d89b7f33ed97248ed418928c32a554c72e8d67`. No computation is a premise of the unbounded AF4 proof, and this is same-author supporting evidence, not independent mathematical review. The weighted FOX2 theorem was reviewed analytically; it was not added to this run's domain.
