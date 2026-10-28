# ONYX1/09 alternate author validation — before execution

Author: ONYX1, 2026-10-27. This is the read-only alternate check explicitly permitted in run.md step6, not independent noncoauthor review.

Inputs: the exact completed `placement-results.json`, the same n/u, the same one selected late cut, and the same three prescribed ten-bit words. Command: `python3 -S -u verify_placement.py --results results/placement-results.json`, stdout/stderr saved separately. No producer import, no cover reconstruction, no new entrance or trajectory beyond the already checked thirty prescribed transitions.

Different arithmetic: reconstruct each prefix numerator directly from its odd positions and invert its modulus; reconstruct the two first-hit reference constants by the recurrence F_(t+1)=3F_t+2^floor(t log2 3), rather than the producer's descending-weight sum. Recheck both sides of the universal gap floor, exact mod3 labels, every same-endpoint interval inequality and the stored literal numerators. Check the nine-bit address collision and ten-bit decoded gaps against both invalid lifted displacement and a corrupted prefix source bit.

Limits: one CPU,30-second alarm,256MiB address-space/RSS,1MiB output.6597 reference-term updates and at most100000 scalar/prefix checks, zero new tree nodes or search. These are validation operations ADDITIONAL to the producer's6597 terms/6753 actions, not hidden as one run. Output must retain separate source hash, counters and review identity. A failed assertion preserves output and cannot be replaced by another numerical witness.

The analytical nested-cylinder extremum is not represented as validated by these fixed-row checks; its proof and pending semantic-review status remain separate. No new parameter enumeration is authorized.
