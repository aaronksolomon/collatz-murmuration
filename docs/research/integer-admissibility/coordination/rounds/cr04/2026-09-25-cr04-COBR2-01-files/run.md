# COBR2/01 bounded supporting execution

Created: 2026-09-25 07:42:03 -07:00 (America/Los_Angeles).  
Owner: `cr04/COBR2/01`; active authorized CR-04 invocation.  
Environment: local container, Python 3.13.5, standard library only. No dependencies, paid services, external jobs or model calls.  
Status: all three runs completed and evidence published. No process remains running. Independent review is separate. Verified registration timestamps and publication hashes are recorded at the end.

## Run 1 — two half-mixture defects with one cyclic integer system

**Question/predicate.** Can the local span-two half-mixture close one cyclic common-source witness rather than merely an independently chosen integer corridor? A half-mixture of two two-step blocks with denominator exponents `(2,K-2)` and `(4,K-4)` has affine transfer

```math
Y=(9X+13)/2^K,\qquad K\in\{5,6\}.
```

This is an auxiliary defect transfer, NOT a Collatz transition. Ordinary links use the exact accelerated odd map. Search simple cyclic integer traces with exactly two defect links; expand the two defects with opposite branch choices to obtain two candidate legal profiles of the same row and histogram. Their equally weighted mean, not either word's individual trajectory, is the proposed source. Filter canonical rooting, coprime positive core, common all-rise record, common original-anchor tuple, and the original one-generation support predicates. Failing candidates are retained only as scope diagnostics.

**Numeric limits.** Candidate defect entrances are positive odd units `X <= 100000`; retain only `nu_2(9X+13) in {5,6}`. From each defect exit follow at most 2000 ordinary odd steps, stop at state 1, a repeated state, or state above `10**9`. Consider at most 10000 distinct simple two-defect cycles. No claim about states outside this panel, no open-ended extension. A consequential discriminator may terminate the panel early; report the terminal counters.

**Command.** `python code/two_defect_probe.py --max-entrance 100000 --max-steps 2000 --state-cap 1000000000 --max-cycles 10000 --output data/two-defect-probe.json` from this artifact directory.

**Arithmetic/evidence.** Integer/Fraction arithmetic for all cycle, word, height, root, histogram, and modular tests. Any entropy screen using an approximate logarithm is merely a diagnostic until separately certified. Save exact witnesses and compact stage/rejection counters. No output is to be called a full R1 survivor unless every retained original gate has been checked against its authoritative source.

**Checkpoints.** End of candidate graph construction; end of bounded cycle checks. Save `data/two-defect-probe.json`; deliver exact code plus this record and a concise result section. No asynchronous execution or external dispatch.

## Run 1 outcome — completed

The executed [code](code/two_defect_probe.py) and original [JSON output](data/two-defect-probe.json) are retained. There were 1,562 permitted defect entrances and 53,422 ordinary-walk iterations. Stops: 1,561 at state one; one on a repeated state; no step or state cap reached. There were **zero simple two-defect cycles**, so NONE of the downstream canonical/root/support/global-gate filters was exercised. In particular, the unused partial screening routine is not evidence that the full R1 gate set was verified.

The exact domain is the registered panel, not all roots or all R1 records. The result does not exclude repeated-state hybrid walks or cycles with another defect constant. Its purpose is to distinguish easy local port constructions from a globally closed candidate. Wall time reported by the run was approximately 0.051 seconds.

## Run 2 — complete recurrence structure of the bounded defect graph

Registered: 2026-09-25 07:58:00 -07:00 (America/Los_Angeles), before execution. **Timestamp correction:** this originally entered clock label was estimated; the verified registration commit time is 07:54:54 -07:00, as recorded below.

**Discriminator.** Replace the simple-two-defect question by the exact strongly connected components of the SAME finite entrance panel. This tests whether Run 1 missed repeated-state or longer hybrid closures, and isolates a compact recurrence certificate instead of enlarging the numerical range. Also build the analogous graph allowing both constants 13 and 17 to test whether the second arithmetically permitted defect changes the obstruction.

