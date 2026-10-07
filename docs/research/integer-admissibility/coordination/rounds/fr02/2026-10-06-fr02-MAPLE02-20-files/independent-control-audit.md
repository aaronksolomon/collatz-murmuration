# MAPLE02 / 20 — independent audit of the refined control

- Owning identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Reviewer: internal integer-geometry helper, noncoauthor reviewer of the parent's and event-structure helper's fifteen-stratum control. No separate researcher identity or claim.
- Object reviewed: refined-control-derivation.md, final local Git-blob hash ce9d22edde2f25212cd43b350ba9a630597785d4; the original point-root version reviewed above it had blob fb1f2facc9ac27735f39c6846fb17f462b9d7b2e.
- Source cutoff: 192c374f9e3fa912256a652345653c50c0f6c2fe.
- Disposition: **accepted at the declared coarse-projection, ordinary-cell, partial-integer-prefix and phase-weight scope below, including the uniform scalar-root extension in Section 9**.
- Resources: source inspection and analytic verification of finite identities and specified constructions. No word or phase enumeration, research run or remote mutation.
- This receipt does not independently accept any additional result added to the parent MAPLE20 work after the reviewed derivation.

## 1. Exact reviewed object and sources

The reviewed artifact is
docs/research/integer-admissibility/coordination/rounds/fr02/2026-10-06-fr02-MAPLE02-20-files/refined-control-derivation.md.
Its final introduction explicitly uses “coarser projection modulus” and distinguishes the recorded pre-saturation prefix from the unproved terminal and full-word conditions.

| Source | Exact blob | Relevant input |
| --- | --- | --- |
| MAPLE02/20 derivation | ce9d22edde2f25212cd43b350ba9a630597785d4 | Final local draft, including the independently checked uniform-root extension |
| MAPLE02/19 work | 1c82ef278b6f76c06c19e844c282714132b8e99a | Root-sensitive capacity and correct mechanical-cell orientation |
| MAPLE02/18 work | 5c1ad9292c3ba772c8faf2c0c68477356fae8598 | Prior phase-weight control and its omitted incidence |
| MAPLE02/11 work | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | Common-root cell geometry |
| FIR02/20 work | e91723db503ead2f6ebd66521f751bcc2e7b08f2 | First-difference valuation and saturation quotient |
| MAPLE02/12 work | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | Exact OE formula and single slack resource |
| MAPLE02/15 work | e428f4955327ef3273a21e20c98b273daee03f0f | Selected mass share and positional-excess condition |
| ASPEN02/12 work | f061f2dad585bed9a1c15f21e59cbe29f6845738 | Incoming54 plus outgoing bit is the required mechanical55 factor |
| WILLOW02/11 work | a2f0f814b1b42f5b826998a98c1ac8965e1d6b35 | \(53z=31u+d\), \(d=414308493\), \(331d<u\) |
| CEDAR12/01 review | 1cf8328e6c25df9115cec3f6add28e2d9aa793ad | Nonempty exact scalar root slice and root-product bound |
| ELM02/14 work | 32f10dcd19d3cd452528639f4d9a232a01839969 | Displayed scalar slack floors |

The base audit first fixes \(x=2^{71}+3\) and the exact row value of \(\Lambda\), retaining \(W=3(\Lambda-1)x/\Lambda\). Section 9 checks the final version uniformly on the stated scalar-root strip. The source integer, chronological phase and full representative word are labelled by the same code, but their finer compatibility is deliberately not asserted.

## 2. Failures caught before acceptance

The first proposed \(r=34,\ell=33,Q=13\) variant was rejected. Its scale is \(3^{67}/2^{113}\), and
\[
\log_2 3<n/u<65/41,\qquad 67(65/41)<107
\]
give \(3^{67}/2^{113}<1/64\). Passing the coarse cone did not repair that exact scale failure. No slot of that type occurs in the accepted construction.

A subsequent phase-weight draft used the shifted cut set \(\{[kz]_u:0\le k\le55\}\). The correct incoming54-plus-outgoing partition is
\[
\{[kz]_u:-1\le k\le54\}.
\]
Its extra rational-grid residues are \(22,0,31\), not \(0,31,9\). The final derivation corrects the set and supplies a valid lower bound using \(\log2<25/36\).

