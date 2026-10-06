# Negative-Determinant CTF Sign Audit

Date: 2026-07-31

Status: completed proof and hypothesis audit

Scope: CTF-R1 through CTF-R5 and the structural CTF-R15--CTF-R17 layer
under $D=2^n-3^u<0$; positive row-uniform bounds remain outside the
transferred domain

Resulting proved statements:
[`negative-determinant-cycles-results.md`](./negative-determinant-cycles-results.md)

Positive-$D$ source:
[`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md)

## 1. Audit Tags

- **Sign-free:** the statement and proof do not use the sign of $D$ after a
  positive modulus is written $|D|$.
- **Reversed:** an exact negative-$D$ analogue holds after a stated sign,
  source, or inequality reversal.
- **Positive-cone:** the step genuinely requires $D>0$ and the positive Green
  orientation.
- **New definition:** the original object is not meaningful in positive
  magnitude coordinates until a new orientation is declared.

## 2. Governing Sign Lemma

For the bridge operator $A=\mathsf A_a^{\mathrm{br}}$, full-lap contraction
at every temporal root gives

```math
D(A^{-1}q)_t=\operatorname{Char}_{a,t}(q).
```

All character weights are positive. Hence, for every nonzero $q\ge0$,

```math
D>0
\Longrightarrow
A^{-1}q>0,
\qquad
D<0
\Longrightarrow
A^{-1}q<0.
```

This is NDC-R1. It supplies the exact replacement for every use of “positive
Green geometry.”

For a negative cycle, distinguish:

```math
\eta^{\mathrm{sgn}}:=A^{-1}v<0,
\qquad
\mu:=-\eta^{\mathrm{sgn}}>0,
```

so

```math
A\eta^{\mathrm{sgn}}=v,
\qquad
A\mu=-v.
```

The sign distinction is essential. Applying a CTF formula to
$\eta^{\mathrm{sgn}}$ and Euclidean-dividing the positive magnitude $\mu$
are different operations.

## 3. The Two Top-Peel Conventions

Let $e=\mathbf1_{\{L=H\}}$.

### 3.1 Literal signed CTF peel

The literal CTF formula is

```math
\eta^{\mathrm{ctf}}
:=
\frac{\eta^{\mathrm{sgn}}-e}{2}<0,
```

```math
A\eta^{\mathrm{ctf}}
=
\frac{v-Ae}{2}
=:
q^{\mathrm{ctf}}.
```

Its source table is exactly the CTF-R2 table: $-1$ at top entrances, $2$ at
top exits, $0$ or $1$ internally on top, and positive off top. The response
states, however, are negative.

Passing to positive endpoint magnitudes

```math
r:=-\eta^{\mathrm{ctf}}
=
\frac{\mu+e}{2}
```

reverses every contracted first-return source.

### 3.2 Euclidean magnitude peel

The least-bit quotient of $\mu$ is

```math
\mu'
:=
\frac{\mu-e}{2}\ge0,
```

```math
A\mu'
=
\frac{-v-Ae}{2}
=:
q^-.
```

Its source table is

```math
q_t^-=
\begin{cases}
-3,&e_t=0,\ e_{t+1}=1,\\
1,&e_t=1,\ e_{t+1}=0,\\
1-2^{a_t}\in\{0,-1\},&e_t=e_{t+1}=1,\\
-v_t/2<0,&e_t=e_{t+1}=0.
\end{cases}
```

Thus this is not a global negation of CTF-R2: its only positive source lies
at a top exit, and its off-top background is strictly negative.

At a top entrance $e=0$, the two positive magnitude states agree:

```math
r_t=\mu'_t=\frac{\mu_t}{2}.
```

The difference between the two internal states is exactly $e$, whose
interval contribution vanishes between top-entrance endpoints. Therefore
both conventions produce the same negative top-to-top circuit, even though
their coordinatewise peel sources differ.

## 4. CTF-R1 Family

### CTF-R1 — Reversed

The legal superlevel lowering, the source identity

```math
v(\widetilde L)=\frac{v+s^{(h)}}2,
```

the character criterion, parity calculation, and valuation proof are
sign-free.

For magnitudes define

```math
\chi^{(h)}:=-A^{-1}s^{(h)}>0.
```

Then

```math
\widetilde\mu
=
\frac{\mu+\chi^{(h)}}2,
\qquad
A\widetilde\mu=-v(\widetilde L),
```

and

```math
0<\chi^{(h)}<\mu.
```

Thus CTF-R1 cap descent survives exactly as NDC-R3.

### CTF-R1a — Sign-free minimality argument; positive base premise

Once a minimal-height negative object with $H>0$ is declared, the proper-cap
nonvanishing argument is unchanged. The imported positive height-zero
exclusion is unavailable. NDC-R6a supplies an actual negative height-zero
cycle, so the positive base clause cannot be copied.

### CTF-R1b — Reversed in magnitude coordinates

The operator remains invertible modulo $2^B$ because $D$ is odd. For
magnitudes,

```math
\mu
\equiv
-A^{-1}\operatorname{Cap}_{B-1}(L)
\pmod{2^B}.
```

The original formula remains correct for the signed vector
$\eta^{\mathrm{sgn}}=-\mu$.

### CTF-R1c — Mixed sign-free and positive-cone content

The abstract half-class identities are sign-free:

```math
[v^-]=\frac12[e],
\qquad
[b^{\mathrm{top}}]=-\frac12[e].
```

The coordinate claim
$A^{-1}b^{\mathrm{top}}<0$ is positive-cone dependent and has no uniform
negative-$D$ sign. A clean magnitude-oriented split instead uses

```math
b_-^{\mathrm{top}}
:=
\frac{e-Ae}{2},
```

```math
-v^-+b_-^{\mathrm{top}}
=
A\left(\frac{\mu-e}{2}\right).
```

Then

```math
[-v^-]=-\frac12[e],
\qquad
[b_-^{\mathrm{top}}]=\frac12[e],
```

and the two Green responses have the required opposite orientations.

### CTF-R1d — Reversed conditional

The coupled nonzero-class argument survives after the preceding
reorientation, provided the negative minimal-height premise is declared.
No general negative base-case exclusion follows.

## 5. CTF-R2 Family

### CTF-R2 — Two distinct dispositions

Applied to the integral signed response $\eta^{\mathrm{sgn}}$, its source
localization, entrance geometry, residual formulas, and pin factorizations
are sign-free source algebra. CTF-R2 as a positive-response theorem does
not transfer literally: its state amplitudes are negative. After negating
them, the contracted top-to-top circuit sources reverse.

Applied to Euclidean magnitude digits, CTF-R2 requires a new source
definition and has the table in Section 3.2. Its “first positive repayment”
language does not transfer coordinatewise.

The exact magnitude pin transforms from the literal signed peel are:

| Type | Factorization | Class |
|---|---|---|
| internal | $3r+1=4^\ell K$, $2s+1=3^\ell K$ | $K\equiv1\pmod6$ |
| exit, final $a=0$ | $3r+1=2\cdot4^\ell K$, $s+1=3^\ell K$ | $K\equiv2\pmod3$ |
| exit, final $a=1$ | $3r+1=2\cdot4^\ell K$, $2s+1=3^\ell K$ | $K\equiv5\pmod6$ |

### CTF-R2a — New negative arc inventory required

The five positive arc types are not a negative magnitude classification.
Their coefficient triples may reappear with reversed sources, but any
negative-row finite-language theorem requires a separately stated grammar
and proof.

## 6. CTF-R3 Family

### CTF-R3 — Reversed circuit; sign-free coarea

The multiplier products, interval composition, product identity, and CRT
reductions are sign-free. Writing
$r_i=-\eta^{\mathrm{ctf}}_{t_i}>0$ for the magnitudes of the literal signed
peel at top entrances, the contracted circuit is

```math
A_ir_{i+1}-B_ir_i=-q_i^{\mathrm{FR}},
\qquad
q_i^{\mathrm{FR}}>0.
```

Thus

```math
\prod_i
\left(
1-\frac{q_i^{\mathrm{FR}}}{B_ir_i}
\right)
=
\frac{2^n}{3^u}<1.
```

The all-positive CTF circuit cannot exist on a negative row. The component
and coarea bounds are purely bridge-combinatorial and survive unchanged.

### CTF-R3a — Reversed extremal inequalities

Block composition and congruences are sign-free. Positivity of the block
source and forward full-lap supercriticality are positive-cone claims.
NDC-R4a supplies the exact reversal: every forward block from a minimum has
$B_I>A_I$ and gives a lower bound, while a backward block with $B_I>A_I$
gives an upper bound.

### CTF-R3b — Reversed amplitude denominator

The eigenfunctional identity is sign-free, but

```math
\vartheta=\frac{2^{n/u}}3<1.
```

Applied to $A\mu=-v$, it gives

```math
Y^-_{n,u,H}
=
\frac{2^{H-1}}
{3(2^{1/u}-1)(1-\vartheta)}.
```

The positive repayment bounds and window consequences cannot be quoted
unchanged. NDC-R5 proves the negative amplitude bound.

### CTF-R3c — Outside the transferred domain

The five-arc minimum gate depends on the positive CTF-R2a language. No
negative version is claimed.

## 7. CTF-R5 Family

### CTF-R5 — Reversed after choosing magnitudes

Euclidean division and the linear digit identity are sign-free for arbitrary
integers. Applying them directly to $\eta^{\mathrm{sgn}}<0$ destroys the
nonnegative high-state argument.

For $\mu>0$, the exact digit equation becomes

```math
-v
=
A\mu_{\mathrm{lo}}^{(B)}
+2^Bq_{-,\mathrm{dig}}^{(B)}.
```

For $B>H$, its alphabet is

```math
-4\le q_{-,\mathrm{dig},t}^{(B)}\le2,
```

improving to $[-2,2]$ when $a_t=0$. The altered alphabet still forces the
same departure and return states:

```math
(a_t,q_t,h_t,h_{t+1})=(0,2,0,1),
```

```math
(q_t,h_t,h_{t+1})=(-3,1,0).
```

### CTF-R5a — Injectivity sign-free; zero debt source-sensitive

The existing positive-source definition uses $A^{-1}v>0$, which fails for
$D<0$. On every admissible negative row and every digit box containing
$\mu$,

```math
\operatorname{Code}_B(v)=2^B\mathbf1-\mu,
\qquad
\operatorname{Debt}_B(v)=-A\mathbf1\ne0.
```

After orienting the source,

```math
\operatorname{Code}_B(-v)=\mu,
\qquad
\operatorname{Debt}_B(-v)=0.
```

The code-injectivity proof remains sign-free because it uses source equality
modulo a digit box larger than both bridge heights.

### CTF-R5b — Reversed

The top-adaptive zero-boundary argument transfers to $\mu$ with the
negative-source digit equation and the alphabet $[-4,2]$. The global
amplitude depth again has zero high state everywhere, so its excursion branch
is empty.

## 8. Exact Classification Table

| Mechanism | Classification | Negative-$D$ form |
|---|---|---|
| legal $L\leftrightarrow\mathbf g\leftrightarrow w$ reconstruction | sign-free | unchanged |
| Smith form and cokernel | sign-free | modulus $|D|$ |
| obstruction character | sign-free | signed identity $Dy_t=\operatorname{Char}_{a,t}(q)$ |
| Green monotonicity | reversed | $-A^{-1}$ is positive |
| CTF-R1 cap deletion | reversed | $\chi=-A^{-1}s$ |
| CTF-R1b window | reversed | leading sign changes for $\mu$ |
| CTF-R1c mixed debt response | positive-cone | reorient both source pieces |
| literal signed CTF-R2 peel | sign-free algebra | negative states |
| magnitude Euclidean peel | new definition | source table in Section 3.2 |
| CTF-R3 first return | reversed | every contracted top-to-top source for the negated signed-CTF states is negative; Euclidean magnitude coordinate sources are mixed-sign |
| CTF-R3 coarea | sign-free | unchanged |
| CTF-R3a extremal window | reversed | NDC-R4a |
| CTF-R3b eigen bound | reversed | denominator $1-\vartheta$ |
| CTF-R3c five-arc gate | new definition | not transferred |
| CTF-R5 digit identity | reversed source | $-v=A\mu_{\mathrm{lo}}+2^Bq$ |
| CTF-R5 excursion law | reversed alphabet | $[-4,2]$ |
| CTF-R5a injectivity | sign-free | unchanged proof |
| CTF-R5a zero debt | source-sensitive | zero only for oriented source $-v$ |

## 9. Initial Audit Boundary

Sections 1--8 complete the original sign audit through CTF-R5. The later
direct-obstruction round supplied the missing hypotheses needed to audit the
exceptional-skeleton layer without importing positive-cycle bounds.

## 10. CTF-R15--CTF-R17 Follow-Up

### CTF-R15 — Reversed odd-state equation; sign-free lowering

For negative odd magnitudes $r_t$,

```math
2^{g_t+1}r_{t+1}-3r_t=-1.
```

At a top entrance, $r_t\equiv1\pmod4$. Component lowering remains legal by
the same local height inequalities, and its cokernel statement remains
sign-free after using modulus $|D|$.

### CTF-R15a — Structural transfer; rank zero still empty

For every new negative cycle distinct from $-5$, NDC-R7.10 proves
$z/u>1/2$. Hence the lower-mechanical increment word has no cyclic $00$,
which is the only row-slope premise needed by the standard-arc charge. The
coarea identity and upper exceptional-rank bound transfer unchanged:

```math
\operatorname{slack}_{\mathrm{co}}(L)
=
z+1-H-m_{\mathrm{top}}(L)
\ge1,
```

```math
e_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L).
```

The lower bound $e_{\mathrm{exc}}\ge1$ is also sign-free. The terminal
mechanical edge $a_{u-1}=1$ is not a height rise, whereas the one-edge in a
standard arc is a rise. The top-to-top arc containing the terminal edge is
therefore exceptional. Thus canonical positive-height rank zero is empty
on the negative side as well. The $-5$ circuit is height zero.

The standard negative arc is

```math
(A,B,q^-)=(8,9,5),
\qquad
8r_{\mathrm{out}}-9r_{\mathrm{in}}=-5.
```

### CTF-R15b — Reversed shift and full-modulus pin

Use $s=r-5$. Across $k$ standard arcs,

```math
s_{\mathrm{in}}=8^kh,
\qquad
s_{\mathrm{out}}=9^kh,
\qquad
h\in4\mathbb Z_{>0}.
```

For a rank-one exceptional complement,

```math
\boxed{
q_E^-+5(A_E-B_E)=|D|h.
}
```

If $k=0$, this is only the full-lap closure equation. In particular, the
one-top $-17$ circuit satisfies it with $r=61$, $h=56$, and $q_E^-=8479$;
the pin does not classify that specimen. Rank-two eliminations transfer
after replacing signed sources and $D$ consistently, but remain propagated
full-closure identities rather than independent moduli.

### CTF-R15c and CTF-R16b — Oriented source-size transfer

With

```math
\vartheta=\frac{2^{n/u}}3<1,
\qquad
C_H=\max\{2,2^{H-1}\},
```

the positive magnitude source of a nonempty top-aligned block obeys

```math
0<
\frac{q_I^-}{B_I}
<
\frac{2C_H}{3}
\sum_{j=0}^{d_I-1}\vartheta^j.
```

Therefore the complement of $k$ standard arcs must satisfy NDC-R9.4:

```math
4\cdot9^k(1-\Lambda_{n,u})
<
\frac{2C_H}{3}
\sum_{j=0}^{u-2k-1}\vartheta^j
+
5\left(
\Lambda_{n,u}\left(\frac98\right)^k-1
\right).
```

The row-uniform CTF-R16 and CTF-R16a rectangles do not transfer: their
proofs use positive-$D$ amplitude and imported positive-cycle row bounds.

### CTF-R17 — Sign-free elimination; CTF-R17a does not transfer

The complementary elimination, two-sided CRT representative, and affine
source lift use only exact block equations and the invertibility of powers
of two and three modulo the odd modulus. They transfer after orienting
sources and replacing the modulus by $|D|$. As on the positive side,
different splits of one complement produce a single propagated full-modulus
residue, not independent congruences.

CTF-R17a is positive-specific. Its inequality $0<q_K<D$ uses $D>0$,
positive source bounds, and imported positive-cycle length estimates.
There is no sign-only negative analogue.

## 11. Current Audit Boundary

The structural CTF audit now reaches CTF-R17. It does not import the
positive row-uniform rectangles or shortest-source inequality, classify
negative exceptional blocks, or prove that the complement-predicted source
misses the legal source set. The cap-free descent-source criterion and its
remaining high-descent boundary are recorded in NDC-R10.
