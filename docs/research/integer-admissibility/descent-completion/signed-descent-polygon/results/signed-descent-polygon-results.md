# Signed Descent Polygon Results

Date: 2026-08-02

Status: active proved-results layer for the signed descent/bridge unification

Scope: exact signed top-peel separation, descent first return, coprime
descent--Knight--character equivalence, height-zero closure, discrete-log
lift budgets, ballot/CRT localization, sparse norm gates, and a positive
descent floor; exact open-ray balance, immediate ray rigidity, negative
rank-three arithmetic and continued-fraction funnels, and complete coprime
signed rank-three exclusion, conditional on SDP-R8's stated imports on the
positive branch; exact coprime semimodule/gap-poset coordinates, flat core,
rank distribution, cyclic toric presentation, and cap-filling/generator-excess
law; removable-filter antichains, the principal-cone path valuation, and the
exact positive loss ladder with its no-wrap and ground-rung restrictions; no
classification of all signed cycles; exact normalized ground residue,
comparable-rung carry corridors, a cycle-facing temporal-support floor, and
no-wrap higher-rung exclusion

Governing work ledger:
[`signed-descent-polygon-work-02.md`](../work/signed-descent-polygon-work-02.md)

Proof and symbol audit:
[`signed-descent-polygon-proof-audit.md`](../archive/audits/signed-descent-polygon-proof-audit.md)

Loss-ladder return audit:
[`packet-09-assessment-proof-audit-2026-08-02.md`](../archive/audits/packet-09-assessment-proof-audit-2026-08-02.md)

This file follows
[`docs/research/results-file-standard.md`](../../../../results-file-standard.md),
including its stable-label, status, scope, derivation, and reusable
named-subresult rules.

## External Literature And Attribution Boundary

The authoritative folder-local bibliography and claim-locator map is
[`sources.md`](../references/sources.md). The complete external records used in this file
are:

- **SDP-S1:** Georges Rhin, “Approximants de Padé et mesures effectives
  d'irrationalité,” in *Séminaire de Théorie des Nombres, Paris 1985–86*,
  Progress in Mathematics **71**, Birkhäuser Boston (1987), 155–164;
  [DOI and publisher record](https://doi.org/10.1007/978-1-4757-4267-1_11).
  The underlying locator is the proposition on original printed p. 160.
- **SDP-S2:** Jason Siefken, “A Minimal Subsystem of the Kari–Culik Tilings,”
  *Ergodic Theory and Dynamical Systems* **37**(5) (2017), 1607–1634;
  [DOI and publisher record](https://doi.org/10.1017/etds.2015.118),
  [lawful full text](https://arxiv.org/abs/1410.1572). Proposition 31,
  author-manuscript p. 27, is the sign-symmetric formulation logically imported
  by SDP-R15.
- **SDP-S3:** John Simons and Benne M. M. de Weger, “Theoretical and
  Computational Bounds for $m$-Cycles of the $3n+1$ Problem,” *Acta
  Arithmetica* **117**(1) (2005), 51–70;
  [DOI and publisher record](https://doi.org/10.4064/aa117-1-3),
  [lawful published full text](https://eudml.org/doc/278746), and
  [updated author version](https://deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf).
  Lemma 12, updated-manuscript pp. 9–10, is a Collatz verification of the
  SDP-S1 specialization.
- **SDP-S4:** Julio José Moyano-Fernández and Jan Uliczka, “Lattice Paths with
  Given Number of Turns and Semimodules over Numerical Semigroups,”
  *Semigroup Forum* **88**(3) (2014), 631–646;
  [DOI and publisher record](https://doi.org/10.1007/s00233-013-9559-7),
  [stable record](https://osnascholar.ub.uni-osnabrueck.de/handle/unios/6568),
  and [lawful full text](https://arxiv.org/abs/1209.4797). The relevant
  locators are §2, Lemmas 2.1–2.2 and Corollary 2.3; Lemma 3.4;
  Proposition 3.5; Theorems 3.6–3.7; and §4–§5.
- **SDP-S5:** Julio José Moyano-Fernández and Jan Uliczka, “Duality and
  Syzygies for Semimodules over Numerical Semigroups,” *Semigroup Forum*
  **92**(3) (2016), 675–690;
  [DOI and publisher record](https://doi.org/10.1007/s00233-015-9700-x),
  [stable record](https://osnascholar.ub.uni-osnabrueck.de/handle/unios/7786),
  and [lawful full text](https://arxiv.org/abs/1312.5627). The relevant
  locators are §4 and Theorem 4.1 for the graded module and period-two
  resolution, and §6, Lemma 6.1 and Proposition 6.2 for the dual-syzygy
  dihedral action.

Only SDP-S2, Proposition 31 is a logical external import in the new theorem
chain. SDP-S3 is a verification source. SDP-S4–SDP-S5 establish ambient
semimodule, path-counting, syzygy, and resolution precedents, but
SDP-R18–SDP-R18c remain internally proved. In particular, the legal-bridge
bijection, CTF gap-poset map, flat core and coarea identity, exact cyclic
presentation, and Collatz/Knight gauge are project-specific. The exact
claim-by-claim boundary and the translation
$(\alpha,\beta,r)=(z,u,\delta-1)$ are recorded in `sources.md`.

## 1. Setting And Imported Foundations

Fix a signed row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u\ne0,
\qquad
s:=\operatorname{sgn}(D),
\qquad
\lambda_3:=\log_2 3.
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
   bounds used only in SDP-R8.
6. CC-R10 gives the all-sign effective determinant lower bound used in
   SDP-R13; its exponent, denoted $\operatorname{exp}_{\mathrm{CC}}$ here,
   is not numerically specified in the repository.
7. SDP-S1's absolute linear-form estimate, in the sign-symmetric form recorded
   by SDP-S2, Proposition 31, gives
   $|u_0+u_1\log2+u_2\log3|\ge H^{-13.3}$ for integer coefficients and
   $H=\max(|u_1|,|u_2|)\ge2$. SDP-S3, Lemma 12 applies the same proposition
   in the Collatz setting. SDP-R15 uses the absolute theorem directly, not the
   positive-sign corollary CC-R11.
8. CTF-R13--CTF-R13c give the fixed-clock legal order-ideal lattice, its
   modular valuation, and its rational-Catalan cardinality; IA-R2.27 gives
   the exact unweighted coarea identity used in SDP-R18.
9. CRF-R6--CRF-R6a give the unique coprime legal root of each cyclic gap
   composition, and IA-R1.0 gives the cyclic transfer Smith form used in
   SDP-R18a--SDP-R18b.

## SDP-R1. Signed Top-Peel Background Identity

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
\tag{SDP-R1.1}
```

Moreover,

```math
\boxed{
A^{-1}q^{\mathrm{loc}}
=
\frac{s\widehat\eta-e}{2}.
}
\tag{SDP-R1.2}
```

Thus $A^{-1}q^{\mathrm{loc}}\ge0$ when $D>0$, while
$A^{-1}q^{\mathrm{loc}}<0$ coordinatewise when $D<0$. On the negative
branch,

```math
q_-^{\mathrm{act}}=q^{\mathrm{loc}}-v.
\tag{SDP-R1.3}
```

The two sources nevertheless determine the same cokernel class because
$v=sA\widehat\eta\in A\mathbb Z^u$.

**Proof.** The displayed formulas follow by applying $A$ to
$(\widehat\eta-e)/2$ and subtracting the two source definitions. Equation
(SDP-R1.2) uses $A^{-1}v=s\widehat\eta$. If $s=1$, it is
$(\widehat\eta-e)/2\ge0$. If $s=-1$, it is
$-(\widehat\eta+e)/2<0$. The cokernel conclusion follows from
$q_-^{\mathrm{act}}-q^{\mathrm{loc}}=-v\in A\mathbb Z^u$. $\square$

**Scope note.** A cap class does not determine the ordered integral Green
lift. Positive determinant is exactly the branch on which the localized
source and positive-response representative coincide without a full-source
background.

## SDP-R2. Signed Descent-Return Conjugacy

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
\tag{SDP-R2.1}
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
\tag{SDP-R2.2}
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
\tag{SDP-R2.3}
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

which proves (SDP-R2.2). Conversely, this construction inserts $p-1$
zero-gap phases followed by one gap of height $h$ and reconstructs every
odd magnitude integrally. Periodic return closes the signed odd cycle, and
the segment counts give (SDP-R2.3). A repeated return state forces the same
deterministic future, so least period is preserved in both directions.
$\square$

The NDC-R10 quotient at this root is exactly $M$, up to the cyclic indexing
declared there. Thus the natural state-space complexity is $\delta$, not
$u$.

## SDP-R3. Exact Descent--Knight--Character Equivalence

**Status: Proved on coprime signed rows with $\lvert D\rvert>1$ and
$\delta\ge1$.**

Assume $\gcd(n,u)=1$ and choose $q_{\mathrm K},k_{\mathrm K}\in\mathbb Z$
with

```math
q_{\mathrm K}u-k_{\mathrm K}n=1.
```

The canonical Knight unit modulo $\lvert D\rvert$ is

```math
\gamma:=2^{q_{\mathrm K}}3^{-k_{\mathrm K}},
\qquad
\gamma^u=2,
\qquad
\gamma^n=3,
\qquad
\gamma^z=\frac32.
\tag{SDP-R3.1}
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
\tag{SDP-R3.2}
```

Then the exact Laurent identity is

```math
\boxed{
\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=
(Y^z-1)\mathcal P_L(Y).
}
\tag{SDP-R3.3}
```

In particular,

```math
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
=
\frac12\mathcal P_L(\gamma)
\pmod{\lvert D\rvert}.
\tag{SDP-R3.4}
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
\pmod{\lvert D\rvert}.
}
\tag{SDP-R3.5}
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
\tag{SDP-R3.6}
```

and

```math
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
=
\sum_i
\gamma^{E_i^{\mathrm{desc}}}(2^{h_i}-1).
\tag{SDP-R3.7}
```

For every descent root $i$, define

```math
\operatorname{shift}_{\mathrm{Brox},i}
:=
n(u-d_{i-1})+uL_{\tau_i}+r_{\tau_i}.
```

Then Brox's positive source obeys

```math
\boxed{
\mathscr H_i
\equiv
\gamma^{\operatorname{shift}_{\mathrm{Brox},i}}
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)
\pmod{\lvert D\rvert}.
}
\tag{SDP-R3.8}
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
\pmod{\lvert D\rvert}.
}
\tag{SDP-R3.9}
```

Every displayed prefactor is a unit modulo $\lvert D\rvert$. Hence

```math
\boxed{
\lvert D\rvert\mid\mathscr H_i
\iff
\mathcal P_L(\gamma)=0
\iff
\operatorname{Char}_{a,0}(v)\equiv0
\iff
Q_L^{\mathrm K}(\gamma)\equiv0
\pmod{\lvert D\rvert}.
}
\tag{SDP-R3.10}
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

Cyclic summation proves (SDP-R3.3), and (SDP-R3.1) gives (SDP-R3.4).

The $t$th character term has dyadic exponent
$t+\lfloor tz/u\rfloor+H-L_t$ and ternary exponent $u-1-t$.
The monomial correspondence $2^A3^B\mapsto\gamma^{uA+nB}$ reduces its
exponent to $uH+n(u-1)-uL_t-r_t$, proving (SDP-R3.5).

Across one descent block, bridge and residue increments give (SDP-R3.6);
only positive gaps contribute to (SDP-R3.2), proving (SDP-R3.7). Applying
the same monomial correspondence to NDC-R10.1 shows that its successive
exponents differ from $E_{i+\ell}^{\mathrm{desc}}$ by the constant
$\operatorname{shift}_{\mathrm{Brox},i}$,
which proves (SDP-R3.8).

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

Combining this with (SDP-R3.4) proves (SDP-R3.9). The factors $2$ and
$\gamma$ are units. If a prime divisor of $\lvert D\rvert$ also divided
$\gamma-1$,
then $2=\gamma^u\equiv1$ modulo that prime, impossible. Thus $\gamma-1$
is a unit modulo $\lvert D\rvert$, proving (SDP-R3.10). $\square$

**Interpretation.** Descent compression is discrete boundary extraction
from the dense lifted-height graph. It does not supply a second obstruction:
Brox, Knight, character, and bridge-boundary coordinates evaluate the same
class. CTF adds the proper dyadic truncations that descent compression
forgets.

## SDP-R4. Primitive Negative Height-Zero Classification

**Status: Proved.**

The only primitive negative integer cycle with bridge height zero and
$0<z<u$ is the $-5$ cycle on row $(n,u)=(3,2)$.

**Proof.** If $d:=\gcd(u,z)>1$, the lower-mechanical increment word has
period $u/d$. With $L=0$, the actual gap word equals that increment word,
so the reconstructed parity word is a $d$-fold proper power and is not
primitive.

Assume $\gcd(u,z)=1$ and $\lvert D\rvert>1$. Since $L=0$, the lifted-height
character is

```math
\mathcal P_0(\gamma)
=
\sum_{r=0}^{u-1}\gamma^{-r}
=
\frac{1-\gamma^{-u}}{1-\gamma^{-1}}
=
\frac{1/2}{1-\gamma^{-1}}.
```

The numerator and denominator are units modulo $\lvert D\rvert$ by SDP-R3,
so this character does not vanish and the bridge is not integer-admissible.

It remains to take $\lvert D\rvert=1$, so $3^u-2^n=1$. If $u\ge2$, then
$n\ge3$ and
reduction modulo eight makes $u=2v$ even. Hence

```math
(3^v-1)(3^v+1)=2^n.
```

The two factors are powers of two differing by two, so they are $2$ and
$4$. Thus $v=1$, $u=2$, and $n=3$, which is exactly NDC-R6a's $-5$ cycle.
The case $u=1$ is incompatible with $n>u$ and $3-2^n=1$. $\square$

**Consequence.** Every new primitive negative cycle has positive bridge
height. This closes the height-zero boundary left open after NDC-R7a.

## SDP-R5. Dual Discrete-Log Lift Budgets

**Status: Proved for every periodic orbit in SDP-R2.**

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
\tag{SDP-R5.1}
```

For $h_i\ge3$, let $\operatorname{rep}_{2,i}$ be the least positive
representative of the permitted class of $p_i$ modulo $2^{h_i-2}$. Let
$\operatorname{rep}_{3,i}$ be the least positive representative of the
permitted class of $h_i$ modulo $2\cdot3^{p_i-1}$. Then unique integers
$\operatorname{lift}_{2,i},\operatorname{lift}_{3,i}\ge0$ satisfy

```math
\boxed{
p_i=\operatorname{rep}_{2,i}
+\operatorname{lift}_{2,i}2^{h_i-2},
\qquad
h_i=\operatorname{rep}_{3,i}
+\operatorname{lift}_{3,i}\,2\cdot3^{p_i-1}.
}
\tag{SDP-R5.2}
```

They obey the exact global budgets

```math
\boxed{
\sum_{h_i\ge3}\operatorname{lift}_{2,i}2^{h_i-2}\le u,
\qquad
\sum_i\operatorname{lift}_{3,i}\,2\cdot3^{p_i-1}\le z.
}
\tag{SDP-R5.3}
```

Consequently,

```math
\#\{i:h_i\ge H_0,\ \operatorname{lift}_{2,i}>0\}
\le
\frac{u}{2^{H_0-2}}
\qquad(H_0\ge3),
\tag{SDP-R5.4}
```

and

```math
\#\{i:p_i\ge P_0,\ \operatorname{lift}_{3,i}>0\}
\le
\frac{z}{2\cdot3^{P_0-1}}
\qquad(P_0\ge1).
\tag{SDP-R5.5}
```

There is also the exact finite-symbol law

```math
\boxed{
3\mid M_{i+1}
\iff
h_i\text{ is even}.
}
\tag{SDP-R5.6}
```

**Proof.** The first congruence in (SDP-R5.1), after multiplying by
$M_i^{-1}$, determines $p_i$ in the cyclic group generated by $3$ modulo
$2^{h_i}$. For $h_i\ge3$, this group has order $2^{h_i-2}$. The second
congruence determines $h_i$ because $2$ has order
$2\cdot3^{p_i-1}$ modulo $3^{p_i}$. This proves (SDP-R5.2). Subtract the
least representatives and use $\sum p_i=u$, $\sum h_i=z$ to obtain
(SDP-R5.3); counting positive lift indices gives (SDP-R5.4)--(SDP-R5.5).

Modulo three, the second pin says
$r_{i+1}\equiv-s2^{-h_i}$. Therefore $r_{i+1}+s$ is divisible by three
exactly when $h_i$ is even. Removing powers of two does not change
divisibility by three, proving (SDP-R5.6). $\square$

## SDP-R6. Determinant-Ballot Root And Proper Descent CRT

**Status: Proved for every nonboundary periodic orbit in SDP-R2.**

Put

```math
W_i^{\mathrm{ret}}
:=
\frac{r_i+s}{2}
=
2^{p_i-1}M_i.
```

The return equations give

```math
2^{h_i+p_i}W_{i+1}^{\mathrm{ret}}
-3^{p_i}W_i^{\mathrm{ret}}
=
s\,2^{p_i-1}(2^{h_i}-1).
\tag{SDP-R6.1}
```

For $s=1$, retain this orientation. For $s=-1$, reverse every cyclic edge.
Write the resulting oriented state as $W_i^{\mathrm{bal}}$. In either case
this gives a positive circuit

```math
\mathfrak a_i^{\mathrm{bal}}W_{i+1}^{\mathrm{bal}}
-
\mathfrak b_i^{\mathrm{bal}}W_i^{\mathrm{bal}}
=
\mathfrak q_i^{\mathrm{bal}},
\qquad
\mathfrak q_i^{\mathrm{bal}}>0,
\qquad
\prod_i\mathfrak a_i^{\mathrm{bal}}
-
\prod_i\mathfrak b_i^{\mathrm{bal}}
=
\lvert D\rvert>0,
\tag{SDP-R6.2}
```

where one coefficient family consists of powers at least $4$ of two and the
other of powers at least $3$ of three.

Let $i_*$ be a global minimum of $W^{\mathrm{bal}}$. Every nonempty backward
block $I$ ending at $i_*$ satisfies

```math
\boxed{\mathfrak a_I^{\mathrm{bal}}>\mathfrak b_I^{\mathrm{bal}}.}
\tag{SDP-R6.3}
```

Equivalently, the backward partial sums of
$\log(\mathfrak a_i^{\mathrm{bal}}/\mathfrak b_i^{\mathrm{bal}})$ are all
positive. No nonempty block has
$\mathfrak a_I^{\mathrm{bal}}=\mathfrak b_I^{\mathrm{bal}}$, so the exponent
necklace has a unique cyclic root with this property. The global minimum
phase is therefore determined by the exponent data alone.

Let $\mu:=\min_i r_i$ and

```math
\mathcal L_{n,u}:=\log\frac{2^n}{3^u}.
```

Then

```math
0<\mathcal L_{n,u}\le\frac{\delta}{\mu}
\quad(s=1),
\qquad
0<-\mathcal L_{n,u}\le\frac{\delta}{\mu-1}
\quad(s=-1).
\tag{SDP-R6.4}
```

Hence the minimum shifted state satisfies

```math
W_{i_*}^{\mathrm{bal}}
\le
W_{\mathrm{dir}}^{\mathrm{bal}}
:=
\frac12\left(1+\frac{\delta}{\lvert\mathcal L_{n,u}\rvert}\right).
\tag{SDP-R6.5}
```

Set

```math
\operatorname{rad}_{\mathrm{dir}}
:=
1+
\left\lfloor
\log_{12}\max\{1,W_{\mathrm{dir}}^{\mathrm{bal}}\}
\right\rfloor.
\tag{SDP-R6.6}
```

If $\delta>2\operatorname{rad}_{\mathrm{dir}}$, a backward/forward proper
window of radius $\operatorname{rad}_{\mathrm{dir}}$ uniquely reconstructs
$W_{i_*}^{\mathrm{bal}}$ by two coprime congruences whose combined modulus is
at least $12^{\operatorname{rad}_{\mathrm{dir}}}$.

**Proof.** Equation (SDP-R6.1) is a direct substitution of SDP-R2.2. Edge
reversal on the negative branch swaps the two coefficient products and
makes every source positive, proving (SDP-R6.2). For a backward block ending
at the minimum,

```math
\mathfrak q_I^{\mathrm{bal}}
=
\mathfrak a_I^{\mathrm{bal}}W_{i_*}^{\mathrm{bal}}
-
\mathfrak b_I^{\mathrm{bal}}W_{i_*-|I|}^{\mathrm{bal}}
\le
(\mathfrak a_I^{\mathrm{bal}}-\mathfrak b_I^{\mathrm{bal}})
W_{i_*}^{\mathrm{bal}},
```

so (SDP-R6.3) follows. Distinct powers of two and three prevent a zero block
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
(SDP-R6.4)--(SDP-R6.5).

For a backward block $I^-$ and forward block $I^+$ at the ballot root,
interval contraction gives

```math
W_{i_*}^{\mathrm{bal}}
\equiv
(\mathfrak a_{I^-}^{\mathrm{bal}})^{-1}
\mathfrak q_{I^-}^{\mathrm{bal}}
\pmod{\mathfrak b_{I^-}^{\mathrm{bal}}},
\qquad
W_{i_*}^{\mathrm{bal}}
\equiv
-(\mathfrak b_{I^+}^{\mathrm{bal}})^{-1}
\mathfrak q_{I^+}^{\mathrm{bal}}
\pmod{\mathfrak a_{I^+}^{\mathrm{bal}}}.
```

The moduli are coprime, and a radius-$r$ pair has product at least
$3^r4^r=12^r$. The choice (SDP-R6.6) makes that modulus larger than the
state bound, so the CRT representative is unique. $\square$

## SDP-R7. Sparse Descent Polynomial And Common-Norm Gates

**Status: Proved as necessary conditions on coprime signed rows with
$\lvert D\rvert>1$.**

Define

```math
\operatorname{Poly}_{\mathrm{desc}}(L;X)
:=
\sum_{t:g_t>0}
2^{H-L_t}(2^{g_t}-1)X^{u-r_t}.
\tag{SDP-R7.1}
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
\pmod{\lvert D\rvert}.
}
\tag{SDP-R7.2}
```

Therefore signed integer closure implies both necessary divisibilities

```math
\boxed{
\lvert D\rvert\mid
\operatorname{Res}
\left(
\operatorname{Poly}_{\mathrm{desc}}(L;X),
X^u-2
\right),
}
\tag{SDP-R7.3}
```

```math
\boxed{
\lvert D\rvert\mid
\operatorname{Res}
\left(
\operatorname{Poly}_{\mathrm{desc}}(L;X),
X^n-3
\right).
}
\tag{SDP-R7.4}
```

**Proof.** Since $\gamma^u=2$, multiplication of each term in
(SDP-R3.7) by $\gamma^{u(H+1)}$ gives exactly (SDP-R7.1) evaluated at
$\gamma$. Coprimality makes the residues $r_t$ distinct, proving the support
claim. On a closed cycle, SDP-R3 makes (SDP-R7.2) zero modulo
$\lvert D\rvert$, while $\gamma$ is also a root modulo $\lvert D\rvert$ of
both $X^u-2$ and $X^n-3$. The integer Bézout identities for each resultant
then give
(SDP-R7.3)--(SDP-R7.4). $\square$

**Scope note.** These are necessary common-norm gates, not independent
root conditions and not a proved prime-local exclusion. Rank three is the
first unresolved sparse case after the classified signed atoms.

## SDP-R8. Cap-Free Positive Descent Floor

**Status: Proved for every hypothetical coprime nontrivial positive cycle,
conditional on imported CC-R11 and IA-R9.0.**

Every such cycle has

```math
\boxed{\delta\ge41.}
\tag{SDP-R8.1}
```

**Proof.** Brox's NDC-R10.8 estimate on the positive branch is

```math
\lvert D\rvert
<
\delta\,2^{n-\operatorname{sav}_{\mathrm{Brox}}(\delta)u},
\qquad
\operatorname{sav}_{\mathrm{Brox}}(\delta)
=
\frac{\log_2 3-1}{(\log_2 3)^\delta-1}.
```

CC-R11 gives

```math
\lvert D\rvert>10^{-3}n^{-13.3}2^n.
```

Thus every candidate satisfies

```math
\operatorname{sav}_{\mathrm{Brox}}(\delta)u
<
\log_2(1000\delta)+13.3\log_2n.
\tag{SDP-R8.2}
```

Assume $\delta\le40$. Then
$\operatorname{sav}_{\mathrm{Brox}}(\delta)\ge
\operatorname{sav}_{\mathrm{Brox}}(40)$. Certified interval arithmetic
using $1.5849<\log_2 3<1.585$ gives

```math
\operatorname{sav}_{\mathrm{Brox}}(40)>5.833\times10^{-9}.
```

IA-R9.0 gives $u>137{,}500{,}000{,}000$ and $n<2u$. At the least possible
integer $u_*=137{,}500{,}000{,}001$,

```math
\operatorname{sav}_{\mathrm{Brox}}(40)u_*>802,
```

whereas

```math
\log_2(40{,}000)+13.3\log_2(2u_*)<521.
```

The left-minus-right difference has positive derivative for every
$u\ge u_*$, so (SDP-R8.2) is impossible. Hence $\delta\ge41$. $\square$

## SDP-R9. Adjacent Tight-Ray Exponent Collapse

**Status: Proved for both signed descent maps.**

For $s\in\{-1,1\}$ and $p\ge1$, put

```math
\operatorname{Ray}_s(p):=2^p-s.
```

The earlier ledger-local notation $R_s(p)$ is retired here because $R_j$
is the canonical parity-cylinder residue and $R_s^{(\ell)}$ already occurs
as a source-local prefix sum.

Then every positive odd/even exponent pair satisfies

```math
\boxed{
\Psi_+^2(\operatorname{Ray}_+(2k-1))
=
\Psi_+(\operatorname{Ray}_+(2k))
\qquad(k\ge1),
}
\tag{SDP-R9.1}
```

and every negative even/odd exponent pair satisfies

```math
\boxed{
\Psi_-^2(\operatorname{Ray}_-(2k))
=
\Psi_-^2(\operatorname{Ray}_-(2k+1))
\qquad(k\ge1).
}
\tag{SDP-R9.2}
```

These are orbit-merger identities. Their implications for first-return
descent require the immediate-contact classification in SDP-R12; the
positive identity alone does not reduce strict descent to the inequality
$q<2k$ at the even source.

**Proof.** On the positive ray, LTE gives

```math
\Psi_+(\operatorname{Ray}_+(2k-1))
=
\frac{3^{2k-1}-1}{2}.
```

The shifted value of this state has two-adic valuation one, and its next
descent numerator is

```math
3\frac{3^{2k-1}+1}{4}-1
=
\frac{3^{2k}-1}{4}.
```

Taking the odd part gives exactly
$\operatorname{odd}(3^{2k}-1)=\Psi_+(\operatorname{Ray}_+(2k))$, proving
(SDP-R9.1).

For the negative branch, let $\nu:=\nu_2(k)$ and

```math
\operatorname{merge}_-(k):=\frac{3^{2k}-1}{2^{3+\nu}},
```

which is odd by LTE. The first descendants of $\operatorname{Ray}_-(2k)$
and $\operatorname{Ray}_-(2k+1)$
are respectively

```math
x_{\mathrm e}=\frac{3^{2k}+1}{2},
\qquad
x_{\mathrm o}=\frac{3^{2k+1}+1}{4}.
```

Their shifted factorizations are

```math
x_{\mathrm e}-1=2^{2+\nu}\operatorname{merge}_-(k),
\qquad
x_{\mathrm o}-1=2^{1+\nu}\bigl(3\operatorname{merge}_-(k)\bigr).
```

Both next descent numerators therefore equal
$3^{2+\nu}\operatorname{merge}_-(k)+1$ before odd-part extraction. This proves
(SDP-R9.2). $\square$

### SDP-R9a. Tight-Ray Landing Parity And Height

**Status: Proved for both signed descent maps.**

If one descent transition lands on a positive tight ray, then its exponent
and landing height are odd:

```math
\boxed{
\Psi_+(r)=\operatorname{Ray}_+(q)
\Longrightarrow
q\equiv h\equiv1\pmod2.
}
\tag{SDP-R9a.1}
```

If one descent transition lands on a negative tight ray, then its exponent
is even and its landing height is odd:

```math
\boxed{
\Psi_-(r)=\operatorname{Ray}_-(q)
\Longrightarrow
q\equiv0\pmod2,
\qquad
h\equiv1\pmod2.
}
\tag{SDP-R9a.2}
```

**Proof.** Write $r+s=2^pM$ with $M$ odd. A landing at
$\operatorname{Ray}_s(q)$ means

```math
3^pM-s=2^h(2^q-s)
```

for some $h\ge1$. Modulo three, the left side is $-s$. For $s=1$, an even
$q$ makes $2^q-1$ divisible by three; for odd $q$, the remaining residue
forces $h$ odd. For $s=-1$, an odd $q$ makes $2^q+1$ divisible by three;
for even $q$, the remaining residue again forces $h$ odd. $\square$

Thus every ray landing has odd descent height. Target exponents are odd on
the positive branch and even on the negative branch. The exact paired-source
consequences are stated in SDP-R12.

## SDP-R10. Exact Tight-Ray Descent Through Exponent 128

**Status: Computer-assisted proved on the stated finite domain.**

For both signs and every starting exponent

```math
1\le p\le128,
```

exact iteration of $\Psi_s$ from $\operatorname{Ray}_s(p)$ reaches another signed tight ray
or the negative boundary $r=1$. No trajectory reaches the declared
$20{,}000$-step or $200{,}000$-bit limits.

On the positive branch,

```math
\boxed{
p=1\text{ is the fixed point, and every }2\le p\le128
\text{ first returns at an exponent }q<p.
}
\tag{SDP-R10.1}
```

On the negative branch,

```math
\boxed{
p=2\text{ is the }-5\text{ fixed point},
\qquad
p=4\text{ is the }-17\text{ two-cycle},
}
\tag{SDP-R10.2}
```

while every other $1\le p\le128$ either reaches $r=1$ or first returns at
an exponent $q<p$. Therefore the tight-ray periodic-orbit theorem holds for
every orbit meeting a ray of exponent at most $128$.

The exhaustive panel contains $256$ starts and $31{,}484$ exact descent
transitions. Its outcomes are:

| outcome | count |
|---|---:|
| ray cycle | $3$ |
| strict lower-exponent ray return | $217$ |
| negative boundary | $36$ |

The maximum trajectory length is $255$ descent steps and the largest state
has $206$ bits.

**Certificate and reproduction.** The streaming checker is
`tools/probe_signed_tight_ray.py`, with focused tests in
`tests/test_probe_signed_tight_ray.py`. The exact command was

```text
uv run python tools/probe_signed_tight_ray.py --max-exponent 128 --step-limit 20000 \
  --bit-limit 200000 --progress-steps 250 --heartbeat-seconds 2 \
  --output-prefix working_data/signed_descent_polygon/tight_ray_p128_20260731
```

The raw CSV is
[`tight_ray_p128_20260731.csv`](../../../../../../working_data/signed_descent_polygon/tight_ray_p128_20260731.csv),
with SHA-256
`55aed53f4eded7f48a7d18b7740c3856bcd8bed6f226a1872cbca58b8c6b8f55`.
The factual run summary and launch provenance are in
[`tight_ray_p128_20260731_summary.md`](../../../../../../working_data/signed_descent_polygon/tight_ray_p128_20260731_summary.md).

**Boundary.** Nothing is claimed for $p>128$. The finite strict-descent
pattern motivates, but does not prove, a uniform exponent-descent theorem.

## SDP-R11. Exact Open Ray-Segment Balance

**Status: Proved for every finite nonboundary segment of $\Psi_s$.**

Along a nonempty segment indexed by $0\le i<k$, with $k\ge1$, write

```math
r_i+s=2^{p_i}M_i,
\qquad
h_i=\nu_2(3^{p_i}M_i-s),
```

where every $M_i$ is positive and odd. Put

```math
\mathfrak a_i^\Psi:=2^{h_i+p_{i+1}},
\qquad
\mathfrak b_i^\Psi:=3^{p_i},
\qquad
\mathfrak s_i^\Psi:=2^{h_i}-1.
```

Then

```math
\mathfrak a_i^\Psi M_{i+1}
-
\mathfrak b_i^\Psi M_i
=
s\mathfrak s_i^\Psi,
\tag{SDP-R11.1}
```

and exact composition gives

```math
\boxed{
\left(\prod_{i=0}^{k-1}\mathfrak a_i^\Psi\right)M_k
-
\left(\prod_{i=0}^{k-1}\mathfrak b_i^\Psi\right)M_0
=
s\sum_{j=0}^{k-1}
\mathfrak s_j^\Psi
\left(\prod_{i<j}\mathfrak a_i^\Psi\right)
\left(\prod_{i>j}\mathfrak b_i^\Psi\right).
}
\tag{SDP-R11.2}
```

Suppose both endpoints are tight, so $M_0=M_k=1$. Set

```math
p_{\mathrm{sum}}:=\sum_{i=0}^{k-1}p_i,
\qquad
h_{\mathrm{sum}}:=\sum_{i=0}^{k-1}h_i,
\qquad
p_{\mathrm{in}}:=p_0,
\qquad
p_{\mathrm{out}}:=p_k.
```

Define $\operatorname{src}_{\mathrm{seg}}$ to be the positive sum in
(SDP-R11.2), without its leading sign $s$. Then

```math
\boxed{
2^{h_{\mathrm{sum}}+p_{\mathrm{sum}}-p_{\mathrm{in}}+p_{\mathrm{out}}}
-
3^{p_{\mathrm{sum}}}
=
s\operatorname{src}_{\mathrm{seg}}.
}
\tag{SDP-R11.3}
```

Equivalently,

```math
\boxed{
p_{\mathrm{out}}-p_{\mathrm{in}}
=
p_{\mathrm{sum}}\log_2\frac32-h_{\mathrm{sum}}
+
\sum_{i=0}^{k-1}
\log_2\left(
1+s\frac{2^{h_i}-1}{3^{p_i}M_i}
\right).
}
\tag{SDP-R11.4}
```

Every logarithm is defined by the transition equation. On the negative
branch all correction terms are strictly negative. Hence a non-descending
negative return necessarily lies in the low-height corridor

```math
\boxed{
p_{\mathrm{out}}\ge p_{\mathrm{in}}
\quad\Longrightarrow\quad
h_{\mathrm{sum}}<p_{\mathrm{sum}}\log_2\frac32.
}
\tag{SDP-R11.5}
```

**Proof.** Adding $s2^{h_i}$ to the defining transition
$3^{p_i}M_i-s=2^{h_i}r_{i+1}$ proves (SDP-R11.1). Repeated substitution
proves (SDP-R11.2). At tight endpoints,

```math
\prod_i\mathfrak a_i^\Psi
=
2^{h_{\mathrm{sum}}+\sum_{i=1}^kp_i}
=
2^{h_{\mathrm{sum}}+p_{\mathrm{sum}}-p_{\mathrm{in}}+p_{\mathrm{out}}},
```

which proves (SDP-R11.3). Dividing each local equation by
$\mathfrak b_i^\Psi M_i$, multiplying, and taking base-two logarithms proves
(SDP-R11.4). For $s=-1$ each local factor lies strictly between zero and one,
proving (SDP-R11.5). $\square$

**Open-segment warning.** SDP-R6 is cyclic. Cancelling
$\sum p_{i+1}$ against $\sum p_i$ on this open segment would silently set
$p_{\mathrm{out}}=p_{\mathrm{in}}$ and erase the endpoint factor that the ray
theorem must control.

### SDP-R11a. Signed Syracuse Embedding And Strength Boundary

**Status: Proved.**

Let $C_s(x):=\operatorname{odd}(3x+s)$. If $r+s=2^pM$, then

```math
C_s^j(r)=3^j2^{p-j}M-s
\qquad(0\le j<p),
```

and

```math
\boxed{C_s^p(r)=\Psi_s(r).}
\tag{SDP-R11a.1}
```

This follows by direct induction, removing exactly one factor of two at
each of the first $p-1$ steps and taking the full odd part at step $p$.
Consequently, uniform existence and strict descent of positive tight-ray
returns would prove convergence to $1$ for every Mersenne start $2^p-1$.
The analogous negative theorem would place every $2^p+1$ start in the
$3x-1$ boundary or the known $5$ and $17$ basins. These are implications,
not converses: ordinary convergence need not pass first through a lower
tight ray.

## SDP-R12. Complete Immediate Tight-Ray Rigidity

**Status: Proved for both signs.**

The only one-transition contacts between tight rays are

```math
\boxed{
\Psi_+(\operatorname{Ray}_+(p))=\operatorname{Ray}_+(q)
\iff
(p,q)\in\{(1,1),(2,1)\},
}
\tag{SDP-R12.1}
```

and

```math
\boxed{
\Psi_-(\operatorname{Ray}_-(p))=\operatorname{Ray}_-(q)
\iff
(p,q)=(2,2).
}
\tag{SDP-R12.2}
```

The negative start $p=1$ reaches the boundary $r=1$.

**Proof.** First note that if $q$ is odd and
$d\mid 2^q-1$, then $d\equiv1$ or $7\pmod8$. Indeed, every prime divisor
$\ell$ has $\operatorname{ord}_{\ell}(2)$ odd, so $2$ is a square modulo
$\ell$; the supplementary law for $(2/\ell)$ gives
$\ell\equiv\pm1\pmod8$, and products of prime powers retain this form.

For the positive sign and odd $p$, LTE gives landing height one. A tight
landing implies $3^p+1=2^{q+1}$, whose residue modulo eight forces
$q=1$ and then $p=1$. For even $p$, write
$p=2^{\nu_2(p)}m$ with $m$ odd. LTE gives

```math
\operatorname{quo}_+(p):=\frac{3^p-1}{2^{\nu_2(p)+2}}=2^q-1.
```

SDP-R9a forces $\nu_2(p)$ and $q$ odd. Define, for $j\ge1$,

```math
\operatorname{fac}_2(j):=\frac{3^{2^j}-1}{2^{j+2}}.
```

If $\nu_2(p)\ge3$, then $\operatorname{fac}_2(\nu_2(p))$ divides
$\operatorname{quo}_+(p)$, while
$\operatorname{fac}_2(3)=205\equiv5\pmod8$ and

```math
\operatorname{fac}_2(j+1)
=
\operatorname{fac}_2(j)\frac{3^{2^j}+1}{2}
\equiv
\operatorname{fac}_2(j)
\pmod8.
```

This contradicts the divisor lemma. If $\nu_2(p)=1$, then
$\operatorname{quo}_+(p)=(9^m-1)/8$. For $q\ge3$, reduction modulo $64$
gives $\operatorname{quo}_+(p)\equiv m\equiv7\pmod8$, so
$m\equiv3\pmod4$ and the divisor $(3^m-1)/2$ of
$\operatorname{quo}_+(p)$ is $5\pmod8$, again impossible. The remaining
case $\operatorname{quo}_+(p)=1$ gives $(p,q)=(2,1)$.

For the negative sign, odd $p$ has even landing height two and is excluded
by SDP-R9a, apart from $p=1$, whose image is the boundary. If $p=2t$, a
tight landing gives

```math
(3^t-1)(3^t+1)=2^{q+1}.
```

The two factors must be powers of two differing by two, hence $2$ and $4$.
Thus $(p,q)=(2,2)$. $\square$

For $k\ge2$, SDP-R9 and (SDP-R12.1) show that the paired positive starts
have simultaneous first-return existence and the same target:

```math
\operatorname{Ret}_+(2k-1)=\operatorname{Ret}_+(2k)=q.
\tag{SDP-R12.3}
```

Since $q$ is odd, strict descent for both starts is equivalent to

```math
\boxed{q\le2k-3.}
\tag{SDP-R12.4}
```

The weaker inequality $q<2k$ leaves $q=2k-1$, which would make the paired
odd ray periodic. On the negative branch, each pair $(2k,2k+1)$ has the
same first ray or boundary outcome, so reduction to even sources is valid.

### SDP-R12a. Exact Negative Two-Transition Equation

**Status: Proved equivalence.**

For even $p$, put

```math
\operatorname{quo}_1(p):=\frac{3^p-1}{2^{\nu_2(p)+2}},
\qquad
\operatorname{pre}_2(p):=3^{\nu_2(p)+1}\operatorname{quo}_1(p)+1.
```

Then $\Psi_-^2(\operatorname{Ray}_-(p))=\operatorname{Ray}_-(q)$ exactly
when there is an odd $b\ge1$ and an even $q\ge2$ such that

```math
\boxed{
3^{\nu_2(p)+1}(3^p-1)+2^{\nu_2(p)+2}
=
2^{\nu_2(p)+b+2}(2^q+1).
}
\tag{SDP-R12a.1}
```

Indeed, the first image is
$2^{\nu_2(p)+1}\operatorname{quo}_1(p)+1$, and the
second is $\operatorname{odd}(\operatorname{pre}_2(p))$; a landing is exactly
$\operatorname{pre}_2(p)=2^b(2^q+1)$. The known equal-exponent solutions are
$p=2$ and $p=4$.
For $p>2$, an equal-exponent contact is a primitive period-two orbit, so
NDC-R10b proves that $p=4$ is the unique such case, namely $-17$.
Equation (SDP-R12a.1) remains an exact Diophantine debt for unequal targets.

## SDP-R13. Negative Rank-Three Arithmetic Funnel

**Status: Proved for primitive negative circuits with $\delta=3$; the
positive-sign exclusion cited below retains SDP-R8's hypotheses.**

The positive branch has no coprime nontrivial rank-three circuit by SDP-R8.
On the negative branch, write the cyclic data as $h_i,d_i>0$ and put

```math
\mathfrak a_i^\Psi:=2^{h_i+d_i},
\qquad
\mathfrak b_i^\Psi:=3^{d_i},
\qquad
\mathfrak s_i^\Psi:=2^{h_i}-1.
```

The positive odd quotients satisfy

```math
\mathfrak b_{i-1}^\Psi M_i
-
\mathfrak a_i^\Psi M_{i+1}
=
\mathfrak s_i^\Psi.
\tag{SDP-R13.1}
```

Choose $M_0=b:=\min_iM_i$ and write
$M_1=b+2x$, $M_2=b+2y$, with $x,y\ge0$. Then
$\mathfrak b_2^\Psi>\mathfrak a_0^\Psi$, and $b$ obeys the simultaneous
pins

```math
(\mathfrak b_2^\Psi-\mathfrak a_0^\Psi)b
\equiv
\mathfrak s_0^\Psi
\pmod{2\mathfrak a_0^\Psi},
\tag{SDP-R13.2}
```

```math
(\mathfrak a_2^\Psi-\mathfrak b_1^\Psi)b
\equiv
-\mathfrak s_2^\Psi
\pmod{2\mathfrak b_1^\Psi}.
\tag{SDP-R13.3}
```

The multipliers are units modulo their respective moduli. Hence the minimum
quotient lies in one residue class modulo

```math
\boxed{2^{h_0+d_0+1}3^{d_1}.}
\tag{SDP-R13.4}
```

Indeed, substituting $M_1=b+2x$ and $M_2=b+2y$ into the first and third
equations of (SDP-R13.1) gives (SDP-R13.2)--(SDP-R13.3). The two
multipliers are odd and coprime to the power of two or three in their
respective modulus. Both congruences pin the same odd parity, so their
combined modulus is
$\operatorname{lcm}(2\mathfrak a_0^\Psi,2\mathfrak b_1^\Psi)
=2^{h_0+d_0+1}3^{d_1}$.

This is a one-dimensional CRT normal form; it does not force $b=1$.

At most one $M_i$ equals one. If two adjacent quotients equal one, then

```math
3^p+1=2^h(2^q+1)
```

for adjacent distances $p,q$. The proof of (SDP-R12.2) forces
$(p,h,q)=(2,1,2)$. The next circuit equation is

```math
9=2^{h'+d'}M+(2^{h'}-1),
```

which forces $M=1$; cycling gives $h_i=1,d_i=2$ for all $i$, the threefold
presentation of the rank-one $-5$ circuit. Primitivity, or coprimality,
excludes it.

The remaining tight branch has exactly one $M_i=1$ and is subject to
NDC-R10a. If it is a genuine rank-three orbit, rotate to its necessarily
even ray exponent $p$. With $\operatorname{quo}_1(p)$ and
$\operatorname{pre}_2(p)$ as in SDP-R12a, define

```math
b_1:=\nu_2(\operatorname{pre}_2(p)),
\qquad
y_1:=\frac{\operatorname{pre}_2(p)}{2^{b_1}},
\qquad
c:=\nu_2(y_1-1),
\qquad
N:=\frac{y_1-1}{2^c}.
```

Then $N\ge3$ is odd, and the exact three-transition return condition is the
existence of an odd $d\ge1$ such that

```math
\boxed{
3^c\bigl(\operatorname{pre}_2(p)-2^{b_1}\bigr)+2^{b_1+c}
=
2^{b_1+c+d}(2^p+1).
}
\tag{SDP-R13.5}
```

Conversely, the displayed valuation definitions and (SDP-R13.5)
reconstruct the orbit. SDP-R10 forces every new solution to have
$p\ge130$. Its row totals would be

```math
u=p+\nu_2(p)+1+c,
\qquad
z=1+b_1+d,
\qquad
z<u\log_2\frac32.
\tag{SDP-R13.6}
```

The last inequality is also SDP-R11.5 at the equal-exponent return.

There is an effective finite funnel for both quotient branches. Let
$\operatorname{exp}_{\mathrm{CC}}$ denote the effectively computable
exponent called $c_1$ in the all-sign CC-R10 bound, and put

```math
\operatorname{sav}_{\mathrm{Brox}}(3)
:=\frac1{\lambda_3^2+\lambda_3+1},
\qquad
\operatorname{Base}_0^{(3)}
:=\frac{26}{27}2^{\operatorname{sav}_{\mathrm{Brox}}(3)},
\qquad
\operatorname{Base}_{\ge3}^{(3)}
:=\frac{38}{39}2^{\operatorname{sav}_{\mathrm{Brox}}(3)}.
```

Both bases exceed one. Every primitive negative rank-three circuit satisfies

```math
\boxed{
\left(\operatorname{Base}_0^{(3)}\right)^u
<6(2u)^{\operatorname{exp}_{\mathrm{CC}}}.
}
\tag{SDP-R13.7}
```

If $b\ge3$, it satisfies the stronger bound

```math
\boxed{
\left(\operatorname{Base}_{\ge3}^{(3)}\right)^u
<2(2u)^{\operatorname{exp}_{\mathrm{CC}}}.
}
\tag{SDP-R13.8}
```

**Proof of the finite funnel.** For negative magnitudes $x_t$, multiplying
NDC-R7.1 over a period gives

```math
\Lambda_{n,u}
=
\frac{2^n}{3^u}
=
\prod_{t=0}^{u-1}\left(1-\frac1{3x_t}\right).
```

A new primitive rank-three cycle has minimum magnitude $m\ge9$: NDC-R7.4
gives $m\equiv1\pmod4$, while deterministic continuation from $1$ or $5$
gives the lower-rank $-1$ or $-5$ orbit. Hence
$\Lambda_{n,u}\ge(26/27)^u$. If $b\ge3$, NDC-R10.7 gives
$m\ge4b+1\ge13$, hence $\Lambda_{n,u}\ge(38/39)^u$. Brox's NDC-R10.8
estimate and $\mathscr H_i=\lvert D\rvert M_i$ give

```math
\lvert D\rvert
<
\frac{3}{b}\,3^u
2^{-\operatorname{sav}_{\mathrm{Brox}}(3)u}.
```

Combining this with CC-R10,
$\lvert D\rvert\ge
\tfrac12n^{-\operatorname{exp}_{\mathrm{CC}}}2^n$, and $n<2u$ proves
(SDP-R13.7)--(SDP-R13.8). Since the left sides grow exponentially and the
right sides polynomially, they define finite effective ceilings. The bases
exceed one because $\lambda_3<2$ gives
$\operatorname{sav}_{\mathrm{Brox}}(3)>1/7$ and $(27/26)^7<2$. The repo
does not record a numerical value of $\operatorname{exp}_{\mathrm{CC}}$, so
no numerical ceiling is claimed in this argument. CC-R11 cannot be invoked
directly because its recorded hypothesis has the opposite determinant sign.
SDP-R15 instead returns to Rhin's underlying absolute linear-form theorem
and obtains an explicit negative-sign ceiling. $\square$

Finally, the three-term closure has a useful prime-allocation law. Its terms
are unit multiples modulo $\lvert D\rvert$ of
$\mathfrak s_i^\Psi=2^{h_i}-1$. Some proper nonempty subset vanishes modulo
$\lvert D\rvert$ exactly when
$\lvert D\rvert\mid\mathfrak s_i^\Psi$ for at least one $i$. For every
$\ell^e\parallel\lvert D\rvert$, the least of the three valuations
$\nu_\ell(\mathfrak s_i^\Psi)$ cannot occur uniquely below $e$. In
particular, closure is impossible if $\operatorname{ord}_{\ell}(2)$ divides
exactly two of the three heights. After removing the common factor
$2^{\gcd(h_0,h_1,h_2)}-1$, every remaining determinant prime is therefore
either a genuine three-unit cancellation prime or divides one coefficient
and forces the other two unit terms to cancel after reduction modulo
$\ell$. No full $\ell^e$ two-term cancellation is asserted. This arithmetic
split is not yet a legal cap decomposition.

To verify these claims, write the closed trinomial as
$\operatorname{term}_0+\operatorname{term}_1+\operatorname{term}_2
\equiv0\pmod{\lvert D\rvert}$, where $\operatorname{term}_i$ is a unit
multiple of $\mathfrak s_i^\Psi$. A singleton subset vanishes exactly when
$\lvert D\rvert\mid\mathfrak s_i^\Psi$; a two-term subset vanishes exactly
when its complementary singleton does. At a prime power
$\ell^e\parallel\lvert D\rvert$, a unique least valuation below $e$ cannot
be cancelled by the two higher-valuation terms. Finally,
$\gcd_i(2^{h_i}-1)=2^{\gcd(h_0,h_1,h_2)}-1$, which gives the stated split
modulo $\ell$ after common content is removed.

## SDP-R14. Exact Coprime Negative Rank-Three Exclusion Through Length 100

**Status: Computer-assisted proved on the stated finite domain.**

There is no primitive coprime negative signed cycle with

```math
\delta=3,
\qquad
1\le n\le100.
\tag{SDP-R14.1}
```

The exact compressed census enumerated every paired triple
$(h_i,d_i)_{i=0}^2$ with $h_i,d_i>0$, modulo cyclic rotation, on every row

```math
\gcd(n,u)=1,
\qquad
2^n<3^u,
\qquad
n\le100.
```

Coprimality makes every such gap necklace primitive. The checker used
arbitrary-precision integer arithmetic, computed all three Brox sources,
and applied NDC-R10.2 exactly. The full panel contains $977$ coprime rows
and $60{,}134{,}575$ canonical rank-three candidates:

```math
\sum_{\substack{n\le100,\ \gcd(n,u)=1\\
                 u,z\ge3,\ 2^n<3^u}}
\frac13\binom{u-1}{2}\binom{z-1}{2}
=
60{,}134{,}575.
```

The factor $1/3$ is exact because a rotationally stabilized triple would
force $3\mid u,z$, contrary to coprimality.

| outcome | candidates |
|---|---:|
| strict size exclusion $\min_i\mathscr H_i<\lvert D\rvert$ | $60{,}134{,}414$ |
| size-gate survivors | $161$ |
| exact divisibility hits | $0$ |

Every size-gate survivor has $n\le19$. Thus the size obstruction alone
excludes the entire subpanel $20\le n\le100$, and exact divisibility removes
the remaining $161$ candidates. The compressed counts through $n=20$ were
independently cross-checked against the earlier all-necklace NDC-R10c data:
both give $1{,}926$ coprime rank-three candidates, $161$ size survivors,
and no hit.

The streaming checker is `tools/probe_signed_rank_three.py`, with focused
tests in `tests/test_probe_signed_rank_three.py`. The reproducibility command
is

```text
uv run python tools/probe_signed_rank_three.py --max-length 100 \
  --heartbeat-seconds 2 --checkpoint-candidates 10000 \
  --output-prefix working_data/signed_descent_polygon/negative_rank3_n100_20260801
```

The detached session was `sdp-negative-rank3-20260801`; it completed
normally, and `screen -ls` then reported no live socket. The row-aggregate
certificate is
[`negative_rank3_n100_20260801_rows.csv`](../../../../../../working_data/signed_descent_polygon/negative_rank3_n100_20260801_rows.csv)
with SHA-256
`38e7221bcd1ac5540ebc40baa0402cb59812a22596218801f4e2771787022498`.
The survivor certificate is
[`negative_rank3_n100_20260801_survivors.csv`](../../../../../../working_data/signed_descent_polygon/negative_rank3_n100_20260801_survivors.csv)
with SHA-256
`0734af9d7a541b2947005e561d24fbf7e1e64e4d062efef960526e2a2ca68b89`.
Launch provenance, the streamed event log, and the exact finite boundary are
collected in
[`negative_rank3_n100_20260801_summary.md`](../../../../../../working_data/signed_descent_polygon/negative_rank3_n100_20260801_summary.md).

**Boundary.** Nothing is claimed for $n>100$, noncoprime rows, or defect
rank other than three. Cap minimality was not tested; exact cycle closure was
excluded on the larger finite class.

## SDP-R15. Explicit Negative Rank-Three Collapse To Length 100

**Status: Computer-assisted proved for every primitive negative circuit with
$\delta=3$; the analytic inequalities do not require coprimality, and the
only computational import is CB-R5's exact continued-fraction certificate.**

Every such circuit satisfies

```math
\boxed{u\le63,\qquad n\le100.}
\tag{SDP-R15.1}
```

**Proof.** Put

```math
\mathcal L_-:=-\mathcal L_{n,u}=u\log3-n\log2>0,
\qquad
\frac{\lvert D\rvert}{3^u}=1-e^{-\mathcal L_-},
```

where the subscript records the negative-determinant orientation. Rhin's
absolute estimate with
$(u_0,u_1,u_2)=(0,n,-u)$ and $H=n$ gives

```math
\mathcal L_-\ge n^{-13.3}>(2u)^{-13.3},
```

because $u<n<\lambda_3u<2u$. If $\mathcal L_-\le1$, then
$1-e^{-\mathcal L_-}>\mathcal L_-/2$; if $\mathcal L_->1$, the same coarse
lower bound below is immediate.
Hence

```math
\boxed{\frac{\lvert D\rvert}{3^u}>2^{-16}u^{-13.3}.}
\tag{SDP-R15.2}
```

Let $b=\min_iM_i$. Brox's estimate NDC-R10.8 at $\delta=3$ and negative
row excess gives

```math
b\frac{\lvert D\rvert}{3^u}
<
3\,2^{-\operatorname{sav}_{\mathrm{Brox}}(3)u},
\qquad
\operatorname{sav}_{\mathrm{Brox}}(3)
=\frac1{\lambda_3^2+\lambda_3+1}.
\tag{SDP-R15.3}
```

Since $3^5<2^8$, one has $\lambda_3<8/5$ and therefore
$\operatorname{sav}_{\mathrm{Brox}}(3)>25/129$. Combining
(SDP-R15.2)--(SDP-R15.3) yields

```math
2^{\operatorname{sav}_{\mathrm{Brox}}(3)u}
<3\cdot2^{16}b^{-1}u^{13.3}
<2^{18}u^{13.3}.
\tag{SDP-R15.4}
```

The ratio $2^{25u/129}/u^{13.3}$ is increasing for $u\ge800$. At $u=800$,
the left side of (SDP-R15.4) is greater than
$2^{20000/129}>2^{155}$, while its right side is less than
$2^{18+133}=2^{151}$. Thus

```math
u\le799.
\tag{SDP-R15.5}
```

Brox gives more than this coarse ceiling. For $u\ge64$,
(SDP-R15.3) and $b\ge1$ imply $\lvert D\rvert/3^u<1/2$, so
$\mathcal L_-=-\log(1-\lvert D\rvert/3^u)
<2\lvert D\rvert/3^u$. Therefore

```math
0<\lambda_3-\frac nu
=\frac{\mathcal L_-}{u\log2}
<\frac{6\,2^{-\operatorname{sav}_{\mathrm{Brox}}(3)u}}{u\log2}
<\frac1{2u^2}.
\tag{SDP-R15.6}
```

For the last inequality, it is enough to show
$12u2^{-25u/129}<\log2$. At $u=64$ its left side is less than
$12\cdot64\cdot2^{-12}=3/16<\log2$, and it decreases thereafter.

Reduce
$n/u=p_{\mathrm{cf}}/q_{\mathrm{cf}}$ and write
$u=m_{\mathrm{rep}}q_{\mathrm{cf}}$ with $m_{\mathrm{rep}}\ge1$.
Since $q_{\mathrm{cf}}\le u$, (SDP-R15.6) is also strictly smaller than
$1/(2q_{\mathrm{cf}}^2)$. Legendre's theorem therefore makes
$p_{\mathrm{cf}}/q_{\mathrm{cf}}$ a lower continued-fraction convergent of
$\lambda_3$. The exact prefix certified in CB-R5 shows that the lower
convergents with denominator at most $799$ are

```math
\frac11,\qquad
\frac32,qquad
\frac{19}{12},qquad
\frac{84}{53},qquad
\frac{1054}{665};
```

the next lower convergent is $50508/31867$. The first has $z=0$. For the
other four, the least possible multiple with $u\ge64$ already contradicts
(SDP-R15.3):

| reduced row | allowed multiplier floor | exact lower bound for $\lvert D\rvert/3^u$ | Brox upper bound |
|---|---:|---:|---:|
| $3/2$ | $m_{\mathrm{rep}}\ge32$ | $\lvert D\rvert/3^u>1/9$ | $\lvert D\rvert/3^u<3/2^{12}$ |
| $19/12$ | $m_{\mathrm{rep}}\ge6$ | $\lvert D\rvert/3^u>7153/531441>1/100$ | $\lvert D\rvert/3^u<3/2^{13}$ |
| $84/53$ | $m_{\mathrm{rep}}\ge2$ | $\lvert D\rvert/3^u>1/1436$ | $\lvert D\rvert/3^u<3/2^{20}$ |
| $1054/665$ | $m_{\mathrm{rep}}=1$ | $\lvert D\rvert/3^u>1/65064$ | $\lvert D\rvert/3^u<3/2^{128}$ |

For the last two rows, the next convergent denominators are respectively
$306$ and $15601$. The standard convergent lower bound gives the one-copy
logarithmic gaps

```math
53\log3-84\log2
>\frac{\log2}{53+306}>\frac1{718},
```

```math
665\log3-1054\log2
>\frac{\log2}{665+15601}>\frac1{32532}.
```

Using $1-e^{-x}>x/2$ gives the displayed lower bounds for
$\lvert D\rvert/3^u$; row
multiplication only enlarges this ratio while decreasing Brox's upper bound.
All four alternatives are impossible. Hence $u\le63$, and
$n<\lambda_3u<(8/5)u<100.8$ gives $n\le100$. $\square$

**Scope note.** The inequality reduction covers noncoprime row multiples;
identification of its finite continued-fraction front imports the exact
computer-assisted CB-R5 certificate. The final exclusion of the remaining
front on arbitrary noncoprime sheets is not asserted here.

## SDP-R16. Complete Coprime Signed Rank-Three Exclusion

**Status: Computer-assisted proved on the negative branch after the exact
SDP-R15 reduction; the positive branch retains SDP-R8's imported CC-R11 and
IA-R9.0 hypotheses.**

There is no primitive coprime negative signed circuit with $\delta=3$.
Under the hypotheses of SDP-R8, there is therefore no coprime signed
rank-three circuit at either determinant sign.

Indeed, SDP-R15 reduces every primitive negative rank-three circuit to
$n\le100$, and SDP-R14 excludes every coprime candidate in that complete
front. On the positive branch, SDP-R8 forces $\delta\ge41$. Thus rank three
is absent on both signs in the stated coprime domain. $\square$

In particular, SDP-R13.5 has no new periodic solution. Such a solution would
have $p\ge130$ by SDP-R10 and
$u=p+\nu_2(p)+1+c\ge133$, contradicting SDP-R15.

The detached exact checker
`tools/probe_negative_tight_rank_three.py` independently tested all $293$
even exponents $130\le p\le714$ and found no tight third landing. Its
certificate is summarized in
[`negative_tight_rank3_p714_20260801_summary.md`](../../../../../../working_data/signed_descent_polygon/negative_tight_rank3_p714_20260801_summary.md),
but SDP-R16 does not depend on that finite cross-check.

## SDP-R17. Maximal Proper-Block CRT For Negative Rank Three

**Status: Proved for every rooted negative rank-three quotient circuit.**

Retain the notation of SDP-R13 and root at
$M_0=b=\min_iM_i$, with $M_1=b+2x$, $M_2=b+2y$. Put

```math
\operatorname{coef}_{\mathrm L}^\Psi
:=
\mathfrak b_0^\Psi\mathfrak b_2^\Psi
-
\mathfrak a_0^\Psi\mathfrak a_1^\Psi,
\qquad
\operatorname{rhs}_{\mathrm L}^\Psi
:=
\mathfrak b_0^\Psi\mathfrak s_0^\Psi
+
\mathfrak a_0^\Psi\mathfrak s_1^\Psi,
```

```math
\operatorname{coef}_{\mathrm R}^\Psi
:=
\mathfrak b_0^\Psi\mathfrak b_1^\Psi
-
\mathfrak a_1^\Psi\mathfrak a_2^\Psi,
\qquad
\operatorname{rhs}_{\mathrm R}^\Psi
:=
\mathfrak b_1^\Psi\mathfrak s_1^\Psi
+
\mathfrak a_1^\Psi\mathfrak s_2^\Psi.
```

Composing the two proper transitions on either side of the root gives

```math
\operatorname{coef}_{\mathrm L}^\Psi b
-
\operatorname{rhs}_{\mathrm L}^\Psi
=
2\mathfrak a_0^\Psi\mathfrak a_1^\Psi y,
\qquad
\operatorname{coef}_{\mathrm R}^\Psi b
+
2\mathfrak b_0^\Psi\mathfrak b_1^\Psi x
=
\operatorname{rhs}_{\mathrm R}^\Psi.
\tag{SDP-R17.1}
```

Here $\operatorname{coef}_{\mathrm L}^\Psi>0$. Moreover,
$\operatorname{coef}_{\mathrm L}^\Psi$ is a unit modulo
$2\mathfrak a_0^\Psi\mathfrak a_1^\Psi$, while
$\operatorname{coef}_{\mathrm R}^\Psi$ is odd and satisfies
$\operatorname{coef}_{\mathrm R}^\Psi
\equiv-\mathfrak a_1^\Psi\mathfrak a_2^\Psi
\pmod{\mathfrak b_0^\Psi\mathfrak b_1^\Psi}$, so it is a unit modulo
$2\mathfrak b_0^\Psi\mathfrak b_1^\Psi$. Both right sides are odd.
Consequently the two pins

```math
\operatorname{coef}_{\mathrm L}^\Psi b
\equiv
\operatorname{rhs}_{\mathrm L}^\Psi
\pmod{2\mathfrak a_0^\Psi\mathfrak a_1^\Psi},
\qquad
\operatorname{coef}_{\mathrm R}^\Psi b
\equiv
\operatorname{rhs}_{\mathrm R}^\Psi
\pmod{2\mathfrak b_0^\Psi\mathfrak b_1^\Psi}
\tag{SDP-R17.2}
```

combine into one odd class modulo

```math
\mathcal N_{\mathrm{CRT}}^\Psi
:=
2\mathfrak a_0^\Psi\mathfrak a_1^\Psi
\mathfrak b_0^\Psi\mathfrak b_1^\Psi.
\tag{SDP-R17.3}
```

Let $\operatorname{Rep}_0$ be its least positive representative. Then

```math
b=\operatorname{Rep}_0+k\mathcal N_{\mathrm{CRT}}^\Psi,
\qquad k\ge0,
\tag{SDP-R17.4}
```

and the sole remaining lift equation is

```math
\boxed{
\mathscr H_0
=
\mathfrak b_0^\Psi\mathfrak b_1^\Psi\mathfrak s_0^\Psi
+
\mathfrak a_0^\Psi\mathfrak b_1^\Psi\mathfrak s_1^\Psi
+
\mathfrak a_0^\Psi\mathfrak a_1^\Psi\mathfrak s_2^\Psi
=
\lvert D\rvert
\bigl(\operatorname{Rep}_0+k\mathcal N_{\mathrm{CRT}}^\Psi\bigr).
}
\tag{SDP-R17.5}
```

The lift equation is retained together with the feasibility conditions
$x,y\ge0$, where the slacks are recovered exactly from (SDP-R17.1). If
$\operatorname{coef}_{\mathrm R}^\Psi>0$, then
$b\le\operatorname{rhs}_{\mathrm R}^\Psi/
\operatorname{coef}_{\mathrm R}^\Psi
\le\operatorname{rhs}_{\mathrm R}^\Psi$. The same sign condition gives
$\operatorname{rhs}_{\mathrm R}^\Psi<\mathcal N_{\mathrm{CRT}}^\Psi$, so
necessarily $k=0$; this includes $x=0$. If $y=0$, the left equation gives
$\operatorname{coef}_{\mathrm L}^\Psi b
=\operatorname{rhs}_{\mathrm L}^\Psi
<\mathcal N_{\mathrm{CRT}}^\Psi$, so again $k=0$. Thus every tied-minimum
case is zero-lift. If $\operatorname{coef}_{\mathrm R}^\Psi<0$, both local
slacks increase with $k$, and local CRT alone supplies no upper bound. Thus
the $\operatorname{coef}_{\mathrm R}^\Psi<0$ escape from the maximal CRT is
one exact lift equation, not a parity incompatibility.

**Proof.** Multiply the first recurrence in (SDP-R13.1) by
$\mathfrak b_0^\Psi$ and the second by $\mathfrak a_0^\Psi$ to eliminate
$M_1$; similarly combine the second and third to eliminate $M_2$.
Substitution of $M_1=b+2x$, $M_2=b+2y$ gives (SDP-R17.1). The unit and CRT
claims follow from the power-of-two/power-of-three definitions of
$\mathfrak a_i^\Psi,\mathfrak b_i^\Psi$. Full cyclic elimination gives
(SDP-R17.5). Finally, when $\operatorname{coef}_{\mathrm R}^\Psi>0$,

```math
\operatorname{rhs}_{\mathrm R}^\Psi
<
\frac{
\mathfrak b_1^\Psi\mathfrak a_1^\Psi
+
\mathfrak b_0^\Psi\mathfrak b_1^\Psi
}{2}
<
\mathcal N_{\mathrm{CRT}}^\Psi,
```

because $\mathfrak s_1^\Psi<\mathfrak a_1^\Psi/2$,
$\mathfrak s_2^\Psi<\mathfrak a_2^\Psi/2$, and
$\mathfrak a_1^\Psi\mathfrak a_2^\Psi
<\mathfrak b_0^\Psi\mathfrak b_1^\Psi$. If $y=0$, then similarly

```math
\operatorname{rhs}_{\mathrm L}^\Psi
<
\frac{
\mathfrak b_0^\Psi\mathfrak a_0^\Psi
+
\mathfrak a_0^\Psi\mathfrak a_1^\Psi
}{2}
<
\mathcal N_{\mathrm{CRT}}^\Psi.
```

These inequalities prove the zero-lift assertions. $\square$

### SDP-R17a. Canonical Determinant-Content Reduction

**Status: Proved for every negative rank-three source satisfying
$\lvert D\rvert\mid\mathscr H_i$ at one, equivalently every, cyclic root.**

Let $\mathfrak s_i^\Psi=2^{h_i}-1$ and
$h_{\mathrm{com}}:=\gcd(h_0,h_1,h_2)$. Define

```math
\operatorname{cont}_{\mathrm{src}}
:=
\gcd\bigl(\lvert D\rvert,2^{h_{\mathrm{com}}}-1\bigr).
```

Then every pair has exactly the common determinant content

```math
\boxed{
\gcd\bigl(\lvert D\rvert,\mathfrak s_i^\Psi,\mathfrak s_j^\Psi\bigr)
=
\operatorname{cont}_{\mathrm{src}}
\qquad(i\ne j).
}
\tag{SDP-R17a.1}
```

After putting

```math
D_{\mathrm{src}}
:=
\frac{\lvert D\rvert}{\operatorname{cont}_{\mathrm{src}}},
\qquad
\mathfrak s_i^{\Psi,\mathrm{red}}
:=
\frac{\mathfrak s_i^\Psi}{\operatorname{cont}_{\mathrm{src}}},
```

one has

```math
\boxed{
\gcd\bigl(
D_{\mathrm{src}},
\mathfrak s_i^{\Psi,\mathrm{red}},
\mathfrak s_j^{\Psi,\mathrm{red}}
\bigr)
=1
\qquad(i\ne j).
}
\tag{SDP-R17a.2}
```

Thus every prime of $D_{\mathrm{src}}$ is either a genuine three-unit
cancellation prime or divides exactly one reduced coefficient, forcing only
the complementary two-term cancellation modulo that prime.

For the proof, fix $\ell^e\parallel\lvert D\rvert$. Since the three source
terms are unit multiples of $\mathfrak s_i^\Psi$ modulo $\lvert D\rvert$,
their least truncated $\ell$-adic valuation cannot occur uniquely.
Consequently, for every pair $i\ne j$,

```math
\min\{e,\nu_\ell(\mathfrak s_i^\Psi),\nu_\ell(\mathfrak s_j^\Psi)\}
=
\min\{e,
\nu_\ell(\mathfrak s_0^\Psi),
\nu_\ell(\mathfrak s_1^\Psi),
\nu_\ell(\mathfrak s_2^\Psi)\}.
```

Taking the product over prime powers gives (SDP-R17a.1); the Mersenne gcd
identity identifies the common value as $\operatorname{cont}_{\mathrm{src}}$,
and division proves (SDP-R17a.2). No automatic lift of a two-term
cancellation from $\ell$ to $\ell^e$ is claimed. $\square$

## SDP-R18. Flat Semimodule Core And Gap-Poset Dictionary

**Status: Proved for coprime fixed-clock legal bridges with $0<z<u$. The
obstruction evaluation additionally assumes $\lvert D\rvert>1$.**

Write

```math
[m]_Y:=\frac{Y^m-1}{Y-1}.
```

For the positive-gap data of SDP-R3, put

```math
B_L(Y):=\operatorname{Bd}_{\mathrm{desc}}(L;Y)
=
\sum_iY^{E_i^{\mathrm{desc}}}
\left(Y^{uh_i}-1\right).
```

There is a unique Laurent polynomial
$\operatorname{Core}_{\mathrm{desc}}(L;Y)\in\mathbb Z[Y,Y^{-1}]$ such that

```math
\boxed{
B_L(Y)
=
(Y-1)[u]_Y[z]_Y\operatorname{Core}_{\mathrm{desc}}(L;Y).
}
\tag{SDP-R18.1}
```

More precisely, the two expansions

```math
T_z(L;Y)
:=
\sum_i\sum_{j=0}^{h_i-1}
Y^{E_i^{\mathrm{desc}}+uj},
```

```math
T_u(L;Y)
:=
\sum_i\sum_{j=0}^{d_i-1}
Y^{E_{i+1}^{\mathrm{desc}}+zj}
```

satisfy

```math
\boxed{
[z]_Y\operatorname{Core}_{\mathrm{desc}}(L;Y)=T_z(L;Y),
\qquad
[u]_Y\operatorname{Core}_{\mathrm{desc}}(L;Y)
=T_u(L;Y)=\mathcal P_L(Y).
}
\tag{SDP-R18.2}
```

Both $T_z$ and $T_u$ are $0/1$ Laurent polynomials. Their supports contain
exactly one representative of every residue class modulo $z$ and modulo
$u$, respectively. In addition,

```math
\boxed{
\operatorname{Core}_{\mathrm{desc}}(L;1)=1,
\qquad
\operatorname{coeff}
\left(\operatorname{Core}_{\mathrm{desc}}(L;Y)\right)
\subseteq\{-1,0,1\}.
}
\tag{SDP-R18.3}
```

The core is therefore a flat normal form defined uniformly at every rank.
It still encodes rank-dependent geometry and is not a new congruence.

This factorization has an exact numerical-semigroup interpretation. Put

```math
\Gamma_{u,z}:=\langle u,z\rangle
=
\{au+bz:a,b\in\mathbb Z_{\ge0}\},
```

```math
w_t:=uL_t+r_t,
\qquad
\Delta_L
:=
\bigcup_{t=0}^{u-1}
\left(w_t+u\mathbb Z_{\ge0}\right).
\tag{SDP-R18.4}
```

Then $\Delta_L$ is a normalized $\Gamma_{u,z}$-semimodule, meaning
$0\in\Delta_L$ and
$\Delta_L+\Gamma_{u,z}\subseteq\Delta_L$. The construction is a bijection

```math
\boxed{
\operatorname{Legal}(a)
\longleftrightarrow
\{\text{normalized }\Gamma_{u,z}\text{-semimodules}\}.
}
\tag{SDP-R18.5}
```

It reverses order:

```math
L\le M
\iff
\Delta_M\subseteq\Delta_L,
\qquad
\Delta_{L\wedge M}=\Delta_L\cup\Delta_M,
\qquad
\Delta_{L\vee M}=\Delta_L\cap\Delta_M.
\tag{SDP-R18.6}
```

There is also an exact identification of the CTF-R13 cell poset. Let

```math
\operatorname{Gap}(\Gamma_{u,z})
:=
\mathbb Z_{\ge0}\setminus\Gamma_{u,z},
```

ordered by $p\preceq_\Gamma q$ when
$q-p\in\Gamma_{u,z}$. The map

```math
\boxed{
(t,h)
\longmapsto
r_t+u(h-1)
}
\tag{SDP-R18.7}
```

is a poset isomorphism from $\operatorname{Poset}(a)$ in CTF-R13 to the
$\Gamma_{u,z}$ gap poset. Under it,

```math
\mathbb Z_{\ge0}\setminus\Delta_L
=
\left\{
r_t+u(h-1):(t,h)\in\operatorname{Ideal}(L)
\right\}.
\tag{SDP-R18.8}
```

Thus a legal cover adds one semimodule gap, while a legal cap deletion fills
an upper ribbon of gaps.

Interpreting the series in $\mathbb Z[[Y]]$, define the normalized
semimodule numerator by

```math
C_L(Y)
:=
(1-Y)\sum_{m\in\Delta_L}Y^m.
```

Because $\Delta_L$ is cofinite, cancellation makes this the finite
polynomial

```math
\boxed{
C_L(Y)
=
1+(Y-1)
\sum_{g\notin\Delta_L}Y^g
=
Y^{1-u}\operatorname{Core}_{\mathrm{desc}}(L;Y^{-1}).
}
\tag{SDP-R18.9}
```

Consequently $\operatorname{Core}_{\mathrm{desc}}$ is a polynomial-valued
lattice valuation. On the positive-$D$ specialization it lifts the CTF-R13
modular valuation:

```math
\operatorname{Core}_{\mathrm{desc}}(L\wedge M;Y)
+
\operatorname{Core}_{\mathrm{desc}}(L\vee M;Y)
=
\operatorname{Core}_{\mathrm{desc}}(L;Y)
+
\operatorname{Core}_{\mathrm{desc}}(M;Y).
\tag{SDP-R18.10}
```

If $L^+$ covers $L$ by adding the cell $(t,h)$, then

```math
\operatorname{Core}_{\mathrm{desc}}(L^+;Y)
-
\operatorname{Core}_{\mathrm{desc}}(L;Y)
=
(1-Y)Y^{-uh-r_t},
\qquad
C_{L^+}(Y)-C_L(Y)
=
(Y-1)Y^{r_t+u(h-1)}.
\tag{SDP-R18.11}
```

Hence a neutral legal ribbon with $0/1$ gap polynomial
$G_{\mathrm{rib}}(Y)$ is exactly a ribbon satisfying
$G_{\mathrm{rib}}(\gamma^{-1})=0\pmod{\lvert D\rvert}$; the factor
$\gamma^{-1}-1$ is a unit.

Finally, let $L_r^{\mathrm K}$ be the Knight-ordered lifted-height profile
from IA-R2.27. The flat-core support excess is the exact unweighted coarea:

```math
\boxed{
\left|\operatorname{supp}
\operatorname{Core}_{\mathrm{desc}}(L;Y)\right|
=
1+L_{u-1}^{\mathrm K}
+
\sum_{r=1}^{u-1}
\left|L_r^{\mathrm K}-L_{r-1}^{\mathrm K}\right|
=
1+\sum_h\nu_h.
}
\tag{SDP-R18.12}
```

At the canonical Knight unit, all universal factors in (SDP-R18.1) are
units because

```math
(\gamma-1)[u]_\gamma=1,
\qquad
(\gamma-1)[z]_\gamma=\frac12.
```

Therefore

```math
\boxed{
B_L(\gamma)=0
\iff
\operatorname{Core}_{\mathrm{desc}}(L;\gamma)=0
\iff
C_L(\gamma^{-1})=0
\pmod{\lvert D\rvert}.
}
\tag{SDP-R18.13}
```

**Proof.** The exponent increment in SDP-R3 gives

```math
E_i^{\mathrm{desc}}+uh_i
=
E_{i+1}^{\mathrm{desc}}+zd_i.
```

Expanding both geometric differences proves
$B_L=(Y^u-1)T_z=(Y^z-1)T_u$. In $T_z$, the horizontal indices run once
through $0,\ldots,z-1$; in $T_u$, the vertical indices run once through
$0,\ldots,u-1$. Coprimality proves both the absence of collisions and the
residue-transversal claims. Since
$\gcd(Y^u-1,Y^z-1)=Y-1$, their least common multiple gives
(SDP-R18.1)--(SDP-R18.2), and evaluation at one gives
$\operatorname{Core}_{\mathrm{desc}}(L;1)=1$.

The mechanical residue recurrence gives

```math
w_t+z-w_{t+1}=ug_t.
```

Thus legality is exactly closure of (SDP-R18.4) under addition by $z$;
closure under $u$ is built in. The $w_t$ are the least elements in their
residue classes modulo $u$, so they form the $u$-Apéry set. Taking least
elements in each residue class gives the inverse construction and proves
(SDP-R18.5)--(SDP-R18.6).

The map (SDP-R18.7) sends a vertical predecessor edge to addition by $u$
and a slanted predecessor edge to addition by $z$. Its image consists of
gaps, and both sides have $(u-1)(z-1)/2$ elements. It also reflects order:
if gaps $p,q$ satisfy $q-p=au+bz$, every intermediate obtained by adding
the $a$ copies of $u$ and $b$ copies of $z$ remains a gap, since entry into
$\Gamma_{u,z}$ would force $q\in\Gamma_{u,z}$. Those additions lift to the
vertical and slanted predecessor edges. This proves the poset isomorphism
and (SDP-R18.8).

The Apéry identity

```math
\sum_{m\in\Delta_L}Y^m
=
\frac{\mathcal P_L(Y^{-1})}{1-Y^u}
```

together with (SDP-R18.2) proves (SDP-R18.9). Its finite-gap form proves
flatness and (SDP-R18.10)--(SDP-R18.11). More explicitly, above the constant
term the coefficient of $C_L$ at $Y^k$ is the gap indicator at $k-1$ minus
the gap indicator at $k$. In the blocks $k=r+u(h-1)$ these transitions are
exactly the boundary supports $\nu_h$ of the Knight-ordered level sets.
Thus
$|\operatorname{supp}\operatorname{Core}_{\mathrm{desc}}(L;Y)|
=|\operatorname{supp}C_L|=1+\sum_h\nu_h$.
The layer-cake identity

```math
\sum_h\nu_h
=
L_{u-1}^{\mathrm K}
+
\sum_{r=1}^{u-1}
\left|L_r^{\mathrm K}-L_{r-1}^{\mathrm K}\right|
```

follows by summing the boundary changes of the binary level indicators.
This proves (SDP-R18.12) without a determinant-sign hypothesis. The unit
calculation proves (SDP-R18.13). $\square$

### SDP-R18a. Descent Rank As Generator Number And Its Exact Distribution

**Status: Proved for the SDP-R18 coprime legal-profile domain.**

The minimal $\Gamma_{u,z}$-generators of $\Delta_L$ are exactly the Apéry
elements immediately after positive gaps. Read indices cyclically, so
$w_u=w_0$, and include $0=w_0$ in the minimal generating set:

```math
\boxed{
w_{t+1}\text{ is a minimal }\Gamma_{u,z}\text{-generator}
\iff
g_t>0.
}
\tag{SDP-R18a.1}
```

Consequently

```math
\boxed{
\mu_{\Gamma_{u,z}}(\Delta_L)=\delta.
}
\tag{SDP-R18a.2}
```

Thus high descent rank is not the rank of either the module or the
obstruction group. It is the minimal generator number, equivalently the
corner count, of a rank-one semimodule.

The number of legal bridges of descent rank $\delta$ is the rational
Narayana number

```math
\boxed{
N_\delta(u,z)
=
\frac1u
\binom u\delta
\binom{z-1}{\delta-1}
=
\frac1\delta
\binom{u-1}{\delta-1}
\binom{z-1}{\delta-1},
}
\tag{SDP-R18a.3}
```

for $1\le\delta\le\min(u,z)$, and it is zero otherwise. Summation recovers
CTF-R13c:

```math
\sum_\delta N_\delta(u,z)
=
\frac1n\binom nu.
\tag{SDP-R18a.4}
```

Under the uniform measure on legal bridges,

```math
\boxed{
\mathbb E[\delta]
=
\frac{uz}{n-1},
\qquad
\operatorname{Var}(\delta)
=
\frac{uz(u-1)(z-1)}{(n-1)^2(n-2)}.
}
\tag{SDP-R18a.5}
```

The consecutive ratio is

```math
\frac{N_{\delta+1}}{N_\delta}
=
\frac{(z-\delta)(u-\delta)}{\delta(\delta+1)}.
\tag{SDP-R18a.6}
```

Hence the unique mode is
$\lceil uz/(n+1)\rceil$ unless $uz/(n+1)$ is integral, in which case the
two adjacent values $uz/(n+1)$ and $uz/(n+1)+1$ are tied. Along the Collatz
slope $u/n\to1/\log_2 3$,

```math
\frac{\mathbb E[\delta]}n
\longrightarrow
0.232857399629717\ldots,
```

with standard deviation of order $\sqrt n$. Fixed-rank families therefore
form a polynomial-sized, asymptotically atypical boundary of an ambient
legal language whose natural rank is linear in $n$.

**Proof.** An Apéry element is minimal exactly when neither subtraction by
$u$ nor subtraction by $z$ remains in the semimodule. The Apéry property
handles subtraction by $u$, while

```math
w_{t+1}-z=w_t-ug_t
```

proves (SDP-R18a.1). For the count, choose the $\delta$ positive positions
of a length-$u$ gap word and compose $z$ positively among them. Coprimality
makes cyclic rotation free, and CRF-R6--CRF-R6a select one legal root per
orbit, proving (SDP-R18a.3). The mean and variance follow by applying one-
and two-position indicators to a uniformly chosen weak composition of $z$
into $u$ parts. The ratio gives the mode. $\square$

### SDP-R18b. Cyclic Toric Presentation And Exact Collatz Gauge

**Status: The algebraic presentation is proved for coprime descent data.
The modular Knight-unit character additionally assumes $\lvert D\rvert>1$. The
characteristic-zero specialization is a presentation-matrix specialization,
not a point of the toric curve.**

Normalize the descent exponents by

```math
m:=\min_iE_i^{\mathrm{desc}},
\qquad
\alpha_i:=E_i^{\mathrm{desc}}-m,
\qquad
\beta_i:=\alpha_i+uh_i=\alpha_{i+1}+zd_i.
```

For a field $k$, put

```math
S:=k[X,Z],
\qquad
\deg X=u,
\qquad
\deg Z=z,
```

and identify

```math
k[T^u,T^z]
\cong
S/(X^z-Z^u).
```

The descent fractional monomial ideal

```math
I_L
:=
\sum_iT^{\alpha_i}k[T^u,T^z]
\subset k[T]
\subset\operatorname{Frac}\left(k[T^u,T^z]\right)
```

has $\delta$ minimal generators and the minimal graded $S$-presentation

```math
0
\longrightarrow
\bigoplus_iS(-\beta_i)
\xrightarrow{\mathcal M_L}
\bigoplus_iS(-\alpha_i)
\longrightarrow
I_L
\longrightarrow0,
\tag{SDP-R18b.1}
```

whose cyclic adjacent relations are

```math
X^{h_i}e_i-Z^{d_i}e_{i+1}.
```

The presentation determinant and weighted $S$-Hilbert numerator are

```math
\boxed{
\det\mathcal M_L=X^z-Z^u,
\qquad
N_L(T)
=
\sum_iT^{\alpha_i}-\sum_iT^{\beta_i}
=
-T^{-m}B_L(T).
}
\tag{SDP-R18b.2}
```

In particular,

```math
H_{I_L}(T)
=
\frac{T^{-m}\mathcal P_L(T)}{1-T^u}.
```

Thus $T^{-m}\mathcal P_L(T)$ is the $u$-Apéry polynomial of the degree
semimodule of $I_L$. It is the reflected exponent orientation of the
$\Delta_L$ numerator in (SDP-R18.9).

Evaluate the presentation matrix at

```math
X=2,
\qquad
Z=\frac32,
```

and multiply column $i$ by $2^{d_i}$. The resulting integral cyclic matrix
$\mathsf C_L$ has column $i$

```math
\mathfrak a_i^\Psi e_i-\mathfrak b_i^\Psi e_{i+1},
\qquad
\mathfrak a_i^\Psi=2^{h_i+d_i},
\qquad
\mathfrak b_i^\Psi=3^{d_i},
```

and

```math
\boxed{
\det \mathsf C_L=D,
\qquad
\operatorname{SNF}(\mathsf C_L)
=
\operatorname{diag}(1,\ldots,1,\lvert D\rvert).
}
\tag{SDP-R18b.3}
```

For $y_i=M_{i+1}$, NDC-R10.5 is exactly

```math
\boxed{
\mathsf C_L\mathbf y=s\boldsymbol{\mathfrak s}^{\Psi},
\qquad
\mathfrak s_i^\Psi=2^{h_i}-1.
}
\tag{SDP-R18b.4}
```

Modulo $\lvert D\rvert$, the specialization lies on the toric curve because the Knight
unit satisfies $\gamma^u=2$ and $\gamma^z=3/2$. The vector with coordinates
$\gamma^{E_i^{\mathrm{desc}}}$ is a left nullvector of $\mathsf C_L$, and its
pairing with the unsigned source $\boldsymbol{\mathfrak s}^{\Psi}$ is exactly
$B_L(\gamma)$ (and with the affine source
$s\boldsymbol{\mathfrak s}^{\Psi}$ it is $sB_L(\gamma)$). Hence the
cyclic cokernel character, the SDP core evaluation, and integral solvability
of the NDC quotient circuit have the same vanishing condition. Positivity
and oddness of the solution are supplied separately by NDC-R10's explicit
quotients $M_i=\mathscr H_i/\lvert D\rvert$; neither follows from the toric
presentation or Smith form alone.

Over the hypersurface ring, the adjugate gives a two-periodic matrix
factorization. For $\delta\ge2$, its induced minimal resolution has
$\delta$ generators in every free module. At $\delta=1$ the factorization
is contractible because $I_L$ is free. Semimodule syzygy preserves
$\delta$, so it is an ambient symmetry, not a rank descent.

**Proof.** A proper directed block gives
$E_j-E_i=uH-zJ$ with $0<H<z$ and $0<J<u$. Coprimality shows that no
$\alpha_i$ lies in another $\alpha_j+\Gamma_{u,z}$, so the generators are
minimal. For exactness, decompose a homogeneous kernel element into
equal-degree monomial binomial relations. Each such equality follows one of
the two directed cyclic blocks and telescopes through the adjacent
relations. Since every $h_i,d_i>0$, all presentation entries have positive
graded degree, proving minimality. The two cyclic matchings of the
presentation matrix give determinant $X^z-Z^u$, while the generator and
relation degrees give the numerator in (SDP-R18b.2). Column scaling
multiplies the determinant by
$2^{\sum_i d_i}=2^u$ and sends
$X^{h_i}-Z^{d_i}$ to the displayed
$\mathfrak a_i^\Psi,-\mathfrak b_i^\Psi$ column; since

```math
2^z-\left(\frac32\right)^u=\frac D{2^u},
```

this proves the determinant and NDC gauge. IA-R1.0 supplies the Smith form.
The SDP-R3 exponent recurrence gives the left nullvector and source pairing.
$\square$

The distinction in the status line is essential: $(2,3/2)$ lies off
$X^z=Z^u$ over $\mathbb Q$ and lies on it only after reduction modulo
$\lvert D\rvert$.
For $d=\gcd(u,z)>1$, the primitive curve equation is
$X^{z/d}-Z^{u/d}$ while the cyclic determinant remains $X^z-Z^u$; the
cyclic determinant therefore retains a difference-of-$d$th-powers factor.
Identifying its extra factors with IA sheet data remains open. No scalar
noncoprime extension of SDP-R18 is claimed.

### SDP-R18c. Cap Filling And Generator-Excess Monotonicity

**Status: Proved for every endpoint-displayed legal profile on a binary
clock; the semimodule interpretation additionally uses the coprime
SDP-R18 domain.**

Let

```math
g_t=a_t+L_t-L_{t+1},
\qquad
\delta(L)=\#\{t:g_t>0\},
```

and define the generator excess

```math
\operatorname{exc}_{\mathrm{gen}}(L)
:=
z-\delta(L)
=
\sum_t(g_t-1)_+.
\tag{SDP-R18c.1}
```

For a proper cap deletion at height $1\le h\le H$, put

```math
e_t:=\mathbf1_{\{L_t\ge h\}},
\qquad
L':=\mathcal D_hL=L-e.
```

Call an exit of the cyclic superlevel $\{L\ge h\}$ **thick** when

```math
e_t=1,
\qquad
e_{t+1}=0,
\qquad
g_t\ge2,
```

and let $b_h(L)$ be the number of thick exits. Then

```math
\boxed{
\delta(L')=\delta(L)+b_h(L),
\qquad
\operatorname{exc}_{\mathrm{gen}}(L')
=\operatorname{exc}_{\mathrm{gen}}(L)-b_h(L).}
\tag{SDP-R18c.2}
```

Equivalently, filling a legal cap ribbon never lowers the minimal generator
number of the associated semimodule:

```math
\boxed{
\mu_{\Gamma_{u,z}}(\Delta_{L'})
\ge
\mu_{\Gamma_{u,z}}(\Delta_L).}
\tag{SDP-R18c.3}
```

Iterating positive-superlevel deletion until $L=0$, where
$\delta(0)=z$, gives

```math
\boxed{
\operatorname{exc}_{\mathrm{gen}}(L)
=
\sum_{\text{successive cap deletions}}b_h.}
\tag{SDP-R18c.4}
```

There is also a first-principles boundary formula. Let
$\operatorname{rise}(L)$ count temporal edges with
$L_{t+1}=L_t+1$, as in CTF-R15a, and put

```math
d_0(L)
:=
\#\{t:a_t=0,\ L_{t+1}<L_t\}.
\tag{SDP-R18c.5}
```

Then

```math
\boxed{
\delta(L)
=
z-\operatorname{rise}(L)+d_0(L),
\qquad
\operatorname{exc}_{\mathrm{gen}}(L)
=
\operatorname{rise}(L)-d_0(L).}
\tag{SDP-R18c.6}
```

Combining this with CTF-R15a gives

```math
\boxed{
\delta(L)
=
\operatorname{slack}_{\mathrm{co}}(L)
-
\sum_{h=1}^{H-1}
\left(
\operatorname{comp}_{\mathrm{temp}}(h)-1
\right)
+d_0(L).}
\tag{SDP-R18c.7}
```

Thus high semimodule rank has an exact clock-level meaning: it counts
unused one-edges, $z-\operatorname{rise}(L)$, together with strict drops on
zero-edges. The CTF-R3 component budget controls the first boundary ledger
but does not by itself control $d_0(L)$.

**Proof.** Direct substitution gives

```math
g'_t=g_t-e_t+e_{t+1}.
```

At an entrance to one superlevel component, binary legality forces
$a_t=1$, $L_t=h-1$, $L_{t+1}=h$, and hence $g_t=0$; deletion changes this
gap to one. At an exit, $g_t\ge1$ and deletion changes it to $g_t-1$.
The entrance and exit counts agree. Every unit exit therefore cancels one
new positive entrance, while every thick exit leaves its old gap positive
and contributes one net new support site. This proves the first identity in
(SDP-R18c.2); the second follows from (SDP-R18c.1). SDP-R18a gives
(SDP-R18c.3), and telescoping to the zero profile gives (SDP-R18c.4).

On an edge with $a_t=1$, legality gives $g_t=0$ exactly when the profile
rises; the other $z-\operatorname{rise}(L)$ one-edges have positive gap. On
an edge with $a_t=0$, the gap is positive exactly at a strict drop. This
proves (SDP-R18c.6). Substitution in CTF-R15a.3 proves
(SDP-R18c.7). $\square$

Cap descent is therefore height descent but generator ascent. It cannot
serve as an induction that lowers $\delta$. In particular, the sharp open
bound $\delta\le2$ says that a terminal full-scale atom must satisfy
$\operatorname{exc}_{\mathrm{gen}}(L)\ge z-2$, concentrating almost all gap mass into at most two
generators. For positive-cycle exclusion, the weaker cutoff
$\delta\le40$ (equivalently
$\operatorname{exc}_{\mathrm{gen}}(L)\ge z-40$) would already contradict
SDP-R8.

### SDP-R18d. Removable-Filter Antichains And Exact Generator Count

**Status: Proved for every interval $M<L$ in the coprime SDP-R18 legal
profile lattice. The modular neutrality statement additionally assumes
$\lvert D\rvert>1$.**

Put

```math
F_{L/M}:=I(L)\setminus I(M).
\tag{SDP-R18d.1}
```

Then $F_{L/M}$ is a nonempty upper filter in the induced
$\Gamma_{u,z}$-gap poset $I(L)$. Conversely, every nonempty upper filter
$F\subseteq I(L)$ gives a unique legal $M<L$ by
$I(M)=I(L)\setminus F$.

Every such filter has the unique minimal generating antichain

```math
\operatorname{Min}_{\Gamma}(F)
=
\left\{
x\in F:x-u\notin F,\ x-z\notin F
\right\},
```

and

```math
F
=
\uparrow_{I(L)}\operatorname{Min}_{\Gamma}(F).
\tag{SDP-R18d.2}
```

Define its filter-generator count by

```math
\operatorname{fgen}_L(M)
:=
\left|\operatorname{Min}_{\Gamma}(F_{L/M})\right|.
\tag{SDP-R18d.3}
```

This is not the semimodule generator number
$\mu_{\Gamma_{u,z}}(\Delta_L)$. It is nevertheless read from the two
endpoint profiles in $O(u)$ time. Put

```math
R_t:=L_t-M_t,
\qquad
g_t^M:=a_t+M_t-M_{t+1},
\qquad
R_0=0.
```

Then

```math
\boxed{
\operatorname{fgen}_L(M)
=
\#\left\{
1\le t<u:
R_t>0,
\quad
R_{t-1}=0\ \text{or}\ g_{t-1}^M>0
\right\}.}
\tag{SDP-R18d.4}
```

The corresponding minimal gap generator in column $t$ is
$r_t+uM_t$, the image of the bottom removed cell $(t,M_t+1)$.

For the canonical cap child

```math
M=L-\mathbf1_{\{L\ge h\}},
```

formula (SDP-R18d.4) becomes

```math
\boxed{
\operatorname{fgen}_L(M)
=
\#\left\{
1\le t<u:
L_t\ge h,
\quad
L_{t-1}<h\ \text{or}\ g_{t-1}^L>0
\right\}.}
\tag{SDP-R18d.5}
```

Thus a cap ribbon need not be principal and can have several filter
generators, even inside one temporal component.

For any removable filter define

```math
G_F(Y):=\sum_{x\in F}Y^x.
```

SDP-R18 gives the exact valuation difference

```math
C_L(Y)-C_M(Y)=(Y-1)G_F(Y).
\tag{SDP-R18d.6}
```

Since $\gamma^{-1}-1$ is a unit modulo $\lvert D\rvert$,

```math
\boxed{
C_L(\gamma^{-1})\equiv C_M(\gamma^{-1})\pmod{\lvert D\rvert}
\iff
G_F(\gamma^{-1})=0\pmod{\lvert D\rvert}.}
\tag{SDP-R18d.7}
```

Equivalently, $L$ and $M$ have the same obstruction class after their source
classes are homogenized to one fixed common height. Their unhomogenized
native-height representatives can differ by a power-of-two unit. In
particular, because those powers are units, if $L$ is obstruction zero then
$M$ is obstruction zero exactly when the removed upper filter is neutral.

Principal filters are the upsets

```math
F[c]
:=
\left\{x\in I(L):x-c\in\Gamma_{u,z}\right\},
\qquad c\in I(L).
```

More generally, every $k$-generated filter is the union of the principal
filters generated by its unique $k$-element minimal antichain. Hence

```math
\mathcal F_{\le1}(L)
\subseteq
\mathcal F_{\le2}(L)
\subseteq\cdots\subseteq
\mathcal F_{\mathrm{all}}(L)
\tag{SDP-R18d.8}
```

is the literal nested filter hierarchy. Canonical caps are a separate
geometric family that overlaps these strata rather than preceding them by
inclusion.

**Proof.** SDP-R18 identifies legal ideals with down-sets in the numerical
semigroup gap poset. The difference of nested down-sets is an upper filter,
and deleting any upper filter leaves a down-set, proving the first
correspondence. Every finite upper filter is the upset of its unique set of
minimal elements. If a nonminimal $x\in F$ has
$x-y\in\Gamma_{u,z}$ for some $y\in F$, a first step in an expression of
$x-y$ by $u$ and $z$ shows that either $x-u$ or $x-z$ is still a gap in
$F$. This proves (SDP-R18d.2).

In column $t$, the removed cells have heights
$M_t+1,\ldots,L_t$, so only $(t,M_t+1)$ can be minimal. Its slanted
predecessor, for $t\ge2$, is also removed exactly when $R_{t-1}>0$ and
$g_{t-1}^M=0$; column $t=1$ has no such predecessor and is handled by
$R_0=0$. This proves (SDP-R18d.4), and substitution of the cap child gives
(SDP-R18d.5). Equations (SDP-R18d.6)--(SDP-R18d.7) are the SDP-R18
polynomial valuation evaluated at the Knight unit. The unique
minimal-antichain representation gives (SDP-R18d.8). $\square$

Formula (SDP-R18d.4) computes the generator count once a child $M$ is
known; it does not find a neutral child in $O(u)$. Enumerating neutral
upper filters can still be exponential. High
$\mu_{\Gamma_{u,z}}(\Delta_L)$ counts exterior semimodule corners, whereas
$\operatorname{fgen}_L(M)$ counts interior corners of a chosen removable
filter. Converting the former into a neutral instance of the latter is the
remaining full-scale obstruction problem.

### SDP-R18e. Principal-Cone Path Valuation

**Status: Proved for every nonempty upper filter in a coprime SDP-R18 gap
ideal. The modular token form additionally assumes $\lvert D\rvert>1$.
When $u=1$ or $z=1$, the gap poset and statement are vacuous.**

Assume $u,z\ge2$. Every gap of
$\Gamma_{u,z}=\langle u,z\rangle$ has unique Frobenius coordinates

```math
\Phi(a,b):=uz-au-bz,
\qquad
1\le a<z,
\quad
1\le b<u,
\quad
au+bz<uz.
\tag{SDP-R18e.1}
```

In these coordinates the gap order is reverse product order:

```math
\Phi(a,b)\preceq_\Gamma\Phi(c,d)
\iff
a\ge c
\quad\text{and}\quad
b\ge d.
\tag{SDP-R18e.2}
```

Consequently every finite nonempty family of gaps has the unique join

```math
\boxed{
\bigvee_i\Phi(a_i,b_i)
=
\Phi\left(\min_i a_i,\min_i b_i\right).}
\tag{SDP-R18e.3}
```

Let $I:=I(L)$ and, for $c\in I$, write

```math
U_I(c):=\{x\in I:c\preceq_\Gamma x\},
\qquad
P_{I,c}(Y):=\sum_{x\in U_I(c)}Y^x.
```

For every nonempty $S\subseteq I$,

```math
\boxed{
\bigcap_{c\in S}U_I(c)
=
\begin{cases}
U_I(\bigvee S),&\bigvee S\in I,\\
\varnothing,&\bigvee S\notin I.
\end{cases}}
\tag{SDP-R18e.4}
```

Now let $F\subseteq I$ have irredundant minimal antichain
$\{c_1,\ldots,c_k\}$. Order its Frobenius coordinates so that

```math
a_1<a_2<\cdots<a_k,
\qquad
b_1>b_2>\cdots>b_k.
\tag{SDP-R18e.5}
```

For $i<\ell<j$ one has

```math
U_I(c_i)\cap U_I(c_j)
\subseteq
U_I(c_\ell).
\tag{SDP-R18e.6}
```

Hence the full filter polynomial collapses to the path valuation

```math
\boxed{
G_F(Y)
=
\sum_{i=1}^k P_{I,c_i}(Y)
-
\sum_{i=1}^{k-1}
P_{I,c_i\vee c_{i+1}}(Y),}
\tag{SDP-R18e.7}
```

where a join term is defined to be zero when
$c_i\vee c_{i+1}\notin I$. Every nonzero overlap term is therefore itself
one principal-cone polynomial. Formula (SDP-R18e.7) has at most $2k-1$
terms, in place of the $2^k-1$ terms of unrestricted inclusion--exclusion.

Define the principal-cone token

```math
\tau_{L,D}(c)
:=
P_{I,c}(\gamma^{-1})\pmod{\lvert D\rvert},
```

again setting a missing join token to zero. Then the exact neutral-filter
test is

```math
\boxed{
F\text{ is neutral}
\iff
\sum_{i=1}^k\tau_{L,D}(c_i)
-
\sum_{i=1}^{k-1}\tau_{L,D}(c_i\vee c_{i+1})
\equiv0\pmod{\lvert D\rvert}.}
\tag{SDP-R18e.8}
```

For $k=1$ this is a zero principal token. For $k=2$ it is either a pure
two-token cancellation when the cones are disjoint in $I$, or a
three-token fork

```math
\tau_{L,D}(c_1)+\tau_{L,D}(c_2)
-\tau_{L,D}(c_1\vee c_2)=0
```

when they overlap. Thus arbitrary filter rank is organized by a linear
ordered path of principal tokens and adjacent joins; higher local
intersection complexes carry no additional valuation terms.

**Proof.** For a gap $g$, choose the unique $1\le b<u$ for which $g+bz$
is divisible by $u$. Writing $g+bz=mu$, gapness gives $1\le m<z$, and
$a=z-m$ gives (SDP-R18e.1). Two such representations cannot differ because
the only relation between $u$ and $z$ changes the two coefficients by
$z$ and $u$, outside the displayed ranges. Conversely, if a displayed
positive $\Phi(a,b)$ lay in $\Gamma_{u,z}$, say
$\Phi(a,b)=Au+Bz$, reduction of

```math
uz=(a+A)u+(b+B)z
```

modulo $u$ would force $b+B$ to be a positive multiple of $u$, making the
right side strictly larger than $uz$. Thus every displayed positive value is
a gap. Comparing differences proves (SDP-R18e.2), and coordinatewise minima
prove (SDP-R18e.3).

If a common upper bound of $S$ lies in the down-set $I$, then the least
common upper bound $\bigvee S$ also lies in $I$; this proves
(SDP-R18e.4). Incomparability of the minimal generators forces the reverse
ordering of the $b_i$ in (SDP-R18e.5). For $i<\ell<j$,

```math
c_i\vee c_j=\Phi(a_i,b_j)
```

lies above $c_\ell$, which proves (SDP-R18e.6). At any $x\in F$, the set
of indices $i$ with $x\in U_I(c_i)$ is therefore a consecutive interval.
If that interval has length $m$, the right side of (SDP-R18e.7) counts $x$
as $m-(m-1)=1$. This proves the polynomial identity. Evaluation at the
Knight unit and SDP-R18d.7 prove (SDP-R18e.8). $\square$

For completeness, the full nerve formula is

```math
G_F(Y)
=
\sum_{\substack{
\varnothing\ne S\subseteq\{1,\ldots,k\}\\
\bigvee_{i\in S}c_i\in I}}
(-1)^{|S|+1}
P_{I,\bigvee_{i\in S}c_i}(Y).
```

Its nonempty faces are

```math
\left\{
\varnothing\ne S\subseteq\{1,\ldots,k\}:
\bigvee_{i\in S}c_i\in I
\right\},
```

but (SDP-R18e.7) shows that its nonadjacent and higher-face contributions
cancel identically. This is the exact boundary-polynomial lens for general
filter rank. It linearizes the character of a chosen filter; it does not
prove that high exterior semimodule rank forces a neutral path.

### SDP-R18f. Positive Frobenius Lift, No-Wrap Certificate, And Seam Gate

**Status: Proved for every nonempty upper filter in a coprime SDP-R18 gap
ideal with $u,z\ge2$ and $D=2^n-3^u>1$. The normalized root-jump
interpretation additionally assumes the displayed CTF source orientation;
identification with an endpoint state difference assumes positive integral
endpoint repayments.**

Put $q:=\gamma^{-1}\pmod D$. For a gap in the Frobenius coordinates of
SDP-R18e, define the theorem-local positive weight

```math
\operatorname{wt}_{+}(\Phi(a,b))
:=
2^{u+a-b}3^b,
\qquad
W_{+}(F)
:=
\sum_{x\in F}\operatorname{wt}_{+}(x).
\tag{SDP-R18f.1}
```

Then every gap satisfies the exact congruence

```math
\boxed{
2^nq^{\Phi(a,b)}
\equiv
\operatorname{wt}_{+}(\Phi(a,b))
\pmod D.}
\tag{SDP-R18f.2}
```

Since $2^n$ is a unit modulo the odd integer $D$, every nonempty upper
filter obeys

```math
\boxed{
F\text{ is neutral}
\iff
D\mid W_{+}(F).}
\tag{SDP-R18f.3}
```

This is a positive-integer lift of the boundary-polynomial token path. It
does not require a zero parent, properness of $F$, or integral endpoints.

For a temporal cell $(t,h)$, let $U_t:=\lfloor tz/u\rfloor$. Its Frobenius
coordinates and positive weight are

```math
(a,b)
=
(U_t-h+1,u-t),
\qquad
\operatorname{wt}_{+}(t,h)
=
2^{t+U_t-h+1}3^{u-t}.
\tag{SDP-R18f.4}
```

Suppose $M<L$, put $F=I(L)\setminus I(M)$, choose a common homogenizing
height $H$, and orient the source difference as

```math
q_F:=v^{[H]}(M)-v^{[H]}(L).
```

Then the CTF character has the exact positive lift

```math
\boxed{
\operatorname{Char}_a(q_F)
=
\frac{2^{H-1}}3W_{+}(F).}
\tag{SDP-R18f.5}
```

Every weight in (SDP-R18f.1) is divisible by $12$, while
$\gcd(D,12)=1$. Hence a neutral $F$ has the positive integral algebraic
root jump

```math
\Delta_F^x
:=
\frac{W_{+}(F)}{6D}
\in\mathbb Z_{>0},
\qquad
\left(A^{-1}q_F\right)_0
=
2^H\Delta_F^x.
\tag{SDP-R18f.6}
```

If $L$ and $M$ carry positive integral dense repayments, division by the
common root scale gives

```math
\boxed{
x_0(M)-x_0(L)=\Delta_F^x>0.}
\tag{SDP-R18f.7}
```

There are two exact no-wrap forms. First define

```math
P_F
:=
\min_{\Phi(a,b)\in F}(u+a-b),
\qquad
Q_F
:=
\min_{\Phi(a,b)\in F}b,
```

and

```math
W_{+,\mathrm{prim}}(F)
:=
\frac{W_{+}(F)}{2^{P_F}3^{Q_F}}.
```

Then

```math
F\text{ is neutral}
\iff
D\mid W_{+,\mathrm{prim}}(F),
\tag{SDP-R18f.8}
```

so $W_{+,\mathrm{prim}}(F)<D$ certifies nonneutrality. Moreover,

```math
2^{P_F-1}3^{Q_F-1}\mid\Delta_F^x.
\tag{SDP-R18f.9}
```

Second, for the whole nonempty ideal $I=I(L)$, put

```math
w_{\min}(I)
:=
\min_{c\in\operatorname{Min}_{\Gamma}(I)}
\operatorname{wt}_{+}(c).
```

The exact largest mass of a proper upper filter is

```math
\boxed{
\max_{\substack{F\subsetneq I\\F\text{ upper}}}W_{+}(F)
=
W_{+}(I)-w_{\min}(I).}
\tag{SDP-R18f.10}
```

Consequently,

```math
\boxed{
W_{+}(I)-w_{\min}(I)<D
\Longrightarrow
I\text{ has no proper neutral upper filter}.}
\tag{SDP-R18f.11}
```

This criterion is compatible with a full-zero parent. Indeed,
$C_0(q)=1$, so $C_L(q)=0$ implies

```math
(q-1)G_I(q)=-1.
```

Thus the entire ideal is nonneutral; every nonempty neutral filter of a
full-zero parent would already be proper.

The positive lift also gives a uniform geometric envelope. For a principal
cone generated by $\Phi(a,b)$, its ambient rectangle has exact weight

```math
E(a,b)
:=
3\,2^{u+1-b}(2^a-1)(3^b-2^b).
\tag{SDP-R18f.12}
```

If the irredundant generators of $F$ are ordered as in (SDP-R18e.5), put

```math
E_{\mathrm{path}}(F)
:=
\sum_{i=1}^kE(a_i,b_i)
-
\sum_{i=1}^{k-1}E(a_i,b_{i+1}).
\tag{SDP-R18f.13}
```

Then

```math
W_{+}(F)\le E_{\mathrm{path}}(F).
\tag{SDP-R18f.14}
```

Let

```math
s:=u-b_1,
\qquad
g:=3\cdot2^{s+1}.
```

Both $W_{+}(F)$ and $E_{\mathrm{path}}(F)$ are divisible by $g$, and
$\gcd(g,D)=1$. Therefore

```math
\frac{E_{\mathrm{path}}(F)}g<D
\Longrightarrow
F\text{ is nonneutral}.
\tag{SDP-R18f.15}
```

Finally set $\varepsilon:=n-u\log_2 3$. If $F$ is neutral, then its first
generator and normalized root jump obey the two-sided seam gate

```math
a_1<\frac{sz}{u},
\qquad
\boxed{
2^s3^{Q_F-1}
\le
\Delta_F^x
<
\frac{k2^\varepsilon}{2^\varepsilon-1}
=
\frac{k2^n}{D}.}
\tag{SDP-R18f.16}
```

In particular,

```math
2^s3^{Q_F-1}D<k2^n,
\qquad
s+(Q_F-1)\log_2 3
<
\varepsilon
+
\log_2\!\left(\frac{k}{2^\varepsilon-1}\right).
\tag{SDP-R18f.17}
```

Thus a low-generator full-$D$ neutral path must begin near the canonical
root and also reach close to the terminal seam. As a separate necessary
prefilter, some generator satisfies

```math
a_i b_i\operatorname{wt}_{+}(c_i)\ge\frac{D}{k}.
\tag{SDP-R18f.18}
```

**Proof.** From $\gamma^u=2$, $\gamma^n=3$, and
$\gamma^z=3/2$ modulo $D$,

```math
2^nq^{uz-au-bz}
=
2^{u+a-b}3^b,
```

which proves (SDP-R18f.2)--(SDP-R18f.3). Substituting the temporal
coordinates gives (SDP-R18f.4). Summing the CTF-R13a cell characters at
common height proves (SDP-R18f.5), and the character identity
$\operatorname{Char}_a(Ax)=Dx_0$ gives (SDP-R18f.6)--(SDP-R18f.7).
Coprimality of $D$ with $6$ proves (SDP-R18f.8)--(SDP-R18f.9).

If $F\subsetneq I$ is upper, its nonempty complementary down-set contains
a global minimal element of $I$. Hence its complementary weight is at least
$w_{\min}(I)$. Conversely, deleting all of $I$ except a least-weight
minimal element is an upper filter. This proves (SDP-R18f.10)--
(SDP-R18f.11).

Summing the weights over the full Frobenius rectangle
$1\le c\le a$, $1\le d\le b$ gives (SDP-R18f.12). The adjacent-join path
identity of SDP-R18e applied to these rectangles proves
(SDP-R18f.13)--(SDP-R18f.14). The common factor $g$ gives
(SDP-R18f.15). Gap positivity gives $a_1u<sz$. Every generator cone has at
most $a_ib_i$ cells, each of weight at most its generator's weight, proving
(SDP-R18f.18). Finally, $D>0$ implies
$\log_2(3/2)<z/u$; hence every ambient principal rectangle has weight
strictly below $6\cdot2^n$. Thus
$W_{+}(F)<6k2^n$. Combining this with (SDP-R18f.6),
$P_F\ge s+1$, and (SDP-R18f.9) proves (SDP-R18f.16)--
(SDP-R18f.17). $\square$

SDP-R18f turns modular token cancellation into a positive weighted path
that must hit an exact multiple of $D$. It supplies exact nonexistence and
localization tests for a proposed filter. It does not prove that a high-rank
full-zero ideal contains any neutral filter: at $L=0$, the ideal is empty
while exterior semimodule rank is already $z$, so rank alone cannot force
positive filter mass. Even positive area and high rank do not suffice
without the full-zero arithmetic. For every $u\ge8$, set

```math
z=u-1,
\qquad
n=2u-1,
\qquad
L_2=L_3=L_4=1
```

and set every other $L_t$ to zero. This is a legal coprime height-one ideal
with

```math
|I(L)|=3,
\qquad
\mu_{\Gamma_{u,u-1}}(\Delta_L)=u-2,
```

but its three cell weights are

```math
72\cdot3^{u-4},
\qquad
96\cdot3^{u-4},
\qquad
128\cdot3^{u-4}.
```

Therefore

```math
\max_{\substack{F\subsetneq I(L)\\F\text{ upper}}}W_{+}(F)
=
224\cdot3^{u-4}
<
2^{2u-1}-3^u
=
D,
\tag{SDP-R18f.19}
```

where the strict inequality holds at $u=8$ and is preserved because its
left comparison term grows by $3$ while $2^{2u-1}$ grows by $4$. For
$u\ge43$ these are explicit rank-at-least-$41$ no-wrap ideals. They are not
asserted to be full obstruction zero. Thus the target theorem must use the
full-$D$ circuit equation to exclude this sparse geometry or force extra
mass; geometry-only exposure is false.

The full-zero equation does supply one exact arithmetic entry point. Let
$[\,\cdot\,]_D$ denote the least nonnegative residue and define the nonzero
row constant

```math
R_{u,z}^{+}
:=
\left[-2^n(q-1)^{-1}\right]_D.
\tag{SDP-R18f.20}
```

If $C_L(q)=0$, then $(q-1)G_I(q)=-1$ and (SDP-R18f.2) give

```math
W_{+}(I)\equiv R_{u,z}^{+}\pmod D.
```

Consequently, if this full-zero ideal is also no-wrap, then every global
minimal gap $m\in\operatorname{Min}_{\Gamma}(I)$ obeys the exact
least-residue pin

```math
\boxed{
W_{+}(I)-\operatorname{wt}_{+}(m)
=
\left[
R_{u,z}^{+}-\operatorname{wt}_{+}(m)
\right]_D.}
\tag{SDP-R18f.21}
```

Indeed, the left side lies in $[0,D)$ by (SDP-R18f.11) and has the displayed
residue. Since the whole-ideal deletion is also nonneutral, every full-zero
no-wrap ideal is automatically an inclusion-minimal nonzero full-$D$ zero
atom. Thus the least-effort obstruction question is no longer geometric:
one must rule out simultaneous full-$D$ least-residue pins of
(SDP-R18f.21) in the cycle-facing high-rank domain. If no-wrap is excluded,
the remaining problem is the distinct skip-multiple question of forcing one
ordered upper-filter path to land on a multiple of $D$.

### SDP-R18g. Positive Loss Ladder And Comparable-Rung Descent

**Status: Proved for coprime SDP-R18 rows with $u\ge2$, $2\le z<u$, and
$D>1$.
The rung statements concern nonzero full-obstruction-zero legal profiles.
The endpoint difference uses the positive integral interpretation already
proved in SDP-R18f.**

Retain

```math
U_t:=\left\lfloor\frac{tz}{u}\right\rfloor
```

and the canonical rooted mechanical loss. Direct expansion at the rooted
one-bit positions gives

```math
\rho(L)
=
\sum_{t=0}^{u-1}
2^{t+U_t-L_t}3^{u-1-t}
=
\rho_{\mathrm{mech}}(n,u)
-
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u),
\tag{SDP-R18g.1}
```

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{(t,h)\in\operatorname{Cell}(L)}
2^{t+U_t-h}3^{u-1-t}.
\tag{SDP-R18g.2}
```

Comparing with (SDP-R18f.4) yields the exact integer identity

```math
\boxed{
W_{+}(I(L))
=
6\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u).}
\tag{SDP-R18g.3}
```

Every nonempty legal cell has $t\ge2$. Hence

```math
\boxed{
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\in4\mathbb Z.}
\tag{SDP-R18g.4}
```

Modulo four, only the $t=0,1$ terms in (SDP-R18g.1) survive. Therefore

```math
\rho(L)
\equiv
3^{u-1}+2\cdot3^{u-2}
\equiv
3D
\pmod4.
\tag{SDP-R18g.5}
```

If $L$ is full obstruction zero, put $x_0(L):=\rho(L)/D$. Since $D$ is
odd,

```math
\boxed{x_0(L)\equiv3\pmod4.}
\tag{SDP-R18g.6}
```

Whenever the arithmetic candidate class below the mechanical floor is
nonempty, define

```math
X_\star(n,u)
:=
\max\left\{
x\in\mathbb Z_{>0}:
x\equiv3\pmod4,
\quad
Dx<\rho_{\mathrm{mech}}(n,u)
\right\},
\tag{SDP-R18g.7}
```

and the ground mass

```math
W_{\mathrm{ground}}(n,u)
:=
6\left(
\rho_{\mathrm{mech}}(n,u)-DX_\star(n,u)
\right).
\tag{SDP-R18g.8}
```

Then

```math
0<W_{\mathrm{ground}}(n,u)\le24D.
\tag{SDP-R18g.9}
```

Every nonzero full-zero legal profile has a unique ladder level
$\operatorname{lev}_{4D}(L)\in\mathbb Z_{\ge0}$ satisfying

```math
\boxed{
\begin{aligned}
W_{+}(I(L))
&=
W_{\mathrm{ground}}(n,u)
+24D\operatorname{lev}_{4D}(L),\\
x_0(L)
&=
X_\star(n,u)-4\operatorname{lev}_{4D}(L).
\end{aligned}}
\tag{SDP-R18g.10}
```

Every legal cell weight is divisible by $24$. Since $\gcd(D,24)=1$, a
nonempty neutral filter has, for a unique integer $j\ge1$,

```math
\boxed{
W_{+}(F)=24jD,
\qquad
\frac{W_{+}(F)}6=4jD,
\qquad
\Delta_F^x=4j.}
\tag{SDP-R18g.11}
```

Consequently the exact ideal-wide no-wrap certificate improves to

```math
\boxed{
W_{+}(I)-w_{\min}(I)<24D
\Longrightarrow
I\text{ has no proper neutral upper filter}.}
\tag{SDP-R18g.12}
```

For completeness, define the decoded rung set

```math
\operatorname{Rung}_D(n,u)
:=
\left\{
j\in\mathbb Z_{\ge0}:
\begin{array}{l}
\text{a nonzero full-zero legal profile }L_j^{\mathrm{lad}}\text{ exists}\
\text{with }\operatorname{lev}_{4D}(L_j^{\mathrm{lad}})=j
\end{array}
\right\}.
\tag{SDP-R18g.13}
```

Each rung contains at most one rooted profile. Write
$I_j^{\mathrm{lad}}:=I(L_j^{\mathrm{lad}})$ when it exists. A proper
neutral child of $I_j^{\mathrm{lad}}$ exists exactly when

```math
\boxed{
\exists\,i\in\operatorname{Rung}_D(n,u):
0\le i<j,
\qquad
I_i^{\mathrm{lad}}\subsetneq I_j^{\mathrm{lad}}.}
\tag{SDP-R18g.14}
```

Thus full-$D$ neutral-filter existence is exactly comparability with a lower
decoded rung; it is not a zero-sum problem inside one exponentially large
fiber.

**Proof.** Expanding each factor $1-2^{-L_t}$ into its dyadic layers proves
(SDP-R18g.1)--(SDP-R18g.3). Normalized legality gives $L_t\le U_t$.
Because $U_1=0$, one has $L_1=0$, so every cell has $t\ge2$; this proves
(SDP-R18g.4). The two surviving numerator terms modulo four give
(SDP-R18g.5)--(SDP-R18g.6).

For a nonzero profile, the loss is positive, so its integral quotient lies
strictly below the mechanical floor. Maximality of $X_\star$ says that the
next permitted quotient $X_\star+4$ is not below that floor, which proves
(SDP-R18g.9). Every permitted quotient differs uniquely from $X_\star$ by
a nonnegative multiple of four; (SDP-R18g.3) then proves
(SDP-R18g.10).

In (SDP-R18f.4), every cell has dyadic exponent at least three and ternary
exponent at least one. Thus $24\mid\operatorname{wt}_{+}(t,h)$.
Combine this with SDP-R18f.3, $\gcd(D,24)=1$, and SDP-R18f.6 to obtain
(SDP-R18g.11)--(SDP-R18g.12).

Finally, a fixed numerator

```math
\rho=\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},
\qquad
j_0<\cdots<j_{u-1},
```

recovers $j_0=\nu_2(\rho)$; after subtracting
$2^{j_0}3^{u-1}$, the next valuation recovers $j_1$, and so on. This is the
direct decoding behind the existing CRF-R5/IA-R2.19 injectivity theorem and
proves rung uniqueness. SDP-R18d identifies a child with deletion of an
upper filter, and (SDP-R18g.11) changes its quotient by $4j$. This proves
(SDP-R18g.14). $\square$

### SDP-R18h. No-Wrap Rung Restriction, Ground Separation, And Row Window

**Status: Proved on the SDP-R18g domain. The displayed cycle-scale lower
bound additionally imports the verified basin through $X_{\mathrm{known}}
=2^{71}$; the polynomial row-window bound imports IA-R7.1 and CC-R11.**

Let $L$ be a nonzero full-obstruction-zero legal profile on the SDP-R18g
domain, put $I:=I(L)$, and define

```math
b_{\min}(I)
:=
\left|\operatorname{Min}_{\Gamma}(I)\right|.
\tag{SDP-R18h.1}
```

Assume the strengthened no-wrap condition

```math
W_{+}(I)-w_{\min}(I)<24D.
\tag{SDP-R18h.2}
```

If $b_{\min}(I)\ge2$, then

```math
\boxed{
\operatorname{lev}_{4D}(L)\in\{0,1\}.}
\tag{SDP-R18h.3}
```

At level one one also has

```math
\boxed{
\left(b_{\min}(I)-1\right)
W_{\mathrm{ground}}(n,u)
<24D.}
\tag{SDP-R18h.4}
```

In particular, any no-wrap profile at level at least two has exactly one
bottom gap.

There is also a row-separation gate. Put

```math
\varepsilon_{n,u}:=n-u\log_2 3.
```

For a Frobenius gap $g=\Phi(a,b)$,

```math
\frac{\operatorname{wt}_{+}(\Phi(a,b))}{6}
=
2^{u+a-b-1}3^{b-1}
=
\frac{2^n}{6}
2^{-(g+\varepsilon_{n,u}b)/u}.
\tag{SDP-R18h.5}
```

Every global minimal gap has $0<g<z$, and $1\le b<u$. Therefore a full-zero
profile at level $j$ obeys

```math
\boxed{
2^{\varepsilon_{n,u}}-1
>
\frac{
b_{\min}(I)2^{-z/u}
}{24(j+1)}.}
\tag{SDP-R18h.6}
```

At the ground rung this gives the uniform necessary condition

```math
\boxed{
\varepsilon_{n,u}
>
\log_2\!\left(\frac{49}{48}\right).}
\tag{SDP-R18h.7}
```

If the profile came from a hypothetical nontrivial positive cycle and every
odd cycle state exceeds $X_{\mathrm{known}}$, the cycle product formula
would also give

```math
\varepsilon_{n,u}
<
u\log_2\!\left(1+\frac1{3X_{\mathrm{known}}}\right).
```

Hence a ground-rung cycle requires

```math
\boxed{
u
>
\frac{
\log_2(49/48)
}{
\log_2(1+1/(3X_{\mathrm{known}}))
}.}
\tag{SDP-R18h.8}
```

At $X_{\mathrm{known}}=2^{71}$ the right side is greater than
$1.46\times10^{20}$.

Finally, the decoded rung set is polynomially bounded on every fixed row.
Writing $D/2^n=1-2^{-\varepsilon_{n,u}}$, IA-R7.1 and CC-R11 give

```math
m_{\mathrm{mech}}(n,u)
<
\frac{1000}{3}un^{13.3}.
\tag{SDP-R18h.9}
```

Since only positive quotients congruent to $3$ modulo $4$ can decode,

```math
\boxed{
\left|\operatorname{Rung}_D(n,u)\right|
<
1+\frac{250}{3}un^{13.3}
<
1+\frac{250}{3}n^{14.3}.}
\tag{SDP-R18h.10}
```

Thus exact fixed-row full-zero decision has a polynomial candidate window,
even though the complete legal-profile language is exponential.

**Proof.** Under (SDP-R18h.2), every bottom-gap weight is greater than
$W_{+}(I)-24D$. The bottom gaps are distinct cells, so

```math
b_{\min}(I)\left(W_{+}(I)-24D\right)<W_{+}(I).
```

Insert
$W_{+}(I)=W_{\mathrm{ground}}+24D\operatorname{lev}_{4D}(L)$.
If $b_{\min}(I)\ge2$, this gives

```math
\operatorname{lev}_{4D}(L)
<
\frac{b_{\min}(I)}{b_{\min}(I)-1},
```

which proves (SDP-R18h.3); the level-one specialization proves
(SDP-R18h.4).

Equation (SDP-R18h.5) follows by substituting
$g=uz-au-bz$ and $n=u+z$. Summing over the bottom gaps gives

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
>
\frac{b_{\min}(I)2^n}{6\,2^{z/u+\varepsilon_{n,u}}}.
```

On the other hand, (SDP-R18g.9)--(SDP-R18g.10) give

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
\le
4(j+1)D
=
4(j+1)2^n\left(1-2^{-\varepsilon_{n,u}}\right).
```

Combining the strict lower bound with the non-strict upper bound proves
(SDP-R18h.6). For $j=0$, use $b_{\min}(I)\ge1$ and $z/u<1$ to obtain
(SDP-R18h.7). The standard positive-cycle product identity proves
(SDP-R18h.8).

For the row window, put $q:=D/2^n$. Then

```math
(\log2)\varepsilon_{n,u}
=-\log(1-q)
\ge q,
```

so

```math
2^{\varepsilon_{n,u}/u}-1\ge\frac qu.
```

IA-R7.1 and $q>10^{-3}n^{-13.3}$ prove (SDP-R18h.9). If $N$ permitted
positive quotient values occur, the largest is $4N-1$; hence
$4N-1<m_{\mathrm{mech}}(n,u)$. This proves the repaired endpoint bound
(SDP-R18h.10). $\square$

### SDP-R18i. Nonterminal Consecutive-Core Resultant Gate And Certified Three-Cell Exclusion

**Status: Proved for every coprime SDP-R18 row with $0<z<u$ and $D>1$ in the
displayed nonterminal height-one interval domain. The SDP-R18f.19
specialization is computer-assisted proved on its exact finite front and
analytically proved on the remaining tail.**

Suppose the height-one Knight support is one consecutive interval of length
$\ell$, in the nonterminal orientation

```math
Q_{m,\ell}(X)
:=
2+X^m-X^{m+\ell},
\qquad
m\ge1,
\qquad
m+\ell\le u-1.
\tag{SDP-R18i.1}
```

Full-$D$ closure and $\gamma^u=2$ imply

```math
F_{m,\ell}(\gamma)=0,
\qquad
F_{m,\ell}(X)
:=
X^{u-m}-X^\ell+1,
\tag{SDP-R18i.2}
```

and therefore

```math
\boxed{
D
\mid
\operatorname{Res}
\left(Q_{m,\ell},F_{m,\ell}\right).}
\tag{SDP-R18i.3}
```

This resultant is nonzero and obeys

```math
0<
\left|
\operatorname{Res}
\left(Q_{m,\ell},F_{m,\ell}\right)
\right|
\le
6^{(u-m)/2}3^{(m+\ell)/2}
\le
3^{\ell/2}(\sqrt6)^u.
\tag{SDP-R18i.4}
```

CC-R11 gives $D>10^{-3}(2u)^{-13.3}3^u$ on this strip. Since
$3^u/(\sqrt6)^u=(\sqrt{3/2})^u$, every fixed $\ell$ therefore has an
explicit finite front in this nonterminal domain. No claim is made here for
terminal $m=0$ intervals when $\ell>1$.

For the SDP-R18f.19 family,

```math
z=u-1,
\qquad
Q(X)=2+X-X^4,
\qquad
F(X)=X^{u-1}-X^3+1.
\tag{SDP-R18i.5}
```

Equation (SDP-R18i.4) becomes

```math
0<|\operatorname{Res}(Q,F)|
\le
3^{3/2}(\sqrt6)^u.
\tag{SDP-R18i.6}
```

Together with CC-R11 and $n=2u-1<2u$, the strict comparison needed to
exclude divisibility is, after raising to the twentieth power,

```math
3^{10u}
>
10^{60}3^{30}2^{10u}(2u)^{266}.
\tag{SDP-R18i.7}
```

Exact integer arithmetic verifies (SDP-R18i.7) at $u=495$, verifies its
failure at $u=494$, and verifies monotonicity thereafter through

```math
3^{10}u^{266}>2^{10}(u+1)^{266}
\qquad(u\ge495).
\tag{SDP-R18i.8}
```

The finite certificate checks the remaining exact domain
$8\le u\le494$:

```math
\begin{array}{rcl}
\text{profiles checked}&=&487,\\
\text{full-}D\text{ hits}&=&0.
\end{array}
\tag{SDP-R18i.9}
```

Hence no member of the SDP-R18f.19 family is full-$D$ admissible. The family
remains a valid geometry-only counterexample to rank forcing a neutral
filter, but it contains no survivor of the full obstruction equation.

**Proof.** If $\alpha$ were a common root of $Q_{m,\ell}$ and
$F_{m,\ell}$, then

```math
\alpha^u
=
\alpha^m(\alpha^\ell-1)
=2.
```

Thus $\alpha$ would also be a root of the Eisenstein polynomial $X^u-2$.
But $F_{m,\ell}$ has degree $u-m<u$, so irreducibility makes this
impossible. This proves nonvanishing. The two Sylvester row norms are
$\sqrt6$ and $\sqrt3$; Hadamard's inequality proves (SDP-R18i.4).
The exact tail comparisons and exhaustive finite scan then prove the
specialization. The reproducible implementation is
[`tools/probe_sdp_low_area_full_d.py`](../../../../../../tools/probe_sdp_low_area_full_d.py),
and the completed report is
[`low_area_full_d_u488_family494_20260802_summary.md`](../../../../../../working_data/signed_descent_polygon/low_area_full_d_u488_family494_20260802_summary.md).
$\square$

### SDP-R18j. Primitive Ground Residue, First-Phase Pin, And Atomic Reformulation

**Status: Proved on every coprime SDP-R18g row for which the arithmetic
candidate class is nonempty. The atom equivalence is stated inside the
cycle-facing positive full-zero class used by Direction 06.**

Normalize the positive cell weight and ideal mass by

```math
s_{+}(t,h)
:=
\frac{\operatorname{wt}_{+}(t,h)}{24}
=
2^{t+U_t-h-2}3^{u-t-1},
\qquad
S_{+}(I):=\frac{W_{+}(I)}{24},
\tag{SDP-R18j.1}
```

and define the normalized ground residue

```math
G_0(n,u):=\frac{W_{\mathrm{ground}}(n,u)}{24}.
\tag{SDP-R18j.2}
```

Then

```math
\boxed{
1\le G_0(n,u)\le D-1,
\qquad
\gcd(G_0(n,u),D)=1.}
\tag{SDP-R18j.3}
```

In particular, every decoded rung satisfies

```math
\boxed{
S_{+}\left(I_j^{\mathrm{lad}}\right)
=
G_0(n,u)+jD.}
\tag{SDP-R18j.4}
```

If the ground rung decodes to $L_0^{\mathrm{lad}}$, then it obeys the exact
positive identity

```math
\boxed{
G_0(n,u)
=
\sum_{(t,h)\in\operatorname{Cell}(L_0^{\mathrm{lad}})}
2^{t+U_t-h-2}3^{u-t-1}.}
\tag{SDP-R18j.5}
```

Let

```math
p_0:=\min\{t:L_{0,t}^{\mathrm{lad}}>0\}.
```

The first phase is uniquely determined by the row residue:

```math
\boxed{
\left\lfloor\frac{p_0n}{u}\right\rfloor
=
\nu_2(G_0(n,u))+3,}
\qquad
a_{p_0-1}=1.
\tag{SDP-R18j.6}
```

Failure of this unique Beatty-position test excludes the ground rung before
full profile decoding.

Call a nonzero full-zero ideal a **zero atom** when it has no proper nonzero
full-zero subideal. Within the cycle-facing class, the following are
equivalent:

1. every decoded rung $j\ge1$ contains a decoded lower rung;
2. every zero atom lies on rung zero; and
3. every zero atom $A$ satisfies

   ```math
   \boxed{S_{+}(A)<D.}
   \tag{SDP-R18j.7}
   ```

Thus the higher-rung comparability target is exactly an atomic mass bound,
not an adjacency or injectivity statement. A decoded ground ideal is itself
a zero atom.

**Proof.** Let $M:=\rho_{\mathrm{mech}}(n,u)$. In CRF-R47, the zero-bridge
residues $r_t$ permute $\{0,\ldots,u-1\}$, so

```math
\mathcal P_0(\gamma)
=
\sum_{r=0}^{u-1}\gamma^{-r}
=
\gamma^{1-u}[u]_{\gamma}.
```

Both factors are units modulo $D$: $\gamma$ is a unit and SDP-R18 gives
$(\gamma-1)[u]_{\gamma}=1$. CRF-R47 therefore makes $M$ a unit modulo
$D$. The congruence in SDP-R18g.5 and $X_\star\equiv3\pmod4$ first show
that $G_0$ is an integer. From the definitions,

```math
4G_0=M-DX_\star.
```

Hence $\gcd(G_0,D)=1$. SDP-R18g.9 gives $0<G_0\le D$, and $D>1$ plus
coprimality excludes the upper endpoint. This proves (SDP-R18j.3), while
SDP-R18g.10 proves (SDP-R18j.4).

Equation (SDP-R18j.5) is SDP-R18g.2--SDP-R18g.3 divided by $4$ and
$24$, respectively. At the first occupied phase, legality forces
$L_{0,p_0}^{\mathrm{lad}}=1$ and $a_{p_0-1}=1$. Its top cell is the unique
term of least dyadic order, giving

```math
\nu_2(G_0)=p_0+U_{p_0}-3.
```

Since $n=u+z$, one has
$\lfloor p_0n/u\rfloor=p_0+U_{p_0}$, proving (SDP-R18j.6). The left side
is strictly increasing in $p_0$, so the phase is unique.

Every full-zero ideal contains a zero atom because its legal-ideal lattice is
finite and the empty ideal is not full zero. By SDP-R18g.14, a proper
full-zero subideal is exactly deletion of a nonempty neutral upper filter.
Therefore every higher rung is comparable to a lower rung exactly when no
zero atom lies above level zero. Finally, (SDP-R18j.3)--(SDP-R18j.4) show
that $S_{+}(A)<D$ exactly at level zero. The same inequality prevents a
ground ideal from containing a filter of normalized mass $dD$, $d\ge1$.
$\square$

### SDP-R18k. Comparable-Rung Carry Corridor And Skip Barrier

**Status: Proved for every comparable pair of decoded rungs on the
SDP-R18g domain. The polynomial seam window additionally uses the
SDP-R18h row bound.**

Suppose $0\le i<j$ are decoded rungs with

```math
I_i^{\mathrm{lad}}\subsetneq I_j^{\mathrm{lad}},
\qquad
d:=j-i,
```

and abbreviate the child and parent profiles by $M:=L_i^{\mathrm{lad}}$
and $L:=L_j^{\mathrm{lad}}$. Put

```math
e_t(L):=t+U_t-L_t,
\qquad
p:=\min\{t:L_t>M_t\},
\qquad
q:=\max\{t:L_t>M_t\}.
\tag{SDP-R18k.1}
```

Then the first and last differing columns satisfy the exact carry corridor

```math
\boxed{
\nu_2(d)=e_p(L)-2,
\qquad
\nu_3(d)\ge u-q-1.}
\tag{SDP-R18k.2}
```

If $L_q-M_q$ is odd, the ternary inequality is an equality. Equivalently,
for the neutral filter $F=I_j^{\mathrm{lad}}\setminus I_i^{\mathrm{lad}}$,

```math
\boxed{
P_F=3+\nu_2(d),
\qquad
Q_F=u-q\le1+\nu_3(d),}
\tag{SDP-R18k.3}
```

and

```math
\boxed{
2^{e_p(L)-2}3^{u-q-1}\mid d.}
\tag{SDP-R18k.4}
```

In particular, odd $d$ forces

```math
p=2,
\qquad
M_2=0,
\qquad
L_2=1,
\tag{SDP-R18k.5}
```

while $3\nmid d$ forces $q=u-1$. A skip coprime to six must therefore
join both temporal seams.

The positive first-contact cell gives the quantitative skip barrier

```math
\boxed{
\operatorname{odd}(d)D
\ge
3^{u-1-p},}
\tag{SDP-R18k.6}
```

where $\operatorname{odd}(d)=d/2^{\nu_2(d)}$. With
$\lambda:=\Lambda_{n,u}-1=D/3^u$, this implies

```math
\boxed{
\operatorname{odd}(d)\lambda
\ge
3^{-\nu_2(d)-3},
\qquad
d
\ge
\left(\frac1{27\lambda}\right)^{\log_3 2}.}
\tag{SDP-R18k.7}
```

Consequently, adjacent comparability requires $\lambda\ge1/27$.

The contact corridor is logarithmically thin even though the rung window is
polynomial. Define

```math
P(n,u):=1+\frac{250}{3}un^{13.3}.
```

Every comparable pair obeys

```math
\boxed{
p\le2+\log_2 P(n,u),
\qquad
q\ge u-1-\log_3 P(n,u).}
\tag{SDP-R18k.8}
```

There is also an exact carry-lock test. If $p_\star$ is the first positive
phase of the parent and

```math
r_\star
:=
\nu_2\!\left(S_{+}(I_j^{\mathrm{lad}})\right)
=
e_{p_\star}(L)-2,
\tag{SDP-R18k.9}
```

then every comparable drop has $2^{r_\star}\mid d$. Hence

```math
\boxed{j<2^{r_\star}}
\tag{SDP-R18k.10}
```

certifies that the decoded higher rung is carry-locked and must be excluded
directly rather than descended. If its ideal has one global minimal cell,
every proper upper filter avoids that cell, strengthening the necessary
divisibility to $2^{r_\star+1}\mid d$.

Exposure alone cannot replace the missing carry-completion theorem, even for
the exact Collatz gap poset and weights. On the coprime row

```math
(n,u,z)=(8,5,3),
\qquad
D=13,
```

the full $\langle5,3\rangle$-gap ideal has normalized cell weights

```math
1\mapsto9,
\qquad
2\mapsto8,
\qquad
4\mapsto6,
\qquad
7\mapsto4,
```

and total mass $27=1+2D$. Its nonempty proper upper-filter masses are exactly

```math
\boxed{4,\ 10,\ 12,\ 18,\ 19.}
\tag{SDP-R18k.11}
```

Thus its proper-filter exposure reaches $19>D$ while every upper-filter path
skips both $D$ and $2D$. This ideal is not in the row's full-zero ladder: its
unit remainder $1$ is not the row-specific $G_0$. The example therefore does
not challenge comparable-rung descent; it proves that positivity, exact
weight order, exposure, and an arbitrary unit remainder cannot establish it.
The missing theorem must use the correlation with the mechanical ground
residue or an equivalent full-zero repayment identity.

**Proof.** By (SDP-R18j.4), the normalized mass of $F$ is $dD$. In its
positive expansion, the top added cell in column $p$ has dyadic exponent
$e_p(L)-2$. All other added cells in that column have larger exponents, and
legality makes the parent one-bit positions $e_t(L)$ strictly increasing.
Thus this is the unique term of least dyadic order. Since $D$ is odd, its
valuation is $\nu_2(d)$.

At column $q$, writing $R_q:=L_q-M_q$, the terms of least ternary order sum
to

```math
2^{e_q(L)-2}\left(2^{R_q}-1\right)3^{u-q-1}.
```

Every earlier column has one more factor of three. This proves the ternary
bound and its equality clause. Translating back from $s_{+}$ to
$\operatorname{wt}_{+}$ proves (SDP-R18k.3)--(SDP-R18k.4). Since
$e_p(L)\ge p$, odd $d$ gives $p=2$; the first difference then consists of
the single legal cell displayed in (SDP-R18k.5).

The first-contact term is at most the whole normalized filter mass, so

```math
dD
\ge
2^{e_p(L)-2}3^{u-p-1}
=
2^{\nu_2(d)}3^{u-p-1},
```

which proves (SDP-R18k.6). Use $p\le2+\nu_2(d)$ and $D=3^u\lambda$ for
the first inequality in (SDP-R18k.7). If
$B:=1/(27\lambda)\ge1$, combine
$d\ge2^{\nu_2(d)}$ with
$d\ge B(2/3)^{\nu_2(d)}$ at their intersection
$3^{\nu_2(d)}=B$; if $B<1$, the displayed bound follows from $d\ge1$.

One has $d\le j<P(n,u)$ by SDP-R18g.10 and SDP-R18h.9. Applying this to
the two valuations gives (SDP-R18k.8). Finally, the first occupied parent
cell is the unique term of least dyadic order in its entire normalized
mass. Every filter mass is a sum of parent-cell masses and is therefore
divisible by $2^{r_\star}$. The one-minimum refinement follows because a
proper upper filter cannot contain the unique minimal cell.

For (SDP-R18k.11), the Frobenius gaps are $\{1,2,4,7\}$ with relations
$1<4<7$ and $2<7$. Substitution into (SDP-R18j.1) gives the displayed
weights. Listing the six nonempty upper filters gives the five proper masses
and the full mass $27$. Directly,
$\rho_{\mathrm{mech}}(8,5)=319$ and $X_\star(8,5)=23$, so
$G_0(8,5)=(319-13\cdot23)/4=5$, confirming the stated full-zero boundary.
$\square$

### SDP-R18l. Cycle Support Floor And No-Wrap Higher-Rung Exclusion

**Status: Proved for cycle-facing coprime legal bridges on the SDP-R18g
domain, importing the unit-free IA-R8.0c boundary inequality and the
IA-R9.0 Hercher--Bařina cycle-length bound. The ground period clause also
imports the verified-basin cycle-product bound already used in SDP-R18h;
the asymptotic bottom-gap clause imports IA-R3.36.**

For a legal profile define its temporal support size, height, and Knight
plateau count by

```math
\sigma(L):=|\{t:L_t>0\}|,
\qquad
\operatorname{ht}(L):=\max_tL_t,
\qquad
\operatorname{plat}_{\mathrm K}(L)
:=1+\#\operatorname{Jump}_{\mathrm K}^{\mathrm{lin}}(L).
```

Every such profile satisfies

```math
\operatorname{ht}(L)\le\sigma(L),
\qquad
\operatorname{plat}_{\mathrm K}(L)\le2\sigma(L)+1.
\tag{SDP-R18l.1}
```

Every profile encoding a hypothetical nontrivial positive cycle therefore
obeys the explicit support floor

```math
\boxed{\sigma(L)\ge1867.}
\tag{SDP-R18l.2}
```

At the ground rung, put $\lambda:=\Lambda_{n,u}-1$. IA-R2.28 and
(SDP-R18j.3) give

```math
\sigma(L_0^{\mathrm{lad}})<48\lambda.
\tag{SDP-R18l.3}
```

Consequently, a ground-rung cycle requires

```math
\boxed{
\Lambda_{n,u}>\frac{1915}{48},
\qquad
\varepsilon_{n,u}>\log_2\!\left(\frac{1915}{48}\right).}
\tag{SDP-R18l.4}
```

Under the verified-basin cycle-product bound with
$X_{\mathrm{known}}=2^{71}$, it also requires

```math
\boxed{
u>
\frac{
\log_2(1915/48)
}{
\log_2\left(1+1/(3X_{\mathrm{known}})\right)
}.}
\tag{SDP-R18l.5}
```

Along any hypothetical sequence of ground-rung cycles with $u\to\infty$,
the same inequalities imply

```math
\boxed{\Lambda_{n,u}-1=\Omega(\sqrt u).}
\tag{SDP-R18l.6}
```

The support floor also closes the one-bottom geometry. For every nonempty
ideal,

```math
b_{\min}(I)
=
\left|
\left\{
t:
L_t>0,
\quad
L_{t-1}=0\ \text{or}\ a_{t-1}=1
\right\}
\right|.
\tag{SDP-R18l.7}
```

Since $D>0$ gives
$z/u>\log_2(3/2)>1/2$, the mechanical increment word has no consecutive
zeros. Every supported phase not counted in (SDP-R18l.7) is therefore the
immediate successor of a distinct counted phase. It follows that

```math
\boxed{
\sigma(L)\le2b_{\min}(I),
\qquad
b_{\min}(I)=1
\Longrightarrow
L=e_p
\quad\text{or}\quad
L=e_p+e_{p+1}.}
\tag{SDP-R18l.8}
```

The singleton requires $a_{p-1}=1$; the two-cell case additionally has
$a_p=0$. Both have height one. More generally, every cycle-facing profile
has $b_{\min}(I)\ge934$. Combining this with SDP-R18h gives the branch
closure and the exact rung-one residue

```math
\boxed{
\begin{aligned}
&\text{no cycle-facing no-wrap decoded rung exists at level }j\ge2,\\
&j=1\text{ and no-wrap}
\Longrightarrow
b_{\min}(I)\ge934,
\quad
\frac{G_0}{D}<\frac1{933},\\
&\hspace{43mm}
G_0<s_{+}(m)<D-(b_{\min}(I)-2)G_0\le D
\quad
(m\in\operatorname{Min}_{\Gamma}(I)).
\end{aligned}}
\tag{SDP-R18l.9}
```

Along any sequence of cycle-facing profiles with $u\to\infty$, IA-R3.36
also gives

```math
\boxed{
b_{\min}(I)
\ge
\left(\frac{\sqrt{\log_2 3}}4-o(1)\right)\sqrt u.}
\tag{SDP-R18l.10}
```

Consequently, along a sequence of no-wrap rung-one cycles,
$G_0/D=O(u^{-1/2})$.

**Proof.** A legal bridge must use at least one occupied phase for every
unit of height, proving $M\le\sigma$. After Knight reordering, each occupied
coordinate can create at most one entry and one exit relative to the zero
plateau, proving $K\le2\sigma+1$.

Suppose $\sigma\le1866$. Then $M\le1866$ and $K\le3733$, so IA-R8.0c
requires

```math
\left(\frac{u}{3733}-1\right)\log3
<
C_{\mathrm G}
\max\{\log(c_{\mathrm{LF}}u)+3.1,1000\}
+1866\log2
+\log\left(\frac{4\cdot3734}{3}\right).
\tag{SDP-R18l.11}
```

Set $U:=137{,}500{,}000{,}000$. Using the elementary certified bounds

```math
C_{\mathrm G}<40452,
\quad
c_{\mathrm{LF}}<3,
\quad
\log3>1.0986,
\quad
\log2<0.694,
\quad
\log(4\cdot3734/3)<9,
```

the left side of (SDP-R18l.11) at $U$ exceeds
$40{,}465{,}442$, while the right side is below $40{,}453{,}305$.
The difference is increasing for $u\ge U$: it is linear while the maximum
equals $1000$, and on the logarithmic branch its derivative is positive
because

```math
\frac{C_{\mathrm G}3733}{\log3}
<1.38\cdot10^8<U.
```

IA-R9.0 gives $u>U$ for every nontrivial positive cycle, proving
(SDP-R18l.2).

For a ground profile, IA-R2.28 gives
$\sigma<12\lambda(4G_0/D)$; use $G_0<D$ to obtain (SDP-R18l.3).
Equations (SDP-R18l.4)--(SDP-R18l.5) follow from the support floor and the
same cycle-product upper bound as SDP-R18h.8. More generally,
$K=O(\lambda)$ and $M=O(\lambda)$ at the ground rung. Substitution into
IA-R8.0c gives
$u=O(\lambda\log u+\lambda^2)$; this forces (SDP-R18l.6).

Finally, the predecessor rule for the bottom cell $(t,1)$ proves
(SDP-R18l.7). If a supported phase is not a bottom phase, its preceding
increment is zero and the preceding phase is supported. The increment before
that one is then one, so the preceding phase is a bottom phase. This injects
the nonbottom support into the bottom support and proves
$\sigma\le2b_{\min}$. A first occupied column has height one. Avoiding a
second bottom gap permits continuation only across one edge with $a_t=0$;
the next edge has increment one and forces termination because consecutive
zeros do not occur. This proves the classification in (SDP-R18l.8).
Equation (SDP-R18l.2) now gives $b_{\min}\ge934$. SDP-R18h.3 says every
no-wrap rung $j\ge2$ has one bottom gap, which is impossible. At level one,
SDP-R18h.4 gives $(b_{\min}-1)G_0<D$; use $b_{\min}\ge934$ for the final
ratio bound in (SDP-R18l.9). No-wrap also gives
$G_0+D-s_{+}(m)<D$, hence $s_{+}(m)>G_0$ for every bottom cell.
The other $b_{\min}-1$ bottom weights are also greater than $G_0$, and their
sum with $s_{+}(m)$ is at most $G_0+D$; this proves the upper bound in
(SDP-R18l.9). Finally,
$K\le2\sigma+1\le4b_{\min}+1$ and IA-R3.36 prove
(SDP-R18l.10), whose no-wrap rung-one consequence again uses
$(b_{\min}-1)G_0<D$. $\square$

## Consequences And Open Boundary

For primitive coprime signed data with $\lvert D\rvert>1$ and $\delta\ge1$,
the proved architecture is now exact:

```math
\text{signed odd cycle}
\longleftrightarrow
\Psi_s\text{ periodic orbit}
\longleftrightarrow
\text{positive odd quotient circuit}
\longleftrightarrow
\operatorname{Bd}_{\mathrm{desc}}(L;\gamma)=0
\longleftrightarrow
\operatorname{Core}_{\mathrm{desc}}(L;\gamma)=0
\pmod{\lvert D\rvert}.
```

On the positive branch, CTF-R18--CTF-R19 additionally bound descent rank and
sparse ascent tokens by coarea slack. On the negative branch, NDC-R10b and
SDP-R4 leave $-1,-5,-17$ as the complete low-rank/height-zero calibration.

SDP-R18 identifies the entire coprime legal-profile space with normalized
$\langle u,z\rangle$-semimodules. Descent rank is their minimal generator
number, the CTF lattice is their gap-ideal lattice, the flat-core support
size minus one records coarea, and the contracted quotient circuit is their
associated reflected descent-ideal presentation in the Collatz gauge. This
organizes every rank without adding an independent scalar obstruction.
SDP-R18c further shows that cap filling weakly increases generator number;
rank is therefore a structural complexity coordinate but not a descent
parameter. Its complementary generator excess
$\operatorname{exc}_{\mathrm{gen}}(L)=z-\delta(L)$ is the exact number
of thick-exit events consumed by the cap filtration.

SDP-R18g--SDP-R18h put the positive full-zero subset on an exact arithmetic
ladder. A rung contains at most one decoded rooted profile, and a neutral
child is exactly a contained lower rung. Direction 06 therefore separates
the closure debt into higher-rung comparability and ground-rung exclusion.
The ladder is a refinement of the same SDP-R18f positive mass, not another
obstruction coordinate.

SDP-R18j--SDP-R18k sharpen that ladder into an atomic and valuation-theoretic
problem. The normalized ground residue is a strict unit in $(0,D)$, the
ground first phase is pinned by one row-only dyadic valuation, and higher-rung
comparability is equivalent to saying that every full-zero atom has mass
below $D$. Any actual comparable skip must join logarithmic front and
terminal windows and obey the exact bi-adic/triadic carry corridor; sufficiently
large initial dyadic order carry-locks a rung rather than forcing a child.
The exact $(8,5,3)$ gap-ideal countermodel shows that exposure and weight
order alone can skip every target multiple, so the row-specific full-zero
correlation is indispensable.

SDP-R18l supplies a cycle-facing temporal-support floor of $1867$. It raises
the ground separation to
$\Lambda_{n,u}>1915/48$, forces
$\Lambda_{n,u}-1=\Omega(\sqrt u)$ along hypothetical ground-rung sequences,
and classifies every one-bottom profile as a singleton or adjacent two-cell
profile. Consequently every cycle-facing no-wrap rung $j\ge2$ is excluded.
Every cycle-facing profile has at least $934$ bottom gaps, so the remaining
no-wrap rung-one residue additionally has $G_0/D<1/933$. This is a genuine
branch closure, but it does not settle that thin rung-one residue or the
exposed skip-multiple branch.

SDP-R18i supplies the low-interior-complexity complement: nonterminal
consecutive Knight cores have a sparse resultant gate, and the apparent
high-rank three-cell counterfamily SDP-R18f.19 is now excluded at full $D$.
This does not replace the ladder program because terminal intervals and
general high-complexity supports remain outside its proved scope.

SDP-R15--SDP-R16 close the first unresolved sparse periodic case: coprime
rank three is absent on the negative branch and, under SDP-R8's stated
imports, on the positive branch. The exact remaining coprime ladder boundary
is now:

1. **ground-rung exclusion:** exclude the row-pinned primitive ground atom,
   which on the cycle-facing branch has at least $1867$ occupied phases and
   asymptotically at least square-root boundary separation; equivalently,
   prove the four-unit loss gap $S_{+}(I)\ge D$ for every nonzero
   cycle-facing full-zero ideal;
2. **no-wrap rung one:** exclude the remaining level-one atoms with at least
   $934$ bottom gaps, $G_0/D<1/933$, and every bottom weight strictly between
   $G_0$ and $D$;
3. **exposed skip-multiple atoms:** prove the atomic mass bound or an
   order-preserving carry-completion theorem for profiles whose proper-filter
   mass reaches $D$ but whose legal paths can skip every multiple $dD$;
4. the stronger cap-ribbon and atomic statements CTF-C1, CTF-C2, and
   CTF-CF41, now supporting specializations rather than the lead theorem;
5. a general-rank prime-power theorem for structured flat-phase
   cancellation, coordinated into one legal full-$D$ filter;
6. the uniform tight-ray return theorem as a dynamical statement, although
   its coprime rank-three periodic application is closed; and
7. an all-rank negative atomic classification. The positive loss ladder does
   not create a monotone Green cone when $D<0$.

## Source Map

External records and their exact claim locators are consolidated in
[`sources.md`](../references/sources.md). “Comparison” below means the repository result
has an internal proof and does not logically import the cited paper.

| Result | Principal dependencies |
|---|---|
| SDP-R1 | NDC-R1--NDC-R4 and exact top valuation |
| SDP-R2 | NDC-R7 signed odd-gap equation |
| SDP-R3 | NDC-R10, CRF-R47--CRF-R50, CBR-R2, and IA-R6.0 |
| SDP-R4 | SDP-R3 and NDC-R6a |
| SDP-R5 | SDP-R2 and standard orders of $3$ modulo $2^h$ and $2$ modulo $3^p$ |
| SDP-R6 | SDP-R2, interval contraction, and the cyclic minimum lemma |
| SDP-R7 | SDP-R3 and resultant Bézout identities |
| SDP-R8 | NDC-R10.8, CC-R11, and IA-R9.0 |
| SDP-R9 | SDP-R2 and exact two-adic lifting on adjacent tight exponents |
| SDP-R9a | SDP-R2 reduced modulo three at a tight-ray landing |
| SDP-R10 | Exact streamed iteration of SDP-R2 on the declared finite exponent panel |
| SDP-R11--SDP-R11a | SDP-R2, exact open-segment composition, and the accelerated signed Syracuse map |
| SDP-R12--SDP-R12a | SDP-R9--SDP-R9a, LTE, the odd-exponent Mersenne-divisor lemma, and NDC-R10b |
| SDP-R13 | NDC-R7, NDC-R10, NDC-R10a, CC-R10, and exact quotient CRT |
| SDP-R14 | Exact compressed enumeration using NDC-R10.1--NDC-R10.3 |
| SDP-R15 | SDP-S1 through SDP-S2, Proposition 31; SDP-S3, Lemma 12 as a Collatz verification; NDC-R10.8; Legendre's theorem; and the CB-R5 continued-fraction certificate |
| SDP-R16 | SDP-R8, SDP-R14, and SDP-R15 |
| SDP-R17--SDP-R17a | SDP-R13.1, exact two-block elimination, CRT, and prime-power valuation minima |
| SDP-R18 | SDP-R3, CTF-R13--CTF-R13b, IA-R2.27, and the local Apéry/gap-poset construction for $\langle u,z\rangle$; SDP-S4, §2–§5 is ambient comparison |
| SDP-R18a | SDP-R18, CRF-R6--CRF-R6a, cyclic composition counting, and indicator moments; SDP-S4, Theorems 3.6–3.7 gives exact external agreement under $(\alpha,\beta,r)=(z,u,\delta-1)$ |
| SDP-R18b | SDP-R3, NDC-R10, IA-R1.0, and the local cyclic monomial-ideal presentation over $k[X,Z]$; SDP-S5, §4 and Theorem 4.1 is ambient resolution comparison |
| SDP-R18c | SDP-R18a, the binary legal-gap update under CTF-R13b cap deletion, and CTF-R15a's rise/component identity |
| SDP-R18d | SDP-R18's gap-poset dictionary, CTF-R13a legal covers, and the local upper-filter antichain calculation; no external import |
| SDP-R18e | SDP-R18d, the local Frobenius-coordinate join law for the two-generator gap poset, and polynomial valuation; no external import |
| SDP-R18f | CTF-R13a, SDP-R18d--SDP-R18e, and the local positive Frobenius-weight calculation; no external import |
| SDP-R18g | SDP-R18f, the canonical rooted-loss identity, CRF-R5/IA-R2.19 numerator injectivity, and direct mod-$4$ arithmetic; no external import |
| SDP-R18h | SDP-R18g, the Frobenius minimal-gap geometry, IA-R7.1, CC-R11, and, only for (SDP-R18h.8), the imported verified basin and cycle product identity |
| SDP-R18i | CRF-R47--CRF-R50, the nonterminal consecutive Knight boundary, CC-R11, exact resultant bounds, and the repository finite certificate |
| SDP-R18j | SDP-R18g, CRF-R47's zero-bridge character, SDP-R18's unit identity, legal first-contact geometry, and finite-ideal minimality; no new external import |
| SDP-R18k | SDP-R18j, positive normalized filter mass, strict one-bit-position order, exact $2$- and $3$-adic terminal valuations, and SDP-R18h's row window; no new external import |
| SDP-R18l | SDP-R18h, SDP-R18j, IA-R2.28, IA-R3.36, IA-R8.0c, IA-R9.0, the verified-basin cycle-product bound, and exact bottom-cell predecessor geometry |
