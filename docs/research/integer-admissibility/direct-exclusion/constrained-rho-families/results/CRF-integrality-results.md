# Residual, transition and run identities for integer admissibility

Date: 2026-10-05. Status: reviewed analytic results, CRF-R55–CRF-R63.
This file follows the [results standard](../../../../results-file-standard.md).
It extends [CRF-R1–R54](constrained-rho-families-results.md). The exact
review selection and held extensions are in
[PACG1/03](../../../coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-int.md).

## Common Result Context

Let $e_i\in\mathbb Z_{\ge1}$ be a cyclic exponent word of length $u$,
$n=\sum_i e_i$, $z=n-u$, $D=2^n-3^u>0$. Its prefix exponents and numerators are

```math
E_j=\sum_{i<j}e_i,\qquad
C_j=\sum_{i=0}^{j-1}2^{E_i}3^{j-1-i},\quad C_0=0,\quad\rho=C_u.
\tag{CRF-I.1}
```

The rational profile satisfies $2^{e_i}X_{i+1}=3X_i+1$, $X_0=\rho/D$.
[CC-R5](../../../../cycle-bounds/cycle-bounds-results.md) owns the equivalence
$D\mid\rho$ with the complete integral cyclic profile; it is not a new result
here. Its reduced denominator is $q=D/\gcd(D,\rho)$, coprime to six.
Whenever legal canonical coordinates are assumed,
$0<z<u$, $U_j=\lfloor jz/u\rfloor$, $\alpha_j=U_{j+1}-U_j$,
$L_0=L_u=0$, $L_j\ge0$ and
$g_j=e_j-1=\alpha_j+L_j-L_{j+1}\ge0$.
Thus $E_j=\lfloor jn/u\rfloor-L_j$.
Numerical target conclusions explicitly import CC-R11's
$D>2^n/(1000n^{13.3})$ at $n<2u$, TRA-S135–S136's licensed windows and the
retained basin floor. Word identities need none of these numerical imports.

## CRF-R55 — Reduced-denominator common-interval kernel

**Status: Proved.** Override the word context: $x=a/q$, $\gcd(a,q)=1$,
$q\ge1$, and an integer $y$ lie in the same closed interval $[L,U]$.
For $\gcd(q,M)=1$,

```math
qy\equiv a\pmod M,\quad M>q(U-L)\quad\Longrightarrow\quad x=y.
\tag{CRF-R55.1}
```

Multiple congruences must concern this same $x,y$; their lcm replaces $M$.
On $0<x\le B$, $1\le y\le B$, $M\ge qB$ suffices for the forward equality.
To identify $x$ with the canonical residue in $\{0,\ldots,M-1\}$ as a
converse, also require $x<M$, for example $B<M$.

**Proof.** $qy-a$ is an integer multiple of $M$ of absolute value at most
$q(U-L)<M$. In the positive window its absolute value is strictly less than
$qB$. $\square$

For a unitary divisor $P\mid D$, $Q=D/P$, $P\mid\rho$, set
$A=\rho/P$, $R=[AQ^{-1}]_P$ and $m=(QR-A)/P$. If $0<A/Q\le B$ and
$P>BQ$, then $0\le m<Q$ and

```math
\frac Q{\gcd(A,Q)}=\frac Q{\gcd(m,Q)},\qquad
1\le R\le B\quad\Longleftrightarrow\quad D\mid\rho.
\tag{CRF-R55.2}
```

Here $A<P$ and $QR-A$ is a multiple of $P$ in $(-P,PQ)$, proving the range.
Modulo $Q$, $Pm\equiv-A$ proves the gcd identity. Apply the preceding
kernel to $x=A/Q$ and $R$; conversely $x$ integral and $x<P$ identifies its
canonical residue. The equality endpoint $P=BQ$ does not license this entire
range/converse statement. No theorem forces $P\mid\rho$, an in-window
representative, or the modulus threshold. Sources: HERON H-URR, KITE RDO;
PACG1/02 RIK and independent reviews closed in PACG1/03 D01.

## CRF-R56 — Selected block carry and its exact zero cell

**Status: Proved.** Fix a block of length $\ell\ge1$, exponent sum $F$,
prefix sums $F_j$, and a selected integer $a$ with $0<a<q$, $\gcd(a,q)=1$,
$q>1$. Put

