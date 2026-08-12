## 7. Retained Alternate Positive Geometry

Return to the positive coprime context of Section 4. The legal semimodule can also be viewed as a positively weighted order ideal. This presentation gives an exact neutral-deletion criterion and a conditional descent architecture. It remains distinct from the one-level parent gauges of Section 5, but its missing divisibility step is unresolved.

### 7.1 Positive weighted ideals

$[\mathrm P]$ **Weighted Ferrers model (`SDP-R18e`--`SDP-R18g`, `OAC-R1`).** Put

```math
\mathcal T_{u,z}
:=\left\{
(p,q)\in\mathbb Z_{>0}^2:
p<z, q<u, pu+qz<uz
\right\},
```

with reverse product order

```math
(p,q)\preceq(p',q')
\iff
p\ge p'
\text{ and }
q\ge q'.
```

The Frobenius-coordinate map

```math
\Phi:\mathcal T_{u,z}\xrightarrow{\sim}
\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
\qquad
\Phi(p,q):=uz-pu-qz,
```

is an order isomorphism onto the numerical gap poset. Thus the numerical gap ideal $I(L)$ from Section 2 is identified with the coordinate ideal $\Phi^{-1}(I(L))\subseteq\mathcal T_{u,z}$. For a gap $c=\Phi(p,q)$ define

```math
\operatorname{wt}_{+}(c):=2^{u+p-q}3^q,
\qquad
s_{+}(c):=\frac{\operatorname{wt}_{+}(c)}{24},
```

and for a finite cell set $A$ put

```math
W_{+}(A):=\sum_{c\in A}\operatorname{wt}_{+}(c),
\qquad
S_{+}(A):=\sum_{c\in A}s_{+}(c).
\tag{IA-SP12R-7.1}
```

Every displayed cell weight is divisible by $24$, so $S_{+}(A)$ is integral. If $F\subseteq I(L)$ is an upper filter, equivalently $I(L)\setminus F$ is an order ideal, then

```math
\boxed{
F\text{ is full-}D\text{ neutral}
\iff
D\mid W_{+}(F)
\iff
D\mid S_{+}(F).}
\tag{IA-SP12R-7.2}
```

Thus a legal neutral deletion is exactly a proper upper filter whose normalized positive weight is a positive multiple of $D$.

### 7.2 The exact loss ladder and neutral-filter descent

$[\mathrm P]$ **Decoded rung ladder (`SDP-R18g`, `SDP-R18j`, `OAC-R2`).** Call $I(L)$ **decoded** when $L$ reconstructs a rooted parity word in the declared arithmetic candidate class, and call it **full zero** when $D\mid\rho(w(L))$. Assume that candidate class is nonempty. Define

```math
\rho_{\mathrm{mech}}(n,u)
:=\sum_{t=0}^{u-1}2^{t+U_t}3^{u-1-t},
```

```math
X_\star(n,u)
:=\max\left\{
x\in\mathbb Z_{>0}:x\equiv3\pmod4,
\quad
Dx<\rho_{\mathrm{mech}}(n,u)
\right\},
```

```math
G_0(n,u)
:=\frac{\rho_{\mathrm{mech}}(n,u)-DX_\star(n,u)}4.
\tag{IA-SP12R-7.3}
```

Then $0<G_0(n,u)<D$, and every decoded rung $j\ge0$ has normalized ideal mass

```math
\boxed{S_{+}(I_j)=G_0(n,u)+jD.}
\tag{IA-SP12R-7.4}
```

Each rung contains at most one rooted parity word. If a proper legal child $J\subsetneq I_j$ is full zero, then

```math
\boxed{
J\text{ is full zero}
\iff
S_{+}(I_j\setminus J)=rD
\text{ for some }1\le r\le j,}
\tag{IA-SP12R-7.5}
```

and $J$ lies on rung $j-r$. Therefore every nonzero full-zero legal ideal contains an inclusion-minimal one.

Call such an inclusion-minimal full-zero ideal an **order-Apéry atom**. Equivalently, it has no nonempty proper upper filter of mass $rD$. Furthermore,

```math
\boxed{
A\text{ is an order-Apéry atom and }S_{+}(A)<D
\iff
A\text{ lies on rung }0.}
\tag{IA-SP12R-7.6}
```

These statements turn exact neutral-filter containment into a genuine descent. They do not prove that such a filter exists.

