# Post-Singleton AB-Bridge Exclusion — Theory Packet

## Task

Develop a structural generalization for bridge families of unbounded
interval-token count or support. Seek a useful classification

```math
\text{legal AB bridge}
\longrightarrow
\text{superlevel-interval/endpoint type}
\longrightarrow
\text{bounded-term congruence or cofactor obstruction}
```

that excludes a substantial infinite class or identifies a precise scalable
lemma whose statement is uniform in $\tau(L)$.

**Do not begin by classifying or excluding $\tau(L)=2$.** A result confined to
$\tau(L)=2$ does not answer this request. Rank two may be used only as a local
diagnostic, counterexample source, or illustration of a mechanism whose key
statement and proof step are formulated uniformly for unbounded $\tau(L)$ or
$s(L)$.

Do not run computations or generate numerical data. State proposed
computations only; repository-side agents will implement and reproduce them.

```math
[\mathrm P]=\text{proved},\quad
[\mathrm I]=\text{imported proved},\quad
[\mathrm C]=\text{conditional},\quad
[\mathrm O]=\text{open},\quad
[\mathrm H]=\text{non-binding hypothesis}.
```

$[\mathrm P/\mathrm I]$ denotes a proved consequence that invokes a proved
external import.

## 1. Cycle And Row Coordinates

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
```

```math
w\in\{0,1\}^n,
\qquad
u=|w|_1,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

A row is the set of binary words with fixed $(n,u)$.

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
X_i(w)=\frac{\rho_i(w)}D.
```

Here $T_w$ is the branch composition in word order and $\rho_i(w)$ is the
translation numerator of the $i$th cyclic rotation. The trivial positive
cycle is $\{1,2\}$; “nontrivial” excludes it.

Define the cyclic floor

```math
m(w)=\min_{0\le i<n}X_i(w).
```

For cyclic indices $j\pmod n$, define the cycle matrix by

```math
(A_wx)_j=2x_{j+1}-3^{w_j}x_j.
```

The branch equations are $A_wx=w$, and

```math
[\mathrm I]\qquad
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D).
```

```math
[\mathrm P/\mathrm I]\qquad
D\mid\rho_i\text{ for one }i
\Longleftrightarrow
D\mid\rho_i\text{ for every }i
\Longleftrightarrow
(X_i)_i\text{ is the prescribed integer cycle}.
```

Assume the AB strip

```math
z\le u<2z.
```

## 2. AB Bridge Coordinates

Put $A=10$ and $B=110$. The AB word contains $2z-u$ copies of $A$ and $u-z$
copies of $B$, cyclically ordered so that its odd-step gap word is the
lower-mechanical word

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\}.
```

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t.
```

The displayed root is the mechanical trough root. Thus

```math
m_A=\frac{M_{u,z}}D,
```

and

```math
[\mathrm I]\qquad m(w)\le m_A
```

for every word in the row (AB minimax).

Bridge heights:

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
P(t)=\left\lfloor\frac{tz}{u}\right\rfloor-L_t.
```

A legal $L$ therefore determines a cyclic gap word $\boldsymbol\gamma$, hence a binary word
$w(L)$; write $m(L)=m(w(L))$.

Canonical numerator and rooted loss:

```math
F(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
\qquad
\Delta(L)=M_{u,z}-F(L).
```

```math
[\mathrm P]\qquad
\Delta(L)
=
\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\Delta(L)\equiv M_{u,z}-D\pmod{2D}.
```

If $L\ne0$ and $p=\min\{t:L_t>0\}$, then

