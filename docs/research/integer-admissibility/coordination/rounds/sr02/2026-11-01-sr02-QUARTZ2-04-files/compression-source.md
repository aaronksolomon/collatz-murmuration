# QUARTZ2/04 candidate — Complete short-first-hit compression at the same heights

Date: 2026-11-01, America/Los_Angeles. Author: QUARTZ2.
Status: analytic candidate for independent challenge; no numerical research execution.
Remit: direction 03, blob 5b2bea5da1f5cb8d0cb2406187b5c587a217c6ba.

This note decomposes an actual native cycle, rather than assuming a word grammar. It moves the existing correction resource to actual states whose next 64 coefficient prefixes expand. The useful new input is an effective common fixed-point bound for the intervening short first-hit blocks. The shifted-log identity itself is not an additional obstruction. The finite cover in SRNP-R3 still ends at 68052; the reduction does not silently cover higher anchors.

## C1. A complete short-block ceiling

Use T(x)=x/2 on even ordinary integers and T(x)=(3x+1)/2 on odd ones. A first coefficient hit is a nonempty word W with length h, a odd sources, coefficient c_W=3^a/2^h<1, and every nonempty proper prefix coefficient greater than one. Let D_64 contain ALL such binary words of length at most 64. This is a finite language; it includes the one-bit word 0. No restricted periodic or repair grammar is imposed.

Write F_W(x)=c_W x+b_W and r_W=b_W/(1-c_W). Then

\[
0\le r_W<400\qquad(W\in D_{64}).
\tag{C1}
\]

Proof. For a>0, first-hit minimality gives odd positions p_t<=floor(t log_2 3), so the normalized numerator S_W=\rho(W)/3^a satisfies S_W<=a/3. Since 2^64<3^41, a<=40. Put

\[
s=12h-19a\ge1,\quad t=46a-29h,\qquad
(h,a)=s(46,29)+t(19,12).
\]

The first inequality uses 19/12<log_2 3. If t>=1, h>=65, so t<=0. With kappa=2^46/3^29 and r=3^12/2^19,

\[
Q_W=2^h/3^a=\kappa^s r^{-t}.
\]

The exact short-count comparisons give kappa>41/40 and r>81/80. The latter is 80*531441=42515280>42467328=81*524288. If t=0, h<=64 forces s=1, a=29, and

\[
r_W=\frac{S_W}{Q_W-1}<\frac{29/3}{1/40}=\frac{1160}{3}<400.
\]

If t<=-1, Q_W>3321/3200, whence

\[
r_W<\frac{40/3}{121/3200}=\frac{128000}{363}<400.
\]

The a=0 first-hit word is 0 and has r_W=0. This proves C1. The inequality kappa>41/40 is the exact comparison 40*2^46=2814749767106560>2813845471960203=41*3^29 already displayed in AGATE2/03 A8. The determinant-one argument is proved here and does not rely on A8's pending independent status. No basin or external cycle floor enters.

## C2. Canonical partition of the ACTUAL path

Let one positive integer cycle of least shortcut period n have numerical minimum m>400. Let A be its set of phases x whose next 64 nonempty coefficient prefixes are all expanding. These are called anchors in this note; the term denotes the full numerical orbit predicate, with no upper height cutoff. Every anchor is odd and has two initial odd bits.

The cycle has at least one anchor. Otherwise its numerical minimum would begin a first-hit block W of length at most 64, with

\[
F_W(m)=r_W+c_W(m-r_W)<m,
\]

contrary to minimality.

No anchor lies inside a short first-hit block. Indeed, at an interior offset j with 0<j<h, the coefficient of the remaining suffix is c_W/c_{prefix}<1 because c_{prefix}>1. Thus an interior phase has a coefficient contraction within h-j<=63 steps, and is not an anchor. The entrance is not an anchor either.

Starting at an anchor, take its one actual odd step. If the new state is not an anchor, consume its first coefficient hit, necessarily in D_64, and repeat. No consumed block can jump over the next anchor, by the preceding suffix argument. Therefore the process reaches the next anchor in temporal order. Around the cycle this gives a disjoint partition into:

- one literal odd step from each anchor; and
- complete short first-hit blocks covering every remaining source phase once.

The same partition applies to a native segment whose two endpoints are anchors; there is no wrap-around duplication and no assumed sharing between separately selected histories.

For the fixed SR02 row, m>=605 is adopted in SRNP-R2, hence the condition m>400 holds. Both entrances m,y of an actual proper first-hit pair are anchors because both blocks have length at least 485 and all their proper prefixes expand. The full-period first-hit root is an anchor as well. Thus C2 covers every retained branch and both low/high minimum sectors.

## C3. Effective same-path correction and its exact slack

Set R=400 and, for x>R, define

\[
h_R(x)=\log\frac{x}{x-R},\qquad
\psi_R(x)=\log\left(1+\frac{R+1}{3(x-R)}\right).
\]

For a short block W with actual entrance x and exit y, its correction is

\[
C_W=\sum_{\text{odd sources in }W}\log(1+1/(3X_j))
=\log\frac{y}{c_Wx}.
\]

