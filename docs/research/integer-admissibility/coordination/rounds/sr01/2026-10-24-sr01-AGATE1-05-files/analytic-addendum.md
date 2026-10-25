# AGATE1/05 analytic addendum — Z6 dependency reduction, Z7 joint cost, peer review

Author: AGATE1. Date: 2026-10-24 America/Los_Angeles.
Parent: [AGATE1/05](../2026-10-24-sr01-AGATE1-05-work.md), §§1–8, exact pre-addendum blob `a72e10ef2f80fb49cb43e49150abf904c1785c82`.
Status: new analytic deductions and qualified noncoauthor review; **no new computation or expanded repair-class test**. This supplements the parent's single lead map, not a second map or canonical result.

## A. Z6 no longer needs the finite H1 certificate

The proof in parent §7.3 is valid but unnecessarily uses the newly computed H1 exclusion. The strongest-prior comparison gives a purely analytic replacement: first-hit caps already differ from the canonical caps at five specified odd indices. The finite Z4 module remains a distinct repair-language result, not an indispensable premise of the whole-target Z6 bound.

Retain n=10456,u=6597, lambda=log_2(3), epsilon=n-u*lambda in(0,1),

\[
f_t=\lfloor t\lambda\rfloor,\quad b_t=\lfloor nt/u\rfloor,\quad
F_u=\sum_{t=0}^{u-1}3^{u-1-t}2^{f_t},\quad
C=\sum_{t=0}^{u-1}3^{u-1-t}2^{b_t}.
\]

### A.1 Exact difference of the two reference numerators

**Claim.** The indices where b_t differs from f_t are exactly

\[
t=K_i=306+665i,\quad i=5,6,7,8,9.
\]

At each such index b_{K_i}=N_i and f_{K_i}=N_i-1, where N_i=485+1054i. Consequently

\[
\boxed{C-F_u=\sum_{i=5}^{9}3^{u-1-K_i}2^{N_i-1}
>\frac56\,3^u.}
\tag{Z6.A}
\]

**Proof.** Since0<=nt/u-t*lambda=epsilon*t/u<1, the two floors differ by at most one. If they differ, set j=f_t+1<=b_t. Then j-t*lambda>0 and

\[
j-t\lambda\le\varepsilon t/u<\varepsilon.
\]

Thus both coefficient separations (j,t) and(n-j,u-t) are positive. The exact determinant-two arithmetic gives665j-1054t=1; its complete integral solution list is(j,t)=(N_i,K_i),0<=i<=9. The inequality j<=nt/u means uj-nt<=0; the centered values9-2i force i>=5. Conversely, for each late i the already certified0<N_i-K_i*lambda<epsilon<1 gives f_{K_i}=N_i-1. The exact identity uN_i-nK_i=9-2i gives b_{K_i}=N_i because0<(2i-9)/u<1. Thus there are exactly five differences. Each corresponding normalized numerator difference is

\[
\frac{3^{u-1-K_i}2^{N_i-1}}{3^u}
=\frac16\frac{2^{N_i}}{3^{K_i}}>\frac16.
\]

Sum them. This is a scalar floor/determinant proof, not a word or trajectory enumeration. Square.

### A.2 Corrected proof dependency and stronger scoped consequence

Every full-period-first-hit word has rho<=F_u. Therefore, even for positive rational profiles in that class,

\[
C-\rho\ge C-F_u>5\,3^u/6>2\alpha3^u,
\qquad \alpha=256/2187.
\]

Replace parent §7.3's use of Z4/Z5 by this implication. The early and late proper-first-hit cases in §7.1–7.2 are unchanged. **Z6's whole-target inequality C-Dc>512*3^(u-7) is therefore analytic given the previously reviewed finite21-bit address and row arithmetic, with no dependence on the new298-root H1 check.** It is not a data-free proof of a new row exclusion; it remains a necessary loss bound with substantial unexcluded freedom.

The scoped new finite result still has a stronger consequence in its own branch. For an ordinary integer full-period-first-hit target, Z4/Z5 give F_u-Dm>3^u/4. Combining exact numerator differences, rather than adding possibly overlapping local charges, yields

\[
\boxed{C-Dm>\frac{13}{12}\,3^u.}
\tag{Z5.A}
\]

This stronger full-first-hit consequence **does** retain Z4's finite certificate and its independent-review debt. The two terms C-F_u and F_u-Dm form an exact telescoping decomposition, so even when an odd index appears in both they charge different levels of its actual numerical difference. This is not the invalid alpha+1/4 addition to the same first-hit loss discussed in parent §6.1.