```math
[\mathrm P]\qquad
L_p=1,
\qquad
a_{p-1}=1,
\qquad
v_2(\Delta(L))
=
\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

Here $v_2$ is the $2$-adic valuation.

## 3. Green And Superlevel Structure

Let $A_i$ and $F_i(L)$ be the AB and bridge numerators at odd-step root
$i\pmod u$. Put

```math
\alpha_i=\frac{A_i}{D},
\qquad
x_i(L)=\frac{F_i(L)}D,
```

and

```math
y_i=2^{-L_i}x_i(L),
\qquad
Z_i=\alpha_i-y_i.
```

```math
[\mathrm P]\qquad
2^{a_i+1}Z_{i+1}
=
3Z_i+(1-2^{-L_i}).
```

With

```math
(\mathcal G_aZ)_i=2^{a_i+1}Z_{i+1}-3Z_i,
```

where indices are cyclic modulo $u$ and $\mathcal G_a^{-1}$ denotes the unique
cyclic inverse for $D>0$,

```math
[\mathrm P]\qquad
Z
=
\sum_{h\ge1}
2^{-h}\mathcal G_a^{-1}\mathbf1_{\{L\ge h\}}.
```

Each superlevel set $\{L\ge h\}$ is a union of cyclic intervals. Green response
therefore superposes exactly at the source level. The inverse gauge, cyclic
minimum, and divisibility do not separate automatically.

Singleton:

```math
L=e_p,
\qquad
\Delta(e_p)=\frac{\omega_p}{2}.
```

Here $e_p$ is the unit vector at phase $p$. For a cyclic phase interval $I$,
$\mathbf1_I$ is its indicator. Define the interval-token count

```math
\tau(L)
=
\sum_{h\ge1}
\#\{\text{cyclic interval components of }\{L\ge h\}\}.
```

Diagnostic sparse objects, not the requested theorem target, include

```math
L=\mathbf1_I,
\qquad
L=e_p+e_q,
\qquad
L=\mathbf1_I+\mathbf1_J
\quad(I,J\text{ nested or disjoint}),
```

subject always to bridge legality. The first has $\tau=1$; the latter two
typically have $\tau=2$. Token count is distinct from support size $|I|$.

## 4. Closed Singleton Theorem

```math
[\mathrm P/\mathrm I]\qquad
\boxed{\text{no legal singleton bridge encodes a nontrivial positive cycle}}
```

conditional only on the imported Barina $2^{71}$ verified basin.

### Noncoprime

For $d=\gcd(n,u)>1$:

```math
A_d=2^{n/d},
\qquad
B_d=3^{u/d},
\qquad
S_d=\sum_{j=0}^{d-1}A_d^jB_d^{d-1-j}.
```

```math
D=(A_d-B_d)S_d,
\qquad
M_{u,z}=S_dM_{u/d,z/d},
\qquad
\gcd(S_d,6)=1.
```

Singleton admissibility would force

```math
S_d\mid\frac{\omega_p}{2},
```

impossible.

### Coprime

Choose $q,k$ with $qu-kn=1$ and set

```math
\gamma=2^q3^{-k}\pmod D.
```

Here negative exponents denote inverses modulo $D$; $\gcd(D,6)=1$.

```math
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
```

For

```math
\delta=pz\bmod u,
\qquad
1\le\delta<z,
\qquad
m=z-\delta,
```

Knight reversal plus the singleton exchange gives

```math
\gamma^{\delta+1}-\gamma+1=0\pmod D,
```

equivalently

```math
2\gamma^m-2\gamma^{m-1}-3=0\pmod D.
```

Dual nonzero resultants satisfy

```math
R_\delta(u)
=
\operatorname{Res}_X
(X^{\delta+1}-X+1,X^u-2),
```

```math
V_m(z)
=
\operatorname{Res}_X
(2X^m-2X^{m-1}-3,2X^z-3).
```

```math
D\mid R_\delta(u),
\qquad
D\mid V_m(z),
```

with

```math
|R_\delta(u)|\le3^{\delta+1+u/2},
\qquad
|V_m(z)|\le5^m17^{z/2}\quad(m\ge2).
```

For $m=1$:

```math
D\mid5^z-3\cdot2^{z-1}.
```

Barina's verified basin means that every positive integer below $2^{71}$
reaches $\{1,2\}$. The cycle-product identity then places every hypothetical
nontrivial cycle in the cone

```math
\log_2 3<\frac nu<1.585.
```

On this cone, one of the applicable nonzero necessary integers satisfies

```math
\min(|R_\delta(u)|,|V_m(z)|)
<3\cdot2^{0.951n}.
```

Rhin–Simons–de Weger:

```math
D>10^{-3}n^{-13.3}2^n.
```

Divisibility is impossible for $n\ge3423$; the imported standalone cycle
bound excludes every nontrivial cycle for
$n\le114{,}208{,}327{,}603$, hence below that onset. In the
Rhin–Simons–de Weger display, $\log$ is natural logarithm; $\log_2$ elsewhere
has base $2$.

## 5. General Arithmetic Gates

### Noncoprime cofactor

```math
[\mathrm P]\qquad
D\mid F(L)
\Longrightarrow
S_d\mid\Delta(L)
\qquad(d=\gcd(n,u)>1).
```

For the singleton $L=e_p$, $\Delta$ is one $2$-$3$ monomial. For multiple
interval tokens it is a weighted sum and may cancel modulo $S_d$.

### Coprime Laurent polynomial

Define

```math
r_t=tz-u\left\lfloor\frac{tz}{u}\right\rfloor.
```

```math
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)}.
```

Negative powers are valid because
$\gamma\in(\mathbb Z/D\mathbb Z)^\times$.

```math
[\mathrm P]\qquad
F(L)
\equiv
\gamma^{n(u-1)}\mathcal P_L(\gamma)
\pmod D.
```

Hence

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\mathcal P_L(\gamma)\equiv0\pmod D.
```

