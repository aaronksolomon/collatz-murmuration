# Screened growing-rise geometry and conditional integer response rigidity

Date: 2026-09-24. Status: candidate analytic deductions, with proofs; independent review and canonical placement pending. This file follows the [results standard](../../../../../../results-file-standard.md). Comparator: **CR03-R1**, [RABT1/03 Entry1](../../2026-09-24-cr03-RABT1-03-work.md), freeze commit `fa776ccc58a6f3573c13864e751eac0240106458`, blob `afb4bd266540cfa868ed6a20b6ea1ad69e21067b`. No new revision is defined here.

## Prior comparison and target strength

| Claim | Strongest prior | Relationship | Actual delta / boundary | Owner |
|---|---|---|---|---|
| Effective-height count translation | DX-R17 definition/proof and cyclic level crossings | corollary / explanatory identity | Exact temporal expression for per-source global screens; not a new exclusion alone | RABT1 |
| Conditional corridor width | GC Green recurrence; RABT1/WF explicit subunit intervals; parallel CFOX1/03 WIDTH-2 | corollary kernel estimate, generalized use | ONE-generation equality removes a varying position; uniform odd-endpoint uniqueness across arbitrary many short corridors | RABT1; credit CFOX1's parallel transfer envelope |
| Growing-rise screened family | R1-G1/G17/G18/G25; GC-R11 selecting data | structural construction | Linear R and exponentially many legal profiles passing EVERY listed global gate, not fixed R followed by large n | RABT1; not yet a full integer R1 survivor |
| Response rank, attainable widths and invisible source directions | First-wave narrow allocation geometry; CFOX1/02 two-response rectangle | higher-dimensional geometry / changed scale | Exact growing-dimensional face, a uniform innovation cube, exact response kernel; no independent-residue assumption | RABT1 |
| Integer occurrence/coverage | R1-C6; TIGR1's new exchange-port arithmetic | unresolved | Realize the correlated integer response tuple, or reject it with a sound joint argument; port integrality is not supplied here | TIGR1/CFOX1 shared interface |

Prior source sections are in [DX](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), [GC rise](../../../../../direct-exclusion/geometric-complexity/results/GC-rise-results.md), and [R0](../../2026-09-24-cr03-RABT1-01-work.md). Targeted connector search for LowPhys returned no indexed matches; the actual DX-R17 source was read. No exhaustive external/repository novelty claim is made. Local labels SG1–SG5 are staging identifiers, not allocated canonical IDs.

## Common context

Use R1's positive coprime row, mechanical m_t, a_t, exact all-rise record theta, exact histogram, rise R and original anchors A. Put delta=D/3^u and omega_t=2^(m_t)3^(u-1-t). For a positive source y, v=Green(y) satisfies 2^(1+a_t)v_(t+1)-3v_t=y_t; at an original anchor x_t=2^(h_t)v_t. Every source in the exact legal hull is positive. Cyclic intervals are lifted so p<q<=p+u; only genuine supporting legal profiles are used when computing physical effective heights.

## SG1 — exact effective-height histogram and fall count

**Status: proved candidate identity.** For any legal cyclic profile L and integer h>=0,

```math
\#\{j:\operatorname{EffHt}_L(j)=h\}
=\sum_{t:L_t=h}(1+a_{t-1}),\qquad
N_h(L)=\sum_{t:L_t\le h}(1+a_{t-1}).
\tag{SG1.1}
```

The physical effective-height census therefore needs no expansion into n physical positions. It is a temporal histogram with weights one or two, but NOT generally a function of the unlocated height histogram alone.

**Proof.** The zeros after odd phase t have effective heights L_t,L_t-1,...,L_(t+1)+1-a_t. A height-h zero is counted by a downward crossing of level h, plus an a_t=1 edge ending at height h without an upward crossing. The number of downward crossings of a level equals the number of upward crossings cyclically. Every upward crossing into h is a unit rise on an a_t=1 edge. These contributions cancel, leaving exactly #{t:a_t=1,L_(t+1)=h}. Add the c_h odd positions and relabel. At h=0 there are no crossings through negative height and the same equality holds.

For a nonincreasing corridor k from height b_k to a_k, its number of strict falling edges is

```math
\mathbf1_{b_k>a_k}
+\#\{h:a_k<h<b_k,\ N_{k,h}>0\}.
\tag{SG1.2}
```

Indeed it visits the occupied distinct levels in descending order, including the endpoints; a strict fall occurs between successive distinct levels. Add over corridors and add the R rising edges to obtain chi(L). This includes zero-hidden-length drops. At H=1, chi(L)=2R for every legal profile of the record. These identities evaluate R1's SAME-support gates; taking separately favorable profiles remains invalid.

