# Two-sided weighted capacity on complete integer components

Owner: `cr05/WOLF3/03`; created 2026-09-26 08:32 -07:00 (America/Los_Angeles).  
Status: author-proved candidates TS2–TS4; independent semantic review pending.  
Parent and TS1 proof: [WOLF3/03](../../2026-09-26-cr05-WOLF3-03-work.md).  
Object/policy: `WOLF-TS/R0`, on UNCHANGED CR03-R1; this is a necessary test, not a strengthened witness definition.  
Sources: canonical baseline `3f09e84da43121ac087f819c1a263f63df805fa4`; [BEAR2/02](../../2026-09-25-cr05-BEAR2-02-work.md) BF7a/BF7b, blob `8af8c0a58587b2d8c428d0fc745a5988591ac91b`; the same RR-R48/R49 imports as the parent. No finite computation is a premise of the analytic claims.

## 1. Consequence and comparison receipt

**New coverage.** At the same logarithmic arithmetic scale, every original valley in a sufficiently long short-link component can be counted, even when it has too few outgoing edges for a forward-only window. A past/future code is compared at that SAME original integer state. The weighted budget then forces rapid returns inside the long components that supply those centers, not merely somewhere else in the record.

The eight comparison items are fixed as follows. Domain: all positive coprime core rows, positive-rise records, all terminal strata, arbitrary global height. Observations: unchanged original all-rise anchors; only the test-window selection is new. Root: unchanged candidate root and actual tuple, with the RR-R49 same-mean scale M. Witness: one complete R1 distribution; no source replacement. Inherited restrictions: all frozen R1 clauses remain imposed; whole short level links use RR-R48.1/RR-R49.1, not additional neighbor generations. Charging: one code per selected ORIGINAL center, exact spacing-two covering incidence, no independent overlap charge. Relaxation: the abstract hill language overcounts actual fixed profiles; it never constructs a witness. Boundary/prior: mechanical R=0 is unchanged and outside this positive-rise test; BEAR2's weighted pressure is imported, while the same-center CRT selection and component population are the present change.

## 2. Record-only components and the fixed window policy

Write

```math
\lambda=n/u>\log_2 3,\qquad
M=\min\{m_{\rm mech},(2^n/3^u)x\}.
```

List cyclic original rise starts t_j, valley bases b_j and temporal spacings d_j=t_{j+1}-t_j. A link is short level exactly when

```math
b_{j+1}=b_j,\qquad d_j\in\{2,3,4,5\}.
```

This is BEAR2 BF7a's integer region. Between its rise-successor and next valley there is one unit drop over at most four edges. RR-R48.1 fixes the whole link within every supplied R1 witness, and RR-R49.1 gives the actual integer trajectory of its SAME mean. Extra original auxiliary anchors only subdivide that corridor.

Take maximal cyclic components of these links. A proper component has a lifted interval [P_i,Q_i], a common valley base b_i, temporal length D_i=Q_i-P_i, and m_i short links. It has m_i+1 distinct original valley nodes, INCLUDING both boundary valleys. Different proper components have disjoint valley-node sets because at least one excluded rise link separates them.

Fix integers h>=0 and q>=1 with q+8<u. Select every original valley of every component with b_i<=h and D_i>=q. Let the number selected be

```math
K(q,h)=\sum_{i:\ b_i\le h,\ D_i\ge q}(m_i+1).
\tag{TS-D1}
```

If all links form one cyclic short-level component, use all R original valleys when its common base is at most h, and set K=R; otherwise K=0. Count no artificial duplicated endpoint at the seam. Empty selections make the following inequalities vacuous.

For a selected center t in a proper component, choose the q-edge window with left endpoint

```math
s_t=\max\{P_i,\min\{t-\lfloor q/2\rfloor,Q_i-q\}\},
\qquad p_t=t-s_t\in\{0,\ldots,q\}.
\tag{TS-D2}
```

Its p_t past and q-p_t future edges all lie in that same component. In the full-cycle case use s_t=t, p_t=0 with cyclic lifting. The entire policy is record-determined. Source values can differ between witnesses; the geometry, selected centers and splits do not.

