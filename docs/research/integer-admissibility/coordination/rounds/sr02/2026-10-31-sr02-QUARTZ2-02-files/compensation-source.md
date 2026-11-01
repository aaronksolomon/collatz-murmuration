# QZALT2 — Connected compensation at bounded relative height

Internal analytic contribution to QUARTZ2's resumed SR02 wave. Date: 2026-10-31, America/Los_Angeles. No remote publication, numerical execution, external-model call, or canonical edit. Candidate assembled control; noncoauthor review is still required. This helper is a coauthor of the construction, not its independent reviewer.

## Orientation and exact scope

There is an explicit family of **one connected, positive, native integer first-descent segment** whose length can grow, whose relative peak stays below $3+o(1)$, and whose relative endpoint error tends to zero as the coefficient detuning tends to zero. Every prescribed edge is paid on the same ordinary integer trajectory. The construction pays a large absolute entrance, of order $A2^N$, and its last step descends below its entrance. It therefore is **not** a positive-cycle witness, a survivor of the SRNP absolute cap, or an attained proper-hit upward connector.

The family refutes only an unqualified or scale-invariant assertion that long connected native nearcritical paths must have poor relative repayment, large relative peaks, or early descent. It leaves the absolute-height and exact cyclic-return requirements visible. Its ingredients are existing inverse cylinders, the first-hit floor envelope, and the affine recurrence; the payload is the assembled connected compensating family, not a new closing identity.

## Source comparison

- Resumed board: 2026-10-31 19:11:55 -0700 wave, connected demand versus capacity. The active fixed target remains $(10456,6597)$, with its separate high-minimum/proper-hit coverage.
- SRNP common context and R1/R2/R8: native cylinder bijection, first-hit odd-position deadlines, absolute target caps and required endpoint numerator. Local copy: `resume-sources/SR01-native-placement-results.md`.
- IA-R3.43 and IA-R4.18 read directly from `ia-canonical-results.md`, blob `28e3bcd7b5849a75f3a027b3abe508dd04a9a74f`. Their positive-kernel hypothesis is a separate prerequisite; QUARTZ2's applicability check reports that it fails on the active row. Their integer pinned variables also are contracted repayment coefficients, not physical orbit states. They are not premises below.
- AOP-R19 supplies independently assigned cylinder points, not one connected orbit. AOP-R41 supplies genuinely native finite ballot cylinders; AOP-R42 completes a coefficient language but expressly does not certify its whole orbit recurrence. The construction below uses a full-word cylinder to attain every edge of its finite word, while explicitly relinquishing the small absolute start and return to that start. This does not contradict those priors.
- No external basin, period floor, generic neutral source, helpful seam or G1 target coverage is used.

## 1. First-hit floor word and uniform relative envelope

Let $A\ge2$ be an integer, put $\lambda=\log_2 3$, and define

```math
N=\lceil A\lambda\rceil,\qquad
D_A=2^N-3^A>0,\qquad
R_A=3^A/2^N,\qquad
\delta_A=1-R_A.
```

Let $W_A$ be the length-$N$, weight-$A$ word with its odd positions

```math
p_t=\lfloor t\lambda\rfloor,\qquad 0\le t<A.
```

This is the SRNP $f_t$ reference, not a claim that it equals the canonical row reference $\lfloor Nt/A\rfloor$.

For the prefix of length $j$, let $a_j$ count its odd sources and set

```math
C_j=3^{a_j}/2^j,\qquad
s_j=\sum_{0\le t<a_j}\frac{2^{p_t}}{3^{t+1}}.
```

Every nonempty proper prefix has $C_j>1$. Indeed, just before its next odd input at $p_t$, its coefficient is $3^t/2^{p_t}>1$ for $t>0$; between odd inputs the minimum occurs immediately before the next odd, while after the final odd it occurs at boundary $N-1$, where $2R_A>1$. The initial odd input expands too. Conversely $C_N=R_A<1$.

Every proper coefficient also satisfies $C_j<3$. Immediately after odd input $t$, it is

```math
\frac{3^{t+1}}{2^{p_t+1}}
=\frac32\frac{3^t}{2^{\lfloor t\lambda\rfloor}}<3,
```

and intervening even steps only decrease it.

The exact affine profile from a real entrance $x$ is

```math
x_j=C_j(x+s_j),\qquad 0\le s_j\le a_j/3\le A/3.
```

Consequently, for a native positive integer realization,

