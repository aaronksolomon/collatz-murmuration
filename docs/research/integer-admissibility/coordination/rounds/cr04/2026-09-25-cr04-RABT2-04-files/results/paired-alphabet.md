# Finite paired-source alphabets and one-root cyclic admission

Owner: [cr04/RABT2/04](../../2026-09-25-cr04-RABT2-04-work.md).  
Created: 2026-09-25 08:17 -07:00 (America/Los_Angeles).  
Status: author analytic proofs; new claims pending independent review. No canonical promotion.  
Comparator: unchanged CR03-R1 with ORIGINAL predecessor/successor scope. These are structural source families, not a new R1 definition. Source pins and prior comparisons are in the primary contribution.

## Consequence and boundary

For a fully specified two-core, count-two source family, integer odd-unit outside states reduce its continuous legal triangle to at most **13 explicit candidate mixtures**, independent of row length, determinant D and root size. In ordinary near-critical five-step corridors the maximum falls to **11**. Each completed candidate source has ONE cyclic Green root, so root-driven admission on this family requires no unbounded root/tuple enumeration.

This differs from BL-C's exact decision at a supplied tuple. Matching-coefficient cases really retain fractional candidates: the denominator-ten family below shows why integer core entrances cannot be assumed even with actual within-window original-neighbor provenance. A finite candidate alphabet is not a proof of R1 feasibility. All inherited same-source predicates and profile-wise screens remain necessary. General SG4 has a response kernel and does not automatically split into count-two pairs.

## 1. Paired support and actual boundary hypotheses

Use the core row and common recurrence

```math
c_t v_{t+1}-3v_t=y_t,\qquad c_t=2^{1+a_t}\in\{2,4\}.
```

Fix two disjoint consecutive two-cell cores A,B using the SAME adjacent height pair {h-1,h}, h>=1. Their immediate fixed outside heights are h on the left and h-1 on the right. The allowed core patterns are

```math
V_0=(00;11),\quad V_1=(10;10),\quad V_2=(11;00),
\tag{G-SUPPORT}
```

where 1 denotes the high height. Each deterministic supporting allocation therefore has exactly two high cells across the four positions, BEFORE mixing. In a COMPLETED family all other coordinates are fixed. Screens may remove vertices; every necessary conclusion below remains valid on such a subset.

Parameterize the common weights and normalized source means by

```math
(\mu_0,\mu_1,\mu_2)=(1-p,p-q,q),\qquad0\le q\le p\le1,
```
```math
\sigma^A=(2-p,2-q),\quad\sigma^B=(1+q,1+p),\qquad\sigma=2^h y.
\tag{G-PARAM}
```

Let X_i,Y_i be actual positive odd integer states at the fixed high/low outside positions, for i=A,B. Require 3 not to divide either right state Y_i. In applications their provenance must be the original anchors or their original PRE/SUC neighbors; it is not inferred from arbitrary interior dyadic means in a wider height range. No concealed state is assumed integral.

Write d_i,c_i,e_i for the Green coefficients on the entering edge, first core edge and second core edge, respectively; all are in {2,4}. The normalized core entrance and exit states are

```math
w_i=(3X_i+1)/d_i\in\tfrac12\mathbb Z,
\qquad W_{i,\mathrm{exit}}=2Y_i.
```

When d_i=2 the entrance w_i is integral. In general it is only half-integral; the old integer-port X3 cannot be imported without discharging that distinction.

## 2. G1 — complete necessary finite candidate alphabets

**Claim; author proof.** Every source mean satisfying the preceding hypotheses belongs to the corresponding list below. The lists are necessary alphabets, not a claim that every entry attains given ports or every R1 gate.

| First core coefficients | Candidate weights | Number |
|---|---|---:|
| c_A=c_B=2 | (1-j/10,0,j/10), j in {0,1,3,4,6,7,9,10}; (4,5,1)/10; (1,5,4)/10; (0,1,0) | 11 |
| c_A=c_B=4 | (1-j/14,0,j/14), j in {0,2,3,5,6,8,9,11,12,14}; (5,7,2)/14; (2,7,5)/14; (0,1,0) | 13 |
| c_A different from c_B | Only the three vertices | 3 |