The old all-code assignment at precision \(h+66\) was also not sufficient for the narrowest individual cells. The accepted construction changes to projection precision \(h+62\) and builds actual coarse integer representatives. This is not described as a one-state capture threshold: its modulus is below the cell width, and unit occupancy is a choice of the control.

## 3. Exact scales and formal local heights

The five pairs are
\[
(r,Q)=(32,11),(33,11),(34,12),(35,12),(36,13),
\]
each with \(\ell=33\) and each used at heights 6, 7 and 8.

The base inequality is valid:
\[
3^{12}>\frac{81}{80}2^{19},\qquad
3^{65}>2^{95}\,243\left(1+\frac1{80}\right)^5
>2^{95}\,243\frac{17}{16}>2^{103}.
\]
It proves \(c_{32}=3^{65}/2^{109}>1/64\). The other scales multiply this base by \(3/2,9/8,27/16,81/64\), all greater than one. The separate cone inequalities also hold.

For lengths 65 through 69, the carries are respectively
\[
38/39,\quad38/39,\quad39/40,\quad39/40,\quad40/41.
\]
For length 65, the valid lower bound is \(\beta>31/53\), giving \(65\beta>38\); the weaker \(7/12\) bound alone would not suffice. The other carry bounds follow as stated. Subtracting the gap totals gives endpoint height \(h-6\) or \(h-5\). The zero run is nondecreasing in height and the positive run nonincreasing, so every individual formal height path is legal.

This verification concerns the formal words at their assigned phases. It does not transfer those complete words to the separately chosen coarse source integers.

## 4. Saturation quotient, counts and disjoint renewal classes

At height \(h\), use \(H=h+62\), \(L=H-r\), and the closed count
\[
N(L,Q)=
\sum_{j=\lceil(L-Q)/2\rceil}^{\lceil L/2\rceil}
\binom{\min(Q,L-2j+1)+j-1}{j-1}.
\]
For each counted prefix of sum \(s\), setting the terminal excess to \(Q-s\) and every later excess to zero realizes that formal first stop and total \(Q\). All stops are by positive position 19.

I independently checked all fifteen finite binomial evaluations. After subtracting the early-only counts \(\binom{Q+2}{2}\), the retained table is:

| \(r,Q\) | Height 6 | Height 7 | Height 8 |
| --- | ---: | ---: | ---: |
| 32, 11 | 1,982,191 | 2,875,117 | 3,505,308 |
| 33, 11 | 1,598,280 | 1,982,191 | 2,875,117 |
| 34, 12 | 1,735,898 | 2,244,913 | 3,334,256 |
| 35, 12 | 1,155,570 | 1,735,898 | 2,244,913 |
| 36, 13 | 1,077,643 | 1,652,976 | 2,233,304 |
| Total | 7,549,582 | 10,491,095 | 14,192,898 |

The deletions are exactly 78, 78, 91, 91 and 105 per height. Every remaining representative has excess after position 3.

Within a type, the first-difference valuation distinguishes the projected residue classes. Across the five \(r\) values,
\[
\nu_2(X+1)=r+1
\]
distinguishes them at the same height. The index is \(r+1\), not \(r\): after \(r\) exponent-one steps, \(U\equiv1\pmod4\), so \(\nu_2(U+1)=1\).

Thus the totals
\[
K=32233575<33000000,\qquad
S=\frac{65373416}{256}>255300,\qquad
56S<14400000
\]
are accepted.

## 5. Coarse integer placement and the exact prefix boundary

The correct mechanical cells have width at least \(d\). Since \(u<332d\),
\[
2^{d/u}-1>\frac{\log2}{332}>
\frac{56}{26892}>\frac1{512}.
\]
For the ideal interval
\[
J_{C,h}=(x2^{h+a_C/u},x2^{h+b_C/u}),
\]
this gives \(|J_{C,h}|>2^{h+62}\). It is contained in the necessary ordinary envelope
\[
I_{C,h}=(\Lambda^{-1}x2^{h+a_C/u},
          \Lambda x2^{h+b_C/u}).
\]

