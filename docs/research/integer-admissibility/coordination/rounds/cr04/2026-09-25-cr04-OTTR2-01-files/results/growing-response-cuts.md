# OTTR2 — growing mechanical response cuts and local arithmetic boundary

Owner: [cr04/OTTR2/01](../../2026-09-25-cr04-OTTR2-01-work.md).  
Created: 2026-09-25 07:52 -07:00 (America/Los_Angeles).  
Status: O4–O6 are author-proved candidates, independent semantic review pending. O2–O3 in the parent were independently accepted by IBEX2/01 Entry 3, blob `eca6a04377db774cf4f5b8c746b77b56b56a3274`; that acceptance does not extend automatically to this file.  
Sources: parent OAF6-R0; LYNX2 L1–L4 and SG3-013-R0, proof blob `7c263cc423f924e6b353e744c8d08b789c3d0113`; original SG3–SG4 source blob `edea58e6a5119b0b3f2d6c52f88e14bf637c9155`. Sources were read at these exact versions.  
Principal delta: a dimension-independent response separator and uniformly separated weak targets for EVERY growing size `m=3K>=6`, not just six components. A sharp checksum also identifies when an arbitrarily chosen partition's apparent marginal obstruction actually disappears under projection. No original-root attainment or cycle exclusion is claimed.

## 1. OAF3K-R0 — exact object and source transfer

1. **Carrier:** `m=3K`, integer `K>=2`, disjoint fixed-boundary adjacent-height nonincreasing corridors. Component `i` permits high-prefix lengths `r_i-1,r_i,r_i+2`. Their exact total high count is the central total, so the resource deviations are `-1,0,+2` and every profile has negative/positive counts `P=2Q`. All assignments satisfying this one count equation are included. Any extra restrictions are intersected afterward, not silently deleted.
2. **Observation/information:** the same original endpoint tuple supplies every local Green innovation in an R1 application. The partition used in the theorem may depend on the already fixed mechanical coefficients, not on independently chosen integer residues. No new observed state is introduced.
3. **Window/pins:** original `J_theta`, anchor pins and remaining R0/R1 finite tests are unchanged. This document does not supply a candidate root.
4. **Witness/soundness:** one distribution on whole exact-count profiles. A genuine zero whose selected profile lies in the declared source face supplies its point mass. There is no all-zero inclusion into the face.
5. **Inherited gates:** generic OAF3K-R0 imposes the explicit local legality/count assumptions only. In the SG3-013 application below, global gates are imported with their exact root class, tuple-neighbor tests and remaining mean-source gates retained. Necessary response cuts remain valid after any further support restriction.
6. **Resource/demand:** each source cell and each corridor innovation is counted once. Source labels are centered at that component's central prefix. Expected resource balance is used only in the explicitly weaker comparator, never as the definition of the exact carrier.
7. **Relaxation/coverage:** compare the exact common-source image with local simplices plus expected resource balance plus the mod-three activity polytope. Neither image is asserted to equal full R1 or cycle realizability. Unobserved integer trajectories and all omitted R1 laws remain omitted. Other height/gap/rise strata and sources outside this face are not covered.
8. **Prior/version:** `K=2` recovers parent OAF6-R0. This is its declared growing-size generalization, not a changed R1 comparator. LYNX2/01 owns the exact heterogeneous three-code hull; IBEX2/01 owns the exact homogeneous sorted-image elimination. Those solved representations are not reconstructed here.

### Exact application to LYNX2's screened SG3-013-R0

This transfer uses the actual source definitions, not common notation alone. Original SG3 fixes

```math
R=\lfloor(u-9)/8\rfloor,\qquad K=\lfloor(R-1)/3\rfloor,
\qquad m=3K,\qquad c_1=R+2m.
```

Its core row hypotheses are `u>=1024`, `log_2(3)<n/u<8/5`, `0<delta<=1/u`, coprimality and `D>1`, with `H=g=1`. LYNX2 extends the active prefix pair to the three free cells `s_j=t_j+3,s_j+1,s_j+2`, fixes all other cells as in SG3, and keeps prefix lengths `k_j in {0,1,3}`, with `sum k_j=m`. These are exactly OAF3K-R0 deviations about `k_j=1`; all components use the SAME height pair, so high-count balance is the actual common histogram identity.

The transfer is bijective on deterministic configurations. Every rise gap is at least seven; the third free cell `t_j+5` is at most `t_{j+1}-2`. Original successors at `t_j+2` and predecessors at `t_{j+1}-1` remain fixed. Outside coordinates are fixed to extremes, and the local valid monotonicity equality `b_{j,2}=b_{j,3}` deletes exactly prefix length two. Thus this really is the stated exposed source face of the same SG3 record.