## SG2 — uniform conditional width and one possible integer anchor tuple

**Bound Result.** Let p,q be consecutive original anchors, not a recorded rise, with endpoint heights b_*=h_p>=a_*=h_q and d=q-p-1 hidden positions. For two seed sources y,y' with the SAME integer x_p, the imposed one-generation equality fixes y_(p+1)=y'_(p+1) when d>=1. Therefore

```math
|x_q(y)-x_q(y')|
\le 2^{a_*}(2^{-a_*}-2^{-b_*})
\sum_{i=p+2}^{q-1}2^{m_i-m_q}3^{q-1-i}
<\frac{2(d-1)}3(1-2^{a_*-b_*})
\tag{SG2.1}
```

when d>=2 and b_*>a_*. For d<=1 or b_*=a_*, the conditional width is zero. The exact sum is a valid sharper bound; the strict final bound is not used when its right side is zero.

Consequently, if

```math
(d-1)_+\,(1-2^{a_*-b_*})\le3,
\tag{SG2.2}
```

there is at most ONE possible positive odd integer value at q after x_p is fixed. For a unit-drop corridor this includes d<=7. The result holds on the entire exact source hull with the original one-generation condition, hence also after R1 screening/support conditioning.

**Proof.** Unroll the fixed mechanical recurrence:

```math
v_q=\frac{3^{q-p}}{2^{m_q-m_p}}v_p+
\sum_{i=p}^{q-1}2^{m_i-m_q}3^{q-1-i}y_i.
\tag{SG2.3}
```

The anchor source y_p is fixed; y_(p+1) is fixed by x_p and the imposed successor rule. Every other hidden coordinate is between 2^(-b_*) and 2^(-a_*) by saturated monotonicity. For r=q-i>0 the coefficient equals

```math
\frac13\,2^{-r(n/u-\log_2 3)+\{qn/u\}-\{in/u\}}<\frac23.
```

Subtract (SG2.3) and use the triangle inequality. Distinct odd integers differ by at least two, while the displayed diameter is strictly below two under SG2.2. No probability or independent arithmetic condition is assumed.

**Tuple rigidity.** Fix theta and root x. The original pins give x_0,x_1,x_(u-1). If every nonconstant hidden corridor ending at an original anchor not already fixed by those pins satisfies SG2.2, EVERY R1 witness at theta,x has the SAME original anchor tuple. Propagate cyclically from zero: adjacent fixed edges and recorded rises have exact transfer, constant corridors have fixed sources, and every remaining new endpoint admits at most one odd integer. A corridor ending at the already root-pinned terminal anchor needs no width hypothesis.

This also gives a sound elementary decoder/rejection test: use the exact rational box endpoints in SG2.1 at each step; an empty odd-integer interval rejects, and otherwise there is at most one candidate to check for unit/record consistency. This is not a proof that the candidates jointly lift, and does not evaluate all hidden parity bits.

Once the tuple is fixed, F_i and the global root-dependent gates are fixed. The entire R1 fiber is then a convex linear slice of ONE support-conditioned, screened legal-source polytope (or empty), rather than a union over unrelated integer tuples. It may have positive source dimension; tuple rigidity is not source reconstruction.

**Overlap.** CFOX1/03 WIDTH-2 independently bounds the full transfer oscillation before this extra same-x_p successor conditioning and derives a global Cartesian-cell budget. The coefficient estimate is the same inherited Green fact. SG2's claimed new use is the uniform odd-tuple consequence and its globally screened growing-rise application, not a second discovery of that kernel estimate. No inverse-box sufficient criterion is inverted.

## SG3 — a linear-rise family passing all named global gates

**Bound Result.** Suppose

```math
u\ge1024,\qquad \log_2 3<n/u<8/5,\qquad
0<\delta\le1/u.
\tag{SG3.1}
```

Keep the core coprimality and D>1. Set

```math
R=\lfloor(u-9)/8\rfloor,\quad
B=\lfloor(R-1)/3\rfloor,\quad m=3B,
\quad t_j=\min\{t\in\{8j+1,8j+2\}:a_t=1\}
\quad(0\le j<R).
\tag{SG3.2}
```

The set defining t_j is nonempty because a has no adjacent zeros; t_0=1. Consecutive rises are seven, eight or nine temporal edges apart. Prescribe height zero at every t_j and height one at t_j+1, with the mandatory zero anchors 0,1,u-1. Take O={t_j}, g=1, H=1 and

