# HERON15/02 actual-continuation checkpoint — independent noncoauthor review

Reviewer: internal `h15r2_arithmetic`, supporting the existing HERON15 lineage; no new reserved CR identity.
Date: 2026-10-19 UTC.
Method: direct source reading and analytic proof checking, including hand integer arithmetic. No numerical research execution, symbolic execution, trajectory generator, or Lean/formal check was used.

## 1. Exact object, independence and overall disposition

The reviewed object is the 23,295-byte snapshot of
`docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-02-work.md`,
SHA-256 `a3cd9435813b0fbdbf4f066a58d32e1199e3e2f4151456c2be6eac23a8f4d078`.
Its byte count and digest were checked before reading. The initial receipt covers §§2–7 of that exact snapshot. Section 10 below separately reviews and accepts the subsequently published 25,807-byte assembly through §7.1; the earlier sections of this receipt retain their historical cutoff. Other appended sections or source-attribution updates are not included merely because the filename is the same.

I constructed the separate polynomial-boundary branch, not the actual-first-loss, return, nearest-root, basin, or root-repair branch reviewed here. I did not supply its initial proof or its quantitative claims. My polynomial manuscript is not independently accepted by this receipt; it has a different designated reviewer. The parent and its continuation/prior support are constructive authors of the present actual branch.

**Overall mathematical disposition: ACCEPT within the printed hypotheses.** I found no false implication or off-by-one error in FL.1–FL.2, CAP.1, RT.1–RT.4, NR.2–NR.5, RR.1–RR.2, or the displayed 27-to-23 calibration. The ordinary closing reference branch is correctly retained.

**Source/novelty disposition: RESTRICT the checkpoint's historical comparison at the new source cutoff.** During this review the current lead published a reviewed stronger UFLOSS statement. The nearest-root loss, UF2 transfer, root-repair cost and full-root PIN threshold are absorbed by that source, including its additional reduced-denominator factor. The parent has already undertaken to append an explicit uptake. Mathematical acceptance here does not accept those claims as new HERON resources or exclusive progress.

## 2. Disposition table

| Object | Disposition | Exact scope and limitation |
| --- | --- | --- |
| AC.1–AC.4 and the rational reference facts | ACCEPT | One positive-exponent canonical word with $u\ge2$, $D>0$; rational reference states need not be ordinary integers. |
| FL.1–FL.2 | ACCEPT, inherited | Exact native-cylinder crossing, including the equality overrun. $A=0$ remains the ordinary periodic endpoint branch. |
| CAP.1 | ACCEPT, inherited | Every prescribed positive affine continuation from $0<x_0\le M$; its actual interpretation stops at the first wrong exponent. No lower basin implication from the root cap alone. |
| RT.1–RT.4 | ACCEPT, dependent consequence | Requires one actually attained full turn from the same licensed root. The nonclosing return loses the next turn at the stated one-based index. Incoming divisibility must attach to that same root/return. |
| §4.3 calibration | ACCEPT | All 37 edges, exponent sum, canonical prefix inequalities, $M>27$ and the second-turn loss were hand checked. This is a small broad-domain control, not a large-basin or joint scalar witness. |
| NR.2–NR.3 | ACCEPT | Greatest strictly lower ordinary member of the reference class modulo $4\zeta$, with the printed value margin. Every still-matching state remains above $T$ and under its original cap. |
| UF2 transfer and NR.4–NR.5 | ACCEPT | Every eligible UF2 word and every integer parameter on that word's fixed-root line. The floor conversion counts terminal steps after the first wrong exponent correctly. |
| RR.1–RR.2 | ACCEPT | Nonclosing same-incoming-class full-turn starts incur the stated distance. If the rational reference is ordinary, the one-cell closing repair is a distinct retained possibility. |
| Claimed independence of product, compensation, or detached histories | RESTRICT as printed | The text correctly avoids a new scalar budget and does not attach a PIN or history from another assigned piece. Exact product would imply its existing necessary compensation; it would not identify all joins. |
| Historical lead comparison in §§2 and 7 | RESTRICT at updated cutoff | ROOTENV/FL1 are inherited, and current UFLOSS now subsumes the nearest-root and repair consequences more strongly. Append the current attribution before publication as a new checkpoint. |

No mathematical statement receives DISPUTE in this snapshot. The restrictions above are essential scope and attribution conditions, not extra unprinted hypotheses.

## 3. Reference arithmetic and the exact first wrong exponent

