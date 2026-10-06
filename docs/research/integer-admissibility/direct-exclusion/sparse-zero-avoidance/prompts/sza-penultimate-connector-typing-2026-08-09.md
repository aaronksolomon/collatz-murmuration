# SZA Penultimate Connector — Coordinate Typing And Exact Defect Task

Date: 2026-08-09

Supply this prompt together with **IA State Packet 12**. The packet is the
canonical background; the exact post-packet imports needed for this task are
stated below. Do not perform computation or numerical search.

## Task

Type and prove, repair, or refute the proposed penultimate all-window
connector. The required output is an exact formula that can be implemented
without choosing an unstated circuit, root set, state normalization, or
amplitude map.

Specifically:

1. identify exactly which object is the **nonintegral penultimate parent
   circuit**;
2. identify its cyclic roots and affine arc sources;
3. identify exactly which coordinate of the APS collision state supplies the
   proposed integer amplitude at each root;
4. derive its proper-window defect as an explicit integral function of the
   terminal/tower or snap residual; and
5. state whether terminality forces every proper-window congruence, positivity,
   both required caps, and nonzero normalized holonomy.

If the proposed connector is false or underdetermined, give the strongest
correct replacement and an exact counterexample-ready compute specification.

## Exact APS Import

Let $K$ be a legal bridge of height $H_K$, with source
$\mathbf v=\mathbf v(K)$, rational repayment
$\boldsymbol\eta=\mathsf A^{-1}\mathbf v$, nearest integer shadow
$\mathbf m$, and residual

```math
\mathbf q=\mathsf A\mathbf m-\mathbf v.
```

Let $\varnothing\ne J\subseteq\{t:K_t=H_K\}$, $0\notin J$, and suppose
$K^+:=K+\mathbf e^J$ is legal. Define

```math
\mathbf c^{\mathrm{col}}:=\mathbf e^J+2\mathbf q.
\tag{P1}
```

APS-R11 proves

```math
K^+\text{ has positive integral repayment}
\iff
\mathbf c^{\mathrm{col}}\in\mathsf A\mathbb Z^u.
\tag{P2}
```

On this exact-collision branch,

```math
\mathbf s^{\mathrm{col}}
:=\mathsf A^{-1}\mathbf c^{\mathrm{col}}
\in\mathbb Z_{
\ge0}^u,
\qquad
s_t^{\mathrm{col}}\equiv e_t^J\pmod2.
\tag{P3}
```

If $\mathbf U$ is the positive integral repayment of $K^+$, the APS-R11
proof gives the exact identity

```math
\boxed{
\mathbf s^{\mathrm{col}}=2\mathbf m-\mathbf U.}
\tag{P4}
```

APS-R13 proves the dense-or-zero dichotomy for
$\mathbf s^{\mathrm{col}}$ and classifies all zero entry/exit walls. It does
not identify a CTF entrance amplitude or proper-window class.

## Exact CTF Import

For any positive-height legal bridge $B$, put

```math
\mathbf y:=\mathsf A^{-1}\mathbf v(B),
\qquad
\mathbf e:=\mathbf1_{\{t:B_t=\operatorname{ht}(B)\}},
```

```math
\mathbf q^{\mathrm{peel}}
:=\frac{\mathbf v(B)-\mathsf A\mathbf e}{2},
\qquad
\mathbf x:=\mathsf A^{-1}\mathbf q^{\mathrm{peel}}
=\frac{\mathbf y-\mathbf e}{2}.
\tag{P5}
```

At a top entrance $t_i$ of $B$, $e_{t_i}=0$ and the rational CTF entrance
amplitude is

```math
x_i=x_{t_i}=\frac{y_{t_i}}2.
\tag{P6}
```

Contraction between consecutive top entrances gives

```math
A_jx_{j+1}-B_jx_j=c_j,
\qquad
\prod_jA_j=2^n,
\qquad
\prod_jB_j=3^u,
\tag{P7}
```

with full rooted source $Q_i$ and rational closed amplitude $Q_i/D$.

## Post-Packet SZA Import

