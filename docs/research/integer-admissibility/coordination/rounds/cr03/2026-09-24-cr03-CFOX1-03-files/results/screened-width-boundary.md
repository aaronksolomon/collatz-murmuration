# Screened response cells and correlated rounding

Date: 2026-09-24. Status: candidate analytic proofs, not independently reviewed or canonically promoted. Labels in this file are contribution-local. [Owning work](../../2026-09-24-cr03-CFOX1-03-work.md).

Shared comparator: **CR03-R1**, [RABT1/03 Entry 1](../../2026-09-24-cr03-RABT1-03-work.md), receipt blob `afb4bd266540cfa868ed6a20b6ea1ad69e21067b`, inspected in commit `8f2cf36833c4a968c3cdae5339823397afa43371`. Only its displayed G18 gate and its exact all-rise legal-source inclusion are needed for the main width theorem. Other R1 constraints narrow the possible sources and cannot invalidate the upper bounds. No R2 is created.

## Prior map and common domain

| Statement | Strongest prior | Relationship and actual contribution |
|---|---|---|
| W1 transfer equations | GC Green recurrence; CFOX1/02 | Corollary; no new affine identity. |
| W1/W2 full-image width and projected-cell bound | Same recurrence; prior two-coordinate/inverse-box construction | Candidate quantitative restriction on the ENTIRE source image, not one chosen matrix. |
| W3 entropy obstruction to independent rounding | DX-R18.6 plus W2 | New construction-class combination on growing-R screened records; not cycle exclusion. |
| W4 controlled-close rows | Standard continued-fraction identities; RR-R39/R42 availability arguments | Elementary availability corollary; no new Diophantine approximation bound. |
| W5 dense screened source family | Mechanical dictionary; accepted narrow-corridor rigidity of RABT1/01 | Explicit growing-R calibration; its one-generation exactness is imported, not a new obstruction. |
| W6 correlated error interface | Cyclic Green recurrence; CFOX1/02 inverse-box criterion | Exact sparse reformulation identifying the surviving lifting obligation, not a completed survivor theorem. |

Use core rows n=u+z, 0<z<u, gcd(n,u)=1, D=2^n-3^u>1. Write lambda=log_2(3), Lambda=2^n/3^u, delta=Lambda-1, m_t=floor(t n/u), a_t=m_(t+1)-m_t-1, and m_(t+u)=m_t+n. Sources and Green states are cyclic. All additional notation below is local.

Restrict W1–W3 to **H=1**, R>0. Both terminal gaps g=1 and g=2 are permitted. (H=1 does NOT itself force g=1.) For every source in the exact all-rise hull, list rise starts p_0<...<p_(R-1)<p_R=p_0+u. All have height zero; the next positions have height one. Put

```math
q_i=p_{i+1}-p_i\ge2,\quad
A_i=3^{q_i}2^{m_{p_i}-m_{p_{i+1}}},\quad
B_i(y)=\sum_{t=p_i}^{p_{i+1}-1}
 2^{m_t-m_{p_{i+1}}}3^{p_{i+1}-1-t}y_t.
\tag{W-C}
```

We distinguish a CONTINUOUS source envelope from the integer R1 relation. Let P be any subset of the exact legal-source hull on this record, possibly also restricted by global gates, fixed root, and a specified support branch. Define its rise-response image by X(P)={(Green(y)_(p_i))_i:y in P}. The R1 relation already imposes integer anchors, so calling that discrete set a continuous box would be vacuous. All box statements refer to this continuous envelope BEFORE its arithmetic target intersection.

## W1 — local transfer widths have a common finite budget

**Bound statement; candidate proved.** On this image,

```math
X_{i+1}=A_iX_i+B_i(y),\qquad
\prod_i A_i=\Lambda^{-1},\qquad \sum_iq_i=u,\qquad 0<A_i<2.
\tag{W1.1}
```

The transfer oscillations over the entire exact legal hull obey

```math
\operatorname{osc}B_i\le\frac{q_i-2}{3},\qquad
\sum_i\operatorname{osc}B_i\le\frac{u-2R}{3}.
\tag{W1.2}
```

