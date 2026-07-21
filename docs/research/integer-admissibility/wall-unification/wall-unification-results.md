# Integer-Admissibility Wall Unification Results

Status: canonical exact-results note for audited wall-unification results  
Date: 2026-07-18

This file promotes the verified algebra connecting parity-cylinder carries,
canonical bridge weights, and coprime Knight order. It does not claim a
complete integer-admissibility obstruction. The parity-cylinder residue,
carry alphabet, and periodic closure-gap recurrence are imported from
[`closure-gap-results.md`](./closure-gap-results.md).

## 1. Setup

Let $w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n$ have $u$ ones and put

```math
D=2^n-3^u>0,
\qquad
H=2^{n-1},
\qquad
\varepsilon=n-u\log_2 3,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}=2^\varepsilon.
```

For the rotation rooted at phase $j$, let $\rho_j$ be its translation
numerator, $X_j=\rho_j/D$ its rational fixed coordinate, and
$R_j\in[0,2^n)$ its parity-cylinder residue. Define

```math
E_j=DR_j-\rho_j,
\qquad
g_j=\frac{R_j-X_j}{H}=\frac{E_j}{DH}.
```

The canonical carry source $\kappa_j$ is defined by

```math
R_{j+1}=T_{w_j}(R_j)+\kappa_jH,
```

with

```math
\kappa_j\in
\begin{cases}
\{0,1\},&w_j=0,\\
\{-2,-1,0,1\},&w_j=1.
\end{cases}
```

The closure gap obeys

```math
g_{j+1}=\frac{3^{w_j}}2g_j+\kappa_j,
\qquad
g_{j+n}=g_j.
```

At an odd-step root, write $\boldsymbol\gamma=(\gamma_t)_{t=0}^{u-1}$ for
the cyclic zero-gap word, $j_t=t+P(t)$ for the position of odd step $t$, and
$s_j=\sum_{i<j}w_i$. At the canonical maximum-walk root,

```math
L_t=\left\lfloor\frac{t(n-u)}u\right\rfloor-P(t),
\qquad
\omega_t
=2^{t+\lfloor t(n-u)/u\rfloor}3^{u-1-t},
```

and

```math
M_{u,z}=\sum_{t=0}^{u-1}\omega_t,
\qquad
F(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
\qquad
\Delta(L)=M_{u,z}-F(L).
```

## 2. Lift-Lattice Rigidity

### WU-R1 — Universal integral-lift gap

**Status: Proved.** Define the normalized lift coordinate

```math
\upsilon_j
:=
-\frac{g_j}{2}
=
\frac{X_j-R_j}{2^n}
=
\frac{T_{w^{(j)}}(R_j)-R_j}{D}.
```

Then

```math
2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j.
```

The rooted fixed point is a positive integer at one, hence every, phase
exactly when $\upsilon_j\in\mathbb Z_{\ge0}$. If the fixed profile is not
integral, then

```math
\boxed{
\max_j
\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})
\ge\frac15.
}
```

Equivalently,

```math
\boxed{
\max_j
\operatorname{dist}(g_j,2\mathbb Z_{\le0})
\ge\frac25,
\qquad
\max_j\mathfrak d_j\ge\frac D5.
}
```

**Proof.** If every distance is below $1/5$, write
$\upsilon_j=k_j+\xi_j$ with $k_j\in\mathbb Z_{\ge0}$ nearest and
$|\xi_j|<1/5$. Then

```math
3^{w_j}k_j-\kappa_j-2k_{j+1}
=
2\xi_{j+1}-3^{w_j}\xi_j
```

is an integer of absolute value below $1$. It vanishes. The errors therefore
obey $2\xi_{j+1}=3^{w_j}\xi_j$, and one period gives
$\xi_0=(3^u/2^n)\xi_0$. Since $D>0$, every error is zero.
$\square$

There is also an exact reformulation of the stronger finite-data target. Since
$-1<\upsilon_j$ at every phase and every nonnegative real lies within $1/2$ of
$\mathbb Z_{\ge0}$,

```math
\max_j\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})>\frac12
\Longleftrightarrow
\exists j:\quad R_j-X_j>2^{n-1}.
```

This half-cylinder equivalence does not prove a universal $1/2$ gap.

### WU-R2 — Uniform integral-return quality threshold

**Status: Proved from WU-R1.** Put
$\varepsilon=n-u\log_2 3>0$. If

```math
\boxed{
\min_jQ_j^{\mathrm{int}}
>
\log_2\frac5{1-2^{-\varepsilon}},
}
```

then the fixed profile is integral.

**Proof.** WU-R1 gives some phase with
$\mathfrak d_j\ge D/5$. Since
$\min(R_j,T_{w^{(j)}}(R_j))<2^n$, a nonintegral profile has

```math
Q_j^{\mathrm{int}}
\le
\log_2\frac{5\cdot2^n}{D}
=
\log_2\frac5{1-2^{-\varepsilon}}.
```

Take the contrapositive. $\square$

This is an orbit-wide threshold; high quality at one selected phase is not
sufficient.

## 3. Exact Gap-Carry Coordinates

### WU-R3 — Phase-source and gap-source identities

**Status: Proved.** Since $R_j$ is the canonical cylinder residue,
$2^n\mid E_j$. Put $\mathfrak e_j=E_j/2^n$. Then

```math
2\mathfrak e_{j+1}=3^{w_j}\mathfrak e_j+\kappa_jD
```

and

```math
\boxed{
\mathfrak e_0
=
\sum_{j=0}^{n-1}
\kappa_j2^j3^{u-s_{j+1}}.
}
```

Define the gap-compressed carry source

