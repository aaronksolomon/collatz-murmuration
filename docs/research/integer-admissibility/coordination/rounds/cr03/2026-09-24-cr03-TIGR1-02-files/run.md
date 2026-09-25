# TIGR1/02 bounded corridor-arithmetic checks

Owner: `cr03/TIGR1/02`. Shared comparator: CR03-R1, RABT1/03 frozen at `fa776ccc58a6f3573c13864e751eac0240106458`. This is a preregistration before research execution, for the analytic exchange-lattice, port-rigidity and growing-rise geometry claims. No full R1 integer witness, root census or new row search is sought.

## Domain and predicates

Use Python standard library, exact integers and fractions; no installation, external service/model, full test suite or scope expansion.

1. Enumerate all prefix-box systems with 1..4 corridors, each length 1..4, total length <=10 and every total high count. Check the analytic exchange-edge formula against actual adjacent count transfers, component conservation, and rational rank of the vertex-difference matrix. At most 5000 systems and 500000 vertex visits. On systems with a unit pivot in every exchange component, construct unbounded integer-source lifts for two deterministic integer port assignments and two mechanical-coefficient patterns; verify every component total and edge equation. These are affine-lattice checks, NOT bounded/legal/zero lifts.
2. Check all four coefficients in {2,4} and entrance/exit ports in {0,...,5} for the two-corridor/two-free-position system: 20736 exact systems. Verify the determinant, denominator/congruence criterion, and discreteness of every hull-feasible unimodular solution. Preserve any nonunimodular fractional example as a local algebra control, not a full R1 witness.
3. Inspect exactly rows (65,41), (485,306), (2024,1277), (24727,15601), with u<=16000. Record eligibility for u>=512, log_2(3)<n/u<8/5 and 1/(2u)<D/3^u<12/u. Construct the deterministic growing-rise record, an interior count allocation and at most five representative legal profiles per explicitly stated policy. Verify rise set, histogram, fixed neighbor faces, the all-support sufficient proofs of R1 G1/G17/G18 and root-loss, and local two-direction determinants/width bounds at every paired corridor. G25 is licensed only at root class91 modulo108. No other anchored integer tuple is presumed or searched for. The construction's source dimension and response ranks follow analytically, not from numerical matrix conditioning.
4. On those same deterministic representative profiles, validate the F1 gap-word code and its explicitly stated F1B grid-rise counterpart (the same rows and at most five deterministic profiles per policy) for temporal lengths q=1..24 and at most 128 evenly spaced starts plus every start within 30 positions of the exceptional closing interval. Reconstruct the gap word from the mechanical factor, previous-rise counter and at most floor(q/8)+2 fall offsets for F1, or floor(q/8)+3 for the grid counterpart. Check the exceptional-window count and the stated code bound; at most 200000 window checks. Compute the exact q_* and bound F(q_*) on each fixed row, reporting whether the all-root rejection inequality fires. A non-firing finite bound does not negate its asymptotic analytic consequence. No other rise patterns, rows or root candidates are searched.

Each invocation has a 45-second limit. Emit and flush JSONL checkpoints after every 50 small systems and each fixed row; halt and preserve the first discrepancy. Counts and partial outputs survive interruption. The fourth, newly derived fixed recipe (2024,1277) is (1054+2*485,665+2*306) from G1.2; it was included before any execution, not selected after a failed search. A failed row gate is outside-domain, not a failed R1 witness. Do not replace a row or enlarge the domain after a pass/null.

## Command and outcomes

Intended command: `python3 code/corridor_arithmetic_audit.py --phase PHASE --output data/audit.jsonl` from this directory, with PHASE successively `exchange`, `ports`, and `rows`. Each phase is invoked once; exact code-only repairs or failed-phase retries are disclosed in this record. The same append-only evidence file records all phases. Deliver exact executed code, compact outcomes and source hashes before return.

Counterexample -> preserve full system and repair only the affected claim. Pass -> same-author finite evidence; analytic proofs still need independent review. Geometry/global gates pass without a common integer anchored tuple -> report exactly that boundary. A rank or unbounded integer-affine lift is never reported as a supported bounded lift.

No research computation has run at this preregistration. Environment, final counters and exact artifact map will be appended after execution.

## Pre-execution proof-precision note

Before any research phase ran, F1B was changed to use the mechanical block t-9 through t+q+2, so its code also determines the preceding grid rise. The corrected bound is 8(q+13)8^(floor(q/8)+3)+q+50, valid for q<u-50. The first published t-2 padding did not explicitly encode that earlier choice. This changes no checked row, profile, q range, or resource ceiling; the checker implements the corrected code. No numerical failure or new search triggered this analytic repair.

## Completed execution and evidence

All three preregistered phases completed once, with no exception, timeout, numerical discrepancy or domain enlargement. Python 3.13.5; Linux 6.18.44; standard library only. The executed source is [corridor_arithmetic_audit.py](code/corridor_arithmetic_audit.py); [audit.jsonl](data/audit.jsonl) preserves every emitted phase/progress/checkpoint record, including the environment and terminal counters.