```math
M_j=3^j2^{F-F_j},\quad k_j=\lfloor M_ja/q\rfloor,\quad
m_j=M_ja-qk_j,\qquad
c_j=3k_j-2^{e_j}k_{j+1}.
\tag{CRF-R56.1}
```

Then

```math
2^{e_j}m_{j+1}=3m_j+qc_j,\qquad
(c_0,\ldots,c_{\ell-1})=0
\quad\Longleftrightarrow\quad \max_j M_j\,a<q.
\tag{CRF-R56.2}
```

**Proof.** $2^{e_j}M_{j+1}=3M_j$ gives the carry formula. If all carries
vanish, $2^F k_\ell=3^\ell k_0$. Hence $2^F\mid k_0$, while
$0\le k_0<2^F$, so every $k_j=0$. This is exactly the displayed inequality.
The converse follows by setting all floors to zero. $\square$

On a locally integral unitary factor $P$ and true reduced numerator $b$,
$qR=b+Pm$ selects $a=[-(2^FP)^{-1}b]_q$ for this block; the class cannot
be chosen independently. For binary gaps at a $1\to0$ source, the sparse
quotient below has $4J=3(b-q)$, so

```math
a=[-(6P)^{-1}J]_q,\qquad c_0=c_1=0\quad\Longleftrightarrow\quad9a<q.
\tag{CRF-R56.3}
```

The local exponent pair is $(2,1)$ and $(M_0,M_1,M_2)=(8,6,9)$.
Existence of a zero cell for some class is not attainment of the target-selected
class. Sources: LYNX ZSP/BCD, independent IBEX11/24; IBEX STQ substitution,
independently checked in PACG1/03 D05.

## CRF-R57 — Sparse all-gap numerator and binary denominator visibility

**Status: Proved.** Put $T_j=2^{E_j}3^{u-j}$,
$s(g)=3/(3-2^{g+1})$ and
$r(g,h)=2^{g+1}(1/(3-2^{h+1})-1/(3-2^{g+1}))$.

```math
3\rho+s(g_0)D=\sum_{j:g_j\ne g_{j+1}}r(g_j,g_{j+1})T_j.
\tag{CRF-R57.1}
```

**Proof.** $T_{j+1}=2^{g_j+1}T_j/3$ and
$s(g)(1-2^{g+1}/3)=1$. Substitute to write $T_j$ as
$s(g_j)T_j-s(g_{j+1})T_{j+1}+r(g_j,g_{j+1})T_j$;
sum with $T_0=3^u$, $T_u=2^n$ and $\sum_{j<u}T_j=3\rho$. $\square$

For a nonconstant binary gap word, define
$S=2\sum_{10}T_j-\sum_{01}T_j$, $\sigma_0=s(g_0)\in\{3,-3\}$.

```math
4S=3\rho+\sigma_0D,\qquad S>0,\qquad
\gcd(D,S)=\gcd(D,\rho).
\tag{CRF-R57.2}
```

Pair a $01$ boundary with its preceding $10$ boundary across $r\ge1$ zeros;
$T_{01}=(4/3)(2/3)^{r-1}T_{10}<2T_{10}$ proves positivity.
The gcd follows since $D$ is coprime to 12. With
$H=\gcd(D,\rho)$, $\rho=Hb$, $S=HJ$,

```math
q=D/H,\quad \gcd(b,q)=\gcd(J,q)=1,\quad4J=3b+\sigma_0q.
\tag{CRF-R57.3}
```

For $P\mid H$ and $qR=b+Pm$, also
$4J+3Pm=q(3R+\sigma_0)$. This is the same identity, not another budget.
Under canonical legality, CC-R11 and $R_{10}=\#\{10\}$,

```math
\min_{10}L_j<\log_2(2000R_{10}n^{13.3}q).
\tag{CRF-R57.4}
```

Indeed $S\ge H=D/q$ and $S<2R_{10}2^n2^{-\min_{10}L_j}$.
For integer admissibility $q=1$; for partial integrality use its true $q$.
Sources: BISON BTI/RDM/BTR/BCC, independent IBEX11/22; ORCA AGT,
independent LYNX10/24.

## CRF-R58 — Canonical seam, nonseam activation and exact short decoding

**Status: Proved conditional.** Canonical legality alone gives
$g_0=L_1=0$ and $G:=g_{u-1}=1+L_{u-1}\ge1$. The seam is already a low
positive-to-zero transition. Removing it from CRF-R57.1 gives

