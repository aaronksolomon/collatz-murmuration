# Inverse-height forcing and strict separation of CR02-R0

Date: 2026-09-23. Status: candidate analytic statements with complete author proofs; independent review and canonical promotion pending. This staging file follows the [results-file standard](../../../../../../results-file-standard.md). Labels are lane-local, not allocated canonical theorem IDs. [Owning work](../../2026-09-23-cr02-TIGR1-01-work.md).

**Exact shared model:** `CR02-R0`, [RABT1/01 Entry 2](../../2026-09-23-cr02-RABT1-01-work.md), frozen blob `9debbb21d27ee605d63b73c2919be362ffe56fc5`. No stronger or later revision is implicitly claimed. Source baseline `474bc37aaf7a0001419ea911da2fba7ebaff0531`. The second strictness construction specializes [CFOX1/01 Entry 2](../../2026-09-23-cr02-CFOX1-01-work.md), blob `11cebe452421252ba1e82ea5e1858f9101d1121f`; its source-pair construction and repayment saturation are credited there.

## Common Result Context and prior map

Use the positive coprime domain

```math
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad D=2^n-3^u>1,
\quad m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1.
```

Let L be a canonical legal bridge: L_0=L_u=0, L_t>=0 and L_{t+1}<=L_t+a_t. Its odd-step gaps are g_t=a_t+L_t-L_{t+1}; odd states satisfy

```math
2^{1+g_t}X_{t+1}^{\mathrm{odd}}-3X_t^{\mathrm{odd}}=1.
```

On a full zero all physical states are distinct positive integers; the odd states are prime to three. The latter also follows from the complete cycle-product identity modulo three. The canonical root is not assumed to be the orbit minimum.

Write, locally, delta=D/3^u and omega_t=2^{m_t}3^{u-1-t}. The positive Green map satisfies

```math
2^{1+a_t}v_{t+1}-3v_t=y_t,\qquad
v_0=D^{-1}\sum_t\omega_ty_t.
```

R0 records a histogram c, rise R, anchors A with dyadic heights h_t, and actual length-ell factors at O. It uses a common capped signed source hull with expected legality, exact legal height-one hull when H<=1, integer odd/unit/distinct anchored states, actual observed segments with distinct endpoints, and OddNext injectivity on A. Its mandatory anchors are 0,1,u-1. All parameter slices below retain R0's complete imposed/implied comparator and its explicit omissions. Full-profile flooring and unrecorded whole-word statistics are not added.

| Claim | Strongest prior | Relationship / delta |
|---|---|---|
| One integer predecessor and its unit condition | PS.1–PS.3; RE-R5; DX-TC | Specialization of inherited affine arithmetic, not new inverse-Collatz theory |
| Terminal residue-to-height lower table | Same arithmetic plus mechanical terminal increments | Corollary; a zero-necessary placement consequence, not root-class coverage |
| R0 source-aware inverse cut | R0.3–R0.4; GC-R3–R9; DX-R19–R23 | Strengthening relative to this frozen partial model, proved by the S1 witnesses below |
| First height-two baseline witness | R0; GC signed hull; RR-R29; DX-R18 | New common-model witness/cut comparison; no all-repository-survivor claim |
| Height-one paired S1 witness | CFOX1/01 Entry 2; GC-R7; R0 | Root-class refinement of CFOX1's stronger adversary, newly rejected by the two-edge cut |
| Exact repayment saturation | CFOX1/01 Entry 2.5; GC-R8 | Reused/specialized, not claimed as TIGR1 novelty |
| Global COV | Launch and R0-COV | Unresolved; no all-root, all-height or all-terminal-stratum cover |

## TIGR1-PRE — unit predecessor support cut

**Status: proved analytically; candidate pending review.** Let phase s be anchored with height h_s and positive odd integer state Y prime to three. Set t=s-1 cyclically. Let H_t be any sound finite set of permitted predecessor heights from the same record. Define

```math
\mathcal H_t(Y)=\{h\in H_t:
 k=1+a_t+h-h_s\ge1,\quad [2^kY]_9\in\{4,7\}\}.
\tag{TIGR1-PRE.1}
```

Every genuine zero matching the record obeys

```math
L_t\in\mathcal H_t(Y),\qquad
y_t\in\operatorname{conv}\{2^{-h}:h\in\mathcal H_t(Y)\}.
\tag{TIGR1-PRE.2}
```