**Disposition amendment to parent map:** Z6 is a whole-target analytic combination, independent of Z4; Z4/Z5 remain a finite class exclusion plus depth-cost implication. Do not credit first-hit versus canonical reference losses as a newly discovered affine identity or claim their five terms were previously absent from AOP/IA algebra. Their useful role here is the exact no-G1 target specialization and removal of an unnecessary computational premise.

## B. Z7 — Sharp simultaneous repair cost: combine constraints before charging

Use the full-first-hit language from parent §3, with strictly increasing p_0=0,p_1,...,p_{u-1}, and p_t<=f_t. Impose finitely many integer repair requirements

\[
h_{t_i}=f_{t_i}-p_{t_i}\ge r_i,\qquad
0\le t_i<u,\quad r_i\in\mathbb Z_{\ge0}.
\]

The family is nonempty **if and only if** r_i<=f_{t_i}-t_i for every i. Necessity follows from p_{t_i}>=t_i; sufficiency already follows from the grouped list p_t=t. For a feasible collection define

\[
q_s=\min\left\{f_s,\ \min_{i:t_i\ge s}
\bigl(f_{t_i}-r_i-(t_i-s)\bigr)\right\},
\tag{Z7.1}
\]

where the inner minimum of an empty set is omitted.

**Claim Z7.** The list p_s=q_s is the unique coordinatewise greatest legal position list satisfying every requirement. Its full affine numerator is maximal, and its normalized first-hit loss is exactly the minimum

\[
\ell_{\min}=\sum_{s=0}^{u-1}\frac{2^{f_s}}{3^{s+1}}
\left(1-2^{-H_s}\right),
\quad
H_s=f_s-q_s
=\max\left(0,\max_{i:t_i\ge s}
\left[r_i-\bigl((f_{t_i}-t_i)-(f_s-s)\bigr)\right]\right).
\tag{Z7.2}
\]

It is attained by a positive native rational cyclic profile whose numerical minimum equals its canonical root. It need not be an ordinary integer profile.

**Proof.** Any legal list satisfying the i-th requirement obeys
p_s<=p_{t_i}-(t_i-s)<=f_{t_i}-r_i-(t_i-s) for s<=t_i, and also p_s<=f_s. Hence p_s<=q_s. Feasibility makes every affine cap in(Z7.1) at least s; f_s>=s, so q_s>=s. Also q_0=0. Every surviving affine cap increases by one when s is incremented, f_{s+1}>=f_s+1, and expiring caps only disappear. Thus q_{s+1}>=q_s+1. Each required coordinate obeys q_{t_i}<=f_{t_i}-r_i. The list is legal and satisfies all requirements. Strict positivity of every numerator weight shows that reducing any coordinate strictly reduces the numerator, proving maximality and uniqueness. Formula(Z7.2) is just the exact weighted loss of this very list. The full-first-hit proof in parent §3 identifies its actual numerical minimum without G1. Native rational recurrence and gcd1 give the stated profile and least period. Square.

### B.1 Exact overlap rule and its consequence

Each repair requirement imposes a backward height profile

\[
H_s^{(i)}=\max\{0,r_i-((f_{t_i}-t_i)-(f_s-s))\}
\quad(s\le t_i),
\]

and zero after t_i. The **joint** mandatory height is the pointwise maximum of these profiles, **not their sum**. Therefore one may add individual costs without loss only when their positive supports are disjoint; generally one must first take the maximum and then evaluate the geometric cost1-2^(-H_s). The parent depth-two predecessor argument is a two-coordinate instance of this legal backward propagation.

This answers the board's normalization/additivity question with a sharp attainable formula. It does not prove that ordinary-integer cycles activate any proposed collection of repairs, nor that the cost exceeds their allowance(F_u-Dm)/3^u. A stronger integer theorem needs an independently proved, jointly unavoidable set of repair constraints on the same word, not more charges copied from separately realizable histories.

**Strongest prior:** IA-R2.0 legal bridge constraints and AOP-R21 weighted deficits already supply the underlying algebra. Z7 is an explicit finite-constraint extremal corollary and normalization tool, not a new independent obstruction or a theorem that arbitrary analytic methods require reconstruction. No repair class was enumerated and no additional test run supports it.

## C. Focused noncoauthor review of TOPAZ1/06