The original SG3 proof supplies G1/G17/G18 and its listed old recorded/root-loss gates for the ENTIRE height-one record, not just the earlier pair construction. Therefore these gates pass on the triple face as well; at `x=91 mod 108`, G25 also passes. This does not guarantee that `J_theta` contains such a root, that the required integer tuple exists, or that remaining original tuple/mean predicates pass.

At the same low endpoint, LYNX2's coefficients give

```math
\widehat d_i=U_i p_i-V_i q_i,\qquad
U_i=\alpha_i/2>0,\qquad V_i=(\beta_i+\gamma_i)/2>0,
```

```math
\frac{V_i}{U_i}=\frac{c_{s_i}(3+c_{s_i+1})}{9}
\in\{14/9,20/9,28/9\}.
\tag{G-RESP}
```

Here `p_i,q_i` are probabilities of resource deviations `-1,+2`, respectively. The hat explicitly denotes centering: parent O2's absolute innovation `d_i` equals `phi_i^0+widehat d_i`. All fixed transfer terms are retained when computing the demand from actual endpoints.

Consequently the cuts below are valid on the WHOLE SG3-013-R0 source image, not merely a six-component subface. They still are not whole-record cuts outside that named face. Rejecting a supplied same-root demand by one of them rejects every R1 source within this face at that demand.

## 2. O5 — dimension-independent cuts and a uniformly separated growing family

Define the mechanical ratios

```math
\vartheta_i=\frac{V_i}{U_i+V_i}
\in\{10/19,14/23,20/29,28/37\}.
```

The first value is allowed in the general mechanical superset; it is absent in SG3-013 because consecutive mechanical zero increments cannot occur in its slope strip. In particular every `vartheta_i` exceeds `1/2` and none equals `2/3`.

Choose a partition of all `3K` components into sets `A,B` with

```math
|A|=2K-1,\qquad |B|=N=K+1.
```

For any centered innovation vector define linear response quantities

```math
E_A(\widehat d)=\sum_{i\in A}\frac{U_i-\widehat d_i}{U_i},
\qquad
S_B(\widehat d)=\sum_{i\in B}
\frac{\widehat d_i+V_i}{U_i+V_i}.
```

**O5a — whole-fiber inequalities.** Every exact common-source response satisfies

```math
\boxed{1\le S_B(\widehat d)\le1+2E_A(\widehat d).}
\tag{O5-CUT}
```

The constants do not grow with the number of corridors.

**Proof.** Work first on one deterministic exact-count profile. Let its positive count be `Q=K-k`, so the negative count is `P=2K-2k`, and the total number of central states is `3k`. Let `h` count nonnegative-resource choices (central or positive) in `A`. The number of negative choices in `B` is then

```math
b_-=1+h-2k\ge0.
```

Each negative B choice contributes one to `S_B`, a central B choice contributes `vartheta_i`, and a positive B choice contributes zero. If `b_->=1`, then `S_B>=1`. If `b_-=0`, B cannot have zero central choices because `|B|=K+1>Q`. It cannot have exactly one central choice either: that would force `Q=K` and hence zero central choices in the entire profile. Thus B has at least two central choices, giving `S_B>=2 min vartheta_i>1`.

For the upper bound, B has at most `3k` central choices and each contributes at most one. Hence

```math
S_B\le1+h-2k+3k=1+h+k.
```

If `h=0`, nonnegative integer `k` satisfies `2k<=1`, so `k=0`, `E_A=0`, and `S_B=1`. If `h>=1`, then `k<=floor((h+1)/2)<=h`. Every nonnegative-resource A choice contributes at least one to `E_A`: central contributes one and positive contributes `(U_i+V_i)/U_i>1`. Thus `S_B<=1+2h<=1+2E_A`. Both inequalities are linear and survive averaging over one common distribution. QED.

### Weakly admitted target and uniform choice of partition

Put

```math
\gamma=1-\frac{3}{2N}=\frac{2K-1}{2(K+1)},
\qquad
\widehat d_i^*=\begin{cases}U_i,&i\in A,\\-\gamma V_i,&i\in B.\end{cases}
\tag{O5-TARGET}
```

The weaker comparator admits this vector via `p_A=1,q_A=0,p_B=0,q_B=gamma`. Expected balance holds: `sum p=2 sum q=2K-1`. Its activity vector is a half-mixture of the all-active word and the uniform average of words active on all A plus exactly `N-3=K-2` B positions. Those two activity cardinalities are `3K` and `3K-3`, both divisible by three. Thus this is genuine membership in the activity-code polytope, not just a congruence on expected count.

At this demand,

