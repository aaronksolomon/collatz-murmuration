# Space--Scale Rigidity Results

Date: 2026-08-10

Status: active theorem-facing layer for the IA global legal mask-chain program

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Strategy is maintained in IA Directions, and chronological provenance
is maintained in the
[`work ledger`](../work/space-scale-rigidity-work.md).

## Common Result Context

Let $u,z\in\mathbb Z_{>0}$, put $n=u+z$, and assume

```math
0<z<u,
\qquad
\gcd(u,z)=1,
\qquad
D:=2^n-3^u>1.
```

Let $a=(a_t)_{t\in\mathbb Z/u\mathbb Z}\in\{0,1\}^u$ be the canonical
mechanical increment word and let

```math
(\mathsf A\mathbf x)_t
:=2^{a_t+1}x_{t+1}-3x_t.
```

Then

```math
G:=\operatorname{coker}\mathsf A
\cong\mathbb Z/D\mathbb Z.
```

A nonzero legal bridge is an integer profile
$L=(L_t)_{t\in\mathbb Z/u\mathbb Z}\ge0$ with

```math
H:=\operatorname{ht}(L)\ge1,
\qquad
L_0=0,
\qquad
L_{t+1}\le L_t+a_t.
```

For $0\le h\le H$, define

```math
L_t^{[h]}:=\min\{L_t,h\},
\qquad
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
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
```

## Imported Foundations

1. `IA-R1` gives $\det\mathsf A=\pm D$, the cyclic Smith form, and the
   rooted character criterion.
2. `CTF-R13` identifies legal bridges with order ideals of the
   rational-Catalan cell poset.
3. `IA-R2.27` gives the nested-layer decomposition and boundary budget

   ```math
   \sum_{h=1}^H|\partial_zJ_h|
   =2\operatorname{rise}(L)
   \le2z.
   ```

4. `APS-R17` gives the exact source, residual, error, and carry recurrences
   of the canonical truncation tower.
5. `SZA-R21` identifies the canonical snap residuals with a bounded section
   containing exactly one representative of every class in $G$.

## SSR-R1. Weighted Mask Expansion And Cokernel Walk

**Status: Proved for every legal bridge in the common result context.**

For every $0\le k<h\le H$,

```math
\boxed{
\mathbf v^{[h]}
=2^{h-k}\mathbf v^{[k]}
-\sum_{j=k+1}^h2^{h-j}\mathbf e^{[j]}.}
\tag{SSR-R1.1}
```

In particular,

```math
\boxed{
\mathbf v^{[H]}
=2^H\mathbf1
-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}.}
\tag{SSR-R1.2}
```

The canonical residual classes obey

```math
\boxed{
[\mathbf q^{[h]}]
=[\mathbf e^{[h]}]+2[\mathbf q^{[h-1]}]
\quad\text{in }G.}
\tag{SSR-R1.3}
```

Therefore

```math
\boxed{
[\mathbf q^{[h]}]
=2^{h-k}[\mathbf q^{[k]}]
+\sum_{j=k+1}^h2^{h-j}[\mathbf e^{[j]}]
=-[\mathbf v^{[h]}].}
\tag{SSR-R1.4}
```

At the terminal level,

```math
\boxed{
\mathbf q^{[H]}=0
\iff
[\mathbf q^{[H]}]=0
\iff
[\mathbf v^{[H]}]=0.}
\tag{SSR-R1.5}
```

**Proof.** Iteration of the `APS-R17.4` source recurrence proves
SSR-R1.1--SSR-R1.2. Since
$[\mathbf q^{[h]}]=-[\mathbf v^{[h]}]$, passing the source recurrence to
$G$ proves SSR-R1.3--SSR-R1.4. If the snap residual has zero class, then
$\mathsf A^{-1}\mathbf q^{[H]}$ is both integral and coordinatewise in
$(-1/2,1/2)$, hence zero. This proves SSR-R1.5. $\square$

## SSR-R2. Canonical Tower Reconstruction From The Mask Chain

**Status: Proved for every legal bridge in the common result context.**

Let

```math
\sigma:G
\longrightarrow
\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u
```

send each cokernel class to its unique canonical snap residual representative.
Then

```math
\boxed{
\mathbf q^{[h]}=\sigma([\mathbf q^{[h]}])
\qquad(0\le h\le H).}
\tag{SSR-R2.1}
```

