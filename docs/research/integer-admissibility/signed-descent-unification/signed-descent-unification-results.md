# Signed Descent Unification Results

Date: 2026-07-31

Status: active proved-results layer for the signed descent/bridge unification

Scope: exact signed top-peel separation, descent first return, coprime
descent--Knight--character equivalence, height-zero closure, discrete-log
lift budgets, ballot/CRT localization, sparse norm gates, and a positive
descent floor; no classification of all signed cycles

Governing work ledger:
[`signed-descent-unification-work.md`](./signed-descent-unification-work.md)

Proof and symbol audit:
[`signed-descent-unification-proof-audit.md`](./signed-descent-unification-proof-audit.md)

This file follows
[`docs/research/results-file-standard.md`](../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable
named-subresult rules.

## 1. Setting And Imported Foundations

Fix a signed row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u\ne0,
\qquad
Q:=|D|,
\qquad
s:=\operatorname{sgn}(D).
```

Let $a=(a_t)_t$ be the binary lower-mechanical increment word and let
$L=(L_t)_t$ be a legal temporal bridge with

```math
H:=\operatorname{ht}(L),
\qquad
g_t:=a_t+L_t-L_{t+1}\ge0,
\qquad
v_t:=2^{H-L_t}.
```

Write

```math
(Ay)_t
:=
(\mathsf A_a^{\mathrm{br}}y)_t
=
2^{a_t+1}y_{t+1}-3y_t.
```

The following established facts are imported under their exact hypotheses:

1. NDC-R1--NDC-R4 give the sign of $A^{-1}$, signed magnitude repayment,
   cap descent, and the two top-peel conventions.
2. NDC-R7--NDC-R10b give signed odd-gap dynamics, Brox's positive descent
   sources $\mathscr H_i$, their quotient circuit, and the exact low-descent
   boundary.
3. CRF-R47--CRF-R50 and CBR-R2 give the coprime lifted-height character
   $\mathcal P_L$, canonical Knight unit, and Knight boundary polynomial.
4. CTF-R18--CTF-R19 give the positive-$D$ coarea-to-defect compression.
5. CC-R11 and IA-R9.0 give the explicit positive determinant and cycle-size
   bounds used only in SDU-R8.

## SDU-R1. Signed Top-Peel Background Identity

**Status: Proved for every signed integer-admissible legal bridge.**

Let

```math
\widehat\eta
:=
sA^{-1}v\in\mathbb Z_{>0}^u,
\qquad
A\widehat\eta=sv,
```

and let $e:=\mathbf1_{\{L=H\}}$. Exact valuation gives

```math
\widehat\eta'
:=
\frac{\widehat\eta-e}{2}
\in\mathbb Z_{\ge0}^u.
```

Define the geometry-localized and actual valuation-peel sources by

```math
q^{\mathrm{loc}}
:=
\frac{v-Ae}{2},
\qquad
q_s^{\mathrm{act}}
:=
A\widehat\eta'
=
\frac{sv-Ae}{2}.
```

Then

```math
\boxed{
q_s^{\mathrm{act}}
=
q^{\mathrm{loc}}
-
\frac{1-s}{2}v.
}
\tag{SDU-R1.1}
```

Moreover,

```math
\boxed{
A^{-1}q^{\mathrm{loc}}
=
\frac{s\widehat\eta-e}{2}.
}
\tag{SDU-R1.2}
```

Thus $A^{-1}q^{\mathrm{loc}}\ge0$ when $D>0$, while
$A^{-1}q^{\mathrm{loc}}<0$ coordinatewise when $D<0$. On the negative
branch,

```math
q_-^{\mathrm{act}}=q^{\mathrm{loc}}-v.
\tag{SDU-R1.3}
```

The two sources nevertheless determine the same cokernel class because
$v=sA\widehat\eta\in A\mathbb Z^u$.

**Proof.** The displayed formulas follow by applying $A$ to
$(\widehat\eta-e)/2$ and subtracting the two source definitions. Equation
(SDU-R1.2) uses $A^{-1}v=s\widehat\eta$. If $s=1$, it is
$(\widehat\eta-e)/2\ge0$. If $s=-1$, it is
$-(\widehat\eta+e)/2<0$. The cokernel conclusion follows from
$q_-^{\mathrm{act}}-q^{\mathrm{loc}}=-v\in A\mathbb Z^u$. $\square$

**Scope note.** A cap class does not determine the ordered integral Green
lift. Positive determinant is exactly the branch on which the localized
source and positive-response representative coincide without a full-source
background.

## SDU-R2. Signed Descent-Return Conjugacy

**Status: Proved for primitive signed odd cycles with at least one positive
gap.**

Let $r$ be the positive odd magnitude immediately after a positive gap and
put

```math
p:=\nu_2(r+s),
\qquad
M:=\operatorname{odd}(r+s).
```

For $s=-1$, exclude the terminal boundary $r=1$, where $r+s=0$. Define

```math
\boxed{
\Psi_s(r)
:=
\operatorname{odd}
\left(
3^{\nu_2(r+s)}\operatorname{odd}(r+s)-s
\right).
}
\tag{SDU-R2.1}
```

If

```math
h:=\nu_2(3^pM-s),
```

then the next post-descent minimum is

```math
r'
=
\Psi_s(r)
=
\frac{3^pM-s}{2^h}.
\tag{SDU-R2.2}
```

Modulo cyclic rotation, primitive signed odd cycles having $\delta\ge1$
positive-gap sites are in bijection with primitive periodic orbits of
$\Psi_s$. If the orbit data are $(p_i,h_i)_{i\in\mathbb Z/\delta\mathbb Z}$,
then

```math
\boxed{
u=\sum_i p_i,
\qquad
z=\sum_i h_i,
\qquad
n=u+z.
}
\tag{SDU-R2.3}
```

**Proof.** On a zero-gap edge, the signed odd-gap equation becomes

```math
2(x_{t+1}+s)=3(x_t+s).
```

Starting from $r+s=2^pM$, exactly $p-1$ zero-gap phases are possible before
the next positive gap. The pre-descent magnitude is

```math
P=2\cdot3^{p-1}M-s.
```

The next gap equation gives

```math
3P+s=2(3^pM-s)=2^{h+1}r',
```

which proves (SDU-R2.2). Conversely, this construction inserts $p-1$
zero-gap phases followed by one gap of height $h$ and reconstructs every
odd magnitude integrally. Periodic return closes the signed odd cycle, and
the segment counts give (SDU-R2.3). A repeated return state forces the same
deterministic future, so least period is preserved in both directions.
$\square$

The NDC-R10 quotient at this root is exactly $M$, up to the cyclic indexing
declared there. Thus the natural state-space complexity is $\delta$, not
$u$.

## SDU-R3. Exact Descent--Knight--Character Equivalence

**Status: Proved on coprime signed rows with $Q>1$ and $\delta\ge1$.**

Assume $\gcd(n,u)=1$ and choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$
with

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

The canonical Knight unit modulo $Q$ is

```math
\gamma:=2^{q_{\mathrm K}}3^{-k_{\mathrm K}},
\qquad
\gamma^u=2,
\qquad
\gamma^n=3,
\qquad
\gamma^z=\frac32.
\tag{SDU-R3.1}
```

Put $r_t:=[tz]_u$ and use the canonical lifted-height character

```math
\mathcal P_L(Y)
:=
\sum_{t=0}^{u-1}Y^{-uL_t-r_t}.
```

Define its descent boundary by

```math
\operatorname{Bd}_{\mathrm{desc}}(L;Y)
:=
\sum_{t=0}^{u-1}
Y^{-uL_t-r_t}(Y^{ug_t}-1).
\tag{SDU-R3.2}
```

Then the exact Laurent identity is

```math
\boxed{
\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=
(Y^z-1)\mathcal P_L(Y).
}
\tag{SDU-R3.3}
```

In particular,

```math
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
=
\frac12\mathcal P_L(\gamma)
\pmod Q.
\tag{SDU-R3.4}
```

The bridge character satisfies

```math
\boxed{
\operatorname{Char}_{a,0}(v)
\equiv
\gamma^{uH+n(u-1)}\mathcal P_L(\gamma)
\equiv
2\gamma^{uH+n(u-1)}
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
\pmod Q.
}
\tag{SDU-R3.5}
```

List the positive-gap sites as $\tau_i$, with NDC-R10 data $(h_i,d_i)$,
and put

```math
E_i^{\mathrm{desc}}
:=
-uL_{\tau_i}-r_{\tau_i}.
```

Then

```math
\boxed{
E_{i+1}^{\mathrm{desc}}-E_i^{\mathrm{desc}}
=
uh_i-zd_i,
}
\tag{SDU-R3.6}
```

and

```math
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
=
\sum_i
\gamma^{E_i^{\mathrm{desc}}}(2^{h_i}-1).
\tag{SDU-R3.7}
```

For every descent root $i$, define

```math
C_i
:=
n(u-d_{i-1})+uL_{\tau_i}+r_{\tau_i}.
```

Then Brox's positive source obeys

```math
\boxed{
\mathscr H_i
\equiv
\gamma^{C_i}
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
\pmod Q.
}
\tag{SDU-R3.8}
```

Finally, let

```math
\mathcal V_L(X)
:=
\sum_{r=0}^{u-1}2^{H-L_r^{\mathrm K}}X^{u-1-r}
```

and define its sign-uniform Knight boundary by the CBR-R2 formula

```math
Q_L^{\mathrm K}(X)
\equiv
(X-1)\mathcal V_L(X)
\pmod{X^u-2},
\qquad
\deg Q_L^{\mathrm K}<u.
```

Then

```math
\boxed{
Q_L^{\mathrm K}(\gamma)
\equiv
2^{H+1}\gamma^{u-1}(\gamma-1)
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
\pmod Q.
}
\tag{SDU-R3.9}
```

Every displayed prefactor is a unit modulo $Q$. Hence

```math
\boxed{
Q\mid\mathscr H_i
\iff
\mathcal P_L(\gamma)=0
\iff
\operatorname{Char}_{a,0}(v)\equiv0
\iff
Q_L^{\mathrm K}(\gamma)\equiv0
\pmod Q.
}
\tag{SDU-R3.10}
```

**Proof.** The mechanical residues satisfy

```math
r_{t+1}=r_t+z-ua_t.
```

Using $g_t=a_t+L_t-L_{t+1}$ gives

```math
-uL_t-r_t+ug_t
=
z-uL_{t+1}-r_{t+1}.
```

Cyclic summation proves (SDU-R3.3), and (SDU-R3.1) gives (SDU-R3.4).

The $t$th character term has dyadic exponent
$t+\lfloor tz/u\rfloor+H-L_t$ and ternary exponent $u-1-t$.
The monomial correspondence $2^A3^B\mapsto\gamma^{uA+nB}$ reduces its
exponent to $uH+n(u-1)-uL_t-r_t$, proving (SDU-R3.5).

Across one descent block, bridge and residue increments give (SDU-R3.6);
only positive gaps contribute to (SDU-R3.2), proving (SDU-R3.7). Applying
the same monomial correspondence to NDC-R10.1 shows that its successive
exponents differ from $E_{i+\ell}^{\mathrm{desc}}$ by the constant $C_i$,
which proves (SDU-R3.8).

CBR-R2 gives

```math
Q_L^{\mathrm K}(\gamma)
\equiv
(\gamma-1)\mathcal V_L(\gamma),
\qquad
\mathcal V_L(\gamma)
=
2^H\gamma^{u-1}\mathcal P_L(\gamma).
```

Combining this with (SDU-R3.4) proves (SDU-R3.9). The factors $2$ and
$\gamma$ are units. If a prime divisor of $Q$ also divided $\gamma-1$,
then $2=\gamma^u\equiv1$ modulo that prime, impossible. Thus $\gamma-1$
is a unit modulo $Q$, proving (SDU-R3.10). $\square$

**Interpretation.** Descent compression is discrete boundary extraction
from the dense lifted-height graph. It does not supply a second obstruction:
Brox, Knight, character, and bridge-boundary coordinates evaluate the same
class. CTF adds the proper dyadic truncations that descent compression
forgets.

## SDU-R4. Primitive Negative Height-Zero Classification

**Status: Proved.**

The only primitive negative integer cycle with bridge height zero and
$0<z<u$ is the $-5$ cycle on row $(n,u)=(3,2)$.

**Proof.** If $d:=\gcd(u,z)>1$, the lower-mechanical increment word has
period $u/d$. With $L=0$, the actual gap word equals that increment word,
so the reconstructed parity word is a $d$-fold proper power and is not
primitive.

Assume $\gcd(u,z)=1$ and $Q>1$. Since $L=0$, the lifted-height character is

```math
\mathcal P_0(\gamma)
=
\sum_{r=0}^{u-1}\gamma^{-r}
=
\frac{1-\gamma^{-u}}{1-\gamma^{-1}}
=
\frac{1/2}{1-\gamma^{-1}}.
```

The numerator and denominator are units modulo $Q$ by SDU-R3, so this
character does not vanish and the bridge is not integer-admissible.

It remains to take $Q=1$, so $3^u-2^n=1$. If $u\ge2$, then $n\ge3$ and
reduction modulo eight makes $u=2v$ even. Hence

```math
(3^v-1)(3^v+1)=2^n.
```

The two factors are powers of two differing by two, so they are $2$ and
$4$. Thus $v=1$, $u=2$, and $n=3$, which is exactly NDC-R6a's $-5$ cycle.
The case $u=1$ is incompatible with $n>u$ and $3-2^n=1$. $\square$

**Consequence.** Every new primitive negative cycle has positive bridge
height. This closes the height-zero boundary left open after NDC-R7a.

## SDU-R5. Dual Discrete-Log Lift Budgets

**Status: Proved for every periodic orbit in SDU-R2.**

Use the orbit data

```math
r_i+s=2^{p_i}M_i,
\qquad
3^{p_i}M_i-s=2^{h_i}r_{i+1},
```

with $M_i,r_i$ positive odd. The exact mixed-radix pins are

```math
3^{p_i}M_i\equiv s\pmod{2^{h_i}},
\qquad
2^{h_i}r_{i+1}\equiv-s\pmod{3^{p_i}}.
\tag{SDU-R5.1}
```

For $h_i\ge3$, let $\pi_i$ be the least positive representative of the
permitted class of $p_i$ modulo $2^{h_i-2}$. Let $\eta_i$ be the least
positive representative of the permitted class of $h_i$ modulo
$2\cdot3^{p_i-1}$. Then unique integers $\ell_i,k_i\ge0$ satisfy

```math
\boxed{
p_i=\pi_i+\ell_i2^{h_i-2},
\qquad
h_i=\eta_i+k_i\,2\cdot3^{p_i-1}.
}
\tag{SDU-R5.2}
```

They obey the exact global budgets

```math
\boxed{
\sum_{h_i\ge3}\ell_i2^{h_i-2}\le u,
\qquad
\sum_i k_i\,2\cdot3^{p_i-1}\le z.
}
\tag{SDU-R5.3}
```

Consequently,

```math
\#\{i:h_i\ge H_0,\ \ell_i>0\}
\le
\frac{u}{2^{H_0-2}}
\qquad(H_0\ge3),
\tag{SDU-R5.4}
```

and

```math
\#\{i:p_i\ge P_0,\ k_i>0\}
\le
\frac{z}{2\cdot3^{P_0-1}}
\qquad(P_0\ge1).
\tag{SDU-R5.5}
```

There is also the exact finite-symbol law

```math
\boxed{
3\mid M_{i+1}
\iff
h_i\text{ is even}.
}
\tag{SDU-R5.6}
```

**Proof.** The first congruence in (SDU-R5.1), after multiplying by
$M_i^{-1}$, determines $p_i$ in the cyclic group generated by $3$ modulo
$2^{h_i}$. For $h_i\ge3$, this group has order $2^{h_i-2}$. The second
congruence determines $h_i$ because $2$ has order
$2\cdot3^{p_i-1}$ modulo $3^{p_i}$. This proves (SDU-R5.2). Subtract the
least representatives and use $\sum p_i=u$, $\sum h_i=z$ to obtain
(SDU-R5.3); counting positive lift indices gives (SDU-R5.4)--(SDU-R5.5).

Modulo three, the second pin says
$r_{i+1}\equiv-s2^{-h_i}$. Therefore $r_{i+1}+s$ is divisible by three
exactly when $h_i$ is even. Removing powers of two does not change
divisibility by three, proving (SDU-R5.6). $\square$

## SDU-R6. Determinant-Ballot Root And Proper Descent CRT

**Status: Proved for every nonboundary periodic orbit in SDU-R2.**

Put

```math
R_i:=\frac{r_i+s}{2}=2^{p_i-1}M_i.
```

The return equations give

```math
2^{h_i+p_i}R_{i+1}-3^{p_i}R_i
=
s\,2^{p_i-1}(2^{h_i}-1).
\tag{SDU-R6.1}
```

For $s=1$, retain this orientation. For $s=-1$, reverse every cyclic edge.
In either case this gives a positive circuit

```math
A_iY_{i+1}-B_iY_i=q_i,
\qquad
q_i>0,
\qquad
\prod_iA_i-\prod_iB_i=Q>0,
\tag{SDU-R6.2}
```

where one coefficient family consists of powers at least $4$ of two and the
other of powers at least $3$ of three.

Let $i_*$ be a global minimum of $Y$. Every nonempty backward block $I$
ending at $i_*$ satisfies

```math
\boxed{A_I>B_I.}
\tag{SDU-R6.3}
```

Equivalently, the backward partial sums of
$\log(A_i/B_i)$ are all positive. No nonempty block has $A_I=B_I$, so the
exponent necklace has a unique cyclic root with this property. The global
minimum phase is therefore determined by the exponent data alone.

Let $\mu:=\min_i r_i$ and

```math
\mathcal L:=\log\frac{2^n}{3^u}.
```

Then

```math
0<\mathcal L\le\frac{\delta}{\mu}
\quad(s=1),
\qquad
0<-\mathcal L\le\frac{\delta}{\mu-1}
\quad(s=-1).
\tag{SDU-R6.4}
```

Hence the minimum shifted state satisfies

```math
Y_{i_*}
\le
Y_{\mathrm{dir}}
:=
\frac12\left(1+\frac{\delta}{|\mathcal L|}\right).
\tag{SDU-R6.5}
```

Set

```math
r_{\mathrm{dir}}
:=
1+
\left\lfloor
\log_{12}\max\{1,Y_{\mathrm{dir}}\}
\right\rfloor.
\tag{SDU-R6.6}
```

If $\delta>2r_{\mathrm{dir}}$, a backward/forward proper window of radius
$r_{\mathrm{dir}}$ uniquely reconstructs $Y_{i_*}$ by two coprime
congruences whose combined modulus is at least $12^{r_{\mathrm{dir}}}$.

**Proof.** Equation (SDU-R6.1) is a direct substitution of SDU-R2.2. Edge
reversal on the negative branch swaps the two coefficient products and
makes every source positive, proving (SDU-R6.2). For a backward block ending
at the minimum,

```math
q_I=A_IY_{i_*}-B_IY_{i_*-|I|}
\le(A_I-B_I)Y_{i_*},
```

so (SDU-R6.3) follows. Distinct powers of two and three prevent a zero block
sum. The cyclic minimum lemma for distinct partial sums gives the unique
root.

Multiplying the un-oriented descent equations yields

```math
\frac{2^n}{3^u}
=
\prod_i
\left(
1+s\frac{2^{h_i}-1}{3^{p_i}M_i}
\right).
```

For $s=1$, use $\log(1+x)\le x\le1/r_{i+1}$. For $s=-1$, use
$-\log(1-x)\le x/(1-x)<1/(r_{i+1}-1)$. Summing proves
(SDU-R6.4)--(SDU-R6.5).

For a backward block $I^-$ and forward block $I^+$ at the ballot root,
interval contraction gives

```math
Y_{i_*}\equiv A_{I^-}^{-1}q_{I^-}\pmod{B_{I^-}},
\qquad
Y_{i_*}\equiv-B_{I^+}^{-1}q_{I^+}\pmod{A_{I^+}}.
```

The moduli are coprime, and a radius-$r$ pair has product at least
$3^r4^r=12^r$. The choice (SDU-R6.6) makes that modulus larger than the
state bound, so the CRT representative is unique. $\square$

## SDU-R7. Sparse Descent Polynomial And Common-Norm Gates

**Status: Proved as necessary conditions on coprime signed rows with
$Q>1$.**

Define

```math
\operatorname{Poly}_{\mathrm{desc}}(L;X)
:=
\sum_{t:g_t>0}
2^{H-L_t}(2^{g_t}-1)X^{u-r_t}.
\tag{SDU-R7.1}
```

This polynomial has exactly $\delta$ positive terms, distinct exponents in
$\{1,\ldots,u\}$, and coefficients of the restricted form
$2^{H-L_t}(2^{g_t}-1)$. At the canonical Knight unit,

```math
\boxed{
\operatorname{Poly}_{\mathrm{desc}}(L;\gamma)
\equiv
\gamma^{u(H+1)}
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
\pmod Q.
}
\tag{SDU-R7.2}
```

Therefore signed integer closure implies both necessary divisibilities

```math
\boxed{
Q\mid
\operatorname{Res}
\left(
\operatorname{Poly}_{\mathrm{desc}}(L;X),
X^u-2
\right),
}
\tag{SDU-R7.3}
```

```math
\boxed{
Q\mid
\operatorname{Res}
\left(
\operatorname{Poly}_{\mathrm{desc}}(L;X),
X^n-3
\right).
}
\tag{SDU-R7.4}
```

**Proof.** Since $\gamma^u=2$, multiplication of each term in
(SDU-R3.7) by $\gamma^{u(H+1)}$ gives exactly (SDU-R7.1) evaluated at
$\gamma$. Coprimality makes the residues $r_t$ distinct, proving the support
claim. On a closed cycle, SDU-R3 makes (SDU-R7.2) zero modulo $Q$, while
$\gamma$ is also a root modulo $Q$ of both $X^u-2$ and $X^n-3$. The integer
Bézout identities for each resultant then give
(SDU-R7.3)--(SDU-R7.4). $\square$

**Scope note.** These are necessary common-norm gates, not independent
root conditions and not a proved prime-local exclusion. Rank three is the
first unresolved sparse case after the classified signed atoms.

## SDU-R8. Cap-Free Positive Descent Floor

**Status: Proved for every hypothetical coprime nontrivial positive cycle,
conditional on imported CC-R11 and IA-R9.0.**

Every such cycle has

```math
\boxed{\delta\ge41.}
\tag{SDU-R8.1}
```

**Proof.** Brox's NDC-R10.8 estimate on the positive branch is

```math
Q
<
\delta\,2^{n-A_\delta u},
\qquad
A_\delta
=
\frac{\log_2 3-1}{(\log_2 3)^\delta-1}.
```

CC-R11 gives

```math
Q>10^{-3}n^{-13.3}2^n.
```

Thus every candidate satisfies

```math
A_\delta u
<
\log_2(1000\delta)+13.3\log_2n.
\tag{SDU-R8.2}
```

Assume $\delta\le40$. Then $A_\delta\ge A_{40}$. Certified interval
arithmetic using $1.5849<\log_2 3<1.585$ gives

```math
A_{40}>5.833\times10^{-9}.
```

IA-R9.0 gives $u>137{,}500{,}000{,}000$ and $n<2u$. At the least possible
integer $u_*=137{,}500{,}000{,}001$,

```math
A_{40}u_*>802,
```

whereas

```math
\log_2(40{,}000)+13.3\log_2(2u_*)<521.
```

The left-minus-right difference has positive derivative for every
$u\ge u_*$, so (SDU-R8.2) is impossible. Hence $\delta\ge41$. $\square$

## Consequences And Open Boundary

The proved architecture is now exact:

```math
\text{signed odd cycle}
\longleftrightarrow
\Psi_s\text{ periodic orbit}
\longleftrightarrow
\text{positive odd quotient circuit}
\longleftrightarrow
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)=0.
```

On the positive branch, CTF-R18--CTF-R19 additionally bound descent rank and
sparse ascent tokens by coarea slack. On the negative branch, NDC-R10b and
SDU-R4 leave $-1,-5,-17$ as the complete low-rank/height-zero calibration.

The following remain open:

1. classification of primitive cap-minimal signed zeros;
2. exclusion or decomposition of the rank-three sparse descent polynomial;
3. a prime-power theorem showing that one common-norm gate fails outside the
   known atoms;
4. promotion of an arithmetic subrelation to a legal cap-component deletion;
   and
5. transport of SDU-R3 from the scalar coprime Knight unit to the noncoprime
   sheet ring.

## Source Map

| Result | Principal dependencies |
|---|---|
| SDU-R1 | NDC-R1--NDC-R4 and exact top valuation |
| SDU-R2 | NDC-R7 signed odd-gap equation |
| SDU-R3 | NDC-R10, CRF-R47--CRF-R50, CBR-R2, and IA-R6.0 |
| SDU-R4 | SDU-R3 and NDC-R6a |
| SDU-R5 | SDU-R2 and standard orders of $3$ modulo $2^h$ and $2$ modulo $3^p$ |
| SDU-R6 | SDU-R2, interval contraction, and the cyclic minimum lemma |
| SDU-R7 | SDU-R3 and resultant Bézout identities |
| SDU-R8 | NDC-R10.8, CC-R11, and IA-R9.0 |