The cyclic reference numerators are odd: the first summand is odd and all later summands have a positive power of two. They are three-units: only the final summand survives modulo three. The same statements hold at each cyclic phase. Since $D=2^n-3^u$ is coprime to six, every $q_j$ is an odd two-adic unit and a three-adic unit. Its recurrence therefore has exact native binary valuation $e_j$ even when it is not an ordinary integer.

For an ordinary odd $x_0$, $A=Dx_0-\rho_0$ is even. If $A\ne0$, $k=\nu_2(A)\ge1$. While the first $j$ exponents match,

```math
x_j-q_j=\frac{3^jA}{D2^{E_j}}.
```

The two terms in
$3x_j+1=(3q_j+1)+3(x_j-q_j)$ have valuations $e_j$ and $k-E_j$. Thus the step matches precisely while $k>E_{j+1}$.

At a strict crossing $E_j<k<E_{j+1}$, the second term has smaller valuation and the actual exponent is $k-E_j<e_j$. At equality $k=E_{j+1}$, dividing both terms by $2^{e_j}$ leaves two odd units whose sum is even. Multiplication by the odd common denominator makes this the ordinary parity calculation; positivity of $3x_j+1$ excludes zero. The actual exponent is strictly larger than $e_j$. This verifies both branches of FL.1, rather than replacing equality by an underrun.

Accordingly the first $j$ exponents all match exactly if and only if $E_j<k$. In particular one complete native turn requires $k>n$, equivalently $2^{n+1}\mid A$. Requiring only $2^n\mid A$ would be false at the equality crossing, so FL.2 has the necessary final bit.

If $A=0$, the ordinary root equals $q_0$. The rational native classes and recurrence inductively give ordinary positive odd successors and the periodic return. No least-period or primitive-cycle conclusion is needed. The text retains this branch correctly.

## 4. The cap interface and full-turn return

### 4.1 Cap propagation

The cyclic mechanical numerator at phase $j$ has exponents $m_{j+i}-m_j\in\{m_i,m_i+1\}$. Its value is at least $M$ and strictly below $2M$, because the $i=0$ term is unchanged and not doubled. This proves the mechanical bound used by CAP.1 independently of an ordinary realization.

The exponent identity
$e_j=m_{j+1}-m_j+L_j-L_{j+1}$ gives the printed normalized recurrence

```math
z_{j+1}
=\frac{3\widetilde q_j}{3\widetilde q_j+1}z_j
+\frac{1}{3\widetilde q_j+1}2^{-L_j}.
```

Both inputs are in $(0,1]$, so the invariant follows. At each repeated phase zero the height is zero and the mechanical reference returns to $M$. Therefore every prescribed state is below $U_j$ and every period start is at most $M$. The claim includes the weak endpoint $x_0=M$. Its actual-orbit reading is licensed only through the source of the first wrong exponent; the text explicitly stops that reading there.

### 4.2 Return size and the second-turn index

For a genuinely attained full turn,

```math
x_u=q_0+\frac{3^u}{2^n}(x_0-q_0),\qquad
\Delta=x_u-x_0=-\frac A{2^n}.
```

Since $x_0,q_0\in(0,M]$, their distance is strictly less than $M$, not merely at most $M$. The affine return stays in $(0,M]$, and

```math
|\Delta|<\frac D{2^n}M=\frac{\rho_{\mathrm m}}{2^n}=B_0.
```

Both attained endpoints are odd, so $\Delta\in2\mathbb Z$. The mechanical summand estimate is exact:

```math
\frac{3^{u-1-j}2^{m_j}}{2^n}
\le\frac13\,2^{-\eta(1-j/u)}<\frac13.
```

Thus $B_0<u/3$ for every allowed word, without an upper detuning or height ceiling.

For $\Delta\ne0$, put $p=\nu_2(\Delta)$. An explicit way to see the index reset is

```math
Dx_u-\rho_0=A+D\Delta=-3^u\Delta.
```

The new start's reference defect therefore has binary valuation exactly $p$. FL.1 gives its first wrong exponent at the one-based index
$h=\min\{j\ge1:E_j\ge p\}$. This is the printed RT.2 index, with exactly $h-1$ correct extra exponents. Positive exponents imply $E_p\ge p$, hence $h\le p$. Also

```math
2^p\le|\Delta|<B_0<u/3,
\qquad h\le p<\log_2(u/3).
```