**Domain.** Vertices are tagged defect choices `(X,b)` with `X` a positive odd unit at most 100000, `b in {13}` for the first graph and `b in {13,17}` for the second, and `nu_2(9X+b) in {5,6}`. An edge goes to any permitted defect entrance reached from the first defect's exit by zero or more ORDINARY accelerated odd steps. In contrast to Run 1, do not stop merely on reaching the source entrance; continue ordinary dynamics until state one or an ordinary repeat. Tags at the same integer entrance are alternative choices, not different actual states.

**Limits.** At most 2000 ordinary steps per tagged exit and state cap `10**9`, exactly as Run 1. No enumeration of all cycles. Use finite graph reachability/SCC analysis and extract at most ten representative cycles per graph, with at most 10000 vertices per extracted cycle. Stop and report incomplete graph coverage if a state/step cap is hit. Every sample is only an auxiliary integer trace unless independently lifted and checked against all R1 clauses.

**Command.** `python code/defect_graph_audit.py --max-entrance 100000 --max-steps 2000 --state-cap 1000000000 --output data/defect-graph-audit.json` from this artifact directory.

**Evidence/checkpoints.** Save per-graph vertex/edge/stop counts, all recurrent SCC vertex sets (compact if possible), exact sample state traces and their expanded `(n,u,gcd,D)` data, plus the exact code. Record the maximum observed state and path length. This is finite, exact standard-library computation, not an expanded external run. Mathematical consequences require the C6 transfer and an explicit coverage statement.

## Run 2 outcome — completed

The [exact executed code](code/defect_graph_audit.py) and [complete result data](data/defect-graph-audit.json) are published. The JSON's repository formatting is compacted; its data are unchanged.

The constant-13 graph has 1,562 vertices, 2,134 edges, 53,444 iterations, and all 1,562 paths reach one. Its longest path has 95 states and its largest encountered state is 2,717,873. The mixed-constant graph has 3,125 vertices, 9,418 edges, 107,179 iterations, and all 3,125 paths reach one. Its longest path has 103 states and its largest encountered state is 9,038,141. Neither run reached a numerical cap. Both graphs have exactly one recurrent component, the singleton tagged defect `(251,13,5)` with a self-loop. All other strongly connected components are nonrecurrent singletons.

The sole primitive hybrid trace is

```text
251 -(9X+13)/32-> 71 -> 107 -> 161 -> 121 -> 91 -> 137 -> 103
 -> 155 -> 233 -> 175 -> 263 -> 395 -> 593 -> 445 -> 167 -> 251.
```

All unmarked arrows are ordinary accelerated odd steps. The expanded row is `(n,u)=(27,17)`, `D=5077565`. The graph result concerns all closed defect-choice walks in the bounded entrance panel, not merely simple two-defect loops. It does not, by itself, furnish a legal R1 source or exclude pure-power genuine-zero sources.

## Run 3 — finite recurrence certificate and canonical one-loop audit

Registered: 2026-09-25 08:08 -07:00 (America/Los_Angeles), before execution. **Timestamp correction:** this originally entered clock label was estimated; the verified registration commit time is 08:00:53 -07:00, as recorded below.

**Discriminator.** Independently check Run 2's recurrence structure by deleting the sole claimed self-edge and verifying acyclicity with a topological elimination, rather than the SCC algorithm. Then test the sole primitive trace against the canonical all-rise/mean-source interfaces. This addresses the difference between cyclic integer arithmetic and common legal admission, rather than adding more numerical cases.

**Domain/caps.** Exactly the mixed graph of Run 2, with the same entrance, step and state caps. Record a topological rank certificate and verify every remaining edge increases rank. For the canonical audit, use ONLY the delivered `(27,17)` one-defect loop. Test its two exact formal expansions `(2,3)` and `(4,1)` at the defect, and at most 17 common cyclic root locations. Enumerate at most 400000 legal bridges of that one row ONLY if the canonical source and original all-rise/neighbor tests leave a viable same-record source question. Stop that branch at its first definitive failure. No other row or defect entrance is authorized by this entry.