```math
\boxed{
\widehat\kappa_t
:=
\kappa_{j_t}
+
\sum_{r=1}^{\gamma_t}2^r\kappa_{j_t+r}.
}
```

Then, at the canonical maximum-walk root,

```math
\boxed{
\mathfrak e_0
=
\sum_{t=0}^{u-1}
\widehat\kappa_t\omega_t2^{-L_t}.
}
```

**Proof.** Iterate the recurrence for $\mathfrak e_j$ around one period and use
$2^n-3^u=D$. Within the gap following odd step $t$, the exponent of $3$ is
constant and the powers of $2$ give the displayed binary compression. Finally
$2^{j_t}3^{u-t-1}=\omega_t2^{-L_t}$. $\square$

### WU-R4 — Local gap-carry recurrence and alphabet

**Status: Proved.** The compressed digit has the exact local form

```math
\boxed{
2^{\gamma_t+1}R_{j_{t+1}}
=
3R_{j_t}+1+2^n\widehat\kappa_t.
}
```

Moreover,

```math
-2
\le
\widehat\kappa_t
\le
2^{\gamma_t+1}-1.
```

If $\widehat\kappa_t<0$, then
$\widehat\kappa_t\in\{-2,-1\}$ and every zero-step carry in the gap is zero.

**Proof.** Iterate
$2R_{j+1}=3^{w_j}R_j+w_j+2^n\kappa_j$ across the odd step and its
$\gamma_t$ following zero steps. The carry alphabets give the range. Any
positive zero-step carry contributes at least $2$, so it prevents a negative
compressed digit. $\square$

### WU-R5 — Explicit canonical lift-zero and weighted balance

**Status: Proved from the explicit Rhin two-logarithm import and the canonical
AB envelope.** On every positive-denominator row,

```math
m_A
<
\frac{e^{13.3\cdot0.46057}}
{3(\log_2 3)^{14.3}}n^{14.3}
<0.211n^{14.3}.
```

Consequently $m_A<2^n$ for every $n\ge91$. If an integer-cycle candidate has
$n\ge91$, then at its canonical maximum-walk root

```math
0<X_0=R_0<2^n,
\qquad
e_0=0.
```

With

```math
\pi_L(t)=\frac{\omega_t2^{-L_t}}{F(L)},
```

every such candidate therefore satisfies

```math
\boxed{
\sum_{t=0}^{u-1}\pi_L(t)\widehat\kappa_t=0.
}
```

The same bound gives

```math
m_A<2^{\lceil n/4\rceil}
\qquad(n\ge505),
```

improving the sufficient quarter-cap onset.

**Proof.** The Rhin estimate gives
$m_A<e^{13.3\cdot0.46057}u^{14.3}/3$. Since
$u<n/\log_2 3$, the displayed envelope follows. Direct logarithmic evaluation
at $n=91$ and $n=505$, followed by monotonicity, gives the two onsets. The
canonical rooted numerator obeys $F(L)/D\le m_A$. For an integer candidate,
$X_0=R_0+2^nk_0$ with $k_0\ge0$, so $X_0<2^n$ forces $k_0=0$. Apply WU-R3
and divide by $F(L)$. $\square$

### WU-R6 — Negative-carry address threshold

**Status: Proved from WU-R4.** If
$\widehat\kappa_t=-q$ with $q\in\{1,2\}$, then

```math
\boxed{
R_{j_t}
\ge
\frac{q2^n-1}{3}.
}
```

For a balanced candidate, put

```math
N=\{t:\widehat\kappa_t<0\},
\qquad
P=\{t:\widehat\kappa_t>0\}.
```

Then

```math
\sum_{t\in P}\widehat\kappa_t\pi_L(t)
=
\sum_{t\in N}|\widehat\kappa_t|\pi_L(t)
\le2\pi_L(N),
\qquad
\pi_L(P)\le2\pi_L(N).
```

**Proof.** In WU-R4, substitute $\widehat\kappa_t=-q$ and use
$R_{j_{t+1}}\ge0$. The balance identities use
$|\widehat\kappa_t|\le2$ on $N$ and
$\widehat\kappa_t\ge1$ on $P$. $\square$

## 4. Coprime Carry--Knight Syzygy And CRF-R47 Transfer

### WU-R7 — Signed carry--Knight summation by parts

**Status: Proved for $\gcd(n,u)=1$.** Let the Knight unit satisfy

```math
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D,
```

and define the discrepancy path

```math
h_0=0,
\qquad
h_{j+1}=h_j+u-nw_j.
```

Then $h_{j_t}=-(r_t+uL_t)$, where $r_t=t(n-u)\bmod u$. Define

```math
\mathcal K_w(Y)
=
\sum_{j=0}^{n-1}\kappa_jY^{h_{j+1}},
\qquad
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)}.
```

One has

```math
\boxed{
2^n\mathcal K_w(\gamma)
\equiv
-\gamma^{-(n-u)}\mathcal P_L(\gamma)
\pmod D
}
```

and, after gap compression,

```math
\boxed{
2^n
\sum_{t=0}^{u-1}
\widehat\kappa_t\gamma^{-(r_t+uL_t)}
+
\mathcal P_L(\gamma)
\equiv0
\pmod D.
}
```

**Proof.** Multiply
$2R_{j+1}=3^{w_j}R_j+w_j+2^n\kappa_j$ by
$\gamma^{h_{j+1}}$. The identity
$3^{w_j}\gamma^{h_{j+1}}=2\gamma^{h_j}$ makes the residue terms telescope.
For an odd edge, $h_{j+1}=h_j-(n-u)$. Grouping the zero gaps uses
$\gamma^u=2$. $\square$