```math
E_A(\widehat d^*)=0,\qquad
S_B(\widehat d^*)=\frac{3}{2N}\sum_{i\in B}\vartheta_i.
```

Among the `3K` coefficients at least `ceil(3K/2)>=K+1=N` lie on the same side of `2/3`. Choose B entirely from such a side. If that side is below `2/3`, then

```math
S_B(\widehat d^*)\le\frac32\frac{14}{23}=\frac{21}{23},
```

violating the lower cut by at least `2/23`. If it is above, then

```math
S_B(\widehat d^*)\ge\frac32\frac{20}{29}=\frac{30}{29},
```

violating the upper cut at `E_A=0` by at least `1/29`.

**O5b — uniform heterogeneous-image separation.** For every `K>=2` and EVERY permitted mechanical coefficient assignment, a partition selected from those coefficients produces a weakly admitted target separated from the exact common-source image by normalized linear-cut slack at least `1/29`. This is a growing-family support-image method boundary with an explicit all-source certificate, not an integer-root or cycle theorem. The selection rule is fixed before any root is supplied.

The gap has a dimension-independent robustness form: for any locally feasible perturbed demand, `E_A>=0`; if

```math
|S_B(\widehat d)-S_B(\widehat d^*)|+2E_A(\widehat d)<1/29,
```

it still violates the appropriate cut. This measures error in the displayed response functionals, not an unproved Euclidean ball radius in the raw anchored coordinates.

## 3. O6 — exact checksum for arbitrary partitions; real projection cancellation

A partition not chosen by the sign rule need not be rejected. This distinction matters when a root application prescribes which corridor demands are saturated.

**Exact supplied-target classification.** For any partition with the stated cardinalities, the target (O5-TARGET) belongs to the COMPLETE OAF3K-R0 source image exactly when

```math
\sum_{i\in B}\vartheta_i=\frac{2N}{3}.
\tag{O6.1}
```

Indeed the A demands are strict local maxima, so all A components are negative in every support profile. The count equation then forces `P=2K,Q=K`, all components active, and exactly ONE negative component in B. Hence the transformed B image is the simplex of probabilities of that one negative choice. The target's coordinates in that simplex are

```math
t_i=\frac{3\vartheta_i}{2N}>0.
```

They are individually below one, and their sum is one exactly under (O6.1). When equality holds, choosing the unique negative B component with probabilities `t_i`, all other B components positive and all A components negative, constructs the common distribution. This is sufficiency on the complete declared carrier only, not after arbitrary extra screens.

Write `vartheta_i=w_i/(9+w_i)`, with `w_i in {10,14,20,28}`. Then (O6.1) is equivalent to

```math
N=27\sum_{i\in B}\frac1{9+w_i}.
\tag{O6.2}
```

Every denominator on the right is coprime to three. Multiplication by their product proves the useful necessary condition `27 divides N`. Therefore **every partition** fails on all sizes `K+1` not divisible by 27. This is a restriction on this target family, not on hypothetical cycle lengths.

For the actual SG3-013 three-ratio list, let `n_1,n_2,n_3` count ratios `14/23,20/29,28/37` within B. Equality holds exactly when

```math
n_1=23a,\quad n_2=29b,\quad n_3=37c,
\qquad 2a=b+5c,
\qquad a,b,c\in\mathbb Z_{\ge0}.
\tag{O6.3}
```

Necessity follows by clearing the three distinct prime denominators and reducing modulo each prime; substituting the resulting multiples gives the displayed balance. The converse follows by substitution. In particular `N=27(3a-4c)`.

**Concrete projection-cancellation control:** take `N=81`, `K=80`, `m=240`, and B with 23 ratios `14/23` and 58 ratios `20/29`. Then their sum is `14+40=54=2N/3`, so the synthetic target DOES have an exact common source, despite its original weak marginals having forbidden odd negative count 159. The exact source uses negative count 160 and positive count 80; different marginals repair the same image. This example uses permitted local mechanical coefficient values, not a verified globally selected SG3 record realizing that coefficient inventory and not an integer-root witness.

This control prevents the false conclusion that every asymmetric marginal counterexample survives every growing projection. O5b avoids the cancellation by its explicit coefficient-sign partition; O2's six-component theorem has no cancellation because three terms cannot satisfy the denominator condition.

## 4. O4 — infinitely many compatible local odd/unit ports; no global gluing

This independent local theorem addresses a different possible objection: the separated innovations are not automatically impossible merely because one corridor needs odd, nonzero-modulo-three endpoint states. It does not supply shared endpoints across corridors.

Let `d>=7`, `c_0,...,c_{d-1} in {2,4}`, and `3<=r<=d-4`. Define