This is lossless but has $u$ terms. Singleton closure uses Knight reversal to
compress its perturbation to complementary three-term polynomials.

## 6. Layer 2 Interfaces

Put

```math
\varepsilon=n-u\log_2 3>0,
\qquad
\sigma=\log_2\frac32.
```

For an arc with $L_{\mathrm{arc}}$ gap slots and $N_{\mathrm{arc}}$
mechanical one-increments:

```math
d_{\mathrm{arc}}
=
N_{\mathrm{arc}}-\sigma L_{\mathrm{arc}}.
```

```math
A_{\mathrm{cycle}}
=
\frac{3^u}{2^n}
=
2^{-\varepsilon},
\qquad
B_{\mathrm{arc}}
=
\frac{3^{L_{\mathrm{arc}}}}
{2^{L_{\mathrm{arc}}+N_{\mathrm{arc}}}}
=
2^{-d_{\mathrm{arc}}}.
```

```math
[\mathrm P]\qquad
A_{\mathrm{cycle}}<B_{\mathrm{arc}}<1
\Longleftrightarrow
0<d_{\mathrm{arc}}<\varepsilon.
```

The separate imported endpoint-root theorem uses a cyclic binary skeleton
$c=(c_0,\ldots,c_{r-1})$, not the bridge $L$. Put

```math
\rho_*
=
\frac{\log(4/3)}{\log(9/8)},
\qquad
\lambda_*=\rho_*-2,
\qquad
k_c=\sum_{j=0}^{r-1}c_j,
```

and define its lifted centered walk for $j\in\mathbb Z$ by

```math
C_0=0,
\qquad
C_{j+1}-C_j=c_{j\bmod r}-\lambda_*,
\qquad
C_{j+r}=C_j+(k_c-\lambda_*r).
```

For a cut $i\pmod r$, let

```math
N_i(\ell)
=
\sum_{a=1}^{\ell}c_{i-a\bmod r}
\qquad(1\le\ell<r),
```

and define

```math
\mu(i)
=
\min_{1\le\ell<r}
(\lambda_*\ell-N_i(\ell)).
```

Call $i$ a strict endpoint root when

```math
C_{i+r}<C_{i+t}
\qquad(0<t<r)
```

in the lifted walk. Then

```math
[\mathrm I]\qquad
i\text{ is a strict endpoint root}
\Longleftrightarrow
\mu(i)>0.
```

No theorem currently maps every general bridge, every $\tau(L)=2$ bridge, or
an actual minimizing coordinate into these Layer 2 arc/endpoint classes.

## 7. Cycle-Facing Support Gate

Let

```math
\Lambda_{n,u}=\frac{2^n}{3^u},
\qquad
S_u(\Lambda)=\sum_{j=0}^{u-1}\Lambda^{j/u},
\qquad
s(L)=\#\{t\in\{0,\ldots,u-1\}:L_t>0\},
```

and recall $m_A=M_{u,z}/D$. Define

