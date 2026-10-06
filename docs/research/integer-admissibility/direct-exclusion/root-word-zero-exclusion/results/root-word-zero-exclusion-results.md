# Root-Word Zero-Exclusion Results

Date opened: 2026-08-19; updated 2026-08-30

Status: active source-results file; `RWZ-R1`--`RWZ-R34` verified at their
displayed scopes. On the displayed row, every supplied nonempty proper
full-$D$ neutral upper-filter deletion between decoded positive zero ideals
has at least $23$ irredundant generators. High-rank containment, the endpoint
zero fiber, and positive-row exclusion remain open.

This file follows the
[research results file standard](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Numbered derivations are in
[root-word-zero-exclusion-proof.md](../proofs/root-word-zero-exclusion-proof.md), and
provenance is recorded in
[root-word-zero-exclusion-work.md](../work/root-word-zero-exclusion-work.md).

## Common Result Context

Let

```math
n,u,z\in\mathbb Z_{>0},
\qquad z:=n-u,
\qquad \gcd(n,u)=1,
\qquad D:=2^n-3^u>1.
\tag{RWZ-C.1}
```

Use the canonical reverse-product Frobenius coordinates throughout:

```math
\mathcal T_{u,z}
:=\{(a,b)\in\mathbb Z_{>0}^2:a<z,\ b<u,\ au+bz<uz\},
```

```math
\boxed{
\Phi(a,b):=uz-au-bz,
\qquad
\operatorname{wt}_{+}(\Phi(a,b)):=2^{u+a-b}3^b,
\qquad
s_+(\Phi(a,b)):=\frac{2^{u+a-b}3^b}{24}.}
\tag{RWZ-C.1a}
```

For a temporal cell $(t,h)$, with
$U_t:=\lfloor tz/u\rfloor$ and $r_t:=[tz]_u$, the exact crosswalk is

```math
\boxed{
a=U_t-h+1,
\qquad b=u-t,
\qquad \Phi(a,b)=r_t+u(h-1).}
\tag{RWZ-C.1b}
```

The reflected coordinate $\widehat a:=z-a$ gives the equivalent gap formula
$\Phi(a,b)=\widehat a u-bz$, but its weight is
$2^{n-\widehat a-b}3^b$. It is not denoted by $a$ anywhere in this file.

For cycle-facing results, let $L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$ be the
canonically rooted legal bridge of a hypothetical nontrivial positive integer
cycle of least period $n$. Its temporal zero-gap word and odd states are

```math
g_t:=a_t+L_t-L_{t+1}\ge0,
\qquad
x_{t+1}=\frac{3x_t+1}{2^{g_t+1}},
\tag{RWZ-C.2}
```

with indices cyclic modulo $u$. Use the canonical positive-gap defect rank
and temporal support

```math
r_{\mathrm{def}}(L):=\#\{t:g_t>0\},
\qquad
\sigma(L):=\#\{t:L_t>0\}.
\tag{RWZ-C.3}
```

The scaled-state conclusions additionally assume the determinant-one Farey
child hypotheses of `XRS-R12` and the strict upper-record hypotheses of
`CCA-R9`. A displayed-row conclusion imports the verified basin below
$2^{71}$ exactly where stated.

## Imported Foundations

1. `EIS-R1` gives the canonical legal section of primitive fixed-weight
   necklaces and the exact rotation law for $\rho$; `EIS-R2` gives the
   induced-Hasse-component decomposition of a legal-ideal interval and the
   full component-assignment bijection onto that interval;
   `EIS-R6` gives positive integral cell masses, endpoint equality in the
   positive-mass coordinate,
   $\rho_{\mathrm{mech}}-\rho=4S_+$, and the fixed-row injective lift with
   its nonzero integral wrap.
2. `EIS-R14c` gives
   $N_{\rho,D}^{\mathrm{root}}(0)=n\operatorname{Hit}_{u,z}(D)$ and its
   pointwise exclusion threshold.
3. `AOP-R7` gives the whole-language affine trace identity. It is imported,
   not renamed as a new RWZ result.
4. `CC-R7b` identifies least physical period with pairwise distinct odd
   states.
5. `XRS-R12` gives strict ordering of the scaled odd states in an interval of
   ratio less than two; `CCA-R9` identifies the canonical root with
   $x_{\min}$ on a strict upper-record row and records the strict-record
   arithmetic; the unconditional continued-fraction assertion immediately
   after `CCA-R11.1` records that the displayed row has this property. Only
   the row arithmetic, not its verified-basin state window, is used in
   `RWZ-R26`.
6. `CCA-R11` supplies the displayed-row state window and low-height formula;
   `OAC-R17` supplies the decoded-rung floor.
7. `IA-R2.27` gives $B(L)=2\operatorname{rise}(L)$.
8. `SDP-R18e`--`SDP-R18f` give the Frobenius order, positive filter mass,
   and ambient path envelope; `OAC-R1`--`OAC-R2` normalize the mass and
   decode exact full-$D$ child rungs.
9. `OAC-R13` gives the exact-carry unit congruence obstruction;
   `OAC-R18` gives ballot containment, exact common-prefix length, and
   first-difference orientation for comparable decoded rungs; `SDP-R8` gives
   $r_{\mathrm{def}}(L)\ge41$ for a hypothetical coprime nontrivial positive
   cycle.

No external theorem is newly imported.

## RWZ-R1. Adjacent-Rotation Zero Projector

**Status: Proved for every rooted length-$n$, weight-$u$ binary word with
$|D|>1$.**

Let $w=b_0V$, $b_0\in\{0,1\}$, and let $\operatorname{rot}(w):=Vb_0$.
Then

```math
\boxed{
\rho(\operatorname{rot}(w))
=
\begin{cases}
\rho(w)/2,&b_0=0,\\[1mm]
(3\rho(w)+D)/2,&b_0=1.
\end{cases}}
\tag{RWZ-R1.1}
```

Consequently,

```math
\boxed{
\rho(\operatorname{rot}(w))\equiv\rho(w)\pmod D
\iff
\rho(w)\equiv0\pmod D.}
\tag{RWZ-R1.2}
```

In the coprime positive common context,

```math
\boxed{
\#\left\{
w\in\{0,1\}^n:
|w|_1=u,
\ \rho(\operatorname{rot}(w))\equiv\rho(w)\pmod D
\right\}
=N_{\rho,D}^{\mathrm{root}}(0)
=n\operatorname{Hit}_{u,z}(D).}
\tag{RWZ-R1.3}
```

**Proof.** If $b_0=0$, the concatenation formula gives
$\rho(0V)=2\rho(V)$ and $\rho(V0)=\rho(V)$. If $b_0=1$, it gives

```math
\rho(1V)=3^{u-1}+2\rho(V),
\qquad
\rho(V1)=3\rho(V)+2^{n-1},
```

and substitution of $D=2^n-3^u$ proves (RWZ-R1.1). Subtracting $\rho(w)$
gives

```math
\rho(\operatorname{rot}(w))-\rho(w)
\equiv\frac{2b_0-1}{2}\rho(w)\pmod D.
```

The multiplier is a unit because $D$ is odd, proving (RWZ-R1.2).
Equation (RWZ-R1.3) follows from `EIS-R14c`. $\square$

**Discussion.** This is an exact target-specific test, not a bound on the
zero fiber. Higher rotations are already covered by `EIS-R1.2` and may detect
proper-divisor resonance rather than full-$D$ vanishing. The affine trace
formulation in the received return is exactly `AOP-R7`, while its maximum-fiber
criterion is `EIS-R14c.3`; neither is promoted again here.

## RWZ-R2. Backward-Block Ternary Separation

**Status: Proved for every positive integral odd-state orbit satisfying
(RWZ-C.2). The injectivity conclusion assumes the indexed states are
distinct; least physical period is one sufficient source of that premise.**

For $s\ge1$, define the cyclic past block

```math
\operatorname{Past}_s(\mathbf g;t)
:=(g_{t-s},\ldots,g_{t-1}).
\tag{RWZ-R2.1}
```

For all phases $t,t'$,

```math
\boxed{
\operatorname{Past}_s(\mathbf g;t)
=\operatorname{Past}_s(\mathbf g;t')
\Longrightarrow
3^s\mid x_t-x_{t'}.}
\tag{RWZ-R2.2}
```

Hence, if distinct states indexed by $S\subseteq\mathbb Z/u\mathbb Z$ lie
in an interval of width $W<3^s$, then

```math
\boxed{
t\longmapsto\operatorname{Past}_s(\mathbf g;t)
\text{ is injective on }S.}
\tag{RWZ-R2.3}
```

**Proof.** A fixed block $(g_{t-s},\ldots,g_{t-1})$ composes to

```math
2^N x_t=3^s x_{t-s}+C,
\qquad
N:=\sum_{i=1}^{s}(g_{t-i}+1),
```

where $C$ depends only on the block. Equal blocks have the same $N,C$.
Subtracting their two equations gives
$2^N(x_t-x_{t'})=3^s(x_{t-s}-x_{t'-s})$. Coprimality of $2$ and $3$
proves (RWZ-R2.2). Under least period, distinct odd phases have distinct odd
states by `CC-R7b`; a nonzero multiple of $3^s$ cannot have absolute value
less than $3^s$, proving (RWZ-R2.3). $\square$

## RWZ-R3. Low-Height Run Complexity And Coarea Floors

**Status: Proved in the common cycle context with the additional `XRS-R12`
and `CCA-R9` hypotheses.**

**Bound Result.**

For $h\ge0$, let

```math
\operatorname{low}_h(L):=\#\{t:L_t\le h\},
\qquad
p_{\mathbf g}(s):=
\#\{\operatorname{Past}_s(\mathbf g;t):t\in\mathbb Z/u\mathbb Z\},
\tag{RWZ-R3.1}
```

and put

```math
\operatorname{chg}(L):=\#\{t:L_t\ne L_{t+1}\}.
\tag{RWZ-R3.2}
```

The scaled-state window is

```math
\boxed{
2^{L_t}x_{\min}\le x_t<2^{L_t+1}x_{\min}.}
\tag{RWZ-R3.3}
```

Therefore, for $s\ge1$ satisfying

```math
3^s>(2^{h+1}-1)x_{\min},
\tag{RWZ-R3.4}
```

one has

```math
\boxed{
\operatorname{low}_h(L)
\le p_{\mathbf g}(s)
\le1+s\,r_{\mathrm{def}}(L),}
\tag{RWZ-R3.5}
```

and

```math
\boxed{
\operatorname{low}_h(L)
\le p_{\mathbf g}(s)
\le s+1+s\operatorname{chg}(L).}
\tag{RWZ-R3.6}
```

Equivalently,

```math
\boxed{
r_{\mathrm{def}}(L)
\ge
\left\lceil\frac{\operatorname{low}_h(L)-1}{s}\right\rceil,}
\tag{RWZ-R3.7}
```

```math
\boxed{
\operatorname{chg}(L)
\ge
\left\lceil
\frac{\operatorname{low}_h(L)-s-1}{s}
\right\rceil,}
\tag{RWZ-R3.8}
```

and

```math
\boxed{
\operatorname{rise}(L),\ \sigma(L)
\ge
\left\lceil\frac{\operatorname{chg}(L)}2\right\rceil,
\qquad
B(L)=2\operatorname{rise}(L)\ge\operatorname{chg}(L).}
\tag{RWZ-R3.9}
```

**Proof.** `XRS-R12` gives
$2^{H-L_t}x_t\in[2^Hx_{\min},2^{H+1}x_{\min})$ after `CCA-R9` identifies
the root with $x_{\min}$, proving (RWZ-R3.3). All states with $L_t\le h$
therefore occupy an interval of width less than
$(2^{h+1}-1)x_{\min}$. Equations (RWZ-R2.3) and (RWZ-R3.4) give the first
inequalities in (RWZ-R3.5)--(RWZ-R3.6).

Every nonzero length-$s$ block of $\mathbf g$ starts within $s$ cyclic
positions of a positive $g_t$, so $p_{\mathbf g}(s)\le1+s r_{\mathrm{def}}$.
The lower mechanical word $\mathbf a$ has at most $s+1$ cyclic factors of
length $s$: its factors are determined by the at most $s+1$ intervals cut out
by the mechanical rotation thresholds. Since
$g_t-a_t=L_t-L_{t+1}$, the words differ at exactly
$\operatorname{chg}(L)$ coordinates, and each changed coordinate affects at
most $s$ cyclic factor starts. This proves (RWZ-R3.5)--(RWZ-R3.6) and hence
(RWZ-R3.7)--(RWZ-R3.8).

Finally,
$\operatorname{chg}(L)\le\sum_t|L_{t+1}-L_t|
=2\operatorname{rise}(L)$. Every changing edge has a positive endpoint, so
$\operatorname{chg}(L)\le2\sigma(L)$. Import `IA-R2.27` to obtain
(RWZ-R3.9). $\square$

## RWZ-R4. First-Surviving-Row Run And Rung Floors

**Status: Proved conditional on the imported verified basin below $2^{71}$,
the displayed-row `CCA-R11` hypotheses, and the common cycle context. The rung
bound additionally uses the decoded-rung conclusion of `OAC-R17`.**

**Bound Result.** On

```math
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\tag{RWZ-R4.1}
```

every hypothetical cycle satisfies

```math
\boxed{
\operatorname{low}_8(L)\ge6{,}183{,}983{,}786,
\qquad
511\cdot2^{75}<3^{53}.}
\tag{RWZ-R4.2}
```

Consequently,

```math
\boxed{
r_{\mathrm{def}}(L)\ge116{,}678{,}940,
\qquad
\operatorname{chg}(L)\ge116{,}678{,}939,}
\tag{RWZ-R4.3}
```

```math
\boxed{
\operatorname{rise}(L),\ \sigma(L)\ge58{,}339{,}470,
\qquad
B(L)\ge116{,}678{,}940.}
\tag{RWZ-R4.4}
```

If $j$ is the decoded OAC rung, then

```math
\boxed{j\ge1{,}352{,}472{,}082{,}896{,}411{,}196.}
\tag{RWZ-R4.5}
```

The support-loss bound also sharpens the state ceiling to

```math
\boxed{x_{\min}<3.679237078\times10^{22}<2^{75}.}
\tag{RWZ-R4.6}
```

**Proof.** Directed interval evaluation of `CCA-R11.6` at $h=8$ isolates
the unrounded lower-bound value in

```math
(6{,}183{,}983{,}785,
 6{,}183{,}983{,}786),
```

proving the ceiling in (RWZ-R4.2). The exact integer separation margin is

```math
3^{53}-511\cdot2^{75}
=78{,}211{,}485{,}708{,}910{,}263{,}207{,}475>0.
```

Since `CCA-R11.3` gives $x_{\min}<2^{75}$, apply `RWZ-R3` with $(h,s)=(8,53)$.
The exact ceilings are

```math
\left\lceil\frac{6{,}183{,}983{,}786-1}{53}\right\rceil
=116{,}678{,}940,
```

```math
\left\lceil\frac{6{,}183{,}983{,}786-54}{53}\right\rceil
=116{,}678{,}939,
```

which prove (RWZ-R4.3)--(RWZ-R4.4). Substitution of
$\sigma(L)\ge58{,}339{,}470$ into `OAC-R17.2` isolates the integer floor in
(RWZ-R4.5). Substitution into `CCA-R11.4`, using the upper mechanical
envelope of `CCA-R10.2`, gives the strict upper bound
$36{,}792{,}370{,}770{,}423{,}408{,}541{,}086.956\ldots$, proving
(RWZ-R4.6). $\square$

**Compute Support.** The outward-rounded 384-bit MPFR certificate, exact
integer arithmetic, and reproduction command are recorded in
[RWZ-return-audit.md](../archive/audits/RWZ-return-audit.md) and implemented by
[`tools/verify_rwz_bounds.py`](../../../../../../tools/verify_rwz_bounds.py), with
the focused regression check
[`tests/test_verify_rwz_bounds.py`](../../../../../../tests/test_verify_rwz_bounds.py).

## RWZ-R5. Exact-Height Defect-Rank Tradeoff

**Status: Proved in the common cycle context with the additional `XRS-R12`
and `CCA-R9` hypotheses.**

Let

```math
H:=\operatorname{ht}(L),
\qquad
N_\ell:=\#\{t:L_t=\ell\},
\qquad
s_\ell:=1+\left\lfloor\log_3(2^\ell x_{\min})\right\rfloor.
\tag{RWZ-R5.1}
```

**Bound Result.** For $0\le\ell\le H$,

```math
\boxed{N_\ell\le1+s_\ell r_{\mathrm{def}}(L),}
\tag{RWZ-R5.2}
```

and hence

```math
\boxed{
u\le H+1+r_{\mathrm{def}}(L)\sum_{\ell=0}^{H}s_\ell,}
\tag{RWZ-R5.3}
```

```math
\boxed{
r_{\mathrm{def}}(L)
\ge
\left\lceil
\frac{u-H-1}{
\displaystyle\sum_{\ell=0}^{H}
\left(1+\lfloor\log_3(2^\ell x_{\min})\rfloor\right)}
\right\rceil.}
\tag{RWZ-R5.4}
```

**Proof.** At exact height $\ell$, (RWZ-R3.3) places the states in an
interval of width less than $2^\ell x_{\min}<3^{s_\ell}$. Apply
`RWZ-R2.3` and then the first factor-complexity bound in `RWZ-R3.5` to obtain
(RWZ-R5.2). Summing $\sum_{\ell=0}^{H}N_\ell=u$ proves
(RWZ-R5.3)--(RWZ-R5.4). $\square$

## RWZ-R6. Truncated-Filter Row Mass And Edge Divisors

**Status: Proved for every nonempty upper filter in a coprime legal ideal in
the positive common context. The multiplier clauses additionally assume
full-$D$ neutrality.**

Let the irredundant minimal generators of $F\subseteq I(L)$ be
$c_i=\Phi(a_i,b_i)$ in the canonical coordinates (RWZ-C.1a), ordered as

```math
(a_1,b_1),\ldots,(a_k,b_k),
\qquad
a_1<\cdots<a_k,
\qquad
b_1>\cdots>b_k.
```

Put

```math
\mathcal R_L:=\{b:\exists a\ (a,b)\in I(L)\},
```

and, for $b\in\mathcal R_L$ in the ambient generator range, put

```math
r_F(b):=\max\{a_i:b_i\ge b\},
\qquad
\ell_L(b):=\min\{a:(a,b)\in I(L)\},
```

```math
\mathcal B_F:=\{b\in\mathcal R_L:\ell_L(b)\le r_F(b)\},
\qquad
w_F(b):=r_F(b)-\ell_L(b)+1.
```

Then

```math
\boxed{
S_+(F)
=
\sum_{b\in\mathcal B_F}
2^{u+\ell_L(b)-b-3}3^{b-1}
\left(2^{w_F(b)}-1\right).}
\tag{RWZ-R6.1}
```

Let

```math
b_{\mathrm{top}}(F):=\max\mathcal B_F=b_1,
\qquad
b_{\mathrm{bot}}(F):=\min\mathcal B_F.
```

The top row is the unique row of least dyadic valuation, so

```math
\boxed{
\nu_2(S_+(F))
=u+\ell_L(b_{\mathrm{top}}(F))-b_{\mathrm{top}}(F)-3.}
\tag{RWZ-R6.2}
```

After division by this exact dyadic factor,

```math
\boxed{
3^{b_{\mathrm{bot}}(F)-1}
\mid
\frac{S_+(F)}
{2^{u+\ell_L(b_{\mathrm{top}}(F))-b_{\mathrm{top}}(F)-3}}.}
\tag{RWZ-R6.3}
```

If $S_+(F)=mD$ with $m\in\mathbb Z_{>0}$, define

```math
\operatorname{edge}_2(F):=2+\nu_2(m),
\qquad
\operatorname{edge}_3(F):=b_{\mathrm{bot}}(F)-1.
```

Then

```math
\boxed{
\operatorname{edge}_2(F)
=u+\ell_L(b_{\mathrm{top}}(F))-b_{\mathrm{top}}(F)-1,
\qquad
2^{\operatorname{edge}_2(F)-2}
3^{\operatorname{edge}_3(F)}\mid m.}
\tag{RWZ-R6.4}
```

**Proof.** In ordinary product coordinates, the semigroup down-set $I(L)$
is an up-set. Its intersection with the ambient staircase therefore has row
$b$ equal to the integer interval
$\ell_L(b)\le a\le r_F(b)$. Summing
$s_+(\Phi(a,b))=2^{u+a-b-3}3^{b-1}$ over that interval proves
(RWZ-R6.1).

If $b<b_{\mathrm{top}}(F)$, upward closure gives
$\ell_L(b)\ge\ell_L(b_{\mathrm{top}}(F))$. Hence the dyadic exponent of
row $b$ exceeds the top-row exponent by

```math
\ell_L(b)-\ell_L(b_{\mathrm{top}}(F))
+b_{\mathrm{top}}(F)-b>0.
```

The factor $2^{w_F(b)}-1$ is odd, so the top row is the unique least-valued
term and proves (RWZ-R6.2). Every row retains the factor
$3^{b_{\mathrm{bot}}(F)-1}$ after division by that dyadic power, proving
(RWZ-R6.3). Finally $\gcd(D,6)=1$ transfers both divisors to $m$ and proves
(RWZ-R6.4). $\square$

**Discussion.** Equation (RWZ-R6.3) is a divisor statement, not an exact
ternary valuation. The left edge $\ell_L(b)$ is indispensable; replacing it
by $1$ recovers the invalid ambient-staircase substitution rejected in the
first RWZ audit.

## RWZ-R7. Neutral-Filter Edge Budget And Diagonal-Cap Collision

**Status: Proved for every full-$D$ neutral upper filter in the `RWZ-R6`
domain. The word-prefix clause additionally assumes the exact decoded child
rung supplied by `OAC-R2` and `OAC-R18`.**

Put

```math
\lambda_3:=\log_2 3,
\qquad
\Lambda_{n,u}:=\frac{2^n}{3^u},
\qquad
\mathfrak B_k(n,u)
:=\log_2\frac{k\Lambda_{n,u}}{\Lambda_{n,u}-1}.
```

**Bound Result.** If $S_+(F)=mD$, then

```math
\boxed{
S_+(F)<\frac{k\Lambda_{n,u}}4,3^u,
\qquad
m<\frac{k\Lambda_{n,u}}{4(\Lambda_{n,u}-1)}.}
\tag{RWZ-R7.1}
```

Consequently,

```math
\boxed{
\operatorname{edge}_2(F)
+\lambda_3\operatorname{edge}_3(F)
<\mathfrak B_k(n,u).}
\tag{RWZ-R7.2}
```

With

```math
t_{\mathrm{first}}(F):=u-b_{\mathrm{top}}(F),
\qquad
t_{\mathrm{last}}(F):=u-b_{\mathrm{bot}}(F),
```

one also has

```math
\boxed{
t_{\mathrm{first}}(F)
\le\operatorname{edge}_2(F)<\mathfrak B_k(n,u),
\qquad
t_{\mathrm{last}}(F)
=u-1-\operatorname{edge}_3(F).}
\tag{RWZ-R7.3}
```

Define the nondecreasing filter cap profile

```math
\operatorname{cap}_F(t)
:=\max\bigl(\{a_i:u-b_i\le t\}\cup\{0\}\bigr).
```

In temporal coordinates the filter and legal child $L'$ are exactly

```math
\boxed{
F
=\{(t,h):U_t-\operatorname{cap}_F(t)<h\le L_t\},
\qquad
L'_t=\min\bigl(L_t,U_t-\operatorname{cap}_F(t)\bigr).}
\tag{RWZ-R7.4}
```

For the canonical zero-prefix and physical one-position coordinates,

```math
\boxed{
\mathfrak p_t(L')
=\max\bigl(\mathfrak p_t(L),\operatorname{cap}_F(t)\bigr),
\qquad
j_t(L')
=\max\bigl(j_t(L),t+\operatorname{cap}_F(t)\bigr).}
\tag{RWZ-R7.5}
```

The first affected phase satisfies

```math
\boxed{
\operatorname{edge}_2(F)
=j_{t_{\mathrm{first}}(F)}(L),
\qquad
\operatorname{lcp}(w(L),w(L'))
=\operatorname{edge}_2(F).}
\tag{RWZ-R7.6}
```

The exact rooted-numerator collision is

```math
\boxed{
\rho(L')-\rho(L)
=\sum_{t=0}^{u-1}
\left(
2^{\max(j_t(L),t+\operatorname{cap}_F(t))}-2^{j_t(L)}
\right)3^{u-1-t}
=4mD.}
\tag{RWZ-R7.7}
```

On the displayed row (RWZ-R4.1), every such filter satisfies

```math
\boxed{
\begin{aligned}
&\operatorname{edge}_2(F)\le76,
&&\operatorname{edge}_3(F)\le46,\\
&t_{\mathrm{first}}(F)\le76,
&&t_{\mathrm{last}}(F)\ge u-47,\\
&a_1\le44,
&&t_{\mathrm{last}}(F)-t_{\mathrm{first}}(F)\ge u-123.
\end{aligned}}
\tag{RWZ-R7.8}
```

**Proof.** `SDP-R18f.14` bounds the actual mass by the ambient staircase
mass. Gap positivity gives
$a_i<(z/u)(u-b_i)$. Substitution in each ambient path term yields the strict
bound $S_+(F)<k\Lambda_{n,u}3^u/4$, and division by
$D=3^u(\Lambda_{n,u}-1)$ proves (RWZ-R7.1). The divisor in (RWZ-R6.4) gives
$m\ge2^{\operatorname{edge}_2-2}3^{\operatorname{edge}_3}$; taking base-two
logarithms proves (RWZ-R7.2). Since the first actual row has
$\ell_L(b_{\mathrm{top}})=\mathfrak p_{t_{\mathrm{first}}}(L)+1$,
(RWZ-R6.4) proves (RWZ-R7.3) and the first equality in (RWZ-R7.6).

The coordinate correspondence
$a=U_t-h+1$, $b=u-t$ proves (RWZ-R7.4)--(RWZ-R7.5). Summing the changed
rooted-numerator terms gives $4S_+(F)=4mD$, proving (RWZ-R7.7).
`OAC-R18.5` gives the common-prefix equality in (RWZ-R7.6).

On (RWZ-R4.1), $k\le z-1$ and directed evaluation gives
$\mathfrak B_{z-1}<76.245$. Equations (RWZ-R7.2)--(RWZ-R7.3), integrality,
and $a_1<(z/u)t_{\mathrm{first}}$ give (RWZ-R7.8). $\square$

**Compute Support.** The displayed-row interval endpoints and integer
ceilings in (RWZ-R7.8) are certified in
[RWZ-filter-repair-audit.md](../archive/audits/RWZ-filter-repair-audit.md) by
[`tools/verify_rwz_bounds.py`](../../../../../../tools/verify_rwz_bounds.py).

## RWZ-R8. Principal Neutral-Filter Exclusion On The Displayed Row

**Status: Proved for a hypothetical cycle ideal on the displayed row
(RWZ-R4.1), conditional on the same verified-basin and cycle-facing imports
as `CCA-R11` and `SDP-R8`.**

Assume $F$ is principal with generator $(a,b)$, and put
$t_0:=u-b$ and $r:=\operatorname{edge}_3(F)$. Then the affected phases form
one interval

```math
\boxed{
t_0\le t\le t_{\mathrm{last}}(F),
\qquad
\mathfrak p_t(L)<a.}
\tag{RWZ-R8.1}
```

**Bound Result.** The positive-gap defect rank obeys

```math
\boxed{r_{\mathrm{def}}(L)\le a+r.}
\tag{RWZ-R8.2}
```

More generally, if $z/u\le1/\lambda_3$, then

```math
\boxed{
r_{\mathrm{def}}(L)
<2\frac zu
+\frac{\mathfrak B_1(n,u)-2}{\lambda_3}.}
\tag{RWZ-R8.3}
```

On (RWZ-R4.1),

```math
\boxed{
r_{\mathrm{def}}(L)<25.157,
\qquad
r_{\mathrm{def}}(L)\le25<41.}
\tag{RWZ-R8.4}
```

Therefore

```math
\boxed{
\text{the displayed-row hypothetical cycle ideal contains no principal
full-$D$ neutral upper filter}.}
\tag{RWZ-R8.5}
```

An independent low-height contradiction follows from

```math
\boxed{
\operatorname{low}_h(L)
\le
\left\lceil\frac{(a+h)u}{z}\right\rceil+r.}
\tag{RWZ-R8.6}
```

Indeed, the displayed-row edge budget gives $a\le23$ and $r\le23$, whence

```math
\boxed{
\operatorname{low}_4(L)\le70<3{,}370{,}832{,}656,
\qquad
\operatorname{low}_3(L)\le68<176{,}343{,}262.}
\tag{RWZ-R8.7}
```

**Proof.** Since
$\mathfrak p_{t+1}(L)-\mathfrak p_t(L)=g_t\ge0$, a constant principal cap
meets the parent exactly on the interval in (RWZ-R8.1). Before its last
affected phase there are at most $a-1$ positive increments; only $r+1$ gap
positions remain afterward. This proves (RWZ-R8.2).

Let $\ell:=\operatorname{edge}_2(F)$. Gap positivity and (RWZ-R7.2) give

```math
a<\frac zu\ell,
\qquad
r<\frac{\mathfrak B_1(n,u)-\ell}{\lambda_3}.
```

Combine these with (RWZ-R8.2). When $z/u\le1/\lambda_3$, the resulting
affine bound is maximized at $\ell=2$, proving (RWZ-R8.3). Directed
evaluation on (RWZ-R4.1) proves (RWZ-R8.4), contradicting the imported
`SDP-R8.1` floor $r_{\mathrm{def}}(L)\ge41$ and proving (RWZ-R8.5).

For (RWZ-R8.6), if $t\le t_{\mathrm{last}}(F)$ and $L_t\le h$, then
$U_t=\mathfrak p_t(L)+L_t\le a+h-1$. There are at most
$\lceil(a+h)u/z\rceil$ such phases and only $r$ later phases. Substitution
of $a,r\le23$ contradicts `CCA-R11.7`, proving (RWZ-R8.7). $\square$

**Compute Support.** The directed interval certificate in
[RWZ-filter-repair-audit.md](../archive/audits/RWZ-filter-repair-audit.md) also verifies the
stronger finite integer ceiling $r_{\mathrm{def}}(L)\le24$; the analytic
bound (RWZ-R8.4) already proves exclusion.

## RWZ-R9. Two-Generator Survivor Restrictions

**Status: Proved on the displayed row for a hypothetical cycle ideal with a
nonempty proper full-$D$ neutral two-generator upper filter whose deletion
is a decoded positive legal child. The parent and child satisfy the
cycle-facing `XRS-R12`/`CCA-R11` imports used below. This is a restriction,
not an exclusion.**

Assume $F$ has exactly two canonical Frobenius generators
$\Phi(a_1,b_1),\Phi(a_2,b_2)$ and put $t_i:=u-b_i$. Then

```math
\boxed{
\begin{aligned}
&\operatorname{edge}_2(F)\le41,
&&\operatorname{edge}_3(F)\le24,\\
&t_1\le41,
&&a_1\le23,\\
&t_{\mathrm{last}}(F)\ge u-25.
\end{aligned}}
\tag{RWZ-R9.1}
```

**Bound Result.** Every surviving two-generator filter satisfies

```math
\boxed{
a_2\ge1{,}971{,}810{,}682,
\qquad
t_2\ge88{,}014{,}609{,}702.}
\tag{RWZ-R9.2}
```

On $t_2\le t\le t_{\mathrm{last}}(F)$ the decoded child has

```math
\boxed{
\mathfrak p_t(L')=a_2,
\qquad
j_t(L')=t+a_2,}
\tag{RWZ-R9.3}
```

so it contains
$t_{\mathrm{last}}(F)-t_2$ consecutive odd transitions.

**Proof.** Since
$\mathfrak B_2(n,u)=\mathfrak B_1(n,u)+1<41.018$, (RWZ-R7.2)--(RWZ-R7.3)
give (RWZ-R9.1). Monotonicity of $\mathfrak p_t(L)$ and actual occupation
of the second cap give
$\mathfrak p_t(L)<a_2$ for every $t\le t_{\mathrm{last}}(F)$. Thus all
parent phases of height at most four before that endpoint satisfy
$U_t\le a_2+3$. At most $24$ phases follow it, so `CCA-R11.7` implies

```math
3{,}370{,}832{,}656
\le
\left\lceil\frac{(a_2+4)u}{z}\right\rceil+24,
```

whose least integral solution is the first bound in (RWZ-R9.2).

Equation (RWZ-R7.5) gives (RWZ-R9.3). A run of $R$ consecutive odd branches
starting at state $x$ forces
$x\equiv-1\pmod{2^R}$ and hence $x\ge2^R-1$. For the exact child,
`XRS-R12` gives

```math
x'_{t_2}<2^{L'_{t_2}+1}x'_0
=2^{U_{t_2}-a_2+1}x'_0.
```

The exact rung difference, (RWZ-R7.1) with $k=2$, and
$\mathfrak B_2<41.018$ give $m<2^{40}$. Together with $x_0<2^{75}$ this
gives $x'_0=x_0+4m<2^{76}$. Therefore

```math
t_{\mathrm{last}}(F)-t_2
\le U_{t_2}-a_2+77.
```

Using $t_{\mathrm{last}}(F)\ge u-25$ and the first bound in (RWZ-R9.2)
gives
$\lfloor t_2n/u\rfloor\ge u+a_2-102$, whose least integral solution is
$t_2=88{,}014{,}609{,}702$. $\square$

**Compute Support.** Exact integer endpoint isolation and the directed
budgets are recorded in
[RWZ-filter-repair-audit.md](../archive/audits/RWZ-filter-repair-audit.md).

## RWZ-R10. Exact Two-Sided Multiplier Decoder And Extreme-Edge Exclusion

**Status: Proved for a full-$D$ neutral two-generator filter on the displayed
row in the `RWZ-R6`--`RWZ-R7` domain. No verified-basin or state-size bound is
used.**

Put

```math
p_t:=\mathfrak p_t(L),
\qquad
c_t:=\operatorname{cap}_F(t),
```

and define

```math
\kappa_t:=
\begin{cases}
2^{t+p_t-2}\left(2^{c_t-p_t}-1\right),&p_t<c_t,\\
0,&p_t\ge c_t.
\end{cases}
\tag{RWZ-R10.1}
```

Then

```math
\boxed{
mD=\sum_{t=0}^{u-1}\kappa_t3^{u-1-t}.}
\tag{RWZ-R10.2}
```

On the displayed row, `RWZ-R7.1` with $k=2$ gives

```math
0<m<\frac{\Lambda_{n,u}}{2(\Lambda_{n,u}-1)}
<2^{39.018}<\min(2^{40},3^{25}).
\tag{RWZ-R10.3}
```

For an integer $x$ and $M\ge2$, let $[x]_M\in\{0,\ldots,M-1\}$ denote its
least residue. The exact multiplier is determined independently at both
temporal ends:

```math
\boxed{
m=
\left[
D^{-1}\sum_{t=0}^{41}\kappa_t3^{u-1-t}
\right]_{2^{40}},}
\tag{RWZ-R10.4}
```

```math
\boxed{
m=
\left[
D^{-1}\sum_{t=u-25}^{u-1}\kappa_t3^{u-1-t}
\right]_{3^{25}}.}
\tag{RWZ-R10.5}
```

Both formulas use the actual cap $c_t$ in their retained windows. In
particular, an activation of the second cap inside either window is retained;
no lower bound on $t_2$ is assumed.

**Bound Result.** Every such two-generator filter satisfies

```math
\boxed{\operatorname{edge}_3(F)\le23.}
\tag{RWZ-R10.6}
```

**Proof.** Equation (RWZ-R10.2) is (RWZ-R7.7) divided by $4$. Whenever
$p_t<c_t$, the affected position has $t+p_t\ge2$, so $\kappa_t$ is integral.
Modulo $2^{40}$, every term with $t\ge42$ vanishes because
$t+p_t-2\ge40$. Since $D$ is odd and $0<m<2^{40}$, taking the least residue
gives (RWZ-R10.4). Modulo $3^{25}$, every term with $t\le u-26$ vanishes.
Since $3\nmid D$ and $0<m<3^{25}$, the same argument gives (RWZ-R10.5).

It remains to exclude $r:=\operatorname{edge}_3(F)=24$. The edge budget
(RWZ-R7.2), multiplier bound, top contact, and gap positivity force

```math
\operatorname{edge}_2(F)=2,
\qquad
m=3^{24},
\qquad
(t_1,p_{t_1},a_1)=(2,0,1).
\tag{RWZ-R10.7}
```

Before phase $5$, a second cap can activate only at $t_2=4$, when necessarily
$a_2=2$; $t_2=3$ is impossible by $a_1<a_2<(z/u)t_2$. Direct reduction of
(RWZ-R10.2) modulo $8$ therefore has the same three possible residues with
or without this early activation:

```math
\sum_t\kappa_t3^{u-1-t}
\equiv
\begin{cases}
3,&p_3\ge1,\\
3+2=5,&p_3=0,\ p_4\ge1,\\
3+2+4=1,&p_3=p_4=0
\end{cases}
\pmod8.
\tag{RWZ-R10.8}
```

All terms from $t\ge5$ vanish modulo $8$. But $u$ is even, so

```math
mD\equiv3^{24}(-3^u)\equiv7\pmod8,
```

contradicting (RWZ-R10.8). Thus $r\ne24$, proving (RWZ-R10.6). $\square$

## RWZ-R11. Primitive Two-Cap S-Unit Normal Form

**Status: Proved for every full-$D$ neutral two-generator upper filter in the
coprime positive `RWZ-R6`--`RWZ-R7` domain. The last-$25$ clauses additionally
use the displayed row and $t_2\le u-25$. No verified-basin or state-size bound
is used.**

Let the two irredundant generators be
$c_i:=\Phi(a_i,b_i)$, where $a_1<a_2$ and $b_1>b_2$, and put

```math
t_i:=u-b_i,
\qquad
p_t:=\mathfrak p_t(L),
\qquad
j_t:=t+p_t.
```

The two nonempty affected intervals are

```math
I_1=[t_1,q_1],
\qquad
q_1:=\max\{t_1\le t<t_2:p_t<a_1\},
```

```math
I_2=[t_2,q],
\qquad
q:=\max\{t\ge t_2:p_t<a_2\}
=t_{\mathrm{last}}(F).
\tag{RWZ-R11.1}
```

Define

```math
\begin{aligned}
&\ell:=j_{t_1}=\operatorname{edge}_2(F),
&&r:=u-1-q=\operatorname{edge}_3(F),\\
&d:=j_{t_2}-\ell\ge1,
&&s:=q-q_1\ge1,\\
&h_1:=q_1-t_1+1,
&&h_2:=q-t_2+1,\\
&\delta_i:=a_i-p_{t_i}\ge1,
&&m=2^{\ell-2}3^r\mu.
\end{aligned}
\tag{RWZ-R11.2}
```

Then $\mu\in\mathbb Z_{>0}$ is odd. Introduce the theorem-local primitive
block masses

```math
\mathcal P_1
:=
\sum_{t=t_1}^{q_1}
2^{j_t-\ell}(2^{a_1-p_t}-1)3^{q_1-t},
```

```math
\mathcal P_2
:=
\sum_{t=t_2}^{q}
2^{j_t-j_{t_2}}(2^{a_2-p_t}-1)3^{q-t}.
```

Both are positive odd integers, and the exact collision has the primitive
two-block form

```math
\boxed{
\mu D=3^s\mathcal P_1+2^d\mathcal P_2.}
\tag{RWZ-R11.3}
```

For $q_2:=q$ and

```math
e_{i,k}:=p_{t_i+k}-p_{t_i},
\qquad
0=e_{i,0}\le e_{i,k}\le\delta_i-1,
```

one has the exact expansion

```math
\boxed{
\mathcal P_i
=\sum_{k=0}^{h_i-1}
2^k(2^{\delta_i}-2^{e_{i,k}})3^{h_i-1-k}.}
\tag{RWZ-R11.4}
```

**Bound Result.** Each primitive block satisfies

```math
\boxed{
(2^{\delta_i}-1)3^{h_i-1}
\le\mathcal P_i
<2^{\delta_i}(3^{h_i}-2^{h_i}).}
\tag{RWZ-R11.5}
```

Its endpoint controls the ternary unit condition:

```math
3\nmid\mathcal P_i
\iff
a_i-p_{q_i}\equiv1\pmod2.
\tag{RWZ-R11.6}
```

The exact residual valuations and modular gates are

```math
\boxed{
\begin{aligned}
\nu_2(\mu D-3^s\mathcal P_1)&=d,\\
\nu_3(\mu D-2^d\mathcal P_2)&=s+\nu_3(\mathcal P_1),\\
\mathcal P_1&\equiv\mu D3^{-s}\pmod{2^d},\\
\mathcal P_2&\equiv\mu D2^{-d}\pmod{3^s}.
\end{aligned}}
\tag{RWZ-R11.7}
```

They become exact least-residue pins under either corresponding size
condition:

```math
2^d\ge2^{\delta_1}(3^{h_1}-2^{h_1})
\Longrightarrow
\mathcal P_1=[\mu D3^{-s}]_{2^d},
```

```math
3^s\ge2^{\delta_2}(3^{h_2}-2^{h_2})
\Longrightarrow
\mathcal P_2=[\mu D2^{-d}]_{3^s}.
\tag{RWZ-R11.8}
```

The geometry distinguishes three cases:

```math
\begin{array}{c|c|c}
\text{case}&\text{exact condition}&q_1\\ \hline
\text{overlap}
&p_{t_2}<a_1
\iff c_1\vee c_2\in I(L)&t_2-1\\
\text{disjoint seam}
&p_{t_2-1}<a_1\le p_{t_2}&t_2-1\\
\text{genuine gap}
&q_1\le t_2-2&q_1.
\end{array}
\tag{RWZ-R11.9}
```

Thus $q_1=t_2-1$ alone does not prove overlap. With

```math
g_{\mathrm{sep}}:=t_2-q_1-1,
\qquad
s=h_2+g_{\mathrm{sep}},
```

one has $g_{\mathrm{sep}}=0$ in the first two cases and
$g_{\mathrm{sep}}>0$ in the third. In particular,

```math
3^{g_{\mathrm{sep}}}\ge2^{\delta_2}
\Longrightarrow
\mathcal P_2=[\mu D2^{-d}]_{3^s}.
\tag{RWZ-R11.10}
```

**Bound Result.** The edge-normalized multiplier and first-cap deficit obey

```math
1\le\mu
<2^{\mathfrak B_2(n,u)-\ell-\lambda_3r},
```

```math
2^{\delta_1}-1
<\mu(\Lambda_{n,u}-1)3^{r+t_1+1}
<2^{1-\ell}\Lambda_{n,u}3^{t_1+1}.
\tag{RWZ-R11.11}
```

Put $\Delta:=t_2-t_1$ and

```math
\mathcal C_{12}
:=\mu(\Lambda_{n,u}-1)3^{r+t_2+1}.
```

**Bound Result.**
The two blocks also satisfy the row-cancelled sandwich

```math
\boxed{
\begin{aligned}
&(2^{\delta_1}-1)3^\Delta
+2^d(2^{\delta_2}-1)
\le\mathcal C_{12}\\
&\quad<
2^{\delta_1}3^{\Delta+1}
\left(1-\left(\frac23\right)^{h_1}\right)
+3\,2^{d+\delta_2}
\left(1-\left(\frac23\right)^{h_2}\right).
\end{aligned}}
\tag{RWZ-R11.12}
```

Finally, on the displayed row assume $t_2\le u-25$ and put

```math
\bar a_2:=z-a_2,
\qquad
v_j:=z-p_{u-1-j},
\qquad
w_j:=v_j-\bar a_2.
```

Then

```math
v_{r-1}\le\bar a_2<v_r,
\qquad
1\le w_r\le\cdots\le w_{24},
\qquad
v_j\ge\left\lceil\frac{(j+1)z}{u}\right\rceil,
\tag{RWZ-R11.13}
```

where $v_{-1}:=z-p_u=0$ when $r=0$. In
$\mathbb Z/3^{25}\mathbb Z$, every negative power of $2$ below denotes a
unit, and `RWZ-R10.5` becomes

```math
\boxed{
m=
\left[
2^{-\bar a_2-3}
\sum_{j=r}^{24}
\left(\frac32\right)^j(1-2^{-w_j})
\right]_{3^{25}}.}
\tag{RWZ-R11.14}
```

More strongly,

```math
\boxed{
\mu=
\left[
2^{-(\ell+\bar a_2+r+1)}
\sum_{k=0}^{24-r}
\left(\frac32\right)^k(1-2^{-w_{r+k}})
\right]_{3^{25-r}}.}
\tag{RWZ-R11.15}
```

The bottom deficit also decides whether the displayed ternary edge is exact:

```math
3\mid\mu
\iff3\mid\mathcal P_2
\iff a_2-p_q\equiv0\pmod2.
\tag{RWZ-R11.16}
```

Hence $\nu_3(m)=r$ exactly when $a_2-p_q$ is odd; otherwise
$\nu_3(m)\ge r+1$. If $t_2>u-25$, formulas (RWZ-R11.14)--(RWZ-R11.15) are
not asserted; the actual two-cap transition must remain in (RWZ-R10.5).

**Proof.** Generator membership makes both intervals in (RWZ-R11.1)
nonempty. Factoring $2^{\ell-2}3^r$ from (RWZ-R10.2) gives
(RWZ-R11.3). `RWZ-R6.2`--`RWZ-R6.4` make $\mu$ a positive odd integer.
The $k=0$ summand in (RWZ-R11.4) is odd and every later summand is even,
proving oddness. Formula (RWZ-R11.4), termwise comparison, and the final
summand modulo $3$ prove (RWZ-R11.5)--(RWZ-R11.7).

The size bounds give (RWZ-R11.8). The join is
$c_1\vee c_2=\Phi(a_1,b_2)$, whose membership is exactly
$p_{t_2}<a_1$; monotonicity gives (RWZ-R11.9)--(RWZ-R11.10).
`RWZ-R7.1` and the first term of $\mathcal P_1$ prove
(RWZ-R11.11). Dividing (RWZ-R11.3) by $3^{h_2-1}$ and applying
(RWZ-R11.5) proves (RWZ-R11.12).

For the last-$25$ clauses, substitute $t=u-1-j$ into (RWZ-R10.5). Since
$D\equiv2^n\pmod{3^{25}}$ and $n=u+z$, the powers of $2$ reduce to the
factor $2^{-\bar a_2-3}$. Division by $3^r$ proves (RWZ-R11.15), and
$0<\mu<3^{25-r}$ makes it an exact least-residue identity. Monotonicity and
$p_t\le U_t$ prove (RWZ-R11.13). Reducing (RWZ-R11.3) modulo $3$ and using
(RWZ-R11.6) proves (RWZ-R11.16). $\square$

## RWZ-R12. Next Ternary-Edge Exclusion On The Displayed Row

**Status: Proved for every full-$D$ neutral two-generator upper filter on the
displayed row in the `RWZ-R6`--`RWZ-R7` domain. The proof is an exact
analytic--congruential finite certificate and uses no verified-basin or
state-size bound.**

**Bound Result.** Every such filter satisfies

```math
\boxed{\operatorname{edge}_3(F)\le22.}
\tag{RWZ-R12.1}
```

**Proof.** By `RWZ-R10.6`, it remains to exclude
$r:=\operatorname{edge}_3(F)=23$. Write

```math
e:=\operatorname{edge}_2(F),
\qquad
m=2^{e-2}3^{23}\mu,
\qquad
\eta:=\Lambda_{n,u}-1.
```

The edge budget, top contact, gap positivity, and exact multiplier ceiling
$M=556{,}387{,}125{,}038$ leave exactly

```math
\begin{array}{c|c|c|c}
e&t_1&p_{t_1}&(a_1,\mu)\\ \hline
2&2&0&(1,1),(1,3),(1,5)\\
3&3&0&(1,1)\\
4&4&0&(1,1),(2,1).
\end{array}
\tag{RWZ-R12.2}
```

Let $H$ denote the direct mass sum in (RWZ-R10.2). Since
$u\equiv0\pmod{64}$,

```math
D\equiv-1\pmod{256},
\qquad
3^{23}\equiv75\pmod{256}.
```

The complete first-cap reachable residues and direct targets are

```math
\begin{array}{c|c|c}
(e,a_1)&H^{(1)}\pmod{256}&mD\pmod{256}\\ \hline
(2,1)&\{19,117,97,169,217,249,185,57\}&\{181,31,137\}\\
(3,1)&\{98,78,150,198,230,166,38\}&\{106\}\\
(4,1)&\{236,52,100,132,68,196\}&\{212\}\\
(4,2)&\{12,44,60,76,84,108,116,140,156,180,188,196,204,236,244,252\}&\{212\}.
\end{array}
\tag{RWZ-R12.3}
```

The sets are disjoint. The full tail correction after a second cap at $t_2$
is divisible by $2^{t_2+a_1-2}$. Therefore every surviving schedule must
satisfy

```math
t_2\le9-a_1,
\qquad
a_2\le4.
\tag{RWZ-R12.4}
```

Normalize the exact real collision by
$2^{e-2}3^{u-1-t_1}$ and put
$x:=2/3$, $A:=a_2$, and $s_2:=t_2-e$. Since $t_1=e$ throughout
(RWZ-R12.2), one has the following real identity and bound. In the residual
congruences below, every power of $3$ in a denominator is a modular unit.

```math
G:=\frac{H}{2^{e-2}3^{u-1-t_1}}
=\mu3^{23+t_1+1}\eta
<3(2^{a_1}-1)+3(2^A-2^{a_1})x^{s_2}.
\tag{RWZ-R12.5}
```

The strict multiplier endpoint gives

```math
\frac1{2M+1}\le\eta<\frac1{2M-1}.
\tag{RWZ-R12.6}
```

The coupled gap-positive $(A,s_2)$ schedules in (RWZ-R12.4) yield

```math
e=4:
\quad
G<\frac{59}{3}
<\frac{3^{28}}{2M+1}
\le3^{28}\eta,
```

```math
e=2,\ \mu=5:
\quad
G<\frac{691}{81}
<\frac{5\cdot3^{26}}{2M+1}
\le5\cdot3^{26}\eta.
\tag{RWZ-R12.7}
```

These contradictions remove both $e=4$ cells and the $e=2$, $\mu=5$
cell. For $e=2$, $\mu=3$, the direct target is $7\pmod8$, while every
first-cap residue is in $\{1,3,5\}$ and the earliest legal second-cap
correction is divisible by $8$.

For $e=2$, $\mu=1$, exact cross-multiplication gives

```math
\frac94<3^{26}\eta<\frac73.
\tag{RWZ-R12.8}
```

Let $\theta_1$ be the first positive offset from $t_1$ at which
$p_t\ge1$. The first five post-switch phases show that every omitted
schedule has

```math
G\ge\frac{46{,}309}{19{,}683}
>\frac73.
```

Thus only

```math
(A,s_2,\theta_1)
\in
\{(2,4,1),(2,5,1),(2,6,1),(2,6,2),(3,6,1)\}
\tag{RWZ-R12.9}
```

remains. Their residual-$Q=6$ normalized residues are respectively

```math
33,1,1,23,1\pmod{64},
```

while the target is $-3^{26}\equiv23\pmod{64}$. The sole match has

```math
G\equiv1+\frac23\equiv87\pmod{128},
\qquad
-3^{26}\equiv23\pmod{128},
\tag{RWZ-R12.10}
```

and is therefore impossible.

It remains to exclude $e=3$. In $\mathbb Z/128\mathbb Z$, put

```math
C_j:=\sum_{i=0}^{j-1}x^i,
\qquad
(C_1,\ldots,C_7)=(1,87,59,83,99,67,3),
```

with target $-3^{27}\equiv69$. The threshold decomposition for every
localized second cap requires $C_{\theta_1}$ to belong to

```math
\begin{array}{c|c|c}
A&s_2&\text{required residues}\\ \hline
2&1,2,3,4,5&65;109;53;101;5\\
3&3&37,117,85,21\\
3&4&5,101,37\\
3&5&69,5\\
4&4&69,5,101,37\\
4&5&69,5.
\end{array}
\tag{RWZ-R12.11}
```

None is one of the seven values of $C_j$. All cells in (RWZ-R12.2) are
excluded, so $r\ne23$; `RWZ-R10.6` now gives (RWZ-R12.1). $\square$

**Compute Support.** The directed endpoint
$M=556{,}387{,}125{,}038$ is the certified strict $k=2$ multiplier ceiling
from [RWZ-filter-repair-audit.md](../archive/audits/RWZ-filter-repair-audit.md). The finite
residue and threshold tables above are part of the symbolic proof; no prefix
probe outcome is imported.

## RWZ-R13. Affine Identity-Prefix Rigidity

**Status: Proved for binary affine words modulo the fixed parent determinant
$D=2^n-3^u>1$. The displayed row satisfies the hypotheses without a
verified-basin or state-size input.**

For a binary word $B$, let $|B|_1$ be its weight and use the repository
left-to-right action convention

```math
T_B(x)\equiv
2^{-|B|}\bigl(3^{|B|_1}x+\rho(B)\bigr)\pmod D.
\tag{RWZ-R13.1}
```

Thus $B$ is an affine identity word modulo $D$ exactly when

```math
D\mid\rho(B),
\qquad
D\mid 2^{|B|}-3^{|B|_1}.
\tag{RWZ-R13.2}
```

Assume

```math
\boxed{
D>2^z-1,
\qquad
D^2>
2^z
\bigl(3^{\lfloor u/2\rfloor}-2^{\lfloor u/2\rfloor}\bigr)
\bigl(3^{\lceil u/2\rceil}-2^{\lceil u/2\rceil}\bigr).}
\tag{RWZ-R13.3}
```

Then every length-$n$, weight-$u$ word $W$ satisfying $T_W=\operatorname{id}$
modulo $D$ has no nonempty proper prefix and no nonempty proper cyclic
contiguous factor satisfying (RWZ-R13.2). In particular, if

```math
\Sigma_D^{<n}:=
\left\{
(|B|,|B|_1):
B\in\{0,1\}^{|B|},\ 1\le |B|<n,\ T_B=\operatorname{id}\pmod D
\right\},
```

then

```math
\boxed{(n,u)\notin\left\langle\Sigma_D^{<n}\right\rangle_{\mathbb N}.}
\tag{RWZ-R13.4}
```

**Proof.** Write $W=UV$, where $U$ is a hypothetical nonempty proper
identity prefix, and put $\ell:=|U|$ and $v:=|U|_1$. Since
$T_{UV}=T_V\circ T_U$ and both $T_W$ and $T_U$ are identities, $T_V$ is
also an identity modulo $D$.

If $v=0$, then $U=0^\ell$, $\ell\le z$, and (RWZ-R13.2) forces
$D\mid2^\ell-1$, contrary to $D>2^z-1$. If $v=u$, the nonempty complement
$V$ is a pure-zero identity word of length at most $z$, giving the same
contradiction.

Now let $1\le v\le u-1$. If a length-$N$, weight-$K$ word $B$ has its ones
at $0\le j_0<\cdots<j_{K-1}<N$, then

```math
0<\rho(B)
=\sum_{r=0}^{K-1}2^{j_r}3^{K-1-r}
\le2^{N-K}(3^K-2^K),
\tag{RWZ-R13.5}
```

because $j_r\le N-K+r$. Both $\rho(U)$ and $\rho(V)$ are positive multiples
of $D$, so

```math
D^2\le\rho(U)\rho(V)
\le
2^z(3^v-2^v)(3^{u-v}-2^{u-v}).
\tag{RWZ-R13.6}
```

Writing $a=3/2$, the last product divided by $2^u$ is
$a^u+1-a^v-a^{u-v}$. The symmetric convex sum
$a^v+a^{u-v}$ is minimized at
$v\in\{\lfloor u/2\rfloor,\lceil u/2\rceil\}$, so (RWZ-R13.6)
contradicts (RWZ-R13.3).

If $W=AB$, then
$T_{BA}=T_A\circ T_W\circ T_A^{-1}$; every rotation of an identity word is
therefore an identity. A proper cyclic identity factor can be rotated into
prefix position and is excluded. Finally, concatenating identity words whose
signatures sum to $(n,u)$ would produce a target identity word with a proper
identity prefix, proving (RWZ-R13.4). $\square$

**Bound Result.** The displayed row (RWZ-R4.1) satisfies the stronger gate

```math
\boxed{D^2>2^z3^u.}
\tag{RWZ-R13.7}
```

Indeed, put $M=556{,}387{,}125{,}038$. Equation (RWZ-R12.6), the integer
inequality $M<2^{40}$, and $D=3^u(\Lambda_{n,u}-1)$ give

```math
\Lambda_{n,u}-1\ge\frac1{2M+1}>2^{-41}.
```

Since $3^{10}>2^{15}$,
$(2/3)^{100}<2^{-50}<\Lambda_{n,u}-1$. With $u>200$ and $z<u$,

```math
\frac{2^z}{3^u}
<\left(\frac23\right)^u
<\left(\frac23\right)^{200}
<(\Lambda_{n,u}-1)^2,
```

which is (RWZ-R13.7). This gate is strictly stronger than the second
inequality in (RWZ-R13.3), and, because $3^u>2^z$, it also gives
$D>2^z>2^z-1$.

**Sharp Scope Counterexample.** The implication “rooted affine first return
at a multiple of the target signature implies a proper power” is false. For

```math
(n,u,D)=(5,3,5),
\qquad
W=0001111110,
```

one has

```math
(|W|,|W|_1)=(10,6),
\qquad
\rho(W)=2^3(3^6-2^6)=5320,
\qquad
2^{10}-3^6=295,
\tag{RWZ-R13.8}
```

so $T_W=\operatorname{id}\pmod5$. No proper prefix has identity multiplier:
the pure-zero prefixes have lengths $1,2,3$, while a prefix $0^31^j$
would require $3+j\equiv3j\pmod4$, which is impossible. The only possible
repetition count is $2$, but the two length-$5$ halves differ, so $W$ is not
a proper power. This word contains the proper identity factor $11$; it is a
counterexample only to the rooted-prefix claim, not to a cyclic-atom claim.

**Discussion.** Because $\gcd(n,u)=1$, every length-$n$, weight-$u$ binary
word is already combinatorially primitive. A target-length theorem that
forces an affine identity word to be a proper power would therefore be an
exclusion theorem, not an intermediate consequence of atom factorization.
Result (RWZ-R13.4) closes the proper-identity-atom semigroup shortcut but does
not exclude the full target identity word or prove affine positive girth.

## RWZ-R14. Global Two-Cap Real Envelope

**Status: Proved for every full-$D$ neutral two-generator filter in the
coprime positive `RWZ-R6`--`RWZ-R11` domain. The displayed-row reductions use
no verified-basin or state-size input.**

Retain the notation of `RWZ-R11`, put

```math
p_\star:=p_{t_1}=\ell-t_1,
\qquad
\delta_1:=a_1-p_\star,
\qquad
(y)_+:=\max(y,0),
```

and let $c_t:=\operatorname{cap}_F(t)$. Dividing the exact collision by its
top edge gives

```math
\boxed{
\mathcal G_{\mathrm{cap}}
:=\mu(\Lambda_{n,u}-1)3^{r+t_1+1}
=\sum_{k=0}^{u-1-t_1}
\left(\frac23\right)^k2^{-p_\star}
\left(2^{c_{t_1+k}}-2^{p_{t_1+k}}\right)_+.}
\tag{RWZ-R14.1}
```

**Bound Result.** For an arbitrary second-cap position $t_2$,

```math
\boxed{
\begin{aligned}
\mathcal G_{\mathrm{cap}}
&<3(2^{\delta_1}-1)
+3\,2^{-p_\star}(2^{a_2}-2^{a_1})
\left(\frac23\right)^{t_2-t_1}\\
&<3(2^{\delta_1}-1)
+\frac{3^{t_1+1}}{2^\ell}\Lambda_{n,u}.
\end{aligned}}
\tag{RWZ-R14.2}
```

This includes second-cap switches inside either exact decoder window. More
generally, if the theorem-local second-cap offset

```math
h_2^{\mathrm{off}}:=U_{t_2}-a_2
```

satisfies $h_2^{\mathrm{off}}\ge h\ge0$, then

```math
\boxed{
\mathcal G_{\mathrm{cap}}
<3(2^{\delta_1}-1)
+2^{-h}\frac{3^{t_1+1}}{2^\ell}\Lambda_{n,u}.}
\tag{RWZ-R14.3}
```

On the displayed row,

```math
2M+1=1{,}112{,}774{,}250{,}077.
```

Since $(\Lambda_{n,u}-1)^{-1}\le 2M+1$, a top-contact multiplier cell is
excluded whenever

```math
\boxed{
2^\ell\mu3^{r+t_1+1}-3^{t_1+1}
\ge
(2M+1)\left[
3\cdot2^\ell(2^{\delta_1}-1)+3^{t_1+1}
\right].}
\tag{RWZ-R14.4}
```

For $r=22$, the edge budget, top contact, gap positivity, and multiplier
ceiling give exactly the following $11$ geometric cells and $24$ multiplier
cases:

```math
\begin{array}{c|c}
(\ell,t_1,p_{t_1},a_1)&\text{allowed odd }\mu\\ \hline
(2,2,0,1)&1,3,5,7,9,11,13,15,17\\
(3,3,0,1)&1,3,5,7\\
(4,4,0,1)&1,3\\
(4,4,0,2)&1,3\\
(5,4,1,2)&1\\
(5,5,0,1)&1\\
(5,5,0,2)&1\\
(6,5,1,2)&1\\
(6,6,0,1)&1\\
(6,6,0,2)&1\\
(6,6,0,3)&1.
\end{array}
\tag{RWZ-R14.5}
```

Equation (RWZ-R14.4) excludes nine cases, the lower real pin excludes
$(2,2,0,1,1)$, and an early-cap-aware modulo-$8$ calculation excludes
$(5,4,1,2,1)$. Exactly the following $13$ multiplier parameter cases remain
unexcluded by these necessary screens:

```math
\boxed{
\begin{array}{c|c}
(\ell,t_1,p_{t_1},a_1)&\text{remaining odd }\mu\\ \hline
(4,4,0,1)&1\\
(4,4,0,2)&1,3\\
(5,5,0,1)&1\\
(5,5,0,2)&1\\
(2,2,0,1)&3,5,7,9,11\\
(3,3,0,1)&1,3,5.
\end{array}}
\tag{RWZ-R14.6}
```

Thus (RWZ-R14.6) is an exact finite parameter reduction under the stated
necessary screens, not an exclusion or realizability statement for $r=22$.

For $r=21$, the same screen excludes $\mu=5$ in all three cells

```math
(5,4,1,2),
\qquad
(5,5,0,1),
\qquad
(5,5,0,2),
```

and excludes the three $\ell=7$, $\mu=1$ cells

```math
(7,6,1,2),
\qquad
(7,7,0,1),
\qquad
(7,7,0,2).
\tag{RWZ-R14.7}
```

In particular, the residual-$Q=24$ prefix witness with
$(\ell,r,t_1,p_{t_1},a_1,\mu)=(5,21,5,0,2,5)$ cannot satisfy the real
collision. Among the remaining cells, (RWZ-R14.3) gives the exact offset
restrictions

```math
\boxed{
\begin{aligned}
(5,21,5,0,2,3)&\Longrightarrow h_2^{\mathrm{off}}=0,\\
(7,21,7,0,4,1)&\Longrightarrow h_2^{\mathrm{off}}\le1.
\end{aligned}}
\tag{RWZ-R14.8}
```

**Proof.** At phase $t=t_1+k$, division by
$2^{\ell-2}3^{u-1-t_1}$ turns the summand in (RWZ-R10.2) into the $k$th
summand of (RWZ-R14.1). Monotonicity gives $p_{t_1+k}\ge p_\star$. Before
the switch the normalized active width is at most $2^{\delta_1}-1$; after
the switch,

```math
(2^{a_2}-2^p)_+
\le(2^{a_1}-2^p)_++(2^{a_2}-2^{a_1}).
```

The two infinite geometric majorants prove the first strict inequality in
(RWZ-R14.2). Gap positivity gives $a_2u<t_2z$, hence

```math
2^{a_2}\left(\frac23\right)^{t_2-t_1}
<\left(\frac32\right)^{t_1}\Lambda_{n,u};
```

the factor $2^{-p_\star}=2^{t_1-\ell}$ proves the second inequality. If
$a_2\le U_{t_2}-h$, the same calculation gains $2^{-h}$ and proves
(RWZ-R14.3).

Rearranging (RWZ-R14.2), using
$\Lambda_{n,u}=1+(\Lambda_{n,u}-1)$ and
$\Lambda_{n,u}-1\ge(2M+1)^{-1}$, proves the sufficient screen
(RWZ-R14.4). Direct top-contact enumeration gives (RWZ-R14.5). The exact
integer comparisons and the modulo-$8$ calculation are detailed in the
numbered proof file; they give (RWZ-R14.6)--(RWZ-R14.8). $\square$

## RWZ-R15. Exact Two-Cap Separation And Terminal Valuation Sieve

**Status: Proved for every full-$D$ neutral two-generator filter in the
coprime positive `RWZ-R6`--`RWZ-R11` domain. No verified-basin or state-size
input is used.**

Retain the primitive-block notation of `RWZ-R11` and define the theorem-local
separation exponent

```math
\operatorname{sep}_{12}:=d-h_1-\delta_1.
```

Then

```math
\boxed{
\operatorname{sep}_{12}
=g_{\mathrm{sep}}+(p_{t_2}-a_1),
\qquad
g_{\mathrm{sep}}=t_2-q_1-1.}
\tag{RWZ-R15.1}
```

Consequently,

```math
\begin{array}{c|c}
\text{two-cap geometry}&(g_{\mathrm{sep}},\operatorname{sep}_{12})\\ \hline
\text{overlap}&g_{\mathrm{sep}}=0,\ \operatorname{sep}_{12}<0\\
\text{disjoint seam}&g_{\mathrm{sep}}=0,\ \operatorname{sep}_{12}\ge0\\
\text{genuine gap}&g_{\mathrm{sep}}>0,\ \operatorname{sep}_{12}\ge g_{\mathrm{sep}}.
\end{array}
\tag{RWZ-R15.2}
```

**Bound Result.** The first primitive block satisfies

```math
\boxed{
2^{-\operatorname{sep}_{12}}(1-2^{-\delta_1})
\frac{(3/2)^{h_1}}3
\le\frac{\mathcal P_1}{2^d}
<2^{-\operatorname{sep}_{12}}
\left((3/2)^{h_1}-1\right).}
\tag{RWZ-R15.3}
```

In the overlap branch,

```math
\boxed{
\mathcal P_1>2^d,
\quad\text{except when}\quad
h_1=1,\ \operatorname{sep}_{12}=-1
}
\tag{RWZ-R15.4}
```

and in that unique exceptional form

```math
d=\delta_1,
\qquad
\mathcal P_1=2^{\delta_1}-1<2^d.
```

Whenever $g_{\mathrm{sep}}=0$, whether overlap or disjoint seam,

```math
\boxed{
\mathcal P_2<3^s
\iff\delta_2=1.}
\tag{RWZ-R15.5}
```

```math
\frac{\mu D}{2^d3^s}
=\frac{\mathcal P_1}{2^d}+\frac{\mathcal P_2}{3^s}.
```

If this ratio is less than $1$, both primitive blocks are in their no-wrap
ranges. In the overlap branch this forces

```math
\boxed{
\delta_1=\delta_2=h_1=h_2=1,
\qquad
\operatorname{sep}_{12}=-1,
\qquad
\mu D=5.}
\tag{RWZ-R15.6}
```

Thus, in particular, on the displayed row,

```math
\boxed{
\text{overlap}
\Longrightarrow
\mu D>2^d3^s.}
\tag{RWZ-R15.7}
```

For the terminal sieve, put

```math
f_j:=a_2-p_{q-j},
\qquad
0\le j<h_2,
\qquad
1\le f_0\le f_1\le\cdots\le f_{h_2-1}.
```

Then in $\mathbb Z_3$,

```math
\boxed{
\mathcal P_2
=2^{h_2-1+\delta_2}
\sum_{j=0}^{h_2-1}
\left(\frac32\right)^j(1-2^{-f_j}).}
\tag{RWZ-R15.8}
```

The exact valuation transfer is truncated at the primitive ternary exponent
$s$:

```math
\boxed{
\min\bigl(\nu_3(\mu),s\bigr)
=\min\bigl(\nu_3(\mathcal P_2),s\bigr).}
\tag{RWZ-R15.9}
```

Equivalently, for every $1\le e\le s$,
$3^e\mid\mu$ if and only if $3^e\mid\mathcal P_2$. For
$1\le e\le h_2$, only the final $e$ deficits are needed:

```math
\boxed{
3^e\mid\mu
\iff
\sum_{j=0}^{e-1}
\left(\frac32\right)^j(1-2^{-f_j})
\equiv0\pmod{3^e}.}
\tag{RWZ-R15.10}
```

In particular, $f_0$ odd gives $\nu_3(\mu)=0$. If $h_2\ge2$ and $f_0$ is
even, then

```math
\begin{array}{c|c}
\text{terminal pattern}&\text{conclusion}\\ \hline
f_0\equiv2\pmod6&\nu_3(\mu)=1\\
f_0\equiv0\pmod6,\ f_1\text{ odd}&\nu_3(\mu)=1\\
f_0\equiv4\pmod6,\ f_1\text{ even}&\nu_3(\mu)=1\\
f_0\equiv0\pmod6,\ f_1\text{ even}&\nu_3(\mu)\ge2\\
f_0\equiv4\pmod6,\ f_1\text{ odd}&\nu_3(\mu)\ge2.
\end{array}
\tag{RWZ-R15.11}
```

Finally, the actual multiplier valuation sharpens the edge budget to

```math
\boxed{
\ell+\lambda_3\bigl(r+\nu_3(\mu)\bigr)
<\mathfrak B_2(n,u).}
\tag{RWZ-R15.12}
```

On the displayed row, at $r=22$, this gives

```math
\boxed{
\ell=2\Longrightarrow\nu_3(\mu)\le2,
\qquad
\ell\ge3\Longrightarrow\nu_3(\mu)\le1.}
\tag{RWZ-R15.13}
```

**Proof.** Since
$d=(t_2-t_1)+(p_{t_2}-p_{t_1})$ and
$t_2-t_1=h_1+g_{\mathrm{sep}}$, subtraction of
$h_1+\delta_1$ proves (RWZ-R15.1). The trichotomy follows from the precise
overlap/seam/gap criterion in (RWZ-R11.9). Dividing the two bounds in
(RWZ-R11.5) by $2^d$, with
$d=h_1+\delta_1+\operatorname{sep}_{12}$, gives (RWZ-R15.3).

In overlap, $\operatorname{sep}_{12}\le-1$. The lower bound proves
$\mathcal P_1>2^d$ except at the smallest local parameters; direct use of
(RWZ-R11.4) leaves only $h_1=1$, $\operatorname{sep}_{12}=-1$, proving
(RWZ-R15.4). If $g_{\mathrm{sep}}=0$, then $s=h_2$. For $\delta_2=1$,
monotonicity forces
$\mathcal P_2=3^{h_2}-2^{h_2}<3^{h_2}$; for $\delta_2\ge2$, the lower
bound in (RWZ-R11.5) gives $\mathcal P_2\ge3^{h_2}$. This proves
(RWZ-R15.5).

If the displayed ratio is less than $1$, both positive summands are less than
$1$. Equations
(RWZ-R15.4)--(RWZ-R15.5) and a direct comparison leave only the parameters
in (RWZ-R15.6), where (RWZ-R11.3) reads $\mu D=3+2$. On the displayed row
$D>5$; equality of the ratio to $1$ is impossible because $\mu D$ is odd and
$2^d3^s$ is even. This proves (RWZ-R15.7).

Substitute $t=q-j$ and $f_j=a_2-p_{q-j}$ into the definition of
$\mathcal P_2$ to obtain (RWZ-R15.8). Equation (RWZ-R11.3) gives

```math
\mu D\equiv2^d\mathcal P_2\pmod{3^s};
```

since $3\nmid2D$, this proves (RWZ-R15.9). Terms with $j\ge e$ vanish
modulo $3^e$, proving (RWZ-R15.10). Reduction modulo $3$ and $9$ gives
(RWZ-R15.11). Finally,
$m=2^{\ell-2}3^r\mu$ in the mass ceiling gives (RWZ-R15.12); directed
evaluation on the displayed row at $r=22$ gives (RWZ-R15.13). $\square$

**Discussion.** The theorem forces no-wrap in the exceptional overlap
regime described above, but it does not force all seams or genuine gaps into
a no-wrap range. The terminal statement is deliberately truncated as in
(RWZ-R15.9); unconditional equality
$\nu_3(\mu)=\nu_3(\mathcal P_2)$ is false when cancellation begins at
$3^s$.

## RWZ-R16. Displayed-Row Two-Generator Edge-22 Exclusion

**Status: Computer-assisted proved for every full-$D$ neutral two-generator
upper filter on the displayed row in the coprime positive `RWZ-R6`--`RWZ-R11`
domain. The certified sets are exact reachable unions for the stated local
prefix relaxation, not legal-filter realization sets. The certificate imports
no verified-basin or state-size bound.**

**Bound Result.** Put $r:=\operatorname{edge}_3(F)$. Then

```math
\boxed{
r\ne22,
\qquad
\operatorname{edge}_3(F)\le21.}
\tag{RWZ-R16.1}
```

At $r=22$, the complete finite residue obligation left by (RWZ-R14.6) is

```math
\begin{array}{c|c|c|c}
c=(\ell,t_1,p_{t_1},a_1)&\mu&Q&N_{\mathrm{sched}}(c,Q)\\ \hline
(4,4,0,1)&1&12&49\\
(4,4,0,2)&1,3&12&38\\
(5,5,0,1)&1&12&56\\
(5,5,0,2)&1&12&45\\
(2,2,0,1)&3,5,7,9,11&16&66\\
(3,3,0,1)&1,3,5&20&117.
\end{array}
\tag{RWZ-R16.2}
```

Let $\operatorname{Reach}^{\mathrm{loc}}_Q(c)$ be the union of the normalized
residues in (RWZ-R14.1) over the late-switch branch and every locally legal
early second-cap schedule for $c$. For every one of the $13$ multiplier targets in
(RWZ-R16.2),

```math
\boxed{
\operatorname{tar}_{\mu,Q}(c)
:=-\mu3^{22+t_1+1}\pmod{2^Q}
\notin\operatorname{Reach}^{\mathrm{loc}}_Q(c).}
\tag{RWZ-R16.3}
```

**Proof.** Assume $r=22$. Result (RWZ-R14.5) gives exactly $24$ multiplier
parameter cases. Its global envelope excludes nine, its lower real pin
excludes one, and its early-cap-aware modulo-$8$ calculation excludes one.
The other $13$ cases are exactly (RWZ-R16.2). Every second-cap term starting
at $t\ge t_1+Q$ vanishes modulo $2^Q$; every retained prefix in that branch
extends to a legal later generator. Thus the late branch together with all
legal switches $t_1<t_2<t_1+Q$ contains the normalized prefix of every actual
filter in the assumed slice. The exact certificate (RWZ-R16.3) excludes all
remaining cases, contradicting $r=22$. Finally, (RWZ-R12.1) gives $r\le22$,
hence $r\le21$. $\square$

**Compute Support.** The exact domain and target absence in (RWZ-R16.2)--
(RWZ-R16.3) are certified by the independently audited canonical run
[`RWZ-r22-cert-02-summary.md`](../../../../../../working_data/root-word-zero-exclusion/RWZ-r22-cert-02-summary.md):
$24$ partition cases, $6$ finite cells, $13$ targets, $371$ schedules, $371$
forward/backward equalities, and zero retained targets. The preregistration is
[`rwz-r22-cert-01.md`](../preregistrations/rwz-r22-cert-01.md), the factual
return is
[`RWZ-r22-cert-02.md`](certificates/RWZ-r22-cert-02.md), and the focused
implementation controls are
[`tests/test_probe_rwz_r22_cert.py`](../../../../../../tests/test_probe_rwz_r22_cert.py).

## RWZ-R17. Proper Multiplier-Factor Rigidity

**Status: Proved for every positive coprime row in (RWZ-C.1) satisfying the
stated logarithmic determinant gate. On the displayed row the gate follows
from (RWZ-R13.7). No verified-basin or state-size bound is imported.**

**Theorem.** Assume

```math
\log_2D+\log_3D\ge n.
\tag{RWZ-R17.1}
```

Then every feasible nonempty proper factor signature satisfies

```math
\boxed{
\begin{gathered}
1\le\ell<n,\qquad
0\le v\le\ell,\qquad
v\le u,\qquad
\ell-v\le z
\\[2mm]
\Longrightarrow\qquad
D\nmid 2^\ell-3^v.
\end{gathered}}
\tag{RWZ-R17.2}
```

Equivalently, no proper contiguous or cyclic factor of a length-$n$,
weight-$u$ binary word has identity multiplier modulo $D$. This holds
without assuming that the parent word is an affine identity return.

**Bound Result.** **Displayed-Row Corollary.** The determinant gate
(RWZ-R13.7) gives

```math
D^2>2^z3^u
\quad\Longrightarrow\quad
\log_2D+\log_3D>n,
\tag{RWZ-R17.3}
```

so (RWZ-R17.2) holds on the displayed row.

**Proof.** Suppose instead that $D\mid2^\ell-3^v$. The complementary
determinant identity

```math
D
=2^{n-\ell}(2^\ell-3^v)
 +3^v(2^{n-\ell}-3^{u-v})
\tag{RWZ-R17.4}
```

and $3\nmid D$ show that $D$ also divides
$2^{n-\ell}-3^{u-v}$. Both displayed differences are nonzero. Write their
$D$-quotients as nonzero integers $q_{\mathrm{fac}}$ and
$q_{\mathrm{comp}}$. Dividing (RWZ-R17.4) by $D$ gives

```math
1=2^{n-\ell}q_{\mathrm{fac}}+3^vq_{\mathrm{comp}},
\tag{RWZ-R17.5}
```

so $q_{\mathrm{fac}}$ and $q_{\mathrm{comp}}$ have opposite signs. If
$q_{\mathrm{fac}}>0>q_{\mathrm{comp}}$, then

```math
D<2^\ell,\qquad D<3^{u-v},\qquad
\log_2D+\log_3D<\ell+u-v\le n.
\tag{RWZ-R17.6}
```

If $q_{\mathrm{fac}}<0<q_{\mathrm{comp}}$, then

```math
D<3^v,\qquad D<2^{n-\ell},\qquad
\log_2D+\log_3D<n-\ell+v\le n.
\tag{RWZ-R17.7}
```

Both cases contradict (RWZ-R17.1), proving (RWZ-R17.2). For
$\lambda_3=\log_2 3$, (RWZ-R13.7) gives

```math
\log_2D+\log_3D
>
\frac12\left(z+\lambda_3u+\frac z{\lambda_3}+u\right)
=n+
\frac{\lambda_3-1}{2}
\left(u-\frac z{\lambda_3}\right)
>n,
\tag{RWZ-R17.8}
```

where the last inequality uses $z<u$. This proves (RWZ-R17.3). $\square$

**Discussion.** On the displayed row, (RWZ-R17.2) subsumes the proper
full-affine-identity factor exclusion in `RWZ-R13`, but `RWZ-R13` retains a
different translation-aware gate. Result `RWZ-R17` does not constrain the
translation numerator of the full target word, exclude translation-only
factors, prove that a shorter block of a word power is multiplier identity,
or prove affine positive girth.

## RWZ-R18. Terminal-Plateau Congruence And Edge-21 Analytic Reduction

**Status: Proved for full-$D$ neutral two-generator filters in the coprime
positive `RWZ-R6`--`RWZ-R15` domain. The finite parameter reduction and
numerical corollaries are displayed-row statements. No verified-basin or
state-size bound is imported.**

Retain the terminal deficits $f_j$, block height $h_2$, initial deficit
$\delta_2$, and edge-normalized multiplier $\mu$ from `RWZ-R11` and
`RWZ-R15`.

**Terminal-Plateau Theorem.**

```math
\boxed{
\begin{gathered}
1\le b_{\mathrm{term}}\le h_2,
\qquad
f_0=\cdots=f_{b_{\mathrm{term}}-1}=f_\star,
\qquad
f_\star\ge1
\\[2mm]
\Longrightarrow
\\[2mm]
\begin{aligned}
\mathcal P_2
&\equiv
-2^{h_2+\delta_2-f_\star}(2^{f_\star}-1)
\pmod{3^{b_{\mathrm{term}}}},\\
3^{b_{\mathrm{term}}}
&\mid
\mu2^{z+r+\ell+f_\star-a_2}+2^{f_\star}-1.
\end{aligned}
\end{gathered}}
\tag{RWZ-R18.1}
```

In the unit-deficit branch $\delta_2=1$, put

```math
k_{\mathrm{term}}:=z+r+\ell-p_{t_2}.
```

Then every terminal deficit equals $1$, and

```math
\boxed{
\delta_2=1
\Longrightarrow
3^{h_2}\mid\mu2^{k_{\mathrm{term}}}+1,
\qquad
3\nmid\mu.}
\tag{RWZ-R18.2}
```

**Bound Result.** If additionally $\mu=1$, then

```math
\boxed{
\delta_2=1,\quad\mu=1
\Longrightarrow
k_{\mathrm{term}}\in2\mathbb Z_{>0}+1,
\quad
h_2\le1+\nu_3(k_{\mathrm{term}}).}
\tag{RWZ-R18.3}
```

**Bound Result.** On the displayed row at $r=21$, the edge budget,
top-contact geometry, gap positivity, and multiplier ceiling give $17$
geometric cells and $77$ odd-multiplier cases. The real-envelope screen
(RWZ-R14.4) and the mandatory first-summand lower pin leave exactly the
following $14$ cells and $46$ cases unexcluded:

```math
\boxed{
\begin{array}{c|c}
(\ell,t_1,p_{t_1},a_1)&\text{odd }\mu\text{ unexcluded by both screens}\\ \hline
(2,2,0,1)&5,7,\ldots,37\\
(3,3,0,1)&3,5,\ldots,17\\
(4,4,0,1)&1,3,5,7\\
(4,4,0,2)&3,5,7,9\\
(5,4,1,2)&1,3\\
(5,5,0,1)&1,3\\
(5,5,0,2)&1,3\\
(6,5,1,2)&1\\
(6,6,0,1)&1\\
(6,6,0,2)&1\\
(6,6,0,3)&1\\
(7,6,1,3)&1\\
(7,7,0,3)&1\\
(7,7,0,4)&1.
\end{array}}
\tag{RWZ-R18.4}
```

This is an exact analytic parameter reduction, not a list of realizable
filters.

On the same displayed slice, (RWZ-R18.3) gives the conditional terminal
localization

```math
\boxed{
\delta_2=1,\quad\mu=1
\Longrightarrow
k_{\mathrm{term}}\le z+28<3^{23},
\quad
h_2\le23,
\quad
t_2\ge u-44.}
\tag{RWZ-R18.5}
```

The two boundary cells singled out by (RWZ-R14.8) sharpen as follows:

```math
\boxed{
(\ell,r,t_1,p_{t_1},a_1,\mu)=(5,21,5,0,2,3)
\Longrightarrow
2\le f_0\le\delta_2=L_{t_2}.}
\tag{RWZ-R18.6}
```

In the other cell,

```math
\boxed{
\begin{aligned}
\delta_2=1,\quad
(\ell,r,t_1,p_{t_1},a_1,\mu)&=(7,21,7,0,4,1)\\
&\Longrightarrow
(h_2^{\mathrm{off}},h_2)\in\{(1,1),(1,3)\},\\
(t_2,a_2,p_{t_2})
&\in
\{(u-22,z-14,z-15),(u-24,z-16,z-17)\}.
\end{aligned}}
\tag{RWZ-R18.7}
```

The pairs and triples in (RWZ-R18.7) are necessary candidates only.

**Proof.** In (RWZ-R15.8), terms with $j\ge b_{\mathrm{term}}$ vanish
modulo $3^{b_{\mathrm{term}}}$. Summing the constant-deficit geometric
prefix gives the first line of (RWZ-R18.1). Reduce (RWZ-R11.3) modulo the
same power of $3$, use $D\equiv2^n$, and substitute

```math
d+h_2+\delta_2-f_\star
=u-r+a_2-\ell-f_\star
```

to obtain the divisor in (RWZ-R18.1). If $\delta_2=1$, monotonicity forces
all $f_j=1$ and $a_2=p_{t_2}+1$, proving (RWZ-R18.2). Moreover,
$p_{t_2}\le U_{t_2}\le z-1$, so $k_{\mathrm{term}}>0$. For $\mu=1$,
reduction modulo $3$ makes $k_{\mathrm{term}}$ odd, and LTE gives
$\nu_3(2^{k_{\mathrm{term}}}+1)=1+\nu_3(k_{\mathrm{term}})$, which proves
(RWZ-R18.3).

Exact top-contact enumeration and the endpoint margins in the numbered
proof give (RWZ-R18.4). At $r=21$, $\ell\le7$ and $p_{t_2}\ge0$, so
$k_{\mathrm{term}}\le z+28=80{,}448{,}749{,}333<3^{23}$; since
$h_2=u-r-t_2$, this proves (RWZ-R18.5). In (RWZ-R18.6), (RWZ-R14.8) gives
$h_2^{\mathrm{off}}=0$, while (RWZ-R11.16) makes $f_0$ even. For
(RWZ-R18.7), the same offset bound and (RWZ-R18.3) reduce the four possible
small terminal heights to the two displayed cases. $\square$

**Discussion.** The plateau congruence is no-wrap independent and exact, but
it does not force an arbitrary monotone terminal deficit sequence to contain
a long plateau. The reduction (RWZ-R18.4) does not exclude $r=21$.

## RWZ-R19. Displayed-Row Two-Generator Edge-21 Exclusion

**Status: Computer-assisted proved for every full-$D$ neutral two-generator
upper filter on the displayed row in the coprime positive
`RWZ-R6`--`RWZ-R18` domain. The certified reachable unions are exact for
the stated local prefix relaxations, not legal-filter realization sets. The
certificate imports no verified-basin or state-size bound.**

**Bound Result.** Put $r:=\operatorname{edge}_3(F)$. Then

```math
\boxed{
r\ne21,
\qquad
\operatorname{edge}_3(F)\le20.}
\tag{RWZ-R19.1}
```

At $r=21$, the exact residual-$Q=20$ prefix reduction leaves only

```math
\boxed{
(\ell,t_1,p_{t_1},a_1)
\in
\{(5,5,0,2),(7,7,0,4)\}.}
\tag{RWZ-R19.2}
```

The first cell has $\mu\in\{1,3,5\}$. Result (RWZ-R14.4) excludes $\mu=5$
with exact margin $88{,}404{,}185{,}268{,}882$. For the other registered
targets, exact residual-$Q=24$ reachability gives

```math
\boxed{
\begin{aligned}
\{16{,}285{,}765,\ 15{,}302{,}863\}
&\cap
\operatorname{Reach}^{\mathrm{loc}}_{24}(5,5,0,2)
=\varnothing,\\
12{,}354{,}157
&\notin
\operatorname{Reach}^{\mathrm{loc}}_{24}(7,7,0,4).
\end{aligned}}
\tag{RWZ-R19.3}
```

Here the three displayed residues are respectively
$-3^{27}$, $-3\cdot3^{27}$, and the second cell's unit target modulo
$2^{24}$. The first union exhausts $173$ early/late cap schedules; the
second exhausts $153$.

**Proof.** Assume $r=21$. Every actual filter supplies a monotone cap-prefix
path in the exact local relaxation used by the residual-$Q=20$ certificate,
so its top cell must occur in (RWZ-R19.2). In the second cell the multiplier
ceiling gives only $\mu=1$, whose target is absent after all $153$ schedules
by (RWZ-R19.3). In the first cell, the multiplier ceiling gives
$\mu\in\{1,3,5\}$; (RWZ-R14.4) excludes $\mu=5$, and the independently
audited $173$-schedule certificate gives both target absences in the first
line of
(RWZ-R19.3). Both cells are impossible. Therefore $r\ne21$. Result
(RWZ-R16.1) already gives $r\le21$, hence $r\le20$. $\square$

**Compute Support.** The exact new target absence is certified by canonical
run [`RWZ-r21-cert-01-summary.md`](../../../../../../working_data/root-word-zero-exclusion/RWZ-r21-cert-01-summary.md):
$173$ schedules, $173$ forward/backward equalities, two targets, and zero
retained targets or witnesses. Independent audit recomputed its
$569{,}219$-residue union and SHA-256
`fb2c04d9ebb67c18af79fa79f69f7ef490707e600789345d37c6cc71776bd75d`,
then replayed the complete
[`Q=20`](../../../../../../working_data/root-word-zero-exclusion/RWZ-k2-prefix-01-summary.md)
and [`old Q=24`](../../../../../../working_data/root-word-zero-exclusion/RWZ-k2-bdry-01-summary.md)
splice schedule by schedule. The preregistration is
[`rwz-r21-cert-01.md`](../preregistrations/rwz-r21-cert-01.md), the factual
return is [`RWZ-r21-cert-01.md`](certificates/RWZ-r21-cert-01.md), and
the focused implementation controls are
[`tests/test_probe_rwz_r21_cert.py`](../../../../../../tests/test_probe_rwz_r21_cert.py).

## RWZ-R20. Long-Factor Translation-Repetition Rigidity

**Status: The collision-diameter lemma is proved in the common positive
coprime context. The factor-complexity conclusion is proved on the
displayed row without a verified-basin or state-size input.**

For a length-$n$ binary word $W=(w_j)_{j\in\mathbb Z/n\mathbb Z}$, define

```math
\operatorname{Cyc}_\ell(W;j)
:=w_jw_{j+1}\cdots w_{j+\ell-1},
\qquad
W^{(j)}:=\operatorname{Cyc}_n(W;j),
\qquad
p_W^{\mathrm{cyc}}(\ell)
:=\#\{\operatorname{Cyc}_\ell(W;j):j\in\mathbb Z/n\mathbb Z\}.
\tag{RWZ-R20.1}
```

**Bound Result.** **Translation-Collision Lemma.** Let $W$ have weight $u$ and satisfy
$T_W=\operatorname{id}\pmod D$. If a length-$\ell$ cyclic factor occurs at
two distinct roots, write the two rooted rotations as $BC$ and $BC'$, where
$B$ is the common factor, and put

```math
N:=n-\ell,
\qquad
K:=u-|B|_1,
\qquad
q_C:=N-K.
```

Then

```math
\boxed{
\begin{gathered}
W\in\{0,1\}^n,
\quad |W|_1=u,
\quad T_W=\operatorname{id}\pmod D,
\quad 1\le\ell<n,
\quad j,j'\in\mathbb Z/n\mathbb Z,
\quad j\ne j',
\\
B:=\operatorname{Cyc}_\ell(W;j)=\operatorname{Cyc}_\ell(W;j'),
\quad W^{(j)}=BC,
\quad W^{(j')}=BC',
\\
N:=n-\ell,
\quad K:=u-|B|_1,
\quad q_C:=N-K
\\[1mm]
\Longrightarrow
\\[1mm]
C\ne C',
\qquad
1\le K\le N-1,
\qquad
T_C=T_{C'}=T_B^{-1},
\qquad
D\mid\rho(C)-\rho(C'),
\\[1mm]
D
\le |\rho(C)-\rho(C')|
\le(2^{q_C}-1)(3^K-2^K).
\end{gathered}}
\tag{RWZ-R20.2}
```

**Proof.** Every rotation of $W$ is an affine identity because conjugation
by a binary affine word is invertible modulo $D$. Hence the two complements
have the same affine map $T_B^{-1}$ and their equal signatures give
$D\mid\rho(C)-\rho(C')$. If $C=C'$, the two rooted rotations coincide, so
$W$ has a nontrivial cyclic period. Its repetition count divides both $n$
and $u$, contrary to $\gcd(n,u)=1$.

For fixed length $N$ and weight $K$, the integer $\rho(C)$ determines $C$:
its parity determines the first bit, after which
$\rho(0V)=2\rho(V)$ or $\rho(1V)=3^{K-1}+2\rho(V)$ permits induction.
Thus $C\ne C'$ gives a nonzero difference; it also forces
$1\le K\le N-1$, since either endpoint weight has a unique word. The fixed-signature endpoint
bounds are

```math
3^K-2^K
\le\rho(C)
\le2^{q_C}(3^K-2^K),
```

and subtraction proves (RWZ-R20.2). $\square$

**Bound Result.** On the displayed row, with
$M=556{,}387{,}125{,}038$, (RWZ-R12.6) and exact integer arithmetic give

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
M=556{,}387{,}125{,}038,
\qquad
\frac D{3^u}=\Lambda_{n,u}-1
\\[1mm]
\Longrightarrow
\\[1mm]
\frac D{3^u}\ge\frac1{2M+1},
\qquad
\frac D{3^{u-26}}>2,
\qquad
\frac D{3^{u-27}}>6,
\qquad
D>5\cdot3^{u-27}.
\end{gathered}}
\tag{RWZ-R20.3}
```

Indeed,

```math
2(2M+1)<3^{26},
\qquad
6(2M+1)<3^{27},
\qquad
5(2M+1)<3^{27}.
```

For every target affine identity word,

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
W\in\{0,1\}^n,
\qquad |W|_1=u,
\qquad T_W=\operatorname{id}\pmod D
\\[1mm]
\Longrightarrow
\qquad
p_W^{\mathrm{cyc}}(\ell)=n
\quad\text{for every }\ell\in\{z+24,\ldots,n\}.
\end{gathered}}
\tag{RWZ-R20.4}
```

**Proof.** Suppose a factor of length $\ell\ge z+24$ repeats. If $\ell=n$,
two full rotations coincide, so a nontrivial repetition count divides both
$n$ and $u$, contrary to $\gcd(n,u)=1$. Hence
$z+24\le\ell<n$, and in the notation of (RWZ-R20.2),

```math
N=n-\ell,
\qquad
K=N-q_C.
```

If $\ell\ge z+25$, then $N\le u-25$. The case $q_C=0$ gives only one
complement word, while $q_C\ge1$ gives

```math
(2^{q_C}-1)(3^K-2^K)
<3^N\frac{2^{q_C}-1}{3^{q_C}}
\le3^{N-1}
\le3^{u-26}<D,
```

contradicting (RWZ-R20.2). It remains to treat $\ell=z+24$, where
$N=u-24$ and $K=u-24-q_C$. The case $q_C=0$ is again unique. For
$q_C\ge4$,

```math
\frac{2^{q_C}-1}{3^{q_C}}\le\frac{15}{81},
\qquad
(2^{q_C}-1)(3^K-2^K)
<5\cdot3^{u-27}<D.
```

If $q_C=1$, two distinct complements have their unique zeros at canonical
physical indices $j^{(0)}_1<j^{(0)}_2$. Their numerator difference is

```math
2^{j^{(0)}_1}3^{K-j^{(0)}_2}
\left(3^{j^{(0)}_2-j^{(0)}_1}-2^{j^{(0)}_2-j^{(0)}_1}\right).
```

Since $\gcd(D,6)=1$, a collision would force
$D\mid3^{j^{(0)}_2-j^{(0)}_1}-2^{j^{(0)}_2-j^{(0)}_1}$, contrary to
(RWZ-R17.2) applied to the feasible proper signature
$(j^{(0)}_2-j^{(0)}_1,j^{(0)}_2-j^{(0)}_1)$.

For $q_C\in\{2,3\}$, telescope the one-position formula (RWZ-R13.5):

```math
\begin{gathered}
K,q_C\in\mathbb Z_{\ge0},
\quad
C\in\{0,1\}^{K+q_C},
\quad |C|_1=K,
\quad
\{j:C_j=0\}=\{j^{(0)}_1,\ldots,j^{(0)}_{q_C}\},
\\
0\le j^{(0)}_1<\cdots<j^{(0)}_{q_C}<K+q_C
\\[1mm]
\Longrightarrow
\\[1mm]
\rho(C)
=3^K\sum_{m=1}^{q_C}3^{m-1}
\left(\frac23\right)^{j^{(0)}_m}
 -(2^{K+q_C}-3^K).
\end{gathered}
\tag{RWZ-R20.5}
```

For $q_C=2$, (RWZ-R20.3) gives $D/3^K>2$, while the diameter in
(RWZ-R20.2) is below $3\cdot3^K<2D$. Hence the absolute numerator
difference is exactly $D$. Name the complements so that
$\rho(C_{\mathrm{hi}})-\rho(C_{\mathrm{lo}})=D$. The zero-index sum of
$C_{\mathrm{hi}}$ exceeds $2$, which occurs only for its zero set
$\{0,1\}$ or $\{0,2\}$. For $q_C=3$, the same argument uses
$D/3^K>6$ and a diameter below $7\cdot3^K<2D$; the high sum exceeds $6$,
which occurs only for the zero set $\{0,1,2\}$. These classified high
complements have no trailing zero.

Let $\operatorname{trail}_0(C_{\mathrm{lo}})$ be the number of trailing
zeros of the lower complement. Since
$\rho(C_{\mathrm{hi}})\equiv2^{N-1}=2^{u-25}\pmod3$ and
$\rho(C_{\mathrm{lo}})\equiv
2^{N-1-\operatorname{trail}_0(C_{\mathrm{lo}})}\pmod3$, the
high-minus-low difference is

| $q_C$ | $\operatorname{trail}_0(C_{\mathrm{lo}})$ | difference modulo $3$ |
|---:|---:|---:|
| $2$ | $0,1,2$ | $0,-2^{u-25},0$ |
| $3$ | $0,1,2,3$ | $0,-2^{u-25},0,-2^{u-27}$ |

The zero residues cannot equal $D\pmod3$. Each nonzero residue, together
with $D\equiv2^n\pmod3$, would give
$-1\equiv2^{z+25}$ or $-1\equiv2^{z+27}\pmod3$. Both exponents are even
because the displayed $z$ is odd, so both congruences are impossible. Thus
no length-$(z+24)$ factor repeats. Equality of any two longer cyclic factors
would force equality of their first $z+24$ bits, proving (RWZ-R20.4).
$\square$

**Discussion.** Result (RWZ-R20.4) is arrangement-sensitive translation
rigidity, not merely multiplier rigidity. It proves maximal long-factor
complexity for a hypothetical target identity word; maximal complexity is
compatible with primitivity and does not exclude the word or prove affine
positive girth.

## RWZ-R21. Primitive-Block Jump Contraction

**Status: Proved for every full-$D$ neutral two-generator upper filter in the
coprime positive `RWZ-R11` domain. The edge-$21$ and edge-$20$ corollaries
are displayed-row statements. No verified-basin or state-size bound is
imported.**

Retain $e_{1,k}$ from (RWZ-R11.4), the terminal deficits $f_j$ from
(RWZ-R15.8), and extend $k_{\mathrm{term}}$ from `RWZ-R18` to every
second-cap deficit. Put

```math
\begin{aligned}
\operatorname{jmp}_{\mathrm{hd}}
&:=\#\{k:1\le k<h_1,\ e_{1,k}>e_{1,k-1}\},\\
\operatorname{jmp}_{\mathrm{term}}
&:=\#\{j:1\le j<h_2,\ f_j>f_{j-1}\},\\
\operatorname{amp}_{\mathrm{hd}}
&:=\mu3^{r+t_1}+2^{\delta_1}-1,\\
k_{\mathrm{term}}
&:=z+r+\ell-p_{t_2}.
\end{aligned}
\tag{RWZ-R21.1}
```

**Bound Result.** **Jump-Contraction Theorem.**

```math
\boxed{
\begin{gathered}
F\text{ satisfies the full-}D\text{ neutral two-generator hypotheses of }
\text{RWZ-R11}
\\[1mm]
\Longrightarrow
\\[1mm]
\begin{aligned}
h_1
&<\log_2\!\operatorname{amp}_{\mathrm{hd}}
  \sum_{i=0}^{\operatorname{jmp}_{\mathrm{hd}}}\lambda_3^i
\le\log_2\!\operatorname{amp}_{\mathrm{hd}}
  \sum_{i=0}^{\delta_1-1}\lambda_3^i,\\
d
&<\log_2\!\operatorname{amp}_{\mathrm{hd}}
  \sum_{i=0}^{\operatorname{jmp}_{\mathrm{hd}}+1}\lambda_3^i
\le\log_2\!\operatorname{amp}_{\mathrm{hd}}
  \sum_{i=0}^{\delta_1}\lambda_3^i,\\
h_2
&<\left(k_{\mathrm{term}}+\log_2(\mu+\delta_2)\right)
  \sum_{i=1}^{\operatorname{jmp}_{\mathrm{term}}+1}\lambda_3^{-i}\\
&\le\left(k_{\mathrm{term}}+\log_2(\mu+\delta_2)\right)
  \sum_{i=1}^{\delta_2}\lambda_3^{-i}.
\end{aligned}
\end{gathered}}
\tag{RWZ-R21.2}
```

The exact head valuation and terminal congruence supporting these bounds are

```math
\boxed{
\begin{gathered}
F\text{ satisfies the full-}D\text{ neutral two-generator hypotheses of }
\text{RWZ-R11}
\\[1mm]
\Longrightarrow
\\[1mm]
\begin{aligned}
d=\nu_2\Bigg(
&\operatorname{amp}_{\mathrm{hd}}
-\sum_{\substack{1\le k<h_1\\e_{1,k}>e_{1,k-1}}}
 \left(\frac23\right)^k
 \left(2^{e_{1,k}}-2^{e_{1,k-1}}\right)\\
&-\left(\frac23\right)^{h_1}
 \left(2^{\delta_1}-2^{e_{1,h_1-1}}\right)
\Bigg),\\[2mm]
\mu2^{k_{\mathrm{term}}-\delta_2+1}
&\equiv
\sum_{j=0}^{h_2-1}
\left(\frac32\right)^j(1-2^{-f_j})
\pmod{3^{h_2}}.
\end{aligned}
\end{gathered}}
\tag{RWZ-R21.3}
```

All negative powers in the second line are units in $\mathbb Z_3$.

**Bound Result.** In the unit first-cap branch,

```math
\boxed{
\begin{gathered}
F\text{ satisfies the full-}D\text{ neutral two-generator hypotheses of }
\text{RWZ-R11},
\qquad
\delta_1=1
\Longrightarrow
1\le h_1\le\nu_2\!\left(\mu3^{r+t_1}+1\right),
\\
d=h_1+
\nu_2\!\left(
3^{h_1}\frac{\mu3^{r+t_1}+1}{2^{h_1}}-1
\right),\\
h_1<\nu_2\!\left(\mu3^{r+t_1}+1\right)
\Longrightarrow d=h_1.
\end{gathered}}
\tag{RWZ-R21.4}
```

**Proof.** From $q_1=t_1+h_1-1$, $q=u-1-r$, and (RWZ-R11.7), with
$d<n$,

```math
d=\nu_2\!\left(
\mu3^{r+t_1+1}
+\sum_{k=0}^{h_1-1}
\left(\frac23\right)^k
(2^{\delta_1}-2^{e_{1,k}})
\right).
```

Summation by parts gives the first line of (RWZ-R21.3). Order the head jump
indices as
$0<\iota_1<\cdots<\iota_{\operatorname{jmp}_{\mathrm{hd}}}<h_1$, and put
$\iota_0:=0$,
$\iota_{\operatorname{jmp}_{\mathrm{hd}}+1}:=h_1$. Since

```math
d=(t_2-t_1)+(p_{t_2}-p_{t_1})\ge h_1,
```

the partial expression before $\iota_i$ is divisible by $2^{\iota_i}$ in
$\mathbb Z[1/3]$. Clearing its odd denominator gives a positive integer
strictly below
$3^{\iota_{i-1}}\operatorname{amp}_{\mathrm{hd}}$; positivity follows from

```math
\sum_{e_{1,k}>e_{1,k-1}}
(2^{e_{1,k}}-2^{e_{1,k-1}})
\le2^{\delta_1-1}-1
<\operatorname{amp}_{\mathrm{hd}}.
```

Therefore

```math
\iota_i
<\lambda_3\iota_{i-1}
+\log_2\!\operatorname{amp}_{\mathrm{hd}}.
```

Iteration and $\operatorname{jmp}_{\mathrm{hd}}+1\le\delta_1$ prove the
$h_1$ bound. Clearing the complete
head expression by $3^{h_1}$ gives a positive integer below
$3^{h_1}\operatorname{amp}_{\mathrm{hd}}$, so
$d<\lambda_3h_1+\log_2\operatorname{amp}_{\mathrm{hd}}$ and the $d$ bound
follows. When $\delta_1=1$ there are no jumps; direct factorization gives
(RWZ-R21.4).

For the terminal end, reduce (RWZ-R11.3) modulo $3^{h_2}$ and use
(RWZ-R15.8) to obtain the second line of (RWZ-R21.3). Summation by parts
gives

```math
\begin{aligned}
\sum_{j=0}^{h_2-1}\left(\frac32\right)^j(1-2^{-f_j})
=&-2(1-2^{-f_0})\\
&-2\sum_{f_j>f_{j-1}}
\left(\frac32\right)^j(2^{-f_{j-1}}-2^{-f_j})\\
&+2\left(\frac32\right)^{h_2}(1-2^{-f_{h_2-1}}).
\end{aligned}
```

The last term vanishes modulo $3^{h_2}$. Every positive pre-jump partial is
divisible by the corresponding power of $3$ in $\mathbb Z[1/2]$. Put
$k_{\mathrm{base}}:=k_{\mathrm{term}}-\delta_2+1$. Gap positivity gives

```math
k_{\mathrm{base}}-(\lambda_3-1)h_2
>
\varepsilon_{n,u}\left(1-\frac{t_2}{u}\right)
+\lambda_3r+\ell+1
>0.
```

Thus $3^j<2^{k_{\mathrm{base}}+j}$ for $j<h_2$. Order the terminal jump
indices as
$0<\xi_1<\cdots<\xi_{\operatorname{jmp}_{\mathrm{term}}}<h_2$, and put
$\xi_0:=0$,
$\xi_{\operatorname{jmp}_{\mathrm{term}}+1}:=h_2$. Before $\xi_i$, let
$f_{\max}$ be the largest included
deficit. Multiplication by $2^{\xi_{i-1}+f_{\max}-1}$ clears every
denominator. The resulting positive integer is divisible by $3^{\xi_i}$
and is strictly below

```math
(\mu+\delta_2)2^{k_{\mathrm{term}}+\xi_{i-1}}.
```

Consequently

```math
\xi_i
<\lambda_3^{-1}
\left(\xi_{i-1}+k_{\mathrm{term}}+\log_2(\mu+\delta_2)\right).
```

Iteration proves the first terminal bound. Finally,
$\operatorname{jmp}_{\mathrm{term}}+1\le\delta_2-f_0+1\le\delta_2$ proves
the second. $\square$

**Bound Result.** Without invoking (RWZ-R19), every hypothetical displayed-row
filter at $r=21$ satisfying `RWZ-R11` and the analytic reduction
(RWZ-R18.4) obeys

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
F\text{ satisfies the full-}D\text{ neutral two-generator hypotheses of }
\text{RWZ-R11 and the analytic reduction (RWZ-R18.4)},
\qquad r=21
\\[1mm]
\Longrightarrow
\\[1mm]
\delta_1\ge2,
\qquad
\begin{array}{c|c}
(\ell,t_1,p_{t_1},a_1)&\text{possible odd }\mu\\ \hline
(4,4,0,2)&3,5,7,9\\
(5,5,0,2)&1,3\\
(6,6,0,2)&1\\
(6,6,0,3)&1\\
(7,6,1,3)&1\\
(7,7,0,3)&1\\
(7,7,0,4)&1
\end{array}
\\[2mm]
\operatorname{jmp}_{\mathrm{term}}\ge39,
\qquad
40\le\delta_2\le473,
\\
3\mid\mu\Longrightarrow\delta_2\ge41,
\qquad
9\mid\mu\Longrightarrow\delta_2\ge43.
\end{gathered}}
\tag{RWZ-R21.5}
```

**Proof.** In the $35$ cases of (RWZ-R18.4) with $\delta_1=1$, the five
possible values of $r+t_1$ are $23,\ldots,27$. The residues

```math
\begin{array}{c|ccccc}
r+t_1&23&24&25&26&27\\ \hline
-3^{-(r+t_1)}\pmod{256}&157&223&245&167&141
\end{array}
```

miss every allowed multiplier set, so
$\nu_2(\mu3^{r+t_1}+1)\le7$. Formula (RWZ-R21.4) gives

```math
d\le60,
\qquad t_2\le66,
\qquad \delta_2\le39,
\qquad h_2\ge u-87,
\qquad k_{\mathrm{term}}\le z+27.
```

The terminal bound in (RWZ-R21.2) would instead give
$h_2<\sum_{i=1}^{39}\lambda_3^{-i}(z+34)<u-87$, a contradiction.
For the remaining $11$ cases,

```math
\log_2\!\operatorname{amp}_{\mathrm{hd}}<49,
\qquad
\sum_{i=0}^{4}\lambda_3^i<16,
```

so

```math
d<784,
\quad t_2\le790,
\quad h_2\ge u-811,
\quad \delta_2\le473,
\quad k_{\mathrm{term}}+\log_2(\mu+\delta_2)<z+37.
```

If $\operatorname{jmp}_{\mathrm{term}}\le38$, the terminal bound would give
$h_2<\sum_{i=1}^{39}\lambda_3^{-i}(z+37)<u-811$, again impossible. Both
strict comparisons follow from $\lambda_3<8/5$, $\varepsilon_{n,u}<1$,

```math
\lambda_3^{-39}>
\left(\frac58\right)^{39}>
\left(\frac2{21}\right)^7\frac3{20},
\qquad
384z>846\cdot20\cdot21^7.
```

The jump count gives $\delta_2\ge40$. If $3\mid\mu$, then $f_0\ge2$;
if $9\mid\mu$, (RWZ-R15.11) gives $f_0\ge4$. The final two bounds follow.
$\square$

**Bound Result.** **Analytic Fixed-Cell Exclusion.** The two targets in the first line of
(RWZ-R19.3) also have a computation-free exclusion:

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
F\text{ satisfies the full-}D\text{ neutral two-generator hypotheses of }
\text{RWZ-R11},
\quad
(\ell,r,t_1,p_{t_1},a_1)=(5,21,5,0,2),
\quad
\mu\in\{1,3\}
\\[1mm]
\Longrightarrow
\begin{cases}
d\in\{1,3,6\},&\mu=1,\\
d\in\{2,3,5\},&\mu=3,
\end{cases}
\Longrightarrow\bot.
\end{gathered}}
\tag{RWZ-R21.6}
```

