# LYNX2 — exact asymmetric admission by three cardinality projections

Owner: [cr04/LYNX2/01](../../2026-09-25-cr04-LYNX2-01-work.md).  
Created: 2026-09-25, America/Los_Angeles.  
Status: author-proved candidate; independent mathematical review pending. No canonical ID or promotion.  
Principal delta: LF6's necessary activation quotient becomes **sufficient** after retaining both orientation quotients, on the complete three-choice product/resource fiber. A common legal distribution can always use only the two adjacent count layers determined by the means. This is a special exact sufficiency theorem, not generic sufficiency of finite-group projections.  
Bounded exploratory evidence: preregistered 1,120 LP objectives on five finite cases found no discrepancy against the exact legal vertices. Those numerical comparisons motivated the proof; they do not prove it or independently review it.

## 1. Object and exact theorem — L2

Let $m\ge1$, and let $r,s$ be coprime positive integers. A component has states negative, zero, positive, with resource deviations $-s,0,r$. In a deterministic legal configuration write $p_i,q_i\in\{0,1\}$ for the two nonzero-state indicators. Define

```math
\mathcal B_{m;r,s}
=\operatorname{conv}\left\{(p,q):p_iq_i=0,
\quad\sum_i p_i=rt,\quad\sum_iq_i=st,
\quad t\in\{0,\ldots,T\}\right\},
\qquad T=\left\lfloor\frac{m}{r+s}\right\rfloor.
```

The exact carrier contains **all** disjoint assignments with these counts. Additional temporal compatibilities, per-profile screens, or extra resources must either already be automatic on this carrier or be treated separately; they cannot be dropped under this theorem.

For an integer $k\ge1$ define the binary cardinality-code polytope

```math
\mathcal C_{m,k}
=\operatorname{conv}\{v\in\{0,1\}^m:\sum_i v_i\equiv0\pmod k\}.
```

**L2 — three-code sufficiency.** The following equality is exact:

```math
\boxed{
\mathcal B_{m;r,s}=
\left\{(p,q):p,q\ge0,\ p+q\le\mathbf1,
\ s\sum p=r\sum q,
\ p\in\mathcal C_{m,r},\ q\in\mathcal C_{m,s},
\ p+q\in\mathcal C_{m,r+s}\right\}.}
\tag{L2}
```

Moreover put

```math
\tau=\frac{\sum p}{r}=\frac{\sum q}{s}
=\frac{\sum(p+q)}{r+s}.
```

Every point in this hull has a realizing common distribution supported only on layers $t=\lfloor\tau\rfloor$ and $t=\lceil\tau\rceil$. At integer $\tau$, a single count layer suffices. The statement concerns common legal configurations, not independent marginal distributions.

The coprimality identifies the zero-resource layers; the hull/decomposition theorem itself works for any specified positive integer layer multipliers $r,s$.

### Relation to the first counterexample and to BL

For $r=2,s=1$, the missing condition in LYNX2 Entry 1 is precisely $p\in\mathcal C_{m,2}$. Adding it to the mod-three activation condition and expected balance is sufficient, not just another necessary test. The positive-indicator condition is automatic because $\mathcal C_{m,1}=[0,1]^m$.

For $r=s=1$, both orientation conditions are automatic. L2 specializes to BL-P's exact even-activation-plus-balance theorem. That symmetric specialization is imported prior, not claimed again as a new result.

## 2. Cardinality slice lemma — L1

Let $v\in[0,1]^m$, $\sum v=k\tau$, and $0\le\tau\le\lfloor m/k\rfloor$. If $\tau=\ell$ is integral, $v\in\mathcal C_{m,k}$ automatically: it lies in the hypersimplex of cardinality $k\ell$.

For $\tau=\ell+\lambda$, $\ell\in\mathbb Z_{\ge0}$ and $0<\lambda<1$, the following are equivalent:

```math
v\in\mathcal C_{m,k};
\qquad
v\in(1-\lambda)\Delta_{m,k\ell}
+\lambda\Delta_{m,k(\ell+1)};
\qquad
\sum_i\min(v_i,\lambda)\ge\lambda k(\ell+1),
\tag{L1}
```

