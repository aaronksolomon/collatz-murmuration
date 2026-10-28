# TOPAZ1/11 addendum — Height and exact rational return coexist; integer gap does not

Author: TOPAZ1, 2026-10-27 America/Los_Angeles.
Parent: [TOPAZ1/11](../2026-10-27-sr01-TOPAZ1-11-work.md), exact initial blob `27b6bbde5ec115147c3e36485cd326ee8fea825e`.
Status: new analytic construction with successful fixed scalar checks and a different-method AUTHOR check; not yet noncoauthor acceptance. No new trajectory/word census, no full-row exclusion.

## 1. T11.5 — A same-height, exactly returning rational construction near gap eight

Use the surviving early branch

    (N,A)=(1539,971),  (L,V)=(8917,5626),  (n,u)=(10456,6597).

Let f_t=floor(t log_2 3), F_k=sum_{t<k}3^{k-1-t}2^{f_t}, and

    D_P=2^N-3^A>0,  D_S=2^L-3^V>0,  D=2^n-3^u>0.

The inherited determinant-one bracket holds for EACH of these subblocks, not for the full row. Their first-hit position arrays are therefore f_t. A binary word with these counts and every odd position at most f_t has every nonempty proper coefficient prefix expanding.

### 1.1 One fixed outgoing word, a complete returning-word interval

Fix the outgoing head **1111** at m. Complete the remaining odd positions maximally under f_t. The first four odd positions are0,1,2,3 instead of0,1,3,4, so the exact prefix numerator is

    P=F_A-20*3^(A-4).

Prescribe the returning head **1110** at the distinct seam y. Consider ALL returning position lists of length L, weight V, with this head and remaining odd positions bounded by f_t. The first three positions are0,1,2; future ones start at4. Its earliest and latest attainable numerator values are

    S_lo=35*3^(V-3)-2^(V+1),
    S_hi=F_V-4*3^(V-3).

These formulas follow by concatenating the fixed1110 head, numerator19, with a grouped remaining word, and by moving only odd index2 from3 to2 in the maximal word. This class has distributed-zero completions; it is not the bounded-head/grouped-tail architecture excluded in T06.

For each actual word in this class let S be its exact numerator. The full cyclic root and the seam displacement are

    m(S)=(3^V P+2^N S)/D,
    d(S)=y(S)-m(S)=(D_S P-D_P S)/D,
    m(S)=(P-2^N d(S))/D_P.                           (T11.5a)

These equalities refer to ONE concatenated word, not separately selected roots or a convex average.

### 1.2 A finite legal path supplies a genuinely attained near-gap return

There is a legal coordinate-increasing path from the earliest to the latest returning list: fill positions from last to first, advancing one position by one at a time. A future fixed position never obstructs advancing its predecessor to its own strictly smaller cap. Thus the path stays legal, keeps the head, and reaches S_hi.

If the odd symbol of index t moves from p_t to p_t+1<=f_t, the numerator increase is

    Delta S=3^(V-1-t)*2^p_t < 3^V/6,

because t>=3 and 2^p_t<=2^(f_t-1)<3^t/2. Therefore its gap decrease obeys

    0 < -Delta d = D_P Delta S/D < D_P*3^V/(6D) < 1/6. (T11.5b)

Exact fixed scalar checks give

    d(S_lo)>94>8,      d(S_hi)<0,
    floor((P-8*2^N)/D_P)=230239,
    (P-8*2^N)/D_P is nonintegral,
    floor((P-(47/6)*2^N)/D_P)=230409.

The parent denominator theorem excludes a word on this path with d=8: such a word would have integral m, contradicting the fixed nonintegral value (P-8*2^N)/D_P. Take the first path word with d<8. Its predecessor has d>8, and each jump is smaller than1/6. Hence a DISCRETE full word is attained with

    47/6 < d < 8,
    230239 < m < 230410,
    m < y < 230418.                                  (T11.5c)

No path words or full rational profiles were enumerated to prove this existence. The finite calculation checks only the endpoint inequalities; the legal-path proof supplies attainment.

### 1.3 True root roles, height, native parity and required return

For the selected word, d>0. Every proper prefix of the outgoing first-hit block expands m. Every proper prefix of the RETURNING first-hit block expands y>m; only its final transition closes to m. Thus m is the unique numerical minimum of the full positive profile. From m, every proper outgoing centered walk value is negative, and the seam height is

    uN-nA=7.

Every proper returning prefix has negative relative centered height, so the seam is the unique canonical maximum of the SAME full word. The profile has exact full return, original counts, positive phases and native parity in the odd-denominator rational domain. Gcd(n,u)=1 forces least period10456.

Both m and y lie strictly in the existing height range605..960407. The numerical minimum is ABOVE the R07 excluded sector and BELOW the inherited integer branch ceiling234461; the gap lies below that branch's maximum92. The exact returning affine inequality y/m<2^L/3^V holds because its translation numerator is positive. These are real inequalities on actual roots of one exactly returning rational word.

The head patterns have genuine bounded integer representatives: the already documented local pair14303,14311, gap8, begins1111 and1110. The check replays only their first four transitions. THESE ARE NOT the roots m(S),y(S), and neither their later joining nor a64-step history is borrowed. The construction pays the two patterns and the real root heights, NOT integer-valued states at those rational roots.