**Proof.** Here $\delta_1=2$ and there is at most one head jump. The complete
head list from (RWZ-R21.3) is

```math
\begin{array}{c|c|c|c}
\mu&\text{head jump}&h_1&d\\ \hline
1&\text{none}&1&1\\
1&\text{none}&2&6\\
1&\iota_1=2&3&3\\
3&\text{none}&1&2\\
3&\iota_1=1&2&5\\
3&\iota_1=1&3&3
\end{array}
```

Indeed, the no-jump branch terminates at
$h_1\le\nu_2(\operatorname{amp}_{\mathrm{hd}})$; otherwise the first jump
is forced at
$\iota_1=\nu_2(\operatorname{amp}_{\mathrm{hd}})$, and the residual
valuation is respectively $1$ or $2$. Thus the displayed $d$-sets are
exhaustive, and

```math
t_2\le11,
\qquad
\delta_2\le6,
\qquad
h_2\ge u-32,
\qquad
k_{\mathrm{term}}+\log_2(\mu+\delta_2)<z+30.
```

But $\lambda_3>19/12$ gives

```math
\sum_{i=1}^{6}\lambda_3^{-i}<\frac{13}{8},
\qquad
13(z+30)<8(u-32),
```

contradicting the terminal bound in (RWZ-R21.2). $\square$