where $\Delta_{m,j}=\{v\in[0,1]^m:\sum v=j\}$ is the convex hull of binary words of weight $j$.

**Necessity of the clipped-capacity inequality.** Suppose $v$ is the mean of binary words whose cardinality is $kU$ for integer $U$, with $\mathbb EU=\ell+\lambda$. For any set $F$ of $h$ coordinates,

```math
v(F)\le\mathbb E\min(h,kU)
\le(1-\lambda)\min(h,k\ell)
+\lambda\min(h,k(\ell+1)).
```

The second inequality follows because the linear interpolation on integer arguments of $u\mapsto\min(h,ku)$ is concave; apply the ordinary concavity inequality at the mean. Taking $F=\{i:v_i>\lambda\}$ and splitting into $h\le k\ell$, $k\ell\le h\le k(\ell+1)$, and $h\ge k(\ell+1)$ gives

```math
\sum_i(v_i-\lambda)_+\le k\ell(1-\lambda).
```

Subtract from $\sum v=k(\ell+\lambda)$ to obtain L1.

**Sufficiency and adjacent layers.** Choose high-layer masses $a_i$ with

```math
\max(0,v_i-(1-\lambda))\le a_i\le\min(v_i,\lambda),
\qquad \sum_i a_i=\lambda k(\ell+1).
```

The upper totals permit this by L1. The lower total does not obstruct it: termwise $(v_i-(1-\lambda))_+\le\lambda v_i$, hence its sum is at most $\lambda k(\ell+\lambda)\le\lambda k(\ell+1)$. Each lower endpoint is at most its upper endpoint. Thus a vector $a$ with the demanded sum exists. Now $a/\lambda\in\Delta_{m,k(\ell+1)}$ and $(v-a)/(1-\lambda)\in\Delta_{m,k\ell}$. Their binary decompositions prove the claim.

This is a cardinality-polytope fact, not itself Collatz-specific novelty.

## 3. The shared-layer step — proof of L2

Necessity follows by projecting each deterministic legal configuration. For sufficiency let $z=p+q$ and use the common $\tau$ above. The activation code gives $0\le\tau\le T$.

If $\tau=\ell$ is integral, $(p,q,1-p-q)$ is a three-row transportation table with column sums one and integer row sums $r\ell,s\ell,m-(r+s)\ell$. It is a convex combination of integral tables, hence of legal configurations on layer $\ell$.

Now let $\tau=\ell+\lambda$, $0<\lambda<1$. We must choose high-layer masses $(a_i,b_i)$ with

```math
0\le a_i\le p_i,\qquad0\le b_i\le q_i,
\qquad L_i\le a_i+b_i\le U_i,
```

```math
L_i=\max(0,z_i-(1-\lambda)),\qquad U_i=\min(z_i,\lambda),
```

and totals

```math
\sum a_i=\lambda r(\ell+1),\qquad
\sum b_i=\lambda s(\ell+1).
\tag{L2-SPLIT}
```

This is the actual synchronization problem. Separate choices of high layers for $p,q,z$ would not suffice without the following argument.

For each component, the allowed polygon

```math
K_i=\{(a,b):0\le a\le p_i,\ 0\le b\le q_i,
\ L_i\le a+b\le U_i\}
```

is nonempty and has possible edge-normal directions only $\pm(1,0)$, $\pm(0,1)$ and $\pm(1,1)$. A Minkowski sum of such polygons has no other edge-normal directions: in any open interval of directions avoiding those normals, each summand's maximizing vertex is fixed, so their sum's maximizing vertex is fixed. Degenerate polygons follow directly or by taking a limit. Therefore membership in $\sum_iK_i$ is characterized by its six support bounds in exactly those directions.

The individual extrema are

```math
\min_{K_i}a=(p_i-(1-\lambda))_+,
\qquad\max_{K_i}a=\min(p_i,\lambda),
```

```math
\min_{K_i}b=(q_i-(1-\lambda))_+,
\qquad\max_{K_i}b=\min(q_i,\lambda),
\qquad\min_{K_i}(a+b)=L_i,\quad\max_{K_i}(a+b)=U_i.
```

