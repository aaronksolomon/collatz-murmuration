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
