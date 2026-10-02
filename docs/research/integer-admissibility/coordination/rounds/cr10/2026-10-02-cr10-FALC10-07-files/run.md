# FALC10-FIXROOT-1 — bounded exact replay preregistration

Owner: FALC10/07, continuing token `FALC10-54d00820-15c4-4683-a855-098b3e5315e7`.
Date: 2026-10-02. Current status: **completed once; all assertions passed**. The original preregistration and subsequent execution receipt are preserved below.
Theory: [F8](results/fixed-root-elimination.md), first commit `fbb893a1d32a5c821520aa04022ff4aee384e6c5`; [F9](results/genealogy-isometry.md), first commit `2f8308be301c252d6ddbb533716cdcfde4fed77c`.

## Question, exact inputs and omitted premises

Validate the fixed-root factor decoder against the independent rectangular-divisor decoder, and test genealogy equivalence/isometry on three predetermined resegmentations of existing controls. This is not a new row census or a search for a nontrivial cycle. The full finite fixture spaces below, not a selected successful tuple, are compared.

Fixtures, in this order:

1. A: block gaps `(0,1)`, `(0)`, `(0,2)`; fixed first entrance 11; known control entrances `(11,247,371)` from FALC10/03 and /05.
2. B: block gaps `(0)`, `(0,1)`, `(1,1)`; fixed first entrance 7; known control entrances `(7,155,385)`, a connected ordering of the ORCA/PUMA control read in the prior pass.
3. C: block gaps `(0,1)`, `(1,1)`, `(0)`; fixed first entrance 155; known control entrances `(155,385,7)`, the same assignment cyclically reordered as in F9.

All have `(n,u,z)=(8,5,3)`; maximum block length is two odd steps. A and B have legal canonical height coordinates at their displayed phase zero. C's marked entrance is not a canonical root; no same-root CBR license is inferred for that rotation.

For each fixture enumerate every factor allocation `a*b=U`, `c*e=V`, `v2|C2`, `v3|C3` (40 total planned tuples), reconstruct F8's d,f exactly, and apply reducedness, actual branch, three-free, source/image injectivity checks. Independently enumerate every positive divisor pair of `U*V*B2*B3*C2*C3`, reconstruct the two entrances by the rectangle equation, and apply the same gates. Compare the entire resulting sets before and after genealogy and window filtering; an absent control or set disagreement is a failure, not a reason to change inputs.

At depths k=1,2,3,4, compute incoming residues independently by unrolling the actual preceding k gaps modulo 3^k at every source phase. Compare this direct condition with F8.7. Where the root condition passes, check F9.5/F9.7 and the strict short-window implication. In fixture C require the expected distinction: root compatibility at k=2, failure of all-phase incoming k=2 for the known control.

For the product map, enumerate every unit modulo 3^k for k=1,2,3,4; verify bijection and exact inverse. Compare all unordered pairs of units modulo 27 for the predicted truncated valuation equality. The congruence checks operate on residues, not invented positive trajectories. Include the K<=0 rejection with the fixed A gaps but root 3 only if its actual first block is valid; otherwise record that root as a rejected branch fixture, not a valid counterexample. No unbounded root search is authorized.

Retain two explicit window readings: a synthetic common interval `(5,1000)` for all observed source/endpoint values; and, for A/B only, the exact necessary source-and-endpoint ceilings `x < 2^(L_phase+1)*Lambda*r` at the displayed canonical root. The latter is only the named CBR window, not every cycle prior. Record the adopted 2^71 basin as failed for the small controls. No control is described as full-prior J2 or as a cycle. The theorem permits arbitrary supplied windows; the toy interval is explicitly not licensed CBR data.

## Limits, environment, command and checkpoints

