# The exact bounded innovation image of the growing-rise SG4 face

Date: 2026-09-24. Owner: cr03/TIGR1/02. Status: candidate analytic theorems with complete proofs; independent review and canonical placement pending. This staging file follows the [results standard](../../../../../../results-file-standard.md). [Owned work](../../2026-09-24-cr03-TIGR1-02-work.md).

**Task and comparator.** This is the focused continuation requested by [TED1/05](../../2026-09-24-cr03-TED1-05-task.md), blob `dd2dec27354e0d54d3bb6d7d29f2a6bd0eebed42`, not another rise-language exclusion. The shared object is **CR03-R1**, RABT1/03 Entry1, frozen at `fa776ccc58a6f3573c13864e751eac0240106458`, blob `afb4bd266540cfa868ed6a20b6ea1ad69e21067b`. The face is precisely [RABT1 SG3--SG5](../../2026-09-24-cr03-RABT1-03-files/results/screened-response.md), blob `4db821113cca2a16ad75b1639555aeec9ce1f260`. No R1 clause changes.

**Principal outcome.** Solve the fixed-tuple bounded-image subproblem exactly: a target innovation vector belongs to SG4's actual common legal-source image iff it satisfies a local range check and TWO explicitly computed scalar bounds with at most one parity repair per bound. For the actual mechanical coefficient ratios, each bound needs only a linear scan and two cost tiers. The test is on the entire face, not an inverse-box sufficient criterion. It does not assert that some candidate integer root passes it, that every R1 source lies in this face, or that a further inequality has been added to R1.

## 1. Exact object, not its sliced order-polytope relaxation

On the SG4 face there are m>=3 active corridors. In each, the only two free source positions have high-level occupancy

```math
(b_{j1},b_{j2})\in\{(0,0),(1,0),(1,1)\},\qquad
\sum_j(b_{j1}+b_{j2})=m.
\tag{BL.1}
```

Let Q_m be the convex hull of these binary vectors, AFTER imposing the integer count equality. Every vertex is an actual same-record legal profile. Replacing Q_m by `0<=b_j2<=b_j1<=1` plus only the mean count is generally false. All other source coordinates on this face are fixed; its heights are zero and one. The reference source has every pair (1,0).

Use SG4's positive coefficients alpha_j,beta_j, with

```math
I_j(y)-I_j^c=A_j p_j-B_j q_j,\qquad
A_j=\alpha_j/2>0,\quad B_j=\beta_j/2>0,\quad
B_j/A_j\in\{2/3,4/3\},
\tag{BL.2}
```

where p_j=1-b_j1 and q_j=b_j2. Thus p_j is the probability of plateau length zero, q_j of length two, and 1-p_j-q_j of length one. I_j^c is the innovation of the reference source. At a vertex, p and q have disjoint binary supports and equal cardinalities. The target d_j=I_j^*-I_j^c is fixed by ONE original integer anchor tuple, including the common root.

The source means recovered from p,q are

```math
y_{s_j}=(1+p_j)/2,\qquad y_{s_j+1}=1-q_j/2.
\tag{BL.3}
```

No hidden integer state or separate allocation is introduced.

## 2. Balanced exchanges and the even parity polytope

Define the even parity polytope

```math
E_m=\operatorname{conv}\{e\in\{0,1\}^m:\sum_j e_j\text{ is even}\}.
```

**BL-P — exact supported distribution theorem. Status: proved candidate.** The complete legal pair-source hull is equivalently

```math
Q_m\ \longleftrightarrow\
\{(p,q):p,q\ge0,\ z:=p+q\in E_m,\ \sum_jp_j=\sum_jq_j\}.
\tag{BL-P.1}
```

In particular the right side supplies a COMMON distribution on the legal vertices in BL.1, not only independently feasible pair marginals.

**Proof.** Every vertex in BL.1 has equally many zero-length and two-length pairs; z marks their union and has even cardinality. This proves one inclusion.