**Bound Result.** Every hypothetical displayed-row filter at $r=20$ obeys

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
F\text{ satisfies the full-}D\text{ neutral two-generator hypotheses of }
\text{RWZ-R11},
\qquad r=20
\\[1mm]
\Longrightarrow
\\[1mm]
\ell,t_1\le9,
\quad a_1,\delta_1\le5,
\quad\mu<256,
\\
d<1485,
\quad t_2\le1493,
\quad h_2\ge u-1513,
\\
\operatorname{jmp}_{\mathrm{term}}\ge37,
\qquad
38\le\delta_2\le895,
\\
3\mid\mu\Longrightarrow\delta_2\ge39,
\qquad
9\mid\mu\Longrightarrow\delta_2\ge41.
\end{gathered}}
\tag{RWZ-R21.7}
```

**Proof.** The edge budget, top contact, gap positivity, and multiplier
ceiling give

```math
\ell,t_1\le9,
\qquad a_1,\delta_1\le5,
\qquad\mu<256,
\qquad r+t_1\le29.
```

Hence

```math
\operatorname{amp}_{\mathrm{hd}}<256\cdot3^{29},
\qquad
\log_2\!\operatorname{amp}_{\mathrm{hd}}<55,
\qquad
\sum_{i=0}^{5}\lambda_3^i<27.
```

The head bound gives $d<1485$, and the remaining elementary bounds in
(RWZ-R21.7) follow. In particular,
$k_{\mathrm{term}}+\log_2(\mu+\delta_2)<z+40$. If
$\operatorname{jmp}_{\mathrm{term}}+1\le37$, the terminal bound would give

```math
h_2<\sum_{i=1}^{37}\lambda_3^{-i}(z+40)<u-1513.
```

The exact comparison follows from

```math
\lambda_3^{-37}>
\left(\frac58\right)^{37}>
\left(\frac2{21}\right)^7\frac38,
\qquad
384z>1554\cdot8\cdot21^7.
```

Thus $\operatorname{jmp}_{\mathrm{term}}\ge37$ and $\delta_2\ge38$.
The valuation refinements follow from $f_0\ge2$ when $3\mid\mu$ and
$f_0\ge4$ when $9\mid\mu$. $\square$

**Discussion.** These bounds act on the actual truncated primitive blocks.
Result (RWZ-R21.7) does not exclude $r=20$: it converts that frontier into a
cross-end problem with at least $37$ actual terminal deficit jumps and a
bounded second-cap depth.

## RWZ-R22. Last-Cap Run Barrier And Low-Generator Exclusion

**Status: Proved for nonempty proper full-$D$ neutral upper filters contained
in decoded full-zero legal ideals on the displayed coprime-positive row. No
verified-basin or state-size bound is imported.**

Let $D\mid\rho(L)$, let $F\subsetneq I(L)$ be such a filter with
irredundant generators

```math
(a_1,b_1),\ldots,(a_k,b_k),
\qquad t_i:=u-b_i,
```

and let $I(L')=I(L)\setminus F$ be its decoded legal child. Put

```math
r:=\operatorname{edge}_3(F),
\qquad
\ell:=\operatorname{edge}_2(F),
\qquad
q:=t_{\mathrm{last}}(F)=u-1-r.
```

**Bound Result.** **Last-Cap Run Barrier.**

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
L,L'\text{ are decoded legal bridges on the displayed row},
\\
F\subsetneq I(L)\text{ is a nonempty upper filter},
\quad S_+(F)=mD,
\quad m\in\mathbb Z_{>0},
\quad I(L')=I(L)\setminus F,
\\
D\mid\rho(L),
\quad
(a_1,b_1),\ldots,(a_k,b_k)\text{ are the irredundant generators of }F,
\\
a_1<\cdots<a_k,
\quad b_1>\cdots>b_k,
\quad t_i=u-b_i,
\quad r=\operatorname{edge}_3(F),
\quad \ell=\operatorname{edge}_2(F),
\quad q=u-1-r
\\[1mm]
\Longrightarrow
\\[1mm]
D\mid\rho(L'),
\qquad
T_{w(L')}=\operatorname{id}\pmod D,
\\
\mathfrak p_t(L')=a_k,
\qquad
j_t(L')=t+a_k
\quad(t_k\le t\le q),
\\
\{j_t(L'):t_k\le t\le q\}
=\{t_k+a_k,\ldots,q+a_k\},
\\
u-r-t_k\le z+24,
\qquad
t_k+r\ge u-z-24=57{,}079{,}295{,}983.
\end{gathered}}
\tag{RWZ-R22.1}
```

