## 2. Exact Setting And Dictionary

### 2.1 Rows, words, and integer cycles

Let

```math
1\le u<n,
\qquad
z:=n-u,
\qquad
D:=2^n-3^u\ne0,
\qquad
Q:=|D|,
\qquad
s:=\operatorname{sgn}(D).
```

Use the canonical row separation and expansion

```math
\lambda_3:=\log_2 3,
\qquad
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
```

The accelerated Collatz branches are

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2}.
```

For a binary word $w$ of length $n$ with $u$ one-bits, define $\rho(w)$ by

```math
T_w(x)=\frac{3^ux+\rho(w)}{2^n}.
\tag{IA-SP12R-2.1}
```

If $w^{(j)}$ is the $j$th cyclic rotation, put $\rho_j(w):=\rho(w^{(j)})$. The associated rational cycle is $X_j(w)=\rho_j(w)/D$. It is integral iff

```math
D\mid\rho_j(w)
```

for one, equivalently every, $j$. A word or cycle is primitive when it is not a proper cyclic repetition.

### 2.2 Legal bridges and masks

For the positive coprime core assume

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D>1,
```

and define the mechanical zero-prefix coordinate and increment word

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor
\quad(0\le t\le u),
\qquad
a_t:=U_{t+1}-U_t
\in\{0,1\},
\qquad 0\le t<u.
```

A maximum-rooted legal bridge is

```math
L=(L_t)_{t\in\mathbb Z/u\mathbb Z}\in\mathbb Z_{\ge0}^u,
\qquad
L_0=0,
\qquad
L_{t+1}\le L_t+a_t.
\tag{IA-SP12R-2.2}
```

Put

```math
H:=\operatorname{ht}(L)=\max_tL_t,
\qquad
g_t:=a_t+L_t-L_{t+1}\ge0,
\qquad
\delta(L):=|\{t:g_t>0\}|,
```

```math
w(L):=(1\,0^{g_0})\cdots(1\,0^{g_{u-1}}).
\tag{IA-SP12R-2.3}
```

Thus $L$ is positive integer-admissible exactly when $D\mid\rho(w(L))$.

For $1\le h\le H$, define the nested masks

```math
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
\mathbf e^{[h+1]}\le\mathbf e^{[h]}.
\tag{IA-SP12R-2.4}
```

They obey the horizontal interlacing law

```math
e_{t+1}^{[h+a_t]}\le e_t^{[h]},
\qquad
e_t^{[j]}:=0\quad(j>H),
\tag{IA-SP12R-2.5}
```

and reconstruct the bridge by

```math
L_t=\sum_{h=1}^He_t^{[h]}.
\tag{IA-SP12R-2.6}
```

### 2.3 Transfer, character, and canonical tower

Define

```math
(\mathsf A\mathbf x)_t
:=2^{a_t+1}x_{t+1}-3x_t.
\tag{IA-SP12R-2.7}
```

Then

```math
|\det\mathsf A|=D,
\qquad
G:=\operatorname{coker}\mathsf A
\cong\mathbb Z/D\mathbb Z.
\tag{IA-SP12R-2.8}
```

For $q\in\mathbb Z^u$, the rooted transfer character is

```math
\operatorname{Char}_{a,t}(q)
:=
\sum_{j=0}^{u-1}
\left(\prod_{i=0}^{j-1}2^{a_{t+i}+1}\right)
3^{u-1-j}q_{t+j},
```

so that

```math
\operatorname{Char}_{a,t}(\mathsf A\mathbf x)=Dx_t.
\tag{IA-SP12R-2.9}
```

For $0\le h\le H$, put

```math
L_t^{[h]}:=\min\{L_t,h\},
\qquad
v_t^{[h]}:=2^{h-L_t^{[h]}},
```

```math
\mathbf m^{[h]}
:=\operatorname{nint}(\mathsf A^{-1}\mathbf v^{[h]}),
\qquad
\mathbf q^{[h]}
:=\mathsf A\mathbf m^{[h]}-\mathbf v^{[h]},
```

and, for $1\le h\le H$,

```math
\mathbf s^{[h]}:=2\mathbf m^{[h-1]}-\mathbf m^{[h]}.
\tag{IA-SP12R-2.10}
```

Here $\operatorname{nint}$ is coordinatewise nearest-integer rounding with the canonical half-open convention. The vectors $\mathbf q^{[h]}$ and $\mathbf s^{[h]}$ are respectively the canonical residuals and vertical carries. The integer $\delta(L)$ is the signed-descent rank, equivalently the number of positive odd-gap components.

### 2.4 Order ideals, semimodules, and flat cores

Put

```math
r_t:=[tz]_u,
\qquad
\operatorname{Cell}(L):=
\{(t,h):0\le t<u,\ 1\le h\le L_t\},
```

```math
I(L):=
\{r_t+u(h-1):(t,h)\in\operatorname{Cell}(L)\}.
\tag{IA-SP12R-2.11}
```

The legal cells form an order ideal in the rational-Catalan gap poset. With

```math
\Gamma_{u,z}:=\langle u,z\rangle,
\qquad
\Delta_L
:=
\bigcup_{t=0}^{u-1}
(uL_t+r_t+u\mathbb Z_{\ge0}),
\tag{IA-SP12R-2.12}
```

$\Delta_L$ is a normalized $\Gamma_{u,z}$-semimodule and

```math
\mathbb Z_{\ge0}\setminus\Delta_L=I(L).
\tag{IA-SP12R-2.13}
```

Define the finite flat-core polynomial

```math
C_L(Y)
:=(1-Y)\sum_{m\in\Delta_L}Y^m
=1+(Y-1)\sum_{g\notin\Delta_L}Y^g.
\tag{IA-SP12R-2.14}
```

Its coefficients lie in $\{-1,0,1\}$ and $C_L(1)=1$. Let $\gamma\in(\mathbb Z/D\mathbb Z)^\times$ be the canonical Knight unit characterized by

```math
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
\tag{IA-SP12R-2.15}
```

The flat-core terminal condition is $C_L(\gamma^{-1})=0\pmod D$.

### 2.5 Boundary and noncoprime notation

Let $L^{\mathrm K}$ be the Knight reordering of $L$ and $J_h:=\{r:L_r^{\mathrm K}\ge h\}$. For $J\subseteq\mathbb Z/u\mathbb Z$, put

```math
|\partial_zJ|
:=
\sum_{r\bmod u}
|\mathbf1_J(r)-\mathbf1_J(r-z)|,
\qquad
\operatorname{rise}(L)
:=\sum_t\max\{0,L_{t+1}-L_t\}.
\tag{IA-SP12R-2.16}
```

For $d:=\gcd(n,u)>1$, write

```math
n=dn_0,
\qquad
u=du_0,
\qquad
D_{\mathrm{red}}:=2^{n_0}-3^{u_0},
\qquad
D_{\mathrm{cof}}:=\frac D{D_{\mathrm{red}}}.
\tag{IA-SP12R-2.17}
```

Scalar reduced-row congruence lives modulo $D_{\mathrm{red}}$; faithful closure lives in the full-$D$ torsion sheet introduced in the theorem spine.
