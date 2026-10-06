# Seam-separated target branches and binary run exclusion

Date: 2026-10-05. Status: reviewed analytic results, CRF-R64–CRF-R65.
This file follows the [results standard](../../../../results-file-standard.md).
It extends [CRF-R55–R63](CRF-integrality-results.md), after the independent
[KITE10/37](../../../coordination/rounds/cr11/2026-10-05-cr11-KITE10-37-rev.md)
and [BISON10/27](../../../coordination/rounds/cr11/2026-10-05-cr11-BISON10-27-rev.md)
audits resolved the corresponding PACG1/03 holds.

## Common Result Context

Let a least-period positive integer odd-state cycle have exponent word
$e_i\in\mathbb Z_{\ge1}$, length $u$, total exponent $n$,
$z=n-u$, $D=2^n-3^u>0$, $0<z<u$ and
$\Lambda=2^n/3^u=1+\delta$. A canonical maximum-walk rooting has
$E_j=\lfloor jn/u\rfloor-L_j$, $L_j\ge0$, $L_0=L_u=0$,
$g_j=e_j-1=\alpha_j+L_j-L_{j+1}$,
$\alpha_j=\lfloor(j+1)z/u\rfloor-\lfloor jz/u\rfloor$.
Thus $g_0=L_1=0$, $G=g_{u-1}=1+L_{u-1}\ge1$.

Write $x_0=\rho/D$, $d=2^{G+1}$, and let $M=\rho_{\rm mech}/D$ with
$\rho_{\rm mech}=\sum_{j<u}2^{\lfloor jn/u\rfloor}3^{u-1-j}$.
The exact seam-subtracted mass from CRF-R58 is

```math
Z=3\left[\rho-3^u-\frac{2^n}{d-3}\right].
\tag{CRF-SR.1}
```

CC-R11 is the imported determinant bound and TRA-S140 supplies the reviewed
uniform factor-uniqueness horizon. Numerical onset/floor premises are stated
separately below, not imposed on arbitrary rational words.

## CRF-R64 — Nonactive minimum-root branch and two-valued activation

**Status: Proved conditional. Bound Result.** If all odd states exceed an
independently licensed $K>1$, then $Z\le0$ implies

```math
\delta x_0\le1+\frac\Lambda{d-3},\qquad
0<\delta<\frac{d-2}{(d-3)K-1}\le\frac2{K-1},
\tag{CRF-R64.1}
```

```math
\frac{x_0}{M}<\frac6u\left(1+\frac\Lambda{d-3}\right),\qquad
\sum_{j<u}2^{-L_j}<6\left(1+\frac\Lambda{d-3}\right),\qquad
\#\{j:L_j\le H\}<6\,2^H\left(1+\frac\Lambda{d-3}\right).
\tag{CRF-R64.2}
```

On this nonactive branch the canonical root is the unique numerical minimum:

```math
X_t\ge x_0+2\quad(1\le t<u).
\tag{CRF-R64.3}
```

For the retained floor $K=2^{71}$, the constants in CRF-R64.2 are below 13.
At most one distinct canonical root phase of a least-period cycle can be
nonactive; this does not give additive resources across rootings.

If additionally $K=2^{71}$, $u\ge16384$ and the exponent alphabet has exactly two values,
then

```math
Z>0.
\tag{CRF-R64.4}
```

This excludes the nonactive sign branch of two-valued targets, not the cycles.
The resulting positive nonseam event from CRF-R58 need not be logarithmically
low: its guaranteed normalized positive margin may be exponentially small.

**Proof of the nonactive branch.** Divide $Z\le0$ by $3^{u+1}$ and use
$\rho=3^u\delta x_0$. Rearrangement gives
$\delta[(d-3)x_0-1]\le d-2$; the function
$(t+1)/(tK-1)$ decreases for $t\ge1$, proving CRF-R64.1.
Every mechanical numerator summand exceeds $3^{u-1}/2$, so
$M>u/(6\delta)$, proving the first bound in CRF-R64.2.
Termwise $2^{E_j}/3^j>2^{-L_j}/2$, giving
$\sum2^{-L_j}<6\rho/3^u=6\delta x_0$ and the occupation bound.
For noninitial $t$, the positive prefix numerator and canonical legality give
$X_t>\Lambda^{-t/u}x_0>x_0/\Lambda$. Therefore

```math
x_0-X_t<\delta x_0/\Lambda
 \le1/\Lambda+1/(d-3)<2.
\tag{CRF-R64.5}
```

Distinct odd-integer spacing proves CRF-R64.3. Without least period only the
weak minimum assertion follows. The constants below 13 use
$\delta<2/(2^{71}-1)$ and $d\ge4$. Two distinct nonactive canonical root
phases would be two distinct unique minima, impossible.