**Proof.** Equation (RWZ-R7.7) gives

```math
\rho(L')-\rho(L)=4mD,
```

so $D\mid\rho(L')$. The child word still has length $n$ and weight $u$;
because $D=2^n-3^u$, (RWZ-R13.2) makes it an affine identity word.

For $t_k\le t\le q$, the last cap is $a_k$. Monotonicity of
$\mathfrak p_t(L)$ and the definition of the last affected phase $q$ give
$\mathfrak p_t(L)<a_k$ throughout this interval. Equation (RWZ-R7.5) proves
the displayed constant child prefix and consecutive physical one positions.
There are $q-t_k+1=u-r-t_k$ such positions. If their number were at least
$z+25$,
the two length-$(z+24)$ cyclic factors beginning at $t_k+a_k$ and
$t_k+a_k+1$ would both be $1^{z+24}$, contrary to (RWZ-R20.4). Hence the
run has length at most $z+24$, which proves the last line. $\square$

**Low-Generator Exclusion.** In the same domain,

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
\text{the hypotheses and notation of (RWZ-R22.1) hold},
\quad k\in\{1,2\}
\\[1mm]
\Longrightarrow\bot.
\end{gathered}}
\tag{RWZ-R22.2}
```

**Proof.** For $k=1$, (RWZ-R7.2)--(RWZ-R7.3),
$\mathfrak B_1=\mathfrak B_2-1<41$, and $\lambda_3>1$ give

```math
t_1+r\le\ell+r\le\ell+\lambda_3r<41,
\qquad t_1+r\le40,
```

contradicting (RWZ-R22.1).

Now let $k=2$. Equations (RWZ-R7.2), (RWZ-R10.3), and (RWZ-R11.11) give

```math
\ell,t_1\le41,
\qquad r\le39,
\qquad
\log_2\mu<42-\ell-\lambda_3r.
```

Exact row arithmetic gives

```math
41z=3{,}298{,}398{,}721{,}505
<3{,}300{,}673{,}087{,}488=24u.
```

Thus gap positivity implies $a_1,\delta_1\le23$. Since
$t_1\le\ell$ and $\lambda_3<8/5$,

```math
\log_2\!\left(\mu3^{r+t_1}\right)
<42-\ell+\lambda_3t_1
\le42+\frac35\ell
\le\frac{333}{5}<67,
```

and therefore

```math
\operatorname{amp}_{\mathrm{hd}}<2^{67}+2^{23}<2^{68},
\qquad
\log_2\operatorname{amp}_{\mathrm{hd}}<68.
```

The head inequality in (RWZ-R21.2) now yields

```math
d
<68\sum_{i=0}^{23}\lambda_3^i
<68\sum_{i=0}^{23}2^i
<68\cdot2^{24}
=1{,}140{,}850{,}688.
```

Because $d\ge t_2-t_1$,

```math
t_2\le1{,}140{,}850{,}728,
\qquad
t_2+r\le1{,}140{,}850{,}767,
```

again contradicting (RWZ-R22.1). $\square$

**Discussion.** The full-zero parent hypothesis is essential: (RWZ-R7.7)
preserves an arbitrary numerator residue modulo $D$, whereas (RWZ-R20.4)
applies only after that residue is zero. Result (RWZ-R22.2) makes the
computer-assisted edge exclusions (RWZ-R16) and (RWZ-R19) unnecessary for
low-generator branch closure, but those exact certificates remain valid
independent side results. This theorem neither forces a neutral filter to
exist nor excludes $k\ge3$ or the parent affine identity word.

**Compute Support.** The exact displayed-row integer margins in
(RWZ-R22.2) are pinned by
[`tools/verify_rwz_bounds.py`](../../../../../../tools/verify_rwz_bounds.py) and
[`tests/test_verify_rwz_bounds.py`](../../../../../../tests/test_verify_rwz_bounds.py).

## RWZ-R23. Multi-Cap Endpoint Rigidity And Three-Generator Exclusion

**Status: Proved for nonempty proper full-$D$ neutral upper filters in the
coprime-positive `RWZ-R6`--`RWZ-R7` domain. The three-generator exclusion
additionally assumes a decoded full-zero parent and legal child on the
displayed row. No verified-basin or state-size bound is imported.**

Let $F$ have $k\ge2$ ordered irredundant generators, and put

```math
\begin{gathered}
k\ge2,
\qquad
(a_1,b_1),\ldots,(a_k,b_k)
\text{ are the ordered irredundant generators of }F,
\\
a_1<\cdots<a_k,
\qquad
b_1>\cdots>b_k,
\\
t_i:=u-b_i,
\qquad
j_t:=t+\mathfrak p_t(L),\\
q_i:=\max\{t_i\le t<t_{i+1}:\mathfrak p_t(L)<a_i\}
\quad(1\le i<k),
\qquad
q_k:=t_{\mathrm{last}}(F),\\
\operatorname{len}_i:=q_i-t_i+1,
\qquad
\operatorname{sep}_{i,i+1}:=t_{i+1}-q_i-1,\\
\ell:=j_{t_1},
\qquad
\operatorname{edge}_3(F)=u-1-q_k,
\qquad
\operatorname{disp}_i:=j_{t_i}-\ell,\\
\operatorname{tail}_i:=q_k-q_i,
\qquad
\delta_i:=a_i-\mathfrak p_{t_i}(L),
\qquad
\operatorname{inc}_{i,v}
:=\mathfrak p_{t_i+v}(L)-\mathfrak p_{t_i}(L),\\
\operatorname{jmp}_{\mathrm{hd}}
:=\#\{v:1\le v<\operatorname{len}_1,\ \operatorname{inc}_{1,v}>
\operatorname{inc}_{1,v-1}\},\\
\mathcal P_i
:=\sum_{v=0}^{\operatorname{len}_i-1}
2^v(2^{\delta_i}-2^{\operatorname{inc}_{i,v}})
3^{\operatorname{len}_i-1-v}.
\end{gathered}
\tag{RWZ-R23.1}
```

Generator membership makes every displayed interval nonempty.

**Multi-Cap Primitive Normal Form.** If $S_+(F)=mD$, put
$\mu:=m/(2^{\ell-2}3^{\operatorname{edge}_3(F)})$. Then

```math
\boxed{
\begin{gathered}
L\text{ satisfies the positive coprime legal-bridge hypotheses of RWZ-R6},
\\
\varnothing\ne F\subsetneq I(L)\text{ is an upper filter},
\quad
(a_i,b_i)_{i=1}^k\text{ and all block quantities satisfy (RWZ-R23.1)},
\\
S_+(F)=mD,
\qquad
m\in\mathbb Z_{>0},
\qquad
\mu:=\frac{m}{2^{\ell-2}3^{\operatorname{edge}_3(F)}}
\\[1mm]
\Longrightarrow
\\[1mm]
\mu D
=\sum_{i=1}^k2^{\operatorname{disp}_i}3^{\operatorname{tail}_i}\mathcal P_i,
\qquad
\mu,\mathcal P_1,\ldots,\mathcal P_k\in2\mathbb Z_{\ge0}+1,
\\
0=\operatorname{disp}_1<\operatorname{disp}_2<\cdots<
\operatorname{disp}_k<n,
\qquad
u>\operatorname{tail}_1>\cdots>\operatorname{tail}_k=0.
\end{gathered}}
\tag{RWZ-R23.2}
```

The exact endpoint interfaces are

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R23.2) hold},
\qquad
\operatorname{amp}_{\mathrm{hd}}
:=\mu3^{\operatorname{edge}_3(F)+t_1}+2^{\delta_1}-1
\\[1mm]
\Longrightarrow
\\[1mm]
\nu_2\!\left(
\mu D-3^{\operatorname{tail}_1}\mathcal P_1
\right)=\operatorname{disp}_2,
\\
\operatorname{disp}_2
<\log_2\operatorname{amp}_{\mathrm{hd}}
\sum_{v=0}^{\operatorname{jmp}_{\mathrm{hd}}+1}\lambda_3^v
\le
\log_2\operatorname{amp}_{\mathrm{hd}}
\sum_{v=0}^{\delta_1}\lambda_3^v,
\\
\mathcal P_k
\equiv\mu2^{n-\operatorname{disp}_k}
\pmod{3^{\operatorname{tail}_{k-1}}},
\qquad
\operatorname{tail}_{k-1}
=\operatorname{len}_k+\operatorname{sep}_{k-1,k},
\\
2^{\delta_k}<3^{\operatorname{sep}_{k-1,k}}
\Longrightarrow
0<\mathcal P_k<3^{\operatorname{tail}_{k-1}}.
\end{gathered}}
\tag{RWZ-R23.3}
```

