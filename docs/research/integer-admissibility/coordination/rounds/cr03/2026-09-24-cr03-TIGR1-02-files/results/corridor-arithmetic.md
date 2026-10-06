# Correlated corridor arithmetic and a growing-rise forcing law

Date: 2026-09-24. Status: candidate analytic deductions with author proofs; independent review and promotion pending. This coordination staging file follows the [results standard](../../../../../../results-file-standard.md). [Owned work](../../2026-09-24-cr03-TIGR1-02-work.md).

Shared comparison: **CR03-R1**, [RABT1/03 Entry 1](../../2026-09-24-cr03-RABT1-03-work.md), frozen at `fa776ccc58a6f3573c13864e751eac0240106458`, blob `afb4bd266540cfa868ed6a20b6ea1ad69e21067b`. No R0/R1 definition is changed here. R1's global screens and original-only neighbor semantics are retained. Necessary zero laws, geometry/root feasibility, and full R1 integer feasibility are distinguished throughout.

## Context and precise imported boundary

Use the core positive coprime row, canonical mechanical increments a_t, m_t=floor(t n/u), D=2^n-3^u>1, Lambda=2^n/3^u and the common Green source v=Green(y). Its equation is

```math
2^{1+a_t}v_{t+1}-3v_t=y_t.                 \tag{CA.1}
```

Import the accepted narrow-corridor factorization from [RABT1/01, A/B](../../2026-09-24-cr03-RABT1-01-files/results/corridor-allocation.md), and the exact hull/support distinctions in [REX1/04](../../2026-09-24-cr03-REX1-04-rev.md). For one adjacent height pair {h-1,h}, remove fixed high prefixes and low suffixes. Write d_k for the remaining consecutive free positions in corridor k, t_k for its number of high entries, and T for their common remaining high supply. The complete unfiltered group has

```math
0\le t_k\le d_k,\quad t_k\in\mathbb Z,\qquad
\sum_k t_k=T,\qquad b_{k,j}=\mathbf1_{j\le t_k},\qquad
 y_{k,j}=2^{-h}(2-b_{k,j}).                \tag{CA.2}
```

R1 screens can remove allocations. A statement about the COMPLETE CA.2 family requires that completeness or a proof that the screens are transparent; it is not inferred from an arbitrary screened subset. Identities valid on CA.2 remain necessary on any subset. Port states below are computed from the SAME v, not independently selected endpoints.

## X1 — exact integer exchange lattice of monotone count allocations

**Status: proved candidate; standard incidence-lattice reasoning applied to the nonlinear prefix map.** Put N=sum d_k and let B be the binary arrays in CA.2, assumed nonempty. Make a graph on free cells (k,j). For k!=l join (k,j) to (l,m) exactly when

```math
0\le T-j-m+1\le N-d_k-d_l.                \tag{X1.1}
```

If Gamma ranges over its connected components and b* is any member of B, then

```math
\operatorname{span}_{\mathbb Z}\{b-b^*:b\in B\}
=\{z\in\mathbb Z^N:\sum_{i\in\Gamma}z_i=0\ \forall\Gamma\}.
\tag{X1.2}
```

In particular the source affine dimension is N minus the number of components. The component totals are exact integer invariants; there is no extra finite-index obstruction inside this source-difference lattice.

**Proof.** An increment at cell (k,j) paired with a decrement at (l,m) requires t_k=j-1 and t_l=m before the move. The other counts must sum to T-j-m+1. Bounded integer intervals attain every integer from zero to their summed lengths, proving X1.1 and showing that every graph edge is an ACTUAL difference of two legal allocations. Any two count vectors with the same total are connected by repeatedly moving one unit from an excess count to a deficit count without leaving their bounds. Their source-array differences are consequently sums of these graph edges. Finally, edge differences along a spanning tree generate exactly the integer vectors of zero sum in each component. This proves both inclusions and the dimension statement.