**Proof of two-valued activation.** Since $1<n/u<2$, a two-valued positive
exponent alphabet is $\{1,h+1\}$ for $h\ge1$; let $a$ count its zero gaps
and $b$ its gaps $h$, so $u=a+b$, $z=hb$.
Put $R=2/3$, $S=2^{h+1}/3$, and
$F(g)=\sum_{j<u}2^{E_j}/3^j=3\rho/3^u$.
For an adjacent exchange $h0\to0h$, only one term changes and the decrease
is $(S-R)w$, where the preceding weight $w\ge R^{a-1}$.
If $I$ counts $h$-before-zero inversions in this canonical linear cut,
sorting to $0^ah^b$ gives

```math
F(g)-F(0^ah^b)\ge I(2^{h+1}-2)R^a/2,\qquad
F(0^ah^b)=3+\Lambda/(S-1)-[3+1/(S-1)]R^a.
\tag{CRF-R64.6}
```

The nonactive sign is $F(g)\le3+\Lambda/(S-1)$, so
$I\le6/(2^{h+1}-3)\le6$. If the initial zero run has length $p_0$,
$I\ge a-p_0$ implies $p_0\ge a-6$.
The exact integer closure product and basin floor give
$2^{n/u}<3+2^{-71}<2^{8/5}$, hence $z<3u/5$ and $a>2u/5$.
By TRA-S140 every cyclic factor of length

```math
k_0=\lfloor\log_3(3/2)u+13.3\log_3n+\log_3(1000/3)\rfloor+1
\tag{CRF-R64.7}
```

is unique. Since $\log_3(3/2)<3/8$, $n<2u$ and
$u/40>13.3\log_2(2u)+14$ for $u\ge16384$, one has $a-6>k_0$.
The long initial zero run would repeat the length-$k_0$ zero factor at starts
zero and one, contradiction. Intermediate sorting words need not be legal;
no target theorem is applied to them. $\square$

The active branch and nonactive inequalities concern opposite signs of one
identity, not independent costs. The surviving nonactive target must use at
least three exponent values and obey the same-root minimum/occupation bounds.
Provenance: OTTR10/33–35 SA/MIN/INV, independently accepted by KITE10/37.

## CRF-R65 — Binary integer targets require fourteen alternating cyclic runs

**Status: Proved conditional. Bound Result.** Assume $e_i\in\{1,2\}$,
$u\ge10^6$, full integer admissibility and CC-R11's determinant bound.
Let $w$ count ones, $z$ count twos and let $r$ be the common number of maximal
cyclic runs of either symbol. Then

```math
r\ge7,
\qquad\text{the cyclic exponent word has at least fourteen alternating runs.}
\tag{CRF-R65.1}
```

This is one run-bootstrap theorem; its ten-/twelve-run intermediate bounds
are not separately chargeable resources. The imported nontrivial period floor
makes the stated onset automatic on the repository's admitted target domain.

**1. Exact remainders and run caps.** For a binary prefix $V$ of length $m$
and exponent sum $N$, define
$R(V)=\rho_V-2^N+2\,3^m$ and
$S(V)=2\rho_V+2^{N+1}-3^m$.
Their normalized recurrences, starting at one for the empty prefix, are

```math
R(V2)/2^{N+2}=(3/4)R(V)/2^N,\quad
R(V1)/2^{N+1}=1+(3/2)R(V)/2^N,
\tag{CRF-R65.2}
```

```math
S(V1)/2^{N+1}=(3/2)S(V)/2^N,\quad
S(V2)/2^{N+2}=1+(3/4)S(V)/2^N.
\tag{CRF-R65.3}
```

Exchanging adjacent $12$ to $21$ raises the final normalized value by a
positive amount (the local commutator is $1/4$ for $R$, $1/2$ for $S$).
Thus all twos before all ones maximize each at fixed inventory, giving
$0<R(V)/2^N<3(3/2)^{w_V}$ and
$0<S(V)/2^N<4(3/2)^{w_V}$.
Rotating each maximal two-run to $V2^C1$ and each one-run to $V1^B2$ gives
$D\mid R(V)$ and $D\mid S(V)$ through the exact terminal identities
$\rho(V2^C1)=2D+3^{C+1}R(V)$ and
$2\rho(V1^B2)=-D+3^{B+1}S(V)$.
Write $a=\log(3/2)$, $b=\log(4/3)$, $L=\log(1000n^{13.3})$.
The resulting simultaneous caps are

```math
C<C_*=(wa+L)/\log4,\qquad
B<B_*=(wa+L)/\log3,\qquad
r>z\log4/(wa+L).
\tag{CRF-R65.4}
```

The last inequality is the useful row-specific support bound.

**2. Exclude at most four runs.** Positive determinant implies
$z>\beta_0u$, $w<(1-\beta_0)u$, with $\beta_0=\log_2(3/2)$.
If $r\le4$, a two-run has $C\ge z/4$.
Its cap requires $(z/4)\log4-wa<L$, whereas the left side exceeds
$a(\beta_0-1/2)u>0.034u$. For $u\ge10^6$, $n<2u$, this exceeds $L$,
and the linear-minus-logarithmic difference increases thereafter.