This puts the loss inside the second turn and implies the integer ceiling bound
$h\le\lceil\log_2(u/3)\rceil-1$. For $u\le6$, nonzero even $\Delta$ would have size at least two, contradicting $|\Delta|<u/3\le2$. The closing-only conclusion in this range is correct.

The next-turn caps follow by applying CAP.1 to the licensed returned root. For a negative return, the lower-basin comparison really needs
$x_j>T+(3^j/2^{E_j})|\Delta|$ on the attained first-turn states being used. For a positive return the next matching states are larger. The text handles this directional distinction correctly.

### 4.3 Incoming precision belongs to the actual return

If the same root has $x_0\equiv q_0\pmod{3^a}$, then $3^a\mid A$ and, because $\Delta=-A/2^n$ is ordinary, $3^a\mid\Delta$. Its nonzero magnitude is at least $2^p3^a$, with $p\ge1$. Thus $3^a\ge u/6$ contradicts the strict return bound unless $\Delta=0$. The threshold includes equality correctly. The identical argument works for any stated odd divisor of this same return. A PIN from a different independently assigned coordinate cannot be substituted.

## 5. Nearest-root loss, all UF2 parameters and the floor conversion

Canonical legality and $u<n<2u$ force $e_0=1$. Since $D$ is a unit modulo $4\zeta$, the reference congruence defines an ordinary progression of step $4\zeta$. Its greatest member strictly below $q_0$ exists and obeys
$0<a=q_0-a_0\le4\zeta$. If $q_0$ is ordinary, the upper equality is attained; it must not be replaced by a strict inequality.

The value hypothesis gives $a_0>\kappa-4\zeta>T$. The native modulo-four class fixes its first exponent at one. The nonzero integer defect $A_0=-Da$ is divisible by $\zeta$, so

```math
2^k\zeta\le |A_0|=Da\le4D\zeta.
```

Cancellation yields $k\le\log_2D+2$, and $2^n/D=3\kappa+1$ yields NR.2. Its strict positive lower bound follows from $\kappa>4\zeta\ge4$. Thus $k<n$ and the wrong exponent really occurs in the first turn.

For the basin assertion, the exact ratio recurrence has fixed point one and takes any ratio in $(0,1)$ toward one. Consequently

```math
x_j\ge (1-a/q_0)q_j
>(1-a/q_0)\kappa
>\kappa-a\ge\kappa-4\zeta>T.
```

At all those phases $x_j<q_j<U_j$. These are the actual matching states, including the source of the failing edge. This proves that a wrong outgoing exponent is the first failure among the three named forward gates. It does not prove any new attachment of independently reconstructed past histories. When $K=0$, the root need not be a three-unit; the text limits that extra assertion to $K\ge1$.

Direct reading of ORCA15/02 §5 confirms the required transfer: its initial modulus is $\zeta2^{e_0+1}=4\zeta$, its $a_0$ is exactly this greatest strictly lower member, and both the moment correction and the entire parameter direction fix coordinate zero. Its V3 threshold is stronger than $\kappa>T+4\zeta$. Therefore every stated UF2 integer parameter on a fixed word/depth class has this same actual starting orbit and first-loss index. The theorem neither equates that orbit with all assigned coordinates nor supplies integer exact product.

For $0<\eta<1/u$, strict convexity on $[0,1]$ gives $2^\eta-1<\eta<1/u$, hence $\kappa>u/3$ and NR.4 follows strictly.

For completeness, the exact floor proof of NR.5 is as follows. Put

```math
L=\log_2(u+1)-2,\qquad
R=\max\{0,\lfloor L/E\rfloor\}.
```

When $R=0$, the first-turn conclusion already gives $h_0\le u=u-R$. When $R\ge1$, suppose $h_0\ge u-R+1$. The first wrong exponent has source $h_0-1$, so $E_{h_0-1}<k$ and

```math
n-k<n-E_{h_0-1}
\le E(u-h_0+1)\le ER\le L,
```

contradicting NR.4. Thus $h_0\le u-R$. There are at least $R$ transitions strictly after that failing transition in the original word, or at most $u-R-1$ initial correct transitions. The manuscript's stated index is correct; it has not confused the source index, the failing transition, and the number of subsequent transitions. The equality case $ER=L$ is also contradicted by the strict bound, so no additional ceiling correction is required.

## 6. Root repair and its target-containing closing branch

A same-incoming-class full native turn from $y$ makes $Dy-\rho_0$ divisible by both $2^{n+1}$ and $\zeta$. In the nonzero branch, these coprime moduli give

```math
|y-q_0|\ge2\zeta(3\kappa+1).
```

