# MAPLE02 / 21 — independent audit of the terminal and prime-to-three refinement

- Owning identity: MAPLE02; immutable token MAPLE02-20261006T0246-U2XJHH801A.
- Reviewer: internal integer-geometry helper, noncoauthor reviewer of the parent/event-structure construction. No separate identity or claim.
- Object reviewed: prime-to-three-derivation.md, local Git-blob hash 47bc33f8e4163bd053441ea41c128fe7d8db4e24.
- Source cutoff: verified MAPLE20 publication 8a0220f5c470080a39d95a75362038875aa10913.
- Disposition: **accepted at the exact declared stopped-prefix, coarse-cell and formal-resource scope below**.
- Resources: analytic source inspection, exact interval arguments and inherited finite identities only. No research enumeration, probe or numerical run.
- MAPLE20 and its published audit remain frozen. Only this authorized MAPLE21 audit file is written by this reviewer.

## 1. Pins and inherited scope

| Source | Exact blob | Role |
| --- | --- | --- |
| MAPLE21 prime-to-three derivation | 47bc33f8e4163bd053441ea41c128fe7d8db4e24 | Exact new draft reviewed |
| MAPLE20 work | bc4bc8b54b1c6fefb7fd239afd36179960ace661 | Published FC4 and PI, directly fetched at the source cutoff |
| MAPLE20 derivation | ce9d22edde2f25212cd43b350ba9a630597785d4 | Previously reviewed fifteen-stratum control and uniform-root extension |
| MAPLE20 independent audit | 4b9df4309c7114a7594b333ab56f2eac6cb859da | Accepted prior counts, scales, phase construction and explicit omissions |
| MAPLE11 PC1 | 3221aadc05c17afb33c8d1525c7a60adcbe3989d | Incoming54 gap multiset |
| MAPLE19 work | 1c82ef278b6f76c06c19e844c282714132b8e99a | Correct mechanical55 cut orientation and root-sensitive envelope bound |
| FIR20 PC2 | e91723db503ead2f6ebd66521f751bcc2e7b08f2 | Stopping-code quotient |
| CEDAR12/01 | 1cf8328e6c25df9115cec3f6add28e2d9aa793ad | Exact scalar root-product certificate |
| MAPLE12 OE | 743cd044e94b14abcd50c8ad0423ae8f82b722b1 | Single formal representative-word resource |

The fixed row, exact \(\Lambda\), fifteen formal types, code counts and phase-weight formula are unchanged. The new scalar strip is
\[
R_1=\left[2^{71}+3,\frac{51}{50}2^{71}\right),
\qquad W(x)=3(\Lambda-1)x/\Lambda.
\]
Each instance uses one common \(x\). Source integers depend on \(x\); code labels and chronological phase weights do not.

The construction retains \(H=h+62\) as projection precision, not as a universal one-state capture threshold. Its unit occupation and chosen refinement are construction choices. The genuine target is not restricted to them.

## 2. The exact three-cell deletion

Let
\[
a=414308493,\qquad b=2274365983.
\]
The known incoming54 gaps are \(39(a+b),14b,2a\). Adding the outgoing bit inserts the cut \([-z]_u\) into the old gap from \([40z]_u\) to \([52z]_u\).

With \(\varepsilon=a/(53u)\), the relevant positions are
\[
[40z]_u/u=21/53+40\varepsilon,\quad
[52z]_u/u=22/53+52\varepsilon,\quad
[-z]_u/u=22/53-\varepsilon.
\]
The first two rational-grid positions are adjacent, and the extra incoming points near positions 0 and 31 do not intervene. The new lengths are exactly
\[
(u-41a)/53=b,\qquad 53u\varepsilon=a.
\]
Consequently the correct mechanical55 multiset is
\[
38(a+b),\qquad15b,\qquad3a.
\]

Removing the three \(a\)-cells leaves precisely 53 cells, each of width at least \(b\). The exact comparison
\[
64b=145559422912>u=137528045312
\]
gives \(b>u/64\). No unrelated packet or event selection is used in this deletion.

## 3. Two consecutive refined lifts, one not divisible by 3

For a remaining cell \(C=[a_C,b_C)\), the ideal interval
\[
J_{C,h}=(x2^{h+a_C/u},x2^{h+b_C/u})
\]
is contained in the ordinary necessary envelope \(I_{C,h}\). Since \(\log2>1/2\), \(x>2^{71}\), and the cell width exceeds \(u/64\),
\[
|J_{C,h}|>
x2^h\frac{\log2}{64}>
2^{h+64}=4\cdot2^H.
\]

For each old code, project its specified full formal representative's source residue modulo \(2^{H+1}\). This fixes one of the two refinements, and its period is \(m=2^{H+1}\). The interval has length greater than \(2m\), so its progression contains two consecutive integers in \(J_{C,h}\). For example, take the least progression member strictly above the left endpoint and the next member.

Their difference \(m\) is nonzero modulo 3. Hence at least one is not divisible by 3. Choosing it gives a positive odd source integer relatively prime to 3.

The old residue classes modulo \(2^H\) were already distinct within a height/cell, including across the different \(r\) values by \(\nu_2(X+1)=r+1\). Refinement cannot create collisions. The ideal intervals are disjoint across distinct cells and heights. Thus all selected sources are distinct.

This proves ordinary-cell placement, not placement in the fine corridor of the chronological phase attached to the same code.

## 4. Actual terminal positivity and actual stopping

Let \(j\) be the stopping position, \(s\) the recorded prior excess, and
\[
E_{\rm pre}=r+2(j-1)+s<H.
\]
Congruence modulo \(2^{H+1}\) retains every exact recorded edge: their valuation conditions require at most \(H\) source bits.