**Proof.** Split the actual filter support into its $k$ occupied cap
intervals. The $i$th block factors as

```math
2^{j_{t_i}-2}3^{u-1-q_i}\mathcal P_i.
```

Division by
$2^{\ell-2}3^{\operatorname{edge}_3(F)}$ proves (RWZ-R23.2). Each block begins with an
odd positive term, while every later term is even, so $\mathcal P_i$ is
positive and odd; exact dyadic valuation in (RWZ-R6.4) makes $\mu$ odd.
The physical contact positions give
$\operatorname{disp}_k=j_{t_k}-\ell<n$, while
$q_1\ge0$ and $q_k\le u-1$ give $\operatorname{tail}_1<u$.

After the first block, the $i=2$ summand is the unique term of least dyadic
valuation. This proves the first line of (RWZ-R23.3). Repeating the
summation-by-parts calculation used for the head portion of (RWZ-R21.2)
gives the displayed head bound: that calculation uses only $\mathcal P_1$,
the head jumps, and this exact residual valuation, not the number of later
blocks. Modulo
$3^{\operatorname{tail}_{k-1}}$, every block except the last vanishes.
Since $\operatorname{tail}_{k-1}<u$, one has $D\equiv2^n$ modulo that
power, proving the terminal congruence. Finally, the primitive-block
sandwich gives

```math
0<\mathcal P_k
<2^{\delta_k}
\left(3^{\operatorname{len}_k}-2^{\operatorname{len}_k}\right)
<2^{\delta_k}3^{\operatorname{len}_k},
```

which proves the last implication. $\square$

**Bound Result.** **Affine-Identity One-Run Barrier.** For a binary word
$W$, let $\operatorname{run}_1^{\mathrm{cyc}}(W)$ denote its longest cyclic
run of one-bits. Then

```math
\boxed{
\begin{gathered}
|W|=n,
\qquad |W|_1=u,
\qquad T_W=\operatorname{id}\pmod D,
\qquad
\ell_{\mathrm{run}}:=\operatorname{run}_1^{\mathrm{cyc}}(W)\ge2
\\[1mm]
\Longrightarrow
\\[1mm]
D\le(2^z-1)3^{u-\ell_{\mathrm{run}}},
\qquad
\ell_{\mathrm{run}}\le
\left\lfloor
\log_3\frac{(2^z-1)3^u}{D}
\right\rfloor.
\end{gathered}}
\tag{RWZ-R23.4}
```

On the displayed row,

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\quad
|W|=n,
\quad |W|_1=u,
\quad T_W=\operatorname{id}\pmod D
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{run}_1^{\mathrm{cyc}}(W)
\le\operatorname{RunCap}_1
:=50{,}759{,}329{,}944.
\end{gathered}}
\tag{RWZ-R23.5}
```

**Proof.** Rotate $W$ as $1^{\ell_{\mathrm{run}}}A$. Put
$K:=u-\ell_{\mathrm{run}}$; then $A$ has length $K+z$, weight $K$, and
$z$ zeros. The adjacent roots share the prefix
$1^{\ell_{\mathrm{run}}-1}$. Cyclic rotation conjugates $T_W$ by an
invertible branch map modulo $D$, so both rooted rotations remain identity;
cancelling the common prefix makes the complementary maps of $1A$ and $A1$
equal. Thus $D$ divides their translation difference. Exactly,

```math
\rho(1A)=3^K+2\rho(A),
\qquad
\rho(A1)=3\rho(A)+2^{K+z}.
```

Since
$3^K-2^K\le\rho(A)\le2^z(3^K-2^K)$ and $z>0$, their difference is
strictly negative and obeys

```math
0<\left|\rho(1A)-\rho(A1)\right|
\le(2^z-1)3^{u-\ell_{\mathrm{run}}},
```

which proves (RWZ-R23.4). If the longest run has length one, (RWZ-R23.5)
is immediate. Otherwise, on the displayed row, (RWZ-R12.6),
$M=556{,}387{,}125{,}038$, and $2M+1<2^{41}$ give
$D/3^u>2^{-41}$. Also

```math
3^{53}>2^{84},
\qquad
53(z+41)=84\cdot50{,}759{,}329{,}944+42.
```

Therefore $3^{50{,}759{,}329{,}945}>2^{z+41}$, while
$(2^z-1)3^u/D<2^{z+41}$, proving (RWZ-R23.5). $\square$

**Bound Result.** In the three-generator decoded full-zero domain,

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R22.1) and (RWZ-R23.2) hold},
\qquad k=3
\\[1mm]
\Longrightarrow
\\[1mm]
\ell,t_1\le41,
\quad \operatorname{edge}_3(F)\le39,
\quad a_1,\delta_1\le23,
\quad \operatorname{disp}_2<1{,}140{,}850{,}688,
\quad t_2\le1{,}140{,}850{,}728,
\\
\operatorname{len}_2,\operatorname{len}_3\le50{,}759{,}329{,}944,
\quad t_2+\operatorname{len}_2\le51{,}900{,}180{,}672,
\quad t_3\ge86{,}768{,}715{,}329,
\\
\operatorname{sep}_{2,3}\ge34{,}868{,}534{,}657,
\\
59\operatorname{sep}_{2,3}-36(t_2+\operatorname{len}_2)
\ge188{,}837{,}040{,}571,
\\
5\operatorname{sep}_{2,3}-3(t_2+\operatorname{len}_2)-215
\ge18{,}642{,}131{,}054.
\end{gathered}}
\tag{RWZ-R23.6}
```

Consequently,

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R23.6) hold}
\\[1mm]
\Longrightarrow
\\[1mm]
\delta_3\le a_3<\frac zu t_3
<\lambda_3\operatorname{sep}_{2,3},
\qquad
0<\mathcal P_3<3^{\operatorname{tail}_2},
\\
0<\mu2^{n-\operatorname{disp}_3}<3^{\operatorname{tail}_2},
\qquad
\mathcal P_3=\mu2^{n-\operatorname{disp}_3},
\\
\mathcal P_3\text{ odd},
\qquad
\mu2^{n-\operatorname{disp}_3}\text{ even},
\qquad
\bot.
\end{gathered}}
\tag{RWZ-R23.7}
```

**Bound Result.** **Generator-Rank Floor.** Thus every neutral containment
in this domain has generator rank

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R22.1) hold}
\\[1mm]
\Longrightarrow
\qquad k\ge4.
\end{gathered}}
\tag{RWZ-R23.8}
```

**Proof.** Since $\mathfrak B_3<42$, the first-cap argument in
(RWZ-R22.2), now using (RWZ-R23.3), gives the first line of (RWZ-R23.6).
The decoded child is an affine identity word by (RWZ-R22.1), and every
occupied cap interval gives $\operatorname{len}_i$ consecutive child
one-bits. Hence (RWZ-R23.5) bounds
$\operatorname{len}_2,\operatorname{len}_3$. Since

```math
t_3=u-\operatorname{edge}_3(F)-\operatorname{len}_3,
\qquad
\operatorname{sep}_{2,3}=t_3-(t_2+\operatorname{len}_2),
```

the remaining integer bounds and margins follow.

Exact arithmetic gives
$3u-5z=10{,}340{,}389{,}411>0$ and $3^{12}>2^{19}$, hence
$z/u<3/5$ and $\lambda_3>19/12$. The first positive margin in
(RWZ-R23.6) proves

```math
\delta_3\le a_3<\frac35t_3
<\frac{19}{12}\operatorname{sep}_{2,3}
<\lambda_3\operatorname{sep}_{2,3}.
```

Equation (RWZ-R23.3) therefore gives the first no-wrap bound. For the second,
put $\varepsilon_{n,u}:=n-\lambda_3u\in(0,1)$. The multiplier ceiling and
$\operatorname{disp}_3=t_3+\mathfrak p_{t_3}(L)-\ell$ give

```math
\begin{aligned}
\lambda_3\operatorname{tail}_2
-\left(n-\operatorname{disp}_3+\log_2\mu\right)
&>\operatorname{sep}_{2,3}
-(\lambda_3-1)(t_2+\operatorname{len}_2)-43\\
&>0,
\end{aligned}
```

where the second margin in (RWZ-R23.6) and $\lambda_3-1<3/5$ prove the
last inequality. Thus both positive representatives in the terminal
congruence (RWZ-R23.3) are below its modulus and must be equal. But
$\mathcal P_3$ and $\mu$ are odd, while
$j_{t_3}=\ell+\operatorname{disp}_3\le n-1$ gives
$n-\operatorname{disp}_3\ge1$, so the equality has opposite parity. This
proves (RWZ-R23.7). Combine it with (RWZ-R22.2) to
obtain (RWZ-R23.8). $\square$

**Discussion.** The endpoint argument does not iterate automatically to
$k=4$. Neutrality anchors the first residual and the final congruence, but
intermediate residuals are not multiples of $D$. Two intermediate occupied
blocks can also consume the required last-cap delay without forcing the final
no-wrap gap. Result (RWZ-R23.8) neither forces a comparable full-zero child to
exist nor excludes the parent affine identity word or proves MCC.

**Compute Support.** The exact displayed-row run cap, contact bounds, and
strict no-wrap margins in (RWZ-R23.5)--(RWZ-R23.7) are pinned by
[`tools/verify_rwz_bounds.py`](../../../../../../tools/verify_rwz_bounds.py) and
[`tests/test_verify_rwz_bounds.py`](../../../../../../tests/test_verify_rwz_bounds.py).

## RWZ-R24. Canonical-Root Containment Firewall

**Status: Proved in the coprime-positive common context. The final survivor
restrictions additionally assume the displayed cycle-facing row and a
supplied proper neutral deletion. No verified-basin or state-size bound is
imported.**

Let the canonical zero words and their legal ideals be

```math
\operatorname{CanWord}_{u,z}
:=\{w(L):L\in\mathcal L_{u,z}\},
\qquad
\operatorname{CanZero}_{u,z}(D)
:=\{W\in\operatorname{CanWord}_{u,z}:D\mid\rho(W)\}.
\tag{RWZ-R24.1}
```

For $W\in\operatorname{CanZero}_{u,z}(D)$, let $L_W$ be the unique legal
bridge with $w(L_W)=W$, and put $I_W:=I(L_W)$. For a primitive necklace
$[U]$, write $\operatorname{can}_{u,z}([U])$ for its unique member of
$\operatorname{CanWord}_{u,z}$.

**Bound Result.** **Rotation-Orbit Collapse.** For
$W\in\operatorname{CanZero}_{u,z}(D)$,
let $\operatorname{rot}^j(W)$ remove the first $j$ physical bits, where
$0\le j<n$. Then

```math
\boxed{
\begin{gathered}
W\in\operatorname{CanZero}_{u,z}(D),
\qquad 0\le j<n
\\[1mm]
\Longrightarrow
\\[1mm]
\rho\!\left(\operatorname{rot}^j(W)\right)
\equiv
3^{\operatorname{ones}_{<j}(W)}2^{-j}\rho(W)
\equiv0
\pmod D,
\\
\operatorname{can}_{u,z}\!\left([\operatorname{rot}^j(W)]\right)=W,
\qquad
\operatorname{rot}^j(W)\in\operatorname{CanWord}_{u,z}
\iff j=0.
\end{gathered}}
\tag{RWZ-R24.2}
```

Consequently,

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)
=n\left|\operatorname{CanZero}_{u,z}(D)\right|
=n\operatorname{Hit}_{u,z}(D).}
\tag{RWZ-R24.3}
```

**Proof.** Iterating (RWZ-R1.1) through the removed prefix gives the first
congruence in (RWZ-R24.2); its multiplier is a unit modulo $D$.
Coprimality makes every length-$n$, weight-$u$ necklace primitive, and
`EIS-R1` supplies exactly one canonical legal representative per necklace.
This proves the remaining claims and (RWZ-R24.3). $\square$

For arbitrary equal-length, equal-weight binary words $U,V$, extend their bit
difference periodically and define the rooted ballot difference by

```math
\begin{gathered}
U,V\in\{0,1\}^n,
\qquad |U|_1=|V|_1,
\\
\operatorname{bal}_{U,V}(0):=0,
\qquad
\operatorname{bal}_{U,V}(\ell)
:=\sum_{j=0}^{\ell-1}
\left(U_{[j]_n}-V_{[j]_n}\right)
\quad(\ell\in\mathbb Z_{>0}).
\end{gathered}
\tag{RWZ-R24.4}
```

Equal weight makes this function $n$-periodic. Simultaneous rotation obeys

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad 0\le j<n,
\qquad 0\le\ell\le n
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{bal}_{\operatorname{rot}^j(W),\operatorname{rot}^j(V)}(\ell)
=\operatorname{bal}_{W,V}(j+\ell)-\operatorname{bal}_{W,V}(j),
\\
\operatorname{bal}_{\operatorname{rot}^j(W),\operatorname{rot}^j(V)}(\ell)
\ge0\quad(0\le\ell\le n)
\\
\iff
\operatorname{bal}_{W,V}(j)
=\min_{0\le j'<n}\operatorname{bal}_{W,V}(j').
\end{gathered}}
\tag{RWZ-R24.5}
```