```math
Z=\sum_{j<u-1}r(g_j,g_{j+1})T_j
 =3\left[\rho-3^u-\frac{2^n}{2^{G+1}-3}\right].
\tag{CRF-R58.1}
```

Positive transitions are precisely $g_j\ge1,g_{j+1}=0$ or
$1\le g_j<g_{j+1}$. Their effective heights are respectively
$\eta_j=L_{j+1}$ or $\eta_j=L_j$.
For their nonseam set $\mathcal P$, if $Z>0$,

```math
\mathcal P\ne\varnothing,\qquad
\min_{j\in\mathcal P}\eta_j
 <\log_2\frac{8\,2^n|\mathcal P|}{Z}.
\tag{CRF-R58.2}
```

**Proof.** The seam contributes $(3-s(G))2^n$; subtraction gives the exact
formula. In the positive-to-zero case legality bounds $rT$ by
$8\,2^n2^{-L_{j+1}}$. For a positive-gap increase $0<r<4$ and
$T_j<2^{n-L_j}$. Positive terms must dominate $Z$; sum their bounds and
use their count. $\square$

For an actual target state with an independently licensed bound
$0<X_s<2^{L_s+1}M$, choose the least $d_s\ge1$ with
$3^{d_s}\ge2^{L_s+1}M$. Its incoming block has exponent sum $F_s^-$
and numerator $C_s^-$, and exactly decodes

```math
X_s=[2^{-F_s^-}C_s^-]_{3^{d_s}}\in\{1,\ldots,3^{d_s}-1\}.
\tag{CRF-R58.3}
```

The block recurrence fixes this residue and the window makes it unique.
At the canonical seam both heights are zero, so a common depth
$d_0=\min\{d\ge1:3^d\ge2M\}$ decodes $X_0,X_1$ and
$2X_1=3X_0+1$. With TRA's $M<(1000/3)n^{14.3}$,
$d_0\le\max(1,\lceil14.3\log_3n+\log_3(2000/3)\rceil)$.
A rational legal profile does not automatically satisfy these integer-decoder
requirements. Positive $Z$ alone does not make CRF-R58.2 logarithmic.
Sources: OTTR10/32 CS1–9, independently reviewed in PACG1/03 D06;
ALP decoder reviewed by LYNX10/24 and qualified by the canonical seam.
SA/MIN/INV are not imported here.

## CRF-R59 — Optimal scalar clearing and stationary denominator loss

**Status: Proved. Bound Result.** Let $\mathcal V$ be the occurring gap values,
$d_g=3-2^{g+1}$, $L=\operatorname{lcm}_{g\in\mathcal V}|d_g|$ and let
$S_L=L\sum_{\rm changes}r(g_j,g_{j+1})T_j\in\mathbb Z$.

```math
S_L=3L\rho+3(L/d_{g_0})D,\qquad
\gcd(D,S_L)=\gcd(D,\rho)\gcd(q,L),
\quad q_{\rm stat}=\gcd(q,L),\quad q_{\rm vis}=q/q_{\rm stat}.
\tag{CRF-R59.1}
```

The factors need not be coprime. Each hidden depth $p^a\mid q_{\rm stat}$
is realized by some occurring positive gap with $p^a\mid d_g$. On $0<z<u$,

```math
p^a\mid\gcd(2^{ug-z}-1,3^{ug-z}-1),\qquad ug-z>0.
\tag{CRF-R59.2}
```

For a nonconstant legal word, with $H=\max L_j$, $G=\max g_j$,

```math
\log_2 q_{\rm stat}<\sum_jL_j+\sqrt{8z+1}-1,\qquad
\log_2q_{\rm stat}<(H+1)(H+4)/2,
\quad q_{\rm stat}<2^{G(G+3)/2}.
\tag{CRF-R59.3}
```

For a supporting occurrence $t_g$, the sharper local estimate is
$p^a<2^{L_{t_g}+2}$, because $p^a\le|d_g|<2^{g+1}$ and $L_{t_g}\ge g-1$.
Consequently fixed bounded alphabets cannot hide a growing $q$:
$q\to\infty$ implies $q_{\rm vis}\to\infty$.