Every projected residue modulo \(2^H\) has a positive odd representative in \(J_{C,h}\). One explicit existence formula is
\[
X=\rho+2^H
\left(\left\lfloor\frac{\inf J_{C,h}-\rho}{2^H}\right\rfloor+1\right).
\]
The strict width ensures \(X<\sup J_{C,h}\). Distinct projected residues yield distinct integers; the ideal intervals for different heights or cells are disjoint.

These integers really realize the recorded pre-saturation edges: every such edge has cumulative exponent at most \(H-1\), so the required parity condition is determined by the retained \(H\) source bits. This establishes a genuine finite integer prefix, not a complete selected word.

The terminal condition is different. If the raw threshold \(L-2j-s=-1\), the preterminal cumulative exponent is \(H-1\), and positivity of the next gap needs an additional bit. There are many possible such prefixes; deleting at most one code per stratum would be invalid. The final derivation correctly leaves terminal positivity, full completion and nondivisibility of the coarse source by 3 unproved.

All ordinary translated residue-count inequalities hold for these chosen integers because they are actual distinct points of the relevant envelopes. This does not assign their finer full-word residues, and does not place them in their assigned individual phase corridors. Membership in \(J\) is a construction choice inside the necessary \(I\), not a new universal target restriction.

## 6. Chronological phase assignment and exact mass

The buffers \(t\ge129\), \(t+70<u\) exclude at most 199 indices. They cover the longest 69-edge word and its outgoing edge.

The fifteen residue pools modulo 15 are disjoint and each has more than
\[
\lfloor d/15\rfloor-199>27000000
\]
eligible indices per cell. This exceeds every per-type count. The rank rule
\[
1+\left\lfloor\frac{j(m-1)}{N-1}\right\rfloor,\qquad0\le j<N,
\]
is strictly increasing, includes both extremes and spreads each type across its cell. It gives distinct indices without evaluating a list.

For any such assignment,
\[
\Lambda^{-1}2^{-h-b_C/u}
<w_t=2^{-h-q_t/u}\Lambda^{t/u-1}<2^{-h}.
\]
The corrected cut-set calculation is valid. The rational grid plus the three extras gives
\[
S_{\rm left}>
2^{-1/300}\left[
\sum_{j=0}^{52}2^{-j/53}+2^{-22/53}+1+2^{-31/53}
\right]
>2^{-1/300}\frac{1019}{25}.
\]
The negative-index perturbation only improves this lower bound. Strict convexity gives the grid's extra \(1/4\), and
\[
\log2<56/81+1/540=1123/1620<25/36
\]
justifies the numerical bound.

Replacing the left endpoint 0 by the right endpoint 1 gives
\[
S_{\rm right}=S_{\rm left}-1/2>
\frac{3012367}{75000}>40.16.
\]
Since \(\Lambda<1.001\), \(S_{\rm right}/\Lambda>40\). Hence
\[
M_{\rm phase}>40S>10212000,\qquad
M_{\rm phase}<56S<14400000.
\]
At the reference scalar root \(X_{\rm lo}\), \(W<6450000000\), while
\[
\frac{7781}{5440000}<\frac1{699},\qquad
\frac{6450000000}{699}<9240000.
\]
The selected mass therefore exceeds the actual required share with a strict margin. This final control need not and does not claim the older convenient \(W/600\) threshold.

## 7. Gross length and single-resource charge

The gross length inequality is correct:
\[
\sum(r+\ell)\le69\cdot56K
<69\cdot56\cdot33000000
=127512000000<u.
\]
It is only a sum of lengths, not a disjoint placement proof.

The stated conservative full-word OE bound \(\eta<9\) is valid, giving
\[
\sum\eta_t w_t<129600000.
\]
The bound applies to the chosen full formal representative. It is not asserted to be the defect of the chosen coarse integer's actual complete future.

With \(\Delta_{\rm formal}=W/10\), the cited \(W>6365666462\) leaves ample room. Defining
\[
V_{\rm formal}=\Delta_{\rm formal}
+\frac W6(1+1/x)-1
\]
retains exactly the displayed scalar renewal identity, \(0<V_{\rm formal}<W/2\), and the cited slack floors. There is one resource; no second budget is introduced.