Because r_W<R,

\[
y-R=c_W(x-R)-(1-c_W)(R-r_W)<c_W(x-R).
\]

All quantities y-R are positive. Define the strictly positive block slack

\[
\sigma_W=\log\frac{c_W(x-R)}{y-R}>0.
\]

Then exactly

\[
C_W=h_R(y)-h_R(x)-\sigma_W.
\tag{C3a}
\]

For a literal odd step x->v=(3x+1)/2 from an anchor,

\[
\log(1+1/(3x))
=\psi_R(x)+h_R(v)-h_R(x).
\tag{C3b}
\]

The equality follows by combining the three logarithms, not by a second product budget. Let a segment run from anchor v to anchor w, have total counts (N,A), and set delta=N log2-A log3 (either sign is allowed for a general segment). Summing over its disjoint C2 partition gives

\[
\boxed{
\delta+\log\frac{w-R}{v-R}
=\sum_{x\in A\text{ before the segment endpoint}}\psi_R(x)
-\sum_{W\text{ in the segment}}\sigma_W .}
\tag{C3c}
\]

For the whole cycle, E=n log2-u log3>0 and the boundary term cancels:

\[
\boxed{E=\sum_{x\in A}\psi_R(x)-\sum_W\sigma_W
<\sum_{x\in A}\psi_R(x).}
\tag{C3d}
\]

There is at least one short block on a positive cycle, since a word of all odd steps is strictly increasing. The strict inequality therefore follows from C1. This prices arbitrarily many higher visits on the SAME native path; they are not independent correction slots after the anchor endpoints and slacks have been specified.

For an actual proper pair m->y->m, with block detunings delta_P,delta_S, C3c gives the respective demands

\[
D_P=\delta_P+\log\frac{y-400}{m-400},\qquad
D_S=\delta_S+\log\frac{m-400}{y-400},\qquad D_P+D_S=E.
\tag{C3e}
\]

D_P>0. D_S need not be positive from this argument; its sign must be retained. The shifted boundary terms must not be omitted or counted twice. A positive D_P or D_S requires enough anchor weight in THAT actual block. Negative demand does not compel a visit.

For example, if a first-hit block starts at v, has M anchors before its endpoint, and L of these anchors lie below a threshold H>=v, then all its proper states exceed v and

\[
D_{block}< L\psi_R(v)+(M-L)\psi_R(H).
\tag{C3f}
\]

The strictness uses its nonempty short-block contribution. This is a height-matched necessary capacity test: the anchors, counts, heights and demand belong to one block. It gives no bound on L without a sound native carrier at the same heights, and no assertion that its demand is positive after subtracting the high-anchor allowance.

## C4. A target-valid anchor-count floor and exact equality grammar

For W in D_64, the C1 basis gives

\[
29h-46a=-t\ge0.
\]

Let M be the total number of anchors on the target cycle. C2 gives

\[
\sum_W(29h_W-46a_W)
=29(n-M)-46(u-M)=17M-238\ge0.
\]

Consequently

\[
\boxed{M\ge14.}\tag{C4}
\]

If M=14, every short block must have t=0, hence counts (46,29); there are exactly (10456-14)/46=227 such blocks. The whole cycle then has exactly fourteen literal anchor steps and 227 complete (46,29) first-hit blocks, with their actual ordering and individual words still unrestricted. This is a necessary equality class, not an exclusion, an attained integer cycle, or a fixed periodic dictionary. If M>14, the positive total 17M-238 measures the exact short-count departure from that class.

## Comparison and remaining obligation

C3 uses the same product/correction resource as AOP-R2 and AOP-R44. Its shifted potential telescopes, and it must not be sold as independent repayment. QUARTZ2/03's complete contracting-dictionary argument supplies a related common-fixed-point idea; its language excluded expanding blocks, whereas C2 proves an actual path decomposition with all expanding anchor steps retained. AOP-R24 gives a projective potential for a specific A/B grammar; that grammar is not assumed here. The count C4 is a finite-row consequence of the complete short-count cone, not an imported local-minimum count.

The new usable interface is the effective complete-path bound and its proper-pair boundary accounting on the full retained row. It still needs a sufficiently restrictive bound on actual weighted anchor occupancy, including anchors above68052, or a lower bound for the slack on the SAME word. The known low E64 cover alone does not supply either. R can in principle be sharpened to the exact maximum of the finitely many first-hit numerator envelopes, but no such computation or sharper value is claimed in this draft.

Sources inspected: SRNP-R1/R2/R3, remote blob94c51247dee8be2cc1463d585cac57c8612497fb; AOP-R2/R14/R24/R44–R46, remote blob3376cf34eddca6cef70a22285b5576c2111df4b4; AGATE2/03 A8 continuation, blobc3d8501ff0985c5e71dd2bdb3ac0d446f2d88211; frozen QUARTZ2/03, blob0df17f7840ffffd43d13a8687902c0695074a2e3. The short-count and potential arguments above are self-contained at those fixed elementary inequalities. No finite basin, external period floor, all-state peak cap or qualitative asymptotic cutoff is imported.
