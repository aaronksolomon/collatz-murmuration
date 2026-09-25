# HAWK2/02 bounded exact verification run

Registered before research execution: 2026-09-25 07:40:00 -07:00 (America/Los_Angeles).  
Owner: HAWK2; active CR-04 authorization under coordination AGENTS.  
Purpose: support the analytic HAWK2/01 forest theorem and its composition with WOLF2/01 W1/W2; check an explicit geometrically nonreconstructive all-rise family. No root census, cycle search, LP search, external model call, or dependency installation.

## Domain and predicates

Fixed rows only: `(n,u)=(65,41),(485,306),(24727,15601)`. The first two are small controls, not instances of a theorem requiring `u>=1024`. No substitution or expanded row search if a predicate fails.

Use exact integers for `D=2^n-3^u`, `delta=D/3^u`, the mechanical numerator, the greedy 4/5-spaced rise schedule stopped at `T=floor(3u/4)`, and its common height-one histogram. Check at most three explicit source profiles per row, each constructed by choosing `floor(M/2)` of the `M` middle cells in five-spaced corridors.

Check legality, exact rises, common histogram and anchors, source distinctness, local-rigidity corridor lengths, one exceptional long terminal corridor, `M>=floor((R-1)/3)`, and the stated linear/exponential nonreconstruction controls. Check sufficient integer inequalities used in the SG3 global-screen argument, not floating-point entropy comparisons. Check the original g=1 root window contains an `x=91 mod 108` candidate. No integer anchor tuple or admitted root is inferred from this candidate-window check.

Set `q=floor((u-9)/12)`, `ell=floor(q*n/u)`. Check the exact supplied row-strip inequality `3*2^ell*D >= 4*(u+1)*3^u`, the actual WOLF2 threshold `2^ell*D >= 4*rho_mech`, and strict terminal-gap violation `d>3q`. These certify a symbolic implication; they do not enumerate roots or constitute independent semantic review.

## Command and numeric limits

Intended repository-root command after the checker is published:

```sh
python3 docs/research/integer-admissibility/coordination/rounds/cr04/2026-09-25-cr04-HAWK2-02-files/code/check_family.py > docs/research/integer-admissibility/coordination/rounds/cr04/2026-09-25-cr04-HAWK2-02-files/outcomes/exact-check.json
```

Environment: available container Python 3.13.5, standard library only. Limits: exactly three listed rows; `u<=20000`, `n<=32000`; at most three length-u sample profiles per row; integer intermediates under 100000 bits; one process, requested execution timeout 30 seconds. No enumeration of the exponentially many legal profiles. No material resource expansion is authorized by this run record.

Checkpoints: one completed JSON record per row; terminal summary records tested rows/profiles and whether the `u>=1024` instance passes all theorem-specific checks. On any assertion failure stop, preserve the failure, and revise the analytic claim or checker before any rerun. Code/checker changes and outcomes will be recorded here.

## Intended evidence and current state

Planned owned artifacts: `code/check_family.py` and `outcomes/exact-check.json`. Neither is asserted delivered by this preregistration alone. The checker will include exact numerator computation and sufficient screen certificates; output will contain compact numeric summaries and source-profile hashes, not giant raw source enumerations.

State at registration: not executed. Outcomes and terminal counters will be appended after execution. Analytic proofs remain primary; code and output are candidate evidence pending review.