An empty permitted set rejects the candidate. The convex source cut is weaker than requiring a discrete height, but already suffices for the first S1 family below. It uses the SAME Y and source y as R0; it adds neither an observed factor nor an independently chosen endpoint.

**Proof.** The unique possible predecessor at exponent k is Z=(2^kY-1)/3. It is an integer prime to three exactly when 2^kY is four or seven modulo nine. With k>=1, that integer is positive and odd. Conversely these conditions supply that one actual integer odd edge; they do not supply the rest of the cycle. A genuine zero has such an edge, proving both necessary conditions. Since two has order six modulo nine, the allowed exponent residues are

| Y modulo 9 | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---|---|---|---|---|---|
| k modulo 6 | 2,4 | 1,3 | 0,2 | 3,5 | 0,4 | 1,5 |

The residue zero is subject to k>=1, not permission for k=0.

**Discussion.** This is a finite-height residue filter, not a restatement of exact full middle membership. Where an observed factor already fixes the edge and both integer states, it is implied. Its proposed role is at an UNOBSERVED predecessor. Exact simultaneous strictness relative to R0, rather than the elementary modulo-nine test alone, is established below.

## TIGR1-TERM — zero-necessary one- and two-edge terminal height laws

**Bound Result. Status: proved analytically; candidate pending review.** Assume terminal g=1. The mandatory terminal state is

```math
Y=\frac{4x_L-1}{3},\qquad L_{u-1}=0.
```

Every positive core row has a_{u-2}=1. Therefore the one-predecessor exponent is k=2+L_{u-2}. If n/u<5/3, also a_{u-3}=0. In that slope strip put

```math
H_{\mathrm{pair}}=\max\{L_{u-3},L_{u-2}\}.
```

Every full zero satisfies the following necessary bounds:

| Y modulo 9 | 1 | 2 | 4 | 5 | 7 | 8 |
|---|---|---|---|---|---|---|
| L_{u-2} at least | 0 | 1 | 0 | 1 | 2 | 3 |
| H_pair at least, n/u<5/3 | 1 | 1 | 0 | 2 | 3 | 4 |
| Corresponding root x_L modulo 108 | 55 | 103 | 91 | 31 | 19 | 67 |

The table lists LOWER bounds, not a sufficiency theorem or a complete second-predecessor unit test.

**Proof.** Write r=n/u. Since D>0, r>log_2(3)>3/2, while r<2. Thus m_{u-1}=n-2 and m_{u-2}=n-4, so a_{u-2}=1. If r<5/3, m_{u-3}=n-5, yielding a_{u-3}=0. The one-edge row is the least h>=0 with exponent 2+h allowed by PRE.

For the two-edge row, let h=L_{u-2} and Z=(2^{2+h}Y-1)/3. If 2^{2+h}Y=4 mod9, then Z=1 mod3; its integer predecessor needs an even exponent k'>=2. Since k'=1+L_{u-3}-h, this forces L_{u-3}>=h+1. If that product is seven modulo nine, then Z=2 mod3; an odd exponent k'>=1 is necessary, forcing L_{u-3}>=h. For each column, minimize these necessary maxima over the six exponent residues. The first allowed exponents k>=2 give respectively the values (1,1,0,2,3,4); adding six to k increases h by six and cannot improve them. Exclusion of multiples of three in the earlier predecessor can only strengthen the bound.

Finally Y=(4x-1)/3 fixes x modulo27 from Y modulo9. Combining with x=3 mod4 gives the displayed root classes.

In particular,

```math
\begin{aligned}
g=1,\ x_L\equiv67\pmod{108}&\Longrightarrow L_{u-2}\ge3,\\
g=1,\ n/u<5/3,\ x_L\equiv67\pmod{108}&\Longrightarrow H_{\mathrm{pair}}\ge4,\\
g=1,\ n/u<5/3,\ x_L\equiv31\pmod{108}&\Longrightarrow H_{\mathrm{pair}}\ge2.
\end{aligned}
\tag{TIGR1-TERM.1}
```

**Discussion.** These restrictions are zero-necessary without a congestion assumption. They do not force the root to enter any particular residue class. For arbitrary g, PRE still applies with Y=(2^{g+1}x-1)/3 and k=3+h-g; the specific g=1 table is not silently transferred.

## TIGR1-S1A — exponential height-two carrier, strict R0 separation