At the canonical roots, the exact containment criterion is

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V
\\[1mm]
\Longrightarrow
\\[1mm]
I_V\subsetneq I_W
\iff
\operatorname{bal}_{W,V}(\ell)\ge0
\quad(0\le\ell\le n)
\iff
0\in\operatorname*{argmin}_{0\le j<n}\operatorname{bal}_{W,V}(j).
\end{gathered}}
\tag{RWZ-R24.6}
```

**Proof.** Equation (RWZ-R24.5) follows by reindexing the periodic bit
difference. Its minimum criterion is the cycle lemma with total increment
zero. Directly, $\operatorname{bal}_{W,V}(\ell)\ge0$ for every physical
prefix is equivalent to every one position of $V$ being delayed weakly from
the corresponding one position of $W$. In bridge coordinates this is
$L_V\le L_W$, which is equivalent to $I_V\subseteq I_W$ by the column
encoding. Since $W\ne V$, containment is strict. This is the direct argument
underlying (OAC-R18.2)--(OAC-R18.3), without assuming a pre-oriented rung
pair. Equation (RWZ-R24.5) at $j=0$ proves the final equivalence in
(RWZ-R24.6). $\square$

Define the proper neutral deletions and strictly lower canonical zero words
of a fixed $W\in\operatorname{CanZero}_{u,z}(D)$ by

```math
\begin{gathered}
W\in\operatorname{CanZero}_{u,z}(D),
\\
\begin{aligned}
\operatorname{Del}_D(W)
&:=\{F:\varnothing\ne F\subsetneq I_W,
\ F\text{ is an upper filter of }I_W,
\ D\mid S_+(F)\},\\
\operatorname{Below}_D(W)
&:=\{V\in\operatorname{CanZero}_{u,z}(D):V\ne W,
\ I_V\subsetneq I_W\}.
\end{aligned}
\end{gathered}
\tag{RWZ-R24.7}
```

**Neutral-Deletion Bijection.** These two finite sets are canonically
bijection-equivalent:

```math
\boxed{
\begin{gathered}
W\in\operatorname{CanZero}_{u,z}(D)
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{Del}_D(W)\longleftrightarrow\operatorname{Below}_D(W),
\\
F\longmapsto V_F: I_{V_F}=I_W\setminus F,
\qquad
V\longmapsto I_W\setminus I_V,
\\
S_+(F)=mD
\quad\text{for a unique }m\in\mathbb Z_{>0}.
\end{gathered}}
\tag{RWZ-R24.8}
```

**Proof.** Removing an upper filter leaves a legal ideal. By (EIS-R6.4),
the parent endpoint is zero and $D\mid S_+(F)$ exactly when the child
endpoint is zero. The canonical legal word representing that child is
unique, and proper nonempty deletion makes it distinct from $W$. Conversely,
$I_V\subsetneq I_W$ makes $I_W\setminus I_V$ a nonempty proper upper
filter, and (EIS-R6.4) makes its mass a positive multiple of $D$.
The two constructions are inverse. $\square$

**Bound Result.** **Canonical-Root Firewall And Antichain Gate.** Some
simultaneous rotation of any pair in $\operatorname{CanZero}_{u,z}(D)$ is
ballot-ordered by
(RWZ-R24.5), and zero residue survives that rotation by (RWZ-R24.2). But a
nonzero physical shift is not the canonical root of either primitive
necklace. Recanonicalization returns $W,V$ and yields containment exactly
when zero was already a global ballot minimum. Equivalently,

```math
\boxed{
\begin{gathered}
W\in\operatorname{CanZero}_{u,z}(D)
\Longrightarrow
\left(
\operatorname{Del}_D(W)=\varnothing
\iff
\nexists V\in\operatorname{CanZero}_{u,z}(D)
\text{ with }I_V\subsetneq I_W
\right),
\\
\operatorname{Del}_D(W)=\varnothing
\quad\text{for every }W\in\operatorname{CanZero}_{u,z}(D)
\\
\iff
\{I_W:W\in\operatorname{CanZero}_{u,z}(D)\}
\text{ is an antichain},
\\
\operatorname{Hit}_{u,z}(D)=1,
\qquad
\operatorname{CanZero}_{u,z}(D)=\{W\}
\Longrightarrow
\operatorname{Del}_D(W)=\varnothing.
\end{gathered}}
\tag{RWZ-R24.9}
```

This order statement has no reverse cardinality implication: several
canonical zero ideals may remain pairwise incomparable.

**Bound Result.** **Displayed Neutral-Survivor Interface.** On the displayed
row, suppose $W$ is the canonical parity word of a hypothetical nontrivial
positive cycle, $V\in\operatorname{CanZero}_{u,z}(D)$,
$I_V\subsetneq I_W$. Then

```math
\boxed{
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\\
W\text{ is the canonical word of a hypothetical nontrivial positive cycle},
\\
W\in\operatorname{CanZero}_{u,z}(D),
\qquad
V\in\operatorname{CanZero}_{u,z}(D),
\qquad I_V\subsetneq I_W,
\\
F:=I_W\setminus I_V,
\qquad S_+(F)=mD,
\qquad m\in\mathbb Z_{>0},
\\
\operatorname{gen}(F):=
\#\{\text{irredundant minimal generators of }F\},
\qquad
x_W:=\rho(W)/D,
\quad x_V:=\rho(V)/D
\\[1mm]
\Longrightarrow
\\[1mm]
m\ge2,
\qquad m\not\equiv1\pmod8,
\qquad \operatorname{gen}(F)\ge4,
\\
x_V=x_W+4m,
\qquad
\ell_{\mathrm{lcp}}:=2+\nu_2(m)<n,
\\
\operatorname{lcp}(W,V)=\ell_{\mathrm{lcp}},
\qquad
(W_{\ell_{\mathrm{lcp}}},V_{\ell_{\mathrm{lcp}}})=(1,0)
\quad\text{in zero-based physical indexing}.
\end{gathered}}
\tag{RWZ-R24.10}
```

**Proof.** Equation (OAC-R13.4) gives the congruence restriction and hence
$m\ge2$. Result (RWZ-R23.8) gives the generator-rank floor. Equation
(EIS-R6.8) gives $x_V=x_W+4m$. Containment and the bijection
(RWZ-R24.8) type $W,V$ as supplied decoded rungs separated by $m$, so
(OAC-R18.5)--(OAC-R18.6) give the exact common prefix and first-difference
orientation. $\square$

**Discussion.** One affine zero supplies one canonical legal target vertex,
not $n$ vertices; its $n$ rooted rotations all collapse to that vertex.
Neutral descent therefore requires a second zero necklace and an independent
canonical-root ballot alignment. Rotation invariance supplies neither. This
firewall does not force a second zero word, containment, a neutral deletion,
or row exclusion.

## RWZ-R25. Positive Wrap-Quotient Chain And Near-Resonant Cut Corridors

**Status: Proved for every full-$D$ neutral upper filter satisfying the
positive coprime multi-cap normal form (RWZ-R23.2). The unique-integer cut
conclusion additionally assumes $0<\varepsilon_{n,u}<1$, hence applies on
the displayed row. No verified-basin, state-size, or decoded-child hypothesis
is used.**

Retain all notation from (RWZ-R23.1)--(RWZ-R23.2), and extend it by

```math
\begin{gathered}
\lambda_3:=\log_2 3,
\qquad
\Lambda_{n,u}:=\frac{2^n}{3^u},
\qquad
\varepsilon_{n,u}:=n-\lambda_3u=\log_2\Lambda_{n,u},
\\
\operatorname{tail}_0:=u,
\qquad
\operatorname{disp}_{k+1}:=n.
\end{gathered}
\tag{RWZ-R25.1}
```

For $1\le i\le k$, define the suffix primitive mass, positive wrap quotient,
and wrap span by

```math
\begin{aligned}
\operatorname{mass}^{\mathrm{suf}}_i
&:=
\sum_{i'=i}^k
2^{\operatorname{disp}_{i'}-\operatorname{disp}_i}
3^{\operatorname{tail}_{i'}}\mathcal P_{i'},\\
\operatorname{quo}^{\mathrm{wrap}}_i
&:=
\frac{
\mu2^{n-\operatorname{disp}_i}
-\operatorname{mass}^{\mathrm{suf}}_i
}{3^{\operatorname{tail}_{i-1}}},
\qquad
\operatorname{quo}^{\mathrm{wrap}}_{k+1}:=\mu,\\
\operatorname{span}^{\mathrm{wrap}}_i
&:=
\operatorname{tail}_{i-1}-\operatorname{tail}_i.
\end{aligned}
\tag{RWZ-R25.2}
```

Thus

```math
\boxed{
\begin{aligned}
\operatorname{span}^{\mathrm{wrap}}_1
&=\operatorname{edge}_3(F)+t_1+\operatorname{len}_1,\\
\operatorname{span}^{\mathrm{wrap}}_i
&=\operatorname{sep}_{i-1,i}+\operatorname{len}_i
\quad(2\le i\le k),\\
\sum_{i=1}^k\operatorname{span}^{\mathrm{wrap}}_i&=u.
\end{aligned}}
\tag{RWZ-R25.3}
```

**Positive Odd Wrap Chain.** Every suffix residual is a positive odd integer,
and consecutive residuals obey an exact local equation:

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R23.2) and
(RWZ-R25.1)--(RWZ-R25.2) hold}
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{mass}^{\mathrm{suf}}_i\in2\mathbb Z_{\ge0}+1
\quad(1\le i\le k),
\\
\operatorname{quo}^{\mathrm{wrap}}_i\in2\mathbb Z_{\ge0}+1
\quad(1\le i\le k+1),
\\
\operatorname{quo}^{\mathrm{wrap}}_1
=\operatorname{quo}^{\mathrm{wrap}}_{k+1}=\mu,
\\[1mm]
2^{\operatorname{disp}_{i+1}-\operatorname{disp}_i}
\operatorname{quo}^{\mathrm{wrap}}_{i+1}
=
\mathcal P_i+
3^{\operatorname{span}^{\mathrm{wrap}}_i}
\operatorname{quo}^{\mathrm{wrap}}_i
\quad(1\le i\le k).
\end{gathered}}
\tag{RWZ-R25.4}
```

In particular,

```math
\boxed{
\operatorname{disp}_{i+1}-\operatorname{disp}_i
=
\nu_2\!\left(
\mathcal P_i+
3^{\operatorname{span}^{\mathrm{wrap}}_i}
\operatorname{quo}^{\mathrm{wrap}}_i
\right)
\quad(1\le i\le k).}
\tag{RWZ-R25.5}
```

Conversely, the local equations in (RWZ-R25.4), together with their endpoint
conditions, telescope to the global normal form (RWZ-R23.2).

**Bound Result.** **Exact Near-Resonant Product.** Put

```math
\begin{aligned}
\operatorname{gain}^{\mathrm{wrap}}_i
&:=
\frac{\mathcal P_i}{
3^{\operatorname{span}^{\mathrm{wrap}}_i}
\operatorname{quo}^{\mathrm{wrap}}_i}>0,\\
\operatorname{phase}^{\mathrm{wrap}}_i
&:=
\log_2\!\left(1+\operatorname{gain}^{\mathrm{wrap}}_i\right),\\
\operatorname{pre}^{\mathrm{wrap}}_i
&:=
\operatorname{span}^{\mathrm{wrap}}_i-\operatorname{len}_i,
\qquad 1\le i\le k.
\end{aligned}
\tag{RWZ-R25.6}
```

Then

```math
\boxed{
\prod_{i=1}^k
\left(1+\operatorname{gain}^{\mathrm{wrap}}_i\right)
=
\frac{2^n}{3^u}
=
\Lambda_{n,u}.}
\tag{RWZ-R25.7}
```

Because $k\ge2$, positivity gives

```math
\boxed{
0<\operatorname{gain}^{\mathrm{wrap}}_i<\Lambda_{n,u}-1,
\qquad
\sum_{i=1}^k\operatorname{gain}^{\mathrm{wrap}}_i
<\Lambda_{n,u}-1.}
\tag{RWZ-R25.8}
```

Every local step lies inside the full row separation:

```math
\boxed{
\begin{aligned}
0<&
\operatorname{disp}_{i+1}-\operatorname{disp}_i
-\lambda_3\operatorname{span}^{\mathrm{wrap}}_i
+\log_2
\frac{\operatorname{quo}^{\mathrm{wrap}}_{i+1}}
{\operatorname{quo}^{\mathrm{wrap}}_i}
\\
&=
\operatorname{phase}^{\mathrm{wrap}}_i
<\varepsilon_{n,u},
\qquad
\sum_{i=1}^k\operatorname{phase}^{\mathrm{wrap}}_i
=\varepsilon_{n,u}.
\end{aligned}}
\tag{RWZ-R25.9}
```

Thus
$\operatorname{pre}^{\mathrm{wrap}}_1
=\operatorname{edge}_3(F)+t_1$ and
$\operatorname{pre}^{\mathrm{wrap}}_i=\operatorname{sep}_{i-1,i}$ for
$2\le i\le k$. The primitive-block lower bound gives the all-cap deficit
restriction

```math
\boxed{
2^{\delta_i}-1
<
(\Lambda_{n,u}-1)
3^{\operatorname{pre}^{\mathrm{wrap}}_i+1}
\operatorname{quo}^{\mathrm{wrap}}_i
\quad(1\le i\le k).}
\tag{RWZ-R25.10}
```

**Bound Result.** **Carry Corridors At Every Internal Cut.** For
$2\le i\le k$, the partial products in (RWZ-R25.7) give

```math
\boxed{
1<
\frac{
2^{\operatorname{disp}_i}\operatorname{quo}^{\mathrm{wrap}}_i
}{
\mu3^{u-\operatorname{tail}_{i-1}}
}
<\Lambda_{n,u}.}
\tag{RWZ-R25.11}
```

Equivalently, the positive odd wrap quotient lies in the open corridor

```math
\boxed{
\frac{\mu3^{u-\operatorname{tail}_{i-1}}}
{2^{\operatorname{disp}_i}}
<
\operatorname{quo}^{\mathrm{wrap}}_i
<
\Lambda_{n,u}
\frac{\mu3^{u-\operatorname{tail}_{i-1}}}
{2^{\operatorname{disp}_i}}.}
\tag{RWZ-R25.12}
```

Its absolute width is exactly

```math
\boxed{
\frac{\mu D}{
2^{\operatorname{disp}_i}3^{\operatorname{tail}_{i-1}}}.}
\tag{RWZ-R25.13}
```

Define

```math
\begin{aligned}
\operatorname{base}^{\mathrm{wrap}}_i
:={}&
(\lambda_3-1)
\left(t_{i-1}+\operatorname{len}_{i-1}\right)
+\ell+\lambda_3\operatorname{edge}_3(F)
\\
&+
\log_2
\frac{\mu}{\operatorname{quo}^{\mathrm{wrap}}_i}.
\end{aligned}
\tag{RWZ-R25.14}
```

Then the temporal separator and parent zero-prefix obey

```math
\boxed{
\operatorname{base}^{\mathrm{wrap}}_i
<
\operatorname{sep}_{i-1,i}+\mathfrak p_{t_i}(L)
<
\operatorname{base}^{\mathrm{wrap}}_i+\varepsilon_{n,u}
\quad(2\le i\le k).}
\tag{RWZ-R25.15}
```

Whenever $0<\varepsilon_{n,u}<1$, the integer contact coordinate is uniquely
determined:

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R25.15) hold},
\qquad 0<\varepsilon_{n,u}<1
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{base}^{\mathrm{wrap}}_i\notin\mathbb Z,
\\
\operatorname{sep}_{i-1,i}+\mathfrak p_{t_i}(L)
=
\left\lceil\operatorname{base}^{\mathrm{wrap}}_i\right\rceil
\quad(2\le i\le k).
\end{gathered}}
\tag{RWZ-R25.16}
```

The equivalent exact suffix balance is

```math
\boxed{
\begin{aligned}
&
\operatorname{sep}_{i-1,i}+\mathfrak p_{t_i}(L)
+\log_2\operatorname{quo}^{\mathrm{wrap}}_i
\\
&\quad+
\log_2\!\left(
1+
\frac{
\operatorname{mass}^{\mathrm{suf}}_i
}{
3^{\operatorname{tail}_{i-1}}
\operatorname{quo}^{\mathrm{wrap}}_i
}
\right)
\\
&=
(\lambda_3-1)
\left(t_{i-1}+\operatorname{len}_{i-1}\right)
+\ell+\lambda_3\operatorname{edge}_3(F)
+\log_2\mu+\varepsilon_{n,u},
\qquad 2\le i\le k.
\end{aligned}}
\tag{RWZ-R25.17}
```

**Bound Result.** **Right-Hand No-Wrap Obstruction.** Positivity yields

```math
\boxed{
\mu2^{n-\operatorname{disp}_i}
=
\operatorname{mass}^{\mathrm{suf}}_i
+3^{\operatorname{tail}_{i-1}}
\operatorname{quo}^{\mathrm{wrap}}_i
>
3^{\operatorname{tail}_{i-1}}
\quad(2\le i\le k).}
\tag{RWZ-R25.18}
```

Thus an upper no-wrap estimate at any internal cut is already
contradictory; no upper bound on the suffix primitive mass and no parity pin
are additionally required. In particular, the second no-wrap inequality in
(RWZ-R23.7) alone excludes the three-generator branch.

**Proof.** The first term of
$\operatorname{mass}^{\mathrm{suf}}_i$ is odd and every later term is even,
so each suffix mass is positive odd. The normal form gives

```math
\boxed{
\begin{aligned}
2^{\operatorname{disp}_i}
\left(
\mu2^{n-\operatorname{disp}_i}
-\operatorname{mass}^{\mathrm{suf}}_i
\right)
={}&
\mu3^u
\\
&+
\sum_{i'<i}
2^{\operatorname{disp}_{i'}}
3^{\operatorname{tail}_{i'}}\mathcal P_{i'}.
\end{aligned}}
\tag{RWZ-R25.19}
```

The right side is positive and divisible by
$3^{\operatorname{tail}_{i-1}}$. Since that power is coprime to
$2^{\operatorname{disp}_i}$, the quotient in (RWZ-R25.2) is a positive
integer. Its numerator is even minus odd because
$\operatorname{disp}_i<n$, so the quotient is odd. At $i=1$,
$\operatorname{mass}^{\mathrm{suf}}_1=\mu D$, hence
$\operatorname{quo}^{\mathrm{wrap}}_1=\mu$.

For adjacent suffixes with $i<k$,

```math
\operatorname{mass}^{\mathrm{suf}}_i
=
3^{\operatorname{tail}_i}\mathcal P_i
+2^{\operatorname{disp}_{i+1}-\operatorname{disp}_i}
\operatorname{mass}^{\mathrm{suf}}_{i+1}.
```

Substitution in (RWZ-R25.2) proves the $i<k$ equations in (RWZ-R25.4).
The definition of $\operatorname{quo}^{\mathrm{wrap}}_k$ and
$\operatorname{mass}^{\mathrm{suf}}_k=\mathcal P_k$ gives the final $i=k$
equation directly. Oddness of the next wrap quotient proves (RWZ-R25.5).
Multiplying the $i$th local recurrence by
$2^{\operatorname{disp}_i}3^{\operatorname{tail}_i}$ and summing telescopes
from $\mu3^u$ to $\mu2^n$, proving equivalence with (RWZ-R23.2).

Dividing each local recurrence by
$3^{\operatorname{span}^{\mathrm{wrap}}_i}
\operatorname{quo}^{\mathrm{wrap}}_i$ and multiplying over $i$ proves
(RWZ-R25.7). Positivity proves (RWZ-R25.8), and logarithms prove
(RWZ-R25.9). Directly from (RWZ-R23.1), the $i$th primitive block has
$v=0$ term
$(2^{\delta_i}-1)3^{\operatorname{len}_i-1}$ and all later terms are
positive. This lower bound, together with (RWZ-R25.8), proves
(RWZ-R25.10) for arbitrary $k$.

Multiplication only over $1\le i'<i$ proves (RWZ-R25.11); solving for the
wrap quotient gives (RWZ-R25.12)--(RWZ-R25.13). Use

```math
u-\operatorname{tail}_{i-1}
=
\operatorname{edge}_3(F)+t_{i-1}+\operatorname{len}_{i-1},
```

```math
\operatorname{disp}_i
=
t_{i-1}+\operatorname{len}_{i-1}
+\operatorname{sep}_{i-1,i}
+\mathfrak p_{t_i}(L)-\ell
```

in the logarithm of (RWZ-R25.11) to obtain (RWZ-R25.15). The interval has
width less than one under the stated hypothesis, proving (RWZ-R25.16).
Taking logarithms directly in the equality of (RWZ-R25.18) gives
(RWZ-R25.17); positivity proves the strict inequality in (RWZ-R25.18).
$\square$

**Discussion.** This resolves the statement that intermediate residuals are
not multiples of $D$: every residual is instead a positive odd wrap quotient
in a local exact equation. It does not bound those quotients.

For $k=4$, the exact surviving system has three internal odd wrap quotients
whose absolute sizes are uncontrolled:
$\operatorname{quo}^{\mathrm{wrap}}_2$,
$\operatorname{quo}^{\mathrm{wrap}}_3$, and
$\operatorname{quo}^{\mathrm{wrap}}_4$. Moreover,

```math
3\cdot50{,}759{,}329{,}944
=152{,}277{,}989{,}832
>137{,}528{,}045{,}312=u,
```

so the existing one-run barrier does not force a large intermediate
separator: three occupied cap runs can consume the temporal span. Therefore
(RWZ-R25) does not exclude $k=4$.

## RWZ-R26. Strict-Record Ordering Of The Wrap Chain

**Status: Proved for every full-$D$ neutral upper filter satisfying
(RWZ-R25) on a strict upper-record row. The displayed-row specialization uses
only its exact upper-record arithmetic, not a verified-basin or state-size
bound.**

Define the upper approximation error and the strict-record hypothesis by

```math
\boxed{
\begin{gathered}
\operatorname{err}_+(u'):=\lceil u'\lambda_3\rceil-u'\lambda_3
\quad(u'\in\mathbb Z_{>0}),
\\
n=\lceil u\lambda_3\rceil,
\qquad
\varepsilon_{n,u}=\operatorname{err}_+(u),
\\
\operatorname{err}_+(u)<\operatorname{err}_+(u')
\quad(1\le u'<u).
\end{gathered}}
\tag{RWZ-R26.1}
```

For $1\le i_0<i_1\le k+1$, put

```math
\begin{aligned}
\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
&:=
\operatorname{disp}_{i_1}-\operatorname{disp}_{i_0},\\
\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
&:=
\sum_{i=i_0}^{i_1-1}\operatorname{span}^{\mathrm{wrap}}_i
=
\operatorname{tail}_{i_0-1}-\operatorname{tail}_{i_1-1},\\
\operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}
&:=
\sum_{i=i_0}^{i_1-1}\operatorname{phase}^{\mathrm{wrap}}_i.
\end{aligned}
\tag{RWZ-R26.2}
```

**Bound Result.** **Proper-Segment Quotient Order.** Every proper contiguous
segment of the wrap chain satisfies

```math
\boxed{
\begin{gathered}
\text{the hypotheses and notation of (RWZ-R25.1)--(RWZ-R25.9) and
(RWZ-R26.1)--(RWZ-R26.2) hold},
\\
1\le i_0<i_1\le k+1,
\qquad
(i_0,i_1)\ne(1,k+1)
\\[1mm]
\Longrightarrow
\\[1mm]
0<\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}<u,
\qquad
0<\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}<n,
\\
0<\operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}
<\varepsilon_{n,u},
\\
\log_2
\frac{\operatorname{quo}^{\mathrm{wrap}}_{i_1}}
{\operatorname{quo}^{\mathrm{wrap}}_{i_0}}
=
\operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}
-\left(
\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
-\lambda_3\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
\right).
\end{gathered}}
\tag{RWZ-R26.3}
```

Consequently the cumulative span slope determines the complete quotient
order:

```math
\boxed{
\begin{gathered}
\text{the hypotheses and proper-segment domain of (RWZ-R26.3) hold}
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{quo}^{\mathrm{wrap}}_{i_1}
>\operatorname{quo}^{\mathrm{wrap}}_{i_0}
\iff
\frac{\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}}
{\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}}
<\lambda_3,
\\
\operatorname{quo}^{\mathrm{wrap}}_{i_1}
<\operatorname{quo}^{\mathrm{wrap}}_{i_0}
\iff
\frac{\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}}
{\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}}
>\lambda_3.
\end{gathered}}
\tag{RWZ-R26.4}
```

**Bound Result.** **Rank-Four Cyclic Order Constraint.** The endpoint equality
and proper-segment order give

```math
\boxed{
\begin{gathered}
\text{the hypotheses of (RWZ-R26.3) hold}
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{quo}^{\mathrm{wrap}}_1,\ldots,
\operatorname{quo}^{\mathrm{wrap}}_k
\text{ are pairwise distinct positive odd integers},
\\
\operatorname{quo}^{\mathrm{wrap}}_{k+1}
=\operatorname{quo}^{\mathrm{wrap}}_1=\mu,
\\[1mm]
k=4
\Longrightarrow
\begin{cases}
\#\{\mu,\operatorname{quo}^{\mathrm{wrap}}_2,
\operatorname{quo}^{\mathrm{wrap}}_3,
\operatorname{quo}^{\mathrm{wrap}}_4\}=4,\\
\left|\operatorname{quo}^{\mathrm{wrap}}_{i_1}
-\operatorname{quo}^{\mathrm{wrap}}_{i_0}\right|\ge2
\quad(1\le i_0<i_1\le4),\\
\exists i_{\uparrow},i_{\downarrow}\in\{1,2,3,4\}:\\
\quad
\operatorname{quo}^{\mathrm{wrap}}_{i_{\uparrow}+1}
>\operatorname{quo}^{\mathrm{wrap}}_{i_{\uparrow}},
\qquad
\dfrac{\operatorname{disp}_{i_{\uparrow}+1}
-\operatorname{disp}_{i_{\uparrow}}}
{\operatorname{span}^{\mathrm{wrap}}_{i_{\uparrow}}}<\lambda_3,\\
\quad
\operatorname{quo}^{\mathrm{wrap}}_{i_{\downarrow}+1}
<\operatorname{quo}^{\mathrm{wrap}}_{i_{\downarrow}},
\qquad
\dfrac{\operatorname{disp}_{i_{\downarrow}+1}
-\operatorname{disp}_{i_{\downarrow}}}
{\operatorname{span}^{\mathrm{wrap}}_{i_{\downarrow}}}>\lambda_3.
\end{cases}
\end{gathered}}
\tag{RWZ-R26.5}
```

Here the cyclic convention in the last two lines uses
$\operatorname{quo}^{\mathrm{wrap}}_5
=\operatorname{quo}^{\mathrm{wrap}}_1$ when $k=4$.

**Proof.** Sum (RWZ-R25.9) over $i_0\le i<i_1$. The displacement and
quotient logarithms telescope, proving the identity in (RWZ-R26.3).
Result (RWZ-R23.2) and $\operatorname{disp}_{k+1}=n$ give strictly increasing
displacement endpoints from $0$ to $n$, so a proper segment has displacement
strictly between them. Properness also omits at least one positive wrap span
and one positive local phase; their total sums are $u$ and
$\varepsilon_{n,u}$, respectively. This proves all three strict bounds.

Because $\lambda_3$ is irrational, the parenthesized separation in
(RWZ-R26.3) is nonzero. If it is negative, the quotient logarithm is
positive. If it is positive, integrality gives

```math
\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
\ge
\left\lceil
\lambda_3\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
\right\rceil,
```

and the strict-record property gives

```math
\begin{aligned}
\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}
-\lambda_3\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
&\ge
\operatorname{err}_+\!\left(
\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}
\right)\\
&>\varepsilon_{n,u}
>\operatorname{phase}^{\mathrm{wrap}}_{i_0,i_1}.
\end{aligned}
```

The quotient logarithm is then negative, proving (RWZ-R26.4). Every pair
among the first $k$ quotients determines a proper segment, so they are
distinct; (RWZ-R25.4) supplies positivity, oddness, and endpoint equality.
At $k=4$, distinct odd values differ by at least two. A cyclic sequence of
distinct adjacent values returning to its start must contain both a rise and
a fall, and (RWZ-R26.4) types their local slopes. This proves
(RWZ-R26.5). $\square$

**Discussion.** On the displayed row, the strict-record arithmetic is the
unconditional continued-fraction assertion immediately after (CCA-R11.1),
proved in the `CCA-R11` derivation independently of its state-window clauses.
No verified-basin conclusion is used. Result (RWZ-R26) controls the complete
relative order of the rank-four wrap quotients but not their absolute sizes.
It neither empties an odd corridor, forces the right-hand no-wrap inequality,
excludes rank four, nor proves the row or MCC.

## RWZ-R27. One-Sided Exchange-Component Zero-Sum Criterion

**Status: Proved as an exact reformulation in the coprime-positive canonical
zero fiber. It does not force a second zero word, a one-sided zero-sum,
containment, displayed-row exclusion, or MCC.**

Retain the canonical zero words and ideals from (RWZ-R24.1). For an ordered
pair of distinct canonical zeros, define the one-sided exchange components
and their nonempty subset-mass spectrum by

```math
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\
\operatorname{ExComp}(W\mid V)
:=
\pi_0\!\left(
\operatorname{Hasse}_{\mathrm{und}}(I_W\setminus I_V)
\right),
\\
\operatorname{ExSubMass}_D(W\mid V)
:=
\left\{
\left[
\sum_{C\in\mathscr F}S_+(C)
\right]_D:
\varnothing\ne\mathscr F
\subseteq\operatorname{ExComp}(W\mid V)
\right\}.
\end{gathered}
\tag{RWZ-R27.1}
```

The residue list indexed by the distinct components retains repeated residue
values. By (EIS-R6.2)--(EIS-R6.4), every canonical zero ideal has the same
nonzero target residue:

```math
\boxed{
W\in\operatorname{CanZero}_{u,z}(D)
\Longrightarrow
S_+(I_W)
\equiv\operatorname{Tgt}_{S_+}(D)
=-\kappa_D^{-1}
\not\equiv0
\pmod D.}
\tag{RWZ-R27.2}
```

**One-Sided Component Filters.** Every exchange component, and every
nonempty union of exchange components, is an upper filter of the first
ideal:

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\
C\in\operatorname{ExComp}(W\mid V),
\qquad
\varnothing\ne\mathscr F
\subseteq\operatorname{ExComp}(W\mid V)
\\[1mm]
\Longrightarrow
\\[1mm]
C\text{ is an upper filter of }I_W,
\qquad
\bigcup_{C'\in\mathscr F}C'
\text{ is an upper filter of }I_W.
\end{gathered}}
\tag{RWZ-R27.3}
```

The exact global containment-existence criterion is therefore

```math
\boxed{
\begin{aligned}
&\exists\,W,V\in\operatorname{CanZero}_{u,z}(D)
\text{ with }I_V\subsetneq I_W
\\
&\qquad\iff
\exists\,W,V\in\operatorname{CanZero}_{u,z}(D),\ W\ne V,
\text{ with }0\in\operatorname{ExSubMass}_D(W\mid V).
\end{aligned}}
\tag{RWZ-R27.4}
```

Equivalently, the canonical zero ideals form an antichain exactly when every
ordered one-sided, exchange-component-indexed residue family is
zero-sum-free:

```math
\boxed{
\begin{aligned}
&\{I_W:W\in\operatorname{CanZero}_{u,z}(D)\}
\text{ is an antichain}
\\
&\qquad\iff
0\notin\operatorname{ExSubMass}_D(W\mid V)
\quad\text{for every ordered }W\ne V
\text{ in }\operatorname{CanZero}_{u,z}(D).
\end{aligned}}
\tag{RWZ-R27.5}
```

**Proof.** If $x\in I_W\setminus I_V$ and $x\le y\in I_W$, then
$y\in I_V$ would force $x\in I_V$ by ideality. Thus
$I_W\setminus I_V$ is an upper filter of $I_W$. A saturated chain from an
exchange component to any point above it stays in this difference and in the
same induced Hasse component. This proves (RWZ-R27.3).

Let a nonempty component subfamily in (RWZ-R27.1) have total mass divisible
by $D$, and let $F$ be its union. Removing the upper filter $F$ leaves a
legal ideal with the same endpoint residue by (EIS-R6.4). Moreover
$F\ne I_W$, because otherwise its mass would have the nonzero residue in
(RWZ-R27.2). Hence the deletion is proper and defines a distinct canonical
zero ideal strictly below $I_W$ by (RWZ-R24.8). Conversely, if
$I_V\subsetneq I_W$, take every component of $I_W\setminus I_V$. Their
total mass is
$S_+(I_W)-S_+(I_V)\equiv0\pmod D$. This proves (RWZ-R27.4), and
(RWZ-R24.9) then gives (RWZ-R27.5). $\square$

Define the whole-lobe residue by

```math
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\
\operatorname{ExMassRes}_D(W,V)
:=
\left[S_+(I_W\setminus I_V)\right]_D.
\end{gathered}
\tag{RWZ-R27.6}
```