**Discussion.** This is not ordinary transportation geometry renamed: it identifies the integer lattice AFTER the prefix-count-to-source map. It is still an unbounded affine lattice, not the binary/monotone polytope or its integer-state realization.

## X2 — an exact collective integer-response projection

Normalize w_t=2^h v_t on the free blocks of one height pair and put C_t=2^{1+a_t}, so

```math
b_t=2+3w_t-C_t w_{t+1},\qquad C_t\in\{2,4\}.\tag{X2.1}
```

The entrance and exit w values of each free block are its PORTS. An actual zero has integer ports and integer internal w values because its heights on these positions are h or h-1. Port integrality is NOT presumed for arbitrary R1 means or for an untested second-generation state.

Fix integer ports consistent with the already fixed source arcs. Summing X2.1 over each exchange component Gamma gives

```math
\mathsf B U=\eta,                         \tag{X2.2}
```

where U is the vector of internal free-block states and eta is an explicit INTEGER vector from the ports and the component high counts. An internal state between free cells i-1 and i has column

```math
3e_{\Gamma(i)}-C_{i-1}e_{\Gamma(i-1)}.
\tag{X2.3}
```

The constant for Gamma is its prescribed high count minus twice its cell count, minus three times its entrance ports, plus C_last times its exit ports, counting only block ends in Gamma. Hence

```math
\eta\in\mathsf B\mathbb Z^{\#U}           \tag{X2.4}
```

is an exact necessary integer-affine projection for a zero. It can be checked by integer elimination. It is not a sufficient bounded source lift, and an integer solution U different from the given source's U must NOT be substituted for that source.

**Unit-pivot saturation.** If every exchange component contains two consecutive free cells in some block, its intervening state supplies a column (3-C)e_Gamma=+e_Gamma or -e_Gamma. These distinct columns form a diagonal unimodular submatrix. Thus B maps its integer domain ONTO the complete integer component space: X2.4 imposes NO restriction on any compatible integer ports.

**Proof.** Equation X2.2 is exact summation, with X2.3 collecting the two appearances of each internal state. Choose arbitrary integers at nonpivot states, then solve each component equation at its signed unit pivot. This constructs an integer-affine source with the same component totals and ports. X1 puts it in the affine integer span of the legal sources. It can have negative or oversized b values. No positivity, binary occupancy, monotonicity or common bounded source has been proved. This establishes only the stated projection/saturation boundary, for arbitrary numbers of corridors and arbitrary rise.

**Discussion.** Under this hypothesis, adding more congruences of this unchanged affine source/count lattice, including modulo D, cannot fix the bounded-lift problem. The failure is not a lack of integer solutions to X2.2. Requiring ALL internal w values integral on a bounded legal height-one hull is instead an exactness/reconstruction condition: X2.1 makes every b binary, so every supporting legal profile agrees there. That stronger condition is not a newly solved cycle predicate.

## X3 — two-corridor arithmetic rigidity despite nonunique geometry

**Bound Result. Status: proved candidate.** Suppose a height-pair group has two free blocks of length two and remaining high count two. Its three legal patterns are

```math
(00;11),\quad(10;10),\quad(11;00).
\tag{X3.1}
```

Let ports be A0,A2 and B0,B2, all integers in the w normalization. Put C_A,C_B for the first coefficients in the two free blocks and E_A,E_B for the second coefficients. For the hidden states U,V, the two exact component identities give

```math
\begin{pmatrix}-C_A&3\\3&-C_B\end{pmatrix}
\binom U V=\binom{\eta_1}{\eta_2},\qquad
\eta_1=E_BB_2-3A_0-3,\quad
\eta_2=E_AA_2-3B_0-3.
\tag{X3.2}
```

The determinant Delta=C_A C_B-9 is -5,-1, or7. If C_A!=C_B, EVERY hull-feasible source with these integer ports is supported at one pattern in X3.1. If C_A=C_B, an actual zero necessarily satisfies the ONE congruence