**Bound Result. Status: proved under the displayed row gate; candidate pending review.** Suppose

```math
u\ge192,\qquad 19/12<n/u<8/5,\qquad 3^u\ge15000D.
\tag{TIGR1-S1A.1}
```

There is a record theta with (g,ell,K,M)=(1,1,3,1), H=2 and exponentially many legal profiles, and an integer x in J_theta, such that

```math
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,
\qquad
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\cap\Phi_{\mathrm{PRE}}=\varnothing.
\tag{TIGR1-S1A.2}
```

Here Phi_PRE is PRE at the predecessor of the terminal anchor; no observation budget is increased.

**Proof.**

1. Let E be the even t with 10<=t<=u-3 and a_{t-1}=1. Put N=|E|, q=1+floor(N/2), and choose the first q-1 indices as S. At most ceil(u/2) of the z unit increments occur at even indices; discarding at most six boundary positions gives N>=z-ceil(u/2)-6>u/12-7. In particular N>=2. Set base heights zero at 0,1,u-1, and one at every other position. The two bridges L^(4),L^(6) have height-two peaks at S together with 4 or 6. The slope gate gives a_1=a_3=a_5=1. All peaks are even, isolated, and entered on unit increments; hence both bridges are legal. They share

   ```math
   (c_0,c_1,c_2)=(3,u-3-q,q),\qquad R=q+1.
   ```

   Use A={0,1,u-1}, all anchor heights zero, O={0}, W_0=1. Every choice of q peaks from E union {4,6} has this same record. Consequently

   ```math
   |\mathscr C_\theta|\ge {N+2\choose q}
   \ge\frac{2^{N+2}}{N+3},\qquad N>u/12-7.
   \tag{TIGR1-S1A.3}
   ```

2. Let r_4,r_6 be the two rational roots. The slope strip fixes m_4=6 and m_6=9, so

   ```math
   r_6-r_4=\frac{\omega_4-\omega_6}{4D}
   =\frac{16\,3^u}{2187D}>108.
   ```

   Set x=67+108(floor((r_4-67)/108)+1). Then r_4<x<r_6. For tau=(x-r_4)/(r_6-r_4), take y=(1-tau)2^{-L^(4)}+tau2^{-L^(6)}. Its root is x. It is a convex combination of genuine legal sources with the SAME record, proving membership in the full capped signed source hull, all observed caps, and expected legality. It is not a full legal source and is not represented as one.

3. Both endpoints lie in the attained g=1 PS hull, so x lies in it. The residue x=67 mod108 implies x=7 mod12, giving the exact J pins. The three anchored states are

   ```math
   x,\qquad (3x+1)/2,\qquad (4x-1)/3.
   ```

   They are distinct positive odd units, ordered x<(4x-1)/3<(3x+1)/2. OddNext sends the first to the second and the third to x. The second cannot map to itself, since the only positive fixed point of OddNext is one. It cannot map to x: that would give (2^{k+1}-9)x=5 for k>=1; k<=2 gives a negative left coefficient and k>=3 gives a coefficient at least seven. Thus all three images are distinct. The sole observed one-step segment is actual.

4. Here sigma=u-3 and 1<=R<=sigma, H=2<=R<=z-1. Also R<=3sigma/4: the eligible-even count is at most u/2, giving R<=u/4+2 and the claim for u>=192. Each interior y_t<=1/2, while omega_t>3^u/6. Therefore

   ```math
   m_{\mathrm{mech}}-x>
   \frac{u-3}{12\delta}\ge\frac R{9\delta}.
   ```

   Both required strict root-loss inequalities hold. For the DX-R18.4 gate, c0=3 and R/c0>=1/3 give a right side (2ell0+1)3^ell0>=3. The only observed distinct-prefix population is one, so its incidence gate is immediate. This checks the remaining R0 metadata. A genuine common integer tuple now exists, so every applicable R0-implied DX-R19–R23 consequence holds as well.

5. The terminal anchor has Y=8 mod9. No height in {0,1,2} passes PRE. Since H=2 in the fixed histogram, the refined relation is empty for EVERY source at the same theta,x, not merely for the displayed convex combination. This proves S1A.2.

**Discussion.** For this O={0} record, the repayment objective is the fixed value f(x). The exact integer tuple attains all anchored ceilings, so Demand=Budget=f(x). This is a specialization of the independently supplied CFOX1 fixed-anchor saturation argument. S1A is not an F2 success, and the root interval is not traversed by a census.

