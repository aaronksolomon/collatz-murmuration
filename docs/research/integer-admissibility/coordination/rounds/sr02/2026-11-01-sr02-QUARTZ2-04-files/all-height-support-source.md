# QZNUM2 — Minimum-conditioned correction capacity, QUARTZ2/04

Date: 2026-11-01. Internal author: QZNUM2; root supplied the strengthened whole-range nonfiring comparison in §4, checked here by QZNUM2. Remit: direction 03, the SAME least-period positive integer cycle on (n,u,z)=(10456,6597,3859), rooted at its actual global minimum m.

**Status:** analytic candidate and prior absorption analysis. No numerical research, source-state inventory, root enumeration, trajectory execution or formal checking has been performed. The formulas below have not yet received independent review. I materially authored this draft and cannot be its sole independent reviewer.

**Finding:** minimum-conditioned incoming gaps give a small exact residue/height table and a branch-correct budget. A finite-support dual can cover all actual heights without assuming a peak cap or a compulsory visit. These are specializations of the existing AOP selection/closure framework, not new conserved resources. The simplest closed-form pressure bound, even after adding a conditional 637-visit high-band premise, is nonbinding over the ENTIRE licensed minimum range. A genuinely stronger connected restriction or compression is still needed.

## 1. Intake, domain and strongest prior

I read direction 03, the current shared/SR02 rules and board, the focused prior map, the required heuristic update, SRNP's common context and first-hit alternatives, QUARTZ2/02, and AGATE2/03's A8 height-mismatch account.

The AOP source inspected is:

resume04-sources/aop-current.md

The parent reports its fresh remote revision as blob 3376cf34eddca6cef70a22285b5576c2111df4b4. The supplied local source text has SHA256 2ddf5346205402e59aed5d130a3ff8dd5adedfc6a0a95f0abb29b002e3661fd1. Its R2/R3/R8/R13/R44–R46 sections are byte-identical to the previously inspected local cache. These are a remote revision identifier and a local text fingerprint; I do not equate their byte encodings.

| Ingredient | Strongest inspected source | Disposition |
|---|---|---|
| Exact odd-state correction product | AOP-R2 | Reused identity. |
| Distinct three-unit odd-state packing and incoming even-gap parity | AOP-R8 | Already established; no new credit for simple residue packing. |
| Exact binary/ternary run cylinders | AOP-R13 | Existing actual-path restrictions. |
| One physical selection with forced outgoing gaps, correction, successor moments and support inequalities | AOP-R44 | Main general comparator. Separate projections are weaker than its common selection. |
| Same-root mandatory physical packets and injective assignments | AOP-R45 | Contains the mandatory-source/packet logic used below. |
| Product absorption and successor histogram closure | AOP-R46 | A product identity is not a second cost; successor closure remains essential. |
| Complete first-hit alternatives and common-root endpoint equations | SRNP-R1/R8; QUARTZ2/02 | Retained, including both actual proper blocks and the full-period alternative. |
| Height-capacity mismatch | AGATE2/03 A8; new direction 03 | A low-region capacity cannot be paired with pressure demand at another height. |

No basin, external period or local-minimum floor, neutral source, helpful seam, restricted word grammar, monotone repair price or global peak bound is assumed.

The proper sector retains m≥68059, actual y=m+d, 0<d≤980 and d divisible by four, with both complementary first-hit blocks. Both low- and high-minimum full first hits remain. The adopted lower floor 605 is sufficient for the formulas here; no later candidate lower-floor improvement is needed.

Write

\[
E=\log\Lambda,\qquad \Lambda=2^{10456}/3^{6597},\qquad
\phi(x)=\log\left(1+\frac1{3x}\right).
\]

Let S be the actual set of u odd source states. Least period gives distinctness, m belongs to S, and every source and successor is a three-unit at least m. Define the accelerated odd successor and its even-gap cost by

\[
g(x)=\nu_2(3x+1)-1,\qquad
f(x)=\frac{3x+1}{2^{g(x)+1}}.
\]

On this SAME cycle,

