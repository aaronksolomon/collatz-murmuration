## §13. The two-boundary complex

> **Status: Proved.** RT-R4 proves the split two-boundary complex, integral
> reconstruction, repayment equivalence, and primewise completeness for every
> positive-$D$ row. RT-R5 supplies the corresponding legal profile, residue,
> source, and carry representatives.

The twisted-sheet ring has two cyclic directions. Multiplication by $Y$
moves through reduced odd-step positions, with the twisted closing rule
$Y^{u_0}=2S^k$. Multiplication by $S$ moves between the $d$ sheets. A single
boundary polynomial can record the first direction when $d=1$, but it cannot
record genuine transverse motion when $d>1$. RT therefore assigns two
boundaries to an element $V\in\mathscr K_d$:

```math
Q_Y=(Y-1)V,
\qquad
Q_S=(S-1)V.
```

The first compares $V$ with its $Y$-shift; the second compares it with its
$S$-shift. Both are signed differences. Even when the coefficients of $V$
are positive, the coefficients of either boundary may have both signs.

### A finite-difference model

The meaning of multiplication by $Y-1$ is already visible in the coprime
ring $\mathbb Z[Y]/(Y^3-2)$. If

```math
V=a+bY+cY^2,
```

then the closing relation gives

```math
YV=2c+aY+bY^2
```

and hence

```math
(Y-1)V
=(2c-a)+(a-b)Y+(b-c)Y^2.
```

These coefficients are successive differences, except that the closing
difference is twisted by the factor $2$. In the sheet direction the relation
$S^d=1$ gives an ordinary cyclic difference. Thus a coefficient array on the
$d\times u_0$ sheet–residue cylinder has one signed difference along each
direction. The geometry is cylindrical, but the $Y$ seam both doubles and
shifts the sheet.

The small example can be reconstructed without guessing an integration
constant. Put

```math
q_0=2c-a,\qquad q_1=a-b,\qquad q_2=b-c.
```

Multiplying $Q=q_0+q_1Y+q_2Y^2$ by $1+Y+Y^2$ and reducing
$Y^3$ to $2$ gives

```math
\begin{aligned}
[Y^0]\,(1+Y+Y^2)Q
&=q_0+2q_1+2q_2=a,\\
[Y^1]\,(1+Y+Y^2)Q
&=q_0+q_1+2q_2=b,\\
[Y^2]\,(1+Y+Y^2)Q
&=q_0+q_1+q_2=c.
\end{aligned}
```

Thus $(1+Y+Y^2)Q=V$. On an ordinary cyclic graph, differences determine a
potential only up to an added constant. The twisted closing rule removes that
ambiguity: a constant coefficient array is not unchanged by the doubled
$Y$-wrap. This is why $\partial_d$ can be injective rather than having a
one-dimensional constant kernel.

In the basis $(1,Y,Y^2)$, the same operation is the integer matrix

```math
\begin{pmatrix}
-1&0&2\\
1&-1&0\\
0&1&-1
\end{pmatrix}.
```

Its determinant is $1$, so in this coprime toy ring the $Y$-difference is
already an invertible integer operation. Its inverse is multiplication by
$1+Y+Y^2$. This is a useful contrast with an ordinary cyclic difference
matrix, whose determinant is zero because constants lie in its kernel. For
$d>1$, the separate directions no longer play identical roles; RT-R4 keeps
the pair and supplies one uniform reconstruction for all rows.

For two sheets, an element may be written $V=A+SB$, where $A$ and $B$ collect
the reduced-position coefficients. Since $S^2=1$,

```math
(S-1)V=(B-A)+S(A-B).
```

The two sheet blocks are compared with opposite signs. The $Y$-boundary then
compares adjacent reduced positions, but its closing term uses
$Y^{u_0}=2S^k$ and can land on a shifted sheet. The two operations are
therefore coupled at the seam even though they commute algebraically.

Write the two operations together as

```math
\partial_dV=((Y-1)V,(S-1)V).
```

The symbol $\partial_d$ is a boundary map. It sends one element, viewed as a
potential on the cylinder, to its two directed differences.

### Compatibility of two differences

Not every pair $(P,Q)\in\mathscr K_d^2$ can be the boundary of one $V$.
If $P=(Y-1)V$ and $Q=(S-1)V$, then

```math
(S-1)P
=(S-1)(Y-1)V
=(Y-1)(S-1)V
=(Y-1)Q,
```

