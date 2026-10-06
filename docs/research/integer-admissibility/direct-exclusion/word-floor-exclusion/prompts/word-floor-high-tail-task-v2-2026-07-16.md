# Word-Floor Exclusion — Theory Packet

## Task

Advance deterministic word-floor exclusion beyond the proved classes below.
Seek the strongest correct theorem separating a basin-controlled class from a
sharply described high-floor remainder. Replace the present coordinates if a
stronger formulation is available.

Do not run computations, numerical searches, or data generation. State a
proposed computation and its falsification target only; repository-side agents
will implement and reproduce accepted probes.

```math
[\mathrm P]=\text{proved},\quad
[\mathrm I]=\text{imported proved},\quad
[\mathrm C]=\text{conditional},\quad
[\mathrm O]=\text{open},\quad
[\mathrm E]=\text{finite sampled evidence}.
```

## 1. Row And Floor

```math
w\in\{0,1\}^n,
\qquad
u=|w|_1,
\qquad
z=n-u.
```

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
\qquad
T_w=T_{w_{n-1}}\circ\cdots\circ T_{w_0}.
```

```math
D=2^n-3^u>0,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}>1.
```

```math
2^nT_w(x)=3^ux+\rho(w).
```

```math
w^{(i)}=\text{phase-}i\text{ cyclic rotation of }w,
\qquad
\rho_i(w)=\rho(w^{(i)}).
```

```math
[w]=\{w^{(i)}:0\le i<n\},
\qquad
\rho_{\min}(w)=\min_{0\le i<n}\rho_i(w),
\qquad
m(w)=\frac{\rho_{\min}(w)}D.
```

Here $[w]$ is the necklace of $w$.

For

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1})\in\mathbb Z_{\ge0}^u,
\qquad
\sum_i \gamma_i=z,
```

define the gap-encoded necklace

```math
w(\boldsymbol\gamma)
=
[1 0^{\gamma_0}1 0^{\gamma_1}\cdots1 0^{\gamma_{u-1}}].
```

```math
[\mathrm I]\qquad
D\mid\rho_i(w)\text{ for one }i
\Longleftrightarrow
D\mid\rho_i(w)\text{ for every }i.
```

This divisibility is integer admissibility; then
$X_i(w)=\rho_i(w)/D\in\mathbb Z_{>0}$ is the prescribed positive integer
cycle profile.

```math
X_{\mathrm{IA}}=2^{71}.
```

```math
[\mathrm I]\qquad
\min_iX_i(w)<X_{\mathrm{IA}}
\Longrightarrow
[w]\text{ is not a nontrivial positive integer cycle}.
```

## 2. AB Baseline

Assume

```math
z\le u<2z.
```

```math
A=10,
\qquad
B=110.
```

```math
r_A=2z-u,
\qquad
r_B=u-z.
```

The AB necklace has $r_A$ copies of $A$ and $r_B$ copies of $B$; its exact
gap encoding is defined below.

```math
[\mathrm P]\qquad
m_A:=m(w_A)
=
\max_{|w|=n,\ |w|_1=u}m(w).
```

```math
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,1\}.
```

Here and below $0\le t<u$ unless another range is displayed.

The vector $a=(a_0,\ldots,a_{u-1})$ defines the lower-mechanical zero-gap
orientation of the AB necklace:

```math
w_A:=w(a).
```

```math
\omega_t
=
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
```

```math
M_{u,z}
=
\sum_{t=0}^{u-1}\omega_t
=
Dm_A.
```

## 3. Canonical Bridge

```math
L=(L_0,\ldots,L_u),
\qquad
L_0=L_u=0.
```

```math
L\text{ legal}
\Longleftrightarrow
L_t\in\mathbb Z_{\ge0},
\quad
L_{t+1}\le L_t+a_t
\quad(0\le t<u).
```

```math
[\mathrm P]\qquad
\gamma_t(L)=a_t+L_t-L_{t+1}.
```

Thus