The mask chain determines the residual classes by `SSR-R1.3`, and then

```math
\boxed{
\mathbf s^{[h]}
=\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]})
\in\mathbb Z^u.}
\tag{SSR-R2.2}
```

It also determines

```math
\boxed{
\mathbf m^{[h]}
=\mathsf A^{-1}(\mathbf v^{[h]}+\mathbf q^{[h]}),
\qquad
\boldsymbol\xi^{[h]}
=\mathsf A^{-1}\mathbf q^{[h]}.}
\tag{SSR-R2.3}
```

Consequently,

```math
\boxed{
(\mathbf e^{[h]})_{h=1}^H
\Longrightarrow
(\mathbf v^{[h]},[\mathbf q^{[h]}],\mathbf q^{[h]},
\mathbf m^{[h]},\boldsymbol\xi^{[h]},\mathbf s^{[h]})_{h=0}^H
\text{ uniquely}.}
\tag{SSR-R2.4}
```

Every canonical real-affine rounding branch and every residual-tower suffix
identity is therefore derived from the legal mask chain and its class walk;
none is an additional independent tower coordinate.

**Proof.** `SZA-R21` proves that $\sigma$ is well defined and bijective,
giving SSR-R2.1. The class of the numerator in SSR-R2.2 vanishes by
SSR-R1.3, so transfer inversion gives an integral vector; the `APS-R17.4`
recurrence identifies it with the canonical carry. The definitions give
SSR-R2.3. The masks first determine every source through SSR-R1.1, then every
class, residual, shadow, error, and carry in the displayed order, proving
SSR-R2.4. $\square$

**Discussion.** Reconstruction does not make the terminal condition
automatic. It locates the entire remaining condition in the final class of
the derived group walk.

## SSR-R3. Legal Mask Chains And The Common Zero Fiber

**Status: Proved for every fixed row in the common result context.**

A height-$H$ legal mask chain is a family
$\mathbf e^\bullet=(\mathbf e^{[h]})_{h=1}^H\in(\{0,1\}^u)^H$ satisfying

```math
\boxed{
\mathbf e^{[h+1]}\le\mathbf e^{[h]},
\qquad
e_{t+1}^{[h+a_t]}\le e_t^{[h]}
\quad(h\ge1),}
\tag{SSR-R3.1}
```

where $e_t^{[j]}:=0$ for $j>H$, together with the declared root and nonzero
height conditions

```math
e_0^{[h]}=0\quad(1\le h\le H),
\qquad
\mathbf e^{[H]}\ne0.
```

The maps

```math
\boxed{
L_t\longmapsto e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
\mathbf e^\bullet\longmapsto
L_t:=\sum_{h=1}^He_t^{[h]}}
\tag{SSR-R3.2}
```

are inverse bijections between nonzero legal bridges and legal mask chains,
and hence with the corresponding nonempty `CTF-R13` order ideals.

For $1\le H\le z$, let $\mathscr E_{u,z}^{(H)}$ be the height-$H$ legal
mask-chain language above, and put

```math
\mathscr E_{u,z}:=
\bigsqcup_{H=1}^{z}\mathscr E_{u,z}^{(H)}.
```

The bound $H\le z$ follows by traversing from the rooted zero and summing
the $z$ unit rises of the mechanical increment word.

For $\mathbf e^\bullet\in\mathscr E_{u,z}^{(H)}$, define

```math
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
:=
\left[
2^H\mathbf1
-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]
\in G.
\tag{SSR-R3.3}
```

Then

```math
\boxed{
\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\iff
\mathbf q^{[H]}=0
\iff
L\text{ is positive integer-admissible}.}
\tag{SSR-R3.4}
```

**Bound Result.** The zero-fiber cardinality has the exact character
expansion

```math
\boxed{
\#\operatorname{Obs}_{\mathrm{mask}}^{-1}(0)
=\frac1D
\sum_{\chi\in\widehat G}
\sum_{\mathbf e^\bullet\in\mathscr E_{u,z}}
\chi(\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)).}
\tag{SSR-R3.5}
```

Thus pointwise tower nonintersection and target-specific Fourier cancellation
are respectively primal and dual proof languages for the same zero-fiber
problem.

