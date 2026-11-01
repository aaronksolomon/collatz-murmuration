# QUARTZ2/02 — Preregistered exact first-hit root-cap scalars

**Registered before any execution of this calculation.** Owner: QUARTZ2,
continuing token QUARTZ2-63ce17aa-9aea-4043-875c-b711467f2523. Date:
2026-10-31 America/Los_Angeles. This is the next discriminator in QUARTZ2/02
Entry 4. The previously published /01 computation is a separate frozen run.

## Question and authorized domain

Does the independently reviewed first-hit component-capacity defect floor,
inserted into the SAME actual cycle's endpoint equations, improve the adopted
SRNP root cap? Do not treat an improved cap as target exclusion.

The complete calculation domain consists of exactly eleven count pairs:

- One full-period pair (N,A)=(10456,6597).
- Ten proper pairs (N_i,A_i)=(485+1054i,306+665i), i=0,...,9, with their
  prescribed complement j=9-i. i=0 is a comparison control already excluded
  by SRNP-R4; it is not a surviving branch.

There is no enumeration of roots, parity words, histories, trajectories,
cycles, local minima, alternative rows or longer horizons. The at-most-6597
term integer recurrence below is scalar arithmetic for these fixed counts.
No floating logarithms are proof inputs. No Lean or formal checking,
installation, paid job or external computation is authorized by this run.

## Exact premises and predicates

Use the frozen input values in `inputs.json`. The owning mathematical claims
are QUARTZ2/02 Q3-D.5--9, independently reviewed in `defect-review.md`, and
SRNP-R1/R2/R4/R5/R8 at blob 94c51247dee8be2cc1463d585cac57c8612497fb.
The new scalar formulas receive a separate noncoauthor scope check and
independent implementation. Neither program may change the analytic premises.

For j=0,...,6596 obtain f_j=floor(log2(3^j)) by integer bit length (or exact
integer power comparisons), and compute F_A=sum_{j<A}3^(A-1-j)2^f_j.
An allowed recurrence is F_{A+1}=3F_A+2^f_A. For each declared pair verify
2^(N-1)<3^A<2^N. Put D_A=2^N-3^A and D=2^10456-3^6597.

For each proper block use exactly

    r_i = ceil((N_i-44)/23),  L_i = r_i/12,
    U_i = F_Ai - 3^Ai L_i.

The full-first-hit word has the extra SRNP-R5 premise and uses r>=454 and
L_full=303/8. Record the weaker generic full count as a comparison only.
Do not apply 303/8 or the height-one exclusion to a proper block.

For a proper minimum-rooted first block P of counts (N,A) and its actual
return S of counts (M,B), evaluate exactly the strict rational ceilings

    m < (3^B U_P + 2^N U_S)/D,
    y < (3^A U_S + 2^M U_P)/D,
    m < (U_P - 4*2^N)/D_A,
    y < (U_P - 4*3^A)/D_A.

The latter two use the existing actual gap d=y-m>=4. Retain separate
component ceilings. For the full first hit evaluate m=c<U_full/D.

For every strict rational bound x<p/q in lowest terms with q>0, its exact
integer ceiling is (p-1)//q. Check that this integer is strictly below p/q
and that the next integer is at least p/q. Then take the largest permitted
integer at or below the ceiling, in residues 7 or 11 modulo 12. SRNP-R1
licenses these residues for both actual entrances m and y, and hence c.

Intersect only logically compatible caps on the same variables. Retain old
m,c<=960407 and y<=961387; identify c=y for i<=4 and c=m for i>=5. Propagate
the existing 4<=y-m<=980 by at most four deterministic algebraic rounds:
m's ceiling may be lowered to y's ceiling minus 4, and y's ceiling may be
lowered to m's ceiling plus 980, with permitted residue rounding. No search
over possible m,y,d is performed. Any extra component bound must be shown
explicitly and separately, not introduced by changing the calculation domain.

For comparison, also record the unpenalized paired envelope from F_A,F_B,
the full-first-hit F_u/D envelope, and the adopted global cap 960407. Compare
full-first-hit improvement against its own stronger existing envelope as
well as the global cap. The result is a cap, not a certificate of a jointly
attained pair, a native middle, or exact return.

## Commands and resource envelope

