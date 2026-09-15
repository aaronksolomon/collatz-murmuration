# Affordable Heads: Theory Follow-On

Date: 2026-09-10. Follow-on to **Canonical repair inside the carry fiber**.
The needed definitions and subsequent updates are below; no repository access
or additional attachment is required. Proved imports and finite supporting
outcomes are separated.

Please pursue the strongest next hard theorem suggested by this material,
toward exclusion or a precisely scoped method limit. Do not assume the observed
head family is complete, or that its classification is the best architecture.
The broader program retains zero-selective geometry, endpoint-independent
severity, target-preserving descent, decision versus reconstruction, and
cross-root/global arithmetic. This family is a laboratory, not a normal form
for hypothetical cycles. Our “near-worst” heuristic expects small compensations
to move the binding constraint; genuine simplification and late exceptions
must remain live alternatives.

## 1. Exact Local Model

Words concatenate in temporal order. For a binary word $H$ of length $N$,
weight $U$, and zero-based one positions $p_i(H)$, define

```math
\rho(H)=\sum_{i=0}^{U-1}3^{U-1-i}2^{p_i(H)},\qquad
T_H(y)=\frac{3^Uy+\rho(H)}{2^N},\qquad
\operatorname{Need}_H(x)=\max\bigl(0,\max_i\{p_i(H)-xi\}\bigr).
```

