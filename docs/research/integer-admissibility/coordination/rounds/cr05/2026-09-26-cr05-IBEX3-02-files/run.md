# IBEX3/02 — independent height-one periodic-return audit

Registered: 2026-09-26T08:24:07-07:00 (America/Los_Angeles), before research execution, commit `f9be8b35037607bb5a1888476c2e2c94751a16fc`. The initially typed 08:28 header was corrected to this GitHub commit timestamp; the preregistration ordering is unchanged.  
Owner: [IBEX3/02](../2026-09-26-cr05-IBEX3-02-work.md).  
Environment: local container, CPython 3.13.5, standard library only; no installation, external jobs or paid services.  
Status: first execution complete; second, narrower discriminator registered below.

## Domain and exact question

Reconstruct all height-one all-rise returns on the SINGLE core row (n,u)=(65,41), in the enclosing root interval ceil(m_mech/2) through floor(m_mech). Both terminal gaps g=1,2 and all possible rise positions must be included. No extension to other rows is authorized by this run.

The first comparison is IBEX-H1-RETURN/R1: LYNX2 H1-RETURN/R0 with G25 omitted. Retain one root across the chronological graph, exact first-rise collars, original odd/unit rise states, same-plateau simultaneous PRE/SUC filtering, positive Green state cap and root-pinned terminal normalization. Other omitted global R1 clauses remain omitted. A passing path is not an R1 witness. The test asks whether the larger G25-free comparison already has empty return; if not, preserve its paths before any tighter test.

Implement independently from the mathematical recurrence, WITHOUT reading or importing LYNX2's implementation. Reconstruct all local plateau endpoints by rational affine recurrence, not copied coefficient tables. A second internal coefficient identity may check the recurrence but is not claimed as an independent author review.

## Limits and checkpoints

- Exactly one row, at most 1000 root/terminal pairs, 10000 reachable nodes and 1000000 tested endpoint candidates.
- All arithmetic exact integers/Fraction; no floating-point exclusion.
- At most 45 seconds wall time per execution, three executions maximum for a diagnosed failure or tightened registered comparison; record every execution and do not silently increase bounds.
- Preserve every root/terminal disposition, first node, reachable node/edge sets and terminal returns. Preserve source-only and semantic scope in the output.
- Optionally check the analytically derived spacing-two transition (9r+5)/8 on this row's legal 101 mechanical cells for odd unit r<=4095, and chain lengths at most six. This is a local arithmetic cross-check, NOT a root census or a periodic witness.

## Command

From this directory:

```text
python3 code/independent_periodic_return.py --output evidence/independent-periodic-return.json
```

A terminal JSON must record Python version, exact row/root data, all counters, comparison label, rootwise graph traces, and failures or nonempty returns. Code and output will be published under the linked paths. The analytic same-source inclusion, not an empty search alone, supports any rejection statement.

## Execution 1 — completed before the following amendment

Exact G25-free result: 72 root/terminal pairs, 48 with unit terminals, 27 pairs with a first node, 102 reachable nodes, 99 edges, TWO terminal returns. The only returning paths are root 487, g=1, rises at 1 and 3 with states 731 and 823, closing at terminal 649; and root 703, g=1, a single rise at 1 with state 1055, closing at terminal 937. These are convex OUTER paths, not R1 witnesses. This falsifies the hoped-for emptiness of the G25-free local periodic graph; no accepted LA4 result is contradicted.

Counters: 1590 endpoint candidates, 3160 cached plateau computations, 102 terminal tests, 2571 prefix positions, 37227 assertions; 0.397 seconds. The optional spacing-two audit tested 10912 entrances in 16 mechanical cells and accepted 1360 links, all agreeing with the residue class r=27 mod 32. No assertion failed.

## Registered execution 2 — shared-histogram discriminator

Before executing a tightened test, retain the first output as `evidence/open-periodic-first-run.json` in the container. On the SAME graph and bounds, enumerate all paths reaching a terminal (hard cap 1000 paths); record every path and its allowed plateau sets. In each returned path determine which corridors have more than one allowed K. When only one corridor remains variable, the common record histogram fixes its K profile-by-profile, because every other height is fixed. This is the RR-R48.2 conservation mechanism, not a new observation or G25 test.

Test every remaining allowed K in that one corridor for EXACT attainment of its endpoint state. Record the two adjacent K values bracketing the target, their exact rational gaps, and the absence or presence of an equality. Do not conclude rejection if more than one unresolved corridor occurs; preserve that case as pending. This adds at most 100 local plateau tests, not a new row or root range. A completed rejection would independently establish LA4 through periodicity plus the common histogram, without using G25. The revised comparison is IBEX-H1-RETURN/R2; R1 output is not retroactively changed.