because multiplication in $\mathscr K_d$ is commutative. Define the
compatibility map

```math
\delta_{\mathrm{curl}}(P,Q)=(S-1)P-(Y-1)Q.
```

The subscript prevents collision with the scalar
$\delta=D/2^n$ used in §9. Every genuine boundary pair therefore satisfies
$\delta_{\mathrm{curl}}(P,Q)=0$. This is the discrete analogue of the
statement that mixed differences commute. The language of “curl-free” pairs
is useful after this formula is understood: the two paths around an
elementary cell give the same net change.

The converse is more substantial. RT-R4 proves that compatibility is the
only integral obstruction: every pair satisfying

```math
(S-1)P=(Y-1)Q
```

comes from a unique $V$.

### The reconstruction identity

For any integer $r$, put

```math
J_r(X)=\frac{X^r-1}{X-1}.
```

For $r>0$ this is the finite geometric sum
$1+X+\cdots+X^{r-1}$. For $r=0$ it is $0$, and for negative $r$ the same
identity defines a Laurent polynomial; for example,
$J_{-1}(X)=-X^{-1}$. Set

```math
J_Y=1+Y+\cdots+Y^{u_0-1},
\qquad
J_S=J_k(S).
```

The defining ring relation yields

```math
J_Y(Y-1)
=Y^{u_0}-1
=2S^k-1,
```

while

```math
2J_S(S-1)=2(S^k-1).
```

Subtracting gives the Bézout identity

```math
\boxed{J_Y(Y-1)-2J_S(S-1)=1.}
```

It says that the two difference elements $Y-1$ and $S-1$, with the indicated
coefficient $2$, generate the unit ideal. It also gives the reconstruction
formula immediately. If
$Q_Y=(Y-1)V$ and $Q_S=(S-1)V$, then

```math
\boxed{V=J_YQ_Y-2J_SQ_S.}
```

The two terms integrate the position and sheet differences, and the Bézout
identity cancels the displaced endpoints.

The same formula proves the converse. Given a compatible pair $(P,Q)$, define

```math
V=J_YP-2J_SQ.
```

Using $(Y-1)Q=(S-1)P$,

```math
\begin{aligned}
(Y-1)V
&=J_Y(Y-1)P-2J_S(Y-1)Q\\
&=\bigl(J_Y(Y-1)-2J_S(S-1)\bigr)P\\
&=P.
\end{aligned}
```

The symmetric calculation gives $(S-1)V=Q$. This is an integral
reconstruction: no division or passage to rational coefficients has been
used.

### What “split exact” records

The preceding facts are summarized by the sequence

```math
0\longrightarrow\mathscr K_d
\xrightarrow{\partial_d}
\mathscr K_d^2
\xrightarrow{\delta_{\mathrm{curl}}}
\mathscr K_d
\longrightarrow0.
```

A sequence of two maps is a *complex* when their composition is zero; here
$\delta_{\mathrm{curl}}\partial_d=0$. It is *exact* when this necessary
compatibility is also complete:

- at the left, $\partial_d$ is injective, so both boundaries determine $V$;
- in the middle,
  $\ker\delta_{\mathrm{curl}}=\operatorname{im}\partial_d$, so precisely the
  compatible pairs are boundary pairs;
- at the right, $\delta_{\mathrm{curl}}$ is surjective, so every target curl
  occurs.

It is *split* because explicit maps reverse the two nontrivial arrows.
Reconstruction splits $\partial_d$, while

```math
R\longmapsto(-2J_SR,-J_YR)
```

splits $\delta_{\mathrm{curl}}$, since applying
$\delta_{\mathrm{curl}}$ returns $R$. The terminology is compact, but the
operative content is the two displayed reconstruction calculations.

One can also read exactness as a bookkeeping guarantee. Passing from $V$ to
two boundaries appears to double the amount of data, from one ring element to
two. Compatibility removes exactly the redundant part. Conversely, beginning
with a compatible pair does not require a path-dependent integration choice:
the Bézout formula produces the same $V$ globally. This is the sense in which
the boundary pair is jointly lossless.

This losslessness is integral. The operators $J_Y$ and $J_S$ have integer
Laurent coefficients, and the reconstruction stays inside the free abelian
group $\mathscr K_d$. A reconstruction available only after division in
$\mathscr K_d\otimes\mathbb Q$ would not settle the integer-admissibility
problem. The unit identity is precisely what prevents that loss of
integrality.

