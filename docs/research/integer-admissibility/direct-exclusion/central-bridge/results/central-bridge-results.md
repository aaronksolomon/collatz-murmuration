# Central Bridge Results

Date: 2026-07-20

Status: canonical exact-results note

Standard: this file follows the
[`Research Results File Standard`](../../../../results-file-standard.md).  Top-level
`CBR-Rn` labels group one proof family; decimal `CBR-Rn.k` labels are stable
subresult or formula-part identifiers.  Independently reusable subresults are
given descriptive headings with explicit status, scope, and derivation;
supporting definitions and proof-local displays are left untagged.

This file will contain only proved deductions or exact finite
computer-assisted results from the first IA central-bridge work set.  Every
finite result must state its complete domain, arithmetic model, certificate or
raw artifact, reproducibility command, and boundary beyond which nothing is
claimed.

The governing strategy is
[`IA Directions 05`](../../../directions/ia-directions-05.md).  Current work
provenance and unpromoted observations belong in
[`central-bridge-work-02.md`](../work/central-bridge-work-02.md); its
[`predecessor`](../work/central-bridge-work.md) preserves Entries 1--19.  Raw
artifacts remain under `working_data/central_bridge/` and the earlier
`working_data/central_bridge_falsification/` set.

## Result Register

- [CBR-R1 — Singleton counterfamily to the universal loss bounds](#cbr-r1--singleton-counterfamily-to-the-universal-loss-bounds)
- [CBR-C1 — Exact maximum-root census through $n=22$](#cbr-c1--exact-maximum-root-census-through-n22)
- [CBR-C2 — Exact counterexamples to the universal span–pin target](#cbr-c2--exact-counterexamples-to-the-universal-spanpin-target)
- [CBR-R2 — Canonical boundary reconstruction and legality](#cbr-r2--canonical-boundary-reconstruction-and-legality)
- [CBR-R3 — Nested legal layers, coarea, and Green pairing](#cbr-r3--nested-legal-layers-coarea-and-green-pairing)
- [CBR-R4 — Positive representative and full-support repayment](#cbr-r4--positive-representative-and-full-support-repayment)
- [CBR-R5 — All-gap packing and plateau-rank obstruction](#cbr-r5--all-gap-packing-and-plateau-rank-obstruction)
- [CBR-R6 — Constant-coefficient repayment energy](#cbr-r6--constant-coefficient-repayment-energy)
- [CBR-R7 — Low-height positive quotient and strict factor-two ordering](#cbr-r7--low-height-positive-quotient-and-strict-factor-two-ordering)
- [CBR-R8 — Unit-free row-uniform boundary complexity](#cbr-r8--unit-free-row-uniform-boundary-complexity)
- [CBR-R9 — Low-height normal forms and exact span contraction](#cbr-r9--low-height-normal-forms-and-exact-span-contraction)
- [CBR-R10 — Knight-chord determinants and prime resonance](#cbr-r10--knight-chord-determinants-and-prime-resonance)
- [CBR-R11 — Rational chord blocks and all-chord octave discrepancy](#cbr-r11--rational-chord-blocks-and-all-chord-octave-discrepancy)
- [CBR-R12 — Rank-one span obstruction and partial-depth rigidity](#cbr-r12--rank-one-span-obstruction-and-partial-depth-rigidity)
- [CBR-R13 — Exact positive span-area identity and rearrangement bound](#cbr-r13--exact-positive-span-area-identity-and-rearrangement-bound)
- [CBR-R14 — CRT amplitude pins and neutral-segment restrictions](#cbr-r14--crt-amplitude-pins-and-neutral-segment-restrictions)
- [CBR-R15 — Exact chord order and low-cardinality coset criteria](#cbr-r15--exact-chord-order-and-low-cardinality-coset-criteria)
- [CBR-R16 — Exact pin-lift system and gap quantization](#cbr-r16--exact-pin-lift-system-and-gap-quantization)
  - [CBR-R16.1 — Adjacent CRT correction normal form](#cbr-r161--adjacent-crt-correction-normal-form)
  - [CBR-R16.2 — Exact self-similar pin-lift circuit](#cbr-r162--exact-self-similar-pin-lift-circuit)
  - [CBR-R16.3 — Exact pin-lift budget](#cbr-r163--exact-pin-lift-budget)
  - [CBR-R16.4 — First-lift gap quantization](#cbr-r164--first-lift-gap-quantization)
- [CBR-R17 — Defect-block propagation and bounded-window determination](#cbr-r17--defect-block-propagation-and-bounded-window-determination)
  - [CBR-R17.1 — Signed defect demand](#cbr-r171--signed-defect-demand)
  - [CBR-R17.2 — Primitive zero-defect block lift](#cbr-r172--primitive-zero-defect-block-lift)
  - [CBR-R17.3 — Signed one-lift exclusion](#cbr-r173--signed-one-lift-exclusion)
  - [CBR-R17.4 — Pin-perfect equivalence](#cbr-r174--pin-perfect-equivalence)
  - [CBR-R17.5 — Exact multi-window composition and CRT refinement](#cbr-r175--exact-multi-window-composition-and-crt-refinement)
  - [CBR-R17.6 — Bounded-window amplitude determination](#cbr-r176--bounded-window-amplitude-determination)
- [CBR-R18 — Low-height closest-row theorem](#cbr-r18--low-height-closest-row-theorem)
  - [CBR-R18.1 — Repayment-mass coordinate floor](#cbr-r181--repayment-mass-coordinate-floor)
  - [CBR-R18.2 — Height-one closest-row bound](#cbr-r182--height-one-closest-row-bound)
  - [CBR-R18.3 — Baseline span and divisibility cost](#cbr-r183--baseline-span-and-divisibility-cost)
  - [CBR-R18.4 — Three-level area–pin incidence](#cbr-r184--three-level-areapin-incidence)
  - [CBR-R18.5 — Low-height closest-row theorem](#cbr-r185--low-height-closest-row-theorem)
- [CBR-R19 — Closest-row grammar and span-locality bounds](#cbr-r19--closest-row-grammar-and-span-locality-bounds)
  - [CBR-R19.1 — Closest-row short mechanical grammar](#cbr-r191--closest-row-short-mechanical-grammar)
  - [CBR-R19.2 — Individual span and amplitude bounds](#cbr-r192--individual-span-and-amplitude-bounds)
  - [CBR-R19.3 — Nonconvergent closest-row locality](#cbr-r193--nonconvergent-closest-row-locality)
  - [CBR-R19.4 — All-row Gouillon span locality](#cbr-r194--all-row-gouillon-span-locality)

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
bridges are already excluded by constrained-$\rho$ CRF-R42--CRF-R45.  CBR-R1 does not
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

- [records CSV](../../../../../../working_data/central_bridge_falsification/cbf_n22_20260719_records.csv)
- [witnesses JSONL](../../../../../../working_data/central_bridge_falsification/cbf_n22_20260719_witnesses.jsonl)
- [metadata](../../../../../../working_data/central_bridge_falsification/cbf_n22_20260719_metadata.json)
- [run summary](../../../../../../working_data/central_bridge_falsification/cbf_n22_20260719_summary.md)
- [detached log](../../../../../../working_data/central_bridge_falsification/cbf_n22_20260719.log)

Reproduction:

```bash
screen -dmS ia_cbf_n22_20260719 /bin/zsh \
  working_data/central_bridge_falsification/run_cbf_n22_20260719.zsh
```

The probe uses exact integers for bridge construction, losses, polynomial
coefficients, modular evaluation, and repayment quotients.  Decimal ratios
are renderings of exact rational quantities.  Nothing is claimed for larger
rows or bridge populations outside the displayed domain.

## CBR-R2 — Canonical Boundary Reconstruction And Legality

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

The CRF-R50 criterion becomes the exact equivalence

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
This proves unimodularity.  Evaluation at $X=1$ gives $Q(1)=v_0$, and
coefficient partial sums give
$v_r=v_0+\sum_{i=1}^rq_i$, proving (CBR-R2.5).  Applied to a candidate
boundary, these formulas recover $d_r=2^{M-H_r}$.  Conditions 1--3 say
precisely that $H_0=0$, $H_r\in\mathbb Z_{\ge0}$, and $\max H=M$.
Condition 4 is equivalent to
$H_{r_{t+1}}\le H_{r_t}+a_t$, hence to bridge legality after undoing the
Knight permutation.

For the dyadic profile,

```math
\mathcal R_{\mathbf d}(\gamma)
=2^M\gamma^{u-1}\mathcal P_L(\gamma).
```

Therefore (CBR-R2.14) gives the exact modular identity

```math
Q_L^\partial(\gamma)
\equiv
2^M\gamma^u(1-\gamma^{-1})\mathcal P_L(\gamma)
\pmod D.
```

CRF-R50 proves that every factor outside $\mathcal P_L(\gamma)$ is a unit.
This proves (CBR-R2.4).  Collecting the endpoint tokens of CRF-R50 by maximal
plateau gives (CBR-R2.3).

Adjacent maximal plateaux have distinct dyadic values.  Every internal
plateau transition therefore contributes one nonzero coefficient, and the
closing coefficient is

```math
q_0=2^{M+1}-2^{M-H_{u-1}^{\mathrm K}}>0.
```

Thus the support has size $K(L)$.  Telescoping gives
$Q_L^\partial(1)=d_0=2^M$, while $0\le H_{u-1}^{\mathrm K}\le M$ gives the
constant-coefficient bounds in (CBR-R2.7).

At an internal transition of magnitude
$e_r=|H_r^{\mathrm K}-H_{r-1}^{\mathrm K}|$,

```math
|q_r|
=2^{M-\max(H_r^{\mathrm K},H_{r-1}^{\mathrm K})}(2^{e_r}-1).
```

This proves (CBR-R2.8)--(CBR-R2.9).  The displayed formula for $q_0$ factors
as

```math
q_0
=2^{M-H_{u-1}^{\mathrm K}}
\left(2^{H_{u-1}^{\mathrm K}+1}-1\right),
```

proving (CBR-R2.10) and identifying the effective closing jump as
$e_0=H_{u-1}^{\mathrm K}+1$.  For odd $p$, the order criterion and the
lifting-the-exponent formula applied to $2^{e_r}-1$ prove
(CBR-R2.11)--(CBR-R2.12), including the closing coefficient.

An internal coefficient is odd exactly when its transition crosses an
endpoint of $J_M$.  The same holds at cyclic closure because $H_0=0<M$ and
$q_0$ is odd exactly when $H_{u-1}^{\mathrm K}=M$.  Hence the odd
coefficients are exactly the endpoints of $J_M$.  Since $L\ne0$, this set is
nonempty and has at least two endpoints, proving (CBR-R2.13).

Finally, a coefficient is not divisible by $3$ exactly when its effective
jump is odd.  Modulo $2$, the sum of the internal jump magnitudes equals the
sum of the signed internal jumps, namely $H_{u-1}^{\mathrm K}$; adding the
closing jump $H_{u-1}^{\mathrm K}+1$ gives $1$.  Thus the number of
coefficients not divisible by $3$ is odd. $\square$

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

so it is exactly a CRF-R51 one-cap support.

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

Put $\delta=D/2^n$ and $\alpha=2^{1/u}$.  The mechanical weights obey

```math
\alpha^{r_t}\omega_t
=3^{u-1}\Lambda_{n,u}^{t/u},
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
height, so the layer inclusions are strict.

The positive Knight support cannot be a suffix $[a,u-1]$.  If $a\le z$, the
temporal edge $0\mapsto z$ is an illegal zero-phase rise; if $a>z$, the edge
$a-z\mapsto a$ is one.  Thus there are at least $M$ positive plateaux and at
least two zero plateaux, proving (CBR-R3.3).  Every linear component of $J_h$
has two cyclic threshold boundaries, each at a Knight plateau boundary, so it
has at most $\lfloor K/2\rfloor$ components.

If $J_h=[a,b]$, then $a\ge1$ because $H_0^{\mathrm K}=0$.  Knight translation
is $r\mapsto r+z\pmod u$, and a rise is legal only when the translation wraps,
so every entry residue lies in $\{1,\ldots,z-1\}$.  If $a\ge z$, the edge
$a-z\mapsto a$ enters without wrapping.  If $a<z\le b$, the edge
$0\mapsto z$ does the same.  Both are impossible, proving (CBR-R3.4).

The scalar identity

```math
2^{M-H_r^{\mathrm K}}
=2^M-\sum_{h=1}^{H_r^{\mathrm K}}2^{M-h}
```

and linearity of $\partial_u$ give (CBR-R3.5).  At any boundary all active
layer impulses have the same sign; at the constant coefficient they also have
the sign of $2^M$.  Hence there is no cancellation.  Each nonempty layer has
$2\le p_h\le K$, which gives (CBR-R3.6)--(CBR-R3.7).  Applying scalar coarea
to every internal transition and to the closing transition from
$H_{u-1}^{\mathrm K}$ to $H_0^{\mathrm K}=0$ gives (CBR-R3.8).

The identity $1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ gives
(CBR-R3.9)--(CBR-R3.10).  For $e=\mathbf1_J$, $e_0=0$, and
$V_\omega(r)=\sum_{s=r}^{u-1}\varpi_s$, finite summation by parts gives

```math
\mathcal W_\omega(J)
=\sum_{r=1}^{u-1}(e_r-e_{r-1})V_\omega(r).
```

The internal coefficients in (CBR-R3.10) are the negatives of the weighted
layer differences.  Summing the displayed identity over $h$ proves
(CBR-R3.11).

Equation (CBR-R3.12) follows from
$r_t=tz-u\lfloor tz/u\rfloor$.  Since
$1\le\alpha^{r_t}<2$ and
$\Lambda_{n,u}=(1-\delta)^{-1}$, it gives
(CBR-R3.13).  Bounding a positive weighted average by its smallest and
largest weights proves (CBR-R3.14).  Moreover,

```math
2^{-M}\|Q_L^\partial\|_1-1
=\sum_{h=1}^M2^{-h}p_h,
\qquad
p_h\le2|J_h|.
```

Combine these identities with the lower bound in (CBR-R3.14) to obtain
(CBR-R3.15).

Knight shift by $z$ is temporal shift by one phase.  Entries and exits balance
on each cyclic layer, while every positive bridge increment equals one and
occurs at one of the $z$ mechanical rises.  This proves (CBR-R3.16).
Applying Parseval to
$\mathbf1_J(\cdot+g)-\mathbf1_J$ proves (CBR-R3.17). $\square$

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

The factor $\gamma-1$ is a unit modulo $D$, so evaluation of (CBR-R4.2) at
$\gamma$ proves (CBR-R4.3).  Independently, $X-1$ is a unit in
$\mathbb Z[X]/(f)$ because

```math
(X-1)(1+X+\cdots+X^{u-1})=X^u-1\equiv1\pmod f.
```

Reduction over $\mathbb F_p$ proves (CBR-R4.4), and
$\operatorname{Res}(X-1,f)=\pm1$ proves (CBR-R4.5).

Under admissibility, RBN-R7 gives

```math
DB_{\mathcal V_L}=[\mathcal V_LW_2]_{X^u=2}.
```

The polynomial $\mathcal V_L$ has every degree below $u$ with a positive
coefficient.  The polynomial $W_2$ has positive coefficients, and reduction
by $X^u=2$ introduces only positive factors.  Hence every coefficient of the
reduced product, and therefore of $B_{\mathcal V_L}$, is positive.  If an
integer divided every coefficient of $B_{\mathcal V_L}$, it would divide
every coefficient of $hB_{\mathcal V_L}=\mathcal V_L$ in the quotient ring.
Since $\mathcal V_L$ has a coefficient $d_r=1$ at maximum height, its content
is one.

Coefficient comparison in $hB_{\mathcal V_L}=\mathcal V_L$ gives
(CBR-R4.6); the factor $2^{1+a_t}$ records whether multiplication by $X^z$
wraps once modulo $X^u=2$.  At a maximum-height phase the right side is odd,
so the corresponding $\eta_t$ is odd.  Suppose now that
$v_2(\eta_{t+1})=M-L_{t+1}$.  Legality gives
$L_{t+1}\le L_t+a_t$, hence the first term in

```math
3\eta_t=2^{1+a_t}\eta_{t+1}-2^{M-L_t}
```

has valuation at least $M-L_t+1$.  The second has valuation exactly
$M-L_t$, so $v_2(\eta_t)=M-L_t$.  Starting at a maximum-height phase and
proceeding backward once around the cycle proves (CBR-R4.7).  Division gives
(CBR-R4.8); uniqueness of the rational orbit with the prescribed word
identifies it with the bridge orbit.

Equation (CBR-R4.2), the identity
$\mathcal V_L=hB_{\mathcal V_L}$ in the quotient ring, and uniqueness in
RBN-R7 give (CBR-R4.9).  The coefficient correspondence
$U_r=g_{u-1-r}$ and CBR-R2.14 give (CBR-R4.10).

If an internal coefficient of $\partial_uU$ vanished, then
$U_r=U_{r-1}$.  Since
$v_2(U_r)=M-H_r^{\mathrm K}$ and the remaining odd part is
$x_{\pi(r)}$, equality would force both heights and both odd orbit
coordinates to agree.  Distinct odd phases of a least-period deterministic
cycle cannot repeat, so every internal coefficient is nonzero.  The constant
coefficient is $2U_0-U_{u-1}$; its two terms have valuations $M+1$ and
$M-H_{u-1}^{\mathrm K}\le M$, so it is nonzero.  This proves (CBR-R4.11).
Finally, multiplicativity of resultants, RBN-R7.7, and
$\operatorname{Res}(X-1,f)=\pm1$ prove (CBR-R4.12); the same unit factor
proves the common-factor statement. $\square$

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

Consequently, let $(n_j,u_j,L_j)_{j\ge1}$ be any sequence satisfying the
CBR-R5 hypotheses, with

```math
u_j\longrightarrow\infty.
```

Put

```math
D_j=2^{n_j}-3^{u_j},
\qquad
\delta_j=\frac{D_j}{2^{n_j}},
\qquad
K_j=K(L_j).
```

If

```math
\log(1/\delta_j)=o(\sqrt{u_j}),
```

then

```math
K_j\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt{u_j}.
\tag{CBR-R5.6}
```

If, in addition, every $L_j$ encodes a hypothetical nontrivial positive
integer cycle, Laurent's Corollary 2 with $m=10$ and $C_2(10)=25.2$ gives

```math
\log(1/\delta_j)
=O((\log u_j)^2)
=o(\sqrt{u_j}),
```

and hence

```math
K_j\ge
\left(\sqrt{\log_2 3}-o(1)\right)\sqrt{u_j}.
\tag{CBR-R5.7}
```

The externally dependent cycle-sequence corollary (CBR-R5.7) is separate from
the internal finite results (CBR-R5.1)--(CBR-R5.5) and the conditional
asymptotic result (CBR-R5.6).

### Proof

Coefficient comparison in
$Q_L^\partial=(2X^z-3)B_{Q_L^\partial}$ modulo $X^u-2$ gives
(CBR-R5.1).  Iterating it across
$q_{t+1}=\cdots=q_{t+\ell}=0$ gives

```math
3^\ell\beta_{t+\ell}
=2^{\ell+\sum_{j=0}^{\ell-1}a_{t+j}}\beta_t.
```

The powers of $2$ and $3$ are coprime, so $3^\ell\mid\beta_t$.
CBR-R4.11 makes $\beta_t$ nonzero, proving (CBR-R5.2).

List the cyclic source positions as $s_1,\ldots,s_K$, with
$s_{K+1}=s_1+u$, and put $m_i=s_{i+1}-s_i$.  The $i$th repayment block is

```math
\beta_{s_i},\beta_{s_i+1},\ldots,\beta_{s_{i+1}-1},
```

with indices reduced modulo $u$.  Applying (CBR-R5.2) to each terminal
subblock gives

```math
3^{m_i-1-j}\mid\beta_{s_i+j}\ne0
\qquad(0\le j<m_i).
```

Therefore

```math
\sum_{j=0}^{m_i-1}|\beta_{s_i+j}|^p
\ge
\sum_{j=0}^{m_i-1}3^{pj}
=\frac{3^{pm_i}-1}{3^p-1}.
```

The blocks partition the Knight cycle.  Summation and convexity of
$x\mapsto3^{px}$, using $\sum_i m_i=u$, prove
(CBR-R5.3)--(CBR-R5.4).

RBN-R7's Green inverse gives
$DB_{Q_L^\partial}=[Q_L^\partial W_2]_{X^u=2}$.  A monomial product wraps at
most once, and the reduced coefficients of $W_2$ satisfy
$\max_t\omega_t<2^n/3$.  Hence

```math
D\|B_{Q_L^\partial}\|_\infty
<\frac{2^{n+1}}3\|Q_L^\partial\|_1.
```

The longest source block has length at least $\lceil u/K\rceil$, so its
first repayment coefficient and (CBR-R5.2) give

```math
3^{\lceil u/K\rceil-1}
\le\|B_{Q_L^\partial}\|_\infty
<\frac{2}{3\delta}\|Q_L^\partial\|_1.
```

The bound $\|Q_L^\partial\|_1\le KH_Q$ proves (CBR-R5.4a), and CBR-R3.7
proves (CBR-R5.5).

For the asymptotic statement, apply (CBR-R5.5) to the $j$th triple, take
logarithms, and use $M_j\le K_j-2$ to obtain

```math
u_j\log3
<K_j^2\log2
+K_j\log(1/\delta_j)
+O(K_j\log K_j+K_j).
```

On indices for which
$K_j\ge2\sqrt{\log_2 3}\sqrt{u_j}$, (CBR-R5.6) is immediate. Along the
complementary subsequence $K_j=O(\sqrt{u_j})$; the sequence hypothesis makes
the second term $o(u_j)$, and $K_j\log K_j=o(u_j)$. Thus
$K_j^2\log2\ge u_j\log3-o(u_j)$, which is (CBR-R5.6). $\square$

For (CBR-R5.7), put $\mathcal L_j=n_j\log2-u_j\log3>0$. Laurent's specialized
bound gives

```math
\log\mathcal L_j
\ge
-25.2\log3
\left[\max\{\log(cu_j)+0.38,10\}\right]^2,
\qquad
c=1+\frac2{\log3}.
```

Since $\delta_j=1-e^{-\mathcal L_j}$, one has
$\delta_j\ge\mathcal L_j/2$ for $0<\mathcal L_j\le1$ and
$\delta_j>1/2$ for $\mathcal L_j>1$. Therefore
$\log(1/\delta_j)=O((\log u_j)^2)=o(\sqrt{u_j})$, and (CBR-R5.6) applies.
$\square$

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

## CBR-R7 — Low-Height Positive Quotient And Strict Factor-Two Ordering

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

this is equivalent to the strict factor-two ordering

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
\tag{CBR-R7.3}
```

### Proof

CBR-R4.11 makes every repayment coefficient nonzero.  Across a zero source,
CBR-R5.1 gives
$2^{1+a_t}\beta_t=3\beta_{t+1}$, so adjacent coefficients have the same
sign.  If $\beta_t$ and $\beta_{t+1}$ have opposite signs, then

```math
|q_{t+1}|
=2^{1+a_t}|\beta_t|+3|\beta_{t+1}|
\ge5.
```

Each sign-changing edge therefore uses a distinct source coefficient of
magnitude at least five.  A zero-free cyclic sequence has an even number of
sign changes.  If at most one such source exists, there are none and every
$\beta_t$ has one common sign.  Since

```math
B_{Q_L^\partial}(1)=U_0=2^Mx_0>0,
```

that sign is positive.

When $M\le2$, CBR-R2.8 gives every internal boundary coefficient magnitude
at most three.  The only remaining coefficient is

```math
q_0=2^{M+1}-2^{M-H_{u-1}^{\mathrm K}},
```

so it is the only possible coefficient of magnitude at least five.  This
proves (CBR-R7.2).

Finally, $B_{Q_L^\partial}=\partial_uU$ gives

```math
[X^{u-r}]B_{Q_L^\partial}=U_r-U_{r-1}
\quad(1\le r<u),
\qquad
[X^0]B_{Q_L^\partial}=2U_0-U_{u-1}.
```

All coefficients are positive exactly when
$U_0<U_1<\cdots<U_{u-1}<2U_0$, proving (CBR-R7.3). $\square$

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
\mathcal L=n\log2-u\log3>0,
\qquad
\delta=\frac D{2^n}=1-e^{-\mathcal L}.
```

The CBR-R2 hypothesis $0<z<u$ places the row in the RBN-R9 strip
$z\le u$.  The row-only estimate RBN-R9.3 is independent of the circuit
coefficient hypothesis and gives

```math
\log\mathcal L
\ge
-C_G\max\{\log(cu)+3.1,1000\}.
\tag{CBR-R8.6}
```

If $0<\mathcal L\le1$, then $1-e^{-\mathcal L}\ge\mathcal L/2$; if
$\mathcal L\ge1$, then $1-e^{-\mathcal L}>1/2$.  Therefore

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

## CBR-R9 — Low-Height Normal Forms And Exact Span Contraction

**Status: Proved under the displayed CBR-R2 hypotheses.  The integral
contraction and signed closure additionally assume boundary admissibility;
positivity uses the least-period low-height hypotheses of CBR-R7.**

Let $L$ be a nonzero legal bridge and abbreviate
$H_r=H_r^{\mathrm K}(L)$ and $M=M(L)$.  If $M=1$, put

```math
J=\{r:H_r=1\}.
```

If $M=2$, put

```math
J_1=\{r:H_r\ge1\},
\qquad
J_2=\{r:H_r=2\}\subseteq J_1.
```

Then the canonical boundary has the exact low-height normal forms

```math
M=1:
\qquad
Q_L^\partial=2-\partial_u\mathbf1_J,
\tag{CBR-R9.1}
```

and

```math
M=2:
\qquad
Q_L^\partial
=4-2\partial_u\mathbf1_{J_1}-\partial_u\mathbf1_{J_2}.
\tag{CBR-R9.2}
```

For $M=1$, the constant coefficient is $2$ or $3$, every internal
nonzero coefficient is $1$ or $-1$, and the internal signs alternate across
the endpoints of the linear intervals of $J$.  For $M=2$, the constant
coefficient is $4$, $6$, or $7$, while every internal nonzero coefficient
belongs to $\{\pm1,\pm2,\pm3\}$.  In both cases the support size is $K(L)$
and the coefficient sum is $2^M$.

Now assume $Q_L^\partial$ is admissible and use the CBR-R5 Knight-order
coefficients

```math
q_t=[X^{r_t}]Q_L^\partial,
\qquad
\beta_t=[X^{r_t}]B_{Q_L^\partial}.
```

List the nonzero source positions cyclically as
$s_1,\ldots,s_K$, put $s_{K+1}=s_1+u$, and define

```math
m_i=s_{i+1}-s_i,
\qquad
\nu_i=\sum_{t=s_i}^{s_{i+1}-1}a_t,
\qquad
\alpha_i=m_i+\nu_i.
\tag{CBR-R9.3}
```

Thus

```math
\sum_i m_i=u,
\qquad
\sum_i\nu_i=z,
\qquad
\sum_i\alpha_i=n.
```

The source-free part of the $i$th span forces
$3^{m_i-1}\mid\beta_{s_i}$.  Define its primitive repayment amplitude by

```math
y_i=\frac{\beta_{s_i}}{3^{m_i-1}}.
```

Then the full integral repayment problem contracts exactly to the cyclic
rank-$K$ circuit

```math
2^{\alpha_i}y_i-3^{m_{i+1}}y_{i+1}=q_{s_{i+1}},
\qquad i\pmod K.
\tag{CBR-R9.4}
```

Conversely, an integral solution of (CBR-R9.4) reconstructs every
intermediate coefficient of $B_{Q_L^\partial}$ integrally and hence is
equivalent to the integral repayment problem for the declared source order.

The coefficient matrix $\mathcal C_{\mathrm{span}}(L)$ of (CBR-R9.4) is
cyclic bidiagonal, with diagonal entries $2^{\alpha_i}$ and cyclic
superdiagonal entries $-3^{m_{i+1}}$.  It satisfies

```math
\det\mathcal C_{\mathrm{span}}(L)
=2^{\sum_i\alpha_i}-3^{\sum_i m_i}
=2^n-3^u
=D,
\tag{CBR-R9.5}
```

and

```math
\operatorname{SNF}\mathcal C_{\mathrm{span}}(L)
=\operatorname{diag}(1,\ldots,1,D).
\tag{CBR-R9.6}
```

Every edge also has the exact mixed-radix pins

```math
y_i\equiv2^{-\alpha_i}q_{s_{i+1}}
\pmod{3^{m_{i+1}}},
\tag{CBR-R9.7}
```

```math
y_{i+1}\equiv
-3^{-m_{i+1}}q_{s_{i+1}}
\pmod{2^{\alpha_i}},
\tag{CBR-R9.8}
```

and

```math
\gcd(y_i,y_{i+1})\mid q_{s_{i+1}}.
\tag{CBR-R9.9}
```

If the admissible bridge has least period and $M\le2$, CBR-R7 makes every
$y_i$ positive.  Dividing (CBR-R9.4) by
$3^{m_{i+1}}y_{i+1}$ and multiplying cyclically gives the signed compressed
closure

```math
\frac{2^n}{3^u}
=\prod_{i=1}^K
\left(1+\frac{q_{s_i}}{3^{m_i}y_i}\right),
\tag{CBR-R9.10}
```

or, in the canonical row-excess notation,

```math
\varepsilon_{n,u}
=\sum_{i=1}^K
\log_2\left(1+\frac{q_{s_i}}{3^{m_i}y_i}\right).
\tag{CBR-R9.11}
```

### Proof

For $M=1$, the dyadic profile is
$d_r(L)=2-\mathbf1_J(r)$; for $M=2$, it is
$d_r(L)=4-2\mathbf1_{J_1}(r)-\mathbf1_{J_2}(r)$.  Apply the linear map
$\partial_u$ and CBR-R2.7--CBR-R2.8 to obtain the normal forms and coefficient
alphabets.

Iterating CBR-R5.1 from $s_i$ to $s_{i+1}$ gives

```math
2^{\alpha_i}\beta_{s_i}
-3^{m_i}\beta_{s_{i+1}}
=3^{m_i-1}q_{s_{i+1}}.
```

The first $m_i-1$ sources on the span vanish, so the same recurrence gives
$3^{m_i-1}\mid\beta_{s_i}$.  Substitution of the $y_i$ proves
(CBR-R9.4), and the zero-source recurrence reconstructs the omitted
coefficients, proving the converse.

The diagonal permutation in the determinant expansion contributes $2^n$;
the only other nonzero permutation is the cyclic one and contributes
$-3^u$.  A $(K-1)$-minor supported on diagonal entries is a power of two,
while one supported on cyclic off-diagonal entries is a power of three.
Their gcd is one, so the gcd of all $(K-1)$-minors is one.  The Smith
divisibility chain and determinant then prove (CBR-R9.6).  Reducing
(CBR-R9.4) modulo its two coprime prime-power coefficients proves
(CBR-R9.7)--(CBR-R9.9).  Finally CBR-R7 supplies positivity, while cyclic
multiplication telescopes all $y_i/y_{i+1}$ factors and proves
(CBR-R9.10)--(CBR-R9.11). $\square$

## CBR-R10 — Knight-Chord Determinants And Prime Resonance

**Status: Proved for every coprime positive-$D$ CBR row.**

For $1\le k<u$, let $j_k^{\mathrm{ch}}\in\{1,\ldots,u-1\}$ be defined by

```math
j_k^{\mathrm{ch}}z\equiv k\pmod u,
```

and put

```math
N_k^{\mathrm{ch}}
=\frac{nj_k^{\mathrm{ch}}-k}{u},
\qquad
D_k^{\mathrm{ch}}
=2^{N_k^{\mathrm{ch}}}-3^{j_k^{\mathrm{ch}}}.
\tag{CBR-R10.1}
```

At the Knight unit $\gamma$,

```math
2^{N_k^{\mathrm{ch}}}\gamma^k
\equiv3^{j_k^{\mathrm{ch}}}\pmod D,
\tag{CBR-R10.2}
```

so

```math
1-\gamma^k
\equiv
2^{-N_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}
\pmod D.
\tag{CBR-R10.3}
```

Consequently any endpoint chord with exponent separation $k$ has the exact
form

```math
\gamma^a-\gamma^{a+k}
\equiv
2^{-N_k^{\mathrm{ch}}}D_k^{\mathrm{ch}}\gamma^a
\pmod D.
\tag{CBR-R10.4}
```

The chord determinant obeys the prime-power resonance restriction

```math
\gcd(D,D_k^{\mathrm{ch}})
\mid
\gcd(2^k-1,3^k-1).
\tag{CBR-R10.5}
```

Thus every prime power shared by $D$ and a length-$k$ chord determinant
forces both $2^k\equiv1$ and $3^k\equiv1$ modulo that prime power.  In
particular,

```math
\gcd(D,D_1^{\mathrm{ch}})
=\gcd(D,D_2^{\mathrm{ch}})
=\gcd(D,D_3^{\mathrm{ch}})
=1,
```

and $\gcd(D,D_4^{\mathrm{ch}})\mid5$.

### Proof

The congruence defining $j_k^{\mathrm{ch}}$ makes
$N_k^{\mathrm{ch}}$ integral and gives
the exponent identity

```math
uN_k^{\mathrm{ch}}=nj_k^{\mathrm{ch}}-k.
```

Using $\gamma^u=2$ and $\gamma^n=3$ proves (CBR-R10.2), hence
(CBR-R10.3)--(CBR-R10.4).  If a prime power $p^e$ divides both $D$ and
$D_k^{\mathrm{ch}}$, then $p\nmid6$ because $\gcd(D,6)=1$, and modulo
$p^e$,

```math
2^n=3^u,
\qquad
2^{N_k^{\mathrm{ch}}}=3^{j_k^{\mathrm{ch}}}.
```

Raise the first equality to $j_k^{\mathrm{ch}}$ and the second to $u$ to
obtain $2^k=1$.  Raising them to $N_k^{\mathrm{ch}}$ and $n$ instead gives
$3^k=1$.  This holds at every common prime-power depth and proves
(CBR-R10.5). $\square$

## CBR-R11 — Rational Chord Blocks And All-Chord Octave Discrepancy

**Status: Proved for every legal CBR bridge whose rational boundary repayment
is coefficientwise positive.  No boundary-integrality assumption is needed;
the odd-integer orbit conclusion remains conditional on admissibility as in
CBR-R4.**

Let $Q=Q_L^\partial$ and define its always-existing rational repayment by

```math
B_Q^{\mathbb Q}
=\frac1D[QW_2]_{X^u=2}
\in\mathbb Q[X]/(X^u-2).
\tag{CBR-R11.1}
```

Assume its coefficients are positive, and let $U$ be the unique rational
inverse-boundary vector satisfying

```math
B_Q^{\mathbb Q}=\partial_uU.
```

Then

```math
U_0<U_1<\cdots<U_{u-1}<2U_0.
\tag{CBR-R11.2}
```

With $d_r=d_r(L)=2^{M-H_r^{\mathrm K}(L)}$, put

```math
x_{\pi(r)}=\frac{U_r}{d_r}.
\tag{CBR-R11.3}
```

These are positive rational odd-phase coordinates satisfying the exact
Collatz odd-step recurrence.  They are positive odd integers if the bridge is
integer admissible.

For $1\le k<u$, let $W_{r,k}$ be the physical block of
$j_k^{\mathrm{ch}}$ odd steps from phase $\pi(r)$ to phase
$\pi((r+k)\bmod u)$, and define the lifted endpoint

```math
\widetilde U_{r+k}
=2^{\lfloor(r+k)/u\rfloor}U_{(r+k)\bmod u}.
```

Then the exact chord-block identities are

```math
2^{N_k^{\mathrm{ch}}}\widetilde U_{r+k}
=3^{j_k^{\mathrm{ch}}}U_r
+d_r\rho(W_{r,k}),
\tag{CBR-R11.4}
```

and

```math
2^{N_k^{\mathrm{ch}}}
(\widetilde U_{r+k}-U_r)
=d_r\rho(W_{r,k})-D_k^{\mathrm{ch}}U_r.
\tag{CBR-R11.5}
```

Using the canonical partial closure budget gives

```math
\mathscr E(W_{r,k};x_{\pi(r)})
=\log_2\frac{\widetilde U_{r+k}}{U_r}
+\frac{j_k^{\mathrm{ch}}\varepsilon_{n,u}-k}{u}.
\tag{CBR-R11.6}
```

The block and its nonempty complement both have positive closure mass, so

```math
0<\mathscr E(W_{r,k};x_{\pi(r)})<\varepsilon_{n,u}.
```

Consequently every chord satisfies

```math
\left|
\log_2\frac{\widetilde U_{r+k}}{U_r}-\frac ku
\right|
<\varepsilon_{n,u}.
\tag{CBR-R11.7}
```

In particular,

```math
2^{k/u-\varepsilon_{n,u}}
<\frac{U_k}{U_0}
<2^{k/u+\varepsilon_{n,u}},
\tag{CBR-R11.8}
```

and, with

```math
\Delta_r=
\begin{cases}
U_{r+1}-U_r,&0\le r<u-1,\\
2U_0-U_{u-1},&r=u-1,
\end{cases}
```

one has

```math
\left|
\log_2\left(1+\frac{\Delta_r}{U_r}\right)-\frac1u
\right|
<\varepsilon_{n,u}.
\tag{CBR-R11.9}
```

For $k=1$, (CBR-R10.5) additionally gives
$\gcd(D,D_1^{\mathrm{ch}})=1$: the determinant governing an adjacent
increment or terminal octave slack is a unit at every prime divisor of the
full row denominator.

### Proof

RBN-R7.4 gives $Q=(2X^z-3)B_Q^{\mathbb Q}$ in
$\mathbb Q[X]/(X^u-2)$.  Put
$\mathcal R_U=\sum_{r=0}^{u-1}U_rX^{u-1-r}$.  CBR-R2.14 gives
$Q=(X-1)\mathcal V_L$ and
$B_Q^{\mathbb Q}=(X-1)\mathcal R_U$ in the same quotient ring.  Since
$X-1$ is a unit there, cancellation gives
$\mathcal V_L=(2X^z-3)\mathcal R_U$.  Coefficient comparison yields the
rational odd-step recurrence, while positivity of
$B_Q^{\mathbb Q}=\partial_uU$ is equivalent to (CBR-R11.2).  CBR-R4
supplies the stronger odd-integrality statement under admissibility.

The block $W_{r,k}$ contains $j_k^{\mathrm{ch}}$ odd steps.  Its mechanical
length contribution is $N_k^{\mathrm{ch}}$, and its bridge-height endpoint
correction cancels after substituting $x_{\pi(r)}=U_r/d_r$.  The exact branch
composition formula then gives (CBR-R11.4); subtraction and (CBR-R10.1) give
(CBR-R11.5).

Taking the base-two logarithm of (CBR-R11.4) divided by
$3^{j_k^{\mathrm{ch}}}U_r$ proves (CBR-R11.6), because

```math
N_k^{\mathrm{ch}}-j_k^{\mathrm{ch}}\lambda_3
=\frac{j_k^{\mathrm{ch}}\varepsilon_{n,u}-k}{u}.
```

The full positive rational orbit has total closure mass
$\varepsilon_{n,u}$.  The block and complement are proper and positive,
which proves their strict mass bounds.  Subtracting
$j_k^{\mathrm{ch}}\varepsilon_{n,u}/u\in(0,\varepsilon_{n,u})$ from those
bounds proves (CBR-R11.7), and its $r=0$ and $k=1$ specializations give
(CBR-R11.8)--(CBR-R11.9). $\square$

## CBR-R12 — Rank-One Span Obstruction And Partial-Depth Rigidity

**Status: Proved for every CBR-R9 contracted system; no boundary-admissibility
assumption is needed.**

Use the cyclic indexing

```math
a_i y_i-b_i y_{i+1}=q_i,
\qquad
a_i=2^{\alpha_i},
\qquad
b_i=3^{m_{i+1}},
\tag{CBR-R12.1}
```

where $q_i=q_{s_{i+1}}$ and indices are modulo $K$.  Let
$\mathcal C_{\mathrm{span}}(L)$ be the coefficient matrix and put

```math
\mathbf N^{\mathrm{span}}
=\operatorname{adj}(\mathcal C_{\mathrm{span}}(L))\mathbf q.
\tag{CBR-R12.2}
```

For every prime $p\mid D$,

```math
\operatorname{rank}_{\mathbb F_p}
\overline{\mathcal C_{\mathrm{span}}(L)}=K-1.
\tag{CBR-R12.3}
```

Its left and right kernels are one-dimensional, and every nonzero vector in
either kernel has no zero coordinate.

If $p^e\parallel D$ and

```math
d_p
=\min\left\{e,\min_i v_p(N_i^{\mathrm{span}})\right\},
\tag{CBR-R12.4}
```

then $d_p$ is the distinguished Knight depth of RBN-R7.6b, equivalently
$d_p=v_p(G_D)$.  Whenever $d_p<e$,

```math
\mathcal C_{\mathrm{span}}(L)
\frac{\mathbf N^{\mathrm{span}}}{p^{d_p}}
\equiv0\pmod p,
\tag{CBR-R12.5}
```

and

```math
v_p(N_i^{\mathrm{span}})=d_p
\qquad\text{for every }i.
\tag{CBR-R12.6}
```

Thus every partial-depth reduced circuit is homogeneous modulo $p$ and has
no zero reduced amplitude.

There is also a single explicit scalar obstruction.  Define

```math
\Theta_0^{\mathrm{span}}(\mathbf q)
=\sum_{j=0}^{K-1}
q_j
\left(\prod_{t=0}^{j-1}b_t\right)
\left(\prod_{t=j+1}^{K-1}a_t\right).
\tag{CBR-R12.7}
```

Then

```math
D y_0=\Theta_0^{\mathrm{span}}(\mathbf q),
\tag{CBR-R12.8}
```

and

```math
\mathcal C_{\mathrm{span}}(L)\mathbf y=\mathbf q
\text{ has an integral solution}
\iff
D\mid\Theta_0^{\mathrm{span}}(\mathbf q).
\tag{CBR-R12.9}
```

For $p^e\parallel D$,

```math
d_p
=\min\{e,v_p(\Theta_0^{\mathrm{span}}(\mathbf q))\}.
\tag{CBR-R12.10}
```

### Proof

CBR-R9.6 gives Smith form $\operatorname{diag}(1,\ldots,1,D)$, proving
(CBR-R12.3) and the one-dimensional kernel statements.  A right-kernel
vector satisfies

```math
v_{i+1}=a_i b_i^{-1}v_i\pmod p,
```

and the analogous left-kernel recurrence also has unit coefficients because
$p\nmid6$.  Hence a nonzero kernel vector cannot have a zero coordinate.

The adjugate identity gives
$\mathcal C_{\mathrm{span}}\mathbf N^{\mathrm{span}}=D\mathbf q$.
After division by $p^{d_p}$, reduction modulo $p$ proves (CBR-R12.5).
When $d_p<e$, minimality makes the reduced vector nonzero; the kernel result
then proves (CBR-R12.6).  Reconstructing the full repayment numerator from
the contracted one uses only powers of two and three, which are units at
$p\mid D$.  RBN-R7.6b therefore identifies (CBR-R12.4) with the canonical
distinguished depth and with $v_p(G_D)$.

Eliminating $y_1,\ldots,y_{K-1}$ in (CBR-R12.1) gives
(CBR-R12.7)--(CBR-R12.8).  If $D$ divides the right side, then $D\mid
N_0^{\mathrm{span}}$.  The equations
$a_iN_i^{\mathrm{span}}-b_iN_{i+1}^{\mathrm{span}}=Dq_i$ and
$\gcd(b_i,D)=1$ propagate divisibility around the circuit.  Thus every
coordinate of $\mathbf N^{\mathrm{span}}/D$ is integral, proving
(CBR-R12.9).  The same propagation at each capped prime-power depth proves
(CBR-R12.10). $\square$

## CBR-R13 — Exact Positive Span-Area Identity And Rearrangement Bound

**Status: The identities are proved whenever the rational repayment is
coefficientwise positive.  The integral lower bounds additionally assume a
positive integral repayment, as forced by least-period admissibility when
$M\le2$.**

Put

```math
\alpha=2^{1/u},
\qquad
\Lambda_{n,u}^{1/u}
=\frac{2^{n/u}}3=2^{\varepsilon_{n,u}/u}>1,
\qquad
\sigma_i=r_{s_i}.
\tag{CBR-R13.1}
```

For the rational repayment, set
$y_i=\beta_{s_i}/3^{m_i-1}\in\mathbb Q_{>0}$; under boundary admissibility
these are the positive integers of CBR-R9.

For a coefficientwise positive repayment, the exact span decomposition is

```math
Q_L^\partial(\alpha)
=\sum_{i=1}^K
\alpha^{\sigma_i}y_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right).
\tag{CBR-R13.2}
```

Define the weighted layer area

```math
\mathcal A_\alpha(L)
=\sum_{r=0}^{u-1}
\left(1-2^{-H_r^{\mathrm K}(L)}\right)
\alpha^{u-1-r}.
\tag{CBR-R13.3}
```

Then the exact boundary identity is

```math
Q_L^\partial(\alpha)
=2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
\tag{CBR-R13.4}
```

Consequently

```math
\sum_{i=1}^K
\alpha^{\sigma_i}y_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right)
=2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
\tag{CBR-R13.5}
```

Every term on the left is positive.  Moreover,

```math
\mathcal A_\alpha(L)\ge\frac{K-1}{2^{M+1}},
\qquad
Q_L^\partial(\alpha)
\le2^M-\frac{K-1}{2}(\alpha-1).
\tag{CBR-R13.6}
```

Now assume the repayment is integral.  Order

```math
W_i=y_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right)
```

as $W_{(1)}\ge\cdots\ge W_{(K)}$.  Since the $\sigma_i$ are distinct,

```math
Q_L^\partial(\alpha)
\ge\sum_{j=1}^K\alpha^{j-1}W_{(j)}.
\tag{CBR-R13.7}
```

In particular, with decreasing rearrangement denoted by a down arrow,

```math
\sum_{j=1}^K\alpha^{j-1}
\left[
3^{m_i}\left(\Lambda_{n,u}^{m_i/u}-1\right)
\right]_{(j)}^\downarrow
\le2^M-\frac{K-1}{2}(\alpha-1),
\tag{CBR-R13.8}
```

and

```math
u3^{u/K}\left(2^{\varepsilon_{n,u}/u}-1\right)
\le2^M-\frac{K-1}{2}\left(2^{1/u}-1\right).
\tag{CBR-R13.9}
```

### Proof

At the positive root $\alpha^u=2$, RBN-R7.4 gives

```math
Q_L^\partial(\alpha)
=(2\alpha^z-3)B_{Q_L^\partial}^{\mathbb Q}(\alpha)
=3\left(\Lambda_{n,u}^{1/u}-1\right)
B_{Q_L^\partial}^{\mathbb Q}(\alpha).
```

Across a source-free temporal step, CBR-R5.1 and
$r_{t+1}=r_t+z-ua_t$ give

```math
\alpha^{r_{t+1}}\beta_{t+1}
=\Lambda_{n,u}^{1/u}\alpha^{r_t}\beta_t.
```

The $i$th span begins with
$\beta_{s_i}=3^{m_i-1}y_i$, so summing its geometric progression and
multiplying by $3(\Lambda_{n,u}^{1/u}-1)$ proves (CBR-R13.2).

CBR-R4.2 evaluated at $\alpha$ gives
$Q_L^\partial(\alpha)=(\alpha-1)\mathcal V_L(\alpha)$.  Substitute
$2^{M-H_r}=2^M[1-(1-2^{-H_r})]$ and use

```math
(\alpha-1)\sum_{r=0}^{u-1}\alpha^{u-1-r}=\alpha^u-1=1
```

to prove (CBR-R13.4), hence (CBR-R13.5).

Scalar coarea gives
$\sum_r(1-2^{-H_r})=\sum_h2^{-h}|J_h|$.  If $k_h$ is the number of
linear components of $J_h$, then $|J_h|\ge k_h$, while CBR-R3.6 gives

```math
2\sum_h2^{-h}k_h
=2^{-M}\|Q_L^\partial\|_1-1.
```

The closing coefficient is at least $2^M$ and the other $K-1$ supported
coefficients have magnitude at least one.  Since every weight in
$\mathcal A_\alpha$ is at least one, this proves (CBR-R13.6).

The exponents $\sigma_i$ are distinct residues in
$\{0,\ldots,u-1\}$.  Rearrangement minimizes their weighted sum by pairing
the largest $W_i$ with $1,\alpha,\ldots,\alpha^{K-1}$, proving
(CBR-R13.7).  Positivity and integrality give $y_i\ge1$, proving
(CBR-R13.8).  Finally
$\Lambda_{n,u}^{m/u}-1\ge
m(\Lambda_{n,u}^{1/u}-1)$ and convexity gives
$\sum_i m_i3^{m_i}\ge u3^{u/K}$, which proves (CBR-R13.9). $\square$

## CBR-R14 — CRT Amplitude Pins And Neutral-Segment Restrictions

**Status: Proved for every positive integral CBR-R9 contracted system; the
source-alphabet conclusions use the displayed $M=1$ or $M=2$ normal form.**

For every $i$, CBR-R9.4 gives the simultaneous pins

```math
y_i\equiv
2^{-\alpha_i}q_{s_{i+1}}
\pmod{3^{m_{i+1}}},
\tag{CBR-R14.1}
```

and

```math
y_i\equiv
-3^{-m_i}q_{s_i}
\pmod{2^{\alpha_{i-1}}}.
\tag{CBR-R14.2}
```

Let $\mu_i$ be the least positive representative of the resulting CRT class
modulo $2^{\alpha_{i-1}}3^{m_{i+1}}$.  Then $y_i\ge\mu_i$.  With

```math
Z_i=\mu_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right),
\tag{CBR-R14.3}
```

every positive integral low-height repayment satisfies

```math
\sum_{j=1}^K\alpha^{j-1}Z_{(j)}^\downarrow
\le
2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right]
\le
2^M-\frac{K-1}{2}(\alpha-1).
\tag{CBR-R14.4}
```

If two adjacent amplitudes are both one, their transition must be one of

```math
(\alpha_i,m_{i+1},q_{s_{i+1}})
\in\{(2,1,1),(1,1,-1),(3,2,-1)\}.
\tag{CBR-R14.5}
```

An $M=1$ contracted cycle cannot have every amplitude equal to one.  More
generally,

```math
2\mid q_{s_{i+1}}\Longrightarrow2\mid y_{i+1},
\qquad
3\mid q_{s_{i+1}}\Longrightarrow3\mid y_i.
\tag{CBR-R14.6}
```

For any nonempty segment $I$ of consecutive contracted edges, elimination
gives

```math
2^{\alpha(I)}y_{\mathrm{in}}
-3^{m(I)}y_{\mathrm{out}}=R_I.
\tag{CBR-R14.7}
```

If $R_I=0$, its first source is divisible by three and its last source is
even.  Hence no nonempty proper segment of an $M=1$ contracted circuit is
neutral.  For $M=2$, the only neutral two-source motif using two internal
sources is

```math
(A,m,q_1,q_2)=(1,1,3,-2)
\tag{CBR-R14.8}
```

or its simultaneous sign reverse.

### Proof

The congruences are CBR-R9.7--CBR-R9.8 applied to the outgoing and preceding
edges of $y_i$; their moduli are coprime, so CRT proves the lower bound.
Substitute it into CBR-R13.7 and use CBR-R13.4--CBR-R13.6 to obtain
(CBR-R14.4).

If $y_i=y_{i+1}=1$, then
$q_{s_{i+1}}=2^{\alpha_i}-3^{m_{i+1}}$.  The positive solutions of
$2^A-3^m=1$ and $3^m-2^A=1$ are respectively $(A,m)=(2,1)$ and
$(1,1),(3,2)$, yielding (CBR-R14.5).  For $M=1$, the anchor is two or three
and cannot equal $2^A-3^m$: the difference is odd and is not divisible by
three.  This proves the all-unit exclusion.  Reducing CBR-R9.4 modulo two
and modulo three proves (CBR-R14.6).

Successive elimination proves (CBR-R14.7).  In its explicit source sum, only
the first term is not forced to contain a factor of three and only the last
is not forced to contain a factor of two.  Thus neutrality forces the stated
endpoint divisibilities.  The $M=1$ alphabet has either the anchor three and
no even source, or the anchor two and no source divisible by three, proving
the proper-segment claim.  For two internal $M=2$ sources, neutrality is
$2^Aq_1+3^mq_2=0$ with $q_1,q_2\in\{\pm1,\pm2,\pm3\}$.  Unique
factorization forces $A=m=1$ and $(q_1,q_2)=\pm(3,-2)$, proving
(CBR-R14.8). $\square$

## CBR-R15 — Exact Chord Order And Low-Cardinality Coset Criteria

**Status: Proved for every coprime positive-$D$ CBR row and every prime
$p\mid D$.**

Let $\overline\gamma_p$ be the Knight unit modulo $p$ and define

```math
\mathsf K_p=\langle\overline\gamma_p\rangle
=\langle2,3\rangle\subseteq\mathbb F_p^\times,
\qquad
o_p^{\mathrm K}=\operatorname{ord}_p(\overline\gamma_p)
=\operatorname{lcm}(\operatorname{ord}_p(2),\operatorname{ord}_p(3)).
\tag{CBR-R15.1}
```

A length-$d$ chord is resonant modulo $p$ exactly when

```math
o_p^{\mathrm K}\mid d.
\tag{CBR-R15.2}
```

For a $p$-adic unit lift $\widehat\gamma$ and
$o_p^{\mathrm K}\mid d$,

```math
v_p(\widehat\gamma^d-1)
=v_p(\widehat\gamma^{o_p^{\mathrm K}}-1)
+v_p(d/o_p^{\mathrm K}).
\tag{CBR-R15.3}
```

A nonresonant chord of length $d$, phase $a$, and dyadic layer weight $w$
has value

```math
w\overline\gamma_p^a(1-\overline\gamma_p^d)
\in(1-\overline\gamma_p^d)\mathsf K_p.
\tag{CBR-R15.4}
```

An anchored one-chord equation

```math
A+w\overline\gamma_p^a(1-\overline\gamma_p^d)=0
```

has a phase solution exactly when

```math
-\frac{A}{w(1-\overline\gamma_p^d)}\in\mathsf K_p.
\tag{CBR-R15.5}
```

If $A,w\in\mathsf K_p$, this is equivalent to
$-(1-\overline\gamma_p^d)\in\mathsf K_p$.  Two nonresonant homogeneous
chords have a relative-phase solution exactly when

```math
-\frac{1-\overline\gamma_p^{d_2}}
{1-\overline\gamma_p^{d_1}}
\in\mathsf K_p.
\tag{CBR-R15.6}
```

For equal lengths this reduces to

```math
-1\in\mathsf K_p
\iff o_p^{\mathrm K}\text{ is even}.
\tag{CBR-R15.7}
```

### Proof

The identities $\overline\gamma_p^u=2$ and
$\overline\gamma_p^n=3$ show $\langle2,3\rangle\subseteq\mathsf K_p$.
Bézout for $\gcd(n,u)=1$ expresses $\overline\gamma_p$ as a product of
integer powers of two and three, proving equality and the order formula in
(CBR-R15.1).  Equations (CBR-R15.2)--(CBR-R15.3) follow from the definition
of multiplicative order and odd-prime LTE.  Finally, divide each chord
equation by its nonzero chord factor and dyadic weight.  The remaining phase
is a power of $\overline\gamma_p$, giving (CBR-R15.5)--(CBR-R15.6).
For equal lengths the chord factor cancels, and a relative phase exists
exactly when the cyclic group $\mathsf K_p$ contains its unique element of
order two, proving (CBR-R15.7). $\square$

## CBR-R16 — Exact Pin-Lift System And Gap Quantization

This family concerns every positive integral CBR-R9 contracted system.  Write
CBR-R9.4 in the edge-indexed form

```math
a_i y_i-b_i y_{i+1}=q_i,
\qquad
a_i=2^{\alpha_i},
\quad
b_i=3^{m_{i+1}},
\quad
q_i=q_{s_{i+1}}.
```

Thus $\prod_i a_i=2^n$ and $\prod_i b_i=3^u$.

### CBR-R16.1 — Adjacent CRT Correction Normal Form

**Status: Proved for every positive integral CBR-R9 contracted system.**

The two CBR-R14 pins on $y_i$ determine one residue class modulo

```math
\mathcal N_i^{\mathrm{pin}}
=a_{i-1}b_i
=2^{\alpha_{i-1}}3^{m_{i+1}}.
```

If $\mu_i$ is its least positive representative, every positive integral
solution has the unique form

```math
\boxed{
y_i=\mu_i+\mathcal N_i^{\mathrm{pin}}t_i,
\qquad t_i\in\mathbb Z_{\ge0}.}
\tag{CBR-R16.1}
```

**Proof.** CBR-R14.1--CBR-R14.2 have coprime moduli
$3^{m_{i+1}}$ and $2^{\alpha_{i-1}}$.  CRT gives the class modulo their
product, and positivity gives the unique nonnegative quotient $t_i$.
$\square$

### CBR-R16.2 — Exact Self-Similar Pin-Lift Circuit

**Status: Proved for every positive integral CBR-R9 contracted system.**

Define

```math
d_i^{\mathrm{pin}}
=\frac{q_i-a_i\mu_i+b_i\mu_{i+1}}{a_ib_i}.
```

Every $d_i^{\mathrm{pin}}$ is an integer, and the corrections satisfy

```math
\boxed{
a_{i-1}t_i-b_{i+1}t_{i+1}=d_i^{\mathrm{pin}},
\qquad
\det=\prod_i a_{i-1}-\prod_i b_{i+1}=D.}
\tag{CBR-R16.2}
```

**Proof.** The defect numerator is divisible by $b_i$ by the outgoing pin on
$\mu_i$ and by $a_i$ by the incoming pin on $\mu_{i+1}$.  Substitute
CBR-R16.1 into the edge recurrence and divide by $a_ib_i$.  The two cyclic
coefficient products are $2^n$ and $3^u$. $\square$

### CBR-R16.3 — Exact Pin-Lift Budget

**Status: Proved for every positive integral CBR-R9 contracted system.**

Put $\alpha=2^{1/u}$, $\eta=\Lambda_{n,u}^{1/u}>1$, and

```math
\begin{aligned}
\Phi_i^{\mathrm{span}}
&=\alpha^{\sigma_i}3^{m_i}(\eta^{m_i}-1),\\
R_L
&=2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right],\\
\mathfrak G_0(L)
&=\sum_i\Phi_i^{\mathrm{span}}\mu_i-R_L,\\
W_i^{\mathrm{lift}}
&=\mathcal N_i^{\mathrm{pin}}\Phi_i^{\mathrm{span}}>0.
\end{aligned}
```

Then

```math
\boxed{
\mathfrak G_0(L)+\sum_iW_i^{\mathrm{lift}}t_i=0.}
\tag{CBR-R16.3}
```

Consequently $\mathfrak G_0>0$ excludes positive integral repayment, while
$\mathfrak G_0=0$ forces $t_i=0$ for every $i$.

**Proof.** CBR-R13.5 is
$\sum_i\Phi_i^{\mathrm{span}}y_i=R_L$.  Substitute CBR-R16.1 and use
$W_i^{\mathrm{lift}}>0$. $\square$

### CBR-R16.4 — First-Lift Gap Quantization

**Status: Proved for every positive integral CBR-R9 contracted system.**

Every one-lift cost satisfies

```math
W_i^{\mathrm{lift}}\ge18(\eta-1).
```

Therefore

```math
\boxed{
\mathfrak G_0=0
\quad\text{or}\quad
\mathfrak G_0\le-18(\eta-1).}
\tag{CBR-R16.4}
```

In particular, $-18(\eta-1)<\mathfrak G_0<0$ is universally forbidden.

**Proof.** One has $\mathcal N_i^{\mathrm{pin}}\ge6$ and
$\Phi_i^{\mathrm{span}}\ge3(\eta-1)$.  If some $t_i>0$, CBR-R16.3 costs at
least their product; otherwise every $t_i$ vanishes. $\square$

## CBR-R17 — Defect-Block Propagation And Bounded-Window Determination

This family retains the hypotheses and notation of CBR-R16.

### CBR-R17.1 — Signed Defect Demand

**Status: Proved for every positive integral CBR-R9 contracted system.**

Each nonzero pin defect forces a correction on a specified side:

```math
\boxed{
\begin{aligned}
d_i^{\mathrm{pin}}>0
&\Longrightarrow
t_i\ge
\left\lceil\frac{d_i^{\mathrm{pin}}}{a_{i-1}}\right\rceil,\\
d_i^{\mathrm{pin}}<0
&\Longrightarrow
t_{i+1}\ge
\left\lceil\frac{-d_i^{\mathrm{pin}}}{b_{i+1}}\right\rceil.
\end{aligned}}
\tag{CBR-R17.1}
```

**Proof.** Rearrange the two sign cases of CBR-R16.2 and drop the remaining
nonnegative term. $\square$

### CBR-R17.2 — Primitive Zero-Defect Block Lift

**Status: Proved when the defect vector is nonzero, for every proper maximal
zero-defect block of a positive integral CBR-R9 contracted system.**

Let $B=(v_0,\ldots,v_\ell)$ satisfy
$d_{v_j}^{\mathrm{pin}}=0$ for $0\le j<\ell$, and define

```math
\tau_{v_j}
=
\left(\prod_{h=0}^{j-1}a_{v_h-1}\right)
\left(\prod_{h=j}^{\ell-1}b_{v_h+1}\right).
```

Then either every correction on $B$ is zero, or a unique integer $s_B\ge1$
satisfies

```math
\boxed{t_v=s_B\tau_v\qquad(v\in B).}
\tag{CBR-R17.2}
```

**Proof.** Each zero edge gives
$a_{i-1}t_i=b_{i+1}t_{i+1}$.  Its coefficients are coprime powers of two
and three.  Propagation through the proper block yields the displayed
primitive profile; its entries have common gcd one. $\square$

### CBR-R17.3 — Signed One-Lift Exclusion

**Status: Proved when the defect vector is nonzero, for every positive
integral CBR-R9 contracted system.**

For each proper maximal zero-defect block put

```math
\mathcal W_B=\sum_{v\in B}W_v^{\mathrm{lift}}\tau_v,
```

and let $\lambda_B$ be the maximum of zero and the applicable boundary
demands

```math
\left\lceil
\frac{d_i^{\mathrm{pin}}}{a_{i-1}\tau_i}
\right\rceil
\quad(d_i^{\mathrm{pin}}>0, i\in B),
\qquad
\left\lceil
\frac{-d_i^{\mathrm{pin}}}{b_{i+1}\tau_{i+1}}
\right\rceil
\quad(d_i^{\mathrm{pin}}<0, i+1\in B).
```

Then

```math
\boxed{
\sum_iW_i^{\mathrm{lift}}t_i
\ge
\mathfrak L_1^{\mathrm{pin}}(L)
:=\sum_B\lambda_B\mathcal W_B,
\qquad
\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0
\Longrightarrow
\text{exclusion}.}
\tag{CBR-R17.3}
```

**Proof.** CBR-R17.1 and CBR-R17.2 give $s_B\ge\lambda_B$ on every block.
Sum their positive costs and apply the exact budget CBR-R16.3. $\square$

### CBR-R17.4 — Pin-Perfect Equivalence

**Status: Proved for every positive integral CBR-R9 contracted system.**

```math
\boxed{
d_i^{\mathrm{pin}}=0\ \forall i
\iff
(\mu_i)_i\text{ is the exact positive integral contracted solution}.}
\tag{CBR-R17.4}
```

In this case $\mathfrak G_0=0$, and the homogeneous correction system has
only $t=0$.

**Proof.** The definition of $d_i^{\mathrm{pin}}$ gives the equivalence.
CBR-R16.3 gives $\mathfrak G_0=0$.  A nonzero homogeneous correction would
give $2^nt_i=3^ut_i$ after cycling once, contrary to $D\ne0$. $\square$

### CBR-R17.5 — Exact Multi-Window Composition And CRT Refinement

**Status: Proved for every CBR-R9 contracted system.**

For $r\ge1$, elimination of the $r$ edges beginning at $i$ gives

```math
\boxed{
\begin{aligned}
\left(\prod_{j=0}^{r-1}a_{i+j}\right)y_i
-\left(\prod_{j=0}^{r-1}b_{i+j}\right)y_{i+r}
&=R_i^{(r)},\\
R_i^{(r)}
&=\sum_{j=0}^{r-1}q_{i+j}
\left(\prod_{\ell=0}^{j-1}b_{i+\ell}\right)
\left(\prod_{\ell=j+1}^{r-1}a_{i+\ell}\right).
\end{aligned}}
\tag{CBR-R17.5}
```

Forward radius $r$ and backward radius $s$ pin $y_i$ to one class modulo

```math
\mathcal N_i^{(s,r)}
=
\left(\prod_{j=1}^{s}a_{i-j}\right)
\left(\prod_{j=0}^{r-1}b_{i+j}\right).
```

Its least positive representative $\mu_i^{(s,r)}$ satisfies
$\mu_i^{(s,r)}\ge\mu_i$ whenever $s,r\ge1$.

**Proof.** Repeated elimination proves the composition identity.  Reduction
modulo its coprime endpoint coefficients gives the forward and backward
pins.  A refined CRT class is a subclass of the adjacent class, so its least
positive representative cannot decrease. $\square$

### CBR-R17.6 — Bounded-Window Amplitude Determination

**Status: Proved for every positive integral CBR-R9 contracted system.**

Every amplitude obeys

```math
y_i\le\frac{2^M}{3(\eta-1)}.
```

Consequently any radius $r$ satisfying

```math
\boxed{
6^r>\frac{2^M}{3(\eta-1)}
\Longrightarrow
y_i\text{ is uniquely determined by its radius-}r
\text{ two-sided window}.}
\tag{CBR-R17.6}
```

One valid choice is
$r_*(M,\eta)=1+\lfloor\log_6(2^M/[3(\eta-1)])\rfloor$.

**Proof.** CBR-R13.5 gives
$\Phi_i^{\mathrm{span}}y_i\le R_L\le2^M$, and
$\Phi_i^{\mathrm{span}}\ge3(\eta-1)$.  CBR-R17.5 gives a radius-$r$
modulus at least $2^r3^r=6^r$.  If that modulus exceeds the amplitude upper
bound, its congruence class contains at most one allowable positive integer.
$\square$

## CBR-R18 — Low-Height Closest-Row Theorem

This family assumes a coprime, least-period, integer-admissible nonzero legal
bridge under the CBR-R2 positive-$D$ row hypotheses with $M(L)\le2$.

### CBR-R18.1 — Repayment-Mass Coordinate Floor

**Status: Proved under the CBR-R18 family hypotheses.**

```math
\boxed{U_0\ge u,
\qquad
x_{\min}\ge\frac{u}{2^M}.}
\tag{CBR-R18.1}
```

**Proof.** CBR-R7 makes all $u$ integral quotient coefficients positive;
they sum to $B_{Q_L^\partial}(1)=U_0$.  The factor-two ordering and
$U_r=2^{M-H_r^{\mathrm K}}x_{\pi(r)}$ give
$x_{\pi(r)}\ge U_0/2^M$, with equality at $r=0$. $\square$

### CBR-R18.2 — Height-One Closest-Row Bound

**Status: Proved under the CBR-R18 family hypotheses with $M=1$.**

```math
\boxed{
\varepsilon_{n,u}
\le u\log_2\left(1+\frac{2}{3u}\right)
<\frac{2}{3\log2}<1.}
\tag{CBR-R18.2}
```

**Proof.** Apply torus closure using $x_t\ge x_{\min}\ge u/2$ from
CBR-R18.1, then use $\log(1+x)<x$. $\square$

For the remaining height-two statements put

```math
\alpha=2^{1/u},
\qquad
\eta=\Lambda_{n,u}^{1/u},
\qquad
a=\alpha-1,
\qquad
r=\eta-1,
```

and write $S_m(\eta)=1+\eta+\cdots+\eta^{m-1}$.

### CBR-R18.3 — Baseline Span And Divisibility Cost

**Status: Proved under the CBR-R18 family hypotheses with $M=2$.**

Let $E_2,E_3$ count contracted sources divisible by two and three.  Then

```math
\boxed{
\begin{aligned}
\sum_i\alpha^{\sigma_i}3^{m_i-1}S_{m_i}(\eta)
&\ge\frac1a+2(u-K),\\
\sum_i(y_i-1)&\ge E_2+2E_3,\\
Q_L^\partial(\alpha)
&\ge3r\left[\frac1a+2(u-K)+E_2+2E_3\right].
\end{aligned}}
\tag{CBR-R18.3}
```

**Proof.** The spans partition all Knight exponent residues.  A unit span
pays its one $\alpha$-weight exactly.  For $m_i\ge2$,
$m_i3^{m_i-1}$ exceeds the sum of its fewer-than-$2m_i$ assigned
$\alpha$-weights by at least $2(m_i-1)$.  Summing uses
$\sum_{s=0}^{u-1}\alpha^s=1/a$.  CBR-R14.6 forces one unit of amplitude
cost for each even source and two for each source divisible by three; a
joint hit costs at least five.  Insert both estimates into CBR-R13.2.
$\square$

### CBR-R18.4 — Three-Level Area–Pin Incidence

**Status: Proved under the CBR-R18 family hypotheses with $M=2$.**

Let $N_{01},N_{02},N_{12}$ count the $K-1$ ordinary internal transitions
between the three height levels, and put
$A_0(L)=\sum_s(1-2^{-H_s^{\mathrm K}})$.  Then

```math
\boxed{
3(E_2+2E_3)+4A_0(L)\ge\frac52(K-1).}
\tag{CBR-R18.4}
```

**Proof.** The source alphabet gives $E_2\ge N_{01}$ and
$E_3\ge N_{02}$.  If $N_h$ counts height-$h$ residues, then
$4A_0=2N_1+3N_2$.  Charging half of each vertex weight to its at most two
incident transition edges gives
$4A_0\ge N_{01}+(3/2)N_{02}+(5/2)N_{12}$.  Add the pin costs and use
$N_{01}+N_{02}+N_{12}=K-1$. $\square$

### CBR-R18.5 — Low-Height Closest-Row Theorem

**Status: Proved under the full CBR-R18 family hypotheses.**

```math
\boxed{
0<\varepsilon_{n,u}<1,
\qquad
n=\lceil u\lambda_3\rceil.}
\tag{CBR-R18.5}
```

**Proof.** CBR-R18.2 handles $M=1$.  For $M=2$, suppose
$\varepsilon_{n,u}>1$, so $r>a$.  CBR-R13.4,
$\mathcal A_\alpha(L)\ge A_0(L)$, CBR-R18.3, and CBR-R18.4 give

```math
4
\ge Q_L^\partial(\alpha)+4aA_0
>
3+6r(u-K)+\frac52a(K-1).
```

Because $6r>(5/2)a$, the right side is minimized at $K=u$, forcing

```math
4>3+\frac52(2^{1/u}-1)(u-1).
```

The added term exceeds one for every $u\ge2$, directly at $u=2$ and from
$2^{1/u}-1>(\log2)/u$ for $u\ge3$; $u=1$ is immediate.  This contradiction
rules out $\varepsilon_{n,u}>1$, and irrationality of $\lambda_3$ rules out
equality. $\square$

## CBR-R19 — Closest-Row Grammar And Span-Locality Bounds

This family assumes CBR-R18.5 and puts
$z=n-u$ and $\eta=\Lambda_{n,u}^{1/u}$.

### CBR-R19.1 — Closest-Row Short Mechanical Grammar

**Status: Proved under CBR-R18.5 for $u\ge67$.**

```math
\boxed{
\frac zu=\lambda_3-1+\frac{\varepsilon_{n,u}}u,
\qquad
\frac12<\frac zu<\frac35.}
\tag{CBR-R19.1}
```

Consequently the cyclic lower-mechanical increment word contains neither
`00` nor `111`: zeroes are isolated and one-runs have length at most two.

**Proof.** CBR-R18.5 gives $0<\varepsilon_{n,u}/u<1/u$.  Combine this with
$1/2<\lambda_3-1<3/5$.  Balancedness of the lower mechanical word forces at
least one one in every length-two factor and at most two ones in every
length-three factor. $\square$

### CBR-R19.2 — Individual Span And Amplitude Bounds

**Status: Proved under CBR-R18.5.**

Every repayment span satisfies

```math
\boxed{
m_i3^{m_i}(\eta-1)
\le3^{m_i}(\eta^{m_i}-1)
\le Q_L^\partial(\alpha)
\le2^M\le4,
\qquad
y_i\le\frac{4}{3(\eta-1)}.}
\tag{CBR-R19.2}
```

**Proof.** Each positive term in CBR-R13.2 is at most its right side.  Drop
$\alpha^{\sigma_i}y_i\ge1$ and use
$\eta^{m_i}-1\ge m_i(\eta-1)$ for the first chain.  For the amplitude bound,
retain $y_i$ and use $3^{m_i}\ge3$. $\square$

### CBR-R19.3 — Nonconvergent Closest-Row Locality

**Status: Proved under CBR-R18.5 when the reduced fraction $n/u$ is not a
continued-fraction convergent of $\lambda_3$.**

```math
\boxed{
\eta-1\ge\frac{\log2}{2u^2},
\qquad
m_i3^{m_i}\le\frac{8u^2}{\log2}.}
\tag{CBR-R19.3}
```

Hence $m_{\max}\le2\log_3u+O(1)$ and
$K\ge u/(2\log_3u+O(1))$.

**Proof.** Legendre's theorem gives
$\varepsilon_{n,u}/u\ge1/(2u^2)$.  Since
$\eta-1=e^{\varepsilon_{n,u}\log2/u}-1$, use $e^x-1\ge x$ and then
CBR-R19.2. $\square$

### CBR-R19.4 — All-Row Gouillon Span Locality

**Status: Proved under CBR-R18.5 using the imported Gouillon estimate
RBN-R9.3.**

Define

```math
\mathcal L_G(u)
=C_G\max\{\log(cu)+3.1,1000\}
```

with the constants of RBN-R9.3.  Every closest row, including upper
convergents, satisfies

```math
\boxed{
\eta-1\ge\frac{e^{-\mathcal L_G(u)}}u,
\qquad
m_i3^{m_i}\le4u e^{\mathcal L_G(u)}.}
\tag{CBR-R19.4}
```

In particular $m_{\max}=O(\log u)$ and $K=\Omega(u/\log u)$ along every
sequence in this domain.

**Proof.** RBN-R9.3 gives
$\mathcal L_{n,u}=\varepsilon_{n,u}\log2
\ge e^{-\mathcal L_G(u)}$.  Since
$\eta-1=e^{\mathcal L_{n,u}/u}-1\ge
\mathcal L_{n,u}/u$, apply CBR-R19.2 and take logarithms. $\square$

## CBR-C2 — Exact Counterexamples To The Universal Span–Pin Target

**Status: Computer-assisted proved on the declared CBR-E2 sampled domain.**

The tested population is all 5,874 coefficientwise positive rational
repayment residuals from the two deterministic CBR-E2 panels.  It contains
1,345 height-one and 4,529 height-two legal bridges, with 407,037 contracted
edges in total.

For every edge, the checker combined CBR-R14.1--CBR-R14.2 exactly and retained
the least positive CRT representative $\mu_i$.  For every bridge it formed

```math
\mathfrak G_{\mathrm{pin}}(L)
=
\sum_{j=1}^{K}\alpha^{j-1}
\left[
\mu_i3^{m_i}
\left(\Lambda_{n,u}^{m_i/u}-1\right)
\right]_{(j)}^\downarrow
-2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
\tag{CBR-C2.1}
```

Using $\alpha^u=2$, the checker reduced (CBR-C2.1) to an integer polynomial
of degree below $u$.  It bracketed the exact positive root of $X^u-2$ by
verified rational decimal endpoints and evaluated the polynomial with
directed rounding.  Every cost ordering and every sign was certified; no
case was numerically uncertain.

The result is

```math
\#\{\mathfrak G_{\mathrm{pin}}>0\}=5{,}844,
\qquad
\#\{\mathfrak G_{\mathrm{pin}}<0\}=30,
\qquad
\#\{\mathfrak G_{\mathrm{pin}}=0\}=0.
\tag{CBR-C2.2}
```

The 30 negative cases occur only at $(n,u)=(46,29)$, $(65,41)$, and
$(317,200)$, with counts 12, 17, and one.  An explicit height-one witness is
base-panel ordinal 743, with $(n,u,M,K)=(46,29,1,22)$ and certified interval

```math
-0.08983829117747893808612868081872535256
<\mathfrak G_{\mathrm{pin}}(L)
<-0.08983829117747893808612868081872535124.
\tag{CBR-C2.3}
```

Thus the universal strict span–pin inequality accepted provisionally in
IA-03 Section 9 is false for legal low-height bridges.

A second exact pass restored every CRT cost to its actual Knight exponent
$\sigma_i$.  This made eight of the 30 gaps positive but left 22 negative,
all at height two: nine on $(46,29)$ and 13 on $(65,41)$.  The closest
remaining witness is base-panel ordinal 921, with $(n,u,M,K)=(46,29,2,22)$
and certified actual-orientation gap interval

```math
-0.013439008067167340437470289885060701
<\mathfrak G_{\mathrm{actual}}(L)
<-0.013439008067167340437470289885060696.
\tag{CBR-C2.4}
```

The same exact pass found zero nonempty proper neutral contracted segments.
It does not assert that any sampled residual is integer admissible.  The
counterexamples refute the proposed theorem because that theorem quantified
over all nonzero legal low-height bridges; they do not rule out a stronger
condition derived specifically from integer admissibility.

The complete bridge and edge rows, certified sign intervals, witnesses,
metadata, detached logs, and reproduction commands are linked from
[`cbr_span_pin_20260720_summary.md`](../../../../../../working_data/central_bridge/cbr_span_pin_20260720_summary.md)
and
[`cbr_span_pin_orientation_20260720_summary.md`](../../../../../../working_data/central_bridge/cbr_span_pin_orientation_20260720_summary.md).
The tested implementations are `tools/probe_cbr_span_pin.py` and
`tools/probe_cbr_span_pin_orientation.py`.