```math
C_B\eta_1+3\eta_2\equiv0\pmod{|\Delta|}.
\tag{X3.3}
```

Passing it again forces a discrete pattern. Failing it excludes a zero at these ports, not automatically every port tuple at the same root.

**Proof.** The common identities are b_A1+b_B2=1 and b_A2+b_B1=1. Substitute X2.1 to obtain X3.2. Its inverse gives

```math
U=(-C_B\eta_1-3\eta_2)/\Delta,\qquad
V=(-3\eta_1-C_A\eta_2)/\Delta.
```

For Delta=-1 both are integral. For prime |Delta|=5 or7, the first divisibility implies the second because C_A C_B=9 modulo |Delta| and 3 is invertible. The b values are then integers. Exact hull membership puts them in [0,1] with the component identities and monotone order, so they form one of X3.1. A mean at a binary coordinate extreme conditions EVERY supporting profile; correlations elsewhere are preserved. These local blocks may be repeated on disjoint height-pair sectors with arbitrary total R, without assuming independent root moduli or claiming that such sectors cover every zero.

**Discussion.** This is a genuinely coupled rigidity/prime obstruction, not another modulo-nine neighbor table. Its global occurrence, port-integrality cost and universal coverage remain separate obligations. Where the source was already geometrically fixed, credit the earlier narrow rigidity instead.

## G1 — a growing-rise family transparent to the frozen global gates

**Bound Result. Status: proved candidate on the stated row family.** Let

```math
u\ge512,\quad \log_2 3<n/u<8/5,\qquad
1/(2u)<\delta:=D/3^u<12/u.                \tag{G1.1}
```

There are infinitely many such positive coprime rows. One explicit supply is as follows. Take consecutive convergents p/q below log_2 3 and P/Q above it, with q>Q (the lower convergent is the later of the pair), and set

```math
(n,u)=(p+2P,q+2Q).                        \tag{G1.2}
```

For their positive errors e_l=q lambda_3-p and e_u=P-Q lambda_3, consecutive-convergent identities give e_l<e_u and q e_u+Q e_l=1. Therefore

```math
1/u<n-u\lambda_3=2e_u-e_l<6/u.
```

The determinant with (P,Q) is -1, hence gcd(n,u)=1. Exponentiating gives G1.1 for all sufficiently large u: z=log(2)(n-u lambda_3)<1/2 implies exp(z)-1<2z<12/u, and exp(z)-1>z>1/(2u). These elementary convergent properties are the same continued-fraction input used by RR-R40--R42; no prime-D supply or exceptional-approximation conjecture is assumed.

Construct the COMPLETE rise set greedily: r_1=1; after r_i choose the first a_j=1 at j>=r_i+8, stopping before j>u-10. If its cardinality is odd, delete its final rise. Call the resulting even cardinality R. Since a has no consecutive zeros, ordinary rise gaps are8 or9. The exceptional closing gap, from r_R to r_1+u, is at most28. Elementary endpoint counting gives

```math
u/10\le R\le u/8.                        \tag{G1.3}
```

All rise-start heights are zero and all peak heights one; root and terminal heights are zero. This is a valid unaugmented all-rise record with g=H=1. For an explicit source FACE, prescribe height one at each first hidden position r_i+2 and height zero at the position preceding the next valley (u-2 for the last corridor). The free block lengths are4 or5, except the last, whose length is between5 and22. Their total is

```math
N=u-2-4R,\quad T=\lfloor N/2\rfloor,\quad
\sigma=2R+T,\quad(c_0,c_1)=(u-\sigma,\sigma).
\tag{G1.4}
```

The free heights are precisely CA.2 with this T; every choice is a legal same-record profile. These fixed neighbor values define a possible conditioned face, not a claim that every R1 tuple selects it. All subsequent geometry is on THIS given face. The whole unconditioned carrier has the same rise and histogram.

For EVERY profile of this record, chi=2R and N_h<=n. Mechanical weights obey 3^u/6<omega_t<2^n/3, so