Subtracting the at-most-$4\zeta$ distance between $q_0$ and $a_0$ gives RR.2 exactly. Both roots also have the same initial native exponent one, so the modulo-four condition combines with the incoming class to put them in one progression of step $4\zeta$. Division by that step and integer rounding gives
$\lceil(3\kappa-1)/2\rceil$ cells, as stated.

The nonzero assumption is essential. If $q_0$ is an ordinary integer, it lies in the same progression, its predecessor is exactly $a_0=q_0-4\zeta$, and moving up one cell reaches the actual periodic reference. The printed hypotheses make that predecessor positive. No argument here proves the ordinary reference exists, but no target-containing conclusion may omit it when it does. The manuscript preserves it explicitly and does not charge it the nonclosing lower bound.

The final combination with RT.4 is correct when the repaired root itself satisfies $0<y\le M$. Moving a root changes its admissions and its other assignment predicates; none is inherited from the former UF2 vector. The text makes that caveat mathematically, rather than silently treating a numerical replacement as an attained repaired family.

## 7. Hand calibration: all edges, canonicality and the root bound

Each next state is odd. The following hand multiplication identities therefore verify both the claimed edge and its exact binary exponent. $E_{j+1}$ is the cumulative exponent sum after the edge and $L_{j+1}=\lfloor59(j+1)/37\rfloor-E_{j+1}$.

| $j$ | Exact edge identity $3x_j+1=2^{e_j}x_{j+1}$ | $E_{j+1}$ | $L_{j+1}$ |
| --- | --- | --- | --- |
| 0 | $82=2\cdot41$ | 1 | 0 |
| 1 | $124=4\cdot31$ | 3 | 0 |
| 2 | $94=2\cdot47$ | 4 | 0 |
| 3 | $142=2\cdot71$ | 5 | 1 |
| 4 | $214=2\cdot107$ | 6 | 1 |
| 5 | $322=2\cdot161$ | 7 | 2 |
| 6 | $484=4\cdot121$ | 9 | 2 |
| 7 | $364=4\cdot91$ | 11 | 1 |
| 8 | $274=2\cdot137$ | 12 | 2 |
| 9 | $412=4\cdot103$ | 14 | 1 |
| 10 | $310=2\cdot155$ | 15 | 2 |
| 11 | $466=2\cdot233$ | 16 | 3 |
| 12 | $700=4\cdot175$ | 18 | 2 |
| 13 | $526=2\cdot263$ | 19 | 3 |
| 14 | $790=2\cdot395$ | 20 | 3 |
| 15 | $1186=2\cdot593$ | 21 | 4 |
| 16 | $1780=4\cdot445$ | 23 | 4 |
| 17 | $1336=8\cdot167$ | 26 | 2 |
| 18 | $502=2\cdot251$ | 27 | 3 |
| 19 | $754=2\cdot377$ | 28 | 3 |
| 20 | $1132=4\cdot283$ | 30 | 3 |
| 21 | $850=2\cdot425$ | 31 | 4 |
| 22 | $1276=4\cdot319$ | 33 | 3 |
| 23 | $958=2\cdot479$ | 34 | 4 |
| 24 | $1438=2\cdot719$ | 35 | 4 |
| 25 | $2158=2\cdot1079$ | 36 | 5 |
| 26 | $3238=2\cdot1619$ | 37 | 6 |
| 27 | $4858=2\cdot2429$ | 38 | 6 |
| 28 | $7288=8\cdot911$ | 41 | 5 |
| 29 | $2734=2\cdot1367$ | 42 | 5 |
| 30 | $4102=2\cdot2051$ | 43 | 6 |
| 31 | $6154=2\cdot3077$ | 44 | 7 |
| 32 | $9232=16\cdot577$ | 48 | 4 |
| 33 | $1732=4\cdot433$ | 50 | 4 |
| 34 | $1300=4\cdot325$ | 52 | 3 |
| 35 | $976=16\cdot61$ | 56 | 1 |
| 36 | $184=8\cdot23$ | 59 | 0 |

Together with $E_0=L_0=0$, the nonnegative last column proves every canonical prefix inequality. There are 37 edges and the final exponent sum is 59.

For the analytic detuning bound put $t=3^{12}/2^{19}$. The printed inequalities follow from the ordinary integer comparisons

```math
80\cdot531441>81\cdot524288,\qquad
20\cdot531441<21\cdot524288.
```

