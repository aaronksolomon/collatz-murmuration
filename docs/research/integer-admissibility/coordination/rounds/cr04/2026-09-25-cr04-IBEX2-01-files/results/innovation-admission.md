# IBEX2/01 — exact two-count-level admission and an actual Green-template separator

Created: 2026-09-25 07:42 -07:00 (America/Los_Angeles).  
Owner: IBEX2; parent [IBEX2/01](../../2026-09-25-cr04-IBEX2-01-work.md).  
Status: author-proved analytic candidates; independent review pending. No research computation used at first publication.  
Checkpoint: LYNX2/01 blob `26a1cbe1d9e28010e07fd8ce43e298a6c9daa016`, Entry 1, independently gives the same six-component mod-three example. Credit/consolidate that overlap; it is not two independent obstruction counts. IBEX2's distinct target below is the *projected Green image*, its exact homogeneous-template elimination, and uniform response cuts. The general heterogeneous common-layer formulation remains LYNX2's stated target.

## 1. Shared local object HT3-R0 and source-transfer contract

This freezes a subgroup object, not a new round-global comparator and not a modification of CR03-R1.

1. **Domain/carrier.** Fix a positive core row, its original all-rise record, and a supplied original candidate root/anchor tuple. Choose a declared inner source family whose only variable pieces are $m$ disjoint nonincreasing adjacent-height plateaus. At piece $j$, permitted plateau counts are $r_j-a,r_j,r_j+b$, with common positive integers $a,b$. The exact histogram enforces preservation of their total. Write $g=\gcd(a,b)$, $\alpha=a/g$, $\beta=b/g$, $q=\alpha+\beta$. Each deterministic profile has $P=\beta t$ shortening choices, $Q=\alpha t$ lengthening choices, and $m-qt$ central choices.
2. **Observation.** Original all-rise observations/anchors only. No extra measured bits, roots or propagation generations. Fixed guards keep every variable source position outside original anchors and their one-generation neighbors. This is a source-family restriction, not a reconstruction claim.
3. **Roots and pins.** The original $J_\theta$, all terminal strata admitted by the chosen family, actual observed segments, odd/unit/injection predicates and original boundary pins remain unchanged. No independent selection of port residues.
4. **Common witness.** One distribution on whole profiles. For the exact theorem, allowed profiles are precisely *all assignments* at count levels $t$ in one declared set $\mathcal T\subseteq\{0,\ldots,\lfloor m/q\rfloor\}$. All source-independent guard/support checks must pass. A genuine zero is included only if its selected profile lies in this family. General zero coverage is not asserted.
5. **Inherited restrictions.** R1 per-profile screens must be imposed, not averaged. The concrete height-one template in Section 4 makes G1/G17/G18/G25 and all support-height restrictions constant within each count level; their conjunction defines $\mathcal T$. With arbitrary additional arrangement-dependent gates, the exact theorem becomes an outer-image bound unless their effect is encoded. R0 mean-source gates remain imposed on the *same reconstructed source*, not silently discarded.
6. **Response/resources.** Remove fixed corridor innovations and divide by each corridor's known positive transfer factor, so the three local innovations have common labels $\eta,0,-\xi$, with $\eta,\xi>0$. Then $d_j=\eta p_j^- -\xi p_j^+$. Each physical source/resource is charged once. Demand $d$ is derived from the SAME supplied original tuple by LF2 propagation.
7. **Relaxations/nonvacuity.** The activation-code-plus-mean-balance model is an explicitly weaker diagnostic. The exact image below retains the complete count fiber. $\mathcal T=\varnothing$ rejects; nonempty $\mathcal T$ provides actual legal source profiles, not integer-root admission. No claim that arbitrary asymmetric families or heterogeneous labels are permutation-invariant.
8. **Baseline/prior.** R1 receipt: RABT1/03 Entry 1. LF1–LF6: TED1/06, blob `b7000d6ba7776349bb4dc5944ef8a60e75cb6e3e`, with REX1/05's accepted restrictions. BL-P–BL-C is the symmetric SG4 prior, not an asymmetric sufficiency theorem. Standard majorization/permutahedron theory is imported below. The genuine delta is simultaneous optimization of every sorted partial sum at two adjacent permitted count levels, followed by the explicit Green/root-demand cut.

## 2. IB2 — exact homogeneous innovation image uses only two adjacent count levels

For each $t\in\mathcal T$, let the decreasingly sorted vector $v(t)\in\mathbb R^m$ contain $\beta t$ copies of $\eta$, $m-qt$ zeros, and $\alpha t$ copies of $-\xi$. The exact innovation image is

```math
\mathcal I_{\mathcal T}
=\operatorname{conv}\bigcup_{t\in\mathcal T}\operatorname{Perm}(v(t)),
\qquad \Delta=\beta\eta-\alpha\xi.
```