**Proof.** All $L/d_g$ are integers and CRF-R57 proves the first identity.
Write $D=r_0q$, $\rho=r_0a$, $\gcd(a,q)=1$ to obtain its gcd. The lcm
valuation is the maximum occurring $\nu_p(d_g)$, so every hidden depth has
a supporting gap. Since $2^{g+1}\equiv3$ and $2^n\equiv3^u$ there,
$2^{ug-z}\equiv3^{ug-z}\equiv1$.
Choose one phase per distinct positive gap. Legality gives $L_{t_g}\ge g-1$,
while $m$ distinct positive gaps contribute at least $m(m+1)/2\le z$.
Then $L\le\prod_{g>0}|d_g|<2^{\sum_{g>0}(g+1)}$ proves the first area bound.
Also $g\le H+1$ and $g\le G$ give the other two estimates. $\square$

**Scalar-clearing boundary.** Any integer clearing all coefficients $s(g)$
must be divisible by $L$, since $d_g$ is coprime to three. At a prime dividing
$L$, either $L/d_{g_0}$ is a unit or a transition into a maximal valuation
stratum has unit coefficient
$2^{g+1}(L/d_h-L/d_g)$. Thus common-content cancellation of this identity
cannot recover its hidden determinant depth. This optimality is limited to
scalar clearing and cancellation of this identity, not other representations.
Sources: KITE10/35–36 LCM1–7, independently reviewed by PACG1/03 D11.

## CRF-R60 — Arbitrary terminal-run compression and sharper special cases

**Status: Proved. Bound Result.** Let $U$ be a positive-exponent prefix of
length $m$, exponent sum $N$, numerator $\rho_U$ (zero for the empty prefix).
For distinct $r,s\ge1$ and $C\ge1$, set $W=Ur^Cs$,
$a=2^r$, $b=2^s$, $h=2^{\min(r,s)}$, $\alpha=b/h$, $\beta=a/h$.

```math
\alpha(a-3)\rho(W)=\beta D+3^{C+1}R_{r,s}(U),\qquad
R_{r,s}(U)=\alpha(a-3)\rho_U-\alpha2^N+\beta3^m\ne0.
\tag{CRF-R60.1}
```

For nonempty $U$ the remainder is odd; for empty $U$ it is $\beta-\alpha$.
Therefore $D\mid\rho(W)$ implies $D\mid R_{r,s}(U)$, and
$0<|R_{r,s}(U)|<D$ excludes admissibility. A converse requires
$\gcd(a-3,D)=1$.

Under CC-R11 and $n<2u$, every such run in an admissible cycle obeys

```math
C\le\frac{(u-1)\log(3/2)+\log(2000\beta n^{13.3})}
 {\log(3\,2^{r-1})}.
\tag{CRF-R60.2}
```

**Proof.** Compose the prefix and geometric constant-run numerator:
$\rho(W)=3^{C+1}\rho_U+3\,2^N(a^C-3^C)/(a-3)+2^Na^C$.
Rearrange to obtain CRF-R60.1. Exactly one of $\alpha,\beta$ is odd;
parity proves nonvanishing for nonempty $U$. Since three and $\alpha$ are
units modulo $D$, the divisibility implications follow.
The positive-block estimate $\rho_U<2^{N-m}3^m$ (with empty case checked
separately) yields
$|R|/2^n<2\beta a^{-C}(3/2)^m$.
Combine $|R|\ge D>2^n/(1000n^{13.3})$ and $m=u-C-1$. $\square$

For $r=2,s=1$ the coefficient $a-3$ is one and

```math
\rho(U2^C1)=2D+3^{C+1}[\rho_U-2^N+2\,3^m].
\tag{CRF-R60.3}
```

This bracket is a nonzero odd remainder, independent of $C$. Its sharper
positive-block estimate gives $|R|/2^n<2(3/2)^m4^{-C}$; hence
$4^C/(3/2)^m>2000n^{13.3}$ excludes the CC-R11 branch. For
$W=2^A1^B2^C1$, $A,B,C\ge1$, the sharper remainder is

```math
R_{A,B}=3^{A+B}+2^{2A+1}(3^B-2^B)>0,
\qquad D\mid\rho(W)\ \Longleftrightarrow\ D\mid R_{A,B},
\tag{CRF-R60.4}
```

and $4^C/(3/2)^B>1500n^{13.3}$ excludes the CC-R11 target branch.
Sum the geometric pieces for CRF-R60.4 and use
$R_{A,B}/2^n<(3/2)(3/2)^B4^{-C}$ for its sharper exclusion.
These are run-deformation family results, not mere rotated full numerators.
Sources: BISON AFAR, HERON H-TRF (independent OTTR10/36), ORCA TTR1–4
(independent PACG1/03 D10). Subsequently audited binary run-count refinements are in
[CRF-R65](CRF-seam-run-results.md).