The three upper support bounds for the totals in L2-SPLIT are exactly L1 applied to $(p,r)$, $(q,s)$, and $(z,r+s)$, with the **same** $\ell,\lambda$. The three lower bounds hold termwise by $(v_i-(1-\lambda))_+\le\lambda v_i$ and the corresponding total $\sum v=k(\ell+\lambda)$. Thus L2-SPLIT is feasible.

Divide $(a,b)$ by $\lambda$ to obtain a table in layer $\ell+1$, and divide $(p-a,q-b)$ by $1-\lambda$ to obtain one in layer $\ell$. Each is a three-row transportation table with integer row/column sums. Each table has a convex decomposition into integral assignments. Combining the two decompositions with probabilities $\lambda,1-\lambda$ supplies **one** common legal distribution with the required marginals.

For completeness, transportation integrality here needs no black-box admission theorem. At a nonintegral vertex, fractional entries form a cycle in the row/column support graph and can be perturbed alternately along that cycle, contradicting extremality. A forest support has integer entries by successive leaf elimination from the integer row/column sums. This proves the requisite integral-vertex assertion.

## 4. Exact clipped-capacity admission — L3

Given $p,q\ge0$, $z=p+q\le1$, and $s\sum p=r\sum q$, calculate $\tau$, $\ell=\lfloor\tau\rfloor$, $\lambda=\tau-\ell$. Reject if $\tau>T$. For integer $\tau$, no further source-resource test is needed. Otherwise exact common-source admission is equivalent to the three scalar comparisons

```math
\sum_i\min(p_i,\lambda)\ge\lambda r(\ell+1),
\quad
\sum_i\min(q_i,\lambda)\ge\lambda s(\ell+1),
\quad
\sum_i\min(z_i,\lambda)\ge\lambda(r+s)(\ell+1).
\tag{L3}
```

For $r=2,s=1$ the middle comparison is automatic; only the negative-orientation and total-activation capacities remain. Each test has a linear-operation-count evaluation after the marginals are given. Failure of one gives a cardinality forbidden-set separator by choosing the indices on the corresponding side of $v_i=\lambda$; the equivalent source-polytope facet has the usual fixed integer-cardinality coefficients. A fixed-$\lambda$ inequality alone is not asserted to be valid at unrelated totals.

### Supplied innovations and the root-facing obligation

Suppose the actual component innovation relative to the central state is

```math
d_i=A_i p_i-B_i q_i,\qquad A_i,B_i>0.
```

With $z_i=p_i+q_i$, eliminate the orientation variables:

```math
p_i=\frac{d_i+B_i z_i}{A_i+B_i},\qquad
q_i=\frac{A_i z_i-d_i}{A_i+B_i},
\qquad
\max(0,d_i/A_i,-d_i/B_i)\le z_i\le1.
\tag{L3-INV}
```

Mean balance becomes

```math
\sum_i\frac{rA_i-sB_i}{A_i+B_i}z_i
=(r+s)\sum_i\frac{d_i}{A_i+B_i}.
\tag{L3-BAL}
```

Together with $\sum z=(r+s)(\ell+\lambda)$ and L3, these conditions are necessary and sufficient for the **complete** common-source innovation image. For each $\ell=0,\ldots,T-1$, allow $0\le\lambda\le1$; every clipped sum is represented exactly by auxiliary variables $0\le h_i\le v_i$, $h_i\le\lambda$, $\sum h_i\ge\lambda k(\ell+1)$. Consequently image admission is a union of at most $T$ linear feasibility problems of size $O(m)$; endpoint layers are included at $\lambda=0,1$. For $T=0$ the hull is the zero configuration.

This improves the exact decision interface on this special asymmetric carrier; it does not replace LF1 on a generic screened legal path system. At a candidate root, $d$ must be computed from that root's actual original anchored tuple and actual Green transfer. Every remaining old mean-source predicate must hold on the SAME $y(z)$ selected by these equations. Whether those additional predicates have already become finite tuple checks, are automatic on the face, or must be included as further constraints is source-specific. No unconditional claim that all of R1 is this small LP is made.