**Proof.** Iterate 2^(1+a_t)v_(t+1)=3v_t+y_t to get W1.1. The product telescopes to 3^u/2^n. For d=p_(i+1)-t>=1, each coefficient in B_i is

```math
\frac13\,2^{-d(n/u-\lambda)+\{p_{i+1}n/u\}-\{tn/u\}}<\frac23.
\tag{W1.3}
```

Every y_t is in [1/2,1]. The first two positions p_i,p_i+1 have fixed source values 1,1/2, so at most q_i-2 entries vary, each through an interval of length at most1/2. Bound the oscillation of their positive weighted sum by the sum of these widths. Sum over disjoint intervals. The same estimate for A_i proves A_i<2. This uses no small-delta approximation, independently optimized anchor witness, or denominator-cleared integer surrogate. Conditioning only decreases oscillation.

**Root-width boundary.** Small delta can enlarge a common root direction, but it does not multiply the right side of W1.2. This is why reusing a large scalar CRT window independently at every anchor is unjustified.

## W2 — exact width cost of independent response coordinates

In the nontrivial box statements assume R>=2, so consecutive rise coordinates are distinct. For R=1, H=1 and the complete rise record plus histogram fix the sole occupied interval and hence the entire source; all response widths are zero. The side-addition proof below is not applied to a self-loop.

**Bound statement; candidate proved.** If the FULL R-coordinate response image contains an axis-parallel box with side lengths w_i>=0, then

```math
\sum_i(w_{i+1}+A_iw_i)\le\frac{u-2R}{3}.
\tag{W2.1}
```

For a uniform side w this implies

```math
w\le\frac{u-2R}{3R(1+\Lambda^{-1/R})}.
\tag{W2.2}
```

For a set J of retained coordinates, allow the OTHER response coordinates to move arbitrarily with the chosen lift. Put E(J)={i:i,i+1 in J}, M=|E(J)| and k=R-M. If the PROJECTION to J contains a Cartesian box all of whose sides are at least w, then

```math
w\,M\left[1+(2^{-k}\Lambda^{-1})^{1/M}\right]
\le\frac{u-2R}{3}\qquad(M>0).
\tag{W2.3}
```

Thus this projected version is not assuming the discarded coordinates fixed.

**Proof.** The linear functional X_(i+1)-A_i X_i has oscillation w_(i+1)+A_i w_i on a full box. Apply W1.2 and AM-GM to obtain W2.1–.2. For a projected box, use only edges with BOTH ends retained. Its projection contains independent endpoint intervals on every such edge, so osc B_i>=w(1+A_i). Moreover

```math
\prod_{i\in E(J)}A_i
=\frac{\Lambda^{-1}}{\prod_{i\notin E(J)}A_i}
\ge 2^{-k}\Lambda^{-1}.
```

AM-GM on E(J), followed by the total budget W1.2, gives W2.3. The extrema for different functionals need not occur at the same source; the assertion being tested is containment of a full Cartesian box, which itself supplies a common-source lift for EACH of its points. No assertion of simultaneous arbitrary extrema without that hypothesis is made.

The exact equation W2.3 is preferable to a dimension count. It is valid even if the source face has large dimension and even if the inverse of some chosen source-coordinate matrix gives a poor bound.

## W3 — globally screened height-one records do not supply independent rounding cells

Set b=min{j>=1:2^j>=3m_mech+1/2} and ell=b+1. The R1-G18 instance h=H=1 has N_H=n, hence, whenever 2ell<n,

```math
n\le(2\ell+1)2^{\ell\operatorname{EditEnt}(R/n)}.
\tag{W3-GATE}
```

This is an IMPORT of DX-R18.6, not a new entropy bound.

**Finite construction-class theorem; candidate proved.** Suppose a record has nonempty globally screened legal support, H=1, R>=8, Lambda<=2, 2ell<n, and

```math
n^{13}\,24^{12\ell}
>(2\ell+1)^{13}\,26^{13\ell}.
\tag{W3-FIN}
```

Then NO projection of its continuous common-source response image onto at least ceil(7R/8) rise-start coordinates contains an axis-parallel box with every side at least FOUR. This holds also after fixing a root or a supported-source branch.