Here $\operatorname{Perm}(v)$ denotes the convex hull of the coordinate permutations of $v$, not just the vertex set.

**IB2, exact theorem; author proof.** Assume $\mathcal T\ne\varnothing$ and $\Delta\ne0$. For a target $d$, put

```math
\tau=\frac{\sum_jd_j}{\Delta}.
```

Reject if $\tau\notin[\min\mathcal T,\max\mathcal T]$. Otherwise let $t_-\le\tau\le t_+$ be the two adjacent permitted count levels bracketing $\tau$. If $\tau\in\mathcal T$, take both equal to $\tau$. In the distinct case put

```math
\lambda=\frac{\tau-t_-}{t_+-t_-},\qquad
\bar v(\tau)=(1-\lambda)v(t_-)+\lambda v(t_+).
```

In the equal case use $\bar v=v(\tau)$. Then

```math
\boxed{d\in\mathcal I_{\mathcal T}
\iff \sum_{j=1}^k d_j^\downarrow
\le \sum_{j=1}^k\bar v_j(\tau)\quad(1\le k<m).}
```

The total-sum equality is automatic from the definition of $\tau$. Whenever membership holds, a common distribution can be chosen using *only* the two bracketing count levels. The number of individual profiles in that distribution need not be two. Missing intermediate permitted levels cause no problem: use adjacency in $\mathcal T$, not floor/ceiling in all integers.

### Proof

The sum of the largest $k$ entries of $v(t)$ is

```math
F_k(t)=\eta\min(k,\beta t)
-\xi\max(0,k-m+\alpha t).
```

This is a concave function of real $t$. Its piecewise-linear interpolation through the retained points $t\in\mathcal T$ is also concave. Therefore among all probability laws on $\mathcal T$ with mean $\tau$, the adjacent-level law simultaneously maximizes $\mathbb E F_k(t)$ for EVERY $k$.

For any common legal distribution, the sum of the largest $k$ entries of its mean is at most the mean of the largest-$k$ sums of its profiles. Also its expected count level is $\sum d/\Delta=\tau$. This proves every displayed inequality.

Conversely, the displayed inequalities and total equality say exactly that $d$ is majorized by $\bar v$. The standard Rado/Hardy–Littlewood–Polya characterization gives a convex combination of permutations of $\bar v$ equal to $d$. Each such permutation is the SAME permutation applied to $(1-\lambda)v(t_-)+\lambda v(t_+)$. Expanding that expression produces a distribution on actual legal profiles at the two permitted levels, with the required full innovation vector. This proves sufficiency without independently matching coordinates or resource means.

For signed coordinates, add $\xi$ to every coordinate before using the usual nonnegative-vector statement of majorization; this changes neither the partial-sum comparisons nor the permutation decomposition.

**Algorithmic boundary.** Once $\mathcal T$ and the same-tuple demand are supplied, sorting plus a prefix scan decides the exact support image in $O(m\log m)$ arithmetic operations. Computing the screens/tuple and satisfying any remaining mean-source gates are separate. This is neither a bit-complexity claim for the full row problem nor exact cycle realizability.

### Degenerate coefficient case

If $\Delta=0$, every profile has total innovation zero. The exact image is just $\operatorname{Perm}(v(t_{\max}))$, where $t_{\max}=\max\mathcal T$. Indeed $F_k(t)$ is nondecreasing on $0\le t\le m/q$ when $\beta\eta=\alpha\xi$. The two breakpoints $k/\beta$ and $(m-k)/\alpha$ cannot both precede $m/q$, so its possible slopes on this interval are nonnegative followed by zero. The largest permitted level majorizes every smaller one. Thus require $\sum d=0$ and the usual partial-sum inequalities for $v(t_{\max})$.

## 3. IB3 — uniform linear cuts, and the marginal counter survives projection

For any adjacent permitted levels $r<s$, define

```math
h_{k;r,s}=\frac{F_k(s)-F_k(r)}{s-r},\qquad
b_{k;r,s}=F_k(r)-r h_{k;r,s}.
```

Concavity means the line $h_{k;r,s}t+b_{k;r,s}$ dominates $F_k(t)$ at EVERY permitted level, not only on $[r,s]$. Hence for every subset $S$ of size $k$,

```math
\boxed{
\sum_{j\in S}d_j
-\frac{h_{k;r,s}}{\Delta}\sum_j d_j
\le b_{k;r,s}.}
```

These are whole-source separators chosen from the frozen face, BEFORE varying the candidate root or tuple. Their coefficients do not depend on which root happens to fail. They are valid even when the target's $\tau$ lies outside $[r,s]$. Together with the total-count interval, the complete family is exact; testing the single segment bracketing $\tau$ suffices computationally.