Joint completeness also does not mean that the two components are separate
coordinates that can be prescribed freely. Choosing an arbitrary $Y$-array
and an arbitrary $S$-array usually produces nonzero curl. Compatibility is
the gluing condition that says both arrays describe differences of the same
source. The middle exactness statement preserves that coupling throughout
the later repayment argument.

### Repayment commutes with the boundary

The integral quotient question in §12 is whether a source $V$ can be written
as $hU$. If it can, multiplication commutes with both differences:

```math
(Y-1)V=h(Y-1)U,
\qquad
(S-1)V=h(S-1)U.
```

Thus an integral repayment $U$ immediately supplies boundary repayments

```math
B_Y=(Y-1)U,
\qquad
B_S=(S-1)U.
```

The converse is not obtained merely by drawing a commuting square. Suppose
instead that integral $B_Y,B_S$ satisfy

```math
hB_Y=Q_Y,
\qquad
hB_S=Q_S.
```

The source boundaries are compatible, so

```math
h\bigl((S-1)B_Y-(Y-1)B_S\bigr)=0.
```

Multiplication by $h$ is injective: in an integral basis its matrix has
nonzero determinant $\pm D$, and $\mathscr K_d$ has no abelian-group
torsion. The expression in parentheses is therefore zero. The two repayment
boundaries are compatible and reconstruct

```math
U=J_YB_Y-2J_SB_S.
```

Applying $h$ and the source reconstruction formula now gives $hU=V$. Hence

```math
\boxed{
hU=V
\quad\Longleftrightarrow\quad
\begin{cases}
hB_Y=Q_Y,\\
hB_S=Q_S,
\end{cases}
}
```

provided the two boundary equations are treated as a compatible pair. They
are not independent obstruction tests.

### Routing one obstruction prime by prime

The quotient $\mathscr K_d/h\mathscr K_d$ is the cyclic group
$\mathbb Z/D\mathbb Z$. Under its scalar coordinate, let $S$ evaluate to

```math
\sigma_D=\mathsf V\mathsf U^{-1}\pmod D
```

and $Y$ evaluate to

```math
\gamma=2^{c-k}3^k\pmod D.
```

The two boundary classes become

```math
[Q_Y]=(\gamma-1)[V],
\qquad
[Q_S]=(\sigma_D-1)[V].
```

To test a residue modulo $D$, one may test it modulo every prime power
$p^e$ in the factorization of $D$ and then recombine the answers by the
Chinese remainder theorem. RT-R4 shows that for each such $p^e$, one of the
two displayed multipliers is invertible:

```math
[V]_{p^e}=0
\iff
\begin{cases}
[Q_Y]_{p^e}=0,&p\mid D_0,\\
[Q_S]_{p^e}=0,&p\nmid D_0.
\end{cases}
```

This is *primewise completeness*. “Complete at $p^e$” means only that
multiplication by the selected factor is reversible modulo $p^e$, so that its
boundary class vanishes exactly when the original class does. It is finite
modular arithmetic, not a $p$-adic limiting or Hensel-lifting argument.

The routing rule is determined by whether $p$ divides $D_0$. It must not be
described as a disjoint choice between primes of $D_0$ and primes of the
cofactor $S_d$, because a prime can divide both. Nor does primewise
completeness recover signs, support, locality, or a positive representative.

There are consequently two different completeness statements in this
section. Before quotienting by $h$, the *pair* $(Q_Y,Q_S)$ reconstructs $V$
integrally. After quotienting, a selected *single class* detects the
$p^e$-part of $[V]$ because its scalar multiplier is a unit there. The first
is a statement about representatives in $\mathscr K_d$; the second is a
statement about one finite cyclic quotient. Conflating them would make the
primewise result appear to reconstruct an integral source, which it does not.

Prime powers, rather than primes alone, are required. If $p^e$ is the exact
power occurring in $D$, vanishing modulo $p$ need not imply vanishing modulo
$p^e$. The unit multiplier is invertible at the full modulus $p^e$, and the
Chinese remainder theorem recombines those full primary components.

The row $(n,u)=(6,2)$ gives a small exact routing example. Here

```math
d=2,\quad
(n_0,u_0,z_0)=(3,1,2),\quad
\mathsf U=8,\quad
\mathsf V=3,\quad
D_0=5,\quad
S_d=11,\quad
D=55.
```