\[
f(S)=S,\qquad \sum_{x\in S}g(x)=z,\qquad
\sum_{x\in S}\phi(x)=E.
\tag{C1}
\]

These are reused AOP facts, not independently additive budgets.

## 2. An exact minimum-conditioned incoming cost

For every odd three-unit integer x≥m, define

\[
h_m(x)=\min\left\{t-1:
t\ge1,\quad
\frac{2^t x-1}{3}\text{ is an odd three-unit integer at least }m
\right\}.
\tag{C2}
\]

The inverse expression is an incoming odd source, not an independently asserted state of the target. It defines the least cost of an admissible candidate predecessor under the global minimum condition.

Set H_0=(3m+1)/2. The entire function is given by the following finite table:

| x modulo 9 | m≤x<H_0 | x≥H_0 |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 0 |
| 4 | 1 | 1 |
| 5 | 2 | 2 |
| 7 | 3 | 3 |
| 8 | 4 | 0 |

To check it, integrality requires t even when x≡1 mod3 and t odd when x≡2 mod3. A predecessor divisible by three is excluded exactly when 2^t x≡1 mod9. For t≥2 the height condition is automatic at x≥m>1; t=1 meets it exactly at x≥H_0. Testing the first available exponent of the required parity and, if needed, the next one gives the table. Thus every displayed minimum exists and h_m≤4.

For each actual odd source x, its actual incoming gap is one of the admissible choices in C2. Because the incoming gaps are a permutation of the outgoing gaps,

\[
\boxed{\sum_{x\in S}h_m(x)\le z.}
\tag{C3}
\]

In particular, every odd state below H_0 is a local minimum of its odd/even excursion: an odd predecessor there would be below m. Residue 1 modulo three requires at least one incoming even source, and residue 2 requires at least two; the modulo-nine table gives the sharper cases.

This is a root-conditioned projection of incoming compatibility. It is not an additional gap budget alongside z.

## 3. Boundary accounting on both actual first-hit blocks

Let a connected odd-to-odd block go from v to w with shortcut counts (N,A). Its actual odd source set S_P has A elements and

\[
f(S_P)=\bigl(S_P\setminus\{v\}\bigr)\cup\{w\}
\]

as multisets. Its outgoing gaps sum to N−A. Since x is itself an admissible predecessor of f(x),

\[
h_m(f(x))\le g(x).
\]

Therefore

\[
\boxed{
\sum_{x\in S_P}h_m(x)
\le N-A+h_m(v)-h_m(w).
}
\tag{C4}
\]

The boundary term is necessary. It is incorrect to assign each proper block an independent uncorrected incoming budget N−A. For the actual m→y and y→m pair the terms cancel, recovering C3 on their disjoint union. A full first hit also has zero boundary term. This keeps both orientations and all minimum sectors.

The block's exact correction demand is

\[
E_P=\sum_{x\in S_P}\phi(x)
=\log\frac{2^N}{3^A}+\log\frac wv.
\tag{C5}
\]

The two proper demands sum to E. C5 is the existing product/endpoint identity, not new capacity.

## 4. A simple all-height bound, and why it does not close the row

Because h_m(x)=0 implies x≥H_0, while h_m(x)≥1 otherwise,

\[
\phi(x)\le
\phi(H_0)+\bigl(\phi(m)-\phi(H_0)\bigr)h_m(x).
\]

Summing on the actual cycle gives

\[
\boxed{
E\le z\phi(m)+(u-z)\phi(H_0).
}
\tag{C6}
\]

This covers every actual height; it does not assert a low visit. Nevertheless, it is an elementary projection of existing run-product reasoning. Indeed

\[
\phi(m)+\phi(H_0)=\log\left(1+\frac5{9m}\right),
\]

so on this row its right side equals

\[
(2z-u)\log\left(1+\frac1{3m}\right)
+(u-z)\log\left(1+\frac5{9m}\right),
\]

the coarse one-/two-odd-run expression with coefficients 1121 and 2738. No new resource should be credited to C6.

It is provably nonfiring at the old QUARTZ2/02 scalar point m_0=68059. The adopted guard Λ<Q²<201/200 gives E<1/200. Since m_0<100000,