```math
\beta_{\mathrm{basin}}
=
1-\frac{2^{71}}{m_A}.
```

Every hypothetical least-period nontrivial cycle bridge has
$\beta_{\mathrm{basin}}\ge0$ and satisfies

```math
[\mathrm P/\mathrm I]\qquad
\sum_{t:L_t>0}\omega_t
\le
2M_{u,z}\beta_{\mathrm{basin}},
```

and

```math
s(L)
<
4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}.
```

This can force bounded support on individual rows but is not a uniform
classification by $\tau(L)$ or $s(L)$.

## 8. Open Generalization Problem

Here $K$, $C$, $\mu_0>0$, and $\eta<1$ mean constants independent of $(n,u)$.
A mapped endpoint means a cut $i$ in a cyclic binary skeleton produced by an
explicit bridge-to-skeleton map, with $\mu(i)$ as in Section 6. Let the legal
bridge family $\mathcal F$ satisfy

```math
\sup_{L\in\mathcal F}\tau(L)=\infty
\qquad\text{or}\qquad
\sup_{L\in\mathcal F}s(L)=\infty.
```

Seek a theorem that does at least one of:

```math
\begin{aligned}
L\in\mathcal F
&\Longrightarrow
\text{a mapped endpoint }i\text{ with }\mu(i)\ge\mu_0,\\
L\in\mathcal F
&\Longrightarrow
0<|Q_L|<D\text{ and }D\mid Q_L,\\
L\in\mathcal F,\ \gcd(n,u)>1
&\Longrightarrow
S_d\nmid\Delta(L),\\
L\in\mathcal F
&\Longrightarrow
m(L)<2^{71}.
\end{aligned}
```

The desired result must cover unbounded $\tau(L)$ or $s(L)$, or give a uniform
reduction valid for every legal $L$. A rank-two theorem may appear only as a
supporting lemma.

## 9. Nonimports

```math
\begin{array}{ll}
\text{AB minimax alone}
&\not\Rightarrow\text{exclusion of a class defined by }\tau(L)\text{ or }s(L),\\
u\to\infty,\ \Lambda_{n,u}\to1^+:
\quad 1-\frac{m(e_p)}{m_A}=O(1/u)
&\not\Rightarrow m(e_p)<2^{71},\\
\text{Green source superposition}
&\not\Rightarrow\text{minimum or modular superposition},\\
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,D)
&\not\Rightarrow D\nmid F(L),\\
\text{generic residue randomness}
&\not\Rightarrow D\nmid F(L),\\
\text{Layer 2 endpoint identities}
&\not\Rightarrow\text{arbitrary-bridge coverage}.
\end{array}
```

## 10. Current Hypotheses For Critique

The following are not assumptions or preferred conclusions.

```math
[\mathrm H1]\qquad
L\in\mathcal F
\Longrightarrow
\begin{cases}
\text{a mapped endpoint }i\text{ with }\mu(i)\ge\mu_0>0,\\
\text{or}\\
\mathcal P_L(\gamma)\equiv H_L(\gamma)\pmod D
\text{ for }H_L=\sum_{j=1}^{J}h_jY^{v_j},\\
J\le K,\quad |h_j|\le C,\quad |v_j|\le Kn.
\end{cases}
```

```math
[\mathrm H2]\qquad
\gcd(n,u)=d>1,\quad
S_d\mid\Delta(L)
\text{ is impossible when }
L=\sum_{j=1}^{r}\mathbf1_{I_j},\quad r\ge1,
\text{ and the }I_j\text{ are pairwise nested or disjoint}.
```

```math
[\mathrm H3]\qquad
L\in\mathcal F\text{ and Layer 2 endpoint classes compress }
\mathcal P_L
\text{ to }Q_L\in\mathbb Z\setminus\{0\},
\quad D\mid Q_L,
\quad |Q_L|\le2^{\eta n},
\quad \eta<1
\text{ independent of }(n,u).
```

The central problem is a uniform word/bridge-to-geometry statement that
compresses the $u$-term Laurent obstruction. Direct iteration of the
singleton/Knight calculation is unlikely to retain bounded-term compression
for unbounded $\tau(L)$; do not make rank two the primary program.