Choose $(c,k)=(1,0)$. Then $\gamma=2$ and
$\sigma_D=3\cdot8^{-1}=21\bmod55$. Consequently

```math
[Q_Y]=[V],
\qquad
[Q_S]=20[V]\pmod{55}.
```

At the $5$-primary component, the sheet multiplier $20$ is not invertible,
while $\gamma-1=1$ is; the $Y$-boundary is complete. At the $11$-primary
component, $20\equiv9$ is invertible, so the $S$-boundary is complete.
Vanishing in both routed components is equivalent, by the Chinese remainder
theorem, to vanishing modulo $55$. The calculation illustrates the routing
rule without suggesting that the two boundary residues are independent.

### The legal representative square

RT-R5 places the actual legal objects in this formal system. For a legal
bridge $L$, with $M=\max L_t$, let $X_t$ be its rational profile, $R_t$ its
parity-cylinder residue, and $\widehat\kappa_t$ its gap-compressed carry.
After weighting by $2^{M-L_t}$ and applying the basis map $\Psi_d$, define:

- $\mathcal U_X^{(d)}$ from the rational profile $X_t$;
- $\mathcal U_R^{(d)}$ from the integral residue $R_t$;
- $\mathcal V_L^{(d)}$ from the positive weights alone;
- $\mathcal C_L^{(d)}$ from the compressed carry.

Their exact identities are

```math
h\mathcal U_X^{(d)}=\mathcal V_L^{(d)},
```

```math
h\mathcal U_R^{(d)}
=\mathcal V_L^{(d)}+2^n\mathcal C_L^{(d)},
```

and the same equations after applying $\partial_d$. These are
representative-level identities, not only equalities of cokernel classes.

Signedness appears even in the earlier toy calculation. For the positive
source

```math
V=1+2Y+4Y^2
```

the boundary is

```math
(Y-1)V=7-Y-2Y^2.
```

The source coefficients are all positive, but two boundary coefficients are
negative. Reconstruction retains the source exactly; it does not preserve
the positive cone component by component. In the genuine sheeted problem,
the $S$-boundary adds a second set of signed differences. This elementary
fact is the reason that exact formal transfer does not close the
legal-positive argument.

The accompanying diagram should be read in three stages. The cylinder at the
left shows the two shifts before any quotient is taken. The central path
cancellation shows that a compatible pair reconstructs one source. The
commuting square at the right shows that multiplication by $h$ may be applied
before or after either boundary. None of those panels turns a signed boundary
into a positive source; the positive object enters only through the RT-R5
representative dictionary.

![Twisted sheet–residue cylinder, compatible boundaries, split reconstruction, and the commuting repayment square.](../figures/fig_rt_two_boundary.png)

*Figure 13. Horizontal $Y$-steps and vertical $S$-steps form the two
boundaries. The twisted $Y$-wrap couples the directions, compatibility
cancels the two routes around a cell, and the Bézout operators reconstruct
the source before or after multiplication by $h$.*

When $d=1$, $S=1$ and the sheet boundary vanishes. The identification
$X\leftrightarrow Y$ matches the Part II ring
$\mathbb Z[X]/(X^u-2)$ with the present reduced-position ring
$\mathscr K_1=\mathbb Z[Y]/(Y^u-2)$. For the specific dense positive
representative $\mathcal V_L^{(1)}$ supplied by RT-R5, the remaining
$Y$-boundary is the canonical boundary of Part II. This recovers the earlier
square in the coprime case. It does not say that an arbitrary element of
$\mathscr K_1$ comes from a legal bridge, and it does not transfer Part II's
positivity, primitivity, full-support, orbit-recovery, or packing conclusions
to $d>1$.

The two-boundary complex is therefore an exact all-row connector. The open
difficulty lies beyond exactness: its boundary coordinates are signed, while
the strongest exclusion arguments require the reconstructed source and its
repayment to remain inside the legal positive geometry.

It is useful to keep the three levels of the conclusion separate. At the
integral level, a compatible pair reconstructs its source without loss. At
the finite-quotient level, one boundary class detects each primary part of
the obstruction. At the legal level, RT-R5 identifies the particular source
and carry representatives produced by a bridge. None of these levels asserts
that the two signed repayments can be chosen independently positive. The
later RT results constrain that remaining legal-positive problem through
sheet potentials, work, seams, finite lifted maps, and smoothing, but they do
not replace the missing general rigidity theorem. Section 14 now records the
exact domains and proof status of both branches in one ledger.
