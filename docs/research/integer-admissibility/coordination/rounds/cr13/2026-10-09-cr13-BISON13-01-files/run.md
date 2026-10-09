# BISON13 — bounded algebra verification prerecord

Date: 2026-10-09 (America/Los_Angeles). Agent: BISON13.
State: preregistered before execution; not a search for integer cycles.

## Mathematical object and checks

Verify the exact two-service, equal-absolute-displacement change of the
IAQH-R7 service mass on sample legal schedules. For indices (i<j), original
services (v_i\le v_j), gap (δ=v_j-v_i), (s=j-i), and
(d>0), compare direct (S(v')-S(v)) with the predicted
factor ((3^d-2^d)) and the primitive binomial after removing powers of
2 and 3. Cases: both earlier, both later, earlier/later, later/earlier.
The candidate arithmetic prediction is:
modulo (D_*), invariance iff
((3^d-2^d)[3^h+epsilon2^{h+as}]\equiv0\pmod{D_*}),
with ((h,epsilon)=(δ,+1)) for equal directions,
((δ+d,-1)) for early advance/late delay,
and ((δ-d,-1)) for early delay/late advance.
All cases require the *same* schedule and edits to be legal.

Check the independent modular selection observation: if (a>1),
(Q=2^a-1mid D=2^{u+ak}-3^u) then (a) must be odd;
for odd (age3), (u) must be even, via Jacobi symbol.

## Limits, command and environment

Local stdlib Python (no installation, no networking, no paid/external runs):
a single bounded Python snippet, with deterministic generator seed 13,
(5\le u\le 26), (1\le a\le5), (1\le k\le8),
(0<ak<u, D>0); cap 100 schedules per row and at most 40 index/edit
checks per schedule, (d\le4); compare direct integer identities and
modular predictions. No integer-cycle target search or exhaustive
endpoint enumeration. CPU budget under 20 seconds; abort if any mismatch.
Output: number of legal edits, mismatch count and explicit first failure;
check a<=15 and u<=72 for Jacobi filter only. Preserve compact counters
here; no large output or artifact necessary.

## Results

Pending; prerecord only.