\[
z\phi(m_0)>
\frac{3859}{3m_0+1}>
\frac{3859}{300001}>
\frac1{100}.
\]

The C6 ceiling is larger still. This is an analytic inequality comparison, not a new scalar execution. The point remains only a witness to the previously declared scalar relaxation; it is not claimed to satisfy all native-history priors.

### Conditional coupling to a new connected high-band count

If an independently established premise forces at least K actual odd sources at or above 2m, the same individual-state inequality strengthens to

\[
\boxed{
E\le z\phi(m)+(u-z-K)\phi(H_0)+K\phi(2m).
}
\tag{C7}
\]

Proof: subtract
\((\phi(H_0)-\phi(2m))\,1_{\{x\ge2m\}}\)
from the pointwise right side above. For h_m=0 this is exactly the height cap; for h_m≥1 the remaining positive cost still dominates φ(x). Sum once, using C3 and the actual high-band count.

I have been informed of a QZALT2 candidate K=637, but have not reviewed or adopted its proof here. Conditional on that value, u−z−K=2101 remains positive.

The root supplied the following stronger comparison, which I checked analytically. It renders C7 nonbinding throughout the retained minimum domain, not only at the earlier scalar point. It requires only the older adopted m≤960407<10^6 cap; the refined QUARTZ2/02 cap is unnecessary.

The accepted SRNP-R2 arithmetic says

\[
\left\lceil\frac{3^u-2^u}{D}\right\rceil=605.
\]

Thus the ratio inside the ceiling exceeds 604, giving

\[
E=\log\Lambda<\Lambda-1
<\frac{1-(2/3)^u}{604}<\frac1{604}.
\]

For every retained m<10^6, the inequality log(1+t)>t/(1+t) gives

\[
\phi(m)>\frac1{3m+1}>\frac3{9000009},
\qquad
\phi(H_0)>\frac2{9m+5}>\frac2{9000009}.
\]

The C7 ceiling G_637(m) therefore satisfies

\[
\begin{aligned}
G_{637}(m)
&=3859\phi(m)+2101\phi(H_0)+637\phi(2m)\\
&>\frac{3\cdot3859+2\cdot2101}{9000009}
=\frac{15779}{9000009}
>\frac1{604}>E,
\end{aligned}
\]

where 15779·604=9530516>9000009. The omitted tail term is positive.

**Disposition:** this particular necessary combined ceiling cannot conflict with the return demand at any retained proper or full first hit, at either low or high minimum. This is a nonbinding bound, not a claim that any actual source set, word, root or cycle is feasible. It does not discredit the independently proposed connected count; it proves that this coarse pressure companion is too weak everywhere in the target domain.

## 5. Finite-support capacity that pays all higher states

The following interface avoids replacing an unknown global peak by a convenient cutoff.

Define the minimum-compatible carrier

\[
\mathcal A_m=
\{x\in\mathbb Z_{\ge m}:x\text{ odd},\,3\nmid x,\, f(x)\ge m\}.
\]

Choose H≥m, a rational a≥1/(3H), a rational b≥0, and a nonnegative rational-valued potential V on odd three-unit states at least m. Require V(x)=0 for x>H. It is enough to use a finite piecewise-constant height potential; it is not required to be monotone.

Put

\[
s(x)=\frac1{3x}-a-bh_m(x)-V(f(x))+V(x).
\tag{C8}
\]

For every x>H in the carrier, s(x)≤0: the reciprocal term is at most a, V(x)=0, and the two remaining subtracted terms are nonnegative. Thus the positive support of s is contained in the finite interval [m,H].

Let M be a set of mandatory distinct actual odd sources, and let Top_q denote the sum of the q largest positive entries of a finite list, padded with zeros if fewer than q are positive. Then every represented cycle satisfies

\[
\boxed{
E<
ua+bz+\sum_{x\in M}s(x)
+\operatorname{Top}_{u-|M|}
\{s(x)_+:x\in\mathcal A_m\cap[m,H],\ x\notin M\}.
}
\tag{C9}
\]

Here s_+=max(s,0). Negative scores at mandatory sources must be retained.