**3. Exclude five runs.** Each two-run has length
$C_i>d_*:=z-4C_*$, which is positive on this domain. Choose a longest run
$C\ge z/5$ and rotate to $V2^C1$. Unrolling CRF-R65.2 gives a positive base
term and one term per one-symbol:

```math
R(V)/2^{N(V)}
 =(3/2)^{w_V}(3/4)^{z_V}
 +\sum_{t\in V:e_t=1}(3/2)^{w_t^+}(3/4)^{z_t^+}.
\tag{CRF-R65.5}
```

The rightmost one-run has at most $B_*$ later one-mass. Every other one-site
has a complete later two-run of length greater than $d_*$; the base term
crosses all remaining two-runs. After suffix division, the respective
contraction margins are at least

```math
M_0=(z/5)\log4-aB_*,\qquad
M_1=(z/5)\log4+b(z-4C_*)-aw.
\tag{CRF-R65.6}
```

These cover every term. Their hardest-row linear coefficients are respectively

```math
\beta_0\log4/5-(1-\beta_0)a^2/\log3>0.100,
\quad
\beta_0(\log4/5+b)-(1-\beta_0)(a+4ab/\log4)>0.0224;
\tag{CRF-R65.7}
```

the respective logarithmic losses are $(a/\log3)L$ and
$(4b/\log4)L$, both less than $L$.
Thus $R(V)/2^n<(u+1)e^{-\min(M_0,M_1)}<e^{-L}$, contradicting
$R(V)\ge D>2^ne^{-L}$.

**4. Exclude six runs.** Choose a longest two-run $C_0\ge z/6$ and rotate
it into $V2^{C_0}1$. The remaining prefix has order
$B_0,C_1,B_1,\ldots,C_5,B_5$, with only $B_0$ shortened by the final one;
$B_i<B_*$ and $C_i\le C_0$.
The rightmost $B_5$ sites have margin at least
$M_0=(z/6)\log4-aB_*$.
For $B_4$, $z\le5C_0+C_5$ gives
$C_0\log4+bC_5\ge(z/5)\log4$, hence
$M_1=(z/5)\log4-2aB_*$.
All earlier one-sites have both $C_4,C_5$ later;
$z\le4C_0+C_4+C_5$ gives
$C_0\log4+b(C_4+C_5)\ge z(\log4/6+b/3)$, hence
$M_2=z(\log4/6+b/3)-aw$.
The base term obeys the same $M_2$ bound.

For the first inequality minimize
$bz+(\log4-5b)C_0$ on $z/6\le C_0\le z/5$; its coefficient is negative.
For the second minimize $bz+(\log4-4b)C_0$ on $z/6\le C_0\le z/4$;
its coefficient is positive. Outside those intervals the $C_0\log4$ term
alone suffices. This proves both cumulative bounds without assuming every
other two-run is long.
The three hardest-row linear coefficients are

```math
\beta_0\log4/6-(1-\beta_0)a^2/\log3>0.073,
\quad\beta_0\log4/5-2(1-\beta_0)a^2/\log3>0.0379,
\quad\beta_0(\log4/6+b/3)-(1-\beta_0)a>0.0229.
\tag{CRF-R65.8}
```

Their logarithmic losses are $(a/\log3)L$, $(2a/\log3)L$ and zero.
Every margin in steps 3–4 therefore exceeds $0.022u-L$.
For $u\ge10^6$, $n<2u$,
$0.022u>2\log(1000(2u)^{13.3})+\log(u+1)$: it holds at the onset
($22000>414$), and the derivative of the difference is positive thereafter.
The at-most-$u+1$ positive terms in CRF-R65.5 give
$R(V)/2^n<(u+1)e^{-\min M_i}<e^{-L}$, again contradicting full
admissibility and CC-R11. This completes the proof. $\square$

The same worst-row single-suffix contraction loses its positive coefficient
at seven runs; that is a limitation of this proof, not a seven-run survivor
construction or an impossibility theorem for other representations.
Provenance: HERON11/04 H-BRF/H-BRB/H-BR6, independently reviewed by
BISON10/27 with the explicit finite-onset qualification. Counts of maximal
exponent-value runs are distinct from positive-gap/local-minimum counts.

## Open Boundary and Source Map

CRF-R64 leaves the active positive-margin scale and the nonactive
three-plus-valued minimum-root branch open. CRF-R65 leaves seven or more
runs open and applies only to binary exponents. It is not an all-alphabet
exclusion. Both use the same actual target throughout; neither permits
combining independently selected rational controls or adding proof milestones
as separate costs. The source reviews above pin exact statements and retained
older reviews. No numerical search or finite regression is used as theorem proof.