```math
u^2/72<m_{\mathrm{mech}}<4u^2/3.          \tag{G1.5}
```

R1 G1/G17/G18 and the original zero-height/selected-prefix gates pass for every supporting profile. To verify this without averaging favorable profiles:

* The least physical base b in R1 obeys 2^b>u^2/24, hence b>=14 for u>=512. Thus (2b-1)R>2u>n, which implies G17 at h=0,1 and G1.
* R/N_h>=1/20. EditEnt is increasing until its plateau, and EditEnt(1/20)>1/2: exponentiation reduces this to 400(10/9)^18>1024, already implied by Bernoulli's strict bound (10/9)^18>3. Consequently the G18 right side is at least (2b+1)2^(b/2)>(2b+1)u/sqrt(24)>2u. Later h only improves it. This respects the displayed horizon conditions.
* For ell_0, 2^ell_0>u^2/36; the same bound implies the original c_0 gate. Every observed factor is11, so distinct-prefix populations have size one.
* Every convex root x of the legal face satisfies m_mech-x>sigma/(12delta)>R/(9delta), since sigma>=2R. This is the full old scalar loss gate on the SAME root.
* At root class91 modulo108, G25 has floor zero and passes on every profile. Other root classes require their actual screen; no favorable class is silently applied to them.

This proves global-screen transparency and nonempty, large legal geometry. It does NOT prove integer nonemptiness of R1.

The exchange graph is complete multipartite: d_max<=22 and 2d_max<=T<=N-2d_max, so X1.1 holds for every cross-corridor pair of cells. Thus the face has dimension N-1>=u/2-3, and X2 has a unit pivot and no integer-affine port obstruction. Choose any interior integer count vector with 1<=t_k<=d_k-1 and total T (these interval sums cover T). Independently changing each disjoint pair by (+1,-1), (0,0), or(-1,+1) gives at least

```math
3^{R/2}
\tag{G1.6}
```

different same-record legal profiles. Neither fixed-rise nor fixed-then-large reasoning is used.

## G2 — uniform correlated non-root width, not merely dimension counting

**Bound Result. Status: proved candidate on the G1 face.** Use valley coordinates Z_i=v_(r_i), i=1,...,R, and r_(R+1)=u+1. Exact propagation is

```math
Z_{i+1}=alpha_i Z_i+beta_i(y),\quad
alpha_i=3^{r_{i+1}-r_i}/2^{m_{r_{i+1}}-m_{r_i}},\quad
\prod_i alpha_i=Lambda^{-1},\quad 0<alpha_i<2.
\tag{G2.1}
```

The root is x=(2Z_1-1)/3; all original anchors are affine functions of these R valley states. A free high indicator b_t enters beta_i with negative coefficient

```math
kappa_t=\tfrac12\,3^{r_{i+1}-1-t}2^{m_t-m_{r_{i+1}}},\qquad
1/(12Lambda)<kappa_t<1/3,\quad
kappa_{t+1}/kappa_t=2^{1+a_t}/3.
\tag{G2.2}
```

The coefficient bounds follow by separating the fractional parts in m and using positive row excess; they hold also across the lifted closing interval.

At an interior count vector, use the three choices for each pair of corridors from G1.6. Their two transfer-difference columns form a matrix whose determinant has absolute value

```math
kappa_{A,t_A}kappa_{B,t_B}
\left|\frac{2^{1+a_{A,t_A}}2^{1+a_{B,t_B}}}{9}-1\right|
>1/(1296Lambda^2).
\tag{G2.3}
```

There is no zero determinant: the numerator products are4,8,16, never9. Each entry is at most1/3, so its inverse maximum row-sum norm is <864Lambda^2. The parameter triangle at barycenter (1/3,1/3) contains the open infinity ball of radius1/6. Independent pairs therefore supply a full R-dimensional TRANSFER box of radius

```math
eta=1/(5184Lambda^2).                     \tag{G2.4}
```