Working directory for both runs is this owned evidence directory. The primary
program is `check_root_caps.py`; the separately authored reproduction is
`verify_root_caps_independent.py`. The exact commands are:

```sh
timeout 30s python -u check_root_caps.py > run.log 2>&1
timeout 30s python -u verify_root_caps_independent.py > independent-run.log 2>&1
```

Each program also limits its own address space to 512 MiB and alarms after
30 seconds. Only Python's standard library and exact integers/rationals are
used. One primary execution and one independent execution are planned. A
code correction may be rerun only after preserving the failed code/log and
appending the precise fault and unchanged-domain correction here; no automatic
retries or widened domain are authorized. File integrity hashing, source reads,
format/link checks and comparison of the saved receipts are ordinary evidence
maintenance, not additional numerical research runs.

The primary program writes `receipt.json`; the independent program writes
`independent-receipt.json`. Both preserve counts, defect floors, all component
integer caps, residue caps, final branch caps, strict-bracket check results,
and stable hashes or exact representations sufficient to reproduce the large
integer expressions. Compact receipts need not dump every thousands-digit
numerator: complete inputs and exact code must regenerate them. The programs
print readable branch tables into their respective logs.

## Adverse outcomes, stopping, and preservation

- A failed first-hit/power predicate or arithmetic assertion stops that run.
  Preserve partial output; do not repair a theoretical premise in code.
- If the new caps do not improve an already adopted applicable bound, record
  the null result and the strongest comparison. Do not enlarge the domain.
- If the independent outputs disagree, preserve both, classify the exact
  discrepancy and repair only the affected implementation/proof after review.
- A cap below an existing lower bound may justify an exclusion only after
  separate scope review; no such outcome is presumed.
- If all surviving branches retain nonempty bounds, report the refinement
  and its surviving freedom. Do not claim that the capacity budget is exhausted.

Preserve this preregistration, exact `inputs.json`, both source programs,
both receipts and logs, source/review pins, SHA-256 hashes, and any failed
version. Publish them within this owned folder through authorized Contents
operations. No peer, canonical, frozen /01 or unrelated file may be changed.

## Execution record

Not executed at registration. Append the actual receipt and disposition here
after execution; do not rewrite the registered domain or adverse outcomes.

### Stage 1 executed and independently reproduced

Both registered commands completed once with exit status 0, without a failed
version, rerun, domain change or installation. The primary implementation used
the incremental F recurrence; the independent implementation used the direct
odd-position sum with exact powers. The independent author did not read the
primary implementation before its execution. Both ran only the registered
eleven count pairs and bounded algebraic cap propagation, with their internal
30-second and 512-MiB limits. There were zero native trajectory transitions or
enumerated roots/words.

Both implementations give m<=c<=937687 in every target branch, full-first-hit
m=c<=937063, and other proper endpoint y<=938171. No previously surviving
branch is excluded. The earliest i=0 control remains previously excluded by
SRNP-R4. The full-first-hit baseline has unpenalized integer cap 959978 and
permitted-residue cap 959975, so its new cap is compared with that stronger
existing envelope as well as the adopted global 960407 cap.

| Preserved evidence | SHA-256 |
|---|---|
| check_root_caps.py | 287c6cbe4f747e219ff6edf88360577ee027ea5df1e9c8b6043d5a006f735143 |
| receipt.json | 2e69d16d88108ce08d9bc526d4bf21e34de3b86b4be81bac1f32034538f423ab |
| run.log | 5edce21d9fc4c5aa7583bc4a8eb1e2bbb2ba423efe711f8f6ca815a13e2eaaa6 |
| verify_root_caps_independent.py | 2b4c87e9d1625cd1a3b214031518c924a1cbb8cf2c2ac1c9fab56fd9728be5fb |
| independent-receipt.json | f6a34d1ebd6972f5a88e5e14bfe1a3bdd757e0d99de0d1a4ded98389fc407c98 |
| independent-run.log | 92a4777a302dbcbf4fd85dbc4fbb13d4c00d48509012fe90879329692b485747 |

The original registration before the "Stage 1 executed and independently
reproduced" heading remains byte-for-byte unchanged. Its SHA-256 at execution was
25489dba84b40f50375e3b57e4ef98db92092d9f3c199ecaf99a03adc5cde3d5.
The original input file remains byte-for-byte unchanged.