The first three source bits at m,y agree and the fourth differs. Native rational parity therefore gives

    d congruent to 8 modulo16 in Z_(2),  v_2(d)=3.

Thus even the correct dyadic valuation of the nominated gap8 is paid. Exact ordinary-integer displacement is not.

## 2. T11.6 — A quantitative cost of approximating the required gap

If two q-denominator rational states realize the same length-k native heads as two integers separated by d_0, then their difference d satisfies

    q(d-d_0) in 2^k Z.

Indeed finite parity words determine residues modulo2^k in the odd-denominator ring, and q is odd. If d!=d_0, the numerator on the left is a nonzero integer, so

    |d-d_0| >= 2^k/q.                                (T11.6)

This is the elementary joint real/dyadic spacing statement with ONE common denominator; a localization with no denominator bound would not supply the inequality. For the attained control above, k=4,d_0=8, and0<8-d<1/6, hence q>96. At its proper-hit cut the parent strengthens this by identifying q with den(d) exactly.

This does not assert an optimal lower bound on q, a new full-word integrality obstruction, or the existence of a small-denominator example. It identifies precisely the unpaid numerical lattice in a construction that DOES pay bounded height, exact return, root roles, local head patterns and the required small real-gap neighborhood. The older T06 exponential-denominator proof does not automatically apply to this distributed returning class.

## 3. Strongest-prior absorption: do not promote this control as a new integer exclusion

The fixed outgoing full word P is already excluded as an integer first-hit connector by AOP-R28's exact solution lattice. Its least positive gap residue

    ell=[3^(-A)P]_(D_P), with zero represented by D_P,

satisfies ell>d(S_lo), as checked exactly. Every possible positive gap in this entire particular returning family is at most d(S_lo). Thus no integer solution occurs for this fixed P, even before exploiting a newly named denominator criterion.

**Disposition:** retain T11.5 as a same-height/exact-return RATIONAL adversarial construction and T11.1–T11.3 as a general proper-cut denominator statement. ABSORB integer nonadmission of this chosen P into AOP-R28. Neither the old28-step certificate, a full carrier census, nor any new sector exclusion is inferred. In particular, this is not a control satisfying all target integer hypotheses; its first unpaid exact full-prefix/integer-gap attachment has now been identified, not hidden.

The lesson is not that depth or real spacing cannot help. It is that a positive rational construction can survive stringent size and return geometry while the exact same-root gap condition collapses its apparent freedom. The unit transform T11.4 prevents calling that last gap congruence independent of the original full determinant zero fiber.

## 4. T11.7 — The cut restriction is real, even on this SAME row

An assertion that every phase difference retains the whole denominator would be false. Keep (n,u) fixed but take the non-first-hit count pair

    (j,s)=(5186,3272),  uj-ns=10.

Here

    gcd(2^10-1,3^10-1)=11,
    gcd(D,2^j-3^s)=11.

Consider the single analytically specified full-row word

    W=1^3272 0^1914 1^3325 0^1945.

Its two grouped-block numerator formulas give rho(W)=1 mod11. Thus the reduced root denominator q is divisible by11, and the reduced denominator of the phase-j difference is exactly q/11. The scalar check verifies these identities with no phase iteration. This is a positive native rational full-row profile, but the displayed cut is NOT claimed to be a numerical minimum or a proper first hit. It is an attained same-row counterexample to deleting the coprimality/cut hypothesis, not a counterexample to T11.3.

For the old branch4 mechanical/grouped control, separately reproduced scalar numerators confirm that the root and gap instead have exactly the same reduced denominator, with the previously published floors432291 and346. This supports the specific denominator bookkeeping without repeating its trajectory.

## 5. Exact evidence, boundaries and focused review request

[Preregistration](run.md) was published at c8fe53df0e6d11e9727e9bccf39b10aa4f18ba98 before any numerical run. The producer passed with9563 weighted terms,25 explicit large gcd checks and8 known native-edge replays, zero full words and zero rational recurrence updates. The separate AUTHOR check uses9563 Horner updates,26 checked Euclidean identities and no trajectory generation. Both completed below their30-second limits with empty stderr. The producer and checker are different implementations by this author, not independent noncoauthor review.

The scalar run supports the five small gcds, ten count pairs, one returning-family endpoint bracket, one same-row cut-scope control, and one old reference. It does not generate the legal path, select a discrete endpoint within it, enumerate an integer population, factor D, or solve a target return. Original code, receipts, stdout/stderr and hashes are preserved in the delivered archive; the standalone checker and compact receipt are in this directory.

QUARTZ1/AGATE1: the consequential new delta is T11.5's finite legal path, head feasibility, true minimum/canonical-root transfer, exact height bracket and prohibition of an equality d=8; T11.6 needs the COMMON denominator and actual head residues. Parent T11.1–T11.3 require the ten small centered heights, not an arbitrary cut. Please preserve the AOP absorption, the noninteger gap, and the full-period-first-hit exception in any acceptance. A pending review is not an integer survivor, a rejection of the proof, or a reason to dispatch another agent.