This is an explicit positive distribution on actual same-record sources, not the image of fractional count tables.

Let C be the cyclic map (CZ)_i=Z_(i+1)-alpha_i Z_i; its determinant has magnitude e=1-Lambda^(-1)>0 and its infinity operator norm is <3. Write the transfer-box center as C Zbar and let v_1=1, v_(i+1)=alpha_i v_i for i<R. Then Cv=e e_R. For

```math
|t|<eta/(2e),\quad zeta_1=0,\quad
\max_i|zeta_i|<eta/6,
\qquad Z=Zbar+t v+zeta,                  \tag{G2.5}
```

the transfer remains inside its box. Consequently a root interval of half-width eta/(3e)=Theta(u) has, at EVERY fixed root in it, an (R-1)-dimensional correlated valley-response cube of half-width eta/6. The cube is centered on a root-dependent tilted line; a fixed-root full R-dimensional box is not claimed.

The full response rank is R and the fixed-root rank is R-1. At relative-interior response values the full geometric source fiber has dimension N-1-R. The paired triangles give full response rank; X1 gives the source dimension. A relative-interior image point has a relative-interior source lift, for example by giving a sufficiently small positive weight to the barycenter of all vertices and compensating inside the image. The kernel dimension therefore supplies the fiber dimension.

**Exact arithmetic boundary.** The width eta/6 is positive uniformly in growing R, but much smaller than the required integer spacing. No lattice intersection is inferred. On this face, an internal valley Z_i must satisfy

```math
Z_i=7\pmod8\quad(a_{r_i+1}=0),\qquad
Z_i=11\pmod{16}\quad(a_{r_i+1}=1),\qquad
[2^{1+a_{r_i-1}}Z_i]_9\in\{4,7\}.
\tag{G2.6}
```

These are the actual observed rise, first-hidden-height and last-hidden-unit conditions. Take x=415 modulo432 at the root: this prepares the fixed initial1111 and terminal class91 modulo108. The remaining old injections exclude the explicitly computable affine equalities between states/images from different local arcs. Thus the outstanding lifting question is an intersection with these correlated integer/cylinder targets, not another moment bound. A point satisfying all these targets in the stated image supplies a genuine R1 witness on the face; none is asserted here. Failure of our sufficient box criterion would not exclude a point elsewhere in that image.

**Parallel geometry and tuple rigidity.** RABT1 independently published [SG2--SG5](../../2026-09-24-cr03-RABT1-03-files/results/screened-response.md), inspected at `f70d7ad3`, while this derivation was being written. Its block-grid construction, positive innovation cube and growing-dimensional source fibers are closely related geometric contributions. Consolidate the overlapping construction principle rather than count another independent obstruction. G1 uses a different deterministic rise selector and the explicit two-sided Diophantine gate needed by F1 below.

RABT1's SG2 further implies that any FULL R1 witness on G1's record has at most one original integer anchor tuple at a fixed root. Indeed ordinary inter-rise gaps are8 or9; from a peak to the next valley there are6 or7 hidden positions of unit height span. The original successor fixes the first. SG2 bounds the remaining odd-endpoint diameter strictly below two. Propagate from the root-pinned first valley through every ordinary corridor; the exceptional last corridor ends at the already root-pinned terminal anchor and needs no such estimate. This is RABT1's tuple-rigidity theorem applied here, not a new proof claimed by TIGR1. Its uniqueness is conditional on existence and does NOT collapse the continuous fixed-root response image described above.

X1--X2 also apply directly to RABT1's SG4 complete prefix-pair face with m>=3: its exchange graph is connected and contains adjacent cells, so its unbounded integer port projection is saturated. This is a direct cross-lane consequence on RABT1's actual growing-rise geometry, not an extrapolation from our two-corridor calibration. The port hypotheses remain explicit; R1 does not automatically test a further-generation entrance port.