For a rank-$r\ge3$ contracted circuit P7, a proper two-sided window
$(a,b)$ at root $i$ has modulus

```math
M_i(a,b)
=2^{P_i^+(b)}3^{D_i^-(a)}.
```

SZA-R15 proves

```math
\boxed{
x\text{ satisfies the window congruence}
\iff
Dx-Q_i\equiv0\pmod{M_i(a,b)}.}
\tag{P8}
```

All proper-window classes at one root are reductions of this global class.
Their least common multiple is

```math
\mathcal M_i
=2^{n-p_{i-2}-p_{i-1}}3^{u-d_i-d_{i+1}}.
\tag{P9}
```

Writing

```math
r_i=[D^{-1}Q_i]_{\mathcal M_i},
\qquad
h_i^{(0)}=\frac{Dr_i-Q_i}{\mathcal M_i},
```

every common congruence lift is $x_i=r_i+k\mathcal M_i$ and

```math
Dx_i-Q_i
=\mathcal M_i(h_i^{(0)}+Dk).
\tag{P10}
```

SZA-R16 proves a conditional rank bound $r\le6$ only if, at every root, an
integer amplitude and the rational amplitude $Q_i/D$ are both positive and
under the CTF cap, the integer amplitude satisfies all window congruences,
and its P10 holonomy is nonzero.

## Ambiguities That Must Be Resolved

The received connector proposal says that the positive collision state
"supplies an amplitude satisfying every proper-window congruence of the
nonintegral parent circuit." This does not determine:

1. whether the circuit is built from $K$, from $K^+$, from the source
   $\mathbf c^{\mathrm{col}}$, or from another tower level;
2. whether its roots are the top entrances of $K$, the entrances into $J$ in
   $K^+$, or a common refinement;
3. whether the proposed amplitude is
   $s_t^{\mathrm{col}}$, $s_t^{\mathrm{col}}/2$ at even entrance phases,
   $m_t-s_t^{\mathrm{col}}/2=U_t/2$, or another affine coordinate;
4. which height parameter enters its cap; and
5. why its holonomy is nonzero when the collision-source circuit itself has
   the exact integral solution $\mathbf s^{\mathrm{col}}$.

These distinctions change both $Q_i$ and $M_i(a,b)$ and therefore cannot be
left implicit.

## Requested Exact Defect Formula

After fixing the objects above, derive for every proper window an identity of
the form

```math
\boxed{
E_{i,a,b}
:=
[D x_i^{\mathrm{col}}-Q_i^{\mathrm{par}}]_{M_i(a,b)}
=
\Phi_{i,a,b}(\mathbf q^{[H]})}
\tag{P11}
```

or the correct replacement residual on the right. Define the representative
convention in P11. State the domain and every divisibility needed to make
$x_i^{\mathrm{col}}$ integral.

Then determine separately whether the exact terminal hypothesis makes:

```math
E_{i,a,b}=0\quad\text{for all }i,a,b,
\tag{P12}
```

```math
0<x_i^{\mathrm{col}}\le Y,
\qquad
0<Q_i^{\mathrm{par}}/D\le Y,
\tag{P13}
```

and

```math
D x_i^{\mathrm{col}}-Q_i^{\mathrm{par}}\ne0
\tag{P14}
```

hold. Do not combine P12--P14 into one informal assertion.

## Available Finite Boundary

Existing exact SZA tower censuses contain no terminal hits. Existing APS
inverse-top censuses through $u=14$ contain no exact snap--lift collisions.
Thus no finite object currently satisfies the full P2 hypothesis. A proposed
compute must therefore test a proved algebraic identity on arbitrary lifts,
or specify formal exact fixtures; it must not treat near-collisions as
terminal evidence.

## Required Return Format

1. exact object and index definitions;
2. theorem/proposition statements with hypotheses;
3. derivation of P11 or proof that no such homogeneous transport exists;
4. separate dispositions of P12, P13, and P14;
5. corrected P0 connector, if any;
6. exact finite compute statement with recorded fields and falsification
   boundary, only if computation can still resolve a genuine remaining
   question.