## CRF-R61 — Short-horizon coefficient dependence

**Status: Proved.** Fix a determinant primary $p^v\Vert D$,
$\Delta=D/p^v$, closed slopes $a_t=3^t2^{-E_t}\bmod p$, and
$A=\sum_ta_t$. For two exponent values $r,s$, write $V=2^r$, $W=2^s$.
Assume $u>2$, $p\nmid(V+3)(W+3)$, so all two-step numerators are units.
Define the coefficient at each $k$-shift orbit by
$S_{k,\mathcal O}=-\Delta3^{-(u-k)}\sum_{t\in\mathcal O}a_t/C_t^{(k)}$.

```math
S_2^{\rm all}=\frac{VW+9}{(V+3)(W+3)}S_1,\quad
S_{2,0}=\frac{-\Delta3^{-(u-1)}[9A_0+VW A_1]}{(V+3)(W+3)},
\quad S_{2,1}=\frac{-\Delta3^{-(u-1)}[9A_1+VW A_0]}{(V+3)(W+3)}.
\tag{CRF-R61.1}
```

Here $A_0=\sum_{t\text{ even}}a_t$ and $A_1=\sum_{t\text{ odd}}a_t$.
The parity-orbit formulas apply when $u$ is even. If $u$ is odd there is
one orbit and $S_1=0$ forces $S_2=0$; if $u$ is even it forces only the
sum of the two rows to vanish.

For the binary alphabet, $u>3$, $A=0$, and unit denominators below, let
$J_{ij}=\sum_{t:e_t=i,e_{t+1}=j}a_t$. Then

```math
(J_{11},J_{12},J_{21},J_{22})=(J,-J,-2J,2J),\qquad
S_3^{\rm all}=\frac{2700\Delta3^{-(u-3)}J}{19\cdot23\cdot29\cdot37}.
\tag{CRF-R61.2}
```

**Proof.** For $v_t\in\{V,W\}$,
$1/(3+v_t)=(3+VW/v_t)/[(V+3)(W+3)]$. Use
$a_{t+1}=3a_t/v_t$ and sum over all phases or parity orbits to obtain
CRF-R61.1. On the binary branch closed-flow conservation gives
$\sum_{e_t=1}a_t=A/3$, $\sum_{e_t=2}a_t=2A/3$ and
$(3/2)J_{11}+(3/4)J_{21}=\sum_{e_t=1}a_t$; setting $A=0$ gives the four
entries. The three-step numerators are $19,23,29,37$ and their weighted
reciprocal combination is $-2700/(19\cdot23\cdot29\cdot37)$, proving
the last identity. $\square$

A vanishing all-orbit sum is not vanishing of each orbit. No theorem forces
$J\ne0$; coefficient dependence does not equate checksum right sides or CIS
products. Exponent reversal is handled by AOP-R49; reflected DRR remainders
are full rotated numerators with the same determinant gcd, so they do not
supply another independent integrality test. Sources: OTTR10/27 NCD1–8,
independent PACG1/01 A09; FALC DRR correction with OTTR10/31/BISON10/25.

## CRF-R62 — Short decoded state and a conditional private return prime

**Status: Proved conditional. Bound Result.** Assume an actual target with
$X_i>2^{71}$, $n<2u$, canonical legality and the TRA mechanical bound
$M<(1000/3)n^{14.3}$. CRF-R57's positive transition mass gives a typed
packet at height $H_n=14.3\log_2n-59$: either a positive-to-zero transition
with successor $L_t<H_n$, $e_t=1$, $L_{t+1}<H_n+1$, or a positive-gap
increase with $L_t,L_{t+1},L_{t+2}<H_n$, $2\le e_t<e_{t+1}$.

**Proof.** At a canonical root the signed sum is $3D(X_0+1)$; its positive
terms dominate this quantity. Each is below $8\,2^n2^{-\eta}$ and there
are fewer than $n$ terms. CC-R11 and $X_0>2^{71}$ imply
$\eta<14.3\log_2n+\log_2(8000/3)-71<H_n$.
Legality propagates the adjacent heights. $\square$

Each packet state is exactly decoded by CRF-R58.3 at depth at most