WU-R7 by itself is a syzygy satisfied by the linked word/carry data, not an
admissibility condition. Because $2^n$ is a unit modulo odd $D$, combining
WU-R7 with CRF-R47 shows that CRF-R47 admissibility is equivalent to vanishing of the
associated signed carry polynomial at $\gamma$. Thus WU-R7 transfers CRF-R47 but
does not replace it or supply an independent modular gate. The full polynomial
$\mathcal K_w$ is projectively root-free under arbitrary cyclic phase shifts;
the gap-compressed form is immediately projective under odd-step rerooting.

## 5. Minimum-Root Locking

### WU-R8 — Exact minimum-root locking threshold

**Status: Proved for a hypothetical positive integer cycle with $u\ge2$.** Put
$d=\gcd(n,u)$, let $x_{\min}$ be the least cycle coordinate, and define

```math
\mu_{n,u}
:=
\min_{1\le t<u}
\frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t}.
```

If

```math
\boxed{
x_{\min}
>
X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)
:=
\frac1{3(2^{\mu_{n,u}}-1)},
}
```

then the minimum-coordinate root is the canonical minimum-numerator
maximum-walk root.

Writing $\varepsilon=n-u\log_2 3$, one has

```math
\mu_{n,u}
\ge
\frac\varepsilon u
+
\frac{d}{u(u-1)}.
```

Hence the simpler sufficient threshold

```math
\boxed{
x_{\min}
>
\frac1{
3\left(2^{\varepsilon/u+d/[u(u-1)]}-1\right)
}
}
```

also locks the minimum root. Dropping the positive $\varepsilon/u$ term recovers
the weaker received threshold

```math
x_{\min}
>
\frac1{3\left(2^{d/[u(u-1)]}-1\right)}.
```

**Proof.** Root at $x_{\min}$. It begins with an odd step. Before odd step
$t$, exact orbit multiplication and $X_i\ge x_{\min}$ give

```math
j_t-t\log_2 3
\le
t\log_2\left(1+\frac1{3x_{\min}}\right).
```

If the maximum-walk inequality fails, then
$j_t\ge\lfloor tn/u\rfloor+1$. The definition of $\mu_{n,u}$ contradicts the
displayed upper bound under the stated threshold. The reduced denominator of
$n/u$ is $u/d$, so
$\lfloor tn/u\rfloor+1-tn/u\ge d/u$; adding
$tn/u-t\log_2 3=t\varepsilon/u$ proves the simpler bound. The minimum root has
globally least $\rho_j=DX_j$, so once it is maximum-walk it is the canonical
minimum-numerator maximum-walk root. $\square$

Define the exact row locking ratio

```math
\theta_{\mathrm{lock}}(n,u)
=
\frac{X_{\mathrm{lock}}^{\mathrm{exact}}(n,u)}{m_A(n,u)}.
```

Then

```math
\frac{x_{\min}}{m_A}>
\theta_{\mathrm{lock}}(n,u)
\Longrightarrow
r_{\min}=r_{\mathrm{AB}}.
```

Uniform control of this ratio on cycle-facing row families remains open.

## 6. Green-to-Carry Interface

### WU-R9 — Exact Green-to-carry change of measure

**Status: Proved.** Let $\pi_0(t)=\omega_t/M_{u,z}$ be the canonical-root
Green measure from WFE-W8 and put

```math
Q_{2,\pi_0}(L)
=\sum_t\pi_0(t)2^{-L_t}
=\frac{F(L)}{M_{u,z}}.
```

Then the carry-balance measure in WU-R5 is exactly

```math
\boxed{
\pi_L(t)
=
\frac{\pi_0(t)2^{-L_t}}{Q_{2,\pi_0}(L)}.
}
```

Consequently, for every phase set $E$,

```math
\pi_L(E)
=
\frac{\sum_{t\in E}\pi_0(t)2^{-L_t}}
{Q_{2,\pi_0}(L)},
```

and canonical lift-zero is equivalent to

```math
\sum_t\pi_0(t)2^{-L_t}\widehat\kappa_t=0.
```

**Proof.** Substitute $\pi_0(t)=\omega_t/M_{u,z}$ and
$Q_{2,\pi_0}(L)=F(L)/M_{u,z}$ into the definition of $\pi_L$. $\square$

WU-R9 is the exact interface to WFE-W8--WFE-W9. Those results control Green mass by
height, but they do not control membership in the signed carry sets
$N=\{t:\widehat\kappa_t<0\}$ and $P=\{t:\widehat\kappa_t>0\}$. Such a
sign/contact theorem remains an additional hypothesis, not a consequence of
the change of measure alone.

## 7. Terminal Overflow Wall

The repository symbol $K_j$ is reserved for a different closure error. The
integral phase lift here is the canonical normalized lift
$\upsilon_j=(X_j-R_j)/2^n$ from WU-R1.

### WU-R10 — First lift-overflow rigidity

**Status: Proved on the positive integral branch.** If

```math
\upsilon_j=0,
\qquad
\upsilon_{j+1}>0,
```

then

```math
\boxed{
w_j=1,
\qquad
\kappa_j=-2,
\qquad
\upsilon_{j+1}=1,
\qquad
R_j=X_j\ge\frac{2^{n+1}-1}{3}.
}
```

**Proof.** In
$2\upsilon_{j+1}=3^{w_j}\upsilon_j-\kappa_j$, a zero step cannot take an
integral nonnegative lift from zero to a positive value. The odd-step carry
alphabet leaves only $\kappa_j=-2$, giving $\upsilon_{j+1}=1$. Substitute
this carry into the cylinder recurrence and use $R_{j+1}\ge0$. $\square$

More generally, the integral lift/cylinder skew product is exactly quantized.
On a zero step,