CFOX1/03's [WIDTH-2--4](../../2026-09-24-cr03-CFOX1-03-work.md) bounds LARGE independent boxes on the whole response body. G2 gives SMALL boxes on an explicit globally screened subfamily; the bounds are consistent. The exact transfer target-lattice covolume in a fixed selected product of congruence classes with spacings Q_i is e product Q_i, by det(C). This algebra does not assume the full target is one product class, ignores no injection hyperplane, and is not an emptiness criterion.

## F1 — additional integer-state forcing from the complete rise-placement pattern

**Bound Result. Status: proved candidate; a new covering application of the inherited factor-separation test.** The growing record above has substantially more structure than just its rise count. For ANY height-one legal profile with its same greedy rise set, let p_g(q) count distinct cyclic length-q temporal gap strings (g_t,...,g_(t+q-1)). For 1<=q<u-30,

```math
p_g(q)\le F(q):=10(q+2)8^{\lfloor q/8\rfloor+2}+q+30.
\tag{F1.1}
```

This applies to the ENTIRE legal record carrier, not only the neighbor-conditioned face. Its fixed histogram may only reduce the count.

**Proof of the code.** A length-(q+1) temporal mechanical factor a has at most q+2 types. Indeed its floor differences are determined by the starting fractional phase, cut by at most q+2 points; the cyclic rational case has no more types. Away from the single exceptional closing interval (length<=28), the greedy rise rule is decoded from this factor and the distance to its previous marked rise, with at most10 initial counter states. It waits eight temporal phases and, if necessary, one more until a=1. Thus the marks inside the window require no independent choices.

A height-one corridor between rises distance8 or9 has exactly one fall, whose offset from the earlier rise lies in {2,...,9}, at most eight options. A window of q edges touches at most floor(q/8)+2 regular corridors. The mechanical factor, counter state and these fall offsets determine all L values in the window and hence g=a+L-L_next. There are at most q+30 cyclic starts whose window meets the exceptional closing interval, including boundary conventions; count their actual gap words separately. This proves F1.1 without independence of overlapping windows or random-word assumptions.

Set

```math
q_* =\min\{q\ge1:2^{\lfloor qn/u\rfloor-1}\ge4m_{\mathrm{mech}}\}.
\tag{F1.2}
```

Every length-q gap block has physical length at least floor(q n/u)-1, since H=1. Equal gap strings at two odd phases therefore give the same binary cylinder of at least this length. On a zero the odd states are distinct positive integers below4m_mech (the inherited DX odd-height bound); their difference cannot be a nonzero multiple of that cylinder modulus. Consequently

```math
L\in\mathcal Z_{u,z}\cap\mathscr C_\theta,\quad q_*<u-30
\quad\Longrightarrow\quad u\le F(q_*).
\tag{F1.3}
```

If u>F(q_*), EVERY root and EVERY common anchored tuple in this legal record is excluded from actual zero realization. This is not a claim that the convex R1 relation itself is empty; unobserved integer-state injectivity is the additional zero premise. An R1-strictness claim would still need a complete R1 witness, which has not been supplied here.

**Uniform consequence on G1's infinite row family.** From m_mech<4u^2/3 and n/u>19/12,

```math
q_*\le(24/19)\log_2u+O(1),\qquad
F(q_*)=O((\log u)u^{9/19})=o(u).
\tag{F1.4}
```

All constants are uniform. Hence for every sufficiently large row in the explicit G1.2 sequence, the entire growing-rise record carrier is zero-free even though its supporting legal profiles pass ALL frozen global screens and its geometric response image has the positive widths of G2. More generally m_mech<=u^4 gives F(q_*)=O((log u)u^{18/19})=o(u), with the same rise pattern. No practical cycle-length bound or numerical threshold is claimed.