**Proof.** Vertical nesting reconstructs each column height. If $a_t=0$,
SSR-R3.1 says every superlevel at $t+1$ is present at $t$; if $a_t=1$, it
says every level above the first at $t+1$ has its predecessor at $t$. This is
equivalent to $L_{t+1}\le L_t+a_t$ and to the `CTF-R13` order-ideal
relations, proving SSR-R3.2. Equations SSR-R1.2 and SSR-R1.5 prove
SSR-R3.3--SSR-R3.4. Character orthogonality on the finite cyclic group $G$
proves SSR-R3.5. $\square$

## SSR-R4. Tower-Cut Target Transport Without Order Contraction

**Status: Proved for every legal bridge in the common result context.**

If $0\le k<H$ and $\mathbf q^{[H]}=0$, then

```math
\boxed{
\sum_{h=k+1}^H2^{H-h}[\mathbf e^{[h]}]
=-2^{H-k}[\mathbf q^{[k]}]
\quad\text{in }G.}
\tag{SSR-R4.1}
```

For every $g\in G$ and $j\ge0$,

```math
\boxed{
\operatorname{ord}(2^jg)=\operatorname{ord}(g).}
\tag{SSR-R4.2}
```

Hence a tower cut transports the current obstruction to another target of
the same additive order; it does not produce order descent.

**Proof.** Equation SSR-R4.1 is SSR-R1.4 with $h=H$ and terminal class zero.
Since $D$ is odd, multiplication by $2^j$ is an automorphism of $G$, proving
SSR-R4.2. $\square$

**Discussion.** This does not prove that height induction is impossible. It
shows that any such induction must use legal tail geometry beyond a decrease
of cokernel order.

## SSR-R5. One-Event-Per-Level Capacity Barrier

**Status: Proved for every nonzero legal bridge in the common result
context.**

**Bound Result.** Put

```math
B(L):=\sum_{h=1}^H|\partial_zJ_h|.
```

Then

```math
\boxed{
B(L)=2\operatorname{rise}(L)\ge2H.}
\tag{SSR-R5.1}
```

Consequently, for every set of active levels
$X\subseteq\{1,\ldots,H\}$,

```math
\boxed{
|X|-B(L)\le H-2H=-H<0.}
\tag{SSR-R5.2}
```

In particular, unit activity attached at most once per height can never
overload the ordinary unit-capacity superlevel-boundary budget. This applies
to the class, full-order, and residual-change level sets used in the SSR
quick-fail audit.

**Proof.** Since $L_0=0$ and $\max_tL_t=H$, a traversal from the root to a
height-$H$ site must contain at least $H$ unit rises, so
$\operatorname{rise}(L)\ge H$. The exact coarea identity `IA-R2.27` gives
$B(L)=2\operatorname{rise}(L)$, proving SSR-R5.1. Since
$X\subseteq\{1,\ldots,H\}$, $|X|\le H$; substitution proves SSR-R5.2.
$\square$

**Discussion.** This rules out the declared one-event-per-level charging
architecture, not a multiplicity-bearing carry charge, a terminal-only
identity, or every possible space--scale inequality.

## Consequences And Open Boundary

The complete canonical residual/carry tower is a deterministic lift of the
legal mask chain into one cyclic obstruction group. The exact Fourier target
formula counts the same zero fiber that a pointwise tower theorem would
exclude. A height cut preserves obstruction order.

The imported boundary budget

```math
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)
\le2z
```

is a genuine global space--scale resource. No result here proves that
residual activity can be charged injectively to its events, that repeated
activity yields a proper neutral subobject, that the zero fiber is empty, or
that positive cycles do not exist.

## Source Map

| Result | Source material | Canonical imports |
|---|---|---|
| `SSR-R1` | global bridge-pathways theory return and verification audit | `APS-R17`, cyclic cokernel criterion |
| `SSR-R2` | global bridge-pathways theory return and verification audit | `SSR-R1`, `SZA-R21` canonical residual section |
| `SSR-R3` | global bridge-pathways theory return and verification audit | `CTF-R13`, `SSR-R1`, character orthogonality |
| `SSR-R4` | global bridge-pathways theory return and verification audit | `SSR-R1`, odd cyclic cokernel |
| `SSR-R5` | fixed-row analytic-limit theory return and verification audit | `IA-R2.27`, bridge legality |