Because $2^{59}/3^{37}=(4/3)t^{-3}$, the upper bound $t<21/20$ makes this ratio larger than $32000/27783>1$. For the other direction,
$(81/80)^3>(1+3/80)=83/80$, so $t>81/80$ gives
$2^{59}/3^{37}<320/249$. Hence $0<2^\eta-1<71/249$, exactly as used.

The mechanical formula is

```math
M=\frac1{3(2^\eta-1)}
\sum_{j<37}2^{j\eta/37-\{59j/37\}}.
```

Since $\gcd(59,37)=1$, the fractional parts permute $j/37$. Dropping the factors $2^{j\eta/37}\ge1$, strictly for every $j>0$, and summing the geometric series gives

```math
M>\frac1{6(1-2^{-1/37})(2^\eta-1)}
>\frac{37\cdot249}{6(\log2)71}
>\frac{15355}{497}>27.
```

The middle step uses $1-e^{-v}<v$; the next uses $\log2<7/10$. For example the latter follows already from
$e^{7/10}>1+7/10+(7/10)^2/2+(7/10)^3/6>2$.
Thus $27$ satisfies the strong root premise. The actual return is $\Delta=-4$, so $p=2$; $E_1=1<2\le E_2=3$ gives $h=2$. The second turn has $23\mapsto35$ with exponent one, followed by $3\cdot35+1=106$ of valuation one instead of the prescribed two. This exactly matches RT.2. No high-basin claim is supported by this small example.

## 8. Direct source comparison and required current uptake

The following exact sources were read directly for this review or its retained arithmetic intake:

| Source | Exact Git blob | Relevant scope |
| --- | --- | --- |
| ORCA15/02 | `851bcb2023128eed9896c7ede5bde81fd57f2e26` | §5 UF2, especially V1–V3 and the unchanged coordinate zero in V9. |
| Current OTTER15B/01 | `fd565f5de658cdf20504d0b5ba5b7b3d78da8607` | ROOTENV, FL1, UFLOSS §§4.1–4.6, and checkpoint 2's independent-review dispositions. Read at the parent's reported head `536ab70d2a91839d187fd0ae0d14cd146d046641`. |
| Resonant transfer | `3098f1581e523c0c783ac5eac01143a629dcfd70` | RT-R14's exact binary valuation and $u_0/3$ carry-to-logarithmic-divergence mechanism on bounded-height legal constant-seam blocks. |
| Green-envelope shadowing | `eef48d6d5f3ccf8a2d609fd66b417a17da36a375` | GES-R6's decoded-parent/legal-child drift, including the strict high-corner return in $(0,1)$ and consequent actual departure. |
| Tractable row atlas, head closure | `918fb722c083ff3e4a97d4611a336587408fc020` | TRA-S113 proof step 3: binary valuation of an odd-denominator rational difference is the exact parity mismatch time. |
| AOP integrality | `7726e50008a7e30f054a41757f4dc0953fee2a10` | Native cylinder/fibers and the existing product/compensation resources; these are not newly independent here. |
| IAHS | `d145e31d753c730af493dec72ab7d0a69198e6a2` | R6's stronger compensated/distinct/native/partial-history conjunction and R7's existing curvature/native-size resources; no transfer from those vectors into UF2 is assumed. |

The historical comparisons with TRA-S113, RT-R14 and GES-R6 are accurate in their stated domains. RT concerns one actual full turn and its own second turn, rather than importing the older bounded-height constant-seam architecture. That is a useful reformulation/application of the same mechanical-size and binary-precision mechanism; it is not an independent carry budget.

At the new lead cutoff, however, UFLOSS is the strongest direct comparison for the nearest-root and repair claims. With $g=\gcd(D,\rho_0)$ and $d_{\rm rat}=D/g$, its nearest-root conclusion is

```math
k\le2+\lfloor\log_2d_{\rm rat}\rfloor.
```

This contains the present unreduced bound and strengthens it by denominator cancellation. In real-log form it gives

```math
n-k\ge\log_2(3\kappa+1)+\log_2g-2.
```

The same source's nonclosing full-turn displacement bound includes $g$:

```math
|y-q_0|\ge2g\zeta(3\kappa+1),\qquad
|y-a_0|\ge[2g(3\kappa+1)-4]\zeta.
```

Its licensed full-root PIN threshold is $g\zeta\ge u/6$, compared with the present sufficient $\zeta\ge u/6$. These refinements follow because $g$ divides every defect and is coprime to six. They preserve the ordinary reference branch and do not create a new product obstruction. The lead also gives the same actual-basin and fixed-UF2-root transfer, plus the compatible incoming-history interpretation.