- Exchange phase: 2,027 systems; 15,006 legal prefix-array visits; 1,972 unbounded integer-affine lift checks; 0.550142107 seconds.
- Port phase: 20,736 systems; 26 hull-feasible controls, four of them unimodular; exact denominator/congruence and discrete-support assertions passed. Its retained fractional example has nonpositive/zero local port data and is explicitly an algebra control, NOT a positive cycle or R1 witness. Elapsed 0.387562917 seconds.
- Rows phase: four fixed rows, both registered policies, 40 representative profiles, 112,455 decoded regular windows and 1,005 paired-direction determinants; 6.642667382 seconds. All eight record recipes have an all-support sufficient certificate for the listed global/metadata screens at the conditional root class91 modulo108. Only (2024,1277) satisfies G1's full sufficient analytic row gate. No arbitrary anchored integer tuple was searched or found. NONE of the finite factor bounds fires, and no numerical zero exclusion is claimed.

The row (2024,1277), derived before execution from the prescribed convergent combination, has R=148, histogram(640,637), N=683 free source positions, source dimension682, response rank148 and generic same-response source-fiber dimension534 on the greedy face. The checked mechanical integer ceiling is153504. These are geometry and exact envelope checks, not a full R1 integer witness.

Source SHA-256 `d5991f5bc2e469b0761b2298e407acd06c36525055e13ab36354913b1dfbed97`; source Git blob `444f54b0654698e11848b4d638b878d0b987cb56`; full JSONL Git blob `5543e64dcd49b8ba20bf9b964c4c6d8077bc65a6`. No unavailable raw evidence is needed: the exact code regenerates every compact outcome. Console redirects duplicate the JSONL and are not a distinct evidence premise.

F2's general rise-context lower bound was derived analytically after this audit and was NOT presented as another executed phase. The asymptotic existence/exclusion and full source-image statements use their written proofs; these bounded author checks are not independent mathematical review or canonical promotion.


## Additional preregistration — exact SG4 image, before execution

Authority: same active TIGR1/02, narrowed by TED1/05. No new row or root search. This phase is the first execution for BL-P--BL-C and must remain distinct from the completed exchange/ports/rows phases.

Use a NEW exact standard-library file `code/bounded_image_audit.py`, command `python3 code/bounded_image_audit.py --output data/bounded-image-audit.jsonl`. Domain: m=3,4, every mechanical coefficient-ratio pattern B_j/A_j in {2/3,4/3}; normalize A_j=1 by an exact diagonal coordinate change. Enumerate the ACTUAL legal prefix-count vertices (7 and19 respectively), compute all image facets by exact integer cofactors/orientations, and compare the closed parity-box criterion against those independent facets on the five-coordinate grid {-r_j,-r_j/2,0,3/2,3} in scaled innovation coordinates 3d_j. Include the explicitly stated odd-exchange target and the zero target for each pattern. At most24 coefficient patterns,12000 targets,65000 facet candidates and1500000 vertex/facet dot tests. For every accepted target, verify the returned p,q, source means, balance and EVERY parity inequality by exact rational arithmetic. Preserve the first disagreement and halt.

Separately for m=1..8, compare all legal count allocations sum t=m with the degree projections of all oriented matchings on m labels; at most100000 matching visits. This checks the exact object identity, not a numerical approximation to the R1 hull.

Emit and flush a JSONL checkpoint after each coefficient pattern and each m; one invocation <=45 seconds, with progress and partial results retained. No installation, external model, generic LP package, new roots, rows or global-gate census. If the phase exceeds a cap, stop with a partial report; do not enlarge the domain. The written analytic proofs remain the theorem basis. No execution of this new phase has occurred when this addition is published.

## Completed focused bounded-image audit

Preregistration and full analytic partial were published before this phase at `2eb9c9fff34e58162cce00106905d5fd9a24fd97`; run blob `86fe2e5b74f2caf00dc4d183e6ac282715f76c7b`. The one new invocation completed in3.666504944999815 seconds, without failure, timeout, code repair or domain enlargement. Python/platform are recorded in the first JSONL row.

[Exact source and callable criterion](code/bounded_image_audit.py) and [complete checkpoints](data/bounded-image-audit.jsonl) are delivered. The comparison used the actual legal innovation vertices and their separately enumerated exact facets, not the claimed criterion as its own oracle. All24 ratio patterns at m=3,4:11,035 targets,1,584 accepted common-source certificates,9,195 correlated-envelope rejections and256 empty-parity-box rejections. It checked62,296 candidate facets,1,153,816 vertex/facet dot products and91,035 target/facet products. All12,022 nonzero extremum repairs and11 explicit1/7 odd-exchange gaps agreed. The separate matching-object audit visited7,688 oriented matchings at m=1..8 and reproduced all legal prefix-count vertex sets. **Zero discrepancies.**

For every accepted target the checker verifies exact probability rows, balance, the required common innovations and every parity inequality. These certificates are on the declared bounded image, NOT numerical integer-root R1 witnesses. The audit did not evaluate a new row, enumerate any root, or infer uniform root existence. It is a same-author check using an independent exact-facet method, not independent review or canonical promotion.

Executed source SHA-256 `4bf9831ca7bfaebf35578de6a3b1a13981c1261254ce1e422d524fab3bb8574e`; source Git blob `e57a30393f6564f38a273205d6682c9a29a95211`; full output Git blob `1f8872623441cd5f1261f0ced306e6b37897872f`. Both uploaded blob hashes agree with the local executed bytes. The earlier three phases and their original evidence remain unchanged. All analytic claims retain the written proof and independent-review boundary.
