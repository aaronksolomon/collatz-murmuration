# SR03 — Native recovery and terminal cuts

2026-11-18. Canonical integration of independently reviewed SR03 statements.
This file follows the [Research Results File Standard](../../../../results-file-standard.md).
The finite statements concern actual positive shortcut paths; asymptotic conclusions carry a separately supplied precise-family hypothesis.
Source-preserving equation tags are retained; theorem IDs below are canonical.
[Adoption, independent reviews and dispositions](../../../coordination/rounds/sr03/2026-11-18-sr03-CPR1-10-int.md).

## Common Result Context

Take $x\in\mathbb Z_{>0}$ and an observed return time $n\in\mathbb Z_{\ge1}$.
Use the shortcut map

```math
T(v)=\begin{cases}v/2&v\ \text{even},\\ (3v+1)/2&v\ \text{odd},\end{cases}
\quad x_j=T^j(x),\quad y=x_n>0.
```

Write $\lambda=\log_2 3,\ \beta=\lambda-1,\ h(v)=\log_2(v+1)$.
Let $A$ be the number of odd *inputs* among $x_0,\ldots,x_{n-1}$. Define

```math
\mathcal L=n\ln2-A\ln3,\qquad
\mathcal C=\sum_{\substack{j<n\\x_j\ {\rm odd}}}
  \ln\!\left(1+\frac1{3x_j}\right),\qquad
\eta=\frac{|y-x|}{x}.
\tag{T3.INT.2}
```