For proof, the strict inequality φ(x)<1/(3x) holds at every positive state. Sum C8 over the SAME S. Successor closure cancels the V terms and C3 bounds the one incoming-gap sum by z. Preserve the mandatory scores and upper-bound the remaining scores by the largest available distinct positive slots. Every source above H is paid by the term a and contributes no uncounted positive remainder.

For a full first hit one may take M={m}; for a proper pair one may take M={m,y}. The compulsory initial 11 heads can also supply the distinct odd states (3m+1)/2 and, in the proper case, (3y+1)/2. Their inclusion must be counted once on the actual word. A properly licensed longer actual head would be a stronger mandatory packet, as in AOP-R45.

The cutoff H is not a peak cap, and C9 does not require a positive number of visits to [m,H]. It covers the same minimum and all heights used by the correction demand.

### Branch version

For the actual block v→w, let Ψ=V−b h_m. Equations C4 and C8 give

\[
E_P<
Aa+b(N-A)+\Psi(w)-\Psi(v)
+\sum_{x\in S_P}s(x).
\tag{C10}
\]

Separate branch capacities cannot reuse the same physical positive slots. The proper pair has disjoint odd source sets; their boundary potentials cancel for common prices. This supplies a valid joint interface while leaving actual intermediate native joins as a real restriction.

## 6. Absorption and precise remaining freedom

C9 is an all-height finite-support specialization of the AOP-R44/R45 common-selection support framework, using actual successor closure. Its advantage over an unqualified finite carrier is the explicit tail payment; it is not another conserved quantity.

The incoming function does not supply a second independent budget even in this formulation. Set V'=V−b h_m. The outgoing-gap score

\[
\frac1{3x}-a-bg(x)-V'(f(x))+V'(x)
=s(x)-b\bigl(g(x)-h_m(f(x))\bigr)
\le s(x)
\]

on the minimum-compatible carrier. Thus a sufficiently flexible exact-outgoing-gap potential formulation already dominates this incoming projection. The short modulo-nine table is useful as an effective basis and a minimum-conditioned consequence, not as an independent charge added to outgoing costs.

No price, potential or finite slot ceiling has yet been shown to make C9 contradict E at any live branch. Nonrejection would not supply an exact-product selection or a native cycle. Rejection of an already-invalid scalar control would not establish improvement over all stronger priors.

## 7. Effective finite comparison and proposed discriminator

No H=2^21 source inventory or census is authorized or planned for execution in this draft. That cutoff was an illustrative way to pay all tails above a fixed height, not a new peak premise.

If C9 is selected later, a finite piecewise-constant V can be checked through arithmetic cells rather than a root/trajectory census. On x≤H with f(x)≥m, the possible outgoing gaps satisfy

\[
2^{g+1}m\le3H+1.
\]

For each such g, the exact outgoing label fixes one binary class modulo 2^{g+2}. Combining it with one unit residue modulo 9 gives a single CRT progression. Intersect it with source-potential bins, the threshold H_0, and preimages of successor-potential bins under (3x+1)/2^{g+1}. On each resulting cell the score is 1/(3x) plus a constant, hence decreases along its progression. Capacity can be bounded using cell endpoints and occupancies without replaying native trajectories.

All effective constants remain to be chosen and independently checked: cutoff, finite potential basis, prices, exact interval endpoints, shared slot allocation, and any certified upper rounding. A fixed-row rational demand bracket is already available symbolically:

\[
\frac{D}{2^n}<\log\frac{2^n}{3^u}
<\frac{D}{3^u}.
\]

Thus an exact rational C9 ceiling at most D/2^n would suffice for rejection, without importing a qualitative logarithm theorem or evaluating floating logs as proof inputs.

The immediate, smaller discriminator is to compare the independently challenged connected high-band premise with the parent's proposed short-first-hit compression. First derive its exact row-level pressure inequality and check whether it exceeds the absorbed C6/C7 bounds at the same m, with both actual proper blocks and the full first hit retained. Only after that analytic comparison would a small fixed scalar evaluation be useful. Any execution needs its own exact published registration and resource bounds.