**Command.** `python code/sole_loop_audit.py --output data/sole-loop-audit.json` from this artifact directory.

**Evidence.** Exact integer/Fraction arithmetic; preserve cleared recurrence/root identities, both formal height/rise arrays, actual mean anchor tuple, the first failed predicate or the precisely unverified residual gate, topological elimination counters, and rank certificate. A different algorithm is an author's cross-check, not independent mathematical review. Code and outcomes will be appended to this record and linked from the primary.

## Run 3 outcome — completed

The sole self-edge was deleted, and topological elimination removed ALL 3125 vertices. Every one of the remaining 9417 edges strictly increases the published rank. The separately regenerated ordinary walks exactly reproduce 107179 iterations and maximum state 9038141. This is an exact author cross-check by a second graph algorithm, not independent peer review.

At the source level, the two formal words have different canonical score maxima: index 2 with score 31 for the `(2,3)` expansion, and index 1 with score 41 for `(4,1)`. Testing all 17 rotations found zero common legal roots. Therefore no mean anchor tuple was constructed and no legal-bridge enumeration or later global screen was needed. This early stop is a definitive failed predicate for the proposed common-source loop, not a claim that unexecuted filters passed.

Run 3 was executed twice within the same registered limits: first the canonical-root test, then a rerun that added the exact score arrays and assertions `(root_a,root_b)=(2,1)` to make the analytic certificate explicit. The second executed version is the published [checker](code/sole_loop_audit.py). Its [JSON result](data/sole-loop-audit.json) externalizes the unchanged rank string into [sole-loop-ranks.b64](data/sole-loop-ranks.b64); all other result values are unchanged. The decoded certificate has 6250 bytes, encoding 3125 little-endian unsigned 16-bit ranks. Its SHA-256 is `882089bd635a7fc6e0c6a3e1a308a2b6e1b21de789369f3b88928a7956a9d823`.

The analytic all-length class consequence and its exact port/root hypotheses are in [C7–C8](results/finite-port-reconstruction.md). Finite numerical evidence is not promoted into an unrestricted theorem: larger exceptional entrances, other local height-span geometries and unproved integer ports remain outside the result.

## Verified registration and publication receipt

The earlier Run 2/Run 3 clock labels were estimates, not instrument readings. Their correction does not alter execution order or scope: each registration commit was returned before its code was executed. Commit metadata was fetched directly to establish these actual registration times on 2026-09-25:

| Run | Registration commit | Verified local commit time |
|---|---|---|
| 1 | `fc21719229ce1d7caed2e026c29af871ee9c5f0e` | 07:42:37 -07:00 |
| 2 | `74fb14dc72437d879fe3622b05daf7054043cd42` | 07:54:54 -07:00 |
| 3 | `e22761fa88b1364abf4886f807b366fec2993083` | 08:00:53 -07:00 |

The following repository blob hashes were fetched and matched against the local bytes actually executed or generated:

| Artifact | Git blob | SHA-256 of local bytes |
|---|---|---|
| `code/two_defect_probe.py` | `c26d250345d9c832dc6083e1db159a908e413c38` | `459b61ecdb6651c49c7cd5dc0ffbf7a9ba47d3304446e42cb272d1548238a89c` |
| `code/defect_graph_audit.py` | `305936b9a79601220341676d7f193ac488d7bb57` | `ff4f29de28c7b65734e2ecb34e50e66da98a7885d173260748336fcd14789354` |
| `code/sole_loop_audit.py` | `9a577af5c3e944e00170945bd067f9d08e23125a` | `4cbd96df2da3e1fa1e854dc98f235037ad06d4742a3ec81cf2ae5c2a4cf15e41` |
| `data/sole-loop-ranks.b64` | `51337a450b2797105006f9db75d7959042306b29` | `31a98c4717f48ecf604d2858e94431bc48f6654e887adf8a1cbdd4a622085645` |

No process, polling task or external compute job remains active. Further substantive research needs another authorized invocation; the retained artifacts suffice to reproduce the completed bounded work now.