```math
d_*(n)=\max\{1,\lceil28.6\log_3n+\log_3(1000/3)-57\log_3 2\rceil\}.
\tag{CRF-R62.1}
```

The residues are odd and their one or two actual adjacent decoder defects
vanish. On Branch A, put $d=d_t$, $d'=d_{t+1}$ and odd residues $r,r'$.
Then $d'\in\{d,d+1\}$; with $\Delta=2r'-3r-1$,

```math
d'=d+1\Longrightarrow\Delta=0,\qquad
 d'=d\Longrightarrow\Delta/3^d\in\{-2,0\},\qquad
 \Delta=0\Longleftrightarrow r<2\,3^{d-1}\quad(d'=d).
\tag{CRF-R62.2}
```

The rational block recurrence gives divisibility by
$3^{\min(d',d+1)}$; residue ranges give quotient intervals $(-1,2)$ or
$(-3,2)$, and oddness makes the quotient even. This proves the classification.
Oddness is essential to this relaxed-residue statement.

If in addition the actual states are pairwise coprime, $D$ is prime and
$X_t<D$, every prime $p\mid X_t$ obeys

```math
5\le p\le X_t<\frac{1000}{3\,2^{58}}n^{28.6},\quad p\nmid D,
\quad p\mid\rho_t=DX_t,\quad p\nmid C_t^{(\ell)}\ (1\le\ell<u).
\tag{CRF-R62.3}
```

The identity $\gcd(X_t,C_t^{(\ell)})=\gcd(X_t,X_{t+\ell})$ gives the
proper-prefix avoidance; it is exactly the pairwise-state assumption in
another coordinate. The source state bound follows from $L_t<H_n$ and TRA.
A polynomial-size prime exists because $X_t>1$. The affine return modulo $p$
has unique fixed point zero since its multiplier $3^u2^{-n}$ is not one.
Nonautonomous prefix maps give no conclusion $u\mid p-1$.
This packet can be the compulsory seam; no new nonseam occurrence is claimed.
Sources: ORCA ALP1–5, independent LYNX10/24, IBEX11/25 parity correction;
LYNX SPP1–3, independent PUMA11/24; PACG1/03 D07.

## CRF-R63 — Word-level first-return control does not realize the target packet

**Status: Proved.** For $A\ge0$, $A\not\equiv2\pmod4$, the primitive word
$e=(2,3,2^A,1,2,1)$ has

```math
D_A=2^{2A+9}-3^{A+5},\quad
\rho_A=25(2^{2A+6}-3^{A+3}),\quad
8\rho_A-25D_A=25\,3^{A+3},\quad D_A\nmid\rho_A.
\tag{CRF-R63.1}
```

Its zero-start affine orbit modulo five returns to zero only at the full
word. It does not supply the actual short-decoded integer state in CRF-R62.

**Proof.** The single exponent three gives primitivity. Direct prefix
composition gives the displayed numerator. Since $D_A$ is coprime to three,
admissibility forces $D_A\mid25$; the excluded residue class is exactly when
$5\mid D_A$, so it would force $D_A=1$. But $D_0=269$ and
$D_{A+1}=4D_A+3^{A+5}$.
Modulo five the zero-start path after exponents $2,3$ is $4,1$; all further
exponent-two steps fix one. The next exponent one gives two, the next two
gives three, and the final one gives zero. All intermediate values are
nonzero. $\square$

No target-size SCL compliance or integer attachment is asserted. Source:
PUMA11/25 SPR1–4, independent PACG1/03 D16.

## Open Boundary

No positive seam margin is forced by this file. The subsequently reviewed
SA/MIN/INV branch classification and binary run bootstrap are in
[CRF-R64–R65](CRF-seam-run-results.md); their stated domains remain essential.
Unselected residual normal forms and other metadata-only extensions remain
source-local pending their exact reviews. A selected carry condition,
local primary coherence or finite-field return pattern is not a second
integrality gate after CC-R5. No generic cycle exclusion is claimed.

## Source Map

[PACG1/01](../../../coordination/rounds/cr11/2026-10-04-cr11-PACG1-01-rev.md)
and [PACG1/03](../../../coordination/rounds/cr11/2026-10-05-cr11-PACG1-03-int.md)
pin the claims, non-coauthor reviews, corrections and unresolved subsets.
These source records remain unchanged. Numerical evidence is not promoted.