Cover [s_t,s_t+q] by whole short links, beginning at the last valley at or before s_t and stopping at the first valley at or after s_t+q. Let a_t in {0,...,4} be the initial offset, d_t^cov its total duration, and k_t its number of spacing-two links. Then

```math
q\le d_t^{\rm cov}\le q+8.
```

Every covering link is still in the SAME fixed component. The q+8<u hypothesis ensures no cover uses a link twice in one period.

Let mu_j count selected covers containing the spacing-two link j, and put

```math
J_2(q,h)=\sum_{t\ {\rm selected}}k_t
       =\sum_{j:\ d_j=2}\mu_j.
\tag{TS-D3}
```

Only short equal-base spacing-two links in eligible long components contribute. These are exact integer incidence counts determined by the record and policy. A rapid link in a different component, or outside a particular cover, receives no charge for that cover.

## 3. TS2 — a two-sided weighted component-capacity inequality

Set

```math
r=19/11,\qquad A(q)=5(q+1)^2.
```

**Theorem; author proof, independent review pending.** For every R1 witness at the declared record/root, if K=K(q,h)>0 and

```math
3^q\ge2^{h+3}M,
\tag{TS2-scale}
```

then

```math
\boxed{K\,32^{-J_2(q,h)/K}\le A(q)r^{q+8}.}
\tag{TS2}
```

Equivalently, a purely integer necessary inequality is

```math
K^K11^{(q+8)K}\le A(q)^K19^{(q+8)K}32^{J_2(q,h)}.
\tag{TS2-exact}
```

A strict violation together with TS2-scale rejects that root and every full tuple/source realizing this record. Replacing M by m_mech makes the scale condition uniform over all original candidate roots.

### Proof, step 1: separation is at the original center

For any q-window write its actual positive gap exponents as e_1,...,e_q and retain the split p=p_t. Equal past and future exponent words at two centers force their actual central-state difference to be divisible by

```math
3^p2^{E_+},\qquad E_+=e_{p+1}+\cdots+e_q,
```

by TS1: the past affine equation supplies the ternary divisor and the future equation supplies the dyadic divisor. Their endpoints are actual integers of the fixed components, not freely supplied local ports.

The future starts at the original valley base and ends at that base or one level higher. Therefore, with r_f=q-p,

```math
E_+\ge\lfloor\lambda r_f\rfloor-1,
\qquad
3^p2^{E_+}>3^q/4\ge2^{h+1}M.
```

For r_f=0 use E_plus=0; the same strict lower bound remains valid. RR-R49.1 puts both actual central states in (0,2^(h+1)M). They are distinct because the centers belong to the original tuple. They cannot share the two-sided exponent pair at the same split. This argument does NOT require distinct hidden entrance or exit states.

### Proof, step 2: the weighted covering code includes every boundary choice

A complete short hill of duration e has e-1 fall decorations. Give its decoration weight

```math
w(e)=32^{-\mathbf1_{\{e=2\}}}r^{-e}.
```

BEAR2's exact pressure calculation is

```math
32^{-1}r^{-2}+2r^{-3}+3r^{-4}+4r^{-5}
=78901075/79235168<1.
```

For each fixed initial offset a in {0,...,4}, stop a decorated covering at the first total duration at least q+a. This is a finite first-passage tree whose total leaf weight is at most one: child weights sum to at most the parent's weight. Its possible durations are at most q+a+4<=q+8. Invalid initial offsets or mechanically illegal decorations may be left in this OUTER code; that only increases its mass.

A selected code contains (i) a, (ii) the split p in {0,...,q}, (iii) the actual length-q mechanical increment context, and (iv) its decorated covering. There are at most q+1 mechanical q-contexts. The code determines the normalized height word on the q-window, hence its gap exponent word and its past/future split. Absolute slab base is unnecessary because height differences determine the exponents.

Assign a code the positive weight

```math
w_t=A(q)^{-1}32^{-k_t}r^{-d_t^{\rm cov}}.
```

Summing over all five offsets, q+1 splits, at most q+1 contexts and their first-passage leaves gives total code mass at most one. Distinct selected centers have distinct codes by step 1. Choose one positive-weight atom of the supplied common witness merely to read the fixed decorations of ALL selected components. The actual mean and original tuple are not replaced.