**Bound Result.** **Meet--Join Corollary.** For every ordered distinct
canonical zero pair,

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{ExMassRes}_D(W,V)
=\operatorname{ExMassRes}_D(V,W),
\\
S_+(I_W\cap I_V)
\equiv
\operatorname{Tgt}_{S_+}(D)
-\operatorname{ExMassRes}_D(W,V)
\pmod D,
\\
S_+(I_W\cup I_V)
\equiv
\operatorname{Tgt}_{S_+}(D)
+\operatorname{ExMassRes}_D(W,V)
\pmod D,
\\
E_D(I_W\cap I_V)=0
\iff
E_D(I_W\cup I_V)=0
\iff
\operatorname{ExMassRes}_D(W,V)=0,
\\
S_+(I_W\setminus I_V)-S_+(I_V\setminus I_W)
\in D(\mathbb Z\setminus\{0\}).
\end{gathered}}
\tag{RWZ-R27.7}
```

**Proof.** Decompose both target masses over their meet and opposite
exchange lobes. Their equality modulo $D$ proves the common lobe residue and
the meet formula; adding both lobes to the meet proves the join formula.
Equation (EIS-R6.4) turns the two target-residue equalities into the displayed
equivalences. Since the two ideals are distinct endpoint collisions,
(EIS-R6.10) makes their integral mass difference a nonzero multiple of $D$.
$\square$

For an incomparable zero pair, vanishing whole-lobe residue therefore makes
$I_W\cap I_V$ and $I_W\cup I_V$ the lower and upper vertices of a zero
diamond. A nonzero whole-lobe residue prevents this meet--join repair, but it
does not rule out a neutral proper component subunion; that information is
exactly the full spectrum in (RWZ-R27.1).

**Bound Result.** **Exchange-Component Zero-Sum Bound.** Let

```math
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\
\operatorname{ExResGrp}_D(W\mid V)
:=
\left\langle
\left\{
[S_+(C)]_D:C\in\operatorname{ExComp}(W\mid V)
\right\}
\right\rangle
\le\mathbb Z/D\mathbb Z.
\end{gathered}
\tag{RWZ-R27.8}
```

If the canonical zero ideals form an antichain, then every ordered distinct
pair satisfies

```math
\boxed{
\begin{gathered}
\{I_{W'}:W'\in\operatorname{CanZero}_{u,z}(D)\}
\text{ is an antichain},
\\
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V
\\[1mm]
\Longrightarrow
\\[1mm]
\left|\operatorname{ExComp}(W\mid V)\right|
\le
\left|\operatorname{ExResGrp}_D(W\mid V)\right|-1
\le D-1.
\end{gathered}}
\tag{RWZ-R27.9}
```

**Proof.** Order the component-indexed residue family in its generated
subgroup. If the number of components were at least the subgroup
order, two of the corresponding initial partial sums, including the empty
sum, would agree. The intervening nonempty component subfamily would sum to
zero, contradicting (RWZ-R27.5). $\square$

**Discussion.** The two exchange lobes are cross-incomparable: either
comparison between opposite lobes would put the lower point in both ideals
by ideality. Hence the always-available signed equality of their total
masses is precisely an `EIS-R2` component circuit, not a neutral upper
filter. Result (RWZ-R27)
identifies the missing arrangement-sensitive datum: the one-sided
exchange-component subset-mass spectrum. Existing affine-factor and
multi-cap theorems do not determine that spectrum. The criterion is an exact
interface, not an existence theorem; a singleton zero fiber and a larger
zero-sum-free antichain both remain compatible with it.

## RWZ-R28. Skew-Component Integer Dissociation And Zero-Free Compression

**Status: Proved for every pair of legal ideals on a fixed coprime-positive
row in (RWZ-R28.1)--(RWZ-R28.3). Statements (RWZ-R28.4)--(RWZ-R28.7)
additionally assume the ordered canonical-zero domain of (RWZ-R27). No
displayed-row, verified-basin, or state-size input is used.**

For $I,J\in\mathcal J_{u,z}$, define the full skew-component family and its
component assignment by

```math
\begin{gathered}
I,J\in\mathcal J_{u,z},
\\
\operatorname{SkewComp}(I,J)
:=
\pi_0\!\left(
\operatorname{Hasse}_{\mathrm{und}}
\bigl((I\cup J)\setminus(I\cap J)\bigr)
\right),
\\
\mathscr F\subseteq\operatorname{SkewComp}(I,J),
\qquad
\operatorname{Assign}(I,J;\mathscr F)
:=
(I\cap J)\cup\bigcup_{C\in\mathscr F}C.
\end{gathered}
\tag{RWZ-R28.1}
```

**Bound Result.** **Skew-Component Integer-Dissociation Theorem.** Every
component assignment is legal, its positive mass is additive over the
assigned components, and different assignments have different integer
masses:

```math
\boxed{
\begin{gathered}
I,J\in\mathcal J_{u,z},
\qquad
\mathscr F,\mathscr G
\subseteq\operatorname{SkewComp}(I,J)
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{Assign}(I,J;\mathscr F),
\operatorname{Assign}(I,J;\mathscr G)
\in\mathcal J_{u,z},
\\
S_+(C)\in\mathbb Z_{>0}
\quad\text{for every }C\in\operatorname{SkewComp}(I,J),
\\
S_+\!\left(\operatorname{Assign}(I,J;\mathscr F)\right)
=S_+(I\cap J)+\sum_{C\in\mathscr F}S_+(C),
\\
\sum_{C\in\mathscr F}S_+(C)
=\sum_{C\in\mathscr G}S_+(C)
\iff
\mathscr F=\mathscr G.
\end{gathered}}
\tag{RWZ-R28.2}
```

Thus the positive component masses form an integer-dissociated family. In
particular they are pairwise distinct.

**Bound Result.** Every component subfamily obeys the sharp total-mass bound

```math
\boxed{
\begin{gathered}
I,J\in\mathcal J_{u,z},
\qquad
\mathscr F\subseteq\operatorname{SkewComp}(I,J)
\\[1mm]
\Longrightarrow
\\[1mm]
\sum_{C\in\mathscr F}S_+(C)
\ge2^{|\mathscr F|}-1,
\\
\sum_{C\in\mathscr F}S_+(C)=2^{|\mathscr F|}-1
\iff
\{S_+(C):C\in\mathscr F\}
=\{2^k:0\le k<|\mathscr F|\}.
\end{gathered}}
\tag{RWZ-R28.3}
```

**Proof.** The `EIS-R2` component-assignment bijection makes every
$\operatorname{Assign}(I,J;\mathscr F)$ a legal ideal. Additivity gives the
mass formula. Every skew component is nonempty and every normalized cell
weight is a positive integer by (EIS-R6.1), so its mass is in
$\mathbb Z_{>0}$. The fixed-row serialization (EIS-R6.8)--(EIS-R6.9) makes $S_+$
injective on legal ideals, so equal component-subset sums force equal
assignments and hence equal component subfamilies. This proves
(RWZ-R28.2).

For a subfamily of size $k$, its $2^k$ distinct nonnegative integer subset
sums lie between zero and its total mass, proving the first inequality in
(RWZ-R28.3). The case $k=0$ is immediate. For $k\ge1$, equality makes those
subset sums every integer from zero through
$2^k-1$. The unique representation of $1$ supplies a mass-$1$ component;
the subset sums omitting it must then be the even integers. Divide the
remaining component masses by $2$ and iterate. This gives exactly the powers
of $2$, and those powers attain equality. $\square$

**Bound Result.** **Two-Lobe Mass Floors.** For every ordered distinct
canonical-zero pair, the full skew family is the disjoint union of its two
one-sided component families, and therefore

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{SkewComp}(I_W,I_V)
=
\operatorname{ExComp}(W\mid V)
\mathbin{\dot\cup}
\operatorname{ExComp}(V\mid W),
\\
S_+(I_W\setminus I_V)
\ge2^{|\operatorname{ExComp}(W\mid V)|}-1,
\\
S_+(I_V\setminus I_W)
\ge2^{|\operatorname{ExComp}(V\mid W)|}-1,
\\
S_+(I_W\triangle I_V)
\ge
2^{|\operatorname{ExComp}(W\mid V)|
+|\operatorname{ExComp}(V\mid W)|}-1.
\end{gathered}}
\tag{RWZ-R28.4}
```

**Proof.** Equality in each mass bound has the power-of-two characterization
in (RWZ-R28.3) for the corresponding component subfamily. Cross-lobe
elements are incomparable, so
the `EIS-R2` full skew components lie wholly and uniquely on one side. The
three bounds now follow from (RWZ-R28.3). $\square$

**Bound Result.** **Exchange-Subgroup Step.** For an ordered distinct
canonical-zero pair, define the step of the residue subgroup from
(RWZ-R27.8) by

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\\
\operatorname{ExStep}_D(W\mid V)
:=
\frac{D}{|\operatorname{ExResGrp}_D(W\mid V)|}
\\[1mm]
\Longrightarrow
\\[1mm]
\operatorname{ExStep}_D(W\mid V)\mid S_+(C)
\quad\text{for every }C\in\operatorname{ExComp}(W\mid V).
\end{gathered}}
\tag{RWZ-R28.5}
```

**Bound Result.** **Zero-Free Lobe Compression.** If the one-sided spectrum
is zero-free, then

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\qquad
0\notin\operatorname{ExSubMass}_D(W\mid V)
\\[1mm]
\Longrightarrow
\\[1mm]
2^{|\operatorname{ExComp}(W\mid V)|}
\le
1+
\frac{S_+(I_W\setminus I_V)}
{\operatorname{ExStep}_D(W\mid V)}
-
\left\lfloor
\frac{S_+(I_W\setminus I_V)}D
\right\rfloor.
\\[2mm]
|\operatorname{ExComp}(W\mid V)|\ge1
\Longrightarrow
\begin{aligned}
|\operatorname{ExResGrp}_D(W\mid V)|&\ge2,
\\
\frac{S_+(I_W\setminus I_V)}
{\operatorname{ExStep}_D(W\mid V)}
&\ge
2^{|\operatorname{ExComp}(W\mid V)|}-1
+
\left\lfloor
\frac{2^{|\operatorname{ExComp}(W\mid V)|}-2}
{|\operatorname{ExResGrp}_D(W\mid V)|-1}
\right\rfloor.
\end{aligned}
\end{gathered}}
\tag{RWZ-R28.6}
```

**Proof.** A subgroup of order
$|\operatorname{ExResGrp}_D(W\mid V)|$ in $\mathbb Z/D\mathbb Z$ consists
of the residue classes divisible by $\operatorname{ExStep}_D(W\mid V)$,
proving (RWZ-R28.5). Divide the component masses by this step. The
cross-incomparability argument in (RWZ-R27) and the `EIS-R2` assignment
decomposition make the first-lobe components precisely a subfamily of
$\operatorname{SkewComp}(I_W,I_V)$; hence (RWZ-R28.2) makes their
$2^{|\operatorname{ExComp}|}$ subset sums distinct integers between zero and
$S_+(I_W\setminus I_V)/\operatorname{ExStep}_D(W\mid V)$. Zero-freeness
excludes every positive multiple of the subgroup order. Counting the
remaining integers gives exactly the first bound in (RWZ-R28.6). If the
first lobe is nonempty, the residue subgroup has order at least two. The
$\bigl(2^{|\operatorname{ExComp}(W\mid V)|}-1\bigr)$th positive integer not
divisible by $|\operatorname{ExResGrp}_D(W\mid V)|$ is exactly the right
side of the second bound in (RWZ-R28.6). $\square$

**Bound Result.** **Extremal Zero-Free Residue Rigidity.** At the extremal
local zero-free component count underlying (RWZ-R27.9), all component
residues coincide and their common value generates the residue subgroup:

```math
\boxed{
\begin{gathered}
W,V\in\operatorname{CanZero}_{u,z}(D),
\qquad W\ne V,
\qquad
0\notin\operatorname{ExSubMass}_D(W\mid V),
\\
1\le|\operatorname{ExComp}(W\mid V)|
=|\operatorname{ExResGrp}_D(W\mid V)|-1
\\[1mm]
\Longrightarrow
\\[1mm]
[S_+(C)]_D=[S_+(C')]_D
\quad\text{for all }C,C'\in\operatorname{ExComp}(W\mid V),
\\
\left\langle[S_+(C)]_D\right\rangle
=\operatorname{ExResGrp}_D(W\mid V)
\quad\text{for every }C\in\operatorname{ExComp}(W\mid V),
\\
S_+(I_W\setminus I_V)
\ge
|\operatorname{ExComp}(W\mid V)|[S_+(C)]_D
+D\binom{|\operatorname{ExComp}(W\mid V)|}{2}
\quad\text{for every }C\in\operatorname{ExComp}(W\mid V).
\end{gathered}}
\tag{RWZ-R28.7}
```

**Proof.** Order the component residues arbitrarily. Zero-freeness makes the
nonempty partial sums distinct and nonzero; at the displayed length they
therefore exhaust the nonzero subgroup elements. Swap any two adjacent
components. The new partial-sum list again exhausts the same set, while only
the partial sum at the swap changes. It must equal the old value, so the two
adjacent residues are equal. Arbitrary ordering makes every component
residue equal. Their common value must generate the subgroup, since otherwise
no more than its smaller order copies would already give a nonempty zero-sum.
By (RWZ-R28.2), the positive integer component masses are distinct, and the
first conclusion of (RWZ-R28.7) puts all of them in the same residue class
modulo $D$. If their common least residue is $[S_+(C)]_D$, their increasing
order is bounded below by that residue plus the successive multiples
$0,D,\ldots,(|\operatorname{ExComp}(W\mid V)|-1)D$. Summation proves the
final inequality in (RWZ-R28.7).
$\square$

**Discussion.** Integer dissociation is an independent integer-separation
property and supplies an exponential mass cost for every skew-component
family; it does not imply modular zero-sum-freeness. The zero-free compression
(RWZ-R28.6) can sharpen the coarse
$D-1$ component bound when a one-sided lobe mass is controlled. It still
does not force a second zero ideal or a modular zero-sum: superincreasing
positive masses remain compatible with integer dissociation. No row or MCC
conclusion follows.

## RWZ-R29. Mechanical Entrance Localization

**Status: `RWZ-R29a`--`RWZ-R29d` are proved in the positive coprime common
context under their stated supplied-containment hypotheses. They localize a
supplied containment but do not exclude it.**

The generator pairs $(a_i,b_i)$ below are the Frobenius coordinates already
fixed in `RWZ-R6`: the corresponding minimal generator is
$c_i=\Phi(a_i,b_i)=uz-a_i u-b_i z\in P_{u,z}$. Put

```math
\varepsilon_{n,u}:=n-u\lambda_3,
\qquad
\Lambda_{n,u}:=2^{\varepsilon_{n,u}}=\frac{2^n}{3^u}.
\tag{RWZ-R29.1}
```

For the mechanical bridge, set

```math
j_t:=t+\left\lfloor\frac{tz}{u}\right\rfloor
=\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad 0\le t<u,
\tag{RWZ-R29.2}
```

and define

```math
\begin{aligned}
\rho_{\mathrm{mech}}
&:=\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t},\\
R_{\mathrm{mech}}
&:=\frac{\rho_{\mathrm{mech}}}{3^{u-1}},
&
X_{\mathrm{mech}}
&:=\frac{\rho_{\mathrm{mech}}}{D}.
\end{aligned}
\tag{RWZ-R29.3}
```

### RWZ-R29a. Mechanical State Envelope

**Bound Result.**

```math
\boxed{
\begin{aligned}
R_{\mathrm{mech}}
&=\sum_{t=0}^{u-1}
2^{\varepsilon_{n,u}t/u-\{tn/u\}}
<\frac{\Lambda_{n,u}}{2(1-2^{-1/u})},\\
X_{\mathrm{mech}}
&=\frac{R_{\mathrm{mech}}}{3(\Lambda_{n,u}-1)}
<\frac{\Lambda_{n,u}}
{6(\Lambda_{n,u}-1)(1-2^{-1/u})}.
\end{aligned}}
\tag{RWZ-R29a.1}
```

Every decoded positive full-$D$ zero ideal has state

```math
\boxed{0<x=\frac{\rho(w(L))}{D}\le X_{\mathrm{mech}}.}
\tag{RWZ-R29a.2}
```

**Proof.** Since $\gcd(n,u)=1$, the integers
$u\{tn/u\}$ permute $0,\ldots,u-1$. Also
$2^{\varepsilon_{n,u}t/u}<\Lambda_{n,u}$ for $t<u$. Summing the resulting
geometric progression proves the first inequality. The identity
$D=3^u(\Lambda_{n,u}-1)$ proves the second. Finally `EIS-R6` gives
$\rho(w(L))=\rho_{\mathrm{mech}}-4S_+(I(L))$; positivity gives
(RWZ-R29a.2). $\square$

### RWZ-R29b. Rank-Free Edge Localization

Let $I_V=I_W\setminus F$, where $I_W,I_V$ are distinct decoded positive
full-$D$ zero ideals, $F$ is nonempty and proper, and
$S_+(F)=mD$. Use the exact actual-filter normalization from `RWZ-R7` and
`RWZ-R23`,

```math
m=\mu2^{\ell-2}3^r,
\qquad
\mu\in2\mathbb Z+1,
\qquad
\ell=j_{t_1}.
\tag{RWZ-R29b.1}
```

**Bound Result.**

```math
\boxed{
x_V-x_W=4m=\mu2^\ell3^r<X_{\mathrm{mech}},
\qquad
\ell+\lambda_3r<\log_2X_{\mathrm{mech}},
\qquad
t_1\le\ell.}
\tag{RWZ-R29b.2}
```

**Proof.** The positive-mass identity gives
$\rho(V)-\rho(W)=4S_+(F)=4mD$. Divide by $D$, apply
(RWZ-R29a.2) to $x_V$, and use $x_W>0$. The normalization
(RWZ-R29b.1) gives the logarithmic inequality, while
$\ell=j_{t_1}=t_1+\mathfrak p_{t_1}(L)\ge t_1$. $\square$

### RWZ-R29c. Exact First-Cap Bound

**Bound Result.** Under the same hypotheses,

```math
\boxed{
a_1<1+\log_2R_{\mathrm{mech}}+(\lambda_3-1)t_1.}
\tag{RWZ-R29c.1}
```

**Proof.** Put $L_1:=\operatorname{len}_1$ and
$\delta_1:=a_1-\mathfrak p_{t_1}(L)$. The exact primitive block in
`RWZ-R23.1` has $0\le\operatorname{inc}_{1,v}<\delta_1$, hence

```math
\mathcal P_1
\ge2^{\delta_1-1}(3^{L_1}-2^{L_1})
\ge2^{\delta_1-1}3^{L_1-1}.
\tag{RWZ-R29c.2}
```

The first wrap span is $t_1+r+L_1$, its initial quotient is $\mu$, and
`RWZ-R25.8` gives
$\operatorname{gain}^{\mathrm{wrap}}_1\le\Lambda_{n,u}-1$. Therefore

```math
2^{\delta_1-1}
\le3^{t_1+r+1}\mu(\Lambda_{n,u}-1).
\tag{RWZ-R29c.3}
```

Apply (RWZ-R29b.2) and
$(\Lambda_{n,u}-1)X_{\mathrm{mech}}=R_{\mathrm{mech}}/3$ to obtain

```math
2^{\delta_1-1}
<R_{\mathrm{mech}}\frac{3^{t_1}}{2^\ell}.
\tag{RWZ-R29c.4}
```

Now $\ell=t_1+\mathfrak p_{t_1}(L)$ and
$a_1=\delta_1+\mathfrak p_{t_1}(L)$, which gives
(RWZ-R29c.1). $\square$

### RWZ-R29d. Displayed-Row Entrance Certificate

**Bound Result.** On

```math
(n,u,z)=
(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),
\tag{RWZ-R29d.1}
```

directed interval arithmetic certifies

```math
\log_2R_{\mathrm{mech}}<36.530,
\qquad
\log_2X_{\mathrm{mech}}<74.963.
\tag{RWZ-R29d.2}
```

Every supplied containment in the `RWZ-R29b` domain consequently satisfies

```math
\boxed{
\operatorname{lcp}(W,V)=\ell\le74,
\qquad
r\le46,
\qquad
t_1\le74,
\qquad
a_1\le80,
\qquad
\delta_1\le80.}
\tag{RWZ-R29d.3}
```

**Proof.** Equation (RWZ-R29b.2) gives $\ell,t_1\le74$. Since $\mu$ is
odd and $m\in\mathbb Z$, (RWZ-R29b.1) gives $\ell\ge2$, whence $r\le46$.
The `OAC-R18` prefix identity gives
$\operatorname{lcp}(W,V)=2+\nu_2(m)=\ell$. Finally
(RWZ-R29c.1) has right side below $80.817$, so $a_1\le80$; and
$\delta_1\le a_1$. $\square$

**Compute Support.** The directed-MPFR certificate is implemented by
`mechanical_envelope_certificate` in `tools/verify_rwz_bounds.py` and checked
by `tests/test_verify_rwz_bounds.py`.

## RWZ-R30. Mechanical Rank Amplification And Contact-State Normal Form

**Status: Proved for a supplied nonempty proper full-$D$ neutral upper-filter
deletion whose parent and child are decoded positive legal profiles in the
determinant-one strict-upper-record `XRS-R12`/`CCA-R9` domain. The numerical
rank floor is specialized to the displayed row. No verified-basin bound is
used.**

Retain `RWZ-R23`--`RWZ-R26` and `RWZ-R29`, write $x_t$ and $y_t$ for the
parent and child odd-phase states, and put

```math
X:=X_{\mathrm{mech}},
\qquad
\alpha:=\frac zu,
\qquad
C_X:=\left\lceil\log_2(2X+1)\right\rceil.
\tag{RWZ-R30.1}
```

The decoded child independently satisfies

```math
\boxed{
2^{L'_t}y_{\min}\le y_t<2^{L'_t+1}y_{\min},
\qquad
0<y_{\min}\le X.}
\tag{RWZ-R30.2}
```

Indeed, `XRS-R12` applies to every legal profile on the determinant-one
Farey child row, its integral clause applies to the decoded child, and
`CCA-R9` identifies that child's canonical root with $y_{\min}$.
Equation (RWZ-R29a.2) supplies the final inequality.

### RWZ-R30a. Mechanical Cap-Run Bound

**Bound Result.** For every occupied cap interval,

```math
\boxed{
\operatorname{len}_i
\le U_{t_i}-a_i+C_X
\le\alpha t_i+C_X.}
\tag{RWZ-R30a.1}
```

On the displayed row, $C_X\le76$, $a_i\ge1$, and $z/u<3/5$, so

```math
\boxed{
\operatorname{len}_i
\le U_{t_i}-a_i+76
\le U_{t_i}+75
<\frac35t_i+75.}
\tag{RWZ-R30a.2}
```