```math
\boxed{
\kappa_j=\upsilon_j\bmod2,
\qquad
\upsilon_{j+1}=\left\lfloor\frac{\upsilon_j}{2}\right\rfloor.
}
```

On an odd step,

```math
\kappa_j=
\begin{cases}
0,&\upsilon_j\equiv0\pmod2,
\ R_j<(2^{n+1}-1)/3,\\
-2,&\upsilon_j\equiv0\pmod2,
\ R_j\ge(2^{n+1}-1)/3,\\
1,&\upsilon_j\equiv1\pmod2,
\ R_j<(2^n-1)/3,\\
-1,&\upsilon_j\equiv1\pmod2,
\ R_j\ge(2^n-1)/3.
\end{cases}
```

*By the lift recurrence, parity of $\upsilon_j$, the carry alphabet, and the
requirement $0\le R_{j+1}<2^n$.*

### WU-R11 — Terminal overflow forces macroscopic bridge loss

**Status: Proved for a hypothetical nontrivial positive integer cycle in the
IA AB strip with $n\ge505$.** Work at the canonical bridge root and put

```math
B_{\text{tail}}=\left\lceil\frac n4\right\rceil,
\qquad
A_{\text{tail}}
=B_{\text{tail}}-\log_2 3-\varepsilon
+\log_2(1-2^{-n-1}),
```

```math
H_{\text{tail}}=\lfloor A_{\text{tail}}\rfloor+1.
```

If $\upsilon_j>0$ at some phase $j>B_{\text{tail}}$, then there are odd-step
indices $s<t$ such that

```math
\boxed{L_t-L_s\ge H_{\text{tail}}.}
```

Consequently,

```math
\boxed{
\frac{\Delta(L)}{M_{u,z}}
\ge
\pi_{\min}
\left(H_{\text{tail}}-1+2^{-H_{\text{tail}}}\right),
\qquad
\pi_{\min}:=\min_t\frac{\omega_t}{M_{u,z}},
}
```

and, since $\pi_{\min}>1/(2\Lambda_{n,u}u)$,

```math
\boxed{
\frac{\Delta(L)}{M_{u,z}}
>
\frac{H_{\text{tail}}-1+2^{-H_{\text{tail}}}}
{2\Lambda_{n,u}u},
}
```

or equivalently

```math
\boxed{
\frac{F(L)}{M_{u,z}}
\le
1-
\frac{H_{\text{tail}}-1+2^{-H_{\text{tail}}}}
{2\Lambda_{n,u}u}.
}
```

Along near-critical rows with $\Lambda_{n,u}\to1$ and
$u/n\to1/\log_2 3$, the forced loss fraction tends to
$\log_2 3/8=0.19812\ldots$.

**Proof.** CRF-F8 gives $\upsilon_{B_{\text{tail}}}=0$ and
$X_{B_{\text{tail}}}<2^{n-B_{\text{tail}}}$. Let $j_s$ be the first odd
phase at or after $B_{\text{tail}}$ and $j_t$ the odd phase immediately before
the first later overflow. WU-R10 gives
$X_{j_t}\ge(2^{n+1}-1)/3$, while preceding zero steps give
$X_{j_s}\le X_{B_{\text{tail}}}$.

For odd-step indices, $j_r=\lfloor rn/u\rfloor-L_r$. Multiplying the exact
odd-step ratios from $s$ to $t$ and using the torus closure identity gives

```math
\log_2\frac{X_{j_t}}{X_{j_s}}
<L_t-L_s+1+\varepsilon.
```

The two endpoint bounds give the strict lower bound
$B_{\text{tail}}+1-\log_2 3+\log_2(1-2^{-n-1})$. Hence
$L_t-L_s>A_{\text{tail}}$, proving the integer rise.

Finally,

```math
\pi_0(r)>\frac1{2\Lambda_{n,u}u}
```

because
$\tfrac12 3^{u-1}<\omega_r\le2^\varepsilon3^{u-1}$.
The one-sided bridge rule supplies distinct first arrivals at heights at
least $1,\ldots,H_{\text{tail}}$. Sum their contributions
$\pi_0(r)(1-2^{-L_r})$ to the exact loss formula. $\square$

### WU-R12 — High-return carry-free suffix and prefix localization

**Status: Proved under the hypotheses of WU-R11.** If

```math
\frac{F(L)}{M_{u,z}}
>
1-
\frac{H_{\text{tail}}-1+2^{-H_{\text{tail}}}}
{2\Lambda_{n,u}u},
```

then

```math
\boxed{
\upsilon_j=0
\quad(B_{\text{tail}}\le j\le n),
\qquad
\kappa_j=0
\quad(B_{\text{tail}}\le j<n).
}
```

Let $u_B=\sum_{j<B_{\text{tail}}}w_j$ and
$s_{j+1}=\sum_{i=0}^{j}w_i$. Since WU-R5 also gives $\upsilon_0=0$, all
carry sources are confined to the closing prefix and obey

```math
\boxed{
\sum_{j=0}^{B_{\text{tail}}-1}
\kappa_j2^j3^{u_B-s_{j+1}}=0.
}
```

Every nontrivial positive-lift excursion in that prefix begins and ends by

```math
\upsilon_j=0<\upsilon_{j+1}
\Longrightarrow
(w_j,\kappa_j,\upsilon_{j+1})=(1,-2,1),
```

```math
\upsilon_j>0=\upsilon_{j+1}
\Longrightarrow
(\upsilon_j,w_j,\kappa_j)=(1,0,1).
```

On a zero step,

```math
\upsilon_{j+1}=\left\lfloor\frac{\upsilon_j}{2}\right\rfloor,
\qquad
\kappa_j=\upsilon_j\bmod2.
```