### Proof, step 3: one common mass budget, exact overlapping incidence

The arithmetic-geometric mean inequality for those K distinct positive code weights gives

```math
\log K\le-\frac1K\sum_t\log w_t
\le\log A(q)+(q+8)\log r+\frac{J_2(q,h)}K\log32.
```

Exponentiating proves TS2. Raising to K and clearing denominators gives TS2-exact. The sum J_2 is the exact incidence of the chosen covers; no sources or code budgets are chosen independently across components. QED.

### Padding is explicit, not an unobserved occurrence assumption

Some rapid links in a code cover can meet only the initial or final padding of the actual q-window. At most two covering links per center are not wholly contained in that q-window. Thus, if J_2^in counts only wholly contained spacing-two links with their actual incidence,

```math
J_2\le J_2^{\rm in}+2K.
```

One can use this in TS2 at the cost of the factor 32^2. The asymptotic consequence below is unchanged. Neither past exceptions outside the chosen component nor arbitrary remote rapid links can supply that padding allowance.

## 4. TS3 — rapid returns must occur inside the useful long components

Let R_2^long(q,h) count spacing-two links in the selected components, whether or not every one is used by a chosen cover.

**Incidence claim; author proof, review pending.**

```math
0\le\mu_j\le q+5,\qquad
J_2(q,h)\le(q+5)R_2^{\rm long}(q,h).
\tag{TS3-load}
```

**Proof.** In a proper component, if a cover contains a link starting at t_j, its center lies within q+4 temporal positions on either side of t_j. All candidate centers in that component are consecutive rise valleys separated by at least two edges. An interval of span 2(q+4) therefore contains at most q+5 of them. Other components cannot use this link. In the full-cycle case, the policy is forward-only, and the same bound follows immediately; if the containing cyclic interval wraps far enough to cover the entire period, R<=floor(u/2)<=q+5 instead. The no-repeated-link hypothesis q+8<u was retained. QED.

This bound is used only after the exact J_2 law. Exact loads can be substantially smaller.

**Asymptotic theorem; author proof, review pending.** Consider any sequence of R1 admissions on core rows with u tending to infinity. Suppose M<=C u^2 for fixed C>0 and the chosen low-base cutoff satisfies h=o(log u). Set

```math
q_u=\min\{q\ge1:3^q\ge2^{h+3}Cu^2\}
    =\frac{2\log u}{\log3}+o(\log u),
\qquad
\delta_*:=\frac{\log3/2-\log(19/11)}{\log32}
          =\frac1{10}\log_2(363/361)>0.
```

Eventually q_u+8<u. If K(q_u,h)>=eta*u for fixed eta>0, then

```math
\boxed{\liminf_{u\to\infty}
\frac{R_2^{\rm long}(q_u,h)}u\ge\eta\delta_*.}
\tag{TS3}
```

**Proof.** Divide the logarithmic form of TS2 by q_u. Since eta*u<=K<=u, log(K)/q_u tends to log(3)/2, while log(A(q_u))/q_u tends to zero. Thus

```math
\frac{J_2}{q_uK}\ge\delta_*-o(1).
```

Apply TS3-load, divide by u, and use K/u>=eta and q_u/(q_u+5) tending to one. QED.

Equivalently, if R_2^long=o(u), then K=o(u). The total temporal length of these selected short-link components is at most 5K, and is therefore also o(u). This is a LOCALIZATION condition on useful components: linearly many rapid returns hidden in other, shorter components do not satisfy it.

At height one use h=0. For fixed C,eta>0, all sufficiently large records with m_mech<=C u^2, K(q_u,0)>=eta*u and R_2^long(q_u,0)<=eta*delta_*u/2 are rejected at EVERY original candidate root. This is a covering rejection on that explicitly stated record class, not unrestricted height-one or row exclusion. The more general theorem needs no global height-one bound, only the declared low adjacent-slab components and the same-source scale.

## 5. TS4 — the exact component-spectrum alternative at height one

Assume global height one, positive rise, and at least one long rise link. Let L_6 be the number of rise spacings at least six, let J be the number of nonempty maximal short-link components, and retain their link counts m_i and durations D_i. Every base is zero. Then the exact record identity is