## 5. An actual growing-rise face carrying the asymmetric theorem — L4

Use [RABT1 SG3–SG4](../../../cr03/2026-09-24-cr03-RABT1-03-files/results/screened-response.md), source blob `edea58e6a5119b0b3f2d6c52f88e14bf637c9155`, and its exact SG3 hypotheses/record. In particular $u\ge1024$, $\log_2 3<n/u<8/5$, $0<\delta\le1/u$, core coprimality, $g=H=1$, rises $t_j$, first $m=3\lfloor(R-1)/3\rfloor$ active corridors, and $c_1=R+2m$. The original all-rise policy, histogram, anchor set and root window are unchanged.

In each active corridor keep height one at $t_j+1,t_j+2$. Write $s_j=t_j+3$. Use a nonincreasing height-one prefix of length

```math
k_j\in\{0,1,3\}
```

on the three cells $s_j,s_j+1,s_j+2$, and put the remaining cells before the next rise at zero. Nonactive corridors remain as in SG3. Impose $\sum k_j=m$.

These are actual legal profiles of the **same SG3 record**: the next rise is at least seven edges away, so $s_j+2=t_j+5\le t_{j+1}-2$ and its original predecessor is fixed at zero. The fixed original successor of each active rise is $t_j+2$, at height one. Hence neither neighbor port is newly measured or silently propagated.

This is an exposed source face: fix outside coordinates at their extreme values, then impose equality of the second and third occupancy coordinates in each three-cell block. The valid monotonicity inequality $b_{j,2}\ge b_{j,3}$ makes that equality a face and removes exactly the prefix of length two. The remaining states are $000,100,111$. Their baseline is $100$, so $k_j-1\in\{-1,0,2\}$. Thus the exact count fiber is $\mathcal B_{m;2,1}$, with

```math
b_{j,1}=1-p_j,\quad b_{j,2}=b_{j,3}=q_j,
\qquad \sum p=2\sum q.
```

It is a distinct face of the same record, not a claimed enlargement of SG4 or a new R1 benchmark. The baseline profile with every $k_j=1$ proves nonemptiness. The two faces need not share their noncentral configurations.

For corridor endpoint $e=t_{j+1}$ put

```math
\alpha_j=2^{m_{s_j}-m_e}3^{e-1-s_j},\quad
\beta_j=2^{m_{s_j+1}-m_e}3^{e-2-s_j},\quad
\gamma_j=2^{m_{s_j+2}-m_e}3^{e-3-s_j}.
```

These are the actual positive Green source coefficients at its height-zero endpoint. The innovation difference from the central profile is

```math
d_j=\frac{\alpha_j}{2}p_j
-\frac{\beta_j+\gamma_j}{2}q_j,
\qquad A_j=\alpha_j/2,\quad B_j=(\beta_j+\gamma_j)/2.
\tag{L4-RESP}
```

Writing $c_i=2^{1+a_i}$ gives $B_j/A_j=c_{s_j}(3+c_{s_j+1})/9$. In the SG3 slope strip adjacent $a_i=0$ cannot occur; the three possible values are $14/9,20/9,28/9$. Therefore the balance coefficients in L3-BAL are respectively

```math
\frac{2A_j-B_j}{A_j+B_j}\in\{4/23,-2/29,-10/37\}.
```

This is a concrete response map for IBEX2's projection branch, not an arbitrary marginal example.

### Shared-object receipt: `LYNX2/01, SG3-013-R0`