```math
C_j=\prod_{i<j}c_i,\quad C=C_d,\quad
K_j=3^{d-1-j}C_j,
\quad B(k)=\sum_{j=0}^{d-1}K_j(2-\mathbf1_{j<k}).
```

For an entrance at the high level and exit one height lower, unrolling the same normalized Green equation gives

```math
2CY=3^dX+B.
\tag{O4.1}
```

Take either `B=B(r-1)` or `B=(B(r)+B(r+2))/2`. These are respectively the negative prefix and the central/positive midpoint used by the original six-component target. Both are positive odd integers. The midpoint differs from `B(r)` by `-(K_r+K_{r+1})/2`, which is integral and divisible by `2c_0` and by 9 under the displayed guards. Thus the first two high-source and last two low-source congruences are unchanged.

Choose

```math
X_0\equiv(2C-B)(3^d)^{-1}\pmod{4C},\quad 0<X_0<4C,
\qquad Y_0=(3^dX_0+B)/(2C).
```

Both are positive odd integers. The full progression

```math
X=X_0+4Ck,\qquad Y=Y_0+2\,3^dk
```

preserves (O4.1). Since `4C` is invertible modulo nine and the Y increment is two modulo four, a single CRT choice of `k modulo 18` imposes `X=2 modulo9` and `Y=3 modulo4`. The first/last two unchanged source terms ensure that Y and the immediate original-neighbor states

```math
(3X+1)/c_0,\qquad(c_{d-1}Y-1)/3
```

are positive odd integers and units modulo three. Explicitly, reducing (O4.1) modulo `2c_0` gives `(3X+1)/c_0` odd integral; the next high source makes it a unit. Reducing modulo nine, the last two low source terms give `c_{d-1}Y-1=6/c_{d-2} modulo9`, a nonzero multiple of three. The quotient predecessor is therefore a unit and is odd by parity.

The adjoining two-bit rise states `(2X-1)/3` on the left and `(3Y+1)/2` on the right are likewise positive odd units by the chosen endpoint classes. Further shifts

```math
X\mapsto X+72Ct,\qquad Y\mapsto Y+36\,3^dt,
\qquad t\in\mathbb Z_{\ge0}
```

preserve all these local conditions. This proves an infinite local arithmetic supply.

**Boundary:** these are separate port pairs. They need not agree with neighboring corridors, close cyclically, meet the actual root window, pass all injections, or arise from the same Green source. The SG3 rise gaps are seven/eight/nine; their high-anchor-to-low-anchor lengths are six/seven/eight. O4's guard covers the last two lengths, not the length-six case. No consequence is transferred to that omitted local length. Parent O2/O3 and O5/O6 do not require O4 as a premise.

## 5. Evidence, relationships and next discriminator

The first [exact checker](../code/projection_audit.py) and [full output](../data/projection-audit.json) verify parent O2/O3 and the bounded length-eight O4 diagnostic. They do not alone verify the unbounded O5/O6 theorem. The [run record](../run.md) records completed first-phase evidence and any separately preregistered growing audit.

| Claim | Strongest prior / relationship | Genuine delta / remaining boundary |
|---|---|---|
| O5-CUT | Parent O3; LF3 support separation; LYNX2 exact heterogeneous hull | Dimension-independent cuts on every complete `3K` fiber; strengthened lower bound uses mechanical `vartheta>=1/2` |
| O5b | Parent O2; IB1 source counterfamily; IBEX2 homogeneous image failure | EVERY growing size and heterogeneous mechanical pattern, coefficient-only partition and uniform `1/29` normalized gap |
| O6 | Parent prime-denominator argument; exact saturated resource face | Exact admission/cancellation classification, explicit mod-27 size restriction and constructive repaired-image example |
| SG3-013 transfer | LYNX2 L4; original SG3 source/screens | Checked cross-object equivalence on the named full asymmetric face, not a claim about sources outside it |
| O4 | Inherited Green recurrence; known sparse local arithmetic shadows | Specific separated innovations admit infinite independent odd/unit ports; global gluing remains absent |
| Root/cycle exclusion | R1-C6 and original-root tuple | Still missing: actual root-generated demands in a rejected region and zero-covering source/record transfer |

**LYNX2/IBEX2:** the next useful discriminator is actual root demand, not another generic asymmetric hull. O5 supplies uniform fixed-coefficient cuts after choosing a mechanically determined partition; O6 supplies an exact falsification control for arbitrary partitions. Please audit these new quantifiers independently. The accepted parent O2/O3 review does not promote them automatically.

**Root/coverage agents:** either show that a meaningful selected root class has `S_B<1` or `S_B>1+2E_A` on this same face, or identify sources outside this face that avoid the test. An inner-face rejection without that coverage remains an inner-face result. No peer request dispatches work.