If both entrances are known integral, matching-2 reduces to

```math
(1-j/5,0,j/5),\quad j\in\{0,2,3,5\},\qquad(0,1,0),
\tag{G1-5}
```

and matching-4 reduces to

```math
(1-j/7,0,j/7),\quad j\in\{0,1,3,4,6,7\},\qquad(0,1,0).
\tag{G1-7}
```

### Proof: half-lattice and the right-unit filter

Eliminate the internal state of each core. The exact common-source system is

```math
\begin{pmatrix}3&c_A\\c_B&3\end{pmatrix}\binom pq=\binom{K_A}{K_B},
```
```math
K_A=9w_A+6+2c_A-2c_Ae_AY_A,
\qquad K_B=2c_Be_BY_B-9w_B-3-c_B.
\tag{G1-MATRIX}
```

Both K values are half-integral. With Delta=9-c_Ac_B in {5,1,-7}, inversion yields

```math
2|\Delta|p,\quad2|\Delta|q\in\mathbb Z.
\tag{G1-GRID}
```

For integral entrances remove the factor two. The grid alone gives coarse triangle bounds 66,6,120. The unit restrictions yield the much smaller exact lists.

The original core innovations are

```math
J_A=3\sigma_{A,1}+c_A\sigma_{A,2}=6+2c_A-3p-c_Aq,
```
```math
J_B=3\sigma_{B,1}+c_B\sigma_{B,2}=3+c_B+c_Bp+3q.
```

For either core,

```math
d_iJ_i=2d_ic_ie_iY_i-27X_i-9.
\tag{G1-UNIT}
```

Thus J_i is nonzero modulo three in Z[1/2], or equivalently the integer 2J_i is not divisible by three. This uses the actual right-unit state; mere oddness would not suffice.

For matching-2 put p=j/10,q=k/10. The two half-lattice equations require j-k=0,5 or10. On the diagonal j=k, the unit filter removes exactly j=2 modulo3. On j-k=5 it leaves k=1,4. The final point is j=10,k=0, the middle vertex. These are exactly the eleven displayed entries.

For matching-4 put p=j/14,q=k/14. The equations require j-k=0,7 or14. On the diagonal remove j=1 modulo3; on j-k=7 retain k=2,5. The final point is the middle vertex, giving thirteen.

In the mixed case the half-grid has six points. At the three nonvertex midpoints (p,q)=(1/2,0),(1/2,1/2),(1,1/2), either 2J_A or 2J_B is divisible by three, for either coefficient order. Only the vertices survive. This is a shorter proof of RABT2-C3, not a second mixed-determinant discovery.

With integral entrances, repeat on denominators five/seven: the matrix forces p=q except for the middle vertex, and the same unit filter gives G1-5/G1-7. QED.

## 3. G2 — mechanical context removes the matching-4 half-grid on ordinary near-critical corridors

**Claim; author proof.** Suppose log_2(3)<n/u<8/5. Consider an ORDINARY consecutive-original-anchor corridor p to q=p+5: its left anchor is a rise end at height h, its right anchor q is a rise START at height h-1. Its first and last hidden heights are fixed at h,h-1, leaving the middle two cells as the core. If the first core coefficient is 4, the entrance coefficient must be 2, so the entrance state is integral.

**Proof.** Put alpha=n/u-1. Every length-r mechanical increment block has floor(r alpha) or ceil(r alpha) ones. Since 1/2<alpha<3/5, words 00 and 111 are impossible, as is 11011 (four ones in five positions).

If the entering and first core coefficients were both4, mechanical increments at p+1,p+2 would both be1. Absence of111 forces the increment at p+3 to be0; absence of00 forces the one at p+4 to be1. Since q=p+5 is an original rise start, its increment is1. This is the forbidden block11011. Hence the entrance coefficient is2. QED.

Matching-4 pairs of these ordinary corridors therefore use G1-7's seven points. Matching-2 uses at most eleven; mixed pairs are deterministic. The maximum is **eleven**, independent of absolute height, root size and row length.

