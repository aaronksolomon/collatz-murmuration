# Central Bridge Results

Date: 2026-07-19

Status: canonical exact-results note

This file will contain only proved deductions or exact finite
computer-assisted results from the first IA central-bridge work set.  Every
finite result must state its complete domain, arithmetic model, certificate or
raw artifact, reproducibility command, and boundary beyond which nothing is
claimed.

The governing strategy is
[`IA Directions 03`](../directions/ia-directions-03.md).  Work provenance and
unpromoted observations remain in
[`central-bridge-work.md`](./central-bridge-work.md)
and `working_data/central_bridge_falsification/`.

## Result Register

- [CBR-R1 — Singleton counterfamily to the universal loss bounds](#cbr-r1--singleton-counterfamily-to-the-universal-loss-bounds)
- [CBR-C1 — Exact maximum-root census through $n=22$](#cbr-c1--exact-maximum-root-census-through-n22)
- [CBR-R2 — Canonical boundary isomorphism and legality decoder](#cbr-r2--canonical-boundary-isomorphism-and-legality-decoder)
- [CBR-R3 — Nested legal layers, coarea, and Green pairing](#cbr-r3--nested-legal-layers-coarea-and-green-pairing)
- [CBR-R4 — Positive representative and full-support repayment](#cbr-r4--positive-representative-and-full-support-repayment)
- [CBR-R5 — All-gap packing and plateau-rank obstruction](#cbr-r5--all-gap-packing-and-plateau-rank-obstruction)
- [CBR-R6 — Constant-coefficient repayment energy](#cbr-r6--constant-coefficient-repayment-energy)
- [CBR-R7 — Low-height positive repayment and octave ordering](#cbr-r7--low-height-positive-repayment-and-octave-ordering)
- [CBR-R8 — Unit-free row-uniform boundary complexity](#cbr-r8--unit-free-row-uniform-boundary-complexity)

## CBR-R1 — Singleton Counterfamily To The Universal Loss Bounds

**Status: Proved.**

For every integer $u\ge4$, put

```math
n=2u-1,
\qquad
z=u-1,
\qquad
D=2^{2u-1}-3^u>0,
```

and take the rooted gap word

```math
\boldsymbol\gamma_u=(0,0,2,1,\ldots,1).
```

The associated legal bridge is the singleton

```math
L_u=e_2=(0,0,1,0,\ldots,0).
```

Its Knight-order height profile has one height-one site, so

```math
K(L_u)=3,
\qquad
M(L_u)=1,
\qquad
Q_{L_u}^\partial(X)=2+X-X^2.
\tag{CBR-R1.1}
```

Moreover,

```math
M_{u,u-1}=2\cdot4^{u-1}-3^{u-1},
```

and the exact losses are

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L_u)
=4\cdot3^{u-3},
\qquad
\Delta_{\mathrm{rot}}(L_u)=0.
\tag{CBR-R1.2}
```

Consequently the ratios in the original IA-02/C2 and IA-02/C3 proposals are

```math
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L_u)}{M_{u,u-1}}
\left[
\min\left\{\frac{K(L_u)}u,\frac{M(L_u)^2}{u^2}\right\}
\right]^{-1}
=
\frac{4u^2 3^{u-3}}
{2\cdot4^{u-1}-3^{u-1}}
\longrightarrow0,
\tag{CBR-R1.3}
```

and, for $u\ge6$,

```math
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L_u)
+\Delta_{\mathrm{rot}}(L_u)}{M_{u,u-1}}
\left[
\min\left\{1,\frac{K(L_u)(M(L_u)+1)}u\right\}
\right]^{-1}
=
\frac{2u 3^{u-3}}
{3(2\cdot4^{u-1}-3^{u-1})}
\longrightarrow0.
\tag{CBR-R1.4}
```

Thus neither displayed conjecture admits an absolute positive constant over
all nonzero legal bridges.

### Proof

Here $\gcd(n,u)=1$ and $D>0$.  For $z=u-1$,
$\lfloor tz/u\rfloor=t-1$ for $1\le t<u$.  The prefix calculation for
$\boldsymbol\gamma_u$ gives $L_u=e_2$, and its rise is legal because the
mechanical increment at phase $1$ is one.  The singleton occurs at Knight
position $u-2$, which gives three linear plateaus and (CBR-R1.1) by RBN-R11.

The mechanical mass is

```math
3^{u-1}
+\frac12\sum_{t=1}^{u-1}4^t3^{u-1-t}
=2\cdot4^{u-1}-3^{u-1}.
```

Only phase $2$ contributes to rooted loss.  Its mechanical weight is
$8\cdot3^{u-3}$, proving the first identity in (CBR-R1.2).

For completeness, let $F_i$ be the cyclic translation-numerator profile.
The gap recurrence is

```math
F_{i+1}=\frac{3F_i+D}{2^{\gamma_i+1}}.
```

Direct substitution gives

```math
F_0=2\cdot4^{u-1}-13\cdot3^{u-3},
```

```math
F_1=4\cdot4^{u-1}-33\cdot3^{u-3},
\qquad
F_2=7\cdot4^{u-1}-63\cdot3^{u-3},
```

and

```math
F_3=\frac{23}{8}4^{u-1}-27\cdot3^{u-3}.
```

Each of $F_1,F_2,F_3$ exceeds $F_0$ for $u\ge4$.  For $i\ge3$ the remaining
gaps equal one, so

```math
F_{i+1}-D=\frac34(F_i-D)>0,
```

and the profile decreases to its cyclic endpoint $F_u=F_0$.  Therefore
$F_0=\rho_{\min}$ and $\Delta_{\mathrm{rot}}=0$.  Substitution of
$K=3$, $M=1$, and (CBR-R1.2) proves (CBR-R1.3)--(CBR-R1.4). $\square$

**Boundary.**  This counterfamily is not integer admissible and singleton
bridges are already excluded by constrained-$\rho$ R42--R45.  CBR-R1 does not
refute a loss theorem restricted to the admissible or high-complexity residual
branch; it proves that the proposed universal all-legal formulations are too
strong.

## CBR-C1 — Exact Maximum-Root Census Through $n=22$

**Status: Computer-assisted proved on the displayed finite domain.**

The probe exhausts every maximum-walk root of every gap necklace satisfying

```math
3\le n\le22,
\qquad
z\le u<2z,
\qquad
\gcd(n,u)=1,
\qquad
D>1,
```

and removes the zero bridge.  It records `72,168` nonzero legal roots across
`19` rows.  Exact integer arithmetic gives:

- no A1 support or coefficient-height failure;
- exact equivalence between boundary evaluation and integral repayment
  quotient on every record;
- no nonzero integer-admissible root;
- minimum reduced primitive fraction $3/13$; and
- minimum displayed IA-02/C3 ratio
  $0.023607246542495644\ldots$, attained by the $u=11$ member of CBR-R1.

The admissibility implication in A1 and B3 repayment packing receive no
nonvacuous tests because the finite domain contains no nonzero admissible
record.  Their zero witness counts are not positive evidence.

Artifacts:

- [records CSV](../../../../working_data/central_bridge_falsification/cbf_n22_20260719_records.csv)
- [witnesses JSONL](../../../../working_data/central_bridge_falsification/cbf_n22_20260719_witnesses.jsonl)
- [metadata](../../../../working_data/central_bridge_falsification/cbf_n22_20260719_metadata.json)
- [run summary](../../../../working_data/central_bridge_falsification/cbf_n22_20260719_summary.md)
- [detached log](../../../../working_data/central_bridge_falsification/cbf_n22_20260719.log)

Reproduction:

```bash
screen -dmS ia_cbf_n22_20260719 /bin/zsh \
  working_data/central_bridge_falsification/run_cbf_n22_20260719.zsh
```

The probe uses exact integers for bridge construction, losses, polynomial
coefficients, modular evaluation, and repayment quotients.  Decimal ratios
are renderings of exact rational quantities.  Nothing is claimed for larger
rows or bridge populations outside the displayed domain.

## CBR-R2 — Canonical Boundary Isomorphism And Legality Decoder

**Status: Proved for coprime positive-$D$ rows in the IA strip $0<z<u$.**

Assume

```math
\gcd(n,u)=1,
\qquad
z=n-u,
\qquad
0<z<u,
\qquad
D=2^n-3^u>0,
```

and let $L$ be a legal bridge.  Thus the mechanical increments $(a_t)_t$
are binary.  Put

```math
r_t=tz\bmod u,
\qquad
H_r^{\mathrm K}(L)=L_{\pi(r)},
\qquad
M=M(L)=\max_rH_r^{\mathrm K}(L),
```

where $\pi$ is the inverse of $t\mapsto r_t$, and define the dyadic profile

```math
d_r(L)=2^{M-H_r^{\mathrm K}(L)}.
```

For $v=(v_0,\ldots,v_{u-1})\in\mathbb Z^u$, define

```math
\partial_uv(X)
=(2v_0-v_{u-1})
+\sum_{r=1}^{u-1}(v_r-v_{r-1})X^{u-r}.
\tag{CBR-R2.1}
```

Then the canonical boundary polynomial is

```math
Q_L^\partial=\partial_u\mathbf d(L).
\tag{CBR-R2.2}
```

If $[a_j,b_j]$, $1\le j\le K=K(L)$, are the maximal constant-height
intervals of $H^{\mathrm K}(L)$, in increasing order, then

```math
Q_L^\partial(X)
=(2d_{a_1}-d_{a_K})
+\sum_{j=2}^K(d_{a_j}-d_{a_{j-1}})X^{u-a_j}.
\tag{CBR-R2.3}
```

The R50 criterion becomes the exact equivalence

```math
D\mid F(L)
\quad\Longleftrightarrow\quad
Q_L^\partial(\gamma)\equiv0\pmod D.
\tag{CBR-R2.4}
```

The map $\partial_u:\mathbb Z^u\to\mathbb Z^u$ is unimodular.  More
precisely, if

```math
Q(X)=q_0+\sum_{r=1}^{u-1}q_rX^{u-r},
```

then its unique preimage is

```math
v_0=Q(1),
\qquad
v_r=Q(1)+\sum_{i=1}^rq_i.
\tag{CBR-R2.5}
```

Consequently a degree-$<u$ polynomial $Q$ is $Q_L^\partial$ for a legal
bridge on the fixed row exactly when:

1. $Q(1)=2^M$ for an integer $M\ge0$;
2. every value $d_r=Q(1)+\sum_{i=1}^rq_i$ is a power of two satisfying
   $1\le d_r\le2^M$;
3. $\min_rd_r=1$; and
4. after setting $H_r=M-\log_2d_r$, the fixed row's mechanical increments
   $(a_t)_t$ satisfy

   ```math
   2^{a_t}d_{r_{t+1}}\ge d_{r_t}
   \qquad(0\le t<u).
   \tag{CBR-R2.6}
   ```

For every nonzero bridge,

```math
\#\operatorname{supp}Q_L^\partial=K(L),
\qquad
Q_L^\partial(1)=2^M,
\qquad
2^M\le Q_L^\partial(0)\le2^{M+1}-1.
\tag{CBR-R2.7}
```

At an internal boundary,

```math
q_r=d_r-d_{r-1},
\qquad
\operatorname{sgn}(q_r)
=-\operatorname{sgn}(H_r^{\mathrm K}-H_{r-1}^{\mathrm K}),
\tag{CBR-R2.8}
```

and

```math
v_2(q_r)=M-\max(H_r^{\mathrm K},H_{r-1}^{\mathrm K}).
\tag{CBR-R2.9}
```

The constant coefficient satisfies

```math
v_2(q_0)=M-H_{u-1}^{\mathrm K}.
\tag{CBR-R2.10}
```

For an odd prime $p$, put $m_p=\operatorname{ord}_p(2)$.  If an internal
height jump has magnitude $e_r=|H_r^{\mathrm K}-H_{r-1}^{\mathrm K}|$, then

```math
v_p(q_r)=0\quad\text{unless }m_p\mid e_r,
```

and, when $m_p\mid e_r$,

```math
v_p(q_r)=v_p(2^{m_p}-1)+v_p(e_r/m_p).
\tag{CBR-R2.11}
```

For $q_0$, use the effective jump $e_0=H_{u-1}^{\mathrm K}+1$.  In
particular, the exact $3$-adic specialization is

```math
v_3(q_r)=
\begin{cases}
0,&e_r\text{ odd},\\
1+v_3(e_r/2),&e_r\text{ even}.
\end{cases}
\tag{CBR-R2.12}
```

If $J_M=\{r:H_r^{\mathrm K}=M\}$, the odd coefficients of
$Q_L^\partial$ are exactly the endpoints of $J_M$.  Hence every nonzero
bridge has at least two odd coefficients and

```math
\operatorname{cont}(Q_L^\partial)=1.
\tag{CBR-R2.13}
```

The number of coefficients not divisible by $3$ is odd.

### Proof

Let

```math
\mathcal R_v(X)=\sum_{r=0}^{u-1}v_rX^{u-1-r}.
```

A direct expansion gives

```math
\partial_uv=(X-1)\mathcal R_v-v_0(X^u-2).
\tag{CBR-R2.14}
```

In $\mathbb Z[X]/(X^u-2)$, multiplication by $X-1$ has inverse
$1+X+\cdots+X^{u-1}$ because their product is $X^u-1\equiv1$.
This proves unimodularity; telescoping the coefficients proves
(CBR-R2.5).  The reconstruction conditions say precisely that $H_0=0$,
$H_r\in\mathbb Z_{\ge0}$, $\max H=M$, and
$H_{r_{t+1}}\le H_{r_t}+a_t$, which is bridge legality.

Multiplying R50 by the unit $2^M\gamma^u$ and using
$\gamma^u\equiv2\pmod D$ gives (CBR-R2.3)--(CBR-R2.4).  Adjacent maximal
plateaus have distinct dyadic values, while $2D_1-D_K>0$, proving exact
support.  The remaining identities follow from differences of powers of
two, the lifting-the-exponent formula, and telescoping parity around the
linear profile with the effective closing jump $H_{u-1}^{\mathrm K}+1$.
$\square$

## CBR-R3 — Nested Legal Layers, Coarea, And Green Pairing

**Status: Proved for every nonzero legal bridge under the CBR-R2 row
hypotheses.**

For $1\le h\le M=M(L)$ define

```math
E_t^{(h)}=\mathbf1_{\{L_t\ge h\}},
\qquad
J_h=\{r:H_r^{\mathrm K}(L)\ge h\}.
\tag{CBR-R3.1}
```

Each $E^{(h)}$ is a legal height-one bridge, and

```math
J_1\supsetneq J_2\supsetneq\cdots\supsetneq J_M.
\tag{CBR-R3.2}
```

Every nonzero legal bridge satisfies the height-rank inequality

```math
M(L)\le K(L)-2.
\tag{CBR-R3.3}
```

Each $J_h$ is a union of at most $\lfloor K/2\rfloor$ linear Knight
intervals.  If it is one interval $[a,b]$, then

```math
1\le a\le b\le z-1,
\tag{CBR-R3.4}
```

so it is exactly an R51 one-cap support.

For $J\subseteq\{0,\ldots,u-1\}$ with $0\notin J$, put

```math
P_J=\partial_u\mathbf1_J.
```

If $J$ is a union of $k$ linear intervals, $P_J$ has exactly $2k$
coefficients, all in $\{-1,1\}$.  The exact nested-layer decomposition is

```math
Q_L^\partial(X)
=2^M-\sum_{h=1}^M2^{M-h}P_{J_h}(X).
\tag{CBR-R3.5}
```

Let $p_h=\#\operatorname{supp}P_{J_h}$.  There is no cancellation in the
coefficient $\ell^1$ norm, and

```math
\|Q_L^\partial\|_1
=2^M+\sum_{h=1}^M2^{M-h}p_h.
\tag{CBR-R3.6}
```

Consequently

```math
3\cdot2^M-2
\le\|Q_L^\partial\|_1
\le(K+1)2^M-K
\le(K+1)2^{K-2}-K.
\tag{CBR-R3.7}
```

The unweighted coarea identity is

```math
\sum_{h=1}^Mp_h
=H_{u-1}^{\mathrm K}
+\sum_{r=1}^{u-1}|H_r^{\mathrm K}-H_{r-1}^{\mathrm K}|.
\tag{CBR-R3.8}
```

Let $\varpi_r=\omega_{\pi(r)}$ and define the local set weight and tail
potential

```math
\mathcal W_\omega(J)=\sum_{r\in J}\varpi_r,
\qquad
V_\omega(r)=\sum_{s=r}^{u-1}\varpi_s.
```

Then the same nested atoms control rooted Green loss:

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_{h=1}^M2^{-h}\mathcal W_\omega(J_h),
\tag{CBR-R3.9}
```

and

```math
\begin{aligned}
Q_L^\partial-2^M
&=-\sum_{h=1}^M2^{M-h}P_{J_h},\\
2^M\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
&=\sum_{h=1}^M2^{M-h}\mathcal W_\omega(J_h).
\end{aligned}
\tag{CBR-R3.10}
```

If $q_r=[X^{u-r}]Q_L^\partial$ for $1\le r<u$, summation by parts gives

```math
2^M\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=-\sum_{r=1}^{u-1}q_rV_\omega(r).
\tag{CBR-R3.11}
```

Put $\delta=D/2^n$, $\alpha=2^{1/u}$, and
$\nu=2^{n/u}/3$.  The mechanical weights obey

```math
\alpha^{r_t}\omega_t=3^{u-1}\nu^t,
\tag{CBR-R3.12}
```

so

```math
\frac{\omega_{\max}}{\omega_{\min}}<\frac2{1-\delta}.
\tag{CBR-R3.13}
```

Writing $M_{u,z}=\sum_t\omega_t$, one obtains

```math
\frac{1-\delta}{2u}
\sum_t(1-2^{-L_t})
\le
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{M_{u,z}}
\le
\frac2{(1-\delta)u}
\sum_t(1-2^{-L_t}),
\tag{CBR-R3.14}
```

and the exact boundary-perimeter consequence

```math
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{M_{u,z}}
\ge
\frac{1-\delta}{4u}
\left(2^{-M}\|Q_L^\partial\|_1-1\right).
\tag{CBR-R3.15}
```

Finally, the same layers have two exact boundary ledgers.  Define
$|\partial_gJ|$ as the number of residues $r$ for which
$\mathbf1_J(r+g)\ne\mathbf1_J(r)$, with residues taken modulo $u$.  If
$U(L)=\sum_t(L_{t+1}-L_t)_+$, then

```math
\sum_{h=1}^M|\partial_zJ_h|=2U(L)\le2z,
\tag{CBR-R3.16}
```

whereas $\sum_h|\partial_1J_h|=\sum_hp_h$.  With the unnormalized discrete
Fourier transform,

```math
|\partial_gJ|=
\frac1u\sum_{k=0}^{u-1}
4\sin^2\!\left(\frac{\pi kg}{u}\right)
|\widehat{\mathbf1_J}(k)|^2,
\qquad g\in\{1,z\}.
\tag{CBR-R3.17}
```

### Proof

A rise of $E^{(h)}$ forces $L_t=h-1$, $L_{t+1}=h$, and $a_t=1$, proving
layer legality.  A legal path reaching height $M$ visits every intermediate
height.  Its positive Knight support cannot be a suffix: a suffix beginning
at or before $z$ rises illegally at $t=0$, while a suffix beginning after
$z$ rises illegally from residue $a-z$.  Thus there are at least $M$
positive plateaus and at least two zero plateaus, proving (CBR-R3.3).

The scalar identity

```math
2^{M-H_r^{\mathrm K}}
=2^M-\sum_{h=1}^{H_r^{\mathrm K}}2^{M-h}
```

and linearity of $\partial_u$ give (CBR-R3.5).  At any boundary all active
layer impulses have the same sign, proving (CBR-R3.6)--(CBR-R3.8).
The identity $1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ gives the Green formulas.
Equation (CBR-R3.12) follows directly from
$r_t=tz-u\lfloor tz/u\rfloor$; its geometric progression gives the weight
bounds.  Temporal entries and exits balance on each cyclic layer, while
every positive bridge increment is one and occurs only at one of the $z$
mechanical rises, proving (CBR-R3.16).  Parseval proves (CBR-R3.17).
$\square$

## CBR-R4 — Positive Representative And Full-Support Repayment

**Status: Proved under the CBR-R2 row hypotheses; the orbit statements assume
integer admissibility, and full support additionally assumes least period.**

Define the positive dense representative

```math
\mathcal V_L(X)
=\sum_{r=0}^{u-1}d_r(L)X^{u-1-r}.
\tag{CBR-R4.1}
```

With $f=X^u-2$, CBR-R2.14 gives

```math
Q_L^\partial=(X-1)\mathcal V_L-2^M f.
\tag{CBR-R4.2}
```

Therefore

```math
Q_L^\partial(\gamma)\equiv0\pmod D
\quad\Longleftrightarrow\quad
\mathcal V_L(\gamma)\equiv0\pmod D.
\tag{CBR-R4.3}
```

For every prime $p$,

```math
\gcd(\overline{Q_L^\partial},\overline f)
=\gcd(\overline{\mathcal V_L},\overline f)
\quad\text{in }\mathbb F_p[X],
\tag{CBR-R4.4}
```

and

```math
\operatorname{Res}(Q_L^\partial,f)
=\pm\operatorname{Res}(\mathcal V_L,f).
\tag{CBR-R4.5}
```

Assume $L$ is integer admissible and put $h=2X^z-3$.  The RBN-R7 quotient
$B_{\mathcal V_L}$ is coefficientwise positive and primitive.  If

```math
B_{\mathcal V_L}(X)=\sum_{s=0}^{u-1}g_sX^s,
\qquad
\eta_t=g_{u-1-r_t},
```

then

```math
2^{1+a_t}\eta_{t+1}-3\eta_t=2^{M-L_t},
\tag{CBR-R4.6}
```

and its exact valuation profile is

```math
v_2(\eta_t)=M-L_t.
\tag{CBR-R4.7}
```

Thus

```math
x_t=\frac{\eta_t}{2^{M-L_t}}
```

is a positive odd integer and satisfies

```math
2^{\gamma_t+1}x_{t+1}-3x_t=1,
\qquad
\gamma_t=a_t+L_t-L_{t+1}.
\tag{CBR-R4.8}
```

It is exactly the odd-phase integer orbit represented by the bridge.

The boundary repayment quotient satisfies, in
$\mathbb Z[X]/(X^u-2)$,

```math
B_{Q_L^\partial}=(X-1)B_{\mathcal V_L}.
\tag{CBR-R4.9}
```

Equivalently, if

```math
U_r=2^{M-H_r^{\mathrm K}}x_{\pi(r)},
```

then

```math
B_{Q_L^\partial}=\partial_uU.
\tag{CBR-R4.10}
```

If the admissible word is written with its least period, then

```math
\#\operatorname{supp}B_{Q_L^\partial}=u.
\tag{CBR-R4.11}
```

The exact resultant quotient may be computed from either positive response:

```math
\operatorname{Res}(Q_L^\partial,f)
=\pm D\operatorname{Res}(B_{Q_L^\partial},f)
=\pm D\operatorname{Res}(B_{\mathcal V_L},f),
\tag{CBR-R4.12}
```

and the two response polynomials have the same common factor with $f$ over
every residue field.

### Proof

Since $X-1$ is a unit modulo both $f$ and $D$ at the Knight unit,
(CBR-R4.2) proves (CBR-R4.3)--(CBR-R4.5).  RBN-R7 gives

```math
DB_{\mathcal V_L}=[\mathcal V_LW_2]_{X^u=2}.
```

Both factors on the right have positive coefficients and reduction modulo
$X^u-2$ introduces only positive powers of two, so the quotient is strictly
positive.  Its content is one because $hB_{\mathcal V_L}=\mathcal V_L$ in
the quotient ring and $\mathcal V_L$ has a coefficient equal to one.

Coefficient comparison gives (CBR-R4.6).  At a maximum-height phase the
right side is odd, so the corresponding $\eta_t$ is odd.  Backward induction
using legality shows that in

```math
3\eta_t=2^{1+a_t}\eta_{t+1}-2^{M-L_t}
```

the first term has valuation at least $M-L_t+1$, proving (CBR-R4.7).
Division gives the orbit recurrence.  Equation (CBR-R4.9) follows from
CBR-R4.2 and uniqueness in RBN-R7.

An internal coefficient of $\partial_uU$ can vanish only if two scaled odd
coordinates have equal $2$-adic valuation and equal odd part.  This would
repeat an odd cycle coordinate and contradict least period.  Its constant
coefficient cannot vanish because its two terms have different $2$-adic
valuations.  This proves full support.  Multiplicativity of resultants and
$\operatorname{Res}(X-1,f)=\pm1$ prove (CBR-R4.12). $\square$

## CBR-R5 — All-Gap Packing And Plateau-Rank Obstruction

**Status: Proved for least-period integer-admissible legal bridges under the
CBR-R2 row hypotheses.**

Write the boundary and its repayment quotient in Knight order as

```math
q_t=[X^{r_t}]Q_L^\partial,
\qquad
\beta_t=[X^{r_t}]B_{Q_L^\partial}.
```

They satisfy

```math
q_{t+1}=2^{1+a_t}\beta_t-3\beta_{t+1}.
\tag{CBR-R5.1}
```

If $q_{t+1}=\cdots=q_{t+\ell}=0$, then

```math
3^\ell\mid\beta_t,
\qquad
|\beta_t|\ge3^\ell.
\tag{CBR-R5.2}
```

Let the $K=K(L)$ nonzero source positions divide the Knight cycle into
blocks of lengths $m_1,\ldots,m_K$, where $m_i\ge1$ and
$\sum_im_i=u$.  For every real $p\ge1$,

```math
\|B_{Q_L^\partial}\|_p^p
\ge
\sum_{i=1}^K\frac{3^{pm_i}-1}{3^p-1}
\ge
\frac{K}{3^p-1}\left(3^{pu/K}-1\right).
\tag{CBR-R5.3}
```

In particular,

```math
\|B_{Q_L^\partial}\|_1
\ge\frac K2(3^{u/K}-1),
\qquad
\|B_{Q_L^\partial}\|_2^2
\ge\frac K8(9^{u/K}-1).
\tag{CBR-R5.4}
```

Put $H_Q=\|Q_L^\partial\|_\infty$.  With $\delta=D/2^n$, every such bridge
obeys

```math
3^{\lceil u/K\rceil-1}
<\frac{2}{3\delta}\|Q_L^\partial\|_1
\le\frac{2KH_Q}{3\delta}.
\tag{CBR-R5.4a}
```

The CBR-R3 envelope gives the further necessary inequality

```math
3^{\lceil u/K\rceil-1}
<\frac{2}{3\delta}\left((K+1)2^M-K\right)
\le
\frac{2}{3\delta}\left((K+1)2^{K-2}-K\right).
\tag{CBR-R5.5}
```

Consequently, on any row family for which

```math
\log(1/\delta)=o(\sqrt u),
```

least-period admissibility requires

```math
K(L)\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt u.
\tag{CBR-R5.6}
```

### Proof

Iterating (CBR-R5.1) across a zero block gives

```math
3^\ell\beta_{t+\ell}
=2^{\ell+\sum_{j=0}^{\ell-1}a_{t+j}}\beta_t.
```

CBR-R4.11 makes both endpoint coefficients nonzero, proving (CBR-R5.2).
Along a block of length $m_i$, the successive divisibility lower bounds are
$3^{m_i-1},\ldots,3,1$.  Summation and convexity prove
(CBR-R5.3)--(CBR-R5.4).

RBN-R7's Green inverse and $\max_t\omega_t<2^n/3$ give

```math
D\|B_{Q_L^\partial}\|_\infty
<\frac{2^{n+1}}3\|Q_L^\partial\|_1.
```

The longest source block has length at least $\lceil u/K\rceil$.  Combining
this fact and CBR-R5.2 with the Green bound proves (CBR-R5.4a), while
CBR-R3.7 then gives (CBR-R5.5).  Taking logarithms and using $M\le K-2$
proves (CBR-R5.6). $\square$

## CBR-R6 — Constant-Coefficient Repayment Energy

**Status: Proved for every integer-admissible canonical boundary polynomial
under the CBR-R2 row hypotheses.**

Retain $q_t$ and $\beta_t$ from CBR-R5, and put

```math
\alpha=2^{1/u},
\qquad
\mathfrak a=2^{n/u},
\qquad
\bar q_t=\alpha^{r_t}q_t,
\qquad
\bar\beta_t=\alpha^{r_t}\beta_t.
```

Then the floor fluctuations disappear:

```math
\bar q_{t+1}=\mathfrak a\bar\beta_t-3\bar\beta_{t+1}.
\tag{CBR-R6.1}
```

On every source-free arc, $\bar\beta_{t+j}=(\mathfrak a/3)^j\bar\beta_t$.
The Fourier eigenvalues are, up to phase,

```math
\lambda_k=\mathfrak a-3e^{2\pi ik/u},
\qquad
|\lambda_k|^2
=(\mathfrak a-3)^2
+12\mathfrak a\sin^2\!\left(\frac{\pi k}{u}\right).
\tag{CBR-R6.2}
```

The exact energy and boundary-work identities are

```math
\sum_t\bar q_t^2
=(\mathfrak a-3)^2\sum_t\bar\beta_t^2
+3\mathfrak a\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2,
\tag{CBR-R6.3}
```

and

```math
\sum_t\bar q_{t+1}\bar\beta_t
=(\mathfrak a-3)\sum_t\bar\beta_t^2
+\frac32\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2.
\tag{CBR-R6.4}
```

Since $\bar q$ has exactly $K(L)$ nonzero terms, at least one boundary
satisfies

```math
\bar q_{t+1}\bar\beta_t
\ge\frac1{K(L)}
\left[
(\mathfrak a-3)\|\bar\beta\|_2^2
+\frac32\|\nabla\bar\beta\|_2^2
\right].
\tag{CBR-R6.5}
```

### Proof

The identity
$\alpha^{r_{t+1}}2^{1+a_t}=2^{n/u}\alpha^{r_t}$ converts CBR-R5.1 into
(CBR-R6.1).  Fourier diagonalization gives (CBR-R6.2)--(CBR-R6.3).
Multiplying (CBR-R6.1) by $\bar\beta_t$, summing cyclically, and using

```math
\sum_t\bar\beta_t
(\bar\beta_t-\bar\beta_{t+1})
=\frac12\sum_t(\bar\beta_{t+1}-\bar\beta_t)^2
```

proves (CBR-R6.4).  The left side is supported on the $K(L)$ source
boundaries, so one term is at least its average. $\square$

## CBR-R7 — Low-Height Positive Repayment And Octave Ordering

**Status: Proved for least-period integer-admissible legal bridges under the
CBR-R2 row hypotheses.**

Every sign change in the Knight-ordered coefficient sequence of
$B_{Q_L^\partial}$ occurs at a boundary coefficient satisfying

```math
|q_t|\ge5.
\tag{CBR-R7.1}
```

If at most one coefficient of $Q_L^\partial$ has magnitude at least five,
then

```math
B_{Q_L^\partial}>0
```

coefficientwise.  In particular,

```math
M(L)\le2
\quad\Longrightarrow\quad
B_{Q_L^\partial}>0.
\tag{CBR-R7.2}
```

For the scaled orbit vector from CBR-R4,

```math
U_r=2^{M-H_r^{\mathrm K}}x_{\pi(r)},
```

this is equivalent to the octave ordering

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
\tag{CBR-R7.3}
```

### Proof

Across a zero source, CBR-R5.1 forces adjacent repayment coefficients to
have the same sign.  At a sign change,

```math
|q_{t+1}|
=2^{1+a_t}|\beta_t|+3|\beta_{t+1}|
\ge5.
```

A nonzero cyclic sequence has an even number of sign changes, so at most one
large source forbids every sign change.  The common sign is positive because
$B_{Q_L^\partial}(1)=U_0>0$.  When $M\le2$, every internal boundary
coefficient has magnitude at most three; only the twisted constant
coefficient can have magnitude at least five.  Finally,
$B_{Q_L^\partial}=\partial_uU$ converts coefficientwise positivity exactly
into (CBR-R7.3). $\square$

## CBR-R8 — Unit-Free Row-Uniform Boundary Complexity

**Status: Proved for least-period integer-admissible legal bridges under the
CBR-R2 row hypotheses, using Gouillon's imported row estimate RBN-R9.3.  No
coefficientwise $3$-adic-unit hypothesis is required.**

Let

```math
K=K(L),
\qquad
M=M(L),
\qquad
H_Q=\|Q_L^\partial\|_\infty,
```

and put

```math
c=1+\frac2{\log3},
\qquad
C_G=7200(3.409+1.705)\log3<40{,}452.
```

Then every bridge in the stated domain obeys

```math
\boxed{
\left(\left\lceil\frac uK\right\rceil-1\right)\log3
<
C_G\max\{\log(cu)+3.1,1000\}
+\log\!\left(\frac{4KH_Q}{3}\right).}
\tag{CBR-R8.1}
```

It also obeys the bridge-height form

```math
\left(\left\lceil\frac uK\right\rceil-1\right)\log3
<
C_G\max\{\log(cu)+3.1,1000\}
+\log\!\left(
\frac43\bigl((K+1)2^M-K\bigr)
\right).
\tag{CBR-R8.2}
```

In particular,

```math
\left(\frac uK-1\right)\log3
<
C_G\max\{\log(cu)+3.1,1000\}
+M\log2+\log\!\left(\frac{4(K+1)}3\right).
\tag{CBR-R8.3}
```

Consequently, along every sequence in this domain with $u\to\infty$,

```math
\boxed{
\begin{aligned}
K(L)\bigl(\log H_Q+\log u\bigr)&=\Omega(u),\\
K(L)\bigl(M(L)+\log u\bigr)&=\Omega(u).
\end{aligned}}
\tag{CBR-R8.4}
```

The height-one specialization is

```math
M(L)=1
\quad\Longrightarrow\quad
K(L)=\Omega\!\left(\frac{u}{\log u}\right).
\tag{CBR-R8.5}
```

These conclusions apply to the canonical boundary regardless of whether its
nonzero coefficients are divisible by $3$.

### Proof

Put

```math
\Lambda=n\log2-u\log3>0,
\qquad
\delta=\frac D{2^n}=1-e^{-\Lambda}.
```

The CBR-R2 hypothesis $0<z<u$ places the row in the RBN-R9 strip
$z\le u$.  The row-only estimate RBN-R9.3 is independent of the circuit
coefficient hypothesis and gives

```math
\log\Lambda
\ge
-C_G\max\{\log(cu)+3.1,1000\}.
\tag{CBR-R8.6}
```

If $0<\Lambda\le1$, then $1-e^{-\Lambda}\ge\Lambda/2$; if
$\Lambda\ge1$, then $1-e^{-\Lambda}>1/2$.  Therefore

```math
\log\frac1\delta
\le
\log2+C_G\max\{\log(cu)+3.1,1000\}.
\tag{CBR-R8.7}
```

CBR-R5.4a gives

```math
3^{\lceil u/K\rceil-1}
<
\frac{2KH_Q}{3\delta},
```

so taking logarithms and applying (CBR-R8.7) proves (CBR-R8.1).
Similarly, CBR-R5.5 gives

```math
3^{\lceil u/K\rceil-1}
<
\frac{2}{3\delta}\bigl((K+1)2^M-K\bigr).
```

Taking logarithms and applying (CBR-R8.7) proves (CBR-R8.2).  Since

```math
\left\lceil\frac uK\right\rceil-1\ge\frac uK-1,
\qquad
(K+1)2^M-K\le(K+1)2^M,
```

(CBR-R8.3) follows.  Finally $K\le u$, so
$\log(K+1)=O(\log u)$, while the displayed maximum is $O(\log u)$ as
$u\to\infty$.  Equations (CBR-R8.1) and (CBR-R8.3) therefore give, for
suitable absolute constants,

```math
\frac uK
\ll\log H_Q+\log u,
\qquad
\frac uK
\ll M+\log u.
```

This proves (CBR-R8.4), and setting $M=1$ proves (CBR-R8.5). $\square$