## TIGR1-S1B — rejection of a refined CFOX1 adversary inside the exact legal height-one hull

**Bound Result. Status: proved under the displayed row gate; candidate pending review.** Suppose

```math
u\ge9,\qquad \log_2 3<n/u<8/5,\qquad 0<8192D\le3^u.
\tag{TIGR1-S1B.1}
```

There is a record theta with (g,ell,K,M)=(1,2,3,2), H=1, and an integer x in J_theta, for which

```math
\begin{gathered}
|\mathscr C_\theta|\ge2^{2z-u-1},\\
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\ne\varnothing,\qquad
\mathscr R_{\mathrm{base}}^{R0}(\theta,x)\cap\Phi_{\mathrm{two}}=\varnothing,\\
\operatorname{Demand}_\theta(x)=\operatorname{Budget}_\theta(x)
=\log\frac{3x+1}{3x}+\log\frac{4x}{4x-1}.
\end{gathered}
\tag{TIGR1-S1B.2}
```

Phi_two requires two compatible integer odd predecessors before the terminal anchor, with heights in the record's permitted range. It is sound for every genuine zero. This is a root-class refinement of CFOX1's source construction; it is NOT a claim that CFOX1's original entire parameter family is rejected.

**Proof.**

1. Reuse CFOX1's construction explicitly. Let E0={t:a_t=0}, S=E0 minus {0,7}, k=u-z-1. The slope strip gives a_4=0, a_5=a_6=1, a_7=0, a_8=1, m_6=9 and m_7=11. The indicators of S union {6} and S union {7} are legal height-one bridges L^(6),L^(7), with isolated supports. Their common record is

   ```math
   A=\{0,1,u-1\},\quad h|_A=0,\quad O=\{0,u-1\},
   \quad W_0=11,\quad W_{u-1}=10,
   \quad(c_0,c_1)=(z+1,k),\quad R=k.
   ```

   Observed 11 induces only the already fixed anchor 1 and cap L_2<=1; terminal 10 gives L_0<=0. Both profiles comply.

2. For their roots r_7<r_6,

   ```math
   r_6-r_7=\frac{\omega_7-\omega_6}{2D}
   =\frac{256}{6561\delta}>216.
   ```

   Refine CFOX1's root choice from 31 mod72 to

   ```math
   x=31+216\left(\left\lfloor\frac{r_7-31}{216}\right\rfloor+1\right),
   \quad \tau=\frac{x-r_7}{r_6-r_7},\quad
   y=(1-\tau)2^{-L^{(7)}}+\tau2^{-L^{(6)}}.
   \tag{TIGR1-S1B.3}
   ```

   Thus 0<tau<1 and Green(y)_0=x. Since both sources are genuinely legal with the same record, their mixture lies even in R0's exact legal HEIGHT-ONE hull, not merely the signed permutation hull. All caps, signed support inequalities and expected legality hold. The endpoints lie in the same actual PS stratum hull, so x lies there too. The congruence x=31 mod216 retains x=31 mod72 and x=7 mod12. Therefore x belongs to J.

3. Verify all remaining R0 conditions without treating a separate marginal assignment as the witness. The three anchored states are x, x1=(3x+1)/2, and Y=(4x-1)/3. They are distinct positive odd units. Since x=7 mod8 and x=4 mod9, their actual OddNext images are x1, (9x+5)/4, x, all distinct. The two observed two-step endpoints are (9x+5)/4 and x, hence distinct. Thus every actual-segment/nonmerging clause holds.

4. The record gates are those verified by CFOX1; retain the proof. Let r=z/u. For t in E0, the fractional part of tn/u is less than 1-r, giving omega_t/3^u>(1/3)2^{r-1}>1/4. The exceptional site six has omega_6/3^u=512/2187>2/9; site seven also exceeds 2/9. Each supported source site therefore loses more than 3^u/9 from the numerator. Both roots and their mixture satisfy

   ```math
   m_{\mathrm{mech}}-x>\frac{k}{9\delta}
   =\max\{\sigma/(12\delta),R/(9\delta)\}.
   ```

   Here sigma=R=k, H=1, and 1<=k<=z-1. Further, R/c0=(u-z-1)/(z+1)>=1/3: this is equivalent to 3u-4z>=4, which follows from z<3u/5, u>=9 and integrality. The entropy gate is in its saturated regime. Since each mechanical weight exceeds 3^u/6, 2^ell0>=2m_mech>u>=c0; hence c0<=(2ell0+1)3^ell0. Observed distinct-prefix subsets have at most two members and R>=1, again making their gates immediate. This proves all of R0, including every implied comparator consequence.