For the reverse, consider a vertex of the compact right-hand polytope in variables (z,p), where `0<=p<=z` and `sum p=(sum z)/2`. Let z be in the relative interior of its smallest face F of E_m, of dimension d. Let f count coordinates with 0<p_j<z_j. Keeping every other p coordinate at its currently active bound gives a local set of dimension d+f before the one balance equality. At a vertex d+f<=1.

If d=0, z is an even binary vector. The balance has an integer right side; it cannot have exactly one p coordinate strictly between zero and one while all others are integral. Thus f=0 and the vertex is integral.

If d=1,f=0, z lies inside an edge with binary even endpoints e,e'. Such endpoints differ in at most two positions. To prove this, if they differed in four or more positions, swap two differing coordinates between them. This produces two other even vertices with the same midpoint, not on their line; their exposed edge could not contain that midpoint. Now p_j is either z_j or zero, so balance is `sum_j (2 sigma_j-1) z_j=0`, for fixed sigma_j in {0,1}. Its values at e,e' are even integers differing by at most two. They cannot have opposite nonzero signs. If both vanish, the whole edge remains and the point is not a vertex; if only one vanishes, the point is an endpoint, contrary to d=1. No fractional vertex exists. All vertices therefore have disjoint binary p,q of equal cardinality, proving the reverse inclusion. QED.

**An alternative exact interpretation.** Pair each chosen zero-length corridor with one chosen two-length corridor. A legal configuration is an oriented matching on the complete graph of corridors, with unmatched vertices at length one. BL-P eliminates the matching edge variables explicitly. The proof above, rather than an unproved matching-integrality import, justifies the projection.

### Explicit parity inequalities

**Status: proved elementary polytope fact, included to close dependencies.**

```math
E_m=\{z\in[0,1]^m:\ \|z-e\|_1\ge1
\text{ for every odd binary }e\}.
\tag{BL-P.2}
```

For an odd subset S, its inequality is `sum_(j in S) z_j-sum_(j notin S) z_j<=|S|-1`.

**Proof.** Every even binary vector has Hamming distance at least one from every odd vector, proving containment. Conversely, take a nonbinary point in the displayed intersection, with k fractional coordinates and all other coordinates fixed at their bounds. An active odd inequality must match those fixed coordinates: one fixed mismatch already contributes one, and every fractional coordinate contributes positively. If two distinct odd inequalities are active, their binary vectors must differ in exactly two coordinates; the triangle inequality and distance-one equalities show that every other coordinate is fixed. Therefore k<=2. For k>=3 at most one hyperplane is active in a k-dimensional cube face; the point is not a vertex. For k=2 the two possible active odd hyperplanes coincide on that face, again leaving a line. For k=1 an active inequality would require a strictly fractional coordinate's distance to be one, impossible. All vertices are binary and non-odd, proving equality. QED.

This is a parity-of-EXCHANGES constraint. It is not a higher moment of the unchanged source-height marginal lift.

## 3. Exact elimination of all pair probabilities

**BL-I — exact innovation membership. Bound Result. Status: proved candidate.** For a supplied target d define

```math
L_j=\max\{d_j/A_j,-d_j/B_j,0\},\qquad
c_j=\frac{A_j-B_j}{A_j+B_j},\qquad
S(d)=\sum_j\frac{2d_j}{A_j+B_j}.
\tag{BL-I.1}
```

Then

```math
d\in I(Q_m)-I^c
\iff
\exists z\in E_m:\quad L_j\le z_j\le1\ (\forall j),\quad
\sum_jc_jz_j=S(d).
\tag{BL-I.2}
```

If some L_j>1, the target is absent. The parity-box domain is nonempty exactly when

```math
0\le L_j\le1\quad\text{and}\quad
\bigl[m\text{ even}\ \text{or}\ \sum_jL_j\le m-1\bigr].
\tag{BL-I.3}
```

When this domain is nonempty, let B_min(L),B_max(L) be its minimum and maximum of c dot z. Then the exact complete criterion is

```math
\boxed{B_{\min}(L)\le S(d)\le B_{\max}(L).}
\tag{BL-I.4}
```

**Proof.** Solving the two local equations d_j=A_jp_j-B_jq_j and z_j=p_j+q_j gives