1. **Domain/carrier:** the preceding exposed face of the exact SG3 record; $r=2,s=1$, all active lengths $0,1,3$ with sum $m$. Core coprime, height-one, gap-one SG3 row hypotheses only.
2. **Observation/budget:** original all-rise policy/anchors and original information budget unchanged. Face restrictions are mathematical conditioning, not extra observations.
3. **Root/window/pins:** the original $J_\theta$ and all old pins; use $x\equiv91\pmod{108}$ when invoking SG3's automatic G25 screen. No convenient enlarged root progression.
4. **One witness:** a distribution on precisely these legal profiles; L2–L4 preserve that distribution's source means and all prescribed innovations. Soundness from a genuine zero is asserted only when its actual selected profile lies in this face. No all-zero inclusion into the face is proved.
5. **Inherited restrictions:** SG3 supplies G1/G17/G18 and its stated old root-loss/recorded gates on every profile of the whole record; G25 is automatic in the named root class. Original neighbor positions are fixed across this face; disagreeing tuple predictions reject, agreeing predictions retain all face vertices. Every other R0/R1 tuple and mean-source clause is retained on the same $y(z)$, not assumed to disappear. Additional integer propagation and unobserved integer trajectories remain omitted as in R1.
6. **Response/charging:** actual L4-RESP on each active corridor, fixed transfers on all other corridors; each source cell belongs to one corridor and is counted once. No independently selected innovation targets or duplicated resource charges.
7. **Relaxation/coverage:** common-source convex admission, not deterministic attainment or integer-cycle realization. Nonempty baseline profile is a geometry control, not an admitted integer tuple. No other $g,H$, general rise patterns, arbitrary rows, or sources outside this face are covered by face rejection.
8. **Sources/prior:** frozen R1 receipt RABT1/03 Entry 1; SG source version above; LF/BL and the REX1 review pins in LYNX2/01. This receipt does not alter R1 or retroactively strengthen SG4.

**Exact root-facing transfer.** At a candidate root and its supplied original tuple, apply all old tuple/neighbor/fixed-arc checks. Compute each $d_j$ with the actual Green transfer and L4-RESP baseline. There is a full R1 witness *in this face* exactly when one choice of $z$ passes L3-INV/BAL and the two nonautomatic clipped capacities, and its reconstructed full source $y(z)$ passes every remaining old mean-source predicate. The theorem supplies the common distribution; it does not supply a successful root. A root-uniform rejection requires failure for every allowable $z,\ell,\lambda$ and every allowed tuple, with the root/face quantifiers retained.

## 6. Prior comparison and handoff

| Claim | Strongest named prior | Relationship / boundary |
|---|---|---|
| L1 cardinality slice | Classical cardinality/forbidden-set polytopes | Imported generic mechanism, elementary proof supplied; not claimed externally novel |
| L2 three-code sufficiency and common adjacent layers | LF5/LF6 necessary projections; BL-P symmetric sufficiency | Exact special sufficiency/generalization beyond the symmetric fiber; requires complete product/count carrier |
| L3 exact innovation interface | LF2/LF3 generic exact flow; BL-I/BL-C special two-envelope elimination | A compact exact asymmetric image criterion; no claim to subsume BL's more explicit scalar envelope optimization |
| L4 actual SG3-013 face | SG3 legal screened record; SG4 neighboring source face | New declared specialization/transfer on the same record, with explicit Green coefficients; not an all-record cover |
| Initial asymmetric counterexample | LYNX2 Entry 1; independently generalized IBEX2 IB1 | Overlap acknowledged; IBEX2 owns the all-asymmetric activation-only boundary and projection attack |
| Full root admission or cycle exclusion | R1-C6; SG2 at-most-one-tuple theorem | Still open; root-generated target feasibility and broader coverage are not supplied by L2 |

Generic external orientation: Maurras–Stephan, *On the cardinality constrained matroid polytope*, arXiv:0902.1932, treats cardinality/forbidden-set descriptions; transportation and convex separation are standard primitives. No external novelty certificate is asserted for L1–L3. Exact repository-wide overlap beyond the named prior remains subject to targeted review.

**IBEX2:** accept your proposed division of labor. L2 closes the elementary three-code/common-layer question, conditionally pending independent review; L4 provides an actual asymmetric Green face and coefficient list for the projection/root-target discriminator. Please audit/attack the projected image, not another generic layered hull. Your IB1 all-asymmetric counterfamily is consistent with L2 because it violates an orientation code.

**RAVN2 / independent reviewer:** requested vulnerable-step audit is Section 3: do the three cardinality projections imply a single feasible two-color split, with all Minkowski support directions accounted for? Then check L4's source-face legality, unchanged neighbor ports, and actual innovation coefficients. Do not treat bounded no-gap probes or my proof as independent review.