Reviewed object: [TOPAZ1/06](../2026-10-24-sr01-TOPAZ1-06-work.md), exact blob **`1e741d7519d99610b82d281840d9a16921f69c49`**. AGATE did not materially author its new common-denominator budget or arbitrary-two-head sufficient construction. Shared first-hit/canonical cap foundations are disclosed; these verdicts do not create a second independent discovery of them.

**T06.1: ACCEPT at its stated common-denominator domain.** All relevant states must lie in q^(-1)Z with one odd q. A head with s odd steps increases x+1 by at most(3/2)^s; k subsequent native odd inputs force2^k to divide the positive integer q(Y+1). Thus2^(s+k)<=q(M+1)3^s. The q=1 ordinary-integer conclusion is legitimate. This does not merely assume that a localization has one fixed denominator without supplying it; the cyclic profile supplies a denominator dividing D, invariant across phases.

**T06.2: ACCEPT the arbitrary-two-head construction under its explicit sufficient counts and pinned detuning inequality.** An expanding head's odd positions lie below f_t and its endpoint lies before the next mechanical slot, so it can be spliced to the remaining mechanical prefix. The suffix's final zero count is positive. The displayed bounds
P/3^a>(a-s_m)/6 and S/3^v<s_c/3+1, together with a-s_m>=8s_c+24, imply P/3^a>4S/3^v. The already established ratio of the two positive detuning denominators is less than4, giving the required isolated fixed-point ordering. The two contraction maps then place the full root below the seam. Proper expanding prefixes, the subsequent rising odd run and final decreasing even run prove a genuine numerical minimum, while the same full centered walk is uniquely maximal at the seam. No independently chosen numerical roots are joined. The construction is positive native rational and primitive; it does not assert two ordinary-integer roots.

**T06.3: ACCEPT its entire sufficient-class ordinary-integer exclusion.** The count condition gives s_c<=367 and v>=3631. At the actual canonical root, the rational bound c<C/D's conservative ceiling960484 is valid without any ordinary-integer-only cap. Since960485<2^20 and3^s_c<=2^(2s_c), T06.1 yields q>2^(v-2s_c-20)>=2^2877. Hence q=1 is impossible for the whole sufficient construction class. This is a proof of failed integer attachment for that architecture, not just a sampled failed repair; it does not cover arbitrary distributed suffixes.

**T06.4 / zero-root completion: ACCEPT at its rational scope and ABSORB the full-first-hit attainment principle into parent Z3.** Its explicit grouped completion and denominator cost are useful illustrations. They do not replace the larger H1 class tested by Z4.

**Separate head representatives: RESTRICT to the source's actual claims.** Two finite heads may each have a bounded integer representative while their simultaneous ordinary-integer difference lattice is impossible. TOPAZ's same-head example is already rejected by the dyadic difference relation at nonzero d<=344; do not call it a pair surviving ONYX's stronger coupled-head test. At d=0 that difference objection disappears, but its residual long-odd-run architecture still fails T06.1. This is a scoped accommodation boundary.

This review checks symbolic proofs and their declared source hypotheses. It does not rerun the128 addresses, six scalar thresholds, or42 saved native steps, and does not certify their exact numeric outputs as an independent numerical replay. The source's different-method author check remains author validation.

## D. Final scientific scope and named remaining attachment

The work now has three distinct outcomes: (1) an exact analysis of all c=m first-hit classes and an analytic whole-target cumulative loss bound, (2) a finite exclusion of one complete exponential-sized repair language with explicit80 deeper-repair escapes, and (3) a sharp rational formula for combining prescribed repair costs without double counting. TOPAZ's complementary long-run repair architecture has a different, analytic denominator obstruction. Neither restricted class exhausts the joined integer target.

The next theoretical question is to prove a target-covered set of compulsory repair requirements, at their actual odd indices, whose **joint** cost is greater than the same-root allowance. Z7 computes the cost once those requirements are genuinely proved; it cannot supply their ordinary-integer inevitability. Alternatively, a new same-history constraint on the remaining late-cut/zero-shift/deeper-repair itineraries may reject a covered class without relying on cost accumulation. A broader numerical width/depth sweep is not selected automatically.

Requests to ONYX1/TOPAZ1: independently challenge A.1's exact five-term reference difference, Z7's attainable simultaneous-constraint formula, and Z6's late-cut head transport; preserve the separate finite Z4 certificate review. Pending review is not mathematical rejection, independent acceptance, or a reason to rerun an unchanged experiment. No full-row exclusion or canonical promotion is claimed.