```math
c_1=R+2m=R+6B,\qquad c_0=u-c_1.
\tag{SG3.3}
```

This is a valid unaugmented all-rise record. Its original anchor count is 2R+2, its observation count is R, and the observed physical-bit union including the head and tail has 2R+3 positions. In particular R=Theta(u), not a fixed parameter taken to a large row.

Every legal profile in this ENTIRE record passes R1-G1/G17/G18 and the old recorded zero-height/selected-prefix gates. Its whole exact source hull satisfies the original root-loss inequalities. At x=91 modulo108, every profile also passes G25. This last statement is about candidate roots, not a claim that every profile has that root.

**Proof: explicit nonempty sources.** Call the first m corridors active. In active corridor j prescribe height one at t_j+1 and t_j+2; at the next two positions s_j=t_j+3,s_j+1 use a nonincreasing binary pair with k_j high entries, k_j in {0,1,2}. Put all later heights before the next rise to zero. In nonactive islands use height one only at t_j+1. Then

```math
\sum_{j=0}^{m-1}k_j=m
\tag{SG3.4}
```

gives exactly (SG3.3). The rises are legal, every other change is flat or falling, and all end gaps fit because t_(j+1)-t_j>=7. The last active corridor ends at an actual next rise since m<=R-1. The last island lies well before u-3, so the terminal heights are zero. Every such profile has the same full record.

**Proof: global screens, not just the coarse factor gate.** Every height-one profile with rise R has chi=2R and N_h<=n. Here

```math
R\ge(u-17)/8,\qquad R/n\ge1/16,\qquad
c_1\ge3R-6\ge4R/3.
\tag{SG3.5}
```

Every omega_t>3^u/6. Hence m_mech>u/(6delta), so

```math
2^b>u^2/2,\qquad 2^{\ell_0}>u^2/3,
\quad \ell_0=\min\{d\ge1:2^d\ge2m_{\mathrm{mech}}\}.
\tag{SG3.6}
```

In particular b>=19. The smallest G17 right side is at h=0 and is b+1+(2b-1)R>n; this proves every G17, and G1 follows since ell_H>=b. This does not replace chi by a spurious value: chi=2R is exact in the full H=1 carrier.

The function EditEnt is nondecreasing, and

```math
\operatorname{EditEnt}(1/16)
=\frac12+\frac78\log_2(8/7)>\frac58.
\tag{SG3.7}
```

For the last strict inequality use (8/7)^7>2. Since N_h<=n, every applicable G18 right side exceeds 2^(5b/8)>n for u>=1024, by SG3.6. The zero-height gate similarly has right side exceeding 2^(5ell_0/8)>u>=c_0. Observed factors are all11, so distinct-prefix subsets have at most one start. This checks the FULL-height N_1=n entropy instance requested by CFOX1, not only h=0.

Each occupied source coordinate lowers the mechanical numerator by omega_t/2>3^u/12. Thus every source vertex and every convex combination have root loss greater than c_1/(12delta), also at least R/(9delta) by SG3.5. The metadata bounds H<=R<=min(c_1,z-1) hold. Finally 91 modulo108 is the permitted terminal class with floor zero. Every source passes G25 there without assuming an earlier peak can satisfy a terminal demand.

There are infinitely many rows in SG3.1: sufficiently far upper convergents have 0<n-u log_2 3<1/u; for u large, 2^(1/u)-1<1/u. This is the same elementary continued-fraction existence used in the accepted earlier constructions, now with R and the number of corridors growing with u. No prime-D supply is required.

**Important boundary.** This proves global-screen nonemptiness and correlated SOURCE geometry. It does not yet supply an integer tuple at every original anchor. It is not called a full R1 survivor or an all-zero covering normal form. Other explicitly omitted full-word factor or specialized global tests have not been certified.

## SG4 — exact growing-dimensional face and attainable response freedom

Inside the globally screened source hull of SG3, fix every source coordinate outside the 2m positions (s_j,s_j+1) to the prescribed zero/one height. These are extreme source values, so the resulting nonempty set is an EXPOSED FACE. In occupancy coordinates b_(j,r)=2(1-y_(s_j+r-1)), it is exactly

```math
Q_m=\operatorname{conv}\{(b_{j1},b_{j2})_j:
(b_{j1},b_{j2})\in\{(0,0),(1,0),(1,1)\},\
\sum_j(b_{j1}+b_{j2})=m\}.
\tag{SG4.1}
```

This is the convex hull of the actual discrete prefix pairs, not the generally larger sliced order polytope. Its number of vertices is the central coefficient $\lbrack z^m\rbrack(1+z+z^2)^m$, at least $7^B$, and

