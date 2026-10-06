# OTTR3/04 — bounded exact rapid-collar interface audit

Owner: [OTTR3/04](../2026-09-26-cr05-OTTR3-04-work.md). Recorded before execution, 2026-09-26, America/Los_Angeles. Current status: completed; original plans and subsequent outcomes are retained below. This is NOT another row-exclusion census or a full-R1 witness search.

## Domain, predicates and limits

1. Mechanical audit: all core rows with 3<=u<=100, n=u+z, 0<z<u, gcd(n,u)=1, 2^n>3^u+1 and 3n<5u. Check every cyclic phase for absence of 111 and that consecutive spacing-two potential rises have length at most three. For every pair of mechanically allowed rises separated by 2<=d<=min(24,u-1), check the exact single-plateau endpoint width is zero at d=2 and strictly below (d-2)/3 otherwise. Source coefficients use exact integers/Fraction, no logarithmic float test.
2. Exact rapid collars: all input states r in [1,65535] with r=3 mod4 and 3 not dividing r; k=1,2,3. Compare literal odd recurrences along (1,2)^k and the binary residue test r=-5 mod 2^(3k+2); verify the terminal residue modulo 4*9^k and exact changes in nu_2(r+5),nu_3(r+5).
3. Local interface strictness: the ALREADY USED row (n,u)=(65,41), all internal mechanically allowed consecutive-rise positions 1<=p<q, 2<=q-p<=40, and prospective k=1,2,3 rapid links starting at q whose end remains before u. Input r in [3,4095], r=3 mod4, 3 not dividing r. Reconstruct each local plateau transfer, original rise-end SUC, and next-rise PRE on the SAME plateau support. Count the old local outer endpoints and those also obeying the prospective rapid collar; verify OT5's branching ceiling. Preserve small examples of strict deletion and nonempty singleton selection. These are local common-source controls, not root-pinned periodic paths or full R1 witnesses.
4. Optional short-reset discriminator WITHIN this same run: enumerate all binary mechanical contexts of lengths d+1 for d=3,4,5, with rising endpoints, that are feasible for SOME phase and slope alpha in the rational OUTER interval (4/7,2/3). Decide feasibility by exact pairwise linear inequalities on phase/slope. For every single plateau compute the centered affine innovation B=C+5*2^E-5*3^d and its 3-adic valuation. The table tests a proposed reset claim; no all-length generalization is licensed by it.

## Execution and evidence

One bounded local standard-library CPython run, wall limit 45 seconds, command from this artifact directory: `python3 code/collar_audit.py --output results/audit.json`. No dependency installation, external job, network or paid call. Checkpoints after each of the four blocks; exact counters and small controls in JSON. On failure or timeout retain completed checkpoints and report the failed predicate before any revision; no silent resource expansion.

Planned deliverables: [checker](code/collar_audit.py), [JSON](results/audit.json), [terminal](evidence/terminal.txt). Append actual environment, outcome and hashes after execution. Author-run evidence is not independent review. The mathematical claims use the same original ports and mean source, not separate atom roots.

## First execution outcome

Completed under CPython 3.13.5 on Linux, exit 0, 1.086075 seconds, all assertions passed. Counters: 248 rows, 16,554 phases, 148,900 width tests (28,072 across the seam); 32,766 burst tests and 3,114 valuation identities; 179,366 local prospective-collar cases; 22 exact short-reset table rows. Of 9,705 nonempty local cases before the prospective collar, 8,869 became empty and 836 retained one endpoint. The old local endpoint count was already at most one throughout. No multi-endpoint example was found; the empty examples list is preserved rather than relabeled as such a discovery.

## Supplement registered before execution

Run one fixed, bounded check (no search or row expansion), `python3 code/reset_control.py --audit results/audit.json --output results/reset-control.json`, wall limit 10 seconds, standard-library CPython only. Verify the displayed binary valuations and bounds of ALL 22 already enumerated table rows. Verify by exact odd recurrence the SINGLE analytic control r=75643 with exponents (1,2,1,2,2), its states (75643,113465,85099,127649,95737,71803), its original-rise valuations (7,1),(4,3),(7,1), and its non-return. This is an open local control, not an R1 witness or a state admissible in the root-bounded (65,41) graph. Preserve terminal output in evidence/reset-control.txt. This extra fixed predicate tests whether the valuation ledger alone rejects the rapid/short-reset arrangement; it does not enlarge any enumeration domain.

## Supplement completion and delivery verification

The registered fixed supplement completed successfully under the same CPython 3.13.5/Linux environment, exit 0, with all 22 table rows and the single specified control verified. Its [checker](code/reset_control.py), [JSON result](results/reset-control.json), and [terminal record](evidence/reset-control.txt) are published. The control has matching initial/final valuation signatures but unequal actual states; it is explicitly nonperiodic. No further research enumeration was run.

The two JSON outputs were normalized to compact JSON whitespace for publication; parsed values are unchanged. Rerunning the scripts writes equivalent indented JSON, with a new elapsed-time value in the primary audit. The executable bytes were NOT changed: GitHub fetches returned blob `f1cfc5f70211e66224cf4ff537cfa30f2612aeee` for the primary checker and `07c8c293936812ea7616c329526aa99dd93b5ef3` for the supplement, exactly matching local Git-blob hashes of the executed bytes.

Delivered SHA256 values:

| Artifact | SHA256 |
|---|---|
| `code/collar_audit.py` | `934a4e55bfa86492d006267223f64d1674839ff44ecfc0692fa4bd9b7ddd356c` |
| `code/reset_control.py` | `55efd050f259aeb6b9b91ab1cf8f3f47645f29b42bc37766ab343273fd731a20` |
| `results/audit.json` | `04c02f672b7be4d757646b11707d1790f55398d21fa5e191c3f8fb6067cfbab8` |
| `results/reset-control.json` | `0841ee7524f9435bf79490c16ac2d77f55d6c376230e0bd33355a51ce1388d9e` |
| `evidence/terminal.txt` | `abe5061c8bc05a821ef2698c8d210723686d7447d85d78cd24c3c64798b033db` |
| `evidence/reset-control.txt` | `e8d3839144ae77817186ef7bdddf14fd0f99ed83f9a73b5955dacd709f758f52` |

The analytical consequences and their limitations are in [the collar/reset report](results/collar-reset-law.md). These completed bounded checks do not establish a periodic R1 witness, independently review the author's theorems, or enlarge the row-exclusion scope.