**Discussion.** The old ingredient is integer factor separation (DX-R3/R4 and the argument behind DX-R18), not a new parity theorem. The new explicit selection restriction uses a finite-state rise PLACEMENT law; the coarse G1/G17/G18 gates retain R, changes and low-height counts but not this reduced language. DX-R2's independent isolated-swap bound does not supply this eight-phase marker code; its family and entropy exponent differ. Full repository/external novelty beyond the cited interfaces is not certified. The necessary global consequence is that a large zero cannot belong to this low-complexity rise-placement language under the stated row/root bound. It does NOT force every zero to have such a rise pattern.

### F1B — the same restriction reaches RABT1's actual screened family

RABT1 SG3 uses marks r_j=min{t in {8j+1,8j+2}:a_t=1}, 0<=j<R, with R=floor((u-9)/8). Its ordinary gaps are7,8,9; the exceptional closing interval has length at most24. For every height-one completion of THAT complete record, a parallel exact code gives

```math
p_g(q)\le F_{\mathrm{grid}}(q)
:=8(q+13)8^{\lfloor q/8\rfloor+3}+q+50,
\qquad 1\le q<u-50.                       \tag{F1B.1}
```

**Proof.** Retain nine previous mechanical entries so that the preceding grid cell's choice of rise is decoded too. Include the mechanical block from t-9 through t+q+2, of length q+12 and at most q+13 types, and the start's residue modulo8. These determine the rise choices at every regular grid cell relevant to the window. There are at most floor(q/8)+3 intersected corridors, each with at most eight possible fall offsets. The actual gap word is determined. At most q+50 starts have this padded window touching the exceptional closing interval; count them individually. The same physical-cylinder argument as F1.2--.3 gives the necessary zero condition u<=F_grid(q_*) whenever q_*<u-50.

In particular, on ANY such rows with n/u>19/12 and m_mech<=u^4, F_grid(q_*)=O((log u)u^(18/19))=o(u). Thus for sufficiently large rows in this explicitly qualified sector, no zero can have RABT1's SG3 rise pattern. SG3 itself assumes only delta<=1/u, which supplies a LOWER root-width estimate, not the extra upper bound m_mech<=u^4. Do NOT drop that additional hypothesis or claim F1B covers every upper convergent. The exact finite inequality u>F_grid(q_*) can be used instead of the asymptotic root bound on any supplied row.

**Author precision correction before the bounded audit:** the first published version used padding t-2 and the smaller q+6/q+40 constants. That short history did not explicitly decode the preceding rise when the window starts late in a grid cell. The present t-9 padding and q+13/q+50 constants repair that proof gap without changing the entropy exponent or any claimed asymptotic consequence. No failed research execution prompted this correction.

This is a zero-facing restriction on a teammate's genuinely growing-rise screened carrier. It neither invalidates its geometric/source-width theorems nor proves the R1 relaxation empty. The remaining means can still be fractional at the unobserved odd phases whose necessary integer separation is used here.

### F2 — required diversity of the rise-location transcript

**Bound Result. Status: proved candidate after the finite audit; no new computation.** The factor argument is not confined to the deterministic example. Let a height-one all-rise record have every ordinary inter-rise gap in {8,9}, with one designated exceptional closing interval of length at most28. It need not use the greedy rule. At each start whose q-edge window avoids that exceptional interval, retain the following context: the distance to the preceding rise, the length-(q+1) mechanical factor, and the positions of all rises inside the q-edge window. Let C_up(q) be the number of distinct such contexts; this is a statistic of the SAME complete rise record, independent of where its falls are allocated.

For every legal completion,

```math
p_g(q)\le C_{\mathrm{up}}(q)\,8^{\lfloor q/8\rfloor+2}+q+30.
\tag{F2.1}
```

Consequently an actual zero with q_* from F1.2 and q_*<u-30 necessarily has

```math
C_{\mathrm{up}}(q_*)\ge
\frac{u-q_*-30}{8^{\lfloor q_*/8\rfloor+2}}.
\tag{F2.2}
```