```math
p_j=(d_j+B_jz_j)/(A_j+B_j),\qquad
q_j=(A_jz_j-d_j)/(A_j+B_j).
\tag{BL-I.5}
```

Nonnegativity is exactly z_j>=L_j, and sum p=sum q is exactly c dot z=S(d). Apply BL-P. For even m the all-one vector lies in E_m and every such box; for odd m the all-one odd inequality requires sum z<=m-1. Conversely, if sum L<=m-1, raise L within its box to sum z=m-1. Every such point is a convex combination of the m even binary vectors with just one zero, hence belongs to E_m. This proves BL-I.3. The objective image of a nonempty compact convex set is its full closed interval, giving BL-I.4. QED.

If BL-I.4 passes, take minimizer z^- and maximizer z^+. Interpolate them to the required S(d) (use either when the interval is a point), then use BL-I.5 and BL.3. This constructs the GIVEN common source means. BL-P certifies a common distribution on legal profiles; it is not an alternative source with different innovations.

## 4. Closed extrema: at most one parity repair per side

**BL-R — no optimizer or exponential odd-set list is needed. Bound Result. Status: proved candidate.** Assume BL-I.3 and c_j!=0, as holds on SG4. For the maximum, start at the unconstrained box maximizer

```math
v_j=1\ (c_j>0),\qquad v_j=L_j\ (c_j<0).
\tag{BL-R.1}
```

For the minimum interchange these two choices. Find its distance delta_odd to the nearest ODD binary vector: round each v_j to a nearest bit; if the resulting parity is even, flip a bit minimizing |1-2v_j|. Thus

```math
delta_{\rm odd}=\sum_j\min(v_j,1-v_j)
+\begin{cases}0,&\text{rounded parity odd},\\
\min_j|1-2v_j|,&\text{rounded parity even}.
\end{cases}
\tag{BL-R.2}
```

Tie choices are harmless. If delta_odd>=1, v belongs to E_m and its objective is the exact extremum.

Otherwise the nearest odd vector e is UNIQUE. Put kappa=1-delta_odd. At every coordinate the only allowed motion from v is toward the other end of [L_j,1]. Retain that coordinate only when this motion INCREASES its distance from e_j. Its available motion is 1-L_j and its objective cost per unit is |c_j|. Buy total motion kappa, taking cheapest costs first. Let C_repair be this fractional-knapsack cost. Then

```math
B_{\max}(L)=c\cdot v-C_{\rm repair},\qquad
B_{\min}(L)=c\cdot v+C_{\rm repair},
\tag{BL-R.3}
```

with the corresponding v for each side. Available capacity is sufficient whenever BL-I.3 holds.

**Proof.** Distinct odd binary vertices have Hamming distance at least two, so their open unit-distance neighborhoods are disjoint. Hence v violates at most one parity inequality. Each change from a box optimum incurs the stated nonnegative linear objective cost. To repair the violated inequality, motion away from e must exceed motion toward e by at least kappa. Motion toward e costs objective and worsens that requirement; deleting it and buying only cheapest away motion is optimal. Nonemptiness of the parity box ensures enough away capacity.