5. The refined root also has x=31 mod108, so Y=5 mod9. TERM forces max(L_{u-3},L_{u-2})>=2, while the histogram has H=1. Equivalently, the last unobserved predecessor is possible only at height one and has state Z=(8Y-1)/3=1 mod3. Expected true legality at a_{u-3}=0 and H=1 forces the previous height also to be one, hence its exponent one. But (2Z-1)/3 is not integral. There is no permitted two-edge realization. This excludes EVERY R0 witness at the same record/root, proving S1, not just removal of the displayed mixture.

6. For every continuous witness with this theta,x, mandatory boundary anchors pin all three states above. Its objective is constant. These integers are the exact individual maxima, and the displayed nonmerging tuple attains them simultaneously in the integer projection. Since f is decreasing, the minimum projected objective equals that constant. This is exactly CFOX1's saturation argument, now on the refined root class. No sound inherited cost lower bound and sound upper budget for the unchanged objective can turn this equality into F2.

7. To show the record has exponentially many legal profiles, use the circular increment word a. It has no 00, since 2r>1, and no 111, since 3r<2. Its unit runs have length one or two; exactly 2z-u have length two. For every zero t preceded by 11, the height-one peak at t may independently be moved to t-1. Omit t=0, whose peak is already excluded by rooting. These 2z-u-1 choices preserve fixed head/tail, histogram, and isolated-support rise. They are independent: if the next zero is distance two away, it is not preceded by 11 and cannot shift toward the earlier peak; otherwise the distance is at least three and remains at least two after a shift. No choice touches anchors 0,1,u-1. Thus there are at least 2^{2z-u-1} same-record profiles. The t=7 toggle is precisely CFOX1's exhibited pair. This proves the first line of S1B.2.

**Discussion.** The S1B witness survives an exact legal height-one source hull; the new defect is not a missed GC-R7 placement inequality. It is the failure to attach unobserved integer predecessors to the anchored terminal state. The source convex combination and two observed integer segments coexist, but no discrete global source realizes both.

## Scope and coverage boundary

PRE and TERM are necessary for actual zeros. S1A/S1B prove parameterized STRICTNESS against the frozen partial comparator using explicit feasible witnesses. Their legal carrier families are nonempty and large; they do not assume a nontrivial positive integer cycle exists.

Neither construction proves that a hypothetical zero must have g=1, low global height, or one of the rejected root classes. In particular the same-record legal language can contain other candidate roots, and larger-height records can obey the terminal demand. Therefore no complete row, uniform positive-cycle family, neutral child, or noncoprime transfer is claimed excluded. R0's deliberately omitted whole-word observations remain omitted; these statements are not superiority claims over every repository result at every information budget.

The unresolved COV implication is precisely entry into a rejected root/height/terminal subclass, not soundness of the local filter. Neither a larger root census nor a full reconstruction is used to establish the strictness above.

## Source map

- [CR02-R0 receipt](../../2026-09-23-cr02-RABT1-01-work.md), frozen Entry 2 as pinned above.
- [CFOX1 same-model adversary and exact saturation](../../2026-09-23-cr02-CFOX1-01-work.md), Entry 2, pinned blob above.
- [PS parent separator](../../../ar02/2026-09-22-10-ar02-parent-separator.md), exact pins and attained g-stratum hull.
- [GC response bounds](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md), GC-C.1/R3–R7.
- [GC repayment boundaries](../../../../../direct-exclusion/geometric-complexity/results/GC-repayment-boundary-results.md), R8–R9.
- [DX factor bounds](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), R18.
- [DX transport](../../../../../direct-exclusion/preimage-cover/results/DX-transport-results.md), R19–R23.
- [RR results](../../../../../descent-completion/relative-response/results/relative-response-results.md), R29.
- [RE exact Green gauge](../../../../../shared-research/resonant-extension/results/resonant-extension-results.md), R5.

No finite computation is a premise of these proofs. Bounded author checks and their reproducible artifacts are recorded separately in the owning work/run files. Historical novelty outside the declared repository comparison has not been certified.