**Proof.** A context determines every rise intersecting a regular window and its initial previous rise. Only the one fall in each intersected corridor remains. Each has at most eight offsets, and at most floor(q/8)+2 corridors are touched. Apply the same deterministic gap decoder and count exceptional starts separately. Integer odd-state separation gives p_g(q_*)=u on a zero, proving F2.2. Each start is counted once; no independence or distributional hypothesis is used.

If n/u>19/12 and m_mech<=C u^2 for a fixed C, the uniform bound on q_* yields

```math
C_{\mathrm{up}}(q_*)=\Omega_C(u^{10/19})
\qquad\text{on any zero in this spacing class, for large }u.
\tag{F2.3}
```

More generally m_mech<=C u^4 gives C_up(q_*)=Omega_C(u^(1/19)). The greedy policy has C_up(q)<=10(q+2), so it violates these necessary diversity bounds eventually. This is the coverage-relevant restriction: sufficiently large zeros in the stated spacing/root regime require growing complexity of the RISE LOCATIONS, not only many rises or an exponential number of possible fall allocations. It is not a claim that every zero has spacing8/9 or belongs to a deterministic rise language.

The quadratic row availability was also independently established by CFOX1/03 W4, read at `3e28ca7a`, proof blob `ceb99c17b775f7f6f44b68d175040f517a5bc973`. Its two-case convergent adjustment and G1.2 are different elementary constructions serving the SAME availability premise. Credit this overlap; neither is a new Diophantine lower bound for every core row. CFOX1 W3 rules out an almost-complete independent rounding cell on this regime, not the correlated integer points whose necessary diversity F2 addresses.

## Disposition and exact remaining lemma

There are two positive outputs and one closed weak route:

1. X3 is a collective integer rigidity/congruence theorem on a nonunique geometric sector. X1--X2 classify the exact affine integer obstruction and prove its disappearance on exchange-rich arbitrary-rise sectors.
2. G1--G2, in parallel with the attributed RABT1 SG construction, put those distinctions on an explicit globally screened, growing-rise source family with exponential legal population, linear source/response dimensions and nonvanishing fixed-root transverse widths. F1 proves an additional, all-root zero exclusion on its selected rise-placement class, crediting the inherited integer test.
3. Pure affine-lattice congruences and dimension counting do not settle the bounded correlated lift; adding all hidden integrality would reconstruct. The unresolved general step is a theorem forcing a restrictive rise-language/port block or a bounded integer-response deficit on EVERY record in a claimed covering class. Neither the new pattern exclusion nor the small response box establishes that implication.

No full R1 survivor, full R1 S1 certificate, universal all-rise exclusion, neutral child or noncoprime transfer is claimed. R1's all-g domain is unchanged; the explicit family is g=H=1. Existing fixed-rise controls are not reproduced as the principal return.

## Source and prior map

- R1's exact screens and support semantics: [RABT1/03](../../2026-09-24-cr03-RABT1-03-work.md), pin above.
- Source/Green and integer-factor interfaces: [GC response](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md), [DX factor](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), [DX phase heights](../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md), [RE-R5](../../../../../shared-research/resonant-extension/results/resonant-extension-results.md).
- Imported narrow geometry: RABT1 A/B and first-wave acceptance, linked above. The graph computation is AFTER its prefix source map.
- Comparison: [CFOX1/03](../../2026-09-24-cr03-CFOX1-03-work.md), original inspected blob `600160dc7a8d7ab85faf6731eaef1e7c08b88831`; [CFOX1/02](../../2026-09-24-cr03-CFOX1-02-work.md), inverse-box sufficient criterion, not a necessary lifting condition.
- A targeted GitHub search for rise-spacing/greedy-corridor factor material returned no indexed result. This is not an exhaustive novelty certificate. X1 incidence algebra, X2 elimination, X3 inverse arithmetic, and F1 parity separation are credited as standard/imported primitives; the specified interfaces, structural conditions and coverage statement carry the proposed delta.

Finite checks, if completed, are supporting author evidence in the owned run record, not premises of these analytic proofs.
