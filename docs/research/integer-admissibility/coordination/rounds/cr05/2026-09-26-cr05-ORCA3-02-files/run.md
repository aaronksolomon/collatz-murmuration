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