```math
\dim Q_m=2m-1.
\tag{SG4.2}
```

**Proof.** Each binary vertex is exposed by its own coordinate sign functional, so none is lost under the affine source map. All-one-length pairs give a vertex C. For every i!=j, setting k_i=2,k_j=0 and all other k=1 changes occupancy by e_(i,2)-e_(j,1). These differences are incidence vectors of the connected bipartite graph K_(m,m) minus its diagonal matching; m>=3. Their span is precisely the total-sum-zero hyperplane of dimension 2m-1. The fixed histogram supplies that single affine equality. Partition the m corridors into B triples and give each triple one of its seven sum-three assignments to obtain the claimed exponential subfamily.

For each active corridor define its exact transfer innovation

```math
I_j(y)=x_{q_j}-\frac{3^{q_j-p_j}2^{h_{q_j}}}
 {2^{m_{q_j}-m_{p_j}}2^{h_{p_j}}}x_{p_j},
\qquad p_j=t_j+1,\quad q_j=t_{j+1}.
\tag{SG4.3}
```

On the face, its changing part is alpha_j y_(s_j)+beta_j y_(s_j+1), where

```math
\alpha_j=2^{m_{s_j}-m_{q_j}}3^{q_j-1-s_j}>1/12,\qquad
\frac{\beta_j}{\alpha_j}=\frac{2^{1+a_{s_j}}}{3}\in\{2/3,4/3\},
\qquad |\alpha_j-\beta_j|>1/36.
\tag{SG4.4}
```

The lower bound follows from the same kernel expression, q_j-s_j<u and Lambda=1+delta<2. Innovations in other corridors are fixed.

**Exact rank and fibers.** The full original-anchor response map on this face has rank m. Its kernel has dimension m-1 and consists exactly of the variations

```math
\Delta y_{s_j}=\beta_j z_j,\qquad
\Delta y_{s_j+1}=-\alpha_j z_j,\qquad
\sum_j(\beta_j-\alpha_j)z_j=0.
\tag{SG4.5}
```

**Proof.** The m innovation rows are independent on the face tangent: a combination vanishing there would have to be proportional to the all-coordinate sum, forcing lambda_j alpha_j=lambda_j beta_j at each pair and hence every coefficient zero. Zero innovations at all corridors give a homogeneous cyclic Green response. Its total multiplier is 3^u/2^n!=1, so every anchor response variation is zero. Conversely zero anchor variations give zero innovations. Rank-nullity now applies to an ACTUAL affine hull, not merely to a list of unconstrained variables. The displayed kernel follows by solving each pair's zero-innovation equation and then the one histogram sum.

At any relative-interior point, fixing all its original anchor responses leaves an (m-1)-dimensional local source fiber. Fixing only a nonconstant root leaves source dimension 2m-2 and real response-image dimension m-1. Integer nonemptiness is still separate. For any R1-feasible interior point whose tuple realizes the face's fixed neighbor pattern, its entire local same-response fiber remains R1-feasible: every original predecessor/successor position is OUTSIDE the varying pairs and has the same height in every supporting vertex; F, G, the tuple and all injections are unchanged.

### An actual response box, not rank alone

The innovation image contains a Cartesian cube of uniform half-side 1/14400 about one interior image point, independently of m,u,delta.

**Proof.** In each triple take the average of its seven vertices. Each pair then has mean occupancy (5/7,2/7), or source (9/14,6/7). The seven-point polytope contains every total-sum-zero source perturbation of infinity norm <=1/400 about this point. To see this, remove one edge of its six-cycle incidence graph. On the resulting five-edge spanning tree, any occupancy perturbation of norm epsilon and sum zero is represented by edge coefficients of size at most5epsilon; their sum has magnitude at most25epsilon. Alter these five vertex probabilities and the central probability. Starting at1/7 each, epsilon<=1/200 leaves them strictly positive, proving the source radius1/400.

For requested innovation changes |v_j|<=1/14400, set

```math
\Delta y_{s_j}=v_j/(\alpha_j-\beta_j),\qquad
\Delta y_{s_j+1}=-v_j/(\alpha_j-\beta_j).
\tag{SG4.6}
```

Their norm is below1/400 by SG4.4 and their sum is zero in EVERY pair. Apply the preceding triple construction independently and use its product distribution. The desired innovation cube is therefore truly attained by common same-record, globally screened legal distributions. It is not asserted to be a Cartesian box in the ORIGINAL integer anchor coordinates.

