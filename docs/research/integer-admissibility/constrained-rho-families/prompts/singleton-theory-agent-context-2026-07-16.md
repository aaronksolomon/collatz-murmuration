# Singleton Bridge Exclusion — Theory Packet

Date: 2026-07-16  
Audience: research mathematician; no repository access

Status: superseded by R42–R45; retained as the compact pre-closure packet that
elicited the dual-resultant proof. Do not reuse as current status.

## Task

Advance singleton-bridge exclusion. Audit the fixed-$m$ resultant/gcd route and
the Layer 2 boundary-distance route; replace either if a stronger uniform
obstruction is available.

Do not run computations or generate numerical data. State proposed
computations only; repository-side agents will implement and reproduce them.

```math
[\mathrm P]=\text{proved},\quad
[\mathrm I]=\text{imported proved},\quad
[\mathrm C]=\text{conditional},\quad
[\mathrm O]=\text{open},\quad
[\mathrm E]=\text{finite exact evidence}.
```

## 1. Row And Cycle Coordinates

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

```math
2^nT_w(x)=3^ux+\rho(w),
\qquad
X_i(w)=\frac{\rho_i(w)}D.
```

```math
[\mathrm I/P]\qquad
\operatorname{SNF}(A_w)=\operatorname{diag}(1,\ldots,1,|D|)
\Longrightarrow
\mathbb Z^n/A_w\mathbb Z^n\simeq\mathbb Z/|D|\mathbb Z
\Longrightarrow
D\mid\rho_i\text{ for one }i
\Longleftrightarrow
D\mid\rho_i\text{ for all }i
\Longleftrightarrow
(X_i)_i\text{ is the prescribed integer cycle}.
```

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1})\in\mathbb Z_{\ge0}^u,
\qquad
\sum_i \gamma_i=z.
```

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
\qquad
2^{\gamma_i+1}F_{i+1}=3F_i+D.
```

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma),
\qquad
m(\boldsymbol\gamma)=\frac{\rho_{\min}([\boldsymbol\gamma])}D.
```

```math
[\mathrm P]\qquad
\text{least-period cycle}\Longrightarrow\text{primitive necklace}.
```

## 2. AB Baseline

Assume

```math
z\le u<2z.
```

```math
A=10,
\qquad
B=110,
\qquad
w_A=\text{upper-mechanical }A/B\text{ necklace}.
```

```math
[\mathrm P]\qquad
m_A:=m(w_A)=\max_{|w|=n,\ |w|_1=u}m(w).
```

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
M_{u,z}=\sum_{t=0}^{u-1}\omega_t
=
Dm_A.
```

```math
[\mathrm P]\qquad
L=0
\Longrightarrow
\begin{cases}
\gcd(n,u)=1:&\text{Knight high-cycle exclusion},\\
\gcd(n,u)>1:&\text{imprimitive}.
\end{cases}
```

Knight: K. Knight, “Collatz high cycles do not exist,” *Discrete Mathematics*
349(3), 2026, 114812.

## 3. Bridge Algebra

```math
L_t
=
\left\lfloor\frac{tz}{u}\right\rfloor-P(t),
\qquad
L_0=L_u=0.
```

```math
[\mathrm P]\qquad
\gamma_t=a_t+L_t-L_{t+1}.
```

```math
L\text{ legal}
\Longleftrightarrow
L_t\in\mathbb Z_{\ge0},
\quad
L_{t+1}\le L_t+a_t,
\quad
L_0=L_u=0.
```

```math
F(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t}.
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
M_{u,z}-F(L)
=
\sum_{t=0}^{u-1}\omega_t(1-2^{-L_t}).
```

```math
[\mathrm P]\qquad
D\mid F(L)
\Longleftrightarrow
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\equiv M_{u,z}-D\pmod{2D}.
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
```

If

```math
p=\min\{t:L_t>0\},
```

then