**Proof.** Take the contrapositive of WU-R11. Starting from the CRF-F8 lift-zero
phase, nonnegativity of integral lifts then forces every later lift to remain
zero, and the recurrence forces every suffix carry to vanish. Iterate the
same recurrence from phase $0$ to $B_{\text{tail}}$ to obtain the prefix
source identity. The excursion endpoint and zero-step rules follow directly
from the carry alphabets. $\square$

Since $m(w)/m_A\le F(L)/M_{u,z}$, the same carry-free conclusion follows from

```math
\frac{m(w)}{m_A}
>
1-
\pi_{\min}
\left(H_{\text{tail}}-1+2^{-H_{\text{tail}}}\right).
```

This is a conditional high-relative-floor inverse theorem, not a terminal
cycle exclusion. Barina's verified basin supplies only
$m(w)/m_A>2^{71}/m_A$ for a hypothetical nontrivial cycle, and that lower
bound tends to zero as $m_A$ grows. A separate row-uniform high-floor input is
therefore required before this implication can close the terminal strip.

The arithmetic classification of these prefix lift excursions, including a
resultant or mixed-radix obstruction, remains open.

## 8. First-Loss Mechanical Address

For the canonical mechanical word $w^{\mathrm{AB}}$, let
$R_{\mathrm{AB}}(h)$ be the least parity-cylinder residue of its length-$h$
prefix. For a nonzero legal bridge, let

