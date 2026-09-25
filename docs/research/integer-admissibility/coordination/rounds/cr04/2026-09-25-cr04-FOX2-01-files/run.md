# FOX2/01 bounded research run

Created: 2026-09-25 07:38:00 -07:00 (America/Los_Angeles).  
Owner: FOX2; parent [FOX2/01](../2026-09-25-cr04-FOX2-01-rev.md).  
Status: preregistered; no research execution at this publication.

## Domain and predicate, frozen before execution

One exact standard-library Python audit, no dependencies, external calls, root census, floating-point decisions, or enlarged search.

1. Audit RABT2-C1 over odd positive X,Y <=255, coefficients c,d in {2,4}, with 3 not dividing Y. Calculate sigma=(2*c*d*Y-9*X-3)/c exactly. Whenever 1<=sigma<=2, verify sigma is an endpoint and the induced actual middle state is a positive odd unit. Retain c=4,d=2,X=47,Y=27 as the deliberately omitted-unit adverse control.
2. Check two analytically specified fractional two-cell windows. Both use mechanical increments 1101011 on positions 0..6, fixed heights 0,1,1 at 0..2, free adjacent-height cells at 3,4, and fixed heights 0,0,1 at 5..7. One shared distribution gives the first window mean normalized source 10/7 at both free cells and the second 11/7: weight 3/7 on (00;11) and 4/7 on (11;00), with bits denoting high height. Base actual states at the original left rise starts are 1643 and 4795. Verify the same common-source recurrence, positive odd-unit states at positions 0,1,2,5,6,7, actual 11 rise edges, original-high-anchor successor and original-next-rise predecessor. Hidden states at 3,4 are not required to be odd integers at a selected height.
3. Repeat those exact window identities for parameter k=0..31 after adding 3*2^12*k to each left rise-start state and propagating the same source. This audits a claimed analytic homogeneous-translation family, not a search for better parameters.
4. At the SINGLE fixed row (n,u)=(65,41), locate occurrences of 1101011 and check the declared disjoint positions 5 and 17. Embed the two paired windows in two full legal height-one profiles: common high positions {6,7,12,18,19,24}, with additional high positions {20,21} in the first profile and {8,9} in the second. Check exact same histogram, complete rise set, endpoints, terminal gap, and count-preserving mixture. Compute its actual periodic Green source once and report its root and its differences from the prescribed local window values. Full cyclic Green matching is deliberately NOT supplied by the open-window construction; any failure is retained. No candidate replacement or search follows a failure.

## Execution contract

Command: `python code/concealed_cell_audit.py > data/audit.json` from this owned files directory (local mirrored directory permitted).

Limits: one invocation; at most 70,000 C1 candidates, 64 translated open windows, two full profiles of length 41 and their one fixed mixture; expected output only compact counters and exact fractions. Timeout <=45 seconds. Standard Python 3, fractions/json/hashlib/platform only. Record exact version and source hash in output. No computation beyond the listed domain.

Checkpoints/evidence: terminal per-phase counters, exact local states and recurrence residues, exact profile identities, actual periodic Green root, explicit full_R1_survivor=false. Deliver source and JSON output under this directory. A passing audit is author computation, not independent mathematical review.

## Outcomes

Pending execution. No claim that the open windows form one periodic integer-root witness, pass every R1 clause, or exclude a row.