```math
\boxed{R-K(q,0)
=L_6-J+\sum_{i:\ D_i<q}(m_i+1).}
\tag{TS4}
```

**Proof.** There are R-L_6 short links. The J nonempty short components contain exactly (R-L_6)+J distinct original valley nodes. All other original valleys lie between adjacent long links, and their number is L_6-J. Remove the nodes of components shorter than q. The remaining count is precisely K. QED.

For all-short cyclic records K=R instead; for no short links J=K=0, and TS4 reduces to R=L_6. These cases are not silently discarded.

Combine TS4 with TS3: on the quadratic height-one sector, sparse rapid returns INSIDE long short-link components force almost all original valleys into the explicit right-hand side of TS4, namely isolated long-link junctions or components shorter than the actual arithmetic horizon. This is more informative than the count of all long corridors or all rapid returns. It is not an inference from positive density to adjacency.

### Coverage control, not a full-R1 counterexample

An abstract component of k links of duration four has duration q=4k. A forward-only q-window based at a valley can start only at its first valley, whereas the present policy uses all k+1 valleys, using a wholly backward window at the last one. Thus the tested population really changes, by an unbounded factor in this simple geometry.

This control does not assert mechanical legality, an integer tuple or R1 admission. It also does not prove that every record rejected by TS2 survives every possible forward-only test: exact-incidence forward methods can recover some related consequences. The claimed delta is the valid two-sided population and its one common weighted budget, not an unproved universal dominance over all window methods.

## 6. Return-graph interface and open debt

**To LYNX2 / C-front:** from a root-pinned candidate height-one return path, retain its complete cyclic rise-time list. Compute its short-link components, K and J_2 under the fixed policy. If TS2-scale and a strict TS2-exact violation hold, that path has NO full R1 lift, regardless of the histogram or source correlations it omitted. This follows because any actual R1 lift would supply the original distinct central states and the same fixed components required above. An outer path that omits original-state distinctness cannot be asserted to satisfy TS2 merely because it is locally reachable; TS2 is a sound necessary filter for its prospective R1 lifts.

The already empty (65,41) graph is not rerun to illustrate this filter. A meaningful next test is a nonempty periodic return family with its component pattern retained, or a general arrangement theorem forcing the TS2 rejecting side. The present result does not supply such a periodic witness.

**To BEAR2 / A-front:** BF7's large conservative-rank branch is not automatically an escape from this test. Even with many long corridors, a linear population of valleys in horizon-sized short-link components forces a linear rapid-return population in those SAME components. Conversely a sparse useful rapid population forces the explicit TS4 arrangement, not merely a new name for large rank. No lower bound on actual mixing of genuine zeros is inferred.

**To OTTR3 / RAVN2:** independently audit the new code's split and two boundary offsets, the incoming ternary/outgoing dyadic comparison, and the exact component-node census. The full profile values may depend on the witness; the selected geometry and numerical code budget do not. TS3 depends on TS2; TS4 is an independent combinatorial identity.

**Prior disposition.** RR-R48/R49 fixedness and envelopes are imported. BEAR2 BF7a's 19/11, 1/32 pressure and the weighted-code/mean-log argument are reused, not rediscovered. The unrestricted composition and height-one language barriers are not contradicted, because the actual short-link language and rapid-link incidence are retained. TS1 uses elementary two-ended affine congruences; broader historical/internal novelty is not certified. These are proposed window-coverage and localization consequences, not new canonical result IDs.

**Not established:** unavoidable linear K on every BF7 survivor, incompatibility of the two BF7 branches on every periodic return, higher-height global coverage, a full R1 fractional escape, or full row exclusion. Fixed finite open-word lifts remain possible when their state scale exceeds the declared modulus; TS2 instead couples a growing horizon to many distinct original states of one witness.

[r1]: ../../../../../descent-completion/relative-response/results/RR-screened-carrier-model.md
[rigidity]: ../../../../../descent-completion/relative-response/results/RR-rigidity-results.md
[islands]: ../../../../../descent-completion/relative-response/results/RR-integer-island-results.md