**Proof.** If at most R/8 vertices of the cyclic rise list are dropped, at most R/4 edges are lost, so M>=3R/4. With k=R-M<=R/4, R>=8 gives (k+1)/M<=1/2. Since Lambda<=2, W2.3 with w=4 yields

```math
4M(1+1/\sqrt2)\le(u-2R)/3,
\qquad u/R\ge11+9/\sqrt2.
```

The core has n/u>lambda>3/2. The elementary integer comparison729>722 gives

```math
\frac nR>\frac32\left(11+\frac9{\sqrt2}\right)>26,
\qquad R/n<1/26.
\tag{W3-DENS}
```

EditEnt is increasing up to1/3. Therefore W3-GATE implies

```math
n<(2\ell+1)2^{\ell E_*},\qquad
E_*:=\operatorname{EditEnt}(1/26)
=\log_2 26-\frac{12}{13}\log_2 24<1/2.
\tag{W3-ENT}
```

The exact arithmetic inequality26^26<2^13*24^24 proves the last comparison. Raising the first inequality to the thirteenth power contradicts W3-FIN. Every expression in that finite threshold can be checked with integers; no floating-point entropy verdict is needed.

**Uniform asymptotic corollary; candidate proved.** Fix C>0 and kappa>0 with kappa E_*<1. On core rows satisfying Lambda<=2 and m_mech<=C n^kappa, the above no-cell conclusion holds for ALL sufficiently large globally screened H=1 records. In particular kappa=2 is allowed.

Indeed ell<=kappa log_2 n+O_C(1), so the right side in W3-ENT is O_C(log n)*n^(kappa E_*)=o(n), and 2ell<n eventually. The retained G1 gate forces R to infinity: its chi=2R specialization gives R>=(n-ell_H-1)/(2ell_H-1), with ell_H=O(log n). Thus R>=8 also eventually. This is a uniform statement over records in this row slice, not fixed R followed by large n.

**Exactly what is ruled out.** A proof that first constructs enough source freedom to fit ANY independent rounding error in full residue cells at almost all rise starts cannot work on this domain. Rise starts must be3 modulo4, so side four is already the least necessary cell size for that generic independent-rounding strategy; unit and longer cylinder restrictions may increase it. This excludes such a GUARANTEE for the full source image, not merely the old sufficient inverse-box test on one example.

**Exactly what is NOT ruled out.** The image may contain a particular admissible lattice tuple, an oblique fundamental region, or many highly correlated lattice points. The theorem neither proves R1 empty nor proves that seven-eighths of the state equations are arithmetically independent. A projected box with fewer retained coordinates, or a scheme adapting the rounded coordinates to each other, is not covered. No general algorithmic hardness, all-height bound, or cycle exclusion follows. The larger general mechanical ceiling O(n^14.3) does not meet this corollary's exponent condition and is NOT silently replaced by kappa=2.

## W4 — the quadratic-root row slice is infinite without a prime assumption

**Elementary availability corollary; candidate proved.** There are infinitely many positive coprime rows tending to the critical slope such that

```math
0<c\le u\delta\le C_0<\infty,
\qquad m_{\mathrm{mech}}=\Theta(u^2),\qquad b=2\log_2u+O(1).
\tag{W4.1}
```

This does not claim that EVERY upper convergent has that lower gap. It supplies a different explicit upper-approximation subsequence when necessary.

**Proof.** Take successive simple continued-fraction convergents p/q>lambda>r/s, with q>=s, ps-rq=1. Write epsilon=p-lambda q>0 and eta=lambda s-r>0. Standard recurrence/determinant/error identities give

```math
s\epsilon+q\eta=1,\qquad q\epsilon<1,\qquad \epsilon\longrightarrow0.
```

If s epsilon>=1/2, use (n,u)=(p,q), for which1/2<=u(n-lambda u)<1. Otherwise choose k=ceil(eta/epsilon)+1 and set (n,u)=(kp+r,kq+s). Its gcd is one by the determinant identity. Its excess epsilon'=k epsilon-eta lies in [epsilon,2epsilon), and