```math
[\mathrm P]\qquad
L_p=1,
\quad
a_{p-1}=1,
\quad
v_2(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L))
=
\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

```math
[\mathrm P]\qquad
p=1\Longrightarrow\text{inadmissible}.
```

```math
[\mathrm P]\qquad
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+
\Delta_{\mathrm{rot}}(L),
\qquad
\Delta_{\mathrm{rot}}\ge0.
```

## 4. Singleton

```math
L=e_p,
\qquad
1\le p<u,
\qquad
a_{p-1}=1.
```

```math
\boldsymbol\gamma=a-e_{p-1}+e_p,
\qquad
01\longmapsto10.
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(e_p)=\frac{\omega_p}{2},
\qquad
e_p\text{ primitive}.
```

Let

```math
d_0=\gcd(u,z),
\qquad
u_0=u/d_0.
```

```math
[\mathrm P]\qquad
\mathcal P_p
=
\{r:1\le r<u,\ r\equiv p\pmod{u_0}\},
\qquad
p^*=\max\mathcal P_p.
```

## 5. Complete Singleton Response

```math
A_i=F_i(a),
\qquad
G_i=F_i(\boldsymbol\gamma),
\qquad
r_i=(p-i)\bmod u.
```

For $i\ne p$:

```math
E_i^{(p)}
=
2^{r_i+P_i^a(r_i)-1}3^{u-1-r_i}.
```

```math
[\mathrm P]\qquad
G_i=A_i-E_i^{(p)}
\quad(i\ne p),
\qquad
G_p=2A_p-3^{u-1}>A_p.
```

```math
h_i=A_i-M_{u,z},
\qquad
C_i^{(p)}=E_i^{(p)}-h_i.
```

```math
[\mathrm P]\qquad
M_{u,z}-\rho_{\min}([e_p])
=
\max_{i\ne p}C_i^{(p)}.
```

```math
[\mathrm P]\qquad
\Delta_{\mathrm{rot}}(e_p)
=
\max_{i\ne p}C_i^{(p)}
-
\frac{\omega_p}{2}.
```

For $i\notin\{p-1,p\}$:

```math
2^{a_i+1}E_{i+1}^{(p)}=3E_i^{(p)}.
```

```math
C_{i+1}^{(p)}
=
\begin{cases}
(3C_i^{(p)}-M_{u,z}-D)/2,&a_i=0,\\
(3C_i^{(p)}+M_{u,z}-D)/4,&a_i=1.
\end{cases}
```

```math
[\mathrm O]\qquad
\operatorname*{argmax}_{i\ne p}C_i^{(p)}
\text{ not uniformly classified}.
```

## 6. Green Gauge

```math
\alpha_i=\frac{A_i}{D},
\qquad
x_i(L)=\frac{F_i(\boldsymbol\gamma)}D,
\qquad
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
\alpha_i=2\sum_pZ_i^{(p)},
\qquad
\pi_i(p)=\frac{2Z_i^{(p)}}{\alpha_i}.
```

```math
[\mathrm P]\qquad
\frac{x_i(e_p)}{\alpha_i}
=
1-\frac{\pi_i(p)}2
\quad(i\ne p),
\qquad
\frac{x_p(e_p)}{\alpha_p}
=
2-\pi_p(p)>1.
```

```math
[\mathrm P]\qquad
m(e_p)>\frac{m_A}{2}.
```

```math
\Lambda_{n,u}=\frac{2^n}{3^u},
\qquad
S_u(\Lambda)=\sum_{t=0}^{u-1}\Lambda^{t/u}.
```

```math
[\mathrm P]\qquad
0<
\frac{m_A-m(e_p)}{m_A}
<
\frac{2\Lambda_{n,u}}{S_u(\Lambda_{n,u})}
=
O(1/u)
```

for $u\to\infty$, $\Lambda_{n,u}\to1^+$.

## 7. Integer Supply

For every fixed $\alpha>0$, sufficiently large integer-cycle candidates at
the canonical root satisfy

```math
0<X_{r_{\mathrm{AB}}}<2^{B(n)},
\qquad
B(n)\ge\alpha n,
```

with zero triangular-address tail. $[\mathrm P]$

Quarter choice:

```math
B(n)=\left\lceil\frac n4\right\rceil,
\qquad
X_B=r_2(w_B\cdots w_{n-1}).
```

For cap-valid $W=UV$:

```math
\mathcal C(W)=(R(W),H(W)).
```

No lift:

```math
[\mathrm P]\qquad
\mathcal C(UV)=(R(U),H(V)).
```

Candidate prefix $P$, length $B$, one-count $k$:

```math
\rho(P)=\Xi(U,V)
=
2^BR(U)-3^kH(V).
```

Mechanical prefix numerator $A$:

```math
[\mathrm P]\qquad
0<\Xi(U,V)<A,
\qquad
K_B=A-\Xi(U,V).
```

Rank one:

```math
[\mathrm P]\qquad
K_B
=
2^{p+\lfloor pz/u\rfloor-1}
3^{k-1-p}.
```

```math
[\mathrm O]\qquad
\text{uniform quarter onset and compressed no-lift exclusion}.
```

## 8. Coprime Knight Polynomial

Assume

```math
\gcd(n,u)=1.
```

Choose

```math
1\le q<n,
\qquad
qu-kn=1,
\qquad
\gamma=2^q3^{-k}\pmod D.
```

```math
[\mathrm P]\qquad
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
```

For legal $p$:

```math
\delta
=
np-u\left\lfloor\frac{np}{u}\right\rfloor
=
pz\bmod u.
```

```math
[\mathrm P]\qquad
p\text{ legal}
\Longleftrightarrow
1\le\delta<z,
\qquad
p\mapsto\delta
\text{ bijects legal phases with }
\{1,\ldots,z-1\}.
```

```math
[\mathrm P]\qquad
\gamma^{\delta+1}-\gamma+1
\equiv0\pmod D.
```

```math
m=z-\delta,
\qquad
1\le m<z.
```

```math
[\mathrm P]\qquad
P_m(\gamma)
:=
2\gamma^m-2\gamma^{m-1}-3
\equiv0\pmod D.
```

```math
\deg_{\min}
=
\min(\delta+1,z-\delta)
\le
\left\lceil\frac z2\right\rceil.
```

## 9. Closed Branch $\delta=1$

```math
\gamma^2-\gamma+1=0\pmod D.
```

For $r\mid D$:

```math
\gamma^6=1
\Longrightarrow
r\mid\gcd(2^6-1,3^6-1)=7
\Longrightarrow
D=7^a.
```

```math
2^n-3^u=7^a
\pmod3
\Longrightarrow
n\equiv0\pmod2.
```

```math
\gamma=3
\Longrightarrow
(u,n)\equiv(2,1)\pmod6.
```

```math
\gamma=5
\Longrightarrow
(u,n)\equiv(4,5)\pmod6.
```

```math
[\mathrm P]\qquad
\boxed{\delta=1\text{ impossible}.}
```

## 10. Fixed-$m$ Resultants

```math
U_m(u)
=
\operatorname{Res}_X(P_m(X),X^u-2).
```

```math
V_m(z)
=
\operatorname{Res}_X(P_m(X),2X^z-3).
```

```math
[\mathrm P]\qquad
D\mid U_m(u),
\qquad
D\mid V_m(z),
\qquad
D\mid\gcd(U_m(u),V_m(z)).
```

For $m=1$:

```math
\gamma=\frac52\pmod D.
```

```math
[\mathrm P]\qquad
D
\mid
\gcd\!\left(
5^u-2^{u+1},
5^n-3\cdot2^n
\right).
```

## 11. Layer 2 Import

```math
\varepsilon
=
n-u\log_2 3
=
z-u\log_2\frac32
>0,
\qquad
A_{\mathrm{cyc}}
=
\frac{3^u}{2^n}
=
2^{-\varepsilon}.
```

For source-to-cut arc: $L$ mechanical gap slots, $N$ one-increments.

```math
\sigma=\log_2\frac32,
\qquad
d=N-\sigma L,
\qquad
B=\frac{3^L}{2^{L+N}}=2^{-d}.
```

```math
[\mathrm P]\qquad
A_{\mathrm{cyc}}<B<1
\Longleftrightarrow
0<d<\varepsilon.
```

```math
0<\varepsilon<1
\Longrightarrow
N=\lceil\sigma L\rceil.
```

```math
K_h(k)
=
R_{k+1\to2}
-
\mu R_{k+1\to s_h}.
```

```math
K_h(k)
=
\begin{cases}
R_{k+1\to2}(1-\mu R_{2\to s_h}),
&k+1\in(s_h\to2),\\
R_{k+1\to s_h}(A_{\mathrm{cyc}}/R_{2\to s_h}-\mu),
&k+1\in(2\to s_h).
\end{cases}
```

Constant sign on each arc. $[\mathrm P]$

```math
[\mathrm O]\qquad
\operatorname*{argmax}_{i\ne p}C_i^{(p)}
\subseteq
\{i:0<d_i<\varepsilon\}
\cup
\{\text{bounded seam/contact exceptions}\}.
```

Endpoint-root clearance:

```math
\mu(i)
=
\min_{1\le L<m}
(\lambda_*L-N_i(L)).
```

```math
[\mathrm P]\qquad
i\text{ strict endpoint root}
\Longleftrightarrow
\mu(i)>0.
```

```math
[\mathrm C]\qquad
\text{parent-anchor Farey/top-cut extraction proved;}
\quad
\text{canonical integration audit pending;}
\quad
\text{no arbitrary-singleton import}.
```

Targets:

```math
[\mathrm O]\qquad
\text{cycle-compatible singleton}
\Longrightarrow
\min(\delta,z-\delta)\le C,
```

or

```math
[\mathrm O]\qquad
\min(\delta,z-\delta)
\in
\{\text{finitely many row-return families}\}.
```

## 12. Candidate Closure

```math
G_{n,u}
=
\gcd\!\left(
5^u-2^{u+1},
5^n-3\cdot2^n
\right).
```

```math
[\mathrm O]\qquad
\log G_{n,u}=o(n)
\quad\text{uniformly for}\quad
\frac nu\to\log_2 3.
```

```math
[\mathrm I]\qquad
D
\ge
\frac{2^{n-1}}{n^c},
\qquad
\log D=n\log2-O(\log n).
```

```math
D\mid G_{n,u}
\quad+\quad
\log G_{n,u}=o(n)
\quad\Longrightarrow\quad
m=1\text{ excluded above a finite front}.
```

Fixed $m$:

```math
[\mathrm O]\qquad
\log\gcd(U_m(u),V_m(z))=o(n)
```

outside common recurrence factors / exceptional subtori.

Audit:

```math
\begin{gathered}
\text{two indices }(u,z),\quad
n=u+z,\quad
n/u\to\log_2 3,\\
\text{root-of-unity ratios},\quad
\text{recurrence degeneracy},\quad
\text{shared factors},\\
S\text{-unit exceptional subtori},\quad
\text{uniformity},\quad
\text{effectivity}.
\end{gathered}
```

Noncoprime rows:

```math
d_0=\gcd(n,u)>1.
```

```math
[\mathrm O]\qquad
\text{derive quotient-Knight residual modulo }
2^{n/d_0}-3^{u/d_0};
\quad
\text{no assumed singleton descent}.
```

## 13. Finite Evidence

```math
[\mathrm E]\qquad
2\le n\le18:
\quad
26911\text{ necklaces},
\quad
9\text{ admissibility hits, all repetitions of }\{1,2\},
\quad
0\text{ nontrivial hits}.
```

```math
n=2:\quad w=10,\quad D=1,
\quad\text{the unique primitive admissibility hit }\{1,2\}.
```

```math
[\mathrm E]\qquad
26\text{ audited AB-strip rows with positive primitive loss}:
\quad
\min\Delta_{\mathrm{AB}}^{\mathrm{root}}
\text{ attained by a singleton}.
```

No asymptotic inference.

## 14. Nonimports

```math
\begin{array}{ll}
\text{AB minimax} & \not\Rightarrow\text{near-AB exclusion},\\
O(1/u)\text{ Green loss} & \not\Rightarrow\text{finite-basin entry},\\
\operatorname{SNF}(A_w) & \not\Rightarrow D\nmid\rho(w),\\
\text{generic residue randomness} & \not\Rightarrow\text{singleton nonattainment},\\
\text{finite-field enumeration} & \not\Rightarrow\text{uniform exclusion},\\
\text{Knight identity} & \text{exact cancellation, not positive margin},\\
\text{Layer 2 parent-anchor} & \not\Rightarrow\text{arbitrary singleton coverage},\\
\text{full RLL conjecture} & \text{unproved; not imported}.
\end{array}
```