## Stage 2 preregistration — complete conservative resolution-depth comparison

**Registered before any stage-2 execution.** This is a new theoretically
specified discriminator, not an automatic expansion of the stage-1 run.
`multiplicity-source.md` (SHA-256
17d6886307c9c10a38e81180819fa7bf6ae05531defd9f7d6bab96d0400abb6a) proves an
arbitrary-depth local component bound; `multiplicity-review.md` (SHA-256
28a698f8291708aa645902ff05b9cd154b93593f306b4f9c697ea4dfa9c38f87) independently
accepts its exact source. The uniform width uses the OLD adopted cap, so
stage-1 cap values are comparisons, not feedback premises.

### Domain, predicates and exact formulas

Keep exactly the eleven count pairs and all endpoint/gap/residue equations
of stage 1. Add exactly depths b=1,...,21 to compare their analytically proved
capacity bounds. There are 231 count-depth evaluations. No new count row,
root, parity word, native path, observation horizon search or cap feedback
is included. For b>=21 the reviewed formulas are nonincreasing, so the
finite depth set covers the maximum over every positive integer b within
this conservative common-interval model.

Read the unchanged `inputs.json` and the new `capacity-inputs.json`. Put

    W = 1929371,
    K_b = ceil(W/2^b),
    T_b = K_b - floor(K_b/3).

For each proper count pair evaluate the exact integer lower bound

    R_b = max(0, ceil((N-b-1-(b+1)*T_b)/(b+2))),
    R = max_{b=1,...,21} R_b,
    L = R/12.

For the full-first-hit pair use only its separately licensed stronger premise:

    R_b_full = max(2, ceil((N-1-(b+1)*T_b)/(b+2))),
    R_full = max_{b=1,...,21} R_b_full,
    L_full = R_full/12 + 1/24.

Record every exact score, its ceiling/clipping, all maximizing depths, and
the depth-21 equality with the corresponding stage-1 slot bound. Inserting
R in L prices the SAME defect once: no sums across depths or with stage-1
defects are allowed. For both proper and full branches use exactly the
same strict numerator bounds, four-unit lower gap, old caps, canonical
orientation, residue rounding and at-most-four algebraic propagation rounds
as in stage 1. Retain the original independent first-hit power checks.

The primary may reuse unchanged, hash-pinned stage-1 helper definitions and
generate the stage-1 and stage-2 scalar caps from one shared F recurrence.
It must not call the stage-1 script's main function or overwrite its receipt.
The independently authored stage-2 program may reuse its own stage-1 exact
arithmetic helpers, while preserving independent implementation of the new
depth formula and its final caps. It may not read/copy the primary stage-2
implementation before execution. Record both the new program hash and any
helper-program hash used. No source code may be changed during execution.

### Commands, limits, adverse outcomes and preservation

Run once per implementation from this same owned evidence directory:

```sh
timeout 30s python -u check_capacity_depths.py > capacity-run.log 2>&1
timeout 30s python -u verify_capacity_depths_independent.py > capacity-independent-run.log 2>&1
```

Each program enforces 512 MiB address space and a 30-second alarm internally.
Only exact standard-library integer/Fraction arithmetic is used. Primary
output is `capacity-receipt.json`; independent output is
`capacity-independent-receipt.json`. Both logs print compact count-depth
winners and complete final branch caps, and receipts retain all 231 scores.
The saved stage-1 evidence remains unchanged. No automatic retry or widening
is authorized; a fault requires preserved failing evidence and an appended
unchanged-domain correction before any rerun.

Adverse/null outcomes are explicit: any failed count, dominance, bracket,
resource or independent-agreement check stops the affected calculation;
no improvement means a recorded null; unchanged live branches remain live;
a purported exclusion requires a separate scope review. The deeper issue
of actual compatible representatives is not decided by a capacity ceiling.
Completing this finite depth comparison does not license an address/root
census or an inference that the ceiling is attained.

Preserve both programs, any imported helper source, both unchanged/new input
files, all receipts/logs, mathematical source/review hashes and actual
execution disposition. Stage 2 is unexecuted at this registration.

### Stage 2 executed, independently reproduced and closed