The constructed point has distance EXACTLY one from e. For every other odd e', the triangle inequality gives distance at least `||e-e'||_1-1>=1`, so every other parity inequality passes automatically. It is thus feasible for the full parity box, not just the initially violated cut. The same argument gives both extrema. QED.

### Actual mechanical ratios make the criterion linear-time in m

Here

```math
c_j=1/5\quad(B_j/A_j=2/3),\qquad
c_j=-1/7\quad(B_j/A_j=4/3).
\tag{BL-R.4}
```

Only two repair costs occur. If C_7 is the total available away capacity at indices with |c_j|=1/7, then

```math
C_{\rm repair}=
\frac17\min\{kappa,C_7\}
+\frac15\max\{0,kappa-C_7\}.
\tag{BL-R.5}
```

Check total available capacity as above. Two scans compute both bounds, and BL-I.5 supplies a source if they pass. This counts rational arithmetic operations, not constant-cost operations on arbitrarily large integers. For arbitrary distinct positive coefficients, sort their absolute c values instead; that broader extension is not needed for SG4.

## 5. A genuine bounded obstruction that the affine projection misses

**BL-O — a growing-dimensional strict comparison. Status: proved candidate.** Suppose J_+={j:c_j=1/5} has ODD cardinality and J_- is nonempty. Consider the target

```math
d_j=(A_j-B_j)/2\ (j\in J_+),\qquad d_j=0\ (j\in J_-).
\tag{BL-O.1}
```

The independent pair simplices and expected total count pass: take p_j=q_j=1/2 on J_+, and zero on J_-. This is even balanced at each pair and meets every source-mean equation. It is NOT a common legal distribution.

For this target, L_j=1/6 on J_+ and zero on J_-. The parity box is nonempty. Its unconstrained objective maximum is |J_+|/5, at the ODD vector 1_(J_+). The cheapest repair has size one and cost1/7, since J_- is nonempty. Therefore

```math
S(d)=|J_+|/5>B_{\max}(L)=|J_+|/5-1/7.
\tag{BL-O.2}
```

The target is absent from the entire actual innovation image. This holds for arbitrarily many corridors and uses the genuine SG4 coefficient ratios; it is not an additional modulo-nine table, an unbounded lattice test, or a failure of a particular inner box.

**Scope.** This supplies strictness against the sliced product-of-pairs/mean-count relaxation, NOT a full R1 old-feasible witness: R1 already requires the exact Q_m hull. Nor does the target above automatically arise from an integer original anchor tuple or every mechanical record have the stated sign count. Its purpose is to demonstrate exactly the bounded compatibility information retained by BL-I/BL-R and lost by TIGR1-X2's affine projection. The arbitrary actual target is handled by the complete criterion, without this sign-count hypothesis.

## 6. Exact fixed-root R1 lift on the SG4 face

**BL-C — equivalence on the named face. Status: proved candidate.** Take RABT1's SG3 row/record and SG4 face, with its m active pairs. Work at a candidate integer root x in the unchanged J_theta. The terminal heights of this face are zero, so its G25 screen restricts the candidate to x=91 modulo108. Retain every original integer, unit, observation and injection clause of CR03-R1.

Perform the following mathematically exact steps, without enumerating roots or trajectories of hidden odd phases.

1. Start from x and the fixed root/head/terminal pins. Across a fixed-source arc, propagate its affine Green recurrence exactly. Across an active corridor use its three exact local innovation extrema `I_j^c-B_j` and `I_j^c+A_j`. Their width A_j+B_j is strictly below2/3, because both kernel coefficients are below2/3. Therefore at most one ODD integer endpoint is possible after the previous integer endpoint is fixed. If none exists, reject the face at this root. Recorded rises give their exact next anchored state. Check the final fixed closure to the already pinned terminal/root. This is the sharper local instance of RABT1 SG2, not a new independent tuple-rigidity theorem.
2. Check all original anchored states for positive odd/unit status, distinctness, actual observed11, both original injections, and all original predecessor/successor requirements against the FIXED neighboring heights of the face. The original neighbor positions are outside all varying pairs, so the support requirements either agree with every face vertex or exclude the whole face. No new neighbor generation is taken.
3. Compute the demanded active innovations from this same tuple using SG4.3, and set d=I^*-I^c. Test BL-I.3--.4 with the explicit extrema BL-R. No inactive innovation or closing equation may be omitted.

Then

```math
\boxed{\mathscr R^{\mathrm{CR03-R1}}(\theta,x)
\cap\mathscr F_{\mathrm{SG4}}\ne\varnothing
\iff\text{all three displayed steps pass}.}
\tag{BL-C.1}
```

If they pass, BL-I.5/BL.3 give one explicit source mean vector in the ACTUAL legal face with the demanded innovations; a common legal-source distribution exists by BL-P. If either scalar bound fails, its exact objective/parity-repair calculation is an ALL-SOURCE rejection certificate for this face at x.

**Proof.** A full R1 source in the face gives precisely these local transfers, so it must give the at-most-one tuple and all its required innovation values. BL-I proves necessity of the exact bounded-image test. Conversely passing steps1--2 fixes a candidate tuple satisfying every old integer/local clause and the given face's support conditions. Step3 supplies a common source in Q_m, not separately optimized corridor means. Its active and fixed innovations reproduce that tuple by the common cyclic Green equations: the homogeneous cyclic multiplier is Lambda^(-1)!=1, so the anchored response is unique. Its root is x, not another root in the same interval. Every supported profile is a same-record legal face vertex; SG3 gives ALL listed global gates, including G25 at the specified class. The face's fixed neighbor heights agree with the tuple, so every supported profile also satisfies all original state-conditioned supports simultaneously. This is exactly R1 membership. QED.

If the constructed source lies in relint Q_m, its same-response source fiber has dimension m-1 by SG4.5. Boundary feasible targets can have smaller fibers; no uniform interior claim is made from weak inequalities. Every full R1 lift found in this face is a full R1 witness, but face rejection alone does not empty R1 outside that face. The larger record has additional profiles not imposed by our face pins.

### What the remaining root question actually is

The bounded common-source image/lift problem at a proposed integer tuple is SOLVED by BL-I--BL-C. What is not established is existence or nonexistence of roots satisfying the entire explicit criterion uniformly on a growing row family. The residual problem is now exactly: does the root-driven, at-most-one odd-tuple recurrence pass its finite original checks and land between B_min(L(d(x))) and B_max(L(d(x)))? This is one specified bounded scalar-envelope problem, not an unspecified optimizer, another moment order or an assumption that every local tuple lifts.

This theorem satisfies TED1's reduced-obligation branch without falsely asserting a universal positive or negative root outcome. A fixed-source or unbounded-lattice construction cannot replace the criterion. No full R1 numerical witness is claimed by this note.

## 7. Prior comparison and attribution

| Interface | Strongest prior / comparison | Relationship | Actual new information |
|---|---|---|---|
| SG4 prefix-pair face, innovation coefficients/rank | RABT1 SG3--SG5 | imported exactly | No new face, width or rank claim. |
| At-most-one original tuple | RABT1 SG2 | specialization | Local three-value transfer extrema give an explicit tighter instance; credit SG2. |
| Exchange-affine lattice | TIGR1 X1--X2 | unchanged prior boundary | It is saturated for m>=3; bounded parity is not supplied by that lattice. |
| Exact image BL-P/BL-I/BL-R | SG4 exact legal hull; elementary parity polytope/vertex reasoning | exact bounded elimination | Complete same-source membership reduced to two scalar envelopes with a single repair per side, not a mere inner box. |
| BL-O bounded gap | Local pair supports and balanced first counts | strengthening of THAT weaker projection | Quantified1/7 parity gap; not full R1 S1 and no actual integer-root witness asserted. |
| Independent response-cell limit | CFOX1 W2/W3/W6 | complementary | No-box theorem does not decide our particular target; BL-C does at each supplied tuple. |
| Sparse-seam integer shadow | EXPR1/02 sparse-seam A--F | distinct relaxed object | Its auxiliary traces are unglued and not one Green source; they do not satisfy BL-C's exact common innovations by construction. |
| Rise-language exclusion | TIGR1 F1/F1B/F2 | separate zero-facing restriction | No use in proving BL-C; actual fractional R1 lifts can survive omitted full-word tests. |
| Uniform positive R1 lift / all-record exclusion | R1-C6, TED1/05 | unresolved | A theorem about roots passing/failing the now-explicit exact criterion is still required. |

The parity/matching primitives are not claimed as historically new; their dependency-closed proofs and specialized two-cost elimination are supplied. No external novelty certificate or new canonical theorem ID is allocated. Sources are the exact R1 and SG pins above, [CFOX1 W2--W6](../../2026-09-24-cr03-CFOX1-03-files/results/screened-width-boundary.md), blob `ceb99c17b775f7f6f44b68d175040f517a5bc973`, and [EXPR1 sparse-seam](../../2026-09-24-cr03-EXPR1-02-files/results/sparse-seam.md). This is not a team synthesis or independent verification of teammate claims.