```math
\boldsymbol\gamma(L)\in\mathbb Z_{\ge0}^u,
\qquad
\sum_{t=0}^{u-1}\gamma_t(L)=z.
```

```math
[\mathrm P]\qquad
L=0
\Longrightarrow
w(L)=w_A
\text{ and }w_A\text{ is not a nontrivial least-period positive integer cycle}.
```

For odd-step root $i$:

```math
P_i(t)=\sum_{r=0}^{t-1}\gamma_{i+r}
\quad\text{(cyclic indices)}.
```

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}
2^{t+P_i(t)}3^{u-1-t}.
```

```math
[\mathrm P]\qquad
F_i(\boldsymbol\gamma(L))=\rho_i(w(L)).
```

where $w(L)$ is the binary necklace encoded by $\boldsymbol\gamma(L)$.

```math
[\mathrm P]\qquad
2^{\gamma_i+1}F_{i+1}=3F_i+D.
```

```math
m(L):=m(w(L))=\frac1D\min_iF_i(\boldsymbol\gamma(L)).
```

At root $0$:

```math
F_0(L):=F_0(\boldsymbol\gamma(L))
=
\sum_{t=0}^{u-1}\omega_t2^{-L_t}.
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
M_{u,z}-F_0(L)
=
\sum_{t=0}^{u-1}\omega_t(1-2^{-L_t}).
```

```math
[\mathrm P]\qquad
D\mid F_0(L)
\Longleftrightarrow
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}.
```

```math
[\mathrm P]\qquad
M_{u,z}-\rho_{\min}(w(L))
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(L),
\qquad
\Delta_{\mathrm{rot}}(L)\ge0.
```

## 3A. Proved Constrained-$\rho$ Import Capsule

Do not rederive the claims in this capsule. Use them under their displayed
hypotheses and begin beyond their closure boundary.

Weighted canonical-root structure:

```math
[\mathrm P]\qquad
L_t\ge h\text{ on }I
\Longrightarrow
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\ge
(1-2^{-h})\sum_{t\in I}\omega_t.
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
```

If $L\ne0$ and $p=\min\{t\ge1:L_t>0\}$, then

```math
[\mathrm P]\qquad
L_{p-1}=0,
\quad
L_p=1,
\quad
a_{p-1}=1,
```

and

```math
[\mathrm P]\qquad
\min_{L\ne0}\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
\min_{1\le p<u,\ a_{p-1}=1}\frac{\omega_p}{2}.
```

Every legal singleton is primitive, and canonical maximum-plateau rerooting
preserves the singleton family. For every nonzero legal bridge, R16 gives

```math
e=v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)
=p+\sum_{t=0}^{p-1}\gamma_t
=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

Writing

```math
r_{u,z}=(M_{u,z}-D)\bmod 2D=2r_0,
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}=2(r_0+jD),
```

R17 states, for $e\ge1$ and
$\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e}$,

```math
j\equiv \eta_e^{\mathrm{band}}+2^{e-1}\pmod{2^e}.
```

It also excludes $p=1$ and pins every integer candidate
$x=F_0(L)/D$ to

```math
x\equiv D^{-1}M_{u,z}\pmod{2^e}.
```

Cycle-facing support:

```math
\beta_{\mathrm{basin}}
=
1-\frac{X_{\mathrm{IA}}}{m_A}.
```

For a hypothetical cycle row with $m_A\ge X_{\mathrm{IA}}$:

```math
[\mathrm C]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+\Delta_{\mathrm{rot}}(L)
\le
D(m_A-X_{\mathrm{IA}}),
```

where the status is conditional only on the imported verified basin. Hence

```math
[\mathrm C]\qquad
\sum_{t:L_t>0}\omega_t
\le
2M_{u,z}\beta_{\mathrm{basin}},
\qquad
|\{t:L_t>0\}|
<
4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}.
```

The exact cyclic singleton response R34 and the Green results R35--R36 are
available; Sections 4--5 state the Green interface needed here.

Singleton arithmetic front:

- $[\mathrm P]$ R37--R39 reduce every coprime legal singleton to the two
  complementary Knight polynomials. With $qu-kn=1$,
  $\gamma=2^q3^{-k}\pmod D$, and
  $\delta=pz\bmod u$, legality is $1\le\delta<z$ and admissibility requires

  ```math
  \gamma^{\delta+1}-\gamma+1\equiv0\pmod D.
  ```

- $[\mathrm P]$ R42 excludes every noncoprime singleton exactly.
- $[\mathrm P]$ R43 supplies nonzero dual resultant divisors with uniform
  Mahler-measure bounds.
- $[\mathrm C]$ R44 excludes every coprime singleton using the imported
  Barina $2^{71}$ basin and the finite cycle-length theorem.
- $[\mathrm C]$ R45 therefore excludes every legal singleton bridge from a
  nontrivial positive integer cycle.

Beyond singleton rank, the current exact arithmetic interfaces are:

```math
d=\gcd(n,u)>1,
\quad
A=2^{n/d},
\quad
B=3^{u/d},
\quad
S_d=\sum_{j=0}^{d-1}A^jB^{d-1-j}.
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longrightarrow
S_d\mid\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
```

(R46, with $D=(2^{n/d}-3^{u/d})S_d$), and, for $\gcd(n,u)=1$,

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\sum_{t=0}^{u-1}
\gamma^{-(r_t+uL_t)}
\equiv0\pmod D,
\qquad
r_t=tz\bmod u
```

(R47). The Laurent sum has $u$ terms before structural compression.

The active open tail is therefore nonsingleton. Do not propose a general
singleton residue scan or treat singleton exclusion as open.

## 4. Green Gauge

```math
A_i=F_i(a),
\qquad
\alpha_i=\frac{A_i}{D},
\qquad
x_i(L)=\frac{F_i(\boldsymbol\gamma(L))}D.
```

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

```math
(\mathcal G_aZ)_i
=
2^{a_i+1}Z_{i+1}-3Z_i.
```

Indices are cyclic modulo $u$. The operator $\mathcal G_a$ acts on
$\mathbb R^u$.

```math
[\mathrm P]\qquad
\mathcal G_a^{-1}\text{ exists and maps nonzero nonnegative vectors to
strictly positive vectors}.
```

For $0\le p<u$, let $e_p$ be the $p$-th standard basis vector, and let
$\mathbf1_{\{L\ge h\}}$ have phase-$p$ entry $1$ exactly when $L_p\ge h$.

```math
[\mathrm P]\qquad
Z
=
\sum_{h\ge1}
2^{-h}\mathcal G_a^{-1}\mathbf1_{\{L\ge h\}}.
```

```math
Z^{(p)}=\frac12\mathcal G_a^{-1}e_p,
\qquad
\pi_i(p)=\frac{2Z_i^{(p)}}{\alpha_i}.
```

```math
[\mathrm P]\qquad
\pi_i(p)>0,
\qquad
\sum_{p=0}^{u-1}\pi_i(p)=1.
```

```math
S_u(\Lambda)
=
\sum_{t=0}^{u-1}\Lambda^{t/u}.
```

```math
[\mathrm P]\qquad
\pi_i(p)
<
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}.
```

## 5. Dyadic-Mass Ceiling

```math
Q_2(L)
=
\sum_{p=0}^{u-1}2^{-L_p}.
```

```math
[\mathrm P]\qquad
\frac{m(L)}{m_A}
\le
\sum_{p=0}^{u-1}2^{-L_p}\pi_0(p)
<
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L).
```

Since $S_u(\Lambda)\ge u$ and $n\le2u$:

```math
[\mathrm P]\qquad
\frac{m(L)}{m_A}
<
\frac{8\Lambda_{n,u}}nQ_2(L).
```

The audited sharpening W8 is

```math
[\mathrm P]\qquad
\pi_0(t)=\frac{\omega_t}{M_{u,z}},
```

and, for $d=\gcd(u,z)$,

```math
[\mathrm P]\qquad
\max_t\pi_0(t)
\le
2^{1-d/u}
\frac{\Lambda_{n,u}^{(u-1)/u}}
{S_u(\Lambda_{n,u})}.
```

Hence

```math
[\mathrm P]\qquad
\frac{m(L)}{m_A}
<
\frac{4\Lambda_{n,u}}nQ_2(L).
```

For a class $\mathcal C$ of legal bridges with $Q_2(L)\le K$ for every
$L\in\mathcal C$, where $K\ge0$:

```math
\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}m_AK
<
X_{\mathrm{IA}}
\Longrightarrow
\mathcal C\text{ excluded}.
```

## 6. Low-Height Counts

```math
N_h(L)
=
|\{p:0\le p<u,\ L_p<h\}|.
```

```math
[\mathrm P]\qquad
Q_2(L)
=
\sum_{h\ge1}2^{-h}N_h(L).
```

For integers $H\ge1$ and $1\le J\le u$, if $N_H(L)\le J$:

```math
[\mathrm P]\qquad
Q_2(L)
\le
J+(u-J)2^{-H}.
```

For $H=\lceil\log_2u\rceil+s$ with $s\in\mathbb Z_{\ge0}$:

```math
[\mathrm P]\qquad
Q_2(L)\le J+2^{-s}.
```

```math
[\mathrm P]\qquad
\frac{m(L)}{m_A}
<
\frac{8\Lambda_{n,u}}n(J+2^{-s}).
```

W9 gives the exact weighted version. For
$\mu_0(E)=\sum_{t\in E}\pi_0(t)$ and $E_h=\{t:L_t<h\}$,

```math
[\mathrm P]\qquad
\sum_t\pi_0(t)2^{-L_t}
=
\sum_{h\ge1}2^{-h}\mu_0(E_h).
```

Thus $\mu_0(E_H)\le\eta$ implies
$m(L)/m_A\le\eta+(1-\eta)2^{-H}$, with the converse
$\mu_0(E_H)\ge(\kappa-2^{-H})/(1-2^{-H})$ whenever the weighted root score
is at least $\kappa>2^{-H}$.

```math
[\mathrm O]\qquad
N_{\lceil\log_2u\rceil+s}(L)>J
\Longrightarrow
\text{no present structural classification}.
```

## 7. Run-Count Ceiling

Let $k$ be the number of cyclic one-runs of $w$, so
$1\le k\le\min(u,z)$.

```math
S_k(\Lambda)
=
\sum_{j=0}^{k-1}\Lambda^{j/k}.
```

```math
[\mathrm P]\qquad
\rho_{\min}(w)
\le
3^uS_k(\Lambda_{n,u}).
```

```math
[\mathrm P]\qquad
m(w)
\le
\frac{S_k(\Lambda_{n,u})}{\Lambda_{n,u}-1}.
```

```math
[\mathrm P]\qquad
\frac{m(w)}{m_A}
<
\frac{6S_k(\Lambda_{n,u})}{S_u(\Lambda_{n,u})}.
```

For bounded $\Lambda_{n,u}$:

```math
k=o(u)
\Longrightarrow
\frac{m(w)}{m_A}=O(k/u)=o(1).
```

```math
[\mathrm O]\qquad
k=\Theta(u).
```

W10 connects this coordinate to bridge mass:

```math
[\mathrm P]\qquad
Q_2(L)<4k.
```

More exactly, if the staircase $G_t=\lfloor tz/u\rfloor-L_t$ has plateau
heads $r_j$ and lengths $\ell_j$, then

```math
[\mathrm P]\qquad
\sum_t\pi_0(t)2^{-L_t}
=
3\sum_{j=1}^k
\pi_0(r_j)2^{-L_{r_j}}
\left(1-(2/3)^{\ell_j}\right).
```

## 8. Exact Endpoint Families

Two one-runs:

```math
r,s,t,v\in\mathbb Z_{>0}.
```

```math
w=[1^r0^s1^t0^v],
\qquad
u=r+t,
\qquad
z=s+v.
```

```math
R(r,s,t)
=
3^u-2^r3^t+2^{r+s}(3^t-2^t).
```

```math
[\mathrm P]\qquad
\rho_{\min}(w)
=
\min\{R(r,s,t),R(t,v,r)\}.
```

```math
[\mathrm P]\qquad
\rho_{\min}(w)
\le
3^u(1+\sqrt{\Lambda_{n,u}}).
```

One one-run:

```math
[\mathrm P]\qquad
\rho_{\min}(1^u0^z)=3^u-2^u.
```

```math
[\mathrm P]\qquad
m(1^u0^z)
=
\frac{3^u-2^u}{D}
=
\min_{|w|=n,\ |w|_1=u}m(w).
```

## 9. Near-AB Endpoint

Legal singleton:

```math
L=e_p,
\qquad
1\le p<u,
\qquad
a_{p-1}=1.
```

```math
[\mathrm P]\qquad
m(e_p)
>
m_A\left(
1-
\frac{2\Lambda_{n,u}}{S_u(\Lambda_{n,u})}
\right).
```

For $u\to\infty$ and $\Lambda_{n,u}\to1^+$:

```math
[\mathrm P]\qquad
0<
\frac{m_A-m(e_p)}{m_A}
=
O(1/u).
```

```math
[\mathrm C]\qquad
\text{all legal singleton bridges are excluded by R45}.
```

## 10. Finite Evidence

“Uniform fixed-weight” means uniform sampling from
$\{w\in\{0,1\}^n:|w|_1=u\}$ at each declared row; $L$ is the legal bridge
representation used in Sections 3–6.

Uniform fixed-weight samples through $n=10^6$:

```math
[\mathrm E]\qquad
\operatorname{median}\!\left(\frac{m(w)}{m_A}\right)
\approx
\frac{25}{n}.
```

Uniform samples through $n=1024$:

```math
[\mathrm E]\qquad
\operatorname{corr}\!\left(\frac{m(w)}{m_A},Q_2(L)\right)
\in[0.99922,0.99970].
```

```math
[\mathrm E]\qquad
\operatorname{median}
\left(
\frac{u m(w)}{m_AQ_2(L)}
\right)
\in[0.98314,0.99547].
```

No population, worst-case, or cycle-word inference.

## 11. Nonimports

```math
\begin{array}{ll}
m_A=\max m(w)
&\not\Rightarrow\text{integer admissibility of }w_A,\\
m(w)/m_A=O(1/n)
&\not\Rightarrow m(w)<X_{\mathrm{IA}},\\
(m_A-m(w))/m_A=O(1/n)
&\not\Rightarrow m(w)/m_A=O(1/n),\\
Q_2(L)\text{ large}
&\not\Rightarrow m(L)\text{ large},\\
\text{sample quantiles}
&\not\Rightarrow\text{deterministic ceiling}.
\end{array}
```

## 12. Open Problem

The decomposition must begin beyond the proved singleton closure. Its hard
remainder contains only nonsingleton bridges and should interface with R46 or
R47 whenever arithmetic structure is invoked.

```math
\mathcal W_{n,u}
=
\{w\in\{0,1\}^n:|w|_1=u\}/\text{cyclic rotation}.
```

```math
\boxed{
\text{Find a deterministic structural decomposition}
\quad
\mathcal W_{n,u}=\mathcal B_{n,u}\sqcup\mathcal H_{n,u}
}
```

such that

```math
f:\mathbb N^2\longrightarrow\mathbb R_{\ge0}
\quad\text{is explicit},
```

```math
[\mathrm O]\qquad
w\in\mathcal B_{n,u}
\Longrightarrow
m(w)\le m_A f(n,u)
```

with an explicit basin predicate

```math
m_Af(n,u)<X_{\mathrm{IA}},
```

and

```math
[\mathrm O]\qquad
\mathcal H_{n,u}
\text{ has a precise deterministic structural classification}.
```