Both stage-2 registered commands completed once with exit status 0 and no
fault, correction or rerun. The complete 231-score comparison strengthens
the universal cap to m<=c<=933143 and the other proper endpoint cap to
y<=933239. Full first hits require R>=580 and Delta>387/8, with m=c<=930707.
No previously surviving branch is excluded.

The independent saved-output comparison has zero mismatches: 231 rows and
1617 common score fields; all eleven complete maximizing-depth sets,
selected counts and depth-21 recoveries; all defect fractions; all proper
component/final caps and full-period caps. The two implementations document
different numerical fingerprint encodings (primary with LF, independent
without LF); those different strings are not treated as comparable hashes.
The meaningful exact values and bracket checks agree.

| Preserved stage-2 evidence | SHA-256 |
|---|---|
| check_capacity_depths.py | 77b5dc1bf649beb8ef62c1f64f1246bc52ca9da31062723c5a4eeeecac48ce28 |
| capacity-receipt.json | 8016679459e30d691c97476526f2c38e585be4c130937c882b16da58b38acb17 |
| capacity-run.log | 719d66ce45a15dbb334fb210eec79fe021b2fe83c6a5939233daa5be0f865ea1 |
| verify_capacity_depths_independent.py | 3f90b8f8cdcd0532124d23c4e0de816f67aea72f8ec43c71bb764b381d634fd5 |
| capacity-independent-receipt.json | 6047f7fc1cb319dca96988826a2673f2aa02c4e3105497cb037153be3aa44cee |
| capacity-independent-run.log | be9d8050cbe0542ec87da2f56ebd5c74ebddd7cf286979ac44eb5ae743ef8d44 |
| capacity-independent-comparison.json | 5ecade1fb7cbbb3c2580788df8ee5973f0bf9301fce9c6f1000145ffe62edab9 |
| capacity-review-qznum2.md | 74cc538ce40481c1c66c5cdf7b994668e9f0f3b664fdf76e2415ac9d0cd2baab |

Both mathematical and arithmetic scope reviews are accepted. The selected
depth set is complete only for the stated conservative width/occupancy
projection; actual interval-phase/address refinements and cap feedback were
not executed. The analytic scalar witness in QUARTZ2/02 Entry 8 proves why
the projected budgets alone leave every previously surviving branch open.
It does not supply an actual word, trajectory or cycle.

All four research executions in this invocation are now complete: one
primary and one independent implementation for each of two preregistered
scalar stages. There were no native trajectory updates, root/word census,
extra row, installation, paid job or formal check. File reads, receipt
comparisons, source integrity checks and publication maintenance are not
additional research executions. No pending job or automatic extension is left.

### Replaying the frozen programs without changing this journal

The independent programs intentionally pin the exact registration bytes
seen before their respective runs. This journal subsequently appends their
outcomes, so a replay must use the correct registration snapshot in a
separate fresh directory, with that snapshot copied as `run.md`:

| Snapshot | Exact registration SHA-256 |
|---|---|
| stage1-preregistration.md | 25489dba84b40f50375e3b57e4ef98db92092d9f3c199ecaf99a03adc5cde3d5 |
| stage2-preregistration.md | 26c9f6525144195547cf16c08af3d63138ab8da8f6dc068beada1838f0d0fc78 |

These are exact saved input bytes, not rewritten registrations. A stage-1
independent replay needs its program, unchanged `inputs.json`, and the first
snapshot as `run.md`. A stage-2 independent replay needs its program, its
frozen stage-1 helper, both input JSON files, `multiplicity-source.md`,
`multiplicity-review.md`, the PUBLISHED `independent-receipt.json` as its
hash-pinned stage-1 input, and the second snapshot as `run.md`. A newly
generated stage-1 receipt can have different timing metadata and is not a
replacement for that pinned historical input. Preserve it separately.

The primary stage-1 replay needs its program and `inputs.json`; primary
stage 2 additionally needs `check_root_caps.py` as the frozen helper and
`capacity-inputs.json`. Keep the matching registration snapshot with each
replay for provenance. In every fresh replay directory omit the intended
new output receipt/log before using its registered command. Do not overwrite
any published evidence, modify executed code to bypass a hash pin, or run
another research replay merely to align metadata. No such replay was
performed during this handoff.