The terminal lower bound is
\[
e_{\min}=\max(2,H-E_{\rm pre}).
\]
Because \(E_{\rm pre}\le H-1\),
\[
E_{\rm pre}+e_{\min}\le H+1.
\]
The formal representative satisfies this divisibility condition, so the selected source does too. If \(U\) is the actual odd state before the terminal edge,
\[
2^{e_{\min}}\mid3U+1,
\qquad e_{\rm actual}=\nu_2(3U+1)\ge e_{\min}.
\]

Thus the actual trajectory follows the recorded exact prefix, takes a positive-gap terminal edge, and first crosses the projection threshold at position \(j\). The previous projected prefixes remain below \(H\). The raw-threshold \(-1\) case is covered: then \(E_{\rm pre}=H-1\), and requiring \(e\ge2\) uses exactly the added bit.

No unjustified one-exception-per-stratum pruning is used. There may be many such terminal cases.

The positive odd source has a positive odd actual terminal successor. Its nondivisibility by 3 is retained, and every subsequent odd-map state is automatically nonzero modulo 3.

The exact terminal valuation is not proved equal to that of the formal representative. In particular the actual total excess may exceed \(Q_r\), its positive-run length may differ from 33, and the actual canonical terminal height may be negative. Actual late excess, full endpoint, scale, PE labels and OE price are not transferred from the formal word to the actual source. These explicit limits are necessary and are correctly preserved in the draft.

## 5. One common phase assignment still carries enough weight

MAPLE20's unchanged phase assignment had mass greater than \(40S\), where
\[
S=\frac{65373416}{256}>255300.
\]
Each removed cell contributes strictly less than \(S\), because every assigned phase weight is less than its \(2^{-h}\) bound. Deleting exactly those three cells from that same assignment gives
\[
M_{\rm retained}>37S>9446100.
\]
This is a valid deletion argument on one constructed witness, not an intersection of existentially selected populations.

Uniformly for \(x\in R_1\),
\[
W(x)<\frac{153}{50}2^{31}<6580000000.
\]
The exact comparisons
\[
\frac{7781}{5440000}<\frac1{699},\qquad
\frac{6580000000}{699}<9420000
\]
yield
\[
M_{\rm retained}>9446100>9420000>
\frac{7781}{5440000}W(x).
\]
The margin is strict. No \(W/600\) claim is needed.

The chronological buffers, disjoint residue pools, spread choices and exact canonical weight formula are inherited on the retained cells. Source refinement changes no phase weight.

Deleting cells reduces the previously accepted formal length and OE sums:
\[
\sum(r+\ell)<127512000000<u,\qquad
\sum\eta_t w_t<129600000.
\]
The chosen scalar resource \(\Delta_{\rm formal}=W(x)/10\) remains affordable because \(W(x)\ge W(X_{\rm lo})>6365666462\). The displayed \(V_{\rm formal}\) identity and floors are unchanged.

The OE sum still charges full formal representatives. The proof does not show that the newly selected integer realizes that complete word or its full cost.

## 6. At most six candidates per chosen refined label

The narrower strip lies within MAPLE20's strip, so
\[
\operatorname{diam}I_{C,h}<2^{h+66}.
\]
For modulus \(2^{H+1}=2^{h+63}\), the ordinary interval has at most eight raw integer lifts.

These are consecutive members of one arithmetic progression whose step is a unit modulo 3. Among \(N\le8\) consecutive lifts, at least \(\lfloor N/3\rfloor\) are divisible by 3. Therefore at most
\[
N-\lfloor N/3\rfloor\le6
\]
remain relatively prime to 3.

This is a bound per selected refined residue class. It is not a six-candidate bound for an old unrefined code with an unspecified next bit. A universal target graph must preserve both refinements unless an actual selector fixes that bit. Selecting the formal representative's refinement in this control is not such a universal selector.

For each remaining integer \(X\), PI gives
\[
Y(X)=u\log_2\frac{X}{2^h x},\qquad
0<Y(X)-q+t\log_2\Lambda<u\log_2\Lambda<1/4.
\]
Thus there is at most one candidate integer \(q\), namely the ordinary nearest integer to \(Y(X)\), and then at most one chronological phase \(t=[z^{-1}q]_u\). An out-of-range nearest integer cannot be reduced modulo \(u\) to create a candidate. The strict inequality, correct cell and buffers still require checking.

Neither this candidate bound nor the existence of the coarse source guarantees an edge in the required fine-incidence relation.

## 7. Final disposition and precise residual

**Accepted new content:** after deleting the three narrow cells, the construction uniformly supplies distinct positive odd sources relatively prime to 3 which realize their recorded exact prefix and the terminal lower-bound stopping condition. The exact phase assignment still exceeds the compulsory mass share. Ordinary coarse interval placement, inherited formal words, the gross length budget and the displayed scalar resource remain feasible. There are at most six prime-to-three candidates per chosen refined label before the unique-phase test.

**Not proved:** assigned fine-phase corridor incidence; exact terminal overshoot and continued canonical heights; the prescribed full excess, positive-run length and complete representative word; actual late-excess/PE/OE coupling; shared paths or disjoint renewal placement; the actual inversion-pair carrier; root-head attachment; the full-period weight sum; or complete cyclic closure.

The scalar endpoint \(X_{\rm lo}=2^{71}+3\) remains excluded as a canonical root by its exponents \((1,4)\) and \(L_2=-2\). The construction is a uniform scalar relaxation on \(R_1\), not a claim of a surviving head anywhere in that strip.

The operative residual is the joint incidence of one prime-to-three stopped-prefix integer, its actual fine phase corridor, and a compatible full word and shared path. No independent witnesses have been identified with one another to remove that obligation.