One CPU process, Python 3.13.5, standard library only (integer arithmetic and fractions.Fraction); no network, new dependencies, parallelism, external jobs or paid services. Hard limit 5,000 counted tuple/divisor/residue/pair candidates in this one run, 40 seconds internal wall limit (below the host's 45-second limit), integer divisor target <=1,000,000, genealogy k<=4 and full odd period 5. Elementary arithmetic inside one candidate is not a second search domain. Check counters at each candidate and after each fixture. On a failure or limit, stop and preserve a partial JSON report; do not restart silently or enlarge the cap.

Publish code before execution at `code/fixed_root_check.py`. Working-container command:

```text
python /mnt/data/falc10-resume/fixed_root_check.py --output /mnt/data/falc10-resume/fixed_root_report.json
```

Publish the identical executed code and compact report `results/fixed_root_report.json`; record SHA-256 and Git blob hashes, actual counts, elapsed time and stop reason here after execution. The run occurs only after this preregistration is durable on main.

## Outcome routing

An equality/formula failure blocks only the affected F8/F9 claim and is exported with its exact tuple. Agreement validates this bounded implementation, not the general proof or independent review. Root-only versus all-phase separation confirms only the declared toy algebraic distinction. A rejected CBR/basin control is retained as a prior rejection, not credited as a new exclusion. If both complete decoders agree and the ordinary cylinder absorbs the proposed extra congruence, the next action is a precise method-boundary/prior comparison or a new zero-sensitive packet/window connector, not enlarging the finite panel.

## Completed execution and publication receipt

Execution occurred once at 2026-10-02 13:48:47 -0700, after preregistration commit `b3fb422d648b93000c5b54f60d4f17b34f929663` and code commit `3c6e301117f5ef62de1ab811a8f22c4445c88f84`. Python 3.13.5; one process; elapsed 0.0022621569999046187 seconds. No assertion failed, no retry changed inputs, and no limit was reached. Stop reason: **all preregistered finite fixtures exhausted**.

| Counted object | Evaluated |
|---|---:|
| F8 factor allocations | 40 |
| Independent rectangular divisors | 216 |
| Exact assignment/depth genealogy checks | 44 |
| Unit-residue map checks | 240 |
| Modulo-27 unit-pair isometry checks | 459 |
| Rejected root/branch fixture | 1 |
| **Total** | **1,000** |

The complete decoders agree on 8, 2 and 1 admitted actual-branch, three-free, source/image-injective exact-product tuples for fixtures A, B and C respectively. Applying the same genealogy/window predicates to these identical tuple sets also agrees. All three known controls are recovered. Fixture C retains the announced root-only/all-phase distinction at depth two. Each unit map has 2, 6, 18 and 54 distinct images at depths 1--4. The proposed root-3 K<=0 fixture fails its actual first-block gap word, and is recorded only as a branch rejection.

Every admitted A/B tuple fails the specified canonical same-root CBR ceiling. C has a noncanonical marked entrance and no canonical-window claim. Every tuple fails the adopted 2^71 basin. Thus this run supplies **zero new full-prior exclusions or full-prior survivors**. It checks formulas and scoped distinctions; the analytic absorption result, not successful tiny controls, is the scientific consequence being pursued under wave2/r1.

Delivered [executed code](code/fixed_root_check.py), Git blob `db66212a2bef6c40fe317b0260e46402bb06d3c9`, SHA-256 `abacf955e61c50748b65f41e8445ce3f5565b33ddf2b2a1a40aad1f46ec98416`.
Delivered [complete compact output](results/fixed_root_report.json), commit `6bed261ba01bbb68572c820a27ba4716a5336b78`, Git blob `0690c84ea87e585a9be7259644a34f43bd96908b`, SHA-256 `0b3a7377940e51cf1026c70a11bd9b20fba77320046c313ce426dd1df4f4b394`.

The executed raw pretty JSON is `/mnt/data/falc10-resume/fixed_root_report.json`, SHA-256 `34bd2ba051b8cf956e9dcd22b2357866225369956f967051848cc4ef1b195572`. Publication used whitespace-only compact JSON serialization; parsed equality with the raw output was verified. This formatting step was not a second research run. The local code and compact report Git blobs were matched to the remote metadata again at 13:56 -0700. The code was not altered after execution. Replay elapsed time will naturally vary; the exact mathematical fixtures and outcomes are deterministic.

No process remains running or queued. A later experiment needs a new preregistration, not an enlarged continuation of this finished fixture set.