The rise-START hypothesis at q is literal. A terminal anchor that is not a rise start does not justify this shortening. G1's general thirteen-point bound retains its own boundary hypotheses.

## 4. G3 — completed-family cyclic reduction, many pairs and denominator control

### Explicit family receipt: PAIR-COMP/R0

1. Domain: a core row and three fully specified legal same-record profiles L^0,L^1,L^2, identical outside one pair and realizing G-SUPPORT. For several pairs, EACH pair has its exact count-two identity on EVERY allowed supporting profile.
2. Observation: unchanged original all-rise/mechanical policy. G1's four outside integer states must be originals or original PRE/SUC neighbors. No concealed states are measured.
3. Roots/boundaries: original J_theta, anchors and all pins. Coordinates outside the pairs are fixed in this family, not silently fixed for the entire ambient record.
4. Common witness: ONE screened distribution on this family gives y and the same cyclic v=Green(y). A genuine zero in the family gives its point mass by R1-C6; arbitrary zeros are not asserted to enter it.
5. Gates: every original tuple/mean-source predicate remains imposed. Every positive-weight profile must pass the SAME tuple-conditioned support and profile screens. Unobserved integer trajectories remain omitted.
6. Resources: exact count profile-by-profile; no duplicate charge or independent marginal replacement. The objective is all-root admission on this completed family.
7. Coverage: this restricts source support, not the global R1 definition. Family rejection is not whole-record rejection without a covering proof. Height-one coordinate extremes in G5 do force this family in every representation.
8. Baseline: R1/LF/BL; TIGR1 X3; RABT2-C3; FOX2's declared open diagnostic. No new generic flow model.

**G3a — one pair.** Every admission represented on PAIR-COMP/R0 has one of G1's at most thirteen source vectors. Compute the three deterministic cyclic Green vectors once, then their weighted sums give all candidate sources, roots and anchor tuples. Discard noninteger/unpinned roots, then test EVERY remaining old predicate on that same source/tuple. Weights are unique in the three-profile family, so check support screens on its positive-weight vertices. This is an exact finite reduction of the root-driven question on the declared family, with no root ceiling or supplied tuple required. Root integrality alone is not admission.

**G3b — many explicitly paired components.** For M disjoint pairs and fixed background, with all pair identities valid profile-by-profile, at most13^M source vectors are possible, or11^M under G2. Different pairs may remain correlated after screening: marginal choices need not admit ONE joint distribution. Retain LF feasibility where needed. Each possible source still has exactly one cyclic root, so the number of admitted roots is at most this number of source vectors. No polynomial-in-M claim follows.

**G3c — uniform denominator types.** If H bounds supporting heights, then

```math
70\,2^H y_t\in\mathbb Z\quad\forall t.
```

If the SAME cyclic root is an integer, then also

```math
70\,2^H\operatorname{Green}(y)_t\in\mathbb Z\quad\forall t.
\tag{G3-DEN}
```

Indeed local weight denominators divide10 or14, whose least common multiple is70. Set Z_t=70*2^H*v_t and F_t=70*2^H*y_t. Then c_t Z_(t+1)-3Z_t=F_t has integer forcing and integer Z_0=Z_u. Forward propagation gives Z_t in Z[1/2]; backward propagation from the SAME closing root gives Z_t in Z[1/3]. Their intersection is Z. This limits denominator types independently of pair count; it does not make those denominators disappear.

**Kernel boundary.** A many-core global count sum does not imply a separate count-two equality for each chosen pair. General SG4's continuous same-response freedom remains. Neither finite-source nor denominator conclusion applies merely because its cells can be drawn in pairs. The exact per-pair identities and fixed background are essential.

## 5. G4 — denominator ten survives actual within-window original-neighbor arithmetic

### Declared open diagnostic TEN-OPEN/R0

Take two copies of mechanical window1010101, coefficients (4,2,4,2,4,2,4), fixed heights at positions0,1,2,5,6,7 equal to (0,1,1,0,0,1). The two concealed cells per copy are positions3,4, with the SAME count-two fiber G-SUPPORT. Original local rises are0 and6, anchors0,1,6,7, within-window original neighbors2 and5. ONE distribution supplies both windows. Outside-window neighbors, a single cyclic root, remaining global/record gates and global injections are OMITTED. This is an open boundary diagnostic, not a full R1 survivor or replacement comparator.

