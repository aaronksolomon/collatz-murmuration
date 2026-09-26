# Independent IBEX3 P2b audit — preregistration

Owner: [TIGR2B/02](../2026-09-25-cr05-TIGR2B-02-rev.md).  
Created: 2026-09-25T22:31:08-07:00 (America/Los_Angeles).  
Status: registered before execution. Source: IBEX3/01 blob `181997e7f7ddf4e299bbeeb51cf31fe1b8151f67`, P2a/P2b. Existing CPython 3.13.5, exact integers/Fraction, standard library only.

## Fixed domain and predicate

Exactly two open deterministic K=2 profiles: RR-R50.3's 42-edge released word with rise offsets (0,9,16,24,33,40), and the same profile after prepending the canonical a=0 edge at height zero. Fix heights one at each rise+1 and rise+2, zero elsewhere in the respective window.

Check the literal released root 10624980849223765687, B_T=1414837382083929560497, total exponent 66 and translation period 3*2^68. Check the literal canonical root 203848590685717727695, B_T=2939093753299371480203, total exponent 67, period 3*2^69, and first-rise relation (3x+1)/2=305772886028576591543.

Recompute all trajectories directly by exact integer transitions; all original in-window anchor PRE/SUC predicates, common K=2 innovations, observed 11 endpoints and OddNext/anchor injection. Check translated k in {0,1,2,17,1000}. Compute EVERY pairwise affine crossing parameter, at most 946 pairs per family, and test the author's stronger absence of nonnegative RATIONAL crossings. Do not substitute a mere absence of integer collisions for that stronger literal claim. Preserve any failed assertion and restrict the disposition rather than expanding the domain.

The omitted gates remain cyclic closure, original global root windows, full-row support/histogram/screens, and any original predecessor outside the open path. No periodic R1 witness is sought.

## Limits and artifacts

One bounded invocation, exactly two profiles, five translated parameters each, fewer than 2,000 crossing pairs total. No root interval scan, candidate search, new row, outside job or dependency installation.

Command: `python code/independent_ibex_audit.py --output data/independent-ibex-audit.json`.

Deliver the exact checker and complete compact JSON, then append actual times, counters, failures and review disposition here and in TIGR2B/02.