Empty-weight demand is zero. Actual integer dynamics use $T_0(y)=y/2$
for even $y$ and $T_1(y)=(3y+1)/2$ for odd $y$; an affine evaluation alone
does not establish parity compatibility. Write $H\prec_{\mathrm{in}}H'$
for equal composition with every $p_i(H)\le p_i(H')$ and some strict.
Excursions are the connected intervals of positive prefix-weight difference
$|H_{[0,t)}|_1-|H'_{[0,t)}|_1$.

Here $k\in\mathbb Z_{\ge2}$ is a head rank,
$s\in\mathbb Z_{\ge0}$ is locally ternary surplus, and
$x\in(\lambda_3,2)$ is a formal slope, $\lambda_3=\log_2 3$:

```math
\begin{gathered}
H_k^-=(101)^k1001100,\quad N_0=3k+7,\quad U_0=2k+3,\quad
\rho(H_k^-)=189\,9^k-140\,8^k,\\
W=H_k^-1^m0^\ell,\qquad
|H_{\mathrm{tail},m}|_1=m,\quad
\rho(H_{\mathrm{tail},m})=7\cdot3^m-2^{m-3},\quad m\in\mathbb Z_{\ge4}.
\end{gathered}
```

An admitted tail ends in one; its numerator and weight determine it uniquely.
Write $t_m=|H_{\mathrm{tail},m}|$, $\ell_0=t_m+3-m$, and require
$\ell\in\mathbb Z_{\ge\ell_0}$. The four supplied tails have
$(m,t_m)=(5,10),(14,23),(15,24),(146,223)$; the first is $1000110101$.
For a length-$N_0+3$, weight-$U_0$ head $P$, set
$W(P)=PH_{\mathrm{tail},m}0^{\ell-\ell_0}$.

**Proved complete fixed-carry reduction (TRA-S74).**

```math
\begin{gathered}
\operatorname{HeadTarget}_k=189\,9^k-7180\,8^k,\\
\mathscr H_{k,s}=\{P:|P|=N_0+3,\ |P|_1=U_0,\quad
p_i(P)\ge p_i(H_k^-),\quad
\rho(P)\equiv\operatorname{HeadTarget}_k\pmod{3^{U_0+s}}\},\\
P\in\mathscr H_{k,s}\iff
\bigl(W\prec_{\mathrm{in}}W(P),\quad
\rho(W(P))\equiv\rho(W)\pmod{3^{U_0+m+s}}\bigr),\\
c=\operatorname{Gap}(P):=
\frac{\rho(P)-\operatorname{HeadTarget}_k}{3^{U_0}}
\in3^s\mathbb Z_{>0},\qquad
\rho(W(P))-\rho(W)=c\,3^{U_0+m}.
\end{gathered}
```

This class releases **all** head positions, but fixes room three and carry
55; it is not the whole incoming cone. Each numerator specifies at most
one head. The target also gives $T_P(-(c+7))=-1795/256$, an affine
identity whose compatible integer prefix has not yet been characterized.

## 2. New Proved Cost And Scaling Connectors

**Exact costs (TRA-S75).** For the supplied tail and any $P\in\mathscr H_{k,s}$,
define its least geometric padding and the combined comparison floor by

```math
\begin{aligned}
\ell_{\mathrm{tail}}&=\lceil(x-1)m+3+
\operatorname{Need}_{H_{\mathrm{tail},m}}(x)\rceil\ge\ell_0+1,\\
\ell_P&=\max\{\ell_{\mathrm{tail}},
\lceil x(U_0+m)-N_0-m+\operatorname{Need}_P(x)\rceil\},\\
\ell_W&=\max\{\ell_0,\lceil x(U_0+m)-N_0-m+
\max(2-x,3k+7-(2k+3)x)\rceil\},\\
\ell_{\mathrm{floor}}&=\max(\ell_W,\ell_{\mathrm{tail}}),\qquad
\ell_{\mathrm{best}}=\min_{P\in\mathscr H_{k,s}}\ell_P,
\quad\min\varnothing=+\infty.
\end{aligned}
```

Thus $\ell_{\mathrm{best}}\ge\ell_{\mathrm{floor}}$. Subtracting only
$\ell_W$ would count the already proved tail penalty as head rigidity.

**Rank extension (TRA-S76).** If $P=A1001101111\in\mathscr H_{k_0,s}$,
then $|A|=3k_0$, $|A|_1=2k_0-4$ and
$P_j=A(101)^j1001101111\in\mathscr H_{k_0+j,s}$ for every $j\ge0$,
with the same gap and excursion count; $j$ is a nonnegative integer
extension count in this paragraph. For $j\ge1$,

```math
\operatorname{Need}_{P_j}(x)=\max\{
\operatorname{Need}_A(x),\ 3k_0+2-(2k_0-3)x,\quad
3(k_0+j)+3-(2(k_0+j)-3)x\}.
```

The last term is redundant for $j\ge6$. For any declared finite nonempty
such repertoire at a common rank, one fixed admitted tail, and reduced
$x=a/b$ with positive integers $a,b$, each excess
$\ell_{P_j}-\ell_{\mathrm{floor}}$, the minimizing
labels, and minimum excursion count among minimizers are eventually periodic
with period dividing $b/\gcd(2a-3b,b)$ (TRA-S78). This is **template**
periodicity, not completeness or monotonicity of the full class.

**Affordable enumeration bound (TRA-S77).** At budget $B\ge0$, require
$\operatorname{Need}_P(x)\le B$. Put
$b_i=\min(k+7+i,\lfloor B+xi\rfloor)$. If any $b_i<p_i(H_k^-)$,
the class is empty; otherwise its exact pre-residue maximum numerator is
$\sum_i3^{U_0-1-i}2^{b_i}$. Exhausting the corresponding target progression
and checking order/budget needs at most

```math
1+\left\lfloor\frac{2^B}{3^{s+1}}
\sum_{i=0}^{U_0-1}(2^x/3)^i\right\rfloor
```

candidates. For bounded $B$ and $0\le x-\lambda_3\le C/U_0$ with fixed
$C\ge0$, this is $O(U_0/3^s+1)$, an upper bound for this budgeted class only.

## 3. Exact Finite Supporting Outcomes

**Full heads:** all $2\le k\le12$, $0\le s\le6$. Counts, ordered by $k$:

```math
\begin{array}{c|l}
s&(|\mathscr H_{k,s}|)_{k=2}^{12}\\\hline
0&(20,31,31,28,26,22,22,21,21,21,21)\\
1&(7,12,10,9,9,7,8,8,8,8,8)\\
2&(3,1,3,3,3,2,2,2,2,2,2)\\
3,4&(0,0,1,0,0,0,0,0,0,0,0)\\
5,6&(0,0,0,0,0,0,0,0,0,0,0).
\end{array}
```

For all four supplied tails and
$x\in\{65/41,485/306,8/5,13/8,5/3,7/4,19/10\}$, 980 of 2156
cost cases are nonempty: 281 attain the combined floor; 699 have excess
one through five. The unique surplus-three/four head is
$k=4$, $P=0010110010000011101111$, $c=405=5\cdot3^4$, one excursion.
It does not have the extension connector. Thus higher-precision absence
in the earlier restricted-position probe did not extend to full heads.

**Affordable scale:**
$K=\{2,\ldots,64\}\cup\{72,80,\ldots,128\}$,
$x\in\{65/41,485/306\}$, $m=5$, $s=0,\ldots,4$; enumerate every
$P\in\mathscr H_{k,s}$ with $\ell_P\le\ell_{\mathrm{floor}}+6$.
Of 710 surplus cases, 430 have an exact minimum within the cap (88 at
the floor); 280 mean **cost greater than six or empty full class**.
For every tested $k\ge9$ at both slopes, all affordable heads are
extensions of rank-nine seeds, with exactly these surplus-zero gaps:

```math
\mathcal G_*=\{231,259,291,316,317,327,328,355,364,365,367,
369,375,392,399,401,409,420,421,425,441\}.
```

Their capped counts at surplus zero through four are $(21,8,2,0,0)$;
there are no outsiders in these 128 rank/slope domains. Each seed is
uniquely specified by $k=9$ and its gap. At $k=128$, exact minimum
excesses at surplus zero, one and two are $(5,5,6)$ for both slopes;
minimum excursion counts among minimizers are respectively $(6,6,1)$
and $(5,6,1)$. Cheap geometric cost need not mean a one/two-excursion repair.

These are complete declared arithmetic domains, not physical row populations.
Rank $k$ is not row length $n$, and fixed rational slopes do not supply
unbounded coprime row families. No all-rank stabilization is established.

## 4. Physical Connector And Hard Theory Request

For transfer, take an integer row $n=u+z$, $0<z<u$, $\gcd(n,u)=1$,
$D=2^n-3^u>1$,
$x=n/u$. The target is $D\mid\rho(w)$ on canonical row words, whose
prefixes satisfy $n|w_{[0,t)}|_1-ut\ge0$.
Write $w=QH$, $|H|=N$, $|H|_1=U$, $q=|Q|=n-N>0$.
Given a canonical prefix $Q$ of weight $u-U$, canonical admission is
exactly $\operatorname{Need}_H(x)\le N-xU$.

For $H=W$, $N=N_0+m+\ell$, $U=U_0+m$, actual positive hidden histories
ending at $x_*$ are parametrized by positive integers $j,b$ with

```math
\begin{gathered}
3^{2k+2}j-2^{m+5}b=1,\quad
v_{\mathrm{in}}=2^{3k+2}j-7,\quad
x_*=(3^{m+1}b-1)/2^\ell\in\mathbb Z_{>0},\\
\max(\text{hidden states})=
\max(6\cdot9^k j-10,\ 3^{m+1}b-1),\quad
V=\left\lfloor\frac{2^{n-u}(3^u-2^u)}D\right\rfloor.
\end{gathered}
```

Require all hidden and actual $Q$ states in $[1,V]$; $Q$ is the first
$q$ actual parity bits from $x_*$. Require $|Q|_1=u-U$ and that $Q$
contain its first-critical prefix: the shortest prefix whose length plus
weight is at least $u+n-\log_2D$. If its weight is $A$, surplus means
$s=|Q|_1-A$, with the component-exit compatibility
$T_Q(x_*)\equiv v_{\mathrm{in}}\pmod{3^s}$. Canonicality forces
$\ell=\nu_2(3^{m+1}b-1)$: padding is not freely adjustable on one
integer history. Integral padding cuts are initial-zero rotations, with
unchanged component weight and combined window test. At fixed surplus zero
or one, an unbounded sequence satisfying these joint windows necessarily
has $\ell=\Omega(n)$ (TRA-S66/S70).

Compatible incoming replacements inherit positive integer prehistories and
upper windows, but canonical admission and the original retained
observation/prior are additional obligations. The closing condition remains

```math
\operatorname{PreIn}_H(x_*):=\frac{2^Nx_*-\rho(H)}{3^U},\qquad
\rho(QH)-Dx_*=2^q3^U\bigl(T_Q(x_*)-\operatorname{PreIn}_H(x_*)\bigr).
```

A repair shifts the hidden entrance by $-c$; this alone does not preserve zero.
Failed repair does not exclude its baseline. Moreover, carry 55 has no tail
at $m\in5+192\mathbb Z_{\ge1}$; head redesign cannot repair that branch. These
computations supply no physically admitted baseline or zero-witness coverage.

Please choose and attempt the most consequential next theorem; the following
are questions, not a prescribed proof route:

1. Can the **complete affordable class** be controlled uniformly, or must
   late outsiders/new connectors appear? Specify the rank, slope, surplus
   and budget regime. A sharp candidate is the 21-seed description for
   every $k\ge9$, $m=5$, the two tested slopes and excess at most six;
   a more informative near-$\lambda_3$ regime is equally welcome.
   A deletion converse would need both forced terminal structure and
   predecessor affordability; algebraic extension alone supplies neither.
   The affine negative-state identity may offer another description.
2. Where does such arithmetic control meet actual admission? Can a cost or
   supply law couple to the odd-cut valuation, critical component and window
   constraints to prove family incompatibility, or exhibit a parameterized
   admitted hard family? Keep realization separate from the further theorem
   that every hypothetical zero must enter a controlled class. Any use of a
   retained prior must specify it and preserve the full observation transcript.
3. If these routes fail, identify a structural counterfamily or a stronger
   representation/interface with a precise remaining debt, rather than another
   isolated repair. Prime $D$ remains an allowed hard case, without assuming
   infinitely many such determinants. Neither this fixed carry nor a finite
   template obstruction licenses an all-method intractability conclusion.

Prefer proved statements or explicit conditional lemmas with derivations and
sharp nonimplications. For any unresolved claim, give its adverse branch and
the exact next mathematical discriminator. If computation could distinguish
them, specify one small falsifiable predicate and its necessary controls; a
larger census alone is not the requested advance. A different unifying
structure is welcome if it changes one of these obligations.