**Claim; author proof.** For independent integers k_A,k_B>=0, prescribe

```math
R_A=3647+6144k_A,\qquad Q_A=5195+8748k_A,
```
```math
R_B=1439+6144k_B,\qquad Q_B=2051+8748k_B.
\tag{G4-ROOTS}
```

The unique compatible common distribution is

```math
(\mu_0,\mu_1,\mu_2)=(7/10,0,3/10).
\tag{G4-MIX}
```

Both A sources sigma are17/10 and both B sources13/10. The displayed actual original anchors and within-window original neighbors are positive odd units. The untested core entrances are half-integral and the next states have denominator ten.

**Proof.** Exact six-edge composition gives

```math
512Q=729R+769+48(3\sigma_1+2\sigma_2).
\tag{G4-TRANSFER}
```

The A/B families give constants1177/1081, hence innovation demands17/2 and13/2. G-PARAM turns these into 3p+2q=3/2 and 2p+3q=3/2. Thus p=q=3/10 and the common weights are unique.

At the base roots, normalized states w=2v are

```math
w^A=(7294,5471,8207,12311/2,92341/10,6926,10390,7793),
```
```math
w^B=(2878,2159,3239,4859/2,36449/10,2734,4102,3077).
```

At the fixed positions0,1,2,5,6,7, actual states are respectively

```math
x^A=(3647,5471,8207,3463,5195,7793),
\qquad x^B=(1439,2159,3239,1367,2051,3077).
```

All are positive odd units. Edges0->1,1->2,5->6,6->7 have actual exponent one. Original SUC at1 gives the state/height at2; original PRE at6 uses [2Q]_9 in {4,7}, giving the unit predecessor at5. No new test is launched from a concealed state.

Write s_j=sum_(i<j)(1+a_i), so s_7=11. Under R->R+6144k, homogeneous normalized-state increments are

```math
\Delta w_j=3^{j+1}2^{12-s_j}k.
\tag{G4-SHIFT}
```

After the fixed-height rescaling, every displayed actual increment is an even multiple of three. The exact valuations and parity/unit properties persist; the concealed half/tenth fractional parts persist because their increments are integers. Also729*6144=512*8748, preserving the demands. This proves the infinite family, not an extrapolation from a finite panel. QED.

### G4b — exact mechanical availability

For alpha=z/u in (1/2,3/5), the cyclic coprime mechanical word has exactly

```math
3u-5z=8u-5n
\tag{G4-COUNT}
```

occurrences of1010101. Intersecting the phase constraints for prefix counts (0,1,1,2,2,3,3,4) gives exactly

```math
1-\alpha\le\{t\alpha\}<4-6\alpha.
```

Coprimality visits every phase j/u once; both endpoints are multiples of1/u. Counting the half-open interval gives the formula. Thus the window is available throughout the strip, with linearly many occurrences along near-critical rows. This does not supply the desired states at all such locations or cyclic admission.

The exact registered checks give3,23,1173 occurrences at (65,41),(485,306),(24727,15601).

## 6. G5 — completed cyclic controls and the simpler inherited rejections

Both following height-one coordinate faces use (n,u)=(65,41), D=420491770248316829, histogram(33,8), terminal gap1. Fix every coordinate outside the four free cells at its height-one extreme. The remaining two-high count and monotone order leave precisely V0,V1,V2, so these are genuine coordinate faces of their ambient legal carriers, not just arbitrary disconnected profiles.

### FOX completion

Complete FOX2's windows at5,17 with common high positions {6,7,12,18,19,24} and extra high sets {20,21},{8,20},{8,9}. The complete rise set is {5,11,17,23}. The three root numerators, V0,V1,V2 order, are

```text
324186353252393840879
325383242895791253743
324067168676057647343
```