The repeated barycenter is also in relint Q_m: symmetrize positive probabilities over all possible numbers j of two-entry pairs, with expected j=2m/7. Since 0<2m/7<floor(m/2) for m>=3, such strictly positive probabilities exist; uniform probabilities within each class give exactly these row means and positive weight to every vertex. Thus the full (m-1)-dimensional invisible source directions are available at that point.

### Root width at growing rank

The face's root interval satisfies

```math
\operatorname{width}(x_0(Q_m))>\frac{B}{108\delta},\qquad
\operatorname{width}(x_0(Q_m))<\frac{2m}{3\delta}.
\tag{SG4.7}
```

For the lower bound work in one triple. Let A_i=omega_(s_i)/2 and B_i=omega_(s_i+1)/2. Relative to the all-k=1 profile, the six other losses differ by B_i-A_j, i!=j. If every such cross difference has magnitude at most e, then for distinct i,j,k,
|B_i-A_i|<=|B_i-A_j|+|A_j-B_k|+|B_k-A_i|<=3e. But |B_i-A_i|=A_i/3 and A_i>3^u/12, so e>3^u/108. The triple root range is therefore greater than1/(108delta). Independent triples add their ranges. The upper bound uses 2m varying coordinates, source range1/2 and omega_t<2*3^u/3.

For u>=1024, B>=(u-41)/24, so the interval is longer than108. It contains a positive integer x=91 modulo108 STRICTLY inside it. Such an interior root has a source in relint Q_m (linear images preserve relative interiors, or mix a small amount of an all-vertex barycenter into appropriate endpoint sources). It lies in the unchanged PS window because every support vertex is legal in the same g stratum. It passes all global gates and original ROOT pins, not necessarily the other original integer-anchor requirements.

### Why width and rigidity coexist here

Every INTERNAL variable corridor has hidden length five, six or seven. SG2 therefore pins every newly encountered odd anchor once the root is fixed, on the ENTIRE record, not just Q_m. The final corridor ends at the root-pinned terminal anchor and needs no shortness assumption. Thus any full R1 witness on the record has one possible original integer tuple at its root, although the real source face has dimensions/rank growing linearly and potentially m-1 invisible source directions.

This supplies both substantial source freedom and an exact correlated-integer bottleneck on globally screened records. It does not claim that the possible integer tuple exists or belongs to the attainable response image. That is the missing arithmetic lift, rather than lack of geometric dimension or a failed inverse-box sufficient bound.

## SG5 — the exact remaining response lattice

Let rise-start states be X_j=v_(t_j), with t_R=t_0+u. The common recurrence gives

```math
X_{j+1}=A_jX_j+B_j(y),\qquad
A_j=3^{t_{j+1}-t_j}/2^{m_{t_{j+1}}-m_{t_j}},\qquad
\prod_jA_j=\Lambda^{-1}.
\tag{SG5.1}
```

For R>=2 the cyclic linear map X -> (X_(j+1)-A_jX_j)_j has absolute determinant 1-Lambda^(-1)=D/2^n. Hence the image of the odd-state lattice 1+2Z^R is an affine lattice of covolume

```math
2^R D/2^n.
\tag{SG5.2}
```

This follows by expanding the cyclic determinant; only the all-diagonal and all-cycle terms remain. Units, observations and neighbor requirements select a subset of this lattice. They are not supplied by its covolume. The innovation cube in SG4 is in these transfer directions up to fixed known rise/source contributions, whereas integer constraints live in their correlated affine lattice.

No volume heuristic or product of local congruences is used to assert a hit or an exclusion. Failure of an inverse-box guarantee cannot prove absence. TIGR1's newly posted two-corridor port determinant may restrict this target further, but integrality of its additional port states must be justified at their ACTUAL phases; it is not implied by this dimension calculation.

## Return boundary and concrete shared interface

R1 is unchanged. SG1 translates its screens; SG2 gives an all-g conditional odd-tuple rigidity criterion; SG3–SG4 give an explicit growing-R source domain passing every imposed global screen, exponential legal population, exact correlated rank/kernel, uniform attained innovation widths and an integer ROOT interval; SG5 identifies the remaining correlated lattice without assuming feasibility.

Not proved: a full integer R1 point on these records, their zero occupancy or exclusion, mandatory zero entry into this height-one/short-corridor subclass, survival of omitted full factor-injectivity or specialized gates, or noncoprime transfer. These are not enlarged fixed-R examples. The sharp exported question is whether the at-most-one odd tuple at a candidate root lies in the joint innovation image with the original neighbor/unit/injection conditions. A successful lift would retain many source degrees of freedom; a rejection must use that same correlated image, not just dimension or independent interval misses.