**Proof.** On $t_i\le t\le q_i$, the actual child cap has
$\mathfrak p_t(L')=a_i$ and $j'_t=t+a_i$. Hence
$R_i:=\operatorname{len}_i-1$ consecutive child transitions have exponent
one, and iteration gives

```math
2^{R_i}(y_{t_i+R_i}+1)=3^{R_i}(y_{t_i}+1),
\qquad
y_{t_i}\equiv-1\pmod{2^{R_i}},
\qquad
y_{t_i}\ge2^{R_i}-1.
\tag{RWZ-R30a.3}
```

At first contact $L'_{t_i}=U_{t_i}-a_i$. Equation (RWZ-R30.2) gives
$y_{t_i}<2^{U_{t_i}-a_i+1}X$. The definition of $C_X$ makes
$R_i\ge U_{t_i}-a_i+C_X$ incompatible with these two inequalities.
Thus $R_i\le U_{t_i}-a_i+C_X-1$, proving (RWZ-R30a.1).
The displayed bounds follow from (RWZ-R29d.2). $\square$

### RWZ-R30b. Rank-Free Contact Propagation

**Bound Result.** Every internal contact $1\le i<k$ satisfies

```math
\boxed{
t_{i+1}
<\lambda_3\bigl(t_i+\operatorname{len}_i\bigr)
+\log_2X+\varepsilon_{n,u}.}
\tag{RWZ-R30b.1}
```

On the displayed row,

```math
\boxed{
t_{i+1}<\frac{64}{25}t_i+196.}
\tag{RWZ-R30b.2}
```

**Proof.** Apply (RWZ-R25.18) at cut $i+1$ and use

```math
\operatorname{tail}_i
=u-r-(t_i+\operatorname{len}_i),
\qquad
\operatorname{disp}_{i+1}
=t_{i+1}+\mathfrak p_{t_{i+1}}(L)-\ell.
```

After taking base-two logarithms and using
$n=\lambda_3u+\varepsilon_{n,u}$,

```math
t_{i+1}+\mathfrak p_{t_{i+1}}(L)
<\lambda_3(t_i+\operatorname{len}_i)
+\ell+\lambda_3r+\log_2\mu+\varepsilon_{n,u}.
```

Equation (RWZ-R29b.2) makes the last three edge terms smaller than
$\log_2X$; dropping the nonnegative parent prefix proves (RWZ-R30b.1).
For the displayed row, use (RWZ-R30a.2), $\lambda_3<8/5$,
$\varepsilon_{n,u}<1$, and $\log_2X<74.963$. $\square$

### RWZ-R30c. Displayed-Row Generator-Rank Floor

**Bound Result.** Every supplied containment in the displayed-row domain of
`RWZ-R30` satisfies

```math
\boxed{k\ge23.}
\tag{RWZ-R30c.1}
```

**Proof.** Define the exact integer majorant

```math
T_1:=74,
\qquad
T_{i+1}:=
\left\lceil\frac{64}{25}T_i+196\right\rceil-1.
\tag{RWZ-R30c.2}
```

Equations (RWZ-R29d.3) and (RWZ-R30b.2) give $t_i\le T_i$.
Exact rational iteration gives

```math
T_{22}=74{,}580{,}727{,}484.
\tag{RWZ-R30c.3}
```

At the final cap,
$r=u-1-q_k$ and $q_k=t_k+\operatorname{len}_k-1$, so
$u=t_k+\operatorname{len}_k+r$. Equations (RWZ-R30a.2) and
(RWZ-R29d.3) therefore give

```math
u<\frac85t_k+121,
\qquad
t_k>\frac58(u-121)=85{,}955{,}028{,}244.375.
\tag{RWZ-R30c.4}
```

Thus $t_k\ge85{,}955{,}028{,}245$. If $k\le22$, monotonicity of
(RWZ-R30c.2) instead gives $t_k\le T_{22}$, a contradiction. $\square$

**Compute Support.** The exact recurrence, terminal integer floor, and
$11{,}374{,}300{,}761$ contradiction margin are certified by
`mechanical_rank_floor_certificate` in
[`tools/verify_rwz_bounds.py`](../../../../../../tools/verify_rwz_bounds.py) and its
focused test.

### RWZ-R30d. Growing-Family Fixed-Rank Exclusion

**Bound Result.** On any row satisfying the `RWZ-R30` hypotheses, put

```math
A:=\lambda_3(1+\alpha),
\qquad
B:=\lambda_3C_X+\log_2X+\varepsilon_{n,u},
\qquad
H:=\log_2X+\frac{B}{A-1}.
\tag{RWZ-R30d.1}
```

If

```math
M:=\frac{u-C_X-(\log_2X)/\lambda_3}{1+\alpha}>0,
```

then

```math
\boxed{
M<t_k<A^{k-1}H,
\qquad
A^{k-1}>\frac MH.}
\tag{RWZ-R30d.2}
```

Consequently, along determinant-one strict-upper-record row families in this
decoded-containment domain,

```math
\boxed{
\log_2X_{\mathrm{mech}}=o(u)
\Longrightarrow
k\longrightarrow\infty.}
\tag{RWZ-R30d.3}
```

If additionally $\log_2X_{\mathrm{mech}}=O(\log u)$, then

```math
\boxed{
k\ge
\frac{\log(u/\log u)-O(1)}{\log(\lambda_3^2)}.}
\tag{RWZ-R30d.4}
```

Here the logarithm base in the ratio is immaterial.

**Proof.** Equations (RWZ-R30a.1) and (RWZ-R30b.1) give
$t_{i+1}<At_i+B$, while (RWZ-R29b.2) gives $t_1<\log_2X$.
Iteration proves the upper inequality in (RWZ-R30d.2). The final-cap identity,
(RWZ-R30a.1), and $r<(\log_2X)/\lambda_3$ give the lower inequality.
On strict upper-record rows,
$\alpha=\lambda_3-1+\varepsilon_{n,u}/u$ with
$0<\varepsilon_{n,u}<1$, so $A\to\lambda_3^2$ and the two asymptotic
conclusions follow. $\square$

### RWZ-R30e. Contact-State Realization Of The Wrap Chain

For $Q_i:=\operatorname{quo}^{\mathrm{wrap}}_i$, define

```math
s_i:=
\begin{cases}
r+t_1,&i=1,\\
\operatorname{sep}_{i-1,i},&2\le i\le k.
\end{cases}
\tag{RWZ-R30e.1}
```

Then every cap contact obeys

```math
\boxed{
2^{\delta_i}y_{t_i}-x_{t_i}=3^{s_i}Q_i,
\qquad
x_{t_i}\equiv2^{\delta_i}y_{t_i}\pmod{3^{s_i}},
\qquad
3^{s_i}Q_i<2^{L_{t_i}+1}X.}
\tag{RWZ-R30e.2}
```

**Proof.** For one positions $j_t$ and $j'_t$, respectively,

```math
2^{j_t}x_t
=3^tx_0+\sum_{v=0}^{t-1}2^{j_v}3^{t-1-v},
```

and likewise for the child. Subtract, use $y_0-x_0=4m$, replace the prefix
filter mass by the global mass minus the suffix mass, and apply
(RWZ-R25.2). Division by $2^{j_{t_i}}$ gives (RWZ-R30e.2), because the
remaining ternary exponent is $r+t_1$ for $i=1$ and
$t_i-q_{i-1}-1=\operatorname{sep}_{i-1,i}$ for $i\ge2$.
Finally $L'_{t_i}=L_{t_i}-\delta_i$ and (RWZ-R30.2) give the strict bound.
$\square$

### RWZ-R30f. Exact Affine-Growth-With-Slack Form

On the displayed row define

```math
\begin{aligned}
\operatorname{slack}^{\mathrm{run}}_i
&:=U_{t_i}-a_i+76-\operatorname{len}_i\in\mathbb Z_{\ge0},\\
E&:=\ell+\lambda_3r+\log_2\mu<\log_2X,\\
\operatorname{rel}^{\mathrm{suf}}_{i+1}
&:=\frac{\operatorname{mass}^{\mathrm{suf}}_{i+1}}
{3^{\operatorname{tail}_i}Q_{i+1}}>0,\\
A&:=\lambda_3(1+z/u),
\qquad
C:=76\lambda_3+E+\varepsilon_{n,u}.
\end{aligned}
\tag{RWZ-R30f.1}
```

For $1\le i<k$, put

```math
\begin{aligned}
\mathcal S_i^{\mathrm{cont}}
:={}&\lambda_3\left(
a_i+\left\{\frac{t_i z}{u}\right\}
+\operatorname{slack}^{\mathrm{run}}_i
\right)
+\mathfrak p_{t_{i+1}}(L)\\
&+\log_2Q_{i+1}
+\log_2\left(1+\operatorname{rel}^{\mathrm{suf}}_{i+1}\right)>0.
\end{aligned}
\tag{RWZ-R30f.2}
```

Then the exact internal and terminal equations are

```math
\boxed{
t_{i+1}=At_i+C-\mathcal S_i^{\mathrm{cont}},
\qquad
u=(1+z/u)t_k+76+r
-\left(
a_k+\left\{\frac{t_kz}{u}\right\}
+\operatorname{slack}^{\mathrm{run}}_k
\right).}
\tag{RWZ-R30f.3}
```

Hence

```math
\boxed{
t_k=A^{k-1}t_1
+C\frac{A^{k-1}-1}{A-1}
-\sum_{i=1}^{k-1}A^{k-1-i}\mathcal S_i^{\mathrm{cont}}.}
\tag{RWZ-R30f.4}
```

**Proof.** Substitute
$\operatorname{sep}_{i,i+1}=t_{i+1}-t_i-\operatorname{len}_i$
into (RWZ-R25.17), then solve for $t_{i+1}$. Next use
$U_{t_i}=(z/u)t_i-\{t_i z/u\}$ and the definition of the run slack.
The same substitution in $u=t_k+\operatorname{len}_k+r$ gives the terminal
equation, and iteration gives (RWZ-R30f.4). $\square$

**Discussion.** Result `RWZ-R30` is stronger than the state-free
one-through-three-generator exclusions only in its decoded strict-record
domain. It converts every surviving containment into a rank-at-least-$23$
contact-state system and, along the stated growing families, into a
scale-growing-rank system. It does not prove incompatibility of the weighted
slack in (RWZ-R30f.4) with the terminal equation.

## RWZ-R31. Mechanical Edit-Span Dispersion

**Status: Proved for every positive coprime row through the localized-factor
bound; the absolute dispersion and bridge-family exclusions are proved on the
displayed row. The family transfer is proved conditional on its stated
maximal-factor premise. No full-row exclusion is claimed.**

Put

```math
m_t:=\left\lfloor\frac{tn}{u}\right\rfloor
\qquad(0\le t<u),
```

and let $w_{\mathrm{mech}}:=w(0)$ be the mechanical word whose one-positions
are $m_0,\ldots,m_{u-1}$. For $W\in\{0,1\}^n$, define

```math
\operatorname{Edit}_{\mathrm{mech}}(W)
:=
\{i\in\mathbb Z/n\mathbb Z:
W_i\ne(w_{\mathrm{mech}})_i\},
```

```math
\operatorname{EditSpan}_{\mathrm{mech}}(W)
:=
\min\left\{
|J|:
J\subseteq\mathbb Z/n\mathbb Z\text{ is a cyclic interval},
\operatorname{Edit}_{\mathrm{mech}}(W)\subseteq J
\right\},
\qquad
\operatorname{EditSpan}_{\mathrm{mech}}(w_{\mathrm{mech}}):=0.
\tag{RWZ-R31.1}
```

### RWZ-R31a. Exact Mechanical Cyclic Factor Complexity

**Bound Result.** For every $1\le\ell<n$,

```math
\boxed{
p_{w_{\mathrm{mech}}}^{\mathrm{cyc}}(\ell)=\ell+1.}
\tag{RWZ-R31.2}
```

**Proof.** The number of mechanical one-positions in $[0,i)$ is
$\lceil iu/n\rceil$, so

```math
(w_{\mathrm{mech}})_i
=
\left\lceil\frac{(i+1)u}{n}\right\rceil
-
\left\lceil\frac{iu}{n}\right\rceil.
```

For a cyclic factor starting at $s$, set
$C_s(h):=\sum_{q=0}^{h-1}(w_{\mathrm{mech}})_{s+q}$ and
$k_s:=[su-1]_n$. Then

```math
C_s(h)=\left\lfloor\frac{k_s+hu}{n}\right\rfloor
\qquad(0\le h\le\ell).
```

The $k_s$ run through every residue modulo $n$. For $1\le h\le\ell<n$,
write $hu=q_hn+r_h$ with $1\le r_h<n$. As a function of
$k\in\{0,\ldots,n-1\}$,

```math
\left\lfloor\frac{k+hu}{n}\right\rfloor
=q_h+\mathbf1_{\{k\ge n-r_h\}}.
```

Coprimality makes the $\ell$ thresholds $n-r_h$ distinct. They divide the
$n$ values of $k$ into exactly $\ell+1$ nonempty classes, and successive
differences of $(C_s(h))_{h=0}^{\ell}$ recover the complete factor. Hence
exactly $\ell+1$ factors occur. $\square$

### RWZ-R31b. Localized-Edit Factor Bound

**Bound Result.** Let
$s:=\operatorname{EditSpan}_{\mathrm{mech}}(W)$ and $1\le\ell<n$.
Then

```math
\boxed{
\begin{aligned}
s=0
&\Longrightarrow
p_W^{\mathrm{cyc}}(\ell)=\ell+1,\\
s\ge1,\quad s+\ell-1\le n
&\Longrightarrow
p_W^{\mathrm{cyc}}(\ell)\le s+2\ell.
\end{aligned}}
\tag{RWZ-R31.3}
```

In particular, in the second branch,
$s+2\ell<n$ implies $p_W^{\mathrm{cyc}}(\ell)<n$.

**Proof.** The first branch is (RWZ-R31.2). In the second, choose a cyclic
interval $J$ of size $s$ containing every edit. An $\ell$-window can differ
from the mechanical window at the same start only when it meets $J$. Those
starts lie in $J-\{0,\ldots,\ell-1\}$, a cyclic interval of size at most
$s+\ell-1$. Every other factor is among the $\ell+1$ mechanical factors.
Adding the two bounds proves (RWZ-R31.3). $\square$

### RWZ-R31c. Displayed-Row Absolute Dispersion

**Bound Result.** On the displayed row, put

```math
\begin{gathered}
(n,u,z)
=(217{,}976{,}794{,}617,
137{,}528{,}045{,}312,
80{,}448{,}749{,}305),\\
\ell_0:=z+24=80{,}448{,}749{,}329,
\qquad
s_{\mathrm{abs}}
:=n-2\ell_0
=u-z-48
=57{,}079{,}295{,}959.
\end{gathered}
\tag{RWZ-R31.4}
```

Then every length-$n$, weight-$u$ affine-identity word satisfies

```math
\boxed{
\begin{gathered}
W\in\{0,1\}^n,
\qquad |W|_1=u,
\qquad T_W=\operatorname{id}\pmod D
\\[1mm]
\Longrightarrow
\qquad
\operatorname{EditSpan}_{\mathrm{mech}}(W)
\ge s_{\mathrm{abs}}
=57{,}079{,}295{,}959.
\end{gathered}}
\tag{RWZ-R31.5}
```

**Proof.** `RWZ-R20.4` gives
$p_W^{\mathrm{cyc}}(\ell_0)=n$. If the edit span is zero, (RWZ-R31.2)
instead gives $p_W^{\mathrm{cyc}}(\ell_0)=\ell_0+1<n$. If
$1\le s<s_{\mathrm{abs}}$, then $s+\ell_0-1<n$ and (RWZ-R31.3) gives

```math
p_W^{\mathrm{cyc}}(\ell_0)
\le s+2\ell_0<n.
```

Both cases contradict `RWZ-R20.4`; hence (RWZ-R31.5) follows. $\square$

### RWZ-R31d. Proper-Loss Bridge-Band Exclusion

For a nonzero legal bridge $L$, define

```math
\operatorname{DispBand}_{\mathrm{mech}}(L)
:=
\max_{L_t>0}m_t
-
\min_{L_t>0}(m_t-L_t)
+1.
\tag{RWZ-R31.6}
```

**Bound Result.** Every legal bridge has one-positions

```math
\boxed{
p_t
=t+\sum_{q<t}(a_q+L_q-L_{q+1})
=m_t-L_t,}
\tag{RWZ-R31.7}
```

and therefore

```math
\boxed{
\operatorname{EditSpan}_{\mathrm{mech}}(w(L))
\le\operatorname{DispBand}_{\mathrm{mech}}(L).}
\tag{RWZ-R31.8}
```

On the displayed row,

```math
\boxed{
\begin{gathered}
L\in\mathcal L_{u,z}\setminus\{0\},
\qquad D\mid\rho(w(L))
\\[1mm]
\Longrightarrow
\qquad
\operatorname{DispBand}_{\mathrm{mech}}(L)
\ge57{,}079{,}295{,}959.
\end{gathered}}
\tag{RWZ-R31.9}
```

The statistic is genuinely noninjective on this row. For every
$p\in\{1,\ldots,u-1\}$ with $a_{p-1}=1$, the singleton bridge $e_p$ is
legal and

```math
\boxed{
\operatorname{DispBand}_{\mathrm{mech}}(e_p)=2.}
\tag{RWZ-R31.10}
```

There are $z-1>1$ such singleton bridges.

**Proof.** Since $L_0=0$, telescoping the gap definition proves
(RWZ-R31.7). Every changed bit belongs to the ordinary physical interval
from the least displaced position $m_t-L_t$ to the greatest replaced
mechanical position $m_t$, proving (RWZ-R31.8). On the fixed length/weight
signature, $D\mid\rho(w(L))$ makes $T_{w(L)}$ an affine identity; combine
(RWZ-R31.5) and (RWZ-R31.8) to obtain (RWZ-R31.9). If $L=e_p$ and
$a_{p-1}=1$, legality is immediate and the only moved mechanical one shifts
from $m_p$ to $m_p-1$, proving (RWZ-R31.10). Finally,
$\sum_{t=0}^{u-1}a_t=z$ and $a_{u-1}=1$, so $z-1$ indices occur. $\square$

### RWZ-R31e. Conditional Family Transfer

**Status: Proved conditional.** Let $\mathscr R$ be a family of positive
coprime rows. Suppose every row admits $1\le\ell_\star<n/2$ such that every
length-$n$, weight-$u$ word obeys

```math
D\mid\rho(W)
\Longrightarrow
p_W^{\mathrm{cyc}}(\ell_\star)=n.
\tag{RWZ-R31.11}
```

**Bound Result.** Then

```math
\boxed{
D\mid\rho(W)
\Longrightarrow
\operatorname{EditSpan}_{\mathrm{mech}}(W)
\ge n-2\ell_\star.}
\tag{RWZ-R31.12}
```

Consequently, every subfamily with an independently proved upper bound
$\operatorname{EditSpan}_{\mathrm{mech}}(W)<n-2\ell_\star$ is zero-free.

**Proof.** Apply the two cases of (RWZ-R31.3) exactly as in the proof of
(RWZ-R31.5), replacing $\ell_0$ by $\ell_\star$. $\square$

**Discussion.** This is a single-band localization theorem. If the edit set
is covered by $c$ cyclic intervals of total size $s$, the same union bound
gives only

```math
p_W^{\mathrm{cyc}}(\ell)
\le\ell+1+s+c(\ell-1).
```

For $c=2$, $s\ge2$, and $\ell=\ell_0$, the right side already exceeds $n$.
Neither (RWZ-R31.5) nor (RWZ-R31.9) controls the globally dispersed
population or excludes the displayed row.

## RWZ-R32. Mechanical Absolute-Phase Path Classification

**Status: Proved on every positive coprime row. The theorem classifies the
mechanical factor fibers in rooted physical phase; it does not classify the
factors of an arbitrary edited word.**

For $1\le\ell<n$, put

```math
\operatorname{Shift}_{\mathrm{mech}}(n,u)
:=[u^{-1}]_n\in\{1,\ldots,n-1\},
\tag{RWZ-R32.1}
```

```math
\mathcal B_\ell^{\mathrm{mech}}
:=\{n-\ell,n-\ell+1,\ldots,n-1,0\}
\subseteq\mathbb Z/n\mathbb Z,
\qquad
|\mathcal B_\ell^{\mathrm{mech}}|=\ell+1.
\tag{RWZ-R32.2}
```

Let $\mathcal G_\ell^{\mathrm{mech}}$ be the undirected graph on
$\mathbb Z/n\mathbb Z$ having the edge

```math
\left\{s,
s+\operatorname{Shift}_{\mathrm{mech}}(n,u)\right\}
```

exactly when $s\notin\mathcal B_\ell^{\mathrm{mech}}$.

### RWZ-R32a. Boundary-Swap Law

Put $d:=\operatorname{Shift}_{\mathrm{mech}}(n,u)$. Then

```math
\boxed{
(w_{\mathrm{mech}})_{i+d}
=(w_{\mathrm{mech}})_i
\iff
i\notin\{0,n-1\},}
\tag{RWZ-R32.3}
```

while

```math
(w_{\mathrm{mech}})_0=1,
\quad
(w_{\mathrm{mech}})_d=0,
\quad
(w_{\mathrm{mech}})_{n-1}=0,
\quad
(w_{\mathrm{mech}})_{n-1+d}=1.
\tag{RWZ-R32.4}
```

Consequently, for every $s\in\mathbb Z/n\mathbb Z$,

```math
\boxed{
\operatorname{Cyc}_\ell(w_{\mathrm{mech}};s)
=
\operatorname{Cyc}_\ell
\left(w_{\mathrm{mech}};
s+\operatorname{Shift}_{\mathrm{mech}}(n,u)\right)
\iff
s\notin\mathcal B_\ell^{\mathrm{mech}}.}
\tag{RWZ-R32.5}
```

### RWZ-R32b. Exact Factor Fibers

**Bound Result.**

The graph $\mathcal G_\ell^{\mathrm{mech}}$ has exactly $\ell+1$ path
components, and

```math
\boxed{
\operatorname{Cyc}_\ell(w_{\mathrm{mech}};s)
=\operatorname{Cyc}_\ell(w_{\mathrm{mech}};t)
\iff
s,t\text{ belong to the same component of }
\mathcal G_\ell^{\mathrm{mech}}.}
\tag{RWZ-R32.6}
```

**Proof.** For $r_i:=[iu]_n$, the ceiling formula in `RWZ-R31a` gives

```math
(w_{\mathrm{mech}})_i=1
\iff
r_i=0\ \text{or}\ r_i>z.
```

Since $du\equiv1\pmod n$, $r_{i+d}=[r_i+1]_n$. The displayed indicator
changes only at $r_i=0$ and $r_i=z$, which coprimality identifies with
$i=0$ and $i=n-1$. This proves (RWZ-R32.3)--(RWZ-R32.4). Comparing the two
length-$\ell$ factors coordinatewise now shows that they differ exactly when
the first window meets $\{0,n-1\}$; its possible starts are precisely
$\mathcal B_\ell^{\mathrm{mech}}$, proving (RWZ-R32.5).

The full $d$-edge graph is one $n$-cycle. Deleting the $\ell+1$ edges with
origins in $\mathcal B_\ell^{\mathrm{mech}}$ leaves $\ell+1$ paths, and
(RWZ-R32.5) makes the factor map constant on each path. `RWZ-R31.2` gives
exactly $\ell+1$ factor values, so distinct paths carry distinct values.
This proves (RWZ-R32.6). $\square$

### RWZ-R32c. Cardinal Sharpness Boundary

**Status: Proved negative for phase-blind factor-cardinality strengthening.**

**Bound Result.** Every component of
$\mathcal G_\ell^{\mathrm{mech}}$ contains exactly one vertex of
$\mathcal B_\ell^{\mathrm{mech}}$. Hence

```math
\boxed{
\mathcal B_\ell^{\mathrm{mech}}
\text{ is a contiguous transversal of all }\ell+1
\text{ mechanical factor fibers}.}
\tag{RWZ-R32.7}
```

In particular, the bound $|\operatorname{Clean}_\ell(W)|\le\ell+1$ is
sharp at the abstract start-set level, and a clean interval of length
$\ell+1$ need not create a mechanical factor collision.

**Proof.** In the full inverse-shift cycle, a component created by deleting
the outgoing edges at $\mathcal B_\ell^{\mathrm{mech}}$ ends at exactly one
deleted-edge origin. Thus each component contains exactly one member of that
set, proving (RWZ-R32.7). $\square$

**Discussion.** The deleted-edge interval is anchored at the canonical
physical root. Translating an edit pattern generally changes the graph
components it shadows; (RWZ-R32.6) is therefore an absolute-phase theorem,
not a support-size or translation-invariant statistic. `RWZ-R32c` also shows
that factor-cardinality counting alone cannot strengthen the pathwise theorem;
absolute placement or an additional legal or genealogical restriction is
essential. It does not assert that every abstract partial transversal is
realized by a legal bridge.

## RWZ-R33. Displayed-Row Mechanical Path Spectrum

**Status: Proved by exact Euclidean arithmetic on the displayed
first-surviving strict upper-record row.**

On that row, retain $\ell_0$ from (RWZ-R31.4) and put

```math
d:=\operatorname{Shift}_{\mathrm{mech}}(n,u)
=114{,}208{,}327{,}604,
\qquad
L_0:=\ell_0+1=80{,}448{,}749{,}330.
\tag{RWZ-R33.1}
```

The inverse is certified by

```math
137{,}528{,}045{,}312d
-217{,}976{,}794{,}617\cdot72{,}057{,}431{,}991
=1.
\tag{RWZ-R33.2}
```

**Bound Result.** The components of
$\mathcal G_{\ell_0}^{\mathrm{mech}}$ have only the following sizes and
counts:

```math
\boxed{
\begin{array}{c|r}
\text{component size}&\text{number of components}\\ \hline
2&70{,}008{,}888{,}739\\
7& 7{,}999{,}864{,}090\\
9& 2{,}439{,}996{,}501.
\end{array}}
\tag{RWZ-R33.3}
```

Thus any subset of physical starts meeting all but at most one vertex of
every component has respective minimum occupancies $1$, $6$, and $8$ and
total cardinality at least

```math
\boxed{
70{,}008{,}888{,}739
+6\cdot7{,}999{,}864{,}090
+8\cdot2{,}439{,}996{,}501
=u-25
=137{,}528{,}045{,}287.}
\tag{RWZ-R33.4}
```

**Proof.** Translate $\mathcal B_{\ell_0}^{\mathrm{mech}}$ to
$B=\{0,\ldots,L_0-1\}$ and let $\tau(x)$ be its first return time under
addition by $d$. Put

```math
q:=2d-n=10{,}439{,}860{,}591,
\qquad
A:=n-d-3q=72{,}448{,}885{,}240.
\tag{RWZ-R33.5}
```

Direct reduction of $x+rd$ modulo $n$ gives

```math
\tau(x)=
\begin{cases}
2,&0\le x<L_0-q,\\
9,&L_0-q\le x<A,\\
7,&A\le x<L_0.
\end{cases}
\tag{RWZ-R33.6}
```

Indeed $2d=n+q$; on the last $q$ points, steps $3$ through $6$ remain
outside $B$, step $7$ returns exactly for $x\ge A$, step $8$ remains
outside for the residual interval, and step $9$ returns there. The three
interval cardinalities give (RWZ-R33.3). Writing those counts as
$c_2,c_7,c_9$, they satisfy

```math
c_2+c_7+c_9=L_0,
\qquad
2c_2+7c_7+9c_9=n,
```

 and the minimum occupancies give (RWZ-R33.4). $\square$

## RWZ-R34. Exact Pre-Onset Rank, Multiplier, And Binary-Seam Window

**Status: Proved for every nonempty full-$D$ neutral upper filter in a
coprime legal ideal on the four displayed rows below. No cycle-facing,
decoded-child, state-size, or endpoint-enumeration hypothesis is used.**

Let $J\subsetneq I$ be legal ideals, put $F:=I\setminus J$, and assume

```math
S_+(F)=mD,
\qquad m\in\mathbb Z_{>0}.
\tag{RWZ-R34.1}
```

Let $k$ be the number of irredundant minimal generators of $F$, and retain
$\operatorname{edge}_2(F)$ and $\operatorname{edge}_3(F)$ from `RWZ-R6`.
On the four rows

```math
(n,u,z)\in
\{(24,13,11),(25,13,12),(25,14,11),(26,15,11)\},
\tag{RWZ-R34.2}
```

the exact rank and multiplier possibilities are

```math
\boxed{
\begin{array}{c|c|c|c}
(n,u,z)&\max k&\text{rank range}&\text{possible }m\\ \hline
(24,13,11)&10&4\le k\le7&1\\
&&8\le k\le10&1,2\\ \hline
(25,13,12)&11&4\le k\le7&1\\
&&8\le k\le11&1,2\\ \hline
(25,14,11)&10&4\le k\le6&1\\
&&7\le k\le10&1,2\\ \hline
(26,15,11)&10&4\le k\le6&1\\
&&7\le k\le9&1,2\\
&&k=10&1,2,3
\end{array}}
\tag{RWZ-R34.3}
```

In particular, every such filter has at least four generators and $m\le3$.
Its edge signature is forced by

```math
\boxed{
\begin{array}{c|c}
m&(\operatorname{edge}_2(F),\operatorname{edge}_3(F))\\ \hline
1&(2,0)\\
2&(3,0)\\
3&(2,0)\text{ or }(2,1).
\end{array}}
\tag{RWZ-R34.4}
```

Thus every possible pre-$27$ coherent wrap reaches the bottom one or two
ternary rows; it is not a shallow local filter.

For the exact binary-seam refinement, put

```math
A_2(a,b):=u+a-b-3,
\qquad
\mathcal B_3^{(2)}:=\{(a,b):A_2(a,b)<3\}.
\tag{RWZ-R34.5}
```

Every row in (RWZ-R34.2) satisfies $2/5<z/n<1/2$, and hence

```math
\mathcal B_3^{(2)}=\{c_0,c_1,c_2,d_2\},
\tag{RWZ-R34.6}
```

where

```math
c_0=(1,u-2),\quad
c_1=(1,u-3),\quad
c_2=(1,u-4),\quad
d_2=(2,u-3),
\tag{RWZ-R34.7}
```

with $c_0\prec c_1\prec c_2$, $d_2\prec c_1$, and $c_0,d_2$
incomparable. Write $I_3:=I\cap\mathcal B_3^{(2)}$ and
$J_3:=J\cap\mathcal B_3^{(2)}$. Then the multiplier fixes the seam
transition to the following complete list:

```math
\boxed{
\begin{array}{c|c}
m&J_3\longrightarrow I_3\\ \hline
1&\varnothing\longrightarrow\{c_0,d_2\}\\
2&\{c_0\}\longrightarrow\{c_0,d_2,c_1\}\\
 &\{c_0,d_2\}\longrightarrow\{c_0,d_2,c_1,c_2\}\\
3&\varnothing\longrightarrow\{c_0,d_2,c_1,c_2\}\\
 &\{d_2\}\longrightarrow\{c_0,d_2,c_1\}.
\end{array}}
\tag{RWZ-R34.8}
```

**Proof.** The generator coordinates have strictly increasing $a_i$ and
strictly decreasing $b_i$, with $1\le a_i<z$ and $1\le b_i<u$. Therefore

```math
k\le K_{u,z}:=\min(u-1,z-1).
\tag{RWZ-R34.9}
```

By `RWZ-R7.1`,

```math
m<\frac{k\,2^{n-2}}{D}.
\tag{RWZ-R34.10}
```

Since $m\ge1$, (RWZ-R34.10) gives $k>4D/2^n$. Exact integer evaluation on
(RWZ-R34.2) places $4D/2^n$ strictly between $3$ and $4$, proving $k\ge4$.
For each $4\le k\le K_{u,z}$, the largest allowed integer is

```math
M_{n,u}(k)
:=
\left\lceil\frac{k2^{n-2}}D\right\rceil-1.
\tag{RWZ-R34.11}
```

Evaluation of (RWZ-R34.11) gives exactly (RWZ-R34.3). By definition,
$\operatorname{edge}_2(F)=2+\nu_2(m)$, while `RWZ-R6.4` gives
$3^{\operatorname{edge}_3(F)}\mid m$; (RWZ-R34.4) follows.

At fixed $A_2=A$, the triangle contains exactly
$\lfloor(A+3)z/n\rfloor$ cells. The strip $2/5<z/n<1/2$ therefore has one,
one, and two cells on binary layers $A=0,1,2$, giving
(RWZ-R34.6)--(RWZ-R34.7). The induced poset has exactly the six ideals

```math
\varnothing,
\{c_0\},
\{d_2\},
\{c_0,d_2\},
\{c_0,d_2,c_1\},
\{c_0,d_2,c_1,c_2\}.
\tag{RWZ-R34.12}
```

Modulo $8$, the four cell weights are respectively

```math
(1,6,4,4)\quad(u\text{ odd}),
\qquad
(3,2,4,4)\quad(u\text{ even}),
\tag{RWZ-R34.13}
```

while $D\equiv5\pmod8$ for odd $u$ and $D\equiv7\pmod8$ for even $u$.
All other cells have $A_2\ge3$ and vanish modulo $8$. Checking the nested
pairs in (RWZ-R34.12) against
$S_+(I_3\setminus J_3)\equiv mD\pmod8$ gives the same five transitions in
both parities, namely (RWZ-R34.8). $\square$

**Discussion.** This theorem does not decide whether any listed transition
extends to a full legal pair. It proves that a first comparable collision
before length $27$, if one exists, is already a high-rank, low-multiplier,
edge-spanning obstruction with a pinned low-binary seam. Its absolute common
endpoint remains unconstrained.

**Compute Support.** The exact `ED-1` audit exhausts all $787{,}474$
canonical ideals on the four rows (RWZ-R34.2) and finds every full-$D$
endpoint distinct. Thus none of the necessary types (RWZ-R34.3)--
(RWZ-R34.8) is globally realized on those rows. The independently replayed
certificate and hashes are recorded in
[`2026-08-30-RWZ-ed1-01.md`](../../../../../../working_data/root-word-zero-exclusion/compute-returns/2026-08-30-RWZ-ed1-01.md).

## Open Boundary

These results do not exclude the displayed row's endpoint zero fiber or
decoded neutral containment at generator rank at least $23$. The
displayed-row one-, two-, and three-generator state-free exclusions remain
proved, while `RWZ-R30` excludes every supplied decoded rank from four
through $22$ using the child scaled-state window and mechanical envelope.
The adjacent-rotation identity exactly recognizes the old zero fiber but does
not bound it. The block-separation results force large local run language;
they do not yet upper-bound the conditioned language realized by legal
near-mechanical paths.

`RWZ-R6`--`RWZ-R30` provide the actual row mass, edge divisors, principal
branch, exact two-sided multiplier decoder, primitive two-cap normal form,
the four highest ternary edges of the two-generator branch, and the proper
affine-identity, multiplier-factor, and long-factor translation interfaces.
Long-factor translation rigidity and actual-block head
contraction, followed by the multi-cap terminal no-wrap parity trap, exclude
every nonempty proper full-$D$ neutral upper filter with one, two, or three
irredundant generators whose removal from a decoded full-zero parent yields a
decoded legal child on the displayed row. The exact finite certificates
excluding $r=22$ and $r=21$ remain independent side results but are no longer
required for that branch closure. These results do not recover an iterated
higher-generator cascade in broader neutral translation fibers, exclude a
full-length affine identity word, force a neutral filter to exist, or prove
MCC. The surviving displayed-row frontier is now $k\ge23$;
`RWZ-R29a`--`RWZ-R29d` supply entrance bounds and `RWZ-R30` amplifies them
without excluding the high-rank branch.

The canonical-root firewall further shows that one zero necklace and all its
rotations supply only one legal zero ideal: neutral descent requires a second
zero necklace whose independently canonical root is already ballot-aligned.
Rotation invariance and the cycle lemma do not supply either requirement.
The exchange-component criterion sharpens this interface: among two zero
ideals, descent exists exactly when one one-sided family of Hasse-component
masses has a nonempty zero-sum modulo $D$. The signed equality between the
two full exchange lobes and collision multiplicity alone do not force that
one-sided zero-sum. Integer dissociation now forces every $c$-component skew
family to carry total mass at least $2^c-1$, while the zero-free compression
counts the remaining subgroup-compatible integer slots. These bounds still
need an independent upper bound on an actual exchange-lobe mass.

The wrap-quotient chain removes the formal intermediate-residual obstruction:
every internal cut now carries a positive odd integer in an exact narrow
corridor. Strict upper-record arithmetic determines their complete relative
order from cumulative span slopes, while the state realization and cap-run
amplification exclude ranks through $22$. Their absolute sizes and correlated
weighted slack remain uncontrolled at the surviving high ranks.

`RWZ-R31` excludes affine-identity words whose edits from the mechanical word
fit inside one physical band shorter than $57{,}079{,}295{,}959$ on the
displayed row. `RWZ-R32`--`RWZ-R33` now identify the exact rooted mechanical
factor fibers and their displayed-row $2$--$7$--$9$ path spectrum. The
resulting pathwise cover controls arbitrarily many separated edit bands, but
no theorem forces every cycle-facing legal bridge to violate that cover.

`RWZ-R34` separately gives the exact generic pre-$27$ comparability window:
any neutral upper filter on the four transition rows has rank at least four,
multiplier at most three, one of the edge signatures in (RWZ-R34.4), and one
of the five four-cell seam transitions in (RWZ-R34.8). The exact `ED-1`
certificate now excludes realization of every such type on those four rows,
fixing the first comparability length at $27$ via `EIS-R36`. This finite
exclusion does not extend the local seam classification asymptotically or
identify the canonical zero target.

No IA or EIS direction is selected here. Strategy reconciliation is deferred
to the separately requested post-integration pass.

## Source Map

- Verbatim return:
  [RWZ-return-20260819.txt](../snapshots/RWZ-return-20260819.txt).
- Claim audit and numerical certificate:
  [RWZ-return-audit.md](../archive/audits/RWZ-return-audit.md).
- Truncated-filter repair audit:
  [RWZ-filter-repair-audit.md](../archive/audits/RWZ-filter-repair-audit.md).
- Current exhaustive result audit:
  [RWZ-results-audit-02.md](../archive/audits/RWZ-results-audit-02.md).
- Mechanical rank-amplification return audit:
  [RWZ-rank-return-audit.md](../archive/audits/RWZ-rank-return-audit.md).
- IA 14.1 absolute-phase return and audit:
  [IA14.1-return-20260826.txt](../../../snapshots/IA14.1-return-20260826.txt) and
  [IA14.1-return-audit.md](../../../archive/intake-through-2026-09-09/IA14.1-return-audit.md).
- IA 14.1 phase-graph return and audit:
  [IA14.1-phase-graph-20260826.txt](../../../snapshots/IA14.1-phase-graph-20260826.txt)
  and [IA14.1-phase-graph-audit.md](../../../archive/intake-through-2026-09-09/IA14.1-phase-graph-audit.md).
- Formal derivation:
  [root-word-zero-exclusion-proof.md](../proofs/root-word-zero-exclusion-proof.md).
- Chronology and unpromoted proposals:
  [root-word-zero-exclusion-work.md](../work/root-word-zero-exclusion-work.md).
