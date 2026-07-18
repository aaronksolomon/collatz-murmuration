# Integer-Admissibility Wall Unification Results

Status: canonical exact-results note for audited wall-unification results  
Date: 2026-07-17

This file promotes the verified algebra connecting parity-cylinder carries,
canonical bridge weights, and coprime Knight order. It does not claim a
complete integer-admissibility obstruction.

## 1. Setup

Let $w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n$ have $u$ ones and put

```math
D=2^n-3^u>0,
\qquad
H=2^{n-1},
\qquad
\epsilon=n-u\log_2 3,
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}=2^\epsilon.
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
$\upsilon_j=k_j+\varepsilon_j$ with $k_j\in\mathbb Z_{\ge0}$ nearest and
$|\varepsilon_j|<1/5$. Then

```math
3^{w_j}k_j-\kappa_j-2k_{j+1}
=
2\varepsilon_{j+1}-3^{w_j}\varepsilon_j
```

is an integer of absolute value below $1$. It vanishes. The errors therefore
obey $2\varepsilon_{j+1}=3^{w_j}\varepsilon_j$, and one period gives
$\varepsilon_0=(3^u/2^n)\varepsilon_0$. Since $D>0$, every error is zero.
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
$\epsilon=n-u\log_2 3>0$. If

```math
\boxed{
\min_jQ_j^{\mathrm{int}}
>
\log_2\frac5{1-2^{-\epsilon}},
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
\log_2\frac5{1-2^{-\epsilon}}.
```

Take the contrapositive. $\square$

This is an orbit-wide threshold; high quality at one selected phase is not
sufficient.

## 3. Exact Gap-Carry Coordinates

### WU-R3 — Phase-source and gap-source identities

**Status: Proved.** Since $R_j$ is the canonical cylinder residue,
$2^n\mid E_j$. Put $e_j=E_j/2^n$. Then

```math
2e_{j+1}=3^{w_j}e_j+\kappa_jD
```

and

```math
\boxed{
e_0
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
e_0
=
\sum_{t=0}^{u-1}
\widehat\kappa_t\omega_t2^{-L_t}.
}
```

**Proof.** Iterate the recurrence for $e_j$ around one period and use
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

## 4. Coprime Carry--Knight Syzygy And R47 Transfer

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
WU-R7 with R47 shows that R47 admissibility is equivalent to vanishing of the
associated signed carry polynomial at $\gamma$. Thus WU-R7 transfers R47 but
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

Writing $\epsilon=n-u\log_2 3$, one has

```math
\mu_{n,u}
\ge
\frac\epsilon u
+
\frac{d}{u(u-1)}.
```

Hence the simpler sufficient threshold

```math
\boxed{
x_{\min}
>
\frac1{
3\left(2^{\epsilon/u+d/[u(u-1)]}-1\right)
}
}
```

also locks the minimum root. Dropping the positive $\epsilon/u$ term recovers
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
$tn/u-t\log_2 3=t\epsilon/u$ proves the simpler bound. The minimum root has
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
Green measure from W8 and put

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

WU-R9 is the exact interface to W8--W9. Those results control Green mass by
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
=B_{\text{tail}}-\log_2 3-\epsilon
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

**Proof.** F8 gives $\upsilon_{B_{\text{tail}}}=0$ and
$X_{B_{\text{tail}}}<2^{n-B_{\text{tail}}}$. Let $j_s$ be the first odd
phase at or after $B_{\text{tail}}$ and $j_t$ the odd phase immediately before
the first later overflow. WU-R10 gives
$X_{j_t}\ge(2^{n+1}-1)/3$, while preceding zero steps give
$X_{j_s}\le X_{B_{\text{tail}}}$.

For odd-step indices, $j_r=\lfloor rn/u\rfloor-L_r$. Multiplying the exact
odd-step ratios from $s$ to $t$ and using the torus closure identity gives

```math
\log_2\frac{X_{j_t}}{X_{j_s}}
<L_t-L_s+1+\epsilon.
```

The two endpoint bounds give the strict lower bound
$B_{\text{tail}}+1-\log_2 3+\log_2(1-2^{-n-1})$. Hence
$L_t-L_s>A_{\text{tail}}$, proving the integer rise.

Finally,

```math
\pi_0(r)>\frac1{2\Lambda_{n,u}u}
```

because
$\tfrac12 3^{u-1}<\omega_r\le2^\epsilon3^{u-1}$.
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

**Proof.** Take the contrapositive of WU-R11. Starting from the F8 lift-zero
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

*By R17's first-loss cylinder congruence, F8's bound $0<x<2^B$, and uniqueness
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

*By WU-R13 for the prefix, parity-cylinder uniqueness modulo $2^B$, and F8's
exact suffix pin $y_B=R(V)<2^{n-B}$.*

## 9. Open Interfaces

The verified results leave three primary debts:

1. classify the prefix lift-excursion language in WU-R12 and connect it to
   R24--R26 or the ungrouped WU-R7 phase polynomial;
2. determine whether $\tau_B-B=o(n)$ on the cycle-facing row families and
   audit the unique WU-R14 completion on every computationally feasible row;
3. identify any additional localized family on which signed Knight support is
   useful; uniform compression already fails in the exact $n\le18$ census;
4. determine the row families on which minimum-root locking is useful, without
   treating it as a universal selector.

The sharpness of the universal $1/5$ gap is a secondary open question. The
exact primitive census through $n=18$ has no value at or below $1/2$, making
a stronger $1/2$ theorem or a counterexample below it the immediate target.