$[\mathrm P]/[\mathrm{CAP}]$ **Coprime ground-rung cycle bound (`SDP-R18l`).** A hypothetical coprime positive cycle on rung $0$ satisfies

```math
\boxed{
\Lambda_{n,u}>\frac{1915}{48},
\qquad
\varepsilon_{n,u}>\log_2\!\left(\frac{1915}{48}\right).}
\tag{IA-SP12R-7.6a}
```

With the verified positive basin below $X_{\mathrm{known}}:=2^{71}$, the cycle-product identity gives

```math
\boxed{
u>
\frac{\log_2(1915/48)}
{\log_2(1+1/(3X_{\mathrm{known}}))}
>2.6111890\times10^{22}.}
\tag{IA-SP12R-7.6b}
```

Since $n>u\log_2 3$ on every positive row,

```math
\boxed{n>4.1386366\times10^{22}.}
\tag{IA-SP12R-7.6c}
```

This is a ground-rung subclass bound. Without ER/MCC or another legal descent/completion theorem, it does not apply to every coprime cycle.

### 7.3 Exposure gives size control, not divisibility

$[\mathrm P]$ **Exposure dichotomy (`OAC-R4`, `OAC-R5`).** For a nonempty legal ideal $I$, let $\operatorname{Min}(I)$ be its bottom cells and put

```math
s_{+,\min}^{\mathrm{bot}}(I)
:=\min_{c\in\operatorname{Min}(I)}s_{+}(c).
```

Then

```math
\boxed{
\max_{\substack{F\subsetneq I\\F\text{ upper filter}}}S_{+}(F)
=S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I).}
\tag{IA-SP12R-7.7}
```

Call $I$ **no-wrap** when the right side is below $D$, and **exposed** when it is at least $D$. Every no-wrap full-zero ideal is automatically an order-Apéry atom.

For an exposed ideal choose an inclusion-minimal proper upper filter $F$ with $S_{+}(F)\ge D$, and put

```math
r:=|\operatorname{Min}(F)|.
```

If $r\ge2$, then

```math
\boxed{
D\le S_{+}(F)<\frac r{r-1}D.}
\tag{IA-SP12R-7.8}
```

Consequently either $S_{+}(F)=D$, which is an exact neutral deletion, or

```math
S_{+}(F)=D+e,
\qquad
0<e<\frac D{r-1}.
\tag{IA-SP12R-7.9}
```

Exposure therefore produces a small positive carry defect, but

```math
\boxed{
S_{+}(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D
\not\Longrightarrow
\exists F\subsetneq I:
F\text{ upper},\ D\mid S_{+}(F).}
\tag{IA-SP12R-7.10}
```

The available corner bounds, first-crossing brackets, binary seam data, and Apéry defect walks do not supply the missing divisibility or the required legal containment. A defect walk in `OAC-R16` is a decomposition of an already-existing exact higher carry; it is not an existence theorem for one.

$[\mathrm P]$ **Cycle-facing first-crossing boundary (`OAC-R4`, `OAC-R9`--`OAC-R16`).** Every cycle-facing full-zero profile lies in one of the two branches

```math
\boxed{
\begin{aligned}
&\text{a no-wrap order-Apéry atom on rung }0\text{ or }1,\\
&\text{an exposed parent with an inclusion-minimal first-crossing core }F.
\end{aligned}}
\tag{IA-SP12R-7.10a}
```

Put $b:=b_{\min}(F)$, the number of bottom generators of $F$. If $b=1$, the crossing is principal. If $b\ge2$, then

```math
\boxed{
S_{+}(F)=D+e,
\qquad
e\in\mathbb Z_{>0},
\qquad
8\nmid e,
\qquad
0<e<\frac D{b-1}.}
\tag{IA-SP12R-7.10b}
```

The ordered principal-cone valuation uses at most $2b-1$ tokens, and the exact unit endpoint is absent. Consequently any exact full-zero filter descent must use a higher skip

```math
\boxed{mD,
\qquad
m\ge2,
\qquad
m\not\equiv1\pmod8.}
\tag{IA-SP12R-7.10c}
```

These conclusions sharpen the surviving OAC boundary, but they do not produce a higher-skip neutral filter or exclude the rung-$0$/rung-$1$ no-wrap atoms.

### 7.4 Conditional ER/MCC closure

$[\mathrm C]$ **Extremal-rigidity/carry-completion criterion (`OAC-R6`).** Consider the exact cycle-facing positive full-zero domain and assume:

```math
\begin{aligned}
\mathrm{ER}:&\quad
\text{no decoded no-wrap legal ideal represents a nontrivial cycle},\\
\mathrm{MCC}:&\quad
\text{every decoded exposed cycle ideal }I_j
\text{ is directly excluded, or}\
&\qquad
\exists F\subsetneq I_j\text{ upper}:
S_{+}(F)=rD,
\quad1\le r\le j.
\end{aligned}
\tag{IA-SP12R-7.11}
```

Then no nontrivial positive integer cycle exists.

Indeed, choose a hypothetical cycle minimal in least parity period and then in decoded rung. ER excludes its no-wrap branch. MCC either excludes the exposed parent or, by (IA-SP12R-7.5), gives a nonzero full-zero child of lower rung; proper-period reduction handles a child of shorter least period. Both alternatives contradict minimality.

Neither ER nor MCC is proved. In particular, (IA-SP12R-7.8)--(IA-SP12R-7.9) do not discharge MCC.

### 7.5 Envelope and pseudo-orbit guards

$[\mathrm P]$ **Conditional crossing-flux descent (`GES-R1`--`GES-R4`).** For a positive integer-admissible bridge $L$, define

```math
\mathfrak p_t(L):=U_t-L_t,
\qquad
X_t^{\mathrm{clk}}(L):=2^{\mathfrak p_t(L)}x_t(L),
```

where $x_t(L)$ is its positive odd state. For two distinct such bridges $L,M$ on one row, put

```math
\Delta_t:=X_t^{\mathrm{clk}}(M)-X_t^{\mathrm{clk}}(L),
\qquad
f_t^{\mathrm{cr}}
:=2|\Delta_{t+1}|\mathbf1_{\{\Delta_t\Delta_{t+1}<0\}},
```

```math
\Phi_{\mathrm{cr}}(M,L)
:=\sum_{t=0}^{u-1}2^t3^{u-1-t}f_t^{\mathrm{cr}}.
\tag{IA-SP12R-7.12}
```

The response-selected upper envelope determines a legal bridge $\widehat L$ and satisfies

```math
\boxed{
D\max\{x_0(L),x_0(M)\}
=\rho(w(\widehat L))+\Phi_{\mathrm{cr}}(M,L),
\qquad
\Phi_{\mathrm{cr}}(M,L)\in4\mathbb Z_{\ge0}.}
\tag{IA-SP12R-7.13}
```

If crossings occur and $D\mid\Phi_{\mathrm{cr}}$, then

```math
\Phi_{\mathrm{cr}}=4rD,
\qquad
x_0(\widehat L)
=\max\{x_0(L),x_0(M)\}-4r
\tag{IA-SP12R-7.14}
```

for some $r>0$. This is a strict conditional root-state descent. No theorem forces $D\mid\Phi_{\mathrm{cr}}$, makes $\widehat L$ an order-ideal child, or turns a crossing into MCC.

$[\mathrm P]$ **Exact carry overshoot (`GES-R6`).** If deletion from a cycle ideal removes mass $mD+e$, $0\le e<D$, and $x^\dagger:=x+4m$, then the formal child word $w(M)$ has

```math
\boxed{
\rho(w(M))=Dx^\dagger+4e,
\qquad
T_{w(M)}(x^\dagger)
=x^\dagger+\frac{4e}{2^n}.}
\tag{IA-SP12R-7.15}
```

Thus $e=0$ is exactly the periodic case. A positive defect is an exact pseudo-orbit drift, not a proof that the defect later vanishes or that the formal child itinerary remains valid.

### 7.6 Retained boundary

The weighted-ideal language retains one exact route interface:

```math
\boxed{
\begin{gathered}
I_j\text{ full zero},
\quad
F\subsetneq I_j\text{ upper},
\quad
S_{+}(F)=rD,
\quad
1\le r\le j
\end{gathered}
\Longrightarrow
I_j\setminus F
\text{ is full zero on rung }j-r.}
\tag{IA-SP12R-7.16}
```

What remains unproved is the reverse geometric production step from exposure, carry size, envelope flux, or pseudo-orbit drift to a permitted higher-skip filter, together with exclusion of the surviving no-wrap atoms on rungs $0$ and $1$. Accordingly this is a conditional alternate geometry, not a completed exclusion mechanism and not an independent additive obstruction.