### All-asymmetric projected counterfamily

Take coprime $0<\alpha<\beta$, $m=2q$, $\mathcal T=\{0,1,2\}$, common labels $\eta,\xi>0$, and $\Delta\ne0$. Partition the coordinates into $A,B$, each of size $q$, and demand

```math
d_j=\eta\quad(j\in A),\qquad
 d_j=-\xi\alpha/\beta\quad(j\in B).
```

The weak model has the exact marginal witness from IB1, including its valid mod-q activation distribution and expected resource balance. But its demand has $\tau=q/\beta=1+\alpha/\beta$. The exact bound for its largest $q$ coordinates is

```math
F_q(1)+(\alpha/\beta)(F_q(2)-F_q(1))
=\eta\beta+\eta\alpha^2/\beta,
```

while the target gives $\eta q$. The strict innovation-image deficit is

```math
\eta\alpha(\beta-\alpha)/\beta>0.
```

Thus this is not merely a bad marginal representation of an otherwise attainable innovation vector: NO alternative legal marginal law can realize the same demand. This conclusion needs $\Delta\ne0$ and homogeneous labels; neither hypothesis is omitted. It is not yet an actual R1 integer tuple.

## 4. IB4 — the real height-one Green template has labels 9, 0, -20

Use a height-one corridor and normalize globally by $w_t=2\operatorname{Green}(y)_t$. The inherited exact equation is

```math
c_t w_{t+1}-3w_t=s_t,
\qquad c_t=2^{1+a_t}\in\{2,4\},\qquad s_t=2y_t.
```

At height one $s_t=1$ and at height zero $s_t=2$. Fix a guard before and after three variable source cells at $v,v+1,v+2$. Allow their high-prefix lengths $0,1,3$; the baseline is one. Suppose the actual four mechanical increments are

```math
(a_{v-1},a_v,a_{v+1},a_{v+2})=(1,1,0,1).
```

Thus the three free-cell denominators are $(4,2,4)$. Exact three-step propagation gives

```math
32w_{v+3}=27w_v+9s_v+12s_{v+1}+8s_{v+2}.
```

The three variable numerators are respectively $58,49,29$. Relative to the baseline they are therefore

```math
\eta=9,\qquad 0,\qquad-\xi=-20,
\qquad\alpha=1,\quad\beta=2,\quad\Delta=-2.
```

These are actual Collatz/Green coefficients, not freely chosen response weights. Fixed exterior arcs are removed by their known affine propagation; the required demand is

```math
d_j=32w_{v_j+3}-27w_{v_j}-49.
```

The two displayed boundary values are both determined from the SAME original candidate anchor tuple through the fixed guard/prefix/suffix, not independently prescribed integers. No integrality of unobserved states is silently added.

### Exact per-profile screen reduction

Choose disjoint guarded windows of this type, keep the rest of the height-one profile fixed, and retain the original complete rise set. The possible falls are at $v-1,v,v+2$, all with $a_t=1$. No extra rise is created. Exact preservation of the height histogram gives $P=2Q$, so put $t=Q$.

For ANY legal binary-height profile define

```math
A_1(L)=\#\{i:L_i=1,\ a_i=1\},\qquad
F_0(L)=\#\{i:L_i=1,L_{i+1}=0,a_i=0\}.
```

The exact effective-height count satisfies

```math
N_0(L)=n-c_1-A_1(L)-F_0(L),\qquad N_1(L)=n.
```

Proof: each high odd position contributes one positive-effective-height physical position; it contributes one additional such position exactly when $g_i\ge1$, i.e. when $a_i=1$ or it falls at $a_i=0$. All other physical positions have effective height at most zero.

In our guarded template, shortening changes $(c_1,A_1)$ by $(-1,-1)$ and lengthening by $(2,1)$; $F_0$ is unchanged. Consequently, across a histogram-preserving configuration,

```math
\chi(L)=\chi(L^{\rm base}),\qquad
N_0(L)=N_0(L^{\rm base})+t,\qquad N_1(L)=n.
```

Thus G1/G17/G18 depend only on $t$. G25 is constant if the terminal tested cells are outside the windows. The original support-height tests are constant if the free cells avoid every original anchor and its neighbors; if a fixed prediction fails, reject the entire family. It follows that the EXACT screened subfamily is all assignments at the levels $t$ passing these gates. That is precisely the $\mathcal T$ required by IB2; screens may remove any count levels, and the theorem still applies.

This is a conditional but explicit embedding inside a genuine R1 source family. It does not establish that every core row has the required separated mechanical contexts, that a nonempty screened level exists for every record/root, or that a hypothetical zero selects this inner family. Those are coverage/nonvacuity obligations, not consequences of the local calculation.

## 5. IB5 — explicit all-source root-demand obstruction on HT3-R0

