## §11. The multi-row problem and the twisted-sheet ring

> **Status: Proved.** RT-R2 constructs the twisted-sheet ring, the unimodular
> temporal-to-sheet transform, and the cyclic quotient for every positive-$D$
> row. RT-R6 proves the augmentation–cofactor exact sequence and its integral
> splitting criterion. Statements about legal reduced blocks below are
> restricted to the endpoint-zero concatenated-block domain in which those
> blocks are defined.

### What the common divisor changes

Fix a row $(n,u)$ with

```math
1\leq u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

In the coprime construction of Part II, the residue step $z$ traverses every
class modulo $u$. When $d=\gcd(n,u)>1$, one instead has

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
\qquad
\gcd(u_0,z_0)=1.
```

The scalar $d$ is the sheet count. It is distinct from the dyadic profile
entries $d_r$ used in Part II.

The progression $tz\bmod u$ then visits only $u_0=u/d$ residue positions
before repeating. There are $d$ occurrences of that reduced traversal in a
full length-$u$ temporal circuit. Calling those occurrences *sheets* records
information that the residue modulo $u_0$ alone would discard.

For $d=1$, multiplication by $z$ is a permutation of all residues modulo
$u$, so temporal coefficients can be relabeled by a single residue
coordinate. For $d>1$, no inverse of $z$ modulo $u$ exists. The temporal
indices $t$ and $t+u_0$ have the same reduced residue but are different
coordinates of the full integral circuit. Folding them together would add
their coefficients and destroy the representative-level distinction needed
for Smith form, divisibility, and the later boundary maps. The sheet label
used by RT prevents that folding.

The mechanical increment sequence has reduced period $u_0$, but this does
not mean that every legal object is one reduced block copied $d$ times. In
the endpoint-zero concatenated reduced-block domain used later in RT, a full
legal bridge consists of $d$ rooted blocks

```math
L^{[s]}=(L_t^{[s]})_{0\leq t\leq u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
```

and the blocks may differ with $s$. Identical blocks give the exceptional
proper-power case. The sheet coordinate is therefore not decorative: it
retains which reduced traversal supplied a coefficient.