```math
p=\min\{t:L_t>0\},
\qquad
e=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

Here $e$ is a cylinder depth; $e\ge B$ must not be described as the physical
bridge phase $p$ occurring after $B$.

### WU-R13 — First-loss mechanical-address localization

**Status: Proved for a hypothetical nontrivial positive integer cycle in the
IA AB strip with $n\ge505$.** Put $B=\lceil n/4\rceil$ and let $x$ be the
canonical rooted cycle coordinate. If $e\ge B$, then

```math
\boxed{
x=R_{\mathrm{AB}}(e)=R_{\mathrm{AB}}(B)<2^B.
}
```

Equivalently, address bits $B,\ldots,e-1$ of the full mechanical residue all
vanish. If

```math
\tau_B(n,u)
=
\max\{h\in[B,n]:R_{\mathrm{AB}}(h)=R_{\mathrm{AB}}(B)\},
```

then every such candidate satisfies

```math
\boxed{e\le\tau_B(n,u).}
```

*By CRF-R17's first-loss cylinder congruence, CRF-F8's bound $0<x<2^B$, and uniqueness
of the least representative modulo $2^e$.*

### WU-R14 — Forced completion of the late-depth branch

**Status: Proved under WU-R13's hypotheses.** Split the rooted word as
$W=UV$ with $|U|=B$. If $e\ge B$, then $U$ is the length-$B$ mechanical
prefix $U_{\mathrm{AB}}$. Put

```math
x_B=R(U_{\mathrm{AB}}),
\qquad
y_B=T_{U_{\mathrm{AB}}}(x_B)=H(U_{\mathrm{AB}}).
```

The branch is impossible if $y_B\ge2^{n-B}$. Otherwise it has at most one
candidate in the row, namely

```math
\boxed{
W_*
=
U_{\mathrm{AB}}
\operatorname{Itin}_{n-B}(y_B).
}
```

It remains a candidate only if its total odd count is $u$, its displayed root
is the canonical maximum-walk root with first defect depth $e\ge B$, and

```math
\boxed{T_{W_*}(x_B)=x_B.}
```

*By WU-R13 for the prefix, parity-cylinder uniqueness modulo $2^B$, and CRF-F8's
exact suffix pin $y_B=R(V)<2^{n-B}$.*

## 9. Ascent-Weighted Overflow And Hensel Localization

### WU-R15 — Ascent-weighted terminal overflow wall

**Status: Proved under WU-R11's hypotheses.** Put $d=\gcd(n,u)$,
$r_t=tz\bmod u$, and

```math
c_{\mathrm{asc}}(n,u)
=
\frac{
2^{1-(z-d)/u}(1-2^{-d/u})
}{
\Lambda_{n,u}d
}.
```

Every bridge ascent phase $L_t=L_{t-1}+1$ satisfies

```math
\boxed{\pi_0(t)>c_{\mathrm{asc}}(n,u).}
```

Consequently, a bridge rise of $H$ forces

```math
\boxed{
\frac{\Delta(L)}{M_{u,z}}
>
c_{\mathrm{asc}}(n,u)(H-1+2^{-H}).
}
```

In particular, terminal lift overflow forces the same bound with
$H=H_{\text{tail}}$. Along near-critical coprime rows with
$\Lambda_{n,u}\to1$,

```math
c_{\mathrm{asc}}(n,u)
(H_{\text{tail}}-1+2^{-H_{\text{tail}}})
\longrightarrow
\frac{\ln3}{3}
=0.366204\ldots.
```

**Proof.** The mechanical weights have the exact form

```math
\omega_t
=3^{u-1}2^{t\varepsilon/u-r_t/u}.
```

An ascent crosses an edge with mechanical increment $a_{t-1}=1$. Hence
$r_{t-1}+z\ge u$ and $r_t=r_{t-1}+z-u$. Since every $r_t$ is a multiple of
$d$, an ascent has $0\le r_t\le z-d$, so

```math
\omega_t\ge3^{u-1}2^{-(z-d)/u}.
```

The residues $r_t$ run through $0,d,\ldots,u-d$, each $d$ times, and therefore

```math
\sum_{t=0}^{u-1}2^{-r_t/u}
=
\frac{d}{2(1-2^{-d/u})}.
```

Since $2^{t\varepsilon/u}<\Lambda_{n,u}$,

```math
M_{u,z}
<
\Lambda_{n,u}3^{u-1}
\frac{d}{2(1-2^{-d/u})}.
```

Division proves the ascent-weight bound. Distinct first arrivals at heights
$1,\ldots,H$ contribute at least
$c_{\mathrm{asc}}\sum_{h=1}^H(1-2^{-h})$, giving the loss statement. The
limit follows from $u/n\to1/\log_2 3$ and
$H_{\text{tail}}/n\to1/4$. $\square$

Thus WU-R12 remains valid with the stronger sufficient hypothesis

```math
\frac{F(L)}{M_{u,z}}
>
1-
c_{\mathrm{asc}}(n,u)
(H_{\text{tail}}-1+2^{-H_{\text{tail}}}).
```

For a hypothetical cycle, overflow is excluded on every row satisfying

```math
c_{\mathrm{asc}}(n,u)
(H_{\text{tail}}-1+2^{-H_{\text{tail}}})
>
1-\frac{2^{71}}{m_A}.
```

This enlarges the deterministic overflow-exclusion range. It does not furnish
a row-uniform high-floor premise in the deep terminal regime.

### WU-R16 — Hensel quotient and first-loss window

**Status: Proved under WU-R13's setup.** Let $M=M_{u,z}$,
$R_B=R_{\mathrm{AB}}(B)$, and define the exact Hensel carry quotient

```math
\chi_B=\frac{M-DR_B}{2^B}\in\mathbb Z.
```

With the extended convention $v_2(0)=+\infty$, the mechanical address
continuation is

```math
\boxed{
C_B:=\tau_B-B
=
\min\{n-B,v_2(\chi_B)\}.
}
```

If $U_{\mathrm{AB}}$ is the length-$B$ mechanical prefix with $k$ odd steps,
$H(U_{\mathrm{AB}})$ its least endpoint, and $A_B/D$ the phase-$B$
mechanical fixed coordinate, then

```math
\boxed{
2^B\bigl(DH(U_{\mathrm{AB}})-A_B\bigr)
=
3^k(DR_B-M).
}
```

Thus, before the terminal cap,
$C_B=v_2(DH(U_{\mathrm{AB}})-A_B)$ as well.

Every WU-R13 candidate satisfies

```math
\boxed{e-B\le C_B,}
```

and its first positive bridge index $p$ lies in

```math
\boxed{
\frac{u(B+1)}n
\le p<
\frac{u(B+C_B+2)}n.
}
```

Hence the number of possible first-loss indices is at most

```math
\boxed{
N_p\le
\left\lceil\frac{u(C_B+1)}n\right\rceil.
}
```

**Proof.** The mechanical rational point follows the mechanical parity word,
so $R_{\mathrm{AB}}(h)\equiv D^{-1}M\pmod{2^h}$. Its residue remains equal to
$R_B$ through depth $B+C$ exactly when
$M-DR_B\equiv0\pmod{2^{B+C}}$, which proves the valuation formula. Applying
the prefix affine identity to $R_B$ and to $M/D$ proves the transported
identity. Finally WU-R13 gives $e\le\tau_B$ and
$e=\lfloor pn/u\rfloor-1$; rearranging the resulting integer inequalities
gives the displayed interval and count. $\square$

### WU-R17 — First-loss prefix weight and binary-to-ternary transport

**Status: Proved under the CRF-R17 first-loss, exact-cycle, and CRF-F8 selected-root
low-entry hypotheses.** Let

```math
p_{\mathrm{loss}}=\min\{t:L_t>0\},
\qquad
e_{\mathrm{loss}}
=
\left\lfloor\frac{p_{\mathrm{loss}}n}{u}\right\rfloor-1,
```

and let $U_{\mathrm{loss}}$ be the length-$e_{\mathrm{loss}}$ prefix of the
displayed mechanical word. Then

```math
\boxed{|U_{\mathrm{loss}}|_1=p_{\mathrm{loss}}.}
```

Put

```math
R_{\mathrm{loss}}=R(U_{\mathrm{loss}}),
\qquad
H_{\mathrm{loss}}=H(U_{\mathrm{loss}}).
```

Every exact candidate at this first loss has the finite parameterization

```math
\boxed{
x=R_{\mathrm{loss}}+2^{e_{\mathrm{loss}}}s,
\qquad
0\le s\le
S_{\mathrm{loss}}
:=
\left\lfloor
\frac{2^B-1-R_{\mathrm{loss}}}{2^{e_{\mathrm{loss}}}}
\right\rfloor.
}
```

The prefix map sends this binary cylinder to the exact ternary progression

```math
\boxed{
T_{U_{\mathrm{loss}}}(x)
=
H_{\mathrm{loss}}+3^{p_{\mathrm{loss}}}s.
}
```

More generally, fix a compatible continuation $V$ of length $m$ and weight
$v$. There is a unique $s_V\in[0,2^m)$ such that the entrance follows $V$.
The cell is empty when $s_V>S_{\mathrm{loss}}$; otherwise its candidates are

```math
s=s_V+2^mt,
\qquad
0\le t\le
\left\lfloor\frac{S_{\mathrm{loss}}-s_V}{2^m}\right\rfloor,
```

and its endpoint progression is

```math
\boxed{
T_V\!\left(H_{\mathrm{loss}}+3^{p_{\mathrm{loss}}}s\right)
=
Q_V+3^{p_{\mathrm{loss}}+v}t,
}
```

where
$Q_V=T_V(H_{\mathrm{loss}}+3^{p_{\mathrm{loss}}}s_V)$.

**Proof.** The mechanical odd positions are

```math
\nu_t
=t+\left\lfloor\frac{tz}{u}\right\rfloor
=\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad
\nu_t-\nu_{t-1}=1+a_{t-1}.
```

CRF-R16 gives $a_{p_{\mathrm{loss}}-1}=1$. Hence
$\nu_{p_{\mathrm{loss}}}-\nu_{p_{\mathrm{loss}}-1}=2$, while
$e_{\mathrm{loss}}=\nu_{p_{\mathrm{loss}}}-1$. Therefore
$\nu_{p_{\mathrm{loss}}-1}=e_{\mathrm{loss}}-1$, so the prefix positions
$0,\ldots,e_{\mathrm{loss}}-1$ contain exactly
$\nu_0,\ldots,\nu_{p_{\mathrm{loss}}-1}$.

CRF-R17 pins $x\equiv D^{-1}M_{u,z}\pmod{2^{e_{\mathrm{loss}}}}$, and the
mechanical cylinder has the same residue. Its least representative is
$R_{\mathrm{loss}}<2^{e_{\mathrm{loss}}}$, so positivity and CRF-F8's
$x<2^B$ give the finite $s$-range. The prefix affine identity and the proved
prefix weight give

```math
T_{U_{\mathrm{loss}}}
\left(R_{\mathrm{loss}}+2^{e_{\mathrm{loss}}}s\right)
=H_{\mathrm{loss}}+3^{p_{\mathrm{loss}}}s.
```

To follow $V$, the entrance must occupy one residue class modulo $2^m$.
Since $3^{p_{\mathrm{loss}}}$ is invertible modulo $2^m$, this selects a
unique $s_V\bmod2^m$. Substitution into the affine identity for $T_V$ gives
the displayed endpoint progression and finite range. $\square$

WU-R17 does **not** identify this endpoint progression with SP-R13's
historical selector progression. Such an identification still requires:

1. equality of the endpoint and selector entrance coordinates;
2. the same cyclic segment and orientation;
3. equality of odd counts
   $o_{\mathrm{sel}}=p_{\mathrm{loss}}+v$;
4. base-residue agreement
   $Q_V\equiv r_Q\pmod{3^{o_{\mathrm{sel}}}}$;
5. equality of the finite parameter ranges; and
6. transport of the cycle-facing harmful window to the same active interval.

### WU-R18 — Exact partial closure-budget comparison and mechanical bound

**Status: Exact comparison proved for every positive-$D$ prefix with positive
cylinder residue; mechanical bounds proved for the displayed lower-mechanical
prefix.**  Let $U$ have length $B$ and weight $k$, and put

```math
R=R(U)>0,
\qquad
H=H(U)=T_U(R).
```

Define the partial closure budget

```math
\mathscr E(U;R)
=
\log_2\left(1+\frac{\rho(U)}{3^kR}\right),
\qquad
\varepsilon=n-u\log_2 3>0.
```

Then its comparison with the row excess has the exact integer form

```math
\boxed{
\mathscr E(U;R)-\varepsilon
=
\log_2\frac{3^{u-k}H}{2^{n-B}R}.}
```

Consequently,

```math
\boxed{
\mathscr E(U;R)<\varepsilon
\iff
3^{u-k}H<2^{n-B}R.}
```

For the lower-mechanical prefix, the one-positions are
$j_t=\lfloor tn/u\rfloor$, $0\le t<k$.  Put

```math
\delta=\frac{\varepsilon}{u}.
```

Then the sharper geometric bound is

```math
\boxed{
\frac{\rho(U)}{3^k}
\le
\frac{2^{k\delta}-1}{3(2^\delta-1)},}
```

and hence

```math
\boxed{
\mathscr E(U;R)
\le
\log_2\left(
1+
\frac{2^{k\delta}-1}{3R(2^\delta-1)}
\right).}
```

In particular, scalar exhaustion
$\mathscr E(U;R)\ge\varepsilon$ requires

```math
\boxed{
R
\le
\frac{2^{k\delta}-1}
{3(2^\delta-1)(2^\varepsilon-1)}.}
```

A simpler coarse bound is

```math
\boxed{
\mathscr E(U;R)
<
\frac{k2^{\varepsilon}}{3R\ln2}.}
```

and therefore scalar exhaustion also requires

```math
\boxed{
R<\frac{k2^{\varepsilon}}{3\varepsilon\ln2}.}
```

**Proof.**  The affine prefix identity gives

```math
2^BH=3^kR+\rho(U).
```

Therefore

```math
\mathscr E(U;R)
=\log_2\frac{2^BH}{3^kR},
\qquad
\varepsilon=\log_2\frac{2^n}{3^u},
```

and subtraction proves the exact comparison for arbitrary $U$.  For the
mechanical prefix,

```math
\frac{\rho(U)}{3^k}
=
\sum_{t=0}^{k-1}\frac{2^{j_t}}{3^{t+1}}.
```

Since $n/u=\log_2 3+\delta$,

```math
\frac{2^{j_t}}{3^t}
\le2^{t\delta}.
```

Summing the geometric series proves the sharp bound and its necessary residue
threshold.  Since $t<u$, each summand is also strictly below
$2^\varepsilon$, giving $\rho(U)/3^k<k2^\varepsilon/3$.  Apply
$\log_2(1+x)<x/\ln2$ for the coarse form. $\square$

There is an exact suffix interface.  Suppose a continuation $V$ has length
$N=n-B$, weight $v=u-k$, and returns $H$ to $R$.  Then

```math
\boxed{
2^NR-3^vH=\rho(V).}
```

Defining

```math
\mathscr E(V;H)
=
\log_2\left(1+\frac{\rho(V)}{3^vH}\right),
```

one has the exact additivity law

```math
\boxed{
\mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.}
```

If $\rho(V)>0$, then necessarily
$\mathscr E(U;R)<\varepsilon$.  The surviving coupled problem is not the sign
alone: the exact cross-determinant $2^NR-3^vH$ must belong to the legal suffix
numerator language and the same $V$ must satisfy itinerary, return, root,
first-loss, address, and carry constraints.

WU-R18 closes only the proposed scalar exhaustion mechanism.  It does not
prove an unconditional strict comparison for an abstract cylinder pair,
bound the forced suffix's deterministic one-count discrepancy, or solve the
suffix numerator-language membership problem.  Partial closure remains an
exact coupled interface for an early-branch meeting theorem.

## 10. Global Carry-Free And Reciprocal Contact Reductions

### WU-R19 — Global phasewise lift-zero and carry-free reduction

**Status: Proved for every hypothetical positive integer cycle with
$n\ge505$.** Work at the canonical maximum-walk root supplied by CRF-F8 and put

```math
B=\left\lceil\frac n4\right\rceil,
\qquad x=X_0.
```

Then every phase satisfies

```math
\boxed{
0<X_j=R_j<2^n,
\qquad
\upsilon_j=0,
\qquad
\kappa_j=0.
}
```

Consequently $g_j=\mathfrak e_j=0$ and every gap-compressed carry
$\widehat\kappa_t$ vanishes. This is a phasewise statement: no rerooting is
needed to locate a lift-zero representative on the final positive-cycle
branch.

**Proof.** CRF-F8 gives the positive integer $x<2^B$, hence $x+1\le2^B$.
Both accelerated branches obey

```math
T_b(q)+1\le\frac32(q+1),
\qquad b\in\{0,1\}.
```

The elementary residue-class comparison

```math
2^{\lceil n/4\rceil}<\left(\frac43\right)^n
```

holds for every $n\ge3$. Iteration from the CRF-F8 root therefore gives, for
$0\le j<n$,

```math
X_j+1
\le
\left(\frac32\right)^j(x+1)
\le
\left(\frac32\right)^n2^B
<2^n.
```

On the positive integral branch,
$X_j=R_j+2^n\upsilon_j$ with
$R_j\in[0,2^n)$ and $\upsilon_j\in\mathbb Z_{\ge0}$. Hence
$\upsilon_j=0$ and $X_j=R_j$ at every phase. The WU-R1 lift recurrence then
forces $\kappa_j=0$; the remaining conclusions follow from their
definitions. $\square$

WU-R19 does not force the canonical bridge $L$ to vanish. It removes
positive phase lifts and signed carry cancellation from the final cycle
branch while leaving the bridge/Green, cylinder-contact, and Knight
arithmetic constraints intact.

### WU-R20 — Reciprocal quarter-cylinder contact

**Status: Proved from CRF-F8 for every hypothetical positive integer cycle with
$n\ge505$.** At the CRF-F8 canonical root, split

```math
w=UV,
\qquad
|U|=B=\left\lceil\frac n4\right\rceil,
\qquad
|V|=n-B,
```

and put

```math
x=X_0,
\qquad
y=T_U(x),
\qquad
k=|U|_1.
```

Then the two blocks have reciprocal cylinder pairs:

```math
\boxed{
\mathcal C(U)=(x,y),
\qquad
\mathcal C(V)=(y,x).
}
```

Equivalently,

```math
\boxed{
2^By=3^kx+\rho(U),
\qquad
2^{n-B}x=3^{u-k}y+\rho(V).
}
```

The binary and ternary composition lifts $a,b$ of CRF-R24 both vanish for the
factorization $w=UV$.

**Proof.** CRF-F8 gives $0<x<2^B$ and pins the suffix entrance to
$y=R(V)<2^{n-B}$. Since $x$ follows $U$ and lies in the least length-$B$
cylinder range, $x=R(U)$ and $H(U)=y$. Exact return gives $H(V)=x$, proving
the reciprocal pairs and the two affine identities. Also
$R(w)=x=R(U)$ and $H(w)=x=H(V)$, so both nonnegative CRF-R24 composition lifts
are zero. $\square$

WU-R20 is independent of the extra phasewise conclusion in WU-R19: CRF-F8's
selected-root low entry and suffix singleton already suffice. WU-R19
strengthens the interpretation by identifying the actual orbit with its
least full parity-cylinder representative at every cyclic root.

## 11. Open Interfaces

The verified results leave four principal workspace interfaces; their
repository-wide priority is governed by the current IA directions:

1. use WU-R13--WU-R20 to prove an exact complexity reduction from every
   admissible nonzero bridge to a bounded-rank cap or local Laurent circuit;
2. determine whether $C_B=\tau_B-B=o(n)$ on the cycle-facing row families and
   prove deterministic weight or return failure for the unique WU-R14 late
   completion;
3. on the early branch, express WU-R17 and WU-R18 on the same parameter and
   derive a low-complexity Knight/mixed-radix circuit; a short-versus-long
   Green dichotomy is one possible lemma, not the governing target;
4. construct the six-part WU-R17/SP-R13 commuting diagram only where it
   supplies a bounded circuit for that early branch; neither
   population inclusion nor coordinate identification is currently proved.

Positive lift-excursion classification, signed carry-contact mass, and
minimum-root locking remain reusable off-branch tools, but WU-R19 removes
them from the final positive-cycle critical path for $n\ge505$.

The sharpness of the universal $1/5$ gap is a secondary open question. The
exact primitive census through $n=18$ has no value at or below $1/2$, making
a stronger $1/2$ theorem or a counterexample below it the local target for
that secondary question.