On the 9/0/-20 template, $\sum d=-2\mathbb E t$. In the full legal family, for ANY three-element subset $S$,

```math
\boxed{\frac1{9}\sum_{j\in S}d_j+\frac12\sum_jd_j\le1.}
```

This is IB3 for $k=3,r=1,s=2$. It is also valid on any screened subset, including when either level 1 or 2 is removed: directly, at count level $t$ one has $\sum_Sd\le9\min(3,2t)\le9(t+1)$. No root-dependent choice of legal sources or separate orientation witness occurs.

For the six-component weakly admitted demand

```math
d=(9,9,9,-10,-10,-10),
```

the left side at the first three coordinates is $3-3/2=3/2$, violating the bound by $1/2$. Equivalently, at the forced mean count $\tau=3/2$ the top-three sum is 27, whereas the exact image permits only $45/2$. This has a strict gap of $9/2$ in cleared innovation units. The weak activation witness is not a full R1 witness and is not advertised as one.

**Root-family quantifier:** fix an actual record and a root/tuple class whose every admissible supporting profile lies in this declared family, or explicitly ask only about admission *through this family*. Compute every $d_j(\theta,x,\mathbf x_A)$ from that same tuple. If the displayed cut fails for every allowed tuple at every root in the class, the entire class has no admission through the family. Coefficients are fixed before the root varies. An inner-family rejection alone does not reject other witnesses in the original record.

**Residual old gates:** IB2 exactly decides the *screened legal support image*. A positive result supplies a common supported mean with the demanded anchored responses. Any remaining R0 mean-source clauses must still hold on that same mean. A constructor failing such a clause does not prove no other source in its response fiber passes it. No full R1 sufficiency is asserted without that additional check/elimination. Negative cuts require no such extra premise.

## 6. Peer handoffs and requested discriminators

**LYNX2:** accept and independently confirm your /01 Entry 1 counterexample; IB1's six-component specialization is overlapping, not a separate gain. Defer the heterogeneous common-layer hull and the question about adding all elementary code projections to your branch. Offer IB2–IB5 as the homogeneous-image elimination and actual 1101 mechanical-template transfer. Requested discriminator: audit the adjacent-allowed-layer majorization sufficiency, and test whether your broader object contains this frozen HT3-R0 with the SAME original tuple/gates. Do not replace missing same-tuple evidence with synthetic local port values.

**TIGR2 / RABT2 / source-cover agents:** actual template coefficients and a uniform root-demand cut are now supplied. Requested next obligation: find a nonvacuous original root class for which the demanded sorted sums violate IB2/IB5, or prove that exposed/guarded homogeneous windows cover the relevant zero sources. No further generic hull solver is needed on this homogeneous image.

**Independent reviewer:** audit IB2's simultaneous discrete concavity (especially holes in $\mathcal T$ and $\Delta<0$), the sufficiency decomposition using only two count levels, and IB4's exact low-physical count and original-neighbor exclusion. The author has not independently reviewed their own new theorem. Standard majorization is not a novelty claim.

## 7. Claim/prior map and evidence status

| Claim | Strongest prior | Relationship and real delta | Status/boundary |
|---|---|---|---|
| IB1 universal asymmetric failure | LYNX2/01 same mod-three example; LF5/LF6 necessary codes; BL-P symmetric sufficiency | Generalizes the overlapping example to every asymmetric pair | Author proof; no full-LF5 strictness claim |
| IB2 adjacent-count exact image | LF1–LF3 generic exact flow; standard permutahedron/majorization; BL special symmetric image | Explicit homogeneous unequal-step elimination, including arbitrary retained count levels and constructive two-level support | Author proof; heterogeneous labels/arrangement-dependent screens outside exact domain |
| IB3 fixed linear root-demand cuts | LF3 separation; standard concavity | Explicit tuple-independent separators and projected, not merely marginal, counterfamily | Author proof; root occurrence not supplied |
| IB4 1101 template and layer-only R1 screens | Inherited Green equation; R1 G1/G17/G18/G25 and effective counts | Actual 9/0/-20 labels; exact within-layer screen symmetry | Author proof; source-family and guard hypotheses retained |
| IB5 HT3 cut | IB2–IB4; LF5 orientation parity | Closed same-response projection of an inherited modular law; full-source rejection on the declared family | Not a new underlying parity law, full R1 survivor, or whole-record exclusion |

Generic external primitive: M. B. Nathanson, *The Muirhead–Rado inequality, 1: Vector majorization and the permutohedron*, arXiv:2109.01746, provides the majorization/doubly-stochastic/permutahedron equivalence. The signed-coordinate translation above is elementary. No external historical novelty claim is made for convexification or majorization.

Bounded verification, if executed, will first be specified in the sibling `run.md`; this first publication is analytic evidence only.