Set

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_0=\mathsf U-\mathsf V.
```

The row determinant already displays the two scales:

```math
D
=
\mathsf U^d-\mathsf V^d
=
D_0S_d,
\qquad
S_d
:=
\sum_{\sigma=0}^{d-1}
\mathsf U^\sigma\mathsf V^{d-1-\sigma}.
```

Here $D_0$ is the reduced-row determinant and $S_d$ is its geometric
cofactor. The factorization does not yet say that the integral obstruction
is a direct sum of two independent pieces; the exact relationship is
described below. The integer $S_d$ is not the formal sheet variable $S$
introduced next.

### The formal sheet and position variables

Since $\gcd(u_0,z_0)=1$, Bézout’s identity supplies $c,k\in\mathbb Z$ with

```math
cu_0+kz_0=1.
```

RT-R2 defines

```math
\mathscr K_d
:=
\mathbb Z[S,S^{-1},Y]
\big/
(S^d-1,\;Y^{u_0}-2S^k).
```

This section resets the meaning of $Y$. In Part I, $Y$ belonged to a Laurent
ring and was a unit by definition. Here $Y$ is the reduced-position variable
of an integral polynomial quotient and is not generally invertible. Part
II's polynomial variable was $X$; the coprime specialization later
identifies that $X$ with the present reduced-position $Y$.

The variable $S$ is a formal cyclic shift. The relation $S^d=1$ makes $S$
a unit, with $S^{-1}=S^{d-1}$, and multiplication by $S$ sends the sheet
basis vector $S^\sigma$ to $S^{\sigma+1}$. It does not identify $S$ with a
particular complex root of unity.

Before adjoining the position variable, the sheet algebra is the group ring

```math
\mathbb Z[C_d]
\cong
\mathbb Z[S]/(S^d-1).
```

An element $\sum_\sigma b_\sigma S^\sigma$ is an integer coefficient vector
on a cyclic group of order $d$. Multiplication is cyclic convolution:
the product of the basis positions $\sigma$ and $\tau$ lies at
$\sigma+\tau\bmod d$. This is the precise sense in which $S$ shifts sheets.
It also shows why the vectors $1,S,\ldots,S^{d-1}$ remain distinct integral
basis vectors even though complex evaluation will later assign scalar values
to $S$.

The variable $Y$ moves through the reduced position coordinate. Away from
the end of a reduced block, it sends $S^\sigma Y^r$ to
$S^\sigma Y^{r+1}$. At the closing step,

```math
S^\sigma Y^{u_0-1}
\overset{\cdot Y}{\longmapsto}
2S^{\sigma+k}.
```

Thus the seam both doubles a coefficient and changes its sheet by $k$.
This is the twist in the twisted-sheet ring.

The two monic relations reduce every element uniquely to

```math
\sum_{\sigma=0}^{d-1}
\sum_{r=0}^{u_0-1}
v_{\sigma,r}S^\sigma Y^r,
\qquad
v_{\sigma,r}\in\mathbb Z.
```

Consequently

```math
\left\{
S^\sigma Y^r:
0\leq\sigma<d,\ 0\leq r<u_0
\right\}
```

is an integral basis. There are $du_0=u$ basis elements, so
$\mathscr K_d$ is free of rank $u$ as a $\mathbb Z$-module. The word
“module” here means the underlying abelian group with integer scalar
multiplication; no further module theory is required.

Unlike $S$, $Y$ is not a unit in this integral ring. The relation
$Y^{u_0}=2S^k$ does not authorize division by $2$. If $Y$ were a unit, then
$2=Y^{u_0}S^{-k}$ would also be a unit. But the displayed basis makes
$\mathscr K_d$ a nonzero free abelian group, so multiplication by $2$ is
not surjective. This distinction is important: $\mathscr K_d$ is an
integral finite-rank ring, not the result of adjoining $1/2$.

At $d=1$, the sheet relation sets $S=1$, and this ambient integral ring
reduces to the rank-$u$ polynomial quotient
$\mathbb Z[Y]/(Y^u-2)$. It should not be confused with either the Laurent
ring used to accommodate negative lifted-height exponents or the finite
arithmetic quotient obtained after imposing the transfer relation $h=0$.
In the ambient RT ring, the point remains that $Y$ has not been made
invertible.

The Bézout pair only chooses coordinates. Every other solution has the form

```math
c'=c+\ell z_0,
\qquad
k'=k-\ell u_0.
```

The substitution $Y'=S^{-\ell}Y$ gives an integral ring isomorphism between
the two presentations. It carries the new twisted relation to the old one
and leaves the transfer element below unchanged. The construction is
therefore independent of $(c,k)$ up to an explicit integral change of
coordinates.

### The temporal basis and the transfer operator

The ring basis is arranged by sheet and reduced position, whereas the
original transfer circuit is arranged by temporal odd-step index
$0\leq t<u$. RT-R2 gives the exact basis permutation between them. Define

```math
\lambda_t
=
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
\qquad
\bar r_t
=
tz_0-u_0\lambda_t,
\qquad
s_t
\equiv
-ct-k\lambda_t
\pmod d,
```

and put

```math
e_t
=
S^{s_t}Y^{u_0-1-\bar r_t}.
```

The reduced residue $\bar r_t$ lies in $\{0,\ldots,u_0-1\}$. Moreover,

```math
\bar r_{t+u_0}=\bar r_t,
\qquad
s_{t+u_0}=s_t-1,
```

so each reduced position occurs once on every sheet. The elements $e_t$
are exactly the standard monomial basis in a different order. Hence

```math
\Psi_d:\mathbb Z^u\overset{\sim}{\longrightarrow}\mathscr K_d,
\qquad
\Psi_d(v)=\sum_{t=0}^{u-1}v_te_t,
```

is a unimodular $\mathbb Z$-module isomorphism.

An integer change of basis is **unimodular** when its determinant is
$\pm1$. Its inverse then also has integer entries, so it changes coordinates
without enlarging or shrinking the underlying lattice. Here the matrix of
$\Psi_d$ is even simpler: it is a permutation matrix. In particular,
integrality and divisibility by an integer are preserved in both directions.

This typing matters. The domain $\mathbb Z^u$ is being used as a free
abelian group with its temporal basis, not as a ring whose multiplication
has been specified. Accordingly, $\Psi_d$ is a basis permutation and a
module map, not a ring homomorphism.

Define the periodic mechanical increments and their transfer operator by

```math
a_t
=
\left\lfloor\frac{(t+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{tz_0}{u_0}\right\rfloor,
```

```math
(\mathcal G_a v)_t
=
2^{a_t+1}v_{t+1}-3v_t.
```

The transfer element is

```math
h:=2S^cY^{z_0}-3.
```

Multiplication by $h$ is a genuine ring operation, but when viewed on the
underlying rank-$u$ abelian group it is the $\mathbb Z$-linear endomorphism

```math
m_h:\mathscr K_d\longrightarrow\mathscr K_d,
\qquad
m_h(V)=hV.
```

The exact intertwining identity is

```math
\boxed{
m_h\circ\Psi_d
=
\Psi_d\circ\mathcal G_a.
}
```

Thus the temporal transfer matrix and the multiplication matrix of $h$ are
the same integral operator in two unimodular bases. RT-R2 proves

```math
\operatorname{SNF}(m_h)
=
\operatorname{diag}(1,\ldots,1,D),
\qquad
\mathscr K_d/h\mathscr K_d
\cong
\mathbb Z/D\mathbb Z.
```

The determinant calculation gives the order $D$; cyclicity is supplied by
the RT-R2 quotient map to $\mathbb Z/D\mathbb Z$, not inferred from a
determinant in isolation.

That second part can be made explicit. Since $\gcd(D,6)=1$, both
$\mathsf U$ and the powers of $3$ are invertible modulo $D$. Put

```math
\sigma_D=\mathsf V\mathsf U^{-1}\pmod D,
\qquad
\gamma=2^{c-k}3^k\pmod D.
```

The Bézout relation gives

```math
\sigma_D^d=1,
\qquad
\gamma^{u_0}=2\sigma_D^k,
\qquad
2\sigma_D^c\gamma^{z_0}=3.
```

The subscript distinguishes the evaluation residue $\sigma_D$ from the dummy
sheet index $\sigma$ in the basis element $S^\sigma Y^r$. Thus evaluation
$S\mapsto\sigma_D$, $Y\mapsto\gamma$ respects both ring relations and sends
$h$ to zero. It induces a surjection

```math
\mathscr K_d/h\mathscr K_d
\twoheadrightarrow
\mathbb Z/D\mathbb Z.
```

The determinant computation says that the source has exactly $D$ elements,
so the surjection is an isomorphism. This order-plus-surjection argument is
the integral step that the complex determinant factorization alone does not
provide.

### Four coefficient regimes

Part III uses the same formulas over several coefficient rings, but their
roles are not interchangeable. The notation
$\mathscr K_d\otimes\mathbb Q$ or
$\mathscr K_d\otimes\mathbb C$ means that the same finite basis is retained
while its coefficients are allowed to be rational or complex,
respectively.

| Object | What changes | What it is used for |
|---|---|---|
| $\mathscr K_d$ | Integral coefficients | representatives, Smith form, divisibility |
| $\mathscr K_d\otimes\mathbb Q$ | Rational division is allowed | the inverse $\frac1D m_W$ developed in §12 |
| $\mathscr K_d\otimes\mathbb C$ | Sheet characters are available | block diagonalization and determinant |
| $\mathscr K_d/h\mathscr K_d$ | Finite integral quotient | the obstruction class |

Passing to $\mathbb Q$ or $\mathbb C$ helps analyze $m_h$, but it does not
retain the finite torsion quotient as an integral object. Indeed, tensoring
the finite group $\mathscr K_d/h\mathscr K_d$ with either field gives zero.
Integral divisibility and integral representatives must therefore be
returned to the $\mathbb Z$-basis.

### Character coordinates are not sheet vectors

After extending scalars to $\mathbb C$, the regular cyclic $S$-action can
be diagonalized by the $d$ characters $S=\zeta$, where $\zeta^d=1$. For
each character, the remaining algebra is a $u_0$-dimensional $Y$-block:

```math
\mathbb C[Y]\big/(Y^{u_0}-2\zeta^k).
```

The determinant of multiplication by $h$ on this block is

```math
\det_\zeta(m_h)
=
\pm(\mathsf U\zeta-\mathsf V).
```

Multiplying these block determinants over all $\zeta^d=1$ gives
$\det(m_h)=\pm D$. The trivial character $\zeta=1$ contributes
$D_0=\mathsf U-\mathsf V$. Up to the overall sign, the product over the
nontrivial characters contributes $S_d$. Only when $d=2$ is that cofactor
represented by one nontrivial character value. For general $d$, it is a
product of several character-block determinants.

This is a Fourier change of coordinates after scalar extension. A character
is a linear functional on the sheet shift, not one of the integral vectors
$1,S,\ldots,S^{d-1}$. The Fourier matrix has complex entries and is not a
unimodular integer matrix. Consequently character diagonalization can
factor a determinant, but it does not prove an integral direct-sum
decomposition, preserve coefficientwise divisibility, or replace the Smith
form. Also, unless $u_0=1$, the quantities
$\pm(\mathsf U\zeta-\mathsf V)$ are determinants of $u_0$-dimensional
blocks, not scalar eigenvalues of the whole operator.

### Augmentation and the cofactor extension

The relation between $D_0$ and $S_d$ becomes exact after the inner
reduced-position circuit has been contracted. Put

```math
\Lambda_d=\mathbb Z[S]/(S^d-1),
\qquad
b=\mathsf US-\mathsf V.
```

The augmentation map evaluates the formal sheet shift at the trivial
character:

```math
\epsilon:\Lambda_d\longrightarrow\mathbb Z,
\qquad
\epsilon(S)=1.
```

Its kernel is the augmentation ideal $I=(S-1)\Lambda_d$. RT-R6 proves the
short exact sequence

```math
0
\longrightarrow
I/bI
\longrightarrow
\Lambda_d/b\Lambda_d
\overset{\epsilon}{\longrightarrow}
\mathbb Z/D_0\mathbb Z
\longrightarrow
0,
```

with

```math
I/bI\cong\mathbb Z/S_d\mathbb Z,
\qquad
\Lambda_d/b\Lambda_d\cong\mathbb Z/D\mathbb Z.
```

Under these cyclic identifications the maps can be written concretely as

```math
0
\longrightarrow
\mathbb Z/S_d\mathbb Z
\overset{\iota}{\longrightarrow}
\mathbb Z/D\mathbb Z
\overset{\pi_{\mathrm{aug}}}{\longrightarrow}
\mathbb Z/D_0\mathbb Z
\longrightarrow
0,
```

```math
\iota([a]_{S_d})=[D_0a]_D,
\qquad
\pi_{\mathrm{aug}}([x]_D)=[x]_{D_0}.
```

These formulas display exactness without abstraction. The injection is
well-defined because replacing $a$ by $a+S_d$ changes $D_0a$ by
$D_0S_d=D$. Its image consists exactly of the multiples of $D_0$ modulo
$D$, which are precisely the classes killed by reduction modulo $D_0$.
The reduction map is plainly onto. Thus the cofactor group is the kernel of
augmentation inside one cyclic group of order $D$; it is not a second
obstruction placed beside that group.

The sequence splits exactly when

```math
\gcd(D_0,S_d)=\gcd(D_0,d)=1.
```

In that case the Chinese remainder theorem supplies an integral section and
$\mathbb Z/D\mathbb Z\cong
\mathbb Z/D_0\mathbb Z\oplus\mathbb Z/S_d\mathbb Z$. When the gcd is
larger than $1$, the extension does not split. This is a short exact
sequence of abelian groups, not the $\mathbb Z[T]$-module extension of §3,
and its splitting criterion comes from integral coprimality rather than
from the complex character basis.

### Row $(6,2)$ in the integral basis

The row $(n,u)=(6,2)$ is a compact algebraic example, though it is outside
the cycle-relevant strip. Here

```math
d=2,
\qquad
(n_0,u_0,z_0)=(3,1,2),
\qquad
\mathsf U=8,
\qquad
\mathsf V=3,
```

and therefore

```math
D_0=8-3=5,
\qquad
S_2=8+3=11,
\qquad
D=5\cdot11=55.
```

Choose $c=1$, $k=0$. Then

```math
\mathscr K_2
=
\mathbb Z[S,S^{-1},Y]/(S^2-1,Y-2)
\cong
\mathbb Z[S]/(S^2-1),
```

with integral basis $(1,S)$, and

```math
h=2SY^2-3=8S-3.
```

One must first compute in that integral basis:

```math
h\cdot1=-3+8S,
\qquad
h\cdot S=8-3S.
```

Thus

```math
[m_h]_{(1,S)}
=
\begin{pmatrix}
-3&8\\
8&-3
\end{pmatrix},
\qquad
\det(m_h)=-55,
\qquad
\operatorname{SNF}(m_h)=\operatorname{diag}(1,55).
```

It follows integrally that
$\mathscr K_2/h\mathscr K_2\cong\mathbb Z/55\mathbb Z$.

Only after extending scalars may one use the two characters. Evaluation at
$S=1$ gives the scalar block $h(1)=5$, while evaluation at $S=-1$ gives
$h(-1)=-11$. Their product is the determinant $-55$. The change from
$(1,S)$ to the character coordinates uses the matrix

```math
\begin{pmatrix}
1&1\\
1&-1
\end{pmatrix},
```

whose determinant is $-2$, not $\pm1$. It diagonalizes over $\mathbb C$ but
does not split the integral basis. In this example $u_0=1$, so the character
blocks happen to be one-dimensional; that feature does not persist in
general.

The augmentation sequence is

```math
0
\longrightarrow
\mathbb Z/11\mathbb Z
\overset{[a]\mapsto[5a]}{\longrightarrow}
\mathbb Z/55\mathbb Z
\overset{[x]\mapsto[x]}{\longrightarrow}
\mathbb Z/5\mathbb Z
\longrightarrow0.
```

It splits because $\gcd(5,11)=1$; for example,
$[x]_5\mapsto[11x]_{55}$ is a section. That integral splitting is a
Chinese-remainder statement. It is not a consequence of the two complex
character values.

![Integral multiplication by $h$ on the basis $(1,S)$, followed only then by character specialization for row $(6,2)$.](../figures/fig11_multisheet_ring.png)

*Figure 11. The left panel is the integral object: multiplication by
$h=8S-3$, its integer matrix, Smith form, and cyclic cokernel. The right
panel is a secondary scalar extension in which the two character blocks have
values $5$ and $-11$. Character factorization analyzes the determinant; it
does not identify characters with sheets or supply the integral splitting.*

The twisted-sheet ring therefore restores the rank-$u$ representative that
the noncoprime residue traversal would otherwise fold. It does not by itself
preserve positivity, support, or legality under later boundary operations.
The next section constructs the exact rational inverse and the corresponding
integral divisibility test.