over D. The continuous root interval contains exactly771,772,773 as integers. For g=1 the retained root pins require x=3 modulo4 and x=1 modulo3; none passes both. Thus EVERY mixture on this completed triangle is already rejected by unchanged R1, not only FOX2's displayed3/7–4/7 mixture. The finite alphabet is unnecessary for this particular rejection. The36/120 larger-grid checks are regression evidence, not evidence of a new obstruction needed here.

### TEN completion

Complete TEN-OPEN windows at11,23 with common highs {12,13,18,24,25,30} and extras {26,27},{14,26},{14,15}. Rises are {11,17,23,29}; root numerators are

```text
327637536247485105647
325812810595734717935
327517954622785652207
```

over D. The interval contains775,776,777,778,779, with only775 satisfying the root pins. All66 points of the conservative denominator-ten grid have noninteger cyclic roots, confirming rejection of G1's smaller alphabet.

A simpler original-clause rejection is also retained: at x=775 the terminal anchor40 has actual state (4x-1)/3=1033. Position39 is fixed at height0 and has mechanical increment1. Its required actual predecessor would be (4*1033-1)/3=1377, divisible by three; equivalently [4*1033]_9=1 fails original PRE. The face fixes this source at height0, so a different permitted predecessor height elsewhere in the ambient record cannot repair this witness.

Thus neither calibration is a strictness example against the full old tuple tests. The finite-alphabet result is a uniform reduction on arbitrary completed paired families, not a gate needed to reject these two small examples. No profiles or mixtures were replaced after failure. Global screens not needed for rejection were not claimed passed. No whole-record or new small-cycle exclusion is inferred.

## 7. Prior map, evidence and handoffs

| Claim | Strongest prior | Relationship and actual delta |
|---|---|---|
| G1 geometry/matrix | TIGR1 X3; RABT2-C3; FOX2-S1 | Imported mechanism; explicit finite alphabets at actual half-integer entrances BEFORE root selection. |
| G1 mixed collapse | RABT2-C3 | Equivalent shorter proof, not another theorem count. |
| G2 | Mechanical factor balance; G1 | Near-critical ordinary-corridor sharpening with literal rise-endpoint hypothesis. |
| G3 | LF/BL at supplied tuple | Finite all-root/source reduction on declared completed families; not universal R1. |
| G3-DEN | G1 plus same-root forward/backward recurrence | Denominator bound uniform in pair count; no claim of hidden integer trajectories. |
| G4 | FOX2-S1 denominator seven; C3 half-grid issue | Actual half-integer entrances, original within-window neighbors and denominator ten; still OPEN. |
| G4b | Elementary mechanical phase intervals | Exact availability application, not generic mechanical-word novelty. |
| G5 | FOX2-S4 one failed mixture; original pins/PRE | Full-face decisions, but simpler inherited predicates already suffice. |
| Universal exclusion or broad full survivor | R1-C6 | Unresolved: family coverage, unpaired count kernels and cyclic compatibility remain. |

The registered [run record](../run.md) owns [first code](../code/cyclic_grid_audit.py), [first output](../data/cyclic_grid_audit.json), [second code](../code/denominator_ten_audit.py) and [second output](../data/denominator_ten_audit.json). First run:21,820 rational lattice checks and156 cyclic candidate mixtures. Second run:32 local traces,15,948 mechanical starts,66 cyclic mixtures. These are bounded author checks, not independent review. The small candidate lists are proved analytically above.

**FOX2 / RAVN2 — requested:** independently audit G1's half-lattice/unit-filter lists, G2's exact mechanical context and G4's actual within-window original-neighbor provenance. FOX2-S1 remains valid in its open diagnostic. G5 extends its completed negative control to all mixtures while crediting the already sufficient root pins.

**TIGR2 / survivor constructors — offered:** on a fully completed paired family, enumerate source alphabet choices before considering a root census. Each candidate has one cyclic root; retain all original same-source predicates afterward. This is not a transfer to a general SG4 response kernel or unspecified background.

**HAWK2 / COBR2 — offered:** forest exactness removes exchange-free sectors; G1 makes the first explicitly paired surviving sector finite. Wide single cells and unpaired exchanges remain separate. No observation or propagation gate was added to R1.