```math
x<x_j<3x+A\quad(0<j<N),\qquad
y:=x_N=R_Ax+\rho(W_A)/2^N.
```

No integrality assertion has yet been obtained from this envelope alone.

## 2. An explicit ordinary-integer realization paying every edge

Let

```math
r_A=[-3^{-A}\rho(W_A)]_{2^N}.
```

The exact native cylinder is $x\equiv r_A\pmod{2^N}$. Choose

```math
z_A\in\{A,A+1\}\quad\hbox{such that}\quad
3\nmid r_A+2^Nz_A,
\qquad x_A=r_A+2^Nz_A.
```

Such a choice always exists, because the two candidates differ by a unit modulo three. Every input of the entire $N$-step word is then an ordinary positive integer of its specified parity. Since $W_A$ starts with two ones, $x_A\equiv3\pmod4$. All later states remain prime to three. The explicit entrance bounds are

```math
A2^N\le x_A<(A+2)2^N.
```

The numerator satisfies

```math
0<\rho(W_A)
=3^A\sum_{t=0}^{A-1}\frac{2^{p_t}}{3^{t+1}}
\le A3^{A-1}<A2^N/3.
```

Using $D_A\ge1$ and $x_A\ge A2^N$, one obtains

```math
0<\frac{\rho(W_A)}{2^Nx_A}
\le\frac{R_A}{3\,2^N}
<\frac{\delta_A}{3}.
```

Therefore the same native endpoint $y_A=T^N(x_A)$ obeys

```math
\boxed{
\frac23\delta_A
<\frac{x_A-y_A}{x_A}
<\delta_A,
\qquad R_Ax_A<y_A<x_A.}
```

All earlier states exceed $x_A$, so this is the **first numerical descent**, as well as the first coefficient contraction. Its peak is bounded by

```math
\boxed{\max_{0\le j\le N}x_j<(3+2^{-N})x_A.}
```

Every state in the finite segment is distinct. A repeated state before the final descent would trap the deterministic continuation in a periodic loop among already encountered values, all at least $x_A$, contradicting the final value $y_A<x_A$.

Thus the construction simultaneously pays full native connectivity, positivity, three-unit admission, distinct states, nearcritical counts, a bounded relative peak, and absence of early descent. It does not pay a bounded absolute entrance or exact return.

## 3. Nearcritical compensation and the fixed SR02 row

Along any sequence $A\to\infty$ with $N-A\lambda\to0^+$, one has $\delta_A\to0$. The family above then has arbitrarily small relative endpoint error at relative peak less than $3+o(1)$, and first descent delayed to $N\to\infty$. Upper convergent count pairs provide such sequences; the statement can equally be used conditionally on a specified nearcritical sequence without importing any onset.

On the SR02 row, each accepted proper pair $(N_i,A_i)$ has $N_i=\lceil A_i\lambda\rceil$, as does $(n,u)$. Hence the construction can be instantiated symbolically at each of those same count pairs. Its entrances are at least $A_i2^{N_i}$, far above the SRNP canonical/minimum cap, and its endpoint lies below its entrance. It is not a counterexample to a proper-hit cycle theorem, which requires the actual minimum-to-intermediate gap to be positive.

This distinction separates three questions:

1. Can one genuinely connected native finite path compensate expansion with a small **relative** final error and a bounded **relative** peak? Yes, explicitly.
2. Can that path do so within the target's **absolute** root cap? The construction does not show this.
3. Can it end at the same minimum, or at the correct positive-gap proper-hit state and then close? The construction does not show this; its final descent is explicit.

## 4. Absorbed quantity and exact continuation

For a fixed word $W$ of counts $(N,A)$ and its admitted entrances $r+2^Nz$, the endpoint error changes by $-D_A$ per lift. This arithmetic progression is the ordinary affine return identity/full-$D$ endpoint condition. Counting it as a second repayment cost would be duplication.

The useful surviving discriminator is an **absolute-height-sensitive** bound on the actual connected return, or a compatibility restriction on the actual incoming and outgoing portions at the same bounded integer root. A theorem using only word length, coefficient detuning and peak/entrance ratio cannot obtain a uniform positive lower bound on relative return error, nor force early descent, because the connected family above defeats those conclusions.

No universal claim about all analytic methods follows. The construction is a concrete scope test; any apparent conflict must state which absolute-height or cyclic condition blocks it. No numerical experiment is needed for these formulas, and none was run.