Therefore §§2 and 7 of the reviewed checkpoint must be read as a historical development record, with an explicit new uptake superseding any implication that NR/RR or the PIN threshold remains a separate new HERON consequence. The parent has acknowledged this source change. An attribution append can preserve the reviewed proof bytes while recording the stronger source and the correct disposition.

## 9. Publication guidance and remaining target question

The mathematical statements reviewed here may be retained with this independent acceptance and their exact hypotheses. No repair to the equations is required by this review. A source-uptake appendix is required to reflect the current lead, and any new mathematical assembly beyond the reviewed snapshot requires its own scoped check.

The surviving target branch is still $x_0=q_0$ ordinary, with its actual periodic itinerary. The nearest-lower-root choice is a property of UF2's construction and is not necessary for a genuine target. Likewise an attained nonclosing first turn is a premise of RT, not a property derived from product, moment or false joins. An exact integer product point on an independently assigned family would strengthen that family's scalar gates and entail the existing compensation inequalities, but would not by itself make its pieces one actual continuation. Nothing in this receipt supplies an outside history for the separate polynomial constructions or proves a generic cycle exclusion.

## 10. Independent delta review of the published §7.1 uptake

The parent subsequently published the actual checkpoint through §7.1 at commit
`d92ba0a22f9d04383726fbe2fef45e54a9a68e77`. I read the complete added section from the current local file, verified its total size of **25,807 bytes** and SHA-256
`f6796db3967043fe069231e0cee39c87f0437c781c7b38e890630cd012129eaa`,
and separately verified that its first 23,295 bytes retain the exact original snapshot digest in §1.

**Delta disposition: ACCEPT. Current assembled §§2–7.1: ACCEPT within their printed scopes, with the mathematical claims explicitly absorbed where the uptake says so.** The §7.1 attribution resolves this receipt's historical source-uptake restriction. It does not promote an inherited formula to a new resource.

The reduced-denominator algebra checks directly. Since $g=\gcd(D,\rho_0)$ divides every $Dx-\rho_0$ and is coprime to six, its division does not alter the binary valuation. For the same nearest-root class as NR, $\zeta$ also divides the defect, with $\gcd(g,\zeta)=1$. Hence

```math
2^kg\zeta\le |A_0|=Da\le4D\zeta,
\qquad
n-k\ge\log_2\bigl(g(3\kappa+1)\bigr)-2.
```

For a nonclosing full native turn in the same incoming class, $g$, $\zeta$ and $2^{n+1}$ divide the defect jointly. This proves the two sharpened root-distance inequalities in §7.1. The condition $y\ne q_0$ is printed with those inequalities and is essential; the one-cell ordinary closing alternative remains intact.

For an ordinary attained return, $\Delta=-A/2^n$ is divisible by $g$, and by $\zeta$ when the same root has the incoming congruence from RT.3/§6. Their product is odd, so

```math
2^{\nu_2(\Delta)}g\zeta\le|\Delta|<u/3
```

gives $\zeta<u/(6g)$ on the nonzero branch. Equality at the closing threshold is excluded by the strict upper bound. The $\zeta$ factor here retains the existing same-root incoming-class hypothesis; $g$ alone is unconditional. This is the context of the section's refinement and not a conclusion for arbitrary roots without that PIN.

The source disposition also matches the directly read current OTTER15B/01 blob. UFLOSS already supplies the nearest-root first-turn loss, actual basin comparison, fixed-root UF2 consequence and reduced-denominator root replacement budget. Calling NR/RR concurrent weaker presentations is correct. ROOTENV and FL1 remain inherited; RT.2 is an explicit next-turn consequence of their common budget rather than a separate exclusion.

The description of MX1/RTD1 agrees with the current lead's exact source: its adopted IAHS-R6 assignment preserves the stated ordinary-source distinctness, partial incoming precision, exact moment, R53 compensation, physical/root/basin margins and many true joins; its actual canonical root can have a chosen growing first-loss phase; exact product is deliberately kept nonzero. This review accepts the accuracy of that source comparison, not an independent re-review of the entire separate MX1/RTD1 construction.

The current assembly consequently has an independent noncoauthor acceptance for its actual-return, nearest-root and repair mathematics, plus an accepted strongest-source uptake. It still does not supply a target exclusion, an integer exact-product point on UF2, or an actual outside-history realization of the polynomial branch.