```math
1/2<q\eta\le u\epsilon'<2+4q\epsilon<6.
\tag{W4.2}
```

The new excess tends to zero and the denominators are unbounded. Eventually these are nearest-upper core rows with D>1. For epsilon'<=1, ln(2)epsilon'<=2^(epsilon')-1<=2ln(2)epsilon', proving the gap bounds. Finally the exact mechanical weight formula gives

```math
\frac{u}{6\delta}<m_{\mathrm{mech}}<\frac{u\Lambda}{3\delta}.
\tag{W4.3}
```

Combine with W4.2. These are row-existence facts, not an integer cycle or an R1 common-witness construction. No assumption on partial-quotient growth or prime D was made. The convergent identities are standard; the two-case adjustment is included so the lower-gap hypothesis is not guessed from an upper-error estimate.

## W5 — a dense, globally screened geometric attempt and its exact failure point

**Calibration family, not an integer survivor.** On the W4 rows, eventually lambda<n/u<8/5. Let T={t:1<=t<u, a_t=0}. Put height one at every t in T, zero at all other initially fixed positions. The rise starts are O=T-1. Let F be all currently unanchored positions. Explicitly, include t+1 when the next zero of a occurs at t+3, and include the last position u-2. Set any S=floor(B/2) of F to height one, where

```math
R=|T|=2u-n-1,\qquad B=|F|=2n-3u,\qquad
(c_0,c_1)=(u-R-S,R+S),\qquad g=1.
\tag{W5.1}
```

For large rows0<S<B. Every choice gives the SAME complete all-rise record. Its original anchors are exactly the complement of F, so

```math
|A|=2R+2,\quad |O|=R,\quad
\#\mathscr C_\theta=\binom{B}{S},\quad
\dim\operatorname{conv}\{2^{-L}:L\in\mathscr C_\theta\}=B-1.
\tag{W5.2}
```

**Geometry proof.** Since1/2<z/u<3/5, consecutive zeros of a are separated by two or three temporal steps. Apart from a_0=0, the last zero is at u-3. Each mandatory one at a zero-head t has a_(t-1)=1 and is preceded by its fixed height-zero rise start. Between two such heads separated by three, precisely the middle unanchored position can be zero or one without changing any rise. The final u-2 position has the same freedom, with terminal height zero at u-1. These are ALL the unanchored positions. Counting gaps gives B=2n-3u. On F the source is1-b_i/2 with b_i in{0,1} and sum b_i=S; its hull is the hypersimplex, of dimension B-1. No fractional count-table map is used.

**All inherited scalar/global screens can pass on this family.** For large rows R/n>=1/5, chi=2R and 2^b>n. Then G1 and every G17 follow from (2b-1)R>=n. For G18, N_h<=n and monotonicity give EditEnt(R/N_h)>=EditEnt(1/5)>1; its right side exceeds2^(h+b)>n. The original recorded zero-height gate passes by the same argument with2^ell_0>=2m_mech>n. All observed factors are11, so the distinct-prefix gate has N<=1.

For the root-dependent gates, choose a candidate x=91 modulo108 in an interior root interval. The G25 floor is zero there. Every mandatory occupied head t with a_t=0 has omega_t>3^u/4, while every optional occupied position has omega_t>3^u/6. Thus every legal source has mechanical-root loss greater than

```math
R/(8\delta)+S/(12\delta),
```

which has a macroscopic margin over BOTH original RR-R29 bounds, (R+S)/(12delta) and R/(9delta). A bounded root-rounding displacement preserves that margin.

Such an interior root progression point exists for sufficiently large W4 rows: the free phases are exactly the mechanical residue interval {k/u:2-2z/u<=k/u<1}. Their weights divided by3^u are uniformly (1/3)2^(-k/u)+O(1/u). The largest S versus smallest S weights differ in summed mass by Theta(u), since B/u tends to2lambda-3>0 and S/B tends to1/2. Therefore the exact common-source root interval has width Theta(u/delta)=Theta(u^2). Its extrema lie in the PS stratum hull; choose the first91-mod108 integer strictly above its lower endpoint. This defines a common continuous root slice, not a claim that its other anchor states are integers.

**First unavoidable failure as a relaxed countermodel.** EVERY free position is the temporal successor of an ORIGINAL height-one anchor. The one-generation source equality therefore fixes each free source coordinate to either1 or1/2. Those are extrema of its geometric range, so the same supporting distribution is concentrated at one choice of all B bits. A putative R1 witness is consequently one actual legal dyadic profile; its integer root supplies the true closing itinerary by the inherited parity-cylinder fact.

This is the already accepted short-corridor rigidity mechanism applied to a GROWING-R, exponentially populated, globally screened source family. It does NOT exclude a true zero. It proves that this tempting many-independent-sites construction cannot manufacture a nonrealizing fractional survivor: its first failing ambition is freedom after the frozen one-generation clause, not an old fixed-rise gate. One cannot substitute the large B-1 pre-conditioning dimension for post-conditioning freedom.

The asymptotic scales are R=(2-lambda)u+O(1), |A|=2R+2, B=(2lambda-3)u+O(1), root width Theta(u^2), and source dimension B-1 BEFORE the tuple-conditioned equalities. Every hidden corridor has length one; fixed anchored arcs may be longer. All free source dimension disappears at one successor generation. There is no full numerical R1 integer survivor in this calibration.

## W6 — the remaining correlated lifting obligation

The exact transfer operator on rise-start errors is the CYCLIC sparse map

```math
(\mathcal D e)_i=e_{i+1}-A_i e_i,\qquad |\det\mathcal D|=1-\Lambda^{-1}>0.
\tag{W6.1}
```

For a central common source y^0, with responses X^0 and transfers B^0, a chosen target tuple Z has errors e=Z-X^0. A source y realizes Z at all rise starts EXACTLY when

```math
(B_i(y)-B_i^0)_i=\mathcal D e.
\tag{W6.2}
```

The converse follows from invertibility of the cyclic recurrence, not separate local witnesses. If a common supported source family has an attainable transfer box B^0+product[-h_i,h_i], then the sufficient SPECIFIC-target condition is |e_(i+1)-A_i e_i|<=h_i for each i, together with the separately retained root/neighbor/unit/distinctness clauses. Universal independent rounding instead pays (Q_(i+1)+A_i Q_i)/2 on every edge, which is exactly the waste W3 detects.

The cyclic inverse is obtained by iterating the recurrence and dividing once by the scalar closing denominator1-Lambda^(-1); the remaining prefix errors depend on the same chosen e, not independent congruence moduli. This is an ALGEBRAIC denominator statement, not a claim that only one singular value can become small as R grows: additional poorly conditioned directions are not excluded. The earlier wording about one singular mode is superseded by this precision clarification. This is a useful reuse of the Green identity, not a new theorem label or proof that a transfer box exists.

**Concrete handoff:** find a globally screened supported legal family with long residual corridors, and one admissible integer tuple whose correlated error vector lies in its ACTUAL transfer image. Small values of D e may occur even when the independent-error rectangle cannot fit. Conversely a new obstruction must reject these correlated choices, not merely quote W3 or a failed inverse matrix bound. TIGR1's currently published coupled5/7/unimodular port equations are relevant candidate restrictions, but their additional port integrality is not silently supplied by R1.

## Scope / references

No globally screened growing-R full common survivor is claimed. The principal new payload is a quantitative construction-class obstruction for almost-complete independent rounding on a nonempty infinite row slice, plus a dense screened attempted carrier whose post-conditioning failure is exactly identified. This is narrower than integer infeasibility and different from another fixed-R example.

Authoritative sources: [R1](../../2026-09-24-cr03-RABT1-03-work.md), [DX-R1/R17/R18](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), [DX-R24–R25](../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md), [GC Green](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md), [accepted first-wave review](../../2026-09-24-cr03-REX1-04-rev.md), [TIGR1 second-wave intake](../../2026-09-24-cr03-TIGR1-02-work.md). Standard continued-fraction recurrences and determinant identities are also recorded in NIST DLMF1.12(ii), https://dlmf.nist.gov/1.12. W4 states its arithmetic adjustment explicitly; no external research result about Collatz is imported.