The adopted [SRRP-R1](SR02-return-precision-results.md#srrp-r1--one-path-correction-and-harmonic-height-alternative) supplies exactly ONE correction identity,

```math
\mathcal L=\mathcal C-\ln(y/x),
\quad |\mathcal L|\ge d,\ 0<d\le1,\ \eta<d/4
\ \Longrightarrow\
\mathcal L>0,\quad
\exists\ {\rm odd\ input}\ m<\frac{2A}{3d}.
\tag{T3.INT.3}
```

It holds for any actual positive path in the adopted source domain and has no required upper time horizon. The rational certificate
$d=|2^n-3^A|/\max(2^n,3^A)$ is legitimate and nonzero.
For fixed $\nu=4.1163051+\sigma,\sigma>0$, the imported Wu–Wang separation as adopted in SRRP supplies
$d=c_{\rm W}(n+1)^{-\nu}$, with *unevaluated* $c_{\rm W}>0$.
No numerical onset is asserted.

Adopted [SRRP-R2.3](SR02-return-precision-results.md#srrp-r2--universal-short-horizon-precision) says (T3.INT.1) forces

```math
\liminf \frac n{\log_2 x}\ge\frac{\lambda}{\beta}>1;
\qquad x<2^n\quad\text{eventually}.
\tag{T3.INT.4}
```

The same source's R4 supplies an actual low odd input $m=x^{o(1)}$ *when* $n=x^{o(1)}$; its all-fixed-powers recovery is not licensed at arbitrary attaining time.


For the asymptotic corollaries only, a supplied precise family means
```math
x\to\infty,\quad y=T^n(x),\quad |y-x|\le x^{1-\varepsilon},
\quad\varepsilon>0\text{ fixed}.
\tag{T3.INT.1}
```
Native words use $T_W(v)=(3^{A(W)}v+\rho_W)/2^{|W|}$,
residue $r_W\in[0,2^{|W|})$, and positive lifts.
No growing family is constructed by assuming this predicate.
<a id="sr03-rec1"></a>
## SR03-REC1 — Finite chronological correction

**Status: Proved.** **Bound Result.**

For any positive native path with at least one observed odd input, divide its observed odd inputs into maximal consecutive *observed* odd blocks. Allow a truncated final block; count initial/final even steps in $n$ and the actual endpoint. For each observed odd block $i$, let $z_i$ be its entrance, $a_i\ge1$ its observed length, and put

```math
H_i=h(z_i),\quad
\alpha_i=\frac{a_i}{H_i}\in(0,1],\quad
\mu_i=1+\beta\alpha_i,\quad
P=\prod_i\mu_i,\quad J=h(y).
\tag{T3.INT.5}
```

The chronological product is exactly
$P=\prod_{j<n,\ x_j\ {\rm odd}}h(x_{j+1})/h(x_j)$
and factors at *every actual cut*, even one inside an observed odd block.
Set $g_0(s)=-\ln(1-2^{-s})$, $s>0$. Then

```math
\boxed{
0<\mathcal C\le
\Gamma(P,y):=
g_0(J/P)-g_0(J)
=\ln\frac{1-(y+1)^{-1}}{1-(y+1)^{-1/P}}.
}
\tag{T3.INT.6}
```

Equivalently, with $\vartheta=3^A/2^n$,

```math
0< y-\vartheta x\le(y+1)^{1-1/P}-1.
\tag{T3.INT.7}
```

For an all-even path, set $P=1,\mathcal C=0$, and (T3.INT.6) holds as equality zero; do not assert strict positivity in that case. The finite inequality also holds with a positive suffix entrance 1 or 2; only the growing-source precision consumers require $x\to\infty$.

**Proof.** A run of $a_i$ observed odd steps increases shifted logarithmic height from $H_i$ to $\mu_iH_i=H_i+\beta a_i$, and its correction telescopes:

```math
\mathcal C_i
=g_0(H_i)-g_0(\mu_iH_i)
=\ln\!\left(1+\frac{1-(2/3)^{a_i}}{z_i}\right).
```

If $Q_i=\prod_{j\ge i}\mu_j$, later even steps only reduce height, so $J\le Q_i H_i$. For fixed $\mu\ge1$, the function
$g_0(s)-g_0(\mu s)$ is nonincreasing, because
$g_0'(s)=-\ln2/(2^s-1)$ and
$2^{\mu s}-1\ge\mu(2^s-1)$.
Hence
$\mathcal C_i\le g_0(J/Q_i)-g_0(J/Q_{i+1})$.
Sum over the *same* path to telescope; exponentiating
$\mathcal L=\mathcal C-\ln(y/x)$ gives (T3.INT.7).
One observed odd block with no later halvings attains equality, with or without preceding halvings. $\square$

**Actual-minimum refinement (retain with REC1).** Let
$m=\min_{0\le j\le n}x_j$, $h_m=h(m)$,
$\kappa_m=\ln(m+1)/m$, and
$V=\ln(P h_m/J)\ge0$. Then

```math
\boxed{
\mathcal C\le
g_0(h_m)-g_0(J)+\kappa_m V.
}
\tag{T3.INT.8}
```

Indeed $\kappa(h)=h\ln2/(2^h-1)$ is decreasing.
The potential $F(h)=g_0(h)+\kappa_m\ln h$ is
nondecreasing for $h\ge h_m$.
At every odd step, correction equals
$\kappa_m\ln(h_{\rm next}/h)-\Delta F$.
Cut at an occurrence of the actual minimum. Before the cut
odd $\Delta F\ge0$; after the cut all intervening even
$\Delta F\le0$, so the sum of odd increments is at least
$F(J)-F(h_m)$. This proves (T3.INT.8) using one product.
The comparison with $\Gamma$ optimizes over the *real relaxation*
$J/P\le h_m\le J$; it does not claim that an optimizing real
height below one is a native integer minimum.

**Finite residual consumer.** If
$0<d\le1,\ |\mathcal L|\ge d,\ \eta<d/4$, then
$\mathcal C>d/2$, giving

```math
P>\frac{\ln(y+1)}{\ln(4/d)}.
\tag{T3.INT.9}
```

For an actual cut with prefix correction bounded above by
$B_{\rm pre}$, if $D=d-2\eta-B_{\rm pre}>0$,
the same single budget gives
$\mathcal C_{\rm tail}\ge D$ and

```math
P_{\rm tail}\ge\frac{\ln(y+1)}{\ln(2/D)}.
\tag{T3.INT.10}
```

Neither cut endpoint has to return near the original source.
The suffix is not another independent defect certificate. The
$P$-growth and weighted-fraction lower scales in TOPAZ/03
(P14)–(P16) are valid companions but are not a second
arithmetic input; SRRP depth/time accounting already gives
their qualitative order with weaker constants.

<a id="sr03-rec2"></a>
## SR03-REC2 — Canonical high terminal cut and native address

**Status: Proved.** **Bound Result.**

Suppose $h(x)-n<1$ and $J=h(y)>1+\lambda$.
For $0\le t\le n$ define

```math
G_t=h(x_t)-(n-t),\quad
k=\min\{t:G_t\ge1\},\quad
w=x_k,\quad N=n-k.
\tag{T3.INT.11}
```

Then $0<k<n$, $1\le G_k<1+\lambda$, and
for *every actual state* at or after this cut,

```math
\boxed{
x_t+1\ge(y+1)^{1/\lambda}\quad(t\ge k),
\qquad
P_{[t,n]}\le\lambda.
}
\tag{T3.INT.12}
```

The actual suffix entrance has the constrained but nonleast lift

```math
\boxed{
2\le\frac{w+1}{2^N}<6,\qquad
\ell=\left\lfloor\frac{w}{2^N}\right\rfloor
\in\{1,2,3,4,5\}.
}
\tag{T3.INT.13}
```

**Proof.** Each $G$-increment is strictly positive: $\lambda$
on an odd step and
$\log_2((x_t+2)/(x_t+1))\in(0,1)$ on an even step.
All increments are at most $\lambda$.
Since $G_0<1<G_n-\lambda$, the crossing is interior.
For a suffix of length $N\le H=h(x_t)$, induction gives the
stronger finite inequality $P_{[t,n]}\le1+\beta N/H$.
At $N=0$ it is equality. On an odd first step $H'=H+\beta$,
so multiplying the inductive tail bound by $H'/H$ gives
$1+\beta N/H$. On an even first step $H'>H-1\ge N-1$
and $(N-1)/H'\le N/H$, giving the same bound without an
odd product factor. Thus $P_{[t,n]}\le\lambda$, including all
initial/final phases without changing the source or endpoint.

Let $A_t$ be the suffix odd count and $\Delta_t\ge0$
the sum of its even $G$-increments. Then
$J-G_t=\lambda A_t+\Delta_t$
while $J\le h(x_t)+\beta A_t$.
Thus $h(x_t)\ge J/\lambda+\beta G_t/\lambda\ge J/\lambda$.
At the cut $h(w)=N+G_k$, proving (T3.INT.13).
$\square$

On any supplied precise family (T3.INT.1), (T3.INT.4)
guarantees the two cut-existence guards eventually.
The same path therefore has a least full-word source but a
nonleast bounded-lift terminal source.

**Stronger prefix address.** The maximum increment in $G$
implies
$k\lambda\ge n-h(x)+1$. Hence

```math
\liminf\frac{k}{\log_2x}
\ge\frac1{\lambda\beta}>1.
\tag{T3.INT.14}
```

Write the *actual* word $UV$ with $|U|=k$,
$|V|=N$, and $p=A(U)$. Let $r_U,r_V$
be its native residues, and define
$s_U=(3^p r_U+\rho_U)/2^k$.
Because $x<2^k$ eventually, the source is already
the *least positive prefix representative*:

```math
\boxed{x=r_U,\quad
w=s_U=r_V+\ell2^N,\quad\ell\in\{1,\ldots,5\}.}
\tag{T3.INT.15}
```

The exact compatibility with the **same** selected endpoint is

```math
\left|
  \frac{3^{A(V)}s_U+\rho_V}{2^N}-r_U
\right|\le r_U^{1-\varepsilon}.
\tag{T3.INT.16}
```

Equation (T3.INT.16) is a required attachment predicate,
*not* a proved independent residue loss. Fixed $U,V$
and exact endpoint determine at most one source; the lift
menu does not make $V$ or its residue a finite list.
The phase restrictions of TOPAZ/03 §9.2 are necessary,
not sufficient; finite repairs and the tested deep
inverse grammar remain in the inherited controlled horizon.

**Localization of correction, with its actual time guard.**
Exact cut factorization and (T3.INT.12) give
$P\le\lambda P_{[0,k]}$ and

```math
\mathcal C_{[k,n]}\le\Gamma(\lambda,y)
=O(y^{-1/\lambda}).
\tag{T3.INT.17}
```

If $n\le x^\theta$ with
$\nu\theta<\min(\varepsilon,1/\lambda)$, and
$d=c_{\rm W}(n+1)^{-\nu}$, then

```math
\mathcal L>0,\qquad
\mathcal C_{[0,k]}\ge(1-o(1))d,\qquad
\mathcal L-\mathcal C_{[0,k]}=o(d).
\tag{T3.INT.18}
```

The final equality is signed; its proof is
$\mathcal L-\mathcal C_{[0,k]}
=\mathcal C_{\rm tail}-\ln(y/x)$.
For $n=x^{o(1)}$, this comparison holds automatically.
The *minimum-location* condition is stronger:
to put the compulsory R1 low state before $k$ at
polynomial time requires
$(\nu+1)\theta<1/\lambda$ as well as
$\nu\theta<\varepsilon$.
Do not infer it from (T3.INT.18)'s weaker threshold.

**Pre-cut odd depth.** If $p$ is the actual number
of odd inputs before $k$, then the deterministic
correction average from TOPAZ/03 Entry 11 gives

```math
\frac{\mathcal C_{[0,k]}}p\to0,
\qquad
\boxed{\liminf\frac p{\log_2x}
\ge\frac1{\lambda\beta}.}
\tag{T3.INT.21}
```

For completeness, $p\to\infty$ follows first
from the elementary prefix bound
$n<\log_2x+2p$ and SRRP-R2.
For fixed $B$, a path ending at $w\to\infty$
cannot repeat a state $\le B$; otherwise it would
be trapped in one of the finitely many cycles
meeting $[1,B]$, all with bounded states.
The total correction at such states is bounded
by a constant $K_B$, while all other odd inputs
contribute at most $\ln(1+1/(3B))$ each.
Let $p\to\infty$, then $B\to\infty$, to prove
the first limit without a growing-minimum or
convergence assumption. The exact affine identity
then gives
$n-\log_2x=(\lambda+o(1))p+O(1)$;
combine with (T3.INT.4) for the coefficient.
This is a deterministic consumer, not a
second logarithmic separation theorem.

<a id="sr03-rec3"></a>
## SR03-REC3 — Common canonical cut and paid middle interval

**Status: Proved conditional.** **Bound Result.**

Use [SR03-EDIT1](SR03-native-edit-results.md#sr03-edit1--signed-mass-premerger-law) and its definitions.
 Assume every hypothesis of T3.INT.25, in particular
$0<d\le1$ and $|n\ln2-u\ln3|\ge d$.
Keep the odd-root pair of SR03-EDIT1, full equal clock $n$,
odd count $u$, original reference error
$\eta=|Y-x|/x$, signed mass $\mathcal M$,
and first common odd time $j_0$. Add the
*separate* terminal-height requirement

```math
\eta<d/4,\qquad
8u\mathcal M\le3dx,\qquad
Z:=(Y+1)^{1/\lambda}-1>\frac{2u}{3d}.
\tag{T3.INT.26}
```

This third inequality is NOT part of ONYX's
finite recovery gate (T3.INT.25).
It is the condition needed to order its
low state relative to the canonical cut.
The first two inequalities give
$m_{\rm low}<2u/(3d)$ on the common suffix.
If the initial margin $G_0$ of either path
were $\ge1$, all its future states would
be $\ge Z$, contradicting the common low
input. From $\mathcal M\ge g\ge2$,
$u>r_0\ge1$ and the finite gates,
$Y>3x/4\ge4u/d\ge8$, so the terminal
height guard $h(Y)>1+\lambda$ also holds.
Both canonical cuts therefore exist.

Every state after the reference cut $k$
is $\ge Z$. The low input lies before $k$,
and both paths are identical from $j_0$
onward with the same remaining shortcut
clock. Their first crossings are therefore
the same:

```math
\boxed{
j_0\le\operatorname{time}(m_{\rm low})<k<n,
\qquad w=x_k=x_k'.
}
\tag{T3.INT.27}
```

Let $a_{\rm mid}$ count odd inputs in
$[j_0,k)$ and $a_{\rm tail}$ those in
$[k,n)$, so
$u=r_0+a_{\rm mid}+a_{\rm tail}$
and $a_{\rm mid}\ge1$.

The single original correction from
(T3.INT.2) is partitioned into three
disjoint time intervals. By (T3.INT.25)
its total exceeds $d/2$. The signed
premerger floor and canonical terminal
floor give, respectively,

```math
\mathcal C_{\rm before}
 \le\frac{4r_0\mathcal M}{3x}
 \le\frac{d r_0}{2u},\qquad
\mathcal C_{\rm tail}\le
\min\left\{\frac{a_{\rm tail}}{3Z},
 \Gamma(\lambda,Y)\right\}
 \le\frac{d a_{\rm tail}}{2u}.
\tag{T3.INT.28}
```

Therefore $\mathcal C_{\rm mid}>
d\,a_{\rm mid}/(2u)>0$. Applying REC1
to **the actual middle endpoint $w$**
(not treating that middle as a new
near-return) gives

```math
\boxed{
P_{[j_0,k]}>
\frac{\ln(w+1)}
{\ln(4u/(d\,a_{\rm mid}))}.
}
\tag{T3.INT.29}
```

The sharper *same-budget* residual is

```math
D_{\rm mid}=d-2\eta-
 \frac{4r_0\mathcal M}{3x}-
 \min\left\{\frac{a_{\rm tail}}{3Z},
                  \Gamma(\lambda,Y)\right\}>0,
\tag{T3.INT.30}
```

with $D_{\rm mid}\le1$, and

```math
P_{[j_0,k]}\ge
\frac{\ln(w+1)}{\ln(2/D_{\rm mid})}.
\tag{T3.INT.31}
```

These are **conditional bounds on one supplied history**;
they neither supply the second root nor prove that its
signed mass is small. Taking the minimum in
(T3.INT.28) uses two upper estimates of the SAME
terminal correction, not two charges.

If (T3.INT.1) has $n=x^{o(1)}$ and a
suitable actual rival with
$\mathcal M=O(x^{1-\zeta})$ for fixed
$\zeta>0$, then (T3.INT.26) follows
eventually using adopted logarithmic
separation. In that branch
$D_{\rm mid}/d\to1$, and the common
endpoint also has fixed positive
precision relative to $x+g$
for every exponent below
$\min(\varepsilon,\zeta)$.
This is a **consumer of the rival premise**,
not a theorem establishing its existence.

**Scope.** For *general* positive, possibly even
reference sources, ONYX's EDIT1 premerger
floor and equal-clock extension are
independently accepted, but the particular
TOPAZ shared-middle statement reviewed in
/03 was for *two odd roots*. A generalized
REC3 may be deduced by redoing the
initial-margin and synchronization proof,
but is a newly combined assertion until
its actual wording receives independent
review. Do not silently label that
extension accepted by the odd-root receipt.


## Open boundary

The cut bounds the actual lift index, not the number of possible suffix words.
REC3 assumes a suitable actual rival and controlled signed mass; it constructs
neither. The QH-dependent fixed-dictionary pre-cut corollary T3.INT.19–20 remains
source-only pending a separate canonical extraction of its earlier dictionary
premise; the finite cut and odd-depth conclusions above do not depend on it.
No placement of AGATE's entire first-crossing window before this cut is asserted.

## Source and review map

Derived from [2026-11-16-sr03-TOPAZ3-04-prop.md](../../../coordination/rounds/sr03/2026-11-16-sr03-TOPAZ3-04-prop.md), with exact source
pins, independent delta review and integration changes recorded in the adoption
receipt above. Historical proposals and reviews remain frozen. No external
priority claim or generic cycle exclusion is asserted.
