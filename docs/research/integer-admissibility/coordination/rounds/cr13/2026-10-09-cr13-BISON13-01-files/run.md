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

Run completed 2026-10-09, local Python 3.13.5 standard library. No
installations, network activity or paid/external tasks. The script created
sample legal nondecreasing service vectors from the declared parameter rows,
applied all four sign combinations and distances $1\le d\le4$, checked
full-vector legality, computed IAQH-R7 mass directly and compared both
modular factor predictions and exact integer four-sign identities.

- Cycle-facing parameter rows: 168 ($5\le u\le26$, $1\le a\le5$, $1\le k\le8$; $z=ak<u$, $D>0$).
- Sampled legal service schedules: 16,800 (up to 100/row).
- Legal paired edits checked for modular criterion: 246,719; mismatches: **0**.
- Modularly invariant paired edits encountered: **0**. This sparse
  sample supplies no uniform nonexistence claim.
- Four-sign exact **integer factorization** checks in a second
  deterministic sampling pass: 7,445; mismatches: **0**.
- Modular absorption panel $2\le a\le15,\ 1\le u\le72$:
  16 $(a,u)$ absorption hits, all $a$ odd and $u$ even; no counterexample.
  Observed hits: $a=3$ with $u=6,12,\dots,72$;
  $a=5$ with $u=30,60$; $a=9$ with $u=36,72$.
  These are residue checks without asserting $D>0$ for each $k$.
- The mathematical proofs in work 01 do not depend on the finite panel.
  No attempt to enumerate actual positive integer cycles was made.



## Second prerecord — dual-resonance complement verification (before execution)

Date: 2026-10-09. BISON13. Mathematical predicate: for
$D=2^{u+z}-3^u>0$, $D_*=D/\gcd(D,2^a-1)$, whenever
$D_*>2^{z+u/2}$ there should be **no** $1\le d\le u$ such that
$D_*\mid3^d-2^d$. Check via exact integer modular exponentiation;
also verify the dual congruence
$\gcd(D_*,3^d-2^d)=\gcd(D_*,2^{z+u-d}-3^{u-d})$.
This is a bounded falsification check for an algebraic lemma, not a cycle search.

Local stdlib Python (existing environment), no network or installations;
cycle-facing $5\le u\le70$, $1\le z<u$,
$a\mid z$ with $1\le a\le12$; check all $1\le d\le u$ on at most
2,000 selected rows, abort on mismatch. One larger illustrative row
$u=512,z=300$ with $a\mid300$, $a\le85$ and $1\le d\le512$.
CPU under 20 seconds, log counts/first counterexample; no large output.
The proof still must establish the analytic $u\ge512$ basin transfer
independently.
Results (completed after this prerecord, 2026-10-09; local stdlib Python):
- 2,000 sampled cycle-facing parameter rows; 1,997 satisfy $D_*>2^{z+u/2}$.
- 77,063 tested $(u,z,a,d)$ instances: **zero failures** of the complementary gcd identity and no $d\le u$ resonance in qualifying rows.
- Two small nonqualifying control instances $(u,z,a,d)=(5,3,1,4)$ and $(5,3,3,4)$ admit resonance $d=4$; these do not contradict L3.
- At $u=512,z=300$, all 15 tested $a\mid300$, $a\le85$ satisfy the threshold and have no resonance for $1\le d\le512$.
- All conclusions in BISON13/02 are symbolic; the finite checks are supporting evidence only. No cycle search, installation or paid task.