## 8. Final audit disposition

**Accepted:** a nonempty formal control retaining exact root normalization; distinct projected parity classes; distinct positive odd coarse integers in ordinary common-root cell envelopes with genuine recorded pre-saturation prefixes; translated interval counts for those integers; distinct, spread chronological phase indices with exact selected weights; the required mass; individual full formal-word height legality and scale; the gross length budget; and full formal-word OE prices within the stated scalar resource.

**Not established:** terminal positivity or full-word realization of the chosen coarse integers; their nondivisibility by 3; membership in their assigned fine phase corridors; incoming integer genealogy and head attachment; all phase-subset corridor capacities; common height-field or path consistency; actual disjoint renewal intervals; the compulsory inversion matching; the full-period weight sum; or complete cyclic successor closure.

The model must continue to allow ordinary interval capacities for genuine events at precision \(H=h+62\); unit occupancy is this control's choice, not a false one-state theorem. The source integer, phase and full word are now individually specified but their missing joint incidence remains decisive. Nothing in this receipt converts those separate specifications into a genuine selected event or cycle.

Only this authorized audit artifact was written by the reviewer. No author artifact, published evidence, runtime file or remote repository state was changed.

## 9. Accepted uniform scalar-root extension and endpoint guard

The final derivation extends the same construction to
\[
R_0=\left[2^{71}+3,\frac{13}{12}2^{71}\right),
\]
with the exact fixed-row \(\Lambda\) and one common \(x\) per instance. Code counts, formal words, phase indices, canonical selected weights and OE coefficients are unchanged. The chosen coarse integers vary with \(x\). Their ideal-interval existence only used \(x\ge X_{\rm lo}\), so it remains valid uniformly.

The mass check becomes
\[
W(x)=\frac{3\delta x}{\Lambda}
<13\cdot2^{29}<7000000000,
\]
\[
\frac{7781W(x)}{5440000}
<\frac{W(x)}{699}
<10020000<10212000<M_{\rm phase}.
\]
The scalar lower bound persists because \(W(x)\ge W(X_{\rm lo})>6365666462\). Consequently the previously checked selected OE charge fits \(\Delta_{\rm formal}=W(x)/10\) throughout the strip. No other count or price calculation needs to change.

The ordinary-envelope width satisfies, uniformly,
\[
\operatorname{diam}I_{C,h}
<\frac{\Lambda x}{35}2^h
<\frac{104\Lambda}{105}2^{h+66}
<2^{h+66},
\]
since \(\Lambda<1.001<105/104\). Each code modulo \(2^{h+62}\) therefore has at most sixteen integer lifts in its ordinary envelope. This is an upper candidate count, not survival of a fine-incidence edge.

The updated derivation's algebraic phase test also checks. If
\[
\lambda=\log_2\Lambda,\qquad
\mathcal L_X=u\log_2\frac{X}{2^h x},
\]
then fine-corridor membership is exactly
\[
0<\mathcal L_X-q+t\lambda<u\lambda<1/4.
\]
It forces \(|\mathcal L_X-q|<1/4\), hence at most one candidate integer \(q\), followed by the unique chronological phase \(t=[z^{-1}q]_u\). The exact inequality and all retained cell, phase, word and genealogy restrictions still need checking. No candidate edge, matching or full word is thereby established.

Finally, the endpoint head obstruction is factual:
\[
X_{\rm lo}=2^{71}+3,\quad
X_1=\frac{3X_{\rm lo}+1}{2}=3\cdot2^{70}+5,
\]
\[
3X_1+1=16(9\cdot2^{66}+1).
\]
Thus its first two exact odd-map exponents are \(e_0=1,e_1=4\). Since \(\lfloor2n/u\rfloor=3\), canonical height \(L_2=3-5=-2\), so \(X_{\rm lo}\) itself is not a legal canonical root. The uniform control is a scalar family, not a claim of head realization at that excluded endpoint or elsewhere in the strip. Its algebraic feasibility away from the endpoint is independent of that endpoint's failure; surviving-head existence and attachment remain unproved.

**Extension disposition:** accepted with the same explicit omissions as the base control. The integer-code-phase-word compatibility problem, including full head and cycle attachment, remains open.
