# ORCA3/02 — targeted periodic plateau compatibility check

Registered: 2026-09-26, America/Los_Angeles, before research execution.  
Owner: [ORCA3/02](../2026-09-26-cr05-ORCA3-02-work.md).  
State: not executed at registration.

## Changed discriminator after peer checkpoint

IBEX3/02 independently owns the complete G25-free all-rise graph reconstruction. ORCA3 will not duplicate that implementation. Instead test a single analytically selected possible periodic false return, and identify its first missing full-R1 compatibility. This concerns periodic common-source behavior, not another open trajectory or a larger row census.

## Domain and exact predicates

Fix ONLY `(n,u)=(65,41)`, original root `x=703`, terminal gap `g=1`, and one rise at phase `p=1`. Enumerate the at most 38 legal high-plateau lengths on the corridor from phase 1 to the original terminal phase 40. Each profile is high exactly at phases 2 through 1+K and is zero elsewhere. Check legality, exact rise set, terminal height and the original SUC/PRE height masks against the same tuple `(x_0,x_1,x_2,x_40)`.

Use the exact periodic Green numerator for each profile. Test whether root 703 lies strictly between two allowed plateau roots; if so construct an exact rational mixture and check the full cyclic recurrence, all original integer states, source supports, both original injections and original observed `11` cylinder. Record exact support weights and histogram statistics. This is NOT declared R1 admission: common fixed histogram and all named global screens must be audited separately.

A second test, only if that first mixture exists, intersects root 703 with each pair of allowed plateau roots (at most 38 choose 2 pairs), computes the minimum and maximum possible EXPECTED plateau length, and checks whether an integer lies strictly between those extremes. If so, combine the extremizing two-pair mixtures into one at that integer expectation (at most four atoms) and repeat the exact checks. This distinguishes an integral expected histogram from one common fixed histogram. Do not silently broaden the root/row/domain if the tests fail.

For every allowed plateau length, check whether its own periodic root equals 703. This is the deterministic-realization check only for the ONE-RISE observed skeleton. It does not check all other rise placements on the row.

## Execution and limits

Command: `python -S code/periodic_plateau_audit.py > evidence/periodic-plateau.json` from this files directory. Python standard library only; exact integers and `fractions.Fraction`; no network, dependency installation, model call or external job. One execution with a 30-second timeout; a failed assertion stops the run and is preserved. At most 38 profiles, 703 pair tests, four support atoms per certificate, and 41 cyclic response coordinates per source. Output progress after profile checks and after each source certificate. No row scan or graph search is authorized by this record.

Preserve script, SHA-256, compact exact JSON, terminal counters, and any failed hypothesis. Computation is supporting evidence; the semantic inclusion and failed-gate proofs belong in the owner contribution. Mathematical or byte corrections require a documented append before re-execution. Ordinary file/hash/publication checks are not research execution.

## Completed outcome and publication receipt

Appended: 2026-09-26 08:40 -07:00. Registration was published at commit `3e01a4a4674259885131d73e074e684905f14234` before execution. Python 3.13.5 completed the declared fixed-row/root run with exit zero: start `2026-09-26T15:27:36.565128+00:00`, finish `2026-09-26T15:27:36.582749+00:00`. The absolute-path invocation in the local owned workspace is equivalent to the registered relative command; no dependency or numerical-limit change was made.

Terminal counters: 38 legal profiles; 36 simultaneous-local-mask lengths (`2..37`); 630 distinct pairs tested, 308 bracketing root 703; no deterministic allowed profile at root 703. The two-atom periodic source passed the full 41-coordinate recurrence/closure, original odd-unit/distinct tuple, original source equalities and predecessor masks, both original injections and the observed two-step cylinder. The unchanged PS candidate root interval also passed.

**Useful failed hypothesis:** the feasible expected high-count interval is strictly inside `(15,16)`. It contains no integer, including its endpoints. The proposed integral-expected-histogram certificate therefore does NOT exist on this registered skeleton/root. The script records it as null rather than expanding the search domain. A common fixed histogram is consequently impossible. These outcomes do not assert admission to frozen R1 or enumerate other rise placements.

Delivered artifacts:

- [Exact independent checker](code/periodic_plateau_audit.py), commit `d7ad561186d73d21cd482d27ed8ec9c409aef4fa`; 6491 UTF-8 bytes, SHA-256 `2d28dcbda696569860d573afea004643c6b4e91dc17840539ad221ad0b593c3c`, Git blob `5b8f07bb817c41d83ba6a175ba649187ec99ff61`.
- [Full exact JSON](evidence/periodic-plateau.json), commit `c30218ad6bdd4acdfdf0b21646d5547f86941ad8`; 5533 UTF-8 bytes, SHA-256 `968fdf40c4602ae8cfbfceaf2440bc0a0f77215df5af6ac87150adbd87a91d2d`, Git blob `8b6bf7603f5c6b81fab7c01f33de69f30310f38d`.
- [Periodic-control proof and integer-free envelope](results/periodic-histogram-control.md), including the reduction of linear extrema to the exhaustive pair certificate.
- [Analytic OC6/OC7 consequences](results/terminal-collars-and-occupancy.md). OC7's all-root arithmetic argument is analytic; it is not a computational extrapolation from this single root.

The published code and evidence blob hashes were verified against the actual executed local bytes. This is an author-run exact certificate, not an independent review of OC6/OC7 or a replay of LYNX2's full graph. Original G25 was not tested by this script. Its separate semantic effect is now documented in OC7: the source control fails its terminal floor, and every height-one full-R1 record at root 703 is excluded by the forced-tail unit contradiction.
